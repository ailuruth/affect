"""The M2 boundary session: his face and voice from the page, as features in the store (spec §1.2, §1.9; P7).

`Recorder` receives FaceFrames and 20-ms PCM frames (engine/boundary/server.py) and, once a second, writes:
- `u` [33] at 30 Hz: his face through P₀ and the reflection P (sample-and-hold on capture time); the burst channels
  BU_L, RHY, BRE, BU_S from `voice.frames` and the innate burst split (S42, with BI and LD from his face); the six
  phrase channels at 0, his own median, until the calibration that maps them to his scale exists;
- `breath` [2] at 10 Hz (`breath.estimate`);
- `voice_phrase` [8] at 2 Hz: the last finished phrase's raw [F0, FR, EN, RT, PAU, LAT] (unknown values 0), a
  bitmask of which of the six are known, and the overlap flag (the agent is not speaking yet: 0);
- his transcript: each utterance (speech joined across gaps under the 1-s turn gap) is recognised once it has ended
  (`recogniser`, Whisper-small by default, on a worker thread so the flush never waits), normalised
  (engine/boundary/asr/normaliser.py) and stored as his TranscriptText with its word end times.
Audio is kept only in a 30-s ring in memory, to compute these numbers, and is never written. Face frames carry no
pixels. Rows are written once a second (the writer rewrites its manifest on every append).

Run (opens a live session in the store; Ctrl-C closes it):
    uv run python -m engine.boundary.session [--store ~/affect-store] [--seconds 600]
"""
from __future__ import annotations

import argparse
import asyncio
import os
import queue
import threading
import time
from pathlib import Path

import numpy as np

from engine.boundary import breath as B
from engine.boundary import face_map as FM
from engine.boundary import voice as V
from engine.config.channels import TABLE

RATE = 16000
RING_S = 30.0
U_HZ = 30.0
BREATH_HZ = 10.0
PHRASE_HZ = 2.0
STORE_ROOT = Path(os.environ.get("AFFECT_STORE", Path.home() / "affect-store"))
_I = {c: TABLE.index(c) for c in ("BU_L", "RHY", "BRE", "BU_S", "BI", "LD")}
FACE_IDX = np.array([FM.INDEX[c] for c in FM.FACE_CHANNELS])


