"""The Seamless reduction (engine/dyads/reduce.py): 10-Hz block means over valid frames only, the mapped columns in
the design's order, the 30-Hz laugh channels, no non-finite value kept. Synthetic arrays."""
import numpy as np

from engine.dyads import reduce as R


def test_shapes_order_and_valid_only_means():
    T = 90
    fau = np.zeros((T, 24))
    fau[:, R.FAU_INDEX["LipCornerPuller"]] = 1.0
    fau[:3, R.FAU_INDEX["LipCornerPuller"]] = [9.0, 1.0, 1.0]
    valid = np.ones(T, bool)
    valid[0] = False                                  # the 9.0 is invalid and must not enter the mean
    head = np.tile([0.1, -0.2, 0.3], (T, 1))
    gaze = np.tile([0.5, -0.5], (T, 1))
    out = R.reduce(fau, valid[:, None], head, gaze)
    assert out["u10"].shape == (30, 22) and out["hi30"].shape == (T, 3)
    lp = list(out["cols"]).index("LP")
    assert float(out["u10"][0, lp]) == 1.0
    assert list(out["cols"][-5:]) == ["HP", "YAW", "TILT", "gaze0", "gaze1"]
    assert np.allclose(out["u10"][:, -5:].astype(float), [0.1, -0.2, 0.3, 0.5, -0.5], atol=1e-3)
    assert float(out["hi30"][0, 0]) == 0.0            # invalid frame zeroed at 30 Hz


def test_non_finite_values_never_kept():
    fau = np.full((30, 24), np.nan)
    out = R.reduce(fau, np.ones((30, 1)), np.zeros((30, 3)), np.zeros((30, 2)))
    assert np.isfinite(out["u10"].astype(float)).all() and not out["valid10"].any()
