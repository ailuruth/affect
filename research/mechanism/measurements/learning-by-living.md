# Measurement spec: how much can be learned about one person from his words and timing in an hour? (version 1, draft)

Status: **draft, not critiqued, not handed off** (2026-11-30). It is the first of the "next bottleneck" measurements named in design-responses.md. It goes to an independent critique before any hand-off (C2).

## 1. Why it matters

- **The goal.** The brief asks for an agent that "learns by living". Under K4 and D1, the only part of the agent that learns (B_T) is taught by his words, his turn times, the agent's own acts and time.
- **The direction the arXiv sweep left most promising** (index.md, sweep synthesis) is a per-person model in B_T, whose inner loss is to predict his next words and timing given the agent's own last act.
- **Its strongest reason to fail is unmeasured.** His words may carry too little *person-specific* signal over a few hours to change anything:
  - D134 gives R² 0.0017 for words → a listener's face, a population figure;
  - ThinkFlow's in-life phase adds little.
- **This is a bottleneck condition (reading B, condition 1) for the whole learning sector.**
  - If a person-specific model learned from an hour of someone's words and timing barely beats the population model, no B_T design can learn much about him at that scale. The search should then put B_T's richness elsewhere.
  - If it beats it clearly, and the gain grows with time, the learning curve's slope is the target a B_T mechanism must reach.

## 2. Setting: "him", "the agent" and the data

**Roles.** In each recorded pair, one person plays **him** (the target to be learned about) and the other plays **the agent** (whose last act conditions the prediction). Both directions are used.

**What is learned about him:** only T-typed quantities.
- **(i) His next utterance's content:** e64 (D126) of his next segment, or the turn so far.
- **(ii) His reply latency** after the other person's turn ends: the signed gap to his first transcribed word, under WT timing.
- **(iii) His turn length:** words, and seconds.

His face is **never** a target or an input. This is the agent's learning constraint applied to the measurement.

**Context, the inputs:**
- the last 2 utterances of each person (e64);
- the turn timing numbers;
- the relative position in the interaction;
- the "agent's" last act: its last utterance e64 and its last turn's timing.

**Two learning settings, matching how the agent would live:**
- **Within a session (same partner, different prompts).** Train on k interactions of his session, test on the session's other interactions. The order of interactions in a session is not released, so "later" cannot be guaranteed, and this is stated. k ∈ {1, 2, 4, 6} interactions, about 3.5 to 21 min of conversation.
- **Across sessions (same partner, another day).** On the 96 improvised repeat pairs (a median of 4 sessions; results/partner-specificity-source.md, part 2): train on his interactions with that partner in s sessions, and test on another session with the same partner. s ∈ {1, 2, 3}. This is the closest the data come to an agent living with one person over days.

## 3. Models (all fitted on train people; scored on held-out people)

| Model | What it knows about him | Stands for |
|---|---|---|
| **POP** | nothing person-specific; a ridge from the context to each target, fitted on other people | the build core's population readers |
| **POP+mean** | POP plus his own mean residual on each target, estimated from his training interactions with empirical-Bayes shrinkage (the prior variance fitted on train people) | the simplest per-person learning: an offset |
| **POP+LR** | POP plus a person-specific low-rank correction (rank 2) of the context → target map, fitted on his training interactions with shrinkage toward 0 (the prior fitted on train people) | per-person response structure: "his 'I'm fine' means what it has meant" |
| **POP+LR+act** | POP+LR with the "agent's" last act entering the person-specific part | the sweep's own-act-conditioned partner model |
| **ORACLE-person** | POP+LR fitted on all his interactions, test included, scored in-sample | an upper reference, not a decision |

The hyperparameters (ridge penalty, shrinkage prior, rank) are fitted on train people by inner person-disjoint folds. Each held-out person's adapter sees only his own training interactions.

## 4. Readouts

**Learning gain** G(k) = (loss(POP) − loss(model)) / loss(POP) on his held-out interactions:
- per target;
- per model;
- at each k (within session) and each s (across sessions).

