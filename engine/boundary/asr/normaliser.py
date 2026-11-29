"""The ASR normaliser (spec §1.2.6; design r8.3 §6.7 item 3): one function for his live words and for every
Seamless transcript, so the agent reads recorded people exactly as it reads him. INNATE `asr_normaliser`.

Lower case; bracketed events ("[laughter]", "(coughs)") removed; laughter tokens ("haha", "hehe", "lol") and the
filler list removed; punctuation stripped from word edges; numbers left as the recogniser emits them.
"""
from __future__ import annotations

import re

from engine.config.innate import ENTRIES

_P = ENTRIES["asr_normaliser"].value
_FILLERS = frozenset(_P["fillers"])
_LAUGH = re.compile(_P["laugh_token_regex"])
_BRACKETED = re.compile(_P["bracketed_regex"])
_EDGE = re.compile(r"^[^\w']+|[^\w']+$")


def normalise_words(words) -> list:
    """Indices and normalised forms [(i, word)] of the words kept, from a list of recognised word strings."""
    out = []
    for i, w in enumerate(words):
        w = _EDGE.sub("", _BRACKETED.sub("", str(w)).lower())
        if not w or w in _FILLERS or _LAUGH.match(w):
            continue
        out.append((i, w))
    return out


def normalise(text: str) -> str:
    """text_norm of an utterance."""
    return " ".join(w for _, w in normalise_words(_BRACKETED.sub(" ", str(text)).split()))
