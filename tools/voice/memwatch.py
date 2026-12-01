"""Peak physical footprint of a command and all its child processes (macOS libproc phys_footprint, the number
Activity Monitor shows and the one tools/week0/memory.py sums for the live stack). Standard library only.

    python3 tools/voice/memwatch.py OUT.json -- <command ...>
"""
from __future__ import annotations

import ctypes
import json
import subprocess
import sys
import time


class _RusageV2(ctypes.Structure):
    _fields_ = [("uuid", ctypes.c_uint8 * 16)] + [(n, ctypes.c_uint64) for n in (
        "user_time", "system_time", "pkg_idle_wkups", "interrupt_wkups", "pageins", "wired_size", "resident_size",
        "phys_footprint", "proc_start_abstime", "proc_exit_abstime", "child_user_time", "child_system_time",
        "child_pkg_idle_wkups", "child_interrupt_wkups", "child_pageins", "child_elapsed_abstime",
        "diskio_bytesread", "diskio_byteswritten", "cpu_time_qos_default", "cpu_time_qos_maintenance",
        "cpu_time_qos_background", "cpu_time_qos_utility", "cpu_time_qos_legacy", "cpu_time_qos_user_initiated",
        "cpu_time_qos_user_interactive", "billed_system_time", "serviced_system_time")]


_LIB = ctypes.CDLL("/usr/lib/libproc.dylib")


def footprint(pid: int) -> int:
    r = _RusageV2()
    return int(r.phys_footprint) if _LIB.proc_pid_rusage(int(pid), 2, ctypes.byref(r)) == 0 else 0


def tree(root: int) -> set:
    out = subprocess.run(["ps", "-A", "-o", "pid=,ppid="], capture_output=True, text=True).stdout
    kids = {}
    for line in out.splitlines():
        p, pp = (int(x) for x in line.split())
        kids.setdefault(pp, []).append(p)
    seen, stack = set(), [root]
    while stack:
        q = stack.pop()
        if q not in seen:
            seen.add(q)
            stack += kids.get(q, [])
    return seen


def main() -> int:
    out, cmd = sys.argv[1], sys.argv[sys.argv.index("--") + 1:]
    proc = subprocess.Popen(cmd)
    xs = []
    while proc.poll() is None:
        xs.append(sum(footprint(p) for p in tree(proc.pid)))
        time.sleep(0.25)
    rec = {"cmd": cmd, "returncode": proc.returncode, "samples": len(xs),
           "peak_gb": round(max(xs, default=0) / 1e9, 3)}
    with open(out, "w") as f:
        json.dump(rec, f)
    print(json.dumps({k: rec[k] for k in ("returncode", "samples", "peak_gb")}))
    return proc.returncode


if __name__ == "__main__":
    raise SystemExit(main())
