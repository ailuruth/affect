# Critic CCDE1, round DE: mathematics and internal consistency

Critic CCDE1, round DE (a deepening round; full pace), 2026-12-14. My angle (00-brief.md, Critique) is mathematics and internal consistency: shapes, well-definedness, claimed derivations and special cases re-derived, stability, and what is learned versus set. I review all six designs.

| Design | Serious | Minor | Fatal |
|---|---|---|---|
| DE1 the join in normal form | 2 | 5 | no |
| DE2 the body network over a life | 1 | 5 | no |
| DE3 tempo, preference and circulation of the held act | 2 | 4 | no |
| DE4 certified presence for a held act without bias | 1 | 5 | no |
| DE5 need odds with the full posterior | 2 | 4 | no |
| DE6 the read and the act on a growing electorate | 1 | 4 | no |

**Picks.**
- **Most original: DE6.** It selects the aggregation rule by requiring that the act be unchanged when her own learner refines a need (GROW). The same requirement then forces three things: children copy the parent's gate, they split its cost unit, and the read is min. Theorem ACT finds the same split for candidate acts: the tilt is a level that is copied, and the habit is a measure that is split. Function-preserving widening (Net2Net) and refinings of frames (Shafer) are precedents for the move. Using it to *select* a rule, on both sides of the act, is new in the record. I re-derived GROW, ACT, RATE, TRUNC's noise-gain coefficients and BORN.
- **Boldest: DE2.** Lemma EXCH (correct; re-derived below) shows that an "open" deficiency-zero body, with every species exchanged, is first order. That collapses DD2's three tiers into a linear tier and a nonlinear tier. For the nonlinear tier it drops quadratic metrics altogether, in favour of a graph-built weighted ℓ1 norm made strict by a vertex check over the declared rate box. That norm is valid for every command, inflow and learned rate, and so across the provenance split. AREA is exact and nonlinear.

**Read (binding).** Round DE's 00-brief.md; problem-core-operation.md; report.md (the summary after round DD, and Report 106); critic-CCDD1.md (summary table, §0, joins, DE slots); all six designs in full.

**No validation was run.** Short equation checks are in /tmp/claude-0/ccde1/ (k2.py; eq.py with output eq.out):
- K2: DE5's crossover from DD4's K2 histories, recomputed independently;
- E2: DE5's filing weight against the conditional weight;
- E3: DE1's thinning acceptance with its stated clock;
- E4: DE4's LAST lower bound at a thinning reject;
- E5: DE3's residual gate with a second open need;
- E6: DE2's HOLD′ projection in a weighted ℓ1 norm.

Each check evaluates a formula on fixed numbers. None models her, another party or a situation. No web search was run, and nothing was downloaded.

---

## 0. What the round settles, and what it newly breaks

**Settled (re-derived, holds).**
- **The tempo law is now agreed three ways** (DE1 TEMPO, DE3 TEMPO, DE6 RATE).
  - Cycle products are the habit's.
  - With a reversible habit, the stationary flux is ≤ E_{p_act}[r_hab] ≤ max r_hab. I re-derived it from e^{−Φ(u)−Φ(u′)} ≤ ½(e^{−2Φ(u)} + e^{−2Φ(u′)}), with DE3's κ̄-symmetric extension.
  - With two occupants, need moves the alternation rate between 0 and √(λ₁₂λ₂₁), never above it. At d = ½ln(λ₂₁/λ₁₂) the rate 2P/(λ₁₂e^d + λ₂₁e^{−d}) peaks at √P. DE1 TEMPO(iv) is correct.
  - The least-potential occupant never leaves faster than its habit.
- **The per-tick law.** π^hab·e^{−Φ}·Z(u) is exact by detailed balance (DE1, DE3, DE6). DE3's per-tick ceiling E_p[r_hab/(1 − Δt·r_hab)] follows from e^{−Φ(u)}/Z(u) ≤ 1/P(u,u). It blows up as 1/Δt for an occupant-free habit. DE6's RATE limit Z(u) = e^{−Φ(u)} + O(Δt) gives HOLD.
- **The thinning certificate** (DE1 BAND, DE4 THIN). The band [a_Ve^{−β}, a_Ve^{β}) holds. P(Cert | V accepts) = e^{−β}. The hazard Σλ_V·2 sinh β is independent of λ̄. COAL's bound Σ_{u′}min_{u∈Ω}λ_V(u→u′)e^{−β} is correct, since every variant accepts when U lies below the smallest lower edge.
- **The filing weight** (DE1 IPW, DE4 UNBIASED). π_V(w) = 1/(p_w + e^{β}(1 − p_w)) and Σ_o P_V(o)π_V(o)ϖ(o) = 1.
- **EXCH** (DE2). δ = (1 + n + k) − (1 + ℓ′) − n = k − ℓ′, and k − k₀ ≥ 2ℓ′ gives k − ℓ′ ≥ k₀ + ℓ′. **SW-L:** a compartmental column sum is −δ_j, so μ₁ = −δ_min. **SW-N(a):** with single-species reactants, off-diagonals are ≥ 0, so μ_{1,w} = max_j (1/w_j)Σ_r d_r wᵀγ_r. **SW-N(c):** μ is convex and J is linear in D, so a vertex check suffices.
- **AREA** (DE2) is exact: subtract d ln b/dt = k₁(a − c\*) between two compartments. **SHAPE:** the peak is ρ·area·q^{q/(1−q)}, and ρ < 2δ_b. DE1's EXPO is AREA at first order.
- **HOLD′'s invariance floor** (DE2): on T = c\*, Ṫ = ē − δ_a a − δ_b b. DE1's M₀-metric projection is (deficit)·x̂/(x̂_a + x̂_b).
- **GROW, ACT, RATE, TRUNC, BORN** (DE6).
  - TRUNC: the coefficient of q̂(U) in an extrapolated set of size m is (−1)^{r−u}C(m−u−1, r−u). L(3,1) = 5 and L(5,2) = 31 by hand.
  - BORN: V(ω) is concave as a minimum of affine functions, so V(ω) − 2V(ω/2) + V(0) ≤ 0.
