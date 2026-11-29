"""Voice features, "GeMAPS-lite" (spec §1.2.4; Principle 1: continuous prosody, no labels). Run in the `voice`
process on his 16-kHz microphone audio after the page's echo canceller.

Everything here is a physical measurement; the mapping to the agent's scale (his own median and spread, as for a
recorded person, spec §3.1) is the calibration's job, not this module's. One INNATE entry, `voice_features`.

Per 10-ms hop (100 Hz):
- F0 (pyworld `dio` + `stonemask`), in semitones re 100 Hz, nan when unvoiced; RMS energy in dB;
- VAD: energy more than 9 dB above his own floor (10th percentile of the trailing 30 s), held 0.2 s;
- burst energy BU: energy above the floor over a 30-dB span, in [0, 1];
- r: the share of the amplitude envelope's modulation power (inside speech) in 4–6 Hz among 1–12 Hz, over the
  trailing 1 s, times its modulation index (std / mean, full at 0.3), in [0, 1]: a depth, so a steady voice reads 0;
- q: the tilt (4–8 kHz against 0.5–2 kHz) of unvoiced vocal noise, through a logistic centred at −6 dB, in [0, 1];
  inhaled noise is tilted higher;
- BRE: unvoiced vocal energy over the same 30-dB span; a_on: the rise of the energy envelope, in [0, 1].
Per phrase (speech separated by gaps of at least 0.25 s; a turn ends at a gap of 1 s), at its end:
- F0 level (median), FR (90th − 10th percentile, semitones), EN (mean dB), RT (syllable-rate proxy: peaks of the
  3–8 Hz energy envelope per voiced second), PAU (mean gap inside the turn), LAT (from the agent's speech end to his
  turn's start, when given).
The burst split (innate reflex S42) is `burst_split`; s_cry comes from his face (BI, LD).
"""
from __future__ import annotations

import math

import numpy as np
from scipy.signal import butter, find_peaks, sosfiltfilt

from engine.config.innate import ENTRIES

_P = ENTRIES["voice_features"].value
_BROW = ENTRIES["burst_split_brow_gain"].value
PHRASE_FIELDS = ("F0", "FR", "EN", "RT", "PAU", "LAT")


def _band_energy(spec, f, lo, hi):
    return spec[:, (f >= lo) & (f < hi)].sum(axis=1)


def frames(audio, rate: int = 16000) -> dict:
    """The 100-Hz frame features of a stretch of audio (arrays of one length)."""
    import pyworld
    x = np.asarray(audio, dtype=np.float64).reshape(-1)
    hop = int(round(_P["hop_s"] * rate))
    n = len(x) // hop
    x = x[: n * hop]
    f0, t = pyworld.dio(x, rate, f0_floor=_P["f0_floor_hz"], f0_ceil=_P["f0_ceil_hz"],
                        frame_period=1000.0 * _P["hop_s"])
    f0 = pyworld.stonemask(x, f0, t, rate)[:n]
    if len(f0) < n:
        f0 = np.concatenate([f0, np.zeros(n - len(f0))])
    fr = x.reshape(n, hop)
    win = np.hanning(2 * hop)
    padded = np.concatenate([x, np.zeros(hop)])
    spec = np.abs(np.fft.rfft(np.stack([padded[i * hop: i * hop + 2 * hop] * win for i in range(n)]), axis=1)) ** 2
    fq = np.fft.rfftfreq(2 * hop, 1.0 / rate)
    energy_db = 10.0 * np.log10(np.mean(fr ** 2, axis=1) + 1e-12)
    voiced = f0 > 0
    semis = np.where(voiced, 12.0 * np.log2(np.maximum(f0, 1e-9) / _P["f0_ref_hz"]), np.nan)
    fs_hop = 1.0 / _P["hop_s"]
    wf = int(_P["vad_floor_window_s"] * fs_hop)
    floor = np.array([np.percentile(energy_db[max(0, i + 1 - wf): i + 1], _P["vad_floor_pct"]) for i in range(n)])
    above = energy_db - floor
    raw_vad = above > _P["vad_above_db"]
    hang = int(_P["vad_hang_s"] * fs_hop)
    vad = raw_vad.copy()
    last = -10 ** 9
    for i in range(n):
        if raw_vad[i]:
            last = i
        vad[i] = i - last <= hang
    bu = np.clip(above / _P["energy_span_db"], 0.0, 1.0) * vad
    # r: 4-6 Hz share of the modulation power of the amplitude envelope inside speech, trailing window. (Not of BU,
    # which is clipped at the top of its span: a loud burst over a quiet floor reads flat there.)
    amp = np.power(10.0, energy_db / 20.0) * vad
    wa = int(_P["am_window_s"] * fs_hop)
    fam = np.fft.rfftfreq(wa, _P["hop_s"])
    band = (fam >= _P["am_band_hz"][0]) & (fam <= _P["am_band_hz"][1])
    total = (fam >= _P["am_total_hz"][0]) & (fam <= _P["am_total_hz"][1])
    r = np.zeros(n)
    hw = np.hanning(wa)
    for i in range(wa - 1, n):
        seg = amp[i + 1 - wa: i + 1]
        if seg.max() <= 0:
            continue
        pw = np.abs(np.fft.rfft((seg - seg.mean()) * hw)) ** 2
        tot = pw[total].sum()
        depth = min(1.0, float(seg.std() / seg.mean()) / _P["am_depth_full"]) if seg.mean() > 0 else 0.0
        r[i] = float(pw[band].sum() / tot) * depth if tot > 0 else 0.0
    lo, hi = _band_energy(spec, fq, *_P["tilt_low_hz"]), _band_energy(spec, fq, *_P["tilt_high_hz"])
    tilt_db = 10.0 * np.log10((hi + 1e-12) / (lo + 1e-12))
    unv = vad & ~voiced
    q = np.where(unv, 1.0 / (1.0 + np.exp(-(tilt_db - _P["tilt_mid_db"]) / _P["tilt_span_db"])), 0.0)
    bre = np.where(unv, np.clip(above / _P["energy_span_db"], 0.0, 1.0), 0.0)
    rise = np.concatenate([[0.0], np.diff(energy_db)])
    a_on = np.clip(rise / _P["energy_span_db"], 0.0, 1.0) * vad
    return {"t": (np.arange(n) + 0.5) * _P["hop_s"], "f0_semitones": semis, "energy_db": energy_db, "vad": vad,
            "voiced": voiced, "BU": bu, "r": r, "q": q, "BRE": bre, "a_on": a_on}


