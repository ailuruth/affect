"""Q63, candidate 1: LivePortrait (KwaiVGI/LivePortrait, its Apple Silicon path: PYTORCH_ENABLE_MPS_FALLBACK=1,
requirements_macOS.txt, default inference and crop settings). Source: front.png. Its image-retargeting controls are
used as its app publishes them (src/gradio_pipeline.execute_image_retargeting and the app's slider ranges), with the
source prepared once and each frame computed from the controls, the way a live driver would run it:
  smile -> "smile" slider (0..1.3)            blink -> "target eyes-open ratio" (source ratio .. 0)
  brows -> "eyebrow" slider (-30..30)         jaw   -> "target lip-open ratio" (source ratio .. 0.8)
  yaw   -> "relative yaw" (-25..25 degrees)
  speech: the engine's learned mouth (ARKit-52) -> jawOpen as jaw; max(mouthPucker, mouthFunnel) -> "pouting"
          (0..0.09). LivePortrait takes no audio itself: this mapping is the engine's drive, not the method's.
Run from anywhere:
    ~/affect-models/face2d/LivePortrait/.venv/bin/python research/face2d/liveportrait_clips.py
Writes assets/screens/face2d/liveportrait/<clip>.mp4 (pasted back onto the 1280x704 frame) and metrics.json.
"""
from __future__ import annotations

import json
import os
import sys
import time
from pathlib import Path

T0 = time.time()
os.environ.setdefault("PYTORCH_ENABLE_MPS_FALLBACK", "1")
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import measure  # noqa: E402

LP = Path.home() / "affect-models" / "face2d" / "LivePortrait"
OUT = measure.SCREENS / "liveportrait"


def main() -> int:
    peak = measure.Peak()
    os.chdir(LP)
    sys.path.insert(0, str(LP))
    import numpy as np
    import torch
    from src.config.argument_config import ArgumentConfig
    from src.config.crop_config import CropConfig
    from src.config.inference_config import InferenceConfig
    from src.gradio_pipeline import GradioPipeline
    from src.utils.camera import get_rotation_matrix
    from src.utils.crop import paste_back, prepare_paste_back
    from src.utils.io import load_img_online
    from src.utils.retargeting_utils import calc_eye_close_ratio, calc_lip_close_ratio

    def partial(cls, kw):
        return cls(**{k: v for k, v in kw.items() if hasattr(cls, k)})
    args = ArgumentConfig()
    pipe = GradioPipeline(inference_cfg=partial(InferenceConfig, args.__dict__),
                          crop_cfg=partial(CropConfig, args.__dict__), args=args)
    w = pipe.live_portrait_wrapper
    t_loaded = time.time()

    with torch.no_grad():
        img = load_img_online(str(measure.ROOT / "assets" / "face-reference" / "front.png"), mode="rgb",
                              max_dim=1280, n=2)
        crop = pipe.cropper.crop_source_image(img, pipe.cropper.crop_cfg)
        I_s = w.prepare_source(crop["img_crop_256x256"])
        lmk, M = crop["lmk_crop"], crop["M_c2o"]
        mask = prepare_paste_back(w.inference_cfg.mask_crop, M, dsize=(img.shape[1], img.shape[0]))
        info = w.get_kp_info(I_s)
        f_s, x_s = w.extract_feature_3d(I_s), w.transform_keypoint(info)
        R_s = get_rotation_matrix(info["pitch"], info["yaw"], info["roll"])
        src_eye = round(float(calc_eye_close_ratio(lmk[None]).mean()), 2)
        src_lip = round(float(calc_lip_close_ratio(lmk[None])[0][0]), 2)
    t_ready = time.time()

    @torch.no_grad()
    def frame(smile=0.0, blink=0.0, brows=0.0, jaw=0.0, yaw=0.0, pout=0.0, timing=None):
        a = time.time()
        R_d = get_rotation_matrix(info["pitch"], info["yaw"] + yaw, info["roll"])
        R_new = (R_d @ R_s.permute(0, 2, 1)) @ R_s
        d = info["exp"].clone()
        if smile:
            d = pipe.update_delta_new_smile(1.3 * smile, d)
        if brows:
            d = pipe.update_delta_new_eyebrow(30.0 * brows, d)
        if pout:
            d = pipe.update_delta_new_lip_variation_zero(0.09 * pout, d)
        x_d = info["scale"] * (info["kp"] @ R_new + d) + info["t"]
        eye = src_eye * (1.0 - blink)
        lip = src_lip + (0.8 - src_lip) * jaw
        if eye != src_eye:
            x_d = x_d + w.retarget_eye(x_s, w.calc_combined_eye_ratio([[float(eye)]], lmk))
        if lip != src_lip:
            x_d = x_d + w.retarget_lip(x_s, w.calc_combined_lip_ratio([[float(lip)]], lmk))
        x_d = w.stitching(x_s, x_d)
        out = w.parse_output(w.warp_decode(f_s, x_s, x_d)["out"])[0]          # 512x512 crop (.cpu(): synchronises)
        b = time.time()
        full = paste_back(out, M, img, mask)
        if timing is not None:
            timing.append((b - a, time.time() - a))
        return full

    first = frame()
    t_first = time.time()
    tr = measure.tracks()
    res = {"method": "LivePortrait", "commit": os.popen("git -C %s rev-parse --short HEAD" % LP).read().strip(),
           "device": str(w.device), "native_size": [512, 512], "pasted_size": [int(img.shape[1]), int(img.shape[0])],
           "source_eye_ratio": src_eye, "source_lip_ratio": src_lip,
           "cold_start_s": round(t_loaded - T0, 2), "source_prep_s": round(t_ready - t_loaded, 3),
           "first_frame_s": round(t_first - t_ready, 3), "clips": {}}
    timing = []
    for name, c in tr["clips"].items():
        n = len(c["smile"])
        frames = [frame(**{k: c[k][i] for k in ("smile", "blink", "brows", "jaw", "yaw")}, timing=timing)
                  for i in range(n)]
        measure.write_mp4(frames, OUT / f"{name}.mp4")
        res["clips"][name] = n
    sp = tr["speech"]
    nm = sp["arkit_names"]
    A = np.array(sp["arkit"])
    col = lambda k: A[:, nm.index(k)] if k in nm else np.zeros(len(A))          # noqa: E731
    pout = np.maximum(col("mouthPucker"), col("mouthFunnel"))
    frames = [frame(jaw=float(col("jawOpen")[i]), pout=float(pout[i]), timing=timing) for i in range(len(A))]
    measure.write_mp4(frames, OUT / "speech.mp4", audio=measure.INPUTS / sp["audio"])
    res["clips"]["speech"] = len(A)
    steady = np.array(timing[5:])
    res.update({"frames_timed": len(steady),
                "fps_native_512": round(float(1 / np.median(steady[:, 0])), 2),
                "fps_with_paste_back": round(float(1 / np.median(steady[:, 1])), 2),
                "frame_ms_p50_p95": [round(float(np.percentile(steady[:, 1], q)) * 1000, 1) for q in (50, 95)],
                "peak_gb": peak.stop()})
    (OUT / "metrics.json").write_text(json.dumps(res, indent=1))
    print(json.dumps(res))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
