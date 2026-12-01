"""OmniVoice (k2-fsa; code Apache-2.0, weights CC-BY-NC) through mlx-audio, 8-bit. Voice cloned from the af_bella
reference. Expression: inline non-verbal tags ([laughter], [sigh], ...). It is a non-autoregressive diffusion model:
no streaming, and the output length is set before generation (duration_s, here from the text at 2.6 words per
second plus 1.5 s for tags)."""
import os

from _mlx import MlxVoice, _T

STYLE_TEXTS = set(_T["STYLES"].values())
TEXT = {"laughing": "[laughter] Oh no, you didn't! That's the funniest thing I've heard all week. [laughter]",
        "tired": "[sigh] It's been such a long day. I think I just need to sit quietly for a while."}


class Voice(MlxVoice):
    REPO = os.environ.get("OMNI_REPO", "mlx-community/OmniVoice-8bit")
    CAN_STREAM = False

    def style(self, text, style):
        tagged = TEXT.get(style, text) if text in STYLE_TEXTS else text
        dur = len(text.split()) / 2.6 + (1.5 if tagged != text else 0.5)
        return tagged, {"ref_audio": self.ref, "language": "en", "duration_s": dur}
