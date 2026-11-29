"""The inverse of P₀ for the placeholder rig (spec §1.7): the agent's rendered channels [33] to a RenderFrame for
the page (52 ARKit blendshapes, head pose in radians, eyes, blink). Innate and fixed, like P₀: every face channel
sets both sides of the blendshapes P₀ averages, so P₀(inverse(u)) = u on the face channels; head and gaze use the
same spans (INNATE face_map_spans). No look is chosen here: the page's neutral placeholder draws the frame (Q2).
"""
from __future__ import annotations

import math

import numpy as np

from engine.boundary import face_map as FM
from engine.config.channels import TABLE
from engine.config.innate import ENTRIES

_SPAN = ENTRIES["face_map_spans"].value
_B = {n: i for i, n in enumerate(FM.ARKIT_52)}
_I = {c: TABLE.index(c) for c in FM.FACE_CHANNELS}


def render_frame(rendered, t_display: float, viseme=None) -> dict:
    """The RenderFrame message for rendered channels u[33] at display time t_display; `viseme` (52, from
    engine/output/visemes.py while the agent speaks) is combined per blendshape by the larger value."""
    u = np.nan_to_num(np.asarray(rendered, dtype=float))
    bs = np.zeros(52)
    for c, names in FM.FACE_ROWS.items():
        v = float(np.clip(u[_I[c]], 0.0, 1.0))
        for n in names:
            bs[_B[n]] = v
    vg = float(np.clip(u[_I["VG"]], -1, 1)) * _SPAN["gaze"]
    hg = float(np.clip(u[_I["HG"]], -1, 1)) * _SPAN["gaze"]
    bs[_B["eyeLookUpLeft"]] = bs[_B["eyeLookUpRight"]] = max(vg, 0.0)
    bs[_B["eyeLookDownLeft"]] = bs[_B["eyeLookDownRight"]] = max(-vg, 0.0)
    left, right = max(hg, 0.0), max(-hg, 0.0)          # toward its own left: left eye out, right eye in
    bs[_B["eyeLookOutLeft"]] = bs[_B["eyeLookInRight"]] = left
    bs[_B["eyeLookInLeft"]] = bs[_B["eyeLookOutRight"]] = right
    if viseme is not None:
        bs = np.maximum(bs, np.clip(np.asarray(viseme, dtype=float), 0.0, 1.0))
    head = [math.radians(float(np.clip(u[_I[c]], -1, 1)) * _SPAN[k])
            for c, k in (("HP", "pitch_deg"), ("YAW", "yaw_deg"), ("TILT", "roll_deg"))]
    return {"t_display": float(t_display), "bs": [round(float(x), 4) for x in bs], "head": head,
            "eyes": [hg, vg, hg, vg], "blink": 0.0}
