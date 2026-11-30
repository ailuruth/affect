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

from pathlib import Path

import numpy as np

from engine.dyads.calibrate import person_of, person_scale
from engine.dyads import recording as REC
from eval.drive import PartnerSession

FS = REC.FS


def scale_of(paths) -> tuple:
    arrs = []
    for p in paths:
        z = np.load(p, allow_pickle=False)
        arrs.append((z["u10"], z["valid10"]))
    return person_scale(arrs)


def partner_session(npz: Path, scale, day: float = 0.0) -> PartnerSession:
    U = REC.channels(npz, scale)
    utts = [(e, text) for _, e, text, _, _ in REC.segments(npz)]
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
