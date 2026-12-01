"""The voice, as the live voice process computes it: engine/boundary/voice.py `frames` (GeMAPS-lite; pyworld F0,
energy, energy VAD over his own floor, BU, r, q, BRE, a_on) at 100 Hz on 16-kHz mono audio, called unchanged, so the
training features are the inference features by construction. Seamless audio is 48 kHz; it is resampled to 16 kHz
with a polyphase filter (the live microphone path delivers 16 kHz after the page's echo canceller).

Also SwiftF0 (MIT; 16-ms frames: pitch, confidence, loudness), recommended in research/pipelines/training-data.md
because one extractor can run offline and live; the live system does not run it yet (flagged in the spec).

Also the audio for the other stages: 24 kHz mono for Mimi (common.MIMI_HZ) and 16 kHz for anything else.
"""
from __future__ import annotations

from pathlib import Path

import numpy as np

KEYS16 = ("f0_semitones", "energy_db", "BU", "r", "q", "BRE", "a_on")    # float16
KEYSB = ("vad", "voiced")                                                # bool


def load(path: Path, rate: int) -> np.ndarray:
    """Mono float32 at `rate` (channels averaged; Seamless ships one channel per participant file)."""
    import soundfile as sf
    from scipy.signal import resample_poly
    x, sr = sf.read(str(path), dtype="float32", always_2d=True)
    x = x.mean(1)
    if sr != rate:
        g = np.gcd(int(sr), int(rate))
        x = resample_poly(x, rate // g, int(sr) // g).astype(np.float32)
    return x


def extract(audio16: np.ndarray) -> dict:
    from engine.boundary import voice as V
    fr = V.frames(audio16, 16000)
    out = {k: np.asarray(fr[k], np.float16) for k in KEYS16}
    out.update({k: np.asarray(fr[k], bool) for k in KEYSB})
    out["hop_s"] = np.float32(0.01)
    return out


def swift(audio16: np.ndarray) -> dict:
    """SwiftF0 0.3 on 16-kHz mono: t [n] s, pitch_hz [n] (all frames), confidence [n] (voiced if >= 0.5),
    loudness_db [n], 16-ms frames."""
    from swift_f0 import SwiftF0
    r = SwiftF0(threads=1).detect(np.asarray(audio16, np.float32), 16000)
    return {"swift_t": np.asarray(r.timestamps, np.float32), "swift_pitch_hz": np.asarray(r.pitch_hz, np.float32),
            "swift_conf": np.asarray(r.confidence, np.float16), "swift_loudness_db": np.asarray(r.loudness_db, np.float16)}
