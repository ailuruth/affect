"""Her own ARKit-to-FLAME mapping (operator, 2026-12-02): fitted on her video's frames instead of on a template.
Input per frame: MediaPipe's 52 blendshapes (tools/face/frame_blendshapes.py, the page's own model file). Target: the
tracker's FLAME vector of the same frame (tools/face/flame_tracked.py: 100 expression coefficients, jaw and both eyes
as axis-angle). Linear least squares with an intercept (her face at rest is not FLAME's zero; the intercept is dropped,
so ARKit all-zero stays the avatar's canonical face) and a ridge on the weights, chosen by held-out error (every 5th
frame held out). Frames without a detected face are left out. Writes mapping [52, 109] in ARKIT_52 order (tongueOut,
which MediaPipe does not report, maps to 0) and the fit's statistics.
    uv run python -m tools.face.own_mapping --work ~/affect-models/face/her_fate_work --out mapping.npz
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

import numpy as np

from engine.boundary.face_map import ARKIT_52
from tools.face.flame_tracked import frame_vector

SD_LIMIT = 3.0


def fit(A: np.ndarray, Y: np.ndarray, ridge: float) -> tuple:
    """Y ~ b + A W, ridge on W only (centred least squares)."""
    am, ym = A.mean(0), Y.mean(0)
    Ac, Yc = A - am, Y - ym
    W = np.linalg.solve(Ac.T @ Ac + ridge * np.eye(A.shape[1]), Ac.T @ Yc)
    return W, ym - am @ W


def main(argv=None) -> int:
    a = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    a.add_argument("--work", type=Path, required=True, help="the unpacked her_fate_work (INSTA layout + blendshapes)")
    a.add_argument("--subject", default="her")
    a.add_argument("--out", type=Path, required=True)
    x = a.parse_args(argv)
    d = np.load(x.work / "arkit_mediapipe.npz")
    names = list(d["names"])
    flame = x.work / "FateAvatar" / "data" / "insta" / x.subject / "flame"
    cols = [names.index(n) if n in names else None for n in ARKIT_52]
    rows_A, rows_Y = [], []
    for f, ok, bs in zip(d["files"], d["found"], d["bs"]):
        stem = Path(str(f)).stem
        if not ok or not (flame / "exp" / f"{stem}.txt").exists():
            continue
        rows_A.append([bs[c] if c is not None else 0.0 for c in cols])
        rows_Y.append(frame_vector(flame, stem))
    A, Y = np.array(rows_A, np.float64), np.array(rows_Y, np.float64)
    test = np.arange(len(A)) % 5 == 0
    best = None
    for r in 10.0 ** np.arange(-4, 2.5, 0.5):
        W, b = fit(A[~test], Y[~test], r)
        err = float(np.mean((A[test] @ W + b - Y[test]) ** 2))
        if best is None or err < best[1]:
            best = (r, err)
    # FLAME's expression coefficients are in standard deviations: the same rule as the template fit (uika_to_flame_zip
    # SD_LIMIT) applies, the smallest ridge, from the held-out best up, whose weights keep every coefficient within +-3
    # when a single ARKit weight is at 1.0 (rare channels in her video otherwise extrapolate far outside FLAME's range)
    r = best[0]
    W, b = fit(A, Y, r)
    while np.abs(W[:, :100]).max() > SD_LIMIT and r < 1e6:
        r *= 10 ** 0.25
        W, b = fit(A, Y, r)
    Wt, bt = fit(A[~test], Y[~test], r)
    rule_err = float(np.mean((A[test] @ Wt + bt - Y[test]) ** 2))
    pred = A @ W + b
    var = Y.var(0)
    r2 = 1 - ((pred - Y) ** 2).mean(0) / np.where(var > 0, var, 1)
    base = float(np.mean((Y[test] - Y[~test].mean(0)) ** 2))
    stats = {"frames": int(len(A)), "held_out": int(test.sum()), "ridge_held_out_best": best[0],
             "held_out_mse_at_best": round(best[1], 5), "ridge": round(r, 6), "sd_limit": SD_LIMIT,
             "held_out_mse": round(rule_err, 5), "held_out_mse_mean_only": round(base, 5),
             "r2_expr_mean_first10": round(float(r2[:10].mean()), 3),
             "r2_jaw": [round(float(v), 3) for v in r2[100:103]],
             "max_coef": round(float(np.abs(W[:, :100]).max()), 2)}
    np.savez(x.out, mapping=W.astype(np.float64), intercept=b, names=np.array(ARKIT_52),
             stats=json.dumps(stats))
    print(json.dumps(stats))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
