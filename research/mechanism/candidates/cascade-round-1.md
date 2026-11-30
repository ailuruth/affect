# Cascade coupling, round 1: three candidates for coupling the engine's learned state into the cascaded structure (2026-12-01)

For problem-cascaded-coupling.md, after reading round 6 (index.md). The lessons of the MiniCPM-o rounds are applied from the start:
- a new use of an existing operator is not a new operator;
- measure the bottleneck before claiming one;
- route typing (partner-free P; his influence H, bounded; raw R);
- the agent's own acts are H-influenced;
- costs are stated.

Every candidate is judged by reading B: a measured bottleneck here, a mechanism aimed at it, and a measured held-out gain against the methods used for this problem.

## 0. The setting

**The cascade on the M1 Pro:**
- **Kyutai STT:** his words, at a 12.5 Hz frame grid.
- **Claude:** content, through the build core's route: drafts, forks, selection, ≤ 3 verbatim snippets; never the state (Principle 4, K9).
- **Kokoro af_bella:** the voice. It is StyleTTS2-based. Its conditioning is a style vector (ref_s, 256-d: acoustic and prosodic halves) plus a speed factor, both continuous and label-free.
- **The engine:**
  - the state: B_F felt, B_T learning, B_F^Σ the shadow (his face at neutral);
  - the face, at 30 Hz, under per-expression ceilings and the ledger;
  - the laugh synthesiser.
- **A small learned turn model:** VAP, or DualTurn, Endpoint Anticipation, or MaAI's Mimi-based VAP and backchannel models at 12.5 Hz. Its inputs are his audio and the agent's own TTS audio (two channels). Its outputs are per-frame projections of both people's voice activity, plus heads.

**What the reading established** (index.md, round 6):
- No published system lets a learned, time-varying agent state set the timing or form of backchannels, laughs, turns, interruptions or overlap, or the face or tone.
- Existing conditioning is observed signals, per-person or per-segment codes, labels, or instruction text.
- Instruction text alone can move a turn model across the human range (LPS-TC), so the turn model *is* steerable. The operator forbids text, so the steering must come from the state.

**The training problem every candidate must face (stated first).**
- A coupling trained by imitating recorded listeners learns how the state maps to behaviour only where recorded inputs drive the state.
- The engine run on a recorded listener's inputs gives her state only as far as inputs explain it. Her own idiosyncrasy and her body's drives are unobserved.
- **Three ways to handle it, used below:**
  - per-person and per-session latent terms, inferred from her own behaviour in training only and never at runtime from him;
  - innate settings for drives;
  - learning by living, from the agent's own acts and time only (K4).

## 1. Candidate A: an uptake–form field (opportunity attention)

**Idea.** Separate *where the conversation offers a move* from *whether and how this agent takes it*.
- The turn model, trained on everyone, gives the **opportunities**: per-frame hazards for each move class k:
  - take the turn;
  - backchannel;
  - laugh;
  - interrupt or overlap;
  - a facial reaction (smile, brow, lids).
- The engine's state decides the **uptake** of each opportunity and its **form**.

**The object.**

1. **Population opportunity hazards.** For each move class k, λ_k^pop(t) is read from the turn model's heads, which are trained on Seamless with no labels. The move classes are defined by timing and word count (M5 §14's backchannel-like definition, turn shifts, overlaps). Laugh onsets come from the D127 face instrument, and facial reactions from the face channels.
2. **State-dependent uptake.** Per channel k:

     log λ_k(t) = log λ_k^pop(t) + s_k(t),  s_k(t) = c_k · tanh( a_k(x_t^P, ctx_t)ᵀ W_k b_k(rel) ) + h_k(t).

   - **c_k** is the innate per-expression ceiling.
   - The **partner-free part** is a bilinear form between the state (route P: B_T, B_F^Σ), the conversational context, and a relationship code learned per person by words and time.
   - **h_k(t)** is route H, his influence: a function of B_F − B_F^Σ, clipped by a per-unit accountant (§5 of the old frame). The accountant applies to every channel, so on the hazard scale the shift by his influence is bounded per channel, per unit time.
   - **Properties:**
     - sign-flippable per channel;
     - no shared scalar across channels;
     - bounded by c_k;
     - the copy slope is ledgered at the output (K1).
