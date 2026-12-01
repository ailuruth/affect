"""Ming-3.0-tts-0.5B (inclusionAI, MIT) through mlx-audio (the `dense` port), 8-bit. Voice cloned from the af_bella
reference and its transcript, plus its CAM++ speaker embedding, as the reference code clones (`use_spk_emb=True`).
The port does not compute that embedding; tools/voice/ming_spkemb.py does, with upstream's own extractor. Without
it the port stops after 0.3 s on any cloned line that carries a tag.
Expression: inline tags ([Laughter], [Sigh], [Breathing], [Uhm], ...) and a control caption with discrete values
(emotion of 7, speed / pitch / volume of 3 levels each), each in the way upstream's recipes use it."""
import os
from pathlib import Path

import numpy as np

from _mlx import REF_TEXT, MlxVoice, _T

STYLE_TEXTS = set(_T["STYLES"].values())
TEXT = {"laughing": "[Laughter] Oh no, you didn't! That's the funniest thing I've heard all week. [Laughter]",
        "tired": "It's been such a long day. [Sigh] I think [Breathing] I just need to sit quietly for a while."}
# A tag at the very start of a cloned line stops the model after 0.3 s, in the reference code as in the port
# ([Sigh], [Breathing]; research/voice/report.md); mid-line it renders.
# Upstream's recipes (ming3_ref.py): tags on the full clone with no caption; the emotion caption through the
# speaker embedding alone.
CAPTION = {"warm": {"emotion": "高兴"}}
EMB = Path.home() / "affect-models" / "voice" / "ref" / "af_bella_campplus.npy"


class Voice(MlxVoice):
    REPO = os.environ.get("MING_REPO", "mlx-community/Ming-3.0-tts-0.5B-8bit")

    def __init__(self, device=None, ref=None):
        import mlx.core as mx
        super().__init__(device, ref)
        self.emb = mx.array(np.load(EMB))

    def style(self, text, style):
        from mlx_audio.tts.models.bailingmm.bailingmm import ming3_instruction
        kw = {"spk_emb": self.emb, "lang_code": "en"}
        if style in CAPTION:
            kw["instruct"] = ming3_instruction(**CAPTION[style])
        else:
            kw |= {"ref_audio": self.ref, "ref_text": REF_TEXT}
        return (TEXT.get(style, text) if text in STYLE_TEXTS else text), kw
