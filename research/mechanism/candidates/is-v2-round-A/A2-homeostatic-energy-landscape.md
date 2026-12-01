# IS-v2 round A, candidate A2: the Homeostatic Energy Landscape (HEL)

Designer A2, 2026-12-01. Direction: an energy landscape over a large learned latent, with needs as structure inside it.

Written under:
- problem-internal-state-v2.md (the second and third decisions of 2026-12-01);
- problem-internal-state.md (copying is not prevented; Principle 6 rewritten);
- candidates/internal-state-obligations.md, section "v2";
- brief.md (the Principles).

IS-9 (to-test/internal-state.md) is used only for the constraints it carries and as a counterexample.

**Citations.** Paths are to notes under research/mechanism/notes/ unless stated otherwise.
- **[read]:** a source the search read in the original.
- **[not read here]:** a standard result I rely on that no note in this repository covers. It must be checked before hand-off.

---

## 0. The design in one paragraph and one equation

The agent's internal state is a point z_t in a learned 1,024-dimensional latent space, plus fast weights that reshape that space while it lives. The space carries one scalar energy:

  **E_t(z) = E_W(z; θ, Φ_t) + E_X(z; X_t) + Σ_i V_i( (n_{i,t} − R_i(z; M_{i,t}))₊ )**  (0.1)

The three terms are these.
- **The world landscape E_W.** It is learned from all of Seamless as a latent energy-based prior whose basins are where human dyadic states live. It is reshaped nightly by the per-person and global adapters Φ_t.
- **The episodic landscape E_X.** These are basins carved online by lived episodes.
- **The need terms.** Each need i has an innately kinetic need field n_i (a vector, not a scalar). Its intake comes from the world read through the agent's own body. Its energy V_i is a monotone, convex, **flat-bottomed** function, exactly zero on a learned satiety set. R_i(z) is the relief that the situation z promises for that need, learned by living in fast weights.

The state moves by a Helmholtz (gradient plus rotation) flow on this energy:

  z_{t+1} = z_t + Δ[ −(G(z_t) + Q) ∇E_t(z_t) + Γ(z_t) + B h_t ] + K_φ(z_t, h_t, o_t) + √(2 T_t Δ) G(z_t)^{1/2} ε_t  (0.2)

The parts of (0.2):
- G is a learned positive-definite metric and Q a learned skew rotation;
- h_t is the output of a fast-weight sequence backbone;
- K_φ is the innovation from the current observation o_t;
- T_t is a temperature that is itself a function of the state, within innate bounds.