3. **State-queried form.** When a move of class k fires, its **form** is chosen by attention over a bank of label-free form embeddings, learned on Seamless contrastively from (context → the listener's actual response), as in Qian & Skantze's context-to-backchannel embedding:

     form = Σ_i softmax_i( q(x_t^P, ctx_t)ᵀ K_i / √d ) V_i.

   - **The keys K_i** are the response embeddings.
   - **The values V_i** are renderable forms:
     - Kokoro text, for verbal backchannels and short replies;
     - laugh-synthesiser parameters;
     - face-channel trajectories under the ceilings.
   - **The query** reads only partner-free state and context. His influence enters form only through route H's bounded shift of the query's temperature: sharper or flatter selection, never a direction toward his own form.
4. **Tone.** Kokoro's style vector is moved inside its own style space: ref_s = ref_s^af_bella + Σ_j g_j(x^P, ctx) u_j.
   - The **u_j** are directions in style space fitted (label-free) to the agent's own measured output pitch, energy and rate.
   - The **g_j** carry signed ceilings.
   - **Route H** may shift g_j within the accountant's bound.
   - The **voice ledger** applies to the measured output prosody against his. Kokoro synthesises a phrase at a time, so a partner-free comparison synthesis is affordable, unlike MiniCPM-o.

**What is claimed under reading B.**
- **The bottleneck (to be measured, §5):** the population turn model plus any fixed policy, the state of the art for cascades, gives every listener the same uptake. Measured per-person timing and uptake distributions on Seamless show that listeners differ, and that the difference is partly state-dependent within a person over a session.
- **The mechanism:** a coupling in which a learned time-varying state sets per-channel uptake and form, with Q18's structure built in.
- **The gain:** on held-out Seamless listeners, against the population model, per-person static codes (the state of the art: Ortega's listener IDs, Hafsati's FiLM style vector) and instruction-style conditioning, measure:
  - likelihood of their uptake and form;
  - per-person rate and timing distributions;
  - the internal-state tests: lesioning or steering x changes behaviour as predicted.

**Relation to prior work.**
- Log-linear modulation of a hazard is standard (Cox models, thinning).
- Attention over a learned response bank is retrieval attention.
- The structure (opportunity × state-dependent uptake × state-queried form, with per-channel signed ceilings) is the claim, and the driver: a learned, time-varying, two-sector state with typed routes.
- Under reading A it is a recombination.

## 2. Candidate B: a role-symmetric dyadic turn model with state slots

**Idea.** The turn model predicts both people's futures with shared weights across channels (VAP is swap-equivariant). Give each channel a **state slot**, so the model learns how a person's state shapes their own timing *and* how the other's state shapes it.

**The two slots:**
- **The agent's slot** holds the engine's partner-free state (route P).
- **The partner's slot** holds the knowing side's reading of him (Q20). It is used for prediction and for the agent's own anticipation. It never writes the agent's state.

**The object.**
- p(future_A, future_B | audio_A, audio_B, x_A, x_B), with role-swap equivariance: swapping A and B, including their state slots, swaps the outputs.
- **Training on Seamless:** each recorded person gets a latent state trajectory, inferred by an amortised posterior from **their own** behaviour (training only). There is a prior (the engine's dynamics form) and a KL.
- **At runtime:**
  - x_A comes from the engine (prior only, never from reading him);
  - x_B comes from the knowing side.

**The copy route.** x_B's effect on A's future is a learned cross-person coupling: how a listener's timing responds to the speaker's state. It is route H, bounded by the accountant per channel, and ledgered at the output.

**The claim.** "Reading the other through its own body" becomes structural: the same encoder and slot type serve both people, so the agent reads him in the coordinates it acts in. That is knowing only.

**Relation to prior work.** Swap-equivariant VAP; per-speaker conditioning (the conditioning list in the VAP note, items 3–6); sequential latent models (VRNN, Dreamer's RSSM). It is a recombination under A. Under B, its claim would be a gain over A in held-out cross-person prediction.

**Risk.** Round 1's D was a copy route because one latent served both roles. Here the two slots are separate and only x_B → A is bounded. Whether this suffices must be shown, not asserted.

## 3. Candidate C: felt-time recency in a turn model trained from scratch (state-driven attention decay)

**Idea.** The turn model's attention to the recent past sets how a silence "feels" (VAP uses ALiBi-style recency biases). If the agent's turn model is trained with **state-dependent recency slopes**, the state changes how evidence decays: patience against urgency. This changes timing without any bias on outputs.

**The object.** For head h, the attention logit gains −m_h(x_t^P) · τ(t, s), where:
- τ(t, s) is the elapsed time;
- m_h(x) = m_h⁰ · exp(ρ_h(x)) is a state-dependent slope, bounded within [m_min, m_max].

The turn model is trained with it, so nothing is out of distribution.

**Relation to prior work.**
- The Forgetting Transformer's data-dependent decay (2503.02130).
- Selective RoPE.
- ALiBi.
- Round 1's FPE (withdrawn).

Only the driver is new. **It is a component** for the timing channel, decided by measurement. **It is not the claim.**

## 4. The common parts

- **Claude:** unchanged from the build core.
  - Draft selection by the state.
  - ≤ 3 verbatim snippets retrieved by partner-free state.
  - Forks.
  - The K9 bound.
  - No state in the prompt.
- **Laughs:** one vocal channel with a joint laugh/speech onset policy. In candidate A it is one of the uptake channels.
- **The face:** the engine's, with facial-reaction moves as uptake channels in A. Its per-expression ceilings and ledger are as built.
- **His raw input:**
  - **To the turn model:** his raw audio, carrying prosody (F-typed). The turn model's opportunity hazards depend on his prosody by design, since they are a population prediction. Under K1, their effect on the agent's acts is a route whose toward-copy slope must be ledgered (rate, pauses).
  - **To Kyutai STT:** his words, T-typed.
  - **To the engine's face reader:** his face, through B_F, bounded by route H.

## 5. The bottleneck to measure first (M6-c, to be specified after critique)

**Question 1: how much of a listener's uptake and form is person-specific, and how much varies within a person over a session?** On Seamless, VAD and words:
- per-listener, per-interaction rates and timing for each move class, using M5 stage A's ranges;
- the within-person, across-interaction variance;
- the share the population turn model's opportunities explain.

**Question 2: does a time-varying latent beat static per-person codes on held-out interactions?** Compare:
- the population model;
- + a per-person static code;
- + a per-session code;
- + a time-varying latent inferred from the listener's own earlier behaviour in the interaction.

**This decides whether candidate A or B has a bottleneck to aim at.** If static codes capture most of it, a time-varying state adds nothing measurable, and the coupling is a per-person code. That is not new, and it would be reported as such.

## 6. Author's view (to be critiqued)

- **A is the strongest candidate.**
  - It satisfies Q18 structurally per channel.
  - It keeps Claude untouched.
  - It is cheap on the M1: hazard arithmetic, one small attention over a bank of a few thousand forms, and Kokoro style arithmetic.
  - It aims at a gap the reading found empty.
- **B adds cross-person prediction,** but risks the copy route and doubles the latent machinery.
- **C is a timing component.**

None is claimed new until measurement §5 shows a time-varying state matters beyond static codes.
