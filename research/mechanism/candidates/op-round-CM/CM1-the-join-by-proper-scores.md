# CM1: The join written once with round CL's parts. Her state is one point of one carried conditional-Gaussian family plus a store. Rule 1, the tick, is one generalised-Bayes step with influence-bounded sites followed by one moment-conserving projection that also allocates the store at one shadow price. Rule 2, the commit, is one bet on bounded differences of a proper scoring rule, the rule fixed by what the edit changes. The run's errors stay bounded on every path, against an adapting other included; what an adapting other can unsettle is the target, not the run

Designer CM1, round CM (deepening), 2026-12-14. Slot (00-brief.md, CM1 row): *the join written once with round CL's parts. CL6 as host; CL5's misfit block with typed test increments (score-based for content edits, log-loss for edits of the categorical index); the temperature read on the stationary region; the error recursion stated in expectation or bounded per path by CL5's influence weight, and its closed-loop limit against an adapting other stated; eviction placed once as a priced allocation; no precision cap; the exceptions grouped and shrunk, with the unmet goals (perception offline, heavy tails) shown apart; the final count.*

**Read.** Round CM's 00-brief.md; problem-core-operation.md; brief.md (Goal, Long-term goal, Principles); constraints.md §1–3 (and §5's L25, L27); the summary, the open-questions list and Report 88 of report.md. Round CL: CL6 and CL5 in full; CL2 §§0–2, 5; CL4 §§2–4, 6; critic-CCL1.md §§1–2, 4, 6–9; critic-CCL2.md §§1, 3, 5–7, 9; critic-CCL3.md §§1, 5–7, 9, 15.

**No validation was run.** No simulation of her, no scripted partner, no gate, no benchmark. Six short checks of equations (K1–K6, §12) are in /tmp/claude-0/cm1/checks.py. One of them (K3) iterates a scalar inequality along a drawn sequence to confirm a bound's arithmetic; it is not a model of her.

**Independence.** I read no other round-CM design.

**What this design is.** It is CL6 with round CL's parts put in their places, every serious objection the three CL critics raised against CL6 and CL5 (and against the parts of CL2 and CL4 the slot absorbs) answered or repaired, and the exception list grouped and shrunk from 17 to 8, with the two unmet goals shown apart. Four results are new in this text, because the repairs require them:
- **One commit increment, typed by the normaliser** (§3). Every structural edit bets on a bounded difference of a proper scoring rule. The rule is the logarithmic score on a factor whose normaliser is a finite sum (index rows, hazards, mixture weights, categorical channels) and the weighted Hyvärinen score on a factor that is a density on ℝ^d. Both increments are bounded by a predictable quantity, so one threshold, one price and Ville's inequality serve every cell, with no central condition and no tail condition (Prop. T″). The certified rate ϱ, its quantile and Prop. T are retired.
- **Theorem R″** (§5.4): with CL5's weight under an IMQ envelope, a single observation moves a block's conditional mean by at most a fixed multiple of √(per-tick information)/(precision), whatever its size. On every *persistently informative* path (a property of her own record), the run's parameter errors are then bounded uniformly in time and in the drift rates, a still world included. That is the pathwise form CCL1 asked for. It is also why the bound survives a closed loop: it is a statement about the run against her exact law on the path that occurred, whoever generated it.
- **The closed-loop limit** (§5.5): what an adapting other can unsettle is the exact law's own target (the dyad's slow flow), whose stability is joint and is given by the full Jacobian with her fit's dependence on her own policy. Mean-held relaxation changes speed, not target: it cannot stabilise a loop gain with Re μ ≥ 1, and can stabilise complex μ with Re μ < 1 only by separating time scales.
- **No cap, by derivation** (§5.3): the one remaining bound on a block's precision, along directions her own draws do not reach, is the marginal of carrying the persistent bias jointly with the block. It is what Bayes gives, not a clip.

---

## 0. The operation in one paragraph

Her state is X_t = (q_t, 𝒮_t).
- **q_t** is one point of the carried family 𝒬⁺ (CL6 §1.2), a conditional-Gaussian network: index roots ι = (κ, e, β) (structural cells, the one-slice configuration coarsening, the binding of live port instances to person copies); learned blocks θ_b conditioned on the index parts their regressors read; a fast conditional-Gaussian layer over configurations J and per-head recall indices υ; the act's tilt family. Among the blocks: **𝔰**, the misfit block (CL5: per channel group, a Gaussian posterior over the coefficients of a log-tilt of her running predictive), with **the atom** (τ² per pooling class, a persistent bias δ_b carried jointly with each interventional block); the recall blocks; the person copies θ_c = θ_self + Δ̄ + Δ_c; and, per copy, **ϑ_c**, the slow stalk group holding what the other has learned of her (CL4), whose law is her own write rule under the port swap.
- **𝒮_t** is the store: closed windows with sites, keys and values written by replay, records with the act's tape, archived content (causes, dormant copies, superseded versions), and the prequential sites of 𝔰 and the atom.

**Rule 1, the tick:** predict (index, recall gate, split step, one-sided concentration relaxation, the habit prior, (R) for each ϑ_c); condition by one generalised-Bayes step whose world-type sites are weighted score-matching losses at the predictable weight m̂ (exactly Bayes where the world is Gaussian, bounded influence where it is not); project by one moment-conserving grouped collapse whose free choices, the store's retention included, minimise one criterion,

  𝒟_t(A) = KL(p_t ‖ Π_A p_t) + KL(p*[Π_A p_t] ‖ p*[p_t]) + ½(ℱ_t[Π_A p_t] − ℱ_t[p_t])²,

under a compute budget for the fast layer and a stock for the store, with the store's shadow price μ_𝒮 a read. Need enters only the live fast layer (capped by ε_N), and the store's retention at the open exponent ϑ_R, through present gates; it never enters a parameter row.

