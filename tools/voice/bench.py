"""One candidate end to end, the same way for every model (research/voice/report.md).

    python3 tools/voice/bench.py <adapter> --py <candidate env python> [--tag NAME] [--env K=V ...] [--keep]

1. Refuses to start below the disk floor (26 GiB free).
2. samples and quality: WAVs under ~/affect-models/voice/out/<tag>.
3. speed under memwatch, only when no heavy job runs (the build loop's extraction, face or training jobs, or more
   than 1.5 cores busy outside this run); otherwise it waits and retries, up to an hour.
4. metrics in the metrics environment.
5. Unless --keep, deletes the candidate's downloaded weights from ~/affect-models/voice/hf (the WAVs and numbers stay).
Standard library only.
"""
from __future__ import annotations

import argparse
import json
import os
import shutil
import subprocess
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
VOICE = Path.home() / "affect-models" / "voice"
FLOOR = 26 * 1024 ** 3
HEAVY = ("m6_extract", "tools/face", "fate", "train", "lhm", "kyutai_seamless", "load_session")


def busy() -> str | None:
    out = subprocess.run(["ps", "-Ao", "pid=,pcpu=,command="], capture_output=True, text=True).stdout
    me = os.getpid()
    load, names = 0.0, []
    for line in out.splitlines():
        pid, cpu, cmd = line.split(None, 2)
        if int(pid) == me or "voice/harness" in cmd or "tools/voice" in cmd or "engine/voice" in cmd:
            continue
        if any(h in cmd for h in HEAVY) and "grep" not in cmd:
            names.append(cmd[:80])
        load += float(cpu)
    if names:
        return f"heavy job: {names[0]}"
    return f"{load:.0f}% CPU in other processes" if load > 150 else None


def prune_blobs(hub: Path = VOICE / "hf" / "hub") -> int:
    """Delete blobs no snapshot links to (huggingface_hub 2.x keeps one shared hub/blobs pool); bytes freed."""
    live = {p.resolve() for p in hub.glob("models--*/snapshots/*/**/*") if p.is_symlink()}
    freed = 0
    for b in (hub / "blobs").rglob("*"):
        if b.is_file() and not b.is_symlink() and "." not in b.name and b.resolve() not in live:
            freed += b.stat().st_size
            b.unlink()
            for side in (b.with_name(b.name + ".refs"), b.with_name(b.name + ".lock")):
                side.unlink(missing_ok=True)
    return freed


def run(cmd, env, log: Path) -> int:
    with open(log, "w") as f:
        return subprocess.call(cmd, env=env, stdout=f, stderr=subprocess.STDOUT, cwd=ROOT)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("adapter")
    ap.add_argument("--py", required=True)
    ap.add_argument("--tag")
    ap.add_argument("--env", action="append", default=[])
    ap.add_argument("--modes", default="samples,quality,speed,metrics")
    ap.add_argument("--keep", action="store_true")
    a = ap.parse_args()
    tag = a.tag or a.adapter
    if shutil.disk_usage(Path.home()).free < FLOOR:
        sys.exit("below the 26 GiB disk floor")
    out = VOICE / "out" / tag
    out.mkdir(parents=True, exist_ok=True)
    env = os.environ | {"HF_HOME": str(VOICE / "hf"), "TORCH_HOME": str(VOICE / "hf" / "torch")}
    env |= dict(kv.split("=", 1) for kv in a.env)
    before = set((VOICE / "hf" / "hub").glob("models--*"))
    base = [a.py, "-I", str(ROOT / "research" / "voice" / "harness" / "run.py"), a.adapter]
    ref = ["--ref", str(VOICE / "ref" / "af_bella_ref.wav")]
    modes = a.modes.split(",")
    for mode in ("samples", "quality"):
        if mode in modes:
            rc = run(base + [mode, "--out", str(out)] + ref, env, out / f"{mode}.log")
            print(mode, "rc", rc, flush=True)
            if rc and mode == "samples":
                return rc
    if "speed" in modes:
        t0 = time.time()
        while (why := busy()) and time.time() - t0 < 3600:
            print("waiting:", why, flush=True)
            time.sleep(120)
        if why:
            print("speed skipped:", why)
        else:
            sp = VOICE / "speed" / tag
            rc = run([sys.executable, str(HERE / "memwatch.py"), str(sp) + ".mem.json", "--"] + base +
                     ["speed", "--out", str(sp)] + ref, env, Path(str(sp) + ".log"))
            if rc == 0:
                s = json.loads((sp / "speed.json").read_text())["speed"]
                m = json.loads(Path(str(sp) + ".mem.json").read_text())
                print("speed", {k: round(v, 3) for k, v in s.items() if k != "rows"}, "peak_gb", m["peak_gb"])
            else:
                print("speed rc", rc)
    if "metrics" in modes:
        rc = run([str(VOICE / "envs" / "metrics" / "bin" / "python"), "-I", str(HERE / "metrics.py"), str(out)],
                 env, out / "metrics.log")
        if rc == 0:
            d = json.loads((out / "metrics.json").read_text())
            for mode, s in d["summary"].items():
                print(mode, {k: round(v, 3) for k, v in s.items()})
        else:
            print("metrics rc", rc)
    if not a.keep:
        for p in set((VOICE / "hf" / "hub").glob("models--*")) - before:
            shutil.rmtree(p)
            print("deleted", p.name)
        print("blobs freed GB", round(prune_blobs() / 1e9, 2))
    print("free GB", round(shutil.disk_usage(Path.home()).free / 1e9, 1))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
