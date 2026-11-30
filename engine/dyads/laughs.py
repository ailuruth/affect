"""Laugh onsets in movement (spec §3.2 q̂ target; INNATE qhat_target): E⁺ of (LP + CR)/2 above its 4-s trace
crosses the level, with a 3-7 Hz component of the jaw (RMS of the band over the next 1 s ≥ jaw_rms_min), at most
one onset per refractory period. Read from calibrated 30-Hz [LP, CR, JO]. The evaluation battery's E-laugh
instrument (eval/events.py) calls this with its own constants (spec §5.0); a test keeps the two sets equal.
"""
from __future__ import annotations

import numpy as np
from scipy.signal import butter, lfilter, sosfiltfilt

from engine.config.innate import ENTRIES

_Q = ENTRIES["qhat_target"].value
FPS30 = 30.0


def onsets(hi30_cal, level: float = _Q["level"], band=tuple(_Q["jaw_band_hz"]),
           jaw_min: float = _Q["jaw_rms_min"], refractory_s: float = _Q["refractory_s"],
           trace_tau_s: float = _Q["trace_tau_s"]) -> list:
    """[(onset time s, jaw test passed, E⁺ trace)] for every upward crossing of E⁺ of (LP + CR)/2 past `level`, at most
    one per refractory period. A smile onset is any of them; a laugh onset is one that also passes the 3-7 Hz jaw
    test (D149). The E⁺ trace is returned once, as the third element of each tuple."""
    hi30_cal = np.asarray(hi30_cal, dtype=float)
    x = (hi30_cal[:, 0] + hi30_cal[:, 1]) / 2
    if len(x) < 3 * int(FPS30):
        return []
    a = 1 - np.exp(-1 / (trace_tau_s * FPS30))
    e_pos = np.maximum(x - lfilter([a], [1, -(1 - a)], x), 0.0)
    jaw = sosfiltfilt(butter(2, list(band), btype="band", fs=FPS30, output="sos"), hi30_cal[:, 2])
    out, last_below, last = [], 0, -np.inf
    above = e_pos >= level
    for i in range(1, len(x)):
        if not above[i]:
            last_below = i
            continue
        if not above[i - 1] and (i - last_below) <= 1:
            if i / FPS30 - last < refractory_s:
                continue
            seg = jaw[i: i + int(FPS30)]
            jaw_ok = bool(seg.size and float(np.sqrt(np.mean(seg ** 2))) >= jaw_min)
            out.append((i / FPS30, jaw_ok, e_pos))
            last = i / FPS30
    return out


def laugh_onsets(hi30_cal, level: float = _Q["level"], band=tuple(_Q["jaw_band_hz"]),
                 jaw_min: float = _Q["jaw_rms_min"], refractory_s: float = _Q["refractory_s"],
                 trace_tau_s: float = _Q["trace_tau_s"]) -> list:
    """Laugh onset times (s) from calibrated 30-Hz [LP, CR, JO] rows."""
    hi30_cal = np.asarray(hi30_cal, dtype=float)
    x = (hi30_cal[:, 0] + hi30_cal[:, 1]) / 2
    if len(x) < 3 * int(FPS30):
        return []
    a = 1 - np.exp(-1 / (trace_tau_s * FPS30))
    e_pos = np.maximum(x - lfilter([a], [1, -(1 - a)], x), 0.0)
    jaw = sosfiltfilt(butter(2, list(band), btype="band", fs=FPS30, output="sos"), hi30_cal[:, 2])
    out, last_below = [], 0
    above = e_pos >= level
    for i in range(1, len(x)):
        if not above[i]:
            last_below = i
            continue
        if not above[i - 1] and (i - last_below) <= 1:
            if out and i / FPS30 - out[-1] < refractory_s:
                continue
            seg = jaw[i: i + int(FPS30)]
            if seg.size and float(np.sqrt(np.mean(seg ** 2))) >= jaw_min:
                out.append(i / FPS30)
    return out
