# Internal-state candidates, round 1 (2026-12-01)

**Answers:** problem-internal-state.md (the operator's decision of 2026-12-01).
**Checked against:** candidates/internal-state-obligations.md (A–F). Reading round 7 is in index.md.

**Three candidates:**
- **IS-1**, the main one, is developed with derivations.
- **IS-2** is a contrasting structure.
- **IS-3** is the prior-work baseline.

Every derivation is a sketch at the rigour the operator asked for. Each says which design choice it forces.

**Common notation.**
- Tick Δ = 100 ms. Needs i = 1…n_b with deficit δ_i ∈ [0, δ_max] (0 = sated). Drive D_i(δ) = δ^{p_i}/p_i with **p_i > 1**.
- The agent's own motor coordinates: c ∈ 𝒞 ⊂ ℝ^{52+4} (its face controls as rendered, plus Kokoro's four prosody targets), within innate physical limits.
- **R**, the reader: the same face and voice feature extractors the engine applies to the partner.
- **Ren**, the agent's own renderer: its face (D170) and voice (Kokoro af_bella with the prosody targets).

---

## IS-1: the felt-consequence memory

### 1. What the state is (A1)

x_t = (δ_t, M_t, W, z_t), where:

| Part | Space | Innate or learned | Role |
|---|---|---|---|
| δ_t | [0, δ_max]^{n_b} | the variables, setpoints (0), leaks λ_i and exponents p_i are innate | the body: needs, including the **bond need** δ_b |
| M_t = (M_t^{(1)}, …, M_t^{(H)}) | H heads, each ℝ^{n_b × d_k} | learned online, each head with its own retention α_h (seconds, minutes, hours, days) | a **content-addressable memory of what situations do to my body**: key = situation, value = the felt change in δ that followed |
| W | ℝ^{n_b × d_k} | learned in nightly replay | the consolidated version of the same memory |
| z_t | 𝒞 | output state | the agent's own expressive posture in its own motor coordinates |

**The situation key.** k_t = φ([ẑ^p_t ; e64(words in the last few s, his and own) ; a_t ; τ_t]), with ‖k_t‖ = 1. Here:
- ẑ^p_t is the partner read through the agent's own body (§2);
- a_t is the code of the agent's own act;
- τ_t is time;
- φ is a fixed random-feature map, which makes linear reads approximate softmax attention over the lived past (the SSD duality: a decayed outer-product memory *is* masked linear attention, notes/dao-gu-2024-ssd-mamba2.md).

**The read is the appraisal.** The predicted felt consequence of the present situation is

  ĝ_t = Σ_h M_t^{(h)} k_t + W k_t ∈ ℝ^{n_b}.

That is attention by the present over everything lived, at H timescales, returning **predicted changes of the agent's own needs**. The values are not labels, rewards or partner features: they are changes in its own body.

**The update is the gated delta rule** (notes/yang-kautz-hatamizadeh-2025-gated-deltanet.md). The value arrives one horizon h_v later, so the update is delayed:

  M_t^{(h)} = α_h M_{t−1}^{(h)} (I − β k_{t−h_v} k_{t−h_v}ᵀ) + β v_t k_{t−h_v}ᵀ,  v_t = clip((δ_t − δ_{t−h_v})/σ, −V, V).

This is decay plus one SGD step on ½‖M k − v‖²: each head learns, online, to predict what the last situation did to the body.

### 2. Reading the partner through the agent's own body (B1–B3)

**Inversion.** g_self = R ∘ Ren is the agent's own expressive forward model: controls c → its own rendered face and voice → the same reader that reads the partner. **It is known exactly by self-observation**, because the engine can render and read itself. The partner is read by inverting it:

  ẑ^p_t = argmin_{c ∈ 𝒞} ‖R(partner frame_t) − R(Ren(c))‖²_Σ + ‖c − c̄‖²_Λ,

amortised by a small network Q trained **only on self-renders**: unlimited self-supervised pairs (c, R(Ren(c))). So the partner's face and voice become **postures the agent itself could adopt**. That is Principle 3 literally: no classifier, and no borrowed coordinates. It is also the S4 inverse model the brief names, without waiting for S4.

**Mirroring is not a gain.** There is no term that maps ẑ^p into z directly (Γ = 0 innately). The partner's posture enters only **through the key**, so it moves the agent's state only to the extent that it has been **followed by felt changes in the agent's own body**. Mirroring may emerge, and then only where it was felt: for example, his smile predicting bond intake gives positive predicted valence, which drives the agent's own innate satiety display. This is Hess and Fischer's "mimicry as social regulation" in mechanism form. It also matches Rychlowska: the genuineness of a smile is read off the agent's own satiety posture, §3.

