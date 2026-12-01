"""Higgs TTS 3 (Boson AI, ~4B; weights research and non-commercial) through mlx-audio, community q6 build. Voice
cloned from the af_bella reference and its transcript. Expression: discrete inline tokens from the model card,
<|emotion:...|> (21 emotions), <|prosody:...|> (speed, pitch, expressive, pause levels), <|style:...|> and
<|sfx:...|> (laughter, sigh, ...), each sfx paired with its onomatopoeia as the card requires."""
import os

from _mlx import REF_TEXT, MlxVoice, _T

STYLE_TEXTS = set(_T["STYLES"].values())
TEXT = {"warm": "<|emotion:affection|>I'm really glad you came back today. I was hoping you would.",
        "laughing": "<|emotion:amusement|><|prosody:expressive_high|><|sfx:laughter|>Haha, oh no, you didn't! "
                    "That's the funniest thing I've heard all week. <|sfx:laughter|>Hehe.",
        "tired": "<|emotion:helplessness|><|prosody:speed_slow|><|sfx:sigh|>Uh. It's been such a long day. "
                 "I think I just need to sit quietly for a while."}


class Voice(MlxVoice):
    REPO = os.environ.get("HIGGS_REPO", "whitelabel/mlx-q6-higgs-tts-3-4b")

    def style(self, text, style):
        return (TEXT.get(style, text) if text in STYLE_TEXTS else text), {"ref_audio": self.ref,
                                                                         "ref_text": REF_TEXT, "seed": 0}
