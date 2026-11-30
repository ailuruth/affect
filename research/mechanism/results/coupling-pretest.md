# Result: coupling-pretest

**Status (2026-11-30T13:33:17Z):** stage A done on the Mac (outcome-blind, aggregates only). Nothing is sealed.
- Stages C and D run on the operator's training cloud, which he starts himself (D155 point 6). Stage D also waits for his amendment on Seamless raw audio, and arm L for Q44.
- Stage A's "stage-1 sample counts" (the Full-Duplex-Bench sets) are not counted yet. They need the published benchmark files, which are downloaded once for the operator's own measurement (D155 point 3).

## Stage A: human ranges (splits_v3 train, tools/mechanism_couple_a.py)

- **Data:** 21,490 train files, every one with VAD (D154). 32 s, 0.17 GB.
- **Speech by VAD ∪ words** (primary since Q41) and by words only (WT); merged across gaps under 0.30 s.
- **Turns:** maximal runs of one person's timed words between the partner's.
- **Backchannel-like turn:** ≤ 3 tokens, all in INTERJ ∪ YES ∪ NO ∪ {<laugh>} (wt0-lists.md).
- **Statistics:** each row is p10 / p50 / p90 over listener-interactions.

| Quantity | Naturalistic | Improvised |
|---|---|---|
| speaking share, VAD ∪ words | 0.163 / 0.442 / 0.662 (n 9,038) | 0.291 / 0.519 / 0.706 (n 12,340) |
| speaking share, words only | 0.149 / 0.404 / 0.609 | 0.269 / 0.479 / 0.652 |
| median turn length (s) | 0.36 / 0.94 / 9.36 (n 8,953) | 0.35 / 0.56 / 2.19 (n 12,299) |
| median turn length (words) | 1 / 3 / 14 | 1 / 2 / 6.5 |
| backchannel-like share of turns | 0.000 / 0.125 / 0.357 | 0.026 / 0.135 / 0.322 |

**Reading:**
- VAD adds 3–4 points of speaking share over words alone, from the untranscribed vocalisations WT misses.
- Improvised turns are shorter and more evenly shared than naturalistic ones.
- H1's "human speaking-share range" is about 0.16–0.66 naturalistic and 0.29–0.71 improvised (p10–p90).
