# Critic CCDQ1, round DQ: mathematics and internal consistency, with originality and expressivity

Critic CCDQ1, round DQ (a deepening round, the last at half pace), 2026-12-15. My angle (00-brief.md, Critique):
- **(a) Mathematics and internal consistency:** shapes, well-definedness, claimed derivations and special cases re-derived, stability, and what is learned versus set.
- **(b) Originality against prior work read in the original:** what is new, and expressivity against attention, SSMs, memories and each field's own standard operations.

## Summary table

| Design | Serious | Minor | Fatal |
|---|---|---|---|
| DQ1 one continuous reading on a stratified stationarity atlas | 4 | 8 | no |
| DQ2 depth as width on pooled evidence, one counterfactual for him | 4 | 6 | no |

**Most original: DQ2.**
- Its central idea is new in the record and, as far as I can find, outside it. **Where a living state's own write is buffered is decided by evidence of consequence, and the buffer is only a width, never a gain.** Concretely: the posterior mean under a log-concave analysis-group-Laplace prior whose seminorm Q² = I − σ(L) weighs only the variation her life found inconsequential.
- **Two theorems follow in one line each from Tweedie.** GAIN′: 0 ≺ Dμ ⪯ I in her lived-noise metric. WIDTH: ‖μ(x) − x‖ ≤ Σ_b λ_b‖R^{1/2}QΠ_b‖ at every size. "Faint is not small" then becomes a statement about pooled evidence.
- **Each part has an ancestor:**
  - Pericchi and Smith (1992): posterior moments under a double-exponential prior, the bounded shrinkage of the 1-D WIDTH;
  - Tibshirani and Taylor: the analysis lasso;
  - ARD and spike-and-slab inclusion as evidence-learned relevance;
  - power priors and forgetting.
  None of them puts the dead zone where variation has carried nothing she later read.
- **What breaks:**
  - one regressor moment shared by every consequence block turns missing data into evidence of no consequence (S1);
  - signed shares of quadratic statistics can make the evidence undefined (S2);
  - the closed-loop certificate that replaces c̄ < 1 is not proved (S3);
  - ⊘_F is not DP1's ⊘ shadow, and its baseline is undefined for his inputs (S4).

**Boldest: DQ1.**
- **The claim:** one reading that is continuous in every part and certified complete on a stratified source. That means the faces of the command box, folds of her body map, sheet edges of her habit, and identity components.
- **How:** one construction, the critical values of a stationarity manifold's projection plus multiplier-release loci. Its gain is an exact covariance, bounded by her own making spread ("she reads no finer than she makes"), and admitted per loop against a small-gain budget.
- **Ancestors:**
  - Prop. STRAT is Jongen, Jonker and Twilt's generalised critical points of parametric optimisation (1986; types 2 and 3);
  - the proposal is the multimodal Laplace mixture of Bayesian practice with Hesterberg's defensive component;
  - the gain formula is the standard derivative of a posterior expectation.
- **What is new:** the ramped births, the making-spread floor, and the per-loop admission.
- **What breaks:**
  - the soft split depends on the Monte Carlo design (S1);
  - continuity fails at the generic count-preserving release locus (S2);
  - a hard admission mask cannot deliver an ℓ∞ small-gain certificate (S3);
  - the baseline of Rule FROM silently fixes what `mourn.drains` reaches (S4).

**The two "from him" rules are not one rule, and neither is a special case of the other** (§3). Both are *path methods* of additive cost sharing (Friedman 2004). DQ1's is the diagonal path from the reference mean (Aumann–Shapley). DQ2's is the staircase path that moves only F, holding the rest at their observed values, from a *conditional* mean: the marginal contribution of F added last, which is Frye et al.'s asymmetric Shapley value with F ordered last. They agree exactly when the increment is additively separable between F-typed and other arguments and both baselines coincide. They disagree on interactions, which is exactly where DQ2's own pooled cross moments live (K3).

**Read (binding).**
- Round DQ's 00-brief.md; problem-core-operation.md; /home/user/affect/brief.md (Goal, Long-term goal, Principles 1–10).
- report.md: the summary after round DP and Report 118.
- DQ1 and DQ2 in full.
- Round DP's critic-CCDP1.md, for format and for the objections both designs answer.
- Round DO's 00-brief.md, for the "Fields used so far" list.

