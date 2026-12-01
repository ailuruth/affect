# IS-v2 round A, candidate A4: the Living Learner — a state that is itself a meta-learned learner in the agent's own body coordinates

Designer A4, written 2026-12-01 under problem-internal-state-v2.md (second and third decisions), problem-internal-state.md (first decision, Principle 6 as rewritten), candidates/internal-state-obligations.md §v2 and brief.md. IS-9 (to-test/internal-state.md) is used only for its carried constraints and as the counterexample. No other file in this round was read.

**Direction:** test-time training and fast weights, with learning by living as the core.

---

## 0. The idea in one paragraph

The internal state is **not a vector with a learner attached. It is a learner.** At every tick it consists mainly of the weights of a stack of fast-weight memories (deep MLP memories in the Titans/Atlas family, plus gated-delta layers), at four timescales:
- a moment (seconds);
- a conversation (minutes to an hour);
- a relationship (per person, days to weeks);
- a self (weeks to months).

Each memory is always solving one regression: **predict the agent's own embodied future from the present situation.** That future includes its own face, voice, timing and body variables, and the partner's next move expressed in the agent's own body coordinates. The rest of the state is:
- the optimiser state of that learning: its momentum, its learning-rate, retention and window gates, and its prediction error;
- a set of **satiety fields**, which carry the needs.

