# IS-v2 round A, candidate A3: the Deep Self-Model (DSM). A deep active-inference model of the agent's own body, inverted to read the partner

**Designer:** A3 (active-inference / predictive-processing direction). Written 2026-12-01 without seeing the other round-A candidates.

**Binding inputs:**
- problem-internal-state-v2.md: the second, third and fourth decisions of 2026-12-01;
- problem-internal-state.md: copying not prevented; Principle 6 rewritten;
- candidates/internal-state-obligations.md, section "v2";
- brief.md, Principles 1–10.

**IS-9 is used only for its carried constraints, and as a counterexample.**

Paths to notes are relative to this file: `../../notes/` for research/mechanism/notes and `../../../` for research/.

---

## 0. The design in plain language, and its core in one equation

**Plain language** (for the side-by-side the operator will read).
- The agent carries one large learned model of **what it is like to be a body in a conversation**. It is learned from every person in Seamless, all 4,284 of them, each recorded from the inside and watched from the outside.
- The model is layered in time, from a 33-ms flicker of the face up to the person and the relationship. At every layer it holds guesses about two hidden things:
  - **itself:** its expression, its breath, its effort, its startle, its need for contact, and what these are about to do;
  - **the partner,** as the hidden cause of what it sees and hears.
- The key point: **the partner is modelled with the agent's own self-model.** The same networks, the same weights. The agent understands his smile by asking "what would my own body have to be doing, inside, to produce that?"
- Seamless lets us teach this: both people were recorded, so the model's guess about B, made from A's seat, can be checked against B's own self-model of B.
- Perception, learning and action all lower **one quantity**, the model's surprise about its own body and its partner (variational free energy).
- **Needs are not dials.** Each need is a region of the learned state, the region where the body is predicted to be fine. Its pull is the slope toward that region, and inside it the slope is exactly zero.
- **Emotions are not variables.** They are the places and paths the agent's guess about its own body keeps falling into, and they appear in its reading of the partner as the same places.
- **It learns by living at three speeds:**
  - fast weights inside every layer change with every prediction error;
  - each night the day is replayed and consolidated into a slow, protected store;
  - the frozen Seamless base never changes.

**The core in one equation.** One variational free energy over the observations o_{≤t} of both bodies, the hierarchical latents z, the parameters θ (fast and slow) and the policy π:

  𝓕_t = Σ_{l=1..5} Σ_{x∈{self,other,dyad}} ( E_q[−ln p(o^{l,x}_t | z^{l,x}_t, θ)] + KL[ q(z^{l,x}_t) ‖ p_θ(z^{l,x}_t | z^{l,x}_{t−1}, z^{l+1}_t, z^{l,x̄}_{t−1}, a_{t−1}) ] )
    + KL[ q(θ^fast_t) ‖ N(α θ^fast_{t−1}, Σ_fast) ] + KL[ q(θ^slow) ‖ p(θ^slow | past nights) ]
    + KL[ q(π) ‖ σ(ln E(π) − γ_t G(π)) ] (1)

  G(π) = Σ_{τ>t} [ Σ_k E_{q(b_τ|π)} D_k(b_{k,τ}) (risk on the innate body: needs)
       − E_{q(o_τ|π)} KL[q(z_τ|o_τ,π) ‖ q(z_τ|π)] (expected information gain: curiosity)
       + E_{q(z_τ|π)} H[p(o_τ|z_τ)] ] (ambiguity) (2)

**One set of networks serves both z^{self} and z^{other}.** This weight tying, between a body's own self-model and its model of the other, is the core mechanism (§3).

---

## 1. The state

### 1.1 Observations: two bodies seen from one seat

**Every channel exists twice,** once for the agent's own body (self) and once for the partner's (other). The two copies are not alike:

