# Measurement BC1: what each timing budget ε_T costs (version 2, 2026-12-01)

**WITHDRAWN (2026-12-01, operator decision; problem-internal-state.md):** ε_T was an anti-copy budget, so this measurement is no longer needed. Kept on record.

**Status:** version 2, after the spot-check (log 2026-11-30T18:55:51Z). Ready to hand off, except for operator question Q51 (§6).

**Name.** "M7" is already the build's day-1 live milestone (spec.md; DECISIONS.md "M7's F22 live monitor"), and "E1" is the evaluation's lesion claim and the spec's event set (evaluation.md, spec.md), so this measurement is called **BC1** (budget cost; first called E1, renamed 2026-11-30T21:20:20Z). Its operator question is **Q51** in research/questions.md (first asked here as E1-a).

**Purpose and permission.** The operator answered Q48 (d) in D168: "ε_T: not now; show the cost of each value first." That answer authorises this run, in gaps of the face work, at ≤ 6 GB (the same conditions as D168 (b)).

ε_T is the per-turn budget on how far his raw voice and face may move the agent's onset hazard away from the T-only reference (candidates/cascade-a-prime-addendum.md §9–§10). BC1 shows, for each ε_T, how much human timing the agent recovers and how far his influence then reaches. It is a decision report, not a test with a pass rule.

## 1. The two hazards, and what has to be trained for them

Both hazards come from a turn model that never saw Seamless: MaAI `en_kyoto` (research/build/timing-model.md), or a VAP retrained on splits_v3 train. Never MaAI `en`.

**Inputs must be retrained.** The addendum (§10.1) needs two changes to the inputs:
- the agent's own channel is **voice activity plus the prosody targets**, not raw audio;
- for η^T, his channel is a **voice-activity track synthesised from his word times**, not audio.

So M6's stored z, which is en_kyoto on both raw channels, **cannot be reused as is**.

The work: keep en_kyoto's partner-channel CPC encoder frozen, and replace the own-channel encoder with a small learned embedding of the voice activity and the four prosody targets. For η^T, also replace the partner-channel encoder with a learned embedding of the voice-activity track. Then fine-tune en_kyoto's cross-attention transformer and the survival heads by discrete-time survival likelihood on train.

| Model | Partner channel | Own channel |
|---|---|---|
| **η^raw** | his raw audio (frozen CPC) | voice activity plus prosody |
| **η^T** | his voice activity from word times, delayed by the STT lag (§4) | voice activity plus prosody |
| **R̂ head** (the accountant's turn-end hazard) | the η^T inputs | the η^T inputs |

- **R̂ head:** a head on η^T's features, giving the probability that his turn ends within the next horizon. It uses causal inputs only, never the replayed future.
- **Compute:** the transformer has about 5 M parameters at 10 Hz. Fine-tuning fits on the Mac, ≤ 6 GB, or on one cloud GPU if slower than a night. The run reports it.
- **Folds:** every model is refitted **per person-disjoint fold** of M6's fold structure. A held-out dyad is excluded in both roles.

## 2. The budgeted hazard

For each ε_T ∈ {0, 0.01, 0.03, 0.1, 0.3, 1, 3, ∞} nats per turn, p_ε is p^T moved toward p^raw by the addendum's bisection factor λ_t ∈ [0, 1]:
- the per-frame budget comes from the declared accountant, with R̂ from §1;
- the per-turn sum of the categorical KL(p_ε ‖ p^T) stays ≤ ε_T;
- **γ is swept over {1, 2, 4}**, as the addendum's §10.2 requires;
- ε = 0 is the T-only agent, and ε = ∞ is the raw agent.

**In plain terms.** Each value is translated into probability with Pinsker's inequality: the largest change his raw signal can make to the probability of any event within one turn is at most √(ε_T / 2). For example:

| ε_T (nats per turn) | Largest change in probability |
|---|---|
| 0.01 | 0.07 |
| 0.1 | 0.22 |
| 1 | 0.71 |

## 3. The open-loop protocol: first passage from the factual history

**Anchors** are his turn ends, and his pauses of ≥ 200 ms inside a turn, at which the real listener has not already started speaking.

From each anchor:
- the agent's hazard p_ε runs forward on the **factual** history (both people's recorded channels up to the anchor, then his replayed audio);
- the simulation stops at the agent's **first simulated onset**, or at the next anchor;
- the agent's own channel is never filled with simulated speech. So his replayed speech is never treated as a reaction to an agent that did not exist (the K3 point), and no duration or prosody model is needed.

