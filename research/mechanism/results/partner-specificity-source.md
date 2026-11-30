# Result: partner-specificity-source

**Status (2026-11-30T10:22:39Z):** stage A in progress (outcome-blind, splits_v3, aggregates only). Nothing is sealed or fitted. Q41 is unanswered, so WT is the speech timing (g_on 0.635 s, g_off 0.647 s).

## Stage A, part 1: units, thinning, matched-S, strata and the partner graph

Run by tools/mechanism_ps_a.py: 19,491 splits_v3 train files and 602 test files on this Mac, while the v3 transfer is still running. 2.4 min, 3.9 GB.

**Readings to confirm** (stated, not assumed):
- **Thinning:** units are kept earliest first by window end, so no two kept full spans [segment start − 20 s, end + 4.0 s + g_on) overlap.
- **Face-laugh share:** counts the *listener's* laugh onsets within ±2 s of the window [end + 0.3, end + 4.0).
- **Person key:** splits_v3's numeric ID (P0049A and P0049 are one person).
- **relationships.csv:** read as vendor_id + int(session_id) → `relationship`. `relationship_detail` is never read.

| Count | Train | Test |
|---|---|---|
| face units before the baseline rule | 161,224 | 3,649 |
| face units (≥ 5 s listening-only baseline) | 123,852 | 2,713 |
| — thinned (full spans not overlapping) | 44,300 | 1,043 |
| — naturalistic / improvised | 18,683 / 25,617 | 548 / 495 |
| latency units (ends of partner turns) | 947,532 | 26,526 |
| listener-interactions | 19,120 | 558 |
| share with ≥ 2 thinned units | 0.587 | 0.473 |
| thinned units per listener-interaction (median) | 2 | 1 |
| matched-S yield (same pair, another interaction of the session, ±10 % position) | 43,345 (97.8 %) | 1,012 (97.0 %) |
| interactions per session (median) | 10 | 12 |
| thinned units with a listener face-laugh onset within ±2 s of the window | 588 (1.3 %) | 17 |
| improvised repeat pairs (a dyad in ≥ 2 sessions) | 77 | 2 |

**relationships.csv** (all vendors): familiar 1,751 sessions, stranger 3,347.

**Naturalistic partner graph** (people and dyads with ≥ 1 thinned unit):

| | Familiar train | Stranger train | Familiar test | Stranger test |
|---|---|---|---|---|
| people | 428 | 91 | 11 | 7 |
| dyads | 260 | 60 | 6 | 4 |
| units | 15,322 | 3,361 | 346 | 202 |
| people with ≥ 2 partners | 60 | 22 | 1 | 1 |
| 2-core (people, dyads) | **(6, 6)** | **(0, 0)** | (0, 0) | (0, 0) |
| 3-core (people, dyads) | (0, 0) | (0, 0) | (0, 0) | (0, 0) |

- **People with both strata (naturalistic train):** 36.

**For the search session, before sealing:**
- **The naturalistic partner graph is almost a set of separate pairs.** On the train side so far, the familiar 2-core is 6 people and 6 dyads, the stranger 2-core is empty, and there is no 3-core at all.
- **The primary analysis** (naturalistic, per stratum, on the 2-core) has almost nothing to run on. The stranger stratum is undecidable, and the familiar one nearly so.
- Within a session, S pair-pairs are plentiful (97.8 % matched-S). Across partners, the graph is what limits.
- **Test** is, as the hand-off expected, essentially empty for this design.
- These counts will rise a little as the transfer completes (train is about 90 % in), but the graph's shape will not change.

**Not yet in stage A:**
- prompt recurrence (no prompt field in the metadata read so far: is there a source?);
- the estimators' and one G2 replicate's timing run on synthetic data of the real size;
- val units for the key projections.
