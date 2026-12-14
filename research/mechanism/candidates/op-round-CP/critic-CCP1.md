# Critic CCP1 on round CP: mathematics and internal consistency (CP1–CP6)

Critic CCP1, round CP (deepening; full pace), 2026-12-14. Angle (00-brief.md, Critique table): shapes, well-definedness, claimed derivations and special cases re-derived, stability, what is learned and what is set.

| Design | Serious | Minor | Fatal |
|---|---|---|---|
| CP1 the join written once with round CO's parts | 2 | 8 | no |
| CP2 censored conditioning on calibrated cells | 1 | 7 | no |
| CP3 the identified lived chart | 1 | 6 | no |
| CP4 one upward port, three rows | 1 | 5 | no |
| CP5 the mirror slot | 4 | 5 | no |
| CP6 slow scales of the join, corrected | 1 | 4 | no |

**Read.** Round CP's 00-brief.md (binding, including its Critique section); problem-core-operation.md; brief.md (Goal, Long-term goal, Principles); problem-internal-state-v2.md (IS-9 as carried); constraints.md §1–3 (K4, K4b, K7, K9, K13); report.md (the summary after round CO, Report 91, the open-questions list and its round-CO context notes); round CO: critic-CCO1.md in full (my predecessor, to check what was repaired), the summaries, cross-design findings and CP slots of critic-CCO2.md and critic-CCO3.md; CO6 through the CP designs' restatements of it. All six designs CP1–CP6 in full.

**No validation was run.** No simulation of her, no partner, no gate, no benchmark. Four short equation checks (C1–C4, §10) are in /tmp/claude-0/ccp1/checks.py with output in checks.out. Each is a counterexample or an identity on fixed numbers (an adaptive-level recursion under an adversarial bit sequence, two weight vectors under one Bayes step, a 4×4 linear system's eigenvalues, a two-signal expectation). None models her.

**Rules kept.** Each design's strongest form comes first. Every objection carries a repair. A design is fatal only if no repair keeps its core. **S** marks a serious objection (a stated claim, derivation or guarantee fails as written, or two designs that must meet contradict each other); **m** a minor one. No operator switch is decided. No situation or behaviour is named in any mechanism; illustrations in the designs are marked and are not treated as parts.

---

## 1. Summary

| Design | What re-derives | Main serious objection(s) |
|---|---|---|
| **CP1** | (CC)'s censored moments (law of total variance through the Kalman gain); Prop. CB(a) as exact Bayes on a predictable garbling; CB(b)'s bound; Prop. P(a) (Pinsker + Jensen: L√(2B_in)); Prop. P(b) (Wald's identity per tick); Prop. F(b)'s (MSS) affine-in-π argument; Prop. F(c) (V concave in c, 2H-Lipschitz); Prop. H(c) (tilt score up to O(1/M), identically zero at γ ≡ 0); (GK′); the count's arithmetic (13 apart, 8 folded) | (S1) Theorem S′(b)'s recursion δ_{t+1} ≤ (1 − δ_D)δ_t + L_t‖e_t‖ treats the Bayes step as non-expansive in total variation; it is not (C2: TV 0.010 → 0.169 in one step). (S2) Row R multiplies "that hop's contribution to the predicted mean" by L_t ≤ α^{−n_t}: unbiased per tick, but the living prior's mean can be scaled by up to α^{−M_max}, so no bound on the living copy follows |
| **CP2** | The ray exponent (a_J, μ_J, c_J); the cell likelihood (L) with its polar Jacobian; the M_k recursion; (C⊤)'s moments ŝ = M_d/M_{d−1}, v = M_{d+1}/M_{d−1} − ŝ²; Prop. 2(a), (d), (e); Prop. 3(c) and Prop. 4's (SW) for one ACI recursion; Prop. 5(a)'s error map; ν = 2/ξ for the committed tail | (S1) Prop. 3(c) ("an open stretch lasts at most ⌈1/α*⌉ ticks") and Prop. 4's (SW) are proved for one ACI level, but the design's level is the DtACI aggregate over a grid, α^c = Σϖ_iα^{(i)}. The aggregate can stay open for ever under an adversary (C1: 199 998 of 200 000 ticks at grid (0.01, 0.02, 0.05)); then U2(a)'s bound and the deterministic window count fail |
| **CP3** | Prop. W's lower bound (½log det Σ^fl + const); I1's log-ratio argument; I1(b)'s M₂ = 0; I2 (R = Λ₀ − HA⁻¹G, similarity-invariant); I3 (M₁ diagonalises every R_JR₀⁻¹; orthogonal-times-diagonal within a profile class); Prop. T (β ≥ ¼); Prop. G(a) (Ville on the true chart's product) | (S1) I1's condition (M) assumes "covariances S given the path are the same for those histories (P⁻ depends on the path, not on the observed values)". In the join's learning copies P⁻ depends on observed values (m̂-weighted conditioning; recall-gated predict), so the premise of the load-bearing step is not the tick's law, exactly as CO3's iVAE premise was not |
| **CP4** | Prop. N; (T)'s Gaussian closed form; Prop. L per signal (importance identity, linear in L because the mixture is linear in the reads); Prop. L's nonlinear bound 4Lip·λD·TV; Prop. P2′; P6′ (Σp³/Σp²); Prop. U(a) (Beta(εN/2, εN/2) from the Moran diffusion) and (b) | (S1) Prop. S′(b) states that "E[Δr_t] has no need-caused part at any tick, including later recalls of words spoken earlier". Each stored signal's term carries only its own L_σ, while its gate mass and literal belief read p_t, which earlier tilted words moved nonlinearly. Exactness holds per production, not over a stream (C4: −0.08708 against the need-free −0.08650; unweighted +0.07424) |
| **CP5** | Fisher's identity for the lift; M1 (score in range(SPᵀ)); (DW)'s Poisson estimator E Π(1 + X_n/c) = e^{E X}; (N)'s expectation and its identical zero at γ ≡ 0; M4(a) gσ²/(2 − g); Prop. F(a) (Young's inequality, any switching); F(d); E1 ((PTH)'s acceptance identity); E2 in the separable case; L1(b)'s scalar variance | (S1) L1(a): ‖KD‖₂ < 1 does not make the slow loop stable for symmetric positive **matrix** gains (C3: ‖KD‖ = 0.62, an eigenvalue with real part +0.0086). (S2) M3(b): (DW) corrects only the act's (PT′) draws, but need also tilts speech composition and, at B_in < ∞, sensing, which shape the design too, so the target is not the need-free design's projection. (S3) IS-9 is broken on the first satiated tick on timing coordinates (the design says so), while M2 says "exactly". (S4) How much of his manner becomes hers is the split of evidence between Θ^self and Δ_c, which one partner does not identify: it is set by prior widths, not learned |
| **CP6** | Prop. M (D = M + χ(x′) − Pχ(x); (GK) + C_× + C_×ᵀ); (TF) T(1)ST(1)ᵀ; Prop. J ((∂μ)(I − P) = μ∂P; the Schur complement); (Bar) by total variance; row (b)'s OU variance; the clustered-exceedance inflation (1 + λ)/(1 − λ) → (2 − θ_e)/θ_e | (S1) The taxonomy says neutral directions have "exactly three sources" (self-referential, symmetric, data-free). A fourth exists and is the one row (c) creates: a direction whose averaged drift vanishes because the performative loop term cancels an informative, non-self, non-symmetric source (CP5's κ = 1 convention). There row (c) is not "contracting on range(Ī_src)" |

**Verdict in one line.** None is fatal. Every headline construction re-derives in its stated setting. The ten serious objections are of three kinds: a contraction or stability claim proved in a weaker setting than stated (CP1 S1, CP2 S1, CP5 S1, CP6 S1); an exactness claim that holds per step but is stated over a stream or for a wider design (CP4 S1, CP5 S2, CP1 S2, CP5 S3); and a premise or a quantity that is not what the join supplies (CP3 S1, CP5 S4). Each has a repair inside the design's own grammar.

