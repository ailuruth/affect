"""Utterance embeddings, as the live system computes them (engine/boundary/embed.py): all-MiniLM-L6-v2, 384-d,
on each released transcript segment. The live 64-d projection is a PCA fitted on Seamless train transcripts; it is
fitted later from these vectors (in fold, by whoever trains), so it is not applied here.

Output: start, end [S] float32 (segment times), emb [S, 384] float16. The live recogniser's text normaliser
(engine/boundary/asr/normaliser.py, shipped in the job package) is applied first, as live.
"""
from __future__ import annotations

import numpy as np

from training.data.common import TEXT_MODEL


def load(device: str = "cpu"):
    from sentence_transformers import SentenceTransformer
    return SentenceTransformer(TEXT_MODEL, device=device)


def _norm():
    from engine.boundary.asr.normaliser import normalise
    return normalise


def embed(model, segs: list) -> dict:
    segs = [s for s in segs if s.get("start") is not None and s.get("end") is not None and s.get("transcript")]
    if not segs:
        return {"start": np.zeros(0, np.float32), "end": np.zeros(0, np.float32), "emb": np.zeros((0, 384), np.float16)}
    f = _norm()
    e = model.encode([f(s["transcript"]) for s in segs], batch_size=256, normalize_embeddings=False)
    return {"start": np.array([s["start"] for s in segs], np.float32),
            "end": np.array([s["end"] for s in segs], np.float32), "emb": np.asarray(e, np.float16)}
