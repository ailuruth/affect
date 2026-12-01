"""The af_bella reference encoded once with Vui's Qwen-codec encoder (as docs/python-api.md does at the start of a
session), saved so the live process can prefill from the codes without loading the torch encoder. Runs in the Vui
environment.

    ~/affect-models/voice/envs/vui/bin/python tools/voice/vui_ref_codes.py
    -> ~/affect-models/voice/ref/af_bella_vui_codes.npy  (T x Q, int64)
"""
from __future__ import annotations

from pathlib import Path

import numpy as np

VOICE = Path.home() / "affect-models" / "voice"


def main() -> int:
    import vui  # noqa: F401  (preloads the ffmpeg libraries torchcodec opens)
    import soundfile as sf
    import torch
    from julius.resample import resample_frac
    from vui.engine import Engine
    from vui.qwen_codec import SAMPLE_RATE, QwenCodecEncoder
    x, sr = sf.read(VOICE / "ref" / "af_bella_ref.wav", dtype="float32")
    w = resample_frac(torch.from_numpy(x)[None], sr, SAMPLE_RATE)
    enc = QwenCodecEncoder.from_pretrained().to("cpu").float().eval()
    with torch.inference_mode():
        codes = enc.encode(w.float().unsqueeze(0))
    q = Engine(max_rows=1).Q
    out = codes[0, :q].T.long().numpy()
    np.save(VOICE / "ref" / "af_bella_vui_codes.npy", out)
    print(out.shape)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
