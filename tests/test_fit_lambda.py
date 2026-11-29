"""Λ targets: listener read 0.5-5 s after the utterance end minus the 5 s before its start; half-valid windows only;
the masked channels never move the read."""
import numpy as np

from engine.dyads import fit_lambda as F


def test_target_is_after_minus_before_and_needs_valid_windows():
    T = 300                                                   # 30 s at 10 Hz
    r = np.zeros((T, 3))
    r[150:200] = [0.4, 0.1, 0.0]                              # the listener moves after the utterance
    valid = np.ones(T, bool)
    tr = [{"start": 10.0, "end": 14.0, "transcript": "Um, the bus was late."},
          {"start": 1.0, "end": 2.0, "transcript": "hi"},     # before-window starts before 0 s: skipped
          {"start": 20.0, "end": 21.0, "transcript": "uh"}]   # nothing left after normalising: skipped
    out = F.targets(tr, r, valid)
    assert [t for t, _ in out] == ["the bus was late"]
    assert np.allclose(out[0][1], np.array([0.4, 0.1, 0.0]) * 40 / 45)          # frames 145-190, moving from 150
    valid[146:200] = False
    assert F.targets(tr[:1], r, valid) == []


def test_masked_channels_do_not_move_the_read():
    cols = ["LP", "CR", "BI", "LD", "JO"]
    x = np.zeros((2, 5))
    x[1, :2] = 1.0
    assert np.allclose(F.masked_read(x, cols)[0], F.masked_read(x, cols)[1])
