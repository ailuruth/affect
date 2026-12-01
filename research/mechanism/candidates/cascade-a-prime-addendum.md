# A′, build-time addendum: the eight fixes needed before A′ may be built (2026-12-01)

**REDUCED BY THE OPERATOR'S DECISION OF 2026-12-01 (problem-internal-state.md):** every anti-copy part is withdrawn: route typing P/H/R as a copy guard, the ε budgets and KL accountant, the c_R and per-move copy ceilings (only physical limits remain), the shadow as a requirement, and the no-attractor check. The operator's diagnosis is the open problem: the engine's internal state n_t is used here only as an attention query, with no structure or dynamics of its own.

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

## 9. Version 2: the critique's six fixes (candidates/critique-cascade-a-prime-addendum.md)

**9.1. One divergence bound for H and R together (fixes 1–2).** The reference distribution p⁰, per process and frame, is now the **fully partner-free hazard**, which has three parts:
- η^{pop,T}, computed with κ_R = 0;
- the agent's **own channel synthesised from the shadow's own acts**: a third turn-model pass in which the agent's TTS audio is replaced by the shadow's voice-activity and prosody targets;
- tokens with his F features at neutral and no F-created token.

The per-frame exact KL(p ‖ p⁰) is clipped by bisection against the per-turn budget, so **his whole influence** (H through the tokens, R through his raw prosody, and his effect on the agent's own prosody re-entering the turn model) is bounded by ε_T per turn.
- The slope ceiling c_R stays as an **extra** guard, not the bound.
- The y_C → own-prosody → turn-model route is counted inside the KL.
- The K8 loop (H-caused onsets → his replies → T → B_T) is bounded per turn by the same ε_T, composed over turns.

**Budget allocation, named:**
- V and F share ε_T;
- the accountant gives each frame at most twice its share of the remaining budget over the turn's expected remaining frames.

**Stated cost.** In long turns, responsiveness to his face and voice fades as the budget runs out. That is the price of a per-turn divergence bound.

**Compute.** Three turn-model passes per frame, about 27 ms of the 100-ms frame on the M1, measured at 9 ms per pass.

**9.2. STT lag in the T-only hazard (fix 3).**
- η^{pop,T} is trained on Seamless word times **delayed by the measured Kyutai STT lag**: the latency distribution, measured on the Mac, sampled per word. So train and runtime match.
- **The stated cost.** The partner-free hazard lags real voice activity by the STT delay, about 0.6–0.75 s, so the fully partner-free agent would be slow. The difference κ_R(η^raw − η^T) carries that timing information, and it is **inside the KL bound** now. So the agent's fast timing is bounded his-influence, not free.
- This is the design's main tension, and it is stated plainly: **fast turn-taking needs his raw audio, and his raw audio is his influence.** ε_T sets how much of the human-fast timing the agent gets. M6 and the M5 human ranges inform its choice; it is the operator's.

**9.3. Claude's short replies (fix 4).**
- The short replies come **only in the main-draft call** at his turn end.
- **No worded backchannel is produced during his turn.** During his turn, only wordless vocal moves and face moves are rendered.
- **The replies need new fixed text in the fork lines,** which requires the operator's approval (Q36), and it is put to him. Until then, K = 0: no short replies, and worded moves are only turn starts with the main draft.
- **The scorer's training target:** none exists in Seamless. Until one is designed, the choice among the K replies is uniform, not learned. That is stated as open.

**9.4. The face decoder (fix 5).**
- **Context** = the move code + the partner-free state n_t + the last 2 s of the agent's own face channels.
- **The shadow** uses **common random numbers** (the same VAE noise draw) for the factual and shadow decodes, so the ledger's Δy is the partner-caused part, not sampling noise.
- **The K1 sum per channel:** the decoder's output joins L_d, y_C and y_o on the same face channels. The ledger bounds the **sum's** toward-copy slope per channel at c_k, as it does for every route. The decoder does not get its own ceiling outside that sum.
- **Q18 per channel.** The per-move read-out is replaced by per-move, **per-channel** gains, each signed and capped. Route H's λ is a single attenuate-only factor, named as such under Q18: it can only reduce his influence, never run a channel toward copy.

**9.5. Laugh voice.** The laugh synthesiser's parameters come from the same code-conditioned decoder's vocal branch, not from a centroid.

**9.6. Constants and guards (fix 6).**
- **Declared, with sweeps:** K ∈ {0, 2, 4}; M_V, M_F ∈ {12, 24, 48}; J ∈ {8, 16, 32}; the window ∈ {15, 30, 60} s; the autoencoder width ∈ {16, 32}; the stretch range; ±25 % in the closed-loop check.
- **ε_T is the operator's.**
- **The voice codebook's feature scaling** is learned the same way as the face codebook's: a small autoencoder on the vocal event features, with the VQ on its latent.
- **The data-type guard per event:** an event voiced with no transcript goes to the vocal synthesiser; one with words goes to Claude's text. A cluster's renderer is not used; each event's type is.
- **Nearest-segment attachment** is replaced by attaching each of his F features to **every** token, weighted by a learned temporal kernel.
- **The closed-loop check** sweeps the simulated speaker's accommodation gain up to the train-side per-person p90. Its standard, "no faster than the population pair", is stated as a choice.

## 10. Version 2.1: the spot-check of version 2 (2026-12-01)

The spot-check gave four items. With them applied it judges the addendum "sound for a build hand-off once M6 passes".

**10.1. A single-step reference, anchored to the factual history (item 1, the main defect).**
- **Why version 2's reference failed.** Its third pass swapped in the shadow's own onset history. After the shadow's onsets diverge, that reference reads his factual reaction beside a shadow agent he never heard (K3-fictional). So the chain rule's sum no longer bounded the turn's divergence.
- **The reference now, per frame t.**
  - p⁰_t = the onset categorical computed on the **factual** history h_t (the factual onsets, his factual words and timing), **with three changes only:**
    - (i) his raw-prosody contribution removed: κ_R = 0, using η^{pop,T} on the STT-lag-matched word times;
    - (ii) his token F features at neutral;
    - (iii) the agent's own channel **re-rendered with the factual onsets but with the H-dependent own prosody** (the part of y_C and y_A that his face moves) **at his neutral**.
  - **One own-channel representation in both passes.** Both p_t and p⁰_t read the agent's own channel as **voice-activity plus prosody targets** (F0, EN, RT, PAU), not TTS audio. The turn model's own-channel input is retrained on Seamless train in that same representation, built from the listener's VAD and voice numbers. So the format is the same in both passes and in training.
- **What then holds.**
  - KL(p_t ‖ p⁰_t) is single-step on the shared history.
  - The chain-rule sum over the turn bounds the divergence between the factual onset sequence and the one that would follow if, at every step, his raw prosody, face features and face-driven own prosody were neutral (K3: per-step, composed).
  - The per-turn budget ε_T then bounds his whole influence on onsets, in that per-step sense.
- **Compute:** three passes, as before (raw; T-only; T-only with neutral own prosody), about 27 ms per 100-ms frame.

**10.2. The accountant, declared as a safety-layer constant (item 2).**
- **The rule.** The frame allowance is min(remaining budget, γ · remaining budget / R̂), with **γ = 2 declared** and swept over {1, 2, 4}.
- **R̂, the expected remaining frames of the turn,** comes from the **partner-free** hazard p⁰'s implied turn-end distribution, so the allocation does not depend on his influence.
- **A check at his turn ends,** reported: the share of the fast-timing KL (around his turn ends) that the cap removes, at each γ and ε_T.

**10.3. The vocal codebook, typed by data type (item 3).** There are two vocal codebooks:
- **V_w (worded events):** the renderer is Claude's text, i.e. a turn start with the main draft, or a short reply when K > 0;
- **V_n (wordless events):** the renderer is the vocal synthesiser.

Each fired code has exactly one renderer. There is no majority rule.

**10.4. The remaining items (item 4).**
- **The laugh's vocal branch.** A small conditional model, trained on Seamless train wordless vocal events (V_n), maps (V_n code, partner-free state, context) to the laugh synthesiser's own parameters. Its training targets are those parameters, fitted to each event's voice numbers by the synthesiser's own analysis step (the build core's laugh synthesiser, A9). This needs the D95 voice numbers of the listeners' wordless events.
- **c_R's source:** the per-channel timing-copy ceilings are the per-expression ceilings of the corresponding voice-timing channels (RT, PAU) in the build core's TABLE. No new constant is added.
- **Constants:** the stretch range is {0.8, 0.9, 1.1, 1.25} and the decoder's context is 2 s, both declared and swept ({1, 2, 4} s). The fillers and laughs the STT drops are stated as a further cost charged to the budget.
- **K = 0** stays until the short-reply scorer has a defined training target; a uniform choice is not a learned capability.

**Status.** Sound for a build hand-off once M6 passes Q3a and Q3b, per the spot-check's conditional verdict. Nothing is built before then.
