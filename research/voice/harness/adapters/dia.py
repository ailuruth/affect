"""Dia 1.6B (Nari Labs, Apache-2.0) through mlx-audio, fp16. Voice cloned from the af_bella reference with its
transcript, both in Dia's single-speaker form ("[S1] ..."), as the README asks. Expression: the README's non-verbal
tags, e.g. (laughs), (sighs), (inhales), (exhales), (chuckle), used sparingly as it advises. Does not stream."""
import os

from _mlx import REF_TEXT, MlxVoice, _T

STYLE_TEXTS = set(_T["STYLES"].values())
TEXT = {"laughing": "Oh no, you didn't! (laughs) That's the funniest thing I've heard all week.",
        "tired": "It's been such a long day. (sighs) I think I just need to sit quietly for a while."}


class Voice(MlxVoice):
    REPO = os.environ.get("DIA_REPO", "mlx-community/Dia-1.6B-fp16")
    CAN_STREAM = False

    def style(self, text, style):
        line = TEXT.get(style, text) if text in STYLE_TEXTS else text
        return f"[S1] {line}", {"ref_audio": self.ref, "ref_text": f"[S1] {REF_TEXT}"}
