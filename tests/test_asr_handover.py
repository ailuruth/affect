"""The encoder handover (engine/boundary/asr/incremental.py) with a fake encoder: every frame is handed out once, in
order, from the encoder whose range holds it; no encoder is fed past its end; warm-up codes are never used."""
from collections import deque

import pytest

from engine.boundary.asr.incremental import EncoderHandover, TextHandover


class FakeEncoder:
    """Returns ('enc id', frame value) for each frame, with a delay of `lag` frames, and fails past its capacity."""
    made = 0

    def __init__(self, capacity, lag=2):
        FakeEncoder.made += 1
        self.id, self.capacity, self.lag = FakeEncoder.made, capacity, lag
        self.fed, self.q = 0, deque()

    def encode(self, frame):
        self.fed += 1
        if self.fed > self.capacity:
            raise RuntimeError("buffer full")
        self.q.append((self.id, frame))

    def get_encoded(self):
        return self.q.popleft() if len(self.q) > self.lag else None


@pytest.mark.parametrize("lag", [0, 3])
def test_frames_in_order_once_each_from_the_right_encoder(lag):
    FakeEncoder.made = 0
    period, warm = 20, 5
    h = EncoderHandover(lambda: FakeEncoder(period + 2 * warm, lag), period, warm)
    out = []
    for k in range(200):
        out += h.feed(k)
    idx = [j for j, _ in out]
    assert idx == list(range(len(idx))) and len(idx) >= 200 - 2 * lag - 1
    for j, (enc_id, frame) in out:
        assert frame == j
        # encoder 1 covers frames [0, 20); encoder n >= 2 covers [20 (n-1), 20 n)
        assert enc_id == j // period + 1
    assert len(h.encs) <= 2


def test_warm_must_fit_in_period():
    with pytest.raises(ValueError):
        EncoderHandover(lambda: FakeEncoder(10), 10, 10)


class AsyncEncoder(FakeEncoder):
    """Returns nothing until `release()`: frames queued much faster than the encoder runs (file mode)."""
    def __init__(self, capacity):
        super().__init__(capacity, lag=0)
        self.held = True

    def get_encoded(self):
        return None if self.held else super().get_encoded()


def test_frames_queued_faster_than_the_encoder_never_overfill_it():
    encs = []

    def make():
        encs.append(AsyncEncoder(20 + 2 * 5))
        return encs[-1]
    h = EncoderHandover(make, 20, 5)
    out = []
    for k in range(100):
        out += h.feed(k)                       # would raise "buffer full" if an encoder were overfed
    for e in encs:
        e.held = False
    for _ in range(50):
        out += h.drain()
    assert [j for j, _ in out] == list(range(len(out))) and len(out) >= 95


class FakeStream:
    """Emits the word of each step's 'audio' (a list of words, one per step, "" for none), but goes silent after
    `dies_after` steps, as the real model's state does."""
    made = 0

    def __init__(self, dies_after=30):
        FakeStream.made += 1
        self.n, self.dies_after = 0, dies_after

    def step(self, codes):
        self.n += 1
        return None if self.n > self.dies_after or not codes else TextHandover.WORD_START + codes


def test_text_handover_keeps_every_word_once_across_dying_streams():
    FakeStream.made = 0
    words = [f"w{i}" if i % 3 else "" for i in range(200)]
    h = TextHandover(lambda: FakeStream(30), period=20, warm=5)
    out = [p for w in words for p in h.step(w)]
    assert out == [TextHandover.WORD_START + w for w in words if w]
    assert FakeStream.made >= 9


def test_text_handover_switches_only_at_a_word_start():
    class Pieces:
        def __init__(self):
            self.n = 0

        def step(self, codes):
            self.n += 1
            return codes
    seq = ["▁a", "b", "c", "▁d", "e"] * 20
    h = TextHandover(Pieces, period=10, warm=3)
    out = [p for c in seq for p in h.step(c)]
    assert out == seq
