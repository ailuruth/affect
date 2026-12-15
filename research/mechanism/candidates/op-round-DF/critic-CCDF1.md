# Critic CCDF1, round DF: mathematics and internal consistency, with originality and expressivity

Critic CCDF1, round DF (a deepening round; half pace, so 2 critics), 2026-12-15. This round my angle covers two critics' angles (00-brief.md, Critique; the pace note):
- **(a) Mathematics and internal consistency:** shapes, well-definedness, derivations and special cases re-derived, stability, and what is learned versus set.
- **(b) Originality against prior work read in the original:** what is genuinely new, and expressivity against attention, SSMs, memories and each field's standard operations. The repository was searched with ripgrep before anything is called uncredited.

I review DF1, DF2, DF4 and DF6. DF3 and DF5 were stopped before writing and do not exist.

## Summary table

| Design | Serious | Minor | Fatal |
|---|---|---|---|
| DF1 the join typed, with every exception tagged | 2 | 4 | no |
| DF2 needs that grow as compartments | 2 | 3 | no |
| DF4 one filing weight on a Poisson tape | 2 | 3 | no |
| DF6 the face port, and where slow modes live | 3 | 4 | no |

**Most original: DF4, for UNIT together with LAZY.**
- **UNIT:** a version's outside width is bounded by the outside gates' unit mass, Σ_{j∉V} ω_j μ̄_j/(αh̄). It is derived from the Lovász read's level-set form and two properties of the KL-control value: monotone increments, and increments bounded by the flow cost. So the width is a *measure*, and GROW's refinement cannot change it.
- **LAZY:** on a Poisson tape indexed by target, never by occupant, a version's window may depend on its occupant set Ω without breaking coalescence.
- The parts are classical and credited: Kerstan's embedding, the Choquet level-set form, Murdoch–Green's coupler. I found no prior use of the read's level sets to turn a presence certificate's cost into an invariant of refinement. I re-derived UNIT, SHARE±, the window's reject weight and LAST's reject floor (§3).
- **Second: DF2,** for reading DE6's unit as a compartment's volume, so that "levels copy, measures split" is the physics of division, and for its chart finding (re-derived in §2).

**Boldest: DF6.**
- It gives his face a typed route into her body through her own inverse model.
- It claims, as a theorem rather than a choice, where every multistable structure of the join can live.
- It states the first dyadic mode of two coupled faces.

