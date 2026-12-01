"""The learned audio embedding: Mimi codes, from the same Mimi the live recogniser runs (kyutai/stt-1b-en_fr,
`mimi-pytorch-e351c8d8@125.safetensors`, sha256 pinned to engine/config/models.lock), 32 codebooks at 12.5 Hz on
24-kHz mono audio, encoded in streaming mode as the live encoder (rustymimi.StreamTokenizer) does. On the Mac the
codes already exist for his voice at no extra cost; a model trained on them needs no new encoder at inference.

Codebook 0 is Mimi's semantic codebook (distilled from WavLM); 1-31 are acoustic. The continuous embedding of a frame
is the sum of its codebooks' vectors after the quantizer's output projection; `dequantize` gives it (512-d) from the
stored codes, the same way on the Mac and in training.

Output: codes [T, 32] int16, frame k covers samples [1920 k, 1920 (k+1)) at 24 kHz, i.e. t in [0.08 k, 0.08 (k+1)).
Licence: Kyutai's weights are CC-BY 4.0 (model card).
"""
from __future__ import annotations

import hashlib
from pathlib import Path

import numpy as np

from training.data.common import MIMI_FILE, MIMI_SHA256, STT_REPO

RATE = 24000
FRAME = 1920
N_Q = 32
# One 80-ms frame per streaming step, as the live encoder runs. Measured on Seamless audio (research/data-prep/README.md):
# larger steps agree with 80-ms steps only until Mimi's 10-s transformer context fills (frame ~125), then diverge
# (2-s steps: 78 % of codes equal over 20 s); 80-ms steps are deterministic. So larger steps are not used.
CHUNK_FRAMES = 1


def weights(cache: Path | None = None) -> Path:
    from huggingface_hub import hf_hub_download
    p = Path(hf_hub_download(STT_REPO, MIMI_FILE, cache_dir=cache))
    h = hashlib.sha256(p.read_bytes()).hexdigest()
    if h != MIMI_SHA256:
        raise RuntimeError(f"Mimi weights {h} are not the live ones {MIMI_SHA256}")
    return p


def load(path: Path, device: str = "cpu"):
    from moshi.models import loaders
    m = loaders.get_mimi(str(path), device=device, num_codebooks=N_Q)
    m.eval()
    return m


def encode(model, audio24: np.ndarray, chunk_frames: int = CHUNK_FRAMES, device: str = "cpu") -> np.ndarray:
    """codes [T, 32] int16 for one mono 24-kHz signal, streaming in chunks (state carried across chunks)."""
    import torch
    n = len(audio24) // FRAME
    x = torch.from_numpy(np.ascontiguousarray(audio24[: n * FRAME], dtype=np.float32)).to(device)[None, None]
    out = []
    step = chunk_frames * FRAME
    with torch.no_grad(), model.streaming(1):
        for i in range(0, x.shape[-1], step):
            out.append(model.encode(x[..., i: i + step]).cpu())
    codes = torch.cat(out, -1)[0].T.numpy() if out else np.zeros((0, N_Q))
    return codes.astype(np.int16)


def encode_batch(model, signals: list, chunk_frames: int = CHUNK_FRAMES, device: str = "cuda") -> list:
    """Several signals at once (zero-padded to the longest; each result cut to its own length). For the GPU job."""
    import torch
    lens = [len(s) // FRAME for s in signals]
    T = max(lens)
    x = np.zeros((len(signals), 1, T * FRAME), np.float32)
    for i, s in enumerate(signals):
        x[i, 0, : lens[i] * FRAME] = s[: lens[i] * FRAME]
    xt = torch.from_numpy(x).to(device)
    out = []
    step = chunk_frames * FRAME
    with torch.no_grad(), model.streaming(len(signals)):
        for i in range(0, xt.shape[-1], step):
            out.append(model.encode(xt[..., i: i + step]).cpu())
    codes = torch.cat(out, -1).numpy()
    return [codes[i, :, : lens[i]].T.astype(np.int16) for i in range(len(signals))]


def dequantize(model, codes: np.ndarray):
    """[T, 512] float32 continuous embedding of stored codes (the quantizer's decode, before Mimi's decoder)."""
    import torch
    with torch.no_grad():
        c = torch.from_numpy(np.asarray(codes, np.int64).T[None])
        return model.quantizer.decode(c)[0].T.numpy().astype(np.float32)