---

## 2. Where the designs meet: consistency findings

**Y1. Theorem S in the right metric (CP1 S1; CP2, CP4 and CP5 cite it).** CCO1's Z2 repair (mine, last round) wrote the weight departure as a total-variation recursion contracted by the Doeblin coefficient of the configuration kernel. That is wrong in TV: the predict step contracts, but the Bayes step can expand TV by up to the ratio of the largest to smallest configuration likelihood (C2: 0.010 → 0.169 at a likelihood ratio of 100). The Bayes step is an **isometry in Hilbert's projective metric**, and a positive kernel contracts it by Birkhoff's coefficient τ = tanh(Δ/4) < 1. A likelihood perturbed by a log-Lipschitz amount L‖e‖ moves the Hilbert distance by at most 2L‖e‖. So the repair is: d_H(w′_{t+1}, w_{t+1}) ≤ τ·(d_H(w′_t, w_t) + 2L_t‖e_t‖), summable as before, and TV ≤ (2/log 3)·tanh(d_H/4) converts at the end. CP1 writes the TV form explicitly (serious there); CP2 Prop. 5(b), CP4 Prop. S′(a) and CP5 Prop. F(e) cite "Doeblin (CCO1 Z2)" (minor there). Conclusions survive.

**Y2. One ACI recursion or an aggregate (CP2 S1; CP1 m).** Gibbs and Candès' Lemma 4.1 (α ∈ [−γ, 1 + γ]) and the window identity N − α*(n − j) = (α_{j+1} − α_{n+1})/γ hold per recursion. CP2 defines the cap from the DtACI aggregate. While the aggregate is ≤ 0 (cap open), members with α^{(i)} > 0 still have finite thresholds and still record exceedances, so members cycle out of phase and the aggregate can stay ≤ 0 indefinitely (C1). Repair (C1, second part): open the cap only when **every** member is ≤ 0 (equivalently, take the cap from max_iα^{(i)}); then an open stretch ends when the first member turns positive, ≤ ⌈1/α*⌉ ticks (longest run 9 in the same adversary), and each censored tick is an exceedance of the max member, whose own (SW) bounds the count up to a factor |Γ|. CP1 writes "γ^c learned over a grid" with one recursion; it is safe if it is one recursion with one step at a time, and should say so.

