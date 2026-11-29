"""P₀ and its reflection P (spec §1.2.2; innate, fixed): the tracker's 52 blendshapes and head transform to the 18
face and 5 head–gaze channels of the channel table. The same map reads the agent's own rendered face (P3), so his
face is read in the agent's coordinates.

The page sends blendshapes in ARKit order (`ARKIT_52`, served to it from here; MediaPipe gives 51 of them plus
`_neutral`, and `tongueOut` is 0) and the 4×4 facial transformation matrix (column-major, MediaPipe's layout).
Head angles are Y-X-Z Euler angles of its rotation: yaw about the vertical axis, pitch about the horizontal axis,
roll about the depth axis, in degrees, then divided by the INNATE spans and clipped to ±1. Their signs on his
camera are confirmed in the first sitting at M2 (the rig is not built yet).

Reflection P mirrors YAW, TILT and HG. It would also swap left and right, but every face channel of P₀ averages the
two sides, so the swap leaves them unchanged.
"""
from __future__ import annotations

import math

import numpy as np

from engine.config.channels import TABLE
from engine.config.innate import ENTRIES

ARKIT_52 = (
    "browDownLeft", "browDownRight", "browInnerUp", "browOuterUpLeft", "browOuterUpRight", "cheekPuff",
    "cheekSquintLeft", "cheekSquintRight", "eyeBlinkLeft", "eyeBlinkRight", "eyeLookDownLeft", "eyeLookDownRight",
    "eyeLookInLeft", "eyeLookInRight", "eyeLookOutLeft", "eyeLookOutRight", "eyeLookUpLeft", "eyeLookUpRight",
    "eyeSquintLeft", "eyeSquintRight", "eyeWideLeft", "eyeWideRight", "jawForward", "jawLeft", "jawOpen", "jawRight",
    "mouthClose", "mouthDimpleLeft", "mouthDimpleRight", "mouthFrownLeft", "mouthFrownRight", "mouthFunnel",
    "mouthLeft", "mouthLowerDownLeft", "mouthLowerDownRight", "mouthPressLeft", "mouthPressRight", "mouthPucker",
    "mouthRight", "mouthRollLower", "mouthRollUpper", "mouthShrugLower", "mouthShrugUpper", "mouthSmileLeft",
    "mouthSmileRight", "mouthStretchLeft", "mouthStretchRight", "mouthUpperUpLeft", "mouthUpperUpRight",
    "noseSneerLeft", "noseSneerRight", "tongueOut",
)
_B = {n: i for i, n in enumerate(ARKIT_52)}
_SPAN = ENTRIES["face_map_spans"].value

# channel -> blendshapes averaged (spec §1.2.2, verbatim)
FACE_ROWS = {
    "LP": ("mouthSmileLeft", "mouthSmileRight"), "CR": ("cheekSquintLeft", "cheekSquintRight"),
    "BI": ("browInnerUp",), "BO": ("browOuterUpLeft", "browOuterUpRight"), "BL": ("browDownLeft", "browDownRight"),
    "LD": ("mouthFrownLeft", "mouthFrownRight"), "JO": ("jawOpen",), "UL": ("eyeWideLeft", "eyeWideRight"),
    "LT": ("eyeSquintLeft", "eyeSquintRight"), "NW": ("noseSneerLeft", "noseSneerRight"),
    "LS": ("mouthStretchLeft", "mouthStretchRight"), "CHR": ("mouthShrugLower",),
    "LPR": ("mouthPressLeft", "mouthPressRight"), "DIM": ("mouthDimpleLeft", "mouthDimpleRight"),
    "FUN": ("mouthFunnel",), "PUK": ("mouthPucker",), "MCL": ("mouthClose",),
    "LRO": ("mouthRollLower", "mouthRollUpper"),
}
HEAD_GAZE = ("HP", "YAW", "TILT", "VG", "HG")
FACE_CHANNELS = tuple(FACE_ROWS) + HEAD_GAZE
INDEX = {c: TABLE.index(c) for c in FACE_CHANNELS}
REFLECTED = ("YAW", "TILT", "HG")


def euler_deg(M) -> tuple:
    """(pitch, yaw, roll) in degrees from a 4x4 transform given column-major as 16 numbers (or a 4x4 array)."""
    m = np.asarray(M, dtype=float)
    R = m.reshape(4, 4).T[:3, :3] if m.size == 16 and m.ndim == 1 else m[:3, :3]
    yaw = math.atan2(R[0, 2], R[2, 2])
    pitch = math.asin(max(-1.0, min(1.0, -R[1, 2])))
    roll = math.atan2(R[1, 0], R[1, 1])
    return math.degrees(pitch), math.degrees(yaw), math.degrees(roll)


def p0(bs, M) -> np.ndarray:
    """u[33] with the 23 face and head-gaze channels filled and the voice channels nan (the voice process fills
    them). One-sided face channels in [0, 1]; head-gaze channels in [-1, 1]."""
    b = np.asarray(bs, dtype=float)
    if b.shape != (52,):
        raise ValueError("52 blendshapes in ARKit order expected")
    u = np.full(len(TABLE.codes), np.nan)
    for c, names in FACE_ROWS.items():
        u[INDEX[c]] = float(np.clip(np.mean([b[_B[n]] for n in names]), 0.0, 1.0))
    pitch, yaw, roll = euler_deg(M)
    up = 0.5 * (b[_B["eyeLookUpLeft"]] + b[_B["eyeLookUpRight"]])
    down = 0.5 * (b[_B["eyeLookDownLeft"]] + b[_B["eyeLookDownRight"]])
    # toward his left: the left eye looks out, the right eye looks in
    left = 0.5 * (b[_B["eyeLookOutLeft"]] + b[_B["eyeLookInRight"]])
    right = 0.5 * (b[_B["eyeLookInLeft"]] + b[_B["eyeLookOutRight"]])
    vals = {"HP": pitch / _SPAN["pitch_deg"], "YAW": yaw / _SPAN["yaw_deg"], "TILT": roll / _SPAN["roll_deg"],
            "VG": (up - down) / _SPAN["gaze"], "HG": (left - right) / _SPAN["gaze"]}
    for c, v in vals.items():
        u[INDEX[c]] = float(np.clip(v, -1.0, 1.0))
    return u


def reflect(u) -> np.ndarray:
    """P: the mirror image (YAW, TILT, HG negated); the L/R swap is the identity on the averaged face channels."""
    out = np.array(u, dtype=float, copy=True)
    for c in REFLECTED:
        out[INDEX[c]] = -out[INDEX[c]]
    return out
