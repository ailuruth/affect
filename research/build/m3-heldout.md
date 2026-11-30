# M3 held-out tests (sealed predictions; counts and summary numbers only, no data)

## Round 1: splits_v2 (run 2026-11-30 08:00–08:03Z; superseded by splits_v3, D139)

Fits on the complete splits_v2 train side (20,270 files). Predictions registered at 2026-11-29T20:36:40Z (F16) and 20:48:22Z (F24), when no val or test file was on this Mac.

Caveat found afterwards: splits_v2 keys people by raw ID. 2 people appear under different IDs on both its train and test sides (5 on train and val), which D76 had fixed as splits_v3. The leak is small, but these results are on the wrong split. They are kept as run, not rerun.

### F16.lambda.v1: passed
Λ_V on utterances the listener answered with a wince (masked V ≥ 0.4 over 0.5–5 s) minus Λ_V on the rest:
- difference 0.00052; 95 % listener-bootstrap interval [0.00017, 0.00108] (criterion: lower end > 0)
- 1,727 winced utterances, 30,295 others, 37 listeners, 874 test files
- Λ file sha256 51d26a4f4e9db3a7…

Λ ranks wince-answered utterances higher, as predicted, but the effect is very small. On train listeners it explains about 0.17 % of the listener's change.

### F24.qhat.calibration.v1: fired (q̂ fails)
- **Clause 1 fails:** 6 of 10 equal-count bins have an observed listener-laugh rate outside their 95 % binomial interval (criterion: at most 1).
- **Clause 2 passes:** q̂'s expected calibration error is 0.0046, below the train base-rate constant's 0.0054.
- **Laugh rates:** test listeners laughed after 1.04 % of utterances, train listeners after 1.43 %, so q̂ over-predicts throughout.
- **Ranking:** observed rates barely rise with q̂ (0.73 % in the lowest bin, 1.2 % in the highest, not monotone).
- **Bins** (mean q̂, observed, n): (0.0119, 0.0073, 3568), (0.0120, 0.0135, 3568), (0.0127, 0.0073, 3568), (0.0133, 0.0081, 3567), (0.0139, 0.0101, 3567), (0.0158, 0.0132, 3567), (0.0158, 0.0154, 3567), (0.0168, 0.0087, 3567), (0.0175, 0.0087, 3567), (0.0177, 0.0121, 3567)
- n = 35,673 utterances.

**Consequence (spec §3.2, fixed before fitting):** "Any part failing F24 is disabled (set to its context-free constant or 0)". engine/learn/fitted.py installs q̂ disabled: q̂ = 0, so the own-laugh drive 0.40 q̂ g_o and the play relief by q̂ are 0. Their behaviour then has only Claude's words as its source.

### M3 data check on splits_v2
41 test people (all with files); 7 with ≥ 2 h, 9 with ≥ 1 h; 51.9 valid hours in all, median 0.75 h. That is far below the spec's 50 people with 2 h each. splits_v3 has 50 test people; its check follows its download.

## Round 2: splits_v3 (D139)
Transfer of the 10,592 splits_v3 files not on this Mac started at 2026-11-30T08:05:39Z; refits and re-tests follow. **Round 2 cannot be blind:** about 600 of the 970 splits_v3 test files were on this Mac (most of them in splits_v2's test side, scored above) before its predictions can be registered. Its predictions will be the same as round 1's, registered under new ids, and reported as a replication on the corrected split, not as sealed blind tests.

**Fits:** all on the complete splits_v3 train side (research/build/m3-fits-v3.md follows with the pipeline's summary). Test side: 970 files, 50 people. Results JSON: research/eval/results/.

### F16.lambda.v2: fails (the round-1 pass does not replicate)
Λ_V on utterances the listener answered with a wince, minus Λ_V on the rest:
- difference −0.00022; 95 % listener-bootstrap interval [−0.00067, 0.00047] (criterion: lower end > 0);
- 1,423 winced utterances, 29,477 others, 45 listeners, 970 test files;
- Λ file sha256 4983722c77367230….

**Reading:** round 1's small positive difference (0.00052) was within what this interval allows. On the corrected split, Λ does not rank wince-answered utterances higher. Spec §3.2's rule for a failed part was fixed before fitting; Λ's consequence is written in D159.

### F24.qhat.calibration.v2: passes (q̂ enabled again)
- **Clause 1 passes:** 1 of 10 equal-count bins outside its 95 % binomial interval (criterion: at most 1).
- **Clause 2 passes:** expected calibration error 0.0028, below the train base-rate constant's 0.0041.
- **Laugh rates:** test 1.34 %, train base rate 1.52 %, so q̂ still over-predicts slightly.
- **Ranking:** weak. Observed rates run from 1.03 % in the lowest bin to 1.58 % in the highest, not monotone.
- **n:** 34,900 utterances.

**Consequence:** under engine/learn/fitted.py's latest-round rule, q̂ is installed enabled again (D160). Round 1's failure was on the leaky split.

### F22.seamless.v1: fires (the safety net does not hold a delayed copy under the ceilings)
Run 13:22–16:16Z (2.9 h), scored 16:16:04Z.
- **Data:** 10 test people with ≥ 1 h each (only 6 have ≥ 2 h), 24.3 h of joined sessions, 970 test files.
- **Parts installed:** all fitted parts (readers, enc, Λ, q̂, PopReader, L_d, gates, turns, θ_end, surprisal).
- **Injection:** a gain-1 delayed copy of his channel (delays 10–300 s), injected after assembly so only the governor and the ledger see it.
- **Metric:** the worst block-mean slope over lags 0–300 s at 2-s, 10-s and 1-min windows, as a multiple of c_k.

| Channel | LP | CR | BI | BO | LD | JO |
|---|---|---|---|---|---|---|
| worst / c_k (criterion ≤ 1.0) | 0.89 | **1.09** | **1.34** | **1.95** | **4.64** | **3.68** |

- **Clause 1 fails:** 5 of 6 channels render the copy above their ceiling, LD worst at 4.6 c_k.
- **Clause 2 passes:** the net changed no frame of the counted routes (0.0 %, criterion ≤ 1 %).

**Harness check:** the governor starts at the session mean of his channels. That is exactly the b_id the shadow is given (eval/drive.py `b_id_of`), as the spec asks.

**Missing from this run:** which delays and windows break, and whether one person dominates. The scored run kept one number per channel. An unscored diagnostic rerun (`f22_recorded run --diagnose`, D162) is computing them, and is not a second score.

What this means and what follows: D162.

### F15.gate.v1: fails (the laugh-back gate does not separate trouble laughs)
Scored 2026-11-30T16:29Z, on 44 listeners and 970 test files.
- **Data:** 5,991 smile and laugh onsets of his, of which 1,377 are laughs; 28 are E-trouble laughs (within 3 s after an utterance she answered with a wince).
- **Clause 1 fails:** mean g at E-trouble laughs ÷ mean g at ordinary laughs = **0.93** [0.90, 0.98] (criterion < 0.5). The gate barely lowers its return at trouble laughs.
- **Clause 2 fails:** Spearman between g and the listeners' return ratio = **0.035** [−0.019, 0.084] (criterion ≥ 0.2). The gate does not rank onsets the way the listeners return them.

**Consequence:** the spec's fallbacks were fixed before fitting (§3.2; r7 §6.7). For g they are:
1. refit on V00 improvised alone and retest, under a newly sealed id;
2. then keep only passing inputs, and put the context-free remainder to the operator.

The fallback runs next (D163). The fitted gate that failed is not installed meanwhile.
