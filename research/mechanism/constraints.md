# The constraint set, after four dropped candidates (written 2026-11-29)

The brief asks that the core be derived from the constraints, not from a framework. Four candidates and seven sketches have now been critiqued. Each failure found a constraint, recorded as lessons L1–L24 at the ends of the candidate files. This file states them together, as precisely as the critiques allow, so that:
- every new candidate is checked against all of them before critique;
- the space left for novelty is visible.

Binding sources: brief.md (Principles 1–10, Long-term goal); research/questions.md (Q18, Q20, Q22, Q26, Q29 with its 2026-11-28 extension, Q36); research/foundations/conjecture-five-passes.md; the build core research/foundations/design-cayley-ledger.md.

> **Operator decision, 2026-12-01 (second; problem-internal-state.md): annotations.** Preventing copying is no longer a goal, and Principle 6 is rewritten (social bonding is a satiable need; his affiliative signals satisfy it and are learned from; nothing optimises his expressions as an objective).
> - **Withdrawn:** K1, K2, K3, K5, K8, the two-sector body, L26 and L27.
> - **Replaced:** K4 and K4b (his signals may be learned from; no objective, score or target may maximise his expressions, smile count, engagement or time); K6 as written.
> - **Kept:** K7, K9–K16 (K12's "per-expression ceilings" now means innate physical limits only), L25 and L28.
> - **Q18 reduced:** "copying is never an attractor" is dropped.
>
> The text below is kept as the record of the earlier constraint set. Read each item with the status above. The table is in problem-internal-state.md.

> **Operator decision, 2026-12-29 (change of centre; problem-core-operation.md, last section): K4, K4b and L25 are revised again.** Within her own needs she may want his attention, affection and approval and act to get them, as people do. Outside of her own needs nothing in training or in the system is set to maximise his smiles, his attention or the time he spends.

## 1. Signals and typing

| Symbol | What | Notes |
|---|---|---|
| H_F | his face, head, gaze, voice prosody, breathing | F-typed |
| H_T | his words (normalised transcript, no laugh or face markers) and their times | T-typed |
| O | the agent's own outputs: face y, voice v, words w, speaking onset | |
| B | the agent's innate body (satiable drives) | |
| C | Claude: text in, text out, forkable, several drafts, no logits | |
| Σ | the shadow run: the same agent with H_F held at his neutral | |

**K1. The per-expression copy bound (given; conjecture Theorem 1).** On each output channel k, the partner-caused part Δy_k = y_k − y_k^Σ has toward-copy slope ≤ c_k against his counterpart channel, at the ledger's windows and lags, summed over every route.
- It is enforced at the output (the ledger, the revised net).
- It is not a place for novelty.

**K2. The ledger is a slope bound, not a size bound (L21).**
- It limits movement *toward* his same channel only: one-sided, attenuate-only, skipped below his floor.
- A partner-caused change away from him, or on another channel, passes at any size.
- So no bound on any non-face output (words, onset, memory, Claude's context) follows from it by post-processing.
- A bound on such a route needs a **divergence-type** bound on the route's own output. An example is a per-turn privacy-style bound, D(P(w | H_F) ‖ P(w | H_F neutral)) ≤ ε, composed over turns, as revision 1's Claim L had.

**K3. The shadow's scope (L22).**
- Σ is a valid counterfactual only until the agent's own words first differ between the two runs; after that its conversation is fictional.
- Any property that needs Σ must be **single-step**: stated per turn and composed.

**K4. Learning and scoring never read his face (Principle 6; L4, L12, L18, L23).**
- No learning target, sample weight, write rule, replay weight, draft score, care or curiosity term may be a function of H_F.
- Nor may any of them be a function of anything H_F writes: a body sector his face moves through appraisal (Q22), or a prediction model that reads H_F (the build core's 𝓜, its care need).
- His words enter credit only as recorded disturbances: do(his words = factual).

**Consequence of K4 with Q22.** Q22 requires strong expressions from both his words and his face, through the agent's own appraisal. K4 forbids anything his face writes from teaching or scoring. So the body is necessarily **two-sectored**:
- a *felt* sector B_F, which his face may move, and which may drive expression and knowing;
- a *learning* sector B_T (equivalently, the shadow's body), which only T, own acts and time may move, and from which every learning signal and score is computed.

Every dropped candidate broke this somewhere. Any new core must have it explicitly.


**K4b. Conditioning is allowed; optimising and learning are not** (a clarification of K4, written 2026-11-30 from Report 2, L5, L18 and L23). The agent's choices (drafts, initiative, displays) may be **conditioned on** his face as an input: it may comfort him because he looks sad. They must not be **scored by** anything that predicts how his face, his engagement or his time will change after the choice (Report 2 withdrew that). Nothing his face writes may be a learning target. Where then does a face-conditioned policy come from?
- (i) **Innate reflexes**, under the ceilings.
- (ii) **Imitation of recorded people's choices** given the speaker's face (Q26 source 2): how recorded listeners acted when the speaker looked like this. Here his face is an input to a population prior, never a teacher of this agent.
- (iii) **Claude**, which reads only the transcript.

So the agent's own learning by living shapes what is conditioned on *his words and its own body*. What it does in response to *his face* is fixed by reflexes and the population prior. That is the structural answer the constraints give to "how can it care without being trained by his face". Whether that is enough is open problem 2.

**K5. Tempo (T1; L6, L17).**
- No quantity computed from T may count events or integrate rates.
- Refresh, re-entry and "lasts while the topic returns" must take max-of-decaying-latch forms, or be counted as tempo routes.

**K6. Memory (L2, L3, L8).**
- Any replay of the agent's own past states or displays uses shadow (partner-free) content.
- Nothing memory-derived sets a gain, a gate or the echo.
- No write rule reads his face.

**K7. Sensors (L9, L10).**
- Action units are floored and bounded, so exact invariances on them fail: only bounds hold.
- Reductions must rank directions by predictability, not variance.

**K8. Closed loops through T (L11, L16).**
- His face reaches T indirectly through the agent's own words, its timing and his replies.
- A design must count every such loop, or make it single-step and bounded under K2–K3.

## 2. Channels and data

**K9. Claude.**
- Influence is selection (≤ log K nats per resampled block) plus composition of the context (verbatim spans only).
- What arrives inside Claude may be a task-vector-like label among its own registers (Hendel 2023).
- Claude never sees state as numbers or words (Principle 4).
- The approved constant text is fixed; any new fixed text needs the operator (Q36).

**K10. Data scale (L14; mac-m3-measured-dyad-facts.md).**
- Offline: about 20,000 recorded interactions of about 3.5–4 minutes, about 61 utterances each, with 2–3 rare events each. They are grouped into sessions in which one pair does a median of 9 interactions (about 30 minutes), so the same pair's consistency across interactions is estimable (corrected 2026-11-29; notes/mac-m3-measured-dyad-facts.md). **But after the person-disjoint split, the naturalistic partner graph is nearly separate pairs** (measured 2026-11-30: 502 train people, 91 with ≥ 2 partners, a 2-core of 15 people, 167 components). So a partner-specific effect cannot be separated from the listener's own consistency or her day in naturalistic data. Only the improvised graph (2-core 66 people, 156 dyads; largest component 187) can separate actor, partner and relationship. Words predict a listener's face change with R² 0.0017 (D134).
- Minute-scale face coupling between partners exists only in the smile group.
- The speaking face is mostly articulation.
- No audio features; no interoception.
- Living: one person, a few hours a day.
- Emergence by scale needs 3–5 orders of magnitude more data than one person gives (reading round 3).

**K11. Human dynamics (reading round 2).**
- Affect updates are affine and expectation-relative, kept per partner, with forgetting.
- Time scales run from seconds to hours.
- No demonstrated hysteresis in daily life, and no abrupt resets.
- Positive input speeds the decay of negative states.
- Episodes are lengthened by re-entry (rumination) and by importance.

## 3. Rules on the form of a candidate

- **K12. No hand-written behaviour rules anywhere** (Q29 and its extension). Allowed innate parts: the body, reflexes, newborn muscle patterns, the per-expression ceilings, and general learning biases.
- **K13. No emotion labels or named emotion variables** (Principles 1–2).
- **K14. Richness** (brief, expressive structure). Not a few gauges with affect read out (Q7 answer): content-dependent selection, structure over people, topics, episodes and time, and a demonstrated effective dimensionality.
- **K15. Ground up (L20).** Plug-ins inherit the build core's face-typed internals. A candidate at the centre defines its own sectors and typing; only the sensors, outputs and the given safety layer are kept by default.
- **K16. Novelty.** A capability no existing mechanism shows in an equivalent problem (reading A, in force until the operator answers report 3).
  - Prior work already known to cover the following: TEM-t and PaTH (position-keyed memory); InputDSA and Euclidean alignment (invariant reading); EntNet, MemoryBank and FAtiMA (content-bound affect with refresh); concept bottlenecks and Fisac's t-predictability (face as the channel to words); Backpropamine and ANML (state-controlled plasticity); Eldar's pooled prediction error (global mood).

## 4. What the constraint set leaves open

The binding constraints are K1–K8, K12 and K13. Together they force:
- a two-sector body;
- single-step, divergence-bounded routes from his face to anything that is not a face channel;
- a learning sector that never sees his face.

The open degrees of freedom, where a new mechanism could still sit, are:
1. **What the learning sector B_T is.** Its structure over people, topics, episodes and time (K14), and its learning rule from one person's little data (K10), with no face signal (K4). Every richness requirement must be met here, because it is the only sector that learns.
2. **How B_F and B_T relate.** The felt state may know him fully (Q20) but may never teach. What computation lets a state that cannot learn from his face still come to respond to *him* specifically? Today that is only through his words and the agent's own body. This is the hardest open problem the constraints expose, and no candidate has addressed it.
3. **How T content enters B_T** with aboutness, under K5's latch form.
4. **The display generator.** The readiness preview from candidate 4 survives as a component.
5. **The divergence-bounded route to Claude** (K2, K3, K9). No surviving design has one beyond the build core's revision-1 Claim L.

Item 2 is new as a stated problem. It is the dyadic version of learning from a teacher whose signal one is forbidden to use: the agent must become specific to a person while only that person's words, never his face, may shape what it becomes. The next design step aims there.

## 5. What the constraint set leaves for a model of him (added 2026-11-30)

Working through the sweep's suggested direction (an own-act-conditioned partner model in the learning sector) gives three lessons.

**L25. A model of his replies may inform knowing, but may not score choices.**
- Suppose the agent predicts what he will say after each of its candidate acts, and scores the acts by how his predicted words would move its own body.
- Then it optimises his replies: it would learn to elicit reassurance, praise or engagement.
- That is the approval route K4 closes. The build core avoids it by crediting his words only as recorded disturbances (do(his words = factual)).
- So a model of his replies has two admissible uses: knowing (it shapes the agent's reading of him), and the agent's anticipation of its own body *given* his words as they come.

**Where "becoming specific to him" can then live.** Three places, all of them conditioning, none of them optimising:
- **(a)** How *his* words move *the agent's* body: a per-person map from his words to its own body change, learned from the body (B_T).
  - Example: his "I'm fine" comes to mean what it has meant from him.
  - The build core's per-person word → V map and H_id adapter are this already.
- **(b)** How the agent reads him, on the knowing side (Q20). His face may enter here (B_F), but it may not teach (b) or (a).
- **(c)** Which of the agent's own past moments with him are recalled: retrieval keyed on its partner-free own state (L2).

**L26. The build core occupies most of this feasible space.** Its per-person calibration, H_id taught by words, the word → V map, need-conditioned retrieval and the population imitation prior (the gate, L_d, q̂) are (a)–(c) plus K4b's imitation route. Under K1–K16 a new core can differ from it only in:
- the *representation* of the learning sector (what structure the per-person maps have, and how they share across people, topics and time);
- the display generator (for example, the readiness preview that survived candidate 4);
- the composition of Claude's context.

None of these is where the brief puts the centre of the engine. This is consistent with the novelty analysis (novelty-analysis.md). It is the novelty counterpart of the five-pass conjecture: as the operator's rules stand, the space left for a new *core* is narrow.

**L27. The constraint that does the narrowing is K4 together with K4b:** his face and his replies can be conditioned on but never optimised or learned from. A wider space would need the operator to relax K4. For example, he might allow learning from *his replies*, with a divergence bound on how much any choice can shift his reply distribution: a privacy-style bound on influence rather than a ban. That is the operator's decision, not the search's. It is recorded here as the one lever found that would open the space.
