"""UIKA's animation of its canonical Gaussians, re-implemented in numpy as the reference for any renderer (operator
decision of 2026-12-01, "the face is built with UIKA", item 5), from the description of UIKA's UVFlameHead.forward
that came with the export (her/avatar.npz):
  x = xyz + expr_dirs . expr                         (per-Gaussian expression directions, [N, 3, 100])
  J = J_rest + J_expr_dirs . expr                    (the 5 FLAME joints: global, neck, jaw, left eye, right eye)
  FLAME linear blend skinning over the joint chain (parents), axis-angle poses (rotation, neck, jaw, eyes), lbs_weights
  then + translation. Rotation, scale, opacity and colour of the Gaussians stay fixed.
It must match UIKA's own animated positions in her/testvectors.npz to float tolerance before any renderer relies on it.
    uv run python -m tools.face.uika_anim ~/affect-models/avatars/her_uika/her
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np


def rodrigues(r: np.ndarray) -> np.ndarray:
    """[K, 3] axis-angle -> [K, 3, 3] rotation matrices (as SMPL / FLAME's batch_rodrigues, with its epsilon)."""
    angle = np.linalg.norm(r + 1e-8, axis=1, keepdims=True)
    axis = r / angle
    c, s = np.cos(angle)[:, :, None], np.sin(angle)[:, :, None]
    x, y, z = axis[:, 0], axis[:, 1], axis[:, 2]
    zeros = np.zeros_like(x)
    K = np.stack([zeros, -z, y, z, zeros, -x, -y, x, zeros], 1).reshape(-1, 3, 3)
    eye = np.eye(3)[None]
    return eye + s * K + (1 - c) * (K @ K)


def rigid_transforms(R: np.ndarray, J: np.ndarray, parents: np.ndarray) -> np.ndarray:
    """[K, 4, 4] skinning transforms A_k (SMPL's batch_rigid_transform: chained, joint location removed)."""
    K = len(parents)
    rel = J.copy()
    rel[1:] = J[1:] - J[parents[1:]]
    T = np.zeros((K, 4, 4))
    T[:, :3, :3], T[:, :3, 3], T[:, 3, 3] = R, rel, 1
    G = np.zeros_like(T)
    G[0] = T[0]
    for k in range(1, K):
        G[k] = G[parents[k]] @ T[k]
    A = G.copy()
    A[:, :3, 3] = G[:, :3, 3] - np.einsum("kij,kj->ki", G[:, :3, :3], J)
    return A


def animate(d, expr, rotation, neck, jaw, eyes, translation, idx=None) -> np.ndarray:
    sel = slice(None) if idx is None else idx
    xyz = d["xyz"][sel].astype(np.float64)
    dirs = d["expr_dirs"][sel].astype(np.float64)
    W = d["lbs_weights"][sel].astype(np.float64)
    e = np.asarray(expr, np.float64).reshape(-1)
    x = xyz + dirs @ e
    J = d["J_rest"].astype(np.float64) + d["J_expr_dirs"].astype(np.float64) @ e
    pose = np.concatenate([np.reshape(rotation, (1, 3)), np.reshape(neck, (1, 3)), np.reshape(jaw, (1, 3)),
                           np.reshape(eyes, (2, 3))], 0).astype(np.float64)
    A = rigid_transforms(rodrigues(pose), J, d["parents"].astype(np.int64))
    Tv = np.einsum("nk,kij->nij", W, A)
    v = np.einsum("nij,nj->ni", Tv[:, :3, :3], x) + Tv[:, :3, 3]
    return v + np.reshape(translation, (1, 3))


def check(folder: Path) -> dict:
    d = np.load(folder / "avatar.npz", allow_pickle=False)
    t = np.load(folder / "testvectors.npz", allow_pickle=False)
    out = {}
    for f in ("f0", "f1", "f2"):
        v = animate(d, t[f"{f}_expr"], t[f"{f}_rotation"], t[f"{f}_neck_pose"], t[f"{f}_jaw_pose"],
                    t[f"{f}_eyes_pose"], t[f"{f}_translation"], idx=t["idx"])
        err = np.abs(v - t[f"{f}_animated"].astype(np.float64))
        out[f] = {"max_abs_err_m": float(err.max()), "p99_abs_err_m": float(np.percentile(err, 99))}
    return out


if __name__ == "__main__":
    print(json.dumps(check(Path(sys.argv[1]).expanduser())))
