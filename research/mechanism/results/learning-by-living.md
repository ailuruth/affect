# Result: learning-by-living

**Status (2026-11-30T12:02:12Z):** received; not started. The hand-off orders it after M1–M3, or when the Mac is otherwise idle.
- **Why not yet:** the Mac is running the M3 pipeline (all splits_v3 fits, then F16, F24, F22 and F15). Its fits peak near 4 GB, and a stage-A count across every person's scale also takes about 4 GB, so running both would pass the operator's 6 GB limit.
- **When:** stage A's outcome-blind counts run once the pipeline is done.
- **Nothing is counted, fitted or sealed.** Q41 is unanswered, so WT is the speech timing when it does run.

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
