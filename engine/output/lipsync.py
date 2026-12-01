"""The learned mouth (D181 step 3; research/pipelines/adopt-audio-face.md, B5): callable-lipsync 0.3.1 (Apache-2.0,
code and weights; github.com/callabledev/callable-lipsync) on the agent's own synthesised audio, masked to the mouth
and jaw, as 52 ARKit blendshapes at 30 Hz, the viseme track's format (engine/output/visemes.py).

Why masked: the model also drives brows, blinks, gaze, smiles and head motion from speech. Those come from the
engine (Principle 2), so only the articulatory channels are kept: the jaw and the mouth's shaping, not its
expression (mouthSmile, mouthFrown and mouthDimple stay with the rendered channels).

How it joins the viseme track (`mouth`): `mode` is the switch the operator compares on the rendered head.
- "viseme": the phoneme track alone (Kokoro lines; what the page has today).
- "learned": the learned track alone. Ming lines carry no phonemes, so for them this is the only mouth.
- "blend" (the default; the environment's AFFECT_MOUTH picks another): per blendshape the larger of the two, the
  same rule rig.render_frame uses to merge a mouth with the rendered channels; with no phonemes, the learned track.
The model runs on the whole sentence before playback (6x real time on one thread on this M1 Pro, measured 2026-12-01
while the voice session was also running; the package states 13x), with 0.16 s of audio ahead
of each frame, the lips' setting in the package's own documentation, and a fixed seed, so a sentence always gives the
same mouth.
"""
from __future__ import annotations

import os

import numpy as np

from engine.boundary.face_map import ARKIT_52
from engine.output.visemes import FPS

MODEL = "tiny"
AHEAD_S = 0.16
SEED = 0
MODES = ("viseme", "blend", "learned")
#: the articulatory channels kept from the learned output
MOUTH = tuple(n for n in ARKIT_52 if n.startswith("jaw") or (
    n.startswith("mouth") and not n.startswith(("mouthSmile", "mouthFrown", "mouthDimple"))))
_B = {n: i for i, n in enumerate(ARKIT_52)}
_lip = None


def _model():
    global _lip
    if _lip is None:
        from callable_lipsync import Arkit, LipSync
        _lip = (LipSync(MODEL, ahead=AHEAD_S, seed=SEED), Arkit(MODEL))
    return _lip


def learned(audio, fs: int) -> np.ndarray:
    """[n, 52] at 30 Hz (n = ceil(duration * 30)) from mono float audio at fs: the mouth and jaw channels only."""
    from scipy.signal import resample_poly
    from callable_lipsync import FPS as LIP_FPS, SAMPLE_RATE
    x = np.asarray(audio, np.float32).reshape(-1)
    g = np.gcd(int(fs), SAMPLE_RATE)
    x16 = resample_poly(x, SAMPLE_RATE // g, int(fs) // g).astype(np.float32) if fs != SAMPLE_RATE else x
    lip, ark = _model()
    lip.reset(seed=SEED)
    frames = np.concatenate([lip(x16[i:i + SAMPLE_RATE]) for i in range(0, len(x16), SAMPLE_RATE)] + [lip.flush()])
    w = ark(frames) if len(frames) else np.zeros((0, len(ark.names)), np.float32)
    n = int(np.ceil(len(x) / fs * FPS))
    out = np.zeros((n, len(ARKIT_52)), np.float32)
    if not len(w):
        return out
    t_src = (np.arange(len(w)) + 0.5) / LIP_FPS                 # a frame stands for its 40-ms span's centre
    t_dst = (np.arange(n) + 0.5) / FPS
    for name in MOUTH:
        if name in ark.index:
            out[:, _B[name]] = np.interp(t_dst, t_src, w[:, ark.index[name]])
    return np.clip(out, 0.0, 1.0)


def mouth(phones, audio, fs: int, mode: str | None = None) -> np.ndarray:
    """The sentence's mouth track under `mode` (default: $AFFECT_MOUTH, else "blend"), [n, 52] at 30 Hz; phones as for
    visemes.track (may be empty)."""
    from engine.output.visemes import track
    mode = mode or os.environ.get("AFFECT_MOUTH", "blend")
    if mode not in MODES:
        raise ValueError(f"mode must be one of {MODES}")
    dur = len(audio) / fs
    if mode == "viseme":
        return track(phones, dur)
    lt = learned(audio, fs)
    if mode == "learned" or not phones:
        return lt
    vt = track(phones, dur)
    n = min(len(vt), len(lt))
    out = vt.copy()
    out[:n] = np.maximum(vt[:n], lt[:n])
    return out
