# Critic CCDM1, round DM: mathematics and internal consistency, with originality and expressivity

Critic CCDM1, round DM (a deepening round at half pace), 2026-12-15. My angle (00-brief.md, Critique):
- **(a) Mathematics and internal consistency:** shapes, well-definedness, claimed derivations and special cases re-derived, stability, and what is learned versus set.
- **(b) Originality against prior work read in the original:** what is new, and expressivity against attention, SSMs, memories and each field's own standard operations.

## Summary table

| Design | Serious | Minor | Fatal |
|---|---|---|---|
| DM1 one pulled-back Fisher object for body and memory | 4 | 6 | no |
| DM2 history by dominance on her raw record, one creep rate, its shape as read | 2 | 8 | no |

**Most original: DM1.**
- Its memory member adds a *re-measurement* to the consequence Fisher metric: 𝔐_mem = 𝓘_c + E_c𝓘_{y|c}, one generative model (z, y, c given ζ).
- From that one model the metric gets a floor that is not set by hand, and it can narrow as well as sharpen. Each half is classical: Fisher's identity, Tweedie, and Bayesian-observer discriminability (Feldman–Griffiths–Morgan; Wei and Stocker).
- I found no prior use of the joint form as a memory's comparison metric, with the consequence term and the re-measurement term in one information.
- Its narrowing claim is wrong off the record, but the repair is one mixture component (S2).

**Boldest: DM2.**
- It moves the dominance memory to the root. It no longer reads the line's latent, only memoryless typed coordinates of her raw record. It puts time back at exactly one place, one creep rate per channel inside the same semigroup.
- So the line's only clock-free state becomes clock-free in her record, and the operator's ageing and draining switches become the prior on one scalar per channel.
- The cost of that boldness is stated in S1 and S2: her record's endogenous sectors are not clock-free, and a raw sample's extreme counts in full whatever its duration.

**Read (binding).**
- Round DM's 00-brief.md; problem-core-operation.md; /home/user/affect/brief.md (Principles 1–10); report.md's summary after round DL and Report 114.
- DM1 and DM2 in full.
- critic-CCDL1.md in full (format and predecessor); DL3 §0–§2 by ripgrep (the record density p has no background component).

**Primary sources checked this session (web; nothing downloaded):**
- **Frydrych, *Preisach Attention: A Hysteretic Model of Sequential Memory*, arXiv 2605.23603 (22 May 2026; abstract page).** It exists as DM2 cites it.
  - What it is: binary relays with learned on and off thresholds, with a stack of local extrema as the state.
  - What it claims: one-layer Turing completeness under arbitrary precision (by simulating a two-stack automaton); function classes incomparable with transformers; and the extremum stack as "a minimal sufficient statistic of the input history" for rate-independent functionals.
  - What it does not mention: creep or relaxation.
  - Its sufficiency claim, read literally, is false for the Duhem (arc-length) class, which is rate-independent but counts repeated loops that the stack wipes. DM2 says this correctly (§10).
- **A search for a published equivalence between rainflow counting and 1-D persistence** found none. The closest is the merge-tree and time-series H₀ literature (e.g. *J. Appl. Comput. Topol.* 2025, s41468-025-00224-w, record). I checked the identity myself (N7).

**No validation.** I ran no simulation of her, no scripted partner, gate or benchmark. There are ten equation checks in /tmp/claude-0/CCDM1/chk.py, with output in chk.out. Each evaluates a 1-D Fisher information by quadrature, an eigenvalue or quadratic form, a weight sum, an operator identity on random numbers, or an expectation in closed form:

| Id | What | Result |
|---|---|---|
| N1 | DM1 𝓘_y (c uninformative), Σ = 0.3; record = two Gaussian stretches at ±1 (variance 0.15) | z = 0: 4.06; 0.5: 1.48; 1: 0.40; **z = 3 and z = 5 (unlived): 0.278**, against the unlived value 1.667; with a flat background of weight 0.05: z = 5 gives 1.667; a broad, uniformly lived stretch (81 sites, B = 0.01): centre 1.667, no narrowing |
| N2 | DM1 relative criterion with a rotating redundancy kernel, J(u) = 3[cos u₁, sin u₁] | Ḡ eigenvalues 4.50, 4.50, so V̄ = ℝ²; every cell of half-width < arcsin(1/3) = 0.34 is quantal (max q 0.26, 0.98); the percept-side form MMᵀ = 9 everywhere: no plateau |
| N3 | DM1 V̄ (a subspace) against {e : eᵀḠe ≥ 1} (a cone), Ḡ = diag(3, 0.5) | e = (1, 1)/√2 has eᵀḠe = 1.75 but e ∉ V̄; a ψ with q(u, e) = 0.15 on R and e₁ resolved lies in H⁰_R and outside N_R |
| N4 | DM1 F6 slab weights, 2^d slabs at depth d | 4^{−d}2^d per slab: partial sums 10, 20 (diverges); 4^{−d}2^d per depth: sum 1, so 4^{−d} per slab and price 2d·log 2 |
| N5 | DM2 creep error bound (1 − Πβ)r, 2000 random paths | never exceeded (max excess 0) |
| N6 | DM2 REPROJ against the stale state, λ = 0, 2000 random paths | worst error/δ: REPROJ 0.39, stale 1.00; REPROJ exact in 1932/2000, worse than stale in 10/2000 |
| N7 | rainflow closed at the global maximum against sublevel H₀ | equal to the finite bars **plus the global range** (the essential bar closed) in 300/300; superlevel 0/300; open path: online cycles a sub-multiset of the open path's bars in 225/300 |
| N8 | DM1's e-CUSUM with a plug-in mean off by δ, mixture over ±λ | E = cosh-type growth: 1.12 (n = 50, δ = 0.05) … 26 (n = 200, δ = 0.1) … 2·10⁸ (n = 1000) |
| N9 | DM1 body member: q(e) < 1 against eᵀAe < ½ off eigenvectors | disagree in 5959 of 20000 random (M, e) |
| N10 | DM2 on an endogenous (plant) sector: a first-order lag (τ = 5 ticks) of a raw pulse of height 3, play r = 1 | dwell 2: 0.08; dwell 20: 1.0 (on the exogenous sector: 1.0 and 1.0) |