### 3. Needs and the bond need (C1–C5)

**Need dynamics** (innate form):

  δ_{i,t+1} = clip(δ_{i,t} + λ_i Δ − κ_i ι_{i,t} Δ, 0, δ_max),

where ι_i is need i's intake. Rest, novelty, safety and bond are the needs proposed; each one's intake is a fixed function of signals **in the agent's own coordinates**.

**Bond intake** reads the partner's posture through the agent's own satiety display:

  ι_{b,t} = ⟨ẑ^p_t − c̄^p, e_sat⟩₊ · (1 − r̂_t) + ⟨ẑ^{p,voice}_t − c̄^{p,voice}, e_sat^{voice}⟩₊ · (1 − r̂^{voice}_t).

- **e_sat is the agent's own innate satiety display:** the face and prosody pattern its reflex produces when its own bond deficit falls. It includes the eye constriction (AU6) and the warm, slow prosody of its own reflex. So a polite mouth-only smile projects less than a genuine one, read through the agent's own body (Rychlowska 2014).
- **c̄^p** is his own running baseline, a slow average, so intake is a departure from his rest, not his resting face.
- **r̂_t is the mirror-return share,** §5 (iii).
- **Words and warmth in words** become bond-relevant **by living, not by reading**:
  - e64 is part of the key, so M learns which words were followed by bond relief;
  - those words then **predict** relief (ĝ_b), and that shapes choice and expression;
  - but they are **not** intake. Only his body, read through the agent's own body, feeds δ_b.

  This keeps the intake channel a body signal and avoids a semantic scorer below Claude (K13).

