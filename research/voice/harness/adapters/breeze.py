"""Breeze TTS 2 (BreezeBlue, 3B; weights research and non-commercial) through mlx-audio, 4-bit. Voice cloned from
the af_bella reference and its transcript. Expression by inline events ((laugh), (sigh), (cough), (clears throat))
and a natural-language direction (cfg_scale 4, as in the port's README)."""
import os

from _mlx import REF_TEXT, MlxVoice, _T

TEXT = {"laughing": "(laugh) Oh no, you didn't! That's the funniest thing I've heard all week. (laugh)",
        "tired": "(sigh) It's been such a long day. I think I just need to sit quietly for a while."}
DIRECTION = {"warm": "Speak warmly and affectionately, smiling.",
             "laughing": "Amused and laughing, delighted.",
             "tired": "Exhausted and low in energy, slow and quiet."}
STYLE_TEXTS = set(_T["STYLES"].values())


class Voice(MlxVoice):
    REPO = os.environ.get("BREEZE_REPO", "mlx-community/Breeze-TTS-2-mlx-4bit")

    def style(self, text, style):
        kw = {"ref_audio": self.ref, "ref_text": REF_TEXT, "seed": 0}
        if style in DIRECTION:
            kw |= {"instruct": DIRECTION[style], "cfg_scale": 4.0}
        return (TEXT.get(style, text) if text in STYLE_TEXTS else text), kw

