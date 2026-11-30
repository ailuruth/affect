"""history-bottleneck WT0, redone with the spec's unit (measurements/wt0-lists.md §6; history-bottleneck §2): the end
of each of his transcript segments (each JSONL line, including those after which he goes on), with the listener not
speaking at the end, no listener WT speech on [end, end + 5.0 s + g_on), listener silence for g_off before the end, and
at least 2 s of listening-only frames in [start - 5 s, start). Types by the next timed word after the end: his within
the 1-s turn gap (continuation), hers (turn-taking), else pre-silence. Per stratum, all and >= 60 s elapsed.
H4 on these units: return at θ (an earlier eligible segment of his >= 180 s back with e64 cosine >= θ), with a match
(one under 180 s back as close), and the share of return pairs (the closest far pair) whose content-word sets overlap
by >= 2 words. e64: the projection now on this Mac (splits_v2 fit) until the v3 refit. Aggregates only.
    uv run python -m tools.mechanism_wt0_hist2
"""
from __future__ import annotations

import collections
import json

import numpy as np

from engine.boundary import embed as EMB
from engine.dyads import fit_lambda as FL
from tools.mechanism_wt0 import intervals, segments
from tools.mechanism_wt0_h4 import BACK_S, STOP, content_words, greet_close
from tools.mechanism_wt0b import INTERJ, NO, YES, norm_tokens

G_ON, G_OFF, TURN_GAP = 0.635, 0.647, 1.0
THETAS = (0.5, 0.6, 0.7, 0.8)


def listening_only(t0: float, t1: float, iv) -> float:
    """Seconds of [t0, t1) clear of the listener's speech intervals widened by g_on before and g_off after."""
    t0 = max(t0, 0.0)
    if t1 <= t0:
        return 0.0
    grid = np.arange(t0, t1, 0.1)
    busy = np.zeros(len(grid), bool)
    for a, b in iv:
        busy |= (grid >= a - G_ON) & (grid < b + G_OFF)
    return float((~busy).sum()) * 0.1


def cwords(tok) -> set:
    return {t for t in tok if t != "<laugh>" and len(t) >= 3 and t.replace("'", "").replace("-", "").isalpha()
            and t not in INTERJ | YES | NO | STOP}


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
        stratum = ps[0].parent.parent.name
        people = [segments(p) for p in sorted(ps)]
        ivs = [intervals(s)[0] for s in people]
        words = [sorted(float(w["start"]) for s in segs for w in s.get("words", []) if w.get("start") is not None)
                 for segs in people]
        for him in (0, 1):
            lis_iv, lis_w, his_w = ivs[1 - him], np.array(words[1 - him]), np.array(words[him])
            segs = [s for s in people[him] if s.get("start") is not None and s.get("end") is not None]
            segs.sort(key=lambda s: float(s["end"]))
            toks = [norm_tokens(w.get("word", "") for w in s.get("words", [])) for s in segs]
            elig = [content_words(t) >= 4 and not greet_close(t) for t in toks]
            idx = [i for i, e in enumerate(elig) if e]
            E = None
            if idx:
                E = EMB.project(EMB.embed(model, [" ".join(toks[i]) for i in idx]))
                E = E / np.maximum(np.linalg.norm(E, axis=1, keepdims=True), 1e-9)
            pos = {i: j for j, i in enumerate(idx)}
            for i, s in enumerate(segs):
                st, en = float(s["start"]), float(s["end"])
                if any(a <= en < b for a, b in lis_iv):
                    continue                                  # she is speaking at the end
                if any(a < en + 5.0 + G_ON and b > en - G_OFF for a, b in lis_iv):
                    continue                                  # her speech after the end, or within g_off before
                if listening_only(st - 5.0, st, lis_iv) < 2.0:
                    continue
                nh = his_w[his_w > en]
                nl = lis_w[lis_w > en]
                first_h = nh[0] if nh.size else np.inf
                first_l = nl[0] if nl.size else np.inf
                typ = ("continuation" if first_h < first_l and first_h - en <= TURN_GAP else
                       "turn_taking" if first_l < first_h else "pre_silence")
                for tag in (f"{stratum}", f"{stratum}_ge60s" if en >= 60 else None):
                    if tag:
                        c[f"units_{tag}"] += 1
                        c[f"units_{tag}_{typ}"] += 1
                if i not in pos or E is None:
                    continue
                c[f"eligible_{stratum}"] += 1
                far = [j for j in idx if j < i and float(segs[j]["end"]) <= en - BACK_S]
                near = [j for j in idx if j < i and float(segs[j]["end"]) > en - BACK_S]
                if far:
                    sims = E[[pos[j] for j in far]] @ E[pos[i]]
                    k = int(np.argmax(sims))
                    cf, jf = float(sims[k]), far[k]
                else:
                    cf, jf = -1.0, None
                cn = float((E[[pos[j] for j in near]] @ E[pos[i]]).max()) if near else -1.0
                for th in THETAS:
                    if cf >= th:
                        c[f"return_{th}"] += 1
                        c[f"return_{th}_with_match"] += cn >= th
                        c[f"return_{th}_overlap2"] += len(cwords(toks[i]) & cwords(toks[jf])) >= 2
    out = dict(c)
    for th in THETAS:
        n = c[f"return_{th}"]
        out[f"return_{th}_overlap2_share"] = round(c[f"return_{th}_overlap2"] / n, 3) if n else None
    print(json.dumps({"train_files": len(paths), "e64": "splits_v2 projection (D134)", **out}))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
