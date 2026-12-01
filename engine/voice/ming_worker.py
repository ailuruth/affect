"""Her voice's synthesis process (research/voice/decisions.md V1): Ming-3.0-tts-0.5B through mlx-audio, 8-bit, the
af_bella clone. Runs in the MLX environment (~/affect-models/voice/envs/mlx), started by engine/voice/ming.py.

Protocol, one request at a time:
- stdin: one JSON object per line, {"id": n, "text": sentence}.
- stdout: one JSON header line, {"id": n, "samples": k, "synth_s": s, "tries": t, "untagged": bool} or
  {"id": n, "error": msg}, then k int16 samples (little-endian, mono, 24 kHz).
- The first header is {"ready": true}, sent once the model is loaded and warmed.
Library output goes to stderr, so stdout carries only the protocol.

Two guards (research/voice/report.md, "The live path"):
- Stall: Ming sometimes stops at its minimum output, about 0.32 s, on a cloned line with a tag near its start; which
  lines stall depends on the sampling seed. A tagged line with words that comes back shorter than STALL_S is synthesised
  again with the next seed, up to RETRIES times, and then once without its tags, so her words are never lost. The
  header says how many tries it took and whether the tags were dropped.
- Runaway: a line opening with [Laughter] once laughed for 23.9 s, until the port's default limit of 1000 steps.
  Each line is capped at CAP_S = 1.5 s + 0.6 s per word + 2 s per tag, at the port's 12.5 steps per second
  (measured: 40 steps gave 3.2 s).

Clone, as Ming's reference code clones (`use_spk_emb=True`): the reference clip, its transcript and its CAM++
speaker embedding (tools/voice/ming_spkemb.py), all from VOICE_DIR/ref. MLX's buffer cache is capped at 0.5 GB:
uncapped, freed buffers count in the process footprint (research/voice/report.md, "Memory").
"""
from __future__ import annotations

import json
import os
import re
import sys
import time
from pathlib import Path

VOICE = Path(os.environ.get("AFFECT_VOICE_DIR", Path.home() / "affect-models" / "voice"))
MODEL = VOICE / "ming-3.0-tts-0.5b-8bit"
REF = VOICE / "ref"
FS = 24000
STALL_S, RETRIES = 0.36, 3
STEPS_PER_S = 12.5
TAG = re.compile(r"\[[A-Za-z][A-Za-z-]*\]")


def main() -> int:
    proto = os.fdopen(os.dup(1), "wb")
    os.dup2(2, 1)
    import mlx.core as mx
    import numpy as np
    from mlx_audio.tts.utils import load_model
    from scipy.signal import resample_poly

    mx.set_cache_limit(int(0.5e9))
    model = load_model(MODEL)
    clone = {"ref_audio": str(REF / "af_bella_ref.wav"), "ref_text": (REF / "af_bella_ref.txt").read_text().strip(),
             "spk_emb": mx.array(np.load(REF / "af_bella_campplus.npy")), "lang_code": "en"}
    up, down = FS // 300, model.sample_rate // 300

    def render(text: str, seed: int) -> np.ndarray:
        mx.random.seed(seed)
        cap_s = 1.5 + 0.6 * len(TAG.sub(" ", text).split()) + 2.0 * len(TAG.findall(text))
        x = np.concatenate([np.asarray(r.audio, np.float32).ravel()
                            for r in model.generate(text=text, max_tokens=int(STEPS_PER_S * cap_s), **clone)])
        return resample_poly(x, up, down).astype(np.float32)

    def synth(text: str) -> tuple:
        """(audio, tries, untagged)."""
        words = len(TAG.sub(" ", text).split())
        for tries in range(1, RETRIES + 2):
            y = render(text, tries - 1)
            if words == 0 or not TAG.search(text) or len(y) / FS >= STALL_S:
                return y, tries, False
        plain = " ".join(TAG.sub(" ", text).split())
        return render(plain, 0), tries + 1, True

    def send(header: dict, pcm: bytes = b"") -> None:
        proto.write((json.dumps(header) + "\n").encode() + pcm)
        proto.flush()

    render("Hello.", 0)
    send({"ready": True, "model_fs": model.sample_rate})
    for line in sys.stdin:
        req = json.loads(line)
        t0 = time.perf_counter()
        try:
            y, tries, untagged = synth(req["text"])
        except Exception as e:                      # one bad sentence must not end her voice
            send({"id": req["id"], "error": f"{type(e).__name__}: {e}"})
            continue
        pcm = (np.clip(y, -1.0, 1.0) * 32767.0).astype("<i2").tobytes()
        send({"id": req["id"], "samples": len(y), "synth_s": round(time.perf_counter() - t0, 3), "tries": tries,
              "untagged": untagged}, pcm)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
