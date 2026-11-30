"""Identity likeness of the live avatars to the references (D166 item 4): ArcFace cosine (CSIM, as in avatar papers:
cosine of InsightFace buffalo_l embeddings between a render and a reference). For each reference, the avatar render with
the closest yaw by the detector's own pose estimate is used (renders from tools/face/render_views.py, neutral
expression, yaw within the rig's +-45 degrees). Runs in the ArcFace environment:
    ~/affect-models/runtime/arcface/.venv/bin/python tools/face/likeness_csim.py
PSNR, SSIM and LPIPS need renders matched in camera and expression (tracking on a GPU: training/face_uika run.sh).
"""
from __future__ import annotations

import json
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[2]
REF = ROOT / "assets" / "face-reference"
VIEWS = ROOT / "assets" / "screens" / "views"


def main() -> int:
    import cv2
    from insightface.app import FaceAnalysis
    app = FaceAnalysis(name="buffalo_l", root=str(Path.home() / "affect-models" / "runtime" / "arcface"),
                       providers=["CPUExecutionProvider"])
    app.prepare(ctx_id=-1, det_size=(640, 640))

    def face(path):
        fs = app.get(cv2.imread(str(path)))
        if not fs:
            return None
        f = max(fs, key=lambda x: (x.bbox[2] - x.bbox[0]) * (x.bbox[3] - x.bbox[1]))
        return f.normed_embedding, float(f.pose[1])
    refs = {("clean/" + p.stem): p for p in sorted((REF / "clean").glob("*.png"))
            if not p.stem.endswith(("_alpha", "_full", "_mask"))}
    refs.update({("selected/" + p.stem): p for p in sorted((REF / "selected").glob("*.png"))})
    ref_f = {k: face(p) for k, p in refs.items()}
    out = {}
    for av in sorted(d for d in VIEWS.iterdir() if d.is_dir()):
        renders = [(p.name, face(p)) for p in sorted(av.glob("*.png"))]
        renders = [(n, f) for n, f in renders if f is not None]
        rows = {}
        for k, rf in ref_f.items():
            if rf is None:
                continue
            n, (e, yaw) = min(renders, key=lambda r: abs(r[1][1] - rf[1]))
            rows[k] = {"cos": round(float(np.dot(rf[0], e)), 3), "ref_yaw": round(rf[1], 1), "render_yaw": round(yaw, 1),
                       "render": n}
        clean = [v["cos"] for k, v in rows.items() if k.startswith("clean/")]
        sel = [v["cos"] for k, v in rows.items() if k.startswith("selected/")]
        out[av.name] = {"renders_with_face": len(renders), "REF6_mean": round(float(np.mean(clean)), 3),
                        "selected25_mean": round(float(np.mean(sel)), 3), "per_ref": rows}
    (ROOT / "assets" / "screens" / "likeness_csim.json").write_text(json.dumps(out, indent=1))
    for av, r in out.items():
        print(av, "renders", r["renders_with_face"], "| CSIM mean over REF's 6 views", r["REF6_mean"],
              "| over the 25 selected", r["selected25_mean"])
        for k in sorted(x for x in r["per_ref"] if x.startswith("clean/")):
            v = r["per_ref"][k]
            print(f"   {k:28s} cos {v['cos']:.3f}  ref yaw {v['ref_yaw']:+6.1f}  render yaw {v['render_yaw']:+6.1f}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
