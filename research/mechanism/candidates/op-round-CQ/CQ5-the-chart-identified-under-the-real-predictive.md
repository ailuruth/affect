# CQ5: The chart identified under the real predictive. Perception stays one learned bijection per channel group, a block of the carried point. Its one site is now the exact log probability of the same coarsened observation every exact copy conditions on, under the predictive of a need-free exact copy, so the site is proper, its influence is bounded by the cap and not by a weight, and its predictive is the join's real one: switching, mixed, with covariances that depend on what was observed. That dependence is used as a source of identification, not assumed away. Three routes give affine identification: pairs of histories that differ only in her own last draw (equal covariances, exactly, by an ordering clause); a translation route through Wiener's Tauberian theorem that needs no configuration path on the block her draws move; and the span of natural parameters (means and precisions) for everything else. The commit's nuisance becomes a confidence sequence over chart and blocks with time-uniform coverage. Claude's words enter the echo and the self-view only as weakly exogenous regressors, so her voice has a body and his voice is read through it. 2 write rules, 2 kinds of state

Designer CQ5, round CQ (deepening; full pace), 2026-12-14. Slot (00-brief.md, CQ5 row): *chart identification under the real predictive; deepens CP3. Identification with the join's unequal, switching covariances; a composite null with coverage; his voice read through her own voice body although her own voice is mostly Claude's words; credit to iVAE, Roeder et al., Buchholz et al. and Berger–Boos.*

**Read.** Round CQ's 00-brief.md (binding); problem-core-operation.md; brief.md (Goal, Long-term goal, Principles); problem-internal-state-v2.md (IS-9 as carried); constraints.md §1–3 with the 2026-12-01 annotations (K4, K4b, K7, K9, K13); report.md (the summary after round CP, Report 92, the open-questions list). Round CP: CP3 in full (the parent); CP1 §§0–2 (the host: grammar, carried point, the tick, the floor, censoring); CP2 §§0–3, 5, 7 (the coarsening, the ring index, the copies, the order with the chart); critic-CCP1.md §§1–2, 5, 9, 11; critic-CCP2.md §§1, 4, 8, 10–11; critic-CCP3.md §§1, 4, 9–11, 14. Round CN: CN1's definition of the weight m̂ (§2, Lemma W). The repository note on Ahuja et al. 2023.

**No validation was run.** No simulation of her, no scripted partner, no gate, no benchmark. Six equation checks (K1–K5, K4b/c; §12) are in /tmp/claude-0/cq5/checks.py with output in checks.out. Each evaluates one identity or closed form on fixed numbers. None is a model of her.

**Independence.** I read no other round-CQ design.

---

## 0. The operation in one paragraph

Each channel group c (whatever the box's sensors deliver: face features, voice prosody, the frozen text encoder's output, the innate body read, scene features) reaches the tick as o_{c,t} in a bounded box 𝒪_c ⊂ ℝ^{m_c}. The **chart** is a learned C¹ bijection, a block φ_c of the carried point q_t:

  z_{c,t} = g_{φ_c}(o_{c,t}) = (z^{tr}_{c,t}, z^{res}_{c,t}) ∈ ℝ^{d_c} × ℝ^{m_c−d_c},  g_φ = h_φ ∘ σ_c.   (G)

**The model of a sensed feature** (one floor for the join): o = g_φ⁻¹(z) + n, n ~ 𝒩(0, Σ^{fl}_c), with

  Σ^{fl}_c = diag(δ²_{c,i}/12) + Σ_𝔓,   (FL)

δ_{c,i} the sensor's declared resolution (CP1's bin width, read as the variance of a uniform rounding error) and Σ_𝔓 the plant's declared noise stage on the self-view rows where the source clause declares one.

