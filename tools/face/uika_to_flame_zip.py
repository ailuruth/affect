"""The native UIKA avatar for the live renderer's FLAME mode (operator decision "the face is built with UIKA", item 5;
design in research/build/face-avatar.md, "The native path"). From the export (her/avatar.npz) and a published ARKit
template that shares FLAME's vertex order (the LAM avatar's skin.glb, D170):
- skin.glb: the Gaussians at UIKA's own surface points (xyz - offset), one morph target per ARKit weight:
    D_k = expr_dirs . M[k, :100]                         (path a: UIKA's own expression model only)
    D_k = template_k - (linearised jaw and eye part of M[k])   (path c, --residual: exact to UIKA where its model
                                                               reaches, plus the part it cannot hold; Q52)
  where M is the ARKit-to-FLAME fit (tools/face/arkit_to_flame.py) with its prior set by the stated rule: the smallest
  ridge at which no expression coefficient exceeds 3 (FLAME's coefficients are in standard deviations).
- lbs_weight_20k.json, bone_tree.json, flame_params.json: UIKA's 5-joint skinning (global, neck, jaw, eyes) in the
  renderer's FLAME-mode format (its file names, kept as the renderer reads them).
- offset.ply: as for D170 (offset from the surface point; RGB, opacity logit, log scale, rotation).
And beside the zip, <name>.drive.json for the page: the joints at rest, their shift per ARKit weight
(J_expr_dirs . M[k, :100]) and the jaw and eye rotation per ARKit weight (M[k, 100:109]), so the page computes UIKA's
joint transforms exactly (tools/face/uika_anim.rigid_transforms, ported to web/face_lam.js).
Everything here derives from FLAME 2023 (academic licence): written under ~/affect-models, never into git.
    uv run python -m tools.face.uika_to_flame_zip --out ~/affect-models/avatars/her_uika_flame.zip [--residual]
For her FATE avatar (D180), whose expression basis is FLAME 2020's: the mapping is fitted here on the avatar given,
so it is in that avatar's own basis.
    uv run python -m tools.face.uika_to_flame_zip --avatar <her_fate>/her --out <avatars>/her_fate_flame.zip
With her own mapping (path d, live since D187; tools/face/own_mapping.py writes the npz):
    uv run python -m tools.face.uika_to_flame_zip --avatar <her_fate>/her --mapping <own_mapping.npz> \
        --max-template-residual-mm 15 --out <avatars>/her_fate_flame_d.zip
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

import numpy as np

from engine.boundary.face_map import ARKIT_52
from tools.face import arkit_to_flame as A
from tools.face import uika_to_lam as U

HER = Path.home() / "affect-models" / "avatars" / "her_uika" / "her"
TEMPLATE = Path.home() / "affect-models" / "avatars" / "front.zip"
SD_LIMIT = 3.0


def ridge_by_rule(avatar: Path, template: Path, limit: float = SD_LIMIT) -> tuple:
    """The smallest ridge (log-bisection over 1e-7..1) whose fit keeps every expression coefficient within +-limit."""
    lo, hi = -7.0, 0.0
    best = None
    for _ in range(12):
        mid = (lo + hi) / 2
        M, res = A.fit(avatar, template, ridge=10 ** mid)
        if np.abs(M[:, :100]).max() <= limit:
            hi, best = mid, (10 ** mid, M, res)
        else:
            lo = mid
    if best is None:
        M, res = A.fit(avatar, template, ridge=10 ** hi)
        best = (10 ** hi, M, res)
    return best


def build(out: Path, residual: bool, avatar: Path = HER, template: Path = TEMPLATE,
          max_template_residual_mm: float = 5.0, mapping=None, mapping_source: str | None = None) -> dict:
    """mapping: a given ARKit-to-FLAME matrix [52, 109] (rows in ARKIT_52 order: 100 expression, jaw, two eyes as
    axis-angle) instead of the template fit, e.g. one fitted on the subject's own frames (tools/face/own_mapping.py)."""
    d = np.load(avatar / "avatar.npz", allow_pickle=False)
    if mapping is None:
        ridge, M, res = ridge_by_rule(avatar, template)
    else:
        ridge, M, res = None, np.asarray(mapping, np.float64), None
    E = d["expr_dirs"].astype(np.float64)                 # [N, 3, 100]
    W = d["lbs_weights"].astype(np.float64)
    Jr = d["J_rest"].astype(np.float64)
    names = [n for n in ARKIT_52 if n in A.template_targets(template)]
    T = A.template_targets(template) if residual else None
    tri = d["pix_to_v_idx"].astype(np.int64)
    bary = d["pix_bary"].astype(np.float64)
    bary = bary / bary.sum(1, keepdims=True)
    x = d["xyz"].astype(np.float64)

    def lin_rot(k):                                       # linearised jaw and eye part of M[k] at each Gaussian
        out_ = np.zeros_like(x)
        for c0, joint in ((100, 2), (103, 3), (106, 4)):
            w = M[k, c0:c0 + 3]
            if np.any(w):
                out_ += W[:, joint:joint + 1] * np.cross(w, x - Jr[joint])
        return out_

    def targets(stats):
        rows = []
        for nm in names:
            k = ARKIT_52.index(nm)
            if residual:
                tk = (bary[:, :, None] * T[nm][tri]).sum(1)
                rows.append((nm, tk - lin_rot(k)))
            else:
                rows.append((nm, E @ M[k, :100]))
        return rows

    def extra(stats):
        t = np.array(stats["frame_translation_m"], np.float64)
        J = Jr + t
        tree = {"bones": [{"name": "root", "position": J[0].tolist(), "children": [
            {"name": "neck", "position": J[1].tolist(), "children": [
                {"name": "jaw", "position": J[2].tolist()},
                {"name": "leftEye", "position": J[3].tolist()},
                {"name": "rightEye", "position": J[4].tolist()}]}]}]}
        z3 = [[0.0, 0.0, 0.0]]
        params = {"expr": [[0.0] * len(names)], "rotation": z3, "neck_pose": z3, "jaw_pose": z3,
                  "eyes_pose": [[0.0] * 6]}
        lbs = np.round(W, 6).tolist()
        return {"lbs_weight_20k.json": json.dumps(lbs, separators=(",", ":")),
                "bone_tree.json": json.dumps(tree), "flame_params.json": json.dumps(params)}

    stats = U.convert_topology(template, avatar / "avatar.npz", out, out.stem, targets=targets, extra_files=extra,
                               max_residual_mm=max_template_residual_mm)
    t = np.array(stats["frame_translation_m"], np.float64)
    Jx = d["J_expr_dirs"].astype(np.float64)              # [5, 3, 100]
    drive = {"source": "UIKA export (her/avatar.npz) + ARKit-to-FLAME fit (tools/face/arkit_to_flame.py)",
             "path": mapping_source or ("c (UIKA + template residual)" if residual
                                        else "a (UIKA's own expression model)"),
             "ridge": ridge, "sd_limit": SD_LIMIT, "names": list(ARKIT_52),
             "parents": d["parents"].astype(int).tolist(), "J_rest": (Jr + t).tolist(),
             "J_shift": [(Jx @ M[k, :100]).tolist() for k in range(len(ARKIT_52))],
             "jaw_eyes": [M[k, 100:109].tolist() for k in range(len(ARKIT_52))]}
    side = out.with_suffix(".drive.json")
    side.write_text(json.dumps(drive))
    vals = [v for v in res.values() if v] if res else []
    stats.update({"path": drive["path"], "ridge": ridge, "max_coef": round(float(np.abs(M[:, :100]).max()), 2),
                  "fit_residual_median": round(float(np.median(vals)), 3) if vals else None, "targets": len(names),
                  "drive": str(side)})
    return stats


if __name__ == "__main__":
    a = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    a.add_argument("--out", type=Path, required=True)
    a.add_argument("--residual", action="store_true", help="path (c): add the template part UIKA's model cannot hold")
    a.add_argument("--avatar", type=Path, default=HER,
                   help="the export folder holding avatar.npz and arkit_to_flame.npz (FATE's her/ from fate_export.py)")
    a.add_argument("--max-template-residual-mm", type=float, default=5.0,
                   help="the template-geometry guard; raise it only for an avatar of another identity "
                        "than the template's")
    a.add_argument("--mapping", type=Path,
                   help="path (d): an ARKit-to-FLAME mapping fitted on the subject's own frames "
                        "(tools/face/own_mapping.py's npz) instead of the template fit")
    x = a.parse_args()
    M = np.load(x.mapping.expanduser())["mapping"] if x.mapping else None
    print(json.dumps(build(x.out.expanduser(), x.residual, avatar=x.avatar.expanduser(),
                           max_template_residual_mm=x.max_template_residual_mm, mapping=M,
                           mapping_source="d (the subject's own ARKit-to-FLAME mapping, tools/face/own_mapping.py)"
                           if x.mapping else None)))
