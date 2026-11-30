"""Unit counts redone with VAD as primary (research/mechanism/measurements/after-q41.md §2; the crosstalk check passed
in both strata), outcome-blind, splits_v3 train, aggregates only.

face-foretells-words (M1, as originally handed off): a turn-taking reply (a turn of the person's words after the
partner's, not the conversation's first words, not a backchannel turn by wt0-lists.md §2); its onset is the first
word's start, moved back to the start of a VAD segment that covers it or ends within the 0.5-s VAD margin before
it; >= 3.3 s with neither VAD speech nor a timed word of the person before the onset; window [-3.0, -0.3) s at least
80 % valid (10-Hz face validity). The per-interaction JawDrop timing check is not applied here (it dropped 310 of
17,478 person-interactions under WT); the projected test count is therefore at most a few per cent high.

history-bottleneck (M2, §2's VAD form, on the spec's unit as in tools/mechanism_wt0_hist2.py): the end e of each of
his transcript segments, with the listener not speaking at e, no listener VAD speech or word on [e, e + 5.5 s), the
listener silent by VAD and words on [e - 0.5 s, e), and at least 2 s of listening-only time in [start - 5 s, start)
(clear of her VAD and words widened by the 0.5-s VAD margin). Type by the next speech after e (his word, or her word or
VAD onset): his within the 1-s turn gap = continuation, hers = turn-taking, else pre-silence. H4's e64 counts are not
redone here.
    uv run python -m tools.mechanism_vad_units
"""
from __future__ import annotations

import collections
import json

import numpy as np

from engine.dyads import fit_lambda as FL
from engine.dyads import loader as Ld
from engine.dyads.fetch_vad import vad_path
from tools.mechanism_wt0 import segments
from tools.mechanism_wt0b import BC, norm_tokens

SIL = 3.3
WIN = (-3.0, -0.3)
MARGIN = 0.5
HB_AFTER, HB_BEFORE = 5.5, 0.5
TURN_GAP = 1.0


def listening_only(t0: float, t1: float, iv, margin: float = MARGIN) -> float:
    t0 = max(t0, 0.0)
    if t1 <= t0:
        return 0.0
    grid = np.arange(t0, t1, 0.1)
    b = np.zeros(len(grid), bool)
    for x, y in iv:
        b |= (grid >= x - margin) & (grid < y + margin)
    return float((~b).sum()) * 0.1


def busy(iv, a: float, b: float) -> bool:
    """Any interval overlapping [a, b)."""
    return any(x < b and y > a for x, y in iv)


def onset(word_start: float, vad) -> float:
    """The first word's start, or the start of a VAD segment covering it or ending within MARGIN before it."""
    t = word_start
    for a, b in vad:
        if a <= word_start and b > word_start - MARGIN and a >= word_start - 30.0:
            t = min(t, a) if b >= word_start or word_start - b <= MARGIN else t
    return t


def turns(people_words) -> dict:
    allw = sorted((s, e, w, k) for k, ws in enumerate(people_words) for s, e, w in ws)
    out, cur = {0: [], 1: []}, None
    for i, (s, e, w, k) in enumerate(allw):
        if cur is not None and cur[3] == k:
            cur[1], cur[2] = e, cur[2] + [w]
        else:
            if cur is not None:
                out[cur[3]].append(tuple(cur))
            cur = [s, e, [w], k, i]
    if cur is not None:
        out[cur[3]].append(tuple(cur))
    return out


def main() -> int:
    paths, _ = FL.train_paths()
    by = collections.defaultdict(list)
    for p in paths:
        by[p.stem.rsplit("_P", 1)[0]].append(p)
    u, hist = collections.Counter(), collections.Counter()
    for _, ps in sorted(by.items()):
        if len(ps) != 2:
            continue
        ps = sorted(ps)
        stratum = ps[0].parent.parent.name
        words, vads, valid, segss = [], [], [], []
        for p in ps:
            segs = segments(p)
            segss.append(sorted((x for x in segs if x.get("start") is not None and x.get("end") is not None),
                                key=lambda x: float(x["end"])))
            words.append(sorted((float(w["start"]), float(w["end"]), str(w["word"])) for s in segs
                                for w in s.get("words", []) if w.get("start") is not None and w.get("end") is not None))
            vp = vad_path(p.parent.parent.name, p.parent.name, p.stem)
            vads.append(sorted(tuple(x) for x in json.loads(vp.read_text())) if vp.exists() else [])
            valid.append(np.asarray(np.load(p, allow_pickle=False)["valid10"], bool))
        tt = turns(words)
        for k in (0, 1):
            speech = [(s, e) for s, e, _ in words[k]] + vads[k]
            for s, e, ws, _, gi in tt[k]:
                if gi == 0:
                    continue
                tok = norm_tokens(ws)
                if len(tok) <= 3 and all(t in BC for t in tok):
                    continue
                t0 = onset(s, vads[k])
                if t0 < SIL or busy(speech, t0 - SIL, t0 - 1e-6):
                    continue
                u[f"silent_replies_{stratum}"] += 1
                w0, w1 = int((t0 + WIN[0]) * 10), int((t0 + WIN[1]) * 10)
                if w0 < 0 or w1 > len(valid[k]) or w1 <= w0 or valid[k][w0:w1].mean() < 0.8:
                    continue
                u[f"units_{stratum}"] += 1
            # history-bottleneck: k listens to the partner's segment ends
            her_on = np.array(sorted([a for a, _ in vads[k]] + [a for a, _, _ in words[k]]))
            his_w = np.array([a for a, _, _ in words[1 - k]])
            for sg in segss[1 - k]:
                st, en = float(sg["start"]), float(sg["end"])
                if busy(speech, en - HB_BEFORE, en + HB_AFTER) or listening_only(st - 5.0, st, speech) < 2.0:
                    continue
                nh, nl = his_w[his_w > en], her_on[her_on > en]
                fh, fl = (nh[0] if nh.size else np.inf), (nl[0] if nl.size else np.inf)
                typ = ("continuation" if fh < fl and fh - en <= TURN_GAP else "turn_taking" if fl < fh else "pre_silence")
                for tag in (stratum, f"{stratum}_ge60s" if en >= 60 else None):
                    if tag:
                        hist[f"units_{tag}"] += 1
                        hist[f"units_{tag}_{typ}"] += 1
    test_files = len(json.loads(Ld.SPLITS.read_text())["files"]["test"])
    n = u["units_naturalistic"] + u["units_improvised"]
    print(json.dumps({"train_files": len(paths), "face_foretells_words": dict(u),
                      "projected_test_units": round(n * test_files / len(paths)), "test_files": test_files,
                      "history_bottleneck": dict(hist)}))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
