"""The rig's inverse of P0: P0(inverse(u)) = u on the face channels; head and gaze within their spans."""
import math

import numpy as np

from engine.boundary import face_map as FM
from engine.config.channels import TABLE
from engine.output.rig import render_frame


def _euler_to_M(pitch, yaw, roll):
    """Column-major 4x4 whose euler_deg (Y-X-Z) gives back (pitch, yaw, roll), radians in."""
    cy, sy, cx, sx, cz, sz = math.cos(yaw), math.sin(yaw), math.cos(pitch), math.sin(pitch), math.cos(roll), math.sin(roll)
    Ry = np.array([[cy, 0, sy], [0, 1, 0], [-sy, 0, cy]])
    Rx = np.array([[1, 0, 0], [0, cx, -sx], [0, sx, cx]])
    Rz = np.array([[cz, -sz, 0], [sz, cz, 0], [0, 0, 1]])
    m = np.eye(4)
    m[:3, :3] = Ry @ Rx @ Rz
    return m.T.reshape(-1)


def test_face_channels_round_trip_through_p0():
    rng = np.random.default_rng(0)
    u = np.zeros(len(TABLE.codes))
    for c in FM.FACE_ROWS:
        u[TABLE.index(c)] = rng.uniform(0, 1)
    for c in ("HP", "YAW", "TILT"):
        u[TABLE.index(c)] = rng.uniform(-0.5, 0.5)
    for c in ("VG", "HG"):
        u[TABLE.index(c)] = rng.uniform(-0.8, 0.8)
    f = render_frame(u, 1.0)
    back = FM.p0(f["bs"], _euler_to_M(*f["head"]))
    for c in FM.FACE_CHANNELS:
        assert abs(back[TABLE.index(c)] - u[TABLE.index(c)]) < 1e-3, c


def test_frame_shape():
    f = render_frame(np.zeros(len(TABLE.codes)), 2.5)
    assert len(f["bs"]) == 52 and len(f["head"]) == 3 and f["t_display"] == 2.5
