# Critic CCDK1, round DK: mathematics and internal consistency, with originality and expressivity

Critic CCDK1, round DK (a deepening round at half pace), 2026-12-15. My angle (00-brief.md, Critique):
- **(a) Mathematics and internal consistency:** shapes, well-definedness, claimed derivations and special cases re-derived, stability, and what is learned versus set.
- **(b) Originality against prior work read in the original:** what is new, and expressivity against attention, SSMs, memories and each field's own standard operations.

## Summary table

| Design | Serious | Minor | Fatal |
|---|---|---|---|
| DK1 one stratified test across versions, reads that drive nothing | 2 | 7 | no |
| DK2 units from an innate body, word-blind latches, an epoch Doob law | 3 | 7 | no |

**Most original: DK2.**
- **The finding of §4.1:** no word term inside the task layer can be confined to 𝒲. A target offset in a unit's own coordinates leaves 𝒲 obliquely through P_gᵀ, and the blend's equilibrium shift moves it out again unless 𝒲 is S-invariant. So the render is the only place where a word route is confined by definition. This is a real structural fact, and it removes a whole family of half-repairs.
- **DOOB-E** makes the line's identity exact on a schedule a controller can actually run: block re-planning with a terminal cost. A one-line extension (minor m4 below) recovers the full-horizon law exactly.
- **The admissibility rule for innate couplings** ("the body fixes the output"). It is the first statement in the line that separates a reflex from a display table by a property of the map, not by a list.
- **What is not new, and should be credited:**
  - STAB″(iii) is the Corach–Porta–Recht inequality.
  - The per-activation cost log(1 + r) is the Thompson-metric distance between K₀ and K₀ + K_g.
  - Prop. BK is the classical ancillarity of a sampling rule in adaptive designs.

  Applying them to non-commuting second-order blends and to a tilted act is new (m6).

**Boldest: DK2.** It lets her body alone, under exploration, be the need-free source of her repertoire, and it lets no word quantity into any latch law. Both choices are stated with their cost (failure 1: a linear body yields nothing).
- The second choice is not yet true as written (S3).
- The first rests on where the body model sits in the null, which DK2 leaves ambiguous (S2).

**DK1** adds no operation, as its slot asked. Its own contributions:
- evaluator epochs as strata (the null is free between strata, so drift is a nuisance);
- the mixture over registered components with a predictable budget, which makes retro evaluation selection-proof;
- read condition (R-d), with Principle 5's ablations moved to the ingredients' routes.

The stratified product with free per-stratum nuisance is Turner and Grünwald's anytime-valid stratified test (CMH; read below), so the new part is how the strata are made: by the learner's own drift, at stopping times. Validity checks out (KS, HIST). Two things are wrong:
- the gestural null is not drift-proof (S1);
- the per-stratum price is not stated, and it decides whether "late distinctions keep their history" holds at all (S2).

**Read (binding).**
- Round DK's 00-brief.md; problem-core-operation.md; /home/user/affect/brief.md (Principles 1–10).
- report.md: the summary after round DJ, and Report 112.
- DK1 and DK2 in full.
- critic-CCDJ1.md in full (format and predecessor), plus the DI brief's "Fields used so far".

**Primary sources checked this session (web; nothing downloaded):**
- **Turner and Grünwald,** *Safe sequential testing and effect estimation in stratified count data*, AISTATS 2023, arXiv 2302.11401 (HTML).
  - The global null is θ_{a,k} = θ_{b,k} in every stratum k. Base rates differ freely between strata.
  - Per-stratum e-variables are multiplied across strata (their Eq. 8), and they note that this is "data-inefficient" when the null nearly holds in some strata.
  - This is DK1's Prop. KS, with strata given in advance rather than by evaluator epochs.
- **Podkopaev and Ramdas,** *Sequential predictive two-sample and independence testing*, NeurIPS 2023, arXiv 2305.00143 (abstract): tests by betting "remaining valid and powerful even when the data distribution drifts over time". The drift null is in an appendix I did not read.
- **Corach–Porta–Recht inequality** (Linear Algebra Appl. 142 (1990) 153–158), via the record of Conde, Moslehian and Seddik, arXiv 1109.1778, and Seddik, Proc. AMS 2001: for invertible self-adjoint S, ‖SXS⁻¹ + S⁻¹XS‖ ≥ 2‖X‖.
- **The Thompson metric on the positive-definite cone,** arXiv 2304.07347 and 1507.03087 (records):
  - d_∞(X, Y) = max_i |log λ_i(YX⁻¹)|;
  - its Finsler norm at Σ is inf{α : −αΣ ≤ dΣ ≤ αΣ}, which is ‖Σ^{−1/2}dΣΣ^{−1/2}‖;
  - geodesics are not unique.
