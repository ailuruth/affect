# A′, build-time addendum: the eight fixes needed before A′ may be built (2026-12-01)

**Purpose.** This prepares candidates/critique-cascade-round-2.md's fixes 1–3 and 5–8, which the critic required before A′ is **built**, not before M6. A′ remains unbuilt unless M6 (to-test/state-uptake.md) passes Q3a and Q3b. This addendum exists so that the build can start as soon as it does. Fix 4 (the T-only shadow) is folded in at §6.

## 1. Two onset processes, so moves may co-occur (fix 1)

A′ runs **two** competing-risk processes, each with its own risk set and move codebook:
- **V (vocal):** codebook from Seamless listeners' vocal events: onset, duration, word count, own F0 and energy summaries;
- **F (face):** codebook from face events found by M6's learned HMM changepoints (θ_F as sealed there), encoded as fixed-length trajectories. The encoding is a 1-D convolutional autoencoder, with its width a declared learning-bias constant.

The attention query, keys and values are shared across the two processes. The per-move read-outs w_m and ceilings c_m are per process. A smile and an "mm" can start in the same frame.

**The feature weighting of each codebook is not hand-set.** The VQ runs on the autoencoder's latent, whose scale is learned.

## 2. Words: the engine never writes any (fix 2)

- **Vocal moves with no words** are rendered by the engine's own vocal synthesis:
  - laughs, by the laugh synthesiser, with parameters from the move's voice-number centroid;
  - hums and breaths, by the same synthesiser's non-laugh mode, if it has one; otherwise not rendered, and stated.
- **Vocal moves with words,** whether a short reply or a turn start, are **Claude's.** At each of his turn ends, Claude's existing draft route also returns K = 4 short replies. These are written by Claude from the transcript, with no state in the prompt, through the approved fork lines.
  - When a worded vocal move fires, the engine **selects** one of the K replies by its learned scorer on partner-free state (≤ log K nats per selection, K9), or takes the turn with the main draft.
- **The ≤ 2-word bank of round 2 is withdrawn.**
- **The data-type guard:** a move cluster's renderer is fixed by data type, not by meaning. Voiced with no transcript goes to the vocal synthesiser; voiced with words goes to Claude's replies; face goes to the face. This guard is declared.

## 3. Face form: a decoder in the agent's own coordinates (fix 3)

**The decoder.** A face move is rendered by a **code-conditioned decoder**: a small conditional generative model (a VAE decoder from the §1 autoencoder), trained on Seamless listeners' face events mapped into the agent's face coordinates (Π̃₀), and conditioned on:
- the move code;
- the partner-free state;
- the context.

**The bounds.** Its output is bounded per channel by the per-expression ceilings, and passes through the ledger like every face route.

**What it is not.** Neither a centroid, which blurs, nor a replayed recording.

## 4. Route H: the exact per-frame bound and a per-turn budget (fix 5)

**Exact per-frame KL.** Per process and frame, let:
- p be the categorical over {no onset, m_1, …, m_M} with the F-typed parts of his tokens included;
- p⁰ be the same with them set to his neutral, and with F-created tokens dropped (fix 6).

The KL(p ‖ p⁰) is computed exactly. If it exceeds the frame's remaining budget, the H contribution to every logit is scaled by one factor λ ∈ [0, 1], found by bisection, until it fits.

**The budget.** Per turn (from one of his turn ends to the next), a sealed ε_T is split across frames by a running accountant. The **sum of per-frame KLs over the turn ≤ ε_T**. By the chain rule this bounds the KL between the H-on and H-off onset-sequence distributions of the turn, because nothing H-caused enters any later P input (§6).

**Composition across turns.** By summation. The per-turn bound is what K2/K3 require, single-step per turn.

**Effect on Claude.** Timing changes which prefix Claude sees at its next call. That effect is bounded by the same per-turn KL, by data processing, since Claude's input is a function of the onset sequence and the transcript.

## 5. No runtime laugh classifier, and the neutral pass (fix 6)

- **His laugh never becomes a token by itself.** Tokens are his **speech segments** only (M6's guard).
- **His non-speech vocal and face events** enter only as F features attached to the nearest speech-segment token, through route H.
- **No classifier** labels his laughs at runtime. The F features are his voice numbers and face-group excursion posteriors, as the engine already reads them.
- **In the neutral pass,** all F features are set to his neutral, and no F-created token exists to drop.

## 6. The partner-free hazard (fixes 4 and 8): a T-only turn input, and the raw-prosody route

**The T-only hazard.** η^{pop,T} is the population hazard computed on a **T-only input:** his voice activity synthesised from Kyutai STT's word times (amendment WT's form), plus the agent's own channel. Its heads are trained on Seamless train with the same T-only input.

**The full hazard:** η^{pop} = η^{pop,T} + κ_R ⊙ (η^{pop,raw} − η^{pop,T}).
- η^{pop,raw} is the hazard from his real audio.
- κ_R is a per-move gain in [0, 1].

**The raw-prosody route (fix 8).** The second term is the R route, carrying his prosody beyond his word timing.
- **Its toward-copy slope** is measured per timing channel. The channels are latency to his turn end, overlap rate, and the onset rate during his speech.
- **The measurement** uses **real held-out Seamless audio, time-stretched** with pitch preserved (rates 0.8–1.25), read once on the Mac.
- **κ_R** is set to the largest value keeping each channel's slope ≤ its ceiling c_R. If the route cannot meet the ceiling at any κ_R > 0, then κ_R = 0. The attenuation operator is therefore explicit.
- **The timing shadow** is η^{pop,T}, which is exactly the hazard with his prosody removed.

**The closed-loop check (no attractor).**
- Two simulated parties: the agent, and a population speaker model whose own rate responds to the agent's as Seamless speakers' does (fitted on train).
- Run from rates perturbed by ±25 %.
- **Pass:** the joint rate never converges to a copy fixed point faster than the population pair does. The criterion is the decay rate of the rate difference, sealed.

**What may learn from what.**
- B_T and the relationship terms use only T inputs and the agent's shadow acts, generated by η^{pop,T} and partner-free state.
- **No H-caused act enters a P input** (fixes 4 and 5).

## 7. The intercept (fix 7)

- **The runtime per-person intercept is 0**, the population value.
- Slow drift reaches uptake only through B_T, which learns from T and shadow acts.
- **Train against runtime differ:** each person's intercept is centred out in training and absent at runtime. That is stated.

## 8. Costs on the M1, and what remains open

**Cost per 100-ms frame:**
- attention over ≤ 16 tokens;
- two categorical KLs;
- one bisection;
- the decoder, only when a face move fires.

All are small beside the turn model's 9 ms. The T-only turn input doubles the turn model's cost to about 18 ms per frame, which is within the 100-ms frame.

**Open:**
- whether the laugh synthesiser has a non-laugh mode (§2);
- whether K = 4 Claude short replies per turn fit the ~450 calls/day budget. **They do if returned in the same call as the main draft**, which needs the operator's approval of the fork-line text (Q36);
- ε_T's value, which is the operator's (as before).
