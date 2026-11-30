"""Track one held-out reference view with LAM's own single-image FLAME tracker (VHAP-based) and copy its export, a
NeRF/3DGS-style folder (transforms.json, flame_param/, images/, fg_masks/) that both UIKA (inference.motion_dir with
camera_path=motion) and LAM (prepare_motion_seqs) read as a motion, to <out>. Its images/00000_00.png, matted on white by
the tracker, is the ground truth for PSNR, SSIM, LPIPS and CSIM (D167). Run inside the LAM checkout.
    PYTHONPATH=$PWD python ../lam_track.py --image <view.png> --out <dir>
"""
from __future__ import annotations

import argparse
import os
import shutil
import sys
import tempfile
from pathlib import Path


def main() -> int:
    a = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    a.add_argument("--image", required=True)
    a.add_argument("--out", type=Path, required=True)
    x = a.parse_args()
    from PIL import Image
    from tools.flame_tracking_single_image import FlameTrackingSingleImage
    ft = FlameTrackingSingleImage(output_dir=tempfile.mkdtemp(),
                                  alignment_model_path="./model_zoo/flame_tracking_models/68_keypoints_model.pkl",
                                  vgghead_model_path="./model_zoo/flame_tracking_models/vgghead/vgg_heads_l.trcd",
                                  human_matting_path="./model_zoo/flame_tracking_models/matting/stylematte_synth.pt",
                                  facebox_model_path="./model_zoo/flame_tracking_models/FaceBoxesV2.pth",
                                  detect_iris_landmarks=False)
    raw = os.path.join(tempfile.mkdtemp(), "raw.png")
    Image.open(x.image).convert("RGB").save(raw)
    for step in (ft.preprocess(raw), ft.optimize()):
        if step != 0:
            print("LAM_TRACK_FAILED", x.image)          # reported and dropped by run.sh, never forced (D166 point 2)
            return 3
    rc, src = ft.export()
    if rc != 0:
        print("LAM_TRACK_FAILED", x.image)
        return 3
    if x.out.exists():
        shutil.rmtree(x.out)
    shutil.copytree(src, x.out)
    print("LAM_TRACK", x.out)
    return 0


if __name__ == "__main__":
    sys.exit(main())
