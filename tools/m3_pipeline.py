"""After the splits_v3 transfer: every M3 fit on its train side in dependency order, then the M3 data check and the
held-out tests (D143). Each step is its own process (`uv run --no-sync python -m ...`, the model hub offline); the
pipeline stops at the first step that fails, and every step's output goes to one log. The log is not tracked by git (a git operation on an open log would detach
the running pipeline's writes from the visible file, as happened once, D153); a summary is committed afterwards.

Order: text (projection, words model) -> Λ -> population reader -> q̂ -> L_d -> turn model -> θ_end -> gates (collect, fit) -> signs -> data check -> F16 and F24
round 2 (registered just before their runs; a replication, not blind) -> F22 (sealed blind, D141) -> F15 (sealed blind, D152).
    uv run python -m tools.m3_pipeline [--wait-pid PID] [--log FILE]
"""
from __future__ import annotations

import argparse
import datetime as dt
import os
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
STEPS = (
    ["engine.dyads.fit_text"], ["engine.dyads.fit_lambda"], ["engine.dyads.fit_popreader"],
    ["engine.dyads.fit_qhat"], ["engine.dyads.fit_ld"], ["engine.dyads.fit_turns"], ["engine.dyads.fit_theta_end"], ["engine.dyads.fit_gates", "collect", "--directions", "3000"],
    ["engine.dyads.fit_gates", "fit"], ["engine.dyads.fit_signs"], ["eval.m3_data_check"],
    ["eval.f16_lambda", "register", "--round", "2"], ["eval.f16_lambda", "run", "--round", "2"],
    ["eval.f24_qhat", "register", "--round", "2"], ["eval.f24_qhat", "run", "--round", "2"],
    ["eval.f22_recorded", "run"], ["eval.f15_gate", "run"],
)


def now() -> str:
    return dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def alive(pid: int) -> bool:
    try:
        os.kill(pid, 0)
        return True
    except OSError:
        return False


def transfer_complete() -> tuple:
    """(complete, missing count): every planned file reduced, or known empty (the transfer counts those as failed with
    the empty-array error; they never reduce)."""
    import json
    from engine.dyads import transfer as T
    missing = [x for x in T.plan() if not T.reduced_path(*x[1:]).exists()]
    prog = json.loads((T.OUT / "progress.json").read_text())
    empty = sum(v for k, v in prog.get("errors", {}).items() if "size 0" in k)
    other = prog.get("failed", 0) - empty
    return len(missing) <= empty and other == 0, len(missing)


def main(argv=None) -> int:
    a = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    a.add_argument("--wait-pid", type=int, default=None)
    a.add_argument("--log", type=Path, default=ROOT / "research" / "build" / "m3-pipeline.log")
    a.add_argument("--from", dest="start", default=None,
                   help="resume at this step's module (the steps before it are complete on disk)")
    args = a.parse_args(argv)
    if args.wait_pid:
        while alive(args.wait_pid):
            time.sleep(30)
    ok, missing = transfer_complete()
    log = open(args.log, "a")
    log.write(f"== pipeline {now()}: transfer complete {ok} ({missing} planned files not reduced)\n")
    log.flush()
    if not ok:
        log.write("stopped: the transfer is not complete; rerun it first\n")
        return 3
    env = dict(os.environ, HF_HUB_OFFLINE="1", PYTHONWARNINGS="ignore")
    steps = list(STEPS)
    if args.start:
        first = next(i for i, s in enumerate(steps) if s[0] == args.start)
        log.write(f"== resumed at {args.start} (earlier steps complete on disk)\n")
        steps = steps[first:]
    for step in steps:
        log.write(f"== {' '.join(step)} {now()}\n")
        log.flush()
        rc = subprocess.call(["uv", "run", "--no-sync", "python", "-m", *step], cwd=ROOT, stdout=log, stderr=log, env=env)
        if rc != 0:
            log.write(f"FAILED {' '.join(step)} with exit {rc} at {now()}\n")
            return rc
    log.write(f"== pipeline done {now()}\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
