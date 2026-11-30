"""F15, held-out part (spec §5.1 F15; r7 §6.7): on the held-out (test) people of the split, the echo gate g fails if
its predicted return at E-trouble laughs is not below 0.5 of its prediction at ordinary laughs, or if its rank
correlation with the listeners' return ratio is below 0.2.

- g at each of his smile and laugh onsets, from the engine's own gate inputs on the recording with her recorded face as
  the agent's own (engine/dyads/fit_gates.py run_direction), every splits_v3 fit installed, the fitted gate applied.
- An E-trouble laugh (the battery's E-misfortune laugh, spec §5.0): his laugh onset within 3 s after an utterance of
  his that she answered with a wince (her masked V >= 0.4 over 0.5-5 s, eval/events.py's instrument). Ordinary laughs:
  every other laugh onset of his.
- The listeners' return ratio: her max E⁺ on (LP + CR)/2 over 0.3-1.5 s ÷ his onset size, over all onsets.
Readouts: ratio = mean g at E-trouble laughs / mean g at ordinary laughs; rho = Spearman(g, return ratio); both with
95 % listener-bootstrap intervals (2,000 resamples, seed 0). Sealed prediction F15.gate.v1 (registered before any
F15 readout was ever computed): ratio < 0.5 and rho >= 0.2 (point estimates, the spec's criterion).
    uv run python -m eval.f15_gate register | run
"""
from __future__ import annotations

import argparse
import collections
import json
import sys
from pathlib import Path

import numpy as np
from scipy.stats import spearmanr

from engine.dyads import fit_gates as FG
from engine.dyads import loader as Ld
from engine.dyads.calibrate import calibrate, person_of, scales
from eval import config as K
from eval.events import v_series
from eval.registry import Prediction, Registry

ROOT = Path(__file__).resolve().parents[1]
REGISTRY = ROOT / "research" / "eval" / "registry"
TEST_ID = "F15.gate.v1"

PREDICTION = Prediction(
    TEST_ID,
    "On held-out (test) people, the fitted echo gate g predicts at E-trouble laughs (his laugh within 3 s after an "
    "utterance she answered with a wince) less than 0.5 of what it predicts at his ordinary laughs, and its Spearman "
    "rank correlation with the listeners' return ratio over all his smile and laugh onsets is at least 0.2.",
    {"op": "all", "of": [{"op": "lt", "readout": "trouble_to_ordinary", "value": 0.5},
                         {"op": "ge", "readout": "spearman", "value": 0.2}]},
    "held_out", falsifier="F15", source="spec §5.1 F15 (held-out part); r7 §6.7")

# The spec's first fallback after v1 failed (D163; §3.2, r7 §6.7: "refit on V00 improvised alone"): the same criterion
# on the gate refitted on the improvised stratum only (every file on this Mac is V00). Registered before that refit's
# first readout.
PREDICTION_V2 = Prediction(
    "F15.gate.v2",
    "As F15.gate.v1, for the echo gate g refitted on V00 improvised samples alone (the spec's first F15 fallback): "
    "on held-out (test) people its prediction at E-trouble laughs is less than 0.5 of its prediction at ordinary "
    "laughs, and its Spearman rank correlation with the listeners' return ratio is at least 0.2.",
    PREDICTION.criterion, "held_out", falsifier="F15", source="spec §5.1 F15; §3.2 fallback (r7 §6.7); D163")
PREDICTIONS = {"v1": PREDICTION, "v2": PREDICTION_V2}
STRATUM_OF = {"v1": "all", "v2": "improvised"}


def trouble_ends(his_segs, her_v, her_valid) -> list:
    out = []
    for st, en, *_ in his_segs:
        i0, i1 = int((en + K.TROUBLE_WINDOW_S[0]) * 10), int((en + K.TROUBLE_WINDOW_S[1]) * 10)
        if i1 <= len(her_v) and her_valid[i0:i1].any() and her_v[i0:i1][her_valid[i0:i1]].mean() >= K.EVENT_V_MIN:
            out.append(en)
    return out


