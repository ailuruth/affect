"""Q51 (operator, 2026-12-01: yes, low priority): Kyutai STT's per-word lag on Seamless train audio, numbers only.
For one person's channel of a naturalistic train conversation, the live recogniser (engine/boundary/asr/kyutai.py,
the same Kyutai class and model the live stack runs) is fed the audio as a stream; a word arrives when the 80-ms frame
holding its last piece completes. Its lag = arrival - the word's end time in Seamless's own transcript alignment.
Words are matched by a monotonic alignment (difflib) of the two normalised word sequences; only matched words count.
Kept per file: research/data/kyutai_lag/<file_id>.npz (lag_s, n_ref, n_hyp, n_matched), never committed. No
transcript, text or audio is kept; the audio is streamed and deleted (engine/dyads/loader.audio_once).

Runs only in gaps: before each file it checks that no voice-session measurement runs (tools/voice/bench.py,
engine/voice/run.py, the voice memwatch) and stops cleanly if one does; --minutes bounds one call. Resumable.
The voice session's own check treats this process (its name holds "kyutai_seamless") as heavy and waits for it.
    uv run python -m tools.kyutai_seamless_lag --minutes 8
    uv run python -m tools.kyutai_seamless_lag --report
"""
from __future__ import annotations

import argparse
import difflib
import json
import os
import subprocess
import sys
import time
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "research" / "data" / "kyutai_lag"
VOICE = ("tools/voice/bench.py", "engine/voice/run.py", "voice/memwatch")


def voice_busy() -> bool:
    out = subprocess.run(["ps", "-Ao", "pid=,command="], capture_output=True, text=True).stdout
    for line in out.splitlines():
        pid, cmd = line.strip().split(None, 1) if " " in line.strip() else (line.strip(), "")
        if int(pid) == os.getpid() or "snapshot-zsh" in cmd or "grep" in cmd:
            continue
        if any(v in cmd for v in VOICE):
            return True
    return False


def order() -> list:
    from engine.dyads import fit_lambda as FL
    paths, _ = FL.train_paths()
    paths = sorted(p for p in paths if p.parent.parent.name == "naturalistic")
    rng = np.random.default_rng(0)
    return [paths[i] for i in rng.permutation(len(paths))]


def words_ref(path: Path) -> list:
    from engine.boundary.asr.normaliser import normalise
    from tools.mechanism_wt0 import segments
    out = []
    for s in segments(path):
        for w in s.get("words", []):
            if w.get("end") is None:
                continue
            for t in normalise(str(w.get("word", ""))).split():
                out.append((t, float(w["end"])))
    return out


def lags(ref: list, hyp: list) -> np.ndarray:
    """ref [(token, end_s)], hyp [(token, arrival_s)] -> lags of the monotonically matched tokens."""
    sm = difflib.SequenceMatcher(a=[t for t, _ in ref], b=[t for t, _ in hyp], autojunk=False)
    out = []
    for a, b, n in sm.get_matching_blocks():
        out += [hyp[b + k][1] - ref[a + k][1] for k in range(n)]
    return np.asarray(out, np.float32)


def one(path: Path, rec) -> dict:
    from scipy.io import wavfile
    from scipy.signal import resample_poly
    from engine.boundary.asr.kyutai import FRAME_S, RATE, join_words
    from engine.boundary.asr.normaliser import normalise
    from engine.dyads import loader as Ld
    with Ld.audio_once(path.parent.parent.name, path.parent.name, path.stem) as fa:
        sr, raw = wavfile.read(str(fa))
    x = raw.astype(np.float32)
    if np.issubdtype(raw.dtype, np.integer):                    # PCM: scale by the integer type's range
        x /= float(np.iinfo(raw.dtype).max) + 1.0
    x = x.mean(1) if x.ndim == 2 else x
    if sr != RATE:
        g = np.gcd(int(sr), RATE)
        x = resample_poly(x, RATE // g, int(sr) // g).astype(np.float32)
    pieces = rec(x)
    hyp = []
    for word, idx in join_words([(i, p) for i, _, p in pieces]):
        for t in normalise(word).split():
            hyp.append((t, (idx + 1) * FRAME_S))
    ref = words_ref(path)
    lg = lags(ref, hyp)
    return {"lag_s": lg, "n_ref": len(ref), "n_hyp": len(hyp), "n_matched": len(lg), "seconds": len(x) / RATE}


def report() -> dict:
    fs = sorted(OUT.glob("*.npz"))
    if not fs:
        return {"files": 0}
    L = np.concatenate([np.load(f)["lag_s"] for f in fs])
    z = [np.load(f) for f in fs]
    return {"files": len(fs), "matched_words": int(len(L)),
            "match_share": round(sum(int(a["n_matched"]) for a in z) / max(1, sum(int(a["n_ref"]) for a in z)), 3),
            "lag_s_p10_p50_p90_p99": [round(float(v), 3) for v in np.percentile(L, [10, 50, 90, 99])],
            "lag_s_mean": round(float(L.mean()), 3), "audio_hours": round(sum(float(a["seconds"]) for a in z) / 3600, 2)}


def main(argv=None) -> int:
    a = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    a.add_argument("--minutes", type=float, default=8.0, help="stop starting new files after this long")
    a.add_argument("--report", action="store_true")
    x = a.parse_args(argv)
    if x.report:
        print(json.dumps(report()))
        return 0
    if voice_busy():
        print(json.dumps({"stopped": "the voice session is measuring"}))
        return 0
    import socket
    socket.setdefaulttimeout(120)
    from tools.week0.asr_common import stream_recogniser
    OUT.mkdir(parents=True, exist_ok=True)
    rec = stream_recogniser()
    t0, done, fails = time.time(), 0, 0
    for p in order():
        dst = OUT / f"{p.stem}.npz"
        if dst.exists():
            continue
        if time.time() - t0 > x.minutes * 60:
            break
        if voice_busy():
            print(json.dumps({"stopped": "the voice session is measuring", "new": done}))
            return 0
        try:
            r = one(p, rec)
        except Exception as e:                                  # logged, retried on a later call
            print(json.dumps({"file": p.stem, "error": str(e)[:200]}), flush=True)
            fails += 1
            if fails >= 3:                                      # a systematic failure stops the run, never loops
                print(json.dumps({"stopped": "three failures in a row", "new": done}))
                return 1
            continue
        fails = 0
        np.savez(dst, **r)
        done += 1
        print(json.dumps({"file": p.stem, "matched": r["n_matched"], "of": r["n_ref"],
                          "p50_lag_s": round(float(np.median(r["lag_s"])), 3) if r["n_matched"] else None}), flush=True)
    print(json.dumps({"new": done, "min": round((time.time() - t0) / 60, 1)} | report()))
    return 0


if __name__ == "__main__":
    sys.exit(main())
