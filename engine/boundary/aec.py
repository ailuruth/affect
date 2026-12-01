"""Server-side echo cancellation (D181 step 1; research/pipelines/adopt-live-audio-chain.md, B1): WebRTC AEC3 from
livekit 1.3.0 (Apache-2.0) between the page's /audio frames and everything that reads them, with her own speech as
the reference, placed on the engine clock. From the pipelines survey's tested reference
(research/pipelines/snippets/live_aec.py), unchanged in its logic.

Clock: everything is time.monotonic(), as in the engine.
- `add(rid, audio, fs)` when SpeechOut.say sends a reply; `start(rid, t_start)` when the page's start report gives
  t_start (sent_at + lag_ms, output latency included); `stop(rid, t)` on hush or end.
- `process(pcm16, t_arrival)` for each /audio frame (any multiple of 10 ms at 16 kHz; the page sends 20 ms). Its
  reference is her speech `lead_s` ahead of the frame's end, so each reference sample reaches AEC3 before its echo
  does (AEC3 collapses when the reference trails its echo, and tolerates 60-300 ms early).
- The reference advances on the sample clock, n samples per mic frame of n samples, so it stays one continuous signal
  whatever the arrival jitter; arrival times anchor it at the first frame and re-anchor it only on a sustained drift
  over `resync_s` (a median over recent frames).
- Returns float32 [-1, 1] at 16 kHz, delayed by AEC3's own 8 ms (not compensated).
"""
from __future__ import annotations

import numpy as np
from scipy.signal import resample_poly

RATE, HALF = 16000, 160                       # 10-ms AEC3 frames


class LiveAEC:
    def __init__(self, lead_s: float = 0.05, resync_s: float = 0.04):
        from livekit import rtc
        self.rtc = rtc
        self.apm = rtc.AudioProcessingModule(echo_cancellation=True)
        self.lead = lead_s
        self.replies = {}                     # rid -> {"x": float32 @16k, "t0": float | None, "t_stop": float}
        self.resync = resync_s
        self.t_next = None                    # engine time of the next mic sample, on the sample clock
        self.offsets = []                     # recent (t_arrival - sample-clock end), for drift
        self.held = None                      # engine time her playback paused at, while paused

    def add(self, rid: int, audio, fs: int) -> None:
        x = np.asarray(audio, np.float32).reshape(-1)
        if fs != RATE:
            g = np.gcd(RATE, int(fs))
            x = resample_poly(x, RATE // g, int(fs) // g).astype(np.float32)
        self.replies[rid] = {"x": x, "t0": None, "t_stop": np.inf}

    def start(self, rid: int, t_start: float) -> None:
        if rid in self.replies:
            self.replies[rid]["t0"] = t_start

    def stop(self, rid: int, t: float) -> None:
        if rid in self.replies:
            self.replies[rid]["t_stop"] = t

    def hold(self, t: float) -> None:
        """Her playback paused at t (the barge-in gate, D181): the reference is silent from t on."""
        if self.held is None:
            self.held = t

    def release(self, t: float) -> None:
        """Her playback resumed at t: every reply not yet over at the pause plays that much later."""
        h = self.held
        if h is None:
            return
        self.held = None
        for r in self.replies.values():
            if r["t0"] is not None and r["t0"] + len(r["x"]) / RATE > h:
                r["t0"] += t - h

    def her(self, t_end: float, n: int) -> np.ndarray:
        """Her speech as it plays over the n samples ending at t_end (no lead): the turn-taking model's own channel."""
        lead, self.lead = self.lead, 0.0
        try:
            return self._reference(t_end, n)
        finally:
            self.lead = lead

    def _reference(self, t_end: float, n: int) -> np.ndarray:
        """Her speech over the n samples ending at t_end + lead, summed over playing replies."""
        out = np.zeros(n, np.float32)
        t_first = t_end + self.lead - n / RATE
        h = self.held
        if h is not None and t_first >= h:
            return out
        for rid, r in list(self.replies.items()):
            if r["t0"] is None:
                continue
            k0 = int(round((t_first - r["t0"]) * RATE))
            ks = np.arange(k0, k0 + n)
            ok = (ks >= 0) & (ks < len(r["x"])) & (r["t0"] + ks / RATE < r["t_stop"])
            out[ok] += r["x"][ks[ok]]
            if t_first - r["t0"] > len(r["x"]) / RATE + 1.0 or t_first > r["t_stop"] + 1.0:
                del self.replies[rid]            # finished well over a second ago
        return out

    def process(self, pcm16: bytes, t_arrival: float) -> np.ndarray:
        mic = np.frombuffer(pcm16, dtype="<i2")
        n = len(mic) - len(mic) % HALF
        if self.t_next is None:
            self.t_next = t_arrival - n / RATE
        t_end = self.t_next + n / RATE                       # sample clock
        self.offsets = (self.offsets + [t_arrival - t_end])[-50:]
        drift = float(np.median(self.offsets))
        if abs(drift) > self.resync:                         # re-anchor on a sustained offset only
            t_end += drift
            self.offsets = []
        self.t_next = t_end
        ref = self._reference(t_end, n)
        ref16 = (np.clip(ref, -1, 1) * 32767).astype(np.int16)
        out = np.empty(n, np.int16)
        for i in range(0, n, HALF):
            t = self.rtc
            self.apm.process_reverse_stream(t.AudioFrame(ref16[i:i + HALF].tobytes(), RATE, 1, HALF))
            f = t.AudioFrame(np.ascontiguousarray(mic[i:i + HALF]).tobytes(), RATE, 1, HALF)
            self.apm.set_stream_delay_ms(0)
            self.apm.process_stream(f)
            out[i:i + HALF] = np.frombuffer(bytes(f.data), dtype=np.int16)
        return out.astype(np.float32) / 32768.0
