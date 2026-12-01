"""Claude's reply as her voice speaks it, sentence by sentence (research/voice/decisions.md V1).

- Ming's inline sound tags ([Laughter], [Sigh], [Breathing], [Uhm], ...) pass through as Claude writes them.
- One rule: a [Sigh] or [Breathing] tag never opens a sentence. A cloned Ming line that opens with one stops after
  0.3 s, in mlx-audio's port and in Ming's reference code alike (research/voice/report.md, "Ming-3.0: why the first
  runs failed"). The operator asked for "after the first word"; measured, a tag after one short word still stalls
  in 7 of 9 runs, so the tags go after the first word only when it ends in punctuation ("Well, [Sigh] ..."),
  otherwise after the second word. A sentence of two words or fewer that opens with one is joined to the next
  sentence into one line ("[Breathing] Okay. Let's go." -> "Okay. [Breathing] Let's go."), because a tag at the end
  of a short line stalls too ("Fine. [Sigh]": 3 of 3 runs). Placement lowers the stall rate but does not remove it;
  the worker's stall guard (engine/voice/ming_worker.py) catches the rest. Each line is synthesised on its own, so
  the rule applies per line.
- The reply limit S50 (INNATE voice_reply_limit) applies as in engine/output/tts.py: up to the second sentence end
  or 60 spoken words. Tags are not words.
"""
from __future__ import annotations

import re

from engine.config.innate import ENTRIES

TAG = re.compile(r"\[[A-Za-z][A-Za-z-]*\]")
NO_OPEN = ("[Sigh]", "[Breathing]")
_LIMIT = ENTRIES["voice_reply_limit"].value
_SENT = re.compile(r"(?<=[.!?])\s+")


def spoken(sentence: str) -> str:
    """The words of a sentence without its tags."""
    return " ".join(TAG.sub(" ", sentence).split())


def open_rule(sentence: str) -> str:
    """Moves leading tags into the line when a [Sigh] or [Breathing] is among them."""
    toks = sentence.split()
    lead = 0
    while lead < len(toks) and TAG.fullmatch(toks[lead]):
        lead += 1
    if lead == len(toks) or not any(t in NO_OPEN for t in toks[:lead]):
        return sentence
    tags, words = toks[:lead], toks[lead:]
    if words[0][-1] in ",;:.!?":
        at = 1
    elif len(words) >= 3:
        at = 2
    else:
        at = len(words)
    return " ".join(words[:at] + tags + words[at:])


def _short_opening(sentence: str) -> bool:
    toks = sentence.split()
    return bool(toks) and toks[0] in NO_OPEN and len(spoken(sentence).split()) <= 2


def sentences(text: str) -> list:
    """Claude's reply as the lines she will speak: S50 applied, a short tagged opening joined to the next sentence,
    the opening rule applied to each line."""
    out, words = [], 0
    for s in _SENT.split(" ".join(text.split())):
        if not spoken(s) and not TAG.search(s):
            continue
        keep, room = [], _LIMIT["words"] - words
        for tok in s.split():
            if not TAG.fullmatch(tok):
                if room == 0:
                    break
                room -= 1
            keep.append(tok)
        words = _LIMIT["words"] - room
        if keep:
            out.append(" ".join(keep))
        if len(out) == _LIMIT["sentences"] or room == 0:
            break
    lines = []
    for s in out:
        if lines and _short_opening(lines[-1]):
            lines[-1] = f"{lines[-1]} {s}"
        else:
            lines.append(s)
    return [open_rule(s) for s in lines]
