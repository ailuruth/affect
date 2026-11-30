"""The ARKit-to-FLAME mapping for the UIKA avatar (operator decision of 2026-12-01, item 5): how the engine's 52 ARKit
weights (RenderFrame) become UIKA's FLAME drive (100 expression coefficients, jaw and eye rotations). Derived from
published parts only, and fitted, not hand-set:
  - the targets: the LAM authors' ARKit template (aigc3d/LAM assets/sample_oac/template_file.fbx, baked into an
    exported avatar's skin.glb; its first 5,023 vertices are FLAME's own, D170), evaluated at each UIKA Gaussian's own
    surface point (the export's pix_to_v_idx, pix_bary);
  - the basis: UIKA's per-Gaussian expression directions (expr_dirs) and its FLAME skinning (lbs_weights, J_rest):
    jaw and eye rotations enter linearised, w_ik (omega_k x (x_i - J_k));
  - least squares per ARKit target, with a small ridge on the expression coefficients (1e-6 of the data scale).
The relative residual per target says how well UIKA's model can express it. Writes the mapping (52 x 109: 100
expression, 3 jaw, 3 + 3 eyes; tongueOut is absent from the template and maps to 0) beside the avatar, outside git: it
derives from FLAME 2023 (academic licence). INNATE.lock lists its source and hash.
    uv run python -m tools.face.arkit_to_flame --avatar ~/affect-models/avatars/her_uika/her --template ~/affect-models/avatars/front.zip
"""
from __future__ import annotations

import argparse
import hashlib
import json
import sys
import zipfile
from pathlib import Path

import numpy as np

from engine.boundary.face_map import ARKIT_52
from tools.face import uika_to_lam as U

JAW, LEYE, REYE = 2, 3, 4


def _obj_vertices(p: Path) -> np.ndarray:
    return np.array([ln.split()[1:4] for ln in p.read_text().splitlines() if ln.startswith("v ")], np.float64)


def template_targets(template: Path) -> dict:
    """ARKit target deltas on FLAME's vertex order, from either published template:
    - an exported LAM avatar zip (skin.glb; the LAM authors' template_file.fbx), or
    - a folder holding BEAT2's ARkit_FLAME shapes (bs/Basis.obj, bs/exp/<name>.obj; EMAGE authors, Apache-2.0)."""
    if template.is_dir():
        base = _obj_vertices(template / "bs" / "Basis.obj")
        return {p.stem: _obj_vertices(p) - base for p in sorted((template / "bs" / "exp").glob("*.obj"))}
    with zipfile.ZipFile(template) as z:
        skin = next(n for n in z.namelist() if n.endswith("/skin.glb"))
        j, b = U.read_glb(z.read(skin))
    prim = j["meshes"][0]["primitives"][0]
    names = j["meshes"][0]["extras"]["targetNames"]
    return {n: U.accessor(j, b, t["POSITION"]).astype(np.float64) for n, t in zip(names, prim["targets"])}


def fit(avatar: Path, template: Path, ridge: float = 1e-6) -> tuple:
    d = np.load(avatar / "avatar.npz", allow_pickle=False)
    T = template_targets(template)
    tri, bary = d["pix_to_v_idx"].astype(np.int64), d["pix_bary"].astype(np.float64)
    bary = bary / bary.sum(1, keepdims=True)
    x = d["xyz"].astype(np.float64)
    E = d["expr_dirs"].astype(np.float64)                     # [N, 3, 100]
    W = d["lbs_weights"].astype(np.float64)
    Jr = d["J_rest"].astype(np.float64)
    N = len(x)

    def rot_cols(k):                                          # [3N, 3]: d(x_i)/d(omega_k), linearised
        r = x - Jr[k]
        cols = []
        for a in range(3):
            e = np.zeros(3)
            e[a] = 1
            cols.append((W[:, k:k + 1] * np.cross(e, r)).reshape(-1))
        return np.stack(cols, 1)
    A = np.concatenate([E.reshape(N * 3, 100), rot_cols(JAW), rot_cols(LEYE), rot_cols(REYE)], 1)   # [3N, 109]
    AtA = A.T @ A
    reg = ridge * np.trace(AtA) / AtA.shape[0]
    pen = np.diag(np.r_[np.full(100, reg), np.zeros(9)])
    M = np.zeros((52, 109))
    resid = {}
    for k, name in enumerate(ARKIT_52):
        if name not in T:
            resid[name] = None
            continue
        y = (bary[:, :, None] * T[name][tri]).sum(1).reshape(-1)
        if not np.any(y):
            resid[name] = 0.0
            continue
        c = np.linalg.solve(AtA + pen, A.T @ y)
        M[k] = c
        resid[name] = round(float(np.linalg.norm(A @ c - y) / np.linalg.norm(y)), 3)
    return M, resid


def main(argv=None) -> int:
    a = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    a.add_argument("--avatar", type=Path, required=True)
    a.add_argument("--template", type=Path, required=True)
    x = a.parse_args(argv)
    M, resid = fit(x.avatar.expanduser(), x.template.expanduser())
    out = x.avatar.expanduser() / "arkit_to_flame.npz"
    np.savez(out, M=M.astype(np.float32), arkit=np.array(ARKIT_52), cols=np.array(
        [f"expr{i}" for i in range(100)] + ["jaw_x", "jaw_y", "jaw_z", "leye_x", "leye_y", "leye_z",
                                              "reye_x", "reye_y", "reye_z"]))
    h = hashlib.sha256(out.read_bytes()).hexdigest()
    vals = [v for v in resid.values() if v is not None]
    print(json.dumps({"mapping": str(out), "sha256": h, "targets_fitted": len(vals),
                      "relative_residual_median": round(float(np.median(vals)), 3),
                      "worst": sorted(((v, k) for k, v in resid.items() if v is not None), reverse=True)[:8],
                      "best": sorted((v, k) for k, v in resid.items() if v is not None and v > 0)[:5]}))
    return 0


if __name__ == "__main__":
    sys.exit(main())