None models her, another party or a situation.

---

## 0. What the round settles, and what it newly breaks

**Settled (re-derived).**
- **DM1 §2.1, the score identity.**
  - In both causal types, ∇_x log π(ξ | x) = Σ_x⁻¹(ξ − E[ξ | x]). For efference this is immediate. For a measurement, the normaliser's gradient subtracts Σ⁻¹(E[ξ | x] − x).
  - Hence ∇_x log P(o | x) = Σ_x⁻¹(E[ξ | x, o] − E[ξ | x]), and the Fisher information is its covariance. Correct.
  - The chain rule 𝓘_{y,c} = 𝓘_c + E_c𝓘_{y|c} is standard. 𝓘_c is DL3's G − G₀ exactly.
  - CAP via total variance, with Tweedie's form Σ⁻¹ + ∇²log p_Σ, is correct.
- **DM1 §2.4.** 𝔐_body = J_uᵀ(J_uΣ_uJ_uᵀ + Σ_obs)⁻¹J_u is the Fisher information of c ~ 𝒩(J_uu, J_uΣ_uJ_uᵀ + Σ_obs). A = Mᵀ(MMᵀ + I)⁻¹M has eigenvalues s²/(1 + s²) (push-through identity). Correct.
- **DM1 §4.2.** For a Gaussian record of variance P, E[ζ | z] has slope P/(P + Σ) and y | z has variance Σ(2P + Σ)/(P + Σ). So 𝓘_y = P²/(Σ(P + Σ)(2P + Σ)) < (2Σ)⁻¹, and the ratio to FGM's (dE/dz)²/Σ is (P + Σ)/(2P + Σ) ∈ (½, 1]. Correct (N1 reproduces 0.278).
- **DM1 §4.3, the floor.**
  - Cov(ζ | z, y) ≽ E_sCov(ζ | z, y, s) = (B_s⁻¹ + 2Σ⁻¹)⁻¹ ≽ C_min.
  - If f′ ≥ c, then Var f(Y) ≥ c²Var Y. Write f = cy + g with g nondecreasing; Cov(Y, g(Y)) ≥ 0 by Chebyshev's association inequality.
  - Var(y | z) ≥ Σ, hence 𝓘_y ≥ C_min²Σ⁻³ in 1-D. Correct; 0.208 at C_min = 0.075.
- **DM1 §3.3, the denominator.** For each e, N_R ⊆ N̄_e ∪ ⋃_u N_{u,e}, so sup_{N_R}L ≤ max(…) for every e, hence ≤ min_e max(…). The net-and-grid margin argument (q(u) ≤ q(u_h) + ℓh) is right. The containment N_R ⊇ H⁰_R fails for a different reason (S4).
- **DM1 §4.6.** √(a + b) ≤ √a + √b gives the length split. For a binary consequence, the Fisher–Rao length of a monotone path is 2|arcsin√p − arcsin√q| ≤ π. The Lipschitz-plus-floor equicontinuity for Schauder is fine.
- **DM1 §7.2, §8.6.** ½(r√(nI))^{2/3} = 0.0397 at r = 0.005, I = 4, n = 5. Σ_d 2^{d_u d}·2^{−(d_u+1)d} = 1.
- **DM2 §2.3, SCAN-λ.** a·clamp(x, l, h) + b = clamp(ax + b, al + b, ah + b) for a ≥ 0, and clamp∘clamp = clamp on the clamped interval. So maps clamp(ap + b, l, h) with a ∈ [0, 1] form a semigroup. Correct, and (STEP) is of that form with a = β, b = (1 − β)u.
- **DM2 §3.3 LIP.** median(x, u − r, u + r) is 1-Lipschitz jointly in the max norm, and so is a convex combination. Correct.
- **DM2 §3.4 CREDIT.** The weights Πβ and (1 − β_s)Π_{s′>s}β_{s′} telescope to 1. (In ∂p/∂λ each term carries a β_s that "Π(…)" leaves implicit.)
- **DM2 §3.2 creep bound** (N5: never exceeded). **§3.5's 2δ** holds (N6), and so does C5's carried-string inverse, which I accept on DM2's check.
- **DM2 §3.9.** The identity holds as I re-derive it (N7): rainflow on the history closed at its maximum = the finite sublevel H₀ bars of that path, plus one cycle of length max − min, which closes the essential bar of the global minimum.

