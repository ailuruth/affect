"""Speed and memory of a published turn-taking model on this Mac (D161 point 6; research/build/timing-model.md).
Runs in its own environment (~/affect-models/runtime/timing/.venv, with the `maai` package), never in the engine's.
Feeds synthetic 2-channel 16-kHz audio (no person, no recording) through MaAI's own per-frame `process()` step, exactly
as its real-time worker does, and reports per model: load time, per-frame compute (median, p95, max), the real-time
factor (compute time / audio time), the frame period, and the process's peak resident memory.
    ~/affect-models/runtime/timing/.venv/bin/python tools/timing_measure.py --lang en --model-type normal --frame-rate 10
"""
from __future__ import annotations

import argparse
import json
import os
import resource
import sys
import time
from pathlib import Path

import numpy as np

HOME = Path.home() / "affect-models" / "runtime" / "timing"
SR = 16000


def synthetic(seconds: float, seed: int = 0) -> tuple:
    """Two channels taking turns: band-limited noise bursts with a 150-Hz carrier, 2-4 s turns, 0.3-1 s gaps."""
    r = np.random.default_rng(seed)
    n = int(seconds * SR)
    x = [np.zeros(n, np.float32), np.zeros(n, np.float32)]
    t, who = 0, 0
    while t < n:
        d = int(r.uniform(2, 4) * SR)
        tt = np.arange(min(d, n - t)) / SR
        x[who][t:t + len(tt)] = (0.1 * np.sin(2 * np.pi * 150 * tt) * (1 + 0.5 * np.sin(2 * np.pi * 4 * tt))
                                 + 0.02 * r.standard_normal(len(tt))).astype(np.float32)
        t += d + int(r.uniform(0.3, 1.0) * SR)
        who = 1 - who
    return x[0], x[1]


def summary(times: list, frame_s: float) -> dict:
    a = np.asarray(times)
    return {"frames": int(a.size), "frame_period_ms": round(1000 * frame_s, 1),
            "compute_ms_median": round(1000 * float(np.median(a)), 2),
            "compute_ms_p95": round(1000 * float(np.percentile(a, 95)), 2),
            "compute_ms_max": round(1000 * float(a.max()), 2),
            "rtf": round(float(a.sum()) / (a.size * frame_s), 4)}


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--mode", default="vap")
    ap.add_argument("--lang", default="en")
    ap.add_argument("--model-type", default="normal", choices=("normal", "normal-ver2"))
    ap.add_argument("--frame-rate", type=float, default=10)
    ap.add_argument("--mc", type=int, default=1)
    ap.add_argument("--seconds", type=float, default=120.0)
    ap.add_argument("--threads", type=int, default=0)
    ap.add_argument("--channels", type=int, default=2, choices=(1, 2), help="2: user and system; 1: user only")
    ap.add_argument("--realtime", action="store_true", help="feed frames at real-time pace (for the joint load run)")
    a = ap.parse_args(argv)
    os.environ.setdefault("HF_HOME", str(HOME / "hf"))
    os.environ.setdefault("HF_HUB_DISABLE_TELEMETRY", "1")
    import torch
    if a.threads:
        torch.set_num_threads(a.threads)
    from maai import Maai, MaaiInput
    t0 = time.time()
    kw = dict(mode=a.mode, lang=a.lang, frame_rate=a.frame_rate, audio_ch1=MaaiInput.Chunk(),
              device="cpu", model_type=a.model_type, cpc_model=str(HOME / "cpc" / "60k_epoch4-d0f474de.pt"),
              cache_dir=str(HOME / "hf"))
    if a.channels == 2:
        kw["audio_ch2"] = MaaiInput.Chunk()
    if a.mode == "vap":
        kw["mc"] = bool(a.mc)
    m = Maai(**kw)
    load_s = time.time() - t0
    x1, x2 = synthetic(a.seconds)
    step = int(SR / a.frame_rate)
    times = []
    t_start = time.perf_counter()
    for i, s in enumerate(range(0, len(x1) - step + 1, step)):
        if a.realtime:
            time.sleep(max(0.0, t_start + i * step / SR - time.perf_counter()))
        t = time.perf_counter()
        m.process(x1[s:s + step], x2[s:s + step])
        times.append(time.perf_counter() - t)
        while not m.result_dict_queue.empty():
            m.result_dict_queue.get_nowait()
    warm = times[int(5 * a.frame_rate):]          # the first 5 s fill the context buffer
    peak = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss           # bytes on macOS
    out = {"mode": a.mode, "lang": a.lang, "model_type": a.model_type, "frame_rate": a.frame_rate,
           "mc": bool(a.mc), "channels": a.channels, "variant": getattr(m, "variant", None), "torch_threads": torch.get_num_threads(),
           "load_s": round(load_s, 1), "audio_s": a.seconds, **summary(warm, 1.0 / a.frame_rate),
           "peak_rss_gb": round(peak / 1e9, 3)}
    print(json.dumps(out))
    return 0


if __name__ == "__main__":
    sys.exit(main())
