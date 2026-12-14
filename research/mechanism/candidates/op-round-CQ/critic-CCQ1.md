# Critic CCQ1 on round CQ: mathematics and internal consistency (CQ1–CQ6)

Critic CCQ1, round CQ (deepening; full pace), 2026-12-14. Angle (00-brief.md, Critique table): shapes, well-definedness, claimed derivations and special cases re-derived, stability, what is learned and what is set.

| Design | Serious | Minor | Fatal |
|---|---|---|---|
| CQ1 the join written once with round CP's parts | 3 | 9 | no |
| CQ2 the self slot made exact | 1 | 5 | no |
| CQ3 censored multi-process conditioning | 1 | 4 | no |
| CQ4 the literal tangent | 2 | 5 | no |
| CQ5 the chart identified under the real predictive | 1 | 4 | no |
| CQ6 slow scales completed: the loop pencil | 1 | 5 | no |

**Read.** Round CQ's 00-brief.md (binding, including its Critique section); problem-core-operation.md; brief.md (Goal, Long-term goal, Principles); problem-internal-state-v2.md and constraints.md §1–3 (IS-9, K4, K13); report.md (the summary after round CP, Report 92, the open-questions list); round CO's 00-brief.md (the fields-used list); round CP: critic-CCP1.md (my predecessor, in full, to check what was repaired), with CP1, CP3 and CO6 consulted where a CQ design cites a definition (the bounded-influence weight m̂, the timing act (RACE)). All six designs CQ1–CQ6 in full. I did not read the other round-CQ critiques.

**No validation was run.** No simulation of her, no partner, no gate, no benchmark. Six short checks (D1–D6, §10) are in /tmp/claude-0/ccq1/checks.py with output in checks.out. Each is an identity, an estimator's mean and range, or an eigenvalue on fixed numbers. None models her.

**Rules kept.** Each design's strongest form comes first. Every objection carries a repair. A design is fatal only if no repair keeps its core. **S** marks a serious objection (a stated claim, derivation or guarantee fails as written, or two designs that must meet contradict each other); **m** a minor one. No operator switch is decided. No situation or behaviour is named in any mechanism; the designs' illustrations are marked as such and are not treated as parts.

---

## 1. Summary

