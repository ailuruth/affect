"""tools/face/lhm_layer.py: the similarity alignment recovers a known transform, and only the Gaussians the avatar
lacks are kept (synthetic clouds; the live avatar is not needed)."""
import numpy as np
from scipy.spatial.transform import Rotation as Rot

from tools.face import lhm_layer as L


def test_umeyama_recovers_a_similarity():
    rng = np.random.default_rng(0)
    src = rng.normal(size=(500, 3))
    R = Rot.from_euler("xyz", [5, -8, 3], degrees=True).as_matrix()
    s, R2, t = L.umeyama(src, 1.3 * src @ R.T + np.array([0.1, 1.6, 0.0]))
    assert abs(s - 1.3) < 1e-9 and np.allclose(R2, R) and np.allclose(t, [0.1, 1.6, 0.0])


def test_align_finds_the_head_and_the_extra_part():
    rng = np.random.default_rng(1)
    # the "avatar": a head-sized blob of points with a shoulder band; the "LHM" cloud: the same, smaller, moved,
    # slightly turned, plus a long hair curtain below that the avatar lacks
    head = rng.normal(size=(4000, 3)) * [0.08, 0.11, 0.09] + [0, 1.68, 0]
    shoulders = rng.uniform([-0.2, 1.50, -0.08], [0.2, 1.54, 0.08], size=(1500, 3))
    avatar = np.concatenate([head, shoulders])
    hair = rng.uniform([-0.15, 1.25, -0.10], [0.15, 1.48, -0.06], size=(1000, 3))
    R = Rot.from_euler("y", 4, degrees=True).as_matrix()
    s0, t0 = 0.8, np.array([0.02, -1.0, 0.05])
    world = np.concatenate([avatar, hair])
    lhm = (world - t0) @ R / s0          # inverse of x = s0 R lhm + t0
    s, R2, t, res = L.align(lhm, avatar)
    x = s * lhm @ R2.T + t
    assert np.median(np.linalg.norm(x[: len(avatar)] - avatar, axis=1)) < 0.01, res
    d = L.cKDTree(avatar).query(x)[0]
    kept = d > 0.01
    assert kept[len(avatar):].mean() > 0.8 and kept[: len(avatar)].mean() < 0.05
