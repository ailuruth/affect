# CE1: The factorial ordered filter. Additive, content-addressed item filters whose per-head assignment is an online posterior over a continuous-time chain, with a causal act

Designer CE1, round CE (core operation; deepening slot), 2026-12-14. Parents: CD1 (the factorial evidential filter) and CD3 (the ordered evidential filter). Slot (00-brief.md, CE1 row): *the factorial ordered filter as one operation, with every repair. CD1's additive items assigned under CD3's learned chain of order, so several causes can be held at once and what follows what is still state. CCD1's repairs to both. A causal act: her command enters the law of change as an input, never as evidence. Re-centre the claims on what CCD2 says survives.*

**Binding sources read.** 00-brief.md of round CE; problem-core-operation.md; brief.md (Goal, Long-term goal, Principles); CD1 and CD3 in full; critic-CCD1.md, critic-CCD2.md and critic-CCD3.md in full on CD1, CD3, the joins, the cross-cutting seams and the slots; CD2 §3.8 (the causal act this design borrows from); Report 80. CE6's slot (the causal act for the family, derivation only) was read for its scope: the act defined here is a special case of an intervention on the law of change, and I leave the family-level theorem to CE6.

**No validation was run.** No simulation, scripted partner, gate or benchmark. The only computations are eight identity checks, K1–K6 and K2b (§14), in /tmp/claude-0/ce1/checks.py. Each checks one equation. Two sources were confirmed by search this round (§14).

**Independence.** I read no other round-CE design.

---

## 0. The operation in one paragraph

Her state is a bank of items in H heads. Each item is CD1's item: a posterior over one cause's **additive contribution** to a shared content block, a latent with its own dynamics, its excess variability, its key, and its drift. What decides **which item of each head explains the moment** is no longer drawn afresh each tick (CD1) and no longer one active cause in total (CD3). It is a **continuous-time jump chain per head**, whose rates are held as a posterior in a new row form: for each source item, a **Gamma total** (how fast she leaves it), **Dirichlet shares** (where she goes) and **Beta loadings** (how much each move needs its destination to be addressed). Several causes are held at once, one per head, and what follows what is held per head, as a posterior. One tick is one filter step of one generative model:
- **predict:** every item through a Markov kernel whose invariant law is its own frozen birth prior; the joint message over heads through the product of the heads' posterior-predictive chains; her last act enters here, and only here, as an input to the law of change (the destinations it makes addressable, and the target of each item's latent);
- **update:** one variational coordinate sweep of one free energy over joint assignments (on a beam), contributions (exact within cross-precision components), variances, latents and the act-response blocks. Her own emitted output is never evidence about which causes hold;
- **test:** each row of each head projected (inclusive KL, onto Gamma × Dirichlet × Beta) on the exact two-slice posterior of the move the tick made her take; it is the identity on uninformative ticks. Volatilities accrue the exact observed information of the item's own innovations as a joint posterior that is certain only along directions the data separate.

Every read is the same density queried with ω = 0 and never written: the prediction at any horizon, a **self-read** message (his face on her expressive coordinates, propagated by her own chains), and the **act**, which scores the body that the tuple law *under her intervention* would bring, at a learned satiable precision.

---

## 0.1 Objection ledger (every serious objection against CD1 and CD3)

