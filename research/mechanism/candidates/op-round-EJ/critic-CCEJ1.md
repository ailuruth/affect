# Critic CCEJ1, round EJ: mathematics and depth

Critic CCEJ1, 2026-12-21. This review covers EJ1–EJ6 against op-round-EJ/00-brief.md (its Critique section followed as written) and the operator decision of 2026-12-21: at most three equations; learned, not derived; trained end to end on real interaction data such as Seamless Interaction; no named situations or behaviours; every objection with a repair. I read the decision (problem-core-operation.md, last section), brief.md (Goal, Principles), the top of report.md (summary, the open list with its context notes, Report 134), all six EJ files, their EI parents where the EJ files change them (EI1's lines and where-list, EI3, EI4, EI5 and EI6 display lines and identities, EI2 §11–§12), CCEI1 in full and CCEI2 and CCEI3 for their binding facts, rulings and picks, and CCEH1's count section for the token convention.

**My angle.** I re-derive the equations on one token footing, check identities and nestings (the clocked vol × td gain, the stable two-rate step, certainty per write group, the interval-censored likelihood, `order = 2+`, the masked momentum input, and every join written this round), and place each operation against attention, SSMs, linear attention and fast weights, gated cells, memory networks, Kalman fast weights and each new field's own literature.

**Method and limits.**
- Every identity marked ✓ was re-derived by hand in this review.
- Private checks in /tmp/claude-0/CCEJ1/ are **not evidence**:
  - len.py and len2.py: CCEH1's token script, copied unchanged from /tmp/claude-0/CCEI1/, run over every display block of EI1, EI3–EI6 and EJ1–EJ5;
  - checks.py (numpy only):
    - (a) E[Z²] in vol × td under a group floor and under a per-row floor, two rows of different noise, calibrated model;
    - (b) the chain-rule gradient of EJ1's stable χ at a = d under three conventions for min and |·|;
    - (c) the fp32 rounding of a per-frame decay factor e^{−0.1 r} for slow rates;
    - (d) the budget sums of my proposed set from EJ6's blocks.
- **From memory, and said so where used:** Prentice and Gloeckler 1978 (grouped-time proportional hazards, cloglog link); Haslinger, Pipa and Brown 2010 (discrete-time rescaling); Jensen 1953 (uniformisation); Ghahramani and Hinton 1996 (mixtures of factor analysers); Wolpert, Doya and Kawato 2003 (MOSAIC); Kulhavý and Zarrop 1993; Primiceri 2005; Tsitsiklis and Van Roy 1997 (TD with linear approximation); the passivity theorem for feedback interconnections (Desoer and Vidyasagar); Benna and Fusi 2016. No web page was read this round; nothing below rests on a quotation.

---

## Equation count first (one footing), and longer or shorter

**Convention.** CCEB1's, as kept through CCEI1: one rule on a stacked state counts once; a recurrence, or a selection that changes state, is an equation; a ring buffer, a cumulative sum, a histogram count, a stated MLP, a stated linear recurrence and a no-gradient ratio of decayed linear sums are primitives; a per-setting table of closed forms counts with its line; c_ℓ counts with the line that uses it. Ratios on CCEH1's len.py are the comparable quantity.

**Rulings this round** (each on a question a file put to the critics, or one I found):
- **`expm_fixed` (EJ1, EJ5) is a primitive.** It is a fixed-degree polynomial and a fixed number of squarings of a stated generator, with no state of its own, the same standing as EI6's matrix exponential. ✓
- **`inputs.clean` is a primitive** (a `where` and a z-score; no state). ✓
- **EJ2's validity-weighted filter F_α is a primitive, with a reason.** It is two stated linear recurrences, n and d, and an elementwise ratio n/(d + δ), and α carries gradient, so CCEI1's "no-gradient ratio" clause does not cover it. **At δ = 0 the ratio is itself a gated linear recurrence**: r_t = r_{t−1} + g_t(ū_t − r_{t−1}) with g_t = (1 − α^{Δt})v_t/d_t, a selective linear recurrence whose gate reads validity only. That is the brief's "linear recurrence" primitive with a data-independent-of-content gate. With δ > 0 it is that recurrence with a shrinkage toward 0 as d decays. I rule it a primitive on that ground. If a later file lets the gate read content, it becomes a fourth recurrence.
- **EJ2's (xR), the inverse regressor, counts with line (3).** R(y) is a softmax over quadratic distances times linear maps, not a listed primitive, so by the brief's Rule 1 it must sit inside one of the three lines. EJ2 displays it as a sub-expression of (3) and counts it there (482 tokens). The count stays 3. ✓
- **EJ4's `key = inverse` reading counts with line (3·i), for the same reason.** CCEI1 (J3) and CCEI3 called it "a per-frame function, count 3", and the count is 3. But its tokens belong to the line, so **the join is +39 % (C) and +50 % (S) on CCEH1's footing, not "identical"**. EH1's encoder key, sparsemax(W c), is a projection, so EH1's own count is unaffected.
- **EJ3's non-arrival statistic A^r_t** is a segmented cumulative sum of a detached quantity that enters only through a rank threshold: CCEH1's four tracker conditions hold, so it is a primitive. ✓ **EJ3's ∅ indicator is a hard rank selection that changes state** only through line (1)'s jump weight ε̄, which is already line (1). Count 3. ✓

| Design | Count | Parent | Designer's figure | Common footing (this review) | Serious | Minor | Out? |
|---|---|---|---|---|---|---|---|
| **EJ1** code base v5 | **3 per setting**; chain primary 2 | EI1 (and EI3, EI6 for the newly hosted settings) | S, C, cause, vol, td, td-C identical; vol × td −2.0 %; cause × td −0.3 %; coupling +12 % vs EI3; chain = / +2 % | **S 273 =, C 354 =, cause 298 =, vol 278 =, td 257 =, td-C 193 =; vol × td 297 vs 303 (−2.0 %); cause × td 315 vs 316 (−0.3 %); coupling (hosted) 343 vs EI3 307 (+12 %), vs EJ2's own 360 (−5 %: the hosted lines are not EJ2's, see EJ1-m3); chain 248 / 318 raw vs EI6 245 / 307** ✓ | 1 | 3 | no |
| **EJ2** coupling under masks | **3** (coupling, certainty per group, read) | EI3 (307) | +17 % (360) | **360: +17 % vs EI3; +34 % vs CCEI1's ruled comparator (269); +1.7 % vs EH1-C (354). Inverse arm 482: +57 % vs EI3** ✓ | 0 | 4 | no |
| **EJ3** event timing on the grid | **3** (flow and jump, compensators, read) | EI4 (283) | −5.3 % (268) | **268: −5.3 % vs EI4; +20 % vs EH4-C (223).** Line (2) 85 → 70: λ leaves the line because the grid likelihood needs only differences of Λ ✓. Hosted J2: EH1's lines, identical (354 / 273) ✓ | 1 | 3 | no |
| **EJ4** model of the other | **3** (stacked slots, her manner, read) | EI5 (384) | +4.4 % (401) | **401: +4.4 % vs EI5; +47 % vs EH1-S.** `key = inverse` join: C 507 raw / 491 label-normalised (+39 %), S 426 / 410 (+50 %) | 1 | 3 | no |
| **EJ5** chain and momentum | **3** (chain, momentum, read); primary 2 | EI6 (245 / 307) | primary =, full +2.6 % | **primary 245 = (−10 % vs EH1-S); full 315, +2.6 %; chain × td 296, new, +15 % vs td-spread (257)** ✓ | 0 | 3 | no |
| **EJ6** harness v9 | exempt | EI2 | — | — | 0 | 3 | — |

