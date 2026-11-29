"""The recogniser adapters and audio helpers of checks 4 and 5. Every model runtime is imported lazily, inside a
function, after the calling check's approval (Q34 items 4, 5, 10); models load from local paths only (A17's
models.lock, written by download_models), with the hub offline.

Written without a Mac or the models in this session: the Kyutai adapter follows the MLX inference script of Kyutai's
delayed-streams-modeling repository (24 kHz, 1920-sample frames at 12.5 Hz, `LmGen.step` per frame). If its API
differs on the Mac, only this file changes; the measurement and thresholds do not.
"""
from __future__ import annotations

import json
import os
from collections import deque
import subprocess
import time
import wave
from pathlib import Path

from engine.boundary.asr.incremental import EncoderHandover, TextHandover
from tools.week0 import common

os.environ.setdefault("HF_HUB_OFFLINE", "1")
os.environ.setdefault("HF_HUB_DISABLE_TELEMETRY", "1")
MODELS_DIR = Path(os.environ.get("AFFECT_MODELS_DIR", Path.home() / "affect-models"))
READING = Path(__file__).with_name("reading.txt")
RECORDING = "reading.wav"
FRAME_S = 0.08                                  # Kyutai: 1920 samples at 24 kHz


def load_wav(path: Path, rate: int):
    """Mono float32 at `rate`. Non-WAV files are converted with macOS's own afconvert first (kept local)."""
    import numpy as np
    from scipy.signal import resample_poly
    path = Path(path)
    if path.suffix.lower() != ".wav":
        out = path.with_suffix(".converted.wav")
        subprocess.run(["afconvert", "-f", "WAVE", "-d", "LEI16", str(path), str(out)], check=True)
        path = out
    with wave.open(str(path)) as w:
        sr, ch, width = w.getframerate(), w.getnchannels(), w.getsampwidth()
        raw = w.readframes(w.getnframes())
    if width != 2:
        raise common.Refused(f"{path.name}: 16-bit PCM WAV expected")
    x = np.frombuffer(raw, dtype="<i2").astype(np.float32).reshape(-1, ch).mean(axis=1) / 32768.0
    if sr != rate:
        from math import gcd
        g = gcd(sr, rate)
        x = resample_poly(x, rate // g, sr // g).astype(np.float32)
    return x


def save_wav(path: Path, x, rate: int) -> None:
    import numpy as np
    with wave.open(str(path), "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(rate)
        w.writeframes((np.clip(x, -1, 1) * 32767).astype("<i2").tobytes())


def record(seconds: float, rate: int = 24000):
    """Record from the default microphone (lazily imported `sounddevice`; the microphone opens only now)."""
    sd = common.lazy("sounddevice", "uv pip install sounddevice (an addition to the mac extra, to approve)")
    print(f"recording {seconds:.0f} s: read tools/week0/reading.txt aloud at your normal pace now ...")
    x = sd.rec(int(seconds * rate), samplerate=rate, channels=1, dtype="float32")
    sd.wait()
    return x[:, 0]


def reading_audio(args, rate: int):
    """The 5-minute reading: --wav (a recording he made), the kept local recording, or a new recording."""
    if getattr(args, "wav", None):
        return load_wav(Path(args.wav), rate)
    kept = common.WEEK0_DIR / RECORDING
    if kept.is_file():
        return load_wav(kept, rate)
    x = record(getattr(args, "seconds", 300.0), 24000)
    save_wav(common.local_path(RECORDING), x, 24000)
    return load_wav(kept, rate)


def limit_mlx_cache() -> None:
    """INNATE mlx_cache_limit_mb in this process (D111)."""
    from engine.config.innate import ENTRIES
    mx = common.lazy("mlx.core", "uv sync --extra engine --extra mac")
    mx.set_cache_limit(int(ENTRIES["mlx_cache_limit_mb"].value) * 2 ** 20)


# ------------------------------------------------------------------------------------------------ Whisper-small
def utterance_recogniser(language: str | None = None):
    """Callable audio (16 kHz float32) -> (text, [(word, start_s, end_s)]) with mlx-whisper on local weights."""
    mw = common.lazy("mlx_whisper", "uv sync --extra engine --extra mac")
    limit_mlx_cache()
    path = MODELS_DIR / "whisper_small"
    if not path.is_dir():
        raise common.Refused(f"{path} not found: run tools.week0.download_models first")

    def run(audio):
        out = mw.transcribe(audio, path_or_hf_repo=str(path), word_timestamps=True, language=language,
                            condition_on_previous_text=False)
        words = [(w["word"].strip(), float(w["start"]), float(w["end"]))
                 for seg in out.get("segments", []) for w in seg.get("words", [])]
        return out.get("text", ""), words
    return run


# ------------------------------------------------------------------------------------------------ Kyutai STT 1B
def stream_recogniser():
    """Callable audio (24 kHz float32) -> [(frame_index, compute_s, piece)] for every non-empty text piece, plus the
    per-frame compute times as the attribute `last_compute` of the callable (for the real-time queue). The callable's
    `session(max_steps)` attribute is one continuous stream, as live: `feed(frame)` takes 1920 samples and returns
    the pieces finished so far."""
    mx = common.lazy("mlx.core", "uv sync --extra engine --extra mac")
    nn = common.lazy("mlx.nn", "uv sync --extra engine --extra mac")
    rustymimi = common.lazy("rustymimi", "uv sync --extra engine --extra mac")
    spm = common.lazy("sentencepiece", "uv sync --extra engine --extra mac")
    models = common.lazy("moshi_mlx.models", "uv sync --extra engine --extra mac")
    utils = common.lazy("moshi_mlx.utils", "uv sync --extra engine --extra mac")
    import numpy as np
    limit_mlx_cache()
    root = MODELS_DIR / "kyutai_stt_1b_en_fr"
    if not (root / "config.json").is_file():
        raise common.Refused(f"{root} not found: run tools.week0.download_models first")
    cfg = json.loads((root / "config.json").read_text())
    lm_config = models.LmConfig.from_config_dict(cfg)
    model = models.Lm(lm_config)
    model.set_dtype(mx.bfloat16)
    weights = root / cfg.get("moshi_name", "model.safetensors")
    if weights.name.endswith(".q4.safetensors"):
        nn.quantize(model, bits=4, group_size=32)
    elif weights.name.endswith(".q8.safetensors"):
        nn.quantize(model, bits=8, group_size=64)
    model.load_weights(str(weights), strict=True)
    text_tok = spm.SentencePieceProcessor(str(root / cfg["tokenizer_name"]))
    other = lm_config.other_codebooks
    n_cb = max(lm_config.generated_codebooks, other)
    model.warmup()
    blocking = rustymimi.Tokenizer(str(root / cfg["mimi_name"]), num_codebooks=n_cb)
    probe = np.zeros((1, 1, 1920), dtype=np.float32)
    enc_s = []
    for _ in range(12):
        t0 = time.perf_counter()
        blocking.encode_step(probe)
        enc_s.append(time.perf_counter() - t0)
    del blocking

    def text_stream_factory(max_steps: int):
        """Model streams for TextHandover: each has its own attention cache, put on the model before its step."""
        def make():
            cache = model.transformer.make_rot_cache()
            gen = models.LmGen(model=model, max_steps=max_steps, text_sampler=utils.Sampler(top_k=25, temp=0),
                               audio_sampler=utils.Sampler(top_k=250, temp=0.8), check=False)

            class Stream:
                def step(self, codes):
                    model.transformer_cache = cache
                    tok = gen.step(codes)[0].item()
                    return text_tok.id_to_piece(tok) if tok not in (0, 3) else None
            return Stream()
        return make

    def new_encoder():
        return rustymimi.StreamTokenizer(str(root / cfg["mimi_name"]), num_codebooks=n_cb,
                                         max_seq_len=EncoderHandover.max_seq_len())

    def run(audio):
        """The live arrangement of Kyutai's microphone script (delayed-streams-modeling stt_from_mic_mlx.py): the
        Mimi encoder (rustymimi.StreamTokenizer, on the CPU in its own thread) works ahead of the language model's
        per-frame step (MLX, GPU), so the two overlap. All frames are queued at once; `last_compute[i]` is the time
        between frame i-1's and frame i's model step completing (the pipeline's service time per frame, the input of
        measure.realtime_finish), and `encode_lead_s` is the encoder's own time for one frame, which every word waits
        for before its first model step (added to each delivery time by the caller). The first adapter ran the
        blocking encoder and the model step one after the other: 23 + 21 ms per 80-ms frame on the operator's Mac."""
        steps = len(audio) // 1920
        text = TextHandover(text_stream_factory(steps + 1))     # fresh caches, handed over (D112)
        pcm = np.asarray(audio, dtype=np.float32)
        h = EncoderHandover(new_encoder)
        last = time.perf_counter()
        ready = deque()
        for i in range(steps):
            ready.extend(h.feed(pcm[i * 1920:(i + 1) * 1920]))
        out, compute, i = [], [], 0
        while i < steps:
            if not ready:
                ready.extend(h.drain())
                if not ready:
                    time.sleep(0.0005)
                continue
            _, data = ready.popleft()
            toks = mx.array(np.asarray(data, dtype=np.int32)).transpose(1, 0)[:, :other]
            pieces = text.step(toks)
            now = time.perf_counter()
            compute.append(now - last)
            last = now
            out += [(i, compute[-1], piece) for piece in pieces]
            i += 1
        run.last_compute = compute
        return out
    def session(max_steps: int):
        text = TextHandover(text_stream_factory(max_steps))
        h = EncoderHandover(new_encoder)

        def feed(frame):
            out = []
            for _, data in h.feed(np.asarray(frame, dtype=np.float32)):
                out += text.step(mx.array(np.asarray(data, dtype=np.int32)).transpose(1, 0)[:, :other])
            return out
        return feed

    run.last_compute = []
    run.encode_lead_s = float(np.median(enc_s))
    run.session = session
    return run


def stream_words(pieces):
    """Join sentencepiece pieces into words: [(word, frame_of_last_piece)]."""
    words = []
    for frame, _, piece in pieces:
        if piece.startswith("▁") or not words:
            words.append([piece.lstrip("▁"), frame])
        else:
            words[-1][0] += piece
            words[-1][1] = frame
    return [(w, f) for w, f in words if w]