| Design | What re-derives | Main serious objection(s) |
|---|---|---|
| **CQ1** | Theorem S′ in Hilbert's metric: Bayes isometry, Birkhoff contraction, the diameter cap, and TV ≤ tanh(d_H/4), which is sharp (D6); Prop. L(a)'s Lyapunov function for constant gains; θ* = (I − KD)⁻¹(M₀ + KDΔ₀); (DW₁)'s unbiasedness (thinning × Poisson estimator = Z·e^{X} = π_hab/π); the max-member open stretch ⌈1/α*⌉; Prop. X(c)'s Ville step for a predictable temperature; Prop. M(d)'s variance floor for ratio-unbiased weights | **S1** the reset gives IS-9 only at full satiation, not per need (CQ2's C1: 0.793 against 0.691), while statement 3 and Prop. F(c) say "every tick". **S2** row R is "bounded in every realisation" only if L̄ < ∞, but on displays L_σ = r̂ is the Poisson estimator, which is unbounded (D1: max 65.8 where the true ratio is ≤ e^{c̄} = 7.39). **S3** the chart site's temperature η_χm̂² reads the current innovation: the site is an improper score (CQ5 K5) and Prop. X(c)'s coverage proof needs the temperature fixed before o_s (D2: factor mean 1.383 > 1) |
| **CQ2** | M2′ (IS-9 per need, no lag) from (PCI)'s statelessness; the act estimator's mean and its second-moment bound e^{2c̄}; the sinh² identity for the flips' χ²; M3′(c)'s supermartingale over a budgeted window (E ρ̂² ≤ W_max e^{v̄}); L1′(a)'s max-norm argument for any scalar gain path; L1′(b) by H∞ small gain; L2′(a); Prop. H(a)'s Fisher matrix | **S1** the share's identification from one partner rests on an unargued shape: Θ's prior is isotropic in natural-parameter coordinates while Δ's is ∝ Σ^pop. Isotropy in one parametrisation is a choice of coordinates, and with any other shape (∝ Σ^pop, or unknown) one partner identifies nothing (H(b) in general) |
| **CQ3** | (CR)'s range, open stretch ⌈(1 − α*)/α*⌉ and window count α*(n − j) + 1 + 1/γ_min for any predictable step path; Prop. 2(f)'s open share 1 − α*; ŝ_d(ϱ) = ϱ + 1/ϱ + O(ϱ⁻³) (D4: within 1 % at the radial 0.005 quantile); Δ(T_J ⊗ T_g) = Δ(T_J) + Δ(T_g); the directional class (CL) by Sherman–Morrison; (LAT)'s terminal-cell probability | **S1** "a lasting mark of one moment is exactly the sum of what passes the four doors" omits a fifth door: every block written from a learning copy's live site at weight m̂ (class blocks, laws, person copies, the party law's lift, the chart) takes one bounded step from o_t and keeps it |
| **CQ4** | (INJ)'s covariance derivative ΔC + ΔVΔVᵀ; (PROP)'s δP⁺ = (I − KH)δP⁻(I − KH)ᵀ; K3's agreement with the merged filter in one linear-Gaussian configuration; the once-per-draw rule (E_P̃[L·h] = E_P[h], never L²); Boruvka's excursion estimating equation | **S1** Theorem E's route list omits the route literal → act → world → base → later gate → later literal term, which its own Prop. I′ lists (I→W, W→I): under the reference (Hab-τ) and Q^liv the act reads τ nonlinearly, so τ is not linear in each L_d (D5: −0.10723 against −0.08476). **S2** Prop. B's per-path bound needs L̄ < ∞; acts and displays use the unbounded Poisson estimator (D1) |
| **CQ5** | The impropriety of an observation-weighted log score; Lemma U per configuration under (O); Lemma W♯'s Wiener–Tauberian argument and the sufficient condition for (Z); Lemma N with the degree argument; the residual's separation by completeness; Prop. C's running plug-in martingale | **S1** Prop. C needs, for each candidate (φ, θ), that candidate's own predictive over the whole past; the site and the net are computed with the running filter at φ̄, and net points that enter later have no past sums, so the stated time-uniform coverage is not what the recipe computes |
| **CQ6** | (LP) and the self-referential identity C_bb = F_b; (CONV)'s right and left null vectors, diffusion and ramp; Prop. L′(a)–(c) (SPD Lyapunov; diagonal stability giving ‖K‖‖D‖ < 1; the M-matrix iff); the settled/secular Fredholm split; (TF′) with the tape term | **S1** "exhaustive by construction" fails: J̄ can have eigenvalues ±iω, ω ≠ 0, with an empty kernel, a neutral rotation of conventions (D3: eigenvalues ±0.5i, det J = 1.06), and whether it is neutral depends on the gains (with gains (1, 1, 3, 3) it contracts), so the pencil alone cannot classify it |

**Verdict in one line.** None is fatal. Every headline construction re-derives in its stated setting. The nine serious objections are of three kinds: an exactness claim that holds for a narrower case than stated (CQ1 S1, CQ3 S1, CQ4 S1, CQ6 S1); a bound whose premise the design's own estimator or temperature breaks (CQ1 S2, CQ1 S3, CQ4 S2, CQ5 S1); and an identification that rests on an unargued coordinate choice (CQ2 S1). Each has a repair in the design's own grammar, and none of the repairs adds a rule or a kind.

---

## 2. Where the designs meet: consistency findings

**Z1. IS-9 at the first satiated tick, per need (CQ1 S1 against CQ2).** IS-9 says every effect of *a* need is exactly zero when *its* deficit is zero. CQ1's reset sets β^old := α^self only when c_t = 0, i.e. when every gate is closed. If need k closes while need j stays open, β^old still carries the tilt that k's cost put into it, so k acts on her timing at its zero deficit for as long as j is open. CQ2 found this and measured it (its C1: flip rate 0.793 after k closed, against 0.691 for the same present cost in a history where k was never open). CQ2's (PCI) starts every tick's improvement from the plug-in fixed point at the present cost, so the act at t is a functional of (X_t, γ_t) and tape only (M2′). CQ1's reset is (PCI) at γ ≡ 0. **Settlement:** the host takes (PCI). A cheaper alternative with the same per-need exactness is "reset whenever the set of open needs loses a member": after a reset, β^old has accumulated costs only from needs that have stayed open since, so no closed need is in it. It keeps the multi-tick convergence of iterated improvement that (PCI) gives up. Both should be stated; (PCI) is the simpler proof.

**Z2. One estimator, and it must be bounded where boundedness is claimed (CQ1 S2, CQ4 S2; CQ2 minor).** CQ1, CQ2 and CQ4 all use r̂ = Ẑ·Ê with Ê = Π_{n≤N}(1 + X_n/c), N ~ Poisson(c). It is unbiased for e^{E X}, but its range is unbounded (Ê ≤ 2^N). CQ1's row R bound ‖R‖ ≤ 2L̄D_R and CQ4's Prop. B take L̄ = sup L, which is then infinite on displays and acts. The true ratio is bounded: π_hab/π = Z e^{X(u)} ≤ e^{c̄}, since Z ≤ 1. **Repair (one line):** estimate e^{μ} for μ ∈ [0, c̄] by thinning from above, Ê′ = e^{c̄}·Π_{n≤N}(1 − (c̄ − X_n)/c̄), N ~ Poisson(c̄). Each factor lies in [0, 1], so Ê′ ∈ [0, e^{c̄}], and E Ê′ = e^{c̄}e^{−(c̄−μ)} = e^{μ} (D1: mean 2.2250 against 2.2255; maximum exactly e^{c̄} = 7.389, against 65.8 for the Poisson form). The cost is a larger second moment (11.0 against 7.3 at c̄ = 2), which CQ2's budget absorbs: E Ê′² ≤ e^{c̄}E Ê′ = e^{c̄ + μ} ≤ e^{2c̄}, the same bound CQ2's (BUD) already charges. With Ẑ the average of M fresh thinning acceptances (CQ2), r̂′ = Ẑ·Ê′ ≤ e^{c̄} on every path, and every "in every realisation" claim survives.

**Z3. The chart's site and its predictive: three forms (CQ1 §2.1, CQ5 §2.2–2.3; CQ1 S3).** CQ1 keeps CP3's site on a dedicated chart copy (per-configuration Riccati covariances, unweighted means) at temperature η_χm̂². CQ5 uses the need-free exact copy p⁰ itself and the exact log probability of the coarsened observation, at weight 1. The weight m̂ = m_𝔰·m_IMQ·b_c (CO6 §2.5) reads the current whitened innovation, so it is not predictable. Two consequences for CQ1: (i) E_P[w(o)(−log p(o))] is minimised by p ∝ wP, so the chart learns a tilted law (CQ5 K5: variance 0.902 at c = 16), while the exact copies condition with the untilted one; (ii) Prop. X(c)'s step E[(p_φ/p_{φ*})^{a_s}] ≤ 1 needs a_s fixed before o_s. With an exponent that depends on o the factor's mean can exceed 1 (D2: a(o) = 1[p_φ > p_{φ*}] gives 1.383). CQ5's argument also undercuts CQ1's chart copy: its pseudo-covariances (Riccati per configuration, held as if the configuration never switched) are not any exact copy's predictive, so the chart fits coordinates in which no exact copy conditions. **Settlement:** CQ5's site and p^χ, with CQ5's routes U, W, N in place of the chart copy's premise (M). CQ1's confidence sequence is then replaced by CQ5's, subject to CQ5 S1.

**Z4. The level: max-member rule (CQ1) or credit counter (CQ3).** Both repair CCP1's aggregate counterexample. CQ1's max-member rule bounds the open stretch by ⌈1/α*⌉ but its window count Σ_i(α*(n − j) + (1 + 2γ_i)/γ_i) carries a factor |Γ| on the rate. CQ3's credit counter u_{t+1} = u_t + α* − err_t with α_t = γ_tu_t opens and closes every member at once (member i is open iff u ≤ 0), keeps the open stretch at ⌈(1 − α*)/α*⌉, and gives N ≤ α*(n − j) + 1 + 1/γ_min for any predictable step path (re-derived: N − α*(n − j) = u_{j+1} − u_{n+1}, with u ∈ (−(1 − α*), 1/γ_min + α*]). CQ1 removes the grid weights ϖ; CQ3 keeps ϖ to learn the step γ_t, which no guarantee then depends on. **Settlement:** CQ3's credit form in the host; ϖ returns as a block that only sets efficiency. Both designs share the honest gap CQ3 states (Prop. 2(f)): the open *share* can be 1 − α* under an adversary that pays one far exceedance per cycle.

**Z5. Theorem S′ (CQ1 §5.1) and Theorem S″ (CQ3 Prop. 3).** They agree: Bayes is a d_H isometry; predict contracts by Birkhoff's τ; the product kernel's diameter is additive (Δ(A ⊗ B) = Δ(A) + Δ(B), because the supremum of a sum of independent cross-ratio terms separates), so class II adds nothing. CQ1 adds the diameter cap (any two images of the positive cone lie within Δ̄), which lets open ticks enter the sum with a bounded term; CQ3 treats them as bad windows. Both are correct; CQ1's form is stronger where its moment condition on the world's raw radius holds. Two shared points: (a) both state the theorem for two filters that **share one coarsening**; each need-free filter reading its own predictive would cut its own cells. CQ3 says so (Prop. 3(e), the dither gives the result in mean over δ); CQ1 should say the same (m2). (b) CQ3 and CQ6 convert with TV ≤ (2/log 3)tanh(d_H/4); CQ1's TV ≤ tanh(d_H/4) is the sharp constant (D6: the ratio reaches 1.0000; the two-point extremal is TV = (√E − 1)/(√E + 1) with E = e^{d_H}). Minor in CQ3 and CQ6.

**Z6. The design weight: per-decision support and clip (CQ1) or budgeted window (CQ2).** CQ1 weights over 𝒟 (her decisions that are arguments of the features) and clips at ρ̄, with a bias whenever ρ > ρ̄. CQ2 weights over a backward window cut where a predictable log-second-moment budget runs out, with no clip and E ρ̂² ≤ W_max e^{v̄} (re-derived: Y_k = A_kΠ r̂²_s e^{−m_s} is a supermartingale; a union over the ≤ W_max starts). CQ2's form is exact inside its window and covers acts, flip paths (Wagner's estimator, exact where CQ1 and CQ4 still use the plug-in path ratio) and speech; its leak is bounded by mixing beyond the window. CQ1's 𝒟-restriction corrects only the decisions that are explicit feature arguments, which is exact as an excursion (its Prop. M(c) is correctly scoped) but leaves the influence of other decisions on the features to the leak. **Settlement:** CQ2's (BDW), with Z2's bounded estimator.

**Z7. The copying share in the loop (CQ1 Prop. L, CQ2 L1′–L2′, CQ6 §4).** CQ1 makes the share s = τ²_Θ/(τ²_Θ + τ²_Δ) a read but leaves it out of its slow loop θ̇ = G_θ(M₀ + Kϑ − θ). With the hierarchy, her shared part's target is Θ^pop + S(evidence on his sum − Θ^pop), so the loop gain is SKD (CQ2). CQ1's N4 condition ("an eigenvalue of KD at 1") and its rest point should read SKD and (I − SKD)⁻¹. CQ6's two-cycle uses K, D without S; S belongs in her row of 𝒦. With S ≺ I wherever Σ^pop ≻ 0 (CQ2 L2′(a)), co-referential directions survive only where people do not differ or where his accommodation amplifies. This is a real seam (CQ6's R2 class is generic in its own text, non-generic once CQ2 is in), minor in CQ1 and CQ6 once stated.

