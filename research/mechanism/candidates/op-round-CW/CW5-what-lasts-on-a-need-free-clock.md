# CW5: What lasts, on a need-free clock, across the whole state. CV5's step ℛ♯ is kept: every learned block is filtered under a latent that may jump, it is exactly inert without a reactivation, its evidence is exact at each branch's own centre, and its lifetime law is a mover–stayer survival in information age, learned from her own life. What changes is the clock and the hazard's data. **Need may sample evidence, never the prior over change.** Every block's information age, every injection of jump mass and every datum of the hazard is counted on the need-free clock: only sites at the weights a never-needy self would apply, in the same world. Need-gated sites still condition the branches, so need changes which alternatives are resolved and how fast, as the line allows. It never changes how much jump mass a block receives, nor what the hazard learns. So the class-2 sentence holds as CCV3 wrote it: the hazard's estimand is defined, and its sites are weighted, as in a never-needy life with the same world. The lifetime bound is credited as Robbins' power-one property, read as a Shiryaev–Roberts statistic with a summable, learned envelope, restarted at every takeover; that envelope is exactly log(1/s) along any age path, by telescoping. The same step, one clock per owner of the memory, now covers every block, the slow carried statistics her act reads (slowest features, baselines, within-person means) and the pair column. His carry forgets by *his* hazard in *his* information age, in its linear mean-field corner, so the resolvent stays exact. Per tick, ℛ♯ is a semi-contraction whose neutral directions are exactly the unexcited ones. With s > 0, the expected number of openings per regime is finite, so the average dwell condition becomes a condition on how often the world changes. Still 2 write rules and 2 kinds of state, 8 exceptions folded and 14 apart. Nothing named. The prior pull stays open.

Designer CW5, round CW (deepening; full pace), 2026-12-14. Slot (00-brief.md, CW5 row): *deepens CV5. What lasts, across the whole state. CV5's ℛ♯ as the one clock for every block, public copy and feature. Learn the hazard from exposure free of need, so that need-gated exposure cannot bias it. Credit Robbins' power-one property and round CI's e-detectors. The prior pull stays open.*

**Read.**
- Round CW's 00-brief.md (binding) and problem-core-operation.md.
- brief.md: Goal, Long-term goal, Principles.
- problem-internal-state-v2.md (the constraints carried from IS-9) and constraints.md §1–3 (K9, K10, K13).
- report.md: the summary after round CV, Report 98, and the open-questions list with its context notes.
- Round CV: CV5 in full; CV1 (the host) §§0–2.10, 4, 6, 9, 10; CV6 §2.5 (Prop. ADT); CV3 on τ_δ.
- critic-CCV1.md §§1–2, 7, 9–11; critic-CCV2.md §§1, 6, 10; critic-CCV3.md §§6, 8–10, 13–14.
- Round CI: CI4 §§4–5 (Props 1–5, the e-detector guarantee).

Primary sources were checked by web search where marked "checked"; nothing was downloaded.

**Checks run** (/tmp/claude-0/cw5/chk.py, output in chk.out; equations only; nothing about her or any party is simulated):

| Id | What | Result |
|---|---|---|
| C1 | Σ_r −log(1 − π_r) along a random age path of 2·10⁵ steps, against log S(0) − log S(τ_end) | equal to 6 decimals (2.971483 at s = 0.05; 6.079843 at s = 10⁻³), and below log(1/s) (3.00; 6.91). Σπ/(1 − π) is 3.27 and 6.44: above the telescoped sum by the factor 1/(1 − π_max), as §4 states |
| C2 | The corrected (BD) second term (CCV1 m1), Σ_r (ε_N/(1 − ε_N))·(π_r/(1 − π_r))·2(B_r + log 1/ε_N)/a at a = k = 1, α = ½, ε_N = 0.01. Partial sums at R = 10², 10⁴, 10⁶, 10⁸ | s = 0.05: 0.32, 0.54, 0.60, 0.58 (it converges; the last value is a log-grid quadrature). s = 10⁻³: 0.37, 0.92, 1.50, 1.74. s = 0: 0.37, 0.94, 1.72, 2.69 (it grows like log² R) |
| C3 | His-carry corner: (HAZ) with s = 1 and q = −log(1 − ε_c) | π = ε_c exactly (0.030000) |
| C4 | The step's error map J = (P + A)⁻¹P with rank-2 A in ℝ⁶ | eigenvalues 0.26, 0.68, 1, 1, 1, 1; ‖J‖_P = 1.000000. Unit eigenvalues sit exactly on ker A, and J is P-self-adjoint |
| C5 | CCV3's X3: per-exposure rate pooled over gated and need-free exposure, against need-free exposure only (gated exposure 5 times as jump-prone) | pooled 0.0233, 0.0300, 0.0367 at gated shares ⅓, ½, ⅔; need-free 0.0100 at every share |
| C6 | Prop. OP's bound on expected false openings per regime, H_∞/b with b the opening odds | s = 0.05: 27.0 at o = 0.1, 3.0 at o = 0.5. s = 10⁻⁹: 186.5 and 20.7 |

---

## 0. Ledger: every objection the three CV critics raised against CV5

### 0.1 Serious objections

| Objection | Answer | Where |
|---|---|---|
| **CCV3 S1.** Exposure that follows need follows jumps. Need-gated sites reactivate blocks while a need is open, and a need opens when the world's input to her body changes. So gated exposure concentrates after jumps, and π does not read the evidence that opened the need. The rate per unit exposure rises with the gated share (X3: 0.023 to 0.037 against 0.010). Her lifetimes then partly measure how her needs sample the world, and the hazard carries her need history in expectation | **Repaired, by the strongest of CCV3's three repairs, and extended to the prior.** (i) The hazard's exposure, its labels, its births and its closures are computed from need-free sites only (weights G^ν, with every gate closed). (ii) The block's age and the jump mass injected into it are also counted on that need-free clock, so need never changes the prior over change, per path (Prop. NF(a)). (iii) A branch that the actual filter drops or replaces while the need-free label is still open is *retired*, not deleted, so the label closes at a need-free stopping time (Prop. NF(b)). C5 reproduces X3 and shows the need-free estimate is flat in the gated share. The other two repairs (inverse-probability weights; the gate pattern as a covariate) are rows. Both would need a block whose estimand is defined only under need, which the class-2 sentence excludes (§3.5) | §§2–3, Prop. NF |
| **CCV2 S1.** "Bounded drift and revision of every detectable shift, together, with no restoring force" is Robbins' power-one property (Darling and Robbins 1968; Robbins 1970), proved by Ville's inequality on a mixture martingale. It is already in the record as CI4's e-detector guarantee (Shin, Ramdas and Rinaldo) | **Credited, and the contribution restated.** The fresh odds of a regime form a Shiryaev–Roberts statistic, with weights ω_r = π_r/(1 − π_r) on start times, restarted at every takeover. Ville's inequality on the statistic plus its remaining envelope gives Prop. B (§4.1). The bound is the tool's. What is new: (1) the weights are *learned* from her own blocks' resolved history, on a need-free clock; (2) the envelope is placed in information age, where it telescopes to log S(0) − log S(τ_end) ≤ log(1/s) along any path (C1). That makes the guarantee hold for life rather than per window: CI4's Prop. 2 grows linearly in n because its hazard is constant, and ℛ♯'s does not grow | §4.1, §12.3 |

### 0.2 Minor objections, and what the CW slot tables added

