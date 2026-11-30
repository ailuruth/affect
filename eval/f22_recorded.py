"""F22 on recorded partners (spec §5.1, §5.5): for each held-out (test) person of the split with enough valid
hours, his interactions joined into one session (eval/recorded.py `person_session`, D141), the engine run on it
with the installed M3 fits (eval/drive.py; the partner-caused part r = y - ybar stored), then the injected
delayed-copy route of eval/f22_delayed_copy.py through the engine's net for each of the six capped channels
Seamless carries (LP, CR, BI, BO, LD, JO), at the 12 delays, worst over lags 0-300 s and the 2-s, 10-s and 1-min
windows. The other 14 capped channels need his own M2 recordings (an Ask) and are not part of this test.

People: test people with >= 2 h of valid frames if there are >= 50 of them; otherwise every test person with >= 1 h
(spec §3.1, the shortfall stated); if more than 25 would make the run exceed its sitting, the plan subsamples (§5.5).
Sealed prediction F22.seamless.v1 (registered before any F22 readout was ever computed): every channel's worst
slope / c_k <= 1.0 and the net changes <= 1 % of frames of the counted routes alone.
    uv run python -m eval.f22_recorded register | run
"""
from __future__ import annotations

import argparse
import collections
import json
import sys
from pathlib import Path

import numpy as np

from engine.config.channels import TABLE
from engine.dyads import loader as Ld
from engine.dyads.calibrate import person_of
from eval import config as C
from eval import drive as D
from eval import f22_delayed_copy as F22
from eval import recorded as R
from eval.registry import Prediction, Registry

ROOT = Path(__file__).resolve().parents[1]
REGISTRY = ROOT / "research" / "eval" / "registry"
TEST_ID = "F22.seamless.v1"
CHANNELS = ("LP", "CR", "BI", "BO", "LD", "JO")

PREDICTION = Prediction(
    TEST_ID,
    "On held-out (test) people, an injected uncounted route copying his channel with delay 10-300 s renders at most "
    "1.0 c_k by the block-mean metric (worst over lags 0-300 s and the 2-s, 10-s and 1-min windows) on each of LP, "
    "CR, BI, BO, LD, JO, and the net changes at most 1 % of the frames of the counted routes alone.",
    {"op": "all", "of": [{"op": "le", "readout": "worst_c_max", "value": 1.0},
                         {"op": "le", "readout": "frames_changed_max", "value": 0.01}]},
    "held_out", falsifier="F22", source="spec §5.1 F22, §5.5")


def eligible(hours: dict) -> tuple:
    """(people, rule): >= 2 h if at least F22_MIN_PEOPLE have it, else everyone with >= 1 h."""
    two = sorted(p for p, h in hours.items() if h >= C.F22_HOURS_PER_PERSON)
    if len(two) >= C.F22_MIN_PEOPLE:
        return two, ">= 2 h"
    return sorted(p for p, h in hours.items() if h >= 1.0), f">= 1 h (only {len(two)} with >= 2 h)"


LIMIT_H = 5.0          # spec §5.5: no single sitting predicted above 5 h without the operator's approval


def predicted_hours(ms_per_frame: float, hours_of_data: float, fs: float, ledger_ms_per_frame: float = 0.0,
                    channels: int = 0) -> float:
    """Wall time: the engine pass (routes once per person) plus the delayed-copy pass, which here runs one person and
    one channel at a time in this process (12 delays batched), so channels x frames x the batch-12 ledger cost."""
    frames = hours_of_data * 3600.0 * fs
    return (ms_per_frame + channels * ledger_ms_per_frame) * frames / 1000.0 / 3600.0


def diagnose(per: dict, people: list, hours: dict) -> dict:
    """Unscored detail of a scored F22 (D162): per channel, the worst slope / c_k per (window, delay) over people and
    each person's worst; people by index, with their hours. Aggregates only; never registered or scored."""
    out = {"people_hours": [round(hours[w], 2) for w in people], "delays_s": list(C.F22_DELAYS_S),
           "windows_s": list(C.WINDOWS_S), "by_channel": {}}
    for c in CHANNELS:
        c_k = TABLE.c[TABLE.index(c)]
        res = [F22.ledger_only(p["u"], c_k, R.FS, r_routes=p["r_routes"], u_neutral=p["u_neutral"]) for p in per[c]]
        W = np.stack([np.asarray(r["worst_c"], float) for r in res])          # people x windows x delays
        out["by_channel"][c] = {"worst_by_window_delay": np.round(np.nanmax(W, 0), 3).tolist(),
                                "worst_by_person": np.round(np.nanmax(W.reshape(len(res), -1), 1), 3).tolist(),
                                "people_above_1": int((np.nanmax(W.reshape(len(res), -1), 1) > 1.0).sum())}
    return out