**Verdicts on the count.**
- **None is out.** Every operation is three display lines per setting or arm, and every hidden object I could find is a listed primitive or is counted inside a line.
- **Shorter than its parent:** EJ3 (−5.3 %, a real simplification: the grid likelihood removes the point intensity from the operation); EJ1's vol × td (−2.0 %, back to EH1's 297 exactly) and cause × td (−0.3 %).
- **Identical:** EJ1's own lines (S, C, cause, vol, td, td-C) token for token, for the third round running; EJ5's primary form.
- **Longer:** EJ2 (+17 %, all of it the mask moving from the innovation into the evidence, per row and per group, which is the repair CCEI1 asked for); EJ4 (+4.4 %, tempering, normalised precision and the box written into line (1)); EJ5's momentum line (+13 % on the line, +2.6 % on the operation).

---

## EJ1: the map code base v5, frozen

### Strongest form

**One frozen code base on which every family in the competition is a three-line setting, now numerically safe over any gap in fp32, with changeability on TD rows clocked by the evidence, the leave-one-out guard built from positive terms only, inputs clean before any filter, and the two newest state types (coupling, chain) behind the same interface.** Re-derived:
- **Identity 22 (the stable two-rate step)** ✓. With a = r_λ + r_ζ and d = r_γ: for a ≥ d, r_ζΔt e^{−Δtd}φ₁((a − d)Δt) = r_ζ(e^{−Δtd} − e^{−Δta})/(a − d), and for a < d the mirror form gives the same function, which is symmetric in (a, d). Every factor lies in [0, 1] except r_ζΔt. At a = d the true partial derivatives are both −½r_ζΔt²e^{−Δtd} (the function is symmetric, so they are equal) ✓. The fp32 NaN is gone. (See m1 for the gradient at the tie.)
- **Identity 23 (vol × td)**, in two parts:
  - **the clock** ✓: κ(X) = 2√X/(√X + √(X + 4)) = √X − X/2 + O(X^{3/2}), so κ² = X + O(X^{3/2}), and with π^A carrying φ^TD the bracket's step on slow rows is ∝ φ^TD. The separate bracket clock is redundant, and keeping it as the labelled arm `clock = bracket` is right. The content write is no longer TD(0) at step 1 on slow rows;
  - **the floor's unbiasedness: true only when the row's noise equals its row group's** (S1 below).
- **Identity 24** ✓: B^{(−j)} = R + P_{<j} + S_{>j} partitions the slots other than j, and every term is positive semi-definite, so there is no cancellation.
- **Identity 25** ✓ within a group whose rows share m (EI3's identity 1 with π scaled per group). For rows with m_r ≠ m̄_g the mean step is the exact Kalman step given Σ̄_g, and only Σ_g is downdated at the group's mean evidence, as the file says.
- **Identity 26 (`expm_fixed`)** ✓. With X = (Δt/2^s)L and c = max(−diag X), N = X + cI ≥ 0 because L is Metzler. Every Taylor term is non-negative, so the truncated e^{−c}Σ_{k≤d}N^k/k! ≤ e^X entrywise, with column sums ≤ 1. Because 1ᵀL ≤ 0, ‖N‖₁ = max column sum of N ≤ c ≤ 1 at the chosen s, so the truncation is ≤ c^{d+1}/(d + 1)! per scaled step. **One refinement the file does not state:** squaring turns a relative truncation error δ in a slow mode into ≈ 2^s δ in its exponent; at a one-day gap (s = 24, 2^s ≈ 1.7·10⁷) and c near its bound, d = 12 gives ≈ 0.5^{13}/13! × 1.7·10⁷ ≈ 3·10⁻⁷, so fp64 with d = 12 is adequate, but d = 8 would not be.
- **Identity 27** ✓: on a gap step m̄ = 0 and z̄ = 0, so the input is exactly 0 and h_t = e^{−Δtλ_h}h_{t−1}.
- **Identity 28** ✓: `where` before any arithmetic; NaN·0 = NaN is why multiplication is refused.
- **Nestings:** `nest.ei1` with v4's flags; `coupling.slot`; `chain.s_nest` exact at floor none ✓ (see EJ5's I6 for every floor level).

### Serious objection

**EJ1-S1. vol × td's new floor is unbiased only for a row whose noise equals its row group's mean. Within a row group the 65 channels differ in residual noise, and on every quieter channel a calibrated model is pushed to floor_𝒜 by the floor itself. This is EI1-S1's pathology moved from slow rows to quiet rows.** (It partly revises CCEI1's own EI1-S1 repair, which wrote d̄²_g.)

*The algebra.* Z = δ/√max(p, d̄²_g), with p = ŝ^A/(1 − κ) the predictive variance and d̄²_g the row group's running mean of δ². A row group is 2 × 7 = 14 groups of 65 channels each (face, head, voice and words together). For a row r with E[δ_r²] = v_r:
- if the model is calibrated (p = v_r) and v_r < d̄²_g, the floor binds and E[Z²] = v_r/d̄²_g < 1;
- the bracket's mean is then ≈ (v_r/d̄²_g − 1)c_ℓ < 0 at every step, so A falls; κ falls with it, p falls, the floor binds harder, and A reaches floor_𝒜, whatever the row's true changeability;
- checks.py (a), two rows of variance 1 and 4 in one group: E[Z²] = 0.399 on the quiet row and 1.001 on the loud one; with a per-row baseline, 0.997 and 1.001.
- So identity 23's "where the floor binds, E[Z²] = E[δ²]/d̄²_g → 1" and v5-2's "A moves only when δ² departs from the row's own baseline" hold only when v_r = d̄²_g.
- Z-scoring the inputs does not equalise residual noise: the map's residual on a smooth face blendshape and on the log word count are not of one size.

*Repair (where-list; no line changes; (2·tA) keeps 81 tokens).*
- **Floor each row on its own baseline:** Z = δ/√max(p, d̄²_r), with d̄²_r the no-gradient running mean of δ² per row (910 numbers per stream; the same decayed-sum primitive). Where the model is calibrated, max(p, d̄²_r) = p and E[Z²] = 1; where it is overconfident, the floor restores E[Z²] = 1. Identity 23 then holds as written.
- If a group-level floor is kept for memory reasons, bind it only on gross under-dispersion (max(p, ν·d̄²_g) with ν = ¼, labelled), and log the quiet-row bias.
- **Test `voltd.floor_heterogeneous`:** one group with two rows of noise ratio 4 and a calibrated model, κ ∈ {0.1, 0.5, 0.9}: mean bracket 0 ± 0.02 c_ℓ on both rows. Add it to `voltd.floor_unbiased`.

### Minor objections

- **EJ1-m1. "Any subgradient convention of min and |·| returns the true derivative" (identity 22) is false.** checks.py (b), at a = d:
  - PyTorch's convention (minimum splits the gradient ½/½ at a tie; |·|′(0) = 0) gives exactly the true derivative in both arguments;
  - "min sends the gradient to its first argument", with |·|′(0) = 0, gives 2× the true value in a and 0 in d;
  - the same with |·|′(0) = +1 gives 3× and −1×.
  - The file's check used finite differences of the value, which cannot see autograd's convention. Ties are not measure-zero here if an initialisation sets r_λ + r_ζ = r_γ.
  - *Repair:* write χ as a double `where` over two analytic branches, r_ζΔt e^{−Δtd}φ₁((a − d)Δt) for a ≥ d and r_ζΔt e^{−Δta}φ₁((d − a)Δt) otherwise, with φ₁ evaluated through a safe argument. Each branch is analytic and equals the function on its side, so the selected branch's autograd derivative is the true one at the tie under any framework. Extend `s.long_gap` to compare **autograd** gradients (not only finite differences) at a = d.