**Y3. Is the coarsening ignorable? (CP2 Lemma M against CP1's J′.)** CP2 finds that CP1's (and the CO critics') level is driven by a PIT on the raw innovation with a posterior draw J′, which the conditioning copies never observe on censored ticks. Two senses must be separated. (a) **Stepwise:** for any partition fixed before o_t, conditioning on the cell is exact Bayes against the copy's own predictive, so E_{q⁻}[w⁺] = w⁻ and E_{q⁻}[m⁺] = m⁻ hold whatever chose the partition. CP1's Prop. CB(a) holds in this sense. (b) **On a filtration:** the copy's belief is the posterior given what it observed only if everything that chose the partition is observed (Heitjan–Rubin). CP2's rings deliver (b); CP1's J′ does not. CP2 overstates when its ablation says "the martingale fails" without rings: the stepwise martingale stays; what fails is (b). By CP2's own criterion, its living copy at B_in < ∞ also fails (b), because the chart is p⁰'s predictive, built from y⁰, which p does not observe. Settlement: adopt CP2's ring statistic in the join; state CB(a) and Prop. 1 in sense (a), and Lemma M's gain as sense (b) at B_in = ∞ (or let p also condition on y⁰).

**Y4. One floor, two forms (CP1 against CP3).** CP1 declares a bin likelihood at resolution δ_c on the chart site only; CP3 declares Gaussian floor noise Σ^fl pushed through the Jacobian, which also enters the predictive covariance C^{eff} that the exact copies condition with. Both make the site bounded (CP1: ℓ ≥ 0; CP3: ℓ ≥ ½log det Σ^fl + const). In both the bound is approached, not attained, by charts that stretch the normal direction of a manifold channel without limit (CP3's own ½log(ε² + σ²_fl) → log σ_fl), so on her self-view the normal scale of the chart is set by the prior width σ_φ and the bounded coupling scales, not by data. That is harmless (normal directions are residual and unread) but should be stated. The join must pick one form; CP3's is the one that also tells the exact copies how far to trust a sensed feature, CP1's is exact for quantised features. Minor in both.

**Y5. The port: two rows or three (CP1 against CP4).** CP1's row F is CP4's rows A and S. CP1's row R (a query shift A^w f(w) whose hop contribution is multiplied by L) is CP4's reported "unstructured word key", which CP4 shows admits an exact need correction only in mixture form: the weight must multiply the word-caused **difference** of reads, (V[b + shift] − V[b]), not the hop's whole value, and the mixture weight must be bounded (CP4's slab λ ≤ 1/L̄). So CP1's row R is admissible only as a special case of CP4's (R) with a free shift (this is CP1 S2's repair). Over a stream both designs are need-free in first moments per production only (CP4 S1; CP1's Prop. P(c) says this honestly).

**Y6. The habit: frozen (CP1) is the mirror slot at zero lift weight (CP5).** CP1 removes every self-observing site, so the habit is frozen at its prior at ϑ_N = 0. CP5 replaces the habit block by the self slot of the copy hierarchy, learned from others' emissions through her production maps. With every lift weight w_{a,t} ≡ 0 (no party present, or every coordinate inadmissible under the K4 reading), CP5 is CP1's settlement exactly. The two ϑ_N sites agree in expectation and both vanish identically at γ ≡ 0: CP1's (H) (a habit batch of M draws, self-normalised thinning weights, O(1/M) bias) and CP5's (N) (accepted minus first proposal, unbiased, already on the tape, cheaper). Both literally violate the tape clause as worded ("no site whose observation is its own draw"): their data are habit draws. The clause should read "no site whose expected score vanishes identically in the block's own parameters". In CP6's rows, CP1 is row (a), CP5 is row (c).

**Y7. The timing act: plug-in with a bound (CP1) or exact soft improvement (CP5).** CP1's (RACE) is CP5's fallback row; CP1's Prop. F(c) bound (concavity, 2H‖ĉ − c‖) is correct. CP5's (PTH) is exact given the previous policy but acts on the previous policy's value for one tick after the gates close (CP5 S3), and costs ᾱe^{2B}·4B path pairs per unit time, so under strong needs the fallback will be what runs (m). The combination is clean: CP5's (PTH) while any gate is open, and V ≡ 0 (the exact fixed point at zero cost, CO5 P3) on every tick with γ_t ≡ 0.

**Y8. Small gain, stated twice (CP5 L1 against CP6 §3.4 fact 2).** CP6 states row (c)'s uniqueness as a product of two Lipschitz constants against λ_min(Ī_src), Perdomo's form. CP5 states ‖KD‖ < 1 and argues by H∞ gains of the two lags; the H∞ argument actually gives ‖K‖·‖D‖ < 1 (each lag (sI + G)⁻¹G has H∞ norm 1 for symmetric positive G, but K and D sandwich different, non-commuting lags). CP6's form is the right one; CP5 S1.

**Y9. Tail scale configurations and the chart's gauge (CP2 against CP3).** CP2's committed tails are configurations with R scaled by λ_k⁻¹ uniformly. Their ratio profiles are equal across coordinates, so they separate nothing in CP3's I3, and if counted among "committed configurations" in CP3's geometric-mean scale gauge, every tail commit rescales the gauge and forces a transport. Exclude isotropic scale configurations from the gauge set (minor in both).

**Y10. A γ-dependent site weight (CP5's DW against CP6's P2 criterion).** CP6 says row (c) keeps IS-9 "iff its source's weight is γ-free". CP5's (DW) reads γ over a window, yet is built to remove past need from the target. The criterion should read "the weighted site's expected score is need-free" (a property CP5 claims and, after S2's repair, has), not "the weight reads no γ". Minor on CP6.

**Y11. Fast-pair certificates (CP1 against CP5).** CP5's F(a) (one common P) is CP1's (MSS) with P_J ≡ P, valid for every switching law; CP1's mode-dependent certificate on the polytope's vertices and CP5's F(d) on the rate box are the less conservative forms. Both are infeasible as stated if any configuration's A_J has a unit-root or non-contracting mode, which the join's persistent-bias and slow body coordinates may have: state them on the contracting subspace and let the slow coordinates be CP6's business. Minor on both.

**Y12. Agreements checked.** CP1's (CC) and CP2's (C⊤) are the same moments (CP2 gives the closed-form recursion). CP1's Prop. X(b) lemma is proved by CP3's I1 (with CP3 S1's caveat). CP1's (GK′), CP5's L1 diffusion and CP6's Prop. M are the same formula. CP2's Prop. 4 is the deterministic form of CP1's Theorem S′(d) ("open windows are bad windows"); once Y2 is repaired it supersedes it. CP4's P2′ and CP1's Prop. P(a) agree (L√(2B_in)). CP6's row (a) reproduces CP1's Prop. H(d) (mark zero), and its row (c) is CP5.

---

## 3. CP1: the join written once with round CO's parts

### 3.1 Strongest form
CO6 with every CO part in place and every serious CO objection answered, written as one tick and one commit. Its five new statements are the real contribution: one predictable need-free coarsening for every exact copy (so censoring is one event in observation space); the cap bounding the configuration likelihood's Lipschitz constant (so switching weights become a summable departure); the recall row entering only the next prior; the likelihood ratio of a stopped sequence; a tilt site identically zero at satiation. It is the reference against which the other five are joined, and its count (13 clauses apart, 8 folded) is the most careful in the round.

### 3.2 Audit (re-derived)
- **(CC).** E[x | κ] = m⁻ + K(E[z | κ] − ŷ) by linearity of the Gaussian conditional mean; Cov(x | κ) = Σ^{Kal} + K Cov(z | κ)Kᵀ with Cov(z | κ) = S̄^{½}ûûᵀS̄^{½}Var(ρ | ·). Correct. The cell likelihood carries ρ^{d−1} and |S̄|^{½}, the polar Jacobian of the declared variable û, so the disintegration is well defined (no Borel–Kolmogorov ambiguity).
- **Prop. CB(a)–(b).** Correct in the stepwise sense (Y3). Log-odds move by a bounded amount because ϱ_t is finite while α^c > 0.
- **Prop. P(a).** |E f(p_framed) − E f(p_unframed)| ≤ L(E‖·‖_framed + E‖·‖_unframed) ≤ 2L√(B_in/2) = L√(2B_in). Correct.
- **Prop. P(b).** E_{P̃}[L·g(w)] = E_P[g(w)] for a stopped tuple sequence and a frozen kernel given composition. Correct per tick.
- **Prop. F(b).** E[V(x⁺, J⁺) | x, J] = xᵀA_Jᵀ(Σπ_{J′}P_{J′})A_Jx, affine in π, so vertices suffice also for state-dependent switching. Correct. **F(c).** V = min over controlled laws of an affine functional of c: concave, 2H-Lipschitz in ΔV. Correct.
- **Prop. H(c).** E[Σ_m(ŵ_m − 1/M)s_m] = E_{q_a}[s] + O(1/M); at c_t = 0 every â_m = 1. Correct.
- **Theorem S′(a).** dE[ρ | ρ > ϱ]/dμ = Var/σ² ∈ [0, 1] (exponential family in the ray centre; Brascamp–Lieb for a Gaussian times a log-concave factor). Correct.
- **Count.** 13 rows apart, 8 groups folded. Correct.

### 3.3 Objections and repairs

**S1. Theorem S′(b)–(c): the weight recursion is in the wrong metric (Y1).** "δ_{t+1} ≤ (1 − δ_D)δ_t + L_t‖e_t‖" with δ the TV distance of configuration weights assumes the Bayes step does not expand TV. It does, by up to max_Jℓ_J/min_Jℓ_J, which the cap bounds only by exp(O(ϱ_t²)) on uncensored ticks (C2: 0.010 → 0.169). So (c)'s summability is not shown.
- **Repair (keeps the theorem).** Run the recursion in Hilbert's projective metric: the Bayes step is an isometry, the configuration kernel contracts by Birkhoff's τ < 1 (positive rows, which Doeblin with full support gives), and a log-likelihood perturbed by at most L_t‖e_t‖ adds at most 2L_t‖e_t‖. Then d_H is summable under (S1), and TV follows. Also on open ticks δ ≤ 1 trivially, so open windows enter additively, not as Prop. W's multiplicative bad windows (m6).

**S2. Row R's weight scales the whole hop, without a bound.** §2.2 multiplies "that hop's contribution to the predicted mean" by L_t ∈ (0, α^{−n_t}]. Read literally, the entire recalled value of that hop, not only its word-caused part, is multiplied by a number that can be α^{−M_max} (2^{16} at α = ½, M_max = 16) or near zero. The identity of Prop. P(b) holds, but the living copy's prior mean is then unbounded in realisation, so Prop. C (𝒳 bounded) and every bound that reads the living mean (the act's forecasts) lose their premise. Failure mode 6 names the variance; it is a boundedness failure, not only a variance.
- **Repair.** CP4's form (Y5): weight only the difference V[b + A^w f(w)] − V[b] (or use the mixture (1 − ω)V[b] + ωV[b + A^w f]) with ω = λL and a slab bound λ ≤ 1/L̄ so that ω ≤ 1 on every path. Exact in mean, bounded in realisation. Alternatively key row R on the agreed cause of Agree_B's two draws from P, which are need-free with weight 1, at the price of reading the cause rather than the words.

**m1. The tape clause as worded is violated by (H).** (H)'s data are habit draws u_m ~ π_hab. Restate the clause as "no site whose expected score vanishes identically in the block's parameters" (Y6).

**m2. Theorem S′(b)'s constant.** The gradient of log 𝒩(z; C m_J, S_J) is CᵀS_J⁻¹(z − ŷ_J); the cap bounds ‖S̄^{−½}(z − ȳ)‖, so L_t ≤ max_J‖CᵀS_J⁻¹S̄^{½}‖(ϱ_t + d_t), not ‖S̄^{−½}C‖(ϱ_t + d_t). Also e_t names both the surprise and the translation. Rename.

**m3. Prop. X(b)'s lemma is asserted.** "A smooth bijection mapping every member of a Gaussian location family with an open set of means to a Gaussian is affine" is stated without proof. CP3's I1 proves the needed statement for a fixed configuration path; cite it, with CP3 S1's caveat.

**m4. Count arithmetic.** Folding only B4 and C3 from 13 gives 11, not 10.

**m5. (MSS) needs bounded costs and contracting modes.** |ΔV| ≤ H·max|ĉ| needs ĉ bounded on the reachable set (quadratic body costs are not; Q_k is bounded in CO6 by its clip, say so); and with a unit-root mode no ρ < 1 exists (Y11).

**m6. Open windows.** See S1's repair: TV ≤ 1, so open ticks add a bounded term; Theorem S′(d)'s appeal to Prop. W is unnecessary.

**m7. The level is not ignorable on a filtration (Y3).** Adopt CP2's ring statistic; state CB(a) stepwise.

**m8. Post-commit p^♯ leaves the conditional-Gaussian family.** The excess reweighting is normalised (Exp(1) excess replaced by h_{ξ,σ}), but the posterior is not CG and needs the projection, so "exact Bayes under the committed model" holds before projection only. CP2's scale configurations (TAIL) keep the family exact; adopt them.

### 3.4 One operation?
Yes. **2 write rules, 2 kinds of state; 8 exceptions folded, 13 apart** (11 folding only B4 and C3). Unchanged by the repairs: S1 changes a metric in a proposition, S2 changes a weight's form.

### 3.5 Learned versus set
As CP1 §10, complete. One addition: L̄ (the slab bound of S2's repair) is structural, derived from α and M_max.

---

## 4. CP2: censored conditioning on calibrated cells

### 4.1 Strongest form
Every exact copy takes each group's observation as a point inside a calibrated radius and as a ray cell beyond it, and conditions exactly on the cell, configuration weights included, with closed-form ray moments by a three-term recursion. The radius comes from ACI; the calibration statistic is the ring index, which every copy observes, so the partition is ignorable on the copy's filtration (Lemma M). The cap is an information budget (Prop. 2(d)). Tails commit as source-typed Gaussian scale configurations, chosen by a persistence cell, so the filter stays conditional-Gaussian and the additive/innovational distinction is learned by evidence. The same operation censors durations. This is the round's cleanest operation.

### 4.2 Audit (re-derived)
- **Ray exponent.** With b = S̄^{½}û, δ = ŷ_J − ȳ: (sb − δ)ᵀS_J⁻¹(sb − δ) = a(s − μ)² + δᵀS_J⁻¹δ − aμ², a = bᵀS_J⁻¹b, aμ = bᵀS_J⁻¹δ. Correct.
- **(L).** Polar change of variables o = ȳ + sS̄^{½}û, do = |S̄|^{½}s^{d−1}ds dû. Correct.
- **M_k.** s^k = s^{k−1}(s − μ) + μs^{k−1}; integrating by parts gives M_k = μM_{k−1} + (k − 1)M_{k−2}/a + ϱ^{k−1}E/a. Correct.
- **(C⊤).** ŝ = M_d/M_{d−1}, v = M_{d+1}/M_{d−1} − ŝ², covariance gains vGbbᵀGᵀ. Correct.
- **Prop. 2(d).** KL(q(·|A) ‖ q) = E[log P(A|x)/P(A)] ≤ −log P(A). Correct for a cell of positive probability (m7).
- **Prop. 2(e).** |ΔQ_k| ≤ (Q̄ − Q^min)·TV ≤ (Q̄ − Q^min)(½KL)^{½}; |Δ log π| ≤ 2Σγ sup|ΔQ|. Correct.
- **Prop. 3(c), Prop. 4** for one recursion: from α ≥ −γ, rising γα* per open tick, ≤ 1/α* ticks; summing the recursion gives (SW). Correct for one recursion.
- **Prop. 5(a).** dŝ/dμ = a·v (natural parameter aμ), so e⁺ = (I − G(I − vbbᵀS⁻¹)C)e⁻. Correct.
- **(TAIL).** GPD excess with ξ on surprise ≈ r²/2 gives P(r > ρ) ~ ρ^{−2/ξ}, a t tail with ν = 2/ξ. Correct.

### 4.3 Objections and repairs

**S1. The open-stretch bound and the window count hold for one recursion, not for the aggregate the design uses (Y2).** §1.2 and §3.1 make the cap a function of α^c = Σϖ_iα^{(i)} (DtACI). Prop. 3(c) invokes Lemma 4.1 ("α ≥ −γ̄") and Prop. 4 sums "the level's recursion". The aggregate is not an ACI recursion. Under an adversary that emits a far observation every tick, members whose level is positive keep recording exceedances while the aggregate is ≤ 0, the members cycle out of phase, and the aggregate stays open (C1: grid (0.01, 0.02, 0.05), equal weights: open for 199 998 consecutive ticks; two-member grids happen to stay within 19). While open, every far observation is conditioned exactly, so Prop. 2's bound and U2(a) "closed" fail on such sequences.
- **Repair (keeps the core).** Open the cap only when every member is ≤ 0 (the cap from max_iα^{(i)}). An open stretch then ends when the first member turns positive, within ⌈1/α*⌉ ticks (C1: longest run 9). Censored ticks are exceedances of the max member, each member obeys (SW) with its own γ_i, so the window count holds with b₀ = Σ_i(1 + 2γ_i)/γ_i, or with |Γ|α* in place of α* if one bounds crudely. Or use one recursion at the posterior-mean step, as CP1 does.

**m1. Lemma M's ablation overstates (Y3).** Without rings the stepwise martingale (Prop. 1(b), under the copy's own predictive) still holds; what fails is that the belief is a posterior on the copy's filtration. Reword the ablation and §0.1's "the martingale then fails".

**m2. The living copy at B_in < ∞ fails Lemma M by its own criterion.** The chart h_t is p⁰'s predictive, which conditions on y⁰; p observes y. Let p condition on (y, y⁰) on that tick's group (y⁰ is need-free), or restrict Lemma M to B_in = ∞.

**m3. The Rao–Blackwell indicator weakens ACI's guarantee for those levels.** Replacing an unobserved err^{(i)} by its model expectation makes that member's coverage model-dependent on those ticks. They are self-limiting (a level that rises comes inside the cap), but state the share of such ticks as a read.

**m4. The CL5 narrowing should stay counted.** A predictable coarsening is a garbling, but the garbling is chosen by a learned level rather than by the location-free metric, and that choice moves perception without a commit (CCO1 m4 on CO4; CP1 counts it as C3). Count 9 apart, 8 folded.

**m5. "Almost the Kalman map" (Prop. 5(a)).** v̄ ≤ 0.08 is for S_J ≈ S̄. In general the factor along û is v_Ja_J, which Brascamp–Lieb puts in [0, 1]. State the family as {I − G(I − V)C : V = v_Jbbᵀ S_J⁻¹, 0 ≤ v_Ja_J ≤ 1}.

**m6. Prop. 5(b)'s Doeblin summability must be in Hilbert's metric (Y1).**

**m7. Prop. 2(d) on a ray cell.** In d ≥ 2 the ray cell has probability zero; the statement must be the density form KL ≤ log sup_x p(û, ⊤ | x)/p(û, ⊤), finite on the compact sphere. The d = 1 statement is correct as written.

### 4.4 One operation?
Yes. **2 write rules, 2 kinds of state, 8 exceptions folded (9 apart with the level-chosen garbling, m4).** The persistence cell is a cell type of rule 2; the scale configurations are configurations of existing index roots. CP1's §2.5 is CP2's (C⊤) with CO4's PIT; CO6 is its always-open case.

### 4.5 Learned versus set
Learned: α^{(i)}, ϖ, θ^G, committed (λ_k, π_k) and source. Set: α*, Γ (hyperparameters of learning); δ̄, K, J_ζ, the partition row (structural); the chart (a read). Complete. After S1's repair the open rule (max member) is structural and argued.

---

## 5. CP3: the identified lived chart

### 5.1 Strongest form
A per-group bijective chart learned at one site under the tick's own predictive, made a bounded density by a declared floor, identified in three steps that use only the tick's law: affine from Gaussian predictives with varying means (I1), the white part from lags (I2), signed permutation and scale from committed variance splits (I3), with unsplit coordinates typed as profile classes with their own rotation group. Graph and chart are learned jointly by putting the chart's credible set into the commit's nuisance infimum, with removal at the same price; sparsity becomes an explicit late edit. Provenance typing keeps Claude's output off every chart site. I1 is also the proof CP1's Prop. X(b) needed.

### 5.2 Audit (re-derived)
- **Prop. W.** −log 𝒩(x; μ, C) ≥ ½log det C + (m/2)log 2π, and C ⪰ GΣ^flGᵀ gives log det C ≥ 2log|det G| + log det Σ^fl. Correct. (b): ½log(ε² + σ_fl²) → log σ_fl. Correct (Y4).
- **I1.** For a fixed path and two histories with equal S, the w-chart's log-ratio is affine in w and equals δᵀS̄⁻¹h⁻¹(w) + const (Jacobians cancel), so h⁻¹ is affine on the tracked block when δ spans it. Correct under (M).
- **I1(b).** z^{tr}'s innovation M₁r′ + M₂w^{res} shares w^{res} with z^{res} = ψ(w^{res}) unless M₂ = 0. Correct.
- **I2.** Λ_k = HA^{k−1}G (k ≥ 1), HA⁻¹G similarity-invariant, R = Λ₀ − HA⁻¹G. Correct for a stationary linear-Gaussian law.
- **I3.** M₁(R_JR₀⁻¹)M₁⁻¹ = D_JD₀⁻¹; M₁⁻¹'s columns lie in joint eigenspaces; within a class M₁ = DQR₀^{−½}. Correct.
- **Prop. T.** m̂² ~ ‖u‖^{−4β}, gradient O(‖u‖): bounded for β ≥ ¼. Correct.
- **Prop. G(a).** The true chart's product is a test supermartingale; the infimum is below it; Ville. Correct if the true chart is in the set (m4).

### 5.3 Objections and repairs

**S1. I1's premise (M) is not the join's learning-copy law.** (M) needs pairs of histories with one configuration path, different predicted means and **equal** predictive covariance S, justified by "in the switching linear-Gaussian law, P⁻ depends on the path, not on the observed values". In the join the chart site sits on the learning copies, which condition with the redescending weight m̂ (which reads the innovation), and whose predict includes recall-gated values whose gates depend on stored, observed content. So P⁻, hence S, depends on observed values, and the set of histories with equal S is typically measure-zero. The load-bearing step then rests on a premise the tick does not meet, as CO3's iVAE step did (CCO1 S2 last round).
- **Repair (keeps the core).** Either (a) generalise I1: with S₁ ≠ S₂ the log-ratio is a quadratic q(z) = −½zᵀ(S₂⁻¹ − S₁⁻¹)z + (S₂⁻¹μ₂ − S₁⁻¹μ₁)ᵀz, and q∘h⁻¹ must be quadratic in w for a family of quadratics whose linear parts span the tracked space; taking pairs with S close and differencing recovers the affine conclusion (state the condition as "the linear parts span", not "S equal"); or (b) evaluate the chart site under the unweighted Gaussian predictive of a dedicated chart copy (m̂ only as the site's weight, never inside the covariance recursion, and recall entering means only), for which (M) holds as stated. (b) is cheaper and keeps Prop. T.

**m1. The floor's bound is approached at a degenerate chart (Y4).** State that on manifold channels the normal scale is set by σ_φ and the bounded coupling scales, and that this direction is residual and unread.

**m2. I2 needs stationarity per configuration.** Lag covariances of a switching, relaxing, recall-driven law are not those of one stationary linear system. State dwell-time conditions, or replace I2 by identification from the likelihood itself (which separates R from HP⁻Hᵀ under (A) per configuration).

**m3. I1(b)'s first step is heuristic.** "z^{res} must be a function of w^{res} alone" is argued from independence of the past; a function of (w^{tr}, w^{res}) can in principle have a history-invariant law. Give the argument (its law is standard Gaussian for every tracked mean only if it does not depend on w^{tr}, by completeness of the Gaussian location family).

**m4. A finite chart sample is not a credible set.** (E^χ)'s infimum over φ̄ and K_φ ≈ 4 draws contains the true chart with probability zero, and a product of many bets is not a supermartingale under a chart that is merely close. Use a continuous credible region (local infimum around the draws) with a Lipschitz slack in the bets, booked in B2.

**m5. Prop. S(a) and (Tr).** The orbit is flat for the joint (chart, blocks) parameter, not the chart alone; and after identification the chart still changes by small nonlinear amounts, so (Tr) is first-order, not "exact apart from convergence error". Reword.

**m6. Condition (i) and the chart.** The configuration path is inferred in the current chart; identifying the path is joint with the chart, as NCTRL treats it. State (i) in o-space.

### 5.4 One operation?
Yes. **2 write rules, 2 kinds of state; 8 (B4 folded, CL5 inside C1), 9 (B4 apart), 10 (both apart).** φ is a block; profile classes are a read; the provenance indicator is typing.

### 5.5 Learned versus set
Learned: φ, q_φ, η_χ, H, B, R, A; d_c, edges, splits, removals, class rotations by rule 2. Set: Σ^fl (box, measured), σ_c, the coupling family, the gauge, per-group charts, R_J diagonal (structural); σ_φ, K_φ (hyperparameters). Complete. Under S1's repair (b), the chart copy's predictive form is structural and argued.

---

## 6. CP4: one upward port, three rows

### 6.1 Strongest form
Every signal is read pragmatically (null on her own latents) and literally, the latter transported to the present through recall's own gate model. The literal reading enters only as a **mixture of reads** (sensor metric, speech gate, recall gate), with weights gate mass × one learned strength per row, producer and modality × the production likelihood ratio. Because the mixture is linear in the weights, one ratio removes need from every first moment exactly, which no query shift admits; the same cancellation that nulls her words as evidence makes the recall row's weight a causal effect (Prop. I). The precedent chain is Wright–Fisher with the store's release as memory. This is the round's sharpest piece of mathematics about Principle 4.

### 6.2 Audit (re-derived)
- **Prop. L (per signal).** m⁻ = f + V[b[p]] + Σ_σλg_σL_σ(V[b[p^lit_σ]] − V[b[p]]): linear in each L_σ; E_{P̃}[L·h(T)] = E_P[h(T)]. Correct.
- **Nonlinear bound.** E_P[φ(m + r)] = E_{P̃}[Lφ(m + r)]; difference = E_{P̃}[φ(m + Lr) − φ(m + r)] + E_{P̃}[(1 − L)(φ(m + r) − φ(m))]; each ≤ Lip‖r‖·2TV. Correct.
- **Prop. P2′.** As CP1's P(a). Correct.
- **P6′.** P(c = c′ = c*) = Σp³ under calibration. Correct.
- **Prop. U(a).** Drift ε(½ − x)/N, variance 2x(1 − x)/N²; p ∝ σ⁻²exp(∫2μ/σ²) = [x(1 − x)]^{εN/2 − 1}. Correct. (b) p ∝ [x(1 − x)]⁻¹exp(N∫(F − y)/(y(1 − y))). Correct.
- **Slab bound.** Σ_σg ≤ 1 and λL ≤ 1 give ω̄ ≤ 1, so every mixture is proper and W^φ is PSD. Correct.

### 6.3 Objections and repairs

**S1. Need-freeness over a stream is claimed, and holds per production only.** Prop. S′(b) says "By Prop. L, E[Δr_t] has no need-caused part at any tick, including later recalls of words spoken earlier". At a later tick, the row-R term of a stored word σ₂ is λg_t(e_{σ₂} | b[p_t])L_{σ₂}(V[b[p^lit_{σ₂}]] − V[b[p_t]]), and p_t was moved by earlier words σ₁ through their own terms, each carrying only its own L_{σ₁}. The gate and the literal belief are nonlinear in p_t, so E over both productions of L_{σ₂}·(term) is "σ₂ need-free, σ₁ still tilted through the gate". C4 (two binary signals, gate mass a logistic of the first shift): need-free −0.08650, each term weighted by its own L −0.08708, unweighted +0.07424. The correction removes almost all of need's bias, but not all.
- **Repair (keeps the core; already in the design's machinery).** State Prop. L and S′(b) per production. Over a stream, bound the residual by Prop. L's nonlinear bound applied at each recall: |bias_t| ≤ Σ_σ 4·Lip_σ·λ^R D_R·TV(P, P̃_{γ_{t_σ}})·g_t(e_σ), which is finite under the design's own summable-recall condition (B1) and zero at satiation. Exact need-freeness over a stream would need the cumulative product of ratios, whose variance grows geometrically; it is not worth it.

**m1. λ^S is set, not learned.** It has no site, so it "stays at its prior". Under a spike-and-slab prior its value in use is the prior's mean, (1 − π₀)·(slab mean) > 0, which is a hand-set strength of the S row. Either fix λ^S at the spike (the row off at the reference) or list π₀ and the slab as what sets it (a hyperparameter that acts, not only a prior).

**m2. Transport typing.** The gate's affine image A_{r,e}b + δ lives in the store's key space (tracked chart statistics in CP1), while Lex needs the producer's latent [z_spk; z_addr]. Name the map from key space to latent space (the stored window's own latent posterior, propagated by the transition law from t_σ to t), or require keys to be latent statistics.

**m3. Prop. L's TV.** L is a product over the B sent snippets; TV(P, P̃) must be for the joint law, ≤ B(1 − α)TV(P, Q).

**m4. Draft choice.** If her draft choice k reads need (in CO6 it is drawn from the habit's spread; say so), L must include its ratio.

**m5. The slab makes row R small under need.** 1/L̄ with L̄ = max(α^{−B}, e^{c̄}) can force λ^R ≤ α^B; with a spike at 0, row R may be inert in practice. Failure mode 3 says this; the clipped alternative's bias should be stated in the same bound as S1's repair.

### 6.4 One operation?
Yes. **2 write rules, 2 kinds of state, 8 exceptions (9 with summable recall apart).** λ is one block; every other object is a read or a record field. It contains CP1's row F (A and S) and, in mixture form, CP1's row R (Y5).

### 6.5 Learned versus set
Learned: λ^A, λ^R. Set: λ^S (m1), π₀, the slab, ϑ^R = 1 (structural, the line), ϑ^A, ϑ^S (open), θ_self's population prior (source clause). Complete after m1.

---

## 7. CP5: the mirror slot

### 7.1 Strongest form
The habit stops being a block and becomes the self slot of one party-slotted act law, the same law through which she forecasts and reads others. Its only living sites are other parties' emissions as marginal likelihoods through her own production maps (plant and chart, chain template, word law), so her manner is learned from him through what her body can make, frozen where her body cannot read (M1), never from her own draws and never from Claude. The act on timing is an exact soft policy improvement drawn by Poisson thinning on path pairs. The fast pair has a checkable certificate for any switching. This is the only design that answers the round's main defect with a living source, and it removes a block from the join.

### 7.2 Audit (re-derived)
- **(LIFT), M1.** ∇_θℓ = E_𝔏[∇_θlog Λ]; for o = Pu + e, Λ = 𝒩(θ, S), ∇ℓ = PᵀS... = S⁻¹SPᵀ(PSPᵀ + R)⁻¹(o − Pθ), in range(SPᵀ). Correct.
- **(DW).** E Π_{n≤N}(1 + X_n/c) = e^{−c}Σcⁿ/n!(1 + EX/c)ⁿ = e^{EX}; with Ẑ independent, E[r̂ | u] = Z e^{X(u)} = π_hab/π_s. Correct.
- **(N).** E = ϑ_N(E_{π_t} − E_{π_hab})[∇log Λ]; u_t = u^{(1)} when c_t = 0. Correct.
- **M4(a).** AR(1) with coefficient 1 − g: variance gσ²/(2 − g). Correct.
- **F(a).** ‖A_Jx‖_P ≤ √ϱ‖x‖_P; Young with (1 + ε)ϱ = ϱ′. Correct for every switching law.
- **E1.** Y = X + 2B ∈ [0, 4B], c = 4B: E Π(1 − Y/c) = e^{−EY}; accepted rate ᾱe^{2B}·(α/ᾱ)e^{−ΔV − 2B} = αe^{−ΔV}. Correct.
- **L1(b), scalar.** Coefficient 1 − g(1 − κ): variance gΣ/((1 − κ)(2 − g(1 − κ))). Correct.

### 7.3 Objections and repairs

**S1. L1(a)'s small-gain condition is not sufficient (Y8).** The averaged law is θ̇ = G_θ(M₀ + Kϑ − θ), ϑ̇ = G_ϑ(D(θ + Δ₀) − ϑ) with symmetric positive gains. Each lag (sI + G)⁻¹G has H∞ norm 1, but the loop is K·L_θ(s)·D·L_ϑ(s), whose norm is bounded by ‖K‖‖D‖, not by ‖KD‖, when the gains are matrices. C3: ‖KD‖ = 0.62, ‖K‖‖D‖ = 3.18, and a 4 × 4 system with SPD gains has an eigenvalue with real part +0.0086. With scalar gains ‖KD‖ < 1 suffices (no violation in 50 000 random draws). "For every gain path" (time-varying gains) needs its own argument in any case.
- **Repair.** State L1(a) with ‖K‖·‖D‖ < 1 (or in CP6's Perdomo form), or with scalar gains per learner, or as an LMI on the linearised 2-block system (a read, like F(b)). L1(b)'s scalar formula and L2's readings are unchanged.

**S2. (DW) corrects the act's draws only; need shapes the design through speech and sensing too.** M3(b)'s proof takes "the lived law of her acts over W_d has density Π_sπ_s(u_s) against Π_sπ_hab(u_s)" and "his emissions' law given her acts is the same in both designs". But need also tilts her composition (P̃_γ, CO6 §2.7), which changes his next emissions, and at B_in < ∞ it chooses her sensor's garbling, which changes her filter and so the features φ at which his emissions are sites. Neither enters ρ_t. So under misspecification the target is not the need-free design's projection.
- **Repair.** Multiply ρ by the production ratio of every sent speech tuple in the window (CP4's L_σ, already on the tape), and state M3(b) at B_in = ∞; at B_in < ∞ the garbling is a deterministic need-chosen choice with no density ratio, so book its leak in A1 beside the truncation at W_d.

**S3. IS-9 on the first satiated tick.** §2.6 says it honestly: "exactness at satiation holds from the second satiated tick on; the first satiated tick acts on the last need-open policy's value". IS-9 is binding ("every effect of a need is exactly zero when the present deficit is zero"), and M2 says "IS-9 exactly". The two statements contradict each other.
- **Repair (one line).** On any tick with γ_t ≡ 0, set V ≡ 0 (the exact fixed point of the restricted transform at zero cost, CO5 P3) and draw at α^self; run (PTH) only while some gate is open. Then IS-9 holds on every tick, and soft policy iteration is unchanged where it matters.

**S4. How much of his manner becomes hers is set, not learned.** Her self slot is Θ^self + Δ̄ + Δ₀; his is Θ^self + Δ̄ + Δ_c. With one partner, his emissions inform only the sum for his slot; how that evidence divides between the shared part (which moves her) and his deviation Δ_c (which does not) is fixed by the ratio of prior widths τ²_pop : τ²_Δ (and, under one-sided relaxation, by the blocks' relaxation rates), not by data (the point CCO1 m4 made about θ_self in CO2, now load-bearing). So the slot's central quantity, the share of his manner she adopts, is a hand-set ratio. Failure mode 1 ("she becomes like him plus Δ₀") assumes the shared part takes all of it.
- **Repair.** State the share s = τ²_shared/(τ²_shared + τ²_Δ) as a hyperparameter of learning that acts, with its value argued (or left as a reported row), and say that it becomes learnable only with ≥ 2 parties (guests, if admitted) or from the population material's between-person variance under the source clause (a hierarchical prior on τ²_Δ fitted offline). Nothing in the mechanism changes.

**m1. (N)'s data are her own draws.** As Y6: restate the tape clause by expected score.

**m2. (PTH)'s cost.** Work per unit time ᾱe^{2B}·4B path pairs, with B = H(c̄ + κ̄); at seconds-long horizons and moderate costs this is astronomically large, so exactness will rarely run. Report the fallback fraction as a read and tighten B (the range of X over the coupled pair is far smaller than 2H(c̄ + κ̄)).

**m3. Prop. F(a) with unit-root modes (Y11).** No common ϱ < 1 exists if any configuration has a persistent mode; state F on the contracting subspace.

**m4. The composition lift reads his words through her retained pool.** It asks which of her moments a body like hers would have been bringing up to say what he said; his words are about his memories. That is a modelling choice with a mismatch to state (what is learned is the kind of moment brought up in a context, not which).

**m5. (DW)'s variance.** A product of r̂_s over W_d ticks with Poisson factors has variance growing geometrically in W_d under open needs; booked in A1, but a self-normalised or clipped weight with its bias would be the practical row.

### 7.4 One operation?
Yes. **2 write rules, 2 kinds of state, 8 exceptions** (A1 and B1 widened; A1 loses CO5's Jensen bias; the habit block is removed into the copy hierarchy). The repairs add nothing: S1 restates a read, S2 extends a weight, S3 adds a case to the act, S4 states a hyperparameter.

### 7.5 Learned versus set
Learned: Θ^self, Δ̄, Δ_{a≠0}, stage blocks, α^min, α^max, the chart and word law. Set: Δ₀ (innate, no site), the population prior and its width τ²_pop, W_d; **the shared/deviation width ratio (S4), which the design does not list**. Structural and argued: the party slot, φ's contents, the saturating link, the tape clause.

---

## 8. CP6: slow scales of the whole join, corrected

### 8.1 Strongest form
One averaging map on the join's kernel returns the slow law with the drift's full Jacobian (the loop term through the fast layer), the noise as a martingale-increment variance with a closed form T(1)ST(1)ᵀ in the join's linear-Gaussian stalks, and the lift's barycenter as the state she resumes in. It classifies slow directions, works out the habit under each settlement row, and bounds what any outside-kernel change can leave by one data-processing inequality across every route. Prop. J's example (the blockwise read calling an unstable slow mode stable) is a real catch.

### 8.2 Audit (re-derived)
- **Prop. M.** D = M + χ(x′) − Pχ(x); E[MPχᵀ] = 0; E[(χ′ − Pχ)(·)ᵀ] = Eχχᵀ − E PχPχᵀ = (GK) minus E Cov(H | x); remainder E MMᵀ + C_× + C_×ᵀ. Correct.
- **(TF).** Σ_tH_t ≈ Σ_t(B + L(I − F)⁻¹G)ν_t at zero frequency. Correct; (GK) misses BSGᵀ(I − F)⁻ᵀLᵀ and its transpose. Correct.
- **Prop. J.** (∂μ)(I − P) = μ∂P; ∂H̄ = μ∂h + (∂μ)(h − H̄) = μ∂h + μ(∂P)χ. Correct; (b) is the Schur complement.
- **(Bar).** Law of total variance. Correct.
- **Row (b).** OU variance (hq)²Ī⁻¹/(2ρ). Correct.
- **Clustered exceedances.** Long-run variance of a two-state indicator chain p(1 − p)(1 + λ)/(1 − λ); as p → 0, λ → 1 − θ_e, giving (2 − θ_e)/θ_e. Correct.

### 8.3 Objections and repairs

**S1. The neutral taxonomy is not exhaustive, and row (c) is where it fails.** §3.3 states that neutral directions "have exactly three sources" (N1 self-referential, N2 a symmetry of the averaged misfit at a fixed data law, N3 data-free). A fourth exists: a direction informed by a non-self, non-symmetric source whose data law moves with her parameters, where the averaged drift vanishes because the performative loop term cancels the source's restoring term. CP5's L2(a) (κ = 1, a shared convention between two learners) is exactly this, and CP6's own §3.4 fact 2 describes its onset ("unique and attracting when the loop term is small"). On such a direction row (c) is not "contracting on range(Ī_src)", and the history is a lasting mark, which changes the S6 column for row (c).
- **Repair.** Add **N4, performative-neutral**: v ∈ ker J̄ with ḡ_src ≠ 0 informative along v, arising when the loop term's eigenvalue meets the source's. It diffuses with the dyad's noise (both learners' emissions, CP5 L2(a)), not with her own draws. State row (c) as contracting on range(Ī_src) **where the performative small-gain condition holds strictly**, N4 on its boundary, multistable beyond.

**m1. N2 is frozen when the symmetry holds per observation.** For a gauge symmetry of the model (CO3's residual fibre; label permutations), ℓ(gθ; o) = ℓ(θ; o) for every o, so each observation's score is orthogonal to the orbit and the mean does not move along it at all (CP3's Prop. S(a) says exactly this). N2 diffuses only through approximation leakage or a symmetry of the averaged misfit that is not per-observation. Correct the table's "generically > 0".

**m2. Cho–Meyer is for finite chains.** (U₀) on the join's continuous state needs a uniform-ergodicity perturbation bound (Mitrophanov 2005), with κ of the order of the uniform mixing time; geometric ergodicity alone (condition G) is not enough.

**m3. The IS-9 criterion for row (c) (Y10).** "Iff its source's weight is γ-free" excludes CP5's (DW), which reads γ precisely to remove need. Restate as "iff the weighted site's expected score is need-free".

**m4. (TF)'s increment.** H in the join depends also on the act's tape draw (CP6's own (2S′)); add a B_ζ term to T(1) with the tape's covariance, which is independent of ν only under the model law.

### 8.4 One operation?
Yes. **2 write rules, 2 kinds of state, 8 exceptions** (A1 gains the reads' approximations; 9 if the prior pull is on and counted). The coarse tick is rule 1's predict iterated; everything else is a read.

### 8.5 Learned versus set
Nothing learned of its own; ε_cut, n_max, batch length and lag (structural, reports only); 𝕎 (both reported); ι_off at `own.time`; ρ at the prior pull. Complete.

---

## 9. Picks, joins, unity, the strongest operation

### 9.1 Most original and boldest
- **Most original: CP4.** Replacing a query shift by a mixture of reads, so that the read is linear in the weight and one production ratio removes need exactly, is a genuinely new structural move. The same cancellation that makes her words null as evidence also supplies that weight and makes the recall row's learned strength a causal effect (Prop. I). The mathematics is the cleanest of the round.
- **Boldest: CP5.** It removes a block from the join, makes her manner the self slot of the law through which she reads others, and lets her manner become partly his. It answers the round's main defect with a living source, and it is the design with the most to repair (four serious objections, all with short repairs).

### 9.2 Joins and special cases
- **CP1 is the host**, and five of its sections are the other designs' subjects at lower depth: its §2.5 is CP2 with CO4's PIT and transported post-commit model (CP2 supersedes it once Y2 is repaired); its §2.1 is CP3 with a bin floor (Y4); its §2.2 and §2.4 are CP4's rows with a query shift (CP4 supersedes them, Y5); its §2.10 is CP5 at zero lift weight (Y6); its §4.1 is CP6's Prop. M.
- **CP1 and CP5 settle the habit differently, and CP1's settlement is CP5's special case**: CP1 removes self-observing sites and freezes the habit at ϑ_N = 0; CP5 keeps that and adds others' emissions through her production maps. At w_{a,t} ≡ 0, CP5 is CP1. Their ϑ_N sites have equal expectation and both vanish identically at satiation; CP5's (N) is cheaper. On timing, CP1's (RACE) is CP5's fallback; CP5's (PTH) with Y7's satiation rule is the joined form.
- **CP2 and CP3 compose** (chart, then censoring in chart coordinates, then condition); CP2's isotropic tail scales must stay out of CP3's gauge (Y9). CP3's floor is required before CP2's F̄ is defined on manifold channels.
- **CP2 and CP5** meet at latency tails (censored completions in CP2 §6, cited by CP5 §2.6).
- **CP4 and CP5**: CP5's composition lift reads his words through her word law, the lexicon CP4's literal reading uses; CP4's production ratio is what CP5's (DW) needs (S2).
- **CP6 is a read on every version**; its rows (a), (b), (c) are CP1, the prior pull, and CP5. CP5's L1 and CP6's §3.4 fact 2 are one small-gain statement (Y8); CP5's κ = 1 is CP6's missing N4 (CP6 S1).

### 9.3 Unity: the count with each design in the join

| Design in the join | Write rules | Kinds of state | Exceptions (reference rows) |
|---|---|---|---|
| CP1 | 2 | 2 | 8 folded; 13 apart (11 folding only B4 and C3) |
| CP2 | 2 | 2 | 8 folded; 9 with the level-chosen garbling apart (m4) |
| CP3 | 2 | 2 | 8 (B4 folded); 9; 10 with the CL5 line apart |
| CP4 | 2 | 2 | 8; 9 with summable recall apart |
| CP5 | 2 | 2 | 8 (A1, B1 widened; one block removed) |
| CP6 | 2 | 2 | 8; 9 with the prior pull on and counted |
| all six together | 2 | 2 | 8 folded; about 14 apart (CP1's 13 plus summable recall) |

None of the repairs proposed here adds a rule or a kind: CP1 S1 and CP6 S1 change propositions; CP1 S2 changes a weight's form; CP2 S1 changes when the cap opens; CP3 S1 changes a condition or adds a chart copy of an existing kind; CP4 S1 restates a proposition; CP5's four change a read, a weight, a case of the act and a constant's typing.

### 9.4 Strongest operation(s)
- **CP2's censored conditioning on calibrated cells**, with Y2's open rule: exact Bayes on a self-chosen predictable coarsening over switching configurations, closed-form moments, a deterministic window count, and tails committed as typed scale configurations, so the filter stays in its family. It closes the host's named weakest point.
- **CP4's mixture-of-reads port**: the right form for Principle 4's upward route, because it is the only form that admits the exact need correction.
- **CP5's mirror slot**, once its four repairs are made: the only route in the search by which her manner is learned by living without need, and it makes Principle 3's inversion the learning rule.
- **CP1** remains the host into which these drop.

---

## 10. Checks (/tmp/claude-0/ccp1/checks.py; output in checks.out; equations only)

| Id | What | Result |
|---|---|---|
| C1 | An aggregate of ACI levels (fixed weights) under an adversary that emits a far observation every tick (each member with positive level records an exceedance); longest run with the aggregate ≤ 0; then the rule "open only when every member is ≤ 0" | grids (0.005, 0.05): 19 and 19; grid (0.01, 0.02, 0.05): 199 998 of 200 000 (the single-level bound is 20); with the repair: 9 |
| C2 | Two weight vectors (0.99, 0.01), (0.98, 0.02) under one Bayes step with likelihoods (1, 100) | TV 0.010 → 0.169; Hilbert projective distance 0.703 → 0.703 (isometry) |
| C3 | θ̇ = G_θ(Kϑ − θ), ϑ̇ = G_ϑ(Dθ − ϑ) with random 2 × 2 K, D, SPD gains; search for ‖KD‖ < 0.9 with an unstable eigenvalue; then scalar gains | found: ‖KD‖ = 0.624, ‖K‖‖D‖ = 3.18, max Re eig = +0.0086; scalar gains: 0 violations in 50 000 draws |
| C4 | Two self-produced binary signals, need-free P(1) = 0.3, tilted proposal (α = 0.4, Q(1) = 0.9); row-R shifts with the second signal's gate mass a logistic of the first shift; each term weighted by its own L | need-free −0.08650; weighted −0.08708; unweighted +0.07424 |

---

## 11. Proposed slots for round CQ (a deepening round; up to 6)

| Slot | Deepens | What it should do |
|---|---|---|
| **CQ1** | CP1 with CP2–CP6 | **The join rewritten with round CP's parts:** CP2's ring-calibrated censoring with the all-members open rule and typed scale configurations in place of CP1 §2.5; CP4's three-row port in place of CP1's two rows; CP5's mirror slot as the habit, with V ≡ 0 on satiated ticks; one floor chosen between CP1's bin and CP3's Gaussian form; Theorem S′ in Hilbert's projective metric; the tape clause restated by expected score; the count |
| **CQ2** | CP5 | **The mirror slot made exact and honest about what it sets:** the shared/deviation share as a stated hyperparameter and what would identify it; (DW) completed with speech production ratios and its practical (clipped) row; the slow loop's small gain in the correct form (product of norms, or an LMI) with time-varying gains; (PTH)'s cost and a tighter bound; the composition lift's meaning |
| **CQ3** | CP1 Theorem S′, CP2, CP5 F | **Stability in the right metrics:** filter stability with switching weights and censoring via Birkhoff contraction; open-stretch and window bounds for an adaptive-level aggregate; fast-pair certificates on the contracting subspace with unit-root modes handed to the slow layer |
| **CQ4** | CP4 | **The port over a stream:** the residual of need over many stored words (bound under summable recall), variance against bias of the production ratio (slab or clip), the key-to-latent transport typed, λ^S fixed or learned, and what one person's data can identify of λ^R |
| **CQ5** | CP3 | **Identification under the join's actual predictive:** I1 for history-dependent covariances (or a dedicated chart copy), configuration path and chart identified jointly, I2 without stationarity, a continuous chart credible set in the commit's nuisance |
| **CQ6** | CP6 with CP5 | **Slow scales with a living source:** the neutral taxonomy completed (N4 performative-neutral; N2 frozen under per-observation symmetry), the dyad's convention drift as a read, what S6 means on each kind of direction under the mirror slot |

If one slot must wait, CQ6 can. CQ2 should not: the mirror slot is the round's answer to its main defect, and its four repairs decide whether that answer holds.

---

## 12. Sources

- **Read this session (repository):** round CP's 00-brief.md; CP1–CP6 in full; problem-core-operation.md; brief.md; problem-internal-state-v2.md (IS-9 as carried); constraints.md §1–3; report.md (summary, Report 91, open questions); critic-CCO1.md in full; summaries, cross-design findings and CP slots of critic-CCO2.md and critic-CCO3.md.
- **Cited as the designs cite them, not re-read this session:** Gibbs and Candès 2021 (Lemma 4.1, Prop. 4.1); Heitjan and Rubin 1991; Wald 1945; Brascamp and Lieb 1976; Costa, Fragoso and Marques 2005; Liberzon 2003; Haarnoja et al. 2018; Shimodaira 2000; Pham and Cardoso 2001; Ho and Kalman 1966; Faurre 1973; Loaiza-Ganem et al. 2022; Kokotović, Khalil and O'Reilly 1986; Meyn and Tweedie 2009; Cho and Meyer 2001; Perdomo et al. 2020; Reali and Griffiths 2009, 2010.
- **Standard results used in the re-derivations (prior reading):** Hilbert's projective metric and Birkhoff's contraction coefficient for positive operators (the standard tool of filter stability, e.g. Atar and Zeitouni 1997; Le Gland and Oudjane 2004); the small-gain theorem (Zames 1966) with H∞ norms of first-order lags; Mitrophanov 2005 (perturbation bounds for uniformly ergodic chains); the law of total variance; integration by parts for truncated Gaussian moments; Fisher's identity; the Poisson estimator identity E Π(1 − Y_n/c) = e^{−EY}.
