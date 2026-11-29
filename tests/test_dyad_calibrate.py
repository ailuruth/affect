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
    cols = ["BI", "LD", "JO"]
    ca = C.calibrate(a, *C.person_scale([(a, v)]), cols)
    cb = C.calibrate(b, *C.person_scale([(b, v)]), cols)
    assert abs(np.median(ca)) < 0.01 and abs(np.median(cb)) < 0.01
    from engine.learn.nightly import spread
    sa, sb = spread(ca[:, :1], np.median(ca[:, :1], 0))[0], spread(cb[:, :1], np.median(cb[:, :1], 0))[0]
    ref = C.sigma_ref_innate(cols)[0]
    assert abs(sa - ref) < 0.01 and abs(sb - ref) < 0.01


def test_reference_spread_is_the_agents_own_innate_range():
    """D127: sigma_ref,k = innate amplitude / 2.5 (LP 0.55 -> 0.22); no amplitude -> the median of the others."""
    r = dict(zip(["LP", "BI", "JO"], C.sigma_ref_innate(["LP", "BI", "JO"])))
    assert abs(r["LP"] - 0.22) < 1e-9 and abs(r["BI"] - 0.18) < 1e-9 and 0.05 < r["JO"] < 0.2


def test_a_channel_resting_at_zero_keeps_its_range():
    """D124: a channel at 0 most of the time, moving now and then, keeps a spread from its moves (MAD gave 0)."""
    from engine.learn.nightly import spread
    x = np.zeros((1000, 1))
    x[::10] = 0.4                                            # 10 % of frames active
    assert spread(x, np.median(x, 0))[0] > 0.2
