"""Recorded people on the agent's scale (spec §3.1 "Calibration"; design r7 §6.7 item 4): each person's own median
b and spread σ_id = (95th percentile − b) / 1.645 per channel (engine/learn/nightly.py `spread`, D124), over the valid frames of all his reduced files, and
x̃ = (x − b) σ_ref / max(σ_id, 0.25 σ_ref), exactly as the operator is calibrated (engine/learn/nightly.py
`calibrated`). Before the agent has rendered anything its own spread σ_ref does not exist; it is taken from the
agent's own innate display instead: σ_ref,k = (largest amplitude of Π₀'s rows on channel k) / 2.5, the median of
those for channels without an innate amplitude (INNATE sigma_ref_innate_divisor, D127). So FAU's scale and the
tracker's never meet, and the agent's scale is its own.
"""
from __future__ import annotations

import re

from pathlib import Path

import numpy as np

from engine.config.innate import ENTRIES
from engine.learn.nightly import calibrated, spread

_DIV = float(ENTRIES["sigma_ref_innate_divisor"].value)


def sigma_ref_innate(cols) -> np.ndarray:
    """σ_ref per column code from the agent's innate display amplitudes (D127)."""
    from engine.config.channels import TABLE
    from engine.routes.free_display import pi0_matrix
    amp = np.abs(pi0_matrix(True)).max(1)
    med = float(np.median(amp[amp > 0]))
    by = {c: (a if a > 0 else med) / _DIV for c, a in zip(TABLE.codes, amp)}
    return np.array([by.get(c, med / _DIV) for c in cols])


def person_of(file_id: str) -> str:
    """Person key of splits_v3 (harness S4): the numeric participant ID, its letter suffix dropped, because one person
    can carry several IDs: V00_S..._I..._P0049A -> V00_P0049."""
    parts = file_id.split("_")
    return parts[0] + "_P" + re.search(r"P(\d+)", parts[-1]).group(1)


def person_scale(arrays) -> tuple:
    """(b, σ_id) per column from [(u10, valid10)] of one person."""
    rows = np.concatenate([np.asarray(u, dtype=np.float64)[np.asarray(v, bool)] for u, v in arrays])
    b = np.median(rows, axis=0)
    sig = spread(rows, b)
    return b, sig


def calibrate(u, b, sig, cols):
    """x̃ for rows u whose columns are the channel codes `cols`."""
    return calibrated(np.asarray(u, dtype=np.float64), b, sig, sigma_ref_innate(cols))


def scales(paths) -> dict:
    """{person: (b, σ_id)} over reduced .npz files."""
    by = {}
    for p in paths:
        z = np.load(p, allow_pickle=False)
        by.setdefault(person_of(Path(p).stem), []).append((z["u10"], z["valid10"]))
    return {k: person_scale(v) for k, v in by.items() if any(np.asarray(x[1]).any() for x in v)}
