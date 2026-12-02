"""Q63, candidate 3: MuseTalk 1.5 (TMElyralab/MuseTalk, scripts/realtime_inference.py as published, --version v15,
its v1.5 UNet, sd-vae, whisper-tiny, DWPose; batch size 20, fps 25, parsing mode jaw, extra margin 10). The script
runs unchanged except: its device line ("cuda if available else cpu") says "mps", and each generated frame is
time-stamped. Its avatar preparation (face boxes with DWPose + S3FD, latents, masks) stays on its own device choice
(CPU here) and runs once per avatar. Base video: the calmest 8 s of her video (inputs/base_calm_8s.mp4, frames
381-572 of avatar_54s_reference.mp4 by MediaPipe activity), audio: the 10-s Ming clip.
MuseTalk has no expression, gaze or pose controls (lip inpainting over the base video), so it makes the speech clip
only. Run from anywhere:
    ~/affect-models/face2d/MuseTalk/.venv/bin/python research/face2d/musetalk_clips.py
Writes assets/screens/face2d/musetalk/speech.mp4 and metrics.json.
"""
from __future__ import annotations

import json
import os
import shutil
import sys
import time
from pathlib import Path

T0 = time.time()
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import measure  # noqa: E402

M = Path.home() / "affect-models" / "face2d" / "MuseTalk"
OUT = measure.SCREENS / "musetalk"
STAMPS: list = []


def main() -> int:
    peak = measure.Peak()
    os.chdir(M)
    sys.path.insert(0, str(M))
    OUT.mkdir(parents=True, exist_ok=True)
    cfg = M / "configs" / "inference" / "q63.yaml"
    cfg.write_text(f"""her:
 preparation: True
 bbox_shift: 0
 video_path: "{measure.INPUTS / 'base_calm_8s.mp4'}"
 audio_clips:
     speech: "{measure.INPUTS / 'speech_10s_16k.wav'}"
""")
    src = (M / "scripts" / "realtime_inference.py").read_text()
    dev = 'device = torch.device(f"cuda:{args.gpu_id}" if torch.cuda.is_available() else "cpu")'
    put = "                res_frame_queue.put(res_frame)"
    assert dev in src and put in src
    src = src.replace(dev, 'device = torch.device("mps")')
    src = src.replace(put, put + "\n                __STAMPS.append(time.time())")
    prep = {}
    orig_init = None

    sys.argv = ["realtime_inference.py", "--version", "v15", "--inference_config", str(cfg),
                "--unet_model_path", "./models/musetalkV15/unet.pth", "--unet_config", "./models/musetalkV15/musetalk.json",
                "--result_dir", "./results/q63", "--fps", "25", "--batch_size", "20"]
    g = {"__name__": "__main__", "__file__": str(M / "scripts" / "realtime_inference.py"), "__STAMPS": STAMPS}
    t_exec = time.time()
    exec(compile(src, "realtime_inference.py", "exec"), g)            # loads, prepares the avatar, infers
    t_done = time.time()
    _ = (prep, orig_init)
    out_vid = next((M / "results" / "q63").rglob("speech.mp4"), None) or next(M.glob("results/**/speech.mp4"), None)
    if out_vid:
        shutil.copy(out_vid, OUT / "speech.mp4")
    import numpy as np
    st = np.array(STAMPS)
    res = {"method": "MuseTalk 1.5", "commit": os.popen(f"git -C {M} rev-parse --short HEAD").read().strip(),
           "device": "mps (UNet, VAE, whisper; fp16 as the script sets) + CPU (preparation)",
           "native_size": "256x256 face crop, pasted into the 1280x704 base frame",
           "frames": int(len(st)), "script_wall_s": round(t_done - t_exec, 2),
           "generation_fps": round(float((len(st) - 1) / (st[-1] - st[0])), 2) if len(st) > 2 else None,
           "first_batch_s_after_start": None, "peak_gb": peak.stop(), "output": str(out_vid)}
    (OUT / "metrics.json").write_text(json.dumps(res, indent=1))
    print(json.dumps(res))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
