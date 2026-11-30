"""F24 for q̂ (spec §5.1 F24, absorbing F13), its calibration clauses, on the held-out (test) people of splits_v3:
q̂ fires F24 if its reliability curve (10 equal-count bins) has observed listener-laugh rates outside the bins'
95 % intervals in more than 1 bin, or its expected calibration error is not below the base-rate constant's.

- q̂ and its inputs exactly as engine/dyads/fit_qhat.py makes them (the frozen fit; refused unless it saw every
  train file now present and the test side has begun).
- A bin's 95 % interval: the 2.5 and 97.5 % quantiles of Binomial(n_bin, mean q̂ of the bin) / n_bin.
- The base-rate constant: the train laugh rate the fit saw (its b0-only fit is not stored, so the train rate is
  read from the fit's own rows: `fit_qhat.collect` on the train side).
- F24's third q̂ clause (the own-laugh drive 0.40 q̂ g_o on utterances with no listener laugh) needs g_o's fit and
  is sealed as its own test id when g_o exists.
Register (before the test side downloads) and run:
    uv run python -m eval.f24_qhat register
    uv run python -m eval.f24_qhat run
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

import numpy as np
from scipy.stats import binom

from engine.dyads import fit_lambda as FL
from engine.dyads import fit_qhat as FQ
from engine.dyads import loader as Ld
from eval.registry import Prediction, Registry

ROOT = Path(__file__).resolve().parents[1]
REGISTRY = ROOT / "research" / "eval" / "registry"
SPLITS = Ld.SPLITS
TEST_ID = "F24.qhat.calibration.v1"

PREDICTION = Prediction(
    TEST_ID,
    "On held-out (test) people, q̂'s reliability curve (10 equal-count bins) has observed listener-laugh rates "
    "outside the bins' 95 % binomial intervals in at most 1 bin, and q̂'s expected calibration error is below that "
    "of the train base-rate constant.",
    {"op": "all", "of": [{"op": "le", "readout": "bins_outside", "value": 1.0},
                         {"op": "lt_readout", "readout": "ece", "other": "ece_base_rate"}]},
    "held_out", falsifier="F24", source="spec §5.1 F24 (q̂ clauses 1-2; absorbs F13)")

PREDICTION_V2 = Prediction(
    "F24.qhat.calibration.v2", PREDICTION.statement + " (Round 2, on splits_v3 with fits refitted on its train side; registered after about 600 of its 970 test files were already on this Mac and most of them scored in round 1 on splits_v2: a replication, not a blind test.)", PREDICTION.criterion, PREDICTION.harness,
    falsifier=PREDICTION.falsifier, source=PREDICTION.source)
ROUNDS = {1: PREDICTION, 2: PREDICTION_V2}


def reliability(p, y, bins: int = 10) -> dict:
    p, y = np.asarray(p, float), np.asarray(y, float)
    order = np.argsort(p, kind="stable")
    out, ece, rows = 0, 0.0, []
    for c in np.array_split(order, bins):
        n, pm, obs = len(c), float(p[c].mean()), float(y[c].mean())
        lo, hi = binom.ppf(0.025, n, pm) / n, binom.ppf(0.975, n, pm) / n
        out += int(not lo <= obs <= hi)
        ece += abs(pm - obs) * n / len(p)
        rows.append([round(pm, 5), round(obs, 5), n])
    return {"bins_outside": out, "ece": float(ece), "bins": rows}


def run(round_: int = 2) -> int:
    test_id = ROUNDS[round_].test_id
    sides = json.loads(SPLITS.read_text())["files"]
    reduced = sorted((Ld.ROOT / "reduced").glob("*/*/*.npz"))
    test = [p for p in reduced if p.stem in set(sides["test"])]
    train = [p for p in reduced if p.stem in set(sides["train"])]
    fit = np.load(FQ.OUT)
    if not test:
        raise SystemExit("F24: no test-side file yet")
    if int(fit["train_files"]) != len(train):
        raise SystemExit(f"F24: q̂ was fitted on {int(fit['train_files'])} train files, {len(train)} are present")
    reg = Registry(REGISTRY)
    tok = reg.start_run(test_id)
    base = float(np.mean([r[5] for r in FQ.collect(train)]))
    X, y = FQ.features(FQ.collect(test))
    p = FQ.predict(X, fit)
    obs = reliability(p, y)
    obs["ece_base_rate"] = reliability(np.full(len(y), base), y)["ece"]
    obs.update(n=int(len(y)), laugh_rate=float(y.mean()), base_rate=base, test_files=len(test))
    sc = reg.score(tok, obs)
    out = REGISTRY.parent / "results" / f"{test_id}.{tok.run_id}.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps({"test_id": test_id, "run_id": tok.run_id, "passed": sc.passed, "scored_at": sc.scored_at,
                               "observed": sc.observed, "detail": sc.detail}, indent=1, default=str) + "\n")
    print(json.dumps({"passed": sc.passed, **obs}))
    return 0


def main(argv=None) -> int:
    a = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    a.add_argument("action", choices=("register", "run"))
    a.add_argument("--round", type=int, default=2, choices=(1, 2))
    args = a.parse_args(argv)
    if args.action == "register":
        print(json.dumps(Registry(REGISTRY).register(ROUNDS[args.round])))
        return 0
    return run(args.round)


if __name__ == "__main__":
    sys.exit(main())
