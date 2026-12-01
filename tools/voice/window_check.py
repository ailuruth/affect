"""engine/voice/live.py StreamingVoice against a simulated page, before it goes into a real window.

The simulated page behaves as web/speech.js does: a reply's audio starts at max(the page's clock, now + 50 ms); it
reports "start" (lag_ms from the reply's first chunk) and "end" (played_s); {"stop": id} ends a reply where it is.
Three replies are spoken; the third is hushed after its first sentence starts. Checked and printed:
- no two sentences overlap on the page; the gaps between sentences;
- the mouth moves (any of the 52 shapes above 0.05) in most frames inside each sentence's playback, and rests
  outside it;
- one OwnHeard per sentence played;
- after the hush, every reply has ended and the mouth is at rest.

    .venv/bin/python tools/voice/window_check.py
"""
from __future__ import annotations

import asyncio
import json
import sys
import time
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

REPLIES = ["Hello. It's good to see you again.",
           "Wait, really? [Laughter] I didn't see that coming at all.",
           "How was your walk by the river this morning? Did you see the herons?"]


class Page:
    def __init__(self):
        self.voice = None
        self.clock = 0.0
        self.replies = {}            # rid -> {"arrival", "samples", "start", "end", "handle"}

    def send(self, m):
        from engine.output.speech_out import FS, parse_chunk
        now = time.monotonic()
        loop = asyncio.get_running_loop()
        if isinstance(m, str):
            rid = json.loads(m)["stop"]
            r = self.replies.get(rid)
            if r and r.get("start") is not None and r.get("ended") is None:
                for h in r.get("handles", []):
                    h.cancel()
                played = max(0.0, min(now - r["start"], r["samples"] / FS)) if now >= r["start"] else 0.0
                r["until"] = now
                self._end(rid, played)
            return
        rid, k, last, pcm = parse_chunk(m)
        r = self.replies.setdefault(rid, {"arrival": now, "samples": 0, "start": None, "handles": []})
        r["samples"] += len(pcm)
        if last:
            start = max(self.clock, now + 0.05)
            dur = r["samples"] / FS
            r["start"], r["until"], self.clock = start, start + dur, start + dur
            r["handles"] = [loop.call_later(start - now, self._start, rid),
                            loop.call_later(start + dur - now, self._end, rid, dur)]

    def _start(self, rid):
        r = self.replies[rid]
        self.voice.out.report({"id": rid, "event": "start", "lag_ms": 1000 * (r["start"] - r["arrival"])})

    def _end(self, rid, played):
        r = self.replies[rid]
        if r.get("ended") is None:
            r["ended"] = time.monotonic()
            if r["start"] is not None and time.monotonic() < r["start"]:
                self.voice.out.report({"id": rid, "event": "start", "lag_ms": 0.0})
            self.voice.out.report({"id": rid, "event": "end", "played_s": played})


class Hub:
    def __init__(self):
        self.frames = []

    def push(self, frame):
        self.frames.append((time.monotonic(), max(frame["bs"]) > 0.05))


async def main() -> int:
    from engine.voice.live import StreamingVoice
    page, hub = Page(), Hub()
    speech = type("SpeechHub", (), {"send": page.send, "on_report": None})()
    voice = StreamingVoice(hub, speech)
    page.voice = voice
    for text in REPLIES[:2]:
        await voice.say(text)
    task = asyncio.create_task(voice.say(REPLIES[2]))
    while not any(r.get("start") and time.monotonic() > r["start"] + 0.5 for r in page.replies.values()
                  if r.get("ended") is None):
        await asyncio.sleep(0.05)
    voice.hush()
    await task
    hushed_at = time.monotonic()
    await asyncio.sleep(0.5)
    spans = sorted((r["start"], r["until"]) for r in page.replies.values() if r.get("ended"))
    overlaps = sum(1 for (a0, a1), (b0, b1) in zip(spans, spans[1:]) if b0 < a1 - 1e-3)
    gaps = [round(b0 - a1, 2) for (a0, a1), (b0, b1) in zip(spans, spans[1:])]
    inside = [m for t, m in hub.frames if any(s <= t <= e for s, e in spans)]
    outside = [m for t, m in hub.frames if not any(s - 0.1 <= t <= e + 0.1 for s, e in spans)]
    after = [m for t, m in hub.frames if t > hushed_at + 0.1]
    out = {"voice": voice.engine, "sentences_sent": len(page.replies), "sentences_ended": len(spans),
           "overlaps": overlaps, "gaps_s": gaps,
           "mouth_moving_inside": round(float(np.mean(inside)), 2) if inside else None,
           "mouth_moving_outside": round(float(np.mean(outside)), 2) if outside else None,
           "own_heard": len(voice.out.heard), "pending_after_hush": len(voice.out.pending),
           "mouth_moving_after_hush": any(after)}
    print(json.dumps(out))
    if voice.engine == "ming":
        voice.tts.close()
    return 0


if __name__ == "__main__":
    raise SystemExit(asyncio.run(main()))