- **DE5's numbers reproduce exactly** (check K2). These are DD4's K2 histories (one wall clock, 12 rungs τ = 2^ℓ, β = 0.5, birth not in the likelihood):

  | Posterior | Crossover R\* | Massed intensity at R = 1024 |
  |---|---|---|
  | class posterior frozen at last use | 5.025 | |
  | class posterior with the silence compensator | 4.938 | |
  | one-component Gamma (a = 1/12, b = 2, mean-field split) | 9.102 | 8.31·10⁻⁵ |

  TEL's telescoping, CONJ, VERT's point-mass limit (+βσh(t) as the unpaid compensator) and MON⁺ for the self part all hold.

**Newly broken, or newly visible.**
1. **A per-command contraction rate cannot carry a copy's gap when copy and lived body run different commands or different constants.** That is exactly the join's regime at strict cells. DE2 proves the point and repairs it with SW-L and SW-N. DE1's R2/DWELL ignores it (DE1 S1).
2. **The dominating clock must cover λ_act(u→u′) per target, not in total.** DE1's λ̄ = r̄e^{β_∅}, with q the habit's stationary law, gives acceptance a = 2 in a two-occupant example (E3). DE4's λ̄q(u′) = sup_u λ_hab(u→u′)·e^B/(1 − η) is the correct form. Its price is a candidate rate that is exponential in the total width B.
3. **The inverse weight must be the conditional share given the outcome, never the unconditional SHARE.** With the unconditional share, filed frequencies at p = (0.7, 0.3), β = 1 become (0.772, 0.228): the decisive-moment bias, restored (E2; DE5 S1).
4. **Unbiasedness through predictable selection holds only for correctly specified models.** Censoring at uncertified pasts moves the state mix toward decisive histories (DE4 S1).
5. **Edge costs move conductance.** DE3's κ̄^s lengthens or shortens both bouts. DE6 RATE(i), "never lengthens both", holds only at κ̄ = 0 (§7).
6. **The growing electorate has no place yet in the typed body.** DE6 refines need coordinates by learning. DE1 and DE2 declare need blocks as θ_decl network structure (C2) (DE6 S1).

---

## 1. DE1: the join in normal form

