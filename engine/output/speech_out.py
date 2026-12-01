"""The agent's speech to the page (spec §1.7 "Audio out: 24-kHz PCM over the websocket to the page") and the
playback report that makes OwnHeard (§1.3.1): the state hears only the words actually played.

Engine -> page on `/speech`, binary: a 12-byte header (uint32 little-endian reply id, chunk number, flags; flag 1 =
last chunk) then int16 PCM at 24 kHz, in 100-ms chunks. Text {"stop": id} cuts a reply short; {"pause": true} and
{"resume": true} hold and release her playback where it is (the barge-in gate, D181).
Page -> engine, text: {"id", "event": "start", "lag_ms"} when the reply's first sample reaches the speaker
(lag_ms = from the first chunk's arrival, scheduling and the output latency included), {"id", "event": "resumed",
"at_s", "paused_ms"} when a pause inside it ended (at_s into the reply), and {"id", "event": "end", "played_s"} when it
has finished or was stopped (played_s excludes pauses).

Clocks: the page's clock is never mapped onto the engine's. The engine stamps the moment it sends the first chunk;
start = that stamp + lag_ms (loopback transit is well under 1 ms). Word end times are Speech.speak's, shifted to
that start, each later by the pauses before it; `heard_at_playback` truncates them at played_s when the reply was cut
short.
"""
from __future__ import annotations

import struct
import time

import numpy as np

from engine.state.types import heard_at_playback

FS = 24000
CHUNK = FS // 10
LAST = 1


def chunks(reply_id: int, audio) -> list:
    """The binary messages for one reply's audio (float in [-1, 1])."""
    pcm = (np.clip(np.asarray(audio, dtype=np.float32), -1.0, 1.0) * 32767.0).astype("<i2")
    parts = [pcm[i:i + CHUNK] for i in range(0, len(pcm), CHUNK)] or [pcm[:0]]
    return [struct.pack("<III", reply_id, k, LAST if k == len(parts) - 1 else 0) + p.tobytes()
            for k, p in enumerate(parts)]


def parse_chunk(msg: bytes) -> tuple:
    """(reply id, chunk number, last, int16 samples): the page's reading of one message, for tests."""
    rid, k, flags = struct.unpack("<III", msg[:12])
    return rid, k, bool(flags & LAST), np.frombuffer(msg[12:], dtype="<i2")


class SpeechOut:
    """Sends replies to the connected pages and turns their playback reports into OwnHeard (`on_heard`)."""

    def __init__(self, send, on_heard=None, clock=time.monotonic):
        """send(message: bytes | str) delivers to the page(s); on_heard(OwnHeard) receives each played reply."""
        self.send, self.on_heard, self.clock = send, on_heard, clock
        self.pending = {}               # id -> {"words", "template", "sent_at", "t_start", "duration_s"}
        self.next_id = 1
        self.heard = []
        self.holds = []                 # [t_pause, t_resume or None] on the engine clock, from pause()/resume()

    def say(self, reply: dict) -> int:
        """reply: Speech.speak's dict. Returns its id."""
        rid = self.next_id
        self.next_id += 1
        self.pending[rid] = {"words": reply["words"], "template": (reply.get("templates") or ["statement"])[-1],
                             "sent_at": self.clock(), "t_start": None,
                             "duration_s": len(reply["audio"]) / reply["fs"], "pauses": []}
        for m in chunks(rid, reply["audio"]):
            self.send(m)
        return rid

    def stop(self, rid: int) -> None:
        import json
        self.send(json.dumps({"stop": rid}))

    def pause(self) -> None:
        import json
        if not self.holds or self.holds[-1][1] is not None:
            self.holds.append([self.clock(), None])
        self.send(json.dumps({"pause": True}))

    def resume(self) -> None:
        import json
        if self.holds and self.holds[-1][1] is None:
            self.holds[-1][1] = self.clock()
        self.send(json.dumps({"resume": True}))

    def position(self, rid: int, now: float | None = None):
        """Seconds into reply rid's audio at `now` (pauses taken out), or None before its start is known: what the
        mouth follows. Loopback carries the pause and resume in well under a millisecond, so the engine's own times of
        pause() and resume() stand for the page's."""
        p = self.pending.get(rid)
        if p is None or p["t_start"] is None:
            return None
        now = self.clock() if now is None else now
        t0 = p["t_start"]
        held = sum(max(0.0, min(now, b if b is not None else now) - max(t0, a)) for a, b in self.holds)
        return now - t0 - held

    def report(self, msg: dict):
        """A playback report from the page; returns the OwnHeard it completes, if any."""
        p = self.pending.get(int(msg.get("id", -1)))
        if p is None:
            return None
        if msg.get("event") == "start":
            p["t_start"] = p["sent_at"] + max(0.0, float(msg.get("lag_ms", 0.0))) / 1000.0
            return None
        if msg.get("event") == "resumed":
            p["pauses"].append((float(msg.get("at_s", 0.0)), max(0.0, float(msg.get("paused_ms", 0.0))) / 1000.0))
            return None
        if msg.get("event") != "end" or p["t_start"] is None:
            return None
        del self.pending[int(msg["id"])]
        played = float(msg.get("played_s", p["duration_s"]))
        t0 = p["t_start"]
        words = [w for w, _ in p["words"]]
        def held(te):                                                       # pauses before this moment of the reply
            return sum(d for at, d in p["pauses"] if at <= te)
        ends = [t0 + te + held(te) for _, te in p["words"]]
        cut = t0 + played + held(played) if played < p["duration_s"] - 1e-3 else None
        oh = heard_at_playback(words, ends, p["template"], t0, cut)
        self.heard.append(oh)
        if self.on_heard is not None:
            self.on_heard(oh)
        return oh
