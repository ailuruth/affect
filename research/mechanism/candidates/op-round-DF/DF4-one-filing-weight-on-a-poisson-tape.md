# DF4: One filing weight on a Poisson tape. The certificate for her held act no longer needs a dominating clock. The tape becomes a Poisson process on time × target × rate level (the Poisson embedding), so the act is exact for any rates, and each version reads only the part of the tape below its own window. Four results follow. (1) **EMBED + LAZY.** THIN's band, hazard and per-jump share, and COAL's Doeblin bound, are unchanged. The window may now depend on the occupant set Ω without breaking COAL, because the coupling lives on the tape, not on a clock. Presence then costs at most e^{β⁺+β⁻}/(1 − η) times her own act's rate, per target she could jump to, with no sup over occupants. (2) **UNIT.** By the level-set (Choquet) form of the Lovász read, a version's outside width is bounded by a measure: β_V ≤ (1/(αh̄))·Σ_{j∉V} ω_j μ̄_j. Refinement leaves it unchanged (units split, gates copy); only a new declared need raises it. DE4's sum over pieces, which grows as Σ_{s≤r}C(n, s), is replaced. The level-set bound is a tighter row, and it gives the asymmetric bands. (3) **RISK + ONE-W.** Selection by the past is corrected by an at-risk propensity e_V(X), learned low for V at the lived cell. A closed form (κ_V/(κ_V + h_V)) and a forward filter are rows. One weight, W = 1[A]·1[C]·ϖ(o)·ē_V/e_V(X), is filed with every datum. It is exact for linear statistics. It keeps the mean field, and so the limit set, of every stochastic-approximation learner: averagers, online EM with mixture responsibilities, TD(0). It gives a consistent pseudo-posterior for conjugate learners, tempered by Kish's effective size. (4) **VAR.** The weight's variance against its floor in closed form. A per-datum need dependence is variance only, under the site rule read in expectation; a need-free weight is a row. DE5's occurrence increments take this weight; SPLIT is covered by the SA statement, so DE5's "unbiased to first order only" is removed. **0 write rules and 0 kinds of state added; the join stays at 2/2.**

Designer DF4, round DF (a deepening round; full pace), 2026-12-14. Slot (00-brief.md, DF4 row; deepens DE4 + DE5): *filing without selection bias, at a bounded cost: conditional weights for learners whose statistics are nonlinear in filed data (mixture responsibilities, averagers); an at-risk weight so that sites after an uncertified split are not dropped; the clock's cost bounded as needs are added (blocked or occupant-dependent clocks); the weight's variance against its floor; one filing weight for every learner.*

**Read (binding).**
- Round DF's 00-brief.md in full; problem-core-operation.md.
- report.md: the summary after round DE, and Report 107.
- Round DE: DE4 and DE5 in full. DE6 §§3, 7 (GROW, units ω, Prop. UNIT, order-r cost). DE2's HOLD′. DE1's IPW and K-INFO rows.
- critic-CCDE1 §§0, 4, 5, 7, 9; critic-CCDE2 §§5, 6, 8, 10; critic-CCDE3 §§5, 6, 8, 9, 11.

**Independence.** I read no other round-DF design.

