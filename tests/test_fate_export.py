"""training/face_fate/fate_export.py's re-implementation of FATE's Gaussian position, on a small synthetic FLAME
(the real checkpoint exists only on the GPU machine)."""
import importlib.util
from pathlib import Path

import numpy as np
import pytest

torch = pytest.importorskip("torch")
spec = importlib.util.spec_from_file_location("fate_export", Path(__file__).resolve().parents[1] / "training" /
                                              "face_fate" / "fate_export.py")
FE = importlib.util.module_from_spec(spec)
spec.loader.exec_module(FE)


def synthetic(seed=0, V=40, F=30, N=200, offset_scale=0.0):
    g = torch.Generator().manual_seed(seed)
    r = lambda *s: torch.randn(*s, generator=g, dtype=torch.float64)
    faces = torch.randint(0, V, (F, 3), generator=g)
    W = torch.rand(V, 5, generator=g, dtype=torch.float64)
    sd = {"flame.v_template": r(V, 3), "delta_vertex": 0.01 * r(V, 3), "flame.shapedirs": 0.01 * r(V, 3, 400),
          "delta_shapedirs": 0.001 * r(V, 3, 400), "flame.posedirs": 0.001 * r(36, V * 3),
          "delta_posedirs": 0.0001 * r(36, V * 3), "flame.J_regressor": torch.softmax(r(5, V), 1),
          "flame.parents": torch.tensor([-1, 0, 1, 1, 1]), "flame.lbs_weights": W / W.sum(1, keepdim=True),
          "faces": faces, "face_index": torch.randint(0, F, (N,), generator=g),
          "bary_coords": torch.softmax(r(N, 3), 1), "_offset": offset_scale * r(N, 1)}
    return FE.Fate(sd, "cpu")


def test_lbs_identity_returns_the_shaped_template():
    m = synthetic()
    I = torch.eye(3, dtype=torch.float64).repeat(5, 1, 1)
    v = m.verts(torch.zeros(100, dtype=torch.float64), I)
    assert torch.allclose(v, m.vt, atol=1e-12)


def test_expression_directions_are_exact_without_the_normal_offset():
    m = synthetic(offset_scale=0.0)
    I = torch.eye(3, dtype=torch.float64).repeat(5, 1, 1)
    z = torch.zeros(100, dtype=torch.float64)
    j = 7
    e = z.clone(); e[j] = 0.5
    xp, _ = m.gaussians(m.verts(e, I)); e[j] = -0.5
    xm, _ = m.gaussians(m.verts(e, I))
    fd = (xp - xm) / 1.0
    analytic = (m.bary[:, :, None] * m.sd[m.faces[m.fi]][..., m.n_shape + j]).sum(1)
    assert torch.allclose(fd, analytic, atol=1e-10)


def test_jaw_rotation_moves_only_jaw_weighted_vertices():
    m = synthetic()
    m.W = torch.zeros_like(m.W); m.W[:, 0] = 1.0; m.W[:3, 0] = 0.0; m.W[:3, 2] = 1.0    # vertices 0-2 on the jaw
    m.pd = torch.zeros_like(m.pd)
    rots = torch.eye(3, dtype=torch.float64).repeat(5, 1, 1)
    rots[2] = FE.rot6d_to_matrix(torch.tensor([1.0, 0, 0, 0, np.cos(0.3), np.sin(0.3)], dtype=torch.float64))
    v = m.verts(torch.zeros(100, dtype=torch.float64), rots)
    assert not torch.allclose(v[:3], m.vt[:3]) and torch.allclose(v[3:], m.vt[3:], atol=1e-12)
