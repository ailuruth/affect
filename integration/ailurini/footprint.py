"""Peak physical footprint of Ailurini with her face, by part, sampled once a second until stdin closes (the same
per-process number as tools/week0/memory.py, the one Activity Monitor shows). The parts are found under one root pid:
the root itself (Ailurini's server), every descendant tree started from a python (this engine's adapter), and every
descendant tree started from Chrome (the page with her face). Prints one JSON object when stdin closes.

    .venv/bin/python -m integration.ailurini.footprint ROOT_PID
"""
from __future__ import annotations

import json
import os
import subprocess
import sys
import threading

import numpy as np

from tools.week0.memory import footprint_bytes, tree_pids


def parts(root: int) -> dict:
    out = subprocess.run(["ps", "-A", "-o", "pid=,ppid=,comm="], capture_output=True, text=True, check=True).stdout
    rows, comm = [], {}
    for line in out.splitlines():
        pid, ppid, name = line.split(None, 2)
        rows.append((int(pid), int(ppid), 0))
        comm[int(pid)] = name
    groups = {"ailurini": {root}, "engine": set(), "chrome": set()}
    for pid, ppid, _ in rows:
        if ppid != root or pid == os.getpid():
            continue
        name = comm[pid].lower()
        key = "chrome" if "chrome" in name else "engine" if "python" in name else "ailurini"
        groups[key] |= tree_pids([(p, pp, 0) for p, pp, _ in rows], [pid])
    return groups


def main(argv=None) -> int:
    root = int((argv or sys.argv[1:])[0])
    samples = []
    done = threading.Event()
    threading.Thread(target=lambda: (sys.stdin.read(), done.set()), daemon=True).start()
    while not done.is_set():
        gb = {k: sum(footprint_bytes(p) for p in pids) / 1e9 for k, pids in parts(root).items()}
        gb["total"] = sum(gb.values())
        samples.append(gb)
        done.wait(1.0)
    report = {"samples": len(samples)}
    for k in ("ailurini", "engine", "chrome", "total"):
        xs = np.array([s[k] for s in samples]) if samples else np.zeros(1)
        report[k] = {"peak_gb": round(float(xs.max()), 3), "median_gb": round(float(np.median(xs)), 3)}
    print(json.dumps(report))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
