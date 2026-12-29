# The central design problem, as changed by the operator on 2026-12-01 (second decision of the day)

This file records the operator's decision verbatim in substance and states what it withdraws. It is binding. It **amends** problem-cascaded-coupling.md: the conversation structure stays (Kyutai STT, Claude, Kokoro af_bella, the engine, a small learned turn model, all live on the M1 Pro at ≤ 12 GB), but the object of invention moves from the coupling to **the engine's internal state itself**.

Received in chat at about 2026-12-01T03:30Z.

## The decision (the operator's words, kept close)

**1. Preventing copying is not a goal.**
- Humans mirror unconsciously, and mirroring may emerge.
- **Drop every requirement, bound, ledger, budget and measurement whose purpose is to prevent copying.** That covers:
  - the K rules' copy guards;
  - the per-expression copy ceilings;
  - the route typing (T/H/R) and the KL budgets as copy guards;
  - the "copying never an attractor" clause of Q18.
- **Keep innate physical limits only.**
- Mark the affected parts of the frame, A′ and M6 as withdrawn or reduced, and say what remains of M6.

**2. Principle 6 is rewritten.**
- Social bonding is one of the agent's **satiable homeostatic needs**.
- The partner's **affiliative signals** (smiles, laughter, warmth in voice and words, attention) satisfy it, and they are **learned from by living**.
- Because the need satiates, nothing maximises the user's expressions: once the bond need is met, its pull fades.
- **Nothing optimises the user's face, smile count or engagement as an objective.**

**3. Where the mathematics must go.** In A′, the engine's internal state n_t only serves as the attention query; its own structure and dynamics are empty. **That is the core problem.** Design the internal state itself, with mathematical depth on the level of attention, not a few scalar variables or linear maps:
- **(a)** what the state is (its space and structure), and how emotion emerges from it without labels;
- **(b)** how the agent reads the partner **through its own body**. The partner's signals pass through the agent's own expressive and bodily model, not through a classifier;
- **(c)** how needs, including the satiable bond need, shape the state and its dynamics;
- **(d)** how living reshapes it: what is learned online and in nightly replay, and from which signals;
- **(e)** how the state drives timing, face, voice and the coupling to Claude, with no numbers or words about the state in Claude's prompt.

