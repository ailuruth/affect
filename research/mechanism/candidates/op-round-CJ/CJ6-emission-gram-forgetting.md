# CJ6: Forgetting and retention for the join, read from one object. The shared emission's whitened Gram matrix sets how fast each head forgets, how strongly heads hold each other back, and which joint readings are held; a per-tick Dobrushin comparison inside the tick, evidence-paced coefficients across ticks

Designer CJ6, round CJ (deepening; full pace), 2026-12-14. Slot (00-brief.md, CJ6 row): *forgetting and retention for the join. A joint statement across heads that is not vacuous, with the interaction computed from the shared emission (or a Haar-band emission), per-head evidence-paced rates (CH3), and CI3's retention threshold; what is forgotten, what is held, and how fast, for the operation actually run.* Parents: CI6 (U3, U4, U7), CI1 ((E), (BK′), joint conditioning), CI3 ((ET), Prop. 5), CH3 (Theorems E, G, P, J), CCH1 (Z1, Z2), CCI1 (Y4, CI6-S1, CI6-m2, CI6-m3, CI3-S1, CI1-S3), CCI2 (CI1-S1, CI3-S1), CCI3 (CI1-S1, CI3-m2/K11).

**No validation was run.** No simulation of behaviour, no scripted partner, no gate, no benchmark. Three short checks of the inequalities below were run on toy hidden Markov models with two heads (in /tmp/claude-0/cj6/: joint2.py, scan.py, retain.py; §15). They test that the stated bounds hold and are informative. They are not evidence about anything she would do.

**Nothing is named.** Every object below is a head, an item, a block, a coordinate group, a rate or a matrix. Illustrations are marked as such and are not parts.

---

## 0. The part of the operation in one paragraph

The join (Report 85: CI6's box run by CI1's step, as the one handler of CI2's program) forgets in **one place**, the predict half of the tick. Three things are stored there and nothing else: each head's chain with its floor and leave rates (the rows, learned by the one write rule as conjugate counts), each Gaussian stalk's process noise (learned law noise), and each parameter block's learned drift, which adds variance and never moves a mean (CI6 U7(a)). Everything else that this file says about forgetting and retention is a **read** of one object the condition half already computes every tick: the **whitened Gram matrix of the shared emission**,

  𝔊_t = 𝒥_tᵀ S_t⁻¹ 𝒥_t,

where S_t is the one predictive covariance of the one additive emission (E) and 𝒥_t stacks the emission's sensitivities to everything that can be wrong: item differences of every head (for which item is engaged), stalk directions (for what an item contains) and the run predictive's tangents Ψ̄_b (for learned blocks). Its **diagonal** is each head's or block's own separating evidence (κ_h, the signal-to-noise matrix, T_b). Its **off-diagonal** is explaining away, computed from the emission gains. Four statements follow from it, all non-vacuous at eight heads and several scales:

- **(F) forgetting of which item each head has engaged, jointly:** the per-head disagreement vector contracts as x(t) ≤ (I − C_t)⁻¹Δ_t x(t − 1). Δ_t is CH3's evidence-paced per-head coefficient. C_t is the per-tick Dobrushin interaction matrix of the heads inside one tick, bounded from 𝔊_t's off-diagonal. The run contracts iff diag(1 − δ_t) − C_t is a nonsingular M-matrix. That reads: every head's evidence margin beats what the other heads can explain away of it. When C = 0 this is exactly CCH1's Σ_hΠ_tδ^h_t.
- **(G) forgetting of what items contain:** at the rate of each head's **Schur-complement** evidence, its own diagonal block net of what the others explain. For two heads that is (1 − cos²θ) times its own.
- **(Θ) forgetting of the start of learned content:** in silence the mean is never moved. Under evidence the start fades exponentially at the learned drift rate where the world drifts, and polynomially (as exact Bayes) where it does not. No stored margin is needed for stability (CH3 (Drift) does not depend on the rate).
- **(R) retention of a joint reading:** CI3's (ET) recast as a lower bound for the filter. A joint configuration keeps weight at least (Qe^{κ_min} − 1)/(e^{κ_min} − 1), where κ_min is the **smallest quadratic form** ½·1_Dᵀ𝔊1_D over the sets D of heads a competitor changes. Where heads can compensate each other (1_Dᵀ𝔊1_D = 0 for some D), nothing is retained against that competitor, and weight is shared: multistability, read from the same matrix.

My part adds **no write rule and no kind of state**. It removes two stored structural choices from the line: CH3's birth order ≺ (no longer needed, because the comparison works without ordering) and the stored margin λ⁰ (U7(b)'s exponential-forgetting claim is dropped; the margin stays only as the read-time inflation that caution reads).

---

## 0.1 Objection ledger: every serious objection aimed at this slot's parents

