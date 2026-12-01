"""Reference for D181 step 1, the barge-in gate (research/pipelines/adopt-live-audio-chain.md): a fast acoustic first
signal (pipecat-ai/backchannel-detector's floor-take probability) that only ducks her voice, confirmed by the live
recogniser's words (Kyutai STT on the AEC output) before her reply is stopped. LiveKit-style resume if no word follows.

Not engine code: a tested reference (checks.md). It holds no model; the caller feeds it events with engine times.
- `floor(t, p)`: the detector's p(floor) = p(negative) + p(floor_take), one call per 20-ms frame, only while she speaks.
- `word(t, w)`: a word from the recogniser, at its emission time.
- `speaking(t, on)`: her playback state (from SpeechOut's start/end reports).
Returns actions: ("duck", t), ("stop", t), ("resume", t). Thresholds are this reference's defaults, set on one
synthetic dialogue; they are to be re-set on the Mac.
"""
from __future__ import annotations


class BargeInGate:
    def __init__(self, p_floor: float = 0.75, hold_s: float = 0.10, confirm_s: float = 2.0, grace_s: float = 0.5):
        self.p, self.hold, self.confirm, self.grace = p_floor, hold_s, confirm_s, grace_s
        self.on = False
        self.t_on = None
        self.above_since = None
        self.ducked_at = None

    def speaking(self, t: float, on: bool) -> list:
        self.on, self.t_on = on, (t if on else None)
        self.above_since = None
        out = []
        if not on and self.ducked_at is not None:
            self.ducked_at = None
        return out

    def floor(self, t: float, p: float) -> list:
        if not self.on or (self.t_on is not None and t - self.t_on < self.grace):
            return []
        out = []
        if p >= self.p:
            self.above_since = t if self.above_since is None else self.above_since
            if self.ducked_at is None and t - self.above_since >= self.hold:
                self.ducked_at = t
                out.append(("duck", t))
        else:
            self.above_since = None
        if self.ducked_at is not None and t - self.ducked_at > self.confirm:
            self.ducked_at = None
            out.append(("resume", t))
        return out

    def word(self, t: float, w: str) -> list:
        """A recognised word while she speaks is the barge-in itself (the recogniser runs on the AEC output)."""
        if not self.on or (self.t_on is not None and t - self.t_on < self.grace):
            return []
        self.on, self.ducked_at = False, None
        return [("stop", t)]