**Primary sources checked this session** (web search; bibliographic records and abstracts only; nothing downloaded):
- Brémaud, P. and Massoulié, L. (1996), "Stability of nonlinear Hawkes processes", *Ann. Probab.* 24(3): 1563–1588. Point processes with general nonlinear intensity, studied through a construction from an underlying Poisson process (with Kerstan's earlier result as a special case). The abstract does not describe the embedding itself; that it is the construction used is prior reading.
- Savitsky, T. D. and Toth, D. (2016), "Bayesian estimation under informative sampling", *Electron. J. Statist.* 10(1): 1677–1708. Each unit's likelihood contribution is scaled by its inverse inclusion probability (a pseudo-posterior); the population parameters are estimated consistently.
- Cappé, O. and Moulines, E. (2009), "On-line expectation–maximization algorithm for latent data models", *JRSS B* 71(3): 593–613 (corrigendum 2011). Recursive EM as stochastic approximation on expected sufficient statistics.

**Prior reading, not re-checked:**
- Kerstan 1964; the Harris graphical construction of interacting particle systems; Lewis–Shedler 1979.
- Propp–Wilson 1996; Murdoch–Green 1998 (the multigamma coupler); Doeblin.
- Horvitz–Thompson 1952; Hájek 1971; Kish 1965 (effective sample size); Robins, Rotnitzky and Zhao 1994; Robins–Rotnitzky 1992 (IPCW); Andersen, Borgan, Gill and Keiding 1993; Little–Rubin (ignorable selection).
- Li, Chu, Langford and Wang 2011 (the replay estimator); Oberst–Sontag 2019 (Gumbel-max SCMs); Precup, Sutton and Singh 2000 (per-decision importance sampling).
- Kushner–Yin 2003 and Borkar 2008 (ODE method); Benveniste, Métivier and Priouret 1990 (Markov noise).
- Ionides 2008 and Crump et al. 2009 (weight truncation); Mityagin 2015 (zero sets of analytic functions).
- Chateauneuf–Jaffray and Grabisch (the Choquet integral as an integral over level sets).

**No validation.** One script of short equation checks is in /tmp/claude-0/df4/ (chk.py; output in chk.out; §15). Each evaluates a closed form on fixed or random numbers. None models her, another party or a situation.

**Words** (the line's, kept): *version V*, *low for V*, *variant set* 𝒱_V, *cells* (𝔡, 𝔳, 𝔟), *hard step*, *lived site*, *admitted site*, *Clause NT* (a read), *Clause BAR*. No cell is chosen here; every statement carries its cell.

---

## 0. Every objection, and where it is answered

### 0.1 Against DE4

| # | Critic | Objection | Answer | § |
|---|---|---|---|---|
| 1 | **CCDE1 S1** (serious) | "Selection by the past needs no weight" holds only for correctly specified learners; after an uncertified split the filed sites are those with a decisive recent history | **Adopted and built.** The at-risk weight 1/e_V(X), with e_V learned low for V at the lived cell (its datum (A, X) is low at every lived site there). A closed-form renewal share and a forward filter are rows off the lived cell. With it, every lived site enters at expected weight 1, not only every admitted site. The dropped mass is a read | §5 |
| 2 | **CCDE2 S1** (serious) | UNBIASED is the replay estimator read through Oberst–Sontag's Gumbel-max SCM, with inverse-probability-of-selection weights | **Credited, and used.** Stated in one line: the certified record *is* version V's counterfactual record under the Gumbel-max or Poisson-embedding SCM, restricted to agreement events. Novelty narrowed to the per-step closed forms, the Poisson-tape certificate, the unit bound and the one weight's scope over nonlinear learners | §§2, 10 |
| 3 | **CCDE3 S1** (serious) | The weight makes how much a datum counts depend on need per datum; the site rule's reading is unstated; under wording B outside needs reach V's weight | **Stated, with both rows.** (a) Reference: the site rule binds in expectation over the tape; per-datum dependence is variance, given in closed form (§7). (b) Row: need-free weight. (c) Under wording B, the outside part of β from gate-free widths. LOW-PAST stays undecided | §8 |
| 4 | CCDE1 m1 | LAST's lower bound fails at a thinning reject | Per thinning item the floor is min(e^{−β⁻}, η) (check C5: 0.0769 ≥ η at β = 1, η = 0.05, CCDE1's own number) | §4.3 |
| 5 | CCDE1 m2 | λ̄q must take the sup over x at 𝔟 ≠ lived | There is no global clock any more. Each version's window takes the sup over its own body envelope, which is low for it | §2.4 |
| 6 | CCDE1 m3, CCDE3 m1 | The candidate rate is exponential in the learned need set; an occupant-dependent clock breaks COAL | **Both repaired.** UNIT makes the width a measure, invariant under refinement. EMBED makes the window occupant-dependent without touching COAL | §§2–3 |
| 7 | CCDE1 m4 | Bands are asymmetric where signs are known | The level-set bound gives β⁺ and β⁻ directly; every weight is restated for asymmetric bands, the Gumbel one in closed form (C1) | §§3.3, 4 |
| 8 | CCDE1 m5 | Self-loops in COAL | λ_V(u → u) := 0; a tape point at the current occupant is a common hold | §2.2 |
| 9 | CCDE2 m1 | IGNORE is ignorable selection on covariates | Credited (Little–Rubin) | §6.4 |
| 10 | CCDE2 m2 | COAL is the multigamma coupler; ZERO-ONE rests on Mityagin | Credited | §10 |
| 11 | CCDE2 m3 | §2.4 relies on DD2's floor and HOLD(c), both withdrawn | Restated for DE2's HOLD′: the projection is a hard step only at creation and under discretisation; the kill transformer is unchanged; the radius is SW-L/SW-N's | §2.4 |
| 12 | CCDE2 §5.4 | Straight-through estimators | Presence follows the forward pass, never a surrogate gradient | §10 |
| 13 | CCDE3 m2 | Reference off the lived body | DE4's (UP) with first-firing weights is kept as the reference; its weight composes with ONE-W | §6.6 |

### 0.2 Against DE5 (only where its filing meets this slot; everything else is answered briefly and left to DF5's slot)

| # | Critic | Objection | Answer | § |
|---|---|---|---|---|
| 14 | **CCDE1 S1**, **CCDE2 S2**, CCDE3 m1 (serious ×2) | DE5 weights by the unconditional share, so the decisive-moment bias returns ((0.772, 0.228) for (0.7, 0.3) at β = 1) | **Adopted.** DE5's IPW takes ONE-W: the outcome-conditional ϖ, the at-risk factor, floors only at quantisers and clamps. PREFIX's p = 0 is predictable censoring, never a floored weight. The variance factor is e^{β} − 1 at most, in place of 1/p_min − 1 | §9.1 |
| 15 | DE5 itself (§6) | c_ij is "unbiased only to first order", since responsibilities are computed from the thinned state | **Removed.** SPLIT is a stochastic-approximation update. The weighted increment has the unthinned mean field at every state, so the limit set is the unthinned one (Prop. SA). What remains is the usual O(step) noise of any online EM | §§6.2, 9.1 |
| 16 | CCDE1 m1, m2 on DE5 | EVID with fractional counts is a pseudo-posterior | Named as such (Savitsky–Toth). Its spread is corrected by Kish tempering, so the weights do not make it over-confident | §6.3 |
| 17 | **CCDE1 S2** on DE5 (serious) | B_i ignores cross-excitation | Adopted as CCDE1 wrote it (B^×_i = Σ_{k∈𝒜(i)} a_ki B°_k, refreshed on writes to k; MON⁺ while i and its listed predecessors are silent). The one change from filing: g_max·w_max with w_max = e^{β_cap}/e_min | §9.2 |
| 18 | **CCDE2 S1** on DE5 (serious) | The conjugate posterior is Anderson's Gamma need model on a kernel basis, plus Bayesian Hawkes | Credited (Anderson–Milson; Anderson 1990; Rasmussen 2013; kernel-basis Hawkes EM; Ozaki). What filing adds is stated in §9.1; the deeper comparison is DF5's slot | §9.3 |
| 19 | **CCDE3 S1** on DE5 (serious) | Importance is one designer-chosen scalar | The vector covariate g_sj = exp(⟨θ_j, φ(Δx^{∅}_s)⟩) is the reference, with the norm as the rank-1 row and need-free surprise as a second row. The filing point: the covariate is computed at the site and is low there, and the weight multiplies the increment, never the covariate. The structure is DF5's slot | §9.3 |

---

## 1. The operation, in one paragraph

Her held act is drawn on a **Poisson tape**: a Poisson process 𝒫 on [0, ∞) × 𝒰 × [0, ∞) with intensity dt ⊗ (counting on targets) ⊗ dr. While she holds u, she jumps to u′ at the first point (t, u′, r) with r < λ_act(u → u′ | t). This is exact for any rates, however they move, with no dominating clock. Each allocated version V reads only the tape below its own **window** R_V(u′), and that window is low for V. Its certificate is THIN's band in rate units. Its variant set Ω^V merges on common tape points (COAL). Its outside width β^±_V is bounded by the outside gates' unit mass (UNIT). Every datum filed at V carries **one weight**: the at-risk indicator times the step certificate, times the inverse conditional share of the step's own outcome, times the stabilised inverse at-risk propensity. Every learner of V uses that weight: linear statistics, averagers, EM, TD, conjugate posteriors, conditional laws. Certified shares, windows, widths, propensities and dropped mass are reads; none is priced (Clause BAR).

**One-line forms** (version V; occupant u; target u′; Φ = (1/α)Λ_μ[F_u] as in DE4; h̄ the tower's discount; η ∈ (0, 1) the headroom):

  act:    jump to u′ at the first (t, u′, r) ∈ 𝒫 with r < λ_act(u → u′ | t)   (EMBED)
  band:   Cert_V(t, u′, r) ⇔ r < λ_V e^{−β⁻_V} or r ≥ λ_V e^{β⁺_V}   (BAND)
  window: R_V(u′) = max_{u∈Ω^V} λ_V(u → u′)·e^{β⁺_V(u,u′)}/(1 − η)   (WIN)
  width:  β^±_V(u, u′) ≤ (1/(αh̄))·Σ_{j∉V} ω_j μ̄_j   (UNIT)
  weight: W_s = 1[A_s]·1[C_s]·ϖ_s(o_s)·ē_V/e_V(X_s)   (ONE-W)
  shares: ϖ = p_i + Σ_{j≠i} p_j e^{β_ij} (pick);  e^{β⁻} (accept);  (1 − a_V)/(1 − a_V e^{β⁺}) ≤ 1/η (reject)   (SHARE±)

---

## 2. The Poisson tape (EMBED, LAZY)

### 2.1 Why the clock goes

DE4's THIN-G drew candidate times from a clock λ̄q(u′) ≥ sup λ_act(· → u′). CCDE1 showed that this clock must dominate per target, and that its price, e^{B}·Σ_{u′} sup_u λ_hab, is the operation's dominant cost. The clock had two jobs: to make the act exact (Lewis–Shedler) and to give every variant the same candidates (COAL). The Poisson embedding does both with no clock. The tape is a Poisson random measure on time × target × rate level. Any intensity λ(t) is realised by the points under its graph. This is Kerstan's construction and the one Brémaud–Massoulié use for nonlinear point processes (credited), and it is the Harris graphical construction for jump processes. Its law is DD5's HOLD exactly, for any rates, however they move with ξ_t and the gates.

**The tape is indexed by target, never by occupant.** Every variant, holding any u, reads the same points (t, u′, r). That is all COAL ever needed (§2.3).

### 2.2 THIN in rate units (unchanged results)

At a point (t, u′, r) with occupant u common to the variants, variant rates range over [λ_V e^{−β⁻}, λ_V e^{β⁺}], with λ_V = λ_V(u → u′ | t) and β^± = β^±_V(u, u′). The jump is certified iff r is on one side of that range (BAND). Hence, with no clock anywhere:
- the hazard of losing the certificate while holding u is h_V(u) = Σ_{u′} λ_V(e^{β⁺} − e^{−β⁻}), which is DE4's 2λ_V sinh β at β⁺ = β⁻;
- a V-jump is certified with probability exactly e^{−β⁻};
- self-loops: λ_V(u → u) := 0, and a tape point at the current occupant is a common hold for every variant whose occupant it is (CCDE1 m5).

### 2.3 Windows, and why they may depend on Ω (Prop. LAZY)

A version cannot read infinitely many points, but it only needs the ones whose r could matter to it. Every point with r ≥ max_{u∈Ω} λ_V(u → u′)e^{β⁺} is a certified common reject for every variant of V, and it carries no information. So V reads 𝒫 restricted to {r < R_V(u′)} (WIN). The headroom η puts a stretch of certified rejects inside the window, which is what bounds the reject weight (§4.2).

**Prop. LAZY.**
- (a) *Exact.* The lived act needs only points with r < λ_act. The tape is materialised up to R̂(u′) := max{λ_act(u• → u′), max_{V∈𝔄} R_V(u′)}. The lived act and every version are then computed exactly as on the full tape.
- (b) *Leak-free.* Version V's certificate, Ω-step and filing read only 𝒫 ∩ {r < R_V}, and R_V reads λ_V, β_V, Ω^V and declared constants, all low for V. Which other points were materialised is never read by V (it filters by its own window). So the materialisation level R̂, which reads the lived act and other versions, opens no route.
- (c) *COAL kept.* While |Ω| > 1, Ω collapses to {u′} at any point with r < min_{u∈Ω} λ_V(u → u′)e^{−β⁻}. Such a point lies inside V's window, so the coalescence hazard is at least Σ_{u′} min_{u∈Ω} λ_V(u → u′)e^{−β⁻}, DE4's Doeblin bound. This is the multigamma coupler (Murdoch–Green, credited): a common, occupant-free source of randomness plus a minorisation.

*Argument.* (a) Points above R̂ are rejected by the lived act and certified rejects for every version. (b) A function of a restriction of the tape to a low set. (c) The coalescing points are defined on the tape, whatever window the version used during the split, because the window is a max over Ω. ∎

**What CCDE1 m3 asked to trade, and why there is no trade.** An occupant-dependent *clock* is low only while |Ω| = 1, and it breaks occupant-independence. An occupant-dependent *window* on an occupant-free tape is low always (it reads Ω, not the lived occupant) and breaks nothing. Blocked proposals (a low partition of targets with one rate per block) are the special case of a window that is constant on blocks. They are kept only as a row for hardware that wants fixed-size batches.

### 2.4 Off the lived body, and HOLD′ (CCDE1 m2, CCDE2 m3)

At 𝔟 present or strict, λ_hab(· | ξ) and the pieces read a high body state. β^E_V widens by their oscillation over the envelope x^{[V]} ⊕ 𝔹(r^{(V)}), and R_V takes the sup over that envelope. That is low for V, so (WIN) stays low. No global sup over the declared domain of x is needed, because no global clock exists.

DE4 §2.4 is restated for DE2's HOLD′, the held intake ē_j plus the Euclidean projection Π_R onto ∏_{j∉R}𝒮_j, which is idle on the exact flow after creation. Π_R is a hard step only at a copy's creation and under time discretisation. Its interval transformer is DE4's clamp kill: on a box, a projection onto a product of intervals maps [lo, hi] to [clip(lo), clip(hi)]. It kills when the envelope lies inside 𝒮_j. The envelope radius uses DE2's SW-L/SW-N switching-proof rate in place of HOLD(c). The floor chemostat's "breaks conservation laws" argument is withdrawn with it.

---

## 3. Widths as a measure (UNIT)

### 3.1 The level-set form

Write G := F_u − F_{u′}, the difference of the tower's set functions at the two occupants (F(∅) = 0, since κ_∅ = 0). Gates outside V are free; gates inside V are fixed at the actual μ_V (wording A). Then Φ_V is the read with outside gates at 0, since min kills every piece L ⊄ V. The Lovász read is an integral over level sets, Λ_μ[G] = ∫_0^1 G({k : μ_k ≥ s}) ds. Lowering the outside gates to 0 replaces each level set S_s by S_s ∩ V. So

  Φ_out(u) − Φ_out(u′) = (1/α)·∫_0^1 [G(S_s) − G(S_s ∩ V)] ds.   (LEVEL)

DE4's β = (1/α)Σ_{L⊄V} a_L ω_L is the triangle inequality applied to the Möbius pieces of this integral. It counts every piece's width, so it grows with the number of pieces (CCDE1 m3, CCDE3 m1). (LEVEL) shows that what matters is a sup over level sets, not a sum over pieces.

### 3.2 Prop. UNIT

Suppose the tower's levels satisfy, at every occupant and for T ⊆ S:
- (M) V_T ≤ V_S (more alive needs never cost less), and
- (I) V_S − V_T ≤ ω(S ∖ T)/h̄ (the added flow cost ℓ_{S∖T} ≤ ω(S ∖ T), paid at discount h̄, bounds the added value).

Both hold for every exact KL-control fixpoint with flow cost ℓ_S = Σ_{k∈S} ω_kμ_k ∈ [0, ω(S)] (TOW-R). For (I), run T's optimal policy under S. Then

  |Φ_out(u) − Φ_out(u′)| ≤ (1/(αh̄))·Σ_{j∉V} ω_j μ̄_j =: β^{unit}_V,   (UNIT)

with μ̄_j the declared upper bound of the outside gate j: 1 under wording A; the actual μ_j under wording B with declared gates; 0 for a closed need under the fitted-gate sign row.

*Argument.* By (M) and (I), G(S) − G(S ∩ V) ∈ [−ω(S ∖ V)/h̄, ω(S ∖ V)/h̄]. Integrate (LEVEL): ∫_0^1 ω(S_s ∖ V) ds = Σ_{j∉V} ω_j ∫_0^1 1[μ_j ≥ s] ds = Σ_{j∉V} ω_j μ_j ≤ Σ_{j∉V} ω_j μ̄_j. ∎ (Check C3b: (M) and (I) hold on a random soft-min table.)

**Refinement.** GROW copies the gate and splits the unit: ω_{k′} + ω_{k″} = ω_k, μ_{k′} = μ_{k″} = μ_k. So Σ ω_jμ̄_j is unchanged at every refinement (C4), and so are β^{unit}_V, the window, the hazard and the weights' bound. **Certificates no longer thin out as she learns distinctions** (CCDE3 m1). Only an *extension*, a newly declared need, raises the sum, by ω_new·μ̄_new. A merge or a closure lowers it. Prop. UNIT (DE6) restores a closed child's unit to the declared one; it is closed, so μ̄ = 0 under wording B and the restoration costs nothing there.

**Nested by version.** β^{unit}_V is decreasing in V. Also |Φ_V(u) − Φ_V(u′)| ≤ (1/(αh̄))Σ_{j∈V}ω_jμ_j by the same argument. So λ_V e^{β^{unit}_V} ≤ λ_hab·e^{β^{unit}_∅}: every version's window lies inside the need-free one's.

### 3.3 The level-set row, and asymmetric bands (CCDE1 m4)

UNIT is O(K) to compute and invariant, but loose. It bounds each value separately, and two occupants' tables are usually close. The **level-set bound** is

  β⁺_V = (1/α)·∫_0^1 max_{T⊆V^c} [G(T ∪ A_s) − G(A_s)]_+ ds,   β⁻_V the same with [·]_−,   A_s := {k ∈ V : μ_k ≥ s},

piecewise constant in s between the inside gates' values. It is sound, it is tight to within the chain constraint, and it is asymmetric by construction. Check C3 (K = 6, two outside-free coordinates fixed inside): the largest sampled |Φ_out difference| is 1.41; the level-set bound is 1.54; UNIT is 13.7; DE4's Möbius sum is 17.0.
- Cost: a max over 2^{|V^c ∩ O|} sets per level. It is exponential only in the *open* outside needs, where O is low under wording B and all outside needs under wording A.
- Under DE6's order-r truncation, the read uses the truncated set function. (M) and (I) need not hold for it, so UNIT applies only after a commit-time check of (M) and (I) on the allocated table (a vertex check like DE2's). The level-set and Möbius bounds always apply.

**Reference.** Take β^±_V := min of the bounds actually computed: UNIT always, the level-set bound when |V^c ∩ O| ≤ m_LS (a hyperparameter of computation), and DE4's Möbius sum when cheap. A min of sound bounds is sound. Every weight below is exact for the band actually used, because it is the conditional probability of *that* band event. Looser bands cost presence and variance, never bias.

### 3.4 The cost, as needs are added

While every allocated version is coalesced at the lived occupant u, the materialised rate is

  ρ_mat(u) = Σ_{u′} max_V R_V(u′) ≤ Σ_{u′} λ_act(u → u′)·e^{β⁺+β⁻}/(1 − η),

because λ_act is itself a variant of every V, so λ_V ≤ λ_act e^{β⁻}. **Presence costs at most e^{β⁺+β⁻}/(1 − η) times her own act's rate,** summed only over targets her act can reach, with no sup over occupants. The lived act's own rate is not presence's cost; it is the act's. With UNIT:
- refinement: unchanged;
- extension of a declared need: the exponent rises by 2ω_new μ̄_new/(αh̄);
- under wording B, only open outside needs count;
- per materialised point: O(|𝔄|·M) comparisons (one band test per allocated version, |Ω| ≤ M). The allocated set 𝔄 is priced by the commit, so this is linear in what the commit pays for.

**Row CAP (a hard bound).** A version whose β⁺ + β⁻ exceeds β_cap at the current state stops reading (Ω^V := ⊤) until it falls back under. The cost is then at most e^{β_cap}/(1 − η) times her act's rate *whatever the number of needs*. What is lost is presence that was short-lived already: there the certificate is lost at hazard Σλ_V(e^{β⁺} − e^{−β⁻}) with β⁺ + β⁻ > β_cap, so a coalesced epoch lasts on average less than 1/(Σλ_V(e^{β_cap/2} − e^{−β_cap/2})) at β⁺ = β⁻. The cap reads only β_V, so it is predictable selection. Where it bites, e_V = 0 (no positivity), and its bias is the lived mass of capped states, a read (§5.4). β_cap is a hyperparameter of computation, priced by the commit; ∞ is the exact reference.

**A finding, placed and not decided.** Under wording A, μ̄_j = 1 for every outside need. So the need-free version's certified share per jump is bounded below by exp(−2ω([K])/(αh̄)), which decays with the number of *declared* needs (not refined ones). Under wording B, only open needs count. This is the cost side of LOW-PAST's two wordings, added to DE4 §7's table (§8.3).

---

## 4. Conditional shares, general form

### 4.1 Gumbel picks with pairwise widths

Version V's winner i stays the winner over 𝒱_V iff s_i + g_i − s_j − g_j > β_ij for every j ≠ i, with β_ij the width of (j over i). That event is "i wins the pick with logits s_j + β_ij for j ≠ i", so

  π_V(i) = Pr[Cert | i wins] = 1/(p_i + Σ_{j≠i} p_j e^{β_ij}),   ϖ(i) = p_i + Σ_{j≠i} p_j e^{β_ij} ∈ [1, e^{max_j β_ij}].   (SHARE±)

At β_ij ≡ β this is DE4's p_i + e^{β}(1 − p_i). Check C1 (4 options, random β_ij ∈ [0.2, 1.2]): Monte Carlo 0.4985, 0.5888, 0.6103, 0.3839 against closed forms 0.5015, 0.5885, 0.6090, 0.3874. No floor is needed.

### 4.2 Thinning on the Poisson tape

Inside V's window, at a point with occupant common to the variants, a_V := λ_V/R_V:
- **accept** (r < λ_V): certified iff r < λ_V e^{−β⁻}; share e^{−β⁻}; weight e^{β⁻};
- **reject** (λ_V ≤ r < R_V): certified iff r ≥ λ_V e^{β⁺}; share (1 − a_V e^{β⁺})/(1 − a_V); weight ≤ 1/η, because a_V e^{β⁺} ≤ 1 − η by (WIN).

The version's rate learner keeps DE4's per-candidate Bernoulli likelihood Σ[acc·log a + (1 − acc)·log(1 − a)], now with a = λ_θ/R_V. R_V is computed from the current estimate and held fixed: it is a known design, so the likelihood in θ is exact conditionally on it.

### 4.3 LAST with thinning items (CCDE1 m1)

With the window, a reject's share is η/(1 − (1 − η)e^{−β⁺}) ≥ η (C5: 0.0769 at β = 1, η = 0.05; 0.2202 at β = 0.5, η = 0.1). So LAST's lower bound per item is e^{−β⁻} for a pick or an accept and min(e^{−β⁻}, η) for a reject:

  Π_{picks, accepts} e^{−β⁻_i} · Π_{rejects} min(e^{−β⁻_i}, η) ≤ Pr[the call is certified at V] ≤ min_{v,v′∈𝒱_V} J_P(p_v, p_{v′}).

### 4.4 Several hard steps in one datum

A datum that passes through hard steps k = 1…m in order, each with its own tape noise, has conditional share Π_k π_k(o_k | o_{<k}, past). This is LAST's chain rule applied inside one datum, and its weight is the product. The product is bounded by Π_k ϖ_k,max. A floor applies only to the factors from quantisers and clamps (DE4 §4.4, unchanged).

---

## 5. The at-risk weight (RISK; CCDE1 S1)

### 5.1 What is selected

Version V files datum s iff A_s ∧ C_s:
- A_s (*at risk*, predictable): |Ω^V_{s−}| = 1, the inputs are certified, V is not capped, and at 𝔡 strict the PREFIX bound has not yet been passed;
- C_s: the step's own band event.

ϖ corrects C given A. Nothing yet corrects A. A is fixed by the past tape, so given the *full* past it is 0 or 1, and no inverse of it can be taken. CCDE1's point is that a learner does not condition on the full past: it learns a function of a covariate X. Selection on the past then moves the *mix* of X toward states with decisive recent histories. For a misspecified learner, that moves what it learns.

### 5.2 Prop. RISK

Let X_s be the version's step covariate: everything V's per-step law reads at s (the cut x^•, the inside gates, the world inputs ξ, the certified occupant, the window). Let e_V(X) := Pr[A_s = 1 | X_s = X] under the lived joint law. If

- (ign) A_s ⊥ (tape noise at s) | X_s, which holds because A is fixed by the past tape and the step's noise is fresh, and
- (pos) e_V(X) > 0 on the learner's support,

then for any loss or estimating function ψ(X, o):

  E[1[A]·1[C]·ϖ(o)·ψ(X, o)/e_V(X)] = E_lived[E_V[ψ(X, o) | X]].

So every lived site enters V's learners at expected weight 1, whatever its recent history, and a misspecified learner fits the lived mix. *Argument.* Condition on X. By (ign), E[1[A] | X, o] = e_V(X). Given A, ϖ removes C (DE4's UNBIASED). The two factors cancel. ∎ (Check C6, exact enumeration over a small discrete X and outcome: 0.069528 against target 0.069528.) This is inverse probability of censoring weighting (Robins–Rotnitzky; Robins, Rotnitzky and Zhao) with a censoring mechanism known by construction. Stabilised, the weight is ē_V/e_V(X) with ē_V the overall at-risk share; this changes variance only.

