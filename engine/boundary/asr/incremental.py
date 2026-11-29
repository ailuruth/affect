"""The incremental recogniser's audio encoder over a whole session (spec §1.2.6).

Kyutai's streaming Mimi encoder (rustymimi.StreamTokenizer) keeps every step in a buffer that never wraps: with
`max_seq_len` L it fails after L/2 frames (measured on the operator's Mac: the default stopped a load session after
about 11 minutes, D112), and its memory grows until then. A session lasts hours, so the encoder is handed over:
every `period` frames a fresh encoder starts, is fed `warm` frames alongside the old one, and its codes are used
from the end of that overlap. A fresh encoder converges on the old one's codes within the overlap (measured: the
first codebook equal in 100 % of frames after 200 frames, all 32 codebooks in 88 % after 300), so the language
model sees one continuous stream.

`EncoderHandover` holds only the frame bookkeeping. The encoder is injected (`new_encoder()` returns an object with
`encode(frame)` and a non-blocking `get_encoded()`), so it is tested without the model.
"""
from __future__ import annotations

from engine.config.innate import ENTRIES

_P = ENTRIES["asr_encoder_handover"].value


class _Enc:
    def __init__(self, tok, start: int, use_from: int):
        self.tok, self.start, self.use_from = tok, start, use_from
        self.end = None              # first frame whose code it no longer supplies (set when the next one starts)
        self.returned = 0


class EncoderHandover:
    """Feed frames in order with `feed(frame)`; it returns the encoded frames now ready, in frame order, each as
    (frame_index, codes)."""

    def __init__(self, new_encoder, period: int | None = None, warm: int | None = None):
        self.new_encoder = new_encoder
        self.period = int(period or _P["period_frames"])
        self.warm = int(warm or _P["warm_frames"])
        if not 0 < self.warm < self.period:
            raise ValueError("warm must be positive and shorter than period")
        self.encs = [_Enc(new_encoder(), 0, 0)]
        self.fed = 0
        self.next = 0                # next frame index to hand out
        self.ready = {}

    @staticmethod
    def max_seq_len(period: int | None = None, warm: int | None = None) -> int:
        """The encoder buffer each encoder needs (two steps per frame, with a margin of one warm-up)."""
        p, w = int(period or _P["period_frames"]), int(warm or _P["warm_frames"])
        return 2 * (p + 2 * w)

    def feed(self, frame) -> list:
        k = self.fed
        last = self.encs[-1]
        if k - last.use_from == self.period - self.warm:
            last.end = k + self.warm
            self.encs.append(_Enc(self.new_encoder(), k, k + self.warm))
        for e in self.encs:
            # past its end, an encoder is still fed for at most one warm-up length while it owes codes (an encoder
            # may hand a code back only after later input); those extra codes are discarded. The bound matters
            # when frames are queued faster than the encoder runs: "until every code is back" fed the first version
            # past its buffer (D112)
            if e.end is None or (k < e.end + self.warm and e.start + e.returned < e.end):
                e.tok.encode(frame)
        self.fed += 1
        return self._drain()

    def drain(self) -> list:
        """The encoded frames that became ready since the last call (the encoders run in their own threads)."""
        return self._drain()

    def _drain(self) -> list:
        for e in self.encs:
            while True:
                d = e.tok.get_encoded()
                if d is None:
                    break
                j = e.start + e.returned
                e.returned += 1
                if j >= e.use_from and (e.end is None or j < e.end):
                    self.ready[j] = d
        out = []
        while self.next in self.ready:
            out.append((self.next, self.ready.pop(self.next)))
            self.next += 1
        self.encs = [e for e in self.encs if e.end is None or e.start + e.returned < e.end]
        return out


class TextHandover:
    """The language-model side of the same problem. The recogniser's model degrades once its attention cache has run
    for about 2,000 steps (measured on the operator's Mac: a 217-s reading stopped producing words after 160 s, and
    a fresh model started at 96 s transcribed the rest; a larger cache did not help), so its stream is handed over
    too. Every `period` steps a fresh stream starts, runs `warm` steps alongside the old one, and takes over at its
    first word start at or after the switch step, so no word is split between the two (a word the old stream began
    before that point is completed by it).

    `new_stream()` returns an object with `step(codes) -> piece or None`, where a piece starting a word begins with
    `WORD_START`. `step(codes)` returns the pieces to deliver for this step."""

    WORD_START = "▁"

    def __init__(self, new_stream, period: int | None = None, warm: int | None = None):
        p = ENTRIES["asr_text_handover"].value
        self.new_stream = new_stream
        self.period = int(period or p["period_steps"])
        self.warm = int(warm or p["warm_steps"])
        if not 0 < self.warm < self.period:
            raise ValueError("warm must be positive and shorter than period")
        self.cur, self.nxt = new_stream(), None
        self.k = 0                   # steps taken
        self.cur_start = 0
        self.switch_at = None

    def step(self, codes) -> list:
        k = self.k
        self.k += 1
        if self.nxt is None and k - self.cur_start == self.period - self.warm:
            self.nxt, self.switch_at = self.new_stream(), k + self.warm
        piece = self.cur.step(codes)
        if self.nxt is None:
            return [piece] if piece else []
        new_piece = self.nxt.step(codes)
        if k >= self.switch_at and new_piece and new_piece.startswith(self.WORD_START):
            self.cur, self.nxt, self.cur_start = self.nxt, None, k
            return [new_piece]
        return [piece] if piece else []
