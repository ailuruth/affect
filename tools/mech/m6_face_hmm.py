"""M6 stage A: the face-onset (F) process's HMM fit, outcome-blind, on splits_v3 train
(research/mechanism/measurements/state-uptake.md §1 "(F) Face onsets", §2 constants, §5 cross-fit).
Per listener file (her side of an interaction), at 10 Hz:
- listening frames: valid face frames with no VAD-union-words speech of hers, with a 0.5-s margin (5 frames);
- six channel groups, those of M3 (partner-specificity-source.md, "Six fixed channel groups"):
    smile = mean of LP, CR, DIM; brow = BI, BO, BL; lids = UL, LT (members standardised per person over her listening
    frames); head pitch, head yaw = 1-4 Hz power of HP, YAW in a causal 2-s window (amendment v2.2: power, not its
    log); gaze = norm of the deviation of (gaze0, gaze1) from her listening-frame mean;
- each group robustly standardised per person over her listening frames: (x - median) / (1.4826 MAD) (amendment v2.2,
  2026-11-30T23:32Z, replacing the rank-normal transform, which made the HMM split equal halves; part 7).
Per fold (5, person-disjoint; tools/mech/m6_folds.py), per group: a two-state Gaussian HMM fitted by EM on the
listening runs of the training side (every interaction touching a held-out person excluded, in both roles), on a
seeded subsample of at most FIT_FRAMES frames (declared). The excursion state is the one with the larger variance.
Then, for every file, with its listener's held-out-fold model: the filtered (forward-only) excursion posterior per
group, and F onsets (first frame any group's posterior crosses theta_F from below; not at risk again until that group's
posterior falls below theta_F) at theta_F = 0.5 (primary), 0.3 and 0.7. The v2.2 guard: a group whose fold fit has an
excursion share > 0.45 or an sd ratio (excursion / base) < 1.5 does not trigger F onsets in that fold (its posterior
still enters f_t). Reported: per fold and group the base and excursion sd, the excursion share and the guard; onset
counts and rates; the within-person p10-p90 range of interaction-level F rates (as for m). Aggregates only.
Group signals are kept for stages B-D as research/data/m6/face_groups/<stratum>/<file_id>.npz (float16; never
committed or uploaded).
    uv run python -m tools.mech.m6_face_hmm --stratum naturalistic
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
from tools.mech.m6_folds import N_FOLDS, fold_of
from tools.mech.m6_stage_a import STEP, speech_frames
from tools.mechanism_wt0 import segments

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "research" / "data" / "m6" / "face_groups"
GROUPS = ("smile", "brow", "lids", "head_pitch", "head_yaw", "gaze")
MEMBERS = {"smile": ("LP", "CR", "DIM"), "brow": ("BI", "BO", "BL"), "lids": ("UL", "LT")}
MARGIN = 5                     # 0.5 s listening-frame margin (spec §2)
WIN = 20                       # causal 2-s window for the 1-4 Hz power (spec §2)
THETAS = (0.5, 0.3, 0.7)       # theta_F primary, then the sweep
FIT_FRAMES = 4_000_000         # per fold and group: seeded subsample of the training side's listening frames
EM_ITERS = 60


# ------------------------------------------------------------------------------------------------ signals
def band_power(x: np.ndarray) -> np.ndarray:
    """Power in 1-4 Hz over a causal 2-s window at 10 Hz (bins 1.0, 1.5, ..., 4.0 Hz of a 20-point FFT; constant
    detrend, as Welch). Amendment v2.2: power, not its log, so a nod stays a heavy-tailed burst."""
    out = np.full(len(x), np.nan)
    if len(x) < WIN:
        return out
    w = np.lib.stride_tricks.sliding_window_view(x, WIN)
    w = w - w.mean(1, keepdims=True)
    p = np.abs(np.fft.rfft(w, axis=1)) ** 2
    out[WIN - 1:] = p[:, 2:9].sum(1)
    return out


def listening(path: Path, n: int, valid: np.ndarray) -> np.ndarray:
    words = [(float(w["start"]), float(w["end"])) for s in segments(path) for w in s.get("words", [])
             if w.get("start") is not None and w.get("end") is not None]
    vp = vad_path(path.parent.parent.name, path.parent.name, path.stem)
    vad = [tuple(x) for x in json.loads(vp.read_text())] if vp.exists() else []
    sp = speech_frames(words, vad, n)
    near = np.convolve(sp.astype(float), np.ones(2 * MARGIN + 1), mode="same") > 0
    return valid & ~near


def robust_standardise(v: np.ndarray, ref: np.ndarray) -> np.ndarray:
    """(v - median) / (1.4826 MAD), both over ref (her listening values); amendment v2.2."""
    r = ref[np.isfinite(ref)]
    if len(r) < 20:
        return np.full(len(v), np.nan)
    med = np.median(r)
    mad = 1.4826 * np.median(np.abs(r - med))
    return (v - med) / max(mad, 1e-9)


def person_signals(paths: list) -> dict:
    """{file_id: (G [T, 6] rank-normal group signals, listen [T] bool)} for one person's files."""
    raw, lis = {}, {}
    for p in paths:
        z = np.load(p, allow_pickle=False)
        cols = [str(c) for c in z["cols"]]
        u = z["u10"].astype(np.float64)
        valid = z["valid10"].astype(bool) & np.isfinite(u).all(1)
        u[~valid] = np.nan
        raw[p.stem] = (u, cols)
        lis[p.stem] = listening(p, len(u), valid)
    cols = next(iter(raw.values()))[1]
    ci = {c: i for i, c in enumerate(cols)}
    L = np.concatenate([raw[k][0][lis[k]] for k in raw])            # her listening frames, all her files
    mu, sd = np.nanmean(L, 0), np.nanstd(L, 0) + 1e-9
    gaze_mu = mu[[ci["gaze0"], ci["gaze1"]]]
    sig = {}
    for k, (u, _) in raw.items():
        zc = (u - mu) / sd
        g = np.empty((len(u), 6))
        for j, name in enumerate(GROUPS[:3]):
            g[:, j] = zc[:, [ci[m] for m in MEMBERS[name]]].mean(1)
        g[:, 3] = band_power(np.nan_to_num(u[:, ci["HP"]], nan=np.nanmean(u[:, ci["HP"]])))
        g[:, 4] = band_power(np.nan_to_num(u[:, ci["YAW"]], nan=np.nanmean(u[:, ci["YAW"]])))
        g[:, 5] = np.linalg.norm(u[:, [ci["gaze0"], ci["gaze1"]]] - gaze_mu, axis=1)
        inval = ~np.isfinite(u).all(1)
        if inval.any():                                           # a window touching an invalid frame is invalid
            bad = np.convolve(inval.astype(float), np.ones(WIN), mode="full")[: len(u)] > 0
            g[bad, 3:5] = np.nan
        g[inval] = np.nan
        sig[k] = g
    out = {}
    for j in range(6):
        ref = np.concatenate([sig[k][lis[k], j] for k in sig])
        for k in sig:
            sig[k][:, j] = robust_standardise(sig[k][:, j], ref)
    for k in sig:
        out[k] = (sig[k].astype(np.float32), lis[k])
    return out