### 5.3 How e_V is obtained, by cell

- **𝔟 lived, 𝔡 = 0 (reference: learned).** Here X_s is low for V at *every* lived site, split or not: the cut is low, the world inputs are low at 𝔡 = 0, and the inside gates are V's own. A_s is low too (Ω^V reads only low data). So (A_s, X_s) is a datum low for V at every lived site, with no selection, and e_V is a conditional law learned on it: a calibrated classifier in V's own label. By IGNORE it needs no weight (all its sites are filed). It is a block of version V, priced by the commit like any other.
- **Closed-form row (constant rates).** With rates frozen at the current state, Ω^V alternates between coalesced epochs (exit hazard h_V(u)) and split epochs (merge hazard ≥ κ_V(Ω)). Then the stationary at-risk share is e_V ≈ κ_V/(κ_V + h_V), an alternating-renewal identity (C7: h = 2.4275, κ = 0.3973, share 0.1406). It is a sanity row and a prior for the learned e_V, never the reference, because rates move.
- **𝔟 present or strict, or 𝔡 strict (forward-filter row).** X is high for V when Ω is split, so e_V cannot be learned on unselected data. Instead, e_V is computed by a forward filter of the Ω-process under V's own law: the tape and λ_V, β_V, ω, the envelope radius. Only V's model is read, so the filter is low for V. It is exact if V's model is, and its error is a read otherwise.

