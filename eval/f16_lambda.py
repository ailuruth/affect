"""F16 (spec §5.1): "Λ's predicted response to utterances answered with a wince (masked V ≥ 0.4) not above its
prediction for the rest", on the held-out (test) people of splits_v3.

- A wince: the listener's own masked face (calibrated to the agent's scale, Π̃₀ with LP, CR masked; the E-trouble
  instrument of eval/events.py) reads a mean V ≥ 0.4 over 0.5-5 s after the utterance's end, over valid frames.
- Λ's prediction: coordinate V of Λ(e[64]) for the utterance's normalised words (engine/dyads/fit_lambda.py's
  frozen fit; refused unless that fit saw every train file now present and the test side has begun).
- Readout: mean Λ_V on winced utterances minus mean Λ_V on the rest, with a 95 % interval from 2,000 bootstrap
  resamples of listeners (seed 0). The sealed prediction (registered before any test file was on this Mac): the
  interval's lower bound is above 0. Its failure is F16 firing.
Register (once, before the test side downloads) and run:
    uv run python -m eval.f16_lambda register
    uv run python -m eval.f16_lambda run
"""
from __future__ import annotations

import argparse
import collections
import hashlib
import json
import sys
from pathlib import Path

import numpy as np

from engine.boundary import embed as EMB
from engine.boundary.asr.normaliser import normalise
from engine.dyads import fit_lambda as FL
from engine.dyads import loader as Ld
from engine.dyads.calibrate import calibrate, person_of, scales
from eval import config as K
from eval.events import v_series
from eval.registry import Prediction, Registry
from eval.registry import sha256 as _sha


def registry_sha(pred: Prediction) -> str:
    return _sha(pred.body())

ROOT = Path(__file__).resolve().parents[1]
REGISTRY = ROOT / "research" / "eval" / "registry"
SPLITS = Ld.SPLITS
TEST_ID = "F16.lambda.v1"
BOOT = 2000

PREDICTION = Prediction(
    TEST_ID,
    "On held-out (test) people, Λ's predicted V response to utterances answered with a wince (the listener's masked "
    "V >= 0.4 over 0.5-5 s after the utterance end) is above its prediction for the other utterances: the lower end "
    "of the 95 % listener-bootstrap interval of the difference in mean Λ_V is above 0.",
    {"op": "gt", "readout": "diff_lo95", "value": 0.0},
    "held_out", falsifier="F16", source="spec §5.1 F16; §3.2 Λ")

PREDICTION_V2 = Prediction(
    "F16.lambda.v2", PREDICTION.statement + " (Round 2, on splits_v3 with fits refitted on its train side; registered after about 600 of its 970 test files were already on this Mac and most of them scored in round 1 on splits_v2: a replication, not a blind test.)", PREDICTION.criterion, PREDICTION.harness,
    falsifier=PREDICTION.falsifier, source=PREDICTION.source)
ROUNDS = {1: PREDICTION, 2: PREDICTION_V2}


def winced(listener_v, listener_valid, t_end: float):
    i0 = int((t_end + K.TROUBLE_WINDOW_S[0]) * 10)
    i1 = int((t_end + K.TROUBLE_WINDOW_S[1]) * 10)
    if i1 > len(listener_v):
        return None
    v = listener_valid[i0:i1]
    if not v.any():
        return None
    return bool(listener_v[i0:i1][v].mean() >= K.EVENT_V_MIN)


def rows_of(paths):
    """[(listener person, text, winced)] over both directions of every complete test conversation."""
    sc = scales(paths)
    by = collections.defaultdict(list)
    for p in paths:
        by[p.stem.rsplit("_P", 1)[0]].append(p)
    out = []
    for _, ps in sorted(by.items()):
        if len(ps) != 2 or any(person_of(p.stem) not in sc for p in ps):
            continue
        side = []
        for p in ps:
            z = np.load(p, allow_pickle=False)
            cols = [str(c) for c in z["cols"]]
            b, sg = sc[person_of(p.stem)]
            tr = [json.loads(x) for x in p.with_suffix(".jsonl").read_text().splitlines() if x.strip()]
            side.append((person_of(p.stem), tr, v_series(calibrate(z["u10"].astype(float), b, sg, cols), cols),
                         np.asarray(z["valid10"], bool)))
        for (_, tr, _, _), (lw, _, lv, lval) in ((side[0], side[1]), (side[1], side[0])):
            for s in tr:
                if s.get("end") is None:
                    continue
                text = normalise(s.get("transcript", ""))
                w = winced(lv, lval, float(s["end"])) if text else None
                if w is not None:
                    out.append((lw, text, w))
    return out


def difference(pred, wince, who, boot: int = BOOT, seed: int = 0) -> dict:
    """Mean pred on winced minus the rest, and its listener-bootstrap 95 % interval."""
    pred, wince, who = np.asarray(pred, float), np.asarray(wince, bool), np.asarray(who)
    people = np.unique(who)
    idx = {p: np.flatnonzero(who == p) for p in people}
    d = lambda ii: pred[ii][wince[ii]].mean() - pred[ii][~wince[ii]].mean()  # noqa: E731
    rng = np.random.default_rng(seed)
    ds = []
    for _ in range(boot):
        ii = np.concatenate([idx[p] for p in rng.choice(people, size=len(people), replace=True)])
        if wince[ii].any() and (~wince[ii]).any():
            ds.append(d(ii))
    lo, hi = np.percentile(ds, [2.5, 97.5])
    return {"diff": float(d(np.arange(len(pred)))), "diff_lo95": float(lo), "diff_hi95": float(hi),
            "n_winced": int(wince.sum()), "n_rest": int((~wince).sum()), "listeners": int(len(people))}


def run(round_: int = 2) -> int:
    test_id = ROUNDS[round_].test_id
    reg = Registry(REGISTRY)
    sides = json.loads(SPLITS.read_text())["files"]
    reduced = sorted((Ld.ROOT / "reduced").glob("*/*/*.npz"))
    test = [p for p in reduced if p.stem in set(sides["test"])]
    n_train = sum(1 for p in reduced if p.stem in set(sides["train"]))
    z = np.load(FL.OUT)
    if not test:
        raise SystemExit("F16: no test-side file yet")
    if int(z["train_files"]) != n_train:
        raise SystemExit(f"F16: Λ was fitted on {int(z['train_files'])} train files, {n_train} are present: refit it")
    tok = reg.start_run(test_id)
    rows = rows_of(test)
    model = EMB.load()
    texts = [t for _, t, _ in rows]
    E = np.concatenate([EMB.project(EMB.embed(model, texts[i:i + 512])) for i in range(0, len(texts), 512)])
    pred = (E @ z["W"] + z["b"])[:, 0]
    obs = difference(pred, [w for _, _, w in rows], [p for p, _, _ in rows])
    obs.update(test_files=len(test), lambda_sha256=hashlib.sha256(FL.OUT.read_bytes()).hexdigest())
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
