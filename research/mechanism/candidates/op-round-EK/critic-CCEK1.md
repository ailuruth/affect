# Critic CCEK1, round EK: mathematics and depth

Critic CCEK1, 2026-12-21. This review covers EK1–EK6 against op-round-EK/00-brief.md (its Critique section followed as written) and the operator decision of 2026-12-21 (problem-core-operation.md, last section): at most three equations; learned, not derived; trained end to end on real interaction data such as Seamless Interaction; no named situations or behaviours; every objection with a repair; every third round widens. I read the decision, brief.md (Goal, Principles), the top of report.md (summary, the open list with its context notes, Report 135), all six EK files, their EJ parents where the EK files change them (EJ1's where-list and hosted lines, EJ2's lines and (xR), EJ3's lines and scoring, EJ4's lines and join, EJ5's lines and identities), CCEJ1 in full, CCEJ2 and CCEJ3 for their binding facts, rulings, joins and picks, and CCEH1's count section for the token convention.

**My angle.** I re-derive the equations on one token footing and check the identities and nestings the brief names: the per-row vol × td floor; the single `expm_fixed` and the slow decays in fp32; the packed-Σ backward; EK2's exact concurrent writes; the shared reading R of EK2 and EK4; EK3's censored-boundary likelihood; EK4's `order = 1+`; EK5's share-normalised momentum and compensated slow decays; the coupling of change timing; every join written this round. I place each operation against attention, SSMs, linear attention and fast weights, gated cells, memory networks, Kalman fast weights and its own field's literature.

**Method and limits.**
- Every identity marked ✓ was re-derived by hand in this review.
- Private checks in /tmp/claude-0/CCEK1/ are **not evidence**:
  - len.py and len2.py: CCEH1's token script, copied unchanged from /tmp/claude-0/CCEJ1/, run over every display block of EJ1–EJ5 and EK1–EK5; len3.py prints each block a second time with its `\textbf{…}` label removed, which is how "label-normalised" figures are compared;
  - chk.py (numpy): (a) E[Z²] under EK1's per-row floor when the variance changes within a row and the model tracks it; (b) the degree-12 truncation bound of `expm_fixed` at one day;
  - chk2.py: (a) the same rows under the ratio floor proposed below; (b) the sums of my proposed set from EK6's §11.3 blocks.
- **From memory, and said so where used:** Ghahramani and Hinton 1996 (mixtures of factor analysers); Baek, McLachlan and Flack 2010 (mixtures of factor analysers with common factor loadings); Bryson and Henrikson 1968 (Kalman filtering with correlated measurement noise); Knuth's TwoSum and Dekker's Fast2Sum; Willems 1972 (dissipative systems, storage functions); Vuong 1989 (non-nested likelihood comparisons); Mizon and Richard 1986 (encompassing); Andersen, Borgan, Gill and Keiding 1993 (counting processes); Prentice and Gloeckler 1978; Lyons 1998 and Kidger et al. 2019–2020 (signatures, neural CDEs); Khan and Rue 2023 (the Bayesian learning rule); Forssell and Ljung 1999 (closed-loop identification; also in research/). No web page was read this round, and nothing below rests on a quotation.

---

## Equation count first (one footing), and longer or shorter

**Convention.** CCEB1's, as kept through CCEJ1. One rule on a stacked state counts once. A recurrence, or a selection that changes state, is an equation. A ring buffer, a cumulative sum, a histogram count, a stated MLP, a stated linear recurrence, `expm_fixed`, `inputs.clean`, F_α and a no-gradient ratio of decayed linear sums are primitives. A per-setting table of closed forms counts with its line. A reading R that is not a listed primitive counts inside the line that reads it. Raw figures are CCEH1's len.py as the record has always printed them. A "label-normalised" figure replaces a long label such as "(3·i) read, key = inverse" by "(3) read" (7 tokens), as CCEJ1 and EK4 do for joins.

**Rulings this round** (each on a question a file put to the critics, or one I found):
- **`comp_add` (EK1) and the Kahan residue (EK3's fp64 flow, EK5) are primitives.** Each computes the value the line displays, with a no-gradient carry and no state of its own beyond that carry. This is the same standing as the running normalisers' sums. ✓
- **EK2's J × J block in (1)–(2) is inside the lines.** It is the matrix-inversion-lemma form of J sequential rank-1 steps on pseudo-targets formed before any write (identity 4′, re-derived below), so it adds nothing outside the lines. ✓
- **EK3's reverse scan P^x (§2.3) is objective-only.** It is a stated linear recurrence over a chunk that no state reads, so it is neither an equation nor a primitive of the operation. ✓
- **EK5 writes the weight w into line (2)** (+15 tokens). EK1 hosts the same weight as a where-list flag. Both are honest. **The owner's display governs the count** (EK6 §2.2), so the momentum operation is 330 raw.

| Design | Count | Parent | Designer's figure | Common footing (this review) | Serious | Minor | Out? |
|---|---|---|---|---|---|---|---|
| **EK1** code base v6 | **3 per setting**; chain primary 2 | EJ1 (and EJ2, EJ4, EJ5 for hosted lines) | own lines identical; coupling +6.7 %; chain momentum +0.9 %; `key = inverse` 500 / 419 raw | **S 273 =, C 354 =, cause 298 =, vol 278 =, td 257 =, td-C 193 =, vol × td 297 =, cause × td 315 =; coupling 366 vs EJ1's 343 (+6.7 %); chain with momentum 321 vs 318 (+0.9 %); `key = inverse` 500 / 419 raw, 486 / 405 label-normalised (+37 % / +48 % against EH1-C / EH1-S); all blocks 2,942 vs 2,614 (+12.5 %, +1.0 % on blocks EJ1 displayed)** ✓ | 1 | 4 | no |
| **EK2** coupling, exact and comparable | **3** (coupling, certainty per group, read) | EJ2 (360) | 367 (+1.9 %) | **367: +1.9 % vs EJ2; +3.7 % vs EH1-C; with (xP) 428 (+3.6 %); `regressor = inverse` 514 (+6.6 % vs EJ2's 482); J-a with (xe) 422.** Label-stripped 337 vs 330 (+2.1 %) ✓ | 1 (shared with EK4) | 3 | no |
| **EK3** events, exact and scoped | **3** (flow and jump, compensators, read) | EJ3 (268) | 268 (0 %) | **268, identical token for token.** Its join quoted at 491 / 410 (EJ4's inline key); on the shared R, as EK4 prints it, **485 / 404** | 0 | 3 | no |
| **EK4** second order attributable | **3** (stacked slots, her manner, read) | EJ4 (401) | 401 (0 %); join 485 / 404 | **401, identical.** Join 485 / 404 label-normalised (−1.2 % / −1.5 % vs EJ4's join; +37 % / +48 % vs EH1) ✓ | 1 (shared with EK2) | 2 | no |
| **EK5** chain, lean-ready | **3** (chain, momentum, read); primary 2 | EJ5 (245 / 315) | primary =; full +4.8 % | **primary 245 =; with momentum 330 (+4.8 %; line (2) 70 → 85, +21 %); chain × td 296 =** ✓ | 0 | 3 | no |
| **EK6** harness v10 | exempt | EJ6 | — | — | 0 | 4 | — |

**Verdicts on the count.**
- **None is out.** Every operation is three display lines per setting or arm, and every hidden object I could find is a listed primitive or is counted inside a line.
- **Identical to the parent:** EK3, EK4 (and its join is 1.2–1.5 % shorter), EK5's primary form and chain × td, and every line EK1 owns, for the fourth round running (EH1, EI1, EJ1, EK1).
- **Longer:** EK2 (+1.9 %, all of it the block form of the write: CCEJ1 m1 and m4's repair); EK5's momentum (+4.8 %, the weight written into the line); EK1 where it now hosts the owners' lines as written (coupling +6.7 %, chain momentum +0.9 %) and one new hosted setting.
- **Shorter:** nothing this round. That is the expected result of a deepening round whose repairs are scoring rules, where-list items and labels.
- **One figure to correct:** three files print three figures for one join (`key = inverse` on C: EK1 500 raw, EK3 491, EK4 485). On one footing, label-normalised, they are **486 (EK1), 485 (EK4) and 491 (EK3, which still counts EJ4's inline key with ρ_ℓ)**. The record should carry 485 / 404 (EK3-m2).

---

## The checks the brief names, in one place

| Check | Verdict | Where |
|---|---|---|
| **EK2 and EK4 specify one shared reading R; one frozen R is consistent with both** | **On the gradient rule, yes; on the map itself, no.** EK2's `reading_grad = pair_only` and EK4's `inverse_grad = self` are the same rule in substance: R's parameters receive gradient from L_pair only, every host calls it detached. Under that rule a pre-fit, frozen R (EK2's `body_map = frozen`, EK4's `R_train = pre`) is exactly what joint training would give up to the schedule, so **one frozen R is consistent with both rules**. **But the two files write two different maps:** d = 32 in EK2 and EK1, d_R = 16 in EK4; and two different pairing terms. As written, EK6's `reading.shared` test must fail | **R-S1**, under EK2 and EK4 |
| EK2's exact concurrent writes | **Order-free at every level ✓** (pseudo-targets formed from (Γ̄, Σ̄) before any write). **"The exact posterior from the pairs" holds only for writers with independent noise.** Concurrent moments have overlapping lived windows, and J > 1 occurs only on jitter or decimation-change steps (EE1's T15) | EK2-m1 |
| EK3's censored-boundary likelihood | **Exact ✓.** A ∅-only frame is a fully observed quiet frame; the next piece starts from the post-jump state; the product of the pieces is the chain rule over frames. Dropout frames neutral ✓, the masked reverse scan ✓ | EK3, strongest form |
| EK4's `order = 1+` nesting | **1 ⊂ 1+ exactly ✓; 1 ⊂ 2+ ✓; equal parameters ✓.** 1+ and 2+ are not nested in each other, so "perspective" is a non-nested comparison; its encompassing arm exists (`mix`) but does not start at 1+ | EK4-m1 |
| EK5's share-normalised momentum | **M3′ ✓, M4 ✓ (stated honestly: the variance is preserved only for the common component), M5 ✓.** EK5 corrects CCEJ1's own repair, which would have undone K4 shares. **EK1 still hosts CCEJ1's form** | EK1-m1 |
| EK5's compensated slow decays | ✓ in substance; compensation selected by **initial** timescale, while rates are learned | EK5-m1 |
| EK1's single `expm_fixed` | **✓** (increment form; s rule; ‖X‖₁ ≤ ½; non-negative off-diagonal; sub-stochastic). One printed figure is wrong: degree 12 at one day leaves ≈ 7·10⁻⁷, not ≈ 10⁻⁹ (still adequate) | EK1-m2 |
| EK1's per-row floor | **Unbiased only where the row's variance is constant in time.** The vol model's predictive variance is context-keyed, so a calibrated model's p_t dips below ½ d̄²_r on quiet frames of a heteroscedastic row, and the floor binds there. E[Z²] = 0.80 at a 4:1 within-row ratio and 0.23 at 16:1 | **EK1-S1** |
| EK1's packed-Σ backward (identity 30) | **✓**, every adjoint re-derived | EK1, strongest form |

---

## EK1: the map code base v6, frozen for coding

### Strongest form

**One frozen code base on which every family of the competition is a three-line setting, with the lines it owns identical for the fourth round, one exact fixed-cost exponential in increment form, per-frame forgets that keep their semigroup in fp32 through a compensated add, a compact fp64 backward that makes the ten-group coupling fit the home card, the owners' hosted lines, two new hosted settings behind the interface, and a gap-blind baseline that is the constant-Δt limit of every clocked form.** Re-derived:
- **Identity 22′ (the double `where`)** ✓. Each branch, r_ζΔt e^{−Δt d}φ₁((a − d)Δt) and r_ζΔt e^{−Δt a}φ₁((d − a)Δt), equals r_ζ(e^{−Δtd} − e^{−Δta})/(a − d) on all of ℝ², since φ₁ is entire. At a = d the selected branch gives ∂χ/∂a = r_ζΔt²e^{−Δtd}φ₁′(0) = −½r_ζΔt²e^{−Δtd} and ∂χ/∂d = r_ζΔt²e^{−Δtd}(−φ₁(0) − φ₁′(0)) = −½r_ζΔt²e^{−Δtd}, the true values. The inner `where` passes a literal 0 into the unselected branch, so no 0/0 or ∞ reaches autograd. ✓
- **Identity 26′ (`expm_fixed`)** ✓. s = ⌈log₂(10 r_max Δt)⌉ and ‖ΔtL‖₁ ≤ 5 r_max Δt give ‖X‖₁ ≤ ½ (s = 5 at 0.1 s, 25 at one day). F ← 2F + F² is (I + F)² − I, the off-diagonal stays ≥ 0, and slow columns' losses are read from F's own entries. **The figure is wrong, not the method** (m2).
- **Identity 29 (`comp_add`)** ✓ where its precondition holds (m3). With a bf16 carry, an increment is lost only when it is below 2⁻⁹ of the carry. The carry is at most half an fp32 ulp of x, so coverage reaches rates of about 10⁻⁹ s⁻¹ (≈ 30 years), far below the floor's slowest level (1 per week). ✓
- **Identity 30 (`CovStep`'s adjoints)** ✓. With L = ⟨G, Σ̄ − φuuᵀ⟩ + g_uᵀu + g_lev·lev:
  - ∂L/∂u at fixed φ is g_u − 2φGu = ū;
  - lev's total adjoint is g_lev + (−uᵀGu)(∂φ/∂lev) = g_lev + φ²uᵀGu = λ̄, since ∂φ/∂lev = −φ²;
  - so u's total adjoint is ū + λ̄x;
  - u = Σ̄x then gives Σ̄̄ = G + ½(ūxᵀ + xūᵀ) + λ̄xxᵀ and x̄ = Σ̄ū + 2λ̄u;
  - π̄̄ = −s²uᵀGu, ā = 2a⟨Σ̄̄, Σ_p − Σ₀⟩.
  - Every line of the file's identity checks out, including the doubled off-diagonal weight on packed storage.
- **Identity 31 (the blind gap)** ✓ as a definition: one learned Δt_blind evaluated in every closed form is the constant-Δt limit of every clocked form, with no line changed.
- **Identity 32 (the share target)** ✓. E[n/N] = p, so a linear write averages to p.
- **Identity 33** ✓: χ = 1, W_q = 0 gives EH1's key, and R's corner gives EJ2's R(y).

### Serious objection

**EK1-S1. The per-row floor is unbiased only where a row's variance is constant in time. The vol model's predictive variance is keyed by context, so on a row whose noise changes with context (speech against silence on the voice rows, talking against listening on the face rows), a calibrated model sits below ½ d̄²_r on its quiet frames, the floor binds there, and the bracket is negative on exactly those frames. This is EJ1-S1's pathology again, moved from quiet rows to quiet frames.**

*The algebra.*
- p_t = ŝ^A_t/(1 − κ_t) with ŝ^A = (1 − γ²)ω + γ²Ŝ^A(k_t): the model noise is read from the slot key, so p_t varies per frame by design.
- d̄²_r is a running mean of δ² over the row's whole history, so d̄²_r → v̄_r, the row's time-averaged variance.
- Identity 23′ says "a calibrated row (p = v_r) has max(p, ν v_r) = p". That holds when p is constant; it fails on every frame with p_t < ν v̄_r.
- chk.py (a): a row spending half its frames at variance 1 and half at variance ρ, with the model calibrated per frame:

  | within-row ratio ρ | ν = ½: E[Z²] quiet / loud / row | ν = ¼ | ν = 1/16 |
  |---|---|---|---|
  | 4 | 0.80 / 1.00 / 0.90 | 1.00 / 0.99 / 1.00 | 1.00 / 1.00 / 1.00 |
  | 16 | 0.23 / 1.00 / 0.62 | 0.47 / 1.01 / 0.74 | 1.00 / 1.00 / 1.00 |
  | 100 | 0.04 / 1.00 / 0.52 | 0.08 / 1.00 / 0.54 | 0.32 / 1.00 / 0.66 |

- On a 16:1 row at ν = ½ the bracket's mean is ≈ −0.38 c_ℓ, every step, at every level. A falls on the row, κ falls, p falls further on its quiet frames, and the floor binds harder: changeability is read low wherever the noise is heteroscedastic, which is wherever context matters most.
- Lowering ν only moves the threshold; no constant ν is unbiased at every ratio.

*Repair (where-list only; (2·tA) keeps 81 tokens).*
- **Floor in calibration units, not variance units:** Z = δ/√max(p·max(1, ν c̄_r), ν₀ d̄²_r), with c̄_r the no-gradient running mean of δ²/p per row (the same decayed-sum primitive), ν = ½ and ν₀ = 1/16, both labelled engineering constants.
  - **Calibrated at every frame:** c̄_r = 1, so p·max(1, ½) = p and E[Z²] = 1 on every frame, whatever p_t's spread (chk2.py (a): 0.99–1.00 on quiet and loud frames at ratios 4, 16 and 100).
  - **Over-confident by a factor k > 2:** p_eff = p·νk, so E[Z²] = 1/ν = 2 > 1. The bracket is positive and A rises, which is the floor's job, as in v6.
  - **The absolute guard** ν₀ d̄²_r keeps CCEI1's original purpose (p → 0 on slow rows) and binds only at 16:1 below the row's mean.
- **Tests:** add `voltd.floor_heteroscedastic` (one row with two context regimes at ratio 16, p_t tracking the regime: mean bracket 0 ± 0.02 c_ℓ on both regimes) beside `voltd.floor_heterogeneous`; log `voltd.floor_bite` per regime of the key.
- Identity 23′ is then restated as "unbiased wherever the model is calibrated on the row's own frames, at any within-row spread".

### Minor objections

- **EK1-m1. v6 hosts CCEJ1's share normalisation, which EK5 shows undoes K4's write shares inside h.**
  - v6-6 defines `mom_scale = share` as m̄ ⊘ ⟨m̄⟩_g with m̄ = presence × validity × `k4_write` × `self_write`. EK5's M5: normalising m̄ by its own group mean turns `k4_write = ½` back into 1 (share.py: 1.0 instead of 0.5). An operator row's share would then be silently undone inside the momentum, by code.
  - CCEJ1's EJ5-m1 repair, which v6 copied, was itself the defect; EK5's w = η̄ ⊙ v̄ ⊘ ⟨v̄⟩_G normalises validity only.
  - *Repair:* host EK5's w (the owner governs, EK6 §2.2), with EK5's `mom.k4_share_kept` bound to the host; v6's m̄-form becomes a test path only. Change the display of (2·ch) to EK5's (85 tokens), which makes v6's chain-with-momentum 336 raw.
- **EK1-m2. The degree-12 figure at one day.** 0.5¹³/13! × 2²⁵ = 6.6·10⁻⁷ (chk.py (b)), not "≈ 10⁻⁹". The bound is CCEJ1's 3·10⁻⁷ at s = 24, doubled. It is a bound on the exponent's error in a slow mode, adequate for a one-day step. EK5's measured worst case (8.6·10⁻¹¹) is far inside it. *Repair:* print the bound as 7·10⁻⁷ and the measured figure beside it; `expm.fixed`'s fp64 tolerance (10⁻¹⁰) is then a measured margin, not a consequence of the bound.
- **EK1-m3. Fast2Sum's precondition fails for relaxation toward a non-zero target.** v6-4 applies `comp_add(x, Δx, c)` to M, Λ, η, Γ and others, where Δx ∝ (x − W₀). When x is near 0 and W₀ is not, |Δx| > |x|, and Fast2Sum's error term is no longer exact. *Repair:* use Knuth's TwoSum (six flops, no precondition) on every forget, or apply `comp_add` to the deviation x − W₀ that the line actually decays. Add a case with |W₀| ≫ |x| to `num.slow_decay_semigroup`.
- **EK1-m4. One gap-blind baseline, defined five ways.**
  - v6: one Δt_blind per setting, rates as the clocked arm decides them (context-dependent retention, identity 31).
  - EK5: T_blind per row group, with `static` rates (context-blind).
  - EK3: one τ_g.
  - EK2 and EK4: a learned retention constant per bin or per dimension, independent of both Δt and context.
  - EK6 §3.4: "one learned constant retention per gap step".
  - These baselines differ in capacity, so "the clocked form does not beat blind" means something different in each family.
  - *Repair:* one definition in the harness, v6's (the constant-Δt limit, rates as the arm under test decides them), crossed with the rate arm where a family has one: {clocked, blind} × {context, static}. EK5's own contrast (blind against static) is then one cell of this 2 × 2. EK2's and EK4's constants are reported as "blind in Δt and in context".

### Expressivity

Unchanged from CCEJ1, plus one hosted reading:
- EK1 nests GDN-λ/γ/κ, Longhorn and EE1 by flags.
- It holds the only exact joint J-writer Kalman step with a positive-term leave-one-out marginal.
- td-C/delta is Kalman TD with a diagonal projection.
- vol × td is an HGF-style third level over TD rows, clocked by the second level's gain.
- Hosted, it is a matrix-normal RLS with masks (coupling), a positive Cauer-form diagonal SSM with time-varying transfer (chain), and an associative map addressed through a mixture-of-factor-analysers recognition of both people (`key = inverse`).
- **Original in the competition:** one interface on which eight state types share a read, a schedule, a ring, an objective and now one exponential and one arithmetic for slow decays, so every comparison is paired and numerically like for like.

---

## EK2: coupling, exact and comparable

### Strongest form

**A matrix-normal recursive least squares of both people's bin futures on both people's validity-weighted lag summaries, with concurrent moments written jointly and order-free under any cap, exact per validity class under every mask, mean-reverting to a learned population coupling in a form whose slow rates survive fp32, with three regressors of one shape (projections of features, her body map's readings of both people, and learned change marks) and one fidelity rule for Principle 3 that loss cannot override.** Re-derived:
- **The block write** ✓. With A = X̃Σ̄X̃ᵀ and Π diagonal, Σ̄X̃ᵀ(Π⁻¹ + A)⁻¹ = Σ̄X̃ᵀ(I + ΠA)⁻¹Π, by the push-through identity; transposed, (1)'s row update is eᵀ(I + ΠA)⁻¹ΠX̃Σ̄ with e ∈ ℝ^J. Dimensions check: (1×J)(J×J)(J×J)(J×n)(n×n). (2) is the Schur complement, so Σ ≻ 0 is kept.
- **Identity 4′ (order-free)** ✓. Every writer's cap is formed from (Γ̄, Σ̄) before any write, so line (1) is the Bayesian update on fixed pseudo-targets ŷ = X̃Γ̄ᵀ + H_ℓ(e). A Bayesian update on given data does not depend on their order, at every level. This is CCEJ1 m4's repair, generalised.
- **J = 1 is EJ2** ✓. At one writer the block is EJ2's rank-1 safe form.
- **Group exactness** ✓ under the AND rule, Π_r = Π̄_g within a group (identity 1). ω_r cancels from gain and downdate.
- **The increment form of the pull** ✓. 1 − a = −expm1(−Δt r) and 1 − a² = −expm1(−2Δt r) never form a near-identity.
- **Three regressors, one shape** ✓. P_R F_α(ẑ, w) = F_α(P_R ẑ, w) because F_α's gate is a scalar per frame there.
- **The static corner of J-a is a discrete-time Hawkes process** ✓, with four-exponential kernels per pair of mark types (identity 11).
- **ψ initialised at 1** ✓. This is exactly CCEJ2's "temperature F̄": the likelihood exponent ψ/F̄_v = 1/F̄_v.
- **The calibration rule per group, per K4 reading** is well posed: a z² band on powered cells with a stated exception when the main arm itself is miscalibrated.

### Serious objection (shared with EK4)

**R-S1. "One body map" is two maps in the files.** The gradient rule agrees, and a frozen R is consistent with it. But the dimension and the pairing term disagree, and one of the two pairing terms does not train the quantity the hosts read.

| Item | EK2 (and EK1 v6) | EK4 |
|---|---|---|
| d (latent of R) | **32** (EK1: d = 32, W_q ∈ ℝ^{128×96}, 96 fp16 per seat) | **16** (W_q 64 → 128; 2 × 32 fp16 per seat) |
| Pairing term | −Σ v log 𝒩(y; Σ_k q̃_k G_k(**ẑ**), σ²_k): decoders at the **pooled** reading, noise σ²_k per module | Σ v[ϖ(y − Σ_k q̃_k G_k(**ẑ_k**))²/2 − ½ log ϖ]: decoders at **each module's own** reading, noise ϖ shared |
| Noise model of R's responsibilities | ϖ (in q̃) but σ²_k (in L_pair): two noise models in one map | ϖ in both |
| Gradient rule | `reading_grad = pair_only` | `inverse_grad = self` (same substance: L_pair only) |
| Checkpoint | `body_map = frozen` main, `joint` a check | `R_train = pre` main, `joint` a check |

*Why it matters.*
- EK6 §2.2 binds "one function at one d, one pairing term" with the test `reading.shared`. As written it fails, and the programme would run two maps labelled "not one body map". The two strong forms of Principle 3 (the coupling's regressor and the key) would then be incomparable, which is what J-b was for.
- **EK4's reason for d_R = 16 does not hold against EK2's written regressor.** EK4 argues the coupling's fp64 Σ scales as (1 + 2d_R)². But EK2's x = [1; P_R F_α(ẑ°); P_R F_α(ẑ•)] projects ẑ to 16 dimensions and uses four filter constants, so n = 1 + 2·16·4 = 129 whatever d is. Σ's memory does not depend on d.
- **EK4's per-module pairing term does not train the pooled reading.** Every host reads ẑ = Σ_k q̃_k ẑ_k. In EJ4's generative model all G_k decode one shared latent z (g_k = G_k(z̄)), so a pooled posterior mean is meaningful only if the modules' recognitions land in common coordinates. EK4's term asks each ẑ_k to be decodable by its own G_k, and never asks the pooled ẑ to be decodable at all. At soft responsibilities the hosts could read a blend of module-specific coordinates that no term constrains. This is the distinction between mixtures of factor analysers and mixtures with common loadings (Baek, McLachlan and Flack 2010, from memory). EK2's term decodes the pooled ẑ, which is what the hosts read, but scores it with σ²_k while the responsibilities use ϖ.

*Repair (one interface row; no line changes; every count unchanged because R is counted by name inside the lines that read it).*
- **One d = 32**, as v6 hosts it and EK4's standalone uses. With d = 32, R's G_k has the standalone's shape, so the standalone may later share it without a size change.
- **One pairing term**, the pooled reading scored with R's own precision (EK2's argument, EK4's noise model):

  L_pair = Σ_t Σ_c v^∘_{t,c} [ ½ ϖ_c ( y^∘_{t,c} − Σ_k q̃^∘_{t,k} G_k(ẑ^∘_t)_c )² − ½ log ϖ_c ],  (q̃^∘, ẑ^∘) = R(y^∘, v^∘).

  If EK4 wants its per-module term, it is added as a second summand, never in place of the pooled one.
- **One name** for the rule, `pair_only`. `inverse_grad = self` keeps its EJ4 meaning in the standalone only, where G, Ẽ and β learn from her frames' losses.
- **Tests:** `reading.shared` (one parameter object, bit-identical (q̃, ẑ) for both callers) and `R.pre_hash` (one checkpoint hash in every run that loads R), both binding in EK6's phase 0.

### Minor objections

- **EK2-m1. "The exact posterior from the pairs" assumes independent writer noise, and concurrent writers are rarely concurrent.**
  - Under EE1's closing schedule (T15) exactly one moment closes per bin and step at fixed decimation; two at most under jitter; up to C_max = 4 only after a decimation change. So `writers = each` differs from `pooled` only on those steps. The "0.90 of the update" error is a random-spread figure, not the field's.
  - The moments that do close together were born a frame or two apart, so their lived windows overlap almost entirely and their targets share most frames. Treating them as J independent observations counts the shared frames J times; the pooled writer does the same through its summed evidence.
  - *Repair (where-list):*
    - the overlap correlation is known from the schedule, C_jk = |W_j ∩ W_k|/√(|W_j||W_k|);
    - write Π^{1/2}C⁻¹Π^{1/2} in place of Π in the block (Bryson and Henrikson's correlated-measurement Kalman step, from memory), which is still J ≤ 4 and still order-free;
    - in the sequential code, whiten the J pseudo-innovations by C^{−1/2} first;
    - log the share of steps with J > 1; under Rule A, label `writers` "unpowered by the schedule" where that share is below 1 %, rather than tie-breaking to `pooled`.
- **EK2-m2. J-a's event rows should use EK3's ratio target, and the mark-specific binomial scale fits in ω_r without breaking group exactness.**
  - EK3 writes ỹ = (n/N)/p̄_m with evidence N p̄_m/(1 − p̄_m), which differs across marks. Put into π, it would make the eight event rows of a person unequal in evidence and break the group's exact step.
  - In the matrix-normal form, row noise ω_r scales each row's posterior and cancels from the gain. So the mark-specific factor belongs in ω_r (initialised at (1 − p̄_m)/p̄_m), and the common exposure N/N_max stays in π. That is exact, and it is EK3's convention.
  - *Repair:* J-a's event rows take ỹ, ω_r as above, and the score p̂ = clamp(p̄_m μ̃^{ev}) (with EK3-m1's clamp). One convention across EK1, EK2 and EK3 (also EK3-m3).
- **EK2-m3. The (xR) display and EK2's own L_pair disagree on the noise.** q̃ is tempered with ϖ, while L_pair scores with σ²_k. *Repair:* R-S1's pairing term.

### Expressivity

- **Attention:** no retrieval; a carried, partialled slope.
- **SSMs:** the filter bank is a validity-gated diagonal SSM, and the state above it is second order and re-estimated per pair.
- **Linear attention, DeltaNet, Longhorn:** the same outer-product write with a full inverse-covariance preconditioner (the mesa layer's RLS), now with a block of concurrent writers.
- **Kalman fast weights:** the most complete entrant: exact under heterogeneous missingness, and order-free over concurrent writers under a cap (identity 4′).
- **TVP-VAR and RLS with forgetting:** stabilised forgetting is the main arm and Primiceri's random walk an arm, each correctly written and now rounding-safe.
- **Hawkes and neural point processes:** J-a contains discrete Hawkes cross-excitation as its static corner. Its coefficients are lived, mean-reverting and exactly Bayesian, which no point-process model in the record has.
- **Original:** coupling between two people read in her own body's coordinates (the inverse arm), and **timing coupling with certainty** (J-a), which CCEJ1 listed as "what no entrant represents yet".

---

## EK3: events, exact with non-arrival on, and scoped

### Strongest form

**A fixed-size, event-driven non-negative state whose read is the exact compensator of a marked point process for both people, now scored by the exact frame-sequence likelihood at every level of the non-arrival row, with unobserved frames neutral, slow flows exact in fp64 and compensator increments free of cancellation, and one exact one-step timing quantity shared by the stand-alone model, the hosted arm and the GRU baseline.** Re-derived:
- **The censored boundary** ✓. Any jump, from a change mark of either seat or a fired ∅, is applied at the end of its frame. ∅^r fires only when seat r had no change, and a frame where the other seat changed is a change frame anyway, so a ∅-only frame records every type absent. Its factor is Π_k e^{−pres·ΔΛ_k}: survival through N inclusive, with nothing censored in the sense of lost data. The next piece starts from the post-jump state.
  - ∅_n is a function of the record through frame n and of the model's own state, so the jump at the end of n is known given the past. The product of the pieces is then the chain rule p(record) = Π_n p(record_n | past), and no stopping-time argument is needed beyond that.
  - chk.py (b) in EK3 (−29.982337 against −29.982337 restarted; −26.928745 unrestarted) is the right check.
- **Neutral dropouts** ✓. Multiplying each type's term by pres^{r(k)}_n gives a factor 1 to unobserved frames. This is the likelihood under missing-at-random presence, which EK3 labels.
- **The reverse scan** ✓. P^x(t) = pres_{t+1} + e^{−xΔ}P^x(t + 1), with P = 0 when t + 1 is a boundary, reproduces Σ_{j=1}^{N−t−1} pres_{t+j}e^{−x(j−1)Δ}. δ and r̄ are constant within an interval because ρ moves only at jumps. Write P^0 for the undecayed sum the file calls P^1.
- **Increments without cancellation** ✓: Λ(jΔ) − Λ((j − 1)Δ) = bΔ + wᵀ[c₀Δ + (c̄ − c₀)e^{−r̄(j−1)Δ}g_{r̄}(Δ) + (c − c̄)e^{−δ(j−1)Δ}g_δ(Δ)].
- **One exact timing quantity** ✓ at decimation 1. The hosted bin 0 is the next frame, and both models factorise a frame over types given the past.
- **∅'s timing exogenous to the gradient** ✓, and more precisely: ∅ is a hard indicator, so the likelihood is piecewise in the parameters and its a.e. gradient is exactly what autograd returns. The label is right; detaching A changes nothing.
- **The share ratio** ✓. Dividing by a known constant keeps the linear average unbiased and puts every event row at order 1.

### Serious objection

None. EJ3-S1 is repaired exactly, and the scope of the row (his mark only; hers a reported arm; the hosted levels relabelled with the feature rows named) is now algebraically what the labels say.

### Minor objections

- **EK3-m1. A leaky clamp inside a log can return a negative probability.** p̂ = clamp_ℓ(p̄_m μ̃; ε, 1 − ε) with slope 10⁻² outside the band gives p̂ = ε + 0.01(x − ε) < 0 once x < −99ε ≈ −10⁻³. μ̃ includes the decoder's residual, which has either sign, so log p̂ can be NaN. *Repair:* the value is a hard clamp and the gradient leaky (straight-through: p̂ = clamp(x) + 0.01(x − sg(x)) outside the band, with the log evaluated on clamp(x)), or a smooth link p̂ = ε + (1 − 2ε)σ(·) on the event rows' read. Add `host.ev_score_finite` (μ̃ ∈ [−10, 10]: finite loss and gradient).
- **EK3-m2. The join's count is stale.** 491 / 410 is EJ4's inline key with ρ_ℓ. On the shared R it is 485 / 404 (EK4's figure; EK1 prints 486 / 405 label-normalised). *Repair:* quote 485 / 404, and drop "the same either way".
- **EK3-m3. Three event-row conventions in three files.** EK1's v6-7 writes n/N with evidence N/N_h; EK2's J-a writes n/N with N/N_max; EK3 writes (n/N)/p̄_m with evidence N p̄_m/(1 − p̄_m). The map's 14 row-group heads broadcast over 73 channels, so the scale matters in the host. *Repair:* EK3's ratio is the owner's (EK6 §2.2: event channels are EJ3's, now EK3's). v6 hosts it, and J-a takes it as EK2-m2 says.

### Expressivity

- **Attention, Transformer Hawkes:** a fixed state and a closed compensator, against a cache and Monte-Carlo integrals.
- **SSMs:** a selective SSM with hard, rank-thresholded learned selection, a two-level exact flow and a hazard read.
- **RMTPP, the neural Hawkes process:** exact compensator; now the exact grouped-time likelihood at every level of a state-writing non-arrival mark.
- **Discrete-time survival (Prentice and Gloeckler; counting processes, Andersen et al., from memory):** a cloglog hazard whose linear predictor is the integral of a continuous latent flow, with neutral frames under MAR.
- **Kalman fast weights:** none.
- **Original:** the only entrant in which "expected and absent" is a learned event that writes state while the score stays the model's own law.

---

## EK4: second order attributable; Principle 3's strong form at EH1's price

### Strongest form

**A role-masked three-slot predictive-coding filter whose observation model is her own learned generator, with responsibilities never colder than Bayes and frozen after the last re-seed, a box whose bite is printed where the singular evening is read, an honest unclipped Jacobian, and a third slot that can be read from her seat (capacity) or his (perspective) at equal parameters; and, in EH1, a key and a context that see him only through her body map.** Re-derived:
- **ψ_t ≤ min(ψ̄_s, F̄_t)** ✓: the likelihood exponent ψ/F̄_t ≤ 1, with MOSAIC's posterior at the cap.
- **1 ⊂ 1+** ✓. At W_⋄ = Π_⋄ = 0 nothing reads ⋄, and LN_⋄ normalises only its own block. **1 ⊂ 2+** ✓ as in EJ4.
- **Equal parameters** ✓: the same heads with a slot bit (515 inputs in every order), W_⋄, LN_⋄ and Π_⋄.
- **The slot bit is necessary** ✓. Without it, 1+'s third slot reads ∘'s gains, rates, prior and target from the same context with the same source, so from a shared initialisation it is a copy of z^∘.
- **ρ̂_raw** ✓: J_raw = I − diag(κ)Σ_k q_k Ẽ_k D_k J_k(Z̄) is the update's Jacobian before the clip at fixed q, so a pinned slot no longer looks contractive.
- **The κ mask** ✓: her `vad_live`, both presences, the gap flag and log δt kept; his VAD, `who_live`, `floor_live` and the since-change number zeroed before κ̄ and D_θ.
- **The value route named** ✓: his stored futures are read back through o^r, P_m and the summaries. This is the one raw route left under the strong row, and s_val measures it.

### Serious objection

R-S1 (above, shared with EK2).

### Minor objections

- **EK4-m1. 2+ against 1+ is a non-nested comparison, and the perspective it measures is identified only through the seat-swap tie.**
  - 1+ and 2+ differ in the context the third slot's heads read (c^∘ with role self, or c^• with role other). Neither contains the other, so a paired loss difference can favour either with neither model wrong. This is the Vuong situation (from memory). Rule A's paired simultaneous intervals are the right instrument; the reading "2+ beats 1+ ⇒ perspective" also needs c^• to be the same head applied to the swapped seat order (weight tying across seats). Otherwise 2+ against 1+ also compares two different context functions.
  - `mix` encompasses both (g = 0 is 1+, g = 1 is 2+). But it starts at g = σ(0) = ½, so it is not nested at its start, and its learned g is reported only.
  - *Repair:*
    - start `mix` at 1+ (g = σ(a_g) with a_g initialised at −6, so g ≈ 0.0025);
    - read "perspective" also as the encompassing test 1+ ⊂ mix: a likelihood gain with g moving away from 0 (Mizon and Richard's encompassing, from memory), beside step 2 of the chain;
    - add `seat.swap_tie` (the context head's output for his seat equals the same head on the seat-swapped inputs, bit for bit) to the order chain's prerequisites.
- **EK4-m2. Two smaller items of the R interface** (absorbed by R-S1's repair, listed so EK4's own table is complete): the memory reason for d_R = 16 (it does not hold against EK2's projection), and the per-module L_pair (it does not train the pooled ẑ the hosts read).

### Expressivity

- **Attention:** generated keys (forward-model predictions) over a module bank.
- **SSMs:** input only as an error through an inverse tied to the output map.
- **Fast weights:** β is a delta rule on the generator's output.
- **Gated cells:** a GRU-like interpolation plus a tempered correction.
- **Memory networks:** procedural addressing.
- **Kalman fast weights:** none (a covariance over his state in her coordinates would be a fourth line).
- **MOSAIC, mixtures of factor analysers, ToMnet, BToM, I-POMDPs** (from memory): the other's state in her generator's coordinates; with 1+ and 2+, the record's only second-order quantity that can be separated from capacity at equal parameters.
- **Original:** Principle 3 made literal twice: a carried state of him in her coordinates (standalone), and an address through her body map at EH1's price (the join).

---

## EK5: the chain, ready for its lean run

### Strongest form

**A positive, compartmental multi-timescale flow under every association (Benna–Fusi's chain in mass coordinates), stepped exactly by the code base's one exponential, written by EH1-S's delta rule at a learned depth, with a slow momentum of her own surprise that is silent when nothing is observed, centred without bias under any mask, and scaled so that K4's shares survive; plus the first stability certificates of chain × td, and the plainest statement in the record of what a synthetic gap law lets a clocked state learn.** Re-derived:
- **M3′** ✓: E[w(ẑ − z̃)] = 0 iff z̃ = E[wẑ]/E[w]. The centre must be w-weighted.
- **M4** ✓, stated honestly. For a common signal across a group's present rows, Σ_{p∈G} w_p x_p is invariant to the share. For independent noise its variance is multiplied by 1/⟨v̄⟩_G (≤ 4 under the floor). EK5 restates `mom.mask_scale` on the common component and logs the rest. **This is a correction of CCEJ1's EJ5-m1**, whose test assumed variance would be preserved in general.
- **M5** ✓. Normalising validity only keeps a ½ write share at ½.
- **G1** ✓, and important beyond the chain. If Δt is drawn independently of the recordings, p(post-gap | history, Δt) = p(post-gap | history), so the population optimum is flat in Δt. A clocked state can reach Δt-flat carry over [10 s, 1 day] only by slowness, so training pushes carried content to slow levels. That is a bias the live system inherits: forgetting that is too slow is what the loss rewards under the synthetic law.
- **P2** ✓. With a_k b̃_k > 0, L = DSD⁻¹ and ω = cD⁻²b give H(s) = c Σ_k (q_kᵀD⁻¹b)²/(s − λ_k), positive real.
- **P3** ✓. With y = (iνI − L)⁻¹b, Re bᵀy = Re y*(−iν − Lᵀ)y = −½y*(L + Lᵀ)y ≥ 0.
- **The counter-case** ✓ in kind: the mass read out of a leaky chain is a phase-type survival function, which need not give a positive-real transfer.
- **`leak_only`** ✓: a diagonal gap generator gives F = expm1(−Δtℓ) exactly; at pull off and floor none, U is unchanged over an absence.

### Serious objection

None.

### Minor objections

- **EK5-m1. Compensation is chosen by initial timescale, while rates are learned.** "Deep" means levels initialised at ≥ 1 h. A level that learns a slow rate from a fast initialisation is then decayed uncompensated, and EK1 compensates every decayed tensor. *Repair:* compensate where the current r·Δt < 2⁻¹⁶ (a per-step mask, no gradient), or every level (≈ +1 % of step time), with v6's bf16 carry, so the chain and the code base share one arithmetic.
- **EK5-m2. C3 certifies more than EK5 claims, and the yield is the part that is not certified.**
  - If L_t + L_tᵀ ⪯ 0 at every step and ω ∝ b is fixed, then V = ½‖U‖² is a common storage function for the time-varying loop: V̇ = UᵀL_tU + (bᵀU)u ≤ yu (Willems, from memory). So C3 certifies the **time-varying** chain, not only a frozen one.
  - The yield breaks it in one place: moving an excess e from level 1 (clipped at τ) to level 2 changes ‖U‖² by 2e(u₂ − τ), which is positive when |u₂| > τ.
  - *Repair:* relabel C3 "time-varying certified where L_t + L_tᵀ ⪯ 0 at every step" (one eigenvalue per row group per step, logged as a share), keep C1 and C2 frozen-time, and log the yield's bite with the sign of u₂ − τ in chain × td.
- **EK5-m3. The blind baseline with `static` rates is one cell of a 2 × 2.** It isolates Δt-shape from context only against `static`. *Repair:* EK1-m4's harness definition, with EK5's contrast kept as the {blind, clocked} × static row of the 2 × 2.

### Expressivity

- **Diagonal SSMs (S4D, S5, LRU, Mamba):** the same class at fixed couplings; different through time-varying transfer, the yield, depth access and exact gap steps.
- **Linear attention, GDN, Titans:** GDN at m = 1; momentum of surprise like Titans at m = 2, one way.
- **Gated cells, MTRNN:** fixed timescales without mass flow.
- **NTM, DNC:** no allocation.
- **Kalman fast weights:** none.
- **Benna–Fusi, Fusi–Drew–Abbott** (from memory): exact in mass coordinates, trainable, with an exact long-gap step and now a time-varying stability certificate in one cell.
- **TD and successor models:** chain × td consolidates value estimates across timescales.
- **Original:** a trainable consolidation chain with an exact long gap, and the record's clearest identification statement (G1) about what a clocked memory can learn from data whose gaps are drawn.

---

## EK6: harness v10 (exempt; only where it touches the mathematics)

**Strongest form.** A plan in which every run is priced in both hardware classes from per-epoch figures, every arm choice is listed with its cells, every Principle-3 arm is outside loss, and every Rule A winner is re-scored under all six K4 readings at no training cost. Re-checked:
- **The sets' sums** ✓. CCEJ1's set on v10 blocks: 16.2 + 15.5 + 58.7 + 42.7 + 23 + 7.35 + 0.2 = 163.65; low 116.2; home 262 at κ = 1.6; 10.9 days.
- **The flip check** is a simultaneous max-|t| over six readings at α/k, symmetric in the readings ✓.
- **The cells** ✓: 175 × 3 = 525 for each events placement.

**Minor objections.**
- **EK6-m1. `reading.shared` binds a map the files do not yet share.** §2.2 names R's owner "EJ4's form → EK4, imported by EK2", but EK1 and EK2 wrote d = 32 and a different pairing term. *Repair:* the R row of §2.2 states d = 32 and R-S1's pairing term, and `reading.shared` and `R.pre_hash` are phase-0 prerequisites for every Principle-3 arm.
- **EK6-m2. §3.4's blind arm contradicts the code base's.** "One learned constant retention per gap step" is EK2's and EK4's form; v6's identity 31 is a learned constant Δt inside every closed form; EK5's adds `static` rates. *Repair:* EK1-m4's single definition and its 2 × 2 cells, printed in §3.4 and §10.1.
- **EK6-m3. Registry additions from this review.** `voltd.floor_heteroscedastic` (EK1-S1); `mom.k4_share_kept` bound to the host (EK1-m1); a TwoSum case in `num.slow_decay_semigroup` (EK1-m3); `host.ev_score_finite` (EK3-m1); `seat.swap_tie` (EK4-m1); `reading.shared` and `R.pre_hash` (R-S1); the share of J > 1 steps logged (EK2-m1); C3's per-step eigenvalue share (EK5-m2). Each is phase-0 code, priced inside H.
- **EK6-m4. One name per arm.** §10.1 lists `za_floor` {predictive, model}, v6 {row, model}. *Repair:* one name (v6's), and with EK1-S1's repair the value `row` means the ratio floor.

---

## Expressivity across the round (one table)

| Family | EK1 (maps; all settings) | EK2 (coupling) | EK3 (events) | EK4 (inverse of her generator) | EK5 (chain) |
|---|---|---|---|---|---|
| **Attention** | the store's read is attention over records | no retrieval; carried partialled slope | fixed state, closed compensator | generated keys over a module bank | compressed depth |
| **SSMs (S4, Mamba)** | key-addressed joint Kalman write | validity-gated diagonal filter bank under a second-order state | selective SSM with hard learned selection and a hazard read | error-driven input through a tied inverse | same class at fixed couplings |
| **Linear attention, fast weights** | nests GDN-λ/γ/κ, Longhorn | RLS fast weight with masks, a learned prior and concurrent writers | — | β a delta rule on the generator's output | GDN at m = 1 |
| **Gated cells** | gates are rates | — | CT-LSTM-like flow | GRU-like interpolation plus correction | one level |
| **Memory networks** | evidence-counted slots, exact hold | — | — | procedural addressing | no allocation |
| **Kalman / Bayesian fast weights** | exact J-writer step, positive-term leave-one-out | exact per write group; order-free concurrent writers | — | — | — |
| **The field's own** | HGF level 3 over TD rows | TVP-VAR, APIM over time, discrete Hawkes (J-a's static corner) | grouped-time hazards, counting processes with censoring, Hawkes nested | MOSAIC, MFA / MCFA, ToMnet; encompassing tests for 1+ against 2+ | Benna–Fusi, positive-real transfer, storage functions |

**What no entrant represents yet:**
- a certainty over his state in her coordinates (EK4 has no covariance; a fourth line);
- a coupling slope persistent across timescales (coupling × chain is four lines, refused);
- **a state that cannot learn a spurious Δt-shape from a synthetic gap law.** EK5's G1 shows the clocked forms are rewarded for slowness. A state invariant to time reparametrisation (a signature) would carry nothing Δt-shaped by construction. This is the first slot I propose for EL;
- **influence identified under feedback.** Every coupling and direction quantity is estimated in closed loop (her expressions move his and back). Forssell and Ljung's closed-loop identification (in research/) says such slopes are biased without an instrument. No entrant uses one.

---

## Most promising and boldest

- **Most promising: EK1.** It is the code base every hosted family runs on, its own lines are identical for the fourth round running, and this round it acquired one exact exponential, a slow-decay arithmetic that keeps its semigroup, a verified compact backward and the owners' lines. Its serious objection (EK1-S1, the floor on heteroscedastic rows) has a where-list repair that changes no displayed line. Among the new fields, **EK2** is the nearest to training: exact under every mask, hosted, lean-priced, and now with timing coupling (J-a) and the strong form of Principle 3 on one frozen body map once R-S1 is repaired.
- **Boldest: EK4.** It is still the only operation in which his state is held in her body's coordinates and the only one with a second-order quantity, and `order = 1+` now makes that quantity separable from capacity at equal parameters. Close behind: **EK5's G1**, which turns a data fact (synthetic gaps) into a theorem about what every clocked state in the competition will learn.

---

## Joins and special cases (each at most three equations)

**Special cases, verified (✓ each re-derived or checked against its named test):**
- EJ2 = EK2 at `writers = pooled` (J = 1; identity 5) ✓; EH1-C/slot at J = 1 ⊂ EK2 ✓; EI3 = EK2 at `cov_per = bin` under equal masks ✓.
- Discrete Hawkes cross-excitation ⊂ J-a at a ≡ 1, π ≡ 0, Γ = Γ₀ ✓.
- EH1 ⊂ `key = inverse` at χ = 1, W_q = 0 ✓; EJ2's R(y) is R's corner at full validity, ψ = F̄, z₀ = 0, κ₀ = 1 ✓ (`reading.ej2_corner`).
- Order 1 ⊂ 1+ and ⊂ 2+ ✓; 1+ and 2+ ⊂ `mix` at its end points ✓.
- EH1-S ⊂ EK5's chain at m = 2 (every floor level by `floor_scope = plastic`) ✓; td-spread ⊂ chain × td at m = 1 ✓.
- Clocked and blind are one family evaluated at the gap's Δt or at a learned constant Δt (identity 31) ✓ under v6's definition.

**Joins written this round, checked:**
1. **J-a (EK2), the coupling of change timing.** Three lines, 422 tokens with (xe) ✓. With EK2-m2, its event rows take EK3's ratio target with the mark scale in ω_r: exact per group.
2. **`events = channels` + `key = inverse` (EK3).** EH1's (1C), (2C) and (3·i) with 1,022 rows: three lines, **485 / 404** on the shared R ✓. Under `ctx_other = inverse` his mark bits leave x ✓.
3. **`key = inverse` in v6 (EK1, EK4).** 485–486 / 404–405 label-normalised ✓.
4. **`regressor = inverse` (EK2).** 514 ✓.
5. **chain × td (EK5).** 296 ✓; C3 now time-varying certified where it holds (EK5-m2).

**New join proposed here: J-d, the chain addressed through her body map (EK5 × EK4's key).** The chain replaces S's two lines with one, and the read is (3·i). So the primary form is two lines, and with momentum three:

$$
\textbf{(1·ch)}\qquad U_t=\mathcal Y_\tau\Big(\underbrace{e^{-\Delta t_t\lambda}\odot e^{\Delta t_t\,L_t}\,U_{t-1}}_{\bar U_t}+b_t\otimes\sum_i\operatorname{diag}\!\big(\varsigma^i_t\odot\beta^i_t\odot m^i_t\odot\big[y^i_t-(\bar M_t\odot A^i_t)\mathbf 1_K\big]\big)\hat A^i_t\Big),\qquad \bar M_t=W_0+\omega^{\top}\bar U_t
$$

$$
\textbf{(2·ch)}\qquad h_t=e^{-\Delta t_t\lambda_h}\odot h_{t-1}+\big(\mathbf 1-e^{-\Delta t_t\lambda_h}\big)\odot N\big[w_t\odot(\hat z_t-\tilde z_t)\big],\qquad \hat z_t=\big(\bar z_t,\ \log(\mathbf 1+\bar z_t^{\odot2})\big),\quad w_t=\bar\eta_t\odot\bar v_t\oslash\langle\bar v_t\rangle_G
$$

$$
\textbf{(3·i)}\qquad \big(\mu^r_t(\tau),\sigma^{2\,r}_t(\tau)\big)=\big(L\,G_\tau\,o^r_t,\ (L\,G_\tau)^{\odot2}v^r_t\big)\oplus D_\theta\Big(\mathrm{VIB}\big(\Pi[\,o^r_t;\ \varrho^r_t;\ M_tq^r_t;\ \bar\kappa^r_t;\ c^r_t\,]\big),\kappa_t,\varphi(\tau)\Big),\quad k^r_t=\operatorname{sparsemax}\!\Big(\big(W_q\big[R(y^p_t,v^p_t)\big]_{p\in r}+\chi\,W_c\,c^r_t\big)/T\Big)
$$

- The per-block read o^r is (3)'s underbrace, and R is the shared reading. Both are counted inside (3·i), as v6 displays it.
- The writers' keys Â^i are recomputed at closing from the birth readings stored in the ring (v6-8), as in S under `key = inverse`.
- **Under the strong row** (χ = 0, `ctx_other = inverse`): η̄ = 0 on his rows in w, so his raw innovations do not reach h and, through G_β and G_g, her gains. This is a where-list item; his rows stay targets (the value route, s_val).
- **Count:** primary (1·ch) + (3·i) = 89 + 287 = **376 label-normalised**, 7 % shorter than EH1-S with `key = inverse` (404); with momentum 461. It nests EH1-S with `key = inverse` at m = 2 (EK5's TE1) and EK5's chain at χ = 1, W_q = 0.
- **What it represents that neither parent does:** a multi-timescale consolidation of associations whose address is her reading of both people through her own body.

**Refused (each four assignments):** coupling × chain; chain × td with momentum; a carried reading (z with its own recurrence) inside EH1, EK2 or the chain; J-d with chain × td's rows; a strong-form J-a whose marks are recomputed from R (a second learned head on readings, EK2 §1).

---

## For the home desktop (proposed, not decided): picks from all rounds since EA

Blocks and prices are EK6's §11.3 (data-centre class, low–high (central)), with the home card at κ = 1.3 / 1.6 / 2.0 on the central (EK6's assumption until phase 0's κ̂_type). chk2.py (b) re-adds the set.

1. **The map family on code base v6** (EF1 → EG1 → EH1 → EI1 → EJ1 → EK1; P1 with the store gated and the gap-blind arm), with EK1-S1 and EK1-m1–m4 repaired, and **EH2 inside it** (P2): 41.9–75.5 (58.7) + 30.6–54.8 (42.7).
2. **EK2's coupling, lean, hosted** (N3-lean: lean ×3, `regressor = inverse` ×1 on the frozen R, static ×1; main arm, J1 and diagonal at the gate; J-a as one gate arm): 17–30 (23).
3. **EK4's `key = inverse` join, lean** (N5k-lean: the weak and the strong row, P1's EH1-C as comparator), **with R pre-fit once and shared with item 2**: 12–21 (17) + R 0.3–0.8 (0.55).
- **Plus** H10 16.2, E₃′ 15.5, the events gates g4 7.35 (EK3 is exact now, so its gate runs on the frozen head H*), flip ×2 0.4.
- **Set total:** **128.6–234.1 GPU-h data-centre class, central 181.4 (≈ 7.6 days); home card central 236 / 290 / 363 GPU-h, ≈ 9.8 / 12.1 / 15.1 days; full span 167–468 home hours (7.0–19.5 days).** Pending EK deltas (EK6 §11.4: packed Σ, `writers`, the J-a and join gates, two blind gate arms) add ≈ 2.7–6.4 data-centre, under half a day at κ = 1.6.
- **Why these three:**
  - each is a three-line setting on one code base, so every comparison is paired by stream and seed;
  - the coupling is the only second-order state that is exact under the masks the data actually has;
  - the join puts Principle 3's strong form into the first wave at EH1's price;
  - **one frozen body map serves both strong forms**, so the first wave answers whether reading both people through her own body costs forecast accuracy, in two operations at once, on one R.
- **Against EK6's table:** this is CCEJ1's set (163.7) with N5k-lean and R's pre-fit added (+17.6 central, +1.2 days at κ = 1.6), or CCEJ3's set with N3-lean in place of the chain lean (−26.4 against 207.8).
- **Second wave, in order:** EK3 hosted (N4h, after its gate; home ≈ 39 at 1.6); EK5's chain lean (N6-lean; ≈ 56); EK4 standalone with the order chain 1 → 1+ → 2+ (≈ 67); EH4-C pair (≈ 37).

---

## Slots for round EL (a widening round: at least half the designers start from new fields or viewpoints)

### Six designers, three critics (if EL starts before 2026-12-23 03:00 KST)

| Slot | Start | Task |
|---|---|---|
| **EL1** | EK1 (deepen) | **Code base v7, frozen for training:** EK1-S1 (the ratio floor; `voltd.floor_heteroscedastic`); m1 (EK5's w hosted; `mom.k4_share_kept`); m2 (the bound printed); m3 (TwoSum); m4 (one blind definition, {clocked, blind} × {context, static}); EK2's block lines hosted with `writers` and the overlap correlation; EK3's ratio target hosted; **one R** (d = 32, R-S1's pairing term, `reading.shared`, `R.pre_hash`); J-d behind the interface. |
| **EL2** | EK2 + EK4 (deepen) | **One body map, two strong forms, ready to train:** R's pre-fit recipe and alive conditions; the coupling's `regressor = inverse` and the key join on one checkpoint; J-a with the ratio target and ω_r; EK4's order chain with `mix` started at 1+ and `seat.swap_tie`; EK6's phase-0 prerequisites for every Principle-3 arm. |
| **EL3** | EK6 (deepen; specification) | **Harness v11:** the critics' EK sets priced side by side, with EK-round deltas folded in; the registry rows of this round; the 2 × 2 blind cells; κ̂ procedure unchanged. Exempt from the three-equation rule; decides no switch. |
| **EL4** | **new field: rough paths and signatures** (Lyons; signature kernels; log-signature RNNs and neural CDEs, from memory; research/ holds chevyrev-kormilitzin, liao-2019, moreno-pino-2024, kidger-2020, morrill-2021) | **A lived log-signature state of both people's streams**, updated by Chen's identity (one recurrence), with a lived linear read (an RLS or delta write over signature features, one line) and the harness's read. The case for it is mathematical: a signature is invariant to time reparametrisation, so under the synthetic gap law (EK5's G1) it cannot learn a spurious Δt-shape, and a gap of any length is the identity on the state unless the operator's clock enters as a channel. Three lines, learned, unnamed. |
| **EL5** | **new field: the Bayesian learning rule and exponential-family writes** (Khan and Rue 2023; conjugate-computation variational inference; online natural gradient, from memory) | **One write for Gaussian feature rows and Bernoulli event rows:** a natural-gradient update of each row's natural parameters (Kalman exactly on Gaussian rows; a variational online Newton step on Bernoulli shares). This removes the mismatch between linear writes of shares and their cloglog score that EJ3, EK3 and J-a all patch. Three lines on the map's layout. |
| **EL6** | **new viewpoint: closed-loop identification** (Forssell and Ljung 1999, in research/; instrumental variables; directed information, also in research/) | **Influence identified in feedback.** Her expressions move his and back, so every coupling or direction quantity in the record is a closed-loop estimate and biased without an instrument. A three-line coupling whose write uses an instrument the loop cannot reach (for example, her own lagged innovations as instruments for his features in his rows: an IV-RLS write), trained end to end, with the bias of EK2's direction quantity as the comparison. |

Three of six slots (EL4–EL6) start from new fields or viewpoints, as the widening rule requires.

### Two designers, one critic (if EL starts after 2026-12-23 03:00 KST)

| Slot | Start | Task |
|---|---|---|
| **EL-a** | EK1 + EK2 + EK4 (deepen) | **The first wave ready to train:** code base v7 with EK1-S1 and m1–m4; one R (d = 32, R-S1's pairing term) pre-fit once and shared by the coupling's lean inverse arm and the key join's strong row; J-a as a gate arm with the ratio target; every phase-0 prerequisite of the proposed set written as a test. |
| **EL-b** | **new field: rough paths and signatures** | As EL4: a lived log-signature state, three lines, with the identification argument made explicit (what a reparametrisation-invariant state can and cannot learn from synthetic gaps, against the clocked forms and the 2 × 2 blind cells). **If the operator prefers the feedback question**, EL-b becomes EL6 (closed-loop identification of influence). |

The single critic covers all three angles.

---

## Statement

No experiments, training, simulations or data access were run for this review. The private algebra and arithmetic checks in /tmp/claude-0/CCEK1/ are not evidence. Levels, rows, cells and readings are named only as the files name them. Every repair above changes an implementation, a test, a definition of an engineering arm or a label, never a switch's value or default. The proposed set is a proposal; the final training set is the operator's.

No experiments, training or simulations were run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
