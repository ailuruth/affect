"""VAP as released (Ekstedt & Skantze; github.com/ErikEkstedt/VoiceActivityProjection, state dict
example/VAP_3mmz3t0u_50Hz_ad20s_134-epoch9-val_2.56.pt), speed and memory on this Mac (D161 point 6). Runs in its own
environment (~/affect-models/runtime/vap/.venv, the repository at ~/affect-models/runtime/vap/src on PYTHONPATH).
Synthetic 2-channel audio (tools/timing_measure.py's generator; no person, no recording).
  * offline: the release's own run.py chunking (20-s context, 5-s step) over the whole clip;
  * streaming: the release has no streaming mode, so the real-time use is the same `probs()` call over the last 20 s
    at every step (as VAP-Realtime does), at 10 Hz and 20 Hz.
Also a sanity pass over the release's example audio: output keys and shapes.
    PYTHONPATH=~/affect-models/runtime/vap/src ~/affect-models/runtime/vap/.venv/bin/python tools/vap_measure.py
"""
from __future__ import annotations

import argparse
import importlib.util
import json
import resource
import sys
import time
from pathlib import Path

import numpy as np

SRC = Path.home() / "affect-models" / "runtime" / "vap" / "src"
SD = SRC / "example" / "VAP_3mmz3t0u_50Hz_ad20s_134-epoch9-val_2.56.pt"
_spec = importlib.util.spec_from_file_location("tm", Path(__file__).resolve().parent / "timing_measure.py")
tm = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(tm)


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--seconds", type=float, default=120.0)
    ap.add_argument("--context", type=float, default=20.0)
    ap.add_argument("--steps", type=int, default=300, help="streaming steps timed per rate")
    ap.add_argument("--device", default="cpu", choices=("cpu", "mps"))
    ap.add_argument("--skip-offline", action="store_true")
    a = ap.parse_args(argv)
    import torch
    sys.path.insert(0, str(SRC))
    from run import step_extraction
    from vap.model import VapConfig, VapGPT
    t0 = time.time()
    model = VapGPT(VapConfig())
    model.load_state_dict(torch.load(str(SD), map_location="cpu"))
    model = model.eval().to(a.device)
    load_s = time.time() - t0
    sr = model.sample_rate
    out = {"release": "ErikEkstedt/VoiceActivityProjection", "state_dict": SD.name, "load_s": round(load_s, 1),
           "sample_rate": sr, "frame_hz": model.frame_hz, "device": a.device, "context_s": a.context, "torch_threads": torch.get_num_threads()}
    # sanity on the release's example
    import soundfile as sf
    from scipy.signal import resample_poly
    x, fs = sf.read(str(SRC / "example" / "student_long_female_en-US-Wavenet-G.wav"), dtype="float32", always_2d=True)
    x = x.T
    if fs != sr:
        x = resample_poly(x, sr, fs, axis=1).astype(np.float32)
    wav = torch.from_numpy(np.ascontiguousarray(x))       # read with soundfile: torchaudio >= 2.9 needs TorchCodec
    if wav.shape[0] == 1:
        wav = torch.cat((wav, torch.zeros_like(wav)))
    with torch.no_grad():
        o = model.probs(wav.unsqueeze(0)[..., : int(20 * sr)].to(a.device))
    out["example_keys"] = sorted(o.keys())
    out["example_p_now_shape"] = list(o["p_now"].shape)
    x1, x2 = tm.synthetic(a.seconds)
    w = torch.from_numpy(np.stack([x1, x2]))[None].to(a.device)
    if not a.skip_offline:
        with torch.no_grad():
            t = time.perf_counter()
            step_extraction(w, model, a.device, context_time=a.context, step_time=5, pbar=False)
            off = time.perf_counter() - t
        out["offline_rtf"] = round(off / a.seconds, 4)
    ctx = int(a.context * sr)
    for hz in (10, 20):
        step = int(sr / hz)
        times = []
        with torch.no_grad():
            for i in range(a.steps):
                end = ctx + i * step
                if end > w.shape[-1]:
                    break
                t = time.perf_counter()
                model.probs(w[..., end - ctx:end])
                if a.device == "mps":
                    torch.mps.synchronize()
                times.append(time.perf_counter() - t)
        out[f"stream_{hz}hz"] = tm.summary(times[5:], 1.0 / hz)
    out["peak_rss_gb"] = round(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1e9, 3)
    print(json.dumps(out))
    return 0


if __name__ == "__main__":
    sys.exit(main())