**Z8. Stability conditions for the slow loop: four forms, one picture.** (a) CQ1 Prop. L(a): V = θ̃ᵀG_θ⁻¹θ̃ + cϑ̃ᵀG_ϑ⁻¹ϑ̃, valid for constant or Loewner-**nondecreasing** gains; a Bayesian learner's gains fall as precision grows, so this covers the constant case only in practice. (b) CQ2 L1′(a): V = max(‖θ̃‖, w‖ϑ̃‖), valid for any positive scalar gain path per learner (re-derived: on either active branch D⁺V ≤ −g(1 − √κ)V). (c) CQ6 L′(b): diagonal stability with block-scalar constant gains, giving the same ‖K‖‖D‖ < 1 by AM–GM. (d) CQ6 L′(c): for entrywise nonnegative loops, Hurwitz iff ρ(𝒦) < 1 (M-matrix). The host should cite (b) for time-varying scalar gains, (c)/(d) for constant gains, and the LMI read for matrix gains; (a) is subsumed.

**Z9. The word port: merged row R (CQ1) or literal tangent (CQ4).** CQ1 adds row R's difference-form shift to the living copy's predicted mean and reads every gate mass and literal belief at p⁰. CQ4 carries the shift as a tangent in the fibre of fixed configuration weights and reads port quantities at the base p (the living copy minus the port), which still carries need-chosen sensing. They coincide in one linear-Gaussian configuration (CQ4 K3). Two differences matter. (a) Conditioning source: CQ1's p⁰ removes the experiment route (X) from the gates; CQ4 admits it. p⁰ costs nothing extra and is the stricter source, so the combination "tangent, read at p⁰" dominates both. (b) Both have the route literal → act → world → p⁰/base → later gate (CQ4 S1). CQ1 states its result as an excursion per decision with "everything after it as lived" (Prop. P(c)), which is true; CQ4 claims more (no second literal edge), which is not.

**Z10. One floor.** CQ1: Σ^fl = diag(max(σ²_rep, δ²/12)). CQ5: Σ^fl = diag(δ²/12) + Σ_𝔓. Independent render noise and rounding add in variance; a maximum is not the variance of any noise model. CQ5's additive form is right; minor in CQ1.

**Z11. Agreements checked.** CQ1's (C⊤) and CQ3's (C⊤ₖ) are the same moments per (J, k). CQ1's typed tail scale configurations are CQ3's isotropic sensor and transition classes under class II. CQ1's reset is CQ2's (PCI) at γ ≡ 0. CQ1's scalar widths are CQ2's hierarchy at Σ^pop ∝ I, where one partner identifies only τ² + ς (CQ1 says so; CQ2 H(b)). CQ4's L_d and CQ1's L_σ are one record field. CQ6's (CONV) at K = 1 is CQ2 L2′'s boundary case with S = I. CQ5's Prop. T♯ relies on an open-stretch bound that CQ3's credit form supplies.

---

## 3. CQ1: the join written once with round CP's parts

### 3.1 Strongest form
CP1 with every CP part in place, every serious CP objection logged with a disposition, and six statements no parent wrote: every weight and feature read from p⁰; one estimator for the port and the design weight; the timing act exact from the self slot when no cost is open; Theorem S′ in Hilbert's metric with the diameter cap; one Gaussian floor (for deconvolution); the copying share as a read of how alike people are. The Hilbert-metric theorem is the cleanest in the round, and its conversion constant is the sharp one. It is the reference against which the other five are joined.

### 3.2 Audit (re-derived)
- **Theorem S′.** (a) a coordinatewise positive factor leaves every ratio w′_J/w_J unchanged, so d_H is invariant; a log-factor perturbation of size η moves max and min of the log ratios by ≤ η each, so ≤ 2η. (b) Birkhoff: d_H(w′Π, wΠ) ≤ tanh(Δ/4)d_H(w′, w), and the image of the cone has diameter Δ̄. (d) With ē_s geometric and a uniformly bounded moment of order p, P(r_s > ρ̄^{−s/2}) is summable, so r_sρ̄^s is eventually ≤ ρ̄^{s/2} and the open-tick terms are summable. (e) TV ≤ tanh(d_H/4): maximising Σq_J(r_J − 1)⁺ over m ≤ r ≤ M = me^{d}, Σq_Jr_J = 1 gives (√E − 1)/(√E + 1) at m = E^{−½}. Correct and sharp.
- **(DW₁).** Acceptance of a fresh (PT′) proposal has mean E_hab e^{−X(u)} = Z; Ê has mean e^{X(u)}; independent, so E r̂ = Z e^{X(u)} = π_hab/π. Correct.
- **Prop. L(a).** V̇ = −2‖θ̃‖² − 2c‖ϑ̃‖² + 2θ̃ᵀ(K + cDᵀ)ϑ̃ for constant gains; negative definite iff ‖K‖‖D‖ < 1 at c = ‖K‖/‖D‖. Correct as stated, for the gains stated.
- **Prop. M(d).** For a weight with conditional mean equal to the ratio, Var ≥ Var(ratio) = χ²; over n independent decisions (1 + χ²)ⁿ − 1. Correct for that class (other unbiased estimators, self-normalised or with control variates, are outside it; the claim should say "ratio-unbiased").
- **Prop. CB(c).** With the max-member rule, each member is ≥ −γ_i and rises by γ_iα* per open tick: ⌈1/α*⌉. Correct. A censored tick exceeds member i*'s threshold (the cap lies beyond it). Correct.
- **Count.** 2 rules, 2 kinds; 14 apart, 8 folded; arithmetic checked against the table.

### 3.3 Objections and repairs

**S1. IS-9 is exact only at full satiation, not per need (Z1).** Statement 3, Prop. F(c) and §5.9 say "every tick". The reset fires only at c_t = 0. *Repair:* CQ2's (PCI) (the act a functional of the present cost only), or reset whenever the open set loses a member. Either is a case of the act; no rule, no kind.

**S2. Row R is not bounded in every realisation on displays (Z2).** §2.2 and Prop. P(d) bound ‖R‖ ≤ 2L̄D_R with L̄ := max(α^{−B}ℓ̄_k, sup r̂); sup r̂ = ∞ for the Poisson estimator (D1). This is the very claim by which CQ1 answers CCP1's S2 on CP1, and Prop. C's premise (𝒳 bounded) rests on it. *Repair:* Z2's estimator, Ê′ = e^{c̄}Π(1 − (c̄ − X_n)/c̄), N ~ Poisson(c̄), in (DW₁) and as L_σ for displays; then L̄ ≤ max(α^{−B}ℓ̄_k, e^{c̄_max}) and the bound holds pathwise.

**S3. The chart site's temperature is not predictable (Z3).** §2.1 enters the site at a_{c,t}η_χm̂²_t and Prop. X(c) calls a_s "predictable". m̂ reads the current innovation. The site is then an improper score for the chart, and Prop. X(c)'s supermartingale fails (D2). *Repair:* CQ5's site (the log probability of the coarsened observation under p⁰, weight 1, bounded influence from the cap); or, keeping a temperature, read it from the previous tick's innovation, which restores both properness of the tempered score and the Jensen step.

**m1. Prop. L's gains and share (Z7, Z8).** The Lyapunov function needs Loewner-nondecreasing gains, the opposite of a learner's; the slow loop omits s. *Repair:* cite CQ2 L1′(a) for scalar gain paths; write the loop with SKD, the rest point (I − SKD)⁻¹(…), and N4 at an eigenvalue of SKD at 1.

**m2. Theorem S′ shares one coarsening.** The setting has both filters "seeing the same … coarsening"; each p⁰ computes its own cells. *Repair:* state it as CQ3 Prop. 3(e) does (in mean over the dither) or add the cap's Lipschitz dependence on (ȳ, S̄) as a further η_t term.