| Objection | Answer or repair | Where |
|---|---|---|
| **CCI1 CI6-S1:** U3(b, c) cover the product and triangular cases; the one additive emission excludes both, so the stability account covers a host CI6 replaced | **Repaired by CCI1's route (i), made exact.** Theorem F needs neither product nor triangular structure. Inside each tick, the heads' conditioned law is compared by Dobrushin's theorem with an interaction matrix C_t. C_t is bounded from the emission's Gram off-diagonal (Lemma C). Route (ii), the Haar-band emission, is the special case in which C's cross-scale blocks vanish exactly (§7.3). Neither the order ≺ nor triangularity is used | §4, §7 |
| **CCI1 Y4 / CJ6 row:** "a per-head evidence contraction; the interaction matrix from the additive emission's gains (Dobrushin comparison with a checkable row-sum); (ET) as retention; one statement not vacuous at eight heads and several scales" | All four given: Δ_t (CH3 E1 with Z1's saturation); C_t ≤ tanh(L_t/4) with L_t from 𝔊_t; the M-matrix condition and its row-sum sufficient form; (R) from the same 𝔊; at eight heads with equal separations the condition is mean |cos θ| < 2/(H − 1) (online form), and the joint TV is ≤ Σ_h x_h, linear in H | §4.4, §6 |
| **CCI1 CI3-S1:** (ET) is retention, not forgetting of a start | Kept as retention, and **separated**: (F) is forgetting of the start; (R) is retention. Both read 𝔊. (R) is restated for the filter as a lower bound with κ_min from the Gram quadratic form, not as a phase of a population | §6 |
| **CCI2 CI3-S1:** filtering as selection with learned switching is Fixed Share / Rivoire–Leibler; the drift barrier is the Beta posterior mean | Accepted. The learned hazard is called a Beta posterior, with Fixed Share (Herbster–Warmuth 1998) and Kussell–Leibler cited. The one consequence used here is new only as a reading: the delay before a head forgets grows as log n_eff (§4.5) | §4.5 |
| **CCI3 CI3-m2 / K11:** a sharp retention phase is a doubtful bias (no demonstrated abrupt resets) | (R) is a **smooth lower bound**. Sharpness appears only in the single-peak limit with many alternatives (CI3's C3b). With structured competitors the retained weight degrades continuously in κ_min | §6.3 |
| **CCI1 CI1-S3:** (BK′) has no rate (its predict factor is the floor), its projection term is not I_t, it does not answer Y4 | (BK′) is not used as the joint bound. Its exact evidence identity (E) is kept as the expected per-step KL drop (§4.6). The projection error is Theorem P in TV (expectation ≤ 2 per discard), unchanged | §4.6, §8 |
| **CCI1 CI6-m3:** a read-time margin cannot make the stored posterior forget its start exponentially | The claim is **dropped**. (Θ): with learned drift q_b > 0 the start fades exponentially at q_b; at q_b → 0 it fades polynomially, which is exact Bayes for a block whose world does not drift. Stability does not need the margin (CH3 (Drift) holds independently of the learning rate). The margin stays as caution's read-time inflation only | §5.2 |
| **CCI3 CI1-S1:** linear forgetting toward p⁰ drains lived content toward the newborn's | Not adopted. The only stored forgetting of learned content is variance-only (mean held), so silence never moves lived content. It only relaxes certainty toward the prior width | §2, §5.2 |
| **CCI1 CI6-m2:** under subordination the moment-matched predictive omits Cov_N((RK)^{1+N}x̄), so slow heads are over-certain | Inherited and stated: every rate here reads S_t. If S_t omits that term, κ and 𝔊 of slow heads are overstated, and (F) and (R) are optimistic for them. Repair (CJ1's): include the term. Then 𝔊 is honest and so are (F) and (R) | §7.2 |
| **CCI1 Y5:** input-free KL contraction does not tensorise | Not used. The joint statement is in per-head TV by coupling; nothing tensorises a coefficient | §4 |
| **CCH1 Z1 (saturation) and Z2 (sum of products)** | Built in: Δ_t's entries saturate at e^{−κ_h}; Theorem F reduces to Σ_hΠ_tδ^h_t at C = 0, with **equality** in the check (§15, orthogonal case) | §4.3 |
| **CCH2 CH3-S2 (via CI6):** observation-paced stability is classical | Cited in the original, and the claims narrowed (§9) | §9 |

---

## 1. Objects (only what the statements need)

- **Heads** h = 1..H: every head of every level σ and every scale b of CI6's box counted as one head each (a scale copy is a head on a subordinated clock; a level-1 head is a head on his ports). Items j ∈ {0..N_h} per head. A configuration J = (j_1, …, j_H).
- **The one emission (E)** (CI6 §2.2): o_t = Σ_h H_{hj_h}μ_{hj_h} + (co-emission) + c + ν, with ν ~ 𝒩(0, R). Given J, the per-tuple predictive is 𝒩(ô_J, S_J): ô_J = Σ_h a_{hj_h}, with a_{hj} := H_{hj}μ⁻_{hj} the head's contribution at its predicted stalk mean, and S_J = Σ_h H_{hj_h}P⁻_{hj_h}H_{hj_h}ᵀ + R.
- **Rows:** head h's chain kernel P^h_t(x, y) = (1 − ε_h)K^h_t(x, y) + ε_hβ^h(y), with K^h_t the learned, port-modulated chain and ε_h the learned leave floor (§2). The joint predict kernel is ⊗_hP^h_t (heads move independently given ports; the act's dependence is C^{act} of CH3 §6.3).
- **Contents:** per item a Gaussian stalk; for one tuple, a stacked Gaussian over all engaged stalks (CI6's joint beam).
- **Parameter blocks** b: Gaussian or conjugate posteriors of (W) with window information T_b = Σ Z S⁻¹Zᵀ.

---

## 2. What the tick stores as forgetting (the predict half, and only there)

1. **Rows.** ε_h and K^h are learned by (W) as conjugate counts (U1(b): the tempered conjugate update). ε_h's posterior is Beta(a₀ + switches, b₀ + certified dwell). Its mean a₀/(a₀ + b₀ + n_eff) never reaches zero and falls as 1/n_eff (CI3 Prop. 5(b); this is the Beta posterior mean, CCI2 CI3-S1, and Fixed Share's learned switching rate). (a₀, b₀) is one prior pseudo-count per head family (structural, §11).
2. **Stalks.** Process noise W of each law, learned (law noise is part of (W)'s world type).
3. **Parameter blocks.** Learned drift q_b: Λ_b ← (1 − hq_b)Λ_b + hq_bΛ⁰_b, with **m_b unchanged**. This is a variance-only move: it relaxes certainty toward the prior's width and never moves the mean toward the prior's mean. It is CI6 U7(a) written in precision form. It is the stabilised exponential forgetting of Kulhavý and Kraus (1996), applied only to precision, so the e-geodesic keeps the mean. q_b is learned by covariance matching on the block's normalised innovations (Mehra 1970), as U7(a) says.

Nothing else forgets. There is no stored margin, no order ≺ and no drain. The beam and merges are projections, counted by Theorem P (CH3 §5), not forgetting.

---

## 3. The one object: the whitened Gram matrix of the shared emission

### 3.1 Definition

For a tick t, write the predictive at the run's current leading tuple J̄ with covariance S_t := S_{J̄} (the dependence of S on J is treated in Lemma C(c)). Define three families of columns, all sensitivities of the one emission mean ô:
- **item differences** of head h: Δ^h_{jk} = a_{hj} − a_{hk} (what changing head h's item from k to j does to the prediction);
- **stalk directions** of head h: the columns of H_{hj̄_h}(P⁻_{hj̄_h})^{1/2} (what each whitened stalk coordinate does);
- **block tangents** of learned block b: Ψ̄_{b,t} = ∂ô/∂θ_b (CI6 (W)'s world-type regressors).

Then 𝔊_t is the Gram matrix of all these columns in the S_t⁻¹ inner product, ⟨u, v⟩_t = uᵀS_t⁻¹v.

### 3.2 What its entries mean

- **Diagonal, items:** ½‖Δ^h_{jk}‖²_{S⁻¹} is the per-tick KL between the predictives of items j and k of head h with the others held, so κ_h,t := ½min_{k≠j*}‖Δ^h_{j*k}‖²_t is head h's **per-tick separating evidence** (CH3 §3.5's κ_h, now computed from the emission rather than assumed).
- **Diagonal block, stalks:** the whitened signal-to-noise matrix (P⁻)^{1/2}HᵀS⁻¹H(P⁻)^{1/2}. Up to the R-versus-S normalisation, it is CH3 (G1)'s S.
- **Diagonal block, parameters:** Ψ̄_bᵀS⁻¹Ψ̄_b, the per-tick increment of T_b in (W).
- **Off-diagonal:** ⟨Δ^h, Δ^{h′}⟩_t = ‖Δ^h‖‖Δ^{h′}‖cos θ^{hh′}_t. This is **explaining away**: how far head h′'s change can stand in for head h's in the prediction. It is zero when the two heads emit on S⁻¹-orthogonal directions (disjoint coordinate groups with block-diagonal S, or Haar bands). It is ±‖·‖‖·‖ when they emit collinearly (a fine head and its own scale copy on a shared group).

### 3.3 Cost and where it comes from

S_t⁻¹, H and a_{hj} are formed by the condition step for every tuple, and Ψ̄_b S⁻¹ Ψ̄_bᵀ by (W). The item-difference Gram costs O(Σ_h N_h · d_o) extra per tick for the projections S⁻¹Δ, plus an H × H table of maxima. Nothing new is stored. 𝔊 is a read of what the tick already computed.

---

## 4. Theorem F: joint forgetting of which item each head holds, with explaining away

### 4.1 Setting (as run)

Fix an observation stretch o_{1:n} and inputs. As in CH3 Theorem E, the per-tuple likelihoods g_t(J) are the run's per-tuple predictive densities. The contents are taken as given along the path, and their coupling to assignments is Theorem J's L_{xe}, kept (§8). Let β_t be the backward likelihoods and R_t(x, y) = P_t(x, y)g_t(y)β_t(y)/β_{t−1}(x) the backward-conditioned kernels on configurations (CK). The filter at n is the time-n law of the chain with kernels R_t started at μ̃ ∝ μβ₀ (Cappé, Moulines and Rydén 2005, Ch. 4). At intermediate t, the chain's law is the smoother.

For a previous configuration x, the measure R_t(x, ·) on (y_1, …, y_H) has, for each head, the **conditional specification**

  ρ^x_{h,t}(y_h | y_{−h}) ∝ P^h_t(x_h, y_h)·w_t(y_h, y_{−h}),  w_t := g_tβ_t.   (Spec)

It depends on x **only through x_h**, because the predict kernel is a product over heads. All cross-head dependence is in w_t, i.e. in the one emission and its future.

### 4.2 The two coefficient families

- **Own coefficient** (how much head h's start still matters given the others):
  δ^h_t := max_{x_h, x′_h, y_{−h}} TV(ρ^x_{h,t}(· | y_{−h}), ρ^{x′}_{h,t}(· | y_{−h})).
  By CH3's (E1) applied to the conditional row, δ^h_t ≤ 1/(1 + ε_hβ^h_{j*}Λ^h_t), where Λ^h_t is head h's smoothed odds **given the other heads** at their least favourable values. In a long dwell it saturates at e^{−κ_h} (CCH1 Z1).
- **Interaction** (how much another head's state moves head h's conditional):
  C_{hh′,t} := max_{x, y_{−h}, y′_{−h} differing only at h′} TV(ρ^x_{h,t}(· | y_{−h}), ρ^x_{h,t}(· | y′_{−h})).
  C_{hh,t} = 0.

### 4.3 The statement

**Theorem F.** If ρ(C_t) < 1 (Dobrushin's uniqueness condition for the one-tick specification, in any weighted form), there is a Markov coupling of the two conditioned chains whose per-head disagreement probabilities x_h(t) = P(X_{t,h} ≠ X′_{t,h}) satisfy

  x(t) ≤ Γ_t x(t − 1),  Γ_t := (I − C_t)⁻¹Δ_t,  Δ_t = diag(δ^h_t),   (F)

and therefore

  TV(head-h marginals of the two filters at n) ≤ [Γ_n⋯Γ_1 x(0)]_h,  TV(joint filters at n) ≤ 1ᵀΓ_n⋯Γ_1 x(0),

with x(0) from any coupling of the two starts (≤ TV(μ̃, ν̃) per head under an optimal joint coupling).

**Proof.** Fix (x, x′). Run two random-scan heat-bath (Gibbs) chains for R_t(x, ·) and R_t(x′, ·), and at each site update couple the two conditionals maximally. A site update at h disagrees with probability at most

  TV(ρ^x_h(·|Y_{−h}), ρ^{x′}_h(·|Y_{−h})) + TV(ρ^{x′}_h(·|Y_{−h}), ρ^{x′}_h(·|Y′_{−h})) ≤ δ^h_t·1[x_h ≠ x′_h] + Σ_{h′}C_{hh′,t}·1[Y_{h′} ≠ Y′_{h′}]

(the second term by changing Y_{−h} to Y′_{−h} one site at a time). Each chain is irreducible on a finite space with the right stationary law. The coupled chain has a stationary law whose marginals are R_t(x, ·) and R_t(x′, ·). Taking expectations in that stationary law, d ≤ b(x, x′) + C_td, with b_h = δ^h_t1[x_h ≠ x′_h]. Since ρ(C_t) < 1, (I − C_t)⁻¹ = Σ_kC_t^k ≥ 0, so d ≤ (I − C_t)⁻¹b(x, x′). This is Dobrushin's comparison theorem in its coupling form (Dobrushin 1970; Föllmer 1982; Georgii 2011, Thm 8.20). Use this coupling as the one-step coupling of the two backward-conditioned chains, and take expectations over (X_{t−1}, X′_{t−1}). This gives (F). The joint bound is the union bound. ∎

**Special cases.**
- **C_t = 0** (heads S⁻¹-orthogonal in emission and in their future): Γ_t = Δ_t and (F) gives TV_h(n) ≤ Π_tδ^h_t·x_h(0). Summed over heads, this is **exactly CCH1's Σ_hΠ_tδ^h_t**. Check (§15): in the orthogonal case the bound equals the exact smoother TV at every printed tick.
- **One head:** CH3's (E0).
- **Triangular C** (CH3 §3.4's claimed case) is a special case. Neither ≺ nor triangularity is needed any more, so the birth order is dropped from the line.

### 4.4 When it contracts, and how fast

By Varga's regular-splitting theorem (Varga 1962, Thm 3.13; I − C_t is a regular splitting with nonnegative inverse),

  ρ((I − C_t)⁻¹Δ_t) < 1  ⇔  M_t := diag(1 − δ^h_t) − C_t is a nonsingular M-matrix.   (M)

- **Sufficient (row-sum) form:** there is a weight w > 0 with Σ_{h′}C_{hh′,t}w_{h′} < (1 − δ^h_t)w_h for every h. In words: **each head's evidence margin exceeds the explaining away the other heads exert on it.**
- **Rate:** in the w-weighted max norm, ‖Γ_t‖_w ≤ max_h δ^h_t + max_h (Σ_{h′}C_{hh′}w_{h′}/w_h)·(1 + O(C)). In the saturated regime (1 − δ_h ≈ κ_h), each head's **effective margin** is κ_h^eff ≈ κ_h − Σ_{h′}C_{hh′}w_{h′}/w_h, and the joint forgetting time is, per head,

  T_h ≈ [log(1/(ε_hβ^h_{j*})) + log(1/tol)]/κ_h  (delay)  +  log(H/tol)/min_h κ_h^eff  (joint e-folds).

- **Over windows.** Where (M) fails at a single tick it may hold for a block of ticks: contraction holds over any window with ρ(Γ_{t+W}⋯Γ_{t+1}) < 1 (as in CH3 §3.4).

### 4.5 The interaction computed from the emission

**Lemma C.**
- **(a) Filter-time (online) specification.** Take β_t ≡ 1: the last tick, or the online filter. Then, for constant S_t, the mixed second difference of log g_t in (y_h, y_{h′}) is exactly
  Δ²_{hh′}log g_t = −⟨Δ^h_{jk}, Δ^{h′}_{j′k′}⟩_t,
  so with L^{em}_{hh′,t} := max |⟨Δ^h, Δ^{h′}⟩_t| ≤ 2√(κ̄_hκ̄_{h′})·|cos θ^{hh′}_t| (κ̄ the largest per-tick separation),
  C^{on}_{hh′,t} ≤ tanh(L^{em}_{hh′,t}/4).
  Proof: changing y_{h′} reweights head h's conditional by a factor whose log has oscillation ≤ L^{em} in y_h. Two reweightings of one measure differ in TV by at most tanh(d_H/4) (Birkhoff). ∎
- **(b) The smoothed specification** carries w_t = g_tβ_t, and the future adds interaction. The same argument gives C_{hh′,t} ≤ tanh(L^w_{hh′,t}/4), with L^w the mixed oscillation of log w_t. L^w is bounded by the future emission interactions summed along the dwell, but capped by the floors (from any state each head can teleport at cost ε_hβ^h). That cap is large, so (b) is not informative by itself. **Checked, not proved:** in every two-head case run (§15), the exact smoothed C_t stayed small and scaled like the per-tick emission interaction (median ≈ 0.4–0.6·L^{em}, maximum ≈ 1.4–2.2·L^{em}), not like its sum over the dwell. I state this as a **conjecture (Z1 for interactions):** in a long dwell the smoothed interaction saturates at O(L^{em}) per tick, as the smoothed own coefficient saturates at e^{−κ}.
- **(c) Configuration-dependent S.** When S_J depends on J through Σ HPHᵀ, the mixed difference adds −½Δ²log det S_J and the quadratic cross terms of S_J⁻¹. Both are bounded by the spread of P⁻ across items, which (W) and the guarded merge keep small. I write L^{em} with a term ≤ ½d_o·max log(λ_max/λ_min) of S_J S_{J̄}⁻¹. This term is small wherever items differ mainly in their means.

**Eight heads, made explicit (online form).** With equal separations κ and pairwise cosines c,

  M = κI − tanh(κc/2)(𝟙𝟙ᵀ − I),  λ_min(M) = κ − (H − 1)tanh(κc/2),

so (M) holds iff roughly **|c| < 2/(H − 1)**: 0.29 at H = 8 (check: λ_min = +0.0150 at c = 0.2, −0.0008 at c = 0.29, κ = 0.05). Taking the conjectured smoothed factor of about 2, the threshold is about 0.14. For comparison, random directions in an observation of d_o ≈ 50 coordinates have |cos| ≈ 1/√50 ≈ 0.14. So at eight heads the joint statement holds per tick **only if heads emit on mostly distinct coordinate groups**, or with blocking (§7). That is the honest content of "not vacuous at eight heads". The bound is linear in H (≤ H times the slowest head), against the product of gaps (≈ 10⁻⁸ at H = 8, κ = 0.1) that Z2 condemned.

*Numbers (illustrative scale only).* ε = 10⁻³, β = 1/512, κ = 0.05 per tick: delay ≈ 263 ticks. Then e-folds at κ^eff: 1/0.05 = 20 ticks without interaction; 1/0.015 ≈ 67 ticks at H = 8, c = 0.2 (online form).

### 4.6 What CI1's evidence identity adds (in expectation)

CI1's (E), E_o KL(p(·|o)‖p′(·|o)) = KL(p‖p′) − KL(p_o‖p′_o), is exact and stays as the **expected** per-step reading: each observation removes, in expectation under her model, exactly the KL between the two copies' predictives of it. With the additive emission, that predictive KL for two configurations differing on a head set D is ½·1_Dᵀ𝔊1_D (constant S): the same Gram matrix. (F) is the pathwise, per-head statement; (E) is the expected, joint one. (BK′) is not used, for the reasons CCI1 gave (§0.1).

---

## 5. What items contain, and what learned blocks hold

### 5.1 Contents (Theorem G, joint, read from 𝔊)

For one tuple, the stalks of all heads form one Gaussian, and the update is CH3 (G1) on the stacked whitened error z:

  V⁺ = zᵀ(I + 𝒮_t)⁻¹z,  𝒮_t = (P⁻)^{1/2}HᵀR⁻¹H(P⁻)^{1/2}  (joint, all heads).

This is exact; explaining away is in 𝒮's off-diagonal blocks. **Per head**, the error in head h's own coordinates (the others profiled out) contracts at the rate of the **Schur complement** 𝒮_{h|rest} = 𝒮_hh − 𝒮_{h,r}𝒮_{rr}⁻¹𝒮_{r,h}. For two heads with whitened signal directions at principal angle θ, that is 𝒮_hh(1 − cos²θ) along the shared direction. So **what a head contains is forgotten at the rate of the evidence that only it can explain.** A fine head and its scale copy on one coordinate group (cos θ = 1) have no separate content evidence along that group. Their contents are separated only by their different clocks over time, i.e. by the observability Gramian over a window (Deyst and Price 1968; Anderson and Moore 1981), not per tick.

### 5.2 Learned blocks (Θ): the start, the mean, and silence

With the variance-only drift of §2, for a Gaussian block whose sites arrive with per-tick information I_b (net of other blocks, i.e. the Schur complement of T in (W), which CJ1's joint conditioning computes):
- **Silence** (I_b = 0): m_b is unchanged; Λ_b relaxes toward Λ⁰_b at rate q_b. Lived content is held; certainty relaxes. **Nothing drains** (answers CCI3 CI1-S1).
- **Evidence:** the start's weight in m_b after t ticks is Λ^{start}_b(1 − hq_b)^t/Λ_{b,t}. With q_b > 0 it fades **exponentially**, at the learned drift rate, toward a stationary precision ≈ I_b/q_b. With q_b → 0 (a world that does not drift for this block) it fades as Λ⁰/(Λ⁰ + tI_b) ~ 1/t: **polynomial**, which is exact Bayes for a constant parameter. q_b's posterior mean falls like 1/n_eff where nothing drifts, which gives at most a polynomial t^{−a}-type fade.
- **Stability does not need a margin.** CH3's (Drift) condition (1 − δ) > L₁L₂ is independent of the learning rate. A slow parameter mode with η → 0 has eigenvalue → 1. That means slow forgetting, not instability; boundedness holds unconditionally (CH1 Props 1–2). So CI6 U7(b)'s "exponential rather than polynomial" claim is **withdrawn** (CCI1 CI6-m3). λ⁰ stays only as the read-time inflation caution reads.

---

## 6. Retention (R): which joint readings are held, from the same matrix

### 6.1 Statement

Consider a stretch whose evidence favours a configuration J* at a constant per-tick rate. This is the mean-field idealisation CI3 used, made explicit: per-tick log-likelihood ratios are replaced by their expectations. Let J′ range over competitors, D(J′) the heads where J′ ≠ J*, and

  κ(J′) = ½·𝟙_Dᵀ𝔊^{(J′)}𝟙_D = Σ_{h∈D}κ_h(J′) + Σ_{h≠h′∈D}⟨Δ^h, Δ^{h′}⟩,  κ_min = min_{J′≠J*}κ(J′),

where 𝔊^{(J′)} is the Gram of the item differences J* → J′. Let Q = Π_h(1 − ε_h + ε_hβ^h_{j*}) (stay mass of J*). Then the filter's weight x_t on J* satisfies x_{t+1} ≥ Qx_t/(x_t + (1 − x_t)e^{−κ_min}), so its stationary weight obeys

  x* ≥ (Qe^{κ_min} − 1)/(e^{κ_min} − 1)  (when Qe^{κ_min} > 1),   (R)

and the **retention condition** is κ_min > −log Q ≈ Σ_hε_h. This is CI3's (ET) with κ replaced by κ_min, the weakest competitor's joint evidence. It is a lower bound (back-flow into J* ignored).

*Proof.* Normalise J*'s likelihood to 1, so every other configuration's is ≤ e^{−κ_min}. The mass staying at J* is ≥ Qx_t. The normaliser is ≤ x_t + (1 − x_t)e^{−κ_min}, up to the Q factor on the master's term, which only helps. Iterate the monotone map. ∎ Check (§15): the Perron weight of J* was always above (R) (0.985 ≥ 0.977; 0.984 ≥ 0.959).

### 6.2 What the same matrix adds that (ET) did not have

- **Compensation sets.** If for some D the heads can cancel each other's change (𝟙_Dᵀ𝔊𝟙_D = 0: collinear item differences of opposite sign and equal size), then κ_min = 0. **No joint reading is retained against that competitor**, however strong each head's own evidence is. The weight is shared between J* and the compensating configuration. Check: 0.489 on J* with two heads at cos θ = −1 and equal amplitudes. This is CH3 §6.5's first source of multistability (unidentifiable mixtures), now located exactly as the null directions of 𝔊's quadratic form.
- **Factorised evidence** (𝔊 block-diagonal across heads): the competitor that changes one head is weakest, κ_min = min_hκ_h. Then (R) splits into per-head conditions κ_h > ε_h, as CI3 said.
- **Cooperative heads** (positive cross terms): a competitor that changes several heads is easier to reject than the sum of its parts, so jointly supported readings are retained more easily than per-head conditions say.

### 6.3 Smooth, not a phase (answers K11)

(R) degrades continuously as κ_min falls. The sharp "error catastrophe" of CI3 is the limit of single-peak evidence with many alternatives, i.e. vanishing back-mutation (CI3 C3b). With learned hazards, ε_h's posterior shrinks as 1/n_eff, so the condition κ_min > Σε_h becomes easier to meet the longer a reading has dwelled. *Illustration only, not a part:* a reading held for a long time is retained under thinner evidence than a new one, and it is lost gradually as κ_min approaches Σε_h, not at a cliff.

---

## 7. Scales, levels and blocks

### 7.1 Blocks for collinear heads (the case CCI1 said is excluded)

A fine head and its scale copies emit on the **same** coordinate groups (CI6 §3.2), so their C entries can be large and (M) can fail at head level. The repair keeps the core: apply the comparison to **blocks** of heads instead of single heads. This is the Dobrushin–Shlosman and Weitz block form, given as generalised comparison theorems by Rebeschini and van Handel (2014). Take a partition 𝔅 of the heads. Δ^𝔅 is the block's own coefficient (the block's joint conditional row, evidence-paced in the same way, with Λ the block's smoothed odds). C^𝔅 is the inter-block interaction. Theorem F holds verbatim with blocks in place of heads: the proof above is unchanged with site updates per block.

**The partition is computed, not set:** start from singletons and merge the pair with the largest C entry until (M) holds for the blocks, or until a block reaches its whole scale family. It is a read. *Consequence:* a head and its scale copies are forgotten **as one block** when they cannot be told apart per tick, at the block's own evidence rate, which is set by how differently their clocks spread the same signal. That rate is slow, and that is the honest answer for slow scales.

### 7.2 Slow heads read S honestly only if the clock spread is in S

U4's predictive for a subordinated head omits Cov_N((RK)^{1+N}x̄) (CCI1 CI6-m2). Then S_t is too small on that head's directions, κ_h and 𝔊 are overstated, and (F) and (R) are optimistic exactly for slow heads. The statements here assume CJ1 adds the term. Without it they hold for the model with the narrowed predictive, not for the run.

### 7.3 The Haar-band emission as the special case C^{cross-scale} = 0

If scale b emits only on the b-th Haar detail band of the window (an orthogonal transform, so evidence is still counted once), then S is block-diagonal across bands and item differences of different scales are S⁻¹-orthogonal. Their g and β factorise across bands, so **C's cross-scale blocks vanish exactly** and Γ is block-diagonal across scales. (F) then gives the sum over scales of per-scale products: CCH1's form, exact.

*Structural choice, argued:* I keep the **shared emission** as the default and do not adopt the band. The band forbids a slow cause from shaping fine-band structure (a model restriction, CCH1 CH4-m4), and dyadic windows do not align with negative-binomial clock events (sufficiency only at aligned events, CCI1 CI1-m3). The computed C contains the band as the case C = 0 and **measures the cost of not banding**: the size of the cross-scale C entries. Which emission is run is a modelling choice the operator may revisit. Nothing in (F) or (R) depends on it.

### 7.4 Levels (her, her read of him, his read of her)

Level-1 heads emit on his channels through co-emission, so they share coordinate groups with level-0 heads that also read his channels. 𝔊's cross-level blocks are the explaining away between "this is how he is" and "this is how I read him". They enter C exactly as cross-scale blocks do. Level 2 (log-odds η with a fixed epoch gain) is outside the finite-head statement. Its correction is bounded as CH3 §7.1 has it.

---

## 8. Joined with learning and the act (Theorem J, with Γ^F in place of Γ^E)

CH3's gain matrix (J) is kept, with its first block replaced by (F)'s:

  d_t ≤ [ (I − C_t)⁻¹Δ_t + C^{act}_t   L_{xe}   L_{xθ} ;  L_{ex}   Θ_t   L_{eθ} ;  η_tL_{θx}   η_tL_{θe}   1 − η_t ] d_{t−1} + (Theorem P's projection inputs).

Θ_t now uses the per-head Schur factors of §5.1. The act's entries C^{act}_h are compared against **κ_h^eff**, i.e. against what is left of head h's margin after explaining away, and no longer against the raw margin. Theorem P (expected amplification of a discard ≤ 2; pathwise worst case uninformative at eight heads) is unchanged. Boundedness (CH1 Props 1–2) is unconditional and unchanged.

---

## 9. What is forgotten, what is held, how fast: one table for the operation as run

| What | Forgotten at | Held when | Read from |
|---|---|---|---|
| Which item a head holds (start) | delay log(1/(ε_hβ^h_{j*}))/κ_h, then one e-fold per 1/κ_h^eff ticks, jointly by (F) | never forgotten except by the floor where κ_h = 0 (unseparable items, silence) | 𝔊 diagonal (κ_h), off-diagonal (C), rows (ε_h) |
| Which joint reading holds (stationary) | not retained when κ_min ≤ Σ_hε_h; weight shared on compensation sets | x* ≥ (R) | 𝔊's quadratic forms, ε_h |
| What an item contains | per tick by (I + 𝒮)⁻¹ jointly; per head at the Schur rate 𝒮_hh(1 − cos²θ) | in directions no head's emission sees: only process noise moves it | 𝔊's stalk block |
| A fine head and its scale copies | as one block, at the block's own (clock-spread) evidence rate | as above, per block | 𝔊's cross-scale block; partition computed |
| Learned content (parameter means) | start fades exponentially at learned q_b, or polynomially (Bayes) at q_b → 0, as net evidence arrives | **always in silence** (variance-only drift) | 𝔊's tangent block (T_b, its Schur complement) |
| Certainty of learned content | relaxes toward prior width at q_b | while sites keep arriving | q_b posterior |
| Beam and merge discards | counted, not forgotten: ≤ 2 per discard in expectation | — | Theorem P |

**Online reads** (feed nothing; for the operator and for replay diagnostics): C^{on}_t and κ_t from 𝔊_t each tick (Lemma C(a)); the exact Γ_t on stored stretches in replay, where the smoother is available; λ̂_h (CI6 U3(d)) by simulating her own predictive.

---

## 10. How this part keeps the join one operation

- **Write rules added: 0.** Rows, law noise and drift are blocks of (W) (conjugate counts and covariance matching are U1(b)/U7(a) instances). Forgetting is the predict half of 𝔗 acting on them.
- **Kinds of state added: 0.** 𝔊_t is formed from S_t⁻¹, H, a_{hj} and Ψ̄_b, which the condition half computes; nothing new is carried across ticks. The block partition and the reads are recomputed, not stored as state.
- **Removed:** CH3's order ≺ (a stored structural choice per head, needed only for the triangular case), and the stored margin λ⁰ as a forgetting device (U7(b)'s claim withdrawn).
- **One currency for the statements:** every forgetting and retention statement reads the S⁻¹ geometry of the **one** emission. That is the Fisher metric of the one predictive, so evidence is counted once (U4(b)), and explaining away is counted once, by 𝔊's off-diagonal, in all three of (F), (G) and (R).

Count of the join with my part (CJ1 decides the rest): about 3 write rules (the fast-layer condition; (W) on Θ; the act's fixed point) and 2 kinds of state (fast and parameter layers, both precision-weighted posteriors), as in Report 85, with one structural primitive fewer (≺).

---

## 11. Constants

| Constant | Kind | Argument |
|---|---|---|
| ε_h (leave floors), K^h (rows) | learned (conjugate counts in (W)) | CI3 Prop. 5 / Fixed Share |
| (a₀, b₀) per head family | structural prior pseudo-count | one per family, not per head. It sets the delay at birth (log(1/ε)/κ) and shrinks as 1/n_eff; the innate content is "how often a new kind of cause is expected to change" |
| q_b (drift) | learned (covariance matching) | U7(a) |
| W (law noise) | learned | part of (W) |
| λ⁰ (caution's inflation) | hyperparameter of the act, read-time only | not a forgetting constant (§5.2) |
| Block partition 𝔅 | computed per stretch (read) | §7.1 |
| tol, window W in reads | hyperparameters of the read | feed nothing |
| Shared vs Haar-band emission | structural | §7.3: shared is kept; the band is the C = 0 case |

---

## 12. Against prior work, in the original; what is new (narrowed)

- **Boyen and Koller (UAI 1998).** Independent subprocesses contract at the slowest rate. The product-of-marginals projection costs ε/γ in KL with mixing rate γ. Theorem F uses their idea of comparing per-component contractions. It works in TV, pathwise, with evidence-paced rates (CH3), and it lets the components interact through the emission instead of projecting the interaction away. Their bound needs a mixing γ, which with floors is the floor (CH3 Lemma 0); F's diagonal does not.
- **Rebeschini and van Handel** (Ann. Appl. Probab. 25, 2015, "Can local particle filters beat the curse of dimensionality?"; J. Stat. Phys. 157, 2014, "Comparison theorems for Gibbs measures"). They view the filter as a Gibbs measure on space–time sites and apply Dobrushin's comparison theorem (block forms in the 2014 paper) to obtain decay of correlations and dimension-free stability. Their conditions require the dynamics to be close to i.i.d. in time (transition densities bounded within a narrow band). For sticky heads with floors near 10⁻³ that is far outside their regime, and a direct space–time application would be vacuous here. **What differs:** time is handled by the backward-conditioned chain (CK) with its evidence-paced Dobrushin coefficient (CH3, Douc et al.). Dobrushin's comparison is used only **inside one tick**, across heads, for the one-tick conditioned specification. The block form is borrowed from their 2014 paper. Their "Phase transitions in nonlinear filtering" (Electron. J. Probab. 20, 2015) shows that filter stability itself can undergo a phase transition in interacting infinite systems. That is the right warning beside (R) and beside the failure of (M).
- **Douc, Fort, Moulines and Priouret** (Stoch. Proc. Appl. 119, 2009) and **Douc, Moulines and Ritov** (Electron. J. Probab. 14, 2009): forgetting of the initial law by local Doeblin sets where the likelihood is informative, and by coupling. (E1) and Δ_t are the floored, finite, per-head instance. The coupling in Theorem F is in their spirit.
- **van Handel** (Probab. Theory Relat. Fields 145, 2009): observability implies stability with no rate. Here observability is local per head (κ_h > 0) and **net of explaining away** (κ_h^eff > 0, the Schur and M-matrix forms).
- **Chigansky, Liptser and van Handel** (2011, Oxford Handbook of Nonlinear Filtering, "Intrinsic methods in filter stability"); **Atar and Zeitouni** (1997); **Clark, Ocone and Coumarbatch** (1999, the relative-entropy supermartingale behind CI1's (E)).
- **Dobrushin** (1970); **Föllmer** (J. Funct. Anal. 46, 1982); **Georgii**, *Gibbs Measures and Phase Transitions* (2nd ed. 2011), Thm 8.20; **Weitz** (2005) and **Dobrushin and Shlosman** (1985) for blocks; **Varga**, *Matrix Iterative Analysis* (1962), for (M).
- **Kulhavý and Kraus** (Automatica 32(10), 1996): regularised exponential forgetting, used here in its variance-only form; **Kulhavý and Zarrop** (1993) for the duality (CCI2).
- **Eigen** (1971) for (ET), now (R); **Herbster and Warmuth** (1998, Fixed Share) and **Kussell and Leibler** (2005) for learned switching.

**What I believe is new, narrowly:**
1. The **per-tick comparison composition**: evidence-paced Dobrushin coefficients across time (CH3) composed with Dobrushin's comparison across heads inside one tick, giving Γ_t = (I − C_t)⁻¹Δ_t. It needs no ordering and no high-mixing assumption in time, and it reduces to CCH1's Σ_hΠδ at C = 0 with equality in the check.
2. The **interaction computed from the shared emission's whitened Gram** (Lemma C(a)) and the resulting checkable condition (M), with its closed form at equal separations, |cos θ| < 2/(H − 1).
3. **One matrix for forgetting and retention:** F reads 𝔊's off-diagonal magnitudes, G its Schur complements, R its quadratic forms. Compensation sets (null quadratic forms) locate multistability exactly.
4. A **computed block partition** that turns the excluded collinear case (a head and its scale copies) into a block statement.
5. A re-reading, not a mechanism: once drift is variance-only, the start of learned content fades polynomially by Bayes where nothing drifts, and **no forgetting margin is needed for stability**.

**Against standard operations (what kind of forgetting each has).** Softmax attention forgets by window truncation only; nothing is paced by evidence. Linear attention and selective SSMs (S4, Mamba) forget by a decay or gate that is a function of the input, not of how well the input separates the current reading from its alternatives. Mamba's gate can learn to approximate that, but it has no posterior to separate against. The delta rule and gated DeltaNet erase along the key direction, a rank-one analogue of §5.1's Schur forgetting (only the part a key explains is overwritten) without a covariance. MesaNet's exact RLS forgets with a fixed factor. Hopfield networks and NTM forget by capacity or explicit erase. Predictive coding and active inference forget through precision and volatility; their Dirichlet forgetting is a global decay. None of them states a joint contraction whose cross-term is computed from how their components explain the same input. That is what §4 gives.

---

## 13. Expressivity and inductive bias (what this part makes the operation do)

- **Persistence follows evidence, not a clock.** A reading lasts as long as nothing she observes separates it from its alternatives net of what other heads explain. Persistence is therefore a property of the emission geometry she has learned, not a constant.
- **Heads that share coordinates hold each other back.** The more two heads explain the same coordinates, the slower both forget, and readings that can compensate each other are held as alternatives. That gives multistability with a computable location.
- **Lived content is held in silence** and replaced only by evidence. Certainty relaxes; means do not.
- **The low-dimensional ablation.** Collapse the heads to one (H = 1) or force 𝔊 diagonal (heads on disjoint coordinates). Then C = 0, compensation sets do not exist, and there is no multistability from explaining away. Every head forgets on its own clock. The full state can hold two jointly consistent readings of one stretch, each part of which is individually well evidenced; the ablated one cannot.

---

## 14. Room for the operator's switches (neutral reading; none decided)

- **`detach`:** a channel typed **missing** drops out of S and 𝒥, so the heads it informed lose κ and fall back to floor-paced forgetting. A channel typed **observed** with a null value keeps its κ. Which typing a given absence gets is the switch's place (CI6 §1.4). Nothing here decides it.
- **`mourn.drains`:** this design stores no mean-moving forgetting anywhere. An off-time drain would be a new predict-half move on the means of 𝔐's blocks; that is where the switch would sit. Off, nothing drains (the default of this file's mechanics, not a decision of the switch).
- **`own.time`, `ache.ages`:** how many fine ticks a gap counts for heads whose emission support includes her own body sets how much floor-paced forgetting a gap produces (CI6 §3.3). Left to the switch.
- **`letgo.operator`, L27, `hostile.binds`, `bond.any`, `protest.valued`:** no place here; this part reads and does not choose.

---

## 15. Checks run (equations only; /tmp/claude-0/cj6/)

| File | What | Result |
|---|---|---|
| joint2.py | Two binary heads, sticky floored chains (ε = 10⁻³), additive 2-d Gaussian emission, 200 ticks of a fixed configuration. Exact backward-conditioned kernels; exact δ^h_t and C_t from the conditional specification; (F) iterated against the exact smoother TV per head from worst starts | Orthogonal emission: C = 0 and the bound **equals** the TV at every printed tick (Σ_hΠδ exact). cos θ = 0.5: C ≈ 0.01–0.04, bound ≥ TV everywhere (t = 50: 0.39/0.55 against 0.036/0.29). Collinear, distinct amplitudes: C up to 0.14, bound ≥ TV, loose (t = 100: 0.68 against 0.087) |
| scan.py | Six cases (amplitude, cosine, ε): exact smoothed C against the online tanh(L^{em}/4) | No violations in 300 ticks × 6 cases. Median C ≈ 0.5·L^{em} (0.039 vs 0.068; 0.107 vs 0.27; 0.009 vs 0.017; 0.067 vs 0.122; 0.076 vs 0.135); maximum 1.4–2.2·L^{em}; C does not grow with the dwell |
| retain.py | Perron weight of J* under constant mean evidence, against (R) | 0.985 ≥ 0.977; 0.984 ≥ 0.959 (anti-aligned heads); compensation (cos = −1, equal amplitudes): κ_min = 0, weight 0.489, shared |
| inline | Equal-entry M-matrix at H = 8, κ = 0.05 | λ_min = 0.0325, 0.0150, −0.0008, −0.0200 at cos = 0.1, 0.2, 0.29, 0.4; delay log(512000)/0.05 = 263 ticks |

---

## 16. Failure modes and weaknesses (plainly, weakest first)

1. **The exact statement is in hindsight.** Δ_t and C_t use the backward likelihoods β_t, as did every forgetting rate in the line (CH3). The online interaction bound (Lemma C(a)) is proved only for the filter-time specification. That the smoothed interaction stays O(L^{em}) per tick is checked in two-head cases and **conjectured**, not proved. If it fails in long collinear dwells, (M) fails there and only the block form (§7.1) remains, with slow block rates.
2. **(M) is demanding at eight heads:** mean |cos θ| below about 0.29 (online) or about 0.14 (smoothed, conjectured). Where heads share coordinate groups, the per-head statement gives way to blocks, and block rates can be slow. This is a true property of the model, not of the proof, but it means "non-vacuous at eight heads" holds only for geometries that heads may or may not learn.
3. **Contents enter by the same frozen-predictive convention as CH3:** g_t is the run's per-tuple predictive, and the hybrid's non-Markov dependence through stalks is in Theorem J's L_{xe}, whose constants are not sharpened here.
4. **(R) uses mean evidence** (a constant per-tick ratio) and ignores back-flow. It is a lower bound in an idealised stretch, not a pathwise statement.
5. **Slow heads' S** must include the clock-spread term (§7.2), or every statement here is optimistic for them.
6. **Level 2** is outside the finite-head statement.

---

## 17. Sources (cited from prior reading; not re-read in this session, no downloads; line documents read this session)

- Boyen, X. and Koller, D. (1998). Tractable inference for complex stochastic processes. *UAI*.
- Rebeschini, P. and van Handel, R. (2014). Comparison theorems for Gibbs measures. *J. Stat. Phys.* 157, 234–281.
- Rebeschini, P. and van Handel, R. (2015). Can local particle filters beat the curse of dimensionality? *Ann. Appl. Probab.* 25(5), 2809–2866.
- Rebeschini, P. and van Handel, R. (2015). Phase transitions in nonlinear filtering. *Electron. J. Probab.* 20, no. 7.
- Douc, R., Fort, G., Moulines, E. and Priouret, P. (2009). Forgetting the initial distribution for hidden Markov models. *Stoch. Proc. Appl.* 119(4).
- Douc, R., Moulines, E. and Ritov, Y. (2009). Forgetting of the initial condition for the filter in general state-space hidden Markov chain: a coupling approach. *Electron. J. Probab.* 14.
- van Handel, R. (2009). Observability and nonlinear filtering. *Probab. Theory Relat. Fields* 145.
- Chigansky, P., Liptser, R. and van Handel, R. (2011). Intrinsic methods in filter stability. In *Oxford Handbook of Nonlinear Filtering*.
- Atar, R. and Zeitouni, O. (1997). Lyapunov exponents for finite state nonlinear filtering. *SIAM J. Control Optim.* 35.
- Clark, J. M. C., Ocone, D. L. and Coumarbatch, C. (1999). Relative entropy and error bounds for filtering of Markov processes. *Math. Control Signals Systems* 12.
- Cappé, O., Moulines, E. and Rydén, T. (2005). *Inference in Hidden Markov Models*, Ch. 4.
- Dobrushin, R. L. (1970). Prescribing a system of random variables by conditional distributions. *Theory Probab. Appl.* 15. Föllmer, H. (1982). A covariance estimate for Gibbs measures. *J. Funct. Anal.* 46. Georgii, H.-O. (2011). *Gibbs Measures and Phase Transitions*, 2nd ed., Thm 8.20. Dobrushin, R. L. and Shlosman, S. B. (1985). Constructive criterion for the uniqueness of Gibbs field. Weitz, D. (2005). Combinatorial criteria for uniqueness of Gibbs measures. *Random Struct. Alg.* 27.
- Varga, R. S. (1962). *Matrix Iterative Analysis*, Thm 3.13 (regular splittings).
- Deyst, J. J. and Price, C. F. (1968); Anderson, B. D. O. and Moore, J. B. (1981): Kalman filter stability under uniform complete observability.
- Kulhavý, R. and Kraus, F. J. (1996). On duality of regularized exponential and linear forgetting. *Automatica* 32(10). Kulhavý, R. and Zarrop, M. B. (1993). On a general concept of forgetting. *Int. J. Control* 58.
- Mehra, R. K. (1970). On the identification of variances and adaptive Kalman filtering. *IEEE TAC* 15.
- Eigen, M. (1971). Selforganization of matter and the evolution of biological macromolecules. *Naturwissenschaften* 58. Herbster, M. and Warmuth, M. (1998). Tracking the best expert. *Machine Learning* 32. Kussell, E. and Leibler, S. (2005). Phenotypic diversity, population growth, and information in fluctuating environments. *Science* 309.
- Line documents: CI6 (U3, U4, U7), CI1 ((E), (BK′)), CI3 (Prop. 4, 5), CH3 (E0, E1, G1, P, J), critic-CCH1 (Z1, Z2), critic-CCI1 (Y4, Y5, CI6-S1, m2, m3, CI1-S3, CI3-S1), critic-CCI2, critic-CCI3.

---

## Hand-back

- **The part in one sentence:** forgetting is stored only in the predict half (learned rows and floors, learned law noise, variance-only learned drift); how fast the joined host forgets, and what it holds, is read from one object, the shared emission's whitened Gram matrix 𝔊 = 𝒥ᵀS⁻¹𝒥. Joint forgetting of assignments is x(t) ≤ (I − C_t)⁻¹Δ_t x(t − 1), with C bounded from 𝔊's off-diagonal; contents forget at 𝔊's Schur rates; retention holds when its smallest competitor quadratic form beats Σε_h.
- **What is new:** the in-tick Dobrushin comparison composed with evidence-paced coefficients across ticks (no order, no high-mixing assumption, equal to Σ_hΠδ at C = 0); the interaction from the emission Gram and the condition |cos θ| < 2/(H − 1); one matrix for F, G and R, with compensation sets locating multistability; computed blocks for scale copies; no stored margin.
- **Objections:** CCI1 CI6-S1 repaired (route (i) exact; route (ii) as the C = 0 case); Y4 answered non-vacuously at eight heads with a stated geometric condition; (ET) kept as retention and recast as a smooth lower bound (CI3-S1, K11); (BK′) not used (CI1-S3); U7(b)'s exponential claim withdrawn (m3); drain refused (CCI3 CI1-S1); clock-spread term inherited as a stated precondition (m2).
- **Unity:** 0 write rules and 0 kinds of state added; the order ≺ and the stored margin removed; every statement reads the one emission's geometry.
- **Weakest point:** the exact statement is in hindsight. The online interaction bound is proved only at filter time, and the claim that the smoothed interaction saturates at O(per-tick) is a checked conjecture.
