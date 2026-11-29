# M3 event counts and data check (written 2026-11-29T18:26:03Z)

Counted on 6150 reduced files (2957 complete conversations) of the 22,624 planned; the transfer is still running, so these are partial. Counted before any fit, by movement and words only (eval/events.py; instrument thresholds in eval/config.py). Each person is on the agent's scale with the prior spread sigma_ref_prior (D124).

| side | label | conversations | utterances | trouble | need | laugh | misfortune_laugh | sentence_final_laugh | opening | silence |
|---|---|---|---|---|---|---|---|---|---|---|
| train | improvised | 1056 | 71888 | 14539 | 108 | 141 | 10 | 29 | 1892 | 6139 |
| train | naturalistic | 1901 | 97030 | 17116 | 338 | 327 | 18 | 59 | 3425 | 12836 |

## Data check (spec §3.1): test-split people

- Test-split people in splits_v2: 41; with reduced files so far: 0.
- With at least 2 h of valid face: 0; with at least 1 h: 0; total valid hours: 0.0.
- F22 and F1 need at least 50 test people with at least 2 h each; if fewer, they use every test person with at least 1 h and the shortfall is stated (spec §3.1).


## Two attempts, both implausible: stood down (2026-11-29T18:26:38Z)

The table above is the second attempt.

**Attempt 1** (spread = 1.4826 MAD), on 5,968 files:
- E-trouble fired on 56 % of utterances; E-laugh 7.7 per conversation.
- MAD is near 0 on action-unit channels that rest at 0 most of the time: for one person, BI 0.006 and LD 0.001. Every brief movement got the maximum gain, and V ≥ 0.4 on 11 % of all frames.

**Attempt 2** (spread = (q95 − median) / 1.645, D124):
- V ≥ 0.4 on 3.6 % of frames.
- E-trouble 18 % of utterances; E-need 0.3 %; E-laugh about one per six conversations, far below ordinary laughter.

**What was learned:**
- The instruments' thresholds (V ≥ 0.4, E⁺ ≥ 0.25) are in the agent's own units.
- A recorded person reaches those units only through σ_ref, the spread of the agent's own rendered channels, which does not exist before day 1 (spec gap).
- With the prior σ_ref of 0.1 (`sigma_ref_prior`, D124) the rates move by orders of magnitude with the spread estimator. The counts are therefore not evidence yet, and no fit may rest on them.

**Next attempt (not run):** take the agent's scale from its own innate display. σ_ref,k would be set from the amplitudes of Π₀'s rows on channel k, the agent's newborn expressive range. That keeps "the agent's scale" literal, instead of a free prior.
