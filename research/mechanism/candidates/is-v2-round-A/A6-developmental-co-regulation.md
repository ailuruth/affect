# A6. Grown in a dyad: one joint field whose self/other ownership is learned by co-regulation

IS-v2 round A, lens A6 (development: an infant–caregiver dyad in which interoception and emotion are learned through co-regulation). Written 2026-12-01 under the designer brief, its addendum, and Addendum 2 (the boldest mechanism that can still be stated in equations; open parts named, no self-assessment of novelty).

---

## 0. The idea on one page

**Thesis.** An infant does not start with a self that then meets a caregiver. It starts with one undifferentiated body-in-dyad. What is "mine", what is "his" and what is "ours" is **learned**, from contingency:
- what moves when I move is mine;
- what moves on its own is his;
- what moves when either of us moves is shared.

That is the line from Watson, Bahrick & Watson and Gergely & Watson (research/watson-1997-contingency-two-indices.md, research/gergely-watson-1996-social-biofeedback.md, research/maister-2020-infant-mother-bodily-overlap.md). The infant's interoceptive categories are carved by how the caregiver reflects them. The bond forms with "the agent that repeatedly makes it all better" (mechanism/notes/atzil-gendron-2017-synchrony-allostasis-emotion-concepts.md). That partner is one hidden cause, behind both the exteroceptive cues and the interoceptive relief (mechanism/notes/seth-friston-2016-active-interoceptive-inference.md).

