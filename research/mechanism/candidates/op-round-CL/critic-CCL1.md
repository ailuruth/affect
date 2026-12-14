# Critic CCL1 on round CL: mathematics and internal consistency (CL1–CL6)

Critic CCL1, round CL (widening; full pace), 2026-12-14. Angle: shapes, well-definedness, claimed derivations and special cases re-derived, stability, what is learned and what is set.

**Read.** Round CL's 00-brief.md (binding, including its Critique section); problem-core-operation.md; brief.md (Goal, Long-term goal, Principles); the summary, Report 87 and the open-questions list of report.md; all six designs in full (CL1–CL6); critic-CCK1.md (summary, §2, §9–§11), critic-CCK2.md and critic-CCK3.md (summaries and CL slots).

**No validation was run.** No simulation of her, no partner, no gate, no benchmark. Eight short equation checks (K1–K8, §10) are in /tmp/claude-0/ccl1/ (checks.py, k6.py, k7.py). Each evaluates an identity, a root location or a closed form.

**Rules kept.** Each design's strongest form comes first. Every objection carries a repair. A design is fatal only if no repair keeps its core. S marks a serious objection (a stated claim fails, or a guarantee does not hold as written), m a minor one. No operator switch is decided, and no situation or behaviour is named in any mechanism.

---

## 1. Summary

| Design | Fatal | Serious | Minor | What re-derives |
|---|---|---|---|---|
| **CL1** reads that compose by binding | 0 | **2**: (S1) the relation blocks (A_r, δ_r) are written by a regression of chosen keys on query means, which drops the gate's normaliser. Under a posterior equal to the prior (a hop with Γ ≈ 0, no evidence), the expected update is ∇log Z ≠ 0, so the query map drifts toward dense key regions with no evidence, against the design's own rule that the gate is a sample, not a score. (S2) Prop. V4 needs independent priors over factors; the read's hops are a chain (hop j's gate reads hop j − 1), so V4 as stated gives wrong hop marginals (check K5: 0.009 against 0.15) | 6 | **V1(a)–(f)** (characteristic functions of mixtures, sums and independent joints; the Gaussian integral E_φe^{iφᵀv − ½φᵀBφ} = \|I + Σ⁻¹B\|^{−1/2}exp(−½vᵀ(Σ + B)⁻¹v); Hoeffding with range 2 gives √(2log(2M/δ)/N) = 0.074 at the stated N, M, δ); **V4** for independent priors (exact in the code limit; it is a Monte Carlo Fourier representation of the Gaussian likelihood); V5's construction |
| **CL2** the state as one code | 0 | **2**: (S1) the precision cap (CAP) holds means, so it does not lower the rate it is priced by: the held mean still carries ½log det(ΛΛ⁰⁻¹) about the record. (CAP) is a regulariser whose level is set by the innate stock C, not a rate–distortion allocation; and given CL6's Theorem R′ the join does not need it. (S2) Exact satiation (Prop. C2(a)) is shown for G_t, but the decision metric reads G_{t+τ} at forecast leads; with forecast gates the allocation moves at a present deficit of zero, against IS-9 | 5 | **(WF)** (d = min(v, μ/2), slope −μ, check K2); **C1(b)** (Lagrangian duality on the convex hull); **C3(b)** (calibration of a known channel); **C4(b)** (1/(1 + μ) given the cap); **C5(a)** (Gaussian Wyner–Ziv); **C6** (ℛ = (d/2)ΣA_i, θ = [(d/2C)Σv^{1/d}]^d); **C7** (Lloyd merge cost w_iw_j/(w_i + w_j)‖Δ‖²); **C9** (Blahut–Arimoto fixed point) |
| **CL3** contingency line and like-me read | 0 | **1**: (S1) Prop. C5(a)'s martingale-difference claim fails for the self-view as defined. enc∘render is deterministic, so ε^{sv} is the approximation error of a linear-in-κ model, a function of u. T then converges to the projection under her own act distribution, so the format Γ̄ depends on what she does (and, through K4b, on his face), as a bias, not only as a rate | 4 | **C1** (the naive slope aVarF/(a²VarF + s²) → 1/a; the instrument's exclusion); **C2** (exact invariance, including the uncertainty term); **C3** (E_T‖r − Tu‖² = ‖r − Mu‖² + tr(R⁻¹U)uᵀVu; the eigenvalues of Γ̄M lie in [0, 1) and do not increase in s); C4's counts |
| **CL4** reciprocal tick | 0 | **2**: (S1) Prop. C4(d) is false. The parabola is the condition for stability at **every** rate ratio; a complex loop gain with Re μ < 1 that violates it is stable at well-separated ratios (check K1), and her relaxation rate moves the ratio. Her forgetting can stabilise every rest point with Re μ < 1. Also (a)'s spectrum omits the dependence of her own fit on her own policy, which Berk–Nash makes generic; with it, a loop gain inside the parabola can be unstable (check K1b). (S2) Prop. C2(b)'s "a fixed member of the null" fails for the linearised law: his true learning uses his features, (R) uses her means of them, and the linearisation residual is a predictable mean, which by C2(a)'s own argument breaks the central condition at every rate | 4 | **C4(a)** ((λ + ε_H)(λ + ε_M) = ε_Hε_Mμ when her fit reads only his state); **C4(b)** (the boundary Re μ = 1 − e(Im μ)²/(1 + e)², envelope at e = 1); **C4(e)** (prior pull as rescaled μ); **C2(a)** against the join, which holds even with CK3's misfit edit in the null, because the residual's predictable part is a filter of her acts, not of her past residuals; C1(a) |
| **CL5** Stein tilt self-check | 0 | **1**: (S1) the score-based test is blind to proportions between well-separated regimes (its own C6), so adopted as written it leaves the commit nearly inert for edits that only reweight configurations, hazards or index rows. The repair the design names (log-loss increments for index edits) is sound: for mixtures with the same components, the log-ratio is bounded by the weight ratios (check K8); it must be adopted for the design to keep the commit | 5 | **S1** (∇·(m²Sfp) and the divergence theorem); **S2** (score matching quadratic in β; check C4's Student-t coefficients); **S3** (E[e^{az}] = ∞ under a polynomial tail on the side of sign a); **S4** (bounded proper-score increments, predictable bets, Ville; no tail condition); **S5** (DSM at M = S^{½} equals the Gaussian NLL up to −d); §3.5's weight m² = (ν + 1)/(ν + r²) for Student-t |
| **CL6** the join written once | 0 | **2**: (S1) the temperature η = 1 ∧ E_q[1/φ] integrates the precision formula over the non-stationary part of the posterior, where it has no meaning. The read is therefore anti-conservative exactly where tempering matters (near a unit root, few sites): at ā = 1 it gives 0.010 where the stationary part gives 0.005 and the plug-in 0 (check K4). More posterior uncertainty raises η, and the test's rate in the same block uses a conservative upper quantile. (S2) Theorem R′ is stated pathwise (sup_t), but Lemma S bounds averaged mutual information. Pointwise, the index-drop term does not scale as 1/n⁺: at n = 1000 its supremum over o is 0.165, against the averaged bound 0.00058 (check K7) | 5 | **Theorem R′'s induction** (if n⁺u ≤ M then ϑ stays ≤ M; check C1 reproduced by hand); **Lemma S** for averaged MI (the v-structure inequality); **E_q[1/φ]** closed form; **(leak)** (the coupling P(D) ≤ min(M, M̄)τ; P(D)h_G(M/P(D)) = M·h_b(P(D)/M)); **(Sep*)**; Prop. T given the truth in the null |

**Verdict in one line.** None is fatal. Each design's central claim survives its repair. Several repairs come from another design in the round: CL5's bounded weight makes CL6's Theorem R′ pathwise; CL5's divergence-comparison null repairs CL4's (adapt) component; CL6's Theorem R′ makes CL2's cap unnecessary.

---

## 2. Where the designs meet: consistency findings

**X1. Where content leaves the store (CL2: rule 1; CL6: rule 2).**
- The count is 2/2 either way, and in both the eviction leaves q unchanged (sites kept), so CL6's Theorem R′ is unaffected by the placement.
- CL6's trigger, Π_ε ≤ μ_𝒮 with μ_𝒮 the store's shadow price, is a budgeted allocation (a greedy knapsack read), not a test: it has no null and no error rate. CL2's argument (i) ("deletion is not a hypothesis") is mathematically right. Calling it a rule-2 edit is a convention that makes rule 2 two different things: an e-process crossing a price, and a knapsack.
- CL6's own price Π_ε has a first term KL(q[𝒮] ‖ q[𝒮 ∖ ε]) that is identically zero, because, by CL6 §3.3, eviction leaves q unchanged. Only the recall-predictive term is live (m2 on CL6).
- **Settlement proposed:** one place and one price, in rule 1's projection, applied to the store (CL2's form, whole-entry or graded), with rule 2 reserved for hypothesis edits (structure, merges of causes, copy births). Merges of *stored positions* are compressions of records, not hypotheses, and go with eviction. This keeps CCK1 X6's aim (one place, priced in nats) and drops its literal "R1 never deletes", whose purpose (keeping R′ and moment conservation) holds under either placement.

