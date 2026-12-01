"""The barge-in gate's fast first signal (D181 step 1, B4): pipecat-ai/backchannel-detector (BSD-2-Clause weights,
revision 4896f477; 734k parameters, causal conv -> GRU) on the person's mic after echo cancellation
(engine/boundary/aec.py). While she speaks it tells a backchannel ("mm-hmm") from a floor-take ("wait", "no"), ahead
of the transcript; the gate confirms a floor-take with Kyutai words before her reply is stopped.

As its model card specifies: one call per 40-ms chunk (640 samples at 16 kHz), its seven state tensors fed back,
outputs per 20-ms frame (2 per chunk): p(backchannel) = continuer + assessment, p(floor) = negative + floor_take, and
the person's vad. Bot state per frame, 8 numbers: she is speaking (0/1); seconds since her onset, since her last
>= 200 ms pause, and since she stopped (each clipped to 5 s, divided by 5); a filler playing (always 0 here); 3 zeros.

`HerTimeline` keeps those from her replies (SpeechOut's sends and the page's start reports). Her pauses are read from
her own PCM: a run of >= 200 ms below -45 dBFS in 20-ms frames. While she speaks, "since she stopped" is the time
since her previous reply ended (unverified reading of the card; the training code is not public).
"""
from __future__ import annotations

from pathlib import Path

import numpy as np

MODEL_DIR = Path.home() / "affect-models" / "backchannel_detector"
MODEL = MODEL_DIR / "backchannel-fp32.onnx"
RATE, CHUNK, FRAME = 16000, 640, 320
CLIP_S = 5.0
PAUSE_S, PAUSE_DB = 0.2, -45.0
INTENTS = ("continuer", "assessment", "negative", "floor_take", "non_speech")


class HerTimeline:
    """When she speaks, on the engine clock: replies from add/start/stop, internal pauses from her PCM."""

    def __init__(self):
        self.replies = {}          # rid -> {"dur", "pauses": [(a, b)] in s from her start, "t0", "t_stop"}

    def add(self, rid: int, audio, fs: int) -> None:
        x = np.asarray(audio, np.float32).reshape(-1)
        hop = int(fs * 0.02)
        n = len(x) // hop
        quiet = [10 * np.log10(np.mean(np.square(x[i * hop:(i + 1) * hop], dtype=np.float64)) + 1e-12) < PAUSE_DB
                 for i in range(n)]
        pauses, k = [], 0
        while k < n:
            if quiet[k]:
                j = k
                while j < n and quiet[j]:
                    j += 1
                if (j - k) * 0.02 >= PAUSE_S and k > 0 and j < n:          # inside the reply, not its edges
                    pauses.append((k * 0.02, j * 0.02))
                k = j
            else:
                k += 1
        self.replies[rid] = {"dur": len(x) / fs, "pauses": pauses, "t0": None, "t_stop": None}

    def start(self, rid: int, t0: float) -> None:
        if rid in self.replies:
            self.replies[rid]["t0"] = t0

    def stop(self, rid: int, t: float) -> None:
        if rid in self.replies:
            self.replies[rid]["t_stop"] = t

    def state(self, t: float) -> np.ndarray:
        v = np.zeros(8, np.float32)
        spans = []
        for r in self.replies.values():
            if r["t0"] is None:
                continue
            end = r["t0"] + r["dur"] if r["t_stop"] is None else min(r["t0"] + r["dur"], r["t_stop"])
            spans.append((r["t0"], end, r))
        on = [s for s in spans if s[0] <= t < s[1]]
        ended = [s[1] for s in spans if s[1] <= t]
        last_end = max(ended) if ended else None
        if on:
            t0, _, r = on[0]
            since_pause = t - t0
            for a, b in r["pauses"]:
                if t0 + b <= t:
                    since_pause = t - (t0 + b)
                elif t0 + a <= t:                                          # inside a pause now
                    since_pause = 0.0
            v[0] = 1.0
            v[1] = min(t - t0, CLIP_S) / CLIP_S
            v[2] = min(since_pause, CLIP_S) / CLIP_S
            prev = [e for e in ended if e <= t0]
            v[3] = min(t0 - max(prev), CLIP_S) / CLIP_S if prev else 1.0
        else:
            starts = [s[0] for s in spans if s[0] <= t]
            v[1] = min(t - max(starts), CLIP_S) / CLIP_S if starts else 1.0
            v[2] = 1.0
            v[3] = min(t - last_end, CLIP_S) / CLIP_S if last_end is not None else 1.0
        return v


class BackchannelDetector:
    def __init__(self, path: Path = MODEL, threads: int = 1):
        import json
        import onnxruntime as ort
        from engine.invariants.asserts import check_a17_model
        check_a17_model(path)
        so = ort.SessionOptions()
        so.intra_op_num_threads = threads
        self.s = ort.InferenceSession(str(path), so, providers=["CPUExecutionProvider"])
        self.names = json.loads((Path(path).with_name("model.json")).read_text())["state_names"]
        self.reset()
        self.buf = np.zeros(0, np.float32)

    def reset(self) -> None:
        self.state = {i.name: np.zeros(i.shape, np.float32) for i in self.s.get_inputs() if i.name in self.names}

    def step(self, chunk, bot_state) -> list:
        """chunk: 640 samples; bot_state [2, 8] (one row per 20-ms frame) -> 2 dicts {p_floor, p_backchannel, vad}."""
        feeds = {"chunk": np.asarray(chunk, np.float32).reshape(1, CHUNK),
                 "bot_state": np.asarray(bot_state, np.float32).reshape(1, 2, 8), **self.state}
        out = self.s.run(None, feeds)
        named = dict(zip([o.name for o in self.s.get_outputs()], out))
        for n in self.names:
            self.state[n] = named[f"{n}_out"]
        it, vad = named["intent"][0], named["vad"][0]
        return [{"p_backchannel": float(it[f, 0] + it[f, 1]), "p_floor": float(it[f, 2] + it[f, 3]),
                 "vad": float(vad[f])} for f in range(2)]

    def feed(self, pcm, t_end: float, timeline: HerTimeline) -> list:
        """Audio as it arrives (any length) ending at engine time t_end -> [(t_frame_end, result)] per 20-ms frame."""
        self.buf = np.concatenate([self.buf, np.asarray(pcm, np.float32).reshape(-1)])
        out = []
        t_buf_start = t_end - len(self.buf) / RATE
        while len(self.buf) >= CHUNK:
            c, self.buf = self.buf[:CHUNK], self.buf[CHUNK:]
            t1, t2 = t_buf_start + FRAME / RATE, t_buf_start + CHUNK / RATE
            res = self.step(c, np.stack([timeline.state(t1), timeline.state(t2)]))
            out += [(t1, res[0]), (t2, res[1])]
            t_buf_start = t2
        return out
