# Hand-off M2: does his earlier conversation predict a silent listener's response beyond what the core already reads? (measurement)

Handed off 2026-11-30, under the operator's answer C2 (report 4: measurement hand-offs allowed, critiqued like candidates).
- **Binding full specification:** research/mechanism/measurements/history-bottleneck.md, version 2.1.
  - It was critiqued in measurements/critique-history-bottleneck.md, and all 18 fixes were applied.
  - It was then spot-checked in measurements/spot-check-history-bottleneck.md, and all 6 new defects were fixed.
- **This file** restates what to build, what to run, the sealed predictions and what counts as failure. Where they differ, this file holds.



## Q41 answered (D154, 2026-11-30): VAD with words is primary

The operator allowed the VAD files (timing numbers only) and accepted "train decides, test replicates". What that changes for this hand-off is in measurements/after-q41.md. In short: VAD with words is primary, WT is reported beside it, and a per-stratum VAD crosstalk check runs first (> 10 % → WT primary there). Any request in this file to amend A13 is moot.

## Blocked at step 1 by A13 (2026-11-30): what changes

The Mac rightly refused to amend A13 from a hand-off (results/history-bottleneck.md; Q41). This hand-off's request to amend A13 is **withdrawn**; the VAD question is the operator's (Q41).
- **Now:** run step WT0 of measurements/word-timing-fallback.md (amendment WT, version 2): outcome-blind train counts with speech timing from the transcripts' word times. It needs no new data and no rule change.
- **Lists and the JawDrop rule** the specs left open (asked for by the partial WT0, 09:24Z) are in measurements/wt0-lists.md; sealed with the predictions.
- **If Q41 is "keep A13":** run this hand-off under amendment WT (its §6 lists the changes for this hand-off).
- **If Q41 is "allow VAD":** run as handed off, with WT reported beside it.
- Amendment WT was spot-checked independently and version 2 applies all 8 fixes; under WT, the bound variants of its §3 are part of the pass condition.

## Why

- Candidate 3 (concern attention) was dropped partly because its claim, that reading only the last utterance is a bottleneck, was never measured (L19).
- Under reading B, any content-history mechanism needs that bottleneck measured first.
- D134 found that the core's word reader explains a listener's response with R² 0.0017. This measures whether his earlier words, within one interaction, add anything beyond what the core already reads: its last-utterance reading, her own last words, the turn timers, the hurt latch and the last few segments.

This is a measurement of people. It is **not** a criterion for ranking cores (Q15), and no fitted reader is loaded by the engine.

## What to build (offline only; no engine switch). The runner refuses each stage before the previous one is written.

| Stage | Details |
|---|---|
| A. Amendment and counts (outcome-blind, train, splits_v3) | The A13 amendment and the VAD transfer are the same one requested by to-test/face-foretells-words.md step 1: one amendment serves all three specs, so do not repeat it. Counts: the core's runtime segmentation for Λ (segment or turn so far); unit yields by type; VAD crosstalk; prompt-disjoint and prompt-shared shares; prompt recurrence within sessions; units after 60 s and after 180 s; units per person; non-speech tokens in transcripts; return-unit counts at candidate θ; C1s donor availability; and a timing run on 20 train interactions. |
| B. Seal | From the counts: the definition of m; θ; the selection rules (C3 form, H1 best-of, H3 better form; all by inner-fold gain); the predictions of spec §5; the predicted intervals; and the literature statement (spec §8). |
| C. Gates | P0′, G0 and P1 on the 5-fold person-disjoint train cross-fit. Λ, the population reader and L_d's features are **refitted inside each outer fold**. |
| D. Train readouts | H0, H1, H1u, H2, H2p, H3, H3o, H4, OWN, LRU and R, per spec §3–§5. |
| E. Test, once | Row T: a replication on the 50 test people. |

## Sealed predictions

Register these in eval/registry.py as `M.history.<id>.v1`, sealed before any history reader is fitted on any side. They are exactly spec §5.

**Primary analysis:**
- naturalistic train cross-fit;
- masked V target;
- his history set S, Λ-projected;
- units with ≥ 60 s elapsed;
- prompt-disjoint held-out units;
- the overlapping baseline;
- m = 0.3 × R²(R_rec) on that set;
- pigeonhole bootstrap over people, 2,000 resamples, seed 0.

**Decision rows:**
- **P0′ (gate):** R_rec's R² has a lower bound > 0.
- **G0 (gate):** the null-history gain contains 0.
- **P1 (gate):** planted effects are recovered, and MDE80 is written.
- **H1:** the best history reader over R_rec.
  - Pass: lower bound > m/2 and point ≥ m.
  - Null: upper bound < m, and only where MDE80 ≤ m.
  - Real but small: in between.
- **H2:** content, beyond style (C1s) and timing (C3).
- **H3:** attention beyond K5-compliant traces.

**The test side is a replication, not the decider.** This departs from "test decides" because 50 people cannot settle effects of this size. **The operator may overrule.**

**The cloud session's predicted values:** H1 in [−0.0002, 0.0006], so null or real but small; H2 carried mostly by prompt and style; H3 null or inconclusive; her own words' history larger than his.

## What counts as failure, and what each outcome tells the search

Spec §6 holds in full. The rows that matter most for the search:

| Outcome | Meaning for the search |
|---|---|
| A gate fails | Instrument broken; fix under a new id; nothing concluded. |
| H1 null or real but small | Within about 4 minutes, the core's last-utterance readers are not a bottleneck. No content-history mechanism is designed for the face. |
| H2 passes, H3 null | Λ-output latches over earlier utterances, the hurt latch extended to A and T, are enough. This is a component, not a core. |
| H3 passes and is robust | A content-history mechanism has a measured bottleneck (reading B's condition 1). The cloud session designs against it. |
| OWN ≫ S | The signal is the agent's own-words route (rule 12), not its reading of him. |

## Rules

- **Labels:** no `emotion_*` field, no sentiment or emotion model, and fixed lexicons only. Non-speech tokens are stripped before embedding.
- **Data on the Mac:** per-unit embeddings, histories and predictions stay outside git. Only aggregates are printed or written, and nothing goes to the Claude route.
- **Split discipline:** the 50 test people are those already read by F16, F22 and the other M3 tests. The seal states which have been scored, and no choice depends on them.
- **Budget:** memory ≤ 6 GB, with attention computed per interaction under a causal mask. The run time is restated after stage A's timing run.

## Where to write the result

research/mechanism/results/history-bottleneck.md. It records:
- the stage A counts;
- the seal timestamp and hash;
- each gate and readout with its interval;
- the fold-refit confirmation;
- exactly where it failed, if it did.
