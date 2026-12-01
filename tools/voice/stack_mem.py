"""Peak memory of the whole live stack with one TTS candidate in place of Kokoro (operator cap: 12 GB in total).

    python3 tools/voice/stack_mem.py <adapter> --py <python> [--tag T] [--seconds 240] [--env K=V ...] [--device D]

Starts the build's own load session without its voice (tools/week0/load_session.py --with-models --with-pool
--with-timing: the engine core, both recognisers, the idle Claude pool and the MaAI timing model), with its heartbeat
in ~/affect-models/voice/week0 so the build loop's ~/.affect-week0 is untouched. After 30 s it runs the candidate's
speed lines (research/voice/harness/run.py speed) again and again until the session ends. Both process trees are sampled
together every 0.5 s with the same phys_footprint sampler (tools/voice/memwatch.py); the peak of their sum is the
stack figure. The page with her face runs in Chrome, outside these trees: its measured peak, 2.22 GB
(research/build/timing-model.md, 2026-11-30), is added, as that note adds it. Writes
~/affect-models/voice/stack/<tag>.json. Standard library only.

--py is the candidate's own Python: the engine's .venv/bin/python for ming_live (the live path imports the kokoro
package for its mouth timing), ~/affect-models/voice/envs/mlx/bin/python for the MLX candidates. Only the candidate
gets HF_HOME=~/affect-models/voice/hf, for its downloads; the stack keeps its own environment. A candidate run that
exits with an error stops the measurement, so a crash is never recorded as a peak.
"""
from __future__ import annotations

import argparse
import json
import os
import subprocess
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
VOICE = Path.home() / "affect-models" / "voice"
FACE_PAGE_GB = 2.22
sys.path.insert(0, str(HERE))
from memwatch import footprint, tree  # noqa: E402


def gb(pids) -> float:
    return sum(footprint(p) for p in pids) / 1e9


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("adapter")
    ap.add_argument("--py", required=True)
    ap.add_argument("--tag")
    ap.add_argument("--seconds", type=float, default=240.0)
    ap.add_argument("--env", action="append", default=[])
    ap.add_argument("--device", default="mps")
    a = ap.parse_args()
    tag = a.tag or a.adapter
    out = VOICE / "stack"
    out.mkdir(parents=True, exist_ok=True)
    (VOICE / "week0").mkdir(exist_ok=True)
    env = os.environ | {"AFFECT_WEEK0_DIR": str(VOICE / "week0")}
    tts_env = env | {"HF_HOME": str(VOICE / "hf")} | dict(kv.split("=", 1) for kv in a.env)
    log = open(out / f"{tag}.log", "w")
    stack = subprocess.Popen(["uv", "run", "--no-sync", "python", "-m", "tools.week0.load_session", "--seconds",
                              str(a.seconds), "--with-models", "--with-pool", "--with-timing"],
                             cwd=ROOT, env=env, stdout=log, stderr=subprocess.STDOUT)
    t0 = time.time()
    tts, runs, xs = None, 0, []
    while stack.poll() is None:
        if tts is None or tts.poll() is not None:
            if tts is not None and tts.returncode:
                stack.terminate()
                stack.wait()
                print(f"{a.adapter} exited with {tts.returncode}; see {out / f'{tag}.log'}. Nothing recorded.", file=sys.stderr)
                return 1
            if time.time() - t0 > 30:
                runs += tts is not None
                tts = subprocess.Popen([a.py, "-I", str(ROOT / "research" / "voice" / "harness" / "run.py"), a.adapter, "speed",
                                        "--device", a.device, "--out", str(VOICE / "stack" / tag), "--ref",
                                        str(VOICE / "ref" / "af_bella_ref.wav")],
                                       cwd=ROOT, env=tts_env, stdout=log, stderr=subprocess.STDOUT)
        s = gb(tree(stack.pid))
        v = gb(tree(tts.pid)) if tts is not None and tts.poll() is None else 0.0
        xs.append((round(time.time() - t0, 1), round(s, 3), round(v, 3)))
        time.sleep(0.5)
    if tts is not None and tts.poll() is None:
        tts.terminate()
    both = [x for x in xs if x[2] > 0]
    peak = max(both, key=lambda x: x[1] + x[2]) if both else None
    rec = {"adapter": a.adapter, "env": a.env, "device": a.device, "tts_runs_completed": runs, "samples": len(xs),
           "stack_peak_gb": max(x[1] for x in xs), "tts_peak_gb": max((x[2] for x in xs), default=0.0),
           "sum_peak_gb": round(peak[1] + peak[2], 3) if peak else None, "face_page_gb": FACE_PAGE_GB,
           "total_gb": round(peak[1] + peak[2] + FACE_PAGE_GB, 3) if peak else None, "cap_gb": 12.0,
           "series": xs}
    (out / f"{tag}.json").write_text(json.dumps(rec))
    print(json.dumps({k: v for k, v in rec.items() if k != "series"}))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
