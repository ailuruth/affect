"""The turn model (spec §1.5.6, §3.2; engine/routes/learned_t.py `TurnModel`): p̂_end and the silence hazard h(t),
logistic, on the inputs of INNATE turn_model_form, from the transcripts' word timing. Train side of the split.

Definitions this fit fixes (D145), which the live turns module must compute the same way:
- **Silences:** gaps of at least 0.2 s in the union of both people's words. Each silence is read from both people's
  side in turn: p0 = "him", p1 = the agent's place.
- **Inputs at time e into a silence** (sampled at 0.2 s, then every 0.5 s while it lasts):
  - silence_s = e;
  - syntactic_completion = the population words model's P(end of sentence | the last two words before the silence)
    (learned from the transcripts, no rule; computable live);
  - qform_last = the last utterance before the silence ends in "?"; qform_whose = it was p1's own;
  - both people's AU columns: the 17 action units Seamless carries, on their own scale, at that moment (AU_MAP
    order); the other 6 of the innate 23 are 0;
  - head HP, YAW, TILT of both; gaze VG, HG = 0 (the released gaze axes are undocumented); voice F0, FR = 0 (no
    audio downloaded).
- **p̂_end target:** the next speaker is not the last one. **Hazard target:** p1 starts within the next 0.5 s.
Logistic with a small ridge (L-BFGS); a sanity score on 10 % of people held aside (log loss against the base rate);
then the fit on all train people. θ_end stays at its default until its val fit (§1.5.6). At most MAX_SAMPLES samples
(conversations subsampled at random, seed 0, if more), stated in the output.
    uv run python -m engine.dyads.fit_turns [--max-pairs N]
"""
from __future__ import annotations

import argparse
import collections
import json
import math
import time

import numpy as np
from scipy.optimize import minimize

from engine.boundary import embed as EMB
from engine.boundary.asr.normaliser import normalise
from engine.dyads import fit_lambda as FL
from engine.dyads import loader as Ld
from engine.dyads.calibrate import calibrate, person_of, scales
from engine.dyads.fit_text import EOS, KneserNey
from engine.dyads.reduce import AU_MAP, HEAD
from engine.routes.learned_t import TurnModel

OUT = EMB.MODELS_DIR / "fitted" / "turns.npz"
SIL_MIN, FIRST, STEP, HORIZON = 0.2, 0.2, 0.5, 0.5
MAX_SAMPLES = 2_000_000          # float32 [n, 64]: 0.5 GB; the words model itself takes about 3 GB
RIDGE = 1e-4
AUS = tuple(c for c, _ in AU_MAP)


def words_of(tr) -> list:
    """[(start, end, word, utterance_end_flag, utterance_is_question)] of one person, in time order."""
    out = []
    for seg in tr:
        ws = [w for w in seg.get("words", []) if w.get("start") is not None and w.get("end") is not None]
        q = str(seg.get("transcript", "")).rstrip().endswith("?")
        for i, w in enumerate(ws):
            out.append((float(w["start"]), float(w["end"]), str(w["word"]), i == len(ws) - 1, q))
    return sorted(out)


def silences(words_a, words_b) -> list:
    """[(t0, t1, last_speaker 0/1, next_speaker 0/1, last_two_words, last_utt_question, last_utt_speaker)]."""
    ev = sorted([(s, e, w, 0, q) for s, e, w, _, q in words_a] + [(s, e, w, 1, q) for s, e, w, _, q in words_b])
    out, end, last = [], -1.0, None
    hist = {0: [], 1: []}
    for s, e, w, who, q in ev:
        if last is not None and s - end >= SIL_MIN:
            lw = hist[last[0]][-2:]
            out.append((end, s, last[0], who, lw, last[1], last[0]))
        hist[who].append(normalise(w) or "")
        if e >= end:
            end, last = e, (who, q)
    return out


def sample_times(t0: float, t1: float) -> list:
    out, e = [], FIRST
    while t0 + e < t1:
        out.append(e)
        e += STEP
    return out


def eos_prob(kn: KneserNey, last_two) -> float:
    ws = [w for w in last_two if w]
    a, b = (["<s>", "<s>"] + ws)[-2:]
    return float(kn.prob(a, b, EOS))


def row(people, t0: float, e: float, syn: float, q: bool, qwho: int, p1: int) -> list:
    """The 64 turn-model inputs at time t0 + e, p1 the agent's place (the layout of turn_model_inputs)."""
    p0 = 1 - p1
    i = int((t0 + e) * 10)
    out = [e, syn, float(q), float(qwho == p1)]
    for p in (p0, p1):
        au, val = people[p][0], people[p][2]
        out += list(au[i]) + [0.0] * 6 if i < len(val) and val[i] else [0.0] * 23
    for p in (p0, p1):
        head, val = people[p][1], people[p][2]
        out += list(head[i]) if i < len(val) and val[i] else [0.0] * 3
    return out + [0.0] * 8                                   # gaze VG, HG and voice F0, FR of both


