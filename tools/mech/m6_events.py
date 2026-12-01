"""M6 stage B groundwork: each listener's onset processes, frame by frame (research/mechanism/measurements/
state-uptake.md §1, amendment v2.2). Per listener file (her side of an interaction), at 100-ms frames:
- V (voice): speech = VAD union timed words (D154); an onset is the first speech frame after >= 1 frame without; at risk
  at frame t when she was not speaking at t-1 (not inside her own segment); mark = log duration (s) of the segment the
  onset starts. Fold-independent.
- F (face), once per fold k, because the HMM is refitted in fold (part 8: research/data/m6/face_hmm_<stratum>.json): the
  filtered excursion posterior per group with fold k's fit; onsets at each theta_F (0.5 primary; 0.3, 0.7) by the
  at-risk rule (first crossing from below by any group allowed to trigger; not at risk again until the triggering
  group's posterior falls below theta_F); mark = the peak of the triggering group's standardised signal over the next
  2 s, with the group as a categorical mark. Groups the v2.2 guard stops do not trigger.
Writes research/data/m6/events/<stratum>/<file_id>.npz (never committed or uploaded): T, speech, v_frames, v_marks,
v_at_risk, and per fold k and theta: f{k}_{theta}_frames / _groups / _marks / _at_risk. Prints aggregate counts.
    uv run python -m tools.mech.m6_events --stratum naturalistic
"""
from __future__ import annotations

import argparse
import collections
import json
import time
from pathlib import Path

import numpy as np
from numba import njit

from engine.dyads import fit_lambda as FL
from engine.dyads.calibrate import person_of
from engine.dyads.fetch_vad import vad_path
from tools.mech import m6_face_hmm as H
from tools.mech.m6_folds import N_FOLDS, fold_of
from tools.mech.m6_stage_a import STEP, speech_frames
from tools.mechanism_wt0 import segments

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "research" / "data" / "m6" / "events"
MARK_WIN = 20                  # 2 s (spec §2 "mark window")


def voice(path: Path, n: int) -> dict:
    words = [(float(w["start"]), float(w["end"])) for s in segments(path) for w in s.get("words", [])
             if w.get("start") is not None and w.get("end") is not None]
    vp = vad_path(path.parent.parent.name, path.parent.name, path.stem)
    vad = [tuple(x) for x in json.loads(vp.read_text())] if vp.exists() else []
    sp = speech_frames(words, vad, n)
    prev = np.r_[False, sp[:-1]]
    on = np.flatnonzero(sp & ~prev)
    ends = np.flatnonzero(sp & ~np.r_[sp[1:], False]) + 1          # exclusive end of each segment
    dur = np.array([(ends[ends > t][0] - t) * STEP for t in on]) if len(on) else np.zeros(0)
    return {"speech": sp, "v_frames": on, "v_marks": np.log(dur), "v_at_risk": ~prev}


@njit(cache=True)
def face_onsets(P, theta, live):
    """F onsets and the at-risk mask: at risk while not inside an excursion; inside from an onset until the
    triggering group's posterior falls below theta. Only groups with live[g] trigger."""
    T, G = P.shape
    risk = np.ones(T, dtype=np.bool_)
    fr = []; gr = []
    inside = -1
    for t in range(1, T):
        if inside >= 0:
            if P[t, inside] < theta:
                inside = -1
            else:
                risk[t] = False
                continue
        for g in range(G):
            if live[g] and P[t - 1, g] < theta <= P[t, g]:
                fr.append(t); gr.append(g); inside = g
                break
    return np.array(fr, dtype=np.int64), np.array(gr, dtype=np.int64), risk


def face(G: np.ndarray, fits: dict) -> dict:
    out = {}
    for k in range(N_FOLDS):
        fk = fits[str(k)]
        P = np.stack([H.filtered_posterior(G[:, j], *[np.array(fk[g][q]) for q in ("pi", "A", "mu", "var")],
                                           fk[g]["excursion"]) for j, g in enumerate(H.GROUPS)], 1)
        live = np.array([fk[g]["triggers_onsets"] for g in H.GROUPS])
        for th in H.THETAS:
            fr, gr, risk = face_onsets(P, th, live)
            marks = np.array([np.nanmax(G[t: t + MARK_WIN, g]) if np.isfinite(G[t: t + MARK_WIN, g]).any()
                              else np.nan for t, g in zip(fr, gr)])
            key = f"f{k}_{th}"
            out |= {f"{key}_frames": fr, f"{key}_groups": gr, f"{key}_marks": marks, f"{key}_at_risk": risk}
    return out


def main(argv=None) -> int:
    a = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    a.add_argument("--stratum", choices=("naturalistic", "improvised"), required=True)
    x = a.parse_args(argv)
    t0 = time.time()
    fits = json.loads((ROOT / "research" / "data" / "m6" / f"face_hmm_{x.stratum}.json").read_text())["hmm"]
    paths, _ = FL.train_paths()
    paths = [p for p in paths if p.parent.parent.name == x.stratum]
    gdir = H.OUT / x.stratum
    out_dir = OUT / x.stratum
    out_dir.mkdir(parents=True, exist_ok=True)
    c = collections.Counter()
    minutes = 0.0
    for i, p in enumerate(paths):
        gf = gdir / f"{p.stem}.npz"
        if not gf.exists():
            c["no_face_groups"] += 1
            continue
        G = np.load(gf)["G"].astype(np.float64)
        ev = {"T": np.int64(len(G))} | voice(p, len(G)) | face(G, fits)
        np.savez(out_dir / f"{p.stem}.npz", **ev)
        own = fold_of(person_of(p.stem))
        c["v"] += len(ev["v_frames"])
        c["f_own_fold_0.5"] += len(ev[f"f{own}_0.5_frames"])
        c["files"] += 1
        minutes += len(G) * STEP / 60
        if (i + 1) % 2000 == 0:
            print(json.dumps({"files": i + 1, "of": len(paths), "min": round((time.time() - t0) / 60, 1)}), flush=True)
    print(json.dumps({"stratum": x.stratum, **c, "v_per_min": round(c["v"] / minutes, 3),
                      "f_per_min_own_fold_0.5": round(c["f_own_fold_0.5"] / minutes, 3),
                      "minutes": round(minutes, 1), "min": round((time.time() - t0) / 60, 1)}))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
