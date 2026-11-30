"""θ_end (spec §1.5.6, §3.3 `generic`): chosen on the val side as the value whose would-be send times, plus the
pipeline latency L, best match recorded listeners' response onsets (Wasserstein-1), subject to a val false-start
rate no higher than θ_end = 0.5's (D147).

From the agent's place p1 (the listener) at each of his silences (engine/dyads/fit_turns.py silences, both sides
of each conversation read in turn): p̂_end is stepped through the silence at the turn model's sample times; the
trigger is the first sample with p̂_end >= θ; if none falls within the recorded silence, the trigger is the silence's
end (frames after it are not counterfactual). Would-be onset = trigger + L.
- Response onsets: silences his listener ends (she speaks next); onset = silence length.
- False start: a silence he ends himself (he resumes) with a would-be onset before his resumption.
L: the full pipeline latency of §1.8 is measured live at M6. Until then L = the spec's latency budget, p50 2.2 s
(r6 §6.5), stated as a budget, not a measurement; θ_end is also reported at the budget's p90 3.5 s, and refitted
when M6 measures L. Needs the turn model's fit (fit_turns) on the current split.
    uv run python -m engine.dyads.fit_theta_end
"""
from __future__ import annotations

import collections
import json
import time

import numpy as np
from scipy.stats import wasserstein_distance

from engine.boundary import embed as EMB
from engine.dyads import fit_turns as FT
from engine.dyads import loader as Ld
from engine.dyads.calibrate import calibrate, person_of, scales
from engine.dyads.fit_text import KneserNey
from engine.dyads.reduce import HEAD

OUT = EMB.MODELS_DIR / "fitted" / "theta_end.npz"
L_BUDGET = (2.2, 3.5)                        # spec §1.8 latency budget p50, p90 (r6 §6.5): not measured yet
THETAS = np.round(np.arange(0.05, 0.96, 0.05), 2)


def silence_traces(people, kn, w):
    """[(p_end samples [(e, p)], silence length, he resumed)] for p1 = each side as the listener."""
    out = []
    for t0, t1, last, nxt, last2, q, qwho in FT.silences(people[0][3], people[1][3]):
        p1 = 1 - last                                          # the agent's place: the one who did not speak last
        syn = FT.eos_prob(kn, last2)
        es = FT.sample_times(t0, t1)
        if not es:
            continue
        X = np.asarray([FT.row(people, t0, e, syn, q, qwho, p1) for e in es], float)
        p = 1 / (1 + np.exp(-(w[0] + X @ w[1:])))
        out.append((np.asarray(es), p, t1 - t0, nxt == last))
    return out


def evaluate(traces, theta: float, L: float) -> tuple:
    """(Wasserstein-1 between would-be and recorded response onsets, false-start rate over his resumptions)."""
    would, onset, fs, resumed = [], [], 0, 0
    for es, p, length, he_resumed in traces:
        hit = np.flatnonzero(p >= theta)
        trig = es[hit[0]] if hit.size else length
        if he_resumed:
            resumed += 1
            fs += (trig + L) < length
        else:
            would.append(trig + L)
            onset.append(length)
    w1 = wasserstein_distance(would, onset) if would else np.inf
    return float(w1), fs / max(resumed, 1)


def main() -> int:
    t0 = time.time()
    tm = np.load(FT.OUT)
    if str(tm["split"]) != Ld.SPLITS.name:
        raise SystemExit("the turn model was not fitted on the current split; refit it first")
    val = [p for p in sorted((Ld.ROOT / "reduced").glob("*/*/*.npz"))
           if p.stem in set(json.loads(Ld.SPLITS.read_text())["files"]["val"])]
    sc = scales(val)
    kn = KneserNey.load()
    by = collections.defaultdict(list)
    for p in val:
        by[p.stem.rsplit("_P", 1)[0]].append(p)
    traces = []
    for _, ps in sorted(by.items()):
        if len(ps) != 2 or any(person_of(p.stem) not in sc for p in ps):
            continue
        people = []
        for p in sorted(ps):
            z = np.load(p, allow_pickle=False)
            cols = [str(c) for c in z["cols"]]
            b, sg = sc[person_of(p.stem)]
            cal = calibrate(z["u10"].astype(float), b, sg, cols)
            tr = [json.loads(x) for x in p.with_suffix(".jsonl").read_text().splitlines() if x.strip()]
            people.append((cal[:, [cols.index(c) for c in FT.AUS]], cal[:, [cols.index(c) for c in HEAD]],
                           np.asarray(z["valid10"], bool), FT.words_of(tr)))
        traces += silence_traces(people, kn, tm["w_end"])
    res = {}
    for L in L_BUDGET:
        _, fs_ref = evaluate(traces, 0.5, L)
        table = {float(th): evaluate(traces, th, L) for th in THETAS}
        ok = {th: v for th, v in table.items() if v[1] <= fs_ref + 1e-12}
        best = min(ok, key=lambda th: ok[th][0])
        res[L] = {"theta_end": best, "w1_s": round(table[best][0], 3), "false_start_rate": round(table[best][1], 4),
                  "false_start_rate_at_0.5": round(fs_ref, 4), "w1_at_0.5": round(table[0.5][0], 3)}
    np.savez(OUT, theta_end=res[L_BUDGET[0]]["theta_end"], L=L_BUDGET[0], split=Ld.SPLITS.name,
             provisional_latency=True)
    print(json.dumps({"val_silences": len(traces), "by_latency_s": {str(k): v for k, v in res.items()},
                      "latency": "spec budget, not measured (M6)", "seconds": round(time.time() - t0)}))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