**X2. CK3's continuous misfit part (CL5 replaces it; CL6 keeps it).**
- CL5's S3 re-derives: for a Gaussian location class, (p_θ/p_θ°)^λ = exp(λ(δz/s² − δ²/2s²)), so E_Q[(p_θ/p_θ°)^λ] = ∞ under a polynomial tail on the side of sign δ. The η-mix integrates over both signs, so CK2's central condition fails at every rate. CL6 concedes this as its exception 12 and its weakest point.
- CL5 contains CL6's 𝔪 continuous part at m ≡ 1 (S5(c)), so the two are not rivals in denotation: CL6 = CL5 at m ≡ 1 with a Gaussian dictionary, except for the test increment.
- **Settlement proposed:** 𝔰 in place of 𝔪's continuous part, with the atom kept, and **typed increments inside one rule 2:** Stein-score bets for edits of continuous emissions and tilts, and log-likelihood increments for edits that change only index weights (proportions, hazards, rows), whose log-ratios are bounded by the weight ratios (check K8). The temperature read then moves to CL5's form, read projected onto the stationary region (which also repairs CL6 S1).

**X3. The floor on learned blocks (CL2's cap against CL6's Theorem R′).**
- CL6 proves uniform *boundedness* of the parameter rows with no floor; CL2 restores a uniform *contraction factor* 1/(1 + μ_t) with a floor. Both are correct as statements (given their assumptions).
- CCK1's CK1-S1 needed boundedness of the need bias. Both designs keep need off the parameter rows, and with need off them CL6's R′ already gives boundedness. CL2's cap is not needed for the run's bound, and it has a cost: a variance floor of 1/(n_max I) on every law once the stock binds.
- **Settlement proposed:** no cap, unless a genuine rate–distortion coarsening is wanted (see CL2 S1).

**X4. Need and the living copy (CL2 against CL6).** CL2's rate-limited sensor moves the living copy's coarse means toward the predictive in low-weight directions (its C3(d)). CL6 (after CK4) conserves every coarse moment of the living target. Both are mathematically consistent, and C3(b)'s calibration re-derives. Which line between attention and wishful belief binds is a principles question (CCL3's). I note only that the two cannot both hold in one join; CL2's fallback (identity sensor) is the conserving form.

**X5. The temperature read (CL5 against CL6).** CL5 reads the AR long-run variance at the posterior mean projected into the stationary region; CL6 reads E_q[1/φ] over the whole NIG posterior. CL6's functional is not defined on the non-stationary part (CL6 S1). CL5's choice, or the truncated expectation E_q[1/φ·𝟙_stat], is the one that matches the block's other read (the conservative quantile for the test rate).

**X6. Two readings of "her model of another" at two speeds (CL3 and CL4).** CL3 reads his fast percept through the inverse of her own self-view kernel; CL4 reads his slow learning through her own write rule under the port swap. They compose without conflict: CL3's self-view kernel T can be the face part of CL4's feature map Φ_c, and CL3's "answering world" (ρ²_< = 0 < ρ²) is exactly what CL4's (adapt) component models. Neither adds a rule or a kind.

**X7. Symbols.** CL2 uses d for the read-weight exponent of C6, a clash with the stalk dimension d elsewhere. CL1 uses Σ_r for a kernel covariance and the join's Σ for posterior covariances. CL1 and CL6 use different letters (ι and υ) for the recall index. All minor.

---

## 3. CL1: reads that compose by binding

### 3.1 Strongest form
- Under the characteristic-function code c_Φ(p)_n = E_pe^{iφ_nᵀx}, the join's own operations on beliefs are VSA operations: mixture is bundling, an independent sum is binding, an independent joint over fields is binding with independent frequency blocks, and the expected kernel is CK5's product kernel.
- The read becomes a chain of up to H content-addressed hops inside one tick. Each hop applies a learned relation (affine query map, lag, field rebinding, value map) to the previous hop's *returned belief*; keys chain and values add; the next observation scores the whole tuple by one Bayes step.
- At H = 1 with the identity relation it is CK5's read exactly. The code serves only as a certified index and a factoriser, never in the denotation.
- Unity: 2 rules, 2 kinds; caps H_max, |ℛ|_max, N, K.

### 3.2 Audit (re-derived)
- **V1(d).** With φ ~ 𝒩(0, Σ⁻¹), E_φexp(iφᵀv − ½φᵀBφ) = |Σ|^{1/2}|Σ + B|^{−1/2}exp(−½vᵀ(Σ + B)⁻¹v), with v = m_p − m_q and B = R_p + R_q. This equals (2π)^{d/2}|Σ|^{1/2}𝒩(m_p; m_q, Σ + B). Correct, and consistent with the gate (G_r)'s 𝒩(x; k_ι, R̄_ι + Σ_r).
- **V1(f).** Each term c(p)_nc(q)_n* has real part in [−1, 1]; Hoeffding gives P(|mean − E| > t) ≤ 2e^{−Nt²/2}; a union over M pairs gives t = √(2log(2M/δ)/N) = 0.0742 at N = 4096, M = 2000, δ = 0.05. Correct.
- **V4 for independent priors.** Σ_{a_{−f}}∏_lπ_l(a_l)𝒩(o − Σμ; 0, S) = c·E_φ[e^{iφᵀo}∏_l(Σ_aπ_l(a)e^{−iφᵀμ^l_a})], because E_φe^{iφᵀv} ∝ 𝒩(v; 0, S) for φ ~ 𝒩(0, S⁻¹) and the sum over the product of codebooks factorises frequency by frequency. Correct in the limit. It is, read plainly, a Monte Carlo Fourier representation of the marginal likelihood; its reading as a resonator's first step holds for the linear scores before the resonator's nonlinearity, and for synchronous (Jacobi) updates or the first factor only (m6).
- **V5.** The construction is right: a finite-store two-hop kernel is not a one-hop Gaussian-kernel gate.

### 3.3 Objections and repairs

