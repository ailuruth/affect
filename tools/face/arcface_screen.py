"""Screen the face references by identity (operator answer to Q49 d, D167): every image in assets/face-reference/views/
and the six cleaned REF views, scored against views/front_neutral.png by ArcFace cosine similarity, with the published
InsightFace 'buffalo_l' pack as released (RetinaFace detection and alignment, ArcFace ResNet-50 trained on WebFace600K;
models are for non-commercial research, acceptable for this personal research project, Q49 a). Runs in its own
environment (~/affect-models/runtime/arcface/.venv). Flags: no face found; cosine below median - 3 MAD over the set.
Yaw from the detector's pose estimate is reported, because profile views score lower for pose alone.
Writes assets/face-reference/arcface_screen.json (never in git).
    ~/affect-models/runtime/arcface/.venv/bin/python tools/face/arcface_screen.py
"""
from __future__ import annotations

import json
from pathlib import Path

import numpy as np

REF = Path(__file__).resolve().parents[2] / "assets" / "face-reference"
MODELS = Path.home() / "affect-models" / "runtime" / "arcface"


def main() -> int:
    import cv2
    from insightface.app import FaceAnalysis
    app = FaceAnalysis(name="buffalo_l", root=str(MODELS), providers=["CPUExecutionProvider"])
    app.prepare(ctx_id=-1, det_size=(640, 640))
    files = sorted((REF / "views").glob("*.png")) + sorted(
        p for p in (REF / "clean").glob("*.png") if not p.stem.endswith(("_alpha", "_full", "_mask")))
    emb, info = {}, {}
    for f in files:
        img = cv2.imread(str(f))
        faces = app.get(img)
        key = ("views/" if f.parent.name == "views" else "clean/") + f.stem
        if not faces:
            info[key] = {"face": False}
            continue
        face = max(faces, key=lambda x: (x.bbox[2] - x.bbox[0]) * (x.bbox[3] - x.bbox[1]))
        emb[key] = face.normed_embedding
        pose = getattr(face, "pose", None)
        info[key] = {"face": True, "det_score": round(float(face.det_score), 3),
                     "yaw_deg": None if pose is None else round(float(pose[1]), 1)}
    anchor = emb.get("views/front_neutral")
    if anchor is None:
        raise SystemExit("no face found in views/front_neutral.png")
    cos = {k: float(np.dot(v, anchor)) for k, v in emb.items() if k != "views/front_neutral"}
    vals = np.array(list(cos.values()))
    med, mad = float(np.median(vals)), float(np.median(np.abs(vals - np.median(vals))))
    low = med - 3 * mad
    for k in info:
        if k in cos:
            info[k]["cosine"] = round(cos[k], 3)
            info[k]["outlier"] = cos[k] < low
    out = {"anchor": "views/front_neutral", "median": round(med, 3), "mad": round(mad, 3),
           "outlier_below": round(low, 3), "images": info}
    (REF / "arcface_screen.json").write_text(json.dumps(out, indent=1))
    print(json.dumps({k: v for k, v in out.items() if k != "images"}))
    for k, v in sorted(info.items(), key=lambda kv: kv[1].get("cosine", -1)):
        print(f"{k:34s} cos {v.get('cosine', '-')!s:6s} yaw {v.get('yaw_deg')!s:6s} det {v.get('det_score')!s:5s}"
              f"{'  OUTLIER' if v.get('outlier') else ''}{'  NO FACE' if not v['face'] else ''}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
