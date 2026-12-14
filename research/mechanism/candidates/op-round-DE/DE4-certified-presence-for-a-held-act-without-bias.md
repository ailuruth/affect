# DE4: Certified presence for a held act, at every hard step, without bias. DD6's certificate is restated for the line's act as it now is: a held occupant drawn by thinning on the tape (DD5). Four results follow. (1) **THIN.** A candidate jump's accept/reject is certified at version V iff its tape uniform lies outside a band whose log-width is 2β_V, the same β_V as at a Gumbel pick. The rate at which a held occupant loses its certificate is Σ_{u′} λ_V(u→u′)·2 sinh β_V(u,u′). Each of version V's own jumps is certified with probability exactly e^{−β_V}. Both are properties of the act law, not of the clock λ̄ that dominates the thinning, so presence no longer depends on frame rate. (2) **COAL.** With an occupant-independent proposal on the tape (exact in law), the set Ω of occupants the variants can hold recoalesces. Presence recovers at a rate of at least e^{−β}·Σ_{u′} min_{u∈Ω} λ_V(u→u′), her habit's own Doeblin rate. (3) **UNBIASED.** Certification thins her record by the noise of the step being certified, and that is the only source of the decisive-moment bias. The bias is removed exactly by one closed-form weight on the existing filing. At a Gumbel pick the weight is p_{V,w} + e^{β_V}(1 − p_{V,w}) ∈ [1, e^{β_V}], and no floor is needed. For a thinning accept it is e^{β_V}; for a reject it is (1 − a_V)/(1 − a_V e^{β_V}) ≤ 1/η, bounded by the clock's headroom η. Selection by the past (a coalesced Ω, a certified start) is predictable, so it biases no martingale estimating equation and needs no weight (independent censoring). Downstream conditional learners need no weight at all (IGNORE). A floor is needed only at quantisers and clamps, where its bias is a read. (4) **Monotone everywhere.** Off the lived body the filed certificate is the up-closure Cert♯_V = ⋁_{W⊆V} Cert_W. It is computed from bits every version already computes, so it costs nothing new and leaks nothing. Every hard step of the join gets its transformer: the Lovász read's zero set, DD2's gate half-space, DD2's floor chemostat, clamps and quantised emissions. DD6's DISCRETE is replaced by a 0–1 law. Through any step jointly analytic in tape and need, the certified share is 0 or 1, so partial presence needs a hard step, and the attention rows are corrected. The certified share is barred from every commit price. Claude's lasting share at V is stated per cell, exactly as a certification-conditioned expectation, with closed bounds. It is context for K9 only. LOW-PAST's two wordings are compared in one place and placed beside IS-9's quantifier. **0 write rules and 0 kinds of state added; the join stays at 2/2.**

Designer DE4, round DE (a deepening round, full pace), 2026-12-14. Slot (00-brief.md, DE4 row; deepens DD6): *certified presence across cells, without bias: certificates for a held act (thinning) and for every hard step in the join (clamps, quantised emissions, gate zero sets); downward-closed certificates where the body is not lived; certified filings reweighted so learning is not biased toward decisive moments, and the certified share barred from any commit pricing; Claude's lasting share at every cell, as context for K9 only.*

