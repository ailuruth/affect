"""The barge-in gate (D181 step 1, B4; research/pipelines/adopt-live-audio-chain.md): when the person takes the floor
while she speaks, her reply is cut (SpeechOut.stop). A pure state machine over three time-stamped inputs on the
engine clock: her replies' playback spans, the backchannel detector's frames (engine/boundary/backchannel.py) and
Kyutai's words, both from the mic after echo cancellation (engine/boundary/aec.py).

Every number is a published setting or a copied rule, none tuned here:
- the detector's own threshold, 0.7 (its model card), for p(floor) and for p(backchannel);
- Unmute: interruptions are ignored for the first 3 s of the session, while echo cancellation converges;
- LiveKit's false-interruption resume: on the first signal her playback pauses (engine/output/speech_out.py,
  web/speech.js), not stops; if no word follows within 2 s, it resumes where it paused;
- the operator's design (D181): the stop is confirmed by a Kyutai word. A word heard while the detector reads a
  backchannel (p(backchannel) >= 0.7 in the last 0.5 s) does not stop her: "mm-hmm" is not a floor-take.

Actions, returned by each call: ("pause", rid, t), ("resume", rid, t), ("stop", rid, t), on the engine clock.
"""
from __future__ import annotations

THRESHOLD = 0.7
WARMUP_S = 3.0
CONFIRM_S = 2.0
BC_LOOKBACK_S = 0.5


class BargeInGate:
    def __init__(self, t_session: float, threshold: float = THRESHOLD, warmup_s: float = WARMUP_S,
                 confirm_s: float = CONFIRM_S):
        self.t_ready = t_session + warmup_s
        self.threshold, self.confirm_s = threshold, confirm_s
        self.playing = {}            # rid -> (t_start, t_end or None)
        self.paused = {}             # rid -> time of the pause
        self.stopped = set()
        self.bc = []                 # recent (t, p_backchannel)
        self.log = []                # every action, for the measurement

    # ------------------------------------------------------------------------------------------------ her replies
    def started(self, rid: int, t_start: float, duration_s: float) -> None:
        self.playing[rid] = (t_start, t_start + duration_s)

    def ended(self, rid: int, t: float) -> None:
        if rid in self.playing:
            self.playing[rid] = (self.playing[rid][0], t)
        self.paused.pop(rid, None)

    def _speaking(self, t: float):
        for rid, (a, b) in self.playing.items():
            if a <= t < b and rid not in self.stopped:
                return rid
        return None

    def _act(self, kind: str, rid: int, t: float) -> list:
        a = (kind, rid, t)
        self.log.append(a)
        return [a]

    # ------------------------------------------------------------------------------------------------ the inputs
    def on_detector(self, t: float, p_floor: float, p_backchannel: float) -> list:
        """One 20-ms frame of the backchannel detector."""
        self.bc = [(tt, p) for tt, p in self.bc if tt > t - BC_LOOKBACK_S] + [(t, p_backchannel)]
        out = self.tick(t)
        rid = self._speaking(t)
        if rid is not None and t >= self.t_ready and p_floor >= self.threshold and rid not in self.paused:
            self.paused[rid] = t
            out += self._act("pause", rid, t)
        return out

    def on_word(self, word: str, t_audio: float) -> list:
        """A Kyutai word, at the audio time its last piece belongs to."""
        out = self.tick(t_audio)
        rid = self._speaking(t_audio)
        if rid is None or t_audio < self.t_ready:
            return out
        if any(p >= self.threshold for _, p in self.bc if t_audio - BC_LOOKBACK_S <= _ <= t_audio):
            return out                                       # a backchannel, not a floor-take
        self.stopped.add(rid)
        self.paused.pop(rid, None)
        return out + self._act("stop", rid, t_audio)

    def tick(self, t: float) -> list:
        """Resumes a pause that no word confirmed within confirm_s."""
        out = []
        for rid, td in list(self.paused.items()):
            if t - td >= self.confirm_s:
                del self.paused[rid]
                out += self._act("resume", rid, t)
        return out
