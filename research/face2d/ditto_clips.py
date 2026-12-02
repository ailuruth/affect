"""Q63, candidate 2: Ditto (antgroup/ditto-talkinghead, PyTorch release, its inference.py `run` as published, cfg
v0.4_hubert_cfg_pytorch.pkl). Ditto documents no macOS path: the only change is a copy of that cfg whose `device`
fields say "mps" (its own loader then runs the torch modules on MPS and the ONNX ones on the CPU provider). Source:
front.png. Defaults otherwise (emo 4, sampling_timesteps 50).
- speech: the 10-s Ming clip, offline (its published mode for this cfg); then the same clip through its streaming
  path (stream_pipeline_online.StreamSDK with the online cfg's settings: online_mode, overlap_v2 70,
  sampling_timesteps 10; audio fed in chunks (3, 5, 2) by inference.run) for first-frame latency.
- the expression clips: silent audio of the clip's length plus per-frame ctrl_info (motion_stitch.ctrl_motion):
  delta_yaw in degrees for the turn; delta_exp in LivePortrait's keypoint space (Ditto's motion space) built with
  LivePortrait's own published slider edits (src/gradio_pipeline.py: smile, eyebrow, "lip close <-> open").
  It has no blink control: the blink clip shows the blinks its model generates on silence.
    ~/affect-models/face2d/ditto/.venv/bin/python research/face2d/ditto_clips.py
"""
from __future__ import annotations

import json
import os
import pickle
import sys
import time
from pathlib import Path

T0 = time.time()
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import measure  # noqa: E402

D = Path.home() / "affect-models" / "face2d" / "ditto"
OUT = measure.SCREENS / "ditto"
SRC = measure.ROOT / "assets" / "face-reference" / "front.png"


def mac_cfg() -> Path:
    src = D / "checkpoints" / "ditto_cfg" / "v0.4_hubert_cfg_pytorch.pkl"
    dst = src.with_name("v0.4_hubert_cfg_pytorch_mps.pkl")
    c = pickle.loads(src.read_bytes())

    def fix(d):
        if isinstance(d, dict):
            for k, v in d.items():
                if k == "device":
                    d[k] = "mps"
                else:
                    fix(v)
    fix(c)
    dst.write_bytes(pickle.dumps(c))
    return dst


def main() -> int:
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument("--only", default="")
    only = ap.parse_args().only
    peak = measure.Peak()
    os.chdir(D)
    sys.path.insert(0, str(D))
    import numpy as np
    from scipy.io import wavfile
    from inference import run
    import stream_pipeline_offline
    import stream_pipeline_online
    cfg = mac_cfg()
    mod = stream_pipeline_online if only == "online" else stream_pipeline_offline
    sdk = mod.StreamSDK(str(cfg), str(D / "checkpoints" / "ditto_pytorch"))
    t_loaded = time.time()
    stamps = []
    orig_setup = sdk.setup

    class Stamped:                                       # stamp each written frame; everything else is the writer's
        def __init__(self, w):
            self._w = w

        def __call__(self, img, fmt="rgb"):
            stamps.append(time.time())
            return self._w(img, fmt=fmt)

        def __getattr__(self, k):
            return getattr(self._w, k)

    def setup(*a, **k):                                  # the writer is looked up per frame, so it can be wrapped here
        orig_setup(*a, **k)
        sdk.writer = Stamped(sdk.writer)
    sdk.setup = setup
    tr = measure.tracks()
    OUT.mkdir(parents=True, exist_ok=True)
    tmp = OUT / "_tmp"
    tmp.mkdir(exist_ok=True)
    res = {"method": "Ditto (PyTorch)", "commit": os.popen(f"git -C {D} rev-parse --short HEAD").read().strip(),
           "device": "mps (torch) + CPU (onnxruntime)", "cold_start_s": round(t_loaded - T0, 2), "runs": {}}

    def go(name, wav, more=None, audio_out=True):
        stamps.clear()
        a = time.time()
        out = OUT / f"{name}.mp4"
        run(sdk, str(wav), str(SRC), str(out), more or {})
        b = time.time()
        n = len(stamps)
        r = {"frames": n, "wall_s": round(b - a, 2), "fps_end_to_end": round(n / (b - a), 2),
             "first_frame_s": round(stamps[0] - a, 2) if stamps else None,
             "fps_after_first": round((n - 1) / (stamps[-1] - stamps[0]), 2) if n > 2 else None}
        res["runs"][name] = r
        print(name, json.dumps(r), flush=True)

    sp = measure.INPUTS / tr["speech"]["audio_16k"]
    if only == "online":
        go("speech_online", sp, {"setup_kwargs": {"online_mode": True, "overlap_v2": 70, "sampling_timesteps": 10}})
    else:
        go("speech", sp)
    for name, c in ({} if only == "online" else tr["clips"]).items():
        n = len(c["smile"])
        wav = tmp / f"silence_{name}.wav"
        wavfile.write(wav, 16000, np.zeros(int(n / 25 * 16000), np.int16))
        ctrl = {}
        for i in range(n):
            k = {}
            if any(c[x][i] for x in ("smile", "brows", "jaw")):
                k["delta_exp"] = measure.lp_delta(c["smile"][i], c["brows"][i], c["jaw"][i]).reshape(1, 63)
            if c["yaw"][i]:
                k["delta_yaw"] = float(c["yaw"][i])
            if k:
                ctrl[i] = k
        go(name, wav, {"run_kwargs": {"ctrl_info": ctrl}})
    for f in tmp.iterdir():
        f.unlink()
    tmp.rmdir()
    res["peak_gb"] = peak.stop()
    mf = OUT / "metrics.json"
    if only == "online" and mf.exists():
        old = json.loads(mf.read_text())
        old["runs"].update(res["runs"])
        old["online_peak_gb"], res = res["peak_gb"], old
    mf.write_text(json.dumps(res, indent=1))
    print(json.dumps(res))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
