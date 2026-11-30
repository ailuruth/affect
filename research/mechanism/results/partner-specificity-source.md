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

## Stage A, part 2 (2026-11-30T10:56:01Z; measurements/partner-specificity-after-stage-a.md §1; outcome-blind, splits_v3, aggregates only)

Run by tools/mechanism_ps_a2.py: 21297 train files and 602 test files present. 2.3 min, 3.9 GB. Unit rules as in part 1.

**Prompts:** the I<interaction> part of the file id is the prompt hash. So recurrence within a session, and a different prompt for every S pair-pair, hold by construction. interactions.csv is not opened.

**Actors:** they are not identifiable from the metadata read (relationships.csv, the file ids), so "sessions with an actor on one side or both" is not counted.

**Latency units:** every end of a partner turn, as in part 1. Censored = no word of hers within 5 s of his last word.

| Count | Train | Test |
|---|---|---|
| naturalistic, both strata: people | 502 | 18 |
| — dyads | 340 | 10 |
| — people with ≥ 2 partners | 91 | 2 |
| — people with ≥ 3 partners | 45 | 0 |
| — **2-core as v4.1 defines it** (people, dyads) | [15, 16] | [0, 0] |
| — 3-core | [0, 0] | [0, 0] |
| — connected components | 167 | 8 |
| — largest component (people) | 25 | 3 |
| familiar 2-core | [9, 9] | [0, 0] |
| familiar components | 173 | 5 |
| familiar largest component (people) | 10 | 3 |
| stranger 2-core | [0, 0] | [0, 0] |
| stranger components | 32 | 3 |
| stranger largest component (people) | 11 | 3 |
| **improvised: people** | 218 | 13 |
| — dyads | 298 | 8 |
| — people with ≥ 2 partners | 70 | 2 |
| — people with ≥ 3 partners | 57 | 1 |
| — **2-core** (people, dyads) | [66, 156] | [0, 0] |
| — **3-core** | [51, 136] | [0, 0] |
| — connected components | 14 | 5 |
| — largest component (people) | 187 | 4 |
| people in both naturalistic and improvised sessions | 57 | 0 |
| prompts (distinct I ids) | 976 | 157 |
| prompt recurrence within a session | 0 by construction (I is both interaction and prompt id) | 0 by construction (I is both interaction and prompt id) |
| prompts recurring across sessions with different partners | 842 | 45 |
| S pair-pairs (±10 % position) | 116858 | 2330 |
| S pair-pairs with a different prompt | 1.0 by construction | 1.0 by construction |
| UB: decile-matched different-prompt S pair-pairs, familiar | 22360 | 478 |
| UB: the same, stranger | 4654 | 213 |
| UB: listener-sessions with ≥ 2 such interactions, familiar | 554 | 12 |
| UB: the same, stranger | 124 | 8 |
| UB: sessions (bootstrap clusters), familiar | 277 | 6 |
| UB: the same, stranger | 62 | 4 |
| UB: N pair-pairs (person-disjoint, same stratum, other session, same decile, other prompt), familiar | 12244013 | 4300 |
| UB: the same, stranger | 539697 | 1204 |
| units per listener-interaction before / after thinning (median), familiar: before | 5.0 | 4.0 |
| — after | 2.0 | 2.0 |
| share of listener-interactions with 1 unit, familiar | 0.235 | 0.291 |
| the same, stranger: before | 4.0 | 3.0 |
| — after | 2.0 | 1.0 |
| share with 1 unit, stranger | 0.248 | 0.33 |
| the same, improvised: before | 4.0 | 2.0 |
| — after | 2.0 | 1.0 |
| share with 1 unit, improvised | 0.212 | 0.269 |
| units with a laugh onset of **either** person within ±2 s of the window | 0.0918 | 0.0844 |
| latency censored share (no reply within 5 s), familiar | 0.014 | 0.012 |
| — stranger | 0.011 | 0.009 |
| — improvised | 0.002 | 0.002 |
| latency units per listener-session (median), familiar | 310.0 | 377.0 |
| — stranger | 354.0 | 389.5 |
| — improvised | 637.0 | 716.5 |
| improvised repeat pairs | 96 | 2 |
| — units per repeat pair (median) | 176.5 | 113.0 |
| — sessions per repeat pair (median) | 4.0 | 4.0 |

**For the search session:**
- **The improvised partner graph is where the partner question is decidable.** Its 2-core is 66 people and 156 dyads, its 3-core 51 people and 136 dyads, and its largest connected component holds 187 people.
- **The naturalistic graph** over both strata is a 2-core of 15 people and 16 dyads, with no 3-core, spread over 167 components.
- **UB's within-session sample is large in the familiar stratum:** 22,360 S pair-pairs, 277 sessions.
- **Laughs of either person** fall near 9.2 % of windows, against 1.3 % for the listener's alone. The laugh-excluded condition therefore removes about a tenth of the units.
- **Test** remains near empty for every graph-based readout.

**Still left from §8 (A):** the estimators' and one G2 replicate's timing run on synthetic data of the real size, and the val units for the key projections.

**Operator, 2026-11-30 (Q41, D154):**
- VAD files allowed, as timing numbers only (A13 amended; the loader validates every row as start and end numbers). The VAD transfer started at 2026-11-30T12:11:47Z. Under amendment WT, **VAD with words is now primary**, with WT reported beside it.
- "Train decides, test replicates" is accepted for the mechanism measurements, with predictions sealed before any run.

## VAD crosstalk check (2026-11-30T15:23:03Z; measurements/after-q41.md §1; outcome-blind, splits_v3 train, aggregates only)

**What it measures:** the share of the partner's timed-word time during which the listener's VAD is on while the listener has no timed word. Every train listener-interaction is counted, with all 21,490 files having VAD; the grid is 10 ms. Word intervals carry the WT padding (tools/mechanism_wt0.py), on both sides.

| Stratum | Pooled share | Per listener-interaction p50 / p90 | Partner word hours | Listener-interactions |
|---|---|---|---|---|
| naturalistic | 0.019 | 0.013 / 0.043 | 196.6 | 8,953 |
| improvised | 0.024 | 0.021 / 0.047 | 461.2 | 12,299 |

**Decision by the rule (> 10 % → WT primary):** neither stratum falls back. **VAD with words is primary in both strata**, with WT reported beside it, and WT's bound variants become reports. tools/mechanism_crosstalk.py.
