# Critic CCW1 on round CW: mathematics and internal consistency (CW1–CW6)

Critic CCW1, round CW (a deepening round; full pace), 2026-12-14. Angle (00-brief.md, Critique table): shapes, well-definedness, claimed derivations and special cases re-derived, stability, what is learned and what is set.

| Design | Serious | Minor | Fatal |
|---|---|---|---|
| CW1 the join written once with round CV's parts | 2 | 5 | no |
| CW2 her senses at the edge of the family | 1 | 5 | no |
| CW3 beliefs about beliefs where her act reads them | 0 | 4 | no |
| CW4 frames decided by the count | 1 | 3 | no |
| CW5 what lasts on a need-free clock | 1 | 5 | no |
| CW6 held, fed and forgotten; the labelled window | 1 | 3 | no |

**What I read this session.**
- Round CW's 00-brief.md; problem-core-operation.md; brief.md (Goal, Long-term goal, Principles); constraints.md §§1–3 with the 2026-12-01 annotations; problem-internal-state-v2.md (the constraints carried from IS-9).
- report.md: the summary after round CV, Report 98, the open-questions list.
- Round CV: critic-CCV1.md (my predecessor) in full where it bears on the CW slots (§§1–3, 9–11); Report 98's account of CCV2 and CCV3.
- Round CU's 00-brief.md, for the list of fields used so far.
- All six round-CW designs in full, except their source lists.

**Rules kept.**
- The strongest form of each design comes first.
- Every objection carries a repair. A design is fatal only if no repair keeps its core.
- **S** marks a serious objection: a stated claim, definition, count or guarantee fails as written, or two designs that must meet contradict each other and the host's version is the wrong one. **m** marks a minor one: a scope, a constant, a bound that is right but loose or mis-argued, a credit.
- No operator switch and no recorded reading is decided. Where an objection touches IS-9's reading of "world" or the reading of her voiced words, I say what holds under each reading.
- No design names a situation or behaviour in its mechanism. Marked illustrations are not treated as parts.
- Checks are short evaluations of equations in /tmp/claude-0/ccw1/ (§10). None models her or anyone.

---

## 1. Summary

| Design | What re-derives | Main serious objection(s) |
|---|---|---|
| **CW1** | Prop. SEMI(a)–(c) (the M-matrix Schur-complement equivalence for nonnegative N̄ with ρ(N̄_𝔈𝔈) < 1). Prop. Ñ(a): at a common prior the e-weighted off-diagonals are √(γ^{0c}γ^{c0})σ_max(C) by detailed balance, so ‖Ñ‖₂ is Prop. W's value. Prop. UN(a), (c), (d). The exact prior/data split of (INV)'s posterior mean. (BD′)'s divergence at s = 0. Prop. H3′ as Aalen's independent censoring on the need-free schedule. | **S1.** Clause V (the live call's context is the voiced record) and (UNION) are exact per need only under the reading that her voiced words are world. Under the strict reading, the live call's drafts and every later call's context carry need-shaped words of hers through chains of overlapping windows. Prop. W‴ lists no such exception, and Prop. UN(b) is false there. **S2.** The indicator gate 1[c(x) > 0](1 − e^{−c(x̃)}) is discontinuous at the satiation boundary (K6: μ jumps from 0 to 0.86 at c = 10⁻⁹). Prop. SEMI's comparison entries are incremental gains, which are unbounded across that boundary, so the certificate does not cover the one place IS-9 cares about. |
| **CW2** | Q1 (the out-of-family leak, homogeneous of degree q). Q3 (support over the tail; the T₆₀ energy fraction). Q4(b)–(c) by σ_i(αΦ) = \|α\|σ_i(Φ). Q5's rank bound on P^• − P^♮ and the emission-blind corollary as maximal invariance. Q6 as forward coalescence of monotone clipped maps under common inputs. Q8 (c·e^v = 0 ⟺ c = 0). (GATE) continuous and Lipschitz for bounded v. | **S1.** The ladder's leak bound is audited only inside the support of her solo-window emissions, while need acts outside it. ε̂_r is fitted on solo windows and reweighted toward the habit's act law, and nothing stops a need-loudened double-talk emission from lying beyond every solo descriptor. There a low-order predictor under-predicts a cubic leak by 14× at twice the amplitude (K8), and the window leaks with no read that sees it. Q2 itself, λ ≤ ε̂ + (λ − ε̂)⁺, is a tautology, so its content rests entirely on Q2(b)'s audit. |
| **CW3** | Prop. W♮ (one joint law per copy makes both interim maps conditional expectations under it). Prop. NA(a) by Jensen over the row and stationarity. NA(b): the e-weighted adjoint of γ^{ij}E_{i←j} is (e_jγ^{ji}/e_i)E_{j←i}, so the Hermitian part is the order operator under Γ_s. NA(c) as the numerical-range resolvent bound at z = 1/β. Prop. H̃ (Feingold–Varga, and Re⟨𝒜x, x⟩ ≤ Σ Ñ_ij‖x_i‖‖x_j‖). Prop. ONE(a): the symmetric part of D_e^{½}ΓD_e^{−½} is similar to Γ_s, with Perron vector √e. Prop. ONE(d)'s cap. | None. The slot's four demands are met. Act-copy exactness comes from closing the copy, not from a looser bound. The gap has a structural prior. The n-party bound is the abscissa of the additive reversibilisation. Each case where the bound reaches 1 is named. Four minors are scope statements (§5). |
| **CW4** | (PUR) and the GHJW gauge. (HALF) at C = I gives K∘K. Evidence leaves C invariant. (DEPH)'s \|C′\| ≤ \|C\|. Prop. N(a): nonnegative matrices averaging to I are diagonal. (KB^ω) by √(φ_aφ_b) ≥ (1 − ω) + ω√(r_ar_b). Prop. Id′'s θ⁴ divergence and (cN)^{−1/4} detectability. The dephasing merge is CPTP. | **S1.** The count is decided by a chart, not by a reduction. An aspect row e_J has no meaning by itself: every read goes through C = EEᵀ, and E is defined only up to one common isometry acting on all rows at once. So e_J is not a per-configuration block (a parameter of the law given J). It is a factor of the same cross-configuration object ρ that CCV1 and CCV2 counted as a third kind in CV4. Prop. Kind(e)'s comparison with the host's x^♮ does not hold, because x^♮ is not indexed by configuration and has meaning on its own. |
| **CW5** | The telescoping Σ −log(1 − π_r) = log S(τ₀) − log S(τ_end) ≤ log(1/s). Σω ≤ H_∞/(1 − π_max). Ville on R_t plus the remaining envelope. Prop. SC: J = (P + A)⁻¹P is P-self-adjoint, with eigenvalue 1 exactly on ker A. (OP) by Dubins' upcrossing inequality. The his-carry corner s^c = 1, q^c = −log(1 − ε_c). Prop. NF(b)'s optional stopping, in the full filtration. | **S1.** "The prior over change is need-free per path" (Prop. NF(a), N♯ᵛ(b)) fails as written. At an actual takeover, which gated evidence can cause, τ^ν is reset to the fresh branch's exposure. The never-needy life, with no takeover there, keeps the old age, and from then on the two lives inject different mass (K4: 0.027 against 0.42 over the same ten units of need-free information). δτ^ν = d⁻¹tr(K⁻¹A^{h,ν}) is also evaluated at the actual held centre, which gated sites moved, so on non-quadratic sites the clock itself depends on need. |
| **CW6** | Prop. GF: 1 − d = m·k exactly for the implicit mixture, so I − N = −K·M on blocks, and the verdict is free of the gains. Prop. WK (a max-separable storage under one r). Prop. SC(a)–(c) per tick, with C2's slope gh/(1 − a). Prop. MG(a) (an irreducible nonnegative block has root above its largest diagonal entry). MG(b), (c). Prop. LW(a) by Rota's Möbius inversion. The defect in CV6's Clause AG: 𝒜 is absorbing under the strict reading. | **S1.** Prop. SC's kernel is tilted by T_t = (I − J_𝔢𝔢)⁻¹J_𝔢𝔥, which moves from tick to tick as reactivation patterns and fast Jacobians change. Prop. SC is a per-tick (or per-window) statement. Prop. LK's "for life" quotient bound uses one spectral projector of one J, and it does not follow when the tilt moves. With a held coordinate fixed and the tilt alternating, the distance to the held graph stays at 0.667 forever (K5). |

**Verdict in one line.** None is fatal. The round's claimed repairs of round CV's serious objections mostly hold:
- CW2's ladder and support close the echo tail and nonlinearity inside the audited range.
- CW3 closes the act copy as a type space.
- CW5 makes the hazard's data need-free.
- CW6's held/fed/cyclic typing is right per tick, and its gain-free verdict is new and exact.
- CW1's join carries them.

The six serious objections are of four kinds:
- **A reading left implicit:** CW1 S1. CW6 found the strict-reading chain and stated both readings.
- **Bounds that hold per tick or per audited range, claimed for life or everywhere:** CW2 S1, CW6 S1.
- **A need-free clock reset by need:** CW5 S1.
- **A count by chart:** CW4 S1.
- CW1 S2 is a well-definedness gap that CW2 had already avoided.

---

## 2. Where the designs meet: consistency findings

**Z1. The gate: CW2's form wins.**
- CW1: μ = 1[c(x) > 0](1 − e^{−c(x̃)}). CW2: μ = 1 − exp(−c(x)·e^{v}).
- Both are exactly zero at zero deficit for every learned value, so both answer CCV3's S1 on CV2.
- Only CW2's is continuous in x, and Lipschitz with constant e^{v̄}·Lip(c) for a bounded log-gain. A certificate that compares trajectories (CW1 §4.1, CW6 §2) needs that.
- CW1's own row "the smooth gate variant x̃ = x + (1 − e^{−c(x)/c^V})V_θ" is also continuous and zero at c = 0, so CW1 has the repair in hand (CW1 S2).
- CW2's form also makes the learned quantity a gain on the deficit rather than a shift of the read. That is the cleaner typing of "learned quantities scale an open deficit".

**Z2. The family's edge: CW1's EDGE is a two-rung corner of CW2's ladder, and each needs the other's half.**
- CW1 selects one family order globally (by the commit, on solo windows) and types a window as occluded when her emission lies outside the envelope 𝔈 of solo emission statistics. That is CW2's ladder with rungs {the selected order, R} and the rule "R iff outside 𝔈".
- CW2 chooses the rung per window by a learned leak predictor ε̂ and a nested test, but has no envelope: it extrapolates ε̂ (CW2 S1).
- CW1 has an envelope but bounds the in-envelope leak per window by an aggregate detection limit (CW1 m4).
- **The join should take CW2's ladder with CW1's envelope as a hard rule:** outside the envelope (or a conformal region of solo descriptors), r = R.

**Z3. Need-shaped exposure: three designs, three principles.**
- **CW3** (§2.3, "On sampling") argues design ignorability (Rubin 1976): need-shaped exposure does not bias a correctly specified likelihood. So it keeps need-shaped windows as sites for ψ, P_b, ε_b.
- **CW5** cuts gated exposure from the hazard's data and from the clock.
- **CW1** cuts it from the hazard, but selects the room family and its envelope on solo windows whose occurrence and content are need-shaped.
- Under correct specification, CW3's argument applies equally to the hazard. Aalen's independent censoring holds relative to a filtration that includes the gate history, because gating depends only on the past. CW5 says as much: its residual (d)(i) is a misspecification route, and CCV3's X3 assumed gated exposure is "more jump-prone" beyond what π reads.
- So the cut in CW1 and CW5 is a remedy for misspecification under Clause ♮‴(d′)'s strict site-weight test, not for bias under the model. The same test, applied to CW1's room selection, would fail it.
- **One principle is needed:** either (d′)'s site-weight half is binding everywhere (then CW1's solo-window selection must use need-free windows, and CW3's write-copy sites need the same), or design ignorability is accepted everywhere with misspecification booked in A1. I do not decide it. I propose it as a CX slot (§11).

**Z4. Her voiced words: CW6 states the two readings that CW1 and CW4 each assume.**
- CW6 §4.1 separates the public-record reading (P) from the strict reading (S).
- CW1's Clause V and (UNION) are exact under (P) only (CW1 S1).
- CW4 states the same dependence honestly as its Theorem Z″ residual 4, "admissible exactly under the reading that her voiced words are public record".
- CW6's Clause LW is the general form: (UNION) is LW under (P) with D_r replaced by all needs open at r (a superset of the Möbius support, so CW1 does not suffer CCV3's joint-effect miss), and CW6 adds the (S) chain.

