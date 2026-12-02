"""Export a trained FATE avatar (zjwfufu/FateAvatar @ d6fefa7) to the page's avatar format (D173/D174): the same keys
as the UIKA export (her/avatar.npz), so tools/face/uika_to_lam.py (topology mode) and tools/face/uika_to_flame_zip.py
take it unchanged on the Mac.

FATE's Gaussian position, as its code computes it (model/fateavatar.py FateAvatar.inference; flame/FLAME.py
forward_with_delta_blendshape; flame/lbs.py), re-implemented here from the checkpoint's own tensors:
  betas = [0]*300 + expr(100);  pose15 = [I (global; head pose is in the camera), I (neck), jaw, eyes[6:12], eyes[0:6]]
  v = lbs(betas, pose15, v_template + delta_vertex, shapedirs + delta_shapedirs, posedirs + delta_posedirs, ...)
  pos = sum(bary * v[faces[face_index]]);  n = cross(v1 - v0, v2 - v0) (not normalised)
  xyz = pos + n[face_index] * 0.05 * tanh(_offset)
The export, at the canonical (zero expression, zero pose) state:
  xyz, offset (= xyz - pos), rotation (the triangle frame times the local quaternion, wxyz), scaling (activated, with
  the face-scale ratio), opacity (sigmoid), shs = RGB (0.5 + C0 * SH dc), pix_to_v_idx = faces[face_index], pix_bary;
  expr_dirs [N, 3, 100]: d xyz / d expr by central differences (exact for the barycentric part; the normal-offset
  term linearised); lbs_weights [N, 5] = sum(bary * vertex weights); J_rest, J_expr_dirs from FLAME's J_regressor.
Not carried (the page has no route for them, reported by the Mac's check against the test vectors): FATE's pose
correctives (posedirs), the normal offset's nonlinearity, the per-frame triangle rotation and scale of each Gaussian.
Test vectors: FATE's full formula (above, nonlinear, with posedirs) on 3 tracked frames, 4,096 fixed Gaussians.
    python fate_export.py --ckpt <workspace>/checkpoints_fullhead/fullhead.pth --data <insta subject dir> --out her/
"""
from __future__ import annotations

import argparse
import glob
import json
from pathlib import Path

import numpy as np
import torch

C0 = 0.28209479177387814


def rot6d_to_matrix(x: torch.Tensor) -> torch.Tensor:
    """pytorch3d's rotation_6d_to_matrix (Zhou et al.), [..., 6] -> [..., 3, 3]."""
    a1, a2 = x[..., :3], x[..., 3:]
    b1 = torch.nn.functional.normalize(a1, dim=-1)
    b2 = torch.nn.functional.normalize(a2 - (b1 * a2).sum(-1, keepdim=True) * b1, dim=-1)
    return torch.stack((b1, b2, torch.cross(b1, b2, dim=-1)), dim=-2)


def matrix_to_axis_angle(R: torch.Tensor) -> np.ndarray:
    from scipy.spatial.transform import Rotation
    return Rotation.from_matrix(R.detach().cpu().numpy().reshape(-1, 3, 3)).as_rotvec()


def lbs(betas, rots, v_template, shapedirs, posedirs, J_regressor, parents, weights):
    """SMPL/FLAME linear blend skinning with rotation matrices given (rots [5, 3, 3]); returns vertices [V, 3]."""
    v_shaped = v_template + torch.einsum("l,vkl->vk", betas, shapedirs)
    J = J_regressor @ v_shaped
    ident = torch.eye(3, dtype=rots.dtype, device=rots.device)
    pose_feature = (rots[1:] - ident).reshape(-1)
    v_posed = v_shaped + (pose_feature @ posedirs).reshape(-1, 3)
    rel = J.clone()
    rel[1:] = J[1:] - J[parents[1:]]
    T = torch.zeros(len(parents), 4, 4, dtype=rots.dtype, device=rots.device)
    T[:, :3, :3], T[:, :3, 3], T[:, 3, 3] = rots, rel, 1
    G = [T[0]]
    for k in range(1, len(parents)):
        G.append(G[int(parents[k])] @ T[k])
    G = torch.stack(G)
    A = G.clone()
    A[:, :3, 3] = G[:, :3, 3] - torch.einsum("kij,kj->ki", G[:, :3, :3], J)
    Tv = torch.einsum("vk,kij->vij", weights, A)
    return torch.einsum("vij,vj->vi", Tv[:, :3, :3], v_posed) + Tv[:, :3, 3]


