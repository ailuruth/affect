"""Orpheus 3B 0.1 fine-tuned (Canopy Labs, Apache-2.0) through mlx-audio's llama port, 4-bit
(mlx-community/orpheus-3b-0.1-ft-4bit). Voice: the preset "tara". The port warns that "audio cloning doesn't work
reliably on Orpheus", and the presets are the model's own voices, so it does not clone af_bella. Expression: the
README's inline tags <laugh> <chuckle> <sigh> <cough> <sniffle> <groan> <yawn> <gasp>."""
import os

from _mlx import MlxVoice, _T

STYLE_TEXTS = set(_T["STYLES"].values())
TEXT = {"laughing": "Oh no, you didn't! <laugh> That's the funniest thing I've heard all week.",
        "tired": "It's been such a long day. <sigh> I think I just need to sit quietly for a while."}


class Voice(MlxVoice):
    REPO = os.environ.get("ORPHEUS_REPO", "mlx-community/orpheus-3b-0.1-ft-4bit")

    def style(self, text, style):
        return (TEXT.get(style, text) if text in STYLE_TEXTS else text), {"voice": "tara", "verbose": False}