**m3. The window count carries |Γ|.** Prop. CB(c)'s Σ_i(α*(n − j) + …) is |Γ| times the nominal rate. *Repair:* CQ3's credit counter (Z4).

**m4. Prop. CB(f)'s shift.** "Shifted by about (d − 1)/ϱ̃" is wrong: M_d/M_{d−1} = ϱ + 1/ϱ + O(ϱ⁻³) for every d (integration by parts, M_n = ϱ^{n−1}e^{−ϱ²/2} + (n − 1)M_{n−2}). D4 at the radial 0.005 quantile: d = 8 gives 4.947 exact, 4.899 from ϱ + 1/ϱ, 6.180 from ϱ + (d − 1)/ϱ. *Repair:* CQ3's expansion.

**m5. (N) writes the shared part.** At ϑ_N > 0 (E8), s^N = ϑ_N[∇_θ log Λ(u | 0) − …] moves Θ, which is in his slot, so need would enter her forecast of him (CQ2 §2.4). *Repair:* route (N) to Δ₀ only (CQ2 (N′)).

**m6. The width site.** Θ and Δ̄ enter every likelihood only as a sum (CQ2 §1 folds them), and with two parties a type-II maximum of τ²_Δ sits on the boundary 0 with positive probability, which sets s = 1 (full copying). *Repair:* fold Δ̄ into Θ's prior mean; a proper hyperprior on (τ²_Θ, τ²_Δ) and the posterior median of s rather than the type-II maximiser while parties are few.

**m7. (DW₁) with one proposal is zero most of the time.** Ẑ ∈ {0, 1}, so ρ = 0 on most need-open decisions and the self slot's effective sample size collapses under need. *Repair:* CQ2's average of M fresh acceptances.