**Primary sources checked this session (web search records and abstracts; nothing downloaded):**
- **Jongen, Jonker and Twilt, *Critical sets in parametric optimization*, Math. Programming 34 (1986) 333–353, [doi 10.1007/BF01582234](https://doi.org/10.1007%2fBF01582234).** In generic one-parameter families of constrained problems, the generalised critical points (minima, KKT and Fritz John points) split into five types, with nondegenerate points open and dense. DQ1's 𝔅 contains two of these types: loss of tangential nondegeneracy (folds of π_Q) and loss of strict complementarity (release loci). The other types (failure of LICQ or MFCQ) cannot occur on a box but can occur where nonlinear sheet edges meet. DQ1 must credit it (DQ1 m5). Davydov and Jongen (2001) give normal forms for the same five types.
- **Pericchi and Smith, *Exact and approximate posterior moments for a normal location parameter*, JRSS B 54(3) (1992) 793ff. ([citation record](https://acnpsearch.tweb-dev.unibo.it/singlejournalindex/46435885); its scope as described by later work, e.g. [De Luca, Magnus and Peracchi](https://papers.tinbergen.nl/20015.pdf)).** It gives explicit posterior means and variances under a normal likelihood with double-exponential and Student-t priors, the classical robust-Bayes source. The 1-D content of DQ2's WIDTH (shrinkage bounded by λσ², slope → 1 in the far field) lies in this line. DQ2 should credit it (DQ2 m6).
- **Friedman, *Paths and consistency in additive cost sharing*, IJGT 32(4) (2004) 501–518, [record](https://ideas.repec.org/a/spr/jogath/v32y2004i4p501-518.html).** Additive cost-sharing methods are sums of path methods. Aumann–Shapley, Shapley–Shubik and serial cost are generated by specific paths. This is the frame in which DQ1's and DQ2's rules are two members of one family (§3).
- **Frye, Rowat and Feige, *Asymmetric Shapley values*, NeurIPS 2020, [proceedings](https://papers.nips.cc/paper/2020/hash/0d770c496aa3da6d2c3f2bd19e7b9d6b-Abstract.html).** It relaxes Shapley's symmetry axiom so that a known ordering enters the attribution. DQ2's ⊘_F, "F evaluated last against the observed rest", is that construction with one ordering.
- **Wang, Wiens and Lundberg, *Shapley Flow*, AISTATS 2021, [PMLR 130](https://proceedings.mlr.press/v130/wang21b.html).** It assigns credit to edges of a causal graph, so that direct and indirect flows are separated, as the unique solution of Shapley-type axioms on a DAG. DQ1's carried components z^{(σ)} (path: direct ‖ carried) are a per-tick, flow-through-the-state version of this question. Neither design cites it.

**Prior reading, not re-checked:**
- Tweedie and Efron (2011); Brascamp and Lieb (1976).
- Gelman et al., *Bayesian Data Analysis*, on multimodal Laplace mixture approximations used as importance proposals.
- Hesterberg (1995); Owen and Zhou (2000).
- Goresky and MacPherson; Milnor's endpoint map.
- Kuznetsov on flip and Neimark–Sacker; Guckenheimer, Myers and Sturmfels (1997).
- Sundararajan, Taly and Yan (2017).
- Pearl (2001) on natural direct and indirect effects.
- Ibrahim and Chen (2000) on power priors; Kulhavý and Zarrop (1993) on forgetting.
- Tipping (2001) and MacKay on ARD.
- Carandini and Heeger (2012); Schwartz and Simoncelli (2001); Aubin, *Viability Theory* (1991), for the slots in §5.

**No validation.** I ran no simulation of her, no scripted partner, gate or benchmark. The equation checks are in /tmp/claude-0/CCDQ1/k.py, with output in k.out. Each does one of the following to a fixed function: evaluates closed-form weights, integrates a fixed 1-D density on a grid, evaluates a fixed polynomial, takes eigenvalues of a fixed 2×2 or 3×3 matrix, or finite-differences a 1-D posterior mean.

| Id | What | Result |
|---|---|---|
| K1 | DQ1's ramped weights at a **count-preserving** release: V = (u − c)²/2 on u ≥ 0, so the interior minimum at c > 0 becomes the endpoint minimum for c < 0; a second, fixed component of weight 1 | normalised weight 0.556 at c = +0.001 and **0.000** at c = −0.001 (0.005 at c = −0.1). With the box-truncated mass of the local quadratic: 0.5564 → 0.5560, continuous |
| K2 | DQ1's soft split on two well-separated branches N(±3, 1) of equal mass, component curvature at the resolution unit (ramp s(1) = 0.5), background N(0, sd²) | Σ^in = 1.12, 1.56, 2.69 at ε_q = 0.02, 0.1, 0.3 (sd = 5), against 1.00 for the law; at ε_q = 0.1 the background alone puts 0.74 of cross-branch spread into Σ^in; Σ^in also moves with the background's sd (1.56 vs 1.40) |
| K3 | the two "from him" rules on a cross moment G = (s_F + s_R)·e_F (a regressor partly driven by F, a consequence wholly F), baseline 0 | Aumann–Shapley: driver 0.18, consequence 0.72, both 0.90 = driver + consequence. Counterfactual: driver 0.36, consequence 1.44, both 1.44 (driver + consequence = 1.80). On a separable increment s_F² + s_R e_F both give 0.09 |
| K4 | a quadratic moment split into a signed F share A − B and a rest share B (B the counterfactual's moment), F kept and rest leaking | over 100 ticks, Σ has eigenvalues (−80, 80) with rest fully leaked, (−75.5, 80.5) with 5 % kept; I + gΣ is **indefinite**, so log det(I + gΣ) is undefined |
| K5 | ∂μ/∂h along a consequential direction for DQ2's Q(h) = √((1 − h)e + hc), λ = 2, c = 0.5 | max\|∂μ/∂h\| = 4.8, 4.0 at e = 10⁻², and **20.4**, 7.0 at e = 10⁻⁴ (h = 10⁻³, 10⁻²), against λ = 2 in CROSS's bound; dQ/dh = (c − e)/(2Q) = 2.4–10.2 |
| K6 | ℓ∞ gain of a shrink-only Jacobian at 0: Laplace on v = (1, 1, 1)/√3, λ = 1 | slope along v 0.475; ‖D‖₂ = 1.000, **‖D‖_∞ = 1.175** |
| K7 | block F's evidence while its consequence is missing: Σ grows, C fixed (scalar, g = 1) | 𝔅_F = 2.15, −3.00, −4.56, −5.75 at Σ = 10², 10³, 10⁴, 10⁵: absence reads as evidence of no consequence |

None models her, another party or a situation.

---

## 0. Cross-design facts (re-derived)

- **Hand-coding and switches.**
  - Neither design names a situation, a behaviour or an emotion category in a mechanism. DQ1's "deficit-only display" types a display by the innate body variables, not by a situation. Its "guest" and "not-enrolled component" are an identity nuisance and a Dirichlet-process component, not a situation. DQ2's "mimicry", "contagion" and "a face she sees" appear only in reads and in illustrations marked as such.
  - Neither decides a switch in words. Two structural choices do, silently, fix what a switch row reaches:
    - the baseline of the "from him" rule (DQ1 S4, DQ2 S4);
    - DQ2's shared regressor moment, which makes his absence deepen buffering (DQ2 S1, which bears on `detach`).
    Each repair below turns the choice into a placement coordinate or removes it.
- **One clock, one horizon.** Both adopt DP1's (CLOCK), saturated time link and HOR′ with G_fit and G_det. They state them identically (Δ_eff with live ticks once through r^B), so the seams CCDP1 found in round DP are closed in the join.
- **The buffered equilibrium atlas.** Both run FOLD on the buffered flow with flip and Neimark–Sacker loci.
  - DQ1's C7 is right. For z′ = a − z² the fold is at a = −¼ and the flip at a = ¾ (multiplier −2z = −1 at z = ½). For the delayed logistic map the Jacobian at the fixed point is [[1, −(a − 1)], [1, 0]], with det = a − 1, so Neimark–Sacker is at a = 2 with eigenvalues e^{±iπ/3}.
  - The buffered map is C^∞ (a Gaussian-convolution posterior mean), so FOLD's jets exist.
- **Re-derived correct, shared:**
  - The completeness of path attributions. C8's numbers check: G(1.2, 0.8) = 1.3504, AS shares 0.912 and 0.4384.
  - DQ2's FALL arithmetic. r*² ≈ log(Nq²)/N gives 0.163, 0.030 and the leak floor 0.022. The log BF values are 45.4 at q = 1 and 47.2 at q = 0.1, at N = 10⁴, r = 0.1.
  - Both designs' special-case claims (DP1's witness share; DP2's Pratt share) hold **only at a zero baseline**. Both rules set the baseline at a reference mean (DQ1 m7 folds this in; DQ2 m3).

---

## 1. DQ1: one continuous reading on a stratified stationarity atlas

### 1.1 Strongest form

- **The reading.** 𝓡_v(x) = E_Π[φ_v(β_e)], where Π ∝ p^read·π^ref.
  - p^read is her generator's likelihood with her making spread W_mk added ("she reads no finer than she makes").
  - π^ref marginalises her lived tilts over deficit configurations (no present need enters: Prop. NEED-FREE holds trivially and exactly) and puts identity in the posterior under a Dirichlet-process prior with a not-enrolled component.
- **Branches are soft.** Responsibilities of ramped Laplace components and a defensive background give an exact total-variance split for any partition of unity.
- **One branch geometry.** Branch counts change only on 𝔅, the critical values of each source stratum's stationarity projection plus the release loci. Inner sheets over (z, d) at fixed û certify state and prior branches through profile potentials, whose Hessian is the Schur complement.
- **Gain.** The gain is Cov_Π(φ, score). It is bounded per version through W_mk, and a fourth admission condition compares it with each reader's loop allotment γ_j.
- **One attribution.** Aumann–Shapley shares of every increment, by sector, role and path, with carried state components.
- **Count:** 2/2/4/4/1.

**Re-derived correct:**
- **The ramp exponent.** At a fold birth, V = y³/3 − Δy has its newborn minimum at √Δ with curvature 2√Δ. So M ~ Δ^{−1/4}, s ~ Δ^{3/2}, and ω ~ Δ^{5/4}: value and slope are zero, and k = 3 is the least integer with k/2 − ¼ ≥ 1.
- **At a symmetric pitchfork** (C1's law, V″(0) = 1 − 2o/w), ω ~ Δ^{5/2}. The newborns sit where the dying centre sat, under the same floored covariance, so q_x stays continuous in total variation even though ω̄ jumps (m2).
- **The stratified Laplace mass.** M_j carries ∏μ_i^{−1}, from ∫₀^∞ e^{−μt}dt.
- **The exact split.** Σ^in + Σ^btw = Cov_Π for any soft partition of unity (the law of total variance on (β, j)).
- **Prop. STRAT.** It holds off 𝔅 under the regularity condition. The tangential Hessian JᵀW⁻¹J − Σ_k(W⁻¹(x − F))_k∇²F_k + ∇²U is right. At a fold point of F, ∂_x∇V = −JᵀW⁻¹ loses rank along the kernel direction b, so 𝓜 stays regular iff bᵀ∇²V ≠ 0. DQ1's scalar condition bᵀ∇²Vb ≠ 0 is sufficient.
- **Profile = joint.** A joint minimum is exactly an inner minimum plus a profile minimum, because U_in carries no x and U_out no (z, d).
- **The gain formula.** J_𝓡 = Cov_Π(φ, s_x), differentiating under the integral. C3's 3, 30, 300 are Var(u)/W with branches at ±√0.3, not at ±√0.8.
- **Flip and Neimark–Sacker determinants** (§0).
- **Prop. ATTR(a)** (completeness on C¹ increments); (c) for tr(ŝŝᵀ) at a zero baseline.

**Its strongest fact** is the profile construction. It puts branches from her state, from her deficit configurations and from her habit under the same stationarity argument as branches from her body, x-free and once per draw. DP1's "certified" thereby becomes true of the gen link as a whole, apart from identity inside a component (m3).

### 1.2 Serious

**S1. The soft split, and with it admission, depends on the Monte Carlo design; the background puts cross-branch spread into the gated quantity.**
- **The problem:**
  - r_j = (1 − ε_q)ω̄_jN_j/q_x is built from the *proposal*: ε_q, q_bg and the floored component covariances are hyperparameters of computation. So Σ^in, which ADMIT(1) gates on, changes when a computational constant changes. K2: Σ^in = 1.12, 1.56, 2.69 at ε_q = 0.02, 0.1, 0.3, for a law whose two branches each have variance 1. Changing the background's width alone moves it from 1.56 to 1.40.
  - §3.2 says "the background's internal spread counts as within", and §3.4 says "Σ^btw is never gated on". But the background covers the tails of every branch, so its internal spread contains the distance between branches (K2: 0.74 of Σ^in at ε_q = 0.1). Ambiguity re-enters the gate through the background.
  - The ramp's scale λ_res is the resolution unit, and §2.1's W_mk caps a minimum's curvature at about that same unit (JᵀW_mk⁻¹J ≈ Σ_u⁻¹). So s(λ_min/λ_res) ≈ s(1) = 0.5 is active over the whole operating range, not only near births. Example: a broad branch at curvature 0.3 and a sharp one at 3, with equal posterior mass, get ω̄ in the ratio 0.09 : 1. Its responsibilities then pass to the background, and into Σ^in.
  - §16 classifies ε_q as "a hyperparameter of computation", yet it changes what is admitted, hence what she learns.
- **Repair (keeps the core):** separate the partition of unity from the proposal.
  - The split uses law-level responsibilities r_j ∝ w_jN_j. The N_j are the stratified Laplace Gaussians; w_j is the box-truncated Laplace mass (S2) times a ramp at a scale λ_ramp ≪ the curvature W_mk allows (a structural constant argued as "only at births"). There is no background in the split.
  - The background stays in the proposal only, where it bounds the importance weights.
  - Where Σ_j w_j → 0 (cusp points; m2), the split falls back to one law-level component: the moment-matched Gaussian of Π.
  - Then Σ^in and Σ^btw are properties of Π_v and of structural constants, and ε_q is truly computational. Prop. CONT(c) survives as written.

**S2. Prop. CONT fails at the generic, count-preserving release locus.**
- **The problem:**
  - A release locus has two kinds of crossing.
    - **(B), the one DQ1 treats (C4):** a new constrained minimum is born on a face as its multiplier rises from zero. Its mass M ~ 1/μ diverges, and the multiplier ramp kills it.
    - **(A), the generic one:** an existing interior minimum (nondegenerate, H ≻ 0) reaches a face and continues *as* the face minimum. The count is unchanged.
  - Under DQ1's rule, (A) seeds the interior component with full weight M·s(λ_min) up to the face. Past it, the face component starts at weight (1/μ)·s(μℓ) ~ μ² → 0. The weight jumps from finite to zero. K1: normalised weight 0.556 at c = +0.001 and 0.000 at c = −0.001.
  - The multiplier ramp, meant to smooth (B), *creates* the jump in (A). Release loci of type (A) are codimension one and crossed generically (a minimum drifting into a limit of her command box).
- **Repair:**
  - Track one component per branch across strata. Its weight is the **box-truncated Gaussian mass of its local quadratic model**, ∫_{box} exp(−V(β̂) − ½(β − β̂)ᵀH(β − β̂)). This is continuous through (A) (K1: 0.5564 → 0.5560) and reduces to the stratified Laplace mass away from faces.
  - Apply the multiplier ramp only at births of type (B). (B) is distinguished from (A) by the sign of the normal curvature of the interior stationary point that reaches the face: a minimum in (A), a saddle or maximum in (B).
  - Prop. CONT(b) then holds as stated.

**S3. ADMIT(4) does not deliver the ℓ∞ small-gain certificate it is introduced for.**
- **The problem:**
  - §12 says that "around every loop the reading's factor on reader j is at most γ_j on admitted frames, by ADMIT(4), so DO1's ℓ∞ product holds with the margin m_SG by construction". There are two gaps.
  - **(i) A hard mask is a jump.** The map the loop sees is x ↦ (a(x) ? 𝓡(x) : gap). At the admission boundary, where ‖w_jᵀJ_𝓡‖ = γ_j, the reader's input switches from 𝓡 to whatever (STEP) does with a gap. That is a discontinuity, whose incremental (Lipschitz) gain is unbounded. Small-gain theorems need incremental gains, so bounding the slope on each side does not bound the loop.
  - **(ii) Exact against estimated.** ADMIT(4) bounds the gain of the exact read (Cov_Π(φ, score), estimated from the nodes). The loop runs on the estimate 𝓡̂. Its derivative also carries the motion of the nodes (affine maps β̂_j(x), H_j(x)) and of the self-normalised proposal. Prop. CONT(d) gives 𝓡̂ local Lipschitz continuity with no bound.
- **Repair:**
  - Make admission soft on this condition: a reader input a_j(x)·w_jᵀ𝓡̂ + (1 − a_j(x))·h_j, with h_j the held value (STEP) uses for a gap and a_j a smooth function of the gain margin. Or use a slope-limiting projection of w_jᵀ𝓡̂. Count the gradient of a_j in the budget.
  - Bound the estimator's pathwise derivative (differentiate 𝓡̂ through its nodes). Budget the difference from Cov_Π by ε_rem, which admission already reads.
  - The certificate then holds "by construction" in the sense claimed. FR′ is unaffected: a_j is a fixed function of x per version.

**S4. Rule FROM's baseline silently fixes what `mourn.drains`, `detach` and erasing reach.**
- **The problem:**
  - AS shares are taken from ā, "the reference-law mean of the arguments". Every F-share then measures his inputs' *deviation from a reference*, and G_t(ā) goes to "structure".
  - Under ϑ_N's "lived" cell the reference law contains him. A partner whose signals sit at his own mean contributes **zero** F-share forever. His mean contribution to every lasting quantity (marks, sites, statistics, the depth form) is "structure" and no row ever reaches it. Under "box" or "ν⁰" it is his.
  - So which part of "what she learned from him" a `mourn.drains` row can drain is decided by a structural choice, not written as a coordinate. This is the class CCDP2 S3 raised against DP2's Pratt shares.
  - Two smaller symptoms: Prop. ATTR(b)'s "witness share is a cell" holds only when ā_F = 0; and ā for his sector needs a reference law over *his* inputs, which ν_ref (a law of her state) does not supply.
- **Repair:**
  - Write the baseline as a placement coordinate beside ϑ_N and `mourn.drains`, none chosen: **B-ref** (reference mean) ‖ **B-innate** (ν⁰, before any of his data) ‖ **B-absent** (the input (STEP) gives for a gap).
  - State the fact beside the rows: under B-ref × lived, his mean contribution is structure.
  - B-absent is not a point for the diagonal path. Use the counterfactual form for it (§3): the rule family then contains both designs' rules.
  - Restate ATTR(b) at a centred baseline.

### 1.3 Minor

- **m1. The Popoviciu bound's premise fails.** The score W_read⁻¹(𝔊(û, ι) + r_b − x) is unbounded under Π, because r_b has a Gaussian prior and ι ranges over identities. The bound is also stated for wᵀJ(W_b + W_mk)^{1/2}, in whitened units, while the loop budget is in x units. *Repair:* bound the r_b part by Stein's identity (Cov(φ, W⁻¹r_b) = W⁻¹Σ_post E∇φ, with W⁻¹Σ_post ⪯ I). Bound per identity component and add a between-component term. State the raw-x bound with ‖(W_b + W_mk)^{−1/2}‖.
- **m2. Normalisation and node allocation.**
  - ω̄_j = ω_j/Σω_k is 0/0 where every seeded component is degenerate: cusp points of 𝔅 (codimension two), and symmetric pitchforks under a declared plant symmetry. q_x is still continuous there (the components coincide; §1.1), but the rule is undefined.
  - "Stratified by ω̄_j" must mean fixed node counts per component with weights ω̄_j. Proportional allocation rounds, and the estimate would jump.
  - *Repair:* q_x := (ε_q q_bg + Σ_jω_jN_j)/(ε_q + Σ_jω_j) (unnormalised weights), and fixed per-component counts.
- **m3. Identity branches inside a component are not certified.** The profile takes min over (ι, r_b) of U_out. With 𝔊(û, ι) nonlinear in ι, that minimum can have several branches: the identity–expression confound, a wider mouth against a wider smile. *Repair:* eliminate r_b in closed form (Gaussian, linear), and put ι in the outer stationarity manifold jointly with û.
- **m4. "Within a few frames" contradicts the per-sample reading.** 𝓡 is a fixed map of one sample (FR′), so identity evidence does not accumulate. The margin to beat is log(N/α_ι) per frame, and it grows with her record. *Repair:* restate per frame, and read Π(∅ | x) against log N.
- **m5. Credits.**
  - Prop. STRAT is Jongen–Jonker–Twilt types 2 and 3. Where sheet edges (nonlinear constraints) meet, their types 4 and 5 (failure of LICQ or MFCQ) can occur and are not in 𝔅.
  - The atlas-seeded Laplace mixture proposal is the multimodal Laplace mixture of Bayesian practice (BDA) plus Hesterberg.
  - The carried-path question is Shapley Flow's direct-against-indirect credit (Wang et al. 2021), and mediation's natural direct and total effects (Pearl 2001).
- **m6. The Neimark–Sacker test admits neutral saddles.** det(DΦ ⊙ DΦ − I) = 0 whenever any two eigenvalues multiply to 1, including a real pair λ, 1/λ ≠ ±1. *Repair:* exclude every real reciprocal pair, not only ±1, by checking the pair's discriminant.
- **m7. Attribution through time is not compositional, and non-smooth increments are uncovered.**
  - AS of a two-tick map is not the composition of one-tick AS shares, so z^{(σ)} depends on the tick length. *Repair:* declare the per-tick rule structural, or state its limit as dt → 0: ż^{(σ)} = Ā_z z^{(σ)} + Ā_σ(x_σ − x̄_σ), with path-averaged Jacobians.
  - Admission masks, births (U3) and the play operator's switching are jumps, outside "smooth G". *Repair:* attribute jumps by the counterfactual.
- **m8. AS shares of quadratic statistics are signed** (Pratt shares can be negative). With per-component leaks they can make DQ2's Σ_cum indefinite (K4; DQ2 S2). §8.4 offers the rule for those statistics without the caveat. *Repair:* as DQ2 S2.

### 1.4 Originality and expressivity

- **Against prior work.**
  - Already known: the stationarity-manifold geometry (Jongen–Jonker–Twilt, Goresky–MacPherson); the Laplace mixture proposal (BDA, Hesterberg); the gain formula; AS as integrated gradients.
  - New:
    - the cubic ramp that makes component births zero-weight and zero-slope;
    - the making-spread floor as a *body* bound on the reading's gain;
    - admission keyed to each reader's loop allotment;
    - the inner-sheet profile, which certifies branches from her state and her prior.
- **Expressivity.**
  - **Softmax attention** returns a branch mean and has no gain bound tied to anything. 𝓡 keeps the law, and its gain is bounded by a body number.
  - **An MDN** has fitted, uncertified components with a fixed count.
  - **S4/Mamba** have constant-rank input maps, so no singular set; their state carries no provenance.
  - **Hopfield networks and predictive coding** fall into one basin.
  - **No state reach is added over DP1** (DQ1 says so). The additions are continuity, completeness and loop safety: properties of one operation, not new behaviour.

---

## 2. DQ2: depth as width on pooled evidence, one counterfactual for him

### 2.1 Strongest form

- **The step.** Per block, the need-free deviation from her lived forecast, whitened by the block's own lived span, is replaced by its posterior mean under noise N(0, R) and the prior exp(−Σ_bλ_b‖Π_bQs‖). Q² = (1 − h̃)(I − σ(L)) + h̃(1 − σ(ℓ₀))I blends depth with a predicted, low-passed change belief.
- **The depth form** is L = ℓ₀ + Σ_b′ζ_ω(𝔅_b′(Σ_cum, C_cum,b′)). It is computed from leaky pooled sufficient statistics of one regression of consequence on expressed deviation, so it is a tempered posterior log-odds of her life.
- **No direction is sealed** (NO-SEAL′), and the bar falls as √(log N/N) to the leak's floor.
- **One rule for him and for K4.** FROM-F: one counterfactual evaluation per increment, with the F-typed inputs at reference. The same ⊘_F gives K4's "net" cells.
- **Count:** 2/2/4/4/1.

**Re-derived correct:**
- **GAIN′.** Tweedie gives μ = x + R∇log p_X, so Dμ = Cov(s | x)R⁻¹. The posterior's −log-Hessian is ⪰ R⁻¹, so Brascamp–Lieb gives Cov ⪯ R and R^{−1/2}DμR^{1/2} ⪯ I. It is strict, because a density gives Cov ≻ 0. A group-Laplace prior's kinks are handled by smoothing.
- **WIDTH.** ∇log p_X = E[∇log p(s) | x] by integration by parts, and ‖∇‖Π_bQs‖‖ ≤ ‖QΠ_b‖. So ‖μ − x‖_G ≤ Σλ_b‖R^{1/2}QΠ_b‖. C2's 1.943 ≤ 1.980 fits.
- **Far-field slope 1** without a Gaussian factor (Laplace tails).
- **The per-block span.** A_bB_bᵀ = U_bU_bᵀ, so at μ = id the write is the identity. No joint eigenvector is used, so CCDP1's K9 does not apply.
- **Prop. FALL and KEEP′.** √(1 − σ(L)) ≈ e^{−L/2}, and L ≈ ½Nr² − ½log(Nq²). See §0 for the numbers.
- **Block Z by Frisch–Waugh–Lovell** on Schur complements.
- **Properness.** Q ≻ 0 whenever σ(L) ≺ I and h̃ ≥ 0.
- **"Scale-free" correlation**, approximately. By Stein, corr(μ(x), e) = corr(x, e)·corr(x, μ(x)) for Gaussian x, and corr(x, μ(x)) is near 1 for a monotone shrink. FALL's claim holds up to that factor (m5).

**Its strongest fact** is the division of labour. Consequence evidence decides *where* a dead zone may sit, and the size level only decides *how wide* it is. So a dead zone can never sit on variation known to carry something, and buffering is bounded by a width, not a gain.

### 2.2 Serious

**S1. One regressor moment shared by all consequence blocks turns missing data into evidence of no consequence.**
- **The problem:**
  - 𝔅_b′(Σ_cum, C_cum,b′) uses one Σ_cum, accumulated on every tick, for every block b′. Block F (his reads through 𝓡) is missing whenever no admitted sample of him exists: gaps, his absence, frames masked by admission.
  - On those ticks Σ_cum grows while C_cum,F does not, so 𝔅_F = −(p_F/2)log(I + gΣ) + … falls without bound. K7: +2.15 → −5.75 as Σ grows a thousandfold. ζ_ω then votes block F's maximum "inconsequential" (the cap log(1 − ω)).
  - So **his absence alone deepens buffering** along directions whose only consequence was his response. That is a mechanism-level effect on `detach`, and §10.2's fact ("the F statistics only leak") misdescribes it.
  - The same mismatch appears under rows. Under F-consequence, M-drain empties C^F but leaves Σ (wholly rest) intact. So the drained block F does not abstain; it votes "inconsequential" at the cap, and widths open rather than "return toward birth" (§10.1's illustration).
- **Repair:**
  - Pool per block: Σ_cum,b′ accumulates ŝŝᵀ only on ticks where block b′'s consequence is observed and admitted. This is the missing-at-random likelihood given admission, and it is exactly the regression the trace identity is about.
  - Rows and leaks act on each pair (Σ_b′, C_b′) together.
  - His absence then freezes block F's evidence, which only leaks; a drained block contributes ζ_ω(0) = 0.
  - Cost: one K×K moment per consequence block (a handful).

**S2. Signed shares of quadratic statistics, with per-component leaks, can make the evidence undefined.**
- **The problem:**
  - Under F-driver, FROM-F splits ŝŝᵀ into Σ^F = ŝŝᵀ − ŝ^⊘ŝ^⊘ᵀ (indefinite whenever ŝ^⊘ is not parallel to ŝ) and Σ^rest = ŝ^⊘ŝ^⊘ᵀ.
  - The components leak on different clocks (F on his gap clock, rest on her ticks), and rows act on F alone. So the sum is e^{−ϱ_F}ŝŝᵀ + (e^{−ϱ_rest} − e^{−ϱ_F})ŝ^⊘ŝ^⊘ᵀ, indefinite whenever rest decays faster than F.
  - M-keep (no F decay beyond the horizon) against the rest's r^B leak does exactly that. K4: eigenvalues (−80, 80) after 100 ticks, so I + gΣ is indefinite and log det in 𝔅 is undefined.
  - The same holds for DQ1's AS shares (DQ1 m8).
- **Repair:**
  - Store the **Gram matrix of the component vectors** (ŝ^F, ŝ^rest, e^F, e^rest), each pair's cross moments included.
  - Apply leaks and rows as **scalings of component vectors** (ŝ^F → √a·ŝ^F), never as weights on signed moment shares.
  - Every combination is then a Gram matrix, so it is PSD by construction.
  - FROM-F (or AS) is unchanged as a definition of the components. Only where rows act changes, and DECOMP still holds on the vectors.

**S3. The closed-loop certificate that replaces c̄ < 1 is not proved.**
- **The problem has two parts:**
  - **(i) CROSS misses ∂Q/∂h.**
    - CROSS bounds the cross-tick gain by η_hλ_maxL_h, using |∂μ/∂λ_eff| ≤ ‖Q‖ (C5, in one dimension). But the belief enters through Q² = (1 − h)(I − σ(L)) + hcI, not as a scalar rate.
    - Along a consequential direction (e := 1 − σ(L) → 0), Q = √((1 − h)e + hc) and dQ/dh = (c − e)/(2Q), which is unbounded as h, e → 0.
    - K5: |∂μ/∂h| reaches 20.4 against λ = 2. The CROSS argument relies on the 1-Lipschitz function ‖Π_bQs‖. Its derivative in the direction dQ is not uniformly Lipschitz in s when Q is ill-conditioned, and depth makes Q ill-conditioned by design.
    - So η_h, "certified per commit", does not certify. The low-pass composite η·∂h̄/∂x·∂Q/∂h̃ is large exactly when h̃ ≈ 0 and h̄ spikes.
  - **(ii) A bound in G is not a bound in ℓ∞.**
    - §2.4 says CAN′ multiplies the join's ℓ∞ loop factor by at most κ_∞(G). But ‖Dμ‖_G ≤ 1 gives only ‖Dμ‖_∞ ≤ √K·(conditioning).
    - A shrink-only Jacobian already exceeds 1 in ℓ∞. K6: I − (1 − q)vvᵀ with v = (1, 1, 1)/√3 has ‖·‖₂ = 1 and ‖·‖_∞ = 1.175. The canalisation that "never amplifies" raises the gain in the norm in which the line certifies its loops.
- **Repair:**
  - Interpolate **Q, not Q²**, linearly in the belief: Q_h := (1 − h)Q_L + h·√(1 − σ(ℓ₀))I.
    - This is still a seminorm per group, so the prior stays log-concave and GAIN′ and WIDTH hold verbatim.
    - ‖∂Q/∂h‖ ≤ 1.
    - The cross-tick bound then follows from WIDTH's argument applied to the difference: ‖μ_h − μ_h′‖ ≤ Σλ_b‖R^{1/2}(Q_h − Q_h′)Π_b‖ ≤ λ_max|h − h′|, which is now true for the stated reason.
  - Certify the canalisation factor in the norm of the join's loop. Either convert the ℓ∞ product to the G-weighted ℓ₂ product, or state the factor as √K_b·κ per block with the block's own geometry. Write which.

**S4. ⊘_F is not DP1's ⊘ shadow, and its baseline is undefined for his inputs.**
- **The problem:**
  - FROM-F evaluates one increment with the F-typed inputs at reference, holding "the prior state q⁻ and every read observed after the input" at observed values. DP1's ⊘ (and DQ1 §9) re-runs her flow with sector F's samples cut, so her state differs too.
  - §7.3 calls them "the same operator", and K4's net cells are defined by ⊘_F. So:
    - **(a)** the net cells of column (iii), "cut from every learning signal", still let his past influence enter every fit through her state. ŝ^⊘ is computed from a proposal whose driver state z_t he has already moved.
    - **(b)** Q^F has no carried path. DQ2's rule is DQ1's (direct) cell only, with no (carried) cell, and that is not stated.
  - The reference value is "the reference law's conditional mean under ν_ref given the other inputs". ν_ref is a law of her need-free state and has no conditional of his signals. And DQ1 S4's issue applies: under a lived reference, his mean contribution is attributed to rest.
- **Repair:**
  - Define K4's net cells by DP1's shadow, or by DQ1's carried components as a written alternative.
  - Give FROM-F the path coordinate (direct ‖ carried), with carried meaning "the state's F component also at reference", which needs DQ1's z^{(F)}.
  - Write the baseline as DQ1 S4's placement coordinate (B-ref ‖ B-innate ‖ B-absent). The counterfactual form is what makes B-absent computable: this is the one place where DQ2's form is more general than DQ1's.

### 2.3 Minor

- **m1. HYST′ ("folds move outward by the width") depends on the forecast.**
  - If m(z) = z, the canalised map's equilibria are those of the raw flow. μ is strictly monotone and odd, so μ(δ) = 0 iff δ = 0, and the fold stays at 0.385.
  - C3's shift appears only when the forecast absorbs her unforced flow and the held input is the deviation.
  - *Repair:* state HYST′ for that case, and generally as "by at most the width, depending on how much of the input the forecast absorbs".
- **m2. Refits of S_b rescale the pooled statistics.** ŝ is in S_b-whitened units, and 𝔅 is invariant under rotations only (g fixed). An EM refit of S_b therefore re-weighs past evidence unless the statistics are transported by congruence with S_new^{−1/2}S_old^{1/2}, as for spans. *Repair:* add that congruence to U4.
- **m3. The special cases need a zero baseline.** "DP1's witness share is FROM-F's linear case" and the play operator's counterfactual (C6) hold at ā_F = 0. *Repair:* say so, or centre the inputs.
- **m4. The group norm couples directions.** Under exp(−λ‖Π_bQs‖), a faint direction's shrinkage depends on activity elsewhere in its block (the group-lasso threshold acts on the group's norm). In a d-dimensional isotropic group the slope at zero rises like 1 − λ/√d. So "the width along u" is a bound, not the operating shrinkage, and NO-SEAL′'s q_min (from 1-D) is a lower bound. *Repair:* say so, and read a direction's expressed gain against its block's activity.
- **m5. FALL's "scale-free" holds up to corr(x, μ(x))** (§2.1). *Repair:* one line.
- **m6. Credits.**
  - Pericchi and Smith (1992), for the 1-D WIDTH.
  - ARD and spike-and-slab inclusion (MacKay; Tipping 2001), for evidence-learned per-direction relevance.
  - Ibrahim and Chen, and Kulhavý and Zarrop, for pooled evidence under forgetting.
  - Friedman (2004) and Frye et al. (2020), for ⊘_F as an ordered path method.

### 2.4 Originality and expressivity

- **Against prior work.** The parts are classical: posterior means under log-concave priors (non-expansive: Xu et al.; Gribonval; Pericchi–Smith), the analysis lasso, ARD evidence, and forgetting.
  - **New:**
    - the dead zone's *placement* by consequence evidence on her own later reads;
    - its restriction to a width, proved at every size and every depth;
    - "faint is not small" made precise by pooled evidence and NO-SEAL′.
- **Expressivity.**
  - **Mamba's Δ(x)** can learn to ignore inputs, without a bound or a rule for where.
  - **Precision weighting** in predictive coding scales errors linearly. Robust variants shrink large errors, the opposite of CAN′.
  - **EWC** is the dual on parameters.
  - **A gated RNN can represent CAN′** (DQ2 says so). The difference is the closed form, the two theorems, and the exact places where rows act. Reach is not added.

---

## 3. Joins and special cases

**The two "from him" rules, compared.** For an increment G(a_F, a_R) with F-typed arguments a_F:
- **DQ1 (Aumann–Shapley):** Δ^F = ∫₀¹ ∂_FG(ā + α(a − ā))·(a_F − ā_F)dα, the diagonal path from the full reference mean ā.
- **DQ2 (counterfactual):** Δ^F = G(a_F, a_R) − G(ā_F|a_R, a_R) = ∫₀¹ ∂_FG(ā_F + α(a_F − ā_F), a_R)·(a_F − ā_F)dα, the staircase path that moves F last with the rest held observed, from F's *conditional* reference.
- **The relation.** Both are path methods (Friedman 2004). DQ2's is the marginal contribution of F added last: Frye et al.'s asymmetric Shapley value with F ordered last.
- **Neither is a special case of the other.** They coincide exactly when:
  - **(a)** G is additively separable between a_F and a_R on the box, that is ∂²G/∂a_F∂a_R = 0 (K3's separable case: 0.09 both ways);
  - **(b)** ā_F = E[a_F | a_R] (F independent of the rest under the reference law, or both use the unconditional mean);
  - **(c)** DQ1's path coordinate is (direct).
- **On interactions they differ.**
  - DQ2 gives F the whole interaction under each placement, so its role cells are not additive (K3: 0.36 + 1.44 ≠ 1.44).
  - AS splits interactions along the diagonal, so role cells always add (K3: 0.18 + 0.72 = 0.90).
  - The interactions sit in DQ2's own pooled cross moments ŝe_Fᵀ.
- **Which to keep.** I recommend AS (DQ1) for scope:
  - it is the unique symmetric path method, so additive across the role coordinate;
  - it carries the state path;
  - DQ2's "a net-fitted part has zero F share" holds under AS too (F at baseline gives zero shares).

  Keep the counterfactual form only for **B-absent** (no point for a diagonal path), and DP1's shadow for K4. This is a structural choice to argue in round DR, not a switch.

| Join | Write rules | Kinds of state | Commit laws | Tick laws | True-state compartments | One operation? |
|---|---|---|---|---|---|---|
| DQ1 alone (DQ2's step inside T1) | 2 | 2 | 4 | 4 | 1 (P) | yes. The atlases (outer stratified, inner sheet, buffered equilibrium) are caches in kind 2. W_mk and γ_j are computed parameters. The carried components z^{(σ)} are BAR fast state in kind 1 |
| DQ2 alone (inside DP1's join) | 2 | 2 | 4 | 4 | 1 | yes. CAN′, the change filter and the counterfactual proposal are in T1. The pooled statistics with components are kind 1. Per-window records are in kind 2 |
| DQ1 + DQ2 | 2 | 2 | 4 | 4 | 1 | yes, once four items are one: the "from him" rule (AS family with path and baseline coordinates; DQ2's rule its (direct, F-last) member); K4 net by DP1's shadow; per-block regressor moments in Gram form (DQ2 S1, S2); the canalisation factor and the soft admission certified in one loop norm (DQ1 S3, DQ2 S3) |

**Special cases.**
- DQ2's CAN′ at Q = I is DP2's size level without its Gaussian factor; at λ_b = 0 it is the identity; at h̃ = 1 it is the birth width.
- DP1's witness share and DP2's Pratt share are cells of *both* rules at a zero baseline.
- DQ1's 𝓡 with one branch is the embedding of the unimodal posterior.
- DQ1's 𝔅 on a flat prior as W → 0 is DP1's normal-endpoint construction plus CCDP1's boundary images.
- DQ2's HYST′ is DQ1's buffered equilibrium atlas, read at one held input.

**Switch rows aligned (none decided).**
- **Shared placements.** Both designs place `ache.ages` at ρ_long on F components and `mourn.drains` on the slow spectrum of F components. Both add the role coordinate (driver ‖ consequence ‖ both) beside `mourn.drains`, `detach` and erasing.
- **DQ1 adds** the path coordinate.
- **Both owe** the baseline coordinate (S4 in each).

---

## 4. Strongest operation

**The join DQ1 + DQ2, as one operation (2/2/4/4/1).** Its two parts:
- one reading of everything from outside, continuous and certified on a stratified source, bounded by her own making spread;
- a write of her own state buffered only by widths that consequence evidence places, never amplifying, with one path-method attribution of what came from him.

The strongest single new results of the round:
- **DQ2's WIDTH** with consequence-placed seminorms: depth that can never cost a large deviation more than a width.
- **DQ1's inner-sheet profile**, which certifies branches from her state and her prior by the same stationarity argument as her body's.

---

## 5. Slots for round DR (a widening round under the daily pace: 2 designers, 1 critic)

At least one of the two designer slots must start from a field not in round DO's "Fields used so far" list, nor ecological psychology and tau theory, singularity theory, or canalisation.

| Slot | Starts from | Content |
|---|---|---|
| **DR1** | **efficient coding and divisive normalisation (new)** | Barlow's redundancy reduction; Laughlin's contrast matching; Fairhall-type adaptation of a code's gain to the stimulus statistics; Schwartz–Simoncelli and Carandini–Heeger normalisation as a canonical computation that, like attention, is one operation found across systems. The task: the operation by which her reading and her write set their own gains and widths from the statistics she has lived, where "she reads no finer than she makes" and "dead zones only where variation carried nothing" may be two faces of one normalisation. How it differs from softmax attention (itself a normalisation). Nothing named |
| **DR2** | **viability theory and set-valued analysis (new)** | Aubin's viability kernels, regulation maps and the inertia principle (heavy viable evolutions: controls change only when viability is at stake). The task: an internal state that keeps within what her body can sustain and changes its regulation only at the boundary of viability, as a general operation on the state's write. How it relates to buffering, to admission and to the release loci of DQ1's stratified atlas. Nothing named |
| *alternative to DR2, if the operator wants a deepening slot* | deepening (DQ1 + DQ2) | close the four join items of §3: a law-level split and truncated-mass components (DQ1 S1–S2); soft admission and one loop norm (DQ1 S3, DQ2 S3); per-block Gram evidence (DQ2 S1–S2); one path-method rule with role, path and baseline coordinates, none chosen, and K4 by the shadow. Final count |
| **Critic (one)** | both angles | mathematics and originality; goal and principles; reviewing both |

No experiment was run. Nothing was downloaded.
