import numpy as np

from tools import omni_inputs as M


def test_stimulus_marks_and_pauses():
    x, marks = M.stimulus(["a", "b"], lambda s: np.ones(M.RATE, np.float32), pause_s=2.0, tail_s=3.0)
    assert marks == [(0.0, 1.0), (3.0, 4.0)]
    assert len(x) == M.RATE * 7
    assert x[int(1.5 * M.RATE)] == 0 and x[int(3.5 * M.RATE)] == 1
