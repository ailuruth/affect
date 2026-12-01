"""D181's live parts under load, for a combined memory run beside tools/voice/stack_mem.py: the engine's AEC3
(engine/boundary/aec.py) and the backchannel detector (engine/boundary/backchannel.py) on 20-ms frames in real time,
and the learned mouth (engine/output/lipsync.py) on a 3-s sentence every 4 s, all on synthetic audio (no person, no
recording). Samples its own physical footprint each second and prints the peak at the end.
    uv run python -m tools.d181_load --seconds 240
"""
from __future__ import annotations

import argparse
import json
import os
import time

import numpy as np


def main(argv=None) -> int:
    a = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    a.add_argument("--seconds", type=float, default=240.0)
    x = a.parse_args(argv)
    from engine.boundary.aec import RATE, LiveAEC
    from engine.boundary.backchannel import BackchannelDetector, HerTimeline
    from engine.output import lipsync as L
    from tools.week0.memory import tree_footprint_kb
    rng = np.random.default_rng(0)
    t = np.arange(24000 * 3) / 24000
    sentence = (0.2 * np.sin(2 * np.pi * 180 * t) * (np.sin(2 * np.pi * 3 * t) > 0)).astype(np.float32)
    aec, det, tl = LiveAEC(), BackchannelDetector(), HerTimeline()
    t0 = time.monotonic()
    peak, next_sentence, rid, k = 0.0, t0, 0, 0
    while time.monotonic() - t0 < x.seconds:
        now = time.monotonic()
        if now >= next_sentence:
            rid += 1
            aec.add(rid, sentence, 24000)
            aec.start(rid, now + 0.1)
            tl.add(rid, sentence, 24000)
            tl.start(rid, now + 0.1)
            L.learned(sentence, 24000)
            next_sentence = now + 4.0
        mic = (0.02 * rng.standard_normal(320)).astype(np.float32)
        y = aec.process((mic * 32767).astype("<i2").tobytes(), now)
        det.feed(y, now, tl)
        k += 1
        if k % 50 == 0:
            peak = max(peak, tree_footprint_kb([os.getpid()]) / 1e6)
        time.sleep(max(0.0, t0 + k * 320 / RATE - time.monotonic()))
    print(json.dumps({"d181_peak_gb": round(peak, 3), "frames": k, "sentences": rid}))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
