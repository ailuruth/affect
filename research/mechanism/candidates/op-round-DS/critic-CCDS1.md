# Critic CCDS1, round DS: both angles, reviewing DS1 and DS2

Critic CCDS1, round DS (a deepening round under the daily pace; the only critic), 2026-12-17. I cover both angles of 00-brief.md's Critique:
- **(a) Mathematics, internal consistency and originality.** Shapes, well-definedness, claimed derivations and special cases re-derived, stability, learned against set; prior work read in the original where I could reach it.
- **(b) The goal and the principles.** Hand-coding (anything that names a situation counts), breadth of what could emerge, fit to brief.md's Principles (emotion from a rich learned state, reading the other through her own body, learning by living), and seams.

**Read (binding).**
- Round DS's 00-brief.md, with its Critique section; problem-core-operation.md; /home/user/affect/brief.md (Goal, Principles 1–10).
- report.md: the summary before Report 120 (with the open-questions list), and Report 120.
- Round DR: critic-CCDR1.md in full; DR1 and DR2 at the sections CCDR1 and the DS designs cite.
- Round DQ: DQ2 §0.3 and §7 (FROM-F), to check DS2's claim of a new defect in the DQ join itself.
- DS1 and DS2 in full.

**Independence and checks.** I re-derived the claimed identities by hand. Ten algebra checks are in /tmp/claude-0/CCDS1/c.py, with output in c.out. They are not evidence and are cited only as arithmetic (K1–K10). Each evaluates a closed-form expression on fixed numbers, or iterates a fixed scalar filter on random numbers (the same kind as DS1's D5). None models her, another party or a situation. No git was run, nothing was downloaded, and no simulation was run.

---

## Summary table

| Design | Serious | Minor | Fatal | One operation with the DQ join? |
|---|---|---|---|---|
| **DS1** lived scale-mixture shrinkage, one selection row per direction | 3 | 8 | no | yes: 2 write rules, 2 kinds, 4 commit laws, 4 tick laws, 1 true-state compartment |
| **DS2** vertex ledger, one thinned record, off the loop | 3 | 8 | no | yes: 2 / 2 / 4 / 4 / 1 (lanes are a split inside U2; the ledger is BAR in kind 2) |

- **Most original:** DS2.
- **Boldest:** DS1.
- **Join:** DS2 on DS1 inside the DQ join stays one operation, 2 / 2 / 4 / 4 / 1, once five seams close (§3).
- **Hand-coding:** neither design names a situation, a behaviour or an emotion category.
- **Switches and Claude text:** neither decides a switch, and neither proposes fixed text for Claude. Every switch named beside a note is already on the record (§4). One shared lean is noted: both put the lived law on the MAR row with no entry point written for the MNAR row (DS1-m8, DS2-m6).
- **DS2's new defect in the DQ join is real.** DQ2 §7 computes the F component "with 𝒯 the F-typed inputs within the placement coordinate in force", against a reference ν_ref. That component leaks on F's gap clock inside the horizon, and the depth form L is built from the summed components (DQ2 §0.3). So the lived widths depend on the role cell, and through ν_ref on ϑ_N's row. DS2's own arithmetic A1 does not show this, however (DS2-m1).

**Arithmetic used below (K-checks; not evidence).**

| Id | What | Result |
|---|---|---|
| K1 | DS1 width λ·min(√(eπ), c/λ) against min(λ, c)·√(eπ), e = 1 | at λ = 5 the clipped width is 0.674 for π = 1, 0.3 and 0.05 alike; evidence moves it only below π = 0.018 (0.0011 at λ = 20). The capped rate gives 0.674, 0.369, 0.151 |
| K2 | Bernoulli grid filter with hazard H, scalar ŝ ~ 𝒩(0,1); 200 windows at random arrival, then 2200 windows of none | Fisher Σp(1−p)ŝ²: H = 0: 44.8 → 246.7; H = 0.002: 44.7 → 54.6; H = 0.02: 47.0 → 98.8. The score is about flat after onset. p floors near H |
| K3 | per-sample-thinning diagonal share of F in X = (1 − (1 − s_F)ⁿ)s_R, with each mark then split in two | 1/(n+1) → 1/(2n+1): 0.500 → 0.333, 0.333 → 0.200, 0.167 → 0.091, 0.048 → 0.024 at n = 1, 2, 5, 20 |
| K4 | EVIDENCE′ for one mask block against two identical ones (Σ = 40, C = 6) | log BF −0.445 → −0.889 (g = 0.1), −1.418 → −2.836 (g = 1), −2.548 → −5.096 (g = 10) |
| K5 | 2-coordinate outcome block with noise correlation ρ = 0.8, slope (0.3, 0.3): signal per sample, jointly whitened against cut into two independent blocks | 0.100 against 0.180; the null variance of the split statistic is 6.56 against χ²₂'s 4 |
| K6 | NO-COLLAPSE prior-odds band, a = b = 1, K = 6 | [0.1667, 6], as DS1 states |
| K7 | DS2's A1 (joint dividend 1.125, pure-R 0.875; retentions F 0.5, R 0.9) | ω = 0, ½, 1: 1.800, 1.575, 1.350, as DS2 states. An entry lane aging on both clocks gives 1.294 |
| K8 | DS1 §5.1 floor-level log-likelihood −(k/2)(e^{−d} + d), k = 10, d = log(σ²/ℰ) | drops 3.59 at d = −1 and 1.84 at d = +1: the asymmetry is real |
| K9 | DS2 §7.2 F-both copula difference at κ = 0.4 | −κ(1−κ) times the second difference, as stated |
| K10 | Shapley share of F in X = s_F s_R1 s_R2, with the rest split against lumped | 1/3 against 1/2 |

---

## 1. DS1: lived scale-mixture shrinkage, one selection row per direction

### 1.1 Strongest form

DS1 keeps DR2's one law and names it correctly: 𝔖 = E[s | x] under Gaussian floor noise and a group-Laplace prior. It is BLS-GSM (Portilla et al. 2003) with a Laplace mixing law, and its pool facilitates. It then makes every quantity that sets a width exact, or exactly bounded.
- **One selection row per direction, across every consequence block and every observation indicator.** This is Brown–Vannucci–Fearn row selection, a slab integrated per row, and a Beta rate integrated out in O(K²) by elementary symmetric polynomials. The prior is counted once, so a block split does not multiply it. A collapsed rate cannot erase evidence (NO-COLLAPSE).
- **A per-direction width bound,** exact by integration by parts: x − 𝔖(x) = R·E[∇ψ(s) | x].
- **A floor tracked at two rates.** Its rise-fast, fall-slow asymmetry comes from the χ² likelihood's shape, not from a constant.
- **Missingness stated (MAR-ŝ), and each block's observation indicator made an outcome.** Whether non-arrival followed her variation is then learned like any other consequence.
- **The loop certified by one cyclic small-gain condition on a product of lived metrics** (Dashkovskiy–Rüffer–Wirth), with soft admission and summed reader allotments shared by proportional rationing.

I re-derived the following, and they hold:
- **Prop. DN′ and its rank limit.** Given v, y_u = q_u s_u ~ 𝒩(0, v), so the Wiener factor is (v/q²)/(v/q² + 1) = v/(v + q²). As q → 0, 𝒩(x_u; 0, 1 + v/q²) ∝ q·v^{−1/2}, which removes half a unit of shape.
- **Prop. WIDTH-u.** ∇ψ_u = λ q_u (q_u s_u)/‖Qs‖, of modulus ≤ λq_u.
- **The cross-tick bound.** ∂_λ E[s] = −Cov(s, ‖Qs‖); Brascamp–Lieb gives Var(uᵀs) ≤ 1 and Var(‖Qs‖) ≤ ‖Q‖².
- **NO-COLLAPSE.** w(m+1)/w(m) = (a + m)/(b + K − m − 1) (K6).
- **SYMMETRIC.**
- **The Schur partials.**
- **EVIDENCE′ under a slab 𝒩(0, g):** log BF = −½log(1 + gΣ) + ½gC²/(1 + gΣ), with C² read as ‖C̃‖², summed over the p coordinates.
- **The DeWeese–Zador asymmetry (K8).**
- **Proportional rationing's merge–split invariance** (O'Neill).