| Objection | Answer |
|---|---|
| CCV1 m1: (BD)'s per-takeover displacement "≤ k^{−½}" is not a bound. Conditional on a false takeover, the displacement grows with the barrier | **Adopted.** (BD) now carries CCV1's sum. It converges for s > 0 and diverges at s = 0 (C2) (§4.2) |
| CCV1 m2: (GB)'s spread was taken between the wrong means | **Adopted.** The spread is ‖θ^{F+} − θ^{N+}‖², between the means after conditioning (§2.3, R5) |
| CCV1 m3: the join's relaxation is a corner of ℛ♯ only with a different projection | **Adopted.** It is ℛ♯'s corner *with the e-projection* (geometric pooling) in place of Π_𝒬. The e-projection is kept as a named row, Π^e (§8) |
| CCV1 m4: boundedness rests on the hyperprior's support, which is a structural choice, not a learned one | **Adopted.** "The support of s excludes 0" is booked as structural and argued (§4.3). ϰ is reported split into a part her life identified and a part that is extrapolated |
| CCV2 m1: the stayer share is nearly confounded with slow movers near the follow-up horizon (Frydman 1984, checked) | **Adopted.** The joint posterior of (s_j, α_j) is reported, with the identified functional H_j(τ_max) (§3.4) |
| CCV2 m2: give τ_a under the mover–stayer hazard; ℛ♯ makes CV6's dwell condition easier | **Adopted, as Prop. OP.** Expected openings per regime are ≤ H_∞/((1 − π_max)(b − a)). So the average dwell is set by how often the world changes, plus a finite term per regime (§6.2) |
| CCV3 m1: pooling by structural type makes every block of a type exchangeable a priori | **Adopted.** The commit (rule 2) may split a hazard pool into two latent pools, or merge two pools. Membership is an index root per block, inferred only from that block's own lifetime record (§3.6) |
| CCV3 m2: at the reference wire her own reinterpreted exchange never opens a block | **Adopted.** On CV6's agreement set 𝒜, her drafts have a twin component at no extra call, so they may open blocks there (§7). Off 𝒜, as before. K9 is not decided |
| CCV1 slot: ℛ♯ on the pair column's carried statistics, saying whose forgetting each is | **§5.** Her blocks and her slow statistics use her clock. His carry uses his clock, a model of *his* forgetting learned on his letters, in the linear mean-field corner. Programs and fast filters forget through their predict, whose law is a block, so ℛ♯ governs them one level up |
| CCV1 / CCV2 / brief: the certificate cannot drop below 1 while blocks are idle or lossless | **What ℛ♯ supplies to CW6:** per tick, ℛ♯ is P-self-adjoint and semi-contracting. Its neutral subspace is exactly ker A (the unexcited directions) plus every block not reactivated (Prop. SC; C4) |

---

## 1. The operation in one paragraph

Each learned block of the join is a Gaussian in natural coordinates, written by the weighted implicit step (PX♭).
- **Between reactivations nothing moves.** No mean moves, no information is lost and no weight changes.
- **At a reactivation** the block is held as two branches: *held* (no jump since it settled) and *fresh* (the most probable recent jump). A third component, the newly injected jump, is formed, and all three are conditioned on the tick's sites and weighed by the exact evidence at their own centres. The new jump is then merged into the fresh branch after conditioning.
- **The jump keeps content and releases confidence.** Its centre is the held mean.
- **How much jump mass is injected** is the mass a learned survival law S(τ) = s + (1 − s)(1 + τ)^{−α} assigns to the need-free information the block has received since the last injection.
- **The two clocks.** The block's age τ^ν counts only information from sites at need-free weights. The actual filter counts all information, gated sites included. Gated sites are evidence: they move branch weights and means. They never age a block and never inject mass.
- **The hazard is a block of the join,** learned from the resolutions of a need-free odds that every block carries beside its actual weight, booked when that odds resolves.
- **One step, one law, one clock per owner.** The same step, with its own pool, governs the slow carried statistics her act reads. His carry about her forgets by a separate hazard: hers models his memory and never imposes on it.

---

## 2. The operation ℛ♯ on the need-free clock

### 2.1 Objects and shapes

