"""Chatterbox (Resemble AI, original 500M, MIT) through mlx-audio. Voice cloned from the af_bella reference, whose
conditioning is prepared once at load. Expression: exaggeration and cfg_weight per style. No tags. The MLX port does not stream (its
streaming_interval is ignored)."""
import os

from _mlx import MlxVoice

STYLES = {"neutral": (0.5, 0.5), "warm": (0.8, 0.5), "laughing": (1.5, 0.3), "tired": (0.3, 0.3)}


class Voice(MlxVoice):
    REPO = os.environ.get("CHATTERBOX_REPO", "mlx-community/chatterbox-fp16")
    CAN_STREAM = False

    def __init__(self, device=None, ref=None):
        super().__init__(device, ref)
        self.conds = self.model.prepare_conditionals(ref, self.fs, exaggeration=0.5)

    def style(self, text, style):
        ex, cfg = STYLES[style]
        return text, {"conds": self.conds, "exaggeration": ex, "cfg_weight": cfg, "verbose": False}

