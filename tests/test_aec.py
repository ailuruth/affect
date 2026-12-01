"""engine/boundary/aec.LiveAEC on a synthetic echo path: a reverberant 40-ms echo of her speech, the reference placed
on the engine clock as SpeechOut would, frames arriving with jitter. AEC3 must remove most of the echo, and leave a
near-end talker who speaks while she is silent."""
import numpy as np
import pytest

pytest.importorskip("livekit")

from engine.boundary.aec import LiveAEC, RATE


def _speechlike(n, rng, f0=170):
    t = np.arange(n) / RATE
    env = (np.sin(2 * np.pi * 2.5 * t) > -0.2).astype(np.float32) * (0.6 + 0.4 * np.sin(2 * np.pi * 4 * t) ** 2)
    x = sum(np.sin(2 * np.pi * k * f0 * t + rng.uniform(0, 6)) / k for k in range(1, 15))
    return (0.25 * env * x + 0.01 * rng.standard_normal(n)).astype(np.float32)


def test_echo_removed_and_near_end_kept():
    rng = np.random.default_rng(1)
    her = _speechlike(8 * RATE, rng)
    h = np.zeros(int(0.12 * RATE), np.float32)              # 40 ms bulk delay, then a decaying tail
    h[int(0.04 * RATE)] = 0.5
    h[int(0.04 * RATE):] += 0.15 * np.exp(-np.arange(len(h) - int(0.04 * RATE)) / (0.02 * RATE)) * rng.standard_normal(
        len(h) - int(0.04 * RATE))
    t0 = 100.0                                              # her reply starts here on the engine clock
    n_tot = 12 * RATE
    echo = np.zeros(n_tot, np.float32)
    s0 = 2 * RATE                                           # the mic starts 2 s before she speaks
    echo[s0:s0 + len(her) + len(h) - 1] = np.convolve(her, h)[: n_tot - s0]
    near = np.zeros(n_tot, np.float32)
    near[int(10.5 * RATE):int(11.5 * RATE)] = _speechlike(RATE, rng, 120)   # he speaks after she ends
    mic = echo + near + 0.002 * rng.standard_normal(n_tot).astype(np.float32)
    aec = LiveAEC()
    aec.add(1, her, RATE)
    aec.start(1, t0)
    out = []
    t_mic0 = t0 - 2.0
    for i in range(0, n_tot, 320):                          # 20-ms frames, arrival 5-15 ms after capture end
        pcm = (np.clip(mic[i:i + 320], -1, 1) * 32767).astype("<i2").tobytes()
        out.append(aec.process(pcm, t_mic0 + (i + 320) / RATE + rng.uniform(0.005, 0.015)))
    y = np.concatenate(out)

    def db(x):
        return 10 * np.log10(np.mean(x.astype(np.float64) ** 2) + 1e-12)
    a, b = 4 * RATE, 9 * RATE                              # steady state, her speech only
    erle = db(mic[a:b]) - db(y[a:b])
    assert erle > 20, erle
    c, d = int(10.6 * RATE), int(11.4 * RATE)
    assert db(near[c:d]) - db(y[c:d]) < 6                  # his voice, when she is silent, mostly kept


def test_hold_and_release_shift_the_reference():
    a = LiveAEC()
    x = np.ones(2 * RATE, np.float32) * 0.1
    a.add(1, x, RATE)
    a.start(1, 10.0)
    assert np.any(a._reference(10.5 - a.lead + 0.02, 320))
    a.hold(11.0)
    assert not np.any(a._reference(11.2, 320))                  # silent while she is paused
    a.release(12.0)
    assert a.replies[1]["t0"] == 11.0                            # 1 s of pause moves the rest of her reply
    assert np.any(a._reference(12.5 - a.lead, 320))
