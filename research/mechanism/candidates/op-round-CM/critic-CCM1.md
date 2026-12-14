# Critic CCM1 on round CM: mathematics and internal consistency (CM1–CM6)

Critic CCM1, round CM (deepening; full pace), 2026-12-14. Angle: shapes, well-definedness, claimed derivations and special cases re-derived, stability, what is learned and what is set.

**Read.** Round CM's 00-brief.md (binding, including its Critique section); problem-core-operation.md; brief.md (Goal, Long-term goal, Principles); constraints.md §1 (K1–K8 with the 2026-12-01 annotations) and IS-9 as the brief states it; the summary, Report 88 and the open-questions list of report.md; all six designs in full (CM1–CM6); critic-CCL1.md (summary, §2, §8, §9), and the summaries and unity tables of critic-CCL2.md and critic-CCL3.md, to check what was really repaired.

**No validation was run.** No simulation of her, no partner, no gate, no benchmark. Eight short equation checks (C1–C8, §10) are in /tmp/claude-0/ccm1/checks.py. Each evaluates a root location, an eigenvalue, a closed form or an influence function.

**Rules kept.** Each design's strongest form comes first. Every objection carries a repair. A design is fatal only if no repair keeps its core. **S** marks a serious objection (a stated claim fails as written, or a guarantee does not hold as stated); **m** a minor one. No operator switch is decided. No situation or behaviour is named in any mechanism; where an illustration appears in a design, I do not treat it as a part.

---

## 1. Summary

