# CX1: Need as her own response mechanism. Each reader sees what reached her as observed data, never the fill. Likelihood readers drop the response mechanism, which is ignorable because she causes it. Design readers (age, exposure, jump mass, the hazard's labels) take it at their reference design through an exact Radon–Nikodym weight. Her tilted act law gives that weight in closed form, and it is 1 wherever the gates outside the reader's own are closed.

Designer CX1, round CX (widening; full pace), 2026-12-14. Slot (00-brief.md, CX1 row): *new field: missing-data theory (ignorability; missing at random and not at random; selection and pattern-mixture models). Need-shaped exposure as a missingness mechanism. One principle for what she may learn from where need took her: what she heard, what she filled in, how her blocks age and which are revised. Say when need-shaped exposure is ignorable, and what the operation must do when it is not.*

**Read (binding):**
- round CX's 00-brief.md and problem-core-operation.md;
- brief.md (Goal, Long-term goal, Principles 1–10);
- problem-internal-state-v2.md (the IS-9 constraints carried);
- constraints.md §1–3 with the 2026-12-01 annotations;
- report.md (the summary after round CW, Report 99 and the open-questions list);
- round CW: CW1 §§0–2 and 5–6 (the host), CW5 §§1–3 (the design this slot touches most), CW3 §2.3 ("On sampling");
- critic-CCW1.md (Z1–Z6, §11), critic-CCW2.md (§1.3, §10) and critic-CCW3.md (§2, §8, §14) on need-shaped exposure and the CX slots;
- CU6 §2.8 and CT2 §1.1 for the act sampler PT′ and its coupling identity.

**Independence.** I read no other round-CX design.

**Primary sources.** Three web searches this session; abstracts were seen and no full text was downloaded:
- Rubin (1976), whose result has two tiers;
- Kenward and Molenberghs (1998), on observed versus expected information under missing at random (MAR);
- Shimodaira (2000), on weighting under misspecification only.

Every other work is cited from prior reading and marked as such in §14.

**No validation.** Three equation checks are in /tmp/claude-0/cx1/ (checks.py → checks.out):
- a probability generating function identity;
- an importance identity on a random discrete law;
- a matrix identity.

None of them models her, a partner or a scenario.

---

## What this design is, in eight statements

1. **Need is a response mechanism, and she runs it herself.** The gates choose which sites are scored. Her emissions choose which part of another's signal reaches her sensors, and her acts choose which covariates the world's laws are fitted at. Missing-data theory treats all of these as one object, the response indicator R and its law.
2. **She causes her own missingness, so it is missing at random by causality (Prop. SELF-MAR).** What she does at t is a function of what had reached her before t and of her own uniforms. It cannot depend on a value that did not reach her. So relative to her full record, the missingness she causes is sequentially MAR, exactly and with no model.
3. **Rubin's two tiers sort the join's readers (Prop. SORT).** Under MAR and distinctness, the response mechanism can be ignored for likelihood and Bayesian inference. It cannot be ignored for inference about the sampling design itself. The join has readers of both kinds:
   - *likelihood readers*: beliefs, the evidence that conditions a block, the branch weights;
   - *design readers*: information age, exposure, jump mass and the hazard's labels.

   The first take need-shaped sites as they came. The second take them at a reference design.
4. **The reference design's weight is known exactly.** Her act law is an exponential tilt of the need-free basepoint. So the Radon–Nikodym derivative from the actual design to the design with the gates outside J closed is
   ω^J(u) = exp(Σ_{k∉J} μ_k Q_k(u)) · Z_μ/Z_{μ_J}.
   - It needs no learned model of how need samples, unlike CW5 §3.5's inverse-probability-of-censoring row.
   - It has the same support, so positivity holds.
   - It is bounded by exp(±Σ_{k∉J} μ_k Q̄_k) per tick.
   - It is exactly 1 when those gates are closed.
   - The sampler PT′ already estimates both factors without bias (§3.4).
5. **The fill is never data (Prop. FILL).** Learners book the observed information A^obs = A^com − A^mis (Orchard and Woodbury; Louis), never the curvature of a completed site. Beliefs may impute; satisfiers take observation only. This is CCW3's typing sentence, derived here rather than declared.
6. **Each block has a reference design given by its own sampling grammar (J_b).** J_b is the set of needs whose gate divides every declared site monomial of b. A block read at zero deficit with any ungated site type has J_b = ∅, which is CW5 exactly. A block that learns only under need ages on its own sampling design, so it no longer locks in (CCW3 S1 on CW5).
7. **When positivity fails, the statistic is typed missing, never extrapolated (Prop. POS).** CW1's envelope rule (outside the calibrated hull, the window is occluded) follows from this condition and is no longer a separate decision.
8. **Missingness not at random (MNAR) is reached only through coarsening, misspecification and the world's own hiding.** Each of these has a stated treatment:
   - the response pattern is entered as a covariate (pattern-mixture), at the resolution at which it selects;
   - misspecification of a likelihood reader is booked in A1, with Shimodaira's weighting as a row;
   - an unidentified exponential-tilt sensitivity δ on the fill is held at 0 (available-case missing values, ACMV, which is MAR) and reported as a read, never learned.

**What it adds to or replaces in the join.** It replaces three clauses with one: Clause ♮‴(d′) (class 2), (e) (intake reads observation) and CCW3's "learners book observed information". The new clause is (d″), the reader's design (§3.1). It also:
- settles Z3, where CW3's ignorability, CW5's cut and CW1's solo-window selection were each right in their own tier;
- removes the lock-in of gated-only blocks;
- gives an exact design weight for the recorded reading on occlusion (cell 𝔡, never set).

**Count:**
- 2 write rules and 2 kinds of state, unchanged;
- 0 new learned parameters;
- clauses: 3 → 1 apart;
- 1 stated corner added (the positivity corner, §4.6).

"Exact" means exact for the operation as written. "In law" means equality of expectations under the stated design. "Per path" means equality on every realisation.

---

## 0. The operation in one paragraph

Experience reaches her state only as *site messages*: a score, a curvature and a log score that a site contributes to a reader. CX1 is the one map that forms every site message:

  M_ϱ(s) = G_s(μ^{J_ϱ}) · ω^{J_ϱ}_{𝒟_ϱ(s)} · (u^obs_s, A^obs_s, ℓ^obs_s)   if ϱ is a design reader,
  M_ϱ(s) = G_s(μ) · (u^obs_s, A^obs_s, ℓ^obs_s)                          if ϱ is a likelihood reader,   (ODW)
  intake ← d(R_s y_s) at weight 1                                          if ϱ is a satisfier.

Here:
- (u^obs, A^obs, ℓ^obs) are the score, curvature and log score of the **marginal law of what reached her**, R_s y_s, at the reader's centre. They are never those of the completed site.
- G_s is the site's existing gate monomial. μ^{J} is μ with every gate outside J set to 0.
- ω^{J}_{𝒟} is the product of the per-tick design derivatives over the acts in the site's *design ancestors* 𝒟_ϱ(s). Which acts count is cell 𝔡 (§10). At the reference 𝔡 = 0, 𝒟 = ∅ and ω ≡ 1, so a design reader differs from a likelihood reader only in its gate factor.
- J_ϱ is the reader's reference pattern:
  - J_ϱ = J_b for a block's design statistics;
  - J_ϱ = all needs for a likelihood reader (its reference is the actual design, so the derivative is 1);
  - J_ϱ is absent for a satisfier, which is physics.

