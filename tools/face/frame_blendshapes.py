"""MediaPipe FaceLandmarker's 52 ARKit blendshapes for every image in a folder: the same model file the page's own-face
tracker loads (~/affect-models/face_landmarker/face_landmarker.task, locked in models.lock), in image mode. Writes an
npz: names [52], bs [N, 52] (zeros where no face), found [N], files [N]. Runs in the ArcFace environment, which has
mediapipe:
    ~/affect-models/runtime/arcface/.venv/bin/python tools/face/frame_blendshapes.py --images DIR --out FILE.npz
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

import numpy as np

MODEL = Path.home() / "affect-models" / "face_landmarker" / "face_landmarker.task"


def main(argv=None) -> int:
    a = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    a.add_argument("--images", type=Path, required=True)
    a.add_argument("--out", type=Path, required=True)
    a.add_argument("--model", type=Path, default=MODEL)
    x = a.parse_args(argv)
    import mediapipe as mp
    from mediapipe.tasks import python as mpt
    from mediapipe.tasks.python import vision
    opts = vision.FaceLandmarkerOptions(base_options=mpt.BaseOptions(model_asset_path=str(x.model)),
                                        output_face_blendshapes=True, num_faces=1,
                                        running_mode=vision.RunningMode.IMAGE)
    files = sorted(p for p in x.images.iterdir() if p.suffix.lower() in (".png", ".jpg", ".jpeg"))
    names, rows, found = None, [], []
    with vision.FaceLandmarker.create_from_options(opts) as det:
        for p in files:
            r = det.detect(mp.Image.create_from_file(str(p)))
            if r.face_blendshapes:
                cats = r.face_blendshapes[0]
                if names is None:
                    names = [c.category_name for c in cats]
                rows.append([c.score for c in cats])
                found.append(True)
            else:
                rows.append(None)
                found.append(False)
    n = len(names)
    bs = np.array([r if r is not None else [0.0] * n for r in rows], np.float32)
    np.savez(x.out, names=np.array(names), bs=bs, found=np.array(found), files=np.array([p.name for p in files]))
    print(json.dumps({"images": len(files), "faces": int(sum(found)), "names": n, "out": str(x.out)}))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