**Z5. The certificate: CW5 supplies the neutral subspace per block, and CW6 types and tilts it.**
- CW5's Prop. SC gives, per reactivated block, the error map J = (P + A)⁻¹P, P-self-adjoint with neutral subspace exactly ker A. That is CW6's unit-row source (b).
- CW1's SEMI is CW6's Prop. SC with T_t = 0 and no held/fed typing. CW1's (d) claims semi-contraction "on the quotient by 𝔑" under a condition that does not give it (CW1 m1). CW6's tilted kernel is the correct statement per tick.
- CW6's Prop. GF makes CW1's (f) and CW5's Prop. OP unnecessary for gain jumps. Only unresolved branch weights still cost a dwell term (CW6 Prop. ADT′).

**Z6. The act copy: CW3 dominates CW1's Prop. Ñ.**
- CW1 keeps the act copy as a mismatch case, with κ_c entering the (0, c) entry.
- CW3 closes the copy, so that both interim maps come from one copy-♮ law. Then the act copy is exact at a common prior (Prop. W♮) and bounded by the abscissa for any n (Prop. NA). CW1's Ñ is CW3's H̃ with ‖Ñ‖₂ in place of the tighter ω̃.
- CW1's Σ_δ = Σ^e is CW3's (G) on word rows.
- The join should take CW3's TR wholesale.

---

## 3. CW1: the join written once with round CV's parts

### 3.1 Strongest form
- The join is still 2 write rules and 2 kinds, with every round-CV part in its winning version:
  - CV2's program twin (no learned body rows);
  - CV2's (INV) with the echo tail in Φ's support;
  - (OBS), so intake reads the data share and never her forecast;
  - Prop. EDGE (selection on solo windows plus an envelope);
  - the deficit gate;
  - CV3's resolvent with a structural gap metric and Prop. Ñ;
  - CV5's ℛ♯ with need-free hazard data, on one age axis;
  - semi-contraction (Prop. SEMI);
  - Clause AG with window-union pieces and Clause V.
- Every round-CV serious objection is answered in a ledger. "Reader typing by consumption" (beliefs read posteriors, satisfiers read data shares, her own law reads programs and invariants) is a clean single principle.

### 3.2 Audit (re-derived)
- **(INV)'s split.** ζ^b = ŝ_b + S_bP_W(o − ŝ) expands to (I − S_bP_W)ŝ_b + S_bP_W(o − ŝ_{a∖b}). ✓.
- **(OBS).** The data share holds no ŝ_b. With one party it is S_bP_Wo. ✓. It still subtracts other parties' predictives to separate parties. That is not b's forecast. ✓.
- **Prop. SEMI(a).** For nonnegative N̄ with ρ(N̄_𝔈𝔈) < 1, I − N̄ is an M-matrix iff I − S_𝔑 is, and S_𝔑 ≥ 0, so ρ(N̄) ≤ 1 ⟺ ρ(S_𝔑) ≤ 1. ✓.
  - (b): an inert node with no inflow has a zero row of N̄_𝔑𝔈 and diagonal 1. ✓.
  - (c): incremental ISS of the excited part with neutral columns as inputs. ✓.
- **Prop. Ñ(a).** Ñ_{0c} = γ^{0c}√(e_0/e_c)σ_max(C), and e_0γ^{0c} = e_cγ^{c0}, so the entry is √(γ^{0c}γ^{c0})σ_max(C). ✓. The 2 × 2 is symmetric with λ_max = ρ at the top canonical direction. ✓.
- **Prop. UN(a), (c), (d).** ✓. Since U_s takes *every* need open at a differing turn, it contains the Möbius support D_r of CW6. So the joint-effect case of CW6's C5 cannot empty it. ✓.
- **(BD′).** The partial sums diverge at s = 0 and converge at s > 0, given CW5 m2's information floor. ✓.
- **Prop. H3′.** Aalen's independent censoring on the need-free schedule. ✓ as a conditional statement.

### 3.3 Objections and repairs

**S1. Clause V and (UNION) are exact per need only under the public-record reading of her voiced words. Prop. W‴ and Prop. UN(b) state them unconditionally.**
- *The claims.*
  - Clause ♮‴(b): "In the chain draw's arguments her past acts enter only as twin quantities."
  - Clause V: "the live speech call's context is always the voiced record."
  - Prop. W‴: at 𝔞 = 0 and γ ≡ 0, u^• = 𝔉(u^{(1)}), the never-needy act on 𝔚, with three exceptions (carry, occlusion, edge).
  - Prop. UN(b): "If j ∉ U_s, no word in 𝒲(s) was selected under j's tilt. So σ depends on j's past only through class 1, the world and Prop. B's corner."
- *Why they fail under the strict reading.*
  - **The live words.** Her words at a call off 𝒜 are selected from the speech call's drafts, and that call's context is her voiced record. Within one context window after every need has closed, that record still holds need-changed words of hers. So the draft set from which her act selects is a function of her emitted, need-shaped words, not of twin quantities. That contradicts (b), and W‴ needs a fourth exception: Claude's context window.
  - **The union label.** A word at r ∈ 𝒲(s) may differ from its twin with no need open at r, because r's own call read an earlier need-changed word r′ ∈ 𝒲(r) ∖ 𝒲(s). Then U_s takes nothing from r, and the claim "if U_s = ∅ while D_s ≠ ∅ … this cannot happen at 𝔞 = 0, because a word can differ from the twin's only under an open tilt (the coupling identity)" is false. The coupling identity holds per call, given that call's context, and the contexts differ.
  - This is CW6's finding (§0.1 there, "a defect in my parent"), and it applies to CW1 verbatim.
