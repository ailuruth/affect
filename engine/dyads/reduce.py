"""Reduction of one Seamless file on arrival (spec §3.1; design r7 §6.7 item 4; D117). Features only; the raw file
is deleted by the caller as soon as this returns.

Kept per file (research/data/seamless/reduced/<label>/<split>/<file_id>.npz, git-ignored, never committed):
- `u10` [T10, 22] float16 at 10 Hz: the 17 mapped action-unit columns (`AU_MAP`), head pose [HP, YAW, TILT] from
  `movement/alignment_head_rotation` and gaze [2] from `movement/gaze_encodings`, as released (each person is put on
  the agent's scale later by his own median and spread, exactly as the operator is);
- `hi30` [T30, 3] float16 at 30 Hz: LP, CR and JawDrop at full rate, for the laugh-onset events. (The spec keeps
  ±3-s windows around onsets; the whole stream is a superset, about 0.25 GB over the full set, so the onset
  definition can be fixed after the transfer without a second one.)
- `valid10` [T10] bool, `cols` (channel codes), `fps`.
Transcripts are kept as they are (words with timestamps), next to it, as <file_id>.jsonl.
Columns 12 and 19 of FAUValue are identical in released files; neither is mapped (LowerLipDepressor, LipsParts).
"""
from __future__ import annotations

import numpy as np

FAU_INDEX = {"InnerBrowRaiser": 0, "OuterBrowRaiser": 1, "BrowLowerer": 2, "UpperLidRaiser": 3, "CheekRaiser": 4,
             "LidTightener": 5, "NoseWrinkler": 6, "UpperLipRaiser": 7, "LipCornerPuller": 8, "CheekPuffer": 9,
             "Dimpler": 10, "LipCornerDepressor": 11, "LowerLipDepressor": 12, "ChinRaiser": 13, "LipPuckerer": 14,
             "LipStretcher": 15, "LipFunneler": 16, "LipTightener": 17, "LipPressor": 18, "LipsParts": 19,
             "JawDrop": 20, "LipSuck": 21, "JawSideways": 22, "EyesClosed": 23}
# design r7 §6.7 item 4, verbatim; order of the README's list (supported by the M3 pilot, D117)
AU_MAP = (("BI", "InnerBrowRaiser"), ("BO", "OuterBrowRaiser"), ("BL", "BrowLowerer"), ("UL", "UpperLidRaiser"),
          ("CR", "CheekRaiser"), ("LT", "LidTightener"), ("NW", "NoseWrinkler"), ("LP", "LipCornerPuller"),
          ("LD", "LipCornerDepressor"), ("CHR", "ChinRaiser"), ("LPR", "LipPressor"), ("JO", "JawDrop"),
          ("LS", "LipStretcher"), ("DIM", "Dimpler"), ("PUK", "LipPuckerer"), ("FUN", "LipFunneler"),
          ("LRO", "LipSuck"))
HEAD = ("HP", "YAW", "TILT")
GAZE = ("gaze0", "gaze1")
COLS = tuple(c for c, _ in AU_MAP) + HEAD + GAZE
HI_COLS = ("LP", "CR", "JO")
FPS = 30.0
STEP = 3                                    # 30 Hz -> 10 Hz


def _block_mean(x: np.ndarray, valid: np.ndarray) -> tuple:
    n = x.shape[0] // STEP
    xb = x[: n * STEP].reshape(n, STEP, -1)
    vb = valid[: n * STEP].reshape(n, STEP)
    w = vb[..., None].astype(float)
    s = (xb * w).sum(1)
    cnt = w.sum(1)
    out = np.where(cnt > 0, s / np.maximum(cnt, 1), 0.0)
    return out, vb.any(1)


def reduce(fau, valid, head_rot, gaze) -> dict:
    """The kept arrays of one file (see the module docstring)."""
    fau = np.asarray(fau, dtype=float)
    if fau.ndim != 2 or fau.shape[1] != 24:
        raise ValueError(f"FAUValue of shape {fau.shape}: 24 columns expected")
    T = fau.shape[0]
    v = np.asarray(valid).reshape(-1).astype(bool)[:T]
    h = np.asarray(head_rot, dtype=float)[:T]
    g = np.asarray(gaze, dtype=float)[:T]
    T = min(T, len(v), len(h), len(g))
    fau, v, h, g = fau[:T], v[:T], h[:T], g[:T]
    au = fau[:, [FAU_INDEX[n] for _, n in AU_MAP]]
    full = np.hstack([au, h[:, :3], g[:, :2]])
    full = np.where(np.isfinite(full), full, 0.0)
    v = v & np.isfinite(fau).all(1)
    u10, v10 = _block_mean(full, v)
    hi = fau[:, [FAU_INDEX["LipCornerPuller"], FAU_INDEX["CheekRaiser"], FAU_INDEX["JawDrop"]]]
    hi = np.where(v[:, None] & np.isfinite(hi), hi, 0.0)
    return {"u10": u10.astype(np.float16), "valid10": v10, "hi30": hi.astype(np.float16),
            "valid30": v, "cols": np.array(COLS), "hi_cols": np.array(HI_COLS), "fps": np.array(FPS)}
