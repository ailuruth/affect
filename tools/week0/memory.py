"""Check 9: peak memory of all processes of the load session (and their children), summed, over the session.

Samples each process's physical footprint (macOS `proc_pid_rusage`, the number Activity Monitor and `footprint`
report) once a second until the load session ends. The first version summed `ps` RSS, which leaves out the GPU
buffers MLX allocates: on the operator's Mac it read 0.49 GB for a Kyutai worker whose footprint was 7.0 GB (D111). Above 6.0 GB the table's
steps apply in order (4-bit Kyutai, then a Claude pool of 2, then 1); run again with --step for each. Run while the
load session runs (start both together):
    uv run python -m tools.week0.memory [--step plan_a|kyutai_4bit|pool_2|pool_1]
"""
from __future__ import annotations

import ctypes
import subprocess
import sys
import time

from tools.week0 import common, thresholds


class _RusageV2(ctypes.Structure):
    _fields_ = [("uuid", ctypes.c_uint8 * 16)] + [(n, ctypes.c_uint64) for n in (
        "user_time", "system_time", "pkg_idle_wkups", "interrupt_wkups", "pageins", "wired_size", "resident_size",
        "phys_footprint", "proc_start_abstime", "proc_exit_abstime", "child_user_time", "child_system_time",
        "child_pkg_idle_wkups", "child_interrupt_wkups", "child_pageins", "child_elapsed_abstime",
        "diskio_bytesread", "diskio_byteswritten", "cpu_time_qos_default", "cpu_time_qos_maintenance",
        "cpu_time_qos_background", "cpu_time_qos_utility", "cpu_time_qos_legacy", "cpu_time_qos_user_initiated",
        "cpu_time_qos_user_interactive", "billed_system_time", "serviced_system_time")]


def footprint_bytes(pid: int) -> int:
    """Physical footprint of one process (bytes), 0 if it is gone (macOS libproc, RUSAGE_INFO_V2)."""
    lib = ctypes.CDLL("/usr/lib/libproc.dylib")
    r = _RusageV2()
    return int(r.phys_footprint) if lib.proc_pid_rusage(int(pid), 2, ctypes.byref(r)) == 0 else 0


def tree_footprint_kb(roots) -> int:
    """Sum of the physical footprints (KB) of the given pids and all their descendants (one `ps` snapshot for
    the tree)."""
    out = subprocess.run(["ps", "-A", "-o", "pid=,ppid="], capture_output=True, text=True, check=True).stdout
    rows = [tuple(int(v) for v in line.split()) + (0,) for line in out.splitlines() if line.strip()]
    pids = tree_pids(rows, roots)
    return sum(footprint_bytes(p) for p in pids) // 1024


def tree_pids(rows, roots) -> set:
    kids = {}
    for pid, ppid, _ in rows:
        kids.setdefault(ppid, []).append(pid)
    seen, stack = set(), list(roots)
    while stack:
        q = stack.pop()
        if q in seen:
            continue
        seen.add(q)
        stack += kids.get(q, [])
    return seen


def tree_sum(rows, roots) -> int:
    kids = {}
    for pid, ppid, _ in rows:
        kids.setdefault(ppid, []).append(pid)
    rss = {pid: r for pid, _, r in rows}
    seen, stack = set(), list(roots)
    while stack:
        p = stack.pop()
        if p in seen:
            continue
        seen.add(p)
        stack += kids.get(p, [])
    return sum(rss.get(p, 0) for p in seen)


def main(argv=None) -> int:
    p = common.parser(__doc__)
    p.add_argument("--step", choices=thresholds.MEMORY_STEPS, default="plan_a")
    args = p.parse_args(argv)
    common.require_mac()
    load = common.require_full_load(args)
    peak_kb, n, hb_components = 0, 0, []
    while True:
        hb = common.load_status()
        if hb is None:
            break
        hb_components = hb.get("components", [])
        peak_kb = max(peak_kb, tree_footprint_kb(hb["pids"]))
        n += 1
        time.sleep(1.0)
    if n < 60:
        raise common.Refused(f"only {n} samples: start this check together with the load session")
    v = thresholds.memory(round(peak_kb / 1e6, 3), args.step)
    return common.finish(v, args, load=load, note=f"{n} samples; physical footprint; components {'+'.join(hb_components)}")


if __name__ == "__main__":
    sys.exit(main())