def readouts(g, ratio, laugh, trouble, who, boot: int = 2000, seed: int = 0) -> dict:
    g, ratio, laugh, trouble, who = map(np.asarray, (g, ratio, laugh, trouble, who))
    people = np.unique(who)
    idx = {p: np.flatnonzero(who == p) for p in people}

    def stats(ii):
        t, o = ii[laugh[ii] & trouble[ii]], ii[laugh[ii] & ~trouble[ii]]
        r = g[t].mean() / g[o].mean() if t.size and o.size and g[o].mean() > 0 else np.nan
        rho = spearmanr(g[ii], ratio[ii]).correlation if ii.size > 2 else np.nan
        return r, rho
    r0, rho0 = stats(np.arange(len(g)))
    rng = np.random.default_rng(seed)
    bs = [stats(np.concatenate([idx[p] for p in rng.choice(people, len(people))])) for _ in range(boot)]
    bs = np.array(bs, float)
    ci = lambda col: [float(np.nanpercentile(bs[:, col], 2.5)), float(np.nanpercentile(bs[:, col], 97.5))]  # noqa: E731
    return {"trouble_to_ordinary": float(r0), "trouble_to_ordinary_95": ci(0), "spearman": float(rho0),
            "spearman_95": ci(1), "n_onsets": int(len(g)), "n_laughs": int(laugh.sum()),
            "n_trouble_laughs": int((laugh & trouble).sum()), "listeners": int(len(people))}


def run(version: str = "v1") -> int:
    TEST_ID = PREDICTIONS[version].test_id
    from engine.learn.fitted import install
    from engine.routes.learned_t import Learned
    sides = json.loads(Ld.SPLITS.read_text())["files"]
    reduced = sorted((Ld.ROOT / "reduced").glob("*/*/*.npz"))
    test = [p for p in reduced if p.stem in set(sides["test"])]
    if not test:
        raise SystemExit("F15: no test-side file yet")
    L = Learned()
    installed = install(L)
    if "gates" not in installed:
        raise SystemExit("F15: the gates are not fitted on the current split")
    reg = Registry(REGISTRY)
    gz = np.load(FG.OUT, allow_pickle=False)
    if str(gz["stratum"]) != STRATUM_OF[version]:
        raise SystemExit(f"F15 {version} needs the gate fitted on {STRATUM_OF[version]!r}; installed: {str(gz['stratum'])!r}")
    tok = reg.start_run(TEST_ID)
    sc = scales(test)
    by = collections.defaultdict(list)
    for p in test:
        by[p.stem.rsplit("_P", 1)[0]].append(p)
    G, R, LA, TR, W = [], [], [], [], []
    rng = np.random.default_rng(0)
    for _, ps in sorted(by.items()):
        if len(ps) != 2 or any(person_of(p.stem) not in sc for p in ps):
            continue
        ps = sorted(ps)
        for h in (0, 1):
            his, her = FG.person(ps[h], sc), FG.person(ps[1 - h], sc)
            z = np.load(ps[1 - h], allow_pickle=False)
            cols = [str(c) for c in z["cols"]]
            b, sg = sc[person_of(ps[1 - h].stem)]
            her_v = v_series(calibrate(z["u10"].astype(float), b, sg, cols), cols)
            ends = trouble_ends(his["segs"], her_v, np.asarray(z["valid10"], bool))
            rows, _ = FG.run_direction(L, his, her, rng)
            for x, size, ret, laugh, t in rows:
                if size <= 0:
                    continue
                G.append(float(L.gates.g(x)))
                R.append(ret / size)
                LA.append(laugh)
                TR.append(any(0 <= t - te <= K.MISFORTUNE_LAG_S for te in ends))
                W.append(her["who"])
    obs = readouts(G, R, LA, TR, W)
    obs.update(installed=installed, test_files=len(test))
    sc_ = reg.score(tok, obs)
    out = REGISTRY.parent / "results" / f"{TEST_ID}.{tok.run_id}.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps({"test_id": TEST_ID, "run_id": tok.run_id, "passed": sc_.passed,
                               "scored_at": sc_.scored_at, "observed": sc_.observed, "detail": sc_.detail},
                              indent=1, default=str) + "\n")
    print(json.dumps({"passed": sc_.passed, **obs}, default=str))
    return 0


def main(argv=None) -> int:
    a = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    a.add_argument("action", choices=("register", "run"))
    a.add_argument("--version", choices=tuple(PREDICTIONS), default="v1")
    args = a.parse_args(argv)
    if args.action == "register":
        print(json.dumps(Registry(REGISTRY).register(PREDICTIONS[args.version])))
        return 0
    return run(args.version)


if __name__ == "__main__":
    sys.exit(main())
