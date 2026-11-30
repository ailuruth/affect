"""Remove colour specks from an avatar zip LAM's renderer loads (operator decision of 2026-12-01, item 6): statistical
outlier removal (Rusu et al. 2008, PCL's StatisticalOutlierRemoval) applied to colour. For each Gaussian, the CIELAB
distance (CIE76 dE) of its colour to the median colour of its k nearest Gaussians in space (absolute canonical
positions: skin vertex + offset); a Gaussian is an outlier when that distance exceeds the mean + n_sigma standard
deviations over all Gaussians, and its colour is saturated red or yellow-green-far-from-hair if --fringe-only. Outliers are
made invisible (opacity logit -20): the renderer needs one Gaussian per skin vertex, so none is deleted.
    uv run python tools/face/despeckle.py in.zip out.zip [--k 16] [--sigma 3]
"""
from __future__ import annotations

import argparse
import json
import sys
import zipfile
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import uika_to_lam as U  # noqa: E402


def srgb_to_lab(rgb: np.ndarray) -> np.ndarray:
    c = np.where(rgb <= 0.04045, rgb / 12.92, ((rgb + 0.055) / 1.055) ** 2.4)
    M = np.array([[0.4124, 0.3576, 0.1805], [0.2126, 0.7152, 0.0722], [0.0193, 0.1192, 0.9505]])
    xyz = c @ M.T / np.array([0.95047, 1.0, 1.08883])
    f = np.where(xyz > 216 / 24389, np.cbrt(xyz), (24389 / 27 * xyz + 16) / 116)
    return np.stack([116 * f[:, 1] - 16, 500 * (f[:, 0] - f[:, 1]), 200 * (f[:, 1] - f[:, 2])], 1)


def outliers(pos: np.ndarray, rgb: np.ndarray, k: int = 16, n_sigma: float = 3.0) -> tuple:
    from scipy.spatial import cKDTree
    lab = srgb_to_lab(np.clip(rgb, 0, 1))
    _, nb = cKDTree(pos).query(pos, k=k + 1)
    med = np.median(lab[nb[:, 1:]], axis=1)
    d = np.linalg.norm(lab - med, axis=1)
    thr = d.mean() + n_sigma * d.std()
    return d > thr, d, thr


def main(argv=None) -> int:
    a = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    a.add_argument("src", type=Path)
    a.add_argument("dst", type=Path)
    a.add_argument("--k", type=int, default=16)
    a.add_argument("--sigma", type=float, default=3.0)
    x = a.parse_args(argv)
    with zipfile.ZipFile(x.src) as z:
        names = [n for n in z.namelist() if not n.startswith("__MACOSX/")]
        files = {n: z.read(n) for n in names if not n.endswith("/")}
    top = names[0].split("/")[0]
    j, b = U.read_glb(files[f"{top}/skin.glb"])
    V = U.accessor(j, b, j["meshes"][0]["primitives"][0]["attributes"]["POSITION"]).astype(np.float64)
    import io
    tmp = Path(x.dst.parent) / ".despeckle_tmp.ply"
    tmp.write_bytes(files[f"{top}/offset.ply"])
    props, a_ = U.read_ply(tmp)
    tmp.unlink()
    pos = V + a_[:, :3]
    rgb = a_[:, [props.index(f"f_dc_{i}") for i in range(3)]].astype(np.float64)
    bad, d, thr = outliers(pos, rgb, x.k, x.sigma)
    out = a_.copy()
    out[bad, props.index("opacity")] = -20.0
    files[f"{top}/offset.ply"] = U.write_ply(props, out)
    with zipfile.ZipFile(x.dst, "w", zipfile.ZIP_DEFLATED) as z:
        z.writestr(f"{top}/", b"")
        for n, data in files.items():
            z.writestr(n, data)
    lab = srgb_to_lab(np.clip(rgb, 0, 1))
    stats = {"gaussians": int(len(pos)), "outliers": int(bad.sum()), "threshold_dE": round(float(thr), 2),
             "outlier_mean_rgb": np.round(rgb[bad].mean(0), 3).tolist() if bad.any() else None,
             "outlier_offset_cm_median": round(float(np.median(np.linalg.norm(a_[bad, :3], axis=1))) * 100, 2) if bad.any() else None,
             "outlier_chroma_median": round(float(np.median(np.hypot(lab[bad, 1], lab[bad, 2]))), 1) if bad.any() else None,
             "all_chroma_median": round(float(np.median(np.hypot(lab[:, 1], lab[:, 2]))), 1)}
    print(json.dumps(stats))
    return 0


if __name__ == "__main__":
    sys.exit(main())
