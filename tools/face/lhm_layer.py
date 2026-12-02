"""Her long hair (Q53 option b): add what LHM++ reconstructs below her head to the live avatar zip.
Input: LHM++'s canonical T-pose Gaussians as a standard 3DGS .ply (training/face_lhm run.sh), and a LAM-format avatar
zip (written for D170's her_uika_lam.zip, since removed; the live face is FLAME mode, D187). Steps:
  1. align LHM++'s cloud to the avatar's Gaussians: a coarse start (both are y-up and face +z; LHM++'s top part is
     scaled and moved onto the avatar's extent), then a trimmed similarity ICP (Umeyama) on the avatar's head;
  2. keep LHM++'s Gaussians the avatar lacks: farther than --keep-mm from every avatar Gaussian (the long hair below
     the shoulders, the shoulders, the top of the T-shirt), and below the avatar's eye line (never a second face);
  3. append them to the zip as Gaussians on their own vertices (offset 0, no expression motion), skinned as the
     nearest avatar Gaussian is, so they turn with her as the neck and shoulders already do.
Colours: 3DGS stores degree-0 spherical harmonics; LAM's offset.ply stores RGB in [0, 1]: rgb = 0.5 + C0 * f_dc.
    uv run python -m tools.face.lhm_layer --lhm her_lhm_tpose.ply --avatar <a LAM-format avatar zip> \
        --out assets/uika_her/her_uika_lhm.zip
"""
from __future__ import annotations

import argparse
import json
import zipfile
from pathlib import Path

import numpy as np
from scipy.spatial import cKDTree
from scipy.spatial.transform import Rotation as Rot

from tools.face import uika_to_lam as U

C0 = 0.28209479177387814


def read_gs_ply(path: Path) -> dict:
    props, a = U.read_ply(path)
    col = {p: i for i, p in enumerate(props)}
    g = lambda *names: np.stack([a[:, col[n]] for n in names], 1).astype(np.float64)
    return {"xyz": g("x", "y", "z"), "rgb": np.clip(0.5 + C0 * g("f_dc_0", "f_dc_1", "f_dc_2"), 0, 1),
            "opacity": g("opacity")[:, 0], "scale": g("scale_0", "scale_1", "scale_2"),
            "rot": g("rot_0", "rot_1", "rot_2", "rot_3")}


def umeyama(src: np.ndarray, dst: np.ndarray) -> tuple:
    """Similarity (s, R, t) minimising |s R src + t - dst|^2 (Umeyama 1991)."""
    ms, md = src.mean(0), dst.mean(0)
    xs, xd = src - ms, dst - md
    U_, S, Vt = np.linalg.svd(xd.T @ xs / len(src))
    D = np.eye(3)
    if np.linalg.det(U_) * np.linalg.det(Vt) < 0:
        D[2, 2] = -1
    R = U_ @ D @ Vt
    s = np.trace(np.diag(S) @ D) / xs.var(0).sum()
    return s, R, md - s * R @ ms


def align(lhm: np.ndarray, avatar: np.ndarray, iters: int = 40, trim: float = 0.7) -> tuple:
    """(s, R, t, residual_mm) taking LHM++ points onto the avatar's. The avatar is the head and shoulders; LHM++'s
    part of the same height (from its top down) is matched to it."""
    h_av = np.percentile(avatar[:, 1], 99.5) - np.percentile(avatar[:, 1], 0.5)
    top = np.percentile(lhm[:, 1], 99.5)
    # coarse: LHM++'s top region, about twice the avatar's height, scaled by the head's width, moved onto it
    region = lhm[lhm[:, 1] > top - 2.0 * h_av]
    w_av = np.percentile(avatar[:, 0], 99) - np.percentile(avatar[:, 0], 1)
    head = region[region[:, 1] > top - 0.6 * h_av]
    w_l = np.percentile(head[:, 0], 99) - np.percentile(head[:, 0], 1)
    s = w_av / max(w_l, 1e-6)
    R = np.eye(3)
    t = np.array([np.median(avatar[:, 0]), np.percentile(avatar[:, 1], 99.5), np.median(avatar[:, 2])]) - \
        s * np.array([np.median(head[:, 0]), top, np.median(head[:, 2])])
    tree = cKDTree(avatar)
    for _ in range(iters):
        p = s * region @ R.T + t
        d, j = tree.query(p)
        keep = d <= np.quantile(d, trim)
        s, R, t = umeyama(region[keep], avatar[j[keep]])
    d, _ = tree.query(s * region @ R.T + t)
    return s, R, t, float(np.median(np.sort(d)[: int(trim * len(d))]) * 1000)