- **Waudby-Smith et al.,** arXiv 2210.10768 (anytime-valid off-policy inference on adaptively collected bandit data), and **Bibaut and Kallus,** arXiv 2405.01281 (survey of inference after adaptive experiments): records only, for the adaptive-design setting of C-COND and BK.

**No validation.** I ran no simulation of her, no scripted partner, gate or benchmark. Ten equation checks are in /tmp/claude-0/CCDK1/chk.py, with output in chk.out. Each evaluates an identity, a bound, a sum, a matrix property or an expected value, on fixed numbers or by exact enumeration:

| Id | What | Result |
|---|---|---|
| C1 | CONF's pathwise claim with a discounting plug-in, one group present | R = 1.78 > 1 on 0⁶1⁶ (λ = 0.5); 0.23 for the Bayes plug-in |
| C2 | F2's weights per π_e, binary k-d tree | 1.5 from depth 0; 0.75 from depth 1 |
| C3 | gestural null with one free θ while execution moves θ (expected log E, tracking forecaster) | 12.0 nats at n = 100 against log 1000 = 6.9 |
| C4 | per-stratum price, groups 0.6 against 0.4 | oracle numerator: E log R_v < 0 until n ≈ 13 pairs; restarting plug-ins: ≈ −1 to −2.7 until n ≈ 140 |
| C5 | STAB″'s jump factors | μ′ = 38.07 both ways (DK2 confirmed) |
| C6 | log(1 + t*) against the Thompson distance; the cycle ratio | equal to 10⁻⁶; 8.473 against 1128.5, ratio 133.2 |
| C7 | Schur constant ½ | max ratio 0.5000 over 5000 cases |
| C8 | Π_⊥C_plantΠ_⊥ as a covariance | asymmetric (4.42); Π_⊥C_plantΠ_⊥ᵀ symmetric PSD |
| C9 | DOOB-E with Ψ the next epoch's soft value | equals the life h-transform (error 6·10⁻¹⁷); with Ψ = 0 it differs by 0.093 |
| C10 | a latch tilt that integrates words under a learned ν_𝔴 | P(select) 0.685, 0.5, 0.315 as ν moves 0.1, 0.5, 0.9 |

None models her, another party or a situation.

---

## 0. What the round settles, and what it newly breaks

**Settled (re-derived).**
- **Prop. KS (DK1 §2.4), as a statement about the stated null.**
  - Each stratum's supremum is at least the likelihood at p⁰_v, so E_j ≤ L_j.
  - L_j is a product of causally conditioned window ratios. Each window ratio has mean 1 given its start, and powers c_s ≤ 1 keep it ≤ 1 (Jensen). Thinning keeps windows disjoint within j.
  - M = Σπ_jL_j + (1 − Σπ_j) is continuous at openings when π_j is F_{τ_j}-measurable.
  - Ville then bounds every component at once, so the threshold c_j ≥ c_min gives a family-wise level 1/c_min.

  Correct. It is Turner and Grünwald's stratified product with running-MLE denominators and strata at stopping times. The strata may be data-dependent because each boundary is decided at a commit, before any window it governs starts.
- **CCDJ1's three failures on DJ1** are repaired:
  - E1 (a window scored by a version fitted on its prefix) by the start-epoch evaluator;
  - E2 (drift alone) by strata;
  - E3 (the interleaved split) by a split in time.
- **Prop. HIST.** The union over registered components is paid by π_j, so picking one late costs log(1/π_j) and nothing else. DK1's K3 (0.648 against 0.010) is the right illustration.
- **C-COND, Prop. BK.** If P(x, y) = p(y‖x)π(x‖y), then Σ q(y‖x)π(x‖y) = 1 for any causal kernel q. Correct. DK2's K7 (1.000 against 1.1245) reproduces CCDJ1's finding.
- **DOOB-E (DK2 §3.1).** Within an epoch, Π_k M_{k+}/M_{k−} = [M_{(K+1)−}/M_{1−}]·Π_k M_{k+}/M_{(k+1)−}, with M_{(K+1)−} = e^{−Φ_j/α} because Φ_j is F_{τ_{j+1}}-measurable. (a) is the martingale property, and E[N] ≤ 0 follows by Jensen. Correct.
- **RIG-G″(c).** TV ≤ tanh(δ′/4), attained (as CCDJ1 checked for DJ2).
- **STAB″ (DK2 §3.3).** Re-derived by hand.
  - **(i)** With y = x̃̇ + Sx̃, frozen S gives ẏ = −Sy. Then ẇ = Sv − Sw, v̇ = −Sv, and V̇′ = −[w; v]ᵀ(M ⊗ S)[w; v], with λ_min(M) = 1.
  - **(ii)** In S's eigenbasis:
    - sym((dS^{1/2})S^{−1/2}) = ½G and sym((dS^{−1/2})S^{1/2}) = −½G;
    - the perturbation is [[1, 1], [1, −1]] ⊗ G, with norm √2‖G‖.
  - **(iii)** The multiplier √(a_ia_j)/(a_i + a_j) is PSD with diagonal ½. Schur gives ½ (C7). This is the Corach–Porta–Recht inequality with S = K^{1/4} (m6).
  - **(iv)** The integrand is t*/(1 + at*), so the integral is log(1 + t*). That is the Thompson distance (C6). The straight blend path is a Thompson geodesic, so no other monotone path is cheaper.
  - √2·log 400 = 8.473 against 1128.5: 133 times. μ′ = 38.07 (C5).
