"""tools/echo_check.analyse on a synthetic echo path: known delay, known coupling, words placed in and out of play."""
import numpy as np

from tools import echo_check as E


def test_analyse_recovers_delay_coupling_and_false_words():
    rng = np.random.default_rng(0)
    R = E.RATE
    n = 20 * R
    t0 = 100.0
    ref = np.zeros(n, np.float32)
    plays = []
    for k in range(3):
        a = (6 + 4 * k) * R
        env = 0.5 + 0.5 * np.sin(np.arange(2 * R) / R * 2 * np.pi * 3) ** 2      # syllable-like envelope
        ref[a:a + 2 * R] = 0.3 * env * rng.standard_normal(2 * R)
        plays.append((t0 + a / R, t0 + (a + 2 * R) / R))
    d = int(0.12 * R)
    mic = 1e-3 * rng.standard_normal(n).astype(np.float32)
    mic[d:] += 0.1 * ref[:-d]                                  # -20 dB coupling, 120 ms late
    words = [("hi", plays[1][0] + 0.5), ("noise", t0 + 1.0)]
    r = E.analyse(mic, t0, ref, (t0 + 0.5, t0 + 4.5), plays, words)
    assert abs(r["bulk_delay_s"] - 0.12) <= 0.011
    assert -21.5 <= r["coupling_db_p50"] <= -18.5
    assert r["echo_above_floor_db_p50"] > 20
    assert r["false_barge_ins"] == 1 and r["words_while_she_speaks"] == 1 and r["words_in_quiet"] == 1
