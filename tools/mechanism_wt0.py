"""WT0 of the mechanism search's amendment WT (research/mechanism/measurements/word-timing-fallback.md §5): the
outcome-blind counts on splits_v3 train people that are fully defined without new data. Aggregates only, printed as
JSON; no transcript text, word or per-unit row is written anywhere.

Counted: segments with untimed words and the speech time the whole-segment rule adds; timed non-speech tokens by
type; transcript bleed (her words matching his within 0.2 s while both are speaking); and reply onsets (the first
timed word of a segment whose previous word, by either person, was the partner's) with >= 3.3 s of the person's WT
silence before the padded start, under WT's default g_off = 0.8 s, before any type filter (the backchannel lexicon
is not yet given). Not counted, and why: g_on/g_off (the JawDrop threshold is not given), types and the per-spec
units (the lexicons are not given).
    uv run python -m tools.mechanism_wt0
"""
from __future__ import annotations

import collections
import json
import re

import numpy as np

from engine.dyads import fit_lambda as FL

P_W, MERGE, SIL_ONSET, G_OFF, BLEED_S = 0.10, 0.30, 3.3, 0.8, 0.2


def segments(path) -> list:
    return [json.loads(x) for x in path.with_suffix(".jsonl").read_text().splitlines() if x.strip()]


def intervals(segs) -> tuple:
    """(merged WT speech intervals, timed-word time, extra time from untimed segments)."""
    iv, extra_segs = [], []
    for s in segs:
        ws = s.get("words", [])
        untimed = any(w.get("start") is None or w.get("end") is None for w in ws)
        for w in ws:
            if w.get("start") is not None and w.get("end") is not None:
                iv.append((float(w["start"]) - P_W, float(w["end"]) + P_W))
        if untimed and s.get("start") is not None and s.get("end") is not None:
            extra_segs.append((float(s["start"]), float(s["end"])))
    def merge(xs):
        out = []
        for a, b in sorted(xs):
            if out and a - out[-1][1] < MERGE:
                out[-1][1] = max(out[-1][1], b)
            else:
                out.append([a, b])
        return out
    words_only = merge(iv)
    full = merge(iv + extra_segs)
    tw = sum(b - a for a, b in words_only)
    return full, tw, sum(b - a for a, b in full) - tw


def main() -> int:
    paths, _ = FL.train_paths()
    by = collections.defaultdict(list)
    for p in paths:
        by[p.stem.rsplit("_P", 1)[0]].append(p)
    c = collections.Counter()
    nonspeech = collections.Counter()
    timed_s = extra_s = 0.0
    for _, ps in sorted(by.items()):
        if len(ps) != 2:
            continue
        people = [segments(p) for p in sorted(ps)]
        ivs = []
        for segs in people:
            iv, tw, ex = intervals(segs)
            ivs.append(iv)
            timed_s += tw
            extra_s += ex
            for s in segs:
                c["segments"] += 1
                ws = s.get("words", [])
                if any(w.get("start") is None or w.get("end") is None for w in ws):
                    c["segments_with_untimed_words"] += 1
                for w in ws:
                    t = str(w.get("word", ""))
                    if w.get("start") is not None and not re.search(r"[A-Za-z0-9]", t):
                        nonspeech[t[:12]] += 1
                    elif w.get("start") is not None and re.fullmatch(r"[\[\(<].*[\]\)>]", t.strip()):
                        nonspeech[re.sub(r"[^a-z]", "", t.lower())[:12] or "bracketed"] += 1
        # bleed: her timed words that match one of his within 0.2 s, at times both have speech
        timed = [[(float(w["start"]), re.sub(r"[^a-z']", "", str(w["word"]).lower())) for s in segs
                  for w in s.get("words", []) if w.get("start") is not None] for segs in people]
        for a, b in ((0, 1), (1, 0)):
            starts = np.array([t for t, _ in timed[b]]) if timed[b] else np.zeros(0)
            for t, w in timed[a]:
                c["words"] += 1
                if starts.size:
                    j = np.flatnonzero(np.abs(starts - t) <= BLEED_S)
                    if any(timed[b][k][1] == w and w for k in j):
                        c["bleed_words"] += 1
        # reply onsets with >= 3.3 s of own WT silence before the padded start (g_off default)
        allw = sorted([(float(w["start"]), k) for k, segs in enumerate(people) for s in segs
                       for w in s.get("words", []) if w.get("start") is not None])
        for k, segs in enumerate(people):
            for s in segs:
                ws = [w for w in s.get("words", []) if w.get("start") is not None]
                if not ws:
                    continue
                t0 = float(ws[0]["start"])
                prev = [who for t, who in allw if t < t0]
                if not prev or prev[-1] == k:
                    continue
                c["reply_onsets"] += 1
                start = t0 - P_W
                quiet = all(b + G_OFF <= start - SIL_ONSET or a >= start for a, b in ivs[k])
                if quiet and start >= SIL_ONSET:
                    c["reply_onsets_3p3s_silent"] += 1
    c["conversations"] = len([1 for v in by.values() if len(v) == 2])
    print(json.dumps({
        "train_files": len(paths), **dict(c),
        "share_segments_untimed": round(c["segments_with_untimed_words"] / max(c["segments"], 1), 4),
        "timed_speech_h": round(timed_s / 3600, 1), "extra_speech_from_untimed_segments_h": round(extra_s / 3600, 2),
        "share_bleed_words": round(c["bleed_words"] / max(c["words"], 1), 5),
        "share_reply_onsets_3p3s_silent": round(c["reply_onsets_3p3s_silent"] / max(c["reply_onsets"], 1), 4),
        "nonspeech_token_types": dict(nonspeech.most_common(15)),
        "not_counted": {"g_on, g_off": "the JawDrop rise threshold is not given",
                        "types, per-spec units, laugh share": "the lexicons are not given"}}))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
