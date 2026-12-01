"""The live recogniser on recorded audio, in one streaming pass that also yields the Mimi codes.

The Mac transcribes his voice with Kyutai stt-1b-en_fr: Mimi codes every 80 ms, and the language model's greedy text
step per frame (engine/boundary/asr/kyutai.py: text sampler temp 0; pieces 0 and 3 dropped; words joined from
sentencepiece pieces, each word timed by the frame of its last piece). The released Seamless transcripts come from
an undocumented offline aligner and are non-causal. So the training side gets the same stream the live system has:
- codes [T, 32] int16 (mimi.py's output, from the same streaming encoder pass);
- pieces: (frame index, piece) as emitted; words: (word, frame of its last piece) as join_words makes them.
A word emitted at frame i is known at t = 0.08 (i + 1) s; the model's audio delay is 0.5 s (config stt_config), so the
word was spoken about 0.5 s before. Live runs MLX (bf16) on the Mac; here PyTorch (bf16 on GPU, fp32 on CPU): greedy
decoding is the same rule, numerics differ slightly (parity to be checked on the Mac; research/data-prep/README.md).
Licence: CC-BY 4.0 (model card).
"""
from __future__ import annotations

import hashlib

import numpy as np

from training.data.common import MIMI_SHA256, STT_REPO

FRAME = 1920
RATE = 24000
DROP = (0, 3)                    # as engine/boundary/asr/kyutai.py


class Recogniser:
    def __init__(self, device: str = "cuda"):
        import torch
        from moshi.models import LMGen, loaders
        info = loaders.CheckpointInfo.from_hf_repo(STT_REPO)
        h = hashlib.sha256(open(info.mimi_weights, "rb").read()).hexdigest()
        if h != MIMI_SHA256:
            raise RuntimeError(f"Mimi weights {h} are not the live ones")
        self.torch, self.device = torch, device
        self.mimi = info.get_mimi(device=device)
        self.mimi.set_num_codebooks(32)
        dtype = torch.bfloat16 if device.startswith("cuda") else torch.float32
        self.lm = info.get_moshi(device=device, dtype=dtype)
        self.tok = info.get_text_tokenizer()
        self.LMGen = LMGen
        self.delay_s = float(info.stt_config.get("audio_delay_seconds", 0.5)) if hasattr(info, "stt_config") \
            else float(info.raw_config.get("stt_config", {}).get("audio_delay_seconds", 0.5))

    def run(self, signals: list) -> list:
        """For mono 24-kHz signals: [{codes [T,32] int16, pieces [(i, piece)], words [(word, i)]}], batched."""
        torch = self.torch
        lens = [len(s) // FRAME for s in signals]
        T = max(lens)
        x = np.zeros((len(signals), 1, T * FRAME), np.float32)
        for k, s in enumerate(signals):
            x[k, 0, : lens[k] * FRAME] = s[: lens[k] * FRAME]
        xt = torch.from_numpy(x).to(self.device)
        gen = self.LMGen(self.lm, temp=0.0, temp_text=0.0, top_k_text=25)
        codes = []
        pieces = [[] for _ in signals]
        with torch.no_grad(), self.mimi.streaming(len(signals)), gen.streaming(len(signals)):
            for i in range(T):
                c = self.mimi.encode(xt[..., i * FRAME:(i + 1) * FRAME])          # [B, 32, 1]
                codes.append(c.cpu())
                out = gen.step(c)
                if out is None:
                    continue
                for k, t in enumerate(out[:, 0, 0].tolist()):
                    if i < lens[k] and t not in DROP:
                        pieces[k].append((i, self.tok.id_to_piece(t)))
        C = torch.cat(codes, -1).numpy()
        return [{"codes": C[k, :, : lens[k]].T.astype(np.int16), "pieces": pieces[k], "words": join_words(pieces[k])}
                for k in range(len(signals))]


def join_words(pieces):
    """engine/boundary/asr/kyutai.join_words, verbatim in behaviour: [(word, index of its last piece)]."""
    words = []
    for idx, piece in pieces:
        if piece.startswith("▁") or not words:
            words.append([piece.lstrip("▁"), idx])
        else:
            words[-1][0] += piece
            words[-1][1] = idx
    return [(w, i) for w, i in words if w]
