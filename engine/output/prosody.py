"""WORLD re-rendering of the agent's speech (spec §1.7; S50): the TTS says the words in its fixed voice; this sets
the phrase's pitch level and range, loudness and rate from the agent's own phrase targets, each a channel value
inside its own limit (F0, FR, EN, RT; the pause factor PAU goes to the chunk joiner in tts.py).

F0(t) = F0_agent · exp(level + range · template(t)), with
- F0_agent the voice's own median F0 and s its spread (log units), measured once from the voice's own speech;
- level = F0 · spread_per_unit · s, range = clip(1 + FR · spread_per_unit, range_floor, 2);
- template(t) the innate phrase contour (statement or question, by question form only) over the voiced span.
Loudness: RMS scaled by exp(EN · spread_per_unit · s_EN) about the voice's own level. Rate: the WORLD frames are
re-timed by 1 / (1 + RT · spread_per_unit · s_RT) (faster for RT > 0). Every value enters already bounded: the
targets are rendered channels (each under its ceiling), and this module only maps them to the voice's own scale.
"""
from __future__ import annotations

import numpy as np

from engine.config.innate import ENTRIES

_R = ENTRIES["voice_render"].value
_SHAPES = ENTRIES["voice_template_shapes"].value


def template(kind: str, n: int) -> np.ndarray:
    pts = np.asarray(_SHAPES[kind], dtype=float)
    return np.interp(np.linspace(0.0, 1.0, max(n, 1)), pts[:, 0], pts[:, 1])


def analyse(x, fs: int):
    import pyworld
    x = np.asarray(x, dtype=np.float64)
    f0, t = pyworld.harvest(x, fs, frame_period=_R["frame_ms"])
    sp = pyworld.cheaptrick(x, f0, t, fs)
    ap = pyworld.d4c(x, f0, t, fs)
    return f0, sp, ap


def voice_scale(x, fs: int) -> dict:
    """The voice's own pitch median and spread (log), loudness, from a stretch of its speech."""
    f0, _, _ = analyse(x, fs)
    lf = np.log(f0[f0 > 0])
    return {"f0_median": float(np.exp(np.median(lf))), "f0_spread": float(np.std(lf)),
            "rms": float(np.sqrt(np.mean(np.asarray(x, float) ** 2)))}


def render(x, fs: int, scale: dict, targets: dict, kind: str = "statement", s_en: float = 0.15,
           s_rt: float = 0.1) -> tuple:
    """(audio, time factor). targets: F0, FR, EN, RT in channel units (0 = the voice's own habit)."""
    import pyworld
    f0, sp, ap = analyse(x, fs)
    k = _R["spread_per_unit"]
    level = float(targets.get("F0", 0.0)) * k * scale["f0_spread"]
    rng = float(np.clip(1.0 + float(targets.get("FR", 0.0)) * k, _R["range_floor"], 2.0))
    voiced = f0 > 0
    idx = np.flatnonzero(voiced)
    new = np.zeros_like(f0)
    if idx.size:
        tpl = np.zeros_like(f0)
        tpl[idx[0]: idx[-1] + 1] = template(kind, idx[-1] - idx[0] + 1)
        # keep the voice's own micro-contour around its median, then set level, range and the phrase contour
        own = np.log(np.maximum(f0, 1e-6)) - np.log(scale["f0_median"])
        new[voiced] = scale["f0_median"] * np.exp(level + rng * (tpl[voiced] + 0.5 * own[voiced]))
    factor = 1.0 / (1.0 + float(targets.get("RT", 0.0)) * k * s_rt)
    n2 = max(2, int(round(len(f0) * factor)))
    src = np.linspace(0, len(f0) - 1, n2)
    i0 = np.floor(src).astype(int)
    f0w = np.where(voiced[i0], new[i0], 0.0)
    spw = np.ascontiguousarray(sp[i0])
    apw = np.ascontiguousarray(ap[i0])
    y = pyworld.synthesize(f0w, spw, apw, fs, frame_period=_R["frame_ms"])
    gain = np.exp(float(targets.get("EN", 0.0)) * k * s_en)
    rms = np.sqrt(np.mean(y ** 2)) or 1.0
    y = y * (scale["rms"] * gain / rms)
    return np.clip(y, -1.0, 1.0).astype(np.float32), factor
