"""Live system measures on the operator's M1 Pro 16 GB (research/eval/benchmarks/live-system.md).

Wraps the project's own instruments, which already exist in tools/ and are not changed here:
  - memory: tools.joint_memory (physical footprint of every process of the load session, summed, 1 Hz; the number
    Activity Monitor and `footprint` report), against the operator's 12-GB cap (D155, D161);
  - the conversation load: tools.week0.load_session --with-models --with-pool --with-tts --with-timing;
  - the face in the page: tools.face_check (frame rate, engine-to-drawn latency, Chrome's footprint);
  - capture-to-photon: tools.week0.echo_rig on a 240-fps rig video (analysed separately; needs the operator's rig).
Adds only system context the existing tools do not log: power source, swap before and after, and (optionally, sudo)
one powermetrics sample of CPU and GPU power.

    python3 research/eval/bench/bench.py live setup
    python3 research/eval/bench/bench.py live selfcheck        # the sampler reads a known 1.0 GB allocation
    python3 research/eval/bench/bench.py live score --system . [--seconds 600] [--with-face] [--powermetrics]

`--system` is the repository root whose stack is measured (normally `.`).
"""
from __future__ import annotations

import argparse
import json
import subprocess
import sys
import time
from pathlib import Path

import common

NAME, AREA, RUNS_ON = "live", "live", "Mac only (M1 Pro 16 GB)"
DOC = "research/eval/benchmarks/live-system.md"
CAP_GB = 12.0


def _ctx() -> dict:
    out = {}
    for key, cmd in (("power", ["pmset", "-g", "batt"]), ("swap", ["sysctl", "vm.swapusage"]),
                     ("memsize", ["sysctl", "hw.memsize"]), ("chip", ["sysctl", "-n", "machdep.cpu.brand_string"]),
                     ("os", ["sw_vers"])):
        try:
            out[key] = subprocess.run(cmd, capture_output=True, text=True, timeout=10).stdout.strip()
        except (OSError, subprocess.TimeoutExpired) as e:
            out[key] = f"unavailable: {e}"
    return out


def setup() -> None:
    common.require_mac("The live stack")
    common.sh(["uv", "sync"], cwd=common.REPO)
    print("ready: the project's own environment; models are the build's (engine/config/models.lock)")


def selfcheck() -> None:
    """Instrument check, not a benchmark: a child process allocates and touches 1.0 GB; the project's footprint sampler
    must read it within 5 %."""
    common.require_mac("The footprint sampler")
    code = ("import numpy as np, time, sys; a = np.ones(int(1e9) // 8); a[::512] = 2.0; "
            "print('ready', flush=True); time.sleep(5)")
    child = subprocess.Popen([sys.executable, "-c", code], stdout=subprocess.PIPE, text=True)
    child.stdout.readline()
    sys.path.insert(0, str(common.REPO))
    from tools.week0.memory import footprint_bytes  # the project's sampler, unchanged
    idle = subprocess.Popen([sys.executable, "-c", "import numpy, time; print('ready', flush=True); time.sleep(5)"],
                            stdout=subprocess.PIPE, text=True)
    idle.stdout.readline()
    got = (footprint_bytes(child.pid) - footprint_bytes(idle.pid)) / 1e9
    child.wait(), idle.wait()
    ok = abs(got - 1.0) <= 0.05
    common.record(NAME, "selfcheck", {"expected_gb": 1.0, "read_gb": round(got, 4), "pass": ok})
    if not ok:
        raise SystemExit(f"footprint sampler read {got:.3f} GB for a 1.0 GB allocation")


def score(system_dir: Path, *rest) -> None:
    common.require_mac("The live stack")
    p = argparse.ArgumentParser(prog="live score")
    p.add_argument("--seconds", type=float, default=600.0)
    p.add_argument("--with-face", action="store_true", help="also run tools.face_check (needs the page server)")
    p.add_argument("--powermetrics", action="store_true", help="one sudo powermetrics sample mid-run")
    a = p.parse_args(list(rest))
    before = _ctx()
    load = subprocess.Popen(["uv", "run", "python", "-m", "tools.week0.load_session", "--seconds", str(a.seconds),
                             "--with-models", "--with-pool", "--with-tts", "--with-timing"], cwd=system_dir)
    mem = subprocess.Popen(["uv", "run", "python", "-m", "tools.joint_memory"], cwd=system_dir,
                           stdout=subprocess.PIPE, text=True)
    face = pm = None
    if a.with_face:
        time.sleep(20)
        face = subprocess.run(["uv", "run", "python", "-m", "tools.face_check", "--headed", "--seconds",
                               str(min(100, a.seconds / 2))], cwd=system_dir, capture_output=True, text=True)
    if a.powermetrics:
        pm = subprocess.run(["sudo", "powermetrics", "-n", "1", "-i", "5000", "--samplers", "cpu_power,gpu_power"],
                            capture_output=True, text=True).stdout
    mem_out, _ = mem.communicate()
    load.wait()
    m = json.loads(mem_out.strip().splitlines()[-1]) if mem_out.strip() else {}
    face_out = face.stdout if face is not None else None   # chrome_tree_peak_gb JSON line + "page:" fps/latency
    payload = {"seconds": a.seconds, "memory": m, "face_check_stdout": face_out, "powermetrics": pm,
               "context_before": before, "context_after": _ctx(), "cap_gb": CAP_GB,
               "within_cap_stack_only": (m.get("peak_gb", 1e9) <= CAP_GB) if m else None}
    common.record(NAME, "score", payload)
