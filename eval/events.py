"""The event instruments of spec §5.0 on recorded dyads, by movement and words only, never a label. The engine never
imports this module (an import test); `engine/dyads/` calls it only to write the count report.

Each person is calibrated on the agent's scale (engine/dyads/calibrate.py) and his face read through the innate
inverse Π̃₀ (engine/routes/free_display.py) with the masked channels left out.
- E-trouble: an utterance after which the listener's masked face (LP, CR left out; BU is not in Seamless) reads
  V ≥ 0.4 within 0.5–5 s of its end, read as the window's mean (as E-need is). The spec's "within" also allows the
  window's maximum; the mean was chosen after the maximum marked 28 % of utterances, because momentary brow raises
  of attentive listeners cross 0.4 (D127).
- E-need: an utterance after which the speaker's own masked face reads V ≥ 0.4 over the next 20 s (mean).
- E-laugh: E⁺ of (LP + CR)/2 at 30 Hz (x minus its 4-s low-pass, positive part) crossing 0.25, with a 3–7 Hz
  JawDrop component (RMS over 1 s ≥ LAUGH_JAW_MIN).
- E-misfortune laugh: an E-laugh by the speaker within 3 s after his own E-trouble utterance ends.
- E-sentence-final laugh: an E-laugh onset within 1 s after a word that ends a sentence.
- E-opening: the first 10 s of a conversation with the listener's face valid.
- E-silence: mutual silence ≥ 2 s between the two people's words.
Utterances are the transcript's segments.
"""
from __future__ import annotations

import json
from pathlib import Path

import numpy as np
from scipy.signal import butter, lfilter, sosfiltfilt

from engine.config.channels import TABLE
from engine.dyads.calibrate import calibrate, person_of
from engine.routes.free_display import pi_tilde0
from eval import config as K

FPS10, FPS30 = 10.0, 30.0
MASK = ("LP", "CR")


def read_v_matrix(cols):
    """(column indices of u10 read by Π̃₀, the (n, 3) matrix) for the reduced columns, masked channels left out."""
    use = [i for i, c in enumerate(cols) if c in TABLE.codes and c not in MASK]
    present = [TABLE.index(cols[i]) for i in use]
    return use, pi_tilde0(present)


def v_series(u10_cal, cols) -> np.ndarray:
    use, M = read_v_matrix(cols)
    return np.clip(u10_cal[:, use] @ M, 0.0, 1.0)[:, 0]


def laugh_onsets(hi30_cal) -> list:
    """Onset times (s) of E-laughs from the calibrated 30-Hz [LP, CR, JO]."""
    x = (hi30_cal[:, 0] + hi30_cal[:, 1]) / 2
    a = 1 - np.exp(-1 / (4.0 * FPS30))
    e_pos = np.maximum(x - lfilter([a], [1, -(1 - a)], x), 0.0)
    if len(x) < 3 * int(FPS30):
        return []
    sos = butter(2, K.LAUGH_JAW_HZ, btype="band", fs=FPS30, output="sos")
    jaw = sosfiltfilt(sos, hi30_cal[:, 2])
    out, last_below = [], 0
    above = e_pos >= K.LAUGH_E_MIN
    for i in range(1, len(x)):
        if not above[i]:
            last_below = i
            continue
        if above[i] and not above[i - 1] and (i - last_below) <= 1:
            # a fresh crossing; refractory: the previous onset must be over
            if out and i / FPS30 - out[-1] < K.LAUGH_REFRACTORY_S:
                continue
            seg = jaw[i: i + int(FPS30)]
            if seg.size and float(np.sqrt(np.mean(seg ** 2))) >= K.LAUGH_JAW_MIN:
                out.append(i / FPS30)
    return out


def segments(tr) -> list:
    out = []
    for s in tr:
        if s.get("start") is None or s.get("end") is None:
            continue
        out.append((float(s["start"]), float(s["end"]), str(s.get("transcript", ""))))
    return out


def word_ends(tr) -> list:
    return [(str(w.get("word", "")), float(w["end"])) for s in tr for w in s.get("words", [])
            if w.get("end") is not None]


def count_pair(a: dict, b: dict) -> dict:
    """Event counts for one recorded conversation. a, b: {"u10", "valid10", "hi30", "cols", "tr", "scale"}."""
    c = {k: 0 for k in ("utterances", "trouble", "need", "laugh", "misfortune_laugh", "sentence_final_laugh",
                        "opening", "silence")}
    people = (a, b)
    for p in people:
        bsc, sig = p["scale"]
        cols = list(p["cols"])
        p["cal"] = calibrate(p["u10"].astype(float), bsc, sig, cols)
        hi_idx = [cols.index(x) for x in ("LP", "CR", "JO")]
        p["hi_cal"] = calibrate(p["hi30"].astype(float), bsc[hi_idx], sig[hi_idx], ["LP", "CR", "JO"])
        p["v"] = v_series(p["cal"], cols)
        p["laughs"] = laugh_onsets(p["hi_cal"])
        c["laugh"] += len(p["laughs"])
    for s, l in ((a, b), (b, a)):
        n_l = len(l["v"])
        trouble_ends = []
        for t0, t1, txt in segments(s["tr"]):
            c["utterances"] += 1
            i0, i1 = int((t1 + K.TROUBLE_WINDOW_S[0]) * FPS10), int((t1 + K.TROUBLE_WINDOW_S[1]) * FPS10)
            if i1 <= n_l and l["valid10"][i0:i1].any() and l["v"][i0:i1][l["valid10"][i0:i1]].mean() >= K.EVENT_V_MIN:
                c["trouble"] += 1
                trouble_ends.append(t1)
            j0, j1 = int(t1 * FPS10), int((t1 + K.NEED_WINDOW_S) * FPS10)
            vs = s["v"][j0:j1][s["valid10"][j0:j1]] if j1 <= len(s["v"]) else np.zeros(0)
            if vs.size and vs.mean() >= K.EVENT_V_MIN:
                c["need"] += 1
        for t in s["laughs"]:
            if any(0 <= t - te <= K.MISFORTUNE_LAG_S for te in trouble_ends):
                c["misfortune_laugh"] += 1
            if any(0 <= t - we <= K.SENTENCE_FINAL_S for w, we in word_ends(s["tr"]) if w.rstrip()[-1:] in ".?!"):
                c["sentence_final_laugh"] += 1
        k = int(K.OPENING_S * FPS10)
        if len(l["valid10"]) >= k and l["valid10"][:k].mean() >= 0.8:
            c["opening"] += 1
    words = sorted([(w[1]) for p in people for w in word_ends(p["tr"])])
    c["silence"] = int(sum(1 for x, y in zip(words, words[1:]) if y - x >= K.SILENCE_MIN_S))
    return c


def load(npz: Path) -> dict:
    z = np.load(npz, allow_pickle=False)
    tr_path = npz.with_suffix(".jsonl")
    tr = [json.loads(x) for x in tr_path.read_text().splitlines() if x.strip()] if tr_path.exists() else []
    return {"u10": z["u10"], "valid10": z["valid10"], "hi30": z["hi30"], "cols": [str(x) for x in z["cols"]],
            "tr": tr, "person": person_of(npz.stem)}
