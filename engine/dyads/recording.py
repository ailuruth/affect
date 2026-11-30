"""One recorded person as the engine's boundary would emit him (features only): his 33 channels at 30 Hz on the
agent's scale (D127), and his transcript as utterances, delivered words and OwnHeard-ready turns. Used by the gate
fit (engine/dyads/fit_gates.py) and by the evaluation battery's recorded partners (eval/recorded.py).

- Face channels FAUValue carries: LP, CR and JO from the 30-Hz stream, the others linearly upsampled from 10 Hz.
  One-sided channels are clipped to [0, 1], signed ones to [-1, 1]. Invalid frames read baseline (0).
- Head and gaze channels are held at baseline (0), as the spec states for recorded partners; voice and laugh-sound
  channels too (no audio).
"""
from __future__ import annotations

import json
from pathlib import Path

import numpy as np

from engine.boundary.asr.normaliser import normalise
from engine.config.channels import TABLE
from engine.dyads.calibrate import calibrate

FS = 30.0
N = len(TABLE.codes)
ONE_SIDED = np.array([s in ("one_sided", "none") for s in TABLE.signs])
HELD = {"HP", "YAW", "TILT", "VG", "HG"}


def channels(npz, scale) -> np.ndarray:
    """[T30, 33] on the agent's scale."""
    z = np.load(npz, allow_pickle=False)
    cols = [str(c) for c in z["cols"]]
    b, s = scale
    cal10 = calibrate(z["u10"].astype(float), b, s, cols)
    v10 = np.asarray(z["valid10"], bool)
    T30 = len(z["hi30"])
    t30 = np.arange(T30) / FS
    t10 = (np.arange(len(cal10)) + 0.5) / 10.0
    U = np.zeros((T30, N))
    for j, c in enumerate(cols):
        if c in TABLE.codes and c not in HELD:
            U[:, TABLE.index(c)] = np.interp(t30, t10, np.where(v10, cal10[:, j], 0.0))
    hi_idx = [cols.index(x) for x in ("LP", "CR", "JO")]
    hi = calibrate(z["hi30"].astype(float), b[hi_idx], s[hi_idx], ["LP", "CR", "JO"])
    v30 = np.asarray(z["valid30"], bool)[:T30]
    for k, c in enumerate(("LP", "CR", "JO")):
        U[:, TABLE.index(c)] = np.where(v30, hi[:, k], 0.0)
    return np.where(ONE_SIDED, np.clip(U, 0.0, 1.0), np.clip(U, -1.0, 1.0))


def segments(npz) -> list:
    """[(start, end, normalised text, [(word, word_end)], raw text)] of one person's transcript, in time order."""
    p = Path(npz).with_suffix(".jsonl")
    out = []
    if p.exists():
        for line in p.read_text().splitlines():
            if not line.strip():
                continue
            seg = json.loads(line)
            text = normalise(seg.get("transcript", ""))
            if not text or seg.get("end") is None:
                continue
            words = [(str(w["word"]), float(w["end"])) for w in seg.get("words", []) if w.get("end") is not None]
            starts = [float(w["start"]) for w in seg.get("words", []) if w.get("start") is not None]
            start = float(seg["start"]) if seg.get("start") is not None else (starts[0] if starts else float(seg["end"]))
            out.append((start, float(seg["end"]), text, words, str(seg.get("transcript", ""))))
    return sorted(out, key=lambda x: x[1])
