"""M6 stage A, outcome-blind set-up counts on the splits_v3 train side (research/mechanism/measurements/state-uptake.md
§1, §5, §7; aggregates only). Voice onsets (V): on 100-ms frames, the first frame of her speech (VAD union timed words,
D154) after at least one frame without it. Per stratum: V onsets in all; per interaction, the onset rate (per minute
of interaction); the within-person p10-p90 range of those rates across her interactions (people with >= 3
interactions), whose median over people sets m (10 % of it). Face onsets (F) need the HMM fit and come separately.
    uv run python -m tools.mech.m6_stage_a
"""
from __future__ import annotations

import collections
import json

import numpy as np

from engine.dyads import fit_lambda as FL
from engine.dyads.calibrate import person_of
from engine.dyads.fetch_vad import vad_path
from tools.mechanism_wt0 import segments

STEP = 0.1


def speech_frames(words, vad, n: int) -> np.ndarray:
    m = np.zeros(n, bool)
    for a, b in list(words) + list(vad):
        i, j = max(0, int(a / STEP)), min(n, int(np.ceil(b / STEP)))
        if j > i:
            m[i:j] = True
    return m


def onsets(m: np.ndarray) -> int:
    return int(np.sum(m[1:] & ~m[:-1]) + (1 if len(m) and m[0] else 0))


def main() -> int:
    paths, _ = FL.train_paths()
    rates = collections.defaultdict(lambda: collections.defaultdict(list))
    total = collections.Counter()
    for p in paths:
        stratum = p.parent.parent.name
        dur = len(np.load(p, allow_pickle=False)["hi30"]) / 30.0
        if dur < 60:
            continue
        segs = segments(p)
        words = [(float(w["start"]), float(w["end"])) for s in segs for w in s.get("words", [])
                 if w.get("start") is not None and w.get("end") is not None]
        vp = vad_path(p.parent.parent.name, p.parent.name, p.stem)
        vad = [tuple(x) for x in json.loads(vp.read_text())] if vp.exists() else []
        n = int(dur / STEP)
        k = onsets(speech_frames(words, vad, n))
        total[stratum] += k
        rates[stratum][person_of(p.stem)].append(k / (dur / 60.0))
    out = {}
    for s, by in rates.items():
        ranges = [float(np.percentile(r, 90) - np.percentile(r, 10)) for r in by.values() if len(r) >= 3]
        allr = [x for r in by.values() for x in r]
        out[s] = {"V_onsets": total[s], "interactions": len(allr), "people": len(by),
                  "people_ge3_interactions": len(ranges),
                  "rate_per_min_p10_p50_p90": [round(float(v), 2) for v in np.percentile(allr, [10, 50, 90])],
                  "within_person_p10_p90_range_median": round(float(np.median(ranges)), 3) if ranges else None,
                  "m_rate_shift_per_min (10 %)": round(0.1 * float(np.median(ranges)), 4) if ranges else None}
    print(json.dumps(out))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
