"""Save UIKA's canonical Gaussians for the converter (D167). Run inside the UIKA checkout (PYTHONPATH set to it), with
the same overrides as UIKA's own inference command. It uses the release's inferrer exactly as configured (references
through UIKA's own head detection and matting; the checkpoint; FP32) for one forward pass on one frame of the motion,
and writes, in one Gaussian order:
  <out>/cano_xyz.ply     canonical absolute positions (GaussianModel.save_ply, offset2xyz=False, rgb2sh=False)
  <out>/cano_offset.ply  the same Gaussians with xyz = offset from the mean-FLAME surface (offset2xyz=True)
Colours stay RGB (gs_use_rgb: True), the convention LAM's renderer reads.
    PYTHONPATH=$PWD python ../uika_export.py --config configs/infer_uika.yaml \
        inference.image_input=../inputs/selected inference.motion_dir=assets/motion/<seq> inference.output_dir=../out/uika
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import torch


def run() -> int:
    import uika.runners.infer.uika as U
    inf = U.UIKAInferrer()
    c = inf.inf_cfg
    patch = U.infer_encoder_patch_size(str(inf.cfg.model.encoder_type))
    refs = U.load_references(c.image_input, source_size=int(c.source_size), patch_size=patch,
                             matting_weights=c.matting.weights, head_detection_weights=c.head_detection.weights,
                             head_expand_scale=float(c.head_detection.expand_scale),
                             head_confidence_threshold=float(c.head_detection.confidence_threshold),
                             device=inf.device, background_color=1.0)
    motion = U.load_motion_sequence(c.motion_dir, shape_param_dim=int(inf.cfg.model.shape_param_dim),
                                    render_size=int(c.render_size), camera_path=str(c.camera_path), orbit_cfg=c.orbit,
                                    debug_cfg=c.debug, teeth_bs_required=bool(inf.cfg.model.get("teeth_bs_flag", False)),
                                    background_color=1.0)
    x = U._slice_motion_inputs(motion.model_inputs, start=0, end=1, total_frames=motion.num_frames,
                               device=inf.device)
    images = refs.images.unsqueeze(0).to(inf.device, inf.dtype)
    masks = refs.masks.unsqueeze(0).to(inf.device, inf.dtype)
    torch.cuda.reset_peak_memory_stats()
    with torch.no_grad():
        res = inf.model(images, masks, render_c2ws=x["render_c2ws"], render_intrs=x["render_intrs"],
                        render_bg_colors=x["render_bg_colors"], flame_params=x["flame_params"],
                        render_h=int(c.render_size), render_w=int(c.render_size))
    gs = res["cano_gs_lst"][0]
    out = Path(str(c.output_dir)).expanduser()
    out.mkdir(parents=True, exist_ok=True)
    gs.save_ply(str(out / "cano_xyz.ply"), rgb2sh=False, offset2xyz=False)
    gs.save_ply(str(out / "cano_offset.ply"), rgb2sh=False, offset2xyz=True)
    info = {"references": int(refs.images.shape[0]), "gaussians": int(gs.xyz.shape[0]),
            "peak_gpu_gb": round(torch.cuda.max_memory_allocated() / 1e9, 2)}
    (out / "export.json").write_text(json.dumps(info))
    print("UIKA_EXPORT", json.dumps(info))
    return 0


if __name__ == "__main__":
    sys.exit(run())
