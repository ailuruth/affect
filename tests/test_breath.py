"""The breathing estimator (engine/boundary/breath.py) on constructed signals: mechanics only, never evidence about
breathing (check 6 measures it on the operator at his own scale)."""
import numpy as np
from scipy.signal import butter, sosfilt

from engine.boundary import breath

RATE = 16000


def _noise(n, lo, hi, rng):
    sos = butter(4, [lo, hi], btype="band", fs=RATE, output="sos")
    return sosfilt(sos, rng.standard_normal(n))


def synthetic(per_min, seconds, holds=(), seed=0):
    """Inhale and exhale as noise bursts of equal breath-band energy (so the band envelope repeats twice per breath);
    the inhale carries extra 2-6 kHz energy. `holds`: (start_s, length_s) of no breathing."""
    rng = np.random.default_rng(seed)
    n = int(seconds * RATE)
    t = np.arange(n) / RATE
    period = 60.0 / per_min
    phase = (t % period) / period
    low, high = _noise(n, 200, 1800, rng), _noise(n, 2500, 5500, rng)
    inhale = (phase < 0.4) * np.sin(np.pi * np.clip(phase / 0.4, 0, 1)) ** 2
    exhale = ((phase >= 0.5) & (phase < 0.9)) * np.sin(np.pi * np.clip((phase - 0.5) / 0.4, 0, 1)) ** 2
    x = 0.05 * (inhale + exhale) * low + 0.05 * inhale * high + 0.002 * rng.standard_normal(n)
    for a, length in holds:
        x[int(a * RATE): int((a + length) * RATE)] = 0.002 * rng.standard_normal(int(length * RATE))
    return x


def test_rate_within_one_per_minute_at_the_paced_rates():
    for per_min in (6.0, 12.0):
        est = breath.estimate(synthetic(per_min, 120.0), RATE)
        r = np.array(est["rate_per_min"])[np.array(est["t"]) >= 30.0]
        assert np.median(np.abs(r - per_min)) <= 1.0, (per_min, np.median(r))


def test_without_the_tilt_cue_the_envelope_rate_is_doubled():
    """The doubling rests on the inhale tilt: with the high band removed, the estimate is twice the breath rate
    (the stated limit of an energy-only estimate)."""
    x = synthetic(6.0, 120.0)
    sos = butter(8, 2000, btype="low", fs=RATE, output="sos")
    est = breath.estimate(sosfilt(sos, x), RATE)
    r = np.array(est["rate_per_min"])[np.array(est["t"]) >= 30.0]
    assert abs(np.median(r) - 12.0) <= 1.0


def test_holds_are_flagged_and_normal_breathing_is_not():
    holds = [(20.0 + 35.0 * i, 15.0) for i in range(4)]
    est = breath.estimate(synthetic(12.0, 160.0, holds), RATE)
    t, h = np.array(est["t"]), np.array(est["hold"])
    for a, length in holds:
        assert h[(t >= a) & (t < a + length)].any()
    assert not h[(t >= 12.0) & (t < 20.0)].any()


def test_feature_shape_and_trailing_only():
    x = synthetic(12.0, 60.0)
    full = breath.estimate(x, RATE)
    part = breath.estimate(x[: 40 * RATE], RATE)
    k = len(part["t"])
    assert np.allclose(full["rate_per_min"][:k], part["rate_per_min"], equal_nan=True)   # no look-ahead
    assert breath.feature(full).shape == (len(full["t"]), 2)