**Newly broken or open.**
- **DM1:**
  - the relative quantal criterion is vacuous again under nonlinear redundancy (S1);
  - narrowing tracks the log-concavity of a background-free record, so unlived regions narrow as much as lived ones (S2);
  - the body/memory asymmetry comes from the choice of observation, not from causal type (S3);
  - the complement null is written over a subspace and tested over a cone (S4).
- **DM2:**
  - rate-independence holds in the record path, but the record's endogenous sectors carry clocks (S1);
  - a single raw sample's extreme is held in full, whatever its duration (S2).

---

## 1. DM1: one pulled-back Fisher object for body and memory

### 1.1 Strongest form

**The object.** One quantity is used throughout: 𝔐(x) = Σ_x⁻¹Cov_{o|x}(E[ξ | x, o])Σ_x⁻¹, the Fisher information of what returns about a place whose true position is latent. EXEC's partition gives each place coordinate its causal type.

**The body member (efference: commands).**
- It has no lived prior, so need and her policy cannot shape it.
- It may be degenerate. Units sit where it is degenerate in a direction the body generically resolves.
- Units are certified against an exact complement null, with a valid universal-inference denominator.
- A declared front end enters certification only at its average Jacobian.

**The memory member (measurement: keys).**
- It always contains a re-measurement, so it has a floor C_min²Σ⁻³ > 0 made of measured Σ and learned widths. It has no chart and no relative weight between floor and warp.
- It narrows where the record is peaked and consequence-blind, and widens between peaks.
- It sharpens by consequence up to Tweedie's ceiling, with a Fisher–Rao length bound per consequence crossed.

**Repertoire and tests.**
- A contingency component on response blocks gives a strict-row repertoire route whose read is the response member's ridge.
- Regimes open per component on a within-group change.
- Count: 2 rules, 2 kinds, 4 commit laws, nothing new.

**Its strongest fact** is §4.1–4.4: the chain rule splits one information into DL3's warp and a floor of the same model. That answers CCDL1's hidden-constant objection exactly, and it gives the narrowing that CCDL2 asked for, with Maye's bimodal widening in the same formula (N1: 4.06 at the midpoint).

### 1.2 Serious

**S1 (serious; §3.1–3.2). Under nonlinear redundancy, "relative to generic resolution" is vacuous again: a rotating kernel makes Ḡ full rank, and every small cell is quantal.**
- **The construction.** With d_u > d_c, G(u) has a kernel at every u. When the kernel turns with u, as it does for any nonlinear plant (antagonists whose lines of action change with posture), the box average Ḡ can be full rank. Then V̄ is everything.
- **The failure.** In any cell small enough that the local kernel direction e(u₀) barely turns, q(u, e(u₀)) < 1 throughout. So the cell is "quantal", and the unit read follows.
- **N2:** J(u) = 3[cos u₁, sin u₁]. Ḡ = 4.5·I. Every cell of half-width below arcsin(1/3) ≈ 0.34 rad is certified, while the percept itself changes at the same rate everywhere.
- **Why.** The criterion is stated on the command side, where redundancy lives. The UCM kernel is "known body" only if it is the *same* subspace everywhere. CCDL1's S1 survives in the nonlinear case.
- **Repair (keeps the read).** State quantality on the percept side, where redundancy has no kernel:
  - Use 𝒜(u) := Σ_obs^{−1/2}J_uΣ_uJ_uᵀΣ_obs^{−1/2} = MMᵀ (d_c × d_c) and its box average 𝒜̄.
  - A cell is quantal if some percept direction f with fᵀ𝒜̄f ≥ 1 has fᵀ𝒜(u)f < 1 for every u ∈ R.
  - On a full-row-rank J the redundancy kernel never enters. On a linear map nothing is quantal. On N2's map 𝒜 = 9 everywhere, and nothing is quantal.
  - This is also closer to Stevens: the *percept* is flat over a region of articulation. The complement null and its denominator carry over with f in place of e.

**S2 (serious; header, §4.2, §9 "narrowed share", §11 "loss of distinctions by living"). Narrowing follows the log-concavity of a background-free record density, not exposure. Unlived regions narrow as much as the stretch nearest them, and a broad lived plateau does not narrow.**
- **Unlived regions.**
  - By CAP and by §4.2's own formula, what lowers 𝓘_y is −∇²log p_Σ > 0: peaked curvature. The record p = Σ_s w̄_s𝒩(κ_s, B_s) has no background component (DL3 §0, checked).
  - Far from every site, the posterior concentrates on the nearest site with slope B/(B + Σ). There 𝓘_y equals the *single-stretch* value.
  - N1: at z = 3 and z = 5, both unlived, 𝓘_y = 0.278, the same as inside a stretch, against the "unlived value" 1.667.
  - So the head's sentence "dense, consequence-blind stretches of her life are told apart less well than unlived ones" is false outside the record's hull. The read "narrowed share against (2Σ)⁻¹" would report nearly all of key space as narrowed. DL3's line 199 ("in unlived regions π(ζ | z) is wide") carries the same error.
