"""Run one TTS candidate in its own environment and write WAVs plus a JSON record (research/voice/report.md).

    <env>/bin/python research/voice/harness/run.py <adapter> <mode> --out DIR [--device mps|cpu] [--ref WAV]

An adapter is research/voice/harness/adapters/<adapter>.py with a class Voice(device, ref): `fs`, `say(text, style)` returning
mono float audio, and optionally `stream(text, style)` yielding chunks.

Modes:
  samples  the four listening lines (texts.STYLES) as <style>.wav
  quality  the 20 Harvard sentences as h00.wav ... h19.wav (neutral)
  speed    after two warm-up lines: time to first audio and real-time factor on 12 lines
  ref      texts.REFERENCE as ref.wav (the cloning reference, rendered by the reference voice)
Time to first audio is the first non-empty chunk of `stream`; without `stream` it is the whole synthesis time.
"""
from __future__ import annotations

import argparse
import importlib.util
import json
import sys
import time
import wave
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.append(str(HERE / "adapters"))


def _module(path: Path, name: str):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


T = _module(HERE / "texts.py", "voice_texts")


def write_wav(path: Path, x, fs: int) -> float:
    x = np.clip(np.asarray(x, np.float32).ravel(), -1.0, 1.0)
    with wave.open(str(path), "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(int(fs))
        w.writeframes((x * 32767).astype("<i2").tobytes())
    return len(x) / fs


def timed(v, text: str, style: str) -> tuple:
    """(audio, seconds to first non-empty chunk, total seconds)."""
    t0 = time.perf_counter()
    first, parts = None, []
    for c in (v.stream(text, style) if hasattr(v, "stream") else [v.say(text, style)]):
        c = np.asarray(c, np.float32).ravel()
        if first is None and c.size:
            first = time.perf_counter() - t0
        parts.append(c)
    total = time.perf_counter() - t0
    return (np.concatenate(parts) if parts else np.zeros(0, np.float32)), first, total


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("adapter")
    ap.add_argument("mode", choices=["samples", "quality", "speed", "ref"])
    ap.add_argument("--out", required=True, type=Path)
    ap.add_argument("--device", default="mps")
    ap.add_argument("--ref", default=None)
    a = ap.parse_args()
    a.out.mkdir(parents=True, exist_ok=True)
    t0 = time.perf_counter()
    v = _module(HERE / "adapters" / f"{a.adapter}.py", f"voice_{a.adapter}").Voice(device=a.device, ref=a.ref)
    rec = {"adapter": a.adapter, "mode": a.mode, "device": a.device, "fs": v.fs, "load_s": time.perf_counter() - t0,
           "streaming": hasattr(v, "stream"), "files": {}}
    if a.mode == "samples":
        for style, text in T.STYLES.items():
            audio, _, total = timed(v, text, style)
            rec["files"][f"{style}.wav"] = {"text": text, "dur": write_wav(a.out / f"{style}.wav", audio, v.fs),
                                           "synth_s": total}
    elif a.mode == "quality":
        for i, text in enumerate(T.HARVARD):
            audio, _, total = timed(v, text, "neutral")
            rec["files"][f"h{i:02d}.wav"] = {"text": text, "dur": write_wav(a.out / f"h{i:02d}.wav", audio, v.fs),
                                            "synth_s": total}
    elif a.mode == "ref":
        audio, _, _ = timed(v, T.REFERENCE, "neutral")
        rec["files"]["ref.wav"] = {"text": T.REFERENCE, "dur": write_wav(a.out / "ref.wav", audio, v.fs)}
    elif a.mode == "speed":
        for text in T.CONVERSATION[:2]:
            timed(v, text, "neutral")
        rows = []
        for text in T.CONVERSATION + T.HARVARD[:6]:
            audio, first, total = timed(v, text, "neutral")
            dur = len(audio) / v.fs
            rows.append({"text": text, "ttfa_s": first, "total_s": total, "dur_s": dur,
                         "rtf": total / dur if dur else None})
        ok = [r for r in rows if r["rtf"]]
        rec["speed"] = {"rows": rows,
                        "ttfa_median_s": float(np.median([r["ttfa_s"] for r in ok])),
                        "ttfa_max_s": float(np.max([r["ttfa_s"] for r in ok])),
                        "rtf_median": float(np.median([r["rtf"] for r in ok])),
                        "rtf_max": float(np.max([r["rtf"] for r in ok]))}
    (a.out / f"{a.mode}.json").write_text(json.dumps(rec, indent=1))
    print(json.dumps({k: v for k, v in rec.items() if k != "files"} | {"n_files": len(rec["files"])}))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