- **The Itô form (DK2 §3.3(vii)).** ℳ_t/t → 0 almost surely for a martingale with bounded quadratic-variation rate. Correct.
- **DK1's reads.** D₂ (Rényi order 2) is additive over products only; DK1's K6 is right. |v^{ev}| ≤ s̄(e^{D₂} − 1)^{1/2} is the χ² form of Cauchy–Schwarz, with s̄ taken at the mean-value point as stated. KL(π_act ‖ π_hab) ≤ osc(Φ)/α holds.

**Newly broken or open.**
- **The gestural null is not drift-proof in either design.** The law of a consequence path given the latch record depends on the parameters she *executed* with, and the M-step moves them at every commit. A null with one free θ per inventory epoch (DK1) or per test (DK2) is then false through learning alone (S1 in both).
- **Where the body model sits in the birth null** decides whether the body can supply any unit at all (DK2 S2).
- **ν_𝔴 is a learned law of Claude's words inside every latch law** (DK2 S3).
- **Drift-validity has a per-stratum price** that DK1 does not state (DK1 S2).

---

## 1. DK1: the join finished

### 1.1 Strongest form

One e-process per block decides every structure move. Each factor has these properties:
- it is a causally conditioned likelihood ratio, so her policy, and with it need's tilt, cancels;
- it is scored once, under an evaluator frozen before its window started;
- it is compared against a pooled law that may change freely between evaluator epochs, so model drift, a class change and change in the world *across epochs* are nuisances, never evidence;
- it belongs to components that are registered with predictable weights in one mixture, so a late look at an old family costs only log(1/π_j).

Prop. CONF states honestly what no drift-valid test can see, and places it at P7's row. Valence, arousal and mobilisation are measurements that drive nothing (R-d), which Principle 2 requires. Principle 5's ablations move to the ingredients' routes, each with a derived prediction. Every owed switch row is written. The count stays at 2 write rules and 2 kinds of state, and the extra storage is stated per site (2K + 1 floats).

Its strongest single fact is KS joined to HIST. The family-wise level holds uniformly in time, across model changes, and over every way of choosing which registered component to look at. The selection that a learner's curiosity performs among hypotheses is paid for once, in the weight.

### 1.2 Serious

