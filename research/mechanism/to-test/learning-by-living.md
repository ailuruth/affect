# Hand-off M4: how much can be learned about one person from his words and timing, within a session and across partners? (measurement)

Handed off 2026-11-30, under the operator's answer C2.

**Binding full specification:** research/mechanism/measurements/learning-by-living.md, version 2.1. It has had an independent critique (20 fixes, all applied) and a spot-check (all fixes applied; measurements/spot-check-learning-by-living.md). Where they differ, the spec holds.


## Q41 answered (D154, 2026-11-30): VAD with words is primary

The operator allowed the VAD files (timing numbers only) and accepted "train decides, test replicates". What that changes for this hand-off is in measurements/after-q41.md. In short: VAD with words is primary, WT is reported beside it, and a per-stratum VAD crosstalk check runs first (> 10 % → WT primary there). Any request in this file to amend A13 is moot.

## Before anything

- **No rule change is asked for.**
  - The spec uses transcripts under amendment WT (measurements/word-timing-fallback.md, version 2; measurements/wt0-lists.md). It uses no VAD unless Q41 allows it.
  - It uses no audio and no label field.
  - Face streams are used only for the existing per-interaction JawDrop timing check, which excludes interactions. They never enter a model.
- **Stage A's outcome-blind counts may run now.** Nothing is sealed before Q41 is answered.
- **Order with the other hand-offs.** M1–M3 come first. Run this only after them, or when the Mac is otherwise idle.

## Why

The brief's "learns by living" rests on the agent's learning sector, which only his words and timing may teach (K4, D1). This measures, in recorded people, how much a model fitted to one person's earlier conversation predicts his later conversation beyond a population model. It asks whether that gain is an offset (tempo, vocabulary) or structure, and whether it is about **him** or about **him with this partner**. The scale is ≤ about 21 min within a session, or ≤ 3 sessions with one partner, not months.

This is a measurement of people, **not** a criterion for ranking cores (Q15). Nothing fitted here is loaded by the engine.

## What to build and run (spec §8; the runner refuses each stage before the previous one is written)

| Stage | Details |
|---|---|
| A | Outcome-blind counts on splits_v3 train, under WT. Replies per interaction and per person (with backchannel turns excluded). People with ≥ 2 partners and ≥ 4 interactions with one of them, per stratum. Sessions with ≥ 7 interactions. Repeat pairs with ≥ 3 sessions. The reply-gap distribution. Per-session word scores, and the timing-check exclusions. Same-prompt retrieval candidates (≥ 31, excluding his partner). Components and fold assignment: naturalistic by component, improvised by person. A timing run of one full cross-fit on synthetic data. |
| B | Definitions and WT bounds fixed. |
| C | **Seal part 1** in eval/registry.py as `M.learn_live.<id>.v1`, before any fit on real targets: predictions, m = 0.2 (in G), the P0 threshold, the selection rules, the Holm procedure, and the C0 and C1 rules. |
| D | Gates. P0 is a POP-only cross-fit. C1 runs on the person-label-permuted null, with known plants including a content word plant. C0 scores adapters on real people only against *other* people. Then **seal part 2**: the MDE80s, and which rows are reachable. |
| E | Train cross-fit readouts, with person-level exclusion in every in-fold population fit. Committed. |
| F | Test once, as a replication. X is not replicable on the naturalistic test side; that is stated. |

## Sealed predictions (spec §6)

**Decision rows** (Holm over the six):
- **D1:** latency offset across partners.
- **D2:** content offset across partners, in Kneser–Ney bits with a per-person cache.
- **D3:** structure across partners, best of latency, length and retrieval, by the sealed rule.
- **D4:** person-specific beyond session.
- **D5:** own-act conditioning.
- **D6:** offset across sessions with the same partner.

**Thresholds:**
- Pass: lower bound > m (or > m/2 for D3 and D5).
- Null: upper bound < m, only where MDE80 ≤ m.
- WT bounds are part of every pass.

**The cloud session's predicted values:**
- D1, D4 and D6 pass for latency;
- D2 is small or inconclusive;
- D3 and D5 are null;
- the dyad-and-session share is large.

That is: an hour teaches mostly his tempo and some vocabulary, and more about him *with this partner* than about him.

## What counts as failure, and what it tells the search

Spec §7 holds in full. The rows that matter most for the search:

| Outcome | For the search |
|---|---|
| A gate fails | Fix under a new id; nothing concluded |
| All null | Per-person learning at the scale of hours is closed as a source of richness. K14 must be met by structure over topics, episodes and time |
| D1 or D2 passes, D3 null | A per-person offset in B_T, with its prior from the measured τ² (a component) |
| D3 passes with structure ≥ m | A core-candidate direction for the learning sector. For knowing only, never for scoring choices (L25, L27) |
| D5 passes | Recorded. Its use in scoring the agent's choices is forbidden (K4b; Templeton 2022) |

## Rules (spec §9)

- **Labels:** none. MiniLM, its in-fold PCA, the Kneser–Ney trigram, and the lists in wt0-lists.md only.
- **Data stays on the Mac:** aggregates only, nothing per-unit in git, no text to the Claude route.
- **K4:** his face is never a target or an input.
- **Split discipline:** splits_v3. The train cross-fit decides, with person-level exclusion. Test is read once, after the train results are committed. The departure from "test decides" is the operator's to overrule.

## Where to write the result

research/mechanism/results/learning-by-living.md, with:
- the stage-A counts;
- both seal timestamps and hashes;
- the gates and MDE80s;
- each readout with its interval;
- the WT labels;
- exactly where it failed, if it did.