| Channel | Self (proprioceptive / interoceptive) | Other (exteroceptive only) | Rate |
|---|---|---|---|
| Face | **own face read back through the same face reader that reads him.** Live: the avatar's render read by FaceLandmarker (re-afference; Keysers and Gazzola, ../../notes/keysers-gazzola-2014-hebbian-predictive-mirror.md). Seamless: the person's own face features | his face features through the reader | 30 Hz |
| Head and gaze | own head pose (3) and gaze (2) | his | 30 Hz |
| Voice, felt | own prosody: F0 (semitones about own median), energy, voicing, speech rate, and an inhalation flag | — | 30 Hz |
| Voice, heard | — | **his voice as sound:** Mimi codec tokens (8 codebooks at 12.5 Hz; Kyutai STT already computes them from the microphone, to be confirmed in the build), plus his prosody | 12.5 / 30 Hz |
| Voice activity | own VAD (TTS activity, live) | his VAD; the turn model's p_now and p_future as inputs | 30 Hz |
| Words | own words, as 384-d embeddings of the current utterance chunk (a frozen sentence encoder). Live, these are **the draft of Claude's that was spoken** | his words through STT, same encoder | per word |
| Innate body b (§1.3) | b ∈ ℝ⁶ plus up to 4 attachment slots, computed by innate dynamics | — (never observed; only inferred, §3) | 30 Hz |
| Presence | — | the innate presence gate π^p (IS-9's form, kept) | 30 Hz |

**The self-face is read through his reader.** The agent's own face therefore enters in the same coordinates as his. That common space is what lets Kilner, Friston and Frith's "same generative model … with appropriate transformations" become a concrete inversion (../../notes/kilner-friston-frith-2007-predictive-coding-mirror.md).

**Seamless form of the face observation.** Training uses the released per-frame features:
- the 137-d Imitator code;
- the 24-d FAU vector;
- gaze and head pose.

A **bridge** maps between them and live FaceLandmarker blendshapes. It is learned on a subset of Seamless video run through FaceLandmarker in the cloud (§7.1). The model's face emission predicts both spaces.

### 1.2 The hierarchy: five levels, three stacks, fast weights in every level

Each level l holds, for each stack x ∈ {self, other}:
- a deterministic recurrent state h^{l,x};
- a stochastic latent z^{l,x} (Gaussian; at L4 also a discrete mode);
- a fast-weight memory S^{l,x} (gated-delta matrices, §1.4 D1).

A **dyad stack** couples the two at every level. Self and other share every network weight. They differ in what they observe, and through a learned exteroceptive transform g_ext (§3).

| Level | Tick | What it carries (by training, not by name) | h per stack | z per stack | Fast weights per stack | Dyad |
|---|---|---|---|---|---|---|
| L1 sensorimotor | 33 ms | articulation, blinks, micro-expression, breath phase | 256 | 32 Gaussian | 4 heads × 32 × 32 | cross-attention 256 |
| L2 gesture / phrase | 100 ms | smiles, nods, backchannels, prosodic phrases, gaze shifts | 512 | 64 Gaussian | 4 × 64 × 64 | cross-attention 512 |
| L3 act / utterance | 500 ms | turns, intentions, what a phrase is doing, reactions to the other | 768 | 128 Gaussian | 8 × 64 × 64 | cross-attention 768 + joint 256 |
| L4 episode / mood | 5 s | regimes lasting tens of seconds to an hour; switching mode k ∈ {1..64} with mode-specific low-rank dynamics for L3 | 512 | 64 Gaussian + k | 8 × 64 × 64, slow decay (hours) | relation state 128 |
| L5 person / relation | 1 min; consolidated nightly | own temperament, **his person code m_j** (baseline, timbre, idiom), the relationship code r_j | — | 128 + 128 + 128 Gaussian posteriors with forgetting | — | — |

**Posterior state per tick:**
- **Means:** 2 × (256 + 512 + 768 + 512) deterministic + 2 × (32 + 64 + 128 + 64) stochastic + 384 (L5) + 256 + 128 (dyad) = **5,440 dimensions**, plus diagonal variances.
- **Fast-weight entries:** 2 × (4·32² + 4·64² + 8·64² + 8·64²) = **172,032**, all part of the state and changing every tick.
- **Episodic store:** up to 10⁵ episodes (§1.5), a slow, growing part of the state.

**Precision.** Two kinds of precision are part of the state:
- the **policy precision γ_t** (Hesp et al., ../../../hesp-2021-deeply-felt-affect.md), a latent at L3 with its prior set from L4;
- the **sensory precisions,** content-dependent per token (§1.4).

### 1.3 The innate body b: few physical variables, and their forms

The innate body is small **on purpose.** It holds only physical facts and reflex forms, the only things the brief allows to be innate. All the richness is in how the learned hierarchy represents, predicts and anticipates b, in itself and in him.

| b_k | Innate dynamics (form; constants in §7.4) | Setpoint box B_k | Seamless proxy for humans as "self" |
|---|---|---|---|
| b₁ breath reserve | drains at r_ph while phonating, refills at r_in during pauses (faster after an inhalation) | [0.4, 1] | own VAD + inhalation detection |
| b₂ vocal load | integrates own phonation; recovery time constant 30 min | [0, 0.6] | own VAD |
| b₃ orienting / startle activation | IS-9 §4 detector (level, rise, flatness, habituation) on audio, plus looming (rate of his face scale); decay about 3 s | [0, 0.2] | own audio (both channels) and face scale |
| b₄ motor effort | integral of own face and head motion energy; decay about 20 s | [0, 0.7] | own face and head features |
| b₅ rest pressure | rises with waking time and own conversational load; reset by the night | [0, 0.7] | time in session (weak) |
| b₆ bond deficit δ_b | δ ← clip(δ + λ_b Δ − κ_b ι_b Δ, 0, 1); **intake ι_b only while he is present,** own-voice masked (§4.2) | [0, ε_b] with ε_b = 0.05 | intake computed from the partner, stage 2 (§7.2) |
| b₇…b₁₀ attachment slots δ_{b,j}, j ≤ 4 | the same form per attachment figure j ≤ 4. **A slot forms by living** once cumulative relieving intake from one person-code cluster exceeds 10 h | [0, ε_b] | — (not in Seamless) |

**The drive** is D_k(b) = ½·dist(b_k, B_k)², flat (exactly zero) inside the box. Surplus is worthless: below the floor, the clip throws intake away.

**The reflex forms are also innate:**
- **the satiety display e_sat:** in the agent's control space, a soft smile, eased brows, gaze to him, lowered F0 and slower rate. It is mapped through render and read into reader space, so that it is the form *as the agent's own reader sees it*;
- **startle and orienting:** a blink and head-orienting impulse, and a brief vocal stop;
- **articulation** from TTS visemes;
- **blink;**
- **breath pauses** (b₁ below its box forces a pause; a physical limit);
- **physical limits:** control ranges, slew rates, and prosody ranges for Kokoro.

### 1.4 How the state runs: one free energy for perception, attention, action and learning

**The generative model** (per level, per stack; shared weights θ = θ^base ⊕ θ^LoRA ⊕ θ^fast):
- **Prior (transition):**

  p(z^{l,x}_t | ·) = N( μ_θ(h^{l,x}_t), Σ_θ(h^{l,x}_t) ), with
  h^{l,x}_t = Block_l( h^{l,x}_{t−1}, z^{l,x}_{t−1}, ↓z^{l+1,x}_t, ↔h^{l,x̄}_{t−1} via dyad cross-attention, a_{t−1} for x = self; S^{l,x}_{t−1} ).

  Block_l is a stack of Gated-DeltaNet-style layers. Its recurrence has the decay-plus-delta form, which is contractive by construction (../../notes/yang-kautz-hatamizadeh-2025-gated-deltanet.md, ../../notes/orvieto-2023-lru.md).
  - **At L4,** a switching mode k_t (sticky categorical prior from h⁴) selects a low-rank perturbation of L3's dynamics, in the manner of recurrent switching linear dynamical systems.
- **Emissions.** Shared, with the role entering only where the physics differs:
  - g_prop(z^{1:2}, h): own expressive and proprioceptive channels (face, head, gaze, prosody, VAD). These are the **descending predictions that action fulfils** (§6.1);
  - g_intero(z^{1:4}, h): the innate body b at horizons τ ∈ {0, 1 s, 10 s, 1 min, 10 min}, each a mean and a variance;
  - g_word(z³, h³): a mixture-density prediction of the next utterance-chunk embedding;
  - g_ext(g_prop(·), m_j): **the self-to-other transform.** It maps a body's expressive acts to how they look and sound from outside:
    - reader noise and per-person baseline (FiLM by his person code m_j; this is T_j, §4.5);
    - acoustic rendering (Mimi tokens from prosody, words and timbre);
    - viewpoint.

    It is applied only in the other stack. This is the learned form of Kilner et al.'s unspecified "appropriate transformations".
  - g_VA: a VAP-style 256-way head over both parties' voice activity in the next 2 s (../../notes/vap-turn-taking.md), from L1 and L2.

**Inference: predictive coding implemented as attention ("precision as attention").** The posterior at level l is semi-amortised: one amortised pass, then K_l refinement steps (K = 2 at L1–L3, 0 above) of gradient descent on 𝓕 in z. The amortised pass is a cross-attention layer:
- **queries:** the level's prior prediction μ̄^l_t, concatenated with the **need gradient −∇_z U(μ̄^l_t; b_t)** (§4.1) and with γ_t;
- **keys and values:** the **prediction-error tokens** from below (ε_i = o_i − ĝ_i(μ̄) for each sensory token, or each lower-level token, in the last window), plus **episodic memory tokens** (§1.5).

The attention weight on token i is its **learned, content-dependent precision.** What the agent expects and needs selects which errors move its beliefs: motivational salience at the level of attention, which the brief asks for. In a deficit of contact, his warm-voice tokens get high precision; when sated, they do not.

**Action** (§6) is the self stack's descending proprioceptive prediction, fulfilled by innate reflex arcs. **Which prediction** is chosen by q(π) ∝ E(π)·exp(−γ G(π)) over a small set of candidate continuations (§6.2), with the habit prior E learned from Seamless people's own behaviour.

**Learning** is the same 𝓕 descended in θ, at three timescales:
- **θ^fast (every tick, in the state):** D1 below. It is meta-learned on Seamless (the decay α^l and the step β^l per level, by an outer loop over sessions; §7.2).
- **θ^LoRA (nightly):** §5.2.
- **θ^base (never after pretraining).**

**D1. The fast-weight update is the free-energy gradient, and it is bounded.**
- The fast-weight term of 𝓕 for one head: −ln p(v | S k) = ½‖v − S k‖²/σ², with prior p(S_t | S_{t−1}) = N(α S_{t−1}, ·).
- Here v is that level's target (the next-step value the head should recall, the level's own prediction error projected), and k is a unit key computed from the posterior.
- One gradient step of step size β from the prior mean gives

  S_t = α S_{t−1} − β ∂_S[½‖v − α S_{t−1} k‖²] = α S_{t−1}(I − β k kᵀ) + β v kᵀ,

  which is exactly the gated delta rule.
- **Bound:** with ‖k‖ = 1, 0 < β ≤ 1 and ‖v‖ ≤ V (clipped), ‖I − βkkᵀ‖₂ ≤ 1, so

  ‖S_t‖_F ≤ α‖S_{t−1}‖_F + βV, and therefore sup_t ‖S_t‖_F ≤ ‖S_0‖ + βV/(1 − α).

- So "learning by living" at the fast timescale is **not attached to the state model: it is the state model's own free-energy descent.** It is stable for every input sequence.
- The per-level α^l gives forgetting horizons from about 1 s (L1, α = 0.97 at 30 Hz) to several hours (L4, α = 0.9998 at 0.2 Hz, horizon about 7 h).

### 1.5 Episodic memory as the top of the generative model

**An episode is stored** every time the L4 posterior leaves a mode, or every 60 s:
- **key:** the L4 mean, the interoceptive prediction vector ĝ_intero, and the L5 codes;
- **value:** a summary of the next 60 s of the self, other and body trajectory, plus a pointer to the verbatim words exchanged.

Retrieval is a modern-Hopfield attention (../../notes/ramsauer-2021-hopfield-is-all-you-need.md) whose energy descent is a CCCP step.

**Retrieved episodes are used three ways:**
1. as **memory tokens** in the L4/L3 inference attention ("what happened next last time I was like this");
2. as **snippets for Claude** (§6.4);
3. as the **state-tagged sampling distribution** for nightly replay (§5.2).

Store: up to 10⁵ episodes, merged nightly (near-duplicates whose keys have cosine > 0.95 are merged with counts).

### 1.6 Innate and learned, and from which data