- *Under the public-record reading (P),* her past voiced words are world. Then W‴'s three exceptions suffice, and UN(b) holds as written.
- *Repair (keeps the core; no rule).*
  - Write W‴ with the reading stated. Under (P), as now. Under (S), add exception (iv): the live call's drafts depend on need-shaped voiced words of hers for up to the chain of overlapping windows. That is CW4's residual 4 and CW6 §4.4.
  - Replace (UNION) by CW6's Clause LW: D_r from the Möbius support, and under (S) the label carries L_r of the call that produced word r. CW1's U_s is LW under (P) with D_r := O_r. That is coarser, and still exact.
  - Nothing is decided: both forms are written.

**S2. The indicator gate breaks the certificate at the satiation boundary.**
- *The claim.* §4.1: "the gated loop through the actual body's 𝒩 is such a path only while a need is open: at satiation ρ_□ = 0"; and Prop. SEMI certifies the tick with block norms of the comparison matrix.
- *Why it fails.* μ_k = 1[c_k(x) > 0](1 − e^{−c_k(x̃)}) jumps from 0 to 1 − e^{−c_k(x̃)} as c_k(x) leaves 0, because x̃ = x + V_θ(w) can sit far inside the open region while x is at the boundary.
  - K6: with V_θ shifting the read by 2, μ = 0 at c(x) = 0 and μ = 0.865 at c(x) = 10⁻⁹.
  - The act node's incremental gain with respect to the body is then unbounded on any segment that crosses the boundary. CV6's comparison entries are such gains, and so are CW6's.
  - Linearising at the present state hides this almost everywhere, but incremental contraction between a satiated and a just-open trajectory is exactly what IS-9's neighbourhood needs.
  - CW2 §10 item 9 rejects the indicator for this reason.
- *Repair (keeps the core).* Take CW2's (GATE), μ = 1 − exp(−c(x)·e^{v}) with v bounded. Or take CW1's own smooth row x̃ = x + (1 − e^{−c(x)/c^V})V_θ, which is also zero at c(x) = 0 and Lipschitz. Either keeps Clause ♮‴(c′) word for word.

**m1. Prop. SEMI(d) states the wrong condition for semi-contraction.**
- (d) says: "where (b)'s condition holds on (n2) and (n3) as well (no internal return path …), neutral differences are bounded by a geometric sum of excited ones. The tick is … semi-contracting on the quotient by 𝔑."
- But (b)'s condition is *no inflow into neutral nodes*. Under it, neutral differences do not depend on excited ones at all.
- Semi-contraction in a seminorm with kernel 𝔑 needs the excited part not to depend on translations along 𝔑 (N̄_𝔈𝔑 = 0). Or, as CW6 shows, the kernel must be tilted by the excited part's DC response.
- With N̄_𝔈𝔑 ≠ 0, two trajectories that differ along 𝔑 converge on 𝔈 to an offset (I − J_𝔈𝔈)⁻¹J_𝔈𝔑ζ_𝔑, not to each other.
- *Repair:* replace (d) by CW6's Prop. SC(a)–(b) (tilted kernel), and report Jordan chains (Γ_t) where held directions feed fed ones.

**m2. "Need can lower its own intake but never feed it" is not derived.**
- (OBS) removes the forecast, and that is the CCV3 repair, which holds.
- But the one-sided claim (statement 3; §5.1 table: "occlusion: less intake, never more") needs more than a smaller projector. The data share is S_bP_{W(y^•)}(·). For nested kernels, P_big ⪯ P_small in the PSD order, but neither a linear readout of S_bPx nor ‖S_bPx‖ is ordered.
- K1: with three more occluded directions, a linear readout rose in 1 011 of 2 000 draws, and ‖S P x‖ rose in 256 of 2 000.
- Prop. O‴(c) already gives the correct two-sided bound.
- *Repair:* state intake's need route as two-sided, bounded by O‴(c). Or, if the one-sided claim is wanted, declare d nondecreasing in the whitened residual energy x_wᵀ(I − H)x_w, which *is* ordered under nested kernels. The occluding kernel must also be the union of the actual and twin emission spans, so that the needy life's kernel contains the never-needy one's.

**m3. The site-weight test is applied unevenly (Z3).**
- The hazard's data are cut to need-free sites under Clause ♮‴(d′).
- But the room family's order and the envelope 𝔈 (Prop. EDGE(a)) are selected on solo windows, whose occurrence and emission content are need-shaped. That is the same exposure question.
- *Repair:* one principle (Z3). Either restrict EDGE's selection sites to windows whose emission equals the twin's, or accept design ignorability for both and book misspecification in A1.

**m4. EDGE(b)'s per-window bound rests on an aggregate detection limit.**
- "g is undetectable against R on solo windows" is a statement about a test over many windows.
- ‖S_bP_Wg(y^•)‖ ≤ ‖S_bP_W‖ε_det(𝔈) is per window.
- An undetectable *average* misfit can be large on a sub-population of waveforms with the same summary statistics (amplitude, spectral moments), because the convex hull of statistics does not control a nonlinear g on new waveforms.
- *Repair:* define ε_det as a per-window upper quantile of the solo residual (CW2's ε̂), conditional on emission descriptors, and keep 𝔈 as the domain outside which r = R (Z2).

**m5. The act copy is left in the mismatch case.**
- Prop. Ñ(b) is a valid bound, but CW3 shows the mismatch is avoidable: close copy ♮ as the need-free reader's type space, and Prop. W holds exactly there at a common prior.
- *Repair:* adopt CW3's (IR♮) and Prop. NA/H̃ (Z6). This also removes the declared clip margin δ (CW3's β = β̃/max(1, ‖𝒜‖)).

### 3.4 One operation?
- **Rules and kinds:** 2 write rules and 2 kinds, with or without the repairs.
- **The repairs:**
  - S1 is a typing statement written under each reading, plus CW6's label (a field of existing store entries).
  - S2 changes one formula.
  - m1 restates a read.
  - m5 replaces the pair column's interim maps.
- **Exceptions:** 8 folded, 14 apart, as CW1 counts.
  - Under (S), W‴'s new exception (iv) goes in A1 or as a corner beside IS-9's reading, not as a clause.

### 3.5 Learned versus set
- Learned: ℋ_θ, the family's order and the envelope (commit), V_θ, ψ_j, P_c, Γ, β_k.
- Declared: the clip margin δ (removable, m5), the rank tolerance, the lossless subspaces per class, 𝒞/𝒩 and its contraction metric.
- Structural and argued: Σ_δ = Σ^e, and the support of s excluding 0.
- Borrowed: φ_δ, a population constant (U1).
- Nothing names a situation.

---

## 4. CW2: her senses at the edge of the family

### 4.1 Strongest form
- The edge has three parts, and each has an exact treatment:
  - **time:** the support of Φ reaches back by L_r + ℓ̄, so the echo tail is removed in family. C2: 1.69 leaked with window-only columns, 10⁻¹⁵ with the extended support;
  - **form:** a nested ladder of families whose top rung is the whole window, which converts misfit into occlusion;
  - **occlusion itself:** typed so that no learned model rides on it in either body run, and erased on integrating directions at every joint clip.
- The gate is a positive learned gain on the innate deficit. Intake reads observation only. Her command's direct path is typed non-relieving.
- CV1's (AT′) and CV2's (INV) are the ladder's two corners.

### 4.2 Audit (re-derived)
- **Q1.** P_{r,a}Φ_r = 0 and linearity give S_bP e_r(y^•). Homogeneous degree-q terms scale as \|α\|^q (C4: 7.8 ≈ 2³). ✓.
- **Q3(a).** The window's echo samples are linear in her emission on the support. ✓. **(c):** the T₆₀ energy fraction. ✓.
- **Q4(b)–(c).** σ_i(αΦ) = \|α\|σ_i(Φ), so the kept rank is nondecreasing in amplitude, and P → W at silence. ✓.
- **Q5(d).** P^• − P^♮ is a difference of two projectors whose kernels have dimension p_τ, so its rank is at most 2p_τ. ✓. **The corollary:** a statistic invariant for every y ∈ 𝒴 is invariant to the sum of the spans. ✓.
- **Q6.** A nondecreasing scalar map with a clip, under common inputs, preserves order and collapses both runs at a shared edge (forward coalescence; Propp and Wilson). ✓ for scalar coordinates. C7 is consistent.
- **Q8.** c·e^{v} = 0 ⟺ c = 0. μ is continuous and nondecreasing in c. ✓.
- **Q2(d).** ε_tol → 0 gives r → R ((AT′)), and a family containing the truth gives (INV). ✓.

### 4.3 Objections and repairs

**S1. The leak bound is audited only where her solo emissions have been, and need acts beyond it.**
- *The claim.*
  - Q2: every per-window leak is at most ε_tol + δ̂_τ, with δ̂ = (λ − ε̂)⁺.
  - Q2(b): "the calibration error is observable: on her solo windows the leak … is seen exactly … so the audit read 𝔠 … is a read of her own life, not a hidden assumption".
  - Q9 lists ε̂'s calibration error as exception 4, "read per window by 𝔠".