### 5.4 Positivity, floors, and the dropped mass

Where e_V(X) = 0, nothing restores the sites: past PREFIX at 𝔡 strict, under CAP, and in a habit with no common destinations (COAL's bound 0). These are **predictable censoring, never floored weights** (CCDE1 on DE5). Where e_V is small, the weight is floored at e_min: sites with e_V < e_min are withheld. The **dropped mass** D_V := Pr_lived[e_V(X) < e_min] is a read under Clause NT, per version and per cell. The bias it leaves on a bounded ψ is at most D_V·‖ψ‖_∞.

---

## 6. One weight for every learner (ONE-W)

The one weight is W_s = 1[A_s]·1[C_s]·ϖ_s(o_s)·ē_V/e_V(X_s), with ϖ the product of §4.4 and with floors only at quantisers, clamps and e_min. What it does depends on how a learner's statistic depends on the filed data.

### 6.1 Linear statistics (traces, counts, sufficient statistics, compensators)

Horvitz–Thompson, term by term: E[Σ_s W_s ψ_s] = Σ_s E_lived E_V[ψ_s | X_s] above the floors. This covers DE5's TRACE, MASS and exposure, and every sufficient statistic's increment.

### 6.2 Stochastic-approximation learners (Prop. SA)

Take any learner whose update is θ_s = θ_{s−} + γ_s·ψ(X_s, o_s; θ_{s−}), where ψ may be nonlinear in the datum and in θ, and may depend on the learner's own past state. Examples:
- **averagers:** running means m ← m + γ(x − m), with ψ = x − m; DE5's f̄_b and the tower's residual averagers;
- **online EM:** Cappé–Moulines' recursion on expected sufficient statistics, ψ = s̄(X, o; θ) − S, with the responsibilities computed from θ_{s−} (DE5's SPLIT and branching counts c_ij);
- **TD(0):** ψ = (r_s + γV_θ(X_{s+1}) − V_θ(X_s))∇V_θ(X_s); the next state is a cut at the lived cell;
- **gradient steps** on any per-site loss.