**What is still fictional:** after the real listener's actual onset, his replayed speech reacts to her, not to the agent. That is why the simulation stops at the first simulated onset, and why the readouts are distribution comparisons, not paired comparisons.

## 4. The STT lag

BC1 needs the per-word lag between when a word ends and when Kyutai streaming STT emits it.

- **The matched measurement:** run Kyutai STT locally on the Mac on Seamless **train** audio. Take word end times from Seamless's own word alignments, so the reference is the one the hazards are trained on. Keep only the lag numbers.
- **This is not obviously covered by D95 or D168 (c), so it is Q51 (§6).**
- **If Q51 is refused:** run Kyutai STT on the operator's own spontaneous conversation recordings, with reference times from a forced aligner on the same audio. Report the lag's domain bias as a limit: read speech or TTS speech would understate it.

## 5. Readouts, decided on the train cross-fit

For each ε_T, with γ = 2 as the headline and γ = 1 and 4 as rows:

1. **The headline: held-out log-likelihood of the real listener's onsets under p_ε,** per frame, from first passage at each anchor. It is reported as the share of the gap between ε = 0 and ε = ∞ that is recovered.
2. **Latency to his turn ends,** as a distribution comparison (not paired) against the human listeners' latencies over the same anchors:
   - the Wasserstein-1 distance;
   - the median and p90;
   - the share within 0.5 s.
3. **The rate of simulated onsets during his speech** (overlap starts), against the human rate.
   - The §14 backchannel-like share is **dropped**: it needs words and his response, and the simulation has neither.
   - **Instead:** the share of overlap onsets that fall within 1 s of an intra-turn pause of his, against the human share. This is a timing-only proxy and is labelled as one.
4. **How far his influence reaches:**
   - the realised per-turn KL, ≤ ε_T by construction;
   - **the causal toward-copy slope:** his channel is time-stretched by factors {0.8, 0.9, 1.1, 1.25}, with the same words and the STT lag recomputed. The slope of the agent's median latency and overlap rate against the stretch factor is taken, the addendum's own method. It is **reported relative to ε = 0**, because the T route (his words and their timing) also copies and ε_T does not bound it.
5. **Where the budget goes:** the share spent within 1 s around his turn ends, against the share spent inside his speech.

**Scope note, to be printed in the result.** The curve covers the voice-onset process (V) only. In A′, the face process (F) shares the same ε_T. So each ε_T buys **less** voice timing than the curve shows, unless the operator splits the budget. The result also reports the V curve at ε_T/2, as the even-split case.

**The closed-loop row is dropped.** The difference η^raw − η^T needs his raw audio, and a simulated speaker has none.

## 6. Order of work, test side, and the question for the operator

| Stage | Work |
|---|---|
| 0 | This document's commit hash is pinned in log.md before any run |
| A | STT lag (§4, after Q51); fine-tune the turn models per fold (§1) |
| B | The ε_T × γ grid on the train cross-fit. **The operator decides from these curves** |
| C | **Deferred.** The splits_v3 test side is read only after M6's test read, and never to choose ε_T. If the operator wants a replication, it is one read, after his choice is sealed |

**No seal is needed** for a cost curve with no pass rule. Instead, the grid, the readouts, the accountant and the γ values are fixed here, every grid point is reported, and the decision uses train only.

**Q51 (research/questions.md):** may the Mac run Kyutai STT on Seamless train audio, keeping only per-word lag numbers (no transcripts, no audio leaving the Mac)? This is the matched way to measure the STT lag. If not, the lag comes from your own spontaneous recordings, and the curve's ε = 0 end will be stated as optimistic.

## 7. Rules

- **Labels:** none. "Backchannel" appears only as M5's historical definition, which is dropped here.
- **Data:**
  - Seamless audio features under D168 (c), never committed or uploaded;
  - voice numbers under D95;
  - the STT lag per Q51.
- **Q15:** a measurement for an operator decision. Nothing fitted here is loaded by the engine.
- **Budget:** ≤ 6 GB on the Mac, in gaps of the face work.

**Where to write the result:** research/mechanism/results/epsilon-cost.md, as a table and a plot of each readout against ε_T, one line per γ.