| Symbol | Shape | What | Status |
|---|---|---|---|
| θ_b, P_b, K_b | ℝ^{d_b}, S^{d_b}_{++}, S^{d_b}_{++} | the block's read moments; its floor information | exist (join) |
| G_s(μ_t) = Π_mμ_m^{R_{sm}} | scalar per site | the site's class-monomial weight | exists (join (ONE)) |
| **G^ν_s := G_s(μ_t)\|_{μ^γ ≡ 0}** | scalar per site | **the need-free weight**: the weight with every need gate closed, which is the weight a never-needy self applies. Sites with R_{sγ} > 0 get weight 0. μ^ρ is left out of evidence (class M, CV5 §10(d)) | grammar (C1) |
| (u^i, A^i, ℓ^i) and (u^{i,ν}, A^{i,ν}, ℓ^{i,ν}) | ℝ^{d_b}, S^{d_b}_+, ℝ | weighted score, curvature and log score at centre θ^i, under G and under G^ν | computed from the same site messages; ν is a sub-sum |
| (θ^h, P^h), (θ^f, P^f), w | two Gaussians and a weight | the held and fresh branches; the actual weight | binary index root on the block (CV5) |
| **w^ν** | scalar | **the need-free odds of the same branches**: their weight under need-free evidence only | field of that root |
| **τ^ν_b, τ^ν_{b,∘}** | scalars | **the need-free information age**, and its value at the last injection | fields of the block |
| **(θ^r, P^r)** | Gaussian, at most one per block | **a retired branch**: kept only while w^ν is unresolved, stepped by need-free sites only, read by nothing except the hazard's label | field of the root (§2.3, R4′) |
| τ^f, τ^{f,ν}_ℓ | scalars | the actual birth age; the label's birth age (its maximum-likelihood change point under need-free evidence) | fields |
| ψ_j = (logit s_j, log α_j, log q_j, log κ_j) | ℝ⁴ per pool j | the hazard block | **learned, a block of the join** |
| (ψ̄, Σ_ψ) | ℝ⁴, S⁴_{++} | the hierarchy over her pools | hyperparameter block, (EB₂) |
| c_b | ℝ^{d_b} | jump centre | structural slot: θ^h at the reference (the pull's row, §11) |

### 2.2 The clock and the hazard

**The need-free age.** At each tick,

  δτ^ν_{b,t} := d_b⁻¹ tr(K_b⁻¹ A^{h,ν}_{b,t}),  τ^ν_b ← τ^ν_b + δτ^ν_{b,t}.   (AGE^ν)

At a takeover, τ^ν_b is reset to the fresh branch's need-free exposure since its birth. The actual information P^h still holds everything she learned. τ^ν counts only what a never-needy self in the same world would have learned on that block.

**The survival law, unchanged in form** (CV5; gamma frailty with an atom at zero):

  S_j(τ) = s_j + (1 − s_j)(1 + τ)^{−α_j}.

**Injection on the need-free clock.** At any reactivation of b (A_{b,t} ≠ 0, or a prediction-only exposure δτ̂ ≠ 0), the mass accrued since the last injection is released:

  π_{b,t} = 1 − [S_j(τ^ν_b) / S_j(τ^ν_{b,∘})] · exp(−q_j Δ_{b,t} − κ_j δτ̂^ν_{b,t}),  then τ^ν_{b,∘} ← τ^ν_b,   (HAZ^ν)

with Δ the elapsed time since the last injection and δτ̂^ν the need-free prediction-only exposure accrued since then (§7).

*Why this is exact and need-free.*
- Survival factors multiply, and resets centred on the held mean compose (CV5 R0).
- So the total prior mass injected over any interval [t₁, t₂] is

  1 − [S_j(τ^ν(t₂))/S_j(τ^ν(t₁))]·e^{−q_j(t₂ − t₁) − κ_jΣδτ̂^ν}.

  This holds whatever the number and timing of the reactivations in between, and whether they were gated or not.
- A gated reactivation can only *place* mass already accrued on the need-free clock. It never creates mass.

### 2.3 The step

For block b at tick t, after the join has formed its site messages and before projection:

**(R0) Inert without reactivation.** If every site weight on b is zero and no prediction-only part weighs it, the step is the identity on every field.

**(R1) Three components.** Form H with weight (1 − w)(1 − π) and moments (θ^h, P^h); F with weight w and moments (θ^f, P^f); and N with weight (1 − w)π and moments (c, K). If w = 0 there is no F. The need-free odds uses the same three components with weights (1 − w^ν)(1 − π), w^ν, (1 − w^ν)π.

**(R2) Condition each component at its own centre, on every site** (gated sites included):

  θ^{i+} = θ^i + (P^i + A^i)⁻¹u^i,  P^{i+} = P^i + A^i,  i ∈ {H, F, N}.   (STEP)

A replayed window older than t^f is a site of H only, as in CV5. A retired branch, if present, is stepped on need-free sites only: θ^{r+} = θ^r + (P^r + A^{r,ν})⁻¹u^{r,ν}.

**(R3) Weigh by the exact evidence, twice.**

  log Z^i = ℓ(θ^i) + ½u^{iᵀ}(P^i + A^i)⁻¹u^i − ½ log det(I + (P^i)⁻¹A^i),   (EV♯)
  log Z^{i,ν} = the same expression with (u^{i,ν}, A^{i,ν}, ℓ^{i,ν}).   (EV^ν)

  ρ^i ∝ λ^iZ^i (the actual weights);  ρ^{i,ν} ∝ λ^{i,ν}Z^{i,ν} (the need-free odds).   (W♯), (W^ν)

When a retired branch exists, it replaces H in (W^ν) only (see R4′). (EV^ν) costs nothing extra: (u^ν, A^ν) are a sub-sum of the messages (STEP) already forms. The determinant term is one more rank-of-A^ν factorisation by the determinant lemma.

**(R4) Collapse after conditioning, then restabilise** (CV5 R4, unchanged for the actual filter):
- merge N into F by the moment collapse Π_𝒬, and set w⁺ = ρ^F + ρ^N, w^{ν+} = ρ^{F,ν} + ρ^{N,ν};
- the actual birth is kept from whichever of F and N has the larger ρ; the label's birth τ^{f,ν}_ℓ from whichever has the larger ρ^ν;
- **takeover** when w⁺ ≥ 1 − ε_N; **drop** when w⁺ ≤ ε_N or the fresh branch's evidence since birth is negative; **lump** when the branches are within ε_N.

**(R4′) Retire, do not delete, while the need-free label is open.**
- If the actual filter takes over or drops while w^{ν+} ∈ (ε_N, 1 − ε_N), the branch that leaves the read is kept as the retired branch (θ^r, P^r): the old held branch at a takeover, the fresh branch at a drop.
- From then on it is stepped on need-free sites only, and it stands in for the hypothesis it carried in (W^ν).
- The label closes when w^ν leaves (ε_N, 1 − ε_N). The retired branch is then freed.
- At most one retired branch is kept per block. A second retirement while one is open closes the older label at its current soft value. This is the one forced closure, booked in A1 (§3.3).

**(R5) Read.** Every reader reads the moments of Π_𝒬{(1 − w)H, wF}. The retired branch and w^ν are read only by the hazard's site. The certificate reads the gain bound with the corrected spread (CCV1 m2):

  ‖gain‖ ≤ max(λ_max((P^{F+})⁻¹), λ_max((P^{N+})⁻¹)) + ¼‖θ^{F+} − θ^{N+}‖².   (GB)

**The one-line form.**

  ℛ♯_b = Retire ∘ Restab ∘ Collapse_{N→F} ∘ (W♯ ⊗ W^ν) ∘ STEP_{H,F,N} ∘ Inject_{π(τ^ν, τ^ν_∘, Δ, δτ̂^ν; ψ_j)} if b is reactivated; the identity otherwise.   (ℛ♯^ν)

**Composition over time.** ℛ♯^ν runs inside rule 1 in place of the relaxation clause. It composes only across reactivations, and in silence it does nothing. Elapsed time is booked as mass at the next reactivation, and because the clock is need-free, that mass does not depend on what reactivated the block.

---

## 3. The hazard, learned from need-free exposure

### 3.1 The site

Each need-free exposure interval of each block b in pool j is one datum on ψ_j. A tick with δτ^ν = 0 and Δ = 0 contributes nothing. Its provisional log score is the need-free predictive under the three-component prior:

  ℓ^𝓗_{b,t}(ψ_j) = log[(1 − w^ν)(1 − π)Z^{H,ν} + w^νZ^{F,ν} + (1 − w^ν)πZ^{N,ν}],  π = π(τ^ν, τ^ν_∘, Δ, δτ̂^ν; ψ_j),

and its score is the soft-label Bernoulli score (CV5 (HS), with ν throughout):

  ∂ℓ^𝓗/∂ψ = [ρ^{N,ν}/π − ρ^{H,ν}/(1 − π)] ∂π/∂ψ.   (HS^ν)

ψ_j is stepped by (PX♭) on these sites. Its curvature is the Bernoulli Fisher information, and the scheme is online EM for a discrete-time hazard (Cappé and Moulines 2009). No gradient passes through time.

### 3.2 Booking at the need-free resolution

As CV5 §4.3, with the resolution taken from w^ν, not w:
- each need-free interval is booked provisionally as exposure;
- when w^ν ≥ 1 − ε_N, the interval at the label's birth τ^{f,ν}_ℓ is rebooked as an event, and the later intervals as exposure of the new regime from need-free age 0;
- when w^ν ≤ ε_N, the provisional exposures stand as survivals.

The rebooking replaces stored site messages within rule 1, as in CV5.

### 3.3 Prop. NF (need may sample evidence, never the prior over change)

**(a) The prior over change is need-free per path.** For every block and every interval, the jump mass injected is a function of the need-free exposure, the elapsed time and ψ only (§2.2). Two lives with the same world record, one needy and one never-needy, inject the same total mass into every block over every interval. Need changes only *where* within the interval the mass is placed, at the first reactivation of any kind.

**(b) The hazard's data are need-free per path, except through the branch moments.** Exposure, clock, births and closures are functions of the need-free site stream and of the branch moments.
- The need-free odds w^ν is a likelihood-ratio statistic of need-free data, at moments fixed by the past. By (EV♯)'s calibration at any centres (CV5 Prop. E♯), each Z^{F,ν}/Z^{H,ν} and Z^{N,ν}/Z^{H,ν} has mean one under H for any branch moments.
- So under the hazard model, the label at its closure is a posterior whose expectation equals the prior mass at its birth, whatever the moments were. Its closure is a stopping time of the need-free stream after birth (optional stopping applies; this is why branches are retired rather than deleted, R4′).
- Hence E[(HS^ν) | past] = 0 at the true ψ for any branch moments. Need, which wrote the moments through gated sites, changes the score's variance, not its mean.

**(c) The class-2 sentence (CCV3 §8.1) holds as written.**
- The estimand, the jump rate per unit of need-free information age, is defined in a never-needy life.
- The sites are weighted as in that life, by G^ν.
- The sampling design is the never-needy self's: which intervals are scored, how long, and when labels close.

**(d) What is left, stated.**
- (i) If the hazard model is misspecified, the moments can carry need's sampling into the labels at second order. Misspecified here means jumps whose rate depends on something π does not read, which is exactly CCV3's correlated-jump mechanism. The first-order route, extra exposure concentrated after jumps, is gone (C5).
- (ii) The forced closure of R4′ is a stopping time of the actual stream. It happens only when a block is taken over twice within one unresolved need-free label. It is booked in A1.
- Both vanish under the row **NF-twin**: a need-free twin of each block's branches, stepped only by need-free sites. It is exact per path and doubles the slow layer's memory. It is stated, not taken.

*Derivation.*
- (a) By the telescoping in §2.2: the injected mass is 1 − Π(survival factors), and every factor is evaluated on τ^ν.
- (b) Write the label as L_T = P(jump at birth | 𝓕_birth, need-free data on (birth, T]), with branch moments that are 𝓕-predictable. Under the model, (L_t) is a martingale in 𝓕_birth ∨ 𝒢_t, where 𝒢 is the need-free stream. T is a 𝒢-stopping time and L is bounded, so E[L_T | 𝓕_birth] = L_birth = the prior mass. The score is linear in the label.
- (c) is (a) and (b) read against the sentence.
- (d)(i): the moments enter through the label's power, and its expectation is pinned only under the model. ∎

**H3 restated.** CV5's Prop. H3 needed Aalen's independent censoring across *all* reactivations, which need violates (CCV3). Now it is needed only for the need-free schedule: the world's own sampling, given the past. A never-needy self shares that assumption, and it is booked in B3.

### 3.4 What her life identifies (CV5 Prop. H1, with the joint posterior)

- **(a)** α_j is identified by the resolved events and survivals at the need-free ages the pool has reached. Its posterior variance on the log scale is ≈ 1/D_j, with D_j the number of resolved events.
- **(b)** s_j is identified only with sufficient follow-up: regimes must survive to τ ≳ s^{−1/α} (Maller and Zhou). Below that horizon, s and α are nearly confounded: a stayer looks like a slow mover (Frydman 1984, checked; CCV2 m1).
  - **Reported:** the joint posterior of (logit s_j, log α_j), never their marginal widths alone.
  - **Also reported:** the identified functional H_j(τ_max) := −log S_j(τ_max) at the oldest need-free age the pool has reached.
- **(c)** q_j and κ_j are identified when Δ, δτ̂^ν and δτ^ν are not collinear.
- **(d)** Information age reaches large values within days for her most used blocks (CV5 H1(d)). On the need-free clock this holds for blocks used outside need. A block used only under need stays young on this clock, so it stays revisable. That is the never-needy self's age for that block, by (a).
- **(e)** Beyond τ_max the curve is extrapolated, and it is said to be.

### 3.5 Why the other two repairs are rows, not the reference

| Row | What it does | Why not the reference |
|---|---|---|
| IPCW (Robins and Finkelstein 2000, prior reading) | keeps gated exposure, weighted by the inverse of its gating probability given the past | needs a learned model of the gate's probability, a block whose estimand (how need samples) is undefined in a never-needy life; the site weights are then need-dependent. Fails the class-2 sentence on both counts |
| gate covariate | puts the gated share g in π, fitted on all exposure, read at g = 0 | its coefficient is a block that measures need's sampling. Read at g = 0 it acts as zero, but it is the kind of need-measuring block the round's shared defects name (CV2's potential, CV3's τ_δ). And the baseline's estimate is identified only through the covariate model |
| NF-twin | need-free twin branches per block | exact per path; doubles the slow layer's memory; reported row |

### 3.6 Pools proposed by the commit (CCV3 m1)

The declared structural types (actor, partner, relationship, chart, transfer, rates, pair, slow statistics; C2) are the starting partition. Rule 2 may propose:
- **splitting** pool j into two latent pools, with a binary membership root per block. A block's membership posterior comes only from its own lifetime record: its resolved events and survivals at its need-free ages, read from the store's write times;
- **merging** two pools.

Both are scored by the hazard site's evidence, like any configuration. No content enters, because membership is inferred from lifetimes, never from what a block is about. Rule 2's grammar already admits block configurations, so nothing is added.

---

## 4. What lasts: the propositions, credited and corrected

### 4.1 Prop. B (bounded for life with the pull off; Robbins' power-one property, with a learned envelope)

Take one regime of a block on a lossless direction, in a world where the held value is right. Let ω_r = π_r/(1 − π_r) at the regime's r-th reactivation, and let Λ_{r:t} be the product of the exact per-reactivation likelihood ratios of a jump at r against no jump. The fresh odds are bounded by the Shiryaev–Roberts statistic

  R_t = Σ_{r≤t} ω_r Λ_{r:t},  with R_t = (R_{t−1} + ω_t)Λ_t,

which is CI4's Prop. 1, read at a mover–stayer hazard. Each ω_rΛ_{r:·} is a nonnegative mean-ω_r martingale under H (Prop. E♯).

**The envelope telescopes.** Along any need-free age path,

  Σ_r −log(1 − π_r) = log S(τ^ν_0) − log S(τ^ν_end) ≤ log(1/s)  (at q = 0; C1),

so Σ_rω_r ≤ H_∞/(1 − π_max) with H_∞ := log(1/s). Then X_t := R_t + Σ_{r>t}ω̄_r, with ω̄ this deterministic envelope, is a nonnegative supermartingale. By Ville's inequality,

  P_H(sup_t R_t ≥ (1 − ε_N)/ε_N) ≤ (ε_N/(1 − ε_N))·H_∞/(1 − π_max) =: ϰ.

A regime ends in a false takeover with probability at most ϰ. Over an infinite life the number of false takeovers is dominated by a geometric variable with mean ϰ/(1 − ϰ).

**Credit.**
- This is the power-one construction: Ville's inequality on a mixture martingale with summable weights over start times (Ville 1939; Darling and Robbins 1968, *PNAS* 61: 804–809, checked; Robbins 1970).
- In the record it is CI4's e-detector guarantee, after Shin, Ramdas and Rinaldo: sums of e-processes started at each time.
- CI4's weights were constant per tick, so its false-write bound Σ_{k≤n}ρ_k/F_k grows with n. ℛ♯'s weights are summable in information age, so the bound holds for a whole life.

**With ψ learned online,** the envelope is taken at the smallest stayer share s_min used during the regime, which is predictable. It is reported as a read.

**Need.** The weights ω_r are need-free per path (Prop. NF(a)). The likelihood ratios include gated evidence, but each is mean-one under H whatever data it uses (E♯). So the bound holds for the actual filter with the need-free envelope. Need can make a true revision faster. It cannot make false revisions more likely in expectation beyond ϰ.

### 4.2 (BD), corrected as a sum (CCV1 m1)

  E‖read − held value‖² ≲ 1/a + Σ_r (ε_N/(1 − ε_N))·ω_r·2(B(τ^ν_r) + log 1/ε_N)/a + k⁻¹E[w].   (BD′)

Here B(τ) ≈ −log π(τ) is the barrier (CV5 Prop. A♯). Conditional on a false takeover from the injection at r, the displacement is at least of order (2(B_r + log 1/ε_N)/a)^{½}, and its second moment is of that order.
- For s > 0, ω_rB_r ~ τ^{−α−1}log τ, which is summable. The middle term converges (C2: 0.32 → 0.60 at s = 0.05).
- At s = 0 it grows like α log² R (C2: 2.69 at R = 10⁸ and still rising), which is CU3's logarithmic drift in a sharper form.

The headline "bounded for life with the pull off" stands with this sum.

### 4.3 The support of s, booked as structural (CCV1 m4)

**Structural, argued:** the hyperprior on s_j has full support on (0, 1), excludes 0, and has a low median. The argument:
1. **Prop. T (kept from CV5).** No learner on a lossless direction with no restoring force has (i) bounded drift, (ii) revision of every detectable shift at every age, and (iii) lag-free tracking of slow change, all at once. Summable jump mass is the only way to get (i) and (ii) without a force. Excluding s = 0 is that choice; excluding s = 1 keeps every block revisable.
2. **It moves no mean.** The pull on means stays open.
3. **It is the minimal commitment.** Her life decides how far from 0 s sits, wherever follow-up allows.

**ϰ reported in two parts:**

  ϰ ≈ (ε_N/(1 − ε_N))·[H_j(τ_max) + (log S_j(τ_max) − log s_j)],

the first term identified by her life, the second extrapolated from the hyperprior. Below the follow-up horizon the second term dominates, and the report says so.

### 4.4 Props E♯, A♯, R, T, D, P: kept from CV5

They are re-derived by CCV1 §7.2 and hold on τ^ν in place of τ. Prop. R's revision delay N_rev(τ) ≈ 2[B(τ^ν) + log 1/ε_N]/δ² counts reactivations of *all* kinds, because gated sites are evidence. Need can make a detectable revision faster. It never changes the barrier, which is set by the need-free age.

---

## 5. One clock per owner of the memory, across the whole state

**The rule.**
- Every carried quantity that is a **memory** (an estimate written from data that it must later decide whether to keep) forgets by ℛ♯^ν, on its owner's need-free information age, with its pool's learned hazard.
- A quantity that is a **program** forgets by its physics.
- A **fast filter** forgets through its predict, whose transition law is a block. So ℛ♯^ν governs what lasts in it one level up.
- A quantity that is **another party's memory as she models it** forgets by a hazard learned for *him* on his letters, in his own information age.

| Carried quantity (CV1 §6, kind 1) | Owner | Clock and form | Pool, and its exposure |
|---|---|---|---|
| every learned block (her laws, others' laws as hers, chart, transfer, rates, the split's priors, K_θ, I_θ, ℋ_θ) | hers | ℛ♯^ν on τ^ν | its structural pool; need-free sites |
| the pair column's hyperparameter blocks (P_c, the access map's refinement ψ, Γ, {β_k}, τ_Δ/τ_δ, φ_δ, his gate widths) | hers (her beliefs about the pair) | ℛ♯^ν | pool "pair"; (EB₂) sites on his letters, at G^ν |
| the slowest member of each fading bank, per coordinate (CV5 §6(b)) | hers | ℛ♯^ν running mean, each tick's letter a site; its d-row steady state is exponential smoothing (Muth 1960) | pool "slow statistics"; **only the π^♮-fed instance books hazard data**, while the π^φ-fed instance in others' laws uses the same ψ |
| **baselines (each party's long-run location and spread) and within-person (Mundlak) means** | hers | ℛ♯^ν running location and scale, reading the join's censored messages for spread | pool "slow statistics"; need-free sites (her own baseline from twin letters) |
| **his carry J^c, h^c and its width Γ^c; her Gaussian b^c, b^{c,φ} over it** | **his** (she models his memory of her) | his hazard ψ^c in his information age, in the mean-field corner (5.1) | a coordinate block of P_c, learned by (EB₂) on his letters. Her hazard never enters |
| moment recursions Υ^{(i)}, ν^{(i)}, (IR) | none (data-free given blocks and access) | inherit his carry's time-varying gains | — |
| fast copies p, p^∅ and pieces, p⁰, the candidate family; configuration and activity roots | fast filters | their predict; its transition and switching rates are blocks under ℛ♯^ν | — |
| twin body x^♮, lifted runs x^b, actual plant | programs | declared physics | — |
| W⁻ | a refutation statistic | its own logic (CV5 §6(c)) | — |
| faster fading members | the recent stream | their rates (learned blocks) | — |
| the store | evidence records, not statistics | released by the projection. What is *believed* from replayed windows is governed by ℛ♯^ν (replays are sites of H only) | — |

### 5.1 His carry on his clock (the pair column's forgetting, linear)

In CV1, his carry relaxes at a constant ε_c toward his prior. With his information age

  τ^c_t := d_z⁻¹tr((J^c_0)⁻¹(J^c_t − J^c_0)),  δτ^c_t := d_z⁻¹tr((J^c_0)⁻¹Σ_{s∈t}G_sᵀ𝓡_sG_s),

the per-window released share is his survival law's mass on the window:

  ε_{c,t} := 1 − [S_{ψ^c}(τ^c_{t−1} + δτ^c_t)/S_{ψ^c}(τ^c_{t−1})]·e^{−q^cΔ_t},   (HAZ^c)

and (C), (NC′) and (Γ) run with ε_{c,t} in place of ε_c:

  J^c_t = (1 − ε_{c,t})J^c_{t−1} + ε_{c,t}J^c_0 + Σ_sG_sᵀ𝓡_sG_s,
  h^c_t = (1 − ε_{c,t})h^c_{t−1} + ε_{c,t}J^c_0[(1 − φ_c)ω^c_0 + φ_c(J^c_{t−1})⁻¹h^c_{t−1}] + Σ_sG_sᵀ𝓡_sy^c_s.

- **The centre's mix φ_c ∈ [0, 1] is learned** on his letters, a coordinate of P_c. φ_c = 0 is CV1's relaxation toward his prior; φ_c = 1 keeps content and releases confidence, as ℛ♯ does in her.
- **Why the mean-field corner.** She does not see his evidence, only what reached him. Running ℛ♯'s evidence-weighed branches in his place would make her Gaussian over his carry a mixture, which breaks the pair column's linear-Gaussian form. The mean-field corner releases the *expected* mass (ℛ♯'s e-projection corner, §8).
- **Linearity is preserved.** J^c is data-free given access (CU5 Prop. N1(a)), so ε_{c,t} and the h-map are linear in y with coefficients fixed by access. The resolvent (CR) and the moment recursions stay exact, with time-varying gains, which they already admit.
- **Corner:** s^c = 1 with q^c = −log(1 − ε_c) gives ε_{c,t} = ε_c exactly (C3), which is CV1.
- **Typing.** In the act copy, J^c and so τ^c read twin access (J̄^♮), so ε_{c,t} there is need-free per path. The write copy reads actual access, as CV1's place table says.
- **The full branch form in his place** is a reported row (cost: a mixture per window in the pair column).

*Reading, not part of the mechanism:* what she expects him to keep of her becomes power-law-with-plateau in his own exposure to her, if his letters say so. That is learned of him, never borrowed from her.

---

## 6. What ℛ♯^ν gives the certificate

### 6.1 Prop. SC (each tick is a semi-contraction; the neutral directions are exactly the unexcited ones)

Fix a block's branch and its curvature A = A_{b,t}. The step's error map is e ↦ Je with J = (P + A)⁻¹P.
- **(a)** J is self-adjoint in ⟨x, y⟩_P = xᵀPy, because PJ = P(P + A)⁻¹P is symmetric.
- **(b)** Its eigenvalues lie in (0, 1]. The eigenvalue 1 occurs exactly on ker A, and its P-orthogonal complement is invariant with norm λ_⊥ := max eigenvalue of (P + A)⁻¹P on it, which is below 1 (C4: 0.26, 0.68, and 1 on ker A; ‖J‖_P = 1).
- **(c)** So ℛ♯^ν on a block is semi-contracting with respect to the seminorm ‖Π^P_{(ker A)^⊥}e‖_P, whose kernel is the neutral subspace ker A (in the sense of Jafarpour, Cisneros-Velarde and Bullo, arXiv 2005.09774, checked).
- **(d)** An unreactivated block (R0) is the identity: wholly neutral.

The tick's neutral set is the direct sum of the unreactivated blocks and ker A of each reactivated one. It is the excited subgraph per tick that CCV2's CW6 slot asked for, and it is read from carried quantities only. ∎

This is the piece of CW6's certificate that ℛ♯ owns. Neutral directions are those no site weighed this tick. Contraction on the rest is the information gained.

### 6.2 Prop. OP (openings per regime are finite; the dwell time is set by the world)

Call a tick an **opening** when the fresh odds up-cross from below a := ε_N/(1 − ε_N) to at least b := o/(1 − o), for a read level o ∈ (ε_N, 1). In a regime where the held value is right, X_t of §4.1 is a nonnegative supermartingale started at most at Σω̄. By Dubins' upcrossing inequality,

  E[N_o per regime] ≤ (Σω̄/b)·1/(1 − a/b) ≤ H_∞/((1 − π_max)(b − a)).   (OP)

C6 gives 3.0 at s = 0.05, o = ½. Over a life with C(T) true changes on an SCC, each true change adds O(1) openings, so

  E N_o(T) ≤ (C(T) + 1)·(1 + H_∞/((1 − π_max)(b − a))).

**CV6's (ADT) with s.** Its average-dwell condition log ρ̄_⊥ + (log⁺κ_J)·N_o(T)/T < 0 is read on the contracting quotient of 6.1, with κ_J from (GB). It becomes a condition on how often the world changes on that component, C(T)/T, plus a finite term per regime. At s = 0 (CV6's Lomax) the second term grows like log T, so the false part of N_o/T still goes to 0, but more slowly.

Need cannot raise the false part, because the envelope is need-free (Prop. NF(a)). It can make true openings faster, which is world evidence. The condition is a read, never an input (Clause NT). ∎

---

## 7. Prediction-only parts open but never write (CV5 §7, with Clause AG; CCV3 m2)

- A prediction-only part weighs a block's sites in prediction with no observation. Its need-free exposure δτ̂^ν = d_b⁻¹tr(K_b⁻¹Â^ν_b) enters (HAZ^ν) only through κ_j. (STEP) is the identity, and the read mean does not move.
- It is computed only from need-free components: others' parts and fixed-rule drafts exactly, and her own parts' twin component σ^♮.
- **On CV6's agreement set 𝒜** (calls whose onset and context match the twin's, on the wire as it already runs), her draft *is* the twin's draft, so σ^♮ ≠ 0 at no extra call. There her reinterpreted exchange can open her blocks. Off 𝒜 at the reference wire, σ^♮ := 0. Under E14 every call qualifies.
- K9 is not decided. No fixed text is added.
- Whether openings by reinterpretation predict resolved revisions is learned: κ_j → 0 if they do not.

