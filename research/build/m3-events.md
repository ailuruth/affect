# M3 event counts and data check (written 2026-11-29T18:55:06Z)

Counted on 9233 reduced files (4462 complete conversations) of the 22,624 planned; the transfer is still running, so these are partial. Counted before any fit, by movement and words only (eval/events.py; instrument thresholds in eval/config.py). Each person is on the agent's scale, its reference spread taken from its own innate display (D127).

| side | label | conversations | utterances | trouble | need | laugh | misfortune_laugh | sentence_final_laugh | opening | silence |
|---|---|---|---|---|---|---|---|---|---|---|
| train | improvised | 1611 | 120044 | 6624 | 2554 | 4457 | 106 | 1175 | 2847 | 9902 |
| train | naturalistic | 2851 | 153694 | 6476 | 2722 | 6720 | 98 | 1505 | 5034 | 19259 |

## Data check (spec §3.1): test-split people

- Test-split people in splits_v2: 41; with reduced files so far: 0.
- With at least 2 h of valid face: 0; with at least 1 h: 0; total valid hours: 0.0.
- F22 and F1 need at least 50 test people with at least 2 h each; if fewer, they use every test person with at least 1 h and the shortfall is stated (spec §3.1).


## How the instruments came to these rates

**Attempt 1** (spread = 1.4826 MAD; reference spread a flat prior of 0.1): E-trouble on 56 % of utterances, 7.7 laughs per conversation.
- MAD is near 0 on action-unit channels that rest at 0 most of the time, so every brief movement got the maximum gain.

**Attempt 2** (spread = (q95 − median) / 1.645, D124; same flat prior): E-trouble 18 %, E-need 0.3 %, about one laugh per six conversations.
- The counts moved by orders of magnitude with the spread estimator. The step was stood down: the instruments are in the agent's units, and the prior that set those units was a free number.

**Attempt 3** (D127, 2026-11-29T18:54:28Z): the agent's scale from its own innate display, σ_ref,k = (largest amplitude of Π₀'s rows on channel k) / 2.5.
- Laughs became about 2.3 per conversation and E-need about 2 % of utterances. E-trouble was still 28.5 % with the window's maximum.
- E-trouble is now read as the window's mean, as E-need is: about 4.5 %. The spec's "within 0.5–5 s" allows either reading. **The mean was chosen after seeing the maximum's rate**, because momentary brow raises of attentive listeners cross V 0.4; this is stated, not hidden.
- These are the rates in the table above. They are plausible, not validated. Each instrument is still only movement and words, and the test people are never used to set anything.

