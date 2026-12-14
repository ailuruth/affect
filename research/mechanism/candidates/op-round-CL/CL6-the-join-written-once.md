# CL6: The join written once. Her state is one point of one conditional-Gaussian carried family plus a store; one tick (one generalised-Bayes step, then one moment-conserving projection whose free choices follow the regret of the tick's two decisions) and one priced commit (every write triggered when a statistic in nats crosses a price in nats) are the only writes. Every settlement of round CK is in place, and the run's error recursion holds uniformly, with no stored floor, because a block contracts its errors at exactly the rate it learns

Designer CL6, round CL (the one deepening slot in a widening round), 2026-12-14. Slot (00-brief.md, CL6 row): *the join written once with round CK's settlements. One test rate (the one-step reading of the misfit block), one information load (CCK1's prior-range limit; weighted uniformly over lived classes), one need criterion (CK4's, with a level term, kept off the parameter rows), one place where content leaves the store (an edit of the commit, priced in nats, with one erase-or-overlay lever over every place superseded content is kept), one release statement (CK1's); the misfit block's temperature read at a finite statistic; the recall bound in high-probability form; the run's error recursion made uniform; the final count. Nothing new added.*

**Read.** Round CL's 00-brief.md; problem-core-operation.md; brief.md (Goal, Long-term goal, Principles); constraints.md §1–3 and problem-internal-state-v2.md's IS-9 table (binding: every effect of a need is exactly zero when the present deficit is zero); the summary, Report 87 and the full open-questions list of report.md. Round CK: CK1 in full; CK2 §§0, 2–6; CK3 §§0–5; CK4 §§0–6; CK5 §§0–5; CK6 §§0–2, 5–9; critic-CCK1.md, critic-CCK2.md, critic-CCK3.md in full.

**No validation was run.** No simulation of her, no scripted partner, no gate, no benchmark. Seven equation checks (C1–C7, §12) are in /tmp/claude-0/cl6/.

**Independence.** I read no other round-CL design.

**What this design is, and what it is not.** It is the join of round CK written as one text, with every settlement the three critics agreed on put in its place, every serious objection against CK1–CK6 answered or repaired, and the final count. It adds no mechanism. Two results are derived rather than adopted, because the settlements require them and no CK text had them:
- **Theorem R′** (§5.8): the run's error recursion is uniform in time and in the learned drift rates, including rate zero in a still world. The parameter rows need no stored floor, because the evidence-driven injections into a block are bounded by its one-tick share of information (Lemma S, a data-processing bound), and its errors contract at exactly that share (Lemma G). A need allowance of fixed size is outside that class, which is *why* need must stay off the parameter rows (CCK1 CK1-S1).
- **The release, conditioned on the tape** (§5.6): CCK1's sharper leak bound is stated for the marginal over the tape, but the record keeps the tape. The correct sharper statement is a coupling bound, zero when his face does not move her act. The join keeps the smaller of it and CK1's bound.

**The brief's question to every designer** (what the operation can do that the join cannot, and the reverse; whether it enters the join): this design *is* the join, so the question is answered for the other five designs, not here. §7 gives what the join does against attention, SSMs, memories, predictive coding and active inference, and the reverse.

---

## 0. The operation in one paragraph

