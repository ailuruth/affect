"""q̂, the listener-laugh reader (spec §1.5.5, §3.2; engine/routes/learned_t.py `QHat`): monotone additive
logistic over the five inputs of INNATE qhat_form, evaluated at each of his utterance ends; target a listener laugh
onset (engine/dyads/laughs.py) within 0.3-2.0 s of the utterance end. Train side of splits_v3 only.

The inputs on a recording, through the agent's own functions (P3): for listener L at speaker S's utterance u,
  lam_his_last    Λ_V(u)                         lam_his_prev    Λ_V of S's utterance before u (0 if none)
  lam_agent_last  Λ_V of L's last utterance ended before u ended (0 if none): the listener plays the agent's part
  turn_order      1 if the last utterance before u, of either person, was L's     surprisal  s_lex(u) (D136)
Fit (spec §3.2 "same form as g"): knots at each input's train quantiles over the innate knot range; directions fitted
on half the train listeners (unconstrained, small ridge) and then fixed; the final fit on all train listeners with
every coefficient of an input on its direction's side (L-BFGS-B bounds). A sanity score on 10 % of listeners held
aside: log loss against the base rate, expected calibration error over 10 equal-count bins. No label, no test
person. Needs fit_text and fit_lambda first. Run:
    uv run python -m engine.dyads.fit_qhat
"""
from __future__ import annotations

import collections
import json
import time

import numpy as np
from scipy.optimize import minimize

from engine.boundary import embed as EMB
from engine.boundary.asr.normaliser import normalise
from engine.config.innate import ENTRIES
from engine.dyads import fit_lambda as FL
from engine.dyads import loader as Ld
from engine.dyads.calibrate import calibrate, person_of, scales
from engine.dyads.fit_text import KneserNey
from engine.dyads.laughs import laugh_onsets
from engine.routes.gates import basis

OUT = EMB.MODELS_DIR / "fitted" / "qhat.npz"
INPUTS = tuple(ENTRIES["qhat_form"].value["inputs"])
WIN = tuple(ENTRIES["qhat_target"].value["window_s"])
_B = ENTRIES["gate_basis"].value
RIDGE = 1e-4


def conversation_rows(people) -> list:
    """people: [(who, segments [(start, end, text)], laugh onsets)] for the two people of one conversation.
    -> [(listener, text of u, text of S's previous, text of L's last, turn_order, laughed)]."""
    utts = sorted([(e, s, t, k) for k, (_, segs, _) in enumerate(people) for s, e, t in segs])
    out = []
    for i, (e, s, t, k) in enumerate(utts):
        lk = 1 - k
        prev_s = next((x[2] for x in reversed(utts[:i]) if x[3] == k), "")
        last_l = next((x[2] for x in reversed(utts[:i]) if x[3] == lk), "")
        turn = 1.0 if i > 0 and utts[i - 1][3] == lk else 0.0
        laughed = any(e + WIN[0] <= o <= e + WIN[1] for o in people[lk][2])
        out.append((people[lk][0], t, prev_s, last_l, turn, laughed))
    return out


def collect(paths) -> list:
    sc = scales(paths)
    by = collections.defaultdict(list)
    for p in paths:
        by[p.stem.rsplit("_P", 1)[0]].append(p)
    rows = []
    for _, ps in sorted(by.items()):
        if len(ps) != 2 or any(person_of(p.stem) not in sc for p in ps):
            continue
        people = []
        for p in ps:
            z = np.load(p, allow_pickle=False)
            cols = [str(c) for c in z["cols"]]
            b, sg = sc[person_of(p.stem)]
            idx = [cols.index(x) for x in ("LP", "CR", "JO")]
            hi = calibrate(z["hi30"].astype(float), b[idx], sg[idx], ["LP", "CR", "JO"])
            hi[~np.asarray(z["valid30"], bool)[:len(hi)]] = 0.0
            segs = []
            for line in p.with_suffix(".jsonl").read_text().splitlines():
                if line.strip():
                    seg = json.loads(line)
                    text = normalise(seg.get("transcript", ""))
                    if text and seg.get("start") is not None and seg.get("end") is not None:
                        segs.append((float(seg["start"]), float(seg["end"]), text))
            people.append((person_of(p.stem), segs, laugh_onsets(hi)))
        rows += conversation_rows(people)
    return rows


