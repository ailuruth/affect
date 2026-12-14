# Critic CCX1 on round CX: mathematics and internal consistency (CX1–CX6)

Critic CCX1, round CX (a widening round; full pace), 2026-12-14. Angle (00-brief.md, Critique table): shapes, well-definedness, claimed derivations and special cases re-derived, stability, what is learned and what is set.

| Design | Serious | Minor | Fatal |
|---|---|---|---|
| CX1 need as her own response mechanism | 3 | 6 | no |
| CX2 need as a privacy loss | 2 | 4 | no |
| CX3 one certificate for every switching sequence | 2 | 4 | no |
| CX4 the tropical frontier | 2 | 4 | no |
| CX5 what she did not cause selects what lasts | 2 | 4 | no |
| CX6 the join typed by its readers | 2 | 5 | no |

**What I read this session.**
- Round CX's 00-brief.md (binding); problem-core-operation.md; brief.md (Goal, Long-term goal, Principles 1–10); constraints.md §§1–3 with the 2026-12-01 annotations; problem-internal-state-v2.md (the constraints carried from IS-9).
- report.md: the summary after round CW, Report 99, the open-questions list.
- Round CW: critic-CCW1.md in full (my predecessor; its Z1–Z6, §§3–11 and checks K1–K8); critic-CCW2.md and critic-CCW3.md at their headers and CX-slot tables; CW1 through the critics' sections on it.
- All six round-CX designs in full.

**Rules kept.**
- The strongest form of each design comes first.
- Every objection carries a repair. A design is fatal only if no repair keeps its core. None is.
- **S** marks a serious objection: a stated claim, definition, derivation, special case or guarantee fails as written, or two designs that must meet contradict each other. **m** marks a minor one: a constant, a scope, a bound that is right but loose or mislabelled, a missing caveat.
- No operator switch and no recorded reading is decided. Where an objection touches IS-9's reading of "world", the reading of her voiced words or of occlusion, I say what holds under each.
- No design names a situation or behaviour in its mechanism. Marked illustrations are not treated as parts.
- Checks are short evaluations of equations in /tmp/claude-0/ccx1/ (§10). None models her, a partner or a situation.

---

## 1. Summary

| Design | What re-derives | Main serious objection(s) |
|---|---|---|
| **CX1** | (RN): dπ^J/dπ = e^{Σ_{k∉J}μ_kQ̃_k}Z_μ/Z_{μ^J}; the bound \|log ω\| ≤ Σ_{k∉J}μ_kQ̄_k (Z-ratio ∈ [e^{−ΣμQ̄}, 1]); the two Poisson estimators by the PGF exp(c(E[1 ∓ X/c] − 1)) = e^{∓Q}; the boosting variance e^{2Q + E X²/c}; (OBS-MSG) and A^mis ⪰ 0; the 1/(1 − f) inflation; Prop. DE for linear statistics; POS(a)–(b). | **S1.** SELF-MAR's (R-lat) fails for the join's window-level typing: a window typed occluded (R = 0) by her emission late in the window discards samples she had already read and acted on, so the response depends on the values it removes. **S2.** (REF) takes the *common divisor* of the site monomials, which is the wrong lattice operation for positivity: a block whose site types are gated by different needs gets J_b = ∅ and still locks in. **S3.** Prop. DE covers only linear statistics. The age with resets at actual takeovers and the injected mass are not linear, so §3.5's "removed at reference J_b" fails, and CCW1's S1 on CW5 is reclassified, not repaired, in a way that contradicts SORT(b). |
| **CX2** | Prop. RD(a) (∫p_η^αp_0^{1−α} = e^{A(αη)−αA(η)}); the Gaussian zCDP case; the bounded-range αε²/8 bound (Hoeffding on A along the ray); D_α(P‖Unif_K) ≤ log K; Prop. C(a)'s LLR factorisation under (W1); C(b) by the chain rule; §4.3's reading-neutrality; AMP(a) at equal covariances; AMP(c) by data processing. | **S1.** The ledger Λ_T is a path quantity, but it is stated as a bound on a divergence between laws ("D_α ≤ Λ_T(α)", (PP), the header). Without a deterministic budget, a filter, or an odometer this is ill-typed and false on paths where Λ_T is small (K2: joint D₂ = 0.49 against path values 0.022 and 0.68). **S2.** Prop. AMP(a) and (MARK) fail per path for the marks the design cares most about, precision marks: shared evidence on two posteriors of different precision creates a mean shift (K3: 0 → 1.67). |
| **CX3** | Prop. P(a) by the zeta transform; P(b); U(a)'s domination; U(c) as Rothblum's index on N^∪; FIB(a)–(c); Prop. J's decomposition; X4's open-mode radius 0.724; ρ̂(conv 𝒜) = ρ̂(𝒜). | **S1.** Prop. P is the Jacobian at frozen gate weights. The gates are functions of the carried body, so the closed-loop Jacobian carries Σ_L F_L ∇G_L(μ(x))ᵀ, which lies outside conv{J_S} (K5: vertices 0.5, true 1.5). Prop. P(e) ("free of every gate value") and Prop. J's rebuttal of CCW1's S2 on CW1 hold for exogenous gate signals and for boundedness, not for the incremental certificate. **S2.** The union certificate ρ(N^∪_𝔢𝔢) < 1 is strictly more conservative than the per-mode common r it claims to equal: N_vr ≤ r for all v does not imply N^∪r ≤ r (K4: per-mode rate 0.9 and true JSR 0.9, against ρ(N^∪) = 1.8). |
| **CX4** | The max-of-independent-arcs density Σ_jf_jΠ_{l≠j}F_l; (CENS); residuation; Prop. SW's three inequalities; Prop. LY by Jensen; Prop. ID; NX's nonexpansiveness; the reverberation identity. | **S1.** (SYNC) and (CRIT) put mixture weights ω_j in front of the exact max density. The arc part then integrates to Σ_jω_jPr(j critical), not to Σω_j (K6: 0.29 instead of 1), so the "exact" site is not a likelihood, and the critical root's prior is set by ω rather than by the arcs. **S2.** Prop. DQ conflates two max-plus structures. The release map is max-plus at every temperature (it is the model). What dequantizes is the inference over critical roots, whose limit is a max over log-density scores. With ω_∅ > 0 the zero-noise posterior at any off-model gap goes to the unexplained component, not to the argmax (K6b). |
| **CX5** | Replicator on log-likelihood = Bayes over the index; FL(a); FL(b)'s barrier log((M+1)/ε) (mixing only helps the trailing clone); C3's 5.70 nats; the reverberation bound e^{−13.8L_e/T₆₀}. | **S1.** (DISP) compares the naive pool with the *weakest* clone on the present tick. During any other regime the weakest clone is an old memory far from the data, and a broad germline beats it on the first co-stimulated tick (K8). Old memories are then erased by any activity, not only by new specificities, so Props RT and LT fail as written. **S2.** "CW5's ℛ♯ is the M = 2 corner" holds only at w = 0 and needs four rule changes (naive centre at the held mean, time-varying share π_t, takeover threshold 1 − ε_N instead of ½, collapse instead of carried abundances). ℛ♯ is a corner of a family that contains CX5, not of CX5. |
| **CX6** | G-smooth(a)–(c) (∂μ = e^{−ce^v}e^v(∇c + c∇v)); (DES)'s exact ratio; C2's typed reset (0.0274); (OBS-L) and Prop. OI; LW^S by nesting of labels; NB′(a)–(c); NF^R(a)–(b),(d) by the intersection over readers. | **S1.** CERT(a)'s tick-uniform r rests on "joint PSD site curvature ⇒ γ_ba ≤ β_ba·m_b with tick-independent β". Joint PSD bounds the *whitened* coupling by 1, not γ_ba/m_b, which grows as √(F_a/F_b) (K10: 10, 100, 1 000). This was my predecessor's suggested repair (CCW1 m1 on CW6), and it is incomplete. **S2.** Prop. Q2′(b)'s weighted-conformal coverage needs the leak's law given the descriptors 𝔡 to be the same on solo and on emission windows. The descriptors are not sufficient for the leak, and need moves the waveform within a descriptor cell (K11: nominal 0.90, realised 0.27 with density ratio 1). |

**Verdict in one line.** None is fatal. Every core survives its repair. The thirteen serious objections are of five kinds:
- **A claim stated per path or per law that holds only in the other sense:** CX2 S1, CX2 S2, CX1 S3.
- **An intersection or a max taken where a different lattice or matrix operation is needed:** CX1 S2, CX3 S2, CX6 S1 (uniform bound), CX5 S1 (weakest instead of best).
- **A frozen-parameter derivation applied to a state-dependent quantity:** CX3 S1, CX5 S2.
- **A likelihood or limit that is not what it is called:** CX4 S1, CX4 S2.
- **A missingness or coverage condition assumed where the join's typing breaks it:** CX1 S1, CX6 S2.

---

## 2. Where the designs meet: consistency findings

**Z1. One quantity under three names: CX1's ω, CX2's ℓ and CX6's ϖ.**
- Her act law is π_act = π_hab·e^{−Σμ_kQ_k}/Z_μ. Then:
  - CX6's (DES) weight per act is ϖ = π_hab/π_act = Z_μe^{Σμ_kQ_k};
  - CX1's design derivative to J = ∅ is ω^∅ = e^{Σμ_kQ̃_k}·Z_μ/Z_0, with Z_0 = 1, the same number;
  - CX2's realised loss per act is ℓ = ⟨η, T⟩ − A(η) with η = μ, T = −Q, A = log Z_μ, so ℓ = −log ϖ.
- So CX2's L_T over a set of acts is −log of CX6's product and of CX1's cell-𝔡 = ∞ product. CX1's variance exp(ΣD₂(π^∅‖π)) and CX2's Prop. IW (ESS fraction exp(−D₂(P⁰‖P^•))) are the same identity, E_P[w²] = E_{P⁰}[w]. CX1's PT′ estimators supply Z_μ without bias, which CX6's (DES) and CX2's (RD) both need.
- **The join should hold this once:** one per-act log ratio, accumulated by CX2's ledger, applied by CX1's typing, used by CX6's site weights. It costs one scalar per act, which the act already computes as its normaliser.