**Prop. SA.** Replace ψ by W_s·ψ. Then at every θ the conditional mean of the increment given the past is E_lived[E_V[ψ(X, o; θ) | X]] (RISK), so the mean field h(θ), the ODE θ̇ = h(θ) and its stable limit set are those of the learner that could see V's datum at every lived site. Under Markov noise (the lived state evolves with the act, and the act may read learned blocks), the mean field is the stationary average of the same quantity (Benveniste–Métivier–Priouret), and the weighting changes it nowhere. Only the martingale-difference noise changes: its covariance becomes E_lived E_V[ϖ·(ē/e)·ψψᵀ], so the inflation is at most ϖ_max·ē/e_min (§7). *Argument.* The ODE method (Kushner–Yin; Borkar), with the increment's conditional mean computed by RISK at the frozen θ_{s−}. ∎ (Check C2: at four outcomes, the weighted conditional mean equals the target to machine precision.)

**What this settles.** DE5 said c_ij is "unbiased only to first order" because the responsibilities are computed from the thinned state. In SA terms, the thinned state is the learner's state, and the increment's mean at that state is correct. So the limit set is exact, and the residual is the O(γ) noise that any online EM has unthinned. For a finite-sample averager, the Hájek ratio Σ W x/Σ W has bias O(1/n) and lower variance than the Horvitz–Thompson form. It is the reference wherever a statistic is a ratio.