def features(rows) -> tuple:
    """(X [n, 5] in INPUTS order, y [n]) for collected rows, with the frozen Λ, words model and MiniLM."""
    lam = np.load(FL.OUT)
    kn = KneserNey.load()
    model = EMB.load()
    texts = sorted({t for r in rows for t in r[1:4] if t})
    E = np.concatenate([EMB.project(EMB.embed(model, texts[i:i + 512])) for i in range(0, len(texts), 512)])
    lv = dict(zip(texts, (E @ lam["W"] + lam["b"])[:, 0]))
    lv[""] = 0.0
    s_lex = {t: kn.s_lex(t) for t in {r[1] for r in rows}}
    X = np.array([[lv[r[1]], lv[r[2]], lv[r[3]], r[4], s_lex[r[1]]] for r in rows])
    return X, np.array([r[5] for r in rows], float)


def predict(X, fit) -> np.ndarray:
    """q̂ from a saved fit (np.load of OUT)."""
    return 1 / (1 + np.exp(-(float(fit["b0"]) + (basis(X, fit["knots"]) * fit["beta"]).sum((1, 2)))))


def design(X, knots) -> np.ndarray:
    return basis(X, knots).reshape(len(X), -1)


def fit_logistic(Phi, y, bounds=None) -> np.ndarray:
    """[b0, beta...] by L-BFGS-B on the mean log loss + RIDGE |beta|²."""
    n, m = Phi.shape

    def f(w):
        z = w[0] + Phi @ w[1:]
        p = 1 / (1 + np.exp(-z))
        loss = np.mean(np.logaddexp(0, z) - y * z) + RIDGE * w[1:] @ w[1:]
        g = np.concatenate([[np.mean(p - y)], Phi.T @ (p - y) / n + 2 * RIDGE * w[1:]])
        return loss, g
    w0 = np.zeros(m + 1)
    w0[0] = np.log(max(y.mean(), 1e-6) / max(1 - y.mean(), 1e-6))
    return minimize(f, w0, jac=True, method="L-BFGS-B", bounds=bounds, options={"maxiter": 2000}).x


def ece(p, y, bins: int = 10) -> float:
    order = np.argsort(p)
    return float(sum(abs(p[c].mean() - y[c].mean()) * len(c) for c in np.array_split(order, bins)) / len(p))


def main() -> int:
    t0 = time.time()
    paths, planned = FL.train_paths()
    rows = collect(paths)
    X, y = features(rows)
    who = np.array([r[0] for r in rows])
    n_in, nb = X.shape[1], _B["count"]
    q = np.linspace(_B["knot_range"][0], _B["knot_range"][1], nb - 1)
    knots = np.stack([np.quantile(X[:, i], q) for i in range(n_in)])
    Phi = design(X, knots)
    people = np.unique(who)
    rng = np.random.default_rng(0)
    held = np.isin(who, rng.choice(people, size=max(1, len(people) // 10), replace=False))
    half = np.isin(who, rng.choice(people[~np.isin(people, who[held])], size=len(people) // 2, replace=False))
    w = fit_logistic(Phi[half], y[half])
    beta = w[1:].reshape(n_in, nb)
    lo, hi = np.quantile(X, 0.05, axis=0), np.quantile(X, 0.95, axis=0)
    span = (basis(hi[None], knots)[0] - basis(lo[None], knots)[0])
    directions = np.sign((beta * span).sum(1))
    bounds = [(None, None)] + [((0, None) if d > 0 else (None, 0) if d < 0 else (None, None))
                               for d in directions for _ in range(nb)]
    w = fit_logistic(Phi[~held], y[~held], bounds)
    z = w[0] + Phi[held] @ w[1:]
    p = 1 / (1 + np.exp(-z))
    base = y[~held].mean()
    ll = lambda pp: float(-np.mean(y[held] * np.log(pp) + (1 - y[held]) * np.log(1 - pp)))  # noqa: E731
    score = {"held_logloss": round(ll(p), 5), "held_logloss_base_rate": round(ll(np.full(len(p), base)), 5),
             "held_ece": round(ece(p, y[held]), 5), "held_ece_base_rate": round(ece(np.full(len(p), base), y[held]), 5)}
    w = fit_logistic(Phi, y, bounds)
    OUT.parent.mkdir(parents=True, exist_ok=True)
    np.savez(OUT, b0=w[0], beta=w[1:].reshape(n_in, nb), knots=knots, directions=directions,
             inputs=np.array(INPUTS), train_files=len(paths), train_planned=planned,
             split=Ld.SPLITS.name)
    print(json.dumps({"train_files": len(paths), "utterances": len(rows), "listeners": int(len(people)),
                      "laugh_rate": round(float(y.mean()), 4), "directions": dict(zip(INPUTS, directions.tolist())),
                      **score, "seconds": round(time.time() - t0)}))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
