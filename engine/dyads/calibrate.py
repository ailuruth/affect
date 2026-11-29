"""Recorded people on the agent's scale (spec §3.1 "Calibration"; design r7 §6.7 item 4): each person's own median
b and spread σ_id = (95th percentile − b) / 1.645 per channel (engine/learn/nightly.py `spread`, D124), over the valid frames of all his reduced files, and
x̃ = (x − b) σ_ref / max(σ_id, 0.25 σ_ref), exactly as the operator is calibrated (engine/learn/nightly.py
`calibrated`). Before the agent has rendered anything its own spread σ_ref does not exist; the INNATE prior
`sigma_ref_prior` is used instead (D124). So FAU's scale and the tracker's never meet.
"""
from __future__ import annotations

from pathlib import Path

import numpy as np

from engine.config.innate import ENTRIES
from engine.learn.nightly import calibrated, spread

SIGMA_REF = float(ENTRIES["sigma_ref_prior"].value)


def person_of(file_id: str) -> str:
    """(vendor, participant) key: V00_S..._I..._P0049A -> V00_P0049A."""
    parts = file_id.split("_")
    return parts[0] + "_" + parts[-1]


def person_scale(arrays) -> tuple:
    """(b, σ_id) per column from [(u10, valid10)] of one person."""
    rows = np.concatenate([np.asarray(u, dtype=np.float64)[np.asarray(v, bool)] for u, v in arrays])
    b = np.median(rows, axis=0)
    sig = spread(rows, b)
    return b, sig


def calibrate(u, b, sig, sigma_ref: float = SIGMA_REF):
    return calibrated(np.asarray(u, dtype=np.float64), b, sig, np.full(len(b), sigma_ref))


def scales(paths) -> dict:
    """{person: (b, σ_id)} over reduced .npz files."""
    by = {}
    for p in paths:
        z = np.load(p, allow_pickle=False)
        by.setdefault(person_of(Path(p).stem), []).append((z["u10"], z["valid10"]))
    return {k: person_scale(v) for k, v in by.items() if any(np.asarray(x[1]).any() for x in v)}