**Z2. Three positions on the same reader.** Blocks read at zero deficit whose evidence sites are shaped by her acts:
- **CX1:** likelihood tier, unweighted (SORT(a)); weighting only as the misspecification row 𝔡 = ∞.
- **CX6:** weighted to the habit's act design by ϖ as the reference (RT-b), with gate factors at their actual values.
- **CX5:** gated evidence excluded from lasting content entirely.

Each is internally consistent with its own claims, but they cannot all be the join's. Two facts settle what each buys:
- CX6's design is a hybrid: acts at the habit, gates at the actual μ. It is the design of no life. So its stated reason ("the never-needy design is the best approximation under misspecification", §0.1) does not hold as written (CX6 m1).
- CX5's exclusion is the only one of the three that is per path for content, and CX1's is the only one that is efficient under correct specification. The choice is a design choice, not an operator switch. I record it as a CY slot (§11).

**Z3. The reference set per block: by sites (CX1) or by readers (CX5, CX6).**
- CX1: J_b = needs dividing every site monomial of b. CX5: 𝒦_b = needs gating every reader of b. CX6: R(b) = ∩ over readers of their gate supports. CX5 and CX6 agree.
- IS-9 per need is a statement about readers. So the reader rule is the one IS-9 needs, and CX1's site rule gives up IS-9 in exactly its positivity corner (CX1 m4).
- Both rules are intersections, and both leave the same hole: a block whose readers (CX6) or sites (CX1) sit under different needs. CX6 states the hole (§1.5, failure mode 4). CX5 does not (CX5 m3), and CX1 claims the opposite (CX1 S2).
- **The consistent form:** the reader rule for IS-9, positivity checked against it (does the readers' design charge any site type of b?), and, where it does not, a split of b by reader set, which CX6 already lets the commit propose.

**Z4. Resets at actual takeovers: CX1 against CX6.**
- CX1 §4.5 treats a takeover as a likelihood event and keeps CCW1's K4 gap (0.027 against 0.42) as "a property of the tier".
- CX6 resets the clock only at the R-label's resolution (C2: 0.0274 both ways).
- By CX1's own SORT(b), the age is a design statistic, and "age since the last reset" is a function of the reset times. So CX1's reading contradicts its own tiering (CX1 S3), and CX6's typed reset is the repair CX1 needs.

**Z5. The certificate: CX3, CX4, CX5, CX6 and the elementwise max.**
- CX3's N^∪ and CX4's N̂ are the same matrix, the entrywise max over visited comparison matrices.
- Its support is the right object for *typing* (which chains exist across modes; CX3's switched Jordan chain is real, X1).
- Its spectral radius is the wrong object for the *verdict*: the lifetime condition is a common r with N_vr ≤ κr for every visited v (a linear program; Mason and Shorten's copositive function, Rantzer's max-separable storage). CX3 S2.
- CX4's left bracket exp λ_⊗(log N̂) is a lower bound on the JSR of the comparison set, not of the true kernel (CX4 m3). It certifies that the *comparison* certificate fails, which CX3's X4 shows can coexist with true contraction.
- CX5's Doeblin contraction of the index root and CX4's sup-norm nonexpansive latches are two blocks a switched certificate can take whole, each with its own rate (CX5 m1 corrects the rate).
- On the gate, CX6 is right and CX3 is right only for boundedness: an incremental certificate needs the smooth gate, because the gate's derivative enters the loop (CX3 S1).

**Z6. Leak beyond the voices she has made: four routes.**
- CX1 POS(c): outside the calibration support, the statistic is missing.
- CX2 SENS: a declared physical worst case over the innate range.
- CX5 LK: a mask over her emission support plus reverberation physics, for lasting state.
- CX6 Q2′: the envelope rung plus weighted conformal inside it.
- Only CX2's and CX5's are guarantees that do not rest on a conditional-invariance assumption. CX6's conformal bound needs one (CX6 S2). **The join should take the maximum of the conformal bound and a declared physical bound inside 𝔈**, and the envelope outside it.

**Z7. The readings of her voiced words.**
- CX2 §4.3 shows the law-level ledger is reading-neutral: the per-tick losses computed against the (P) twin sum, in KL, to the divergence between the (S)-level joint laws. I re-derived it: the never-needy program's kernel evaluated on her history is the (P) twin's kernel, so the chain rule factorises the (S) joint law with (P) conditionals.
- CX6's LW^S is exact per path under both readings at a cost in reach.
- They are compatible: CX2's statement is in law, CX6's per path.

---

## 3. CX1: need as her own response mechanism

### 3.1 Strongest form
- One clause (d″) gives every reader its message by its tier, using Rubin's two tiers:
  - likelihood readers take observed messages and drop the mechanism;
  - design readers take their sites at a reference design through an exact Radon–Nikodym weight;
  - satisfiers take observation at weight 1.
- The weight needs no learned propensity, because her act law is her own exact tilt, with full support, a per-tick bound and a unit value at satiation.
- The missing-information principle (A^obs = A^com − A^mis) keeps the fill out of every learner and clock, as an identity.
- Positivity decides between reweighting and typing as missing, and CW1's envelope follows.
- CW3's ignorability, CW5's cut and CW1's solo-window selection are each placed in a tier. This is the cleanest principle the round offers for need-shaped exposure.

### 3.2 Audit (re-derived)
- **(RN).** π^J/π = e^{Σ_{k∉J}μ_kQ̃_k}·Z_μ/Z_{μ^J}. ✓. Since Z_μ/Z_{μ^J} = E_{π^J}[e^{−Σ_{k∉J}μ_kQ̃_k}] ∈ [e^{−Σμ_kQ̄_k}, 1], log ω ∈ [Σμ_kQ̃_k(u) − Σμ_kQ̄_k, Σμ_kQ̃_k(u)], so \|log ω\| ≤ Σ_{k∉J}μ_kQ̄_k. ✓.
- **The Poisson estimators.** With N ~ Poisson(c) and i.i.d. marks of mean Q̃, E[Π(1 ∓ X/c)] = exp(c(E[1 ∓ X/c] − 1)) = e^{∓Q̃}. ✓. Variance of the boosting product: exp(c(E[(1 + X/c)²] − 1)) = e^{2Q̃ + E[X²]/c}. ✓.
- **(OBS-MSG).** The Gaussian marginal of Ry, its curvature and score. ✓ (up to m1). With independent noise, A^mis is the curvature of the missing coordinates, and the scalar inflation is 1/(1 − f). ✓.
- **Prop. DE** for linear statistics, by E_P[(dP^J/dP)g] = E_{P^J}[g] term by term. ✓ (scope: S3).
- **POS(a)–(b).** Mutual absolute continuity at the act level; G_s(μ^J) ≤ G_s(μ) for μ ∈ [0, 1]^K. ✓.
- **SELF-MAR** as sequential MAR relative to the full record: p(R | Y) = Π_tp(R_t | observed past) is a function of Y_obs, so Rubin's condition holds "everywhere", not only at the realised pattern. ✓ under (R-lat) and (R-closed) (but see S1).

### 3.3 Objections and repairs

**S1. (R-lat) fails for the join's window-level typing, so SELF-MAR does not hold for windows typed as wholes.**
- *The claim.* §4.1: "(R-lat) her emission at t is drawn before the samples it occludes are read", hence p(R_s | y_s, 𝓡) = p(R_s | R_sy_s, 𝓡) for "every site whose response R_s is set by her (gates, occlusion, scoring, reactivation)". §3.2: "R = 0 on windows typed occluded" by EDGE.
- *Why it fails.*
  - A window's rung, its envelope test and the masked-intake bit are decided from her emission over the whole extended support [τ₀ − L − ℓ̄, τ₁] (CW1's EDGE; CX6's (ACC^𝔈) and (MASK)).
  - Whenever a window spans more than one act tick, her emission late in the window is drawn from an act that read the window's early samples.
  - So R for the early samples (set to 0 when the late emission leaves the envelope) is a function of those samples' values, which the reader then treats as missing. Relative to the reader's observed data, that is selection on the discarded values: MNAR.
  - It is not CX1's coarsening route (a1), because entering the pattern as a covariate does not restore what the pattern depended on.
- *Under the reading that occlusion is world* (cell 𝔡 = 0), the per-path statements still hold given the record. What fails is the likelihood readers' ignorability (SORT(a)) for the early part of such windows.
- *Repair (keeps the core; no rule).* Make the response causal: a sample's response may depend only on emissions drawn before it was read. Two forms:
  - type occlusion per sample (or per sub-window shorter than the act latency), backward over the echo tail only;
  - or keep a window's pre-emission prefix as observed, with its own message, when the window is later typed occluded.
  Either makes (R-lat) a typing constraint on the access rule (C1), and SELF-MAR then holds as stated.

**S2. (REF)'s common divisor does not repair lock-in, because positivity needs a different lattice operation.**
- *The claim.* §3.3: "The reference must therefore charge the block's own sampling support. So J_b holds exactly the needs whose gate divides every site monomial of b." Statement 6: "A block that learns only under need ages on its own sampling design, so it no longer locks in."
- *Why it fails.*
  - P^J charges site type s iff supp G_s ⊆ J. Positivity asks for a J that charges *some* site type. The minimal such J are the minimal supports, and the common divisor is their meet.
  - K1: a block with one site type gated by k and one gated by l has J_b = ∅. Every site gets G_s(μ^∅) = 0, the age never advances and the injected mass stays 0. That is CCW3's lock-in again.
  - The same block is also the case CX6 and CX5 meet by the reader rule (Z3), so the hole is shared. Only CX1 claims it closed.
- *Repair (keeps the core).*
  - Take the reader set for IS-9 (Z3), then check positivity against it. Where the readers' design charges no site type, let the commit split b by reader set (CX6 §1.5).
  - If the site rule is kept, define the reference as the *join* of the minimal supports (the smallest J charging every site type), and list the larger positivity corner it creates (it is then non-empty for every block with two differently gated site types).

**S3. Prop. DE covers linear statistics, but the age and the mass are not linear, and CX1 keeps resets at actual takeovers.**
- *The claims.* §3.5: block design (τ_b, exposure, π_b) "removed at reference J_b (in law under 𝔡 > 0; per path for gate factors)". §4.5: CCW1's S1 on CW5 "is an instance of NP … CX1 therefore records S1 as a property of the tier, not a defect. The reset is evidence. The mass per unit of reference age is design."
- *Why it fails.*
  - DE weights each site by its own design ancestors. That gives E_P[F] = E_{P^J}[F^ref] for F linear in the site messages. The age with resets is τ_b(t) = Σ_{s > last reset} δτ_s. It is not linear in messages, because the last reset is a stopping time of likelihood quantities (w), which gated evidence moves.
  - π_b = 1 − S(τ + δτ)/S(τ) is nonlinear in τ even without resets.
  - So at 𝔡 = 0 the age is not "per path for gate factors": the reset times read μ through w. And at 𝔡 > 0 the in-law equality does not follow from DE.
  - SORT(b) says a design statistic is valid "only at the design that defines it". Age since a need-driven reset is not a statistic of P^{J_b}. CX1's reclassification therefore contradicts its own tiering. CCW1's K4 numbers (0.027 against 0.42) stand.
- *Repair (keeps the core).* Two routes, both inside (d″):
  - reset τ_b only at the J_b-label's resolution, with δτ at a J_b-centre (CX6's typed resets, Z4). Then τ_b is a function of design-tier inputs only, and the per-path statement for gate factors holds;
  - or, at 𝔡 = ∞, weight the whole age *process* by the cumulative path ratio dP^J/dP|_{𝓕_t}, which is valid for any measurable functional, nonlinear ones included, at the variance CX1 already prices.

**m1. (RΣRᵀ)⁻¹ is singular when R is a projector of rank below n_s.** §2 defines R_s as an orthogonal projector in Σ's metric. Then RΣRᵀ has rank r < n_s. *Repair:* use a selection matrix R ∈ ℝ^{r×n_s}, or the Moore–Penrose inverse; the formulas are unchanged on the observed span.

**m2. The closed form of ω assumes an energy linear in μ.** §3.4 includes "its share of the order-1 and union pieces" in Q̃_k. The union pieces carry products Π_{j∈L}μ_j (CW6 LW), so setting μ_k = 0 for k ∉ J also removes cross terms. *Repair:* write ω^J = e^{E_μ(u) − E_{μ^J}(u)}·Z_μ/Z_{μ^J} with E the full act energy, and bound \|log ω\| by 2·sup_u\|E_μ − E_{μ^J}\|. Every listed property survives.

**m3. "E_P[(dP^J/dP)²] = exp(Σ_τD₂(π^J_τ‖π_τ))" holds only when the per-tick D₂ are deterministic.** By the tower rule it is E_{P^J}[Π_τe^{D₂,τ}] with D₂,τ predictable. *Repair:* state it as ≤ exp(Σ_τ sup D₂,τ), or as the expectation above.

**m4. Prop. Z contradicts POS(d).** Prop. Z: "Design readers with j ∈ J_b. The block is read only under j's gate, so its effect on the act is zero at μ_j = 0 by the gate." But J_b is defined from b's *sites*, not its readers, and POS(d) itself describes a block "read at zero deficit" with J_b ≠ ∅, whose revisability "carries J_b's past intensity". *Repair:* restate Z with POS(d) as its exception, or adopt the reader rule (Z3), under which Z holds as written.

**m5. The thinning products are non-negative only if X_n ≤ c.** §3.4 calls the estimator "unbiased, non-negative". *Repair:* state the mark bound X_n ∈ [0, c] (PT′'s acceptance needs it anyway).

**m6. POS(c)'s "support" needs a finite-sample definition.** The support of a continuous descriptor law is not observable from finitely many windows. *Repair:* take CX6's conformal region 𝔈 as the operational support, with its miscoverage booked in A1.

### 3.4 One operation?
- **Rules and kinds:** 2 and 2. (d″) is a typing of messages in rule 1. J_b is read off the wiring. Λ^J_W (under 𝔡 > 0) is a fast scalar.
- **Exceptions:** CX1 counts −1 net apart. Against CX6, whose Clause RT already holds the three clauses as one, CX1 enters at 8 folded and 14 apart, +1 if the positivity corner is counted apart.
- **Repairs:** S1 adds a causality constraint to the access typing; S2 changes one definition; S3 changes when an existing field resets. None adds a rule or a kind.

### 3.5 Learned versus set
- Learned: nothing new. ψ, s, α, κ as in CW5.
- Structural: kind(ϱ) per reader (argued from Rubin's tiers), J_b (derived from wiring), δ = 0 (argued: unidentified).
- Cell 𝔡: a reading, never set. ✓.

---

## 4. CX2: need as a privacy loss

### 4.1 Strongest form
- Every route by which a deficit reaches a draw is an exponential tilt of a full-support need-free law, so its loss is exact from the log-partition the tilt already computes.
- IS-9 becomes (0, 0)-indistinguishability per tick, per need and per path of the history.
- The world is the adaptive analyst. Every downstream corner (occlusion, the edge, the body, the plant carry, Claude's context chain) is post-processing of the record and costs nothing beyond the draws that fed it.
- The law-level account is reading-neutral (§4.3): (P)-computed per-tick losses sum to the (S)-level divergence.
- What the record does not carry, deterministic marks in class-1 beliefs, is carried as shifts in information metrics, contracted by evidence and forgetting.
- A typing breach would show as an infinite loss, so the ledger doubles as a typing check.

### 4.2 Audit (re-derived)
- **RD(a).** ∫(p_0e^{⟨η,T⟩−A(η)})^αp_0^{1−α} = e^{A(αη)−αA(η)}. ✓. KL as the Bregman gap. ✓. D_∞ ≤ osc⟨η, T⟩, since A(η) ≥ inf⟨η, T⟩. ✓.
- **RD(b).** Quadratic A for Gaussian T gives D_α = (α/2)ηᵀCη exactly. ✓.
- **RD(c).** With g(t) = A(tη) − tA(η), g(0) = g(1) = 0 and g″ ≤ ε²/4 (Hoeffding), so g(α) ≤ (ε²/8)α(α − 1), and D_α ≤ αε²/8. ✓.
- **E(c).** D_α(P‖Unif_K) ≤ D_∞ = log(K·max p) ≤ log K. ✓.
- **C(a).** Under (W1)–(W2) the world's kernels cancel, so L_T = log dP^•/dP⁰ = Σℓ_t per path. ✓. Hidden marks are inside T (her Q_k at her history), so the act-side identity holds with them; the base law reads twin quantities only. ✓.
- **C(b).** KL chain rule with predictable per-tick KL. ✓.
- **§4.3.** As Z7. ✓.
- **AMP(a)** at equal prior covariances: d′ = Σ′Σ⁻¹d, ‖d′‖²_{P′} ≤ ‖d‖²_P. ✓ (scope: S2). **AMP(c)** for a kernel common to both lives. ✓ (scope: m4).

### 4.3 Objections and repairs

**S1. The ledger is a random variable, and it is stated as a bound on a divergence between laws.**
- *The claims.* Header: "The ledger Λ_T(α) = Σ_tρ_t(α) bounds the Rényi divergence between her whole emitted life and the never-needy life". (PP): "D_α(law of R in her life ‖ law in the never-needy life) ≤ Λ_T(α) for every reader R". §8.1(1): "one composable quantity Λ_T(α)". Prop. GDP: μ = (Σ_tm_t²)^{½} "for a life".
- *Why it fails.*
  - ρ_t(α) depends on μ_t, which depends on the record. So Λ_T is path-dependent, while D_α of two laws is a number. "D_α ≤ Λ_T" has no meaning unless Λ_T is replaced by a deterministic quantity.
  - Prop. C(c) itself states the condition ("if Σ_tρ_t(α) ≤ B on every path"), but the rest of the design drops it. No such B is given. The only one available is T·sup_tρ_t, linear in the length of her life.
  - K2 (two ticks; tick 2 tilted only after one outcome of tick 1): joint D₂ = 0.492, against Λ = 0.022 and 0.679 on the two paths, E_on[Λ] = 0.399 and E_off[Λ] = 0.351. So the joint divergence exceeds the ledger's value on one path and its expectation under either life. It is below the supremum, as Prop. C(c) says.
  - Prop. GDP has the same gap: μ-GDP composition with adaptively chosen m_t needs a deterministic bound on Σm_t².
- *What holds as written.* KL(P^•‖P⁰) = E^•[Λ_T(1)] exactly (chain rule); and L_T is the per-path log-likelihood ratio.
- *Repair (keeps the core; no rule, no gate).* State three things, each a read:
  - (i) the KL identity, KL = E^•[Λ_T(1)], which is the clean life-level number;
  - (ii) for α > 1, the bound with the essential supremum of Λ_T(α) over paths, or with Feldman and Zrnic's filter run as a *virtual* filter (a read of what a filtered life would certify; it gates nothing, so it decides no switch);
  - (iii) for the realised loss, Whitehouse, Ramdas, Rogers and Wu's time-uniform odometer at a declared confidence.
  Replace "D_α ≤ Λ_T" by these throughout §§0, 4.2, 8.1 and Prop. GDP.

**S2. Shared evidence does not contract a precision mark per path, so (MARK) is not closed.**
- *The claims.* AMP(a): "If both lives update a block with the same Gaussian evidence … the mean difference maps as d′ = Σ′Σ⁻¹d." AMP(e): s_{t+1} ≤ N^I_ts_t + δ_t with δ_t "the new writes from Prop. HM". Derivation: "the shared data term cancels in d".
- *Why it fails.*
  - The data term cancels only if both lives hold the same covariance. The marks the design lists first, (i) channel precision in class-1 beliefs, give the two lives different P_b.
  - Then m′_x = Σ′_x(P_xm_x + HᵀR⁻¹y), and d′ = Σ′_•P_•m_• − Σ′_0P_0m_0 + (Σ′_• − Σ′_0)HᵀR⁻¹y. The last term grows with the datum.
  - K3: equal means, precisions 2 and 1, one shared datum y = 10: the mean shift goes from 0 to 1.67.
  - In law it is fine: E_y KL(posteriors) ≤ KL(priors) by the chain rule (K3: 0.078 ≤ 0.097). But per path the KL rises to 0.89.
  - C5 tested equal covariances only.
- *Repair (keeps the core).*
  - Carry the pair (mean shift, precision ratio) per block. Add to δ_t the residual term ‖(Σ′_• − Σ′_0)HᵀR⁻¹(y − Hm)‖ in the block's metric, which decays as the precision ratio returns to 1 under shared evidence.
  - Or state AMP(a) and (MARK) in expectation over the evidence under her law (the chain rule), which is the law-level statement the design's other propositions make.

**m1. The per-need loss uses the wrong base partition.** Λ^k with η^{(k)} = η − η\|_{μ_k=0} must compare her law with the law with need k off and the others on. That is a tilt of P^{η_{−k}}, whose log-partition is A(η_{−k} + ξ) − A(η_{−k}). So ρ^k(α) = [A(η_{−k} + αη^{(k)}) + (α − 1)A(η_{−k}) − αA(η)]/(α − 1), not (RD) with η^{(k)} plugged into A. Joint monomials μ_kμ_l are also counted in both Λ^k and Λ^l. *Repair:* use the formula above, and report the Möbius components of joint terms once, as CW6's labels do.

**m2. Prop. IW uses the reverse direction, which the ledger does not compute.** The ESS fraction is exp(−D₂(P⁰‖P^•)), while the ledger's ρ is D_α(P^•‖P⁰). For a tilt, D_α(P⁰‖P^η) = [A((1 − α)η) − (1 − α)A(η)]/(α − 1). *Repair:* carry ρ^{(0‖•)}(2) as its own read from the same normaliser evaluations.

**m3. Prop. SENS: sensitivity is a diameter, in the projected noise metric.** The Gaussian mechanism needs Δ = sup_{y,y′}‖f(y) − f(y′)‖ (up to 2·sup‖f‖), and the noise after S_bP_W has covariance S_bP_WΣP_WS_bᵀ, not σ²I, possibly singular. *Repair:* define Δ in the Mahalanobis metric of the projected noise on its range, as a diameter.

**m4. AMP(c) needs one kernel for both lives.** Data processing applies only if the same Markov kernel acts on both laws. ℛ♯'s injection depends on the block's age, which differs between the lives whenever a takeover was driven by gated sites (the design's mark (iii)). *Repair:* state (c) under a need-free clock (CW5's or CX6's), or add the kernel difference as a term.

### 4.4 One operation?
- **Rules and kinds:** 2 and 2. The ledger is reads over normalisers the tick computes. Λ, L are fed, never-read fields of the index root (Clause NT); s_b, π_b are fields of block entries.
- **Exceptions:** 8 folded, 14 apart, unchanged.
- **Repairs:** S1 restates three reads; S2 adds one scalar per block (the precision ratio, which (MARK) already lists as π_b).

### 4.5 Learned versus set
- Nothing learned. Order grid 𝔄 and confidence level: hyperparameters of reads. Δ: declared physics. The secret pair: structural, argued from IS-9. ✓.

---

## 5. CX3: one certificate for every switching sequence

### 5.1 Strongest form
- The join's gates enter only through monomials, so at fixed reactivation, branch and occlusion the tick's Jacobian is a convex combination of the need cube's vertex operators with product weights. A closed need is a face of the polytope.
- The certificate is then read over every switching sequence at once, by path-complete Lyapunov functions on an automaton of admissible switches.
- Typing held/fed/cyclic on the union graph catches **switched Jordan chains** that per-tick typing misses (X1: Γ_t = 0 at every tick while the fed coordinate drifts at ≈ 2/3 per tick). This is a real defect of CW6, found here.
- The moving tilt is replaced by a filtered fibre that contracts for life (X3).
- Cyclic SCCs with switching gates are certified by path-complete quadratics where block norms fail (X4).

### 5.2 Audit (re-derived)
- **P(a).** A multi-affine f(μ) = Σ_Lc_LΠ_{k∈L}μ_k equals Σ_S[Π_{k∈S}μ_kΠ_{k∉S}(1 − μ_k)]f(1_S), with f(1_S) = Σ_{L⊆S}c_L. ✓. **P(b).** ✓.
- **ρ̂(conv 𝒜) = ρ̂(𝒜)** and the extremal-norm characterisation. ✓ (with ε in general; m1).
- **U(a).** \|J_vζ\| ≤ N_v\|ζ\| ≤ N^∪\|ζ\| blockwise, so products are dominated by (N^∪)^k. ✓.
- **U(c).** Rothblum's index on one nonnegative matrix at root 1. ✓ as an upper bound (m3).
- **FIB(a).** Subtracting (FIB) from the excited row cancels the held input. ✓. **(b)** geometric sum. ✓.
- **X4.** The open mode has trace 1, determinant 0.2, eigenvalues 0.724 and 0.276. ✓.
- **Prop. J.** Adding and subtracting Σλ_vF_v(z′); Σ(λ − λ′) = 0 allows subtracting any F_{v₀}. ✓.

### 5.3 Objections and repairs

**S1. Prop. P is the Jacobian at frozen gate weights, but the gates are functions of the carried state.**
- *The claims.* §1: "Its Jacobian with respect to the carried state … is therefore J_t = Σ_LG_L(μ_t)J_L(z_t)." P(e): "a certificate for the vertices certifies every gate setting … The gates change the rate along the realised path, never the verdict." §3.4: CCW1's S2 on CW1 "does not hold for the switched certificate, which never needed [a Lipschitz tick]".
- *Why it fails.*
  - μ_t = μ(x^•_t), and x^• is part of z. The tick is z⁺ = Σ_LG_L(μ(z))F_L(z). Its Jacobian is Σ_LG_LJ_L + Σ_LF_L(z)∇_z[G_L(μ(z))]ᵀ. The second sum is not in conv{J_S}.
  - K5 (scalar): z⁺ = 0.5z + μ(z)·0.5 with μ = 1 − e^{−2max(z,0)}. Both vertex Jacobians are 0.5, and the true Jacobian at 0⁺ is 1.5. The vertex certificate says "contracts", and the loop does not.
  - With the indicator gate, the derivative is a point mass: two runs at ±10⁻⁹ differ by 0.5 after one tick (K5).
  - Prop. P(d)'s LDI is stated for two trajectories "under the same switching signal". Two trajectories of one state-dependent system have different signals, which is exactly Prop. J's case. Prop. J bounds the difference by a mismatch input, but that input is itself a function of ‖z − z′‖ through λ(z) − λ(z′). Treated as exogenous, it yields boundedness of differences (practical stability), not convergence.
  - CX3's own §3.3 says the main cyclic case is "coordinate → gate → act → command → coordinate". That loop runs through ∇μ.
- *What holds as written.* Every statement for exogenous switching signals, and boundedness of each trajectory. CX6's position (the incremental certificate needs the smooth gate) is the correct one.
- *Repair (keeps the core).*
  - Add the gate-derivative directions as extra vertices: J ∈ conv{J_S} + {Σ_kF_{∂k}δ_kᵀ : \|δ_k\| ≤ L_{μ,k}}, with L_μ = e^{v̄}Lip(c_k) from CX6's G-smooth(c). The polytope stays finite, and path-complete certificates apply to it.
  - Under the indicator gate, state only boundedness and an ISS bound in the jump size, and say that incremental contraction across satiation needs the smooth gate.
  - The same applies to branch weights w (P(c)) and to occlusion patterns, which are also state-dependent switches.

**S2. The union certificate is strictly more conservative than the per-mode common r it claims to equal.**
- *The claims.* §3.1: "WK's common r with N̄r ≤ r 'for every reactivation pattern' is, for nonnegative families, exactly N^∪r ≤ r." §5: "the certificate's condition becomes: ρ(N^∪_𝔢𝔢) < 1 on the union graph."
- *Why it fails.*
  - (N^∪r)_i = Σ_j max_vN_{v,ij}r_j ≥ max_vΣ_jN_{v,ij}r_j. A row of N^∪ combines entries from different modes. So N^∪r ≤ r implies N_vr ≤ r for every v, but not conversely.
  - K4: N₁ = 0.9I and N₂ = 0.9·[[0, 1], [1, 0]]. r = (1, 1) gives N_vr = 0.9r for both modes, a common max-separable (and linear copositive) storage with rate 0.9, and the true JSR is 0.9. ρ(N^∪) = 1.8.
  - The case is ordinary in the join: a block retained on one pattern and coupled on another.
  - So replacing CW6's WK by ρ(N^∪_𝔢𝔢) < 1 can report "not certified" where WK certifies.
- *Repair (keeps the core).*
  - Verdict: one r > 0 with N_vr ≤ κr for every admissible v (a linear program over the visited modes, or over all modes for arbitrary switching). That is the switched positive system's common storage (Rantzer; Mason and Shorten).
  - Typing: the *support* of the union (which edges exist on some mode) for held/fed/cyclic and for the chain length ν.
  - Rates and growth: path-complete bounds on the chain's nodes, where the union's radius is loose.

**m1. FIB is the input-to-state bound of the excited part, and the extremal norm needs an ε.** ξ_t is another trajectory of the same recursion from an arbitrary ξ₀, so FIB(a) is uniform exponential stability of {J_𝔢𝔢,v}, and (b) is its ISS gain. An extremal norm with ‖J_v‖ ≤ ρ̂ exists for irreducible sets; in general only ‖J_v‖ ≤ ρ̂ + ε. *Repair:* state FIB as ISS with rate ρ̂ + ε and the matching constant. The content (lifetime bound with a moving tilt) is right.

**m2. In X4, the quotient by the common unit eigenspace is empty.** The open mode has no unit eigenvalue, so (PC_A) cannot reach ρ_A < 1. The closed mode's integrator forces ρ_A = 1. Boundedness at JSR 1 needs the set to be non-defective, which a pair of quadratics certifies only if one exists. *Repair:* report X4 as "bounded, certified by the quadratic pair found", give the pair, and state that ρ_A < 1 is not available on blocks with an integrator mode.

**m3. U(c)'s growth degree is an upper bound.** Products are dominated by (N^∪)^k, so the true growth is at most k^{ν−1} (X1: bound slope 2.0, realised 2/3). *Repair:* "at most", with the realised degree from (e) where computed.

**m4. A data-driven automaton certifies only the sequences seen.** Kenanian, Balkan, Jungers and Tabuada's guarantees are probabilistic over sampled trajectories, not a property of one path's de Bruijn graph. *Repair:* the conservative row (all sequences) is the verdict; the data-driven row is a read with that caveat. CX3 already reports both, so only the label changes.

### 5.4 One operation?
- **Rules and kinds:** 2 and 2. All of PST is reads per commit.
- **Exceptions:** B1d's content changes; 8 folded, 14 apart.
- **Repairs:** S1 adds vertices to a read; S2 restores WK's condition as an LP. Neither adds a rule or a kind.

### 5.5 Learned versus set
- Learned: nothing new (the mode library is the join's blocks).
- Hyperparameters of reads: ℓ and d_max. Structural: the Lyapunov family's type, argued. ✓.
- "Certify, never constrain" is the right structural choice and consistent with Clause NT.

---

## 6. CX4: the tropical frontier

### 6.1 Strongest form
- A max-plus member is added to the tick's development: per readable coordinate and per learned slope, a latch H ← (−δ) ⊗ H ⊕ v with its witness (the last refresh). It refreshes without accumulating, which no nonnegative (+, ×) filter can do.
- Refreshes are threshold-free events. Arcs between events are Gaussian holding-time blocks with an exact max (AND) or min (OR) site, exact censoring of non-critical arcs, and a critical-antecedent index root whose posterior is an attention queried by time.
- Periods, critical circuits and phase offsets are tropical eigen-reads of the learned arc means, never stored.
- Her own channels are antecedents only, so no arc fits her need-shaped timing.
- This is the round's one design that adds forward expressivity to the join, and it enters at 2 and 2.

### 6.2 Audit (re-derived)
- **The max density.** d/dtΠ_jF_j(t − W_j) = Σ_jf_j(t − W_j)Π_{l≠j}F_l(t − W_l). ✓ (scope: S1).
- **(CENS).** Exact critical arc, one-sided bounds on the others; reversed under OR. ✓.
- **Residuation.** (A ⧵ y)_j = min_i(y_i − A_ij). ✓.
- **Prop. SW.**
  - Left: a circuit of N̂ picks each edge from some member, and the product in circuit order has a diagonal entry at least the circuit's weight. ✓.
  - Middle: domination. ✓.
  - Right: tropical Collatz–Wielandt, N̂ ≤ e^{λ_⊗}D⁻¹(pattern)D. ✓.
- **Prop. LY.** Max is convex, so E[max] ≥ max E (Jensen). ✓.
- **Prop. ID.** v ⊕ v = v. ✓. **NX.** Max-plus maps with finite entries are sup-norm nonexpansive. ✓ (wording: m2).

### 6.3 Objections and repairs

**S1. (SYNC) is not a likelihood when the ω_j differ, and (CRIT)'s prior is set by ω rather than by the arcs.**
- *The claims.* (SYNC): p(t_i \| W) = ω_∅g_i(t_i) + Σ_jω_jf_ij(t_i − W_j)Π_{l≠j}F_il(t_i − W_l). (CRIT): Pr(c_i = j \| t_i, W) ∝ ω_jf_ij(·)Π_{l≠j}F_il(·). §4.1: "This is the density of the maximum of independent arcs … plus an unexplained component."
- *Why it fails.*
  - The density of the maximum is Σ_jf_jΠ_{l≠j}F_l with no weights. Each term is already the joint event "j is last". It integrates to 1, and its j-th term integrates to Pr(j critical), which the arcs determine.
  - With weights, the arc part integrates to Σ_jω_jPr(j critical), which equals Σ_jω_j only if every ω_j is the same number 1 − ω_∅ (not a split of it). K6 (two arcs, means 1.0 and 1.3, sd 0.3, Σω = 1): ω = (0.5, 0.5) gives 0.50 and ω = (0.9, 0.1) gives 0.29.
  - So the site is unnormalised. The critical posterior is tilted by ω_j, which plays the role of a prior on criticality that the max model does not have, and the arcs' estimates absorb the tilt.
- *Repair (keeps the core).*
  - (SYNC): ω_∅g_i + (1 − ω_∅)Σ_jf_ijΠ_{l≠j}F_il, with one learned ω_∅.
  - (CRIT): ∝ f_ijΠ_{l≠j}F_il, and ∝ ω_∅g_i for the unexplained root.
  - If a weight per antecedent is wanted, it belongs to an OR-of-gated-arcs model (each arc present with probability ω_j), whose likelihood is different and must be written as such.

**S2. Prop. DQ conflates the model's max with the dequantization of inference, and its zero-noise limit is not the argmax on data.**
- *The claims.* Header: "As the holding-time noise goes to zero, that posterior becomes the max-plus forward map (Maslov dequantization read as the Laplace principle)." DQ(c): "The tick's (+,×) step on timing … tends in log scale to a max over roots of sums of log-densities. That is the max-plus semiring." §4.3: "max-plus timing is the zero-noise face of the join's own conditioning step."
- *Why it fails.*
  - The release R_i = max_j(W_j + d_ij) is max-plus at *every* noise level. It is the model, not a limit.
  - What has a zero-temperature limit is the inference over critical roots: σ²·log Σ_j(·) → max_j of quadratic log-density scores. That is a Viterbi (max-product) limit in the semiring of log-likelihood scores, over roots. It is not the release map in the semiring of times.
  - DQ(b), E[max] → max θ, is continuity as the noise vanishes, not Maslov's limit.
  - DQ(a) holds for data drawn from the model. On data, with ω_∅ > 0 and any gap not exactly at the model's prediction, every arc density vanishes faster than the broad g, and the posterior goes to the unexplained root. K6b, gap 1.45 against means 1.0 and 1.3: unexplained weight 0.015, 0.005, 0.005, 0.993 at σ = 1, 0.3, 0.1, 0.03.
- *Repair (keeps the core).* State DQ as three facts:
  - (a) the timing model is max-plus at every temperature, and the frontier's latches are its witnesses;
  - (b) inference over critical roots dequantizes to max-product (Viterbi) over roots, whose argmax, on data the model generates, is the argmax of W_j + θ_ij;
  - (c) on real data the limit needs the unexplained density scaled with σ (g at the same temperature), or the statement holds only as σ ↓ a positive floor.
  "One operation at two temperatures" then holds for the inference, which is what the join's step is.

**m1. Prop. HULL keeps the concave hull, not the Pareto set.** H(δ) = max_a[v(t − a) − δa] is a Legendre–Fenchel transform, so only vertices of the upper concave hull of the (age, strength) points ever attain it. K7: points (0, 0), (1, 0.4), (2, 1.0); the middle one is undominated in both recency and strength, and no δ > 0 selects it. With M slopes, at most M occurrences are kept. *Repair:* "an occurrence is kept iff it is a vertex of the upper concave hull of the past and some sampled slope supports it".

**m2. NX: the latch is nonexpansive, not strictly contracting.** If both runs are above the input, max(H − δ, v) − max(H′ − δ, v) = H − H′ exactly. Differences vanish only by coalescence, at a refresh that beats both. *Repair:* "nonexpansive; coalescing at any refresh that exceeds both runs".

**m3. CW6-T and SW's left end test the comparison certificate, not the kernel.** "λ_⊗(log N̄_𝔈𝔈) ≥ 0 certifies that the excited part cannot contract" is false: it certifies that ρ(N̄_𝔈𝔈) ≥ 1, so the block-norm certificate fails. CX3's X4 has comparison root 1.171 and true radius 0.724. Likewise SW brackets JSR(𝒩) of comparison matrices, not the true kernel's JSR. *Repair:* "a witnessed failure of the comparison certificate", as a pointer to where a path-complete certificate is needed.

**m4. The witness is the antecedent's latest refresh, which can postdate the cause.** An antecedent that refreshes between the releasing event and the target's refresh moves W_l to near t_i, so F_il(t_i − W_l) ≈ 0 and the AND likelihood collapses. Gaussian holding times also put mass on negative delays. *Repair:* read each antecedent's witness at the token it released (the latest refresh before t_i − d_min, with d_min a declared lower support), and use holding-time laws with positive support (a shifted Gaussian truncated at d_min is enough for additivity to hold on the support).

### 6.4 One operation?
- **Rules and kinds:** 2 and 2. Latches and witnesses are carried statistics of 𝒬⁺ (like fading members); arcs are blocks; critical roots are index roots projected each tick; arc, type and slope edits are the commit's.
- **Exceptions:** 8 folded, 14 apart (15 if its three typing sentences are counted apart).
- **Repairs:** S1 and S2 change one formula and one statement. m4 changes which time a field reads.

### 6.5 Learned versus set
- Learned: δ_m (at commits), arcs and node types, θ, P, ω_∅, g. Structural: M (argued), the channel set (inherited), the tie rule, Gaussian holding times (argued; m4). ✓.

---

## 7. CX5: what she did not cause selects what lasts

### 7.1 Strongest form
- Each block holds a bounded repertoire of matured Gaussian posteriors plus a naive pool. Capture is the Bayes posterior over clones (softmax attention with a log-abundance bias and a sink), and the attention weight is written back.
- Only co-stimulated sites write lasting fields: sites whose presentation she did not cause, by need (relative to the repertoire's readers) or by her emission (on world repertoires). One rule types need-shaped and self-shaped exposure together.
- A homeostatic floor gives a constant revision barrier log((M + 1)/ε) for the index, whatever the history length, and loss is only by displacement. No clock at all.
- A per-clone self-index, learned on agreement windows, makes "what is hers" a graded learned property.
- It is the boldest replacement this round: it removes ℛ♯'s clock and survival law from the reference.

### 7.2 Audit (re-derived)
- **Replicator = Bayes.** n_i ∝ n_ie^{ℓ_i} iterated is the posterior over the index. ✓ (C1).
- **FL(a).** Mixing with ε·uniform keeps every slot ≥ ε/(M + 1). ✓.
- **FL(b).** n_j ≥ ε/(M + 1) and n_i ≤ 1, so log-evidence log((M + 1)/ε) suffices; mixing only raises the trailing clone's ratio. ✓. C3: log 300 = 5.70. ✓.
- **LK.** Energy decays by 60 dB in T₆₀, so as e^{−13.8t/T₆₀}. ✓.
- **N** for 𝒦_b = ∅, under the reading that occlusion is world (m2). ✓.

### 7.3 Objections and repairs

**S1. (DISP) erases old memories on the first co-stimulated tick of any other regime.**
- *The claims.* (DISP): "if r^b_{0,t} > min_{i≥1}r^b_{i,t}, then clone i* ← naive posterior". Prop. LT: "a memory lasts as long as its niche is not needed by something new". Prop. RT: an old regime returns "after at most log((M_b + 1)/ε_b) nats".
- *Why it fails.*
  - During regime A, an old clone for regime B sits at the floor ε/(M + 1), as does the naive pool. On a datum from A, the sharp clone at B has log-evidence ≈ −(A − B)²/2, while the broad germline has ≈ −½log(2π·prior variance).
  - So r_0 > r_B on the first tick, and B is displaced, though nothing new appeared: the data are explained by the A clone. K8 (clones at 0, 5, −5 with precision 100; germline variance 25; x = 0.2): responsibilities (naive, A, B, C) = (0.001, 0.999, ≈0, ≈0), and an old clone is displaced.
  - Repeated over M − 1 ticks, every old memory is replaced by broad copies near A. Memory then survives only through quiet stretches, and RT, LT and Table 6.1's "returns … cheap" do not hold.
- *Repair (keeps the core: clones, floor, displacement, co-stimulation).*
  - Recruit on **novelty**: displace only when the naive pool beats every clone on the co-stimulated sites, r_0 > max_{i≥1}r_i (or a posterior odds threshold on "none of the clones"), and then evict the least-abundant clone.
  - Accumulate the naive pool's support over co-stimulated ticks before comparing (its posterior is already conditioned), so one outlier does not recruit.
  - Then LT holds as stated: a memory is lost only when something new needs its niche.

**S2. "CV5's ℛ♯ is the M = 2 corner" holds only in one state and under four rule changes.**
- *The claim.* Prop. R♯: "Take M_b = 1 (held) plus the naive pool, with the naive pool centred at the held mean and its share set per reactivation to ℛ♯'s injected mass π_t … Then (CAP) reproduces ℛ♯'s three-component weights before collapse (C4), and (DISP) is ℛ♯'s takeover. So the join's what-lasts step is a corner of the clonal step." §8: "It replaces ℛ♯ on learning blocks, with ℛ♯ kept as the M = 2 corner".
- *Why it fails.*
  - ℛ♯ holds three components before collapse: held, an open fresh branch with weight w, and the new injection. With M_b = 1 plus naive there are two slots. C4 checks w = 0 only, so the identity holds only while no fresh branch is open.
  - The naive pool in CX5 sits at the germline (c_b, K_b) and is reset there at displacement. ℛ♯'s fresh branch is born at the held mean with prior precision.
  - CX5's share is a constant floor mixed into carried abundances (SEL). ℛ♯'s injection π_t comes from a survival law in information age and is followed by collapse, not by carrying.
  - (DISP) fires at r_0 > r_1, a threshold of ½ when M_b = 1. ℛ♯'s takeover fires at w⁺ ≥ 1 − ε_N.
  - So ℛ♯ (and CW5's need-free clock with it) is a corner of a *family* {retained branches, naive centre rule, share law, retention threshold, carry or collapse}, of which CX5 is another corner. It is not a corner of CX5.
- *Repair (keeps the core).* Write that family once and place both: CW5 = (one held, one fresh at the held mean, survival share in need-free age, collapse at 1 − ε_N); CX5 = (M clones, germline naive, floor share, carried abundances, displacement by novelty after S1). Then "replaces ℛ♯" becomes a choice of corner, and the comparison in §6.1 is between two settings of one operation.

**m1. Prop. ST's rate is wrong, and holds only at fixed clones.** In Hilbert's projective metric the Bayes reweighting is an isometry and the mixing kernel contracts by Birkhoff's coefficient (a − b)/(a + b), a = 1 − ε + ε/(M + 1), b = ε/(M + 1), that is (1 − ε)/(1 − ε + 2ε/(M + 1)): 0.9899 at ε = 0.02, M + 1 = 4, not 1 − ε = 0.98. K9: the worst one-step ratio over 20 000 random steps was 0.9883 > 0.98, below the Birkhoff value. The clones themselves co-evolve with the abundances (responsibility-weighted MAT), so two runs with different initial abundances mature different clones, and the index filter's emission laws differ. *Repair:* state the Birkhoff rate, at fixed clone parameters, and add the clones' divergence as a coupled term or a per-branch verdict.

**m2. Prop. N needs occlusion to count as world.** χ^b_s = 1[x_s ∉ 𝔖_t] depends on her actual emission support, which need tilts. In a never-needy life with the same world, different sites are masked, so the lasting fields differ. *Repair:* state N under the reading that occlusion is world (the line's occlusion corner, CX1's cell 𝔡 = 0), and list occlusion as its corner under the other.

**m3. FL(b)'s claim about gated-only repertoires overreaches.** A repertoire whose readers are gated by *different* needs has 𝒦_b = ∅. If its sites are all gated, no site co-stimulates it, it is never written, and it stays at the germline. *Repair:* state the case (Z3) and use CX6's split by reader set.

**m4. Clone content has no forgetting, so drift is tracked by a sawtooth.** A dominant clone's precision grows with every captured site and its centre is a lifetime average, so under slow drift its lag grows with its age until displacement replaces it. The constant barrier is for the index only. *Repair:* say so in §10's failure modes, and price it against ℛ♯'s fresh branch at the held mean, which tracks drift without growing lag (the family of S2's repair makes this a setting).

### 7.4 One operation?
- **Rules and kinds:** 2 and 2. Repertoires are index roots over Gaussian components, which 𝒬⁺ already carries; (DISP) is rule 1's projection; M_b is the commit's.
- **Exceptions:** 8 folded, 14 apart, with contents changed in A1, B3, B4, C1, C2 as CX5 lists.
- **Repairs:** S1 changes one comparison; S2 restates the comparison with CW5 as a family. Neither adds a rule or a kind.

### 7.5 Learned versus set
- Learned: ε_b (prequential, hierarchical), the self-index blocks β_i. Structural: M_b (the commit's), L_e and L_φ (hardware, argued), drop-not-merge (argued), the support of ε excluding 0 (argued by FL(c)). ✓.

---

## 8. CX6: the join typed by its readers

### 8.1 Strongest form
- One clause, Clause RT, types every carried quantity by its readers: what it may take (imputation for beliefs, observation for satisfiers, observed information for learners), the design its sites are weighted to, the clock it ages on, and how its gate reads.
- Every serious objection of round CW is answered in a ledger, none by a new rule, kind, call or text.
- Among them, five repairs are exact and re-derive:
  - typed resets (C2: 0.0274 both ways);
  - (OBS-L) (C3);
  - the smooth gate (G-smooth);
  - the exact act-law ratio (C4);
  - the (S) label as reference (nesting).
- The reader-set clock makes lessons learned under need revisable without reaching any act at a closed need, and the residual case (readers under different gates) is stated, not hidden.

### 8.2 Audit (re-derived)
- **G-smooth(c).** ∂μ_k = e^{−c e^{v}}e^{v}(∇c_k + c_k∇v_k), so \|∂μ\| ≤ e^{v̄}(‖∇c‖ + c‖∇v‖). ✓ (m4).
- **(DES).** π_hab/π_act = Z_μe^{Σμ_kQ_k}, with E_act[ϖf] = E_hab[f]. ✓.
- **Typed resets.** With resets only at the R-label, the needy block receives the never-needy block's mass. ✓ (C2, CCW1's K4 numbers).
- **(OBS-L), Prop. OI(a)–(c).** Louis's identity; the EM fixed point for (b). ✓.
- **LW^S.** L^{(S)} ⊇ L^{(P)} per path, and monomials vanish on supersets. ✓.
- **NF^R(d).** k ∈ R(b) = ∩ supp G_ρ means every reader is multiplied by μ_k. ✓.

### 8.3 Objections and repairs

**S1. CERT(a)'s tick-uniform r is not implied by a joint PSD site curvature.**
- *The claim.* CERT(a): "Every coupling comes from a joint PSD site curvature, so ‖F_b^{−½}C_baF_a^{−½}‖ ≤ 1. Hence γ_ba ≤ β_ba·m_b with ratios β_ba that do not depend on the tick." The lifetime claim and the repair of CCW1's S1 on CW6 rest on it.
- *Why it fails.*
  - Joint PSD bounds the whitened coupling: ‖C_ba‖ ≤ ‖F_b‖^{½}‖F_a‖^{½}. With m_b = λ_min of b's inflow, γ_ba/m_b ≤ (‖F_b‖^{½}/λ_min(F_b))·‖F_a‖^{½}. That grows with b's condition number and with the ratio of a's to b's information on the tick.
  - K10: a rank-one site with F_b = ε, F_a = 100, C = √(F_aF_b) is PSD with whitened coupling 1, and γ_ba/m_b = 10, 100, 1 000 at ε = 1, 10⁻², 10⁻⁴.
  - A site that informs one block strongly and a correlated block weakly is common in the join (a gate-cost site against a block's slow mean).
  - This was my predecessor's repair (CCW1 m1 on CW6). CX6 adopted it faithfully. The gap is the critic's.
- *Repair (keeps the core).*
  - Declare a bounded information ratio per site type, β̄_ba = sup over the site type's curvatures of γ_ba/m_b (in C2, with the site grammar), and take one r with Σ_aβ̄_bar_a ≤ r_b. Then CERT(a) holds as stated.
  - Or take CX3's switched form with S2's repair: one r with N_vr ≤ κr for every visited pattern, checked as an LP per commit. That is a read, not a declaration.
  - Either way, report the share of ticks whose ratio exceeds the declared bound.

**S2. Q2′(b)'s weighted-conformal coverage needs conditional invariance of the leak given the descriptors, which need breaks.**
- *The claim.* Q2′(b): P(λ > ε_tol + (ε̂^{cf} − ε̂)) ≤ α_ε over emission windows, "wherever w is bounded on 𝔈 (Tibshirani et al. 2019)". Q2′(c): "The leak is a function of her emission alone … That is why the shift is only a covariate shift."
- *Why it fails.*
  - Tibshirani et al. need the conditional law of the score given the covariate to be the same in calibration and test. Here the covariate is the descriptor vector 𝔡(y) (band energies, peak, crest), not the waveform y.
  - Q2′(c) shows invariance of leak given y. It does not give invariance of leak given 𝔡(y), because 𝔡 is not sufficient for the leak. Need moves the waveform law within a descriptor cell, which is what CCW1's m4 on CW1 said of aggregate statistics.
  - K11 (descriptor = energy; leak cubic in energy × crest; emission windows share the solo energy law, so w ≡ 1, but have higher crest): coverage 0.900 on solo windows and 0.268 on emission windows, at nominal 0.90.
  - Weighted conformal also needs exchangeability of calibration and test windows, which serial dependence and room drift weaken.
- *Repair (keeps the core).*
  - Book the condition explicitly: leak ⫫ y \| 𝔡(y) on 𝔈, in A1, with a read that tests it (coverage on held-out solo windows stratified by any further descriptor).
  - Inside 𝔈, take the maximum of the conformal bound and a declared physical bound over the descriptor cell (CX2's SENS, CX5's reverberation physics), so the guarantee does not rest on the condition alone (Z6).
  - Enlarge 𝔡 with the descriptors on which the leak's nonlinearity depends (peak and crest at the declared bandwidth). This narrows the gap but does not close it, so the physical bound stays.

**m1. (RT-b) weights to a hybrid design, which is no life's.** (DES) is ω_s = G_s(μ)·ϖ_s: gates at their actual values, acts at the habit. The stated reason, "making the never-needy (or reader-gated) design the best approximation under misspecification" (§0.1), holds only for the act factor. *Repair:* state the target as "her acts at the habit, her gates as they were", or weight gate factors to R(b) as well (G^R_s), which makes the design the reader-gated one. The product over "acts in the window that shaped access" also assumes the site depends only on acts in that window. State it as a Markov assumption in A1.

**m2. NF^R's centre carries need at first order in the centre's offset.** θ^ν is "the mean of the branch the R-label favours", and the fresh branch "is born at the read mean", which gated sites outside R moved. On non-quadratic sites, A^{obs,R}(θ^ν) then moves at first order in that offset (times the site's third derivative), whenever w^R > ½. *Repair:* birth the fresh branch's ν-centre at the R-sub-message's own mean, or say "first order in the offset, zero on quadratic sites" in NF^R(c).

**m3. Her own row is fitted on draws from the law it parameterises.** a_{0·} and β̃ are fitted on the chain draw u^{(1)}, the habit's proposals. If π_hab reads a_{0·}, the fit is a fixed-point map with no new data, and its stability and identifiability are not stated. *Repair:* say which inputs of π_hab carry the information (the twin body, plant and letters, which are data), state that a_{0·} is not among them, or give the fixed-point map's contraction.

**m4. G-smooth(c) needs v Lipschitz in the body.** The bound contains c_k‖∇v_k‖. v_k = V_{θ,k}(·) is bounded in value, but its gradient is not stated. *Repair:* declare V_θ Lipschitz (or v independent of x^•) in C2; the bound is then finite on the box, and zero at c_k = 0 as claimed.

**m5. The access rung and the mask are decided per window, after part of the window was read.** This is CX1's S1 in the host: (ACC^𝔈) and (MASK) type a whole window by her emission over its extended support, which can depend on the window's early samples. For learners at (OBS-L), the early samples are then missing not at random. *Repair:* as CX1 S1, a causal typing of the window's prefix.

### 8.4 One operation?
- **Rules and kinds:** 2 and 2. Clause RT is one typing clause in C1. Every repair here is a declaration, a read or a formula.
- **Exceptions:** 8 folded, 14 apart (15–18 by other conventions), as CX6 counts. S1's declared ratio bound goes in C2; S2's condition goes in A1.

### 8.5 Learned versus set
- Learned: as CW1, plus ψ_{(j,R)} pools and ε̂ with conformal residuals.
- Declared: ε_tol, α_𝔈, α_ε, ϖ̄, v̄, the descriptors 𝔡, and (after S1) β̄_ba per site type.
- Reads: R(b), 𝔈, w, the clip share, ‖ΔT‖, the Rothblum index.
- Nothing names a situation.

---

## 9. Picks, joins, unity, the strongest operation

### 9.1 Most original and boldest
- **Most original: CX2.**
  - It observes that every need route in the join is already an exponential mechanism with an exact log-partition loss, so IS-9 is (0, 0)-indistinguishability per tick and per need.
  - Its §4.3 is the cleanest new mathematics of the round: per-tick losses computed against the (P) twin sum, in KL, to the divergence between the (S)-level lives. The law-level account of need is reading-neutral.
  - It also unifies CX1's design weight and CX6's site weight as one log ratio (Z1).
  - Its serious objections (S1, S2) are about stating per-path quantities as law bounds. They do not touch the observation.
- **Boldest: CX5.**
  - It removes the clock, the survival law and relaxation from the reference, and stakes what lasts on selection, a homeostatic floor and displacement.
  - It refuses gated evidence to lasting content, pays the information cost openly, and claims ℛ♯ as its own corner.
  - The displacement rule fails as written (S1) and the corner claim needs a family (S2), but the bet is clear and the core survives.

### 9.2 Joins and special cases
- **CX6 is the host.**
- **Need-shaped exposure (CX1, CX2, CX6).**
  - CX1's (RN), CX2's ℓ and CX6's ϖ are one per-act log ratio (Z1).
  - CX1's (d″) is CX6's Clause RT (a), (b), (e) with a site-based instead of a reader-based reference. The reader rule is the IS-9-consistent one (Z3), and CX1's tiers are the derivation RT lacks.
  - CX2's ledger is the law-level account of what RT leaves as corners. Its Prop. IW prices CX6's (DES) and CX1's cells 𝔡 > 0.
  - CX5's co-stimulation G^b_s is CX6's G^R_s applied to content as well as clock. CX6 with "maturation on co-stimulated sites only" is CX5's typing.
- **Certificates (CX3, CX4, CX5, CX6).**
  - CX6's CERT is CX3's PST at frozen patterns; CX6's SC per window is FIB's constant-signal corner (FIB(c)).
  - CX4's N̂ is CX3's N^∪, and SW's left end is a polynomial lower bound for the same set.
  - CX4's latches are sup-norm nonexpansive blocks, and CX5's index root is a Hilbert-metric contraction. Both are blocks a switched certificate can take whole (Z5).
- **What lasts (CX5 against CW5).** Two corners of one family of bounded-branch memories (CX5 S2's repair). CX5's floor is Fixed-Share over its clones (it says so). CW5's injection is Fixed-Share with a survival-law share and a single retained branch.
- **Leak beyond her voice (CX1, CX2, CX5, CX6).** Four routes (Z6). The join takes the envelope as missing (CX1 POS, CX6), with the maximum of the conformal and the declared physical bound inside it.
- **Timing (CX4).** No sibling overlaps it. Its arc sites are ordinary blocks, so CX1's tiering and CX6's R-clock apply to them unchanged. CX4's (AGE) is CX6's (AGE^R) with copy agreement as the test.
- **One join of all six** is possible with no new rule and no new kind, after the repairs above.

### 9.3 Unity: the count with each design in the join

| Design | Write rules | Kinds of state | Exceptions (with the repairs above) |
|---|---|---|---|
| CX1 | 2 | 2 | 8 folded; 14 apart against CX6's count (+1 with the positivity corner apart) |
| CX2 | 2 | 2 | 8 folded; 14 apart (the ledger is a read) |
| CX3 | 2 | 2 | 8 folded; 14 apart (B1d's content changes) |
| CX4 | 2 | 2 | 8 folded; 14 apart (15 with its typing sentences apart) |
| CX5 | 2 | 2 | 8 folded; 14 apart (contents of A1, B3, B4, C1, C2 change) |
| CX6 (host) | 2 | 2 | 8 folded; 14 apart (15–18 by other conventions) |

No repair here adds a write rule or a kind:
- CX1: a causality constraint on typing, one definition, a reset rule;
- CX2: restated reads and one scalar per block;
- CX3: extra vertices in a read, and an LP in place of a spectral radius;
- CX4: one formula and one statement;
- CX5: one comparison and a restated corner;
- CX6: one declaration and one booked condition.

### 9.4 Strongest operation(s)
- **The join (CX6), with:**
  - Clause RT derived from CX1's tiers (SELF-MAR with causal window typing, SORT, FILL), on the reader-based reference with positivity checked and blocks split by reader set;
  - CX6's typed resets as the design tier's reset rule;
  - CX3's switched certificate with the gate-derivative vertices and the per-mode common r, union support for typing;
  - CX2's ledger as reads: KL identity, essential-supremum or virtual-filter Rényi bound, odometer;
  - inside 𝔈, the maximum of the conformal and the declared physical leak bound.
- **CX4's frontier as the one forward addition.** With S1 and S2 repaired it is the round's only new expressive capability (refresh without accumulation; periods and phases as eigen-reads), and it enters at 2 and 2.
- **CX2's §4.3 on its own:** the law-level account of need is reading-neutral.
- **CX3's switched Jordan chain on its own:** per-tick typing misses drift that the union support shows.

---

## 10. Checks (/tmp/claude-0/ccx1/checks.py → checks.out; equations only, none models her)

| Id | What | Result |
|---|---|---|
| K1 | CX1 S2: site types gated by {k} and {l}; common divisor and reference weights | J_b = ∅; both reference weights 0; the minimal charged patterns are {k} and {l} |
| K2 | CX2 S1: two ticks, Bernoulli tilts; tick 2 tilted only after y₁ = 1; joint D₂ against the ledger | (η₁, η₂) = (0.3, 4): joint 0.492; path ledgers 0.022 and 0.679; E_on 0.399; E_off 0.351. (0.1, 6): 0.437 against 0.0025 / 0.691; (1, 3): 0.737 against 0.194 / 0.792 |
| K3 | CX2 S2: equal prior means, precisions 2 and 1, one shared datum | shift 0 → 0.167 (y = 1), → 1.667 (y = 10); mean posterior KL 0.078 ≤ prior KL 0.097; max per path 0.888 |
| K4 | CX3 S2: N₁ = 0.9I, N₂ = 0.9·swap | common r = (1, 1) gives rate 0.9 on both; ρ(N^∪) = 1.8; JSR (length 10) 0.9 |
| K5 | CX3 S1: z⁺ = 0.5z + μ(z)·0.5, μ = 1 − e^{−2max(z,0)}; indicator gate | vertex Jacobians 0.5, 0.5; true 1.5 at 0⁺, 1.32 at 0.1; indicator: runs at ±10⁻⁹ differ by 0.5 after one tick |
| K6 | CX4 S1: two arcs (means 1.0, 1.3, sd 0.3); integral of Σω_jf_jΠF_l | ω = (0.5, 0.5): 0.500; ω = (0.9, 0.1): 0.292 (Σω = 1); Pr(critical) = (0.240, 0.760) |
| K6b | CX4 S2: posterior (unexplained, arc 1, arc 2) at gap 1.45, ω_∅ = 0.05, g = N(1, 3²) | σ = 1: (0.015, 0.425, 0.560); 0.3: (0.005, 0.213, 0.782); 0.1: (0.005, 0.000, 0.995); 0.03: (0.993, 0, 0.007) |
| K7 | CX4 m1: points (age, strength) (0, 0), (1, 0.4), (2, 1); argmax over δ ∈ (0, 5] | only points 0 and 2 ever attain the max |
| K8 | CX5 S1: clones at 0, 5, −5 (precision 100), germline N(0, 25), abundances at the floor except A, datum 0.2 | responsibilities (naive, A, B, C) = (0.001, 0.999, ≈0, ≈0); the naive pool beats the weakest clone, an old memory is displaced |
| K9 | CX5 m1: Fixed-Share step (ε = 0.02, M + 1 = 4) in Hilbert's metric over 20 000 random steps | worst ratio 0.9883; Birkhoff bound 0.9899; claimed 1 − ε = 0.98 is exceeded |
| K10 | CX6 S1: rank-one PSD site, F_a = 100, F_b = ε | whitened coupling 1; γ_ba/m_b = 10, 100, 1 000 at ε = 1, 10⁻², 10⁻⁴ |
| K11 | CX6 S2: descriptor = energy (density ratio 1), leak ∝ (energy × crest)³, emission windows at higher crest | split-conformal coverage 0.900 on solo windows, 0.268 on emission windows, nominal 0.90 |

Hand derivations (no code):
- CX1: (RN) and its bound; the two PGF identities and the boosting variance; (OBS-MSG); DE for linear statistics; POS(a)–(b); SELF-MAR as sequential MAR.
- CX2: RD(a)–(c) (with the Hoeffding argument for ε²/8); E(c); C(a)–(b); §4.3's reading-neutrality; AMP(a) at equal covariances; the reverse-direction Rényi formula (m2); the per-need formula (m1).
- CX3: P(a)–(b) by the zeta transform; U(a), U(c); FIB(a)–(c); Prop. J; X4's eigenvalues; the gate-derivative term (S1).
- CX4: the max density; (CENS); residuation; SW's three inequalities; LY; ID; NX.
- CX5: replicator = Bayes; FL(a)–(b); the Birkhoff coefficient (m1); LK's reverberation constant.
- CX6: G-smooth(c); (DES); typed resets; OI; LW^S nesting; NF^R(d); the whitened-coupling bound (S1).

---

## 11. Proposed slots for round CY (a deepening round; up to 6)

| Slot | Deepens | Content |
|---|---|---|
| **CY1** | CX6 + CX1–CX5 | **The join written once with round CX's parts.** Clause RT derived from CX1's tiers with causal window typing (CX1 S1, CX6 m5), the reader-based reference with positivity and splits (Z3), typed resets (Z4). CX3's switched certificate with gate-derivative vertices and per-mode common r (CX3 S1–S2), replacing CERT(a)'s uniform ratio or declaring it per site type (CX6 S1). CX2's ledger as reads with its law-level statements made sound (CX2 S1). Inside 𝔈, the maximum of conformal and physical leak bounds (CX6 S2). CX4's frontier entered with S1–S2 repaired. The per-act log ratio held once (Z1). The count clause by clause. Nothing new added. |
| **CY2** | CX3 | **A certificate for state-dependent switching.** The gate, branch weight and occlusion pattern as state-dependent switches: a polytope that includes their derivative directions, piecewise-quadratic certificates with the S-procedure on the satiation set, per-mode common storage as an LP, union support for typing and chain length. Take CX4's latches and CX5's index root as blocks with their own rates. Say what holds under the indicator gate (boundedness) and what needs the smooth gate (incremental contraction). |
| **CY3** | CX2 | **The ledger made exact in law.** The KL identity over a life; Rényi bounds by essential supremum or a virtual filter (a read that gates nothing); the odometer for the realised loss; per-need losses with the correct base partition and Möbius components; hidden marks carried as (mean shift, precision ratio) with the residual term; CX6's (DES) and CX1's cells priced by ρ^{(0‖•)}(2). Neutral on every reading. |
| **CY4** | CX4 | **The tropical frontier with a correct site.** The normalised max/min likelihood with one unexplained weight; token-matched witnesses and positive-support holding times; dequantization stated for inference over critical roots; the hull as the concave hull; what the act may read of lateness and hazards with IS-9 per need, and where `own.time` sits, neutrally. What periods and phases her own life can identify at K10's scale. |
| **CY5** | CX5 against CW5 | **One family of bounded-branch memories.** Retained branches, naive centre rule, share law (floor or survival), retention threshold and carry-or-collapse as one operation, with CW5 and CX5 as corners. Displacement by novelty (CX5 S1). Per-path need-freedom with the occlusion corner stated. The information price of excluding gated evidence from lasting content at K10's scale, against CW5's efficiency. |
| **CY6** | CX1 + CX6 | **One reference design per block, and the three positions on act-shaped evidence.** Reconcile site-based (positivity) and reader-based (IS-9) references, with splits by reader set. Design statistics that are nonlinear (age with resets, mass) under each cell 𝔡, by path-level weights where needed. Decide, as a design choice and not a switch, between CX1's unweighted evidence, CX6's habit-weighted evidence and CX5's exclusion, by what each guarantees per path, in law and under misspecification (Z2). |

If one slot must wait, CY6 can fold into CY1 as a stated row. CY1 should not wait: three of this round's serious objections (CX1 S1, CX6 S1, CX6 S2) are settled only in the host.

---

## 12. Sources

Every work below is cited as the designs cite it, from prior reading, unless marked. No web search was run this session, and nothing was downloaded.
- Rubin, D. B. (1976). Inference and missing data. *Biometrika* 63. Seaman, S., Galati, J., Jackson, D. and Carlin, J. (2013). What is meant by "missing at random"? *Statistical Science* 28 (on realised and everywhere MAR). Orchard and Woodbury (1972); Louis (1982); Little and Rubin (2002).
- Tibshirani, R. J., Barber, R. F., Candès, E. J. and Ramdas, A. (2019). Conformal prediction under covariate shift. *NeurIPS* (as checked by CX6).
- Mironov, I. (2017). Rényi differential privacy. *CSF*. Feldman, V. and Zrnic, T. (2021). Individual privacy accounting via a Rényi filter. *NeurIPS* (as checked by CX2). Rogers, Roth, Ullman and Vadhan (2016); Whitehouse, Ramdas, Rogers and Wu (2023), on odometers and fully adaptive composition. Dong, Roth and Su (2022), Gaussian DP. Cesar and Rogers (as checked by CX2). Hoeffding (1963), for the ε²/8 argument.
- Rota and Strang (1960); Barabanov (1988); Jungers (2009), *The Joint Spectral Radius*; Ahmadi, Jungers, Parrilo and Roozbehani (2014) and Philippe, Essick, Dullerud and Jungers (2016) (as checked by CX3); Molchanov and Pyatnitskiy (1989); Johansson and Rantzer (1998); Mason and Shorten (2007); Rantzer (2015); Rothblum (1975); Kenanian, Balkan, Jungers and Tabuada (2019).
- Baccelli, Cohen, Olsder and Quadrat (1992); Gaubert (1995) (as checked by CX4); Gunawardena and Keane (1995); Akian, Quadrat and Viot (1998); Maragos (1994); Clark (1961).
- Herbster and Warmuth (1998), Fixed-Share; Bousquet and Warmuth (2002). Birkhoff (1957) and Atar and Zeitouni (1997) on projective contraction and filter stability; Del Moral (2004).
- Within the record: round CW's critics (CCW1's K4 numbers, its Z1–Z6 and its m1 on CW6, corrected here as CX6 S1), and the six round-CX designs with the status they give their sources.