- **Broad lived plateaus.** Inside a broad, uniformly lived stretch, ∇²log p_Σ ≈ 0, so there is no narrowing (N1: 1.667 at the centre). "The denser, the more narrowing" conflates density with peakedness.
- **Repair (keeps the member).**
  - (a) Add a broad background component to p: ν_ref's image in key space, or flat on the key box, with its weight fitted by the same leave-one-out likelihood as the bandwidths. Unlived regions then return to (2Σ)⁻¹ (N1: 1.667 at z = 5), and narrowing is local to the record.
  - (b) State narrowing as "where the lived record is peaked relative to Σ (∇²log p_Σ ≺ 0)", and widening as "where it is bimodal". Maye's unimodal and bimodal findings are exactly that.
  - (c) Report the read against the background-only value, not against (2Σ)⁻¹.

**S3 (serious; head "derived from EXEC", §2.3, §2.2 "why the body member has no lived prior"). The degenerate-body / never-degenerate-memory asymmetry comes from the choice of observation o, not from causal type.**
- The memory member has a floor because its o includes y, a full-rank identity measurement of ξ. The body member can be degenerate because its o is c = render-then-perception, with J_u rank-deficient.
- Give the body member an o that measures the executed command fully, and it gets a floor exactly as memory does, so no cell is quantal. Her record holds such readings: DM2 and DL1's class B list plant variables (effort, strain, airflow, contact load), and those are functions of the executed command. Conversely, a memory comparison rests on a cue only because the design says so.
- So "EXEC also decides where the geometry may be degenerate" is a choice of o in each member. The choice is consequential: putting plant reads into the body member's o removes the antagonist co-contraction kernel, and with it most of the plateaus. Where units sit depends on it.
- **Repair.**
  - State the body member's o explicitly as the channel that the other party can perceive of her (C^vis: self-view of face and voice). Argue that a unit is a place *in what is shown*, so plant reads are excluded from o by that argument, and list it as a structural choice in §10.
  - Reword §2.3: "the asymmetry follows from EXEC *together with* the rule that a comparison between moments rests on a cue". Keep the plant-inclusive body member as a design alternative, with the fact that it certifies fewer cells.

**S4 (serious; §3.2–3.3). The quantal definition quantifies over the subspace V̄, while the null that is actually tested quantifies over the cone {e : eᵀḠe ≥ 1}. So N_R does not contain H⁰_R, and a rejection does not certify §3.2's property.**
- **The two sets differ.** V̄ is the span of eigenvectors with eigenvalue ≥ 1. The set of generically resolved unit directions, {e : eᵀḠe ≥ 1}, is a cone and is larger. N3: Ḡ = diag(3, 0.5), e = (1, 1)/√2, eᵀḠe = 1.75, e ∉ V̄.
- **Containment fails.** Take ψ with G = [[1.2, −0.9], [−0.9, 0.9]] on R. Then e₁ (the only V̄ direction) is resolved in R, so ψ ∈ H⁰_R. But e is in the net, eᵀḠe ≥ 1, and q(u, e) = 0.15 < 1 on R, so ψ ∉ N̄_e ∪ ⋃_u N_{u,e}, and ψ ∉ N_R. The universal-inference denominator then need not dominate the true likelihood, and the e-process is not valid under §3.2's null.
- **Nets miss subspaces.** A finite net on the sphere almost never lies in a proper subspace, so the net version of §3.2 can only ever certify through cone directions.
- **Repair (one word).** Define quantal with the cone: ∃e, eᵀḠ_ψe ≥ 1, ∀u ∈ R: q_ψ(u, e) < 1, and the complement as ∀e (eᵀḠe < 1 or ∃u: q ≥ 1). Then N_R ⊇ H⁰_R exactly as written, and D_R is valid. With S1's repair, the same holds on the percept side with f.

### 1.3 Minor

