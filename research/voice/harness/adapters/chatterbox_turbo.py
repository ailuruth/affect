"""Chatterbox Turbo (Resemble AI, 350M, MIT) through mlx-audio, 8-bit. Voice cloned from the af_bella reference
(conditioning prepared once at load). Expression only by inline tags ([laugh], [chuckle], [cough]); no continuous
control (exaggeration and cfg_weight are ignored by Turbo)."""
import os

from _mlx import MlxVoice, _T

_STYLE_TEXTS = set(_T["STYLES"].values())
TEXT = {"laughing": "Oh no, you didn't! [laugh] That's the funniest thing I've heard all week. [chuckle]",
        "warm": "[chuckle] I'm really glad you came back today. I was hoping you would."}


class Voice(MlxVoice):
    REPO = os.environ.get("TURBO_REPO", "mlx-community/chatterbox-turbo-8bit")

    def __init__(self, device=None, ref=None):
        super().__init__(device, ref)
        self.model.prepare_conditionals(ref, sample_rate=self.fs)

    def style(self, text, style):
        return TEXT.get(style, text) if text in _STYLE_TEXTS else text, {"verbose": False}