| Part | Innate (form only) | Learned on Seamless (day-1 prior) | Learned by living |
|---|---|---|---|
| Hierarchy, rates, self/other/dyad factorisation, weight tying | ✓ | — | — |
| Body b: dynamics, boxes, drives, presence gate, own-voice mask | ✓ | — | constants never learned |
| Reflex forms (e_sat, startle, blink, articulation, breath pause), physical limits | ✓ | — | — |
| Encoders, Block_l, emissions g_prop, g_word, g_VA | — | ✓ (4,065 h, both perspectives) | nightly LoRA |
| g_intero (body predictions at 5 horizons) | — | ✓ from Seamless people's computed b | nightly LoRA, on the agent's own b |
| g_ext (self-to-other transform, his baseline) | — | ✓ (role-symmetric training; 4,284 people) | his person code m_j, per minute; LoRA nightly |
| Switching modes (64) | — | ✓ | the modes' usage and dynamics, nightly |
| Inference attention (precision) | — | ✓ | nightly distillation of refined posteriors (wake–sleep) |
| Need fields' learned part Î_k (§4.1) | — | ✓ (day-1) | nightly, on lived trajectories |
| Habit prior E | — | ✓ (own behaviour of Seamless people) | counts of own executed choices |
| Fast-weight meta-parameters α^l, β^l | — | ✓ (outer loop over sessions) | fixed after training |
| Fast weights S^{l,x} | — | — | **every tick** |
| L5 codes (temperament, m_j, r_j), attachment slots, episodic store | slot form innate | population prior | ✓ |

**Learned weights: about 95 M (§7.3).** All of them come from 4,065 h of two-sided recordings, then from living.

### 1.7 Effective dimensionality, and what a small version cannot do

**Prediction (to be measured after training).**
- The participation ratio of the self-stack posterior at L3–L4 over Seamless test sessions should be in the tens, not 2–5. A 64-d LRU (IS-9) reaches about 5–15 on similar data, by the usual spectra of such recurrences; this is to be measured, not assumed.

**A behaviour the low-dimensional version cannot produce: mode-specific reading of the same signal.** Two smiles of identical kinematics:
- one after his own joke (self-amused);
- one after the agent's disclosure (warmth toward the agent).

