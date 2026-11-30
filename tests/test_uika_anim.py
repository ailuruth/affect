"""UIKA's animation re-implemented (tools/face/uika_anim.py) matches UIKA's own animated positions in the export's
test vectors. The avatar lives outside git (~/affect-models/avatars/her_uika/her); the test is skipped without it."""
from pathlib import Path

import numpy as np
import pytest

from tools.face import uika_anim as A

HER = Path.home() / "affect-models" / "avatars" / "her_uika" / "her"


def test_rodrigues_is_a_rotation():
    R = A.rodrigues(np.array([[0.3, -0.2, 0.1], [0.0, 0.0, 0.0]]))
    np.testing.assert_allclose(R @ R.transpose(0, 2, 1), np.tile(np.eye(3), (2, 1, 1)), atol=1e-7)
    np.testing.assert_allclose(R[1], np.eye(3), atol=1e-7)


@pytest.mark.skipif(not (HER / "testvectors.npz").exists(), reason="the UIKA export is not on this machine")
def test_matches_uika_test_vectors():
    for f, r in A.check(HER).items():
        assert r["max_abs_err_m"] < 1e-5, (f, r)
