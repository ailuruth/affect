"""tools/face/video_filter.py's span rule (the ArcFace part runs only where insightface is installed)."""
import numpy as np

from tools.face.video_filter import spans


def test_spans_bridge_short_gaps_and_drop_short_runs():
    ok = np.zeros(100, bool)
    ok[0:30] = True
    ok[33:60] = True          # a 3-frame gap at 25 fps (0.12 s): bridged
    ok[80:90] = True          # 0.4 s: shorter than 1 s, dropped
    assert spans(ok, 25.0, 0.2, 1.0) == [(0, 59)]
    assert spans(np.zeros(10, bool), 25.0, 0.2, 1.0) == []


def test_drift_rule_keeps_low_scoring_profiles_and_drops_an_identity_change():
    from tools.face.video_filter import drift_ok
    rng = np.random.default_rng(0)
    rows = [{"face": True, "yaw": 0.0, "best": 0.9 + 0.01 * rng.standard_normal()} for _ in range(60)]
    rows += [{"face": True, "yaw": 80.0, "best": 0.35 + 0.01 * rng.standard_normal()} for _ in range(30)]  # profile
    rows += [{"face": True, "yaw": 2.0, "best": 0.40} for _ in range(5)]                                 # drift
    rows += [{"face": False}]
    ok = drift_ok(rows, 3.0)
    assert ok[:90].mean() > 0.95 and not ok[90:95].any() and not ok[95]
