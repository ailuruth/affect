# CD2: The switching operator filter. Items that carry a posterior over their own law of change

Designer CD2, round CD (core operation; deepening slot), 2026-12-14. Slot (00-brief.md, CD2 row): CC1 × CC4. Operator-valued items: each item carries a posterior over its own transition operator, so that her memory is a content-addressed mixture of Koopman operators (a switching operator filter). The slot asks for:
- a horizon act through powers and resolvents of the selected operators;
- calibration in place of CC4's living loss;
- CC4's repairs (an objective that overlapping windows or a shrinking lift cannot game; a forgetting spectrum that belongs to her data under input modulation; a centred G);
- spectral forgetting as each item's gate.

**Binding sources read.** 00-brief.md of round CD; problem-core-operation.md; brief.md (Goal, Long-term goal, Principles); problem-internal-state-v2.md; constraints.md §1–3; round CC's 00-brief.md, CC1, CC4 and all three critiques (critic-CCC1.md, critic-CCC2.md, critic-CCC3.md). §11 answers every serious objection the critics raised against CC1 and CC4, one by one.

**No validation was run.** No simulation, scripted partner, gate or benchmark. The only computations are eleven identity checks (J1–J10, J3′; §14) in /tmp/claude-0/cd2/checks.py.

---

## 0. The operation in one paragraph

Her state is a bank of **items** in each of H heads. An item is a posterior over **one law of change**: a matrix-normal–inverse-Wishart (MNIW) posterior over a bilinear operator K_j that carries the head's lifted observables one tick forward, given her motor command. Beside it the item holds:
- a key posterior, which says where the item applies;
- an existence block with frailty hazards on learned clocks, which says whether its law still holds;
- a Gamma posterior over its **operational clock rate**, which says how much of its own dynamics runs while it is not being lived;
- a conditional belief over the head's latent coordinates, which says where the state is if this law is the one in force.

One tick is one filter step of one generative model, a switching linear model in lifted coordinates:
- **predict.** The items' evidence is tempered along each item's own canonical spectrum. That is the gate: it only loses information, and it is bounded by evidence plus the innate prior. The latents run lazily, through the expected power E[K̄^τ] over the random operational time τ;
- **select.** Responsibilities come from mass, key and the one-step transition likelihood, with a learned stickiness (IMM mixing);
- **test.** CC1's exact projection of existence;
- **update.** A variational Bayes step on each item's operator from the two-slice expected statistics of the transition it was assigned. This is RLS on the operator.

Every read is the same filter queried and never conditioned:
- one-step prediction, a mixture of matrix-t;
- horizon reads E_μ[K̄_j^τ], whose Gamma family contains both CC4's powers and its resolvents;
- the self-read, his tied lift presented on her own coordinates;
- the act, her command conditioned on the set point at a horizon, with a precision that vanishes at satiation, which also reweights which of her laws she acts from.

The outer loss is the prediction-error decomposition of raw next features and of μ-averaged futures. In its Gaussian limit it is the canonical-correlation mutual information. Raw targets make it immune to window overlap and to lift scaling. Acts enter it as recorded inputs, so nothing is optimised through the world.

---

## 1. Objects and shapes

**Ticks.** t counts sensor ticks (10 Hz) while she runs. A gap of world time Δ is applied lazily to each item when that item is next touched (§3.2).

**Raw experience.** z_t ∈ R^{d_z} (d_z ≈ 280), with an availability mask:
- b_t: her innate body variables, with innate set points b* (given, Principles 2 and 6);
- o_t: her face and voice features;
- p_t: his face and voice features (F-typed);
- w_t: frozen embeddings of both speakers' words (T-typed);
- timing.

Masks carry typing, missing channels and the own-voice echo (constraints §1).

**Her command.** a_t ∈ R^{n_a}, her face, voice and timing command at t. It is an input, not an observable. Its efference copy appears in o_{t+1}.

**The lift (shared by all heads).**

  φ_θ(z_{t−w:t}) = [ z_t ; φ̃_θ(z_{t−w:t}) ] ∈ R^{d_o}.

- The raw current features z_t enter as an identity block, b_t among them. The deep features come from a window of w ≈ 1–2 s.
- φ̃'s sub-maps for o and for p are **weight-tied**: his face and voice are lifted by the same function as her own (Principle 3).
- **Centring is not done in the lift.** It is done in the statistics (§3.1), where the constant coordinate is kept apart (CCC1 S2 on CC4).

**Heads (multi-head, as attention has).** Head h observes

  y^h_t = [ b_t ; P_h φ_θ(·) ] ∈ R^{d_y},

that is, the raw body (an identity block shared by every head) plus a learned projection of the lift. Each head also has a latent block h^h ∈ R^{d_ℓ} that no sensor sees. The head's state vector is u = [y ; h] ∈ R^{d_s}, d_s = d_y + d_ℓ, and ū = [u ; 1]. Below, everything is per head, and the head index is dropped.

**Input features.** ψ(a) = [1 ; W_a a] ∈ R^r with W_a ∈ R^{(r−1)×n_a} learned, affine in a (structural, §12). The **regressor** is

  x_t = ψ(a_t) ⊗ ū_t ∈ R^{n_x},  n_x = r(d_s + 1).

The coordinate x^c := ψ_0 ⊗ 1 = 1 is the **constant coordinate**.

**Item j: its state.**

| block | variables | family | stored |
|---|---|---|---|
| key | where the item applies, on key coordinates k ∈ R^{d_k} | Normal–Gamma per coordinate (CC1) | η^𝒦_j (natural parameters, 4 per coordinate) |
| **law** | K_j ∈ R^{d_s × n_x}, R_j ∈ Sym⁺(d_s): u_{t+1} = K_j x_t + ε, ε ~ N(0, R_j) | MNIW | evidence statistics (E_j, H_j, Y_j, ν_j): E = Σ w xxᵀ ∈ Sym⁺(n_x), H = Σ w u′xᵀ, Y = Σ w u′u′ᵀ, ν = Σ w |
| habit | L_j ∈ R^{n_a × (d_s+1)}: a_t = L_j ū_t + ε_a | MNIW | (E^a_j, H^a_j, Y^a_j, ν^a_j) |
| existence | the law still holds: s_j; confirmed mass m_j | Bernoulli through exposures | (m_j, e^c_j for c = 1..K_c, e^H_j) |
| hazards | ending rate per unit of clock c | Gamma per clock (gamma frailty) | (α^c_j, β^c_j) |
| operational clock | ρ_j: own-dynamics time per unit of unlived world time | Gamma | (α^ρ_j, β^ρ_j) |
| forgetting scale | v_j > 0 | log-normal | (μ^v_j, σ^v_j) |
| conditional latent | the head state if this law is in force | Gaussian on h | (m_j ∈ R^{d_ℓ}, S_j ∈ Sym⁺(d_ℓ)) |
| bookkeeping | lived and unlived time since last touch | — | (τ^lived_j, Δ^un_j) |

**The posterior read off the evidence, with the innate prior (M_0, Λ_0, Ψ_0, ν_0) per head:**

  Λ_j = Λ_0 + E_j,  K_j = (M_0Λ_0 + H_j)Λ_j⁻¹,  Ψ_j = Ψ_0 + Y_j + M_0Λ_0M_0ᵀ − K_jΛ_jK_jᵀ,  n_j = ν_0 + ν_j,  R̂_j = Ψ_j/(n_j − d_s − 1).   (Post)

This is the standard conjugate MNIW posterior. The prior (M_0, Λ_0, Ψ_0, ν_0) is **innate**: learned offline, frozen live, and the same for every item of the head. In particular it is not a function of the item's content (CCC1 S3). Storing evidence apart from the prior is what lets the gate act on evidence alone (§3.1).

**Derived per item (computed when needed, never stored):**
- the slope K̃_j, the constant column k^c_j, and the centred evidence (§3.1);
- the canonical correlations s_{j,k} ∈ [0, 1] and their directions;
- the habitual operator K̄_{j,t} := K_j(ψ(â_{j,t})), with â_{j,t} = L_j ū_t her habitual command now, as a (d_s+1)×(d_s+1) affine map on ū;
- its fixed point μ*_j;
- its contracted spectrum (κ-projection onto the closed unit disc, CC4 §11).

**Mass.** n̄_j = n_0 + φ_j m_j, with alive probability

  φ_j = Π_c (1 + e^c_j/β^c_j)^{−α^c_j} · exp(−e^H_j)   (gamma-frailty survival on each clock; Vaupel, Manton and Stallard 1979).

---

## 2. The generative model the filter inverts

All of the operation is exact or projected Bayes for one model, whose transition the learned parameters supply.

1. **Regime.** J_t ∈ {1..N} with P(J_t = j | J_{t−1} = i, c_t) = σ_t δ_ij + (1 − σ_t) π_{t,j}, where π_{t,j} ∝ (n_0 + s_j m_j) 𝒩^𝒦_j(k_t). Two learned parts enter here:
   - σ_t = σ_θ(c_t) ∈ [0, 1), a learned stickiness, initialised at 0. At 0 it is CC1's i.i.d. assignment;
   - k_t = φ_K(c_{t−1}, x_t), the untied write key of CC1.
2. **Law of change.** u_{t+1} | J_t = j ~ N(K_j x_t, R_j), and a_t | J_t = j ~ N(L_j ū_t, R^a_j). Only y_{t+1}, the observed rows of u_{t+1}, is observed. The key is observed through the item's Normal–Gamma (tempered by π^𝒦).
3. **Existence.** A holding law ends at rate κ^c per unit of clock c, plus a learned extra rate H_θ ≥ 0. An ended law returns at a learned rate R_θ ≥ 0 (CC1 §2). The clocks are K_c learned exposure functionals, de^c/dt = g_{c,θ}(c_t, ϖ_j) ≥ 0. Two members are initialised as world time (g = 1) and opportunity time (g = ϖ_j, the key likelihood ratio of CC1 (P0)). This answers CCC3 m1 on CC1; K_c is a size.
4. **Unlived time.** While item j is not being lived (weight 1 − ϖ_j per tick, and all of a gap), its latent runs ρ_j units of its own dynamics per unit of world time, with ρ_j ~ Gamma(α^ρ_j, β^ρ_j). Lived ticks count one unit each. So the operational time since the last touch is

   τ_j = τ^lived_j + ρ_j Δ^un_j.