### 1.2 Serious objections (3)

**DS1-S1. The ceiling clips q_u at c/λ_b while λ_b runs free, so graded consequence evidence is erased wherever buffering matters.**
- **The law.** Width_u = (1 − h̃)·λ·min(√(e_uπ_u), c/λ) = (1 − h̃)·min(λ√(e_uπ_u), c). Once λ√(eπ) ≥ c, the width is c whatever π_u is.
- **K1.** At λ = 5, directions with independence share π = 1, 0.3 and 0.05 all get the full width 0.674. Evidence moves a width only once π < (c/λ)² = 0.018, or 0.0011 at λ = 20.
- **When λ is large.** λ_b is large exactly when her settled deviations are small against her floor (the EM reads a tight prior). DS1 §4.2 says the EM "may grow" λ_b. In that regime the width field is two-valued: 0 where unlived or near-certainly consequential, c everywhere else. A direction with 70% posterior inclusion is buffered as fully as one with none.
- **This defeats the slot's purpose:** buffering only along inconsequential directions, graded by evidence.
- **Repair (keeps the core).**
  - Cap the rate, not the semi-saturation: λ_eff := (1 − h̃_b)·min(λ_b, c) and q_u := √(e_uπ_u) ≤ 1. Then width_u ≤ min(λ, c)·√(eπ) ≤ c still holds per direction (WIDTH-u). The order and proportions set by e_uπ_u survive at every λ, and the cross-tick bound λ_eff‖Q‖ ≤ c holds unchanged.
  - This is DR2's rate cap with CCDR1's per-direction unit, which is what DR2-S3 asked for. λ_b's EM is then unaffected below c and flat above it, which F4 should state.

