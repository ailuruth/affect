"""Reference for D181 step 3 (research/pipelines/adopt-audio-face.md): the learned mouth for one synthesised sentence,
as the engine's viseme track is shaped, so it can replace `track(s["phones"], ...)` in engine/voice/live.py.

Not engine code: a tested reference the voice and Ailurini sessions can copy. It lives under research/pipelines/ only.

- Input: the sentence's audio as the voice path holds it (float, any rate; Ming and Kokoro give 24 kHz).
- Output: [n, 52] at 30 Hz in engine.boundary.face_map.ARKIT_52 order, n = ceil(duration * 30), the shape
  engine/output/visemes.track returns, so engine/output/rig.render_frame takes it unchanged.
- Only mouth and jaw channels are kept (MOUTH). callable-lipsync also drives brows, blinks, gaze, smiles and the head
  from speech; those must come from the engine, not from speech statistics (brief, Principle 2), so they are zeroed.
  Smile, frown and dimple are left out of MOUTH for the same reason.
- callable-lipsync (Apache-2.0, PyPI callable-lipsync 0.3.1) gives 25-fps FLAME frames; its own Arkit converter gives
  51 ARKit weights (no tongueOut); they are linearly resampled to 30 Hz.
"""
from __future__ import annotations

import numpy as np
from scipy.signal import resample_poly

FPS = 30.0
MOUTH = (
    "jawOpen", "jawForward", "jawLeft", "jawRight", "mouthClose", "mouthFunnel", "mouthPucker", "mouthLeft",
    "mouthRight", "mouthRollLower", "mouthRollUpper", "mouthShrugLower", "mouthShrugUpper", "mouthPressLeft",
    "mouthPressRight", "mouthLowerDownLeft", "mouthLowerDownRight", "mouthUpperUpLeft", "mouthUpperUpRight",
    "mouthStretchLeft", "mouthStretchRight",
)


class LearnedMouth:
    def __init__(self, arkit_52, model: str = "tiny", ahead: float = 0.16, seed: int = 0, gain: float = 1.0):
        from callable_lipsync.arkit import Arkit
        self.names = list(arkit_52)
        self.model, self.ahead, self.seed, self.gain = model, ahead, seed, gain
        self.conv = Arkit(model)
        src = {n: i for i, n in enumerate(self.conv.names)}
        # (index in the 52, index in callable's 51) for the kept channels
        self.pairs = [(self.names.index(n), src[n]) for n in MOUTH if n in src and n in self.names]

    def __call__(self, audio, fs: int) -> np.ndarray:
        from callable_lipsync import animate
        x = np.asarray(audio, np.float32).reshape(-1)
        g = np.gcd(16000, int(fs))
        a16 = resample_poly(x, 16000 // g, int(fs) // g).astype(np.float32) if fs != 16000 else x
        dur = len(x) / fs
        n = max(1, int(np.ceil(dur * FPS)))
        out = np.zeros((n, len(self.names)))
        fr = animate(a16, model=self.model, ahead=self.ahead, seed=self.seed)
        if not len(fr):
            return out
        w = self.conv(fr)                                    # (m, 51) at 25 fps
        t_src = np.arange(len(w)) / 25.0
        t = np.arange(n) / FPS
        for i52, i51 in self.pairs:
            out[:, i52] = np.clip(self.gain * np.interp(t, t_src, w[:, i51]), 0.0, 1.0)
        return out
