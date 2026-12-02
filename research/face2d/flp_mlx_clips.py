"""Q63, candidate 1b: FasterLivePortrait-MLX (ivanfioravanti/fasterliveportrait-mlx, the Apple MLX port of
warmshao/FasterLivePortrait; configs/mlx_infer.yaml, its MLX runtime weights, a named --mlx-profile). Same source,
same controls and same per-frame path as liveportrait_clips.py (LivePortrait's slider edits for smile and eyebrow,
its eye/lip retargeting networks for blink and jaw, relative yaw, stitching, warping+SPADE, paste-back), so the two
differ only in the runtime. One profile per process (its flags are read at import):
    cd ~/affect-models/face2d/flp_mlx && .venv/bin/python ~/dev/affect/research/face2d/flp_mlx_clips.py \
        --profile quality [--only speech]
Writes assets/screens/face2d/flp_mlx_<profile>/<clip>.mp4 and metrics.json.
"""
from __future__ import annotations

import argparse
import json
import os
import sys
import time
from pathlib import Path

T0 = time.time()
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import measure  # noqa: E402

F = Path.home() / "affect-models" / "face2d" / "flp_mlx"


def main() -> int:
    a = argparse.ArgumentParser()
    a.add_argument("--profile", default="quality")
    a.add_argument("--only", default="")
    x = a.parse_args()
    peak = measure.Peak()
    os.chdir(F)
    sys.path.insert(0, str(F))
    os.environ.setdefault("FLIP_CHECKPOINT_DIR", str(F / "checkpoints"))
    from src.utils.mlx_profiles import apply_mlx_profile
    apply_mlx_profile(x.profile)
    import numpy as np
    from omegaconf import OmegaConf
    from src.pipelines.faster_live_portrait_pipeline import FasterLivePortraitPipeline
    from src.runtime_assets import ensure_runtime_assets
    from src.utils.crop import paste_back_numpy
    from src.utils.utils import calc_eye_close_ratio, calc_lip_close_ratio, get_rotation_matrix
    cfg = OmegaConf.load("configs/mlx_infer.yaml")
    ensure_runtime_assets(cfg)
    cfg.infer_params.flag_pasteback = True
    pipe = FasterLivePortraitPipeline(cfg=cfg, is_animal=False)
    t_loaded = time.time()
    assert pipe.prepare_source(str(measure.ROOT / "assets" / "face-reference" / "front.png"))
    info, lmk, R_s, f_s, x_s, x_c_s, _lip0, _flag, mask, M = pipe.src_infos[0][0]
    img = pipe.src_imgs[0]
    src_eye = round(float(calc_eye_close_ratio(lmk[None]).mean()), 2)
    src_lip = round(float(calc_lip_close_ratio(lmk[None])[0][0]), 2)
    t_ready = time.time()
    ws = pipe.model_dict["warping_spade"]

    def frame(smile=0.0, blink=0.0, brows=0.0, jaw=0.0, yaw=0.0, pout=0.0, timing=None):
        a_ = time.time()
        R_d = get_rotation_matrix(info["pitch"], info["yaw"] + yaw, info["roll"])
        R_new = (R_d @ R_s.transpose(0, 2, 1)) @ R_s
        d = info["exp"].reshape(1, 21, 3) + measure.lp_delta(smile, brows)[None]
        if pout:
            d[0, 19, 0] += 0.09 * pout                               # LivePortrait's "pouting" edit
        x_d = info["scale"] * (x_c_s.reshape(1, 21, 3) @ R_new + d) + info["t"][:, None, :]   # as upstream retargeting
        eye = src_eye * (1.0 - blink)
        lip = src_lip + (0.8 - src_lip) * jaw
        if eye != src_eye:
            x_d = x_d + pipe.retarget_eye(x_s, pipe.calc_combined_eye_ratio([[eye]], lmk)).reshape(1, 21, 3)
        if lip != src_lip:
            x_d = x_d + pipe.retarget_lip(x_s, pipe.calc_combined_lip_ratio([[lip]], lmk)).reshape(1, 21, 3)
        x_d = pipe.stitching(x_s, x_d.astype(np.float32))
        out = ws.predict(f_s, x_s, x_d, return_numpy=True, return_uint8=True)
        out = out[0] if out.ndim == 4 else out
        b_ = time.time()
        full = paste_back_numpy(out, M, img, mask)
        if timing is not None:
            timing.append((b_ - a_, time.time() - a_))
        return full

    frame()
    t_first = time.time()
    tr = measure.tracks()
    out_dir = measure.SCREENS / f"flp_mlx_{x.profile}"
    res = {"method": "FasterLivePortrait-MLX", "profile": x.profile,
           "commit": os.popen(f"git -C {F} rev-parse --short HEAD").read().strip(), "device": "mlx gpu",
           "native_size": [512, 512], "pasted_size": [int(img.shape[1]), int(img.shape[0])],
           "cold_start_s": round(t_loaded - T0, 2), "source_prep_s": round(t_ready - t_loaded, 3),
           "first_frame_s": round(t_first - t_ready, 3), "clips": {}}
    timing = []
    if x.only != "speech":
        for name, c in tr["clips"].items():
            frames = [frame(**{k: c[k][i] for k in ("smile", "blink", "brows", "jaw", "yaw")}, timing=timing)
                      for i in range(len(c["smile"]))]
            measure.write_mp4(frames, out_dir / f"{name}.mp4")
            res["clips"][name] = len(frames)
    sp = tr["speech"]
    nm, A = sp["arkit_names"], np.array(sp["arkit"])
    col = lambda k: A[:, nm.index(k)] if k in nm else np.zeros(len(A))          # noqa: E731
    pout = np.maximum(col("mouthPucker"), col("mouthFunnel"))
    frames = [frame(jaw=float(col("jawOpen")[i]), pout=float(pout[i]), timing=timing) for i in range(len(A))]
    measure.write_mp4(frames, out_dir / "speech.mp4", audio=measure.INPUTS / sp["audio"])
    res["clips"]["speech"] = len(A)
    st = np.array(timing[5:])
    res.update({"frames_timed": len(st), "fps_native_512": round(float(1 / np.median(st[:, 0])), 2),
                "fps_with_paste_back": round(float(1 / np.median(st[:, 1])), 2),
                "frame_ms_p50_p95": [round(float(np.percentile(st[:, 1], q)) * 1000, 1) for q in (50, 95)],
                "peak_gb": peak.stop()})
    (out_dir / "metrics.json").write_text(json.dumps(res, indent=1))
    print(json.dumps(res))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