**S1. The relation blocks learn from the match itself.** §2.6 writes (A_r, δ_r) by "responsibility-weighted regression of the chosen key k_ι on the query mean", conjugate MNIW. The exact likelihood of a chosen entry as a function of A_r is the normalised gate g(ι | A_rb + δ_r) = π_ι𝒩(A_rm + δ_r; k_ι, C)/Z_r(b), whose normaliser depends on A_r; the regression drops it.
- **Why it matters.** Under the exact likelihood, the score identity gives E_{ι∼g}[∇_A log g(ι | A)] = 0: when the observation carries no information about the hop (posterior responsibilities equal the gate, as for a navigation hop with Γ ≈ 0, or at the start, with Γ's prior centred at 0), A does not move. With Z dropped, the expected update is E_g[∇log 𝒩(k_ι; Am + δ, C)] = ∇log Z ≠ 0. For δ, it is C⁻¹(E_g[k] − m − δ): the query map converges to "where the gate already points", a fixed point that no observation chose.
- This contradicts the design's own discipline: "(G_r) is a sample, not a score: only the next observe scores."
- **Repair.** Write (A_r, δ_r) by the generalised-Bayes site of the *normalised* gate, using only the difference between posterior and prior responsibilities: ΔA ∝ Σ_ι(w^post(ι) − g(ι))∇_A log 𝒩(k_ι; A m + δ, C), as a Laplace or Gauss–Newton site (inside the join's exception 2 for non-conjugate blocks). Nothing moves without evidence. Conjugacy is lost; the count is unchanged.

**S2. V4 does not apply to the chain.** V4 assumes independent categorical priors π_f per factor. The read's prior over a tuple is a chain, T_j(ι^j | ι^{j−1}, b^{j−1}), so the sum over tuples does not factorise as ∏_lΣ_aπ_l(a)e^{−iφᵀμ}. Check K5 (two hops, a sticky transition, o = 2.4): brute-force hop-1 marginal (0.17, 0.15, 0.68); V4 with independent priors (0.13, 0.009, 0.86).
- **Repair.** The exact code-limit form for a chain is a per-frequency transfer-matrix product, p(ι^1 = a | o) ∝ π(a)·E_φ[e^{iφᵀ(o − Γd_a)}·(M_2(φ)⋯M_H(φ)𝟏)_a], with M_j(φ)_{a′a} = T_j(a | a′)e^{−iφᵀΓd_a}. Its cost is O(N·Σ_jk_jk_{j+1}); with the chain-aware form, check K5 gives (0.175, 0.149, 0.676) against (0.17, 0.15, 0.68). Hop-tuple uncertainty in Γ blurs each codebook entry by |c(𝒩(0, ΓDΓᵀ))_n| (V1(e)), which keeps the product form.

**m1. Key codes under learned metrics.** The code index uses frequencies φ_n = L_rξ_n with L_rL_rᵀ = Σ_r⁻¹ per relation, and Σ_r is learned (inverse-Wishart). Every stored key's code then depends on Σ_r and must be recomputed whenever Σ_r moves, for every relation: storage O(|ℛ|N|ℰ|), and "key codes are store entries written by replay" holds only between metric updates. *Repair:* one fixed reference metric Σ₀ ⪰ max_rΣ_r for the index only, with the certificate converted by |Σ₀|^{1/2}/|Σ_r|^{1/2} (a wider kernel dominates a narrower one up to that factor), and exact Gaussian scoring under the learned Σ_r on the kept set.

**m2. The union bound and adaptive queries.** V1(f)'s Hoeffding-plus-union bound assumes the scored pairs are fixed before the frequency draw. Her queries at tick t depend on earlier pruning, which used the same frequencies, and a life scores unboundedly many pairs. *Repair:* the uniform random-feature bound over a compact query class (Rahimi and Recht's sup bound, error O(√(d·log(diam·σ_φ)/N))), or the union bound with log T for a life of T ticks.

**m3. The pruning certificate is off by one threshold.** If |ŝ − s| ≤ t and an entry is pruned when ŝ < 2t, its true score is below 3t, not 2t. Its unscored mass is also to be compared with Z, not with Σπ. *Repair:* certify ≤ 3t·Σπ/Z, or prune at ŝ < t.

**m4. "Unlived combinations of lived parts" is overstated.** Every returned value is a whole lived innovation d_ι, and Γ_rd is linear in d with no field term. The chain reaches tuples of entries never lived together, but it does not produce content never lived. *Repair:* if wanted, add to the value the copy-deviation difference pushed through the law's tangent, (Δ_{c′} − Δ_c)∂f/∂θ, which is binding by translation (V1(b)); otherwise narrow the claim.

**m5. Hop slots when H changes.** T_j reads ι^j_{t−1}, which is undefined when H_{t−1} < j. *Repair:* carry all H_max slots, with dormant slots following stickiness only.

**m6. "First sweep".** In Kent et al.'s resonator the scores X_fᵀ(·) are followed by a nonlinearity and, in sequential updates, later factors read earlier factors' new estimates. V4 is the linear score at the prior bundle, which is a first-sweep step only for the first factor or under synchronous updates. *Repair:* state it so.

### 3.4 One operation?
Yes: 2 write rules, 2 kinds of state, provided S1's site is written as a generalised-Bayes loss of the one step (it is non-conjugate, so it joins exception 2) and S2's proposal is the chain-aware one. The relations are blocks, the hops are categorical sample sites, the code is a computational index.

### 3.5 Learned versus set
Learned: every relation block, the depth law, stickiness, copy embeddings (= Δ_c means). Set: H_max, |ℛ|_max, K, N and the frequency seed (computational), the affine form of relations (argued: closure on Gaussian mixtures). The priors that make the read degrade to CK5 under little data (λ favouring H = 1, ϖ favouring identity) are hyperparameters of learning, argued.

---

## 4. CL2: the state as one code

### 4.1 Strongest form
- Her whole state (carried point and store) is one lossy description of her lived record, decoded by her own future ticks, with her laws as side information.
- Distortion is the regret of those decoders: forecast log loss, the act's regret and the level term, all gated by need. Rate is information held beyond the side information.
- One price μ_t (the dual of an innate stock C) decides, by reverse water-filling in the decision metric, what she perceives sharply (a rate-limited sensor plus a Kalman step), what she keeps of each stored stretch direction by direction, what merges (Lloyd), what is recorded when superseded (ω_er), and how much evidence a law may hold.
- The act and habit are an online Blahut–Arimoto code.
- Unity: 2/2. Eviction moves into rule 1.

### 4.2 Audit (re-derived)
- **(WF).** min_d d + μ·½log(v/d) gives d = μ/2 and slope −μ (check K2).
- **C6.** With w(a) = a^{−d}, direction i is kept to A_i = (v_i/θ)^{1/d}, and ∫_0^{A_i}½log(A_i^d/a^d)da = (d/2)A_i, so ℛ = (d/2)ΣA_i and ΣA_i = 2C/d. θ = [(d/(2C))Σv^{1/d}]^d and μ_∞ = 2θ ∝ C^{−d}. Correct under a stationary flow of one new item per direction per tick.
- **C7.** Σw‖k − c‖² at the weighted centroid = w_iw_j/(w_i + w_j)‖k_i − k_j‖². Correct.
- **C9.** Act ∝ habit·e^{−𝒥} and habit = the act's marginal over situations sharing f is Blahut–Arimoto at slope 1 for min E𝒥 + I(S; U | F). Correct. Note it fixes the habit's need exponent at 1 (m5).
- **C3(b).** For a known linear-Gaussian channel the posterior mean is a martingale. Correct.
- **C4(b).** Given (CAP), the Kalman factor is ≤ Λ_max/(Λ_max + I) = 1/(1 + μ) at W = I. Correct.

### 4.3 Objections and repairs

**S1. The cap holds means, so it does not lower the rate it is priced by; and the join does not need it.**
- (CAP) keeps the block's mean and lowers its precision to W/μ. But the mean is the full-evidence mean, and it still carries ½log det(ΛΛ⁰⁻¹) about the record. In CL2's own terms (ℛ = information the state holds about the record beyond the side information), nothing is saved. A rate–distortion re-encoding of a Gaussian parameter at residual variance 1/Λ′ is a test channel: the mean is replaced by a shrunk, dithered description, m′ = m⁰ + a(m − m⁰) + noise, which moves the mean.
- What (CAP) does is a forgetting rule: it lowers the weight of the past mean in later updates, so it is CK1's K3 at a level set by μ_t, which is set by C. The "derived floor" is a hand-set floor moved into the innate stock.
- Its stated purpose, restoring uniform contraction on learned blocks (CCK1's CK1-S1), is met in the join without a floor by CL6's Theorem R′ once need is off the parameter rows, which CL2 also adopts (§1.4). So the cap buys nothing the join lacks and costs a variance floor 1/(n_max I) on every law once the stock binds.
- **Repair.** Either drop (CAP) (the join keeps CK1's learned relaxation, and R′ gives the run's bound), or make it a real re-encoding: shrink the mean toward the prior by the test-channel factor and dither it from the tape. That re-encoding is need-free (W_b has no G), so it does not move belief by need, but it does move means, and K3's "means held" must be dropped for capped blocks and stated.

**S2. IS-9 through the lead of G.** C2(a) proves exact satiation from γ_t = 0 ⇒ G_t ≡ 0. But §1.4's decision metric is W_a = Σ_τρ_a(τ)(F + G)_{t+τ}, "with G's lead dependence from the forward sweep". If G_{t+τ} carries forecast gates γ_{t+τ,k}, a forecast deficit moves perception's sensor, retention and merges while the present deficit is zero. That is the forecast reading of satiation that CCI3 found changes the constraint.
- **Repair.** Define G_{t+τ} with present gates only: G_{t+τ} := E[∇𝒥^{(t)}_{t+τ}∇𝒥^{(t)ᵀ}_{t+τ}] with 𝒥^{(t)} = Σ_kγ_{t,k}Q_k at lead τ. Then C2(a) holds as stated. Keep ρ's occupancy forecast uniform over classes (as §1.3 says), so no act-driven forecast enters through ρ either.

**m1. A factor of 2 between atom types.** (WF) prices distortion as d (θ = μ/2), while (CAP) prices it as the second-order regret ½W/Λ (Λ* = W/μ, check K2). Applied to a block, (WF) would give Λ = 2W/μ. So "one water level for the whole state" holds only after one convention is chosen. *Repair:* use (D)'s ½δᵀWδ everywhere, so θ_t = μ_t and (CAP), if kept, is unchanged.

**m2. Infeasibility when base layers fill the stock.** μ_t = inf{μ : ℛ(𝔈_μ) ≤ C} is +∞ when R_0 ≥ C. Then every block's cap falls to Λ⁰ and every refinement is dropped at once. *Repair:* price only the reducible part, and give rule 2 a budget term (a merge of causes commits when its rate saving times μ_t exceeds its regret), as CL2's own exception 1 asks.

**m3. The separation guarantee (C8(b)) mixes two metrics.** The merge line is a distance in the decision metric W; recall reliability is a distance in (Σ_h + R_J + R̄)⁻¹. The guarantee needs the ratio of the two metrics' extreme eigenvalues. Also, because often-read entries resist merging, the guaranteed separation is smallest where she reads most. *Repair:* state C8(b) with that eigenvalue ratio, and state the second fact beside it.

**m4. The compute budget has gone.** CK4's B budgets compute (components scored per tick); (CODE) prices the fast state's resolution as held information in the stock. That is consistent as memory, but compute is then unbudgeted. *Repair:* keep B as a compute cap beside C (one more structural constant), or price the beam per tick at μ^in-like flow units.

**m5. The Blahut–Arimoto reading sets an open exponent.** C9 needs the habit to equal the act's marginal, that is, the need exponent on habit sites at 1. The record keeps ϑ_N and ϑ_V open. *Repair:* state C9 at ϑ_N = ϑ_V = 1 and say that other values leave Blahut–Arimoto's fixed point (information only; nothing decided).

### 4.4 One operation?
Yes: 2/2. Rule 1 = Bayes step then (CODE). Rule 2 = hypothesis edits. With S1's repair (no cap) and X1's placement, CL2 is the Lagrangian form of CL6's projection plus eviction: (D) is CL6's (R*) term for term, and CL6's μ_𝒮 is CL2's μ_t restricted to whole stored entries.

### 4.5 Learned versus set
Set: C and κ_in (innate), ω_er and ϑ_R (open levers), the atom types and layers (structural, argued by successive refinability). Learned and read: ρ, W's forecast part, G's need part, μ_t (a read). The one hidden set quantity is C's scale, which decides whether μ_t is ever positive in a life, and so whether anything of §2.3–2.6 runs. It should be listed beside the stock with that consequence.

---

## 5. CL3: the contingency kernel and the like-me read

### 5.1 Strongest form
- One learned kernel of what her own exogenous draws move, per channel and lag, with her rendered face passed through the same face encoder as anyone's (the self-view), is read three ways:
  - the self–other line, as a commit-tested side of each latent group, identified by her draw within the external loop latency;
  - every shared-format percept split into what she caused, what she could have produced (through the posterior-expected inverse Γ̄ of her self-view kernel) and the rest;
  - another read as a copy of her own lived term.
- The mirroring confound is shown and removed (C1). The read is exactly invariant to recoding of the sensor (C2), and its gain grows with self-knowledge (C3).
- Unity: 0 rules and 0 kinds added.

### 5.2 Audit (re-derived)
- **C1.** The naive slope is aVarF/(a²VarF + s²) = 0.9/0.9 → 1.0 at a = 0.9, s = 0.3 (CL3's check: 0.998). The seed instrument is independent of F and every noise, so the IV slope is the causal one.
- **C2.** Under x → Ax, MᵀAᵀ(ARAᵀ)⁻¹AM = MᵀR⁻¹M; tr((ARAᵀ)⁻¹AUAᵀ) = tr(R⁻¹U); the right factor cancels A. Exact.
- **C3.** With vec(T) ~ 𝒩(vec M, V ⊗ U), E‖(T − M)u‖²_{R⁻¹} = tr(R⁻¹U)uᵀVu. Γ̄M = H⁻¹G with H = G + sV + Λ_u; the generalised eigenvalues lie in [0, 1) when Λ_u ≻ 0 and do not increase in s. Correct.

### 5.3 Objections and repairs

**S1. The self-view is deterministic, so C5's consistency claim fails, and the format depends on her own policy.**
- x^{sv} = enc(render(y)) is a deterministic function of her command. With T linear in a fixed basis κ(u), the "noise" ε^{sv} is the approximation error of that basis, a function of u, not a martingale difference independent of what chooses u. Lai–Wei consistency to a true T does not apply.
- Least squares then converges to the projection of enc∘render onto span κ under her own act distribution. That distribution depends on her policy, and under K4b on his face. So Γ̄ (the format in which she reads him) moves with what she does, as a bias, not only as the slow rate of weakness 3. A rich-get-richer loop on the format is then a loop on a biased estimate.
- **Repair.** Fit T against a fixed reference design. Her act law is known to her, so importance-weight each self-view site by ν_ref(u)/q_a(u), with ν_ref fixed (for example the defensive uniform component ν₀ of CK1's proposal). This is consistent for the ν_ref-projection whatever her policy. Add a misfit block on the self-view channel (CK3's or CL5's), so the posterior width of T reflects the basis error, which C3's gain then reads. State C5(a) as convergence to the design-weighted projection.

**m1. û is not the stated minimiser.** The minimiser of E_T‖r − Tu‖²_{R⁻¹} + ‖u − ū‖²_{Λ_u} is û = H⁻¹(MᵀR⁻¹r + Λ_uū). The design writes û = ū + Γ̄(r − Mū), which differs by H⁻¹s·tr(R⁻¹U)Vū (check K3), because the uncertainty term penalises ‖u‖, not ‖u − ū‖. *Repair:* use the exact form, or centre the command basis so that ū = 0 (then the two agree). C2 and C3 are unaffected.

**m2. C2 is the generic covariance of a properly weighted estimate.** Any GLS read transforms covariantly under invertible recodings. The content of C2 is the choice of what is inverted (her own kernel), not the invariance. For the real encoder (nonlinear, many-to-one), the read is invariant only to first order and only on the encoder's image; what the encoder discards stays borrowed. *Repair:* narrow the claim to that.

**m3. The line types every fast physical return of her output as hers.** By the definition (moved by her draw at lags < ℓ_ext), the acoustic echo is hers, and so would be any physical reflection of her render faster than τ_ext. That is Watson's perfect-contingency criterion and is consistent, but it should be stated as a consequence. "Answering" is then defined physically, not by agency.

**m4. Lag 0 inside the tick.** An S group whose law reads ψ(u_t) at ℓ = 0 requires the tick to order act before that group's predict. *Repair:* state the in-tick order (act, then the S groups' lag-0 terms), or restrict S laws to ℓ ≥ 1 with ℓ_ext ≥ 2.

### 5.4 One operation?
Yes: 2/2. It adds one structural sensor, one edit type (retype, with split), one hardware constant (ℓ_ext) and one typing clause. It replaces CJ4's static side typing, the offline actuator lift and plant inverse (narrowing CL6's exception 7), and K4b's population prior as the source of the copy's face emission. S1's repair adds only a weight on sites.

### 5.5 Learned versus set
Learned: B_{c,ℓ}, T, E, δ (lax only), σ_g (by commit). Set: ℓ_ext (a hardware fact, argued), the command basis κ (structural), the encoders (innate), the marginal-habit prior in Γ̄ (argued twice). The reference design of S1's repair would be one more structural choice.

---

## 6. CL4: the reciprocal tick

### 6.1 Strongest form
- Her model of another learner carries his learned coefficients about her as a slow stalk, ϑ_c. Its law is her own write rule under the port swap, driven by her emitted acts, so his precision about her is a deterministic read of her own record and only his means are believed.
- The commit's null gains an (adapt) component, without which a change in him that her own acts caused would be booked as a change of the world.
- His adaptation adds slow modes that lift part of CJ5's and CK5's unidentified kernel, within his memory.
- The dyad's slow flow has Berk–Nash rest points, with an explicit stability condition at every rate ratio.
- Unity: 2/2 with one exception; level 2's fixed precision becomes a read.

### 6.2 Audit (re-derived)
- **C4(a)–(b).** For ṁ = ε_H(Aϑ − m), ϑ̇ = ε_M(Bm − ϑ), det((λ + ε_H)(λ + ε_M)I − ε_Hε_MBA) = 0, so (λ + ε_H)(λ + ε_M) = ε_Hε_Mμ with μ an eigenvalue of BA. At λ = iω (ε_H = 1, e = ε_M), Re μ = 1 − ω²/e and Im μ = (1 + e)ω/e, so the boundary is Re μ = 1 − e(Im μ)²/(1 + e)². Its envelope over e is at e = 1, since max e/(1 + e)² = ¼. Correct.
- **C4(e).** Adding −κ terms gives rates ε + κ and μ scaled by ε_Hε_M/((ε_H + κ_H)(ε_M + κ_M)). Correct; note the rest point itself is then shrunk toward the prior (a bias), which (e) should state.
- **C2(a) against the join as settled.** CL6 puts CK3's misfit edit (AR on the whitened residual) in the null. The residual's predictable mean here is a filter of her past *acts*, not of her past residuals, so the AR component does not contain it (except for the part of her acts predictable from past residuals). The central condition fails at every rate even with CK3's edit in the null. So C2(a) stands against CL6.

### 6.3 Objections and repairs

**S1. Her forgetting can stabilise a complex loop gain (C4(d) is false), and the spectrum omits the dependence of her fit on her policy.**
- (b) is the condition for stability at *every* ratio. A loop gain with Re μ < 1 that violates the parabola is stable at well-separated ratios. Check K1: μ = 0.2 + 1.9i, 0.5 + 1.5i and 0.9 + 0.8i all violate the parabola, are unstable at e = 1, and are stable at e = 10⁻³ and e = 10³. CL4's own C3 check shows the same.
- Her relaxation sets ε_H = I/(ν⁰ + I/(hq)), which ranges over (0, I/ν⁰]. Slowing her own learning (small hq, so e large) stabilises every rest point with Re μ < 1. What is true is narrower: no rate stabilises a loop gain with Re μ ≥ 1.
- Separately, (a) takes θ* to depend on ϑ only. In a Berk–Nash setting her KL-best fit is weighted by her own action frequencies, so it depends on m through her policy. The Jacobian is then [[ε_H(D_mθ* − I), ε_HD_ϑθ*], [ε_MD_mϑ*, −ε_M]]. Check K1b: with μ = 0.5 (inside the parabola) and D_mθ* = 0.6 or 1.2, an eigenvalue crosses into the right half-plane (0.068, 0.527).
- **Repair.** Restate (d): "her forgetting cannot stabilise Re μ ≥ 1; for complex μ with Re μ < 1 it stabilises by separating the time scales, at the cost of slower tracking." Restate (a)–(b) with the full Jacobian and give the parabola as the case D_mθ* = 0 (correct specification, on path). The finding that "the per-agent contraction does not extend to the closed loop" survives for Re μ ≥ 1 and for D_mθ* ≠ 0.

**S2. The (adapt) component is not exact for the linearised law, so C2(b)'s validity fails by C2(a)'s own argument.**
- (R) evaluates his feature map at *her* means of his fast state, Φ_c(ẑ^c_t), and is linearised there. The other's true learning, if in (R)'s class, uses his features, Φ_c(m_c). The difference is a predictable function of the past, so the null's best member leaves a residual with a predictable conditional mean, and the central condition fails at every rate, exactly as in C2(a).
- **Repair.** Either put (adapt) and the misfit edit jointly in the null and state validity only up to the linearisation residual, which is not a guarantee; or use CL5's test for edits on copy blocks. CL5's null ("some null component is no farther in weighted Fisher divergence than the alternative's plug-in") needs no member of the null to be the truth, and its increments are bounded. That keeps (adapt) as the component that gives power and attribution, while validity no longer rests on exact specification.

**m1. P_c is not a function of her acts alone.** The Riccati recursion uses Φ_c(ẑ^c), her posterior means of his fast state, which depend on his signals. It also assumes he observes every act she emits. So P_c is a deterministic function of her whole history (acts and observations), and only under the linearisation. *Repair:* say so. If his attention is uncertain, carry an effective-count block (a Gamma on his per-tick observation weight), which is still a block of 𝒬⁺.

**m2. Shapes in (R).** ϑ_c ∈ ℝ^{d_ϑ} is declared a vector, but ϑΦ predicts a d_u-vector of her act, so ϑ is a d_u × d_Φ matrix (or its low-rank vectorisation). The gain then right-multiplies, (u − ϑΦ)(PΦ)ᵀ/σ². *Repair:* write (R) in matrix form.

**m3. C3 is generic and local.** The rank gain is shown at one generic setting (n = 2, d_o = 1, ν = 1). Condition numbers around 10⁻² at K = 30 mean the lift is weak in finite windows, as (b) says. *Repair:* state C3 as "generic rank", with the conditioning as a function of a·K.

**m4. C5 is true of any past variable under the true model.** Residuals under the true model are orthogonal to every past variable. The content of C5 is that her draw's moments test her *path model* without requiring the other's rule to be specified. *Repair:* state it that way.

### 6.4 One operation?
Yes: 2/2, plus one named exception (first-order learner), with level 2's fixed-precision handler removed. S2's repair changes the increment, not the rule.

### 6.5 Learned versus set
Learned: q_c, σ²_c, the deviations of Φ_c, Q^ϑ_c, relative-coordinate maps S_J. Set: d_ϑ (argued), K (follows the learned 1/a), the memory grid (power only), the level-2 truncation (argued), linearisation (exception 2). The habit's spread, which C6 needs to stay positive, is learned and unbounded below. CL4 names it and does not set it; nothing is decided.

---

## 7. CL5: the Stein tilt self-check

### 7.1 Strongest form
- Misfit is one conjugate block holding a log-tilt of her own running predictive, learned by score matching through a weighted Stein operator, with no normaliser anywhere. Stein innovations are martingale differences under her model for every test field, mixtures included.
- The block's reads set the learning weight (the world's learned score over hers: exactly Bayes in a Gaussian world, the IMQ form under Student-t tails), every block's temperature (always finite), and the structural test, which bets on bounded weighted-Hyvärinen differences and is valid with no tail condition.
- The log-loss test has no valid rate under polynomial tails. CK3's atom is kept.
- Unity: 2/2 with one seam.

### 7.2 Audit (re-derived)
- **S1.** (𝒜^mf)p = m²(S f)ᵀ∇p + p∇·(m²Sf) = ∇·(m²Sfp); the divergence theorem gives zero under the stated decay. Correct, mixtures included.
- **S2 and §3.5.** For an 𝒩(0, 1) base and a Student-t world, log t_ν − log φ = ½u² − ((ν + 1)/2)log(1 + u²/ν) + const, so β* = (½, −(ν + 1)/2). The weight is 1 − ∂_rh/r = (ν + 1)/(ν + r²), the efficient M-estimator weight. Correct.
- **S3.** Correct for every θ whose shift has the sign of a polynomial tail. The η-mix, over both signs, fails under any polynomial tail (m1 narrows "every θ ≠ θ°").
- **S4.** The infimum is at most the value at the true null member; |λX| ≤ ½ keeps factors positive; under the null E[X | past] ≤ 0; Ville applies. Correct. Validity needs only that the expected score difference exists, which boundedness gives. Propriety (and so the *meaning* of the null as "closer in weighted Fisher divergence") needs Q to have a C¹ density (m1).
- **B_s finite.** For Gaussian location and scale alternatives with the IMQ cap, m²·o and m²·o² stay bounded, and for Gaussian mixtures the score's divergence is bounded in the tails (one component dominates). This requires the confidence set C to be bounded, which CK2's set is.
- **S5.** ½‖S^{½}s_θ‖² + ∇·(Ss_θ) = ½(o − μ)ᵀS⁻¹(o − μ) − d. Correct.

### 7.3 Objections and repairs

**S1. Blind to proportions, so the commit loses a class of edits unless the increment is typed.**
- Edits that change only the weights between well-separated regimes (hazards, rows, index weights, and some merges) have near-zero weighted-Fisher gaps (CL5's C6: 5·10⁻⁸ against a KL of 0.83). Under (T) alone they essentially never commit. Validity holds, but the commit is inert for them.
- **Repair (the design's §7.3, made exact).** Two increments inside one rule 2, typed by edit kind:
  - Stein-score bets for edits of continuous emissions and tilts;
  - log-likelihood increments for edits that change only index weights with the components fixed.
  The latter are bounded: for mixtures with identical components, log(Σw_Jf_J/Σw′_Jf_J) lies in [min log(w/w′), max log(w/w′)] for every o, whatever the tails (check K8: range [−0.693, 0.402] within [−0.693, 0.560] over |o| ≤ 10³). So they are valid as bounded bets, with no central condition, provided the weights are bounded away from 0 (a floor on index weights, structural). Each cell keeps one increment, and Ville applies per cell. One threshold and one price stay.

**m1. What "no tail condition" trades for.** Validity needs nothing of Q beyond bounded increments. The null's meaning ("closer in weighted Fisher divergence") needs Q to have a C¹ density with vanishing boundary terms. That fails for clipped or quantised features (§13 item 4), which most sensor features are. Also S3's "every θ ≠ θ°" needs a two-sided tail. *Repair:* state the null directly as E_Q[X_s | past] ≤ 0 (always defined), and give the Fisher reading only for smooth Q; use a boundary-vanishing weight on clipped channels.

**m2. The weight loop.** m is read from 𝔰, and 𝔰's sites use m. With a dictionary that does not contain the truth, the weighted projection depends on m, so the loop is a fixed-point map whose monotonicity is argued, not shown. *Repair:* compute 𝔰's own sites with a fixed predictable reference weight (m̂ = m_IMQ(c_max), which the test already uses), and use the learned m only in the learning copies. The loop is then cut.

**m3. The learning copies' estimand changes.** Weighted DSM targets the weighted-Fisher projection, not the KL projection, while the index weights stay KL objects. The join's denotation (CL6's two-stage law) and Theorem R′ are stated for likelihood sites. *Repair:* restate the denotation as a generalised-Bayes posterior with these losses (CL6 already writes (GB)), and restate Lemma G with m²-weighted information: contraction 1 − 1/n⁺ with n⁺ counted in weighted information. The bound then improves (see CL6 S2's repair).

**m4. The living copy keeps unbounded influence until a tilt edit commits.** This is the join's typing (perception untempered), and it is consistent. It means that until a commit one extreme observation can move her live belief, and so her act, arbitrarily. *Repair:* none needed for consistency; state it as a consequence beside §3.3.

**m5. The currency seam is narrower than stated.** log E_t is still log of an e-value, compared with log(F/ρ), and the validity bound ρ/F is unchanged. What differs is only the growth rate (a Fisher gap, not a KL gap), that is, power and delay. *Repair:* state the seam as a power seam.

### 7.4 One operation?
Yes: 2/2. 𝔰 replaces 𝔪's continuous part, the learning loss changes within "the losses of the one step", and the test increment changes within rule 2. S1's typed increments keep one rule and one threshold.

### 7.5 Learned versus set
Learned: β, its precision and ageing; reads m, η_b, η_𝔰, 𝔇, B_s, λ_s. Set: the Langevin operator with scalar weight (argued), the dictionary families (argued as the smallest set containing CK3 and Student-t tails and skew), the tail grid and L, m²_min, c_max, the bet rule. The floor on index weights in S1's repair would be one more structural constant.

---

## 8. CL6: the join written once

### 8.1 Strongest form
- Every round-CK settlement is in place:
  - one generalised-Bayes step and one moment-conserving projection, with need confined to the live fast layer and to orderings;
  - the misfit edit in the test's null, at one predictable one-step rate;
  - the load, uniform over held classes and prior-range constrained;
  - eviction, merges of stored positions and erasure as one priced edit, and one κ_er over four retention paths;
  - the release in coupling form;
  - the recall bound in high-probability form.
- Two results are derived: Theorem R′ (the run's errors stay uniformly bounded with no floor, because a block contracts at the rate it learns and evidence-driven injections are at most one tick's share), and the leak conditioned on the tape.
- Count: 2/2, 17 named exceptions.

### 8.2 Audit (re-derived)
- **Theorem R′'s induction.** If ϑ_{t−1} ≤ M and n⁺_tu_t ≤ M, then ϑ_t ≤ (1 − 1/n⁺)M + M/n⁺ = M, for any n⁺ ≥ 1. With u ≤ (η̄c_θF̄ + k_b)/n⁺ and the fast rows' window contraction, the loop closes under (U). Correct given (A1).
- **Lemma S (averaged).** I(J; θ | o) = I(θ; J, o) − I(θ; o) ≤ I(θ; J, o) = I(θ; o | J), since θ ⊥ J. Correct, and the KL-to-displacement conversion gives O(1/n⁺) in prior-whitened units.
- **E_q[1/φ].** E[(1 − 1ᵀa)²/σ² | σ²] = (1 − 1ᵀā)²/σ² + 1ᵀV1 and E[1/σ²] = α/β. Correct (check K4 matches the closed form).
- **(leak).** H(N | tape) ≤ H(N | N^{sh}) ≤ h_b(P(D)) + P(D)h_G(E[N | D = 1]); the shared-proposal coupling gives P(D) ≤ E[N ∧ N^{sh}]τ ≤ min(M, M̄)τ; and P(D)h_G(M/P(D)) = M·h_b(P(D)/M). Correct (m3 on the stated range).
- **(Sep*), Prop. T, L1–L5.** As stated.

### 8.3 Objections and repairs

**S1. The temperature read integrates a formula outside its domain.**
- 1/φ = (1 − 1ᵀa)²/σ² is the inverse long-run variance only where the AR law is stationary. E_q[1/φ] integrates it over the whole NIG posterior, so explosive draws (1ᵀa > 1) count as finite-variance with positive precision.
- Check K4 (AR(1), σ² fixed): at ā = 0.95 and V = 0.01, E[1/φ] = 0.0125, the stationary part 0.0104, and the plug-in 0.0025, with 31% of the posterior non-stationary. At ā = 1.0: 0.0100, 0.0050 and 0.
- Because (1 − s)² is convex, more posterior uncertainty about the AR sum *raises* η, that is, less tempering. That is the opposite of SafeBayes's purpose, and it is inconsistent with the same block's test rate, which CL6 reads at a conservative upper posterior quantile (§4.2).
- **Repair.** η_c = 1 ∧ E_q[(1 − 1ᵀa)²/σ²·𝟙_stat(a)], with 𝟙_stat the stationarity indicator (all roots outside the unit circle). It is finite, and it reads 0 on the non-stationary mass. It has a closed form for AR(1) (a truncated Gaussian moment) and a one-dimensional quadrature in general. Or read at the posterior mean projected onto the stationary region (CL5's choice). Either way the two functionals of 𝔪 then share one attitude to risk.

**S2. Theorem R′ is stated pathwise, but Lemma S is an average.**
- The injection the run actually suffers at tick t is the index-drop term of the *realised* posterior, I_{p(·|o_t)}(J; θ_b | ι). Lemma S bounds its average over o. Pointwise, the dependence does not scale as 1/n⁺. Check K7 (two configurations with designs z = 0.3 and 1.5, prior precision n): the supremum over o of the pointwise term is 0.118, 0.127 and 0.165 at n = 10, 100, 1000, against averaged bounds 0.053, 0.0058 and 0.00058. The pointwise term is bounded by H(J) but not by d_b/(2n⁺).
- The extreme o where this happens are far tails under her model, exactly the events CL6's weakest point (heavy tails) makes common. So (A1), and with it "sup_t ϑ_b,t ≤ …", holds in expectation, not on every path.
- **Repair (either).**
  - State R′ for E[ϑ_t]. The recursion is linear with deterministic contraction factors n⁺ (Gaussian precisions do not depend on o), so the same induction gives sup_t E[ϑ_b,t] ≤ max(E ϑ₀, η̄c_θE F̄ + k_b). Or state it with high probability, with a log t union factor.
  - Or bound influence pathwise with CL5's weight. With m²‖u‖ bounded, every site's displacement is bounded by its weighted information share, and (A1) holds on every path. This is the strongest join of the round: CL5's weight makes CL6's theorem pathwise.

**m1. Lemma S's trace bound is off by one.** ½tr(S⁻¹ZΣ_bZᵀ) uses the pre-tick covariance, so per direction it is I/Λ⁻ = 1/(n⁺ − 1), not 1/n⁺. *Repair:* use ½log(n⁺/(n⁺ − 1)) ≤ 1/n⁺ for n⁺ ≥ 2 (k_b doubles), and treat n⁺ < 2 (the first ticks from a diffuse prior) by the initial-error term.

**m2. Π_ε's first term is zero.** §3.3 says that eviction leaves q unchanged (sites kept), so KL(q[𝒮] ‖ q[𝒮 ∖ ε]) ≡ 0, and "never exactly zero" holds only through the recall-predictive term. *Repair:* drop the first term and say that the price is the recall-predictive divergence.

**m3. The leak's stated range.** The monotonicity used in step 4 needs P(D)/M ≤ ½, not π̄ ≤ ½. *Repair:* state π̄_s ≤ M_s/2.

**m4. Eviction is labelled a commit but has no null.** See X1. The count is unaffected. *Repair:* either accept CL2's placement in rule 1, or define rule 2 explicitly as two trigger types (an e-process crossing a price; a knapsack read crossing a shadow price) and say that only the first carries an error guarantee.

**m5. One interpretive choice.** The load's class set includes innate unlived classes (§4.3). That is a principles question (CCL3's). Mathematically both readings keep L1–L5.

### 8.4 One operation?
Yes, as the host: 2 write rules, 2 kinds of state, 17 named exceptions. With X1's placement, rule 2's definition loses its knapsack half. With X2, exception 12 (tails) is removed and one seam is added (power).

### 8.5 Learned versus set
As listed in its §10, and complete. The open levers (ϑ_R, κ_er, scope rows) are not set. ε_N (computation) and δ_D (the rate's quantile) are set. S1's repair removes nothing and sets nothing new.

---

## 9. Picks, joins, unity, the strongest operation

### 9.1 Most original and boldest
- **Most original: CL4.**
  - It carries another learner's learning as her own write rule under the port swap, with his certainty a deterministic read of her record and only his means believed. That is a new object in the line: a posterior over another's fast weights written by her own emissions.
  - It finds the (adapt) gap in the commit, which holds even against the join as settled (§6.2).
  - It gives a closed stability condition for two coupled Bayesian trackers at every rate ratio.
  - Its errors (S1, S2) are in corollaries, not in the object.
- **Boldest: CL2.** It rewrites the projection as one Lagrangian code over the whole state, changes perception itself (a need-chosen sensor), moves every exit from the store into rule 1 against the CK settlement, and claims one price for perception, memory and laws. It is the design that would change the most of the join if adopted. Its most ambitious claim (a derived floor) is the one that fails (S1).

### 9.2 Joins and special cases
- **CL6 is the host.** Each other design enters it without a rule or a kind.
- **CL1 ⊃ CK5's read** (H = 1, identity relation, Γ = γI), so CL6's read is CL1's special case. CL1's relation blocks are class-rec blocks of CL6 (the place CL6 §7 names).
- **CL2 ⊃ CL6's projection and eviction.** CL2's (D) is CL6's (R*) term for term. CL6's μ_𝒮 is CL2's μ_t restricted to whole stored entries, with the identity sensor and no cap. CL2's merges of stored positions are CL6's at a Lloyd cost.
- **CL5 ⊃ CL6's 𝔪 continuous part** at m ≡ 1 (S5(c)), and CL5's DSM site equals CL6's Gaussian site at m ≡ 1. The two tests coincide only for Gaussian location edits, and only as increments.
- **CL3's B_{c,ℓ}** are CL6's command-type blocks; Γ̄ is a read; σ_g is a κ cell. CL3 narrows CL6's exception 7.
- **CL4's ϑ_c** is a stalk group of CL6's fast layer, and (adapt) is a component of CL6's precedence null.
- **Cross-repairs found this round:**
  - CL5's bounded weight makes CL6's Theorem R′ pathwise (CL6 S2).
  - CL5's divergence-comparison null keeps CL4's (adapt) valid under linearisation (CL4 S2).
  - CL6's Theorem R′ makes CL2's cap unnecessary (CL2 S1).
  - CL5's stationary projection repairs CL6's temperature read (CL6 S1).
  - CL3's self-view kernel can be the face part of CL4's Φ_c (X6).
  - CL2's priced merges compress CL1's itemised store (CL1 §6's superposed-trace alternative is exactly a CL2 code with crosstalk as distortion).

### 9.3 Unity: the count with each design in the join

| Design | Rules added | Kinds added | Join with it | Condition |
|---|---|---|---|---|
| CL1 | 0 | 0 | **2 / 2** | relation blocks written by the normalised gate's generalised-Bayes site (S1, non-conjugate, inside exception 2); chain-aware proposal (S2) |
| CL2 | 0 | 0 | **2 / 2** | rule 1 = Bayes step then (CODE) with present-gated G (S2); no cap, or a real test-channel re-encoding (S1); eviction in rule 1 (X1) |
| CL3 | 0 | 0 | **2 / 2** | one sensor, one edit type, one hardware constant, one typing clause; self-view sites design-weighted (S1) |
| CL4 | 0 | 0 | **2 / 2** | one named exception (first-order learner); level-2 handler removed; (adapt) tested by a divergence-comparison increment (S2) |
| CL5 | 0 | 0 | **2 / 2** | increments typed by edit kind in one rule 2 (S1); one power seam |
| CL6 | (host) | (host) | **2 / 2** | 17 exceptions; R′ in expectation or with CL5's weight (S2); truncated temperature (S1) |

**The join with all six: 2 write rules and 2 kinds of state.** Three conditions are needed:
- one place for leaving the store (X1);
- one misfit block with typed increments (X2);
- no cap on parameter precision (X3).

The exceptions change by: −1 (CL6's 12, tails), +1 (power seam), +1 (CL4's first-order learner), +1 (CL1's non-conjugate relation sites, inside exception 2), and −1 in part (CL3 narrows 7).

### 9.4 Strongest operation(s)
- **The join (CL6) with CL5's misfit and test in place of CK3's continuous part** is the strongest operation of the round. It is the only combination in which the run's error bound holds pathwise (with CL5's weight), the commit is valid under heavy tails and serial misfit, and the temperature is finite and conservative.
- **CL2's (CODE)** is the strongest single new operation, as the Lagrangian form of that join's projection, once S1 and S2 are repaired.
- **CL4** is the strongest new *state*: the first object in the line that makes the dyad one coupled system without a new rule.

---

## 10. Checks (/tmp/claude-0/ccl1/; equations only)

| Id | What | Result |
|---|---|---|
| K1 | roots of (λ + 1)(λ + e) = eμ for μ violating CL4's parabola with Re μ < 1 | μ = 0.2 + 1.9i, 0.5 + 1.5i, 0.9 + 0.8i: unstable at e = 1, stable at e = 10⁻³ and 10³ (C4(d) false) |
| K1b | full Jacobian with her fit reading her own policy, μ = 0.5 (inside the parabola) | D_mθ* = 0: eigenvalues −0.29, −1.71; 0.6: +0.068; 1.2: +0.527 (unstable) |
| K2 | per-direction Lagrangian with distortion d against ½d; (CAP)'s minimiser | d* = μ/2 (WF) against μ (½d); Λ* = W/μ = 6.667 (CAP), whereas WF's convention gives 2W/μ = 13.33 |
| K3 | CL3's û against the exact minimiser (random m = 5, p = 3) | differ by H⁻¹s·tr(R⁻¹U)Vū (e.g. second coordinate −0.721 against −0.483) |
| K4 | E[(1 − a)²] over a ~ 𝒩(ā, V) against its stationary part (AR(1), σ² = 1) | ā = 0.95, V = 0.01: 0.0125 / 0.0104 / plug-in 0.0025 (31% non-stationary); ā = 1.0: 0.0100 / 0.0050 / 0; ā = 0.9, V = 0.04: 0.0500 / 0.0416 / 0.0100 |
| K5 | CL1's V4 on a two-hop chain (sticky transition, o = 2.4, S = 0.09), N = 4·10⁶ | brute (0.17, 0.15, 0.68); V4 with independent priors (0.133, 0.008, 0.859), equal to the exact independent-prior marginal; chain-aware transfer form (0.175, 0.149, 0.676) |
| K6 | averaged I(J; θ \| o) against I(θ; o \| J), prior precision 1 | 0.063 ≤ 0.316 (Lemma S holds on average) |
| K7 | sup over o of the pointwise I_{p(·\|o)}(J; θ) at prior precision n | n = 10, 100, 1000: 0.118, 0.127, 0.165, against averaged bounds 0.053, 0.0058, 0.00058 |
| K8 | log-ratio of two mixtures with identical components and weights w, w′, over \|o\| ≤ 10³ | range [−0.693, 0.402] within [log min(w/w′), log max(w/w′)] = [−0.693, 0.560] |

---

## 11. Proposed slots for round CM (deepening; up to 6)

| Slot | Deepens | Object |
|---|---|---|
| **CM1** | CL6 + CL5 | **The join written once more, with round CL's settlements.** 𝔰 in place of 𝔪's continuous part, with the atom kept. Typed increments inside one rule 2: Stein bets for continuous edits; bounded log-likelihood increments for index-weight edits, with a structural floor on index weights. The temperature read on the stationary region, sharing one risk attitude with the rate. Theorem R′ made pathwise through the bounded-influence weight, or stated in expectation. One placement for leaving the store, argued against X1. The count with every exception named |
| **CM2** | CL2 | **The state as one code, repaired.** (CODE) with present-gated G (IS-9 exact through every lead). Either no cap, or a genuine test-channel re-encoding of blocks (dithered from the tape) with what that does to "means held". One distortion convention (θ = μ). A budget term in rule 2 for base layers. Compute kept as its own cap. The living-copy sensor against CK4's conservation, stated both ways for CCL3-type judgement |
| **CM3** | CL1 | **Composition, learned without self-confirmation.** Relation blocks written by the normalised gate's score (no movement without evidence). A chain-aware Fourier proposal with an error bound for adaptive queries (a uniform random-feature bound). A fixed index metric with a certificate against learned per-relation metrics. Whether CL2's merges can stand in for a superposed trace at a stated rate |
| **CM4** | CL4 (+ CL3) | **The dyad as one coupled system, stated in full.** The full Jacobian with her fit reading her own policy (Berk–Nash); which rate ratios stabilise which loop gains, and what her relaxation can and cannot do. (adapt) tested by a divergence-comparison increment, valid under the linearisation residual. P_c with his attention uncertain. CL3's self-view kernel as the face part of his feature map |
| **CM5** | CL3 | **Perception and the line under misspecification.** The self-view kernel learned against a fixed reference design by importance weights from her known act law, with a misfit block on the self-view. The exact posterior read û. What the encoder's many-to-one map leaves borrowed. The line test's power as a function of M_t and τ_ext |
| **CM6** | CL6's proof layer | **One guarantee for the run and the commit under generalised-Bayes sites.** Lemma G and Lemma S with m²-weighted information. The commit's validity with every null component (tilt, (adapt), merge margin) present at once. The closed-loop question: R′ together with CL4's slow flow, that is, when the per-agent bound and the dyad's stability can hold together |

---

## 12. Sources

- From the line, read this round: round CL's 00-brief.md; CL1–CL6 in full; critic-CCK1.md (summary, §2, §9–§11), critic-CCK2.md and critic-CCK3.md (summaries and CL slots); report.md (summary, Report 87, open questions); brief.md; problem-core-operation.md.
- Cited as the designs state them, not re-read this session:
  - Kent, Frady, Sommer and Olshausen (resonator networks); Rahimi and Recht 2007 (random features, including the uniform bound used in CL1 m2).
  - Esponda and Pouzo 2016 (Berk–Nash; used in CL4 S1); Borkar 1997 (two time scales).
  - Hyvärinen 2005; Barp et al. 2019; Wenliang and Kanagawa; Shafer 2021, Ville 1939 (CL5).
  - Lai and Wei 1982 (CL3 S1's misspecification point follows from its assumptions).
  - Berger 1971, Cover and Thomas ch. 10 (CL2's water-filling and test channels).
  - Bissiri, Holmes and Walker 2016 (generalised Bayes; CL6).
