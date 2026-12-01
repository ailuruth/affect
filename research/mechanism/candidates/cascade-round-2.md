# Cascade coupling, round 2: need-conditioned opportunity attention in a competing-risk hazard (A′), and the measurement that decides it (2026-12-01)

**REDUCED BY THE OPERATOR'S DECISION OF 2026-12-01 (problem-internal-state.md):** every anti-copy part is withdrawn: route typing P/H/R as a copy guard, the ε budgets and KL accountant, the c_R and per-move copy ceilings (only physical limits remain), the shadow as a requirement, and the no-attractor check. The operator's diagnosis is the open problem: the engine's internal state n_t is used here only as an attention query, with no structure or dynamics of its own.

**Inputs.** This round answers candidates/critique-cascade-round-1.md (13 fixes) and the build session's measurements (research/build/timing-model.md):
- MaAI's `en_kyoto` VAP, which never saw Seamless, runs at 10 Hz on the M1 CPU with 9 ms per frame and 0.39 GB;
- the live stack with Kokoro and a turn model totals about 8.7 GB of the 12 GB cap.

**What changed from round 1:**
- B is dropped, its cross-person term untested.
- C is folded in as an R-route gain to be ledgered (§4).
- The style-vector tone route is withdrawn: tone stays on the build's per-channel targets (F0, EN, RT, PAU, rendered through WORLD or Kokoro's internal F0, energy and durations), with the ledger on targets.

## 1. The object

**Clock and risk set.** Discrete time at the turn model's frame grid, Δ = 100 ms. At each frame the agent is either inside a move, in which case it is not at risk, or at risk of starting one.

**Moves, learned, not hand-picked.** A move codebook {m_1 … m_M} (M ≈ 24, plus "no move"), learned on Seamless train by vector quantisation of listener events.
- An **event** is any onset of the listener's voice activity or face-channel excursion. Each is described by:
  - onset;
  - duration;
  - word count;
  - its own voice numbers (F0 and energy summaries, D95's reduction of her own audio);
  - its face-channel trajectory mapped into **the agent's own face coordinates** (Π̃₀).
- **No class names and no thresholds.** Backchannels, laughs, short replies, turn starts and facial reactions are whatever clusters the data forms.
- **Moves with words beyond non-propositional vocalisations are not rendered by the engine.** The engine renders only the timing of a turn start. Claude writes every word (Principle 4).

**Opportunities: tokens carrying his contributions.** At frame t, the set O_t holds his last J ≤ 16 contributions within 30 s, plus one "null" token, which lets the agent self-initiate. A contribution is a segment of his speech, a laugh, or a face excursion. Each token o_j carries:
- **T-typed content:** the e64 of his words in the segment, from Kyutai STT, and its timing: end time, elapsed time since, duration;
- **F-typed features:** his voice numbers and face excursion for the segment, from the engine's readers.

**Population hazard.** η_m^pop(t) is a per-frame onset logit for each move, from survival heads on the frozen turn model's frame features z_t. The heads are trained on Seamless train by discrete-time survival likelihood, with at-risk masking. Refractory behaviour is learned from the agent's own recent moves as history inputs, not set by constants.

**The coupling: need-conditioned opportunity attention.**

  α_j(t) = softmax_j( q(n_t)ᵀ k(o_j) / √d ),  j ∈ O_t,

  ρ_m(t) = c_m · tanh( Σ_j α_j(t) · w_mᵀ v(o_j, n_t) ),

  η_m(t) = η_m^pop(t) + ρ_m(t),  P(move m at t | at risk) = e^{η_m} / (1 + Σ_{m′} e^{η_{m′}}).

Where:
- **n_t is the engine's partner-free state** (route P): B_T and the shadow B_F^Σ, the agent's needs. It forms the **query**, so the agent's state chooses *which* of his recent contributions it is responding to.
- **Keys and values come from his contributions**, so uptake is content-dependent. A "this is what I care about" state attends to the remark that touched it, not to the loudest or latest.
- **The read is per move.** The value is read out per move by w_m, giving a per-move uptake shift bounded by the innate ceiling c_m. It is signed, so the state can suppress as well as promote.
- **Moves compete.** They compete for each frame through the multinomial-logit hazard, a learned competing-risks arbitration with no hand ordering.

**Form.**
- **The chosen move is the form.** Its face trajectory is rendered in the agent's own face coordinates, under the per-expression ceilings and the ledger. A vocal move is rendered as:
  - a laugh by the laugh synthesiser, with parameters from the move's voice-number centroid;
  - a non-propositional vocalisation by Kokoro, from a data-derived set: the most frequent ≤ 2-word transcriptions within the move's cluster, fixed after training;
  - a turn start by handing the floor to Claude's next draft.
- **Prosody** comes from the build's per-channel targets.

## 2. Route typing and bounds (the frame's rules, as they apply here)

| Part | Route | Bound |
|---|---|---|
| query q(n_t), all of n_t | P (partner-free) | none needed for copy. Of n_t, only B_T and the shadow, which is valid only until the shadow's timing diverges (K3), so per-step |
| keys and values from T content (his words, timing) | T | as words |
| keys and values from F features (his voice numbers, face) | H | the per-frame change in η_m from including them is clipped so that the point-process KL ∫λ(h·e^h − e^h + 1)dt per unit time stays ≤ ε_m, a sealed per-move budget. Per move, so context-set and sign-flippable. Ledgered at the face and voice outputs |
| η^pop from the turn model, which hears his raw audio | R | **measured, then ceilinged.** The toward-copy slope of the agent's timing channels (latency, overlap, rate) against his, through η^pop, is measured offline with rate-swept synthetic partners. It gets a per-channel ceiling c_R and is counted in the K1 sum. If the slope exceeds c_R, η^pop's input from his channel is restricted, or its effect attenuated, by the ledger |
| the engine's own acts (moves) as inputs to anything that learns | H-influenced | excluded. **Shadow acts** (the shadow engine's moves under the same model) are used for B_T and the relationship code, single-step (K3, K4) |