**Rule 2, the commit:** for every hypothesis edit c (structural edits, merges of causes, copy births), a nonnegative product of bounded bets on S_c(null; o) − S_c(c's plug-in; o), with S_c the logarithmic or the weighted Hyvärinen score as c's type dictates, crosses the price F_c/ρ_c. The null holds the tilt edit and the adaptation component ((adapt)) by precedence, for attribution; validity needs neither to be the truth.

**The one-line form:**

  X_{t+1} = ( C_t ∘ Π_{A_t} ∘ normalise ∘ ⟦tick⟧^{m̂}_h )(X_t ; o_{t+1}),  A_t = argmin_{A ∈ 𝒜(B, B_𝒮)} 𝒟_t(A),  C_t = commit every c with E_t(c) ≥ F_c/ρ_c,   (O″)

with h the handler (living, replay, rollout, shadow), ⟦tick⟧^{m̂} the predict-and-condition step with weighted sites, 𝒜(B, B_𝒮) the choices allowed by the two budgets, and C_t the identity whenever no e-process crosses its price.

**The count (§6): 2 write rules, 2 kinds of state, 8 named exceptions in 4 groups, and 2 unmet goals shown apart** (perception offline; heavy tails in the live belief before a tilt commits).

---

## 0.1 Objection ledger

Every serious objection the three round-CL critics raised against CL6 and CL5, and against the parts of CL2 and CL4 this slot absorbs, with its answer or repair and where it lives.

### Against CL6

| Critic | Serious objection | Answer or repair | Where |
|---|---|---|---|
| CCL1 S1 | The temperature η = 1 ∧ E_q[1/φ] integrates the precision formula over non-stationary draws, so it is anti-conservative near a unit root (0.010 against 0.005 at ā = 1), and more posterior spread raises η | **Repaired.** The temperature is read on the stationary region: η_c = 1 ∧ E_𝔰[π_c(β)·𝟙_stat(β)], with π_c the inverse long-run variance of the group's innovations as a function of 𝔰's coefficients and 𝟙_stat the stationarity indicator. Non-stationary mass reads zero precision. What anti-conservatism remains inside the region is at most the posterior variance term (check K1: excess over the plug-in ≤ V in every case, 0.0104 at ā = 0.95, 0.0050 at ā = 1), so it is O(1/n_𝔰) and vanishes as 𝔰 learns. The test no longer reads a rate from 𝔰 (§3), so the temperature is the one read of 𝔰 that needs a risk attitude, and it now has a conservative one | §4.2, §5.2 |
| CCL1 S2 | Theorem R′ is stated per path but Lemma S bounds an average; pointwise the index-drop term does not scale as 1/n⁺ (0.165 against 0.00058 at n = 1000) | **Repaired both ways.** (E) At m ≡ 1 (Gaussian sites), R′ holds for E[ϑ_t] in open loop, as CCL1's repair states. (P) With the join's weighted sites, Theorem R″ holds on every path that is persistently informative: a single observation moves a conditional mean by at most √(ηa)·c_m/Λ⁻ (c_m finite by the IMQ envelope, check K2), and the error is bounded uniformly in t and in q_b. The injection is measured directly in prior-whitened mean units, so no KL-to-displacement conversion (and no average) is needed. The join runs the weighted sites, so (P) is the theorem of the join and (E) its m ≡ 1 limit | §5.4 |
| CCL2 S1 | R′ holds only in open loop (CL4), and exception 12 (tails) removes the test's validity rather than weakening it | **Both repaired.** (a) R″'s pathwise form is a statement about the run against her exact law on the path that occurred, so it holds in closed loop, against an adapting other included. What does not hold uniformly against an adapting other is the stability of the exact law's target, which is joint; §5.5 states it with the full Jacobian. (b) Exception 12 is retired: the commit bets on bounded proper-score differences, valid with no tail condition (Prop. T″; CL5's S3–S4) | §3, §5.4, §5.5 |
| CCL2 S2 | Eviction is labelled a commit but is a Lagrangian allocation with no null | **Repaired (X1's settlement).** Every exit from the store (eviction, graded coarsening of a stored stretch, merges of stored positions, release of archived and superseded content) is rule 1's projection applied to the store, at one shadow price μ_𝒮. Rule 2 is reserved for hypothesis edits, each with an e-process and an error guarantee. The count stays 2/2; the convention is stated once (§6) | §2.4, §6 |
| CCL3 S1 | The load's class set includes dormant copies and archived causes, so curiosity is drawn toward the absent and the superseded by default, coupling κ_er and `mourn.drains` to curiosity | **Repaired, and widened to the store.** The class set's scope over dormant copies and archived content is one place with two rows (in; out), both reported, with the derived prediction beside each. The same class-uniform measure, with the same scope place, values stored content (§2.4), so the load and the store's retention cannot disagree about who counts. Which row the operation runs is a place, not a choice; nothing is decided | §4.3, §9 |

### Against CL5

| Critic | Serious objection | Answer or repair | Where |
|---|---|---|---|
| CCL1 S1, CCL3 S2 | The score-based test is blind to proportions between well-separated regimes, so edits that only reweight configurations, hazards or rows would hardly ever commit | **Repaired by typing the score, not the rule.** A cell that changes only categorical factors (finite-sum normalisers) bets on log-score differences; a cell that changes a density factor bets on weighted Hyvärinen differences. Both are bounded proper-score differences with predictable bounds, so one rule, one threshold and one price hold. A categorical increment is bounded by the weight ratios whatever the tails (check K4: [−0.384, 0.598] within [−0.406, 0.811] under t₁.₂ components). No floor on index weights is needed: the bound B_s is read predictably, and where it is infinite the bet that tick is zero | §3.2, Prop. T″ |
| CCL2 S1 | The test's device is prior (Choe and Ramdas; Henzi and Ziegel; Martinez-Taboada and Ramdas) | **Cited and narrowed.** What survives is the composition: bounded proper-score bets inside a precedence grammar of structural edits with a confidence-set nuisance, with the score typed by the normaliser, so that unnormalised (energy-based) density edits and categorical edits are tested by one rule | §7 |
| CCL2 S2 | The learned weight is the Student-t filter's weight | **Cited and narrowed** (Lange, Little and Taylor 1989; Ting, Theodorou and Schaal 2007; Agamennoni, Nieto and Nebot 2012; Roth et al. 2013). What survives: the weight is read from a score-matching tilt of her own running predictive, so it needs no t-likelihood, keeps the integration-by-parts correction, and reaches the temperatures, the test's bound and R″'s pathwise constant through one block | §7 |
| CCL3 S1 | Bounded influence slows learning from one singular event, in laws and in structure, which touches round AB's question | **Repaired by placement, nothing decided.** (a) m̂ enters only the learning copies' sites and the commit's increments; it never enters the store's retention, the recall gate or the recall value, so a singular stretch stays fully stored and, because its innovation is large, salient to recall, and can teach later through replay. (b) A newborn's 𝔰 sits at β = 0, so she learns fully from her first extremes; discounting is itself learned. (c) The derived prediction stands beside round AB's question: a singular event moves her laws less the more heavy-tailed she has learned that stream to be; its memory is untouched | §2.2, §9 |

### Against the parts of CL2 and CL4 absorbed here

| Critic | Serious objection | Answer or repair | Where |
|---|---|---|---|
| CCL1 CL2-S1, CCL2 CL2-S3, CCL3 CL2-S3 | The precision cap holds means, so it saves no rate; the join does not need it; it gives the load a floor | **Not adopted.** No cap, no stock on blocks. R″ gives the run's bound without one. The only bound on a block's precision that remains (along directions outside her draw's reach) is the marginal of carrying δ_b jointly, derived in §5.3; it is Bayes, not a clip | §5.3 |
| CCL1 CL2-S2, CCL3 CL2-S2 | Need reaches forecast leads and, through one shared price, the laws and the commit's bar | **Not entered.** The store's allocation reads need through present gates only, at ϑ_R; its price μ_𝒮 prices only store content, which carries no parameter row (sites are kept); the commit's bar has no budget term (CL2 §2.9's added read is not adopted). So need reaches no law and no commit | §2.4, §5.6 |
| CCL3 CL2-S4 | Read weights that forecast presence drain an absent person's detail by default | **Repaired at the store's value:** stored content is valued class-uniformly (each held class once, never by forecast occupancy), so absence alone lowers nothing; the drain is `mourn.drains`'s, at its place | §2.4, §9 |
| CCL1 CL4-S1, CCL2 CL4-m1 | C4(d) is false (forgetting can stabilise complex μ by separating rates); the spectrum omits her fit's dependence on her own policy; with block speeds the condition is D-stability | **Stated as the closed-loop limit** with the full Jacobian, the corrected (d), and D-stability for block speeds | §5.5 |
| CCL1 CL4-S2 | The (adapt) component is not exact under linearisation, so the central condition fails | **Repaired by the increment.** Under bounded proper-score bets, validity needs only that some null member is no farther than the alternative's plug-in; (adapt) gives attribution and power, not validity | §3.3 |
| CCL3 CL4-S1 | With `seek.forecast` "on", acts are scored through his learned state: bounded opponent shaping | **Placed:** three rows for the switch; L27 at a divergence bound on (R)'s forecast, apart | §9 |

## 0.2 Minor objections, dispositions

| Source | Point | Disposition |
|---|---|---|
| CCL1 CL6-m1 | Lemma S's trace bound is off by one | Retired with Lemma S's role in the pathwise theorem; in (E), ½log(n⁺/(n⁺ − 1)) ≤ 1/n⁺ for n⁺ ≥ 2 (k_b doubles), with n⁺ < 2 in the initial term |
| CCL1 CL6-m2 | Π_ε's first term is identically zero | Dropped; the store's value is the recall-predictive part of 𝒟 (§2.4) |
| CCL1 CL6-m3 | The leak's range | π̄_s ≤ M_s/2 (CL6 §5.6 otherwise kept) |
| CCL1 CL6-m4 | Eviction has no null | Moved to rule 1 (above) |
| CCL1 CL6-m5, CCL3 CL6-m4 | The class set's innate unlived classes | Kept (innate items enter at birth); flagged as an interpretive choice (§8 failure 6) |
| CCL1 CL5-m1 | "No tail condition" trades for a C¹ density | The null is stated as E_Q[X_s ∣ past] ≤ 0, always defined; the weighted-Fisher reading is given only for smooth Q; clipped channels carry a boundary-vanishing factor in m̂ (§2.2) |
| CCL1 CL5-m2 | The weight loop | Cut: 𝔰's own sites use the fixed reference weight m_ref = m_IMQ(c_max); the learned weight acts only in learning copies and the test |
| CCL1 CL5-m3 | The learning copies' estimand changes | The denotation is the generalised-Bayes posterior with these losses (CL6's (GB)); Lemma G is restated with weighted information (§5.4) |
| CCL1 CL5-m4 | The living copy keeps unbounded influence until a tilt edit commits | Stated; it is the remainder of the heavy-tail goal, shown apart (§6, U2) |
| CCL1 CL5-m5, CCL2 CL5-m2 | The seam is a power seam | Exception D1 (§6) |
| CCL2 CL5-m1 | S3 bites only under misspecification | Stated beside Prop. T″ |
| CCL2 CL5-m3 | Perturbed KSD as the preferred route to keep one increment | Compared in §3.4; not adopted, with the reason |
| CCL2 CL6-m1 | Cite the averaging lemma | Cited beside R″ (Robbins–Siegmund; Kushner–Yin) and the claim narrowed |
| CCL2 CL6-m2 | Exception 7 narrowed by CL3 | §6 (U1) |
| CCL3 CL6-m1 | Class-uniform averaging dilutes a newborn class | The log-mean-exp alternative is recorded as a second admissible form (innate temperature), not adopted; both keep L1–L5 |
| CCL3 CL6-m2 | Group the exceptions | §6 |
| CCL3 CL6-m3 | Say which `mourn.drains` row runs | The operation as written runs the no-drain row; the drain is switch-conditional (§9) |
| CCL1 CL4-m1, m2 | P_c depends on her whole history; (R) in matrix form | Stated: P_c is a deterministic function of her record (acts and her observations) under linearisation; ϑ_c is d_u × d_Φ, gain right-multiplying |
| CCL1 X7 | Symbol clashes | υ for the recall index throughout; d only for dimensions |

---

## 1. Objects

### 1.1 Kept from CL6
The box (her body B, context C, command u = (y, v, τ, s, k), sensors with ranges r_c and floors ρ_c, the actuator lift, the frozen text encoder), R1′ (a wire computed from her state is a forward port, never evidence), the index roots (κ, e, β), the fast layer over (J, υ), the act's tilt family, the copies rooted at her own term, the enrolment label read only by switch terms and K4's scope, and the handlers. CL6 §1 stands except where this section says otherwise.

### 1.2 What changes in 𝒬⁺
- **𝔰 replaces 𝔪's continuous part.** Per channel group c, a Gaussian posterior 𝒩(β̄_c, Λ_c⁻¹) over the coefficients of the log-tilt h_β(u; z) = Σ_jβ_jφ_j(u; z) of her running predictive p_t, read projected onto the convex normalisable set 𝔅 (CL5 §2.3). The dictionary is CL5's: serial mean on bounded lagged innovations, dispersion, a three-point tail grid, skew, a radial tail. It contains 𝔪's AR-and-scale part at m ≡ 1 with a single Gaussian predictive (CL5 Prop. S5(c)).
- **On categorical channels** (a channel whose predictive is a finite distribution), the tilt is written by log-loss: the normaliser is a finite sum, so the conjugate-in-natural-parameters site needs no Stein operator. This removes CL5's open item "discrete channels need a discrete Stein operator".
- **The atom is kept** (CK3): τ² per pooling class and δ_b carried jointly with each interventional block θ_b. Its group-2 moment metric is the weighted information H_b (CL5 §4.5).
- **ϑ_c per copy** (CL4 §2.2): a slow stalk group of the fast layer, d_u × d_Φ, restricted to a learned low-rank subspace; its law (R) is her own conditioning under the port swap, driven by her emitted acts, with his relaxation at his learned rate q_c and noise Q^ϑ_c. P_c, his precision about her, is a read of her record under the linearisation.
- **No cap, no stock on blocks.** CL6 §4.2's "cap" is removed as a read: what it stated is a consequence of the joint carriage of δ_b (§5.3).

### 1.3 The store 𝒮
As CL6 §1.3, with two changes:
- **Archived content** is one category: archived causes, dormant copies, superseded block versions, and windows whose provenance lies under superseded content. Each is written by rule 1 (archiving) at the moment of supersession and carries a tag s(x) ∈ {live, superseded}.
- **Supersession records** as a separate kind of record are gone: a superseded version *is* an archived entry, retained or released by the store's allocation with the one lever ω_er (§2.4).

Content enters the store only by rule 1 (window close, archiving, keys and values written by replay) and leaves only by rule 1's allocation. The parameter half of q is a projected cache of the store's sites, the learned rates and the index weights (CL6 §1.3), so the kinds stay two.

---

## 2. Rule 1: the tick