How the main elements fit:
- **The surprise lives in body coordinates.** The prediction error e_t is a vector in the agent's own body space. So "what I just learned" is a bodily direction. The optimiser's momentum is a matrix whose singular vectors pair *a bodily direction* with *a kind of situation*. That is a mood with content (§2.1).
- **Needs are structure inside the learner.** They are two-population fast-weight fields over situations and people (§4). They set the **precision of the inner loss** (what the learner learns hardest), bias its **queries** (what it recalls) and **tag what nightly replay keeps**. Every one of these paths is multiplied by the deficit, so at satiation the pull is exactly zero.
- **The partner is read through the agent's own body.** His face and voice are inverted onto the agent's own controls through its own render-and-read loop. They are then run **through the same fast memories that model the agent itself**, read-only (a simulation pass).
- **The learning rule is learned.** The gates and the initial fast weights are meta-trained on GPUs over Seamless "lives" (a person's interactions and sessions in sequence). The outer objective is the continual-learning protocol itself: prequential prediction (forward transfer) plus loss on earlier interactions after later ones (backward transfer).
- **Beyond the meta-training horizon** (hours, about 12 sessions at most), consolidation uses a fixed, analysable rule: nightly state-tagged replay, a Benna–Fusi chain on the self level, and GEM projection against past weeks. The stability account over weeks to months rests on that rule, not on extrapolating the learned one.

**Sizes.**
- About 45 M slow parameters, trained on the whole Seamless corpus.
- A live state of about 5.5 M fast-weight and optimiser floats, plus 0.7 M activation floats, plus a per-person relationship level.
- About 1 GB on the M1 Pro, estimated at 3–8 ms per 100-ms tick (to be measured).
- About 30–55 A100-hours (about $55–100) per full training run; a sweep and seeds come to about $700–1,000 including one-off feature extraction.

---

## 1. The state

### 1.1 Clock and streams

**The clock.**
- The state ticks at **10 Hz** (Δ = 100 ms).
- The face readout runs at 30 Hz from the 10-Hz state, with innate interpolation and limits (§6).

**Inputs per tick:**

| Stream | Content | Source live / in Seamless |
|---|---|---|
| own efference | commanded face controls c_t ∈ [box] ⊂ ℝ⁵² (ARKit-like), prosody targets p_t ∈ ℝ⁶ (F0 level, F0 range, energy level, energy range, rate, pause scale), own speaking flag, own word-segment embedding | live: the engine's own commands; Seamless: the recorded person's face in avatar coordinates (§1.2), her prosody, her VAD, her transcript |
| own re-afference | the agent's rendered face read back by the same reader, r_t ∈ ℝ⁵²; own voice as heard | live: MediaPipe on the rendered avatar; Seamless: the emulator of the avatar's render-and-read loop applied to her own-coordinate face (§1.2) |
| body variables | b_t ∈ ℝ⁸: speaking load, phrase/breath timer, an innate arousal variable driven by startle and by own activity, recent movement energy, time since last intake per need | innate dynamics, computed identically in both |
| partner, through own body | ĉᵖ_t ∈ ℝ⁵² (his face inverted onto own controls), p̂ᵖ_t ∈ ℝ⁸ (his prosody in own voice coordinates, relative to his long-run median), head pose and gaze in own coordinates, presence πᵖ_t | §3.1 |
| his words | sentence embedding of his speech segments (frozen MiniLM, 384 → 64 by PCA as e64, D126) | STT live; transcripts in Seamless |
| turn context | frozen MaAI `en_kyoto` VAP frame features z_t ∈ ℝ²⁵⁶ and p_now, p_future | both |
| Claude | embeddings of the current drafts (only for scoring them, §6.5) | live only |

### 1.2 The body coordinate system (innate form, learned map)

Everything the learner predicts is expressed in **the agent's own body coordinates**: its 52 face controls, its 6 voice controls, its timing events and its body variables.

**The face map.** The avatar is ARKit-driven, and the live face reader (MediaPipe FaceLandmarker blendshapes, build spec §1.2.1) outputs ARKit-like coordinates, so reader space and control space have the same names. They are not the same map.
- The engine learns:
  - its own **forward model** Ren∘R: c ↦ r (controls → rendered → read);
  - an amortised **inverse** I: r ↦ ĉ onto the controls it can actually show. The inverse is restricted to the row space of J = ∂(R∘Ren)/∂c; outside that row space it is undefined.
- Both are learned by **motor babbling**: about 200 k random and innate-synergy control vectors rendered in the live renderer (headless) and read by MediaPipe. This is the S4 step in brief.md ("its own inverse model, learned by reproducing faces with its own face").
- Today the read-back shows a mouth smile only (AU6 ≈ 0, frown ≈ 0.05), so the row space is nearly one-dimensional. That is a **body limit**, stated in §10.

**Voice.** The same holds: Kokoro (af_bella) is rendered with the six controls, its output is read by the prosody extractor (pyworld F0, energy, rate), and a forward and an inverse model are fitted.

**Seamless people in the agent's coordinates.** For training, every Seamless person's face is mapped into the avatar's control coordinates:
- MediaPipe is run on a calibration subset of Seamless video (about 50 h, §7.1).
- A regressor is fitted from the released 137-d Imitator code and FAUValue to MediaPipe blendshapes, and applied corpus-wide.
- I maps the result to controls.

So in training, both "self" (the person the model plays) and "partner" exist only as what the avatar's body could show. The training data and the live data share one coordinate system, and the body limit is present in training too.

### 1.3 The state Σ_t

Σ_t = (h_t, W¹_t, W²_t, W³_{j,t}, W⁴, S¹_t, S²_t, g_t, {A_i, F_i}, X_t)

| Part | What | Size (floats) | Timescale | Changes |
|---|---|---|---|---|
| **h_t** (level 0) | activations: 4 gated-delta layers (Gated DeltaNet; yang-kautz-hatamizadeh-2025), d_model 512, 8 heads of 64×64 matrix state each, plus 2 sliding-window attention layers over the last 30 s (300 ticks) | 4×8×64×64 = 131 k matrix state + about 0.6 M KV cache | 0.1–30 s | every tick (these layers are themselves linear test-time learners: delta rule = one SGD step, wang-shi-fox-2025) |
| **W¹** (level 1, "moment") | 4 deep memory heads, each a gated MLP M(k) = P k + W₁(σ(W₂k) ⊙ W₃k), d_k 128, hidden 512, d_v 192 | 4 × 229 k = 0.92 M | seconds to minutes | every 2 ticks, Omega window (§1.4) |
| **S¹** | momentum of level 1 | 0.92 M | 1/(1−β¹) updates, meta-learned (about 1–60 s) | with W¹ |
| **W²** (level 2, "conversation") | same form, hidden 1024 | 4 × 0.46 M = 1.84 M | minutes to a session | once per chunk: a turn transition or 2 s, whichever comes first (large-chunk TTT, zhang-2025-lact) |
| **S²** | momentum of level 2 | 1.84 M | turns | with W² |
| **W³_j** (level 3, "relationship") | shared M³ (hidden 1024, 2 M) plus a per-person rank-16 adapter on each matrix (about 40 k per person), the person code m_j ∈ ℝ⁶⁴, and his baselines T_j (median and MAD per channel) | 2 M + 40 k per person | days to weeks | **never during the day**: at session end and at night |
| **W⁴** (level 4, "self") | shared memory, hidden 2048, with a Benna–Fusi chain of m = 10 hidden variables per parameter | 4 M visible + 40 M hidden | weeks to months | night only |
| **g_t** | gates: η^ℓ_t (rate), a^ℓ_t (retention), β^ℓ_t (momentum), γ^(t)_i (per-tick window weights), δ_t (Huber threshold), per level and head | about 200 | per tick | computed by meta-learned gate nets from (x_t, h_t, D_t, ‖e_t‖) |
| **{A_i, F_i}** | need fields, two populations per need (§4): need accumulation A_i and satiety F_i, each a fast-weight vector over a 256-d feature map of the need key; bond fields per known person | 4 × 2 × 256 + 512 per person | minutes to days | every tick, innate update form |
| **X_t** | episodic store of 2-s chunks: key, value, surprise, need tags, person, and a pointer to the verbatim words | ≤ 200 k chunks × about 1.5 KB | the life | appended online; pruned and consolidated at night |

**What changes online during a conversation:**
- h, W¹, S¹, W², S², g and the need fields: about 5.5 M floats plus 0.7 M of activations;
- X, appended.

That is the **live state**. Level 3 is read during the day and written at night. Level 4 is written at night. Both are state too, on slower clocks.

### 1.4 The one inner objective and its update

**What is predicted.** At each level ℓ and head, keys and values are learned projections of the tick's fused input x_t (512-d, from the streams of §1.1 through a small encoder) and of observed futures:
- **key** k_{t−H} = norm(W_K x_{t−H}), with horizons H ∈ {1, 5, 20} ticks (0.1, 0.5 and 2 s), one head per horizon, plus one "self-other" head (§3.2);
- **value** v_t = W_V y_{(t−H, t]}, where y is the **observed embodied future**: own face controls and re-afference, own prosody, own timing events (onset, backchannel, laugh, gaze shift), body variables b, need intakes ι, his next posture and prosody in own coordinates (ĉᵖ, p̂ᵖ), and the e64 of his next segment.

Values become available H ticks late. The update is **predict-then-update** (prequential), as the CLEAR streaming protocol prescribes (lin-2021-clear-benchmark.md).

**The inner loss** (one form at all levels; the Omega rule, behrouz-2025-atlas.md, with a precision matrix):

  ℓ^ℓ_t(W) = Σ_{i=t−c_ℓ+1}^{t} γ_i^(t) · Hub_{δ_t}( Π_t^{1/2} (M_W(k_{i−H}) − v_i) )

The pieces:
- **Hub** is the Huber "coping" bias (behrouz-2025-miras.md, Yaad). Its threshold δ_t is gated, so an extreme moment teaches strongly but boundedly.
- **c₁ = 20 ticks; c₂ = one chunk.**
- **Π_t = diag(π_{0,c} + Σ_i D_i(k_t) G_{i,c})** over value channels c, with G ≥ 0 learned. This is the need-weighted precision (§4.3). It can only **raise** salience above the base precision π₀, never invert it.

**The update** (Titans momentum, Muon or row normalisation, and Miras retention toward a **non-zero anchor**):

  S^ℓ_t = β^ℓ_t S^ℓ_{t−1} + ∇_W ℓ^ℓ_t(W^ℓ_{t−1})
  W^ℓ_t = W̄^ℓ + a^ℓ_t (W^ℓ_{t−1} − W̄^ℓ) − η^ℓ_t N^ℓ(S^ℓ_t)

- The **anchor W̄^ℓ** is the next slower level, evaluated now:
  - W̄¹ = W²_t;
  - W̄² = W³_j (for the present person j) composed with W⁴.
- **N^ℓ** is per-row L2 normalisation at level 1 (zhang-2025-lact; cheap) and Newton–Schulz-5 (Muon) at level 2 (behrouz-2025-atlas).
- The gates satisfy a ∈ [0, a_max], β ∈ [0, β_max], η ∈ [0, η_max], with a_max, β_max < 1.

**The read** at each level is y^ℓ_t = M_{W^ℓ_t}(q_t), with query

  q_t = norm(W_Q x_t + Σ_i D_i(k_t) U_i x_t)

which is need-conditioned attention over the agent's own memory (§4.3). The four levels' reads, h_t and the need state feed the readouts (§6).

**The outer (meta) objective** is in §5.3. Everything in the update except W and S (the projections, the gate nets, G, U, the initial fast weights W⁰) is a slow parameter θ learned by meta-training. That is the sense in which **the inner learning rule itself is learned** (Miras Remark 2; Titans; sun-2024-ttt-layers).

### 1.5 Innate and learned

| Innate (forms, limits and reflexes only) | Learned, and from what |
|---|---|
| The 52 + 6 control box: ranges, rate and jerk limits (physical) | Encoders, keys, values and queries, the level-0 stack: **all of Seamless** (4,065 h, both sides), meta-training (§7) |
| The form of the inner loss (precision-weighted regression of the embodied future) and of the update (momentum, retention to anchor, normalised step) | Gate nets (η, a, β, γ, δ), initial fast weights W⁰, need precisions G and query biases U: meta-training on Seamless lives |
| The need set (rest, safety, novelty, bond) and each need's two-population field form with its leak and intake constants (§4.1) | Need keys φ_i (which situations and people a need generalises over): meta-training; the fields' contents: living |
| The innate affiliative synergies (the agent's own relief display: lip-corner and cheek pattern, softened voice, gaze-at) used to read his affiliation through its own body | The body forward and inverse models (Ren∘R and its inverse): the agent's own babbling |
| Reflexes: startle (transient → blink, orient, speech freeze), orienting to a new face, the relief display (gain ∝ −ΔD_bond), breath pauses, lip articulation from TTS phoneme timing | Readouts to face, prosody and timing hazards: Seamless likelihood, then per-person drift via levels 1–3 |
| The consolidation form: state-tagged replay, distillation, Benna–Fusi chain, GEM projection | Consolidation gates (replay priority weights, distillation rates, overnight momentum carry): meta-training over multi-session lives |
| The presence test, the own-voice echo mask, his per-person baseline form T_j (median and MAD) | His baseline values, per-person adapters, person codes, episodic store: living |

### 1.6 One formal core (Principle 10)

The core statement:
- **The state minimises, at every timescale, the need-weighted prediction error of its own embodied future, while staying near its slower self.**
- **The slow parameters minimise the same quantity accumulated over lives, before and after later experience.**

The components the brief requires all follow from this one objective, or are explicit constraints on it:

| Component | How it follows |
|---|---|
| homeostasis | needs enter only as the precision of this loss, its query and its replay tags (constraints of fixed innate form) |
| curiosity | the novelty need's intake is this loss's own decrease (learning progress, §4.2) |
| valence | −d(Σ D_i²/2)/dt and the learning progress −dℓ/dt, both derived quantities of the core (§2.1) |
| arousal | plasticity ‖ΔW‖ together with the innate arousal body variable |
| mimicry | the readouts are fitted to human dyadic likelihood in shared coordinates; mirroring is not prevented |
| reading others | the same memories, run on his body in own coordinates (§3.2) |
| regulation | Claude's draft selection and recalled snippets act back on the state through what is said and its consequences (§6.5) |
| replay | minimising the same loss on stored keys and values at slower levels (§5.2) |

---

## 2. How emotion emerges: regions and trajectories of the learner and its updates

### 2.1 The learning signature

For an MLP memory, the inner gradient is a sum of outer products: ∇_{W₁} = Σ_i γ_i ẽ_i u_iᵀ with ẽ_i = Π^{1/2}Hub′(e_i), e_i = M(k_i) − v_i, u_i = σ(W₂k_i) ⊙ W₃k_i; W₂ and W₃ are analogous with back-propagated errors. Three things follow.

1. **The surprise vector e_t lives in the value space, which is the agent's own body space.** Its components are "my face, my voice, my timing, my body variables, my need intakes, and his next move as my body would make it, came out other than I expected". It is a bodily direction. This is the formal sense of "the direction of its own learning".

2. **Mood is the optimiser's momentum.** Unrolling the update with a = 1 (no retention, for clarity) and a normaliser N close to identity:

     W_t = W_{t−1} − η g_t − η β S_{t−1},  S_{t−1} = Σ_{s<t} β^{t−1−s} g_s.

   - The last term is Eldar's mood bias exactly: every new update is shifted by a running average of past surprise, with gain f = ηβ (eldar-2016-mood-as-momentum.md, Box 2: v ← v + η(f·m + r − v)).
   - The persistence 1/(1 − β) is **emotional inertia**, the lag-1 autoregressive slope in Kuppens' sense (kuppens-2010-emotional-inertia.md).
   - Here β is **meta-learned and input-dependent**. This is the part Emanuel & Eldar 2023 name as where a mechanism could be new: learning how long and how widely to broadcast one's own credit signals (emanuel-eldar-2023-emotions-as-computations.md).
   - Unlike Eldar's scalar m, **S is a matrix.** Its SVD S = Σ_r σ_r a_r b_rᵀ pairs a bodily direction a_r (value space) with a kind of situation b_r (key space). A mood therefore has **aboutness**: "lately, in situations like b₁ (with him, on this topic), my body has fared worse than I predicted along a₁".
   - The momentum keeps writing that pattern into W after the surprise has stopped. So it biases prediction, and therefore perception and behaviour, in exactly the situations it is about. That is mood-congruent encoding and retrieval as a consequence of the update (faul-labar-2023-mood-congruent-memory.md).

3. **Plasticity is arousal-like.**
   - ‖ΔW^ℓ_t‖ = η^ℓ_t‖N(S^ℓ_t)‖ and the gate values η, a, β say how much and how widely the learner is being rewritten now.
   - **Low retention a** (a context reset) **together with high η** is the formal signature of an abrupt reappraisal.

**Derived valence readouts** (computed for analysis; they are not variables in the core):
- v_drive = −d/dt Σ_i D_i(k_t)²/2. This is drive reduction (keramati-gutkin-2014; laurencon-2021; Atzil & Gendron: valence = deviation from or regaining of allostasis).
- v_learn = −d ℓ¹_t/dt, learning progress, in the spirit of "valence = −dF/dt" (Tschantz 2022).

**The learning signature** at tick t:

  λ_t = [ P e_t ; top-8 singular triplets (σ_r, P_V a_r, P_K b_r) of S¹ and S² ; η, a, β per level ; ‖ΔW^ℓ‖ per level ; D_i(k_t), dD_i/dt ; ℓ^ℓ_t, dℓ^ℓ_t/dt ]

- P, P_V and P_K are fixed PCA bases fitted once on held-out Seamless.
- λ_t is about 400 dimensions.

**The affect space** is z_t = [h_t (PCA 512); φ(W_t); λ_t], where φ(W_t) = [M_{W^ℓ_t}(K_probe) − M_{W^ℓ_0}(K_probe)] is the **functional fingerprint** of what this life has taught each level. K_probe is 64 fixed probe keys drawn from held-out Seamless situations, after EvolvingAvatar's D = r_W(Q) − r_{W₀}(Q) (chen-2026-evolvingavatar). z_t is about 3,000-dimensional.

**Emotion candidates are regions and trajectories in z.** These are **not** named variables:
- a fast excursion of e and ‖ΔW¹‖ (an emotional moment);
- a persistent rank-few momentum pattern with content (a mood);
- a drift of φ(W³_j) (a change in how this relationship is predicted, i.e. what living with him has taught).

### 2.2 Why these are the right candidates (theory basis)

- **Emotion as a learning computation.** Emanuel & Eldar 2023: emotions track ηδ, the *change in value* (a learning step), and moods are its temporal integrals. In this design the learning step is literally the state's update, and its integral is literally the momentum.
- **Emotion as allostatic regulation.** Atzil & Gendron 2017; Seth & Friston 2016: affective content rests on interoceptive prediction. The value space contains the body and need channels, and Π puts the needs' weight on them.
- **Global yet specific.** Eldar 2016: a global mood is optimal when outcomes share a common cause. In this design, everything pays out through one body (one value space), which predicts a *shared* momentum component. Per-person and per-topic structure in the key space predicts *specific* components. Both are measurable as the spectrum of S.
- **States as changes of mapping.** Calhoun 2019: internal states change the input-output mapping, not only levels. A change of W is exactly a change of mapping.

### 2.3 How the regions are found (no labels)

All steps are run on held-out Seamless lives (§9.3) and later on lived data. Each is pre-registered before it is looked at.

1. **Effective dimensionality** of z (participation ratio) per level, with the spectrum of S over time. **Claim to test:** more than 50 effective dimensions, and a shared plus a specific component.
2. **Dynamical structure** (sussillo-barak-2013, maheswaranathan-2019-line-attractor-sentiment, smith-linderman-sussillo-2021-jslds):
   - Treat (h, W¹, S¹) as the state of an autonomous map under fixed input regimes: partner absent; partner present and neutral; partner affiliative; partner speaking at length.
   - Find slow points by minimising ‖Σ_{t+1} − Σ_t‖² over the joint state (the fast-weight dimensions included, through their low-rank parametrisation in the momentum's top singular subspace).
   - Linearise there and read time constants. **Prediction:** line or plane attractors in momentum space with time constants of tens of seconds to minutes (the human after-state is 30–60 s, fredrickson-levenson-1998).
3. **Discrete regimes:** an input-driven GLM-HMM on (λ_t, readout outputs) with transitions conditioned on the partner's own-coordinate signals (Calhoun). Each state is its own mapping from partner signals to the agent's outputs, chosen by cross-validated likelihood.
4. **An energy view:** a latent EBM prior on z (pang-2020) and its basins, with information-bottleneck categories (pang-wu-2021) for comparison.

### 2.4 How they are shown to be affective (criteria, all label-free inside the system)

A region counts as affective only if it passes A1–A5, each against a stated null. A6 and A7 are reported but not required.

| Criterion | Test | Null |
|---|---|---|
| **A1 need-relevance** | occupancy and entry are predicted by v_drive (and by which need) beyond time-in-session and talk state | need tags shuffled within person in 60-s blocks |
| **A2 human time course** | dwell and decay times in the seconds-to-minutes range; a positive input after a negative excursion **speeds** its decay (fredrickson-levenson-1998, the undoing effect); duration lengthened by re-entry and importance (brans-verduyn-2014; K11) | the same with β := 0 |
| **A3 broadcast** | the region shifts several output channels together (face, prosody, timing, draft selection), not one | per-channel permutation |
| **A4 congruent memory** | inside the region, retrieval and replay favour episodes whose stored momentum aligns with the current one (cosine of the a_r vectors), beyond recency and key similarity | aligned momenta permuted |
| **A5 causal** | **steering**: adding ε·a₁b₁ᵀ along a region's mood direction to S¹ changes face, prosody, timing and selection in the region's direction; **lesion**: β := 0 removes A2 and A4 | a random rank-1 direction of the same norm |
| A6 shared with the other | his simulated trajectory (§3.2) enters the same region family when his own-coordinate posture matches the agent's own when it is in that region | posture-matched shuffle |
| A7 external, evaluation only | alignment with Seamless's 1P-IS and 3P-IS self-report and observer annotations (751 and 5,132 items) and with Meta's per-frame valence/arousal | — |

**A7's labels never enter training, inputs or selection.** They are used only to report whether what emerged resembles what people call emotion, as pang-wu-2021 does with Daily Dialog labels.

### 2.5 What a low-dimensional version cannot do (K14)

The comparison is the same design with **scalar momentum** (S replaced by its trace along a single learned direction, i.e. Eldar's m) and a single memory level.

**Behaviour that separates them: content-specific mood.**
- After a run of negative surprises with person j about one topic, the full design shifts prediction, retrieval and expression **only in situations near b₁** (that person, that topic). Elsewhere it stays unshifted.
- The scalar version must shift everywhere or nowhere.
- On Seamless this is testable on repeat-pair lives and on naturalistic participants who meet several partners (seamless-interaction.md: up to 10 partners):
  - the momentum effect on the prediction of partner j′ ≠ j after an episode with j should be smaller than on j;
  - in the scalar ablation they should be equal.

---

## 3. Reading the partner through the agent's own body

### 3.1 Perceptual step: what his body is, in mine

**His face.**
- MediaPipe blendshapes are normalised by his per-person baseline T_j: per-channel median and MAD over all his past sessions, consolidated nightly into level 3; the population prior is used for his first 30 minutes.
- They are then inverted onto the agent's own controls: ĉᵖ_t = I(T_j(fᵖ_t)), on the row space of J.
- Directions the agent's body cannot show are **not read**. That is Principle 3 taken literally, and it is also its present limit (a mouth-smile read, §10).

**His voice.**
- F0 in semitones relative to his long-run median, energy, rate and spectral tilt are inverted onto the agent's six voice controls plus two residual voice-quality dimensions.
- **Own-voice echo mask (carried):** voice frames while the agent speaks, plus 300 ms, are masked out of his voice channels everywhere: keys, values, presence and intake.

**Presence** πᵖ_t (carried; IS-9 §1) is true when:
- a face is detected with confidence ≥ 0.5 **and** landmark-motion variance is above the reader's noise floor in the last 2 s; **or**
- his (echo-masked) voice was active in the last 5 s.

### 3.2 Simulation step: his body run through my learner

The memories hold the agent's model of **its own** embodied future: "when my body does this, in this situation, what comes next for my body, my needs and my partner".

**The other pass.** On each tick the stack is run a second time with:
- his own-coordinate posture and prosody in the "own" slots of the key;
- the agent's own in the "partner" slots;
- the efference flag set to 0.

The output σᵖ_t = M_{W}(kᵖ_t) is the agent's own prediction of what follows **for a body doing what he is doing**. That includes the need-intake channels, so it contains the agent's best guess of his bond intake from the agent's own expressions. The other pass yields:

- **his simulated surprise** eᵖ_t = σᵖ_{t−H} − (his observed own-coordinate future): where he departs from what my body would do next;
- **his simulated learning signature** λᵖ_t, computed from eᵖ in the same way as λ_t, but **read-only**: the other pass **never writes** W¹ to W⁴ or the need fields.

Two features make this a reading through the body rather than a classifier:
- **Gain asymmetry.** The gain asymmetry is Gallese's self-other separation in a shared mechanism (gallese-2014). Its consequences reach the self pass only as keys: σᵖ and eᵖ enter x_t for the next tick.
- **Self-other by efference.** The self pass alone carries the efference copy, which co-varies with the re-afference *within* a moment and not across moments. That is the proprioceptive-visual principle of chen-2026-proprioceptive-visual-self-other. It lets the learner separate "my face" from "his face mirroring mine" without a detector.

This is Kilner, Friston and Frith's "infer the other's state with one's own forward model, no separate inverse model" (kilner-friston-frith-2007), and Yoshida and Man's inversion of one's own generative mapping. It is also how the mapping is learned by living: the self pass learns (own expression → own body consequence) from the agent's perfect direct re-afference, and his mirroring of the agent supplies indirect re-afference (keysers-gazzola-2014).

**Ablation prediction.** Replace the other pass with a direct regression from his raw features. Following rychlowska-2014 (blocking one's own mimicry erases the genuine-versus-false smile distinction), the agent should lose the distinction between his smiles that are followed by sustained versus quickly collapsing own-coordinate trajectories. Measured as: the other-pass surprise separates the two kinds (defined by his own subsequent 3 s) and the ablation does not.

### 3.3 What the agent comes to know about him

- **Within a conversation,** levels 1–2 learn the dyad-specific mapping, i.e. how his moves follow the agent's and vice versa.
- **Across conversations,** level 3 holds his adapter, his code m_j, his baselines T_j and his bond fields. A new person starts from the population code and the shared M³.
- Nothing here classifies him. What exists is a learner whose predictions about bodies like his, in situations like these, have been shaped by him.

---

## 4. Needs as structure inside the learner

### 4.1 The two-population satiety field (innate form, learned keys, lived contents)

The form follows Liu…Dulac 2025 (liu-dulac-2025): separate need and satiety populations, satiety inhibiting need, need plateauing after days, one hour of reunion satiating days of isolation, and the need state drifting back over minutes after a brief reunion.

**Definitions** for each need i ∈ {rest, safety, novelty, bond}:
- A **need key** φ_i(k) ∈ ℝ²⁵⁶: a learned, non-negative, unit-norm feature map of the situation. For the bond need it is mainly a function of the person code m_j and the contact mode (face, voice, words).
- **Accumulation** A_i(k) = clip(α_iᵀφ_i(k), 0, 1) (the "isolation" population).
- **Satiety** F_i(k) = clip(f_iᵀφ_i(k), 0, 1) (the "reunion" population).
- **The deficit** at the present situation is **D_i(k_t) = A_i(k_t) · (1 − F_i(k_t)) ∈ [0, 1].**

**Innate update form, per tick** (ι_{i,t} ≥ 0 is the intake, §4.2; n̂ = φ/‖φ‖²):

  leak:        α_i ← α_i + λ_i Δt (1 − A_i(k_t)) n̂_i(k_t)        (the deficit builds where the need is not met)
  intake:      f_i ← f_i + κ_i ι_{i,t} Δt (1 − F_i(k_t)) n̂_i(k_t)   (fast satiety)
               α_i ← α_i − ρ_i ι_{i,t} Δt A_i(k_t) n̂_i(k_t)        (slow reset of the accumulated need)
  satiety decay: f_i ← (1 − μ_i Δt) f_i                             (minutes)

- **Leak** builds the deficit along the situations where the need is *not* being met. For the bond need, the leak is applied to the absent person's key during absence. A global floor leak also applies to all known persons, at a slower rate, which gives a plateau because A ≤ 1.
- **Intake** raises satiety fast and resets accumulation slowly.

**Constants** (innate, swept, not identifiable from Seamless):
- **bond:** 1/λ ≈ 2 days to plateau; 1/μ ≈ 10 min; κ chosen so that about 30 min of steady intake reaches F ≈ 0.9; ρ chosen so that about 1 h of intake resets a plateaued A.
- the others analogously, on their own clocks.

**What this structure gives** that a scalar deficit cannot:
- **Per-person and per-mode deficits with generalisation by similarity.** Time with a close friend partly satisfies the need for an absent other, because their keys overlap.
- **The Liu–Dulac after-effect.** After a brief reunion, F decays over minutes while A was only partly reset, so the deficit returns. After a long reunion it does not.
- **A deficit that is about something.** D_i is a field over situations and people, not a gauge.

### 4.2 The intake readers

**Bond.**

  ι_bond,t = πᵖ_t · ( Σ_s w_s ⟨σ_s, ĉᵖ_t ⊕ p̂ᵖ_t⟩ + w_g gazeᵖ_t + w_w ω̂_t − θ )₊

- σ_s are the agent's **own innate affiliative synergies** (its relief display, its laugh pattern, its warm-voice pattern) in its own control coordinates.
- His posture and prosody enter already person-normalised (T_j) and echo-masked. So "affiliative" means **what my own body does when bonding, seen in him, relative to his own baseline**.
- gazeᵖ is his gaze at the agent.
- ω̂_t (his words) is the satisfier memory's learned prediction of his bodily affiliation over the next 3 s from his words (a level-2/3 value channel). It is **capped** at w_w ≤ 0.2 of the total weight.
- His laughter enters as the agent's laugh synergy recognised in his voice, with no detector.
- Intake is zero when he is absent (the presence gate, carried).

**Rest.**
- Leak grows with the agent's own speaking load and movement energy.
- Intake is quiet time: its own silence and low movement.

**Safety.**
- Leak is driven by the innate startle reflex (acoustic transients, IS-9 §4's detector) and by large surprises in the body channels (‖e_body‖ above its running 95th percentile).
- Intake is time spent with low body-channel surprise.

**Novelty.**
- Intake is **learning progress**: ι_nov = (ℓ¹_{t−c} − ℓ¹_t)₊, the decrease of the agent's own inner loss.
- Leak is constant.
- Curiosity is therefore a satiable need whose satisfier is the core's own learning. When the learner has learned what there is to learn here, novelty intake stops, the deficit builds, and the precision and query biases of §4.3 shift toward situations where learning progress is predicted.

### 4.3 How the needs shape the learner (and only through these five routes)

Every route is multiplied by D_i(k_t).

1. **What the inner loss weights:** the precision Π_t = diag(π₀ + Σ_i D_i G_i), §1.4.
   - **Derivation (linear memory, one level, anchored retention; the ridge solution of the anchored weighted regression).** Per value channel c, the stationary solution is
     W*_c = (π_c C_{vk,c} + λ W̄_c)(π_c C_kk + λ I)⁻¹,
     where C are key and value covariances under the window weights and λ is the retention strength.
   - As π_c grows, W*_c moves from the anchor (the consolidated self) toward the data solution C_{vk,c}C_kk⁻¹. The effective step on channel c is ηπ_c.
   - **A need therefore makes the learner learn its relevant channels faster and hold them more strongly against retention.** In the MLP memory, whose hidden units are shared, it also allocates hidden capacity to them. "Hunger makes food cues salient", stated as a property of the update.
   - At D_i = 0 the channel returns to π₀ and its extra fit relaxes toward the anchor at the rate set by retention, **unless it was consolidated** (route 4).
2. **What the learner recalls:** the query bias q_t = norm(W_Q x_t + Σ_i D_i U_i x_t). This is need-conditioned attention over the agent's own memory, as motivational salience. It is zero at satiation.
3. **What the body does:** readouts take needs only as FiLM terms scaled by the deficit: r(Σ) = r₀(·) + Σ_i D_i(k_t) Δr_i(·) (§6). At satiation the readouts equal the sated readouts exactly.
4. **What the memory keeps:** nightly replay priority is p = ‖e‖_Π + τ Σ_i |ΔD_i| (state tagging, §5.2). Episodes in which a need changed are consolidated preferentially. Brief S6 predicts that removing the tags removes relationship specificity; that is ablation L-tag.
5. **What the agent picks (bounded):** the drive-reduction value of a Claude draft d or a timing option o is
   V(d) = ω Σ_i D_i(k_t) · ΔF̂_i(d), where ΔF̂_i ∈ [0, 1] is the satisfier memory's predicted satiety gain (§6.5).
   - This is the use L25, as narrowed, allows: valued by the expected drive reduction of a satiable need, including predicted affiliation from him when there is a bond deficit.
   - ω is the operator's choice (Q-IS1 style). With ω = 0 the routes 1–4 remain and the design is unchanged otherwise.

### 4.4 Satiation as a property of the structure (derivations, sketch level)

**(i) The pull fades to exactly zero (carried P2 iv).**
- Each of the five routes is linear in D_i(k_t), with no constant term.
- D_i = A_i(1 − F_i) = 0 whenever the present situation is satiated (F_i = 1) or not deprived (A_i = 0). Then:
  - the precision term vanishes;
  - the query term vanishes;
  - the readout term vanishes;
  - the valuation vanishes.
- Replay tags read |ΔD|, which is zero while D stays at zero.
- **What remains is knowledge, not pull:** what was learned during deficit stays in W, as knowing where food is outlives hunger.
- There is no surplus value. D cannot go below 0, so satiety beyond the setpoint has no value and creates no push.

**(ii) The rate identity (carried, in the new form).**
- Along the present key, integrating the accumulation update over [0, T] gives
  A_T − A_0 = ∫ λ(1 − A) dt − ∫ ρ ι A dt,
  so (1/T)∫ ρ ι A dt ≤ λ + 1/T.
- **The long-run relieving intake is bounded by the leak, whatever he does.** Intake beyond what relieves is worthless, because it multiplies A, which is already at 0.
- The same holds for F: F ≤ 1, and intake is multiplied by (1 − F).

**(iii) No policy gains more than the current drive** (laurencon-2021, Lemma 1 and the reader's corollary; keramati-gutkin-2014).
- With drive d_i = D_i²/2 and route-5 values bounded by ω Σ_i D_i, the drive-reduction value of any sequence of choices is at most the current drive.
- With K drafts, selection moves at most log K nats per turn.
- **A smile maximiser would need value that grows with his expressions. Here value is capped by the current deficit and is zero at satiety.**

**(iv) Nothing learned targets his expressions (carried, Principle 6).** The full inventory of learned components and their targets:

| Component | Target |
|---|---|
| fast memories W¹ to W⁴ | regression of the observed future (prediction, i.e. knowing him; allowed: "a model of his replies may inform knowing", L25) |
| gates, projections, W⁰ | the meta-objective: prequential likelihood plus remembering (§5.3) |
| readouts | likelihood of the recorded person's own behaviour in Seamless (imitation of humans, not an outcome on the partner) |
| satisfier channels | regression of intake (prediction) |
| need fields | not learned toward any target (innate form) |
| replay priority | surprise and |ΔD| (no sign, no maximisation) |

- **No objective, inner or outer, has as its target, or as its sample weight, an increasing function of his expressions, smile count, engagement or time.** The only place his predicted affiliation scores a choice is route 5, bounded by (iii).
- **The action is never optimised against the inner loss.** The inner loss is minimised by changing weights, not by acting, so "make him predictable" is not an objective either.

**(v) Residues, stated (carried).**
- Replays, a television, a video call or a third party in view can feed the bond need. There is no contingency test. The motion term rejects still photos.
- His mirroring of the agent feeds the bond (copying is not prevented). By (ii) this cannot relieve more than the leak, and by (i) it creates no pull at satiety.
- His word channel ω̂ is learned, so his words can come to satisfy, capped at 0.2 of the intake weight.

---

## 5. Learning by living, built into the core

### 5.1 Online, during conversation (every tick, on the Mac)

| What | Signal | Rate |
|---|---|---|
| h (level 0) | input stream | every tick |
| W¹, S¹ | need-weighted regression of the embodied future, 0.1–2 s horizons, Omega window 2 s | every 2 ticks |
| W², S² | same, per chunk (turn transition or 2 s), Muon step | per chunk |
| gates g | computed (not learned online) | every tick |
| need fields | intake and leak, innate form | every tick |
| T_j (running) | his features' running quantiles (sketch) | every tick; consolidated at night |
| X | append a 2-s chunk with tags | every 2 s |
| W³_j | **frozen during the day**; read as the anchor | session end, night |
| W⁴, θ | frozen | night (W⁴); never on the Mac (θ) |

**At session end** (he leaves): one consolidation step of W² into W³_j's adapter on the session's tagged chunks, so that the next session with someone else does not anchor to him.

### 5.2 Nightly replay and consolidation (on the Mac; minutes; Principle 7: features only)

1. **Score** the day's chunks by p = ‖e‖_Π + τ Σ_i |ΔD_i|. Sample N_r = 20 k chunks: 70 % by priority, 30 % uniformly.
2. **Distil into level 3 (per person) and level 4 (self).** Minimise the inner loss on replayed (k, v) pairs, plus a distillation term on 20 k **internal-replay** keys. Internal-replay keys are generated by sampling the day's key distribution (a diagonal Gaussian mixture fitted per person at night) and labelled by today's level-2 predictions (shin-2017 with van de Ven's internal replay).
3. **Project the update (GEM).**
   - Keep one constraint set per past week: 2 k chunks reservoir-sampled from that week, at most 52 for a year.
   - Project the level-4 and level-3 gradients so that ⟨g̃, g_k⟩ ≥ 0 for every past week k (a QP with ≤ 52 dual variables).
   - This gives a first-order guarantee that no past week's replay loss rises in that night's update (lopez-paz-ranzato-2017).
4. **Advance the chain (Benna–Fusi) on W⁴.**
   - u₁ is the visible weight. It receives the projected update.
   - The m = 10 hidden variables, with C_k = 2^{k−1} and g_{k,k+1} ∝ 2^{−k−2}, are advanced with Euler steps of Δt chosen so that Δt·g₁₂/C₁ < 1 (kaplanis-2018).
   - The flow is scaled per parameter by its eligibility, i.e. how much it was used today (Kaplanis's eligibility-modulated consolidation).
5. **Reset and carry.**
   - W² ← anchor and W¹ ← anchor.
   - The momenta are carried with a meta-learned overnight factor β_night ∈ [0, 1]: sleep partly resets mood.
   - Need fields keep running through the night: absence leaks.
6. **Maintain plasticity.**
   - CBP-style utility bookkeeping (dohare-2024) on the hidden units of levels 1–3. The lowest-utility fraction (ρ = 10⁻³ per night) is re-initialised, with outgoing weights at zero and the mean contribution moved into the bias.
   - Lyle's plasticity probe P(θ) is recorded (lyle-2023).
7. **Prune and store.**
   - Prune X by priority-weighted reservoir to its cap.
   - Fold the week's reservoir into GEM constraint set k at week end.
   - Update T_j.

### 5.3 How the learning rule itself is learned (meta-training on GPUs)

**A "life"** is one Seamless person's interactions in sequence, with the model playing that person:
- interactions of a session are contiguous;
- a **night** (§5.2, run differentiably for one step) is inserted between sessions;
- session order is unknown (not released), so orders are sampled at random and metrics are averaged over orders (mai-2022).

**The meta-objective:**

  J(θ) = E_life [ Σ_t −log p_θ(y_{t+1} | Σ_t)                                          (prequential: forward transfer and within-life plasticity)
                 + λ_R Σ_{nights n} Σ_{j < n} L(probe_j ; Σ_after n)                       (remembering: backward transfer)
                 + λ_P Σ_t −log p_θ(partner_{t+1} in own coordinates | Σ_t) ]               (knowing him)

- y covers the person's own face (flow-matching ELBO or mixture NLL), prosody, timing events and words embedding.
- probe_j is a held-out 30 % slice of interaction j.
- **The meta-objective is the continual-learning protocol made differentiable:**
  - the first term is the CLEAR next-domain / GEM forward-transfer quantity;
  - the second is GEM's BWT on probes (OML's "remember set", javed-white-2019, restricted to the same life so it never sees the future).

**Truncation.**
- Full backprop through inner updates inside an interaction, with the chunked parallel forms of Titans and Atlas (chunk 16–64).
- Stop-gradient on levels 1–2 after two interactions.
- Backprop through **one** differentiable night (the consolidation gates and β_night). Earlier nights are detached.

**What this learns.** Which surprises teach (θ and γ), how long they keep teaching (β), how fast the moment forgets toward the conversation and the conversation toward the relationship (a), what the needs weight (G, U) and what nights keep. All of this is learned on 4,284 people.

**Where it stops.**
- The learned rule is trusted within its meta-training horizon: one session, and up to about 12 sessions on repeat-pair lives.
- Beyond that horizon (weeks to months), consolidation is the fixed, analysable rule of §5.2. Its gates are learned, but its form is not.
- This is deliberate. VSML's short-horizon bias (kirsch-schmidhuber-2021-vsml) and GPICL's task-identification regime (kirsch-2022-gpicl) are the predicted failure modes of extrapolating a learned rule past what it was trained on.

### 5.4 Stability against forgetting over weeks to months (the account)

**S1. Bounded state.**
- Level 1 (row-normalised) and level 2 (Muon with spectral norm ≤ c_NS per step) satisfy
  ‖W^ℓ_t − W̄^ℓ‖₂ ≤ a_max‖W^ℓ_{t−1} − W̄^ℓ‖₂ + η_max c_NS,
  so ‖W^ℓ − W̄^ℓ‖₂ ≤ η_max c_NS/(1 − a_max) uniformly (the reader's derivation, behrouz-2025-atlas note).
- The need fields lie in [0, 1] by the clips.
- The Benna–Fusi chain is linear and dissipative with a leak at the last variable, so it is bounded under bounded input (benna-fusi-2016 note).
- **The fast levels can never wander further from the consolidated self than a fixed radius.**

**S2. No daytime stability gap in the slow levels, by construction.**
- Levels 3 and 4 take no gradient steps during the day.
- De Lange's stability gap arises from the plasticity gradient acting before the stability gradient grows (de-lange-2023). In the slow levels that cannot happen in the daytime.
- The gap can occur only in levels 1–2, and only relative to the anchor, within the S1 radius.
- Checkable: continual evaluation every 30 s of lived time on slow-level probes should show min-ACC equal to its night-start value.

**S3. Fast levels return home.**
- When the context ends, a level-1 or level-2 deviation decays as a^n toward the anchor.
- What was not consolidated is forgotten exponentially and harmlessly.
- The default self is always the consolidated self (Miras retention with a non-zero anchor, behrouz-2025-miras note).

**S4. The forgetting law of the slow levels.**
- Under balanced updates, each night's contribution to W⁴ decays as about t^{−1/2} out to the chain's longest timescale. That timescale grows exponentially in m (Benna–Fusi; Kaplanis), with m = 10 sized for horizons of a year or more.
- This is a **stationary-regime** claim: the slow weights neither freeze nor forget abruptly, and their distribution is stationary for a stationary relationship. It is not point convergence.
- **Balance** is helped by:
  - person-normalised inputs (T_j makes his features zero-median);
  - centred distillation targets.
- A systematically signed update stream (for example a partner who is always kinder than predicted) violates balance. The chain then drifts until prediction catches up, at which point the error re-centres. This is stated, not proven.

**S5. Interference across weeks and people.**
- GEM projection gives a first-order, per-night guarantee on each past week's stored samples (§5.2, step 3).
- Per-person adapters at level 3 isolate people's parameters from each other (the parameter-isolation lesson of PackNet in wolczyk-2021). The shared M³ and W⁴ carry what transfers.

**S6. Plasticity is kept.**
- Retention toward the anchor keeps fast weights small, which is Dohare's remedy (a).
- LayerNorm and residuals in every memory (sun-2024; Lyle's top intervention).
- Nightly CBP re-initialisation.
- Monitored by Lyle's P(θ), effective rank and dormant fraction.

**S7. No reliance on the learned rule beyond its horizon** (§5.3).

**S8. What learning converges to.**
- Within a level, for linear memories and a stationary partner, the anchored, need-weighted LMS reaches the ridge point of §4.3(1) with O(η) misadjustment, tracking a drifting partner (wang-shi-fox-2025; classical LMS).
- Across levels, the multi-timescale stochastic-approximation picture applies (borkar-two-timescale-sa; deb-bhatnagar-2025) with **constant** steps. So the honest limit is a stationary distribution and tracking, not a point.
- Because the agent's acts shape its data (state-dependent Markov noise), the strongest available statement is convergence to an internally chain-transitive set. That is stated as such.

---

## 6. Outputs

All readouts read r(Σ_t) = [h_t; y¹…y⁴ (the memory reads); σᵖ_t; λ_t; D(k_t)]. Needs enter only as deficit-scaled FiLM terms (§4.3, route 3).

### 6.1 Face

**The readout.**
- A learned conditional flow-matching head (3 M parameters, 4-step distilled at inference) outputs 30-Hz expressive control targets for 300 ms ahead in the 52 controls. It is trained on the expressive component of Seamless faces in avatar coordinates.
- **Articulation** comes from the innate lip-sync mapping of Kokoro's phoneme timing. In Seamless the speaking face is mostly articulation (mac-m3-measured-dyad-facts), so the learned head is trained on the residual.

**Innate additions and limits.**
- Innate reflexes are added on top: startle, orienting, the relief display with gain ∝ −ΔD_bond.
- The result is projected onto the convex control box with rate and jerk limits (physical limits only).

**Learning and mirroring.**
- During living, the head's conditioning (the memory reads) carries the per-person drift. The head itself is fixed.
- Mirroring may emerge, because the head is fitted to human listeners who mirror and reads σᵖ. It is neither encouraged nor blocked.

### 6.2 Voice

**The readout.**
- A per-phrase head (1 M parameters) sets the six prosody targets for Claude's next phrase: F0 level, F0 range, energy level, energy range, rate and pause scale. It is trained on Seamless audio (the recorded person's own prosody given state and text embedding).
- The targets are written into Kokoro's internal F0, energy and duration curves, or through the WORLD stage within the voice limits (option 3 in questions.md). They are checked after rendering.

**Outside the readout.**
- Breath pauses are an innate reflex driven by the phrase timer in b.
- Kokoro's own text-to-prosody statistics are **discarded** for these six channels, so the voice comes from the state, not from the TTS.

### 6.3 Timing

A competing-risk discrete hazard at 10 Hz over a learned move codebook (kept from A′): speak onset, backchannel (vocal and nod), laugh, face move, gaze shift.
- **Inputs:** VAP's p_now and p_future plus r(Σ_t).
- **Trained by likelihood** on Seamless events. Laughs come from the event pipeline the Mac session already uses (m3-events).
- **Per-person drift** comes only through the state, never through a per-person timing parameter, so it is all learning by living in the core.

### 6.4 Innate reflexes and physical limits

As in §1.5. No hand-written behaviour rules beyond them (K12).

### 6.5 Coupling to Claude (no numbers or words about the state)

**Forks and selection.**
- Claude writes K = 4 drafts per turn.
- Each draft's text embedding is scored by:
  - (a) the self level's predicted own-words embedding (does this sound like me, now: log-likelihood under the level-2 to level-4 reads);
  - (b) route 5, the bounded drive-reduction value ω Σ_i D_i ΔF̂_i(d).
- A softmax with fixed temperature picks one draft: at most log 4 = 1.39 nats per turn.

**Snippets.**
- Up to 3 **verbatim** spans from past conversations are retrieved from X with the state-formed query q_t, which is need-biased and mood-congruent through S. They are inserted as quoted past dialogue (K9: composition of the context by verbatim spans only).
- **This is the main route by which the state reaches Claude's content.** Claude sees what was said before in moments like this, never what the state is.

**What Claude never sees:** numbers, need names, region names or any label. Claude's own words come back as own-words values in the inner loss. So the learner learns its own verbal habits, and Claude's naming and reappraisal act back on the state through their consequences.

**What is not done:** the state never writes Claude's prompt text, never drives frames, and the fast loop never waits for Claude.

---

## 7. Training spec

### 7.1 Data (one-off processing; dominant cost)

- **Seamless Interaction, all of it.** 4,065 h, 64,739 interactions, 4,284 people, about 26 TB of tars on HF. Processed on a cloud VM in the HF region; raw video is never moved off the VM.
- **Per frame, 10 Hz for the state and 30 Hz for the face:**
  - released Imitator 137-d code, FAUValue (24-d) and SMPL-H head pose;
  - **MediaPipe blendshapes** on a 50-h stratified calibration subset (about 5.4 M frames at 30 Hz; MediaPipe on CPU at about 7 ms per frame ≈ 38 k CPU-seconds, about 11 CPU-hours plus video decoding), then a regressor from Imitator and FAUValue to blendshapes applied corpus-wide, then the avatar inverse I;
  - prosody features from the 48-kHz audio (pyworld F0, energy, rate) and MaAI VAP CPC features: about 4 k CPU-hours or about 30 L40S-hours, embarrassingly parallel;
  - transcripts → e64; VAD; laugh events.
- **Cost estimate:** about $150–400 one-off (VM, storage of about 26 TB for 2–3 days, CPU and L40S time). This dominates the training compute, as gpu-cost-and-mac-inference-2026 §"Budget" anticipates. The project's 700-h subset is a 6× cheaper pilot.
- **Avatar babbling:** about 200 k random and synergy control vectors rendered headless and read by MediaPipe. About 1 L40S-hour, or a night on the Mac.
- **Lives:**
  - one life per person (about 4,300; each interaction appears in two lives, once from each side; duplicated or split participant IDs are handled as in seamless-interaction.md);
  - long lives from the 195 V00 repeat actor pairs (up to 12 sessions, median 27 interactions) and from V02 participants with many sessions (median 90 min, p90 454 min; 205 with both familiar and stranger sessions).
  - **The person-disjoint test split** (splits_v3 test people, plus 30 held-out repeat pairs) is never seen in training.

### 7.2 Architecture sizes (slow parameters θ)

| Block | Parameters |
|---|---|
| input encoders and fusion (all streams → x_t, 512) | 6 M |
| level 0: 4 Gated DeltaNet layers + 2 SWA layers, d 512 | 14 M |
| projections, gate nets, G, U for levels 1–4 | 6 M |
| meta-learned initial fast weights W⁰ (levels 1–4) | 9 M |
| need keys φ_i | 0.5 M |
| readouts: face 3 M, voice 1 M, timing 1 M, draft scorer 1 M, episodic key 1 M | 7 M |
| body models (face forward and inverse 2 M, voice 0.5 M) | 2.5 M |
| **total θ** | **≈ 45 M** |

### 7.3 Losses and phases

| Phase | Trains | Loss | Data | A100-h (est.) |
|---|---|---|---|---|
| D: body models | Ren∘R emulator, I | MSE on babbling | avatar renders | ≈ 1 |
| A: trunk and readouts, inner learning on with hand-set gates | encoders, level 0, projections, readouts | prequential NLL of own future and partner-in-own-coordinates, 3 epochs | all of Seamless, 293 M agent-ticks per epoch | 6–12 |
| B: meta-train the inner rule | gate nets, W⁰, G, U, projections (fine-tune) | J(θ) of §5.3 without nights, 3 epochs | all lives | 15–30 |
| C: meta-train nights | consolidation gates, β_night, λ_R term | J(θ) with one differentiable night per life | multi-session lives (about 15 % of the data), 6 epochs | 5–10 |
| eval | — | §9 | test lives | ≈ 5 |
| **per full run** | | | | **≈ 30–55 A100-h** |

**The per-tick training cost is an estimate:**
- about 60 MFLOP forward;
- about 0.25 GFLOP with inner updates;
- about 0.8 GFLOP with meta-gradients through them;
- at 5–10 % MFU on an A100 (small-chunk TTT has poor GPU utilisation, zhang-2025-lact), that is about 3–5 h per epoch in phase B.

**GPU and cost.**
- One 8×A100 node (RunPod Secure, $1.79/GPU-h) gives about 5–8 h wall clock.
- **About $55–100 per full run**, ≤ $200 with 2× headroom.
- **Sweep:** 24 configurations of phase B on a 20 % subset, about 4 A100-h each, ≈ $170; plus 3 seeds of the chosen run, ≈ $300.
- **Program total including extraction: about $700–1,000.**
- An RTX 4090 at $0.89 is a viable alternative for phases A and D; phase B's memory fits in 24 GB at batch 16 lives × 64-tick chunks.

**Swept:** level sizes (hidden 256 to 1024 at level 1), Omega window c₁ ∈ {10, 20, 40}, β_max ∈ {0.9, 0.99}, a_max, λ_R ∈ {0, 0.3, 1}, need constants (bond 1/λ ∈ {12 h, 2 d, 5 d}), ω ∈ {0, 0.5, 1}.

**Tuning protocol:** Mai et al. 2022. D^CV is held-out training persons with multiple passes allowed. The reported D^EV runs are single-pass with frozen hyperparameters.

---

## 8. Inference spec (M1 Pro 16 GB; the state model's budget is about 3 GB)

**Memory:**
- θ in fp16: 90 MB;
- day-active fast weights and momenta (levels 1–2) in fp32: 22 MB;
- level 3 for the present person, and level 4 visible: 25 MB;
- the Benna–Fusi hidden variables (40 M floats, 160 MB), memory-mapped and touched only at night;
- X ≤ 300 MB;
- activations and KV cache: 5 MB.
- **Day resident ≈ 0.5–0.7 GB; night peak ≈ 1.5–2 GB.**

**Compute per 100-ms tick:**

| Item | Cost |
|---|---|
| slow forward (≈ 30 M parameters active), self pass | ≈ 60 MFLOP |
| other pass, read-only | ≈ 40 MFLOP |
| level-1 update every 2 ticks: gradient over a 20-pair window of 0.92 M weights, row normalisation | ≈ 110 MFLOP per update, ≈ 55 MFLOP per tick |
| level-2 Muon update per chunk (≈ 2 s): NS-5 on 12 matrices of 128 × 1024 | ≈ 4 GFLOP per chunk, ≈ 0.2 GFLOP per tick amortised |
| **total** | **≈ 0.35 GFLOP per tick ≈ 3.5 GFLOP/s** |

**Latency.**
- Weight reads are about 120 MB per tick, about 0.8 ms at 160 GB/s.
- **Estimated 3–8 ms per tick under MLX on the M1 Pro's GPU; 20–40 ms on CPU.** Both are within the 100-ms budget.
- The level-2 chunk update can run asynchronously between ticks.
- The 30-Hz face head (4-step distilled flow) adds about 1–2 ms per frame.

**Nightly.**
- 20 k replayed plus 20 k internal-replay chunks × 2 epochs on levels 3–4 (≈ 6 M trainable) ≈ 40–80 TFLOP. That is **about 1–5 minutes** on the M1 Pro's GPU, plus a GEM QP (< 1 s) and the chain step (≈ 1 s).

**What must be measured on the Mac before relying on it:**
- (1) ms per tick, p50 and p95, with the whole stack live (Kyutai, Kokoro, VAP, the avatar), MLX against PyTorch MPS;
- (2) the level-2 asynchronous update's jitter;
- (3) resident memory against the 12-GB ceiling (8.9 GB measured without the state);
- (4) the avatar's render-and-read row space, i.e. how many control directions the read-back sees today;
- (5) night duration on a 3-h day;
- (6) numeric stability of fp16 fast weights (otherwise keep levels 1–2 in fp32, as budgeted).

---

## 9. Evaluation

Everything below uses published protocols as published, with stated deviations. All Seamless tests are on person-disjoint test lives.

### 9.1 Published benchmarks

- **Full-Duplex-Bench v1, v1.5 and v2** (full-duplex-bench.md), on the whole cascaded stack, with these arms:
  - (a) without the state model: VAP-only timing;
  - (b) the state with no living (frozen at W⁰);
  - (c) the state after living through the benchmark's own earlier items (v2 multi-turn only).
- Metrics as defined:
  - TOR for pause handling, backchannel, smooth turn-taking and interruption;
  - backchannel frequency and JSD over 200-ms windows;
  - latencies;
  - v1.5 behaviour classes and stop and response latencies;
  - v2's examiner scores.
- **Expectation:** the state matters mostly for backchannel JSD and pause handling. It is not expected to beat VAP on raw shift latency.

**VAP evaluation protocol** (VAP 2022 §3, the repository's `events.py`):
- zero-shot SHIFT/HOLD, SHIFT-prediction, backchannel-prediction and SHORT/LONG balanced accuracy, with thresholds chosen on validation (not test, unlike TurnGPT's practice), on Seamless test dyads;
- arms: MaAI VAP alone, VAP + state (frozen), VAP + state (lived).

### 9.2 Continual-learning protocols on Seamless lives

**Performance measures** (higher is better; losses sign-flipped):
- (i) M6-style held-out log-likelihood per onset event (V and F) of the person played;
- (ii) per-tick NLL of own prosody and face under the mixture head;
- (iii) NLL of the partner's next move in own coordinates.

**Task** = one interaction (within-session lives) or one session (multi-session lives). Domain-incremental, with no task ID (mai-2022).

**Protocols:**
- **GEM R matrix (lopez-paz-ranzato-2017).** ACC, BWT and FWT.
  - **Stated deviation:** b̄ for FWT is the frozen meta-trained model with no living (W⁰), not a random initialisation. FWT is then the personalisation gain.
  - Columns are evaluated every 30 s of lived time, giving learning and forgetting curves.
- **CLEAR (lin-2021).** The streaming next-domain metric R_{i,i+1} (predict, then live through it) and in-domain accuracy, plus the iid arm with 70/30 probes for BWT.
- **Continual evaluation, the stability gap (de-lange-2023).** ρ_eval = 30 s of lived time, fixed 1 k-tick probes from each past interaction.
  - Report min-ACC, WC-ACC, WF¹⁰ / WF¹⁰⁰ and WP¹⁰ / WP¹⁰⁰.
  - **Pre-registered predictions:**
    - (a) slow-level probes (reads of levels 3–4 only) show **no** daytime gap (S2);
    - (b) the full-state gap at session start is largest for the least similar consecutive sessions, e.g. a stranger after a familiar partner (de Lange's Table 2 pattern);
    - (c) the gap is smaller with the anchor than with retention toward zero.
- **Online CL metrics (mai-2022):** A_T, F_T (max-based), BWT⁺, FWT (upper-triangle mean) and run time per lived hour, under their tuning protocol (D^CV / D^EV).
- **Continual World (wolczyk-2021).**
  - AUC forward transfer FT_i: the lived agent against a fresh W⁰ copy adapting to session i alone.
  - Forgetting F_i.
  - **The repeat test:** replay a life's first sessions again at its end. A good consolidator relearns faster (positive FT on repeats). Continual World found no method that did.
- **Plasticity:** Lyle's P(θ_t) − P(θ_0) every night; Dohare's effective rank and dormant fraction.
- **Regime-switch unit test** (wang-shi-fox-2025 Fig. 2, on real data): a life that switches partner in mid-session; adaptation speed after the switch, and retention of pre-switch probes.

**Long-horizon lives built from Seamless sessions in sequence:**
- (L1) **Repeat-pair lives:** 30 held-out actor pairs, up to 12 sessions. This is the longest single-relationship sequence the corpus offers.
- (L2) **Multi-partner lives:** naturalistic participants with several partners (up to 10). This tests per-person level-3 isolation and the bond fields' generalisation by similarity.
- (L3) **Stress lives over months of updates:** the model plays one test person who "meets" 100–300 strangers' sessions in sequence (about 300 h of updates, i.e. months of a few hours a day), with nights between. Measure BWT on the earliest partners' probes and FWT on new ones. A proxy, stated as such: it tests interference and capacity over months of updates, not months of one relationship.
- (L4) **Calendar-gap lives:** L1 with simulated idle days or weeks between sessions (the need fields leak, nights run on empty days). This tests that absence does not erode consolidated knowledge (S3, S4) and that bond deficits rise and plateau as designed. The behavioural consequences of deficit cannot be validated on Seamless (§10).

### 9.3 The M6 harness (measurements/state-uptake.md, v3)

- **n_t slot:** a 64-d PCA (fitted in fold) of z_t (§2.1), centred per person without leakage, as M6 requires. All M6 arms, controls (C2 capacity GRU on the same inputs, C3 block permutation), margins and person-cluster statistics are as sealed.
- **New contrast, a living arm.** S1-lived (n_t from the state after living through the listener's *earlier* interactions in her session) against S1-fresh (W⁰). This is the direct held-out test of reading B: a measured bottleneck (within-person residual variance of onsets), a mechanism aimed at it (learning by living), and a held-out gain.
- **Q3b** with the need-formed query q_t of §1.4 against M6's constant query.

### 9.4 Emotion-region tests

- A1–A7 of §2.4, pre-registered, on test lives.
- Cross-seed universality of the region topology (maheswaranathan-2019-universality): 3 seeds, compared by fixed-point topology and dynamical similarity analysis (ostrow-2023).

### 9.5 Satiation tests

- **(a) Structural, exact.** On logged live and test-life states, the finite-difference effect of each need on every output is exactly 0 wherever D_i(k_t) = 0. This is a unit test of the code, not evidence.
- **(b) Bias tracks deficit.** Over lived days, the draft-selection bias toward high-ΔF̂_bond drafts is proportional to D_bond and zero at satiety. A drift of that bias upward at fixed D_bond would falsify the design's Principle 6 claim.
- **(c) The rate identity.** Measured relieving intake per day ≤ the leak, on logs.

### 9.6 Ablation predictions (Principle 5), each written before building

| Lesion | Predicted change |
|---|---|
| L-mom (β := 0) | emotion durations shrink to the surprise timescale; A2 and A4 fail; lag-5–60 s autocorrelation of the face and prosody readouts drops; the undoing effect disappears |
| L-scalar (rank-1 or scalar momentum) | content-specific mood (§2.5) disappears: effects on j′ ≠ j become equal to those on j |
| L-need (G = U = 0, FiLM D-terms 0) | FWT on partner-affiliation channels during deficit periods drops; route-4 tags still work |
| L-other (direct regression instead of the other pass) | loss of the sustained- versus collapsing-smile separation (§3.2); M6 Q3a gain from partner features drops |
| L-tag (uniform replay) | per-person FWT across sessions drops (brief S6) |
| L-chain (plain nightly SGD on W⁴) | forgetting curve over L3 lives becomes exponential, not power-law; BWT worse |
| L-GEM | BWT on early partners in L3 lives worse |
| L-dayslow (levels 3–4 trained online during the day) | a stability gap appears in slow probes (de Lange) |
| L-meta (hand-set gates instead of meta-learned) | prequential loss within a session worse (cf. EvolvingAvatar's no-write and no-carry ablations, chen-2026-evolvingavatar) |
| L-L3 (no per-person level) | cross-partner interference: BWT on L2 lives worse; the bond fields lose per-person structure |

---

## 10. Self-assessment

### 10.1 What this design cannot express

1. **Contingency of his signals.** Nothing tests whether his warmth is *for* the agent. Replays, third parties and his mirroring feed the bond need (bounded by §4.4 ii, but not excluded).
2. **True interoception and real deprivation.**
   - The needs are innate forms driven by proxies.
   - Seamless has no absence and no isolation (people are always present within interactions; time between prompts is not released).
   - So the **behavioural effects of deficit and the need constants are not identifiable from Seamless**. Only living can calibrate them. The meta-learned G and U are fitted where the deficits are computed from recorded partners, which is a hypothesis about people that may simply not hold (A1 may fail on Seamless).
3. **A narrow body read today.** With a mouth-smile-only read-back, his face is read through a nearly one-dimensional body. Brow and eye affect, a large part of what humans read, is invisible to the agent until the face work (D173) widens the row space. The design scales with that work but cannot outrun it.
4. **Words are not read through the body.** His words enter as embeddings, keys and values, and through the capped satisfier channel. There is no embodied simulation of meaning. Principle 3 reaches face and voice only.
5. **Recursion.** There is no explicit model of his model of the agent (theory of mind beyond what the dyad memories pick up implicitly).
6. **Controllability** (Emanuel & Eldar's ingredient that separates anger from sadness) is not computed. It may appear implicitly, because the efference copy is in the keys, so surprises after the agent's own acts differ from surprises after his. It is not guaranteed.
7. **A learned rule beyond its horizon.**
   - The learned rule is evidenced for hours and about 12 sessions at most.
   - Months rest on fixed consolidation, whose guarantees are stationary-regime (Benna–Fusi) and first-order (GEM), and assume balanced updates.
   - A slowly, systematically changing partner, or a life phase, is tracked only at the chain's rates.
8. **Capacity.**
   - Fast memories hold on the order of d_k·d_v associations (atlas Prop. 1, Thm. 1).
   - Episodes beyond the store's cap survive only as consolidated regularities.
   - The design cannot recall a specific moment from months ago unless it was replayed enough to consolidate, or survived pruning in X.
9. **Population-type learning.** Meta-trained on strangers, the inner loop may learn *which kind of person he is* rather than *him* (GPICL's task-identification regime). The L2/L3 FWT against a nearest-population-type baseline is the test. If it fails, "living with him" is mostly recognition.
10. **Interpretability.** The state is millions of fast-weight floats. Regions are found by analysis, which may not be stable across seeds. §9.4 tests this, but a negative result would leave emotion "present but unlocatable".
11. **Abrupt reorganisation.** Hysteresis and bistable moods are possible only through gate dynamics (low retention), not as designed attractor switches. K11 says none are demonstrated in daily life, so this is accepted.
12. **Inner versus outer mismatch.** The learner is only as good as its key-value construction (wang-shi-fox-2025 §6). If the meta-learned keys mostly track speech articulation (the dominant variance in speaking faces), the affect space may be dominated by articulation dynamics. A2 and A3 would then fail.

### 10.2 What is new about the core mechanism, against prior work

**Prior work this builds on, and what each lacks here:**

| Prior work | What it lacks for this problem |
|---|---|
| TTT layers (sun-2024), Titans, Miras, Atlas (behrouz-2025-*), LaCT (zhang-2025), test-time regression (wang-shi-fox-2025) | the fast-weight learner is a sequence layer for language or vision: no body, no needs, no persistence across contexts, no forgetting evaluation |
| Nested Learning / CMS (behrouz-2025-nested-learning-hope) | multi-frequency levels, but explicitly no offline consolidation, and no stability theorem |
| EvolvingAvatar (chen-2026-evolvingavatar) | TTT on Seamless dyadic heads, resetting every conversation; no state other than fast weights, nothing affective, nothing across days |
| Backpropamine (miconi-2019), ANML (beaulieu-2020), OML (javed-white-2019), VSML (kirsch-schmidhuber-2021) | state- or input-controlled plasticity and meta-learned anti-forgetting substrates (K16's listed prior art); untyped modulators, supervised tasks, single episodes |
| Eldar 2016, Emanuel & Eldar 2023 | mood as momentum of value learning, designed as a scalar |
| Benna–Fusi (benna-fusi-2016), Kaplanis 2018, GEM (lopez-paz-ranzato-2017) | consolidation and projection, used on generic parameters |

**New here:**

1. **The value space of the state's own learning is the agent's own body, including its need intakes.**
   - The surprise vector, the update direction and the momentum are therefore bodily and need-laden by construction.
   - Mood becomes a **matrix-valued, content-bearing optimiser momentum**: Eldar's mood, realised as Titans' momentum, with aboutness given by the key-space singular vectors and inertia meta-learned.
   - No prior TTT or fast-weight model gives its update this reading, and no mood model has content.
2. **Needs as two-population satiety fields inside the learner.** They act as the precision of the inner loss (what is learned), the query bias (what is recalled), the readout gain and the replay tag (what is kept). All are linear in the deficit, so satiation is exactly zero pull: a structural property, with the rate identity and the value bound carried in the new form. This is K16's "state-controlled plasticity" class, made satiable, typed and per-person. Backpropamine's and ANML's untyped modulators are neither.
3. **The partner read by running his own-coordinate body through the agent's own self-model memories, read-only, with efference-based self-other separation.** The same learner that models itself is the instrument of understanding him. Its writes come only from its own life.
4. **The meta-objective is the continual-learning protocol itself** (prequential forward transfer plus within-life backward transfer). It is used for the horizon where data exists, and handed over to an analysable consolidation rule beyond it. The stability account over weeks to months (S1–S8) is stated and evaluated with GEM, CLEAR, De Lange, Mai and Continual World protocols.

**Reading B (attention-level novelty).**
- **The bottleneck:** per-person prediction of a listener's behaviour beyond the population model. M6's Q3a residual is the measured target. EvolvingAvatar shows within-conversation TTT gains of 2.7–7 % and nothing across conversations.
- **The mechanism aimed at it:** need-weighted, multi-timescale test-time learning in body coordinates with relationship-level consolidation.
- **The held-out gain to show:** M6's S1-lived against S1-fresh, and FWT and BWT on person-disjoint lives (§9.2–9.3).
- None of these gains is claimed in advance. They are the tests that decide.
