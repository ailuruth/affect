"""The VAD crosstalk check that comes first for every mechanism hand-off (research/mechanism/measurements/after-q41.md
§1): outcome-blind, splits_v3 train, aggregates only. Per stratum, the share of the partner's timed-word time during
which the listener's VAD is on while the listener has no timed word. Above 10 % in a stratum, that stratum uses WT as
primary for every spec, decided before sealing. Pooled share (the rule's number) plus the per-listener-interaction
p50 / p90. Grid: 10 ms.
    uv run python -m tools.mechanism_crosstalk
"""
from __future__ import annotations

import collections
import json

import numpy as np

from engine.dyads import fit_lambda as FL
from engine.dyads.fetch_vad import vad_path
from tools.mechanism_wt0 import intervals, segments

STEP = 0.01
LIMIT = 0.10


def mask(iv, n: int) -> np.ndarray:
    m = np.zeros(n, bool)
    for a, b in iv:
        i, j = max(0, int(round(a / STEP))), min(n, int(round(b / STEP)))
        if j > i:
            m[i:j] = True
    return m


def crosstalk(partner_words, listener_words, listener_vad, span_s: float) -> tuple:
    """(seconds of partner word time with listener VAD on and no listener word, seconds of partner word time)."""
    n = int(np.ceil(span_s / STEP)) + 1
    pw = mask(partner_words, n)
    hit = pw & mask(listener_vad, n) & ~mask(listener_words, n)
    return float(hit.sum() * STEP), float(pw.sum() * STEP)


def main() -> int:
    paths, _ = FL.train_paths()
    by = collections.defaultdict(list)
    for p in paths:
        by[p.stem.rsplit("_P", 1)[0]].append(p)
    num, den, per = collections.Counter(), collections.Counter(), collections.defaultdict(list)
    missing = 0
    for _, ps in sorted(by.items()):
        if len(ps) != 2:
            continue
        ps = sorted(ps)
        stratum = ps[0].parent.parent.name
        people = [segments(p) for p in ps]
        words = [intervals(s)[0] for s in people]
        vads = []
        for p in ps:
            vp = vad_path(p.parent.parent.name, p.parent.name, p.stem)
            vads.append([tuple(x) for x in json.loads(vp.read_text())] if vp.exists() else None)
        ends = [b for iv in words + [v for v in vads if v] for _, b in iv]
        if not ends:
            continue
        span = max(ends)
        for k in (0, 1):
            if vads[k] is None:
                missing += 1
                continue
            h, d = crosstalk(words[1 - k], words[k], vads[k], span)
            if d <= 0:
                continue
            num[stratum] += h
            den[stratum] += d
            per[stratum].append(h / d)
    out = {s: {"pooled_share": round(num[s] / den[s], 4), "partner_word_hours": round(den[s] / 3600, 1),
               "listener_interactions": len(per[s]),
               "p50_p90": [round(float(v), 4) for v in np.percentile(per[s], [50, 90])],
               "wt_primary": bool(num[s] / den[s] > LIMIT)} for s in sorted(den)}
    print(json.dumps({"train_files": len(paths), "missing_vad": missing, "limit": LIMIT, **out}))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
