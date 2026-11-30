"""LAM avatar export without the UI (D164): run inside a checkout of github.com/aigc3d/LAM at the commit in setup.sh,
after its own install. It makes the same calls, in the same order, as the release's app_lam.py (launch_gradio_app,
then demo_lam.core_fn with enable_oac_file=True): FLAME tracking on the one input image, one LAM forward pass, and
the authors' ARKit export (Blender with their template_file.fbx). Writes <out>/<name>.zip, the avatar the Mac's page
renders (skin.glb, offset.ply, animation.glb, vertex_order.json).
    PYTHONPATH=$PWD python ../lam_export.py --image ../front.png --out ../export --blender ./thirdparties/blender/blender
(run from inside the LAM checkout, with PYTHONPATH set to it: the release's modules app_lam, lam and tools import from
there; operator's GPU run of 2026-12-01)
Nothing here is new method: every step is the release's own code, called as its UI calls it.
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
    a.add_argument("--out", default="./export")
    a.add_argument("--blender", default="./thirdparties/blender/blender")
    a.add_argument("--motion", default="GEM", help="the release's sample motion used for the forward pass's cameras "
                   "(previews only; at commit 33957364 'GEM' exists and 'nice' does not)")
    args = a.parse_args()
    os.environ.update({"APP_ENABLED": "1",
                       "APP_MODEL_NAME": "./model_zoo/lam_models/releases/lam/lam-20k/step_045500/",
                       "APP_INFER": "./configs/inference/lam-20k-8gpu.yaml", "APP_TYPE": "infer.lam",
                       "NUMBA_THREADING_LAYER": "omp"})
    sys.argv = [sys.argv[0], "--blender_path", args.blender]
    import numpy as np
    import torch
    from PIL import Image
    import app_lam as A
    from lam.runners.infer.head_utils import prepare_motion_seqs, preprocess_image
    from tools.flame_tracking_single_image import FlameTrackingSingleImage
    from tools.generateARKITGLBWithBlender import generate_glb
    import patoolib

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
    Image.open(args.image).convert("RGB").save(raw)
    assert ft.preprocess(raw) == 0, "flametracking preprocess failed"
    assert ft.optimize() == 0, "flametracking optimize failed"
    rc, out_dir = ft.export()
    assert rc == 0, "flametracking export failed"
    image, _, _, shape_param = preprocess_image(os.path.join(out_dir, "images/00000_00.png"),
                                                mask_path=os.path.join(out_dir, "fg_masks/00000_00.png"), intr=None,
                                                pad_ratio=0, bg_color=1., max_tgt_size=None, aspect_standard=1.0,
                                                enlarge_ratio=[1.0, 1.0], render_tgt_size=cfg.source_size, multiply=14,
                                                need_mask=True, get_shape_param=True)
    motion_dir = os.path.join("./assets/sample_motion/export", args.motion, "flame_param")
    src = os.path.join(out_dir, "images/00000_00.png").split("/")[-3]
    seq = prepare_motion_seqs(motion_dir, None, save_root=work, fps=30, bg_color=1., aspect_standard=1.0,
                              enlarge_ratio=[1.0, 1, 0], render_image_res=cfg.render_size, multiply=16,
                              need_mask=cfg.get("motion_img_need_mask", False), vis_motion=False,
                              shape_param=shape_param, test_sample=False, cross_id=False,
                              src_driven=[src, motion_dir.split("/")[-2]])
    seq["flame_params"]["betas"] = shape_param.unsqueeze(0)
    with torch.no_grad():
        res = lam.infer_single_view(image.unsqueeze(0).to("cuda", torch.float32), None, None,
                                    render_c2ws=seq["render_c2ws"].to("cuda"),
                                    render_intrs=seq["render_intrs"].to("cuda"),
                                    render_bg_colors=seq["render_bg_colors"].to("cuda"),
                                    flame_params={k: v.to("cuda") for k, v in seq["flame_params"].items()})
    name = Path(args.image).stem
    oac = Path(args.out) / name
    oac.mkdir(parents=True, exist_ok=True)
    head = lam.renderer.flame_model.save_shaped_mesh(shape_param.unsqueeze(0).cuda(), fd=str(oac))
    res["cano_gs_lst"][0].save_ply(str(oac / "offset.ply"), rgb2sh=False, offset2xyz=True)
    generate_glb(input_mesh=Path(head), template_fbx=Path("./assets/sample_oac/template_file.fbx"),
                 output_glb=oac / "skin.glb", blender_exec=Path(args.blender))
    shutil.copy("./assets/sample_oac/animation.glb", oac / "animation.glb")
    os.remove(head)
    # a preview of the reconstruction from the release's own renderer, for the operator to judge before copying back
    try:
        frames = res["comp_rgb"].detach().cpu().numpy()
        for i in (0, len(frames) // 2):
            f = frames[i].transpose(1, 2, 0) if frames[i].shape[0] == 3 else frames[i]
            Image.fromarray((np.clip(f, 0, 1) * 255).astype(np.uint8)).save(Path(args.out) / f"{name}_preview_{i}.png")
    except (KeyError, AttributeError, ValueError, IndexError) as e:      # previews only; the zip does not depend on them
        print("no preview:", e)
    z = Path(args.out).resolve() / f"{name}.zip"
    if z.exists():
        z.unlink()
    cwd = os.getcwd()
    os.chdir(oac.parent)
    try:
        patoolib.create_archive(archive=str(z), filenames=[name], verbosity=-1, program="zip")
    finally:
        os.chdir(cwd)
    print("avatar:", z)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