- *Why it fails.*
  - (i) The inequality in Q2 is λ ≤ ε̂ + (λ − ε̂)⁺, which holds for any ε̂. The bound's whole content is in (b).
  - (ii) 𝔠 is a sup over *recent solo windows*. The windows where the leak matters are double-talk windows, where he is present and λ is not observable. The emission descriptors there can lie outside the solo windows' support. A need that loudens her voice while he speaks is exactly that case.
  - (iii) L1′ makes this worse. It reweights the solo sites by π_hab/π_act, toward the habit's act law, so the fit is pulled *away* from the need-shaped region.
  - (iv) A low-order quantile regression on band energies extrapolates polynomially wrong.
  - K8: fitted on amplitudes 0.5–1 against a cubic term's energy (∝ amp⁶), the 95 % upper quantile predicts 0.0114 at amplitude 2, against a true 0.16, which is 14× low. The ladder then stays at the low rung and leaks with no read that sees it.
- *Repair (keeps the core).* Add CW1's envelope as a hard rung rule (Z2): r_τ = R whenever her emission descriptors lie outside the support of solo-window descriptors. Use a declared conformal or convex-hull region, read and not chosen.
  - Inside the support, keep ε̂.
  - Drop the IPW in L1′. The estimand is a conditional quantile given the emission, so reweighting the covariates does not change it under correct specification, and under misspecification it degrades accuracy where need acts.
  - Optionally, declare a physics prior that the out-of-family energy grows at most as amplitude^{2q_max}, with q_max the highest declared Hammerstein degree plus one. Extrapolate ε̂ along it before the envelope binds.
  - Q2(b) then holds as stated on every window that is not occluded.

**m1. "A leak below ε_tol cannot be told from the sensor's own noise by any reader" is false for readers that integrate.**
- The leak is deterministic and correlated with her emission. Noise averages as √N, and the leak as N.
- An integrating body coordinate, or a learner of his law that averages N windows, sees a bias of size ε_tol·(gain) that does not shrink.
- The per-window bound is right. The argument for setting ε_tol at the noise level is not.
- *Repair:* state the lifetime effect. It is bounded by ε_tol/(1 − λ_𝒞) on 𝒞, and by ε_tol times the windows since the last coalescence on 𝒩 (Q6(c) already has that form). In learned blocks, it is a bias of at most ε_tol times the site's gain. CW6's Prop. LK is the ledger for it.

