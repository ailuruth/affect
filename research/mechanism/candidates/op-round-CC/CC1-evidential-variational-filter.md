# CC1: The evidential variational filter (EVF). One predict/update operation over items that carry their own evidence and their own clocks

Designer CC1, round CC (core operation, deepening slot), 2026-12-14. Slot: the join of CB1 (evidential mobility flow) and CB2 (learned clocks), written as a single predict/update operation (00-brief.md, CC1 row; critic-CCB1.md §4 and §6).

**Binding sources read.** 00-brief.md of round CC; problem-core-operation.md; brief.md (Goal, Long-term goal, Principles); problem-internal-state-v2.md; constraints.md §1–3; round CA (CA1, CA2, critic-CCA1 §4 and §6); round CB (CB1, CB2, critic-CCB1, especially §4 and §6).

**No validation was run.** No simulation, scripted partner, gate or benchmark. The only computations are twelve identity checks (I1–I12, §15) in /tmp/claude-0/cc1/checks.py, plus the arithmetic of two marked illustrations in /tmp/claude-0/cc1/gapnums.py.

---

## 0. The operation in one paragraph

Her state is a set of items. Each item is a posterior over the parameters of one cause: a Normal–Gamma per observed coordinate (key and raw content), a Gaussian over a latent block, a "still holds" probability with Gamma posteriors over two ending hazards (per unit of world time and per unit of opportunity time), and Inverse-Gamma posteriors over two drift volatilities. Every tick is **one filter step**:
- **Predict.** Push every item through a learned transition: survival on both clocks, drift and reversion as a diffusion whose stationary law is the innate item field (reversion rate fixed by fluctuation–dissipation from the item's own volatility), circulation on the latent, and one learned gate. All learned departures from Bayes live here, as parts of the transition, and each can only lose information.
- **Update.** Condition on what happened with one mirror-descent step of unit length in natural parameters (Bayes' rule). In mean coordinates that step is CB1's natural-gradient mean flow. On the latent block it is recursive least squares / Kalman, the Mesa layer's step.
- **Test.** Project each item's clocks by an exact assumed-density step, which is the identity whenever the tick carries no information about that item.

Every read (prediction, completion, the act) is the same filter's posterior predictive, queried without an update. The outer loss is the filter's own prediction-error decomposition of the likelihood.

---

## 1. Objects

**Joint space.** R^D = 𝒦 ⊕ 𝓛 ⊕ 𝒱, as CB1 §1:
- 𝒦 (key, d_k);
- 𝓛 (latent, d_ℓ; observed only through learned linear maps);
- 𝒱 (raw typed content, d_v ≈ 280: her face and voice, his face and voice, both transcripts, timing, her body variables).

Availability masks carry typing, missing channels and the own-voice echo (π_c = 0).

**Context, keys, presentations.** These are unchanged from CB1:
- context c_t = [x_t, b_t, ρ_{t−1}];
- untied deep maps for the write key k_t = φ_K(c_{t−1}, x_t) and the read query q_t = φ_Q(c_t), each norm-augmented;
- a presentation P = (o, π, A, Π, ω), with ω = 1 for evidence and ω = 0 for a query.

One repair (CCB1 m3): the augmentation coordinate of an item's key mean is *derived*, √(R² − ‖μ̄^𝒦_j‖²), and is not stored as an averaged coordinate. The untied-softmax read (CB1 §4.3a) is then exact for consolidated items as well. Heads are H independent copies here. Their additive composition is CC2's slot. §9.4 states the interface.

**Item j of one head: the state, in natural parameters.**

| block | variables | family | natural parameters (what is stored) |
|---|---|---|---|
| content, each c ∈ 𝒦 ∪ 𝒱 | mean μ_jc, noise precision λ_jc | Normal–Gamma NG(μ̄, κ, a, b) | η_jc = (κ, κμ̄, κμ̄² + 2b, 2a) |
| latent | z_j ∈ R^{d_ℓ} | Gaussian N(ẑ, Λ⁻¹), with Λ diagonal + rank r_L | (Λ_j, h_j = Λ_j ẑ_j) |
| existence | "the cause still holds" s_j ∈ {0,1}; confirmed mass m_j | Bernoulli via exposures | (m_j, e^w_j, e^o_j, e^H_j) |
| hazards | κ^w_j (endings per world time), κ^o_j (endings per opportunity time) | Gamma × Gamma | (α^w, β^w, α^o, β^o) |
| volatilities | v^w_j, v^o_j (drift variance per unit of each clock, in units of the item's own spread) | IG × IG | (a^w, b^w, a^o, b^o) |
| bookkeeping | world time and opportunity time since the item's last update | — | (τ^w_j, τ^o_j) |

Derived (read off, never stored separately):
- μ̄ = η₂/η₁;
- b = ½(η₃ − η₂²/η₁);
- s̄² = b/(a − 1) (expected noise variance);
- λ̄ = a/b;
- the mean's posterior variance P = s̄²/κ.

The latent mean is ẑ = Λ⁻¹h.

**Alive probability and mass.**

φ_j = (1 + e^w_j/β^w_j)^{−α^w_j} · (1 + e^o_j/β^o_j)^{−α^o_j} · exp(−e^H_j),  n̄_j = n_0 + φ_j m_j.   (S1)

The first two factors are the Laplace transforms of the two Gamma posteriors (CB2 T1, one per clock). e^H is the accumulated learned extra hazard (§3.1). The mass semantics are the consistent ones CCB1 D6 asked for: weight n_0 + m_j if the cause holds, n_0 if it has ended (the content stays either way), with prior probability φ_j that it holds.

**What is not in the state.** There is no retention ρ, no per-head forgetting constant, no mobility floor and no test weight. Every time scale is either estimated (the clock posteriors) or a learned departure inside the transition.

---

## 2. The generative model the filter inverts

The operation is exact or assumed-density Bayes for one model, whose transition the learned parameters supply. Writing the model down is what makes "one operation" precise.

**Observation (one tick).** Given the items' parameters Θ and their alive states s:
- an assignment J is drawn with P(J = j | s) ∝ n_0 + s_j m_j;
- the presentation is drawn from item J: o_c ~ N(μ_Jc, λ_Jc⁻¹)^{π_c} on 𝒦 ∪ 𝒱 (tempered), and o^𝓛 ~ N(A_t z_J, Π_t⁻¹), with A_t = A_θ(c_t), Π_t = Π_θ(c_t), o^𝓛 = B_θ(c_t) (CCB1 m8: the latent observation is explicitly a function of context).

**Transition over an interval with world increment Δ^w and opportunity increment Δ^o_j.** Opportunity time is defined in §3.1.

1. *Existence.* A holding cause ends with hazard κ^w per world time, κ^o per opportunity time, plus a learned rate H_θ ≥ 0. An ended cause returns at a learned rate R_θ ≥ 0.
2. *Content drift (OU with the innate field as its stationary law).* Per coordinate, in units of the item's own spread:

   dμ = −γ_j (μ − m⁰) dt + √(v_j/λ) dW,  γ_j dt = ½ ν_0 (v^w dΔ^w + v^o dΔ^o).   (T-OU)

   The stationary law is N(m⁰, 1/(ν_0 λ)). That is the innate item prior, with pseudo-count ν_0.
3. *Latent drift and circulation* (the complete-recipe diffusion of Ma, Chen and Fox 2015):

   dz = (J_t − ½Q_j) Λ_∞ (z − m⁰_𝓛) dt + Q_j^{1/2} dW,  Q_j = v̂_j Q̃_θ,   (T-L)

   - J_t is skew (circulation);
   - Q̃_θ ⪰ 0 is diagonal plus low rank;
   - the stationary law is N(m⁰_𝓛, Λ_∞⁻¹) for every skew J (Ma et al.'s Theorem 1 with constant matrices).
4. *Learned gate.* A geometric (power) discount of each item's content and latent posterior toward the innate field, at learned non-negative rates per world time and per opportunity time (§3.1).
5. *Interaction.* The innate field is a Gibbs prior over the item configuration, ∝ exp(−E_0 − F^int). Its drift enters (T-OU)/(T-L) as −½Q ∇F^int, with F^int CB1's attention energy over the items' self-presentations (CB1 §2.3).

**Why this is still "nothing named".** Every factor is generic: survival, drift, reversion to an innate field, rotation, interaction. Whether any particular cause (a person, a topic, a bodily pattern) is slow or fast, stable or volatile, comes back or does not, is a posterior or a learned map. No term refers to a situation.

**Why the transition may depend on the context and on read-outs.** H_θ, R_θ, the gate rates, J's coefficients and A_θ, Π_θ are functions of c_t, which includes ρ_{t−1}, a deterministic function of past observations. A transition that depends only on observed history is a valid (history-dependent) state-space model. So conditioning on it keeps every exactness statement below. This is the same move that makes Mamba's selective parameters legitimate as an input-driven system.

---

## 3. The operation: one tick

Order within tick t, for each head. Everything is closed form.

### 3.1 Predict (lazy and exact over the interval since each item's last update)

For item j, let Δ^w = τ^w_j (world time since its last update) and Δ^o = τ^o_j. Opportunity time accrues every tick at the item's key match:

ϖ_j(t) = exp(−½ Σ_{c∈𝒦} π_c λ̄_jc (k_c − μ̄_jc)²) ∈ (0, 1],  τ^o_j += ϖ_j(t)·h,  e^o_j += ϖ_j(t)·h.   (P0)

ϖ is the likelihood ratio of the present context against the item's own peak. It is 1 when the item's context is fully present and near 0 when nothing addresses it. It is computed for every item in the E-step anyway, and it carries no constant. (Structural, argued: "opportunity" means the cause *could* have been tested, which is exactly the key-only likelihood ratio.)

**(P1) Existence.**
- e^w_j += h and e^H_j += H_θ h, giving φ_j by (S1).
- With a return rate, the target alive probability is φ̃_j = φ_j + (1 − φ_j)(1 − e^{−R_θ h}).
- This is represented by a rewind u ≤ 1 of the exposure vector, (e^w, e^o, e^H) ← u(e^w, e^o, e^H), with u the unique solution of φ_j(u·e) = φ̃_j. Uniqueness holds because φ is strictly decreasing in u, equals 1 at u = 0 and tends to 0 as u → ∞.

**(P2) Content, per coordinate (exact OU map with the volatility marginalised over its IG posterior).** Let

𝓛_{a,b}(x) = E_{v~IG(a,b)}[e^{−xv}] = 2(bx)^{a/2} K_a(2√(bx)) / Γ(a)   (Laplace transform of the Inverse-Gamma; I4),

and ρ₁ = 𝓛^w(½ν_0Δ^w)·𝓛^o(½ν_0Δ^o), ρ₂ = 𝓛^w(ν_0Δ^w)·𝓛^o(ν_0Δ^o). Then

μ̄⁻ = m⁰ + ρ₁(μ̄ − m⁰),
1/κ⁻ = ρ₂/κ + (1 − ρ₂)/ν_0 + λ̄(ρ₂ − ρ₁²)(μ̄ − m⁰)²,   (P2)

with (a, b) of the noise posterior unchanged. The third term of the second line is the spread added by uncertainty about the reversion rate. Drift measured in units of the item's own spread is what keeps the Normal–Gamma family closed under the transition. That is the structural argument for those units.

Limit ν_0 → 0: 1/κ⁻ = 1/κ + v̄^wΔ^w + v̄^oΔ^o (CB2's T6, I3).

**(P3) Latent (one unsplit step).**
- The transition matrix over the interval is the Cayley (bilinear) map of the whole generator, F_j = (I − ½G_j)⁻¹(I + ½G_j), with G_j = (Δ^w + Δ^o)(J_t − ½Q_j)Λ_∞ − (Δ^w + Δ^o)·½Q_j ∇²F^int (linearised).
- ẑ⁻ = m⁰_𝓛 + F_j(ẑ − m⁰_𝓛) − ½(Δ^w + Δ^o) Q_j ∇_z F^int.
- Σ⁻ = Σ_∞ + F_j(Σ − Σ_∞)F_jᵀ.   (P3)

The covariance line is the *stationarity-preserving* discretisation: it uses Q_d = Σ_∞ − F Σ_∞ Fᵀ, which is PSD because the Cayley map of a dissipative generator is a contraction in Σ_∞-whitened coordinates (I8). Circulation, dissipation and the linearised interaction go through one DPLR solve, which is S4's own computation. Nothing is split (CCB1 m2).

**(P4) Learned gate (the one departure on content and latent).** With α_j = exp(−λ^w_θ Δ^w − λ^o_θ Δ^o) ∈ (0, 1]:

η_jc ← α_j η_jc + (1 − α_j) η_0,c,  (Λ_j, h_j) ← α_j(Λ_j, h_j) + (1 − α_j)(Λ_∞, Λ_∞ m⁰_𝓛).   (P4)

Here η_0 = (ν_0, ν_0 m⁰, ν_0 m⁰² + 2b_0, 2a_0) is the innate item in natural parameters. λ^w_θ, λ^o_θ ≥ 0 are learned functions of (item means, context), initialised at 0. The step is the KL-barycentre argmin_q αKL(q‖q_t) + (1 − α)KL(q‖p_0): Kulhavý–Zarrop stabilised forgetting, or Smith's (1979) power-steady discount. It is CB1's count forgetting, now a learned, item- and context-dependent *departure* that is zero by default.

**(P5) Interaction on content coordinates.** μ̄⁻_j ← μ̄⁻_j − ½(v̄^wΔ^w + v̄^oΔ^o) s̄²_j ⊙ ∇_{μ_j}F^int, taken as a proximal step with the backtracked Lipschitz bound L̂ (CB1 §4.2). The pull toward mutual consistency is therefore scaled by the item's volatility (fluctuation–dissipation): an item that never drifts is never pulled. J's coefficients a_ij are computed from start-of-tick means and frozen within the tick.

The interval maps compose (the OU and Cayley maps are semigroups on fixed parameters, and exposures add), so predict can be applied **lazily**, only when an item is next scored. That is exact for items that received no update. For items updated every tick it is the per-tick map.

### 3.2 E-step (who explains what, on the predicted state)

For the evidence presentation P^s_t (CB1 §3, with write key k_t and the content u_t):

ℓ_j = log n̄_j + Σ_c π_c[½(ψ(a_jc) − log b_jc) − ½λ̄_jc(o_c − μ̄⁻_jc)² − 1/(2κ⁻_jc)] − ½‖o^𝓛 − Aẑ⁻_j‖²_Π − ½tr(ΠAΣ⁻_jAᵀ),
r_j = softmax_j ℓ_j,  p_j = softmax_j ℓ_j|_{𝒱 masked}.   (E)

These are the variational (VB) responsibilities: CB1's ℓ with each item's uncertainty about its own parameters included, which is the term −1/(2κ) and the trace. A freshly re-opened item is scored with a wider density, so it neither wins nor loses by accident of its point estimate.

**The test, per item, with consistent weights (CCB1 D6 repaired).** Let L̃_i = exp(ℓ_i − log n̄_i) be item likelihoods, Z = Σ_i n̄_i L̃_i and N̄ = Σ_i n̄_i. Then

L_H = (Z + (n_0 + m_j − n̄_j)L̃_j) / (N̄ + n_0 + m_j − n̄_j),  L_E = (Z + (n_0 − n̄_j)L̃_j) / (N̄ + n_0 − n̄_j),
A*_j = φ_j L_H / (φ_j L_H + (1 − φ_j) L_E).   (A)

There is no test weight. An item far from the presentation has L̃_j ≈ 0, so L_H ≈ L_E and A* = φ, and the test does nothing (§4.4). The other items' existence states enter at their means, a mean-field approximation of the normaliser only.

### 3.3 Update (one mirror step of unit length: Bayes' rule)

For ω = 1 only, with weight w_jc = r_j π_c:

η_jc ← η⁻_jc + w_jc·(1, o_c, o_c², 1),
Λ_j ← Λ⁻_j + r_j AᵀΠA,  h_j ← h⁻_j + r_j AᵀΠ o^𝓛,
m_j ← m_j + r_j,  τ^w_j = τ^o_j ← 0.   (U)

In mean coordinates this is μ̄⁺ = μ̄⁻ + (w/(κ⁻ + w))(o − μ̄⁻) and ẑ⁺ = ẑ⁻ + Λ_j⁻¹ r AᵀΠ(o^𝓛 − Aẑ⁻) (§4.1, §4.3).

### 3.4 Clock projection (exact assumed-density step) and volatility (Fisher-weighted)

**Hazards (ADF on both clocks).** Let φ_w, φ_o and φ_H = e^{−e^H} be the three factors of φ_j, and M_k(α, β) the k-th moment of Gamma(α, β) (M₁ = α/β, M₂ = α(α + 1)/β²). For clock x ∈ {w, o}:

E[κ^{x,k}] = A* M_k(α^x, β^x + e^x) + (1 − A*)·[M_k(α^x, β^x) − φ_j M_k(α^x, β^x + e^x)]/(1 − φ_j),  k = 1, 2,
α^x ← E[κ^x]²/Var[κ^x],  β^x ← E[κ^x]/Var[κ^x].   (H)

Then (e^w, e^o, e^H) ← u·(e^w, e^o, e^H), with u solving φ_j(u·e; new α, β) = A*.

- The bracket is the exact "ended" moment. A cause ends with probability 1 − e^{−κ^w e^w − κ^o e^o − e^H}, and marginalising the other clock gives the closed form (I2, Monte Carlo).
- The projection matches the posterior's marginal κ-moments and its alive probability in the family "(α, β) prior, untested exposure e".
- The joint posterior's correlation between the two clocks, which only the ended branch creates, is dropped. That is the one approximation, stated.

**Volatilities (Fisher-weighted EM).** Use the innovation ε_c = o_c − μ̄⁻_jc, the drift parts q^x_c = v̂^x s̄²_c Δ^x (x ∈ {w, o}; OU-adjusted in general), T_c = s̄²_c + P_c + q^w_c + q^o_c, and the drift gains k^x_c = q^x_c/T_c ∈ [0, 1). Then

a^x += ½ Σ_c r_j π_c (k^x_c)²,  b^x += ½ Σ_c r_j π_c (k^x_c)² · [(k^x_c)²ε²_c + (1 − k^x_c)q^x_c] / (s̄²_c Δ^x),  v̂^x = b^x/a^x.   (V)

- The bracket is the smoother moment E[δ²_x | ε], whose expectation under the model is exactly q^x (I5). So the EM target is unbiased.
- The weight (k^x)² is the Fisher information that one innovation carries about v^x, in units of the IG's curvature (I5: ½k²/v² against the numerical Fisher information).
- At 10 Hz, Δ ≈ 0.1 s, so k ≈ 0 and nothing accrues. Certainty about drift grows only with gap-bearing evidence. This replaces CB2's learned effective sample size (CCB1 §3.2 on T5).

### 3.5 Reads (ω = 0: the same filter, queried, never conditioned)

**Prediction.** P^p_t = ([q_t ; ·], [π_𝒦 ; 0]) on the state predicted one tick ahead. The read is the posterior predictive:
- ô_c = Σ_j r_j μ̄_jc;
- v̂_c = Σ_j r_j[s̄²_jc(1 + 1/κ_jc) + μ̄²_jc] − ô²_c (Student-t item predictives);
- ô^𝓛 = Σ_j r_j ẑ_j.

**Act.** P^a_t (CB1 §3; its precision on the set point is CC2's slot, with the learned monotone g, g(0) = 0) is another ω = 0 query. ŷ descends its surprise. Nothing of P^a is ever passed to (U). In filter language, CB1's dichotomy (§5.1 there) says that a need is a *query*, not an *observation*. Conditioning the filter on a query is wish-writing (CB1 §5.2), and removing the need from the posterior's dependence is blindness. The filter keeps the split by construction, since (U) runs only for ω = 1. Need-shaped read-outs still shape where real evidence is filed, through c_{t+1} (CCB1 m6: "never writes content that did not happen").

**Read-outs.** ρ_t = [ô, v̂, ô^𝓛, H(r), D = KL(r‖p), F(P^s), F(P^a), Σ_j r_j φ_j, Σ_j r_j(α^w/β^w), Σ_j r_j v̂_j, Σ_j r_j |log(A*_j/φ_j)|], concatenated over heads.
- The new terms are *read-outs of the clocks*: how established, how lasting and how volatile the responsible causes are, and how much this tick surprised her about whether things still hold.
- They enter c_{t+1}. They are not variables with names (Principle 2).

---

## 4. The required derivations

### 4.1 CB1's count step and mean flow are one mirror step (CCB1 S1 resolved)

Fix q(J) = r. The part of the per-tick free energy that involves item j's content posterior is

𝓕_j(q) = E_q[−Σ_c w_jc log N(o_c; μ_jc, λ_jc⁻¹)] + KL(q ‖ q⁻_j).

The first term is linear in the sufficient statistics t(μ, λ) = (λμ, λμ², λ, log λ). The minimiser of ⟨q, f⟩ + KL(q‖q⁻) is q⁻e^{−f}/Z. In natural parameters that is η⁺ = η⁻ + w(1, o, o², 1).

- This is the mirror-descent step on the dual (mean) chart with the log-partition as mirror map, step length 1 (Bayes' rule as mirror descent: Dai et al. 2016; the BLR with ρ = 1, Khan and Rue 2023).
- By Raskutti and Mukherjee (2015), it is the natural-gradient step in mean coordinates.
- Reading the mean off gives μ̄⁺ = μ̄⁻ + (w/(κ⁻ + w))(o − μ̄⁻). That is CB1's mean flow at its Bayes mobility, the inverse of the retained-plus-new Fisher information (CB1 §4.1(i)).

So there is **one state, η, and one step**. The "count step" and the "mean flow" are the same step seen in the two charts of the dually flat manifold. Nothing writes μ twice. CCB1's D1 effective gain (2g − g²) cannot occur.

**Well-definedness for every θ.** The admissible set {η : η₁ > 0, η₁η₃ ≥ η₂², η₄ > 0} is a convex cone, because η₂²/η₁ is the perspective of a convex function. (U) adds a point of the cone, and (P4) takes a convex combination with η_0 in the cone, so every reachable state is in the cone. The variance read off is never negative (I10). (P2) acts on (μ̄, κ) with κ⁻ > 0, so it also stays in the cone.

**Where CB1's learned modulation S went.**
- S > 1 ("re-open beyond the evidence") is a precision deflation before the update: the gate (P4) or a larger volatility. Either is a transition.
- S < 1 ("protect beyond the evidence") would be a precision *inflation*, that is, evidence that was not seen. I removed it.
- Argued: a learned departure may doubt what she saw but may not invent certainty she never earned. Protection comes from evidence and from a volatility posterior near zero (§4.5). This is the same principle as the dichotomy, applied to precision instead of content.

### 4.2 Per-tick descent, bounded prediction increase, convergence under held input

**Per-tick free energy.** At tick t, with the clock state (hence n̄) fixed within the tick,

𝓕_t(q) = −E_q[log p(o_t, J | Θ)] + Σ_j KL(q_Θj ‖ q⁻_Θj) − H(q_J),

where q⁻ is the predicted posterior and π tempers the content terms.

**Proposition 1 (per-tick descent).** The E-step (E) and the update (U) are exact coordinate minimisers of 𝓕_t (VB coordinate ascent; §4.1 for the conjugate block; the Kalman information update for the latent). Hence 𝓕_t(q_t) ≤ 𝓕_t(q⁻_t). Repeated sweeps converge to a stationary point of 𝓕_t. I12 checks this on 300 random instances (Normal–Gamma items, tempered, VB terms included): the largest increase over the E-step or the M-step was −0.085, that is, always a decrease.

**Proposition 2 (bounded prediction increase).** Write 𝒢(q) = min_{q_J}[−E_q log p(o, J | Θ) − H(q_J)] = −log Σ_j n̄_j L̃_j(q) + log N̄ for the variational surprise of a presentation o.

(i) *Update.* 𝒢(q_t) + KL(q_t ‖ q⁻_t) ≤ 𝓕_t(q_t) ≤ 𝓕_t(q⁻_t) = 𝒢(q⁻_t). So the update lowers 𝒢 by at least the information it absorbed.

(ii) *Predict over a tick h.* −log Σ exp is concave in the item scores, so

𝒢(q⁻_{t+1}) − 𝒢(q_t) ≤ Σ_j r_j(q_t)·[ℓ_j(q_t) − ℓ_j(q⁻_{t+1})] = h·Σ_j r_j β_j + O(h²),

with the per-item rate

β_j = α^w/(β^w + e^w) + ϖ_j α^o/(β^o + e^o) + H_θ + λ^w_θ C^gate_j + ½Σ_c π_c[(v̂^w + ϖ_j v̂^o)(1 + ν_0 λ̄|o_c − μ̄||μ̄ − m⁰|) + v̂ s̄² λ̄|∂F^int/∂μ_c||o_c − μ̄|].

β_j is the item's expected ending rate, plus its drift and reversion rates, plus the learned departures, times bounded content terms (C^gate is the bounded change of ℓ under (P4)). **The prediction increase is first order in the tick and in the item's estimated rates.** It vanishes for items whose clocks are certified slow and stable.

(iii) *Clock projection.* (H) changes n̄_j by m_j(A*_j − φ_j). A*_j > φ_j iff L_H > L_E iff L̃_j exceeds the other items' mixture likelihood, which holds iff L̃_j exceeds the mixture average L̄. Therefore

d𝒢 = −Σ_j dn̄_j(L̃_j − L̄)/(N̄L̄) ≤ 0 to first order.

The clock step is itself a first-order descent for the presentation that tested it. Its total size is bounded by max_j log((n_0 + m_j)/n_0).

So: **descent within the tick, an O(h·rates) rise across it.** A single monotone function across ticks exists only in the limit of zero hazards, zero volatility and zero gate, where the filter is a static Bayesian posterior (CCB1 §4.1 expected exactly this).

**Proposition 3 (convergence under held input).** Hold o and c fixed. The tick map is then time-homogeneous. I argue convergence block by block, not by one Lyapunov function.

1. *Evidence (Riccati).* Take the responsible item at stationary weight w = rπ and drift increment q per tick. The precision map g(κ) = 1/(ρ₂/κ + (1 − ρ₂)/ν_0 + q) + w is increasing, concave and bounded, so it has a unique globally attracting fixed point. In the random-walk limit, κ* = w/2 + (w²/4 + w/q)^{1/2} (I11). Its continuous limit is CB2's N* = (fr/v)^{1/2}.
2. *Means.* The deviation x = μ̄ − m⁰ follows x⁺ = (1 − K)ρ₁x + K y, with y = o − m⁰ and K = w/κ*. So μ̄ → m⁰ + K y/(1 − (1 − K)ρ₁). A held input is fully believed only if there is no reversion. The shortfall is (1 − K)(1 − ρ₁)/(1 − (1 − K)ρ₁), which is O(v̂ν_0) under fluctuation–dissipation.
3. *Volatility.* With ε → 0 the EM target is (1 − k)v̂ < v̂, so v̂ decreases. Its decrement per tick is ½k³v̂/(a + ½k²) with k ∝ v̂, so v̂ decays polynomially (about t^{−1/3}) and κ* grows without bound, about t^{1/6}. The item hardens slowly. This is convergence to the held content with diverging certainty, not to a finite fixed point.
4. *Existence.* The responsible item is confirmed every tick (A* > φ), so its exposure is rewound to the fixed point of "grow by h, rewind to φ = A*", and φ → 1. β^w grows by the confirmed exposure, so the hazard mean α/β → 0 as 1/t (certification). Competitors that the context addresses (ϖ ≈ 1) but the content disconfirms have A* < φ: their exposure advances, α grows and φ → 0. Once φ ≈ 0, the test is uninformative and they stop changing. Their content is kept.
5. *Masses.* m of the responsible item grows linearly. The normalised weights converge.

### 4.3 RLS / Kalman as the default latent step; the modern layers as stated approximations (CCB1 S2 resolved)

**The default.** With (U) on the latent, ẑ⁺ = (Λ⁻ + rAᵀΠA)⁻¹(Λ⁻ẑ⁻ + rAᵀΠo^𝓛).
- This is the Kalman information update, and recursive least squares when the transition is a forgetting step.
- It is also exactly one natural-gradient step with the *posterior* Fisher information, from ẑ⁻, on the quadratic per-tick energy, because one Newton step lands on the minimiser of a quadratic (I6: 2·10⁻¹⁶).
- Λ_j is a count: Σ of AᵀΠA under the transitions. So the evidence-derived precision CCB1 asked for is the state itself. It has no collapse route, because it is never a free parameter and the outer loss never scores o^𝓛 (§6).

**Matrix-valued latent (the fast-weight case).** Take d_ℓ = d_k·d_v, z = vec(S) with S ∈ R^{d_k×d_v}, and the observation v_t = Sᵀk_t + noise (A_t = I_{d_v} ⊗ k_tᵀ, Π = I). The precision is Kronecker, I ⊗ Λ, with Λ ∈ R^{d_k×d_k}. Every special case below is a setting of this item.

| layer | its recurrence | as this filter | status |
|---|---|---|---|
| **Mesa layer / MesaNet** (von Oswald et al. 2023, arXiv 2309.05858; MesaNet, arXiv 2506.05233) | S_t = argmin_S Σ_τ ζ^{t−τ}‖Sᵀk_τ − v_τ‖² + λ‖S‖² | predict = stabilised forgetting (P4) with α = ζ toward Λ_∞ = λI, m⁰ = 0; update (U); read ẑ = Λ⁻¹h | **exact** (I6: filter = batch weighted ridge, 6·10⁻¹⁶). The default step |
| **Longhorn** (Liu et al., arXiv 2407.14207) | S⁺ = (I + βkkᵀ)⁻¹(S + βkvᵀ) | predict resets the precision to I/β each tick (the mean is retained, the Fisher information is not); exact update | **exact** (I7). The approximation: retained evidence discarded every tick |
| **DeltaNet** (Schlag et al. 2021; Yang et al. 2024) | S⁺ = (I − βkkᵀ)S + βkvᵀ | the explicit (first-order) version of Longhorn's step: a gradient step with metric I/β in place of the posterior Fisher information | **exact** as that approximation (I7) |
| **Gated DeltaNet** (Yang, Kautz and Hatamizadeh, ICLR 2025, arXiv 2412.06464) | S⁺ = α_t(I − βkkᵀ)S + βkvᵀ | the OU mean contraction ρ₁ = α_t toward m⁰ = 0 (or the gate), then DeltaNet's step | exact as approximation |
| **GLA / RetNet / Mamba-2** (Yang et al. 2024; Sun et al. 2023; Dao and Gu 2024) | S⁺ = diag(α_t)S + kvᵀ, read qᵀS | the information vector h with the multiplicative gate (P4) (Λ_∞ = 0) and the exact additive update h += kvᵀ, read **without the solve** Λ⁻¹ (i.e. Λ ≈ cI) | exact as approximation: linear attention keeps the natural parameters and skips the solve. The Mesa layer does the solve |
| **Mamba (S6)** (Gu and Dao 2023) | h_t = exp(Δ_t 𝐀)h_{t−1} + Δ_t 𝐁_t x_t, with input-dependent Δ_t | the transition (P3) over an **opportunity-time increment** Δ_t (time that passes when the input addresses the state), with a frozen small gain in place of the Riccati gain | approximation (frozen gain). This also covers ZOH, which CB1 could not (CB1 §4.3b) |
| **S4, S4D, HiPPO-LegS** (Gu, Goel and Ré 2022) | ẋ = 𝐀x + 𝐁u, LTI | the **steady-state Kalman–Bucy filter** of a latent linear-Gaussian model (Proposition 4) | **exact**, constructive |

**Proposition 4 (every stable LTI SSM is a steady-state filter of this family).**

Claim. Let 𝐀 be Hurwitz, 𝐁 ∈ R^{N×1}, Π > 0 and Q₀ ⪰ 0, with (𝐀, [𝐁, Q₀^{1/2}]) controllable. Let P ≻ 0 solve 𝐀P + P𝐀ᵀ + 𝐁𝐁ᵀ/Π + Q₀ = 0. Set the observation map A = 𝐁ᵀP⁻¹/Π and the generator G = 𝐀 + PAᵀΠA. Then:
- P solves the filter Riccati equation GP + PGᵀ + Q₀ − PAᵀΠAP = 0;
- the steady gain is K = PAᵀΠ = 𝐁;
- the filter's mean equation is ẑ̇ = (G − KA)ẑ + Ku = 𝐀ẑ + 𝐁u.

Proof sketch. Substitute: G − KA = 𝐀, and the Riccati residual reduces to the Lyapunov equation. I9 checks it on HiPPO-LegS with N = 8: Riccati residual 5·10⁻¹⁵, closed loop equal to 𝐀 exactly, gain equal to 𝐁 to 9·10⁻¹⁶.

This is the inverse filtering problem (in the line of Kalman's 1964 inverse optimal-control question, and Anderson and Moore's *Optimal Filtering*). I state it for this family.

**A reading CB1 found, now inside the transition.** sym(𝐀_LegS) = −(½I + PPᵀ) with P_n = (n + ½)^{1/2} (I9). With Λ_∞ = I, (T-L) has drift matrix J − ½Q. So LegS is the drift of the Ma–Chen–Fox diffusion with stationary law N(0, I), skew part skew(𝐀_LegS), and noise covariance Q = I + 2PPᵀ: diagonal plus rank one. HiPPO's low-rank term is the low-rank part of the latent's process noise.

**What the hierarchy says.** The modern layers are this filter with the Fisher information thrown away (Longhorn, DeltaNet), never solved (GLA), frozen at its steady state (S4), or replaced by a frozen gain (Mamba). The filter keeps all of it per item and reads it.

### 4.4 Power-law survival is kept under uninformative tests (CCB1 S1 on T3 resolved)

**Proposition 5.**

(a) If a tick is uninformative about item j (L_H = L_E, so A* = φ_j), then (H) returns (α^w, β^w, α^o, β^o, e) exactly.

Proof. At A* = φ the mixture moments in (H) collapse to M_k(α, β), by the law of total probability. So the moment match returns (α, β), and φ(u·e) = φ(e) gives u = 1. I1 checks this with both clocks and the learned hazard together: 5·10⁻¹⁵.

(b) Hence, after any sequence of uninformative ticks with total exposures E^w and E^o, the alive probability is exactly (1 + E^w/β^w)^{−α^w}(1 + E^o/β^o)^{−α^o}e^{−E^H}. That is a power law in each clock, whose instantaneous rate α/(β + E) falls with the gap.

(c) A full confirmation (A* = 1) gives (α, β + e, e = 0) exactly (I1). After n endings over a tested exposure T, the posterior is Gamma(α_0 + n, β_0 + T). Its survival behaves like an exponential at rate (α_0 + n)/(β_0 + T) for gaps well inside β_0 + T, and as a power law with exponent α_0 + n beyond it. **She extrapolates as an exponential up to the horizon she has tested, and scale-free beyond it.**

**Why CB2's T3 lost the power law (a diagnosis).** The mean-field variational update for q(s)q(κ), with the one-event approximation, is α += 1 − A, β += e. That is exactly CB2's (T3) with w = 1. On an uninformative test it moves (2, 10) to (2.62, 13) (I1). The defect is the standard mean-field one: factorising the existence indicator from its rate deletes their posterior correlation (ended ↔ high κ), which is what mixes the branches back into the prior. The inclusive-KL projection (ADF/EP; Opper 1998, Minka 2001) keeps it. This is why the clock step is a moment projection while the content step is a variational coordinate step. The operation uses each divergence where it is exact.

### 4.5 What the state does across gaps of hours to days, per clock regime

During a gap with no context, ϖ_j ≈ 0 for her items, so opportunity time stands still and only world time runs. The gap Δ is applied once, in closed form, when an item is next scored (§3.1). The clock posteriors themselves do not change in a gap (no evidence), but the next contact is a stronger test (CB2 §2.5.5, now with exact Bayes).

| regime (item's posteriors) | existence | content mean | evidence (plasticity) | latent |
|---|---|---|---|---|
| **κ^w ≈ 0, v^w ≈ 0** (certified durable, world-clock-free) | kept, φ ≈ 1 | kept | kept: the item resists the first post-gap surprise | rotates by J, at the rate ½v̂Q of contraction ≈ 0 |
| **κ^w > 0** (ends in world time) | power law (1 + (e + Δ)/β^w)^{−α^w}; the rate α/(β + e + Δ) slows with the gap; durable items come to dominate the competition as (α₁ − α₂)log Δ (CB2 §2.5.2) | kept (ending is dormancy, not erasure) | unchanged by ending | unchanged |
| **κ^o > 0, κ^w ≈ 0** (ends only by being tried and failing) | kept through any absence; ages only while its context recurs without it | kept | kept | — |
| **v^w > 0, ν_0 = 0** (drifts, no innate pull) | — | kept | falls hyperbolically: 1/κ = 1/κ_0 + v̄^wΔ, so the next write's gain rises linearly with the gap, then saturates near 1 | covariance grows without bound along Q |
| **v^w > 0, ν_0 > 0** (drifts and reverts) | — | reverts to the innate field m⁰ by the IG-marginal factor 𝓛^w(½ν_0Δ) ~ C(b^wν_0Δ/2)^{a/2−1/4}exp(−(2b^wν_0Δ)^{1/2}): a **stretched exponential** (exponent ½) in the gap, heavier than any exponential at a fixed rate (I4) | relaxes harmonically toward ν_0: 1/κ = ρ₂/κ + (1 − ρ₂)/ν_0 | relaxes to N(m⁰_𝓛, Σ_∞) along F(Δ), while rotating |
| **learned gate λ^w_θ > 0** (a departure) | — | toward m⁰ at the learned exponential rate | toward η_0 | toward the stationary law |
| **opportunity volatility v^o > 0 only** | — | kept across absence; drifts only while the item is addressed | re-opens only while addressed | — |

*Numerical illustration of the formulas, not a setting.* With IG(a = 3, b = 0.3 per day) on v^w (v̂ = 0.1 per day) and ν_0 = 1, the fraction of deviation from m⁰ that is kept is:
- 0.997 after 1 hour;
- 0.93 after 1 day;
- 0.64 after 7 days;
- 0.21 after 30 days.

A plug-in exponential at b/(a − 1) would keep 0.59 at 7 days and 0.105 at 30. A durable item (α = 0.5, β = 30 days) keeps 98% of its mass after one day and 71% after 30. A fragile one (α = 2, β = 1 day) keeps 25% after one day.

**First contact after a long gap.**
- A confirmation rewinds the exposure to near 0 and adds the whole gap to β. The hazard mean drops sharply: one confirmation after a long gap certifies more than many after short gaps.
- A disconfirmation drives A* toward 0. The ended-branch moments raise α, and the content stays.
- Re-opening is item-specific: (P2) at the item's own v̂ (§4.5 table), plus the learned gate if any.
- The first post-gap innovation is also the first informative evidence about v (k ≈ 1 at a large Δ). So the volatility posterior learns from gaps and only from gaps.

**Where the switches act.** Before any long absence has been lived, all of this is set by the *innate* clock priors (α_0, β_0)^{w,o} and (a_0, b_0)^{w,o}, together with ν_0 and the gate's initial rates. Offline data hold at most about 30 minutes of one pair (K10), so they cannot inform behaviour over the first absences of hours to days. Those priors are left at the switches' place (§14). After the first long absences have been lived, they are posteriors (CB2 §2.6's local empirical Bayes for recruits, and the mass-weighted population hyperprior).

### 4.6 The reversion family (CCB1 §4.2), settled as one parameter

CB1's reversion toward m⁰ and CB2's random walk are the two ends of (T-OU). The reversion rate is not free. It is fixed by **fluctuation–dissipation**: γ = ½ν_0 v. For the stationary law of the drift to be the innate prior N(m⁰, 1/(ν_0λ)), dissipation must equal half the diffusion.

So the learned reversion is the stationary pseudo-count ν_0 = ν_0,θ(μ̄^𝒦, μ̄^𝒱) ≥ 0, a learned function of the item's content:
- ν_0 = 0 is CB2 (content kept, plasticity rising);
- ν_0 > 0 is CB1 (content returns to the innate field).

There are two consequences, both read off and not chosen:
- an item that has never been seen to drift never reverts, whatever ν_0;
- the pull toward the innate field over a gap is as uncertain as the item's volatility, hence stretched-exponential (§4.5).

Comparison with CB1's forgetting η ← ρη + (1 − ρ)η_0. It relaxes evidence at a *constant relative* rate, d log κ/dt = −c. The OU kernel gives d log κ/dt = −v(κ − ν_0): heavily evidenced items lose relative evidence faster, which is the Kalman steady state (κ* ∝ (w/v)^{1/2}). CB1's step is not a Markov kernel on the state. It is a KL-barycentre. That is why it survives here only as the learned gate (P4) and not as the default.

---

## 5. Why every learned departure lives in the predict step (proposition)

**Proposition 6.** For every value of θ, the item state after each tick is the exact posterior (content and latent blocks) or the moment-projected posterior (existence and hazards; VB for the assignment) of the generative model of §2, whose transition θ supplies. In particular:
- (a) the state is always well-defined (§4.1);
- (b) no learned map can increase any item's precision beyond what evidence and the innate prior give. The gate, the hazards, the return rate and the drift can only lose information (data-processing inequality for Markov kernels; the KL-barycentre with the prior does not exceed max(Λ, Λ_∞));
- (c) no learned map can write content that did not happen. (U) is Bayes' rule on ω = 1 presentations only.

The design choice behind it: CB1 placed its learned modulation S in the update (the mobility), so learned maps could both inflate and deflate evidence, and the per-tick posterior was no longer the posterior of any model. Moving the departure into the transition costs only S < 1 (§4.1) and buys Propositions 1–3 for every θ. The interaction and circulation are part of the same transition (T-L)/(P5), at rates tied to the item's volatility.

---

## 6. One function: inner rule, outer loss, act

**One model, one predictive.** The inner rule descends 𝓕_t, the VB bound on the item-conditional surprise. The outer loss is the **prediction-error decomposition** of the same model's likelihood (Schweppe 1965; Harvey 1989), conditional on the key and untempered on the scored coordinates (CCB1 S3a):

𝓛(θ) = Σ_t [ −log Σ_j r_j(P^key_{t+1}; q⁻_{t+1}) St(u_{t+1}; item j's predictive) ],

computed on the state predicted over the tick. It is backpropagated through (P), (E), (U) and (H), which are all closed form, with truncation at the window (about 600 ticks).

Its parts:
- *Offline:* the body is masked.
- *Living:* her own emitted output is masked from the scored block. The body is scored under the selection she acted on, −log Σ_j r_j(P^a_t) p_j(b_{t+1}) (CCB1 S3b; its development is CC2's).
- *The temperings π:* inner temperatures, learned through their effect on later reads, never scored by being lowered (CCB1 D2 cannot occur).

**Credit beyond the window, and the clocks offline.** Gradients stop at the window. The clocks are *state* and need none. Following CCB1 S3.2, the state can be carried across a pair's successive interactions in a session (about 9), with each next interaction's first minute scored under the carried state and the real gap applied by (P). This gives the transition's learned parts (H_θ, R_θ, the gate rates, ν_0,θ) a signal at gaps of minutes. Nothing informs them at hours to days offline (§4.5, §14).

---

## 7. Expressivity and inductive bias

**What the read spans.**
- Per head, a mixture of N items whose predictive densities are Student-t on raw coordinates, with a linear-Gaussian latent each. That is a conditional density with multimodality and calibrated per-coordinate uncertainty, which widens after gaps by exactly the drift the item has been seen to have.
- Through the latent: every stable LTI system (Proposition 4), the Mesa layer exactly, and the delta-rule and gated linear layers as the approximations of §4.3.
- Through untied norm-augmented keys: softmax attention's read (CB1 §4.3a, with the m3 repair).

**What the state dynamics span.**
- Under held input: convergence to the input with growing certainty (§4.2).
- In gaps: power-law fading of existence, stretched-exponential reversion of content, hyperbolic re-opening, rotation of latent phase with a contraction tied to volatility.
- At contact: Bayes-exact tests that certify or end causes, and Fisher-weighted learning of how fast they drift.

None of these time scales is set. Each is a posterior with the item's own history as its evidence.

**Inductive bias, and why it fits an internal state.**
1. *Change is posterior-weighted prediction error divided by evidence* (expectation-relative and affine, K11). Hardening comes with confirmed use, plasticity with absence and drift.
2. *What lasts is what has been tested over long exposures.* Durable structure dominates after absences, which gives temperament-like persistence without a set constant.
3. *Ending is not erasure.* Mass goes, content stays, so a cause can return when the content fits it again.
4. *Doubt is learned. Certainty is only earned* (§5).
5. *Two clocks.* Whether a cause ages with the world or with being tried is estimated per item. This is the brief's "from reflex to temperament" as a posterior, not a hierarchy of fixed time constants.

---

## 8. Learning

**Inner (by living, every tick).** (P), (E), (U), (H) and (V). No learning rate: the step sizes are evidence ratios, Fisher shares and exact projections.

**Outer (offline on Seamless, then replay at a small rate).** The loss of §6, backpropagated through the closed-form tick.
- The maps φ_K, φ_Q, B_θ, A_θ, Π_θ.
- The temperings π.
- The transition's learned parts: H_θ, R_θ, λ^{w,o}_θ, ν_0,θ, Q̃_θ, J's (M, S_r, χ_θ), π_int.
- The innate item field: m⁰, n_0, η_0, Λ_∞, m⁰_𝓛.
- The innate clock priors, which are valid only up to the window.

**Stability of learning.**
- Every forward quantity is a closed-form map of bounded arguments: digamma, Bessel K (or its log-asymptotic for large arguments), Cayley solves of a dissipative generator.
- Use log parameterisation for counts and rates, softplus for the non-negative departures, and backtracking for L̂.
- The Bessel term needs care at large arguments (use log K_a). That is a numerical, not a structural, issue.

---

## 9. Against existing operations, in the original

### 9.1 Table

| operation | its form | relation to EVF | what EVF does that it cannot |
|---|---|---|---|
| **Softmax attention** (Vaswani et al. 2017) | softmax(QKᵀ)V over a positional cache | exact read with untied norm-augmented keys; cache write as a limit (CB1 §4.3a) | fixed-size posterior state; completion and inversion of any coordinate; items that end and return; per-item clocks |
| **Linear attention, GLA, RetNet, Mamba-2** | S ← diag(α)S + kvᵀ | the filter's information vector without the solve (§4.3) | the solve; per-item evidence; gates as departures from estimated clocks, not the only clock |
| **DeltaNet, Gated DeltaNet, Longhorn** | delta rule, explicit or proximal | the filter with retained Fisher information discarded (Longhorn) or first-order (DeltaNet) | the retained Fisher information (RLS), so a well-evidenced association resists one surprise |
| **Mesa layer / MesaNet** | locally optimal ridge regression in context | **exact** default latent step of one item | a mixture of competing regressors with existence, clocks, and a stationary-prior transition; content-addressed selection among them |
| **Test-time regression** (Wang, Shi and Fox 2025) | regression at test time as a layer | the latent half is one instance | a posterior with counts and clocks, not a point regressor; reads by the same predictive |
| **S4, S4D, Mamba** | LTI or selective SSM | steady-state filter (exact, Prop. 4); Mamba as frozen gain with opportunity-time steps | a Riccati gain that tracks evidence; per-item poles; nonlinear competition among items |
| **Kalman filter, Kalman–Bucy, switching LDS / mixture Kalman filter** (Kalman 1960; Kalman and Bucy 1961; Ghahramani and Hinton 2000; Chen and Liu 2000) | Gaussian filtering; a bank of filters with a discrete switch | EVF *is* a filter: a mixture of item filters with a learned, history-dependent transition | the items are content-addressed by learned untied keys; the discrete part is existence with conjugate hazard posteriors on two clocks, not a switch with a set Markov matrix; volatility learned per item with Fisher weights; used as a sequence layer's state, trained by its prediction-error decomposition |
| **Recurrent Kalman Networks** (Becker et al., ICML 2019, arXiv 1905.07357) | a factorised Kalman update in a learned latent space as an RNN cell; locally linear transitions | the closest *neural* prior for the latent block | RKN has one latent state with a learned transition. EVF has many items, existence and hazards, the volatility posterior, the stationary-law transition with circulation, and the raw-content Normal–Gamma blocks |
| **Deep Kalman filters, Backprop KF, KalmanNet** (Krishnan et al. 2015; Haarnoja et al. 2016; Revach et al. 2022) | learned models or gains inside a filter | same training principle (backprop through the filter) | the posterior over *which cause*, whether it holds and how fast it changes |
| **Time-varying DP mixtures** (Caron, Davy and Doucet, UAI 2007; Ahmed and Xing 2008, recurrent CRP); latent-cause memory (Gershman, Blei and Niv 2010) | mixtures whose components are born, die and drift over time; inference by MCMC or SMC | the closest prior for the existence part | deterministic O(1) per-item conjugate hazard posteriors (no sampling), with power-law survival from rate uncertainty; content-addressed keys; a sequence-model state |
| **Bayesian online change-point and hazard inference** (Adams and MacKay 2007; Wilson, Nassar and Gold 2010) | run-length posterior, inferred hazard, one stream | the hazard is inferred, as there | per item, on two clocks, tested by the item's own likelihood ratio, with ending as dormancy |
| **Power-law forgetting from Gamma-mixed rates** (Kahana and Adler 2002; Murre and Chessa 2011); rational memory (Anderson and Milson 1989) | a power law from rate uncertainty; need probability from use history | (S1) is this, applied to each item's own posterior | kept under uninformative tests by exact ADF (Prop. 5), and joined to content and drift posteriors of the same item |
| **Volatility learning** (Behrens et al. 2007; Mathys et al. 2011; Piray and Daw 2020) | a second level scaling the learning rate | (V) | Fisher-weighted (no false certainty at high tick rates); two clocks; tied to reversion by fluctuation–dissipation |
| **Stabilised forgetting / power-steady models** (Kulhavý and Zarrop 1993; Smith 1979; West and Harrison 1997) | discount toward a prior | (P4), as the one learned departure | the default is a Markov kernel (OU at the innate law), not a discount |
| **Complete-recipe SDEs** (Ma, Chen and Fox 2015, arXiv 1506.04696) | any diffusion with stationary density ∝ e^{−H} is −(D + Q)∇H + Γ + √(2D)dW | (T-L) and (T-OU) are instances, with H the innate field | used as a filter's *transition*, not a sampler; D is the item's estimated volatility |
| **Bayesian learning rule; online EM** (Khan and Rue 2023; Sato and Ishii 2000; Cappé and Moulines 2009) | natural-gradient updates of natural parameters | (U) is the BLR at step 1; with (P4) and no clocks it is online EM | the step is wrapped by an estimated transition; the state is a sequence model's state |
| **Memory networks, NTM, DNC** | controller with addressed read/write, usage-based allocation | allocation is posterior competition | "usage" becomes tested survival, which separates "unused" from "disconfirmed" |
| **Modern Hopfield, Energy Transformer** (Ramsauer et al. 2021; Hoover et al. 2023) | descent on an attention energy | F^int is such an energy, in the transition at volatility-scaled rates (CCB1 m5) | evidence-weighted, clock-weighted attractors |
| **Predictive coding, active inference** (Rao and Ballard 1999; Friston et al. 2016) | precision-weighted prediction errors; preferences as priors; parameters learned from outcomes | update = precision-weighted error, where the precision is the posterior's own | per-item precision dynamics from estimated drift and survival. The learning/preference split is derived (CB1 §5) and placed exactly at ω |

### 9.2 What I take to be new (for the critics to judge)

1. **Bayes default in the update, learned doubt in the transition.** A sequence-layer state whose update is always exact Bayes (or an exact projection) and whose every learned departure is a part of the transition kernel. The consequence: well-definedness, per-tick descent and "no unearned certainty" for every θ (Prop. 6). The modern linear-time layers are then this filter with the Fisher information discarded, unsolved, frozen or replaced (§4.3).
2. **Fluctuation–dissipation between an item's estimated volatility and its reversion to an innate field.** One learned scalar, ν_0, joins CB1's and CB2's gap behaviour. The marginal over the volatility posterior gives stretched-exponential reversion beside power-law survival.
3. **Exact power-law survival on two clocks per item**, kept under uninformative tests by an inclusive-KL projection, with the diagnosis that the mean-field update is exactly the bias that destroys it (Prop. 5).
4. **Opportunity time as the item's key likelihood ratio.** With it, Mamba's selective step size reads as time that passes only when the input addresses the state.
5. **Every stable LTI SSM as a steady-state filter of this family** (Prop. 4), and HiPPO-LegS's low-rank term as low-rank process noise of a diffusion with stationary law N(0, I).

Items 4 and 5 are readings of known facts (the inverse filtering problem; the S4 NPLR identity). Their use here is the claim, not the facts.

### 9.3 Overstated if read loosely

- "Exact": the existence block is an ADF projection. The assignment is mean-field VB with a mean-field normaliser over the other items' existence. The cross-item latent coupling by J is projected to block-diagonal covariances (stationarity is preserved by (P3) regardless).
- Mamba is covered only with a frozen gain.
- The attention write remains a limit.

### 9.4 Interface for CC2 (factorial heads)

With additive heads, (U) takes the expected sufficient statistics E[x_h | o, J] and Var[x_h | o, J] under the joint-Gaussian conditional (CB2 K3), with a shared noise term σ²_c. The update is still additive in natural parameters, so §4.1 and Proposition 1 carry over unchanged. The clocks are tested per head with that head's own L_H and L_E. Nothing in §3.1 or §3.4 changes.

---

## 10. Cost

Per head and tick, with N = 1024, D ≈ 330, d_ℓ = 64, r_L = 4:
- **E-step:** ≈ N·D·10 flops, plus the latent trace and score at O(N·d_ℓ·r_L).
- **Opportunity rates ϖ:** shared with the key score.
- **Update:** additive, ≈ N·D·4, or only the top-m items by r. Sparsity is a cost approximation; the others are skipped exactly by laziness.
- **Clock ADF and (V):** O(N) scalars, plus O(N·D) for (V) on the updated items.
- **Predict:** lazy. Content (P2) costs one Bessel evaluation per item, not per coordinate (ρ₁ and ρ₂ are per item), plus elementwise maps. The latent Cayley solve with DPLR structure is O(d_ℓ r_L²) per item scored.
- **F^int:** N²·d_k as in CB1, or top-m. It now runs only inside predict and is scaled by volatility, so for certified items it can be skipped exactly when v̂ ≈ 0.

At 8 heads and 10 Hz this is of the order of CB1's 2–5 GFLOP/s on the M1. The state is about 12 + 4·D scalars per item more than CB1's three per coordinate, about 45 MB fp32. Training is sequential with closed-form gradients. The estimate stays at about 100–150 GPU-hours, as in CB1. These are estimates, not measurements.

---

## 11. Failure modes

1. **Volatility gets stuck low.** Once v̂ ≈ 0, an abrupt change gives little Fisher information about v (k ≈ 0 at short gaps). Bearing: abrupt change is meant to go through the hazard instead (a disconfirmation ends the item and a free item is recruited). Whether the two posteriors split moderate changes well is open (CB2 failure 3 remains).
2. **ADF drops the correlation between the two clocks.** An item whose endings are ambiguous between world and opportunity time may share them wrongly between κ^w and κ^o. Over many tests the moments sort it, but early on the split is prior-driven.
3. **Mean-field normaliser in (A).** When one item holds most of the mass, its own existence changes the normaliser substantially. The formula in (A) treats j's change exactly and the others at their means, so the error is in the cross-terms only.
4. **The confirmed mass m grows without bound** for a cause that never ends. Relative weights converge, but a new competitor needs a log-likelihood advantage of order log(m/n_0). That is slow (logarithmic), but it is not a decay. A learned gate on m (the same (P4) on the Dirichlet count) is available as a departure.
5. **Bessel evaluations at extreme arguments.** Numerical, handled in log space.
6. **The learned transition parts have gradient only within the window.** Their values at gaps of hours to days are extrapolations of the maps (§14).
7. **F^int linearisation inside the Cayley step.** It needs L̂ (CB1 failure 2).
8. **Block-diagonal projection of cross-item latent covariance under J.** The rotation of means is joint, while uncertainties are per item.
9. Posterior saturation in high dimension, and sequential training, as in CA1/CB1.

---

## 12. Breadth: what could emerge (illustrations only; none is a part of the operation)

*Each is a possible consequence after learning. No term, presentation or constant above names or encodes it.*

- *Illustration: expectations that fade with absence, at a rate that slows the longer the absence lasts,* for causes whose endings have followed world time. *Others that do not fade at all in absence, and are revised only when their context returns and they fail,* for causes whose endings followed opportunity time. Which is which is estimated per item.
- *Illustration: after long gaps, the mixture regresses toward its most durable structure* (low α, large β). The temperament-like part is what has survived the longest tests.
- *Illustration: a slowly drifting expectation is held more loosely after a long gap, while a long-stable one is held as firmly as before* (κ by (P2)). The first surprise after a gap moves the first and barely moves the second.
- *Illustration: one confirmation after a long absence certifies a pattern more than many confirmations close together* (spacing, from (H)).
- *Illustration: content drawn back toward the innate field only for causes that have been seen to drift,* and then as a stretched exponential.
- *Illustration: latent rhythms that keep phase across a gap and lose amplitude at the rate the item has been seen to fluctuate.*
- *Illustration: read-outs of the clocks* (the expected aliveness of the responsible causes; their certified durability; the surprise about whether things still hold, Σ r|log A*/φ|) *as raw material for arousal-like or uncertainty-like structure.* They are read-outs, never variables.

---

## 13. Every constant, by class

**Learned parameters (outer; frozen at live time except replay):**

| constant | role |
|---|---|
| φ_K, φ_Q (deep, untied) | write key, read query |
| B_θ, A_θ(c), Π_θ(c) | latent observation (context-dependent) and its precision |
| π (per head, per channel) | inner temperings |
| H_θ, R_θ ≥ 0 | learned ending and return rates (transition departures), initialised at 0 |
| λ^w_θ, λ^o_θ ≥ 0 | gate rates (P4), initialised at 0 |
| ν_0,θ(μ̄) ≥ 0 | stationary pseudo-count: sets reversion by fluctuation–dissipation |
| Q̃_θ (diagonal + rank r_L) | latent noise shape |
| M, S_r, χ_θ (keys and values only), π_int | circulation and interaction |
| n_0; innate item field m⁰, η_0 (b_0, a_0), Λ_∞, m⁰_𝓛 | the innate prior |
| innate clock priors (α_0, β_0)^{w,o}, (a_0, b_0)^{w,o} | learned within the window only; beyond it, the switches' place (§14) |
| read-out and act maps | as CB1 (act: CC2) |

**Statistics of her own life (state, not parameters):** every η, Λ, h, m, e, α, β, a^v, b^v, τ; the population clock hyperprior (mass-weighted moment match, CB2 §2.6).

**Learning hyperparameters:** optimiser, learning rate, batch, truncation window (about 600 ticks), cross-interaction carry length, checkpointing, clipping, epochs, replay rate and rehearsal mix, the L̂ backtracking factor, top-m sparsity (cost only). **The inner rule has none.**

**Structural choices (argued):**

| choice | argument |
|---|---|
| filter form: transition (learned) ∘ Bayes update | §5, Prop. 6: well-defined, descent and no unearned certainty for every θ |
| Normal–Gamma per raw coordinate; Gaussian latent with diagonal + low-rank precision | conjugacy (additive update, §4.1); the latent precision is a count (no collapse); DPLR solves |
| drift in units of the item's own spread | keeps the Normal–Gamma family closed under the transition (§3.1 P2) |
| OU with stationary law = innate prior, reversion by fluctuation–dissipation | one family joins CB1 and CB2 (§4.6); stationarity holds for any skew J (Ma et al.) |
| Cayley step with Q_d = Σ_∞ − FΣ_∞Fᵀ | unsplit; exact stationarity; orthogonal on the skew part (I8) |
| Gamma hazards on two clocks; IG volatilities on two clocks | conjugacy; power law from rate uncertainty; no undecided ζ (CCB1 §4.3) |
| ADF (inclusive KL) for existence and hazards; VB (exclusive KL) for content and assignment | each is exact where it is used (Prop. 5; Prop. 1) |
| exposure rewind along the ray u·e | the only one-parameter representation that is the identity on uninformative ticks and keeps the item's world/opportunity mix |
| opportunity rate ϖ = key likelihood ratio | "could have been tested", with no constant (§3.1) |
| Fisher-weighted volatility EM | unbiased target; information-weighted shape (I5) |
| departures only toward less information (no S < 1) | §4.1, §5 |
| evidence/act split (ω) | CB1 §5 dichotomy; in filter terms, a query is not an observation |
| norm-augmented keys with a derived augmentation coordinate | exact untied-softmax read for consolidated items (CCB1 m3) |
| two-level clock hierarchy, pooled hyperprior | CB2 §2.6 |
| N, H, d_k, d_ℓ, r_L, 10 Hz tick | capacity and cost (§10) |

No constant names a situation or a behaviour. **No time constant is set.** Time scales come from the clock posteriors, from learned departure rates initialised at zero, or from the innate clock priors left at the switches' place.

---

## 14. Fit with constraints, and room for operator switches (none decided)

**Typing.** As in CB1 §14: masks carry the echo and absent channels.

**K4 seam (CCB1 m9).** His F-blocks, when presented with ω = 1, are written as content, and they enter the clock tests (L_H, L_E) and the volatility innovations. Presented with ω = 0 (conditioning only, K4b), they shape r and therefore *where* other content is filed, but they are never written and never test a clock. The operation offers exactly this place: a per-block ω. It decides nothing.

| switch | where the operation leaves room (neutral reading) |
|---|---|
| `own.time` | whether anything moves in a gap: ν_0,θ (reversion), Q̃_θ and J (latent drift and phase), F^int's volatility-scaled pull, and whether self-generated presentations (rollouts, re-entry) may count as tests in (A)/(H) (their ω) |
| `ache.ages` | the innate priors on κ^w against κ^o for the first long absences: whether an unaddressed item's existence ages with the world or only with failed opportunity. Also, for CC2's need precision, whether its normaliser has its own clock |
| `mourn.drains` | ν_0,θ for items whose cause has ended (A* low): whether their content reverts to the innate field in absence (ν_0 > 0) or is kept with rising plasticity (ν_0 = 0); also the gate rates λ^w_θ |
| `detach`, `letgo.operator` | H_θ and R_θ for items keyed by one identity's cues: whether disconfirmation may end them (it does by (A)/(H) as written), whether a learned return rate may revive them, and whether their hazards may rise |
| `hostile.binds`, `bond.any` | the innate deviation map δ(b) and which body coordinates enter keys (CB2 Route 1) |
| `L27`, `protest.valued` | none in this operation: nothing values her outputs by their effect on him. The living score scores her body (§6) |
| K4 strictness | per-block ω on his F-blocks, as above |

---

## 15. Checks run (identities only; /tmp/claude-0/cc1/checks.py)

| check | what | result |
|---|---|---|
| I1 | ADF hazard step: uninformative test is the identity (two clocks + learned hazard); full confirmation gives (α, β + e, e = 0); mean-field VB on the same test reproduces CB2's biased T3 | 5·10⁻¹⁵; 4·10⁻¹⁵; (2, 10) → (2.62, 13) under VB |
| I2 | closed-form ended-branch moments against Monte Carlo (2·10⁶) | 0.22836 against 0.22833; 0.07509 against 0.07504 |
| I3 | OU fluctuation–dissipation precision map against the ODE; ν_0 → 0 limit against CB2's T6 | 1.70153483 both; 0.4705883 against 0.4705882 |
| I4 | Inverse-Gamma Laplace transform: Bessel closed form against quadrature, and its stretched-exponential asymptote | agree to quadrature precision at s = 0.5, 5, 50; asymptote approached |
| I5 | volatility EM target unbiased; Fisher weight ½k²/v² against the numerical Fisher information | 0.40017 against 0.4; 0.3790 against 0.3781 |
| I6 | information-form filter with stabilised forgetting = batch weighted ridge (Mesa); one natural-gradient step with posterior Fisher information = Kalman | 6·10⁻¹⁶; 2·10⁻¹⁶ |
| I7 | Longhorn = precision reset to I/β; DeltaNet = explicit step with metric I/β | 4·10⁻¹⁶; 4·10⁻¹⁶ |
| I8 | Cayley step of (J − D)Λ_∞: Q_d ⪰ 0 and the stationary law preserved; Cayley of a skew matrix is orthogonal | min eigenvalue 1.5·10⁻⁴ ≥ 0, 7·10⁻¹⁸; 2·10⁻¹⁶ |
| I9 | inverse Kalman–Bucy for HiPPO-LegS (N = 8): Riccati residual, closed loop = 𝐀, gain = 𝐁; sym(𝐀) = −(½I + PPᵀ) | 5·10⁻¹⁵, 0, 9·10⁻¹⁶; 9·10⁻¹⁶ |
| I10 | the natural-parameter cone is preserved by gate + update (10⁴ random draws) | always |
| I11 | Riccati fixed point under held input | 22.0997512 both |
| I12 | VB per-tick descent (E-step, then conjugate M-step), 300 random tempered instances | largest change −0.085 (never an increase) |

**Sources confirmed by search this round:**
- [Ma, Chen and Fox 2015, arXiv 1506.04696](https://arxiv.org/abs/1506.04696) (NeurIPS 28)
- [Becker et al., Recurrent Kalman Networks, ICML 2019](https://proceedings.mlr.press/v97/becker19a.html)
- [Caron, Davy and Doucet, UAI 2007](https://ora.ox.ac.uk/objects/uuid:138c0f40-e203-4b7c-a6bd-8a6310d7a23f)
- [Gated DeltaNet, arXiv 2412.06464](https://arxiv.org/abs/2412.06464)
- [von Oswald et al., arXiv 2309.05858](https://arxiv.org/abs/2309.05858) (the mesa-layer as a least-squares solve; its RLS form is my reading)
- [Smith 1979, JRSS-B 41:375](https://scilit.com/publications/a444bd5c7c042bce8b9e4cd743b26943) (power discounting, as credited in later work; full text not read)
- [Raskutti and Mukherjee, arXiv 1310.7780](https://arxiv.org/abs/1310.7780)

MesaNet, Longhorn, Levine 2018, Wilson–Nassar–Gold 2010, Kahana–Adler 2002 and Murre–Chessa 2011 were confirmed in round CB (critic-CCB1 §8, CB1). The rest is cited from prior reading.

---

## 16. Open weaknesses (plainly)

1. **No single Lyapunov function across ticks.** There is per-tick descent, a first-order bounded prediction rise, a first-order descent of the clock step, and per-block convergence under held input. That is what a filter has.
2. **The existence block is ADF, not VB.** Its projection drops the correlation between the two clocks and treats the other items' existence at their means in the normaliser.
3. **Volatility can get stuck near zero.** Abrupt changes depend on the hazard to be absorbed.
4. **The confirmed mass has no default decay** while its cause holds.
5. **The learned transition parts, and all behaviour over first long absences, rest on priors that offline data cannot inform.** That is by design left at the switches' place.
6. **Mamba is covered only with a frozen gain; the attention write is a limit; cross-item latent uncertainty is block-diagonal.**
7. **Cost:** the Bessel and Cayley evaluations, though lazy and per item, add constant factors over CB1.

---

## Hand-back

**Core equations.**
- **State per item** (natural parameters): NG η_c = (κ, κμ̄, κμ̄² + 2b, 2a) per raw coordinate; latent (Λ, h); existence (m, e^w, e^o, e^H) with Gamma hazards (α, β)^{w,o}; IG volatilities (a, b)^{w,o}. Mass n̄ = n_0 + φm, with φ = Π_x(1 + e^x/β^x)^{−α^x}·e^{−e^H}.
- **Predict** (lazy, exact over the interval):
  - μ̄ ← m⁰ + 𝓛(½ν_0Δ)(μ̄ − m⁰), 1/κ ← ρ₂/κ + (1 − ρ₂)/ν_0 (OU at the innate law, reversion γ = ½ν_0v by fluctuation–dissipation, v marginalised over its IG posterior);
  - latent ẑ ← m⁰ + F(ẑ − m⁰), Σ ← Σ_∞ + F(Σ − Σ_∞)Fᵀ, F = Cayley((J − ½Q)Λ_∞Δ), unsplit;
  - learned gate η ← αη + (1 − α)η_0; learned ending and return rates.
- **E-step:** VB responsibilities r = softmax ℓ (with −1/(2κ) and trace terms). Test A* = φL_H/(φL_H + (1 − φ)L_E) with consistent weights.
- **Update** (ω = 1 only, one mirror step = Bayes): η += rπ(1, o, o², 1); Λ += rAᵀΠA, h += rAᵀΠo; m += r.
- **Clocks:** ADF moment match of (α, β)^{w,o} plus an exposure rewind to φ = A*. Volatility: a += ½Σrπk², b += ½Σrπk²·E[δ² | ε]/(s²Δ).
- **Reads and act:** the same predictive at ω = 0. **Outer loss:** the filter's prediction-error decomposition, untempered on scored coordinates.

**Required derivations.**
- *Hold:*
  - one natural-parameter step that is both CB1's count step and its mean flow, with the variance never negative (§4.1, I10);
  - per-tick descent (Prop. 1, I12);
  - a bounded prediction increase, first order in the tick and the item's rates (Prop. 2), plus first-order descent of the clock step;
  - RLS/Kalman (Mesa) as the default latent step (I6), with Longhorn, DeltaNet (I7), Gated DeltaNet, GLA/RetNet/Mamba-2 as stated approximations, and S4/LegS exact as a steady-state filter (Prop. 4, I9);
  - power-law survival kept exactly under uninformative tests (Prop. 5, I1), with the diagnosis that mean-field VB is CB2's bias;
  - the gap behaviour per regime in closed form, including stretched-exponential reversion (§4.5, I3, I4);
  - CB1's and CB2's gap conflict settled as one OU family through fluctuation–dissipation (§4.6).
- *Partly:*
  - convergence under held input is argued block by block, not by one Lyapunov function, and certainty diverges slowly rather than settling;
  - the existence block is an ADF projection (cross-clock correlation dropped, mean-field normaliser);
  - Mamba holds only with a frozen gain;
  - "circulation in the update" is placed in the transition instead, with the reason (§5); in the continuous-time limit it acts throughout the tick, as in Kalman–Bucy.

**Constants by class.**
- *Learned:* key and query maps; latent observation maps; temperings; the transition departures H_θ, R_θ and the gate rates (all initialised at 0); ν_0,θ (reversion); Q̃_θ; the circulation and interaction maps; the innate field; the innate clock priors (window-limited).
- *State:* every count, mean, exposure and clock posterior; the population hyperprior.
- *Learning hyperparameters:* the usual, plus the window, the carry length, L̂ backtracking and top-m. The inner rule has none.
- *Structural, argued:* the filter form; the conjugate families; drift in own-spread units; OU at the innate law with fluctuation–dissipation; the Cayley step with stationarity-preserving noise; two clocks for hazards and volatilities; ADF for existence and VB for content; the exposure rewind; ϖ as the key likelihood ratio; Fisher-weighted EM; departures only toward less information; the ω split; derived augmentation keys; sizes.

**Main open weaknesses.**
- no single cross-tick Lyapunov function;
- ADF approximations in the existence block;
- volatility stuck near zero;
- no default decay of confirmed mass;
- behaviour over the first long absences rests on innate clock priors that offline data cannot inform, deliberately left at `ache.ages`, `own.time` and `mourn.drains`;
- Mamba only with a frozen gain; cross-item latent uncertainty is block-diagonal;
- extra constant-factor cost.