def conversation_samples(people, kn) -> tuple:
    """people: two of (au10 [T, 17], head10 [T, 3], valid10, words). -> (X, y_end, y_haz)."""
    X, ye, yh = [], [], []
    for t0, t1, last, nxt, last2, q, qwho in silences(people[0][3], people[1][3]):
        syn = eos_prob(kn, last2)
        for p1 in (0, 1):                                      # the agent's place, then the other's
            for e in sample_times(t0, t1):
                X.append(row(people, t0, e, syn, q, qwho, p1))
                ye.append(float(nxt != last))
                yh.append(float(nxt == p1 and t1 <= t0 + e + HORIZON))
    return (np.asarray(X, np.float32).reshape(-1, 64), np.asarray(ye, np.float32), np.asarray(yh, np.float32))


def collect(paths, kn, max_pairs=None, seed: int = 0):
    sc = scales(paths)
    by = collections.defaultdict(list)
    for p in paths:
        by[p.stem.rsplit("_P", 1)[0]].append(p)
    keys = sorted(k for k, v in by.items() if len(v) == 2 and all(person_of(p.stem) in sc for p in v))
    keys = list(np.random.default_rng(seed).permutation(keys))[: max_pairs or len(keys)]
    X, ye, yh, who, n = [], [], [], [], 0
    for k in keys:
        people = []
        for p in sorted(by[k]):
            z = np.load(p, allow_pickle=False)
            cols = [str(c) for c in z["cols"]]
            b, sg = sc[person_of(p.stem)]
            cal = calibrate(z["u10"].astype(float), b, sg, cols)
            tr = [json.loads(x) for x in p.with_suffix(".jsonl").read_text().splitlines() if x.strip()]
            people.append((cal[:, [cols.index(c) for c in AUS]], cal[:, [cols.index(c) for c in HEAD]],
                           np.asarray(z["valid10"], bool), words_of(tr), person_of(p.stem)))
        x, e, h = conversation_samples(people, kn)
        X.append(x)
        ye.append(e)
        yh.append(h)
        who.append(np.full(len(x), k))
        n += len(x)
        if n >= MAX_SAMPLES:
            break
    return (np.concatenate(X), np.concatenate(ye).astype(float), np.concatenate(yh).astype(float),
            np.concatenate(who))


def fit_logistic(X, y) -> np.ndarray:
    n = len(y)

    def f(w):
        z = w[0] + X @ w[1:]
        p = 1 / (1 + np.exp(-z))
        return (float(np.mean(np.logaddexp(0, z) - y * z) + RIDGE * w[1:] @ w[1:]),
                np.concatenate([[np.mean(p - y)], X.T @ (p - y) / n + 2 * RIDGE * w[1:]]))
    w0 = np.zeros(X.shape[1] + 1)
    w0[0] = math.log(max(y.mean(), 1e-6) / max(1 - y.mean(), 1e-6))
    return minimize(f, w0, jac=True, method="L-BFGS-B", options={"maxiter": 3000}).x


def logloss(w, X, y) -> float:
    z = w[0] + X @ w[1:]
    return float(np.mean(np.logaddexp(0, z) - y * z))


def main(argv=None) -> int:
    a = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    a.add_argument("--max-pairs", type=int, default=None)
    args = a.parse_args(argv)
    t0 = time.time()
    tm = TurnModel()
    paths, planned = FL.train_paths()
    X, ye, yh, conv = collect(paths, KneserNey.load(), args.max_pairs)
    assert X.shape[1] == tm.N_IN, (X.shape, tm.N_IN, tm.inputs)
    convs = np.unique(conv)
    held = np.isin(conv, np.random.default_rng(1).choice(convs, size=max(1, len(convs) // 10), replace=False))
    out = {}
    for name, y in (("end", ye), ("haz", yh)):
        w = fit_logistic(X[~held], y[~held])
        base = np.array([math.log(y[~held].mean() / (1 - y[~held].mean()))] + [0.0] * X.shape[1])
        out[name] = {"held_logloss": round(logloss(w, X[held], y[held]), 5),
                     "held_logloss_base_rate": round(logloss(base, X[held], y[held]), 5),
                     "rate": round(float(y.mean()), 4)}
        out[name]["w"] = fit_logistic(X, y)
    if args.max_pairs is None:
        np.savez(OUT, w_end=out["end"].pop("w"), w_haz=out["haz"].pop("w"), inputs=np.array(tm.inputs),
                 train_files=len(paths), train_planned=planned, split=Ld.SPLITS.name)
    else:
        for v in out.values():
            v.pop("w")
    print(json.dumps({"train_files": len(paths), "samples": int(len(X)), "conversations": int(len(convs)),
                      "capped": bool(len(X) >= MAX_SAMPLES), **out, "written": args.max_pairs is None,
                      "seconds": round(time.time() - t0)}))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
