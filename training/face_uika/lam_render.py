"""Render the current LAM avatar (one-image LAM from front.png, as installed on the Mac) at a tracked view, for the
likeness metrics (D167). Run inside the LAM checkout (PYTHONPATH set to it). Same calls as training/face_lam/lam_export.py
(the release's app_lam path): FLAME tracking of the source image, one LAM forward pass, here with the held-out view's
tracked motion folder (VHAP export: transforms.json and flame_param/) as the render camera and pose. Writes <out>/00000.png.
    PYTHONPATH=$PWD python ../lam_render.py --image ../inputs/front.png --motion <tracked view export> --out <dir>
"""
from __future__ import annotations

import argparse
import os
import sys
import tempfile
from pathlib import Path


def main() -> int:
    a = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    a.add_argument("--image", required=True)
    a.add_argument("--motion", required=True)
    a.add_argument("--out", type=Path, required=True)
    x = a.parse_args()
    os.environ.update({"APP_ENABLED": "1", "APP_MODEL_NAME": "./model_zoo/lam_models/releases/lam/lam-20k/step_045500/",
                       "APP_INFER": "./configs/inference/lam-20k-8gpu.yaml", "APP_TYPE": "infer.lam",
                       "NUMBA_THREADING_LAYER": "omp"})
    sys.argv = [sys.argv[0]]
    import numpy as np
    import torch
    from PIL import Image
    import app_lam as A
    from lam.runners.infer.head_utils import prepare_motion_seqs, preprocess_image
    from tools.flame_tracking_single_image import FlameTrackingSingleImage
    cfg, _ = A.parse_configs()
    lam = A._build_model(cfg).to("cuda").eval()
    ft = FlameTrackingSingleImage(output_dir="output/tracking",
                                  alignment_model_path="./model_zoo/flame_tracking_models/68_keypoints_model.pkl",
                                  vgghead_model_path="./model_zoo/flame_tracking_models/vgghead/vgg_heads_l.trcd",
                                  human_matting_path="./model_zoo/flame_tracking_models/matting/stylematte_synth.pt",
                                  facebox_model_path="./model_zoo/flame_tracking_models/FaceBoxesV2.pth",
                                  detect_iris_landmarks=False)
    work = tempfile.mkdtemp()
    raw = os.path.join(work, "raw.png")
    Image.open(x.image).convert("RGB").save(raw)
    assert ft.preprocess(raw) == 0 and ft.optimize() == 0
    rc, src = ft.export()
    assert rc == 0
    image, _, _, shape = preprocess_image(os.path.join(src, "images/00000_00.png"),
                                          mask_path=os.path.join(src, "fg_masks/00000_00.png"), intr=None, pad_ratio=0,
                                          bg_color=1., max_tgt_size=None, aspect_standard=1.0, enlarge_ratio=[1.0, 1.0],
                                          render_tgt_size=cfg.source_size, multiply=14, need_mask=True,
                                          get_shape_param=True)
    mdir = os.path.join(x.motion, "flame_param")
    seq = prepare_motion_seqs(mdir, None, save_root=work, fps=30, bg_color=1., aspect_standard=1.0,
                              enlarge_ratio=[1.0, 1, 0], render_image_res=cfg.render_size, multiply=16, need_mask=False,
                              vis_motion=False, shape_param=shape, test_sample=False, cross_id=False,
                              src_driven=[src.split("/")[-1], mdir.split("/")[-2]])
    seq["flame_params"]["betas"] = shape.unsqueeze(0)
    with torch.no_grad():
        res = lam.infer_single_view(image.unsqueeze(0).to("cuda", torch.float32), None, None,
                                    render_c2ws=seq["render_c2ws"].to("cuda"), render_intrs=seq["render_intrs"].to("cuda"),
                                    render_bg_colors=seq["render_bg_colors"].to("cuda"),
                                    flame_params={k: v.to("cuda") for k, v in seq["flame_params"].items()})
    f = res["comp_rgb"][0].detach().cpu().numpy()
    f = f.transpose(1, 2, 0) if f.shape[0] == 3 else f
    x.out.mkdir(parents=True, exist_ok=True)
    Image.fromarray((np.clip(f, 0, 1) * 255).astype(np.uint8)).save(x.out / "00000.png")
    print("LAM_RENDER", x.out / "00000.png")
    return 0


if __name__ == "__main__":
    sys.exit(main())
