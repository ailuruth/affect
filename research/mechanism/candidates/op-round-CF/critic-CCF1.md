# Critic CCF1 on round CF: mathematics and internal consistency (CF1–CF6)

Critic CCF1, round CF, 2026-12-14. Angle (00-brief.md): shapes, well-definedness, claimed derivations, theorems and special cases re-derived, every stability statement across ticks, and what is learned versus set.

I am bound by problem-core-operation.md, the round's 00-brief.md (its Critique section sets my duties), brief.md (Goal, Principles), and the summary and Report 81 in report.md. For CF6 I checked every serious objection in critic-CCE1.md against its answer. I decide no operator switch.

**No validation was run.** I ran five short sanity checks of equations (Q1–Q5, §11) in /tmp/claude-0/ccf1/checks.py. No simulation of behaviour, no scripted partner, no benchmark.

---

## 1. Summary verdicts

| | Fatal | Serious | Minor | Holds as claimed (re-derived) |
|---|---|---|---|---|
| **CF1** cone predictive state | 0 | **2**: (S1) Prop. 7(a)'s "infinite gap" and "a size no bank of discrete causes reaches" are false inside the design's own class: with margin α > 1 every model is a finite controlled HMM (a polyhedral cone fits between 𝒦_α and 𝒦; Dharmadhikari–Heller), so the gap is finite but exponential in d (Q2); (S2) the cone constraint is not an LMI in T (T and −T both satisfy the stated quadratic inequality), so the projection that carries Prop. 2 has no guarantee as written | 7 | Prop. 1(a, b, d); Prop. 2(a) (Birkhoff factor θ = 1/α re-derived exactly); Prop. 2(c) as a conditional statement; Prop. 3's result (its proof is wrong, m3; result checked, Q1); Prop. 4; Prop. 5; Prop. 6 (re-derived); the occupation's normalisation; Prop. 8 |
| **CF2** replayed clone map | 0 | **3**: (S1) Prop. 2's descent and the "conjugate M-step" do not hold for the transition actually used (a command logit inside a softmax, a teleport mixture, a digamma plug-in); (S2) Prop. 5 covers one module filter at fixed other factors, but the filter run is mean-field across F modules and the context, and with the small floor margin the joint map is not shown to contract; (S3) the `seek.forecast` place is empty under the design's own emission model: with diagonal noise, his blocks and her body are independent given the nodes, so K = 0 and "off" = "on" in a correct model | 6 | Prop. 1 (count conservation); Prop. 3 for one chain; Prop. 4 (Occam rate); Prop. 5 for one exact module filter; Prop. 6(a, b); Prop. 7(b); the SR form of the act; K1–K5 |
| **CF3** typed Bayesian lens | 0 | **2**: (S1) L4's assumption (iv), that the drawn act is Lipschitz in the belief, is false for draws from a multimodal tilted habit, so the closed-loop contraction is not established for the act run; (S2) L4 is claimed "for every host with mixing chains", including the strongest line D*, but the beam truncation and the joint sweep are not positive linear maps, and Hilbert distance between beams of different support is infinite | 5 | L1(a); L2 (the KL chain rule, re-derived; C3); L3; L4 for a positive kernel with an input-Lipschitz act; L4(iii) and the echo term (C4 re-derived); L5's three properties; L7's count identity |
| **CF4** sheaf consistency filter | 0 | **2**: (S1) Prop. 3(d), "the obstruction is the floor of surprise", is false with §3.3's definitions: ω^bel has no edge term, so a belief held apart by anchors can make ω^bel = 0 while ω^str > 0 (Q3: 0 against 16.7); (S2) B^dir regresses out the Kalman correction from his channels, which removes evidence, not a mediated path, so it is not a direct effect | 6 | Prop. 1(a–c); **Prop. 2 (re-derived step by step; the cleanest stability theorem of the round)**; Prop. 3(a–c, e); Prop. 4; Prop. 5's gradient (K5); the gauge; the special cases |
| **CF5** need-metric learning progress | 0 | **2**: (S1) the unit update adds E[φφᵀ] under the smoothed posterior, the complete-data information, which exceeds the observed information when x is latent (Q4), so ΔΣ, 𝒫 and the lifetime budget are inflated and Φ_k(u) rewards acts that spread her predicted state; (S2) Prop. 9 is not a stability statement for the state: nothing keeps the learned law Θ stable, so x, 𝒥's occupation and 𝒫's integral can diverge | 5 | Prop. 1 (VOI = ½tr(GΔΣ)); Prop. 2 (law of total covariance); Prop. 3; Prop. 5(a–c); Prop. 6(a); Prop. 7(a, b, d); Prop. 8's zero/non-zero structure; K1–K6 |
| **CF6** closed-loop ordered law bank | 0 | **4**: (S1) (J-NDE) conditions on his blocks: in content payloads they are a co-effect, not a mediator, so the "off" score is an evidential score on a post-treatment variable, not Pearl's formula; in law payloads the cause confounds mediator and body, so conditioning is not do; (S2) Prop. G(b) is degenerate: the weighted self-regression has zero expected drift at every habit (Q5), so the satiation habit is never learned by living; (S3) Theorem S(c)'s information ledger fails for the law blocks, whose MNIW update with a latent regressor adds complete-data information (Q4); (S4) Theorem S(d) is derived for each block's predict map, not for the filter run (beam truncation, the sweep across heads, body updates in silence), and its V-jump argument yields L·diam/(c h), not (L/c)·diam | 6 | Prop. A (re-derived, including the clipped-spectrum step); Prop. B(a, b); Prop. C(a); Prop. D; Prop. E(a–d) for TE; Prop. F; the shared-speed precision (Schur form re-derived); the four-branch partition; Theorem S(a), (b), (e) under her model, (g) |

**Fatal: none.** Every serious objection has a repair that keeps its design's core (§§3–8).

**Were the round-CE serious objections repaired in CF6?** Yes, all eight (§8.1). One repair (CCE3 m5's satiation habit) creates a new serious defect (CF6 S2).

**Picks.**
- **Most original: CF5.** Its Prop. 2 shows that learning progress and information gain are the same expected squared belief step in two metrics. In the regret metric the weight against need is derived and the lifetime sum is bounded (Prop. 5(b): ½ log det diverges, ½tr(𝔊ΔΣ) telescopes). I re-derived both. It is the first equation in the line for curiosity at rest, and its serious defects are in the host's update, not in the term.
- **Boldest: CF1.** It drops latent causes, makes her command an index rather than an input to be explained, uses the act's own noise as an instrument (Prop. 6, which I re-derived), and buys a stability factor in closed form from a cone. Its S1 shows that "no latent" is a choice of coordinates rather than of expressivity. That makes the design more useful as a join, not less bold.

---

## 2. Cross-cutting findings (each applies to more than one design)

**X1. Expected complete-data information is not observed information.** CF5 (Λ_k += E[φφᵀ]), CF6's laws (CE3's (U) on the two-slice smoother of z), CF4's learned blocks ("observed Fisher" taken under the smoothed two-slice) and CF2's expected counts all add the information that the regression *would* carry if the latent regressor were seen. By the missing-information principle (Louis 1982; Orchard–Woodbury), observed information = complete-data information − missing information. Q4: for z′ = kz + w with z seen through noise of variance r, the VB increment is 1/q = 2.0 at every r, while the observed Fisher information about k is 1.93 at r = 0.01, 0.36 at r = 1 and 0.0002 at r = 100. "Certainty only earned from the world" therefore fails wherever a regressor is latent. **Repair (one of):** (i) Louis's correction, Λ += E[xxᵀ] − Var_{z|y}[score-equivalent term], closed form for matrix-normal laws; (ii) the conservative increment E[x]E[x]ᵀ, which drops the regressor's posterior covariance; (iii) CF1's route, regressing on observable predictive features only. **CF1 is the only design that avoids X1 by construction.**

