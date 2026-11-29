"""Breathing from the microphone (spec §1.2.4; design §3.17 item 15, S4: a sensor, knowing only).

His breathing enters H_id and Π̃'s reading of his activation; it sets no gain on any path to the agent's face.
Whether it is used at all (on, on in mutual silence only, or off) is the M1 branch of check 6, measured on his Mac
at his own scale.

Method (one INNATE entry, `breath_estimator`, generic engineering):
- 0.1-s frames; e = breath-band log energy (150–2000 Hz), h = high-band log energy (2–6 kHz), at 10 Hz.
- Rate: the autocorrelation of the detrended e over the trailing 30 s (at least 10 s), peak lag within 5–40 breaths
  a minute, refined by a parabola. Inhaled and exhaled air both make noise, so e can repeat twice per breath; the
  inhale is spectrally tilted toward the high band, so when the tilt h − e alternates at that lag (negative
  autocorrelation at the lag, positive at twice the lag) the period is doubled.
- Hold: the envelope stays within 3 dB of its own floor (10th percentile of the trailing 60 s) for 4 s.
- Depth: the envelope's standard deviation over the rate window, relative to its median over his trailing 10 min
  (his own rest), minus one.

Upper-body motion from the tracker's transform (the design's second source) joins when the page sends it (M2).
Synthetic signals in the tests check the mechanics only; they are not evidence about breathing.
"""
from __future__ import annotations

import numpy as np

from engine.config.innate import ENTRIES

_P = ENTRIES["breath_estimator"].value


def envelopes(audio, rate: int):
    """(t, e, h): frame centre times and the breath-band and high-band log energies (dB) at 1 / frame_s Hz."""
    x = np.asarray(audio, dtype=np.float64).reshape(-1)
    n = int(round(_P["frame_s"] * rate))
    frames = x[: len(x) // n * n].reshape(-1, n)
    spec = np.abs(np.fft.rfft(frames * np.hanning(n), axis=1)) ** 2
    f = np.fft.rfftfreq(n, 1.0 / rate)

    def band(lo, hi):
        return 10.0 * np.log10(spec[:, (f >= lo) & (f < hi)].sum(axis=1) + 1e-12)
    t = (np.arange(len(frames)) + 0.5) * _P["frame_s"]
    return t, band(*_P["band_hz"]), band(*_P["high_hz"])


def _autocorr(z, lags):
    z = z - z.mean()
    d = float(np.dot(z, z))
    if d <= 0:
        return np.zeros(len(lags))
    return np.array([float(np.dot(z[:-k], z[k:])) / d for k in lags])


def period_frames(e, h) -> float:
    """Breath period (frames) of one window, or nan."""
    lo = int(np.floor(60.0 / _P["rate_range_per_min"][1] / _P["frame_s"]))
    hi = int(np.ceil(60.0 / _P["rate_range_per_min"][0] / _P["frame_s"]))
    hi = min(hi, len(e) // 2)
    if hi <= lo + 2:
        return float("nan")
    lags = np.arange(1, hi + 2)
    ac = _autocorr(e, lags)
    peaks = [k for k in range(lo, hi) if ac[k - 1] >= ac[k - 2] and ac[k - 1] >= ac[k] and ac[k - 1] > 0]
    if not peaks:
        return float("nan")
    k = max(peaks, key=lambda q: ac[q - 1])
    a, b, c = ac[k - 2], ac[k - 1], ac[k]
    den = a - 2 * b + c
    lag = k + (0.5 * (a - c) / den if den < 0 else 0.0)
    if 2 * k < len(e) // 2:
        tilt = _autocorr(h - e, np.array([k, 2 * k]))
        if tilt[0] < 0 < tilt[1]:
            lag *= 2.0
    return float(lag)


def estimate(audio, rate: int) -> dict:
    """{"t", "rate_per_min", "hold", "depth"} at 10 Hz, each from the trailing windows only (usable live). Times
    before `rate_min_s` of audio are left out."""
    t, e, h = envelopes(audio, rate)
    fs = 1.0 / _P["frame_s"]
    w, w_min = int(_P["rate_window_s"] * fs), int(_P["rate_min_s"] * fs)
    wf, wh, wr = int(_P["floor_window_s"] * fs), int(_P["hold_min_s"] * fs), int(_P["rest_window_s"] * fs)
    out = {"t": [], "rate_per_min": [], "hold": [], "depth": []}
    sds, last_rate = [], float("nan")
    for i in range(w_min - 1, len(e)):
        seg_e, seg_h = e[max(0, i + 1 - w): i + 1], h[max(0, i + 1 - w): i + 1]
        if (i + 1 - w_min) % int(fs) == 0 or np.isnan(last_rate):     # the rate is re-estimated once a second
            lag = period_frames(seg_e, seg_h)
            last_rate = 60.0 / (lag * _P["frame_s"]) if lag == lag else last_rate
        floor = np.percentile(e[max(0, i + 1 - wf): i + 1], _P["floor_pct"])
        recent = e[max(0, i + 1 - wh): i + 1]
        hold = bool(len(recent) == wh and recent.max() - floor < _P["hold_db"])
        sd = float(seg_e.std())
        sds.append(sd)
        rest = float(np.median(sds[-wr:]))
        out["t"].append(float(t[i]))
        out["rate_per_min"].append(float(last_rate))
        out["hold"].append(hold)
        out["depth"].append(sd / rest - 1.0 if rest > 0 else 0.0)
    return out


def feature(est: dict) -> np.ndarray:
    """breath[2] at 10 Hz (store schema `breath`): rate per minute and depth above his own rest."""
    return np.stack([np.asarray(est["rate_per_min"], dtype=float), np.asarray(est["depth"], dtype=float)], axis=1)