- **EJ1-m2. Slow per-frame decays in fp32, and two different `expm_fixed` primitives.**
  - Every setting decays slow rows per frame by e^{−0.1 r} in fp32. The factor rounds to a multiple of 2⁻²⁴ below 1. checks.py (c): a 3-day leak (3.9·10⁻⁶ s⁻¹) acts 7 % fast; an 11-day rate acts 19 % fast; rates below ≈ 3·10⁻⁷ s⁻¹ (about 40 days) round to no decay at all on frames, while the gap step decays them exactly. The semigroup between "36,000 frames" and "one 1-h step" is then broken live. Training chunks are ≤ 60 s, so the training effect is ≤ 10⁻³; the live effect is a systematic rate bias.
  - v5's `expm_fixed` (uniformised Taylor, E squared, r_max = 20 s⁻¹, s from 5 r_max Δt) and EJ5's (increment form F, F ← 2F + F², r_max = 10 s⁻¹, s from 10 r_max Δt) are two primitives under one name. EJ5 shows plain squaring in fp32 losing 0.21 at a one-day gap; v5 avoids that only by running gaps in fp64, and its fp32 frame path keeps E (not F), which has the rounding above.
  - *Repair:* one primitive, EJ5's increment form (it keeps small rates at full relative precision), with v5's uniformisation kept as the reference in `expm.fixed`; one r_max and one s rule in the code base. Add **`num.slow_decay_semigroup`**: 36,000 fp32 frames against one 1-h step, every learned rate above the floor, within 10⁻³ relative. Where it fails, the affected slow tensors keep fp64 or a compensated (Kahan) accumulator.
- **EJ1-m3. The hosted lines are not the owners' lines.**
  - **Coupling:** v5-7 defines `cov_per = group` as five groups (her rows; his rows × K4 group) and calls it "exact for every K4 and `self_write` draw". It is not exact when validity differs inside a K4 group (f0 is NaN when unvoiced while the other voice columns are valid). EJ2's ten groups (person × validity class) are exact. v5 also calls per person "the lean main arm"; EJ2 makes per group the main arm. (1·k)–(3·k) are 343 tokens against EJ2's 360 because the gain is written per row in (m π)⁻¹ form.
  - **Chain momentum:** v5's (2·ch) centres only the magnitude half (N_s z̄ + N_u[m̄ ⊙ (log(1 + z̄²) − c̃)]); EJ5's line (2) masks and centres both halves. Under K4 masking v5's signed half is not centred.
  - *Repair:* v5 hosts the owners' lines as written (EJ2's (1)–(3) with ten groups; EJ5's (2)), with `coupling.ej2` and `chain.ej5` bit-for-bit tests, and the brief's rule "the owner's file governs" written into §9.

### Expressivity

