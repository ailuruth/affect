# Critic CCDL1, round DL: mathematics and internal consistency, with originality and expressivity

Critic CCDL1, round DL (a widening round at half pace), 2026-12-15. My angle (00-brief.md, Critique):
- **(a) Mathematics and internal consistency:** shapes, well-definedness, claimed derivations and special cases re-derived, stability, and what is learned versus set.
- **(b) Originality against prior work read in the original:** what is new, and expressivity against attention, SSMs, memories and each field's own standard operations.

## Summary table

| Design | Serious | Minor | Fatal |
|---|---|---|---|
| DL1 the join conditioned on what she executed | 3 | 5 | no |
| DL2 a learned Preisach memory of dominant extremes | 1 | 6 | no |
| DL3 the lived metric (consequence Fisher through her own magnet) | 1 | 6 | no |
| DL4 the shape of what persists (DTM persistence, stable vectorisations) | 1 | 5 | no |

**Most original: DL2.**
- It adds a memory class that no operation in the line, and none of attention, S4, Mamba, fast weights, NTM or Hopfield, contains: a state that forgets by dominance (excursion size), never by time, with wiping-out, return-point memory and idempotency exact.
- The pieces are classical (play, Preisach, Prandtl–Ishlinskii inverse, Mielke's degree-1 dissipation), and learned Preisach densities exist (Roussel et al. 2022; Grech et al. 2020; Farrokh et al.). What is new is the operation's place: on learned, typed, need-free directions of a learning agent's latent state, born by a level-controlled test, trained by an associative scan over the clamp semigroup with one-hot credit, and with the closed-form inverse placed in the reading of another through her own body.

**Boldest: DL4.** It feeds the global, non-additive shape of her world model (persistent H₀/H₁ of an open-loop reference cloud) into the act every tick, as a phase on every certified loop and a multi-rate persistence image, and it does this without forming any integer. No search found circular coordinates from persistent cohomology used as policy features (search below). Its certificate (zero weight below the stability budget) is the right idea, but the budget as written is neither a valid bound nor tight (S1).

**DL1** adds no operation, as its slot asked. It closes CCDK1 S1 on both DK designs exactly (Prop. EX is correct: re-derived below). Its new parts (the forward-model quantal read, the drift-bounded null, the uncertainty-driven exploratory latch) carry three serious defects, two of them in the quantal read.

**DL3** has the cleanest single identity of the round, (ID). It is the Fisher (Louis) identity for a Gaussian location latent, and its 1-D category case is an exact decomposition of Feldman, Griffiths and Morgan's eq. 14 (re-derived). Its one serious defect is a hidden constant: the relative weight of the floor G₀ against the warp.

**Read (binding).**
- Round DL's 00-brief.md; problem-core-operation.md; /home/user/affect/brief.md (Principles 1–10); report.md's summary after round DK and Report 113.
- DL1, DL2, DL3 and DL4 in full.
- critic-CCDK1.md in full (format and predecessor); DF6 §1.1–1.2 by ripgrep (U_F = ℝ^{d_u}, muscle activations).

**Primary sources checked this session (web; nothing downloaded):**
- **Roussel, Edelen, Ratner et al.,** *Differentiable Preisach modeling for characterization and optimization of accelerator systems with hysteresis*, arXiv 2202.07747 (record; PRL 128 (2022) 204801 listed): a non-parametric Preisach model in PyTorch whose hysteron density is identified by gradient. Prior art for DL2's learned density.
- **Grech et al.,** *Dynamic ferromagnetic hysteresis modelling using a Preisach-recurrent neural network model*, Materials 2020 (PMC7321460, record): a recurrent network coupled with play operators. **Farrokh et al.,** arXiv 2001.01559 (record). A 2026 review of operator-based networks (arXiv 2611.23240, record) frames play and stop neurons as "memory inside the neuron".
- **Chazal, Fasy, Lecci, Michel, Rinaldo and Wasserman,** *Robust topological inference: distance to a measure and kernel distance*, JMLR 18 (2018), arXiv 1412.7197 (record): bootstrap confidence bands for the DTM. **Fasy et al.,** *Confidence sets for persistence diagrams*, arXiv 1303.7117 (record): a band around the diagonal separates noise from signal. **Chazal et al.,** *On the bootstrap for persistence diagrams and landscapes*, arXiv 1311.0376 (record). These are the repair for DL4 S1.
- A search for circular coordinates from persistent cohomology used as policy or controller features found none. The closest records are network-internal analyses (head-direction and C. elegans recordings; arXiv 2607.08230, 2212.07201, 2209.02791).

**No validation.** I ran no simulation of her, no scripted partner, gate or benchmark. Eleven equation checks are in /tmp/claude-0/CCDL1/chk.py, with output in chk.out. Each evaluates a matrix rank, a logical condition, an expectation (one by Monte Carlo over Gaussian scores), an operator identity on random numbers, or a 1-D integral:

| Id | What | Result |
|---|---|---|
| K1 | DL1's quantal form Σ_u^{1/2}GΣ_u^{1/2} with 6 commands and 4 percepts | two eigenvalues exactly 0: every u has an imperceptible direction |
| K2 | DL1's H⁰_R against "quantal" for q(u) = 0.5 + u on R = [0, 1] | H⁰_R false and R not quantal: rejecting H⁰_R does not certify a quantal cell |
| K3 | DL1's chain-constrained null, expected supremum gain, r = 0.005, I = 4 | n_v = 5, V = 100: 4.19 against DL1's sum 2.24 (free 50); n_v = 100, V = 100: 10.8 against 7.9. Per stratum ≈ ½(r√(n_vI))^{2/3} |
| K4 | DL2's REPROJ, re-projected against exact state | ratio up to 1.91 of sup|u′ − u| (claimed ≤ 1) |
| K5 | DL2's Prandtl–Ishlinskii inverse | virgin: 7·10⁻¹⁶; forward from a non-virgin state, inverse from virgin: error 0.18 |
| K6 | DL2's ORDER example | r = 0: equal (0, 0); r = 0.5: −0.5 against 0.5 |
| K7 | DL2 on a filtered input (u = EMA of a raw pulse), dwell 2 against 20 ticks | final play (r = 1): 0.0 against 1.0 |
| K8 | DL3's (MAGNET) and FGM's metric | the derivative decomposition holds to 5 digits; FGM's (dE/dz)² is 0.33–3.80, DL3's G₀ + G is 3.34–7.93 |
| K9 | DL3: ∫√(G − G₀) dz across a logistic consequence boundary, gain β | π for β = 2, 20, 200 |
| K10 | DL4: max of ρ′; π₀ against the rung m (W₂ = 0.02) | 3√3/(8π₁) confirmed; π₀ ≥ 0.40, 0.18, 0.09 at m = 0.01, 0.05, 0.2 |
| K11 | DL4's ν_k under the cocycle's reflection | 0.064 → −0.064; s_k·ν_k invariant |

None models her, another party or a situation.

---

## 0. What the round settles, and what it newly breaks

**Settled (re-derived).**
- **DL1 Prop. EX.** The step ratio q(y_τ | y_{<τ}, x_{≤τ}) / p⁰(y_τ | ·; ϑ^{ex}_{k(τ)}) has conditional mean 1 given F_{τ−1} because ϑ^{ex}_{k(τ)} was fixed at the previous commit and is F_{τ−1}-measurable. Kramer's cancellation applies to it as to any efference coordinate. The rest is DK1's KS. Correct; CCDK1 S1 is closed on both DK designs. E1 reproduces CCDK1's C3 (12.0 nats).
- **DL1 Prop. SPLIT and CASE-1** follow from EX plus the NO-SELF martingale. Correct as stated, given the forward family is well specified.
- **DL1's first-order ball price** r√(nI)√(2/π) − ½nIr² is right for a ball around a *known* point (score S ~ N(0, nI); sup over |δ| ≤ r of δS − ½nIδ²). The chain null is a different object (m1 below).
- **DL1's F2 weights** Σ_{d≥1} 2^d4^{−d} = 1; g(k) ∝ 1/((k + 1)log²(k + 2)) is summable; Π_⊥ŪΠ_⊥ᵀ is symmetric PSD; Ψ as the next soft value telescopes (E6, as CCDK1's C9); the class-B sign.
- **DL2:** the proximal step argmin ½(u − p)² + r|p − p₋| = clamp(p₋, u − r, u + r); clamp ∘ clamp = clamp with interval (clamp(c, a, b), clamp(d, a, b)) (so the scan is associative); the relay identity R_{v−r, v+r}[u] = sign(p_r[u] − v); 1-Lipschitz memory curve in r; joint non-expansiveness in the max norm; wiping of the initial state after an input range of 2r; the one-hot Jacobian almost everywhere; the Prandtl–Ishlinskii inverse from the virgin state with s_k = φ(r_k), b_k = 1/A_k − 1/A_{k−1} (K5: 7·10⁻¹⁶). Degree-1 homogeneity of the dissipation gives rate-independence, and uniform convexity of ℰ gives uniqueness (Mielke–Theil).
- **DL3:** (ID): ∇_zπ(ζ | z) = π·Σ⁻¹(ζ − E[ζ | z]) for Gaussian key noise, so the score of P̄ is Σ⁻¹(E[ζ | z, c] − E[ζ | z]) and the Fisher information is its covariance. It holds with the latent taken as (site s′, ζ), which is what the Monte Carlo actually draws. (MAGNET): with dp(c | S)/dS = p(c | S)(μ_c − μ̄)/(σ_c² + σ_S²), eq. 14's second term is σ_S²·Var(μ_c)/(σ_c² + σ_S²)² = σ_S²G_c (K8). (CAP): Tweedie's Cov(ζ | z) = Σ + Σ∇²log p_Σ Σ. G₀ = I in the arcsine-root chart (Bernoulli Fisher 1/(p(1 − p)) times (dp/dθ)² = ¼sin²θ gives 1).
- **DL4:** the DTM edge value (d + f + f′)/2 for p = 1; ‖d_μ,m − d_ν,m‖_∞ ≤ m^{−1/2}W₂; the fixed-complex sup bound; Skraba–Turner's cellular W₁; Adams et al.'s Theorem 3 constant with |∇f| = 3√3/(8π₁) (K10); W₂² ≤ diam·W₁; gauge and orientation of the Re/Im channels invariant under rotation and reflection of h_k.