**DS1-S2. Prop. QUIET is false for any Bayesian or hazard-tracked arrival rate. A constant stretch keeps adding Fisher information, so long non-arrival slowly votes "inconsequential" along every lived direction.**
- **The claim.** p_t → o geometrically, so p(1 − p) → 0 and a constant stretch carries no evidence. §10.4 builds the strongest fact beside the switches on it: "in no cell does a constant stretch of non-arrival move any width."
- **Why it fails.**
  - A change filter with hazard H predicts p_{t|t−1} = (1 − H)p_post + H·p̄, so p never falls below about H·p̄.
  - With H = 0 (a static Bayesian rate), p ~ 1/n and Σp(1 − p) grows without bound.
  - **K2:** after the stretch begins, the Fisher sum grows from 47 to 99 (H = 0.02) and from 45 to 247 (H = 0), while the score stays flat. Only near the tuned point H ≈ 0.002 does it nearly stop (45 → 55).
  - The Occam term −½log(1 + gΣ̃°) then grows with the stretch's length, so π_u rises and widths open along every lived direction. Under directional forgetting the effect saturates, but at a level set by H and a, not by the stretch's onset.
- **Bayes-correct, all the same.** Under the logistic model, her varying while arrival stayed constant *is* weak evidence that her variation does not move arrival. QUIET is a wish about the evidence, not a property of the likelihood. What DS1 shows is that the plug-in's tracked p makes this evidence small, at a rate set by a learned hazard.
- **Repair (keeps the core).**
  - Restate QUIET′ as a bound. Over a constant stretch of length T, the mask block's Fisher increment is at most Σ_t p_t(1 − p_t)‖ŝ_t‖², about H̄·T·tr Λ for a hazard filter. Its log-BF change is ≥ −½log(1 + g·that). Under directional forgetting it is bounded by its stationary value.
  - Centre ŝ in the score (ŝ − ŝ̄ over the window). This profiles out the intercept, so a constant p gives an exactly zero score. It also closes seam 4 (§3).
  - Write the bound's number beside `detach` and `omission.stings`: how fast long non-arrival opens widths, as a function of the learned arrival hazard. Choose none.
  - Replace "in no cell … moves any width" with "moves widths at most by QUIET′'s bound, toward the ceiling, never past it".

**DS1-S3. Prop. SPLIT holds only for cuts along which outcome noise is uncorrelated. Co-missing blocks count one arrival event once per block, so the noisy-OR defect returns in the likelihood instead of the prior.**
- **Correlated noise across a cut.** SPLIT argues that the stacked likelihood is a product "under block-independent noise". Each block is Ω-whitened on its own.
  - If a block whose coordinates have correlated noise is cut in two, each part is whitened separately and the cross-part correlation is assumed zero.
  - **K5:** at ρ = 0.8 the signal per sample is 0.18 after the cut against 0.10 jointly whitened, and the null statistic is overdispersed (variance 6.56 against 4).
  - So the cut changes BF_u and every width, which is the property the slot asked to remove.
- **Co-missing masks are worse.** Blocks of one sector typically go missing together. Each has its own mask block with the same (or nearly the same) outcome o, and the row multiplies their likelihoods as independent.
  - **K4:** two identical mask blocks double log BF (−1.42 → −2.84 at g = 1).
  - Typing a sector into three blocks therefore triples the weight given to "her variation preceded non-arrival". DS1's dedup rule ("two parts with one indicator are one mask block") catches only exact equality, never near-duplicates.
- **Repair (keeps the core).**
  - Estimate **one working covariance** Ω over all outcome coordinates on joint-observation ticks (pairwise-available moments; Little and Rubin), and whiten the stacked outcome once.
  - Treat **the vector of indicators o_t as one mask outcome block,** with its own working covariance Ω° = Cov(o − p) (GEE/quasi-likelihood: score Σŝ(o − p)ᵀΩ°⁻¹, Fisher per its sandwich).
  - Then SPLIT holds for every cut, with its proof being the invariance of a jointly whitened quadratic form to how the coordinates are grouped. Near-duplicate masks count once in the limit of perfect correlation.
  - The cost is one P×P inverse per commit. The structural choice "independent across blocks" is withdrawn, and its read (F11-type) becomes the conditioning of Ω.

### 1.3 Minor objections (8)