Her state is X_t = (q_t, 𝒮_t).
- **q_t** is one point of one carried family 𝒬⁺, a conditional-Gaussian network in Lauritzen's sense:
  - categorical **index roots** ι = (κ, e, β): CJ2's structural cells, a one-slice coarsening of the configuration, and the binding of live port instances to person copies;
  - **learned blocks** θ_b, each in its own conjugate family and conditioned on the part of ι its regressors read. Among them are the misfit block 𝔪 (CK3), the recall blocks (CK5) and the person copies, tied at her own term (CCK3 CK5-S5);
  - a **fast layer**: a conditional-Gaussian mixture over configurations J and, per head, a recall index υ over stored positions (CK5's ι, renamed). Its stalks are regressed on the blocks;
  - **the act's tilt family.**
- **𝒮_t** is the store: closed windows (feature stretches, sites per index value and per copy, keys and values written by replay), records (with the act's random tape), archived causes, supersession records, and 𝔪's prequential sites.

**Rule 1, the tick,** has three steps.
- **Predict:** index transitions; IMM mixing; the recall gate; the split step; one-sided concentration relaxation.
- **Condition:** one generalised-Bayes step over (ι, θ, J, υ, x, u). Its losses are the likelihood tempered by 𝔪, CJ5's two-group moment loss with 𝔪's persistent bias, the habit's record loss, and the innovation losses for the drift rates and for 𝔪.
- **Project** onto 𝒬⁺. Every component not kept is lumped into a moment-matched remainder, so every coarse moment is conserved. The free choices minimise

  𝒟_t(A) = KL(p_t ‖ Π_A p_t) + KL(p*[Π_A p_t] ‖ p*[p_t]) + ½(ℱ_t[Π_A p_t] − ℱ_t[p_t])²,

  which is the forecast's regret, the act's regret and the level of her need's free energy. Need enters only the live fast layer (capped by ε_N there) and, at an open exponent ϑ_R, the order in which stretches are refined or offered for eviction. It never enters a parameter row's injection.

The act is one Gibbs tilt of her habit at its predictable centre. Curiosity is the transported cost of one innate, satiable body coordinate, information load. Under K4 reading (iii) the act is drawn by exact rejection from a face-free proposal.

**Rule 2, the commit:** a statistic in nats crosses a price in nats. It covers:
- structural edits, tested against the best hindsight fit of everything that precedes them, CK3's misfit edit included, at one rate read from 𝔪's one-step law;
- merges, of causes and of stored positions;
- eviction from the store, priced in nats;
- copy births;
- records of superseded content, by one lever κ_er over every place where such content is kept.

**The one-line form:**

  X_{t+1} = ( C_t ∘ Π_{A_t} ∘ normalise ∘ ⟦tick⟧_h )(X_t ; o_{t+1}),  A_t = argmin_{A ∈ 𝒜_B} 𝒟_t(A),  C_t = commit every edit c with log E_t(c) ≥ log A_c,   (O*)

with h the handler (living, replay, rollout, shadow). C_t is the identity on every tick where no statistic crosses its price.

**The count (§6): 2 write rules and 2 kinds of state, 17 named exceptions.**

---

## 0.1 Objection ledger

Every serious objection the three round-CK critics raised against CK1–CK6, with its answer or repair and where it lives here. The minor objections follow in §0.2.

### CCK1 (mathematics)

| Against | Serious objection | Answer or repair | Where |
|---|---|---|---|
| CK1 S1 | Without the stored floor, q_b → 0 in a still world, so the parameter rows of Theorem R tend to 1 and K6's ε_N-per-tick need bias has no bound over a life | **Repaired, and derived.** K6 is replaced by CK4's moment-conserving criterion with the level term. Need never enters a parameter row's injection: R4 (index conditioning of learning blocks) is evidence-only, R5 and R6 change only the order in which errors are removed or entries offered, and ε_N caps the live fast layer only. Theorem R′ then proves the parameter rows uniform with no floor: errors contract at 1 − 1/n⁺_{b,t} (Lemma G), evidence-driven injections are ≤ k_b/n⁺_{b,t} (Lemma S), so ϑ_b ≤ sup(n⁺ι) uniformly in t and in q_b ≥ 0. A constant allowance grows linearly in a still world (check C1: 100 after 2·10⁵ ticks at 10⁻³), which is why the allowance is excluded | §2.3, §5.8 |
| CK2 S1 | With serial misfit the central condition fails at every rate; D̄ was retired too early; the test needs the one-step functional | **Repaired (X1).** CK3's misfit edit (AR coefficients and innovation scale of the whitened residual) is a component of every content edit's precedence null, fitted in hindsight. Gaussian serial misfit of order ≤ L_m is then inside the null's model, so U2(a) applies at every λ ≤ 1 with no margin. The rate is λ_s = w_s·ϱ_s, with ϱ_s the minimum over edit kinds of the central rate read from 𝔪's one-step law. D̄, CK3's per-cell freeze and its factor ½ are gone | §3.1, §5.3 |
| CK3 S1 | φ_c = E[σ²/(1 − Σa)²] is +∞ under its own NIG posterior, so every η = 0 | **Repaired.** The temperature is the inverse long-run variance, so it is read as the posterior mean of the **precision** at zero: η_c = 1 ∧ E_q[(1 − Σa)²/σ²] = 1 ∧ [(1 − 1ᵀā)²·α/β + 1ᵀV1], in closed form and finite (check C4: 0.50000 closed form, 0.49999 Monte Carlo) | §4.1, §5.4 |
| CK4 S1 | L1's cap ℓ ≤ C_o needs her own prior predictive per channel to respect the sensor range | **Repaired.** An innate structural constraint: Σ_b(Z_bΣ⁰_bZ_bᵀ)_cc ≤ r_c²/4 for every channel c (fan-in-scaled block priors, stated as a sensor fact). The read is also clipped at its prior value, because moment-matched mixtures can sit below the prior's concentration (CCK1 m2) | §4.3, §5.5 |
| CK4 S2 | ν is lived occupancy, so dwelling lowers the load without evidence (a slow dark room) | **Repaired.** ν is uniform over the classes her model holds, each counted once and never re-weighted by dwell time. Within a decision the classes are frozen (Prop. L2); across decisions the class set changes only by commits, which are evidence-driven | §4.3 |
| CK5 S1 | (Sep) is vacuous at low signal-to-noise; the capacity claim is Shannon's random-coding limit, not a consequence of the union bound | **Repaired (high-probability form).** With probability ≥ 1 − δ, 1 − w_i ≤ Σ_{j≠i}(π_j/π_i)exp(−½D²_ij + D_ij√(2log(N/δ))). The wrong mass shrinks once D²_min > 8log(N/δ), and is ≤ Σ(π_j/π_i)e^{−D²_ij/4} once D²_min ≥ 32log(N/δ). Capacity is stated in the stored set's own D²_min(L), at the cutoff-rate order. Random coding is cited only as the ceiling (check C5: 0/200 violations; vacuous at L ≤ 8, informative at L = 32) | §5.7 |
| CK6 | none serious | — | — |

### CCK2 (originality)

| Against | Serious objection | Answer or repair | Where |
|---|---|---|---|
| CK1 S1 | K6 is pre-empted (Poupart and Boutilier 2000; Thrun, Langford and Verma 2001) and weaker than CK4's form | **Repaired.** K6 is deleted; CK4's criterion plus the level term replaces it. Both precedents are cited. What survives is moment conservation, sign-blindness and the exact present gate | §2.3, §7 |
| CK1 S2 | Conditioning parameter posteriors on a discrete index is Storvik's filter and particle learning | **Narrowed.** Storvik 2002, Carvalho et al. 2010 and MMAE are cited. The claim is now the one-slice IMM coarsening of parameters inside the two-stage law, and the identity that names the index-drop term | §1.2, §7 |
| CK2 S1 | Join contradiction: which misfit functional sets the test's rate | Settled: the one-step functional (X1, above) | §3.1 |
| CK2 S2 | Several "new" items are placements of standard tools | **Narrowed.** Lemma U0 is van Erven, Grünwald, Mehta, Reid and Williamson (2015) in substance; the merge margin is an interval null (Hodges and Lehmann 1954; Schuirmann 1987). Both are listed as placements | §7 |
| CK3 S1 | Miller and Dunson state the cap themselves | **Credited.** M2(b) now reads "the same effective-sample-size curve, from a parametric persistent bias instead of a KL neighbourhood". The per-block target type is the new part | §7 |
| CK3 S2 | M6 and the cap are Kennedy–O'Hagan model discrepancy and the Durbin–Wu–Hausman contrast | **Cited and narrowed** to the agent's version: the one exogenous reference she owns is her own draw | §7 |
| CK4 S1, S2 | Decision-directed approximation and curiosity as a homeostatic drive are old | **Cited** (Poupart–Boutilier; Thrun et al.; Berlyne; Loewenstein 1994; Breazeal 2003; Oudeyer–Kaplan). **Narrowed** to the specific load and its properties, and to conservation with sign-blindness | §7 |
| CK5 S1 | The capacity gain over modern Hopfield networks fails as stated | **Restated.** The carried index accumulates the cue online at constant per-tick cost, without holding it. Chaudhry et al. 2023 is cited for sequence capacity in Hopfield models | §5.7, §7 |
| CK5 S2 | The read's core pattern has precedents outside ML | **Cited** (Lorenz 1969; the analog ensemble, Delle Monache et al. 2013; motion matching). **Narrowed** to the placement: a sample site of the one Bayes step, values as innovations under the *current* laws (hence fading), and the R5 cut | §7 |
| CK5 S3 | The gap against attention is narrowed, not closed: no learned query, key or value maps, no composition, no recall that feeds learning | **Answered as a statement of the gap.** It is an expressivity limit, not a fault. The critic's repair (a matrix gain Γ_h, a low-rank-plus-diagonal Σ_h⁻¹, a key map A_h, each a block of class rec) would add 0 rules and 0 kinds. It is not adopted here, because the brief allows nothing beyond the settlements and learned maps are slot CL1's. Its place is named: blocks of class rec, written by rule 1 | §7, §8 |
| CK6 S1 | The stability guarantee does not cover heads that share coordinates | **Repaired.** The block statement (partition computed from (S1)–(S3)) is the default in Theorem R′'s fast rows; the per-head form is its orthogonal special case | §5.8 |

### CCK3 (principles)

| Against | Serious objection | Answer or repair | Where |
|---|---|---|---|
| CK1 S1 | The example load counts directions no evidence reaches, so the gate need never close | **Repaired.** CK4's form (conditional mutual information over the classes) is the one load. Mutual information is zero along unreachable directions, so there is no floor | §4.3 |
| CK1 S2 | The load's scope places curiosity about his responses "in" by default while calling L25 untouched | **Repaired.** The scope is a place with two rows (his response-law blocks; his observed channels in ō), both reported. Under K4 (ii)/(iii) the load is computed on the shadow | §4.3, §9 |
| CK1 S3 | Need may move coarse moments, under a criterion that is not the act's regret | **Repaired.** Lumping conserves every coarse moment; the act's regret is in 𝒟; CK1's level term is kept beside it | §2.3, §5.2 |
| CK2 S1 | κ_er misses dormant children and CK5's verbatim store | **Repaired.** One lever over four retention paths: revised versions, merged causes, superseded dormant children, and stored windows the supersession contradicts | §3.4, §5.9 |
| CK3 S1 | χ_b ("read by the act as a cause") lets `seek.forecast` change how she learns | **Repaired.** χ_b is typed by the **estimand**: 1 iff the block's coefficient lies on a directed path from her command node in the box's causal graph (CJ4's provenance, static). `seek.forecast` reaches only the act's forecast kernels | §2.2 |
| CK4 S1 | Need resolves only what changes her act's ranking (selection for action, not salience) | **Repaired:** the level term ½(Δℱ)², which is ½(E_{p*}Δ𝒥)² to first order (check C3). A need-relevant outcome she cannot affect is resolved | §2.3, §5.2 |
| CK4 S2 | Need-shaped retention outlives satiation with no lever | **Repaired:** one exponent ϑ_R on the need part of the refinement and eviction priority, left open beside ϑ_N and ϑ_V. Theorem R′ holds at every ϑ_R | §2.3, §9 |
| CK4 S3 | Curiosity has no pull toward the unlived | **Answered within the settlement.** The class set is every class her model holds (innate items from birth, committed causes from their birth), each counted once, with an unlived class read at its stationary predictive. This reaches the new as far as her model can represent it, with no dwell weighting. CCK3's alternative (mixing in her rows' stationary law) is recorded and not adopted: that law is dwell-shaped and would reopen CCK1 CK4-S2 | §4.3 |
| CK5 S1 | Guests' templates are decided by construction | **Repaired:** the place is whether instances not bound to an enrolled copy may birth copies and keep identity blocks. Two rows; Principle 7 beside it | §3.5, §9 |
| CK5 S2 | Dissolving "him" leaves the operator's switches without an anchor | **Repaired:** an enrolment label, a typed source attribute set by an enrolment event outside the operation, read only by switch terms and K4's scope, never by the tick or the commit | §1.4, §9 |
| CK5 S3 | The verbatim store makes repair an overlay by construction; after a revision a superseded stretch's value grows | **Repaired** by the one lever (path (d)). At overlay, the rising value is stated as a derived prediction beside the question | §5.9 |
| CK5 S4 | Need-chosen recall scoring with renormalised pruning moves belief, and through R5 reaches learning | **Repaired:** (a) unscored entries are lumped into one moment-matched remainder (no renormalised pruning anywhere); (b) the evaluation point that R5 admits to learning copies uses need-free scoring (the shadow under K4 (iii)) | §2.3 |
| CK5 S5 | The copy tie is rooted at a pooled other | **Repaired:** θ_c = θ_self + Δ̄ + Δ_c, with Δ̄ (how people differ from her) and Δ_c both shrunk to zero at learned widths | §1.4 |
| CK6 | none serious | — | — |

## 0.2 Minor objections, and the round's consistency findings

| Source | Point | Disposition |
|---|---|---|
| CCK1 X2, CK3 m5, CK6 m5 | one forgetting form | CK1's one-sided relaxation everywhere; Gamma blocks get the explicit Beta-multiplicative kernel (Smith 1979; Harvey–Fernandes 1989) |
| CCK1 X3, CK5 m2, CCK2 CK5 m1 | one release | CK1's, with §5.6's corrections |
| CCK1 X4, X5, X6, X7 | load form; need criterion; eviction; engagement | as in §0.1; engagement statistics are CK1's per-index conditionals, with w_s only in the test's rate |
| CCK1 X8, CCK3 contradiction 5 | n_eff, symbols, γ_amb | n_eff := (Λ − Λ⁰)/I (CK2's) everywhere; the contraction count n⁺ := Λ⁺/I is named separately (§5.8). Renames: CK5's recall index ι → υ; CK6's Gram 𝔈 → 𝔎; ℓ is the load only. γ_amb reads CK5's pooled count max(0, n − d_o(1 + Σ_p(ν_p − 1))) |
| CCK1 CK1 m1 | K1(b) drops I(x; θ_{−pa} \| J, ι, θ_pa) | kept as a named term of the identity |
| CCK1 CK1 m2 | silence limit is min(ν_start, ν⁰); ν ≥ ν⁰ not kept after mixing | stated; the load is clipped at its prior value |
| CCK1 CK1 m3, CK4 m2 | v with the load inside ℱ | v is evaluated with E's term removed from ℱ; "weight 1 exact" is stated for posterior-linear coordinates |
| CCK1 CK1 m4 | M_t ≥ 1, not 1/(1 − β); loose leak | corrected; §5.6 |
| CCK1 CK1 m5 | "one Bayes step" with non-likelihood writes | one generalised-Bayes step (Bissiri, Holmes and Walker 2016), §2.2 |
| CCK1 CK1 m6 | non-Gaussian blocks in window roots | they are kept out of window roots; their cross-information passes through the Schur complement of a Gaussian surrogate, booked |
| CCK1 CK1 m7 | a newborn block is invisible in an intensive average | under the class-uniform load a newborn class weighs 1/\|𝒞ℓ\| of a class-level MI |
| CCK1 CK1 §3.5 | hq_b ≤ 1 | a constraint on the learned rate |
| CCK1 CK2 m1 | scale alternatives | ϱ_s = min over edit kinds (location: U3; scale: a sub-exponential read of z²) |
| CCK1 CK2 m2 | merge drift r²/8 | corrected |
| CCK1 CK2 m3 | the γ_amb basis rotates under open cells | ties as linear-subspace constraints; basis frozen per cell; the refreshed basis is used for new cells only |
| CCK1 CK2 m4 | U5(b)'s rate | the Schur form (the component of 𝓛(ΔB, 0) orthogonal to V) |
| CCK1 CK2 m5 | the κ_er trigger fires in silence | 𝔈 is measured at matched concentration (the mean part) |
| CCK1 CK2 m6 | a drift null for non-Gaussian blocks | the Gamma kernel; a no-drift null within the window for the others |
| CCK1 CK3 m1 | which innovations; the η loop | the living copy's innovations; lower η widens S + ZΣZᵀ, which lowers φ: self-correcting, damped |
| CCK1 CK3 m2 | τ²'s projector | Ω̄_b-orthogonal |
| CCK1 CK4 m1 | Π_A's name | a grouped collapse (fixed groups), not an m-projection onto an exponential family |
| CCK1 CK4 m5 | a habit that reads recall | the habit reads recall only through its moment-matched effect on the stalks |
| CCK1 CK5 m1 | erasure at zero price ignores the noise floor | the price is the posterior-and-predictive KL with and without the entry (§3.3) |
| CCK1 CK5 m4, m5 | stale keys; β | keys and values are store entries written by replay (rule 1 on stored data); β is an index root |
| CCK1 CK6 m1–m4 | units; θ_b; F′'s coupling | parameter rows in prior-whitened mean units with √(2KL) conversion (§5.8); θ_b = 1 − I/Λ⁺; F′ stated with Georgii's Thm 8.20 coupling, good-set restricted |
| CCK2 CK1 m1, m3 | timing-channel QIF; KLA's group-state tracking | cited (Köpf and Basin 2007); one row in §7 |
| CCK2 CK2 m1 | U2's second term under drift | stated as posterior non-coverage under the host's model |
| CCK2 CK6 m1, m2 | Lemma X's neighbours | Douc et al.'s backward-kernel Dobrushin coefficients; claim narrowed to the in-tick cross-component interaction |
| CCK3 CK1 m1 | homeostatic curiosity is a theory choice | κ_I > 0 is kept as an ablation arm (§11) and in the context note |
| CCK3 CK1 m3, CK4 m1, CK6 m1 | `ache.ages` | CK1's wording (the cost's dependence on deficit history), with the open-run length and a leaky integral of γ as two admissible statistics; a per-coordinate or per-person scope clause; filed apart from `own.time` |
| CCK3 CK3 m1 | `seek.forecast` "off" rows on the kernel | both reported (kernel left out; kernel at prior mean with learned caution) |
| CCK3 CK3 m2 | whether readouts may read blocks | stated as open (§8); not decided here |
| CCK3 CK4 m2 | the load's observed channels | covered by the scope's second row |
| CCK3 CK5 m1 | `bond.any` misplaced | `depth.zero_sum` sits at "one social coordinate fed through every G_c, or one per copy" (the operation as written runs the zero-sum row); `bond.any` stays at the record's place |
| CCK3 CK5 m2 | identity keys from frozen encoders | named in exception 7 |
| CCK3 CK5 m3 | may recall move the present deficit read | placed at whether recalled components (υ ≠ ∅) enter b̂'s read for the present gate; two rows |
| CCK3 CK6 m2, m3 | errors held in silent blocks; reads feed a schedule | the accumulated injection is offered to R5's belief term (need-free); said to be an allocation input |

---

## 1. Objects

### 1.1 Box, ports, channels
These are CJ1 §1.1 and §1.4, kept: her body B, context C, command u = (y, v, τ, s, k), the sensors with their ranges r_c and noise floors ρ_c, the actuator lift, and the frozen text encoder. R1′: a wire computed from her state is a forward port, never evidence. Heads, items, stalks, laws, relations, clocks, levels and scale copies are kept.

### 1.2 The carried family 𝒬⁺

  q(ι, θ, J, υ, x, u) = q(ι) · ∏_{r ∈ 𝒫_t} q_r(θ_r | ι_{π(r)}) · q(J, υ | ι) · 𝒩(x ; m_{J,υ,ι} + Σ_{b ∈ pa(J)} Ψ_{J,ι,b}(θ_b − m_{b|ι}), R_{J,υ,ι}) · q_a(u).   (𝒬⁺)

**Index roots ι = (κ, e, β).**
- **κ:** CJ2's structural cells (edit, start). The hazard drives its predict; low-mass cells are lumped; the commit removes the cell index for what it resolves.
- **e:** the one-slice configuration coarsening, carried through dwells by IMM mixing.
- **β:** the binding of live port instances to person copies, injective (CK5 §5.1), with "new" resolved by the commit. CCK1 CK5-m5: β is a root because copy blocks are conditioned on it.

**Blocks θ.** Each block b has parents ι_{π(b)} with narrow default menus. Blocks touched by an open window form one Gaussian root (non-Gaussian blocks are kept out; their cross-information goes through a Gaussian surrogate's Schur complement). The block list:
- world, command and habit blocks;
- the drift rates q_b;
- **𝔪** (CK3 §1.2): per channel group, NIG on the AR(L_m) coefficients and innovation variance of the whitened innovations; per pooling class, IG on the atom τ²; per interventional block, a persistent bias δ_b carried jointly with θ_b;
- the recall blocks per head (π, α_h, ρ_h, Σ_h, γ_h; CK5 §2.4);
- the copy blocks (§1.4).

**Fast layer.** A conditional-Gaussian mixture over (J, υ):
- J is CH3's joint beam over items of every head;
- υ_h ∈ {∅} ∪ ℰ_h is CK5's recall index, a configuration coordinate because it is followed forward. Its key is the stored smoothed belief under the current laws, and its value is the innovation d = x̄_{s+1} − f_θ(x̄_s, ·).

**Act cluster.** The tilt family of §2.4.

**Why this family** (argued in CK1 §1.2; kept). It is the smallest DAG family that holds, as a conditional, what each structural or configuration hypothesis would teach the parameters. Its m-projection is family-wise moment matching. The novelty is narrowed per CCK2 CK1-S2: conditioning parameter statistics on a discrete index is Storvik's filter (2002), particle learning (Carvalho, Johannes, Lopes and Polson 2010) and MMAE. What is kept as new is the one-slice IMM coarsening applied to parameters inside the two-stage semi-modular law, and the identity of §5.1 that names what the index does not hold.

### 1.3 The store 𝒮
- **Closed windows** e: the feature stretch (features, never raw video or audio; Principle 7), with sites s_{e,b,ι,c} per block, per index value and per copy.
- **Keys and values** per stored position, written by replay (rule 1 on stored data).
- **Records** ρ_t = (f_t, u_t, tape_t, N_t, 𝐆_t, ĉ_t, w_t, log q_a(u_t)). ε_t is kept only under the lax reading and readings (i) and (ii); under (iii), f, 𝐆 and ĉ are shadow features.
- **Archived causes and dormant copies**, with their stored posteriors.
- **Supersession records** written by rule 2 under κ_er.
- **𝔪's prequential innovation sites**, typed never-replayed.

**What enters and what leaves.** Content enters the store only by rule 1: window close, archiving on pruning, and keys and values written by replay. It leaves only by rule 2 (§3.3).

The parameter half of q is a projected cache of the store's sites, the learned rates and the index weights, so the count of kinds stays two (CK1 §1.3).

### 1.4 Persons, copies, and the one anchor for the operator's switches
- **Port instances** k are hardware tracks. **Copies** c are level-1 copies of her own term under the port swap.
- **The copy tie is rooted at her own term** (CCK3 CK5-S5):

  θ_c = θ_self + Δ̄ + Δ_c,  Δ̄ ~ 𝒩(0, Σ_Δ̄),  Δ_c ~ 𝒩(0, Σ_Δ),

  with both widths learned. A new person is read through her own body plus a priced "how people differ from me" (Principle 3).
- G_c = Ḡ + Δ^G_c. B is shared across presence sets under a learned tie (CK5 §5.3).
- Identity emission blocks (κ_c, Σ^id_c) are adapted from bound instances.
- **Enrolment label** (CCK3 CK5-S2). It is a typed source attribute of the box, of the same kind as constraints.md §1's port declarations. One copy may be bound to the label "operator" by an enrolment event outside the operation, never by the mechanism's inference. **Nothing in rule 1 or rule 2 reads the label.** Only switch-conditional terms and K4's scope read it. The mechanism names no role.

---

## 2. Rule 1: the tick

### 2.1 Predict
- **Index.**
  - κ moves by the learned hazard; a new cell inherits the continuing conditionals.
  - e moves by the rows; each conditional is mixed over the previous value (IMM's interaction step, weak marginalisation; defect D^{wm} booked).
  - β persists for tracks that persist; new instances are bound by the gate over copies (CK5 (B)), with exclusion.
- **Recall.** Per head and component, w⁻_{J,υ′} = w_J[ρ_h𝟙{υ′ = succ(υ_J)} + (1 − ρ_h𝟙_succ)ĝ_h(υ′ | J)], with ĝ the probability-product-kernel gate (CK5 (G′)), restricted to entries with origin = stored.
- **Fast layer.** CJ1's split step per (J, υ, ι), plus γ_h d_υ in the mean and γ_h²D_υ + Var(γ_h)d_υd_υᵀ in the covariance; Ψ′ = ĀΨ + ∂f/∂θ.
- **Blocks: one-sided concentration relaxation** at the learned q_b (with hq_b ≤ 1), on each conditional, in Diaconis–Ylvisaker coordinates (CK1 K3):

  ν′ = ν − hq_b(ν − ν⁰)₊,  χ′ = ν′·χ/ν,   (K3)

  in the prior-whitened eigenbasis for matrix concentrations. Means are held in every family. In silence the limit is min(ν_start, ν⁰). For Gaussians the move is an exact covariance addition; for Gamma blocks it is realised by λ′ = (α/α′)·B·λ with B ~ Beta(α′, α − α′) (CCK1 X2); for Beta and Dirichlet it is a mean-preserving spread.
- **Act cluster:** the prior π_hab(· | f_t).

### 2.2 Condition: one generalised-Bayes step
The tick's posterior over (ι, θ, J, υ, x, u) is

  p_t ∝ q⁻_t · exp( −Σ_{typed sites} w_site · loss_site ),   (GB)

Bissiri, Holmes and Walker's (2016) form, with these losses under CJ1's typing sentence:
- **World observation:** −log p_run(o_{t+1} | ·) per (J, υ, ι). It is exact Gaussian conditioning for the living copy (stalks by the gain, coefficients Ψ⁺ = (I − KH)Ψ, each conditional root by ZᵀS⁻¹Z and ZᵀS⁻¹(o − ŷ)). The learning copies take it at weight η_b, read from 𝔪 (§4.1); the read is masked except in class rec (CK5 R5).
- **Two-group moment loss (M*)** (CK3), for every block with a target type: ½[S¹; S² − nχ_bδ_b]ᵀΩ(φ̂)⁻¹[·], linearised at window-start means. **χ_b is typed by the estimand** (CCK3 CK3-S1): χ_b = 1 iff the block's coefficient lies on a directed path from her command node in the box's causal graph (CJ4's static provenance), whatever the act currently scores. So `seek.forecast` reaches the act's forecast kernels only, never learning.
- **Habit record loss** (χ = 0; the target is her own record).
- **Innovation losses:** a Wishart-type loss on normalised innovations for q_b (Mehra 1970), and the NIG regression of 𝔪's AR factor on the living copy's prequential whitened innovations (CK3 §2.3). Both are written live; 𝔪's sites are never replayed.
- **Weights:** q(ι, J, υ) ∝ q⁻·𝒩(o; ŷ, S + ZΣ_{θ|ι}Zᵀ). A recalled stretch earns weight by its key (predict) and by its value (this likelihood).
- **Evaluation points under R5** (CCK3 CK5-S4(b)): the recall contribution Rc may appear in the evaluation point (ŷ, S, Ψ̄) of a learning copy's estimating function, never in its predicted term. That evaluation point uses **need-free** scoring of recall (the shadow under K4 (iii)).

### 2.3 Project: one moment-conserving projection, with need confined
**What may be chosen** (CK4 §4.1):
- (R1) which fast components (J, υ) stay resolved;
- (R2) which merges are made, inside the guard δ̄;
- (R3) per engaged item, full covariance or block-diagonal;
- (R4) which learning blocks are carried conditional on an index root;
- (R5) the order and number of EP refinements of stored stretches;
- (R6) the order in which store entries are offered for eviction to rule 2.

**Lumping, everywhere.** Every component not kept, whether of the fast beam or among the unscored recall entries (CCK3 CK5-S4(a)), goes into one moment-matched remainder, with per-head configuration marginals held (Boyen–Koller on the tail only). The map is a **grouped collapse with fixed groups** (CCK1 CK4-m1). It conserves total mass, every item mean and within-block covariance, every configuration marginal, and every block's moments. There is no renormalised pruning, and so no e-projection, anywhere in the join.

**The criterion:**

  𝒟_t(A) = KL(p_t ‖ Π_A p_t) + KL(p*[Π_A p_t] ‖ p*[p_t]) + ½(ℱ_t[Π_A p_t] − ℱ_t[p_t])²,   (R*)

- p*[·] is the act's Gibbs law (§2.4), and ℱ_t = −log E_{π_hab}e^{−𝒥_t}.
- The first term is the forecast's regret under log loss. The second is the act's regret (Lacoste-Julien et al.'s d_L; CK4 Prop. S1). The third is the level of the gated need's free energy (CCK3 CK4-S1; CK1 K6's quantity, squared so that it is sign-blind).
- The habit features f_t are functions of the conserved coarse statistics, so the habit factor is the same under every A.

**Where need may act, and where it may not** (the settlement "kept off the parameter rows", made exact by Theorem R′):

| Choice | Term used | Why |
|---|---|---|
| R1–R3 (live fast layer) | full 𝒟, subject to KL(p‖Π_Ap) ≤ min_{A′}KL(p‖Π_{A′}p) + ε_N | the fast rows contract geometrically (§5.8), so a capped need injection is bounded by ε_N·c_W; ε_N is the cap X5 asked for |
| R4 (index conditioning of learning blocks) | KL term only | it shapes a parameter row's injection directly |
| R5 (replay order), R6 (eviction offer order) | priority π_e = [belief part] + ϑ_R·[act part + level part], per unit cost | they change only *which* booked error is removed first, or which entry is offered first. Neither injects into a parameter row (replay subtracts error; eviction leaves q unchanged, §3.3). ϑ_R ∈ [0, 1] is open (CCK3 CK4-S2); ϑ_R = 0 is CCK1's literal repair (a) |

Under K4 readings (ii) and (iii), the act and level parts used by R4–R6 are computed on the shadow belief; under (i) and the lax reading, on the live belief. No reading is chosen.

**Window close** refines the partition to singletons by Schur complement and family projection, booked. The (M) clip is kept as a surrogate projection.

### 2.4 The act
  q_{a,t}(u) ∝ π_hab(u | f_t) · exp( −Σ_{k∈𝒦∪{E}} γ_{t,k}Q_k(u) + v_t(u ; μ̄_t) ),  μ̄_t = E_{π_hab(·|f_t)}ψ(u),   (A*)
- **Q_k** is CJ3's forecast cost of coordinate k through its flat-topped innate cost, transported by the adjoint of the learned kernel under her habit, to the influence horizon. The parameter expectation sits inside the pairing, so caution includes structural (index) uncertainty.
- **The present gate** γ_{t,k} = 1 − exp(−c_k(b̂_{t,k})) is exactly zero on S_k (IS-9).
- **E is information load** (§4.3), with b̂_{t,E} := ℓ_t, an innate set region [0, u_E] and an innate scale σ_E.
- **v_t** is the preposterior decrease of ℱ_t from the hold's information, valued at the predictable centre, **with E's term removed from ℱ** (CCK1 CK1-m3). The load prices its own information through Q_E, so nothing is priced twice. "Weight 1, exact" is stated for the posterior-linear coordinates.
- **There is no fixed point** (the centre is known before the step). The centre's gap is CK1 K4(c): in expectation under the act, not per candidate. It is zero at satiation.
- **At full satiation** (every γ = 0, E included): 𝒥 ≡ 0, ℱ ≡ 0, v ≡ 0, and q_a = π_hab exactly. 𝒟's act and level terms vanish, so the projection is need-free (Prop. A1, S4).

### 2.5 Drawing the act (the one release statement)
CK1 K5, with CCK1's corrections:
- **Lax reading, (i), (ii):** the act is drawn from q_a directly.
- **(iii):** the act is drawn by exact rejection from ν_t = (1 − β)q^{sh}_{a,t} + βν₀, with ν₀ uniform on the bounded command range. The proposals and uniforms come from a random tape read by a sampler that reads only the shadow. The accepted index is N_t; M_t = sup q_{a,t}/ν_t ≥ 1 (not 1/(1 − β); CCK1 CK1-m4). The record stores (tape_t, N_t), typed (⊥, declassified).
- The instrument is h(ζ_{t,1}) of the first proposal, with first stage Cov_q(ψ, h)/M_t. §5.6 gives the leak.

### 2.6 Handlers
CJ1 §2.4's table, with CK1's amendments: the K4 shadow is the learning copy restricted to face-free observes; replay smooths index weights before recomputing sites; and in rollouts, lumping and need allocation are factorwise across independent subterms, with her and his index roots as separate roots.

---

## 3. Rule 2: the priced commit

**Definition, stated once** (CCK1 CK2 §4.4). Rule 2 is every write that changes the family or removes content from the store, triggered when a statistic in nats crosses a price in nats. Everything below is an instance of it. No step inside a fixed family computes it (singular points: Watanabe 2009).

### 3.1 Structural edits: the universal test with the misfit edit in the null
For head h, lineage i with window start a, and edit cell c = (e, k):

  log E_t(c) = Σ_{s=a}^{t} λ_s log m^c_s(o_s) − max_{n ∈ 𝒩(e)} sup_{θ ∈ C^n_a} Σ_{s=a}^{t} λ_s log p_{n,θ}(o_s | ·),  commit ⇔ log E_t(c) ≥ log(ηF_{e,k}/ρ_{e,k}).   (U*)

- **The numerator** m^c_s is the cell's η-mix predictive, computed from the host's tempered posterior (CK2 §3.3). It is a read.
- **The null.** 𝒩(e) holds the continuing structure and every e′ ≺ e at every start k′ ∈ [a, t]. It **includes the misfit edit** (i, {𝔪}) of CK3 §3.7: AR coefficients and innovation scale of the whitened residual, free in a child. By CJ2's clause (i) it precedes every content edit. It is fitted in hindsight like every other component (CCK1 X1).
- **The confidence set.** C^n_a = C_a(i) × (free parameters), where C_a(i) is the prior–posterior-ratio set of the continuing block at level α_C = W_hρ_e/(ηF_e).
- **The rate:**

  λ_s = w_s(i) · ϱ_s,  ϱ_s = min_{kinds of e} ϱ^{kind}_s,  ϱ^{loc}_s = 1 ∧ s²_n/σ²⁺_{ψ₂,s},  ϱ^{scale}_s from the sub-exponential read of z²,   (rate)

  - w_s(i) is the lineage's predictable engagement (CK2 §2.4);
  - every ϱ is read from 𝔪's one-step law before o_s. It is predictable, so no per-cell freeze is needed (Lemma U0′);
  - when 𝔪's one-step law is Gaussian and the null's misfit component holds it, ϱ^{loc} = ϱ^{scale} = 1. The test is then valid at λ_s = w_s with no margin (Prop. T, §5.3).
- **Merges** (j ⇒ i): (U*) against "distinct by at least the line", Prop. U6. When the causes coincide the drift per engaged tick is η·r²_a/8 (CCK1 CK2-m2). The merge margin is an interval null (Hodges–Lehmann; equivalence testing).
- **Her own act first, only where her draw identifies** (Prop. U5). The own_id rate uses the Schur form, the component of 𝓛(ΔB, 0) orthogonal to V (CCK1 CK2-m4). γ_amb has CK5's pooled dimension. Ties are written as linear-subspace constraints, with the basis frozen per cell.
- **What R2 writes:** additive children (tied on Γ∖g); subtractive merges (j's statistics added to i's, children re-tied); copy births (the edit test against continuing copies, under the guests'-templates place, §3.5).

### 3.2 Hazards, threshold, code length
These are CK2 §3.6, kept: Gamma hazards on lagged soft counts (Cappé's fixed-lag online EM); h* = log(ηF/ρ); F = log(1/π_k(e)) for an additive edit and log(1/π_k(e)) + (d_j/2)log(1 + n_{j,k}) for a merge.

### 3.3 Leaving the store: one place, priced in nats
Every removal of content from the store is an edit of rule 2 on the store's index. Three kinds:
- **Eviction of a stretch to its sites.** The verbatim stretch, keys and values are removed and the information-form sites are kept, so q is unchanged at the moment of eviction (CK4 S6).
- **Merge of stored positions** (CK5 §4): near-duplicates become one moment-matched prototype, by the merge test of §3.1 on the store's index.
- **Erasure of an archived cause or dormant copy.**

**The price** of removing entry ε is the content it carries beyond the rest of the state, in nats:

  Π_ε := KL( q[𝒮] ‖ q[𝒮 ∖ ε] ) + E_{pred}KL( p_run[𝒮] ‖ p_run[𝒮 ∖ ε] ),   (price)

that is, the posterior and recall-predictive divergence with and without the entry (CCK1 CK5-m1). It is never exactly zero, because a stored innovation carries its noise realisation. It is near zero when the entry is rarely selected and adds little predictive value. That is CK5 R4's consolidation, now with the correct price.

**The trigger.** When |𝒮| > B_𝒮, R6 offers entries in increasing order of π_e (§2.3, need part at ϑ_R). Eviction of ε commits iff Π_ε ≤ μ_{𝒮,t}, the store's shadow price: the smallest price at which the offered entries, removed in that order, bring the store within budget. μ_𝒮 is a read. Below budget μ_𝒮 = 0, so nothing leaves.

**The one-place reading.** Rule 1 never deletes (CCK1 X6). CK4's need-weighted value orders the offers. CK5's priced erasure, CK2's merges and eviction are one edit family with one price. With CK4's eviction and CK5's erasure as separate writes the join would count 3 rules (CCK2 §9.3); here it counts 2.

### 3.4 Supersession: one lever over every retention path (κ_er)
A **supersession** is any event after which content no longer engages the live belief:
- (a) a block revised in place by absorption;
- (b) a cause removed by a merge;
- (c) a child made dormant because its parent re-engaged;
- (d) stored windows whose provenance lies under a cause superseded by (a)–(c).

At each supersession, every affected content entry x has a **superseded price** 𝔈(x) in nats:
- for (a): KL(q^{rec}_b ‖ q^{now}_b) measured **at matched concentration**, so relaxation in silence does not count (CCK1 CK2-m5);
- for (b): KL(q_j ‖ q_merged);
- for (c): the dormant child's archive entry price Π_ε, including its revival weight in π;
- for (d): the window's engagement share under the superseded cause times its price Π_ε.

**The lever κ_er ∈ [0, ∞]:** superseded content with 𝔈(x) ≥ κ_er is kept recoverable (a record is written, or the entry is kept with its revival weight); content below κ_er is released, meaning recorded nowhere, or reduced to sites.
- κ_er = 0 keeps everything (overlay everywhere).
- κ_er = ∞ releases all four paths at zero price (erase everywhere).

The test, its guarantees and the live belief at the moment of the write are unchanged at every κ_er (§5.9). The trigger is switch-conditional: at κ_er = ∞ no record is ever written, so it does not run.

### 3.5 Copy births and the guests'-templates place
Copy birth is the edit test of §3.1 against the continuing copies (CK5 §5.1). Whether instances not bound to an enrolled copy may birth copies and keep identity blocks is the guests'-templates place (CCK3 CK5-S1):
- "off": such instances run under θ_self + Δ̄ only, write no identity block and are not indexed in the store. They count as company and still move her through the read, under presence;
- "on": as CK5 wrote it.

Both rows are reported, with Principle 7 beside them. This is not decided here.

---

## 4. Reads that set the rates (none stored, none a rule)

### 4.1 Temperature of every block: a finite statistic
Per channel group c, 𝔪's NIG posterior: a_c | σ²_c ~ 𝒩(ā_c, σ²_cV_c), σ²_c ~ IG(α_c, β_c). The temperature is the inverse long-run variance 1/φ_c, φ_c = σ²_c/(1 − 1ᵀa_c)². The join reads its posterior mean, which is finite:

  E_q[1/φ_c] = (1 − 1ᵀā_c)²·α_c/β_c + 1ᵀV_c1,  φ̂_c := 1/E_q[1/φ_c],
  η_b = 1 ∧ 1/λ_max( Ī_b^{−½}(Σ_c φ̂_c Ī_{b,c})Ī_b^{−½} ).   (T)

- **Why this functional.** η = 1/φ, so its posterior mean under squared loss is E[1/φ]. One over E[φ] is the wrong functional (it sits below E[1/φ] by Jensen), and it is infinite here (CCK1 K5). φ̂_c is the harmonic posterior mean of φ_c.
- At a point posterior, (T) is CK3's plug-in.
- The block lift through information splits is CK3 §3.1's.
- The ceiling at 1 is SafeBayes's. The living copy stays untempered.

### 4.2 The test's rate and the cap
- The rate ϱ_s is (rate) of §3.1, read from 𝔪's one-step law: σ²_c and its sub-Gaussian proxy, at an upper (1 − δ_D) posterior quantile, which is finite for IG.
- **"One block, two functionals":** the posterior reads the long-run functional (sites sum a window), and the test reads the one-step functional (Ville's argument runs tick by tick).
- **The cap** on every interventional block along directions outside its group-1 range: vᵀΛ_θv ≤ vᵀΛ⁰v + vᵀΩ̄^{(2)}v/τ², with τ² read at its posterior mean. It is lifelong in a still world and a stationary ceiling Λ⁰ + 1/(τ² + hq/i) under relaxation (CK3 M3).
- τ²'s update uses the Ω̄_b-orthogonal projector (CCK1 CK3-m2).

### 4.3 Information load: one form
**The class set** 𝒞ℓ_t is every class her model holds: items of every head and committed causes, including copies and archived causes, each entered once. Innate items enter at birth; a committed cause enters at its commit. Each class s has a **situation**: its sites' configuration posterior if lived, its stationary predictive if not (CK5's archived-cause convention). Then

  ℓ_t = min{ ℓ⁰_t , (1/|𝒞ℓ_t|) Σ_{s ∈ 𝒞ℓ_t} Σ_J w_{J|s} · I_{q_t}(θ_𝒮𝒸 ; ō_s | s, J) },   (L*)

with:
- I(θ; ō | s, J) = ½log det(I + S_J⁻¹Z_JΣ_θZ_Jᵀ) in a linear-Gaussian component, already computed by the select line;
- ō_s typed as an observe (her own outputs re-sourced and excluded; absent channels missing);
- ℓ⁰_t the same average at the prior: the clip, because moment-matched conditionals can sit below the prior's concentration (CCK1 CK1-m2);
- 𝒮𝒸 the scope, a place with two rows (his response-law blocks in or out; his observed channels in ō or not), both reported (CCK3 CK1-S2, CK4-m2).

Under K4 (ii)/(iii), ℓ and its forecast are computed on the shadow.

**The innate constraint that makes the cap hold** (CCK1 CK4-S1): for every channel c, Σ_b(Z_bΣ⁰_bZ_bᵀ)_cc ≤ r_c²/4. That is, her innate priors' predictive variance per channel respects the sensor's range. It is a structural constraint on innate priors (fan-in-scaled), stated as a sensor fact.

**On "lived classes" in the settlement.** CCK1's wording is "uniform over lived situation classes, each counted once when first lived". (L*) counts every class her model holds, so that an innate item she has not yet lived is in the load from birth. That answers CCK3 CK4-S3 inside the settlement's two requirements (uniform weights; no dwell time). If the strict reading is wanted (lived classes only), (L*) restricts the sum and curiosity about the unlived then goes only through blocks shared with lived classes. Both readings keep every proposition of §5.5. I take the reading that answers both critics, and flag it as the one interpretive choice in this design.

### 4.4 Other reads
These are recomputed each time and never stored:
- the index-drop term I(J; θ | ι), D^{wm} and the partition TC (§5.1);
- n_eff = (Λ − Λ⁰)/I and the contraction count n⁺ = Λ⁺/I;
- M_t, M̄_t, τ_t;
- μ_𝒮, Π_ε, 𝔈(x);
- CK6's Gram 𝔎, T's, L*, C, Γ, the good sets and block partition;
- the act's 𝔊.

---

## 5. Propositions

### 5.1 The projection's exact error (CK1 K1, with CCK1 m1)
For the exact target p over V = (ι, θ, J, υ, x) and the DAG 𝒢 of 𝒬⁺ (current partition):

  KL(p ‖ Π p) = Σ_r I_p(θ_r ; ι_{−π(r)} | ι_{π(r)}) + TC_𝒫(θ | ι) + I_p(J, υ ; θ | ι) + I_p(x ; θ_{−pa} | J, υ, ι, θ_pa) + Σ_r E NG_r + (lumping defects) + (merge defects).

- The fourth term is kept as named (CCK1 m1: it is zero in the model, not in the posterior, when the emission reads a non-parent block).
- The renormalised-pruning term −log(kept mass) is gone: lumping replaces it, at a defect booked like a merge defect.
- Merge, weak marginalisation, family projection and lumping are one map with one defect (grouped collapse; CK1 K1(d)).

*Derivation:* CK1's chain rule; the regrouping re-derived by CCK1 §3.2. ∎

### 5.2 Need changes resolution, never coarse belief; it is sign-blind, salience-complete and exactly zero at satiation
- **(a) Conservation.** For every A, E_{Π_Ap}[T_0] = E_p[T_0] for the coarse statistics T_0. *Proof:* a grouped collapse with fixed groups preserves group masses, means and covariances (CK4 S2 as named by CCK1). ∎
- **(b) What the criterion resolves.** To second order, lumping a set R changes candidate u's cost by Δ𝒥_R(u), a stop-loss difference beyond the set-region edges (CK4 S3). Then

  KL(p*[Π] ‖ p*[p]) ≈ ½Var_{p*}(Δ𝒥_R),  ½(Δℱ)² ≈ ½(E_{p*}Δ𝒥_R)²,

  so the act and level terms together are ½E_{p*}[Δ𝒥_R²]. *Check C3:* KL = 0.000619 against ½Var = 0.000617; Δℱ = 0.02172 against E_{p*}Δ𝒥 = 0.02234.
  - The level term resolves need-relevant differences that shift every candidate equally, so what she cannot affect is resolved (CCK3 CK4-S1).
  - Both terms are even in Δ𝒥, so selection is **sign-blind**: no optimism or pessimism enters what she keeps resolved.
- **(c) Exact zero.** Every term carries a γ, so at γ ≡ 0 the act and level terms vanish and A_t is the evidence-only projection (IS-9).
- **(d) Over time, the three routes CCK3 found are closed.**
  - Controllability: closed by (b)'s level term.
  - Memory outliving need: placed at ϑ_R.
  - Recall into belief: closed by lumping unscored entries and by need-free evaluation points under R5.

  What remains is need-narrowed belief: matters irrelevant to every open need are carried coarser. That is attentional narrowing, the brief's request, not wishful belief.

### 5.3 Prop. T: the test is valid under serial Gaussian misfit
Let the world's whitened residual follow a Gaussian AR(L) law with L ≤ L_m, around a null component n ∈ 𝒩(e) at θ° ∈ C_a. Then the null component (n, misfit edit fitted at its true AR law) is a fixed member of the null's model, so (central) holds at every λ ≤ 1 (CK2 U2(a)). Hence, for every predictable λ_s = w_sϱ_s ≤ 1,

  P(e commits from k) ≤ ρ_{e,k}/(ηF_{e,k}) + P(θ_{i,a} ∉ C_a(i)).

The second term is posterior non-coverage under the host's model when there is drift (CCK2 CK2-m1).

*Derivation:*
1. D_t ≥ Π_s p_{n,θ°,s}^{λ_s}, since the truth is a null component in hindsight.
2. M_t = Π_s(m^c_s/p_{n,θ°,s})^{λ_s} is a supermartingale by Lemmas U0 and U0′.
3. Ville's inequality. ∎

**What is not covered.** Tails heavier than the misfit family. There the location rate needs the sub-Gaussian proxy (U3) and the scale rate a sub-exponential condition, which 𝔪's Gaussian AR factor does not learn. This is the weakest point CK2 and CK3 shared (exception 12; slot CL5's subject).

### 5.4 Prop. η: the temperature read is finite and self-correcting
- **(a)** E_q[1/φ_c] = (1 − 1ᵀā)²α/β + 1ᵀV1 < ∞ for every NIG posterior. *Derivation:* E[(1 − 1ᵀa)²/σ² | σ²] = (1 − 1ᵀā)²/σ² + 1ᵀV1 and E[1/σ²] = α/β. ∎ (Check C4.)
- **(b) The loop η → learning copy → predictive → innovations → φ → η is monotone.** Lower η widens Σ_θ, which widens S + ZΣZᵀ and shrinks the whitened innovations, which lowers φ̂ and raises η. It is read at window start, so the iteration is lagged; with damping it has a fixed point (CCK1 CK3-m1).

### 5.5 The load
- **(L1) Capped.** Under the innate prior-range constraint, ℓ_t ≤ ℓ⁰_t ≤ C_o = Σ_c ½log(1 + r_c²/(4ρ_c)). *Proof:* at the prior, I ≤ ½log det(I + diag(ρ)⁻¹ZΣ⁰Zᵀ) ≤ Σ_c ½log(1 + (ZΣ⁰Zᵀ)_cc/ρ_c) (Hadamard) ≤ C_o by the constraint. The clip carries the bound to every posterior. ∎
- **(L2) Only evidence lowers it; no dark room.** Within a decision the class set and its uniform weights are frozen, so an act changes ℓ only through booked information. Booked information lowers each class's term (I(θ; ō | Y) ≤ I(θ; ō) for ō ⊥ Y | θ; CK4 L2). Across decisions the weights change only when a commit adds a class. Dwelling changes nothing, which closes CCK1 CK4-S2.
- **(L3) Satiable; rises in silence.** Relaxation raises ℓ toward ℓ⁰. Under steady evidence ℓ settles where the learned drift sets it. Satiation is reachable iff that level is below u_E.
- **(L4) Unreachable directions cost nothing.** Mutual information is zero along parameter directions no class's observation reads, so CCK3 CK1-S1's floor does not exist.
- **(L5) A newborn class is visible.** It enters at weight 1/|𝒞ℓ| with its class-level mutual information, not 1/d_ℬ of a per-parameter average (CCK1 CK1-m7).

### 5.6 The release (CK1 K5, corrected)
Under (iii):
- **(a) Noninterference.** For equal (o^{¬F}, tape, N), the write logs are equal (CK1 K5(a), by CJ4's induction).
- **(b) The leak per tick:**

  I(N_s ; F | tape, o^{¬F}, past) ≤ min{ h_G(M_s),  h_b(π̄_s) + M_s·H_b(π̄_s/M_s) },  π̄_s = min(M_s, M̄_s)·τ_s,  τ_s = ∫|q_{a,s}/M_s − q^{sh}_{a,s}/M̄_s| dζ,   (leak)

  for π̄_s ≤ ½, with M̄_s the shadow act's envelope against the same proposal. The second form is **zero when his face does not move her act**.

*Derivation.*
1. Given the tape, the state and the past, N_s is a function of F through q_a. So the leak is H(N_s | tape, ·) ≤ H(N_s | N^{sh}_s), where N^{sh}_s is the index the shadow act would accept from the same tape (a face-free function of the tape).
2. With D = 1[N_s ≠ N^{sh}_s]: H(N | N^{sh}) ≤ h_b(P(D)) + P(D)·h_G(E[N | D = 1]) (geometric maximum entropy).
3. The two samplers read the same fresh proposal at each index. They disagree at index i, given both reached it, with probability E_ν|a − ā| = τ_s. Summing over i, P(D) ≤ E[N ∧ N^{sh}]·τ_s ≤ min(M_s, M̄_s)τ_s.
4. E[N·1_D] ≤ M_s gives E[N | D = 1] ≤ M_s/P(D), and P(D)·h_G(M_s/P(D)) = M_s·H_b(P(D)/M_s), increasing in P(D) for P(D) ≤ M_s/2.
5. CK1's h_G(M_s) bound holds always, because H(N | tape) ≤ H(N). ∎

- **Why not CCK1's KL form.** Σ E KL(Geom(1/M_s) ‖ Geom(1/M̄_s)) bounds the leak marginal over the tape. The record keeps the tape, and conditioning on the independent tape can only raise the information N carries about F (I(N; F | tape) = I(N, tape; F) ≥ I(N; F)). So the coupling form above is the statement that matches the record.
- *Check C6* (F uniform on {0, 1}; the exact conditional leak against both bounds):

  | Shift | Exact leak | Coupling bound | h_G(EM) |
  |---|---|---|---|
  | 0 | 0.000 | 0.000 | 0.325 |
  | 0.2 | 0.189 | 1.03 | 0.93 |
  | 0.8 | 0.51 | 2.59 | 2.41 |

  Hence the minimum.
- **(c) The instrument** is h(ζ_{t,1}), with first stage Cov_q(ψ, h)/M_t (CK1 K5(c)). It is used by every command-type block, CK3's group 1 and CK5's (B, G_c) alike (CCK1 X3).
- **(d) Prior work:** Awan and Rao 2023 (the count leaks); timing-channel quantitative information flow (Köpf and Basin 2007), whose geometric max-entropy move CK1's bound is. What is new is the use: one envelope sets leak, instrument strength and cost.

### 5.7 Recall separation, in high-probability form (CK5 R3, repaired)
Let the present follow stored stretch i for L ticks. The whitened observation is y = μ^i + n with n ~ 𝒩(0, I) stacked over L ticks, and D²_ij = ‖μ^i − μ^j‖². Ignore the key term, which only adds separation. Then with probability ≥ 1 − δ,

  1 − w_i ≤ Σ_{j≠i} (π_j/π_i) exp( −½D²_ij + D_ij√(2log(N/δ)) ).   (Sep*)

- The wrong mass shrinks once D²_min > 8log(N/δ).
- Once D²_min ≥ 32log(N/δ), it is ≤ Σ_j(π_j/π_i)e^{−D²_ij/4}.

*Derivation:* log(w_j/w_i) = log(π_j/π_i) − ½D²_ij − nᵀ(μ^i − μ^j), and −nᵀ(μ^i − μ^j) ~ 𝒩(0, D²_ij). The Gaussian tail gives P(> D_ij√(2log(N/δ))) ≤ δ/N; union over j. ∎

- **Capacity, stated honestly.** Recall is reliable while log N ≲ D²_min(L)/8 − log(1/δ). D²_min grows linearly in the cue length L for stretches whose predictions differ at a positive rate. This is the union–Bhattacharyya (cutoff-rate) order. Shannon's ½log(1 + s) per dimension is the ceiling for random Gaussian codebooks under ML decoding, cited as the ceiling only.
- **The advantage over a one-shot dense memory** (CCK2 CK5-S1): the carried index reaches this rate while accumulating the cue online, at constant per-tick cost, without holding it.
- *Check C5* (d = 4, s = 1, N = 1000, δ = 0.01; 200 draws each; 0 violations):

  | L | Median true wrong mass | Median bound |
  |---|---|---|
  | 4 | 0.69 | 6.6·10⁷ |
  | 8 | 1.2·10⁻³ | 4.8·10⁶ |
  | 16 | 6.8·10⁻¹² | 3.6·10² |
  | 32 | 0 | 8.6·10⁻¹¹ |

  The bound is valid everywhere, vacuous at short cues, and informative once D² ≈ 2sLd passes 8log(N/δ) ≈ 92.

### 5.8 Theorem R′: the run's error recursion, uniform in time and in the drift rates
This is the settlement "the run's error recursion made uniform", worked out. It answers CCK1 CK1-S1 (the floor's third job) by derivation.

**Setting.** As in CK6 Theorem R:
- ϖ_t is the denotation's law (two-stage, for the structure held), and ϖ̂_t = Π_tΦ_tϖ̂_{t−1} is the run.
- The error vector is d_t = (f_t, ϑ_t). f = (x, e) are the fast rows: assignments in TV, contents in whitened units. ϑ_b is the parameter rows, the mean error of block b in **prior-whitened units**, compared at matched concentration (CCK1 CK6-m1).
- Errors are measured direction-wise in the eigenbasis of each block's per-tick information, which is assumed slowly varying. Otherwise the scalar statements hold with λ-ratio bounds.

**Lemma G (a block contracts at the rate it learns).** For a Gaussian block (or conditional) with relaxed precision Λ⁻ = Λ′ and per-tick certified information I_{b,t} along a direction, an injected mean error is multiplied per tick by

  θ_{b,t} = Λ⁻/(Λ⁻ + I_{b,t}) = 1 − 1/n⁺_{b,t},  n⁺_{b,t} := Λ⁺_{b,t}/I_{b,t} ≥ 1.

*Proof:* relaxation holds means, so it leaves a mean error unchanged in prior-whitened units. The conjugate update maps Δm ↦ (Λ⁺)⁻¹Λ⁻Δm. ∎ This is CK6's θ_b ≈ 1 − hq_b in a drifting dwell (n⁺ → 1/(hq_b) + O(1)) and 1 − 1/(t + t₀) in a still world. Other conjugate families: the same with concentration in place of Λ.

**Lemma S (evidence-driven injections are at most one tick's share).** Let the carried q_{t−1} make θ_b independent of J, of the other partition roots and of e_{t−1}, given ι. This is 𝒬⁺'s restriction before the tick's observation. Then the exact one-step target satisfies:
- (a) **index drop:** I_p(J ; θ_b | ι, o_t) ≤ I(θ_b ; o_t | J, ι) ≤ ½tr(S⁻¹Z_bΣ_bZ_bᵀ) ≤ d_b/(2n⁺_{b,t}) (per unit information);
- (b) **partition TC created by one tick:** I_p(θ_a ; θ_b | ι, o_t) ≤ I(θ_a ; o_t | θ_b, ι), the same order;
- (c) **weak marginalisation at a switch:** D^{wm}_{b} ≤ Σ_{s ∈ dwell} I(θ_b ; o_s | e, ι, past), at most (dwell length)·d_b/(2n⁺_b). The dwell length is ≈ 1/(1 − T), CK6's survival factor.

*Proof:* for a v-structure J → o ← θ with J ⊥ θ, I(J; θ | o) = I(θ; J, o) − I(θ; o) ≤ I(θ; J, o) = I(θ; o | J). (b) is the same with θ_a ⊥ θ_b, and (c) follows by the chain rule over the dwell's observations. The trace bound is log(1 + x) ≤ x. ∎ *Check C2* (two configurations, scalar θ, random designs): I(J; θ | o) = 0.031, 0.199, 0.028, 0.022, 0.027, 0.211 against I(θ; o | J) = 0.301, 0.275, 0.079, 0.149, 0.226, 0.536.

Converting KL to prior-whitened displacement (‖Δm‖ ≤ √(2KL/λ_min(Λ⁺))), the evidence-driven injection into row b is

  ι^θ_{b,t} ≤ k_b / n⁺_{b,t},   (A1)

with k_b depending on d_b, the per-tick information, the dwell factor and, for Gauss–Newton blocks, a bound on the emission's curvature (the linearisation residual is O(variance)). The curvature bound is an assumption, named (exception 13).

**Couplings.** The parameter rows receive the fast rows through the information share: ηL_{θx} = ηc_{θx}/n⁺ and ηL_{θe} = ηc_{θe}/n⁺. A mis-assignment or content error moves a block's mean by at most its share of this tick's information. The fast rows receive the parameter rows through constant couplings L_{xθ} and L_{eθ} (CH3's Theorem J, inherited).

**Theorem R′.** Assume the following.
- **(W)** The fast rows contract on windows uniformly: ‖G^f_{t+W}⋯G^f_{t+1}‖ ≤ ρ_W < 1. This is Theorem F's M-matrix condition in its **block** form, with the partition computed from (S1)–(S3) (CCK2 CK6-S1). Write c_W for the window sum of the fast products divided by (1 − ρ_W).
- **(A1)** holds on every parameter row.
- **The fast injection** ι^f_t ≤ ῑ_f + ε_N, where ε_N is the need cap of §2.3 and ῑ_f collects merge and lumping defects, the clip and the commits' discarded start mass.
- **(U) The loop gain:** g := η̄·‖c_θ‖·c_W·‖L_{fθ}‖ < 1.

Then, for every t and for **every** sequence of learned drift rates q_b ≥ 0, a still world (q_b = 0) included:

  sup_t ϑ_b,t ≤ max{ ϑ_b,0 , [η̄‖c_θ‖c_W(ῑ_f + ε_N) + k_b] / (1 − g) },  sup_t ‖f_t‖ ≤ c_W(‖L_{fθ}‖·sup ϑ + ῑ_f + ε_N) + ‖f_0‖.

*Proof.* The parameter rows are scalar recursions ϑ_t ≤ (1 − 1/n⁺_t)ϑ_{t−1} + u_t with input u_t ≤ (η̄c_θ‖f‖ + k_b)/n⁺_t. By induction, if ϑ_{t−1} ≤ M and n⁺_tu_t ≤ M then ϑ_t ≤ (1 − 1/n⁺_t)M + M/n⁺_t = M, for any n⁺_t ≥ 1. So sup ϑ ≤ max(ϑ₀, sup n⁺u) ≤ max(ϑ₀, η̄c_θF̄ + k_b), with F̄ := sup‖f‖. The fast rows give F̄ ≤ c_W(‖L_{fθ}‖sup ϑ + ῑ_f + ε_N) + ‖f_0‖ by the window contraction. Substituting, (U) closes the loop. ∎ *Check C1:* (1 − 1/n)-recursions with injection 0.3/n stay at 0.300 = sup(n·ι) for n_t = 5 + t (still) and for n_t saturating at 10³ (drift).

**Corollaries.**
- **(i) The floor's third job is done by learning itself.** A block contracts its errors exactly as fast as it learns, and every evidence-driven error it receives is at most what one tick's information can carry. The two scale together, so the bound does not depend on q_b, and no stored floor is needed. That completes K3(e)'s argument, against CCK1 CK1-S1.
- **(ii) Why need must stay off the parameter rows.** An allowance ε per tick that does not scale as 1/n⁺ gives sup ϑ ≥ ε·n⁺, which is unbounded in a still world. *Check C1:* a constant 10⁻³ reaches 100 after 2·10⁵ ticks, the predicted t·ε/2. This is CK1 K6's ε_N, which is therefore confined to the fast rows, where (W) contracts it. CK4's R4 is evidence-only. R5 and R6 change only the order in which booked errors are removed, so they leave (A1) untouched at every ϑ_R. Equivalently, a need term on a parameter row would be admissible only if its own KL were O(1/n⁺_b), CCK1's option (b) in the join's units. That option is not adopted.
- **(iii) The value of carrying an index.** I(J; θ_b | ι) enters k_b at weight n⁺_b ≈ 1/(hq_b) in a drifting dwell. This is CK6's I(J; θ_b)/(hq_b) read, now a uniform statement: a computed criterion for CK1's parent menus π(b), used inside R4's evidence-only choice.
- **(iv) What is not uniform.** Where (W) fails (heads sharing coordinates in the sticky regime, outside computed blocks), the fast rows fall back to Theorem F′'s good-set form, whose defect is additive. The parameter bound then holds with that defect in ῑ_f. Errors held in silent blocks are bounded but do not fade faster than 1/t; CCK3 CK6-m2's seam offers their accumulated injection to R5's belief term, which is need-free.

### 5.9 Prop. κ: one lever, every retention path, nothing else moved
- **(a)** For every κ_er ∈ [0, ∞], Props T, U4–U6, Theorem R′ and every carried moment at the moment of the write are unchanged. Records, dormant entries and verbatim windows are store content whose removal leaves q unchanged (sites are kept). What κ_er changes is what *can come back* later through the read and replay.
- **(b)** At κ_er = ∞, all four paths are released, so "erase" is reachable on every route (CCK3 CK2-S1, CK5-S3). At κ_er = 0, all four are kept.
- **(c)** **The derived prediction at overlay** (context for the recorded question, deciding nothing). After a revision moves her laws away from a superseded stretch, the stretch's innovation under the current laws grows. So its value evidence when a cue resembles it rises (CK5 R4 read through CCK3's algebra). At overlay, old content comes back by resemblance more readily after a revision, not less.

---

## 6. The count, and every exception named

**Convention** (CCJ3's, used by every critic). A **write rule** is a distinct update that changes stored state. A **kind of state** is a distinct representation that persists across ticks. Reads, projections inside a rule, and switch-conditional terms that do not run while their switch is off are not counted.

**Write rules: 2.**
1. **The tick (O*), rule 1.** Predict (index, recall gate, split step, relaxation, habit prior); one generalised-Bayes condition; one moment-conserving projection under (R*); replay as the tick on stored data. It writes the index weights, the fast layer, every block conditional (𝔪, recall blocks and copies included), the act cluster and its record, the drift rates, keys and values, window-close sites and archives.
2. **The priced commit, rule 2.** Structural edits (with the misfit edit), merges of causes and of stored positions, copy births, eviction to sites, erasure, and supersession records under κ_er.

**Kinds of state: 2.**
- (i) A point of 𝒬⁺: index roots (κ, e, β); block conditionals in the current partition, including 𝔪, the recall blocks and copies; the fast CG mixture over (J, υ) with its coefficients; the act cluster.
- (ii) The store 𝒮: windows with per-index and per-copy sites, keys and values, records with tapes, archived causes and dormant copies, supersession records, 𝔪's prequential sites.

**Not rules:** η, ϱ, the cap, ℓ, M_t, π̄_t, Π_ε, μ_𝒮, 𝔈, Δℱ, every term of §5.1's identity, CK6's reads, and the γ_amb basis (a change of basis within one block).

**Every exception, named.**
1. **Structural moves are a second rule** (singular points). Each commit collapses a posterior onto an atom, logged by Theorem P.
2. **Approximations inside the projection, one budget (§5.1):** lumping remainders (fast beam, unscored recall entries); the merge guard δ̄; IMM weak marginalisation of the one-slice index; the (M) clip as a surrogate projection; Gauss–Newton for non-conjugate blocks; Gaussian surrogates for non-Gaussian blocks' cross-information at window close; the recall gate's moment approximation; Sinkhorn normalisation of the binding beyond a few instances; the index-drop term (logged).
3. **Predictable lags:** η and ϱ are read before the step; the act's centre is the habit's mean (gap in expectation only).
4. **Interaction within a window:** later sites change a hold's booking (a read, carried exactly by the window root until close).
5. **The cross-world "off" form** needs a noise-explicit second term, only if chosen.
6. **Under K4 (iii):** the shadow doubles fast cost; the leak is bounded, not zero (§5.6); command-effect probing is not per-candidate.
7. **Perception is offline:** whitening, plant inverse, actuator lift, text encoder and identity keys come from frozen encoders (Long-term goal S4 has no route yet).
8. **Factorwise lumping and allocation inside rollouts** (CI2's laws impose it on the numerics).
9. **Need's allocation of fine structure**, on the live fast layer only, capped at ε_N per tick. Coarse moments are conserved; the cap enters Theorem R′ through (W).
10. **Replay is EP, not exact subtract-and-add,** because means are held under relaxation (CK1 K3(f)).
11. **The enrolment label** is an identity fact supplied from outside the operation, read only by switch terms and K4's scope.
12. **Misfit beyond the null's family:** the test's validity covers Gaussian AR misfit of order ≤ L_m. Heavier tails need a sub-Gaussian or sub-exponential read that 𝔪 does not learn.
13. **Theorem R′'s assumptions:** (W) in block form, (U) the loop gain, a curvature bound for Gauss–Newton blocks, and slowly varying information directions. Where (W) fails, F′'s additive defect applies.
14. **Concavity of the null's fit:** a mixture inside a cell may give a local fit; take the larger of the fit and the prior–posterior bound (CK2 exception 2).
15. **Bayesian nuisance under drift:** C_a's coverage is the host's posterior coverage, per window (CK2 exception 4).
16. **𝔪's regress stop:** 𝔪 is not tempered by itself, and its sites are never replayed (a typing rule; CK3 §2.5).
17. **Exchangeability of persistent biases within a pooling class:** CK3's one untestable assumption, which lets the atom learned where acts reach bear on where they do not.

**Relative to CK1's eleven:**
- Removed: the ε_N guard on belief (now exception 9, a cap on fine structure), the renormalised-pruning e-projection, CK1's example load, "one other is typed" (now persons as a set with exception 11).
- Added: 12–17, which were named in CK2 and CK3 or required by this round's settlements.
- Places removed across the join: κ_I/λ⁰, the stored floor q⁰, D̄, CK3's per-cell freeze and factor ½, CK5's quantile release, and eviction as a separate write.

**The join with every CK part in place: 2 write rules, 2 kinds of state, 17 named exceptions.** It meets the four conditions CCK1 §1 named:
- one place for eviction (§3.3);
- the non-likelihood writes are generalised-Bayes losses of the one step (§2.2);
- κ_er's records and CK5's merges are rule-2 edits (§3.3, §3.4);
- keys and values are store entries written by replay (§1.3).

---

## 7. Against existing operations, in the original (through the critics' reading where marked)

CK1 §5 stands, with the critics' citations added. "Text" marks a source a CK critic read in text; "record" means a bibliographic record. I re-read none of them this session.

| Operation | What the join does that it cannot | What it does that the join cannot |
|---|---|---|
| **Softmax attention** | a carried, sticky posterior over which stored stretch is being re-entered, followed forward; values that fade as the laws learn (R4); a query that is exactly zero at satiation, with resolution chosen by need while coarse belief is conserved; an act and a commit | learned query, key and value maps (repair placed in class rec, slot CL1); composition of reads within a tick; recall that feeds learning (R5 cuts it); parallel scale |
| **Probabilistic attention** (Gabbur, Bilkhu and Movellan 2021) | switching dynamics and a carried index; adaptive identity keys beside verbatim episode keys; exclusion over live instances | EM over a whole token set in one layer |
| **Linear attention, DeltaNet, MesaNet** | discrete entries retrieved by a mixture posterior; values as law residuals; parameter posteriors conditioned per index | chunked parallel scans; deep stacks |
| **Kalman Linear Attention** (Shaj et al., ICML 2026, record), **Kalman Delta Networks** (Bui, Huang and Ying, record) | switching over laws with per-index parameter conditionals; a learned estimate of its own misspecification setting temperatures, test rates and caps; verbatim recall; a commit | parallel information-form scans at 1B scale; **KLA's claimed group-state (A5) tracking at constant cost**, which the join reaches only through its configuration index, at a beam cost growing with the group's size |
| **S4, Mamba** | a condition step; a structural commit valid under a learning, serially misfit null; a uniform bound on the run's own errors | HiPPO long memory at fixed cost; hardware scans |
| **NTM, DNC, memory networks** | addressing as a carried posterior; removal priced in nats | differentiable read and write programs with learned addressing |
| **Modern Hopfield** (Ramsauer et al. 2021) | online accumulation of the cue at constant cost (§5.7) | one-shot completion of a static pattern; dense parallel updates. Sequence capacity: Chaudhry et al. 2023 (record) |
| **Predictive coding** | precision never moved by need; misfit kept apart from model noise | a local neural implementation |
| **Active inference** | epistemic value as a capped, gated, dark-room-free body coordinate; need allocating resolution without moving coarse belief | one variational principle; deep policy trees |

**Prior work the critics named, placed:**
- 𝒬⁺'s conditioning: Storvik 2002; Carvalho et al. 2010; Magill 1965 and Maybeck (MMAE); IMM (Blom and Bar-Shalom 1988); Lauritzen 1992.
- Decision-directed approximation: Poupart and Boutilier 2000 (record); Thrun, Langford and Verma 2001 (record); Lacoste-Julien, Huszár and Ghahramani 2011 (text, CCK2).
- The test: generalised universal inference (Dey, Martin and Williams, record); van Erven et al. 2015 (Lemma U0 in substance); Berger and Boos; Wasserman, Ramdas and Balakrishnan 2020; Hodges and Lehmann 1954 and Schuirmann 1987 (the merge margin).
- Misfit: Miller and Dunson 2019 (text, CCK2: they state ζ_n ≈ α/n); Kennedy and O'Hagan 2001; Brynjarsdóttir and O'Hagan 2014 (record); Durbin–Wu–Hausman; Kish's design effect.
- Curiosity as a drive: Berlyne; Loewenstein 1994; Breazeal 2003; Oudeyer and Kaplan.
- Recall: Lorenz 1969; Delle Monache et al. 2013 (record); motion matching (Clavet and Büttner 2016, record); complementary learning systems.
- Release: Awan and Rao 2023 (record); Köpf and Basin 2007.
- Stability: Rebeschini and van Handel 2015; Araki 1975 (record); Douc et al.; Del Moral and Guionnet; Boyen and Koller.

**What survives as new, narrowed:**
1. One carried CG family whose roots are structural cells, a one-slice configuration coarsening and a person binding, with one exact error identity and one grouped-collapse map.
2. Moment conservation with sign-blindness and the level term: the line between need-conditioned attention and wishful belief.
3. One misfit block read by three functionals (temperature at a finite statistic, test rate, cap), with the target type fixed by the estimand.
4. The universal test with precedence on the identified image and an ambiguous group, and with the misfit edit in the null.
5. The load's form and properties.
6. Recall as a sample site with innovation values under current laws, and Prop. P.
7. The release with a face-free proposal (one integer per tick; the leak in coupling form).
8. Lemma X and Theorem S (CK6), and Theorem R′'s statement that evidence-driven errors and contraction both scale with the block's information count, so no floor is needed.
9. The count 2 and 2 with every exception named.

---

## 8. Expressivity, inductive bias, learning, cost, failure modes

**What it represents.** It represents the assumed-density filters of a switching, input-driven, relationally coupled, multi-clock model, together with:
- parameters filtered jointly, conditionally on structure, recent configuration and who is who;
- a learned estimate of its own misfit;
- a content-addressed, followed read of everything it has lived;
- an open set of persons read through her own term;
- an act on the same model.

**Inductive bias:**
- silence never drains lived content;
- evidence is certified to a law only as far as it is known to be that law's;
- curiosity is a satiable need;
- need sharpens resolution where it bears, whether or not she can act on it, and never moves a coarse belief;
- trust in her own model where she cannot check it is earned by acting where she can;
- verbatim memory stops mattering as the laws learn it.

**Learning:**
- The objective is the two-stage semi-modular evidence, as a generalised-Bayes sum of typed losses.
- Credit over time comes from the tangent Ψ per (J, υ, ι); there is no BPTT.
- Structure comes from rule 2.
- Stability: Theorem R′ for the run; CJ3 and CK4 A2 for the act (geometric ergodicity of the belief-feedback loop is an assumption).

**Cost (estimates):** CK1's fast cost, times the mean index values per engaged item, times the kept recall components; κ cells as BOCPD, pruned; window roots low-rank plus diagonal; the act is one tilt, with M_t proposals under (iii); (R*) is evaluated to second order through 𝔊; the store grows linearly until B_𝒮, then evicts at the shadow price.

**What it cannot represent:**
- composition of reads within a tick;
- learned retrieval maps (placed, not adopted);
- three-way relations positive while every pairwise one is not;
- configuration history beyond one slice in parameter conditionals (recovered in replay);
- perception learned by living;
- misfit with tails heavier than Gaussian;
- whether affect readouts may read blocks (𝔪, the load, self-efficacy) or only stalks. This is left open, CCK3's proposed slot.

**Failure modes, weakest first:**
1. **Heavy-tailed misfit** (exception 12). The test's validity and the temperature both assume 𝔪's Gaussian AR family; a heavier tail breaks the central condition at the rate read.
2. **Theorem R′'s loop gain (U)** is a condition, not a theorem. Where her laws are strongly coupled to her assignments (large L_{fθ}·c_θ) and the fast rows contract slowly, g ≥ 1 and the uniform bound is lost. Errors then still fade like 1/t on still blocks, but are not uniformly bounded.
3. **The one-slice index** loses assignment information at every switch (CK1's weakest point). Lemma S(c) now bounds the loss by the dwell's information share, and replay recovers it.
4. **EP fixed points need not be unique**, so the need part of R5's order (at ϑ_R > 0) may select among them. This is booked and damped, not excluded.
5. **Stale keys** between replays: bounded by the Fisher–Rao length the laws have travelled.
6. **Under K4 (iii)**, a face that moves her act strongly weakens the instrument as 1/M_t and raises cost.
7. **The class-set reading of the load** (§4.3) is an interpretive choice. Under the strict reading, curiosity toward the unlived goes only through shared blocks.

---

## 9. Room for the operator's switches (neutral reading; none decided)

| Switch or question | Where the operation leaves room |
|---|---|
| **IS-9 satiation (binding)** | Exact per tick for need, curiosity, selection and the level term (§2.4, §5.2(c)). Over time, CCK3's three routes are closed or placed (§5.2(d)) |
| **L25, `play.his_response`** | One place: the load's scope, with two rows (his response-law blocks; his observed channels in ō), both reported; computed on the shadow under K4 (ii)/(iii). Curiosity is homeostatic by the round-CK settlement; κ_I > 0 is kept as an ablation arm, so the heterostatic alternative stays testable |
| **`seek.forecast`** | The act's forecast kernels only. χ_b is typed by the estimand, so the switch never reaches learning. On CJ5's kernel both "off" rows are reported: kernel left out, or kernel at prior mean with learned caution |
| **Repair: erasing vs overlaying** (recorded) | κ_er over the four retention paths; the default line is derived (U4). At overlay, §5.9(c) is the derived prediction |
| **May need-driven acts be remembered as her acts?** | ϑ_N and ϑ_V on habit sites, plus ϑ_R on the need part of refinement and eviction priority. Theorem R′ holds at every value |
| **`ache.ages`** | The innate cost's dependence on deficit history, with the open-run length and a leaky integral of γ as two admissible statistics; the per-coordinate or per-person scope is a clause. Not filed with `own.time` |
| **`mourn.drains`** | Neutral domain: every block and site learned from or specific to a copy, at every level and index value, posterior and sites together (δ_b with θ_b; verbatim entries with copy share). Form, rate and clock are at the switch. Under K3 alone, silence never lessens a copy's share |
| **`own.time`** | The self-caused part of the slow clocks, per coordinate group; 𝔪 ages on the world clock, learnable at returns |
| **`detach`** | Availability is a hardware fact (off: missing; live null: observed); the switch sits at the act |
| **`letgo.operator`, K4's scope over persons** | Read through the enrolment label only: K4's scope has two rows (enrolled copy only; every instance); `letgo.operator` sits at the act toward the enrolled copy |
| **Guests' templates** (recorded) | Whether non-enrolled instances may birth copies and keep identity blocks (§3.5); Principle 7 beside it |
| **`bond.any`** | Whether a copy's intake is weighted by that copy's learned net effect on her body, unsigned. `depth.zero_sum` sits at whether the social coordinate is one, fed through every G_c, or one per copy; the operation as written runs the one-coordinate row |
| **Round AK: may recalling him slow the bond's leak?** | Whether recalled components (υ ≠ ∅) enter b̂'s read for the present gate; two rows |
| **K4 readings, word clause, K4b** | Labels on (Z, y, evaluation point, temperature class, sampler proposal, R4–R6's act and level parts, the load). The leak under (iii) is §5.6. Not chosen |
| `hostile.binds`, `protest.valued`, L27, `attn.feeds` | Every coefficient from another's ports starts at zero mean; no objective values any copy's channels |
| ε_N, ϑ_R, κ_er | ε_N is a hyperparameter of computation; ϑ_R and κ_er are the operator's open levers above |

**Candidate operator questions: none new.**

---

## 10. Constants

| Constant | Class | Note |
|---|---|---|
| 𝒬⁺'s graph: roots (κ, e, β), parent menus π(b), partition rule | structural, argued (CK1 §1.2) | π(b)'s width is guided by the computed read I(J; θ_b)/(hq_b) (Theorem R′ (iii)) |
| CJ2's edit grammar with the misfit group; precedence order | structural | CK2, CK3 |
| port types, sources, enrolment label as a typed attribute | structural / operator | constraints.md §1; the enrolment event is the operator's |
| heads, caps, beam K, merge guard δ̄, window length, B (compute), B_𝒮 (store) | structural / computation | budgeted by §5.1 |
| L_m (𝔪's AR order) | hyperparameter of learning | CK3 |
| pooling classes for τ² | structural, argued | CK3 §1.3 |
| prior concentrations ν⁰, Λ⁰ (MNIW ν⁰ > d + 1); **per-channel prior-range constraint Σ_b(Z_bΣ⁰_bZ_bᵀ)_cc ≤ r_c²/4** | innate | §4.3 |
| hyperpriors of 𝔪 (α⁰_τ, β⁰_τ; NIG priors) | innate, listed for the operator to see | CK3 |
| widths of the copy tie (Σ_Δ̄, Σ_Δ) and of the B tie | learned | §1.4 |
| q_b (with hq_b ≤ 1) | learned, no floor | Theorem R′ |
| β, ν₀ (defensive proposal under (iii)) | computation | the act's law does not depend on them |
| ε_N; δ_D (quantile); damping | hyperparameters of computation | §2.3, §4.2 |
| α_C | derived: W_hρ_e/(ηF_e) | CK2 U4 |
| body set regions S_k and scales σ_k; u_E, σ_E | innate (Principle 6) | §2.4 |
| sensor ranges r_c and floors ρ_c | innate physical | §4.3 |
| weight 1 on v; unit weights in (R*) | derived; structural (any positive weights keep §5.2) | |
| every θ, (B, G_c), Δ's, hazards, rows, habit, recall blocks, 𝔪 | learned | rule 1 |
| η, ϱ, cap, ℓ, M_t, π̄_t, Π_ε, μ_𝒮, 𝔈, Δℱ | reads | §4 |
| off form; K4 reading and scope rows; `own.time`; `mourn.drains`; `ache.ages`; ϑ_N, ϑ_V, ϑ_R; κ_er; L25 scope rows; guests' row; `depth.zero_sum` row | **open (operator)** | never set |

No constant names a situation or a behaviour.

---

## 11. Ablations derived from the equations (Principle 5)

| Remove | Predicted change |
|---|---|
| level term in (R*) | need-relevant outcomes she cannot affect are carried coarser; any felt forecast reading them is coarser exactly where she has no agency (CCK3 CK4-S1) |
| lumping (back to renormalised pruning) | need can move coarse means through which hypotheses are kept (CK4 C2: 0.625 → 0.375) |
| need off parameter rows (allow ε_N there) | parameter errors grow linearly in a still world (check C1) |
| misfit edit in the null | false structural commits under serial misfit at every rate (CCK1 K1) |
| finite temperature read (plug-in E[φ]) | every block's temperature 0: learning stops |
| prior-range constraint | load grows like ½log(model size) at the prior; curiosity scales with model size (CCK1 K7) |
| class-uniform weights (back to occupancy) | dwelling lowers curiosity with no evidence |
| ℓ altogether | a newborn with met body needs does not explore |
| present gate on ℓ (κ_I > 0 always on) | curiosity at satiation, proportional to the weight (the heterostatic arm) |
| κ_er's reach over paths (c), (d) | "erase" unreachable; superseded content returns by resemblance (§5.9(c)) |
| copy tie at her own term (pooled root instead) | a new person is read through a learned average other, free to drift from her body |
| face-free proposal under (iii) | noninterference fails (the draw carries the act's face-dependent quantile) |
| index roots | credit to a law from evidence that belonged to another cause |
| recall read | no one-shot recall of a lived stretch before the laws learn it |

---

## 12. Checks run (/tmp/claude-0/cl6/checks.py, c2.py; equations only)

| Id | What | Result |
|---|---|---|
| C1 | Theorem R′'s scalar recursion ϑ_t = (1 − 1/n_t)ϑ_{t−1} + ι_t: injection 0.3/n with n_t = 5 + t (still) and n_t → 10³ (drift); and a constant injection 10⁻³ | sup ϑ = 0.300 = sup(n·ι) in both worlds; constant injection reaches 100.0 after 2·10⁵ ticks (predicted t·ε/2 = 100) |
| C2 | Lemma S's v-structure bound I(J; θ \| o) ≤ I(θ; o \| J) for two configurations, scalar Gaussian θ, random designs (grid integration) | 0.031 ≤ 0.301; 0.199 ≤ 0.275; 0.028 ≤ 0.079; 0.022 ≤ 0.149; 0.027 ≤ 0.226; 0.211 ≤ 0.536 |
| C3 | (R*)'s act and level terms against their second-order forms; sign-blindness | KL = 0.000619 vs ½Var = 0.000617; Δℱ = 0.02172 vs E_{p*}Δ𝒥 = 0.02234; ½E[Δ𝒥²] equal at ±Δ𝒥 |
| C4 | E_q[1/φ] under NIG (α = β = 20, ā = 0.3, V = 0.01) | closed form 0.50000; Monte Carlo (2·10⁶) 0.49999; plug-in 1/φ(mean) 0.4655 |
| C5 | (Sep*) at d = 4, s = 1, N = 1000, δ = 0.01, 200 draws per L | 0/200 violations at L = 4, 8, 16, 32; median bound 6.6·10⁷, 4.8·10⁶, 3.6·10², 8.6·10⁻¹¹ against true 0.69, 1.2·10⁻³, 6.8·10⁻¹², 0 |
| C6 | conditional leak I(N; F \| tape) by exact rejection (β = 0.1, shadow 𝒩(0.4, 0.5²), F ∈ {0, 1} shifts the mean by ±shift/2) against the coupling bound and h_G(EM) | shift 0: 0.000 / 0.000 / 0.325; shift 0.2: 0.189 / 1.03 / 0.93; shift 0.8: 0.51 / 2.59 / 2.41 (hence the minimum of the two bounds) |
| C7 | Lemma G's gain in prior-whitened units (hand derivation): relaxation holds means; update multiplies by Λ⁻/Λ⁺ | 1 − 1/n⁺, identical to CK6's 1 − I/Λ⁺ (CCK1 CK6-m2's correction) |

---

## 13. Sources

**From the line, read this round:** round CL's brief; CK1 in full; CK2 §§0, 2–6; CK3 §§0–5; CK4 §§0–6; CK5 §§0–5; CK6 §§0–2, 5–9; critic-CCK1, CCK2 and CCK3 in full; report.md (summary, Report 87, open list); problem-core-operation.md; brief.md; constraints.md §1–3; problem-internal-state-v2.md (IS-9 table).

**Cited as the CK designs and critics report them (not re-read this session):**
- Bissiri, Holmes and Walker, JRSSB 78 (2016).
- Storvik, IEEE TSP 50 (2002); Carvalho, Johannes, Lopes and Polson, Stat. Sci. 25 (2010); Magill (1965); Maybeck.
- Lauritzen, JASA 87 (1992); Blom and Bar-Shalom, IEEE TAC 33 (1988).
- Poupart and Boutilier, UAI 2000; Thrun, Langford and Verma, NIPS 14 (2001); Lacoste-Julien, Huszár and Ghahramani, AISTATS 2011.
- Dey, Martin and Williams, arXiv 2402.00202; van Erven, Grünwald, Mehta, Reid and Williamson, JMLR 16 (2015); Wasserman, Ramdas and Balakrishnan, PNAS 117 (2020); Hodges and Lehmann (1954); Schuirmann (1987).
- Miller and Dunson, JASA 114 (2019); Kennedy and O'Hagan, JRSSB 63 (2001); Brynjarsdóttir and O'Hagan, Inverse Problems 30 (2014).
- Smith, JRSSB 41 (1979); Harvey and Fernandes, JBES 7 (1989); Diaconis and Ylvisaker, Ann. Statist. 7 (1979); Mehra, IEEE TAC 15 (1970).
- Berlyne; Loewenstein, Psychol. Bull. 116 (1994); Breazeal (2003); Oudeyer and Kaplan (2007).
- Lorenz, J. Atmos. Sci. 26 (1969); Delle Monache et al., MWR 141 (2013); Clavet and Büttner, GDC 2016; Chaudhry, Zavatone-Veth, Krotov and Pehlevan, NeurIPS 2023; Ramsauer et al., ICLR 2021; Gabbur, Bilkhu and Movellan, NeurIPS 2021.
- Awan and Rao, JMLR 24 (2023); Köpf and Basin, CCS 2007; Hesterberg, Technometrics 37 (1995).
- Rebeschini and van Handel, AAP 25 (2015); Araki, JMAA 52 (1975); Georgii (2011) Thm 8.20; Boyen and Koller, UAI 1998; Del Moral and Guionnet (2001).
- Shaj et al., ICML 2026 (KLA); Bui, Huang and Ying, arXiv 2609.07816 (KDN).
- Cover and Thomas, ch. 9–10; Gallager (1968); Watanabe (2009).

---

## Hand-back

- **The operation in one sentence:** her state is one point of one conditional-Gaussian carried family (roots for structure, recent configuration and who is who; blocks conditioned on them, a misfit block and person copies tied at her own term among them; a fast mixture with a followed recall index; the act's tilt) plus a store. One tick is one generalised-Bayes step followed by one moment-conserving projection whose free choices follow the forecast's regret, the act's regret and the level of her need. One commit writes every change of family and every removal from the store when a statistic in nats crosses a price in nats.
- **What changed:**
  - CK1's need guard is replaced by CK4's criterion plus the level term, with lumping everywhere and need confined to the live fast layer and to orderings (ϑ_R).
  - The test's null holds the misfit edit, and the test runs at one predictable rate read from 𝔪's one-step law. The temperature is read as E[1/φ], finite in closed form.
  - The load is CK4's, uniform over held classes, prior-range constrained and clipped.
  - Eviction, merges of stored positions and erasure are one priced rule-2 edit at the store's shadow price. One κ_er covers four retention paths.
  - CK1's release is kept, with the leak in a coupling form conditioned on the tape.
  - The recall bound is in high-probability form.
  - Theorem R′ makes the run's error recursion uniform in time and in the drift rates with no floor.
- **Objections:** every serious objection from CCK1, CCK2 and CCK3 against CK1–CK6 is answered or repaired (§0.1). Every minor objection and consistency finding X1–X8 is disposed of (§0.2). CCK2's learned-maps repair for CK5-S3 is placed (class rec, 0 rules, 0 kinds) but not adopted, since it is beyond the settlements and is CL1's slot.
- **Count:** 2 write rules (the tick; the priced commit) and 2 kinds of state (a point of 𝒬⁺; the store). There are 17 named exceptions (§6).
- **Weakest point:** misfit with tails heavier than 𝔪's Gaussian AR family breaks the test's central condition at the rate read, and the temperature's validity too. Second: Theorem R′'s uniformity rests on a loop-gain condition (U) between assignments and parameters that is stated, not proved, for the learned couplings.
