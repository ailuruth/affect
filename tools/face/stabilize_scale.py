"""Constant face scale for her video (operator decision of 2026-12-01: the new reference video zooms, closer for the
first ~12 s, wider after, closer again near the end). metrical-tracker fixes its crop box from the first frame
(bbox_scale 2.5), so a zoom changes how large her face is inside that box; cropping every frame to a constant face
scale cancels the zoom, which also matches the tracker's single fixed camera better than the zoom itself does.
Per frame: the face box from InsightFace's detector (SCRFD, buffalo_l), its centre and height; a centred moving median
then mean over --smooth-s (default 1 s) so turns, expressions and blinks do not jitter the crop, only the zoom and
slow drift pass; missing detections interpolated. Each frame is cropped to a square of --k times the smoothed face
height around the smoothed centre (edges padded by replication) and resized to --size. Writes <out>.mp4 (same fps)
and <out>.json (the face-height track, so the zoom segments can be read off).
    ~/affect-models/runtime/arcface/.venv/bin/python tools/face/stabilize_scale.py --video in.mp4 --out stabilized
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

import numpy as np


def smooth(x: np.ndarray, w: int) -> np.ndarray:
    """Centred moving median, then centred moving mean, both of odd width w (edges: the nearest full window)."""
    w = max(1, w | 1)
    h = w // 2
    p = np.pad(x, h, mode="edge")
    med = np.array([np.median(p[i:i + w]) for i in range(len(x))])
    p = np.pad(med, h, mode="edge")
    return np.convolve(p, np.ones(w) / w, mode="valid")


def main(argv=None) -> int:
    a = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    a.add_argument("--video", type=Path, required=True)
    a.add_argument("--out", type=Path, required=True)
    a.add_argument("--k", type=float, default=3.0, help="crop side = k x the smoothed face height")
    a.add_argument("--size", type=int, default=1024)
    a.add_argument("--smooth-s", type=float, default=1.0)
    a.add_argument("--models", type=Path, default=Path.home() / "affect-models" / "runtime" / "arcface")
    x = a.parse_args(argv)
    import cv2
    from insightface.app import FaceAnalysis
    app = FaceAnalysis(name="buffalo_l", root=str(x.models), allowed_modules=["detection"],
                       providers=["CUDAExecutionProvider", "CPUExecutionProvider"])
    app.prepare(ctx_id=0, det_size=(640, 640))
    cap = cv2.VideoCapture(str(x.video))
    fps = cap.get(cv2.CAP_PROP_FPS) or 25.0
    frames, boxes = [], []
    while True:
        ok, img = cap.read()
        if not ok:
            break
        fs = app.get(img)
        if fs:
            f = max(fs, key=lambda q: (q.bbox[2] - q.bbox[0]) * (q.bbox[3] - q.bbox[1]))
            boxes.append(((f.bbox[0] + f.bbox[2]) / 2, (f.bbox[1] + f.bbox[3]) / 2, f.bbox[3] - f.bbox[1]))
        else:
            boxes.append((np.nan, np.nan, np.nan))
        frames.append(img)
    B = np.array(boxes, float)
    t = np.arange(len(B))
    for j in range(3):                                          # interpolate missed detections
        ok = np.isfinite(B[:, j])
        B[:, j] = np.interp(t, t[ok], B[ok, j])
    w = int(round(x.smooth_s * fps))
    cx, cy, hh = (smooth(B[:, j], w) for j in range(3))
    H, W = frames[0].shape[:2]
    out = x.out.with_suffix(".mp4")
    vw = cv2.VideoWriter(str(out), cv2.VideoWriter_fourcc(*"mp4v"), fps, (x.size, x.size))
    for i, img in enumerate(frames):
        side = x.k * hh[i]
        x0, y0 = int(round(cx[i] - side / 2)), int(round(cy[i] - side / 2))
        s = int(round(side))
        pad = max(0, -x0, -y0, x0 + s - W, y0 + s - H)
        src = cv2.copyMakeBorder(img, pad, pad, pad, pad, cv2.BORDER_REPLICATE) if pad else img
        crop = src[y0 + pad: y0 + pad + s, x0 + pad: x0 + pad + s]
        vw.write(cv2.resize(crop, (x.size, x.size), interpolation=cv2.INTER_AREA))
    vw.release()
    rel = hh / np.median(hh)
    rep = {"video": x.video.name, "frames": len(frames), "fps": fps, "k": x.k, "size": x.size,
           "missed_detections": int(np.isnan(np.array(boxes, float)[:, 2]).sum()),
           "face_height_px_p10_p50_p90": [round(float(v), 1) for v in np.percentile(hh, [10, 50, 90])],
           "zoom_rel_by_second": [round(float(v), 3) for v in rel[:: int(round(fps))]],
           "out": str(out)}
    x.out.with_suffix(".json").write_text(json.dumps(rep, indent=1))
    print(json.dumps({k: v for k, v in rep.items() if k != "zoom_rel_by_second"}))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
