"""Recorded partners for the battery (spec §5, "Recorded partners (Seamless)"): one reduced Seamless file as a
PartnerSession the engine plays against (eval/drive.py). Features only.

- His face channels that FAUValue carries (LP, CR, BI, BO, LD, JO and the zero-ceiling face channels it covers), on
  the agent's scale (engine/dyads/calibrate.py, D127), at 30 Hz: LP, CR and JO from the 30-Hz stream, the others
  linearly upsampled from 10 Hz. One-sided channels are clipped to [0, 1].
- Head, gaze, voice and laugh-sound channels are held at baseline (0), as the spec states for recorded partners.
- Invalid frames read baseline.
- His words: the transcript segments, normalised (the live ASR normaliser), at their end times.
Test-split people serve only the falsifiers (spec §3.1); nothing here fits anything.
"""
from __future__ import annotations

import json
from pathlib import Path

import numpy as np

from engine.boundary.asr.normaliser import normalise
from engine.config.channels import TABLE
from engine.dyads.calibrate import calibrate, person_of, person_scale
from eval.drive import PartnerSession

FS = 30.0
N = len(TABLE.codes)
ONE_SIDED = np.array([s == "one_sided" for s in TABLE.signs]) | np.array([s == "none" for s in TABLE.signs])
HELD = {"HP", "YAW", "TILT", "VG", "HG"}                  # head and gaze: baseline for recorded partners (spec §5)


def scale_of(paths) -> tuple:
    arrs = []
    for p in paths:
        z = np.load(p, allow_pickle=False)
        arrs.append((z["u10"], z["valid10"]))
    return person_scale(arrs)


def partner_session(npz: Path, scale, day: float = 0.0) -> PartnerSession:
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
    U = np.where(ONE_SIDED, np.clip(U, 0.0, 1.0), np.clip(U, -1.0, 1.0))
    tr_path = Path(npz).with_suffix(".jsonl")
    utts = []
    if tr_path.exists():
        for line in tr_path.read_text().splitlines():
            if line.strip():
                seg = json.loads(line)
                text = normalise(seg.get("transcript", ""))
                if text and seg.get("end") is not None:
                    utts.append((float(seg["end"]), text))
    return PartnerSession(U, FS, tuple(sorted(utts)), pid=person_of(Path(npz).stem), day=day)


def person_session(paths, scale, gap_s: float = 0.0) -> PartnerSession:
    """One person's interactions joined into one session in file order (F22 needs sessions of at least 1 h, and no
    single Seamless interaction is that long; D141): his channels end to end, his words shifted by each file's
    start. Each file is calibrated with the person's one scale."""
    parts, utts, t0 = [], [], 0.0
    pid = None
    for p in sorted(paths):
        s = partner_session(p, scale)
        parts.append(s.U)
        utts += [(t + t0, w) for t, w in s.utterances]
        t0 += s.U.shape[0] / FS + gap_s
        pid = s.pid
    return PartnerSession(np.concatenate(parts), FS, tuple(utts), pid=pid)
