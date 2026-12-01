"""Per-sample checks, written into meta.json so every shard carries its own quality record.

Per participant: audio and video duration, face presence, frame-rate regularity, the released VAD's agreement with
the live energy VAD, words inside the audio, and `own_speech_jaw_contrast`: mean jawOpen while only this person
speaks minus while only the partner speaks (released VAD ∪ words). It should be positive; a negative value flags a
face that may not belong to the voice (a swapped or misaligned file). Between participants: audio and video
duration differences. Where the released Imitator reference exists: its frame count against our face frames, and the
lag and r that best align its JawDrop with our jawOpen (it flags a released stream that does not match its video).

Tried and dropped (research/data-prep/README.md §2): a lip-sync lag from jawOpen against the energy envelope, and an A/B
clock lag from the cross-correlation of the two energy envelopes. On the test sessions both gave r < 0.4 with lags at
the window edges: the released audio is bleed-suppressed, and jaw movement while listening swamps the speech signal.
"""
from __future__ import annotations

import json
from pathlib import Path

import numpy as np

MAX_LAG_S = 1.0


def best_lag(x: np.ndarray, y: np.ndarray, hop_s: float, max_lag_s: float = MAX_LAG_S, mask=None) -> tuple:
    """(lag_s, r): y shifted by lag best matches x (positive lag: y lags x). Pearson r at that lag."""
    n = min(len(x), len(y))
    x, y = np.asarray(x[:n], float), np.asarray(y[:n], float)
    m = np.isfinite(x) & np.isfinite(y) if mask is None else (np.asarray(mask[:n], bool) & np.isfinite(x) & np.isfinite(y))
    L = int(round(max_lag_s / hop_s))
    best = (np.nan, -np.inf)
    for k in range(-L, L + 1):
        if k >= 0:
            a, b, mm = x[: n - k], y[k:], m[: n - k] & m[k:]
        else:
            a, b, mm = x[-k:], y[: n + k], m[-k:] & m[: n + k]
        if mm.sum() < 50:
            continue
        a, b = a[mm], b[mm]
        if a.std() == 0 or b.std() == 0:
            continue
        r = float(np.corrcoef(a, b)[0, 1])
        if r > best[1]:
            best = (k * hop_s, r)
    return round(best[0], 3) if np.isfinite(best[0]) else None, (round(best[1], 3) if np.isfinite(best[1]) else None)


def _face_on(t_face, v, t_out):
    ok = np.isfinite(v)
    return np.interp(t_out, t_face[ok], v[ok]) if ok.sum() > 1 else np.full(len(t_out), np.nan)


def participant(d: Path, slot: str) -> dict:
    from training.data.face import ARKIT_52
    from training.data import words as W
    out = {}
    v = np.load(d / f"{slot}.voice.npz") if (d / f"{slot}.voice.npz").exists() else None
    f = np.load(d / f"{slot}.face.npz") if (d / f"{slot}.face.npz").exists() else None
    w = json.loads((d / f"{slot}.words.json").read_text()) if (d / f"{slot}.words.json").exists() else None
    if v is not None:
        n = len(v["energy_db"])
        out["audio_s"] = round(n * 0.01, 2)
        out["live_vad_share"] = round(float(v["vad"].mean()), 3)
        out["f0_voiced_share"] = round(float(v["voiced"].mean()), 3)
        out["energy_db_p5_p50_p95"] = np.percentile(v["energy_db"].astype(float), [5, 50, 95]).round(1).tolist()
        # a file with no speech at all (measured: V01_S0172_I00001223, both people, p5-p95 within 2 dB, no words)
        out["audio_silent"] = bool(out["energy_db_p5_p50_p95"][2] - out["energy_db_p5_p50_p95"][0] < 10.0)
    if f is not None:
        t = f["t"]
        out["video_s"] = round(float(t[-1] + np.median(np.diff(t))), 2) if len(t) > 1 else 0.0
        out["video_frames"] = int(len(t))
        out["fps_median"] = round(float(1 / np.median(np.diff(t))), 3) if len(t) > 1 else None
        out["frame_gaps_over_50ms"] = int((np.diff(t) > 0.05).sum())
        out["face_present"] = round(float(f["present"].mean()), 4)
        out["face_seconds"] = round(float(f["seconds"]), 1)
    if w is not None:
        segs = w["transcript"] or []
        tw = W.timed_words(segs)
        out["words"] = len(tw)
        out["words_untimed"] = sum(1 for s in segs for x in s["words"] if x.get("start") is None)
        out["vad_segments"] = len(w["vad"] or [])
        if v is not None:
            n = len(v["energy_db"])
            rel = W.speech_frames([], w["vad"] or [], n, step=0.01)
            out["released_vad_share"] = round(float(rel.mean()), 3)
            out["released_vs_live_vad_agree"] = round(float((rel == v["vad"]).mean()), 3)
            out["words_after_audio_end"] = sum(1 for a, b, _ in tw if b > n * 0.01 + 0.05)
    rp = d / f"{slot}.ref.npz"
    if rp.exists() and f is not None:
        r = np.load(rp)
        for ver in ("movement_v4", "movement"):
            k = f"{ver}.FAUValue"
            if k in r.files:
                fau = r[k]
                out[f"ref_{ver}_frames"] = int(fau.shape[0])
                jd = fau[:, 20].astype(float)          # JawDrop (README order; engine/dyads/reduce.py FAU_INDEX)
                tf = np.arange(len(jd)) / 30.0
                ours = _face_on(f["t"], np.where(f["present"], f["bs"][:, ARKIT_52.index("jawOpen")].astype(float), np.nan), tf)
                out[f"ref_{ver}_jaw_lag_s"], out[f"ref_{ver}_jaw_r"] = best_lag(jd, ours, 1 / 30.0, max_lag_s=0.5)
    return out


def sample(d: Path) -> dict:
    d = Path(d)
    out = {s: participant(d, s) for s in ("A", "B")}
    a, b = out["A"], out["B"]
    for k in ("audio_s", "video_s"):
        if k in a and k in b:
            out[f"{k}_diff_AB"] = round(a[k] - b[k], 3)
    from training.data import words as W
    from training.data.face import ARKIT_52
    sp = {}
    for sl in ("A", "B"):
        wp, fp = d / f"{sl}.words.json", d / f"{sl}.face.npz"
        if not (wp.exists() and fp.exists()):
            return out
        w = json.loads(wp.read_text())
        sp[sl] = (w, np.load(fp))
    for sl, other in (("A", "B"), ("B", "A")):
        f = sp[sl][1]
        n = len(f["t"])
        step = 1 / 30.0
        mine = W.speech_frames(W.timed_words(sp[sl][0]["transcript"] or []), sp[sl][0]["vad"] or [], n, step)
        theirs = W.speech_frames(W.timed_words(sp[other][0]["transcript"] or []), sp[other][0]["vad"] or [], n, step)
        jaw = f["bs"][:, ARKIT_52.index("jawOpen")].astype(float)
        ok = f["present"].astype(bool)
        a, b = ok & mine & ~theirs, ok & theirs & ~mine
        if a.sum() > 30 and b.sum() > 30:
            out[sl]["own_speech_jaw_contrast"] = round(float(jaw[a].mean() - jaw[b].mean()), 4)
    return out
