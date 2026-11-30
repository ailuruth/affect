# Hand-off M3: is a listener's silent-listening response specific to the partner, and do his words and turn times or his face carry it? (measurement)

Handed off 2026-11-30, under the operator's answer C2.

**Binding full specification:** research/mechanism/measurements/partner-specificity-source.md, version 4.1.

**Amendment after stage A part 1 (2026-11-30):** measurements/partner-specificity-after-stage-a.md (the naturalistic partner graph is nearly separate pairs; adds counts, the within-session upper bound UB and UB_L with gate G2u, and the improvised SRM as a decision for actors). Version 2 applies its independent spot-check in full and is binding where it differs; the spec is now version 4.2 (head and gaze summaries ranked per stratum, not per listener-interaction, which had erased dyad levels). It has had two full critiques (all fixes applied) and a spot-check (measurements/spot-check-partner-specificity-source.md, all fixes applied). Where they differ, the spec holds.

**This file** restates what to run, the sealed predictions and what counts as failure.


## Q41 answered (D154, 2026-11-30): VAD with words is primary

The operator allowed the VAD files (timing numbers only) and accepted "train decides, test replicates". What that changes for this hand-off is in measurements/after-q41.md. In short: VAD with words is primary, WT is reported beside it, and a per-stratum VAD crosstalk check runs first (> 10 % → WT primary there). Any request in this file to amend A13 is moot.

## Before anything: no rule change is asked for

- **No VAD.** This hand-off does **not** ask for VAD or for any change to A13 (L28).
- **Speech timing** follows Q41. Under "keep A13", amendment WT (measurements/word-timing-fallback.md, version 2) is primary, with g_on = 0.635 s and g_off = 0.647 s (wt0-lists.md §6). Under "allow VAD", VAD with words is primary, and WT is reported beside it.
- **Now:** stage A's outcome-blind counts under WT need no new data and may run now. Nothing is sealed before Q41 is answered.
- **Lexicons:** wt0-lists.md.

## Why

constraints.md K4 lets only his words, his turn times, the agent's own acts and time teach the agent's learning sector, never his face. Open problem 2 asks how it can still become specific to him. This measures, in recorded people as the agent's sensors would see them:
- whether a listener's silent-listening response is specific to the partner (a dyad-specific mean response change, Q1a);
- whether it is a partner-specific response function (Q1b);
- whether his words and times or his face carry that function (Q3);
- whether her reply **timing** is dyad-specific (L). Timing is T-typed and available to the learning sector.

This is a measurement of people, **not** a criterion for ranking cores (Q15). Nothing fitted here is loaded by the engine.

## What to build and run: spec §8 (the runner refuses each stage before the previous one is written)

- **(A) Outcome-blind counts on splits_v3 train,** under WT. These cover:
  - face and latency units, spacing and full-span thinning yield;
  - matched-S yield;
  - prompt recurrence;
  - the naturalistic partner-graph 2-core and 3-core, familiar partners per person, and people with both strata;
  - improvised repeat pairs;
  - test-side counts;
  - baseline coverage, yields by stratum, the face-laugh share and transcript bleed;
  - val units for the key projections;
  - a timing run of both estimators and one G2 replicate on synthetic data of the real size.

  From these: name the SRM implementation, and set B, B_g, the pair-pair sample size and the G2 design (the spec's sealed shrink order if over 8 h).
- **(B) Seal** in eval/registry.py as `M.partner_spec.<id>.v1`. The seal holds:
  - the predictions and the predicted intervals;
  - the G2 design;
  - the e64 version;
  - the undecidable-floor rule;
  - the val-fitted key projections and the similarity threshold.
- **(C) Gates on train:** G1, G2a, G2b, G2L and G3.
  - G2 plants into a parametric null (σ²_dyad = 0). It never plants into the real residuals.
  - Write the MDE80s and any stratum declared undecidable.
- **(D) Q readouts and reports on train;** committed.
- **(E) Test once:** Q1a and L on the familiar 2-core. Expected near empty.

## Sealed predictions (spec §6)

**Primary:** naturalistic train, per stratum, the 2-core, thinned units, out-of-fold residuals by the dyadic rule. Under WT:
- Q1a, Q1b and Q3 also need the laugh-excluded condition;
- nulls are labelled "null under WT".

**Readouts:**
- **Q1a:** SRM σ²_dyad share, mean over 6 groups.
  - Pass: lower bound > 0.
  - Null: upper bound < 0.005, only where G2a's MDE80 ≤ 0.005.
  - Estimators disagree: the pair-pair interval excludes the SRM point.
- **Q1b:** CRel_S(T ∨ F). Same thresholds, with G2b.
- **Q3** (if Q1b passes): D = CRel_S(T only) − CRel_S(F only).
- **L:** latency Rel_S(1), with G2L.
- **Reports:** Q1w, Q2 (growth), SC, FS, SEL, RC, AG and R.

**The cloud session's predicted values:**
- Q1a: 0.001–0.01 familiar, lower among strangers. A stranger null, if that stratum is decidable at all, is the single most likely decisive outcome.
- Q1b and Q3: inconclusive by design.
- L: positive.
- G1: passes.

## What counts as failure, and what it tells the search

Spec §7 holds in full. Most important for the search:

| Outcome | For the search |
|---|---|
| A gate fails, or a stratum is undecidable | Nothing concluded there |
| Q1a null among strangers | Open problem 2 has no human target for within-session formation in these data |
| Q1a passes, labelled "dyad-session" | Upper bound only; no per-partner design claim |
| L passes | Per-partner timing in the learning sector (B_T) has a measured human basis: the first measured bottleneck-type fact that a T-only core could be built against |
| Q1b passes and Q3: F more | Reported to the operator as a cost of K4 |

## Rules (spec §9)

- **Labels:**
  - no `emotion_*`;
  - no sentiment or emotion model;
  - relationships.csv uses `relationship` only;
  - BFI-2 is never read.
- **Data stays on the Mac:** per-unit files stay outside git; only aggregates are printed or written; no text goes to the Claude route.
- **Fold discipline:**
  - no frozen M3 fit is used as an input;
  - P0\* is fitted out of fold by the dyadic rule;
  - the key projections are fitted on val.
- **Split discipline:**
  - splits_v3;
  - test is read only after the train results are committed;
  - the departure from "test decides" is the operator's to overrule.

## Where to write the result

research/mechanism/results/partner-specificity-source.md, with:
- the stage-A counts;
- the seal timestamp and hash;
- the gates with their MDE80s;
- each readout with its interval, per stratum;
- the WT labels and the JawDrop coverage statement;
- exactly where it failed, if it did.
