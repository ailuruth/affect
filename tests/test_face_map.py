"""P0 and reflection P (engine/boundary/face_map.py): the spec §1.2.2 table, ranges, head angles and the mirror."""
import math

import numpy as np

from engine.boundary import face_map as fm
from engine.config.channels import TABLE

I4 = np.eye(4).T.reshape(-1)


def _bs(**kw):
    b = np.zeros(52)
    for k, v in kw.items():
        b[fm.ARKIT_52.index(k)] = v
    return b


def _rot_y(deg):
    a = math.radians(deg)
    m = np.eye(4)
    m[:3, :3] = [[math.cos(a), 0, math.sin(a)], [0, 1, 0], [-math.sin(a), 0, math.cos(a)]]
    return m.T.reshape(-1)          # column-major, as the page sends it


def test_arkit_names_are_the_52_distinct_names():
    assert len(fm.ARKIT_52) == 52 == len(set(fm.ARKIT_52)) and "tongueOut" in fm.ARKIT_52


def test_neutral_face_is_zero_and_voice_slots_are_left_open():
    u = fm.p0(np.zeros(52), I4)
    face = [fm.INDEX[c] for c in fm.FACE_CHANNELS]
    assert np.allclose(u[face], 0.0)
    assert np.isnan(np.delete(u, face)).all() and len(face) == 23


def test_rows_average_the_two_sides():
    u = fm.p0(_bs(mouthSmileLeft=0.8, mouthSmileRight=0.4, browInnerUp=0.5, jawOpen=0.3), I4)
    assert math.isclose(u[TABLE.index("LP")], 0.6) and u[TABLE.index("BI")] == 0.5 and u[TABLE.index("JO")] == 0.3


def test_head_yaw_scales_by_its_span_and_clips():
    assert math.isclose(fm.p0(np.zeros(52), _rot_y(22.5))[TABLE.index("YAW")], 0.5, abs_tol=1e-9)
    assert fm.p0(np.zeros(52), _rot_y(80.0))[TABLE.index("YAW")] == 1.0


def test_reflection_negates_only_yaw_tilt_and_gaze_and_is_an_involution():
    u = fm.p0(_bs(mouthSmileLeft=0.7, eyeLookOutLeft=0.6, eyeLookInRight=0.6), _rot_y(20.0))
    r = fm.reflect(u)
    for c in fm.FACE_CHANNELS:
        k = fm.INDEX[c]
        assert r[k] == (-u[k] if c in fm.REFLECTED else u[k])
    assert np.allclose(fm.reflect(r), u, equal_nan=True)