# ------------------------------------------------------------------------------------------------ HMM
@njit(cache=True)
def _em_pass(x, starts, pi, A, mu, var):
    """One EM step of a 2-state 1-D Gaussian HMM over sequences x[starts[i]:starts[i+1]] (scaled forward-backward).
    Returns new (pi, A, mu, var) and the log-likelihood."""
    K = 2
    g_sum = np.zeros(K); g_x = np.zeros(K); g_xx = np.zeros(K); g0 = np.zeros(K); xi = np.zeros((K, K))
    ll = 0.0
    for s in range(len(starts) - 1):
        a, b = starts[s], starts[s + 1]
        T = b - a
        if T < 2:
            continue
        al = np.empty((T, K)); be = np.empty((T, K)); c = np.empty(T); e = np.empty((T, K))
        for t in range(T):
            for k in range(K):
                d = x[a + t] - mu[k]
                e[t, k] = np.exp(-0.5 * d * d / var[k]) / np.sqrt(2 * np.pi * var[k]) + 1e-300
        for k in range(K):
            al[0, k] = pi[k] * e[0, k]
        c[0] = al[0].sum(); al[0] /= c[0]
        for t in range(1, T):
            for k in range(K):
                al[t, k] = (al[t - 1, 0] * A[0, k] + al[t - 1, 1] * A[1, k]) * e[t, k]
            c[t] = al[t].sum(); al[t] /= c[t]
        be[T - 1] = 1.0
        for t in range(T - 2, -1, -1):
            for k in range(K):
                be[t, k] = (A[k, 0] * e[t + 1, 0] * be[t + 1, 0] + A[k, 1] * e[t + 1, 1] * be[t + 1, 1]) / c[t + 1]
        for t in range(T):
            ll += np.log(c[t])
            for k in range(K):
                gk = al[t, k] * be[t, k]
                g_sum[k] += gk; g_x[k] += gk * x[a + t]; g_xx[k] += gk * x[a + t] * x[a + t]
                if t == 0:
                    g0[k] += gk
            if t < T - 1:
                for i in range(K):
                    for j in range(K):
                        xi[i, j] += al[t, i] * A[i, j] * e[t + 1, j] * be[t + 1, j] / c[t + 1]
    npi = g0 / g0.sum()
    nA = np.empty((K, K))
    for i in range(K):
        nA[i] = xi[i] / xi[i].sum()
    nmu = g_x / g_sum
    nvar = np.maximum(g_xx / g_sum - nmu * nmu, 1e-4)
    return npi, nA, nmu, nvar, ll