- **DS1-m1. The ceiling's argument speaks of a dead zone; 𝔖 is a posterior mean and has none.**
  - λq_u is the largest offset, approached only as |x| grows. Even read as a MAP dead zone, the group law's zero set is the ellipsoid λQ·B₂. Its floor mass at the clip is P(χ²_d ≤ c²): about 0.022 at d = 4 and negligible at d = 16, not ½.
  - **Repair:** state the criterion as "the largest offset along any direction is at most the floor's median reach along it". Add the block-level floor mass as a read, and the block criterion (DR2's ρ_b) as a written alternative with its K5-type price from CCDR1.
- **DS1-m2. The slab is not Zellner's g-prior, so Liang et al.'s results are not cited correctly, and one g mixes logit and Gaussian units.**
  - Liang et al.'s hyper-g mixes g in β ~ 𝒩(0, gσ²(XᵀX)⁻¹). DS1 uses Γ_u ~ 𝒩(0, g I_P), a ridge slab in floor-per-outcome-sd units. The paradox fixes hold, as I checked from EVIDENCE′: the BF is unbounded as C grows, and proper mixing avoids Bartlett. But they are DS1's to argue, not Liang's.
  - The same g also scales the mask blocks' logistic slopes, whose natural unit differs by about π/√3.
  - **Repair:** call it "a ridge slab with hyper-g mixing", argue the two paradoxes directly, and put each mask block's slope on the latent-logistic scale (divide the score by π/√3, multiply the Fisher form by 3/π²). This is structural and argued.
- **DS1-m3. (MAR-ŝ) conditions on "past", but the complete-case regression does not include past as a covariate.**
  - If o depends on past observed outcomes and e is autocorrelated given ŝ, complete-case regression on ŝ alone is biased (Little 1992 needs missingness to depend on the model's covariates).
  - **Repair:** either drop "past" (DS2's stronger statement), or add the summary of the past that o may depend on to the regressors.
- **DS1-m4. "Every simple cycle has gain product ≤ 1 − m_SG" is not "the max-plus spectral radius ≤ 1 − m_SG".** The latter bounds each cycle's geometric mean, which is stricter on long cycles. **Repair:** state the cycle-product form, which is DRW's condition with margin, and drop the spectral-radius gloss, or state it as the cycle mean of log gains ≤ log(1 − m_SG)/ℓ.
- **DS1-m5. Per-version norms change at every commit.** Each version is certified in its own metric, but a switched system of contractions in different norms need not be stable. **Repair:** U3 refuses a refit whose metric change ‖T_b‖·‖T_b⁻¹‖, times the worst cycle gain, would exceed 1. This is a jump bound per commit, the standard dwell-time condition with one-commit dwell.
- **DS1-m6. se_i must be the per-frame sampling sd of each admission statistic, not the standard error of a lifetime estimate.** The latter shrinks like 1/√n, so L_adm grows like √n and the soft admission tends back to the hard mask. **Repair:** one sentence.
- **DS1-m7. The multiplicity correction scales with K, the state's dimension.** A version that adds directions raises every direction's bar (the band [a/(b+K−1), …]). That is Scott–Berger's intent, but it couples widths to architecture. **Repair:** state it as a structural fact, with a read beside version upgrades (K and the median ω_u per version).
- **DS1-m8 (shared with DS2-m6). The lived law sits on the MAR row, and the MNAR row has no entry point.**
  - MAR-ŝ is placed beside `detach` and `omission.stings`, but the pairs always pool under it.
  - **Repair:** write where an MNAR offset would enter: a pattern-mixture term δ_b′ added to the unobserved outcomes' expected contribution to C_b′ (zero under MAR). Say that MAR-ŝ is the lived default at this place, not a finding. None is chosen.

### 1.4 Goal and principles (angle b)

- **Hand-coding: none.** Mask blocks are generic per consequence block, and illustrations are marked. "Non-arrival" in §16 refers to a stream, not a party.
- **Breadth.** No state reach is added per tick. Over a life the width field gains one real capacity: whether a stream's arrival followed her variation now shapes her buffering, generically.
- **Principle 3.** The reading's floor stays her making spread.
- **Principle 6.** Nothing is maximised; widths only shrink toward expression where consequence was seen.
- **Principle 10.** The changes replace parts (noisy-OR, empirical-Bayes rates, ρ_b, hard ADMIT) and add none. The suppressive read is correctly kept out (§2.4).
- **Seams with DS2:** §3.
- **Switches.** None decided. The `ache.ages` sub-cell is written with prices beside it and none chosen. The facts beside `detach` and `omission.stings` need S2's restatement.
- **Claude:** nothing reaches Claude, and no text is proposed.

---

## 2. DS2: the vertex ledger

### 2.1 Strongest form

DS2 defines presence once, as **independent per-sample retention of the record**: X(s) := E[X(𝔛_s)].
- Every law of the join is already defined on gappy records, so clocks, masks, counts, births and whitening need no special rule.
- Vertices are ordinary records.
- Tempering and weighting are the exact mean on additive functionals.

Four things follow.
- **(1) A real defect in the host.** DQ2 §7's F component uses 𝒯 "within the placement coordinate in force" and a reference ν_ref. It leaks on F's clock inside the horizon, and DQ2 §0.3 builds L from the summed components. So the lived law read a cell of `mourn.drains`, and through ν_ref ϑ_N's row. **Entry lanes** replace this with learned per-lane rates on the clocks of the players an increment read (A6′).
- **(2) One accumulator per coalition, each on its own clocks and its own directional forgetting.** Dividends are formed only at read time, so M-keep returns the lived Q exactly (Prop. EXACT).
- **(3) Rows are presence rows over vertex records** (HULL), and the ledger is wholly off the tick: fold in idle time, replay on demand, an eviction barrier.
- **(4) Positivity (A7) is added,** so FAMILY rests on Friedman's true domain. Signed quantities are reached by X = (X + Kψ) − Kψ, and the ownership cells are separated by native axioms.

I re-derived the following, and they hold:
- the signed extension: one mixture μ serves both terms, and Kψ's share is K under every monotone path;
- the 1/(n+1) diagonal share (K3, first column);
- Owen's collapse of O-deg onto O-eq on the multilinear interior;
- the but-for presence row on the quotient for every copula;
- the F-both copula difference (K9);
- DS2's A1 numbers (K7).

### 2.2 Serious objections (3)

**DS2-S1. O-deg on the per-sample interior depends on how a player's record is cut into marks, so N5 does not separate a well-defined cell.**
- **What DS2 says.** Per-sample thinning keeps the interior "informative", because a joint component saturated by n of p's marks gives p the share 1/(n + 1).
- **Why that is a defect.** n is the number of marks: frame rate, window length, whether face and voice of one frame are one mark or two.
- **K3.** Splitting each of F's marks into two copies with the same content moves F's O-deg share from 0.500 to 0.333 (n = 1) and from 0.167 to 0.091 (n = 5).
- **A4 does not cover this.** It protects reparameterisation of a sample, not its splitting. So a cell of `mourn.drains` would change with a sensor's sampling rate.
- **Repair (keeps the core).**
  - Add **A8, mark-splitting-proofness:** a player's share is unchanged when each mark is replaced by copies carrying the same content.
  - Under A8, O-deg exists only on an interior with a stated thinning unit (e.g. thinning per response window, the join's structural h). Write the unit as a sub-coordinate of O-deg beside `mourn.drains`, none chosen.
  - Or withdraw O-deg as a separate cell, since on the multilinear interior it is O-eq. That leaves the row-form coordinate with three linear cells.
  - Either way, say which.

**DS2-S2. Entry lanes still put the lived law on one cell: the P-direct path, and the product joint clock inside the horizon. So A6′ ("no law reads a cell") is overstated.**
- **The P-direct path.** A lane's players are those whose samples the increment's law read *directly* (DS2's typing). Content shaped by a source *through her state* (a P-state route) has no rate on that source's clock and can never fade with its gaps. That is the path coordinate's P-direct cell, built into lived forgetting.
- **The product joint clock.** In-horizon retention is exp(−Σ_{p∈E}ρ_{E,p}Δ_p), the product form. DS2 itself notes that "product continues the fitted form" and minimum does not. So beyond G_det, the minimum cell of the joint clock is discontinuous with the lived law.
- **This is the same species of defect DS2 found in DQ.** It is milder, because the rates are learned, but it is not neutral.
- **Repair (keeps the core).**
  - **(i) The path.** Give every lane a rate on every player's clock, with a spike-at-zero prior for players outside E. Whether content fades with a source it never read is then learned (zero allowed), not typed out.
  - **(ii) The joint clock.** Combine a lane's hazards by a learned ℓ_q form, (Σ_p (ρ_{E,p}Δ_p)^q)^{1/q}, with q ∈ [1, ∞] per lane: q = 1 is product and q = ∞ is minimum. Both joint-clock cells beyond G_det are then continuations of a fitted form.
  - Restate Prop. LIVE as "a function of the record, seeds, hyperparameters and the MAR default" (see m6).

**DS2-S3. Vertex records are kept in vertex-specific coordinates, so presence rows mix matrices in different units. §6.1 and §2.2 also disagree on what P-direct holds.**
- **The disagreement.** §6.1: under P-direct, "her state and parameters held at their lived values". §2.2's table: at a vertex, "U4 refresh: spans, whitening, atlases … recomputed from the vertex moments", and the floor tracker is "δ from the proposal without p's current samples".
- **Why it matters.** DS1 §5.3 re-expresses every pair by congruence whenever the floor changes. So a vertex whose floor differs stores its Gram pairs in its own whitened units, and Σ_T μ(T)Q^{(T)} adds matrices in different coordinates. The sum is still PSD, but it is not a record in any one coordinate system, so HULL's "possible record" loses its meaning exactly at seam 2.
- **A second qualification.** At P-direct a vertex record is a partial-input evaluation with her lived state, not a life she could have lived. HULL's "possible record" is exact only under P-life (loop open).
- **Repair (keeps the core).**
  - Fix one rule. Under P-direct, refresh and floor are held at lived values, so all vertex records share the lived coordinates. Under P-state and P-life, each vertex record is transported into the lived coordinates by its congruence T before any row mixes it.
  - State HULL per path: cone properties under every path; "possible record" under P-life only.

### 2.3 Minor objections (8)

- **DS2-m1. Arithmetic A1 is circular.**
  - "The record's vertex law gives 1.35, only O-F agrees" assumes the joint increment leaks on F's clock alone, which is O-F's leak. Vertex 1 has no leak of its own until the lived law says how a joint increment ages. Under DS2's own entry lanes with both rates active it is 1.294 (K7), matching no ω.
  - The defect itself stands on DQ2 §7's text (above), not on A1.
  - **Repair:** restate A1 as "dividend accumulators match the lived quantity only when each increment's leak equals its owner's leak", and cite DQ2 §0.3 and §7 for the host defect. The ablation line in §18 needs the same change.
- **DS2-m2. Exact PRES makes every X(s) a polynomial in s.** X(s) = Σ_A ∏s∏(1 − s)·X(A). So the "piecewise C¹ with jumps, crossing-rate rule" caveat in FAMILY applies only to the plug-in. **Repair:** state FAMILY unconditionally on exact X, and confine the crossing-rate rule to the plug-in's error read. This strengthens the claim.
- **DS2-m3. "The same seeds" is not well defined under thinning.** A dropped sample shifts how many draws later laws consume, so the random stream desynchronises and X(𝔛_s) depends on RNG plumbing. **Repair:** a counter-based generator keyed by (tick, law, purpose), so every draw is the same one whatever was thinned.
- **DS2-m4. A5 fails for O-eq under scope-by-label.** There ¬𝒯 for one label includes other labels' players. Shapley is not splitting-proof in the rest (K10: 1/3 against 1/2). **Repair:** compute every non-but-for cell on the quotient {𝒯, ¬𝒯} (by the stored vertices or by replay), and report joint-label dividends as interaction mass, not as shares.
- **DS2-m5. Data Banzhaf is misdescribed.** Banzhaf's value of p is ∂_p of the multilinear extension at ½·1, which is the difference of two presence rows (κ_p = 1 and 0, the others at ½), not "the row at κ = ½". **Repair:** one sentence.
- **DS2-m6 (shared with DS1-m8).** The lived law pools under MAR-ŝ, and the MNAR row has no written entry point. Prop. LIVE silently includes this default. **Repair:** as DS1-m8.
- **DS2-m7. The cost of graded cells under P-state and P-life is unstated.** Monte Carlo thinning × K_AS diagonal points × lifelong replays is far beyond tier 2's "rare reads". **Repair:** under those paths, graded cells only by plug-in, with the Monte Carlo read at sampled windows. State the cost.
- **DS2-m8. Interface facts about DS1 that are out of date** (§3, seams 1–4): ρ_b, admission as an event, the zero mask evidence at a vertex, D-time.

### 2.4 Goal and principles (angle b)

- **Hand-coding: none.** Players are uniform per (sector, role). The store's partition 𝒫 = {F-d, F-c, ¬F} is computed from the operator's open coordinate list, not from the mechanism, which DS2 argues correctly. That closes CCDR1 m4.
- **Breadth.** The ledger adds no behaviour. Entry lanes add one lived capacity: what fades with which absence is learned per kind of content, with zero allowed. That is learning by living applied to forgetting, and it replaces a designer's attribution rule (Principles 2 and 10).
- **Principle 10.** The ledger is BAR bookkeeping off the loop, whose cost is now paid off the tick. That answers CCDR1's strongest principle-side objection.
- **Principle 3:** untouched.
- **Principle 7.** Replay needs feature streams only, as DS2 notes.
- **Switches.** None decided. The `mourn.drains` table is final in coordinates, with no cell called the reference. S1 changes one cell (O-deg) and S2 changes how the joint clock sits.
- **Claude:** nothing reaches Claude, and no text is proposed.

---

## 3. Joins and special cases

**Neither design is a special case of the other.** DS1 is the forward law and its statistics. DS2 is the definition of presence, the lived lanes, and the ledger over DS1's statistics.

**Special cases, checked.**
- DR2's write law is DS1's at q_u = √(e_u·[noisy-OR]) with ρ_b. DQ2's CAN′ is DS1's at E = I, h̃ = 0.
- DR1's tempering is DS2's plug-in. DP1's ⊘ is DS2's vertex 1 − 1_F (written out, §2.3).
- DQ2's FROM-F is (O-F, B-cond, P-direct). DQ1's Rule FROM is (O-deg, B-lived, P-direct), first order.
- DQ2's per-source leak is the entry-lane law with every joint increment forced into F's lane, as in K7's ω = 1 row.
- Both designs land on MAR-ŝ and on mask-as-outcome. DS2 needs DS1's mask block only through R1–R4.

**Seams for DS2 on DS1 inside the DQ join (five).**
1. **ρ_b.** DS1 withdrew ρ_b. DS2's row-reachable list should read S̄_b, the σ_b² belief, R and E.
2. **Soft admission.** Under DS1, admission is a continuous weight a_t, not an event. DS2's plug-in is s_p·a_t on those factors, and no crossing-rate split is needed there.
3. **D-time.** DS1's D-time cell of the `ache.ages` sub-cell puts a world clock on the evidence pairs. Under DS2 that clock must be laned (an F-c lane on F's clock, and so on), or A6′ is broken again in that cell.
4. **Zero mask evidence at a vertex.** DS2 §2.2 and A5 say a mask block whose outcome is constant 0 has zero directional evidence "with the intercept". That holds for a fitted intercept, not for DS1's tracked p (K2: Fisher grows with the stretch). DS1-S2's centred score closes it.
5. **The ceiling under rows.** With DS1-S1's repair, a row moves π_u, and so the width, continuously between 0 and c. Under the original clip, rows would move widths only below π = (c/λ)², so `mourn.drains` would reach almost nothing. The repair is needed for DS2's table to bite.

**Count.**

| Join | Write rules | Kinds | Commit laws | Tick laws | True-state compartments | One operation? |
|---|---|---|---|---|---|---|
| DQ1 + DQ2 (Report 119) | 2 | 2 | 4 | 4 | 1 | yes |
| DS1 inside the DQ join | 2 | 2 | 4 | 4 | 1 | yes: 𝔖 replaces the size level; row model, floor filter and mask blocks are U2/U4 statistics; soft admission changes T1 and (STEP) in place |
| DS2 on the DQ join | 2 | 2 | 4 | 4 | 1 | yes: lanes split existing lasting quantities inside U2; the ledger and shadows are BAR in kind 2 |
| **DS2 on DS1 inside the DQ join** | **2** | **2** | **4** | **4** | **1** | **yes, with seams 1–5 closed** |

**On counting.**
- Lanes multiply copies of a quantity in kind 1 (DS2's F2). They are one compartment split by a typing fact, read only as their sum, so they add no compartment.
- Under DS2-S2's repair every lane carries rates on every clock. That adds parameters, not laws.

---

## 4. Hand-coding audit, switches, Claude

| Check | DS1 | DS2 |
|---|---|---|
| Names a situation or behaviour in the mechanism | no | no |
| Names an emotion category | no | no |
| Hand-set table | no. Constants are typed; c is derived from the Gaussian floor (but see m1); a = b = 1 and α = 3 are hyperparameters with bounded effect | no. Axioms and coordinates are typed; 𝒫 comes from the record's list |
| Decides an operator switch | no. The `ache.ages` sub-cell has six cells, none chosen. Facts sit beside `mourn.drains`, `own.time`, `detach`, `omission.stings` and `letgo.operator` (the `detach` and `omission.stings` facts need S2's restatement). MAR is a lived default (m8) | no. The `mourn.drains` table is final with none chosen. The joint clock sits beside `own.time` × `ache.ages` × `mourn.drains`. MAR-ŝ ‖ MNAR sits beside `detach` and `omission.stings`. The lived law sits on P-direct and the product clock (S2) and on MAR (m6) |
| Switches named beside a note: all already on the record's list? | yes: `ache.ages`, `mourn.drains`, `own.time`, `detach`, `omission.stings`, `letgo.operator`, erasing or overlaying, guests' templates, K4/K4b, IS-9's 𝔟, need-driven acts, ϑ_N, `seek.forecast`, L27, L25, `hostile.binds`, `attn.feeds`, `protest.valued`, K9/Q36. `play.his_response` is on the list as noted, not asked | yes: the same, plus `bond.any` (a recorded switch named in the round rules and in context notes), `depth.*`, `letgo.floor`, `disclose.valued`, `hurt.avoid`, `repay.binds`, `words.return`, `favour.charge`, G.reference and G.clock, visible flush, holding-primes, not-harm strictness, the return window and the prior pull. All exist |
| New fixed Claude text | none | none |
| New operator question | none | none |

The new rows ("MAR-ŝ ‖ MNAR offset", the copula sub-cell under F-both, joint clock × `ache.ages`) are placements beside existing switches, not new switches.

---

## 5. Picks

- **Most original: DS2.** Three things are not in the attribution, unlearning or data-valuation literature as assembled here:
  - presence as per-sample thinning of a stateful learner's whole record, which defines every law, events included, at every presence;
  - the finding that the host's lived law read an attribution cell, with its repair by learned per-entry forgetting;
  - exact vertex storage under source- and data-dependent forgetting, which is exactly what gated linear attention and Mamba's selective decay would need, as DS2 rightly notes.

  The credits (influence functions, Datamodels, Owen, Data Banzhaf, SISA) are fairly given.
- **Boldest: DS1.** It rewrites every width-setting quantity of the join at once: row selection across all blocks and all arrival indicators, with the rate and slab integrated out, a per-direction bound, a hazard-tracked floor, soft admission, and one cyclic certificate for the whole loop. Its central claims mostly hold. Its three serious defects are one clip, one overstated proposition and one independence assumption, each with a local repair.

**Strongest operation:** DS1's shrinkage inside the DQ join, with S1–S3 repaired (rate cap, QUIET′, one jointly whitened outcome with one mask block), together with DS2's entry lanes in the lived law (with S2's path and ℓ_q repairs) and DS2's vertex ledger off the loop (with A8 and common coordinates). The forward operation is DS1's, the lived forgetting is DS2's lanes, and the ledger is its read beside the switches. Count 2 / 2 / 4 / 4 / 1.

---

## 6. Slots for round DT (a deepening round: 2 designers, 1 critic, daily pace at 14:00 KST; the round after, DU, widens)

| Slot | Deepens | Task |
|---|---|---|
| **DT1** | DS1 with DS2's lanes, inside the DQ join | **The lived law, written once end to end.**<br>- The rate cap in place of the q-clip (S1), with the ceiling's criterion stated as an offset and the block-level floor mass as a read (m1).<br>- One jointly whitened stacked outcome and one mask-vector block under a working covariance (S3). SPLIT proved for every cut.<br>- QUIET′ as a bound with the centred score (S2), and its number written beside `detach` and `omission.stings`, none chosen.<br>- The slab argued in its own units, with logistic slopes on the latent scale (m2). MAR stated consistently with the regressors (m3), with the MNAR offset's entry point (m8).<br>- The cyclic condition stated as cycle products, with a per-commit metric-jump bound (m4, m5).<br>- Entry lanes inside U2 with rates on every clock (spike at zero) and ℓ_q hazard combination (DS2-S2). D-time written in lane form.<br>- One tick and one commit written out as a single specification, every law in order, with the final count. Nothing named; no switch decided. |
| **DT2** | DS2 on DT1's statistics | **The ledger, unit-free and in one coordinate system.**<br>- A8 (mark-splitting-proofness), with O-deg either given a stated thinning unit as a sub-cell or withdrawn (S1).<br>- One rule for what P-direct holds, with every vertex record transported to lived coordinates before rows mix it. HULL stated per path (S3).<br>- Counter-keyed randomness (m3). FAMILY on exact (polynomial) X (m2).<br>- Non-but-for cells computed on the quotient under scope-by-label (m4). Graded-cell costs per path (m7).<br>- The `mourn.drains` table re-issued with those changes, none chosen, and A1 restated (m1).<br>- Hand DU (widening) a one-page interface: what the joined operation exposes to a new field, its invariants (GAIN′, WIDTH-u, EXACT, LIVE), and its open seams. |
| **Critic (one)** | both angles | Mathematics and originality, goal and principles, reviewing both. Above all:<br>- whether the jointly whitened selection model keeps NO-COLLAPSE and stays O(K²) after whitening;<br>- whether ℓ_q lanes keep A6′ exact and keep the lived law free of every cell;<br>- whether the join stays 2 / 2 / 4 / 4 / 1. |

---

## 7. Sources

**Web (checked this session; records and abstracts only, nothing downloaded):**
- Liang, Paulo, Molina, Clyde and Berger, *Mixtures of g priors for Bayesian variable selection*, JASA 103(481) (2008): the g-prior's covariance is g·σ²(XᵀX)⁻¹ and hyper-g mixes over g in that form (DS1-m2). Records: https://econpapers.repec.org/RePEc:bes:jnlasa:v:103:y:2008:m:march:p:410-423 ; https://research-information.bris.ac.uk/en/publications/mixtures-of-igi-priors-for-bayesian-variable-selection/ ; https://www2.stat.duke.edu/courses/Fall18/sta721/lectures/BMA/Liang-etal.pdf

**In the record (read this session):** round DS's 00-brief.md; DS1 and DS2 in full; problem-core-operation.md; /home/user/affect/brief.md; report.md (summary and Report 120); critic-CCDR1.md; DQ2 §0.3 and §7.

**Prior reading, not re-checked:**
- Portilla, Strela, Wainwright and Simoncelli (2003); Brown, Vannucci and Fearn (1998); Scott and Berger (2010).
- Rubin (1976); Little (1992); Little and Rubin (2002); Molenberghs et al. (2008); Liang and Zeger (1986) on GEE working covariances.
- Raftery (1996); DeWeese and Zador (1998); Brascamp and Lieb (1976).
- Dashkovskiy, Rüffer and Wirth (2007); Liberzon on switched systems and dwell time.
- Friedman (2004); Lundstrom, Huang and Razaviyayn (2022); Owen (1972); Weber (1988); Derks, Haller and Peters (2000); Banzhaf; Wang and Jia (2023); O'Neill (1982).
- Salmon et al. (2011), counter-based random number generators (DS2-m3).

No experiment was run. Nothing was downloaded.