| Design | Fatal | S | m | What re-derives | Main serious objection(s) |
|---|---|---|---|---|---|
| **CM1** the join by proper scores | 0 | **3** | 5 | Prop. T″ (Ville on bounded proper-score bets, both types); the cat increment's weight-ratio bound; the readings of H₀; (π) and K1b; Prop. η(a)–(c); Prop. B's Schur complement; Lemma S″'s injection bound; the window-map fixed point and κ_W ≤ 2 + 4Wā; Prop. D(c) in its scalar-speed, S = 0 setting; (Alloc)'s water level exists (right-continuity) | (S1) (Alloc) values each atom leave-one-out, so redundant atoms each read V ≈ 0 and are released together, even below budget. (S2) Theorem R″'s contraction (Lemma G″) books information as a·m̂², but the IMQ-weighted loss is redescending: its true curvature ψ′(u) is negative in the far tail (check C8: ψ′ = −0.14 where the booked weight is 0.27), so on exactly the paths R″ is for, the error map can expand while the bound counts it as contracting. (S3) The store's value V keeps the act-regret and level parts, which are decision-calibrated and so location-dependent (CM2's P7): retention is richer where her forecasts are bad, which CM6 §6.3 says the join forbids |
| **CM2** need chooses the channel | 0 | **1** | 5 | (W°) as a translation-invariant Fisher metric; (ι) in closed form and its monotonicity; P1; P4(a)–(d); P5(a)–(b) (unbiased, Kahn–Marshall); P7 in its scope; the water level K4 | (S1) P2(a) holds only until the translation reaches the present body read: a translation orthogonal to 𝔅 that changes the need forecast at lead τ is, by the dynamics, inside 𝔅 after τ ticks, so the present gates, the sensors and the gains then differ. "Leave at the same speed, under any misspecification" holds per tick and to a stopping time, not on a whole stream |
| **CM3** reads that compose, learned by contrast | 0 | **2** | 5 | Fisher's identity (1) and the contrastive gate score (2); L1(a)–(c); L2(a)–(c) (conditional logit, concave in vec A at frozen C); L3 (ADF leaves a Dirichlet unchanged under a flat likelihood); Prop. T (the Gaussian integral and the complex forward–backward); the index certificate; (Cap) by Markov; Rahimi–Recht's form; Prop. C(a)–(b) | (S1) Prop. T is exact only as N → ∞, and its error is absolute while the quantities it estimates shrink like ∏(1 + λ)^{−1/2}, exponentially in d_eff; feeding (L) from it loses L1's exact zero without evidence whenever the likelihood is not exactly flat. (S2) P1's universality treats the e-weights as a function of the query mean m; in the join they are the keying belief's filtered or smoothed e-marginal, which is not a function of m unless the index transitions read the stalk |
| **CM4** reciprocal tick in closed loop | 0 | **1** | 6 | the exact two-speed boundary Re μ < (1 − s) − (Im μ)²/(4(1 − s)) (check C1: 0 mismatches in 3000 draws); the 2 × 2 D-stability characterisation; the necessary conditions at both extremes; the block certificate (Lyapunov V = xᵀDΓ⁻¹x); (SG) by Schur complement with d_H/d_M = ‖B‖/‖A‖; the zero loop gain at satiation (M4(e)); M5(a)'s stationary concentration | (S1) M4(c)'s "no speed stabilises a rest point that violates both {(i), (iii)} and (ii)", and (f)'s "it cannot stabilise one that violates (ii)", are false beyond the scalar case. Check C2: a 2 + 2 dimensional G with spec(S) ∋ 1.015 and spec(S + AB) = 1.12 ± 0.39i is unstable at both extremes and stable for speed ratios e ≈ 0.04 to 5 |
| **CM5** one reference design | 0 | **2** | 6 | D1(a)–(b) (the post-stratified limit and its O(h²) bias); D2(a)–(b) (the mean-field cut read); D2(d)–(e); D5(a)–(b) (product-only identification); D5(c)'s backward moment; D7's growth rate by Jensen; n_eff as Kish's size when every cell is covered | (S1) A fixed partition of the command range needs K^{d_u} cells; with an action-unit command of tens of coordinates, coverage, the O(h²) rate (h ∼ K_total^{−1/d_u}) and n_eff all fail, so D1's guarantee is out of reach at the dimension it is for. (S2) D4(b)'s "transiently and in gain only" is wrong: after a declared look change the new cell's prior mean is the old T while δ^pop is recomputed at once, so M_copy = T_old + δ^pop_new ≠ T^h during relearning, a mean bias of the size of the look change (damped by the lowered gain) |
| **CM6** affect as reads of the tick | 0 | **2** | 4 | (F1), (F2) (ℱ concave as minus a log-sum-exp of linear functionals); V1's telescoping; (ATTR) by differentiating along the tempering path (a posterior covariance) with completeness; V3 (ℱ = E_π𝒥 − ℰ, ℰ ≥ 0 by Jensen); V4(a)–(b); the Gaussian D₂ closed form; (ENV) from the concavity sandwich and Cauchy–Schwarz with χ² = e^{D₂} − 1 | (S1) Prop. K1 needs one partition; the class set 𝒞ℓ_t mixes items of every head, causes, copies and archived causes, several overlapping index variables, so Σ_c w_c ≠ 1 and the total-variance split fails as written. (S2) Two of its claims are true only for some settings of the join that other designs change: arousal is need-free only with CM1's exact living target (with CM2's need-chosen sensor, an open need raises D₂), and §6.3's "no bias by sign in what she resolves or keeps" fails under CM1's store value (S3 on CM1) |

**Verdict in one line.** None is fatal. Every headline claim survives a stated repair, and most of the round's own claims re-derive. Four of the eleven serious objections are seams between designs, not errors inside one: the join must choose one store metric, one living sensor, one place for need in imagination, and one statement of what arousal reads.

---

## 2. Where the designs meet: consistency findings

**X1. The store's value: CM1's regret form against CM2's location-free form.**
- CM1's (V) values an atom by the store's part of the projection's criterion: recall-predictive KL, plus, at the open exponent ϑ_R, the act-regret KL and the level term ½(Δℱ)², present-gated.
- CM2's P7 shows that any decision-calibrated metric under a flat-topped cost is location-dependent: it goes to zero as the forecast moves deep inside a set region. CM2's P8 draws the consequence for the store: detail is kept exactly while her forecast of a coordinate is bad and dropped while it is good.
- So the two designs disagree on exactly the term that carries need into memory. CM6 §6.3 then states, as one of the join's falsifiable commitments, that what she resolves and recalls depends on the size of the stakes and not on their sign. Under CM1's V, "size of the stakes" is itself zero when all is well, so retention is location-dependent in CM2's sense, and §6.3's commitment holds only under CM2's metric.
- **Settlement proposed.** Two different places, two different metrics, both already argued by the designers:
  - **Lumping of the live fast layer (R1–R3)** keeps CL6's (R*) with its level term. CM2 itself admits it (its class 2, first-moment neutral), and CM6's V1(c) needs it (the projection's share of valence is ±√(2 · level)).
  - **The store's need part (ϑ_R)** uses CM2's W^k (Fisher information of the open coordinate's forecast at innate scale), not the act-regret and level parts. Then IS-9 holds by the present gates, and retention is translation-free.
- The count is unchanged (2/2) either way. This is the one substantive choice the join still has to make about need and memory.

**X2. The living sensor: CM1's exact target against CM2's need-chosen channel.** CM1 §6.1 keeps CL6's exact living target and says a need-chosen sensor would be "a likelihood choice inside rule 1's condition". CM2 makes it one. Both are consistent internally. Two consequences cross into other designs:
- CM6's arousal A_t = D₂(p_{t+1} ‖ q⁻_{t+1}) is need-free only with the exact target. With CM2's sensor, an open need sharpens intake along W^k's directions and raises D₂. IS-9 still holds (at satiation the two coincide), but "aroused by information, not by need" (CM6 §10) becomes false.
- CM6's (ATTR) runs on the Bayes step's own tempering path. Under CM2's sensor the sites are the sensor's (y, not o), and the attribution's Object is the channel as her code took it in. That is coherent, but it should be said.
- **Settlement proposed:** whichever sensor the join runs, define arousal on the need-free channel (CM2's μ^{in,0} read), or state that arousal is need-modulated through intake. Both satisfy IS-9.

**X3. Rule 2's meaning.** CM1 reserves rule 2 for hypotheses, each an e-process crossing F/ρ, and removes every budget term from the commit's bar. CM2 §3.5 adds a conjunct (forecast regret gain > μ⁰_t·r) to the bar and moves the cause-merge margin with μ⁰_t. Validity is kept (the bar only rises; the margin is an interval null). But rule 2 regains the second meaning CCL1 X1 asked to remove, and the merge null becomes time-varying.
- **Settlement proposed:** keep CM1's single meaning. If the stock must relieve itself by merges of causes, put the margin in the code-length prior F (a fixed function of the stock C, set once), not in a live price.

**X4. Where store content leaves, and who merges stored positions.** CM1 and CM2 place every exit from the store, and every merge of stored positions, in rule 1's allocation. CM3 §1.2 still calls a merge of stored positions "a rule-2 merge (CL6 §3.3)", and CM5 §3.2 has an old plant version's cell statistics leave "only by rule 2's priced eviction". Both are leftovers from CL6. **Repair:** read both as rule 1's allocation (CM1 §2.4). CM3's successor kernel for merged positions is unaffected.

**X5. Need in what comes to mind: CM2's proposal against CM3's placement.** CM3 §9 places a need term γ_{t,k}κ_{r,k}∇Q_k∇Q_kᵀ added to a relation's inverse metric in rollouts, calls it "location-free in CM2's sense", and uses the recalled values without weights.
- It is sign-blind but not location-free: ∇Q_k → 0 deep inside S_k, so it sharpens only where her forecast is bad (CM2's P7 applies verbatim).
- Without likelihood-ratio weights, the act's forecast is computed on need-chosen memories, which is CM2's "wishful valuation".
- **Settlement:** CM2's (Gγ) with exact weights (IS) is the join's form; CM3's κ is withdrawn. CM2's D is a block of class rec-imag on CM3's relations, conditioned on the same pieces e if wanted.

**X6. Persistence in CM1's Theorem R″ is discharged by CM4's floor on command directions.** CM1's B1 needs ι_W > 0, and in closed loop that is the spread of her acts (CM1 Prop. D(b)). CM4's innate actuator floor gives a per-tick information i_♭(v) > 0 on every act direction, whatever her act law (subject to m on CM4 about clipping). So on command-type blocks, ι_W ≥ W·inf m̂²·i_♭. This is the strongest cross-repair of the round. It does not reach world-type directions that no act moves.

**X7. Coverage in CM5 is also discharged by CM4's floor.** CM5's D1 needs every cell covered and ν_∅ → 0; under reading (iii) it leans on the defensive mixture. CM4's floor gives full support on Y under every reading, so coverage follows from the box. (S1 on CM5 still applies: covering K^{d_u} cells takes a time exponential in d_u.)

**X8. Names that drifted.** CM3, CM4 and CM5 still number exceptions by CL6's seventeen ("exception 2", "13", "6", "7") and use 𝔪 and CL6's temperature; CM1 regroups them (A1 = old 2, 3, 4, 8, 10; B1 = old 9, 13; U1 = old 7) and replaces 𝔪's continuous part by 𝔰 with the stationary-region η. CM5's 𝔪_sv should read 𝔰_sv with CM1's (π) read. All minor; the mapping is CM1 §6's table.

**X9. Stability statements: CM1 Prop. D and CM4 Prop. M4.** They agree where they overlap (CM1 is CM4's s = 0, scalar-speed case; both reproduce CCL1's K1b as a determinant crossing). CM1 Prop. D(d) says nothing in the operation can make the dyad settle; CM4 M4(e) shows that at satiation, with a habit that does not read her belief about him, the loop gain is exactly zero. These are compatible (one is about her rates, the other about the act law), and CM1's statement should cite M4(e). Both inherit S1 on CM4 where they speak of block speeds.

---

## 3. CM1: the join written once with round CL's parts

### 3.1 Strongest form
One carried conditional-Gaussian family plus a store; rule 1 is a generalised-Bayes step with influence-bounded sites (one weight m̂ = learned tilt × IMQ envelope × a boundary factor) and one moment-conserving projection that also allocates the store at one shadow price; rule 2 is one product of bounded bets on proper-score differences, the score typed by the normaliser (log score where only finite-sum factors change, weighted Hyvärinen where a density changes). The run's approximation error is bounded on every path whose booked weighted information is persistent, in closed loop included; what an adapting other can unsettle is the exact law's target, read from a Jacobian. Seventeen exceptions become eight in four groups, with two unmet goals shown apart. Every serious CL objection against CL6 and CL5 is answered; I checked each against critic-CCL1 §8.3, §7.3 and §2: S1 (temperature) is repaired by truncation, S2 (pathwise) by the weight, X1 (eviction) by placement in rule 1, X2 (typed increments) by the normaliser rule, X3 (no cap) by Prop. B.

### 3.2 Audit (re-derived)
- **Prop. T″.** E_t ≤ K_t at the true null member; |λX| ≤ ½ keeps factors positive; under H₀ the factor has conditional mean ≤ 1; Ville. Correct for both types. For cat cells, E_Q[X] = KL(Q‖p_null) − KL(Q‖p_plug); for den cells, the weighted Fisher difference by propriety with the same M̂ on both sides (M̂ depends on o through m̂, which is predictable as a function, so the diffusion score is proper). The well-specified reading holds for both. Correct.
- **The cat bound.** log(Σw_Jf_J/Σw′_Jf_J) lies between the extreme weight log-ratios for every o. Correct, *provided the two mixtures share the same f_J* (m1 below).
- **(π).** Completing the square gives mean Σβ_ℓz_ℓ/(1 − 2β_d), variance 1/(1 − 2β_d), so π = (1 − 2β_d − Σβ_ℓ)²/(1 − 2β_d). K1b's 0.3125 reproduces. Prop. η(a)'s bound (1 + Σ|a_ℓ|)² ≤ 2^{2L} on the stationary region holds (coefficients of a stable lag polynomial are bounded by binomials). η(c): E[(A − S)²] = (A − S̄)² + Var S at fixed β_d. Correct.
- **Prop. B.** Joint precision [[Λ⁰ + I, I], [I, 1/τ² + I]]; Schur complement Λ⁰ + 1/(τ² + 1/I). Correct.
- **Lemma S″.** |Δm_J| = η|z/√s||ψ(u)|/Λ ≤ √(ηa)c_m/Λ⁻ with |z/√s| = √(a/η). Correct.
- **The window map.** Π(1 + x_k) ≥ 1 + Σx_k with x_k = I_k/Λ⁻_k ≥ I_k/Λ̂; fixed point Σu(1 + Λ̂/ι_W); with Σu ≤ W√(η̄ā)C/Λ⁻_min this is W√(η̄ā)C(1/Λ⁻_min + κ_W/ι_W). κ_W ≤ 2 + 4Wā by the two cases. Correct, given Lemma G″ (S2 below).
- **Prop. D(c).** With S = D_mθ* = 0 and scalar speeds, (λ + ε_H)(λ + ε_M) = ε_Hε_Mμ; stable for every ratio iff Re μ < 1 − (Im μ)²/4; Re μ ≥ 1 is unstable at every ratio. Correct in that setting (check C1).
- **(Alloc).** f(μ) = Σ_{V > μr} r is non-increasing and right-continuous (the strict inequality), so the infimum is attained and the budget holds at μ_𝒮. Well defined.

### 3.3 Objections and repairs

**S1. (Alloc) values atoms leave-one-out, so redundant content is released together.** V(x) = KL(p^run[𝒮] ‖ p^run[𝒮 ∖ x]) (plus the gated parts) is computed with every other atom present, and (Alloc) keeps all atoms with V > μ_𝒮 r at once. Two stored stretches that predict the same thing each have V ≈ 0, because the other remains. Both fail V > 0 and both are released, even at μ_𝒮 = 0, although together they carry positive value. "Content of positive value is never released below budget" is true atom by atom and false for the set. The same defect makes the allocation non-monotone in the budget for correlated atoms.
- **Repair.** Make the allocation sequential: release atoms one at a time in increasing V/r, recomputing V for the atoms whose recall predictive changed (CM1 §4.4 already says the bisection runs "over the atoms whose value changed, ordered by value per nat"; make that the definition, not the implementation). Equivalently, value each atom conditionally on the atoms kept before it in a fixed order (chain rule), so that the values add up to the joint value. The water level is then the greedy knapsack's threshold, and the duplicate case keeps one copy. Merges of stored positions (Lloyd steps) already handle near-duplicates of keys; this repair handles redundancy of values.

**S2. Lemma G″'s contraction is not the error map under a redescending weight.** Lemma G″ says the update multiplies a carried mean error by Λ⁻/Λ with Λ = Λ⁻ + a·m̂². That is the Gauss–Newton precision, not the derivative of the update in the carried mean. The weighted site's score is ψ(u) = m̂²u − 2m̂∂_um̂ (Lemma S″), and the error map along a direction is 1 − η a ψ′(u)/Λ to first order. For the IMQ envelope ψ is redescending: check C8 (c_max = 16) gives sup ψ = 2.13 at u = 3.8, and ψ′(u) = −0.14 at u = 6.5, where the booked weight m̂² = 0.27. So on far-tail observations, which are exactly the paths R″ exists for, the error map expands slightly while the proof books a contraction. The theorem lists "the curvature bound" among its assumptions (B1), but persistence ι_W is booked in m̂², which overstates contraction there.
- **Why it is repairable.** ψ′ is bounded below (≈ −0.14 for IMQ at c = 16, a constant times 1 in general), so each tick's expansion is at most 1 + η a |ψ′|_−/Λ⁻, which is bounded like the injection.
- **Repair (either).**
  - Book information by the signed curvature, I_t = a_t·ψ′(u_t), and define persistence on Σ_k max(I_k, 0) minus the window's expansion Σ_k a_k|ψ′(u_k)|_−; R″'s statement and its constants go through with ι_W read from this net quantity, still a read of her record.
  - Or use a monotone envelope for the learning copies' sites (a pseudo-Huber weight, ψ′ ∈ [0, 1], with m̂² ≥ ψ′), keeping IMQ only for the test's bound. Then the contraction is real and booking it at ψ′ ≤ m̂² is conservative. The influence bound c_m stays finite.
- R″'s conclusion (bounded error on persistently informative paths, uniformly in t and q_b) survives either repair; its constants change.

**S3. The store's value is location-dependent (X1).** As stated in X1: V's act and level parts at ϑ_R vanish deep inside set regions and are large outside them, so retention depends on where her forecast lies, not only on which coordinates are open. This is CCL3's CL2-S1 in memory form, which CM1 itself answered for perception by not adopting CL2's sensor. **Repair:** replace V's need part by CM2's location-free metric, ϑ_R·Σ_kγ_{t,k}·½δᵀW^kδ (W^k the Fisher metric of coordinate k's forecast at innate scale), keeping the recall-predictive part as is. Keep (R*)'s level term on R1–R3 (X1).

**m1. The cat bound needs shared components, stated as a condition.** B_s = sup_θ max_J |log(w_J/w′_J)| requires that the null members in C^n_a and the plug-in have the same component densities f_J at tick s. If C ranges over the continuing density parameters, or the alternative lineage carries its own posterior of those blocks, the ratio is unbounded in o and B_s = ∞ every tick, so cat cells never bet. *Repair:* state that in cat cells both sides use the same predictable plug-in of the continuing density factors and C ranges over weight coordinates only.

**m2. The temperature is still anti-conservative inside the region, by the posterior variance.** At ā = 1 the read is 0.005 against a plug-in of 0 (CM1's own K1). The excess is O(1/n_𝔰), as stated, but positive exactly where tempering matters. *Repair (optional):* read E_𝔰[π_c 𝟙_stat] − Var(Σβ_ℓ)/(1 − 2β̄_d) clipped at 0, or π_c at the posterior mean times P(stat); either is conservative.

**m3. c_m is finite "whatever 𝔰 has learned" only for its first term.** sup m̂²|u| ≤ √c_max/2 holds for any 𝔰, but sup|m_𝔰∂_um_𝔰| grows with |β̄|. *Repair:* bound it by the compactness of 𝔅 (if 𝔅 is bounded) or put the derivative under the envelope (m̂ := m_IMQ·min(m_𝔰, a fixed Lipschitz cap)).

**m4. Prop. D's scope.** D(c)'s statements are for scalar speeds; with block speeds and S ≠ 0, intermediate speed windows can stabilise what both extremes do not (S1 on CM4, check C2). D(d) should cite CM4's M4(e) (zero gain at satiation for a habit that does not read the block).

**m5. Wording.** "The run's parameter errors are bounded" means the approximation error of the run against its own denotation on the realised path (ϑ_b in §5.4), not error against the world. The text says so in §5.4; the opening paragraph and the hand-back should too.

### 3.4 One operation?
Yes: 2 write rules, 2 kinds of state, 8 named exceptions in 4 groups, 2 unmet goals apart. S1's sequential allocation is still rule 1's projection. S2's repair changes a read (booked information), not a rule. S3 changes a metric inside rule 1.

### 3.5 Learned versus set
As CM1 §10, and complete. Set: c_max, m²_min, the clip, b_c, the bet rule, ε_N, B and B_𝒮, the dictionary and L, d_ϑ, the level-2 truncation. Open (operator): ω_er, ϑ_N, ϑ_V, ϑ_R, scope rows, the K4 reading. W and ι_W parametrise the theorem and are not constants. S2's monotone-envelope repair would add one structural choice (the envelope's family), argued by convexity.

---

## 4. CM2: need chooses the channel, never the verdict

### 4.1 Strongest form
Open needs enter her one code as **relevance variables**: the code must stay informative about the future of every coordinate whose present deficit is nonzero, scored by log loss at innate resolution. The resulting metric W^k = Σρ(τ)h(s² + σ²)⁻¹hᵀ reads no forecast mean, so it cannot tell hope from dread. Perception and the store trade at a price μ; everything a law or a commit reads uses the need-free twin μ⁰. In imagination, need shifts the query of the composed read only as an importance proposal, with exact chain likelihood ratios, so every valuation is unbiased and need changes only which memories come to mind. One line, first-moment neutrality, separates attention from wishful belief. P7 explains why the decision-calibrated metric had to go.

### 4.2 Audit (re-derived)
- **(W°).** KL(𝒩(m, s² + σ²) ‖ 𝒩(m + hδ, s² + σ²)) = ½(hδ)²/(s² + σ²): translation-invariant, as is the Fisher information for location of any family under translation. Derivation (ii): the outside quadratic's Hessian is 1/σ² everywhere. Correct.
- **(ι).** With P = 1 + λ and test-channel noise N = dP/(P − d): 1 + N = (P − d + dP)/(P − d) and P + N = P²/(P − d), so I = ½log(P²/(P + dλ)) = ½log(1 + λ) − ½log(1 + dλ/(1 + λ)). Monotone in λ by CM2's algebra (2(1 + λ + θλ) > (1 + θ)(1 + λ) iff 1 + λ + θλ > θ). Correct.
- **P1** (IS-9 through every lead): every term carries γ_{t,k}; h, s², w⁻, ρ are need-free. Correct.
- **P5(a)–(b).** E_{P̃}[Lf] = E_P[f] with full support (softmax gates); Var minimised by P̃ ∝ P|f − c|. Correct. P5(d)'s Gibbs-tilt bias is stated correctly as an approximation.
- **P7.** If c is flat on S and M(m) = Var_u(∂Q/∂m), then M → 0 deep inside S and M > 0 outside when acts change ∂Q/∂m; a translation-invariant metric is constant, so it cannot equal M everywhere. Correct, with two conditions to state (m3).

### 4.3 Objections and repairs

**S1. P2(a) holds per tick, not over a stream.** The premise is two beliefs that differ by a translation δ orthogonal (in W) to the present body read 𝔅_t, with equal covariances, so that their present gates and sensors are equal. But δ changes the *need forecast*, which is the point: the forecast of b_{k,t+τ} is C_θA^τ(mean), and if C_θA^τδ ≠ 0 then A^τδ is not orthogonal to 𝔅 after τ ticks. Check C6 (x = (b, z), b′ = b + z): a translation along z enters b after one tick. From then on the two beliefs disagree about the present deficit, their gates differ, W differs, and so do sensor and gain. "On any common observation stream their posterior means differ by Π_s(I − K_sH)A·δ ... under any misspecification" therefore holds only up to the first tick at which the propagated difference reaches 𝔅 (minus whatever evidence removed first).
- **Why the core survives.** After that tick the disagreement is about the present, where IS-9 makes need effects legitimate, and P2(b) holds the body read at the need-free precision, so the disagreement about the present is itself corrected at need-free speed.
- **Repair.** Restate P2 in two parts. (a′) Per tick (single-step, in the sense of constraints.md K3): two beliefs with equal present gates get equal sensors and gains, whatever their forecasts. (a″) Over a stream: the gate disagreement |γ_t − γ′_t| ≤ Lip(γ)·‖C_θ(m_t − m′_t)‖, and by P2(b) that body-read disagreement contracts at the need-free filter's rate; so the asymmetry between a hopeful and a dire belief is bounded by Lip(γ) times a sequence that decays at a need-free rate. That is a theorem the design can prove, and it is what "checked alike" can mean under IS-9.

**m1. (LD) is a write from imagination.** D is written by rule 1's generalised-Bayes step "under the rollout handler", with a loss that is an estimator's second moment, not the likelihood of any observation. In CL6 the rollout handler forecasts; it does not write learned blocks. The count stays 2/2 (a site of rule 1), but this is a new kind of site and should be an exception in group A ("a site whose loss is the variance of her own estimator, written under the rollout handler"), not hidden in "non-conjugate sites".

**m2. Water-filling per atom ignores redundancy across stored atoms.** Reverse water-filling is exact for independent directions. Stored stretches that share content each pay their full rate, so the store over-charges redundancy (the mirror of CM1's S1, which under-values it). *Repair:* code each stretch conditionally on the laws *and on the stretches already kept* in a fixed order (Gray's conditional rate–distortion again), or water-fill in the eigenbasis of the joint W-weighted covariance of the kept set.

**m3. P7's scope.** It needs S wider than the forecast spread (otherwise M never reaches 0, though it still varies) and acts that change ∂Q/∂m outside S (otherwise M ≡ 0, which is location-free). Both hold in the join; state them.

**m4. The held body read is a joint constraint.** Holding the posterior precision of C_θx at its need-free value while water-filling 𝔅^⊥ at a higher price is feasible only as a constraint on the whole sensor, because 𝔅 and 𝔅^⊥ directions are correlated under Σ_pred: coarsening a correlated 𝔅^⊥ direction lowers what is known about the body read. *Repair:* state the sensor choice as the constrained program (a log-det or SDP form, Tanaka et al.'s), or add a direct sensor on 𝔅 whose precision makes up the shortfall.

**m5. Infeasible stock.** If R_0 ≥ C (laws fill the stock), μ = ∞ and every refinement is dropped. CM2's failure 6 names it; the operation should say what it does there (keep sites only; perception at μ^in unaffected).

**Against the join (X3):** the μ⁰ conjunct in the commit's bar and the moving merge margin are better placed in the code-length prior. Not counted again.

### 4.4 One operation?
Yes: 2/2. Everything is a read, a block of 𝒬⁺, or a site of rule 1. Exceptions: five removed or placed (CL2's cap and floor, its exception 1, the location-dependent need term, the forecast-gate route, the drain default), one added (m1's site), plus two duals with need-free twins as reads.

### 4.5 Learned versus set
Learned: the laws, h, s², ρ, relation blocks, D. Set: C, κ_in, B, σ_k and S_k (innate), Σ_D, M, the unit weight between W^F and W^k (argued: both in nats), the linear γ in (W°) (argued by the quadratic outside branch). Open: ϑ_R, ω_er, the presence clause. The present-body-read hold is a structural choice that should be listed beside these.

---

## 5. CM3: reads that compose, learned by contrast

### 5.1 Strongest form
CL1's chain of belief-valued, content-addressed hops inside one tick, with three changes that make it a learning operation rather than a lookup: every read block is written by the score of the marginal likelihood (posterior minus prior responsibility), so it does not move without evidence; exact pairwise hop posteriors come from one forward–backward per frequency, which is what that score needs on a chain; and relations are piecewise affine on the join's own regime cells, which gives the map between hops its nonlinearity at no new state. Recall feeds learning by ordering EP refinements, never by adding sites. The comparison with induction heads is honest and corrects CL1: one hop already is an induction head, chains are hop_k at linear depth, and pointer doubling is absent.

### 5.2 Audit (re-derived)
- **(1)–(2).** ∇log Σ_τ p(τ)L(τ) = E_{p(τ|o)}∇log p(τ); for a gate ĝ/Z, E_post∇log g = Σ(w^post − g)∇log ĝ because ∇log Z = E_g∇log ĝ. CL1's regression dropped −E_g∇log ĝ: this is exactly CCL1 S1, repaired.
- **L1.** (a) L constant ⇒ w^post = g ⇒ zero. (b) Σ_ι g∇log g = 0. (c) The chain prior's score groups by consecutive pairs. Correct.
- **L2.** With a common metric C, log g is linear in μ minus log Z(μ), log Z convex, μ = A m̃ linear: concave in vec A, Fisher (m̃m̃ᵀ) ⊗ C⁻¹Cov_g(k)C⁻¹. Correct at frozen C (C contains AR_bAᵀ, which the design holds fixed for the step, as stated).
- **L3.** Σ_rw_rDir(α + e_r) with w_r ∝ α_r equals Dir(α) (the Dirichlet's predictive-update identity); its moment match is Dir(α). Correct.
- **Prop. T.** With φ ~ 𝒩(0, S⁻¹), E_φe^{iφᵀw − ½φᵀBφ} = |S|^{1/2}|S + B|^{−1/2}exp(−½wᵀ(S + B)⁻¹w) ∝ 𝒩(w; 0, S + B) with a tuple-free constant. Applied to w = v − ΣH_oΓd and B = ΣH_oΓDΓᵀH_oᵀ, the per-hop factors u_a multiply, and for fixed φ the sum over tuples is a chain sum. Exact as N → ∞. Correct.
- **(Cap).** E exp(−½‖k − μ‖²) for k ~ 𝒩(c, s²I_d) = (1 + s²)^{−d/2}exp(−½‖μ − c‖²/(1 + s²)); Markov over wrong entries. Correct under its independence premise (m3).
- **Prop. C(a)–(b).** EP replaces a site; it never adds one. Correct. (c) holds for linear-Gaussian sites only, as stated.

### 5.3 Objections and repairs

**S1. Prop. T's finite-N error is absolute, and (L) needs it to be relative.** Each summand of the transfer estimate has modulus ≤ 1, so the Monte Carlo error is O(1/√N) in absolute terms. The quantities estimated are p(ι^j = a, o) up to a common factor, and that factor, |S|^{1/2}|S + B|^{−1/2}exp(−½·), is O(∏_i(1 + λ_i)^{−1/2}): exponentially small in the effective dimension of the recalled values. So the relative error of the hop posteriors, and of the pairwise posteriors (L) consumes, grows like exp(c·d_eff)/√N. Two consequences:
- L1's exact zero survives only when L is exactly constant across tuples (then the common factor cancels at any N). For an observation that discriminates weakly, the estimated w^post − g is noise, and the self-normalised ratio has an O(1/N) bias, so blocks can drift without evidence at the estimator's bias. That is the defect (L) was built to remove.
- CM3 says kept tuples are scored exactly in Gaussian form, so the denotation is untouched; but the *site* of (L) is written from the pairwise statistics.
- **Repair.** Write (L)'s statistics from the exact scores of the kept beam plus the moment-conserving remainder (CM3 §3.3 already shows the remainder conserves E_g[k]); use the transfer form only as the proposal that chooses the beam. State the N needed for the proposal as a function of d_eff (it is the code's limit, as CL1's crosstalk was).

**S2. P1's universality premise is not the join's gate.** P1 assumes w(e | x) ∝ ω_e𝒩(x; μ_e, Ψ_e), a quadratic-softmax function of the stalk, and concludes that m ↦ Σ_ew(e | m)(A_{r,e}m + δ_{r,e}) is a Gaussian-gated mixture of experts, dense as |E| grows. But in (R′) the hop draws e_j from w_{b^{j−1}}: the keying belief's own e-marginal, which for the live hop is the filtered posterior of the configuration given her history, and for a stored hop the smoothed marginal stored in the key. In a switching model e_t is not a function of x_t; the history carries information about it. So the map between hops is a function of (w, m) jointly, not of m, and the universality statement in m does not apply as written.
- **Repair (either).** (a) State P1 for what the hop computes: the map from a CG belief {w(e), m_e} to the query mixture Σ_ew(e)𝒩(A_{r,e}m_e + δ_{r,e}, ·), which is at least as expressive (it can read history through w) and is universal in m only where the join's index transitions read the stalk (recurrent switching). (b) Or gate the pieces by the CG conditional p(e | x) evaluated at the query, which the joint CG belief supplies in closed form; then P1 holds as stated, at the cost of ignoring history in the gate.

**m1. CM3 §9's need term is location-dependent and unweighted.** See X5. *Repair:* withdraw it in favour of CM2's (Gγ) and (IS).

**m2. Merges of stored positions in rule 2.** See X4.

**m3. (Cap)'s independence.** Later hops are keyed by stored beliefs that are themselves store entries, and the keys of their successors are not independent of them. *Repair:* state (Cap) for hop 1, and for later hops conditionally on the keying entry, with the successor's key excluded from the wrong set.

**m4. The uniform index bound.** Rahimi–Recht's Claim 1 covers a shift-invariant kernel of differences; the belief code multiplies by width-damping factors |c(R)_n| that depend on R. The bound extends (summands still ≤ 1, Lipschitz in R on a compact set), but the constant needs R's range in diam 𝒱.

**m5. Prop. C(c).** In the join the windows' sites are switching (CG) sites, so EP's fixed point is not the exact posterior and need not be schedule-independent; the claim should cite group A1, as it partly does.

### 5.4 One operation?
Yes: 2/2, no exception added; its non-conjugate sites sit in A1 (old exception 2) and its curvature in B1 (old 13).

### 5.5 Learned versus set
As CM3 §12, complete. Set: H_max, |ℛ|_max, K, N, the frequency seed, Σ₀; the pieces = the join's cells (structural, argued). The choice of (L) is a structural choice correctly argued as the only form with L1 and L3.

---

## 6. CM4: the reciprocal tick in closed loop

### 6.1 Strongest form
The other's learning about her is a slow stalk of her own fast layer, written by her own rule under the port swap, now driven by what she shows as a perceiver receives it (her self-view sample), with his features taken in posterior expectation. His adaptation sits in the commit's null under comparison increments, so validity no longer needs him to be in her model. The dyad's stability is stated for every pair of speeds (an exact parabola with apex 1 − s, where s is the Berk–Nash self-term read from her misfit), for every block speed matrix (a diagonal Lyapunov certificate), and the loop is shown to close only through her policy's dependence on her belief, so it is exactly open at satiation for a habit that does not read him. An innate actuator floor keeps every act direction informative, removing self-confirming off-path beliefs and giving an instrument of fixed strength under every K4 reading.

### 6.2 Audit (re-derived)
- **M4(b).** With ΓG = [[(s − 1)I, A], [eB, −eI]]: (λ + a)(λ + e) = eμ, a = 1 − s. For λ² + (a + e)λ + e(a − μ) with real positive middle coefficient, the roots are in the open left half-plane iff Re b > 0 and (a + e)²Re b > (Im b)², b = e(a − μ); that is Re μ < a − e(Im μ)²/(a + e)², and e/(a + e)² is maximal at e = a. So "stable at every ratio iff Re μ < (1 − s) − (Im μ)²/(4(1 − s))". Check C1: 0 mismatches in 3000 random (s, μ).
- **Real scalar D-stability.** trace(DG) = d₁(s − 1) − d₂, det(DG) = d₁d₂((1 − s) − μ): D-stable iff s < 1 (robustly) and μ < 1 − s. Correct.
- **M4(c), extremes.** She fast: Γ_H(S − I) Hurwitz needs Re spec(S) < 1 (scalar Γ_H), and the reduced slow system ϑ̇ = Γ_M(B(I − S)⁻¹A − I)ϑ needs Re spec(B(I − S)⁻¹A) < 1. He fast: ϑ = Bm, reduced ṁ = Γ_H(S + AB − I)m. Correct as conditions *at the extremes*.
- **M4(d).** With P = blockdiag(d_HΓ_H⁻¹, d_MΓ_M⁻¹) ≻ 0, (ΓG)ᵀP + PΓG = GᵀD + DG because the scalar blocks of D commute with Γ's blocks. So DG + GᵀD ≺ 0 ⇒ ΓG Hurwitz for every block-SPD Γ. Correct, and a genuinely useful certificate.
- **(SG).** The Schur complement of DG + GᵀD, with ‖d_HA + d_MBᵀ‖ ≤ d_H‖A‖ + d_M‖B‖, minimised at d_H/d_M = ‖B‖/‖A‖, gives ‖A‖‖B‖ < λ_min(I − S_sym). Correct.
- **M4(e).** B and S both carry D_mπ; at γ ≡ 0 the act is the habit, so if the habit's features do not read the block m, D_mπ = 0, B = S = 0, spec(AB) = {0}, and ΓG is block triangular with spectrum −Γ_H, −Γ_M. Correct.
- **M5(a).** Stationary concentration of a one-sided relaxation with a constant information i: ν = ν⁰ + i/(hq). Correct.

### 6.3 Objections and repairs

**S1. Intermediate speeds can stabilise what both extremes do not.** M4(c) ends: "no speed stabilises a rest point that violates both {(i), (iii)} and (ii), and a speed ratio does stabilise one that meets either set, as the ratio goes to that extreme." The second half is right. The first half is the scalar case's property (there all three conditions reduce to Re μ < 1 − s and the hardest ratio is intermediate) and fails in higher dimension. Check C2 searched random G with 2 + 2 dimensions and found 8 of 15 790 that violate (i) and (ii) yet are Hurwitz at some ratio. One of them: spec(S) = {−0.757, 1.015}, spec(S + AB) = 1.122 ± 0.385i, and max Re λ(ΓG) = +0.010 at e = 10⁻⁴, −0.0008 at e = 0.04, −0.071 at e = 1, +0.081 at e = 10, +0.12 at e = 10⁴. So a window of speed ratios stabilises it. M4(f)'s "it cannot stabilise one that violates (ii)" fails for the same reason: if she starts slow (e large) at such a point, speeding her up, within her range, stabilises it.
- **Repair.** State (c) as what it proves: the conditions for stability *in the limit* of each extreme. Add the read the design can compute cheaply: the root locus of ΓG over the one-parameter family Γ = blockdiag(Γ_H, eΓ_M), e ∈ (0, ∞), which gives the set of stabilising ratios exactly (an O(d³) eigenproblem per e, off the fast path, like the other stability reads). (f) becomes: her learned rate moves e within her reachable range, and the stability type at her current rate is a read; whether some reachable rate stabilises is read from the locus. The certificate (d) is untouched (it is sufficient for every speed).

**m1. M2(b) omits the cross-covariance of ϑ_c and m_c.** His driving term is 𝒦(o^◁ − ϑΦ(m)). Her posterior of (ϑ_c, m_c) is joint, and ϑ_c is inferred through m_c's law, so E_q[ϑΦ(m)] = ϑ̄Φ̄ + Cov(vec ϑ, Φ(m))-terms. The residual's predictable mean is then first order in that cross-covariance, not second order in Ξ alone. This affects attribution only (M3 keeps validity). *Repair:* use E_q[ϑΦ(m)] from the joint CG stalk group, which is available in closed form at the linearisation, and add the cross-covariance to the read r_c.

**m2. (SG) is tight in the scalar case only for μ ≥ 0.** For μ = AB < 0 the exact condition μ < 1 − s holds for any |μ|, while (SG) requires |μ| < 1 − s (check C7: μ = −2, s = 0). The LMI (d) is tight there (choose d_H/d_M = −B/A, which cancels the off-diagonal block); (SG) is its aligned-coupling bound. CM4's K3b already shows the LMI certifying antisymmetric coupling at any size. *Repair:* say the LMI is tight in the scalar case and (SG) is its bound for aligned coupling.

**m3. P_c is a covariance, not a precision.** In (R♭), P⁻¹_{t+1} = ρ(P⁻¹) + ω(Φ̄Φ̄ᵀ + Ξ)/σ² accumulates information, so P⁻¹ is the precision and P (which multiplies the gain) is the column covariance of the matrix-normal. The text calls P "his column precision". The update is the correct RLS form; only the name is wrong.

**m4. The floor's information under clipping.** i_♭(v) = vᵀCov_{k♭}(ψ)v/σ² "whatever q_a is" holds for additive noise and linear ψ away from the range bounds. With clipping at Y, an act law that sits at a bound sees part of the floor clipped. *Repair:* define i_♭(v) := inf_{u∈Y} vᵀCov_ξ(ψ(u ⊕ ξ))v/σ², which is still positive by full support (clipping maps mass to the boundary but leaves variance).

**m5. M4(g) uses R′ in open loop.** CM1's R″ is pathwise and closed-loop; with the floor (X6) its persistence holds on command directions. *Repair:* cite R″; M4(g) then becomes a statement about bounded data on every persistently informative path.

**m6. The floor and ‖B‖.** "Convolution can only reduce the policy score's variance" is Fisher information's monotonicity under a Markov kernel. ‖B‖ is an operator norm of D_πϑ*·D_mπ; to bound it by that Fisher information, apply Cauchy–Schwarz with the displayed features' variance: ‖D_mE_{q∗k}[f]‖ ≤ √Var(f)·√I_{q∗k}(m). State it so.

### 6.4 One operation?
Yes: 2/2. The floor is a box constant beside the sensor floors; the habit's pre-floor typing is a typing clause; ω_c is a Gamma block. Exceptions: CL4's first-order learner leaves the validity group and joins misspecification (A2 in CM1's grouping would become part of a misspecification group); CL6's old 6 narrowed.

### 6.5 Learned versus set
Learned: q_c, σ²_c, Δ of Φ_c, Q^ϑ_c, ω_c. Set: Σ_♭, β_♭ (innate body constants, with the face), d_ϑ, K, the memory grid, the bet range. The floor's size is not derived, as the design says. The choice of o^◁ (the self-view sample, not Tκ(u)) is structural and well argued.

---

## 7. CM5: one reference design

### 7.1 Strongest form
One fixed design over her own command range, the defensive uniform ν₀ the join already carries, is used three times: her self-view kernel is post-stratified to it, so it converges to the ν₀-projection of her real face map whatever her policy; the read of another uses ν₀'s moments as its prior and is the exact mean-field cut posterior; and the render-to-human bridge is a population prior taken at ν₀ and recomputed with her face. Because all three live at one design, the copy's emission M_T + δ^pop converges to the human map in her own coordinates. Identification of the correspondence from being imitated is shown to be product-only, with the precedents' faithful-mirror assumption as a degenerate prior, and reading (i)'s typing is shown to leak through a backward moment. The weights read only declassified counts, so the form is admissible under every reading.

### 7.2 Audit (re-derived)
- **D1(a).** The weighted Gram is Σ_kν₀(A_k)E_{μ̄|A_k}[κκᵀ], which is the Gram under μ̃ with ν₀-density ρ̃ (cell average 1). Correct; adaptivity of the policy does not matter because f is deterministic given u.
- **D1(b).** β(μ̃) − β(ν₀) = (E_μ̃κκᵀ)⁻¹E_μ̃[κρᵀ]; E_μ̃[κρᵀ] = Σ_kν₀(A_k)(Cov_{ν₀|A_k}(ρ̃, κρᵀ) + E_{ν₀|A_k}[κρᵀ]), and the second sum is E_{ν₀}[κρᵀ] = 0. Correct; O(h²·Lip·Lip) per cell.
- **D2(a)–(b).** E_T‖r − Tũ‖²_{R⁻¹} = ‖r − Mũ‖² + Σ_{ij}ũ_iũ_jtr(R⁻¹Σ^{(i,j)}); the mean-field update is quadratic in ũ; mean H⁻¹(MᵀR⁻¹r + Λ₀ū₀). Correct (m3 on the offset).
- **D5(a).** (T + δ)A, A⁻¹G give the same product; with δ free, every A is attainable. Correct.
- **D5(c).** Regressing the seed on x^F recovers Cov(x^F, h) = Var(x^F)β_back; dividing by the first stage gives the instrumented effect. Correct; K5's 0.591 against 0.6 is consistent.
- **D7.** Mixture e-process growth ≥ the weighted average of growths (concavity of log). Correct.

### 7.3 Objections and repairs

**S1. A fixed partition of the command range does not scale with the command's dimension.** D1 needs every cell covered and gives a bias O(h²) in the cell diameter h. With d_u command coordinates (an action-unit face has tens), K cells per axis give K^{d_u} cells; for a fixed total K_tot, h ∼ K_tot^{−1/d_u}, so the bias rate is K_tot^{−2/d_u}, and coverage (ν_∅ → 0) takes a time of order K_tot. With n_k ∈ {0, 1} for almost every cell, the weights ν₀(A_k)/n_k are extremely variable and n_eff collapses, which makes T's posterior honestly wide but also useless. CM5's K2 is a scalar check, where none of this shows.
- **Repair.** Post-stratify on a low-dimensional statistic, which is what the normal equations need: **calibration (raking) weights** on the emitted acts such that Σ_iw_iκ(u_i)κ(u_i)ᵀ and Σ_iw_iψ₂(u_i) match their ν₀ values, with ψ₂ a few higher basis terms. The Gram is then exact; the bias is the part of the basis error ρ outside span(κ ⊗ ψ₂), controlled by how many terms are calibrated, not by d_u. The weights still read only declassified emitted acts and ν₀'s moments (type ⊥), so admissibility under every reading is kept. Or use an adaptive partition (a tree refined where 𝔰_sv finds within-cell structure, the rule-2 refinement CM5 §10 mentions and declines). State the rate in d_u either way.

**S2. D4(b): a look change biases the read's mean during relearning.** §3.2 opens a new cell "with prior mean the old posterior mean and the innate start width", while §3.5 recomputes δ^pop at once. During relearning M_copy = M_T,old + δ^pop_new = T^h + (T^{ν₀}_{render,old} − T^{ν₀}_{render,new}) to first order: a mean bias equal to the look change, multiplied by the (lowered) gain of the read. "Transiently and in gain only, never as a lasting bias" is right about "transiently" and wrong about "in gain only".
- **Repair.** Open the new cell with prior mean M_T,old + (T^{ν₀}_{render,new} − T^{ν₀}_{render,old}) (the offline difference, computed exactly by the same quadrature as δ^pop) and the innate start width. Then M_copy's mean stays at T^h through the change, self-before-other is kept (the width is reset, so 𝒰 lowers the gain), and D4(b) holds as stated. The offline difference is not T's prior (the ablation CM5 rejects); it only moves the old mean.

**m1. Watson's necessity index as written is not an average of canonical correlations.** ν²_g = tr(BΣ_hBᵀ)/tr(Var z_g) is a variance-weighted trace ratio. Check C3: with Var z = diag(100, 1) and B driving only the second coordinate fully, ν² = 0.0099, while the mean of squared canonical correlations over g's two directions is 0.5 (and s² = 1). *Repair:* whiten z: ν²_g := tr(Var z^{−½}BΣ_hBᵀVar z^{−½})/dim z. Then both indices are averages of the same squared canonical correlations, as claimed.

**m2. D6 is a lower bound.** For two given copies, the mean difference ΣΔB_ℓψ(u_{t−ℓ}) is known at predict whatever made u, so the whole of ψ contributes to the expected log-likelihood ratio. The exogenous part is the part that cannot be absorbed by differences in the copies' own dynamics. *Repair:* state 𝒟_{cc′} as the confounding-robust lower bound on the discrimination rate.

**m3. D2 omits the offset's uncertainty.** T = [t₀, T̃] is uncertain jointly; E‖r′ − t₀ − T̃ũ‖² has a linear term in ũ from Cov(t₀, T̃). *Repair:* take the expectation over κ = (1, ũ), i.e. define 𝒰 on the full basis including the constant column. Also, "exact" is exact for the Gaussian surrogate of ν₀'s prior on κ̃, not for the uniform ν₀ itself; say so.

**m4. n_eff with uncovered mass.** Kish's size of the per-site weights ν_k/n_k is (Σ_{covered}ν_k)²/Σν_k²/n_k = (1 − ν_∅)²/Σν_k²/n_k. The stated formula drops (1 − ν_∅)².

**m5. Placement.** The plant version's new cell is opened by a declared hardware fact, outside rule 2: group it with CM1's C2 (facts from outside the operation). Old cell statistics leave by rule 1's allocation (X4), not rule 2.

**m6. Names.** 𝔪_sv and CL6's temperature should be 𝔰_sv and CM1's stationary-region η (X8).

### 7.4 One operation?
Yes: 2/2, no exception added; CL3's E3 and E4 fold into A1; U1 narrowed. S1's calibration weights are still site weights of rule 1.

### 7.5 Learned versus set
As CM5 §10. Set: ν₀ (already in the join), the partition (to be replaced by the calibration statistic under S1's repair; then the number of calibrated terms is the structural constant), the anatomical basis, τ_ext, the command basis and lags, p₀(T). Offline priors δ^pop, Σ_δ, G^pop, Σ_G, R^pop are computed, not learned by living; under (ii) and (iii) they stay so for life, which the design states.

---

## 8. CM6: affect as reads of the tick

### 8.1 Strongest form
Nothing is added to the operation. Valence is the tick's decrease of the act's own need free energy ℱ, telescoped exactly over predict, evidence, projection and re-gating; its evidential part is split exactly over the Bayes step's sites by integrating a posterior covariance along the step's own tempering path, so every share has an Object; it splits exactly into outcome and coping; arousal is the Rényi-2 information the tick took in and bounds evidential valence through the stakes; concepts are her own committed causes read for their need profiles. The theories of affect become different functionals of one state, with stated conditions where they come apart, and four places where the join itself takes sides.

### 8.2 Audit (re-derived)
- **(F1)–(F2).** ℱ[q] = −log Σ_uπ(u)exp(−⟨q, h(·, u)⟩) is minus a log-sum-exp of affine functionals, hence concave; δℱ/δq = E_{p*[q]}h. The sandwich follows from concavity. Correct (with γ_t held fixed inside ℱ_t; m2).
- **V1.** The four brackets telescope. Correct. V1(c)'s |v^proj| = √(2·level) is the definition of the level term; that need's term "keeps it small" depends on the other terms of 𝒟 (m3).
- **(ATTR).** dp_τ/dτ = −p_τ(L − E_{p_τ}L), so dℱ[p_τ]/dτ = −Σ_sw_sCov_{p_τ}(φ[p_τ], ℓ_s); integrate. Exact, with completeness. Correct.
- **V3.** −log E_πe^{−𝒥} = E_π𝒥 − log E_πe^{−(𝒥 − E𝒥)}, ℰ ≥ 0 by Jensen. Correct.
- **D₂.** With Σ_α = 2Σ_q − Σ_p (van Erven's order), D₂ = Δmᵀ(2Σ_q − Σ_p)⁻¹Δm − ½log(|2Σ_q − Σ_p||Σ_p|/|Σ_q|²); finite under conditioning (Σ_p ⪯ Σ_q), and under weighted sites (their Gauss–Newton precisions are nonnegative). Correct.
- **(ENV).** ⟨φ, p − q⁻⟩ = Cov_{q⁻}(φ, p/q⁻) ≤ √Var_{q⁻}(φ)·√χ², and χ² = e^{D₂} − 1. Correct.

### 8.3 Objections and repairs

**S1. Prop. K1 needs one partition; the class set is several.** K1 uses E_q[φ] = Σ_cw_cE_q[φ | c] and the law of total variance over c. Both need c to be one categorical variable whose values partition the latent space. CM6 §4.1 takes w_{c,t} = q_t(c) "over the class set 𝒞ℓ_t (items of every head, committed causes, copies, archived causes)": these are values of different index variables (the configuration, the per-head recall index, the binding to copies, the archive), which overlap. Then Σ_cw_c ≠ 1 in general and the decomposition, R²_concept and its stated range [0, 1] fail as written.
- **Repair.** State K1 per index root (each is a partition): R²_root = Var_w(E[φ | root])/Var_q(φ). For the joint index ι = (ι₁, …, ι_n), use the chain rule of the variance decomposition (nested ANOVA): Var(φ) = Var(E[φ | ι₁]) + E Var(E[φ | ι₁, ι₂] | ι₁) + … + E Var(φ | ι), which assigns each root its incremental share in a stated order, and an order-free summary (Shapley over roots) if wanted. All are reads; the count is unchanged. §4.3's participation ratio and §6.2(5)'s ablation then name which root is removed.

**S2. Two claims hold only under particular settings of the join.** (a) "Arousal is need-free" (§3.1) and the reading of (ENV) as "aroused by information, not by need" need CM1's exact living target. Under CM2's need-chosen sensor, an open need sharpens intake along W^k, which raises D₂ for the same world (X2). (b) §6.3's first commitment, "need reaches resolution only through squared or variance terms ... so what she resolves and recalls depends on the size of what is at stake, not on whether it is good or bad", is true for sign flips, but under CM1's store value the size of the stakes is itself zero where all is well and large where it is not (CM2's P7, P8). So retention is richer in dire spells: a structure that mood-congruent memory theories would read as a bias by valence. The commitment holds only with CM2's location-free metric in the store (X1).
- **Repair.** Make both conditional and say which join setting CM6 assumes: arousal defined on the need-free channel (or declared need-modulated through intake, still exact at satiation); §6.3 restated as "no bias by sign at equal stakes", and, as a falsifiable commitment, only under the location-free store metric. CM6's V1(c) needs the level term in lumping, which X1's settlement keeps.

**m1. The envelope is not a V.** (ENV) gives A ≥ log(1 + v²/s²): quadratic near v = 0 and logarithmic in the arms (check C4: A_min = 0.01, 0.22, 0.69, 2.30, 4.62 at |v|/s = 0.1, 0.5, 1, 3, 10). In the (valence, arousal) plane that is a U with concave arms, not a V with slope s. The qualitative claims (flat at satiation, steeper with stakes) stand. *Repair:* call it a U-shaped envelope and state its form.

**m2. The evidence's effect on the gates is not attributed.** ℱ_t holds γ_t fixed, so when the tick's body evidence moves b̂ across a set-region edge, that change lands in v^gate, unattributed to the site that caused it. *Repair:* run the tempering path with γ(b̂(p_τ)) varying along it (γ is smooth in b̂: 1 − e^{−c}); the derivative gains a term ⟨∂ℱ/∂γ, dγ/dτ⟩, which is again a covariance with ℓ_s, so completeness is kept and the Object extends to interoceptive evidence.

**m3. V1(c).** "Need's own term keeps it small" is a property of the minimiser of 𝒟 only when the other terms of 𝒟 do not trade against it; state it as "bounded by √(2𝒟_t(A_t))", which is what the minimisation gives.

**m4. Arm 1 and K13.** As CM6 says: a quantity named valence entering an innate prior comes close to Principle 2's "no hand-named emotion variables". Arm 0 is the default; keep it so.

### 8.4 One operation?
Yes: 0 rules, 0 kinds added. The reads' approximations sit in A1.

### 8.5 Learned versus set
Reads have no parameters of their own (R-c), correctly argued: a fitted read would need a label. Set: the choice of functionals (ℱ, D₂, KL(p*‖π), profiles), the straight tempering path, quadrature nodes. The path choice matters only through interactions between sites, as stated.

---

## 9. Picks, joins, unity, the strongest operation

### 9.1 Most original and boldest
- **Most original: CM2.** Open needs as relevance variables of the state's code gives a metric that is location-free by construction, with two derivations that coincide. P7 explains why every decision-calibrated attention (CL2's, Arumugam–Van Roy's) must treat hope and dread differently under a flat-topped cost. The need-tilted composed read as an importance proposal with exact chain weights, learned as the amortised zero-variance proposal from her own estimator's variance, puts need into what comes to mind while leaving every valuation unbiased. "First-moment neutrality" is the first single criterion in the line that covers perception, memory and imagination together. Its one serious error (S1) is in the scope of a corollary, not in the object.
- **Boldest: CM6.** It is the first design in the line to commit the join on affect: valence, arousal and concepts as exact functionals of the tick, eight theories mapped to reads, and four places where the join itself takes a falsifiable side (no bias by sign in belief, mood as a read of slow state, no valence-driven learning rate, concept formation need-free). Two of its claims depend on choices other designs make (S2), which is the price of saying something definite.

### 9.2 Joins and special cases
- **CM1 is the host.** Every other design enters it without a rule or a kind.
- **CM2 ⊃ CM1's store allocation at γ ≡ 0, to second order.** CM1's recall-predictive value KL(p^run[𝒮] ‖ p^run[𝒮 ∖ x]) is ½δᵀW^Fδ to second order, so CM1's whole-entry allocation is CM2's code at γ ≡ 0 with whole entries as atoms. CM2's living sensor reduces to CM1's exact target with the identity sensor (μ^in = 0).
- **CM3 ⊃ CL1 ⊃ CK5's read** (|E| = 1, H = 1, identity relation, Γ = γI). CM3's read is exactly what CM1 §6.1 names as CL1's entry point (relation blocks of class rec written by the normalised gate's site).
- **CM4 ⊃ CM1's ϑ_c and Prop. D.** With o^◁ = u, Φ at her mean, no floor (k_♭ = δ₀) and s = 0, (R♭) is CL4's (R) as CM1 carries it, and M4(b) is CM1's D(c) parabola.
- **CM5 ⊃ CL3.** With all cell weights 1 and the habit's moments as the read's prior, CM5 is CL3; with δ^pop = 0 it is CL3's strict-reading form.
- **CM6 reads CM1's tick.** It needs (R*)'s level term in lumping (V1(c)) and the exact living target for need-free arousal.
- **CM2's proposal and CM3's placement are alternatives,** not special cases (shift with exact weights against metric sharpening without weights); at D = 0 and κ = 0 both are CM3's need-free read.
- **Cross-repairs found this round:** CM4's floor discharges CM1's persistence on command directions (X6) and CM5's coverage (X7); CM2's location-free metric repairs CM1's store value (X1, S3 on CM1) and is what CM6 §6.3 needs; CM1's R″ makes CM4's M4(g) closed-loop; CM2's exact weights repair CM3's §9 placement (X5).

### 9.3 Unity: the count with each design in the join

| Design | Rules added | Kinds added | Join with it | Exceptions (in CM1's groups) | Condition |
|---|---|---|---|---|---|
| CM1 | (host) | (host) | **2 / 2** | 8 (A1, A2, B1, B2, B3, C1, C2, D1) + U1, U2 | sequential allocation (S1); signed-curvature persistence or monotone envelope (S2) |
| CM2 | 0 | 0 | **2 / 2** | +1 (the (LD) site written under the rollout handler, group A); −CL2's five | P2 restated per tick and to a stopping time (S1); no μ⁰ in the commit's bar (X3) |
| CM3 | 0 | 0 | **2 / 2** | 0 (sites in A1, curvature in B1) | (L) from exact beam statistics (S1); P1 restated (S2); merges in rule 1 (X4) |
| CM4 | 0 | 0 | **2 / 2** | −1 net (CL4's first-order learner joins a misspecification group with A2; CL6's old 6 narrowed) | intermediate-ratio window as a read (S1) |
| CM5 | 0 | 0 | **2 / 2** | 0 (E3, E4 into A1; U1 narrowed; the plant-version fact into C2) | calibration weights (S1); shifted prior at a look change (S2) |
| CM6 | 0 | 0 | **2 / 2** | 0 (approximations of reads into A1) | K1 per index root (S1); arousal on the need-free channel (S2) |

**The join with all six: 2 write rules and 2 kinds of state, about 8 named exceptions in 4 groups (CM1's 8, +1 for (LD), −1 by merging A2 with CM4's misspecification group), and 2 unmet goals apart.** Six settlements are needed, none of which adds state: one store metric (X1), one living sensor with arousal defined on the need-free channel (X2), one meaning of rule 2 (X3), one place for every exit from the store (X4), one form of need in imagination (X5), and the floor as the box's actuator constant (X6). The exception list falls from CL6's 17 (about 25 with round CL's six) to about 8, with every round-CL field kept.

### 9.4 Strongest operation(s)
- **The join (CM1) with CM4's floor and CM2's location-free store metric** is the strongest operation of the round. It is the combination in which the run's bound holds pathwise and in closed loop with its persistence condition met on every act direction by the body, the commit is valid with no tail condition and no need term, and need reaches memory without valence structure.
- **CM2's code (with its proposal)** is the strongest single new operation: the projection, perception and imagination under one need criterion that is provably blind to hope and dread at the tick.
- **CM4's block certificate** is the strongest single result: a sufficient condition for the dyad's stability at every speed matrix the join can produce, computable as a small LMI.

---

## 10. Checks (/tmp/claude-0/ccm1/checks.py; equations only)

| Id | What | Result |
|---|---|---|
| C1 | CM4 M4(b): roots of λ² + (a + e)λ + e(a − μ) over e ∈ [10⁻⁴, 10⁴] against Re μ < a − (Im μ)²/(4a) | 0 mismatches in 3000 random (s, μ) away from the boundary |
| C2 | CM4 M4(c): random G with 2 + 2 dimensions violating both extreme conditions; is ΓG Hurwitz at some ratio? | 8 of 15 790 are; one with spec(S) = {−0.757, 1.015}, spec(S + AB) = 1.122 ± 0.385i: max Re λ = +0.010 (e = 10⁻⁴), −0.0008 (0.04), −0.071 (1), +0.081 (10), +0.12 (10⁴) |
| C3 | CM5 Watson indices with Var z = diag(100, 1), B = (0, 1)ᵀ | trace-ratio necessity 0.0099; mean squared canonical correlation over g's directions 0.5; sufficiency 1.0 |
| C4 | CM6 (ENV) as a lower bound on arousal, A ≥ log(1 + v²/s²) | 0.010, 0.223, 0.693, 2.303, 4.615 at \|v\|/s = 0.1, 0.5, 1, 3, 10 |
| C5 | CM1 (Alloc) with two identical atoms | each has leave-one-out value 0; both released at μ_𝒮 = 0 (by inspection of the definition) |
| C6 | CM2 P2: a translation orthogonal to the body read under b′ = b + z | A·(0, 1)ᵀ = (1, 0.9)ᵀ: inside the body read after one tick |
| C7 | CM4 (SG) at μ = AB = −2, s = 0 | exact D-stability holds; (SG) fails |
| C8 | CM1 IMQ influence at c = 16: ψ(u) = m²u − 2m∂_um | sup ψ = 2.13 at u = 3.8; min ψ′ = −0.14 at u = 6.5, where the booked weight m² = 0.27 |

---

## 11. Proposed slots for round CN (deepening; six)

1. **The join written once with round CM's parts (CM1 host).** Apply the six settlements of §9.3 (store metric, living sensor and arousal's channel, rule 2's single meaning, store exits in rule 1, need in imagination, the floor); make (Alloc) sequential; restate R″ with signed-curvature persistence or a monotone envelope, and discharge its persistence on act directions by the floor; state the cat cells' shared-component condition; give the final exception list in groups.
2. **Need chooses the channel, over time (CM2).** P2 as a per-tick statement plus a stream bound through the gate's Lipschitz constant and the need-free contraction of the body read; the residual through transports with the prior-occupancy alternative costed; the held body read as a constrained sensor program; redundancy across stored atoms by conditional coding; the (LD) site's status as a rollout-handler write; arousal under the chosen sensor, jointly with slot 6.
3. **The dyad's stability over every reachable speed (CM4).** The root-locus read over the speed ratio and the window of stabilising rates; the LMI as the sufficient certificate with its tightness stated; M2 with the joint (ϑ, m) covariance; the floor's information under clipping; boundedness via R″ in closed loop; how M4(e)'s zero gain at satiation and CM1's Prop. D join.
4. **Composed reads with exact credit at scale (CM3).** (L) written from exact beam statistics with the transfer form as proposal, and the N it needs as a function of d_eff; P1 for the map from CG beliefs, or with gates read from the CG conditional; CM2's need proposal on piecewise relations; (Cap) conditional on the keying entry.
5. **Perception at one design, in the command's real dimension (CM5).** Calibration (raking) weights or an adaptive partition with its rate in d_u; the look change with the shifted prior mean; Watson's indices in whitened form; D6 as a lower bound; the offset in the mean-field read.
6. **Readouts that hold under the join's settlements (CM6).** K1 per index root with the nested decomposition; attribution along a path on which the gates move; arousal defined on the need-free channel or declared need-modulated; §6.3's commitments restated under the chosen store metric; the envelope's exact shape; the tonic-affect question beside IS-9, placed and not decided.

---

## 12. Sources

- Repository: round CM's 00-brief.md; CM1–CM6 in full; critic-CCL1.md (summary, §2, §8, §9), critic-CCL2.md and critic-CCL3.md (summaries, unity tables); report.md (summary, Report 88, open questions); problem-core-operation.md; brief.md; constraints.md §1 and IS-9.
- Standard results used in re-derivation (prior reading, not re-checked this session): Ville's inequality; the Routh–Hurwitz condition for a quadratic with complex constant term; Lyapunov's theorem for linear systems and diagonal stability (Arrow and McManus 1958, as CM4 states it); the Schur complement; Fisher's identity and the Dirichlet predictive identity; Rahimi and Recht 2007, Claim 1; Fisher information's monotonicity under a Markov kernel; the law of total variance; Kish's effective sample size; calibration weighting (Deville and Särndal 1992) as the repair for CM5 S1; van Erven and Harremoës 2014 for Rényi divergences of Gaussians.
