"""Stage A of the coupling pretest (research/mechanism/to-test/coupling-pretest.md; measurements/coupling-pretest.md):
the human ranges, outcome-blind, on the splits_v3 train side, aggregates only. Per listener-interaction: speaking share
(the person's speech time over the interaction's span), turn length (s and words; a turn is a maximal run of one
person's words between the partner's), and the backchannel-like share of turns (wt0-lists.md: <= 3 tokens, all in
INTERJ ∪ YES ∪ NO ∪ {<laugh>}). Speech by VAD ∪ words (primary since Q41, D154) and by words only (WT), per stratum;
quantiles p10, p50, p90 over listener-interactions.
    uv run python -m tools.mechanism_couple_a
"""
from __future__ import annotations

import collections
import json

import numpy as np

from engine.dyads import fit_lambda as FL
from engine.dyads.fetch_vad import vad_path
from tools.mechanism_wt0 import intervals, segments
from tools.mechanism_wt0b import BC, norm_tokens


def merge(iv, gap: float = 0.30) -> list:
    out = []
    for a, b in sorted(tuple(x) for x in iv):
        if out and a - out[-1][1] < gap:
            out[-1][1] = max(out[-1][1], b)
        else:
            out.append([a, b])
    return out


def turns(people) -> dict:
    allw = sorted([(float(w["start"]), float(w["end"]), str(w["word"]), k) for k, segs in enumerate(people)
                   for s in segs for w in s.get("words", []) if w.get("start") is not None and w.get("end") is not None])
    out, cur = {0: [], 1: []}, None
    for s, e, w, k in allw:
        if cur is not None and cur[3] == k:
            cur[1], cur[2] = e, cur[2] + [w]
        else:
            if cur is not None:
                out[cur[3]].append(cur)
            cur = [s, e, [w], k]
    if cur is not None:
        out[cur[3]].append(cur)
    return out


def q(x) -> list:
    return [round(float(v), 3) for v in np.percentile(x, [10, 50, 90])] if len(x) else None


def main() -> int:
    paths, _ = FL.train_paths()
    by = collections.defaultdict(list)
    for p in paths:
        by[p.stem.rsplit("_P", 1)[0]].append(p)
    rows = collections.defaultdict(lambda: collections.defaultdict(list))
    no_vad = 0
    for _, ps in sorted(by.items()):
        if len(ps) != 2:
            continue
        ps = sorted(ps)
        stratum = ps[0].parent.parent.name
        people = [segments(p) for p in ps]
        span_end = max([float(s["end"]) for segs in people for s in segs if s.get("end") is not None] or [0.0])
        if span_end <= 0:
            continue
        tt = turns(people)
        for k, p in enumerate(ps):
            wt, _, _ = intervals(people[k])
            vp = vad_path(p.parent.parent.name, p.parent.name, p.stem)
            vad = [tuple(x) for x in json.loads(vp.read_text())] if vp.exists() else None
            no_vad += vad is None
            for mode, iv in (("vad_words", merge(list(wt) + (vad or [])) if vad is not None else None), ("words", wt)):
                if iv is None:
                    continue
                rows[(stratum, mode)]["speaking_share"].append(sum(b - a for a, b in iv) / span_end)
            ts = tt[k]
            if ts:
                rows[(stratum, "words")]["turn_s_median"].append(float(np.median([e - s for s, e, _, _ in ts])))
                rows[(stratum, "words")]["turn_words_median"].append(float(np.median([len(w) for _, _, w, _ in ts])))
                bc = [len(t := norm_tokens(w)) <= 3 and all(x in BC for x in t) for _, _, w, _ in ts]
                rows[(stratum, "words")]["backchannel_share"].append(float(np.mean(bc)))
    out = {f"{s}/{m}": {k: {"n": len(v), "p10_p50_p90": q(v)} for k, v in d.items()} for (s, m), d in rows.items()}
    print(json.dumps({"train_files": len(paths), "files_without_vad": no_vad, **out}))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