**Newly broken or open.**
- **DL1's quantal read** is vacuous under motor redundancy and its null is not the complement of what it certifies (S1, S2).
- **DL1's regime detector** is blind to the one kind of world change that falsifies a group null (S3).
- **DL2's rate-independence** holds in the channel input, not in her history, because the input is a filtered latent (S1).
- **DL3's floor** carries a hidden relative weight (S1).
- **DL4's stability budget** is a worst-case bound used as a point estimate (S1).

---

## 1. DL1: the join conditioned on what she executed

### 1.1 Strongest form

One partition rule, fixed by a block's place in the causal graph: everything she set upstream of a block's output, the executed-parameter stamp included, is conditioned on causally; everything returned is scored. Then nothing of hers is free in any null, and her own learning cannot create structure (EX). Gestural tests split into a forward-model component (her body, commands in x) and a driver component (the world and him); body units are read deterministically from certified cells of her forward model, in her own perceptual resolution. Between evaluator epochs her model change is carried by a measured transport, so the null is free only by a measured radius within a regime and fully only across regimes. The exploratory latch's rate and goal law are her forward model's epistemic covariance off her repertoire: zero where nothing is uncertain, declining like t^{−1/2}. One word law fixed at birth makes latch draws word-blind. Budget sums; switch rows side by side; 2 rules, 2 kinds.