**m8. Prop. U per basin.** Rudolf–Schweizer bound the stationary law of a W-contracting kernel; a quasi-stationary law needs a QSD perturbation result (Champagnat–Villemonais's stability), and the tick's commit jumps prevent W₁ contraction of the whole kernel. *Repair:* state (i) for the restricted kernel between commits, with QSD stability cited, and commits as outside-kernel changes.

**m9. One floor (Z10) and the chart copy (Z3).** max(σ²_rep, δ²/12) is not a noise variance; the chart copy is not an exact copy's predictive. *Repair:* CQ5's (FL) and p^χ.

### 3.4 One operation?
Yes. **2 write rules, 2 kinds of state; 8 folded, 14 apart.** The repairs change the act (S1), an estimator (S2) and a site's form (S3); none adds a rule or a kind. Taking CQ5's p^χ removes the chart copy (one learning copy fewer, same kind).

### 3.5 Learned versus set
Learned: every block listed in §10, the widths, α^{(i)}, λ. Set and acting on what she learns: ρ̄ (bias against variance; CQ2's v̄ replaces it), β_χ, π₀. Innate: Δ₀. Borrowed: θ^pop, the widths' priors. Structural and argued: the grammar, the reset, the max-member rule. One structural choice is not a noise model (m9). Complete otherwise.

---

## 4. CQ2: the self slot made exact

### 4.1 Strongest form
CP5's party slot with four exact changes: an act that is a stateless function of the present cost (IS-9 per need, re-derived); a design weight whose window a predictable variance budget cuts, with a supermartingale proof of E ρ̂² ≤ W_max e^{v̄} and Wagner's estimator making the flip-path ratio exact; a hierarchy whose between-person covariance is borrowed, so the share is a learned shrinkage; and a slow-loop condition proved for any scalar gain path. It also finds two defects in the host (the per-need lag; (N) writing the shared part). It is the most careful design in the round on what is exact and what is not.

### 4.2 Audit (re-derived)
- **M2′.** (PT′) reads γ_t only; (PCI)'s start reads ĉ_t; nothing crosses ticks. At γ ≡ 0, ĉ = 0, V = 0, β = α^self. Correct, provided ĉ's term v_t (inherited from CP1's (RACE), never defined there) is gated (m3).
- **Act estimator.** E Ẑ = Z (thinning); E[Ê | u] = e^{X(u)}; E[Ê² | u] = exp(2X + E X²/C) ≤ e^{2X + c̄²/C}; Z·E_π e^{2X} = E_hab e^{X} ≤ e^{c̄}; so E r̂² ≤ e^{2c̄} at C = c̄. Correct.
- **Flips.** E_β[(dP^α/dP^β)²] = exp∫Σ(α − β)²/β for deterministic intensities; (1 − e^{−x})²e^{x} = 4 sinh²(x/2). For state-dependent intensities the exponential-martingale argument gives the same expression as an upper bound under the box. Correct as a bound.
- **M3′(c).** Fixed start: Y_k a supermartingale because E[r̂²_k | F_{k−}] ≤ e^{m_k} with m_k predictable; on A_t, Π r̂² ≤ Y_te^{v̄}; union over ≤ W_max starts. Correct.
- **L1′(a).** First branch: D⁺‖θ̃‖ ≤ g_Θ(‖SK‖‖ϑ̃‖ − ‖θ̃‖) ≤ g_Θ(√κ − 1)V since ‖ϑ̃‖ ≤ V/w; second branch symmetric. Correct. **(b)** each lag (sI + G)⁻¹G is normal with eigenvalues g/(iω + g), so its H∞ norm is 1. Correct.
- **L2′(a).** ‖SK‖ ≤ ‖S‖‖K‖ and ‖S‖ = τ²/(τ² + ςλ_min(Σ^pop)). Correct.
- **Prop. H(a).** Fisher matrix ½Σ_i(1, λ_i)ᵀ(1, λ_i)/v_i², nonsingular iff the λ_i are not all equal. Correct as algebra; see S1 for what it identifies.

### 4.3 Objections and repairs

**S1. The share is identified against a coordinate choice nobody argued.** Prop. H(a) identifies (τ², ς) from one partner because Θ's prior is τ²I and Δ's is ςΣ^pop: a deviation of his manner along low-variance directions of Σ^pop is attributed to Θ (adopted), along high-variance directions to Δ_c (his own). The identity covariance is isotropy in natural-parameter coordinates of each group's exponential family, which depends on the parametrisation (sufficient statistics scaled, features φ rescaled) and is argued nowhere (§9 lists "weak log-normal hyperpriors" as structural, not the shape). Under Θ ~ 𝒩(Θ^pop, τ²Σ^pop), or with an unknown shape, (EB) is a function of τ² + ς only, exactly H(b)'s unidentified case. So "learned from one partner" means "learned given a hand-chosen shape", and L2′(a)'s "the learned share makes the dyad strictly contracting wherever people differ" inherits the same dependence. *Repair:* borrow the shape too. Population material in which people are seen in several pairings gives two covariances: between persons (Σ^pop, how people differ in manner across partners) and between pairs or communities (Σ^pair, how a shared way of acting varies across pairs). Put Θ ~ 𝒩(Θ^pop, τ²Σ^pair). Identification from one partner then holds iff Σ^pair and Σ^pop are not proportional (a checkable B4 condition), the share S = τ²Σ^pair(τ²Σ^pair + ςΣ^pop)⁻¹ is coordinate-free, and the isotropic choice survives only as the row "Σ^pair unknown, taken as the Fisher metric's identity at Θ^pop", stated as structural and argued.

**m1. (BUD) multiplies the factors' second moments.** E[(r̂^u r̂^τ L)²] ≤ e^{m_s} needs the three factors to be drawn in sequence with each estimator's tape independent given the tick's history (tower within the tick). *Repair:* state the order (act, flips over the tick, speech) and apply the tower step per factor.

**m2. M3′(b) with a budget-chosen window.** The exactness is proved for a fixed start τ. With W_t chosen by the m_s (which depend on the path), E_𝔻[ρ̂_tg] = Σ_τE_{𝔻^τ}[g; W_t = t − τ]: a mixture of designs whose mixing weights depend on how needy each path is. *Repair:* say so; the mixture's departure from any single need-free-after-τ design is within M3′(d)'s leak bound, since every component agrees with 𝔻⁰ beyond lag W_max.

**m3. The start's v_t.** ĉ_t = Σγq̂ + v_t (CP1's (RACE)); M2′(a) needs v_t ≡ 0 at γ ≡ 0. *Repair:* define v_t and gate it, or drop it.

**m4. Unbounded per-path weight.** Second moments are bounded, but a single lift can carry an arbitrarily large weight. *Repair:* Z2's bounded estimator; (BUD)'s 2c̄ term already covers it.

**m5. Ĉ_{g,a} in (EB).** The lifted statistic's posterior covariance depends on the widths through the hierarchy; (EB) as written treats it as fixed. *Repair:* evaluate Ĉ at the previous epoch's widths (a predictable plug-in), booked in A1.

### 4.4 One operation?
Yes. **2 write rules, 2 kinds; 8 folded, 14 apart** (CP1's 13 plus L1′'s condition, as CQ2 counts). S1's repair borrows one more population covariance (a declaration under the source clause, U1); no rule, no kind.

### 4.5 Learned versus set
Learned: Θ, Δ_{a≠0}, τ², ς, production maps, stages. Set: v̄, W_max (hyperparameters of learning, stated with what they trade); M, C_s (variance only). Borrowed: Θ^pop, Σ^pop. Innate: Δ₀'s prior. **Unargued structural choice:** the identity shape of Θ's prior (S1). Otherwise complete.

---

## 5. CQ3: censored multi-process conditioning

### 5.1 Strongest form
One condition step for every exact copy: censoring on a self-chosen predictable cell, conditioned exactly under a Harrison–Stevens family whose classes (sensor or transition, isotropic or directional, i.i.d. or bursty) are born and removed by priced commits. The level becomes a credit counter, which turns every guarantee into an identity in credit units, independent of the step path: tighter than the CP critics' repair and with no indicator a guarantee reads ever unobserved. It corrects CP2's (and CQ1's) ŝ expansion, gives the product-kernel diameter, joins latency classes to the timing race exactly, and states honestly what is not bounded (the open share).

### 5.2 Audit (re-derived)
- **Prop. 2.** (a) u falls only when u > 0, by 1 − α*; rises only when u < 1/γ_t. (b) open iff u ≤ 0 for every member; ⌈(1 − α*)/α*⌉. (c) telescoping in credit units. (f) the one-exceedance-per-cycle adversary. All correct.
- **ŝ.** M_d/M_{d−1} = ϱ + 1/ϱ + O(ϱ⁻³) (§3.3 m4 above); D4 confirms within 1 % at the radial 0.005 quantile for d = 1, 3, 8.
- **Prop. 3(b).** Additivity of the projective diameter for a tensor product. Correct; class II rows are rank one, so their image is a point.
- **(CL).** By Sherman–Morrison eᵀR_k⁻¹e = λ·eᵀR⁻¹e: the class scales precision along e by λ. Correct.
- **§4(ii).** P(D > s + H | D > s) = Σ_kP(k | D > s)S_k(s + H)/S_k(s). Correct.

### 5.3 Objections and repairs

**S1. The four doors are not all the doors.** Prop. 4(h) and §9.3 item 4 claim a complete account: "a lasting mark of one moment is exactly the sum of what passes the four doors". But on the live tick, rule 1's generalised-Bayes step also writes every block from the learning copies' sites on raw o_t at weight m̂: the class blocks (§3.2 says so), the transition and observation laws, person copies, the party law's lift sites, the chart's site. Each takes one bounded step and keeps it, because a block's posterior mean does not forget a datum except by dilution (≈ 1/n) or by one-sided relaxation. Door 3 covers replay of the stored entry, not the live write. *Repair:* add **Door 5, the live block write**: per block, one moment moves its mean by at most the site's influence bound (sup m̂·‖score‖ times the gain h q_b Ī_b⁻¹), decaying only as later data dilute it or as relaxation acts; Prop. 5's ceiling then reads "max(transition-class excess, Door 5's per-block bound)". The theory-table row (can one moment found a lasting expectation?) then has a second, smaller route that does not need a committed class.

**m1. Prop. 7's invariance.** The joint law of consecutive coarse observations is O(d)-invariant in the whitened chart only for one centred configuration; p⁰'s predictive is a mixture over J with distinct ŷ_J and S_J, which is not spherically symmetric. *Repair:* state Prop. 7 per configuration (or for the class-II-collapsed centred predictive) and call the sign cell the reference approximation elsewhere.

**m2. "Heavy-tailed" latencies.** A finite hyperexponential mixture has an exponential tail beyond its slowest class; Feldmann–Whitt fit power laws over a range. *Repair:* say "heavy-tailed over the range of committed classes"; beyond it, the censoring of §4 carries what the classes do not.

**m3. TV constant.** (2/log 3)tanh(d_H/4) is valid but loose; tanh(d_H/4) is sharp (Z5).

**m4. "Exact Bayes on the partial likelihood."** Conditioning on (y, cell, ring) while ignoring the design factor is a valid stepwise update (sense (a)) and its score is a martingale, but the result is a pseudo-posterior, not a posterior of any joint model. *Repair:* wording.

### 5.4 One operation?
Yes. **2 rules, 2 kinds; 8 folded, 13 apart (14 with the long-run intake booking).** Door 5 restates a proposition.

### 5.5 Learned versus set
Learned: γ_t (through ϖ), u, T_g, λ^o_k, λ^w_k, e_k, θ^G, the class set, latency classes. Set: α*, Γ, δ̄, K, the commit prices, class II as the starting row (argued). Complete.

---

## 6. CQ4: the literal tangent

### 6.1 Strongest form
The content of what is said is never merged into belief. It is carried as a first-order tangent of the living belief, injected in difference form at each recall, propagated by the derivative of the evidential filter (the Kalman sensitivity equations), and read to first order by every living read, while every gate, literal belief, site and law reads the base only. Because the tangent is linear in each injection weight, one ratio per production draw removes need on the literal route of that draw; the second-order site with once-per-draw weights makes the interpretation strength learnable without the L² bias; the causal map separates what one life identifies (total excursion effects, by her own known production law) from what needs a model or a mask arm. The structural move (a derivative of belief used as state, so that importance weights stay linear over a life) is the most original of the round.

### 6.2 Audit (re-derived)
- **(INJ).** The mixture (1 − ω)𝔐[p] + ω𝔐[p^lit] has covariance (1 − ω)C + ωC^lit + ω(1 − ω)ΔVΔVᵀ; its ω-derivative at 0 is ΔC + ΔVΔVᵀ. Correct.
- **(PROP).** dP⁺ = (I − KH)dP(I − KH)ᵀ is the Riccati update's derivative. Correct (the censored tick's v_J term and its derivative are omitted; A1).
- **Prop. Q.** A monomial depending on draw d twice is one function of d; E_P̃[L·h] = E_P[h]. Correct; the naive L² is wrong (K2).
- **(E) as an excursion.** For any function F of d's draw and everything after it, E[L_d F | H] = E^{d←P}[F | H], since every later kernel given d is the same under both laws. Correct.

### 6.3 Objections and repairs

**S1. Theorem E's route list is incomplete.** The theorem's derivation says p's path depends on d "only through (W) and (X)", and the statement concludes "no (Λ) route passes through a second literal edge". But at the reference row (Hab-τ) and through Q^liv, her act reads τ, so a literal injection changes her act, her act changes the world, the world changes the base, and the base sets a later signal's gate mass and literal belief. Prop. I′ lists exactly these routes (I→W, W→I). Since the act's law is nonlinear in τ, τ_t is not of the form Σ_dL_dΨ_d with Ψ_d free of L_d: a later term carries the earlier draw's ratio inside a nonlinearity, uncorrected. D5 (two binary draws as in K1; the act a logistic of 3τ₁; the second gate read on the base after the world's reply): the second literal term, weighted exactly as Theorem E prescribes, has mean −0.10723; with the first draw need-free on its literal route, −0.08476. K1 and K1b do not test this route (in K1 the world's reply depends on the emission, not on τ). *Repair, three options, all in the design's grammar:* (a) state Theorem E as what (E) proves, an excursion per draw with everything after it as lived, and add the route (ΛW) to the list as carried unweighted, like every act; (b) bound the (ΛW) residual by Lip(π | τ)·λ·D_R·Σ_σg·TV(P, P̃) per tick through the world's Lipschitz response (Prop. B's form); (c) if exactness on every literal route is wanted, take (Hab-0) and let Q read the base, at the price that interpretation then moves no act directly (only valence, arousal and forecasts). (a) with (b) keeps the core.

**S2. Prop. B's per-path bound needs a bounded ratio.** ‖τ_t‖ ≤ c_Φλ_maxL̄n_ΣD_R/(1 − ρ̄) with L̄ = sup L; for acts and displays L_d = r̂ (Poisson estimator), unbounded (D1). The headline "bounded over a life; summable recall no longer needed" fails as written. *Repair:* Z2's bounded estimator (L_d ≤ e^{c̄} on acts and displays), or state Prop. B in L².

**m1. Flip draws use a plug-in path ratio** (§2.1), so Theorem E is exact on flips only up to that plug-in. *Repair:* CQ2's Wagner estimator.

**m2. Bookkeeping in (E).** Σ_dL_dΨ_{d,t} with Ψ_d summing over signals containing d counts a word (two draws) twice. *Repair:* group by signal, L_σ = Π_{d∈𝔇(σ)}L_d, and apply sequential IS over 𝔇(σ).

**m3. Prop. C(b)'s second moment** uses the true ratio (≤ e^{c̄}); the estimator's is up to e^{2c̄} (CQ2's bound). *Repair:* quote the estimator's.

**m4. Port reads at the base, not at p⁰ (Z9).** The base carries need-chosen sensing, so the (X) route reaches the gates; CQ1 reads them at p⁰ at no cost. *Repair:* the tangent with port reads at p⁰.

**m5. The covariance tangent can make P + δP indefinite** for large ω; every read is affine in τ, so nothing breaks, but any read that needs a covariance (a D₂ at second order, a gain) must not be given P + δP. *Repair:* list those reads as base-only.

### 6.4 One operation?
Yes. **2 rules, 2 kinds; 8 folded, 13 apart** (CP4's summable-recall condition removed). τ is a component of the living copy. Repairs restate a theorem and change an estimator.

### 6.5 Learned versus set
Learned: λ (tied over R and S), λ^A. Structural and argued: the tangent, base-only reads, the fixed-weight fibre, the tie, [0, 1]. Row constants κ_n, q. Complete.

---

## 7. CQ5: the chart identified under the real predictive

### 7.1 Strongest form
The chart's site becomes the exact log probability of the same coarsened observation the exact copies condition on, under the need-free exact copy's real predictive, so it is proper and its influence is bounded by the cap rather than by a weight. Identification no longer assumes equal covariances: pairs of histories that differ only in her last draw supply exactly equal covariances by an ordering clause (route U); a Wiener–Tauberian argument identifies the anchored block with no configuration path (route W); and the history-dependence of covariances, the premise CCP1 found broken, becomes a source of identification through the span of natural parameters (route N). Clause P, by weak exogeneity, anchors her voice. It finds the impropriety of the host's weighted site. Mathematically the boldest rebuild of the round.

### 7.2 Audit (re-derived)
- **Impropriety.** E_P[w(o)(−log p(o))] is minimised over densities by p ∝ wP (Gibbs). Correct.
- **Lemma U.** P^{χ−}_{J,t} is built from the posterior at t − 1, which u_{t−1} does not reach (drawn after conditioning at t − 1); (O) keeps it out of every covariance read at t. Correct per configuration.
- **Lemma W♯.** (g_s ∗ f̌)(δ) = Σ_Kc_K(s)e^{i⟨k_K, δ⟩}; exponentials are eigenfunctions of convolution with f̌ at eigenvalue f̂ ≠ 0; r bounded with r ∗ f̌ = 0 and f̂ nowhere zero gives r = 0 (Wiener); a finite exponential sum of constant modulus has one term (the extreme frequency pair is unique, so its cross coefficient must vanish; induct). Correct. The sufficient condition |f̂| ≥ (2w₁ − 1)e^{−½ξᵀS₁ξ} for S₁ Loewner-least: correct.
- **Lemma N.** Spanning differences of natural parameters make every h_i and h_ih_j quadratic in z; a nonzero quadratic part of h_i makes h_i² quartic. Correct (it needs the w-side differences to span as well, which "by symmetry" supplies).
- **Prop. C.** The running plug-in ratio with a predictable numerator is a mean-one martingale under the truth; Ville. Correct for the predictive it assumes (S1).

### 7.3 Objections and repairs

**S1. The confidence sequence's predictive is not the one computed.** Prop. C needs P_{φ,θ,s}(κ_s) to be the (φ, θ)-model's own predictive: the filter run over the whole past in chart φ with blocks θ. The site (CH♯) and §2.8's learner evaluate g_φ(o_t) against ẑ_{J,t}, S_{J,t} from p^χ run in the current chart φ̄ (with gradients truncated at window boundaries), which is a one-step plug-in, not the φ-model's predictive. §2.5 then computes 𝒞_t by "running sums of prequential log scores for |𝒩_t| net points", but net points that enter at a later window have no past sums unless their filters are rerun from enrolment, which retention may forbid. So the stated time-uniform coverage is a property of a computation the design does not specify. *Repair:* keep a finite family of candidate charts as fast copies of p⁰'s kind run in parallel from their entry time (shown beside the count, as p^χ is); a candidate entering at time s carries its running sum from s, and the universal-inference martingale from s onward still covers the truth after s; split β across entry epochs (β_e summing to β). The φ̄-plug-in remains the learner's site (A1), and coverage is claimed only for the parallel family.

**m1. Lemma U's caps.** "Every gate and cap at t are equal" overstates: the cap's centre ȳ_t contains the tape term (the mixture mean), and its radius is equal only when B_{J,1} is configuration-free. Identification uses densities, so the conclusion stands. *Repair:* state the lemma for the per-configuration predictive densities only.

**m2. Route U needs condition (i).** It compares predictives per configuration, so J must be identified; the text implies only route N uses (i). *Repair:* say so; route W is the one free of (i).

**m3. Prop. T♯ on open ticks.** It cites the all-members rule's stretch bound; with CQ3's credit form the stretch is bounded but the open share can reach 1 − α* (CQ3 Prop. 2(f)), so the chart's pull on open ticks is bounded per tick, not in share. *Repair:* add the open share as a read beside T♯.

**m4. Combining routes.** The mixed statement (U or W on the anchored block, N on the rest) is booked as a condition, honestly. It should also be listed among U1's narrowed items, since it decides whether his face coordinates outside her command span are identified at all. Minor.

### 7.4 One operation?
Yes. **2 rules, 2 kinds; 8 folded (9, 10, 11 as listed).** S1's repair adds fast copies of an existing kind, shown beside the count.

### 7.5 Learned versus set
Learned: φ, η_χ, structure by rule 2. Set: β, net size, σ_φ. Structural and argued: (O), Clause P, (FL). Complete.

---

## 8. CQ6: slow scales completed, the loop pencil

### 8.1 Strongest form
One averaging projection whose Jacobian factors through a pencil (restoring information F against feedback C), so that every slow direction is classified from one equation, CP6's missing kind falls out as a cycle of learners at unit loop gain, and the condensation of the site graph places each singularity in one strongly connected component. The Fredholm split (settled against secular) is a real finding: at unit gain the pair's convention diffuses only if nothing pushes along the left null vector, otherwise it ramps to the clip. (CONV) gives the convention's diffusion at the harmonic rate of the two learners. The stability conditions are correct and gain-free, and the upgrade's mark gets three metrics that can see it.

### 8.2 Audit (re-derived)
- **(LP).** ∂_aḡ_b = −F_bδ_ab + C_ba; J̄ = hqĪ⁻¹(C − F); J̄v = 0 ⇔ Cv = Fv. Correct.
- **C_bb = F_b** for self-drawn data: differentiate E_θ[s_θ] = 0. Correct.
- **(CONV).** r = (K, 1), ℓ = (1/(Kg₁), 1/g₂); ℓᵀr = (g₁ + g₂)/(g₁g₂); ℓᵀĜ = (1/K, 1); D_conv = g₁²g₂²(σ₁² + K²σ₂²)/(K²(g₁ + g₂)²); ċ = g₁g₂(b₁ + Kb₂)/(K(g₁ + g₂)). Correct.
- **L′(a)** V = xᵀĜ⁻¹x; **(b)** [[p₁I, −M], [−Mᵀ, p₂I]] ≻ 0 iff ‖M‖² < p₁p₂, minimised to ‖K‖‖D‖ < 1; **(c)** M-matrices are diagonally stable. Correct (constant gains).

### 8.3 Objections and repairs

**S1. The classification is not exhaustive: it misses the imaginary axis.** §3.1 classifies by Re eig < 0, Re eig > 0, and J̄v = 0. A slow Jacobian can have eigenvalues ±iω with ω ≠ 0 and an empty kernel: a neutral rotation of the pair's conventions, neither contracting nor diffusing along a line. It needs no third party: in the two-cycle with matrix K, D, eig(𝒦) = ±√eig(KD), and if KD has an eigenvalue (1 + iω)², then 𝒦 − I has eigenvalues ±iω. D3 (K = I, KD a rotation-scaling with eigenvalue (1 + 0.5i)², unit gains): eigenvalues −2 ± 0.5i and ±0.5i, det J = 1.06 ≠ 0. And whether the direction is neutral depends on the gains: with gains (1, 1, 3, 3) the same pencil gives real parts −0.041 and −3.96. So for this case the class is a property of Ĝ(𝒦 − I), not of the pencil (F, C) alone, unlike the kernel classes. The exhaustiveness proof covers only det(C − F) = 0. *Repair:* classify by the spectrum of each SCC's diagonal block of Ĝ(𝒦 − I), add the class **R∘, oscillatory neutral** (a conjugate pair on the imaginary axis; the convention rotates at frequency ω; on the center manifold the higher-order terms decide whether it settles into a cycle), mark it gain-dependent, and keep the kernel classes as the gain-free part of the theorem. The settled/secular split then applies to R and the averaging of a rotating convention (its phase diffuses) to R∘.

**m1. Prop. N(b): need and clocks.** With exact need-removing weights, the expected weighted score is need-free as a function of θ, so its Jacobian F is need-free too. Need changes clocks only through unweighted sites (where correct specification makes weights unnecessary), through the clip or window remainders (CQ1, CQ2), and through the weights' variance. *Repair:* restate (b) with that scope.

**m2. Per basin and (H).** Rudolf–Schweizer bound stationary laws; a QSD needs a QSD perturbation result (Champagnat–Villemonais's stability). (H) puts a W₁ distance d_f inside a pathwise sum; it holds in expectation under the optimal coupling per tick. *Repair:* both said explicitly.

**m3. TV constant.** As in Z5.

**m4. The share in her row (Z7).** The two-cycle's gain is SKD; with CQ2's hierarchy, R2 directions are not generic. *Repair:* write 𝒦's her-row block as SK and carry CQ2's L2′(a) as a corollary.

**m5. "Carried by one SCC."** The null vector's support includes the SCCs downstream of the singular one (a block-triangular solve); the singularity lies in one SCC. *Repair:* wording.

### 8.4 One operation?
Yes. **2 rules, 2 kinds; 8 folded, 13 apart.** Every output is a read; the class added by S1 is a read.

### 8.5 Learned versus set
Nothing learned of its own. ε_cut, T_obs, the basin committor level, the metrics (structural, argued); 𝕎 both reported; ι_off and r at the operator's. Complete.

---

## 9. Picks, joins, unity, the strongest operation

### 9.1 Most original and boldest
- **Most original: CQ4.** Holding what was said as a derivative of belief, propagated by the sensitivity equations and read only by affine reads, so that a need correction stays linear over a whole life, is a new structural use of a tangent-linear model. The once-per-draw second-order site and the separable-effect mask arm follow from it. S1 narrows its theorem; it does not remove the idea.
- **Boldest: CQ5.** It throws out the host's weighted site as improper, replaces an assumed premise by three identification routes on the predictive the join actually uses (one of them a harmonic-analysis argument with no configuration path at all), and anchors her voice by weak exogeneity, closing CCP3's voice objection at every K4 reading.

### 9.2 Joins and special cases
- **CQ1 is the host,** and each other design supersedes one section of it: CQ2 supersedes §2.8–2.9 (the reset is (PCI) at γ ≡ 0; CQ1's scalar widths are CQ2's hierarchy at Σ^pop ∝ I; CQ1's 𝒟-clip weight is replaced by (BDW)); CQ3 supersedes §2.4 (the max-member rule is CQ3's reported row (e); CQ1's tail scale configurations are CQ3's isotropic class-II classes); CQ4 supersedes §2.2's row R (CQ1's merged row R equals CQ4's tangent in one linear-Gaussian configuration, K3; read port quantities at p⁰ as CQ1 does); CQ5 supersedes §2.1 and Prop. X (the chart copy and the m̂² site go; p^χ = p⁰); CQ6 supersedes §4.1 and Prop. U and Prop. L (CQ1's N1–N4 are CQ6's U1, U2f/d, R1, R2).
- **Plug-in consistency.** CQ2–CQ6 plug into CQ1 consistently with three changes in the host: the act becomes (PCI) (Z1); the estimator becomes bounded (Z2); the chart site becomes CQ5's (Z3). Three seams must be settled once: the conditioning source of port reads (p⁰, Z9), the floor (CQ5's additive form, Z10), and S in the loop (Z7).
- **CQ3 and CQ5** compose: chart, then credit and cells in chart coordinates; isotropic classes stay out of the gauge (both say so). CQ5's T♯ needs CQ3's stretch bound.
- **CQ2 and CQ6** are one slow loop seen twice: CQ2's L1′–L2′ is CQ6's two-cycle with S in her row; CQ6's settled/secular split refines CQ2's "neutral or multistable" boundary.
- **CQ2 and CQ4** share L_d (one estimator, bounded by Z2); CQ2's Wagner estimator repairs CQ4 m1.
- **CQ4 and CQ6:** the tangent's accumulation on non-contracting directions (CQ4 Prop. B) is a CQ6 read.

### 9.3 Unity: the count with each design in the join

| Design in the join | Write rules | Kinds of state | Exceptions |
|---|---|---|---|
| CQ1 | 2 | 2 | 8 folded; 14 apart (16 with two read conditions) |
| CQ2 | 2 | 2 | 8 folded; 14 apart (L1′'s condition apart) |
| CQ3 | 2 | 2 | 8 folded; 13 apart (14 with the intake booking) |
| CQ4 | 2 | 2 | 8 folded; 13 apart (summable recall removed) |
| CQ5 | 2 | 2 | 8 folded; 9–11 as counted |
| CQ6 | 2 | 2 | 8 folded; 13 apart |
| all six together, with the repairs here | 2 | 2 | 8 folded; 14 apart (CQ1's 14, minus summable recall (CQ4), plus the ordering clause (O) (CQ5)); 15 with L1′'s condition apart |

No repair proposed here adds a rule or a kind: CQ1 S1 changes the act; CQ1 S2 and CQ4 S2 change an estimator; CQ1 S3 changes a site's form; CQ2 S1 borrows one more covariance under the source clause; CQ3 S1, CQ4 S1 and CQ6 S1 restate propositions; CQ5 S1 adds fast copies of p⁰'s kind, shown beside the count as p^χ and p⁰Σ are.

### 9.4 Strongest operation(s)
- **CQ2's present-cost act with the budgeted design weight:** the only form in the round that makes IS-9 exact per need on every tick, with a variance bound proved for any life and an exact flip-path ratio. It closes the host's main exactness gap.
- **CQ3's credit-form censored multi-process step:** every frequency guarantee becomes an identity in one counter, independent of the learned step; classes learned by commit; the cleanest mathematics of the round.
- **CQ5's proper coarsened site with routes U, W, N:** the chart now learns the predictive the join uses, and the broken premise becomes a source.
- **CQ1** remains the host, with Z1–Z3 applied.

---

## 10. Checks (/tmp/claude-0/ccq1/checks.py; output in checks.out; equations only)

| Id | What | Result |
|---|---|---|
| D1 | Unbiased estimators of e^{μ}, μ = E X, X ∈ [0, c̄], c̄ = 2: the Poisson form Π(1 + X/c̄), N ~ Poisson(c̄), against thinning from above e^{c̄}Π(1 − (c̄ − X)/c̄); 200 000 draws | target 2.2255; Poisson mean 2.2171, max 65.8; bounded mean 2.2250, max 7.389 = e^{c̄}; second moments 7.31 and 11.04 |
| D2 | Prior–posterior-ratio factor E_{p*}[(p_φ/p_{φ*})^{a(o)}], p* = N(0, 1), p_φ = N(1, 1), a(o) = 1[p_φ > p*] | 1.383 (> 1; a predictable a gives ≤ 1) |
| D3 | Two-cycle J = [[−I, K], [D, −I]], K = I, KD with eigenvalue (1 + 0.5i)²; then gains (1, 1, 3, 3) | eigenvalues −2 ± 0.5i, ±0.5i, det J = 1.06; with gains: −0.041 ± 0.77i, −3.96 ± 0.77i |
| D4 | E[R \| R ≥ ϱ] for χ_d at the radial 0.005 quantile, against ϱ + 1/ϱ and ϱ + (d − 1)/ϱ | d = 1: 3.104 / 3.163 / 2.807; d = 3: 3.860 / 3.862 / 4.141; d = 8: 4.947 / 4.899 / 6.180 |
| D5 | Two self-produced binary draws (need-free P(1) = 0.3, tilt 0.9, as CQ4's K1); τ₁ = L₁(d₁ − ½); act ~ Bernoulli(logistic(3τ₁)); world = act; second gate 0.2 + 0.6·world read on the base; second term weighted by L₂ | weighted as Theorem E prescribes −0.10723; with d₁ need-free on its literal route −0.08476 |
| D6 | max TV/tanh(d_H/4) over 20 000 random pairs of probability vectors | 1.0000 (the constant 2/log 3 = 1.82 is loose) |

---

## 11. Proposed slots for round CR (a widening round; up to 6; at least half from fields not used so far)

The fields-used list in round CO's brief, with round CO's additions (multiscale averaging and metastability; pragmatics and signalling games; causal representation learning; extreme values and conformal calibration; conversation analysis), is the reference. Four of the six slots start from a field on neither list.

| Slot | Starts from | What it should do |
|---|---|---|
| **CR1** | **new field: port-Hamiltonian systems and dissipativity** (Willems's dissipative systems; van der Schaft's port-Hamiltonian interconnection; passivity theorems) | **The dyad and the join's internal loops as interconnected passive ports.** Replace small-gain reads by storage functions: is each learner (her self slot, her copy of him, the tangent of CQ4) passive from its input to its output in a metric the join already has (Fisher, Hilbert)? Passivity composes under feedback without gain conditions and covers oscillatory neutral directions (CQ6 S1) that small gain cannot. Say whether need's satiable costs can serve as storage functions without becoming a value of his responses (Principle 6), what it would add or replace in the join, and whether it enters at 2 rules and 2 kinds |
| **CR2** | **new field: rough paths and signatures** (Lyons; Chevyrev and Kormilitzin; signature kernels, Király and Oberhauser, Salvi et al.) | **Features of lived streams without a hand-picked tuple.** The party law's features φ = (ξ, ψ, ζ, ω), the store's keys and the slow reads are hand-chosen summaries. Truncated signatures of multichannel streams are universal for continuous functions of paths and invariant to time reparametrisation, which bears on timing. Ask what the join loses by its tuple, whether a signature (or its kernel) can be the lift's feature map and a store key with nothing named, how that interacts with identification (CQ5) and the tape clause, and the cost on the Mac |
| **CR3** | **new field: max-plus algebra and timed event graphs** (Baccelli, Cohen, Olsder and Quadrat; Heidergott, Olsder and van der Woude; stochastic event graphs) | **Timing as max-plus linear dynamics.** The timing race, latencies and the dyad's turn structure as a timed event graph whose cycle time is a max-plus eigenvalue; learned delays; stochastic and heavy-tailed firing times (CQ3's latency classes) through max-plus Lyapunov exponents. What it can say about rhythm, overlap and the joint period that the join's occupancy chains and (PCI) cannot, and the reverse; whether it is a read of the join or a part of it |
| **CR4** | **new field: Bayesian nonparametrics** (Dirichlet and Pitman–Yor processes; the Indian buffet process; sticky HDP-HMMs, Fox et al.) | **Births by prior or by price.** The join creates configurations, classes and splits only by priced e-process commits. Nonparametric priors create them by posterior mass with power-law growth (Pitman–Yor). Compare on paper: what each guarantees (anytime validity against posterior consistency), what each can represent (an unbounded class set, heavy-tailed class counts), whether an e-process over a nonparametric posterior is possible, and what the join would gain or lose |
| **CR5** | CQ1 + CQ2–CQ6 (deepening) | **The join written once with round CQ's parts.** CQ2's (PCI) and (BDW) with the bounded estimator (Z2); CQ3's credit counter and classes with Door 5; CQ4's tangent read at p⁰ with the (ΛW) route stated and bounded; CQ5's site with a parallel candidate family for coverage; CQ6's pencil with the oscillatory class; S in the loop; one floor; the count with every clause apart and folded. Nothing new added |
| **CR6** | CQ2 + CQ6 (deepening) | **The share and the shared drift, coordinate-free.** Θ's prior shape borrowed (between-pair covariance) and the share's identification stated in the Fisher metric; the two-cycle with S, its settled, secular and oscillatory cases; what one partner, guests and the prior pull each do to them; the reads S5 and S6 would need |

If one slot must wait, CR6 can; CR5 should not, because three of this round's serious objections (Z1–Z3) are host changes.

---

## 12. Sources

- **Read this session (repository):** round CQ's 00-brief.md; CQ1–CQ6 in full; problem-core-operation.md; brief.md; problem-internal-state-v2.md and constraints.md §1–3; report.md (summary, Report 92, open questions); round CO's 00-brief.md (fields used); round CP's critic-CCP1.md; CP1 §2.9 and CP3 §§2, 5 and CO6 §2.5 for the definitions of (RACE) and m̂.
- **Standard results used in the re-derivations (prior reading):** Birkhoff's contraction theorem and Hilbert's projective metric (Birkhoff 1957; Bushell 1973; Atar and Zeitouni 1997); the two-point extremal for total variation at fixed projective distance; Sherman–Morrison; integration by parts for truncated χ moments; Gibbs's inequality for weighted log scores; Ville's inequality; Wiener's Tauberian theorem; M-matrices and diagonal stability (Berman and Plemmons); the H∞ small-gain theorem; Poisson estimators and thinning (Beskos, Papaspiliopoulos and Roberts; Wagner); Rudolf and Schweizer 2018 and Champagnat and Villemonais 2016 for (quasi-)stationary perturbation; Engle, Hendry and Richard 1983 on weak exogeneity.
- **Cited as the designs cite them, not re-read this session:** every other source in the six designs' source lists.