5. **Drift of the law.** Old evidence about K_j is down-weighted along the item's canonical directions at rate v_j q_θ(s) per unit of operational time (§3.1). This is a power-discount (tempered-likelihood) evolution, as in West and Harrison's discount DLMs. It is not a Markov kernel on K. §4.1 says what it is and why that suffices.

Nothing in 1–5 refers to a situation. Which laws exist, where each applies, how long it holds, how fast it runs when not lived and how fast it drifts are all posteriors or learned maps.

**Why the transition may depend on context.** σ_θ, g_{c,θ}, H_θ and R_θ are functions of c_t, which contains the past read-outs ρ_{t−1}. A transition that depends only on observed history is a valid history-dependent state-space model (CC1 §2), so every exactness statement below is conditional on it.

---

## 3. The operation: one tick

Order within tick t, per head. Items outside the top-m by prior weight are touched lazily, and laziness is exact for them (§3.2).

### 3.1 Predict A: the gate, by canonical tempering of each item's evidence

Every k ticks for each active item (k is a compute choice), and at every lazy touch:

**(G1) Centre.** Order x with the constant coordinate last. Let x̄_j = E_{·,c}/E_{cc} be the evidence-weighted regressor mean and ν^x_j = E_{cc} the effective count. Change basis with T_j = [[I, −x̄_j],[0, 1]]. In the new basis the evidence is block-diagonal:

  T_jᵀ⁻¹ E_j T_j⁻¹ = diag(E^c_j, ν^x_j),  E^c_j = E_{x̃x̃} − E_{x̃c}E_{cx̃}/E_{cc}  (the Schur complement: ν^x times the centred regressor covariance).

**(G2) The item's canonical spectrum, from her data.** Let K̃_j be the posterior slope in centred coordinates (K_jT_j⁻¹ without the constant column). Then

  Ĉ^y_j = K̃_jE^c_jK̃_jᵀ/ν^x_j + R̂_j,  Ǩ_j = (Ĉ^y_j)^{−1/2} K̃_j (E^c_j/ν^x_j)^{1/2} = U diag(s_j) V_jᵀ.

- s_{j,k} ∈ [0, 1], because ǨǨᵀ = I − (Ĉ^y)^{−1/2}R̂(Ĉ^y)^{−1/2} ⪯ I (J2).
- The regressor is x = ψ(a) ⊗ ū, so the variance that **varying commands** induce in the next state is inside E^c and inside Ĉ^y. These are the canonical correlations of the regression she has actually lived, from present state-and-command to next state. They are not those of a hypothetical habitual process (CCC1 S2 on CC4).
- The constant coordinate is outside the decomposition, so no trivial s ≈ 1 mode governs the mean (CCC1 S2).
- Directions beyond rank d_s have s = 0.

**(G3) Retention.** Over operational time τ, direction k keeps the fraction

  γ²_{j,k}(τ) = exp(−v_j q_θ(s_{j,k}) τ),  γ²_{j,0}(τ) = exp(−v_j q_θ(0) τ)  (residual, mean block and key).

- q_θ : [0, 1] → R_{≥0} is a learned shape. It need not be monotone: whether predictable modes are protected is learned.
- v_j is the item's estimated scale (§3.6).

**(G4) Temper the evidence, with each centre kept.** Let K^E_j := H_jE_j⁺ be the data-only estimate. Its residual is S^res_j = Y_j − K^E_jE_jK^Eᵀ_j ⪰ 0. Then

  E^c⁻ = (E^c)^{1/2} V Γ² Vᵀ (E^c)^{1/2},  ν^x⁻ = γ²_0 ν^x,  E⁻ = T_jᵀ diag(E^c⁻, ν^x⁻) T_j,
  H⁻ = K^E_j E⁻,  Y⁻ = K^E_j E⁻ K^Eᵀ_j + γ²_0 S^res_j,  ν⁻ = γ²_0 ν,  η^𝒦 ← η^𝒦_0 + γ²_0(η^𝒦 − η^𝒦_0),   (G)

with Γ² = diag(γ²_{j,k}) on the span of V and γ²_0 on its complement. The habit evidence (E^a, H^a, Y^a, ν^a) is tempered at γ²_0, which is CC1's (P4) form.

What (G) does:
- each rank-one canonical piece of the evidence quadratic, −½ tr R⁻¹(K − K^E)E(K − K^E)ᵀ, is raised to the power γ²_k, about its own centre. That is a per-direction power discount (Smith 1979; Kulhavý and Zarrop 1993), now along the law's canonical directions;
- the posterior (Post) then **moves the mean toward the innate law M_0 exactly in the directions that lose evidence, and nowhere else**.

