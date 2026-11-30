"""WT0's last count for history-bottleneck (spec row H4; measurements/wt0-lists.md §2): return-unit counts at
candidate θ, outcome-blind, splits_v3 train, aggregates only.

A history unit (his turn end with the listener silent under WT, as tools/mechanism_wt0b.py; g_on 0.635 s and g_off
0.647 s from that run) is a **return** at θ if an earlier turn of his in the same interaction, >= 180 s back, has
cosine >= θ with it in e64, both having >= 4 content words and neither a greeting or closing (GREET_CLOSE). Its
**match** exists if an earlier turn of his under 180 s back is as close (cosine >= θ). e64 here is the projection on
this Mac now (fitted on splits_v2, D134); the splits_v3 one follows the pipeline and the counts can be redone.
    uv run python -m tools.mechanism_wt0_h4
"""
from __future__ import annotations

import collections
import json

import numpy as np

from engine.boundary import embed as EMB
from engine.dyads import fit_lambda as FL
from tools.mechanism_wt0 import intervals, segments
from tools.mechanism_wt0b import BC, INTERJ, NO, YES, norm_tokens

G_ON, G_OFF = 0.635, 0.647
THETAS = (0.5, 0.6, 0.7, 0.8, 0.9)
BACK_S = 180.0
# NLTK 3.8 English stopwords, verbatim (wt0-lists.md §2: copied as a constant; NLTK is not imported)
STOP = frozenset("""i me my myself we our ours ourselves you you're you've you'll you'd your yours yourself
yourselves he him his himself she she's her hers herself it it's its itself they them their theirs themselves what
which who whom this that that'll these those am is are was were be been being have has had having do does did doing
a an the and but if or because as until while of at by for with about against between into through during before
after above below to from up down in out on off over under again further then once here there when where why how all
any both each few more most other some such no nor not only own same so than too very s t can will just don don't
should should've now d ll m o re ve y ain aren aren't couldn couldn't didn didn't doesn doesn't hadn hadn't hasn
hasn't haven haven't isn isn't ma mightn mightn't mustn mustn't needn needn't shan shan't shouldn shouldn't wasn
wasn't weren weren't won won't wouldn wouldn't""".split())
assert len(STOP) == 179, len(STOP)
GREET_CLOSE = ("hi", "hello", "hey", "nice to meet you", "how are you", "how's it going", "good morning",
               "good afternoon", "good evening", "bye", "goodbye", "see you", "take care", "thank you", "thanks",
               "nice talking", "nice to talk", "it was nice", "have a good")


def content_words(tok) -> int:
    return sum(1 for t in tok if t != "<laugh>" and len(t) >= 3 and t.replace("'", "").replace("-", "").isalpha()
               and t not in INTERJ | YES | NO | STOP)


def greet_close(tok) -> bool:
    s = " " + " ".join(tok) + " "
    return len(tok) < 8 and any(f" {p} " in s for p in GREET_CLOSE)


def turns_of(people):
    allw = sorted([(float(w["start"]), float(w["end"]), str(w["word"]), k) for k, segs in enumerate(people)
                   for s in segs for w in s.get("words", []) if w.get("start") is not None and w.get("end") is not None])
    out = {0: [], 1: []}
    cur = None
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


def main() -> int:
    paths, _ = FL.train_paths()
    by = collections.defaultdict(list)
    for p in paths:
        by[p.stem.rsplit("_P", 1)[0]].append(p)
    model = EMB.load()
    c = collections.Counter()
    for _, ps in sorted(by.items()):
        if len(ps) != 2:
            continue
        people = [segments(p) for p in sorted(ps)]
        ivs = [intervals(s)[0] for s in people]
        tt = turns_of(people)
        for him in (0, 1):
            lis = ivs[1 - him]
            turns = [(s, e, norm_tokens(ws)) for s, e, ws, _ in tt[him]]
            ok = [content_words(t) >= 4 and not greet_close(t) for _, _, t in turns]
            idx = [i for i, o in enumerate(ok) if o]
            if not idx:
                continue
            E = EMB.project(EMB.embed(model, [" ".join(turns[i][2]) for i in idx]))
            E = E / np.maximum(np.linalg.norm(E, axis=1, keepdims=True), 1e-9)
            pos = {i: j for j, i in enumerate(idx)}
            for i, (s, e, tok) in enumerate(turns):
                if any(a < e + 5.0 + G_ON and b > e - G_OFF for a, b in lis):
                    continue
                c["units"] += 1
                if i not in pos:
                    continue
                c["units_eligible_for_return"] += 1
                far = [pos[j] for j in idx if j < i and turns[j][1] <= e - BACK_S]
                near = [pos[j] for j in idx if j < i and turns[j][1] > e - BACK_S]
                cf = float((E[far] @ E[pos[i]]).max()) if far else -1.0
                cn = float((E[near] @ E[pos[i]]).max()) if near else -1.0
                for th in THETAS:
                    if cf >= th:
                        c[f"return_at_{th}"] += 1
                        c[f"return_with_match_at_{th}"] += cn >= th
    print(json.dumps({"train_files": len(paths), "e64": "splits_v2 projection (D134)", **dict(c)}))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