def fit_hmm(x: np.ndarray, starts: np.ndarray, iters: int = EM_ITERS) -> dict:
    """2-state Gaussian HMM by EM; start: a narrow and a wide state around the data's centre."""
    pi = np.array([0.5, 0.5]); A = np.array([[0.95, 0.05], [0.2, 0.8]])
    mu = np.array([np.median(x), np.median(x) + 0.5]); var = np.array([0.5, 2.0]) * np.var(x)
    lls = []
    for _ in range(iters):
        pi, A, mu, var, ll = _em_pass(x, starts, pi, A, mu, var)
        lls.append(ll)
        if len(lls) > 2 and abs(lls[-1] - lls[-2]) < 1e-6 * abs(lls[-1]):
            break
    exc = int(np.argmax(var))                             # the excursion state: the larger variance (spec §1)
    return {"pi": pi.tolist(), "A": A.tolist(), "mu": mu.tolist(), "var": var.tolist(), "excursion": exc,
            "iters": len(lls), "ll_per_frame": float(lls[-1] / len(x))}


@njit(cache=True)
def filtered_posterior(x, pi, A, mu, var, exc):
    """Forward-only P(excursion | x[:t+1]) per frame; NaN frames carry the prediction forward without an update."""
    T = len(x)
    out = np.empty(T)
    al = pi.copy()
    for t in range(T):
        if t > 0:
            pr = np.array([al[0] * A[0, 0] + al[1] * A[1, 0], al[0] * A[0, 1] + al[1] * A[1, 1]])
        else:
            pr = pi.copy()
        if np.isfinite(x[t]):
            for k in range(2):
                d = x[t] - mu[k]
                pr[k] *= np.exp(-0.5 * d * d / var[k]) / np.sqrt(2 * np.pi * var[k]) + 1e-300
        al = pr / pr.sum()
        out[t] = al[exc]
    return out


@njit(cache=True)
def onsets(P, theta):
    """F onsets: first frame where any group's posterior crosses theta from below; not at risk again until the
    triggering group's posterior falls below theta. Returns (frames, groups)."""
    T, G = P.shape
    fr = []; gr = []
    inside = -1
    for t in range(1, T):
        if inside >= 0:
            if P[t, inside] < theta:
                inside = -1               # at risk again from this frame (spec §1), so this frame is checked too
            else:
                continue
        for g in range(G):
            if P[t - 1, g] < theta <= P[t, g]:
                fr.append(t); gr.append(g); inside = g
                break
    return np.array(fr, dtype=np.int64), np.array(gr, dtype=np.int64)


SHARE_MAX, RATIO_MIN = 0.45, 1.5     # the v2.2 guard, declared before the full run


def guard(fit: dict) -> dict:
    """Base (the narrower state) and excursion sd, the stationary excursion share, and whether the group triggers F onsets (v2.2)."""
    e = fit["excursion"]
    A = np.array(fit["A"])
    leave_base, leave_exc = 1 - A[1 - e, 1 - e], 1 - A[e, e]
    share = leave_base / (leave_base + leave_exc)
    sd_b, sd_e = np.sqrt(fit["var"][1 - e]), np.sqrt(fit["var"][e])
    ok = bool(share <= SHARE_MAX and sd_e / sd_b >= RATIO_MIN)
    return {"base_sd": round(float(sd_b), 3), "excursion_sd": round(float(sd_e), 3),
            "excursion_share": round(float(share), 3), "triggers_onsets": ok}


def within_person_range(rates: dict) -> dict:
    """As for m (tools/mech/m6_stage_a.py): per person with >= 3 interactions, the p10-p90 range of her
    interaction-level rates; the median over people."""
    by = collections.defaultdict(list)
    for k, r in rates.items():
        by[person_of(k)].append(r)
    ranges = [np.percentile(v, 90) - np.percentile(v, 10) for v in by.values() if len(v) >= 3]
    return {"people": len(ranges), "median_range_per_min": round(float(np.median(ranges)), 3) if ranges else None,
            "ten_percent": round(0.1 * float(np.median(ranges)), 4) if ranges else None}


