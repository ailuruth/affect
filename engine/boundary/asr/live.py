"""His words as they are spoken (spec §1.2.6): the page's 16-kHz audio, resampled to 24 kHz, through a continuous
Kyutai session (engine/boundary/asr/kyutai.py) on its own thread. Each word is reported once, with the audio time
its last piece belongs to and the time it was delivered, so the delivery latency of the M2 done-check is measured
on every word.

Resampling is done in 80-ms blocks (1280 → 1920 samples, polyphase) with 4 ms of the previous block as context, so
blocks join without edge clicks.
"""
from __future__ import annotations

import queue
import threading
import time

import numpy as np
from scipy.signal import resample_poly

IN_RATE, OUT_RATE = 16000, 24000
BLOCK_IN = 1280                     # 80 ms at 16 kHz -> one 1920-sample Kyutai frame
CTX_IN = 64                         # 4 ms of context


class LiveWords:
    def __init__(self, feed, on_word=None, clock=time.monotonic):
        """feed: a Kyutai session's feed(frame of 1920 samples) -> pieces. on_word(word, t_audio, t_delivered)."""
        self.feed, self.on_word, self.clock = feed, on_word, clock
        self.q = queue.Queue()
        self.buf = np.zeros(0, dtype=np.float32)
        self.ctx = np.zeros(CTX_IN, dtype=np.float32)
        self.frames = 0
        self.t_first = None
        self.word, self.word_frame = "", None
        self.words = []                         # (word, t_audio_end, t_delivered)
        self.thread = threading.Thread(target=self._loop, daemon=True)
        self.thread.start()

    def push(self, pcm16k, t_end: float) -> None:
        """Audio as it arrives (any length), stamped with the time of its last sample on the engine clock."""
        self.q.put((np.asarray(pcm16k, dtype=np.float32), float(t_end)))

    def close(self) -> None:
        self.q.put((None, 0.0))
        self.thread.join(timeout=30)

    def _emit(self, word: str, frame: int) -> None:
        t_audio = self.t_first + (frame + 1) * BLOCK_IN / IN_RATE
        rec = (word, t_audio, self.clock())
        self.words.append(rec)
        if self.on_word is not None:
            self.on_word(*rec)

    def _loop(self) -> None:
        while True:
            x, t_end = self.q.get()
            if x is None:
                if hasattr(self.feed, "drain"):          # the encoder runs in its own thread and may lag
                    self._take(self.feed.drain(), self.frames - 1)
                if self.word:
                    self._emit(self.word, self.word_frame)
                return
            if self.t_first is None:
                self.t_first = t_end - len(x) / IN_RATE
            self.buf = np.concatenate([self.buf, x])
            while len(self.buf) >= BLOCK_IN:
                block, self.buf = self.buf[:BLOCK_IN], self.buf[BLOCK_IN:]
                y = resample_poly(np.concatenate([self.ctx, block]), 3, 2)[CTX_IN * 3 // 2:]
                self.ctx = block[-CTX_IN:]
                self._take(self.feed(y[:1920]), self.frames)
                self.frames += 1

    def _take(self, pieces, frame: int) -> None:
        for piece in pieces:
            if piece.startswith("▁") and self.word:
                self._emit(self.word, self.word_frame)
                self.word = ""
            self.word += piece.lstrip("▁") if not self.word else piece
            self.word_frame = frame
