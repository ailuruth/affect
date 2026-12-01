"""Utterance embedding (spec §1.2.6): all-MiniLM-L6-v2 (384-d) on his normalised utterance, then the fixed 64-d
projection (PCA fitted once at M3 on the Seamless train-split transcripts, frozen).

The model loads from its local folder only, after every file in it is checked against models.lock (A17), with the
model hub offline. The projection is a matrix file written by the M3 fit; until it exists `project` refuses, so no
unfitted projection is ever used.
"""
from __future__ import annotations

import os
from pathlib import Path

import numpy as np

from engine.invariants.asserts import check_a17_model

MODELS_DIR = Path(os.environ.get("AFFECT_MODELS_DIR", Path.home() / "affect-models"))
MODEL_DIR = MODELS_DIR / "all_minilm_l6_v2"
# AFFECT_FOLD=k (offline in-fold refits only, engine/dyads/folds.py): every fitted file lives in fitted_fold{k}/
FOLD = os.environ.get("AFFECT_FOLD")
FITTED_DIR = MODELS_DIR / ("fitted" if FOLD is None else f"fitted_fold{int(FOLD)}")
PROJECTION = FITTED_DIR / "embed_projection_64.npz"


class NotFitted(RuntimeError):
    pass


def load(model_dir: Path = MODEL_DIR):
    """The sentence encoder, from local files that all match models.lock."""
    os.environ["HF_HUB_OFFLINE"] = "1"
    os.environ["HF_HUB_DISABLE_TELEMETRY"] = "1"
    # every file the encoder could load is checked; macOS Finder's .DS_Store (folder metadata, never loaded) is not
    files = [p for p in Path(model_dir).rglob("*")
             if p.is_file() and ".cache" not in p.parts and p.name != ".DS_Store"]
    if not files:
        raise FileNotFoundError(f"{model_dir}: no model files (run tools.week0.download_models)")
    for p in files:
        check_a17_model(p)
    from sentence_transformers import SentenceTransformer
    return SentenceTransformer(str(model_dir), device="cpu", local_files_only=True)


def embed(model, texts) -> np.ndarray:
    """[n, 384] unit-norm embeddings."""
    return np.asarray(model.encode(list(texts), normalize_embeddings=True, convert_to_numpy=True), dtype=np.float32)


def project(e, path: Path = PROJECTION) -> np.ndarray:
    """e[64] = (e384 - mean) W, with the frozen M3 fit."""
    if not Path(path).is_file():
        raise NotFitted("the 64-d projection is fitted at M3 on Seamless train transcripts; not fitted yet")
    z = np.load(path)
    return (np.asarray(e, dtype=np.float32) - z["mean"]) @ z["W"]
