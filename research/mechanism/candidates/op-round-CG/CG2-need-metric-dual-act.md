# CG2: The need-metric dual act. CF6's operation with dual control's caution and probing in one act score, the probing measured in the metric of her needs and averaged over the needs she may have, and information counted as the observed data carry it

Designer CG2, round CG (deepening), 2026-12-14. Slot (00-brief.md, CG2 row): *curiosity in the line's act. CF5's need-metric progress as one term of CF6's act score, averaged over the needs she may have (so it is not zero at satiation; CCF3), with a correct information count that does not reward spreading her own state (CCF1); cited as dual control's probing term in Gevers–Ljung's metric (CCF2); how a newborn acts (CF5 probes at rest, CF6 keeps habit) settled by derivation; stability kept.*

**Binding sources read.** Round CG's 00-brief.md; problem-core-operation.md; brief.md (Goal, Long-term goal, Principles); problem-internal-state-v2.md (the decision and the constraints carried from IS-9); constraints.md §1–3; the summary, Report 82 and the open list in report.md; CF6 and CF5 in full; critic-CCF1.md (§1, §2, §7, §8, §9, §10), critic-CCF2.md (§6, §7, §11) and critic-CCF3.md (§1, §6, §7, §8, §12, §13).

**Primary sources this round.** Confirmed by search, abstract or bibliographic level: Tse and Bar-Shalom, *An actively adaptive control for linear systems with random parameters via the dual control approach*, IEEE TAC 18(2):109–117, 1973; Bar-Shalom and Tse, *Caution, probing, and the value of information in the control of uncertain systems*, Ann. Econ. Soc. Meas. 5(3):323–337, 1976 (abstract: the caution term weights uncertainties the control cannot affect by weightings that depend on the control; the probing term is the value of future information, weighting future uncertainty; both from a closed-loop approximation of the stochastic dynamic programming equation). I could not read the full text (403); the exact weighting formulas below are mine, derived in §4, and agree with that abstract's description. Cited as CCF2 confirmed them: Gevers and Ljung, Automatica 22(5):543–554, 1986; Hjalmarsson 2009; Bombois et al. 2006; Heirung, Ydstie and Foss 2017; Mesbah 2018; Lidayan, Dennis and Russell, ICLR 2025; *Beyond noisy-TVs* (arXiv 2509.25438); Ten, Kaushik, Oudeyer and Gottlieb 2021; Yu, Chang and Kanai 2018; MacKay 1992; VanderWeele, Vansteelandt and Robins 2014. From prior reading, not re-checked: Feldbaum 1960–61; Bar-Shalom 1981 (IEEE TAC 26(5)); Louis 1982 and Orchard–Woodbury 1972 (missing information); Fisher's identity for the observed-data score (Fisher 1925; Dempster, Laird and Rubin 1977, §3); Bertsekas on rollout.

**No validation was run.** No simulation, scripted partner, gate or benchmark. Seven equation checks (C1–C7, §14) in /tmp/claude-0/cg2/checks.py.

**Independence.** I read no other round-CG design.

---

## 0. The operation in one paragraph