**The predictive the site reads.** p^χ_t is the need-free exact copy that conditions on the coarsened observation κ_t = (𝒦_t(o_t), ι_t) of every group (CP2's cell and ring index). At the reference row B_in = ∞ it is p⁰ itself; at B_in < ∞ it is a fast component of p⁰'s kind (γ ≡ 0, λ ≡ 0, A^w ≡ 0) conditioning on κ instead of the sensed channel; under K4 (ii)/(iii) its write version is the shadow's (§4). Its per-configuration predictive of the tracked block is

  ẑ_{J,t} = H_J m^{χ−}_{J,t} + Σ_{ℓ≥1} B_{J,ℓ} ψ(u_{t−ℓ}) + Γ_J(r_t),  S_{J,t} = H_J P^{χ−}_{J,t} H_Jᵀ + R_J,  weights w^{χ−}_{J,t},   (PR)

where u are her tape draws, r_t the site's admitted regressors (§2.4), and P^{χ−}_{J,t} is whatever the join's predict makes it: it depends on the observed history through IMM mixing, censored ticks' truncated variances and recall gates. **Ordering clause (O):** the tape term Σ B ψ(u) is added to the mean after every read that shapes a covariance, a weight or a gate at that tick.

**The site** (one change-of-variables site, under the coarsening):

  ℓ^χ_{c,t}(φ) = − log P_{φ,t}(κ_{c,t}),
  P_{φ,t}(κ) = p_{φ,t}(o_t)  if uncensored (ι_t is a function of o_t);  ∫_{𝒦_t(o_t)} p_{φ,t}(o) do  if censored,
  p_{φ,t}(o) = Σ_J w^{χ−}_{J,t} 𝒩( g_φ(o); (ẑ_{J,t}, 0), C_{J,t}(φ) ) |det G_φ(o)|,  C_{J,t}(φ) = blockdiag(S_{J,t}, I) + G_φ Σ^{fl}_c G_φᵀ,   (CH♯)

with G_φ = ∂_o g_φ(o). It enters rule 1's one generalised-Bayes step without the weight m̂:

  p_t ∝ q⁻_t · exp( − Σ_{typed sites} w_site·loss_site − Σ_c a_{c,t} η_χ ℓ^χ_{c,t}(φ_c) ),   (GB^χ♯)

where a_{c,t} = 1 exactly when no Claude-sourced value is the site's observation or an argument of its target law other than a weakly exogenous regressor (§2.4).

**Rule 2's test of any structural edit c** (an edge, a split, a promotion, a removal) has its nuisance over a **confidence sequence** for chart and blocks:

  E_t(c) = inf_{n∈𝒩(c)} inf_{(φ,θ)∈𝒞_t} Π_{s≤t} (1 + λ_s X_s(n, φ, θ; c)),
  𝒞_t = { (φ, θ) : Σ_{s≤t} [ log P_{φ,θ,s}(κ_s) − log P_{φ̄_{s−1},θ̄_{s−1},s}(κ_s) ] ≥ − log(1/β) }.   (E^χ♯)

**In words.** She perceives in the coordinates in which her own need-free model's forecast of what she actually received (a point, or a cell beyond the cap) is least wrong. Her own draws, and every way her predictive's spread moves with what she has lived, are what make those coordinates unique. Every structural claim must hold for every chart and every block setting her own forecasting record has not ruled out. Claude's words can tell the chart which context a frame came from, never what the frame should look like.

**The one-line form** (inside the join's tick):

  X_{t+1} = ( C_t ∘ Rel_t ∘ Π_{A_t} ∘ normalise ∘ ⟦tick⟧_h ∘ 𝒴_t[γ_t] ∘ 𝒦_t ∘ 𝒳_{φ̄_t} )(X_t ; o_{t+1}),  with (CH♯) among ⟦tick⟧'s sites and (O) inside its predict.   (O^χ♯)

**Count (§6): 2 write rules, 2 kinds of state.** Exceptions 8 folded; 9 with the identifiability conditions apart; 10 with CL5's narrowing line apart; 11 if the ordering clause (O) is also counted apart. p^χ at B_in < ∞ is shown beside the count, as the shadow is.

---

## 0.1 Objection ledger: every objection the three CP critics raised against CP3

| Critic | Objection | Answer or repair | Where |
|---|---|---|---|
| **CCP1 S1** | I1's premise (equal S for histories sharing a path) is not the join's law: in the learning copies P⁻ depends on observed values (m̂-weighted conditioning, recall-gated predict) | **Answered three ways, without assuming the premise.** (U) Pairs of histories that differ only in her last draw have exactly equal per-configuration covariances in both charts, by (O) (K1: change 0.0 per configuration, 0.24 after collapse). (W) On the block her draws move through a configuration-free plant map, a translation family identifies the chart with no path at all (Wiener's Tauberian theorem; condition (Z)). (N) Where covariances move with the history, that movement is information: if natural parameters (S⁻¹μ, S⁻¹) span their space over histories sharing a configuration, the chart is affine (K2: rank 9 of 9 with moving S, 3 with equal S). CCP1's own repair (a) ("linear parts span") does not close by itself (§3.2, remark) | §3.1–3.3 |
| CCP1 S1, repair (b) | a dedicated unweighted chart copy | **Adopted in its existing-kind form:** p^χ = p⁰ at B_in = ∞; at B_in < ∞ a fast component of p⁰'s kind. The site leaves the learning copies altogether | §2.2 |
| **(found here)** | CP3's site multiplies a log score by m̂², which reads the current innovation. A log score weighted by an observation-dependent weight is improper: its minimiser is the weight-tilted law, not the predictive (K5: IMQ at c = 16 shrinks the learned variance to 0.902). So "equal o-likelihood" was not what the chart's learner targets | **Repaired:** the site is the log probability of the coarsened observation κ_t, a proper score for a predictable coarsening (exact Bayes, as for the exact copies). Bounded influence now comes from the cap, not from a weight (Prop. T♯) | §2.3, §3.6 |
| **CCP2 S1** | I1 is the known linear-identifiability step (iVAE with T(z) = z; Roeder et al.; Buchholz et al.) | **Credited and narrowed.** Route U is that lemma, applied to pairs her draws supply exactly. Route N is iVAE with T(z) = (z, zzᵀ) and Ahuja et al.'s degree argument; Buchholz et al. reach linear identification from precision changes under a structured (low-rank, DAG) intervention family, route N from a generic span. What I claim is narrowed to §7's list | §3, §7 |
| **CCP2 S2** | the composite null is Berger–Boos and, with a Laplace credible set, lacks the coverage Prop. G(a) needs | **Repaired:** 𝒞_t is a confidence sequence, the running plug-in form of the split likelihood ratio (universal inference), built from the prequential log scores the commit already computes; time-uniform coverage 1 − β under the model needs no exactness of q(φ). Ville gives P(any artefact commit) ≤ Σρ_c/F_c + β | §2.5, Prop. C |
| **CCP3 S1** | the reference echo row leaves her voice with no anchored inverse; his voice is never read through her voice body | **Repaired:** one provenance clause for every plant output: a Claude-sourced value is never a site's observation, and may be a regressor of the site's law only if it is weakly exogenous for the site's parameters (Engle–Hendry–Richard). Her words are such a regressor of the echo's law; her voice command, a tape draw, is the identifying variation. The voice chart is anchored at every K4 reading, and his voice is read as the command her own plant would need, given his words | §2.4, Prop. V |
| CCP1 m1, Y4; CCP2 m3; CCP3 m1 | one floor; the bound is approached at a degenerate chart | One floor, (FL): Gaussian, with CP1's resolution as its scale; the bin likelihood's remainder is booked in A1. The normal scale of a manifold channel is set by σ_φ and the bounded coupling scales, not by data; it is residual and unread | §2.1 |
| CCP1 m2 | I2 needs stationarity per configuration | I2♯: R_J identified from a Riccati transient within one dwell, or from long dwells with error ρ(A_J)^{dwell} | §3.4 |
| CCP1 m3 | I1(b)'s first step is heuristic | Replaced by completeness of the Gaussian location family plus "a non-constant variable cannot be independent of a bijection of itself" | §3.5 |
| CCP1 m4 | a finite chart sample is not a credible set | Continuous 𝒞_t; computed as the minimum over a net minus a Lipschitz slack, which keeps the computed value below the true chart's product | §2.5 |
| CCP1 m5 | the flat orbit is for the joint parameter; (Tr) is first-order | Reworded (§3.7) | §3.7 |
| CCP1 m6 | condition (i) is stated in the current chart | Stated on the law of the o-sequence, which no bijection changes; route W does not need it | §3.1 |
| CCP1 Y9 | isotropic tail scale configurations rescale the gauge | Excluded from the gauge set and from I3's profiles (they separate nothing) | §2.6 |
| CCP2 m1 | ISA, multidimensional ICA | Credited for profile classes | §7 |
| CCP2 m2 | model collapse for provenance typing | Credited; novelty narrowed to the weak-exogeneity form for a frozen language model's output | §7 |
| CCP3 m2 | "direct sources" undefined | Defined once by the site's observation, target law and regressors (§2.4) | §2.4 |

---

## 1. Objects

| Object | Space / shape | Kind | Note |
|---|---|---|---|
| o_{c,t} | 𝒪_c = Π_i [r^{lo}_{c,i}, r^{hi}_{c,i}] | input | box sensors (K7) |
| σ_c | 𝒪_c → ℝ^{m_c} | box | logit per coordinate, censoring at floors |
| Σ^{fl}_c | m_c × m_c, positive | box constant | (FL): resolution plus declared plant stage |
| φ_c, g_φ = h_φ ∘ σ_c | bijection ℝ^{m_c} → ℝ^{m_c} | block of q (kind i) | coupling stack with bounded scales |
| p^χ_t | conditional-Gaussian mixture over J | fast component of q | = p⁰ at B_in = ∞; same kind as p⁰ otherwise |
| κ_{c,t} = (𝒦_t(o_{c,t}), ι_{c,t}) | point or cell, with ring index | read of the tick | CP2's (CEN), in chart coordinates |
| r_{c,t} | regressors of a site's law | typing | §2.4 |
| H_J, B_{J,ℓ}, A_J, R_J, Γ_J | as in the join | blocks | R_J diagonal within a group |
| 𝒞_t | set in (φ, θ) modulo the residual group | read of the commit | (E^χ♯) |
| profile classes 𝒦_c | partition of tracked coordinates | read of committed splits | as CP3 |
| v_s | integer per store entry | store field | chart version |

Nothing in the table names a situation, behaviour or emotion category; coordinates are never named or read by meaning (K13).

---

## 2. The operation

### 2.1 The chart and its one floor
- h_φ = L_K ∘ ⋯ ∘ L_1, monotone-spline or affine coupling layers over a fixed alternating partition, with bounded scale outputs, so log|det ∂h| and its φ-gradient are bounded on the box. Prior p₀(φ): Gaussian at the identity on σ_c's coordinates, width σ_φ; no population material.
- **(FL) is the join's one floor.** A Gaussian floor is what the deconvolution step of every route needs (a known noise law with a nowhere-vanishing characteristic function); CP1's bin likelihood is not additive independent noise. δ²/12 is the variance of uniform rounding at resolution δ, so the floor carries CP1's declared constant and nothing new. For quantised features the bin probability and its Gaussian stand-in differ by a remainder booked in A1.
- **Prop. W (kept, CP3).** ℓ^χ ≥ ½ log det Σ^{fl} + (m/2) log 2π on uncensored ticks; on censored ticks ℓ^χ = −log of a probability ≥ 0. The posterior over φ is proper and its mode exists. **What the bound does not fix** (CCP1 m1): on a manifold channel the bound is approached by charts that stretch the normal direction without limit, so that direction's scale is set by σ_φ and the bounded coupling scales. The direction is residual, carries no key and no site, and is unread.

### 2.2 The predictive: p^χ, the join's real one
The site reads the predictive of a need-free exact copy that conditions on κ. Three reasons:
1. **It is the predictive the join conditions with.** The exact copies condition on κ; the gates, arousal and the coarsening read p⁰. A chart learned under another copy's law would fit coordinates the exact copies do not use.
2. **It is need-free and word-free.** γ ≡ 0, λ ≡ 0, A^w ≡ 0: no need, no frame and no recall row reach the site's law (Prop. N).
3. **Nothing in it is weighted by the current observation.** Its covariances still depend on the observed past (IMM mixing, censored variances, recall gates, the sensor's past choices at B_in < ∞). §3 uses that dependence; it does not need it gone.

At B_in = ∞ (the reference row) p^χ = p⁰: no component is added. At B_in < ∞, p⁰ observes the sensed channel y⁰, not κ, so p⁰'s filtration is smaller than the site's observation; the site's predictive must condition on what the site observes, or the confidence sequence of §2.5 is not a martingale. p^χ is then a fast component of p⁰'s kind, shown beside the count (§6) as p⁰Σ is.

**Ordering clause (O).** In the predict, the tape term Σ_ℓ B_{J,ℓ}ψ(u_{t−ℓ}) is added to each configuration's mean last: no covariance, configuration weight, recall gate or cap at tick t reads it. *Argument:* her draws are exogenous instruments by the tape clause; letting the lag-1 draw select recall or reweight configurations would make the draw also a cause of the predictive's shape, and §3.1's exact pairs would be lost. The predicted mean still contains the draw, so nothing the act or the gates need is removed. (O) is a choice of where a term enters, inside rule 1.

### 2.3 The site, under the coarsening
(CH♯) is the exact log probability of κ_t under the φ-model's predictive. **Why not CP3's m̂² · log density.** m̂ = m_𝔰·m_IMQ(u)·b_c reads the current whitened innovation. A log score multiplied by a weight that depends on the observation is not proper: E_P[w(o)(−log p(o))] is minimised over densities by p ∝ w·P, not by P. With the IMQ envelope at c = 16, a standard Gaussian world is learned with variance 0.902 (K5). The chart then learned the tilted law while the exact copies conditioned with the untilted one, and "two charts with equal o-likelihood" was not a statement about the learner's target. The join's other learning sites are weighted score-matching losses, which stay proper under any positive weight (CN1); the chart's log-score site was the exception.

**What replaces the weight.** The coarsening already bounds what one observation can do: inside the cap it is a point within the certifiable radius; beyond it only its direction and "at least this far" enter. Conditioning on a predictable coarsening is exact Bayes on a garbling, and the log probability of a coarsened observation is a proper score for the coarsened variable (Heitjan–Rubin's ignorability holds because the cell and the ring index are both observed, CP2's Lemma M). One coarsening now serves the exact copies' condition and the chart's site.

*Recorded row, not adopted:* weighted score matching on σ_c's coordinates with weight m̂² (proper; the join's other sites' form). It needs the Laplacian of log p through the flow and cannot be written on a cell, so it would need a separate bound for censored ticks.

### 2.4 Which observations are sites, and what a regressor is (provenance, one clause)
A site is a triple (observation o_s, target law p_θ(o_s | x, u, r_s), parameters θ), with x latents, u tape draws and r_s regressors.

**Clause P.** A value with a Claude-sourced value among its sources (Claude's drafts, or her composition and draft choice):
- (P1) is never a site's observation o_s;
- (P2) is never a target of credit;
- (P3) may be a regressor r_s of a site's law only if it is **weakly exogenous** for θ: the conditional law of (o_s, r_s) given the past factors as p_θ(o_s | x, u, r_s, past) · p_λ(r_s | past), with λ (whatever governs what Claude writes and what she chooses from it) variation-free from θ.

This is the return typing already in the grammar ("admitted to wire slots", "never as evidence about her latent or as a credit target"; R1′: a forward input is never evidence), stated as one test for every plant output. It answers CCP3 m2 for face and voice alike.

| Observation | o_s | Claude-sourced r_s | Site? |
|---|---|---|---|
| another party's face, voice, words | theirs | none | yes (subject to the K4 reading, §4) |
| her self-view (face) | plant output | her words, as drivers of articulation | yes; words a regressor (P3) |
| her voice heard back (echo) | plant output | her words | **yes; words a regressor (P3)** |
| her own words heard back | Claude-sourced | — | never (P1); words chart reads other parties' words only |
| body read, scene | sensors | none | yes |

**Why the words are weakly exogenous for the plant's parameters.** The words are composed and chosen before the plant renders them; the plant's law of the echo given (voice command, words) is a property of the render, set by its version, not by what Claude writes or why she chose it. Claude's law and her choice depend on her state, which contains φ̄ (her estimate), never on the plant's true parameters. So λ and θ are variation-free, and the joint likelihood factors (Engle, Hendry and Richard 1983). **What follows:** under a well-specified plant law, the minimiser of the expected site loss is θ* whatever the law of the words (a proper score under a correct conditional model is minimised at the truth for every covariate law). Claude's output decides *where* (in which contexts) her voice chart is learned, never *what* it converges to. **What does not follow:** under a misspecified plant law the pseudo-true value depends on the covariate law (White 1982), so Claude's output law can shape her voice chart in proportion to the plant law's misspecification. That is booked in B2 and named in failure 5.

### 2.5 The commit's nuisance: a confidence sequence
**The set.** 𝒞_t in (E^χ♯) is the set of (chart, blocks) whose cumulative log probability of what she received is within log(1/β) of her own prequential forecast's. Each term of the sum is a quantity the commit already computes (prequential sites, CO6 §3).

**Coverage (Prop. C, §3.8).** If some (φ*, θ*) gives the world's conditional law of κ_s given p^χ's filtration, then M_t = Π_{s≤t} P_{φ̄_{s−1},θ̄_{s−1},s}(κ_s)/P_{φ*,θ*,s}(κ_s) is a nonnegative martingale with mean 1 (the numerator is predictable), and Ville gives P(∃t: (φ*, θ*) ∉ 𝒞_t) ≤ β. This is the running plug-in form of the split likelihood ratio (Wasserman, Ramdas and Balakrishnan 2020); maximising a test over a confidence set for the nuisance and adding its miscoverage is Berger and Boos 1994. It needs no exactness of q(φ): CCP2's prior–posterior-ratio set needs the exact posterior, which a Laplace approximation of a generalised-Bayes step is not.

**Orbits.** Charts on one identified orbit (signed permutation and scale on singletons, O(k) on a profile class) have equal likelihood, so 𝒞_t contains whole orbits. An edit that is not invariant under the orbit is then rejected by the infimum, which is why only class edits exist inside a class (CP3 Prop. G(c), now a consequence). The residual fibre group acts on nothing the bets read; 𝒞_t is taken on the quotient.

**Computation (CCP1 m4).** The infimum over a continuous set is computed as
  Ê_t(c) = exp( min_{ν∈𝒩_t} log Π_s(1 + λ_sX_s(ν)) − L_t r_t ),
with 𝒩_t a net whose points lie in 𝒞_t and cover it at radius r_t, and L_t a Lipschitz constant of the log product in (φ, θ) on the box (bounded coupling scales and bounded bets make it finite; it grows at most linearly in t). Then Ê_t ≤ the product at the point of 𝒞_t nearest any true value, so validity holds as for the exact infimum. The net's size and the slack are booked in A1 (cost and power) and B2 (validity relative to the net's coverage of 𝒞_t).

### 2.6 The gauge
As CP3 §2.5, with one change. **The scale gauge** Π_{J∈𝒥_com} R_{J,ii}^{1/|𝒥_com|} = 1 runs over committed configurations **that are not isotropic scale configurations** (CP2's committed tails scale R uniformly; they separate no profile and would force a transport at every tail commit; CCP1 Y9). Anchored coordinates take T = I (the command coordinate); offsets are fixed by zero intercepts; a class of size k takes horizontal updates in the Fisher metric. No gauge reads a weight or a need.

### 2.7 What rule 2 decides; placement; the store
Unchanged from CP3 §§2.4, 2.6–2.8 (promotion and demotion, class edges, splits, cross-group innovation edges, removals at the same price, the optional class rotation with support; order chart → coarsening → condition; the store in tracked coordinates with lazy transport), with (E^χ♯) in place of (E^χ).

### 2.8 Iteration over time and replay
Per tick: (O^χ♯). The chart's sites accumulate in a window; at window close a few Gauss–Newton steps update q(φ), with gradients through p^χ's differentiable recursion within the window and truncated at its boundary (A1); then rule 2 under (E^χ♯). Replay is the tick on stored feature streams under the replay handler; within retention it re-expresses them in the current chart; after retention consolidated sites are transported.

---

## 3. Identification under the real predictive

**What "identified" means here.** Two parameter values (φ, θ) and (φ′, θ′) are observationally equivalent if their tick predictives of κ coincide for every history in the support. With a proper site and a well-specified model, the expected site loss is minimised exactly on the equivalence class of the truth, so this is what learning targets. By deconvolution of the declared floor (Gaussian, characteristic function nowhere zero; the first step of iVAE's theorem), equal laws of o mean equal laws of g⁻¹(z). Inside the cap the coarsened law is a density on a ball; beyond it, cell masses. All three routes below are stated on the uncensored region; Gaussian log-densities are polynomial, so equality on an open ball extends, and local affine maps that agree on overlapping balls (the cap moves with the predictive mean) are one affine map on their connected union, which covers the support.

Write h = g′ ∘ g⁻¹, z ↦ w.

### 3.1 Condition (i), stated in o-space, and when it is not needed
**(i)** The configuration process and its conditional laws are identified, up to relabelling, from the law of the o-sequence. This is a statement about the world's law of observations; a bijection per tick leaves the law of the o-sequence and the linear independence of conditional laws unchanged, so (i) is chart-free and the chart can neither create nor destroy it (CCP1 m6). It is proved for finite-state hidden Markov models with linearly independent emission laws and a full-rank transition matrix, from three consecutive observations, without parametric emissions (Allman, Matias and Rhodes 2009; Gassiat, Cleynen and Robin 2016; Alexandrovich, Holzmann and Leister 2016), and for nonlinear ICA with Markov regimes (Hälvä and Hyvärinen 2020; NCTRL, Song et al. 2023). The join's switching law has continuous state memory, which those results do not cover; for it (i) remains a condition (B4). **Route W does not use it.**

### 3.2 Route U: her last draw, exactly equal covariances
**Lemma U.** Fix a configuration J and two histories that agree on everything up to t−1 except the lag-1 tape draw u_{t−1}. Under (O), S_{J,t}, w^{χ−}_{J,t} and every gate and cap at t are equal for the two histories in **both** charts, and the means differ by B_{J,1}(ψ(u′) − ψ(u)).

*Derivation.* P^{χ−}_{J,t} comes from p^χ's posterior at t−1 and the configuration kernel; u_{t−1} first reaches the observations at t (lags ℓ ≥ 1), so the posterior at t−1 does not depend on it; by (O) no read at t does. This holds in any chart, because (O) is a property of the predict, not of the coordinates. K1: per-configuration covariance change 0.0; after IMM moment collapse 0.24, which is why the lemma is per configuration. ∎

Then CP3's I1 argument applies verbatim (CCP1 audited it): the log-ratio of the two predictives is affine in w on the tracked block, so ⟨S̄_{J,t}⁻¹(δ, 0), h⁻¹(w)⟩ is affine in w for every δ in span{B_{J,1}(ψ(u′) − ψ(u))}. **Condition (M_U):** that span is the whole tracked block of the group, with u ranging over an open set of the command range (the plant floor gives a density bounded below there). Then h⁻¹ is affine on the tracked block. This is the linear-identifiability lemma (iVAE with T(z) = z and the past as auxiliary; Roeder, Metz and Kingma 2021), here fed by pairs her own draws supply exactly, not by pairs the law happens to contain.

**Where (M_U) holds.** Her self-view groups (face; voice under §2.4): the plant maps her command to the feature, so B_{J,1} has full rank on the block she moves. Another party's groups: only where a committed lag-1 edge from her draws reaches them (a contingent response of theirs), and only on its span. Body and scene: where her draws reach them.

### 3.3 Route W: a translation family, with no configuration path
**Lemma W♯.** Suppose on a group's anchored block B_{J,1} = B does not depend on J (structural for her self-view: the plant's map from command to feature reads her draw and the render's version, not her configuration). Fix one history except u_{t−1}. Then the law of z^{tr} is a translate family {f(· − δ)}, δ = B(ψ(u′) − ψ(u)), where f = Σ_J w_J 𝒩(ẑ_J, S_J) at that history. In the other chart the law of w is Σ_K w′_K 𝒩(μ′_K + B′_K δ̃, S′_K), with δ̃ linear in δ. If

  **(Z)** f's characteristic function has no real zero,

then h is affine on the block. No condition (i) is needed.

*Derivation.* For s ∈ ℝ^d let g_s(y) = e^{i⟨s, h(y)⟩}, bounded. Equality of laws gives (g_s ∗ f̌)(δ) = Σ_K c_K(s) e^{i⟨k_K(s), δ⟩} for δ in an open set, and both sides are entire in δ (f is a Gaussian mixture), so for all δ. Each exponential is an eigenfunction of convolution with f̌, with eigenvalue f̂ at its frequency, nonzero by (Z). So r = g_s − Σ_K (c_K/f̂(·))e^{i⟨k_K, ·⟩} is bounded with r ∗ f̌ = 0, and Wiener's Tauberian theorem (translates of an L¹ function whose Fourier transform has no zero are dense in L¹) gives r = 0 a.e. Hence e^{i⟨s,h(y)⟩} is a finite sum of exponentials of modulus 1 everywhere, which forces a single nonzero term (cross terms of distinct frequencies are not constant; K3: modulus range 0 with one term, 0.6 with two). So ⟨s, h(y)⟩ = ⟨k(s), y⟩ + const with k(s) piecewise constant in s; linearity of the left side in s makes k linear on open sets, and h is affine. ∎

**When (Z) holds.** It fails in general: two configurations of equal weight and equal covariance give a real zero (K4c). A sufficient condition: some configuration J₁ has weight w_{J₁} > ½ and a predictive covariance that is Loewner-least among the configurations at that history; then |f̂(ξ)| ≥ (2w_{J₁} − 1)e^{−½ξᵀS_{J₁}ξ} > 0 (K4b). One history with this property suffices, because the conclusion is global. Histories in which one configuration's weight is well above one half are the ones a confident filter is in most of the time.

### 3.4 Route N: moving covariances as a source
Fix J and use (i) to compare conditional laws given J across charts. For a history t write the predictive's natural parameters on the tracked block, η_t = (Λ_tμ_t, Λ_t), Λ_t = S_t⁻¹, and T(z) = (z, zzᵀ). For any two histories t, s with the same J:

  ⟨η′_t − η′_s, T(h(z))⟩ = ⟨η_t − η_s, T(z)⟩ + c_{ts}   (log|det Dh| cancels in the difference).   (Q)

**Condition (M_N):** the differences {η_t − η_s} over histories sharing J span the natural-parameter space of the tracked block, of dimension d(d+3)/2.

**Lemma N.** Under (M_N), h is affine on the tracked block and z^{tr} does not depend on w^{res}.
*Derivation.* By (M_N) the left sides of (Q) span a space of functions of dimension d(d+3)/2, and by symmetry (Q) read from w to z gives the converse, so every coordinate h_i and every product h_ih_j is a polynomial of degree ≤ 2 in z^{tr} (plus a constant), with no dependence on z^{res}. If h_i had a nonzero quadratic part Q_i, h_i² would have the nonzero quartic part Q_i², contradicting degree ≤ 2. So each h_i is affine. ∎ This is iVAE's linear relation between sufficient statistics (Khemakhem et al. 2020, with k = 2 and a non-factorial T) closed by the degree argument of Ahuja et al. (2023, Thm 4.4). Buchholz et al. (2023, Thm 3) reach identification up to a linear map from precision changes under a structured family (single-node interventions of a linear Gaussian SCM, rank-≤ 2 precision differences, induction over a causal order); Lemma N asks for a generic span instead of a structure.

**Why the join's predictive tends to satisfy (M_N).** In a linear-Gaussian filter on one path, P⁻ depends on the path only, and the precisions take few values. In the join, censored ticks' truncated variances, IMM mixing and recall gates make Λ_t move with the observed history continuously, and the precision map is nonlinear in P⁻, so its span is generically full (K2: rank 9 of 9 at d = 3 with moving covariances; rank 3 with equal covariances). What CCP1 found as a broken premise is, read this way, a source of identification the equal-covariance law lacked.

**Remark on CCP1's repair (a).** "The linear parts of the differences span" is not enough by itself: in d = 1 with all (η, Λ) on one line Λ = kη + Λ₀, (Q) has a one-dimensional family of quadratic relations and does not force h affine. The condition that closes the argument is (M_N), or (M_U) on pairs with equal precisions in both charts.

**Combining routes.** On a group, route U or W identifies the block her draws move; route N the rest. A mixed statement (affine on the anchored block from U/W, then (M_N) for the conditional law of the remaining coordinates given the anchored ones) is plausible but not derived here; I book it as a condition (B4), not a result.

### 3.5 The residual separates (I1(b), with the argument CCP1 asked for)
From any route, z^{tr} = M₁w^{tr} + M₂w^{res} + b. In the w-chart, w^{tr} given the past is Gaussian with a mean ranging over an open set (U, W: her draws; N: the varying means), and z^{res} = ψ(w^{tr}, w^{res}) must be standard Gaussian given the past for every history. For bounded F, ∫∫ F(ψ(w^{tr}, w^{res})) 𝒩(w^{tr}; μ′, S′) 𝒩(w^{res}; 0, I) = const for all μ′ in an open set; by completeness of the Gaussian location family, w^{tr} ↦ E[F(ψ(w^{tr}, w^{res}))] is a.e. constant: z^{res} is independent of w^{tr}. Given w^{tr}, z^{tr} = const + M₂w^{res} and z^{res} = ψ_{w^{tr}}(w^{res}), a bijection of w^{res}. The z-chart's model requires z^{res} independent of z^{tr}'s innovation; but z^{res} determines w^{res} and hence M₂w^{res}, and a non-constant variable is not independent of a variable that determines it. So M₂ = 0, and the residual group acts fibrewise. ∎ (CCP1 m3.)

### 3.6 The white innovation (I2♯) and the profile classes (I3, kept)
**I2♯.** CP3's I2 reads R_J from stationary lag covariances (Ho–Kalman), which a switching, relaxing, censored law does not have (CCP1 m2). Two forms replace it.
- **Transient form.** Within one dwell in J, S_{J,t} = H_JP_{J,t}H_Jᵀ + R_J with P_{J,t+1} = Ric_J(P_{J,t}; R_J, Q_J, recorded weights and cells), a known map given the blocks. After affine identification, S_{J,t} is identified up to M₁ for each tick, (H_J, A_J) up to similarity from the mean dynamics, and R_J is the value for which the identified sequence is an orbit of the Riccati map: two consecutive transient steps from distinct P give more equations than R_J and Q_J have unknowns. Condition (A) (no white mode reaches the channel) excludes Faurre's non-uniqueness, as in CP3.
- **Dwell form.** Over dwells of length L, the lag-covariance reading has error of order ρ(A_J)^L; it is the approximation, booked in A1.
**I3 (kept).** With h affine and R′_J = M₁R_JM₁ᵀ diagonal for every committed J (isotropic tail configurations excluded, §2.6), M₁ is a permutation times, within each profile class, an orthogonal map times a diagonal. Singletons are identified up to sign and scale (fixed by the gauge); a class of size k keeps O(k). This is second-order blind separation by nonstationary variances (Pham and Cardoso 2001), and the block indeterminacy of a class is that of multidimensional ICA and independent subspace analysis (Cardoso 1998; Hyvärinen and Hoyer 2000; Theis 2006).

### 3.7 What identification keeps (Prop. S, reworded)
- **(a)** Along an exactly flat orbit, the flat directions are of the joint parameter (chart and blocks co-transported), not of the chart alone; every observation's likelihood gradient along them is zero, and horizontal updates keep them still (CCP1 m5).
- **(b)** Weakly identified pairs (profiles that differ slightly, or a span that is nearly degenerate in route N) wander as an Ornstein–Uhlenbeck process under the non-decaying gain; the reference cure is to treat them as one class until a split commits.
- **(c)** After identification the chart still moves by small nonlinear amounts as evidence accrues; (Tr) carries stored content to first order, with its remainder in A1. It is not exact apart from convergence error, as CP3 said.

### 3.8 Prop. C (the commit with a covering nuisance)
If the model is well specified, then for every edit c, P(an edit absent from the truth ever commits) ≤ Σ_c ρ_c/F_c + β, where β is shared by all edits (one confidence sequence). *Derivation:* {E_t(c) ≥ F_c/ρ_c for some t} ⊂ {(φ*, θ*) ∉ 𝒞_t for some t} ∪ {the true value's product ≥ F_c/ρ_c for some t}; the first has probability ≤ β (§2.5), the second ≤ ρ_c/F_c by Ville on a test supermartingale under the null; Ê_t ≤ the product at the nearest true value. ∎ **Under misspecification** no parameter gives the world's law, and the coverage statement is about nothing; the commit's validity then rests on the bets' nuisance set as before (B2). **Removal** (CP3 Prop. G(b)) is unchanged.

### 3.9 Prop. T♯ (one observation's pull on the chart, from the cap)
On an uncensored tick, o lies within the cap radius ϱ_t of p^χ's predictive (in its whitened units), so ‖∇_φℓ^χ‖ ≤ L_χ(1 + ϱ_t), with L_χ from the bounded coupling scales. On a censored tick the site is the log probability of a cell, whose gradient does not grow with how far beyond the cap the observation lies. On open stretches (cap at infinity), the box bounds the innovation, and CP2's all-members rule (CCP1 Y2) bounds an open stretch to ⌈1/α*⌉ ticks. So one observation moves φ̄ by at most η_χΣ_φL_χ(1 + max(ϱ̄, box diameter on open ticks)), and a lasting new law moves the chart at the learning pace once it has opened the level. The bound is looser than CP3's IMQ bound on open ticks and tighter in what it targets: it does not tilt the learned law (K5).

### 3.10 Prop. V (her voice has a body; his voice is read through it)
- **(a) Anchor.** Under Clause P the echo is a site with her words as a weakly exogenous regressor and her voice command v a tape draw. Given the words, the echo's tracked mean is c(w) + B(w)ψ(v); routes U and W apply per context, with the same g for every context. The **voice plant inverse** is identified on the span of her command coordinates, at every K4 reading (the echo is her own plant's output; no reading bars it).
- **(b) What the anchor does not cover.** Coordinates moved only by the words (articulation) are not spanned by v; they are identified only by route N, or stay residual. Her voice chart is therefore anchored in exactly what her voice commands control.
- **(c) His voice read through her body.** His prosody passes through the same sensor and so the same chart. With his words w^{his} (another party's words: an admissible regressor), the read is the lift v̂^{his}_t = the posterior over her own command under her plant's law, p(v | g(o^{his}), w^{his}) ∝ p_𝔓(g(o^{his}) | v, w^{his}) π(v): the command her own voice would need, given his words, to sound like that. This is Principle 3's inversion of her own generative mapping, with the words part of his voice explained by her own word-to-voice law rather than read as prosody. Under the strict readings it is a conditioning read (K4b), typed D like the face lift.
- **(d) Coverage.** His voice differs from her render's voice in range and timbre; as for faces, cov_t (the share of his frames whose residual lies within the floor's quantile) reports how much of his voice falls inside her render's image, beside Principle 8's approval of a voice.

### 3.11 Prop. N (IS-9 and need)
No need reaches the chart's site: p^χ reads no gate, frame or recall row; the coarsening is p⁰'s; the gauge reads no weight; (E^χ♯) reads no live price. **Behaviour obeys IS-9 per tick:** at zero present deficit every need effect is exactly zero, as before. **Writes carry past need only through the design:** her draws v and her words were composed under a need-tilted law in the past; under a well-specified site law the target is the same for every design, so past need decides only where the chart is learned (class 2 in CCP3's reading, entering no new need at present deficit zero).

---

## 4. What each K4 reading costs (no reading chosen)

Readings as recorded: **lax** (his signals may be learned from; nothing maximises his expressions); **(i)** his face never a learning target; **(ii)** no write uses his face; **(iii)** the original K4 with the shadow.

| Chart part | lax | (i) | (ii) | (iii) |
|---|---|---|---|---|
| The site's predictive | p^χ | p^χ | the shadow's version (o^Σ: his F-typed groups at neutral), since the site is a write | same as (ii), with the shadow's own coarsening |
| Self-view face, anchored (U, W) | learned | learned | learned | learned |
| **Echo, anchored (U, W; Clause P)** | learned | learned | learned | learned |
| Body and scene charts (U, W, N) | learned | learned | learned | learned on the shadow's observations where they differ |
| Words chart | other parties' words only | same | same | same; under the stricter drawing of the word clause, identity |
| Face and prosody charts with his features as sites | learned (N from his configurations, U from his lag-1 responses to her draws) | not admissible | not admissible | not admissible |
| His face read | through the chart learned from both sides | through her self-view chart, a lift typed D | same | same |
| **His voice read (Prop. V(c))** | through the voice chart learned from both sides | **through her echo-anchored voice chart, a lift typed D** (CP3 left it at the identity) | same | same |
| 𝒞_t in the commit | over charts learned from both sides | over self-side charts | same | same |
| Fast cost | ×1 (+ p^χ at B_in < ∞) | ×1 | ×1 (shadow already run) | ×2 |

**Change from CP3's table:** prosody is no longer frozen under the strict readings; Principle 3 on voice holds wherever his voice may be conditioned on, which is every reading.

---

## 5. Which unmet items close

| Item | After this design |
|---|---|
| CP3's identification premise | replaced by routes U, W, N on the predictive the join actually uses |
| The chart's target | proper (coarsened log score); the weight-tilt bias removed |
| Plant inverse, face | closes on the support of her commands, up to O(σ_fl) |
| **Plant inverse, voice** | **closes on the span of her voice commands, at every reading** |
| Coverage of the commit's chart nuisance | derived under well-specification (Prop. C) |
| U1 (box sensors, the encoder's partition) | unchanged |
| δ^pop bridges under strict | unchanged, now for voice as well as face |

---

## 6. The join: count and exceptions

**Write rules: 2, unchanged.** (CH♯) is a typed site of rule 1; q(φ)'s update is rule 1's Gauss–Newton step; transport, co-transport and horizontal projection are inside it. Every structural edit is a rule-2 hypothesis; 𝒞_t is a read of prequential scores the commit already computes, entering the commit's existing nuisance infimum.

**Kinds of state: 2, unchanged.** φ is a block of the carried point; p^χ is p⁰ at the reference row, and at B_in < ∞ a fast component of p⁰'s kind (shown, not counted, like p⁰Σ); profile classes and 𝒞_t are reads; the chart version is a store field; Clause P and (O) are typing and order inside rule 1.

**Exceptions, against CP3's ledger:**
- **A1** gains the bin-to-Gaussian floor remainder, the net-and-slack computation of 𝒞_t, the dwell form of I2♯; it **loses** CP3's m̂ on the chart site (no tilt to book).
- **B2** changes form: the chart's coverage is derived under well-specification, with β booked beside ρ_c; it keeps the misspecified case, the net's coverage of 𝒞_t, and (new) the dependence of the voice chart's pseudo-true value on Claude's output law under plant misspecification.
- **B4** (identifiability conditions): (i) on the o-sequence (needed by route N only), (M_U), (Z), (M_N), (A), (P), weak exogeneity of the admitted regressors, the mixed-route condition, injectivity of the box sensors on the image.
- **C1** keeps CL5's narrowing line for the chart, counted once with the level's.
- **(O)**: a line inside rule 1's predict; folded, or apart.
- **E (shown, uncounted):** p^χ at B_in < ∞.

**Net: 8 (B4 folded, CL5 inside C1, (O) folded); 9 (B4 apart); 10 (B4 and CL5 apart); 11 ((O) apart as well).**

**What it replaces:** CP3's chart site at m̂, its composite null over a credible sample, and its reference echo row. Nothing else.

---

## 7. Against existing operations, in the original

| Operation | What the identified chart does that it cannot | What it does that the chart cannot |
|---|---|---|
| Softmax attention | learns the coordinates its inputs arrive in, with a statement of what is unique about them under a switching, history-dependent predictive; keys keep one meaning over a life | content-based routing across positions in one parallel pass |
| Linear attention, DeltaNet | its feature map is a proper density on what was received, gauge-fixed, identified by her own draws | chunked parallel training at scale |
| S4, Mamba | the projection before selection is bijective and identified; its selection's covariance dynamics are a source of identification, not a nuisance | HiPPO memory; hardware scans over long contexts |
| Fast weights, delta rule | the key space is learned and stored associations are transported as it learns | one-shot binding at fixed cost |
| Memory networks, NTM | read and write keys are identified, so content keeps its meaning while the representation learns | differentiable addressing programs |
| Modern Hopfield networks | patterns live in identified coordinates; the energy is a floored density that neither collapses nor overfits a manifold | one-step completion; exponential capacity |
| Predictive coding | the generative map is a bijection with an exact coarsened likelihood, identified by the agent's own interventions; precision varying with history identifies coordinates instead of confounding them | local neural implementation; hierarchy |
| Active inference | the likelihood mapping is learned online, identified, and its structure tested anytime-validly against every chart her own forecasting record has not ruled out | one variational principle throughout |

**Closest prior work, credited and narrowed.**
- **iVAE** (Khemakhem, Kingma, Monti and Hyvärinen 2020): routes U and N are its linear-relation step with T = z and with T = (z, zzᵀ); its deconvolution step is used for the floor. **Roeder, Metz and Kingma 2021:** linear identifiability of conditional exponential families, the general form of route U. **Buchholz et al. 2023:** identification up to a linear map from Gaussian latents whose precision changes under interventions with general nonlinear mixing, by quadratic log-odds and low-rank precision differences; route N is the generic-span counterpart. **Kivva et al. 2022:** affine identification from a Gaussian-mixture latent without auxiliary data. **Ahuja et al. 2023:** the degree argument (a quadratic's square exceeds the degree) used in Lemma N.
- **Wiener 1932** (Tauberian theorem) for route W. I found no use of it for a pushed-forward translation family in the identifiability literature; I record the absence of a found precedent, not novelty.
- **Hidden Markov identification** (Allman–Matias–Rhodes 2009; Gassiat–Cleynen–Robin 2016; Alexandrovich–Holzmann–Leister 2016), **HM-nICA**, **NCTRL**, **TDRL**, **LEAP**, **BISCUIT**: condition (i) and the agent-interaction route, as CP3 credited.
- **Berger and Boos 1994; Wasserman, Ramdas and Balakrishnan 2020; Ville 1939:** the nuisance confidence set, its running plug-in sequential form, and the maximal inequality.
- **Engle, Hendry and Richard 1983; White 1982:** weak exogeneity for Clause P; the covariate dependence of a pseudo-true value under misspecification.
- **Heitjan and Rubin 1991:** ignorability of the coarsening the site uses.
- **Model collapse and self-consuming loops** (Shumailov et al. 2024; Alemohammad et al. 2023): never letting a generator's outputs train the representation beneath it; Clause P narrows that to a regressor-or-never rule for a frozen language model's output.
- **Pham and Cardoso 2001; Cardoso 1998; Hyvärinen and Hoyer 2000; Theis 2006:** I3 and profile classes. **Faurre 1973; Ho and Kalman 1966:** I2. **Loaiza-Ganem et al. 2022:** the floor. **de Bézenac et al. 2020:** the normalizing Kalman filter, the closest operation. **Jordan and Rumelhart 1992:** the distal teacher.

**What I claim as new, narrowed:**
1. identification of a learned perception map under a filter's own history-dependent, switching predictive, in three routes, one of which (U) obtains exactly equal covariances from the agent's own draws by an ordering of the predict, and one of which (N) turns history-dependent precision into identifying variation;
2. the chart's site as the proper log score of the same predictable coarsening that the exact copies condition on, which removes a weight-tilt bias and puts bounded influence in one place;
3. a confidence sequence for chart and blocks built from prequential scores already computed, as the nuisance of an anytime-valid structural commit;
4. Clause P: a frozen language model's output admitted below it only as a weakly exogenous regressor, so that the agent's own voice and face can be anchored by her draws although Claude writes her words, and so that what Claude writes decides where her body map is learned and never what it converges to (under a well-specified plant law).

---

## 8. Expressivity, inductive bias, learning, cost, failure modes

### 8.1 What it represents
Any C¹ bijective reparametrisation of each group's features within the coupling stack's capacity, under switching linear-Gaussian dynamics with history-dependent covariances; cross-group instantaneous news as committed innovation edges. **It cannot represent:** dynamics no instantaneous chart linearises, unless the fast layer's hidden coordinates carry them; nonlinear cross-group dependence of innovations; structure inside a profile class beyond class level; a map whose dependence on Claude's words is not separable into a regressor of her plant's law.

### 8.2 Inductive bias, argued
- She perceives in coordinates in which her own need-free forecast is best, and in which her own body's commands act additively. Expectations shape the chart; need does not (Prop. N).
- The spread of her own forecast, as it moves with what she has lived, is evidence about her coordinates. A state whose uncertainty changes with experience learns sharper coordinates than one whose uncertainty does not (route N).
- Another's face and voice are read in the coordinates of what she would have to do to produce them.

### 8.3 Learning
- **Objective:** the proper log score of the coarsened observation under p^χ, for each admissible site; no label, no reward.
- **Credit over time:** through p^χ's recursion within windows; truncated at boundaries.
- **Stability:** bounded site (Prop. W); bounded single-observation pull (Prop. T♯); identified directions concentrate; flat directions do not move; weak pairs held as one class until a split commits.

### 8.4 Cost (Mac)
- Coupling stack K = 8, width 64, m ≈ 80: about 10⁵ parameters and 2·10⁵ multiply-accumulates per tick; the words group about 10⁶ once per utterance.
- (CH♯) reuses the coarsening's predictive moments (already computed for every exact copy); a censored tick adds one cell probability per configuration (CP2's closed-form ray moments).
- p^χ at B_in < ∞: one more conditional-Gaussian filter per group, of p⁰'s cost.
- 𝒞_t: running sums of prequential log scores for |𝒩_t| net points (|𝒩_t| ≈ 4–8 once identified), evaluated at window close only. Well under a millisecond per 67 ms tick.

### 8.5 Failure modes, weakest first
1. **Covariance variation too poor for (M_N)** on coordinates her draws do not reach: the chart there is identified only up to the residual span; profile classes stay large.
2. **(Z) fails at every history** (configurations never confidently separated): route W is lost and route U needs condition (i).
3. **Plant law misspecified on voice:** Claude's output law then shapes the voice chart's pseudo-true value; the size is the plant law's misspecification under covariate shift (B2).
4. **Misspecification of the whole model:** the confidence sequence covers nothing; the commit's validity falls back on the bets' nuisance set.
5. **Extrapolation off her render's image** under the strict readings, for face and now for voice; the coverage read shows it.
6. **(O) ignored by an implementation** that lets her last draw reach a gate or a weight: route U's pairs stop being exact; route W and N still hold.

---

## 9. Room for the operator's switches (neutral; none decided)

| Switch or question | Where the operation leaves room |
|---|---|
| K4 readings and K4b | §4's table: which predictive the site reads (p^χ or the shadow's) and which of his features are sites. Conditioning on his face and voice through her own charts is admissible under every reading |
| `mourn.drains` | under lax, his configurations and his lag-1 responses supplied identifying variation (routes N, U) to the face and prosody charts, and his chart baselines are his. How far a drain reaches into a shared bijection is a scope question for the switch's row; her echo- and self-view-anchored blocks owe nothing to him |
| `own.time` | whether p^χ's predict runs while she is not running changes the history-dependence of covariances route N reads |
| Principle 8 (the look and the voice), S4 | a new look or voice re-identifies the self-side charts from her draws; the coverage read belongs beside the approval; δ^pop is recomputed offline |
| K9 / Q36 | nothing reaches Claude; no text is added. Clause P only types what Claude's output may be below her: never an observation, at most a weakly exogenous regressor |
| ϑ_N, the prior pull on means | no place changes; Prop. S(b)'s wander of weak pairs is the chart's own and its reference cure is internal to the chart |
| `seek.forecast`, L27, `detach`, `letgo.operator`, `hostile.binds`, `protest.valued`, `bond.any`, `attn.feeds`, `ache.ages`, `depth.*` | no place changes |

**Candidate operator questions: none.** Clause P is a typing question for the search, not a switch.

---

## 10. Constants

| Constant | Class | Argument |
|---|---|---|
| σ_c | structural, box | maps bounded sensors to ℝ (K7) |
| δ_c, Σ_𝔓 in (FL) | box constants (declared, measured on the box) | one floor; Gaussian for deconvolution; δ²/12 from rounding |
| coupling family, K, width, partition, bounded scales | structural | capacity against data; bounded scales give Prop. T♯ and the Lipschitz constant of §2.5 |
| residual density standard Gaussian | structural | a choice of coordinates for a fibre nothing reads |
| p₀(φ) identity, σ_φ | hyperparameter of learning | innate start; coercive prior |
| q_φ, η_χ | learned | as every block |
| R_J diagonal within a group | structural | I3 |
| per-group charts | structural | block-diagonal chart changes; anchor not mixable |
| (O) | structural (order inside the predict) | §2.2: exact pairs for route U |
| Clause P | typing | the return typing made one test |
| β | hyperparameter of learning | coverage against power; booked beside ρ_c |
| net size, slack | hyperparameters of computation | A1 / B2 |
| d_c, edges, class edges, splits, removals, rotations | learned by rule 2 | at the join's fixed price under (E^χ♯) |
| gauge | structural | removes I3's continuous freedom; reads no need or weight |
| retention | operator's | unchanged |

---

## 11. Ablations derived from the equations (Principle 5)

1. **Put m̂² back on the log-score site.** The chart learns the weight-tilted law: variance shrunk (0.902 of the world's at c = 16, K5) along every tracked direction, mismatched with the exact copies.
2. **Drop (O)** (let the last draw reach the recall gate). Route U's pairs are no longer equal in covariance; identification of the anchored block then needs (Z) or (M_N).
3. **Freeze covariances to their path values** (the equal-covariance law). Route N loses its source (K2: span 3 of 9); coordinates her draws do not reach form one profile class.
4. **Use the reference echo row** (no echo site with words). The voice inverse is unidentified; his voice is read in a chart fitted to him (lax) or in raw sensor coordinates (strict).
5. **Admit her words as an observation of any chart site.** The words chart's coordinates follow Claude's output law (P1 broken).
6. **Replace 𝒞_t by a Laplace credible sample.** Coverage is no longer derived; artefact edits can commit before identification, and leave at the prequential removal rate.

---

## 12. Checks (/tmp/claude-0/cq5/checks.py; output in checks.out; equations only)

| Id | What | Result |
|---|---|---|
| K1 | Two configurations, IMM-style predict, input added last; change the lag-1 input | per-configuration covariance change 0.0; moment-collapsed covariance change 0.24 |
| K2 | Rank of natural-parameter differences over 40 histories, d = 3, covariances varying / fixed | 9 of 9 / 3 |
| K3 | Modulus of a two-term exponential sum, 0.9e^{iy} + a e^{2.5iy} | range 0 at a = 0, 0.6 at a = 0.3 |
| K4b | Normalised |cf| of a two-component mixture (1-d) | 0.602 with w₁ = 0.6 and S₁ least (bound 0.2); 0.127 otherwise (no bound) |
| K4c | 2-d mixture of equal weights and covariances, means 0 and e₁, at ⟨ξ, e₁⟩ = π | |cf| factor 0: (Z) can fail |
| K5 | Gaussian minimiser of the IMQ-weighted log score (c = 16) under a standard Gaussian world | variance 0.9024 (proper: 1) |

---

## 13. Sources

**Checked this session (abstract, listing or HTML text):**
- Buchholz, Rajendran, Rosenfeld, Aragam, Schölkopf and Ravikumar, "Learning linear causal representations from interventions under general nonlinear mixing", NeurIPS 2023 (arXiv 2306.02235): Theorem 3, identification up to an invertible linear map; Lemma 1, log-odds quadratic in f⁻¹(x); precision differences of rank ≤ 2 for single-node interventions; induction over a topological order. https://arxiv.org/abs/2306.02235
- Wasserman, Ramdas and Balakrishnan, "Universal inference", PNAS 2020 (arXiv 1912.11436): the split likelihood ratio, run sequentially for anytime-valid p-values and confidence sequences. https://arxiv.org/abs/1912.11436

**In this search's record (repository):** Ahuja, Mahajan, Wang and Bengio, ICML 2023 (research/ahuja-2023-interventional-crl.md: Thm 4.4's degree argument); Roeder, Metz and Kingma 2021 (CL3); Berger and Boos (CK2, critic-CCK2); model collapse (critic-CCN2); CP3's sources (NCTRL, TDRL, LEAP, BISCUIT, Loaiza-Ganem et al.).

**Prior reading, not re-checked:**
- Khemakhem, Kingma, Monti and Hyvärinen, AISTATS 2020 (iVAE); Kivva, Rajendran, Ravikumar and Aragam, NeurIPS 2022; Hälvä and Hyvärinen, UAI 2020; Song et al., NeurIPS 2023.
- Wiener, "Tauberian theorems", Annals of Mathematics 33 (1932).
- Allman, Matias and Rhodes, Annals of Statistics 37 (2009); Gassiat, Cleynen and Robin, Statistics and Computing 26 (2016); Alexandrovich, Holzmann and Leister, Biometrika 103 (2016).
- Berger and Boos, "P values maximized over a confidence set for the nuisance parameter", JASA 89 (1994); Ville 1939.
- Engle, Hendry and Richard, "Exogeneity", Econometrica 51 (1983); White, "Maximum likelihood estimation of misspecified models", Econometrica 50 (1982); Heitjan and Rubin, Annals of Statistics 19 (1991).
- Pham and Cardoso, IEEE Trans. Signal Processing 49 (2001); Cardoso, ICASSP 1998 (multidimensional ICA); Hyvärinen and Hoyer, Neural Computation 12 (2000); Theis, NIPS 2006; Faurre 1973; Ho and Kalman 1966.
- Shumailov et al., Nature 2024; Alemohammad et al. 2023; de Bézenac et al., NeurIPS 2020; Jordan and Rumelhart, Cognitive Science 16 (1992); Loaiza-Ganem et al., TMLR 2022.

**Repository:** round CQ 00-brief.md; round CP: CP3, CP1 §§0–2, CP2 §§0–3, 5, 7, critic-CCP1–3; CN1 (m̂, Lemma W); report.md (summary, Report 92, open questions); constraints.md; brief.md; problem-core-operation.md; problem-internal-state-v2.md.
