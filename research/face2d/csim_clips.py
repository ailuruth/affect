"""Q63: identity similarity of every clip to front.png, ArcFace CSIM as the avatar papers use it and as D166/D186
measured it (cosine of InsightFace buffalo_l embeddings; the largest detected face per frame). Every 5th frame of each
assets/screens/face2d/<method>/<clip>.mp4; mean and minimum per clip, frames without a face counted. ArcFace env:
    ~/affect-models/runtime/arcface/.venv/bin/python research/face2d/csim_clips.py
Writes assets/screens/face2d/csim.json.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import measure  # noqa: E402


def main() -> int:
    import cv2
    import numpy as np
    from insightface.app import FaceAnalysis
    app = FaceAnalysis(name="buffalo_l", root=str(Path.home() / "affect-models" / "runtime" / "arcface"),
                       providers=["CPUExecutionProvider"])
    app.prepare(ctx_id=-1, det_size=(640, 640))

    def emb(img):
        f = app.get(img)
        if not f:
            return None
        f = max(f, key=lambda x: (x.bbox[2] - x.bbox[0]) * (x.bbox[3] - x.bbox[1]))
        return f.normed_embedding
    ref = emb(cv2.imread(str(measure.ROOT / "assets" / "face-reference" / "front.png")))
    out = {}
    for d in sorted(p for p in measure.SCREENS.iterdir() if p.is_dir() and p.name not in ("inputs", "peek", "compare")):
        for v in sorted(d.glob("*.mp4")):
            cap = cv2.VideoCapture(str(v))
            sims, miss, i = [], 0, 0
            while True:
                ok, fr = cap.read()
                if not ok:
                    break
                if i % 5 == 0:
                    e = emb(fr)
                    if e is None:
                        miss += 1
                    else:
                        sims.append(float(np.dot(e, ref)))
                i += 1
            out.setdefault(d.name, {})[v.stem] = {
                "mean": round(float(np.mean(sims)), 3) if sims else None,
                "min": round(float(np.min(sims)), 3) if sims else None, "frames": len(sims), "no_face": miss}
        print(d.name, json.dumps({k: v["mean"] for k, v in out[d.name].items()}), flush=True)
    (measure.SCREENS / "csim.json").write_text(json.dumps(out, indent=1))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