def append_layer(zip_in: Path, zip_out: Path, add: dict) -> dict:
    """Append Gaussians (avatar frame: xyz, rgb, opacity logit, log scale, rot) to a LAM-format avatar zip."""
    with zipfile.ZipFile(zip_in) as z:
        names = [n for n in z.namelist() if not n.startswith("__MACOSX/")]
        top = names[0].split("/", 1)[0]
        files = {n: z.read(n) for n in names if not n.endswith("/")}
    skin_n = next(n for n in files if n.endswith("/skin.glb"))
    ply_n = next(n for n in files if n.endswith("/offset.ply"))
    j, binary = U.read_glb(files[skin_n])
    prim = j["meshes"][0]["primitives"][0]
    V = U.accessor(j, binary, prim["attributes"]["POSITION"]).astype(np.float64)
    J = U.accessor(j, binary, prim["attributes"]["JOINTS_0"])
    W = U.accessor(j, binary, prim["attributes"]["WEIGHTS_0"]).astype(np.float32)
    T = [U.accessor(j, binary, tt["POSITION"]).astype(np.float32) for tt in prim["targets"]]
    props, ply = _ply_from_bytes(files[ply_n])
    n0, m = len(V), len(add["xyz"])
    gauss = V + ply[:, :3]
    _, nn = cKDTree(gauss).query(add["xyz"])
    V2 = np.concatenate([V, add["xyz"]]).astype(np.float32)
    J2 = np.concatenate([J, J[nn]])
    W2 = np.concatenate([W, W[nn]])
    jj = json.loads(json.dumps(j))
    b = U.Builder(jj, bytearray(binary))
    n = n0 + m
    idx = np.repeat(np.arange(n, dtype=np.uint32), 3)
    new = {"attributes": {"POSITION": b.accessor(V2, 5126, "VEC3", 34962, minmax=True),
                          "JOINTS_0": b.accessor(J2, {np.uint8: 5121, np.uint16: 5123}[J2.dtype.type], "VEC4", 34962),
                          "WEIGHTS_0": b.accessor(W2, 5126, "VEC4", 34962)},
           "indices": b.accessor(idx if n > 65535 else idx.astype(np.uint16), 5125 if n > 65535 else 5123,
                                 "SCALAR", 34963),
           "targets": [{"POSITION": b.sparse_vec3(np.concatenate([tt, np.zeros((m, 3), np.float32)]))} for tt in T]}
    if "material" in prim:
        new["material"] = prim["material"]
    jj["meshes"][0]["primitives"] = [new]
    jj["buffers"][0]["byteLength"] = len(b.bin)
    rows = np.zeros((m, len(props)), np.float32)
    col = {p: i for i, p in enumerate(props)}
    for k, key in enumerate(("f_dc_0", "f_dc_1", "f_dc_2")):
        rows[:, col[key]] = add["rgb"][:, k]
    rows[:, col["opacity"]] = add["opacity"]
    for k in range(3):
        rows[:, col[f"scale_{k}"]] = add["scale"][:, k]
    for k in range(4):
        rows[:, col[f"rot_{k}"]] = add["rot"][:, k]
    files[skin_n] = U.write_glb(jj, b.bin)
    files[ply_n] = U.write_ply(props, np.concatenate([ply, rows]))
    files[f"{top}/vertex_order.json"] = json.dumps(list(range(n))).encode()
    with zipfile.ZipFile(zip_out, "w", zipfile.ZIP_DEFLATED) as z:
        z.writestr(f"{top}/", b"")
        for k, v in files.items():
            z.writestr(k, v)
    return {"gaussians_before": n0, "added": m, "zip_mb": round(zip_out.stat().st_size / 1e6, 2)}


def _ply_from_bytes(b: bytes) -> tuple:
    h = b[: b.index(b"end_header\n") + 11].decode()
    n = int([ln for ln in h.splitlines() if ln.startswith("element vertex")][0].split()[-1])
    props = [ln.split()[-1] for ln in h.splitlines() if ln.startswith("property")]
    return props, np.frombuffer(b[len(h):], dtype="<f4")[: n * len(props)].reshape(n, len(props)).copy()


def avatar_gaussians(zip_path: Path) -> np.ndarray:
    with zipfile.ZipFile(zip_path) as z:
        names = z.namelist()
        j, b = U.read_glb(z.read(next(n for n in names if n.endswith("/skin.glb"))))
        _, ply = _ply_from_bytes(z.read(next(n for n in names if n.endswith("/offset.ply"))))
    V = U.accessor(j, b, j["meshes"][0]["primitives"][0]["attributes"]["POSITION"]).astype(np.float64)
    return V + ply[:, :3]


def build(lhm_ply: Path, avatar_zip: Path, out_zip: Path, keep_mm: float = 10.0) -> dict:
    g = read_gs_ply(lhm_ply)
    av = avatar_gaussians(avatar_zip)
    s, R, t, res = align(g["xyz"], av)
    x = s * g["xyz"] @ R.T + t
    d, _ = cKDTree(av).query(x)
    eye_line = np.percentile(av[:, 1], 70)            # the upper part of the avatar's extent: her eyes and above
    keep = (d > keep_mm / 1000) & (x[:, 1] < eye_line)
    # a similarity rotates each Gaussian's orientation by R and scales its extent by s
    rq = g["rot"][keep] / np.linalg.norm(g["rot"][keep], axis=1, keepdims=True)
    rot = (Rot.from_matrix(R) * Rot.from_quat(rq[:, [1, 2, 3, 0]])).as_quat()[:, [3, 0, 1, 2]]
    add = {"xyz": x[keep], "rgb": g["rgb"][keep], "opacity": g["opacity"][keep],
           "scale": g["scale"][keep] + np.log(s), "rot": rot}
    out = append_layer(avatar_zip, out_zip, add)
    out.update({"lhm_gaussians": int(len(x)), "scale": round(float(s), 4),
                "rotation_deg": round(float(np.degrees(np.arccos(np.clip((np.trace(R) - 1) / 2, -1, 1)))), 2),
                "align_residual_mm_p50_trimmed": round(res, 2), "keep_mm": keep_mm})
    return out


if __name__ == "__main__":
    a = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    a.add_argument("--lhm", type=Path, required=True)
    a.add_argument("--avatar", type=Path, required=True)
    a.add_argument("--out", type=Path, required=True)
    a.add_argument("--keep-mm", type=float, default=10.0)
    x = a.parse_args()
    print(json.dumps(build(x.lhm, x.avatar.expanduser(), x.out, x.keep_mm)))