The loss is MSE in e64 space for content, and MSE of rank-normal latency and length for timing. Intervals come from a person bootstrap over held-out people (2,000 resamples, seed 0).

**Shape.** The slope of G against log minutes, as a learning curve.

**Structure beyond an offset.** G(POP+LR) − G(POP+mean). Does anything person-specific beyond his average get learned?

**Own-act conditioning.** G(POP+LR+act) − G(POP+LR). Is his response to the agent's acts person-specific?

**Strata.** Naturalistic and improvised, reported separately. Improvised partners follow scenarios, so their "him" is partly a script.

## 5. Sealed predictions (to be fixed after an outcome-blind count, before any fit)

The minimal effect needs a reason, set before the counts:
- a per-person gain of **5 % of the population residual at 1 h** is about what the build core's per-person adapter (H_id) would need to move its display noticeably;
- it is to be checked against the build core's numbers in the critique.

| Id | Readout | Pass | Null | Otherwise |
|---|---|---|---|---|
| **P0** (gate) | POP beats a constant on each target (held out) | lower bound > 0 | instrument cannot see the target | – |
| **L1** | G(POP+mean) at the largest k, per target | lower bound > 0.05 | upper bound < 0.05 | inconclusive |
| **L2** | G(POP+LR) − G(POP+mean) at the largest k | lower bound > 0 | upper bound < 0.01 | inconclusive |
| **L3** | G(POP+LR+act) − G(POP+LR) | lower bound > 0 | upper bound < 0.01 | inconclusive |
| **L4** (report) | slope of G against log minutes; the across-session G(s) | – | – | the learning curve |

**Author's predicted values:**
- timing: L1 passes (people have stable tempos, as Cavalcanti & Skantze's speaker share suggests);
- content: L1 is small but positive (topics and phrases recur);
- L2 is near 0;
- L3 is near 0;
- the slope is shallow.

So the expectation is that an hour teaches an **offset** (tempo, vocabulary) and little **structure**.

## 6. What each outcome decides

| Outcome | Design consequence |
|---|---|
| L1 null on all targets | An hour of words and timing teaches almost nothing person-specific. B_T's per-person learning is not where the agent's richness can come from at this scale. The richness requirement (K14) must be met by structure over topics, episodes and time, not over people |
| L1 passes, L2 null | Per-person learning is an offset (tempo, vocabulary). The build core's per-person adapters suffice. Their prior is set from the measured shrinkage |
| L2 passes | Per-person response structure is learnable within an hour. A B_T representation that learns it (low-rank per person, shared across people) has a measured target and a slope to beat. This is a **core-candidate direction** for the learning sector, under reading B |
| L3 passes | His responses to the agent's own acts are person-specific and learnable. That supports the sweep's own-act-conditioned partner model. It may only inform knowing, never score choices (L25) |
| Across-session G(s) ≥ within-session G(k) at matched minutes | What is learned persists across days: the relevant case for living |

## 7. Rules

- **Labels:** no emotion field, model or classifier. e64 and MiniLM only. WT timing (no VAD) unless Q41 allows it.
- **Data stays on the Mac:** per-unit features stay outside git. Only aggregates are printed or written. No text goes to the Claude route.
- **Fold discipline:** no frozen M3 fit as an input. Population models are fitted on train people only, and each held-out person's adapter on his own training interactions only.
- **Q15:** this measures people and learnability. It is not a criterion for ranking cores, and no fitted model is loaded by the engine.
- **K4:** his face is never a target or an input, so the measurement asks exactly what the agent may learn.
- **Split discipline:** train people for every fit and choice. Held-out people are the splits_v3 val and test sides; which one decides is to be set in the critique, given the counts. Sealed before any fit.

## 8. Open points for the critique

- Whether e64 MSE is a meaningful content loss. Alternatives: a retrieval rank among candidate next utterances, or a small local LM's log-likelihood (the M1 model, if Q41 and M1 proceed).
- Whether within-session "later" without a released order undermines the learning-curve reading.
- The minimal effect's reason.
- Power: the people with ≥ 6 interactions in a session (most), and the 96 improvised repeat pairs.
- Whether improvised scripts make "him" partly the scenario.
