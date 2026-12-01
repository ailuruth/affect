"""Λ (spec §3.2; engine/state/readers.py `Lambda`): e[64] of a speaker's utterance -> the listener's response, the
listener's masked face loads (V, A, T) 0.5-5 s after the utterance's end minus the 5 s before it began. Ridge λ 5
(192 weights + intercept), on the train side of splits_v3 only.

- The listener is read through the agent's own functions (P3): calibrated to the agent's scale (D127) and read by
  Π̃₀ with LP, CR and BU masked (the E-trouble instrument of spec §5.0; the engine cannot import eval/, so the read
  is made here with the same matrix).
- Each window needs at least half its frames valid; an utterance whose windows do not is skipped.
- His words through the live ASR normaliser, then MiniLM and the frozen 64-d projection (fit_text first).
- A sanity score first: fitted on 90 % of train people, R² per coordinate on the other 10 %; then the fit on all
  train people is written. No label, no test person.
Run:
    uv run python -m engine.dyads.fit_lambda
"""
from __future__ import annotations

import collections
import json
import time
from pathlib import Path

import numpy as np

from engine.boundary import embed as EMB
from engine.boundary.asr.normaliser import normalise
from engine.config.channels import TABLE
from engine.dyads import loader as Ld
from engine.dyads.calibrate import calibrate, person_of, scales
from engine.learn.objectives import ridge
from engine.routes.free_display import pi_tilde0

SPLITS = Ld.SPLITS
OUT = EMB.FITTED_DIR / "lambda.npz"
LAM = 5.0
MASK = ("LP", "CR", "BU_L", "BU_S")
AFTER = (0.5, 5.0)
BEFORE_S = 5.0
FPS10 = 10.0


def masked_read(cal10, cols) -> np.ndarray:
    """[T, 3] (V, A, T) of calibrated rows through Π̃₀ with the masked channels left out."""
    use = [i for i, c in enumerate(cols) if c in TABLE.codes and c not in MASK]
    M = pi_tilde0([TABLE.index(cols[i]) for i in use])
    return np.clip(cal10[:, use] @ M, 0.0, 1.0)


def window_mean(r, valid, t0: float, t1: float):
    i0, i1 = int(round(t0 * FPS10)), int(round(t1 * FPS10))
    if i0 < 0 or i1 > len(r) or i1 <= i0:
        return None
    v = valid[i0:i1]
    if v.mean() < 0.5:
        return None
    return r[i0:i1][v].mean(0)


def targets(speaker_tr, listener_read, listener_valid) -> list:
    """[(normalised text, target[3])] for one direction of one conversation."""
    out = []
    for s in speaker_tr:
        if s.get("start") is None or s.get("end") is None:
            continue
        text = normalise(s.get("transcript", ""))
        if not text:
            continue
        t0, t1 = float(s["start"]), float(s["end"])
        a = window_mean(listener_read, listener_valid, t1 + AFTER[0], t1 + AFTER[1])
        b = window_mean(listener_read, listener_valid, t0 - BEFORE_S, t0)
        if a is not None and b is not None:
            out.append((text, a - b))
    return out


def train_paths() -> tuple:
    """(reduced train files present, number of train files planned with a V00 stream). With AFFECT_FOLD=k set
    (engine/dyads/folds.py), every interaction touching a person of fold k is left out, in both roles, from both."""
    train = set(json.loads(SPLITS.read_text())["files"]["train"])
    if EMB.FOLD is not None:
        from engine.dyads.calibrate import person_of
        from engine.dyads.folds import touches_fold
        k = int(EMB.FOLD)
        people = collections.defaultdict(set)
        for f in train:
            people[f.rsplit("_P", 1)[0]].add(person_of(f))
        train = {f for f in train if not touches_fold(people[f.rsplit("_P", 1)[0]], k)}
    paths = [p for p in sorted((Ld.ROOT / "reduced").glob("*/*/*.npz")) if p.stem in train]
    return paths, sum(1 for f in train if f.startswith("V00_"))


def collect(paths):
    sc = scales(paths)
    by_pair = collections.defaultdict(list)
    for p in paths:
        by_pair[p.stem.rsplit("_P", 1)[0]].append(p)
    rows = []                                   # (listener person, text, target)
    for key, ps in sorted(by_pair.items()):
        if len(ps) != 2:
            continue
        side = []
        for p in ps:
            z = np.load(p, allow_pickle=False)
            cols = [str(c) for c in z["cols"]]
            who = person_of(p.stem)
            if who not in sc:
                side = []
                break
            b, sg = sc[who]
            tr = [json.loads(x) for x in p.with_suffix(".jsonl").read_text().splitlines() if x.strip()]
            side.append((who, tr, masked_read(calibrate(z["u10"].astype(float), b, sg, cols), cols),
                         np.asarray(z["valid10"], bool)))
        if len(side) != 2:
            continue
        for (_, s_tr, _, _), (l_who, _, l_read, l_valid) in ((side[0], side[1]), (side[1], side[0])):
            rows += [(l_who, t, y) for t, y in targets(s_tr, l_read, l_valid)]
    return rows


def r2(Y, P) -> list:
    return [float(1 - ((Y[:, k] - P[:, k]) ** 2).sum() / max(((Y[:, k] - Y[:, k].mean()) ** 2).sum(), 1e-12))
            for k in range(Y.shape[1])]


def main() -> int:
    t_start = time.time()
    paths, planned = train_paths()
    rows = collect(paths)
    model = EMB.load()
    texts = [t for _, t, _ in rows]
    E = np.concatenate([EMB.project(EMB.embed(model, texts[i:i + 512])) for i in range(0, len(texts), 512)])
    Y = np.stack([y for _, _, y in rows])
    people = sorted({w for w, _, _ in rows})
    rng = np.random.default_rng(0)
    held = set(rng.choice(people, size=max(1, len(people) // 10), replace=False))
    h = np.array([w in held for w, _, _ in rows])
    W, b = ridge(E[~h], Y[~h], np.ones((~h).sum()), LAM)
    score = r2(Y[h], E[h] @ W + b)
    W, b = ridge(E, Y, np.ones(len(Y)), LAM)
    OUT.parent.mkdir(parents=True, exist_ok=True)
    # how much of the train side this fit saw: F16 is scored only with a fit on all of it (the 86 released files
    # that are empty never reduce, so "complete" is every planned file reduced or known empty)
    np.savez(OUT, W=W, b=b, train_files=len(paths), train_planned=planned,
             split=Ld.SPLITS.name)
    print(json.dumps({"train_files": len(paths), "train_planned": planned, "utterances": len(rows), "listeners": len(people), "held_listeners": len(held),
                      "target_sd": [round(float(x), 4) for x in Y.std(0)],
                      "held_r2_V_A_T": [round(x, 4) for x in score], "seconds": round(time.time() - t_start)}))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