Unchanged from CCEI1, plus two state types. EJ1 nests GDN-λ/γ/κ, Longhorn and EE1 by flags; it holds the only exact joint J-writer Kalman step with a leave-one-out marginal (now built from positive terms); td-C/delta is Kalman TD (Geist–Pietquin, from memory) with ADF's diagonal projection and an evidence clock; cause × td is a CRP mixture of successor-like outlooks; vol × td is an HGF-style level 3 over TD rows whose level-3 step is clocked by the level-2 gain, as in Mathys's HGF (from memory). Hosted coupling makes it a matrix-normal recursive least squares (the mesa layer's family) with masks; hosted chain makes it a positive Cauer-form diagonal SSM with time-varying transfer. **Original in the competition:** one interface on which seven state types share a read, a schedule, a ring and an objective, so that every comparison is paired.

---

## EJ2: the coupling state, Bayesian under masks

### Strongest form

**A matrix-normal recursive least squares of both people's bin futures on both people's validity-weighted lag summaries, exact per write group under every mask, with mean-reverting (stabilised-forgetting) dynamics toward a learned population coupling, trained end to end; EH1-C's certainty setting and EI3 both lie on one lattice of flags, and an arm reads both people through her own body map before the slopes are taken.** Re-derived:
- **Identity 1 (per group = per-row Kalman)** ✓. Rows of group g share the regressor x̃, the evidence π_g and the prior Σ_0-shape, so the posterior is MN(Γ_g, diag ω_g, Σ_g) and ω cancels from the gain and the downdate. Exact under every K4, `self_write` and validity draw, **because** the groups are validity classes and the AND rule makes the write weight constant within a class (the AND discards some valid data, which own objection 2 logs).
- **Identity 2** ✓: at π_g = 0, Σ_g = Σ̄_g and Γ̄ is untouched (safe form π x̃ᵀΣ̄/(1 + π lev)).
- **Identity 3 (the lean arm)** ✓ in sign: downdating a person's Σ at the person's mean evidence overstates certainty on sparse groups and understates it on full ones.
- **Identity 4** ✓: two sequential rank-1 steps without a pull between them equal the block update Σ − Σ̄Xᵀ(Π⁻¹ + XΣ̄Xᵀ)⁻¹XΣ̄ (the matrix inversion lemma applied twice). Exact at ℓ = off (see m4 for the capped levels).
- **Identity 5, and a correction of CCEI1** ✓. Primiceri's random walk with constant process-noise rate is Σ̄ = Σ + 2rΔt Σ_0 = Σ − ln(a²)Σ_0, which composes additively over Δt. CCEI1's EI3-m2 wrote (1 − a²)Σ_0, which does not compose: two half-steps give 2(1 − a) against one step's (1 − a²). **EJ2 is right and CCEI1 was wrong.** The windup (linear in elapsed time) is stated.
- **Identity 6** ✓: under sf, Σ̄ ≽ (1 − a²)Σ_0 ≻ 0, xᵀΣx = lev/(1 + π lev) > 0 after the downdate, and λ_max(Σ) ≤ max(λ_max(Σ_{t−1}), λ_max(Σ_0)) is the statement that holds.
- **Identity 7** ✓: information-form pull, diagonal Σ, one-hot x̃, intercept off → EH1-C/slot at J = 1.
- **The lattice** ✓. EH1-C is the per-row diagonal projection of the full-covariance J-writer parent; EI3 was its shared-across-rows J = 1 projection, exact only under equal masks; EJ2's main arm is the parent itself under a matrix-normal prior. J1 (`key = simplex`, two sequential rank-1 seat writes) is "EH1-C/slot with the parent's joint certainty restored", needs no leave-one-out guard, and is the decisive inside arm.

### Serious objection

None. EI3-S1 is repaired exactly, and the lean arm's approximation is stated with its sign and a calibration condition.

### Minor objections

- **EJ2-m1. The pooled rank-1 writer is an aggregated regression, and identity 4 makes the exact form cheap.**
  - x̃ pools up to C_max = 4 closing moments by lived-time weights, each with its own birth regressor x_i and its own bin target. One rank-1 write of (x̄, ȳ) at summed evidence is not the posterior from the pairs unless the x_i coincide: it under-uses the spread of x across moments and mis-sizes the downdate in the directions where they differ.
  - *Repair:* an arm `writers = each`, C_max sequential rank-1 steps per bin (identity 4: exact, no J × J solve), at ≤ 4× the Σ downdate cost on steps where several moments close; log the spread ‖x_i − x̄‖ at closing. If the spread is small, the pooled main arm is labelled "exact to the logged spread".
- **EJ2-m2. What the inverse regressor is, and one reading for two uses.**
  - With g_k = G_k(z*) evaluated at one rest point, R(y) = Σ_k q_k(y) Ẽ_k(ϖ ⊙ v ⊙ (y − g_k)) is a mixture of 16 affine recognitions gated by soft Gaussian-like responsibilities around 16 fixed templates: the posterior-mean recognition of a mixture of factor analysers (Ghahramani and Hinton, from memory), with G_k's shape mattering only through L_pair. Principle 3's content comes entirely from L_pair on her frames and `inverse_grad = self`; the file says both, and should name the formal kin.
  - EJ4's `key = inverse` reading is the same object with a different tempering (ψ/2F̄ against 1/T, the prior untempered, a mean-normalised precision, and an affine (z₀, κ₀) that a following linear map absorbs). Two body maps for one Principle would make the two arms incomparable.
  - *Repair:* one harness function `reading(y, v; ψ)`, EJ4's form (normalised precision, ψ/2F̄ tempering, untempered prior), used by EJ2's (xR) and EJ4's (3·i); one trained body map when both arms run in one programme (J-b below).
- **EJ2-m3. (xP)'s display and the where-list disagree on where P sits.** (xP) writes F_α(P ū); the where-list (correctly, because validity is per channel) applies the filter per channel and P after it. *Repair:* display x_t = [1; P F_α(ū°, v°); P F_α(ū•, v•)] and recount (+0 to +2 tokens).
- **EJ2-m4. With the level cap H_ℓ on, sequential seat writes depend on order.** Each write's innovation is capped against the Γ left by the previous write, so J1 at dilute levels is not identity 4's block update. *Repair:* in J1 compute both seats' innovations against Γ̄ and cap them before either write (a 2 × 2 solve per group, negligible), so the result is order-free; `coupling.j1_order_free` at every level.

### Expressivity

Against **attention**: no retrieval; a carried, partialled slope. Against **SSMs**: the filter bank is a (validity-gated) diagonal SSM, and the state above it is second order (129² per group) and re-estimated per pair. Against **linear attention, DeltaNet, Longhorn**: the same outer-product write with a full inverse-covariance preconditioner (the mesa layer's RLS, from memory), forgetting toward a learned population at a context-set rate. Against **Kalman fast weights**: the lattice above; EJ2 is the only entrant with exact certainty under heterogeneous missingness over a joint regressor. Against **TVP-VAR**: stabilised forgetting is the main arm and Primiceri's random walk is an arm, each correctly written. Against **APIM**: the over-time actor–partner model, online. Against **missing-data Kalman filtering**: per-group evidence is the standard treatment of missing rows in a multi-output RLS; what is new here is that it is trained end to end inside a forecasting network. **Original:** coupling between two readings in her own body's coordinates (the inverse arm), which no entrant and none of the field's models has.

---

## EJ3: event timing on the grid

### Strongest form

**A fixed-size, event-driven non-negative state whose read is the exact compensator of a marked point process for both people, now scored by the exact likelihood of the record as it is observed (per frame, ties included), with events defined on a scale-free ruler and write gates blind to which events fired.** Re-derived:
- **The grid likelihood** ✓. Within frame n the intensities follow line (1)'s flow (no jump inside a frame), so the types are conditionally independent Poisson processes and P(at least one point of type k in frame n) = 1 − e^{−ΔΛ^k_n}. The product over types is exact for co-firing marks and needs no order. It is the cloglog link of a grouped-time hazard (Prentice and Gloeckler, from memory) and tends to the density form as Δ → 0.
- **Telescoping** ✓: between t and N the non-event terms sum to −Λ_t((N − t − 1)Δ) because the state only flows there, **provided nothing else jumps the state in between** (S1).
- **Line (2)** ✓: with c(s) = c₀ + (c̄ − c₀)e^{−r̄s} + (c − c̄)e^{−δs}, ∫₀ˢ c = c₀s + (c̄ − c₀)(1 − e^{−r̄s})/r̄ + (c − c̄)(1 − e^{−δs})/δ; non-negative because c(s) ≥ 0 when δ ≥ r̄ (EI4's E3).
- **The bank's law** ✓: a rank threshold at percentile e^{−k r_m Δ₀} fires in a share 1 − e^{−r_mΔ} of present frames, which is the grid probability of at least one event at rate r_m, at every decimation.
- **ε̄ = 1 − Π(1 − ε)Π(1 − ∅)** ✓ equals min(1, Σ) on indicators and keeps the surrogate gradient under co-firing.
- **The small-rate form** ✓: a double `where` on r̄s gives a finite value and gradient at r̄ = 0.
- **The ruler** ✓: ζ = s/s̄ is invariant to rescaling the convolution, so the forecast loss cannot push the statistic off the tracker's fixed edges.

### Serious objection

**EJ3-S1. With the drawn non-arrival row on, ∅ jumps the state between change events, so the per-start score is not the model's own predictive law, and `pp_starts = events` is not "the exact discrete-time sequence likelihood".**

*The algebra.* ∅ enters ε̄ and so jumps (c, c̄, ρ) through line (1). The score from start t flows t's state to the first frame N with a **change** mark and telescopes over the frames in between. If ∅ fires at a frame between t and N, the model's own law after that frame uses the post-jump state, but the score keeps the pre-jump flow. Consequences on the half of the training streams where u_∅ = 1:
- L_PP trains the intensities as if ∅ never jumped the state, while the read (and the next starts) use states that ∅ did jump: the scored law and the state's law disagree after every non-arrival;
- `pp_starts = events` ("between events the state only flows") is exact only at u_∅ = 0;
- the discrete-time rescaling check then reports miscalibration on exactly the intervals that contain a ∅.

*Repair (no line changes; one scoring rule).* **Treat every ∅ frame as an interval boundary that is censored, not scored:** N_t is the first frame with a change mark **or** a ∅, and at a ∅ frame the start's term is the censored −Σ_k Λ^k_t(·) up to and including that frame, after which the next interval starts from the post-jump state. ∅ is a function of the past (the model's own compensator and the absence of marks), so it is a stopping time of the observed filtration and censoring there is non-informative; the product of the pieces is the exact sequence likelihood again. Tests: `pp.nonarrival_restart` (with ∅ forced on a synthetic stream, `pp_starts = events` equals brute-force Bernoulli); `pp.telescope` extended to ∅.

### Minor objections

- **EJ3-m1. Short dropouts are scored as evidence of no change.** A dropout shorter than 2 s is a present frame with its marks masked (ε × pres), but its frames still enter the telescoped −Λ: a frame where nothing could be seen counts as "no change came". *Repair:* multiply each frame's ΔΛ^k_n by that frame's presence before summing (a cumulative sum of pres·ΔΛ, still one evaluation of line (2) per frame), so unobserved frames contribute a factor 1; the per-start telescoping becomes a masked cumulative sum. `pp.dropout_neutral`.
- **EJ3-m2. J2's target is Jensen-biased under the map's linear write, and degenerate on one-frame bins.**
  - The event row's target y = −log(1 − n/N)/Δ is the MLE of a constant rate, but the map averages targets linearly (delta or Kalman), and E[−log(1 − n/N)] > −log(1 − E[n/N]); at n = N the clip sets the value. EH1's first bin (0–0.1 s) has N = 1 frame, so its target is 0 or the clip value (≈ 6.9 s⁻¹): a two-point target written with Gaussian evidence.
  - *Repair:* write the **frame share** n/N (an unbiased mean of Bernoulli outcomes, which linear averaging respects), with the write's evidence scaled by N; apply the cloglog link only in the score, L_EV = −Σ m^ev[n log p̂ + (N − n) log(1 − p̂)] with p̂ = clamp(μ^ev, ε, 1 − ε) and λ̂ = −log(1 − p̂)/Δ reported. Same lines, same count. `host.ev_share_unbiased`.
- **EJ3-m3. ∅ is triggered by the model's own compensator, without gradient through its timing.** The intensities decide when ∅ fires, but the gradient sees only the jump's size, so w and b are trained as if ∅'s timing were exogenous. *Repair:* label it (as `mark_grad = forecast_only` is labelled), and log the share of ∅ frames whose timing would change under a one-percentile perturbation of κ^∅.

### Expressivity

Against **attention, Transformer Hawkes and self-attentive Hawkes**: a fixed state and a closed compensator, against a cache and Monte-Carlo integrals. Against **SSMs**: a selective SSM with hard, rank-thresholded learned selection, a two-level exact flow and a hazard read. Against **RMTPP and the neural Hawkes process** (from memory): exact compensator with 256 two-exponential units per type; now scored as a grouped-time hazard, which neither does. Against **discrete-time survival models**: EJ3 is a cloglog discrete-time hazard whose linear predictor is the integral of a continuous latent flow, so rates are per second at every decimation. Against **Hawkes**: nested (c̄ ≡ c₀ ≡ 0, additive jump). **Original:** a learned non-arrival event defined as a rank of the model's own unrealised compensator: the only place in the competition where "expected and absent" can be written into state, drawn as an operator row.

---

## EJ4: the model of the other, without collapse

### Strongest form

**A role-masked three-slot predictive-coding filter whose observation model is her own learned generator, now with tempered (power-posterior) responsibilities, a step set by κ alone, a bounded state, a second order that contains order 1 exactly, and an arm in which his features reach her only through her generator's inverse.** Re-derived:
- **Tempering** ✓: q ∝ p·exp(−(ψ/2F̄)Σρ) is a power posterior with exponent ψ/F̄; at ψ = F̄ it is MOSAIC's responsibility (CCEI1-m1's form), at ψ = 1 the mean per present channel.
- **Normalised precision** ✓: ϖ/⟨ϖ⟩_M has mean 1 over present channels and maximum ≤ F̄, so the write is invariant to the scale of ϖ and κ sets the step.
- **The box** ✓: Z^∞ = 3 tanh(·) is inside clip_b (b = 4) and Z̄ is a convex combination of Z_{t−1} and Z^∞, so only the correction can reach the box.
- **`order = 2+` ⊇ order 1** ✓ by parameter nesting: ⋄ enters his seat only through its own LayerNorm and input block W_⋄ and through Π_⋄, both zero at order 1, and nothing else reads ⋄. Gradient at the zero initialisation is non-zero (∂L/∂Π_⋄ = (∂L/∂out)z^⋄ ≠ 0), so 2+ is not stuck at order 1.
- **The init bound** ✓: Ẽ_k = pinv(J_k)/max(1, ‖pinv(J_k)‖₂) satisfies ‖Ẽ_k‖₂ ≤ 1.
- **`key = inverse` with χ = 1, W_q = 0 is EH1's encoder key exactly** ✓.

### Serious objection

**EJ4-S1. Order 2+ against order 1 confounds "a model of her held in his seat" with "a second, differently filtered reading of her frames". The nesting is now exact, but the attribution in §4.2 still does not follow.**

*The argument.* At 2+, ⋄ is written from y^∘ (her frames) with his seat's gains and dynamics, and added to his seat's context. Any gain of 2+ over 1 can come from either of two things:
- **perspective:** her frames updated with gains set from his seat's context (what §4.2 claims);
- **capacity:** a third 32-d state fed her frames with its own learned timescale, which a richer reading of her alone would also supply (her ∘ slot has one set of dynamics).

Order 1 has neither, so the nested comparison cannot separate them, and "what a model of her held in his seat adds beyond her actual state" is not identified.

*Repair (an arm; Z stays three slots; count 3).*
- **Add `order = 1+`:** the third slot is written from y^∘ with gains and dynamics read from **her** seat's context c^∘ (role self), and enters his seat through the same zero-initialised block (W_⋄, Π_⋄). It has 2+'s parameter count and state.
- **Read:** 1+ against 1 is capacity (an extra reading of her); 2+ against 1+ is perspective (the same reading with gains from his seat). Only the second supports §1's sentence. Rule A's chain: 1 → 1+ → 2+, each nested by flags or equal-parameter.
- **Test `order.nest_1plus`** (1+ with W_⋄ = Π_⋄ = 0 equals order 1 bit for bit) and the ⋄ gradient norm logged in both.

### Minor objections

- **EJ4-m1. The tempering ceiling can make responsibilities colder than Bayes.** ψ̄_s rises to F = 65, but MOSAIC's posterior is at ψ = F̄_t, the present-channel count. On frames with masked channels (F̄ < 65), ψ/F̄ > 1 is a cold posterior: sharper than the likelihood pays for, which is the collapse the tempering was meant to prevent. *Repair:* ψ_t ∈ [1, min(ψ̄_s, F̄_t)] per slot; log the share of frames at the cap.
- **EJ4-m2. The join's count, stated once.** By the ruling above, `key = inverse` is +39 % (C) and +50 % (S), with `key_inv = resp` +27 %. "Identical to EH1" is true of (1C) and (2C) only. *Repair:* print the join's figure as 491 / 410 (label-normalised) in §12.2 and in EJ6's template, and use one reading function shared with EJ2 (EJ2-m2).
- **EJ4-m3. The contraction log measures the step, not the box.** A power iteration on ∂z_t/∂z̄_t is zero in clipped coordinates, so slots at the box look contractive by construction. *Repair:* log the Jacobian of the unclipped update beside the clipped one, and keep "no slot at the box for more than 1 % of slot-steps" as the alive condition (it already is).

### Expressivity

Against **attention**: generated keys (forward-model predictions) over a fixed bank. Against **SSMs**: input only as an error through an inverse tied to the output map, with a nonlinear decay target. Against **fast weights**: β is a delta rule on the generator's output. Against **gated cells**: a GRU-like interpolation plus a tempered predictive-coding correction. Against **memory networks**: procedural addressing. Against **Kalman fast weights**: no covariance (`inverse = bayes` is a fixed-prior-covariance measurement update). Against **MOSAIC** (from memory): its responsibility, tempered; its "inverse" is a controller, EJ4's Ẽ a recognition gain, as the file now says. Against **mixtures of factor analysers and switching observation models**: amortised recognition gains without a carried regime. Against **ToMnet, BToM, I-POMDPs**: the other's state in her generator's coordinates; level 2 as a point state. **Original:** the only entrant whose representation of him is constrained by her own body model (Principle 3, Yoshida and Man's inversion of her own generative mapping), and the only one with a second-order quantity; with `order = 1+` the second-order claim becomes testable.

---

## EJ5: the chain and momentum, honest at gaps

### Strongest form

**A positive, compartmental multi-timescale flow under every association (Benna–Fusi's chain in mass coordinates), stepped exactly at fixed cost, written by EH1-S's delta rule at a learned depth, with a slow momentum of her own surprise that is now exactly silent when nothing is observed; and the first written TD form of the chain.** Re-derived:
- **M1** ✓ (as EJ1's identity 27): on a gap step m̄ = 0, so the input is exactly 0 and h decays by e^{−Δtλ_h}.
- **M2** ✓: a masked row contributes 0 to both halves, whatever z̃ is, because selection is by `where`.
- **M3** ✓ at stationarity: z̃ is the presence-weighted time mean of ẑ, so E[m̄(ẑ − z̃)] = 0. It replaces the Gaussian c_ℓ, the wrong centre for a pooled heavy-tailed sum.
- **The bound** ✓: β_r(x) = r_max tanh(x/r_max) ≈ x − x³/(3r_max²), so rates slower than about a second are untouched, and every column of L has absolute sum ≤ 5 r_max, which fixes s.
- **The increment form** ✓: (I + F)² = I + 2F + F², so F ← 2F + F² never forms 1 − (small) and keeps slow rates at full relative precision; the off-diagonal of e^X − I is ≥ 0, so the clamp is a no-op in exact arithmetic.
- **The refusal of the eigendecomposition is right** ✓, and is a correction of CCEI1-m2's suggestion: at the nesting baseline b̃ ≡ 0 the generator is lower bidiagonal and not symmetrisable, and near coincident rates its eigenvectors are ill-conditioned, the same tie (a = d) that EJ1-m1 meets.
- **I6** ✓: `floor_scope = uniform` equals S with its elastic leak raised by r_min; `plastic` reproduces S at every floor level.
- **T1** ✓: chain × td at m = 1, τ = ∞, ω = b = 1 is td-spread's (1·t) with ρ = e^{−Δt(λ + ℓ₁)}.

### Serious objection

None. EI6-S1 is repaired exactly, and the fixed-cost exponential is correct and cheaper than the Padé form it replaces.

### Minor objections

- **EJ5-m1. The masked input still scales with the present share.** N sums over 2P = 1,820 masked inputs, so when K4 masks his face group or a face leaves view, h's input loses those rows: its mean stays 0 (M3) but its variance and composition shift with the mask, and the probes and the feedback (G_β, G_g) read a differently scaled h on masked streams. *Repair:* normalise per row group by the present share, N[(m̄/⟨m̄⟩_g) ⊙ (ẑ − z̃)] (EJ4's normalised-precision pattern; ⟨m̄⟩_g = 0 gives input 0); test `mom.mask_scale` (h's input variance equal within 5 % at 40 % masked rows).
- **EJ5-m2. One `expm_fixed` for the code base.** EJ5's increment form and v5's uniformised form differ in r_max (10 against 20 s⁻¹), in the s rule (10 r_max Δt against 5 r_max Δt), and in what is squared (F against E). *Repair:* EJ5's form as the primitive (EJ1-m2), with one r_max printed in the code base and the gate's "share above 0.9 r_max" rule moving it to 20 for every setting at once.
- **EJ5-m3. chain × td: stability is guaranteed by passivity only under `readout = top`.**
  - TD(0) with linear approximation on-policy has a negative-definite mean dynamics in the stationary norm (Tsitsiklis and Van Roy, from memory). Putting the chain between the write and the visible map inserts a linear filter with transfer ωᵀ(sI − L)⁻¹b. A sufficient condition for the loop to stay stable is that this filter be positive real (the passivity theorem, from memory).
  - Under `readout = top` with b = e₁ the kernel e₁ᵀe^{tL}e₁ = Σ_k v_{1k}² e^{λ_k t} is completely monotone (EI6's I5), so its transfer is a positive sum of first-order lags: positive real ✓.
  - Under `sum` or `learned`, or `write_depth ≠ top`, the kernel is non-negative but need not be completely monotone, and a non-negative kernel need not be positive real. The bootstrap can then reinforce old outlooks in an oscillatory way (own objection 4 sees the content effect, not the dynamics).
  - *Repair:* a log `chaintd.passive`: the minimum over a frequency grid of Re[ωᵀ(iνI − L)⁻¹b] per row group at each gate checkpoint, with chain × td under `sum` or `learned` reported "not certified" where it is negative. No line changes.

### Expressivity

Against **attention**: compressed depth instead of a cache. Against **SSMs**: the same class for fixed couplings (a positive Cauer-form diagonal SSM); different through time-varying transfer, the yield and per-level access. Against **linear attention, GDN, Titans**: GDN at m = 1; Titans-like momentum at m = 2 one way. Against **gated cells, MTRNN**: fixed timescales without mass flow. Against **NTM, DNC**: no allocation. Against **Benna–Fusi** (from memory): exact in mass coordinates, trainable, with an exact gap step. Against **Fusi–Drew–Abbott**: the power law without stochastic metaplastic states. Against **TD and successor models**: chain × td is TD over discounts whose value estimates consolidate across timescales, which none of them does. Against **Eldar's mood** (from memory): integrates signed feature errors centred on her recent hour, not reward errors; the probes are probes. **Original:** a trainable consolidation chain under every association with an exact long-gap step, nesting EH1-S in fewer lines.

---

## EJ6: harness v9 (exempt; only where it touches the mathematics)

**Strongest form.** A plan in which every budget is in both hardware classes with the factor's argument stated (bandwidth share × bandwidth ratio), the cut trigger re-based on measured κ̂, and Rule A on its full grid. Re-derived:
- **The grid** ✓: 5 × (5 + 3 × 2 × 5) = 175 cells.
- **Familywise** ✓: 1 − 0.975¹⁷⁵ = 1 − e^{175 ln 0.975} ≈ 1 − 0.012 ≈ 0.99, so per-cell intervals would flip somewhere almost surely, and simultaneous max-|t| intervals over powered cells are the right tool.
- **κ** ✓: 1 + (2.0 − 1) × (0.3 … 1.0) = 1.3–2.0 for a 4090-class card; a measured κ̂_type absorbs the table's own error, which is what the calendar needs.
- **Sums** ✓: I re-added set A+ (119.6–220.4, central 170.0) and my set below from §12.3's blocks.

**Minor objections.**
- **EJ6-m1. Three files, three main arms for coupling.** v9's Rule A row says "[P-EJ2]: person becomes main"; EJ1 says per person is the lean main arm with five groups; EJ2 makes ten validity-class groups the main arm and per person the lean arm. *Repair:* the owner governs: EJ2's ten groups as main, per person as lean, `cov_per` ∈ {group, person} under Rule A with EJ2's calibration condition; EJ1's five-group form dropped (EJ1-m3).
- **EJ6-m2. The non-arrival row is an operator dimension of EI4's cells.** EJ3 draws `nonarrival` ½ / ¼ / ¼ on every stream; Rule A's extension lists exposure (× 2) for EI4 but not this row. Pooling arms over a drawn row whose levels change the state is what the grid exists to prevent. *Repair:* EI4 × `nonarrival` (× 3) in 𝒞₀'s extension, with f halved for those cells, as for EI6's `write_depth`.
- **EJ6-m3. New tests for the registry:** `voltd.floor_heterogeneous` (EJ1-S1), autograd at the tie in `s.long_gap` (EJ1-m1), `num.slow_decay_semigroup` (EJ1-m2), `pp.nonarrival_restart` and `pp.dropout_neutral` (EJ3), `host.ev_share_unbiased` (EJ3-m2), `order.nest_1plus` (EJ4-S1), `coupling.j1_order_free` (EJ2-m4), `mom.mask_scale` (EJ5-m1), the `chaintd.passive` log (EJ5-m3). Each is phase-0 code, priced inside H.

---

## Expressivity across the round (one table)

| Family | EJ1 (maps; all settings) | EJ2 (coupling) | EJ3 (events) | EJ4 (inverse of her generator) | EJ5 (chain) |
|---|---|---|---|---|---|
| **Attention** | the store's read is attention over records | no retrieval; carried partialled slope | fixed state, closed compensator | generated keys over a module bank | compressed depth |
| **SSMs (S4, Mamba)** | key-addressed joint Kalman write | validity-gated diagonal filter bank under a second-order state | selective SSM with hard learned selection and a hazard read | error-driven input through a tied inverse | same class for fixed couplings; differs by time-varying transfer and the yield |
| **Linear attention, fast weights** | nests GDN-λ/γ/κ, Longhorn | RLS fast weight (mesa layer) with masks and a learned prior | — | β a delta rule on the generator's output | GDN at m = 1 |
| **Gated cells** | gates are rates | — | CT-LSTM-like flow | GRU-like interpolation plus correction | one level |
| **Memory networks** | evidence-counted slots, exact hold | — | — | procedural addressing | no allocation |
| **Kalman / Bayesian fast weights** | exact J-writer step, positive-term leave-one-out | exact per write group; the lattice | — | fixed-prior measurement update (`bayes`) | — |
| **The field's own** | HGF level 3 over TD rows (clocked) | TVP-VAR (sf main, Primiceri arm), APIM over time, local projections | grouped-time hazard (Prentice–Gloeckler), discrete rescaling (Haslinger), Hawkes nested | MOSAIC responsibility (tempered), MFA-type recognition, ToMnet | Benna–Fusi (mass coordinates), Fusi–Drew–Abbott, Eldar (loose) |

**What no entrant represents yet:**
- coupling of change **timing** between the two people with joint certainty (EJ2 has slopes of features, EJ3 has cross-excitation without certainty): the three-line join J-a below gives it;
- a coupling slope persistent across timescales (EJ2 × EJ5 is four lines, refused);
- a certainty over his state in her coordinates (EJ4 has no covariance; a carried covariance would be a fourth line).

---

## Most promising and boldest

- **Most promising: EJ1.** It is the code base every hosted family runs on, its own lines are identical for the third round running (EH1, EI1, EJ1), its two hosted repairs made it shorter, and both remaining defects (S1, the floor's baseline; m1, the gradient at a tie) have repairs that change no displayed line. Among the new fields, **EJ2** is the nearest to training: exact under every mask, hosted, cheap in its lean arm, and with a decisive inside arm (J1) already written.
- **Boldest: EJ4.** It is still the only operation in which his state is held in her body's coordinates and the only one with a second-order quantity; its serious objection is about what a comparison can show, and `order = 1+` makes the second-order claim testable at equal parameters. Close behind: **EJ3's non-arrival mark**, the only learned "expected and absent" event that can enter written state.

---

## Joins and special cases (each at most three equations)

**Special cases, verified (✓ each re-derived or checked against its test):**
- EH1-S ⊂ EJ5's chain at m = 2, `readout = sum`, momentum off: exact at floor none; at every floor level with `floor_scope = plastic` (I6) ✓.
- td-spread ⊂ chain × td at m = 1 (T1) ✓.
- EH1-C/slot at J = 1 ⊂ EJ2 (information pull, diagonal Σ, one-hot regressor, intercept off; identity 7) ✓; EI3 = EJ2 at `cov_per = bin` under equal masks ✓.
- EH1 ⊂ `key = inverse` at χ = 1, W_q = 0 ✓.
- Order 1 ⊂ order 2+ (and ⊂ order 1+ after EJ4-S1) ✓.
- EI4's density form = EJ3's grid likelihood as Δ → 0 ✓; Hawkes ⊂ EJ3 at c̄ ≡ c₀ ≡ 0 with an additive jump ✓.
- EH1 ⊂ J2 at C_ev = 0 ✓.

**Joins written this round, checked:**
1. **J1 (EJ2 inside EJ1, `second = coupling`).** Three lines, the owner's (360 tokens), once EJ1-m3 hosts them as written. The `key = simplex` corner is EH1-C/slot with joint certainty and no leave-one-out guard ✓.
2. **J2 (EJ3's events as channels of EH1's map).** EH1's three lines unchanged ✓; the change is the targets and the score (with EJ3-m2's share target).
3. **J3 (`key = inverse` in EH1).** Three lines, +39 % (C) under this round's ruling ✓.
4. **J4 (chain × td, EJ5).** Three lines, 296 tokens ✓; stability certified under `readout = top` (EJ5-m3).
5. **`regressor = inverse` (EI3 × EI5's reading, EJ2).** Three lines, 482 tokens ✓.

**New joins proposed here:**

**J-a. Coupling of change timing (EJ2 × EJ3's event head).** EJ2's three lines, with the regressor built from the two people's filtered change marks and the event shares among the rows (J2's targets with EJ3-m2's share form):

$$
\textbf{(1·kε)}\qquad \Gamma_{t,h,r}=\bar\Gamma_{t,h,r}+H_\ell\big(y_{t,h,r}-\bar\Gamma_{t,h,r}\tilde x_{t,h}\big)\frac{\pi_{t,h,r}\,\tilde x_{t,h}^{\top}\bar\Sigma_{t,h,g(r)}}{1+\pi_{t,h,r}\,\tilde x_{t,h}^{\top}\bar\Sigma_{t,h,g(r)}\tilde x_{t,h}},\qquad x_t=\big[1;\,F_\alpha(\varepsilon^{\circ}_t);\,F_\alpha(\varepsilon^{\bullet}_t)\big]
$$

$$
\textbf{(2·kε)}\qquad \Sigma_{t,h,g}=\bar\Sigma_{t,h,g}-\frac{\bar\pi_{t,h,g}\,\bar\Sigma_{t,h,g}\tilde x_{t,h}\tilde x_{t,h}^{\top}\bar\Sigma_{t,h,g}}{1+\bar\pi_{t,h,g}\,\tilde x_{t,h}^{\top}\bar\Sigma_{t,h,g}\tilde x_{t,h}}
$$

$$
\textbf{(3·kε)}\qquad \big(\mu^r_t(\tau),\sigma^{2\,r}_t(\tau)\big)=\Big(L G_\tau P_r\Gamma_t x_t,\ (L G_\tau)^{\odot2}P_r\big[\omega\odot(1+x_t^{\top}\Sigma_{t,g(\cdot)}x_t)\big]\Big)\oplus D_\theta\Big(\mathrm{VIB}\big(\Pi[P_r\Gamma_tx_t;\,P_r\Gamma^{\circ}_tx^{\circ}_t;\,P_r\Gamma^{\bullet}_tx^{\bullet}_t;\,c^r_t]\big),\kappa_t,\varphi(\tau)\Big)
$$

- ε^p_t ∈ {0, 1}^8 are EJ3's learned change marks (the event head, a primitive); F_α is EJ2's filter; event rows' targets are bin shares n/N, scored by L_EV's cloglog term, feature rows by the harness's NLL.
- **What it is:** a discrete-time linear cross-excitation model (each person's change shares in each bin regressed on both people's filtered change histories) with a time-varying, mean-reverting, exactly Bayesian coefficient matrix: "who sets whose tempo, now, and how surely". Hawkes cross-excitation with a fixed kernel is its static corner (a ≡ 1, π ≡ 0, Γ = Γ₀).
- Count 3. Tokens on CCEH1's script as displayed here: 111 + 71 + 113 = 295, shorter than EJ2's 360 because this read omits the two block quadratic forms; with them restored (as a join file should), ≈ 380, about +6 % on EJ2. No flow state, so EJ3's waiting-time law between bin edges is not in it.

**J-b. One body map for two uses (EJ2 × EJ4).** One reading function, written once and counted with whichever line reads it:

$$
\textbf{(R)}\qquad R(y,v)=\Big(\tilde q,\ z_0+\textstyle\sum_k\tilde q_k\,\kappa_0\odot\tilde E_k\big(\tfrac{\varpi}{\langle\varpi\rangle_v}\odot v\odot(y-g_k)\big)\Big),\quad \tilde q=\operatorname{softmax}_k\!\Big(\log\pi_k-\tfrac{\psi}{2\bar F_v}\mathbf 1^{\top}\big(\varpi\odot v\odot(y-g_k)^{\odot2}\big)\Big),\quad g_k=G_k(z_0)
$$

- It is a where-function counted inside line (3) of EJ2's inverse arm and inside EJ4's (3·i), not a fourth line. EJ2's (xR) is (R) at ψ/F̄ = 1/T with the prior tempered too, and (z₀, κ₀) absorbed by the following linear maps; EJ4's join is (R) as written.
- **Use:** one trained (G, Ẽ, ϖ, π) from L_pair on her frames serves `regressor = inverse` and `key = inverse`, so the two Principle-3 arms are comparable.

**Refused (each four assignments):** coupling × chain; chain × td with momentum; EH1's map with EJ3's flow state as a second read; a carried reading (z with its own recurrence) inside EH1 or EJ2; coupling × td.

---

## For the home desktop (proposed, not decided): picks from all rounds since EA

Hours are EJ6's §12.3 blocks (files' estimates; data-centre class), with the home card at κ = 1.3 / 1.6 / 2.0 on the central (EJ6's assumption, to be replaced by phase 0's κ̂). checks.py (d) re-adds the set.

1. **EJ1, the map family on code base v5** (EF1 → EG1 → EH1 → EI1 → EJ1; P1, store gated), with S1 and m1–m3 repaired: 38.0–69.5, central 53.8; home 70 / 86 / 108.
2. **EH2 inside EJ1** (`second = cause`; P2, C/slot's seeds booked here): 30.6–54.8, central 42.7; home 56 / 68 / 85.
3. **EJ2 lean, hosted** (`second = coupling`, ten-group main ×3 or per-person lean ×3 as Rule A's calibration condition allows; J1 and `cov = diagonal` at gate scale; N3 lean): 17.0–29.0, central 23.0; home 30 / 37 / 46.
- **Plus** EJ3's stand-alone gate g4 (1.7–3.3; 2.5) and J2's hosted gate inside it if priced there, H (15.4) and E₃ (14.0).
- **Set total:** **107.3–195.5 GPU-h data-centre class, central 151.4 (≈ 6.3 days); home card central 197 / 242 / 303 GPU-h, ≈ 8.2 / 10.1 / 12.6 days; full span 139–391 home hours.**
- **If the operator wants a non-map family in the first wave:** add EH5-P lean (P4 lean 16.5–34.9; 25.7) with E_B in place of E₃; that is EJ6's "CCEI1's set", 129.3–242.1, central 185.7; home 241 / 297 / 371, ≈ 10.1 / 12.4 / 15.5 days.
- **Second wave, in order:** J2 hosted (EJ3's events in the map) after its gate; EJ3 stand-alone (N4 lean 16.2; home ≈ 26 at 1.6); EH4's C pair (22.9; home ≈ 37); EJ5 lean (35.0; home ≈ 56); EJ4 lean after `order = 1+` is coded (29.0; home ≈ 46).
- **Why these three:** each is a three-line setting on one code base, so every comparison is paired by stream and seed; EJ2 is the only new field that is exact under the masks the data actually has (unvoiced f0, missing voice, faces out of view, K4 draws); and its decisive comparison (J1 against the regressor) runs inside the booked C/slot runs.

---

## Slots for round EK (a deepening round)

### Six designers, three critics (if EK starts before 2026-12-23 03:00 KST)

| Slot | Start | Task |
|---|---|---|
| **EK1** | EJ1 | **Code base v6, frozen for coding:** S1 (per-row floor; `voltd.floor_heterogeneous`); m1 (double-`where` χ; autograd at the tie); m2 (one `expm_fixed` in increment form; `num.slow_decay_semigroup` and its fp64 or compensated fallback); m3 (EJ2's ten-group lines and EJ5's line (2) hosted as written, with bit-for-bit tests); J2 (`events = channels` with share targets) and `key = inverse` (with the shared reading R) behind the interface. |
| **EK2** | EJ2 | **Coupling, exact and comparable:** `writers = each` (m1); order-free J1 at every level (m4); (xP)'s display (m3); the shared reading R (J-b); **J-a, coupling of change timing, written and counted**; the lean arm's calibration rule stated per group. |
| **EK3** | EJ3 | **Events, exact with non-arrival on:** ∅ as a censored boundary (S1); dropout frames neutral (m1); J2's share target (m2); ∅'s timing labelled (m3); the `nonarrival` dimension in Rule A's cells; the stand-alone and hosted timing NLLs on one frozen head. |
| **EK4** | EJ4 | **Second order, attributable:** `order = 1+` (S1); ψ ≤ F̄ (m1); the join's count and the shared reading R (m2, J-b); the unclipped Jacobian log (m3); `ctx_other = inverse` and `key = inverse` with χ = 0 as Principle 3's strong form at EH1's price. |
| **EK5** | EJ5 | **Chain, scale-honest:** the share-normalised momentum (m1); one `expm_fixed` (m2); chain × td's passivity log and what `sum` and `learned` need to be certified (m3); the gap-chunk gradient log read against K4 of CCEI2. |
| **EK6** | EJ6 | **Harness v10:** one owner per hosted line (EJ6-m1); the `nonarrival` dimension (m2); the new registry rows (m3); the first wave priced as a decision-ready table in both columns, with phase 0's κ̂ procedure, for the operator's final set. |

### Two designers, one critic (if EK starts after 2026-12-23 03:00 KST)

| Slot | Start | Task |
|---|---|---|
| **EK-a** | EJ1 + EJ2 | **Code base v6 with coupling hosted as its owner wrote it:** EJ1-S1 and m1–m3; EJ2's ten-group lines with m1 and m4; J2 events-as-channels with the share target. This makes the first pick and the nearest new field ready to code together. |
| **EK-b** | EJ4 | **The boldest design deepened:** `order = 1+`, ψ ≤ F̄, the shared reading R used both as EJ2's inverse regressor and as EH1's key. If the operator prefers the timing field, EK-b becomes EJ3 with the ∅ boundary, neutral dropouts and J-a. |

The single critic covers all three angles.

---

## Statement

No experiments, training, simulations or data access were run for this review; the private algebra checks in /tmp/claude-0/CCEJ1/ are not evidence. Levels, rows, cells and readings are named only as the files name them; every repair above changes an implementation, a test or a label, never a switch's value or default, and the final training set is the operator's.

No experiments, training or simulations were run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
