"""Words, speech and turns at the live clock, from released timings (research/data-prep/seamless-spec.md §words).

- Released transcript (.jsonl segments with timed words) and released VAD (.jsonl {start, end}) are parsed with the
  same guards as engine/dyads/loader.py: a VAD row with any key other than start and end, or a non-number, is
  refused (D154).
- Speech per 100-ms frame = VAD ∪ timed words (D154), as M6 computes it (tools/mech/m6_stage_a.speech_frames).
- Turn structure from both people's speech: per frame, who speaks (none, A, B, both), the floor holder (the last
  sole speaker), and events: A's or B's speech onsets and offsets, floor transfers, gaps (silence between different
  sole speakers), pauses (silence within one holder), overlaps, and short within-overlap segments of the non-holder
  (backchannel candidates: < 1 s, the holder keeps the floor). Candidates are timing facts, not labels.
"""
from __future__ import annotations

import json

import numpy as np

from training.data.common import FRAME_S

VAD_KEYS = frozenset({"start", "end"})
BACKCHANNEL_MAX_S = 1.0


def parse_vad(text: str) -> list:
    out = []
    for line in text.splitlines():
        if not line.strip():
            continue
        row = json.loads(line)
        if not isinstance(row, dict) or set(row) - VAD_KEYS:
            raise PermissionError(f"VAD row with fields other than start and end: {sorted(set(row) - VAD_KEYS)}")
        if not all(isinstance(row.get(k), (int, float)) and not isinstance(row.get(k), bool) for k in VAD_KEYS):
            raise PermissionError("VAD row with a non-numeric start or end")
        out.append((float(row["start"]), float(row["end"])))
    return out


def parse_transcript(text: str) -> list:
    """[{start, end, transcript, words: [{word, start, end, score}]}] as released (untimed words keep None)."""
    segs = []
    for line in text.splitlines():
        if line.strip():
            s = json.loads(line)
            segs.append({"start": s.get("start"), "end": s.get("end"), "transcript": s.get("transcript", ""),
                         "words": [{"word": w.get("word"), "start": w.get("start"), "end": w.get("end"),
                                    "score": w.get("score")} for w in s.get("words", [])]})
    return segs


def timed_words(segs: list) -> list:
    return [(float(w["start"]), float(w["end"]), w["word"]) for s in segs for w in s["words"]
            if w.get("start") is not None and w.get("end") is not None]


def speech_frames(words, vad, n: int, step: float = FRAME_S) -> np.ndarray:
    """VAD ∪ words on n frames (tools/mech/m6_stage_a.speech_frames, the same rounding)."""
    m = np.zeros(n, bool)
    for iv in list(words) + list(vad):
        a, b = iv[0], iv[1]
        i, j = max(0, int(a / step)), min(n, int(np.ceil(b / step)))
        if j > i:
            m[i:j] = True
    return m


def runs(m: np.ndarray) -> list:
    """(start, end) frame indices of True runs, end exclusive."""
    d = np.diff(np.r_[0, m.astype(np.int8), 0])
    return list(zip(np.flatnonzero(d == 1), np.flatnonzero(d == -1)))


def turns(sa: np.ndarray, sb: np.ndarray, step: float = FRAME_S) -> dict:
    """Per-frame turn state for speech masks sa, sb of equal length.
    who: 0 none, 1 A only, 2 B only, 3 both. floor: 0 none yet, 1 A, 2 B (last sole speaker).
    silence_kind: 0 speech, 1 pause (silence, same holder resumes), 2 gap (silence, the other one takes over),
    3 silence before the first or after the last sole speech. bc_a / bc_b: frames of backchannel candidates."""
    n = len(sa)
    who = sa.astype(np.int8) + 2 * sb.astype(np.int8)
    floor = np.zeros(n, np.int8)
    cur = 0
    for t in range(n):
        if who[t] in (1, 2):
            cur = who[t]
        floor[t] = cur
    kind = np.zeros(n, np.int8)
    for a, b in runs(who == 0):
        before = floor[a - 1] if a > 0 else 0
        after = next((int(who[t]) for t in range(b, n) if who[t] in (1, 2)), 0)
        kind[a:b] = 3 if before == 0 or after == 0 else (1 if before == after else 2)
    lim = int(round(BACKCHANNEL_MAX_S / step))
    bc = {}
    for me, other, code in ((sa, sb, 1), (sb, sa, 2)):
        m = np.zeros(n, bool)
        for a, b in runs(me):
            holder = floor[a - 1] if a > 0 else 0
            resumes = b < n and floor[min(b, n - 1)] != code
            if b - a <= lim and holder not in (0, code) and other[max(a - 1, 0):b + 1].any() and resumes:
                m[a:b] = True
        bc[code] = m
    return {"who": who, "floor": floor, "silence_kind": kind, "bc_a": bc[1], "bc_b": bc[2]}