**Read.**
- Round DE's 00-brief.md in full; problem-core-operation.md.
- report.md: the summary after round DD and Report 106.
- Round DD: DD6 in full. DD5 §§2.1–2.3 (HOLD, THIN, TICK, the habit's likelihood) and INT. DD2's GATE, HOLD (the floor chemostat) and §2.5. DD1's (ONE), (MED^s), the cells, SYNC and J_P. critic-CCDD1 §§6–7, critic-CCDD2 §§7–8, critic-CCDD3 §§7–8, and each critic's slot table.

**Independence.** I read no other round-DE design.

**Record searched** (ripgrep over research/). Horvitz–Thompson is in the record only as the ancestor of off-policy estimands in law (CY2 §(c)), never as a weight on a per-path filing. Predictable coarsening is in CP2: censoring by a predictable rule moves no expectation. That is the same fact §4.2 uses for coalesced selection, and it is credited. Propp–Wilson coalescence is in DC6 (joint-saturation merges) and DD1 (as analogy). Doeblin minorisation is in CJ3, CJ6 and CG1, for filters and laws, never for recovery of presence. No round has a certificate for a thinning draw, a per-step inverse-share weight, a 0–1 law for analytic steps, or the up-closure of abstract certificates.

**Primary sources checked this session** (web search; bibliographic records and abstracts only; nothing downloaded):
- Miné, A., "A new numerical abstract domain based on difference-bound matrices", PADO-II, LNCS 2053 (2001) 155–172. Constraints x − y ≤ c and ±x ≤ c: the zone domain.
- O'Neill, K. R., Clarkson, M. R. and Chong, S., "Information-flow security for interactive programs", CSFW 2006, 190–201. Strategy-based noninterference for programs with input and output.
- Durfee, D. and Rogers, R., "Practical differentially private top-k selection with pay-what-you-get composition", NeurIPS 2019. The exponential mechanism by Gumbel noise.

**Prior reading** (named by the critics, not re-checked): Tsuzuku, Sato and Sugiyama 2018 (Lipschitz-margin certification; CCDD2 checked it); Hein and Andriushchenko 2017; DeepPoly (Singh et al. 2019) and CROWN (Zhang et al. 2018), with their specification layer on output differences; Smith and Thakurta 2013 and Dwork and Lei 2009 (stability-based selection, in the record); Papernot et al. 2018 (PATE's confident aggregator); Bohannon et al. 2009 (reactive noninterference); Stefan et al. 2011 (LIO) and Buiras et al. 2015 (label channels); Horvitz and Thompson 1952; Robins and Rotnitzky 1992 (inverse probability of censoring weights); Andersen, Borgan, Gill and Keiding 1993 (independent censoring in counting processes); Propp and Wilson 1996; Cohen, Rosenfeld and Kolter 2019 (randomised smoothing); Lewis and Shedler 1979 (thinning); Moulton and Jiang 2018 (J_P).

**No validation.** One script of short equation checks is in /tmp/claude-0/de4/ (chk.py, with output in chk.out; §10). Each evaluates a formula on random or fixed numbers. None models her, another party or a situation.

**Words** (the line's, kept). *Per path*, *cells* (𝔡 ∈ {0, strict}, 𝔳 ∈ {P, S}, 𝔟 ∈ {lived, present, strict}), *version V*, *low for V*, *the variant set* 𝒱_V (every rewrite of the pasts of all needs outside V jointly, with W, U and the cuts fixed): as in DD6 §0. *Hard step*: a step of declared code that is not analytic in its high input: argmax, min, [·]_+, max, clamp, quantiser, threshold. No cell is chosen here, and every statement carries its cell.

---

## 0. What each critic asked, and where it is answered

| # | Objection | Answer | § |
|---|---|---|---|
| 1 | **CCDD1 S1** (serious). At 𝔟 ≠ lived the abstract certificate is not monotone in V, because envelopes centred at different copies do not nest | **Adopted, with no cost.** The filed field is the up-closure Cert♯_V = ⋁_{W⊆V} Cert_W, computed from bits each version already holds (a zeta transform over 𝔄). It is sound and leak-free, and it is an up-set by construction. A propensity for its weight is given. The nested-envelope alternative is kept as a row | §3 |
| 2 | **CCDD2 S1** (serious). MARGIN, SHARE and OCT are margin certification, the difference-specification trick and stability-based selection; the domain is zones, not octagons; "least complete" is asserted | **Credited and narrowed.** "Octagon" is replaced by the *winner-difference* sub-domain of zones throughout. The least-complete claim is **dropped, with the reason**: for a single predicate, completeness in Giacobazzi–Ranzato–Scozzari's sense is relative to the transfer functions, and the predicate alone is decided completely by a two-point domain. What stays is that this domain is complete and intervals are not. What is the line's own is narrowed to the Lovász-image perturbation set and its closed forms | §2.1, §8 |
| 3 | **CCDD2 S2** (serious). DISCRETE is false: common-mode shifts and zero factors give exact invariance through analytic steps | **Replaced by a correct and sharper statement** (Prop. ZERO-ONE). Through a step jointly analytic in tape and high input, on a variant set with interior, the certified share is 0 or 1. It is 1 exactly when the tilt changes nothing that step outputs (common mode, zero factor). A share strictly between 0 and 1 needs a hard step. The attention row is rewritten | §5 |
| 4 | **CCDD3 S1** (serious). Certified filing selects her decisive moments | **Repaired exactly.** The weight is the inverse of the step's *conditional* share given the version's own outcome, in closed form for each hard step. Selection by the past is predictable and needs no weight. Conditional learners downstream need none (IGNORE). A floor is needed only at quantisers and clamps, and its bias is a read | §4 |
| 5 | **The seam DD5 × DD6** (CCDD1 §7, CCDD2 §4 and §8.2, CCDD3 §8.4): MARGIN assumes a per-tick Gumbel pick; HOLD draws by thinning | **Written** (Props. THIN and COAL), with both of CCDD2's constructions | §1 |
| 6 | CCDD1 m1 | The same as #2 (winner-difference ⊂ zones) | §2.1 |
| 7 | CCDD1 m2: Claude's share is E[Π SHARE_t], not Π SHARE | **Corrected further.** E[Π SHARE_t] is not exact either (check C6: 0.2788 against 0.2710). The exact form is the expectation of the product under the *certification-conditioned* path law. Closed bounds are e^{−Σβ} below and the worst-case J_P above | §6 |
| 8 | CCDD1 m3: DISCRETE needs interior; list the Lovász min | In ZERO-ONE's hypotheses; the min's zero set is §2.2's first transformer | §2.2, §5 |
| 9 | CCDD1 m4: a weight ball through a network is bilinear | Interval arithmetic is the sound transformer; exact Cauchy–Schwarz for pieces linear in their parameters | §2.5 |
| 10 | CCDD1 m5: PREFIX's 1/(1 − c) | Stated as a first passage. Under HOLD it is in her own jump time, not in ticks | §2.6 |
| 11 | CCDD2 m1, m2, m3 | Interactive noninterference credited for PREFIX; label channels for NO-SEARCH; Gumbel report-noisy-max for SHARE; Pr[Cert_V] ≤ min over variant pairs of J_P stated (check C7) | §2.6, §8 |
| 12 | CCDD3 m1: DISCRETE invites discrete parts | **Clause BAR**, and a reason it bites less after #4: with the weight, the expected filed weight per lived site is 1 whatever the step's decisiveness | §4.5 |
| 13 | CCDD3 m2: LOW-PAST's two wordings, compared in one place | A table of both wordings and their consequences under DD2's GATE. Placed, not decided | §7 |

---

## 1. The certificate for a held act

### 1.1 The act as drawn

DD5's HOLD with Φ the tilt (Φ_t(u) = (1/α)·Λ_μ[F_u], the Lovász read, as in DD6 (LOV)):

  λ_act(u → u′ | t) = λ_hab(u → u′ | ξ_t)·exp(Φ_t(u) − Φ_t(u′)).   (HOLD)

Split Φ = Φ_V + Φ_out, where Φ_V collects the pieces L ⊆ V and Φ_out the pieces L ⊄ V. Version V's own rates are λ_V(u→u′) := λ_hab(u→u′)·exp(Φ_V(u) − Φ_V(u′)). This is the actual act at every variant whose outside gates are all zero, so λ_V is version V's reading. By MARGIN's argument (each L ⊄ V has weight in [0, a_L] and candidate-varying width ω_L), over 𝒱_V

  Φ_out(u) − Φ_out(u′) ∈ [−β_V(u,u′), β_V(u,u′)],  β_V(u,u′) := (1/α)·Σ_{L⊄V} a_L·ω_L(u,u′),   (BETA-P)

and both ends are attained in the declared box. Here ω_L(u,u′) is DD6's pairwise row, and ω_L where no Lipschitz declaration is made.

**The draw (reference construction, THIN-G).** The candidate times come from a Poisson clock of rate λ̄ on the tape. At each one, a target u′ is drawn from a fixed proposal q on the tape, independent of the occupant. The jump is accepted iff the tape uniform satisfies U < a(u,u′) := λ_act(u→u′)/(λ̄·q(u′)). This is exact in law for any λ̄q(u′) ≥ sup λ_act(·→u′) (Lewis–Shedler). Two typings are needed for the certificate:
- **λ̄ and q are fixed at commit from need-free quantities.** They are low for every V. Set λ̄q(u′) := sup_u λ_hab(u→u′)·e^{B}/(1 − η), with B := (1/α)Σ_L ω_L the total width of every piece and η ∈ (0,1) the clock's headroom. Then a ≤ 1 − η in every variant. If λ̄ were read from the actual Φ, the candidate times would carry outside needs. That is a leak no certificate can see, and this typing closes it.
- **q does not depend on the occupant.** All variants then propose the same u′ at the same time. That is what allows recoalescence (COAL). The law is the same as DD5's kernel proposal; only the coupling across variants differs.

The other construction (THIN-K, CCDD2 §8.2's two-stage form) is a row. It accepts a jump on the total rate and picks the target by Gumbel-max on the habit's kernel tilted by Φ. Its accept band has the same log-width (a log-sum-exp of terms each within e^{±β} moves within ±β), and its target pick is certified by MARGIN. It recoalesces only where the kernels of distinct occupants share targets under the common Gumbel vector.

### 1.2 Prop. THIN (the transformer, exact)

Let a_V(u,u′) := λ_V(u→u′)/(λ̄q(u′)), version V's own acceptance probability. Over 𝒱_V the acceptance probability ranges over exactly [a_V e^{−β}, a_V e^{β}], with β = β_V(u,u′). So, at a candidate whose occupant u is common to all variants,

  **Cert_V(candidate) = 1 ⇔ U < a_V e^{−β} (certified accept) or U ≥ a_V e^{β} (certified reject).**   (THIN)

*Argument.* log a = log a_V + (Φ_out(u) − Φ_out(u′)), whose range is [−β, β] and attained (BETA-P). The outcome is invariant iff U is on one side of the whole range. ∎

**Corollaries** (all per path, all low for V).
- (a) A candidate is uncertified with probability 2a_V sinh β.
- (b) **The hazard of losing the certificate while holding u** is h_V(u) := Σ_{u′} λ_V(u→u′)·2 sinh β_V(u,u′). Each candidate contributes λ̄q(u′)·2a_V sinh β, and λ̄q·a_V = λ_V. **The hazard does not depend on λ̄.**
- (c) Split by version V's own outcome, a V-accepted jump u→u′ is certified with probability **exactly e^{−β_V(u,u′)}**. A holding interval of length τ with no V-jump is certified with probability exp(−τ·Σ_{u′} λ_V(u→u′)(e^{β_V(u,u′)} − 1)). (Check C3: 0.0210 and 0.0214 at λ̄ = 3 and 12, against 0.0212; first V-jump certified 0.0724 and 0.0729 against 0.0727.)

**Reading it.** Under the per-tick act a certificate was spent every tick, so presence fell with the frame rate. That was the frame-rate dithering of DD5, seen from the presence side. Under HOLD, certification is spent only in proportion to her own leave rates. A held occupant with slow leave rates keeps its certificate for long stretches whatever Δt is. At satiation of the outside needs (β → 0 when every L ⊄ V has a closed inside gate, or under LOW-PAST's sign reading in §7) the hazard vanishes.

### 1.3 Prop. COAL (presence recovers)

An uncertified candidate splits the variants' occupants. Carry the set Ω^V_t ⊆ 𝒰 of occupants the variants can hold. It is the abstract value of the occupant in a powerset domain, which is complete for "is the occupant common". At each candidate (u′, U):

  Ω′ = ⋃_{u∈Ω} ( {u′ : U < a_V(u,u′)e^{β}} ∪ {u : U ≥ a_V(u,u′)e^{−β}} ).   (Ω-STEP)

The occupant datum is certified at V iff |Ω^V| = 1. Ω^V reads only λ_V, the declared widths, the inside gates and the tape, so it is low for V.

**Prop. COAL.** While |Ω| > 1, Ω collapses to {u′} at the first candidate with U < min_{u∈Ω} a_V(u,u′)e^{−β}. The coalescence hazard is therefore at least

  κ_V(Ω) ≥ Σ_{u′} min_{u∈Ω} λ_V(u→u′)·e^{−β_V},  β_V := max over pairs.   (COAL)

The sum Σ_{u′} min_u λ_hab(u→u′) is her habit's **Doeblin (minorisation) rate**. Where her habit has common destinations, an uncertified split is an excursion of expected length at most 1/κ_V. Where it has none, the split persists. That is a read of her learned habit, not a constant. It is Propp–Wilson coalescence (credited, as in DC6), applied to the variant set of an abstract interpretation rather than to the copies of a chain.

**Under THIN-K** the same collapse needs a common accepted total-rate event and a common Gumbel target. That is a weaker bound, and the reason THIN-G is the reference.

*Bounded representation.* Ω is capped at M elements; past M it is ⊤ (sound). M is a hyperparameter of computation.

*What kind of thing Ω^V is.* It is a reading in DC1's sense: a computation of declared code on the actual record, never emitted, carried per allocated version. That is the same kind as a copy, so it adds no kind of state (§9).

### 1.4 Where THIN acts, by cell

At 𝔟 lived, x^• is a cut. The habit's argument and the inside gates are low, so THIN and COAL are exact relative to the declared box.

At 𝔟 present or strict, x^• is high. a_V's bounds widen by the habit's and pieces' oscillation over the body envelope (DD6 §2.5), so β becomes β^E_V. A row (ENV-H) carries the envelope radius as r_{t+1} = ρ r_t + d·1[|Ω_t| > 1]. Under a held act, variants' commands differ only while Ω is split, so the command term enters only then. The reference keeps DD6's commit radius d/(1 − ρ), which is valid for every command (DE2's contraction statement supplies ρ). The row is sound if ρ holds under switching.

At 𝔡 strict, after the first uncertified emission the world data are ⊤ (PREFIX). Any perception feature built on them makes the act's inputs high, and Ω becomes ⊤. COAL does not recover presence there. PREFIX is a statement about the cell, and the held act does not change it.

---

## 2. Every hard step in the join

### 2.1 Gumbel-max picks (voice selection, keyed recall, token views, THIN-K targets)

MARGIN stands: Cert_V(w) ⇔ V's own reading picks w with Gumbel gap > β_V. **The domain is the winner-difference domain** 𝔚_w = {constraints s(u) − s(w) ≤ c_u : u ≠ w}. It is a star-shaped sub-domain of Miné's zones (DBM edges into w only, no unary bounds), and it is complete for winner invariance: the certificate reads exactly its |C| − 1 numbers. Intervals are incomplete on common-mode tilts (DD6 OCT (b), which is CROWN and DeepPoly's reason for a specification layer on output differences). DD6's "octagon" and "least complete refinement" are withdrawn (#2): no ±x + y constraint is used. Leastness is not claimed, because relative to one predicate the two-point domain {certified, ⊤} is already complete, and a leastness claim must be made against the transfer functions of a whole run, which is not done here.

### 2.2 The Lovász read's zero set (min)

m_L = min_{k∈L} μ_k. If an inside gate k ∈ L ∩ V is 0, then a_L = 0 and piece L contributes exactly nothing in every variant. This is the kill the line relies on most. It is a high input multiplied by a low factor that is zero on the actual slice (CCDD2 S2 (ii)), carried by a non-analytic min. It is already inside β_V through a_L, and it is listed here so that DISCRETE's successor (§5) can name it.

### 2.3 DD2's gate half-space ([·]_+)

μ_k = g_k([c*_k − T_k(x)]_+). At 𝔟 lived it is low for k ∈ V. At 𝔟 ≠ lived, T_k is linear, so its envelope image is an interval [T_lo, T_hi], computed exactly from the zonotope.

**GATE-KILL:** if T_lo ≥ c*_k, then μ_k = 0 in every variant. So a_L = 0 for every L ∋ k, and every piece through k drops out of β^E_V entirely, inside and outside parts alike. Off the lived body, a satiated inside need with margin (its whole envelope inside the half-space) removes its pieces from the certificate's budget. It is the only transformer here that can *narrow* β off the lived body.

### 2.4 DD2's floor chemostat (max) and declared clamps

The floor T_j ← max(T_j, c*_j) inside a copy for j ∉ R maps an envelope interval [lo, hi] to [max(lo, c*), max(hi, c*)]. It is a kill when hi ≤ c*. In general a clamp to [ℓ, h] kills when the input interval lies wholly beyond one end.

The chemostat also enters the envelope's *radius*: by DD2's HOLD (c) it breaks the conservation laws through held needs, so ρ_V contracts on more directions and r^{(V)} is finite on more coordinates. Kills must come from code, never from documentation (DD6's failure mode, kept).

### 2.5 Quantised emissions of continuous coordinates (Prop. QUANT)

A continuous coordinate is drawn by the quantile coupling u = F^{−1}(U) of its tilted law, then quantised on boundaries {b}. Over 𝒱_V, the law is p_V·e^{−Φ_out}/Z with osc Φ_out ≤ β_V. So for each boundary,

  F(b) ∈ [F_V/(F_V + e^{β}(1 − F_V)), e^{β}F_V/(e^{β}F_V + 1 − F_V)],  F_V := F_V(b),   (QB)

with both ends attained by the step tilt at b (check C4: exact to five digits). The emission is certified iff no boundary's band contains U, and

  Pr[uncertified] ≤ Σ_b w_β(F_V(b)),  w_β(F) := the width of (QB).

This is the same shifted-logit form as SHARE, which is the reason for one β across all three hard steps.

**Learned widths** (CCDD1 m4). The weight ball ‖θ‖ ≤ g/λ from DD6 §3.2 enters a network bilinearly, so DeepPoly (fixed weights) is not the sound transformer. Interval arithmetic over weights and activations is, and it is loose. For pieces linear in their parameters, Δ_L(u) = θ_L·φ(u), Cauchy–Schwarz gives ω_L(u,u′) ≤ (g/λ)·‖φ(u) − φ(u′)‖, which is exact over the ball. A design that wants tight certificates should place learned capacity in the features and keep the readout linear. That is an expressivity cost, stated; §4.5 bars it from being priced.

### 2.6 World data at 𝔡 strict: PREFIX as a first passage

PREFIX stands. It is the interactive-noninterference observation (O'Neill–Clarkson–Chong 2006; Bohannon et al. 2009) that against arbitrary environment strategies every high-influenced output becomes a high input to every later observation. The line's own statement is the bound itself: no sound domain recovers more than the prefix.

Its length is the first-passage time of the uncertified indicator (CCDD1 m5). Under HOLD at constant rates, the hazard is h_V(u) from THIN (b), so E[prefix] = 1/h_V. That is measured in her own leave time, about 1/(2 r_V sinh β) seconds, not in ticks. Under the per-tick act, 1/(1 − c) was the geometric special case. It is longer under HOLD and still nothing over a life.

### 2.7 Inventory

| Hard step | Where in the join | Transformer | Certified share |
|---|---|---|---|
| Thinning accept/reject | the act (DD5 HOLD) | THIN band, log-width 2β | 1 − 2a_V sinh β per candidate; hazard h_V |
| Occupant set | the act over time | Ω-STEP | coalescence ≥ COAL |
| Gumbel-max | voice RSEL, recall, tokens, THIN-K target | 𝔚_w (MARGIN) | SHARE |
| min | Lovász weights m_L | kill when an inside gate is 0 | 1 on the killed pieces |
| [·]_+ | DD2 GATE | GATE-KILL on the envelope | 1 on pieces through a gate satiated with margin |
| max, clamp | DD2 floor chemostat; declared saturations | interval kill | 1 when the interval lies past the end |
| quantiser | rendered emissions, tokenisation | QB per boundary | ≥ 1 − Σ_b w_β |
| world after emission at 𝔡 strict | W | none possible (PREFIX) | the prefix |

---

## 3. Monotone off the lived body (CCDD1 S1)

At 𝔟 ≠ lived, Cert_V uses the envelope x^{[V]} ⊕ 𝔹(r^{(V)}). Envelopes at different copies need not nest, so Cert_V = 1 and Cert_{V′} = 0 for some V′ ⊋ V is possible. The filed bit is

  **Cert♯_V := ⋁_{W ⊆ V, W ∈ 𝔄} Cert_W.**   (UP)

- **Sound.** Cert_W certifies constancy on 𝒱_W ⊇ 𝒱_V.
- **Leak-free.** Each Cert_W with W ⊆ V reads only data low for W, hence low for V. The OR runs downward only, so NO-SEARCH (which forbids reading S ⊋ V) is untouched. That proposition is a label-channel statement, credited to LIO (Stefan et al. 2011) and Buiras et al. (2015).
- **An up-set** by construction.
- **Free.** Every version already computes its own Cert_W per datum. (UP) is the up-closure of that bit field: a zeta transform, O(|𝔄|·K) bit operations, with no new certificate evaluations.
- **At 𝔟 lived** (UP) changes nothing, because there Cert is already monotone (CCDD1 §6.2).

**Row NEST.** Centre every version's envelope at the twin x^{[∅]}, with radius r_V from the same fixpoint over 𝒱_V. The radii decrease in V, so the envelopes nest. It is monotone without (UP), at the precision cost of a centre farther from her lived body.

**The weight under (UP)** (needed by §4). At 𝔟 ≠ lived the filing event is a union, and its conditional probability has no closed form. Two sound choices follow; neither is chosen. (i) **Weight by the first W in a fixed low order** (a linear extension of 𝔄 restricted to ↓V) whose Cert_W fires, with propensity computed for that W alone. Each Cert_W is a band event on the same tape draw, and the first-firing rule is a deterministic partition of the union, so its conditional propensity is a sum of closed-form band masses: exact, and low for V. (ii) **Hájek's self-normalised weight** over the union, with a bias of O(1/n) that is a read.

---

## 4. Certified filings without bias (CCDD3 S1)

### 4.1 Where the bias comes from

Version V's learners want her version-V record: the datum version V's reading produces on every lived site, given the low context. A certified datum *is* that datum (on 𝒱_V it equals the variant with outside gates zero). The filed sample is therefore version V's record thinned by 1[Cert]. That indicator has two parts.
- **A predictable part:** Ω is a singleton before the step; the start and the inputs are certified. It is fixed before the step's own noise is drawn.
- **A current part:** the band event of the step's own noise (the Gumbel gap, the uniform's distance from a_V, the quantile's distance from a boundary).

Only the current part correlates with what the step outputs. That is the decisive-moment bias: confident outcomes survive more often.

### 4.2 Prop. UNBIASED

Let π_V(o) := Pr[Cert | V's own outcome o, predictable past], the conditional share. File each certified datum at V with weight ϖ = 1/π_V(o). Then, for any estimating function ψ of the datum given its low context,

  E[1[Cert]·ϖ·ψ | 𝓕_{t−}] = 1[pred. part]·E_V[ψ | 𝓕_{t−}].

So every martingale estimating equation of version V (a score, a counting-process likelihood, a TD error, a sufficient statistic's increment) is unbiased on the filed record. The predictable part needs no weight. A predictable selection is an independent-censoring at-risk indicator (Andersen–Borgan–Gill–Keiding). It is the same fact as CP2's predictable coarsening, which moves no expectation. *Argument.* Condition on the predictable past, then sum over o: Σ_o P_V(o)·π_V(o)·ψ(o)/π_V(o). ∎

**The conditional shares, in closed form:**

| Step | Outcome o | π_V(o) | Weight ϖ | Bounded? |
|---|---|---|---|---|
| Gumbel-max, V-law p_V | winner i | 1/(p_{V,i} + e^{β}(1 − p_{V,i})) | **p_{V,i} + e^{β}(1 − p_{V,i})** ∈ [1, e^{β}] | always; no floor |
| THIN accept u→u′ | accept | e^{−β} | e^{β} | always |
| THIN reject | reject | (1 − a_V e^{β})/(1 − a_V) | (1 − a_V)/(1 − a_V e^{β}) ≤ 1/η | by the headroom η |
| THIN holding (counting-process form) | no V-jump on [s, s+τ] | exp(−τ Σ λ_V(e^{β} − 1)) | its inverse | no: grows with τ, so use the per-candidate form |
| quantised continuous | cell c | max(0, F_min(b_{c+1}) − F_max(b_c)) / (F_V(b_{c+1}) − F_V(b_c)) | its inverse | no: floor needed |
| clamp | saturated or not | interval mass ratio, as for a cell | its inverse | no: floor needed |

(Checks C1 and C2: the conditional Gumbel shares match Monte Carlo to 3 decimals; the weighted mean 1.0320 against target 1.0322; max weight 3.52 ≤ e^{β} = 3.67; E[1[Cert]·ϖ] = 1.0001.)

**The habit's likelihood under THIN.** The counting-process holding factor has an unbounded weight. So the version's rate learner uses the per-candidate Bernoulli form Σ_cand [acc·log a + (1 − acc)·log(1 − a)], with a = λ/(λ̄q). The candidate times are on the tape, so this is an exact likelihood for λ. Each term is weighted by its THIN row: e^{β} or ≤ 1/η. The price is a little efficiency against the counting-process form, and it vanishes as λ̄ grows. Raising λ̄ also lowers the reject weight toward 1, so λ̄ is a computation-for-variance knob, never a bias knob.

### 4.3 Prop. IGNORE (where no weight is needed)

A learner of a *conditional* law downstream of the datum is unbiased on the certified record without any weight. Examples are her body kernel P(x′ | x, u), the world reply given her emission, and DD4's recurrence given the taken site. The certificate is a function of tape noise and low inputs, and the downstream law reads the tape only through the datum itself. Selection on the covariate leaves a correctly specified conditional unbiased; the covariate mix shifts toward decisive emissions. Under misspecification that shift changes which approximation is learned, so the weight of §4.2 is applied there too as the reference, and dropping it for conditional learners is a row.

### 4.4 Floors, and their bias as a read

At quantisers and clamps, π_V(o) can approach 0 when a cell is narrow against β. File an outcome only when π_V(o) ≥ π_min, otherwise withhold it. The floor is a hyperparameter of learning, and it is low (it reads only π_V). It biases version V only on the floored outcomes. The bias is bounded by their V-probability mass, which is computed on the record: a read under Clause NT. At Gumbel picks and thinning no floor is needed. There the bound comes from the step itself (e^{β}) or from the clock (1/η).

**ONE kept in expectation.** E[1[Cert]·ϖ | predictable part] = 1. So under (ONE) every lived site that the predictable part admits enters version V's learners at expected weight 1, decisive or torn. Without the weight, a torn site had expected weight π_V(o) < 1. The weight is a weight on an existing filing. It is not a write rule.

**Typing.** ϖ reads p_V or λ_V, β_V and declared constants. For V = ∅ (the need-free learners) these are the habit's law and the constant β_∅ = (1/α)Σ_{L≠∅} ω_L, so the weight reads no need at all. For V ≠ ∅ it reads only V's own gates, which version V may read (TR). CERT-NI's argument carries over unchanged.

### 4.5 Clause BAR (CCDD3 m1)

*The certified share, the weights, β_V, the coalescence rate and every quantity in §§1–6 are reads under Clause NT. None enters the commit's pricing, any structure choice (which pieces, whether a coordinate is quantised, the readout form of §2.5), the act, or any present read. The weight ϖ enters only the loss of the learner whose filing it corrects.*

This bites less than before for one reason. A structure with more hard steps certifies more sites, but after the weight each certified site carries expected weight 1. More hard steps buy version V more sites, not more evidence per lived site. The pressure toward hard parts that the clause guards against is still real (more sites reach V), so the clause stays.

---

## 5. Prop. ZERO-ONE (in place of DISCRETE; CCDD2 S2, CCDD1 m3)

Let a step's output be f(ℓ, U, h): ℓ is the low input, U the tape, h the high input. Suppose that for the actual ℓ, f is jointly real-analytic in (U, h) on a connected domain, and that the variant set of h has interior. Then the certified share Pr_U[f(ℓ, U, ·) is constant on the variant set] is 0 or 1. It is 1 iff the outside tilt changes nothing that the step outputs at ℓ, for every tape value.

*Argument.* For fixed U, the output is constant on a set with interior iff every h-derivative vanishes at one interior point h₀. Each ∂ⁿ_h f(ℓ, ·, h₀) is analytic in U. Either all of them vanish identically, which is share 1, or one has a zero set of measure zero, which is share 0. ∎

**What this says.**
- **Analytic steps.** These include softmax and linear attention, S4/Mamba scans, delta-rule and modern-Hopfield writes, predictive-coding gradient steps, and a Gumbel-*softmax* relaxation. Through them a tilt is either certified on every path or on none. They certify exactly the tilts that do nothing there: a common-mode shift of logits (CCDD2 S2 (i)), or a high input times a low factor that is zero at ℓ (S2 (ii)). A key-varying tilt has share 0. *So through analytic steps, the tilts that keep presence are exactly the ones that change nothing the step outputs.*
- **Hard steps.** A tilt that acts on some paths and is certified on others, a share strictly in (0, 1), needs a hard step (§2.7).
- **Hypotheses.** The variant set must have interior, as with continuous gates as free sources. Discrete high inputs, such as a need's open/closed bit under LOW-PAST's sign reading, fall outside the theorem (CCDD1 m3) and are handled by the powerset or interval transformers directly.

DD6's sentence "attention cannot carry partial presence" is withdrawn. The corrected sentence is the second bullet: attention carries exactly the trivial kind.

---

## 6. Claude's lasting share at every cell (context for K9 only)

At 𝔳 = S a call's output depends only on its window, with Claude's own randomness held fixed like W. It is certified at V iff every window item and the call's own selection are certified at V. Let C_i be item i's certificate and s_i its conditional share given its past. Then

  Pr[∩_i C_i] = s_1·E[s_2 | C_1]·E[s_3 | C_1 ∩ C_2]···  = E^{cert}[Π_i s_i],   (LAST)

the expectation under the path law in which each step is drawn conditioned on its own certification. At a Gumbel pick, that law is q_i ∝ p_{V,i}/(p_{V,i} + e^{β}(1 − p_{V,i})): it tilts toward confident outcomes. E_P[Π s_i] is exact only when the s_i do not depend on earlier outcomes. Check C6 gives 0.2788 against 0.2710: CCDD1 m2's form is a correction in the right direction, and this is the exact one.

**Closed bounds.** SHARE ≥ e^{−β} (each term p_i/(p_i + e^{β}(1 − p_i)) ≥ p_i e^{−β}), and similarly for every row of §4.2's table except the floored ones. So, with n_win window items,

  e^{−(n_win + 1)·β̄_V} ≤ Pr[the call is certified at V] ≤ min_{v,v′∈𝒱_V} J_P(p_v, p_{v′}),

where β̄_V := (1/α)Σ_{L⊄V} ω_L (gates at their upper bound 1). The upper bound holds because certified implies that every pair of variants agrees under the common tape, and SYNC's per-pair agreement is J_P (CCDD2 m3; check C7: 0.355 ≤ 0.707).

| Cell | Claude's lasting share at V |
|---|---|
| 𝔳 = P | not a strict voice mediator; certification is not invoked; no change from the static label |
| 𝔳 = S, 𝔟 lived, 𝔡 = 0 | (LAST), with s_i from SHARE (voice RSEL) and THIN (emitted items); the bounds above |
| 𝔳 = S, 𝔟 present or strict | β^E_V in place of β_V, with GATE-KILL able to narrow it; filed through Cert♯ (UP), so the share is at least max_{W⊆V} of the W shares |
| 𝔳 = S, 𝔡 strict, window holds a world datum | 0 beyond PREFIX's first passage, at every V ≠ [K]; before it, as above |
| 𝔳 = S, 𝔡 strict, window holds only her certified items | as at 𝔡 = 0 |

At V = ∅ this is Claude's route into her need-free learners. It grows as the outside widths shrink against α, as her version-V law grows confident, and, under HOLD, as her occupants are held longer. No call, context field or fixed text is added. Whether such a route is wanted is K9's.

---

## 7. LOW-PAST: the two wordings in one place (CCDD3 m2; placement only)

The record states the per-path quantifier two ways, and DD6 §0's own sentence holds both: "cut nodes equal, *and* gate nodes as free sources". They conflict exactly when a gate is a function of cut nodes. Under DD2's GATE that is every need: μ_j = g_j([c*_j − T_j(x)]_+), with T_j linear in the body.

| | **A: gate nodes as free sources** (CZ4 §2.2) | **B: cuts equal at every tick** (CZ4 Prop. LOW's relational statement) |
|---|---|---|
| Outside gate μ_j at 𝔟 lived | free in [0, 1] | a function of the cut x^•, so equal across the pair. If g_j is declared, its whole value is low; if g_j has parameters fitted on records high for V, only its zero set {T_j ≥ c*_j} is low (DD6's sign row) |
| β_V | (1/α)Σ_{L⊄V} a_L ω_L | declared g_j: (1/α)Σ_{L⊄V} m_L(μ^•) ω_L. Fitted g_j: the sum over L with L∖V ⊆ O_t only |
| THIN hazard while the outside needs are satiated | 2λ_V sinh β_V > 0 | 0 under declared g_j: a held occupant keeps its certificate |
| What varies across variants | gates and the learned pieces | only the learned pieces' parameters and mediators |
| What version V's presence bit then reads | nothing of an outside need | under declared g_j, outside needs' *present* levels through the cut. That is a statement about IS-9's scope: present body state against need's past |

The certificate here is sound under either wording; only β changes. The choice is a reading of IS-9's per-path quantifier. It sits beside IS-9's reading of "world" (where PREFIX already shows the strict 𝔡 cell cannot be bought down). It is not on the operator's switch list, and CCDD3 allows the search to settle it. This design does not settle it, and leaves the table for the round that does.

---

## 8. Against existing operations, and what is the line's

**Credits** (CCDD2 S1, m1–m3):
- MARGIN is Lipschitz-margin certification (Tsuzuku–Sato–Sugiyama; Hein–Andriushchenko) with an exact supremum in place of a Lipschitz bound.
- The difference domain is CROWN and DeepPoly's specification layer, and Miné's zones.
- SHARE is the Gumbel report-noisy-max identity (Durfee–Rogers), the noisy analogue of stability-based release (Smith–Thakurta; Dwork–Lei; PATE's confident aggregator).
- PREFIX is interactive noninterference (O'Neill–Clarkson–Chong; Bohannon et al.).
- NO-SEARCH is a label channel (LIO; Buiras et al.).
- The weights are Horvitz–Thompson, and inverse probability of censoring weighting (Robins–Rotnitzky), applied per step.
- Predictable selection is independent censoring (Andersen et al.; CP2).
- COAL is Propp–Wilson coalescence (DC6), with a Doeblin minorisation.
- Thinning is Lewis–Shedler.

**Randomised smoothing** (Cohen–Rosenfeld–Kolter) certifies the *law* of a smoothed classifier under input perturbations. Here the object certified is *one draw* on a stored tape, per path, and the perturbation is the image of the outside-gate cube under the Lovász extension.

**What is the line's** (narrowed as asked):
1. THIN: a closed-form per-path certificate for a thinning draw, whose hazard and per-jump share are properties of the act law, independent of the dominating clock.
2. COAL: recovery of presence at her habit's Doeblin rate, by an occupant-independent proposal that is exact in law.
3. UNBIASED with a closed-form conditional share for every hard step (bounded without a floor at Gumbel picks and thinning), together with IGNORE.
4. ZERO-ONE in place of DISCRETE.
5. (UP) as the free up-closure off the lived body.
6. LAST in its exact form.
7. The Lovász-image perturbation set with GATE-KILL off the lived body.

**Against each operation, on what presence can be:**
- **Softmax and linear attention, S4 and Mamba, fast-weight and delta-rule memories, modern Hopfield networks, predictive coding:** analytic, so ZERO-ONE gives them presence only for tilts that do nothing.
- **NTM and memory networks:** with soft addressing they are analytic. With hard (argmax or top-k) addressing they are hard steps, and MARGIN with UNBIASED applies to them as to keyed recall.
- **Classical binary Hopfield** (sign updates): hard, so it can carry certified partial presence, and the interval transformer applies.
- **Mamba's selective Δ:** it holds memory, not an output occupant, and has no counterpart to THIN's clock-free hazard.

None of these operations has a notion of per-path dependence on a counterfactual rewrite of a subset of its inputs, nor a reason to weight its training stream by it. The line has both because need may select through hard steps and never weight.

---

## 9. Constants, cost, failure modes, join

| Constant | Kind | Argument |
|---|---|---|
| λ̄, q | commit-computed from the habit and declared widths | must be low for every V (§1.1). Law exactness and the THIN hazard do not depend on them |
| η | hyperparameter of computation | bounds the reject weight at 1/η. It costs candidate rate |
| M (Ω cap) | hyperparameter of computation | sound at ⊤ |
| π_min (floor) | hyperparameter of learning | only at quantisers and clamps; its bias is a read |
| ω_L, r^{(V)} | derived at commit (DD6 §3, with §2.5's transformer) | never assumed |
| low order on ↓V for the (UP) weight | structural | any fixed linear extension of 𝔄. The weight is exact for each; the order changes only variance |
| choice THIN-G over THIN-K | structural | equal in law. Only THIN-G gives COAL its Doeblin bound |

**Cost.**
- *Per candidate:* one rate, two bounds (β is a sum over declared widths) and |Ω| ≤ M updates.
- *Candidate rate:* λ̄ = Σ_{u′} sup_u λ_hab(u→u′)·e^{B}/(1 − η). This is the real cost. It is large when the total width B is large against α, or when the habit's sup rates are spread over a big 𝒰.
- *Per filing:* one closed-form weight.
- *Per datum:* the (UP) zeta transform, O(|𝔄|K) bits.

**Failure modes.**
- **Large B.** The candidate rate blows up. The row is a proposal blocked by a low coarse partition of 𝒰, with λ̄ per block.
- **A habit with no common destinations.** COAL's bound is 0, and splits persist. The read shows it.
- **Weight variance at large β.** The weight stays ≤ e^{β}, but e^{β} itself is large. LIP (DD6) and linear readouts (§2.5) are the remedies; under Clause BAR they are never priced.
- **Misspecified conditional learners** without the weight learn a decisive-skewed approximation (IGNORE's caveat), so the weight stays on in the reference.
- **Kills declared from documentation** are unsound. Kills must come from code.
- **(UP) weights** by first-firing order are exact but can have high variance when the first-firing W is a small version.

**Join and count.**
- No write rule is added. The tick computes the certificates, Ω and the weight; the record rule (ONE) files with a weight on an existing filing; the commit computes λ̄, q, ω_L and r.
- No kind of state is added. Ω^V is a reading carried like a copy, and the up-set field is DD6's retyped label field.
- **The join stays at 2 write rules and 2 kinds of state** (8 folded, 14 apart, as in Report 105).
- It joins DE1's normal form as the presence constraint, with ONE's weight tagged as a constraint ("expected weight 1 per admitted site").

**Operator switches.** None is decided.
- K9 receives §6's table as context.
- IS-9's reading of "world" receives PREFIX in first-passage form.
- LOW-PAST is placed beside IS-9's quantifier (§7).
- No fixed text for Claude is proposed.

---

## 10. Equation checks (/tmp/claude-0/de4/chk.py → chk.out)

| Check | What | Result |
|---|---|---|
| C1 | Gumbel conditional share given the winner, 1/(p_i + e^{β}(1 − p_i)), against Monte Carlo (5 candidates, β = 1.3) | 0.3194, 0.2997, 0.4100, 0.3074, 0.2833 against 0.3207, 0.2998, 0.4093, 0.3066, 0.2842 |
| C2 | HT weight unbiased; bounded by e^{β}; E[1[Cert]ϖ] = 1 | 1.0320 against 1.0322; max 3.519 ≤ 3.669; 1.0001 |
| C3 | THIN: certified holding exp(−λ_Vτe^{β}) and certified first jump, at two clocks λ̄ | 0.0210, 0.0214 against 0.0212; 0.0724, 0.0729 against 0.0727 |
| C4 | QB: the extreme tilted CDFs at a boundary | 0.87465 = 0.87465; 0.34134 = 0.34134 |
| C5 | SHARE ≥ e^{−β} | 0.3547 ≥ 0.2725 |
| C6 | LAST: Pr[C₁ ∩ C₂] against E[s₁s₂] when s₂ depends on the first winner | 0.2788 against 0.2710 |
| C7 | Pr[Cert] ≤ J_P of a variant pair | 0.3546 ≤ 0.707 |

---

## 11. The core, in one paragraph

Presence of a datum in version V is a per-path certificate computed by abstract interpretation of declared code, and only hard steps can make it partial (ZERO-ONE). For the held act, a thinning draw is certified iff its uniform lies outside a band of log-width 2β_V. The certificate is lost at hazard Σλ_V·2 sinh β and recovered at her habit's Doeblin rate times e^{−β}, independent of frame rate. Every hard step of the join (min, [·]_+, max, clamp, quantiser, Gumbel-max) has its transformer. Off the lived body the filed bit is the up-closure. Every certified filing carries the inverse of its step's conditional share. That is closed form, and bounded at picks and thinning. So version V's learners see her version-V life at expected weight 1 per admitted site, torn moments included. The shares are reads that no price may use. 0 write rules and 0 kinds of state are added; the join stays at 2/2.
