"""The live voice path end to end (engine/voice/ming.py, research/voice/decisions.md V1): every reply in
research/voice/harness/texts.py LIVE_REPLIES streamed through MingSpeech, as the face window would.

Per reply:
- first audio: seconds from the request to the first sentence's audio being ready to send;
- underrun: whether each later sentence was ready before the previous one would have finished playing (playback
  assumed to start the moment the first sentence is ready);
- the worker's stall guard: tries per sentence, and whether tags were dropped;
- words and phoneme spans present for the mouth.
Writes ~/affect-models/voice/live/<n>.wav and live.json, and prints a summary. Run with the engine's environment:

    .venv/bin/python tools/voice/live_check.py
"""
from __future__ import annotations

import json
import statistics
import sys
import time
import wave
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[2]
OUT = Path.home() / "affect-models" / "voice" / "live"
sys.path.insert(0, str(ROOT))


def main() -> int:
    from engine.voice.ming import FS, MingSpeech
    texts = {}
    exec((ROOT / "research" / "voice" / "harness" / "texts.py").read_text(), texts)
    OUT.mkdir(parents=True, exist_ok=True)
    t = time.perf_counter()
    m = MingSpeech()
    load_s = time.perf_counter() - t
    rows = []
    for n, reply in enumerate(texts["LIVE_REPLIES"]):
        t0 = time.perf_counter()
        first, play_end, parts, sents = None, None, [], []
        for s in m.stream(reply):
            now = time.perf_counter() - t0
            dur = len(s["audio"]) / FS
            if first is None:
                first = play_end = now
            sents.append({"text": s["text"], "ready_s": round(now, 3), "dur_s": round(dur, 3),
                          "underrun_s": round(max(0.0, now - play_end), 3), "tries": s["tries"],
                          "untagged": s["untagged"], "words": len(s["words"]), "phones": len(s["phones"])})
            play_end = max(play_end, now) + dur
            parts.append(s["audio"])
        audio = np.concatenate(parts) if parts else np.zeros(0, np.float32)
        with wave.open(str(OUT / f"{n:02d}.wav"), "wb") as w:
            w.setnchannels(1)
            w.setsampwidth(2)
            w.setframerate(FS)
            w.writeframes((np.clip(audio, -1, 1) * 32767).astype("<i2").tobytes())
        rows.append({"reply": reply, "first_audio_s": first, "sentences": sents})
        print(f"{n:02d} first {first:.2f} s | " + " | ".join(
            f"{x['dur_s']:.1f}s t{x['tries']}{' UNTAGGED' if x['untagged'] else ''}"
            f"{' underrun %.2f' % x['underrun_s'] if x['underrun_s'] else ''}" for x in sents) + f" | {reply[:50]}",
            flush=True)
    m.close()
    firsts = [r["first_audio_s"] for r in rows if r["first_audio_s"] is not None]
    sents = [x for r in rows for x in r["sentences"]]
    summary = {"load_s": round(load_s, 1), "replies": len(rows), "sentences": len(sents),
               "first_audio_median_s": round(statistics.median(firsts), 3), "first_audio_max_s": round(max(firsts), 3),
               "underruns": sum(1 for x in sents if x["underrun_s"] > 0),
               "underrun_max_s": max((x["underrun_s"] for x in sents), default=0.0),
               "retried": sum(1 for x in sents if x["tries"] > 1), "untagged": sum(1 for x in sents if x["untagged"]),
               "without_mouth_timing": sum(1 for x in sents if not x["phones"]), "errors": m.errors}
    (OUT / "live.json").write_text(json.dumps({"summary": summary, "rows": rows}, indent=1))
    print(json.dumps(summary))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
