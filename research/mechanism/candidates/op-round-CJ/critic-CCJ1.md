# Critic CCJ1 on round CJ: mathematics and internal consistency (CJ1–CJ6)

Critic CCJ1, round CJ (deepening), 2026-12-14. Angle (00-brief.md, Critique): shapes, well-definedness, claimed derivations and special cases re-derived, stability, what is learned versus set. Main thread of the round: unity (one operation, defined once).

**Read:** 00-brief.md (round CJ); problem-core-operation.md; brief.md (Goal, Long-term goal, Principles); the summary, Report 85 and the open-questions list of report.md; CJ1–CJ6 in full; critic-CCI1.md in full and the objection ledgers of CCI2 and CCI3 as the designers quote them, to check what was really repaired.

**Checks run** (equations only; no behaviour, no partner, no benchmark, no gate), in /tmp/claude-0/ccj1/:
- cj1_mix.py: CJ1's projection error (J1(d), J7) when the fast layer is a mixture over configurations, on a 2-D grid;
- cj2_null.py: CJ2's false-commit bound (Prop. 2) when the preceding cell is a learning (Bayes-mixture) predictive and the truth lies in its model;
- cj4_rej.py: whether the seed of a rejection sampler is a valid instrument when the act's law depends on a hidden source (CJ4's (J3)).

Results are in §10. Everything else below was re-derived by hand.

---

## 1. Summary