**Emotion without labels (A2).** All derived, none set:
- **felt valence** ν_t = −Σ_i D_i′(δ_i) · (δ_{i,t} − δ_{i,t−1})/Δ: the realised rate of drive reduction (Keramati; Atzil and Gendron; Tschantz's −dF/dt);
- **anticipated valence** ν̂_t = −Σ_i D_i′(δ_i) · ĝ_{i,t};
- **arousal** α_t = ‖ĝ_t‖_{D″(δ)} + ‖v_t − ĝ_{t−h_v}‖: predicted impact plus surprise.

Category-like states emerge as **regions of the (δ, ĝ) space** that recur together with distinct expressive postures. They are found afterwards by clustering, never named (K13).

### 4. Outputs (E1, E2)

- **Face and voice:**

    z_t = ρ z_{t−1} + (1−ρ) Π_𝒞[ A₀(δ_t, ν_t, ν̂_t, α_t) + U_t ĝ_t ].

  - A₀ is the **innate reflex map** (newborn patterns: satiety display e_sat when bond relief arrives, distress display with rising deficit, the startle and orienting reflex with surprise). It is allowed under K12.
  - U_t is learned by living (nightly) from the agent's own successful regulation: posture changes that were followed by need relief.
  - Π_𝒞 is the projection onto the physical limits.
- **Timing:** A′'s retained part, a competing-risk hazard over learned move codes, with the attention query q(δ_t, ĝ_t, ν̂_t, α_t) over his contributions (cascade-round-2 §1). The empty-query problem is answered: the query is now the felt-consequence state.
- **Claude, with no state in its prompt (K9):**
  - **(a) Draft selection.** Each of K drafts is scored by its **predicted drive reduction** Σ_i [D_i(δ_i) − D_i(δ_i + ĝ_i(k(draft)))], with the draft's e64 as the own-words part of the key. A softmax picks among them, at ≤ log K nats per choice.
  - **(b) Snippet retrieval.** Memory snippets are ranked by key similarity to the present, weighted by |ν̂|.

  The state shapes **which** of Claude's words are said and **what Claude remembers**, never Claude's prompt.

### 5. Derivations

**P1. Boundedness and input-to-state stability (F1), for any input sequence and any world.**
- δ_t stays in the box by the clip.
- **The memory.** With ‖k‖ = 1 and β ∈ (0, 1], the matrix I − βkkᵀ has eigenvalues 1 and 1 − β ∈ [0, 1), so its operator norm is ≤ 1. Hence
  ‖M_t^{(h)}‖_F ≤ α_h ‖M_{t−1}^{(h)}‖_F + β‖v_t‖ ≤ α_h ‖M_{t−1}^{(h)}‖_F + βV,
  so sup_t ‖M_t^{(h)}‖_F ≤ ‖M_0‖ + βV/(1 − α_h). The slowest head has the largest bound.
- **The posture.** z_t is a convex combination of z_{t−1} and a point projected into 𝒞, so z_t ∈ 𝒞.
- **Consequences.**
  - Every part of the state is bounded **independently of the inputs' values**: keys are normalised and values are clipped. So the closed loop through the partner cannot diverge, whatever he does.
  - Each part is Lipschitz in its inputs, so the system is input-to-state stable.
  - **Forces:** unit keys, clipped values, α_h < 1 for every head (no non-decaying memory), and a convex posture update.

**P2. Bond satiation (C3).**
- **(i) Value ceiling.** Choices are valued by drive reduction r_t = Σ_i D_i(δ_{i,t}) − D_i(δ_{i,t+1}). For any policy, the discounted sum telescopes:
  Σ_t γ^t r_t = D(δ_0) − (1−γ) Σ_t γ^{t−1} D(δ_t) ≤ D(δ_0)
  (Keramati and Gutkin; Laurençon Lemma 1; Metoyer Prop. 1). No policy can earn more than the current drive, so eliciting his expression beyond what the deficit needs earns nothing.
- **(ii) Rate ceiling.** Sum the bond dynamics over [0, T]:
  δ_{b,T} − δ_{b,0} = λ_b T − κ Σ_t ι_{b,t} Δ + C_T,
  where C_T ≥ 0 is what the floor clip absorbed (intake arriving when δ_b = 0).
  - Since δ_b is bounded: (1/T) Σ_t (κ ι_{b,t} − C_t/Δ) Δ → λ_b.
  - So **the long-run rate of intake that relieves the bond need equals the bond leak λ_b**, a constant of the agent's body, whatever the partner's responsiveness. Intake beyond it is absorbed by the floor, and D_b(0) = D_b′(0) = 0, so it **carries zero value**.
  - So a more responsive partner does not raise how much affiliation the agent seeks. It shortens how long the agent spends in deficit.
  - **Forces:** a floor at 0 with no negative deficit (surplus is worthless, not banked), and an innate λ_b.
- **(iii) The estimator cannot be cheaply self-filled.** The cheap self-fill (Metoyer's tamper; Keramati Eq. 10) is the **mirror return**: the agent smiles, he smiles back automatically, and that reads as intake.
  - **Model:** the partner's posture is ẑ^p_t = Σ_{τ ≤ 1 s} H_τ z_{t−τ} + e^{aff}_t + ε_t, with a stationary return kernel H.
  - **Discount:** r̂_t is the share of ẑ^p_t explained by Ĥ ∗ z (the agent's own recent posture), with Ĥ an online ridge regression of his posture on its own lagged posture (P3 gives its limit Ĥ → H).
  - **Result:** the discounted intake then estimates ⟨e^{aff}, e_sat⟩₊, i.e. the part not caused by the agent's own display, which is unbiased in the limit.
  - **What is deliberately not discounted:** affiliation he gives in response to the agent's **words or acts** at longer latency. That is bonding, not self-filling.
  - **Residual risk:** flattery. Drafts that reliably earn genuine smiles are selected more often in bond deficit. This is bounded in amount by (ii) and in per-choice strength by ≤ log K nats, but not in direction. It is measured, not proven away (MS-1 c).
- **(iv) Fading pull.** ∂(value of a choice)/∂ι_b = κ D_b′(δ_b) Δ = κ δ_b^{p_b−1} Δ → 0 as δ_b → 0, because p_b > 1. The pull fades continuously as the need is met, as Liu…Dulac's satiety population acts only against a deficit.
  - **Forces:** p_b > 1 (a linear drive keeps a constant pull, and with a bonus of drive-independent value it runs away: Keramati's n > m).

**P3. What learning by living converges to (D2).**
- **Online heads.** Constant plasticity tracks the partner. For a stationary stretch, take the mean of the gated delta update under the usual LMS independence approximation:
  M̄ = α M̄ (I − β C_kk) + β C_vk ⇒ M̄ = β C_vk [(1−α) I + αβ C_kk]^{−1}.
  - So each head converges in mean to a **ridge regression of felt consequence on situation**, with ridge (1−α)/(αβ) and a memory horizon of 1/(1−α_h) ticks. As α → 1 the limit is C_vk C_kk^{−1}, the least-squares predictor.
  - The excess error is O(β) (LMS misadjustment).
  - **The interpretation:** what living teaches, on each timescale, is the best linear prediction of how situations change the agent's own needs.
- **The nightly consolidation W.** Replayed (k, v) pairs from the day's stored features (Principle 7), with step η_n. With η_n = 1/n and the fast heads on a faster scale, two-timescale stochastic approximation (Borkar; Deb and Bhatnagar) gives W → the average over days of the per-day regressions, provided the replay set is bounded (it is: unit keys, clipped values) and the per-day limits exist.
  - **The choice made:** constant η with a Benna–Fusi chain of two to three nightly variables, so that W also tracks with power-law forgetting rather than freezing. The guarantee is then stationary, not pointwise.
- **The closed-loop caveat.** Keys depend on the agent's acts, and acts depend on M (state-dependent noise).
  - On the compact set from P1, the map (M → stationary statistics under the induced policy → M̄) is continuous if the policy is a softmax. So a **consistent (M, π) fixed point exists** (Brouwer).
  - Uniqueness is not guaranteed: in general Borkar gives only internally chain-transitive limit sets. Stated, not hidden.

**P4. Identifiability (F2).**
- **g_self is known**, not identified: R ∘ Ren is computed by rendering. The partner's posture ẑ^p is identifiable up to the null space of J = ∂(R ∘ Ren)/∂c at the operating point (controls the reader cannot see). Its dimension is measured (MS-3).
- **From Seamless,** by mapping both people into the agent's own coordinates with Q:
  - (a) the population priors of the output side (the hazard heads, the move codebook, U's day-1 initialisation as the listener-posture response to the speaker-posture and content keys) are identifiable as conditional distributions of observables;
  - (b) a joint state-space model of the two people's postures is identifiable only up to a similarity transform of any latent.
- **Not identifiable from Seamless:** the needs, setpoints, leaks, intake functions and M. Seamless has no interoception. They are innate (δ form, λ, p, e_sat, A₀) or **lived** (M, W, U).
- **So IS-1's emotional structure is never fitted to emotion data or to other people's faces.** It is acquired by living, as the Long-term goal asks. Seamless shapes only how the state is **expressed** and **timed**.

### 6. Compute (F3)

| Part | Cost |
|---|---|
| Q (inverse model on 56-d controls) | a small MLP from reader features, about 0.2 M multiply-accumulates per frame |
| memory, H = 4 heads, n_b = 4, d_k = 256 | about 4 k multiply-accumulates per tick |
| draft scoring | K reads |
| peak memory | well under 100 MB, against 3.1 GB of headroom |

Training Q needs self-renders: the renderer and reader run offline on the Mac, or on a GPU for speed.

### 7. Novelty (F4) and prior work

**What is new:**
- emotion as the **drive-gradient-weighted read of a multi-timescale content-addressable memory of felt consequence**;
- the partner read by **inverting the agent's own render–read loop**;
- **mirroring with no copy gain**, emerging only through felt consequence;
- bond intake measured **along the agent's own satiety display** with the mirror return removed;
- the satiation **rate ceiling**.

**Prior work:**
- Keramati and Gutkin, Laurençon (the drive-reduction ceiling);
- Yoshida and Man (inversion of a *shared fixed* generator; coupled drives);
- Khan and Cañamero (hand-set social drive equations);
- SIMS and Wood (simulation reading);
- gated delta and SSD (the memory);
- Smith, Parr and Friston and Hesp (valence as a free-energy rate).

**Under reading B,** new only if its measured gains hold (§8).

### 8. Measurement spec (summary; full hand-off after critique)

- **MS-1, the satiation and gaming simulator** (pre-build, synthetic partner, no data). A partner with tunable affiliative responsiveness ρ and tunable mirror-return gain H. Predictions sealed:
  - (a) the long-run bond intake rate is flat in ρ (P2 ii), against a linear-drive ablation where it rises;
  - (b) the agent's display rate does not climb with H when the r̂ discount is on, and does climb without it (Metoyer's tamper analogue);
  - (c) the flattery drift: the share of selected drafts whose e64 lies in the "praise" direction found afterwards, over simulated weeks, reported.
- **MS-2, the M6 harness, with IS-1 as n_t.** IS-1 lives through each Seamless listener's session (her inputs; M learned online within the session), and n_t = (δ, ĝ, ν̂, α). Q3a and Q3b as sealed. This tests whether a lived felt-consequence state predicts within-person uptake.
- **MS-3, reading through one's own body.**
  - The inversion error on held-out self-renders, and the null-space dimension.
  - On Seamless: do listener responses follow the speaker's posture in agent coordinates (ẑ^p) better than raw reader features, at equal width?
  - The genuine-versus-polite contrast: the e_sat projection of Duchenne-like against non-Duchenne smiles, using AU6 co-activation from the reader as the only reference. That is a feature, not a label.
- **MS-4, published.** Full-Duplex-Bench v1 and v1.5 with IS-1 driving timing; the VAP evaluation as published for the turn model.

---

## IS-2: an energy landscape of lived episodes (a contrasting structure)

**State.**
- δ_t as in IS-1, plus a modern Hopfield store X_t = [x_1 … x_N] of **lived episodes**, each x_j = [k_j ; v_j]: a situation key and the felt change that followed.
- A retrieval state ξ_t settles under the energy

  E(ξ; X_t, δ_t) = −β⁻¹ log Σ_j exp(β x_jᵀ ξ) + ½‖ξ‖² − μ ⟨∇D(δ_t), Π_v ξ⟩,

  whose last term **tilts** retrieval toward episodes whose felt change would relieve the present deficits.

**Dynamics.** ξ ← X softmax(β Xᵀ ξ) + μ Π_vᵀ ∇D(δ) (a CCCP step). The update decreases E (Ramsauer Thms 1–2). It contracts to a unique fixed point when β m_max² < 1 (Jacobian β Var_p[x]); otherwise it settles in one of several **metastable basins**.

**Emotion without labels.** The basins are the emergent categories: recurring families of lived episodes with their felt consequences. The present state is a position in an energy landscape that the agent's needs tilt.
- Valence and arousal are as in IS-1, read from Π_v ξ*.
- A **mood** is a persistent tilt: δ moves slowly, so the landscape changes slowly.

**Learning.** Online: append episodes. Nightly: merge episodes into prototypes (k-means in replay, or the Hopfield storage limit) to keep N bounded. The merged prototypes are the consolidated categories.

**Derivations available:**
- **stability:** an energy E bounded in [0, 2M²], decreasing and convergent;
- **satiation:** P2 holds unchanged, because it is a property of the δ layer and the value read, not of the memory;
- **capacity and retrieval error:** exponential in the dimension (Ramsauer).

**Against IS-1:**
- **Gains:** discrete, inspectable category structure (basins) and need-congruent recall, as in mood-congruent memory (faul-labar-2023).
- **Costs:**
  - it needs an iterative settle each tick (several CCCP steps, about 13 M multiply-accumulates at N = 10⁵, d = 64);
  - its memory grows until merged;
  - it lacks IS-1's closed-form regression limit (P3). What it converges to is a set of prototypes, which depends on the merge rule.

**A merge to consider (IS-12):** IS-2 as the fast episodic store, the hippocampus of complementary learning systems, with IS-1's W as the slow cortex, consolidated from it nightly. The critique decides.

---

## IS-3: active-inference self-model (the prior-work baseline)

- **State:** posterior beliefs over hidden causes in a generative model of the agent's own interoception and expression, with the partner as one hidden cause (Seth and Friston: the infant learns the "(m)other" as a cause of its interoceptive change).
- **Dynamics:** gradient flow on variational free energy.
- **Valence:** −dF/dt (Hesp; Tschantz).
- **The bond need:** a prior preference over the bond-interoceptive channel, with precision that falls at satiation.

**Kept as the baseline and ablation family.** The brief names this as prior work that is "the right principle, shown only in T-mazes and grid worlds".

**Weaknesses against the obligations:**
- satiation depends on a hand-set precision schedule;
- Sennesh's objective telescopes to 0 without discounting, so a tie-breaker is needed;
- the scaling is unknown at 10 Hz with a 56-d body;
- identifiability is the same as IS-1's: no interoception in Seamless.

IS-1's drive-reduction value is the discounted, drive-shaped special case of its objective (Tschantz: −dF/dt equals drive-reduction reward for a homeostatic agent). So IS-3 adds generality, not a new property.

---

## Next

**Critique:** all three against the obligations, especially:
- P2 (iii): is the mirror-return discount enough, and is flattery acceptable as a measured residual?
- P3's closed-loop caveat;
- whether the e_sat projection counts as a "classifier";
- the IS-1/IS-2 merge.

**Then:** the hand-off of the survivor, with the full training and measurement specs.