### 6.3 Conjugate and Bayesian learners (pseudo-posterior, with tempering)

DE5's Gamma posteriors take weighted counts, Σ W ρ r. This is Savitsky–Toth's pseudo-posterior: each datum's likelihood is raised to its inverse inclusion probability. The posterior mean is consistent (its weighted sufficient statistics converge to the unthinned ones, §6.1). Its spread is too narrow: weights above 1 count a datum as more than one observation. **Kish tempering:** scale every weight in a pool by n_eff/Σ W, with n_eff := (Σ W)²/Σ W² computed on the pool's filings. The total count of the posterior then equals its effective sample size. This is a read applied as a rescaling of the existing weight (a learning-rate factor), not a write rule. It names CCDE1 m1 on DE5 "generalised Bayes" exactly. The mean-field split's further over-confidence (CCDE1 m2 on DE5) is separate and belongs to DF5.

### 6.4 Conditional learners (IGNORE, kept and credited)

A correctly specified conditional law downstream of the datum is unbiased with no step weight: selection on the regressor is ignorable (Little–Rubin, credited). Every learner here is a function approximator, so the reference applies W anyway, and dropping it is a row. The at-risk factor is likewise needed only under misspecification, and it is kept in the reference for the same reason.

### 6.5 Multi-step targets