**X2. A drawn command is not a Lipschitz function of the belief.** CF3 L4(iv), CF1 Prop. 2(c) (which uses the mean command, not the one emitted) and CF6's small-gain remark all need ‖u(p) − u(p′)‖ ≤ L·d(p, p′). With common noise, a draw from a mixture (a component index, then a Gaussian) jumps when mass moves between components. **Repair:** require total-variation Lipschitzness, TV(p*(p), p*(p′)) ≤ L_TV·d_H(p, p′), which a Gibbs tilt of a smooth habit gives, and use a maximal coupling. Then E d_H(Φ(p), Φ(p′)) ≤ (τ̄ + 2L_T·diam(Y)·L_TV)·d_H(p, p′), a contraction in expectation for the act actually run.

**X3. Stability of a per-block map is not stability of the filter run.** CF2 (mean-field across modules), CF3 (claimed for D*), and CF6 (beam, joint sweep, layered heads) state contractions for parts. A beam truncation is not a positive map: two beams with different supports are at infinite Hilbert distance. A mean-field sweep couples the factors through each other's expected emissions: per-factor contraction τ plus a cross-factor gain L_× contracts jointly only if τ + (F − 1)L_× < 1, and the floor makes τ close to 1. **Repairs:** (i) keep a floor on pruned mass (pruned tuples carried as a uniform residual or teleport) so supports never vanish; (ii) a small-gain bound across factors, or modules with disjoint emission blocks (then the factorial likelihood factorises exactly); (iii) CF4's route, a fixed metric in which every learned map contracts.

