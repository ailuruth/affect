import importlib.util
from pathlib import Path

import numpy as np

spec = importlib.util.spec_from_file_location("u2l", Path(__file__).resolve().parents[1] / "tools" / "face" / "uika_to_lam.py")
U = importlib.util.module_from_spec(spec)
spec.loader.exec_module(U)


def test_closest_point_regions_on_one_triangle():
    V = np.array([[0.0, 0, 0], [1, 0, 0], [0, 1, 0]])
    F = np.array([[0, 1, 2]])
    P = np.array([[0.2, 0.2, 0.5],      # above the face
                  [-1.0, -1.0, 0.0],    # vertex a region
                  [0.5, -1.0, 0.0],     # edge ab region
                  [2.0, 0.0, 0.0],      # vertex b region
                  [1.0, 1.0, 0.0]])     # edge bc region
    f, bary, d = U.closest_on_triangles(P, V, F)
    q = (bary[:, :, None] * V[F[f]]).sum(1)
    np.testing.assert_allclose(q, [[0.2, 0.2, 0], [0, 0, 0], [0.5, 0, 0], [1, 0, 0], [0.5, 0.5, 0]], atol=1e-12)
    np.testing.assert_allclose(d[0], 0.5)


def test_mix_skin_top4_renormalised():
    F = np.array([[0, 1, 2]])
    J = np.array([[0, 1, 2, 3], [0, 4, 5, 6], [0, 7, 8, 9]], dtype=np.uint8)
    W = np.array([[0.7, 0.1, 0.1, 0.1], [0.4, 0.3, 0.2, 0.1], [0.5, 0.5, 0, 0]])
    j, w = U.mix_skin(J, W, F, np.array([0]), np.array([[1 / 3, 1 / 3, 1 / 3]]))
    assert j[0, 0] == 0 and abs(w.sum() - 1) < 1e-6 and w[0, 0] == w.max()