Its weak points are exactly those claims (§4: the cut is not K4's shadow, a learning circuit is missing, and two record designs pre-empt parts of it).

**Read (binding).**
- 00-brief.md of round DF; problem-core-operation.md; "Fields used so far" in round DD's 00-brief.md.
- report.md: the summary after round DE, and Report 107.
- critic-CCDE1.md and critic-CCDE2.md: summary tables, §0, and the DF slots.
- DF1, DF2, DF4 and DF6 in full. For definitions, the relevant sections of DE4 (THIN-G, Ω-STEP, COAL) and DE5 (IPW, SPLIT).

**No validation.** Three short equation checks are in /tmp/claude-0/ccdf1/ (e1.py, e2.py, e3.py, each with a .out file):
- **E1:** a need block's frozen Jacobian in the (a, b) chart and in the (a, ln b) chart, on DF1's deficit box, with a polyhedral-norm search;
- **E2:** DF2's refill box in the log chart under 2×2 polyhedral ℓ1 norms;
- **E3:** a branching responsibility computed from inverse-probability-weighted traces against the unthinned one.

Each check evaluates a formula on fixed numbers. None models her, another party or a situation.

**Web search** (records and abstracts only; nothing downloaded):
- Williams and Savitsky, *Uncertainty estimation for pseudo-Bayesian inference under complex sampling*, Int. Statist. Rev. 89 (2021) 72–107 (arXiv 1807.11796);
- Giesl, Hafstein, Kawan and co-authors on converse theorems for contraction metrics, with their CPA verification (arXiv 1909.10334; J. Comput. Dyn. 2022).

---

## 0. What the round settles, and what it newly breaks

**Settled (re-derived, holds).**
- **The need block's algebra.** With ȧ = ι − δ_a a + (k₂ − k₁a)b and ḃ = k₁b(a − c\*), where c\* = (k₂ + δ_b)/k₁:
  - the log-chart Jacobian has det = k₁b(k₁a − k₂), which DF1 and DF2 both state correctly;
  - DF2's HOLD′ boundary flux δ_b(b° − b) + δ_aϑ_b b + k₁ϑ_b(1 − ϑ_b)b² is right (re-derived by substitution);
  - DF2's a_qss values in D6 are right.
- **VOL (DF2) and the two lumpable templates (DF1 §3.6).** Mass action with concentration constants is homogeneous of degree 0 in volume. So proportional routing makes the divided compartment's diagonal invariant. CCDE1's amount form (c\*/2, 2k₁) is the same split in amount units.
- **JOIN′'s star Schur form (DF2):** c_B > Σ_f L_{Bf}L_{fB}Σ_c(ω_c/ω_f)/c_c. Correct for a Metzler comparison matrix with the stated couplings. It is invariant at the move.
- **JOIN-FB's rate (DF6):** (c_𝒦 + c_F − √((c_𝒦 − c_F)² + 4L_{BF}L_{FB}))/2. Correct.
- **DF4's per-step closed forms:**
  - SHARE± at a Gumbel pick: 1/(p_i + Σ_{j≠i}p_j e^{β_ij}), re-derived;
  - the reject share: (1 − a_V e^{β⁺})/(1 − a_V);
  - LAST's reject floor η/(1 − (1 − η)e^{−β⁺}): 0.0769 at β = 1 and η = 0.05.
- **UNIT:**
  - (M) and (I) give G(S) − G(S∩V) ∈ [−ω(S∖V)/h̄, ω(S∖V)/h̄];
  - integrating over level sets gives Σ_{j∉V}ω_jμ_j;
  - the band's total width is at most twice that, over α, which is the "2ω_new" of §3.4.
- **RISK (DF4):** given that X contains everything V's step law reads, (ign) holds, and the identity follows by conditioning on X.

**Newly broken or contested.**
- **The chart.** DF1's "transient saddle below which no norm certifies" is a property of the (a, ln b) chart, not of the block (E1). DF2 found the same thing independently. The two designs contradict each other on what the join should state.
- **Two estimands for "one weight".** DF1's ϖ = 1/(π_V·r_V) conditions on V's own outcome path. It targets V's *trajectory* law. DF4's W = …·ē/e_V(X) conditions on the step covariate. It targets V's step law at the *lived* covariate mix. Both are unbiased for their own estimand, and they differ for a misspecified learner, which is the only case where the at-risk factor matters. The join must name one as the reference.
- **"Exact" claims for nonlinear learners.**
  - DF4's SPLIT is not exact (E3).
  - Prop. SA's argument conditions on the wrong σ-field (§3, S1).
  - DF6's "never absorbing" holds only with frozen parameters (§4, S2).

---

## 1. DF1: the join typed, with every exception tagged

**Strongest form.**
- **Prop. CE** turns DE1's "only consistent scalarisation" into what IS-9 actually forces: no [E] learner's objective may read the gate path. That is certainty-equivalent identification, with the dual-control price stated and the data route typed per cell.
- **The tag table** leaves no module among the 14 clauses and 5 conventions.
- **DE2's network is the copy statement**, with the rate box derived from provenance.
- **One filing weight** carries an at-risk factor, computed by a forward filter over the Ω-sets.
- **The lumpable template** puts GROW into the body.

The count stays at 2 write rules and 2 kinds of state, and nothing is added. As a join, this is the cleanest the line has written. Check C2(b) (E[1{at risk}/r] ≈ 1) is sound.

**Originality.** By the slot's own terms, nothing is new. The surviving items:
- Prop. CE: IS-9 ⇒ certainty equivalence. The adaptive-control content is Simon, Theil, Wonham and Feldbaum, credited.
- The tag table.
- ONE-W's at-risk factor: IPCW, credited.
- The saddle line (S1 below withdraws it as stated).
- The lumpable template (DF2 owns it).

The active-inference row (§1.5) is now right: in discrete active inference, parameter learning is Dirichlet accumulation, so it too is certainty-equivalent, and the difference lies in perception.

### Serious

**S1. The "transient saddle" is a chart artifact. A need block in deficit *is* certifiable (§3.3; failure mode 3; "what survives as new" item 4).**
- In (a, ln b), det J = k₁b(k₁a − k₂) < 0 below a = k₂/k₁, so no norm constant *in that chart* certifies there. But z = ln b is a nonlinear change of coordinates. A constant norm in (a, b) is a state-dependent norm in (a, ln b), and eigenvalues are not preserved under nonlinear coordinate changes (Lohmiller–Slotine's generalised Jacobian Θ̇Θ⁻¹ + ΘJΘ⁻¹).
- In the (a, b) chart, J = [[−δ_a − k₁b, k₂ − k₁a], [k₁b, k₁(a − c\*)]]. Then:
  - det = k₁(δ_b b − δ_a(a − c\*)) > 0 for every a ≤ c\*;
  - trace < 0 there;
  - so the whole deficit region has Hurwitz frozen Jacobians.
- **E1, on DF1's own constants** (k₁ = c\* = 1, δ_a = 0.5, δ_b = 0.3; box a ∈ [0.3, 1], b ∈ [0.5, 2]):
  - the worst frozen eigenvalue is −0.184 in the (a, b) chart, against +0.287 in the log chart;
  - a 2×2 polyhedral ℓ1 norm certifies a uniform rate of 0.184 on the box (the corners suffice, since J is affine in (a, b)).

  So "a positive eigenvalue whenever a_j < c\*_j − δ_b/k₁ … no norm certifies contraction there" is false of the block. DF2's D1 finds the same thing (the linear chart certifies deficit, tightly). DF1 then lists the band as an expressivity price ("no contraction certificate in a need block's deep-deficit transient"), and that price does not exist.
- What is true runs the other way. The (a, b) chart fails in *refill* (det < 0 for a > c\* + δ_b b/δ_a; b grows as e^{k₁(a−c\*)t}). There, two copies with different small reserves really do separate in absolute terms.
- **Repair (keeps the core):** state the block's certificate per region and chart, as DF2 does, and cite it to DF2 as owner. Better still, use one state-dependent (Riemannian or Finsler) metric over the block's whole cycle.
  - Converse theorems guarantee such a metric on compact subsets of the basin of an exponentially stable equilibrium (Giesl, Hafstein, Kawan and co-authors).
  - It can be computed and verified as a continuous piecewise-affine metric on a triangulation by finitely many inequalities, which is the vertex logic the line already uses.
  - The band read becomes "occupancy of the region where that metric's certified rate is below the JOIN margin". Withdraw item 4 of §11's "new" list, and the price row.

**S2. ONE-W's estimand differs from DF4's, and DF1's needs V's own path (§5.2).**
- r_V := P_V(|Ω| = 1 | V's own outcome path) gives E[Σ_t 1{filed}ϖψ] = E[Σ_{t on V's path} ψ]. That is V's *trajectory* law, coupled to the lived one through the tape. This is coherent, and arguably closer to need-free, but:
  - **(a)** it needs V's own accept/reject at every candidate, including while Ω is split. So each allocated version must carry its own occupant path, not only Ω^V. That is a field of kind 1, like a copy, so the count holds, but it should be listed in §9's carried size.
  - **(b)** DF4 targets V's step law at the *lived* covariate mix. For a misspecified learner (the only case where the at-risk factor matters, by IGNORE) the two give different projections.
- **Repair:** state both as rows of one weight, with the estimand in the row's name:
  - "V-path" (DF1's r_V: needs V's occupant, exact by filter);
  - "lived-mix" (DF4's e_V(X): learned at 𝔟 lived, filter elsewhere).

  Pick a reference on one argument. The lived mix is what 𝔟 lived already admits as world. The V-path mix keeps the need-tilted state distribution out of V's learners entirely. That choice touches IS-9's per-path reading, so present it neutrally. Put r_V's filter cost (a distribution over subsets of size ≤ M, which can be C(|𝒰|, ≤ M) states) beside it, with an unbiased cheaper form: the number of conditional resimulations of the past tape until the at-risk event occurs is geometric with mean 1/r_V. That gives an unbiased estimate of 1/r_V without the filter.

### Minor

- **m1.** Prop. CE(b), "Equivalently: no cost term enters any learner's objective", is too broad. The [A] blocks of (C) (R_S, Q^∅, stake blocks) are fitted to cost-to-go targets. Restrict it to "no gate-weighted cost term enters any [E] learner; [A] learners fit gate-free per-label values", which is what §2.1 shows.
- **m2.** Check C2(a) is trivial. It sets λ̄q(v) from the very rates it then tests, with no tilt, so acceptance ≤ 1 − η by construction. The non-trivial fact is that |Φ(u) − Φ(u′)| ≤ B. That holds because Φ ∈ [0, B], and it should be stated. With DF4's tape the clock goes anyway (joins).
- **m3.** Amount-form gates "copy" only if the gate reads a/c\*, not a − c\*. State the gate's argument in concentration form, or keep only the volume form (DF2).
- **m4.** In Prop. CE(a), "reads the gate path" should mean "is a non-constant function of", not "is written with". A term whose gate dependence cancels in its gradient does not violate IS-9.

**Join:** stays at 2 write rules and 2 kinds of state.

---

## 2. DF2: needs that grow as compartments

**Strongest form.**
- One reading, **the cost unit ω is the compartment's volume**, does four jobs: GROW's unit split, an exact embedding of the parent's flow (VOL), unchanged rate constants and certificates, and a joint contraction condition invariant at the move (JOIN-GROW).
- **ROUTE** forces the intake routing to be measure × level, which is a mixture posterior.
- **APART** bounds the children's divergence by the difference in how they are fed per unit volume.
- **Refinement evidence is need-free:** split and merge of an intake-weighted mixture.
- **The chart finding:** the log chart, right for AREA, fails for contraction in deficit, and the linear chart certifies deficit tightly. I confirm this independently (E1).

**Originality.**
- Compartment division with reactions inside is Duso and Zechner's (checked and credited).
- VOL is the degree-0 homogeneity of intensive mass action. It is classical, and in the record as exact lumping (CI3; CCDE1).
- ROUTE is Bayes for mixtures, the third appearance of the prior-weighted logit (credited).
- New: reading the line's unit as volume, so that GROW, VOL, ROUTE and JOIN-GROW are one statement; APART; the chart finding; ϑ_b's two channels.

**Expressivity.** It adds a variable number of exact integral controllers per family, with learned partitions. No attention or SSM layer grows its state width by an act-preserving embedding. Net2Net does so only at one input, and ToMe only as a logit term.

### Serious

**S1. Region certificates do not cover pairs that straddle regions, so the uncertified share is undercounted (§5.1, §5.3).**
- BLOCK's convex-hull argument needs the *segment* between the two compartments' states to lie in one region R_m, with one chart and one norm. A copy at rest (s = ½ chart) against a lived cell in deficit (s = 0 chart) straddles two certified regions. Neither norm applies to the segment, and the Hespanha–Morse cost σ_{mm′} applies to switching in *time*, not across a segment in space. u_c as defined ("either compartment's cell lies outside ∪R_m") counts such pairs as certified.
- **Repair:**
  - define u_c as the share of time the pair's segment is not inside one region;
  - better, use one continuous state-dependent metric over the whole cycle (the converse contraction metric, computed and verified as a CPA metric on a triangulation, Giesl et al.), so that the geodesic distance is the gap. Charts then become the metric's local form, and no switch cost is needed. Failure mode 1 already names a state-dependent metric as the repair to try. Make it the reference, with the region cover as a row.
- **A related correction to D1.** Only quadratic norms were tried, and "no constant chart certifies refill" should say so. E2: 2×2 polyhedral ℓ1 norms also fail on the refill box (+0.49, with frozen eigenvalues ≤ −0.2). So the claim stands for the norms tried, but general polytopes are untested. Under the converse theorem a state-dependent metric exists wherever the frozen-rest equilibrium is exponentially stable and the box lies in its basin. "Refill uncertified" is therefore a failure of constant charts, not of the block.

**S2. VOL's exactness is never the operating case, and the partition can create a chronic open need (§2.5, §3.3).**
- VOL is exact under *proportional* routing. But a split is accepted only because a non-proportional routing fits better (§2.5), so the exact embedding holds at the instant of the move and nowhere after. After it:
  - the children diverge (APART);
  - the nonlinear block (k₁ab; the gate's kink) makes the time-averaged family flow differ from the parent's by a term of second order in the gap;
  - refinement therefore changes her long-run act by an amount the design does not bound.
- The extreme case is stated but not priced: s_c → 0. Her world stops feeding a cell, the cell drains to the spent state, and it stays open at weight ω_c forever. Merges wait for a tie that never comes (failure mode 5), and prune and unit restoration are excluded. The *unrefined* parent would have been satiated, because the sibling's intake is the family's. So the learner's partition, a need-free statistical choice, creates a permanently open need. That is the granularity effect §2.4 argues against, moved from the move to the aftermath.
- **Repair (keeps the core):**
  - **(a)** add a refinement-sensitivity bound: |Δ act rate| ≤ L_act·Σ_c(ω_c/ω_f)·‖x_c − x̄_f‖, with the right side bounded by APART. Report it as a read.
  - **(b)** add a row in which volume follows the measure at a slow, need-free rate, ω̇_c = κ_ω(ω_f π_c/π_f − ω_c), with the dilution term −(ω̇_c/ω_c)x_c in the flow, so amounts are conserved. It is act-continuous, and it lets a starved cell's weight fade. Whether it is used is `mourn.drains` and `letgo.operator`'s place, not decided. κ_ω = 0 is the present design.

### Minor

- **m1.** The flooding read (§5.2) should be joined to the region cover. A taller top box can move rests out of the certified near-rest region, so choose the cover and the top together, as was done for b°.
- **m2.** At ϑ_b = 0, HOLD′'s floor is "the largest reserve on the boundary". That is finite only on a declared b-box. Say which box, and that it is the region cover's.
- **m3.** JOIN-GROW(b)'s "harmonic mean" holds for the coupling constants as stated (L_{Bc} = (ω_c/ω_f)L_{Bf}, a measure; L_{cB} = L_{fB}, a level). These depend on ‖·‖_𝒦 reaching need species with equal weights per cell (CCDE1 m4). Say that the induced constants are taken in that norm.

**Join:** stays at 2 write rules and 2 kinds of state.

---

## 3. DF4: one filing weight on a Poisson tape

**Strongest form.**
- The dominating clock is replaced by a Poisson random measure on time × target × rate level. The act is exact for any predictable rates, and the tape is indexed by target, so every variant reads the same points.
- A version reads only below its window R_V(u′) = max_{u∈Ω}λ_V e^{β⁺}/(1 − η). The window is low for V, may depend on Ω, and keeps COAL's Doeblin bound.
- UNIT bounds widths by unit mass, invariant under refinement.
- SHARE± is closed-form for asymmetric and pairwise widths.
- RISK is IPCW, with the at-risk propensity learnable on unselected data at 𝔟 lived.
- ONE-W's scope is stated per learner class, with a floor-against-variance bound.

Each per-step formula re-derives (§0).

**Originality.**
- Credited and checked: the Poisson embedding (Kerstan; Brémaud–Massoulié; Harris), COAL (Murdoch–Green), IPCW (Robins–Rotnitzky), the pseudo-posterior (Savitsky–Toth), and the ODE method.
- In the record: Brémaud appears in CZ3 and DA1, and Kish in CQ2, CL6 and CE2.
- New: UNIT; LAZY's Ω-dependent window as the answer to CCDE1's occupant-clock trade; the cost bound e^{β⁺+β⁻}/(1 − η) × act rate.

**Expressivity.** No attention, SSM or memory operation has a notion of a counterfactual subset of its inputs. DF4 §10's table is right.

### Serious

**S1. Prop. SA conditions on the wrong σ-field, and the variance bound ignores the at-risk process's memory (§6.2, §7).**
- "At every θ the conditional mean of the increment given the past is E_lived E_V[ψ | X]" is false. A_s is predictable, so given the past it is known. E[W_sψ | 𝓕_{s−}] = 1[A_s]·(ē/e_V(X_s))·E_V[ψ | X_s], which is 0 off risk and inflated on it.
- The conclusion (the mean field and limit set are the unweighted learner's) survives only through Markov-noise averaging (Benveniste–Métivier–Priouret, which §6.2 cites for the act). The averaged field is E_π[1[A]/e(X)·g(X)] under the stationary law π of the joint process (X, A, Ω). It equals E_π[g(X)] iff e_V(X) is π's conditional at-risk probability. This needs:
  - **(a)** ergodicity of (X, A, Ω) at frozen θ;
  - **(b)** e_V tracking that stationary conditional, which, with the act reading learned blocks, depends on θ (so e_V must run on a faster time scale than ψ's learner, a third time scale);
  - **(c)** that A's long epochs (mean coalesced length 1/h_V, split length ≥ 1/κ_V) enter the Poisson-equation solution. The SA noise covariance then carries an autocorrelation factor of the order of the epoch length times the rate. §7's I(ψ) ≤ ϖ_max·ē/e_min is a per-step bound only.
- **Repair:**
  - restate SA as a two-time-scale (or three-time-scale) statement with (a)–(c) as hypotheses (a B1-type clause with reads: the measured mixing time of A, and e_V's calibration);
  - add the integrated autocorrelation time of 1[A]/e_V(X) to the variance read;
  - the conclusion and the count are unchanged.

**S2. SPLIT is not made exact: its responsibilities read weighted traces, which is noise in a covariate, not in the learner's parameter (§6.2 "what this settles"; §9.1).**
- DE5's responsibilities r_nj ∝ γ̄_ij·m_ij(n) are ratios of *traces* built from filed increments. Under ONE-W those traces are unbiased Horvitz–Thompson sums, but the responsibility is a nonlinear (ratio) function of them. So E[r(weighted traces)] ≠ r(unthinned traces). That is errors-in-variables, and reweighting the increment does not remove it.
- "The thinned state is the learner's state" conflates the learner's parameters θ (which SA handles) with the trace covariates (which it does not).
- E3, with three past increments kept with probability (0.6, 0.5, 0.9) and one rival increment kept with probability 0.4: the unthinned responsibility is 0.909, while the mean responsibility from IPW traces is 0.894, and 1.2% of histories are empty. So DE5's "unbiased to first order only" was right.
- **Repair:**
  - restore the caveat, quantified: the bias is ≈ ½ tr(∇²r·Cov(trace)), O(Σ(1/p − 1)·increment²), a read;
  - or compute responsibilities from Hájek-normalised traces (consistent as the number of past events grows);
  - or, at 𝔟 lived and 𝔡 = 0, where the lived occurrence history is low for V, read responsibilities from the unthinned lived traces and weight only the increment.

  The rest of §9.1 (TRACE, MASS and exposure are exact) stands.

### Minor

- **m1.** The cost bound "≤ e^{β⁺+β⁻}/(1 − η) × her act's rate, with no sup over occupants" holds while Ω is coalesced at the lived occupant, as §3.4 says. While Ω is split, R_V takes a max over Ω, which the lived act's rate does not bound. Restate the summary line with "while coalesced", and give the split bound max_{u∈Ω}λ_V(u → u′)e^{β⁺}/(1 − η), which CAP caps.
- **m2.** Kish tempering fixes the posterior's total count, not its shape. Pseudo-posteriors with weights correlated with the score under-cover even when normalised to n. Credit Williams and Savitsky (Int. Statist. Rev. 2021; checked), whose curvature (sandwich) adjustment of the draws is the repair. Make it the reference, with Kish as a row.
- **m3.** A learned e_V reintroduces misspecification at exactly the place the at-risk factor was meant to protect. Make the doubly robust row (an outcome model plus RISK; Robins–Rotnitzky–Zhao) the reference wherever the commit already pays for an outcome model (the [A] blocks are such models), not an option.

**Join:** stays at 2 write rules and 2 kinds of state.

---

## 4. DF6: the face port, and where slow modes live

**Strongest form.**
- **The port.** His face enters her motor stage as w_t, the lift's posterior mean of his commands in her muscle coordinates. The inverse that produces it is learned only from her own self-view. The port is need-free per path, cancels in every copy gap except through its gain's provenance, and has a declared gain of zero.
- **Facial feedback** is catalysis, so every DZ statement holds for every face path.
- **One cut ⊘** (w := w°) gives a bounded, label-free contagion read.
- **CIRCUIT** places multistationarity on positive circuits that leave the body; **CHAR** gives the body–act loop exactly; **META** says slow modes are metastable, read by PCCA+.
- **The dyadic loop κ_D** is stated with a gain product.
- JOIN-FB's rate, check C4's spectrum and C3's fixed points re-derive.

**Originality (repository search).**
- Thomas, Soulé and Angeli–Sontag are already used in the record for dyadic regimes. foundations/critique-design-dyadic-sheaf.md (line 28; row (iii)) says "the sign of a loop decides between monotone persistence (positive circuit) and oscillation".
- CP6 ("slow scales of the join, corrected") already sorts every slow direction of the join into contracting, multistable or neutral, from a gap in the kernel's spectrum.
- CP5 ("the mirror slot") already has her manner learned from his emissions read through her own production maps.
- PCCA+ is in the record (deuflhard-weber-2005-pcca-plus.md).
- Oztop–Kawato–Arbib and HAMMER are in the record (DB4; CV1–CV2).

DF6 credits none of CP5, CP6 or the dyadic-sheaf critique.

New against the record: the port as a *typed read* in her actuator space with its copy statement, the same face law at his slot, CHAR's characteristic for the body–act loop, and §6.5's hysteresis as the sharpest instance of the 𝔟 axis.

### Serious

**S1. ⊘ is a port cut, not K4's shadow, and the strict-𝔡 reading needs more than the port cut (§4.3).**
- ⊘ is defined "against its parent at the same commands and provenance". But his face also reaches her through the lift's features, which the act reads. The parent's commands already carry that influence, so ⊘ removes only the port route. K4's original shadow needs his face at neutral on *every* route. "With the port the only route from his face into her body, the shadow is exactly ⊘" is then false whenever the act reads lift features, which is the join's reference.
- C(t) underestimates "how far his face has moved her", and the bound ∫e^{−c_FB(t−s)}γ_w‖w − w°‖ds has no command term because the commands were copied.
- **Repair:**
  - **(a)** rename ⊘ the port cut, with C(t) as the port-route read;
  - **(b)** define the full face cut ⊘⁺: the lift is run with his frames replaced by renders at his rest hypothesis, everywhere that reads his face. Its own act then runs on the cut lift. The bound gains the command injection γ_u‖u^{⊘⁺} − u^•‖, which a THIN-style width over the act's sensitivity to lift features bounds;
  - **(c)** state that at 𝔡 strict the label-∅ compartment needs every post-tilt world input cut (PREFIX), of which the port is one.

  "One cut, two readings" then becomes "one construction, two cuts". The count holds (each is a compartment).

**S2. A sixth circuit, through learning, is missing, and META's "never absorbing" holds only at frozen parameters (§6.1, §6.3).**
- The commit is a write rule, and its learned blocks are slow state:
  - the habit fitted on lived jumps (at ϑ_N's lived row);
  - B_w,liv (§1.4 itself);
  - θ_liv;
  - the store's posteriors.
- The loop "occupancy → filed data → habit rates → occupancy" is a positive circuit κ_L: rich-get-richer consolidation. With decreasing step sizes, reinforcing stochastic approximation converges almost surely to a *random* stable point of its mean field. That is Arthur's increasing-returns urns and Benaïm's SA limit sets, with Pólya urns in the record. In parameter space that is absorbing, not metastable.
- Likewise, DE5's conjugate rate beliefs (κ_W) concentrate as counts accumulate unless a kernel forgets them. Then the response to a new run shrinks as 1/n, which is consolidation, not the reversible "momentum" of Eldar et al.
- META(a)'s unique stationary law is for (u, x, z^F) at fixed ϑ. The store and the posteriors do not have a stationary law (their state grows).
- **Repair:**
  - add κ_L to CIRCUIT's table;
  - state META "at frozen ϑ";
  - add a proposition: under decreasing steps, κ_L can lock in (absorbing in ϑ); under constant or forgetting steps (a tracking learner), the joint process is again ergodic, and lock-in becomes metastable with exit times set by the step size.

  Whether lived ticks train the habit at all is ϑ_N's place, which §1.4 already places for B_w. So the absorbing-or-metastable question sits at ϑ_N and the step schedule. Place it there; do not decide it.

**S3. Credits (originality).** Add:
- CP6, which already classifies the join's slow directions as contracting, multistable or neutral;
- CP5, which already learns her manner from his emissions through her production maps (DF6's B_w,liv consolidation is a continuous-gain special case);
- the dyadic-sheaf critique, which already uses Thomas, Soulé and Angeli–Sontag for dyadic loop signs.

**Repair:** credit all three, and narrow "new" items 4 and 5 to CHAR's characteristic for the held act and the copy-membership read.

### Minor

- **m1. CIRCUIT(b) contradicts its own table.** "No circuit wholly inside {body, needs, face} … can produce two rests", yet κ_F, a face–body circuit, can hold a mode on JOIN-FB's failure set (§6.1's table; §10). Restrict (b) to "{body, needs} at fixed act, port and face output".
- **m2. Soulé gives a positive circuit of the Jacobian of the map that has the two zeros.** The body reduction ("the body is monostationary, so the circuit leaves the body") is argued correctly by the fixed-point form K = x̄∘P (CHAR). It is not argued correctly by a circuit of the full graph, since a reduced edge's sign is a net sum over body paths. State CIRCUIT on the reduced (Schur-complement) map.
- **m3. Inequalities.** COPY-F's "‖ι_ψ‖ ≥ ‖B_w,liv w_t‖" points the wrong way. Inside σ_m with slope ≤ L_σ, ‖ι_ψ‖ ≤ L_σ‖ΔB_w w‖ + (other parameter differences). The "floor" ‖B_w,liv‖sup‖w‖/c_F is then an upper bound on the port's contribution. Separately, the CUT bound's gain should come from the comparison matrix's resolvent (the Perron weights of the face entry), not from γ_w alone, except in the cascade case that C2 checks.
- **m4. Regimes.** CHAR's mean-field characteristic x̄(p) is the body at an *averaged* occupancy, which needs switching that is fast against settling. META(b)'s effective chain needs switching that is slow (ε ≪ 1). State the two regimes, and that "bistability appears as metastability" bridges them only in the slow regime, with x̄(u) per occupant in place of x̄(p).

**Join:** stays at 2 write rules and 2 kinds of state (⊘ and ⊘⁺ are compartments).

---

## 5. Joins and special cases

| Pair | Relation |
|---|---|
| DF1 §3.3 and §3.6 ↔ DF2 | DF2 owns the need block. DF1's amount and volume forms are DF2's VOL in two charts. DF1's saddle-band statement is replaced by DF2's region certificate (better: one CPA metric, DF1 S1 and DF2 S1) |
| DF1 §4.6 ↔ DF4 | DF1's THIN-G clock is DF4's tape with a constant window per target. DF1's "widths split at refinement, so B is unchanged" is asserted there and derived in DF4 (UNIT). DF4 replaces DF1 §4.6 |
| DF1 §5.2 ↔ DF4 §5–6 | One weight, two estimands (V-path against lived mix; DF1 S2). DF4's forward-filter row is DF1's r_V with conditioning on X in place of V's path. Name both rows; choose the reference neutrally |
| DF2 ↔ DF4 | DF2's volume is DF4's ω_j. UNIT and JOIN-GROW are the same invariance, one for presence and one for contraction. DF2's routing fit takes DF4's W |
| DF2 ↔ DF6 | Face and cells are leaves of one star comparison matrix: c_B > Σ_cells L L/c_c + L_{BF}L_{FB}/c_F. DF2 S2's starved cell is a slow mode that META's κ_L would also hold |
| DF4 ↔ DF6 | DF6's κ_L (S2) is the circuit DF4's filing weight enters. Lock-in under decreasing steps is the SA statement DF4 S1 must carry |
| Special cases | ROUTE (DF2), SHARE± (DF4) and ACT (DE6) are one prior-weighted logit at three places. DF1's dwell bound on co-held bouts is DF6's ι_u read ⟨χ^{[R]}, χ^•⟩ in its coarse form |

**Join count per design:** DF1 2/2; DF2 2/2; DF4 2/2; DF6 2/2. The four join at **2 write rules, 2 kinds of state**.

**Strongest operations:**
- DF4 (UNIT, LAZY, SHARE±);
- DF2 (the volume reading; VOL; JOIN-GROW);
- DF1 as the frame.

---

## 6. Proposed slots for round DG (a widening round; half pace, up to 4 designers)

Fields are checked against round DD's "Fields used so far" and a ripgrep of research/:
- homeostatic plasticity, synaptic scaling and metaplasticity: 0 hits;
- topological data analysis and persistent homology: a few passing mentions, never a round's field;
- queueing and product-form networks: mentions only, never a round's field.

Three of four slots start from new fields.

| Slot | Starts from | Task |
|---|---|---|
| **DG1** | deepening: DF1 + DF2, DF4, DF6 | **The join with one metric and one estimand.**<br>- Need blocks under one state-dependent contraction metric (converse theorem; CPA verification), with DF2's regions as a row.<br>- DF4's tape as the clock.<br>- The filing weight with its two estimands as named rows, SA under its stated hypotheses, and SPLIT's residual bias as a read.<br>- The face as a leaf of JOIN′'s star; ⊘ and ⊘⁺; κ_L in the circuit table.<br>- Final count; nothing new. |
| **DG2** | **new: homeostatic plasticity and metaplasticity** (Turrigiano's synaptic scaling; Bienenstock–Cooper–Munro's sliding threshold; Abraham's metaplasticity) | **What sets whether consolidation locks in.**<br>- The learning circuit κ_L as an object: learned, need-free sliding thresholds and step schedules under which the commit's consolidation is metastable rather than absorbing.<br>- Typed against ϑ_N, not deciding it.<br>- What the field's standard operations cannot do that the line's typing can, and the reverse. |
| **DG3** | **new: queueing and stochastic-network theory** (Kelly's reversibility and quasi-reversibility; Jackson and BCMP product forms; Little's law) | **The held act and the cells as a stochastic network.**<br>- Exact stationary occupancy laws across channels, and when they factorise.<br>- Little's law for dwell, exposure and filing.<br>- The Poisson tape's cost in queueing terms.<br>- Ripgrep the record's product-form hits first, and say what is new. |
| **DG4** | **new: topological data analysis** (persistent homology; Mapper; Morse–Conley theory of flows) | **A label-free read of slow structure.**<br>- What the shape of her lived trajectory (body, occupants, port) shows without names, set against DF6's PCCA+ and CP6's spectral sort: which features persist across scales and across a refinement of needs.<br>- What the read may and may not feed (Clause NT). |

If only three designers run, fold DG4 into DG3's reads.

---

## 7. Sources

**Checked this session (records and abstracts):**
- [Williams and Savitsky, Uncertainty estimation for pseudo-Bayesian inference under complex sampling (arXiv 1807.11796)](https://arxiv.org/abs/1807.11796v2); [Int. Statist. Rev. 89(1) 72–107 listing](https://ideas.repec.org/a/bla/istatr/v89y2021i1p72-107.html).
- [Giesl et al., Computation and verification of contraction metrics for exponentially stable equilibria (arXiv 1909.10334)](https://arxiv.org/pdf/1909.10334); [Review on contraction analysis and computation of contraction metrics](https://ar5iv.labs.arxiv.org/html/2203.01367).

**Prior reading:** Lohmiller and Slotine 1998; Benveniste, Métivier and Priouret 1990; Benaïm 1999; Arthur 1989 (increasing returns); Robins, Rotnitzky and Zhao 1994; Turrigiano 2008; Bienenstock, Cooper and Munro 1982; Abraham and Bear 1996; Kelly 1979.

**In the record:** CP5, CP6, foundations/critique-design-dyadic-sheaf.md, deuflhard-weber-2005-pcca-plus.md, CI3, CX3, CZ3, DA1, DB4, and round DE's designs and critiques.

No dataset or code was downloaded. No experiment was run.
