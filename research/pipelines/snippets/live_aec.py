"""Reference for D181 step 1 (research/pipelines/adopt-live-audio-chain.md): server-side WebRTC AEC3 between the
page's /audio frames and everything that reads them, with her own speech as the reference, placed on the engine clock.

Not engine code: a tested reference for engine/boundary/session.py (`on_audio`) and engine/output/speech_out.py
(`SpeechOut`). It lives under research/pipelines/ only.

Clock: everything is time.monotonic(), as in the engine.
- `add(rid, audio, fs)` when SpeechOut.say sends a reply; `start(rid, t_start)` when the page's start report gives
  t_start (SpeechOut.report: sent_at + lag_ms, output latency included); `stop(rid, t)` on hush or end.
- `process(pcm16, t_arrival)` for each /audio frame (any multiple of 10 ms at 16 kHz; the page sends 20 ms). The
  frame is taken to end at t_arrival. Its reference is her speech `lead_s` AHEAD of those moments (what is about to
  play), so each reference sample reaches AEC3 before its echo does: AEC3 collapses when the reference trails its echo
  (adopt-renderer-aec.md), and tolerated a 60-300 ms early reference without a hint. Arrival is later than capture,
  which adds to the lead.
- The reference advances on the SAMPLE clock, exactly n samples per mic frame of n samples, so it stays one
  continuous signal whatever the arrival jitter (cutting it at each frame's own arrival time breaks AEC3's linear
  model: checks.md). Arrival times only anchor it at the first frame and re-anchor it if it drifts more than
  `resync_s` from them (a median over recent frames, so single late frames do not move it).
- `pause(rid, t)` / `resume(rid, t)` when the page pauses and resumes her playback (D181's barge-in gate). The
  reference must pause with her: a reference that runs on over silence made AEC3 suppress the user's first 0.5 s of
  speech by 30.8 dB in the container check, against 9.2 dB with the reference paused (checks.md).
- Returns float32 [-1, 1] at 16 kHz, delayed by AEC3's own 8 ms (not compensated here).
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

    def add(self, rid: int, audio, fs: int) -> None:
        x = np.asarray(audio, np.float32).reshape(-1)
        if fs != RATE:
            g = np.gcd(RATE, int(fs))
            x = resample_poly(x, RATE // g, int(fs) // g).astype(np.float32)
        self.replies[rid] = {"x": x, "t0": None, "t_stop": np.inf, "pauses": []}   # pauses: [t_pause, t_resume|inf]

    def start(self, rid: int, t_start: float) -> None:
        if rid in self.replies:
            self.replies[rid]["t0"] = t_start

    def pause(self, rid: int, t: float) -> None:
        if rid in self.replies:
            self.replies[rid]["pauses"].append([t, np.inf])

    def resume(self, rid: int, t: float) -> None:
        if rid in self.replies and self.replies[rid]["pauses"] and self.replies[rid]["pauses"][-1][1] == np.inf:
            self.replies[rid]["pauses"][-1][1] = t

    @staticmethod
    def _played_s(r: dict, tau: np.ndarray) -> np.ndarray:
        """Seconds of her audio played by engine time tau; NaN while paused."""
        el = tau - r["t0"]
        for tp, tr in r["pauses"]:
            inside = (tau >= tp) & (tau < tr)
            el = np.where(tau >= tr, el - (tr - tp), el)
            el = np.where(inside, np.nan, el)
        return el

    def stop(self, rid: int, t: float) -> None:
        if rid in self.replies:
            self.replies[rid]["t_stop"] = t

    def _reference(self, t_end: float, n: int) -> np.ndarray:
        """Her speech over the n samples ending at t_end + lead, summed over playing replies."""
        out = np.zeros(n, np.float32)
        t_first = t_end + self.lead - n / RATE
        for rid, r in list(self.replies.items()):
            if r["t0"] is None:
                continue
            tau = t_first + np.arange(n) / RATE
            el = self._played_s(r, tau)
            ks = np.where(np.isnan(el), -1, np.round(np.nan_to_num(el, nan=-1.0) * RATE)).astype(int)
            ok = (ks >= 0) & (ks < len(r["x"])) & (tau < r["t_stop"])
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
