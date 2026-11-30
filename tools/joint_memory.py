"""Peak physical footprint of the whole running load session, every process of it summed (the same sampler as check
9, tools/week0/memory.py), without judging it against check 9's 6-GB line: for the operator's 12-GB cap on the engine
together with its real-time timing model (D161). Start it together with
    uv run python -m tools.week0.load_session --with-models --with-pool --with-tts --with-timing
and it samples once a second until the session ends; prints the peak, the median and the components.
    uv run python -m tools.joint_memory
"""
from __future__ import annotations

import json
import sys
import time

import numpy as np

from tools.week0 import common
from tools.week0.memory import tree_footprint_kb


def main() -> int:
    t0 = time.time()
    while common.load_status() is None:
        if time.time() - t0 > 120:
            print("no load session running", file=sys.stderr)
            return 2
        time.sleep(1.0)
    xs, comps = [], []
    while (hb := common.load_status()) is not None:
        comps = hb.get("components", [])
        xs.append(tree_footprint_kb(hb["pids"]) / 1e6)
        time.sleep(1.0)
    print(json.dumps({"samples": len(xs), "components": comps, "peak_gb": round(max(xs), 3),
                      "median_gb": round(float(np.median(xs)), 3), "cap_gb": 12.0}))
    return 0


if __name__ == "__main__":
    sys.exit(main())