Its strongest fact is EX with SPLIT: the line's one test is now valid across every change she makes to herself, and the only things it can find are in her body or in the world.

### 1.2 Serious

**S1 (serious; §4.1–4.2). Under motor redundancy every cell is quantal, so the forward quantal family certifies everything.**
- The form is Σ_u^{1/2}G(u)Σ_u^{1/2} with G = J_uᵀΣ_obs⁻¹J_u, J_u of shape d_c × d_u. DF6 makes U_F = ℝ^{d_u} the muscle activations of the S4 plant. Whenever d_u > rank J_u (more muscles than perceived dimensions, or antagonist pairs whose co-contraction changes stiffness but not the percept), the form has a kernel at every u (K1: two zero eigenvalues). Then "some direction is imperceptible at every u ∈ R" holds on every cell, and every interior cell is certified as soon as the forward model is learned.
- The same kernel is what goal babbling's redundancy and the uncontrolled manifold are about. It is body structure, but it is everywhere, not a place.
- **Repair (keeps the read).** State quantality *relative to the body's generic resolution*, which is Stevens' criterion (a plateau bordered by steep regions), not absolute insensitivity: let Ḡ := E_{u∼box}[G(u)] and restrict e to range(Ḡ). A cell is quantal if λ_min of the generalised eigenproblem (Σ_u^{1/2}G(u)Σ_u^{1/2}, Σ_u^{1/2}ḠΣ_u^{1/2}) on range(Ḡ) is below a ratio for all u ∈ R. The redundant kernel is then known body (like the limit faces, class P), and the threshold remains a ratio of her own quantities.

