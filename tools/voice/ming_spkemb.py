"""The CAM++ speaker embedding of the af_bella reference, as Ming-3.0's reference code computes it for cloning
(`use_spk_emb=True`: inclusionAI/Ming-3.0-tts, ming_tts.py and spkemb_extractor.py). mlx-audio's Ming port does
not compute it ("Automatic CAM++ speaker embedding extraction is not implemented"), and without it the port stops
after 0.3 s on any cloned line that carries a tag (research/voice/report.md). Runs in the metrics environment with
onnxruntime; downloads campplus.onnx and spkemb_extractor.py from upstream into ~/affect-models/voice/ming.

    python tools/voice/ming_spkemb.py   ->  ~/affect-models/voice/ref/af_bella_campplus.npy (1 x 192)
"""
from __future__ import annotations

import sys
import urllib.request
from pathlib import Path

import numpy as np

VOICE = Path.home() / "affect-models" / "voice"
UP = VOICE / "ming"
SRC = "https://raw.githubusercontent.com/inclusionAI/Ming-3.0-tts/main/spkemb_extractor.py"


def main() -> int:
    import soundfile as sf
    import torch
    import torchaudio
    from huggingface_hub import hf_hub_download
    UP.mkdir(parents=True, exist_ok=True)
    if not (UP / "spkemb_extractor.py").exists():
        urllib.request.urlretrieve(SRC, UP / "spkemb_extractor.py")
    onnx = hf_hub_download("inclusionAI/Ming-3.0-tts-0.5B", "campplus.onnx", local_dir=UP)
    sys.path.insert(0, str(UP))
    from spkemb_extractor import SpkembExtractor
    x, sr = sf.read(VOICE / "ref" / "af_bella_ref.wav", dtype="float32")
    w = torch.from_numpy(x)[None]
    if sr != 16000:
        w = torchaudio.transforms.Resample(sr, 16000)(w)
    e = SpkembExtractor(onnx)(w).numpy()
    np.save(VOICE / "ref" / "af_bella_campplus.npy", e)
    print(e.shape)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