class Recorder:
    def __init__(self, writer, t0: float | None = None, recogniser=None, live_feed=None):
        self.w = writer
        # his words as spoken (Kyutai, engine/boundary/asr/live.py): measured here, consumed by the slow loop (M4)
        self.live = None
        if live_feed is not None:
            from engine.boundary.asr.live import LiveWords
            self.live = LiveWords(live_feed, clock=lambda: time.monotonic() - self.t0)
        self.wlock = threading.Lock()          # the writer is shared by the flush and the recogniser thread
        self.recogniser = recogniser
        self.utt_done_until = 0.0              # utterances ending at or before this time are queued already
        self.asr_q = queue.Queue()
        self.lines = 0
        if recogniser is not None:
            threading.Thread(target=self._asr_loop, daemon=True).start()
        self.t0 = time.monotonic() if t0 is None else t0
        self.lock = threading.Lock()
        self.face = []                      # (t, u_face[33] or None)
        self.ring = np.zeros(0, dtype=np.float32)
        self.audio_t_end = None             # engine time of the ring's last sample
        self.next_u = 0.0                   # next 30-Hz row time (s since t0)
        self.next_b = 0.0
        self.next_p = 0.0
        self.last_face = np.zeros(len(TABLE.codes))
        self.last_phrase = np.zeros(8)
        self.rows = {"u": 0, "breath": 0, "voice_phrase": 0}

    # ------------------------------------------------------------------------------------------------ inputs
    def on_frame(self, f: dict, t: float | None = None) -> None:
        if f.get("tag", "his") != "his":
            return
        t = (time.monotonic() if t is None else t) - self.t0
        u = None
        if f.get("present") and f.get("bs") and f.get("M"):
            u = FM.reflect(FM.p0(f["bs"], f["M"]))
        with self.lock:
            self.face.append((t, u))

    def on_audio(self, pcm: bytes, t: float | None = None) -> None:
        x = np.frombuffer(pcm, dtype="<i2").astype(np.float32) / 32768.0
        t = (time.monotonic() if t is None else t) - self.t0
        with self.lock:
            self.ring = np.concatenate([self.ring, x])[-int(RING_S * RATE):]
            self.audio_t_end = t
        if self.live is not None:
            self.live.push(x, t)

    # ------------------------------------------------------------------------------------------------ output
    def _face_rows(self, times) -> np.ndarray:
        out = np.zeros((len(times), len(TABLE.codes)))
        with self.lock:
            frames, self.face = self.face, [x for x in self.face if x[0] > times[-1]]
        j = 0
        for i, t in enumerate(times):
            while j < len(frames) and frames[j][0] <= t:
                if frames[j][1] is not None:
                    self.last_face = np.nan_to_num(frames[j][1])
                else:
                    self.last_face = np.zeros(len(TABLE.codes))
                j += 1
            out[i, FACE_IDX] = self.last_face[FACE_IDX]
        return out

    def flush(self, now: float | None = None) -> None:
        """Write every row whose time has passed (called once a second)."""
        now = (time.monotonic() - self.t0) if now is None else now
        n_u = int((now - self.next_u) * U_HZ)
        if n_u <= 0:
            return
        times = self.next_u + np.arange(n_u) / U_HZ
        u = self._face_rows(times)
        with self.lock:
            ring, t_end = self.ring.copy(), self.audio_t_end
        if t_end is not None and len(ring) >= RATE:
            fr = V.frames(ring, RATE)
            t_ring = t_end - len(ring) / RATE + fr["t"]
            idx = np.clip(np.searchsorted(t_ring, times), 0, len(t_ring) - 1)
            ok = np.abs(t_ring[idx] - times) <= 0.02
            bu_l, bu_s = V.burst_split(fr["BU"][idx], fr["r"][idx], fr["q"][idx], u[:, _I["BI"]], u[:, _I["LD"]])
            u[:, _I["BU_L"]] = np.where(ok, bu_l, 0.0)
            u[:, _I["BU_S"]] = np.where(ok, bu_s, 0.0)
            u[:, _I["RHY"]] = np.where(ok, fr["r"][idx] * fr["BU"][idx], 0.0)
            u[:, _I["BRE"]] = np.where(ok, fr["BRE"][idx], 0.0)
            ph = V.phrases(fr)
            done = [p for p in ph if t_end - len(ring) / RATE + p["t_end"] < t_end - V._P["turn_gap_s"]]
            if done:
                vals = np.array(done[-1]["features"], dtype=float)
                known = ~np.isnan(vals)
                self.last_phrase = np.concatenate([np.where(known, vals, 0.0),
                                                   [float(sum(1 << k for k in range(6) if known[k])), 0.0]])
            nb = int((now - self.next_b) * BREATH_HZ)
            if nb > 0 and len(ring) >= int(B._P["rate_min_s"] * RATE):
                est = B.estimate(ring, RATE)
                feat = B.feature(est)
                bt = t_end - len(ring) / RATE + np.asarray(est["t"])
                want = self.next_b + np.arange(nb) / BREATH_HZ
                k = np.clip(np.searchsorted(bt, want), 0, len(bt) - 1)
                rows = np.nan_to_num(feat[k])
                with self.wlock:
                    self.w.append("breath", rows)
                self.rows["breath"] += nb
                self.next_b += nb / BREATH_HZ
        np_ = int((now - self.next_p) * PHRASE_HZ)
        if np_ > 0:
            with self.wlock:
                self.w.append("voice_phrase", np.tile(self.last_phrase, (np_, 1)))
            self.rows["voice_phrase"] += np_
            self.next_p += np_ / PHRASE_HZ
        with self.wlock:
            self.w.append("u", u)
        self.rows["u"] += n_u
        self.next_u += n_u / U_HZ
        if self.recogniser is not None and t_end is not None and len(ring) >= RATE:
            self._queue_utterances(ring, t_end, fr)

    # ------------------------------------------------------------------------------------------------ words
    def _queue_utterances(self, ring, t_end, fr) -> None:
        t_first = t_end - len(ring) / RATE
        gap = V._P["turn_gap_s"]
        for a, b in V.segments(fr["vad"], gap):
            ts, te = t_first + a * V._P["hop_s"], t_first + b * V._P["hop_s"]
            if te <= self.utt_done_until or te > t_end - gap:    # already queued, or not ended yet
                continue
            i0, i1 = max(0, int((ts - t_first) * RATE)), int((te - t_first) * RATE)
            self.asr_q.put((ring[i0:i1].copy(), t_first + i0 / RATE))
            self.utt_done_until = te

    def _asr_loop(self) -> None:
        from engine.boundary.asr.normaliser import normalise, normalise_words
        from engine.state.types import Utterance, his_text
        while True:
            audio, t0 = self.asr_q.get()
            if audio is None:
                return
            try:
                text, words = self.recogniser(audio, t0)
            except Exception:                    # a failed recognition loses that utterance's words only
                self.asr_q.task_done()
                continue
            kept = normalise_words([w for w, _, _ in words])
            norm = normalise(text)
            if norm:
                ws = tuple((wn, words[i][1], words[i][2]) for i, wn in kept)
                t_end = ws[-1][2] if ws else t0 + len(audio) / RATE
                entry = his_text(Utterance("him", ws, norm, t_end, text))
                with self.wlock:
                    self.w.append_transcript(entry, [(w, te) for w, _, te in ws])
                self.lines += 1
            self.asr_q.task_done()

    def close_asr(self) -> dict:
        """Wait for queued utterances, stop the recogniser threads; the live words' delivery latency."""
        if self.recogniser is not None:
            self.asr_q.join()
            self.asr_q.put((None, 0.0))
        if self.live is None:
            return {}
        self.live.close()
        lat = sorted(td - ta for _, ta, td in self.live.words)
        return {"live_words": len(lat),
                "delivery_p50_s": round(lat[len(lat) // 2], 3) if lat else None,
                "delivery_p90_s": round(lat[int(0.9 * (len(lat) - 1))], 3) if lat else None}


async def _run(seconds: float, store_root: Path, port: int) -> dict:
    from engine.boundary.server import make_server
    from engine.memory.store import Store
    store = Store(store_root)
    sid = time.strftime("s%Y%m%dT%H%M%SZ", time.gmtime())
    writer = store.open_session(sid, "operator", time.time())
    from engine.boundary.asr.kyutai import Kyutai
    from engine.boundary.asr.utterance import UtteranceRecogniser
    rec = Recorder(writer, recogniser=UtteranceRecogniser(), live_feed=Kyutai().session(int(seconds / 0.08) + 100))
    t_end = time.monotonic() + seconds
    try:
        async with make_server(rec.on_frame, port, on_audio=rec.on_audio):
            print(f"session {sid}: page at http://127.0.0.1:{port}/ (Ctrl-C to stop)", flush=True)
            while time.monotonic() < t_end:
                await asyncio.sleep(1.0)
                await asyncio.to_thread(rec.flush)
    finally:
        rec.flush()
        live = rec.close_asr()
        writer.close(time.time())
    return {"session": sid, **rec.rows, "lines": rec.lines, **live}


def main(argv=None) -> int:
    from engine.boundary.server import PORT
    from engine.config import operator as op
    p = argparse.ArgumentParser(description="the M2 boundary session (features only)")
    p.add_argument("--store", type=Path, default=STORE_ROOT)
    p.add_argument("--seconds", type=float, default=600.0)
    p.add_argument("--port", type=int, default=PORT)
    args = p.parse_args(argv)
    op.require("downloads_approved", "conversation_language", "hub_offline_after_download")
    try:
        print(asyncio.run(_run(args.seconds, args.store, args.port)))
    except KeyboardInterrupt:
        pass
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
