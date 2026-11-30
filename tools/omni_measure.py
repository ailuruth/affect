"""MiniCPM-o 4.5 on this Mac (operator decision of 2026-11-30, D155 point 3): drive llama.cpp-omni's server through
its own stream API and measure it. Starts `llama-omni-server` (the pinned, bridge-patched build, D157/D158) on a
local port, initialises a full-duplex session with a reference voice, feeds a WAV in 1-s chunk files (the layer
decides at 1 Hz), and per step records the prefill time, the time to the first output event, the events (text,
audio, listen) and the server tree's physical footprint (tools/week0/memory.py, as M1). Only published benchmark or
synthetic audio goes in (no microphone, no recordings); chunk files live in a temporary folder deleted afterwards.
    uv run python -m tools.omni_measure --wav input.wav [--ref-voice ref.wav] [--seconds 60]
"""
from __future__ import annotations

import argparse
import json
import shutil
import subprocess
import tempfile
import time
import urllib.request
from pathlib import Path

import numpy as np

from tools.week0.memory import tree_footprint_kb

RUNTIME = Path.home() / "affect-models" / "runtime" / "llama.cpp-omni"
MODEL = Path.home() / "affect-models" / "minicpm_o_4_5_gguf" / "MiniCPM-o-4_5-Q4_K_M.gguf"
PORT = 19181
SR = 16000


def parse_sse(lines) -> list:
    """[(event dict)] from server-sent-event lines ("data: {...}"); non-JSON keep-alives are skipped."""
    out = []
    for line in lines:
        line = line.strip()
        if not line.startswith("data:"):
            continue
        body = line[5:].strip()
        if body in ("", "[DONE]"):
            continue
        try:
            out.append(json.loads(body))
        except ValueError:
            continue
    return out


def kind_of(ev: dict) -> str:
    """text | audio | listen | done | other, from the protocol's event shapes (tools/server/protocol.h)."""
    t = str(ev.get("type", ev.get("event", "")))
    k = str(ev.get("kind", ev.get("delta", {}).get("kind", "") if isinstance(ev.get("delta"), dict) else ""))
    if "done" in t:
        return "done"
    return k if k in ("text", "audio", "listen") else ("text" if "text" in ev else "other")


def post(path: str, body: dict, stream: bool = False, timeout: float = 600.0):
    req = urllib.request.Request(f"http://127.0.0.1:{PORT}{path}", data=json.dumps(body).encode(),
                                 headers={"Content-Type": "application/json"})
    return urllib.request.urlopen(req, timeout=timeout) if stream else json.load(urllib.request.urlopen(req, timeout=timeout))


def write_chunks(wav: Path, folder: Path, seconds: float) -> list:
    import soundfile as sf
    x, sr = sf.read(str(wav), dtype="float32", always_2d=False)
    if x.ndim > 1:
        x = x.mean(1)
    if sr != SR:
        from scipy.signal import resample_poly
        x = resample_poly(x, SR, sr).astype(np.float32)
    n = min(int(seconds * SR), len(x))
    out = []
    for i, s in enumerate(range(0, n, SR)):
        p = folder / f"chunk_{i + 1:05d}.wav"
        sf.write(str(p), x[s:s + SR], SR)
        out.append(p)
    return out


def main(argv=None) -> int:
    a = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    a.add_argument("--wav", type=Path, required=True)
    a.add_argument("--ref-voice", type=Path, default=None)
    a.add_argument("--seconds", type=float, default=60.0)
    a.add_argument("--model", type=Path, default=MODEL)
    args = a.parse_args(argv)
    tmp = Path(tempfile.mkdtemp(prefix="omni_"))
    srv = subprocess.Popen([str(RUNTIME / "build" / "bin" / "llama-omni-server"), "-m", str(args.model),
                            "--host", "127.0.0.1", "--port", str(PORT)], cwd=str(RUNTIME),
                           stdout=open(tmp / "server.log", "w"), stderr=subprocess.STDOUT)
    peak, steps = 0, []
    try:
        t0 = time.time()
        while time.time() - t0 < 300:
            try:
                urllib.request.urlopen(f"http://127.0.0.1:{PORT}/health", timeout=2)
                break
            except OSError:
                time.sleep(1)
        t_ready = time.time() - t0
        ti = time.time()
        post("/v1/stream/omni_init", {"msg_type": 2, "use_tts": True, "duplex_mode": True,
                                      "voice_audio": str(args.ref_voice) if args.ref_voice else "",
                                      "output_dir": str(tmp / "out")})
        t_init = time.time() - ti
        for i, chunk in enumerate(write_chunks(args.wav, tmp, args.seconds), 1):
            tp = time.time()
            post("/v1/stream/prefill", {"audio_path_prefix": str(chunk), "cnt": i})
            prefill_ms = 1000 * (time.time() - tp)
            td = time.time()
            r = post("/v1/stream/decode", {"stream": True, "round_idx": i}, stream=True)
            first, kinds = None, []
            for raw in r:
                evs = parse_sse([raw.decode(errors="ignore")])
                for ev in evs:
                    if first is None:
                        first = 1000 * (time.time() - td)
                    kinds.append(kind_of(ev))
            peak = max(peak, 1024 * tree_footprint_kb([srv.pid]))
            steps.append({"s": i, "prefill_ms": round(prefill_ms, 1), "first_event_ms": round(first or -1, 1),
                          "decode_ms": round(1000 * (time.time() - td), 1), "kinds": kinds})
    finally:
        srv.terminate()
        try:
            srv.wait(timeout=30)
        except subprocess.TimeoutExpired:
            srv.kill()
        shutil.rmtree(tmp, ignore_errors=True)
    spoke = [s for s in steps if "audio" in s["kinds"] or "text" in s["kinds"]]
    print(json.dumps({"server_ready_s": round(t_ready, 1), "init_s": round(t_init, 1), "steps": len(steps),
                      "steps_speaking": len(spoke), "peak_footprint_gb": round(peak / 1e9, 2),
                      "first_speaking_step": spoke[0]["s"] if spoke else None,
                      "median_step_ms": float(np.median([s["prefill_ms"] + s["decode_ms"] for s in steps])) if steps else None,
                      "per_step": steps}))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