**Strongest form.** One ordered objective: the prequential code length of her lived record first, the KL-control cost of acting second. HOLD, the view and the values are each an argmin or fixpoint of the second (I checked that HOLD minimises 𝒞's KL_rate form). Every tick and commit sub-step is tagged [E], [C], [K], [D] or [A], and no module is found. MET′ is stated norm-first, with three admissible forms: clamp, M₀-projection, and an ℓ∞-only floor. Copies keep pace over a life by a dwell bound that DD5's held act supplies. BAND and IPW put certified presence on the held act without the decisive-moment bias. DD4's odds gain silence, importance and rehearsal. DD3's read becomes a projective family. The ledger answers all 27 serious objections of round DD (10 + 11 + 6, checked row by row) and keeps the count at 2/2.

### S1 (serious). R2/DWELL does not bound a copy's gap in the join's regime, and its clock is ill-defined

- **(a) Hypothesis.** Within a hold, FLUX's ρ_u is the linear rate of *one* compartment toward x̄(u) in M_u = diag(1/x̄(u)). A copy's gap contracts at ρ_u only if both compartments run the same vector field: the same command, the same θ, and states near x̄(u). DWELL counts switches of the *lived* command. But a copy holds its own occupant (it splits from her at r_split), and at 𝔟 ∈ {present, strict} it runs θ_decl + θ_pop (DE1's own §2.1). So on most of a life the pair is under two different fields, and "within a hold the gap decays at ρ_u" has no content. The region {ρ̂(x) ≥ ρ_min} is also not shown to be forward invariant under switching. Each command's Horn–Jackson sublevel set is invariant under its own command only.
- **(b) The clock.** λ̄ := r̄·e^{β_∅} with q(u′) the habit's stationary law does not dominate λ_act(u→u′)/q(u′). E3: λ₁₂ = λ₂₁ = 1, q = (½, ½), no tilt, gives a = 2. The correct clock (DE4) is λ̄q(u′) ≥ sup_u λ_hab(u→u′)·e^{B}. Then DWELL's mean condition ρ_min > λ̄(κ − 1) carries a factor e^{B}/min_u q(u). B grows with the number of pieces, so the condition becomes vacuous exactly as the need set grows (§6 of DE1 makes it grow).
- **What does check.** The telescoping that makes κ = max_u cond(M_u, M₀)^{1/2} the right per-switch factor (the bound is κ^{N+1}), and E[κ^N] = e^{λ̄t(κ−1)}. The a.s. form with the realised flux f̄ ≤ E_p r_hab is the better statement.
- **Repair.**
  - Replace R1/R2 by DE2's SW-L (first-order body: ℓ1 at δ_min) and SW-N (weighted ℓ1 by graph and vertex box). Both are valid across commands *and* across the provenance split. DE1's R1 hypothesis "every species has turnover ≥ δ_min" is, by EXCH, SW-L itself.
  - Keep DWELL only as DE2's SW-F: a read on co-held bouts, with switch cost √max_i x̄_i(u)/x̄_i(u′), in its a.s. form.
  - Take λ̄ and q from DE4's THIN-G, and state its cost.
  - "Holding the act lets the body's copies contract" survives in a narrower true form: a held act makes co-held bouts long (ι_u = 0 on them). R3's per-tick contrast stands only for an occupant-free habit.

### S2 (serious). ORDER is a restatement, not a derivation, and the lexicographic order does not by itself close the route it names

- **(a) The family is too small.** ORDER compares only the scalarisations ℒ + ε·Σ𝒞 at a point ϑ. A bilevel program with a stop-gradient on ϑ inside 𝒞, a constraint form, or any f(ℒ, 𝒞) that reads 𝒞 only on ties all pass IS-9. ORDER (c)'s "only member" therefore reads as "IS-9 says learning may not read 𝒞". That is K-ONE restated.
- **(b) Uniqueness is claimed in the wrong space.** (b) uses uniqueness of the generalised-Bayes law (strictly convex in q), but the comparison (a) is over ϑ. The state actually carried is "conjugate or assumed-density" (an ADF or VI fixpoint, which need not be unique), and the commit's Bayes-factor structure choice is an argmax that can tie.
- **(c) The data route stays open.** Under the lexicographic order, ℒ_rec still learns a closed need's past through the record. Lived jumps were drawn under past Φ, and the habit's gradient part absorbs it. DE1 §3.1 and DE3 IDENT(c) both say so. What closes it is K-ROLE (fit the gradient on twin sites), not the order.
- (a) also states that ∇_ϑ𝒞_s is proportional to the gates. With the line's convention Φ ≡ 0 at μ ≡ 0 this holds for the Φ term, but the KL_rate term's ϑ-gradient through λ_hab does not vanish with the gates.
- **Repair.**
  - State ORDER as a typing: [E] learners are functionals of the record only. Add the two further constraints that close the data route (the habit's gradient fitted on twin sites; K-N4) as [K] rows.
  - Fix a declared, need-free tie-break for the approximate posterior and for the structure argmax.
  - Keep "active inference's single free energy is ε = 1" as the useful contrast.

### Minor
- **m1.** §2.4(i) calls DD1's per-tick 1 − J_P "O(1) per tick". It is O(ω), since J_P → 1 as the two laws coincide. DE3 CLOCK(e) has it right: per tick, thinning splits at O(Δt); over a life, the disagreement is of the same order in ω as Gumbel coupling, with constant r/m̲. Restate the gain as DE3 does.
- **m2.** IPW (c): "version V learns from the life its own reading would have chosen" holds per step at lived states, not for V's trajectory law. Uncertified steps and their aftermath follow her lived path. Say "V's per-step law at the lived states", as DE4 §4.1 does.
- **m3.** K-INFO fixes one cost unit α. DE6's GROW needs per-coordinate structural units ω that split at refinement. Add ω to K-INFO, typed structural.
- **m4.** MET′ (M3)'s side condition "only if ℓ_a ≤ ℓ_b" is not derived. In ℓ∞ the floor is 1-Lipschitz for any positive ℓ only after b is scaled by ℓ_b/ℓ_a. State the scaled form.
- **m5.** TEMPO (iii)'s cap E_p[r_hab] reads p = p_act, which moves with need. Only max_u r_hab is need-free. DE3 states both, and DE1 should too.

---

## 2. DE2: the body network over a life

**Strongest form.** EXCH: a deficiency-zero network in which every species is exchanged is first order. So "open DZ body" means the linear tier, and a nonlinear body must leave species unexchanged. The incremental equation J̄ = ΓD̄ puts every switched Jacobian in one polytope. On it:
- SW-L contracts in ℓ1 at δ_min;
- SW-N is non-expansive in a mass-weighted ℓ1 norm and strict by a finite vertex check. Quadratic norms fail on the same box (C4, C4b), which is a real finding;
- SW-F keeps FLUX as a co-held-bout read only.

COPY-NET gains a provenance injection ι_θ and its floor. AREA's exact ∫Δa = (1/k₁)Δ ln b, SHAPE's [1/e, 1] peak band and COST's turnover share θ_j state the BLIND–EDGE trade exactly, with the antithetic row as the linear alternative. HOLD′ is a held intake that keeps 𝒮_j forward invariant, so the projection is idle on the exact flow and held blocks rest off the edge.

### S1 (serious). JOIN mixes an eigenvalue with a log norm, and the need blocks have no uniform metric

- COPY-NET's c is a *log norm* of the body block, valid on the whole polytope. JOIN puts it in a Metzler comparison matrix beside ρ_j(t), EDGE's *eigenvalue* at rest. The comparison-matrix theorem (CW6) needs each diagonal entry to be a matrix measure of that block's Jacobian in one norm, uniformly over the region.
- The need block's Jacobian is not normal and depends on state: ∂ḃ/∂b = k₁(a − c\*), which is **positive** whenever a > c\* in a transient. So no fixed norm makes the block contract at ρ_j along a life. Near b → 0 (the edge) the block has no uniform rate at all.
- So JOIN's c_join, and with it "COPY-NET for the joined network", is a local linear statement presented as a life-long one.
- **Repair.**
  - Write need blocks in (a_j, ln b_j). AREA then becomes a linear identity, and the Jacobian is [[−δ_a − k₁b, (k₂ − k₁a)b], [k₁, 0]].
  - Run SW-N(c)'s vertex check for each block over a declared box of (a, ln b), with b bounded below by HOLD′'s b°_j in copies and by a read in her lived body. That gives a matrix-measure entry −c_j in one block norm, and JOIN applies to (c_B, c_j).
  - Where the box reaches the edge, c_j ≤ 0 is the read, and only AREA's budget applies. JOIN's loop band then becomes the set where the certificate fails, which is what failure mode 3 should size.

### Minor
- **m1.** SW-N(c) needs the forward-invariant set K to be **convex** (the segment between copy and lived must lie in K) and constructed for every command path and every θ ∈ Θ. Build it from the w-mass bound d(wᵀx)/dt ≤ wᵀe_max − (outflow) and the basal inflows. Only upper bounds on internal partials and lower bounds on outflow partials are needed, which helps.
- **m2.** COST is labelled "exactly", but its peak bounds use SHAPE's linearisation (Δ ln b ≈ β/b̄). Only AREA is exact and nonlinear. Also, "fixed rate δ_b" does not fix ρ_j, which depends on b̄ and δ_a. Say "fixed turnover".
- **m3.** AREA is a *signed* budget. In the underdamped branch the pulse changes sign, so a reader's |effect| is not bounded by it. Add ∫|Δa| ≤ (δ_bβ/ω)·2/s from SHAPE's envelope. HOLD′'s projection, when it binds (at creation or under discretisation), adds jumps to ln b, so AREA holds between projection events.
- **m4.** HOLD′(b) is nonexpansive in unweighted ℓ1, ℓ2 and ℓ∞. In a weighted ℓ1 with unequal block weights the projection's norm is ½(1 + w_b/w_a), which is 2 at w = (1, 3) (E6). State the need-block norm (equal weights) wherever COPY-NET's ‖·‖_𝒦 reaches need species.
- **m5.** The provenance floor sup‖ι_θ‖/c divides by c_𝒦, which is 0.0091 on the toy box (C4b). The floor is the main read of strict-cell copies, so report c_𝒦 beside it, as failure mode 4 half-says.

---

## 3. DE3: tempo, preference and circulation of the held act

**Strongest form.** A Hodge split of the act's log-rates, ℓ = s + ∇f + h, typed by who may move which part. Need moves only the gradient part; the forecast's edge costs move all three and vanish at satiation; the body's time scale σ(x_B) moves conductance; the habit moves all three, need-free. TEMPO gives:
- the conductance and cycle invariances;
- the flux ceiling with its equality case and κ̄ form;
- that need may raise flux above the habit's own average only by evening out occupancy.

TICK-EX's exact per-tick ceiling turns DD5's TICK into a theorem about holding times. CHAN makes channels a CTBN with need-free cross-channel circulation (C5). EDGE-S joins DD5's hysteresis, DD2's transcritical slowing and DD3's kink in a residual gate. CLOCK is the most careful coupling statement in the round, and it corrects round DD's "tighter rate".

### S1 (serious). IDENT identifies conductance only at a constant potential, not from a life whose potential moves

- (a)'s profile ŝ = ½log(N₁₂N₂₁/(T₁T₂)) is correct when the antisymmetric nuisance is constant over the pooled sojourns.
- Over a life, Φ_t moves with gates and with ξ (the world and his state), even at fixed x_B. With a nuisance free per sojourn, each sojourn's likelihood is maximised by e^{s+a} = 1/τ whatever s is, and s carries no information. Conductance is identified only from **pairs of opposite jumps under a common Φ**, or under a stated smoothness of Φ in time.
- σ(x_B) is fitted from exactly these data. This is the basis on which DE3 calls T1's body tempo need-free, so the gap matters.
- **Repair.**
  - State IDENT for a nuisance class: Φ piecewise constant on windows, or Lipschitz in time with constant L_Φ.
  - Use paired estimating equations: consecutive u→u′ and u′→u jumps within a window where |ΔΦ| ≤ δ. Their bias in ŝ is ≤ δ, which is a read.
  - Keep the twin-site fit of the gradient as stated. Add the bias read to the T1/T2/T3 ablation, so that a fitted σ that tracks gates is visible.

### S2 (serious). EDGE-S's closed form and its uniqueness hold only in a special case

- μ\* = αL/(2δq_top) solves p_rw_r = p_ow_o with Φ_o − Φ_r = μ_j·δq_top/α. But near j's edge Φ also carries the other open needs' chain terms, and their difference across the two occupants is not zero in general.
  - E5: an extra 0.4 in Φ_o − Φ_r moves the true μ\* from the formula's 0.077 to −0.32. That means no positive residual gate exists at all.
- Uniqueness rests on Cov_{p_μ}(v_j, δq_top) > 0, "since occupants that relieve j are those with lower cost to go". That is a hypothesis about the tower's values, not a consequence. With several occupants the covariance can change sign along μ, which gives several sliding rests.
- **Repair.**
  - Replace L by L_eff := [log(w_o/w_r) − log(π_r/π_o) − 2(Φ^{O∖j}_o − Φ^{O∖j}_r)]_+.
  - State Cov > 0 as a hypothesis, read the number of roots of E_{p_μ}[v_j] = 0, and keep the closed form for "j the only open need, or the others indifferent between the occupants".
  - ρ_loop and the regime parameter Θ then follow per root.

### Minor
- **m1.** "Need never shortens every bout of a cycle" follows from TEMPO(e) (the least-potential occupant's leave rate), not from (b), which is about edge-rate products. It also needs κ̄ ≥ 0. With κ̄^s < 0 (T2's "changing pays") every bout can shorten.
- **m2.** The ceiling E_{p_act}[r_hab] moves with need through p_act. Only max_u r_hab is a need-free cap. The prose "never above the body's own leave rate" should name which one.
- **m3.** §1.2 shows κ ≡ 0 in the exact held-state chain, with κ only for adiabatically eliminated coordinates. Then T2 exists only in the reduced chain. Say that T2's conductance route is a property of the coarse-graining, and check that BODY-T's "fit σ only on coordinates κ cannot reach" and the full chain do not count the same lag twice.
- **m4.** CLOCK(b)'s merge term λ^•(u→v) uses the copy's no-op at candidate (c, v_c). Say so, and say that a common epoch on a channel where the pair agree can split a second channel. Merge is per channel only if the per-channel indicators are bounded separately and summed.

---

## 4. DE4: certified presence for a held act, without bias

**Strongest form.**
- THIN: a band of log-width 2β_V, a hazard Σλ_V·2 sinh β independent of the clock, and a per-jump share of exactly e^{−β}. Presence no longer depends on frame rate.
- THIN-G's clock is typed low and given headroom η. It is the only well-defined dominating clock in the round.
- COAL recovers presence at the habit's Doeblin rate.
- UNBIASED gives closed-form conditional shares at every hard step: ≤ e^{β} at picks, ≤ 1/η at rejects, floors only at quantisers and clamps.
- IGNORE and (UP)'s free up-closure; ZERO-ONE in place of DISCRETE (proof checked: a countable intersection of analytic zero sets in U); QB at quantisers; GATE-KILL as the one off-lived narrowing; LAST in exact chain-rule form.

### S1 (serious). "Selection by the past is predictable, so it needs no weight" holds only for correctly specified learners

- Independent censoring leaves *martingale estimating equations of a correctly specified model* unbiased. It does not leave the state mix unchanged.
- Under DE4, every site after an uncertified split is dropped until COAL merges Ω, and the start must be certified. The filed sites are therefore those with a decisive recent history: the decisive-moment bias moved from the step to its past.
- For any misspecified learner (every function approximator here), the fitted approximation shifts toward decisive histories. That is the caveat DE4 itself states for IGNORE, but §4.2 and the summary claim the past needs no weight.
- **Repair.**
  - The at-risk probability is computable low for V. The Ω-process is driven by the tape and by λ_V and β_V only, so a forward filter under V's own law gives P_V(|Ω_t| = 1 | low past).
  - Weight filed sites by the stabilised inverse of that probability (IPCW with a known censoring hazard; Robins–Rotnitzky, already credited), floored as at quantisers.
  - Report the dropped mass per version as a read under Clause NT.
  - Then "expected weight 1 per lived site" holds for the predictable part too, not only for the step.

### Minor
- **m1.** LAST's lower bound e^{−(n+1)β̄} assumes every conditional share is ≥ e^{−β}. A thinning reject's share (1 − a_Ve^{β})/(1 − a_V) can be far below that: 0.077 against e^{−1} = 0.368 at β = 1, η = 0.05 (E4). Use min(e^{−β}, η) per thinning item.
- **m2.** THIN-G's λ̄q(u′) must take the sup over x as well as u at 𝔟 ≠ lived (λ_hab(·|ξ) is high there). Say "sup over the declared domain of x".
- **m3.** The candidate rate is e^{B}·Σ_{u′}sup_u λ_hab/(1 − η), with B summed over every piece. With 2^K pieces this is the operation's dominant cost, and it is exponential in the learned need set. The "blocked partition" row should be stated: an occupant-dependent clock is low only while |Ω| = 1, and it breaks COAL's occupant-independence, so the two must be traded explicitly.
- **m4.** BETA-P's symmetric range ±β assumes each piece's difference has a symmetric declared box. Where a sign is known (LOW-PAST B, or a monotone feature), the band is asymmetric, [a_Ve^{−β⁻}, a_Ve^{β⁺}), and each weight changes accordingly. State the general form.
- **m5.** COAL's sum over u′ includes u′ ∈ Ω, where some variant's "jump" is a self-loop. Define λ_V(u→u) := 0 and let a self-proposal count as a common hold.

---

## 5. DE5: need odds with the full posterior

**Strongest form.** Each memory's rate weights over a two-clock kernel ladder (plus a rehearsal family) under a product-Gamma mixture prior.
- Given the branching split, the posterior is conjugate.
- Silence is exposure E = σ(G − h(t)), read lazily, with TEL's telescoping on one counting base for both clocks. Nothing is written in silence.
- VERT recovers DD4's class posterior with CCDD1's compensator as a point-mass limit (I re-derived the +βσh(t) term). K = 1 is the per-use mixture.
- MON⁺ holds for the self predictive. DOM gives the exact class of readouts that cannot produce the spacing reversal, which is the restricted LIN.
- IMP's mark-dependent productivity is bounded by φ. Re-entry enters as excess dwell. LAB places the labels.

I reproduced the crossover 5.03 → 4.94 and the one-component Gamma's 9.10 and 8.3·10⁻⁵ independently (check K2).

### S1 (serious). The filing weight uses the unconditional share, so it does not remove the decisive-moment bias

- (IPW) sets w_s = 1/max(p_s, p_min) with p_s = SHARE_{L_b}(s), the *unconditional* certified share. The Horvitz–Thompson argument "term by term" needs the inclusion probability of the increment that was filed. The increment depends on which source was picked, so the inclusion probability is π_V(o) = 1/(p_o + e^{β}(1 − p_o)), which differs across outcomes.
- With 1/SHARE, E[w·1{Cert}·inc(o)] = Σ_o p_oπ_V(o)inc(o)/SHARE ≠ Σ_o p_o inc(o).
  - E2: p = (0.7, 0.3), β = 1 files frequencies (0.772, 0.228). The confident outcome is over-counted, which is exactly CCDD3's objection.
- Prop. IPW's claims (E[h^{IPW}] equals the unthinned trace; need-dependence only in variance) are therefore false as stated.
- **Repair.**
  - Use DE4's conditional weight ϖ = p_{V,o} + e^{β}(1 − p_{V,o}) ∈ [1, e^{β}]. No floor is needed at Gumbel picks.
  - Treat PREFIX's p_s = 0 as predictable censoring, not as a floored weight.
  - Add DE4 S1's at-risk weight for the predictable part.
  - The variance bound then reads e^{β} − 1 in place of 1/p_min − 1.

### S2 (serious). The silence bound B_i ignores cross-excitation, so the store's "no refresh in silence" fails with 𝒜 on

- HIST⁺'s Λ_i has a cross term Σ_{k∈𝒜(i)}a_ki·Σ_jγ̄_kj·m°_kj(n), which rises whenever a listed predecessor k is used.
- MON⁺ is proved for the self predictive only. B_i := max_zΣ_jγ̄_izj(t^{last}_i)·σ_ih_ij(t^{last}_i) bounds only that part. So "odds only fall in silence" and DB6's certified top-k "with no refresh in silence" are false whenever i is silent but a predecessor is not.
- **Repair.**
  - Add the cross term's bound, B^×_i := Σ_{k∈𝒜(i)}a_ki·B°_k, refreshed on every write to a k in 𝒜(i). That is ≤ J writes per use, since 𝒜 is listed.
  - Restate MON⁺ as "non-increasing while i and its listed predecessors are silent".
  - With 𝒜 off (J = 0) the present statement stands.

### Minor
- **m1.** EVID with fractional counts c (soft credit times filing weights) is a pseudo-marginal likelihood, a power posterior. The z-free terms do cancel, so ω is well defined, but call it generalised Bayes.
- **m2.** Under the shared mean-field split, EVID's bracket is not component z's marginal likelihood, because the counts were computed under the mixture. Failure 1 notes the over-confidence, and Prop. CONJ should carry the same qualifier.
- **m3.** COUPLE cites DD6's DISCRETE, which DE4 replaces by ZERO-ONE. The conclusion stands (CRED and SPLIT are analytic, so the share is 0 or 1 per block). Re-cite.
- **m4.** REH compares a reader's *posterior* responsibility ρ^{rd}_i with the *prior* odds n̄_i. The excess then includes context-driven recall, which is presumably the intended signal. Say so, or subtract the context-conditioned odds instead.

---

## 6. DE6: the read and the act on a growing electorate

**Strongest form.**
- GROW: on a learned, growing set of need coordinates, (R) (a refinement leaves the act unchanged whatever the tower learns about one-child lives), together with (H), (N), (P), (Mg) and (NP), forces gate copying, unit splitting and the identity diagonal, hence min.
- The tower is consistent at every level (the chain gives one-child levels weight μ_(i) − μ_(i+1) = 0 at the tie). Extension selects nothing.
- SPLIT and BORN show the product read fails under refinement by a concave-curvature piece.
- MERGE and UNIT give the grammar's conditions. FIELD gives a Choquet integral of a gate field over a learned space.
- ACT derives the per-tick Gibbs tilt from Luce, need-through-read, candidate splitting (Tideman's own object, Debreu's red bus), composition and monotonicity. RATE adds tick-invariance and gets HOLD as the limit, with the tempo law as a consequence.
- TRUNC prices order-r interaction exactly: exact when ≤ r needs are open, bias weighted by μ_(r+1), noise gain L(n, r).

All five proofs check.

### S1 (serious). The growing electorate has no place in the body as the join types it

- GROW refines need *coordinates* whose deficits c_k(x) are equal at the move and "come apart" as learning proceeds. In the join, a need is a DD2 Shinar–Feinberg block whose species, constants (θ_decl only; DE2 PROV) and graph class (C2; DE1) are declared. The block's deficit is a linear read of its own species.
- Two children can only "come apart" if the network gains species. Neither DE1 nor DE2 has a grammar move that adds a block, and (R) must then also hold for the *body flow*, not only for the read.
- So, as the join stands, either needs do not grow (and GROW protects bookkeeping, CCDD3's objection), or the body block is not DD2's. GROW (a)'s injectivity step also uses the hazard gate 1 − exp(−c·e^{v}), not DD2's g_k([ν]_+).
- **Repair: a lumpable split, declared as a template.**
  - Replace block j by two blocks (a′, b′), (a″, b″) with a′ = a″ = a/2, b′ = b″ = b/2, c\*′ = c\*/2, k₁′ = 2k₁, and halved intake and turnover.
  - Then ḃ′ = 2k₁b′(a′ − c\*/2) = k₁b′(a − c\*), so the sum is exactly the parent's flow: the split is lumpable, (R) holds for the body, AREA's 1/k₁ budget halves per child, and both blocks remain Shinar–Feinberg.
  - The children's intakes are then fed by the learned, need-free intake map through E's ports. Their deficits separate when that map learns to tell their satisfiers apart.
  - The template is C2. Its parameters are θ_decl inherited by rule, never learned. GROW (a) then reads "children inherit (ℓ, c\*/2) and g", and (b) is the unit split.

### Minor
- **m1.** RATE (i) "need never lengthens both bouts" holds at κ̄ = 0. ACT's (A2) lets the read depend on the candidate alone. With DE3's edge costs (the read at u′ given u), T₁T₂ moves by e^{κ̄₁₂+κ̄₂₁}. Either restrict RATE to the full held-state chain, where DE3 shows κ ≡ 0, or extend (A2) to λ_{u′|u} and restate (i).
- **m2.** (A4)'s justification ("the tower's invariance under DB3's identity") shows that the *read* splits additively between default and top. Composition of *acts* is an extra requirement: that the default's tilted law is the base measure of the top. Say that it is assumed, as Shore–Johnson's system independence is.
- **m3.** TRUNC (c)'s read bound uses L(m, r) ≤ L(n, r) for m ≤ n. That is true (each term is non-decreasing in m), but it is not stated.
- **m4.** UNIT's restoration at closure changes Ψ^hab_k by an exact factor, but the residual blocks for sets containing k were fitted in the old unit. Say that they are re-initialised at CENTRE or rescaled, since they are not read while k is closed.

---

## 7. Joins and special cases

**The act (DE1 §3, DE3, DE6 §§4–5).**
- HOLD has two derivations that agree: DE1's variational one (the argmin of 𝒞's KL_rate) and DE6's axiomatic one (ACT plus TI). Shore–Johnson is the bridge, and DE6 credits it.
- DE3's Hodge split is the typing under which both are read. TEMPO in DE1, DE3 and DE6 RATE is one statement.
- **Seam:** edge costs. DE3 shows κ ≡ 0 in the full held-state chain. The join should use that chain, so DE6 RATE(i) holds there and DE3's T2 is a coarse-graining row.
- DE1's SYNC-T and MERGE are a less careful DE3 CLOCK. Use CLOCK, with DE4's THIN-G clock and q.

**Presence (DE1 §4, DE4, DE5 §6).**
- DE1's BAND and IPW are DE4's THIN and UNBIASED at the pick and accept rows.
- DE4 is the reference. It has the correct clock, the reject weight bounded by η, the per-candidate likelihood, the (UP) propensity and ZERO-ONE.
- DE5's filing weight must be DE4's conditional one (DE5 S1). DE4 S1's at-risk weight applies to all three designs.

**The body (DE1 §2, DE2).**
- DE1's R1 is DE2's SW-L (by EXCH). DE1's R2 is DE2's SW-F restricted to co-held bouts. DE1's EXPO is AREA at first order. DE1's MET′ (M2) at M₀ = I is DE2's HOLD′ projection.
- DE2's held intake makes the projection idle, which is better than any projection alone. The join takes HOLD′ with DE1's norm-first rule (K-MET).

**Tempo from the body.** DE1's r(x_{body∖∪D_j}) is DE3's σ_θ(x_B). DE3's ACR argument (σ is constant on a satiated set at rest) gives it its IS-9 shape. DE2's FLUX is offered as σ's scale, and DE3 uses it.

**Importance.** DE1's G_{x̄}(x^{[∅]}) and DE5's f_s are the same covariate in two norms. DE5's bounded φ and the per-kernel θ are the reference.

**Memory.** DE1 §5.1 is DE5's VERT point-mass case. DE5 contains DD4 (K = |𝒥|, point masses), the per-use mixture (K = 1) and ACT-R's base level (§3.6).

**The read.** DE1 §6's projective family is DE6's GROW without the unit split. DE6 contains DD3's DERIVE, DB1's LOV, DC1's COMONO and DA2's COUPLE as corollaries. TRUNC (a) is IS-9 doing the work of truncation.

**Units and growth across designs.** DE6's ω must enter DE1's K-INFO. DE6's refinement must become DE2's lumpable template (DE6 S1).

### Join count per design

| With | Rules | Kinds | Folded / apart | What changes in size |
|---|---|---|---|---|
| DE1 | 2 | 2 | 8 / 14 | R2 replaced by DE2's SW-L/SW-N; λ̄ from THIN-G |
| DE2 | 2 | 2 | 8 / 14 | declared oscillator state (R1) once in kind 1; face state per compartment; one vertex check per commit |
| DE3 | 2 | 2 | 8 / 14 | σ per channel in the habit block; tape epochs, candidates and uniforms |
| DE4 | 2 | 2 | 8 / 14 | Ω^V per allocated version (a reading, like a copy); weights on filings |
| DE5 | 2 | 2 | 8 / 14 | 3\|𝒥\| + 1 floats per entry (145 at the stated sizes); B^× per entry after S2 |
| DE6 | 2 | 2 | 8 / 14 | ω per coordinate; Σ_{s≤r}C(n, s) residual blocks; the split template after S1 |

Every design stays one operation in the join: 2 write rules and 2 kinds of state.

---

## 8. Strongest operations

- **DE6's GROW + ACT + RATE.** The read, the act's tilt and its rate form all come from consistency requirements that her own learning makes necessary. Levels copy and measures split, on needs and on acts alike.
- **DE2's EXCH + SW-N + AREA.** A switched, provenance-split body with a norm built from the graph and the rate box, and an exact nonlinear leakage budget.
- **DE4's THIN + COAL + UNBIASED (with S1's at-risk weight) + ZERO-ONE.** Clock-free presence on the held act, with exact weights.
- **DE3's Hodge typing + TEMPO + CLOCK.** The correct tempo law, and the copies' coupling stated honestly.
- **DE5's exposure posterior (VERT, TEL, MON⁺, DOM)**, once its weights are DE4's.

---

## 9. Proposed slots for round DF (a deepening round; six)

| Slot | Deepens | Slot |
|---|---|---|
| **DF1** | DE1 + DE2–DE6 | **The join with round DE.** ORDER restated as a typing, with its data-route constraints and a declared tie-break. DE2's SW-L/SW-N as the copy statement, with DWELL kept only as co-held-bout SW-F. DE4's THIN-G clock and DE3's CLOCK in place of SYNC-T/MERGE. DE4's conditional weights everywhere (DE5 included), plus the at-risk weight. DE6's units ω in K-INFO. The full held-state chain (κ ≡ 0) as reference. The final count and size; nothing new |
| **DF2** | DE2 | **Body and need blocks contracting together.** Need blocks in (a, ln b) with a block vertex certificate, so that JOIN uses matrix measures. A convex forward-invariant K built from the w-mass bound. The lumpable split template for refining a need block (DE6 S1), with AREA per child. The antithetic row's certificate beside it |
| **DF3** | DE3 | **The held act on a moving potential.** IDENT under time-varying Φ: paired estimating equations and their bias read. EDGE-S with several open needs (L_eff, root count, ρ_loop per root). The reduced chain's κ against the full chain, with no lag counted twice. Bout shapes from FLUX in the exact chain |
| **DF4** | DE4 | **Presence without selection, at a bounded cost.** The at-risk (IPCW) weight from a low forward filter on Ω. The clock's e^{B} cost against COAL: blocked and occupant-dependent clocks, stated with what each keeps. Asymmetric bands under known signs. LAST's bounds with the thinning rows |
| **DF5** | DE5 | **The exposure posterior, weighted and bounded.** DE4's conditional weights on occurrence increments. The cross-excitation bound B^× and MON⁺ with predecessors. The Bernoulli row's loss of conjugacy priced. Per-component counts against the mean-field split. The rehearsal excess against context-conditioned odds |
| **DF6** | DE6 | **The grown electorate on the body.** GROW for DD2's half-space gates and the lumpable template. ACT with edge-dependent reads (λ_{u′\|u}) and the tempo statement that follows. FIELD on a learned space with a continuous gate field, and TRUNC's cost as the field is resolved. (A4) stated as an assumption, with what drops if it fails |

---

## 10. Sources

**In the designs' checked records** (I did not re-check them): Lan et al. 2012; Revay, Wang and Manchester; Miné 2001; O'Neill, Clarkson and Chong 2006; Durfee and Rogers 2019; Mozer et al. 2009; Staddon and Higa 1996; Tabibian et al. 2019; Linderman and Adams 2014; Bolya et al. 2023; Yellott 1977; Chen, Goodfellow and Shlens 2016.

**Prior reading, cited here:** Coppel's inequality and matrix measures; comparison (Metzler) matrices (CW6 in the record); Andersen, Borgan, Gill and Keiding on independent censoring; Robins and Rotnitzky on IPCW; Nelsen on copulas.

No dataset or code was downloaded. No experiment was run.