Everything the join does with messages stays as it is: (ONE)'s generalised-Bayes step, ℛ♯'s branches, the projection, the act and the commit. CX1 changes which message each reader receives. It adds no rule, because (ODW) is a row of rule 1's step, and no kind of state, because its only carried quantities are sub-sums of existing messages and, under cell 𝔡 > 0, one scalar log-ratio per open window per reference pattern in use.

**One-line forms.**

  reader kinds: likelihood {beliefs, block evidence, branch weights w, takeover}; design {τ_b, exposure, π_b, the hazard's labels and sites}; satisfier {intake w};   (KIND)
  reference pattern: J_b := {k : μ_k divides G_s(μ) for every declared site type s of b};   (REF)
  design derivative per tick: ω^J_t(u_t) = exp(Σ_{k∉J} μ_{k,t} Q̃_{k,t}(u_t)) · Z_{μ_t}(h_t)/Z_{μ^J_t}(h_t),  Z_m(h) = E_{π_hab(·|φ^♮)}[e^{−Σ_k m_k Q̃_k}];   (RN)
  observed message: A^obs = H^⊤R^⊤(RΣR^⊤)^{−1}RH,  u^obs = H^⊤R^⊤(RΣR^⊤)^{−1}(Ry − RHθ);   (OBS-MSG)
  age and mass: δτ_b = d_b^{−1} tr(K_b^{−1} Σ_s M^{design}_b(s)_A),  π_b as CW5's (HAZ^ν) with τ^ν ← τ_b;   (AGE^J)
  positivity: where the reference design charges a set that the actual or calibration design does not, the statistic on it is typed missing.   (POS)

Q̃_k is need k's tilt in the act's cost: Q_k[p^∅] plus its share of the order-1 and union pieces, as CW1 §2.8 writes it.

---

## 1. The field, in what this design uses of it

**The setting (Rubin 1976; Little and Rubin, prior reading).**
- The full data are Y. The response indicator R says which parts are observed. The data the analyst holds are (Y_obs, R).
- The joint law is p(Y, R | θ, φ) = p(Y | θ) p(R | Y, φ). This is the *selection model* factorisation (Heckman 1979, prior reading).
- The *pattern-mixture* factorisation (Little 1993, prior reading) is p(Y | R, θ_R) p(R | φ).

**The three mechanisms:**
- missing completely at random (MCAR): R ⫫ Y;
- missing at random (MAR): p(R | Y, φ) = p(R | Y_obs, φ);
- missing not at random (MNAR): neither holds.

**Rubin's two tiers** (abstract seen; Harvard DASH record and the 1975 ETS bulletin):
- (T1) For likelihood and Bayesian inference about θ, the process can be ignored if the missing data are MAR and φ is distinct from (a priori independent of) θ. These are the weakest general conditions.
- (T2) For sampling-distribution inference, MAR is not enough. The observed data must also be "observed at random", and the inferences are conditional on the observed pattern.

**Information under MAR (Kenward and Molenberghs 1998; abstract seen).**
- The observed information matrix is valid for frequentist inference under MAR.
- The expected information computed by ignoring the mechanism is biased. It is valid only under MCAR.
- So *how much has been learned*, measured from the observed curvature, is correct under MAR. *How much would be learned*, measured from the design's expectation, is not.

**The missing-information principle (Orchard and Woodbury 1972; Louis 1982; prior reading).**
- Observed information = complete information − missing information.
- The observed score is the expected complete score given what was observed (Fisher's identity).
- An imputation used as data reproduces the score but overstates the curvature.

**Sequential designs.**
- When R_t depends only on the observed past, the design is adaptive. The selection factor then drops from the likelihood (T1), while design-based statements need the design's probabilities (Horvitz and Thompson 1952; Robins, Rotnitzky and Zhao 1994; prior reading).
- With known propensities, inverse-probability weighting is exact by design and needs no model of the outcome.

**Misspecification and covariate shift (Shimodaira 2000; abstract seen).**
- Under misspecification, the best weight on the log-likelihood is the density ratio of the target covariate law to the sampled one.
- Under correct specification, the unweighted likelihood is asymptotically optimal.
- So reweighting is needed only for misspecification, and it costs variance.

**Identification under MNAR (Molenberghs, Michiels, Kenward and Diggle 1998; Scharfstein, Rotnitzky and Robins 1999; Molenberghs et al. 2008; prior reading).**
- A pattern-mixture model is identified only by a restriction, for example:
  - CCMV, the complete-case restriction;
  - NCMV, the neighbouring-case restriction;
  - ACMV, the available-case restriction, which is equivalent to MAR for monotone patterns.
- An exponential tilt δ of the missing values' law is not identified from the observed data: every MNAR model has an MAR counterpart that fits equally well. So δ is a *sensitivity parameter*, reported and never estimated.

**Positivity (overlap).** A design-based statement about a target design is identified only where the sampled design charges every set the target charges.

These are the whole toolkit. The design below uses each piece once.

---

## 2. Objects and shapes

| Symbol | Shape | What | Status |
|---|---|---|---|
| s, y_s, H_s, Σ_s | site; ℝ^{n_s}; ℝ^{n_s×d_b}; S^{n_s}_{++} | a site of block b: its full-data value, its linearisation at the reader's centre, its noise | exist (join's (ONE), ℛ♯'s (STEP)) |
| R_s | an orthogonal projector in Σ_s's metric, or 0 | the response operator: which part of y_s reached her. Occlusion's P_W and S_b, an unscored window (R = 0), a window typed occluded by EDGE | exists as (INV)/(OBS)'s split; named here |
| G_s(μ) = Π_kμ_k^{R_{sk}} | scalar | the site's gate monomial | exists |
| μ^J | ℝ^K | μ with μ_k ← 0 for k ∉ J | formula |
| J_b | subset of needs | the block's reference pattern (REF) | structural; read off the declared wiring; changes only at a commit |
| kind(ϱ) | {likelihood, design, satisfier} | the reader's tier (KIND) | structural, by Rubin's tiers |
| π_t(u) = π_hab(u \| φ^♮_t)e^{−Σμ_kQ̃_k(u)}/Z_{μ_t} | a law on acts | her act law (PT′ draws it exactly) | exists |
| ω^J_t | scalar ≥ 0 | the per-tick design derivative (RN) | formula; under 𝔡 > 0 only |
| 𝒟_ϱ(s) | a set of ticks | the site's design ancestors (cell 𝔡) | structural; ∅ at the reference |
| Λ^J_W | scalar per open window and pattern in use | Σ_{t∈𝒟} log ω^J_t, a running sum | a fast statistic of 𝒬⁺, under 𝔡 > 0 only |
| δ | scalar per reader | the MNAR tilt of the fill | **structural at 0**; its sensitivity is a read |

There are no new learned parameters.

---

## 3. The operation

### 3.1 The clause that replaces (d′), (e) and the learner sentence

> **(d″) The reader's design.**
> - *Every reader takes what reached her as observed data, and never the fill.*
> - *A likelihood reader drops the response mechanism. It is class 2 if its estimand is defined in a never-needy life.*
> - *A design reader takes its sites at its reference design P^{J_b} through the exact derivative dP^{J_b}/dP over its design ancestors. Where P^{J_b} charges what the actual or calibration design does not, the statistic is typed missing.*
> - *A satisfier takes observation only, at weight 1.*

Here is how the old clauses map onto (d″):
- Clause (e), *intake reads only the data share*, is its satisfier row.
- CCW3's sentence, *learners book only observed information*, is its first line read for learners.
- (d′), *estimand defined and sites weighted as in a never-needy life*, splits by tier:
  - the estimand half stays with likelihood readers, where weighting is not needed under correct specification (T1);
  - the site-weight half goes to design readers, where it is needed (T2) and is now exact.

### 3.2 Observed messages (OBS-MSG)

For a linear-Gaussian site y = Hθ + n, n ~ N(0, Σ), with Ry observed:
- the observed-data log-likelihood is that of Ry ~ N(RHθ, RΣR^⊤);
- its curvature is A^obs = H^⊤R^⊤(RΣR^⊤)^{−1}RH;
- its score is u^obs = H^⊤R^⊤(RΣR^⊤)^{−1}(Ry − RHθ).

For a non-Gaussian site, ℛ♯'s Fisher-scoring step takes the same marginal: the expected complete score given Ry, and the expected Fisher information of Ry.

**Why not the completed site.** Fill the missing part at its conditional mean under the current centre θ̂, and take the complete message.
- The score is the same at θ̂ (Fisher's identity).
- The curvature is A^com = H^⊤Σ^{−1}H ⪰ A^obs.
- The excess is the missing information A^mis = A^com − A^obs ⪰ 0.

With independent noise per coordinate, A^mis is exactly the curvature of the missing coordinates (check C3). With correlated noise it is the Schur-complement form of the same identity.

In the scalar i.i.d. case with occluded fraction f, the completed site books 1/(1 − f) times the true information: 1.25×, 1.67× and 2.50× at f = 0.2, 0.4 and 0.6. That reproduces CCW3's X2 as an identity, not as a simulation.

**In the join.** His part's observed message is the data share's: R = S_bP_W on in-envelope windows and R = 0 on windows typed occluded. The prior share (I − S_bP_W)ŝ_b is a fill. It reaches beliefs (class 1) and no learner, satisfier or clock.

### 3.3 The reference pattern (REF) and why it comes from the site grammar

A design statistic answers one question: *how much would the self that this block serves have seen?*

**Positivity decides which self that can be.**
- If every declared site type of b carries the factor μ_k, then under any design with μ_k ≡ 0 the block has no sites at all. A design statistic referred to that design is the prior, forever. That is CCW3's lock-in (X1: π = 0 exactly at q = 0).
- The reference must therefore charge the block's own sampling support. So J_b holds exactly the needs whose gate divides every site monomial of b.

**Three cases:**
- **b has at least one ungated site type.** J_b = ∅ and the reference is the never-needy design. Gated sites enter b's design statistics with G_s(μ^∅) = 0. This is CW5's need-free clock, recovered as the J = ∅ case.
- **b is reached only under need k.** J_b = {k}. Its age, exposure and labels count sites at weight G_s(μ^{{k}}): sites gated by k count, and sites gated by any other need do not.
- **b is reached only under k and l jointly.** J_b = {k, l}, and so on up the lattice.

J_b is structural. It is computed from the wiring the commit declares, never from data, so it is not itself need-shaped. When a commit edits b's site types, J_b is recomputed and b's design sub-sums are re-booked from the stored messages, as CW5 §3.2 re-books.

### 3.4 The design derivative (RN), and why it is exact here

**Per tick.** The act law is the tilt π_t ∝ π_hab(· | φ^♮_t)e^{−Σ_kμ_kQ̃_k}. The basepoint is the same for every J, and so is the feasibility acceptance on the plant. Write π^J_t for the same law with μ replaced by μ^J. Then

  dπ^J_t/dπ_t (u) = e^{Σ_{k∉J}μ_kQ̃_k(u)} · Z_{μ}/Z_{μ^J}.

It has four properties:
- E_{π_t}[ω^J_t f] = E_{π^J_t}[f] for every f (check C2: residual 0 to machine precision; E_π[ω] = 1).
- **Support.** The tilt is finite wherever π_hab is positive, so π^J_t ≪ π_t and π_t ≪ π^J_t. Positivity holds at the act level for every J.
- **Bound.** Q̃_k ∈ [0, Q̄_k], so |log ω^J_t| ≤ Σ_{k∉J}μ_{k,t}Q̄_k (check C2). It is smooth in μ, with no jump at satiation. That is compatible with CW6's certificate and CCW1's Z1 smooth gate.
- **Unit.** If μ_{k,t} = 0 for every k ∉ J, then ω^J_t ≡ 1 identically.

**Over a history.** The world's kernels are the same under P and P^J, because they are the same world. So the likelihood ratio of a path is the product of the act factors (the per-decision identity; Precup, Sutton and Singh 2000, prior reading):

  dP^J/dP |_{𝓕_t} = Π_{τ≤t} ω^J_τ(u_τ).

P^J here is a well-defined design: *every act is drawn from π^J at the basepoint the join actually carries*. The twin's own commands u^♮ are one draw of P^∅ on the shared uniforms (CT2's coupling identity). The policy reads (record, uniforms), and the uniforms are exogenous. So the identity is the standard off-policy one, with no model of the world.

**Estimating Z without a learned block.** PT′ draws from π by Poisson thinning: N ~ Poisson(c_t), marks X_n with mean Q̃, acceptance Π_n(1 − X_n/c_t). Two unbiased estimators come from the same machinery (check C1, a probability generating function identity):

  E[Π_{n≤N}(1 − X_n/c)] = e^{−Q̃},   E[Π_{n≤N}(1 + X_n/c)] = e^{+Q̃}.

- The thinning product on an independent draw from the basepoint of π^J estimates Z_μ/Z_{μ^J} = E_{π^J}[e^{−Σ_{k∉J}μ_kQ̃_k}] without bias. The draw is π_hab for J = ∅, or CU6's per-need draw for J = {k}.
- The boosting product on the accepted act estimates e^{Σ_{k∉J}μ_kQ̃_k(u)} without bias.
- The two are independent given the basepoint, so their product is an unbiased, non-negative estimate of ω^J_t.
- If the act step computes Q̃ exactly at the accepted act, the second factor is exact.

The estimate has finite variance, e^{2Q̃ + E[X²]/c} for the boosting factor. It adds no stored quantity.

**Design ancestors (cell 𝔡).** Which acts' factors a site carries is the place of a recorded reading (§10):
- 𝔡 = 0, the reference: 𝒟 = ∅, ω ≡ 1. Design readers differ from likelihood readers only by G_s(μ^{J}). The join with CW5's clock is this cell, extended to J_b.
- 𝔡 = 𝒲, own sensors: 𝒟(s) is the acts whose emission overlaps s's span, including the declared echo tail L. The factor corrects which part of the world reached her, given the world's past. His responses to her past acts stay world, as Prop. N‴ has them.
- 𝔡 = ∞, the full design: 𝒟(s) = every act before s. The factor corrects every design effect, in law, for every functional. Its variance is E_P[(dP^J/dP)²] = exp(Σ_τ D₂(π^J_τ‖π_τ)), where D₂ is the Rényi-2 divergence per tick (check C2, the per-tick identity). This is exponential in need-time.

### 3.5 What each reader receives

| Reader | Tier | Message | Need's route |
|---|---|---|---|
| beliefs (p, p⁰, p^∅), π^♮/π^φ coordinates, the lift x^b | likelihood | observed message plus the fill from the reader's own law at δ = 0 (ACMV) | samples evidence (allowed) |
| block evidence: ℛ♯'s (STEP), (EV♯), branch weights w, takeover | likelihood | G_s(μ)·observed message | samples evidence (allowed; T1) |
| block design: τ_b, exposure, injected mass π_b | design | G_s(μ^{J_b})·ω^{J_b}_𝒟·A^obs | removed at reference J_b (in law under 𝔡 > 0; per path for gate factors) |
| hazard ψ_j: labels w^{J}, exposure and events, the retired branch while a label is open | design | CW5's ν machinery with ν ← J_b and site weights as above | as above |
| intake w (both body runs) | satisfier | d(R_s y_s), weight 1 | occlusion lowers it, never raises it (O‴) |
| the room family's order and envelope (commit) | likelihood (order); design (envelope) | priced evidence on observed residuals; hull by (POS) | see Prop. POS |
| L1 (the room path) | likelihood | own-voice residual, observed | — |

**Why the hazard is a design reader in its labels as well as its axis.** The hazard's datum is events per unit of reference age. If the events were labelled from the actual evidence G_s(μ) while the axis counted G_s(μ^{J}), need would add detections without adding age. Events and exposure must be measured on the same design. So the label is CW5's need-odds machinery with ν read as J_b: w^{J}, the retired branch and R4′. That is not one more device. It is the same (ODW) row applied to the label's sites.

---

## 4. Propositions

### 4.1 Prop. SELF-MAR (the missingness she causes is MAR by causality)

Let 𝓡_t be her full record up to t:
- every observed share;
- her emitted acts;
- the gates as computed;
- her uniforms.

Suppose:
- (R-closed) the record contains every input her act reads;
- (R-lat) her emission at t is drawn before the samples it occludes are read.

Then for every site whose response R_s is set by her (gates, occlusion, scoring, reactivation):

  p(R_s | y_s, 𝓡_{t_s−1}) = p(R_s | R_sy_s, 𝓡_{t_s−1}),

that is, sequential MAR relative to 𝓡. Moreover, the response's law depends on no parameter of any world law except through 𝓡 (an adaptive design).

*Derivation.*
- R_s is a function of her acts and gates up to t_s and of her uniforms.
- Gates are the body program run on (her acts, the observed intake, time), and her acts are drawn from π_t, a function of the carried point (itself a function of 𝓡) and of fresh uniforms independent of the world.
- By (R-lat) and (R-closed), no value that failed to reach her enters any of these.
- φ, the selection's "parameter", is her own program and blocks. The blocks are estimates, which are functions of 𝓡, not world parameters. So distinctness holds with respect to the world's θ. ∎

**The point.** The only missingness that can be MNAR relative to her full record is missingness the *world* causes: what another party withholds, for reasons correlated with its content. That is not need-shaped exposure. The rest of this section shows how need-shaped exposure nevertheless becomes non-ignorable for a particular reader, which happens in exactly four ways.

### 4.2 Prop. SORT (when need-shaped exposure is ignorable)

Take reader ϱ with conditioning set 𝓒_ϱ ⊆ 𝓡.

**(a) Likelihood readers.** Need-shaped exposure is ignorable for ϱ's posterior iff:
- (a1) **resolution:** 𝓒_ϱ contains her emissions at the resolution at which they set R. For a site of another's law, this is Clause ♮‴(a), her acts entering as emitted, read at the mask's resolution, together with the occlusion pattern, which W‴ already places in the world record;
- (a2) **specification:** ϱ's law is correctly specified given 𝓒_ϱ. Its memory order is enough that y_s ⫫ (𝓡 ∖ 𝓒_ϱ) | 𝓒_ϱ, θ_ϱ for the parts of 𝓡 that the gates read.

Under (a1)–(a2), the selection factor is constant in θ_ϱ, and the posterior from observed messages equals the selection-model posterior.

**(b) Design readers.** Need-shaped exposure is ignorable for a design statistic iff the design derivative to its reference is 1 on its sites. At the reference cell this holds for a site iff G_s(μ^{J_b}) = G_s(μ), that is, iff no gate outside J_b is open on it. Otherwise the derivative is applied.

**(c) Every reader.** The fill is never ignorable as data (Prop. FILL).

*Derivation.*
- (a) is T1 applied to the SELF-MAR factorisation restricted to 𝓒_ϱ. If (a1) fails, R carries information about y^mis beyond 𝓒_ϱ through the act that set it. If (a2) fails, the gate, a function of older parts of 𝓡, carries such information through the dependence the law omits. Either way MAR fails *relative to ϱ*, though it holds relative to 𝓡.
- (b) is T2. An age or exposure is a statement about the sampling distribution, valid only at the design that defines it (Kenward and Molenberghs: under MAR, expected-information statements need MCAR).
- (c) is §3.2. ∎

**The four routes from MAR to non-ignorability, and what (ODW) does about each:**

| Route | Where | What (ODW) does |
|---|---|---|
| coarsening (a1 fails) | a law conditioning on her emission more coarsely than the mask selects | the occlusion pattern enters 𝓒_ϱ as a covariate at the mask's resolution (pattern-mixture; §5.2). It is world record under W‴, so it is admissible |
| misspecification (a2 fails) | any block whose order or covariates are short | booked in A1, as CW3 books it; row: Shimodaira's weight at 𝔡 = ∞ (§10) |
| design statistics | τ, exposure, π, the hazard's labels | the reference derivative |
| fill as data | learners, clocks | the observed message |

### 4.3 Prop. FILL (the missing-information principle in the join)

For every learner and every clock:
- the curvature booked is A^obs;
- the score is the observed score;
- the information age advances by d^{−1}tr(K^{−1}A^obs) at most.

The completed-site message gives the same mean at the current centre and books A^mis ⪰ 0 too much (check C3). Need tilts occlusion, so this would make blocks stiffer and older in proportion to how much she sounded. That is CCW3's S2 on CW1 and its S2 on CW2, now closed by the same clause that types intake. ∎

### 4.4 Prop. DE (design equivalence)

Let F_b be any linear statistic of b's design messages: its age increment sum, its exposure on an interval, or a hazard score summed over intervals at fixed ψ.
- At cell 𝔡 = ∞: E_P[F_b] = E_{P^{J_b}}[F_b^{ref}], where F_b^{ref} is the same statistic computed unweighted under the reference design.
- At 𝔡 = 𝒲: the same holds conditionally on the world's past, for the selection of what reached her.
- At 𝔡 = 0: the same holds for the gate factors, and per path given the record.

*Derivation.*
- Linearity, plus the identity E_P[(dP^J/dP)·g] = E_{P^J}[g] on 𝓕_{t_s} for each site term (§3.4).
- The age is a sum of non-negative weighted curvatures, so it stays monotone in t. It remains a valid clock, and CW5's telescoping of injected mass holds on it unchanged. ∎

**What DE does not give.** Equality *per path* of anything nonlinear in the messages: the block's posterior, its takeover times, or the reset of its age at a takeover. See Prop. NP.

### 4.5 Prop. NP (no per-path need-freeness for a reader of need-shaped sites)

Suppose a reader's state is a non-constant function of sites whose presence or value depends on the gates. Then it cannot equal, on every path, the same reader in a never-needy life fed by that life's own record. The exception is the coincidence set: sites present with equal values in both records, such as Clause AG's agreement set 𝒜 and sites she does not influence.

*Derivation.* The two records differ on a set of positive probability. A non-constant function of the record separates them. ∎

**What it settles.**
- CW5's "need-free per path" statement (Prop. NF(a)) is true under the line's *same-record* convention: occlusion counted as world (W‴), with the comparison made with the actual record held fixed. Under that convention a per-path statement means "the update does not read μ given the record", and the gate factor G_s(μ^{J}) supplies that exactly.
- The act factor ω can never be per path. It is the in-law answer for those who do not count her acts' effect on her own sensors as world.
- CCW1's S1 on CW5 (resets at takeovers that need drove: mass 0.027 against 0.42) is an instance of NP. A takeover is a likelihood event, so its being driven by gated evidence is allowed by T1, by the line's "need may sample evidence", and by SORT(a).
- What SORT forbids is need entering the *design* statistic between believed changes, and DE removes that. CX1 therefore records S1 as a property of the tier, not a defect. The reset is evidence. The mass per unit of reference age is design.

### 4.6 Prop. POS (positivity: reweight where identified, type missing where not)

**(a) Act level.** For every J, π^J_t and π_t are mutually absolutely continuous (§3.4). So no design reader of a site whose response her acts set ever meets a positivity failure at the act level.

**(b) Gate level.** G_s(μ^J) ≤ G_s(μ) for monomials with μ ∈ [0, 1]^K. The reference charges no site the actual design does not. Removal (derivative 0) is always identified. Addition is never needed.

**(c) Calibration level.** A statistic fitted on one design and applied on another is identified only on the support of the first. Outside it, the statistic is typed missing:
- CW1's EDGE(c), where windows with emission outside the solo-window hull are occluded, is this rule;
- CW2's leak extrapolated beyond her solo voice (CCW1's 14× under-prediction) is its violation.

So the envelope is no longer a separate decision. Wherever a learned map is applied to the room's emissions, the same rule types the region outside its calibration support as missing.

**(d) The positivity corner (stated).** Suppose a block is read at zero deficit and all of its declared site types are gated (J_b ≠ ∅). Its never-needy reference is the prior, which positivity cannot identify. (REF) refers it to its own sampling design instead. Its revisability then carries J_b's past intensity, read at zero deficit. This is the price of not locking it in. It is empty for every block with an ungated site type, and it is listed as an exception (§7).

*Derivation.* (a) and (b) as stated. For (c), IPW and Shimodaira's weight need the target to be absolutely continuous with respect to the sampled law; outside the support the ratio is undefined. (d) by (REF). ∎

### 4.7 Prop. Z (IS-9, per need)

At the present tick, suppose μ_{j,t} = 0.
- **Likelihood readers.** Need j does not appear in any present message, because G_s(μ_t) has no μ_j factor alive. Its past enters only through the record, which is class 1, the world and class 2 as before.
- **Design readers with j ∈ J_b.** The block is read only under j's gate, so its effect on the act is zero at μ_j = 0 by the gate.
- **Design readers with j ∉ J_b.** The gate factor removes j from every site, now and past. Under 𝔡 > 0, ω^{J_b} removes j's tilt in law. At μ_j ≡ 0 over the design ancestors, its factor is exactly 1.

At every-need satiation, every design derivative is 1 and every message is the likelihood reader's. The operation adds nothing that is not zero at zero deficit. Its continuity in μ (§3.4) means no new jump at satiation. ∎

### 4.8 The MNAR sensitivity (a read, never a block)

**The setting.** For a belief reader that fills, write the fill under pattern r as

  p_δ(y^mis | y^obs, r, 𝓒) ∝ p(y^mis | y^obs, 𝓒) · e^{δ^⊤y^mis}

(exponential tilting; Scharfstein, Rotnitzky and Robins 1999). At δ = 0 this is ACMV, equivalent to MAR.

**Why δ is held at 0.**
- δ is not identified from her life. By Molenberghs et al. (2008), every MNAR fit has an MAR twin with the same fit to the observed data.
- So any learned δ would be a prior with no data behind it. It is held at 0 as a structural choice.
- The fill then comes from the reader's own law at the same covariates, which is congenial with the analysis in Meng's (1994) sense.
- At δ = 0 the fill depends on the pattern only through the covariates. Because the pattern is need-shaped, any δ ≠ 0 would be a constant through which need moves beliefs.

**The read.** For Gaussian beliefs, ∂E_δ[y^mis]/∂δ|_{δ=0} = Cov(y^mis | y^obs, 𝓒). It is reported per reader, never fed back, and Clause NT applies.

**Scope.** It bounds how far beliefs would move if the world's own hiding, not hers, were content-correlated.

---

## 5. The slot's four questions, and round CW's three principles as special cases

### 5.1 The answers

| The slot asks | CX1's answer | Tier | Exact in |
|---|---|---|---|
| **what she heard** | intake takes R_sy_s at weight 1. Occlusion lowers intake and never raises it | satisfier | per path (O‴'s corner as stated) |
| **what she filled in** | beliefs take the fill at δ = 0 (ACMV). Learners, satisfiers and clocks never take it | likelihood (beliefs); excluded elsewhere | per path |
| **how her blocks age** | τ_b advances by the observed curvature of b's sites at the reference pattern J_b, times ω under 𝔡 > 0 | design | per path in the gate factor; in law in the act factor |
| **which blocks are revised** | jump mass on τ_b by CW5's (HAZ^ν) with ν ← J_b. Hazard labels and exposure on the same design. Takeover is evidence | design (mass, hazard); likelihood (takeover) | as above |
| **when ignorable** | for likelihood readers: (a1) resolution and (a2) specification. For design readers: when no gate outside J_b is open on the site (and ω = 1 under 𝔡 > 0) | — | Prop. SORT |
| **what to do when not** | coarsening: the pattern as a covariate. Misspecification: A1 (row: weight). Design: the exact derivative. Positivity failure: type missing. Fill: observed information only. World-caused MNAR: a δ-read | — | Props. SORT, FILL, DE, POS |

### 5.2 Selection model and pattern-mixture, both inside the join

- **The selection-model reading** is (ODW) itself: p(y | θ)·p(R | y, φ), with the second factor known (her program) and dropped where SORT(a) holds.
- **The pattern-mixture reading** is already in the join, unnamed.
  - The window-union pieces κ^{(U)} and CW6's labels are the components of p^∅'s drafts split by pattern, where the pattern is the set of needs open at a differing turn.
  - Clause AG's agreement set 𝒜 is the complete-case pattern. Treating 𝒜's drafts as the twin's is CCMV, the complete-case identifying restriction.
  - The union pieces, acting only at c_□ = 1, are the pattern-specific components, which are read only under their own pattern's gates.
  - So the join's draft typing is a pattern-mixture model with CCMV. CX1 adds nothing there and names it.
- **SORT(a1)'s repair is the pattern-mixture move for blocks.** A law that conditions on the occlusion pattern at its resolution identifies p(y^obs | r). Its fill is then identified by ACMV.

### 5.3 Round CW's three principles, recovered

| Design | What it did | What it is in CX1 |
|---|---|---|
| CW3 §2.3 | keeps need-shaped windows as write-copy sites, by Rubin's ignorability; books misspecification in A1 | SORT(a) for likelihood readers: correct, in its tier |
| CW5 | cuts gated exposure from the age, the mass and the hazard | the design tier at 𝔡 = 0 with J_b = ∅ for every block. Correct in its tier, but wrong for gated-only blocks (lock-in, CCW3 S1), which (REF) repairs |
| CW1 | cuts gated exposure from the hazard only; selects the room family on solo windows | its hazard cut is half of the design tier (the age is left actual, CCW2's contradiction). Its solo-window selection is a likelihood reader (the order) plus a positivity rule (the envelope). Both are admissible by SORT(a) and POS(c), with misspecification in A1 |

**CCW1's Z3 asked for one principle.** It is Rubin's: *ignorable for likelihood under MAR and distinctness; not ignorable for the design*. With it:
- CCW1's dilemma, (d′)'s site-weight half everywhere or design ignorability everywhere, is a false choice: each half holds in one tier;
- CCW2's requested sentence ("ignorable for evidence under correct specification; the need-free clock for the prior over change") is SORT(a) and SORT(b) in one clause;
- CCW3's two typing sentences (§8.1, intake and learners) are (d″)'s first and last lines.

---

## 6. What the operation can do that the join cannot, and the reverse

**What CX1 can do that the join (CW1 with CW5's clock) cannot:**
1. **Give one derived principle for every need-shaped exposure**, with its reason (SELF-MAR, then Rubin's tiers). The join has three principles in conflict (Z3).
2. **Keep blocks that learn only under need revisable.** In the join, their need-free age is 0 and their mass is 0 at q = 0. In CX1 they age on their own sampling design.
3. **Never count a fill as data in any learner or clock** (Prop. FILL). In the join, CCW3's S2 is still open as a separate repair.
4. **Remove need's design effect on age and revisability in law, exactly and with no learned block.** This is cell 𝔡 > 0, using her own tilt. The join has no instrument for the strict reading of occlusion on design statistics. CW5 §3.5 rejected IPCW only because it assumed the propensity had to be learned.
5. **Derive the envelope rule** (POS(c)) and its general form for any calibrated map, so a calibrated leak bound is never extrapolated.
6. **State what is not identified, and report it as a read:** the δ-sensitivity of the fill, the effective sample size of design weights under 𝔡 > 0, and the positivity corner.

**What the join can do that CX1 cannot:**
1. **Per-path statements for design statistics under the strict reading.** CX1 offers only the in-law statement there (Prop. NP shows nothing does better). At 𝔡 = 0, CX1 inherits the join's per-path statements under the same-record convention, no more.
2. **Build state.** CX1 is a typing of the messages through which experience writes state. It adds no expressivity about the world: no new representation, no new dynamics. Everything the join represents is still represented by the join.
3. **Statistical efficiency at 𝔡 = ∞.** The join's unweighted design statistics have the variance of the actual design. CX1's have that variance times up to exp(ΣD₂). That is why 𝔡 = ∞ is a row, not the reference.
4. **A clean count of the positivity corner.** The join has no such corner, because it locks those blocks instead.

**Entering the join.**
- (ODW) is a row of rule 1's step: a typing of which message each reader takes. That is 0 rules.
- J_b and kind(ϱ) are structural declarations read off the wiring. The design sub-sums are CW5's ν sub-sums with ν ← J_b, the same number of fields per block. Λ^J_W, under 𝔡 > 0 only, is a fast scalar statistic of 𝒬⁺. That is 0 kinds.
- It replaces (d′), (e) and CCW3's learner sentence with (d″). It adds the positivity corner as a stated exception.

---

## 7. The count

| Item | Before (CW1 with CW5's clock and CCW3's repair) | With CX1 |
|---|---|---|
| write rules | 2 (tick, commit) | 2 |
| kinds of state | 2 (a point of 𝒬⁺; the store) | 2 |
| learned parameters added | — | 0 |
| typing clauses on need-shaped exposure | 3 apart: (d′), (e), learners-observed | 1: (d″) |
| fields per block for the design side | CW5's: τ^ν, τ^ν_∘, w^ν, retired branch, τ^{f,ν}_ℓ | the same fields, indexed by J_b instead of ν |
| stated corners | occlusion, edge, body, plant carry, context window | the same, plus the positivity corner (empty for every block with an ungated site type) |
| reads | — | δ-sensitivity; ESS of the design weights (𝔡 > 0); per-block J_b |

**Exceptions.** Taking the round's convention (8 folded, 14 apart), CX1 changes the apart count by −2 (three clauses into one) and +1 (the positivity corner), so −1 net. The folded count is unchanged, because the three clauses already folded into Clause ♮‴. I give the net effect only. The full clause table is CX6's to write.

---

## 8. Against existing operations, in the original

**Softmax attention.**
- Attention weights are a Radon–Nikodym derivative: α_i = e^{q·k_i}/Σ_je^{q·k_j} is dP^q/dP^unif of a Gibbs tilt over keys.
- Need's act law is the same kind of object: a Gibbs tilt of the habit over acts. In the brief's terms (need-conditioned attention, motivational salience), need *attends over acts*, and the exposure it creates is an attention-shaped sample of the world.
- (RN) is the exact inverse of that attention: dP^{J}/dP. It is applied only where a statistic must describe the design rather than the world, and its normalizer comes from the sampler.
- Attention can compute ω only if the keys carry the act's cost and the query carries μ. Its output would then carry need into every reader. Attention has no tiering and no unit-at-satiation guarantee for downstream statistics.

**Linear attention.** It has no normalizer, so it cannot form a Radon–Nikodym derivative. The Z-ratio is exactly the part it drops.

**State-space models (S4, Mamba).**
- S4's clock is fixed. Mamba's selective step Δ_t = softplus(Wx_t) is a learned clock driven by content.
- Under need-shaped inputs, Mamba's clock becomes need-shaped, which is the exact defect this slot addresses. Nothing in it is tied to a known sampling law, so it cannot be corrected.
- (AGE^J) is an information-driven clock with a design correction: the selective step, with selection undone where it describes the design.

**Fast weights and delta-rule memories.** The write strength β_t is learned, or fixed, on the stream as sampled. A memory written under need-shaped sampling converges to the sampled distribution's fixed point. That is right for likelihood (T1) only if the memory's law is correct, and it is never right for design statistics. These memories have no tier.

**Memory networks and NTM.** They address by content and write by content. Their write statistics (usage, allocation, recency) are design statistics taken on the need-shaped stream. In CX1's terms they take the design tier at J = all needs, the actual design.

**Hopfield networks (classical and modern).** Pattern strength grows with exposure frequency, so exposure-shaped sampling sets the energy landscape directly. Modern Hopfield retrieval is attention, as above.

**Predictive coding and active inference.**
- Attention as precision (Feldman and Friston 2010, prior reading) raises the learning rate on attended, that is need-sampled, channels. So confidence grows fastest where need looked.
- Under SORT, raising *evidence* weight by need is a likelihood-tier tempering. It is not a response mechanism, and it is not ignorable. The line already forbids it (need never biases an expectation, and precision changes are location-free).
- Active inference's epistemic sampling is ignorable for its Bayesian updates by T1, which is correct. But its volatility and forgetting parameters (for example the volatility levels of the hierarchical Gaussian filter, prior reading) are learned on the sampled stream. That is a design statistic in the design tier with no correction. CX1 supplies that correction.

**Closest prior work:**
- **Off-policy evaluation.** Per-decision importance sampling (Precup, Sutton and Singh 2000), Retrace (Munos et al. 2016) and V-trace (Espeholt et al. 2018) truncate the same product, all from prior reading. (RN) is exactly the per-decision ratio. What differs is that the target policy here is the same agent with some gates closed, at the basepoint it carries, so positivity and the per-tick bound come from the tilt's form, not from truncation.
- **IPCW** (Robins and Finkelstein 2000) and survey design (Horvitz–Thompson). These are known-propensity versions in the design tier.
- **Covariate shift** (Shimodaira 2000; Sugiyama, Krauledat and Müller 2007). This is the misspecification row.
- **Inference after adaptive designs** (Hadad et al. 2021; Zhang, Janson and Murphy 2020; prior reading). Adaptive designs are ignorable for the likelihood and need the design for sampling-distribution statements. This is SORT(a)/(b) in the bandit setting.
- **Missing data in state-space models** (Shumway and Stoffer 1982, prior reading). This is (OBS-MSG) inside a Kalman filter.

**What is claimed as new (narrowed):**
- (i) Rubin's two tiers used as the *typing of readers inside one state operation*. Likelihood readers stay unweighted, so the weights never enter the tick's contraction. Design readers carry the weights.
- (ii) The agent as her own response mechanism, with its law known exactly from an exact tilt sampler. The design ratio is then model-free, has full support, and is unit at satiation.
- (iii) A reference design per block, taken from its sampling grammar by positivity.
- (iv) The reading of the join's draft labels as a pattern-mixture model with the complete-case restriction.

SELF-MAR itself is the standard ignorability of adaptive designs, stated for an agent. I claim only its placement.

---

## 9. Expressivity, inductive bias, learning, cost, failure modes

**Expressivity.**
- The statistics a design reader can hold are the linear functionals of observed messages, weighted toward any design on the lattice {P^J : J ⊆ needs}: 2^K designs, of which the wiring uses those that occur as some J_b.
- Effects on the lattice decompose by Möbius inversion: log ω^∅ = Σ_kμ_kQ̃_k + log Z_μ, which is additive in needs except for the normalizer. The normalizer carries the needs' interaction, which is the joint-effect term that CW6's labels track.
- CX1 adds nothing that the join does not already represent about the world. Its contribution is what each statistic *means*: which self a clock speaks for.

**Inductive bias.**
- *She trusts what she observed as evidence, whatever took her there.*
- *She measures how much she has observed, and how settled she should be, by the design of the self each memory serves.*
- This fits an internal state built by living. Affect is a learned structure, and motivated attention is pervasive. A learner that lets motivation decide how settled its memories are confounds what it wanted with what is the case. One that refuses motivated evidence learns little.

**Learning.**
- No parameter is added.
- Credit assignment is unchanged: the evidence tier is the join's, and the design tier is CW5's with ν ← J_b.
- The hazard's online EM (Cappé and Moulines) runs on weighted Bernoulli scores. Weights ω ≥ 0 keep its curvature positive semidefinite, and CW6's implicit-step verdict holds at any gain.

**Stability.**
- Design statistics enter the tick only through π_b ∈ [0, 1] and the age, which is monotone. The weights never touch the evidence the tick contracts on.
- So the certificate (CW6's semi-contraction) is unchanged at every cell.
- ω is smooth in μ, so it adds no jump. The switched-kernel question (CX3's slot) is neither eased nor worsened.

**Cost.**
- At 𝔡 = 0: one design sub-sum per block (as CW5), indexed by J_b.
- At 𝔡 > 0, per tick:
  - one thinning product on a reference draw that the sampler already makes, for J = ∅ and singleton J;
  - one boosting product on the accepted act, or the exact Q̃;
  - one running log-sum per open window and pattern in use.
- Memory: a few scalars.

**Failure modes, each with its read:**
1. **ESS collapse at 𝔡 = ∞.** Variance grows as exp(ΣD₂). *Read:* the ESS (Σω)²/Σω² per block. *Row:* Retrace-style truncation, which costs exactness.
2. **Misspecified likelihood readers.** The pseudo-true value depends on the design (Shimodaira). This is booked in A1 and sized by the weighted-versus-unweighted contrast at 𝔡 = ∞ as a read.
3. **(R-closed) violated.** Any act input not in the record, such as a reflex reading a raw stream that is not stored, makes her own missingness MNAR relative to the record. This is a requirement on the store, stated.
4. **World-caused MNAR.** Another party's content-correlated withholding is not identified. It is reported by the δ-read and never learned.
5. **The positivity corner.** It exists for blocks read at zero deficit whose every site type is gated. These are reported per block (J_b ≠ ∅ while read at zero deficit).
6. **Wiring edits.** J_b changes at commits, and the design sub-sums must be re-booked from the store.
7. **Replay.** If the join's replay adds curvature from a stored window, that is the same observed datum read twice. Under (d″) it may move a likelihood reader only by the change of centre, and it books zero design exposure. I state this as a consequence to check against the join's replay row. I do not claim the join violates it.

---

## 10. Room for the operator's switches and recorded readings (neutral; none decided)

- **The recorded reading on occlusion** (W‴ and O‴(e): whether her body's physical consequences on her own sensors count as world) is where **cell 𝔡** sits:
  - read as world, 𝔡 = 0 is exact per path;
  - read strictly, 𝔡 = 𝒲 removes her emission's design effect on her design statistics in law.

  Never set. The reference is 0, by the line's convention for cells.
- **Prop. N‴'s "what he did afterwards"** is world under the line. Cell 𝔡 = ∞ is what a strict reading of *that* would use. It is recorded as a row with its variance cost, and neither reading is adopted.
- **The public-record reading of her voiced words** (CW6 (P)/(S)): the pattern-mixture reading (§5.2) is exact under (P), where the complete-case pattern is 𝒜. Under (S), the pattern must include the call labels in the window, which is CCW3's repair. CX1 is neutral.
- **`own.time`.** No design sub-sum accrues across silence, because nothing is observed, and Δ is booked at the next reactivation, as in CW5. Neutral.
- **`ache.ages`, `mourn.drains`, `letgo.operator`, `detach`.** Each concerns how a block ages or releases when exposure stops. CX1 leaves room only in J_b, the design whose clock a block runs on, and in the positivity corner. It decides none of them.
- **K9/Q36.** No new fixed text. CX1 does not touch Claude's wire.

---

## 11. Constants

| Constant | Status | Argument |
|---|---|---|
| kind(ϱ) per reader | structural | Rubin's tiers: whether the reader's quantity is a likelihood statement or a design statement. It is not a dial |
| J_b | structural, derived | the common gate factor of the declared site monomials. It changes only with the wiring, at a commit |
| 𝔡 | cell, never set | the place of the recorded reading on occlusion; 0 at the reference |
| δ | structural, at 0 | not identified (MNAR untestability). Any other value is a prior with no data. A read reports the sensitivity |
| c_t, the marks | the sampler's existing constants | PT′'s |
| ε_N, ψ_j, s_j, α_j, q_j, κ_j | as CW5 | unchanged, learned or structural as there |

---

## 12. Ablations derived from the equations (Principle 5)

These are predictions, not tests.

1. **Remove FILL** (learners take the completed site). The precision of another's blocks rises by A^mis. In the scalar case it is 1/(1 − f) times the true value at occluded fraction f. Their age advances by the same factor, and they become stayers sooner, in proportion to how much she sounded.
2. **Set J_b = ∅ for gated-only blocks.** Their age and mass stay at 0 at q = 0. Lessons learned only under need are never revised by a jump.
3. **Use G_s(μ) instead of G_s(μ^{J_b}) for design readers.** Need ages blocks. Their prior mass of change falls with need-time, as in CW1 before CW5 (CCW2's contradiction).
4. **Label hazard events from actual evidence while the axis stays at the reference.** The hazard estimate rises with gated exposure, because there are more detections per unit of reference age.
5. **Cell 𝔡 from 0 to 𝒲.** The expected reference age of another's blocks no longer depends on the share of windows she occluded. Its variance rises as exp(ΣD₂) over the windows.
6. **Remove POS(c)** (extrapolate calibrated maps). Leak beyond the calibrated support goes unseen, as in CCW1's finding on CW2.

---

## 13. Checks run (/tmp/claude-0/cx1/; equations only)

- **C1.** The probability generating function of Poisson(c) at 1 ∓ Q/c gives e^{∓Q} (sympy). These are the two unbiased Poisson estimators behind (RN).
- **C2.** On a random discrete act law with three needs:
  - E_π[ωf] − E_ν[f] = 0 and E_π[ω] = 1;
  - per-need: E_π[ω^{J}f] − E_{π^J}[f] = −2.8·10⁻¹⁷;
  - ω ≡ 1 at μ = 0;
  - |log ω| ≤ Σμ_kQ̄_k;
  - E_π[ω²] = E_ν[ω] (the Rényi-2 identity behind the variance).
- **C3.** On a random linear-Gaussian site with independent noise and 40 % missing coordinates:
  - A^obs = A^com − A^mis;
  - A^com − A^obs ⪰ 0;
  - the scalar inflation is 1/(1 − f) = 1.25, 1.67 and 2.50.

---

## 14. Sources

**Seen this session (abstract or record):**
- Rubin, D. B. (1976). Inference and missing data. *Biometrika* 63(3):581–592. (Harvard DASH record and BibBase abstract; the ETS 1975 bulletin for the Bayesian condition.)
- Kenward, M. G. and Molenberghs, G. (1998). Likelihood based frequentist inference when data are missing at random. *Statistical Science* 13(3):236–247. (Abstract: use the observed, not the expected, information.)
- Shimodaira, H. (2000). Improving predictive inference under covariate shift by weighting the log-likelihood function. *J. Statist. Plann. Inference* 90(2):227–244. (Abstract: the density-ratio weight is optimal under misspecification; uniform weight under correct specification.)

**Prior reading (not re-read this session):**
- Little, R. J. A. and Rubin, D. B., *Statistical Analysis with Missing Data*.
- Little, R. J. A. (1993), pattern-mixture models, *JASA* 88.
- Heckman, J. J. (1979), sample selection bias, *Econometrica* 47.
- Orchard, T. and Woodbury, M. A. (1972), the missing information principle, *Proc. 6th Berkeley Symp.*
- Louis, T. A. (1982), *JRSS-B* 44.
- Meng, X.-L. (1994), congeniality, *Statistical Science* 9.
- Molenberghs, G., Michiels, B., Kenward, M. G. and Diggle, P. J. (1998), ACMV, *Statistica Neerlandica* 52.
- Molenberghs, G. et al. (2008), every MNAR model has an MAR counterpart, *JRSS-B* 70.
- Scharfstein, D. O., Rotnitzky, A. and Robins, J. M. (1999), *JASA* 94.
- Heitjan, D. F. and Rubin, D. B. (1991), coarsening at random, *Ann. Statist.* 19.
- Horvitz, D. G. and Thompson, D. J. (1952), *JASA* 47.
- Robins, J. M., Rotnitzky, A. and Zhao, L. P. (1994), *JASA* 89.
- Robins, J. M. and Finkelstein, D. M. (2000), IPCW, *Biometrics* 56.
- Precup, D., Sutton, R. S. and Singh, S. (2000), eligibility traces for off-policy evaluation, *ICML*.
- Munos, R. et al. (2016), Retrace, *NeurIPS*.
- Espeholt, L. et al. (2018), IMPALA/V-trace, *ICML*.
- Sugiyama, M., Krauledat, M. and Müller, K.-R. (2007), *JMLR* 8.
- Hadad, V. et al. (2021), *PNAS* 118.
- Zhang, K. W., Janson, L. and Murphy, S. A. (2020), *NeurIPS*.
- Shumway, R. H. and Stoffer, D. S. (1982), *J. Time Series Anal.* 3.
- Feldman, H. and Friston, K. J. (2010), *Front. Hum. Neurosci.* 4.
- Cappé, O. and Moulines, E. (2009), *JRSS-B* 71.

**Within the record:** CW1 (Clause ♮‴, (INV), (OBS), EDGE, W‴, N‴), CW3 §2.3, CW5 §§2–3, CW6's labels, CU6 §2.8, CT2 §1.1, and critics CCW1 (Z1, Z3), CCW2 (§1.3) and CCW3 (§2.2, §8).

---

## Hand-back

- **The core.** Need is a response mechanism that she runs herself. So it is missing at random by causality, relative to her full record. Rubin's two tiers then sort the join's readers:
  - beliefs and block evidence take need-shaped sites as observed and drop the mechanism;
  - age, exposure, jump mass and the hazard's labels take their sites at a reference design, given by each block's sampling grammar J_b.
- **The weight.** The exact derivative to that design is closed-form from her own tilted act law. It has full support, is bounded per tick, is unit at satiation, and is estimated without bias by the sampler's Poisson machinery. Its act factor is cell 𝔡, the place of the recorded reading on occlusion, and is never set.
- **The fill** never counts as data (observed information).
- **Positivity** decides between reweighting and typing a statistic as missing, and the envelope rule follows from it.
- **MNAR** comes only through coarsening, misspecification and the world's own hiding. Each has a stated treatment, and δ is held at 0 and reported as a read.
- **What it replaces.** (d′), (e) and CCW3's learner sentence, by one clause (d″). It settles Z3, removes the lock-in of gated-only blocks, and adds one stated positivity corner.
- **The count.** 2 write rules and 2 kinds of state; 0 new learned parameters; exceptions apart −1 net.