- **m1 (§5.3). F6 slab weights.** "4^{−d}·2^d/n_dir at depth d" sums to 1 only as the *total per depth*. Per slab (2^d slabs at depth d) it diverges (N4: partial sums 10, 20). **Repair:** a slab weight of 4^{−d}/n_dir, with price log n_dir + 2d·log 2, not d·log 2.
- **m2 (§7.1). The within-group detector.** Three gaps; a false alarm costs only power, so none costs validity, and the fixes are cheap.
  - (a) With a plug-in pre-change mean, the ±λ mixture of products is not an e-process. Its expectation grows like ½[(1 + λδ)^n + (1 − λδ)^n] (N8: 26 at n = 200, δ = 0.1). Also 1 + λρ/σ̂ can go negative for unbounded residuals.
  - (b) Residuals of a pooled forecaster that is refitted at epochs inside a regime are not stationary even under H^db, so epochs raise alarms.
  - (c) The detector watches the mean of one scalar residual, while H^db asserts stationarity of the whole group-conditional law. A change that moves the component's factor without moving that mean is missed, and a missed change costs validity.
  - **Repair:** per group, run a conformal (exchangeability) test martingale on the component's *own* log-factor values against a forecaster frozen at the regime's opening (Vovk's conformal change detection). It is bounded, valid with no plug-in, and it watches exactly the quantity whose drift would break the e-process.
- **m3 (§2.4, §3.2). The body member is not what is tested.** Certification thresholds q(e) = eᵀMᵀMe at 1, which is the *complete-data* information of c about the executed command. 𝔐_body corresponds to it only along eigenvectors (a < ½ ⟺ s² < 1). Off them the two criteria disagree (N9: 30% of random cases). **Repair:** say that certification uses the complete-data member MᵀM (or MMᵀ, by S1), the ceiling-side term in Louis's decomposition. Or threshold A at ½ and drop q.
- **m4 (§4.3). The floor is not life-uniform, and the cue's noise is not the key's.**
  - C_min ≈ min_s B_s, and Abramson bandwidths shrink with density, so the floor C_min²Σ⁻³ falls toward 0 as her record grows.
  - The cue is computed under the current parameters with no staleness, so its covariance Σ_y is smaller than the key's Σ, which includes staleness and anchor truncation.
  - **Repair:** state the floor with B_min's dependence (or bound B_s below by a learned multiple of Σ). Use Σ_y in m_{s″}(z, y) and in the floor, C_min = min_s(B_s⁻¹ + Σ⁻¹ + Σ_y⁻¹)⁻¹, giving floor C_min²Σ⁻²Σ_y⁻¹.
- **m5 (§2.1, §12). Attribution.**
  - The score identity (the observed score is the conditional mean of the complete score) is Fisher's identity.
  - "Fisher information = covariance of the conditional mean of the complete score" is the missing-information principle (Orchard and Woodbury 1972).
  - Louis (1982) gives the *observed*-information form. **Repair:** credit all three.
- **m6 (§4.2, §11). Exposure has two effects, and the design shows one.**
  - Σ includes parameter spread, which shrinks where data are dense. Smaller Σ raises the floor and the scale of 𝔐, so it sharpens by exposure. This is efficient coding's prediction: Fisher information grows with prior density (Ganguli and Simoncelli 2014; Wei and Stocker 2015, 2017; prior reading).
  - Curvature of p narrows.
  - The net sign in a dense stretch is not stated. **Repair:** state both effects and the read of their net (∂log det 𝔐 split into the Σ part and the p part). The ablation "remove the y-term" predicts only the second.

### 1.4 Hand-coding and switches
- Nothing named. The Goldstein and Schwade illustration is marked as such.
- The contingency component's question ("does the law of χ differ after her consequence entered R") names no situation. Its K4 table decides no reading: under (i)–(iii) the face family is barred or split into rows.
- The X-cont alternative and the `seek.forecast` placement decide nothing.
- R-gap-new ‖ R-gap-cont names no party.

---

## 2. DM2: history by dominance on her raw record

### 2.1 Strongest form

**The bank.** A bank of relaxed play operators runs per learned, typed, need-free channel, on memoryless coordinates of the current record sample and on the hysterons of earlier-born channels.
- One step, clamp(βp + (1 − β)u, u ± r), forms a semigroup at every creep rate. So scan, LIP and a credit that sums to 1 hold everywhere.
- At λ = 0 it is DL2's play, with wiping-out, return-point memory and idempotency exact. Under refinement of straight segments, layer 1 is exact and deeper layers converge to an exactly rate-independent limit.
- Time enters only through λ_j and its clock. The prior on λ_j (atom, index, floor) is the place of `ache.ages` and `mourn.drains`, and witness and in-place coordinates are the release rows. Effects on a held mark are written side by side, none chosen.

**The read.** The read files DL4's shape (body forecasts in the cloud, a Monte-Carlo band from replicate dreams) and, per channel, the closed cycles of its input: what dominance forgot.

**The count.** 2 rules, 2 kinds, no new commit law, one true-state compartment.

**Its strongest fact** is the combination of SCAN-λ with RI-H(a). The same associative scan carries any creep rate, so "creep or no creep" is one scalar's prior, not two operations. And dwell, gaps and speed of her record cannot reach a λ = 0 channel at any depth (C1; my N10's exogenous column).

### 2.2 Serious

