"""engine/boundary/backchannel: her timeline's bot-state vector, and the detector's streaming contract (A17-checked
model, 2 frames per 40-ms chunk, probabilities in [0, 1], deterministic from zero state)."""
import numpy as np
import pytest

from engine.boundary.backchannel import MODEL, BackchannelDetector, HerTimeline

FS = 24000


def _reply(seconds, pause_at=None):
    t = np.arange(int(seconds * FS)) / FS
    x = 0.2 * np.sin(2 * np.pi * 200 * t).astype(np.float32)
    if pause_at is not None:
        x[int(pause_at * FS):int((pause_at + 0.3) * FS)] = 0
    return x


def test_timeline_state():
    tl = HerTimeline()
    tl.add(1, _reply(3.0, pause_at=1.0), FS)
    tl.add(2, _reply(2.0), FS)
    tl.start(1, 100.0)
    tl.start(2, 104.0)
    assert tl.replies[1]["pauses"] and abs(tl.replies[1]["pauses"][0][0] - 1.0) < 0.03
    v = tl.state(100.5)
    assert v[0] == 1 and abs(v[1] - 0.1) < 1e-6 and abs(v[2] - 0.1) < 1e-6 and v[3] == 1.0
    v = tl.state(101.15)                                          # inside her pause
    assert v[2] == 0.0
    v = tl.state(102.0)                                           # 0.7 s after the pause ended
    assert abs(v[2] - 0.7 / 5) < 0.02
    v = tl.state(103.5)                                           # she stopped at 103.0
    assert v[0] == 0 and abs(v[3] - 0.1) < 1e-6
    v = tl.state(104.5)                                           # second reply: 1 s since the first ended
    assert v[0] == 1 and abs(v[3] - 0.2) < 1e-6
    assert np.all(tl.state(50.0)[[1, 2, 3]] == 1.0)


@pytest.mark.skipif(not MODEL.exists(), reason="model not downloaded")
def test_detector_stream():
    rng = np.random.default_rng(0)
    x = (0.05 * rng.standard_normal(16000 * 2)).astype(np.float32)
    tl = HerTimeline()
    d1, d2 = BackchannelDetector(), BackchannelDetector()
    r1 = d1.feed(x, 10.0, tl)
    r2 = d2.feed(x[:5000], 10.0 - (len(x) - 5000) / 16000, tl) + d2.feed(x[5000:], 10.0, tl)
    assert len(r1) == len(r2) == 2 * (len(x) // 640)
    assert all(0 <= r["p_floor"] <= 1 and 0 <= r["p_backchannel"] <= 1 for _, r in r1)
    assert np.allclose([r["p_floor"] for _, r in r1], [r["p_floor"] for _, r in r2], atol=1e-5)
    assert abs(r1[-1][0] - 10.0) < 1e-6
