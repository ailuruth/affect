"""L_d samples mirror the live features: bins after his utterance end, minus his 20-s pre-mean, until his next
utterance end; session-start bins carry no reader input; ridge from accumulated normal equations."""
import numpy as np

from engine.dyads import fit_ld as F
from engine.routes.learned_t import ListenerDisplay


def test_samples_follow_the_live_features():
    ld = ListenerDisplay()
    T = 600
    lis = np.zeros((T, len(F.FITTED_ROWS)))
    lis[300:340, 0] = 0.5                                     # BI rises 30-34 s
    utts = [(25.0, 29.0, np.array([0.2, 0.1, 0.0]), np.array([0.05, 0, 0])),
            (36.0, 37.0, np.zeros(3), np.zeros(3))]
    rows = F.samples(utts, lis, np.ones(T, bool), T / 10, ld)
    # session start: 10 bins before the first utterance ends at 29 s; then bins of u1 from 29 s until 37 s (4 bins)
    phis = np.stack([r[0] for r in rows])
    assert len(rows) == 10 + 4 + 10
    assert np.allclose(rows[10][1][0], 0.25)                  # 29-31 s: BI 0.5 over 30-31 s, pre-mean 0
    assert phis[10].reshape(2, 10, 7)[0, 0, 1] == 0.2        # his-utterance block, bin 0, reader V
    assert not phis[0].reshape(2, 10, 7)[0].any() and phis[0].reshape(2, 10, 7)[1, 0, 0] == 1.0


def test_normal_equations_recover_a_ridge_fit():
    rng = np.random.default_rng(0)
    X = rng.standard_normal((500, 4))
    Y = X @ np.array([[1.0], [-2.0], [0.0], [0.5]]) + 0.01 * rng.standard_normal((500, 1))
    n = F.Normal(4, 1)
    n.add(list(zip(X, Y)))
    W = n.solve(1e-6)
    assert np.allclose(W[:, 0], [1, -2, 0, 0.5], atol=0.01) and n.mse(W)[0] < 1e-3
