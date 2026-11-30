# Critique of cascade round 2 (A′) (2026-12-01)

An independent critic (a subagent that did not write the design) reviewed cascade-round-2.md and ran short arXiv and web searches; its novelty leads rest on search snippets, not full texts. This file records the critique faithfully, condensed.

## Verdict

**Proceed to the M6 hand-off after fixes 4 and 9–12.** Do not build A′ until M6 passes against a constant-query attention arm. Fixes 1–3 and 5–8 are needed before A′ is built, not before M6.

## Round 1's fixes

- **Applied:** 1, 2, 7, 9, 10, 11.
- **Partly applied:** 3, 4, 5, 6, 8, 13.
- **Not applied:** 12. C is cited as in §4, but §4 does not contain it.

## Main findings

1. **Codebook.**
   - VQ itself is a general learning bias. But the face-excursion onset threshold, the feature weights and the fixed-length face encoding are hand rules.
   - A single multinomial process cannot represent a smile and an "mm" at once. It needs per-modality processes or joint marks.
   - Rendering a VQ centroid gives the averaged, blurred face the critique warned about. Use a code-conditioned decoder or a medoid.
2. **Words.** The "most frequent ≤ 2-word transcription" bank lets the engine choose words with content, such as "oh no", against Principle 4. Instead, each turn Claude writes K short replies, and the engine only selects one and its timing: selection, ≤ log K nats (K9).
3. **No valid shadow exists.** The turn model hears his raw audio, which mixes T (words) with F (prosody). So the shadow's hazard must use a T-only input, such as voice activity synthesised from STT word times, and the gap between real and shadow hazards must be bounded.
4. **The KL clip.**
   - Use the exact per-frame categorical KL over the M+1 outcomes, not a per-move point-process formula. Under the softmax, every η moves every move's probability.
   - State a per-turn budget, and how it composes.
   - Tokens created by F-detection, such as his laugh and face excursions, are typed T but exist only because of F. The neutral pass must drop them.
   - A runtime laugh detector would be a classifier.
5. **The runtime intercept.** Learning the operator's intercept from shadow acts fits the agent's own outputs: self-reinforcing, and an attractor. Set it to 0 (population), with slow drift only through B_T.
6. **The R route.**
   - Measure the slope with real held-out audio time-stretched with pitch preserved, not synthetic audio.
   - η^pop sets onsets, not speaking rate.
   - A closed-loop non-attractor check is needed: he speeds up, the agent answers faster, he speeds up again.
   - S50 was removed without a replacement; state the attenuation operator and how a timing shadow is computed.
7. **M6.**
   - **The main confound:** n_t is built from his words, but no baseline sees his words. Add:
     - a content-matched baseline: his e64, q̂, L_d inputs, her own 60-s history;
     - a capacity-matched GRU over the same inputs, trained end to end. If it matches n_t, the "engine's state" claim fails;
     - a time-shuffled n_t.
   - **The novelty test** is need-query attention against **constant-query attention over the same tokens.**
   - **State these:** M6 uses her factual acts and the engine's day-1 state, with population maps.
   - **Power:** pre-register a minimal effect, the cross-fit folds, a person-cluster bootstrap, a multiplicity rule, and a pilot power estimate.
   - **Data:** storing VAP embeddings of other people's audio goes beyond D95's "numbers". It needs an operator question, and Mac-only training is feasible (about 20 GB).
8. **Novelty.**
   - Attention over past events inside a point-process intensity is the Transformer Hawkes Process (2002.09291).
   - Reply-to attention exists in response selection (1806.09102, 2110.12646).
   - A state-conditioned query is standard.
   - In-domain: Ishii et al.'s labelled willingness; 2402.08837; RESPOND.
   - **The empty cell holds: no learned, label-free, time-varying agent state is used as the query.** Under reading B, A′ is "attention-level" only if M6 shows the need-query beats the constant-query arm.
9. **Rules and labels.**
   - The cluster → renderer assignment is a hand labelling. Declare it a data-type guard or learn it.
   - The face threshold is a hand rule.
   - A runtime laugh detector would be a classifier.
   - The constants (≤ 2 words, M ≈ 24, J ≤ 16, 30 s) are learning-bias constants: declare them, and sweep them.

## Required fixes (13)

1. Per-modality or joint-mark hazards.
2. Engine selects among Claude-written short replies.
3. A code-conditioned decoder or medoid.
4. A T-only shadow hazard.
5. Exact categorical KL with a per-turn budget.
6. Neutral pass drops F-detected tokens; no runtime laugh classifier.
7. Drop the shadow-learned intercept.
8. Real time-stretched R slope, attenuation and timing shadow, closed-loop check.
9. M6's content-matched baseline, capacity-matched GRU, shuffled n_t, and constant-query ablation.
10. M6 uses factual acts and the day-1 state; handle q̂.
11. Pre-registered effect, bootstrap, multiplicity and pilot.
12. An operator question on storing VAP embeddings.
13. Define C, and cite RESPOND, Chowdhury and Ohnaka.
