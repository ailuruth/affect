"""q̂ fit: inputs from turn order on a recording; the constrained logistic keeps each input on its direction."""
import numpy as np

from engine.dyads import fit_qhat as F
from engine.routes.gates import basis


def test_conversation_rows_turn_order_and_target():
    a = ("A", [(0.0, 2.0, "hello there"), (5.0, 6.0, "and then")], [6.5])
    b = ("B", [(2.5, 4.0, "hi")], [])
    rows = F.conversation_rows([a, b])
    # (listener, his text, his previous, listener's last, turn_order, laughed)
    assert rows[0] == ("B", "hello there", "", "", 0.0, False)
    assert rows[1] == ("A", "hi", "", "hello there", 1.0, False)
    assert rows[2] == ("B", "and then", "hello there", "hi", 1.0, False)
    a2 = ("A", a[1], [])
    b2 = ("B", b[1], [6.5])
    assert F.conversation_rows([a2, b2])[2][5] is True        # B laughs 0.5 s after A's "and then"


def test_bounded_fit_is_monotone():
    rng = np.random.default_rng(0)
    X = rng.random((4000, 2))
    y = (rng.random(4000) < 1 / (1 + np.exp(-(-2 + 2 * X[:, 0])))).astype(float)
    knots = np.tile(np.linspace(0.05, 0.8, 6), (2, 1))
    Phi = F.design(X, knots)
    bounds = [(None, None)] + [(0, None)] * 7 + [(None, 0)] * 7
    w = F.fit_logistic(Phi, y, bounds)
    beta = w[1:].reshape(2, 7)
    assert (beta[0] >= 0).all() and (beta[1] <= 0).all() and beta[0].sum() > 1.0
    grid = np.linspace(0, 1, 50)
    f0 = (basis(np.c_[grid, grid * 0], knots) * beta).sum((1, 2))
    assert np.all(np.diff(f0) >= -1e-12)


def test_laugh_parameters_of_fit_and_battery_agree():
    """The fit's target (INNATE qhat_target) and the battery's E-laugh instrument (eval/config.py) are kept as two
    definitions (spec §5.0); they must stay equal."""
    from engine.config.innate import ENTRIES
    from eval import config as K
    q = ENTRIES["qhat_target"].value
    assert (q["level"], tuple(q["jaw_band_hz"]), q["jaw_rms_min"], q["refractory_s"]) == (
        K.LAUGH_E_MIN, tuple(K.LAUGH_JAW_HZ), K.LAUGH_JAW_MIN, K.LAUGH_REFRACTORY_S)


def test_transfer_sets_a_socket_timeout():
    from engine.dyads import transfer as T
    assert 0 < T.SOCKET_TIMEOUT_S <= 120