**Claude.**
- Untouched in its prompt.
- Moves change *when* Claude's drafts are voiced, so H reaches Claude's transcript through timing. That effect is bounded by the composed per-unit KLs above.
- The K8 loops are counted: his timing → the agent's turn → Claude's prefix → his replies → T → B_T.

## 3. Training (splits_v3 train only; nothing from test people)

1. **The turn model:** frozen `en_kyoto` VAP, or a VAP retrained on splits_v3 train. Never MaAI `en`, which saw Seamless.
2. **The codebook:** VQ on train listener events (§1).
3. **The population survival heads:** discrete-time survival likelihood on train, with the turn model frozen.
4. **The coupling (q, k, v, w_m, c_m within innate maxima):**
   - The engine is run causally on each train listener's inputs: her partner's words, timing and face, and her own **shadow** acts up to u−1.
   - n_t is its partner-free state.
   - The coupling is fitted by the same survival likelihood, with η^pop fixed.
   - **Centring:** ρ is constrained to zero mean per person, so it explains within-person variation only. Each person's mean goes to a per-person intercept, which is a population prior, absent at runtime. The operator's intercept is learned by living from shadow acts.
5. **Required ablations,** fitted the same way:
   - (i) the scalar-per-move version, ρ_m = c_m tanh(s_m(n_t)) with no attention;
   - (ii) a FiLM per-person code (Hafsati);
   - (iii) a per-session code;
   - (iv) an RTNet-style response-conditioned hazard;
   - (v) the population model with a 60-s own-channel context.

**The body's drives** get no training signal from Seamless. Their query weights start innate, and may adapt only from shadow acts and time.

## 4. The decisive measurement first: M6, does the engine's own partner-free state predict how a person's uptake varies within a session?

Following the critique's §5 additions, everything below is measured before A′ is built:
- **(a) The baseline:** the population survival model with long own-channel context (60 s) and per-person intercepts.
- **(b) Partner-driven against partner-free:** the within-person residual of move onsets, split by including his features (prosody, face, timing) in both arms. Only what remains with his features in is A′'s target.
- **(c) Q3, the decisive test:** does adding the engine's partner-free state n_t, run causally on her inputs, improve held-out-people survival log-likelihood of her move onsets on that residual?
  - It is tested as **scalar-per-move first**, then as **attention over his contributions**: does content-dependent attention add beyond scalar uptake?
- **(d) A turn model that never saw Seamless test people.**
- **(e) Power:**
  - the decision is made on a sealed person-disjoint cross-fit on train (the operator's standing choice, D154);
  - test is read once, as a replication;
  - laugh-like moves are rare, so their row is a report only.
- **(f) Distributional form metrics:** the per-person move-frequency distribution and timing distributions, by Jensen–Shannon divergence against held-out people.
- **(g) A sealed protocol,** with the same conventions as M5's seal.
- **(h) Data:**
  - Seamless listener voice numbers (F0, energy) need the audio reduction D95 allows, file by file on the Mac;
  - the turn model needs each file's stereo audio read once on the Mac, keeping only its features (as Q45's substitute does);
  - both are named for the build session and the operator.

**What M6 decides:**

| Outcome | Design action |
|---|---|
| (c) null at scalar level | A time-varying engine state does not predict within-person uptake at this grain. The coupling is a per-person code plus the population model, which is not new and is reported as such |
| (c) passes at scalar level but attention adds nothing | A per-move scalar uptake from the state, which is a component, not a new mechanism |
| (c) passes and attention adds | A′ has a measured bottleneck (reading B, condition 1). A′ is built against the ablations; the hand-off follows |

## 5. What is claimed, and what is not

- **The claim, pending M6:** the agent's own needs select, by attention, which of the partner's contributions it responds to. That selection sets the per-move uptake inside a competing-risk hazard, with:
  - per-move signed ceilings;
  - a bounded route for his influence;
  - form in the agent's own body.
- **Prior work it builds on:**
  - RTNet's response-conditioned hazards;
  - Masuda's person-specific point processes;
  - Ortega's bilinear codes;
  - SEMAINE/SAL's hand-mapped state → backchannels;
  - retrieval attention;
  - DIM and L2L's listener codebooks.

  None has a learned, label-free, time-varying agent state choosing among the partner's contributions to set uptake and form.
- **Under reading A:** a recombination. Under reading B: new only if M6's row (c) shows attention adds beyond the scalar ablation and every baseline, on held-out people.
- **Not claimed:**
  - anything about tone, which stays on the build's targets;
  - anything about the words, which are Claude's.