| Design | Fatal | Serious | Minor | What re-derives |
|---|---|---|---|---|
| **CJ1** one projected tick | 0 | **3**: (S1) J1(d)/J7's error identity holds for one component only; over a configuration mixture the projection also discards I(J; θ) and the blocks' non-Gaussianity, which dominate (check: 1.06 nats against a multi-information of 0.31). (S2) e-geodesic forgetting toward the flat base with a stored floor winds up: in silence every block's precision goes to zero, and for MNIW, Dirichlet and Gamma blocks the limit is improper or degenerate. (S3) J6's closed-loop restatement is false, because ε_t is declassified and ε_t = ψ(u_t) − μ_{q_a} carries the act's F-dependent centre | 7 | J1(a)–(c), (e) for one component (the DAG m-projection gives block marginals, i.e. Schur complements); J2(a)–(b) as a two-stage SMI; J3(a) under its hypotheses; J4(b) (Λ* = I/(1 − e^{−hq})); J4(d) (H ≤ √(KL/2)); J5(b) (factorwise pruning is the one condition); §6.2's softmax identity |
| **CJ2** one edit test | 0 | **1**: (S1) Prop. 2's class holds the per-tick condition against each preceding cell's *learning* predictive, so a preceding edit started recently, which is the case Prop. 5(a) needs, is outside it; and a hazard-mixture null's path weight decays, so w_c is not constant. Check: truth inside the preceding cell's model, P(sup S ≥ log 20) = 0.98–1.00 against the bound 0.05 | 6 | the Hölder/Rényi lemma (§3.4); Prop. 1 (R-BOCPD's restart ratio; the MDL statistic); the one-array identity (C4); Prop. 4 (Σ(n/(n + m))² = n²ψ′(n)); Prop. 7 (h* = log(ηF/ρ)); the precedence order is a strict partial order (transitivity and antisymmetry checked across clauses (i) and (ii)); Prop. 8(a) |
| **CJ3** present-gated adjoint need | 0 | **1**: (S1) the act (A) keeps CH5's probing tilt centred on the act's own mean, v_t(u; μ_{p*}), so it is a fixed point and not "the host's one step"; §12's count (0 rules added, 1 removed) is off by one | 5 | Prop. 1; Prop. 2's curvature F″ = σ⁻²P(b ∉ S); Prop. 3(a); Prop. 4 (Pinsker); Prop. 5(a) (Donsker–Varadhan) and 5(b)'s split; Prop. 6(a) (semigroup); Prop. 7; the Poisson-equation reading of h |
| **CJ4** provenance-typed tick | 0 | **2**: (S1) (J3)'s claim that rejection leaves (iii) without an admissible instrument is false (any exogenous seed vector of the sampler is a valid instrument; check: IV 0.705 against 0.7), while the exact Knothe–Rosenblatt transport of a tilted multivariate act is not tractable. (S2) With ξ_t in the view, u_t reveals the act's F-dependent quantile exactly: the release is in effect μ_{p*} (location-scale case), so (J2)'s "released: u_t, not μ_{p*}, not ε" is false and Prop. 2's bound I(u; F \| o, ξ) is infinite for continuous commands | 5 | the C1 bias B + ca/(a² + s²) = 1.339; Thm 1 as an induction on a static type check; Prop. 2 (conditional data processing); Prop. K's block-triangular norm bound and (b); the handler commutations of §10 |
| **CJ5** his effect, one moment loss | 0 | **2**: (S1) Prop. J6's cap ("however long she lives") needs one persistent bias δ, but the host adds group-2 sites per window, so with a δ per window the cap is per window and kernel precision grows linearly in the number of windows. (S2) §7's placement under K4 (iii) ("Z_c and the baseline from the shadow keep (M) valid") is either inadmissible (live ε) or biased (shadow-centred ε: CJ4's C1, re-derived) | 4 | **Prop. J1(a)** (the kernel count n − d_oν, re-derived: 2n unknowns against n + d_oν equations, injectivity by coprimeness); J2; J3 as a reading of CCI1's 150; J4 (I_i = R_i − ρR_{i−1}); J5; **J6's limit** for one persistent δ |
| **CJ6** emission Gram forgetting | 0 | **1**: (S1) Theorem F needs the *smoothed* interaction C_t, but Lemma C proves a bound only for the filter-time specification; the headline "non-vacuous at eight heads" (|cos θ| < 2/(H − 1)) rests on a conjecture | 4 | **Theorem F** (Dobrushin's comparison in coupling form, composed with evidence-paced coefficients); (M) by Varga's regular splitting; Lemma C(a) (mixed difference = −⟨Δ^h, Δ^{h′}⟩; tanh(L/4)); the equal-entry eigenvalue κ − (H − 1)tanh(κc/2); (R) and its fixed point (Qe^κ − 1)/(e^κ − 1); (G)'s Schur rate; §2.3's variance-only drift as a valid predict |

**Fatal: none.** Every serious objection has a repair that keeps its design's core (§§3–8).

**Picks** (reasons in §9):
- **Most original: CJ5.** It proves an exact count of what one excitation point identifies and shows that the unidentified subspace is exactly the direct/through-him split. That turns CCI1's condition number of 150 from a number into a structural fact with named remedies.
- **Boldest: CJ1.** It claims that the whole host is one Bayes step of one semi-modular program plus one projection, with the run filter's tangent as a coordinate of the state, and it states a count of 2 write rules and 2 kinds of state.
- **Strongest operation:** CJ1's tick as the host, with CJ6's forgetting form, CJ2's commit, CJ5's moment block, CJ4's typing and CJ3's objective, under the repairs below.

**Unity of the join (§9.3):** **2 write rules** (the tick, with the act as a step at a predictable centre; the priced structural commit) and **2 kinds of state** (a point of one carried family, enlarged so that parameter blocks may be conditioned on a categorical index; the store). Four conditions must hold for that count: CJ1's predictable centre replaces CJ3's fixed point; CJ6's variance-only drift replaces CJ1's flat-base forgetting; CJ5's bias δ is a persistent block; and CJ2's per-cell statistics sit inside the carried family.

---

## 2. Cross-cutting findings

**X1. The carried family discards what a mixture knows about its parameters (CJ1 S1, CJ2, CJ6).**
- In CJ1's 𝒬 the parameter blocks are independent of the configuration J: q(θ, F) = ∏_b q_b(θ_b)·Σ_J w_J q(x | θ, J). Projecting the exact posterior onto 𝒬 therefore throws away the mutual information I(J; θ) at every tick: what each candidate configuration would have taught the parameters.
- CJ2's array keeps exactly this information. Each (edit, start) cell carries its own conditional statistics, which is BOCPD's construction.
- CJ6's Theorem F takes contents "as given along the path" and puts the assignment–content coupling into Theorem J's L_{xe}.
- So the three designs hold three different representations of one quantity. The join needs one family in which parameter blocks may be conditioned on a categorical index where it matters (the edit/start index, and the configuration of the heads a block emits through), and are a product elsewhere. That is still one kind of state, a conditional-exponential-family mixture, and it repairs CJ1 S1.

**X2. A learning denominator is not a null (CJ2 S1; also the reason CJ5's group 2 needs a bias term).**
- For a composite null, Π_s ℓ_s/q^c_s with q^c a Bayes-mixture predictive is a nonnegative martingale under the mixture law of c. It is not one under a fixed parameter inside c's model: under P_{θ*} it grows like e^{regret}.
- Safe-testing theory makes the same point: a Bayes factor is an e-variable for a composite null only with the right (reverse-information-projection) null prior (Grünwald, de Heide and Koolen 2024). Universal inference (Wasserman, Ramdas and Balakrishnan 2020) is the plug-in alternative.
- CJ2 states its class so that Prop. 2 is formally true, but the class excludes the nulls its own Prop. 5 needs (§4).

**X3. Forgetting: the round holds three incompatible forms.** The join must pick one.
- **CJ1 (J4):** λ ← e^{−hq}λ, toward the flat base, with a stored floor q⁰ > 0. Means are kept and precision goes to 0 in silence: estimator windup (Åström and Wittenmark; Kulhavý 1987). For non-Gaussian families the limit is improper or degenerate (§3, S2).
- **CJ6 (§2.3):** Λ ← (1 − hq)Λ + hqΛ⁰ with the mean held. Precision relaxes to the prior width, never below it. This is a valid Gaussian predict (it adds covariance whenever Λ ⪰ Λ⁰), with no windup and no drain. The start fades exponentially at learned q, and polynomially as q → 0.
- **CJ4 (§8), at `mourn.drains` only:** λ ← (1 − ρ)λ + ρλ⁰ in natural parameters. That is the **e**-geodesic toward the prior and it moves means. CJ1 §12 calls the same switch's "on" side an **m**-geodesic. The two designs use the words in opposite senses for the same place; the join must fix one.
- **Repair (common):** adopt CJ6's variance-only form as the one ageing predict. It answers CCI3's objection (means never drained) and it is well defined in silence. CJ1's stored floor then cannot be kept as "exponential forgetting of the start at the floor rate" (J4(c)), and CJ6 has already withdrawn that claim. Keep the floor only as caution's read-time inflation, as CJ6 does.

**X4. What is released at the act, in closed loop (CJ1 S3, CJ4 S2, CJ5 S2).**
- **CJ1** declassifies (u_t, ε_t). Since ε_t = ψ(u_t) − μ_{q_a}, this releases μ_{q_a}, which depends on his face. Its restatement ("equal command sequences ⇒ equal writes") is therefore false.
- **CJ4** declassifies u_t and puts the seed ξ_t in the view. In a location-scale act ψ(u) = μ + Lξ̃, the pair (u, ξ) determines μ whenever L does not depend on F. The release is then the same object as CJ1's, and Prop. 2's bound is +∞ for continuous commands.
- **CJ5** under (iii) uses either the live ε (inadmissible) or a shadow-centred one (biased).
- **One repair for all three:**
  - say plainly that under K4's "own acts" release, (iii) in closed loop releases the act's location (or quantile), not only the emitted value;
  - instrument with a seed (CJ4), read in writes only through fixed functions h(ξ) paired with outcomes, and through the first stage as per-window aggregates;
  - state the leak per window as the information in those aggregates, which is finite-dimensional. Prop. 2 then becomes non-vacuous.
- Whether that release is acceptable is a reading of K4, recorded for CCJ3. Nothing is decided here.

**X5. Counts disagree across designs.**
- CJ1: 2 rules (tick, commit).
- CJ2: 3 (step, commit, the act's fixed point).
- CJ3: 0 added and 1 removed, while its act keeps the fixed point (S1).
- CJ6: 3 (fast condition, (W), fixed point). This contradicts CJ1's J1(e), which shows that the fast-layer condition and the parameter write are two marginals of one Bayes step.
- **The honest join is CJ1's count**, given CJ1's predictable centre (J3(c)) and J1(e); §9.3 gives the conditions.

**X6. A shape slip I made in round CI, repeated in CJ1 §3.7.**
- CCI1 (CI6-S1 repair (i)) wrote the interaction as ‖S^{−1/2}H_hP_hH_{h′}ᵀS^{−1/2}‖. That is ill-typed: H_hP_h maps into the observation space from head h's stalk space, and H_{h′}ᵀ needs head h′'s.
- The intended object is the cross-Gram of whitened stalk directions, ‖(S^{−1/2}H_hP_h^{1/2})ᵀ(S^{−1/2}H_{h′}P_{h′}^{1/2})‖₂, which bears on **contents**.
- For **assignments**, CJ6's item-difference Gram is the right one (Lemma C).
- CJ1 copied my form, and the error is mine.

---

## 3. CJ1: the one projected tick

### 3.1 Strongest form
- **The state.** Her state is one point of one carried DAG family: block posteriors as roots, a conditional-Gaussian fast layer regressed on them, and the act's tilt family, together with a store of sites and records.
- **One tick** is Bayes on the joint of (fast causes, parameters, act), followed by moment matching back onto the family.
- **The tangent is a coordinate.** The run filter's tangent (Ljung, RTRL, CH2's certificate) is the fast layer's regression on the parameters, Ψ = Cov(x, θ)Cov(θ)⁻¹. So Kalman, RTRL, CH2's certificate and CH2's deflation (a Schur complement) are one step and one projection (J1).
- **The ledger** is a semi-modular term of the program, at information-matched temperatures taken from the previous window (J2).
- **The act has no fixed point.** It values probing at the habit's mean, which is predictable, and has a stated rank-one gap (J3(c)).
- **CI2's handler laws are proved for the run** (J5). The one numerical condition is factorwise pruning inside rollouts.
- **The count** is 2 write rules and 2 kinds of state.

It is the most complete statement of one operation the line has produced. Its J1 is correct and important, and the claim that the run is sound for the handler laws (J5) is a real advance on CI2.

### 3.2 Audit
- **J1(a)–(c), (e): hold for one component** (re-derived).
  - KL(p ‖ ∏_bq_b·q(x | θ)) = KL(p(θ) ‖ ∏q_b) + E_pKL(p(x | θ) ‖ q(x | θ)), minimised by the block marginals and the exact linear-Gaussian conditional.
  - The block marginal of a Gaussian has the Schur complement as its precision.
  - Ψ⁺ = (I − KH)Ψ.
  - Check K1 is right as stated. My grid check reproduces the identity at one component (first row of §10).
  - One consequence is worth stating: the projection keeps p(x | θ) and factorises p(θ), so the x-marginal changes. It becomes wider whenever the posterior correlation of the blocks partly cancels in Ψ. That is the conservative direction.
- **J2(a)–(b): hold as Carmona and Nicholls's two-stage η-SMI.** The read takes the parameter marginal from the learning copy and the conditional q(F | θ) from the living copy. That composition is a kernel applied after normalisation, not a marginal of one normalised measure (m2).
- **J3(a): holds under its hypotheses** (every map σ(D_t)-measurable; the tower property). J3(c) is the identity E[(ψ − μ̄)(ψ − μ̄)ᵀ] = Cov + (μ − μ̄)(μ − μ̄)ᵀ.
- **J4(b): holds.** Λ* = e^{−hq}Λ* + I gives Λ* = I/(1 − e^{−hq}). **J4(d): holds** (Hellinger is a metric, and 1 − BC ≤ KL/2).
- **J5(a), (b), (d): hold.** The product of marginals is the m-projection onto a product family, so discarding a normalised factor commutes with Π_m. Joint-weight truncation is not marginal-preserving. This is the cleanest new result in the design.
- **§6.2: holds.** −½‖o − ŷ_J‖²/σ² = o·ŷ_J/σ² + const iff the ‖ŷ_J‖ are equal.

### 3.3 Objections and repairs

**S1 (serious). J1(d) and J7 omit the configuration–parameter information; the error budget is wrong exactly in the switching regime.**
- **What J1(d) and J7 claim.** J1(d) says the parameter part of the projection error is I_p(θ₁; …; θ_B). J7 lists it as the error term (plus merge and prune).
- **Why that is incomplete.** In (𝒬) the weights do not depend on θ (§1.2 says so) and every block is in one exponential family. Projecting a mixture posterior p(J, θ, x) onto 𝒬 therefore costs
  - KL(p ‖ Π_mp) = I_p(J; θ) + KL(p(θ) ‖ ∏_bp(θ_b)) + Σ_bKL(p(θ_b) ‖ moment-matched q_b) (+ the fast-layer terms).
- **Check** (cj1_mix.py; two scalar blocks, two equally weighted configurations with different regressors Z_J, one observation):

  | Case | KL(p ‖ Π_mp) | I(J; θ) | I(θ₁; θ₂) | non-Gaussianity |
  |---|---|---|---|---|
  | Z₁ = Z₂ (one component) | 0.126 | 0 | 0.126 | 0 |
  | (1, 0.5) vs (0.2, 1) | 0.388 | 0.219 | 0.134 | 0.036 |
  | (1, 0) vs (0, 1) | 1.060 | 0.593 | 0.307 | 0.160 |
  | (1, 0.5) vs (−1, 0.5) | 1.001 | 0.656 | 0.124 | 0.222 |

  In the switching cases the multi-information J7 counts is a fifth to a third of the error.
- **Consequences.**
  - Credit to a parameter is mixed over configurations every tick (the open site adds Σ_Jw_JZᵀS⁻¹Z with the between-cause spread). Evidence that would separate "this law under configuration 1" from "this law under configuration 2" is lost.
  - That is the evidence a partial edit (CJ2) or a split would need.
  - The "one error budget against one denotation" understates the loss where the host does most of its work.
- **Repair (keeps the core):**
  - **(i)** Enlarge 𝒬 so that a block may be carried **conditionally on a categorical index**, q_b(θ_b | ι), for the index ι of the heads it emits through, or CJ2's (edit, start) index. This is a conditional exponential family, and its m-projection is still family-wise moment matching. CJ2's per-cell statistics become this family's coordinates (X1).
  - **(ii)** Where that is too costly, state the error as I(J; θ) + multi-information + non-Gaussianity, all measured under p, and log I(J; θ) as a read. It is also the natural trigger statistic for a structural edit.

**S2 (serious). Forgetting toward the flat base winds up, and for non-Gaussian families it is ill-defined at its limit.**
- **The mechanism.** J4 forgets by λ_b ← e^{−hq_b}λ_b, with a stored floor q⁰_b > 0. With no evidence on a block, its precision goes to 0 geometrically.
  - **Gaussian blocks:** Σ_θ → ∞. The fast layer's weight w_J ∝ 𝒩(o; ŷ_J, S_J + Z_JΣ_θZ_Jᵀ) then flattens across components, and the first datum after a long silence moves the mean without bound (J4(f) calls this "the regime's signature"; it is estimator windup).
  - **MNIW:** the degrees of freedom fall below the dimension, so the posterior is improper and its predictive undefined.
  - **Dirichlet** (rows, shares): K4 scales α itself to keep the mean. As α → 0 the Dirichlet piles onto the vertices and E[log π_i] → −∞, which breaks the row moment matching (Minka's E[log π]) that §2.2 runs. If instead the natural parameter α − 1 is scaled, as an e-geodesic toward the Lebesgue base would do, the mean drains to uniform. J4(a)'s "means are never drained" is then false for Dirichlet, and for Gamma, where (α − 1)/β is the mode, not the mean.
- **So "e-geodesic toward the flat base" is base-measure dependent, and its limit is not a distribution in four of the five families used.**
- **Repair (keeps J4's intent: content kept, certainty relaxed):**
  - adopt CJ6's variance-only relaxation Λ ← (1 − hq)Λ + hqΛ⁰ with the mean held (X3), and the analogue for conjugate families: relax concentration toward the prior's concentration, mean held;
  - or use directional (restricted) forgetting, which forgets only along directions that received information (Kulhavý 1987; Hägglund 1983);
  - drop J4(c)'s "exponential forgetting of the start at the floor rate". Under the repair the start fades exponentially at learned q where the world drifts, and polynomially (exact Bayes) where it does not (CJ6 (Θ)). The stored floor survives only as a read-time inflation.

**S3 (serious). J6's closed-loop restatement is false, because the declassified ε carries the act's centre.**
- **What J6 claims.** Under (iii), for two streams that differ only on H channels and carry the same command sequence, "every write and every curiosity value is equal".
- **Why it fails.** The record declassifies (u_t, ε_t), with ε_t = ψ(u_t) − μ_{q_a}, and μ_{q_a} depends on his face (the act reads the full belief). With the same u_t and a different face, ε_t differs, and so does every command-type write that reads ε_t (§2.3: "needed for the instrument's validity").
- This is CCI1's CI2-S2 again, one level down.
- **Repair:**
  - take CJ4's seed ξ_t (typed ⊥) as the instrument, and restate the theorem with (u, ξ) in the view;
  - then state what (u, ξ) releases (X4).

**Minor.**
- **m1. J3(a) "exactly" and J3(c) disagree per candidate.** Per candidate, the valued information (ψ(u) − μ̄)(ψ(u) − μ̄)ᵀ and the booked information (ψ(u) − μ_{q_a})(ψ(u) − μ_{q_a})ᵀ differ by a signed term. J3(c) computes the gap only in expectation under q_a. Say "equal in expectation under the act, with this per-candidate gap".
- **m2. J2's denotation is two-stage.** The carried state is the learning copy's θ-marginal composed with the living copy's conditional q(F | θ). That is SMI's second stage, a kernel composition after normalisation. Say so; the error budget is then measured against that two-stage law.
- **m3. "Weight 1 by preposterior analysis" holds for tracking losses only.** ½tr(𝔊ΔΣ) is the expected value of sample information when the later act can compensate parameter error quadratically. With 𝔊 the curvature of the expected need at a fixed act, it is an upper bound. State V^𝔊 as that bound, or define 𝔊 as the Hessian of the optimised (Bayes-risk) need.
- **m4. The softmax correspondence** needs equal key norms ‖ŷ_J‖ (stated). §6.5's row "a selective SSM cannot change its state more for a surprising input" holds for one layer; a stack whose input includes its own prediction can.
- **m5. The interaction coefficient's shape (X6).** Use the cross-Gram of whitened stalk directions for contents and CJ6's item-difference Gram for assignments.
- **m6. Inside a window the state is not a point of 𝒬** (named, §13.1). With S1's repair the open site is a conditional site per index value; the cost grows with the index set carried.
- **m7. Rows** are moment-matched by E[log π] (§2.2). Under S2's repair this stays well defined, because concentration never falls below the prior's.

### 3.4 One operation?
**Yes, in the attention sense:** one predict, one joint condition, one projection, with three estimating-function types as losses chosen by one typing sentence.
- **Count:** 2 write rules (the tick; the commit) and 2 kinds of state (a point of the carried family; the store). It holds after S1–S3's repairs, because none of them adds a rule: the enlarged family is still one family, the variance-only relaxation is the same predict, and the seed is a field of the record.
- **Exceptions:** CJ1's §5.2 lists them honestly. Add I(J; θ) to the projection's named error, unless the family is enlarged.

### 3.5 Learned versus set
- Clean.
- The floor q⁰_b becomes a read-time inflation under S2's repair.
- κ_I is left open at its place; ϑ_N and ϑ_V are correctly not the exchange rate.
- η is a read of the previous window, which is predictable.

---

## 4. CJ2: one edit test

### 4.1 Strongest form
- **The grammar.** Every structural move is one kind of event, a block mutation in force since some tick: a child tied to its parent on some coordinate groups and free on the others, or a merge.
- **One statistic tests them all.** Each edit is tested against the structure that continues without it and without any edit that "precedes" it: one that changes fewer groups, or changes only what her own act does.
- **Three readings of one statistic.** It is R-BOCPD's restart ratio, the MDL change statistic in sequential prequential form, and an e-process. It is tempered (η = ½, the Hellinger currency) and widened by a predictable misfit D̄.
- **Prices.** A false commit costs what it erases (zero for overlay, (d_j/2)log(1 + n_j) for a merge). The line between erasing and overlaying is derived as Δ²_min ∝ (log A/η + R)/n_i.
- **Hazards** are learned from lagged soft counts.

The grammar of partial edits and the precedence null are the right structure for "least change first, her own act before the world".

### 4.2 Audit
- **§3.4 lemma: holds.**
  - E_q[(ℓ/p)^η] = ∫ℓ^η(qp^{−η}) ≤ (∫ℓ)^η(∫q^{1/(1−η)}p^{−η/(1−η)})^{1−η} = exp(ηD_{1/(1−η)}(q ‖ p)), by Hölder.
  - At η = ½, E_p[(ℓ/p)^{1/2}] = BC(ℓ, p).
- **Prop. 1: holds.** L̂_{r:t} = L̂_{r:s−1} + L̂^{cont}_{s:t}, so Alami's restart condition is log E′ > −log η_A. The MDL reading is right in form.
- **C4 (one-array identity): holds**, because the recursion is multiplicative.
- **Prop. 4: holds for a continuing cell without forgetting.** The error Δn/(n + m) gives Σ_m(Δ²/2)(n/(n + m))² = (Δ²/2)n²ψ′(n) ≈ (Δ²/2)(n + ½).
- **Prop. 7: holds.** The derivative ρ/η − Fe^{−h} = 0 gives h* = log(ηF/ρ).
- **§2.4: ≺ is a strict partial order** (re-checked).
  - Transitivity across the clauses: (ii) then (i) gives g₃ ⊄ Own, hence (ii); (i) then (ii) gives g₁ ⊆ g₂ ⊆ Own, hence (ii).
  - Antisymmetry holds.
- **Prop. 8(a)'s fixed point: holds** (CCI1's order).

### 4.3 Objections and repairs

**S1 (serious). Prop. 2 is true only for a class that excludes the nulls it is applied to; Prop. 5(a) is unproved.**
- **(a) Learning denominators.**
  - The class 𝒬^{≺e}_η(D̄) asks that D_{1/(1−η)}(Q_s ‖ q^c_s) ≤ D̄_s at every s, for some preceding component c. Each q^c_s is a prequential Bayes-mixture predictive that is still learning.
  - For a preceding edit started at k′ (Prop. 5's own edit, or any partial edit), the per-tick divergence from the truth near k′ is of the order of the change itself, far above the per-head calibration bound D̄.
  - So the truth "own group changed" is **not** in the class during the transient in which a world edit could commit, and Prop. 5(a)'s appeal to Prop. 2 does not apply.
  - **Check** (cj2_null.py). Truth θ* in the preceding cell's model; preceding cell with base N(0, 1); alternative a predictable mixture with base near θ*; unit noise; 400 ticks; A = 20.
    - At η = 1, D̄ = 0: P(sup S ≥ log A) = 1.00 and 0.98, against the bound 0.05.
    - At η = ½: 0.000 when θ* = 2, but 0.996 and 1.000 when θ* = 3 and 4.
- **(b) The null's own hazard.** q^{≺e} is a hazard mixture, so Π_sq^{≺e}_s ≥ w_c(1 − ρ_out)^{t−k}Π_sq^c_s, not w_cΠ_sq^c_s. Step 1's bound loses ηρ_out(t − k) nats, and with a fixed log A it is not time-uniform.
- **Repair (keeps the single array and the precedence null):**
  - **(i)** Charge the preceding cells' regret and their stay probability in the threshold: log A_{e,k}(t) = log(ηF/ρ) + ηL^≺ + η max_c R^c_{k:t} + η(t − k)ρ_out, with R^c a time-uniform prequential regret bound for c's free groups (Gaussian-linear: (d_c/2)log(1 + m/d_c) + const). The boundary grows like log t, as mixture boundaries do. Or, equivalently, add ρ_out and the per-tick regret to D̄ for that cell.
  - **(ii)** Or replace each preceding component's mixture by its reverse information projection (Grünwald, de Heide and Koolen 2024), or by the null maximum-likelihood fit on data since k (universal inference: Wasserman, Ramdas and Balakrishnan 2020). Either makes the ratio an e-process under every fixed parameter of c, at a computable cost in power.
  - Re-derive Prop. 5(a) under (i) or (ii). The precedence argument survives, because a world edit has more free groups and so a larger regret than the own edit it must beat; but the proof is a comparison of two regrets, not an appeal to Prop. 2.

**Minor.**
- **m1. Δ_min ignores the host's forgetting.** With learned drift (CJ6) or any discount, the continuing cell's effective count is bounded, n_eff ≲ I/q. Then Δ²_min ≥ 2(log A/η + R)q/I, and the erase/overlay line sits at n_eff, not at n_i. State Prop. 4 with n_eff.
- **m2. D̄ is certified at Rényi order 2 from a log-loss gap.** A KL-type calibration gap does not bound a Rényi-2 divergence without a tail condition. For Gaussian predictives there is a closed form (D₂ of two Gaussians); state that the inflation is that formula, or a margin from it.
- **m3. Tied groups under merges.** A merge (j ⇒ i) where j has tied children needs the children re-pointed to i. Say so; it keeps the tree acyclic.
- **m4. Prop. 3's lower bound.** Lai's bound constrains the false-alarm rate (average run length), not a per-start probability. "δ = 1/A per start" is first-order correct; say "in order".
- **m5. η's role differs from CJ1's η.** CJ1's η tempers posteriors (the sandwich); CJ2's η tempers only the test. They are compatible, and D̄ can be read from the same sandwich site (V against I) that sets CJ1's η, so the two share one read.
- **m6. Unity with CJ1's family (X1).** The array's per-cell parameter statistics are not points of CJ1's 𝒬 as written, in which θ is independent of every index. The array is a factor of the enlarged family (§3.3 S1(i)); without that enlargement it is a third kind of state.

### 4.4 One operation?
- **One rule more** (the priced commit) and, given the enlarged carried family, **no kind of state more.**
- Read 1 is the step's condition on a categorical factor, and the hazards are its Gamma factors.
- Read 2 is a running scalar per cell, plus per head one misfit sum and a few precedence normalisers.

### 4.5 Learned versus set
- Clean. ρ and π are learned; F, A and L^≺ are derived; η = ½ is structural and argued (Rényi 2, Hellinger); D̄ is computed.
- Under S1's repair the regret bound is derived per group, not set.

---

## 5. CJ3: the present-gated adjoint need

### 5.1 Strongest form
- **The need.** Her need is the innate flat-topped body cost carried backward, without discount, through the adjoint of the same learned kernel that moves her belief. h_k is the relative value of the Poisson equation under her habit.
- **The gate.** Each need is switched on per coordinate by its present posterior deficit, through the same cost: γ = 1 − e^{−c(b̂)}, which is exactly zero on S_k.
- **Each candidate is costed on its own forecast** through the flat top. The urgency weight at each lead is the forecast probability of being outside the set region (Prop. 2).
- **The horizon** is the survival of the act's influence, which removes CI5's ρ.
- **One function.** Self-efficacy is a cumulant identity split into controllability and narrowing; caution and curiosity's metric are moments of the same free energy ℱ = −log E_πe^{−𝒥}.
- **Curiosity** has one unit, the nat of the act's objective, with its need-free part at one place, λ⁰.

It answers every serious objection against CI5 within the binding present reading of P2(iv), and the one it cannot answer (protecting met coordinates) it bounds.

### 5.2 Audit
- **Prop. 2: holds.** ∂²/∂m²E[c(m + sZ)] = E[c″] = σ⁻²P(b ∉ S).
- **Prop. 3(a): holds** (feasibility of p = π).
- **Prop. 4: holds.** |E_pf − E_πf| ≤ osc(f)·TV ≤ osc(f)√(KL/2), and KL(p*‖π) ≤ E_π𝒥 − E_{p*}𝒥.
- **Prop. 5(a): holds** (Donsker–Varadhan).
- **Prop. 5(b): re-derived.** E_π𝒥 = ½tr(MS), and log E_πe^{−𝒥} = −½log det(I + SM) + ½hᵀ(S⁻¹ + M)⁻¹h. So E_t = ½hᵀ(S⁻¹ + M)⁻¹h + ½Σ(λ_i − log(1 + λ_i)).
- **Prop. 6(a): holds.** Gaussian smoothing is a semigroup, and aᵀz′ = aᵀAz + β + aᵀw.
- **Prop. 7: holds**, given geometric ergodicity (term by term ≤ osc·S_t(τ)).
- **Prop. 1: holds**, since γ multiplies every term.

### 5.3 Objections and repairs

**S1 (serious). The act as written is a fixed point, so the count of rules is off by one.**
- (A) is p*_t ∝ π_hab·exp(−𝒥_t(u) + v_t(u; μ_{p*})), and §3 keeps "CH5's existence argument, its first variation with the probing tilt centred on the act's own mean".
- That is a self-consistency equation in μ_{p*}, i.e. the act's fixed point that CCI3, CJ2 and CJ6 all count as a write rule.
- §12's "write rules added: 0 … one rule fewer" and the claim that "the act is the host's one step" are therefore not true of (A) as defined.
- **Repair:** take CJ1's predictable centre μ̄_t = E_{π_hab(·|f_t)}[ψ(u)], so that v_t(u; μ̄_t) is known before the step and (A) is one Gibbs tilt. The cost is CJ1 J3(c)'s rank-one over-valuation, which is zero at satiation. With it, §12's count holds and CJ3 joins CJ1 without a rule.

**Minor.**
- **m1. Prop. 3 excludes the act's own curiosity term.**
  - Prop. 3(a) is stated "at λ⁰ = 0, v ≡ 0". But at λ⁰ = 0, v_t = v^{dec}_t, which is nonzero whenever a need is open (§5).
  - So the rollout guarantee and the long-run improvement (b) cover the act without its decision part.
  - **Repair:** state (a) for the objective actually minimised, E_{p*}(𝒥 − v) ≤ E_π(𝒥 − v) − KL. The need-only loss is then at most osc(v^{dec}) per decision; v^{dec} is itself in need units.
- **m2. Prop. 3(b) on beliefs.** The policy-improvement theorem needs the value as a function of the state the policy reads. The habit reads belief features, so the theorem holds on the augmented (z, ẑ) space (Prop. 6(b)) and not on X alone. State 3(b) there; elsewhere it rests on OLFC.
- **m3. Ergodicity of the belief-feedback closed loop.** The floors give a Doeblin minorisation on configurations and the contraction set on stalks. The closed loop through the filter (a nonlinear map of beliefs) is not covered by these. State it as an assumption beside Prop. 7.
- **m4. The onset is quartic.** Near S_k, γ·Q_k ≈ c(b̂)·c(b) ~ δ⁴/σ⁴. So the effective pull is weaker than zone control's quadratic, and under a steady leak the deficit at which pull balances the habit's KL is larger. This is a consequence of deriving the gate from c; state it beside §7's "loss, stated".
- **m5. H_t reads TV under the host's projected predict.** The bound (S) is then for the projected kernel. Say that S_t(τ) is computed with the same projection as Prop. 6(c).

### 5.4 One operation?
- **With S1's repair, a part that adds no rule and no state, and removes three formulas** (𝒥, 𝒞, 𝔊 become one function and its moments), g_k's calibration rule and the constant ρ.
- **As written, it adds back the fixed point.**

### 5.5 Learned versus set
- Clean. S_k, σ_k and the form of c are innate and argued; γ is derived from c; H_t is learned per decision; λ⁰ is a place.
- The removal of ρ is correct (Prop. 7).

---

## 6. CJ4: the provenance-typed tick

### 6.1 Strongest form
- **One judgment.** One provenance type per value (direct and derived sources, availability, origin, causal side), propagated by the join, with one declassification point at cmd and her act's seed typed ⊥. Every constraint (K4's readings, echo, presence, `own.time`'s scope, `mourn.drains`'s domain, the language wire) is a predicate on slots.
- **K4's readings** are a chain of cut sets, written as one term with the felt state as a nested normalised query. Only (iii) needs a shadow.
- **Closed-loop noninterference** holds for any environment strategy, relative to each reading's view (Thm 1).
- **The act's seed is the instrument.** C1 shows that CCI1's own partial repair (a shadow-centred residual) is biased. I re-derive it: B + ca/(a² + s²) = 1.339.
- **The causal-side split** (κ) confines `own.time` to the self side, provably.

It is the right formalism for "what may read what", and C1 corrects a repair I proposed.

### 6.2 Audit
- **C1: re-derived.** With ε^{sh} = aF + sξ, the slope is Cov(y, ε^{sh})/Var(ε^{sh}) = B + ca/(a² + s²).
- **Thm 1: holds as stated.** It is an induction on a static check: every write argument is a function of V_R and Θ_{t−1}. Its content is the label-monotonicity of the run (Prop. 6), which is the real guarantee.
- **Prop. 2: holds** (conditional data processing), but see S2.
- **Prop. K:**
  - (a) holds. In the similarity diag(I, ηI) the off-diagonal block is ηπ_SQ. Its norm stays below min(π_W, π_S)(1 − k̄) under the stated η, so the map is non-expansive.
  - (b) holds, because the world rows do not read z^S.
- **Prop. 4** (the two-sector body under (iii) only): follows from the typing.
- **§10's commutations: hold** (mask with do; mask with replay; mask with port swap, because labels follow sources).

### 6.3 Objections and repairs

**S1 (serious). (J3)'s necessity argument is false, and the transport it adopts is not tractable.**
- **The argument.** (J3) replaces rejection by a Knothe–Rosenblatt transport u = T_{p*}(ξ), because "the accepted index of a rejection sampler is not a fixed function of a state-free seed. Without it, (iii) has no admissible instrument."
- **Why it fails.** An instrument needs only (i) independence from everything that drives the outcome other than through u, and (ii) relevance. It does not need u to be a function of the seed alone.
  - Every proposal seed and every acceptance uniform of a rejection sampler is drawn fresh, so it is exogenous and typed ⊥.
  - It reaches outcomes only through u.
  - It is relevant whenever the first proposal has positive acceptance probability.
  - **Check** (cj4_rej.py): habit proposal N(0, 1), acceptance tilted by a hidden F, outcome y = 0.7u + 0.9F + e. With the first proposal's seed as instrument the IV slope is 0.705; the naive regression gives 1.275.
- **The cost of the transport.** An exact Knothe–Rosenblatt map of p* ∝ π_hab·e^{−𝒥+v} over m continuous command coordinates needs every conditional CDF of the tilted law. That means m nested normalisations of a non-Gaussian density, which is not "the same cost as rejection or less".
- **Repair:**
  - keep CI6's exact rejection, record the whole seed vector (proposal seeds and uniforms), type it ⊥, and use h(first proposal's seed), or any fixed function of the vector, as the instrument;
  - Prop. 3(c)'s efficiency statement then becomes "relevance ∝ acceptance probability of the first proposal", stated;
  - the transport may stay as an option where p* is location-scale (there it is closed form).

**S2 (serious). With ξ in the view, the release is the act's location, not its emitted value; Prop. 2's bound is infinite for continuous commands.**
- **(J2) says:** what is released is u_t, "not the act distribution p*_t, not its mean μ_{p*}, and not ε_t".
- **Why that fails.** Under (J3), u_t = T_{p*_t}(ξ_t) and ξ_t is in V_{(iii)}. Given ξ_t, u_t determines the quantile of p*_t at ξ_t exactly. In a location-scale act (ψ(u) = μ + Lξ̃ with L not depending on F), that is μ_{p*} itself, and ε = Lξ̃ is computable from ξ.
- So the pair (u, ξ) releases precisely what (J2) says is not released.
- Prop. 2's right side, I(u_{≤t}; F_{≤t} | o^{¬F}_{≤t}, ξ_{≤t}), is then the information in a real-valued function of F observed without noise: +∞ for continuous commands. The "exact leak" is vacuous.
- This also makes CJ4's (J2) and CJ1's declassification of ε (CJ1 S3) the same release under different names (X4).
- **Repair (keeps the judgment and Thm 1):**
  - **(i)** State the release honestly: under (iii) in closed loop, K4's "own acts" release, with a public seed, is the act's quantile at the seed.
  - **(ii)** To make it finite, restrict what writes may read of (u, ξ) to the instrument's fixed functions h(ξ) paired with outcomes, and the first stage Σ_c ψ(u_c)h(ξ_c)ᵀ as a per-window aggregate. The write log then sees at most d_u·d_h reals per window about F through the act. Prop. 2 becomes a bound by that dimension (with a quantisation or a prior on the aggregate's noise, a number of nats).
  - **(iii)** Whether K4 permits even this is a reading for CCJ3; no switch is decided here.

**Minor.**
- **m1. Habit under (iii).** The habit is regressed on shadow features (§13) but applied at live features. That is a covariate shift whose size is the F-driven part of the features. State it beside "absorbs face-driven variation as spread".
- **m2. Terminology at `mourn.drains` (X3).** (M) is linear in natural parameters, i.e. the e-geodesic toward λ⁰, and it moves means, as CJ4 says. CJ1 calls the same switch's "on" an m-geodesic. Fix one geometry for the place.
- **m3. Prop. L's bound log|𝒮(Σ_t)|** grows with the number of selectable spans in the history. State it per turn, with the span set's size.
- **m4. (κ) and co-emission.** Under (κ) his channels are emitted by z^W only. CJ5's co-emission term Θz (the one that lifts its kernel) must then come from z^W. Say so, so that CJ5's J3 is read in the typed box.
- **m5. Thm 1 for (i) and (ii)** is vacuous by design, since the view includes F-moved quantities. Say that its content there is the per-argument separation, not noninterference.

### 6.4 One operation?
- **Yes: 0 rules and 0 kinds added.** The judgment is static. Under (iii) the shadow is a second copy of the same kind, and the record gains one field.
- Under (iii) the shadow is also CJ1's learning copy restricted to F-free observes (§9.2), so the two designs' ×2 costs are one cost.

### 6.5 Learned versus set
- Clean. The hardware declarations, the lattice, the declassification point and (κ) are structural and argued.
- The reading, the π_S rule and (r_m, τ_m) are the operator's.

---

## 7. CJ5: his effect, one moment loss

### 7.1 Strongest form
- **One block, one loss.** (B, G), the direct and through-him coefficients of her command on her own state, are one block written by the one step under one stacked moment loss:
  - **group 1,** her own draw as instrument at every lag, valid in the world's measure;
  - **group 2,** her model's score, with a bias of learned variance τ², whose information is capped.
- **The exact count (Prop. J1).** One excitation point leaves max(0, n·d_r − d_oν) unidentified directions (exact for scalar channels).
- **The kernel is the split (J2):** along it the total effect is fixed, and only the direct/through-him division moves.
- **CCI1's 150 explained (J3):** CI6's example is structurally unidentified without co-emission, and 150 measures the co-emission margin.
- **Remedies quantified:** more evidence coordinates (cond 2.2), his latency, pooling across items. Not a finer clock, and not her own input design.

This is the cleanest piece of new mathematics in the round, and it is checked against the dynamic-network literature read in the original.

### 7.2 Audit
- **Prop. J1(a): re-derived.**
  - A kernel element makes V(z) = δB·Q(z) + δG·P(z) satisfy C(zI − A)⁻¹V(z) ≡ 0.
  - The strictly proper part gives Σ_iA^iv_i = 0: n equations, by observability.
  - The polynomial part gives Σ_{i>m}CA^{i−1−m}v_i = 0 for m < ν: d_oν equations.
  - (δB, δG) ↦ V is injective when P and Q are coprime with deg P < deg Q = ν (Ψ^r_0 = 0 makes H̃ strictly proper).
  - So there are 2n unknowns against n + d_oν generically independent equations.
- **J2, J3, J5: hold.** J5 holds because (U5) is invariant under (A, B, G, C) ↦ (SAS⁻¹, SB, SG, CS⁻¹).
- **J4: holds.** R_i = Σ_jI_jρ^{i−j} gives I_i = R_i − ρR_{i−1}.
- **J6's limit: holds for one persistent δ.** J₂ᵀWJ₂ = n₂²J̄₂ᵀ(n₂Ω̄₂ + n₂²τ²Ω̄₂)⁻¹J̄₂ → J̄₂ᵀΩ̄₂⁻¹J̄₂/τ².
- **Validity of group 1: holds.** At the truth the residual is C A^k(z_{t_c} − ẑ) + post-decision shocks, independent of ε_c. The regressors may carry correlated noise (r̃ ∋ n), which IV tolerates.

### 7.3 Objections and repairs

**S1 (serious). J6's lifelong cap contradicts the host's windowed sites unless δ is one persistent block.**
- **What J6 claims.** The kernel precision converges to a cap "as the window grows … however long she lives".
- **What the host does.** It stores sites per window and adds them (CI6, CJ1 §1.3; (W-M) is written per window, §5.3).
- **Why they conflict.** If each window's loss integrates its own δ, each window contributes up to J̄₂ᵀΩ̄₂⁻¹J̄₂/τ² along the kernel. After W windows the kernel precision is W times the cap, which grows without bound: exactly what J6 says cannot happen. The cap holds only if the bias of her model's score is **one** random effect shared by every window.
- **Repair (keeps the loss and the count):**
  - carry δ (per block family) as an explicit Gaussian nuisance block of the one step, with prior 𝒩(0, τ²Ω̄₂);
  - augment group 2's moment to E[S₂^{(w)}] = n_wδ for every window w;
  - write the site in (B, G, δ) and let the projection marginalise δ when (B, G) is read.
  - Then window sites stay additive, the cap is lifelong, and τ² is learned as now. It is a parameter block, so no kind of state is added.
  - Under forgetting (X3), δ ages like any block. The cap is then a stationary cap, which should be stated.

**S2 (serious). The K4 (iii) placement is invalid.**
- **What §7 says.** Under (iii), "Z_c and the baseline come from the shadow, which keeps (M) valid (Lemma D)".
- **Why it fails.** Z_c = ε_c ⊗ f(D).
  - If ε_c stays the live ψ(u) − μ_{p*}, it carries F (inadmissible under (iii); X4).
  - If it is centred on the shadow, it contains the F-dependent part μ_{p*} − μ^{sh}, which is correlated with the outcome through F: biased by c·a/(a² + s²) in CJ4's C1, which I re-derived.
- **Repair:** use CJ4's seed (or, after CJ4-S1's repair, the rejection sampler's seed vector) as the instrument, with the first stage as a per-window aggregate (X4). J1–J3 are unchanged, since they are population statements about responses to an exogenous draw.

**Minor.**
- **m1. The τ² estimator** ignores the first-stage estimation error of (B̂₁, Ĝ₁). The Sargan–Hansen statistic uses the joint fit and df = (#moments − #parameters). State τ̂² with that df.
- **m2. The cut on (A, C)** takes A from world-type sites, i.e. from the measure group 2 already distrusts. A confounded A biases group 1 too (the residual is not orthogonal to ε when A is wrong). The design names this. τ² should be read as covering A's misfit as well, or A's width inflated by the same τ².
- **m3. "Curiosity's value exactly zero on the kernel"** holds for group 1. With finite τ², group 2 still adds information along the kernel up to the cap, so the value of information is bounded by the cap's remaining precision, not zero. Say so.
- **m4. Linearisation over K lags** assumes the engaged set and responsibilities fixed over the lag window. With switches inside the window the estimand is a projection (stated in §12.3). Give K an upper limit from the learned dwell.

### 7.4 One operation?
- **Yes: 0 rules and 0 kinds added.** S1's δ is a block.
- It removes the U5 solve, the ∥/⊥ span, the separate G_⊥ write and τ̂²'s separate estimator.
- The cut on (A, C) is a learning copy at η → 0 for these moments in CJ1's semi-modular term, so it stays inside the one denotation.

### 7.5 Learned versus set
- Clean. B, G, τ² and δ (after S1) are learned; the hyperprior on log τ² is innate and listed; K is computational; the fine clock is structural and argued (lever 7).

---

## 8. CJ6: emission Gram forgetting

### 8.1 Strongest form
- **Forgetting is stored only in the predict half:** learned floors and rows, law noise, and variance-only drift.
- **Everything else is a read of one object,** the whitened Gram 𝔊 = 𝒥ᵀS⁻¹𝒥 of the shared emission:
  - **(F)** joint forgetting of assignments, x(t) ≤ (I − C_t)⁻¹Δ_tx(t − 1), by Dobrushin's comparison inside each tick composed with evidence-paced coefficients across ticks. It reduces to CCH1's Σ_hΠδ at C = 0, with equality in the check;
  - **(G)** contents at the Schur rate of 𝔊's stalk block;
  - **(Θ)** the start of learned content fades exponentially at learned drift, polynomially as Bayes, and means are never drained;
  - **(R)** retention by the smallest competitor quadratic form, with compensation sets locating multistability.
- **Collinear scale copies** become blocks of a computed partition.

It is the first joint forgetting statement in the line that does not need a product or triangular structure.

### 8.2 Audit
- **Theorem F: re-derived.**
  - Coupled heat-bath chains give d ≤ b + C_td in the coupled stationary law. With ρ(C_t) < 1, d ≤ (I − C_t)⁻¹b, where b = Δ_t1[x ≠ x′].
  - Taking expectations gives (F). (I − C_t)⁻¹ ≥ 0 keeps the inequality's direction.
- **(M): re-derived.** A regular splitting: ρ((I − C)⁻¹Δ) < 1 iff (I − C) − Δ = diag(1 − δ) − C has a nonnegative inverse.
- **Lemma C(a): re-derived.**
  - The mixed difference of −½‖o − Σa‖²_{S⁻¹} is −(a_{hj} − a_{hk})ᵀS⁻¹(a_{h′j′} − a_{h′k′}).
  - A reweighting with log-oscillation L moves a measure by at most tanh(L/4) in TV.
  - ‖Δ^h‖_{S⁻¹} = √(2κ̄_h).
- **Eight heads: re-derived.** The eigenvalues of 𝟙𝟙ᵀ − I are H − 1 and −1, so λ_min = κ − (H − 1)tanh(κc/2), and the condition is roughly c < 2/(H − 1).
- **(R): holds.** The bound Qx/(x + (1 − x)e^{−κ}) is weaker than Qx/(Qx + (1 − Qx)e^{−κ}), so it is still a lower bound. Its fixed point is (Qe^κ − 1)/(e^κ − 1).
- **(G): holds** (Schur complement of the stacked whitened SNR).
- **§2.3's drift: holds as a predict.** Λ ← (1 − hq)Λ + hqΛ⁰ with the mean held is a covariance addition whenever Λ ⪰ Λ⁰, which the relaxation preserves.

### 8.3 Objections and repairs

**S1 (serious). The headline "non-vacuous at eight heads" rests on a conjecture; Theorem F needs the smoothed interaction.**
- **What Theorem F uses.** The backward-conditioned specification, with w_t = g_tβ_t.
- **What Lemma C proves.** A bound on C only at filter time (β ≡ 1).
- **The gap.** The smoothed mixed oscillation L^w can be as large as the emission interaction summed along a dwell, and the floor cap is weak (Lemma C(b)). The equal-entry condition |c| < 2/(H − 1) (and the 0.14 with "the conjectured factor of about 2") is therefore proved only for a specification Theorem F does not use.
- The two-head checks are encouraging but are not a proof.
- **Repair (keeps the theorem and the matrix):**
  - **(i)** State the headline as conditional on the conjecture ("Z1 for interactions").
  - **(ii)** Prove a weaker smoothed bound that still uses 𝔊. Use the concentration of the smoothed conditional rather than its log-oscillation: TV between two reweightings of a measure with mass ≥ 1 − η_h on one item is ≤ 2η_h. In a long dwell the smoothed conditional of each head given the others is concentrated by its own accumulated evidence, net of compensation sets. So C^{sm}_{hh′} ≤ min{tanh(L^w/4), 2η^{sm}_h}, with η^{sm}_h computable from the same backward pass. That turns the conjecture's "saturates at O(per-tick)" into a bound by the smoothed concentration.
  - **(iii)** Or use the space–time block form of Rebeschini and van Handel (2014): sites (head, time-block), where only boundary terms of the emission interaction cross blocks.
  - In replay, where the smoother is exact, the theorem holds as a computed read today.

**Minor.**
- **m1. (R) uses mean evidence;** it is not a pathwise bound (stated). With random per-tick ratios, Jensen runs the wrong way for the stationary weight. Give (R) in expectation of the log-weight, or with a concentration margin on Σκ.
- **m2. §4.6's ½1ᵀ𝔊1 as predictive KL** needs constant S across the configurations compared (Lemma C(c)'s term). State it beside (R).
- **m3. Naming in §2.3.** "Stabilised exponential forgetting of Kulhavý and Kraus applied only to precision" is a mean-preserving variant: Kulhavý and Kraus's regularised forgetting also pulls the mean toward the prior's. Say "variance-only" without the attribution, or say it is a modification.
- **m4. Count (X5).** "Fast-layer condition; (W) on Θ; the act's fixed point" contradicts CJ1's J1(e) and J3. In the join the fast and parameter conditions are one step and the act has no fixed point.

### 8.4 One operation?
- **Yes: 0 rules and 0 kinds added;** every statement is a read.
- It removes CH3's order ≺ and the stored margin.
- Its variance-only drift is the repair the join needs for CJ1 S2.

### 8.5 Learned versus set
- Clean. Rows, floors, law noise and q_b are learned; (a₀, b₀) is one pseudo-count per head family; the block partition is a read.
- The shared-versus-band emission is a structural choice, argued, with the band as the C = 0 case.

---

## 9. Picks, joins, unity, the strongest operation

### 9.1 Most original and boldest

**Most original: CJ5.**
- **J1 is a new, exact statement:** with one excitation point and two in-edges into a hidden node that share known poles, what is unidentified has dimension max(0, n·d_r − d_oν), and J2 shows it is exactly the mediation split.
- It explains CCI1's 150 as distance from a structural kernel, and it separates remedies that add information (outcome coordinates, latency, pooling) from those that cannot (her own input design, a finer clock).
- Neither the dynamic-network papers it read in the original nor the mediation literature gives this count.

**Boldest: CJ1.**
- It claims the whole host is one Bayes step of one semi-modular program plus one moment-matching projection: tangents as coordinates, the ledger inside the denotation, the act without a fixed point, the handler laws proved for the run.
- It states a count of 2 rules and 2 kinds.
- Its three serious faults are all repairable from other designs of the round.

### 9.2 Joins and special cases
- **The write.**
  - CJ1's tick is the host. CJ5's (M) is one of its command-type estimating functions; its stacked bias nuisance generalises CJ1's typing sentence ("which moments carry a bias nuisance").
  - CJ1's η (variance inflation, ∝ n) and CJ5's τ² (bias, capping information, ∝ n²) are **two misspecification devices with different asymptotics** for the same group-2 scores. CJ2's D̄ is a third, read from the same calibration site.
- **Structure.**
  - CJ2's read 1 is CJ1's condition on a categorical factor, if CJ1's family is enlarged to hold parameter blocks conditional on that factor (X1). That enlargement is also CJ1-S1's repair.
  - CJ2's Prop. 8(a) and CJ6's (R) are the same retention statement; CJ6's κ_min (a Gram quadratic form) is the joint generalisation of CJ2's κ.
  - CJ2's hazards (Gamma on lagged counts) are CJ6's floors (called Beta there): one posterior, two names.
- **Forgetting.**
  - CJ6's variance-only drift replaces CJ1's J4 (X3).
  - CJ6's Gram's tangent block Ψ̄ᵀS⁻¹Ψ̄ is exactly CJ1's per-tick parameter information Z_JᵀS_J⁻¹Z_J, so CJ6 reads what CJ1's condition computes.
  - CJ1 §3.7's interaction should be replaced by CJ6's Lemma C (X6).
- **The act.**
  - CJ3's 𝒥 is CJ1's N_t with the gate written as γ = 1 − e^{−c}.
  - CJ3's ℱ = −log E_πe^{−𝒥} is the log normaliser of CJ1's (A).
  - CJ3's v^{dec} is CJ1's V^𝔊 beyond second order (preposterior on ℱ, not on a quadratic).
  - CJ3's λ⁰ and CJ1's κ_I are the **same place** (nats of belief into units of the act's objective).
  - CJ3 needs CJ1's predictable centre (CJ3-S1).
- **Typing.**
  - CJ4's (iii) nested query and CJ1's semi-modular learning copies are both auxiliary-copy terms. Under (iii) the learning copy's collapsed run likelihood must integrate a fast layer conditioned on F-free observes only, which **is** CJ4's shadow. One copy serves both, at one ×2 cost.
  - CJ4's seed repairs CJ1-S3 and CJ5-S2. CJ4-S2's restatement of the release applies to all three (X4).
- **His effect and structure.** CJ5's kernel (J2) is also what CJ2's own-versus-world precedence cannot resolve for effects that run through him (CJ2 Prop. 5(d) types them as world effects). A world edit committed for a change along CJ5's kernel is unidentifiable as such, which is worth a sentence in both.

### 9.3 Unity: count with each design in the join

Base: CJ1's tick and store. **Rules:** (R1) the tick (predict, joint condition, projection, with the act as a Gibbs tilt at a predictable centre); (R2) the priced commit. **Kinds:** (K1) a point of the carried family; (K2) the store.

| Design | Rules added | Kinds added | Condition |
|---|---|---|---|
| CJ1 | — (2 total) | — (2 total) | S2's repair (forgetting) and S3's (seed) add nothing; S1's repair enlarges K1 within one family |
| CJ2 | +1 (R2) | 0 | the array is a factor of the enlarged K1 (X1); otherwise +1 kind |
| CJ3 | 0 | 0 | with CJ1's predictable centre; as written +1 (the fixed point) |
| CJ4 | 0 | 0 | static judgment; the (iii) shadow is CJ1's learning copy; the seed vector is a record field |
| CJ5 | 0 | 0 | δ a persistent block (S1); the (A, C) cut is an η → 0 learning copy |
| CJ6 | 0 | 0 | reads; its drift replaces CJ1's J4 in R1's predict |
| **Join** | **2** | **2** | as above |

**Remaining named exceptions:**
- the projection's approximations: pruning (an e-projection, −log kept mass), the merge guard, the contraction clip, Gauss–Newton, and I(J; θ) where the family is not enlarged;
- predictable lags;
- the cross-world "off" form as a second term;
- perception offline.

`mourn.drains` "on" (CJ4's (M)) would be a mean-moving predict on a signature domain. At the binding default r_m = 0 it does not run, so it is not counted.

### 9.4 Strongest operation(s)
- **CJ1 as the host**, carrying the repairs listed in §9.3.
- **CJ5 and CJ6** are the strongest parts, in mathematical content.

---

## 10. Checks

| Id | What | Result |
|---|---|---|
| cj1_mix.py | two scalar blocks, N(0, I) prior, two configurations (weights ½) with regressors Z_J, noise 0.5, one observation; exact posterior on an 801² grid; KL to q(J)·N(θ₁)N(θ₂) moment-matched, decomposed | one component: 0.126 = I(θ₁; θ₂). Mixtures: 0.388 = 0.219 (I(J; θ)) + 0.134 + 0.036; 1.060 = 0.593 + 0.307 + 0.160; 1.001 = 0.656 + 0.124 + 0.222 |
| cj2_null.py | preceding cell: Gaussian mean, base N(0, 1), unit noise, learning; alternative: predictable mixture with base N(θ*, v); truth θ* in the preceding model; 400 ticks, 2000 runs; A = 20 | η = 1: P(sup S ≥ log A) = 1.000 (v = 0.01), 0.983 (v = 0.1), against 0.05. η = ½: 0.000 at θ* = 2; 0.996 at θ* = 3; 1.000 at θ* = 4 |
| cj4_rej.py | rejection sampler: proposal N(0, 1), acceptance exp(−0.4(z − 1.2F)²); y = 0.7u + 0.9F + e; instrument = first proposal's seed; n = 2·10⁵ | first stage 0.324; IV 0.705; naive slope 1.275 |
| by hand | CJ1 J1 (one component), J4(b), J5(b); CJ2 lemma, Prop. 1, 4, 7, ≺; CJ3 Props 2, 4, 5(a, b), 6(a), 7; CJ4 C1, Prop. K; CJ5 J1(a), J4, J6; CJ6 Thm F, (M), Lemma C(a), the H = 8 eigenvalue, (R) | as in §§3–8 |

---

## 11. Proposed slots for round CK (deepening)

1. **CK1. The carried family enlarged, written whole.**
   - CJ1's tick over a family whose parameter blocks may be conditioned on a categorical index (configuration of the heads a block emits through; CJ2's edit/start index), m-projected family-wise.
   - The error budget with I(J; θ) and non-Gaussianity, measured under p.
   - CJ6's variance-only drift as the one ageing predict, for every conjugate family (concentration relaxed, mean held; no windup).
   - The act at CJ1's predictable centre with CJ3's objective.
   - The count re-stated (target: 2 rules, 2 kinds).
2. **CK2. A valid structural test under a learning null.**
   - CJ2 with each preceding cell's regret and stay probability charged in the threshold, or with a reverse-information-projection or universal-inference denominator.
   - Prop. 5 (her own act before the world) proved as a comparison of regrets.
   - Δ_min at n_eff under drift.
   - D̄ read from the same calibration site as CJ1's η.
3. **CK3. Misspecification as one object.**
   - CJ1's sandwich η (variance inflation), CJ5's bias nuisance δ with τ² (a lifelong cap, with δ a persistent block), and CJ2's D̄ (a test margin) on one site.
   - When each is the right model of "her model is wrong", whether one subsumes the others, and how each ages under forgetting.
4. **CK4. Joint forgetting proved for the operation as run.**
   - CJ6's Theorem F with a provable smoothed interaction bound (the concentration route or space–time blocks) replacing the conjecture.
   - Joined with CJ1's projection error, CJ2's commits (Theorem P) and the variance-only drift.
   - One statement non-vacuous at eight heads, with slow heads' clock-spread term included.
5. **CK5. What the act releases, and the one instrument.**
   - CJ4's typing applied to CJ1's tick as run: the rejection sampler's seed vector typed ⊥ as the instrument for every command-type block (CJ5's (B, G), the echo gain, the command columns).
   - The release under K4 (iii) stated as the act's quantile, made finite by per-window aggregates.
   - The (iii) shadow identified with CJ1's learning copy.
   - No reading of K4 is decided.
6. **CK6. The act's guarantees with curiosity in.**
   - CJ3's rollout and long-run improvement restated for the objective actually minimised (𝒥 − v at a predictable centre).
   - Closure for the belief-feedback habit beyond linear-Gaussian stalks; ergodicity of that closed loop as an assumption or a result.
   - The single place κ_I = λ⁰ in one unit.
   - CJ5's kernel as zero information for the decision part.

---

## 12. Sources

As cited by the designers, plus the following from prior reading, not re-checked this round:
- Grünwald, de Heide and Koolen, *Safe testing*, JRSS B (2024): a Bayes factor is an e-variable for a composite null only with the reverse-information-projection null.
- Wasserman, Ramdas and Balakrishnan, *Universal inference*, PNAS 117 (2020): the split likelihood ratio against the null maximum-likelihood fit is an e-value under every null parameter.
- Kulhavý, *Restricted exponential forgetting in real-time identification*, Automatica 23 (1987); Hägglund (1983, directional forgetting); Åström and Wittenmark, *Adaptive Control* (estimator windup under exponential forgetting without excitation).
- Rebeschini and van Handel, *Comparison theorems for Gibbs measures*, J. Stat. Phys. 157 (2014) (block and space–time comparison).
- Carmona and Nicholls, AISTATS 2020 (two-stage η-SMI).
- Minka (2000), *Estimating a Dirichlet distribution* (moment matching on E[log π]).

No web search was needed for this critique.
