"""The laugh synthesizer (S47): exact silence below the floor and at y = 0 (the M5 done-check), the 5-Hz rhythm
from y_RHY, breath noise from y_BRE alone, frames joined without gaps. Constructed control signals."""
import numpy as np

from engine.output.laugh import LaughSynth


def test_silent_at_zero_and_below_the_floor():
    s = LaughSynth(209.0)
    assert not s.render(np.zeros((30, 3))).any()
    assert not s.render(np.full((30, 3), 0.039)).any()


def test_rhythm_shows_at_five_hertz():
    s = LaughSynth(209.0)
    x = s.render(np.tile([0.3, 0.3, 0.05], (60, 1)))          # 2 s
    env = np.abs(x).reshape(-1, 240).mean(1)                 # 100-Hz envelope
    spec = np.abs(np.fft.rfft(env - env.mean()))
    f = np.fft.rfftfreq(len(env), 0.01)
    band = (f > 1) & (f < 20)
    assert 4.0 <= f[band][np.argmax(spec[band])] <= 6.0


def _cv(x):
    env = np.abs(x).reshape(-1, 240).mean(1)[20:]
    return env.std() / env.mean()


def test_no_rhythm_without_rhy_and_breath_alone_is_noise():
    steady = LaughSynth(209.0).render(np.tile([0.3, 0.0, 0.0], (60, 1)))
    rhythmic = LaughSynth(209.0).render(np.tile([0.3, 0.3, 0.0], (60, 1)))
    assert _cv(steady) < 0.5 * _cv(rhythmic)
    b = LaughSynth(209.0).render(np.tile([0.0, 0.0, 0.3], (30, 1)))
    assert b.any() and np.abs(np.fft.rfft(b))[: int(300 * len(b) / 24000)].max() < np.abs(np.fft.rfft(b)).max()


def test_level_follows_the_input():
    rms = lambda x: float(np.sqrt(np.mean(x[2400:] ** 2)))  # noqa: E731
    lo = rms(LaughSynth(209.0).render(np.tile([0.1, 0.0, 0.0], (30, 1))))
    hi = rms(LaughSynth(209.0).render(np.tile([0.4, 0.0, 0.0], (30, 1))))
    assert 0.05 < hi < 0.2 and 3.0 < hi / lo < 5.0


def test_frame_length_is_one_thirtieth_of_a_second():
    assert len(LaughSynth(209.0, fs=24000).frame(0.2, 0.1, 0.0)) == 800


def test_a_laugh_trajectory_never_clips():
    """Regression (D125): breath noise was normalised through filters it never passes, 400x too loud."""
    t = np.arange(65) / 30
    e = np.clip(np.minimum(t / 0.25, 1), 0, 1) * np.clip(1 - (t - 1.25) / 0.6, 0, 1)
    for peak, rhy, bre in ((0.12, 0.10, 0.03), (0.35, 0.30, 0.08), (0.20, 0.15, 0.25)):
        x = LaughSynth(209.0).render(np.stack([peak * e, rhy * e, bre * e], 1))
        assert np.abs(x).max() < 0.99