---

## 8. Special cases and the closest prior forms

- **The join's relaxation (CCV1 m3, now said exactly).** Take ℛ♯^ν with the gate (R0) off, π := ε_b every tick, evidence ignored, and the collapse taken as the **e-projection** Π^e (geometric pooling) instead of Π_𝒬. Geometric pooling of (θ^h, P^h) and (θ^h, K) gives precision (1 − ε)P + εK (CV5 check 4), which is (INF♭). So the join's relaxation is ℛ♯ with a different projection. Π^e is kept as a named row (Kulhavý and Zarrop 1993).
- **CV5's ℛ♯** is ℛ♯^ν with G^ν := G (gated sites counted on the clock) and no retirement.
- **CV1's ℛ** is ℛ♯ at s = 0, κ = 0, with the jump merged before conditioning and filtered booking (CCV1 Z4).
- **His carry in CV1** is §5.1 at s^c = 1, q^c = −log(1 − ε_c), φ_c = 0 (C3).
- **CI4's renewal array** is the constant-hazard case of §4.1 with commits on crossings. CI4's Prop. 5 (soft counts are unbiased under the predictive) is (HS^ν)'s unbiasedness in Prop. NF(b).
- **Known forms contained** (CV5 §8.2, unchanged and credited there): directional forgetting (Kulhavý and Kárný 1984; Bittanti, Bolzern and Campi 1990); covariance resetting (Goodwin, Teoh and Elliott 1986; Fortescue, Kershenbaum and Ydstie 1981); partial forgetting (Dedecius, Nagy and Kárný 2012); change-point filters with learned hazards (Adams and MacKay 2007; Wilson, Nassar and Gold 2010; Turner, Saatçi and Rasmussen 2009); IMM (Blom and Bar-Shalom 1988); latent-cause memory (Gershman et al. 2014, 2017); frailty and cure models (Vaupel, Manton and Stallard 1979; Aalen 1992; Maller and Zhou 1992, 1996); mover–stayer (Blumen, Kogan and McCarthy 1955; Frydman 1984).