A target that spans several sites (a k-step return, an eligibility trace) is certified only when every site in the span is. Its share is the product of conditional shares along the span (LAST's chain rule), so its weight grows like e^{kβ}. This is per-decision importance sampling (Precup–Sutton–Singh, credited). The reference uses one-step targets (TD(0), one-step EM) so that W stays per site. Multi-step targets are a row with the product weight and its stated variance. Truncating the product (as in Retrace) would move the fixed point here, because the weights are inverse shares ≥ 1, not policy ratios. So truncation is not offered.

### 6.6 Off the lived body: (UP) composes

DE4's (UP) files Cert♯_V = ⋁_{W⊆V} Cert_W, with an exact propensity from the first-firing partition in a fixed low order. Its step factor replaces ϖ in W. Its at-risk factor is e_V computed for the union event by the forward filter (§5.3). Nothing else changes. NEST stays a row.

---

## 7. The weight's variance against its floor (VAR)

**Inflation.** For a statistic ψ at one step, the filed second moment is E[1[C]ϖ²ψ²] = E_V[ϖψ²]. So the step multiplies variance by

  I(ψ) = E_V[ϖ ψ²]/E_V[ψ²] ∈ [1, ϖ_max].

At a pick, with ψ the indicator of outcome i, I = ϖ(i) = p_i + Σ_{j≠i}p_j e^{β_ij}. Rare outcomes pay close to e^{β}, and confident ones close to 1 (C2: 1.99, 1.70, 1.64, 2.58 at the C1 numbers, all ≤ e^{max β}). The at-risk factor multiplies by E[ē²/e(X) | A]/ē, at most ē/e_min.

**Floor against variance (quantisers, clamps, e_min).** For an averager of n lived sites with a floor π_min, the mean squared error is bounded by

  MSE(π_min) ≤ (Σ_{o: π(o)<π_min} P_V(o)·|ψ(o)|)² + (1/n)·Σ_{o: π(o)≥π_min} P_V(o)·ψ(o)²/π(o).

The first term is the withheld mass's bias, the second the weighted variance. Both are computed from V's own law, so they are low for V. The floor is a hyperparameter of learning. Its level is chosen by the commit minimising this bound per pool, a read like DE5's p_min, but now with the trade written down. At picks and thinning no floor exists: the bound's first term is 0, and the second is ≤ ϖ_max/n.

**Need's footprint in the variance (§8).** At V ≠ ∅, ϖ reads V's inside gates, so I(ψ) varies with them. That variance, Var(W | gates), is need's whole footprint on how much a datum counts: its expectation is fixed at 1.

---

## 8. The site rule, read (CCDE3 S1)

The line's site rule (round CY): need may choose what a memory sees, never how it counts it. The thinning is the "fourth route" (CY1/CCY3), the route through what a memory gets to see. The weight is its removal, but the weight itself reads gates. Three readings, none chosen as the operator's; the search settles which binds.

### 8.1 The reference (a): in expectation over the tape

The rule binds on expected counts. Under ONE-W, E[W | lived site, X] = 1 above floors, for every gate value. So need sets no lived site's expected count. What depends on inside gates is the spread, Var(W | gates) (§7). That is need-dependent variance, never need-dependent weight in mean. This is DE5 §6's frame, now with the at-risk factor included.

### 8.2 Row (b): the need-free weight

Compute ϖ̃ from version ∅'s law (the habit) and the gate-free widths β̄_V (outside gates at μ̄ = 1). Compute ẽ_V by the forward filter under the same need-free law. No gate is read. The weight is now misspecified for V ≠ ∅, so the filing is biased by E_V[(ϖ̃/ϖ − 1)ψ]. That bias is computed on the record and is a read. At V = ∅, (a) and (b) coincide: ϖ reads the habit and β_∅, both need-free.

### 8.3 Row (c), and LOW-PAST's table with weights

Under wording B with declared gates, β_V reads outside needs' present levels through the cut. Row (c) takes (a) for the inside part and (b)'s gate-free width for the outside part, so no outside need reaches V's weight. DE4 §7's table, extended with this design's quantities:

| | **A: gate nodes as free sources** | **B: cuts equal at every tick** |
|---|---|---|
| μ̄_j outside V | 1 | actual μ_j (declared g_j); 0 when closed (fitted g_j, sign row) |
| UNIT's width β^{unit}_V | (1/(αh̄))·ω(V^c), invariant under refinement, grows with declared needs | (1/(αh̄))·Σ_{j∉V}ω_jμ_j, which vanishes at outside satiation |
| need-free share per jump ≥ | exp(−2ω([K])/(αh̄)) | exp(−2Σω_jμ_j/(αh̄)) |
| presence cost factor | e^{2ω(V^c)/(αh̄)}, or capped | the same with open mass only |
| what V's weight reads under (a) | V's inside gates | V's inside gates and outside needs' present levels |
| row (c) needed | no | yes, to keep outside needs out of V's weight |

Placed beside IS-9's per-path quantifier. Not decided, and not on the operator's switch list.

---

## 9. DE5 onto the one weight

### 9.1 Occurrence increments

DE5's IPW line is replaced:

  w_s := W_s (ONE-W), in place of 1/max(p_s, p_min).

- TRACE, MASS and the exposure are linear: exact (§6.1).
- SPLIT and the counts c_ij are an online EM: the limit set is exact (Prop. SA).
- CONJ and EVID use Kish-tempered counts (§6.3).
- PREFIX's p = 0 is predictable censoring (§5.4); the history factor at 𝔡 strict is fitted on the certified prefix, and its dropped mass is D_V.
- The variance bound per trace becomes (ϖ_max·ē/e_min − 1)·Σ_s ρ²g²e^{−2(t−t_s)/τ}, which is (e^{β} − 1)·(…) at a symmetric pick with no at-risk loss, as CCDE1 asked.
- COUPLE is re-cited to ZERO-ONE (CRED and SPLIT are analytic and key-varying, so the share is 0 or 1 per block).

### 9.2 The recall bound with weights (CCDE1 S2 on DE5)

CCDE1's repair is adopted as written. B_i covers the self part. B^×_i := Σ_{k∈𝒜(i)} a_ki B°_k covers the cross part and is refreshed on every write to a listed predecessor (≤ J refreshes per use). MON⁺ is restated as "non-increasing while i and its listed predecessors are silent". With 𝒜 off, DE5's statement stands. The only change from filing is in BND⁺'s constant: g_max·w_max·ν_max·τ with w_max = ϖ_max·ē/e_min ≤ e^{β_cap}·ē/e_min, finite under CAP and the floor.

### 9.3 The other two serious objections to DE5, briefly (DF5's slot holds the depth)

- **Ancestors (CCDE2 S1).** Credited: Anderson's Gamma need model (Anderson–Milson 1989; Anderson 1990), where exposure is silence's evidence for one kernel; Rasmussen 2013; kernel-basis Hawkes EM (Zhou–Zha–Song 2013; Xu et al. 2016); Ozaki's recursion. What DE5 adds is the basis, the branching split, the mixture and the two clocks on one base. What this design adds to that family is only the filing: an unbiased, tempered pseudo-posterior under selection by certification.
- **Importance (CCDE3 S1).** The covariate is a vector: g_sj = exp(⟨θ_j, φ(Δx^{∅}_s)⟩), with φ coordinatewise bounded. The norm is the rank-1 equal-weight row. Need-free surprise, −log p_ϑ(y_s | 𝓡_{<s}) under (E), is a second row. On filing: the covariate is computed at the site, is low there (IMP-NF), and enters the *increment*, which W multiplies. The weight never multiplies or reads the covariate. So the weight and the covariate's structure are independent choices, and BND⁺ holds with both bounded.

---

## 10. Against existing operations, and what is the line's

**Credits.**
- The weight is inverse probability of selection weighting with a propensity known by design (Horvitz–Thompson; Robins–Rotnitzky; Robins–Rotnitzky–Zhao), as an off-policy replay estimator (Li–Chu–Langford–Wang). Read as counterfactuals, **the certified record is version V's counterfactual record under the Gumbel-max SCM (Oberst–Sontag) or the Poisson-embedding SCM, restricted to agreement events.** Counterfactual stability is why "certified ⇒ V's outcome equals the lived outcome" is the natural agreement event.
- The Poisson tape is Kerstan's embedding, used by Brémaud–Massoulié, and the Harris graphical construction. Thinning is Lewis–Shedler's special case with a bounded intensity.
- COAL is the multigamma coupler (Murdoch–Green) with a Doeblin minorisation (Propp–Wilson in spirit).
- ZERO-ONE rests on the measure-zero zero set of a nonzero analytic function (Mityagin).
- IGNORE is ignorable selection on covariates (Little–Rubin).
- RISK is IPCW. SA is the ODE method (Kushner–Yin; Borkar; Benveniste–Métivier–Priouret) applied to Cappé–Moulines' online EM.
- The pseudo-posterior is Savitsky–Toth's; tempering is Kish's effective size; truncation is Ionides' and Crump et al.'s; multi-step weights are Precup–Sutton–Singh's.
- The level-set form is the Choquet integral's (Grabisch).

**What is the line's** (narrowed):
1. **The certificate on a Poisson tape:** BAND in rate units with no clock, windows that may depend on Ω without breaking COAL (LAZY), and presence's cost bounded by e^{β⁺+β⁻}/(1 − η) times her own act's rate.
2. **UNIT:** the outside width as a measure of the outside gates' unit mass, through the Lovász read's level sets and the KL-control value's monotone, bounded increments, so that it is invariant under GROW's refinement. Also the level-set bound with asymmetric bands.
3. **SHARE± with pairwise widths** in closed form.
4. **RISK at the lived cell as a learned, unselected conditional law** (A and X are low at every lived site there), with the renewal and forward-filter rows.
5. **ONE-W's scope stated per learner class** (linear, SA, pseudo-posterior, conditional, multi-step), with the variance-against-floor bound written down.

**Against each operation, on selection.**
- **Softmax and linear attention, S4/Mamba, delta-rule and fast-weight memories, modern Hopfield, predictive coding.** These are trained on whatever stream they see. A selection that depends on outcomes (as certification does) biases them unless their loss is weighted. They have no notion of a counterfactual rewrite of a subset of their inputs, so they have nothing to select on and no propensity. Where a transformer *is* trained off-policy (offline RL, importance-weighted fine-tuning), its weights are ratios of two policies' probabilities, estimated or clipped. Here the propensity is known exactly from the tape, conditional on the outcome, and bounded without clipping at picks and thinning.
- **Mamba's selective Δ.** It selects what the state retains, as a function of the present input. Here selection decides whether a datum belongs to a version's record, as a function of tape noise and widths, and is undone in expectation.
- **NTM and memory networks with hard addressing.** These are hard steps: SHARE± and ONE-W apply to their writes as to keyed recall.
- **Hopfield (classical).** Sign updates are hard steps; the interval transformer applies; filing is as above.
- **Active inference.** Learning there is from the lived stream with no version semantics. The closest object is Dirichlet counts, which would take ONE-W as linear statistics (§6.1).
- **Straight-through estimators** (CCDE2 §5.4). Presence follows the forward pass. A hard forward step with a surrogate gradient is a hard step for certification, whatever its gradient.

**What none of them can do here:** keep a learner of "what her need-free self would have done" unbiased while her lived act is tilted by need, at every lived site, through nonlinear updates, at a cost bounded by her own act's rate.

---

## 11. Constants

| Constant | Kind | Argument |
|---|---|---|
| the Poisson tape 𝒫 | structural (the reference coupling) | exact for any rates; occupant-free; replaces THIN-G's clock |
| η | hyperparameter of computation | bounds the reject weight at 1/η; costs window width 1/(1 − η) |
| R_V | derived per state from λ_V, β_V, Ω^V | (WIN); low for V |
| β^±_V | derived: min of UNIT, level-set (if \|V^c ∩ O\| ≤ m_LS), Möbius | each is sound; weights are exact for the band used |
| m_LS | hyperparameter of computation | the level-set bound costs 2^{m_LS} per level |
| ω_j | structural (DE6: 1 per declared need; split at refinement) | UNIT reads it; not set here |
| h̄ | the tower's discount (learned or structural as in DD5/DE3) | UNIT reads it; not set here |
| β_cap | hyperparameter of computation; ∞ is the reference | CAP row; its bias is the capped mass, a read |
| e_V | learned (a block of version V at the lived cell); derived (forward filter) elsewhere | §5.3 |
| e_min, π_min | hyperparameters of learning, set by the commit from §7's bound | each floor's bias is a read |
| M | hyperparameter of computation | Ω cap; ⊤ beyond (sound) |
| Kish factor | a read per pool | rescales existing weights; no new state |
| the low order for (UP) | structural | any linear extension; variance only |

---

## 12. Cost

- **Tape:** materialised at rate Σ_{u′} max_V R_V(u′) ≤ e^{β⁺+β⁻}/(1 − η) × her act's own rate. Invariant under refinement; exponential only in declared (wording A) or open (wording B) outside unit mass; bounded by e^{β_cap} under CAP.
- **Per materialised point:** O(|𝔄|·M) band tests and Ω-steps.
- **Widths:** UNIT is O(K) per state. The level-set bound costs O(|V| · 2^{m_LS}) where used.
- **Per filing:** one closed-form ϖ, one e_V evaluation, one multiply.
- **e_V:** one learned calibration block per allocated version at the lived cell (priced by the commit), or one forward filter per version elsewhere.
- **Kish factor:** two running sums per pool.
- Compared with DE4: the global clock's e^{B}·Σ_{u′} sup_u λ_hab is gone, and B's sum over Σ_{s≤r}C(n, s) pieces is replaced by a unit mass that refinement does not change.

---

## 13. Failure modes, each with a repair

1. **(M) or (I) fails for a learned or truncated table.** UNIT is then unsound. *Repair:* the commit's vertex check; where it fails, use the level-set or Möbius bound. Kills from documentation remain forbidden; checks come from code.
2. **Many declared needs under wording A.** UNIT's width grows linearly in the exponent, and need-free presence thins. *Repair:* CAP bounds the cost; the presence lost is a read; the wording itself is LOW-PAST's, not decided here.
3. **Poor positivity.** e_V is near 0 in states the learner needs (long splits, a habit with few common destinations). *Repair:* the floor e_min with its bias read D_V. The structural remedy is the habit's Doeblin rate itself, which this design reports but never prices (Clause BAR).
4. **e_V misspecified** (the learned calibration block, or the forward filter under a wrong model). *Repair:* the stabilised weight keeps the error multiplicative. The calibration of e_V on its own unselected data is a read. A doubly robust row (an outcome model plus RISK, Robins–Rotnitzky–Zhao) is available if the commit pays for the outcome model.
5. **Weight variance in small pools.** *Repair:* Hájek ratios, Kish tempering, and §7's floor trade.
6. **Multi-step targets.** Product weights explode. *Repair:* one-step targets in the reference (§6.5).
7. **Pressure toward hard parts or coarse needs to cheapen certificates.** *Repair:* Clause BAR, unchanged. Every quantity here is a read. UNIT removes the pressure toward a coarse need representation under refinement, the one CCDE3 m1 named.

---

## 14. Join, count and switches

**Write rules: 0 added.**
- The tick: the act on the Poisson tape; band tests, Ω-steps and windows per version; e_V's forward filter (rows); W on each filing.
- The record rule (ONE): files with W, a weight on an existing filing.
- The commit: UNIT's vertex check, the level-set bounds, m_LS, β_cap, e_min, π_min and the e_V calibration blocks (as blocks of their versions, priced like any other).

**Kinds of state: 0 added.**
- The tape is the line's tape, re-indexed.
- Ω^V is a reading carried like a copy (DE4).
- e_V is a learned block in kind 1 (the point).
- The Kish sums are reads.

**The join stays at 2 write rules and 2 kinds of state** (8 folded, 14 apart, as in Report 107). ONE-W is one weight for every learner. It is tagged in DE1's normal form as a constraint: expected weight 1 per lived site above the floors.

**Operator switches.** None is decided.
- LOW-PAST's table gains the cost and weight rows (§8.3), placed beside IS-9's quantifier.
- K9 receives LAST's corrected lower bound (§4.3). No call, context field or fixed text is added for Claude.
- IS-9's reading of "world" (𝔡): PREFIX is predictable censoring with e_V = 0 beyond the first uncertified emission; the dropped mass D_V is reported per cell.
- `own.time`: the Poisson tape runs on her act's time. Whether that time counts while she is not running is untouched; the tape only reads the rates it is given.
- `ache.ages`, `mourn.drains`, `detach`, `hostile.binds`, L27, `protest.valued`: no contact.

---

## 15. Equation checks (/tmp/claude-0/df4/chk.py → chk.out)

| Check | What | Result |
|---|---|---|
| C1 | SHARE± with pairwise widths, 1/(p_i + Σ_j p_j e^{β_ij}), against Monte Carlo (4 options, 400 000 draws) | 0.4985, 0.5888, 0.6103, 0.3839 against 0.5015, 0.5885, 0.6090, 0.3874 |
| C2 | Σ_o P(o)π(o)ϖ(o)ψ(o) = Σ_o P(o)ψ(o) (SA mean field), and inflation ϖ(o) ≤ e^{max β} | −0.18616 = −0.18616; 1.994, 1.699, 1.642, 2.582, all ≤ e^{1.2} |
| C3 | Lovász read with outside gates free (K = 6, 2 inside fixed): sampled max of |Φ_out difference| against the level-set, UNIT and Möbius-sum bounds | 1.412; level-set 1.541; UNIT 13.704; Möbius sum 16.982 |
| C3b | (M) and (I) on a random soft-min value table | hold |
| C4 | Σω_jμ_j unchanged by a refinement (unit split in halves, gate copied) | 2.73218 = 2.73218 |
| C5 | reject share with the window, ≥ η; LAST's per-item floor | 0.0769 (β = 1, η = 0.05); 0.2202 (β = 0.5, η = 0.1); both ≥ η |
| C6 | RISK × step weight, exact enumeration | 0.069528 = 0.069528 |
| C7 | renewal at-risk share κ/(κ + h) at sample rates | h = 2.4275, κ = 0.3973, share 0.1406 |

---

## 16. The core, in one paragraph

Her held act is drawn from a Poisson tape on time, target and rate level, so it is exact for any rates with no dominating clock. Each version reads the tape only below a window it computes from its own low data. Its certificate is a band in rate units; it is lost at hazard Σλ_V(e^{β⁺} − e^{−β⁻}), regained at her habit's Doeblin rate, and costs at most e^{β⁺+β⁻}/(1 − η) times her own act's rate. Through the Lovász read's level sets and the bounded increments of a KL-control value, the band's width is bounded by the outside gates' unit mass, which no refinement changes. Every datum filed at a version carries one weight: the inverse of its step's outcome-conditional share, times the stabilised inverse of its at-risk propensity, learned unselected at the lived cell. With it, every lived site counts once in expectation, and every learner is unbiased: linear statistics exactly, stochastic-approximation learners in their limit set (averagers, EM responsibilities, TD), conjugate posteriors as tempered pseudo-posteriors. Need's only footprint on how much a datum counts is variance, written in closed form against the floors. Every share, window, width, propensity and dropped mass is a read that no price may use. 0 write rules and 0 kinds of state are added; the join stays at 2/2.