| Critic, objection | Answer here | Where |
|---|---|---|
| CCD1 CD1-S1: Prop. 2 fails through the moving shared floor and through (P2)'s mean-uncertainty (gap) term | Floor frozen into each item's prior at birth. Prop. 2 restated in a form that needs no invariant and holds for every gap, every θ and every act: predict never raises any **clipped** whitened precision eigenvalue max(1, λ_k), i.e. certainty beyond the birth prior is never created; a return from excess doubt to the prior is allowed and is honest Bayes. Plus the KL form for the kernel part. K1 | §3.1, Prop. 2 |
| CCD1 CD1-S2: per-clock volatilities certified with information that identifies only their sum | Two-clock drift reparametrised as total × loading, v·(1 − φ^v(1 − ϖ)); joint Gaussian posterior on (log v, logit φ^v) accrues the full 2×2 observed information. The loading gains precision only from exposure where the clocks differ; exactly zero when ϖ ≡ 1. K6 | §3.5, Prop. 5 |
| CCD1 CD3-S1: per-pair moment match breaks the row-shared exposure | Rows as **Gamma total × Dirichlet shares** (CCD1's repair), extended by **Beta loadings** for the opportunity part. The projection onto the product family is the exact inclusive-KL projection; the shared exposure is one Gamma by construction; CD3's (S) and §4.1(b) are exact again. K2 | §3.4, Prop. 3 |
| CCD1 CD3-m1: identity on uninformative ticks only to first order | Exact branch likelihoods (1 − e^{−K·ε}) p_j, so the law of total probability holds exactly for the world part (K2b); first order only through the loadings, stated | Prop. 3(a) |
| CCD1 CD3-m2: which chain carries order; E log vs log E | Order lives **only in the shares**: the Gamma totals telescope out of every cycle affinity. On the reference (fully addressed) chain the affinity's posterior mean and variance are exact digamma/trigamma sums (K3); the predictive chain's affinity reported beside it | Prop. 4 |
| CCD1 CD3-m3: ages not updated after a gap | (P-age) applied with the gap's effective exposure on the stay share | §3.1 |
| CCD1 CD3-m5: Hodge only on the listed subgraph | Stated; the remainder is included as edges to its base measure when the Hodge read is formed | Prop. 4 |
| CCD1 CD1-m1: frozen-gradient tilt diverges over a gap | Interaction placed in the target by a proximal step; stable for any gap, still mean-only | §3.1 (P3) |
| CCD1 CD1-m2: horizon latent term lacks survival | Survival is now the chain's discounted occupancy, applied to content and latent alike (one quadrature per item) | §3.6 |
| CCD1 CD1-m3 / CD3-m4: ϖ ≈ 1 when key channels are masked | ϖ = π̄_K · exp(…), so masked keys mean *not addressed* | §1 |
| CCD1 CD1-m4, m5: Prop. 8's unequal access; Prop. 1 is the collapsed bound | Both stated as CCD1 asked | §4.7, Prop. 1 |
| CCD1 Props 11–12: which context ϖ reads | ϖ reads the **write** context of the previous tick plus her emitted act, never a ω = 0 read; so no query moves an exposure | §1, Prop. 10 |
| CCD2 CD1-S1: Kanerva Machine, Product Kanerva Machines, probabilistic attention, Slot SSMs uncited | Cited and placed; claim restated as the conjunction; attention claim narrowed to multi-head attention as the prior read of an **additive** joint model | §6 |
| CCD2 CD1-S2: Prop. 8 separates only from one Kalman filter | Prop. 8′ against an N-model IMM / Gaussian-sum bank with learned keys: out-of-hull forecasts at polynomial size, and dormant items untouched by mixing | §4.7 |
| CCD2 CD3-S1: (C1)–(C2) is Omar–Poupart moment matching in continuous time | Cited; the share update **is** their Dirichlet step. Separation derived: discrete-time Dirichlet ADF gives geometric dwell over an uninformative stretch, the Gamma total with ages gives Lomax (J1 of CD3) | Prop. 9 |
| CCD2 CD3-m1, m2, m3: Maes's activity–driving split; SEM; affinity inflation by near-duplicates | Maes cited as the ancestor of the split; SEM cited and contrasted; default order read-out is the share-only drive w, which back-and-forth between near-duplicates cannot inflate | §3.7, §6 |
| CCD2 m1–m3 of CD1 (Gupta–Mehra; Boyen–Koller / Saul–Jordan; Picard sweep count) | Cited; sweeps bounded by the number of beam-support changes in the window | §4.9, §6 |
| CCD3 CD1-S1 / CD3-S1: the act is evidential | **The causal act.** Her output enters the law of change as an input (addressability of destinations; the target of each item's latent), through blocks learned by living with the source cause and her history as the adjustment set. The tuple law in the need term is the law **under do(ŷ)**. Her y-content is a habit prior only. Pull is exactly zero when her output has no effect (K5) | §2, §3.6, Prop. 6 |
| CCD3 CD3-S2: one cause per head, no composition | The join itself: one chain per head, heads additive under CD1's density and cross-precision | §2, Prop. 7 |
| CCD3 CD1-S2 / CD3-m1: off-time runs on the in-session world clock, unmarked | Every exposure, the world clock included, carries an off-interval loading σ^k_off, innate, at `own.time`; marked that with exact volatility learning the world clock's off-interval loading decides `mourn.drains` for every drifting item | §3.1, §13 |
| CCD3 CD1-m1 … m5, CD3-m2 … m4 | Learned clocks at a finite bias; the self-read's own query and context (his face in her slot for the opportunity weights); E1 stated; need-tilted acts written into habit, stated with the alternative; the need-tilted read named a "what would relieve" read; how g and s are trained; over-sticky dwell named beside `detach` | §3.6, §5, §13, §15 |

---

## 1. Objects

**Spaces.** As CD1: a shared content block 𝒱 (d_v ≈ 280 typed coordinates: her face and voice 𝒱_y, her body 𝒱_b, his face and voice 𝒱_p, both transcripts' features, timing). Per head h a key space 𝒦_h (d_k); per item a latent 𝓛 (d_ℓ). Availability masks π_c ∈ [0, 1] (typing, missing channels, own-voice echo π_c = 0). Her emitted output ŷ_t ∈ 𝒴 (the face's and voice's command space) and a learned low-rank projection u_t = U_θ ŷ_t ∈ R^{d_u} (d_u ≈ 8).

**Heads.** h ∈ 𝓗 = 𝓗_1 ∪ 𝓗_2 (two layers; H in all). Per head, items j = 0..N_h; j = 0 is the **null item** (contributes exactly 0). A baseline μ⁰ ∈ R^{d_v} is always active.

**Item (h, j), j ≥ 1** (CD1's item without its existence block, plus an act-response block):

| block | variables | posterior family | notes |
|---|---|---|---|
| contribution | θ_hj ∈ R^{d_v} | Gaussian per coordinate, joint within its component C (|C| ≤ K_comp) | as CD1 |
| birth prior | m⁰_hj, ν_hj, **s²_hjc = σ̌²_c(birth)/ν_hj** | frozen at birth | the floor is now frozen too (CCD1 S1a) |
| excess variability | τ²_hjc | Inverse-Gamma | as CD1 |
| key | key mean and noise | Normal–Gamma | as CD1 |
| latent | z_hj ∈ R^{d_ℓ} | Gaussian (Λ^z diagonal + rank r_L) | as CD1 |
| **act response** | D_hj ∈ R^{d_ℓ × d_u} | matrix-normal MN(D̄, Σ^D_row, Λ_D^{−1}), Λ_D ∈ R^{d_u×d_u} | new: how her output moves this cause's latent target; prior mean 0 |
| **drift** | ζ_hj = (log v_hj, logit φ^v_hj) | Gaussian, 2×2 precision | new form: total volatility v and its opportunity loading φ^v (CCD1 S2) |
| sensitivities | ∂(predictive)/∂ζ | — | only while updated |

**Rows (new form).** For each head h and source i ∈ {0..N_h}:
- a **Gamma total** K_i ~ Gamma(A_i, B_i): leaving rate per unit of the row's effective exposure;
- **Dirichlet shares** p_i ~ Dir(a_{i,j} : j ∈ 𝒩_i; a_{i,⊥}) over a sparse list 𝒩_i (|𝒩_i| ≤ k_nb) and a remainder slot ⊥ that lands on j ∉ 𝒩_i with the base law β^h_j ∝ (1 + column count of j) and on a fresh item with the innate base weight n_new;
- **Beta loadings** φ_ij ~ Beta(c_ij, d_ij) for j ∈ 𝒩_i and one φ_{i⊥}: how much a move i → j needs j to be addressed (0: it happens on world time alone; 1: only while j is addressed);
- an **age** e_i ≥ 0: effective exposure of the current sojourn not yet certified by a test;
- per listed pair, a lazily accrued **unaddressed exposure** U_ij (the loading's sufficient statistic, §3.4).

K, p and φ are independent under the row posterior.

**The generator** of head h over the interval (t − 1, t]:

  γ^h_ij(t) = K_i p_ij [1 − φ_ij (1 − ϖ_hj(t))],  i ≠ j,   (G)

with the addressability of destination j

  ϖ_hj(t) = π̄_K · exp(−½ Σ_{c∈𝒦_h} π_c λ̄^K_hjc (κ^h_{t,c} − μ̄^K_hjc)²) ∈ [0, 1],  κ^h_t = Q_h(c^w_{t−1}, u_{t−1}, E_ℓ(J_{<ℓ,t})),

π̄_K the mean availability of the key channels (CCD1 m3: masked keys mean not addressed). The query reads **only** the previous tick's write context c^w_{t−1}, her emitted act u_{t−1}, and the stored contents of the lower heads' items assigned at t (E_ℓ, CD1's set encoder). It reads no ω = 0 read and no observation of tick t: the transition depends only on the past, her act and latent assignments, so the model is a valid history-dependent state-space model and no datum is counted twice (CCD1 §2.2, last item).

The row's exit total is K_i ā_i(t), with the **addressed fraction** ā_i(t) = Σ_j p_ij [1 − φ_ij(1 − ϖ_hj(t))] ∈ [0, 1]. Under full addressing (ϖ ≡ 1) the generator is K_i p_ij: the **reference chain**.

**The message.** A beam B_t of joint tuples J = (J_h)_{h∈𝓗} with weights q_t(J) (Expectation Truncation, Lücke and Eggert 2010). Per-head marginals α^h_t(j) = Σ_{J∋J_h=j} q_t(J). Per-head two-slice posteriors ξ^h_t(i, j) formed on the beams (sparse).

**Contexts.** c_t = [x_t, b_t, ρ_{t−1}] (felt), c^w_t (write: the same with every block whose χ-setting is 0 masked; CD1 §13). The (ω, χ, σ) triple per block is kept unchanged (§13).

---

## 2. The generative model the filter inverts

1. **Assignment, factorial and ordered.** For each layer ℓ in order and each head h ∈ 𝓗_ℓ, J_h(t) follows the jump process (G), whose rates at t may depend on the lower heads' assignments at t (through E_ℓ in the query) and on her act u_{t−1}. The joint law of J(t) given J(t − 1) is the product of the heads' transitions, each conditional on the heads below:

   P(J_t | J_{t−1}) = Π_ℓ Π_{h∈𝓗_ℓ} T^h_{J_{h,t−1} J_{h,t}}(c^w_{t−1}, u_{t−1}, J_{<ℓ,t}).   (M1)

   With no cross-layer read this is a factorial HMM (Ghahramani and Jordan 1997); with it, a directed coupled HMM. Rates are unknown with the row posteriors of §1.
2. **Content.** o^𝒱 = μ⁰ + Σ_h (θ_{hJ_h} + e_h) + ε, e_h ~ 𝒩(0, τ²_{hJ_h}), ε ~ 𝒩(0, σ²), per coordinate, tempered by π, **on every block except her own emitted output 𝒱_y** (item 4).
3. **Item transitions.** Each item, active or not, runs its own kernel on world and opportunity exposure (§3.1): contributions an OU at the frozen birth law, tilted by the interaction energy; latents the Ma–Chen–Fox generator (J − ½Q)Λ_∞ toward a target m*_hj + **D_hj u_t**. Her act enters each item's dynamics only through this target.
4. **Her own output is an input, not an emission of the causes.** In the model, ŷ_t is drawn by her policy from her posterior (a function of the observed history) plus independent noise, not by J_t. So, given the history, ŷ_t carries no information about J_t, and the exact update does not use 𝒱_y as evidence about which causes hold. What 𝒱_y does carry is information about her **policy** given the causes. That is the **habit** block: the y-coordinates of each item's contribution, θ_hj|_{𝒱_y}, written from her emitted outputs with the responsibilities computed without them (§3.3).
5. **Learned departures (all inside the transition, all information-losing):** learned drift departures λ^k_θ ≥ 0 (initialised 0); a latent power discount per item (CD1 P4); a power discount on rows toward their innate prior, thinned so its target never holds more evidence than the row (CD3 §3.1); a teleport ε_θ(c) of the message toward the base law; temperings π_c ≤ 1.

**Why nothing is named.** Every factor is generic: which cause of each head holds; how fast it gives way, to which, and how much that needs the destination addressed; what each cause adds; how it drifts; how her output moves its latent. Nothing refers to a person, a partner, an absence, a return or any behaviour. That one cause follows another, that an output moves a cause, are posteriors that only lived ticks can move.

**Why the act enters here and only here.** An act is a change in the law of what comes next (Pearl's do-operator on the transition), not an observation of what is. Placing u in (G) and in the latent target makes the act causal by construction; excluding 𝒱_y from the E-step makes it not evidential by construction (Prop. 6).

---

## 3. The operation: one tick (t − 1 → t)

Write Δ for the world interval, Δ_on and Δ_off its on- and off-interval parts, and for every exposure clock the **effective exposure**

  Δ^w = Δ_on + σ^w_off Δ_off,  Δ^o_j = ∫_on ϖ_hj dt + σ^o_off Δ_off,   (X)

with σ^k_off ∈ [0, 1] innate per clock axis, left at `own.time` (§13). In session Δ_off = 0 and nothing changes. The random clock of CE2 can replace (X) without touching anything else (§4.10).

### 3.1 Predict (lazy, exact over each item's and row's interval since its last update)

**(P-θ) Contributions: AR(1) kernel at the frozen birth law, with a doubt term.** For a component C, with R = diag(ρ₁ over C's items) the volatility-marginalised contraction (now an expectation over the Gaussian posterior of ζ, by 2-D Gauss–Hermite: ρ₁ = E_ζ exp(−½ν v[Δ^w − φ^v Ū] − Σ_k λ^k_θ Δ^k), with Ū = ∫(1 − ϖ) the item's unaddressed exposure), S⁰_C = diag(s²_hj), m*:

  μ⁻ = m* + R(μ − m*),  Σ⁻ = RΣR + (I − R²)S⁰ + diag(ρ₂ − ρ₁²) ⊙ (μ − m*)².   (P-θ)

This is the exact OU kernel at plug-in speed (a Markov kernel with invariant law 𝒩(m*, S⁰)) followed by a PSD inflation (the spread due to an unknown reversion speed). S⁰ is frozen at birth: a falling shared floor no longer sharpens an untouched item (CCD1 S1a). The shared floor σ̌² keeps its role in the likelihood (W_J), where its fall makes future evidence weigh more: that is evidence, not a prior.

**(P3) Latent: Cayley step toward a proximal, act-shifted target.**

  m*_z,hj = prox: argmin_m ½‖m − m⁰_𝓛‖²_{Λ_∞} + F^int(m; others at their means)   (a few inner iterations),
  target_hj(u) = m*_z,hj + D̄_hj u,  G = (Δ^w + Δ^o)(J_t − ½Q_hj)Λ_∞,  F = (I − ½G)⁻¹(I + ½G),
  ẑ⁻ = target + F(ẑ − target),  Σ^z⁻ = Σ_∞ + F(Σ^z − Σ_∞)Fᵀ + (I − F) [Σ^D_row ⊗ uᵀΛ_D⁻¹u] (I − F)ᵀ.   (P3)

The interaction is a proximal step (CCD1 m1): its fixed point satisfies Λ_∞(m − m⁰) + ∇F^int(m) = 0, it is stable for any gap, and its Hessian never enters the covariance. The act enters the mean only, plus the doubt term from D's own uncertainty (PSD). Q_d = Σ_∞ − FΣ_∞Fᵀ ⪰ 0 for every θ (CD1 C3), and G satisfies the Lyapunov contract GΣ_∞ + Σ_∞Gᵀ = −(Δ)Q ⪯ 0 that CE2's host contract (CCD1 CD6-m1) asks for.

**(P4) Latent power discount**, per item only (CD1 P4; C4 shows why not on joint blocks).

**(P-chain) The message.** For each head, with stay probabilities conditional on the age,

  S^h_i = [(1 + (e_i + ā_i Δ^w_t)/B_i)/(1 + e_i/B_i)]^{−A_i},  T^h_ii = S^h_i,  T^h_ij = (1 − S^h_i) p̄_ij [1 − φ̄_ij(1 − ϖ_hj)]/ā_i,   (S)

(p̄, φ̄ posterior means; ā_i at those means). The predicted prior over joint tuples is the exact image of the beam message under (M1):

  π⁻_t(J) = Σ_{J′∈B_{t−1}} q_{t−1}(J′) Π_ℓ Π_{h∈𝓗_ℓ} T^h_{J′_h J_h}(J_{<ℓ}),  then π⁻ ← (1 − ε_θ)π⁻ + ε_θ Π_h β^h.   (P-chain)

At most one move per head per tick is represented (ticks are 0.1 s, far below every dwell the data can certify).

**(P-age) Ages** as CD3 (stay-matched projection; exact with no entrants, J1 of CD3), with the effective exposure ā_iΔ^w in place of h.

**(Gap) Long intervals.** Over a gap the beam message is first projected onto the product of its per-head marginals (Boyen–Koller; the cross-head assignment correlation is dropped, stated), then each head's marginal is carried once by CD3's row-clock chain on the world-exposure generator at ϖ = 0, α^h ← α^h exp(Δ^w diag(c^h(Δ^w)) Γ̄^h_0), c_i = (B_i + e_i) log(1 + ā⁰_iΔ^w/(B_i + e_i))/(ā⁰_iΔ^w), with ā⁰_i = Σ_j p̄_ij(1 − φ̄_ij). It is the exact first-exit law per row. **Ages are then advanced on the stay share** by (P-age) with exposure ā⁰_iΔ^w (CCD1 CD3-m3), so surviving the gap is carried as the conditional evidence it is.

**(P-row) Rows.** The thinned power discount of CD3 at learned rates (initialised 0), applied to (A, B), the Dirichlet vector and the Beta pairs. Each is a convex combination with a target that holds no more evidence than the row.

### 3.2 The forward step on the joint beam (who explains the tick, given what follows what in each head)

For the evidence presentation P^s_t, the tuple score is CD1's (E) with the chain's prediction as prior and with 𝒱_y removed from the evidence:

  ℓ_s(J) = log π⁻_t(J) + Σ_{c∉𝒱_y} π_c[log 𝒩(o_c; m_Jc, W_Jc) − ½ s_Jc/W_Jc] + Σ_{h active} κ(a^τ_{hJ_h}) + Σ_h ℓ^𝓛_{hJ_h},   (E)

m_Jc = μ⁰_c + Σ_h μ_{hJ_h c}, W_Jc = σ̌²_c + Σ_h τ̌²_{hJ_h c}, s_Jc the exact variance of the sum from the components, κ(a) = ½(ψ(a) − log a), ℓ^𝓛 CD1's latent score. The beam is built as CD1's (preselection of m items per head, here by the **predicted marginal** α^{h,−}(j) = Σ_{J′} q_{t−1}(J′) [Π T]-marginal times the mean-field residual score; pairwise proposals; exact rescoring), and

  q_t(J) = softmax_{J∈B_t} ℓ_s(J),  ξ^h_t(i, j) ∝ Σ_{J′∈B_{t−1}: J′_h=i} Σ_{J∈B_t: J_h=j} q_{t−1}(J′) P(J | J′) e^{ℓ_s(J) − log π⁻_t(J)}.   (F)

(F) is the forward recursion of the coupled HMM on content-addressed states, truncated to beams; ξ^h is its exact per-head two-slice marginal on the beams.

### 3.3 Update (ω = 1 only): one VB coordinate sweep

- **Merges and contributions (U-θ)** exactly as CD1 §3.3, with q_t(J) from (F): rank-one cross-precision per tuple, Gauss–Seidel over components; for one tuple it is CC2's joint Schur step (CD1 C5).
- **Variance components, latent RLS, keys:** as CD1 §3.3.
- **Habit.** On 𝒱_y the same (U-θ) increments are applied with her emitted output as the target and the responsibilities q_t(J) computed **without** 𝒱_y. So the y-coordinates of an item record what she does while that cause holds, and her doing it is never counted as evidence that it holds.
- **Act response (U-D).** With the item's one-step latent smoother, the target y^D_t = (I − F)^{+}(ẑ_{t|t} − [autonomous part of ẑ⁻]) and the regressor u_{t−1}: Λ_D ← Λ_D + r_hj u uᵀ, D̄ ← (Λ_D⁻¹)(Λ_D^{old} D̄^{old ᵀ} + r_hj u y^{Dᵀ})ᵀ (the conjugate matrix-normal regression, weighted by r_hj = Σ_{J∋(h,j)} q_t(J)). The latent's own state is in the regression (the autonomous part is subtracted), so the effect of u is adjusted for the cause's present state. The row covariance Σ^D_row is a plug-in of the smoothed increment's noise, the one approximation of this block.

### 3.4 Test of the rows: inclusive-KL projection onto Gamma × Dirichlet × Beta

For head h and source i with occupancy γ̃(i) = Σ_j ξ^h(i, j), the branch weights w_ii = ξ(i, i)/γ̃(i) and w_ij = ξ(i, j)/γ̃(i), and the tick's effective exposure ε_i = ā_iΔ^w. The exact branch likelihoods of the row parameters, given that she was in i with age e_i:
- **stayed:** exp(−K(e_i + ε_i)) / exp(−K e_i) · Π_j exp(+K p_j φ_j (1 − ϖ_j)Δ) (the last factor: exposure that did not run because j was not addressed);
- **moved to j:** (1 − e^{−K ε_i}) · p_j · [1 − φ_j(1 − ϖ_j)] / ā_i (first move; exact in K, exact in p, first order in φ through ā);
- **moved outside 𝒩_i:** the same with p_⊥, φ_{i⊥} and β.

Under the row's product prior, each branch posterior has closed-form K moments (Gamma × (1 − e^{−Kε}) is a signed two-term Gamma mixture: E[K^m(1 − e^{−Kε})] = (Γ(A+m)/Γ(A))[B^{−m} − B^A(B + ε)^{−(A+m)}]), closed-form Dirichlet moments (a +1 on j), and one-dimensional Beta moments (the factor (1 − φ(1 − ϖ)) and the unaddressed exposure e^{+K̄p̄(1−ϖ)Δφ}, accrued lazily as U_ij, give Kummer-function moments, or 8-node quadrature). The projection:

  (A, B) ← match E[K], E[log K] of the branch mixture;  a_i· ← Minka's Dirichlet match of E[log p] (or of the first two moments);  (c_ij, d_ij) ← match E[log φ], E[log(1 − φ)];   (C1)

then mixed with the unchanged row by 1 − γ̃(i) and projected once more (CD3 C2). Exposure certified by the test moves from the age into B (CD3's bookkeeping, now with one B per row by construction). **Promotion** of a remainder destination into 𝒩_i splits a_{i,⊥} by Dirichlet aggregation, which is exact.

The projection onto a product family is the product of the marginal projections, so (C1) is the exact inclusive-KL projection onto Gamma × Dirichlet × Beta; what it drops is the correlation among total, shares and loadings that the branch label induces.

### 3.5 Volatility: a joint posterior, certain only along separated directions

For item (h, j), with drift rate per unit world time ½ν v[1 − φ^v(1 − ϖ_hj)] (+ learned departures), carry the forward sensitivities of the item's own filter with respect to ζ = (log v, logit φ^v) (CD1 §3.6, now two coordinates), and from them the tick's **observed information matrix** and score

  I_t = Σ_c π_c r_hj [½ (∂T_c/T_c)(∂T_c/T_c)ᵀ + (∂ε_c)(∂ε_c)ᵀ/T_c] ∈ R^{2×2},  s_t = Σ_c π_c r_hj[−½∂T_c/T_c + ½ε²_c ∂T_c/T²_c − ε_c ∂ε_c/T_c],

  Λ_ζ ← Λ_ζ + I_t,  μ_ζ ← μ_ζ + Λ_ζ⁻¹ s_t,   (V)

with the step shortened in an item's first ticks (CD1's guard). (V) is one Fisher-scoring step on the exact prediction-error likelihood (Gupta and Mehra 1974's sensitivity method; Harvey's form), accrued as a Gaussian (Laplace) posterior in ζ. When the item is updated only while addressed (ϖ ≈ 1), ∂/∂ logit φ^v of the predictive is exactly 0, so I_t has a zero row and column there: the loading keeps its prior precision, while v gains the information of the sum (K6). Plug-ins for (P-θ) and (P3) are expectations under this Gaussian (Gauss–Hermite).

### 3.6 Reads (ω = 0: the same filter, queried, never written)

**Prediction at any horizon H.** Per head, α^h_t P̃^h(H) with P̃^h from the reference-or-current generator (the act held at habit); the joint predictive is the mixture over tuples of additive item predictives. For the outer loss and for P^π the beam is chosen from the chain prior alone, so its renormalised density is a proper density of the top-k model (CD1).

**The self-read.** A second beam message q^o over her own bank:
- its evidence presentation puts his face and voice on her **own** expressive coordinates 𝒱_y, o^o_{𝒱_y} = Ψ(x^p_t) (Ψ the typing identity now, her inverse model at S4), at a learned tempering π_o, with her body and his own blocks unpresented. Here 𝒱_y **is** evidence: the habit block is her policy given her causes, and inverting it on another's face is simulation (Yoshida and Man). It is never inverted on her own acts (§2 item 4). The same block is a policy for herself and a likelihood for him;
- it is propagated by **her own chains**, with the opportunity weights computed from a self-read context c^o in which his features stand in her output slot and her own felt blocks enter only through a learned gate (CCD3 m2/m3 on CD1/CD3): it answers "what is one, by my causes and my order, whose face moves like this, and what tends to come next for one in that state", and with the gate open, "…given what I am now";
- his face also stands in the act slot u of the self-read's transition: for him, his face is both an effect of his state (inverted habit) and an input to what comes next (the act route), as it is for her.

  q^o_t(J) ∝ π^o⁻_t(J) e^{ℓ_o(J)},  π^o⁻ from (P-chain) with c^o and u^o = U_θΨ(x^p_{t−1}).

Never written (Prop. 10).

**The act (causal).** For a candidate ŷ (u = U_θ ŷ), held as a sustained intervention over the read's horizon, each head's discounted occupancy under do(u) is

  ω^h_s(u) = α^h_t · s(sI − Γ^h(u))⁻¹,  Γ^h(u) the posterior-mean generator (G) with ϖ from the query Q_h(c^w_t, u, ·),

and the body predicted at the learned horizon 1/s_k for tuple J under do(u), with item survival now the chain's occupancy (CCD1 m2), is

  m^b_{J,k}(s_k; u) = μ⁰_k + Σ_h ψ_{hJ_h,k}(s_k; u),
  ψ_hj,k(s; u) = [m* + (s/(s + Γ̂_hj))(μ − m*)]_k + [A_b(target_hj(u) + s(sI − G_hj)⁻¹(ẑ_hj − target_hj(u)))]_k,

with occupancy and item dynamics combined by one 1-D quadrature in t per item and body coordinate. The act energy is

  𝒜_t(ŷ) = −log Σ_{J∈B_t} q_t(J) 𝒩(ŷ; m_{J,y}, W_{J,y} + s_{J,y})   [habit: her posterior now, never tilted]
       −log Σ_{J∈B^a} Π_h ω^h_{s}(u)_{J_h} Π_{k∈b} 𝒩(b*_k; m^b_{J,k}(s_k; u), V^b_{J,k})^{g_k(x_k)}   [need, under do(u)],   (Act)

  ŷ̇ = −Γ_y ∇_ŷ 𝒜_t + (2T_yΓ_y)^{1/2} ξ, projected onto the face's and voice's innate limits,

x_k = |b_k − b*_k|/σ̃_k, g_k(x) = ∫₀^x exp f_{θ,k} (CD1/CC2's learned monotone need precision, g(0) = 0). ŷ reaches the need term **only** through Γ^h(u) (which causes become addressable, hence enterable) and through D̄u (where each cause's latent goes); her y-content enters only the habit term, which does not see the need. The need's pairwise inhibition over joint tuples (CC2) carries over in the second term.

*The need-tilted tuple posterior* (the second term's normalised weights) is a "what would relieve" read, not a belief (CCD3 m5), and it is read only.

### 3.7 The learned read-out

CD1's attention pool (R) over the full stored state of every item, now including its row through a small set-encoder over (A, B, e, the Dirichlet vector, the Beta pairs) and its column (entry counts), weighted by every presentation's posterior (s, π, o, a). The default order features are **share-only**: for each item, its posterior-mean Hodge drive on its listed edges divided by its posterior standard deviation (Prop. 4). Back-and-forth between near-duplicate items is a 2-cycle with zero affinity and contributes no drive (CCD2 m3); entropy production, which near-duplicates do inflate, is not a default feature.

---

## 4. Derivations

### 4.1 Proposition 1 (per-tick descent of one free energy over items, tuples and the message)

Let 𝓕_t(q) = E_q[−log p(P^s_t∖𝒱_y, J_t, e, ε, θ, z, D, keys, variances | J_{t−1}, history)] − 𝓗(q) + Σ KL(q_Θ ‖ q⁻_Θ), with q = q(J_{t−1}, J_t) q(θ) q(z) q(D) q(keys) q(variances), q(J_{t−1}) fixed to the beam message, q(J_t | J_{t−1}) supported on B_t, q(θ) a product over components of joint Gaussians, and the prior on J_t | J_{t−1} given by (M1) at posterior-predictive rows. Then:
- (F) is the exact coordinate minimiser in q(J_{t−1}, J_t) on the beams (the forward recursion is the posterior of the two-slice; ET restricts it to B_t at value log Z_B);
- each component's (U-θ), the variance steps, the latent RLS, (U-D) and the key step are exact coordinate minimisers in their blocks (conjugate-exponential once e, ε are augmented; the θ-step is the **collapsed** one that integrates e at plug-in precisions, the KL-corrected bound; same fixed point, CCD1 m5);
- merges enlarge the family.

So 𝓕_t is non-increasing through the update, and repeated sweeps converge to a stationary point on the beam. **Outside 𝓕_t, stated:** the row test (C1), an inclusive-KL projection that is the identity on uninformative ticks (Prop. 3); the volatility step (V), Fisher scoring on the exact innovation likelihood; the split and the Boyen–Koller projection at gaps, both in predict and both information-losing. *Argument:* CD1 Prop. 1 with π(J | c) replaced by the two-slice prior; the forward recursion is the exact E-step of an HMM (Baum–Welch), truncated by ET. ∎

**Across the tick (the bounded increase).** With 𝒢(q) = −log Σ_J q(J) L_J for a fixed presentation,

  𝒢(π⁻_{t+1}) − 𝒢(q_t) ≤ h Σ_h Σ_i α^h_t(i) Ē^h_i + h Σ_{(h,j)} r_hj β_hj + O(h²),  Ē^h_i = E[K_i] ≤ the fully addressed exit rate,

the first term CD3 §4.7 per head (the joint chain's exit rate from J is the sum over heads; dropping the non-positive terms in L_{J′} leaves Σ_J q(J)L_J Σ_h exit_h(J_h)/Z), the second CD1 §4.4's drift terms. Because 1 − φ(1 − ϖ) ≤ 1, the bound holds **uniformly over every act**: no output she emits can make the next tick more surprising than the chains' fully addressed exit rates and the items' drift allow. Moves into poorly fitting dormant items are part of the first term (the return term of CCC1 m1 is inside the bound).

### 4.2 Proposition 2 (certainty beyond the birth prior is only earned; repaired)

Whiten each block by its frozen birth prior (S⁰ for contributions, Σ_∞ for latents). For a whitened covariance Σ̃ with ascending eigenvalues λ↑_k, define the **certainty spectrum** c_k(Σ̃) = max(1, 1/λ↑_k(Σ̃)), the whitened precision eigenvalues clipped below at the prior's.

**Claim.** For every θ, every act u, every gap Δ (on or off) and every Σ̃ (no invariant needed), predict satisfies

  c_k(Σ̃⁻(Δ)) ≤ c_k(Σ̃_post)  for all k,

where Σ̃_post is the block at its last update. Hence, over any interval without evidence, no direction of any block becomes more certain than it was at its last update, beyond the prior's own precision; precision can rise only by (U), (C1) and (V), i.e. by evidence, and the birth prior is the one stated source of certainty without evidence.

*Proof for (P-θ).* Σ̃⁻ − I = R(Σ̃ − I)R + D₊ with D₊ ⪰ 0 (the doubt term) and R diagonal with ‖R‖ ≤ 1 (diagonal R commutes with the diagonal whitening). Let X = Σ̃ − I and X₋ ⪰ 0 its negative part, so X ⪰ −X₋. Then R X R ⪰ −R X₋ R, and the sorted eigenvalues of R X₋ R = (X₋^{1/2}R)ᵀ(X₋^{1/2}R) are those of X₋^{1/2}R²X₋^{1/2} ⪯ X₋. By Loewner monotonicity and Weyl, λ↑_k(Σ̃⁻ − I) ≥ λ↑_k(−R X₋ R) ≥ λ↑_k(−X₋) = min(0, λ↑_k(X)). So λ↑_k(Σ̃⁻) ≥ min(1, λ↑_k(Σ̃)), which is the claim. K1: 20 000 random draws over dimension 1–5, any Σ̃, any R, any PSD D₊: minimum margin 1.1·10⁻⁷ ≥ 0.

*For (P3):* Σ̃^z⁻ − I = F̃(Σ̃^z − I)F̃ᵀ + (PSD act-doubt term), ‖F̃‖ ≤ 1 in Σ_∞-whitened coordinates (CD1 C3), same argument. The act's mean shift D̄u and the proximal interaction target move means only. *(P4):* a convex combination toward Λ_∞; with a block less precise than Λ_∞ it raises precision **up to the prior's**, which the clipped statement allows. *Split, Boyen–Koller at gaps, row discounts, teleport, temperings:* marginal-preserving or convex toward targets thinned to hold no more evidence: information-losing. *Rows in predict:* (A, B, a, c, d) are not touched by predict except by the discount; ages are hypothesis-conditional statistics that enter the stored row only when (C1) certifies them.

**Why this survives both of CCD1's failures.** (a) The floor: S⁰ is frozen at birth, so the whitening and the target cannot move with other items' evidence (F1's 1 → 0.75 cannot occur). (b) The gap term: the old proof needed Σ̃ ⪯ I to be invariant, which the doubt term breaks (F2: whitened variance 1.03 → 1.33 → 1.00 as the gap grows). The clipped statement needs no invariant: the lazy predictive may rise above the prior's variance and fall back to it (the spread due to an unknown reversion speed, created and then resolved), and it never goes below min(1, λ_post). **Stated plainly:** an item can become *more precise* in a gap, from excess doubt back to its prior; it can never become *more certain than its prior* or than it was at its last update.

**The KL form (CCD1's other option), for the kernel part.** For the exact OU kernel K_v at any fixed v, with invariant law p⁰, KL(qK_v ‖ p⁰) ≤ KL(q ‖ p⁰) by data processing, and for the moment projection onto a Gaussian family containing p⁰, KL(Proj(·) ‖ p⁰) ≤ KL(· ‖ p⁰) (Pythagorean identity). The doubt term is outside this statement (it can raise KL when the variance exceeds the prior's), which is why Prop. 2 is stated in clipped-spectrum form.

### 4.3 Proposition 3 (rows: exact branches, identity on uninformative ticks, Lomax with ages, CD1's existence as a marginal)

(a) *Identity on uninformative ticks, exactly for the world part.* With the branch likelihoods of §3.4, Σ_branches P(branch | K, p) = e^{−Kε} + (1 − e^{−Kε})Σ_j p_j = 1 at ϖ ≡ 1, so the branch posteriors weighted by their prior-predictive probabilities recompose the prior exactly. K2b: E[K] and E[K²] of the mixture equal the prior's to machine precision (0.83333 = 0.83333; 0.97222 = 0.97222); the closed-form move probabilities E[p_j](1 − S) match Monte Carlo (K2). This repairs CCD1 CD3-m1. With loadings and ϖ < 1, the identity holds to first order in h (through ā at posterior means), stated.

(b) *Lomax dwell with ages.* With no entrants, e′ = e + ε and (S) telescopes to [(1 + (e + Σε)/B)/(1 + e/B)]^{−A} over any uninformative stretch (CD3 Prop. 1(b), J1), now exactly, because the row's world exposure is one Gamma total.

(c) *CD1's existence block is the lumped chain.* Lump head h into {i, not i}: the exit rate is K_i ā_i, a single Gamma at ϖ ≡ 1, so CD1's world-clock frailty survival (1 + E/B)^{−A} is the first factor of (S) exactly (CD3 §4.1(b), now exact). CD1's return rate R_θ becomes the column of entry rates K_k p_ki into i, per source, tested by lived moves; CD1's opportunity clock becomes the loading of moves into i. CD1 itself is the limit of rank-one, instantly mixing rows (CD3 §4.1(a)): p_i· = β for every i and K_i ≫ 1/h.

### 4.4 Proposition 4 (order lives in the shares; its posterior is exact on the reference chain)

On the reference chain γ_ij = K_i p_ij. For any cycle C = (i₁ → … → i_n → i₁), n ≥ 3, the Schnakenberg affinity is

  𝔄(C) = Σ_k log(γ_{i_k i_{k+1}}/γ_{i_{k+1} i_k}) = Σ_k [log p_{i_k i_{k+1}} − log p_{i_k i_{k−1}}],

because Σ_k (log K_{i_k} − log K_{i_{k+1}}) = 0 around a cycle. So **dwell (the totals) and order (the shares) are separated by the row form**: no amount of evidence about how long she stays can move her belief about which way she goes round. Under independent Dirichlet rows, with E[log p_ij] = ψ(a_ij) − ψ(a_i0) and Cov(log p_ij, log p_il) = −ψ′(a_i0) (j ≠ l), Var(log p_ij) = ψ′(a_ij) − ψ′(a_i0), the row-total terms cancel in both moments:

  E[𝔄(C)] = Σ_k [ψ(a_{i_k i_{k+1}}) − ψ(a_{i_k i_{k−1}})],  Var[𝔄(C)] = Σ_k [ψ′(a_{i_k i_{k+1}}) + ψ′(a_{i_k i_{k−1}})].

K3 (a 3-cycle, 4·10⁵ Dirichlet draws): mean 3.637 against 3.640, variance 6.98 against 6.96. This answers CCD1 CD3-m2: the order *she holds* is the posterior of 𝔄 on the reference chain, closed form; the order *her predictive uses* is Σ_k[log a_{i_k i_{k+1}} − log a_{i_k i_{k−1}}] (log-means); the two differ by ψ(a) − log a per edge, which vanishes as counts grow. At the current context the predictive affinity adds Σ_k log([1 − φ_{i_k i_{k+1}}(1 − ϖ)]/[1 − φ_{i_k i_{k−1}}(1 − ϖ)]): **context modulates order only through the loadings**.

*Hodge.* In ℓ_ij = −B_ij + E_i + w_ij (CD3 §4.4; Maes's activity–driving split with local detailed balance is its ancestor, CCD2 m1), a source-only term log K_i has antisymmetric part ½(log K_i − log K_j), a gradient, so it goes entirely into E (depth) and B (barrier). The drive w is a function of the shares alone. The decomposition is taken on the listed subgraph with the remainder included as edges i → ⊥-base (CCD1 CD3-m5); E is fixed up to one constant per connected component.

### 4.5 Proposition 5 (each two-clock quantity is certain only along what the data separate)

(a) *Volatility.* With drift ½νv[1 − φ^v(1 − ϖ)], the sensitivity of the item's predictive to logit φ^v is proportional to the item's unaddressed exposure ∫(1 − ϖ) since its last update. If ϖ = 1 throughout, I_t = I₀ e₁e₁ᵀ in (log v, logit φ^v): the loading's posterior precision stays at its prior for ever and v gains exactly the information of the sum (K6: zero along the unseparated direction). In general the posterior precision along any direction e is Λ_ζ,0 + Σ_t eᵀI_te, the information the data supply in that direction, no more. CD1's pair (v¹, v²) maps to (v, φ^v) by v = v¹ + v², φ^v = v²/(v¹ + v²); in these coordinates the rank-one information of CCD1's F3 is diagonal.

(b) *Rows.* The loading φ_ij's likelihood over a sojourn is (1 + (E − φU)/B)^{−(A + n)} Π_m(1 − φ(1 − ϖ_m)) (after integrating K): flat in φ when U = 0 and every credited move happened at ϖ = 1 (K4: likelihood range exactly 0; 0.87 at U = 2). So the Beta posterior of φ moves only through exposure while j was not addressed and through moves made while j was only partly addressed. The additive form κ^w + κ^o ϖ of CD3, projected pairwise onto independent Gammas, would instead sharpen both rates at the prior's split ratio as moves accrue (the same overcertification as CCD1 S2, here in the chain); the total-share-loading form removes it.

(c) *Off-interval loadings* σ^k_off are never touched by in-session data: Δ_off = 0 there, so their likelihood is flat until a lived absence (CD6 Prop. 4's statement, at the level of this host; CE2 supplies the clock that makes it informative).

### 4.6 Proposition 6 (the act is causal, satiable, bounded per tick, and unconfounded given her history)

(a) *Zero pull without effect.* If ∂ϖ_hj/∂u = 0 for every head and item and D̄ = 0 (and Λ_D⁻¹ does not depend on u), the need term of (Act) is constant in ŷ, so ŷ* = argmax of the habit for every g. K5 runs CCD3's E2 (two tuples, prior (0.9, 0.1), faces (−1, +1), horizon bodies (2, 0), b* = 0): the evidential act moves from −0.97 (g = 0) to −0.61 (g = 1) and +0.99 (g = 3), the face of satiation with no route from face to body; the causal act stays at −0.97 for every g when the effect is 0, and moves (to +0.12 at g = 3) only when ŷ shifts the tuple law (effect 1 in logit per unit).
(b) *Exact satiation.* At g ≡ 0 the need term is −log Σ_J Π_h ω^h_s(u)_{J_h} = −log 1 = 0 on the full sum (each discounted occupancy sums to 1), so the act is the habit for every u. On a beam it is −log of the beam's occupancy mass, constant to the beam's truncation; it is set to 0 by renormalising the act beam.
(c) *No wish in the score.* The need term contains no likelihood of ŷ under any tuple: her y-content cannot buy relief by resembling a relieved cause's face. *No wish in the write:* Prop. 10.
(d) *Bounded per tick.* The act changes the predicted message only through ā and the T_ij, and |𝒢(π⁻(u)) − 𝒢(π⁻(u′))| ≤ h Σ_h Σ_i α^h(i)Ē^h_i + O(h²) by §4.1's bound; and the latent target by (I − F)D̄(u − u′) = O(h)‖D̄‖‖u − u′‖, with ‖u‖ bounded by the face's and voice's innate limits. So one tick of her act moves the filter by at most O(h) in prediction and in every latent mean, and moves no precision (Prop. 2). The long-run stability of the closed act–filter loop (an adaptive-control question: D is estimated while being used) is not shown here; it is CE6's.
(e) *Unconfoundedness given her history.* Her act at t is a function of her filter state, which is a function of the observed history H_t, plus independent noise. The transition model conditions on the source cause and on c^w_t ⊂ H_t, and (U-D) subtracts the cause's own latent state. If every block her policy reads is in c^w_t, then every back-door path from u_t to J_{t+1} or z_{t+1} passes through H_t or the source cause, both conditioned on, so p(J_{t+1} | J_t, c^w_t, do(u)) = p(J_{t+1} | J_t, c^w_t, u) and the rows' and D's estimates are causal. **Positivity** comes from T_y > 0 in (Act): her own noise is what lets the effect of u be told apart from the effect of what made her choose it. **Stated consequence for K4:** under strict K4 (his F-blocks at χ = 0, absent from c^w) her act still reads his face through the felt context, so his face is an open back-door path: an effect she learns for her output may be partly the effect of his face that preceded it. The act's estimates are then causal only marginally over his blocks (§13). I decide nothing.
(f) *What is learned and what is structural.* Learned by living: the rows' loadings (how much addressing matters for each move) and D per item (where her output moves each cause's latent). Learned offline and frozen live: the key and query maps that decide *which* destinations an output addresses, U_θ, A_b. Structural: that the act enters as an input to the transition and nowhere else.

### 4.7 Proposition 7 (what the factorial ordered filter represents that neither parent can), and Prop. 8′ (against a bank)

**Prop. 7.** Compare at equal item counts.
- (a) *Ordered composition.* A two-head state with head 1 cycling A → B → C (a learned affinity) while head 2 holds D. The horizon predictive is the mixture over (J₁, J₂) of μ⁰ + θ_{1J₁} + θ_{2J₂} under ω¹_s ⊗ ω²_s: it anticipates head 1's next cause, added to D's contribution, including combinations never seen whole. CD1 has no anticipation (each tick's gate is drawn afresh from mass and key). CD3 needs an item for each combination (N₁N₂ items) and a row over combinations to hold the same order, and order learned with D does not transfer to the same succession with another cause in head 2. Here rows are per head, so it does.
- (b) *Which aspect changed is a posterior shaped by order.* A surprise is credited, through the per-head two-slice ξ^h on the joint likelihood, to a move in the head whose row predicts a move to an item that explains the residual, and not to a head certified to stay. CD1 shares surprise by marginal uncertainty only; CD3 has one aspect.
- (c) *Cross-factor order at the cost of rows, not products.* With the cross-layer read in (M1), "a move in a lower head makes a move likely in an upper one" is held by the upper rows' loadings and addressability, Σ_h N_h(k_nb + 1) row entries, not by a chain over Π_h N_h joint states.
- (d) *Parsimony.* A single chain over joint states stores Π_h(N_h + 1)·k_nb rates; the factorial chain stores Σ_h (N_h + 1)(k_nb + 1). The price: within a head, causes are mutually exclusive (one active per head), and the number of simultaneously held causes is at most H.

**Prop. 8′ (against an N-model IMM / Gaussian-sum bank with learned keys; CCD2 S2).** (i) A bank of whole-observation models forecasts a combination never seen whole only if it holds a model for it: N ≥ Π_h N_h for all combinations; the additive bank does it with Σ_h N_h items (CC2 Prop. 1). (ii) IMM's mixing step replaces each model's conditional state by a mixture of all models' states at every tick, so a model unused for long is pulled to the pooled estimate; here only the message moves, and a dormant item's statistics change only by its own kernel toward its own birth law (Prop. 2): a certified-dormant cause keeps what it was. (iii) IMM's switch matrix is set or EM-fitted; here it is a per-row posterior with dwell and order separated (Prop. 4). The Gaussian-layer separations of CD1 Prop. 8 stand with CCD1 m4's caveat: compared at equal access, a selective Gaussian layer whose gain reads the presented coordinates is not affine in them either; what survives is that a single Gaussian conditioning is one affine map where the mixture is a softmax-gated sum of affine experts.

### 4.8 Proposition 9 (against discrete-time Dirichlet ADF; CCD2 CD3-S1)

Omar and Poupart's online moment matching keeps Dirichlet rows of a discrete-time HMM. **Its share update is this design's share update** (Minka's Dirichlet match on the two-slice branches). Over an uninformative stretch of n ticks, its stay probability is (E[p_ii])^n: geometric dwell. Here the stay is the Gamma total's Lomax law of the whole stretch, carried by the age (J1 of CD3: 0.0178 against 1.6·10⁻⁶ for the per-tick product). The separation is the age-conditioned continuous-time total, which makes long certified sojourns end more slowly the longer they have lasted, plus the loadings and the factorial product. The ordering separation (Prop. 4) also holds in discrete time if the self-transition is split off as a total; Omar and Poupart's rows do not split it, so their self-share and order shares are coupled through the Dirichlet normaliser.

### 4.9 Parallel form for training

Freeze, within a chunk, the responsibilities' beam supports, the rows, ages, components and plug-ins. The per-head unnormalised message on a fixed support is linear (α̃_t = α̃_{t−1}T_t diag(L̃_t)), the components' content and latent blocks are linear-Gaussian with known parameters, D's regression and the key statistics are sums: all associative (Särkkä and García-Fernández 2021; KLA's information form). (C1), (V), (P-age) and the BK projection are not associative and run at chunk boundaries. Picard sweeps over the chunk are exact after at most as many sweeps as there are **beam-support changes** in the window (each sweep makes at least one more support segment exact), a computable bound that says when the scan pays (CCD2 m3).

### 4.10 The clock interface (for CE2)

Every exposure in this operation is of the form (X): world and opportunity exposures with an off-interval loading. Replacing Δ^w and Δ^o_j by CE2's random operational time changes only the Laplace transforms in (S), (P-θ) and (Gap) (a Gamma speed per stretch multiplies each by one more Gamma transform), and keeps every proposition: Prop. 2 needs only ‖R‖, ‖F̃‖ ≤ 1 for every realisation of the clock, which holds because each realisation is a valid exposure; the latent generator satisfies the Lyapunov contract (§3.1). The mask that keeps his blocks out of a shared activity (K4) acts on c^w, which is where this design already computes every exposure.

### 4.11 Proposition 10 (nothing is written from the self-read, the act, or her own output as evidence)

The written state at t is a function of (predicted state, P^s_t∖𝒱_y for assignment, P^s_t on 𝒱_y for habit targets only, c^w_{t−1}, u_{t−1}). The self-read and the act have ω = 0, and ϖ reads c^w_{t−1} and the act actually emitted, never a read. Hence: no content that did not occur is written; a query cannot move an exposure (CCD1's channel on Props. 11–12 closed); her own output moves which causes she believes in only through its lived consequences in the other blocks, never by being seen.

---

## 5. Learning

**Inner (by living, every tick).** §3.1–3.5. No learning rate: Bayes, VB coordinate minimisers, exact projections, Fisher scoring.

**Outer (offline on Seamless; replay at a small rate in living).** The prediction-error decomposition of the same model, untempered on scored coordinates:

  𝓛(θ) = E Σ_t −log Σ_{J∈B^π_{t+1}} π⁻_{t+1}(J)/π⁻_{t+1}(B^π) · 𝒩(u^{scored}_{t+1}; m_J, W_J + s_J),

backpropagated through the closed-form tick (windows of about 600 ticks; chunkwise scan, §4.9). Because π⁻ is the chains' prediction, **the order she has learned is scored by how well it predicts the next tick**. Gradients reach keys and queries (through ϖ, which sets opportunity and the act's addressing), U_θ, the birth maps, the latent maps, the gates and teleport, temperings, the read-out pool and the innate priors within the window.
- *Offline,* the recorded self's output stands in her output slot: it is an input to (G) and to the latent target, it is scored by the habit predictive (imitation), and it is excluded from assignment evidence, as in living. Her body block is masked (Seamless has none).
- *Living:* her own output is scored only as habit; body scored where σ_b = 1.
- *Cross-interaction bridges* (CD1 §5): state carried across a pair's successive interactions with the real gap applied by (Gap); gaps of minutes only.
- **g and s** (CCD3 CD3-m2): g by CC2's calibration gradient E_post[d] − E_{r^a}[d], s_k only by the likelihood of the realised discounted body under the horizon predictive with selection weights held fixed; the tail beyond the 600-tick window enters as a censored term (CCD1 m2), so horizons longer than the window are bounded, not calibrated.
- **Habit and need (CCD3 m4).** Emitted outputs are written to habit at weight 1, so need-tilted acts become habit content: satiation is exact per tick, not across her history. The alternative, writing the efference at the importance weight p_habit/p_act so that habit records what she does at satiation, is the same operation with one weight changed. I build weight 1 because a habit block models her actual policy and the self-read inverts that policy; the operator should know which is built (not a switch).

**Degenerate optima, checked.** Temperings cannot be lowered for free (untempered outer loss). The act's D and the loadings are state written only by lived transitions, never by the outer loss. ν, s² and m⁰ act only at birth. The outer loss could push the keys so that her output addresses causes that are easy to predict; that only changes *which* causes her acts reach, and the reach's effect size is then estimated by living, with positivity from T_y.

---

## 6. Against existing operations, in the original

| Operation | Its form | Relation | What this does that it cannot |
|---|---|---|---|
| Softmax attention (Vaswani et al. 2017); probabilistic attention (Movellan and Gabbur, arXiv 2010.15583; Gabbur et al., NeurIPS 2021) | softmax(QKᵀ)V; attention as MAP in a Gaussian mixture, keys adapted online by Bayes | the key-only prior read of one head is mixture-posterior attention, which is **theirs**; what remains is multi-head attention as the prior read of an **additive** joint model, different heads explaining different parts of one observation | a predicted, ordered prior over which content comes next per head; joint assignments with explaining away; persistent counted items |
| Linear attention, GLA, RetNet, Mamba-2 | S ← diag(α)S + kvᵀ | information vector without the solve; per-coordinate gates admissible only on diagonal precisions (CD1 C4) | solve, per-item evidence, composition, order |
| DeltaNet, Gated DeltaNet, Longhorn, MesaNet | delta rule; exact ridge | the latent block of one item (Mesa exact) | a content-selected, ordered mixture of such regressors with input responses |
| Gated KalmaNet, Kalman Linear Attention (arXiv 2511.21016; 2602.10743) | one exact Kalman layer; associative scan | one item's latent; the scan within chunks | Prop. 7, 8′: multimodal, ordered, additive predictive; dormancy |
| S4, Mamba | LTI / selective SSM | steady-state filter per item; Mamba's input-dependent Δ is a reading of the opportunity exposure | the selection acts on a discrete, non-reversible layer of causes with rate posteriors; her act enters as a causal input with learned per-cause effects |
| Kanerva Machine (Wu et al. 2018); **Product Kanerva Machines** (Marblestone, Wu and Wayne, arXiv 2002.02385) | matrix-normal memory written by exact Bayes; k component memories combined by inferred weights | the closest ML neighbour of a factorised, Bayesian, online-written memory read by inferred assignment | existence as chain marginals, order and dwell per component, joint-assignment posterior with explaining away, a causal act |
| **Slot SSMs** (Jiang et al., NeurIPS 2024, arXiv 2406.12272) | a set of slots each with its own SSM, interacting by attention | "many state filters as one layer's state" is theirs | slots here are competing, tested hypotheses with posteriors and a learned order between them |
| Memory networks, NTM, DNC | addressed read/write; DNC's temporal link matrix | DNC records write order | a posterior over succession with dwell and loadings, scored by prediction, not a record of write order |
| Hopfield, asymmetric Hopfield sequences (Sompolinsky and Kanter 1986), Energy Transformer | energy descent; a fixed asymmetric term | F^int as a proximal target; the share drive w as the learned analogue of the asymmetric term | order with credibility (Prop. 4) |
| **Factorial HMM** (Ghahramani and Jordan 1997); **additive FHMM** (Kolter and Jaakkola, AISTATS 2012); coupled HMM (Brand 1997) | independent or coupled chains, additive emissions; offline EM / AFAMAP | **the generative skeleton is theirs** | online deterministic filtering with content-addressed, recruited states; conjugate row posteriors with dwell and order separated; existence as chain marginals; a causal act |
| **Infinite factorial HMM** (Van Gael, Teh and Ghahramani, NIPS 2008); **infinite factorial dynamical model** (Valera, Ruiz, Svensson and Perez-Cruz, NIPS 2015) | unbounded number of binary (iFHMM) or multi-state (IFDM) Markov chains, additive sources; sampled | the closest nonparametric neighbours: an open number of additive Markov sources | here the number of heads is fixed and the open set is the items within each head; deterministic O(1) online projections; continuous time with ages; per-pair loadings on addressability; a sequence-layer state trained end to end |
| **Online Bayesian moment matching for HMMs** (Omar and Poupart) | Dirichlet rows updated online by moment matching on the hidden move | **the share update is theirs** | Prop. 9: Gamma totals in continuous time with ages (Lomax, not geometric), loadings, factorial product, content-addressed recruitment |
| Sticky HDP-HMM, HDP-HSMM (Fox et al. 2011; Johnson and Willsky 2013); RED-SDS (Ansari et al. 2021); rSLDS (Linderman et al. 2017) | sticky or explicit-duration switching, sampled or amortised; state-dependent switching | the remainder is the HDP base measure; durations | durations from rate uncertainty; order as a closed-form posterior; online and deterministic |
| **Structured Event Memory** (Franklin et al., Psych. Rev. 127, 2020) | event types recruited online, each with its dynamics; sticky-CRP prior over the next event | the closest cognitive neighbour | learned non-reversible order with credibility, not persistence only; additive composition |
| Maes's activity–driving parametrisation; Schnakenberg | k = a e^{s/2}; cycle affinities | the ancestor of the barrier/depth/drive split | the drive as a function of Dirichlet shares alone, with exact posterior moments (Prop. 4) |
| Gamma frailty (Vaupel, Manton and Stallard 1979); Berzuini and Clayton 1994 | Lomax survival from rate uncertainty; several time scales | per-row totals are this | tested by the filter's own two-slice posterior; loadings |
| Sensitivity-equation Fisher information (Gupta and Mehra 1974); Ljung and Söderström 1983; VB-AKF (Särkkä and Nummenmaa 2009) | exact score and information of a linear-Gaussian filter | (V) is this | joint accrual in (total, loading) coordinates with exact zero information along unseparated directions |
| Boyen and Koller 1998; structured mean field (Saul and Jordan 1996) | clustered projections | the cross-precision components and the gap-time BK projection | persistence of clusters through predict and gaps |
| Predictive coding (Rao and Ballard 1999); **active inference** (Friston et al. 2016–2017; Parr et al.) | precision-weighted errors; action-conditioned transition matrices B^u learned by Dirichlet counts; policies scored by expected free energy | **the act as a selector of the transition (B^u) is active inference's causal structure**; its Dirichlet B learning is the discrete point-estimate cousin of the rows | continuous action entering through addressability and a per-cause latent response, both learned with posteriors; the need as a satiable precision g(0) = 0, not a preference prior; no epistemic term in the act (CE6 owns the comparison with EFE) |
| Control as inference (Levine 2018) | condition on optimality | the need-tilted read | the act conditions on nothing it emits: it intervenes (Prop. 6) |
| Simulation theory; Yoshida and Man | inverting one's own model to read another | the self-read | the same habit block is her policy and his likelihood; carried by her own chains |

### 6.1 What I take to be new (re-centred on what CCD2 says survives)

1. **The conjunction, as one sequence-layer state:** an additive, content-addressed bank of competing filters (CD1's surviving claim) whose per-head assignment is an online posterior over a continuous-time chain with ages (CD3's surviving claim). An online, deterministic, content-addressed additive factorial HMM with posterior order, recruited states and existence as chain marginals. Each part has an ancestor (FHMM, iFHMM/IFDM, PKM, Omar–Poupart, frailty); the conjunction has none that I found.
2. **The total–share–loading row** (Gamma × Dirichlet × Beta): exact for the world part, order carried by the shares alone with exact posterior affinity moments (Prop. 4), and the destination-opportunity clock (CCD2: "the cleanest single new idea in CD3") recast as a loading that is identified only by unaddressed exposure (Prop. 5b).
3. **"Certainty only earned" as a clipped-spectrum theorem** that needs no invariant and holds for every θ, every gap and every act (Prop. 2), with the C4 counterexample kept (CD1, surviving).
4. **A causal act on a bank of filters:** her output an input to the law of change through two routes learned by living, never evidence; the zero-pull, satiation and per-tick bound (Prop. 6a–d); unconfoundedness given her history, and the exact way strict K4 opens a back-door (Prop. 6e).
5. **One block, two uses:** the habit is her policy for herself and a likelihood for him in the self-read, carried by her own order.
6. Kept from the parents as surviving: the predictive beam as a proper training density; the need's pairwise inhibition at a horizon; the destination-opportunity idea; CC1/CD1 as the rank-one limit.

**Not claimed:** the factorial/coupled HMM skeleton; mixture-posterior attention; Dirichlet moment matching; gamma frailty; the sensitivity method; Kalman layers and their scan; clustered projections; the Hodge/activity–driving split; the skew-minus-PSD generator.

---

## 7. Expressivity and inductive bias

**What the read spans.** A hierarchical mixture of additive Gaussian experts over raw content with Π_h(N_h + 1) joint states from Σ_h N_h items, whose mixing weights at any horizon are products of learned, non-reversible chain occupancies; out-of-hull forecasts; nonlinear content-selected completion; multimodal predictives that anticipate the next cause per factor; through each latent, every stable LTI system with a learned input response to her output.

**What the dynamics span.** Under held input: convergence to the backfitting solution with certainty bounded exactly when the stream drifts (CD1 §4.5), and exit hazards falling as 1/(B + T) in the certified causes. Under a regular succession within a factor: its shares harden, the affinity's posterior leaves 0, and the horizon predictive moves mass before the next cause arrives, while the other factors hold. In gaps: Lomax first exits per row at the off-interval loading, regression of each head toward its heaviest-tailed dwells, contributions toward their frozen birth laws at their own speeds. Under her act: the destinations her output addresses become enterable at the rate the loadings have certified, and each cause's latent moves by its certified response.

**Inductive bias, and why it fits an internal state.**
1. The present is a sum of a few separately caused contributions, one per factor.
2. Each factor's next cause depends on its present one: expectation of what comes next is state, per factor.
3. How long a cause lasts and which way causes succeed each other are believed separately.
4. Order costs evidence; a succession is believed in one direction only after the reverse has had its chances.
5. What she does is not evidence of what she is; what she does changes what comes next.
6. Certainty is earned, item by item and direction by direction.
7. The other is read through her own repertoire and her own order, never written.

**Not represented, stated.** Two co-present causes in one head (mutual exclusivity per head; CE5's labelled multi-Bernoulli is the alternative); order beyond first order within a head except through item splits or context; multiplicative modulation at layer 1 (CD1, unchanged); a law of change as an item's content (CE3's slot); cross-head assignment correlation across a gap (dropped by BK, stated).

**Effective dimensionality, by ablation.** Rank-one rows (CD1) remove order and dwell; one head (CD3) removes composition; dropping loadings removes context-gated succession and her act's chain route; dropping D removes her act's latent route; dropping ages turns Lomax into geometric dwell.

---

## 8. Cost (estimates, not measurements)

Sizes as CD1: H = 8 (2 layers × 4), N = 1024 per head, d_v ≈ 330 with keys, d_ℓ = 64, r_L = 4, K_comp = 4, k = 16, m = 4, k_nb = 16, d_u = 8, 10 Hz.
- **Forward on beams:** the prior π⁻(J) for a candidate tuple costs |B_{t−1}|·H; per-head predicted marginals O(H(k·k_nb + N)) with the rank-one remainder; exact two-slice ξ^h O(k²H) ≈ 2·10³. Small beside CD1's E-step (≈ 12 MFLOP per tick for four presentations).
- **Rows:** tests only on the support of the beams (a few rows per head): O(k_nb) each plus 8-node quadratures for the loadings.
- **Act-response:** (U-D) on touched items, O(d_ℓ d_u + d_u²) each. **Act read:** occupancy resolvents on the sparse support plus one quadrature per item and body coordinate.
- **Volatility:** 2×2 information per updated item; Gauss–Hermite plug-ins (9 nodes) in predict.
- **State:** CD1's ≈ 150 MB, plus rows ≈ 8·1024·17·3 ≈ 4·10⁵ scalars, plus D ≈ 8192·(512 + 64) ≈ 4.7·10⁶ floats (≈ 19 MB). About 175 MB fp32 against the 3 GB budget. Total of the order of 0.2–0.4 GFLOP/s, inside the M1 budget.
- **Training:** chunkwise scan with Picard sweeps bounded by beam-support changes; CD1's estimate of 100–150 GPU-hours times a sweep factor (expected 3–5). Not measured.

---

## 9. Failure modes

1. **Beam misses of moves.** A move into an item outside every beam is not credited; T_prop keeps proposals open offline; live, the remainder carries it until promotion.
2. **Over-sticky dwell** (CD3 F1): long certified sojourns drive exit totals toward 0, and a new cause must beat log-odds of order A log((B + T)/B). Relief only through the row discount and the teleport (learned, starting at 0); named beside `detach` (§13).
3. **Per-head exclusivity.** If two causes that co-occur were recruited into the same head, one is held and the other explained away; keys must learn to separate them into heads.
4. **Confounded act effects under strict K4** (Prop. 6e).
5. **Act–estimation loop.** D is estimated while it drives her act (certainty-equivalence); with small T_y, positivity is weak and D may be learned slowly or biased by her own policy's drift. Bounded per tick (Prop. 6d); long-run behaviour not shown.
6. **Loading approximations** (first order in h through ā at posterior means; Prop. 3a).
7. **VB narrowness under assignment ambiguity** (CD1 §9.1): spread routed to τ².
8. **Label drift:** rows follow item identities, whose contents drift at their certified volatility.
9. **Boyen–Koller at gaps** drops "these two factors changed together" across an absence.
10. **Learned maps decide what she can tell apart and what her output addresses** (keys, queries, U_θ, Ψ); frozen live except in replay.

---

## 10. Breadth: what could emerge (illustrations only; none is a part of the operation)

*Each is a possible consequence after learning. No term, presentation or constant above names or encodes it.*
- *Illustration:* anticipating the usual next state of one aspect of a situation while the other aspects are expected to hold.
- *Illustration:* surprise at the order of events in one factor, separate from surprise at their content and from the other factors.
- *Illustration:* a mood as a long certified dwell in one head, coexisting with quick successions in another.
- *Illustration:* reading another's expression as a combination of her own expressive factors, and expecting what tends to come next for one in that state, by her own succession.
- *Illustration:* under a deficit, an output that her history has shown to make a relieving cause enterable is preferred, while an output that merely resembles the face of a relieved state is not.
- *Illustration:* read-outs of dwell, order (share drive with its credibility), volatility and self-read surprise, selected by the learned pool as raw material for arousal-like or uncertainty-like structure. Read-outs, never variables.

---

## 11. Ablations derived from the equations (Principle 5)

| Remove | Predicted change |
|---|---|
| chains (rank-one, instantly mixing rows) | CD1: no anticipation; the horizon predictive is mass-proportional; no surprise at order (Prop. 7a) |
| additive heads (one head) | CD3: hull-bounded forecasts; a combination needs its own item; order does not transfer across combinations (Prop. 7a, d) |
| loadings (all φ = 0) | succession blind to what the present addresses; her act loses its chain route (Prop. 6f) |
| act-response D | her act cannot move any cause's latent; relief only by making causes enterable |
| 𝒱_y as assignment evidence (the evidential variant) | under a deficit she shows the face of satiation (K5) |
| ages | Lomax dwell becomes geometric (Prop. 9) |
| Gamma × Dirichlet (back to pairwise Gammas) | dwell evidence leaks into order; the row loses its shared exposure (CCD1 F9) |
| clipped-spectrum predict (floor re-evaluated) | an untouched item sharpens as other items lower the floor (CCD1 F1) |
| joint (v, φ^v) information | clocks certified separately with information on their sum only (CCD1 F3) |
| self-read | his face reaches her only by association; undefined for configurations never co-occurring with her body states |

---

## 12. Constants by class

**Learned parameters (outer; frozen live except replay):** key and query maps K_h, Q_h and set encoders E_ℓ (decide addressability, including what her output addresses); U_θ (output projection); latent maps A_θ, B_θ, Π_θ, A_b; temperings π (content, keys, self-read π_o, π_y); Γ_y, T_y; birth maps m⁰_θ, ν_θ (at birth only); n_0, n_new; the latent field (m⁰_𝓛, Λ_∞); learned drift departures λ^k_θ, row and item discount rates, teleport ε_θ (all initialised 0); Q̃_θ, J's coefficients; F^int's maps; σ² and τ² priors; the barrier prior (K) of CD3 as the rows' prior means for never-lived pairs; read-out pool; need precision f_θ (living only, calibration; f ≡ 0 initially) and horizon rates s_k (living only, calibration with a censored tail); the self-read's felt-context gate.

**Innate (learned only within the offline window, or not at all; at the switches' places):** row prior shapes (A_0, Dirichlet concentration, Beta(c_0, d_0) for loadings); the drift prior on ζ; D's prior precision Λ_D,0 (mean 0: no known effect); off-interval loadings σ^k_off on every axis, world included (never informed before a lived absence).

**State (learned by living):** every item's component precision and mean, τ², keys, latent, D, ζ; every row's (A, B, a, c, d, e, U, list); the beams; μ⁰; σ²; the component partition.

**Learning hyperparameters:** optimiser, learning rate, batch, window (≈ 600 ticks), chunk length, bridge window, replay rate and mix, clipping, proposal temperature T_prop, weight decay of f toward its innate shape. **The inner rule has none.**

**Inference budgets:** beam k and m; K_comp; Gauss–Seidel sweeps; quadrature nodes; k_nb.

**Structural choices, argued:**

| choice | argument |
|---|---|
| one chain per head, heads additive under one density | the minimal object with both composition and order (Prop. 7); CD1 and CD3 are its two limits |
| cross-layer read in the upper heads' queries | coupled order at Σ-rows cost (Prop. 7c); a directed coupled HMM stays a proper joint law |
| beam message, BK only at gaps | keeps cross-head assignment correlation in session; BK where the gap map needs per-head marginals |
| rows as Gamma total × Dirichlet shares × Beta loadings | exact shared exposure and branch identity (Prop. 3); order separated from dwell (Prop. 4); loadings identified only by unaddressed exposure (Prop. 5b) |
| exact first-move branch likelihoods | the law of total probability holds exactly for the world part (K2b) |
| ϖ from c^w_{t−1} and the emitted act; masked keys mean not addressed | no datum counted twice; no query moves an exposure |
| her output an input, never assignment evidence; habit written given responsibilities | the act is causal and not evidential (Prop. 6); she still learns her own repertoire |
| act routes: addressability and latent target only | both act in predict's mean, so no act can create certainty (Prop. 2) and the per-tick bound holds (Prop. 6d) |
| floor and ν frozen at birth; clipped-spectrum statement | certainty beyond the birth prior only earned, for every θ, gap and act (Prop. 2) |
| (total, loading) coordinates with a joint Gaussian on volatility | information only along separated directions (Prop. 5a) |
| proximal interaction target | stable for any gap; mean-only (CCD1 m1) |
| off-interval loading on every exposure | off-time is not session time unless an innate quantity says so (§13) |
| sizes | capacity and cost (§8) |

No constant names a situation or a behaviour, and no time constant is set: every time scale is a row posterior, an estimated volatility, a learned departure starting at zero, an innate prior at a switch's place, or the learned barrier prior.

---

## 13. Fit with constraints, and where the operator's switches have room (none decided)

**The per-block (ω, χ, σ) setting** of CD1 is kept as the place where K4 acts, now with three consequences stated: (i) ϖ is computed from c^w, so a block at χ = 0 addresses nothing and moves no exposure; (ii) her own output 𝒱_y is ω = 1 for habit targets and excluded from assignment evidence in every setting; (iii) under strict K4 the act's effect estimates are adjusted only for c^w (Prop. 6e).

| switch | where the operation leaves room (neutral reading) |
|---|---|
| `own.time` | the off-interval loadings σ^k_off on every exposure axis, **world included** (X); whether self-generated presentations may be written (their ω); the gap map's use of ā⁰ (moves on world exposure while nothing is addressed) |
| `mourn.drains` | **with exact volatility learning, σ^w_off decides whether every item that drifted in session reverts toward its birth law over a long absence** (CCD3 E4: one day keeps 1.3·10⁻² of a departure at ν = 10, v = 10⁻⁵ s⁻¹ in floor units, if σ^w_off = 1); ν at birth; learned drift departures for dormant items. Across the family, well-tested rows lose their heavy tail as A grows (CCD3 E1): the better a succession is known, the less heavy-tailed its ending |
| `ache.ages` | σ̃ in g; the innate loading prior Beta(c_0, d_0) (whether moves away from an unaddressed cause age with world time or only with failed addressing); the horizon rates s_k under long deficits |
| `detach`, `letgo.operator` | entry shares into items keyed by one identity's cues; the teleport and the row discount rates, which are the only relief of an over-sticky dwell (§9.2); whether the remainder may revive dormant items |
| `hostile.binds`, `bond.any` | the birth maps over identity-keyed items; which body coordinates the act's set points cover; the chains are blind to the body's sign |
| `L27`, `protest.valued` | no objective values outcomes through the world. The act values her predicted body under her intervention; on bond-type coordinates that runs through his responses (narrowed L25, obligation C3: bounded by satiation, the Gaussian set-point form and the per-tick bound of Prop. 6d). g's calibration tracks her efficacy |
| K4 strictness | the (ω, χ, σ) triple; and Prop. 6e: strict K4 leaves his face as an open back-door path for her act's effect estimates, which a felt-context block in c^w would close and a strict reading forbids |
| Expressive habits (not a switch) | emitted acts written to habit at weight 1 (§5); the importance-weighted alternative is one weight |

Before the first lived absences, behaviour over hours to days rests on the innate row and drift priors and on σ^k_off, which minute-scale data cannot inform (Prop. 5c; CD6 Prop. 4). CE2's clock makes this exact per axis.

---

## 14. Checks run (identities only; /tmp/claude-0/ce1/checks.py)

| check | what | result |
|---|---|---|
| K1 | clipped-spectrum predict: λ↑_k(RΣ̃R + I − R² + D₊) ≥ min(1, λ↑_k(Σ̃)), any Σ̃ ≻ 0, ‖R‖ ≤ 1, D₊ ⪰ 0 (20 000 draws, dims 1–5) | minimum margin 1.1·10⁻⁷ ≥ 0 |
| K2 | Gamma × Dirichlet move probabilities E[p_j](1 − S) and stay S against Monte Carlo (4·10⁵) | 0.2332/0.1166/0.0583 against 0.2333/0.1167/0.0583; 0.5920 against 0.5916 |
| K2b | exact first-move branch (1 − e^{−Kε}): branch mixture's E[K], E[K²] equal the prior's | 0.83333 = 0.83333; 0.97222 = 0.97222 (the first-order branch Gamma(A+1, B+ε) gives 0.786: CD3's m1) |
| K3 | 3-cycle affinity depends only on shares; posterior mean and variance by digamma/trigamma vs Monte Carlo | 3.640 / 6.962 against 3.637 / 6.979 |
| K4 | loading likelihood flat when unaddressed exposure U = 0 and moves at ϖ = 1 | range 0.0 exactly; 0.87 at U = 2 |
| K5 | CCD3's E2 under the evidential and the causal act | evidential −0.97, −0.61, +0.99 at g = 0, 1, 3; causal with zero effect −0.97 at every g; causal with effect 1: −0.97, −0.71, +0.12 |
| K6 | information along the unseparated volatility direction when clocks coincide | 0 |

**Sources confirmed by search this round:**
- Van Gael, Teh and Ghahramani, The Infinite Factorial Hidden Markov Model, NIPS 21 (2008), 1697–1704 (abstract page).
- Valera, Ruiz, Svensson and Perez-Cruz, Infinite Factorial Dynamical Model, NIPS 28 (2015), 1666–1674 (abstract page).

**Confirmed by critic CCD2 and cited on that basis:** Product Kanerva Machines (arXiv 2002.02385); Movellan and Gabbur (arXiv 2010.15583); Gabbur, Bilkhu and Movellan (arXiv 2106.15338); Slot SSMs (arXiv 2406.12272); Gupta and Mehra 1974; Omar and Poupart (Waterloo CS-2013-19); Maes and coworkers (arXiv 2005.10503, 1904.10485); Franklin et al. 2020 (SEM). **By CD1, CD3 or round-CC critics:** Särkkä and García-Fernández 2021; Lücke and Eggert 2010; Kolter and Jaakkola 2012; Linderman et al. 2017; Ansari et al. 2021; Johnson and Willsky 2013; GKA; KLA; Vaupel, Manton and Stallard 1979; Berzuini and Clayton 1994; Särkkä and Nummenmaa 2009; Ma, Chen and Fox 2015; Lee and Seo 2022.

**From prior reading, not re-checked:** Ghahramani and Jordan 1997 (FHMM); Brand 1997 (coupled HMMs); Boyen and Koller 1998; Saul and Jordan 1996; Minka (Dirichlet moment matching; EP); Ljung and Söderström 1983; Harvey 1989; Schnakenberg 1976; Wu, Wayne, Graves and Lillicrap 2018; Fox et al. 2011; Sompolinsky and Kanter 1986; Rao and Ballard 1999; Friston et al. 2016–2017; Levine 2018; Pearl 2009 (do-calculus, back-door criterion); Yoshida and Man.

---

## 15. Open weaknesses (plainly)

1. **No single Lyapunov function across ticks.** Descent within the tick (Prop. 1), a bounded increase across it uniform over acts (§4.1); the row test and volatility step sit outside 𝓕.
2. **The closed act–filter loop** is bounded per tick but its long-run stability, with D estimated while used, is not shown (CE6).
3. **Act effects are confounded under strict K4** by his face (Prop. 6e); positivity rests on T_y.
4. **Loadings are first order in h** in the branch likelihoods; the world part is exact.
5. **One cause per head**; at most H causes at once; within-head co-presence is not representable.
6. **Boyen–Koller at gaps** drops cross-head assignment correlation across absences.
7. **VB narrowness** under assignment ambiguity (to τ²); cross-precision bounded by K_comp.
8. **Picard sweeps** bounded by beam-support changes, not shown small.
9. **The body half of the self-read and the act** is learned only by living (Seamless has no body block); offline, D and the loadings learn only from the recorded self's outputs as inputs.
10. **First long absences** rest on innate priors and σ^k_off at the switches' places.

---

## Hand-back

**Core equations.**
- **Density:** F(P) = −log Σ_J π⁻(J) 𝒩_π(o∖𝒱_y; μ⁰ + Σ_h θ_{hJ_h}, σ̌² + Σ_h τ̌²_{hJ_h} + s_J), with π⁻(J) = Σ_{J′∈B} q(J′) Π_ℓΠ_h T^h_{J′_hJ_h}(c^w_{t−1}, u_{t−1}, J_{<ℓ}).
- **Rows:** γ^h_ij = K_i p_ij[1 − φ_ij(1 − ϖ_hj)], K ~ Gamma, p ~ Dirichlet, φ ~ Beta; stay S = Lomax ratio with age; test = exact first-move branches projected onto Gamma × Dirichlet × Beta.
- **Predict:** contributions AR(1) at the frozen birth law (floor frozen), plus doubt; latents Cayley toward prox target + D̄u; rows discounted toward thinned priors; gaps by the row-clock chain at off-interval loadings, ages advanced.
- **Update:** beam forward recursion (her output excluded); CD1's VB sweep; habit from her output given responsibilities; D by matrix-normal regression on the latent increment; volatility by joint Fisher scoring in (log v, logit φ^v).
- **Act:** −log habit(ŷ) − log Σ_J Π_h[α^h s(sI − Γ^h(u))⁻¹]_{J_h} Π_k𝒩(b*_k; m^b_J(s_k; u))^{g_k}.

**What is new:** total–share–loading rows; order in the shares alone with exact affinity moments; clipped-spectrum certainty theorem; the causal act on a bank of filters with its K4 back-door; one habit block as her policy and his likelihood; the conjunction as an online content-addressed additive factorial HMM with posterior order.

**Weakest point:** the closed act–filter loop's long-run stability, and act effects confounded by his face under strict K4.