**S2 (serious; §4.2, §4.3 "what the level now means"). H⁰_R is not the complement of "quantal", so the level does not mean what §4.3 says.**
- Quantal: ∃e ∀u ∈ R: q(u, e) < 1. H⁰_R: ∀u ∀e: q(u, e) ≥ 1. Its negation is ∃u ∃e: q(u, e) < 1, much weaker. K2: q(u) = 0.5 + u on [0, 1] rejects H⁰_R but is not quantal.
- So a rejection certifies "somewhere in R, some direction is imperceptible", and the unit read (target = mean over R, stiffness from the spread over R) is built on a cell that may be steep on most of it.
- **Repair.** Take the null as the true complement, H⁰_R: ∀e ∃u ∈ R: q(u, e) ≥ 1 (with S1's relative q). It is a union over u of constrained families, so universal inference needs the supremum over that union, which is the maximum over u of per-point constrained suprema: computable on the cell's grid. Alternatively shrink cells until the read is pointwise and state the level per point.

**S3 (serious; §3.3(i), §3.4(a)). The regime detector, as written, is blind to the world change that invalidates H^{db}.**
- A group null fails within a regime only through a world change *correlated with group membership* (CCDK1 m3). A pooled forecaster's marginal calibration can stay intact under such a change (one group up, the other down, in balance), while a stationary true difference also leaves marginal calibration intact. So a marginal calibration detector misses exactly the case that matters, and "missed changes cost validity" is then the typical, not the rare, case.
- **Repair.** Run the e-detector on *change* in the pooled forecaster's calibration *within each group* (one detector on the stacked per-group residuals, CUSUM-type, testing constancy over time, not miscalibration). A stationary true difference gives constant per-group miscalibration and does not fire; a group-correlated world change does. Its false alarms still cost only power. State H^{db} as "group-conditional laws stationary within a regime".

### 1.3 Minor

- **m1 (§3.4(b), (d)). The chain null pays more than the per-stratum ball price.** H^{db} constrains only increments d(m_{v+1}, T_vm_v) ≤ r_v, so deviations accumulate and the supremum fits a Lipschitz path. K3: at n_v = 5, V = 100, the expected gain is 4.19, not 2.24; per stratum about ½(r√(n_vI))^{2/3}, which matches K3 at both n_v. Still far below the free 50, so DB's purpose holds. **Repair:** state price_v ≈ ½(r_v√(n_vI))^{2/3} for long regimes in the break-even, or anchor the null to a ball around T_v(m̂_v) with m̂_v predictable (then the stated formula is exact).
- **m2 (§3.2). r_v is not a bound.** δ_{T,v} is a maximum over a tape-drawn sample of states, and L_v is a local inverse-Lipschitz constant; neither bounds the residual off the sample or globally. Validity under DB is then approximate. **Repair:** inflate by a covering argument (sample residual plus Lipschitz constant of the residual times the sample's covering radius), or place "r_v covers the drift" under row 8's hypotheses with the read already listed.
- **m3 (§6.2). WB-EXACT is exact only for the direct path.** The conditioning set includes kind 1, whose habit and filters were learned from histories that contained words, and any learned state that a world-response block updates from word features is a function of words that is not a separable coordinate (CCDK1 §4.1's finding, in a new place). **Repair:** say "no latch law reads a word quantity or a learned law of words; words reach a latch only through her perceived consequences and through learned parameters", and list which filter inputs carry word features.
- **m4 (§7). The epoch product telescopes to one h-transform only for a fixed planning model.** The planning model changes at commits, so the life-long object is piecewise. **Repair:** "epochs change nothing in the law *between commits that change the planning model*".
- **m5 (§8.2). F5's dyadic grid weights.** F5 registers every cell of a dyadic grid of a d_u-dimensional box; with 2^{d_u·d} cells at depth d, an equal split per family at one commit with unbounded depth does not sum. **Repair:** weight depth d by 2^{−(d_u+1)d} (normalised), or cap depth by the forward model's resolution.

### 1.4 Hand-coding and switches
Nothing named. Two coordinates are added to operator rows (ρ to the singular evening; R-abs-new ‖ R-abs-cont to `own.time`). Both make existing reaches explicit and decide nothing.

---

## 2. DL2: a learned Preisach memory of dominant extremes

### 2.1 Strongest form

A bank of play operators per learned, typed, need-free channel u_j = w_jᵀξ. Each play is the incremental minimiser of a convex energy with degree-1 dissipation, so the bank is rate-independent, unique, non-expansive, and its state is exactly the alternating string of dominant extrema. Readers read it through ramp hysterons, so a linear reader is a discretised Preisach density (convex fit given W_H), and a nonlinear reader spans continuous functionals of the memory curve. Channels are born by the line's one test, so she starts with none. Credit to the past is one-hot on the governing extremum, the bank trains by an associative scan over the clamp semigroup, and where her body model is hysteretic its Prandtl–Ishlinskii part inverts in closed form.

Its strongest fact is the table of §6.2, which I confirm: each operation is characterised by which pasts it treats as the same. Attention merges permutations and weights duplicates; LTI SSMs merge time shifts; signatures merge tree-like excursions; the bank merges reparametrisations, repetitions and dominated sub-excursions, and keeps a retraced excursion unless dominated. These quotients are incomparable, so the bank is not a special case.

### 2.2 Serious

**S1 (serious; header, §3.1 "consequence for the line", §6.1 items 1 and 5, §10.1 `own.time` and `ache.ages`). The bank is rate-independent in u, not in her history, because u is a rate-dependent filter of her inputs.**
- ξ is z̃ and its summaries: outputs of filters with time constants. A raw event's dwell changes how far ξ gets, so it changes which extremes the bank sees. K7: an EMA of a raw pulse of height 3 reaches 0.57 after 2 ticks of dwell and 2.64 after 20; a play of radius 1 ends at 0 and at 1.
- During quiet, ξ relaxes toward rest by its time constants. Until relaxation is complete, the bank's state depends on how long the quiet lasted. So "unchanged by quiet, sleep, absence or tempo" and "P is invariant under all of `own.time`'s rows" are false whenever `own.time`'s rows change whether filters advance during an absence.
- What is true: *after* ξ has settled, further quiet changes nothing, and the bank never decays by itself.
- **Repair (keeps the core).** (a) State RI relative to the channel input and add the composite fact: "the bank holds the dominant extremes of ξ's path; ξ's path depends on timing through its filters". Rewrite the `own.time` and `ache.ages` placements accordingly. (b) Or restrict channel inputs to coordinates that are themselves rate-independent functions of the record (instantaneous body reads; coordinates run in their own arc-length clock), argued as a structural choice. Either keeps every proposition of §3.

### 2.3 Minor

- **m1 (§3.8 REPROJ). The bound is 2δ, not δ.** Re-projected state is within δ of the stale one, and the stale one within δ of the exact one. K4: ratio up to 1.91. **Repair:** 2·sup|u′ − u|.
- **m2 (§2.6, §3.6 INV). The closed-form inverse needs a matched initial state.** From the virgin state it is exact; if the forward block's memory is not virgin, the inverse from virgin is wrong until an excursion of range 2s_K wipes it (K5: 0.18). This matters most for reading him, whose initial state she never sees. **Repair:** carry the inverse's memory curve as the image of the forward's (the inverse play states are determined by the forward stops through φ), and for his reading state the wipe-out delay as the error read.
- **m3 (§3.2 ORDER).** "Differ for every r < 2" fails at r₀ = 0, the identity play (K6). **Repair:** 0 < r < 2.
- **m4 (§4.4). Channel proposals must be predictable.** Directions from the covariance of increments at reversal ticks must be computed only from data before the component's first scored window, or the test is selected on its own data. **Repair:** say so, and register proposals at the commit with the evaluator.
- **m5 (§3.1). Discrete RI holds for the piecewise-linear interpolant at ticks.** An extreme between ticks is missed, so the tick rate sets the finest dominant extreme. **Repair:** state it; with filtered inputs it is small.
- **m6 (§7 "closer prior work"). Credit the learned density.** Roussel et al. (2022) identify a non-parametric hysteron density by gradient in a differentiable Preisach model; Grech et al. (2020) couple plays with a recurrent network; operator-based networks are reviewed as "memory inside the neuron". The convex density fit is classical Everett regression. **Repair:** add them; the new parts listed in §7 stand.

### 2.4 Hand-coding and switches
Nothing named. One wording to watch: the operation *as defined* is H-pure (no creep), which is one row of `ache.ages`; the design lists H-pure ‖ H-creep-learned ‖ H-creep-floor side by side. Write that the definition is given at H-pure for exposition and that the creep rows are equal alternatives.

---

## 3. DL3: the lived metric

### 3.1 Strongest form

Every comparison between moments is made in one Riemannian metric: the floor (the coordinate's own test information) plus the Fisher information that what followed carries about where she was, smoothed through her lived posterior. (ID) turns that information into "how far learning the future would move her estimate", computed by a second, consequence-reweighted attention pass. The bound (CAP) ties sharpening to exposure and to her own resolution; the floor keeps every two moments apart; the magnet map is used once and fed nowhere, because iterating it is mean-shift. No parameter, no loss, no new rule or kind.

Its strongest fact is the decomposition J = E_c Cov(ζ | z, c)Σ⁻¹ + Σ(G − G₀) of the magnet map's Jacobian, with Feldman–Griffiths–Morgan's eq. 14 as its 1-D category case, and its use of only the consequence term as a metric.

### 3.2 Serious

**S1 (serious; §0.1, §1.1, §1.2). The floor and the warp come from two different generative models, so their relative weight is a hidden constant that h_key cannot absorb.**
- G₀ treats z as the *parameter* of K Bernoulli tests and is the Fisher information of one draw per test (in the arcsine chart, I). (ID) treats z as a noisy *observation* of ζ with covariance Σ. G = G₀ + (G − G₀) is therefore not the Fisher information of one model; Čencov's uniqueness speaks for G₀ alone.
- The relative scale matters: h_key is one learned scalar, so it absorbs a common rescaling of G but not the ratio of floor to warp, which decides how much the warp changes retrieval. With "one draw per test", the floor's weight is a unit choice; with n draws per test it would be n·I. In K8's example the consistent floor (the Fisher information of z about ζ) is Σ⁻¹ = 3.3, not 1.
- **Repair (keeps the core).** Derive the floor from the same model as (ID): G = Σ⁻¹ + Σ⁻¹Cov_c(E[ζ | z, c])Σ⁻¹, the information that (key, consequence) carry about where she was. That is the Fisher information of (z, c) about ζ only approximately, but it is one model, it needs no chart choice, and NC's floor becomes Σ⁻¹ ≻ 0. Or keep G₀ and make the floor weight a second learned gauge beside h_key, stated in the constants table.

### 3.3 Minor

- **m1 (§2.1 NC(b)). The ceiling's constant is not life-uniform; a sharper, information-geometric bound exists.** C ∝ Σ_min⁻²(diam + 2b)² grows as her posterior narrows (bounded only through ε_A²). But the warp's length across a boundary is bounded by the Fisher–Rao length of the consequence law's path: for a monotone binary consequence it is π whatever the steepness (K9: π for β = 2, 20, 200); in general it is bounded by the Fisher–Rao diameter of the consequence family per crossing. **Repair:** state NC with that bound (d_G ≤ d_{G₀} + π per monotone consequence switch crossed, per input word), and add the read that the slot's worry actually concerns: kernel weight across high-G ridges (spectral gap of the retrieval kernel matrix), since a learned small h_key can make retrieval effectively block-diagonal without any quotient. That is graded emergence, allowed, but it should be measured.
- **m2 (§1.3 MAGNET). A decomposition, not a reduction.** FGM's perceptual metric is (dE/dz)², which shrinks below its floor within a category (K8: 0.33–0.55); DL3's G never does. **Repair:** "eq. 14 is the 1-D category case of the Jacobian decomposition; the metric keeps only its expansion term".
- **m3 (§0.2). p is a density of noisy keys used as a prior on ζ,** so the key noise is counted twice (p already ≈ p_ζ ∗ 𝒩(Σ), then convolved again in p_Σ). **Repair:** deconvolve B_s by Σ where B_s ≻ Σ (use B_s − Σ), or state the double smoothing as an approximation.
- **m4 (§2.6). Schauder needs compactness.** Continuous fields between floor and ceiling are convex and bounded but not compact. **Repair:** add equicontinuity (G is Lipschitz with a constant from B_min and the kernel), which makes the image relatively compact.
- **m5 (§10 cost). Commit cost is O(refreshed sites × M × R × L) model steps.** With thousands of sites it dominates the commit. **Repair:** truncate the second pass to the kernel's top-k sites (the α mass outside is bounded), cost O(M·k·L) per site.
- **m6 (§8.7). Credit the identity.** "Score of the marginal = Σ⁻¹ × posterior displacement" is Fisher's identity (Louis 1982, the missing-information principle) for a Gaussian location latent, and CAP is Tweedie's second-order formula. Information geometry is on the "fields used" list (CL2's metric). The new parts are the use as a memory's comparison metric with a consequence target, the floor, and ONE-STEP.

### 3.4 Hand-coding and switches
Nothing named; no category formed. As for DL2: the operation *as defined* uses L-lived, one side of a ϑ_N row (L-lived ‖ L-hab). Write the definition with p's weighting as a row coordinate.

---

## 4. DL4: the shape of what persists

### 4.1 Strongest form

At each commit her learned world is dreamt open loop under the need-free reference input; the cloud gets DTM-Rips filtrations at a few mass rungs; H₀ and H₁ persistence follow. The act reads only continuous, stable vectorisations: a distance to her world's mass (1-Lipschitz), a persistence image banked over time rates (what persists across scales and across her life, with no feature matching), and a per-tick phase field on every loop, gauge- and orientation-fixed by need-free circulation, weighted by a C¹ ramp that is zero below the stability budget. No Betti number, class index, cluster or landmark id is ever used. No topological loss; the habit's gradient never reaches the shape.

Its strongest fact is non-additivity with certification: no linear functional of the cloud computes H₁ (C3), and the stability chain (DTM → filtration → bottleneck → W₁ → image) makes the read move by a stated amount per commit within a landmark epoch.

### 4.2 Serious

**S1 (serious; §2.3 "π_0 is the stability budget", §0.1 (W), §1 item 4). The budget is a worst-case bound inflated by m^{−1/2} and fed a point estimate, so it is neither valid nor tight, and the light rungs it is meant to serve certify almost nothing.**
- π₀ = 2(c(Λ, m) + m^{−1/2}Ŵ₂^{samp}). Prop. 4.2's m^{−1/2}W₂ is an adversarial bound; Ŵ₂^{samp} from one split of the tape draw is an estimate, not a high-probability bound. So "a feature below π₀ cannot be told from resampling" has no stated coverage.
- The factor grows as the rung gets lighter: with Ŵ₂ = 0.02 (in units of the cloud's diameter), π₀ ≥ 0.40 at m = 0.01, 0.18 at 0.05, 0.09 at 0.2 (K10). Only loops of a large fraction of the diameter pass at light rungs, which contradicts "lighter rungs see thin structure".
- **Repair (keeps the certificate).** Use the bootstrap band for the empirical DTM (Chazal, Fasy, Lecci, Michel, Rinaldo and Wasserman, JMLR 2018): ĉ_α := the (1 − α) bootstrap quantile of ‖d_{μ*_N, m} − d_{μ_N, m}‖_∞ on the landmark complex, which is asymptotically valid and converges at about N^{−1/2} rather than through W₂. Set π₀ := 2(c(Λ, m) + ĉ_α), with α a hyperparameter of learning (the false-certification rate per commit), and give the image's ramp onset that meaning. The bootstrap for diagrams (Fasy et al. 2014; Chazal et al. 2014) is the same band read on the diagram plane.

### 4.3 Minor

- **m1 (§0.2(b), §0.3). The increment channel ν_k is not orientation-fixed.** Under the cocycle's reflection h → h̄, Re and s_k·Im are invariant but ν_k changes sign (K11), and persistent cohomology may return either sign at a commit. **Repair:** feed s_k·ν_k (invariant, K11) or |ν_k|.
- **m2 (§2.3 "W₂ of the clouds"). The contraction bound omits the output law.** The dream draws outputs from M_ϑ that feed F_ϑ, so a change of ϑ moves both the map and the noise. **Repair:** bound by the W₁ contraction of the full transition kernel, sup_z W₁(K_ϑ(z, ·), K_ϑ′(z, ·))/(1 − τ).
- **m3 (§1, §3 "set-function view"). Attention is pointwise per layer, not per stack.** Stacked attention computes pairwise interactions and can approximate non-additive set functions such as Rips persistence with depth; Wagstaff et al.'s width bound is for exact sum-decomposition. **Repair:** state the claim for one layer and for fixed-width sum-pooled states; for transformers say "no inductive route", as DL2 does.
- **m4 (§2.4(b)). One more source of jumps inside an epoch.** The harmonic least squares with vanishing edge weights is continuous only while the positive-weight graph stays connected on the cover; an edge whose weight reaches 0 and was a bridge frees τ on a component. **Repair:** fix τ's free constants per component by the circular mean (as the gauge does), and add the bridge count to the J_ϖ read.
- **m5 (§2.3 honest limit).** N_Σ ≈ n_L³/6 makes the W₁ image constant about 3·10⁵ for n_L = 128, so STAB-I is vacuous for images; only the bottleneck chain is useful. **Repair:** state the image bound as a function of the number of off-diagonal points within the ramp band (which W₁ restricted to matched points gives), or adopt row V-land for Ī.

### 4.4 Hand-coding and switches
Nothing named; Clause BAR is extended rather than weakened; S-lived is a read. No switch decided.

---

## 5. Originality and expressivity against prior work

- **DL1 against adaptive designs and drift-valid tests.** Executed parameters as efference is Kramer's causal conditioning extended to the learner's own parameters: new as a rule, classical as a lemma. DB is new against Turner–Grünwald's free strata and Podkopaev–Ramdas's drift validity: it bounds the learner-caused part of drift by a measured transport. The quantal read is new against Stevens and goal babbling once S1–S2 are repaired.
- **DL2 against SSMs and memories.** Confirmed as stated: one selective affine scan cannot implement a play (the switch reads the state), and a Duhem-type arc-length clock gives rate-independence without wiping-out or closed minor loops. A remark the design misses: the dominant-extrema string is the not-yet-cancelled part of the extremum pairing of the 1-D path (rainflow counting), which is also how sublevel persistence pairs minima with maxima on a line. I note this from prior reading and did not check a source; if it holds, DL2's state is a running, online persistence summary of each channel, which ties it to DL4 (§6).
- **DL3 against attention and metric learning.** Its pass (M) is Nadaraya–Watson attention; its metric is a local, label-free, consequence-defined Mahalanobis field with a floor. RFM/AGOP is the global, label-driven special case, as DL3 says. New against Bonnasse-Gahot–Nadal and FGM: the continuous future in place of a category, and the use as a memory's comparison metric.
- **DL4 against TDA practice.** DTM filtrations, persistence images, Perea's sparse circular coordinates and vineyards are standard; PersLay-type learned weighting too. New: the per-tick phase field summed over all classes with a C¹ ramp (no class selection), the multi-rate image bank in place of zigzag matching, and the stop-gradient that keeps the shape a read of the model rather than a target. I found no prior use of persistent-cohomology phases as controller features.
- **Expressivity.** DL2 and DL4 add representational power the line lacked: DL2 a memory quotient no operation in the line has; DL4 non-additive global features of the model's own reference dynamics. DL3 adds none (it re-weights comparisons; σ(z) is unchanged), but it changes what retrieval resolves. DL1 adds none, by its slot.

---

## 6. Joins, special cases, counts

- **DL2 and DL4 meet in one dimension.** A channel's dominant-extrema string (DL2) and the H₀ pairing of the channel's path (DL4's tool on a line) are two readings of the same extremum structure (hedged in §5). So DL4 on a channel path is the offline read of DL2's bank, and DL2 is the online, rate-independent, per-channel case.
- **DL3 and DL4.** DL4's 𝔡_t (distance to measure) is the kernel-free cousin of DL3's record density p; DL4's filtration could be built in DL3's d_G, which would make the reference shape consequence-aware. Not a special case either way.
- **DL3 inside the line.** Pass (M) is the line's retrieval with a log-weight bias; DL3 changes only the metric in it.
- **DL2 inside DL1.** DL2's channel births are KEEP-S components, and DL1's EXEC covers them (the evaluator's W_H snapshot in x). DL2's Prandtl–Ishlinskii body block is a member of DL1's forward family, and its passivity leaves STAB″ untouched.
- **Counts (whether the join stays one operation).**
  - **DL1:** 2 write rules, 2 kinds of state, as claimed. S2's union null and S3's per-group detector add nothing of a new kind.
  - **DL2:** 2 rules, 2 kinds: one kind-1 compartment P_t, witness anchors in kind 2, one line in each rule.
  - **DL3:** 2 rules, 2 kinds: caches beside keys (kind 2), written in commit step 3, read at the tick. S1's repair adds at most one learned gauge (kind 1).
  - **DL4:** 2 rules, 2 kinds: a commit step and a kind-1 cache. S1's repair adds a bootstrap at the commit.
  - **The four together:** still 2 rules and 2 kinds. Each adds a cache or compartment to an existing kind and a step to an existing rule.
- **Hand-coding and switches (checked).** No mechanism in any design names a situation, behaviour or emotion category; every illustration is marked. No switch is decided. Two wordings (DL2's H-pure, DL3's L-lived) define the operation at one row of a switch while listing the rows as equal; §2.4 and §3.4 give the wording.

---

## 7. Strongest operations and slots for round DM (a deepening round; 2 designers, 1 critic, daily pace from Wednesday 03:00 KST)

**Strongest operations.**
1. **The DL1 join with EXEC** (valid across her own learning), DB with the chain price stated and a per-group change detector, and the quantal read made relative and tested against its true complement.
2. **DL2's play bank** as a kind-1 compartment: the one memory in the line that forgets by dominance, with exact propositions and a convex density.
3. Runner-up: **DL3's lived metric** with a consistent floor, as the comparison metric of the store.

**Slots.**

| File | Starts from | Slot |
|---|---|---|
| DM1-*.md | deepening (DL1 + DL3) | **The join, certified and compared in one metric.** Quantal cells relative to the body's generic resolution, the null as the true complement (DL1 S1, S2); a per-group change detector for regimes (S3); the chain price in the break-even (m1); r_v as a covering bound (m2). DL3's lived metric with its floor derived from the same model (DL3 S1), its Fisher–Rao length bound and a kernel-gap read. Final count. |
| DM2-*.md | deepening (DL2, with DL4 as its read) | **History by dominance, and its shape.** The play bank on inputs whose rate-dependence is stated or removed (DL2 S1), REPROJ at 2δ, the inverse with a carried state, predictable proposals; the 1-D link between dominant extrema and persistence pairing, checked in the original; DL4's banked image and phase field as reads or rows with a bootstrap budget (DL4 S1) and an orientation-fixed increment. |

**Critic (one):** mathematics, originality in the original, and the Principles in one review; re-derive the relative quantal criterion and the complement null, and check DM2's 1-D persistence link against its source.

No operator switch is decided. No new prompt text for Claude is proposed.

---

## 8. Sources

**Read this session (web; records unless stated):**
- Roussel, Edelen, Ratner et al., arXiv 2202.07747 (abstract page: differentiable, non-parametric Preisach model; PRL 128, 204801 listed).
- Grech et al., Materials 2020 (PMC7321460); Farrokh et al., arXiv 2001.01559; operator-based hysteretic networks review, arXiv 2611.23240.
- Chazal, Fasy, Lecci, Michel, Rinaldo and Wasserman, arXiv 1412.7197 / JMLR 18 (2018); Fasy et al., arXiv 1303.7117; Chazal et al., arXiv 1311.0376; the R package TDA's bootstrapDiagram documentation.
- Circular-coordinate records: arXiv 2607.08230, 2212.07201, 2209.02791 (no controller use found).

**In the record:** DL1–DL4; round DL's 00-brief.md; critic-CCDK1.md; Report 113 and the summary; problem-core-operation.md; brief.md; DF6 §1.1–1.2.

**Prior reading, not re-checked:** Louis 1982 (missing information); Efron 2011 (Tweedie); Feldman, Griffiths and Morgan 2009; Stevens 1989; Kramer 1998; Mielke and Theil 2004; Brokate and Sprekels 1996; Krejčí 1996; Mayergoyz 1986; Anai et al. 2020; Adams et al. 2017; Skraba and Turner 2020; Perea 2020; Wagstaff et al. 2019; rainflow counting and its relation to Preisach memory (Brokate, Dreßler and Krejčí).

No dataset or code was downloaded, and no experiment was run.