### 2.1 Predict
CL6 §2.1 unchanged (index transitions with IMM mixing; the recall gate restricted to stored entries; the split step with recall terms; one-sided concentration relaxation ν′ = ν − hq_b(ν − ν⁰)₊ with means held, on every block, 𝔰 and ϑ_c's parameters included; the habit prior), plus, per copy, (R)'s predict of ϑ_c at the current means with Gauss–Newton covariance (CL4 §3.1).

### 2.2 Condition: one generalised-Bayes step with influence-bounded sites
  p_t ∝ q⁻_t · exp( −Σ_{typed sites} w_site · loss_site ).   (GB)

**The weight.** One predictable scalar weight per channel group,

  m̂_t(u) = m_𝔰,t(u) · m_IMQ(u ; c_max) · b_c(o),  m_𝔰,t(u)² = clip_{[m²_min, 1]}(1 − ∂_r h^{rad}_{β̄_{t−1}}(u)/r),  m_IMQ(u; c)² = (1 + ‖u‖²/c)⁻¹,   (W)

with u = S_t^{−½}(o − ŷ_t) the whitened coordinate of her run predictive, h^{rad} the radial part of 𝔰's tilt (CL5 §3.5), c_max a large hyperparameter of learning, and b_c a smooth factor that vanishes at the bounds of a clipped sensor channel (≡ 1 on unclipped channels; CCL1 CL5-m1).
- The product with the IMQ envelope replaces CL5's two weights (a learned m for learning, m̂ = min(m, m_IMQ) for the test) by **one smooth weight used by both**. Its influence constants are finite whatever 𝔰 has learned: sup m̂²‖u‖ ≤ √c_max/2 (since m_𝔰, b_c ≤ 1), and sup |m̂ ∂_u m̂| ≤ 9/(16√(3c_max)) + sup|m_𝔰 ∂_u m_𝔰|, the last finite once the clip in m_𝔰 is taken smooth (a softplus clip; the hard clip of CL5 has a jump in its derivative). Check K2 gives the envelope's exact constants, √c/2 and 9/(16√(3c)). This is what makes R″ pathwise.
- **In a Gaussian world** m_𝔰 = 1, and m̂ = m_IMQ(c_max) departs from 1 only where ‖u‖² is of order c_max, an event of Gaussian probability e^{−O(c_max)}. So the sites are Bayes's except on events her own model says are negligible (CL5 Prop. S5 to that order).
- **𝔰's own sites** use the fixed m_ref = m_IMQ(c_max), not m̂, which cuts the loop m → 𝔰 → m (CCL1 CL5-m2).

**The losses.**
- **World observation, learning copies:** the diffusion score-matching loss with M = m̂S^{½} (CL5 §4.1), whose site for a location block is precision += η_b m̂² ZᵀS⁻¹Z, score += η_b[m̂² ZᵀS⁻¹(o − ŷ) − 2m̂ Zᵀ∇_o m̂], at temperature η_b (§4.2).
- **World observation, living copy:** exact Gaussian conditioning, untempered and unweighted, as in CL6 (perception changes only through a committed tilt edit; CL5 §3.3).
- **𝔰:** the conjugate site Λ_c += η_𝔰 G_t, h_c −= η_𝔰 b_t, with b_t the Stein innovations of her run predictive (exact for her mixture; CL5 Prop. S1) and G_t their Gram, at m_ref. η_𝔰 is CL5 §3.4's self-read, finite because every feature's gradient is bounded at m_ref.
- **Two-group moment loss (M*)** for interventional blocks, with group 2 read in the weighted score ψ_b; χ_b typed by the estimand (CL6 §2.2).
- **Habit record loss; innovation losses** for q_b (Mehra) and for 𝔰's ageing; (R)'s conditioning of ϑ_c through what his displayed signals reveal (CL4 §3.2).
- **Evaluation points under R5** use need-free recall scoring (CL6 §2.2).

**Where m̂ does not reach** (CCL3 CL5-S1): the living copy, the store's retention, the recall gate and the recall value. A large innovation stays a large value in the store, so a singular stretch is salient to recall and can teach later through replay, at the learning copies' weight at that later time.

### 2.3 Project: one grouped collapse, need confined
CL6 §2.3 kept: lumping with fixed groups everywhere (every coarse moment conserved, no renormalised pruning), the criterion 𝒟_t, choices R1–R5 with need confined (full 𝒟 on R1–R3 within KL(p ∥ Π_Ap) ≤ min_{A′}KL + ε_N; KL only on R4; the need part at ϑ_R on R5), act and level parts computed on the shadow belief under K4 (ii)/(iii). R6 (eviction offer order) is replaced by §2.4.

### 2.4 The store's allocation: one place, one price, in the projection
**The value of an atom of the store.** An atom x is a whole entry or, for a stored stretch, one direction of its value or key in the law-whitened basis (CL2 §2.5). Its value is the store's part of 𝒟, class-uniform:

  V(x) = (1/|𝒞ℓ_t|) Σ_{s ∈ 𝒞ℓ_t} [ KL(p^run_s[𝒮] ‖ p^run_s[𝒮 ∖ x]) + ϑ_R·( KL(p*_s[𝒮 ∖ x] ‖ p*_s[𝒮]) + ½(ℱ_s[𝒮 ∖ x] − ℱ_s[𝒮])² ) ] · ω(x),   (V)

- p^run_s[·] is the recall predictive in class s's situation (the configuration posterior of its sites if lived, its stationary predictive if not), with and without x. This is CL6's Π_ε with its zero first term dropped (CCL1 CL6-m2).
- The act and level parts are present-gated (every term carries γ_t), so they vanish at satiation (IS-9); under K4 (ii)/(iii) they are computed on the shadow.
- **𝒞ℓ_t** is the load's class set, with the same scope place over dormant copies and archived content (§4.3). Each class counts once, whatever its forecast occupancy, so absence alone lowers no value.
- **ω(x) = 1 for live content and ω_er for superseded content.** ω_er ∈ [0, ∞] is the one erase-or-overlay lever, reaching all four retention paths because there is one allocation (CL2 §2.6). ω_er = 0 releases superseded content at the next allocation; ω_er = ∞ never coarsens it. No value is chosen.

**The allocation.** With r(x) the atom's rate in nats (its code length beyond the laws as side information), the store keeps x iff

  V(x) > μ_𝒮,t · r(x),  μ_𝒮,t = inf{ μ ≥ 0 : Σ_{x kept at μ} r(x) ≤ B_𝒮 }.   (Alloc)

- μ_𝒮 is a read (a water level found by bisection), zero below budget. The strict inequality means that content of zero value is released even at μ_𝒮 = 0, and content of positive value is never released below budget.
- **Eviction is the endpoint** of graded coarsening: a stretch loses directions one by one as their value per nat falls below μ_𝒮, and is reduced to its sites when none is left (CL2 §2.5). **Merges of stored positions** are Lloyd steps on the store's codebook, made iff their distortion (w_iw_j/(w_i + w_j))‖k_i − k_j‖² in the read metric is below μ_𝒮 times the rate saved (CL2 §2.4).
- **Sites are kept,** so q is unchanged by any store allocation: no parameter row receives an injection from it (R″ untouched), and no coarse moment of the live belief moves.

**Why here and not in rule 2** (CL2's argument, which CCL1 and CCL2 accept): a coarsening is not a hypothesis. It has no null to falsify and no false-commit error to control. Putting it in rule 2 gave rule 2 two meanings (an e-process crossing a price; a knapsack crossing a shadow price). Here rule 2 has one meaning. The cost is that rule 1 now removes store content, which CK4 already counted so, and CCK1 X6's purpose (R′ and conservation unaffected) holds because sites are kept.

### 2.5 The act and its draw
CL6 §2.4–2.5 unchanged: one Gibbs tilt of the habit at its predictable centre, present gates γ_{t,k} = 1 − exp(−c_k(b̂_{t,k})) exactly zero on S_k, curiosity as the transported cost of the innate load coordinate E with v_t evaluated with E's term removed; under K4 (iii) exact rejection from a face-free proposal, with the leak in coupling form (range π̄_s ≤ M_s/2). The forecast 𝒥 rolls (R) forward; whether the path through ϑ_c counts is `seek.forecast`'s three rows (§9).

---

## 3. Rule 2: the commit, one bet on proper-score differences

### 3.1 Definition, stated once
Rule 2 writes every change of the family's structure that is a hypothesis: structural edits (CJ2's grammar with the tilt group), merges of causes, copy births, the (adapt) group's commits. Each is triggered when a nonnegative e-process, built from bounded proper-score differences with predictable bets, crosses the price F/ρ in its own units (an e-value against a code-length prior). Nothing else is rule 2.

### 3.2 The increment, typed by the normaliser
For head h, lineage i from window start a, edit cell c = (e, k), precedence null 𝒩(e), and confidence set C^n_a (CK2's prior–posterior-ratio set at level α_C):

  X_s(n, θ; c) = S_c(p_{n,θ,s} ; o_s) − S_c(p^{plug}_{c,s} ; o_s),
  E_t(c) = inf_{n ∈ 𝒩(e)} inf_{θ ∈ C^n_a} Π_{s=a}^{t} ( 1 + λ_s X_s(n, θ; c) ),  λ_s ∈ [0, 1/(2B_s)] predictable,  B_s := sup_{o, n, θ ∈ C} |X_s|,
  commit c ⇔ E_t(c) ≥ F_{e,k}/ρ_{e,k}.   (T″)

- **The score S_c** is fixed by the cell's type τ(c):
  - **τ(c) = cat** iff the edit changes only factors whose normaliser is a finite sum (index rows and hazards, mixture weights over fixed components, the binding's priors, the law of a categorical channel), with every density factor held: S_c = −log p (the logarithmic score).
  - **τ(c) = den** otherwise (an edit that changes any density factor: a continuous emission, a tilt, a law's coefficients): S_c = S^{m̂}, the weighted Hyvärinen score ½‖M̂ᵀ∇log p‖² + ∇·(M̂M̂ᵀ∇log p) with M̂ = m̂S^{½} (CL5 §4.3).
  - Under CJ2's precedence (fewer and lower-order groups first), a cell is of one type; an edit that would change both is two cells, the categorical one first. So each cell carries one increment, and Ville applies per cell.
- **The plug-in** p^{plug}_{c,s} is the cell's predictive at its posterior mean θ̄_{s−1} (the continuing cell's for s < k), predictable (Dey, Martin and Williams's online form).
- **For cat cells,** the null's members hold the continuing density factors, so the predictives differ only in weights over the same components, and log(Σ_J w_J f_J / Σ_J w′_J f_J) ∈ [min_J log(w_J/w′_J), max_J log(w_J/w′_J)] for every o, whatever the components' tails (check K4). So B_s = sup_{θ ∈ C} max_J |log(w^{n,θ}_J/w^{c}_J)|, computed before o_s.
- **For den cells,** B_s is finite because m̂ ≤ m_IMQ(c_max) and C is bounded (CL5 §4.3; CCL1 §7.2).
- **Where B_s = ∞** (a null member in C gives some component weight near zero against the alternative), λ_s = 0 for that tick: no bet, no loss of validity, no power that tick. No structural floor on index weights is needed. (The Dirichlet plug-in has positive weights, and C's prior–posterior-ratio set excludes the boundary for components with positive counts, so this happens only for components she has never seen engaged.)
- **λ_s within its range is chosen for growth,** not validity: the clipped Kelly fraction λ*_s ≈ 𝔼̂[X]/𝔼̂[X²], read for den cells from 𝔰 (the expected advantage is a difference of weighted Fisher divergences, each estimated by the tilt) and for cat cells from the index posterior. CK2's engagement weight w_s(i) multiplies it; any predictable value in range is valid.

### 3.3 What the null holds, and why validity needs none of it
𝒩(e) holds the continuing structure and every e′ ≺ e at every start k′ ∈ [a, t]. Two components are in it by precedence:
- **the tilt edit** (i, {𝔰}) (CL5 §4.6, in place of CK3's misfit edit): a child whose emission carries e^{h_β} with β free, fitted in hindsight. It precedes content edits by CJ2's clause (i);
- **(adapt)** for every content edit on a copy's blocks (CL4 Prop. C2(b)): the continuing structure with ϑ_c following (R), its parameters (q_c, σ²_c, Φ_c's deviations) fitted in hindsight, a one-dimensional search over memories given the rest. Its image under the identification map lies in Own_id where it is outside his fast response's image, so it precedes world content edits there, and is ambiguous (γ_amb) elsewhere.

**Under bounded proper-score bets, validity needs no null member to be the truth** (Prop. T″). These components are there for **attribution and power**: without the tilt edit, a content edit could commit by absorbing serial or tail misfit; without (adapt), a world edit could commit for a change her own acts produced in him. With them, the null holds whenever the preceding explanation is no farther from the world, in the cell's divergence, than the edit's plug-in. That answers CCL1 CL4-S2: the linearisation residual of (R) no longer breaks validity; it only costs (adapt) some attribution power, which falls to the tilt edit's serial features.

### 3.4 Why typed scores and not the perturbed Stein test
CCL2 (CL5-m3) names the field's repair for proportion blindness: perturb the sample by a Markov kernel that leaves the target invariant (Liu, Duncan and Gandy 2023), here her own predict kernel. I do not adopt it, for three reasons. (i) It is a goodness-of-fit device for one model, while the commit compares two predictives; the comparison form with a proper score is what makes the null "no farther than the alternative". (ii) For categorical factors the normaliser is a finite sum, so nothing is gained by avoiding it, and the log score is the growth-optimal choice for exactly the edits the Stein score misses. (iii) It would add a sampling step per tick per open cell. Typing by the normaliser is one rule with a typed argument, as the generalised-Bayes step's sites are typed; it adds one exception (D1), which the perturbed test would not remove either (its divergence is still not KL).

### 3.5 Kept from CL6
Hazards, threshold and code length (CK2 §3.6); merges of causes with the interval-null margin and the drift η·r²/8; her own act first only where her draw identifies, with the Schur-form rate and ties as linear-subspace constraints; copy births and the guests'-templates place (CL6 §3.5).

---

## 4. Reads (none stored, none a rule)

### 4.1 The weight
m̂ of (W), read before o_t.

### 4.2 Temperature, on the stationary region
For channel group c, the tilt's serial and dispersion coefficients determine the group's innovation law to second order: completing the square in −½u² + β_d u² + Σ_ℓβ_ℓuz_ℓ gives AR coefficients a_ℓ = β_ℓ/(1 − 2β_d) and innovation variance ratio σ̃² = 1/(1 − 2β_d), so the inverse long-run variance is

  π_c(β) = (1 − Σ_ℓa_ℓ)²/σ̃² = (1 − 2β_d − Σ_ℓβ_ℓ)²/(1 − 2β_d)   on 𝔅_stat,   π_c := 0 off it,   (π)

with 𝔅_stat ⊂ 𝔅 the set where the lag polynomial 1 − Σ_ℓa_ℓz^ℓ has its roots outside the unit circle (check K1b: the two forms agree, 0.3125). Then

  η_b = 1 ∧ 1/λ_max( H_b^{−½}( Σ_c φ̂_c H_{b,c} )H_b^{−½} ),  1/φ̂_c := E_𝔰[ π_c(β) ],   (T)

with H_b the m̂²-weighted information. Properties (Prop. 5.2): finite under every 𝔰 posterior (π_c is bounded on 𝔅_stat); zero precision on non-stationary mass, so near a unit root η falls rather than rises; inside the region the excess over the plug-in is at most the posterior variance term, O(1/n_𝔰). The ceiling at 1 is SafeBayes's. Under heavy tails η stays positive because the weighted estimating function is bounded (CL5 Prop. S7).

### 4.3 Information load
CL6 §4.3's (L*), class-uniform, prior-range constrained, clipped at its prior value, scope rows for his response-law blocks and his observed channels, computed on the shadow under K4 (ii)/(iii). **One added place** (CCL3 CL6-S1): whether 𝒞ℓ_t includes dormant copies and archived content. Two rows, both reported:
- **in:** uncertainty about a class she no longer meets rises in silence under relaxation (L3), so curiosity toward the absent and the superseded rises with time;
- **out:** only classes engaged in a window (and innate items) count, and curiosity about the absent and the superseded is zero until they re-engage.

The same row governs (V), so what she keeps and what she is curious about share one boundary. Whether superseded content exists at all to be counted is ω_er's (at ω_er = 0 it is released), so the coupling CCL3 found is now explicit and in one place.

### 4.4 Others
CL6 §4.4's list, with these changes: ϱ, its quantile δ_D and the cap are gone; B_s, λ_s, μ_𝒮, V(x), P_c, the loop gain and the persistence statistic ι_W (§5.4) are added.

---

## 5. Propositions

CL6 §5.1 (the projection's exact error identity), §5.2 (need changes resolution, never coarse belief; sign-blind; salience-complete; exactly zero at satiation), §5.5 (the load: capped, dwell-free, satiable, zero on unreachable directions, newborn classes visible), §5.6 (the release) and §5.7 (recall separation in high-probability form) are kept as written, with the minor corrections of §0.2. What follows is new or restated.

### 5.1 Prop. T″ (one threshold, both increments, no tail or central condition)
Fix a cell c = (e, k) of type τ(c). For every world law Q in

  H₀(e, k) = { Q : ∃ n ∈ 𝒩(e), θ° ∈ C^n_a with E_Q[X_s(n, θ°; c) | 𝓕_{s−1}] ≤ 0 for all s ≥ k },

and every stopping time, P_Q(sup_t E_t(c) ≥ F/ρ) ≤ ρ/F, and P_Q(c commits from k) ≤ ρ/F + P_Q(θ° ∉ C^n_a).

*Derivation.* (1) E_t(c) ≤ K_t := Π_s(1 + λ_sX_s(n, θ°; c)), since the infimum is at most its value at (n, θ°). (2) |λ_sX_s| ≤ ½, so every factor is positive. (3) Under H₀, E[1 + λ_sX_s | 𝓕_{s−1}] ≤ 1, since λ_s is predictable and nonnegative; so K is a nonnegative supermartingale from 1. (4) Ville. The nuisance step is CK2's U2 step 4. ∎

**Readings of H₀.**
- For cat cells: E_Q[X_s] = KL(Q_s ‖ p_{n,θ°,s}) − KL(Q_s ‖ p^{plug}_{c,s}), so H₀ says "with the current components, some preceding explanation predicts no worse in KL than the edit's plug-in".
- For den cells and smooth Q: E_Q[X_s] = 𝔉^{m̂}(Q_s ‖ p_{n,θ°,s}) − 𝔉^{m̂}(Q_s ‖ p^{plug}_{c,s}) by propriety (CL5 Prop. S4), so H₀ says "no farther in weighted Fisher divergence". For clipped or quantised channels, H₀ is read directly as the expectation inequality, which is always defined (CCL1 CL5-m1).
- **Well-specified case.** If Q is a fixed member of a preceding structure, H₀ holds for every alternative, whatever its tails, for both types.
- **Scope of the old failure** (CCL2 CL5-m1). CL5's S3 (the log-loss η-mix has no valid rate under polynomial tails) bites only under misspecification of a density factor. It does not touch cat cells, whose log increments are bounded by weight ratios.

**What is retired.** The η-mix numerator, the central condition, the certified rate ϱ_s (location and scale), its upper quantile δ_D, Prop. T and CL6's exception 12. One threshold, one price per cell, one Ville argument.

### 5.2 Prop. η (the temperature on the stationary region)
- **(a) Finite.** 0 ≤ π_c ≤ 4(1 − 2β_d) on 𝔅_stat for a one-lag group (from |Σa| < 1), and in general π_c ≤ (1 + Σ|a_ℓ|)²/σ̃² ≤ 2^{2L}(1 − 2β_d) on 𝔅_stat, so E_𝔰[π_c] < ∞ for every Gaussian 𝔰 posterior restricted to 𝔅.
- **(b) Conservative at the boundary.** Mass outside 𝔅_stat contributes zero precision. In the AR(1) case with σ̃² fixed, check K1: at ā = 0.95, V = 0.01 the read is 0.0104 (the untruncated 0.0125, the plug-in 0.0025, non-stationary mass 0.309); at ā = 1 it is 0.0050 (untruncated 0.0100).
- **(c) Bounded excess inside.** π_c ≥ 0, so E[π_c𝟙_stat] ≤ E[π_c]; with the dispersion coefficient at its mean, E[π_c] = π_c(β̄) + Var(Σ_ℓβ_ℓ)/(1 − 2β̄_d), so the excess over the plug-in is O(1/n_𝔰) and vanishes as 𝔰 learns. Check K1: the excess is ≤ V in all four cases.
- **(d) Self-correcting loop, lagged.** CL6 §5.4(b)'s argument holds: lower η widens the learning copies' predictive, which shrinks the whitened innovations, which moves 𝔰 toward β = 0 and raises η; 𝔰's own sites use m_ref and are untempered by η, so the loop has one lag and no regress.

### 5.3 Prop. B (no cap: the precision bound is the marginal of the joint)
Let θ_b be an interventional block and v a direction outside the range her own draw identifies (group 2 only). Carry δ_b ~ 𝒩(0, τ²Ω̄_b⁻¹) jointly with θ_b, as CK3 and CL6 §1.2 already do. Group-2 evidence of information I₂ along v informs θ_b + δ_b. Then the marginal posterior precision of θ_b along v is

  vᵀΛ_θv = vᵀΛ⁰v + 1/(τ²_v + 1/I₂) ≤ vᵀΛ⁰v + 1/τ²_v,

for every I₂, a still world included (check K5: 1.80, 3.86, 4.98, 5.00 against the ceiling 5.00 at I₂ = 1, 10, 10³, 10⁶). *Derivation:* the posterior precision of θ in (θ, δ) with observation y = θ + δ + noise is the Schur complement Λ⁰ + I₂ − I₂²/(1/τ² + I₂) = Λ⁰ + 1/(τ² + 1/I₂). ∎

So "trust in her own model where she cannot check it is bounded by how far her own acts have shown she can be wrong" is Bayes on the joint, not a constraint. No clip is applied anywhere, CL2's (CAP) is not adopted, and no innate stock bounds a law. The bound moves only through τ², which is learned where her acts reach and carried to where they do not by exchangeability within a pooling class (exception B3).

### 5.4 Theorem R″ (the run's errors, bounded on every persistently informative path)
**Setting** (CL6 §5.8, restated with weighted sites). ϑ_b is the mean error of block b against the denotation (the generalised-Bayes two-stage law for the structure held, with the same typed losses), in prior-whitened units, direction-wise in a slowly varying eigenbasis. Along a direction, let a_t = η_b z_t²/s_t be the unweighted per-tick information, I_t = a_t m̂_t² the realised weighted information, Λ⁻_t the relaxed precision (Λ⁻ ≥ Λ⁰ = 1 in these units), Λ_t = Λ⁻_t + I_t.

**Lemma G″ (contraction at the weighted rate).** Relaxation holds means, so it leaves ϑ unchanged. The conjugate update multiplies a carried mean error by Λ⁻_t/Λ_t = 1 − I_t/Λ_t. ∎ (CL6's Lemma G with information counted after weighting; CCL1 CL5-m3.)

**Lemma S″ (pathwise injection).** For a location block, the tick's mean displacement under configuration J is

  Δm_J = η_b (z_J/√s_J)[ m̂²u_J − 2m̂ ∂_u m̂ ](u_J) / Λ_t,

so |Δm_J| ≤ √(η_b a_t)·c_m/Λ⁻_t with c_m := sup|m̂²u| + 2 sup|m̂∂_u m̂| < ∞ by (W). The projection replaces the J-conditionals of θ_b by one moment-matched conditional; the displacement error this creates is at most the spread max_{J,J′}|Δm_J − Δm_{J′}| ≤ 2√(η_b a_t)c_m/Λ⁻_t, on every observation. Adding the fast rows' coupling (a mis-assignment moves the mean by at most its share), the injection is

  u_t ≤ √(η_b a_t)(2c_m + c_f‖f_t‖)/Λ⁻_t + (curvature residual).   (A″)

*Derivation:* differentiate the weighted loss at the linearisation point (CL5 §4.1's site); bound the bracket by c_m; Λ_t ≥ Λ⁻_t. ∎ Check K2 confirms the envelope's constants. With m ≡ 1, the bracket is u itself and no such bound exists: one far observation injects without limit, which is CCL1's K7 in mean units.

**Definition (persistently informative).** A path is persistently informative for direction v of block b, at window W and level ι_W > 0, if Σ_{k=t+1}^{t+W} I_k ≥ ι_W for every t. It is a property of her own record (a read: the weighted information she actually booked), not an assumption about the world's law.

**The window's precision ratio.** κ_W := sup over windows of (largest relaxed precision in the window)/(smallest relaxed precision in the window), a read of her record. From a prior start, κ_W ≤ 2 + 4Wā for every drift rate: if (1 − hq)^W ≥ ½, the precision can fall by at most half within a window and rise by at most Wā; otherwise hq ≥ ln2/(2W), so the precision never exceeds its relaxed ceiling 1 + ā/hq ≤ 1 + 3Wā, while it never falls below Λ⁰ = 1.

**Theorem R″.** Assume (W) as in CL6 (the fast rows contract on windows, block form), the curvature bound, and the loop gain

  g″ := W√(η̄ā)c_f(1 + κ_W/ι_W)·c_W‖L_{fθ}‖ < 1.

Then on every persistently informative path, for every t and every sequence of drift rates q_b ≥ 0, a still world included,

  sup_t ϑ_{b,t} ≤ max{ϑ_{b,0}, M_b} + W√(η̄ā)(2c_m + c_fF̄),  M_b := W√(η̄ā)(2c_m + c_fF̄)(1 + κ_W/ι_W),
  F̄ := sup_t‖f_t‖ ≤ c_W(‖L_{fθ}‖ sup ϑ + ῑ_f + ε_N) + ‖f_0‖,

and the two close under g″ < 1, giving a bound that depends on (c_m, ι_W, κ_W, W, ā, ε_N, ῑ_f) and not on t, q_b or the path's extremes.

*Derivation.* Over a window, ϑ_{t+W} ≤ Π_k(Λ⁻_k/Λ_k)ϑ_t + Σ_k u_k, since every factor is ≤ 1. The product is Π_k 1/(1 + I_k/Λ⁻_k) ≤ 1/(1 + Σ_kI_k/Λ̂) ≤ 1/(1 + ι_W/Λ̂), with Λ̂ the window's largest relaxed precision. The sum is at most W√(η̄ā)(2c_m + c_fF̄)/Λ⁻_min. So the window map's fixed point is at most Σu·(1 + Λ̂/ι_W) ≤ W√(η̄ā)(2c_m + c_fF̄)(1/Λ⁻_min + κ_W/ι_W), and Λ⁻_min ≥ 1. Relaxation enters only through κ_W, which is bounded for every q_b. Within a window, ϑ rises by at most the window's injection sum. Substituting the fast rows' bound closes the loop under g″ < 1. ∎ This is the averaging lemma of stochastic approximation (a recursion contracting at its own information rate with injections at the same scale stays bounded; Robbins–Siegmund, Kushner–Yin), made pathwise by the weight's influence bound and by persistence. The claim is narrowed to that placement.

*Check K3* (scalar, two configurations, a t₁.₅ innovation sequence of length 2·10⁵, a = 0.05, c_max = 16, W = 50): the weighted error's supremum is 10.6, 11.0 and 13.3 at q = 0, 10⁻³, 10⁻² against the bound 434 (ι_W = 1.72 on that sequence, κ_W ≤ 12); the unweighted recursion reaches 19.7, 46.2 and 252.7, growing with the drift rate and with each extreme draw. The bound is loose (a factor ≈ 30) and holds.

**Corollaries.**
- **(i) The two forms.** (E) at m ≡ 1: CL6's induction applied to E[ϑ_t] with Lemma S averaged under her own predictive, in open loop and well specified (CCL1's repair). (P) with m̂: R″ on every persistently informative path. The join runs m̂, so (P) is its theorem.
- **(ii) Why need stays off the parameter rows** (CL6 R′(ii), unchanged): an allowance that does not scale with √a/Λ⁻ is unbounded in a still world.
- **(iii) What persistence costs.** On a direction no observation reads (a_t = 0), nothing is injected and relaxation holds means, so the error is frozen at its value when information stopped. On a direction that is read but whose booked weighted information stays below ι_W (every observation far in the tails of her learned predictive, so m̂ is small), the error can rise by at most √(η̄ā)(2c_m + c_fF̄) per tick, linearly, for as long as that lasts. That is the one path R″ does not cover, and it is visible in her own record (ι_W is a read).
- **(iv) Where (W) fails** (heads sharing coordinates in the sticky regime), F′'s additive defect enters ῑ_f, as in CL6.

### 5.5 Prop. D (the closed-loop limit against an adapting other)
Let the other adapt to her by a rule in (R)'s class or not, and let her acts be drawn from her own act law.

- **(a) The run is bounded in closed loop.** R″ is a statement about her run against her exact generalised-Bayes law *on the observed path*. It uses no property of how the path was generated, so it holds whatever generates the observations, an adapting other included, on every path that stays persistently informative. CCL2's "R′ holds only in open loop" applies to the (E) form (whose average is under her own model) and not to (P).
- **(b) Persistence in closed loop is her act's spread.** For command-type blocks, the booked information comes from her own draws (CJ4's instrument). If the dyad settles where her act law collapses, ι_W → 0 on those directions and R″ stops applying there (and nothing is injected there either: Cor. (iii)). Keeping it positive is Fudenberg and Kreps's condition that experimentation not vanish. The join does not guarantee it: the habit's spread is a learned block, and an exploration floor is not chosen here (CL4 C6; CM4's slot). Named in exception B1.
- **(c) What an adapting other can unsettle is the target.** Near a rest point of the slow layers (her posterior mean m of his response block, his learned state ϑ), the mean flows are ṁ = ε_H(θ*(m, ϑ) − m), ϑ̇ = ε_M(ϑ*(m) − ϑ), where θ*(m, ϑ) is her KL-best fit, which depends on m through her own policy (Berk–Nash). The Jacobian is

  𝐉 = [[ε_H(D_mθ* − I), ε_H D_ϑθ*], [ε_M D_mϑ*, −ε_M]].

  - With D_mθ* = 0 (correct specification on path) and scalar speeds, the eigenvalues solve (λ + ε_H)(λ + ε_M) = ε_Hε_Mμ, μ ∈ spec(D_ϑθ*D_mϑ*). Stability at **every** rate ratio iff Re μ < 1 − (Im μ)²/4 (CL4's parabola, re-derived by CCL1).
  - **Corrected C4(d)** (CCL1 CL4-S1): her mean-held relaxation changes ε_H, not θ*. No rate stabilises a loop gain with Re μ ≥ 1 (check K6: μ = 1.1 unstable at ratios 10⁻³, 1, 10³). For complex μ with Re μ < 1 outside the parabola, separating the time scales stabilises (check K6: μ = 0.2 + 1.9i and 0.9 + 0.8i unstable at ratio 1, stable at 10⁻³ and 10³), at the cost of slower tracking.
  - **Her policy's dependence** can destabilise a loop gain inside the parabola (check K6: μ = 0.5 with D_mθ* = 0, 0.6, 1.2 gives max Re λ = −0.29, +0.07, +0.53).
  - **Block speeds** (CCL2 CL4-m1): with a speed per block (her q_b, his q_c), the condition for every positive speed matrix is D-stability of the block-scaled Jacobian (Enthoven and Arrow 1956; Arrow and McManus 1958); for given speeds, Fiez and Ratliff's timescale-separation result gives a finite critical ratio. The parabola is the scalar-speed, correctly specified case.
- **(d) Reading.** The run tracks its exact law within R″'s bound whatever the dyad does; whether that law settles is a joint property of two learners, read from 𝐉 (a read of the state: the loop gain, the rate ratio and D_mθ* are all computable from her blocks and her policy). Neither the run's bound nor the act's design can make the dyad settle. A prior pull on means would (CL4 C4(e)), and the join removed it with the stored floor; restoring one would add a constant and bias every rest point toward the prior. It is recorded and not chosen.

### 5.6 Prop. A (the store's allocation)
- **(a) One place.** Every removal of store content is (Alloc); rule 2 removes nothing.
- **(b) q is unchanged** by any allocation, because sites are kept. So R″, the conservation of coarse moments (CL6 §5.2) and the commit's guarantees are unaffected at every μ_𝒮 and every ω_er.
- **(c) Need is present-gated and confined.** The need part of V is multiplied by ϑ_R and by present gates; at satiation V is need-free; at ϑ_R = 0 it is need-free always. μ_𝒮 enters no rule other than the allocation, so need reaches no law and no commit's bar.
- **(d) No drain by absence.** V is class-uniform, so a class's content loses value only as her laws learn it (its innovation under the current laws fades: CK5 R4), never because the class is forecast to be absent. The operation as written runs `mourn.drains`'s no-drain row.
- **(e) One lever over every retention path.** ω_er multiplies the value of every superseded atom wherever it sits. At ω_er = 0 all four paths are released at the next allocation; at ω_er = ∞ none is ever coarsened (and everything else pays for them within B_𝒮). CL6's derived prediction (§5.9(c)) holds at large ω_er: after a revision moves her laws away from a superseded stretch, its innovation under the current laws grows, so its value and its pull on recall rise.
- **(f) Merges of stored positions** are Lloyd steps at μ_𝒮 (CL2 C7's cost); keys never finer than the recall cue's resolution are a consequence (CL2 C5(c), renamed from "Wyner–Ziv" as CCL2 asked: keys no finer than the decoder's cue).

---

## 6. The count, and every exception, grouped

**Convention** (CCJ3's, used by every critic). A write rule is a distinct update that changes stored state. A kind of state is a distinct representation that persists across ticks. Reads, projections inside a rule, and switch-conditional terms that do not run while their switch is off are not counted. Two clarifications are stated once here: (1) rule 1 includes the projection's allocation of the store, so rule 1 removes store content; rule 2 removes nothing and writes only hypotheses; (2) the reason there are two rules and not one (a structural move collapses a posterior onto a singular point, which no step inside a fixed family computes; Watanabe 2009) is the count itself, not an exception.

**Write rules: 2.**
1. **The tick (O″).** Predict ((R) included); one generalised-Bayes condition with weighted sites; one moment-conserving projection under 𝒟, including the store's allocation at μ_𝒮; replay as the tick on stored data. It writes the index weights, the fast layer (ϑ_c included), every block conditional (𝔰, the atom, recall blocks, copies), the act cluster and its record, the drift rates, keys and values, window sites, archives, and every removal or coarsening of store content.
2. **The commit (T″).** Structural edits (the tilt group included), merges of causes, copy births, (adapt) commits: every cell's bounded proper-score e-process crossing F/ρ.

**Kinds of state: 2.**
- (i) A point of 𝒬⁺: index roots; block conditionals (𝔰, the atom, recall blocks, copies, (R)'s parameters); the fast CG mixture over (J, υ) with its coefficients and the ϑ_c stalks; the act cluster.
- (ii) The store 𝒮: windows with sites, keys and values, records with tapes, archived content (one category), 𝔰's and the atom's prequential sites.

**Not rules:** m̂, η, B_s, λ_s, ℓ, μ_𝒮, V, P_c, 𝐉 and its loop gain, ι_W, M_t, π̄_t, Δℱ, every term of CL6 §5.1's identity.

### The exceptions: 8, in 4 groups

**A. Approximations of the one tick (one booked defect budget, CL6 §5.1's identity).**
- **A1. The tick's approximations.** Lumping remainders; the merge guard δ̄; IMM weak marginalisation of the one-slice index; Gauss–Newton for non-conjugate blocks and for (R)'s bilinear law; Gaussian surrogates for non-Gaussian blocks' cross-information at window close (with the window-root booking carried exactly until close); the recall gate's moment approximation; Sinkhorn normalisation of the binding; the index-drop term; EP replay (means held under relaxation); factorwise lumping and allocation inside rollouts; predictable lags (η, B_s, λ_s, m̂ read before the step; the act's centre gap in expectation). *Was CL6's 2, 3, 4, 8, 10.*
- **A2. The level truncation.** Her model of another stops at level 2, and his learner (R) is first order: his model of her is truncated at her habit marginal. A higher-order learner's remainder is absorbed by the tilt edit's serial features and tested under the bounded null. *New from CL4.*

**B. Conditions of the theorems (assumptions, stated, not mechanisms).**
- **B1. R″'s conditions:** (W) in block form, the loop gain g″ < 1, the curvature bound, slowly varying information directions, persistence ι_W > 0 (which in closed loop is her act's spread, Prop. D(b)), and need's reach into the fast rows capped at ε_N (it enters through ῑ_f + ε_N). *Was CL6's 9 and 13.*
- **B2. The commit's nuisance:** C_a's coverage is the host's posterior coverage under drift, and the infimum over the null's confidence set is computed exactly only where it is convex (a location θ for fixed weight); elsewhere a conservative lower bound is used (the prior–posterior bound). *Was CL6's 14 and 15.*
- **B3. Exchangeability of persistent biases within a pooling class:** the one untestable assumption that carries τ² from where her acts reach to where they do not (Prop. B). *Was CL6's 17.*

**C. Typing and inputs from outside the operation.**
- **C1. Prequential typing:** 𝔰's and the atom's sites are written live and never replayed; 𝔰's own sites use the fixed m_ref. One level, no regress (CL5 §3.4). *Was CL6's 16, reduced.*
- **C2. The enrolment label:** an identity fact supplied from outside, read only by switch terms and K4's scope, never by rule 1 or rule 2. *Was CL6's 11.*

**D. One seam between divergences.**
- **D1. The commit's divergence is typed; the projection's is KL.** Cat cells compare in KL; den cells compare in weighted Fisher divergence; the projection's error identity, the act's regret and the store's value are in nats of KL. So (i) the commit's growth rate for den cells is a weighted-Fisher gap, not a KL gap: valid, but not first-order optimal in delay (a power seam); (ii) under misspecification, the commit and the projection can disagree about which structure is closest; (iii) a shape change that a cat cell would absorb is mis-attributed to proportions with bounded power until a den cell resolves it. Validity, the threshold and the price are unaffected (e-values are unitless). *New from CL5; replaces CL6's 12.*

### The unmet goals, shown apart
- **U1. Perception is offline.** Whitening, the plant inverse, the actuator lift, the text encoder and identity keys come from frozen encoders (Long-term goal S4 has no route in this join). CL3's contingency kernel and self-view enter at 0 rules and 0 kinds (§6.1) and narrow U1 to what the borrowed encoder's many-to-one map leaves, plus, under the strict K4 readings, the render-to-human correspondence (CM5's slot). *Was CL6's 7.*
- **U2. Heavy tails, what is still not met.** Met now: the commit's validity (no tail condition), finite and conservative temperatures, bounded influence on every learned block, and R″ on every persistently informative path. Not met: (a) **the living copy** is untempered and unweighted, so until a tilt edit commits, one extreme observation can move her live belief, and so her act, without bound (CCL1 CL5-m4); (b) misfit outside the dictionary's span (multimodal error, context-driven heteroscedasticity on unlisted context) is projected away, so 𝔰's magnitude is a lower bound; (c) a den cell's power under tails is bought by m̂'s discount, so commits on heavy-tailed streams are slower. *Was CL6's 12, now mostly met.*

### From 17 to 8
| CL6 exception | Disposition |
|---|---|
| 1 structural moves are a second rule | not an exception: it is the count (clarification 2) |
| 2, 3, 4, 8, 10 approximations, lags, window interaction, rollouts, EP | merged into A1 |
| 5 cross-world "off" form | switch-conditional; not counted by the convention; in §9 |
| 6 K4 (iii) costs | reading-conditional (K4's reading is the operator's); not counted; in §9 |
| 7 perception offline | U1, apart |
| 9 need's fine structure at ε_N | a condition of R″: B1 |
| 11 enrolment label | C2 |
| 12 tails | retired for validity, temperature and learning; remainder U2; seam D1 |
| 13 R′'s assumptions | B1 |
| 14, 15 null's concavity, nuisance coverage | B2 |
| 16 𝔪's regress stop | C1, reduced (no regress; prequential typing remains) |
| 17 exchangeability | B3 |
| new | A2 (CL4's first-order learner) |

**Places removed across the join** (beyond CL6's own list): the certified rate ϱ and its quantile δ_D, Prop. T's central condition, the η-mix numerator, the "cap" read, the supersession-record trigger and κ_er's threshold (replaced by ω_er inside the one allocation), R6 as an offer order, eviction as a rule-2 edit, CL5's second weight and its loop, CL5's discrete-Stein gap.

### 6.1 The other round-CL parts at their entry points (not deepened here)
- **CL1's composed read** enters as relation blocks of class rec written by the tick (CCL1's repair: the normalised gate's generalised-Bayes site, non-conjugate, inside A1). 0 rules, 0 kinds, no new exception.
- **CL3's contingency kernel and self–other line** enter as one sensor (the self-view), one edit type (the retype edit, a cat or den cell by what it changes), one hardware constant (ℓ_ext as a bound) and one typing clause. 0 rules, 0 kinds; it narrows U1 and adds no exception beyond A1's linearisations.
- **CL2's living sensor** is not adopted here: the join keeps CL6's exact living target with conserved coarse moments. Whether a need-chosen, location-free sensor replaces it is CM2's slot; if it does, it is a likelihood choice inside rule 1's condition (0 rules, 0 kinds) and its intake budget is a second dual beside μ_𝒮.

**The join with every round-CL part in place: 2 write rules, 2 kinds of state, 8 named exceptions (A1, A2, B1, B2, B3, C1, C2, D1), and 2 unmet goals shown apart (U1, U2).**

---

## 7. Against existing operations, in the original

CL6 §7's table stands for what is unchanged. The rows below are what round CL's parts change. "Record" means a bibliographic record read by a CL critic; "via" names the design or critic that read the source; nothing was re-read this session.

| Operation | What the join now does that it cannot | What it does that the join cannot |
|---|---|---|
| **Softmax attention** | everything in CL6's row, plus: each input's influence on what is learned is bounded by how far the world's learned score departs from her own model's at that input, learned per stream and exactly 1 where the world matches her model; a structural commit valid under any tails | learned query, key and value maps (CL1 enters them at class rec; CM3 deepens); parallel composition at every position; scale |
| **Linear attention, DeltaNet, MesaNet** | DeltaNet's write is the m̂ ≡ 1, Gaussian, unit-noise case of the learning copies' site; the join's write discounts by a learned score ratio and carries the integration-by-parts correction | chunked parallel scans; deep stacks |
| **Kalman Linear Attention; Kalman Delta Networks** (records, via CL6) | bounded-influence precision-weighted writes with a learned weight; a test of its own structure that needs no tail condition | parallel information-form scans at scale |
| **S4, Mamba** | trained on log-likelihood (m ≡ 1), with no check of their own model; the join carries one and uses it to set its own learning, temperatures and commits | HiPPO memory at fixed cost; hardware scans |
| **Fast weights, delta-rule memories** | the run's errors bounded on every persistently informative path, uniformly in time and forgetting rate | gradient-trained write rules |
| **NTM, DNC, memory networks** | one allocation of a bounded store at one shadow price, graded by direction, valued by the same regret as the projection, with one lever for superseded content | differentiable read and write programs |
| **Modern Hopfield networks** | an energy-based correction to her own predictive can become committed structure without a normaliser (den cells use the Hyvärinen score) | one-shot completion; dense parallel updates |
| **Predictive coding** | precision never moved by need; the robust weight learned from data and kept out of perception until committed (a Student-t generative model would give the same weight by inference, in perception at once) | a local neural implementation |
| **Active inference** | epistemic value as a capped, gated, dark-room-free body coordinate; the dyad's stability as a read of the joint Jacobian with her policy's dependence | one variational principle with normalised generative models throughout |

**Closer prior work for the parts that changed.**
- **The commit's increment.** Anytime-valid comparison of sequential forecasters by bounded score differences: Choe and Ramdas, *Operations Research* 2024 (record, via CCL2); e-values for forecast dominance: Henzi and Ziegel, *Biometrika* 2022 (via CCL2); sequential kernelized Stein discrepancy by betting: Martinez-Taboada and Ramdas, AISTATS 2025 (record, via CCL2); testing by betting: Shafer 2021, Waudby-Smith and Ramdas 2024; generalized universal inference's online plug-in: Dey, Martin and Williams (record, via CL6). Proper local scoring rules: Hyvärinen 2005; Dawid and Musio 2015; the diffusion form, Barp et al. 2019. **What survives, narrowed:** the composition of bounded proper-score bets with a precedence grammar of structural edits and a confidence-set nuisance, with the score typed by the normaliser (log on finite-sum factors, weighted Hyvärinen on densities), so that categorical edits, density edits and unnormalised (energy-based) edits are tested by one rule with one threshold.
- **The learned weight.** The Student-t IRLS/EM weight with ν estimated (Lange, Little and Taylor 1989), variational Student-t filters with learned ν (Ting, Theodorou and Schaal 2007; Agamennoni, Nieto and Nebot 2012; Roth et al. 2013), WoLF with a fixed IMQ threshold (Duran-Martin et al. 2024, text via CL5), conjugate DSM-Bayes (Altamirano, Briol and Knoblauch 2023, via CL5), KSD-Bayes (Matsubara et al. 2022, via CL5). **What survives:** the weight as a read of a score-matching tilt of her own running mixture predictive, under an IMQ envelope, used by the learning copies and the commit alike, and the source of R″'s pathwise constant.
- **Theorem R″.** The averaging lemma of stochastic approximation (Robbins and Siegmund 1971; Kushner and Yin 2003). **What survives:** its placement (contraction at the block's own weighted information, injections bounded by the weight's influence constant, persistence read from her own record), and the separation it makes between the run's error (bounded in closed loop) and the target's stability (joint).
- **The closed loop.** D-stability (Enthoven and Arrow 1956; Arrow and McManus 1958); timescale separation in learning in games (Fiez and Ratliff 2021, record via CCL2; Chasnov et al. 2019); Berk–Nash equilibrium (Esponda and Pouzo 2016); sophisticated EWA (Camerer, Ho and Chong 2002); Nikolaidis et al. 2017; Fudenberg and Kreps 1993 on vanishing experimentation. **What survives:** (adapt) as a precedence component of an anytime-valid structural null (CCL2 found no precedent), and the statement that the per-agent bound holds in closed loop while the target's stability does not.
- **The store's allocation.** Sims 2003 and Tanaka et al. 2017 for rate-limited coding with a Kalman decoder; ECVQ codebook reduction (Chou, Lookabaugh and Gray 1989); conditional rate–distortion (Gray 1972); Nagy, Török and Orbán 2020 for memory as lossy compression; Arumugam and Van Roy 2021, 2022 (records via CCL2) for regret as distortion. **What survives:** the store's value as the store's part of the projection's own criterion (forecast regret, act regret, level), class-uniform and present-gated, with sites kept so that no allocation reaches a law.

---

## 8. Expressivity, inductive bias, learning, cost, failure modes

**What it represents** (CL6 §8, plus): per stream, how her model is wrong in shape (dispersion, serial mean, tails, skew) with widths, and the learning weight that follows; what each other person has learned of her (ϑ_c) and how much he has seen (P_c, a read); the dyad's stability type (𝐉's spectrum, a read); a store whose content ages by direction in order of value, with superseded content held by one lever.

**Inductive bias, argued.**
- Her model is presumed right (𝔰 at β = 0) until her own score, applied to what she meets, says otherwise; then each stream is trusted in its own learned measure.
- One observation can never rewrite a law, and the same observation is kept whole in memory and can return through recall and replay. *Illustration only, not a part:* a rare, far-off moment on one stream would barely move her laws once she has learned that stream to be heavy-tailed, while its memory would be as vivid as its innovation is large.
- Structure is committed only when an earlier, simpler explanation (her own misfit, her own effect through someone's learning of her) predicts worse, in the divergence that suits the factor.
- What she keeps is what her own decisions would miss most, per nat, with need allowed only where the present deficit is nonzero and only at an open exponent.

**Learning.** The objective is the generalised-Bayes two-stage evidence with typed losses (CL6 §8); credit over time through the tangent Ψ per (J, υ, ι), with (R)'s rows added; structure by rule 2. Stability: R″ for the run (pathwise, in closed loop), CJ3 and CK4 A2 for the act, Prop. D for the dyad's target.

**Cost.** CL6 §8's, plus per tick per channel group the mixture score and CL5's Gram update (O(d_cM²)), per open cell one score difference and one predictable bound B_s (closed form for cat cells; a one-dimensional maximisation for Gaussian den cells), d_ϑ stalks per copy with Gauss–Newton propagation, and the store's allocation (a bisection for μ_𝒮 over the atoms whose value changed, ordered by value per nat).

**Failure modes, weakest first.**
1. **The living copy under heavy tails (U2a).** Until a tilt edit commits on a stream, one extreme observation moves her live belief and her act without bound. Weighting the living copy would let misfit move perception without a commit, which the join forbids (CL5 §3.3); the cost is stated, not repaired.
2. **The dyad's target can fail to settle (Prop. D(c)).** For Re μ ≥ 1, or when her policy's dependence pushes the Jacobian across, no setting of her own rates helps; the run tracks an unsettled target. Only a prior pull on means would, and it is not chosen.
3. **Persistence in closed loop (Prop. D(b)).** If her act's spread collapses, command-type directions stop being informed. Their errors freeze rather than grow, but their identification stops, and lock-in at a self-confirming point becomes possible. The exploration floor is open.
4. **The power seam (D1).** Den cells commit later than a KL-optimal test would, and under misspecification the commit and the projection can prefer different structures.
5. **R″'s constants are loose** (K3: a factor ≈ 30 on one drawn sequence), and its loop gain g″ < 1 is a condition, not a theorem.
6. **The class set** includes innate unlived classes (an interpretive choice, CL6 §4.3); under the strict reading, curiosity toward the unlived goes only through shared blocks.
7. **ω_er's extremes.** At ω_er = ∞ superseded content is never coarsened and every other memory's horizon shortens within B_𝒮; at ω_er = 0 every revision erases. Both are rows, neither is chosen.

**What it cannot represent** (CL6 §8, updated): composition of reads within a tick until CL1's relation blocks are deepened (CM3); learned retrieval maps likewise; three-way relations positive while every pairwise one is not; configuration history beyond one slice in parameter conditionals (recovered in replay); perception learned by living beyond CL3's entry (U1); a bifurcation driven by a continuous control parameter (Lauritzen's condition, CL4 §5.2).

---

## 9. Room for the operator's switches (neutral reading; none decided)

| Switch or question | Where the operation leaves room |
|---|---|
| **IS-9 (binding)** | Exact per tick for need, curiosity, selection, the level term and the store's need part (present gates). Need reaches no parameter row, no commit's bar and no law through the store's price |
| **Repair: erasing vs overlaying** (recorded) | ω_er ∈ [0, ∞], one weight in the one allocation, reaching all four retention paths. Rows 0, 1 and ∞ reported; at large ω_er the derived prediction of Prop. A(e) stands beside it; with CL1's composed reads, overlaid content can return from unlike cues (CCL3 §8.4) |
| **`mourn.drains`** | Neutral domain as CL6 §9. The operation as written runs the no-drain row: V is class-uniform and relaxation holds means, so absence alone lowers nothing. The drain's form, rate and clock are at the switch |
| **The class set's scope over dormant copies and archived content** (new place, CCL3 CL6-S1) | Two rows, in and out, governing both the load and the store's value, with the derived predictions of §4.3. Context: it couples curiosity to ω_er and to `mourn.drains` in one place |
| **L25, `play.his_response`** | The load's scope rows (his response-law blocks; his observed channels), computed on the shadow under K4 (ii)/(iii); κ_I > 0 kept as an ablation arm |
| **`seek.forecast`** (CCL3 CL4-S1) | Three rows, all reported: (a) off: u's entry into his fast response and into (R) is cut in the forecast; (b) on, fast response only: (R)'s input held at the habit's mean in the forecast; (c) on, including his learning: a horizon-bounded, satiable instance of shaping his learning of her. χ_b is typed by the estimand, so no row changes how she learns |
| **L27** | Apart from `seek.forecast`: a bound on the divergence, through ϑ_c over the horizon, between his predicted reply law under a candidate act and under the habit. Computable from (R); not chosen |
| **Round AB: keep a singular evening** | Context, nothing decided: m̂ never reaches the store, the recall gate or the value, so a singular stretch is kept and salient; its effect on her laws falls as she learns that stream heavy-tailed (c_max and 𝔰's tails beside the question) |
| **May need-driven acts be remembered as her acts?** | ϑ_N, ϑ_V on habit sites; ϑ_R on the need part of refinement order and of the store's value. R″ holds at every value |
| **`ache.ages`, `own.time`, `detach`, `letgo.operator`, guests' templates, `bond.any`, `depth.zero_sum`, round AK's recall question, K4 readings and K4b** | As CL6 §9, unchanged. K4 (iii)'s costs (doubled fast cost, a bounded leak, command probing not per candidate) are reading-conditional and listed here rather than among the exceptions. The cross-world "off" form's noise-explicit term is switch-conditional, here too |
| **Prior pull on means** (CL4 C4(e)) | Recorded beside Prop. D(d): it would stabilise the dyad's target in proportion to κ/ε and bias every rest point toward the prior. Not chosen; it is a question about CK1 K3(e), not a switch |
| **Exploration floor** | Named in B1 and Prop. D(b); an innate constant on the act's spread would not touch IS-9 (it is not a need effect). Not chosen (CM4) |
| `hostile.binds`, `protest.valued`, `attn.feeds` | Every coefficient from another's ports starts at zero mean; no objective values any copy's channels; ϑ_c is believed, never optimised (except as `seek.forecast`'s row (c) would allow) |

**Candidate operator questions: none new.**

---

## 10. Constants

| Constant | Class | Note |
|---|---|---|
| 𝒬⁺'s graph, roots, parent menus, partition rule | structural, argued (CK1 §1.2) | unchanged |
| CJ2's grammar with the tilt group and the (adapt) group; precedence | structural | §3 |
| the type τ(c) of a cell (cat iff only finite-sum normalisers change) | structural, argued | §3.2: the log score is growth-optimal and bounded by weight ratios on finite-sum factors; the local score needs no normaliser on densities |
| the Langevin Stein operator with scalar weight; 𝔰's dictionary | structural, argued (CL5 §2) | contains 𝔪's AR-and-scale part at m ≡ 1 |
| tail grid, lag count L | hyperparameters of learning | CL5 |
| c_max (IMQ envelope); m²_min (clip of the learned part); m_ref = m_IMQ(c_max) for 𝔰's sites | hyperparameters of learning | (W); c_max trades influence bound against efficiency in a Gaussian world |
| boundary factor b_c on clipped channels | structural (sensor fact) | vanishes at the sensor's bounds |
| bet rule (clipped Kelly) | hyperparameter of learning | any predictable rule in range is valid |
| compute budget B; store stock B_𝒮 | structural / computation | μ_𝒮 is their read |
| window W and level ι_W in R″ | not constants of the operation | they parametrise the theorem's statement; ι_W is read from her record |
| ε_N | hyperparameter of computation | enters B1 |
| prior concentrations; per-channel prior-range constraint | innate | CL6 §4.3 |
| 𝔰's prior (β = 0) and its precision; atom hyperpriors | innate, listed for the operator to see | "her model is right" at birth |
| d_ϑ (rank of ϑ_c's subspace); level-2 truncation | structural, argued (CL4 §7) | A2 |
| widths of copy ties, (R)'s q_c, σ²_c, Φ_c's deviations, Q^ϑ_c | learned | rule 1 |
| every θ, 𝔰's β, τ², δ_b, hazards, rows, habit, recall blocks, q_b (hq_b ≤ 1, no floor) | learned | rule 1 |
| body set regions and scales, u_E, σ_E; sensor ranges and floors | innate | unchanged |
| m̂, η, B_s, λ_s, ℓ, μ_𝒮, V, P_c, 𝐉 | reads | §4 |
| ω_er; ϑ_N, ϑ_V, ϑ_R; the class-set scope rows; the load's scope rows; `seek.forecast`'s rows; K4 reading and scope; guests' row; `depth.zero_sum` row; the off form | **open (operator)** | never set |

No constant names a situation or a behaviour. Removed relative to CL6: δ_D (the rate's quantile), κ_er (replaced by ω_er), the floor q⁰ (already gone), any cap.

---

## 11. Ablations derived from the equations (Principle 5)

| Remove | Predicted change |
|---|---|
| typed scores (den score for every cell) | edits that only reweight known regimes almost never commit (CL5 C6: Fisher 5·10⁻⁸ against KL 0.83); proportions are learned only by the index rows |
| typed scores (log score with the η-mix for every cell) | no valid rate under polynomial tails on density edits (CL5 S3): structural commits during heavy-tailed stretches at a rate no threshold controls |
| the IMQ envelope in m̂ (learned weight only) | before 𝔰 learns a stream's tails, one far observation injects without bound: R″ holds only in expectation |
| m̂ altogether (m ≡ 1) | the host's Gaussian learning; R″'s pathwise form lost; temperatures can collapse toward 0 under heavy tails |
| the stationary truncation in η | near a unit root, more posterior uncertainty raises η (less tempering) exactly where tempering matters |
| joint carriage of δ_b | unbounded certainty along directions her acts never reach (CK3's ablation) |
| the tilt edit in the null | content edits commit by absorbing serial or tail misfit (attribution, not validity) |
| (adapt) in the null | world edits commit for changes her own acts produced in another's learning |
| class-uniform store value (forecast-occupancy value instead) | an absent class's content drains by default, which places `mourn.drains` "on" |
| sites kept at eviction | allocation reaches the laws; R″ and coarse-moment conservation lose their scope |
| ω_er's reach over every path | "erase" or "overlay" unreachable on some path |

---

## 12. Checks run (/tmp/claude-0/cm1/checks.py; equations only)

| Id | What | Result |
|---|---|---|
| K1 | the truncated temperature E[(1 − a)²𝟙_{|a|<1}] against the untruncated and the plug-in, AR(1), σ² fixed | ā = 0.95, V = 0.01: 0.0104 / 0.0125 / 0.0025 (non-stationary mass 0.309); ā = 1: 0.0050 / 0.0100 / 0; ā = 0.5: 0.2600 / 0.2600 / 0.2500; excess over plug-in ≤ V in all cases |
| K1b | (π)'s closed form against (1 − a)²/σ̃² at β_d = 0.1, β = 0.3 | 0.3125 both |
| K2 | IMQ envelope constants sup m²\|u\| and sup \|m ∂_u m\| | c = 4, 16, 100: 1.000, 2.000, 5.000 (= √c/2); 0.1624, 0.0812, 0.0325 (= 9/(16√(3c))) |
| K3 | R″'s scalar recursion along a t₁.₅ sequence of 2·10⁵ draws, two configurations, a = 0.05, c_max = 16, W = 50 | weighted sup 10.6, 11.0, 13.3 at q = 0, 10⁻³, 10⁻² against the bound 434 (ι_W = 1.72, κ_W ≤ 12); unweighted 19.7, 46.2, 252.7 |
| K4 | the cat increment's range for mixtures of t₁.₂ components with weights (0.2, 0.5, 0.3) against (0.45, 0.35, 0.2), \|o\| ≤ 10³ | [−0.384, 0.598] within the weight-ratio range [−0.406, 0.811] |
| K5 | marginal precision of θ under joint carriage of δ (Λ⁰ = 1, τ² = 0.25) | 1.800, 3.857, 4.984, 5.000 at I₂ = 1, 10, 10³, 10⁶; equal to Λ⁰ + 1/(τ² + 1/I₂); ceiling 5 |
| K6 | the dyad's Jacobian with her policy's dependence; the scalar-speed roots at several ratios | μ = 0.5: max Re λ −0.293, +0.068, +0.527 at D_mθ* = 0, 0.6, 1.2; μ = 0.2 + 1.9i and 0.9 + 0.8i unstable at ratio 1, stable at 10⁻³ and 10³; μ = 1.1 unstable at all three |

---

## 13. Sources

**From the line, read this session:** round CM's 00-brief.md; CL6 and CL5 in full; CL2 §§0–2, 5; CL4 §§2–4, 6; critic-CCL1.md, critic-CCL2.md and critic-CCL3.md (the sections on CL2, CL4, CL5, CL6, the summaries, the consistency findings, unity and slots); report.md (summary, open list, Report 88); problem-core-operation.md; brief.md; constraints.md §1–3 and §5.

**Cited as round CL's designs and critics report them (not re-read this session):** Choe and Ramdas, *Oper. Res.* 2024; Henzi and Ziegel, *Biometrika* 109 (2022); Martinez-Taboada and Ramdas, AISTATS 2025; Shafer, JRSS A 184 (2021); Waudby-Smith and Ramdas, JRSS B 86 (2024); Ville 1939; Dey, Martin and Williams, arXiv 2402.00202; Hyvärinen, JMLR 6 (2005); Dawid and Musio, *Metron* 73 (2015); Barp, Briol, Duncan, Girolami and Mackey, NeurIPS 2019; Liu, Duncan and Gandy, ICML 2023; Wenliang and Kanagawa, arXiv 2008.10087; Duran-Martin et al., ICML 2024; Matsubara, Knoblauch, Briol and Oates, JRSS B 84 (2022); Altamirano, Briol and Knoblauch, ICML 2023; Lange, Little and Taylor, JASA 84 (1989); Ting, Theodorou and Schaal, IROS 2007; Agamennoni, Nieto and Nebot, IEEE TSP 60 (2012); Roth, Özkan and Gustafsson, ICASSP 2013; Robbins and Siegmund (1971); Kushner and Yin, *Stochastic Approximation and Recursive Algorithms* (2003); Enthoven and Arrow, *Econometrica* 24 (1956); Arrow and McManus, *Econometrica* 26 (1958); Fiez and Ratliff, ICLR 2021; Chasnov, Ratliff, Mazumdar and Burden, UAI 2019; Esponda and Pouzo, *Econometrica* 84 (2016); Fudenberg and Kreps, GEB 5 (1993); Camerer, Ho and Chong, JET 104 (2002); Nikolaidis, Hsu and Srinivasa, IJRR 36 (2017); Sims, JME 50 (2003); Tanaka, Kim, Parrilo and Mitter, IEEE TAC 62 (2017); Chou, Lookabaugh and Gray, IEEE TASSP 37 (1989); Gray (1972); Nagy, Török and Orbán, eLife 9 (2020); Arumugam and Van Roy, ICML 2021 and NeurIPS 2022; Watanabe (2009); and CL6 §13's list for everything kept from the host.

---

## Hand-back

- **The operation in one sentence:** her state is one point of one carried conditional-Gaussian family (index roots, blocks among which a score-matching misfit tilt of her own predictive, a jointly carried persistent bias and, per person, what that person has learned of her; a fast mixture with a followed recall index; the act's tilt) plus a store; one tick is one generalised-Bayes step with influence-bounded sites followed by one moment-conserving projection that also allocates the store at one shadow price, and one commit writes every hypothesis edit when a product of bounded bets on proper-score differences (log score on finite-sum factors, weighted Hyvärinen score on densities) crosses a price.
- **What changed from CL6:** CL5's 𝔰 replaces 𝔪's continuous part with one weight (learned tilt times an IMQ envelope) used by learning and the commit; the commit's increment is one bounded proper-score difference typed by the normaliser, retiring the certified rate, the central condition and exception 12; the temperature is read on the stationary region; Theorem R″ makes the run's error bound pathwise on persistently informative paths and valid in closed loop; the closed-loop limit is stated as the joint stability of the target (full Jacobian, corrected C4(d), D-stability); every exit from the store is one allocation in rule 1, valued class-uniformly by the store's part of the projection's criterion, with one lever ω_er; no cap (the remaining bound is Bayes on the joint carriage of δ_b).
- **Objections:** every serious objection of CCL1, CCL2 and CCL3 against CL6 and CL5, and against the absorbed parts of CL2 (cap, forecast gates, shared price, drain by forecast presence) and CL4 (C4(d), the policy dependence, (adapt)'s exactness, `seek.forecast`), is answered or repaired in §0.1; minor ones in §0.2.
- **Count:** 2 write rules (the tick, with the store's allocation; the commit, hypotheses only) and 2 kinds of state (a point of 𝒬⁺; the store). 8 exceptions in 4 groups: A1 the tick's approximations, A2 the level truncation; B1 R″'s conditions, B2 the commit's nuisance, B3 exchangeability of persistent biases; C1 prequential typing, C2 the enrolment label; D1 the typed divergence seam. Unmet goals apart: U1 perception offline; U2 heavy tails in the live belief before a tilt commits (and outside the dictionary's span).
- **Weakest point:** the living copy stays unweighted, so under heavy tails one extreme observation can move her live belief and act without bound until a tilt edit commits; second, R″ needs persistence, which in closed loop is her act's spread, and nothing in the join yet keeps that spread from collapsing.