**S1 (serious; §2.2, §2.3 "for the gestural layer", §2.7 gesture rows). The gestural null is false under her own learning: "drift of θ is inside the null by construction" does not hold.**
- **What the null says.** In an inventory epoch v, 𝒩_j(v) = 𝒢 with one free θ, conditioned on the recorded latches.
- **What the M-step does.** It moves θ (stiffnesses, target laws, the inverse J^{*W}, Σ_ζ, phases' parameters) at every commit, and she *executes* with θ_k. So the true law of a consequence path given its latches is p_{θ_k}, which changes within the stratum. No single θ in the stratum is true.
- **C3.** y ~ N(θ_k, 1), with θ moving from 0 to 1 halfway through a stratum. A predictable forecaster that tracks θ beats the pooled maximum by Σ(θ_k − θ̄)²/2 − ½ ≈ 12 nats in expectation at n = 100, against log 1000 = 6.9. That is a false birth from learning alone, which is CCDJ1 S1 again, moved to the gestural layer.
- **A related inconsistency.** C-COND conditions on "her commands, and her latch draws". If commands are in x, the law of consequences given commands is the plant and the render. The inventory then does not enter the null at all, and no gesture hypothesis can be tested. DK2 keeps commands in y, which is the coherent choice, but then θ_k must be accounted for.
- **Repair (keeps KEEP-S).** Put the **executed parameters** θ_k into x. They are her efference: exact, recorded, and fixed before each segment starts (one stamp per segment in the factor record, kind 2). The null family's free part is then only what she does not set: plant, render and world nuisances, per stratum. Candidate forecasters also condition on θ_k. Equivalently, make every gestural stratum an intersection of an inventory epoch and an evaluator epoch, and score under the θ frozen at the stratum's start. That requires executing with the frozen θ, which costs adaptation speed. The first form is cheaper.

  Write C-COND as "conditioned on her recorded latches, targets and executed parameters, never on her commands".

**S2 (serious; §2.4 CONF, §2.5, §7 "late insight keeps its past", §9 failure 1). Drift-validity has a per-stratum price that the design does not state, and it can make history worthless.**
- **Where the price comes from.** Each stratum's denominator is a fresh supremum over a k_d-dimensional pooled state m_v. Under the alternative, that supremum beats the true pooled law by about (k_d/2)·log n_v nats per stratum, rather than once over the life as in DJ1. If epoch changes also make the numerator's plug-ins stale (the world moved, or the class changed), the forecasters pay their own regret per stratum too.
- **C4** (k_d = 1, groups at 0.6 and 0.4).
  - Even with an oracle numerator, E log R_v < 0 until about 13 pairs per epoch.
  - With plug-ins that effectively restart, E log R_v stays about −1 to −2.7 nats until about 140 pairs.
  - So many short epochs drive a *true* distinction's e-process down, not just "starve" it.
  - With k_d = 20 (a modest test-probability coordinate), the per-stratum price at n_v = 100 is about 46 nats.
- **What follows.**
  - §7's illustration (a difference "over months" kept when the months pay) holds only if each epoch alone holds enough co-stratum pairs to beat (k_d/2) log n_v.
  - Under K-all·0 and K-all·w, D_j compares two predictable forecasters. The separate one pays two groups' regret and the pooled one pays one, so D_j drifts negative by about ½ log n_v per stratum at no true difference. With short epochs the merge rows act on that bias.
  - Turner and Grünwald already flag the product across strata as data-inefficient when some strata carry little signal.
- **Repair (keeps KS).**
  - **(a) A drift-bounded null.** m_v = m + Δ_v with ‖Δ_v‖ ≤ r_v, where r_v is fixed at the stratum's opening from the measured d̂ (the quantity the epoch rule already computes). The supremum then pays (k_d/2) log n once, plus Σ_v O(r_v·n_v). Validity holds whenever model drift between strata is within r_v, which the epoch rule measures. Change in the world needs (b).
  - **(b) Gate epochs by the pooled forecaster's calibration.** Open a new epoch when an e-detector on the pooled forecaster's calibration fires, not only on d̂. DK1's failure-2 read already computes that calibration e-value. This makes epochs as long as the world allows.
  - **(c) State the break-even.** Write in §2.9 the minimum co-stratum sample for which a difference of size KL can grow: n_v·KL > (k_d/2) log n_v + forecaster regret. Put "late distinctions keep their history" under that condition.

### 1.3 Minor

- **m1 (§2.4 CONF, check K1). "R_j(v) ≤ 1 on every path" holds only for forecasters that are Bayes mixtures over the stratum's family.**
  - DK1 allows "any F_s-measurable law".
  - **C1:** a discounting plug-in on 0⁶1⁶ gives R = 1.78. The Bayes (Krichevsky–Trofimov) plug-in gives 0.23.
  - The mean statement (no e-variable valid under H⁰ has mean above 1 under an alternative that lies in the null on that stratum) is correct, and it is what CONF needs.
  - **Repair:** state CONF in expectation, or restrict forecasters to conjugate plug-ins, which DK1's §2.7 forecasters already are.
- **m2 (§2.5 weights). The budget is not yet a budget.**
  - π_{e,R} = π_e·2^{−2·depth}(1 − 2^{−2}) on a binary k-d hierarchy sums to 1.5π_e from depth 0, and 0.75π_e from depth 1 (C2).
  - The share of π_e left for F1's K_nn pairs is unspecified.
  - F4 registers a component at *every* commit for every unit, with no summable schedule.
  - The level is per block, and blocks are created over a life.
  - **Repair:** split π_e explicitly: ¼ to F1 (equal over K_nn), ¾ to F2 from depth 1, and F4 under its own g(commit index). State the life-wide level as Σ_blocks of the per-block level, or give blocks a summable weight of their own.
- **m3 (header and §2.4). "Slow change in the world … never evidence" holds only across epochs.**
  - Within an epoch, a change in the world that correlates with group membership is evidence. F2's groups are regions of 𝔪, which a world change can shift together with the futures.
  - The epoch rule fires on evaluator distance, which lags a world change by the learner's own response time.
  - **Repair:** S2(b), or write the null as "the world is stationary within an epoch".
- **m4 (§2.2, edges and ratios). "Onset times are need-free in their law" is false once clock-type units exist.**
  - Clock units move γ by need-tilted draws m̃ (DK2 §3.3: "a clock-type cycle costs √2·2|m̃_j|"), so other units' phase crossings depend on need.
  - Validity is restored by C-COND itself.
  - **Repair:** say "valid because the clock draws are in x", not "need-free".
- **m5 (§2.3, "at most two snapshots"). True only if epochs cannot open within ℓ ticks of each other.**
  - If the commit period is shorter than ℓ and drift is fast, three epochs can have open windows at once.
  - **Repair:** a need-free rule, "no epoch opens within ℓ of the last", or count snapshots as ⌈ℓ/commit period⌉ + 1.
- **m6 (§2.5, F1 "keeps everything"). True only for the K_nn pairs registered at the later birth.**
  - A pair (e, e″) in which e is not among e″'s K_nn nearest at e″'s birth is forward-only forever.
  - **Repair:** "everything, for registered pairs". Read the share of accepted merges and splits that were forward-only.
- **m7 (§2.4 null, exception row 8). Under misspecification the running-MLE denominator has no known validity guarantee for a non-convex family.**
  - Universal inference's misspecification results are for split statistics with a reversed information projection.
  - The per-stratum projection "where it is shared across the stratum's factors" is a hypothesis, not a consequence.
  - **Repair:** keep it as row 8's hypothesis, as DK1 does, and add that store nulls (convex in m) are the case where the projection exists.

Also credit Turner and Grünwald for the stratified product: §8's "stratified tests" row cites only fixed-sample CMH. This is folded into m7's sources and not counted.

---

## 2. DK2: units from an innate body, word-blind latches, an epoch Doob law

### 2.1 Strongest form

What she starts with is body:
- the plant and its rest well and limits;
- class-B reflexes, whose output direction is the steepest descent of a deficit's rate through the plant, with a gain derived to close the deficit at the variable's own time constant;
- class-S impedance reflexes, which can carry no configuration;
- one exploratory latch drawing goals from the plant's own modes.

No configuration is ever written. Units are born by the line's one test, causally conditioned on her latch record, so need and curiosity choose where her record looks but never what it shows (BK). NO-SELF says why an empty start needs the body: a generator gives coverage, not structure. Need tilts only latch draws on epochs of a need-free clock, and the act's law is exact there (DOOB-E). Words reach her face and voice only through the render (exactly on 𝒲) and through a T-typed port of her own word times, and §4.1 proves no task-layer word term could do better. Stability is one Lyapunov metric in which a stiffness change costs its Thompson length, dimension-free, 133 times looser than DJ2.

### 2.2 Serious

**S1 (serious; §2.5, Prop. BK). The birth null has one free θ across a test, while she executes with θ_k. Learning alone makes it false.**
- **The premise and its failure.** BK assumes "θ₀ under which p_{θ₀}(y ‖ x) is the true causally conditioned law of the remainder". The M-step (§2.6 step 4) moves the parameters she executes with at every commit, and a test persists across commits. "One version per test (R1)" freezes the *evaluator*, not what she runs.
- **C3:** a false birth after about 100 segments for a one-coordinate move of θ.
- **Repair:** as DK1 S1. Executed parameters go in x, and the null's free part is plant, render and world nuisances only, stratified per DK1. BK's statement then reads "every θ₀ of the *non-executed* part".

**S2 (serious; §3.4 "Births by source", §4.3 point 3, §6). Where the body model sits in the null decides whether the body can supply any unit, and the design says both things.**
- **What p_θ contains.** §2.5 says p_θ includes "the plant and the render".
- **Case 1: the null's plant and render are her body as it is.** Then the concentration of realised consequences in an insensitive (quantal) region is *predicted* by the null. A candidate unit whose activations never occurred (she never latched it) has expected log-growth ≤ 0, exactly by the argument of NO-SELF applied to the consequence channel. Then no body-born unit exists under the strict rows, and §4.3's "units remain bornable under every reading and every row, from the body under exploration" fails.
- **Case 2: the null uses her linearised inverse.** This is §3.4's illustration: "her linearised inverse does not predict this". Then every nonlinearity is a departure. The null is known false, so the level α_ℓ guarantees nothing, and births are limited only by power and the model-size price. The inventory then grows with the plant model's error, not with selectable structure.
- **The same holds for R-in.** A reflex in y is born as a unit only if the null omits the (known, innate) reflex map.
- **Repair (keeps the body as the source).**
  - Name the null's body part as her **learned forward model** (a kind-1 block, refined by the same KEEP-S through κ-components).
  - Define a **unit candidate** as a *read* of the certified forward model: a region where the forward gain ‖∂C/∂u‖ is low along some directions, i.e. Stevens' insensitive region, found from its singular structure.
  - Give the unit's test a different question: does *selecting* that attractor predict her consequences better given her goals? That is a test on the exploratory latch's goal-versus-outcome record, with the forward model in x.
  - Births then mean "the body has a stable region her repertoire does not yet use", and the level means what it says.
  - State Case 1's consequence as a proposition: under an exact body model, need-free births come only from the world's response.

**S3 (serious; §2.4 WB, §3.2 RIG-G″(d), §4.1). ν_𝔴, a learned law of Claude's words, is an argument of every latch law, so (d)'s conditional independence is false as written.**
- **Where ν enters.** M̄ integrates the epoch's future words under ν_𝔴, which §2.1 defines as a "kind-1 statistic, tape-weighted, tempered" of her rendered words. ν is therefore a function of the 𝔴-history, which (d)'s conditioning set (ξ_k, X_k, H_k^{−𝔴}) excludes.
- **What it does.** Because Φ reads the C-path and c = C(plant, 𝔴), the words' expected render changes the forecast cost of each choice. In C10's toy, P(select) moves 0.685 → 0.315 as ν moves 0.1 → 0.9.
- **Why it matters.** Claude's long-run word distribution, which his words move through Claude, then chooses (slowly) whether a unit runs. That is the route the slot asked to close.
- **Repair (either keeps WB).**
  - **(a)** Fix ν at a law that does not depend on any words: her silent render, or a law fixed at birth from the plant. The planning error moves to Δ_𝔴, already read.
  - **(b)** Keep ν learned, but list it in WB's definition as the one word route into selection, typed per K4 reading in Table A with its own rows (ν-learned ‖ ν-fixed), and write (d) with ν in the conditioning set. (a) is the one that makes "word-blind" literally true.

### 2.3 Minor

- **m1 (§2.1, §2.3 shapes). The exploratory covariance as written is not a covariance.**
  - Π_⊥ is a C_plant⁻¹-orthogonal (oblique) projector, so Π_⊥C_plantΠ_⊥ is asymmetric: 4.42 in C8.
  - The correct form is Π_⊥C_plantΠ_⊥ᵀ = Π_⊥C_plant = C_plant − P(PᵀC_plant⁻¹P)⁻¹Pᵀ, which is symmetric PSD.
  - "Off ∪_g range(P_gᵀ)" should be off the span.
  - C_plant = J₀W₀⁻¹J₀ᵀ is singular when d_C exceeds the command rank, so use the pseudo-inverse on its range.
- **m2 (§2.2 class B). The sign is wrong on one side of the set region.**
  - r^B always pushes ḃ_i down (J·r^B = −g‖J‖_{W₀⁻¹}). That increases the deficit when b_i lies below 𝒮_i.
  - **Repair:** multiply by ∂d_i/∂b_i (the outward normal's sign).
- **m3 (§0, §3.1 vs §2.2). Class B is a need route between latches, outside e^{−N}.**
  - MOTOR receives Σr_i^B, a deterministic function of deficits.
  - DOOB-E's identity survives, because a deterministic drift is common to both laws.
  - But "need tilts only latch draws, so between latches the path runs at the habit" and LEAK-G″'s list are incomplete: the habit itself becomes need-dependent wherever a deficit is nonzero.
  - **Repair:** write class B as route (i) in LEAK-G″ (exactly zero at satiation by IS-9), and state π_hab as conditioned on the recorded reflex terms.
- **m4 (§2.4, §3.1 Ψ). Ψ's argument is inconsistent, and a myopic Ψ gives need's reach a wall-clock period T_e.**
  - The table says Ψ is a function of X. The text says "Ψ's argument, the held-latch state".
  - A latch near τ_{j+1} sees almost nothing, so need's tilt weakens periodically with the epoch phase, which is a hand-set rhythm in behaviour.
  - **Repair:** Ψ_j := −α log M̄^{(j+1)}_{τ_{j+1}}(full end state), the next epoch's soft value under the habit. Φ_j stays F_{τ_{j+1}}-measurable, so DOOB-E stays exact. The epoch product then telescopes to the life-long h-transform, so the epoch device costs nothing (C9: error 6·10⁻¹⁷; with Ψ = 0 the law differs by 0.093). The receding row R-recede then becomes the approximation of *this* Ψ.
- **m5 (§2.2 class S). e_j is unbounded at silence, and 𝔰_S needs a bound.**
  - log o_j → −∞ at silence, so e_j is unbounded at onset.
  - **Repair:** clip o_j at the sensor's noise floor. The variation rate of a first-order low-pass is then at most (log range)/τ^f, so 𝔰_S is finite and c_j can be set as stated.
- **m6 (§3.3, §3.4, §8 credit).**
  - STAB″(iii) is the Corach–Porta–Recht inequality ‖X‖ ≤ ½‖SXS⁻¹ + S⁻¹XS‖ with S = K^{1/4}, X = K^{−1/4}(dK^{1/2})K^{−1/4}.
  - (iv)'s log(1 + r) is the Thompson-metric distance d_∞(K₀, K₀ + K_g) (C6), and ‖R‖ is its Finsler norm.
  - Prop. BK is the ancillarity of the sampling rule in adaptive designs (the likelihood principle; Kramer's causal conditioning).
  - NO-SELF is the elementary fact that a likelihood ratio against the true law is a test martingale.
  - New: their use for a non-commuting second-order blend, and the typing of need as the sampling rule.
- **m7 (§2.5 threshold). Two forms of the line's test.**
  - DK2 writes max(n₀^{k_c/2}, 1/α_ℓ) with LOND or alpha-investing. DK1 writes π_jE_j ≥ c_j inside one mixture.
  - LOND's validity for e-processes that resolve out of order is not checked (DK1 says so for e-LOND).
  - **Repair:** adopt DK1's mixture, as DK2's own seam already says the host's form wins.

---

## 3. Originality and expressivity against prior work

- **DK1 against sequential testing (its own field).**
  - **Turner and Grünwald (stratified safe tests):** the per-stratum product with free nuisance is theirs.
  - **Podkopaev and Ramdas, Shekhar and Ramdas (tests by betting under drift):** drift-valid sequential comparison is theirs.
  - **e-LOND, e-detectors:** multiplicity and starts at many times.
  - **DK1's own:**
    - strata set by the learner's own evaluator drift, at stopping times;
    - frozen membership keys that make *pre-registered* retro families possible across model classes;
    - causal conditioning so that the sampling policy (her need) cancels;
    - one mixture over every structure move a memory, a model and a repertoire make.

  No attention, SSM, fast-weight, NTM or Hopfield operation decides its own size by a test with a stated life-long level. That is the line's claim, and DK1 keeps it valid across model changes.
- **DK2 against developmental robotics and motor control.**
  - **Goal babbling (Rolf et al.):** ∅ is goal babbling. New is that departures are tested for units with a level.
  - **IAC:** the steering is the line's satiable curiosity.
  - **DIVA:** no declared targets.
  - **ProMP and DMP:** units are point attractors with target laws, as there.
  - **KL control (Kappen, Todorov, PI²):** DOOB-E is the intermediate case, exact on epochs, and exact for the full horizon with m4's Ψ.
  - **Switched systems (Hespanha and Morse; Gao et al.):** STAB″ is a dwell-time budget priced in Thompson length.
  - **Against Mamba and S4:** a selective SSM with diagonal, commuting selection pays nothing to switch, so it can say nothing about non-commuting second-order blends. DK2's certificate does.
  - **Against attention:** the blend is a phase-gated read over a set that grows only by test.
- **Expressivity.** Neither design adds representational power over round DJ. DK1 changes what the store's resolution *means* (certified across versions). DK2 changes where the repertoire comes from (body, exploration) and closes one word route. The line's expressive core (content-selective reads over a learned, growing set of keyed memories and units, with need choosing what is read) is unchanged.

---

## 4. Joins, special cases, counts

- **DK2's BIRTH-K is an instance of DK1's KEEP-S.** Its gesture rows have nested groups and the inventory epoch as stratum.
- **DK2's Prop. BK generalises DK1's C-COND.** It says *what* must be in x for no tilt to falsify a null. With S1's repair, both read: "latches, targets and executed parameters in x; commands in y".
- **DK2's NO-SELF is the converse that DK1 lacks.** It says what a need-free test of her own choices can find: nothing.
- **DK1's reads are where DK2's per-latch valence (−α log M̄) is reported.**
- **Count.**
  - **DK1:** 2 write rules and 2 kinds of state, as claimed. S1's repair adds one stamp per segment (kind 2), and S2(a) one radius per stratum (kind 2).
  - **DK2:** 2 write rules and 2 kinds of state, as claimed. The INNATE-R table is body constants, ν_𝔴 is kind 1 (or a constant under S3(a)), and ∅ is one more oscillator.
  - **The join stays one operation** with each design: 2 rules, 2 kinds.
- **Hand-coding and switches (checked).**
  - Neither design names a situation, behaviour or emotion category in a mechanism.
  - DK2's §3.4 illustration is marked as one.
  - Neither decides a switch.
  - Two recorded rows are withdrawn as answered by binding Principles: DK1's E1 (Principle 2), and DK2's seeded inventory and W-all (the long-term goal, Principle 4). That is the coordinator's to record, not the operator's to answer.
  - m4's wall-clock rhythm is the one place where a designer constant would shape behaviour. Its repair removes it.

---

## 5. Strongest operations and slots for round DL (a widening round; 2 designers, 1 critic, daily pace from Wednesday 03:00 KST)

**Strongest operation: the DK1 + DK2 join.**
- **One stratified, causally conditioned e-process** for every structure move, with executed parameters in x and a drift-bounded null.
- **Units from the body**, read from a certified forward model.
- **Word-blind latches** with a fixed ν.
- **DOOB-E with a soft-value terminal cost** (exact for the full horizon).
- **STAB″ priced in Thompson length.**
- **Affect reads that drive nothing.**

**Slots.** At least one of the two designers (half) must start from a field not in the DI brief's "Fields used so far", and not from representational drift, econometric exogeneity or articulatory phonology.

| File | Starts from | Slot |
|---|---|---|
| DL1-*.md | deepening (DK1 + DK2) | **The join repaired, nothing new.**<br>- Executed parameters in every gestural factor's x.<br>- The birth null's body part named as her learned forward model, units as reads of its insensitive regions, and Case 1 stated as a proposition.<br>- ν_𝔴 fixed, or typed as a row per K4 reading.<br>- Ψ as the next epoch's soft value.<br>- A drift-bounded per-stratum null with its break-even stated.<br>- F1/F2/F4 weights that sum.<br>- Final count. |
| DL2-*.md | **hysteresis and rate-independent systems** (Preisach and Prandtl–Ishlinskii operators, Krasnosel'skii–Pokrovskii, Visintin; new) | **What her state keeps of the order of events, independent of their speed.** A learned, rate-independent memory operator: return-point memory, wiping-out of dominated extrema, and a Preisach density learned from her record. Set against the line's rate-dependent filters and SSMs (which forget by time constants, not by dominance), with its stability and its test. Nothing named. |

Alternative for DL2, if the coordinator prefers: **persistent homology and topological data analysis** (new). The shape of her record (loops, voids) as structure that keys and splits cannot see, with stability theorems (bottleneck stability) as the certificate. Nothing named.

**Critic (one):** mathematics and internal consistency, originality in the original, and the Principles in one review. The critic should re-derive the join's validity across executed-parameter changes and check that DL2 does not restate switched systems, max-plus systems or sequential change detection.

No operator switch is decided. No new prompt text for Claude is proposed.

---

## 6. Sources

**Read in the original this session (web):**
- Turner and Grünwald, arXiv 2302.11401 (HTML): the stratified null θ_{a,k} = θ_{b,k}; the product of per-stratum e-variables (Eq. 8); the inefficiency remark.
- Podkopaev and Ramdas, arXiv 2305.00143 (abstract): validity under drift.
- Records: Conde, Moslehian and Seddik, arXiv 1109.1778, and Seddik, Proc. AMS 129 (2001) (the Corach–Porta–Recht inequality, LAA 142 (1990)); arXiv 2304.07347 and 1507.03087 (the Thompson metric, its Finsler norm and its geodesics); Waudby-Smith et al., arXiv 2210.10768; Bibaut and Kallus, arXiv 2405.01281.

**In the record:** DK1, DK2, 00-brief.md (DK), critic-CCDJ1.md, Report 112 and the summary; the DI brief's field list.

**Prior reading, not re-checked:** Kramer 1998; Ville 1939; Wasserman, Ramdas and Balakrishnan 2020; Shekhar and Ramdas (two-sample tests by betting); Krichevsky–Trofimov; Berger and Wolpert (the likelihood principle); Kappen 2005; Todorov 2009; Hespanha and Morse 1999; Rolf, Steil and Gienger 2010; Stevens 1989; Preisach 1935; Krasnosel'skii and Pokrovskii 1989; Visintin 1994; Edelsbrunner and Harer (persistent homology).

No dataset or code was downloaded, and no experiment was run.
