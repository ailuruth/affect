"""The incremental recogniser (spec §1.2.6): Kyutai stt-1b-en_fr through its MLX runtime, as Kyutai's microphone
script runs it: the Mimi encoder (rustymimi.StreamTokenizer, CPU, its own thread) works ahead of the language
model's per-frame step (MLX, GPU). Both are handed over to fresh copies over a session (engine/boundary/asr/
incremental.py, D112): the encoder's buffer never wraps and the model's stream degrades after about 2,000 steps.

Every model file is checked against models.lock (A17); the hub is offline; the MLX cache is limited (D111).
24-kHz audio, 1920-sample (80-ms) frames. Words are never revised once emitted.
"""
from __future__ import annotations

import json
import os
import time
from collections import deque
from pathlib import Path

import numpy as np

from engine.boundary.asr.incremental import EncoderHandover, TextHandover
from engine.config.innate import ENTRIES
from engine.invariants.asserts import check_a17_model

MODEL_DIR = Path(os.environ.get("AFFECT_MODELS_DIR", Path.home() / "affect-models")) / "kyutai_stt_1b_en_fr"
RATE = 24000
FRAME = 1920
FRAME_S = FRAME / RATE


class Kyutai:
    def __init__(self, root: Path = MODEL_DIR):
        os.environ["HF_HUB_OFFLINE"] = "1"
        os.environ["HF_HUB_DISABLE_TELEMETRY"] = "1"
        import mlx.core as mx
        import mlx.nn as nn
        import rustymimi
        import sentencepiece as spm
        from moshi_mlx import models, utils
        mx.set_cache_limit(int(ENTRIES["mlx_cache_limit_mb"].value) * 2 ** 20)
        root = Path(root)
        cfg = json.loads((root / "config.json").read_text())
        weights = root / cfg.get("moshi_name", "model.safetensors")
        for p in (root / "config.json", weights, root / cfg["mimi_name"], root / cfg["tokenizer_name"]):
            check_a17_model(p)
        lm_config = models.LmConfig.from_config_dict(cfg)
        model = models.Lm(lm_config)
        model.set_dtype(mx.bfloat16)
        if weights.name.endswith(".q4.safetensors"):
            nn.quantize(model, bits=4, group_size=32)
        elif weights.name.endswith(".q8.safetensors"):
            nn.quantize(model, bits=8, group_size=64)
        model.load_weights(str(weights), strict=True)
        model.warmup()
        self.mx, self.models, self.utils, self.rustymimi = mx, models, utils, rustymimi
        self.model, self.root, self.cfg = model, root, cfg
        self.text_tok = spm.SentencePieceProcessor(str(root / cfg["tokenizer_name"]))
        self.other = lm_config.other_codebooks
        self.n_cb = max(lm_config.generated_codebooks, self.other)
        blocking = rustymimi.Tokenizer(str(root / cfg["mimi_name"]), num_codebooks=self.n_cb)
        probe = np.zeros((1, 1, FRAME), dtype=np.float32)
        enc_s = []
        for _ in range(12):
            t0 = time.perf_counter()
            blocking.encode_step(probe)
            enc_s.append(time.perf_counter() - t0)
        self.encode_lead_s = float(np.median(enc_s))

    # ------------------------------------------------------------------------------------------------ parts
    def _text_streams(self, max_steps: int):
        model, models, utils, tok = self.model, self.models, self.utils, self.text_tok

        def make():
            cache = model.transformer.make_rot_cache()
            gen = models.LmGen(model=model, max_steps=max_steps, text_sampler=utils.Sampler(top_k=25, temp=0),
                               audio_sampler=utils.Sampler(top_k=250, temp=0.8), check=False)

            class Stream:
                def step(self, codes):
                    model.transformer_cache = cache
                    t = gen.step(codes)[0].item()
                    return tok.id_to_piece(t) if t not in (0, 3) else None
            return Stream()
        return make

    def _encoder(self):
        return self.rustymimi.StreamTokenizer(str(self.root / self.cfg["mimi_name"]), num_codebooks=self.n_cb,
                                              max_seq_len=EncoderHandover.max_seq_len())

    def _codes(self, data):
        return self.mx.array(np.asarray(data, dtype=np.int32)).transpose(1, 0)[:, :self.other]

    # ------------------------------------------------------------------------------------------------ use
    def session(self, max_steps: int):
        """One continuous stream: feed(frame of 1920 samples) -> the text pieces finished so far."""
        text = TextHandover(self._text_streams(max_steps))
        h = EncoderHandover(self._encoder)

        def feed(frame):
            out = []
            for _, data in h.feed(np.asarray(frame, dtype=np.float32)):
                out += text.step(self._codes(data))
            return out

        def drain(timeout_s: float = 10.0):
            """The pieces of every frame fed so far (the encoder runs in its own thread and may lag)."""
            out, t_end = [], time.monotonic() + timeout_s
            while h.next < h.fed and time.monotonic() < t_end:
                ready = h.drain()
                if not ready:
                    time.sleep(0.002)
                for _, data in ready:
                    out += text.step(self._codes(data))
            return out
        feed.drain = drain
        return feed

    def run(self, audio) -> tuple:
        """A whole recording: ([(frame_index, compute_s, piece)], per-frame service times)."""
        steps = len(audio) // FRAME
        text = TextHandover(self._text_streams(steps + 1))
        h = EncoderHandover(self._encoder)
        pcm = np.asarray(audio, dtype=np.float32)
        last = time.perf_counter()
        ready = deque()
        for i in range(steps):
            ready.extend(h.feed(pcm[i * FRAME:(i + 1) * FRAME]))
        out, compute, i = [], [], 0
        while i < steps:
            if not ready:
                ready.extend(h.drain())
                if not ready:
                    time.sleep(0.0005)
                continue
            _, data = ready.popleft()
            pieces = text.step(self._codes(data))
            now = time.perf_counter()
            compute.append(now - last)
            last = now
            out += [(i, compute[-1], p) for p in pieces]
            i += 1
        return out, compute


def join_words(pieces):
    """sentencepiece pieces -> words: [(word, index of its last piece)] from [(index, piece)]."""
    words = []
    for idx, piece in pieces:
        if piece.startswith("▁") or not words:
            words.append([piece.lstrip("▁"), idx])
        else:
            words[-1][0] += piece
            words[-1][1] = idx
    return [(w, i) for w, i in words if w]