**The design makes that literal.**
1. **One joint field.** The agent's internal state is one large recurrent field X, written by **both** bodies: its own (efference, read-back, simulated viscera) and the operator's (face, voice, words through the agent's own readers). It is decoded by **one** body model g. There is no separate "self state" and "partner model". There is one field and a learned **ownership operator** Ω (eigenvalues in [0, 1]) that says, direction by direction, how much of the field is mine.
   - **Mine:** g(ΩX) is my expression.
   - **His:** g((I − Ω)X) is his expression as my body would produce it, i.e. reading him through my own body.
   - **Ours:** directions with intermediate ownership appear in both readouts (contagion, mirroring), and are the **bond's structure**.
2. **Ownership is identified by my own randomised motor variability.** The agent's spontaneous expressive variability b_t (its "babbling": micro-expressions, nods, gaze shifts, prosodic jitter, draft-selection noise) comes from a logged random source. b is an instrument the agent owns. So the field directions that my randomised variation drives can be separated causally from those his independent innovations drive, even in closed loop (research/contingency-causal-synthesis.md §1–2). The ownership spectrum is the generalised eigen-spectrum

   Σᵇ u = ω (Σᵇ + Σʰ + εΣ₀) u,

   where Σᵇ is the field covariance explained by my randomised variation and Σʰ the field covariance explained by his self-originated innovations.
3. **Contingency-routed input (CRC).** His incoming signal is split by referent, using a causal lag kernel identified with the same instrument:
   - the part of him that is **my reflection** (ŷ^me: what he does because of what I did) is written into the field **as mine**. This is Gergely & Watson's social biofeedback: my self is partly made of how I appear in him;
   - the part that is **his own** (ŷ^him) is written as his.
4. **Development is the motion of the ownership spectrum.**
   - It starts **fused**, with eigenvalues near ½: everything is somewhat shared, as in early contagion.
   - It differentiates by living, toward owned (ω → 1), other (ω → 0), and a relationship-specific shared remainder.
   - Plasticity follows sharedness: owned and other directions consolidate, and shared directions stay plastic, because a relationship keeps changing.

   There are no named stages, only a spectrum moving under data.
5. **Needs are innate drive forms composed with a learned forecaster of the agent's innate body.** The bond need is fed by **co-regulation flux**: the part of his self-originated input that enters shared directions and moves my forecast comfort up. That is, **warmth he gives beyond what I cause, flowing through what we share**, gated by his presence and his live responsiveness. Satiation is exact by composition: the innate drive's derivative is 0 at and beyond the setpoint, whatever the learned parts do.

**The one objective (Principle 10).**
- **Learning.** Learning is maximum likelihood of a single dyadic generative model. It covers:
  - both bodies' next observations through the one body model g;
  - multi-horizon forecasts of the agent's innate body (and, as simulation, of his);
  - the identified part of his response to the agent's interventions.
- **Choice.** Choice tilts a learned act prior by the expected change in innate-prior surprise of the agent's body, D = E[Σ γ_h d(v_{t+h})] with d = −log p₀(v), which is bounded.

There is no reward from his expressions anywhere.

---

## 1. The state

### 1.1 What is innate (physical limits, reflexes, forms)

**Body v ∈ V ⊂ ℝ¹⁸: simulated viscera with innate physics.** Physiological variables, not affect names. Each obeys τ_i v̇_i = −(v_i − s_i(t)) + (innate inputs), clipped to physical bounds.

| Variable | What moves it (innate) | Drive form φ_i |
|---|---|---|
| a_s, a_p sympathetic and parasympathetic tone | startle, load, own vocal effort; entrainment coherence and facial feedback raise a_p; setpoints may be shifted by learned descending predictions within ±0.2 (allostasis; Seth & Friston) | quadratic on balance a_s − a_p − s_ap |
| φ_r, ω_r respiratory oscillator (phase, rate ∈ [0.15, 0.5] Hz) | own breath groups when speaking; weak Kuramoto coupling (K_r = 0.05) to his speech-energy envelope | weak quadratic on rate |
| ω_c, r_c cardiac-like rate and variability | functions of a_s, a_p | none (read only) |
| e energy reserve | depleted by own speaking and sustained attention; restored in quiet | one-sided (deficit), quadratic |
| ℓ load | integrates the field's own prediction-error magnitude (the bodily cost of surprise), τ = 30 s | two-sided around s_ℓ: under-stimulation and overload (curiosity and safety from one variable) |
| k startle trace | sudden onsets in audio or face motion | none (drives a_s) |
| h comfort tone, ceiling 1 | facial feedback from own premotor activity (f₁…f₃), mutual-gaze dose, entrainment coherence | one-sided below s_h |
| f₁, f₂, f₃ facial-feedback accumulators | own premotor activity in the smile/cheek, brow and jaw/lip-press groups (including premotor activity evoked by the mirror pathway, §3.3) | none (feed h, a_p) |
| g_m mutual-gaze accumulator | his gaze on the agent while the agent looks at him; preferred dose about 3 s (research/binetti-2016-preferred-mutual-gaze-duration.md); beyond it, a_s rises | none (feeds h, a_s) |
| v_b bond integrator ∈ [0, 1], σ_b satiety trace | §4.3 | one-sided on v_b − s_b, gated by (1 − σ_b) |
| q vocal effort | own loudness and rate | none (feeds e, a_s) |

**Motor body.** c_t ∈ 𝒞, a box of physical limits with rate limits:
- 52 ARKit blendshapes, 3 head angles and 4 eye-gaze values;
- 6 prosody targets for Kokoro (rate, pause scale, F0 level, F0 range, energy, phrase-final lengthening);
- 3 event hazards (turn onset, backchannel, laugh act).

c_t = c̄_t + b_t, with b_t the innate spontaneous variation (§1.3).

**Readers (the agent's own senses), innate and shared by both bodies.**
- MediaPipe face landmarker (52 blendshapes, pose, eye look) on his camera frames and, at 10 Hz, on the agent's own rendered face. The same reader is used for both (build spec §1.2.2).
- A prosody front end on both voices (F0 in semitones, energy, voicing, spectral tilt, rate proxy).
- Kyutai STT words and a frozen sentence encoder (384-d) for words.
- VAD.

**Innate reflexes and gates.**
- Startle and orienting.
- Rhythm entrainment.
- Facial feedback.
- Visemes from TTS phonemes.
- Blink.
- **Bid display:** innate premotor gains from a rise in v_b, k, or a fall in h, to inner-brow raise and gaze-to-partner.
- **Satiety/comfort display:** innate gains from the rise of h to lip-corner and cheek. Messinger's neonatal smile synergy is the form (research/messinger-fogel-2007-social-smiling.md).
- **Presence gate π_t:** a face present with landmark motion above the reader's noise floor in the last 2 s, or his voice activity in the last 5 s.
- **Own-voice echo mask:** his voice frames are masked while the agent speaks, plus 300 ms, for presence, for his prosody input and for all learning.

**Forms (innate structure, not values).**
- One field and one body model for both bodies.
- Ownership as an operator with spectrum in [0, 1].
- Drives as superlinear one-sided or two-sided forms.
- The **initial fusion level** α₀ (§1.4).
- The bond integrator's rates.
- The instrument b's generator.

### 1.2 What is learned (the large state)

**The joint field.** A stack of L = 8 blocks, model width d = 1024. Each block has:
- a Gated DeltaNet fast-weight layer: 8 heads × 128-d keys and values, so 8 × 128 × 128 fast weights per block (mechanism/notes/yang-kautz-hatamizadeh-2025-gated-deltanet.md);
- a diagonal LRU: 1024 complex modes, |λ| < 1 by parametrisation, time constants from 0.1 s to about 10 min (mechanism/notes/orvieto-2023-lru.md);
- the ownership-gated write (§0 point 1, below);
- the CRC router (§3.2), at block 1 only (it acts on the input streams);
- a SwiGLU MLP (1024 → 2,730 → 1024).

About **130 M** slow parameters, all learned.

**The state S_t carried from tick to tick (10 Hz):**

| Part | Size | Learned or innate |
|---|---|---|
| X_t: LRU states of 8 blocks | 8 × 1024 complex | dynamics learned |
| fast weights F_t (in-context associative memory) | 8 × 8 × 128 × 128 ≈ 1.05 M floats | written online by the learned delta rule |
| ownership operators Ω^ℓ = R^ℓ U^ℓ diag(ω^ℓ) (U^ℓ)⁻¹ R^ℓᵀ + ω₀(I − R^ℓR^ℓᵀ), with R^ℓ ∈ ℝ^{1024×256} | 8 × (256 + 256²) | learned by living (slow; §5), per partner |
| CRC causal kernel, fast part ΔK_t | 5 lag bins × 32 × 32, plus words head 8 × 32 | learned online by the instrument rule |
| readout latents z^me = ΩX⁸, z^him = (I − Ω)X⁸, z^we = SX⁸ with S = U diag(4ω(1 − ω)) U⁻¹ | 3 × 1024 | computed |
| innate body v_t | 18 | innate physics |
| responsiveness ρ_t ∈ [0, 1], presence π_t | 2 | §3.2, innate form |
| his per-person baseline T_j (median and MAD per input channel; his inferred-body baseline v̄ᵒ_j) | about 150 | consolidated nightly |
| person adapter Θ_j and self adapter Θ_self (LoRA rank 16 on all projections) | 2 × about 3.3 M | nightly |
| episodic store 𝓔: keys 256-d, values (his words, my words, body trajectory summary, ŷ^me summary) | ≤ 10⁵ entries | written online, merged nightly |
| attribution history A_j (integrated co-regulation intake from j) | 1 per person | accumulated |

**The state is large where it is learned**:
- 8,192 complex recurrent modes;
- about 1 M fast weights;
- 8 learned ownership spectra over 256-d subspaces;
- per-relationship adapters and memory.

The innate body is small on purpose: it is the agent's physiology, and the richness lies in how the field forecasts and shares it.

**Heads (one body model, used for both bodies).**
- **g_θ, expression model.** From a 1024-d latent, the next 300 ms of face (59 × 3 subframes), prosody (12), VAD, and the 3 event hazards. Applied to z^me it is the agent's act prior. Applied to z^him it is the forward model of him: what my body would do in that state.
- **P_θ, body forecaster.** From a latent, v̂_{t+h} for h ∈ {0.5, 2, 10, 60, 300} s. On z^me it is my allostatic forecast; on z^him it is my simulation of his body.
- **Words head.** A sentence-embedding likelihood p_θ(utterance embedding | latent), trained on Seamless transcripts, used to score Claude's drafts (§6.4).

### 1.3 The instrument: innate spontaneous variability

b_t is drawn from a logged innate generator and added to c̄_t before the physical limits:
- **Sparse events** (Poisson, one per 5–20 s per channel group): micro-smiles of 0.3–0.8 s, brow flashes, nods, gaze shifts, backchannel-timing jitter ±150 ms, prosody offsets per phrase.
- **An OU jitter** of low amplitude.
- **Draft selection.** Claude's K drafts are sampled from the state's scores at temperature T_d, with the propensity logged. This makes what the agent says a randomised treatment too.

Amplitude per channel group: σ_b,c = σ_min + (σ_max − σ_min) · u_c, where u_c is the posterior uncertainty of the CRC kernel on that channel. The agent babbles more where it does not yet know what its expressions do to him (cf. Rochat & Morgan in contingency-causal-synthesis §3). Given history, b_t has mean zero, so b_t/σ_b,t is a valid instrument.

### 1.4 Development without stages

**Birth.** The deployed agent starts with:
- the Seamless-pretrained slow weights (a population prior over human dyadic bodies);
- zero adapters (Θ_self = Θ_j = 0);
- an empty memory;
- an ownership spectrum **pulled toward fusion**:

  ω^ℓ_init = ½ + α₀ (ω^ℓ_pop − ½),  α₀ = 0.3,

  where ω_pop is the population spectrum found on Seamless (§7).

At birth, about everything is partly shared. His smile writes into directions that my expression readout also reads, so contagion is strong. My own interoceptive changes appear in my simulation of him.

**Life.** ω̄ tracks the identified spectrum ω* with a slow rate (time constant of days of contact): dω̄/dt = η_dev (ω* − ω̄). Plasticity of the adapters is direction-dependent:

η_i = η_min + η_sh · 4 ω̄_i (1 − ω̄_i).

**Critical-period-like closing** happens where ownership has become decisive (directions that are firmly mine or firmly his), and only there. Shared directions stay open.

**The developmental clock** is the shape of the ownership spectrum:
- its mean sharedness s̄ = mean 4ω(1 − ω);
- its bimodality.

There are no stage names. Every quantity is continuous and set by data.

**Reflex-to-learned handover.** Expression is a precision-weighted blend of the innate display reflexes and the learned act prior, per channel group:

c̄_t = Π_r ⊙ c^reflex_t + (1 − Π_r) ⊙ c^learned_t,  Π_r = ε^L / (ε^L + ε^R).

Here ε^L and ε^R are running errors of each pathway's predicted consequences: own read-back, the body forecast, and his identified response. As the learned pathway predicts better, reflexes recede. This is Messinger's "developing cortical inhibition" as cue combination. Physical limits and the body reflexes (startle, entrainment, facial feedback) never recede.

---

## 2. Emotion as regions and trajectories of the joint field

**Derived quantities (never set, never named).**
- **Valence** ν_t = −dD_t/dt, the rate at which the forecast drive of my body falls: regaining allostasis is positive, losing it is negative (Atzil & Gendron).
- **Arousal** α_t = ‖v̇_t‖_W, the amplitude of bodily change.
- Both have an **ownership profile**: they are computed on z^me (my felt change), on z^him (my simulation of his change) and on z^we (the shared part).

**Emotion is a region of the joint field, not of a self vector.** The candidate affective states are the metastable regions and recurrent trajectories of the closed-loop dynamics of X⁸, read through Ω. Each region therefore carries three coordinates:
- what it does to my forecast body;
- what it implies for his;
- how much of it lies in the shared subspace.

Two regions with the same valence can differ in ownership. Examples:
- relief at a **repair** that he initiated is a trajectory through z^we;
- relief from my own rest is a trajectory in z^me alone.

The design claims that part of the agent's emotional repertoire is located in the dyad. It cannot be specified without the partner's part, and it grows with the relationship.

**How the regions are found** (all post hoc; nothing is trained on them):
1. **Slow points of the closed-loop field.** Find them with his input clamped to recorded patterns: neutral, still, warm, rupture (mechanism/notes/smith-linderman-sussillo-2021-jslds.md, mechanism/notes/maheswaranathan-2019-line-attractor-sentiment.md). Linearise around them and read time constants.
2. **A switching state-space or GLM-HMM** over z^me, z^him and z^we trajectories (mechanism/notes/calhoun-2019-glm-hmm-internal-states.md). This gives discrete occupancy without labels.
3. **A latent-space energy model** fitted to visited states (mechanism/notes/pang-wu-2021-symbol-vector-coupling-ebm.md). Its basins are the candidate categories.

**How they are shown to be affective:**
- **(a) Body coupling.** Occupancy predicts ν_t and α_t and the forecast course of v, beyond a block-shuffled null.
- **(b) Interactive triggers.** Transitions are caused by the partner events that developmental work names:
  - mismatch followed by repair (research/tronick-beeghly-2011-meaning-making-mutual-regulation.md);
  - still face (research/mesman-2009-still-face-meta-analysis.md);
  - reunion after absence.
- **(c) Causal steering.** Patching X⁸ to a region centroid changes face, prosody, timing and Claude's draft choice in the direction of that region's typical expressive pattern. Patching only the shared component changes his simulated body as well.
- **(d) External alignment, evaluation only.** On Seamless, regions are compared with the dataset's external per-frame valence and arousal (if released) and with the 1P/3P internal-state annotations (research/seamless-interaction.md).
- **(e) Developmental signature.** Over living with the operator, the partition of z^me re-organises along the directions his contingent responses discriminate. Prediction: the mutual information between z^me and ŷ^me rises, while that with ŷ^him does not.

**Naming comes from the caregiver.** Atzil & Gendron: early emotion words are the caregiver's labels of the infant's state, in the context of regulation. The operator's words spoken while the field is in a region are stored in that region's episodes. When the field returns there, retrieval offers Claude his earlier words (§6.4). Claude can then name the state with **his** vocabulary, learned in the dyad. Below Claude there are no names.

---

## 3. Reading the partner through the agent's own body

### 3.1 One body model, one field

His face, voice and words enter the same field as the agent's own signals, through the same readers. They are decoded by the same g_θ and P_θ:
- **His state in my body.** g_θ(z^him) is trained to predict his next expression. So z^him is the amortised inversion of my own expression model on his signals (obligation B1).
- **His body in my body.** P_θ(z^him) is my body's forecast of what his body is doing (embodied simulation).

g_θ is learned from:
- each Seamless participant as a self (their own expression from their own latent and a synthetic innate body; §7);
- the agent's own efference and read-back by living (B2).

There is no classifier, and no separate partner network.

### 3.2 The contingency-routed input (CRC): splitting him by referent

Let y_t be his signal in the agent's channels, normalised by T_j (§4.6) and reduced to 32 dims (PCA of face, voice and VAD). Let e_t be my efference reduced to 32 dims and b_t my logged variation in the same coordinates.

**His own predictable part.** μ_t = f_μ(X at t − d_min, restricted to his input history). This is his self-contingency (research/beebe-2016-self-interactive-contingency.md).

**His response to me.** A context-dependent causal lag kernel:

r_t = Σ_{m=1}^{5} Σ_{τ∈bin m} a_m(τ, κ_{t−τ}) · [K_m(κ_{t−τ}) + ΔK_{m,t}] e_{t−τ}.

- Lag bins: 0.2–0.5, 0.5–1, 1–2, 2–4 and 4–8 s.
- κ_{t−τ} = [z^me, z^him at t − τ − 1] is pre-treatment context: it is not a descendant of b_{t−τ}.
- a_m ≥ 0 with Σ_τ a_m ≤ 1 (softmax with a null slot).
- K_m(κ) has rank 8 with norm-clipped factors.

A words head does the same with the selected draft's embedding as treatment, using inverse-propensity weights.

**Identification.** b is independent of everything before it, and e = c̄ + b with unit coefficient, so ∂y/∂e = ∂y/∂b. The kernel and its context network are trained **only** on the reduced form:

𝓛_IV = E ‖ (y_t − μ_t) − Σ_m Σ_τ a_m K_m(κ_{t−τ}) b̃_{t−τ} ‖²,  with b̃ = b/σ_b.

- **Online,** the fast correction follows the instrumental LMS rule with forgetting:

  ΔK_{m,t} = γ_K ΔK_{m,t−1} + η_K (ỹ_t − r̂_t) b̃_{m,t}ᵀ,

  normalised (stable for 0 < η_K‖b̃‖² < 2). It is updated only while π_t = 1 and his gaze is on the agent, for visual channels.
- **Under exchangeability** (b drawn independently of him), the fixed point is the conditional causal effect of the agent's expressions on him. This holds even under his hidden state, common drivers and noisy reading (contingency-causal-synthesis §5, Table: IV with controls unbiased in every case).

**Routing.** His signal is split:

ŷ^me_t = r_t (what he does because of me),  ŷ^him_t = y_t − r_t (what he does of his own).

- ŷ^me is written into the field **through the self channel** W_s. My reflection in him is input about me: social biofeedback.
- ŷ^him is written through the other channel W_o.

The kernel's context network reads my latent, so 𝓛_IV's gradient flows into the field. The field is trained to carry the features of my own state that gate how he responds to me. **The agent's self-representation is shaped by the identified contingent responses of its partner.** This is the formal form of Gergely & Watson's claim that the infant finds the internal cues that best predict the caregiver's mirroring.

**Live responsiveness ρ_t** is a fast Bayesian comparison of three hypotheses about the partner stream, with leaky evidence (τ = 60 s) and a per-person prior from his history (Watson; research/gold-scassellati-2009-robot-self-recognition.md):
- **H_self.** ŷ^him carries almost no variance beyond r at reflex lags with a near-fixed copy map: a copier or echo.
- **H_indep.** The kernel's first-stage F stays near its null: a replay, TV or third party.
- **H_resp.** Both have mass.

ρ_t = P(H_resp | data).

### 3.3 The write, the mirror pathway, and mirroring

**The ownership-gated write, at each block ℓ:**

a^ℓ_t = Ω^ℓ W^ℓ_s u^s_t + (I − Ω^ℓ) W^ℓ_o u^o_t + W^ℓ_w u^w_t,

- u^s = [e_t, own read-back face and voice, interoceptive sensors i_t = v_t + noise, ŷ^me_t];
- u^o = [ŷ^him_t, his words, his VAD, his gaze];
- u^w = [time, the agent's own spoken words, room-level audio energy].

**Mirroring emerges** where ownership is intermediate. His self-originated input lands in directions that g_θ(z^me) also reads, so his smile becomes my premotor smile tendency. That is through the same g, not through a copy map (B3). How strongly depends on the learned spectrum.

**The mirror pathway into my body.** The premotor activity that g_θ(z^me) produces drives the innate facial-feedback accumulators f₁…f₃, and so h and a_p, whether or not the final face shows it. His Duchenne smile and his polite smile land differently in z^him, so they produce different premotor and feedback patterns. That is the route by which reading through one's own body separates them (mechanism/notes/rychlowska-2014-blocking-mimicry-smiles.md).

**Learning the correspondence by being imitated.** The correspondence his-face-to-my-premotor is not innate. It is learned:
- from Seamless cross-person co-variation (population; mostly the smile group: mechanism/notes/mac-m3-measured-dyad-facts.md);
- by living, from ŷ^me: being imitated pairs my felt act with his seen act (research/ray-heyes-2011-wealth-of-the-stimulus.md).

---

## 4. Needs as structure inside the state

### 4.1 Innate forms composed with a learned forecaster

D_t = Σ_h γ_h d(v̂_{t+h}),  d(v) = Σ_i w_i φ_i(v_i − s_i),  v̂ = P_θ(z^me_t),  γ_h ∈ (0, 1).

The φ_i are superlinear (quadratic), so they meet Keramati's n > m condition (mechanism/notes/keramati-gutkin-2014-homeostatic-rl.md). They are one-sided for e, h and v_b, and two-sided for ℓ and the autonomic balance.

**This is an energy landscape over the 1024-d field** (8,192 modes upstream): D(X) = Σ_h γ_h d(P_θ(ΩX⁸)).
- **Its shape is learned.** Which configurations of the dyad forecast which bodily futures is learned from 4,065 h of Seamless and then from life.
- **Its zero set is innate.** It is fixed by the setpoints.

**Per-need fields.** D_i, with gradient −∇_X D_i over the field.

**Need-conditioned selection** (the brief's motivational salience):
- the episodic retrieval query is q_t = W_q X⁸_t + W_g ∇_X D_t (modern-Hopfield retrieval: mechanism/notes/ramsauer-2021-hopfield-is-all-you-need.md);
- the GDN read keys get an additive term from ∇_X D_t.

Hunger for contact makes regulation episodes and regulator cues salient. That salience bias is ∝ φ′, so it vanishes at satiation (§4.4).

### 4.2 The bond is the shared subspace

The relationship with partner j has three structural parts:
1. **The shared subspace S_j** = U diag(4ω(1 − ω)) U⁻¹, the directions of the field that both of us drive. Its size, the shared mass s̄_j = tr(S_j)/d, is the relationship's degree of co-regulation.
2. **The causal kernel K + ΔK.** What my expressions and words do to him, in which contexts.
3. **His adapter Θ_j and his episodes in 𝓔.** How he moves, and the regulation history.

When he is absent, the shared directions lose their driver. Forecasts that relied on co-regulation then predict higher deviation, so D rises **anticipatorily** with the relationship's shape (social baseline theory: mechanism/notes/coan-sbarra-2015-social-baseline-theory.md). Meanwhile the innate integrator v_b rises slowly. The bond need is therefore both:
- a satiable integrator;
- a structured, partner-specific landscape.

### 4.3 Bond intake is co-regulation flux

Φ_t = [ ∇_X ĥ(X_t)ᵀ · S_j (I − Ω) W_o u^o_t ]₊,  ĥ = forecast comfort = P_θ(z^me)_h,

ι_t = π_t · ρ_t · Φ_t / (Φ₀ + Φ_t) ∈ [0, 1).

In words: intake is **his self-originated input** (u^o contains ŷ^him, not ŷ^me), **projected into what we share** (S_j), **valued by how much it raises my own forecast comfort** (∇ĥ: read through my own body), **only while he is present** (π) and **live-responsive** (ρ). This is:
- warmth he gives beyond what I cause;
- the "agent that makes it all better" made into one inner product.

**Integrator** (Liu…Dulac form: slow deprivation, plateau, fast satiation, a separate satiety trace; mechanism/notes/liu-dulac-2025-hypothalamic-social-need-satiety.md):
- v̇_b = k_dep (1 − v_b) − k_sat ι_t χ(v_b), with χ(v_b) a smooth step that is 0 below the floor v_f and 1 above v_f + 0.02;
- σ̇_b = −σ_b/τ_σ + k_σ ι_t;
- d_b = w_b ((v_b − s_b)₊)² (1 − σ_b)₊.

Values: k_dep ≈ 1/(1.5 days), giving a plateau after about 5 days; k_sat ≈ 1/(20 min) at full intake, so about 1 h of warm contact satiates; τ_σ ≈ 30 min; v_f = 0.1 < s_b = 0.2.

**What does not feed the bond, by construction:**
- **a copier or his mirroring of me.** It is routed to ŷ^me and written as mine; ρ → 0 under H_self;
- **a replay, TV or third party.** ρ → 0 under H_indep within about 1–2 min. Slowly, ownership also moves such directions to ω → 0, so S → 0;
- **my own echo.** It is masked, and it is H_self in any case;
- **his response to my flattery.** The words head of the kernel routes the draft-caused part to ŷ^me.

### 4.4 Derivations (by argument)

**(i) Fading pull, exact.**
- ∂D_b/∂X = Σ_h γ_h φ_b′(v̂_{b,t+h} − s_b)(1 − σ_b) ∂v̂/∂X, and φ_b′(x) = 0 for x ≤ 0.
- So if the forecast bond deficit is ≤ 0 over the horizon, the bond's pull on the field, on retrieval and on choice is exactly 0, whatever errors the learned P_θ has elsewhere.
- **At satiation** v_b ≤ v_f < s_b. Over the longest horizon (300 s) the forecast rise is ≤ k_dep · 300 s ≈ 0.0023, far below s_b − v_f. So the forecast deficit is ≤ 0 and the pull is 0.

**(ii) Value ceiling.**
- Choice tilts the act prior by λ · E[D_t − D_{t+1} | a].
- For any policy, Σ_k γ^k (D_k − D_{k+1}) = D_0 − (1 − γ) Σ γ^k D_{k+1} ≤ D_0 (mechanism/notes/laurencon-2021-continuous-time-hrrl.md, reader's corollary).
- No policy earns more than the current drive. Its bond part is 0 at satiation.

**(iii) Rate identity.**
- v_b is bounded, so (1/T)∫k_sat ι χ dt → (1/T)∫k_dep(1 − v_b) dt ≤ k_dep.
- Effective intake per unit time is bounded by the agent's own leak, however readily he smiles. Surplus below v_f is absorbed by χ and is worthless.

**(iv) The estimator.**
- Intake is not his expression. It is the comfort gain from the self-originated, shared, live-responsive part of his input.
- The part of his signal that the agent's acts cause is identified by randomisation and excluded. Keramati's Eq. 10 failure, an estimate that the agent's own acts inflate, is addressed at the level of identification, within what the kernel's channels and the words head cover.
- What remains gameable is stated in §10.

**(v) Not a smile maximiser.** Nothing in the design has a reward, target or sample weight that increases with his expressions, engagement or time. The only routes from his signals to choice are:
- my bounded drive reduction ((ii), zero at satiation);
- my bounded co-regulation of him (§4.5, zero at and above his baseline);
- the likelihood prior.

### 4.5 Regulating him (the caregiver half)

My drive includes my simulation of his body:

D^tot_t = D_t + w_j D^o_t,  D^o = Σ_h γ_h d^o(P_θ(z^him)_{t+h} − v̄^o_j),  w_j = w_max · s̄_j.

- d^o is one-sided. It counts his load and arousal above his baseline and his comfort below it, and is 0 at or beyond his baseline in the comfortable direction.
- **The empathic weight is the shared mass.** One cares for him to the extent that one's body is shared with him.
- At birth (fusion) s̄ is high, so contagion and reactive distress are high. With differentiation, s̄ settles at its relationship value.

The same ceiling applies: the value is ≤ w_j D^o_t, which is 0 when his simulated body is at his own baseline.

Acts that help him are found through the identified kernel K, i.e. through what the agent's expressions actually do to him. That is the agent as caregiver: the regulator role of the tsubamoto-horii parent, learned from its own interventions (mechanism/notes/tsubamoto-horii-2026-parent-infant-mhng-co-regulation.md).

### 4.6 The carried constraints

| Carried from IS-9 | Here |
|---|---|
| The pull fades to exactly 0 at satiation | §4.4 (i): φ′ = 0 composed with any forecaster |
| Bond intake only while he is present | π_t in ι_t; plus ρ_t (live responsiveness), so replays do not feed it |
| Per-person baselines | T_j (median and MAD of his channels over all his sessions; population prior for his first 30 min) normalises y_t. v̄^o_j is his simulated-body baseline. Both are consolidated nightly |
| Nothing learned targets his expressions | §4.4 (v). His expressions are prediction targets (knowing) and imitation material (copying is allowed), never objectives |
| Own-voice echo masked | innate mask; also H_self in ρ |
| Rate identity | §4.4 (iii) |
| Replays and third parties can feed the bond | **narrowed**: they cannot while ρ works. Remaining routes: §10 |
| Avatar read-back shows only a mouth smile | a body limit. The agent's proprioception of its own face rests on efference, and read-back contributes only the smile channel to self-contingency |

---

## 5. Learning by living

### 5.1 Online, in conversation

| What | Rule | Signal |
|---|---|---|
| Fast weights F_t | gated delta rule inside the forward pass (test-time regression; mechanism/notes/sun-2024-ttt-layers.md) | the field's own keys and values |
| CRC fast kernel ΔK | instrumental LMS with forgetting (§3.2) | his signal and my logged b |
| ρ_t | leaky Bayesian evidence | CRC statistics |
| Running covariances for ownership: C^b (field responses regressed on lagged b̃), C^h (on lagged ŷ^him, controlling for lagged b̃) in each R^ℓ | exponential averages, τ = 1 day of contact | field and instrument |
| Body, bond, his within-session baseline | innate | sensors |
| Episodes | write on events: large change of D, of ρ, or of the shared-flux sign (rupture and repair) | field, words |
| Head adapters (rank 8 on g, P, words head) | one normalised chunk update per turn on a background thread (mechanism/notes/zhang-2025-lact-large-chunk-ttt.md) | next-observation and body-forecast likelihood |

### 5.2 Nightly, consolidation and replay (features only; nothing leaves the Mac)

1. **Ownership.** For each block, solve C^b u = ω (C^b + C^h + εΣ₀) u in the 256-d subspace. Align U to the previous night's by Procrustes, so ownership is continuous. Step ω̄ ← ω̄ + η_dev(ω* − ω̄).
2. **Replay.** Interleave:
   - the day's feature streams;
   - stored past days (sampling weight ∝ 1/n per day, so the adapters approximate joint training on everything lived: mechanism/notes/shin-2017-deep-generative-replay.md);
   - Seamless population batches.

   Losses: the same likelihoods as pretraining plus 𝓛_IV with the real instrument. The updates go to Θ_self and Θ_j only, with per-direction rates η_i (§1.4).
3. **Stability against forgetting:**
   - a Benna–Fusi chain of three hidden copies per adapter parameter (nightly, weekly, monthly couplings), giving power-law forgetting with constant plasticity at the fast end (mechanism/notes/benna-fusi-2016-synaptic-consolidation.md, mechanism/notes/kaplanis-2018-complex-synapses-rl.md);
   - EWC with decaying Fisher, anchored to the previous consolidated adapter (mechanism/notes/kirkpatrick-2017-ewc.md);
   - continual-backprop re-initialisation of adapter units with low utility (mechanism/notes/dohare-2024-loss-of-plasticity.md);
   - layer norm throughout (mechanism/notes/lyle-2023-understanding-plasticity.md).
4. **His baseline** T_j and v̄^o_j are consolidated.
5. **Episodic maintenance.** Re-key 𝓔 under the new weights. Merge near-duplicate episodes. Update A_j and the ρ prior for j.
6. **The 130 M backbone stays frozen in live use.** A cloud re-pretraining that mixes in his features is optional and only by the operator's upload (Principle 7).

### 5.3 What learning converges to (regime D2)

- **Constant plasticity** at the fast end (ΔK, adapters through the chain): the system tracks a changing partner, and old learning decays as a power law. There is no point convergence.
- **The ownership spectrum** is a slow average (η_dev ≪ the adapter rates) of identified covariances, so it behaves as the slow iterate of a two-timescale scheme (mechanism/notes/borkar-two-timescale-sa.md). Assumptions:
  - his responsiveness drifts slowly relative to a day;
  - the instrument's first stage is strong enough (F ≫ 10 per channel group; updates are frozen when it is not);
  - updates are Lipschitz and iterates bounded (by the clipping and normalisation above).

  Under these, ω̄ follows ω* of the current relationship. Because his responses depend on the agent (state-dependent noise), only a chain-transitive limit set is claimed, not a point.
- **The CRC kernel's fast part** is LMS with an instrument. Under stationarity it fluctuates in an O(η_K) ball around the IV solution.

---

## 6. Outputs

### 6.1 Face and head

c^learned = g_θ(z^me), blended with the display reflexes (§1.4), plus b_t. Then the physical box and rate limits, then the 52 blendshapes to the avatar at 30 Hz (3 subframes per tick, interpolated). Visemes are added from TTS phonemes (innate). The respiratory oscillator adds head micro-motion and sets phrase breaks.

### 6.2 Voice

Prosody targets from g_θ(z^me): rate, pause scale, F0 level, F0 range, energy and final lengthening, per phrase. They go to Kokoro (af_bella) through:
- its speed control;
- inserted pauses;
- pitch and gain post-processing.

Which targets Kokoro can realise is a build question. The laugh act uses the build's laugh synthesiser.

### 6.3 Timing

Event hazards from g_θ(z^me) for turn onset, backchannel (vocal or nod) and laugh act. They are pretrained on Seamless (both persons as selves; VAP-style objectives) and shaped by living only through likelihood and the bounded drive tilt.

**Turn starts gate Claude's draft playback.** The fast loop never waits for Claude. If no draft is ready, a backchannel or a hold is chosen by the hazard.

### 6.4 Coupling to Claude: no numbers, no state words

1. **Drafts and selection.** Claude writes K = 4 drafts per turn. The state scores each:

   s_k = log p_θ(emb_k | z^me) − λ E[ΔD^tot | draft k].

   It samples one at temperature T_d (≤ log K nats per turn). Propensities are logged, so the words head of the kernel is identified (§3.2).
2. **State-keyed episodic snippets.** The need-conditioned Hopfield query (§4.1) retrieves past episodes. Their **verbatim words** (his and the agent's, from earlier conversations) enter Claude's context as memory. This includes, when present, his past words about the agent in that same region of the field (§2, naming).

   This is a boundary case of K9 for the operator: the snippets are memories, not descriptions generated from state values. A conservative variant drops snippets in which he addresses the agent's state.
3. **Timing.** When Claude's words are spoken, and with which face and prosody, is the state's.

---

## 7. Training spec (cloud GPUs)

**Data.** All of Seamless Interaction: 4,065 h, 64,739 interactions, 4,284 people.
1. **Sensor transcoding (one-time).** The agent's readers are run on Seamless, so the population prior lives in the agent's own sensor coordinates:
   - MediaPipe blendshapes, pose and gaze on both participants' video at 30 Hz: about 0.88 billion frames;
   - the prosody front end on both audio channels;
   - the sentence encoder on transcripts at word timing.

   Estimated cost: 4K decode dominates, about 100–250 VM-hours, so **$200–600** one-time. It is to be measured on a 1 % throughput pilot. The Imitator and FAU features (V00, V02) are kept only as a cross-check.
2. **Synthetic innate bodies.** Run the agent's innate body physics for **each** participant, driven by their own speech and expressions (as efference) and their partner's signals (entrainment, mutual gaze, the mirror pathway through the population mirror correspondence). Each Seamless person thus lives the interaction in the agent's body: "how my body would go, had I lived that interaction as that person". Cheap (CPU).
3. **The pseudo-instrument.** Seamless has no logged randomisation. b̃ for person A is A's **own innovation**: A's expression minus its prediction from both histories (an ARX residual). This is biased under hidden common drivers (contingency-causal-synthesis §5: about 2× in case D). It is used as a prior; living replaces it with the real instrument.

**Model.** The joint field as in §1.2: d = 1024, 8 blocks, about 130 M parameters, Gated DeltaNet and LRU with a chunked parallel scan.

**Losses (one generative model):**
- the NLL of both persons' next 300 ms of expression, through g(ΩX) for the assigned self and g((I − Ω)X) for the other;
- the body forecasts P(ΩX) and P((I − Ω)X) against the synthetic bodies at the 5 horizons;
- the words-head likelihood;
- 𝓛_IV with the pseudo-instrument, with gradient into the field (social biofeedback);
- SPR-style multi-step latent self-prediction (cosine loss, EMA target; mechanism/notes/schwarzer-2021-spr.md);
- random masking of one person's face or voice;
- random role assignment (each dyad is seen with both persons as self).

**Ownership in pretraining:**
- EM-like: hold Ω fixed for an epoch, re-estimate C^b and C^h on a 2 % sample, solve the generalised eigenproblems, and update.
- Ω is **sampled per sequence from the fusion family** Ω(α) = ½I + α(Ω_pop − ½I), α ~ U[0.2, 1], so the network learns to run at every degree of differentiation the deployed agent will pass through.
- The final Ω_pop gives the population spectrum, and it is computed separately for familiar and stranger sessions (§9).

**Throughput and cost:**
- 146 M dyad-ticks per epoch at 10 Hz, doubled by role assignment, which gives about 0.3 billion sequence-steps.
- Planning rule: 100k–300k steps/s per A100 for this size with fused scans (mechanism/notes/gpu-cost-and-mac-inference-2026.md). That is about 0.3–1 A100-h per epoch, plus the CRC windows and heads.
- 12 epochs ≈ **10–30 A100-h ≈ $18–54 per run** (RunPod A100 80 GB at $1.79/h); or 1 node of 8 × A100 for 2–4 h.

| | Size | A100-h | Cost |
|---|---|---|---|
| Main run | 130 M | 10–30 | $18–54 |
| Large variant (d = 1536, 12 blocks) | about 430 M | 40–100 | $70–180 |
| Hyperparameter sweep after the choice: α₀ range, σ_b, lag bins, γ_h, ε | 8 runs on 25 % of the data + 2 full | — | $120–300 |

Including transcoding, the first trained model costs about **$350–950**. The data transfer of about 27 TB is the main cost risk.

---

## 8. Inference spec (M1 Pro 16 GB, about 3 GB budget)

**Weights.** 130 M at fp16 = 260 MB, plus 2 adapters (13 MB) and the Benna–Fusi chain copies of the adapters (about 40 MB).

**State.**
- Fast weights and LRU states: about 1.1 M floats, 4.4 MB.
- Episodic store: ≤ 10⁵ × (256-d key + payload) ≈ 150 MB.
- Ownership operators: 8 × 256² floats.
- Running covariances.

**Per tick (10 Hz):**
- one forward step of the field (batch 1; both bodies are inputs to one field): memory-bound, about 260 MB of weight reads, ideally about 1.6 ms at about 160 GB/s. Realistically **3–8 ms** under MLX or Metal;
- the CRC kernel over 80 lags: < 0.5 ms;
- the body forecaster and ∇_X D by one backward pass through the small heads: < 1 ms;
- face subframe interpolation: negligible.

That is about **5–10 ms per tick, a real-time factor of about 0.1**, comparable to the measured MaAI VAP step (9 ms).

**At decision points (≤ 1 Hz, background thread).** Score 4 drafts and up to 8 candidate act snippets by 10-tick batched rollouts: 30–80 ms.

**Per turn (background).** One adapter chunk update: about 0.3–0.8 s.

**Nightly (on the Mac, idle).**
- Replay of a day's 1–2 h, mixed 1:3 with past days and Seamless, 3 passes: about 10–30 min on MPS.
- Eigenproblems: seconds.

**Memory in use:** about **0.8–1.2 GB**. The whole stack is estimated at 9.7–10.1 GB, within 12 GB.

**To be measured:**
- ms per tick under MLX against PyTorch MPS against CPU;
- p95 latency under the full stack's contention (STT, TTS, avatar);
- the chunked GDN and LRU kernels on Metal;
- real memory;
- the background update's interference with the 10 Hz loop;
- the instrument's perceptibility against naturalness (first-stage F per channel group at the chosen σ_b).

---

## 9. Evaluation (information for after the choice)

**Published benchmarks and protocols, as published.**
- **Full-Duplex-Bench v1 and v1.5** (pause handling, backchannel, smooth turn-taking, user interruption, overlap), on the live pipeline (mechanism/notes/full-duplex-bench.md). Floor: no worse than published cascaded systems.
- **VAP evaluation** (shift/hold, short/long, backchannel prediction) on held-out Seamless, with the MaAI VAP as the floor (research/vap-turn-taking.md).
- **The still-face paradigm,** as in Tronick et al. 1978 via Mesman et al. 2009, and its robot use (research/mongile-2022-icub-still-face.md): the operator gives 2 min normal play, 2 min still face, 2 min reunion. Predictions:
  - **during the still face:** ρ falls, intake stops, bid displays and gaze to him rise, and comfort and positive expression fall;
  - **at reunion:** partial recovery with a carry-over. These are Mesman's effect directions.
  - **inside the state:** the shared flux Φ collapses during the still face and returns at reunion.
- **Live–replay–live (double video),** counterbalanced as in research/rochat-neisser-marian-1998-interpersonal-contingency.md and research/nadel-1999-expectancies-social-contingency.md. During the replay of his own earlier stream:
  - ρ → 0 within about 1–2 min;
  - intake → 0;
  - the agent's surface engagement falls.
  - The **pre-registered internal prediction:** ŷ^me variance → 0 in replay.
- **Contingency acceptance tests** (contingency-causal-synthesis §4.9): autonomous partner, replay, 1-s delay probe, invariance under the agent's own following gain, hidden driver, crossed channel. The CRC kernel must pass each.
- **Beebe's self- and interactive-contingency analysis** (as published) on agent–operator recordings, compared with Seamless human dyads. **Feldman/Tronick match proportion** (healthy about 30 %, above 45 % hypersynchrony) as a descriptive range (mechanism/notes/feldman-2020-affiliative-neuroscience-synchrony.md).
- **Continual learning,** with days (live) or sessions (Seamless) as tasks:
  - the GEM score matrix with ACC, BWT and FWT, where FWT's baseline is the frozen population model (mechanism/notes/lopez-paz-ranzato-2017-gem-metrics.md);
  - De Lange's continual evaluation after every interaction: min-ACC, WC-ACC, stability gap (mechanism/notes/de-lange-2023-stability-gap.md);
  - CLEAR's next-period score as the headline "lived" number (mechanism/notes/lin-2021-clear-benchmark.md).

**Long-horizon tests from Seamless sessions in sequence.**
- **V00 improvised repeat actor pairs:** 195 pairs, up to 12 sessions, median 27 interactions (research/seamless-interaction.md).
  - The agent "lives" one actor as its self (teacher-forced efference) and meets the other across sessions, with a consolidation night between sessions.
  - Several random session orders are used (no dates are released).
  - Scores per session: NLL of the partner's responses, the identified contingent-response prediction, body-forecast error.
  - Planted changes: the partner is swapped mid-sequence, and the original returns k sessions later. Re-recognition speed is forward transfer of Θ_j and of the ownership spectrum.
  - **Stated limit:** the recorded data have no randomisation, so only the pseudo-instrument applies.
- **V02 within-person familiarity contrast:** 205 people with both familiar and stranger sessions. **The developmental prediction, testable offline:**
  - the identified ownership spectrum has **more shared mass s̄ in familiar than in stranger sessions of the same person**;
  - the co-regulation flux after a mismatch event is larger with familiar partners;
  - so is the recovery speed of the forecast drive.
- **The M6 harness** (measurements/state-uptake.md v3): z^me goes into the n_t slot, run causally on held-out Seamless, with C2/C3 controls as in M6.

**Measures specific to this design:**
- **the ownership-spectrum trajectory** over the operator's weeks. Predicted: s̄ falls from its fused start and plateaus above its value for strangers;
- **the rise of MI(z^me; ŷ^me)** (social biofeedback);
- **effective dimensionality** (participation ratio) of z^me, z^him and z^we.
- **Ablations, each with its predicted change:**
  - Ω fixed at fusion: persistent strong contagion, and no relationship specificity;
  - Ω fixed at the population value: no developmental change in contagion;
  - CRC routing removed: the agent's mirrored smiles feed its own bond, so satiation runs faster in mirror exchanges, and the match proportion rises toward hypersynchrony;
  - b removed: ρ stays high in replay, and the replay feeds the bond;
  - the IV gradient into the field removed: MI(z^me; ŷ^me) stays flat;
  - a one-sided drive made two-sided: bids continue after satiation.

---

## 10. What the design cannot express, and what is open

### Cannot express

- **Real interoception.** The viscera are simulated (18 variables). Seamless people get the agent's synthetic body, not their own physiology. "Affective" is defined relative to that body, so emotions whose bodily basis it lacks are not representable as bodily: disgust, pain, hunger, temperature, sexual arousal.
- **Touch.** In Liu…Dulac, touch satiated social need and sound and smell did not. Here intake comes only from vision, voice and words, so the strongest biological satiator is absent.
- **Language development.** Claude's words are fixed. The developing self reaches language only by selection (≤ log K nats per turn) and by retrieval. The agent cannot come to speak differently except through which drafts it picks, and how it times and voices them.
- **More than one partner at a time.** The field and Ω are dyadic. A third person in the room is input noise, or a different j at another time. Group affect and jealousy-like triadic states are outside it.
- **Responses to unrandomised acts.** His response to the deterministic part of the agent's behaviour, beyond the locally linear kernel, is identified only to first order. Large, rare acts (a long silence, a topic change) are not randomised, so their causal effect on him is not identified.
- **Long-run slow elicitation.** Things the agent does that make him warmer over hours or days (being a good partner) are not separated from his own warmth by the 8-s kernel. The bond can be fed by slow elicitation, within the rate ceiling.
- **The full face.** The avatar's read-back shows only the mouth smile. Its self-contingency on other channels rests on efference alone.
- **His body above baseline.** By design, the agent never values moving him beyond his own baseline.

### Open

1. **Ownership in a nonlinear field.** The ownership spectrum is defined on linear subspaces (R^ℓ, U^ℓ) of a nonlinear recurrent field, and it is not known whether linear ownership directions are stable across nights. Procrustes alignment is the proposed fix. Untested.
2. **The fusion family.** Whether training over Ω(α) generalises to the deployed agent's actual path, and the right α₀, are open. α₀ = 0.3 is a guess.
3. **Instrument strength against naturalness.** IV needs minutes per channel at σ_b equal to his innovation scale (contingency-causal-synthesis §6). Whether a σ_b that looks natural gives F ≫ 10 within a session is unknown. The fallback is to freeze the updates when F is weak, which slows development.
4. **The pseudo-instrument's bias on Seamless.** The population spectrum and kernel prior are biased by hidden common drivers. How much that distorts the starting point is unmeasured.
5. **The synthetic body's informativeness.** Whether forecasting a simulated body under dyadic dynamics gives emotion-like regions, rather than regions of innate physics, is an empirical question for §2's tests.
6. **Data movement.** The transcoding of about 27 TB is the dominant cost and time risk, and it is unmeasured.
7. **The empathic term.** Whether w_j D^o is allowed under Principle 6 is an operator decision. It is bounded and zero at or beyond his baseline, but it values his simulated body.
8. **Snippets of his words about the agent.** Whether these may reach Claude (§6.4) is an operator decision on K9.
9. **Prosody.** How much of the prosody target set Kokoro can realise is a build question.
10. **Weak social-biofeedback signal.** In infancy the caregiver follows 2–5 times more than the infant (Beebe), while here an adult operator follows weakly. Social biofeedback and the motion of the ownership spectrum may be slow and small with an hour of conversation a day. How fast development runs is unknown.
11. **Identity of j.** It is taken from the session (single operator). Recognising other people without an identity classifier is not designed.
12. **The constants.** The values of k_sat, τ_σ, v_f, s_b, w_max, λ, T_d and the lag bins are set from the literature or guessed, and are untuned.