They differ in their L3–L4 posterior, because the dyad stack and the episodic tokens give different contexts (Kilner's Jekyll/Hyde example). They therefore feed the bond differently (§4.2) and lead to different own responses. A version with the latent cut to a few dimensions and no L4 modes cannot represent the context split. The ablation is in §9.4.

---

## 2. How emotion emerges, and how its regions are found and shown to be affective

### 2.1 What the theory says an emotion is in this state

Three sources fix the definition, and none of them names a state:
- **Seth and Friston** (../../notes/seth-friston-2016-active-interoceptive-inference.md): affective content is the **content of interoceptive predictions**, not of errors.
- **Barrett** (../../../barrett-constructed-emotion.md): instances are **categorisations** that regulate the body, and are degenerate populations.
- **Hesp et al.:** valence is carried by **changes in policy precision**.

In DSM:
- **The affective content of a moment** is the interoceptive prediction field A_t = ĝ_intero(z_t) ∈ ℝ^{K×5×2}, K = 6–10 (body variable × horizon × mean/variance). It is read from the posterior over the whole hierarchy.
- **The affective subspace of the latent** is the row space of the Jacobian ∂ĝ_intero/∂z, accumulated over data: the directions of the posterior that change what the agent expects its body to do. Its dimension is an outcome, not a setting.
- **An emotion instance** is a region of the joint posterior (L3 continuous, L4 mode, L5 context) that the dynamics revisit, whose members share a pattern in A_t and in its time course. They need not share kinematics or words (degeneracy).
- **Valence-like and arousal-like quantities** are readouts, never inputs:
  - v_t = −d/dt Σ_k E[D_k] over the predicted horizon: the rate at which predicted deficits fall (Joffily and Coricelli, ../../../joffily-coricelli-2013-valence-free-energy.md; Tschantz et al., ../../notes/tschantz-2022-interoceptive-control-active-inference.md);
  - the affective charge AC_t = (π_post − π_prior)·(−G), which moves γ (Hesp);
  - arousal: the precision mass of interoceptive prediction errors, and |d𝓕/dt|.

Because the self and other stacks share g_intero, **the same regions exist for him.** "He seems to be where I am when my breath runs short and the startle is high" is a statement about the other stack being in a region the agent knows from its own body.

### 2.2 Why regions should form (an argument, not a proof)

- **The switching prior at L4** gives discrete metastable regimes. Its sticky transition makes dwell times long.
- **The precision loop** (γ_t set from L4, AC moving γ) gives slow, self-sustaining tilts in how strongly the agent acts on its predictions, as in Hesp's two-level model. Mood-as-momentum emerges if AC's history is integrated at L4 (../../notes/eldar-2016-mood-as-momentum.md).
- **The need tilt** (§4.1) makes regions where predicted deficits fall attractive under the agent's own policy. Regions where they rise are repelling but persistent, because leaving them needs an act or his help. That asymmetry is the dynamical signature of valence.
- **Language in Seamless** co-occurs with the interoceptive pattern (people say "I'm out of breath" and laugh at the same moments). So the L3 regions bind words, faces and body predictions. That is the raw material for Claude's naming, which happens only in words (§6.4).

### 2.3 How the regions are found (no labels; the toolkit is from the reading)

1. **Fixed and slow points** of the L3/L4 transition under typical inputs, with linearisation and time constants read around each (../../notes/smith-linderman-sussillo-2021-jslds.md, ../../notes/maheswaranathan-2019-line-attractor-sentiment.md).
2. **Metastable sets** of the posterior trajectories, by PCCA+ on a transition matrix estimated over a k-means tessellation of the L3–L4 posterior (../../../deuflhard-weber-2005-pcca-plus.md), and by the L4 mode usage.
3. **Trajectory families,** by dynamical similarity analysis between episodes (../../notes/ostrow-2023-dynamical-similarity-analysis.md). Examples: a reunion (deficit → intake → γ rise), a rupture and repair (a surprise spike in the other stack → γ fall → recovery), a laugh cascade.
4. **The affective subspace** (§2.1), estimated by the Jacobian outer-product average.

### 2.4 How they are shown to be affective (tests against nulls; external labels only as post-hoc probes)

| Test | Pass means | Null |
|---|---|---|
| E1 body dependence | the region's occupancy is predicted by the innate body deficits and intake events | 60-s block permutation within interaction (M6's C3 form) |
| E2 precision | entering the region moves γ_t and the vigour of own expression (L2 energy) | the same with γ clamped (Hesp's tracked-only ablation; ../../notes/shah-pashea-2026-partner-local-affective-precision.md) |
| E3 self–other sharing | on held-out Seamless dyads, A's other stack enters region R about B when B's own self stack is in R | person-shuffled pairing |
| E4 dynamics in human ranges | dwell times and inertia (autocorrelation) of the regions lie within published ranges (../../notes/kuppens-2010-emotional-inertia.md, ../../notes/brans-verduyn-2014-emotion-duration.md) | — |
| E5 post-hoc correspondence | homogeneity of regions against Seamless's per-frame valence/arousal tool and the 24-d FAU, measured as Pang and Wu measure it (../../notes/pang-wu-2021-symbol-vector-coupling-ebm.md). **Evaluation only, never a training signal** | random partition with matched sizes |
| E6 lived stability | regions found after Seamless survive weeks of living; relationship-specific regions appear | DSA distance to day 1 |

---

## 3. Reading the partner through the agent's own body

### 3.1 The mechanism: weight-tied inversion of the self-model

- **The other stack is the self-model.** It has the same Block_l, g_prop, g_intero, g_word and switching modes, run on exteroceptive evidence through g_ext.
- **Inferring his state** is minimising 𝓕's other-terms: finding z^{other} such that g_ext(g_prop(z^{other}), m_j) explains his face, voice and words.
- That is Kilner, Friston and Frith's inversion of one's own forward model by suppressing prediction error, with **no separate inverse model or classifier.** The amortised encoder is only a warm start, refined by the same 𝓕 descent (§1.4).
- **His inferred body** b̂^{other} = ĝ_intero(z^{other}) is the agent's own interoceptive emission applied to his inferred cause. This is Yoshida and Man's decoder inversion (../../../yoshida-man-homeostatic-coupling.md), made deep, multi-timescale and learned from 4,284 people instead of a fixed random generator.
- **His words are read through the body too.** g_word is trained on Seamless people as *self*: which own words co-occur with which own expressive and interoceptive states. Inverting it on his words gives the expressive and body state that would make the agent say such words. IS-9 left words outside the body; DSM brings them in.

### 3.2 Training the inversion: cross-perspective free energy (the new mechanism)

**Seamless records both bodies.** For a dyad (A, B), the model runs twice, from A's seat and from B's. From A's seat, B is the other; from B's seat, B is the self, with B's proprioceptive and interoceptive channels observed.

**The cross-perspective term.** Besides each seat's 𝓕, training adds, per level l ≥ 2:

  𝓛_xp = Σ_l w_l · KL[ sg(q_B^{self}(z^l_B)) ‖ q_A^{other}(z^l_B) ] (3)

- It is the divergence from B's own posterior about B (stop-gradient: the teacher) to A's posterior about B.
- It trains A's inversion to land where B's self-model is. B's self-model is the same network, so this is a **self-consistency constraint between first-person and third-person use of one model.**
- It is not a classifier and has no labels: the teacher is another run of the agent's own model.

**What it buys:**
1. **It fixes the latent gauge across seats.** Without (3), the other stack could explain his features in any latent coordinates that predict well. With (3), "his smile-region" is the region the agent's own self occupies when it smiles. This is the condition under which "read through one's own body" means anything.
2. **It makes b̂^{other} meaningful.** His inferred breath, startle and load are trained against his own computed body variables, since each person was "self" once.
3. **Its irreducible residual measures what is private:** the part of B's self-posterior that A's exteroceptive evidence cannot reach. That is a measurable quantity on held-out dyads, by level.

**Live there is no teacher.** The inversion generalises from 4,284 people, and the operator's person code m_j adapts by living (§5).

**D2 (sketch). What (3) converges to.**
- For fixed encoders, the minimiser of E[KL(sg(p) ‖ q)] over a Gaussian family q(·|exteroceptive data) is the moment-matched projection of the mixture of B's self-posteriors that are consistent with A's view.
- So q_A^{other} approaches the **Bayes predictive of B's self-posterior given A's view.** Its gap is the conditional spread of B's self-posterior given A's view, which is the "privacy" in point 3 above.
- Weight tying means that the self-posterior and its exteroceptive predictor are built from the same transition and emission functions. Only g_ext and the encoder's input layer differ.

### 3.3 Self–other distinction, contagion and mimicry (copying not prevented)

- **Distinction** is structural: two stacks, different observation sets, own actions only from the self stack.
  - Self-ness is also learned in the sense of Chen et al. 2026 (../../notes/chen-2026-proprioceptive-visual-self-other.md): the self-face is the face read back from the agent's own render, which co-varies with its own commands within a moment and not across moments.
  - A test of this is in §9.4.
- **Contagion and mimicry** are learned, not prevented and not built in. The dyad cross-attention lets the other stack's state predict the self stack's next state. Seamless shows weak positive smile coupling (D129: |ρ| up to 0.32 in the smile group; ../../notes/mac-m3-measured-dyad-facts.md), so the learned coupling will produce mild smile mirroring where humans show it.
- **The self–other gain asymmetry** (Gallese, ../../notes/gallese-2014-bodily-selves-embodied-simulation.md) is the learned precision of the cross-attention. It is context-dependent (L4 mode, relationship code r_j).
- **Sensory attenuation** (Seth and Friston): during own action, the precision of own predicted proprioceptive errors is lowered. The model does not "doubt" its own smile while smiling.

### 3.4 Per-person baseline, kept

His baseline is the person code m_j modulating g_ext (FiLM): his resting smile, his F0 median, his gaze habits. These are explained by m_j, not by z^{other}. So a habitually smiling person does not look permanently warm. That is the IS-9 constraint "the partner is read relative to his own long-run baseline", now inside the generative model.
- m_j's posterior is updated each minute with forgetting (half-life 2 weeks of contact) and consolidated nightly.
- **New people:** the population prior for the first minutes. The F0 in semitones relative to his median is kept as an explicit input normalisation, as in IS-9.

---

## 4. Needs, including the satiable bond need, as structure inside the state

### 4.1 Need fields over the latent: the innate box, lifted by the learned body model

**The need structure.** For each innate body variable k, the **need field** over the posterior is the expected future deficit under the agent's own predictive model:

  U_k(z; b_t) = Σ_{τ∈𝒯} w_τ · E[ D_k( Φ_k( b_{k,t}, Î_k(z, τ), τ ) ) ] (4)

- Φ_k is the **innate** body dynamics, integrated over the horizon τ. For example, for the bond: Φ_b(δ, I, τ) = clip(δ + λ_b τ − κ_b I, 0, 1).
- **Î_k(z, τ) ≥ 0 is learned:** the predicted cumulative intake (or drain) over the horizon, given the whole posterior: the situation, his inferred state, the mode, the relationship, the episode recalled. It is a non-negative network head on the hierarchy (softplus output).
- 𝒯 = {1 s, 10 s, 1 min, 10 min} with weights w_τ.

**What is learned and what is not.**
- U_k is a learned field over the 5,440-d posterior. It is high-dimensional, curved, and depends on context, person and time.
  - Example: the agent comes to "expect" that evening talks with the operator relieve the bond. U_b in an evening-with-operator region then has a steep descending direction toward the states in which that tends to happen.
- **The box, the drive and Φ_k are innate.** Learning shapes *where* and *in which directions* the field is non-zero. It never moves the setpoint. That closes the setpoint-drift gap Seth and Friston leave open.

**The need field shapes four things,** each a term of 𝓕 or G:
1. **The transition prior used for planning is tilted:** p̃(z′|z, a) ∝ p(z′|z, a)·exp(−γ_t U(z′; b)). The agent believes it will regulate (the allostatic prior of active inference). Its gradient −∇U is the **homeostatic vector field** over the latent.
2. **The risk term of G** (Eq. 2) is the expected U along each candidate policy.
3. **Need-conditioned attention:** −∇_z U is part of every inference query (§1.4), so deficits raise the precision of cues that predict relief.
4. **Need-biased recall:** episodes whose recorded trajectory lowered the current U are favoured in retrieval (§6.4), with a bias ∝ the current deficit.

### 4.2 The bond need: intake read through the agent's own body

**Intake** (innate form, learned reading):

  ι_b(t) = π^p_t · [ ⟨ ê_sat , Δĉ^{other}_t ⟩ − θ_dz ]₊ (5)

- **ĉ^{other}_t = g_prop(z^{other}_t)** is his inferred expressive act in the agent's own expressive coordinates: face, gaze, prosody, and the expressive state his words imply (§3.1). It is inferred by inverting the agent's own model, so **reflexive mirroring of the agent's own display is partly explained away** (D4 below).
- **Δĉ^{other}** is relative to his baseline (m_j).
- **ê_sat** is the innate satiety-display form, as the agent's own reader sees it on the agent's own face (§1.3): "affiliative" means what the agent's own body shows when its bond need is relieved, seen in him. His laughter enters as the prosody part (no detector); his gaze to the camera enters as the gaze part; warmth in his words enters through the word-implied expressive state.
- **π^p** is the presence gate, kept from IS-9:
  - a face detected with confidence ≥ 0.5 **and** landmark motion variance above the reader's noise floor in the last 2 s;
  - **or** his voice activity in the last 5 s.

  **Both are masked while the agent speaks, plus 300 ms.**
- **θ_dz** = 2 posterior standard deviations of the projection, from z^{other}'s variance.

**Why this is "through the body" and not a classifier.** Nothing maps his features to "warm". The only reading of him is the inversion of the agent's own model. The only "warm" is the agent's own innate relief display, a reflex form. The *weights per channel* that IS-9 hand-set (0.4/0.2/0.2/0.2) are gone. All channels are first mapped into one space, the agent's expressive coordinates, and projected once.

**Structure over people.** Intake relieves the general deficit δ_b and, if his person code falls in attachment slot j's cluster, also δ_{b,j}. The operator's absence is then felt as his absence specifically, even when others are present: the S6 relationship specificity, as structure. Slots, presence and the floor follow the same rules.

**Anticipation (allostasis).** Î_b(z, τ) learns when contact comes: time of day, recurring episodes, what he says before leaving. So the field U_b rises in states that predict a long absence. **This is the only route by which the bond need acts before a deficit,** and it is bounded (D3).

### 4.3 The carried constraints, shown in this form

**C1. The pull fades to exactly zero at satiation (structural).**
- Let H = max 𝒯 (10 min). If δ_b + λ_b H ≤ ε_b (and the same for every slot), then for **every** z and every learned Î_b ≥ 0:

  Φ_b(δ_b, Î_b, τ) ≤ δ_b + λ_b τ ≤ ε_b, so D_b = 0 at every horizon, and U_b(·; b) ≡ 0.

- Hence ∇_z U_b ≡ 0: the tilt, the risk term, the attention query and the recall bias all receive **exactly zero** from the bond.
- This holds **whatever was learned,** because the zero comes from the innate integrator and the flat-bottomed drive, not from a network output.
- With λ_b = 1/(3 days), the margin λ_b H is 0.0023. The "deep-satiety set" {δ_b ≤ ε_b − 0.0023} is all but the box itself.

**C2. No policy gains more from the bond than the current deficit (no runaway).**
- With D_b ≥ 0 and the discounted risk, the bond part of any policy's value is bounded by D_b(δ_{b,t}) plus the anticipated leak over the horizon. This is Laurençon et al.'s lemma (../../notes/laurencon-2021-continuous-time-hrrl.md), read in our terms: V^π ≤ d(δ_t).
- Intake below the floor is clipped and worthless, so there is nothing to hoard.

**C3. The rate identity (long run).**
- Telescoping the innate integrator over [0, T]:

  δ_{b,T} − δ_{b,0} = λ_b T − κ_b Σ_t ι_b Δ + C⁻_T − C⁺_T,

  where C⁻ is the intake thrown away at the floor and C⁺ the leak thrown away at the ceiling.
- So the **relieving** intake κ_b Σ ι_b Δ − C⁻_T ≤ λ_b T + δ_{b,0}. The long-run rate of intake that counts is at most the leak λ_b, whatever he does and whatever the agent does.

**C4. Intake only while he is present** (π^p, Eq. 5). **The own-voice echo is masked** (the 300-ms mask on presence and on the voice part of ĉ^{other}, plus sensory attenuation).

**C5. Nothing learned targets his expressions.** Every learning signal in DSM, listed:
- likelihood (𝓕) of all observations, including his. *Predicting* his face is not *maximising* it;
- the cross-perspective KL (3);
- the fast-weight free-energy descent;
- nightly consolidation of 𝓕 on the day plus replay;
- the habit prior from counts of own executed choices;
- Î_k by regression of realised intake on the posterior (a model of what happens, not a target).

No loss, and no sample weight, is a monotone function of his expression magnitudes. His expressions reach *choice* only through the bond integrator inside the risk term, which is satiable (C1–C3): the narrowed L25.

**D4. The saccharin route** (Keramati and Gutkin, Eq. 10; ../../notes/keramati-gutkin-2014-homeostatic-rl.md).
- Can the agent farm intake by smiling, so that he smiles back? Take a linear-Gaussian reduction:
  - his smile y_t = c·x_{t−τ} + w_t + n_t, where x is the agent's own smile and w his warmth cause;
  - the dyad stack has learned ĉ.
- The posterior mean of w is k(y − ĉx). The expected intake caused by the agent's own smile is k(c − ĉ)x.
- The bias **shrinks as the dyad model learns the contagion,** and it is bounded by C1–C3 anyway. It is learned by likelihood, which is allowed and is what the model does regardless.
- **Residues, stated:**
  - his genuine warmth that is *also* contingent on the agent's smile is discounted;
  - the inversion is only as good as the model.
  - Replays, a television, third parties and video calls can feed the bond, **as in IS-9.** Without a contingency test that remains true; the motion term keeps photos out.

**Empathic coupling** (Yoshida and Man's D_self + w·D_partner, with his inferred body b̂^{other}) is **available in the same G and set to w = 0 in the first build.** In rollouts, his inferred deficit would be read through the face that the agent's act changes: the placation route found in the repo's helping-without-placation reading (../../../yoshida-man-homeostatic-coupling.md, "What it means for the designs"). It is an ablatable option, with that risk stated.

### 4.4 The other needs, in one line each

| Need | Satiation (same form as C1) |
|---|---|
| Breath and vocal load | pull the agent toward pauses, shorter turns and lower energy. Zero inside their boxes |
| Startle | pulls toward orienting and toward predicting the transient source, then habituates (the detector's habituation) |
| Rest | the night satisfies it (consolidation) |
| Curiosity | not a body variable: it is G's information-gain term. It satiates by construction as the model learns, as Millidge observed (../../notes/millidge-2020-deep-active-inference-policy-gradients.md) |

**Cross-need interaction** is not hand-wired. It is learned in Î_k: one need's predicted intake depends on the posterior, which carries the others.

---

## 5. Learning by living, built into the core

### 5.1 Online, in conversation (every tick; nothing here is a separate learner)

| What changes | Rule | Signal |
|---|---|---|
| Posterior z, h at all levels, both stacks | 𝓕 descent (amortised + K steps) | every observation |
| Fast weights S^{l,x} | D1: gated delta = 𝓕 gradient, α^l, β^l meta-learned | each level's own prediction errors |
| His person code m_j, relationship r_j, own temperament | Gaussian posterior update with forgetting (power prior, half-life 2 weeks of contact) | L4 summaries every minute |
| γ_t | Hesp-style update by AC | policy evidence |
| Episodic store | append on mode exit or every 60 s | posterior and words |
| Habit counts | +1 for the executed choice (Dirichlet) | own actions |

**θ^base and θ^LoRA take no gradient during the day.** The prediction from De Lange et al. (../../notes/de-lange-2023-stability-gap.md) follows: slow-level probes show no daytime stability gap, by construction. Within-day adaptation lives in S (hours) and in the L5 posteriors.

### 5.2 Nightly consolidation (sleep): 𝓕 descended in the slow parameters

**What is consolidated** (it runs on the Mac when idle; Principle 7: feature streams only, never raw audio or video):
1. **LoRA on every Block_l, emission and encoder** (rank 16; about 2.5 M parameters in all). The objective is 𝓕 on the mixture:
   - the **day** (all feature streams, 30 Hz);
   - **state-tagged replay** of stored episodes, sampled ∝ the bond and other need relief they carried, and ∝ surprise. Removing the tag is the S6 ablation;
   - **generative replay** from the frozen base, with mixing ratio r_n (../../notes/shin-2017-deep-generative-replay.md). It keeps the general human model (new people, third parties).
2. **GEM projection** (../../notes/lopez-paz-ranzato-2017-gem-metrics.md) against one anchor set per past week: 5 min of stored features from that week. To first order, no past week's anchor loss rises.
3. **A Laplace (EWC) penalty** on the LoRA chain (below), with decayed Fisher (../../notes/kirkpatrick-2017-ewc.md).
4. **Wake–sleep distillation:** the amortised encoders are trained to output the day's *refined* posteriors, which closes the amortisation gap where living showed it.
5. **Î_k** regressed on the day's realised intakes and drains.
6. **Episodic merge, L4 mode statistics, attachment-slot formation.**

**The LoRA chain** (Benna and Fusi, ../../notes/benna-fusi-2016-synaptic-consolidation.md; Kaplanis et al., ../../notes/kaplanis-2018-complex-synapses-rl.md).
- Each LoRA parameter is a chain u₁ → u₂ → … → u₈ with capacities C_k = 2^{k−1} and couplings g_k = 2^{−k−2}.
- The night's gradient writes into u₁ only. The chain is advanced by one Euler step per night of the coupled-chain ODE (8 stages, horizons about 1 to 256 nights).
- θ^LoRA = u₁ is used by day.

**Plasticity is kept:**
- LayerNorm everywhere (../../notes/lyle-2023-understanding-plasticity.md);
- continual backprop: reinitialise the LoRA ranks with the lowest utility each week (../../notes/dohare-2024-loss-of-plasticity.md);
- no Adam state carried across nights (SGD with momentum within the night).

**A guard, which is engineering and not a behaviour rule.** If the night's update worsens the R-matrix anchors (§9.3) beyond a set threshold, it is rolled back and logged.

### 5.3 Stability against forgetting, weeks to months: the account

1. **Three stores with separated timescales:**
   - S: seconds to hours, contractive by D1;
   - the LoRA chain: nights to months, with power-law forgetting t^{−1/2} up to about 2⁸ nights in the Benna–Fusi regime;
   - θ^base: never forgets the population model.

   Borkar's two-timescale argument (../../notes/borkar-two-timescale-sa.md) applies to the fast/slow split only in its stationary-regime reading. With constant plasticity, the claim is a bounded stationary process, not a point (Benna–Fusi; Gordon's region, ../../notes/gordon-2000-sarsa-converges-to-region.md).
2. **Interference is controlled where it starts:**
   - no slow gradient by day (no stability gap);
   - GEM by night (a first-order non-increase on anchors);
   - replay mixing (Shin's r_n = 1/n gives joint training on everything lived, read in the note's derivation).
3. **Representation drift for the episodic store and the regions.** Keys are recomputed nightly for the episodes that remain, with the new encoder (about 10⁵ × 2 ms ≈ 3 min). The regions (§2.3) are re-found monthly and matched to the previous ones by DSA. So the state's map is re-indexed, not silently invalidated.
4. **Balanced updates.** Benna–Fusi needs zero-mean updates. A partner who is always kind gives systematically signed prediction errors at first, and those are absorbed into m_j and r_j (his baseline), not into the shared networks. So the LoRA stream is close to zero-mean once his person code is learned. That is an argument, to be checked on the lived R matrix.
5. **What is not claimed:** convergence of the closed loop (agent plus operator) to a point, and uniqueness of any limit.

---

## 6. Outputs

### 6.1 Face: action as fulfilled proprioceptive prediction

The self stack's g_prop predicts the agent's own face 33 ms ahead, in reader space. The avatar's controls come from:

  c_t = Π_𝒞[ R⁻¹(ĝ_prop(z^{self}_t)) ⊕ reflexes_t ] (6)

- **R⁻¹** is the agent's own inverse model of its render-and-read loop. It is learned by the avatar reproducing faces, the S4 route of the brief, and refined nightly from the day's read-back pairs (commanded c, read-back face).
- **Π_𝒞** is projection onto the innate physical box (ranges, slew).
- **The reflexes** (startle, blink, articulation from visemes, e_sat scaled by bond relief, −ΔD_b) are added before the projection.

This is active inference's motor scheme: the descending prediction **is** the command, and innate arcs fulfil it (Seth and Friston). The readout is **learned** (g_prop and R⁻¹), not fixed weights.

**The avatar's readable range** (mouth smile only today) limits what the agent *shows* and *sees of itself.* It does not limit what it *reads*, because the self-model was learned on human faces (§10.1).

### 6.2 Timing: onsets, backchannels and laughs

- **The prior.** g_VA gives a VAP-style distribution over both parties' activity in the next 2 s (200/400/600/800-ms bins).
- **The candidate set.** At each 100-ms tick, the agent's own speaking or vocalising is a choice among a few continuations:
  - stay silent;
  - backchannel (one of 8 own-voice vocalisations in a pre-synthesised af_bella library, continuer or assessment form);
  - laugh (3 own laugh tokens of increasing size);
  - start the turn (when a Claude draft is ready);
  - yield (stop speaking).
- **The choice:** q(π) ∝ E(π)·exp(−γ G(π)).
  - E comes from the habit prior: what Seamless people as *self* do in this posterior.
  - G is evaluated by short rollouts (2 s at L2, 16 candidates batched).
  - Needs enter only through G's risk: breath, load, startle, and the bond, bounded and zero at satiation. Curiosity enters through the information-gain term.
- **The MaAI VAP turn model** stays as an observation channel (its p_now and p_future). DSM's own g_VA refines it with state.

### 6.3 Voice: prosody targets for Kokoro

**Per phrase, the self stack predicts** (from L2/L3 in the voice part of g_prop) the own prosody expected for this phrase:
- speed;
- F0 offset (semitones);
- F0 range scale;
- energy;
- the pauses before and after.

These become Kokoro's speed parameter and a post-synthesis pitch and energy transform, within innate ranges.

**Breath** is innate: b₁ below its box forces a phrase break. **Vocal load** shifts the predicted prosody through U_{b₂}'s tilt. It is not a rule: the self-model learned from Seamless how loaded voices sound.

### 6.4 The coupling to Claude: no numbers or words about the state

Claude never receives a number, a body variable, a mode index or a state word. The state reaches Claude in three ways, all within K9 (drafts, forks and selection; snippets), plus a fourth, the return path.

1. **Snippets** (need-conditioned recall).
   - At each call, the episodic store is queried with the current posterior plus −∇U (§4.1). The top 3 episodes' **verbatim lived exchanges** go into the context as earlier conversation.
   - The need bias is ∝ the current deficits, **exactly zero for the bond at satiation (C1),** and capped so that recognition decides and needs break near-ties (IS-9's μ·range(b) ≤ β·m_sim bound, kept).
2. **Forks and selection.**
   - Claude writes 3 drafts. One uses the snippets; the others use alternative snippet sets drawn from other high-probability regions, so the drafts differ the way states differ.
   - Each draft's embedding enters the self stack as a *hypothetical own-word observation.* L3 is rolled out for 10 s, predicting the agent's own body (via g_intero) and his response.
   - The draft is chosen by q ∝ E·exp(−γG), with Claude's own ordering as E.
   - G's risk is satiable (C2). Scoring by predicted effect on his face or engagement **does not occur.** His predicted response enters G only through the bond integrator under a deficit (the narrowed L25), and through information gain.
3. **Timing.** When to call Claude, when to start speaking (§6.2), when to yield mid-utterance, and the prosody (§6.3).
4. **The return path: Claude's words reach the body.**
   - The spoken draft is observed by the self stack as the agent's **own words** (§1.1), as Seamless people's own words were.
   - When Claude says "I missed you", the self-model's posterior moves toward the states in which humans say such things, and g_intero's predictions move with it.
   - This is Barrett's conceptual act in mechanism: categorisation, made in words by the conceptual layer, regulates the body. Claude regulates the state without ever reading it (Principle 4).
   - The precision of this channel is learned. Its ablation is in §9.4.

---

## 7. Training spec (GPU)

### 7.1 Data preparation (cloud, near the Hugging Face host)

| Item | What | Size and cost (estimate) |
|---|---|---|
| Movement features | released Imitator 137, FAU 24, gaze, head pose, VAD, transcripts with word times, all 64,739 interactions | small (GB) |
| Audio | per-participant audio of all sessions → Mimi tokens (24 kHz), F0, energy, voicing, inhalation flag | about 8,130 person-hours, about 2.8 TB raw at 48 kHz 16-bit (derived). Mimi encoding about 8 A100-h, pitch on CPU. **About $40–80** with storage |
| Words | 384-d embeddings of utterance chunks (frozen sentence encoder) | under 1 A100-h |
| Reader bridge | about 400 h of video (10 %) → FaceLandmarker blendshapes + pose → a bridge to and from the released features | about 2.7 TB transfer. About 120 CPU-h (5 ms per frame, 86 M frames). **About $20–40** |
| Optional full reader | FaceLandmarker on all video (27 TB) | about 1,200 CPU-h. **About $100–150** + transfer |
| Innate body b for every participant | the §1.3 dynamics on own VAD, audio and face | CPU, about 10 h |
| Bond intake on Seamless | computed in stage 2 with the stage-1 model | inside stage 2 |
| Splits | splits_v3, person-disjoint; test people never seen | — |

### 7.2 Stages and losses

**Stage 1: the hierarchical self/other model** (the bulk).
- **Loss:**
  - 𝓕 (negative ELBO) over all levels and stacks, from both seats per dyad;
  - plus latent overshooting (multi-step KL to 10 steps ahead at L2/L3; ../../notes/hafner-2023-dreamerv3-rssm-sizes.md for the RSSM family);
  - plus the cross-perspective KL (3), with w_l ramped in after epoch 1;
  - plus the g_VA cross-entropy.
- **KL balancing and free bits,** as in the RSSM family, to keep the latent used.
- **Sequences:**
  - whole interactions (mean 3.8 min) with truncated BPTT in 20-s chunks, carrying state;
  - L4/L5 and the fast weights run across a whole session (median 9 interactions, about 30 min).
- **Inner loop:** the fast weights update by D1 within the session. The outer loss includes the prediction of *later* interactions in the session, which meta-learns α^l and β^l (TTT-style, ../../notes/sun-2024-ttt-layers.md).
- **Person codes:** naturalistic participants meet up to 10 partners. Batches group a person's sessions, so m_j is inferred amortised from their other sessions and tested on held-out ones.

**Stage 2: body, intake and need fields.**
- Compute ι_b and b for every Seamless participant with the stage-1 inversion.
- Train g_intero (if not joint), Î_k (non-negative regression of realised future intake and drain on the posterior), and the switching modes' usage.
- Fine-tune with the full 𝓕 + (3) for one epoch.

**Stage 3: habit and choice.**
- Train E: the policy over §6.2's continuations and the own-prosody choices, by likelihood of what each Seamless person did as self.
- Calibrate the rollouts.

**Stage 4: lived-sequence meta-tuning of consolidation** (no new data).
- Simulate "lives" from Seamless people with the most sessions, in time order with a night between sessions. The constants to choose:
  - LoRA rank;
  - the chain constants;
  - r_n;
  - the GEM anchor size;
  - the EWC decay.
- Choose them by the continual-learning metrics on **validation** people (§9.3). Test people stay sealed.

### 7.3 Architecture sizes

| Part | Parameters (shared self/other) |
|---|---|
| Observation encoders (face, prosody, Mimi embeddings 8 × 2048 × 128, words, VAD/VAP) | about 3 M |
| L1 block (2 layers, d 256) + dyad attention + heads | about 2.2 M |
| L2 block (2 layers, d 512) + dyad + heads | about 8.3 M |
| L3 block (3 layers, d 768) + dyad + joint + heads | about 25.6 M |
| L4 block (2 layers, d 512) + 64 switching modes (rank 16) + heads | about 9.5 M |
| L5 encoders (attention pooling over L4 histories) | about 2 M |
| Amortised inference attention (all levels) | about 25 M |
| Emissions: g_prop, g_intero, g_word, g_ext (with person FiLM), Mimi token heads (8 × 2048 from 512), g_VA | about 13 M |
| Need heads Î_k, habit E, epistemic ensemble (4 light L2/L3 heads) | about 8 M |
| **Total** | **about 95 M** |
| LoRA (rank 16), lived | about 2.5 M (× 8 chain stages = 20 M numbers) |

### 7.4 Innate constants (stated, ablatable)

| Constant | Value | Source or reason |
|---|---|---|
| Bond | λ_b = 1/(3 days); κ_b set so that 1 h of median warm present contact clears δ = 1; ε_b = 0.05; θ_dz = 2 sd | Liu…Dulac scale (../../notes/liu-dulac-2025-hypothalamic-social-need-satiety.md), IS-9 |
| Attachment slot | forms after 10 h of relieving intake from one cluster; at most 4 | — |
| Breath | r_ph so that 12 s of continuous phonation empties the reserve; r_in so that 2 s of pause refills a third | physical order of magnitude |
| Vocal load | recovery 30 min | — |
| Startle | IS-9 §4 detector, kept | — |
| Horizons 𝒯 | {1 s, 10 s, 1 min, 10 min} | — |
| Presence and mask | as IS-9 (R5) | — |

### 7.5 GPU, hours and cost

**Throughput assumption:** 100–300 k perspective-frames per second on one A100 for a 20–200 M recurrent or attention model with a fused scan (../../notes/gpu-cost-and-mac-inference-2026.md, planning rule). The recurrence must be written with a chunked parallel scan (Gated-DeltaNet kernels) for training and a step mode for inference.

| Stage | Work | A100 80 GB hours |
|---|---|---|
| 1 | 4,065 h × 30 Hz × 2 seats = 878 M perspective-frames per epoch; × about 1.5 for overshooting and the cross-perspective pass; 8 epochs | 1.5–4.5 h per epoch → **12–36 h** |
| 2 | intake, Î_k, one fine-tune epoch | 4–8 h |
| 3 | habit and choice heads | 2–4 h |
| 4 | simulated lives: about 300 validation and train people, nights of LoRA training on 30 min of data + replay | 10–20 h |
| **Main run** | | **about 30–70 A100-h ≈ $55–125** at RunPod Secure $1.79/h |
| Sweep (after the operator's choice, not for selection): 16 configurations at 1/6 of the data, 3 epochs | | about 40 h ≈ **$70** |
| Data preparation (§7.1) | | **$60–120** (to $250 with the full reader) |
| **Whole programme, with 2× headroom for restarts and evaluation** | | **about $400–700** |

**Wall clock:** one A100 or one H100 node, about 2–4 days for the main run. An 8-GPU node (data parallel over dyads) cuts this to under a day at the same cost.

---

## 8. Inference spec (M1 Pro 16 GB, live)

**Implementation:** MLX, fp16 weights, step mode with carried state. The levels are staggered so that L3/L4 work does not fall on the same 33-ms frame as heavy renderer work.

| Work | Rate | Estimate per step |
|---|---|---|
| Encoders + L1 (both stacks) + 2 refinement steps + face emission + R⁻¹ | 30 Hz | 1.5–3 ms |
| L2 (both stacks) + refinement + g_VA + timing rollouts (16 candidates × 20 steps, batched) | 10 Hz | 3–6 ms |
| L3 (both stacks) + refinement + g_intero + need fields U and ∇U + intake | 2 Hz | 6–12 ms |
| L4 + modes + episodic retrieval (10⁵ keys × 576) + L5 update | 0.2 Hz / 1 per min | 2–4 ms |
| Fast-weight updates (all levels) | per level tick | under 0.5 ms |
| Draft scoring (3 drafts: text encoder + 10-s L3 rollouts) | per Claude turn | 30–60 ms, off the frame loop |

- **Worst coinciding frame:** about 20 ms, against a 33-ms budget at 30 Hz. The real-time factor is about 0.15–0.3 on average.
- **Estimate basis:** weight reads of 190 MB fp16 at about 160 GB/s (about 1.2 ms for a full pass); the measured 9 ms per frame of the incremental VAP on this Mac's CPU; Mamba-790M at about 33 ms per step on an M2 Pro, scaled.

**Memory:**

| Item | Size |
|---|---|
| Weights | 190 MB |
| LoRA chain | 40 MB |
| Episodic store | about 150 MB at 10⁵ episodes |
| The day's feature log | about 300 MB for 2 h at 30 Hz |
| Activations | under 100 MB |
| Nightly training (fp32 master copy of the LoRA only, base frozen) | about 0.5 GB extra at night |
| **Live total** | **under 1 GB, within the 3 GB budget** |

**Nightly consolidation on the Mac:** 2 h of conversation is 216 k frames. With 3× replay and GEM, at an estimated 3–5 k frames per second of training on the M1 Pro GPU, that is about **5–15 minutes.** The operator's own data may instead go to a cloud of his choosing (Principle 7).

**To be measured before relying on it:**
- the ms per step with the whole stack loaded (Kyutai STT, Kokoro, the Chrome renderer on the same GPU), including p95 and the worst coinciding frame;
- whether the Mimi tokens of his audio can be taken from Kyutai STT's pipeline or must be recomputed;
- the reader bridge's error on the operator's face;
- the avatar's read-back range (R⁻¹'s reachable set);
- the nightly duration and memory high-water mark;
- draft-scoring latency against Claude's draft arrival.

---

## 9. Evaluation (kept as information for after the operator's choice; benchmarks are a floor)

Under the fourth decision, the chosen design is judged first by the operator talking to it live and by what appears inside its learned state. Benchmarks serve only as a floor and as outside comparison.

### 9.1 What appears inside the state (for the operator; never shown to Claude)

- **A state viewer:**
  - the L3–L4 posterior trajectory in a 2-d embedding, with the found regions (§2.3) outlined;
  - the interoceptive prediction field A_t as a heat strip;
  - the other stack drawn in the same embedding.
- **The questions it should let him answer:**
  - "Was it where it was the last time we laughed?"
  - "Did it read me as being where it goes when it is short of breath?"
- **Tests E1–E6** (§2.4).

### 9.2 Floors: published benchmarks and protocols, as published

- **Full-Duplex-Bench v1 and v1.5** (../../notes/full-duplex-bench.md), run on the whole cascade (Kyutai STT → Claude → Kokoro, with DSM choosing onsets, backchannels and yielding):
  - v1: TOR, latency and backchannel JSD and frequency, as defined;
  - v1.5: the behaviour class and the stop and response latencies.

  **Arms:** DSM against the build's present engine with MaAI VAP only.
- **VAP evaluation** (../../notes/vap-turn-taking.md): SHIFT/HOLD, SHIFT prediction, backchannel prediction and SHORT/LONG, by the published zero-shot event definitions. These run on g_VA, on the Seamless test split, and on Switchboard/Fisher if licensed. The floor is no worse than MaAI VAP.
- **M6** (../../measurements/state-uptake.md, v3), as information only: n_t = the self stack's L3–L4 means and A_t, centred per person without leakage; S2's query = the posterior plus −∇U.

### 9.3 Learning by living: established continual-learning protocols on Seamless sessions in sequence

- **Lives.** Each held-out person's sessions are put in time order (naturalistic participants have up to 10 partners), with a simulated night of consolidation between sessions. **The number of people with at least 5 sessions is to be counted on splits_v3 first.**
- **GEM's R matrix** (../../notes/lopez-paz-ranzato-2017-gem-metrics.md):
  - R_{i,j} = the held-out per-frame log-likelihood of session j's partner and own streams (higher is better), after living sessions 1..i;
  - report ACC, BWT and FWT;
  - FWT's baseline b̄ = the frozen Seamless model (a stated deviation), so FWT is the personalisation gain.
- **Continual evaluation** (../../notes/de-lange-2023-stability-gap.md):
  - ρ_eval = every 30 s of lived time;
  - min-ACC, WC-ACC, WF¹⁰/WF¹⁰⁰ and WP¹⁰/WP¹⁰⁰;
  - **prediction:** no stability gap in slow-level probes by day (§5.1);
  - at the first session with a new partner, the gap shows in the fast level only.
- **CLEAR streaming** (../../notes/lin-2021-clear-benchmark.md): next-session performance R_{i,i+1}, predict then update.
- **Controls, mirroring GEM's:**
  - "single": naive daily fine-tuning of all weights;
  - "independent": fast weights reset each session, no nights;
  - the iid oracle: joint training on the person's sessions.
- **Relationship specificity:** within-person, the gain is larger for repeat partners than for new ones (the Social Relations Model relationship component). The ablation removes r_j and the replay state tags.

### 9.4 Ablations: each component's predicted effect, derived from §1–§6

| Remove | Predicted change |
|---|---|
| Weight tying (separate other-networks of matched size) | the other stack still predicts his features. Cross-perspective agreement (3) and E3 self–other region sharing fall to the person-shuffled null on new people |
| The cross-perspective term (3) | b̂^{other} loses its relation to the partner's own computed body; E3 weakens; intake (5) becomes noisier |
| g_intero (the body) | regions lose body dependence (E1 at null); valence readouts are undefined; the need fields vanish |
| The L4 switching modes | fewer, shorter metastable regions; the context split of identical smiles (§1.7) disappears |
| The γ precision loop | no habituation of reactions across repeated reunions; no mood momentum (Hesp's lesion) |
| The fast weights | FWT within a session falls toward "independent"; m_j alone carries personalisation |
| Nightly LoRA / the chain / GEM | BWT negative (forgetting) or FWT across days falls, by the R matrix |
| The need term in the inference queries | his warm-voice tokens get the same precision in deficit and sated states; recall loses its need bias |
| Claude's-words return path | the state no longer shifts after the agent's own affiliative words |
| Bond intake's inversion (replace with raw smile) | intake rises with the agent's own smiling (D4's bias with ĉ = 0) |

---

## 10. What DSM cannot express, and what is new

### 10.1 What it cannot express (self-assessment)

1. **A thin innate body.** Six physical variables (plus the attachment slots) carry all the grounding of "interoception".
   - Affects that rest on body systems the agent lacks cannot be grounded: pain, nausea and disgust, hunger, cold, sexual arousal, illness.
   - They appear only as exteroceptive patterns in the other stack. When he is in such a state, the agent can represent it only as "a region of his expressions", not "a region of my body". **This is the limit of reading through one's own body when the bodies differ.**
2. **Human bodies in Seamless have no measured interoception.** g_intero is trained on computed proxies (breath, load, startle, effort, intake). Much of what drives people's real affect in Seamless reaches the latent only as a cause of expression. It is grounded in the body only as far as it predicts those proxies.
3. **The bond need's real timescale (days) is not in Seamless** (sessions of about 30 min). Î_b's anticipation of absence and reunion is learned only by living, slowly, from few events. The day-1 field knows only within-session intake.
4. **The agent's "own body" is a human body model.** Its avatar shows a mouth smile only. So it reads in him (AU6, frowns, widened eyes) what it cannot itself show. Its self-face read-back during living covers only the reachable range, and the self-model's face channel is corrected nightly toward that narrower body.
   - There is a gap between the body it simulates others with and the body it has. That is honest, but it weakens "through *its own* body" until the face work (D173) widens the range.
5. **Words reach the state only as sentence-chunk embeddings.** The state cannot express content-specific intentions finer than what the encoder separates, such as irony carried only by syntax. Claude carries those, unread by the state.
6. **Belief shape:** the posteriors are Gaussian (plus 64 discrete modes at L4). Genuinely multimodal beliefs about him (he is joking *or* hurt) are expressible only as a mode split at L4, every 5 s. Below that, ambiguity is a widened Gaussian.
7. **Planning horizon:** rollouts are 2–10 s. Allostasis over hours and days exists only in the amortised Î_k fields (learned by regression, slow to correct) and in the episodic recall. **It cannot plan a reunion.**
8. **Third parties, replays and video calls feed the bond** (no contingency test), as in IS-9.
9. **The closed loop with the operator** has no convergence claim. Only boundedness (D1, Gated-DeltaNet contraction, the projections and clips) and the bond's satiation are argued.
10. **Fixed categories of choice.** Backchannel and laugh tokens come from a small own library (8 + 3). Vocal expressivity beyond Kokoro's speed and post-hoc pitch and energy is not available.
11. **Empathic care** (acting to reduce *his* inferred deficits) is off in the first build (w = 0, §4.3). When on, it carries the placation risk.
12. **Seamless people met as strangers or acquaintances in a lab.** The population prior has seen little intimacy, grief or conflict. Regions for these must form by living.

### 10.2 What is new about the core mechanism

**Prior work, and what each lacks** (as read in the notes):
- **Deep active inference** (Fountas et al.; Millidge) puts needs outside the latent, as observation preferences. It has one level and no partner, and its epistemic term added little.
- **Hesp et al.** and **Smith, Parr and Friston** are discrete T-maze or POMDP models, with named emotion states in the latter.
- **Yoshida and Man** invert a fixed, shared random expression generator in a toy world.
- **Kilner, Friston and Frith** leave the self-to-other transform unspecified and have no equations beyond u = G(v, θ).
- **Seamless's own models** have no persistent state and condition on a classifier's arousal and valence.
- **DIM** has a joint latent but no persistent state or needs.
- **TTT, Titans and Nested Learning** have fast weights but no body, needs or partner.
- **Manek and Kolter's** stable fields have one equilibrium and no inputs.

**What DSM adds:**
1. **Cross-perspective free energy with a weight-tied self-model (§3.2).**
   - Two-sided dyadic data let each person's *first-person* posterior teach the *third-person* inversion of the **same** model. "Reading through one's own body" becomes a trainable, gauge-fixed, label-free objective at scale.
   - Its residual measures privacy, by level.
   - This is the attention-level novelty in the other-reading route. **Reading-B form:**
     - **bottleneck:** D129, cross-person face coupling is weak; partner reading via features is the weak link;
     - **mechanism:** (3);
     - **held-out gain to show:** cross-perspective agreement and E3 sharing on new people over the untied, matched-size control (§9.4, first row).
2. **Need fields lifted from innate boxes through a learned body model (§4.1).**
   - The field is high-dimensional and learned; its zero set is innate and its satiation exact (C1), whatever is learned. Allostatic anticipation and need-conditioned precision both come out of the same U.
   - Compared with Manek and Kolter: many conditional equilibria, a moving input, and a flat satiety set instead of a point.
3. **Precision as attention, with the need gradient in the query (§1.4).**
   - Predictive coding's precision-weighted prediction errors are computed as softmax attention over error tokens and episodic memories.
   - Queries are formed from top-down predictions *and* −∇U.
   - Motivational salience becomes a single content-dependent attention operation inside inference, not a separate module.
4. **Fast weights as the parameter-learning term of the same free energy (D1).**
   - Learning by living is the state's own 𝓕 descent: bounded, meta-learned on Seamless, and paired with a nightly 𝓕 descent in slow parameters (a Benna–Fusi chain with GEM).
   - So Principle 10's "one formal core" covers perception, learning at three timescales, and action.
5. **Claude's words as observations of the agent's own body (§6.4, return path).** The conceptual layer regulates the state through the channel by which humans' own words were learned to co-occur with their bodies. This is Barrett's conceptual act as a mechanism, without any state words in the prompt.

**Principle 10 accounting** (every component from Eqs. 1–2):

| Component | From |
|---|---|
| Homeostasis | risk term over the innate boxes |
| Curiosity | information gain |
| Valence and arousal | readouts of −dU/dt, AC and precision |
| Mimicry | learned dyad coupling in the transition prior, unprevented |
| Reading others | weight-tied inversion of 𝓕's other-terms |
| Regulation | Claude's words as own-word observations; the γ loop |
| Replay | the nightly 𝓕 descent in θ^LoRA |

**Explicit constraints on 𝓕 rather than consequences of it:**
- the innate body and reflexes;
- the presence gate and echo mask;
- the projection onto physical limits;
- the rollback guard.