**Derivations and proof sketches** are required for the properties the design claims. For example:
- stability of the state dynamics;
- satiation of the bond need (no runaway maximisation of the partner's expressions);
- what is identifiable from Seamless data;
- what learning by living converges to.

Mathematics-paper rigour is not required. **The mathematics must constrain the design, not decorate it.**

**Rules that stay:**
- no emotion labels or classifiers below Claude;
- no hand-coded behaviour rules;
- runs live on the M1 Pro 16 GB, with the whole stack at or under 12 GB;
- evaluation with published benchmarks and protocols, used as published.

**Process:**
- **Read widely before designing:**
  - affective neuroscience and allostasis;
  - active inference and interoception;
  - social bonding and affiliation models;
  - embodied simulation;
  - state-space and attention-based sequence models;
  - continual learning.
- **Then iterate:** design several candidates, critique them, and keep the strongest.
- **Hand off surviving designs** with derivations, a training spec and a measurement spec to research/mechanism/to-test/.
- Write only under research/mechanism/.

> **Replaced on 2026-12-29** by "Needs as in humans" (brief.md; problem-core-operation.md, last section). The section below and the rows on K4, K4b and L25 are history.

## Principle 6 as rewritten (for the build session to carry into brief.md; this session writes only here)

> 6. Homeostasis, not reward maximization. Every body variable is satiable. Social bonding is one of these satiable needs: the partner's affiliative signals (smiles, laughter, warmth in voice and words, attention) satisfy it and are learned from by living. Because the need satiates, nothing maximises the user's expressions; once the bond need is met its pull fades. Nothing optimises the user's face, smile count or engagement as an objective.

**What changes in practice.** The old Principle 6 said "no reward for the user's smiles", and K4 turned that into "nothing his face writes may teach or score". The new principle allows his affiliative signals to **satisfy a need and to be learned from**. It forbids only an **objective** that maximises them.
- **The hard property to show** is that a satiable bond need, learned from by living, does not turn into a smile maximiser in the agent's long-run behaviour.
- That is a derivation the operator asks for, and it is the first thing any candidate must prove.

## The constraint set, after this decision (constraints.md is annotated to match)

| Item | Status | Why |
|---|---|---|
| K1 (the per-expression copy bound) | **withdrawn** | a copy guard |
| K2 (the ledger as a slope bound) | **withdrawn** | a copy guard |
| K3 (the shadow's scope) | **withdrawn**. The shadow run is no longer required for anything | existed to define the copy counterfactual and the partner-free learning sector |
| K4 (learning and scoring never read his face) | **replaced.** His affiliative signals may satisfy the bond need and be learned from by living. **No objective, score or learning target may maximise his expressions, smile count, engagement or time** | rewritten Principle 6 |
| The two-sector body (B_F felt / B_T learning) | **withdrawn** as a requirement | it followed from K4 |
| K4b | **replaced** by the line above. Conditioning on his face is free. Scoring a choice by its predicted effect on his face or engagement is still forbidden (it is an objective on his expressions) | rewritten Principle 6 |
| K5 (tempo) | **withdrawn** | a bound on his influence through tempo routes |
| K6 (memory) | **withdrawn as written.** Shadow content, "nothing memory-derived sets the echo" and "no write rule reads his face" were anti-copy or K4 consequences. Memory may now store his signals as experience | |
| K7 (sensors) | **kept** | physical facts about the readers |
| K8 (closed loops through T) | **withdrawn** | an influence-counting guard |
| K9 (Claude) | **kept** | no state in the prompt; drafts, forks and selection; snippets |
| K10, K11 (data, human dynamics) | **kept** | facts |
| K12 (no hand-written behaviour rules) | **kept.** "Per-expression ceilings" among the allowed innate parts now means **innate physical limits only**: muscle and actuator range, rate limits | |
| K13 (no emotion labels or named emotion variables) | **kept** | |
| K14 (richness), K15 (ground up), K16 (novelty, reading B) | **kept** | |
| L25 (a model of his replies may inform knowing, may not score choices) | **narrowed** (corrected 2026-12-01T03:52:20Z): choices may be valued by the expected drive reduction of a satiable need, including predicted affiliation from him when there is a bond deficit; never by an unbounded function of his predicted expressions or engagement. The proof that this stays bounded is obligation C3 in candidates/internal-state-obligations.md | the rewritten Principle 6 lets a satiable need act on his signals; "kept" as first written would have forbidden the bond need from acting at all |
| L26, L27 (K4 narrows the space) | **moot**: K4 is gone | |
| L28 (a hand-off may not presume a safety-row change) | **kept** | |
| Q18 | **reduced.** Dropped: "copying is never an attractor". Kept: no single quantity runs the face from flat to copy, i.e. per-channel strengths set by context and relationship, sign-flippable, within innate physical limits (a richness and form rule, not a copy guard) | |

## What is withdrawn or reduced elsewhere in the search

| Item | Status |
|---|---|
| The frame (coupling-round-2 §1, §7–9): route typing P/H/R and its accountant | **withdrawn** as copy guards. Kept: the learned joint laugh/speech onset policy, the stated-costs discipline, and partner-free snippet retrieval as an option, not a requirement |
| A′ (cascade-round-2.md; cascade-a-prime-addendum.md) | **reduced.** Withdrawn: §2's route table, ε_m and ε_T budgets, c_R ceilings, the KL accountant and its reference p⁰ (addendum §9–§10), the per-move "innate ceiling" c_m as a copy ceiling (it remains only as a physical bound on move rate), and the closed-loop no-attractor check (addendum §6). **Kept:** the competing-risk hazard over a learned move codebook, need-conditioned attention over his contributions, form in the agent's own face coordinates, Claude's words and the turn start. **The operator's diagnosis stands as the core problem:** n_t there is an empty query |
| BC1 (ε_T costs) | **withdrawn**: ε_T was a copy guard on his raw signal. Q51 is moot. There is no longer a reason not to use his raw audio and face at once |
| F22, the ledger, the governor, the typed-route guard (D168 a) | **withdrawn** as requirements. That is build work and the build session's to carry out; recorded here |
| M5's stage-A human ranges | **kept** (evaluation) |
| M6 | **reduced.** See measurements/state-uptake.md amendment v3 |

## The next work (search session)

1. **Reading round 7**, in the originals, across the six areas above, with notes under notes/ and the index updated.
2. **Candidates for the internal state:** several, each with (a)–(e), and derivations for stability, bond satiation, identifiability and learning convergence.
3. **Critique** against the rules that stay, the novelty test (reading B), and the operator's "mathematics constrains the design".
4. **Hand off** the survivors with derivation, training spec and measurement spec. M6's pipeline (arms, controls, planting, person-cluster statistics) is the natural measurement harness for any new state: its n_t slot is where a new state goes.
