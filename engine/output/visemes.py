"""The viseme track (spec §1.7): the mouth's own articulation while the agent speaks, from the TTS's phonemes and
their times (engine/output/tts.py), as 52 ARKit blendshapes at 30 Hz. Innate body (INNATE viseme_shapes): each
phoneme class has one mouth shape, the same for every word; nothing here reads any state. The rig takes, per
blendshape, the larger of this and the rendered channels (engine/output/rig.py).

Phonemes are Kokoro's (misaki) notation: capital letters are diphthongs (O oʊ, W aʊ, I aɪ, A eɪ, Y ɔɪ); stress marks
and punctuation carry no shape. A word's phonemes are spread evenly over its span; shapes are interpolated between
their centres; a gap longer than gap_s between words relaxes the mouth.
"""
from __future__ import annotations

import numpy as np

from engine.boundary.face_map import ARKIT_52
from engine.config.innate import ENTRIES

_V = ENTRIES["viseme_shapes"].value
_CLASS = {ch: c for c, chars in _V["classes"].items() for ch in chars}
_B = {n: i for i, n in enumerate(ARKIT_52)}
FPS = 30.0


def shape(ph: str):
    """The 52-vector of one phoneme symbol, or None for marks without a shape."""
    if not ph.strip() or ph in "ˈˌː.,?!;:'-":
        return None
    v = np.zeros(52)
    for name, x in _V["shapes"][_CLASS.get(ph, "other")].items():
        v[_B[name]] = x
    return v


def track(phones, duration_s: float) -> np.ndarray:
    """phones: [(phoneme string of a word, t_start, t_end)] -> [n, 52] at 30 Hz over duration_s."""
    n = max(1, int(np.ceil(duration_s * FPS)))
    keys = [(0.0, np.zeros(52))]
    last_end = 0.0
    for ph, t0, t1 in sorted(phones, key=lambda x: x[1]):
        shapes = [s for s in (shape(c) for c in ph) if s is not None]
        if not shapes or t1 <= t0:
            continue
        if t0 - last_end > _V["gap_s"]:
            keys += [(last_end, np.zeros(52)), (t0, np.zeros(52))]
        step = (t1 - t0) / len(shapes)
        keys += [(t0 + (i + 0.5) * step, s) for i, s in enumerate(shapes)]
        last_end = t1
    keys += [(last_end + _V["gap_s"], np.zeros(52)), (duration_s, np.zeros(52))]
    times = np.array([k[0] for k in keys])
    vals = np.stack([k[1] for k in keys])
    order = np.argsort(times, kind="stable")
    times, vals = times[order], vals[order]
    t = np.arange(n) / FPS
    return np.stack([np.interp(t, times, vals[:, j]) for j in range(52)], axis=1)
