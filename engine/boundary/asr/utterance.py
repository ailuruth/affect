"""The utterance recogniser (spec §1.2.6): Whisper-small through mlx-whisper on one VAD-delimited utterance of his
16-kHz audio. Its text is the canonical transcript sent to Claude. Weights load from the local folder only, each
file checked against models.lock (A17), with the model hub offline; the MLX cache is limited (D111).
"""
from __future__ import annotations

import os
from pathlib import Path

import numpy as np

from engine.config.innate import ENTRIES
from engine.invariants.asserts import check_a17_model

MODEL_DIR = Path(os.environ.get("AFFECT_MODELS_DIR", Path.home() / "affect-models")) / "whisper_small"


class UtteranceRecogniser:
    def __init__(self, model_dir: Path = MODEL_DIR, language: str = "en"):
        os.environ["HF_HUB_OFFLINE"] = "1"
        os.environ["HF_HUB_DISABLE_TELEMETRY"] = "1"
        for p in Path(model_dir).rglob("*"):
            if p.is_file() and ".cache" not in p.parts and p.name != ".DS_Store":   # Finder metadata, never loaded
                check_a17_model(p)
        import mlx.core as mx
        import mlx_whisper
        mx.set_cache_limit(int(ENTRIES["mlx_cache_limit_mb"].value) * 2 ** 20)
        self._mw, self.path, self.language = mlx_whisper, str(model_dir), language

    def __call__(self, audio16k, t0: float = 0.0) -> tuple:
        """(text, [(word, t_start, t_end)]) with times on the caller's clock (t0 = the audio's first sample)."""
        out = self._mw.transcribe(np.asarray(audio16k, dtype=np.float32), path_or_hf_repo=self.path,
                                  word_timestamps=True, language=self.language, condition_on_previous_text=False)
        words = [(w["word"].strip(), t0 + float(w["start"]), t0 + float(w["end"]))
                 for seg in out.get("segments", []) for w in seg.get("words", [])]
        return out.get("text", "").strip(), words
