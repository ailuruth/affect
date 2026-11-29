"""Recorded people on the agent's scale: own median and spread, the same formula as the operator's."""
import numpy as np

from engine.dyads import calibrate as C


def test_person_key_keeps_the_suffix():
    assert C.person_of("V00_S0032_I00000135_P0049A") == "V00_P0049A"


def test_two_people_with_different_scales_land_on_one_scale():
    rng = np.random.default_rng(0)
    a = 0.2 + 0.05 * rng.standard_normal((1000, 3))          # a reserved person
    b = 1.0 + 0.40 * rng.standard_normal((1000, 3))          # an expressive one, on another offset
    v = np.ones(1000, bool)
    ca = C.calibrate(a, *C.person_scale([(a, v)]))
    cb = C.calibrate(b, *C.person_scale([(b, v)]))
    assert abs(np.median(ca)) < 0.01 and abs(np.median(cb)) < 0.01
    from engine.learn.nightly import spread
    sa, sb = spread(ca[:, :1], np.median(ca[:, :1], 0))[0], spread(cb[:, :1], np.median(cb[:, :1], 0))[0]
    assert abs(sa - C.SIGMA_REF) < 0.01 and abs(sb - C.SIGMA_REF) < 0.01


def test_a_channel_resting_at_zero_keeps_its_range():
    """D124: a channel at 0 most of the time, moving now and then, keeps a spread from its moves (MAD gave 0)."""
    from engine.learn.nightly import spread
    x = np.zeros((1000, 1))
    x[::10] = 0.4                                            # 10 % of frames active
    assert spread(x, np.median(x, 0))[0] > 0.2
