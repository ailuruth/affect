"""θ_end: Wasserstein between would-be and recorded onsets; false starts on his resumptions."""
import numpy as np

from engine.dyads import fit_theta_end as F


def test_evaluate_onsets_and_false_starts():
    es = np.array([0.2, 0.7, 1.2, 1.7])
    traces = [(es, np.array([0.1, 0.6, 0.9, 0.9]), 3.0, False),      # she answers after 3.0 s
              (es, np.array([0.7, 0.8, 0.9, 0.9]), 2.0, True)]       # he resumes after 2.0 s
    w1, fs = F.evaluate(traces, 0.5, 2.2)
    assert abs(w1 - abs(0.7 + 2.2 - 3.0)) < 1e-9 and fs == 0.0       # trigger 0.2 + 2.2 = 2.4 >= 2.0: no false start
    w1, fs = F.evaluate(traces, 0.5, 1.0)
    assert fs == 1.0                                                  # 0.2 + 1.0 < 2.0: he resumes after the send
    w1, _ = F.evaluate(traces, 0.95, 2.2)
    assert abs(w1 - (3.0 + 2.2 - 3.0)) < 1e-9                         # no crossing: trigger at the silence end
