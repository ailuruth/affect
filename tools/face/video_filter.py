"""Frame filtering for her video avatar (D173; the reference since the operator's decision of 2026-12-01 is
assets/face-reference/front.png, the most frontal neutral eyes-open frame of the video's first 3 s): keep only the
spans of the clip that stay the same person.
- Per frame: InsightFace buffalo_l (ArcFace) on the largest face; its cosine to front.png, and the detector's yaw.
- Same person, a rule derived from the clip itself: with one frontal reference a full profile of the same person
  scores low by construction, so no single cosine line can serve. A frame is identity drift when its cosine is more
  than --z robust standard deviations (1.4826 MAD) below the median of the frames in its 15-degree yaw bin (bins with
  fewer than 10 frames use the whole clip's frames within 30 degrees). Fixed lines (0.30-0.56) are reported beside it.
- Spans: maximal runs of kept frames, bridging gaps up to --gap-s (blinks, a missed detection), kept if at least
  --min-s long. Frames outside kept spans are dropped, never repaired.
Writes <out>/report.json (per-frame scores, yaw, the spans, yaw coverage, the sensitivity) and <out>/frames/<index>.png
for kept frames (the tracker's input). Runs in an environment with insightface and opencv:
    python tools/face/video_filter.py --video her.mp4 --ref assets/face-reference --out filtered/
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

import numpy as np

REF_VIEWS = ("front",)
Z_DEFAULT = 3.0


def spans(ok: np.ndarray, fps: float, gap_s: float, min_s: float) -> list:
    """[(first, last)] frame index runs of ok, gaps <= gap_s bridged, runs >= min_s kept."""
    idx = np.flatnonzero(ok)
    if not len(idx):
        return []
    runs, s, prev = [], idx[0], idx[0]
    for i in idx[1:]:
        if (i - prev) / fps > gap_s + 1e-9:
            runs.append((s, prev))
            s = i
        prev = i
    runs.append((s, prev))
    return [(int(a), int(b)) for a, b in runs if (b - a + 1) / fps >= min_s]


def drift_ok(rows: list, z: float) -> np.ndarray:
    """Per frame: a face is detected and its cosine is not more than z robust sd below its yaw bin's median."""
    n = len(rows)
    ok = np.zeros(n, bool)
    yaw = np.array([r.get("yaw", np.nan) for r in rows], float)
    cos = np.array([r.get("best", np.nan) for r in rows], float)
    face = np.isfinite(yaw) & np.isfinite(cos)
    for i in np.flatnonzero(face):
        same = face & (np.abs(np.floor(yaw / 15) - np.floor(yaw[i] / 15)) == 0)
        if same.sum() < 10:
            same = face & (np.abs(yaw - yaw[i]) <= 30)
        c = cos[same]
        med = np.median(c)
        mad = 1.4826 * np.median(np.abs(c - med))
        ok[i] = cos[i] >= med - z * max(mad, 1e-3)
    return ok


def yaw_hist(yaws: list) -> dict:
    h = {}
    for y in yaws:
        k = int(np.floor(y / 15) * 15)
        h[f"{k:+d}..{k + 15:+d}"] = h.get(f"{k:+d}..{k + 15:+d}", 0) + 1
    return dict(sorted(h.items(), key=lambda kv: int(kv[0].split("..")[0])))


def main(argv=None) -> int:
    a = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    a.add_argument("--video", type=Path, required=True)
    a.add_argument("--ref", type=Path, default=Path("assets/face-reference/clean"))
    a.add_argument("--out", type=Path, required=True)
    a.add_argument("--z", type=float, default=Z_DEFAULT)
    a.add_argument("--gap-s", type=float, default=0.2)
    a.add_argument("--min-s", type=float, default=1.0)
    a.add_argument("--models", type=Path, default=Path.home() / "affect-models" / "runtime" / "arcface")
    x = a.parse_args(argv)
    import cv2
    from insightface.app import FaceAnalysis
    app = FaceAnalysis(name="buffalo_l", root=str(x.models), providers=["CUDAExecutionProvider", "CPUExecutionProvider"])
    app.prepare(ctx_id=0, det_size=(640, 640))

    def face(img):
        fs = app.get(img)
        return max(fs, key=lambda f: (f.bbox[2] - f.bbox[0]) * (f.bbox[3] - f.bbox[1])) if fs else None
    ref = {}
    for v in REF_VIEWS:
        p = x.ref / f"{v}.png"
        f = face(cv2.imread(str(p))) if p.exists() else None
        if f is not None:
            ref[v] = f.normed_embedding
    if "front" not in ref:
        raise SystemExit("front.png has no detectable face")
    cap = cv2.VideoCapture(str(x.video))
    fps = cap.get(cv2.CAP_PROP_FPS) or 25.0
    rows, frames = [], []
    while True:
        ok, img = cap.read()
        if not ok:
            break
        f = face(img)
        if f is None:
            rows.append({"face": False})
        else:
            cos = {v: round(float(np.dot(f.normed_embedding, e)), 4) for v, e in ref.items()}
            rows.append({"face": True, "best": max(cos.values()), "front": cos["front"], "yaw": round(float(f.pose[1]), 1),
                         "det": round(float(f.det_score), 3)})
        frames.append(img)
    best = np.array([r.get("best", -1.0) for r in rows])
    ok = drift_ok(rows, x.z)
    kept = spans(ok, fps, x.gap_s, x.min_s)
    out = x.out
    (out / "frames").mkdir(parents=True, exist_ok=True)
    keep_idx = [i for a_, b_ in kept for i in range(a_, b_ + 1)]
    for i in keep_idx:
        cv2.imwrite(str(out / "frames" / f"{i:05d}.png"), frames[i])
    sens = {f"fixed {t}": {"spans": len(s), "kept_s": round(sum(b_ - a_ + 1 for a_, b_ in s) / fps, 2)}
            for t in (0.30, 0.40, 0.50, 0.56) for s in [spans(best >= t, fps, x.gap_s, x.min_s)]}
    sens |= {f"z {z}": {"spans": len(s), "kept_s": round(sum(b_ - a_ + 1 for a_, b_ in s) / fps, 2)}
             for z in (2.0, 3.0, 4.0) for s in [spans(drift_ok(rows, z), fps, x.gap_s, x.min_s)]}
    yaws = [r["yaw"] for i, r in enumerate(rows) if r.get("face") and i in set(keep_idx)]
    rep = {"video": x.video.name, "fps": fps, "frames": len(rows), "faces": int(sum(r["face"] for r in rows)),
           "z": x.z, "rule": "drift = cosine more than z robust sd below its 15-degree yaw bin's median",
           "yaw_coverage_kept_deg_by_bin": yaw_hist([rows[i]["yaw"] for i in keep_idx if rows[i].get("face")]),
           "spans": [{"first": a_, "last": b_, "t0_s": round(a_ / fps, 2), "t1_s": round((b_ + 1) / fps, 2)}
                     for a_, b_ in kept],
           "kept_frames": len(keep_idx), "kept_s": round(len(keep_idx) / fps, 2),
           "kept_yaw_range": [min(yaws), max(yaws)] if yaws else None,
           "best_cosine_p10_p50_p90": [round(float(v), 3) for v in np.percentile(best[best > -1], [10, 50, 90])]
           if (best > -1).any() else None,
           "sensitivity": sens, "per_frame": rows}
    (out / "report.json").write_text(json.dumps(rep, indent=1))
    print(json.dumps({k: v for k, v in rep.items() if k != "per_frame"}))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