class Fate:
    def __init__(self, sd: dict, dev):
        g = lambda k: sd[k].to(dev).double() if torch.is_floating_point(sd[k]) else sd[k].to(dev)
        self.vt = g("flame.v_template") + g("delta_vertex")
        self.sd = g("flame.shapedirs") + g("delta_shapedirs")
        self.pd = g("flame.posedirs") + g("delta_posedirs")
        self.Jr, self.par, self.W = g("flame.J_regressor"), g("flame.parents").long(), g("flame.lbs_weights")
        self.faces, self.fi, self.bary = g("faces").long(), g("face_index").long(), g("bary_coords")
        self.off = g("_offset").reshape(-1)
        self.n_shape = self.sd.shape[-1] - 100

    def verts(self, expr, rots):
        betas = torch.cat([torch.zeros(self.n_shape, dtype=expr.dtype, device=expr.device), expr])
        return lbs(betas, rots, self.vt, self.sd, self.pd, self.Jr, self.par, self.W)

    def gaussians(self, v):
        tri = v[self.faces]                                           # [F, 3, 3]
        n = torch.cross(tri[:, 1] - tri[:, 0], tri[:, 2] - tri[:, 0], dim=-1)
        pos = (self.bary[:, :, None] * tri[self.fi]).sum(1)
        return pos + n[self.fi] * 0.05 * torch.tanh(self.off)[:, None], pos