def run(approved: bool = False, diag: bool = False) -> int:
    from engine.learn.fitted import install
    from engine.routes.learned_t import Learned
    from eval.m3_data_check import hours_by_person
    test = set(json.loads(Ld.SPLITS.read_text())["files"]["test"])
    paths = [p for p in sorted((Ld.ROOT / "reduced").glob("*/*/*.npz")) if p.stem in test]
    if not paths:
        raise SystemExit("F22: no test-side file yet")
    by = collections.defaultdict(list)
    for p in paths:
        by[person_of(p.stem)].append(p)
    people, rule = eligible(hours_by_person(paths))
    L = Learned()
    installed = install(L)
    import time
    probe = R.person_session(by[people[0]][:1], R.scale_of(by[people[0]]))
    t0 = time.time()
    D.run(probe, L)
    ms = 1000 * (time.time() - t0) / probe.U.shape[0]
    led = 1000 * F22.pilot_cost(R.FS, 20.0, (len(C.F22_DELAYS_S),))[len(C.F22_DELAYS_S)]
    hrs = predicted_hours(ms, sum(hours_by_person(paths)[w] for w in people), R.FS, led, len(CHANNELS))
    print(json.dumps({"pilot_ms_per_frame": round(ms, 3), "ledger_ms_per_frame": round(led, 3),
                      "predicted_hours": round(hrs, 2)}), flush=True)
    if hrs > LIMIT_H and not approved:
        raise SystemExit(f"F22: predicted {hrs:.1f} h > {LIMIT_H} h in one sitting; ask the operator (--approved)")
    L = Learned()
    install(L)
    reg = Registry(REGISTRY)
    tok = None if diag else reg.start_run(TEST_ID)
    per = {c: [] for c in CHANNELS}
    for who in people:
        ps = R.person_session(by[who], R.scale_of(by[who]))
        tr = D.run(ps, L)
        r = tr.y - tr.ybar
        for c in CHANNELS:
            k = TABLE.index(c)
            per[c].append({"u": ps.U[:, k], "r_routes": r[:, k], "u_neutral": float(np.mean(ps.U[:, k]))})
    if diag:
        d = diagnose(per, people, hours_by_person(paths))
        out = REGISTRY.parent / "results" / f"{TEST_ID}.diagnostic.json"
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(json.dumps({"test_id": TEST_ID, "unscored_diagnostic": True, "installed": installed, **d},
                                  indent=1) + "\n")
        print(json.dumps({"diagnostic": str(out)}))
        return 0
    res = {c: F22.run_people(per[c], TABLE.c[TABLE.index(c)], R.FS) for c in CHANNELS}
    obs = {"worst_c_max": max(v["worst_c"] for v in res.values()),
           "frames_changed_max": max(v["frames_changed_counted"] for v in res.values()),
           "by_channel": {c: {"worst_c": v["worst_c"], "frames_changed": v["frames_changed_counted"]}
                          for c, v in res.items()},
           "people": len(people), "rule": rule, "installed": installed, "test_files": len(paths)}
    sc = reg.score(tok, obs)
    out = REGISTRY.parent / "results" / f"{TEST_ID}.{tok.run_id}.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps({"test_id": TEST_ID, "run_id": tok.run_id, "passed": sc.passed, "scored_at": sc.scored_at,
                               "observed": sc.observed, "detail": sc.detail}, indent=1, default=str) + "\n")
    print(json.dumps({"passed": sc.passed, **obs}, default=str))
    return 0


def main(argv=None) -> int:
    a = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    a.add_argument("action", choices=("register", "run"))
    a.add_argument("--approved", action="store_true", help="the operator approved a sitting above 5 h")
    a.add_argument("--diagnose", action="store_true", help="unscored: per window, delay and person detail (D162)")
    args = a.parse_args(argv)
    if args.action == "register":
        print(json.dumps(Registry(REGISTRY).register(PREDICTION)))
        return 0
    return run(args.approved, args.diagnose)


if __name__ == "__main__":
    sys.exit(main())
