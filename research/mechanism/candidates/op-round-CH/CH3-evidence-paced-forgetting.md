# CH3: Evidence-paced forgetting. Stability of the joined host where it is true: boundedness always; forgetting paced by what she can observe, per head, in a metric that sees evidence; every projection's error counted; learning drift and the drawn act inside one gain matrix

Designer CH3, round CH (deepening), 2026-12-14. Slot (00-brief.md, CH3 row): *stability where it is true. Boundedness for the filter actually run; forgetting per head in a layered weighted metric with per-head floors; error from discarded beam mass counted; forgetting tied to what she can observe, not to floors (so the rates mean something); learning drift included; Boyen–Koller and network-contraction templates cited and the claims narrowed to what is new.* Parents: CG1 (Theorem R), CG4 (Theorem S′), CG5 (Props 2–3), CG6 (Prop. T3).

**Binding sources read.** Round CH's 00-brief.md; problem-core-operation.md; brief.md (Goal, Long-term goal, Principles); the summary, Report 83 and the open-questions list in report.md; CG1 §0–§5 (Theorem R in full), CG4 §0, §3–§6 (Theorem S′), CG5 §1–§4 (Props 1–3), CG6 §1–§4 (Prop. T3); critic-CCG1.md (§1–§3, §4, §6–§10), critic-CCG2.md (§1–§2, §5–§7, §11–§12), critic-CCG3.md (stability-relevant objections: CG3 m3, CG4 S2, §8.5, §12–§13).

**Read in the original this round.**
- Boyen and Koller, *Tractable inference for complex stochastic processes*, UAI 1998, pp. 33–40 (full text read): Definition 3 (minimal mixing rate γ_Q), Theorem 3 (D[φ′‖ψ′] ≤ (1 − γ_Q)D[φ‖ψ]), Fact 1 (conditioning does not increase relative entropy *in expectation* over the response), Theorems 4–5 (independent and weakly interacting subprocesses: rate γ for independent ones, γ* = (γ/r)^q with r inputs and q outputs per subprocess, and only the *approximate* belief state needs to be factored), Theorem 6 (E[D(σ‖σ̃)] ≤ ε/γ, in expectation over response sequences under the process).
- Rebeschini and van Handel, *Can local particle filters beat the curse of dimensionality?*, Ann. Appl. Probab. 25 (2015), arXiv 1301.6585 (read §1–§3.3 and Corollary 4.7): the Dobrushin comparison theorem as their Theorem 3.1 (C_ij, b_j, max_i Σ_j C_ij < 1, ‖ρ − ρ̃‖_J ≤ Σ_{i∈J}Σ_j D_ij b_j, D = Σ_n Cⁿ); its application to the **space–time smoothing measure** rather than the filter; local filter stability uniform in dimension (Corollary 4.7: ‖π^μ_n − π^ν_n‖_J ≤ 4 card J γ^{n/2r}, γ = 6Δ²(1 − ε^{2Δ}) < 1, under ε ≤ p^v ≤ ε⁻¹ with ε > ε₀ = 1 − (1/6Δ²)^{1/2Δ}); Remark 2.2 (a threshold on ε is essential: phase transition).
- van Handel, *Observability and nonlinear filtering*, PTRF 145 (2009), arXiv 0708.3412, and *Uniform observability of hidden Markov models and filter stability for unstable signals*, Ann. Appl. Probab. 19 (2009), arXiv 0804.2885: abstracts and records only. Observability (distinct initial laws give distinct observation laws) implies the filter forgets its start, without mixing and without rates; for finite state spaces a detectability condition is necessary and sufficient; uniform observability gives stability for non-ergodic signals and contains Kalman–Bucy stability.
- Russo, di Bernardo and Sontag, *A contraction approach to the hierarchical analysis and design of networked systems*, IEEE TAC 58(5):1328–1331 (2013): record and abstract only (contraction of a reduced matrix of subsystem rates and couplings, with contractivity estimates of the components, makes the network contract). The theorem's matrix-measure form is from prior reading.
- From prior reading, not re-read: Birkhoff 1957; Bushell 1973; Dobrushin 1956 (ergodicity coefficient); Georgii, *Gibbs Measures* (Thm 8.20); Del Moral and Guionnet 2001; Cappé, Moulines and Rydén 2005 (Ch. 4, forgetting via the backward-conditioned kernel); Douc, Fort, Moulines and Priouret 2009 (forgetting with local Doeblin sets); Chigansky and Liptser 2004 (finite-state filter stability without mixing); Le Gland and Oudjane 2004; Atar and Zeitouni 1997; Deyst and Price 1968; Anderson and Moore 1981 (detectability and stabilizability of time-varying discrete linear systems); Jazwinski 1970 (Ch. 7); Šiljak 1978; Borkar 1997, 2008; Kulhavý 1987.

**No validation was run.** No simulation of behaviour, no scripted partner, no gate, no benchmark. Six short checks of inequalities and identities (E1–E6, §13) are in /tmp/claude-0/ch3/checks.py.

**Independence.** I read no other round-CH design.

---

## 0. The operation in one paragraph, and what this design adds

**The operation is the joined host** that round CG's critics agreed on (Report 83, "Strongest line"): CG1's bank of heads, each item with a content contribution and a two-input law (her command u and his displayed output v on her own actuator coordinates, both lived regressors from a zero-mean prior); CF6's continuous-time rows (Gamma totals, Dirichlet shares, Beta loadings, lived log-linear command modulation) on CE2's clock, with a teleport floor; the run message as a joint beam with CG1's floored residual; CG5's guarded merge in every Gaussian part; CG6's diagram (her box, her read of him M, her read of his read of her N) on one copied parameter wire; the act drawn from her habit tilted by her need cost. One tick is

  S_{t+1} = Π_t ∘ 𝒰_{o_{t+1}} ∘ 𝒫^{u_t, v_t}_{Δ_t}(S_t),  u_t ~ p*_t ∝ π_hab(· | S_t) e^{−𝒥_t},  θ_{t+1} = 𝔏_{λ_d}(θ_t; S_t, S_{t+1}),   (O)

with 𝒫 the predict (rows, laws, clock), 𝒰 the Bayes update on world-caused coordinates, Π_t the **projection** (beam selection, floor top-up, guarded merge, contraction clipping (M_h)), and 𝔏_{λ_d} the conjugate learning step with power discount λ_d per block (Kulhavý). This design changes the operation in four small places, each forced by a theorem below:

1. **Per-head floors in a layered order.** Each head h has its own innate teleport floor ε_h⁰ (learning may raise ε_h, never lower it), and heads are listed in a fixed order ≺ in which the joint sweep and the beam's proposals run (§1.2). Floors are now **priors on dwell**, not the pace of forgetting.
2. **The projection is one named step with a ledger.** Π_t records, per tick, the message mass it moved (m_t: beam discards plus the floor top-up) and the Kalman-norm displacement of every merge and clip (g_t). These are reads, never inputs to anything.
3. **Level 2's correction runs with a gain fixed per epoch** (CCG1 S1 on CG6's repair), so the tower's update is affine with a common gain between copies.
4. **Every learned block forgets at a stated discount λ_d** (CF4's power discount, already in the line, now named as the learning-drift rate in the theorems).

Everything else is the host as CG1, CG5 and CG6 wrote it.

**What this design adds is a stability account that is true for (O) as run.** Five results:
- **Lemma 0 (diagnosis).** Every forgetting rate in round CG was a Birkhoff factor in Hilbert's metric. Birkhoff's coefficient is invariant under the diagonal scalings that Bayes's rule applies, so **no Birkhoff-based rate can ever credit evidence**; it can only credit floors. That is why every rate came out at ≈ 1 − 10⁻⁴⁰.
- **Theorem E (evidence-paced forgetting of which cause holds).** For the exact filter of the host's own model, the joint message forgets its start in total variation at the product of the Dobrushin coefficients of the **backward-conditioned kernels**. Per tick and per head this coefficient is at most 1/(1 + ε_hβ^h_{j*}·Λ^h_t), where Λ^h_t is the smoothed likelihood ratio by which the evidence singles out one item of head h. The floor appears only as prior odds that evidence must overcome; forgetting time is counted in nats of separating evidence. Across heads the joint coefficient is at most 1 − Π_h(1 − δ_h) ≤ Σ_h δ_h, not a product of floors, and with explaining-away couplings it is a layered (triangular) vector small gain.
- **Theorem G (observation-paced forgetting of what a cause contains).** In each Gaussian part the Kalman update is a strict contraction of the filter's own error energy, V⁺ = zᵀ(I + S_t)⁻¹z, where S_t is the whitened signal-to-noise matrix. Forgetting is set by the observability of the window, not by the process-noise floor; CG5's Prop. 2 bound is kept for boundedness.
- **Theorem P (every projection's error counted).** The run's distance from the exact filter is bounded by the discarded mass and merge displacements, each weighted by how much the future favoured what was discarded and damped by Theorem E's and G's products. This is Boyen and Koller's Theorem 6, pathwise, in total variation, with the floor making the weights finite. In expectation under her own model, a discard's weight is at most 2.
- **Theorem J (joint: assignment, content, learning, act).** One time-varying nonnegative gain matrix couples Theorems E and G, the parameters (learning drift at discount λ_d) and the drawn act (per head, only heads her command moves). Learning drift adds a slow mode at rate λ_d and is harmless iff (1 − δ_t) > L_θ·L_S, **independently of the learning rate**. Where evidence separates causes, two copies with different starts cannot learn their way to different interpretations; where it does not, CG1 R3's multistability is the content.

Boundedness (CG1 R1, CG5 Prop. 2) holds unconditionally and is kept as it was.

---

## 0.1 Objection ledger (every serious stability objection raised against CG1, CG4, CG5 and CG6, and the related ones against CG3)

| Critic, objection | Answer here | Where |
|---|---|---|
| **CCG1 Y2 / CG1 S2:** R2(a)'s beam term δ̄/(1 − τ_joint) exceeds the message's diameter, since 1 − τ_joint ≈ 4·10⁻⁴⁶; R2(c) is proved for a mean-field message the line does not run; (SG), (Eff) and R5's hull inherit c_run ≈ 0 | **Diagnosed** (Lemma 0: the Hilbert metric is blind to evidence). **Replaced** by Theorem E in total variation on the **joint** beam (no mean field): per-head coefficients from the backward-conditioned kernel, joint coefficient ≤ Σ_hδ_h, beam error counted by discarded mass (Theorem P). (SG), (Eff) and R5 are restated with these coefficients (Theorem J, §6.4) | §2, §3, §5, §6 |
| **CCG1 Y2 repairs 1–5** (per-head floors in a weighted max-metric; layered Γ; discarded mass; observability-based stability; boundedness plus local stability otherwise) | All five adopted: 1 (§1.2, §3.4), 2 (the order ≺ makes in-tick couplings triangular, §3.4), 3 (Theorem P), 4 (Theorems E and G are quantitative, pathwise, conditional forms of observability-based stability, §3.6), 5 (§6.5 and §8) | §1–§8 |
| **CCG1 S2 on CG4:** Theorem S′(a) needs causes to agree on transport to ~10⁻⁵; across heads it uses mean field | **Restated** (§7.2): blocks contract given the bank's path at 1/α_b per event (true as CG4 wrote it); the bank forgets by Theorem E, with the blocks' predictive likelihoods counted as evidence; Lemma 4's bottom-up gain enters as a coupling against 1 − δ_t, which is O(1) wherever evidence separates causes, not 10⁻⁶ | §7.2 |
| **CCG1 S1 on CG5:** Prop. 3 is not shown for the mixture filter run (data-dependent merge decisions, merge weights from the message, pruning resets) | **Run-to-exact, not run-to-run.** Merges, pruning and the floor are projections whose displacement is logged (g_t, m_t); the exact pathwise Gaussian-sum filter forgets by Theorems E and G; the run is compared with it by Theorem P. Two copies need not agree on merge decisions. Prop. 2 (boundedness) is untouched | §5, §7.3 |
| **CCG1 S1 on CG6:** Prop. T3 omits level 2's measurement update and mixes metrics; its diagonal τ̄₀ is ≈ 1 − 10⁻⁴⁰ | Level 2 in its own Kalman norm with a fixed-gain correction per epoch (§1.3); the update's entries C₂₁, C₂₂ derived (§7.1); level 0's diagonal is Theorem E's evidence-paced per-head coefficient | §7.1 |
| **CCG1 S2 on CG3:** its 3.6 h is the per-head rate for product-form differences, not the joint message's | Theorem E(c): with product kernels and factorising evidence, the per-head rate is a theorem **about head marginals** (exact), and the joint TV coefficient is ≤ Σ_hδ_h. 3.6 h is the **silent** (evidence-free) per-head time at ε = 10⁻³; with evidence, the time is log(1/(ε_hβ_h))/κ_h ticks (§3.5) | §3.4–§3.5 |
| **CCG1 m1 on CG1:** IMM mixing needs CG5's guard | Adopted everywhere (§1.1); CG5 Prop. 2 is the boundedness theorem for every Gaussian part | §1.1, §4.1 |
| **CCG2 S1 on CG1, S2 on CG4, finding 3:** the template is Boyen–Koller plus network contraction (Russo–di Bernardo–Sontag; Šiljak); narrow the claims | Cited in the original (BK read in full). Claims narrowed in §9: the forgetting-via-conditioned-kernel route is Cappé–Moulines–Rydén / Del Moral–Guionnet; the Dobrushin comparison is Dobrushin's; the vector small gain is RdBS/Šiljak/Dashkovskiy. **What is new** is listed in §9.2 and is small | §9 |
| **CCG2 §11 (CH5 slot: "include the learning drift")** | Theorem J: parameters as a slow coordinate with discount λ_d; the step-size-free condition (1 − δ_t) > L_θL_S (E4) | §6.2 |
| **CCG3 CG3 m3, §8.5 (long-lived affect is memory, not state; slow state only in CG4)** | Stated exactly: in silence a head's state lasts as long as its floor allows; with evidence it lasts until the evidence separates. Which heads may hold long memory is now a consequence: low floor **and** rarely separated (§3.5, §8). CG4's slow blocks keep their per-event rate (CH4's slot makes them learnable) | §3.5, §7.2 |
| **CCG3 on CG1's floor at `detach`/`letgo.operator`** | The floor no longer paces forgetting where evidence exists. It sets forgetting only in stretches with no separating evidence, which is exactly where those switches' places are; nothing is decided (§12) | §3.5, §12 |

**Minor objections touching stability.** CCG1 m3 on CG5 (the missing factor 2 in Prop. 3(a)'s diameter) is corrected where Birkhoff is still used (§2). CCG1 m2 on CG6 (c_H = 2/log 3 loose) is replaced by ‖a − a′‖₁ ≤ 2tanh(d_H/4) where a Hilbert distance must be turned into TV (§7.1). CCG1 m3 on CG6 (T2(b)'s ISS for an EKF) is the fixed-gain correction of §1.3. CCG1 m6 on CG1 (L_TV includes the habit's dependence on the floored message) is stated in §6.3.

---

## 1. Objects (only what the theorems need)

### 1.1 The host, as run
- **Heads** h = 1..H, each with items j ∈ {0, …, N_h} (0 the null item), a base law β^h (full support) and a per-head kernel P^h_t(i, j | u_t, v_t, κ_t) on CE2's clock, with teleport (1 − ε_h)K^h + ε_h 𝟙β^{hᵀ}.
- **Joint tuple** J = (J_1, …, J_H). Joint predict kernel P_t = ⊗_h P^h_t when the heads' rows do not read each other; with CF6's query couplings, head h's row reads the predicted marginals of heads earlier in ≺ (layer coupling E_ℓ), so P_t is a **lower-triangular product** (§1.2).
- **Emission** of the observation o_t given J and the Gaussian parts: g_t(J) = 𝒩(o_t; Σ_h H_{hJ_h}μ_{hJ_h} + c, S_{t,J}). It does not factorise across heads when heads explain the same coordinates (explaining away). Write log g_t(J) = Σ_h log g^h_t(J_h) + φ_t(J), with φ_t the interaction part, and define the **explaining-away gain** L_{hh′} = sup_t sup osc_{J_h} [φ_t(J_h, J_{h′}, ·) − φ_t(J_h, J′_{h′}, ·)] over J_{h′}, J′_{h′} (CG1's L_{hh′}, now on the joint beam).
- **Gaussian parts:** per tuple component, mean and covariance of each item's dynamic part and content; CG5's predict, Kalman update, and **guarded merge** (merge only if the weighted spread is ≤ s̄, matrix-fractional non-expansive).
- **Message:** CG1's floored beam q_t = Σ_{J∈B_t} q_t(J)δ_J + r_t β_{∖B_t}, r_t ≥ ε_b‖q_t‖.
- **Learned blocks θ:** laws (MNIW), rows (conjugate), habit; each with power discount λ_d ∈ [λ_d⁰, 1) (§1.4).
- **The act:** u_t ~ p*_t, TV-Lipschitz in the state (CG1 R4).

### 1.2 Per-head floors and the order ≺
Each head carries its own floor ε_h⁰ > 0, innate, which learning may raise and never lower (CG1's rule, per head). The heads are ordered ≺ once at birth (structural): a head reads, through its query, only the marginals of heads before it in ≺ and its own past. The joint sweep updates heads in ≺ order. This gives the **layered** structure CCG1 Y2(2) asked for: within a tick, every coupling from a head's predict to another head's predict points down the order. Explaining away through shared emission coordinates (φ) remains two-way; it is the only within-tick coupling that is not triangular, and it is bounded by L_{hh′}.

*Why a fixed order and not a learned graph.* A learned order would make the coupling structure depend on data, and the stability statement would have to hold for every order the learning could reach; with an order fixed at birth, the triangular part is guaranteed and only the explaining-away part needs a small gain. The cost is that a lower head cannot shape a higher head's predict; it still informs it by explaining away in the update. This is a structural choice (§10).

### 1.3 Level 2's correction with a gain fixed per epoch
CG6's level 2 (his read of her) carries log-odds η with the law η_{t+1} = (1 − a_N)η_t + a_Nη₀ + κ_Nπ_tℓ̃(u_t) + ω_t and is corrected through M's query dependence on softmax(η). Here the correction is

  η̂⁺ = η̂⁻ + K_e(y_t − h(η̂⁻)),   K_e = P_eH_eᵀ(H_eP_eH_eᵀ + R)⁻¹,

with P_e, H_e computed once per epoch e at the epoch's linearisation point (CCG1's alternative repair). Between epochs the update is affine with a common gain in both copies; the linearisation error enters as a bounded input (§7.1).

### 1.4 Learning, with drift made explicit
Every conjugate block θ_b has natural-parameter update θ_b ← (1 − λ_d)θ_b + λ_dθ_b⁰ + w_t T_b(S_t, S_{t+1}) (power discount toward its innate start, plus the statistic written this tick). Its mean is a precision-weighted average whose own-argument contraction per tick is η_{b,t} = (written precision this tick + λ_d·prior precision)/(total precision) ∈ (0, 1]. With λ_d > 0, η_{b,t} ≥ η_b⁰ > 0 at stationarity; with λ_d = 0, η_{b,t} ~ 1/n (no forgetting of what was learned). The projections (M_h) and CG4's (B) are applied to the means after each write (non-expansive: projections onto convex sets).

---

## 2. Lemma 0: why every rate in round CG was minute

**Lemma 0.** For positive diagonal D₁, D₂ and a positive kernel P, the projective diameter satisfies Δ(D₁PD₂) = Δ(P). Hence Birkhoff's coefficient τ(D₁PD₂) = τ(P): the conditioned kernel R_t(x, ·) ∝ P(x, ·)w_t(·) has the same Birkhoff coefficient as P for every likelihood w_t.

*Proof.* Δ(P) = max log[P_{ik}P_{jl}/(P_{jk}P_{il})]; diagonal factors cancel in the cross-ratio. ∎

**Consequence.** Any bound built from Birkhoff factors of predict steps and the isometry of Bayes updates is evidence-independent by construction. It can only report the floors, and with H heads it reports the product of the floors (CG1's (L-d): Δ(⊗P_h) = Σ_hΔ_h). The rates in CG1 R2, CG3 Prop. 6, CG4 S′, CG5 Prop. 3 and CG6 T3 were all of this kind. That is not a defect of those proofs: Birkhoff's bound is exact for the worst observation sequence, and the worst observation sequence is the one that separates nothing. It is the wrong statement for "she forgets what she can see past". The Hilbert metric is kept for one job only: it makes Theorem P's reweighting step an isometry (§5).

(Correction carried over, CCG1 m3 on CG5: for P = (1 − ε)K + ε𝟙βᵀ, Δ(P) ≤ 2 log[(1 − ε + εβ_max)/(εβ_min)], and τ ≤ 1/(1 + 2εβ_min) as CG1's (L-b) has it.)

---

## 3. Theorem E: forgetting which cause holds, paced by evidence

### 3.1 The backward-conditioned chain (standard)
Fix an observation sequence o_{1:n} and inputs u, v. Let β_n ≡ 1 and β_{t−1}(x) = Σ_y P_t(x, y)g_t(y)β_t(y) (backward likelihoods of the future). Then for any start law μ, the filter at n is the time-n law of the Markov chain with initial law μ̃(x) ∝ μ(x)β_0(x) and kernels

  R_t(x, y) = P_t(x, y)g_t(y)β_t(y) / β_{t−1}(x).   (CK)

The kernels R_t depend on the model and the observations, **not on μ**. (Cappé, Moulines and Rydén 2005, Ch. 4; Del Moral and Guionnet 2001.) Hence, with Dobrushin's coefficient δ(R) = max_{x,x′} TV(R(x, ·), R(x′, ·)),

  TV(π^μ_n, π^ν_n) ≤ [Π_{t=1}^n δ(R_t)]·TV(μ̃, ν̃) ≤ [Π_t δ(R_t)]·tanh(d_H(μ, ν)/4),   (E0)

the last step by Lemma 0 (reweighting by β_0 is a Hilbert isometry) and CG1's (L-a).

### 3.2 Lemma E1: the coefficient of a floored, evidence-weighted row
Let w_t(y) = g_t(y)β_t(y), j* = argmax w_t, Λ_t = w_t(j*)/max_{y≠j*}w_t(y) (the smoothed odds by which the evidence singles out one state), and p*_t = min_x P_t(x, j*). Then

  δ(R_t) ≤ 1/(1 + p*_tΛ_t),  and with the floor, p*_t ≥ εβ_{j*}.   (E1)

*Proof.* R_t(x, ·) is the row P_t(x, ·) reweighted by w_t. Its mass at j* is ≥ p_xw* / (p_xw* + (1 − p_x)w₂) with p_x = P_t(x, j*) ≥ p*, w* = w_t(j*), w₂ the second largest; so R_t(x, j*) ≥ 1/(1 + (1 − p*)/(p*Λ)) ≥ p*Λ/(1 + p*Λ). Two rows overlap at least in min_x R_t(x, j*), so TV ≤ 1 − min_x R_t(x, j*) ≤ 1/(1 + p*Λ). ∎

E1 (§13): over 3000 random floored sticky kernels and random evidence, the exact δ(R_t) never exceeds (E1); worst ratio 0.9999, so (E1) is attained.

**Reading.** Without evidence (Λ = 1) the coefficient is the floor's, 1/(1 + εβ), the same order as Birkhoff's. With evidence, the floor is only the **prior odds** εβ_{j*} that the evidence's odds Λ_t must beat. Per tick, δ(R_t) ≤ ½ as soon as log Λ_t ≥ log(1/(εβ_{j*})). At ε = 10⁻³ and β = 1/512 that is 13.1 nats of separating evidence, accumulated over the cause's remaining dwell because β_t carries the future.

E2 (§13), a check of (E0) on one six-state sticky chain (ε = 10⁻³) over 60 ticks: the two exact filters differ in TV by 0, 2.8·10⁻¹⁰ and 2.0·10⁻² at observation noise r = 0.1, 1, 10, while the floor-only Birkhoff bound is 0.98 in all three. The exact product Π δ(R_t) (6·10⁻¹³⁹, 1.3·10⁻⁸, 0.58) bounds the observed TV each time; (E1)'s single-state form is looser (6·10⁻⁸⁵, 0.16, 0.93) but always informative where evidence exists.

### 3.3 Across heads: products, not products of floors
**(E-a) Product kernels and factorising evidence.** If P_t = ⊗_hP^h_t and g_tβ_t = Π_hw^h_t (no explaining away), then R_t = ⊗_hR^h_t, and

  δ(R_t) ≤ 1 − Π_h(1 − δ(R^h_t)) ≤ Σ_hδ(R^h_t)   (E-prod)

(couple each head separately; E6 checks the first inequality, worst ratio 1.0000). The head-h marginal of the filter evolves by R^h alone, so **TV of head h's marginal contracts at Π_tδ(R^h_t), exactly**. This is Boyen–Koller's Theorem 4 (independent subprocesses contract at min γ_l) in total variation and pathwise, with the evidence included.

**(E-b) The floor's product disappears.** CG1's (L-d) made the joint Birkhoff diameter the **sum** of per-head diameters, hence the product of floors. In TV the joint coefficient is the **sum** of per-head coefficients, each of which carries its own floor against its own evidence.

### 3.4 With explaining away and the order ≺: a layered vector small gain
Couple two copies of the conditioned chain head by head in ≺ order: draw head h's next state from its conditional given the heads before it (already drawn) and the previous joint state. Let x_h(t) = P(coupled copies disagree on head h at t). Then

  x_h(t) ≤ δ^h_t x_h(t − 1) + Σ_{h′≺h} c^{in}_{hh′,t} x_{h′}(t) + Σ_{h′≠h} c^{prev}_{hh′,t} x_{h′}(t − 1),   (E-vec)

where:
- δ^h_t is the coefficient (E1) of head h's own conditioned row, with evidence odds Λ^h_t taken at the interaction's least favourable value: Λ^h_t·e^{−Σ_{h′}L_{hh′}};
- c^{in}_{hh′,t} ≤ 2tanh(L_{hh′}/4): head h′'s already-drawn next state changes head h's row only through the interaction φ (a reweighting of oscillation at most L_{hh′}), plus the change of the mixing weights over the heads not yet drawn (the factor 2);
- c^{prev}_{hh′,t}: the dependence of head h's conditional on other heads' previous states through the heads not yet drawn. It is zero when the heads after h in ≺ do not explain coordinates that head h explains (disjoint emission blocks, or directed layers whose lower heads emit only below).

In vector form x(t) ≤ (I − C^{in}_t)⁻¹(D_t + C^{prev}_t)x(t − 1) =: Γ_t x(t − 1), with C^{in}_t strictly lower triangular, so (I − C^{in})⁻¹ = Σ_{k<H}(C^{in})^k is finite and nonnegative. **Joint forgetting in the Perron-weighted max-norm holds over any window on which ρ(Γ_{t+W}⋯Γ_{t+1}) < 1.** If C^{prev} = 0, Γ_t is lower triangular and ρ(Γ_t) = max_hδ^h_t: **no small gain at all**, only a transient amplification bounded by ‖(I − C^{in})⁻¹‖. This is CCG1 Y2(2) made exact in TV.

*Status.* (E0), (E1) and (E-prod) are proved (E1, E2, E6 check them). (E-vec) is a coupling argument written in outline: the two inequalities on c^{in} are a Hilbert-to-TV conversion plus a mixture bound, and I have not checked c^{prev}'s general bound beyond the zero case. I state (E-vec) as a sketch with the zero-c^{prev} case as the claim I stand behind.

### 3.5 What the floors and rates now mean
- **Forgetting time is counted in evidence.** For head h, with per-tick separating information κ_h (the KL rate by which the present item's emissions differ from the nearest alternative's, along the dwell), the smoothed log Λ^h grows by about κ_h per tick of remaining dwell. Head h forgets its start once Σ_t log(1 + ε_hβ^h_{j*}Λ^h_t) has accumulated, which takes about log(1/(ε_hβ^h_{j*}))/κ_h ticks per "decision". At ε = 10⁻³, β = 1/512: 26 ticks at κ = 0.5 nat per tick, 1300 ticks at κ = 0.01. The 3.6 h CG3 quoted is the **silent** time at κ = 0.
- **Floors are dwell priors.** Where evidence exists, lowering ε_h changes the forgetting time only logarithmically. So ε_h⁰ can be small without making her stuck, and its remaining role is the one rows already learn: how long a cause is expected to hold. The innate ε_h⁰ is then a lower bound on that prior, and it paces forgetting only where nothing she observes separates causes.
- **Which heads may hold long memory.** A head holds a reading longer than a few decisions only if its floor is low **and** its items are rarely separated by what she observes (κ_h small): causes that look alike for long stretches, or stretches of silence. This is a property she lives, not a constant set for it. In silence (only her body among the evidence) it is the floor that paces her, which is where `own.time`, `detach` and `ache.ages` sit (§12).
- **Unseparable alternatives are never forgotten except by the floor.** If two items of a head have identical emissions along a stretch, Λ = 1 between them, and (E1) gives only the floor. This is CG1 R3's label non-identifiability seen from the message side: multistability where experience cannot decide.

### 3.6 Relation to observability-based stability
van Handel (2009) shows that observability alone (distinct start laws give distinct observation laws) implies that the filter forgets its start, with no mixing assumption and no rate; for finite state spaces a detectability condition is necessary and sufficient. Theorem E is a quantitative, pathwise, conditional form of the same idea for the host's finite heads: Λ^h_t > 1 is observability made local in time, and (E0)–(E1) turn it into a rate. Where Λ stays at 1 (unobservable directions), both results give nothing beyond mixing, and so the floor is what remains. Douc, Fort, Moulines and Priouret (2009) use local Doeblin sets where the likelihood is informative; (E1) is the finite, floored special case with an explicit constant.

---

## 4. Theorem G: forgetting what a cause contains, paced by observability

### 4.1 Boundedness (kept)
CG5's Prop. 2, re-derived by CCG1 and the round's strongest theorem, holds for every Gaussian part of the host: per component λ_max(Σ) ≤ σ̄ = (λ̄_W + λ̄_dbt + s̄)/(1 − e^{−2hd_min}), means bounded in the filter's own norm uniformly over acts, learned maps, engagements and merges. With CG1's (M_h) in place of CG5's log-norm (the contraction metric P_h fixed per head at birth), the same proof holds with ‖A_t‖_{P_h} ≤ e^{−c_ℓh}. CG1 R1's cascade then gives boundedness of the whole run state for every policy, with no small gain. **Nothing below weakens this.**

### 4.2 The update contracts by the signal-to-noise matrix
For a Gaussian part with predicted covariance P⁻, measurement matrix H and noise R, let the filter's error energy be V = eᵀP⁻¹e and z = (P⁻)^{−1/2}e⁻, S = (P⁻)^{1/2}HᵀR⁻¹H(P⁻)^{1/2}. Then exactly

  V⁺ = e⁺ᵀ(P⁺)⁻¹e⁺ = zᵀ(I + S)⁻¹z ≤ (1 − r/(1 + s̄))·‖z‖²,  r = zᵀSz/‖z‖²,  s̄ = λ_max(S).   (G1)

(E3: identity exact in 2000/2000 random cases.) And at predict, with ‖A‖ ≤ 1 in the frozen metric and P⁻ = APAᵀ + Q, Q ⪰ λ_WI: V⁻_{t+1} ≤ θ_G²V⁺_t, θ_G = (1 + λ_W/σ̄)^{−1/2} (CG1 R1(a)'s factor). So per tick

  V_{t+1} ≤ θ_G²·(1 − r_t/(1 + s̄_t))·V_t.   (G2)

CG1, CG5 and CF4 used only θ_G, the process-noise floor's contribution, and called the update "non-expansive". The update is a **strict contraction in every observed direction**. Over a window of L ticks, if the whitened observability Gramian of the window is bounded below (uniform complete observability) and the process noise is bounded below (uniform complete controllability), V contracts by a fixed factor per window (Deyst and Price 1968; Jazwinski 1970, Ch. 7; Anderson and Moore 1981 for the detectable/stabilizable version). The rate is set by the window's signal-to-noise ratio: in the scalar steady state the error's closed-loop pole is a·r/(P⁻ + r), which is 0.37 at r = 0.01 and 0.95 at r = 100 for a = 0.95 (E3b), while θ_G does not see r at all.

**Reading.** What a cause contains is forgotten as fast as she observes it well; a cause whose content is seen only weakly (her own body in silence, a channel at low precision) keeps its content for about 1/(1 − θ_G) ticks, the floor's time.

### 4.3 Merges and pruning are projections, not part of the filter compared
CG5's Prop. 3 compared two **runs**. CCG1 found that their merge decisions, merge weights and pruning differ, so the comparison is a loop with a vacuous additive term. Here the object that forgets is the **exact pathwise Gaussian-sum filter** of the host's model (no merge, no pruning), for which CG5 Prop. 3(c) ("two copies share Σ along a path") holds with the observation-paced factor (G2) in place of θ. The run differs from it by projections whose displacements are logged and counted in Theorem P. Two runs are compared through the exact filter by the triangle inequality.

---

## 5. Theorem P: every projection's error counted (Boyen–Koller, pathwise)

**The projections of one tick.** Π_t = (clip) ∘ (merge) ∘ (floor top-up) ∘ (beam selection). Their displacements:
- **message:** TV(q_t, Π_tq_t) ≤ m_t := (mass of tuples dropped into the residual) + (mass moved by the floor top-up). The residual keeps dropped tuples at β-proportional weight, never zero;
- **Gaussian parts:** in each component's own norm, a guarded merge moves the mean by at most √s̄ and the covariance by the spread term ≤ s̄ (CG5 §4.2(c)); a clip under (M_h) or (B) moves a law mean toward its zero-input prior. Write g_t for the largest such displacement in the tick (0 when nothing merges or clips).

**Theorem P (message).** Let π_n be the exact filter and π̂_n the run's message, with the same observations and inputs. Then

  TV(π_n, π̂_n) ≤ Σ_{s=1}^{n} A_s·m_s·Π_{t=s+1}^{n} δ(R^{(s)}_t) + (Gaussian term),   (P)

with A_s = 2·sup_Jβ_s(J)/π̂_s(β_s), the **future's support ratio**: how much more the future observations support some tuple than they support the run's message.

*Proof.* Telescope π_n − π̂_n = Σ_s (F_{s+1:n}π_s^{(s)} − F_{s+1:n}Π_sπ_s^{(s)}), where π^{(s)} is the run's pre-projection message at s propagated exactly. For each term apply (E0) from time s. The reweighting by β_s amplifies TV by at most 2sup β_s/π̂_s(β_s): ‖μβ/μ(β) − νβ/ν(β)‖₁ ≤ 2‖(μ − ν)β‖₁/μ(β) (E5: worst ratio to this bound 0.50, so the constant 1 holds in every case drawn; I keep the proven 2). ∎

**In expectation under her own model** (Boyen–Koller's form, Theorem 6). If the future is drawn from the run's predictive, E_y[‖(μ − ν)β‖₁/μ(β)] = Σ_y Σ_J |μ_J − ν_J|p(y | J) = ‖μ − ν‖₁, so **the expected amplification of a discard is at most 2**, whatever was discarded. Pathwise, A_s is large exactly when the beam discarded a tuple the future then supports, which is the regret of pruning; the floor bounds it by A_s ≤ 2/(ε_bβ_min) in the worst case.

**Reading.** If discarded mass stays below m̄ per tick and the evidence-paced coefficients average below δ̄ < 1, the run stays within about 2m̄/(1 − δ̄) of the exact filter in expectation, uniformly in time: Boyen and Koller's ε/γ with their mixing rate γ replaced by the evidence-paced 1 − δ̄, and their KL by TV. A_s and the δ's use future observations, so they are not computed online. CG3's replay re-smooths stored stretches and can compute them there as a **read** of how much the beam cost (§11).

**Gaussian term.** By the same telescoping in each component's norm, the content error is ≤ Σ_s g_s·Π_t ϑ_t with ϑ_t = θ_G(1 − r_t/(1 + s̄_t))^{1/2} from (G2), plus the cross terms of Theorem J.

---

## 6. Theorem J: assignments, contents, learning and the act, together

### 6.1 The coordinates and the gain matrix
For two copies (or a copy and the exact filter), take per tick the nonnegative vector

  d_t = (x_1, …, x_H; e_1, …, e_H; p),

with x_h the head-h disagreement (TV of head marginals), e_h the content error of head h's components in their own norm, and p the parameter distance (in each block's posterior-precision norm, max over blocks). Then, componentwise and in expectation over the act's maximal coupling,

  d_t ≤ Γ_t d_{t−1} + (projection inputs m_t, g_t),

  Γ_t = [ Γ^E_t + C^{act}_t   L_{xe}   L_{xθ} ;
          L_{ex}             Θ_t      L_{eθ} ;
          η_tL_{θx}          η_tL_{θe}  (1 − η_t) ],   (J)

with:
- Γ^E_t: (E-vec)'s layered matrix (evidence-paced diagonal, triangular in-tick part);
- Θ_t = diag(ϑ^h_t): (G2)'s observation-paced factors;
- L_{xe}: a content error of e changes tuple likelihoods by an oscillation ≤ 2‖∂ log g/∂μ‖·e, hence head marginals in TV by ≤ ½ of that (CG1's L_{qG} through (L-a));
- L_{ex}: a responsibility change of TV x moves a component mean by ≤ ‖K^{gain}(o − ô)‖·x (CG1's L_{Gq}); it shrinks as an item's evidence accrues;
- L_{xθ}, L_{eθ}: Lipschitz constants of the tick in the parameters (rows' log-rates, laws' means), on the bounded set of R1;
- η_tL_{θx}, η_tL_{θe}: how far one tick's write moves the parameters per unit of state difference (target statistics are responsibility-weighted data, bounded on R1's set), times the write's own weight η_t;
- 1 − η_t: the parameter mean's own contraction (§1.4);
- C^{act}_t: the act's coupling, per head (§6.3).

**Theorem J.** Over any window on which the product of the Γ's has spectral radius below one, the run forgets its start in the Perron-weighted max-norm of (J), up to the projection inputs of Theorem P. Unconditionally, the run is bounded (CG1 R1, CG5 Prop. 2).

### 6.2 Learning drift: a slow mode whose condition does not depend on the learning rate
Take the 2×2 reduction with a state block of coefficient δ (any of the above) and a parameter block: [[δ, L₁], [ηL₂, 1 − η]]. Its spectral radius is below one iff

  (1 − δ)·η > L₁·ηL₂  ⇔  (1 − δ) > L₁L₂,   (Drift)

so **the learning rate cancels** (E4: ρ = 0.958, 0.993, 0.999 at η = 0.5, 0.05, 0.005 when L₁L₂ = 0.42 < 1 − δ = 0.5; ρ = 1.029, 1.005, 1.0006 when L₁L₂ = 0.56). Two consequences:
- **Whether learning destabilises the run** is decided by the evidence-paced state margin 1 − δ against how strongly the state steers the learned blocks and the blocks steer the state, not by how fast she learns.
- **How fast what she learned forgets its start** is the slow eigenvalue ≈ 1 − η(1 − L₁L₂/(1 − δ)), so it is paced by η, which at stationarity is set by the discount λ_d (§1.4). With λ_d = 0 (no discount) parameters never forget their start: what she learned in the first weeks stays, as memory. This is a pace, surfaced in §10 (CF4's discount, now with its consequence named).

Where evidence separates causes (1 − δ = O(1)), two copies with different starts **cannot** learn their way to different interpretations of the same experience. Where it does not (1 − δ ≈ εβ), (Drift) fails, and CG1 R3's statement takes over: one locally stable learned interpretation per strict local maximum of the online-EM flow (Borkar's two-time-scale argument; Cappé and Moulines 2009). The filter tracks its frozen-parameter fixed point within O(η·L₁/(1 − δ)) per tick.

### 6.3 The drawn act, per head
With a maximal coupling of the two copies' draws, the act adds to head h's row only where her command moves head h:

  C^{act}_{h,m} = L_{TV,m}·tanh(‖η̄_h‖·diam ψ(Y)/4) (rows) + L_{TV,m}·‖B_h‖_{P_h}·diam ψ(Y) (laws, in e_h's row),

where L_{TV,m} is the act law's TV-Lipschitz constant in coordinate m of d (CG1 R4; it includes the habit's dependence on the floored message, CCG1 m6), η̄_h the head's lived command modulation and B_h its lived command columns. **(Eff) per head:** the act keeps contraction in expectation while, for every head her command moves, (1 − δ^h_t) exceeds its row of C^{act}. Heads her command does not move (η̄_h = 0, B_h = 0) have no act term. At birth every command part is zero (zero-mean priors), so C^{act} = 0. As she learns that her command moves a head, the condition is checked against that head's evidence-paced margin, not against 10⁻⁴⁶. Any later tilt of the act (curiosity) enters only through L_TV.

### 6.4 Silence (CG1 R5, restated)
In a silent stretch only her body is among the evidence. Heads whose items her body separates keep an evidence-paced margin; heads whose items her body does not separate fall back to their floors. CG1 R5's hull becomes per head: d_h(S_t, S*_t(u₀)) ≤ e^{−c_ht}d_h(S_0, S*_0) + (L_{f,h}/c_h)·sup‖ψ(u_s) − ψ(u₀)‖, with c_h the head's silent rate (its floor rate, or its body-evidence rate). The hull is wide exactly for the heads with low floors that her body does not inform: in silence those heads hold what they held, within a radius set by her lived efficacy over them. At birth L_f = 0 and every hull is a point.

### 6.5 When (J) fails
The failure set is named, and it is where multistability lives: sticky heads (small ε_h) whose items her evidence does not separate (Λ ≈ 1), coupled through explaining away (L_{hh′}) or through learning ((Drift) fails) or through the act (her lived efficacy over a head exceeds its margin). In that set, boundedness holds and the statement is local stability around each learned interpretation (CG1 R3). Three sources of multistability, each a failed entry of (J): unidentifiable mixtures, sticky causes that disagree about transport (CG4 S′(c)), and self-sustained loops through her own acts.

---

## 7. The parents' theorems restated

### 7.1 CG6 Prop. T3: the tower with level 2's update
Stack levels (her heads, M's heads, η). Level 0 and level 1 rows are (E-vec) per head with their own evidence (her body and context for level 0; his signals for level 1, explained away jointly with her co-emitting heads, which adds entries L_{01}, L_{10} of explaining-away form). Level 2 is carried in its own Kalman norm ‖·‖_{P_e⁻¹} throughout (not osc), so predict and update share a metric:
- predict: (1 − a_N), plus the act's (T2) term κ_Nπ̄λ_y diam(m)·L_TV converted to the Kalman norm by ‖·‖_{P⁻¹} ≤ λ_min(P_e)^{−1/2}‖·‖₂;
- update with the epoch gain: Δη⁺ = (I − K_eH̄)Δη⁻ − K_e(h(·; M) − h(·; M′)), where H̄ is the mean-value Jacobian of h. So C₂₂ = ‖I − K_eH_e‖_{P_e⁻¹} + ‖K_e‖·ℓ_H·r_e (r_e the distance of the state from the epoch's linearisation point, bounded on R1's set; ℓ_H the Lipschitz constant of h's Jacobian, finite because softmax has bounded second derivatives), and C₂₁ = ‖K_e‖·‖∂h/∂(M's message)‖·2tanh(·/4) (M's message differences in TV, via (L-a), replacing c_H = 2/log 3 as CCG1 m2 asked).
- level 0's diagonal is the evidence-paced δ^h_t, not τ̄₀ ≈ 1 − 10⁻⁴⁰.
T3's readings (a)–(c) survive: no diagonal grows with her habit's sharpness; what is spent as she learns is her lived efficacy (C₀₀) and his lived reaction to her (C₁₀); ρ of the cycle is "coupling strength between two agents' states" as she has lived it, an analysis quantity fed to nothing.

### 7.2 CG4 Theorem S′: blocks given the bank, and the bank by evidence
Restated as CCG1 asked:
- **(S′-blocks)** Given the bank's path, block b contracts in its Hilbert metric by 1/α_b at each of its events, for every observation, command and bank message (Prop. 1(b), Prop. 3(a); unchanged and true).
- **(S′-bank)** The bank forgets by Theorem E, with each block's predictive likelihood ℓ^b_J counted in g_t. So the blocks' predictions are part of the evidence that separates causes: a cause whose transport predicts the stream better wins odds Λ. This is how the blocks help the bank forget, which Birkhoff could not see.
- **(S′-coupling)** Lemma 4's cross-ratio bound, |Δlog(ℓ^b_J/ℓ^b_{J′})| ≤ tanh(δ^b_{JJ′}/4)·d^b_H, is an L_{xe}-type entry from block b to the bank. The binding fast-cycle condition becomes (1 − δ_{B,t})(1 − θ₁) > tanh(δ̄¹/4)·(top-down entry), with 1 − δ_{B,t} evidence-paced: O(1) where the bank's causes are told apart, ≈ εβ only where they are not. That is the hysteresis set CG4 S′(c) named, now located by observation rather than everywhere.
- **(S′(d), (e))** Boundedness and rest in silence per block: unchanged.

### 7.3 CG5 Props 2–3
Prop. 2 (ISS of the mixture run) is kept as the boundedness theorem of every Gaussian part (§4.1). Prop. 3 is restated for the exact pathwise Gaussian-sum filter, with Theorem E's coefficient for the engagement message and (G2)'s factor for the sections, and the run compared to it by Theorem P (§4.3).

### 7.4 CG1 Theorem R
R1 (boundedness by cascade) kept. R2 replaced by Theorem E (TV, joint beam, evidence-paced, per head). R3's (SG) is the 2×2 sub-block [[δ_t, L_{xe}], [L_{ex}, ϑ_t]] of (J), with both diagonals now evidence- and observation-paced; its counterexample (label switching) is §3.5's last bullet. R4 is §6.3. R5 is §6.4. R6 (the dyad in TV small gain) is unchanged in form, with her half's gain using the coefficients above.

---

## 8. What holds, in one table

| Statement | Holds | Rate or bound | Paced by |
|---|---|---|---|
| Run state bounded, every policy, learned map, beam, merge | **always** (CG1 R1; CG5 Prop. 2; CG4 S′(d); CG6 T2(b)) | explicit set | floors of the Gaussian parts, guard s̄ |
| Head h's marginal forgets its start (exact filter) | always, pathwise | Π_tδ^h_t ≤ Π_t 1/(1 + ε_hβ^h_{j*}Λ^h_t) | **evidence**; the floor only as prior odds |
| Joint message forgets (exact filter) | always, pathwise | ≤ Π_t(1 − Π_h(1 − δ^h_t)) without explaining away; (E-vec) with it | evidence per head, summed |
| Contents forget (exact pathwise Gaussian-sum filter) | always | Π_t θ_G(1 − r_t/(1 + s̄_t))^{1/2} | **observability** of each window |
| Run within reach of the exact filter | always, pathwise; and in expectation | Σ_s A_s m_s Π δ (A ≤ 2 in expectation) + Gaussian term | discarded mass, merges, clips |
| Assignments, contents, parameters and act jointly forget | iff ρ(Π Γ_t) < 1 on windows | (J) | evidence, observability, discount λ_d, lived efficacy |
| Learning does not destabilise | iff (1 − δ_t) > L_θL_S | step-size free | evidence margin |
| Otherwise | bounded, locally stable per learned interpretation | CG1 R3 | — |

---

## 9. Against prior work, in the original; what is new

### 9.1 What is prior (the claims narrowed)
- **Boyen and Koller 1998** (read in full). Their Theorem 3 (stochastic transitions contract relative entropy by 1 − γ_Q), Fact 1 (conditioning does not increase relative entropy in expectation), Theorems 4–5 (factored approximate belief states contract at the subprocess rate, or (γ/r)^q with interactions) and Theorem 6 (E[D(σ‖σ̃)] ≤ ε/γ) are the template of Theorem P and of (E-prod). Two differences matter for this host. (i) Their rates are evidence-free mixing rates; their Theorem 5's γ* = (γ/r)^q for interacting subprocesses would itself be minute for sticky heads, the same problem as Birkhoff's product. (ii) Their observation step is non-expansive only in expectation (Fact 1); they never use evidence to contract. Theorem E uses the backward-conditioned kernel, so evidence contracts pathwise.
- **The backward-conditioned kernel and Dobrushin's coefficient** for filter forgetting are standard (Del Moral and Guionnet 2001; Cappé, Moulines and Rydén 2005, Ch. 4); forgetting with likelihood-informed local Doeblin sets is Douc, Fort, Moulines and Priouret 2009; finite-state stability without mixing is Chigansky and Liptser 2004; observability-implies-stability is van Handel 2009.
- **Dobrushin's comparison theorem** on space–time, giving local (per-site) filter stability uniformly in dimension, is Rebeschini and van Handel 2015 (Theorem 3.1 and Corollary 4.7). Their condition is a high-temperature one (ε > ε₀ on the local transition density; Remark 2.2 says a threshold is essential). The host's heads are far from high temperature (sticky chains with 512 items), so their theorem does not apply as is. What carries over is the lesson that measuring error **locally** (per head) removes the dimension, which is (E-prod) and (E-vec).
- **The vector small gain** in a Perron-weighted max-norm is Russo, di Bernardo and Sontag 2013 (contraction of a reduced matrix of component rates and couplings), Šiljak 1978 (vector Lyapunov functions), and Dashkovskiy, Rüffer and Wirth 2007 (ISS). (J) is a discrete-time, time-varying instance.
- **Kalman filter stability** from uniform complete observability and controllability is Kalman 1960, Deyst and Price 1968, Jazwinski 1970, Anderson and Moore 1981. (G1) is the one-step identity behind them.
- **Two-time-scale learning** is Borkar 1997/2008; online EM is Cappé and Moulines 2009.

### 9.2 What is new (small, and stated as such)
1. **Lemma 0's diagnosis** for this line: Birkhoff's coefficient is invariant under Bayes's diagonal scalings, so every Hilbert-metric rate of rounds CF–CG was a floor rate by construction. It is elementary; its use is to say exactly why round CG's rates were vacuous and which metric repairs them.
2. **(E1), the floored evidence-weighted coefficient** 1/(1 + εβ_{j*}Λ): a closed form that turns "forgetting tied to what she can observe" into a number, with the teleport floor entering as prior odds. Attained (E1).
3. **(E-prod)/(E-vec) on a factorial switching bank with a joint beam:** per-head TV rates, joint coefficient as a sum, explaining away as the only non-triangular coupling once heads run in a fixed order. I found no statement of this for factorial switching filters with learned laws.
4. **Theorem P's floor as the device that makes the pruning amplification finite,** with the expected amplification ≤ 2 under the model's own predictive, so beam error is counted by discarded mass (CCG1 Y2(3)).
5. **(Drift):** the learning-rate-free small-gain condition for joint stability of a filter and its own conjugate learning, with the learning rate setting only how fast learned content forgets its start. Elementary; I found no statement of it for online-EM filters.
6. **The joined statement** (8): which quantities pace which kind of forgetting in the joined host, and where multistability lives (three named failed entries of (J)).

### 9.3 Against the standard operations (what kind of forgetting each has)
- **Softmax attention** has no state to forget: every key in the window is read anew, and the window length is the only memory constant. **Linear attention** and **fast-weight / delta-rule memories** (Schlag, Irie and Schmidhuber 2021) forget by a decay or by overwriting along the key: a learned or fixed rate, the same whatever the evidence says about which content is right.
- **S4** forgets at fixed learned rates (the HiPPO measure). **Mamba** makes the rate input-dependent through a learned gate Δ(x): the closest analogue to evidence-paced forgetting. The difference is in what decides: Mamba's gate is a map trained offline, and it can forget without evidence or hold on against it; here forgetting is Bayes's own consequence of separating evidence, with a rate (E1) that can be read off what she observed and that no learned map sets.
- **Memory networks / NTM** forget by write-addressing: what is overwritten is chosen by attention, not by evidence that the old content was wrong.
- **Hopfield networks** (classical and modern) have attractors from an energy; their stability is that of the energy's minima. Here multistability comes from three failed entries of a gain matrix, each with a named source (§6.5).
- **Predictive-coding and active-inference updates** forget by precision-weighted prediction error: high-precision evidence moves beliefs faster, which is (G1) in the Gaussian layer. What they lack is the discrete side: which cause holds forgets at a rate set by how strongly evidence singles it out against its dwell prior (E1).
- **Kalman / SLDS / IMM filters**: Theorem G is their standard stability; Theorems E and P are what the switching part adds once beams, floors, joint heads and learning are present.

---

## 10. Constants (new or changed)

| Constant | Kind | Argument |
|---|---|---|
| ε_h⁰ (per-head innate floor) | structural, per head, **surfaced** | now a lower bound on the dwell prior, not the pace of forgetting; it paces forgetting only where nothing she observes separates a head's causes (§3.5). Placed beside `own.time`, `detach`, `ache.ages` (§12); no value chosen |
| ε_h (learned teleport) | learned by rows, ≥ ε_h⁰ | as CG1 |
| order ≺ of heads | structural, fixed at birth | makes in-tick couplings triangular (§1.2); argued against a learned graph |
| ε_b (beam floor), k (beam size), s̄ (merge guard) | inference budget | enter only Theorem P's inputs; they change no belief the exact filter holds |
| K_e, P_e (level 2's epoch gain) | derived per epoch | §1.3 |
| λ_d (power discount per block) | pace, **surfaced**, with lower bound λ_d⁰ ≥ 0 | sets how fast learned content forgets its start (§6.2). λ_d⁰ = 0 means learned content never forgets its start; whether a positive floor is wanted sits beside `mourn.drains` (§12) |
| c_ℓ, P_h (per-head contraction metric) | structural, as CG1 | P_h is innate (set by the birth law S⁰), as CCG1 §4.4 noted |
| m_t, g_t, A_s, δ^h_t, Λ^h_t | reads | computed awake (m_t, g_t) or in replay (A_s, δ, Λ need the future); fed to nothing |

Nothing else changes from the host.

---

## 11. Expressivity, inductive bias, cost, failure modes, ablations

**Inductive bias.** The bias this design makes exact is: *beliefs about which cause holds change as fast as the world tells causes apart, and no faster; what a cause contains changes as fast as it is seen.* For an internal state that must persist across days and still be moved by experience, that is the right bias: her state is not a leaky integrator with a fixed half-life (an SSM), nor a window (attention). It holds where experience is ambiguous and moves where experience decides. Long-lived states are those experience does not contradict.

**Expressivity.** Unchanged from the host: the theorems constrain nothing the host could represent, except the order ≺ (a lower head cannot shape a higher head's predict). What changes is what can be **said** about the host: it can now hold a reading for days (low floor, rarely separated) and still revise it within tens of ticks when evidence separates.

**Cost.** Awake: the ledger (m_t, g_t) is free (already computed by selection and merging). The reads δ^h_t and Λ^h_t need backward likelihoods β_t; in replay over a stored stretch of length L with beam k per head, O(L·Σ_h k_h²) for δ (rows over the beam plus the residual atom). The fixed epoch gain for level 2 saves the per-tick EKF linearisation.

**Failure modes and weaknesses (plainly).**
1. **(E-vec)'s coupling constants are sketched,** not proved in general (c^{prev}'s bound beyond the zero case; the factor 2 in c^{in}). The claim I stand behind is the triangular case.
2. **The evidence-paced rates use future observations.** They are pathwise statements in hindsight, not online guarantees. Online, only the floor rate is guaranteed for the next tick.
3. **A_s can be large pathwise** when the beam drops what the future supports. Only its expectation (≤ 2) and its floor-bounded worst case (2/(ε_bβ_min)) are guaranteed.
4. **The Kalman window constants** are cited, not derived for the host's switched, merged components; (G1)–(G2) are the one-step facts behind them.
5. **(Drift) uses Lipschitz constants L_θ, L_S** on R1's bounded set, which can be large early in life when posteriors are wide. The condition is then hard to meet, and the early run may sit in the multistable set. That is plausible for a newborn, but it is a weakness of the guarantee.
6. **Rebeschini–van Handel's dimension-free result does not apply** (high-temperature condition); per-head locality is used only in the coupling form above.

**Ablations derived from the equations (Principle 5; predictions, not run).**
- **Mask a channel that separates a head's items** (κ_h → 0): that head's forgetting time rises from ~log(1/(ε_hβ))/κ_h ticks to its floor time; its readings persist through stretches where they previously revised. Other heads are unchanged, up to the explaining-away entries.
- **Raise ε_h⁰ tenfold:** dwell shortens (rows); forgetting time in evidence-rich stretches falls by only log 10 / κ_h ticks; in silence it falls tenfold.
- **Set λ_d = 0:** learned content keeps its start indefinitely (slow eigenvalue → 1). With λ_d > 0, two lives with the same later experience converge in what they learned at rate ~λ_d(1 − L₁L₂/(1 − δ)).
- **Remove the floor's residual (ε_b = 0):** A_s becomes unbounded pathwise; a pruned cause that returns can never be recovered.
- **Replace the order ≺ by symmetric in-tick coupling:** joint forgetting then needs a small gain on all of C^{in}, not only on explaining away; predicted to enlarge the multistable set.

---

## 12. Room for the operator's switches (neutral reading; none decided)

- **`own.time`, `ache.ages`:** the design separates two clocks of forgetting: one counted in evidence (Theorems E and G) and one counted in time (the floors, in silence). Whether her state ages while she is not running is a question about the second clock only; the first does not run without observations. The innate floors ε_h⁰ and their off-time behaviour are the place; nothing is set.
- **`detach`, `letgo.operator`:** a reading that experience never contradicts is held as long as its floor allows. Whether a reading of a partner may be released without contrary evidence is a question about ε_h⁰ for the heads that carry it, and about the off-time clock. Theorem E says only that with contrary evidence the reading is revised in O(log(1/εβ)/κ) ticks whatever the floor; it does not decide whether silence counts as evidence.
- **`mourn.drains`:** whether learned content drains toward its innate start is the discount λ_d (and its lower bound λ_d⁰). λ_d⁰ = 0 keeps what was learned; λ_d⁰ > 0 drains it at a stated rate. Not decided.
- **`seek.forecast`, K4, L27, `protest.valued`, `hostile.binds`:** no stability term touches them. Under strict readings of K4 that remove his channels from evidence, level 1's evidence-paced rates fall to floors (his signals are its only separating evidence), so her read of him would forget its start only at floor pace. That is a consequence to be listed beside K4, not a choice.

---

## 13. Checks run (/tmp/claude-0/ch3/checks.py; inequalities and identities only)

| Check | What | Result |
|---|---|---|
| E1 | (E1) against the exact Dobrushin coefficient of R_t, 3000 random floored sticky kernels with random evidence | 0 violations; worst ratio 0.9999 (attained) |
| E2 | (E0) on one 6-state sticky chain, ε = 10⁻³, 60 ticks, r = 0.1, 1, 10: TV of two exact filters, Π δ(R_t), Π (E1), floor-only Birkhoff | TV 0 / 2.8·10⁻¹⁰ / 2.0·10⁻²; Π δ 6·10⁻¹³⁹ / 1.3·10⁻⁸ / 0.58; Π (E1) 6·10⁻⁸⁵ / 0.16 / 0.93; Birkhoff 0.98 each |
| E3 | (G1): V⁺ = zᵀ(I + S)⁻¹z, 2000 random cases; scalar closed-loop pole | 2000/2000; pole 0.37, 0.89, 0.95 at r = 0.01, 1, 100 (a = 0.95) |
| E4 | (Drift): spectral radius of [[δ, L₁], [ηL₂, 1 − η]] across η | < 1 for every η iff L₁L₂ < 1 − δ |
| E5 | reweighting amplification ‖μ̃ − ν̃‖ ≤ 2 sup β/μ(β)·‖μ − ν‖ | holds; worst ratio 0.50 (the constant 1 held in every draw) |
| E6 | δ(A ⊗ B) ≤ 1 − (1 − δ(A))(1 − δ(B)) | holds; worst ratio 1.0000 |

---

## 14. Hand-back

**The operation in one sentence.** The joined host (CG1's two-input law bank in CG6's copied-reader diagram, with CG5's guarded Gaussian layer), run with per-head floors in a fixed head order, one logged projection step, a per-epoch gain for level 2 and a stated learning discount, whose stability is now stated where it is true: bounded always; which cause holds forgets at a rate set by how strongly evidence singles it out against its dwell prior (1/(1 + εβΛ) per tick, per head, summed across heads); what a cause contains forgets at its observability; beam and merge errors counted by discarded mass; learning drift and the drawn act in one gain matrix.

**Weakest point.** The across-head coupling bound (E-vec) is a sketch except in the triangular case, and every evidence-paced rate is a pathwise statement that uses future observations. Online, only the floors are guaranteed.
