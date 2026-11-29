"""The M2 boundary session: his face and voice from the page, as features in the store (spec §1.2, §1.9; P7).

`Recorder` receives FaceFrames and 20-ms PCM frames (engine/boundary/server.py) and, once a second, writes:
- `u` [33] at 30 Hz: his face through P₀ and the reflection P (sample-and-hold on capture time); the burst channels
  BU_L, RHY, BRE, BU_S from `voice.frames` and the innate burst split (S42, with BI and LD from his face); the six
  phrase channels at 0, his own median, until the calibration that maps them to his scale exists;
- `breath` [2] at 10 Hz (`breath.estimate`);
- `voice_phrase` [8] at 2 Hz: the last finished phrase's raw [F0, FR, EN, RT, PAU, LAT] (unknown values 0), a
  bitmask of which of the six are known, and the overlap flag (the agent is not speaking yet: 0).
Audio is kept only in a 30-s ring in memory, to compute these numbers, and is never written. Face frames carry no
pixels. Rows are written once a second (the writer rewrites its manifest on every append).

Run (opens a live session in the store; Ctrl-C closes it):
    uv run python -m engine.boundary.session [--store ~/affect-store] [--seconds 600]
"""
from __future__ import annotations

import argparse
import asyncio
import os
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
    def __init__(self, writer, t0: float | None = None):
        self.w = writer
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
                self.w.append("breath", rows)
                self.rows["breath"] += nb
                self.next_b += nb / BREATH_HZ
        np_ = int((now - self.next_p) * PHRASE_HZ)
        if np_ > 0:
            self.w.append("voice_phrase", np.tile(self.last_phrase, (np_, 1)))
            self.rows["voice_phrase"] += np_
            self.next_p += np_ / PHRASE_HZ
        self.w.append("u", u)
        self.rows["u"] += n_u
        self.next_u += n_u / U_HZ


async def _run(seconds: float, store_root: Path, port: int) -> dict:
    from engine.boundary.server import make_server
    from engine.memory.store import Store
    store = Store(store_root)
    sid = time.strftime("s%Y%m%dT%H%M%SZ", time.gmtime())
    writer = store.open_session(sid, "operator", time.time())
    rec = Recorder(writer)
    t_end = time.monotonic() + seconds
    try:
        async with make_server(rec.on_frame, port, on_audio=rec.on_audio):
            print(f"session {sid}: page at http://127.0.0.1:{port}/ (Ctrl-C to stop)", flush=True)
            while time.monotonic() < t_end:
                await asyncio.sleep(1.0)
                await asyncio.to_thread(rec.flush)
    finally:
        rec.flush()
        writer.close(time.time())
    return {"session": sid, **rec.rows}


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