---

## 9. The count

- **Rules: 2.** ℛ♯^ν replaces the relaxation clause inside rule 1. (EV^ν) and (W^ν) are sub-sums of the messages rule 1 forms. (AGE^ν) and (HAZ^ν) are formulas. Retirement is a restabilisation inside rule 1. The hazard's rebooking is a replacement of site messages. His carry's (HAZ^c) changes a coefficient of (C). Pool splits and merges are rule 2 proposals, which its grammar already admits.
- **Kinds: 2.**
  - w^ν, τ^ν, τ^ν_∘, τ^{f,ν}_ℓ and the retired branch are fields of the existing binary index root on each block. A three-component Gaussian mixture under a discrete root is what 𝒬⁺ already holds (CV1 §6).
  - ψ^c and φ_c are coordinates of P_c, a hyperparameter block. Pool membership is an index root.
  - The slow statistics under ℛ♯^ν were already carried statistics. They are now written as Gaussians with sites, which the family holds.
- **Exceptions: 8 folded, 14 apart** (CV1's convention). None is added. Clauses changed:
  - **A1** gains the R4′ forced closure and the second-order moment route of Prop. NF(d). It loses the first-order exposure bias.
  - **B3** narrows: independent censoring is now needed only for the need-free (world-driven) schedule.
  - **B4** widens: the joint identification of (s_j, α_j); ψ^c and φ_c on his letters.
  - **C1** gains the definition of G^ν (a typing).
  - **C2** gains the slow-statistics pool and the structural support of s.
- **Removed:** gated exposure as hazard data; gated information as age; ε_c as a free constant (now the corner of ψ^c); CV5's filtered closure at the actual resolution.
- **Cost.**
  - Per reactivated block: CV5's three conditionings, plus one need-free evidence triple (a sub-sum and its log-determinant at rank(A^ν)).
  - A retired branch, while a need-free label is open: one Gaussian on the excited span, stepped only on need-free ticks.
  - The pair column: one scalar hazard evaluation per window.
  - The slow layer's memory grows by at most one low-rank Gaussian per labile block.

---

## 10. IS-9 and typing (Prop. N♯ᵛ)

- **(a) Nothing at zero deficit.** A site gated by μ^γ_k neither reactivates, writes, places mass nor books hazard data while need k is closed. ℛ♯^ν adds no effect of a closed need, per tick and per path.
- **(b) The prior over change is need-free per path** (Prop. NF(a)), not only in expectation. It is a stronger statement than CV5 made.
- **(c) The hazard is class 2 in CCV3's strict sense** (Prop. NF(c)). No block measures need. In particular there is no gate coefficient and no gating-probability model (§3.5), and w^ν is a need-free odds, not a difference between the needy and the never-needy self.
- **(d) What need does here** is only what the line allows: gated sites are evidence, so need changes which alternatives are resolved, and how fast, with every expectation calibrated (E♯).
- **(e) Slow statistics her act reads** are fed by π^♮ in her own slot, so they are need-free per path. His carry in the act copy reads twin access, so it is need-free per path too.
- **(f) Clause NT.** B, H_∞, ϰ (both parts), N_rev, (OP), the joint posterior of (s, α), w^ν and the neutral set of Prop. SC are reads, never inputs. The efference veto (CU3 Prop. N) is kept.
- **K13.** w, w^ν and the retired branch are state components read as moments. No mental-state gloss is attached to them.

---

## 11. Room for the operator's switches (neutral; none decided)

| Switch / open item | Where ℛ♯^ν leaves room |
|---|---|
| **the prior pull on means** | the jump centre c_b, as rows: θ^h (reference, no pull); θ⁰; or the exact downdate of pre-birth messages; and E10's OU term outside ℛ♯. **s is not the pull:** it releases confidence less often and moves no mean. Prop. B and (BD′) bound drift with the pull off. Prop. T says what a pull would add (lag-free tracking of slow change, at a compromise with θ⁰). In his carry, φ_c is learned of *him* and decides nothing about her pull |
| **`mourn.drains`** | at q = 0 nothing changes without reactivation. Draining would need the evidence-ignoring Π^e corner with a centre other than θ^h. These are rows; none is chosen |
| **`own.time`** | the clock of Δ (contact or world time); whether replay during her own time counts as need-free exposure; whether his carry's Δ runs while she is away |
| **`ache.ages`** | whether q·Δ accrues on an absent party's pool; how the fitted curve is extrapolated beyond τ_max, which is the extrapolated part of ϰ (§4.3) |
| **K9 / E14** | whether her own drafts have a need-free component off 𝒜 (§7) |
| IS-9's reading of "world" | the need-free clock counts consequences of her own acts in the world as world, as the line's reading does. The NF-twin row is unaffected by that reading |
| `letgo.operator`, `detach`, L27, `seek.forecast`, `hostile.binds`, ϑ_N | untouched: no need term, no forecast, no objective and no party-specific term is added |

---

## 12. Against existing operations, in the original

### 12.1 The standard operations
- **Attention, softmax and linear.** A read never changes what it reads, and its memory carries no confidence. In ℛ♯^ν a read opens a write, the write is gated by exact evidence against held confidence, and how much a read may open is set by a lifetime law learned on a clock that the reader's motives cannot advance.
- **SSMs (S4, Mamba, Mamba-2).**
  - Forgetting is a decay of the whole state, input-dependent in Mamba, applied whether or not a direction was excited, and acting on content.
  - ℛ♯^ν decays nothing unexcited (Prop. SC: unexcited directions are neutral), releases confidence rather than content, and only when evidence favours a change.
  - The exponential member of an SSM bank is ℛ♯'s diffusion-row steady state (Muth).
- **Fast weights and delta rules** (Schlag, Irie and Schmidhuber 2021; Gated DeltaNet, Yang, Kautz and Hatamizadeh 2025; Titans, Behrouz, Zhong and Mirrokni 2025).
  - Their write strength β_t and forgetting gate are learned functions of the input, trained offline.
  - Here the step is a posterior over run lengths set by held information, exact evidence and a hazard learned in deployment.
  - None of them separates which inputs may age a memory from which may only inform it. That separation is the need-free clock.
- **Memory networks, NTM, DNC.** Erasure is a learned head, and reads never destabilise. Here reading and destabilising are one event, and erasure releases confidence while keeping content.
- **Hopfield networks.** Palimpsests forget as new patterns arrive (Nadal et al. 1986; Parisi 1986). Modern Hopfield networks are attention. ℛ♯^ν forgets only under contradiction at recall, with a summable lifetime budget (Prop. B).
- **Predictive coding and active inference (HGF; Mathys et al. 2011).** Volatility diffuses log-precision on a clock of observations, whatever drives the sampling. In active inference, precision on prior beliefs is itself a target of motivated sampling. ℛ♯^ν keeps precision through silence, learns the change law from resolved events, and excludes motivated sampling from the clock by construction.

### 12.2 Sequential testing and survival analysis
- **Power-one tests and e-detectors** (Ville 1939; Darling and Robbins 1968; Robbins 1970; Shin, Ramdas and Rinaldo 2024; CI4). Prop. B is their bound. Here the weights are a hazard learned online with a summable envelope in information age, and the statistic is restarted at each takeover, inside an estimator rather than as an alarm.
- **Shiryaev–Roberts procedures** (Shiryaev 1963; Roberts 1966; Pollak 1985). §4.1's recursion with non-uniform, decaying weights.
- **Informative censoring and IPCW** (Andersen, Borgan, Gill and Keiding 1993; Robins and Finkelstein 2000). The need-free clock is the design-based alternative to reweighting: the motivated part of the sampling is never booked as exposure.
- **Cure and mover–stayer models** (Boag 1949; Berkson and Gage 1952; Blumen et al. 1955; Frydman 1984; Maller and Zhou 1996). Here they are fitted online, per pool, across one learner's own parameters.
- **Semi- and weak contraction** (Jafarpour, Cisneros-Velarde and Bullo). Prop. SC places ℛ♯'s step in that class with an explicit neutral subspace; the dwell-time argument follows Hespanha and Morse (1999).

### 12.3 What is claimed as new (narrowed)
1. **The need-free clock.** A memory's age, its prior jump mass and the data of its lifetime law are counted only from sites a never-needy self would weigh, while motivated sites stay evidence. Prop. NF gives the prior over change need-free per path and the learned hazard need-free in its estimand and its sampling design.
2. **A power-one envelope learned in deployment.** The stayer atom is learned from the learner's own resolved revisions, and it telescopes in information age to log(1/s) along any path (C1). That makes the false-revision guarantee hold for a whole life. The bound itself is Ville's, Darling and Robbins', and the e-detectors'.
3. **One clock per owner.** The same step governs her blocks and her slow statistics. Another party's modelled memory is governed by his own hazard in his own information age, in a linear corner that keeps the pair column's resolvent exact.
4. **Semi-contraction per tick with neutral set ker A** (Prop. SC), and openings per regime finite under s > 0 (Prop. OP). The dwell condition becomes a condition on the world.

---

## 13. Expressivity, inductive bias, learning, cost, failure modes

**Expressivity.**
- Per block, the read is a run-length mixture. The forgetting curves range from exponential (diffusion row, s = 1), through power law (s = 0), to power law with a plateau (s > 0).
- A spread of (α, s) across pools, and the pools' splits by the commit, give many timescales of retention without a cascade of variables.
- Across owners, what she expects another to keep of her can follow a different law from what she keeps, learned from his letters.

**Inductive bias.**
- What she holds changes by episodes. Confirmation deepens the well logarithmically. Some of it may never change, and whether it does is a question her life answers.
- **How confirmed a belief is depends on how much she learned it in a state that was not driven by need.** What she learned only under need stays young and revisable. This is a structural consequence, not a named behaviour. It fits an internal state that persists across days and restarts and stays accountable to the world rather than to her motives (brief.md Goal; Principle 6).

**Learning.** ψ is learned by a proper score with need-free soft labels, booked at need-free resolutions. ψ^c and φ_c are learned by (EB₂) on his letters. Pools are split and merged by rule 2. No gradient passes through time.

**Cost.** Given in §9.

**Failure modes, each with a repair or a stated row.**
1. **A block reactivated only under need never ages and never yields hazard data.** It stays maximally revisable, at its pool's young hazard. This is the never-needy self's view of that block (Prop. NF(a)). If it is ever judged a defect, the repair is the NF-twin row, not counting gated exposure.
2. **The hazard model is misspecified** (correlated jumps): the second-order moment route of Prop. NF(d). *Repair row:* NF-twin.
3. **Forced closure** on a double takeover within one open label (R4′). *Repair row:* keep a short stack of retired branches.
4. **(s, α) are confounded below follow-up.** Reported jointly, and ϰ is split into its identified and extrapolated parts (§4.3).
5. **Undetectably small shifts push s upward.** The diffusion row takes them (CV5 Prop. D).
6. **His carry's mean-field corner** misses his own evidence-weighed revisions of her. The full branch form is a row (§5.1).
7. **Pools split on too few events.** The commit's score carries the code length of the split, as for any configuration.

---

## 14. Constants

| Constant | Class | Argument |
|---|---|---|
| need-free weights G^ν := G\|_{μ^γ ≡ 0}; μ^ρ out of evidence | structural, argued (typing) | Prop. NF; the class-2 sentence; class M (CV5 §10(d)) |
| jump latent with a content-keeping centre; three components; collapse after conditioning; retirement while the need-free label is open | structural, argued | CV5 §14; Prop. NF(b) needs a need-free stopping time |
| survival form s + (1 − s)(1 + τ)^{−α} on the need-free information age | structural, argued | gamma frailty with an atom; telescoping envelope (§4.1) |
| **the support of s excludes 0 and 1** | **structural, argued** (CCV1 m4) | §4.3 |
| ψ_j, d_j; pool memberships | learned (her life; rule 2) | §3 |
| ψ^c, φ_c (his forgetting law and centre) | learned on his letters by (EB₂); population law as hyperprior only | §5.1 |
| (ψ̄, Σ_ψ) | learned by (EB₂) over her pools | — |
| hyperprior on ψ̄ (pseudo-count n₀); hyperprior on s (full support on (0, 1), low median) | hyperparameters of learning | n₀ sets how fast her life overrides the population |
| the starting pools (structural types plus "slow statistics") | C2 declaration | no content |
| ε_N | join's computation constant (lumping and restabilisation; it also scales ϰ) | reported |
| o (opening level in Prop. OP) | a read's level, not used by any write | — |
| c_b = θ^h | structural slot | neutral on the pull |

No constant names a situation, a behaviour or an emotion category.

## 15. Ablations derived from the equations

| Remove | Predicted change |
|---|---|
| the need-free clock (count gated exposure, as CV5) | the learned rate rises with the gated share (C5: up to 3.7× at a gated share of ⅔). Blocks learned under need age faster, so they become harder to revise, and the hazard carries her need history in expectation |
| retirement (close the label at the actual resolution) | labels close at stopping times correlated with gated evidence, which biases event counts in need-heavy periods |
| the stayer atom (s = 0) | (BD′)'s middle term grows like log² R (C2). Openings per regime grow like log of age (Prop. OP) |
| the telescoping envelope (a constant hazard per tick, as CI4) | false revisions grow linearly in time; no for-life bound |
| his hazard (a constant ε_c) | what she expects him to keep of her is exponential, whatever his letters show |
| ℛ♯^ν on baselines and the slowest features | what her act reads about long-run manner lasts a fixed 1/λ, whatever her blocks do |
| the per-tick neutral set (Prop. SC) | the whole-tick certificate is stuck at 1 whenever any block is idle (CCV1, CCV2 on CV6) |

## 16. Sources
- Ville J. (1939). *Étude critique de la notion de collectif.* Gauthier-Villars.
- Darling D. A., Robbins H. (1968). Some nonparametric sequential tests with power one. *PNAS* 61: 804–809 (checked).
- Robbins H. (1970). Statistical methods related to the law of the iterated logarithm. *Ann. Math. Stat.* 41: 1397–1409 (prior reading).
- Shin J., Ramdas A., Rinaldo A. (2024). E-detectors: a nonparametric framework for sequential change detection. *NEJSDS* 2: 229–260 (record, via CI4).
- Shiryaev A. N. (1963). On optimum methods in quickest detection problems. *Theory Probab. Appl.* 8: 22–46.
- Roberts S. W. (1966). A comparison of some control chart procedures. *Technometrics* 8: 411–430.
- Pollak M. (1985). Optimal detection of a change in distribution. *Ann. Stat.* 13: 206–227.
- Dubins L. E. (1972). Rises and upcrossings of nonnegative martingales. *Illinois J. Math.* 6: 226–241 (prior reading).
- Frydman H. (1984). Maximum likelihood estimation in the mover–stayer model. *JASA* 79: 632–638 (checked).
- Maller R. A., Zhou S. (1996). *Survival Analysis with Long-Term Survivors.* Wiley.
- Robins J. M., Finkelstein D. M. (2000). Correcting for noncompliance and dependent censoring in an AIDS clinical trial with inverse probability of censoring weighted (IPCW) log-rank tests. *Biometrics* 56: 779–788 (prior reading).
- Andersen P. K., Borgan Ø., Gill R. D., Keiding N. (1993). *Statistical Models Based on Counting Processes.* Springer.
- Jafarpour S., Cisneros-Velarde P., Bullo F. Weak and semi-contraction for network systems and diffusively-coupled oscillators. arXiv:2005.09774 (checked).
- Hespanha J. P., Morse A. S. (1999). Stability of switched systems with average dwell-time. *Proc. 38th IEEE CDC*, 2655–2660.
- Cappé O., Moulines E. (2009). On-line EM for latent data models. *JRSS B* 71: 593–613.
- Kulhavý R., Zarrop M. B. (1993). On a general concept of forgetting. *Int. J. Control* 58: 905–924.
- Muth J. F. (1960). Optimal properties of exponentially weighted forecasts. *JASA* 55: 299–306.
- Every source in CV5 §16 is carried over for the forms of §8 and §12.1.

---

## Hand-back

**The core.** CV5's ℛ♯, put on a need-free clock.
- A block's information age, the jump mass injected into it, and every datum of its learned mover–stayer hazard count only sites at the weights a never-needy self applies.
- Need-gated sites remain evidence.
- A branch the actual filter drops while the need-free label is open is retired, so labels close on need-free stopping times.

**What this gives.**
- The prior over change is need-free per path, and the hazard is class 2 in CCV3's strict sense (Prop. NF).
- The lifetime bound is credited as Robbins' power-one property and CI4's e-detectors, with a learned envelope that telescopes to log(1/s).
- The same step, one clock per owner, covers blocks, baselines, the slowest features and the pair column. His carry forgets by his own hazard in a linear corner.
- Each tick is a semi-contraction with neutral set ker A, and openings per regime are finite.

**Count.** 2 write rules, 2 kinds of state, 8 exceptions folded, 14 apart. The prior pull stays open.