**Proposition G (the gate only loses information).** For every θ, every v_j ≥ 0 and every τ ≥ 0:
- (a) E⁻ ⪯ E, hence Λ⁻ = Λ_0 + E⁻ ⪯ Λ_0 + E = Λ. Also ν⁻ ≤ ν and S^res⁻ ⪯ S^res.
- (b) Λ⁻ ⪰ Λ_0. Directions never excited (the null space of E) stay exactly at the prior and never wind up. That is SIFt-RLS's property (Lai and Bernstein 2024): forgetting acts only inside the information subspace. Inside that subspace its rate is indexed by predictability, not by excitation. The two compose (CCC2 m1 on CC4).
- (c) Constant q and v = 1 give E⁻ = e^{−qτ}E: exponentially weighted RLS (the Mesa layer with forgetting; online DMD's weighting factor). Check J1b gives 10⁻¹⁴.

*Proof of (a).* With Γ² ⪯ I and V orthonormal, (E^c)^{1/2}VΓ²Vᵀ(E^c)^{1/2} ⪯ E^c, because a congruence preserves the Loewner order. Then T_jᵀ(·)T_j preserves it, and Λ_0 is added to both sides. J1 gives a minimum eigenvalue of Λ − Λ⁻ of 0.073 on a random draw, and it is positive in every case. ∎

So **certainty is only earned**. Precision after the gate never exceeds the innate prior plus the evidence actually seen. The prior is a population constant, not a learned function of content (§11, CCC1 S3). Of CC1's two repair options, this design takes the second.

### 3.2 Predict B: the latent, lazily, over random operational time

For a touched item with τ^lived_j lived ticks and Δ^un_j unlived world time since its last touch, the conditional latent is mapped as follows. Write the deviation m̃ = m_j − μ*_{j,h} from the item's affine fixed point, and Σ*_j for its stationary latent covariance (the discrete Lyapunov solution of the contracted K̄_j with R̂_j).

  m_j⁻ = μ*_{j,h} + 𝔼_ρ[K̄_j^{τ}] m̃,
  S_j⁻ = Σ*_j + 𝔼_ρ[K̄_j^{τ}(S_j − Σ*_j + m̃m̃ᵀ)K̄_j^{τᵀ}] − (𝔼_ρK̄_j^{τ} m̃)(𝔼_ρK̄_j^{τ} m̃)ᵀ.   (L)

Here τ = τ^lived + ρΔ^un, ρ ~ Gamma(α^ρ_j, β^ρ_j), and everything is restricted to the latent rows.

**In closed form, per mode.** Take the real Schur form of the contracted K̄_j. For an eigenvalue λ = e^{−s+iω}:

  𝔼_ρ[λ^{τ}] = λ^{τ^lived} · (1 + Δ^un(s − iω)/β^ρ)^{−α^ρ}   (the Laplace transform of a Gamma at the complex rate s − iω).   (Λ-Γ)

- J3′ checks this against Monte Carlo: 0.0914 + 0.4015i against 0.0912 + 0.4017i.
- The pair terms in S use λ_aλ̄_b, at rate s_a + s_b − i(ω_a − ω_b).
- A negative real eigenvalue takes the real part of the principal branch, |λ|^τ cos(πτ). Its Gamma transform is the real part of (Λ-Γ) (J10: −0.0098 against −0.0099). That is the real-Schur rule CCC1 m2 asked for.
- The covariance step is the stationarity-preserving form (CCC1 m3 on CC4). It is PSD because κ(K̄) is a contraction in the stationary metric. The mixture over ρ is collapsed to its first two moments, and the spread-of-means term is the last term of (L).

The same lazy touch applies (G) at operational time 𝔼τ. Exponential retention under a Gamma clock gives

  𝔼_ρ[γ²_k] = e^{−v q_k τ^lived}(1 + v q_k Δ^un/β^ρ)^{−α^ρ}.

**Exactness of laziness.** For an item that receives no evidence, (G) composes over intervals (the retentions multiply). The lived part of (L) is a semigroup at a fixed K̄. The unlived part is exact for the mean because 𝔼_ρ is taken once over the total unlived time. The covariance is a two-moment projection.

**Lived ticks.** For the top-m items each tick, (L) with τ^lived = 1 and Δ^un = 0 is the ordinary Kalman predict through K_j(ψ(a_t)), with the command actually issued.

### 3.3 Select: IMM mixing and responsibilities (the E-step)

**Mixing (the prior over which law holds now).** c_j = σ_t r_{t−1,j} + (1 − σ_t)π_{t,j}. Each item's initial latent is the IMM mix (Blom and Bar-Shalom 1988) under the sticky prior of §2:

  m_j^0 = w_j m_j + (1 − w_j) m̄,  w_j = σ_t r_{t−1,j}/c_j,  m̄ = Σ_i r_{t−1,i} m_i

(J9 checks the closed form against the full mixing matrix). S_j^0 takes the matching spread term.
- At σ = 0 every item starts from the pooled m̄ (GPB1), which is CC1's assignment.
- At σ → 1 each item keeps its own conditional latent.

**Score of the transition just observed.** Let x̂ and Cov(x) be the moments of x_t = ψ(a_t) ⊗ ū_t under item j's latent belief. Then

  ℓ_j = log c_j + log 𝒩^𝒦_j(k_t) + log 𝒯_j(y_{t+1} | x̂, Cov x),   (E)

where 𝒯_j is the item's matrix-t predictive on the observed rows. Its mean is Π_yK_jx̂. Its covariance is Π_y[K_j Cov(x) K_jᵀ + R̂_j(1 + x̂ᵀΛ_j⁻¹x̂)]Π_yᵀ, with n_j − d_s + 1 degrees of freedom. The responsibilities are r_{t,j} = softmax_j ℓ_j.

The key score is CC1's VB score, which includes the term −1/(2κ). The factor (1 + x̂ᵀΛ⁻¹x̂) is the item's uncertainty about its own law. A law that has only just been re-opened is scored with a wider predictive, so it neither wins nor loses by the accident of its point estimate.

### 3.4 Test: existence, exactly as CC1

With L̃_j = exp(ℓ_j − log c_j), CC1's test (A) gives A*_j = φ_jL_H/(φ_jL_H + (1 − φ_j)L_E). Each clock's Gamma posterior is then moment-matched by CC1's (H), and the exposure vector rewound so that φ = A*. Two properties carry over unchanged:
- an uninformative tick (L_H = L_E) returns every clock exactly (CC1 Prop. 5, CCC1 re-derived);
- after uninformative exposures the survival is the gamma-frailty (Lomax) law.

What is new is only that L̃_j now includes the **transition likelihood**. A law is disconfirmed when the state stops moving the way it says, and not only when its content stops being present.

### 3.5 Update: one VB step on each assigned law (ω = 1 only)

Let item j's two-slice posterior over (ū_t, u_{t+1}) given y_{t+1} be the one-step Kalman smoother under K_j. Then

  E_j += w_j 𝔼[xxᵀ],  H_j += w_j 𝔼[u_{t+1}xᵀ],  Y_j += w_j 𝔼[u_{t+1}u_{t+1}ᵀ],  ν_j += w_j,
  habit: E^a_j += w_j 𝔼[ūūᵀ], H^a_j += w_j a_tūᵀ_{exp}, …,  key: η^𝒦_j += w_j(1, k, k², 1) per coordinate,
  m_j += w_j,  (m_j, S_j) ← the filtered latent under item j,  τ^lived_j = Δ^un_j ← 0,   (U)

with w_j = r_{t,j} π^w_t.
- π^w_t ∈ (0, 1] is a write tempering (§3.8, the need-indexed salience). It is 1 at satiation.
- The expectations are the expected sufficient statistics: online EM with filtering, which CC4 had only as an aside, used here throughout.

**Proposition U (per-tick descent).** Fix q(J) = r and the latent posteriors. Then (U) is the exact coordinate minimiser of the per-tick variational free energy

  𝓕_t = −𝔼_q log p(y_{t+1}, k_t, J | Θ) + Σ_j KL(q_{Θ_j} ‖ q⁻_{Θ_j}) − H(q_J),

over each item's MNIW factor. The MNIW is conjugate to the weighted Gaussian regression likelihood, and a weighted conjugate update is the VB M-step (Ghahramani and Hinton 2000 for switching state-space models). (E) is the exact coordinate step for q(J). The descent within the tick follows: CC1's Proposition 1 carries over, with the item block replaced by the MNIW. Across the tick, CC1's Proposition 2 holds as CCC1 corrected it, return term included (m1):

  𝒢(q⁻_{t+1}) − 𝒢(q_t) ≤ h Σ_j [r_jβ_j + R_θ(1 − φ_j)m_j/N̄] + O(h²),

with β_j now containing the gate's loss rate v_j q̄_j in place of CC1's drift terms.

**Weights and certainty.** w_j ≤ r_j ≤ 1 per transition, so no transition is ever counted more than once. Proposition G and (U) together give, for every θ:

  Λ_j(t) ⪯ Λ_0 + Σ_{s≤t} r_{s,j} 𝔼[x_sx_sᵀ]

(**certainty only earned**, extended through the write).

### 3.6 The forgetting scale, learned from every tick (CCC1 S1)

v_j is the item's state, not a learned constant. Its log-normal posterior is updated at every lived tick by one Laplace (natural-gradient) step on the transition's predictive likelihood:

  χ_t = ε̃ᵀ(R̂_jT_t)⁻¹ε̃/d_y,  T_t = 1 + x̂ᵀΛ_j⁻¹x̂,  κ_t := ∂log T_t/∂log v_j ≈ (T_t − 1)/T_t,
  (σ^v_j)⁻² += ½ r_jκ_t²,  μ^v_j += (σ^v_j)² · ½ r_j(χ_t − 1)κ_t.   (V)

- κ_t is the **total sensitivity of the predictive spread to v**, taken through the steady state of the tempered evidence. At steady state Λ_j − Λ_0 scales as 1/v along every canonical direction, so x̂ᵀΛ⁻¹x̂ ∝ v. J6 checks it: 0.01932 against (T − 1)/T = 0.01951. The ratio is exactly the factor ve^{−v}/(1 − e^{−v}) of a discrete window, 0.01932 (J6′).
- This is the repair CCC1 S1 offered as its second option. It is not CC1's per-tick drift gain k = q/T, which is O(vΔ) and vanishes at 10 Hz. Here κ ≈ v q̄ d_x, with d_x the regressor's effective dimension.
- *Order of magnitude, not a setting.* For v q̄ ≈ 1/600 and d_x ≈ 150, κ ≈ 0.2. A tick then carries about 0.02 nats of Fisher information about log v, so a 30-minute session carries about 360. Volatility is therefore learnable from within-session data, which offline training has.
- **Stated limit.** (V) uses only the variance channel of the innovations. The exact (Whittle) information also has an autocorrelation channel, which a fixed-lag two-slice smoother over the operator would capture at L times the cost. That smoother is the stated option (Shumway and Stoffer 1982; the VB adaptive Kalman filter, Särkkä and Nummenmaa 2009, applied to the operator's process noise). It is the same estimator family. The variance channel alone suffices to remove "certainty about drift only from gaps".

**The clock rate ρ_j (gap evidence, with an innate prior).** At a touch with Δ^un > 0 the first innovation's likelihood p(y | ρ) is a one-dimensional function. A one-step ADF projects Gamma(α^ρ, β^ρ) × p(y | ρ) back to a Gamma by its first two moments, using G-node generalised Gauss–Laguerre quadrature. Properties:
- the step is the identity when p(y | ρ) is flat in ρ, the same property as CC1's Proposition 5;
- items are re-addressed after unlived stretches many times within a session, so ρ learns from minute-scale data;
- its behaviour over hours to days rests on the innate prior (α^ρ_0, β^ρ_0). That is the switches' place (§13).

### 3.7 Reads: the same filter, queried (ω = 0), never written

**(R1) One-step prediction.** p(y_{t+1} | past) = Σ_j r^pred_j 𝒯_j(y_{t+1}). This is a mixture of matrix-t densities: multimodal, with each component's spread reflecting its own law's uncertainty.

**(R2) Horizon reads by subordinated operators.** For a probability measure μ on operational time τ ≥ 0,

  f_μ(K̄) := ∫ K̄^τ μ(dτ),  with μ = μ_{θ,m} = Gamma(α_m, β_m), m = 1..M.   (H)

- Per mode, f_μ(λ) = (1 + (s − iω)/β_m)^{−α_m}.
- The family **contains CC4's two families**:
  - α = 1 is the continuous normalised resolvent β/(β + s − iω), that is, the discounted future, the successor representation in continuous time;
  - α → ∞ with α/β = c fixed converges to the power λ^c;
  - finite mixtures of Gammas are dense in the probability measures on R_{≥0}, so any discounting the data favour is reachable.

  This answers CCC3 m2 on CC4: the spectral functions are a learned family, not a hand basis.
- **The same algebra serves horizons and gaps**: a horizon read is a gap whose length law she chooses, and a gap is a horizon whose law her clock posterior supplies.
- The horizon read of item j, allowing for the law to end within the horizon, is the read of a two-block operator

  𝒦_j = [[(1 − h̄_j)K̄_j, 0], [h̄_jK̄_j, K̄_0]],  Ŷ^{(m)}_j = [I, I] f_{μ_m}(𝒦_j)[ū; 0],

  where h̄_j = Σ_c ϖ^c α^c/β^c is the item's posterior mean hazard per tick and K̄_0 = M_0(ψ̄) is the innate law. If the item's law ends, the innate law carries on. Using h̄ instead of the full frailty mixture is a mean-field approximation, stated. Round CD3's order between items generalises the lower-left block from "the innate law" to "the law that tends to follow".
- **The mixture read:** Ŷ^{(m)} = Σ_j r_j Ŷ^{(m)}_j.
- **Exactness.** The mean is exact under the item's law when her commands are drawn independently of the state from the item's habit law, because K(ψ) is affine in ψ and so 𝔼K(ψ) = K(𝔼ψ). Under feedback it is the frozen-habit linearisation K̄_{j,t} = K_j(ψ(â_{j,t})), stated. Computing f_μ by a Schur–Parlett recurrence, not by eigenvectors, keeps non-normal laws well-conditioned (CC4 F2).

**(R3) The self-read (Principle 3; CCC3 S1 on CC1, m1 on CC4).** Build the presentation φ^{←p}_t: the lift with **his** tied lift φ̃(p_t), and his raw face and voice features, placed on **her own** face and voice coordinates. Project it per head, y^{←p}. Then, for each item:
- r^self_j ∝ n̄_j 𝒩^𝒦_j(k_t) 𝒩(y^{←p}_{o}; μ*_{j,o}, Σ*_{j,oo} + R̂_{j,oo}), on her own output rows only;
- the completion û^{←p}_j = μ*_j + Σ*_{j,·o}(Σ*_{j,oo} + R̂_{j,oo})⁻¹(y^{←p}_o − μ*_{j,o}), with **centred** stationary moments (μ*_j, Σ*_j) of each item's own law. That is the slope repair of CCC1 S2 (E17) on CC4;
- the read is the mixture Σ_j r^self_j û^{←p}_j.

The read answers: which of my own laws does his face look like, and where is my body and latent in it? It is never written. It is not a lift channel. It enters c_{t+1} only through the learned read-out (R5), so whether it may ever be written is left to the switches (§13).

**(R4) The need-tilted read (CCC3 S1 on CC4).** Define the deficit precision Ω_{t,m} = diag(g_{θ,m}(|b_t − b*| ⊘ σ_b)), with g_θ learned, monotone and g(0) = 0. Tilt the responsibilities by how well each law's horizon future meets the set point:

  r^Ω_j ∝ r_j Π_m 𝒩(b*; Π_bŶ^{(m)}_j, Π_bV^{(m)}_jΠ_bᵀ + Ω_{t,m}⁻¹),   (Ω-read)

where V^{(m)}_j is the read's predictive covariance. Then:
- at Ω = 0 every factor is constant in j and r^Ω = r **exactly**;
- with a deficit, the laws whose futures relieve it gain weight in what she recalls (which laws feed the read-out) and in how she perceives (the latent read Σ_j r^Ω_j m_j that feeds the read-out);
- r^Ω is a query. It never enters (U), (E) or (A). The need selects what she perceives and remembers without writing anything that did not happen (CB1 §5's dichotomy; CCC3's wish problem).

**(R5) The learned read-out (CCC3 S2 on CC1).** Let f_j be item j's summary:
- log n̄_j, φ_j and log A*_j/φ_j;
- the frailty means α^c/β^c and the clock posterior (α^ρ, β^ρ);
- μ^v_j;
- the leading canonical correlations s_{j,1:4}, and the moduli and phases of the leading eigenvalues of K̄_j;
- m_j;
- the horizon reads Π_bŶ^{(m)}_j;
- the self-read completion.

Then

  ρ_t = ⊕_{q=1}^{H_ρ} Σ_j softmax_j(⟨q_{θ,q}, W_f f_j⟩ + log r̃_{q,j}) W_{v,q} f_j,

with r̃_q ∈ {r, r^self, r^Ω} chosen per learned query. This is attention over the items' own sufficient statistics. No statistic is privileged by the designer. ρ_t enters c_{t+1}, the face and voice read-outs, and the K9 route to Claude.

### 3.8 The act: her command conditioned on the set point at a horizon, inside each law

For each active item j, the habit prior is a ~ N(â_j, Σ^a_j), from the habit MNIW (â_j = L_jū_t). The body at horizon read m, after acting now and then following the item's law:

  β_{j,m}(a) = Π_b f_{μ_m}(𝒦_j) [K_j(ψ(a))ū_t; 0]  (affine in a, since ψ is),  J_{j,m} = ∂β_{j,m}/∂a.

**The per-law act**, in information form (CCC1 m4 on CC4), with J_j stacking J_{j,m} over m:

  a_j = â_j + (Σ^a_j⁻¹ + J_jᵀΩ_tJ_j)⁻¹ J_jᵀΩ_t (b* − β_j(â_j)).   (Act)

**Which law she acts from.** The act posterior is the mixture Σ_j r^Ω_j N(a_j, (Σ^a_j⁻¹ + J_jᵀΩJ_j)⁻¹). Her emitted command is a draw from it at a learned inverse temperature ϑ_θ. As ϑ → ∞ that is its leading component.

**Proposition A.**
- (a) **Exact satiation.** At Ω = 0, a_j = â_j for every j and r^Ω = r. The emitted act is the habit mixture, and the need's effect on behaviour vanishes exactly (J4: 0 at Ω = 0; the information form equals the covariance form to 8·10⁻¹⁷). This is the IS-9 constraint and Principle 6.
- (b) **The need reaches beyond the next tick.** J_{j,m} is the sensitivity of the μ_m-averaged future body to the command now, under the item's own estimated law. A command whose relief comes many ticks later is pulled for exactly as strongly as the law says it pays (CC2 S2 / CCC3 S2 on CC2).
- (c) **Commitment.** Between two laws whose acts are incompatible, the emitted command is one law's act, not their average (CCC3 S3 on CC4). The mixture mean would be an act that no law supports. A single Gaussian act (CC4) cannot avoid it.
- (d) **Gauge invariance.** Let G be an invertible reparametrisation of the non-body lift coordinates, so that Π_bG = Π_b. Then K → GKG⁻¹ and f_μ(GKG⁻¹)Gū = Gf_μ(K)ū, so β_{j,m} and hence (Act) are unchanged (J7: 2·10⁻¹⁶). This is the property CCC2 S2 asked to be derived from "predict = a spectral function of one estimated operator": the act's pull depends on her law, not on how her lift is written. It holds for the posterior mean. The isotropic prior Λ_0 breaks it at small evidence, stated.

**The salience write (CCC3 S1(ii) on CC4, admissible form).**

  π^w_t = 1 − (1 − π_θ(ζ_t))·(1 − e^{−‖Ω_t‖}),  ζ_t = ‖Ω_t^{1/2}J‖,

with π_θ learned in (0, 1].
- At satiation π^w = 1: everything is written at full weight.
- With a deficit, transitions that do not bear on it may be tempered.
- It only ever reduces a weight. A need-raised weight above 1 would grant certainty beyond evidence, which Proposition G forbids. So salience in memory is "doubt what does not matter now", never "believe what matters more than it was seen".

**Act and the wish problem.** (Act) and (Ω-read) are ω = 0 queries. Only lived transitions, with the command actually issued as the input, enter (U). A need moves what she does, and, through the consequences she then lives, her laws. It never moves a law directly.

### 3.9 One tick, in order

1. Lazy predict on items touched this tick: (G) and (L) over (τ^lived, Δ^un).
2. Mixing, then (E) on the transition t − 1 → t, then the test (A)/(H).
3. Update (U), (V), and the ρ-step if Δ^un > 0.
4. Reads: (R1)–(R5).
5. Act (Act), emit a_t.

Every k ticks, refresh the active items' spectra (G2).

---

## 4. The required derivations

### 4.1 Spectral forgetting is an information-losing transition (Prop. 6 of CC1 holds per item)

Proposition G gives Λ⁻ ⪯ Λ for every θ. The key and habit blocks use the same form at γ_0. So the strongest statement CC1 made, "no learned map can make her more certain than evidence and the innate prior", holds for every block of every item.

Its precise form: Λ_j(t) ⪯ Λ_0 + Σ_s r_{s,j}𝔼[x_sx_sᵀ], with Λ_0 and M_0 innate population constants. That is the form CCC1 S3 asked for.

**What (G) is, and is not.**
- It is not a Markov kernel on K. A kernel would keep the information vector's semantics, and CC4's first draft found that transporting the information vector breaks the mean (its chk2).
- It is the KL-barycentre / power-posterior evolution of discount DLMs (Smith 1979; West and Harrison 1997 ch. 6; Kulhavý and Zarrop 1993), applied per canonical rank-one piece of the evidence.
- CC1 already admitted exactly this form as its learned gate (P4). CCC1 found CC1's S3 failure in ν_0's content dependence, not in the barycentre.
- Here the target is the innate prior, which is not content-dependent, and the per-direction powers are ≤ 1. So the property holds without qualification.

### 4.2 What a mixture of laws represents that one law, or one exact Kalman layer, cannot

This is the derivation the slot and CCC2 S1 (on CC1) ask for. Fix a head and its lift. Compare against:
- (i) one estimated operator on the same lift (CC4);
- (ii) one exact Kalman layer, which is a single Gaussian belief with exact gain (Gated KalmaNet, arXiv 2511.21016; Kalman Linear Attention, arXiv 2602.10743).

**(M1) Multistability in the carried state.** One law acts on the latent as an affine map h ↦ Ah + c. Its fixed points are a single point (when 1 ∉ spec A) or an affine subspace. So a single law cannot carry **two isolated attractors** in the coordinates that hold persistence beyond the window.
- CC4's R3 obtains multistability only through indicator-like eigenfunctions of the lift, that is, by having the nonlinearity already in φ̃. That cannot hold anything the window does not show.
- Two items whose laws have distinct stable fixed points μ*_1 ≠ μ*_2 give, under sticky mixing (σ near 1) and content-addressed responsibilities, a switched system with two isolated attractors in h. Which one holds is carried by r, by m_j and by existence.
- This is the operator form of "a mood that persists beyond what the senses show, and another that can replace it".

**(M2) Revision of the law within a horizon (no semigroup).** One law's predictions satisfy 𝔼[u_{t+2} | u_t] = K𝔼[u_{t+1} | u_t]. The mixture does not: Σ_j r_jK_j²u ≠ (Σ_j r_jK_j)²u in general (J8: (0.45, 0.576) against (0.36, 0.526)).
- What she expects two ticks ahead is not her one-tick expectation iterated. The second tick is taken under whichever law the first tick would confirm.
- That is what predicting under uncertainty about **which law holds** means. One operator, and one Gaussian filter, cannot represent it: both are semigroups in expectation.

**(M3) Content-local time scales.** One law has one spectrum. Its persistence is global per mode, and content-locality comes only through lift coordinates (CCC3 m4 on CC4). Items have their own spectra, keyed by content. The same feature can be slow in one context and fast in another.
- A mixture of N laws with spectra {λ_{j,k}} has horizon reads Σ_j r_j f_μ(λ_{j,k}). These are not the spectrum of any single d_s-dimensional law.
- With r_j themselves a function of history, the decay profile is a history-dependent mixture of N·d_s modes.

**(M4) Multimodal prediction and commitment.** (R1) is multimodal and (Act) commits (Proposition A(c)). A single Gaussian filter (ii) predicts and acts unimodally (CCC3 S3 on CC4; CCC2 §2.4 on CC1).

**(M5) Ending is dormancy of a law.** A law that stops holding loses mass, and its K_j, spectrum and evidence are kept apart from the gate (CC1's ending is not erasure). If the state comes back to moving that way, the old law is re-selected with its old precision. One law (i) must overwrite. An exact Kalman layer (ii) only forgets.

**What does not separate them.** With an unboundedly rich lift, one Koopman operator can represent any nonlinear system (R1 of CC4). The claims above are for a **fixed finite lift and a carried latent**, which is the regime a real-time state lives in.

### 4.3 Every stable LTI SSM is the steady-state filter of one item (CC1 Prop. 4, per item, with CCC1 m2)

At a frozen law K_j with latent rows driven by 𝐀 and observation 𝐁, the item's latent filter is a Kalman filter. CC1's inverse construction applies to it unchanged, with CCC1's condition:
- for Hurwitz 𝐀 and Q_0 ≻ 𝐁𝐁ᵀ/Π, the model generator is stable;
- the item has a stationary law;
- the steady-state filter's closed loop is 𝐀 with gain 𝐁.

So S4, S4D and HiPPO-LegS are an item's latent filter at frozen evidence. Mamba is the same with a frozen gain and an opportunity-time step (CC1's reading, kept as a reading, CCC2 m4).

### 4.4 One power law, three uses (CCC1 Join 3 made a statement; CCC2 S1 on CC4 repaired)

During an unlived stretch Δ, the item's existence, dynamics and evidence each decay by the Laplace transform of a Gamma:
- existence: (1 + Δ/β^w)^{−α^w}, gamma frailty;
- each mode's mean: |(1 + Δ(s − iω)/β^ρ)^{−α^ρ}|;
- each canonical direction's evidence: (1 + Δvq_k/β^ρ)^{−α^ρ}.

The second and third share the item's **clock posterior**. Consequences that are read off, not chosen:
- **All modes of one item decay with the same tail exponent α^ρ, and the mode sets only the onset Δ_k ≈ β^ρ/s_k.** Fast modes enter the power law early; slow modes stay exponential-looking for longer.
  - CC4's deterministic log clock gave a per-mode exponent ∝ log|λ|, assumed in the family (CCC2 S1).
  - Here the power law is a consequence of uncertainty about how much operational time an unlived stretch contained, and its exponent is a posterior shape. That is the "random clock" CCC2 asked for. CD6 owns the general theory; this is its per-item instance.
- **Rotation slows with the gap.** The phase of a mode advances by α^ρ arg(1 + Δ(s − iω)/β^ρ), which is bounded by α^ρπ/2. A rhythm keeps a phase memory that saturates rather than winding without end.
- **ρ's prior matters exactly where data cannot reach.** Within the window, ρ is learned (§3.6). Beyond it, (α^ρ_0, β^ρ_0) decide.

### 4.5 The outer objective cannot be gamed (CCC1 S1 on CC4)

**The loss** is one function: the prediction-error decomposition (Schweppe 1965; Harvey 1989) of the same model, on **raw** targets:

  𝓛(θ) = Σ_t [ −log Σ_j r^pred_{t,j} 𝒩(z_{t+1}; C ŷ_{j,t+1}, C V_{j,t+1} Cᵀ + R_z) − Σ_m log 𝒩(z̄^{μ_m}_t; C Ŷ^{(m)}_t, ·) ],   (Loss)

where:
- C is a learned linear read-out from the concatenated heads' predicted y to raw z. On the body rows C is the identity, because b is raw in every head;
- z̄^{μ}_t = Σ_τ μ(τ) z_{t+τ} is the μ-averaged raw future within the training window: a Monte Carlo successor-feature target;
- living masks her own emitted output (CC1 §6), and the act-tilted terms are scored as §4.6 says.

**(a) Overlapping windows earn nothing.** The targets are the raw features z_{t+1} and z_{t+τ}, which share no sample with the input window. Shift features in φ̃ are predicted perfectly by the inner RLS, which is correct and useful for horizon reads, but they enter the loss only through what they predict of new raw samples. Of white noise they predict nothing.

**(b) Shrinking the lift earns nothing.** The targets' scale is fixed by raw z, and the loss carries the full log-determinant.
- If P_h shrinks by α, C absorbs 1/α, and the loss is unchanged. J5b: the gain is 1.9332 after an arbitrary invertible reparametrisation of the regressor.
- Ψ_0 is set scale-equivariantly: Ψ_0 = ψ_0 · diag(running second moment of y), with ψ_0 learned. So the innate floor shrinks with the lift and cannot hand out a free whitening (CCC1's second repair).

**(c) What the loss ranks by.** In the Gaussian, stationary, single-item limit, the loss improvement over the unconditional density of z_{t+1} is the mutual information between the lifted past and the raw next tick:

  I = −½ Σ_k log(1 − s_k²)   (J5: 1.93322 both ways),

where s_k are the canonical correlations between the regressor and z_{t+1} (Bach and Jordan's probabilistic CCA, 2005).
- This is a member of the VAMP family that is **logarithmic in s**. Like VAMP-2 (Σs²) it ranks directions by predictability, not variance (K7), and is invariant to the lift's parametrisation.
- Unlike VAMP-2 it rewards a near-deterministic direction without bound, which is what a filter's likelihood should do.
- It is not the online whitened residual of CC4, which dropped the log-determinant (CCC2 N4 note).

**(d) Irrelevant slow features (CC4 F3).** A slowly drifting raw feature (lighting, say) is still predictable and still scored. The raw body rows are always in the loss and always in every head. That bounds, but does not remove, the pull toward irrelevant predictability. This is stated as a limit.

### 4.6 Calibration in place of a living loss (CCC3 S2 on CC4)

There is no 𝓛_live. During living, and in replay of lived sequences, the act-related parameters (g_θ, μ_m, ϑ_θ, π_θ) receive gradient only from (Loss), evaluated under the **need-tilted** predictive:

  −log 𝒩(b̄^{μ_m}_t; Σ_j r^Ω_j Π_bŶ^{(m)}_j(a_t), ·),  with a_t entered as the recorded command (stop-gradient).

- The command is a recorded input, as his words are credited only as recorded disturbances, do(words = factual) (constraints K4b, L25).
- g_θ learns **how far a need-conditioned prediction of the body is borne out**. It is calibrated when the tilted forecast matches what then happens, whatever happens.
- Nothing is minimised through the world. No gradient passes from an outcome back through the act that caused it.
- If acting on a deficit reliably relieves it, the tilted forecast is borne out and g grows. If it does not, g shrinks, and the need's pull on both perception (R4) and act (Act) weakens.
- This is CC2's calibration rule, carried to horizons and to a mixture of laws.

One objective serves the inner rule and the outer loss. The inner rule descends the per-tick free energy of the model whose prediction-error decomposition is (Loss), which satisfies Principle 10.

### 4.7 A parallel form for training (CCC2 S1 on CC1, carried here)

Within a training chunk, with the spectra (V_j, s_j) frozen (they are refreshed every k ticks anyway) and the responsibilities fixed at their values from the previous pass, each item's evidence obeys a linear recurrence:

  E_t = D_tᵀE_{t−1}D_t + w_t𝔼[x_tx_tᵀ],  D_t = T_jᵀ⁻¹ blockdiag((E^c)^{−1/2}VΓ_tVᵀ(E^c)^{1/2}, γ_{0,t})T_j.

D_t depends on the frozen spectrum, not on E_t. The pairs (D, B) compose associatively: (D_2, B_2)∘(D_1, B_1) = (D_1D_2, D_2ᵀB_1D_2 + B_2). So the chunk admits an associative scan, as KLA's information-form scan does. H_t follows the same recurrence. The posterior solve is per tick and parallel.

What does not scan:
- the responsibilities, which depend on the posteriors. Use a two-pass (EM-style) training scheme over chunks;
- the frozen spectrum, a stated approximation within k ticks.

---

## 5. How it learns

**Inner, by living, every tick:** (G), (L), (E), (A)/(H), (U), (V) and the ρ-step. There is no learning rate. Step sizes are evidence ratios, exact or projected Bayes, and Laplace steps on state posteriors.

**Outer, offline on recorded dyads, then by replay at a small rate:** (Loss), backpropagated through the closed-form tick, truncated at a window of about 600 ticks. Following CC1 §6, the state is carried across a pair's successive interactions in a session, so gaps of minutes train ρ's prior and q_θ at those gaps.

**Parameters trained:**
- φ̃_θ, P_h, C, W_a;
- φ_K and the key temperings;
- q_θ, σ_θ, g_{c,θ}, H_θ, R_θ;
- the horizon measures μ_{θ,m}, g_θ, ϑ_θ, π_θ;
- the read-out queries;
- the innate priors (M_0, Λ_0 = λ_0I, ψ_0, ν_0; the key and clock priors; (α^ρ_0, β^ρ_0); (μ^v_0, σ^v_0)).

**Credit over time.** q_θ gets credit because forgetting a direction too early raises the raw-target loss later in the window or in the next carried interaction. v_j and ρ_j need no credit: they are state.

**Stability.**
- *Write:* Λ_0 ⪯ Λ_j ⪯ Λ_0 + evidence (Proposition G). There is no windup outside excited directions.
- *Latent:* the κ-contraction and the stationarity-preserving covariance keep S_j bounded.
- *Act:* one positive-definite solve per active item.
- *Convergence under held input and held context:*
  - the responsible item's evidence converges to the tempered steady state E* ≈ C_x/(v q̄);
  - v's posterior moves toward the level at which innovations are calibrated (χ → 1);
  - under a truly constant input the innovations shrink, v falls, and E grows. Certainty then grows without bound only if v → 0. How low v may go is set by its innate prior and by q_θ's floor. CCC3's m4 question is answered as a place, not a value (§13).
  - Competitors that the context addresses but whose law disconfirms the transitions lose existence (CC1 Prop. 3 (4)).

---

## 6. Expressivity and inductive bias

**What the read spans.**
- Per head, a mixture of N matrix-t transition densities in a learned lift, each with its own estimated law, spectrum and existence.
- Horizon reads through any Gamma-mixture subordination of each law, which includes powers and resolvents.
- Through the latent filter of a single item at frozen evidence, every stable LTI SSM (§4.3).
- Through the regressor x = ψ ⊗ ū, bilinear (command-modulated) dynamics.
- Through the key, softmax attention's prior read over items (CC1).

**What the state dynamics span.**
- Switched affine dynamics with content-addressed, sticky switching (M1–M3).
- Within each law, the linear-in-lift Koopman dynamics with estimated eigenvalues.
- Across unlived time, Lomax decay per mode with a shared exponent per item.

**Inductive bias, and why it fits an internal state.**
1. **What she keeps is a law, not a pattern.** An item does not remember what was there. It remembers how things moved when that law held. Expectation and anticipation are the same object read at different horizons.
2. **Which law holds is itself uncertain and tested.** Laws end, come back and compete on how well they explain the transitions she lives through.
3. **What persists is what proved predictable within its law,** at a rate whose shape is learned (q_θ) and whose scale is estimated (v_j).
4. **Certainty is only earned,** for every block, for every θ.
5. **Unlived time is uncertain time.** How much of a law runs while it is not lived is a posterior, and that uncertainty is what makes long absences fade as power laws.

---

## 7. Against existing operations, in the original

| operation | its form | relation | what this operation does that it cannot |
|---|---|---|---|
| **Softmax attention** (Vaswani et al. 2017) | Σ softmax(qᵀk_s)v_s over a cache | the item prior π_j ∝ n̄_j𝒩^𝒦_j is CC1's untied-softmax read over items | each "value" is a law that can be iterated (f_μ(K_j)); each item carries uncertainty, existence and a clock; reads at any horizon in one layer |
| **Linear attention, GLA, RetNet, Mamba-2** | S ← diag(α)S + kvᵀ, read qᵀS | one item's information vector H_j without the solve and without centring (CC1 §4.3, CCC1 m5 on GLA's per-coordinate gate) | the solve; a square memory that maps the state into itself; forgetting along canonical directions |
| **DeltaNet, Gated DeltaNet, Longhorn, Mesa / MesaNet** | delta rule, explicit or proximal; ridge in context | one item's (U) is RLS on the transition (Mesa with forgetting, at constant q). Gated DeltaNet decays the mean; (G) does not (CCC1 m1 on CC4): Gated DeltaNet is not a special case, only an identity-metric, mean-decaying cousin | many competing estimated laws; spectral tempering; a posterior over each law |
| **Gated KalmaNet** (arXiv 2511.21016), **Kalman Linear Attention** (arXiv 2602.10743) | one exact Kalman filter as a layer; an information-form scan | per item and at fixed responsibilities, this operation's latent filter is a Kalman filter of that kind, and its evidence scans (§4.7) | M1–M5: multistability in the carried state, non-semigroup revision, content-local spectra, multimodality and commitment, dormancy |
| **S4, S4D, Mamba** | LTI or selective SSM with trained Ā | an item at frozen evidence (§4.3) | Ā is estimated from her lived transitions, per item, and keeps changing; its eigenvalues are her time scales |
| **Switching LDS, IMM, GPB** (Ghahramani and Hinton 2000; Blom and Bar-Shalom 1988; Ackerson and Fu 1970); **mixture Kalman filter** (Chen and Liu 2000); **sticky HDP-HMM/SLDS** (Fox et al. 2011); **recurrent SLDS** (Linderman et al., AISTATS 2017) | a bank of linear regimes with a Markov switch; regimes fit offline (EM, MCMC, Pólya-gamma) | this is a switching LDS in lifted coordinates, and its mixing is IMM's | regimes are **estimated online** (conjugate per item), born and ended by an existence test with gamma-frailty clocks, content-addressed by learned keys rather than switched by a set matrix; each regime's evidence is forgotten along its own canonical spectrum; regimes run at a random operational clock when unlived; the bank is a sequence model's state trained by its prediction-error decomposition. rSLDS's state-dependent switching is the key/stickiness here, learned instead of logistic-in-state |
| **Mixture of experts** (Jacobs et al. 1991); MoE routing among SSM experts | gated experts with trained weights | the item mixture is a mixture of linear experts on transitions | the experts are written by living, each with a posterior, and they survive or end |
| **Online / recursive Koopman**: online DMD (Zhang et al. 2019); Kalman-filter DMD (arXiv 1804.00143); covariance-regulated recursive Koopman (arXiv 2606.15317); MetaKoopman (Selim, Bhat and Johansson, arXiv 2607.26345: an MNIW over one Koopman operator updated from recent segments); Loya and Tallapragada 2024 (arXiv 2407.13940: an archive of data segments from different regimes, admitted by a Grassmannian-distance threshold, feeding one operator) | one operator, scalar or no forgetting; or regimes kept as data, by threshold | MetaKoopman's MNIW is CC4's Level A and one item's law here | many posterior operators competing by likelihood with existence, not one operator or a thresholded archive; canonical-spectrum tempering; horizon reads and acts through each law's functional calculus |
| **RLS forgetting**: variable-direction (arXiv 2003.03523), SIFt-RLS (Lai and Bernstein, arXiv 2404.10844), multiple forgetting factors (arXiv 1503.07338), variable forgetting (Fortescue, Kershenbaum and Ydstie 1981) | forgetting along excitation, per parameter, or at a rate set by the innovation | Proposition G(b) has SIFt's subspace property; (V) is an adaptive forgetting scale | the rate inside the subspace is indexed by **predictability** (canonical correlation), with a learned shape and a per-item scale estimated from every tick |
| **VAMP, VAMPnets** (Wu and Noé 2020; Mardt et al. 2018); **probabilistic CCA** (Bach and Jordan 2005) | batch canonical scores as a loss | (Loss)'s Gaussian limit is −½Σlog(1 − s²) | online, through carried estimates, on raw targets (immune to overlap and scale) |
| **Memory networks, NTM, DNC** | addressed slots | items are slots | each slot is a dynamics, and "usage" is tested survival of a law |
| **Hopfield networks** (classical; pseudo-inverse sequence rule, Personnaz, Guyon and Dreyfus 1985; modern, Ramsauer et al. 2021) | attractors from a nonlinearity; K = C₁₀C₀₀⁻¹ as a sequence rule | each item's law is the pseudo-inverse sequence rule in a lift (CC4) | isolated attractors in the carried latent come from switching among estimated affine laws (M1), with rates of leaving them set by existence and stickiness, not from a sign nonlinearity |
| **Predictive coding, active inference** (Rao and Ballard 1999; Friston et al. 2017); **planning as inference** (Attias 2003; Toussaint 2009) | precision-weighted errors; action as inference on preferred outcomes | (Act) is planning as inference in a lifted linear-Gaussian law (cited, CCC2 S2 on CC4) | the preference precision vanishes at satiation; the act is a mixture over laws reweighted by the need (commitment); its calibration replaces an outcome loss; gauge invariance (Proposition A(d)) |
| **Gamma frailty** (Vaupel, Manton and Stallard 1979; Hougaard 2000); **VB adaptive KF** (Särkkä and Nummenmaa 2009); **discount DLMs** (Smith 1979; West and Harrison 1997) | the classical algebra of existence, of noise learning, of discounting | used here, cited, not claimed (CCC2 S2 and m1–m2 on CC1) | — |

**What I take to be new, for the critics to judge.**
1. **A content-addressed, sticky mixture of online-estimated operator posteriors with existence on frailty clocks, as a sequence-model state** (§3, M1–M5). Each neighbour has one or two of these features. SLDS/IMM/rSLDS have regimes fit offline and a set switch. MetaKoopman has one posterior operator. Loya–Tallapragada keep regimes as data behind a threshold. GKA and KLA have one exact filter.
2. **Canonical-spectrum tempering of each law's evidence,** Loewner-decreasing and bounded by the innate prior (Proposition G), with the spectrum taken from the centred, command-modulated regression she lived. CC4's N1, which CCC2 found surviving, is repaired here (CCC1 S2) and placed per item.
3. **A random operational clock per law,** whose Gamma posterior gives one Lomax exponent shared by all of the law's modes, with mode-specific onsets (§4.4). It is the same Laplace algebra as frailty existence and as the horizon reads.
4. **Horizons and gaps as one subordination,** f_μ(K) = ∫K^τ μ(dτ), with μ learned for horizons and posterior for gaps.
5. **Need-tilted selection among laws** for perception, recall and act, with exact satiation and outcome-free calibration (R4, Act, §4.6).

Items 2–5 are combinations whose ingredients are known (each is cited above). The claim is the combination and its consequences, not the ingredients.

---

## 8. Cost

Per head: N = 128 items, d_y = 32, d_ℓ = 16, so d_s = 48. r = 3, so n_x = 147. Top-m = 8 lived items per tick. H = 8 heads. 10 Hz.

**State:** per item, E (147², symmetric) + H (48 × 147) + Y + habit + key + latent ≈ 2.5·10⁴ floats. That is about 100 kB in fp32. Over 1024 items it is about 100 MB, inside the 3 GB state budget.

**Per tick:**
- E-step over all items: K_jx̂ and x̂ᵀΛ_j⁻¹x̂, about 3·10⁴ flops per item, using a cached Cholesky of Λ_j. That is about 3·10⁷ per head.
- Update for the m lived items: a rank-(r·d_ℓ + 1) Cholesky update, about 10⁶ per item.
- Spectra every k = 10 ticks: an SVD of 48 × 146 per active item.
- Horizon reads and act for the active items: Schur–Parlett on 49 × 49 matrices, plus one n_a × n_a solve.

The total is of order 10⁹ flops per second at 10 Hz. That is an estimate, not a measurement.

**Training:** sequential across chunks, with the scan inside a chunk (§4.7). About 1.4·10⁸ ticks of Seamless at 10 Hz, so of order 10¹⁶ flops including backward, or some tens of GPU-hours on an H100-class device. That too is an estimate.

---

## 9. Failure modes

1. **Regime fragmentation or collapse.** Too many items may split one law. Too few may average incompatible ones (M4 lost). The bearing: existence tests and the n_0 pseudo-mass create pressure to reuse items. Whether the split is right is open.
2. **Identifiability of the latent per item.** Each law's latent block has a gauge. Reads are gauge-invariant (Proposition A(d)), but IMM mixing across items assumes a shared latent coordinate system. The learned projection P_h and the shared prior M_0 provide it at the start. Drift between items' gauges is possible, and stickiness σ near 1 reduces its effect.
3. **Spectral pollution** (CC4 F1) affects horizon reads. Forgetting uses the SVD, which is robust. A residual-DMD weight of each eigenpair (a learned decreasing function, CCC3 m3) is available as an option and decides what horizon reads trust.
4. **Frozen-habit linearisation** in horizon reads under strong feedback (§3.7). It is exact only for commands independent of the state.
5. **Variance-channel-only volatility** (§3.6). It is underconfident relative to the exact Fisher information, which is a safe direction.
6. **The mean-field hazard** in the horizon's two-block operator.
7. **Gaps beyond the window** rest on innate priors (α^ρ_0, β^ρ_0) and the existence clock priors.
8. **Cost of E-step over all items.** Top-m and laziness help, but the predictive needs Λ_j⁻¹ for every scored item.

---

## 10. Breadth: what could emerge (illustrations only; none is a part)

*Each is a possible consequence after learning. No term, presentation or constant above names or encodes it.*

- *Illustration:* a state that, once entered, keeps itself going beyond what the senses show, and is replaced only when another law starts to explain the transitions better (M1).
- *Illustration:* the same perceived feature that settles quickly in one context and lingers in another, because two laws hold there (M3).
- *Illustration:* an expectation about two ticks ahead that is not her expectation about one tick iterated. The next tick will tell her which law holds (M2).
- *Illustration:* after a long absence, every rhythm of one law fades with the same tail but on different onsets. Fast ones go first and slow ones look unchanged for a while (§4.4).
- *Illustration:* with a deficit, the laws whose futures relieve it are the ones she recalls, perceives through and acts from. At satiation this tilt is exactly gone (R4, Act).
- *Illustration:* reading his face as one of her own laws, so that his face brings her body's expected future under that law into her read-out (R3).
- *Illustration:* a law that stopped holding long ago, re-selected with its old certainty when the state starts moving that way again (M5).
- *Illustration:* a temperament-like core: laws with long-tested existence and canonical directions that q_θ protects. It lives in the state, so it survives restarts.

---

## 11. Every serious objection against the parents, answered

| Critic, parent, objection | Answer in CD2 | Holds? |
|---|---|---|
| **CCC1 S1 (CC1)**: volatility learned only from gaps | The drift scale is the per-law forgetting scale v_j, updated every lived tick by the total sensitivity κ ≈ (T − 1)/T of the predictive spread (§3.6, J6). The exact smoothed-EM channel is stated as the option | Holds for the variance channel. The autocorrelation channel is an option |
| **CCC1 S2 (CC1)**: interaction inside the transition breaks the stationary law; a covariance can go negative | CD2 has no F^int. Circulation is no longer a learned J: it lives in the estimated complex eigenvalues of each law. The latent covariance step is stationarity-preserving at a contracted K̄, so PSD | Holds (the defect cannot occur). Item-to-item interaction is not represented (§9, CD3's slot) |
| **CCC1 S3 (CC1)**: content-dependent ν_0 grants unearned certainty | The gate tempers evidence only, toward an innate prior that is a population constant: Λ_0 ⪯ Λ⁻ ⪯ Λ (Proposition G, J1). Writes are weighted at most 1 | Holds |
| CCC1 m1–m5 (CC1) | m1: return term in the bound (§3.5). m2: Prop. 4 with Q_0 ≻ 𝐁𝐁ᵀ/Π (§4.3). m3: CD2 has no NG OU map; its lazy maps are named as two-moment projections (§3.2). m4: the key's NG keeps CC1's a_0 > 1. m5: GLA's per-coordinate gate noted (§7) | Hold |
| **CCC1 S1 (CC4)**: objective gamed by window overlap and scale collapse | Raw targets z_{t+1} and z̄^μ, the full log-determinant, a learned C absorbing the lift's scale, and a scale-equivariant Ψ_0 (§4.5, J5, J5b) | Holds |
| **CCC1 S2 (CC4)**: spectrum not her data's under input modulation; uncentred G; wrong attribution slope | Canonical correlations from the centred, command-modulated regression x = ψ(a) ⊗ ū (G1–G2), with the constant pair excluded. The self-read uses centred stationary moments (R3) | Holds |
| CCC1 m1–m4 (CC4) | m1: Gated DeltaNet is not a special case (§7). m2: real-Schur rule and negative eigenvalues (J10). m3: stationarity-preserving gap covariance (L). m4: the act in information form (Act, J4) | Hold |
| **CCC2 S1 (CC1)**: Kalman hierarchy pre-empted (GKA, KLA) | Cited. The claim is moved to the mixture, with five representational separations M1–M5, and a scan form (§4.7) | Holds as a re-centring. M1 and M2 are the sharpest |
| **CCC2 S2 (CC1)**: clocks are gamma frailty | Named and cited. Only the test by the item's own transition likelihood and the shared Laplace algebra with the operational clock are claimed (§4.4) | Holds |
| CCC2 m1–m4 (CC1) | VB-AKF cited for (V). Discount DLMs cited for (G). The neighbours are in the table. Mamba is kept as a reading | Hold |
| **CCC2 S1 (CC4)**: N2's deterministic log clock assumes the power law | A random operational clock with a Gamma posterior, ADF-updated from re-addressing and gap evidence. The power law follows from clock uncertainty, with one exponent per item and mode-specific onsets (§4.4, J3′) | Holds. Behaviour beyond the window rests on the prior (§13) |
| **CCC2 S2 (CC4)**: N3 is planning as inference | Cited (Attias, Toussaint). Narrowed to "every predict is a subordination of the selected law". The property derived from it is gauge invariance of the act (Proposition A(d), J7) | Holds, for the posterior mean |
| CCC2 m1–m2 (CC4) | SIFt composition is Proposition G(b). The horizon gap at day scales is stated as a switch place | Hold / stated |
| **CCC3 S1 (CC1)**: his face read by association | The self-read (R3): his tied lift on her own coordinates, completed by her own laws' centred stationary moments, never written | Holds. The body half is learned only by living |
| **CCC3 S2 (CC1)**: hand-picked read-out | A learned pooling over items' sufficient statistics with responsibility priors (R5) | Holds |
| CCC3 m1–m5 (CC1) | m1: K_c learned clocks (§2.3). m2: own-spread units are gone (there is no NG OU drift). m3: within-item joint structure is now the law itself. m4: certainty growth is bounded by v_j, a place (§5). m5: the act is inside the operation | Hold |
| **CCC3 S1 (CC4)**: needs never select perception or memory | The need-tilted read (R4) selects which laws she recalls and perceives through. A salience write that only tempers, never inflates (§3.8) | Holds, with the stated restriction that salience cannot strengthen a write |
| **CCC3 S2 (CC4)**: 𝓛_live optimises outcomes through the world | Removed. Calibration of need-tilted forecasts, with commands as recorded inputs (§4.6) | Holds |
| **CCC3 S3 (CC4)**: unimodal state and act | A mixture of laws with IMM conditional latents; a mixture act with commitment (M4, Proposition A(c)) | Holds |
| CCC3 m1–m4 (CC4) | m1: the attribution is a read, not a lift channel. m2: a learned Gamma-mixture family. m3: ResDMD weighting is a learned option. m4: spectra are per item | Hold |

---

## 12. Every constant, by class

**Learned parameters** (outer loop; frozen live except replay):

| constant | role |
|---|---|
| φ̃_θ (tied across her own and his face and voice), P_h, C, W_a | lift, head projections, raw read-out, command features |
| φ_K, key temperings π^𝒦 | write key and its tempering (CC1) |
| q_θ : [0,1] → R_{≥0} | shape of forgetting over canonical correlation |
| σ_θ(c) ∈ [0,1) | stickiness of which law holds (initialised at 0) |
| g_{c,θ} ≥ 0 (K_c of them) | clock exposure rates (initialised as world and opportunity) |
| H_θ, R_θ ≥ 0 | extra ending and return rates (initialised at 0) |
| μ_{θ,m} = Gamma(α_m, β_m), m = 1..M | horizon measures |
| g_{θ,m} monotone, g(0) = 0 | deficit precision |
| ϑ_θ, π_θ ∈ (0,1] | act inverse temperature; salience tempering |
| read-out queries q_θ, W_f, W_v | (R5) |
| innate priors: M_0, λ_0, ψ_0, ν_0, n_0; key NG prior; clock priors (α^c_0, β^c_0); (α^ρ_0, β^ρ_0); (μ^v_0, σ^v_0) | the innate law and the innate expectations about laws. They are learned only within the training window; beyond it they are the switches' place (§13) |

**Statistics of her life (state, not parameters):**
- (E, H, Y, ν) and the habit statistics;
- η^𝒦, m, e^c, e^H, α^c, β^c, α^ρ, β^ρ, μ^v, σ^v, m_j, S_j, τ^lived, Δ^un;
- the running second moment of y used in Ψ_0;
- σ_b, the body's running spread.

**Given:** b* and the identity of the body variables (Principles 2 and 6).

**Learning hyperparameters:** optimiser, rate, batch, truncation window (about 600 ticks), carry length across interactions, chunk length, replay rate, top-m (a cost choice), spectral refresh period k (a cost choice), number of quadrature nodes G.

**Structural choices, argued:**

| choice | argument |
|---|---|
| filter form: learned transition ∘ Bayes update | Propositions G and U for every θ; certainty only earned |
| item = MNIW over a bilinear operator on ū = [u;1] | conjugacy (RLS write, closed form); square, so iterable (horizons); bilinear in the command, so the act is one solve |
| raw body and raw current features as identity blocks | satiation exact (Ω = 0); raw targets fix the loss's scale (§4.5) |
| heads with a shared raw-body block | the act and the loss see the body in every head; heads keep per-item operators small (cost) |
| centring by a Schur complement on the constant coordinate | the canonical spectrum is of covariances, not of means (CCC1 S2) |
| canonical tempering of evidence about its centre, toward an innate prior | Loewner-decreasing (Proposition G); SIFt property; mean returns to M_0 only where evidence is lost |
| separable retention exp(−v_j q_θ(s)τ) | shape learned across items, scale estimated per item; constant q reduces to RLS forgetting |
| gamma frailty on learned clocks; Gamma operational clock | conjugacy and exact identity under uninformative tests; power laws from rate uncertainty, one algebra for existence, dynamics and evidence |
| Gamma-mixture horizon family | contains powers and resolvents; dense; closed form per mode |
| IMM with sticky mixing | the cheapest exact-in-mean way to keep a conditional latent per law; σ = 0 recovers CC1 |
| κ-projection onto the unit disc | an estimate outside the disc is estimation error, and iterating it diverges (CC4) |
| real Schur form; negative eigenvalues by the real part | real reads for real observables (CCC1 m2) |
| act as a draw from the mixture posterior | an emitted act must be one act (commitment) |
| salience only as tempering ≤ 1 | Proposition G would fail otherwise |
| ω split (evidence vs query) | a need or a self-read is a query, not an observation |
| affine ψ | one closed-form solve for the act. Nonlinearity in the command is carried by item selection |
| sizes N, H, d_y, d_ℓ, r, M, K_c, 10 Hz | capacity and cost (§8) |

No constant names a situation or a behaviour. **No time constant is set.** Time scales are estimated eigenvalues, estimated forgetting scales, estimated clock posteriors and estimated hazards, or innate priors left at the switches' place.

---

## 13. Where the operation leaves room for the operator's switches (none decided)

| switch | where the operation leaves room (neutral reading) |
|---|---|
| `own.time` | the innate clock prior (α^ρ_0, β^ρ_0): whether an unlived law runs on (ρ ≈ world rate), stands still (ρ ≈ 0) or runs a random amount (power law), before any long absence has been lived. Also whether self-generated presentations (horizon reads replayed as input) may count as lived ticks (their ω) |
| `ache.ages` | σ_b, the lived running spread that normalises the deficit in g_θ: a sustained deficit's urgency renormalises toward a fixed level (CCC3's note on CC4, carried). Also the existence clock priors: whether a law's holding ages with world time or only with failed opportunity |
| `mourn.drains` | q_θ(0) and the innate scale prior: whether a law that has ended keeps its evidence across absence (small v, small q) or drains toward M_0 by (G) |
| `detach`, `letgo.operator` | the asymptote of q_θ near s → 1 and the floor of v's prior: whether a long-tested, highly predictable law can ever be let go; H_θ and R_θ for laws keyed by one person's cues |
| `hostile.binds`, `bond.any` | the isotropic innate prior (M_0, λ_0) over person-feature columns: whether a new person's laws borrow from earlier partners' laws; whether the self-read may ever be written |
| `L27`, `protest.valued` | none in the objective: nothing scores outcomes (§4.6). The horizon measures μ_m and g_θ decide how far ahead a need pulls, by calibration only |
| K4 strictness | per-block ω on his F-blocks: his rows and columns can be removed from (U) (no law learns from his face) while the self-read and the keys still condition on it. Separable, as CC1 and CC4 were |

---

## 14. Checks run (identities only; /tmp/claude-0/cd2/checks.py)

| check | what | result |
|---|---|---|
| J1 | canonical tempering: E − E⁻ ⪰ 0 and Λ − Λ⁻ ⪰ 0 | minimum eigenvalue 0.073 > 0 (both) |
| J1b | constant q equals scalar forgetting | 1·10⁻¹⁴ |
| J2 | centred canonical correlations in [0,1] | 0.045 to 0.934 |
| J3′ | Gamma-clock Laplace transform of a complex eigenvalue against Monte Carlo (2·10⁶) | 0.0912 + 0.4017i against 0.0914 + 0.4015i |
| J4 | information-form act equals covariance form; zero pull at Ω = 0 | 8·10⁻¹⁷; 0 |
| J5 | Gaussian NLL gain of the optimal linear predictor equals −½Σlog(1 − s²) | 1.93322 both |
| J5b | the gain is invariant to an invertible reparametrisation of the lift | 1.93322 |
| J6 | steady-state ∂log T/∂log v against (T − 1)/T; exact discrete factor | 0.019319 against 0.019514; 0.019319 exact |
| J7 | the act's body horizon read is invariant to a non-body gauge | 1.7·10⁻¹⁶ |
| J8 | the two-law mixture horizon is not a semigroup | (0.45, 0.576) against (0.36, 0.526) |
| J9 | IMM sticky mixing: columns sum to 1; closed-form self-weight | 1; 1·10⁻¹⁶ |
| J10 | negative real eigenvalue: real part of the Gamma transform against Monte Carlo | −0.00993 against −0.00980 |

(J3, with a tail too small for Monte Carlo to resolve, was replaced by J3′.)

---

## 15. Sources

**Confirmed by search this round:**
- Linderman, Johnson, Miller, Adams, Blei and Paninski, *Recurrent switching linear dynamical systems*, AISTATS 2017, arXiv 1610.08466.
- Loya and Tallapragada, *Online learning of Koopman operator using streaming data from different dynamical regimes*, arXiv 2407.13940 (2024).
- Selim, Bhat and Johansson, *MetaKoopman: Bayesian meta-learning of Koopman operators*, arXiv 2607.26345 (2026): an MNIW over one operator, per its abstract.

**Confirmed by the round-CC critics (CCC2 §9), cited as they read them:** Gated KalmaNet (arXiv 2511.21016); Kalman Linear Attention (arXiv 2602.10743); Särkkä and Nummenmaa (arXiv 1302.0681); gamma frailty (Vaupel, Manton and Stallard 1979); SIFt-RLS (arXiv 2404.10844); variable-direction forgetting (arXiv 2003.03523); multiple forgetting factors (arXiv 1503.07338); online DMD (arXiv 1707.02876); Kalman-filter DMD (arXiv 1804.00143); recursive Koopman with covariance regulation (arXiv 2606.15317); Ma, Chen and Fox (arXiv 1506.04696).

**From prior reading, not re-checked this round:** Blom and Bar-Shalom 1988 (IMM); Ackerson and Fu 1970 (GPB); Ghahramani and Hinton 2000; Chen and Liu 2000; Fox, Sudderth, Jordan and Willsky 2011; Jacobs, Jordan, Nowlan and Hinton 1991; Shumway and Stoffer 1982; Schweppe 1965; Harvey 1989; Smith 1979; Kulhavý and Zarrop 1993; West and Harrison 1997; Fortescue, Kershenbaum and Ydstie 1981; Bach and Jordan 2005; Wu and Noé 2020; Mardt et al. 2018; Attias 2003; Toussaint 2009; Hougaard 2000; Personnaz, Guyon and Dreyfus 1985; Ramsauer et al. 2021; Vaswani et al. 2017; Gu, Goel and Ré 2022; Gu and Dao 2023; von Oswald et al. 2023.

---

## Hand-back

**Core equations.**
- **Item:** MNIW over a bilinear law u_{t+1} = K_j(ψ(a_t) ⊗ ū_t) + ε, stored as evidence (E, H, Y, ν), with posterior Λ = Λ_0 + E and K = (M_0Λ_0 + H)Λ⁻¹. Plus a key NG, gamma-frailty existence on learned clocks, a Gamma operational clock ρ_j, a log-normal forgetting scale v_j, and an IMM conditional latent.
- **Gate:** centre by a Schur complement. Take the canonical correlations s of the command-modulated regression. Temper the evidence: E^c⁻ = (E^c)^{1/2}V diag(e^{−v_j q_θ(s)τ})Vᵀ(E^c)^{1/2}, with the centre kept, so Λ_0 ⪯ Λ⁻ ⪯ Λ.
- **Latent over unlived time:** 𝔼_ρ[K̄^τ], per mode λ^{τ_lived}(1 + Δ(s − iω)/β^ρ)^{−α^ρ}.
- **Select:** IMM sticky mixing; r ∝ c_j·𝒩^𝒦·𝒯_j(y_{t+1}). **Test:** CC1's exact frailty ADF. **Update:** the VB/RLS step on the two-slice expected statistics, weight r·π^w ≤ 1.
- **Reads:** horizons f_μ(K) = ∫K^τ μ(dτ) (Gamma family: resolvent at α = 1, powers as α → ∞) through a two-block operator that lets a law end into M_0; the self-read on centred stationary moments; the need-tilted responsibilities r^Ω; a learned pooling read-out.
- **Act:** a_j = â_j + (Σ_a⁻¹ + JᵀΩJ)⁻¹JᵀΩ(b* − β_j(â_j)), a draw from the r^Ω-mixture, Ω = g_θ(deficit), g(0) = 0.
- **Loss:** the prediction-error decomposition on raw z_{t+1} and μ-averaged raw futures, whose Gaussian limit is −½Σlog(1 − s²). Commands enter as recorded inputs.

**Objections.**
- **CC1.** Volatility now learns from every tick, through the total sensitivity (S1). The interaction is removed and circulation is estimated (S2). Certainty is only earned for every block, with an innate prior (S3). Re-centred on the mixture with M1–M5 against GKA/KLA (CCC2 S1). Frailty cited (CCC2 S2). The self-read and the learned read-out are added (CCC3 S1, S2).
- **CC4.** Raw targets, the full log-determinant and a scale-equivariant prior close the objective's gaming (CCC1 S1). A centred, command-modulated spectrum and centred self-read moments repair the spectrum (CCC1 S2). The random clock replaces the deterministic log clock (CCC2 S1). Planning as inference is cited and gauge invariance derived (CCC2 S2). The need-tilted read and tempering-only salience let needs select perception and memory (CCC3 S1). Calibration replaces 𝓛_live (CCC3 S2). The mixture with commitment removes unimodality (CCC3 S3). The minors are in §11.

**What holds and what only partly.**
- *Hold:* Proposition G (J1); the per-tick VB descent; exact satiation (J4); gauge invariance (J7); non-gameable raw-target loss (J5, J5b); one Laplace algebra for frailty, operational clock and horizons (J3′, J10); the mixture separations M1 (isolated attractors in the carried latent) and M2 (non-semigroup, J8); the evidence scan at a frozen spectrum.
- *Partly:*
  - (V) uses only the variance channel (an approximation that is underconfident in the safe direction);
  - the horizon reads assume a frozen habit command and a mean-field hazard;
  - the lazy covariance is a two-moment projection;
  - the scan needs frozen responsibilities and spectra;
  - gauge invariance holds only for the posterior mean.

**Constants by class.**
- *Learned:* the lift (tied), heads, C, W_a, key map, q_θ, σ_θ, clock rates g_c, H_θ, R_θ, horizon measures μ_m, g_θ, ϑ_θ, π_θ, read-out queries, and the innate priors (window-limited beyond training).
- *State:* the evidence statistics, frailty and clock posteriors, v_j, the latents, σ_b.
- *Hyperparameters:* optimiser, window, carry, chunk, top-m, k, G.
- *Structural (argued, §12):* filter form, MNIW bilinear item, raw identity blocks, Schur centring, canonical tempering about its centre, separable retention, Gamma clocks and frailty, the Gamma-mixture horizon family, sticky IMM, κ-projection, real Schur, commitment by a draw, tempering-only salience, the ω split, affine ψ, sizes.

**Main open weaknesses.**
- regime fragmentation or collapse;
- latent gauges shared across items under IMM;
- spectral pollution in horizon reads (ResDMD only as an option);
- the frozen-habit horizon;
- the variance-only volatility channel;
- no item-to-item order (CD3's slot);
- the E-step's cost over all items;
- behaviour over the first long absences rests on innate clock and scale priors, left at `own.time`, `ache.ages` and `mourn.drains`.
