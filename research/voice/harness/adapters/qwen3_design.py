"""Qwen3-TTS 1.7B VoiceDesign (Alibaba Qwen, Apache-2.0) through mlx-audio. Her voice is designed from a text
description (DESC); each style adds a natural-language direction. No reference clip, no tags, no continuous
control. Identity can drift between calls: the same description is resampled every time."""
import os

from _mlx import DESC, MlxVoice

DIRECTION = {"neutral": "Calm, even, matter-of-fact delivery.",
             "warm": "Speaking warmly and affectionately, smiling as she talks.",
             "laughing": "Amused, laughing out loud between and through the words.",
             "tired": "Exhausted, low energy, slow, sighing heavily before speaking."}


class Voice(MlxVoice):
    REPO = os.environ.get("QWEN_REPO", "mlx-community/Qwen3-TTS-12Hz-1.7B-VoiceDesign-6bit")

    def style(self, text, style):
        return text, {"instruct": f"{DESC} {DIRECTION[style]}", "lang_code": "english"}