def main(argv=None) -> int:
    a = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    a.add_argument("--ckpt", type=Path, required=True)
    a.add_argument("--data", type=Path, required=True, help="the INSTA-layout subject (for 3 tracked test frames)")
    a.add_argument("--out", type=Path, required=True)
    x = a.parse_args(argv)
    dev = "cuda" if torch.cuda.is_available() else "cpu"
    sd = torch.load(x.ckpt, map_location="cpu")["model"]
    m = Fate(sd, dev)
    I = torch.eye(3, dtype=torch.float64, device=dev).repeat(5, 1, 1)
    z = torch.zeros(100, dtype=torch.float64, device=dev)
    v0 = m.verts(z, I)
    xyz, pos = m.gaussians(v0)
    # expression directions by central differences at the canonical state
    eps, dirs = 0.5, []
    for j in range(100):
        e = z.clone(); e[j] = eps
        xp, _ = m.gaussians(m.verts(e, I))
        e[j] = -eps
        xm, _ = m.gaussians(m.verts(e, I))
        dirs.append(((xp - xm) / (2 * eps)).float().cpu())
    expr_dirs = torch.stack(dirs, -1).numpy()                         # [N, 3, 100]
    tri_v = m.faces[m.fi]                                             # [N, 3] vertex indices
    W = (m.bary[:, :, None] * m.W[tri_v]).sum(1)
    W = (W / W.sum(1, keepdim=True)).float().cpu().numpy()
    Jr = m.Jr.double()
    J_rest = (Jr @ m.vt).cpu().numpy()                                # joints of the canonical (shaped) template
    J_expr = torch.einsum("jv,vkl->jkl", Jr, m.sd[..., m.n_shape:]).cpu().numpy()
    # appearance at the canonical state, as FATE activates it
    tri = v0[m.faces]
    a0 = torch.nn.functional.normalize(tri[:, 1] - tri[:, 0], dim=-1)
    a1 = torch.nn.functional.normalize(torch.cross(a0, tri[:, 2] - tri[:, 0], dim=-1), dim=-1)
    a2 = -torch.nn.functional.normalize(torch.cross(a1, a0, dim=-1), dim=-1)
    from pytorch3d.transforms import matrix_to_quaternion, quaternion_multiply
    frame = matrix_to_quaternion(torch.stack([a0, a1, a2], -1).float())
    rot = quaternion_multiply(frame[m.fi], torch.nn.functional.normalize(sd["_rotation"].to(dev).float(), dim=-1))
    face_scale = ((tri[:, 1] - tri[:, 0]).norm(dim=-1) + (a2 * (tri[:, 2] - tri[:, 0])).sum(-1).abs()) / 2
    ratio = (face_scale / sd["face_scaling_canonical"].to(dev).double().reshape(-1))[m.fi]
    scaling = torch.exp(sd["_scaling"].to(dev).double() + torch.log(ratio)[:, None])
    out = x.out
    out.mkdir(parents=True, exist_ok=True)
    np.savez(out / "avatar.npz", xyz=xyz.float().cpu().numpy(), offset=(xyz - pos).float().cpu().numpy(),
             rotation=rot.cpu().numpy(), scaling=scaling.float().cpu().numpy(),
             opacity=torch.sigmoid(sd["_opacity"]).float().numpy(),
             shs=np.clip(0.5 + C0 * sd["_features_dc"].reshape(-1, 3).float().numpy(), 0, 1), use_rgb=True,
             expr_dirs=expr_dirs.astype(np.float16), lbs_weights=W, J_rest=J_rest.astype(np.float32),
             J_expr_dirs=J_expr.astype(np.float32), parents=m.par.cpu().numpy(),
             pix_to_v_idx=tri_v.cpu().numpy(), pix_bary=m.bary.float().cpu().numpy(), n_expr=100, teeth_bs=False)
    # test vectors: FATE's full formula on 3 tracked frames (first, middle, last of the training set)
    tf = json.loads((x.data / "transforms_train.json").read_text())["frames"]
    picks = [tf[0], tf[len(tf) // 2], tf[-1]]
    rng = np.random.default_rng(0)
    idx = rng.choice(len(xyz), min(4096, len(xyz)), replace=False)
    tv = {"idx": idx}
    for k, fr in enumerate(picks):
        stem = Path(fr["file_path"]).stem
        rd = lambda d: torch.tensor(np.loadtxt(x.data / "flame" / d / f"{stem}.txt"), dtype=torch.float64, device=dev)
        expr, jaw6, eyes12 = rd("exp")[:100], rd("jaw"), rd("eyes")
        rots = torch.stack([torch.eye(3, dtype=torch.float64, device=dev)] * 2 +
                           [rot6d_to_matrix(jaw6), rot6d_to_matrix(eyes12[6:12]), rot6d_to_matrix(eyes12[0:6])])
        g, _ = m.gaussians(m.verts(expr, rots))
        aa = matrix_to_axis_angle(rots)
        tv.update({f"f{k}_expr": expr.cpu().numpy()[None], f"f{k}_rotation": np.zeros((1, 3)),
               f"f{k}_neck_pose": np.zeros((1, 3)), f"f{k}_jaw_pose": aa[2][None],
               f"f{k}_eyes_pose": np.concatenate([aa[3], aa[4]])[None], f"f{k}_translation": np.zeros((1, 3)),
               f"f{k}_animated": g[idx].float().cpu().numpy(), f"f{k}_source": stem})
    np.savez(out / "testvectors.npz", **tv)
    (out / "meta.json").write_text(json.dumps({"method": "FATE (zjwfufu/FateAvatar @ d6fefa7)", "gaussians": len(xyz),
                                               "flame": "FLAME 2020 (FATE's), 100 expression", "ckpt": x.ckpt.name,
                                               "test_frames": [Path(f["file_path"]).stem for f in picks]}, indent=1))
    print(json.dumps({"gaussians": len(xyz), "out": str(out)}))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
