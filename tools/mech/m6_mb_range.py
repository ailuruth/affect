"""M6 stage A: the data range behind m_b, by the search session's definition (research/mechanism/to-test/state-uptake.md,
"Answer to stage A part 1", 2026-11-30T19:42Z). Outcome-blind; splits_v3 train; aggregates only; words only.
- A qualifying onset: her voice onset (first 100-ms frame of her VAD union timed-word speech after >= 1 frame without),
  followed by >= 3 of her own words within 3 s, with >= 2 of his completed segments (his transcript segments ending
  before the onset) in the preceding 30 s.
- Matching: her words in those 3 s and each of his completed segments, embedded with the engine's e64 (MiniLM and the
  64-d projection in use, engine/boundary/embed.py); cosine similarity.
- "Follows the latest": the most similar segment is his most recent completed one.
- Per interaction: s_i, the share of qualifying onsets that follow the latest.
- People with >= 3 interactions that each have >= 20 qualifying onsets. Within each person, the variance of s_i across
  interactions minus the mean binomial variance s_i(1 - s_i)/n_i; the person's p10-p90 range is 2.563 x its square
  root. The range used is the median over people. If the corrected variance is <= 0 for most people, that is reported
  (Q3b then undecidable in these data).
    uv run python -m tools.mech.m6_mb_range
"""
from __future__ import annotations

import collections
import json

import numpy as np

from engine.boundary import embed as EMB
from engine.dyads import fit_lambda as FL
from engine.dyads.calibrate import person_of
from engine.dyads.fetch_vad import vad_path
from tools.mech.m6_stage_a import STEP, speech_frames
from tools.mechanism_wt0 import segments

WIN, HER_S, MIN_WORDS, MIN_SEGS = 30.0, 3.0, 3, 2


def unit_rows(E: np.ndarray) -> np.ndarray:
    return E / np.maximum(np.linalg.norm(E, axis=1, keepdims=True), 1e-9)


def main() -> int:
    paths, _ = FL.train_paths()
    by = collections.defaultdict(list)
    for p in paths:
        by[p.stem.rsplit("_P", 1)[0]].append(p)
    model = EMB.load()
    s_i = collections.defaultdict(lambda: collections.defaultdict(list))   # stratum -> person -> [(s, n)]
    n_q = collections.Counter()
    for _, ps in sorted(by.items()):
        if len(ps) != 2:
            continue
        stratum = ps[0].parent.parent.name
        people = [segments(p) for p in sorted(ps)]
        for k, p in enumerate(sorted(ps)):
            her, his = people[k], people[1 - k]
            words = sorted((float(w["start"]), float(w["end"]), str(w["word"])) for s in her
                           for w in s.get("words", []) if w.get("start") is not None and w.get("end") is not None)
            if not words:
                continue
            vp = vad_path(p.parent.parent.name, p.parent.name, p.stem)
            vad = [tuple(x) for x in json.loads(vp.read_text())] if vp.exists() else []
            n = int(max(words[-1][1], max((b for _, b in vad), default=0)) / STEP) + 2
            m = speech_frames([(a, b) for a, b, _ in words], vad, n)
            on = np.flatnonzero(m[1:] & ~m[:-1]) + 1
            hs = [(float(s["start"]), float(s["end"]), " ".join(str(w.get("word", "")) for w in s.get("words", [])))
                  for s in his if s.get("end") is not None and s.get("words")]
            rows = []
            for f in on:
                t = f * STEP
                hw = [w for a, b, w in words if t <= a < t + HER_S]
                prev = [(e, txt) for _, e, txt in hs if t - WIN <= e < t and txt.strip()]
                if len(hw) >= MIN_WORDS and len(prev) >= MIN_SEGS:
                    rows.append((" ".join(hw), [txt for _, txt in sorted(prev)]))
            if not rows:
                continue
            texts = [r[0] for r in rows] + [t for r in rows for t in r[1]]
            E = unit_rows(EMB.project(EMB.embed(model, texts)))
            her_e, k0, latest = E[: len(rows)], len(rows), []
            for i, (_, segs) in enumerate(rows):
                S = E[k0: k0 + len(segs)]
                k0 += len(segs)
                latest.append(int(np.argmax(S @ her_e[i])) == len(segs) - 1)
            s_i[stratum][person_of(p.stem)].append((float(np.mean(latest)), len(latest)))
            n_q[stratum] += len(latest)
    out = {}
    for stratum, people in s_i.items():
        ranges, nonpos, kept = [], 0, 0
        for rows in people.values():
            rows = [(s, k) for s, k in rows if k >= 20]
            if len(rows) < 3:
                continue
            kept += 1
            s = np.array([r[0] for r in rows])
            k = np.array([r[1] for r in rows])
            v = float(np.var(s, ddof=1) - np.mean(s * (1 - s) / k))
            if v <= 0:
                nonpos += 1
                continue
            ranges.append(2.563 * np.sqrt(v))
        allshares = [s for rows in people.values() for s, k in rows if k >= 20]
        out[stratum] = {"qualifying_onsets": n_q[stratum], "people_kept": kept,
                        "people_corrected_variance_le0": nonpos,
                        "share_follows_latest_p10_p50_p90": [round(float(v), 3) for v in np.percentile(allshares, [10, 50, 90])] if allshares else None,
                        "within_person_range_median": round(float(np.median(ranges)), 4) if ranges else None,
                        "m_b (10 %)": round(0.1 * float(np.median(ranges)), 4) if ranges else None,
                        "undecidable": bool(kept and nonpos > kept / 2)}
    print(json.dumps(out))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