**S1 (serious; head "dwell … leave it unchanged exactly, at every depth", §3.1(c), §3.1's closing claim, §5.1 `own.time`). Rate-independence holds in the record path. The record's endogenous sectors (plant variables, efference, her consequences) are outputs of dynamics with time constants, so the dwell of an exogenous event reaches every channel that reads them.**
- **What is listed.** x_t files her perceived features, her consequences, plant variables and her efference. RI-H's group acts on that path: repeating a sample, deleting unchanged ticks.
- **What is missing.** A longer exogenous event does not *repeat* her endogenous samples. Her plant (strain, effort, airflow) relaxes along its time constants, and her acts are generated from z̃, which is filtered. So the endogenous path differs, not just its parametrisation. This is CCDL1's K7 one level down: N10 gives 0.08 against 1.0 for dwell 2 against 20 on a lagged plant channel, and 1.0 and 1.0 on the exogenous channel.
- **During an absence** under `own.time` (i), her plant and acts keep moving. A long absence lets a strained variable relax to rest, a new extreme that can wipe marks; a short one does not. So "unchanged by quiet, sleep, absence or tempo … holds exactly" is false for any channel on those sectors.
- §3.1(c) lists creep, the front end, the readers and sampling, but not this.
- **Repair (keeps the core).**
  - (a) Type the record's sectors as *exogenous-memoryless* (perceived features after the front end; reflex-free body reads with no dynamics) or *endogenous* (plant, efference, consequences).
  - (b) State RI-H exactly for channels whose Φ reads only the first type. For the second, state the composite fact: "the bank holds the dominant extremes of her own response's path, and her response carries her body's and policy's clocks".
  - (c) Restate the `own.time` rows: at λ = 0 a row changes P only through the endogenous sectors' motion during the gap.
  - Alternatively, restrict Φ to exogenous sectors and give the plant its own typed channels marked rate-dependent. Either way every proposition of §3 stands on its stated domain.

**S2 (serious; §2.1 "why instantaneous", §11 F1 and F6). On raw samples at λ = 0, one sample's extreme counts in full whatever its duration, so sensor artefacts and noise maxima are held until dominated.**
- **The trade-off.** Rate-independence means duration carries no evidential weight. A one-frame tracker glitch (a face lost for a tick, a feature jumping to its range) is a full extreme. It moves every radius below its amplitude and is held for life under H-pure with W-keep, until a larger opposite swing.
- **Why r₁ does not help.** Setting r₁ at the noise floor removes small oscillations, not spikes. Noise maxima also grow over a life (≈ σ√(2 log T)), so the held curve's small radii come to reflect the largest noise excursion so far, not her history.
- **What F6 covers.** F6's shrinkage protects the readers' density but not the state that everything reads.
- **Repair (keeps exact rate-independence).**
  - (a) Use the gap invariance: drop samples whose front-end confidence is below a learned level (a missing sample is a gap, and gaps change nothing), so a glitch becomes a gap rather than an extreme.
  - (b) State, beside the singular evening, the fact that under λ = 0 a one-tick extreme and a one-hour extreme are the same mark.
  - (c) Type each coordinate's admissibility by its front end's outlier rate. These change no proposition.

### 2.3 Minor

- **m1 (§2.2 "variational form").** (STEP) is not "one dissipation potential".
  - A doubly nonlinear law 0 ∈ ∂R(ṗ) + (p − u) with R = r|ṗ| + ṗ²/(2λ) is Bingham: it relaxes to the band edge. That is the form DM2 itself rejects.
  - Relaxation inside the band is a drift added to the sweeping process: −ṗ ∈ N_{[u−r, u+r]}(p) + λ(p − u), Moreau's process with a Lipschitz perturbation (well-posed: Edmond and Thibault 2006, prior reading). (STEP) is its catch-up discretisation with an exact drift substep.
  - **Repair:** say so, and keep Mielke's energetic form for λ = 0. Credit Mayergoyz's aftereffect models and Kuhnen and Krejčí's creep operators as the field's two standard placements (separate operator, or stochastic), against which "one rate inside the step" is the new part.
- **m2 (§3.9, §6.4). The identity, stated exactly, and what the read files.**
  - Rainflow closed at the maximum = the finite sublevel H₀ bars *plus* one cycle of range max − min, which closes the essential bar (N7: 300/300 with it; "equal the finite bars" alone needs that sentence).
  - Closing at the maximum also closes the *residue*, so R-forgot, as defined, includes the held part.
  - **Repair:** R-forgot := the online closed cycles of the open path (the rainflow stack's popped pairs, which the bank's witnesses already give), and R-held := the residue. The H₀-closed diagram is their union, which is the exact relation.
- **m3 (§3.5). REPROJ against the stale state.**
  - The stale state is within δ of the exact one, which beats REPROJ's 2δ in the worst case.
  - In practice REPROJ is exact whenever the witness tick does not move (N6: 1932/2000), its worst case is 0.39δ, and it is worse than stale in 10/2000.
  - **Repair:** state both bounds and use REPROJ clipped to [p_stale − δ, p_stale + δ]. It stays exact when the witness is stable and is never worse than 2δ, and the clip records when the witness moved.
- **m4 (§4.1–4.2). The atom at zero cannot be fitted by a projected gradient.**
  - The posterior weight of λ_j = 0 against the slab is a Bayes factor, not a gradient step.
  - **Repair:** make "λ_j leaves 0" a KEEP-S move (a U3 instance, tested at the line's level), with the gradient fitting λ_j only inside the slab. That also makes BAR's indicator "λ_j = 0" a tested state.
- **m5 (§6.3). The band's coverage.**
  - By exchangeability of the B + 1 replicates around a pooled reference that is symmetric in them, ĉ_α covers D₀ = ‖d_{μ^{(0)}} − d_{μ̄}‖ exactly in finite samples.
  - Coverage against the model's stationary law adds ‖d_{μ̄} − d_∞‖, and the factor (1 + B^{−1/2}) bounds that only heuristically. Replicates must also start from independent states.
  - **Repair:** state the exact part and the heuristic part. Or estimate ‖d_{μ̄} − d_∞‖ by a split of the replicates, and draw starts from the tape.
- **m6 (§2.2, §3.1(b)). Two small statements in RI-H.**
  - The witness is updated "when the clamp is active". Under dwell the clamp stays active, so the witness tick moves to the repeat. The state, credit and REPROJ are unchanged, but the kind-2 witness is not dwell-invariant. **Repair:** "when the clamp moves p".
  - The deeper-layer tick bound needs a factor 1/Δc (hysterons are ramps of slope 1/Δc).
- **m7 (§6.1). "Drives nothing" overstates.**
  - The P-shape proposals choose which candidates KEEP-S tries, so the read shapes births (power, not validity).
  - **Repair:** "drives nothing except the proposal family, which affects power only".
- **m8 (§10). Expressivity against nonlinear recurrent cells.**
  - A ReLU recurrent unit implements a play exactly: p ← u − r + ReLU(p − u + r) − ReLU(p − u − r). The relaxed play is a gated version of the same.
  - So the bank's advantage over RNNs is an exact inductive bias (wiping, IDEM, RPM by construction; one-hot or geometric credit with no backpropagation through time), not expressivity.
  - "The smallest extension of a diagonal SSM step that adds dominance" is plausible but unargued. **Repair:** state it against ReLU or gated RNNs, and drop or argue "smallest".

### 2.4 Hand-coding and switches
- Nothing named. The two illustrations (an effort swing; a circumplex-like loop) are marked.
- §5.3's sentence ("a mark on a channel that came to track another party's signals is kept through his absence … because those rows say so") is a placement fact for one cell of the table, and it chooses no cell.
- H-pure, H-creep-learned and H-creep-floor are three priors of one parameter, and none is "as defined". This closes CCDL1's and CCDL2's wording point.
- IS-9's placement for need species decides nothing.

---

## 3. Originality and expressivity against prior work

**DM1.**
- **Against attention and metric learning.** Retrieval is Nadaraya–Watson attention in a position-dependent Fisher metric. RFM/AGOP is the global, labelled, noiseless case of the consequence term. Softmax similarity W_QᵀW_K is one global form, and it has no floor that guarantees injectivity.
- **Against perception models.** The re-measurement member is the Bayesian-observer discriminability of a cue against a key (Feldman–Griffiths–Morgan; Wei and Stocker), placed inside a consequence Fisher metric as its floor. The combination, used as a memory's comparison metric, is new as far as I found. Each half is classical (m5).
- **Against motor-control and quantal work.** The relative quantal criterion against generic resolution is new against Stevens and against the uncontrolled-manifold literature (Scholz and Schöner), once it is stated on the percept side (S1).
- **Against contingency detection.** The contingency component is Watson's forward contingency, made a life-long, causally conditioned e-test whose certified regions become units. That is new as a birth rule.
- **What it adds to the state space.** Expressivity of the state space: none, by its slot. What retrieval resolves: narrowing as well as sharpening.
- **Against SSMs and memories (S4, Mamba, fast weights, NTM, Hopfield).** None of them carries a metric of comparison. DM1's table (§12) is right that this is a geometry, not a transition.

**DM2.**
- **Against Frydrych 2026,** the closest prior work, now confirmed in the original abstract: relays with learned thresholds and an extremum stack, as an attention replacement. DM2 differs in four ways:
  - the input is an agent's typed, need-free raw record, not tokens;
  - creep sits inside the same semigroup;
  - channels are born by a level-controlled test, layered by birth order;
  - reading another through her body uses a carried-state Prandtl–Ishlinskii inverse.
- **Against S4 and Mamba.** SCAN-λ is a correct, small, new statement: diagonal affine scans and the play's clamp scan are the two corners of one semigroup.
- **Against ReLU RNNs** (m8): the gain is the inductive bias, not reach.
- **Against attention, fast weights and Hopfield:** DL2's quotient table carries over, with the new row that dwell and gaps *of the record* are quotiented (§9.2), within S1's scope.
- **The rainflow–H₀ identity** (N7) is not in any source I found. It is easy to prove by the elder rule on a path started and ended at its maximum, and is worth writing as a lemma.

---

## 4. Joins, special cases, counts

**Special cases.**
- DL3 is DM1's memory member without its y-term, i.e. 𝓘_c alone.
- DL1's absolute quantal read is DM1's body member with Ḡ ignored.
- In DM2, DL2's bank is the a = 1 sub-semigroup of SCAN-λ, and a diagonal SSM step is its clamp-free sub-case. DL2's input z̃ is DM2's design alternative I-tick.

**Joinable: yes, and they meet in three places.**
1. DM2's channel births are KEEP-S components. They fall under DM1's per-component regimes and complement-style nulls, and DM2's version-free input means DM1's transports T_v need not carry the bank.
2. DM2's hysteron coordinates are κ-candidates. So DM1's memory member can compare moments in coordinates that include the order of past extremes, and DM1's record p then sees dominance.
3. DM2's design alternative "bank in the learned reading pathway" is the seam with DM1's body member. A hysteretic reading R_L has boundary hysteresis, which DM1's source-share read would attribute to "learned reading".

**Counts (whether the join stays one operation).** The two designs count commit laws differently. DM1 has 4 laws, U1–U4. DM2's L1–L6 are DL1's commit *steps*, and they map onto U1–U4 as follows: L1 → U1; L2, L6 → U2; L5 → U3; L3, L4 → U4.

| | Write rules | Kinds of state | Commit laws (DM1's measure) | Tick laws added | True-state compartments added |
|---|---|---|---|---|---|
| DM1 | 2 | 2 | 4 | 0 | 0 |
| DM2 | 2 | 2 | 4 (its 6 steps map onto U1–U4) | 1, (STEP) | 1, P (a cache of the record under A-life) |
| DM1 + DM2 | 2 | 2 | 4 | 1 | 1 |

- The joint operation stays one operation by every measure the line has used.
- No repair above adds a rule, kind, commit law or compartment. S1 on DM1 changes the quadratic form. S2 on DM1 adds one mixture component, under U2 and U4. S4 on DM1 changes one quantifier. m2 on DM1 replaces the detector inside U3. m4 on DM2 moves the atom into U3.
- The tick-law count should be reported from now on, beside the commit-law count: DM2's (STEP) is the line's first new tick law since the play bank.

**Hand-coding and switches (checked).** No mechanism in either design names a situation, a behaviour or an emotion category. Every illustration is marked. No switch is decided. Both designs write every row side by side, and neither calls a row the reference.

---

## 5. Strongest operations and slots for round DN (a deepening round; 2 designers, 1 critic, daily pace from Wednesday 03:00 KST)

**Strongest operations.**
1. **The join with DM1's memory member as its one comparison metric.** It needs a background component and narrowing stated as peakedness (S2), the cue's own Σ_y (m4), and both exposure effects reported (m6). It is the line's cleanest single object: one information, floor, warp and narrowing with no relative constant.
2. **DM2's relaxed play bank** as the kind-1 compartment that forgets by dominance, with creep as one scalar per channel inside one semigroup. RI-H needs to be stated on typed exogenous sectors (S1), with confidence-gated samples (S2).
3. Runner-up: **DM1's body member on the percept side,** with a cone-consistent complement null (S1, S4), and the contingency component as the strict-row repertoire route.

**Slots.**

| File | Starts from | Slot |
|---|---|---|
| DN1-*.md | deepening (DM1) | **The join, certified on the percept side and compared in one metric.** Quantal cells on 𝒜 = MMᵀ against its box average, with the cone-form complement null and its denominator (S1, S4). The body member's observation stated and argued (C^vis), with plant reads as an alternative and their fact (S3). The memory member with a background component, narrowing as peakedness, Σ_y for the cue, and the two exposure effects with their net read (S2, m4, m6). The detector as a per-group conformal martingale on each component's own factor (m2); slab weights (m1); attribution (m5). Final count with tick laws. |
| DN2-*.md | deepening (DM2) | **Dominance on typed exogenous sectors, joined.** RI-H stated per sector type, with endogenous sectors' clocks written as facts and `own.time` restated (S1). Glitches as gaps by confidence gating, and the one-tick-equals-one-hour fact beside the singular evening (S2). (STEP) as a perturbed sweeping process (m1). The atom at zero as a KEEP-S move (m4). R-forgot and R-held from the open path, with the rainflow–H₀ lemma proved (m2). REPROJ clipped (m3); the band's exact and heuristic parts (m5). Hysteron coordinates as κ-candidates in DN1's metric, and the joint count. |

**Critic (one):** mathematics, originality in the original, and the Principles in one review.
- Re-derive the percept-side criterion and its complement null.
- Check that the background component restores the unlived value without breaking the floor or NC.
- Check RI-H's sector typing against the record's actual sectors.
- Check the rainflow–H₀ lemma's proof.

No operator switch is decided. No new prompt text for Claude is proposed.

---

## 6. Sources

**Read this session (web; records or abstracts):**
- Frydrych, *Preisach Attention: A Hysteretic Model of Sequential Memory*, [arXiv 2605.23603](https://arxiv.org/abs/2605.23603) (abstract page).
- A search for a rainflow–persistence equivalence found none. Adjacent records: [J. Appl. Comput. Topol. 2025, s41468-025-00224-w](https://link.springer.com/article/10.1007/s41468-025-00224-w) (0-dimensional persistence for univariate functions); [arXiv 1805.06403](https://ar5iv.labs.arxiv.org/html/1805.06403) (H₀ on 1-D signals).

**In the record:** DM1; DM2; round DM's 00-brief.md; critic-CCDL1.md; DL3 §0–§2; report.md (summary and Report 114); problem-core-operation.md; brief.md.

**Prior reading, not re-checked:**
- Fisher's identity; Orchard and Woodbury 1972; Louis 1982; Efron 2011 (Tweedie).
- Feldman, Griffiths and Morgan 2009; Wei and Stocker 2015, 2017; Ganguli and Simoncelli 2014; Maye, Werker and Gerken 2002.
- Stevens 1989; Scholz and Schöner 1999.
- Vovk et al. (conformal test martingales); Shin, Ramdas and Rinaldo (e-detectors).
- Moreau's sweeping process; Edmond and Thibault 2006; Mielke and Theil 2004; Brokate and Sprekels 1996; Mayergoyz (aftereffect); Kuhnen and Krejčí 2009; Brokate, Dreßler and Krejčí 1996.
- Chazal et al. 2018 (DTM bands); the elder rule for H₀.

No dataset or code was downloaded, and no experiment was run.
