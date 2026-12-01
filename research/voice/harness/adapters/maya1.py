"""Maya1 (Maya Research, 3.3B, Apache-2.0) through mlx-audio's llama port, 4-bit (mlx-community/maya1-4bit, only
its single 4-bit model.safetensors; the repo also holds 6.6 GB of other shards). No cloning: her voice is designed
from a description in the model's own attribute vocabulary (its prompt.txt), matching her face's apparent age and
manner. Expression: the tokenizer's inline tags, e.g. <laugh>, <sigh>, <exhale>, <gasp>, <giggle>.

The port is written for Orpheus; as released it makes Maya1 babble (Harvard WER 733 %, research/voice/report.md).
Three corrections, all to match Maya1's own build_prompt (its model card):
- Maya1's own tokenizer, not the Orpheus tokenizer the port defaults to;
- no voice-name prefix (the port puts "tara: " before every prompt, and Maya1 then reads its description aloud);
- the prompt ends with start-of-audio and start-of-speech (128261, 128257), which Maya1's build_prompt appends.
MAYA_AS_RELEASED=1 runs the port unchanged."""
import os
from pathlib import Path

from _mlx import MlxVoice, _T

STYLE_TEXTS = set(_T["STYLES"].values())
VOICE = ("Realistic female voice in the 20s age with a american accent. Normal pitch, soft timbre, conversational "
         "pacing, warm tone delivery at med intensity.")
TEXT = {"laughing": "Oh no, you didn't! <laugh> That's the funniest thing I've heard all week.",
        "tired": "It's been such a long day. <sigh> I think I just need to sit quietly for a while."}


class Voice(MlxVoice):
    REPO = os.environ.get("MAYA_REPO", str(Path.home() / "affect-models" / "voice" / "challengers" / "maya1-4bit"))

    def __init__(self, device=None, ref=None):
        super().__init__(device, ref)
        if os.environ.get("MAYA_AS_RELEASED"):
            return
        import mlx.core as mx
        from transformers import AutoTokenizer
        self.model.tokenizer = AutoTokenizer.from_pretrained(self.REPO)
        port = self.model.prepare_input_ids

        def maya_prompt(prompt, *a, **k):
            a = (None,) + a[1:] if a else a
            k.pop("voice", None)
            ids = port(prompt, *a, **k)
            return mx.concatenate([ids, mx.array([[128261, 128257]], dtype=mx.int64)], axis=1)
        self.model.prepare_input_ids = maya_prompt

    def style(self, text, style):
        line = TEXT.get(style, text) if text in STYLE_TEXTS else text
        return f'<description="{VOICE}"> {line}', {"verbose": False}