**What follows from (0.1) and (0.2):**
- **Emotion** is the basins, saddles, slow manifolds and circulations of E_t. Because the need terms tilt the landscape, the basins move, deepen and vanish as needs change.
- **Satiation** is the flat bottom. Where n_i lies in its satiety set, its term and its gradient are identically zero, whatever R_i promises. The clip (n − R)₊ also means that no situation can be worth more than the present deficit.
- **The partner** is read by inverting the agent's own body model, with E_W as the prior, and placed in the latent as a simulated body of the agent's own kind.
- **Living** writes the landscape at three speeds:
  - online fast weights (R_i, E_X, the backbone's delta-rule memories);
  - nightly adapters on E_W and the dynamics, under Benna–Fusi consolidation chains;
  - the Seamless-trained base, which changes only by explicit decision.
- **The core's guarantee:** for any learned weights, E_t decreases along the gradient-plus-rotation part of the flow, and the remaining terms are bounded. The state therefore stays in a bounded sublevel set of E_t (§5.1). Learning by living cannot make the state dynamics unstable.

---

## 1. The state

### 1.1 Overview

Per tick (Δ = 100 ms, 10 Hz), the engine holds the following.

| Part | Size | What it is | Innate or learned |
|---|---|---|---|
| **z_t**, the landscape latent | 1,024 | the point that moves on E_t (blocks below) | content learned; block wiring innate |
| **h_t**, the backbone output | 768 | causal summary of both people's streams, from an 8-layer gated-delta fast-weight sequence model | learned (Seamless), plus online fast weights |
| **S_t^{(ℓ,k)}**, the backbone fast weights | 8 layers × 12 heads × 64 × 64 ≈ 393 k numbers | gated delta-rule memories (Yang, Kautz and Hatamizadeh 2025); one layer is a TTT partner-predictor (Sun 2024) | written every tick by learned gates |
| **M_{i,t}**, the relief memories | 4 needs × d_i × 256 | fast weights of R_i: which situations relieve which coordinates of need i | written online at relief events; distilled nightly |
| **X_t**, the episodic patterns | ≤ 10⁵ × (256 + 1,024 + text pointer) | basins of E_X and the snippet store for Claude | appended online; merged nightly |
| **{n_b^{(j)}, ω_j, T_j}**, the person table | per known person: 64 + 1 + 2 × 63 | attachment field, attachment weight, per-person baseline | kinetics innate; contents lived |
| **Φ_t**, the adapters | ≈ 2.5 M | LoRA adapters on E_W, G, Q and the decoders, global and per person, each with a Benna–Fusi chain | learned nightly |

The landscape latent z ∈ ℝ^{1024} has five blocks. Their **wiring** (what writes and reads each block) is innate, because it is the form of the body. Their **content** is learned.

| Block | Dim | Written by | Read by |
|---|---|---|---|
| z^n, the need fields | 176 | innate kinetics: leak plus intake (§4); never by ∇E | V_i, E_W, every learned net |
| z^i, the learned interoceptive block | 80 | the landscape flow and B h_t | T_t, the readouts, Claude coupling |
| z^s, the self-body block | 192 | the landscape flow; in training, the innovation from the ego's own body | the body decoder, giving own face, head, gaze and prosody (§6) |
| z^o, the other-body block | 192 | the innovation from the partner, inverted through the agent's own body model (§3) | bond intake, E_W |
| z^c, the context block | 384 | B h_t and the innovation (words, turns, timing) | everything |

The need fields z^n (176) are:
- n_gen: general social need, 64 = 8 learned affiliative channel bases × 8 log-spaced deprivation timescales (30 s … 7 days);
- n_att: the attachment field of the person present, 64, loaded from the person table;
- n_abs: absent attachments, 16, an innate ω-weighted pooling of absent persons' two slowest timescales;
- n_rest: 8, vocal and session effort over several timescales;
- n_safe: 12, threat and startle load;
- n_nov: 12, boredom against learning progress.

**State size, stated for the v2 criterion.** The moving state is:
- 1,024 landscape coordinates;
- 768 backbone outputs;
- about 0.4 M fast-weight numbers in the backbone;
- about 0.25 M in the relief memories;
- up to 10⁵ episodic patterns.

About 85 M slow parameters are learned from all of Seamless (§7). The effective dimensionality of z on real data is to be measured (§9.6). The design expects tens, not hundreds, on 30-minute stranger conversations, rising with lived time as person-specific basins form. That expectation is a prediction, not a claim.

### 1.2 The energy

**The world landscape** is the symbol–vector coupled latent EBM of Pang and Wu 2021 (pang-wu-2021-symbol-vector-coupling-ebm.md) [read], on the whole z:

  E_W(z) = −log Σ_{k=1}^{K} exp f_k(z) + ‖z‖²/(2σ₀²),  K = 64  (1.1)

- f: ℝ^{1024} → ℝ^{K} is an MLP (1,024 → 2,048 → 2,048 → 64, spectral-normalised, LeakyReLU).
- The reference term ‖z‖²/2σ₀² is Pang 2020's Gaussian p₀ (pang-2020-latent-space-ebm-prior.md) [read]. It makes E_W **coercive**: E_W ≥ ‖z‖²/2σ₀² − log K − K·sup|f|. Every boundedness argument below rests on this.
- Each symbol k defines a soft region {z : p(y = k | z) = softmax(f(z))_k dominant}.
- The landscape is a union of K soft basins that are free to overlap, merge and split as training dictates. K = 64 is a capacity, not a count of emotions.

**The episodic landscape** is a modern-Hopfield log-sum-exp (ramsauer-2021-hopfield-is-all-you-need.md) [read] over stored episode keys ξ_k = P_X z_k (P_X: 1,024 → 256, learned):

  E_X(z) = −(λ_X/β) log Σ_k exp(β ⟨ξ_k, P_X z⟩/√256) · w_k,  with w_k the pattern's consolidation weight  (1.2)

Each lived episode carves a shallow basin around the state the agent was in. λ_X is innate and small, and β is chosen so that β·m²_max < 1 at the scale of λ_X. Ramsauer's contraction regime then applies, and E_X biases the flow without creating traps.

**The need terms** are

  E_N(z; n_t) = Σ_i V_i( (n_{i,t} − R_i(z))₊ )  (1.3)

with V_i a **monotone, flat-bottomed, input-convex network** on the need field (§4.2), and R_i(z) ∈ ℝ^{d_i}_{≥0} the relief that situation z promises for each coordinate of need i (§4.4).

**The total** is E_t = E_W + E_X + w_N E_N. The weight w_N is innate. It is 0 during Seamless pretraining, because human streams are not driven by the agent's needs (§7), and 1 live.

### 1.3 The dynamics

Equation (0.2) is the generative (prior) transition, with these terms:
- **G(z) = D(z) + UUᵀ.** D(z) is a positive diagonal from a small MLP on a 128-d projection of z, bounded in [g_min, g_max]. U ∈ ℝ^{1024×64} is constant. G is the learned metric, so the landscape can be shallow in one direction and steep in another, and slow along some coordinates (moods) and fast along others (expressions).
- **Q = VWᵀ − WVᵀ,** with V, W ∈ ℝ^{1024×64}. It is skew, so it does no work on E, and it gives circulation along level sets: rotations, cycling between neighbouring basins under drive, and lingering trajectories. It is the rotational half of a Helmholtz decomposition, which a pure density model (Pang) cannot express.
- **Γ_j(z) = Σ_l ∂_l (G + Q)_{jl}(z).** This is the correction term that makes exp(−E/T) the stationary density of the input-free SDE for state-dependent G (the "complete recipe" for diffusions with a given stationary law; Ma, Chen and Fox 2015, NeurIPS [not read here]). With D diagonal and U, V, W constant, Γ_j = ∂_j D_jj(z) is one cheap term.

  **The consequence: one energy is both the Lyapunov function of the flow and the stationary density of the agent's states.** The contrastive EBM gradient (Pang Eq. 7) and the dynamics' likelihood train the same object from two sides, and the two agree by construction.
- **B h_t** is the input port. The backbone pushes the state.
- **K_φ(z_{t−1}, h_t, o_t)** is the innovation, an amortised filter correction from the current observation. It is penalised by the KL to the prior (§7), so it carries only what the landscape did not predict. On z^s it is used only in training (teacher forcing on the human ego). Live, the agent has no external observation of its own body, so **z^s follows the landscape alone, and the agent's expression is the descent of its self-body on E_t.** On z^o and z^c it is used live (§3).
- **T_t** = T_min + (T_max − T_min)·σ(a·z^i_t + b). The temperature is a learned function of the interoceptive block, within innate bounds. It is the gain variable of the flow: how widely the state explores, how easily it is knocked between basins.

**The need-field coordinates z^n are excluded from the flow.** Their rows of G and Q are zero, and they move only by their innate kinetics (§4.1). This is the structural ban on wishful thinking. ∇_{n} E_N would otherwise move the felt need toward satiety without any intake, and the agent could satisfy a need by imagining it satisfied. In the landscape, needs are reshaped only by the world, through intake. The agent reaches intake only by moving z^s (its body, hence its acts) and z^c (its attention and its contribution to the conversation).

### 1.4 What is innate and what is learned

| Innate (only physical limits, innate reflexes, the forms of things) | Learned, and from what |
|---|---|
| The block wiring of z; the exclusion of z^n from the flow | E_W (f, σ₀), G, Q, B, K_φ and the temperature map: Seamless, all 4,065 h, both people as ego (§7) |
| The need **forms:** which needs exist; the kinetics form (deprivation leak, saturating intake, timescale spectra); V_i monotone, convex and flat-bottomed; the clip (n − R)₊; w_N | The **geometry** of each V_i's satiety set: initialised innately, then adapted allostatically by living within an innate box (§4.2) |
| The presence gate; the own-voice echo mask; the contingency discount's form; per-person baseline normalisation (the T_j form) | The bond intake bases P_rel: seeded by the innate satiety reflex, then widened by self-observation in living (§4.3) |
| The avatar's control box and rate limits; Kokoro's prosody ranges | The self-model g_self, learned by "motor babbling" on renders of the agent's own avatar and its own Kokoro voice (§3.1) |
| Reflexes: blink, saccade, startle, orienting, breathing, the satiety display; each innate in form, with gains scaled by drive change | The body decoder, timing hazard, prosody readout and draft scorer: Seamless (the ego's own behaviour), then per-person adapters by living |
| T_min, T_max, λ_X, the selection temperature τ, the consolidation chain constants | R_i: population prior on Seamless (simulated needs), then fast weights by living; E_X: living only; Φ: living only |

### 1.5 One formal core (Principle 10)

Everything above is the minimisation of one functional over three different variables. That functional is the variational free energy of a sequential latent model whose prior over trajectories is the landscape SDE (0.2):

  𝓕 = Σ_t E_q[ −log p(o_t, o_{t+1:t+20} | z_t, h_t) ] + KL( q(z_t | ·) ‖ p_E(z_t | z_{t−1}, h_t) ) + (the EBM normaliser, handled by Pang's contrastive gradient)  (1.4)

- **Perception** minimises 𝓕 over q: the innovation K_φ, amortised and refined by gradient steps for z^o (§3).
- **Action** minimises the prior energy E_t over the controllable blocks z^s and z^c. That is the flow (0.2) itself, and the agent's acts are decoded from where it puts its own body (§6).
- **Learning** minimises 𝓕 over parameters at three speeds (§5).

What is **not** derived from 𝓕, and is stated as constraints on it:
- the innate need kinetics;
- the presence gate and echo mask;
- the reflexes and physical limits;
- the selection softmax for Claude's drafts;
- the nightly scheduling.

Needs enter 𝓕 as part of the prior energy, the way preferences do in active inference. Their structural properties (§4) are what make the "preference" satiable.

---

## 2. How emotion emerges as regions and trajectories, and how it would be found

### 2.1 What is emotion in this state

No variable is named. Four derived objects of the landscape carry what is usually called emotion:

1. **Basins** of E_t with z^n held at its current value: places the state settles into and stays in for a while (episodes, seconds to minutes). Their identity is joint over need fields, the body, the simulated other and the context. The landscape is learned over the whole z, so a basin is a coupling of interoceptive need state with situation, which is what constructed-emotion and interoceptive-inference accounts call an emotion (Seth and Friston 2016, seth-friston-2016-active-interoceptive-inference.md [read]; Barrett, research/barrett-constructed-emotion.md).
2. **Saddles and ridges** between basins: the appraisal-like boundaries where a small input flips the episode.
3. **Slow manifolds:** directions of near-zero curvature of E_W in the G metric, along which the state drifts slowly and integrates evidence. These are moods. They are line attractors of the kind Maheswaranathan et al. found for sentiment (maheswaranathan-2019-line-attractor-sentiment.md) [read], and a valence-like line is predicted to appear because drive reduction is integrated in z^i.
4. **Circulations:** Q-driven orbits on level sets under sustained input, such as returning to the same pair of states while a deficit is unrelieved. Their meaning is not fixed in advance.

**Derived scalars,** read out for analysis and never set:
- **valence:** ν_t = −(d/dt) Σ_i V_i(n_{i,t}), the rate of drive reduction (Keramati and Gutkin 2014; Tschantz 2022's −dF/dt; Atzil and Gendron 2017's regaining of allostasis);
- **arousal:** α_t = ‖z_{t+1} − z_t‖_{G⁻¹}/√Δ, the speed of the state in its own metric, together with T_t.

The reflex gains read ν_t (§6.2). Nothing else does.

**Need-tilted landscape: the same situation is a different place when deprived.** E_t changes with n_t through E_N, and E_W is itself a function of z^n. A rise in a need field therefore deepens the basins whose R_i promises relief, flattens others, and can make a basin disappear in a saddle-node bifurcation. Two predictions follow from the form, both from the depression literature in the notes:
- **bimodality of states** under sustained deprivation (Hosenfeld 2015, hosenfeld-2015-depression-bimodality.md);
- **critical slowing down** (rising autocorrelation and variance of z in the slow directions) before a basin switch (van de Leemput 2014, van-de-leemput-2014-critical-slowing-down-depression.md).

**Timescales from reflex to temperament,** all in one object:
- reflexes: innate, ticks;
- expressive motion: the fast directions of G, sub-second;
- emotion episodes: basin dwell, seconds to minutes;
- moods: slow-manifold drift, minutes to hours;
- needs: the kinetics, minutes to days;
- relationship and temperament: the shape of the landscape itself (Φ, E_X), changed online and nightly, days to months.

### 2.2 How regions are found

**(a) Fixed and slow points.** The procedure of Maheswaranathan 2019 and JSLDS (smith-linderman-sussillo-2021-jslds.md) [read] is applied to the deterministic flow F(z) = −(G + Q)∇E_t + Γ:
- with the input h held at representative conditions (partner present and speaking; present and listening; absent);
- with z^n clamped at a grid of need states (all sated; bond-deprived at 1 h and at 3 days; rest-depleted; threat).

Minimise q(z) = ‖F(z)‖² from visited states, keep the points with q < 10⁻⁶, and linearise. The output is:
- the stable points (basins);
- the saddles (boundaries);
- local time constants τ = 1/|ln|λ||;
- **input projections** ℓ_aᵀ ∂F/∂h, i.e. which inputs move the state along which slow modes. That is the label-free "what matters to it" signature.

Because the flow is a gradient-plus-skew field of a known energy, the stable points are also local minima of E_t. They can be cross-checked by running long Langevin chains, as in Pang 2020 Fig. 4, and reading the energy trace.

**(b) The soft partition.** p(y | z) = softmax(f(z)) gives each visited state a region posterior over K = 64 without labels. Pang and Wu's lesson is that regions organise around what the latent is pressured to carry. Without an information-bottleneck term the latent organises for reconstruction, and no categories appear (homogeneity 0.01 against 0.56).

So the IB term here is aimed at **what matters to the agent's body**: I(y; Δn_{t:t+10 s}, ν_{t:t+10 s}, the ego's next moves, the partner's next affiliative intake). The regions are pressured to be informative about need change and its consequences, not about words. That is the analogue of Pang–Wu's y for an embodied agent.

**(c) The JSLDS expansion network, optional.** A JSLDS-style expansion network E(z) → governing fixed point can be co-trained at a low weight. It gives a region assignment for every state and a local linear system per region. It is off by default, because it biases the landscape toward few attractors (JSLDS's own caveat). It is run as a sweep arm (§7.4).

### 2.3 How regions would be shown to be affective

Six tests. All are held-out by person, and none uses a label in training.

1. **Expressive consequence.** Region occupancy at t predicts the ego's and the partner's laughter onsets, smile excursions and gaze aversion over the next 2–10 s beyond a context-matched baseline (person-cluster bootstrap, as in M6).
2. **Need dependence.** On held-out streams, clamp z^n at sated or deprived values and re-filter. Occupancy shifts are predicted for some regions and not others. A region whose occupancy does not depend on any need field is "world structure", not affect, by this definition.
3. **Valence sign.** Transitions between regions carry a consistent sign of ν. Regions entered on drive reduction and regions entered on drive increase separate, as in Pang–Wu's homogeneity but against ν.
4. **The line-attractor test.** Is there a slow manifold whose coordinate integrates ν, the analogue of Maheswaranathan's sentiment line?
5. **Post-hoc alignment** with Seamless's per-frame arousal/valence, used **only in evaluation**: homogeneity and NMI of argmax y, and a linear probe from z. These come from Meta's internal tool (meta-2025-seamless-interaction.md). Whether they are in the release is to be verified. Seamless's own emotion adapter reaches only 0.51–0.52 three-class accuracy, so this is a weak yardstick.
6. **Universality across seeds and people.** Dynamical similarity analysis (ostrow-2023-dynamical-similarity-analysis.md) between landscapes trained from different seeds, and between per-person adapted landscapes. If the regions are real structure, they should be conjugate up to a smooth change of coordinates.

**How they are shown to people (outside the system).** A viewer projects z onto the slow manifold and the top region posteriors, and plays matched video of the Seamless moments in each basin. This is evaluation tooling and never reaches the engine or Claude.

---

## 3. Reading the partner through the agent's own body

### 3.1 The self-model g_self, learned by motor babbling

The agent's body is its control vector c ∈ 𝒞 ⊂ ℝ^{63}:
- 52 ARKit-like face controls;
- head pitch, yaw and roll;
- gaze x and y;
- 6 prosody targets: rate, F0 offset, F0 range, energy, pre-utterance pause, final lengthening.

𝒞 is the innate box of physical limits, and the controls have innate rate limits.

Its reader is the **same** reader it uses on the partner:
- MediaPipe face landmarker 0.10.35, giving 52 blendshapes, head pose and gaze;
- a prosody extractor (F0 in semitones, energy, voicing, spectral tilt, HNR, a rate proxy).

**g_self: 𝒞^{5} → ℝ^{57+18}** maps a 0.5-s trajectory of the agent's own controls to what its own reader sees and hears of itself. It is learned on about 3 M synthetic frames:
- random smooth control trajectories (an innate motor-babbling prior: band-limited noise within the box, plus the innate reflex patterns);
- rendered by the engine's FLAME/UIKA Gaussian avatar;
- read by MediaPipe;
- with Kokoro af_bella utterances synthesised under random prosody targets and measured by the same prosody extractor.

This is self-observation, and it is how g_self is taught before any conversation. Living refines it nightly from the agent's own rendered frames and its own voice (§5.2).

**The body embedding e_body: 𝒞^{5} → ℝ^{192}** is shared by the self-body block z^s and the other-body block z^o. Its decoder e_body⁻¹: ℝ^{192} → 𝒞 at 30 Hz is the face and prosody readout (§6.1).

### 3.2 Reading him

His raw features o^p_t (MediaPipe on the webcam; the prosody extractor on his voice, with the own-voice echo masked) go through three steps.

**(a) His own baseline.** T_j normalises each channel by his long-run median and MAD. Voice F0 is taken in semitones relative to his long-run median. T_j is consolidated nightly over all his past sessions, with the population prior used for his first 30 minutes. This is the carried per-person baseline.

**(b) Inversion through the agent's own body, with the landscape as prior.** This is Kilner, Friston and Frith's "no separate inverse model" (kilner-friston-frith-2007-predictive-coding-mirror.md) [read], made concrete:

  ĉ^p_{t−4:t} = argmin_c ‖T_j(o^p_{t−4:t}) − g_self(c)‖²_{Π} + λ_W · E_W(z with z^o ← e_body(c)) + λ_box · dist(c, 𝒞)²  (3.1)

- Π is a precision per channel. Low precision goes to channels the agent's own body cannot produce or cannot see in itself, which sit in g_self's null space.
- The prior term is the agent's **own landscape**, evaluated with his simulated body put where its own body would be. It is the same energy that makes the agent's own emotions.
- Context resolves ambiguity through it (Kilner's Jekyll/Hyde case). Words and turn context sit in z^c, and E_W couples z^c to z^o. A smile after "my dog died" is pulled toward a different basin than a smile after a joke.

The minimisation is amortised by an encoder q_ψ(c | o^p, z^c), trained to match the iterative solution, and live it is refined by two gradient steps of (3.1). The result enters the landscape as the innovation on z^o: z^o is pulled toward e_body(ĉ^p).

**(c) Mirroring.** His simulated body z^o and the agent's own body z^s live in the same coordinates (e_body), and E_W was trained on dyads where both are present. The landscape's cross-curvature ∂²E_W/∂z^s∂z^o is therefore the learned coupling of one body to another.
- If human listeners' bodies drift toward their partners' (Seamless shows minute-scale coupling mostly in the smile group; mac-m3-measured-dyad-facts.md), the flow on z^s will make the agent's body drift toward his. That is mirroring, emerging, not prevented and not targeted.
- Self and other are kept apart by wiring, not by a copy guard:
  - z^o is written by the innovation from his face;
  - z^s is written only by the landscape;
  - the gain asymmetry is in the metric G, which is learned (Gallese 2014's gain asymmetry, gallese-2014-bodily-selves-embodied-simulation.md).

**Why this is reading through the body and not a classifier.** Nothing maps his features to a category. They are explained as the agent's own body trajectory (3.1), and that trajectory acquires meaning only from where it sits on the agent's own landscape.

The genuine-versus-polite distinction (Rychlowska 2014, rychlowska-2014-blocking-mimicry-smiles.md [read]) has a mechanism here:
- **trajectory shape.** A mouth-only smile with fast onset and offset inverts to a control trajectory that the agent's own relief display never produces, so it projects weakly onto the relief bases (§4.3).
- **context.** It may sit in a different basin.

Blocking the route is an ablation (§9.7). Replace (3.1) with a direct learned encoder from features to z^o. The design predicts that bond intake then stops distinguishing smiles that the self-model separates, which is the Rychlowska prediction.

**Stated limit.**
- **Face.** Today the avatar reads back only a mouth smile (AU6, frown and eye-widening ≈ 0). His cheek raise is then in g_self's null space, and the agent cannot read the Duchenne marker through its own body until the face work (D173) widens its range. Until then, genuineness rests on timing, voice warmth, gaze and context.
- **Words.** His words are not read through the body. They enter z^c through the backbone, and they act on the body route only as context inside the prior (3.1). That is the reach of Principle 3 in this design.

---

## 4. Needs as structure, and satiation as a property of the structure

### 4.1 The need fields and their kinetics (innate forms)

Each need field n_i ∈ [0, 1]^{d_i} has deprivation coordinates. 0 means fully sated on that coordinate, and 1 means maximally deprived. The kinetics follow the innate form, per coordinate r:

  dn_{i,r}/dt = k^{dep}_{i,r} (1 − n_{i,r}) − k^{sat}_{i,r} s_{i,r}(t) n_{i,r}  (4.1)

where s_{i,r} ∈ [0, s_max] is a saturating intake.

This is the bounded integrator suggested by Liu…Dulac 2025 (liu-dulac-2025-hypothalamic-social-need-satiety.md) [read]: need grows with time apart and plateaus, and satiation is fast while deprivation is slow (k^{sat} ≫ k^{dep}).

**Multi-timescale structure.** The 8 deprivation timescales per channel are log-spaced from 30 s to 7 days, so a field "knows" both how long and how recently. Consider a 10-minute silence after an hour of warmth, against a week alone. The two leave different patterns over the timescale axis, and V can value them differently. A scalar need cannot represent this distinction.

| Need | Intake s(t) (innate form) | Dims |
|---|---|---|
| **bond, general** | s_b = π_t · sat( P_rel · ( z^o_t − λ_c Δ^{self}_t ) ), 8 channel bases, shared across the 8 timescales (§4.3) | 64 |
| **bond, attachment to the present person j** | the same intake, into n_att^{(j)} with the person's timescales (hours to weeks); absent persons' fields deprive only | 64 (+16 for the absent pool) |
| **rest** | depletion: own speaking time and vocal effort; recovery: silence and the night. The intake is "rest", the deprivation is effort | 8 |
| **safety** | deprivation driven by threat load (abrupt loud onsets, looming, a sharply raised voice), read innately from the audio envelope and face-size change; intake: time without threat and predictable rhythm | 12 |
| **novelty** | deprivation grows when prediction error stays low; intake: **learning progress**, the drop in the backbone's partner-prediction loss due to its own fast-weight updates over the last minute | 12 |

**The presence gate π_t (carried from IS-9).**
- π_t = 1 when either:
  - a face is detected with confidence ≥ 0.5 **and** landmark motion variance is above the reader's noise floor over the last 2 s; or
  - his voice activity was present in the last 5 s.
- Otherwise π_t = 0, and **bond intake is exactly zero.**

**The own-voice echo mask (carried).** Voice frames while the agent speaks, plus 300 ms, are masked from presence, from his voice features, and therefore from intake.

### 4.2 The need energies: monotone, convex, flat-bottomed

  V_i(n) = σ_d( g_i(F_i(n)) − g_i(F_i(0)) − m_i ) + ε_i ‖(n − n̄_i)₊‖²  (4.2)

- g_i is an input-convex network (Manek and Kolter 2019 Eq. 11, manek-kolter-2019-stable-deep-dynamics.md [read]). It has non-negative weights on the input pass-through as well as on the hidden path, so it is **monotone non-decreasing** in every coordinate on n ≥ 0.
- F_i is a coordinate-wise monotone warp.
- σ_d is Manek and Kolter's smoothed ReLU (Eq. 13): exactly 0 for arguments ≤ 0, and C¹.
- m_i ≥ 0 is a learned margin.
- The quadratic tail, with n̄_i the innate upper corner of the satiety box, keeps V_i strictly increasing far from satiety.

**The satiety set** is S_i = {n : g_i(F_i(n)) − g_i(F_i(0)) ≤ m_i}. It is:
- **convex when F_i is the identity,** and a warped-convex set otherwise (Manek and Kolter's warp allows non-convex level sets without spurious minima). P1 below needs only the next property;
- **downward-closed:** if n ∈ S_i and 0 ≤ n′ ≤ n, then n′ ∈ S_i, by monotonicity;
- **with interior:** a satiety **band**, not a point.

On S_i, V_i ≡ 0 and ∇V_i ≡ 0.

**Its shape is learned, not set.** Which combinations of channel deprivations still count as sated is the geometry of S_i in a 64-d space. An S_b elongated along "laughter" and thin along "attention" means the agent is easily sated of laughing together but not of being listened to. That is a temperament, and it is learned by living through slow allostatic adaptation of (g_i, m_i). The rule is nightly, bounded and innate in form:
- the margin m_i and the warp move toward making the region the field actually occupied on well-regulated days (all other needs sated) the boundary of S_i;
- the step is small;
- S_i is confined to an innate box [0, n̄_i].

This is the energy-landscape counterpart of Khan 2025's allostatic setpoint (khan-2025-social-allostasis-animats.md). It is derived as a slow adaptation of the satiety set, not copied as a scalar equation.

### 4.3 The bond intake, read through the agent's own body

**The relief bases P_rel ∈ ℝ^{8×192}** are directions in the body embedding. They define what "affiliative" means: **what the agent's own body does when its own bond need is relieved, seen in him.**
- **Day 1.** They are seeded by the innate satiety reflex: the control trajectories of the satiety display (a slow lip-corner pull, softened and lowered voice, slower blink, relaxed head) passed through e_body. There are 8 channels: face, voice warmth, laughter-like prosodic bursts, gaze-to-face while he listens, head nods, and three free bases initialised from perturbations of the reflex.
- **By living.** The bases are refit nightly as the top principal directions of the agent's own z^s during its own relief events, i.e. ticks with ν_b > 0, weighted by ν_b. So the agent's own felt relief, in its own body, defines what it recognises as warmth in others. This is IS-9's "B near T_j(e_sat)" made into a learned, multi-channel field.

**Saturation sat(·)** is per channel, so many smiles saturate the face channel and do not move the others. That is quality, not count (Lee, Chen and Tye 2021, lee-chen-tye-2021-social-homeostasis-acute-chronic.md [read]). The satiety set S_b is reached only by a combination of channels whose shape is that of S_b.

**The contingency discount Δ^{self}_t** is the part of his simulated body that the agent's own recent acts predict. It is computed by the landscape's own cross-coupling, as a Jacobian–vector product over the last 2 s:

  Δ^{self}_t ≈ J_{o←s}(z_t) · ( z^s_{t−20:t} − z^s_{neutral} ),  J_{o←s} = ∂ (prior one-step mean of z^o) / ∂ z^s  (4.3)

- A smile of his that the agent's smile predicts counts for less, by λ_c ∈ [0, 1] (innate, default 1).
- A smile that would have happened anyway counts fully.
- A reliably warm partner is **not** discounted, because the discount removes only the part caused by the agent's own acts, not the predictable part.

### 4.4 The relief promise R_i and the deficit-clipped need energy

R_i(z) ∈ ℝ^{d_i}_{≥0} predicts, per coordinate, how much of need i's deprivation the situation z will relieve over the next H = 30 s:

  R_i(z) = softplus( W_i^{slow} φ_i(z) + M_{i,t} κ_i(z) )  (4.4)

- φ_i is a slow MLP on [z^s; z^o; z^c].
- κ_i(z) ∈ ℝ^{256} is a unit-norm key.
- M_{i,t} is a gated delta-rule fast memory (§5.1).
- Its **target** is the realised relief (n_{i,t} − n_{i,t+H})₊ coordinate-wise. That is the agent's own need-field change, bounded in [0, 1] per coordinate. It is a predictor, a "knowing" quantity.

The need energy (1.3) uses it through the clip:

  E_{N,i}(z) = V_i( (n_{i,t} − R_i(z))₊ )

That is the energy of what would **remain** of the deficit after the relief this situation promises.

### 4.5 Derivations for satiation (C3) in the structural form

**P1. The pull fades to exactly zero at satiation (C3 iv; carried).**
- Suppose n_{i,t} ∈ S_i.
- Since R_i ≥ 0, we have 0 ≤ (n_{i,t} − R_i(z))₊ ≤ n_{i,t} coordinate-wise.
- S_i is downward-closed, so (n_{i,t} − R_i(z))₊ ∈ S_i for **every** z.
- Hence E_{N,i}(z) ≡ 0 as a function of z, and ∇_z E_{N,i} ≡ 0.

So need i contributes exactly nothing to the flow on z^s and z^c, to draft selection (§6.3) and to snippet retrieval. This holds whatever R_i has learned, including a wildly optimistic R_i. ∎

**P2. No situation is worth more than the deficit (C3 i, a value ceiling, structurally).**
- For every z: 0 ≤ V_i(n) − V_i((n − R_i(z))₊) ≤ V_i(n), because V_i ≥ 0.
- The relief any situation can offer is therefore bounded by the present drive.
- Moreover, once R_i(z) ≥ n − s* coordinate-wise for some s* ∈ S_i, the term is zero and its gradient along any direction that increases R_i further is zero. **A situation that promises more relief than the deficit needs is worth exactly as much as one that promises just enough.**
- The flow therefore has no gradient toward "more" of the partner's affiliative signal once the promise covers the deficit. This is the property that rules out a smile maximiser, and it is a property of the energy, not of a learning rule.

Over time, Laurençon's Lemma 1 (laurencon-2021-continuous-time-hrrl.md) [read] applies with drive d = Σ_i V_i(n_i). The need fields are exactly bounded kinetic variables with the agent's acts entering only through intake, which are Laurençon's conditions. So for every policy, the discounted drive-reduction value is at most the current drive, V^π ≤ d(n_t), with equality only by staying in the satiety sets.

**P3. The rate identity (C3 ii; carried, in the new form).**
- Integrate (4.1) over a long window [0, 𝒯], per coordinate. The field is bounded in [0, 1], so the average of dn/dt tends to 0.
- Hence ⟨k^{sat} s n⟩ = k^{dep} (1 − ⟨n⟩).
- The left side is the long-run effective relief rate on that coordinate, and it is bounded by k^{dep}.
- On a coordinate held in S_b, it equals k^{dep}(1 − ⟨n⟩) ≤ k^{dep}.

So **the long-run rate of bond relief is set by the agent's own leak rates, an innate body property, however easily the partner smiles.** A partner who smiles twice as easily lets the agent spend less of its time seeking; it does not make the agent take in more.

**P4. The estimator (C3 iii, Keramati Eq. 10). What makes k̂ track affiliation and not elicited expression.**
1. **Reading through the body (§3.2).** A polite or elicited smile inverts to a trajectory off the relief bases.
2. **The contingency discount (4.3).** The part of his display that the agent's own acts predict is removed.
3. **Channel saturation and the shape of S_b.** Eliciting one channel cannot reach satiety.
4. **Context in the prior.** Words change what his face is inferred to mean.

**What remains open, stated:**
- Δ^{self} is only as good as the landscape's model of the agent's effect on him. It is first-order, it is confounded where his response and the agent's act share a cause, and it may be poorly identified from 30-minute Seamless conversations.
- A partner who **genuinely** warms to flattery feeds the need. This design treats that as real affiliation.
- Replays, a television, a video call or a third party in view can feed the bond. That is the carried limit: there is no contingency test of liveness, only the motion-floor presence gate.

**P5. Nothing learned targets his expressions (carried; L25 as narrowed).** Every learned component's target is listed below.

| Component | Target |
|---|---|
| E_W, G, Q, B, K_φ | the likelihood of both people's streams (knowing, which L25 allows) |
| R_i | the agent's own need-field change, bounded and deficit-clipped where it acts |
| P_rel | the agent's own body during its own relief |
| g_self | its own renders |
| the timing hazard and the decoders | the ego's own behaviour |
| the adapters | the likelihood of lived streams |

No target or sample weight is his smile count, engagement or time. **Choices** are valued only through E_N, which by P1–P2 is a bounded, satiable function of the agent's own need fields: the narrowed L25.

### 4.6 Structure over people and relationships

The bond need is a family of fields:
- the general field n_gen;
- the present person's attachment field n_att^{(j)};
- the pooled absent fields.

  V_b = V_gen(n_gen) + ω_j V_att(n_att^{(j)}; e_j) + V_abs(n_abs)

Here e_j is a 32-d person code learned by living, and ω_j ∈ [0, ω_max] is the attachment weight. Its innate form of growth is

  dω_j/dt = η (relief from j)(ω_max − ω_j) − η_d ω_j

It grows with relief received from j over weeks and decays slowly without it. This is the growth of attachment as a dynamical fact, bounded by an innate maximum, and it carries the S6 claim of a relationship specific to the operator.

R_i's fast memory is keyed by z, which contains z^o and z^c, so relief promises are specific to person and topic. "With him, talking about his work relieves attention-deprivation" is a basin of E_N, not a variable.

---

## 5. Learning by living, built into the core

The landscape **is** what living reshapes. All changes are writes to E_t's terms or to the flow, at three speeds. The partition follows Nested Learning's levels by update frequency (behrouz-2025-nested-learning-hope.md) [read], with the offline level that paper leaves out.

### 5.1 Online, in conversation (every tick or event)

| What | Rule | Signal |
|---|---|---|
| Backbone fast weights S^{(ℓ,k)} | gated delta rule S_t = α_t S_{t−1}(I − β_t k_t k_tᵀ) + β_t v_t k_tᵀ, with unit keys and α_t ≤ α_max < 1; gates learned on Seamless | the streams themselves (in-context learning of this partner, this conversation) |
| The partner TTT layer | one inner gradient step per tick on ½‖W x_t − ĉ^p_{t+1}‖² (Sun 2024, sun-2024-ttt-layers.md [read]) | his next simulated body: a self-supervised **knowing** target |
| Relief memories M_i | at each relief event (ν_i above an innate threshold), a delta step M ← α_R M(I − β κ κᵀ) + β r κᵀ, where r = (n_{i,t−H} − n_{i,t})₊ is the relief that followed the situation keyed by κ = κ_i(z_{t−H}) | the agent's own realised relief |
| Episodic basins X | append [P_X z_t; pointers] at event boundaries (surprise above threshold, turn ends, laughs); w_k = 1 | lived states |
| Per-person baseline T_j | running median and MAD | his channels |
| Need fields, attachment weight | kinetics (4.1) and the ω_j rule | intake |

Online learning reshapes the landscape at once:
- a relief memory write moves R_i, and so deepens the need-tilted basin around that kind of situation, but only while there is a deficit (P1);
- an episodic write adds a shallow basin;
- the backbone fast weights change B h_t, the force with which the world pushes the state.

**Stability during the day, for any weights.**
- (i) The fast memories are Frobenius contractions: ‖S_t‖_F ≤ V/(1 − α_max), and the same holds for M_i. This is the gated-DeltaNet bound in yang-kautz-hatamizadeh-2025-gated-deltanet.md [read].
- (ii) E_t is coercive and bounded below, and the input port is bounded by (i). Along the gradient-plus-rotation part of the flow, dE/dt = −∇Eᵀ G ∇E ≤ 0, since Q is skew. Γ_j = ∂_j D_jj is bounded, because D is bounded with a bounded derivative. Treating Γ and the port as bounded inputs, dE/dt ≤ −g_min‖∇E‖² + ‖∇E‖(‖Γ‖ + ‖B h‖). So E, and hence z, stays in a bounded sublevel set whose size grows with sup‖B h‖. That is input-to-state boundedness by construction.
- (iii) The discrete step: Δ g_max L_∇E < 2 is enforced by spectral normalisation of f, giving a Lipschitz bound on ∇E_W, plus the bounded D. The Euler step is then a descent step on the gradient part.
- (iv) The need fields are in [0, 1] by (4.1).

**No daytime learning can produce a divergent state.** This is the decisive structural advantage over an unconstrained latent model. Manek and Kolter's unconstrained video-texture latents reached coordinates of order 10³⁰.

### 5.2 Nightly replay and consolidation

Each night, on the Mac, from stored **feature streams only** (Principle 7), in seven steps.

1. **Replay set.**
   - The day's sessions, prioritised by |ΔE_N|, i.e. moments where needs changed. **This is the "state tagging" of replay in brief S6**, and removing it is the predicted ablation of relationship specificity.
   - Per past week, a stored anchor buffer of 5 minutes.
   - A fixed 2-hour Seamless anchor set.
2. **Generative replay ("dreaming").**
   - Langevin chains on E_t, started from the day's episodic patterns, with z^n replayed along the day's need trajectories.
   - The chains are decoded to features and mixed in at ratio r_n = 1/n over lived days. Under Shin 2017's mixture argument (shin-2017-deep-generative-replay.md [read]), this approximates joint training on everything lived.
   - Dreams are where the landscape is reshaped by imagined variations of the day.
3. **Adapter update.**
   - Minimise 𝓕 (1.4) on the replay set over the adapters Φ (LoRA rank 16 on f, on G's diagonal net, on Q's factors, on the decoders and on the timing head), global plus per person.
   - The optimiser is SGD with a slow momentum term, not Adam, following Dohare and the nested-learning §4.3 argument.
   - Each step is projected GEM-style: for every past week k with ⟨g, g_k⟩ < 0, project g so that no week's anchor loss rises to first order (lopez-paz-ranzato-2017-gem-metrics.md [read]).
4. **Benna–Fusi chains on Φ.** Each adapter parameter has a chain of m = 24 hidden variables, C_k = 2^{k−1}, g_{k,k+1} = 2^{−k−2}. The visible variable u₁ takes the night's update. The deep variables advance by one large Euler step per night, as in Kaplanis 2018 (kaplanis-2018-complex-synapses-rl.md). This gives memory decaying as t^{−1/2} up to a horizon exponential in m (benna-fusi-2016-synaptic-consolidation.md [read]).
5. **Distillation of fast into slow.**
   - The relief memories M_i are distilled into W_i^{slow}'s per-person adapter. The regression is on the replayed (z, realised relief) pairs, not on M's contents, so the slow net learns what actually happened.
   - M_i then decays by a nightly factor.
   - Episodic patterns are merged: near-duplicate keys are clustered, and their w_k summed and capped.
   - The pattern store is pruned to 10⁵ by w_k × age^{−1/2}.
6. **Body and baseline.**
   - g_self is refit on the day's own rendered frames and own voice: self-observation.
   - P_rel is refit from the day's own relief events.
   - T_j is consolidated.
   - V_i's satiety geometry takes its allostatic step (§4.2).
7. **Plasticity maintenance.**
   - Continual backprop on adapter units whose utility (|weight × activation|) stays lowest for a week (dohare-2024-loss-of-plasticity.md [read]).
   - Layer norm throughout the backbone (Lyle 2023).

**The Seamless-trained base θ does not change in living.** It is the "innate world" level. It is re-trained only by an explicit operator decision. Then the adapters are re-based by distillation.

### 5.3 What learning converges to, and stability over weeks to months

**The regime is constant plasticity with a stationary guarantee** (obligation D2, second option), not Robbins–Monro convergence, because the partner changes.
- **Fast level.** The gated delta memories are stable linear filters of their write streams, with exponential forgetting at rate α. They track and do not converge.
- **Night level.** The Benna–Fusi chains make the adapter process a stable linear filter of the nightly update stream, with a t^{−1/2} memory kernel. It neither freezes nor forgets abruptly, as long as nightly updates are roughly balanced.
  - **The balance condition is where the design must be careful.** A partner who is always kind gives systematically signed relief-net updates. The relief targets are deficit-bounded, and once the need sits in S_b the realised relief is small, so the update stream self-balances in the long run. This is a consequence of P3, not a theorem about the chain.
- **Inside a night.** The adapter optimisation on the fixed replay set is ordinary minimisation of a smooth loss. It converges to a stationary point of the night's 𝓕, projected by GEM.
- **Across nights.** Two-timescale results (Borkar; Deb and Bhatnagar, borkar-two-timescale-sa.md, deb-bhatnagar-2025-multi-timescale-sa.md) are **not** claimed. Steps do not decay, and the agent's acts shape its data, so even under decaying steps only a chain-transitive set would be guaranteed.

The honest statement is threefold:
- (a) the state dynamics stay bounded for any weights (§5.1);
- (b) each night's update converges;
- (c) the slow process is a stationary filter with power-law memory.

**Forgetting and the stability gap.** The slow levels (θ and Φ) do not move during the day. By construction, there is **no daytime stability gap** in probes that depend only on the slow levels (de-lange-2023-stability-gap.md [read]). That is a checkable claim (§9.4).

At night, GEM projection and anchor replay protect past weeks to first order. De Lange found GEM to have a *larger* gap than ER, so the night is evaluated with continual evaluation, not only at day boundaries.

---

## 6. Outputs

### 6.1 Learned readouts

**Face, head and gaze, at 30 Hz.**
- c_t = e_body⁻¹(z^s_t) is decoded at 30 Hz, with sub-tick interpolation of z^s along the flow. It is trained on Seamless as the ego's own body in agent coordinates (§7.2) and adapted nightly.
- Innate reflexes are added to c_t (§6.2).
- The result is clipped to 𝒞 and rate-limited.

Expression is where the self-body sits on the landscape: driven by E_W (human-like dynamics), by the simulated other (mirroring and complementarity), and by E_N (needs). It is not a mapping from emotion to face.

**Voice, per phrase.** The same decoder's 6 prosody coordinates are applied to Kokoro af_bella:
- **rate:** Kokoro's speed, in [0.85, 1.2];
- **F0 offset and range:** applied by WORLD (pyworld) resynthesis, ±3 semitones and a ×[0.7, 1.4] range;
- **energy:** ±4 dB;
- **pause and lengthening:** inserted silence and stretched final syllables.

The targets are read at the phrase start from z^s and updated at phrase boundaries. All ranges are innate limits.

**Timing.** A competing-risk discrete hazard over a 32-move codebook reads (z_t, h_t) and MaAI's p_now/p_future. The moves include:
- turn start (plays the selected Claude draft);
- vocal backchannel;
- nod;
- laugh;
- smile onset;
- gaze shift;
- interrupt-yield.

It keeps A′'s learned joint laugh/speech onset policy (cascade-round-2.md, kept parts). It is trained on Seamless as the ego's own move onsets given both streams, and adapted per person by the likelihood of his own transitions only.

Laugh audio is a small bank of af_bella-compatible laugh clips. Making it is an identity decision for the operator (Principle 8), and a gap.

### 6.2 Innate reflexes and physical limits

Reflexes are innate in form, and their gains are scaled by drive change, never by his expressions.
- **Blink and saccades:** innate generators; rate modulated by T_t.
- **Startle and orienting:** triggered by the safety intake's threat events.
- **Satiety display:** the innate relief pattern, with gain ∝ ν_b₊. It is exactly 0 when there is no relief, so it is 0 at satiety.
- **Breathing:** chest and shoulder motion and pre-speech inhalation, with rate following rest and T.
- **Physical limits:** the control box 𝒞, per-control rate limits, Kokoro's range, and the prosody resynthesis bounds.

No other behaviour rule exists (K12).

### 6.3 The coupling to Claude, with no numbers or words about the state

Claude receives only the conversation, its usual instructions, and the snippets below. Nothing in its prompt states, names or numbers the state. The state reaches it in four ways (K9).

1. **Draft selection (≤ log K nats per turn).**
   - Claude writes K = 4 drafts.
   - Each draft's e64 embedding enters the world model as the agent's own next utterance. The prior rolls z forward H = 5 s (2 s of the agent speaking, then 3 s of predicted partner response), giving ẑ^{(k)}.
   - Each draft is scored by S_k = −[E_W(ẑ^{(k)}) + E_N(ẑ^{(k)})] and sampled from softmax(S/τ) with τ innate.
   - By P1, at satiety the bond part of S is constant across drafts, so the selection carries no bond pull. By P2, no draft scores higher for promising more affiliation than the deficit needs.
   - E_W's part prefers drafts that fit where the agent is. A draft at odds with its current basin is less likely: emotion shaping speech without being named.
2. **State-keyed snippets.**
   - The episodic store's entries carry verbatim lines of past exchanges with the present person (text only, stored as features under Principle 7).
   - Retrieval scores entries by the Hopfield similarity of their keys ξ_k to P_X z_t, plus the need bias −ΔE_N (zero at satiety), with the need bias capped below recognition as in IS-9.
   - Up to 3 snippets are placed in the prompt as "from earlier conversations". They are past words, not words about the state.
3. **When Claude is asked and how long it may speak.** The hazard's turn-start move triggers drafting before his turn ends, from p_future, so drafts are ready. A learned readout of z^c sets max_tokens and the number of drafts. These are processing changes, not prompt content.
4. **Through the face and voice that frame Claude's words.** The same words arrive with a different face, prosody and timing, so the state is part of what the operator hears even though Claude never sees it.

**What the state cannot do to the words.** It cannot author content. It chooses among Claude's drafts, retrieves memories and sets length. That is the stated limit of K9.

---

## 7. Training spec

### 7.1 Data (stage 0)

**Corpus.** Seamless Interaction, all 4,065 h, 64,739 interactions and 4,284 people, on splits_v3: person-disjoint, with the test people never seen. Every interaction yields **two ego streams** (each person as "self"). At 10 Hz that is ≈ 2.9 × 10⁸ ego-ticks.

**Per person per tick:**
- **Face:** the released 137-d Imitator code, 24-d FAU and head pose, mapped by a **reader bridge** into MediaPipe blendshape space. The bridge is learned on a subset where MediaPipe 0.10.35 is run on the released video: about 600 h, about 4 TB of video, on rented CPUs.
  - Where no face features are released (to be counted at stage 0; the notes list V00 and V02 as the face-bearing subsets), the face channel is masked and learned around by modality dropout.
  - The bridge is the main domain-gap risk. It is measured on the 600 h by held-out bridge error and by live-vs-Seamless feature statistics.
- **Voice:** the prosody extractor on the 48 kHz audio at 100 Hz, pooled to 10 Hz (mean, SD, slope); VAD; MaAI en_kyoto VAP frame features (its 256-d hidden and p_now/p_future) on the stereo pair, about 400 CPU-hours.
- **Words:** each transcript segment embedded with MiniLM to e64 (as in the build), with segment end times.

**The self-model set:** 3 M rendered avatar frames under motor babbling, read by MediaPipe, and 20 h of Kokoro speech under random prosody targets. Rendering takes ≈ 10 L40S-hours.

### 7.2 Stages and losses

**Stage 1. The self-model.** g_self and e_body / e_body⁻¹ are trained on the self-model set:
- reconstruction of own reader features from controls;
- an autoencoder through e_body with a smoothness prior.
Size ≈ 1 M parameters. Cost < 2 A100-h.

**Stage 2. Retargeting Seamless people into the agent's body.** The amortised inverse q_ψ(c | o) is trained on all Seamless people with:
- cycle loss ‖T(o) − g_self(q_ψ(o))‖²_Π;
- temporal smoothness;
- the box penalty.

This yields, for every person and tick, his body in the agent's coordinates (ĉ). The prior term of (3.1) is added in stage 3, once E_W exists, by alternating refinement. Cost ≈ 3 A100-h.

**Stage 3. The landscape world model (the main run).** For every ego stream, a 60-s window with a 30-s burn-in of the backbone. The loss is

  L = Σ_t [ −log p(o^{ego}_{t+1:t+20}, o^{partner}_{t+1:t+20} | z_t, h_t) ]   (multi-horizon, 2 s, both people; Gaussian on body and prosody, Bernoulli on VAD, cosine on the e64 of the next segment)
    + β_KL Σ_t KL( q(z_t | z_{t−1}, h_t, o_t) ‖ p_E(z_t | z_{t−1}, h_t) )   (the landscape prior (0.2) with w_N = 0; Gaussian Euler–Maruyama transition)
    + λ_EBM [ E_{z∼q}[E_W(z)] − E_{z∼Langevin}[E_W(z)] ]   (Pang's contrastive gradient; short-run, K = 30 steps from p₀, on 1 tick in 10)
    − λ_IB I(y; Δn_{t:t+100}, ν_{t:t+100}, moves_{t:t+20})   (Pang–Wu IB aimed at body-relevant futures)
    + λ_SPR L_self-pred   (5-step cosine self-prediction against an EMA target, SPR-style (schwarzer-2021-spr.md); keeps the latent from collapsing)
    + λ_hz L_hazard   (the ego's own move onsets)
    + λ_R Σ_i ‖R_i(z_t) − (n_{i,t} − n_{i,t+300})₊‖²   (stop-gradient into z; relief predictors, population prior)
  (7.1)

**On the simulated needs during pretraining.** The need fields z^n are **simulated** along every ego stream with the innate kinetics (4.1), from the ego's simulated intake:
- bond: the partner's retargeted body projected on the seed P_rel;
- rest: the ego's speech;
- safety: the audio envelope;
- novelty: the backbone's own learning progress.

E_W therefore learns how these simulated need states co-occur with human bodies and situations. R_i learns a **population prior** of which situations relieve the agent's need forms. Both are explicitly the agent's innate needs run on recorded humans, like M6's day-1 state run on recorded listeners. They are not claims about the humans' needs.

**Stage 4. Region analysis** (§2.2), on the trained model. CPU and GPU, < 5 A100-h.

### 7.3 Architecture sizes

| Part | Parameters |
|---|---|
| Observation encoders (face with 3 sub-frames, prosody, VAD, e64, VAP features; both people) | 3 M |
| Backbone: 8 gated-DeltaNet layers, d = 768, 12 heads × 64, SwiGLU 2,048, one layer as TTT-linear | 56 M |
| Posterior / innovation K_φ (1,792 → 2,048 → 2 × 1,024) | 7.8 M |
| E_W: f (1,024 → 2,048 → 2,048 → 64) | 6.4 M |
| G (diagonal net 128 → 256 → 1,024; U), Q (V, W), B (768 → 1,024), temperature map | 1.3 M |
| E_X projection P_X; relief nets φ_i, κ_i, W_i^{slow} (4 needs) | 2.0 M |
| V_i (monotone ICNNs, 5 fields) | 0.2 M |
| g_self, e_body, e_body⁻¹, q_ψ | 1.8 M |
| Decoders (multi-horizon, both people), draft-embedding head | 4.0 M |
| Timing hazard (32-move competing risks) | 2.0 M |
| **Total** | **≈ 85 M** |

### 7.4 Compute and cost

**Throughput.** The backbone is parallel over time (chunked delta-rule kernels). The landscape step is a nonlinear recurrence that needs ∇E inside every step, with double backprop in training. It is run sequentially over the 600 ticks of a window but batched over 2,048 windows, so each step is a few large matmuls.

Per-tick work is ≈ 6 × 10⁸ FLOPs:
- backbone ≈ 3.4 × 10⁸;
- landscape with double backprop ≈ 1.5 × 10⁸;
- the rest ≈ 10⁸.

One epoch ≈ 1.7 × 10¹⁷ FLOPs. At a pessimistic 20–30 % utilisation of an A100 (sequential small kernels), that is ≈ 1–2.5 A100-h per epoch. The fact sheet's planning rule gives 0.3–1 h for the backbone alone (gpu-cost-and-mac-inference-2026.md), and the sequential landscape step is the extra.

**Main run.** 6 epochs, plus stages 1, 2 and 4:

| Item | A100-h | Cost |
|---|---|---|
| Stage 3, 6 epochs, with 2× slack for data loading and the EBM chains | 15–30 | $27–54 |
| Stages 1, 2, 4 | ≈ 10 | $18 |
| **Per main run** | **≈ 25–40** | **≈ $45–72** (RunPod A100 80 GB at $1.79/h) |

Done on one 8×A100 node, the wall time is about 4–6 hours.

**Data preparation (once).**

| Item | Cost |
|---|---|
| Prosody and VAP extraction, ≈ 400–600 CPU-h on spot instances | ≈ $30–60 |
| MediaPipe on 600 h of video, ≈ 1,000 CPU-h | ≈ $50–80 |
| Avatar renders, ≈ 10 L40S-h | ≈ $11 |
| Transfer and storage: ≈ 3 TB audio, 4 TB video subset and features; a few days of wall time; storage for a month | ≈ $50–100 |
| **Total** | **≈ $150–250**. Data movement, not compute, dominates, as the fact sheet says |

**Sweep.** 16 configurations at 20 % of the data for 2 epochs, ≈ 1.5–2.5 A100-h each, ≈ 30–40 A100-h, about $55–72. The axes:
- K ∈ {32, 64, 128};
- λ_IB ∈ {0, 10, 50};
- Q on or off;
- G constant or state-dependent;
- the JSLDS arm on or off;
- β_KL.

**Ablation runs.** 4 full ablation runs, ≈ $200–290. These are not sweep points; they are the ablations §9.7 needs at full scale:
- no E_W (an unconstrained GRU latent of the same size);
- no Q;
- the self-model route replaced by a direct encoder;
- a 1-d bond field.

**Programme total ≈ $500–700.** Within "tens of dollars per run, more for the main model if justified".

---

## 8. Inference spec (M1 Pro, 16 GB)

**Memory.**

| Item | Size |
|---|---|
| Weights, 85 M at fp16 | 170 MB |
| Backbone fast weights | 1.6 MB |
| Relief memories | < 1 MB |
| Episodic store: 10⁵ × (256-d key in fp16 + 1,024-d state in fp16 + text pointer) | ≈ 260 MB |
| Snippet texts (on disk, memory-mapped) | ≈ 50 MB |
| Person table | negligible |
| MLX runtime and buffers | ≈ 0.4–0.6 GB |
| **Peak** | **≈ 1.0–1.2 GB**, against a 3 GB budget |

**Per tick (10 Hz).** About 1.2 × 10⁸ multiply-accumulates:
- backbone step ≈ 5.7 × 10⁷;
- innovation ≈ 8 × 10⁶;
- ∇E_t, one forward and one backward of f, plus V_i, R_i and E_X over ≤ 10⁵ patterns ≈ 3 × 10⁷;
- the two inversion steps of (3.1) ≈ 4 × 10⁶;
- the contingency JVP ≈ 3 × 10⁶;
- decoders ≈ 10⁷.

The estimate is **3–8 ms per tick in MLX on the GPU** (kernel-launch bound), and 10–20 ms on CPU. The face decoder adds ≈ 1 ms per 30-Hz frame. Draft scoring adds ≈ 4 × 5-s prior rollouts ≈ 20–40 ms per turn, overlapped with Claude's latency.

**What must be measured on the Mac before any claim.**
1. Tick latency p50/p95/p99 with the whole stack running (STT, Kokoro, VAP, the renderer, Claude calls), over 1 h, including thermal throttling.
2. MLX's cost for ∇E with mx.grad inside the step, against a hand-written backward of f.
3. fp16 numerics of the energy gradients, and whether the descent condition Δ g_max L < 2 holds in fp16.
4. Episodic retrieval time at 10⁴, 10⁵ and 3 × 10⁵ patterns.
5. Peak resident memory, with the stack total held at ≤ 12 GB (measured 8.9 GB without the state).
6. The live-against-Seamless reader-bridge statistics on the operator's own face.

---

## 9. Evaluation

All published protocols are used as published. The deviations needed for an agent that lives are stated where they occur.

### 9.1 Full-Duplex-Bench (full-duplex-bench.md) [read]

- **What is run.** v1 (pause handling, backchannel, smooth turn-taking, user interruption) and v1.5 (overlap handling), run on the whole cascaded system: Kyutai STT, the engine's timing hazard, Claude with drafts, and Kokoro. The official scripts are used: Parakeet-TDT alignment, TOR, Freq, JSD over 200-ms windows, latencies, and the GPT-4o behaviour classes.
- **Arms:**
  - (a) the full landscape;
  - (b) the timing hazard on MaAI and h_t only, with no z;
  - (c) z replaced by a GRU of matched width trained on the same inputs (the C2-style capacity control).
- **What the arms decide.** The landscape is credited only for a gain of (a) over (c).
- **Expected.** Small or no differences on v1: these benchmarks measure timing, not affect.
- **Caveat.** Full-Duplex-Bench is one-session and static. It cannot see the bond need, and its own v2 states it does not reward expressive behaviour.

### 9.2 VAP evaluation (vap-turn-taking.md) [read]

The Ekstedt and Skantze 2022 zero-shot event metrics, from the timing head's projections: SHIFT/HOLD balanced accuracy, SHIFT prediction, backchannel prediction and SHORT/LONG.
- **Where.** On the Seamless splits_v3 test side, and on the VAP paper's own Switchboard protocol if its licence allows.
- **Arms.** MaAI alone; MaAI plus h_t; MaAI plus h_t plus z.

### 9.3 M6 (measurements/state-uptake.md, v3)

- **S1.** z_t enters the n_t slot, as 64 in-fold PCA components and, separately, as the full 1,024 with an L2 penalty. It is run causally on each recorded listener's factual inputs, with the agent's innate needs simulated (§7.2), centred per person as M6 specifies.
- **S2.** M6's need-formed query is this design's own object: **q_t = −P ∇_{z^c} E_N(z_t)**, the gradient of the deficit-clipped need energy with respect to the context block, projected to the key width. The constant-query control C1 is matched.
- **Predictions, sealed before running:**
  - Q3a "real but small";
  - Q3b null or undecidable. Within a 3–4-minute Seamless interaction the simulated bond field moves little from its starting value, so E_N's gradient is small. That is P1 working, not a failure.
  - R1: S1 not worse than C2.

### 9.4 Continual-learning protocols, on lives built from Seamless sessions in sequence

**Lives.** A "life" is a person's interactions in chronological order, with a simulated night (§5.2 in full) between sessions. The agent lives **as** one participant (ego A) in replay mode:
- it reads the partner B exactly as live;
- its self-body block is teacher-forced to A's retargeted body (the agent cannot act on a recording);
- its need fields run on A's intake.

The material:
- **(L1)** the 96 improvised repeat pairs (median 4 sessions);
- **(L2)** the 205 V02 participants with familiar and stranger sessions (median 90 min, p90 454 min);
- **(L3)** **long synthetic lives** (deviation from the published protocols stated): one recurring pair's sessions interleaved with 300–3,000 stranger interactions from other people, in timestamp order, to probe weeks to months of intervening experience.

**Score.** Per session j, a "higher is better" score: minus the held-out NLL per tick of B's next 2 s of body and prosody, and of A's move onsets.

**GEM (lopez-paz-ranzato-2017-gem-metrics.md) [read].**
- R_{i,j} is the score on session j's held-out 30 % after living sessions 1…i. ACC, BWT and FWT are reported.
- **Deviation:** b̄ for FWT is the frozen Seamless-trained model, not random initialisation. FWT therefore measures the personalisation gain from living.
- **Controls, as in GEM:**
  - "single": naive online fine-tuning of the whole model;
  - "independent": fast weights reset at each session, no nights;
  - an iid oracle: offline joint training on all of the person's sessions.

**The stability gap (de-lange-2023-stability-gap.md) [read].** Continual evaluation every 30 s of lived time on fixed probes from every past session: min-ACC, WC-ACC, WF¹⁰/WF¹⁰⁰, WP¹⁰/WP¹⁰⁰. **The design's sealed claim:** zero daytime stability gap on slow-level probes; any gap appears at the night boundary only, and shrinks with GEM projection.

**CLEAR's streaming protocol (lin-2021-clear-benchmark.md) [read].** Next-domain score R_{i,i+1}: predict the next session before living it.

**Long horizon (L3).**
- A forgetting curve of the pair-specific gain, against the number of intervening stranger sessions.
- Benna–Fusi predicts a decay ∝ t^{−1/2}, where the alternatives predict exponential decay; the fitted exponent is reported.
- Plasticity is measured by Lyle's label-free measure, and by WP, over the life.

**Relationship specificity (S6).** In the Social Relations Model sense, a life lived with pair (A, B) should beat one lived with (A, C) on B's held-out sessions. **The ablation:** nightly replay without |ΔE_N| prioritisation should remove part of that gain. That is brief S6's "removing state tagging from replay removes that specificity", made a test.

### 9.5 Tests specific to this design

1. **The satiation structure, on the trained model.** Clamp n_b inside S_b. The gradients of E_N with respect to z^s and z^c, and the bond part of draft scores, must be exactly zero for every state on held-out streams. This is an implementation check of P1, not evidence about people.
2. **Bond pull against deficit, on lives.** Over L1/L2 lives, the KL of draft selection from uniform (with K drafts produced by a fixed text model on the recorded context) should rise with V_b and be zero at satiety.
3. **Quality, not count.** On Seamless moments where the partner smiles often but rarely attends, against moments with fewer smiles and full attention, the 64-d bond field relieves the second more. A 1-d bond field (the ablation run) reverses this.
4. **Genuine against posed smiles through the body.** A published posed/spontaneous smile set (e.g. UvA-NEMO, Dibeklioğlu et al. 2012 [not read here; protocol to be checked]), used as published, compared:
   - the intake projection through (3.1);
   - the same through a direct encoder;
   - the self-model with the mouth channel blocked, the analogue of Rychlowska's mouthguard. The prediction is that the genuine-versus-posed difference shrinks.

   Limited by the avatar's AU6 gap (§3.2).
5. **Regions.** The six tests of §2.3, including the critical-slowing-down prediction before basin switches.

### 9.6 Richness measures

- Effective dimensionality of z on held-out data (participation ratio), over the course of lives.
- Number and dwell-time distribution of basins.
- Spread of time constants across slow modes.
- Growth in the number of person-specific basins (E_X merged into Φ) over L3 lives.

### 9.7 Ablations (Principle 5), each with its prediction from the equations

| Ablation | Predicted change |
|---|---|
| Remove the clip: E_N = Σ V_i(n_i) − Σ ⟨∇V_i, R_i⟩, i.e. linear relief | at satiety, selection still favours drafts promising affiliation; the predicted partner smile rises without bound in rollouts. This is the maximiser the clip forbids |
| 1-d bond field | satiation by count; test 3 reverses |
| z^n inside the flow (allow ∇_n E) | need fields fall without intake ("imagined satiety"); the rate identity fails |
| Direct encoder instead of (3.1) | genuine and posed smiles converge in intake (test 4); mirroring weakens |
| No Q | no circulation; fewer recurrent visits between basins; dwell-time distributions change shape |
| No E_W (an unconstrained latent of the same size) | no regions with need dependence; the rollout norm grows over long lives |
| No nights (fast weights only) | BWT strongly negative; no relationship specificity after a week |
| Replay without |ΔE_N| tagging | relationship specificity lower (S6) |

---

## 10. What this design cannot express, and what is new

### 10.1 What it cannot express (self-assessment)

1. **No new needs.** The kinds of need are innate (bond general and attachment, rest, safety, novelty). Living reshapes their satiety geometry, their intake bases and their relief landscape, but it cannot create a fifth drive (say, a need for a particular activity). New concerns exist only as relief basins of existing needs.
2. **No self-sustained oscillation or chaos without input.** The input-free flow descends E, so cycles exist only while input or noise drives them. A mood that cycles endogenously (a daily rhythm) has no innate source. The day/night structure comes from outside.
3. **The energy is meaningful only near lived data.** Pang's short-run caveat applies. Away from where training and living have put chains, E_W is unconstrained. States Seamless never shows are shaped only by living, and slowly: months-long attachment, grief, the operator ill.
4. **Seamless cannot teach relationships.** Sessions are about 30 minutes, the naturalistic partner graph is nearly separate pairs, and only 6 of the 50 test people have ≥ 2 h. Attachment growth (ω_j) and the slow satiety geometry are innate forms plus living. Their dynamics are untested by any published data.
5. **The contingency discount is first-order and confounded** (P4). Real but elicited warmth, flattery that works, replays, a television and third parties can feed the bond. These are stated, not solved.
6. **The face reads and produces only a mouth smile today.** His Duchenne marker and frowns are in the self-model's null space, so the agent can neither read nor show them through its body until the face work.
7. **Words are not read through the body.** They act only as context in the prior and as embeddings in z^c.
8. **No empathic need.** The agent's needs are its own. Its landscape is evaluated at his simulated body as the prior for reading him, but nothing makes his inferred deprivation a drive of the agent's (Yoshida and Man's coupled drive). It could be added as a deficit-clipped term V(ĥ_partner − R)₊ with the same P1–P2 properties, but it is not in this candidate. Without it, comforting him happens only through E_W's learned human dyadic dynamics.
9. **Regions are soft and mutually exclusive in the symbol posterior** (Pang–Wu's limit). Blends exist only as positions between basins, not as states with their own structure. Whether a blend is a saddle region or a shallow basin of its own is up to training.
10. **The temperature is one gain for the whole flow,** so arousal cannot be high in one block and low in another, except through G's directional metric.
11. **Claude's content is outside the state's reach.** The state selects (≤ 2 bits per turn with K = 4), retrieves and sets length.
12. **The sequential landscape step and double backprop make training slower per tick than a pure SSM.** The cost estimate (§7.4) may be off by 2–3×.

### 10.2 What is new about the core mechanism, against prior work

| Prior work (note) | What it has | What this design adds |
|---|---|---|
| Manek and Kolter 2019 (manek-kolter-2019-stable-deep-dynamics.md) | a learned Lyapunov ICNN over a 320-d VAE latent; one equilibrium; autonomous | many basins (E_W) plus need sub-energies with **flat-bottomed, downward-closed satiety sets**; inputs; a Helmholtz decomposition with a learned metric and rotation; need coordinates excluded from the flow (no imagined satiety) |
| Pang 2020; Pang and Wu 2021 (the two pang notes) | a static latent EBM; unsupervised regions aligned with emotion labels under an IB | the EBM as the **stationary density and Lyapunov function of the state's own dynamics** (via the Γ correction); the IB aimed at body-relevant futures (need change, valence), not at text |
| Keramati and Gutkin 2014; Laurençon 2021 | scalar drives; a value ceiling as a theorem about returns | the value ceiling as a **property of the energy**: E_N = Σ V_i((n_i − R_i)₊) gives "no situation worth more than the deficit" pointwise, and "exactly zero pull at satiety" for any learned R |
| Khan and Cañamero 2022; Khan 2025 | hand-designed "cue × deficit" and an allostatic setpoint | the deficit gating **derived** from the clip and downward-closedness, and allostasis as slow adaptation of a convex satiety set's geometry in a 64-d field |
| Liu…Dulac 2025; Lee, Chen and Tye 2021 | bounded, asymmetric social need; quality × quantity | a 64-d multi-timescale bond field whose satiety set's shape makes quality, not count, a geometric fact; attachment fields per person |
| Kilner, Friston and Frith 2007; Yoshida and Man | reading by inverting one's own forward model | the inversion's prior **is the agent's own affective landscape**, so the same energy makes its emotions and reads his; affiliation defined as its own relief display seen in him, refit by living |
| Hopfield (Ramsauer 2021); gated DeltaNet; TTT; Nested Learning (CMS) | fast weights at several update frequencies, without a stability account across levels, without offline consolidation | fast weights that **write an energy landscape** whose flow is stable for any weights, plus a nightly level with Benna–Fusi chains, GEM projection, and replay tagged by drive change |
| Seamless dyadic motion models; DIM; ARIG; INFP | per-window or per-clip latents, with no persistent state and affect as an external knob | a persistent dyadic latent trained on all of Seamless, in which affect is **trajectories in a predictive landscape**: the gap the reading-round-9 index names ("no paper shows affect as trajectories in a dyadic predictive latent") |

**Reading B, novelty on the level of attention.**
- **The bottleneck.** M6's Q3b (does a need-formed query select among his contributions better than a constant one) and the continual-learning R matrix.
- **The mechanism aimed at it.** The need-formed query is −∇E_N: content-dependent selection whose strength is the deficit and whose direction is what this person, in this context, has relieved before. It vanishes at satiety by P1. It is need-conditioned attention as the gradient of an energy (the brief's "hunger makes food cues salient"), not a learned gate.
- **The held-out gain.** It must show in Q3b and in next-session FWT. The design predicts both are small on Seamless's short stranger conversations, and that it shows mainly in L1/L3 lives.

---

## Appendix: the obligations, where each is answered

| Obligation (internal-state-obligations.md) | Where |
|---|---|
| A1 the space and structure | §1 |
| A2 emotion without labels | §2 |
| B1–B3 reading through own body, g_self, mirroring | §3 |
| C1 drives superlinear | V_i convex, with a quadratic tail beyond the satiety box (4.2) |
| C2 bond intake through own body | §4.3 |
| C3 (i)–(iv) | P2, P3, P4, P1 (§4.5) |
| C4 L25 as narrowed | P5; §6.3 |
| C5 the evidence on form | §4.1 (bounded asymmetric kinetics), §4.3 (quality, not count), §4.2 (allostasis) |
| D1–D3 online, nightly, convergence, plasticity | §5 |
| E1–E2 outputs, no rules | §6 |
| F1 stability | §5.1 |
| F2 identifiability | z identifiable from Seamless only up to a smooth invertible change of coordinates that carries (E, G, Q) along (the energy up to an additive constant). Regions are equivalence-class claims, tested by DSA conjugacy (§2.3). Need setpoints, leaks and ω_max are innate and not identifiable from Seamless. R_i's population prior is identifiable only for the agent's needs simulated on human streams |
| F3 compute | §8 |
| F4 novelty (reading B) | §10.2 |
| Carried: pull zero at satiation; per-person baseline; intake only while present; nothing learned targets his expressions; own-voice echo masked; the rate identity; the stated limits | P1; §3.2 (a); §4.1; P5; §4.1; P3; P4 and §10.1 |