**X4. A habit learned from her own draws.** Every design writes the habit from her emitted commands. Without the need tilt, weighted self-regression has zero expected drift: if u ~ π_B(u | f), then E[(u − Bf)fᵀ] = 0 at the current B, for every B (Q5: slope 0.707 against a current 0.7). So the habit's content comes from three places only: its initial or offline prior, the need tilt (CF6's H^{done}, which drifts toward relief; Q5: 0.663), and any output not drawn from p* (the language layer's co-speech, reflexes). This is CF6 S2, and it should be stated in every design that reads him through her habit (CF1 (R), CF2 §5.4, CF6 §3.7).

**X5. The `seek.forecast` place: two designs get it right.** CF1 (Prop. 8) and CF3 (L5) write "off" as an *interventional* analogue: his channels are fed from the habit world and the do(u) rollout is propagated or conditioned on them, never by conditioning a co-effect inside the cost. CF2 (a within-node regression that is zero in its own model), CF4 (regressing out evidence) and CF6 (conditioning on a co-effect) do not give a direct effect. **Repair for all three:** CF1's form, which in linear-Gaussian moment closure is one Kalman conditioning per configuration of the do(u) rollout on his-block values drawn from the habit rollout, with the configuration weights not tilted.

**X6. Four kinds of stability statement, and what each buys.**
- **Birkhoff contraction** in Hilbert's metric (CF1 cone; CF2 and CF3 teleport floor) gives *forgetting of the initial belief*, uniformly over acts for a fixed realised command sequence. Its rate is 1/α (CF1) or tanh(Δ/4) ≈ 1 − 2εβ_min (CF2, CF3). Both are tiny where long memory lives.
- **Kalman ISS from positivity** (CF4 Prop. 2) gives a bounded state for every policy and every learned map, in a fixed metric. It is the only statement of the round that survives learning without assumptions (except X1 for its covariances).
- **Per-block predict contractions plus ISS** (CF6 Theorem S) are broad, but they stop at X3.
- **Curiosity supermartingales** (CF5 Prop. 9(b)) bound a read, not the state.

The line needs a Birkhoff statement for the discrete message (with a floor), a CF4-type statement for the Gaussian parts, and X3's small gain between them.

---

## 3. CF1: the cone predictive state

### 3.1 Strongest form

The state is a normalised point of a learned Lorentz cone, read as predictions of future observable features under a blind reference command law. One tick is A_{o,u}q / σᵀA_{o,u}q with A_{o,u} = Σ_kκ_k(o)T_k(u). This is a weighted automaton over continuous symbols, and read in another order it is softmax attention whose prior over keys is the state's own prediction. Because every T_k(u) maps 𝒦 into 𝒦_α, the filter forgets its start at rate 1/α in Hilbert's metric for every observation and command. The act is linear in q, so it is risk-neutral without being asked. Her command's effects are identified by regressing on the act's own known noise (an R-learner), which closes the strict-K4 back-door. The cut is native: her command is an index, never observed.

### 3.2 Re-derivation audit

- **Prop. 1(a): holds** (algebra). **(b): holds** with equal-norm keys and a shared precision. Note that masked Gaussian kernels use the marginal precision, the inverse of the covariance's sub-block, not the precision's sub-block. **(d): holds.**
- **Prop. 2(a): holds exactly.** For x = (1, av), y = (1, −av): ty − x ∈ 𝒦 iff t ≥ (1 + a)/(1 − a), so Δ = 2 log((1 + a)/(1 − a)), and tanh(Δ/4) = a = 1/α. Antipodal points attain the diameter, because the Hilbert metric on a ball is the Klein model.
- **Prop. 2(c): holds** by the triangle inequality, given (i) and (ii). But see m4 and m6.
- **Prop. 3: the result holds; the proof does not.** "d_H(q(Δ), q*) ≤ E_N[θ^N] d_H" treats d_H(·, q*) as convex along affine combinations, which it is not: on the chord through q*, f(x) = |log((1 + x)(1 − x*)/((1 − x)(1 + x*)))| is concave between 0 and x*. The bound itself follows from the semigroup: exp(λ(T̄ − I)) = (exp((λ/m)(T̄ − I)))^m, each factor maps the cross-section into a ball of radius e^{−λ/m} + (1 − e^{−λ/m})/α, so its Birkhoff factor is at most 1 − (1 − θ)(1 − e^{−λ/m}), and the m-th power tends to e^{−(1−θ)λ}. Q1 checks the bound on 300 random cone maps (worst ratio to the bound 0.97).
- **Prop. 4(a)–(e): hold.** The occupation's normalisation σᵀν_s(u) = σᵀ is re-derived from σᵀL = 0.
- **Prop. 5(b): holds.** Given q_t and independent noise, which component she drew carries no information beyond its causal effect.
- **Prop. 6: holds.** The cross terms vanish because ε_t is independent of h_t and r_t, and the outcome noise has mean zero given (h, u). The estimand is the projection of effect heterogeneity onto q̄ (m6).

### 3.3 Objections and repairs

**S1 (serious). Prop. 7(a)'s separation is false within the design's own class.**
- Every operator maps 𝒦 into 𝒦_α with α > 1. Choose a polyhedral cone P with 𝒦_α ⊆ P ⊆ 𝒦; one exists because 𝒦_α's cross-section is compact inside 𝒦's. Then T_k(u)P ⊆ T_k(u)𝒦 ⊆ 𝒦_α ⊆ P for every k and every vertex command, and σ > 0 on P. P is a polyhedral invariant cone for every operator, so by Dharmadhikari's (1963) and Heller's (1965) characterisation (Heller is cited in CF1's own sources) the process is a finite controlled HMM with as many states as P has extreme rays. In ray coordinates each T_k is a nonnegative matrix, and after rescaling by σ the averaged operator is column-stochastic.
- So "the gap can be infinite" and "a size no bank of discrete causes reaches" are false for every model CF1 can run. Jaeger's undamped clock is outside the class: Prop. 7(a) itself contracts it toward the axis to fit it in.
- What survives is large. A polytope between balls of radius 1/α and 1 needs caps of angular radius arccos(1/α) to cover the sphere. Q2: d = 3, α = 1.01 needs 23 states; d = 256 needs at least 10^{33.8} states at α = 1.5 and 10^{218} at α = 1.01.
- **Repair (a restatement that keeps the point):** "an equivalent HMM exists but needs a number of states exponential in d and growing as α → 1; the cone compresses it into d coordinates." Prop. 7(b)'s ablation stands. Add the converse as a join: **the family's per-head message is CF1's state with the orthant as cone** (Prop. 7(b)). CF1 and the line therefore differ in the cone, not in kind.

**S2 (serious). The cone constraint is not an LMI, so Prop. 2's enforcement has no guarantee as written.**
- §4.4: "TᵀJ_αT − μJ ⪰ 0 … for fixed μ it is a linear matrix inequality in T." It is quadratic in T, and for fixed μ > 0 its solution set is not convex: T and −T both satisfy it, and their average 0 does not. The set of maps from 𝒦 into 𝒦_α *is* convex (a convex cone), but this is not its LMI description. Alternating over μ is a heuristic that can fail to return a feasible point, and then Prop. 2 is lost.
- The feasibility *check* is exact: an eigenvalue test plus Te₀ ∈ int 𝒦_α.
- **Repair (either):**
  - a convex inner approximation that is easy to project onto. Write T = [[a, bᵀ], [c, M]]. Then a − ‖b‖ ≥ α(‖c‖ + ‖M‖₂) implies T𝒦 ⊆ 𝒦_α. It is second-order-cone and semidefinite representable, and with (C-norm) the first row is (1, 0) on T̄;
  - or Hildebrand's exact LMI description of Lorentz-positive maps (Linear Multilinear Algebra 2007; from prior reading), at a lifted size.

  Then check at the vertices of a box enclosing ψ(Y) (m1).

**Minor objections:**
- **m1. Vertex count.** ψ(Y) is the zonotope U_θY. Its vertex count grows like n_a^{d_u − 1}, not 2^{d_u}. Checking the 2^{d_u} vertices of the bounding box of ψ(Y) is sufficient (conservative), and is presumably what is meant. Say so.
- **m2. Projection cadence.** "Every N_p ticks" leaves operators outside the constraint between projections, so Prop. 2 holds only on projected ticks. Run the filter on the last projected copy.
- **m3. Prop. 3's proof** (above). Replace it with the semigroup argument.
- **m4. L_T needs a positivity margin.** d_H(A_{o,ψ}x, A_{o,ψ′}x) is uniformly Lipschitz over o only if σᵀT_k(ψ)x ≥ c > 0 on the cross-section. Otherwise a kernel whose weight is near zero can swing the direction. Add this condition to (C-cone).
- **m5. Prop. 2(c) needs per-unit-time reading.** If operators are near the identity (T = I + hL), then L_T = O(h) and 1 − θ = O(h), and the condition reads: her act may move her predictions no faster than she forgets. With minutes of mood in q, that is very restrictive. Use block cones (F1's repair) with the act Lipschitz only in the fast blocks, and state Prop. 2(c) in a weighted max-metric over blocks. Also, the emitted command is a draw, not the mean command (X2).
- **m6. Prop. 6's estimand, and the projection onto Y.** "Causal whatever else is misspecified" holds for the g part. The command part must be bilinear in ψ and q̄, or the estimate is the best such projection (the R-learner's estimand). Define ε_t after projection onto Y: ε_t = ψ(u_t) − E_{p*}ψ(Proj u).
- **m7. Gaps against masked ticks.** n masked ticks give T̄^n exactly. A gap of the same length gives a Poisson mixture of powers. The same silence has two laws, depending on whether ticks run. Use T̄^{⌊Δ/h⌋} composed with the uniformised remainder, or state the uniformisation as a modelling choice.

### 3.4 Learned versus set

Clean. α is learned with a structural floor; T_y > 0 is correctly structural (Prop. 6's positivity); the kernels, V and U_θ are offline, which is stated (F6). One addition: ω_max (clipping) biases what the coordinates mean, so it is a hyperparameter with a semantic cost, as F3 says.

---

## 4. CF2: the replayed clone map

### 4.1 Strongest form

A factorial HMM over contentless clone nodes, bound to continuous content per inferred context with schema-level pooling. One block E-step plus M-step on one free energy runs forward-only on the new tick and forward–backward on prioritised stored stretches, replacing what each stretch contributed. Replay conserves counts, never double-counts, and moves the present by re-filtering. Clones split by Dirichlet evidence on predecessor-conditioned successor counts. Priority is gain × SR reoccupancy under the need-tilted act distribution.

### 4.2 Re-derivation audit

- **Prop. 1: holds** (pair posteriors sum to L_e − 1 in both modes; K2).
- **Prop. 3: holds for one chain.** The forward chain's pair marginals are consistent (summing ξ_{t+1} over j gives q_t), so q^cur is a valid forward Markov joint, and F(q^cur) − F(p) = KL(q^cur ‖ p). Under mean-field (m1) it becomes a difference of two KLs.
- **Prop. 4: holds** (the BIC rate ½(k − 1)log N and growth ∝ N·I; K1, K1b).
- **Prop. 5: holds for one exact module filter.** Entries are at least εβ_j, so the projective diameter is finite for every u *from the floor alone*: the appeal to Y's compactness and bounded A is unnecessary. But τ_ε ≈ 1 − 2εβ_min, about 1 − 10⁻⁵ at ε = 10⁻³ and S = 256 (m6).
- **Prop. 6(a, b): hold.** **SR form (§5.2): holds.**

### 4.3 Objections and repairs

**S1 (serious). Prop. 2's descent and the "conjugate M-step" do not hold for (T) as written.**
- (T) is (1 − ε)·softmax(ψ_ij + Σ_r u_rA_{r,ij}) + εβ_j with ψ = E log θ (the digamma plug-in). The Dirichlet is conjugate to Categorical(θ_i), not to this law:
  - E_r[log T(i, j; u)] is not linear in log θ;
  - the teleport mixture adds a log-sum;
  - the command logit adds a log-partition in u.
- So the "M-step" does not minimise 𝔉 over r, and Neal–Hinton's monotonicity is not inherited. The Laplace step for A is not a minimisation of 𝔉 either.
- Re-entry (§4.5) replaces Δ_open by forward-filter statistics under the new θ. A forward chain is not the block optimum, so this can raise 𝔉.
- **Repair:** make the teleport a latent indicator, z_t ∈ {structured, teleport}, which restores Dirichlet conjugacy for the structured part. Bound the command's log-partition by a quadratic upper bound (Böhning's or Bouchard's bound for softmax) so that the A-step minimises a bound on 𝔉. Then 𝔉's bound descends monotonically. Exclude re-entry from the descent claim, or run it as a forward–backward on the open stretch.

**S2 (serious). Prop. 5 is not a statement about the filter run.**
- The filter is mean-field across F ≈ 4 modules and the context. Each module's likelihood is exp(E_{others} log 𝒩), which differs between two copies whose other factors differ. So two copies are not related by one diagonal isometry, and a cross-factor gain enters (X3).
- With τ_ε ≈ 1 − 10⁻⁵, any coupling breaks the joint small gain. The design says "a joint statement … is not shown". The round asked for exactly that statement.
- **Repair:** (i) carry the context as an exact outer mixture (C copies of the module filters; the cost is ×C, or ×2 on the top-2 contexts as §12 already does), and give modules disjoint emission coordinate blocks. Then the likelihood factorises exactly and Prop. 5 holds per factor with no coupling. Or (ii) bound the cross gain by ‖μ‖²/σ² and require τ_ε + (F − 1)L_× < 1.

**S3 (serious). The `seek.forecast` place is empty under the design's own model.**
- (E) has diagonal noise σ², so given (nodes, context) her body and his blocks are independent. The within-node regression K of b on h is then zero in a correctly specified model, and "off" = "on". If K ≠ 0 is learned, it measures misspecification of (E), not a path through him: in (E) his blocks are emissions of nodes, not causes of her body.
- **Repair (X5):** CF1's interventional form on the map. In the act's horizon, draw his blocks from the habit occupancy, condition the do(u) node occupancy on them with the emission (E) (a reweighting of ν per node), and read the body cost.

**Minor objections:**
- **m1. Gain under mean-field.** G_e = F(q^cur) − F(q^sm) = KL(q^cur ‖ p) − KL(q^sm ‖ p) when q^sm is the mean-field optimum, not the exact posterior. It is still ≥ 0, being a descent, but it is not the KL displayed.
- **m2. Count form against observed information (X1).** Each ambiguous transition adds 1 to the row totals, spread across rows. Count conservation holds, but the Dirichlet concentration grows on complete-data counts. Say "certainty in count form" means that, and note that replay cannot correct it.
- **m3. Command effects are confounded under misspecification.** A is estimated by EM given latent nodes. If the node is not the full state, anything that drives both her act and the next node biases A, and strict K4 leaves his face as a back-door (§10). **Repair:** CF1's residual instrument. The act's noise is known exactly, so regress the pair statistics on ε_t ⊗ q_t.
- **m4. "A belief-driven act cannot keep a wrong belief alive against the data"** overstates Prop. 5. It is filter stability along the realised sequence, not consistency of the belief with the truth, and not a closed-loop statement (two copies acting differently).
- **m5. Prop. 7(a) for continuous content.** "n_x clones per content cluster" needs the content to be clustered. With Gaussian additive emission over modules, the exactness statement holds for a discrete content alphabet. Restate it for that case.
- **m6. Quantify ε.** Prop. 5's rate is 1 − 2εβ_min to first order. With ε a structural choice, give the forgetting time 1/(2εβ_min) in ticks beside it.

### 4.4 Learned versus set

Clear. ε is correctly structural and argued. ρ (structure against content in the priority) is a hyperparameter that changes behaviour (which stretches she replays), so it is a place to surface. κ_s, α_0 and α_c are complexity priors, as stated.

---

## 5. CF3: the typed Bayesian lens

### 5.1 Strongest form

The strongest line written as a diagram of parametrised stateful Bayesian lenses closed by a delayed trace. One tick is four passes: predict, composite inversion, parameter, and act by surgery. Three masks per endpoint (β condition, γ learn, φ propagate) make the cut, K4, the lived-only command path and `seek.forecast` one bit each. The per-consumer rule lets her own output be cut in her boxes and be evidence in her model of his read of her. L4 gives a small-gain contraction across ticks and identifies the echo as a loop gain that grows with learning.

### 5.2 Re-derivation audit

- **L1(a): holds** (Smithe Thm. 3.14), with the stated caveat that boxes sharing an observation are inverted jointly.
- **L2: holds.** With c†(x₁ | x₂) = π(x₁)c(x₂ | x₁)/(cπ)(x₂), the joint free energy splits into box d's free energy at its local prior and E_{q₂}KL(q₁ ‖ c†). This is the KL chain rule (m1).
- **L3: holds** (u is a function of history and independent noise).
- **L4: (ii) holds**: Δ ≤ 2 log(1 + (1 − ε)/(εβ_min)), and 1 − τ̄ ≈ 2εβ_min to first order. **(iii) holds**: the ratio of (qT(u))_j to (qT(u′))_j lies within e^{±δ}. **The echo term holds**: the oscillation is λ_y|u − u′|·max|m_j − m_k|, as C4 checks. **(iv) fails** (S1).
- **L5's three properties hold.** **L7's identity holds**: Σ_j r̃ = Σ_j r = 1.

### 5.3 Objections and repairs

**S1 (serious). L4(iv) is false for the act run.**
- "u(p) is a measurable function of (p, ξ)… this holds for (A)… the Gibbs tilt of a smooth habit is smooth in its weights." Smoothness of the *density* does not make the *draw* Lipschitz under common noise. Sampling a mixture by component index and then a Gaussian jumps when a quantile crosses between components. So L_a = ∞ for the emitted command, and the claimed contraction of the closed loop is not established.
- **Repair (X2):** TV-Lipschitzness of p* (which the Gibbs tilt does give) and a maximal coupling. That yields contraction in expectation: E d_H ≤ (τ̄ + 2L_T·diam ψ(Y)·L_TV)·d_H. The echo statement carries over the same way.

**S2 (serious). L4 does not cover the hosts it claims.**
- §5.4 ends: "L4 holds for every host with mixing chains, not for one design", and §4 places D* (CE1's beam) inside the lens. But CE1's backward map keeps the top-B joint tuples. Two beliefs whose beams differ in support are at d_H = ∞, and a truncation is not Lipschitz in d_H. The joint sweep across heads also couples factors (X3).
- **Repair:** state L4 for a beam with a floor (the pruned mass carried as a teleport residual over the remainder, so the backward map stays a positive kernel). Alternatively state ISS in total variation, with the per-tick pruned mass as an input. Restate "every host" as "every host whose backward maps are positive kernels".

**Minor objections:**
- **m1. L2 is the standard chain rule.** It glues the *KL* free energies along a composite. Smithe's Rem. 4.17 concerns general fitness functions that depend on the residual, so L2 settles only the KL case, which Tull, Kleiner and Smithe already treat as compositional. Narrow the claim.
- **m2. L1(b): a tempered likelihood is Bayes for "some model"** only if ∫ℓ(o | s)^β do does not depend on s. That is true for Gaussian likelihoods with a state-dependent mean, and false in general. Otherwise it is a generalised (Gibbs) posterior. Say so.
- **m3. L6's map Ψ has no fixed domain.** The level-k belief is a belief over beliefs, so its space grows with k. L4's constant concerns ticks, not levels. **Repair:** represent each level by one belief vector in the box's state space (the mean-field tower). Then the tower at tick t is block lower-triangular (level k + 1 at t reads level k at t − 1), and the contraction is L4's applied to the stacked state.
- **m4. L5's φ = 0 is an edge intervention** (the U → M edge fed by an independent habit draw): a path-specific effect. It is not VanderWeele, Vansteelandt and Robins's randomised mediator draw. It is well defined and computable in her model (X5), so only the label needs changing.
- **m5. L7's correction Σ(r̃ − r)·stat** is exact only for statistics linear in responsibilities, and only if the stored local priors are recomputed under the current θ. That is CF2's block-cut issue; cite it.

### 5.4 Learned versus set

Clean. Masks as typing derived by rules (R1–R4) are not hand-set tables. Which boxes are inverted jointly is correctly called structural. κ_o learned from 0 is right.

---

## 6. CF4: the sheaf consistency filter

### 6.1 Strongest form

A Kalman filter over a Gaussian 0-cochain of a learned cellular sheaf on a grown complex of contexts. The drift −(L_F + D + Γ) has a symmetric part that is positive definite for every learned map, so the closed loop is input-to-state stable for any policy and any learned blocks. The obstruction to gluing the present is a relative-cohomology class with a co-closed stress on relations. Map learning is Hansen–Ghrist's flow plus a negative phase that stops "learning to lie". Holding equals conditioning in a reversible sheaf, which derives why her output must be a one-way source.

### 6.2 Re-derivation audit

- **Prop. 1: holds.** (b) the log-norm of −(S + Γ) is −λ_min(S). (c) Σ⁻ − Σ_∞ = A(Σ − Σ_∞)Aᵀ, from W = Σ_∞ − AΣ_∞Aᵀ (exact discretisation).
- **Prop. 2: holds**, re-derived step by step:
  - step 2: Λ⁻Σ⁺Λ⁻ ⪯ Λ⁻ because Σ⁺ ⪯ (Λ⁻)⁻¹, and ‖Σ⁺^{1/2}HᵀR^{−1/2}‖ ≤ 1;
  - step 3: A⁻¹WA⁻ᵀ ⪰ λ_W(AᵀA)⁻¹ ⪰ λ_W I, so AᵀΛ⁻A ⪯ (1 + λ_W/σ̄)⁻¹Λ⁺;
  - the result holds for state-dependent gates, because the bound holds for any H_t sequence.

  This is the strongest stability theorem of the round: uniform over policies and learned maps, in a fixed metric. (m1, m2 are small.)
- **Prop. 3(a–c, e): hold** (Schur form; force balance; Hodge split). **(d) fails** (S1).
- **Prop. 4: holds** (the stationary conditional of an OU process with a clamped block).
- **Prop. 5: the gradient holds** (K5 re-derived).

### 6.3 Objections and repairs

**S1 (serious). Prop. 3(d), "the floor of surprise", is false with §3.3's definitions.**
- §3.3 defines ω^bel = min_x[½‖x − μ⁻‖²_{Λ⁻} + ½Σ_k‖δ_{h_k}‖²], which has no edge term. That is the Kalman innovation energy. ω^str = min_x[channels + edges]. Prop. 3(d) then writes ω^bel with "struct energy" (edges included) plus the belief term, which is a different quantity.
- Counterexample (Q3): two scalar cells, one edge demanding x₁ = x₂ (Λ_e = 10), precise channels o = (1, −1) (R = 0.01), and a belief μ⁻ = (1, −1) held apart by anchors. Then ω^bel = 0 and ω^str = 16.7.
- The ordering holds only if Λ⁻ ⪰ L_F *and* the edge energy at the belief minimiser is below the belief term. Neither is guaranteed: Γ ≠ 0 shifts Σ_∞ off S⁻¹, the doubt term widens Σ⁻, and anchors can hold a belief against relations.
- **Repair (either):**
  - report the two energies without ordering, and add the read that *is* a floor of both: ω^chan = min_x ½Σ_k‖δ_{h_k}‖². Then ω^bel ≥ ω^chan, ω^str ≥ ω^chan, and ω^str − ω^chan is the relational obstruction;
  - or define the obstruction against the full stationary model (edges plus anchors at their prior), and state the floor only when the belief is at its stationary law.

  Prop. 3(a–c, e) are unaffected, and so is the growth rule (§3.5).

**S2 (serious). B^dir is not a direct effect.**
- The Kalman correction from his channels is evidence about the cells, including cells her command moved directly. Regressing the increment *minus* that correction on u removes information, not a mediated path. In (D1) his channels are emissions of cells, so there is no u → his response → her body path to remove. The estimate is biased toward zero on every direct path that his channels happen to observe.
- **Repair (X5):** in the act's linear-Gaussian rollout, draw his channel predictions from the habit rollout and condition the do(u) rollout's cells on them (one Kalman step per horizon node, closed form). Learn one B.

**Minor objections:**
- **m1. Prop. 2 step 1** states Σ⁻ ⪯ e^{−2hd_min}Σ⁺ + λ̄_WI as a matrix inequality. AΣAᵀ ⪯ e^{−2hd}Σ is false in general; the scalar bound λ_max(Σ⁻) ≤ e^{−2hd}λ_max(Σ⁺) + λ̄_W is what the proof needs and holds. Σ_dbt must be bounded and added to λ̄_W.
- **m2. Prop. 2 is boundedness, not forgetting.** With gates that read μ⁻, two copies have different H_t, so no incremental (two-copy) statement follows. That is acceptable (one attractor per gate pattern), but say it.
- **m3. Learned blocks' "observed Fisher information"** taken under the smoothed two-slice is complete-data information (X1). Apply the Louis correction or the conservative E[x]E[x]ᵀ.
- **m4. "The antisymmetric part of the lag-h cross-covariance is −2hΓ"** holds only in whitened coordinates (S ≈ I). In general it is −h(ΓΣ_∞ + Σ_∞Γᵀ) to first order, with Σ_∞ ≠ S⁻¹ under circulation.
- **m5. The birth score uses ω^str** (beliefless). A Bayes factor for the recent presentations needs the predictive energy, the belief included.
- **m6. D ⪰ d_min I** must be a parametrisation (D = d_minI + LLᵀ), not a hope of learning. §8 says this implicitly; make it explicit, because Prop. 2 rests on it.

### 6.4 Learned versus set

Exemplary on d_min: a structural floor whose value sets the longest memory and the ISS rate, with the trade-off stated. The frozen query map is the shared seam (§13.2), stated.

---

## 7. CF5: need-metric learning progress

### 7.1 Strongest form

The act's score is the expected need cost minus the expected squared step of her own learning, measured in the regret Hessian of her future acts and discounted by persistence. Both come from one objective, so the weight is 1. The term satiates, its lifetime sum is bounded by her initial decision-relevant ignorance (where information gain diverges), noise is excluded by a held-out calibration, and a developmental order follows: first what her outputs do, then the laws she has leverage over.

### 7.2 Re-derivation audit

- **Prop. 1: holds** under its three stated assumptions (quadratic regret ½tr(JᵀHJΣ); K1).
- **Prop. 2: holds** (Cov = E Cov + Cov E; ΔM is a martingale increment).
- **Prop. 3: holds.** (U) adds precision, (P) is a convex combination toward Σ⁰, c ≤ 1 and 𝔊 ⪰ 0.
- **Prop. 5(a): holds** (telescoping). **(b): holds** (½ log det). **(c): holds**: dV/dt = Σc_kλ_k tr(𝔊_k(Σ⁰_k − Σ_k)) from dΣ/dt = 2λ(Σ⁰ − Σ).
- **Prop. 6(a): holds** (K5). **Prop. 8: holds.** At J̄ = 0 the non-command sensitivities vanish and the command ones are proportional to the anticipated deficit.

### 7.3 Objections and repairs

**S1 (serious). The unit update over-certifies, and 𝒫 rewards spreading her own state.**
- (U) adds E[φ_kφ_kᵀ] under the two-slice posterior of a latent x, which is complete-data information (X1; Q4).
- Consequences:
  - ΔΣ_k, π̂_k, 𝒫 and the lifetime budget are inflated where x is poorly observed;
  - Φ_k(u) = n_c E_{ν(u)}[φφᵀ] includes the predicted *state* covariance, so acts that make her future state more uncertain claim more information about Θ. That is the opposite of Prop. 7(c)'s intent. The calibration c_k catches part of it, slowly and per unit.
- **Repair:**
  - update with observed information (Louis), or conservatively with E[φ]E[φ]ᵀ;
  - in Φ_k(u), use the second moment of the *future filtered mean* of the regressor, Cov_pred(φ) − E[Cov_filter(φ)] + mean², which is the preposterior information.

**S2 (serious). Prop. 9 gives no stability of the state.**
- Θ is learned by RLS with no constraint, so the mean law Θφ can be expansive. Then μ diverges between observations, and the occupation integrals in 𝒥 (rate s) and 𝒫 (rate ρ) diverge when the growth rate exceeds the discount.
- Prop. 9(a)–(d) bound a read (curiosity) and the act's tilt, not x.
- **Repair:** parametrise the state block of Θ as a contraction (CF4's −(S + Γ) with S ⪰ d_minI, or CF6's margin (M) applied to the command-dependent columns). Then CF4's Prop. 2 gives ISS of the filter, uniform over acts, and 𝒫's bound adds to the input as Prop. 9(c) intends.

**Minor objections:**
- **m1. Prop. 4's "iff" is only "if".** 𝒫 can be constant in u while units vary in opposite directions.
- **m2. The weight-1 derivation mixes two policies.** 𝒥 scores a held command followed by habit (CE6's occupation). 𝒫 values information through future *re-optimised* acts (assumption (ii)). They are one objective only under the receding-horizon reading. State that, and note that H_τ includes Σ_a⁻¹, so the "need metric" is the metric of the habit-regularised objective.
- **m3. "The bound does not grow with how strongly she can act"** (after Prop. 3): 𝔊 depends on leverage through H and J. Asymptotically it saturates, because (∂g/∂Θ)ᵀH⁻¹(∂g/∂Θ) ≤ (∂r/∂Θ)ᵀΩ̄(∂r/∂Θ) when leverage dominates. Say that, instead of "does not grow".
- **m4. Prop. 10(a)** compares predictive log-likelihoods with one unit swapped under block-diagonal units. The per-unit improvements are not additive across units. State the slope-1 claim per unit with the others frozen.
- **m5. Projection onto Y** changes p*'s density, which matters where (A)'s draws are used as regressors with known distribution. Use a truncated draw.

### 7.4 Learned versus set

Clean and well argued (no curiosity weight; c clipped at 1 as structural; Λ⁰ as what bounds lifetime curiosity). The unit grouping is structural and changes behaviour (what she can choose to learn), so it is a place to surface.

---

## 8. CF6: the closed-loop ordered law bank

### 8.1 Were the round-CE serious objections repaired?

| CCE1 objection | CF6's answer | Verdict |
|---|---|---|
| CE1 S1 (stay branch counts unaddressed exposure twice) | stay likelihood exp(−ΣKp_j[(1 − φ_j)ε^w + φ_jε^o_j]m_j); four branches | **Repaired.** The branches sum to 1 for every (K, p, φ, η) (re-derived) |
| CE1 S2 (η = 1 over tuples) | (J) everywhere | **Repaired** |
| CE1 S3 (clipped spectrum fails under a random clock) | (P-cons) | **Repaired.** Prop. A(a) re-derived (cross terms vanish; X ⪯ X₊). (b): λ↑_k(F̄XF̄ᵀ) ≥ min(0, λ↑_k(X)), because F̄X₋F̄ᵀ's nonzero spectrum is dominated by X₋'s, and D₊ only raises it |
| CE2 S1 (shared-speed precision) | P_w += Σλ_j²I_jP_j/(P_j + I_j) | **Repaired.** Re-derived: the information about w from y = r + λw + noise, with r marginalised, is λ²IP/(P + I) |
| CE2 S2 (learned maps reach off-time) | innate off-step quantities and a complete list | **Repaired**, with one wording slip (m4) |
| CE3 S1 (world/opportunity split over-certified) | CE1's rows | **Repaired** |
| CE3 S2 ("cannot represent order") | restated as "held at frozen context" | **Repaired** |
| CE6 S1 ((Act-3) linearises the mean) | exact H and g, Gauss–Newton with backtracking | **Repaired** |
| CCE3's command route through key resemblance | (L1⁺), centred η, keys written with 𝒱_u masked | **Closed** (Prop. C(c)) |
| CCE3 m5 (self-read through the need-shaped habit) | satiation habit H^{sat} | **Answered, but S2 below** |

### 8.2 Strongest form

The line as one operation: additive factorial heads of causes, each carrying a content contribution and an MNIW law; per-head chains with Gamma × Dirichlet × Beta rows and a lived, centred log-linear command modulation; CE2's clock with an innate off-step list; an update on world-caused coordinates only, with a state-free appraisal channel; and an act drawn from a satiation habit tilted by an expected quadratic need cost under a held intervention. Theorem S gives seven senses of closed-loop stability, among them a common-metric margin (M) that makes "uniform in u" enforceable, and an efficacy hull ℛ that is a point at birth.

### 8.3 Re-derivation audit (beyond §8.1)

- **Prop. B(b): holds** (the totals cancel; the η terms enter as log-rate differences).
- **Prop. C(a): holds.** **Prop. D: holds.** p(A_t | x, D_t) varies with x only through his words, and R_A absorbs her words' part.
- **Prop. E(a–d) for TE: holds.**
- **Prop. F: holds.** ‖K̄(ψ)‖_P ≤ ‖K̄₀‖_P + Σ|ψ_i − ψ̄_i|‖K̄_i‖_P ≤ 1 − ε₁, and C3b's counterexample is right that per-command stability is not enough.
- **Theorem S(a): holds per block's predict.** **(b): holds.** **(e): holds under her model's measure** (m5). **(g): holds** as imported.

### 8.4 Objections and repairs

**S1 (serious). (J-NDE) conditions on a co-effect; it is not Pearl's mediation formula.**
- ω^off_κ ∝ ω_κ(u)·𝒩(μ^hab_M; m_{κ,M}(u), ·) reweights configurations by how habitual his blocks would be under them, and β^{|M} conditions the body on M.
- **Content payload.** His blocks and her body are co-effects of the cause κ, and M does not cause b. So there is no mediated path, and the natural direct effect equals the total effect. The formula instead conditions on a post-treatment co-effect. After renormalisation, an act can score *better* because conditioning on "he stays habitual" makes relieving configurations more probable under do(u) than they are. That is a conditioning (evidential) score inside the act, the move the whole line exists to exclude.
- **Law payload.** κ is affected by u and drives both M and b, a treatment-induced confounder of the mediator–outcome relation. So E[c | do(u), M] ≠ E[c | do(u), do(M)], and the natural direct effect is not identified without cross-world assumptions (the recanting-witness case). §5.5 of CF3 says the same about functional models.
- **Repair (X5):** the interventional analogue by edge intervention in the rollout. Keep ω_κ(u) untilted. In the moment closure, replace his rows' contribution to her body rows by their habit-rollout moments (do on the M → b edge), and propagate. In content payloads, state that NDE = TE. If the operator wants "off" to mean "do not value moving causes that show on his channels", that is a different estimand: a restriction of the act's support to configurations whose his-part loading is zero. It is well typed (his blocks are a typed channel) and should be offered as such, not as mediation.

**S2 (serious). Prop. G(b): the satiation habit is never learned by living.**
- With u ~ p*_t and weight Z_te^{𝒥_t(u)}, the weighted regression's expected normal equation is E_{π^{sat}}[(u − Bf)fᵀ] = 0 at the current B. That holds for *every* current B (X4; Q5: 0.707 against 0.7). The design's own sentence, "its fixed point is unmoved by need", is true because every point is a fixed point.
- H^{sat} is therefore a martingale: its initial or offline prior plus sampling noise with a shrinking step. The self-read (§3.7) and the act's prior then use a repertoire that living never shaped, which works against "reading him through her own body as learned".
- **Repair:** say where the satiation habit's content comes from. Candidates: (i) the innate and offline prior, stated as such; (ii) emitted outputs not drawn from p* (language-layer co-speech prosody and face, reflexes), written at weight 1; (iii) a tempered weight (Z_te^{𝒥_t})^{1−κ_h}, so that a fraction κ_h of need-shaped behaviour enters the repertoire. That fraction is a place beside CCE3 m5's question, not a value to set here.

**S3 (serious). Theorem S(c), the information ledger, fails for the law blocks.**
- "Each item's increment is r_hj times the observation's Fisher information" holds for contributions observed directly. The MNIW law update regresses z′ on x = [z; 1] ⊗ [1; ψ − ψ̄] with z latent and adds E[xxᵀ] at weight w. That is complete-data information (X1). Q4 shows it can exceed the observed information by orders of magnitude when z is poorly seen.
- So "no direction becomes more certain except through world information" is false for laws, the part of the state where "certainty only earned" matters most.
- **Repair:** the Louis correction, or the conservative E[x]E[x]ᵀ increment. Either keeps CE3's exact semigroup between refreshes. Theorem S(e)'s Lai–Wei appeal (m5) needs the same fix.

**S4 (serious). Theorem S(d) is not derived for the filter run, and its bound is mis-derived.**
- (a) states predict contractions per block. (d) concludes for the whole state S, including:
  - **the beam:** a truncation, at infinite Hilbert distance across supports (X3);
  - **the joint sweep across heads:** coupled through shared content (X3);
  - **in silence, her body's updates:** a Bayes update of the chain message is not a contraction in TV or L²(π).
- The V-jump argument, V_{u′} ≤ V_u + L‖u′ − u‖ with a decrease factor 1 − ch, gives limsup V ≤ L·diam/(c h) when the command can change each tick. It also mixes V (a squared distance or KL) with dist.
- **Repair (the conclusion survives with the right argument):**
  - (i) use (a)'s contraction in one metric and the fact that one tick's predict moves the state by at most h·L_f‖u − u′‖. Then dist(S_t, S^∞(u₀)) ≤ (L_f/c)·sup‖u − u₀‖, which is the claimed (L/c)·diam with L the vector-field constant;
  - (ii) the message in Hilbert's metric with a beam floor (Birkhoff over predict, isometry over update), which covers body updates;
  - (iii) a small gain across heads.

  The hull ℛ being a point at birth survives: L_f = 0 when no lived path exists.

**Minor objections:**
- **m1. Prop. G's weight needs exact draws from p*.** The act is computed by Gauss–Newton and then projected onto Y, so the draw comes from an approximation q̃, and the right weight is π^{sat}/q̃, not Z e^{𝒥}. **Repair:** rejection sampling from π^{sat}, accepting with probability e^{−(𝒥(u) − inf 𝒥)}. It is exact because 0 ≤ 𝒥 ≤ C̄, and its acceptance rate is at least e^{−C̄}. Then Z e^{𝒥} is exact.
- **m2. The weight's variance** grows like e^{2C̄}. Under large deficits the effective sample size of H^{sat} collapses to near-satiation ticks (C2's w spans 0.34 to 62).
- **m3. "One metric for every command" for rows:** L²(π(u)) changes with u. Use total variation (Doeblin, as stated) or Hilbert's metric. Also, P in (M) solves a Lyapunov equation at the learned habit operator, so the metric moves with learning. Fix P per refresh epoch, or adopt CF4's fixed-norm parametrisation.
- **m4. §3.6:** "nothing trained on ticks … reaches off-time" contradicts the list's first item, the unit's tested rate R_jk, which is learned on ticks. Reword it as "no learned *time map*".
- **m5. Theorem S(e)'s Doob convergence** holds under her model's prior-predictive measure, not under the world. Lai–Wei needs observed regressors, and z is latent (S3).
- **m6. The dyad small gain** needs γ_her as a Lipschitz map from observations to commands, but the command is a draw (X2). Use the TV form.

### 8.5 Learned versus set

Careful, and the paces (λ_u, the off-step renewal atom) are surfaced as asked. Two additions:
- (M)'s ε₀ and ε₁ cap her command's efficacy over a law (§10.3). ε₀ is said to be set by the law's own stability, but ε₁ is a structural floor that changes behaviour, so surface it beside λ_u.
- The choice of H^{sat} over H^{done} for the self-read is a structural choice with S2's consequence, and should be listed as one.

### 8.6 CE5 as the alternative form

The map in §5 is consistent: one Bernoulli per head with modes pinned to items, the remainder as untracked mass. "Theorem S in the alternative form" is CE5's Φ̃_u with the commanded reference. That needs CE5's log-Sobolev constant, as stated. The join (CE5's Bernoullis carrying per-head rows) is the most general state, as said, and is not written.

---

## 9. How the designs relate (concrete maps)

1. **CF6's per-head message ⊂ CF1** with the orthant as cone (CF1 Prop. 7(b)). **CF1 ⊂ finite controlled HMMs** at an exponential state count (CF1 S1). The two differ by the cone: a simplicial cone gives explicit causes, a Lorentz cone a compressed predictive state. **Join:** CF1 as the observation and order layer of CF6, items as CF1's kernels and the chain as T (CF1 F5). **Adopt from CF1 everywhere:** the residual instrument (Prop. 6) for every command-effect estimate (CF2 A, CF4 B, CF5 command units, CF6 η and the command columns). It closes the strict-K4 back-door that CF2, CF4 and CF6 each leave open.
2. **CF2's awake filter is a CF6 head** whose items are contentless clones with per-context bindings. **CF2's replay attaches to any conjugate member** (CF6, CF5, CF4), with replace-not-add and X1's correction. **CF3's L7 is CF2's replay** without clones and without priority.
3. **CF3 is the grammar of all of them.** D* = CF6; CF2's block E-step is CF3's backward pass over the delayed trace; CF4's update is a Gaussian box; L4 is CF2's Prop. 5 plus an input-gain term. Its per-consumer typing is the one thing no other design can express.
4. **CF4 without edges and with one-hot gates is CE1's items without a chain;** CF4 with CF6's chain on its gates is a Gaussian sum of sheaves (CF4 §6.2), with Prop. 2 per component. **CF4's Prop. 2 is the template** for the Gaussian half of CF6's Theorem S.
5. **CF5's 𝒫 is one term on any conjugate posterior:** CF6's η and command columns (exactly the term CF6 §3.8 declines), CF1's command block (information Σεεᵀ ⊗ q̄q̄ᵀ, CF1 §9), CF4's B. With X1's correction it joins cleanly. CF5 S2's repair is CF4's or CF6's margin.
6. **`seek.forecast`:** CF1's Prop. 8 and CF3's L5 are the correct forms (interventional), and they agree. CF2, CF4 and CF6 should adopt them (X5).

---

## 10. Strongest operations, and slots for round CG (deepening)

**Strongest operation: CF6, with the repairs here,** as the host. It is the only design that holds additive causes, order with dwell, per-cause laws, a shared clock and a causal act at once, and every round-CE defect is closed. **The strongest stability result of the round is CF4's Prop. 2.** **The strongest single new device is CF1's residual instrument; the strongest new term is CF5's 𝒫.**

| Slot | Kind | Content | Must derive |
|---|---|---|---|
| **CG1** | deepen | **CF6 closed, mathematically.** Theorem S for the filter actually run: the message in Hilbert's metric with a beam floor, the Gaussian parts in CF4's Kalman-norm form, a small gain across heads; the drawn act via X2; X1's observed-information updates for laws; the interventional `seek.forecast` (X5); the satiation habit's sources named (CF6 S2) | one ISS/contraction statement for the run state, uniform over acts and learned maps, with the rate written per unit time |
| **CG2** | join | **CF6 + CF5:** need-metric progress on η, command columns and laws, with preposterior Φ (CF5 S1), Louis-corrected information, and CF6's margin as the state's stability | the lifetime budget under the line's rows and clock; that curiosity's added gain keeps CG1's ISS; the developmental order (CF5 Prop. 8) on the line |
| **CG3** | join | **CF6 + CF2:** clone-structured, contentless order nodes as CF6's rows, with per-context bindings carrying CE3 laws; replay with replace-not-add on CF6's conjugate statistics; a monotone bound (CF2 S1's repair) for the command-modulated transition | replay's descent on a bound; count and information conservation with X1; Prop. 8's one-shot transfer on the line |
| **CG4** | join | **CF6 + CF1's instrument and cone:** command-effect estimation by the act's own noise on every route; CF1 as the observation layer (items as kernels) with block cones | identification of η and the law columns under strict K4 and any misspecification of the rest; what the cone adds over the orthant at fixed cost (CF1 S1's exponential gap) |
| **CG5** | deepen | **CF4 with CF6's chain on its gates** (a Gaussian sum of sheaves), Prop. 3 repaired (ω^chan as the floor), the interventional `seek.forecast` | Prop. 2 for the mixture with the beam floor; the obstruction read under mixtures; growth by obstruction with predictive Bayes factors |
| **CG6** | deepen | **CF3 as the typed form of CG1**, with mutual reading at depth 2: the stacked tower (CF3 m3), the TV-coupled L4 (CF3 S1), per-consumer typing of her output in his model of her | contraction of the stacked tower; the dyad's loop gain as a read; that the per-consumer rule keeps the echo out at every depth |

Nothing here decides a switch. Two paces are surfaced, not decided: (M)'s ε₁ (how much her command may change a law's dynamics) and the satiation-habit fraction κ_h (CF6 S2's repair (iii)).

---

## 11. Checks (/tmp/claude-0/ccf1/checks.py; equations only)

| Check | What | Result |
|---|---|---|
| Q1 | CF1 Prop. 3 bound d_H(e^{λ(T̄−I)}x, q*) ≤ e^{−(1−θ)λ}d_H(x, q*) on 300 random Lorentz-cone maps (bisection Hilbert metric) | worst ratio to the bound 0.975: the result holds (by the semigroup argument, not the one given) |
| Q2 | CF1 S1: states needed for a polytope between radii 1/α and 1 (cap covering) | d = 3: 23 at α = 1.01, 4 at α = 1.5; d = 256: ≥ 10^{33.8} at α = 1.5, ≥ 10^{218} at α = 1.01 |
| Q3 | CF4 S1 counterexample | ω^bel = 0.000, ω^str = 16.667 |
| Q4 | X1: observed Fisher information about k against the VB increment, z latent with noise r | r = 0.01: 1.93 vs 2.00; r = 1: 0.36 vs 2.00; r = 10: 0.0135 vs 2.00; r = 100: 0.0002 vs 2.00 |
| Q5 | X4 / CF6 S2: weighted self-regression slope under u ~ p* (exact rejection draws) | H^{sat}: 0.707 against a current 0.7 (no drift); H^{done}: 0.663 (drifts with need) |

**Re-read, not re-run:** CF1 K1–K5; CF2 K1–K5d; CF3 C1–C4; CF4 K1–K6; CF5 K1–K6; CF6 C1–C3b.

**Sources.** All as cited by the designers. From prior reading, not re-checked this round: Dharmadhikari 1963 and Heller 1965 (polyhedral invariant cones characterise functions of finite Markov chains); Hildebrand 2007 (LMI description of Lorentz-positive maps); Louis 1982 and Orchard and Woodbury 1972 (the missing-information principle); Böhning 1992 and Bouchard 2007 (quadratic bounds on the log-sum-exp); Birkhoff 1957 and Bushell 1973; Pearl 2001; VanderWeele, Vansteelandt and Robins 2014 (interventional analogues, recanting witness); Jiang and Wang 2001 (ISS).