# ------------------------------------------------------------------------------------------------ run
def main(argv=None) -> int:
    a = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    a.add_argument("--stratum", choices=("naturalistic", "improvised"), required=True)
    a.add_argument("--limit", type=int, default=0, help="people (0: all); for a quick check")
    x = a.parse_args(argv)
    t0 = time.time()
    paths, _ = FL.train_paths()
    paths = [p for p in paths if p.parent.parent.name == x.stratum]
    by_person = collections.defaultdict(list)
    for p in paths:
        by_person[person_of(p.stem)].append(p)
    people = sorted(by_person)[: x.limit] if x.limit else sorted(by_person)
    pair_people = collections.defaultdict(set)
    for p in paths:
        pair_people[p.stem.rsplit("_P", 1)[0]].add(person_of(p.stem))
    out_dir = OUT / x.stratum
    out_dir.mkdir(parents=True, exist_ok=True)
    sig = {}
    for i, who in enumerate(people):
        for k, v in person_signals(by_person[who]).items():
            sig[k] = v
            np.savez(out_dir / f"{k}.npz", G=v[0].astype(np.float16), listen=v[1])
        if (i + 1) % 200 == 0:
            print(json.dumps({"people_done": i + 1, "of": len(people), "min": round((time.time() - t0) / 60, 1)}),
                  flush=True)
    rng = np.random.default_rng(0)
    fits = {}
    for f in range(N_FOLDS):
        train_files = [k for k in sig if fold_of(person_of(k)) != f
                       and all(fold_of(q) != f for q in pair_people[k.rsplit("_P", 1)[0]])]
        fits[f] = {}
        for j, gname in enumerate(GROUPS):
            runs = []
            for k in train_files:
                g, lis = sig[k]
                v = g[:, j].astype(np.float64)
                m = lis & np.isfinite(v)
                edges = np.flatnonzero(np.diff(np.r_[0, m.astype(int), 0]))
                runs += [v[s:e] for s, e in zip(edges[::2], edges[1::2]) if e - s >= 20]
            order = rng.permutation(len(runs))
            take, tot = [], 0
            for r in order:
                take.append(runs[r]); tot += len(runs[r])
                if tot >= FIT_FRAMES:
                    break
            xs = np.concatenate(take)
            starts = np.r_[0, np.cumsum([len(r) for r in take])].astype(np.int64)
            fit = fit_hmm(xs, starts) | {"frames": int(len(xs)), "runs": len(take)}
            fits[f][gname] = fit | guard(fit)
        print(json.dumps({"fold": f, "fitted": True, "min": round((time.time() - t0) / 60, 1)}), flush=True)
    counts = {th: collections.Counter() for th in THETAS}
    rate_of = {}
    minutes, listen_min = 0.0, 0.0
    for k, (g, lis) in sig.items():
        f = fold_of(person_of(k))
        P = np.stack([filtered_posterior(g[:, j].astype(np.float64), *[np.array(fits[f][gn][q]) for q in
                                         ("pi", "A", "mu", "var")], fits[f][gn]["excursion"])
                      for j, gn in enumerate(GROUPS)], 1)
        live = np.array([fits[f][gn]["triggers_onsets"] for gn in GROUPS])
        Pon = np.where(live[None, :], P, 0.0)                     # guarded groups trigger no onsets (v2.2)
        for th in THETAS:
            fr, gr = onsets(Pon, th)
            if th == THETAS[0]:
                rate_of[k] = len(fr) / max(len(g) * STEP / 60, 1e-9)
            counts[th]["all"] += len(fr)
            for q in gr:
                counts[th][GROUPS[q]] += 1
            counts[th]["during_listening"] += int(lis[fr].sum()) if len(fr) else 0
        minutes += len(g) * STEP / 60
        listen_min += lis.sum() * STEP / 60
    res = {"stratum": x.stratum, "people": len(people), "files": len(sig),
           "minutes": round(minutes, 1), "listening_minutes": round(listen_min, 1),
           "fit_frames_cap": FIT_FRAMES, "hmm": fits,
           "onsets": {str(th): dict(counts[th]) | {"per_min": round(counts[th]["all"] / minutes, 3),
                                                   "per_listening_min": round(counts[th]["during_listening"]
                                                                              / max(listen_min, 1e-9), 3)}
                      for th in THETAS},
           "within_person_range_theta_0.5": within_person_range(rate_of),
           "guarded": {f"{f}:{gn}": fits[f][gn] for f in fits for gn in GROUPS if not fits[f][gn]["triggers_onsets"]},
           "hours": round((time.time() - t0) / 3600, 2)}
    (ROOT / "research" / "data" / "m6" / f"face_hmm_{x.stratum}.json").write_text(json.dumps(res, indent=1))
    print(json.dumps({k: v for k, v in res.items() if k != "hmm"}))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