The operation is CF6's filter, unchanged in its state and its predict, and changed in two places: **what the update credits as information**, and **how the act scores a command**. The update credits each slow quantity with the information that the *observed* data carry about it, never with the information a latent regressor or latent indicator would carry if it had been seen (Fisher's identity: the observed-data score is the posterior mean of the complete-data score; §3.2). The act scores a held command by the three terms of wide-sense dual control, all derived from one objective, the need cost of her body as her own future decisions will score it:
- the **deterministic** term, CF6's expected need cost under the interventional occupation at the posterior-mean laws;
- the **caution** term, the extra predicted spread of her body that comes from not knowing what her command does, which is the same matrix-t predictive her filter already uses to score evidence;
- the **probing** term, the expected squared step of her own learning, measured in the regret metric of her future regulation (Gevers and Ljung's application-oriented metric with the application being her own homeostasis), **averaged over the needs she may have** under her own predicted body law, not evaluated at its mean.

The weight of each term is 1, because each is a piece of one expected cost (Prop. 1). At a zero-mean prior on what her command does, caution and probing are both **even** in her centred command. So the newborn's act has exactly the habit's mean for every deficit (CF6's null pull survives as "no direction is preferred before an effect is lived"), and only its spread changes: wider than habit when the anticipated use of the knowledge exceeds its present cost (at rest, always), narrower when a present deficit makes unknown effects costly now (Prop. 6). That settles the CF5/CF6 conflict by derivation. The curiosity part is bounded by her remaining decision-relevant ignorance, its lifetime sum is bounded by her initial ignorance plus the ignorance born with new causes plus regrowth at the line's own drift and clock (Prop. 5), and it adds a bounded input to Theorem S without changing its gain (Prop. 9).

**The one-line form.**

  S_{t+1} = 𝒰^{obs}_{P^{world}_{t+1}} ∘ 𝒫^{u_t}_{Δ_t}(S_t),  u_t ~ p*_t(u) ∝ π^{(ϑ)}_{hab}(u | S_t) · exp(−𝒥^σ_t(u) − 𝒞^σ_t(u) + 𝒱^σ_t(u)),  σ ∈ {TE, IDE}.   (O-D)

𝒰^{obs} is CF6's update with information credited by (FI) (§3.2); 𝒥 is CF6's deterministic need cost; 𝒞 is caution; 𝒱 is probing (CF5's 𝒫, renamed so it is not confused with CF6's predict 𝒫); σ is the `seek.forecast` place, now the interventional direct effect (IDE) on his node; π^{(ϑ)}_{hab} is the habit written with CCF3's exponent ϑ on the need tilt.

---

## 0.1 Objection ledger

### Against CF5 (every serious objection; minors after)

| Critic and objection | Answer here | Where |
|---|---|---|
| **CCF1 S1:** the unit update adds complete-data information E[φφᵀ] for a latent regressor; ΔΣ, 𝒫 and the budget are inflated, and Φ_k(u) rewards acts that spread her predicted state | **(FI)**: every slow block is credited with E[ŝŝᵀ], ŝ = E[complete score \| observed data] (Fisher's identity), in closed form per block: filtered-mean regressor with the observed predictive covariance for laws (a Loewner lower bound on the observed Fisher information); the resolved-variance fraction ϱ = Var(ξ)/Var(e) for latent indicators (exact for Bernoulli events); exact trigamma preposteriors for Gamma, Dirichlet and Beta blocks. **Spread that will not be seen earns nothing; ambiguity she creates earns less** (Prop. 3; C1, C1b, C3) | §3.2, §3.4, Prop. 3 |
| **CCF1 S2:** Prop. 9 gives no stability of the state; the learned law can be expansive | The host is CF6: contributions contract to frozen birth laws, laws by the common-metric margin (M), rows by the teleport. Curiosity is a bounded addition to the act (Prop. 4) and does not enter the ISS gain, which depends only on diam ψ(Y) (Prop. 9) | Prop. 9 |
| **CCF2 S1:** the term is dual control's probing term in Gevers–Ljung's metric | Cited and made exact: (O-D) is the full wide-sense dual split (deterministic, caution, probing) of Tse and Bar-Shalom, with the probing weight the application cost V″_app of Gevers–Ljung / Hjalmarsson, the application being her own regulation. **Caution, which CF5 left out and CF6 excluded on purpose, is restored**, and that is what settles the newborn (Prop. 6). Novelty restated as CCF2 §6.3's four items plus three of this design's | §2, §5 |
| **CCF3 S1:** the host is too thin | The host is CF6 (the slot) | §1 |
| **CCF3 S2:** curiosity is zero unless a deficit is foreseen along the habit's mean path | Not a patch but a **correction of CF5's Prop. 1**: the regret of a future decision is a nonlinear function of the body she will then have, so its expectation is over her predicted body law, not at its mean (Jensen). Positive whenever her body's predictive law has spread (always, with process noise) and some leverage or a command unit exists (Prop. M; C5: 0 at the mean against 0.72 averaged) | §3.5, Prop. M |
| **CCF1 m1:** Prop. 4's "iff" is "if" | Restated as "if" | Prop. 4 |
| **CCF1 m2:** the weight-1 derivation mixes the held-then-habit occupation with re-optimised future acts | Settled: the act is a Gibbs tilt, so its regret under a misestimated law is a KL, which is ½ΔuᵀHΔu to second order with H = Σ_a⁻¹ + Σω JᵀΩJ (C7: equal to 6 digits). Future decisions are the same tilt at future beliefs (receding horizon). 𝒥's habit continuation after the hold is the rollout approximation of their cost, whose error is u-independent to first order (Prop. 1) | Prop. 1 |
| **CCF1 m3:** "the bound does not grow with leverage" | Restated: it saturates in leverage (Prop. 4(c)) | Prop. 4 |
| **CCF1 m4:** the calibration's slope-1 claim per unit with the others frozen | Stated so | §3.6 |
| **CCF1 m5:** projection onto Y changes p*'s density | Truncated draws, by nested rejection (§3.8) | §3.8 |
| **CCF2 m1–m3:** LPM 2025, Ten et al. 2021, Yu–Chang–Kanai 2018, MacKay 1992, law of total covariance | Cited | §5 |
| **CCF3 m1:** curiosity about him rides on two switches | Stated neutrally, with the exact places (σ and K4's χ) | §13 |
| **CCF3 m2:** the offline lift fixes the units and the command basis | Units are CF6's conjugate blocks; the command basis is CF6's innate synergy lift ψ, not trained on anyone's face | §1 |
| **CCF3 m3:** no appraisal channel | CF6's 𝒱_A is in the host; its information is valued like any evidence. The label seam is CG6's slot (§13) | §13 |
| **CCF3 m4:** scope at `seek.forecast` | Both readings recorded, none taken | §13 |
| **CCF3 m5, CCF2 "conflict":** the newborn | Derived (Prop. 6): null *directional* pull at birth for every deficit, spread set by probing − caution | Prop. 6 |

### Against CF6, where they touch this join

| Critic and objection | Answer here | Where |
|---|---|---|
| **CCF1 S3, X1:** the law blocks' MNIW update credits complete-data information, so the ledger fails | (FI) for laws, in Kronecker-projected form with a Loewner proof that it never exceeds the observed-data information; the ledger then holds for laws (Prop. 3(a), Prop. 9(c)). The full closure of Theorem S is CG1's; this join needs only that the information **valued** by probing equals the information the update **credits**, which (FI) makes true by using one formula for both | §3.2, Prop. 3 |
| **CCF1 S1, CCF2 S2, CCF3 S2:** (J-NDE) conditions on a co-effect; it is the interventional, not the natural, direct effect | Adopted the repair everywhere in the act: configuration weights untilted; his node's inputs to her body's law drawn from the habit rollout, independently of the configuration; in content items IDE = TE. Named the interventional direct effect (VanderWeele et al. 2014). Applied to all three terms, so caution and probing have the same "off" form as the need cost | §3.7 |
| **CCF1 S2, X4, CCF3 S1:** the satiation habit is never learned by living; it freezes her repertoire and decides an open question | The habit write's weight undoes the **need tilt** to the power ϑ ∈ [0, 1], left open (CCF3's place). The **curiosity tilt** is not undone (argued as a design question: Prop. G′). Then the repertoire learns by living at every ϑ: acts that were worth trying become habit, and that is self-limiting because a habit that already samples a unit removes its probing value (Prop. 4(d)). The sources of the habit's content are named (§3.8) | §3.8, Prop. G′ |
| **CCF1 m1, m2:** the satiation weight needs exact draws; its variance grows like e^{2C̄} | Nested rejection gives exact draws; its acceptance rate is ≥ e^{−(C̄ + 𝒞̄ + 𝒱̄)}, stated with the fallback | §3.8 |
| **CCF1 S4:** Theorem S(d) is per block and its V-jump bound is mis-derived | Not mine to close (CG1). What this join must show is that curiosity does not make it worse: the ISS input bound uses the vector-field constant times diam ψ(Y), which no policy changes, and the drawn act enters the closed loop in TV form (X2), with the tilt's TV-Lipschitz constant bounded in Prop. 9(d) | Prop. 9 |
| **CCF3 m5 on CF6:** curiosity excluded by choice | Restored, with the caution CF6 was right to worry about made explicit and shown to be even (Prop. 6) | §2 |

---

## 1. Objects

Everything in CF6 §1 is kept: ticks of h = 0.1 s; the typed content block 𝒱 (body 𝒱_b with innate set points b* and spreads σ; his face and voice 𝒱_p; his words 𝒱_T; the appraisal channel 𝒱_A; her efference 𝒱_y and words 𝒱_w, the cut set 𝒱_u); her command u ∈ Y with the innate synergy lift ψ(u) = W_0u; H additive heads of items (contribution θ_hj, dynamic part z_hj with an MNIW law K_hj over x = [z; 1] ⊗ [1; ψ(u) − ψ̄_hj], a gate, a drift, a habit statistic); per-head rows (Gamma total K_i, Dirichlet shares p_i, Beta loadings φ_ij, centred command modulation η_ij); CE2's clock; the beam message; the appraisal channel; (L1⁺).

**What is added to the state.**

| Object | Shape | Family | Class |
|---|---|---|---|
| calibration of block k | (m^c_k, Λ^c_k), read c_k = clip(m^c_k, 0, 1) | Gaussian | lived |
| habit statistics | H^{(ϑ)} per item (one regression of u on belief features, written at weight w^{(ϑ)}; §3.8) and H^{done} (read only) | MNIW | lived |

**Blocks ("units").** A unit k is one conjugate block of CF6's slow state: for each item, (i) its contribution θ_hj, (ii) the non-command columns of K_hj, (iii) the command columns of K_hj; for each row, (iv) log K_i, (v) log p_i, (vi) logit φ_ij, (vii) η_ij; for the clock, (viii) each unit's log rate. The grouping is the one the update already uses, so it adds no structure. It is a structural choice: a finer grouping would let the act single out finer pieces of knowledge at more cost; a coarser one would drop the cross-block correlations that block-diagonal posteriors already drop. It names nothing.

Nothing new names a situation. The new objects are a per-block number (calibration) and a weight on a habit write.

---

## 2. The act score: dual control's three terms in one objective

For a candidate command u held for T_c ~ Exp(λ_c), with CF6's normalised occupation ν_{s,λ_c}(u) (Occ), configurations κ, occupation weights ω_κ(u), horizon body law 𝒩(β_κ(u), V_κ(u)) and present precision Ω_t = diag g_k(|δ_k|/σ_k):

**Deterministic term (CF6's (J-TE), unchanged).**

  𝒥_t(u) = Σ_k ½Ω_{t,kk} Σ_κ ω_{κ,k}(u)[(β_{κ,k}(u) − b*_k)² + V_{κ,kk}(u)],   (J)

with the laws at their posterior means.

**Caution term.** The same expectation with the law's own parameter uncertainty in the predicted body variance:

  𝒞_t(u) = Σ_k ½Ω_{t,kk} Σ_κ ω_{κ,k}(u) V^{par}_{κ,kk}(u),  V^{par}_κ(u) = Σ_{j∈κ} L_{κj} (x̄_j(u)ᵀ E_j⁻¹ x̄_j(u) ⊗ Ψ_j) L_{κj}ᵀ,   (C)

where x̄_j(u) is the predicted regressor of item j's law under do(u), E_j⁻¹ ⊗ Ψ_j the law's MNIW coefficient covariance, and L_{κj} the linear map from item j's dynamic part to the body at the horizon. 𝒥 + 𝒞 is the expected need cost under the **matrix-t predictive** of the laws, which is the predictive the filter already uses to score each item's dynamic part (CF6 §3.2). The structural rule is: **the act forecasts with the same predictive the filter scores evidence with.** The rows' modulation stays at its posterior mean m_ij(u) = exp(η̄_ijᵀ(ψ(u) − ψ̄_i)) in both the filter's (G) and the act, by the same rule (CF6 uses the plug-in there), so caution has no chain part. That keeps it even in her centred command at birth (Prop. 6); §10 item 4 states what the omission costs.

**Probing term (CF5's (LP) on the line).**

  𝒱_t(u) = ½ Σ_k c_k tr(𝔊_k(t) ΔΣ_k(u)),  ΔΣ_k(u) = Σ_k − (Σ_k⁻¹ + Φ_k(u))⁻¹,   (V)

with Φ_k(u) the **preposterior information** the held command would bring about unit k (§3.4, by (FI)), Σ_k the unit's posterior covariance in its natural coordinates (§3.4), and 𝔊_k(t) the **anticipated decision metric averaged over the needs she may have** (§3.5).

**The act.**

  p*_t(u) ∝ π^{(ϑ)}_{hab}(u | S_t) · exp(−𝒥^σ_t(u) − 𝒞^σ_t(u) + 𝒱^σ_t(u)),   (A-D)

drawn exactly on Y by nested rejection (§3.8). There is no weight between the terms (Prop. 1).

---

## 3. One tick (t − 1 → t)

### 3.1 Predict, Select, Test

As CF6 §3.1, §3.2, §3.4, §3.6: the conservative clock projection (P-cons), the joint beam, the four-branch row test, the clock's EP, the gap map as a mixture of products. Nothing changes except the information increments of §3.2, which the test and the update use.

### 3.2 The update credits observed information (FI)

**The rule.** For any slow quantity ϑ_k whose complete-data log-likelihood is ℓ_c(ϑ_k; latent, observed), the information credited at a tick is

  ΔI_k = E[ŝ_kŝ_kᵀ]-form,  ŝ_k = E[∇_{ϑ_k}ℓ_c | observed data],   (FI)

that is, the score of the observed data (Fisher's identity) rather than the complete-data score. In expectation, E[ŝŝᵀ] = I_complete − E[Var(s | data)]: Louis's missing-information principle. Per block, closed forms:

- **Law columns (dynamic part, latent regressor).** The complete-data increment of CE3's (U) is w·E[xxᵀ] with x the smoothed regressor. The credited increment is

    ΔE_hj = w · κ_t · x̂x̂ᵀ,  x̂ = E[x | data to t] (filtered mean),  κ_t = λ_min(Ψ^{1/2} C_hᵀ S_o⁻¹ C_h Ψ^{1/2}) ∈ [0, 1],

  where S_o is the observed predictive covariance of the next content at the item's current mean law (it contains C_hK̄P_filtK̄ᵀC_hᵀ, the other heads' noise and the observation noise) and Ψ the law's noise scale. This keeps the MNIW Kronecker form (the increment is x̂x̂ᵀ ⊗ κΨ⁻¹) and, by the definition of λ_min, κΨ⁻¹ ⪯ C_hᵀS_o⁻¹C_h, so x̂x̂ᵀ ⊗ κΨ⁻¹ ⪯ x̂x̂ᵀ ⊗ C_hᵀS_o⁻¹C_h, which is the mean part of the observed Fisher information, which is ⪯ the full observed Fisher information (the variance part is PSD). **So the credited information never exceeds what the observed data carry** (Prop. 3(a)).
- **Contributions (latent assignment).** The complete-data increment r_hj F is replaced by ϱ_hj r_hj F with ϱ_hj the resolved-variance fraction of the assignment indicator (next item). When the assignment is certain, ϱ = 1.
- **Latent indicators (row moves, assignments).** For an event indicator e with prior probability γ and posterior ξ, the observed-data score about log γ is (ξ − γ)/(1 − γ), so the information is Var(ξ)/(1 − γ)², the complete-data information γ/(1 − γ) times **ϱ = Var(ξ)/Var(e)**, the fraction of the indicator's variance that the data resolve (C3: exact to Monte-Carlo precision at four settings; the naive E[ξ²] overstates by up to 25× when moves are ambiguous). The row test's η Fisher-scoring step uses I_η = Σ_j ϱ_ij γ̄_ij(ψ(u) − ψ̄_i)(ψ(u) − ψ̄_i)ᵀ, and the Gamma and Dirichlet matches use the branch weights, which already integrate over the latent move. Per tick, ϱ is estimated by its running ratio over the row's lived ticks (two scalars per row; a plug-in, stated).
- **Gamma, Dirichlet, Beta blocks.** Their conjugate updates are exact in their families. What changes is only their use in §3.4 (exact preposteriors).

The full closure of Theorem S(c) for the filter run is CG1's. What this join requires, and what (FI) gives, is **one formula for the information credited and the information valued**, so curiosity never values information the update will not credit or the reverse.

### 3.3 Update

As CF6 §3.3 (contributions, keys, dynamic parts, laws, gate refresh, reclaim) with the increments of §3.2, and the habit write of §3.8.

### 3.4 Preposterior information Φ_k(u) and ΔΣ_k(u), per block

With n_c(λ_c) = 1/(λ_ch) held ticks and expectations over the configurations and states predicted under do(u) (or under the IDE world, §3.7):

| Unit | Coordinates | Σ_k | Φ_k(u) | ΔΣ_k(u) |
|---|---|---|---|---|
| law columns of item j | vec K_hj | E_j⁻¹ ⊗ Ψ_j | n_c · Σ_κ ω_κ(u) 1[j ∈ κ] · ϱ̄_j · E[x̂x̂ᵀ]_κ(u) ⊗ κ̄Ψ_j⁻¹ | Gaussian, (V) |
| contribution θ_hj | θ | S_hj | n_c Σ_κ ω_κ(u)1[j∈κ] ϱ̄_j F_θ | Gaussian |
| total K_i | log K | ψ₁(A_i) | — | ψ₁(A_i) − E_{n~NB}ψ₁(A_i + n), n the predicted number of resolved departures |
| shares p_i | log p_ij | ψ₁(a_ij) − ψ₁(a_i0) | — | the same difference at the predicted resolved counts, by the Dirichlet-multinomial |
| loading φ_ij | logit φ | ψ₁(c) + ψ₁(d) | — | the same, at the predicted addressed/unaddressed resolved counts |
| η_ij | η | Λ_ij⁻¹ | n_c Σ_κ ω_κ(u) α_κ(i) ϱ_ij γ̄_ij(u)(ψ(u) − ψ̄_i)(ψ(u) − ψ̄_i)ᵀ | Gaussian |

Three things in this table are the repair of CCF1 S1.
1. **E[x̂x̂ᵀ]_κ(u), the second moment of the future filtered mean of the regressor,** not E[xxᵀ]. In a stationary prediction it is x̄x̄ᵀ + (P_pred − P_filt): the predicted mean plus only the part of the predicted spread that the filter will resolve. If an act spreads her predicted state where it will not be seen, P_pred − P_filt does not grow and S_o does (κ falls), so Φ falls (C1b: an unseen regressor's variance raised by 10⁴ adds 10⁻⁴ of information where the complete-data count adds 2·10⁴). If the spread will be seen, it is genuine excitation and is credited (C1c), which is correct.
2. **ϱ:** acts whose predicted moves would leave it ambiguous which cause holds earn less, in proportion to how ambiguous.
3. **Exact preposteriors for count blocks.** By the law of total variance, ψ₁(A) = E ψ₁(A + n) + Var ψ(A + n) for the Gamma–Poisson pair (C2, exact to 5 digits). Plugging in the expected count, ψ₁(A) − ψ₁(A + E n), overstates the reduction by Jensen (ψ₁ is convex): by 49% at (A, B, e) = (2, 4, 1) and by 96% at (0.5, 1, 3) (C2). The exact form is a short negative-binomial sum.

### 3.5 The decision metric, averaged over the needs she may have (Prop. M)

For a future decision at t + τ with body b, the act's objective is CF6's tilt with its own precision Ω(b) = diag g(|b − b*|/σ). Its Hessian in u and its sensitivity to unit k are

  H(b) = Σ_a⁻¹ + Σ_κ ω_κ J_κᵀΩ(b)J_κ,  B_k(b) = ∂_{ϑ_k}∇_u[𝒥 + 𝒞](b) (a d_u × d_k matrix),  J_k(b) = −H(b)⁻¹B_k(b),

and the regret metric is Ḡ_k(b) = J_kᵀHJ_k = B_kᵀH⁻¹B_k. The decision metric is

  𝔊_k(t) = ∫₀^∞ ρe^{−ρτ} · E_clock[e^{−2λ_kΛ_k(τ)}] · E_{b ~ q^{hab}_{t+τ}}[Ḡ_k(b)] dτ,   (DM-E)

where q^{hab}_{t+τ} is **her own predictive law of her body at t + τ under habit**: the mixture Σ_κ ω^{hab}_κ 𝒩(β_κ, V_κ + V^{par}_κ) that the act already computes per configuration, and Λ_k(τ) is unit k's operational time under CE2's clock (§3.6 of CF6). The expectation over b is a Gauss–Hermite quadrature per body coordinate (Ω is diagonal), per configuration on the support.

CF5 evaluated Ḡ at the mean body. That was an approximation inside its own Prop. 1, not part of it: the regret of each future decision is a function of the body it will face, and Ḡ is not linear in b (it is at least quadratic through Ω(b) and the deficit inside B_k). So (DM-E) is what Prop. 1 gives (§4). At a well-regulated rest the mean deficit is zero, Ω(E b) = 0 and CF5's 𝔊 vanishes, while E_b[Ḡ] is positive whenever her body's predictive law has spread, which it always has under process noise (C5: 0 against 0.72 for a scalar body with spread 0.7 and g(x) = x).

**The persistence factor under the line's clock.** With a Gamma speed of shape a and λ_j = 1, E[e^{−2λΛ(τ)}] = (1 + 2λRτ/a)^{−a}, a power law. So information on an uncertain clock is valued longer than CF5's exponential gives (C6: 0.46 against 0.33 at a = 1; 0.13 against 0.05 for a slower horizon). Over a gap, the conservative projection's doubt term (P-cons) is added to Σ_k, which regrows the budget (Prop. 5(c)).

**Cost.** Ḡ_k = B_kᵀH⁻¹B_k needs B_k, one forward-mode derivative of the act's gradient per unit direction; ΔΣ_k(u) has rank ≤ the regressor's dimension per configuration, so tr(𝔊ΔΣ) is a few d_u-sized solves per unit. Only units on the act's support (items and rows in the beam's configurations, about 8 per head) are evaluated (§9).

### 3.6 Measure: realised progress and calibration (CF5's (M), on the line)

Each tick, for each unit updated with non-zero weight, e_k,t = log p(o_{t+1} | unit k at its t-posterior, others frozen) − log p(o_{t+1} | unit k at its pre-update posterior propagated, others frozen), against the claimed π̂_k = ½tr(F^{obs}_kΔΣ_k,t) with F^{obs} the (FI) information. Conjugate regression of e on π̂ through the origin with prior mean 1 and forgetting at the unit's own rate, c_k = clip(m^c_k, 0, 1). The slope-1 claim is per unit with the others frozen (CCF1 m4). The calibration multiplies the model's value. It never replaces it (CCF2 §6.3 item 3).

### 3.7 `seek.forecast`: the interventional direct effect, on all three terms

His responses are a node: the his-blocks M (𝒱_p ∪ 𝒱_T ∪ 𝒱_A) at each tick, and wherever a law item's regressor contains his blocks, they feed her body rows at the next step. Following CCF1 X5 and CCF3 §8.1:
- **"on" (TE):** the do(u) rollout as is.
- **"off" (IDE):** the configuration weights ω_κ(u) are **not tilted**. In the moment closure, his blocks' contribution to every law regressor that feeds her body is replaced by its moments under the **habit rollout** (λ_c → ∞), drawn independently of κ. In content items, where his blocks and her body are co-effects of one cause, there is no mediated path and IDE = TE (g-formula).

The same world is used for all three terms. Under "off", 𝒞 is computed in the IDE rollout, Φ_k(u) takes his-node regressors from the habit rollout (she still learns about him by watching, but no command is valued for how his response to it would teach her), and 𝔊 is computed from the IDE act's Hessians (future decisions under "off" value knowledge only as far as direct paths use it). That makes "off" one estimand across the act, the randomised interventional analogue of VanderWeele, Vansteelandt and Robins (2014). If the operator's wording is meant to cover co-effects too, that is a different estimand (a restriction of the act's support to configurations whose his-part loading is zero), and it is his to say.

**K4.** Under strict K4, his face is not evidence for learning (χ = 0 on 𝒱_p), so Φ_k(u) contains no information from 𝒱_p, and 𝔊 is computed from the learning-sector belief. Then 𝒱 is no function of H_F, as K4 requires of every curiosity term. Under strict K4 her curiosity about him has only his words and the appraisal as routes. Nothing is decided by saying so.

### 3.8 The habit and the exact draw

**The two tilts.** Write p* = π^{(ϑ)}_{hab}·e^{𝒱}·e^{−(𝒥+𝒞)}/Z. Let π^{𝒱} ∝ π^{(ϑ)}_{hab}e^{𝒱} be the curiosity-tilted habit, Z_𝒱 its normaliser, and Z_N = E_{π^{𝒱}}[e^{−(𝒥+𝒞)}] the need tilt's normaliser.

**Exact draws (CCF1 m1, m5).** Draw u from π^{(ϑ)}_{hab} truncated to Y. Accept with probability e^{𝒱(u) − 𝒱̄} (𝒱̄ the bound of Prop. 4). That is a draw from π^{𝒱} on Y. Accept again with probability e^{−(𝒥+𝒞)(u) + inf(𝒥+𝒞)}. That is an exact draw from p*. The acceptance rate is at least e^{−(C̄_t + 𝒞̄_t + 𝒱̄_t)}, where C̄ and 𝒞̄ are the deterministic and caution score ranges. When that is too small (a large deficit), fall back to CF6's Gauss–Newton mixture q̃ and use the self-normalised weight π/q̃ in the write; the bias is stated, not hidden.

**The habit write (CCF1 S2, X4, CCF3 S1).** With an exact draw, the write's weight is

  w^{(ϑ)}_t = (Z_N e^{(𝒥+𝒞)(u_t)})^ϑ,  ϑ ∈ [0, 1] left open.   (W)

ϑ = 1 undoes the need tilt exactly (the expected write is π^{𝒱}); ϑ = 0 keeps it (the expected write is p*). ϑ is the place of the open question "May need-driven acts be remembered as her acts?". **The curiosity tilt is never undone**, which is a design choice argued in Prop. G′. Where the habit's content comes from, named (X4):
1. its innate prior (rest posture and spread, innate synergies) and any offline prior, stated as such;
2. outputs not drawn from p* (the language layer's co-speech face and prosody; reflexes), written at weight 1;
3. **acts chosen for what they would teach**, at every ϑ (the curiosity tilt);
4. need-tilted acts, at fraction 1 − ϑ.

H^{done} (weight 1 on everything) is kept as a read. The self-read uses H^{(ϑ)}, as CF6 used H^{sat}; the swapped-role specification is CG6's (CCF3 m3).

---

## 4. Derivations

### Prop. 1: one objective, three terms, weight 1 (the wide-sense dual split)

**Setting.** Her decisions form a stream. The decision at t + τ draws from the Gibbs tilt of her habit by its own present score, at the belief she will then hold (receding horizon). Its objective is the free energy F_τ(p) = E_p[c_τ(u; Θ)] + KL(p ‖ π_hab), whose minimiser is the tilt. The present decision's value of a held u is the normalised discounted sum of the expected free energies of the decisions after it, with her learning inside the loop.

**Step 1 (regret of a misestimated law is a KL, hence a quadratic form).** If the decision at t + τ uses the tilt computed from her estimate m_τ while the true law is Θ, its free-energy loss is exactly KL(p*_{m} ‖ p*_Θ). For a Gaussian habit and a locally quadratic score, both tilts are Gaussian with precision H = Σ_a⁻¹ + Σ_κ ω_κJ_κᵀΩJ_κ, so the loss is ½(u*_m − u*_Θ)ᵀH(u*_m − u*_Θ) = ½(Θ − m)ᵀJ_kᵀHJ_k(Θ − m) to second order. C7 checks the identity (KL 0.001626 against free-energy regret 0.001626). This answers CCF1 m2: the "need metric" is the metric of the habit-regularised objective, exactly, because the act is a tilt.

**Step 2 (expectation over the future).** Taking expectations over Θ's posterior and over the body the decision will face: the expected loss is ½tr(E_b[Ḡ_k(b)] Σ_{k,τ}), where Σ_{k,τ} is her posterior covariance then. The expectation over b cannot be moved inside Ḡ, since Ḡ is nonlinear in b (Prop. M). Her posterior covariance at t + τ is the present covariance minus what the held command teaches, carried by the unit's forgetting on its clock, plus u-independent terms. Collecting the discounted sum gives −𝒱(u) + const, with (DM-E).

**Step 3 (the present decision's own cost).** Its expected need cost over the hold is the expectation of c under the predictive. Under the matrix-t predictive that is 𝒥 + 𝒞, because the expected quadratic cost under parameter uncertainty is the cost at the mean law plus ½tr(Ω V^{par}).

**Step 4 (the continuation after the hold).** CF6's 𝒥 values the continuation by habit (λ_c then habit), which is a rollout over a base policy (Bertsekas). The decisions after the hold are tilts, not habit. Their cost differs from habit's by their improvement, which to first order does not depend on u (it depends on the belief at hold end, whose dependence on u is second order through the information, which Step 2 already counts). So the rollout continuation is exact up to a u-independent constant plus a second-order term that Step 2 holds.

**Result.** Score(u) = 𝒥(u) + 𝒞(u) − 𝒱(u) + const, each with weight 1. These are Tse and Bar-Shalom's deterministic, caution and probing terms (1973; 1976's abstract: caution weights uncertainties the control cannot affect by control-dependent weights, here V^{par}(u) weighted by Ω; probing weights the future uncertainty the control can affect, here ΔΣ(u) weighted by 𝔊). The probing weight is Gevers and Ljung's application cost V″_app (1986; Hjalmarsson 2009), with the application being her own future regulation. **CF6 kept the deterministic term, CF5 the deterministic and probing terms. Each dropped a piece of the same expansion, and both drops bias the act** (CF6 toward under-exploration, CF5 toward over-exploration). ∎

### Prop. M: averaging over the needs she may have is what Prop. 1 gives

Ḡ_k(b) = B_k(b)ᵀH(b)⁻¹B_k(b), with B_k ∋ Ω(b)r(b) (r = deficit) and H ∋ Ω(b). For a command unit at zero leverage, Ḡ_k(b) = (Ω(b)r(b))ᵀ(∂J̄/∂ϑ_k)Σ_a(∂J̄/∂ϑ_k)ᵀ(Ω(b)r(b)) is a positive semidefinite quadratic form in Ω(b)r(b). Since g(0) = 0, it is 0 at the set point, so Ḡ_k(E b) = 0 at a well-regulated mean. But E_b[Ḡ_k] ≥ λ_min(·)·E‖Ω(b)r(b)‖², which is positive as soon as the predicted body has spread and g is positive away from 0. **So curiosity at rest is not an added option. It is the correct expectation in CF5's own derivation, and its use of the mean body was a Jensen error.** (C5: E[(|b|b)²] = 3σ⁴ = 0.72 against 0 at the mean.)

The IS-9 constraint "the pull fades to exactly zero at satiation" is kept for the **need** pull: at Ω_t = 0, 𝒥 ≡ 0 and 𝒞 ≡ 0 for every u (both carry the present Ω_t). What remains at present satiation is 𝒱, which is not a pull to relieve any body variable. It is the value of knowledge for her future decisions, it satiates by knowledge (Prop. 4–5), and it is not a body variable, so Principle 6's "every body variable is satiable" is untouched. If the operator reads IS-9's property as covering every drive, the place is (DM-E)'s expectation: replace it by the present Ω_t and curiosity at rest is gone (ablation 5). That is information, not a switch.

### Prop. 2: probing is the expected squared step of her own learning, per block

For each block, Var_prior = E[Var_post] + Var(E_post) (law of total variance; MacKay 1992 for the information-gain reading). So 𝒱 = ½Σ_k c_k E‖Δm_k(u)‖²_{𝔊_k}: the expected squared step of her posterior mean in the need metric, exact for the Gaussian blocks and for the count blocks in log coordinates (C2 checks the identity for Gamma–Poisson). CF5's three-metric unification (learning progress, compression progress and information gain are one squared step in three metrics) carries over block by block.

### Prop. 3: the information count is correct

- **(a) Never more than observed.** For laws, x̂x̂ᵀ ⊗ κΨ⁻¹ ⪯ the mean part of the observed Fisher information ⪯ the observed Fisher information (§3.2). For indicators, Var(ξ)/(1 − γ)² is the observed Fisher information exactly (Fisher's identity; C3). For count blocks, the preposterior is the exact law-of-total-variance reduction (C2). So no direction of any block becomes more certain, in expectation, than the observed data make it. C1 (CCF1's Q4 setting, z′ = 0.5z + w, q = 0.5): the credited information is 1.932, 0.308, 0.0085 and 0.0001 at r = 0.01, 1, 10, 100, against observed Fisher 1.932, 0.355, 0.0121 and 0.0001, and complete-data 2.0 throughout.
- **(b) No reward for unseen spread.** Φ_k(u) depends on predicted spread only through the part of it the filter will resolve, and the observed predictive covariance S_o rises with unresolved spread (C1b).
- **(c) A penalty for ambiguity she would create.** ϱ falls toward 0 as the data stop resolving which cause holds (C3: ϱ = 0.86, 0.06, 0.002 as the separation falls from 4 to 0.2).
- **(d) Seen excitation is credited.** Commands that vary her regressors where the variation is observed earn information in proportion (C1c). That is the excitation Theorem S(e) needs.

### Prop. 4: bounds and satiation

- (a) 0 ≤ 𝒱_t(u) ≤ 𝒱̄_t := ½Σ_k c_k tr(𝔊_kΣ_k) ≤ ½Σ_k tr(𝔊_kΣ⁰_k), because ΔΣ ⪯ Σ (no data remove more than all uncertainty) and Σ_k ⪯ Σ⁰_k under the conservative predict.
- (b) 0 ≤ 𝒞_t(u) ≤ 𝒞̄_t := ½Σ_kΩ_{t,kk} sup_{u∈Y} V^{par}_{kk}(u), which is 0 at present satiation and shrinks as the laws are learned.
- (c) 𝔊 saturates in leverage: as leverage grows, B_kᵀH⁻¹B_k approaches the regret of the residual (∂r/∂ϑ)ᵀΩ(∂r/∂ϑ) and does not grow without bound (CCF1 m3).
- (d) **Satiation (if, not iff).** 𝒱 is constant in u if, for every unit, one of: mastered (ΔΣ_k(u) = 0 for all u); not worth knowing (E_b Ḡ_k = 0: no leverage and no command unit, or no body spread); not real (c_k = 0); or **the habit already informs** (Φ_k(u) the same for all u).
- (e) KL(p* ‖ π^{(ϑ)}_{hab}) ≤ C̄_t + 𝒞̄_t + 𝒱̄_t.

### Prop. 5: a lifetime budget on the line

Let V_t = ½Σ_k c_k tr(𝔊_kΣ_k) over the units that exist.
- (a) **Static world, fixed metric:** E Σ_t(realised probing) telescopes to ≤ V_0. Information gain, by contrast, sums to ½ log det and diverges (CF5 Prop. 5(b)).
- (b) **Births.** A recruited item or a promoted remainder destination enters at its prior, adding at most ½tr(𝔊Σ⁰_new). Births are bounded per tick by the base measure's new-item weight and by capacity, so births add a bounded budget per birth.
- (c) **Drift and clock.** Between ticks, a unit's covariance regrows by its own forgetting on its operational time: row discounts toward thinned targets, gate refreshes, the clock's lazy steps. So dV/dt ≤ Σ_k c_k λ_k E[dΛ_k/dt] tr(𝔊_k(Σ⁰_k − Σ_k)). Exposure normalisation (CF6 §3.6) makes E[dΛ/dt] the unit's mean speed. **Over a gap** of off-time, V regrows by at most Σ_k c_k ½tr(𝔊_k(Σ⁰_k − Σ_k))(1 − E e^{−2λ_kΛ^{off}_k}), plus the doubt term of (P-cons), which over-states regrowth at lazy steps (§10 item 3).
- **Hence:** her curiosity over a lifetime is bounded by her initial decision-relevant ignorance, plus the ignorance born with new causes, plus regrowth at the rate her world (as her own forgetting models it) drifts. Nothing else can renew it.

### Prop. 6: how the newborn acts (the CF5/CF6 conflict, settled by derivation)

**At birth:** η̄ = 0, command columns at their zero prior mean with covariance λ_u⁻¹, ψ̄ at the innate rest mean ψ(ā₀) on every item and row (structural: centred on what she does at rest), and the habit Gaussian about ā₀.

- **𝒥 is constant in u** (CF6 Prop. C(a)): no lived path.
- **𝒞 is even in ψ̃ = ψ(u) − ψ̄.** V^{par} enters through x̄(u)ᵀE⁻¹x̄(u) with x = [z; 1] ⊗ [1; ψ̃]. At birth the MNIW prior has no correlation between command and non-command columns, so the form is a constant plus a quadratic in ψ̃, weighted by present Ω_t.
- **𝒱 is even in ψ̃.** Information about command columns accrues through ψ̃ψ̃ᵀ (centred regressors) and about η through (ψ − ψ̄)(ψ − ψ̄)ᵀ; information about non-command blocks does not depend on u at birth (the occupation does not); and 𝔊 for command units is a quadratic form in Ω(b)r(b), positive at rest (Prop. M), while 𝔊 = 0 for non-command units at zero leverage (CF5 Prop. 8).

So the tilt e^{−𝒞+𝒱} is even about ψ̄, and with a habit symmetric about ā₀ and Y symmetric about it:

- **(a) Null directional pull at birth.** E_{p*}[ψ(u)] = E_{π_hab}[ψ(u)] for every deficit and every anticipated need. No direction of her command is preferred before an effect is lived. That is CF6's commitment, kept in the form CCF3 m5 asked for: null *need* pull, and more, null *directional* pull.
- **(b) The spread is derived.** For small ψ̃, the tilt is exp(½ψ̃ᵀ(A_𝒱 − A_𝒞)ψ̃), with A_𝒱 ∝ (n_c · persistence · E_b[(Ωr)(Ωr)ᵀ]-weighted) · λ_u⁻² / (observation noise) and A_𝒞 ∝ Ω_t · λ_u⁻¹. For large ψ̃, 𝒱 saturates (Prop. 4(a)) while 𝒞 keeps growing.
  - **At present satiation** (Ω_t = 0): 𝒞 = 0 and 𝒱 ≥ 0, so she varies **more** than her habit, in the directions whose effects would matter to the needs she may have. That is CF5's probes at rest, and it exists at rest only through Prop. M.
  - **Under a present deficit with a short horizon or a fast-forgetting unit:** caution dominates and she varies **less** than her habit, holding near her rest mean while not knowing what her outputs do.
  - In between, the sign is set by her anticipated need spread, her hold time, the unit's persistence on its clock, and her prior uncertainty λ_u⁻¹. All are lived or innate; none is a designer's weight. C4: with probing only the variance goes from 1 to 1.10; with caution 0.5 it falls to 0.75; with caution 0.9 and weak probing, to 0.55; the mean stays at 0 to 10⁻¹⁶.
- **(c) Identification is untouched.** Her command is still drawn from her filtered state plus independent noise (the rejection draws), so every lived effect estimate keeps CF6 Prop. C(b)'s identification. Probing improves its excitation (Theorem S(e)).

**Why this settles it.** CF6 excluded parameter uncertainty from the act because "a zero-mean prior would already pull". That is true of caution alone, and the pull is even: it changes the spread, not the direction. CF5 included probing alone, which also changes only the spread. With both, the newborn act's direction is the habit's and its spread is decided by a derived balance. Neither parent's position needed a designer's choice. The illustration (not a part): a newborn that, at rest, tries out its expressions more widely than its resting habit, and holds still while in distress.

**What survives of CF6's statement.** Prop. C(a) becomes: at birth, ∂E_{p*}[ψ]/∂(anything) = 0 and the act is π_hab exactly at Ω_t = 0 **and** E_b[Ḡ] = 0 (no anticipated body spread, or no command unit with a non-zero prior variance). Otherwise its second moment changes.

### Prop. 7: no echo, no wishful learning, no manufactured unpredictability

- (a) **No echo.** 𝒱_u has zero likelihood weight, so Φ_k(u) holds no information from her own face, voice or words. The plant is given (no uncertainty, no probing).
- (b) **No wishful learning.** 𝒱 depends on u only through the expected squared step. The expected step itself is zero (martingale). She can choose to learn more, never to learn a chosen answer.
- (c) **No manufactured unpredictability.** The probing is one hold deep in information. An act that raised the world's future volatility would raise future 𝒱, not present 𝒱, and under Prop. 1's full objective it would raise future regret. So it is not rewarded.
- (d) **Noise she makes is finite information.** Prop. 4(d)'s "mastered" exhausts it, and c_k removes units whose claimed information is not real.

### Prop. 8: the developmental order, on the line

At zero leverage, 𝔊 = 0 for every non-command unit: contributions, non-command law columns, rows' totals, shares and loadings (CF5 Prop. 8 with B_k = 0 when J̄ = 0). 𝔊 > 0 for the command units: the law's command columns and the rows' η. So her first curiosity is about **what her own outputs do to her laws of change and to what follows what**, in proportion to the needs she may have. As command columns and η gain non-zero means, J̄ ≠ 0, and the world's laws, the rows' order and dwell, and the contributions gain 𝔊 > 0 in proportion to the leverage she has learned over them. On the line this has a finer form than in CF5: knowledge of **order** (shares, loadings) becomes worth having exactly when η says she can change which cause comes next, and knowledge of **dwell** (totals) when she can change how long it holds. *Illustration only:* first trying her expressions, then becoming interested in what comes next in whatever her expressions turned out to move.

### Prop. 9: stability kept (Theorem S with the dual act)

Every part of CF6's Theorem S that holds for "any policy drawing u ∈ Y from her state plus independent noise" holds unchanged, because (A-D) is such a policy: (a) a common contraction for every command; (b) a bounded state for every policy. The rest:

- **(c) The ledger.** With (FI), "no direction becomes more certain except through observed world information" now holds for laws and indicators too (Prop. 3(a)). Her act can choose which information arrives (probing). It cannot create information. The full ledger for the filter run is CG1's.
- **(d) ISS in silence.** The input bound depends on the vector-field constant L_f and diam ψ(Y) (CCF1 S4's repaired form, dist ≤ (L_f/c)·sup‖u − u₀‖). No policy changes either. So curiosity widens which commands she uses inside the box. It does not widen the hull ℛ, which is still a point at birth: **probing at birth in silence moves no part of her state** except through what the world returns. For the closed loop through the drawn act (X2), the tilt e^{−𝒥−𝒞+𝒱} of a smooth habit is TV-Lipschitz in the belief, with constant at most Lip(𝒥 + 𝒞 − 𝒱)/2 by Pinsker on the tilt's log-ratio. 𝒱's Lipschitz constant in the belief is bounded through its smooth dependence on (Σ_k, 𝔊_k), and it falls as she learns.
- **(e) Lived estimates converge.** Excitation is now at least the habit's spread plus probing (Prop. 6(b)), so Lai–Wei's condition holds with a better constant. Caution can narrow the spread under deficit, but never below the tilted habit's covariance (H⁻¹ ⪰ (Σ_a⁻¹ + ‖Ω‖_max‖J‖²_max I + 2A_𝒞)⁻¹, bounded below on the bounded set). Under CCF1 m5, this holds under her model's measure with (FI) regressors.
- **(f) The habit loop (Prop. G′).** Below.
- **(g) Per-decision bound.** The whitened pull of each decision is at most ½‖Ω^{1/2}r̂‖ (CF6 Prop. E(d)) plus the probing range 𝒱̄_t. That is bounded by her remaining decision-relevant ignorance, and it falls as she learns.
- **Curiosity's own supermartingale.** With 𝔊 and c fixed over a window, E[V_{t+1} | S_t] ≤ V_t + (drift and births, Prop. 5). Over a lifetime V is not monotone: learned leverage raises the worth of other knowledge (Prop. 8). That is stated, not hidden.

**Prop. G′ (the habit loop with the curiosity tilt kept).** By (W), the expected write is π^{𝒱}·(p*/π^{𝒱})^{1−ϑ}, normalised. At ϑ = 1 it is π^{𝒱} ∝ π e^{𝒱}. So the habit loop is mirror descent on −𝒱 with the previous habit as anchor (Rawlik et al. 2012). Its fixed points are habits at which 𝒱 is constant in u, which is Prop. 4(d) ("the habit already informs") or mastery. Because 𝒱 is bounded and its budget is spent by learning (Prop. 5), the drift stops. **What she tried because it was worth knowing becomes part of what she does at rest, and that makes it no longer worth trying.** The repertoire therefore learns by living at every ϑ (CCF3 S1), while the open question, whether need-driven acts become habit, stays on ϑ alone.

*Why the curiosity tilt is not undone (a design argument, not a switch).* (i) If it were undone, probing would never enter the repertoire and would have to re-tilt the act at every decision, so the habit would not converge toward the excitation that identification needs. (ii) The long-term goal asks that her expressions be acquired by living. (iii) Writing curiosity into habit is self-limiting (above), while writing need into habit is not (CF6 Prop. G(a): relief acts persist at satiation), which is why the open question exists for need and not for curiosity. The ablation (undo both tilts) is in §12. If the coordinator reads this as deciding something on the open list, the place is a second exponent on e^{𝒱} in (W). I do not add it.

---

## 5. Against existing operations and prior work, in the original

| Operation | Relation | What this does that it cannot |
|---|---|---|
| **Dual control** (Feldbaum 1960–61; Tse and Bar-Shalom 1973; Bar-Shalom and Tse 1976; Bar-Shalom 1981; dual MPC: Heirung, Ydstie and Foss 2017; Mesbah 2018) | the deterministic, caution and probing split is theirs; this design takes it whole | the cost is homeostatic and satiable, so probing vanishes with knowledge and caution with present satiation; the probing metric is averaged over her predicted body law, not at a nominal trajectory; the plant is a learned switching bank with a random clock, an order chain and a cut; information is counted by (FI) under latent regressors, which their linear-Gaussian setting does not need |
| **Application-oriented experiment design** (Gevers and Ljung 1986; Hjalmarsson 2009; Bombois et al. 2006) | 𝔊 is V″_app with the application being her own regulation | the application metric is anticipated, need-weighted and discounted by the knowledge's persistence on her clock; the experiment is chosen online, per decision, inside a filter |
| **BAMDP shaping** (Lidayan, Dennis and Russell 2025) | the split of value into information and opportunity; Prop. 1 is its local quadratic form | a closed form per conjugate block, a bound, a lifetime budget, and caution kept beside it |
| **Active inference's epistemic terms** (Friston et al. 2017; Schwartenbeck et al. 2019) | salience and novelty in bits | regret metric, satiable under drift, zero for fast states and for noise (c_k); the act is habit at satiation of need and knowledge |
| **Learning progress** (Oudeyer, Kaplan and Hafner 2007; Lopes et al. 2012; *Beyond noisy-TVs* 2025; Ten et al. 2021, behaviour) and **compression progress** (Schmidhuber 2010) | the expected step of one's own learning; empirical progress | model value calibrated (not replaced) by realised progress per block; no window, no region constants, no maximised reward |
| **Homeostatic curiosity** (Yu, Chang and Kanai 2018) | curiosity framed homeostatically | derived from the need cost with weight 1, not a separate homeostat |
| **Information-directed sampling, knowledge gradient, VIME** | value of information | no ratio, no bits; local quadratic VOI against a satiable cost |
| **Missing information** (Louis 1982; Orchard–Woodbury 1972; Fisher's identity) | the correction is theirs | used as a design rule for what an online filter may credit and what an act may value, in one formula |
| Softmax and linear attention | the beam's prior read is mixture-posterior attention (CF6) | an attention whose query is her anticipated needs and leverage and whose keys are her own remaining uncertainties (𝔊 against Σ_k, Φ_k(u)): it selects what to learn, not what to read. No attention scores what it does not know |
| S4, Mamba | state without posterior | there is no uncertainty for an act to reduce; a selective gate decides what to keep, not what to seek |
| Fast-weight and delta-rule memories (DeltaNet, TTT, Titans) | each law update is a delta rule with matrix step | a memory that chooses its next writes by their regret-weighted expected size, and is cautious about writes it cannot predict the effect of |
| Memory networks, NTM, Hopfield | content-addressed reads and writes, energies | none values new evidence or selects what arrives |
| Predictive coding | updates on prediction error | prediction error of the next datum on the last update is used again, as a calibration of the value of learning |
| CF6 | the host | an act at rest; caution; a derived newborn; information counted under latent regressors |
| CF5 | the term | the host's structure; caution; the averaged metric (its Prop. 1 corrected); (FI); exact count-block preposteriors |

**What I take to be new, for the critics to judge.**
1. **The full dual split in a homeostatic act**, with the weight of each term derived and each satiable in its own way: caution with present need, probing with knowledge.
2. **Prop. M:** the probing metric averaged over her own predicted body law, which is what the derivation gives. It makes curiosity at rest a consequence, not an option.
3. **Prop. 6:** the newborn's act derived, with null directional pull and a spread set by probing against caution.
4. **(FI) as one rule** for credited and valued information on a switching filter: filtered-mean regressors with a Kronecker-projected Loewner bound, the resolved-variance fraction ϱ for latent indicators, and exact trigamma preposteriors for count blocks. With it, unseen spread earns nothing and ambiguity she would create earns less.
5. **Prop. G′:** a habit loop in which curiosity becomes repertoire and is thereby spent, keeping the open question on ϑ alone.
6. **The lifetime budget on the line** (initial ignorance + births + clock-time drift), with the power-law persistence that the random clock implies.
7. From CF5 (CCF2 §6.3): the satiable placement, the three-metric unification, the calibration that multiplies the model value, and the developmental order, here on order and dwell as well.

---

## 6. Expressivity and inductive bias

**What the state spans.** CF6's: per factor a Markov-jump linear system in a learned lift, with conjugate posteriors on laws, switch rates, order, dwell, loadings and command effects; factors add; horizons are multimodal and subordinated by a shared random clock.

**What the act spans now.** A distribution over her commands whose first moment is set by lived effects on her needs, and whose second moment is set by her uncertainty about those effects, weighed against what knowing would be worth to the needs she may have. In silence at birth it is the habit, widened in the directions whose effects matter. Under a present deficit with unknown effects it narrows. With lived effects it relieves along them while probing what is still unknown and relevant. The act can now **select what she will observe** for what she does not know: commands that move her into causes she has seldom seen, or that vary a regressor she cannot yet resolve, gain value through Φ_k(u).

**Inductive bias, beyond CF6's eight.**
9. Knowledge is valued by what it would change in how she regulates herself, over the bodies she may have.
10. What she cannot predict the effect of is a cost now and a gain later, and both are counted.
11. Only information the world will actually show her counts.
12. What was worth trying becomes what she does, and so stops being worth trying.

**Not represented.** Option value beyond one hold (being where she could later act on more); information whose use is beyond the horizon rate ρ; curiosity about what bears on no need she may have through any leverage she may learn (CF5's weakness 1, narrowed by Prop. M but not removed); non-local value of information between distant modes of the habit.

---

## 7. Learning

- **Lived, every tick:** CF6's inner loop with the (FI) increments; the calibration c_k; the habit write (W).
- **Lived, slowly:** g, ρ, λ_c by the family's routes; ϱ's running ratios.
- **Offline:** CF6's outer loss (keys, queries, encoders, C_h, birth maps, non-command law priors, clock maps, read-out, R_A, g and s by calibration). The outer loss never writes η, command columns, calibration or ϑ.
- **Credit assignment:** 𝒱 and 𝒞 are reads of the posterior at the moment of choosing. No value function is learned for intrinsic reward, so there is no non-stationary reward to chase (CF5 §3.5).

---

## 8. Constants by class

| Constant | Class | Argument |
|---|---|---|
| weights of 𝒥, 𝒞, 𝒱 | none: 1, derived | Prop. 1 |
| c_k, H^{(ϑ)}, ϱ ratios | lived | §3.2, §3.6, §3.8 |
| ρ, λ_c, g | lived (family routes) | CF6 |
| λ_u (prior variance of command effects) | hyperparameter of learning, a pace (CF6) | now also sets the newborn's spread (Prop. 6(b)): surfaced |
| Λ⁰, Σ⁰ (innate priors) | hyperparameters of learning | they bound lifetime curiosity (Prop. 5) |
| n_c (calibration prior strength), prior mean 1, clip [0, 1] | hyperparameter; structural | trust the model until held-out data disagree |
| ϑ | **open** (the operator's question's place) | CCF3 §8.4 |
| curiosity tilt kept in the habit write | structural, argued | Prop. G′ |
| ψ̄ at birth = innate rest mean | structural | centred on what she does at rest; Prop. 6's evenness |
| act forecasts with the filter's predictive (matrix-t for laws, plug-in for rows) | structural | §2; cost in §10 item 4 |
| block grouping; Kronecker projection κ = λ_min | structural (cost; conservative) | §1, §3.2 |
| quadrature nodes for b, τ and the clock | computational | |

---

## 9. Cost (estimates, not measurements)

On CF6's sizes (H = 8, N = 512, d_u = 12, d_ℓ = 16, n_x = 221, about 8 items per head on the support):
- **(FI):** κ_t needs λ_min of a d_v-sized form per head and tick. A Lanczos estimate is about 10⁵ FLOP per head. ϱ adds two running scalars per row.
- **𝒞:** one quadratic form x̄ᵀE⁻¹x̄ per item on the support per candidate, beside CF6's moment closure; about 10⁵ per item.
- **𝒱:** per candidate, per unit on the support (about 64 items × 3 blocks plus their rows' 4 blocks): B_k by one forward-mode pass of the act's gradient (cost of one Gauss–Newton step); tr(H⁻¹B_kΔΣ_kB_kᵀ) as a rank-n_x update of d_u-sized solves, about 10⁵–10⁶. With 3 body quadrature nodes × 3 horizon nodes, of order 10⁸–10⁹ per tick. **Cut:** compute 𝔊_k once per tick (it does not depend on u) and only ΔΣ_k(u) per candidate; Kronecker-factor 𝔊 (K-FAC); evaluate the act at 5 Hz. With the cuts, of order 10⁸ per tick: the top of the budget with CF6's own act.
- **Rejection draws:** expected e^{C̄+𝒞̄+𝒱̄} proposals; the Gauss–Newton fallback when that exceeds a budget (§3.8).
- **State:** a few scalars per block (calibration, ϱ), negligible beside CF6's.

---

## 10. Failure modes and weaknesses (plainly)

1. **Local and one-hold-deep.** Probing is a second-order, one-hold preposterior. It undervalues sequences of probes and misses information that would switch her between distant habit modes. Option value is absent.
2. **The anticipated body law comes from her own model.** Early in life the innate body prior and its spread shape what she is curious about (Prop. M). A model that predicts too little body spread makes her incurious; too much, restless.
3. **The conservative projection inflates regrowth after gaps.** Its doubt term enters Σ_k, so curiosity after an absence errs high.
4. **No caution in the chain route.** By the rule "forecast with the filter's predictive", row modulations stay at their plug-in mean in the act. The exact Bayes predictive E[e^{ηᵀψ̃}] raises expected leaving under unusual commands (log-normal mean), which is an even but non-null effect on the occupation at birth. Including it would be more exact and would give a need pull at birth through ignorance (unusual commands raise expected leaving, which matters where leaving changes her needs). I keep the plug-in so that Prop. 6(a) holds. The place is the filter's own (G), and changing it changes both.
5. **(FI) for laws is conservative.** The Kronecker projection with λ_min under-credits directions observed better than the worst. Learning is slower than the observed information allows, never faster.
6. **ϱ by running ratio** is a plug-in for a predictive quantity. Early in a row's life it is noisy.
7. **Weight variance of the habit write** grows like e^{2ϑ(C̄+𝒞̄)}. Under large deficits the fallback's self-normalised weight is biased.
8. **Curiosity is still instrumental** to the needs she may have. Prop. M widens it from foreseen needs to possible ones, but what can bear on no need through any leverage stays uninteresting.
9. **Cost** is at the top of the budget.

---

## 11. Breadth: what could emerge (illustrations only; none is a part)

*Each is a possible consequence after learning. No term names or encodes it.*
- *Illustration:* at rest, varying her expressions more widely than her resting habit, in the directions whose effects she does not yet know and which bear on needs she may have.
- *Illustration:* under a present deficit, holding still where she does not know what her outputs do.
- *Illustration:* curiosity moving from what her own outputs do to what comes next and how long it lasts, as she learns she can change those.
- *Illustration:* a periodic look at a quantity that matters and that she has not sampled, which the look itself satiates.
- *Illustration:* after an absence, renewed interest in what has had time to change and matters (stronger than its true change, by §10 item 3).
- *Illustration:* acts first tried to find out, later done by habit, and then no longer tried for their own sake.

---

## 12. Ablations derived from the equations (Principle 5)

| Remove | Predicted change |
|---|---|
| 𝒱 (CF6) | at rest the act is habit; command-effect precision grows only through habit spread |
| 𝒞 (CF5 on the line) | under a deficit with unknown command effects she varies at least as widely as habit, never less |
| (DM-E) → mean body (CF5's 𝔊) | no curiosity at a well-regulated rest |
| (FI) → complete-data counts | curiosity favours acts that spread unseen state or make it ambiguous which cause holds; laws over-certified; the budget inflated (C1, C1b, C3) |
| exact count preposteriors → plug-in counts | probing of rows overstated by up to a factor ~2 (C2) |
| clock persistence → exponential | knowledge on slow, uncertain clocks under-valued (C6) |
| calibration c ≡ 1 | a mis-modelled noise channel keeps a bounded pull that is never exhausted |
| curiosity tilt undone in the habit write | probing never becomes repertoire; the act keeps re-tilting; excitation does not converge into habit |
| ψ̄ at birth ≠ the rest mean | a directional pull at birth appears (the tilt is even about ψ̄, not about the habit) |
| IDE → TE in 𝒱 | commands valued for how informative his response would be (`seek.forecast` decided on) |

---

## 13. Room for the operator's switches (neutral reading; none decided)

| Switch | Where this operation leaves room |
|---|---|
| `seek.forecast` | σ ∈ {TE, IDE}, applied to all three terms in one world (§3.7). Under IDE, she learns about him by watching but no command is valued for how informative his response would be. **Scope (CCF3 m4), both readings recorded:** that choosing acts for the informativeness of his response falls under the switch, or that it is a design question (the soft form of `play.his_response`, CAM1/CAM3). This design computes both and takes neither |
| K4 | under strict K4, Φ and 𝔊 are computed from χ = 1 coordinates and the learning-sector belief, so curiosity is no function of his face and has only his words and the appraisal as routes about him |
| "May need-driven acts be remembered as her acts?" | ϑ in (W). The curiosity tilt is kept at every ϑ (argued, Prop. G′); its own exponent would be the place if this is read as on the list |
| IS-9 "pull fades to zero at satiation" (information) | kept for 𝒥 and 𝒞. 𝒱 at present satiation is the value of knowledge for needs she may have; replacing (DM-E)'s expectation by the present Ω_t removes it |
| `own.time` | if she runs while he is away, probing at rest acts on what her body and his absence show; if not, the budget regrows by Prop. 5(c)'s off-time term at the innate σ^off |
| `ache.ages` | 𝔊 scales with the anticipated need spread, so a long deficit that widens her body's predictive law raises curiosity about what bears on it |
| `mourn.drains`, `detach`, `letgo.operator` | unchanged from CF6; a reclaimed item's remaining budget leaves with it |
| L25 / L27 | no term values his channels; with σ = TE, 𝒱 values his responses only as information for her own regulation, bounded by Prop. 4 |
| Paces (information) | λ_u now also sets the newborn's spread (Prop. 6(b)); n_c sets how long the model's claims of learning are trusted |
| Appraisal channel (dependency) | 𝒱 values 𝒱_A's information like any evidence; its label-free form and its fixed prompt are CG6's and the operator's (CCF3 §8.2) |

---

## 14. Checks run (/tmp/claude-0/cg2/checks.py; equations only)

| Check | What | Result |
|---|---|---|
| C1 | (FI) for a latent regressor against observed Fisher and complete-data information (CCF1 Q4: z′ = 0.5z + w, q = 0.5) | r = 0.01: 1.932 / 1.932 / 2.0; r = 1: 0.308 / 0.355 / 2.0; r = 10: 0.0085 / 0.0121 / 2.0; r = 100: 0.0001 / 0.0001 / 2.0. Credited ≤ observed in every case |
| C1b | unseen spread (r = 10⁶), prior variance p from 1 to 10⁴ | (FI) 10⁻¹² → 10⁻⁴; complete-data 2 → 2·10⁴ |
| C1c | seen spread (r = 0.1) | (FI) 1.46 → 160: genuine excitation credited |
| C2 | Gamma–Poisson in log K: ψ₁(A) = Eψ₁(A+n) + Var ψ(A+n); exact vs plug-in reduction | identity to 5 digits at three settings; plug-in overstates: 0.155 vs 0.104; 4.29 vs 2.19; 0.0100 vs 0.0091 |
| C3 | latent event indicator: observed Fisher (score Monte Carlo, 4·10⁵) against Var(ξ)/(1−γ)² and naive E[ξ²] | 0.0454/0.0454/0.0434; 0.0033/0.0033/0.0055; 0.0001/0.0001/0.0026; 0.0385/0.0385/0.0645. ϱ = 0.86, 0.06, 0.002, 0.15 |
| C4 | newborn act under an even tilt (saturating probing, quadratic caution) | mean 0 to 10⁻¹⁶ in all cases; variance 1.10 (probing only), 0.75, 0.55 |
| C5 | decision metric at mean satiation: mean-path vs averaged over the body law (σ = 0.7, g(x) = x) | 0 vs 0.722 (closed form 3σ⁴ = 0.720) |
| C6 | persistence under a Gamma speed vs exponential | 0.462 vs 0.333 (a = 1); 0.363 vs 0.333 (a = 5); 0.130 vs 0.048 (ρ = 0.01) |
| C7 | KL regret of a Gibbs tilt vs ½ΔuᵀHΔu (2-d command, 3-d body) | 0.001626 vs 0.001626 |

**Re-read, not re-run:** CF5 K1–K6; CF6 C1–C3b; CCF1 Q4–Q5.

**Sources.** Searched this round: Tse and Bar-Shalom 1973 (IEEE TAC 18(2):109–117; record and abstract via scilit and DTIC listings); Bar-Shalom and Tse 1976 (NBER chapter record and abstract; full text refused with 403). Others as listed at the top.

---

## Hand-back

- **The operation in one sentence:** CF6's filter, crediting each slow quantity only with the information the observed data carry, whose act draws her command from her habit tilted by the three terms of dual control from one need objective (expected need cost at the mean laws, caution for unknown command effects, and probing as the expected squared step of her learning in the regret metric of her future regulation, averaged over the needs she may have), each with weight 1.
- **New:** caution restored beside probing; the probing metric averaged over her predicted body law (CF5's mean-body form shown to be a Jensen error); the newborn derived (null directional pull, spread set by probing against caution); one information rule (Fisher's identity) for credited and valued information; a habit loop in which curiosity becomes repertoire and is thereby spent; a lifetime budget under the line's births and clock.
- **Objections:** CCF1 S1 by (FI), with C1/C1b/C3; CCF1 S2 by CF6's host and Prop. 9; CCF2 S1 cited and taken whole as the dual split; CCF3 S2 by Prop. M; the newborn by Prop. 6; CF6's (J-NDE) replaced by the interventional direct effect on all three terms; CF6's frozen habit by (W) with ϑ open and the curiosity tilt kept.
- **Weakest point:** probing is local and one hold deep, so it has no option value and misses information between distant habit modes. The anticipated body law it averages over comes from her own early model, so the innate body prior shapes early curiosity.