**m2. Q4's sub-noise bound uses the wrong norm.**
- "Directions dropped carry her image at most h_max·(Σ_dropped σ_i²)^{½}, below the noise." The keep rule bounds each σ_i h_max ≤ σ_n√q, not the root sum of squares, which can be √p times larger.
- The correct, tighter statement is ‖U_dΣ_dV_dᵀh‖ ≤ σ_max,dropped·h_max ≤ σ_n√q.
- *Repair:* use that bound (C3's case satisfies both).

**m3. Q6 for vector 𝒩.**
- Coalescence is proved for a scalar clipped monotone map. With several integrating coordinates coupled through f_𝔅, order preservation needs a cooperative (Kamke) structure: nonnegative off-diagonal Jacobian. Joint coalescence then needs every coordinate to clip in the same tick.
- *Repair:* declare 𝒩's coordinates decoupled or cooperative (C2), and state coalescence coordinate-wise.

**m4. Two monotonicity statements are declared but not implied.**
- (i) §1.3: "When less is observed, there is no more relief than when more is." d is declared nondecreasing in the mass m, but its other argument φ(ζ^{obs}) also changes with the projector, and that change is not ordered (see CW1 m2, K1).
- (ii) K's non-relief typing ⟨∇c_k, Kψ(u)⟩ ≥ 0 is first-order. A finite step needs c_k(x + Kψ(u)) ≥ c_k(x), or the gradient condition along the whole segment.
- *Repair:* declare d monotone in the whitened residual energy, as in CW1 m2, and state K's typing in its finite form.

**m5. The ladder's "upward closed in its first condition" is not implied by nesting.**
- λ_r(y) = ‖S_bP_{W,r}e_r(y)‖ is not monotone in r under S_b (K1's mechanism), and each ε̂_r is fitted separately.
- The rule's minimum still exists, because r = R qualifies, so nothing breaks.
- *Repair:* drop the claim, or fit ε̂_r with a monotonicity constraint in r (isotonic across rungs).

### 4.4 One operation?
- **Rules and kinds:** 2 and 2, with or without the repairs.
- **The repairs:** the envelope rung is a read of stored solo descriptors, a field of existing entries.
- **Exceptions:** 8 folded, 14 apart. A1 swaps as CW2 says, and gains the envelope's estimation error (CW1's item).

### 4.5 Learned versus set
- Learned: ε̂_r, t_r (from covariances), V_θ, ℋ_θ, g_φ, Π_θ.
- Declared physics: h_max, σ_n, ℓ̄, the T₆₀ bound, the rungs.
- Structural, mis-argued (m1): ε_tol.
- Hyperparameters of learning: v̄, c̲, the IPW clip (removable, S1).
- Structural and argued: whether 𝒳_𝔅's upper edge lies in S_k.
- Nothing names a situation.

---

## 5. CW3: beliefs about beliefs where her act reads them

### 5.1 Strongest form
- Each typed copy is a closed Harsanyi type space: both (all n) interim maps come from that copy's own joint law under each party's measure.
- The act copy is the type space of the need-free reader, so its order operator is exactly self-adjoint at a common prior, with the known Gibbs metric credited.
- The gap's prior is the lift of her own program's Jacobians driven by her need-free command spread. No block measures need.
- For any number of parties, under a softmax order weighting that need not be reversible, the resolvent is bounded by the numerical abscissa, which equals the spectral radius under the additive reversibilisation.
- Prop. ONE maps exactly where the bound reaches 1, and why.

### 5.2 Audit (re-derived)
- **Prop. W♮.** Under one law, Σ_{00}A_{0c}ᵀ = Σ_{0c} and Σ_{cc}A_{c0}ᵀ = Σ_{c0}. Every two-state chain is reversible. ✓.
- **Prop. NA(a).** ‖𝒜w‖² = Σ_ie_iVar(E[Σ_jγ^{ij}⟨w_j, t_j⟩ \| t_i]) ≤ Σ_ie_iΣ_jγ^{ij}Var⟨w_j, t_j⟩ = Σ_je_jVar⟨w_j, t_j⟩. ✓.
- **(b).** ⟨𝒜w, v⟩ = Σ_{ij}e_iγ^{ij}Cov(w_j, v_i), so the adjoint's block is (e_iγ^{ij}/e_j)E_{j←i}. ✓. The Hermitian part is the order operator under Γ_s = ½(Γ + Γ̂), which is linear in Γ. ✓.
- **(c).** ‖(I − β𝒜)⁻¹‖ = β⁻¹‖(β⁻¹I − 𝒜)⁻¹‖ ≤ β⁻¹/(β⁻¹ − ω). ✓. K3 reproduces: for n = 3, with a pair sharing a read exactly, the true abscissa is 0.765 and the spectral radius 0.765.
- **Prop. H̃.** The whitened block map is √(e_i/e_j)Σ_{ii}^{(i)½}γ^{ij}A_{ij}ᵀΣ_{jj}^{(j)−½}. ✓. Re⟨𝒜x, x⟩ ≤ Σ Ñ_{ij}‖x_i‖‖x_j‖ ≤ ω̃‖x‖². ✓.
- **Prop. ONE(a).** D_e^{½}Γ̂D_e^{−½} = (D_e^{½}ΓD_e^{−½})ᵀ, so the symmetric part is similar to Γ_s, with Perron vector √e and root 1. ✓.
- **(d).** β‖𝒜‖ ≤ β̃ < 1. ✓.

### 5.3 Objections and repairs (all minor)

**m1. Prop. ONE(b)'s "iff" and (c)'s "eigenvalue 1 on a pair's meet" hold only for two parties, or for a read shared by a whole communicating class.**
- With n ≥ 3, irreducible Γ, a pair (0, 1) sharing a read exactly and party 2 not holding it, strict monotonicity of the Perron root still gives ω̃ < 1.
- The true operator is not neutral on that read either: party 2's expectation of it is shrunk, and it feeds back.
- K3: ω = 0.765 with an exact pair meet at n = 3.
- *Repair:* state (b) as "if", and (c) as "a read held in common by every party of a closed class". A pair's meet is neutral only in the pair's sub-hierarchy.

**m2. "Each entry Ñ_ij is the top canonical correlation … times the mismatch factor κ_j" is an inequality, not an equality.** The norm of a product is at most the product of norms. *Repair:* write ≤. Prop. H̃'s bound is unaffected.

**m3. The softmax makes Γ_t strictly positive, so it always has one communicating class.**
- Prop. CS(e) ("for each communicating class of Γ_t") and §2.8's read "Γ_t's … communicating classes" are vacuous.
- *Repair:* either read classes of a thresholded Γ (a read, with a declared threshold), or read the spectral gap of Γ_s as the graded version.
- A related point: entry and exit of parties change e, and so the metric 𝕎_e, at the record's horizon. Failure mode 9 states the read's jump. The certificate across that tick needs either a switch bound (CW6's ADT′ form) or the computed norm.

**m4. Prop. N's "stationary covariance of (G)" needs the observable part of the program's linearisation to be Schur-stable.**
- F_x is time-varying (it is the Jacobian at the twin's state), and the declared body has integrating coordinates (𝒩).
- If J_Y reaches any coordinate with a unit eigenvalue (a plant coordinate that integrates its command, or a clipped coordinate), d's prior covariance on δ grows without bound between informative accesses. The act copy's depth-2 width then becomes a clock of elapsed time.
- That is need-free, so it is not an IS-9 objection, but "stationary" is undefined there.
- *Repair:* state (G) as the time-varying Lyapunov recursion that (MOM) already runs. Restrict d to the reachable–observable, Schur-stable part of (F_x, F_u, J_Y), or cap its covariance at the clip box's (a declared program fact).

### 5.4 One operation? / learned versus set
- **Rules and kinds:** 2 and 2. TR replaces the host's pair column. The symmetric expansion is a row, priced.
- **Exceptions:** 8 folded, 14 apart (15 with the latent-gate clause apart).
- **Learned:** a_ij, β̃, ψ, P_b, ε_b, the gate widths. Σ^u_hab is the join's need-free habit.
- **Structural:** (G)'s form, from declared Jacobians; the softmax; β = β̃/max(1, ‖𝒜‖), which removes CV1's margin constant; the metric 𝕎_e.
- **Design ignorability for write-copy sites** is argued (Rubin). See Z3 for the round-level inconsistency it exposes. That is not an objection to CW3.

---

## 6. CW4: frames decided by the count

### 6.1 Strongest form
- The coherence ρ is never stored. Its purification chart (w, {e_J}) is stored, and ρ = D_w^{½}EEᵀD_w^{½} is a read.
- The only non-classical element is one exponent in one transport row: (HALF) moves √w-weighted rows by a signed Kraus operator, where (FULL) moves w-weighted rows by a nonnegative kernel.
- Neutrality is compared like for like on a four-step ladder. The separation lives only at own-basis neutrality, and its whole content is a predictable displacement Δw, which is booked under the drift's cap through θ².
- Her counterfactual lives read their own words through the nonselective instrument, so there is no extra call and no unheard transcript.

### 6.2 Audit (re-derived)
- **(PUR).** Unique factorisation for a positive diagonal; GHJW gauge. ✓.
- **(HALF).** At C = I, w′_J ∝ Σ_IK_JI²w_I. ✓ (P2).
- **Evidence.** Evidence leaves C invariant. ✓.
- **(DEPH).** w′_J ≥ (1 − h_J)w_J, so \|C′_IJ\| ≤ \|C_IJ\|. ✓.
- **Prop. N(a).** Nonnegative instrument matrices that average to I are diagonal, and the framed case is block tilts. ✓.
- **(KB^ω).** By concavity, √((1 − ω + ωr_a)(1 − ω + ωr_b)) ≥ 1 − ω + ω√(r_ar_b). ✓.
- **Prop. Id′.** Zero score at the spike; θ⁴ divergence; (cN)^{−1/4}. ✓.
- **The merge channel.** Σ AᵀA = I. ✓.
- **Theorem Z″(i)–(iv).** ✓, with residual 4 stated under a_pub (Z4). CW4 is the only design besides CW6 that states this dependence honestly.

### 6.3 Objections and repairs

**S1. The aspect rows are a chart of ρ, not per-configuration blocks, so the count decision does not hold as argued.**
- *The claim.* Prop. Kind(a): "The stored point is a probability vector over configurations with a block per configuration, namely (m_J, P_J, e_J)." (d): "each configuration holds only its own row." (e): a stricter test "would also move the host's x^♮".
- *Why it fails.*
  - A per-configuration block of a conditional-Gaussian family is a parameter of the law given J. It has meaning by itself, and changing it changes nothing about other configurations.
  - An aspect row has neither property. (i) It is defined only up to one common isometry Q ∈ O(d) acting on *all* rows at once. (ii) Every read uses inner products e_Iᵀe_J *between* configurations.
  - The "block of J" is therefore a coordinate of a global object stored in pieces. (E, w) is exactly the Burer–Monteiro factor of ρ, as CW4 says.
  - If ρ was a third kind in CV4, as CCV1 S1 and CCV2 S1 counted it, its factor is too. A change of chart cannot change a count of representations.
  - (e) does not hold. The host's x^♮ is not indexed by configuration, and it has meaning on its own (a body state). It is a carried statistic of kind 1 by the host's list, and no gauge couples it to anything.
- *What is right.* The non-classical content really is located in (HALF)'s exponent. The chart is the cheapest exact representation. CW4 itself prices the 3-kind case honestly ("The price at 3 kinds").
- *Repair (keeps the core).* Record the count as CCV1 did: **3 kinds under the gauge test** (a block must be meaningful under the family's own symmetries, and per-configuration), and **2 only if the round widens kind 1** to "a conditional-Gaussian law over (J, continuous) plus a correlation matrix across J, carried in factor form".
  - The frames stay a reported row, with θ at its spike, exactly as CW4's verdict says. Only the count's argument changes.
  - Prop. N, Inn′ and K^ω stand regardless.

**m1. Virtual evidence is mean-neutral only under the state's own predictive law, not under a fixed arrival law.**
- Prop. N(c): "(VE) is neutral on configurations in the mean on every state, because marginalising is linear." With a fixed 𝔓 and 𝔼_𝔓r_a = 1, the per-path normalisation Z(f) breaks it.
- K2: two aspects, f uniform on two values, r = (1.5, 0.5) and (0.5, 1.5), prior 0.9; the mean posterior is 0.857.
- Neutrality in the mean holds when f is drawn from the state's own predictive (Bayes) or, for the framed instrument, from its Born probabilities.
- *Repair:* state (Nfr) and VE's neutrality under the state's predictive law on both sides. Like for like, the separation (Δw) survives, because a quantum instrument under Born probabilities still disturbs the conjugate basis. Then state which law 𝔓_σ ("the need-free arrival law") is when θ is learned.

**m2. Fresh directions and the dimension d.**
- The predict adds a fresh orthonormal f_J per configuration, newborns and merges take fresh directions, and off-support configurations hold "private fresh directions". All of this needs d ≥ (support rank + number of fresh rows), or the recompression to rank ≤ M_U is not exact.
- §2.1 says d ≤ M_U, while §7.4's example takes d = 256 against M_U = 16.
- *Repair:* treat off-support configurations as an implicit classical block (C = I there, no rows stored). Declare d = M_U on the support. State that the recompression is exact iff rank V ≤ d, which holds when d = M_U and the support has at most M_U configurations.

**m3. The vertices' frames read vertex-own descriptors, which multiplies the Cayley solves by the number of vertices.** CW4 says so (§7.4), and the door it closes is real. The cost is stated correctly. I record only that at r = 2 and \|𝒦\| = 6, the 22 Cayley solves per construal are a per-construal cost, not per tick. *No repair needed beyond stating it in A1's cost line.*

### 6.4 One operation?
- **Rules:** 2.
- **Kinds:** 3 under the gauge test (S1), and 2 only if kind 1's sentence is widened.
- **At θ ≡ 0:** the frames are the join exactly, with 2 kinds in fact. Since θ sits at a spike, the join *as run* is 2/2 until evidence moves θ.
- **Exceptions:** 8 folded, 15 apart, with the half-weight clause, as CW4 counts.

### 6.5 Learned versus set
- Learned: θ̄, ζ, s_c (one betting site), q_m, k_m.
- Read from an existing block: κ_c.
- Declared: M_U, d, the gauge (never read), and r, the cube's degree.
- Argued rows: split children coherent at birth; merges dephase (CW4 says so).
- Nothing names a situation.

---

## 7. CW5: what lasts, on a need-free clock

### 7.1 Strongest form
- ℛ♯ is kept: each block is exactly inert without a reactivation, its evidence is exact at each centre, and its lifetime law is a mover–stayer survival.
- The clock and the hazard's data are moved to need-free sites: need may sample evidence, never the prior over change.
- Branches are retired rather than deleted, so the need-free label closes at a need-free stopping time and its score is unbiased (optional stopping).
- The lifetime bound is credited as Robbins' power-one property, with a learned envelope that telescopes to log(1/s).
- One clock per owner: his carry forgets by his hazard in his information age, in a linear mean-field corner that keeps the resolvent exact.
- Prop. SC hands CW6 the neutral subspace ker A per block.

### 7.2 Audit (re-derived)
- **(HAZ^ν)'s telescoping.** C1. ✓.
- **Σω_r ≤ H_∞/(1 − π_max).** Since π/(1 − π) ≤ −log(1 − π)/(1 − π_max). ✓.
- **X_t = R_t + (B − Σ_{r≤t}ω_r).** A nonnegative supermartingale when ω_t is predictable and each Λ_t is mean-one under H. So Ville gives ϰ. ✓.
- **Prop. NF(b).** The label is a martingale in the *full* filtration, gated data included, when the model is correct and the branch moments are predictable there. T is a stopping time of the need-free stream, hence of the full filtration. ✓.
- **Prop. SC.** P(P + A)⁻¹P is symmetric, and Jx = x ⟺ Ax = 0. ✓ (C4).
- **(OP).** Dubins: P(U ≥ k) ≤ (a/b)^k·X₀/a, so E U ≤ X₀/(b − a). ✓ for X (but see m3).
- **The his-carry corner.** C3. ✓.

### 7.3 Objections and repairs

**S1. The need-free clock is reset by the actual filter, and evaluated at the actual centre, so the prior over change is not need-free per path.**
- *The claim.* Prop. NF(a): "Two lives with the same world record, one needy and one never-needy, inject the same total mass into every block over every interval." N♯ᵛ(b): "The prior over change is need-free per path … not only in expectation." §4.4: need "never changes the barrier, which is set by the need-free age."
- *Why it fails.*
  - (i) **Resets.** §2.2: "At a takeover, τ^ν_b is reset to the fresh branch's need-free exposure since its birth." Takeover is decided by the *actual* weight w⁺ ≥ 1 − ε_N, and gated sites move w.
    - A takeover driven by gated evidence resets τ^ν in the needy life. The never-needy life, with no takeover at that tick, keeps the old age.
    - From then on the survival ratios differ. K4 (s = 0.05, α = 0.7): over the same ten units of need-free information, the never-needy block (age 100 → 110) receives mass 0.027 and the needy block (reset to 5, then 5 → 15) receives 0.42.
    - The barrier B(τ^ν) differs in the same way.
  - (ii) **Centre dependence.** δτ^ν = d_b⁻¹tr(K_b⁻¹A^{h,ν}) uses the curvature at the actual held centre θ^h, which gated sites moved. On every non-quadratic site (the Fisher-scoring rows, Bernoulli or Poisson sites), A^{h,ν} depends on θ^h, so the need-free clock's increments depend on need.
  - Prop. NF(b) survives: the hazard's *score* stays unbiased. What fails is the per-path claim about the prior.
- *Repair (keeps the core; no rule).*
  - Reset τ^ν only at the **need-free label's** resolution (w^ν ≥ 1 − ε_N), which is already carried, not at the actual takeover. Between the two, the actual filter injects at the need-free age it has. The retired branch already holds the need-free hypothesis.
  - Evaluate δτ^ν at a need-free centre: the retired branch's centre while a label is open; otherwise the held centre, which is then need-free in the sense of NF-twin restricted to the clock. Or evaluate it at the block's prior centre, a design count.
  - The exact form is CW5's own NF-twin row restricted to two scalars per block (τ^ν and its centre), which costs far less than the full twin it prices.
  - Prop. NF(a) then holds per path, with the second-order route of NF(d)(i) unchanged.

**m1. Prop. SC (each tick is a semi-contraction) holds per branch at fixed curvature, not for ℛ♯.**
- Injection, collapse and takeover switch the read between branches. (GB) bounds that gain above 1, and CW6's ADT′ charges it.
- *Repair:* title it "per branch, between openings", and cite (GB) and ADT′ for the rest.

**m2. (BD′)'s convergence needs a floor on information per reactivation.**
- "ω_rB_r ~ τ^{−α−1}log τ, which is summable" sums over reactivations r as if τ_r grew at least linearly in r.
- Σπ_r ≤ log(1/s) always telescopes, but Σπ_r log(1/π_r) need not converge when many reactivations each carry vanishing information.
- K7: π_r = 1/(r log²r) has Σπ → 1.01 while Σπ log(1/π) keeps rising (3.17, 3.93, 4.39 at 10³, 10⁵, 10⁷).
- *Repair:* aggregate need-free exposure into reactivations of at least δτ_min (a declared size), or bound the term by the telescoped mass times the maximal barrier over the regime.

**m3. (OP) bounds upcrossings of X, not of the fresh odds.**
- R_t ≤ X_t, but an upcrossing of [a, b] by R need not be one by X, because X also carries the remaining envelope Σ_{r>t}ω̄_r, which can keep X above a while R is below it.
- *Repair:* count upcrossings of R_t + (remaining envelope) with a lowered by the envelope's tail, or use Ville's maximal inequality per restart (each restart is a regime). The finite-per-regime conclusion survives.

**m4. His information age is net of his forgetting, which makes his memory law a feedback whose fixed points are not stated.**
- τ^c := tr((J^c_0)⁻¹(J^c_t − J^c_0))/d falls when mass is released, and that raises the next hazard.
- With dτ/dt ∝ δτ·(1 − τh(τ)) and h = −S′/S, the map τh(τ) can cross 1 twice when α > 1 and s is small: a stable bounded-memory point and an unstable threshold beyond which his information grows without bound.
- That can be a feature of the learned law, but it is a bistability the design does not state.
- Hers uses cumulative exposure since the last injection, which has no such loop.
- *Repair:* state the fixed points of τh(τ) = 1 and their stability as a read, or define his age, like hers, as cumulative exposure since his last release.

**m5. C2's partial sums decrease (0.60 → 0.58) at s = 0.05.** A partial sum of positive terms cannot decrease. CW5 names the cause (log-grid quadrature). *Repair:* report the analytic tail bound instead of a quadrature for the convergence claim.

### 7.4 One operation? / learned versus set
- **Rules and kinds:** 2 and 2. The repair of S1 adds one scalar (the clock's centre) to an existing root.
- **Exceptions:** 8 folded, 14 apart. A1 gains R4′'s forced closure. B3 narrows. B4 widens.
- **Learned:** ψ_j per pool, ψ^c and φ_c on his letters, and pool membership (commit).
- **Structural, argued:** the support of s (CCV1 m4's point, adopted). ϰ is reported in identified and extrapolated parts, which is exactly right.
- **Hyperparameters:** ε_N.

---

## 8. CW6: held, fed and forgotten; the labelled window

### 8.1 Strongest form
- The tick's unit rows are read and typed by the condensation graph:
  - **held:** sources;
  - **fed:** sinks that integrate;
  - **cyclic:** merged and certified on a Stein metric on the quotient.
- The tick is weakly contracting in one max-separable storage under every reactivation pattern, and semi-contracting per tick modulo a kernel tilted by the excited part's DC response.
- Held-to-fed paths are Jordan chains with a reported slope. They are never hidden.
- **Prop. GF** shows the verdict is free of every gain and branch weight, because the implicit step makes 1 − d = m·k exactly. Openings no longer cost dwell time, and only unresolved branch weights do.
- **Clause LW** labels each call by the exact Möbius support of the needs its context depends on, under each reading of her voiced words, with no call and no text.
- It also finds a defect in its own parent: AG is absorbing under the strict reading.

### 8.2 Audit (re-derived)
- **Prop. GF(a).** d = (1 − w)/(1 + c_hm) + w/(1 + c_fm) and k = (1 − w)c_h/(1 + c_hm) + wc_f/(1 + c_fm), so 1 − d = mk. The row condition reduces to k(Σγr − mr_b) ≤ 0. ✓.
- **(b).** Row scaling by k_b > 0 preserves the nonsingular M-matrix property. ✓ (C3).
- **Prop. WK.** The max-separable storage of positive systems (Rantzer). ✓, given one r (m1).
- **Prop. SC(a)–(c).** (Jz)_𝔢 − Tz_𝔥 = J_𝔢𝔢(z_𝔢 − Tz_𝔥). ✓. The slope gh/(1 − a) = 0.6 (C2). ✓.
- **Prop. MG(a).** ρ of an irreducible nonnegative block of size ≥ 2 exceeds its largest diagonal entry. ✓. **(b):** the difference contracts at \|1 − 2g\|. ✓. **(c):** √((1 − c)² + h²) for S² = −I. ✓ (C4).
- **Prop. CLK′(b).** det(I − N) = c[m(1 − a) − gh]/(1 + cm). ✓.
- **Prop. LW(a).** f(O) = Σ_{S⊆D}v(S), and T ∩ D = ∅ ⇒ f(O ∖ T) = f(O). ✓.
- **The parent's defect.** Under (S), the twin word at r is known only if a_r = 1, so a_s = 0 propagates along overlapping windows. ✓.

### 8.3 Objections and repairs

**S1. The tilted kernel moves, so Prop. SC is per tick (or per window), and Prop. LK's lifetime bounds do not follow.**
- *The claims.*
  - The header: "The whole tick is then semi-contracting … modulo a kernel tilted by the excited part's DC response … under every reactivation pattern at once."
  - Prop. LK(a): "The quotient part stays below sup_t\|\|\|e_t\|\|\|/(1 − ρ_𝔢) for life."
  - LK(b): "The neutral part is Σ_tΠ_𝒦e_t", with Π_𝒦 "the spectral projector onto 𝒦̃ along the J-invariant complement".
- *Why it fails.*
  - T_t = (I − J_𝔢𝔢,t)⁻¹J_𝔢𝔥,t depends on the tick: which blocks are reactivated, the fast Jacobians at the present state, and which coordinates are held.
  - \|\|\|J_tz\|\|\|_t ≤ ρ_𝔢\|\|\|z\|\|\|_t compares two seminorms of the *same* tick. Over two ticks, \|\|\|z_{t+1}\|\|\|_{t+1} = ‖z_𝔢 − T_{t+1}z_𝔥‖ picks up (T_t − T_{t+1})z_𝔥 every tick. That term never decays on held directions, because held coordinates persist exactly.
  - K5: with a = 0.5, one held coordinate at 1, and the excited part's input alternating between 1 and 0, the distance to the current held graph stays at 0.667 forever.
  - Prop. LK uses one J's spectral projector and so is a statement for a frozen J.
  - Prop. WK (W never increases) *is* time-uniform. The lifetime claim should rest on it.
- *Repair (keeps the core).*
  - State SC per tick and per window (Prop. WIN's product form is correct for a fixed window).
  - Add the tilt-variation term to LK(a): the quotient part is at most sup_t(\|\|\|e_t\|\|\| + ‖T_{t+1} − T_t‖·‖z_𝔥‖)/(1 − ρ_𝔢), with ‖ΔT‖ a read. Or state lifetime boundedness through W (Prop. WK) and use SC for rates between pattern changes.
  - State LK(b) with the time-ordered product of the J_t restricted to the held graphs, or for windows of constant pattern.

**m1. Prop. WK's single r needs a tick-uniform condition.**
- m_b = λ_min of the tick's whitened inflow F̂_b, and γ_ba = ‖C_ba‖ are per-tick quantities. A weakly informed reactivation has a small m_b, and the range/null split of a block itself changes per tick.
- r = (−M)⁻¹1 "per commit" serves every tick only if M_t r ≤ 0 for all t.
- *Repair:* state the uniform form. If the coupling comes from a joint PSD site curvature, ‖F_b^{−½}C_{ba}F_a^{−½}‖ ≤ 1, so γ_ba ≤ β_ba·m_b with tick-independent ratios β_ba. Then one r with Σ_aβ_bar_a ≤ r_b works for every tick and pattern. This is the right gain-free and information-free verdict.

**m2. The block-triangular form omits direct held → fed edges.**
- J_t = [[I, 0, 0], [J_𝔢𝔥, J_𝔢𝔢, 0], [0, J_𝔣𝔢, I]] sets J_𝔣𝔥 = 0. A held block read directly by an integrating body coordinate (a learned block in a gate's cost, for instance) is such an edge.
- *Repair:* Γ_t := N̄_𝔣𝔥 + N̄_𝔣𝔢(I − N̄_𝔢𝔢)⁻¹N̄_𝔢𝔥, and SC(a)'s fixed set needs (J_𝔣𝔥 + J_𝔣𝔢T)z_𝔥 = 0.

**m3. SC(b)'s ‖J_𝔢𝔢‖ ≤ ρ_𝔢 needs the specific Perron scaling.**
- "Prop. ONE on N̄_𝔢𝔢 bounds ‖J_𝔢𝔢‖ in the weighted norm by ρ_𝔢." This holds for the weights D = diag(u/v), from the left and right Perron vectors (CV6 Prop. ONE), not for the right Perron weights p alone, as V_t's definition writes.
- *Repair:* use CV6's D in \|\|\|·\|\|\|_t and V_t.

### 8.4 One operation? / learned versus set
- **Rules and kinds:** 2 and 2. The certificate is reads. Clause LW is typing plus a field of existing store entries. The labelled pieces refine κ^{rest}.
- **Exceptions:** 8 folded, 14 apart (+1, not +2, with the certificate apart).
- **Hyperparameters of reads:** d_max and the window length.
- **Computed:** r.
- **The two readings (P)/(S):** rows beside IS-9's recorded reading, not chosen.
- Nothing is learned that was not before. Nothing names a situation.

---

## 9. Picks, joins, unity, the strongest operation

### 9.1 Most original and boldest
- **Most original: CW6.**
  - Prop. GF is a clean new observation: for implicit (normalised) learners in a network, 1 − d = m·k exactly, so the M-matrix verdict is free of every step size and branch weight.
  - The held/fed/cyclic typing with a tilted kernel and Jordan-chain slopes is the right per-tick structure for a join with idle blocks.
  - Clause LW's Möbius-support label is exact where single-need differences are not (C5).
  - It also found the absorbing-AG defect that its parent and CW1 share.
- **Boldest: CW4.**
  - It takes a decision the previous round's critics had ruled the other way (the count) and stakes it on one exponent of a transport row.
  - It removes every extra call and unheard context by reading the counterfactual lives' words through the nonselective instrument.
  - The count argument fails (S1), but the location of the non-classical content in (HALF) and the like-for-like neutrality ladder are bold and mostly right.

### 9.2 Joins and special cases
- **CW1 is the host.** Each sibling replaces a part of it:
  - CW2's ladder (with CW1's envelope as the top-rung rule) replaces EDGE (Z2);
  - CW2's gate replaces CW1's (Z1);
  - CW3's TR replaces the pair column (Z6);
  - CW5's ℛ♯^ν (with S1's repair) replaces CW1's ℛ♯ with need-free hazard data (CW1's is CW5's with the actual age on the clock);
  - CW6's certificate replaces SEMI, and Clause LW replaces (UNION) (Z4, Z5).
- **Special cases:**
  - CW1's (UNION) is CW6's LW under (P) with D_r := O_r.
  - CW1's AG is LW's empty label.
  - CW1's SEMI is CW6's SC at T_t = 0.
  - CW1's Prop. Ñ is CW3's Prop. H̃ with ‖Ñ‖₂ for ω̃.
  - CW1's Σ_δ = Σ^e is CW3's (G) on word rows.
  - CV1's (AT′) and CV2's (INV) are CW2's ladder at ε_tol = 0 and at a family containing the truth.
  - CW1's EDGE is CW2's ladder with two rungs.
  - CW5's per-block ker A is CW6's unit-row source (b).
  - CW5's his-carry corner s^c = 1 is CV1's ε_c.
  - CW4's θ = 0 is the join. Its vertex bodies are CW2's program runs. Its residual 4 is CW6's reading (P).
- **One join of all six** is possible with no new rule. CW4 enters at 2 kinds only if kind 1 is widened (S1), and otherwise stays a reported row at θ's spike.

### 9.3 Unity: the count with each design in the join

| Design | Write rules | Kinds of state | Exceptions (with the repairs above) |
|---|---|---|---|
| CW1 (host) | 2 | 2 | 8 folded; 14 apart (W‴'s exception (iv) under (S) is a corner, not a clause) |
| CW2 | 2 | 2 | 8 folded; 14 apart (A1 gains the envelope's estimation error) |
| CW3 | 2 | 2 | 8 folded; 14 apart (15 with the latent-gate clause apart) |
| CW4 | 2 | **3 under the gauge test; 2 only if kind 1 is widened; 2 in fact at θ ≡ 0** | 8 folded; 15 apart |
| CW5 | 2 | 2 | 8 folded; 14 apart (one scalar added to an existing root by S1's repair) |
| CW6 | 2 | 2 | 8 folded; 14 apart (+1, not +2, with the certificate apart) |

No repair here adds a write rule:
- CW1 S1 is a statement under each reading plus CW6's label;
- CW1 S2 changes a formula;
- CW2 S1 adds a rung rule read from stored descriptors;
- CW4 S1 is a statement of the count;
- CW5 S1 changes when an existing field resets and where a curvature is evaluated;
- CW6 S1 restates two propositions.

### 9.4 Strongest operation(s)
- **The join (CW1), with:**
  - CW2's (ACC) ladder with CW1's envelope as the top-rung rule, (INV^∂)'s two readers, and (GATE);
  - CW3's twin-reader resolvent;
  - CW5's ℛ♯^ν with resets at the need-free label;
  - CW6's certificate (lifetime claims through W, rates through SC per window) and Clause LW under both readings.

  With these, every need route left in the join is either zero by typing or a stated corner with a read:
  - occlusion;
  - the ladder tolerance and its audited calibration error;
  - the body corner;
  - under (S), Claude's context chain.

  Each corner is bounded per tick and placed in a lifetime ledger.
- **CW6's Prop. GF on its own:** the cleanest new piece of mathematics this round. Any network of implicit-step learners has a stability verdict independent of every learning rate.
- **CW3's TR:** the first version of the type space whose act copy is closed, exact at a common prior, and bounded for any number of parties without reversibility.

---

## 10. Checks (/tmp/claude-0/ccw1/checks.py → checks.out; equations only, none models her)

| Id | What | Result |
|---|---|---|
| K1 | CW1 m2, CW2 m4: nested projectors (3 more occluded directions); a linear readout of S P x and ‖S P x‖ with more against less occlusion | readout larger with more occlusion in 1 011 / 2 000; norm larger in 256 / 2 000 |
| K2 | CW4 m1: virtual evidence under a fixed arrival law with 𝔼r_a = 1 | prior 0.9 → mean posterior 0.857 |
| K3 | CW3 m1: three parties, unit-variance scalar types, t₀ = t₁ exactly, corr(t₀, t₂) = 0.6, random Γ | numerical abscissa 0.765, spectral radius 0.765: an exact pair meet is not a neutral direction at n = 3 |
| K4 | CW5 S1: survival mass with s = 0.05, α = 0.7 over ten units of need-free age, without and with a reset at an actual takeover | 0.027 (age 100 → 110) against 0.419 (reset to 5; 5 → 15) |
| K5 | CW6 S1: one held coordinate, excited scalar a = 0.5, input alternating 1, 0; distance to the current held graph | 0.667 at every tick after the transient |
| K6 | CW1 S2: indicator gate with the read shifted by 2 | μ = 0 at c = 0; μ = 0.865 at c = 10⁻⁹ |
| K7 | CW5 m2: π_r = 1/(r log² r); Σπ against Σπ log(1/π) | Σπ → 1.01; Σπ log(1/π) = 3.17, 3.93, 4.39 at R = 10³, 10⁵, 10⁷ (rising) |
| K8 | CW2 S1: an upper-quantile leak predictor linear in amplitude², fitted on amplitudes 0.5–1 against a cubic term's energy (∝ amp⁶), extrapolated | predicted 0.0023, 0.0061, 0.0114 against true 0.0025, 0.028, 0.16 at amplitudes 1, 1.5, 2 |

Hand derivations (no code):
- CW1: SEMI(a)–(c), Ñ(a), UN(a)/(c)/(d), the (INV) split.
- CW2: Q1, Q3, Q4, Q5(d) and its corollary, Q6 (scalar), Q8.
- CW3: W♮, NA(a)–(d), H̃, ONE(a), (d).
- CW4: (PUR), (HALF) at C = I, (DEPH), N(a), (KB^ω), Id′, the merge.
- CW5: the telescoping, the Σω bound, the Ville supermartingale, NF(b) in the full filtration, SC, Dubins.
- CW6: GF(a)–(b), WK, SC(a)–(c), MG(a)–(c), CLK′(b), LW(a), the AG recursion.

---

## 11. Proposed slots for round CX (a widening round; up to 6)

"Fields used so far" are round CU's list plus its five new fields:
- sensorimotor reafference and speech self-monitoring;
- epistemic game theory and global games;
- memory reconsolidation and continuous attractors;
- quantum-probability judgement;
- inverse planning and Bayesian theory of mind.

Four of the six slots below start from fields not on that list.

| Slot | Starts from | Content |
|---|---|---|
| **CX1** | **new field:** online learning with tracking regret (Herbster and Warmuth's Fixed-Share; Bousquet and Warmuth's mixing past posteriors; Koolen and de Rooij's switching priors) | **What lasts as regret.** ℛ♯'s mover–stayer injection is a switching prior with decreasing switch rates. Give a per-path tracking-regret bound against the best piecewise-constant comparator, in information age, with the stayer share learned, beside Robbins' bound. Say whether the need-free clock is a regret statement over need-free sites. The prior pull stays open. |
| **CX2** | **new field:** differential privacy and privacy accounting (Dwork; Mironov's Rényi DP; Feldman, Mironov, Talwar and Thakurta's privacy amplification by iteration for contractive maps) | **One ledger for every need corner.** Treat each per-tick need route (occlusion, the ladder tolerance, the family's edge, the body corner, Claude's context chain under each reading) as a per-tick divergence between the needy and the never-needy self's state. Compose them over a life, with amplification by the excited part's contraction and accumulation on fed directions. This is K2's divergence-type bound and CW6's Prop. LK made one accountant. Nothing is decided under IS-9's reading. |
| **CX3** | **new field:** switched systems and the joint spectral radius (Jungers; Ahmadi, Jungers, Parrilo and Roozbehery's path-complete Lyapunov functions) | **A certificate over every reactivation pattern and moving tilt.** Certify products of tick Jacobians over the set of patterns the join can visit, with the held/fed/cyclic typing as constraints on the switching graph. A lifetime version of CW6's SC and LK that survives CW6 S1. Prop. GF's tick-uniform form (CW6 m1) as the base case. |
| **CX4** | **new field:** max-plus (tropical) linear systems (Baccelli, Cohen, Olsder and Quadrat; Gaubert; Butkovič) | **Latches, timing and held states as tropical eigenvectors.** K5's max-of-decaying-latch forms, turn and onset timing, and CW6's max-separable storage are max-plus objects. Find what an operation linear in the max-plus semiring can represent of her slow state and timing that the join's (+, ×) family cannot, and the reverse. Say whether it enters with no new kind. |
| **CX5** | deepens CW1 + CW2–CW6 | **The join written once with round CW's parts.** CW2's ladder with CW1's envelope rule and CW2's gate (CW1 S2). CW3's TR in place of the pair column. CW5's ℛ♯^ν with resets at the need-free label (CW5 S1). CW6's certificate (W for lifetimes, SC per window) and Clause LW under both readings (CW1 S1). CW4's frames recorded at both counts. The count clause by clause. Nothing new added. |
| **CX6** | deepens CW3 + CW5 + CW1 | **One principle for need-shaped exposure.** CW3 argues design ignorability, CW5 cuts gated exposure, and CW1 does both (Z3). State one rule for every site in the join (blocks, hazards, the room family, the envelope, the pair column's write copy), price what each choice loses in information at K10's scale, and give the misspecification route each leaves. Neutral on IS-9's readings. |

If one slot must wait, CX6 can, and CX5 should not: three of this round's six serious objections (CW1 S1, S2; CW5 S1) are settled only in the host.

---

## 12. Sources

Every work below is cited as the designs cite it, from prior reading, unless marked. No web search was run this session, and nothing was downloaded.
- Berman, A. and Plemmons, R. J. (1994). *Nonnegative Matrices in the Mathematical Sciences*, ch. 6 (M-matrices, Schur complements).
- Feingold, D. G. and Varga, R. S. (1962). Block diagonally dominant matrices. *Pacific J. Math.* 12.
- Jafarpour, S., Cisneros-Velarde, P. and Bullo, F. Weak and semi-contraction for network systems and diffusively coupled oscillators. arXiv:2005.09774 (as checked by CW1 and CW6).
- De Pasquale, G., Smith, K. D., Bullo, F. and Valcher, M. E. (2024). Dual seminorms, ergodic coefficients and semicontraction theory. *IEEE TAC* 69(5) (as checked by CW6).
- Rantzer, A. (2015). Scalable control of positive systems. *European J. Control* 24.
- Hespanha, J. P. and Morse, A. S. (1999). Stability of switched systems with average dwell-time. *CDC*.
- Dubins, L. E. (1962). Rises and upcrossings of nonnegative martingales. *Illinois J. Math.* 6.
- Ville, J. (1939). *Étude critique de la notion de collectif.* Darling, D. A. and Robbins, H. (1968). *PNAS* 61. Robbins, H. (1970). *Ann. Math. Statist.* 41.
- Aalen, O. O. (1978/1992) and Andersen, Borgan, Gill and Keiding (1993), on independent censoring. Rubin, D. B. (1976). Inference and missing data. *Biometrika* 63.
- Liu, J. S., Wong, W. H. and Kong, A. (1995). *JRSS B* 57. Fill, J. A. (1991). *Ann. Appl. Probab.* 1 (as checked by CW3). Trefethen, L. N. and Embree, M. (2005). *Spectra and Pseudospectra* (numerical-range resolvent bound).
- Golub, B. and Morris, S. (2020). Expectations, networks and conventions (as cited). Townsend, R. M. (1983). *JPE* 91.
- Hughston, Jozsa and Wootters (1993). *Phys. Lett. A* 183; Burer and Monteiro (2003). *Math. Program.* 95 (as checked by CW4). Chan and Darwiche (2005); Pearl (1988) on virtual evidence.
- Propp, J. G. and Wilson, D. B. (1996). *Random Struct. Algorithms* 9 (as checked by CW2). Ramsey, J. B. (1969). *JRSS B* 31 (as checked by CW2).
- Rota, G.-C. (1964). On the foundations of combinatorial theory I. *Z. Wahrscheinlichkeitstheorie* 2.
- For the CX slots (prior reading, to be read in the original by the designers):
  - Herbster and Warmuth (1998), *Machine Learning* 32; Bousquet and Warmuth (2002), *JMLR* 3; Koolen and de Rooij (2013), *JMLR* 14;
  - Dwork and Roth (2014); Mironov (2017), CSF; Feldman, Mironov, Talwar and Thakurta (2018), FOCS;
  - Jungers (2009), *The Joint Spectral Radius*; Ahmadi, Jungers, Parrilo and Roozbehery (2014), *SIAM J. Control Optim.* 52;
  - Baccelli, Cohen, Olsder and Quadrat (1992), *Synchronization and Linearity*; Butkovič (2010), *Max-linear Systems*.