def burst_split(bu, r, q, bi, ld):
    """Innate reflex S42: BU_L = BU r (1 - max(q, s_cry)), BU_S = BU - BU_L, s_cry = min(1, 2 sqrt(BI LD))."""
    s_cry = np.minimum(1.0, _BROW * np.sqrt(np.maximum(np.asarray(bi) * np.asarray(ld), 0.0)))
    bu_l = np.asarray(bu) * np.asarray(r) * (1.0 - np.maximum(q, s_cry))
    return bu_l, np.asarray(bu) - bu_l


def segments(vad, gap_s: float) -> list:
    """(start, end) hop indices of speech runs joined across gaps shorter than gap_s."""
    gap = int(round(gap_s / _P["hop_s"]))
    idx = np.flatnonzero(np.asarray(vad))
    if idx.size == 0:
        return []
    out, a, b = [], idx[0], idx[0]
    for i in idx[1:]:
        if i - b > gap:
            out.append((int(a), int(b) + 1))
            a = i
        b = i
    out.append((int(a), int(b) + 1))
    return out


def _syllables_per_s(energy_db, voiced) -> float:
    fs_hop = 1.0 / _P["hop_s"]
    if len(energy_db) < int(0.3 * fs_hop):
        return float("nan")
    env = np.power(10.0, energy_db / 20.0)
    sos = butter(2, _P["syllable_band_hz"], btype="band", fs=fs_hop, output="sos")
    try:
        e = sosfiltfilt(sos, env)
    except ValueError:
        return float("nan")
    peaks, _ = find_peaks(e, distance=max(1, int(_P["syllable_min_gap_s"] * fs_hop)))
    secs = max(float(np.sum(voiced)) / fs_hop, 1e-6)
    return float(len(peaks) / secs)


def phrases(fr: dict, agent_speech_end_s: float | None = None) -> list:
    """Phrase-level features [F0, FR, EN, RT, PAU, LAT] for each phrase, with its (t_start, t_end)."""
    out = []
    hop = _P["hop_s"]
    turns = segments(fr["vad"], _P["turn_gap_s"])
    for ta, tb in turns:
        inner = segments(fr["vad"][ta:tb], _P["phrase_gap_s"])
        gaps = [(nxt[0] - prev[1]) * hop for prev, nxt in zip(inner[:-1], inner[1:])]
        pau = float(np.mean(gaps)) if gaps else 0.0
        lat = (ta * hop - agent_speech_end_s) if agent_speech_end_s is not None and ta * hop >= agent_speech_end_s \
            else float("nan")
        for a, b in inner:
            a, b = a + ta, b + ta
            st = fr["f0_semitones"][a:b]
            v = st[~np.isnan(st)]
            f0 = float(np.median(v)) if v.size else float("nan")
            rng = float(np.percentile(v, 90) - np.percentile(v, 10)) if v.size >= 5 else float("nan")
            en = float(np.mean(fr["energy_db"][a:b]))
            rt = _syllables_per_s(fr["energy_db"][a:b], fr["voiced"][a:b])
            out.append({"t_start": a * hop, "t_end": b * hop,
                        "features": [f0, rng, en, rt, pau, lat if (a == ta) else float("nan")]})
    return out


def to_rate(x, out_hz: float | None = None):
    """A 100-Hz frame stream resampled to the 30-Hz output rate by block means (nan-aware)."""
    out_hz = out_hz or _P["out_hz"]
    x = np.asarray(x, dtype=float)
    step = 1.0 / _P["hop_s"] / out_hz
    m = int(math.floor(len(x) / step))
    edges = np.floor(np.arange(m + 1) * step).astype(int)
    return np.array([np.nanmean(x[edges[i]:edges[i + 1]]) if edges[i + 1] > edges[i] else np.nan for i in range(m)])
