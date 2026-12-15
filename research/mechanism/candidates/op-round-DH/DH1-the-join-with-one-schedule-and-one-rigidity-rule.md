# DH1: The join with round DG settled. One step schedule for every block (the homeostatic commit), one rigidity rule for every need-free claim, one table for his slot per K4 reading, curiosity on the tempered posterior net of forgetting, and a starved cell's place written in full.

**The core, in one paragraph.** The join is DG1's typed operation, with round DG's three new designs taken in as its schedule, its rule and its face. Nothing is added that a round-DG design or critic did not already state. This design fixes how the pieces fit, and it answers all 22 serious objections by name (§10).
- **One schedule.** DG3's homeostatic commit (HM) is the update of every learned block. Its effective step is γ = m/(λN + m), so the step stays in a band [γ_min, γ_max] set by the precision band [ν_lo, ν_hi].
  - **Prop. SA″** restates DG1's convergence statement for these tempered steps. θ tracks the same mean field as DG1's SA′. Near a strictly stable zero, its stationary spread solves a Lyapunov equation of order γ̄. Its exit times are exp(ΔU/γ̄) on stable directions and diffusive on neutral ones, where R reflects. So **nothing locks in on the finite-horizon row**.
  - DG1's decreasing-step SA′ is kept as the T_max = ∞ row, where DG3's LOCK holds.
  - **Each unit carries a share count and a statistic count**, and R writes the share count only.
  - Statistic counts temper on their own unit's clock, so no unit's use reaches another unit's claim.
- **One rigidity rule (Prop. RIG).** A tilt leaves every conditional on a partition unchanged if and only if its density is measurable with respect to that partition (Jeffrey; Diaconis–Zabell). A learner inherits this rigidity exactly when two conditions hold: its conditional family is well specified, and its parameters and counts are disjoint from the marginal's. Otherwise the leak is bounded by
  ‖φ*_g − φ*₁‖ ≤ 2·TV(P_g^κ, P^κ)·sup_z‖∇ℓ_z(φ*₁)‖/m.
  - Need, or use, always reaches the marginal and the coverage.
  - Five claims follow as instances: CY's site rule, DG2's FREE, DG3's INV, DG4's MIN with LEAK, and DG2's DEC. So does every failure the critics found:
    - observational multi-step morphs (DG2);
    - R's added precision (DG3);
    - a misspecified fibre family and a shared parameter (DG4);
    - an efference reader outside C (DG4).
- **His slot** gets one table with blocks as rows and K4 columns D172, (i), (ii) and (iii), plus a perception carve-out as a column not on record. Under every strict reading, every block that learns from his frames stays at its prior. So his learned rest equals the prior neutral, and the "neutral" sub-rows coincide. DG1 and DG4 are made consistent, and nothing is chosen.
- **Curiosity** takes as intake ε_I = KL(q_t ‖ q⁰_t). This is the realised gain of a shadow posterior (filing weight 1 on admitted sites, tempered by HM) over its own forgetting-only step.
  - It is non-negative per tick and bounded by the surprisal −log p_{q⁰}(y) ≤ log(1/p_min), where p_min is derived from ν_hi.
  - Its expectation is Lindley's information.
  - At stationarity the information forgetting removes equals the expected gain exactly (check C2). So the long-run intake is about d_b/(2T_b) per block: set by how fast that block's world changes as learned, not by noise.
  - L25's rows are written with (b) split into (b-T) and (b-F). Row (b-F) is empty under every strict K4 reading.
- **A starved cell's place** has six coordinates, written in full beside `mourn.drains` and `detach`, with none chosen:
  - the exchange rate ρ_f;
  - the sub-row M or D;
  - the return clock;
  - R on the routing (on or off);
  - R on the store (on or off);
  - the clock of the cell's claim.

**Count: 2 write rules, 2 kinds of state; 8 exceptions folded, 14 apart (19 with conventions), unchanged in number.** h_min's content moves into R inside row 13. H-DOE joins SA's hypotheses. RIG is a lemma, not an exception. Nothing new is added.

Designer DH1, round DH (a deepening round at half pace), 2026-12-15. Slot (00-brief.md, DH1 row): *the join with round DG settled. DG3's homeostatic rule as every block's step schedule, with the convergence statement restated for tempered steps, so nothing locks in. One rigidity statement (marginal, not conditional) from which every need-free claim follows, with its failure under misspecification. The his-slot route as one table per K4 reading, consistent across DG1 and DG4; none chosen. Curiosity repaired (intake on the tempered posterior, net of forgetting), with L25's rows. A starved cell's place written in full beside `mourn.drains` and `detach`, neither decided. Final count; nothing new.*

**Read (binding).**
- Round DH's 00-brief.md in full; problem-core-operation.md.
- report.md: the summary after round DG (including the switch context notes for rounds DF and DG), and Report 109.
- Round DG: DG1 and DG3 in full. DG2 §§1.2–2 (CE, ν, 𝒬, FREE, SUFF, EXACT-E), §6 (FEED) and its head. DG4's head, §§1.2, 2.2–2.4, 3.1 and 7. critic-CCDG1.md and critic-CCDG2.md in full.
- For K4: constraints.md K4, K4b and L25; CCG3 §8.2; problem-internal-state.md's replacement line (D172).
- For rigidity: CR5's head and its Jeffrey/Bradley table.
- DF1's exception table, row 13 (h_min).

**Independence.** I read no other round-DH design. Where DH2, DH3 or DH4 own a deeper form, this design states only what the join adopts, and says so.

**Sources.** No new web source was needed. Every external result used is in the record (via CR5, CCDG1 and DG3, checked there) or is prior reading, marked as such (§13).

**No validation.** I ran no simulation, scripted partner, gate or benchmark. There are five equation checks, in /tmp/claude-0/dh1/ (c.py, c.out; §12). None models her, another party or a situation.

**Words.** As in DG1: the cells 𝔡, 𝔳 and 𝔟 of the "world" reading (none chosen); tags [E], [C], [K], [D], [A]; compartments; "owner". New here:
- **share count** n^s_u and **statistic count** n^χ_u (CCDG1 S2 on DG3);
- **shadow posterior** q (CCDG1 S1 on DG1);
- **coarse variable** κ, the variable a rigidity statement is taken on.

---

## 0. The operation, defined once (what the join is after round DG)

**Objects.** These are unchanged from DG1 §11, with round DG's fields added as kind-1 fields.
- **Kind 1, a point of 𝒬⁺:**
  - per-cell concentrations, volumes, split-tree pointers and θ_liv,c;
  - occupants, face and oscillators;
  - the learned blocks, with HM's fields per unit (n^s_u, n^χ_u, χ_u, the sensor a_u) and per block (θ⁻_b, θ⁺_b);
  - the shadow posterior's statistics for f_I's scoped blocks;
  - DG2's tree 𝒬 (typed kind 1, written only by the commit; CCDG2 m4 on DG2);
  - Ω^V; the compartments ⊘ and ⊘_full; the need-free particle set.
- **Kind 2:** the store, with per-entry posteriors carrying HM's fields in place.

**Forward map (rule 1, the tick).** This is DG1 §11's list:
- world inflow and body flow, with the exchange and HOLD′;
- gates, including f_I's, whose intake is now §4's ε_I;
- perceive, views, OPEN and lookahead;
- the tape;
- emit, through DG4's factorised face laws;
- bands and the Ω-step;
- filing with W. At filing, HM's sensor and the shadow posterior advance as field updates (DG3 §2.2's fast form).

**Learning (rule 2, the commit).** For every learned block, HM in information form (§1.1) replaces "the conjugate or (E) update". DG1's [A] refits, CHART, STAR and widths stay as they were. The grammar moves on cells and on 𝒬 also stay; 𝒬 has automaton leaves (§6.1).

**Composition over time.** The tick runs at the tape's rate and the commit at its own. Grammar moves copy levels and split measures, for HM's fields as for every other field (DG3 §2.2). There is one operation, two rules and two kinds.

---

## 1. One step schedule: the homeostatic commit for every block (owner: DG3; adopted here)

### 1.1 HM in the join's form, with the critics' repairs folded in

Take each block b and unit u. The filed mass is m_{b,u} = Σ_i ϖ_i r_{b,u}(z_i), and the statistic is s_{b,u} = Σ_i ϖ_i r_{b,u}(z_i) T_b(z_i). Both are taken over admitted sites only.

**(A) Sensor and two-sided threshold** (DG3 (A); CCDG1 S3 on DG3):

  a_u ← a_u + (Δ/τ_a)(m_u/Δ − a_u),  ŷ_u = a_u/Σ_v a_v,  θ⁻_b = ε_b Σ_v ŷ_v²,  θ⁺_b = (ε′_b Σ_v ŷ_v²)^{1/2}.

**(S) Tempering, with two counts and per-unit clocks** (DG3 (S); CCDG1 S2 on DG3):

  n^s_u ← λ_b n^s_u + m_u   (share count: the unit's mixing mass; block clock),
  n^χ_u ← λ_u n^χ_u + m_u,  χ_u ← λ_u χ_u + s_u   (statistic count: the unit's own conditional posterior; the unit's own clock),
  λ_b = exp(−Δτ_b/T_b),  λ_u = exp(−Δτ_u/T_b),

then the precision floor: if N^s_b < ν_lo, scale every n^s by ν_lo/N^s_b; if n^χ_u < ν_lo,u, scale (n^χ_u, χ_u) up to ν_lo,u.
- The clock Δτ is (M-I) information time (Δτ_u = m_u/Ā_u, so disuse changes nothing), or (M-W) wall time (Δτ = Δ), or a learned mix. These are the three rows of `own.time`'s place (§9). Tempo per cell is DH3's slot, and this design takes no position on its form.
- **Why per-unit clocks for statistic counts.** Under a block clock in M-I, unit u's claim widens whenever *other* units receive data. That would be use of the marginal reaching a conditional, which RIG(b)'s condition (S) forbids (§2). With per-unit clocks, a unit's claim changes only with its own data (M-I) or with wall time alone (M-W). Neither reads any other unit's use.

**(R) The two-sided sliding term** (DG3 (R); CCDG1 S2 and S3 on DG3). It writes share counts only:

  n^s_u ← n^s_u + κ_b N^s_b ( [θ⁻_b − ŷ_u]_+ − [ŷ_u − θ⁺_b]_+ ) Δτ_b.

- It is zero on the interior θ⁻ ≤ ŷ_u ≤ θ⁺.
- It touches neither n^χ_u nor χ_u, so every conditional moment of every unit is unchanged by R, not only the mean. That is INV(a) in full: RIG's instance 3 (§2.3).
- Units of unequal measure (DF2's cells) use use per volume, as DG3 §2.2 says.
- **Owner of the exact form: DH3.** The join needs only that R is two-sided, writes n^s only, and is equivariant.

**What the join needs from HM, as one fact.** A unit's step on its own statistic is

  γ_u = m_u/(λ_u n^χ_u + m_u),

and at the stationary count n^χ ≈ Ā_u T_b/Δτ it is about Δτ/T_b. With the precision band:
- γ_min ≈ m̲/ν_hi (a heavily used, saturated unit);
- γ_max ≈ m̄/ν_lo (a unit in long disuse under M-W).

So **every block's step lies in [γ_min, γ_max], bounded away from 0 whenever T_max < ∞**. This is the property DG1's proofs lacked.

### 1.2 Prop. SA″: the convergence statement for tempered steps (CCDG2 S2 on DG1)

DG1's SA′ needed Σγ² < ∞, which is the decreasing-step case. SA″ restates it for HM's steps.

**Setting.** For each block, write the commit as

  θ_{k+1} = θ_k + γ_k [ H(θ_k, ξ_k) + r_k ],  γ_k ∈ [γ_min, γ_max],  γ̄ := γ_max,  γ_min/γ_max ≥ c₀ > 0.

Here H is the weighted increment W·ψ, and r_k is R's term, which is zero on the interior and acts on shares only.

**Hypotheses** (tagged as DF1's, rows 4 and 7, each with its read):
- **(H1)** At every frozen θ, the joint process (X, A, Ω) is ergodic with law π_θ. This is SA′'s (H1), with the same read, τ_mix.
- **(H2″)** Two time scales at a fixed ratio. e_V's calibration runs on a tempered clock with horizon T^e ≤ r₀T_b, so γ/γ^e ≤ r₀ < 1. The calibration lag is O(r₀), and its read is e_V's calibration error.
- **(H3)** A Poisson-equation solution with growth bounded uniformly on the compact set of META+(a). Compactness is what HM's band and floor give. Without them, (H3) has to be assumed on an unbounded set.
- **H-DOE** (DG3), with the read CCDG1 m3 asks for: the rank of the filed-share covariance on the reachable set.

**Statement** (weak convergence for constant and bounded steps; Kushner–Yin ch. 8, Benveniste–Métivier–Priouret part II; prior reading):
- **(a) Tracking.** On time windows of length t/γ̄, the interpolated θ converges weakly, as γ̄ → 0, to the solution of the same mean field as SA′,
  θ̇ = ḡ(θ) := E_{X∼π_θ} E_V[ψ(X, o; θ) | X],
  run in the commit's clock time. "The same estimand" holds with need-free time weights. (E) becomes the discounted prequential code length (E_T), and EST's 𝔚_𝔟 becomes the time-weighted admitted law. Both are of K-CE's admitted form (DG3 §6).
- **(b) Stationary spread.** Let θ* be a zero of ḡ with A = ∂ḡ(θ*) Hurwitz. θ's stationary law is centred at θ* + O(γ̄) + O(r₀), and its covariance is γ̄Σ_θ + o(γ̄), with
  AΣ_θ + Σ_θAᵀ + Σ_noise = 0,
  where Σ_noise is SA′'s long-run covariance Σ_k Cov(W₀ψ₀, W_kψ_k), inflated by (1 + 2τ_int). Check C5 confirms the scalar case: variance γσ²/(2a) to first order.
  - The O(γ̄) bias comes from the Markov noise, through the Poisson equation. It is a read beside τ_int.
- **(c) Exit times** (DG3 META+(c)):
  - from the basin of a strictly stable zero: ≍ exp(ΔU/γ̄), with ΔU the quasi-potential barrier (Freidlin–Wentzell; prior reading);
  - along neutral directions: diffusive, about N_eff·d², with R reflecting at the shell's edges. So shares wander over the shell of equivalent conventions and never fix at a vertex;
  - never ∞ while T_max < ∞.
- **(d) The T_max = ∞ row.** Here γ_min → 0, and SA′ holds as DG1 wrote it, under (H2)'s Σγ² < ∞. DG3's LOCK(a) then applies: a random interior limit, absorbing in ϑ.

*Argument.* (a) and (b) are the constant-step stochastic-approximation theorems with Markov noise, applied to a step sequence pinned between two constants. A time change by γ_k/γ̄ maps the steps to a constant step, and the time change is bounded above and below. (c) is DG3's META+ under the same hypotheses. (d) is DG1's SA′. ∎

**What this costs, stated.** SA′'s "unbiased in the limit" becomes "biased by O(γ̄), with spread of order γ̄" (SA″(b)). The O(√γ̄) fluctuation is the price of never locking in. A learner that keeps a nonzero step keeps a nonzero spread. Its read is the stationary spread against the block's evidence scale.

### 1.3 LOCK, one proposition (CCDG1 §0, m3 on DG1; CCDG2 m4 on DG3)

DG1's LOCK and DG3's LOCK are one proposition once DF1 row 13's h_min is named.

| Schedule | Boundary force | Result |
|---|---|---|
| decreasing (T_max = ∞) | any | random interior limit, absorbing in ϑ (Pólya; LOCK(a)) |
| constant or tempered | none (h_min = 0, R off) | fixation at a vertex on neutral directions (Wright–Fisher; DG3 LOCK(b)) |
| constant or tempered | h_min > 0 (round DF as written) | ergodic, metastable. DG1's LOCK(c) was right *for the line as written in round DF*, because h_min is a mutation term |
| tempered (HM) | R (two-sided, relative, sliding) | metastable while learning runs (META+), with exit times as in SA″(c) |

The join replaces DG1 §4.2 with this table. h_min's content moves into R (row 13 keeps its place). DG1's "habit's full support" is named as h_min > 0 (CCDG1 m3).

### 1.4 T_max: two rows, and exactly which ground each touches (CCDG1 S4 on DG3; CCDG2 m1 on DG3)

DG3 declared T_max and called it the only reason consolidation does not lock in. Both critics place it at a switch.

**The rows, none chosen.**
- **(T-fin)** T_max is finite. It is fitted at population level (label ∅) per block class, as ν_lo is, by the prequential score of population material. A Benna–Fusi chain of declared depth m is a sub-row, with horizon exponential in m. The row gives SA″ and META+.
- **(T-∞)** T_max = ∞. It gives SA′ and LOCK(a).

**Which part of a switch's ground T_max reaches.** This separation is what the operator needs.
- **Content in disuse:** not reached, in either row.
  - Tempering is multiplicative and moves no mean (INV(a)). Under M-I, disuse also changes no count.
  - So a learned claim that receives no data keeps its mean, and her act (K-CE: certainty-equivalent, reading means) is unchanged.
  - "How fast unused content stops counting" is therefore *not* set by T_max. It is set by the pull (stabilized forgetting toward an untempered prior; DG3 §6), by R on the routing and the store (§5), and by the exchange (§5). Each of these is a row at `mourn.drains`.
- **Content against new, contrary data:** reached.
  - T_max bounds the precision ν_hi ≈ ĀT_max. So it bounds how many new data it takes to move an old claim: about ν_hi, against about the life's count under (T-∞).
  - That is the weight of old content against new evidence. It belongs to CCH3's "how fast learned content stops counting" only in the "when contradicted" sense.
  - So T_max is written beside `mourn.drains` and the prior pull, with this scope sentence. It is not chosen.

### 1.5 STARVE, restated and credited (CCDG1 S1 on DG3)

**Prop. STARVE′.** Under information-time clocks and pull-free priors, no evidence-driven rule reopens a block that receives no data.

**Credits.** The exceptions DG3's form missed are the evidence-driven forms of HM's (M-W) row and of the pull:
- a change-point posterior with a wall-time hazard (R-BOCPD; CJ2 in the record);
- stabilized forgetting toward an untempered prior (Kulhavý–Kraus; CJ6 in the record).

**C4, reread.** Under K-CE the act reads the mean, and tempering keeps the mean. So tempering keeps the certainty-equivalent act unchanged and raises the step when data return. That is plasticity, and it is not "worse".

**What survives as HM's own** is mean-preserving reopening: R writes share counts at no cost to any conditional. The alternative is reopening by a pull toward the prior, which moves means.

---

## 2. One rigidity rule (CCDG1 §0 and §5; CCDG2 §6)

### 2.1 Statement

**Setting.** Take a measurable space U, a coarse map κ: U → Z, and a law P on U. A **tilt** is a law Q ≪ P, written dQ/dP = g. Write P^κ for κ's marginal and P(· | κ = z) for the conditional on the cell κ⁻¹(z).

**Prop. RIG.**
- **(a) Exact rigidity** (Jeffrey 1965; Diaconis–Zabell 1982; Bradley 2005; CR5 in the record). Q(· | κ = z) = P(· | κ = z) for Q^κ-almost every z **iff** g is σ(κ)-measurable, that is, g = g̃∘κ.
  - *Argument.* If g = g̃∘κ, then Q(A | z) = ∫_A g̃(z)dP(·|z)/g̃(z) = P(A | z). Conversely, equal conditionals and the chain rule give dQ/dP = dQ^κ/dP^κ ∘ κ. ∎
  - Among all Q with a given marginal, this Q minimises KL(Q‖P) (Williams; Csiszár's I-projection; prior reading). The chain rule KL(Q‖P) = KL(Q^κ‖P^κ) + E_{Q^κ}KL(Q_z‖P_z) splits any tilt into a marginal (Jeffrey) part and a conditional (Adams) part. That is CR5's Prop. K.
- **(b) Inheritance by a learner.** Fit a conditional family {p_φ(u | z)} by maximum likelihood, or by a conjugate posterior, on data drawn from Q = g·P with g σ(κ)-measurable. The population target is
  φ*(g) = argmin_φ E_{z∼Q^κ} ℓ_z(φ),  ℓ_z(φ) := KL( P(· | z) ‖ p_φ(· | z) ).
  It equals φ*(1) for every g with the same support **iff** two conditions hold:
  - **(W) well specified on the support:** some φ₀ has ℓ_z(φ₀) = 0 for P^κ-almost every z;
  - **(S) separate:** the conditional's parameters and counts are disjoint from the marginal's, with prior independence, and no write driven by the marginal touches the conditional's statistics.
- **(c) The leak, when (W) fails.** If E_{Q^κ}ℓ_z is m-strongly convex near φ*(1), then
  ‖φ*(g) − φ*(1)‖ ≤ 2·TV(Q^κ, P^κ)·sup_z ‖∇ℓ_z(φ*(1))‖ / m.
  - Under (W), each ∇ℓ_z(φ₀) = 0, so the bound is 0.
  - So the leak is the product of the tilt's reach on the marginal and the per-cell misspecification gradient. That is covariate shift under misspecification (Shimodaira 2000; prior reading).
  - *Argument.* ∇R_g(φ*(1)) = ∫∇ℓ_z(φ*(1))(dQ^κ − dP^κ), because ∇R₁(φ*(1)) = 0. Its norm is at most sup‖∇ℓ_z‖·‖Q^κ − P^κ‖₁. Strong convexity converts the gradient into a distance. ∎
  - Check C1b: a linear conditional fitted to a quadratic truth under an exponential tilt shifts by 0.703, within the bound 1.505. A well-specified fit shifts by 3·10⁻¹⁶.
- **(d) What a tilt always reaches.** Even under (W) and (S), the tilt moves two things:
  - the marginal Q^κ;
  - **coverage:** the posterior's spread per cell, because the cells that receive data are the tilt's to choose.

  So need, or use, reaches *how much is learned where*, never *what is learned there*. Need reaches the target only through (c).

**Two ways the statement can fail, and nothing else.**
1. **The tilt reads inside a cell.** Its density is not σ(κ)-measurable, which means a reader is missing from κ.
2. **The learner couples the conditional to the marginal.** Either (W) fails, so the projection is weighted by the marginal, or (S) fails, through shared parameters or counts.

### 2.2 The repair, stated once

Each instance below is repaired by one of three moves, read off RIG:
- enlarge κ until every reader the tilt uses is in it;
- make the conditional family well specified at κ's resolution (nonparametric per cell, or with cell-dependent parameters);
- separate parameters and counts.

Reweighting by the inverse tilt is **not** admissible wherever the tilt's density reads a gate: Prop. CE(a) forbids it. It is admissible only where the weight is a need-free learned propensity on the state, which is DF4's W, and there it removes the leak of (c) up to W's calibration error.

### 2.3 Five instances, and every failure the critics found

| # | Claim (owner) | κ (coarse variable) | The tilt | (a) holds because | Failure found, and RIG's repair |
|---|---|---|---|---|---|
| 1 | Site rule: need may choose what a memory sees, never how it counts it (CY) | the site's state covariate X | need's selection of sites | selection is a function of X and the tape; ϖ reads no gate at V = ∅ (DG1 §2.5 reconciles V ≠ ∅) | (c) for a misspecified memory learner. Repair: DF4's W (need-free propensity on X) removes it up to calibration; otherwise the leak bound is a read |
| 2 | FREE: need reaches β, never ∼ (DG2) | (past, u_t): the joint past and the present command | her policy, a density on u_t given the past | the one-step channel P(o_{t+1} ∣ η_t, u_t) is a conditional on σ(past, u_t), and the policy's density is measurable there | **Multi-step observational morphs** condition on u_{t+1}, which is drawn *after* o_{t+1}. The policy's density is then not measurable on the conditioning σ-field, and (a) fails (CCDG1 S1 on DG2). Repair: causal conditioning, with L-step morphs composed from one-step tables (§6.1). A **lived ν** weights the metric by the tilted marginal, which is (c)'s route (CCDG2 S2 on DG2). Repair: a need-free ν (§6.1) |
| 3 | INV: use reaches shares, never what a unit stands for (DG3) | the unit index u | use: R's write and the clock | R's write is a function of ŷ_u, which is u-measurable | **R added (β, βμ) to one count**, giving precision without evidence. That is (S) failing through a shared count (CCDG1 S2 on DG3). Repair: separate share and statistic counts, with R on n^s only (§1.1). A **block clock** lets other units' use widen u's claim, which is (S) again. Repair: per-unit clocks for n^χ (§1.1) |
| 4 | MIN and LEAK: need chooses what her face does, never how (DG4) | the consequence C_z(u) | exp(−Φ(μ, Q(z, C_z(u)))/α) | FIB and LAW-C: every value piece reads u through C only | **Efference read directly** by a forecast at his slot: a reader outside κ (CCDG1 S4(a) on DG4). Repair: FIB's clause (§3.3). **Misspecified fibre family**: (c) (CCDG1 S3; CCDG2 S1). Repair: rows F-np (per consequence cell, well specified at its resolution) or twin-site fitting, otherwise the leak bound as an A1 read. **Shared parameters** (DG4's C5: σ² from 1.345 to 0.795): (S). That is row U beside ϑ_N (§6.2). **An effort reader** of the face: a reader outside κ unless it is in C. Repair: FIB puts it in C wherever it exists (§6.2) |
| 5 | DEC: need coarsens only at read time (DG2) | the decisional class D_μ(σ) | the tilt at (C) | the tilt reads σ only through its decision class | none found. Its learner side is instance 2 |

**Credits.** The rule is Jeffrey's, in Diaconis–Zabell's and Bradley's form, and Csiszár's I-projection. CR5 holds it in the record. Covariate shift under misspecification is Shimodaira's. What is the line's own is narrow:
- the five instances read as one;
- the two failure modes as an exhaustive list;
- the leak bound as the one read that every need-free claim carries.

### 2.4 What this buys the join

Five local proofs become one lemma and five κ's. Every need-free claim in the join now carries three things:
- its κ;
- whether (W) and (S) hold, written as a typing;
- the leak read 2·TV·sup‖∇ℓ‖/m wherever (W) is not exact.

RIG is a statement about laws and learners. It adds no state and no rule.

---

## 3. His slot: one table per K4 reading (CCDG1 S2 on DG1 and S4 on DG4; CCDG2 S2 on DG4 and m2–m3 on DG1)

### 3.1 The readings (CCG3 §8.2; constraints.md K4, K4b; problem-internal-state.md's replaced K4, D172)

- **D172**, the replaced K4: his signals may be learned from. Only maximising his expressions is forbidden.
- **(i) target only:** his face may not be a learning target, score or weight. It may be a regressor or an index.
- **(ii) any write:** additionally, his face may not be a regressor in any lived write.
- **(iii) original K4:** additionally, nothing his face moved may enter any learning signal.
- **(P) perception carve-out:** the lift's own identification of his blocks is exempt, and otherwise reading (i), (ii) or (iii) applies. This is **not on record**. It is written as a column only because CCDG1 names it as the one alternative.

### 3.2 The table (none chosen)

"Open" means the block learns by living under that reading. "Prior" means it stays at its prior or population value for life.

| Block at his slot, or reading his face | What it uses his face as | D172 | (i) | (ii) | (iii) | (P) |
|---|---|---|---|---|---|---|
| The port w_t (the lift's posterior mean; perception) | an input (conditioning; K4b allows it) | input | input | input | input; cut out of every learning signal by ⊘_full | input |
| B_w by the ϑ_N route (her motor trajectory as target, w as regressor) | regressor | open (per ϑ_N row) | open (per ϑ_N row) | prior | prior | as its base reading |
| B_w by the his-slot route (his commands as target, her command through C^vis) | target | open | prior | prior | prior | as its base reading |
| Δ_b (his offsets) | target | open | prior | prior | prior | open |
| θ_b (his viewing block) | target (his responses to her face) | open | prior | prior | prior | open |
| His learned rest (DC4's split) | target | open | prior = population neutral | prior | prior | open |
| ν (visibility spectrum; a read of θ_b, Δ_b) | through θ_b, Δ_b | his | her self-view under prior geometry | same | same | his |
| ρ (readability spectrum; a read of Σ₀, Σ̄_post) | input to a read (Clause BAR) | read | read | read | read | read |
| B_w's identified span (READ(e)) | through ρ | span of ρ > 0 | span of ρ > 0 (ϑ_N route only) | none lived | none lived | as base |
| f_I's scope row (b-F): information about his face blocks | through the blocks' posteriors | open, beside K4b | **empty** (the blocks do not move, so the gain is 0) | empty | empty | open for the lift's blocks |
| Store keys and replayed contents with face-derived features | key regressor | open | open (not a target, score or weight) | prior: keys without face features | read from ⊘_full-filed copies only (CCDG2 m2 on DG1) | as base |

**Consequences, stated.**
- **Under every strict reading (i)–(iii), his slot runs on her own law at prior offsets.** Δ_b, θ_b and his rest never leave their priors. So "his learned rest" equals the population or prior neutral, and **DG1's two "neutral" sub-rows coincide** under (i)–(iii). They differ only under D172 and (P) (CCDG1 S2).
- **ν moves only under D172 and (P).** Under (i)–(iii), ν stays at her self-view's readability under the prior viewing geometry. This retypes DG4 §2.3(c) and its §7 row (CCDG2 S2; CCDG1 S4(b)).
- **The his-slot route for B_w is open only under D172.** This is DG1 §3.3's correction, now also in DG4 §3.1(4)'s place.
- **Under reading (ii), B_w is not "B_w,pop".** It sits in the three-row cell below, which aligns DG4's "(ii): B_w = B_w,pop" with DG1's prior rows.

### 3.3 FIB's clause for her efference (CCDG1 S4(a) on DG4)

**FIB, completed:** every forecast at his slot reads her command through C^vis only, which is what he can see. Her efference stays an input to the fit of her own generator 𝔊. That is a learner, not a value piece, so it does not break LAW-C.

**Why this is needed.** RIG instance 4 requires the tilt to be C-measurable. A forecast at his slot that read u directly would make the tilt depend on fibre coordinates, and MIN would fail. DG4 §3.1(4)'s Π_ν → Π_ρ restriction already says this for B_w. This clause makes it a typing.

### 3.4 The cell where no lived route moves the port gain (CCDG2 m3 on DG1)

The cell is {ϑ_N twin-only} × {(i), (ii), (iii)}, together with {every ϑ_N row} × {(ii), (iii)}. In it, B_w has no lived route. Three rows are written side by side, and **none is called the reference**. DG1's "zero-mean prior as reference" is withdrawn in this cell.

| Row | B_w | What can emerge |
|---|---|---|
| zero-mean prior scale | 0 in mean for life | no following through the port; she follows his face only through what her act reads from the lift |
| population mean | B_w,pop | following as a corpus does |
| declared reflex under the ceilings | K4b(i)'s innate route | following by a declared reflex, bounded by ceilings |

Outside this cell, the zero-mean scale stays the prior's mean, and lived data move it.

---

## 4. Curiosity repaired (CCDG1 S1 on DG1; CCDG2 S3 on DG1)

### 4.1 The intake

**The shadow posterior.** For each block b in f_I's scope, the join keeps q_b. This is the block's conjugate posterior (or its [A] approximation) with two properties:
- it is filed at **weight 1 on admitted sites** (the filing weight W is not used), so it reads no gate through ϖ, even at V ≠ ∅;
- it is **tempered by HM's (S)** on the block's statistic clocks, with the same T_b.

It advances at filing, as a field update. It enters nothing but f_I's intake. It is kind 1 and costs one copy of the scoped blocks' statistics.

**The intake, net of forgetting.** Let q⁰_t be the forgetting-only step of q_{t−} (tempering with no datum), and q_t the step with the tick's datum y_t. Then

  ε_I(t) := Σ_{b ∈ scope} KL( q_{b,t} ‖ q⁰_{b,t} ).

- It is the realised gain of a Bayes update from the prior q⁰ to the posterior q. Forgetting alone contributes exactly 0.
- It is ≥ 0 at every tick.
- This is CCDG1's "learning progress net of forgetting" in a form that is non-negative by construction. CCDG1's difference KL(q‖q_{t−}) − KL(q̃‖q_{t−}) can be negative.

**Its forecast is Lindley's information.**

  E_{y∼q⁰-predictive}[ KL(q_t ‖ q⁰_t) ] = I(ϑ; y | q⁰).

Check C2 gives 0.00423 against 0.00423. As CCDG1 m4 asks, this is the *intake's* forecast. The value in (C) is a functional of the gain's law through f_I's gate.

**Bounded, with no hand-set cap.**
- For quantised y, KL(q(·|y) ‖ q) = E_{q(·|y)} log p(y|ϑ) − log p(y) ≤ −log p_{q⁰}(y), because log p(y|ϑ) ≤ 0.
- The quantiser's Dirichlet floor α, and HM's band (counts ≤ ν_hi), give p_{q⁰}(y) ≥ p_min := α/(ν_hi + K_yα).
- So ε_I ≤ |scope|·log(1/p_min): DF2's top box for f_I is derived from ν_hi.
- Check C2: DG1's counterexample has a realised gain of 0.418 and a surprisal of 4.605. The old bound H(y) = 0.056 was false. The new one holds.

### 4.2 The long-run rate identity (CCDG2 S3 on DG1)

Take a Gaussian conditional with precision count N, tempered by λ per step and receiving one datum per step.
- The information tempering removes per step is ½log(1/λ).
- The expected gain of the datum is ½log((λN* + 1)/(λN*)).
- At the stationary count N* = 1/(1 − λ) these are **equal, exactly** (check C2: 0.052680 = 0.052680 at λ = 0.9, and likewise at 0.99 and 0.999).

For a block with d effective parameters, the long-run intake per unit clock time is therefore

  ε̄_I,b ≈ (d_b/2)·Δτ/T_b.

**What follows.**
- **Not starved over a life.** Under HM, model uncertainty regrows at the rate set by T_b. f_I's long-run intake has a positive floor fixed by how fast each scoped block's world changes, as learned, not by a declared cap. Under (T-∞) the floor is 0 and CCDG2's starvation returns. That is one more consequence of T_max's rows (§1.4).
- **No noisy-TV pull.**
  - A source whose law is stationary is fitted with T_b → T_max (the prequential score finds no drift), so its replenishment is the smallest.
  - A source whose law drifts has a short T_b and a higher replenishment.
  - Irreducible noise adds nothing beyond d_b/(2T_b). Prediction-error curiosity would pay noise its entropy H(y) per tick for ever.
- **IS-9's carried rate identity** for f_I ("relieving intake ≤ the leak in the long run") is now a read: Σ_b ε̄_I,b against δ_a,I c\*_I.
  - Whether f_I sits at its set point or at a starved rest depends on its declared constants against the world's rate of change. That holds for f_I as for any family.
  - A starved f_I cell is a starved cell, and §5's place covers it.
- **Satiable, and K-CE untouched,** as in DG1 §5. f_I enters (C) only, and the shadow posterior feeds no learner.

### 4.3 L25's rows (none chosen)

- **(a)** Scope: her own body and her need-free world-model blocks.
- **(b-T)** Also his words and timing blocks. This row sits beside L25 ("a model of his replies may inform knowing, but may not score choices") and `play.his_response`. Its forecast enters (C), which is the scoring L25 speaks of, so the row is L25's to open or close.
- **(b-F)** Also his face blocks. It is empty under (i)–(iii), because those blocks do not learn (§3.2). Under D172 it sits beside K4b ("not scored by anything that predicts how his face … will change") as well as L25.
- **(c)** Information about 𝒬: the split evidence of leaves she occupies (CCDG2 §6). Curiosity then varies by place without anything being named.
- **Sub-row:** whether dormant or archived blocks are in scope (CCL3).

---

## 5. A starved cell's place, written in full (CCDG2 S1 on DG1, S1 on DG3, m1 on DG1; CCDG1 §5)

### 5.1 The six coordinates (none chosen)

A cell c of family f whose content her world no longer feeds (s_c → 0) has the following coordinates.

| # | Coordinate | Rows | Owner |
|---|---|---|---|
| P1 | exchange rate | ρ_f = 0 or ρ_f > 0 | DG1 §1.4 |
| P2 | where the outflow goes (only when ρ_f > 0) | M (moved: the deficit returns to the family's pool) or D (replaced at the held rest: the deficit is removed) | DG1 §1.4 |
| P3 | the return clock, meaning which π the exchange reads | C (conjugate counts n_c/N), H (HM-tempered share n^s_c/N^s at horizon T_b) or W (DF2's windowed share drift s_c) | CCDG2 S1 on DG1 |
| P4 | R on the routing block | on or off | CCDG2 S1 on DG3 |
| P5 | R on the store's history factor | on or off | CCDG2 S1 on DG3; DH4 slot of CCDG2 |
| P6 | the clock of the cell's claim η_c (its statistic count) | M-I (claim unchanged in disuse) or M-W (claim widens toward ν_lo) | DG3 §5; `own.time` |

### 5.2 What each coordinate does, derived

**P1 and P3: drain and return times.** The exchange gives ω̇_c = ρ_f(ω_f π_c/π_f − ω_c). Let her world feed c's content again at a fraction f_c of the family's filed mass.
- **Drain:** ω_c falls at rate ρ_f toward ω_fπ_c/π_f.
- **Return:** ω_c follows π_c with lag 1/ρ_f. π_c returns to f_c on a time that depends on P3:
  - **C:** about N_c₀/A_f, the life's filed count up to then divided by the family's filing rate. In data units that is the life so far, so the return barely runs after a long life (CCDG2 S1).
  - **H:** about T_b ≤ T_max, whatever the age.
  - **W:** about the window length.
- **Read:** the drain-to-return ratio (1/ρ_f + T_ret)/(1/ρ_f), per family. At (ρ > 0, C) it grows with age without bound. At (ρ > 0, H or W) it is bounded.

**P4: R on the routing.** Routing is r_c(o) = π_c p(ψ(o)|η_c)/Σ_{c′}π_{c′}p(ψ|η_{c′}). With R on, π_c rests in the boundary layer near θ⁻_b·π_f rather than at 0. So c takes a share of every content whose likelihood under its claim is nonzero, even at a fixed claim (M-I). **R-on is a route by which a starved cell is fed, slowly, by nearby content.** This holds under either clock, which corrects DG3 §5's "M-I leaves that ground as DF2 has it" (CCDG2 S1 on DG3). Read: the intake taken by cells held at the floor, per unit time.

**P1 × P4: the composition** (CCDG1 §5). With ρ > 0 and R on, the exchange drives ω_c toward ω_f π_c/π_f ≈ ω_f θ⁻_b. Check C4: 0.010 and 0.050 of the family's volume at θ = 0.01 and 0.05.
- The starved cell's volume then rests at a floor, never at 0.
- Under D, the deficit carried by that floor volume is never replaced.
- Under M, that deficit stays in the cell, and the cell's gate stays open at weight ω_fθ⁻_b·μ_c.

**P2 = D: relief without intake** (CCDG2 m1 on DG1). Under D, the family's deficit obeys

  d/dt Σ_c ω_c(c\* − a_c) = (relief by intake) − (leak) − Σ_{c: q_c<0} |q_c|·(c\* − a_c) + (inflow at the held rest),

where the third term is deficit removed by the exchange. **D is the one row in which a need can be relieved by time alone.** IS-9's carried rate identity is written with this term at D, and is unchanged at M and at ρ = 0.

**P5: R on the store.** A floor share of recall for entries no longer used. That is CCH3's reading of `mourn.drains`, "how fast learned content stops counting", in its disuse sense. R off is the store as written. Owner of the deeper form: CCDG2's DH4 row, now DH2's "what a memory may learn to keep". This design writes only the two rows.

**P6: the claim's clock.**
- Under M-I, the claim's mean and precision are unchanged in disuse.
- Under M-W, the precision falls toward ν_lo,u and the mean is unchanged (INV). So the widened claim can take a share of nearby content, through P4 if R is on, or through routing alone at π_c > 0.
- With per-unit statistic clocks (§1.1), other units' use never widens c's claim. That closes CCDG1 S2's "a starved unit's claim even tightens in disuse" at its source.

### 5.3 The place as one table (composites the operator would compare; none chosen)

| Row | ρ_f | P2 | P3 | P4 (routing R) | P6 | A starved cell's volume | Its deficit | Fed by nearby content? | Return when content comes back |
|---|---|---|---|---|---|---|---|---|---|
| round DF as written | 0 | — | — | off | M-I | stays ω_c | stays open at ω_c | no | through routing only, at O(1/N) |
| exchange, counts | > 0 | M or D | C | off | either | → 0 (never reached) | M: to the family pool; D: removed | no | ~ age (one-way in practice) |
| exchange, tempered | > 0 | M or D | H or W | off | either | → 0 | as above | no | ~ T_b or the window, then 1/ρ |
| floor only | 0 | — | — | on | either | stays ω_c | stays open | yes, at share ~ θ⁻ | at a step in [1/ν_hi, 1/ν_lo] |
| exchange and floor | > 0 | M or D | H or W | on | either | rests at ≈ ω_fθ⁻ | M: open at the floor weight; D: the floor volume's deficit never replaced | yes | bounded |

- `mourn.drains`, `detach` and `letgo.operator` are read off this table. The search decides none of them.
- `bond.any` and `depth.zero_sum` keep their place: every row conserves the family's measure (DG1 §1.4).
- DG2 FEED 9 holds in every row: no leaf of 𝒬 and no cell is ever pruned.

---

## 6. What the join takes from DG2 and DG4, and LOW-PAST's cut

### 6.1 From DG2: places that feed nothing discrete (CCDG1 S1–S3, CCDG2 S1–S2 on DG2; owner of the deeper form: DH2)

The join adopts these, without deepening them.
- **Causal conditioning** (CCDG1 S1). Morphs are m(η) = P(Y_{t+1:t+L} ‖ X_{t:t+L−1}) in Kramer's sense.
  - Only one-step laws P(o-class | leaf, u-class) are estimated from the record. L-step morphs are composed from those tables.
  - FEED gains one line: an empirical multi-step morph is never a split input.
  - This is RIG instance 2.
- **Leaves as automaton states** (CCDG1 S2). After a new η's first assignment by (Q), the tick follows the table: c_{t+1} = δ(c_t, u-class, o-class). (Q) is used only where δ is undefined. 𝔲 stays a read of the table's disagreement with (Q). The pointer to c_t is kind 1, like an occupant.
- **DIM** (CCDG1 S3). d_μ(β_X) ≤ h_X(U, O)/|log τ|. Its numerator is the joint entropy rate of her commands and her world. Two hypotheses are attached as reads: M_ϑ's observability rank, and the minimum mixed-state coordinate.
- **Nothing discrete is fed** (CCDG2 S1).
  - FEED rows 1–2 become "no". c_t, 𝒬, places, χ and DF6's memberships all fall under one Clause BAR.
  - The habit and the store's keys read only what they already read: the continuous need-free filter state η, or its morph coordinate Oη. No argmax over places is ever formed.
  - The act-neutral split row, in which the children copy the parent's habit parameters at a causal split, is written as a row, not adopted.
  - Claude's eventual naming of a place stays above the state: no index, and no word attached to one, returns into a feature, a key or a price. No new fixed prompt text is proposed.
- **ν need-free at every ϑ_N row** (CCDG2 S2). The join's reference is the innate habit's dream law (θ_pop, label ∅, full support). The uniform law on command classes is a row. The lived habit's ν is a row beside ϑ_N, where RIG(c) says need reaches the estimate through the metric's weights.
- **Kind** (CCDG1 m4; CCDG2 m4): 𝒬 is kind 1. DG2's redundancy read is renamed ϱ_{c′c″}, so it does not collide with ρ_f.

### 6.2 From DG4: the face with correct norms (CCDG1 S1–S4, CCDG2 S1–S2 on DG4; owner of the deeper form: DH4)

- **LOOP in the norms that make each read self-adjoint** (CCDG1 S2). Let ‖·‖_his be the Σ₀⁻¹-weighted norm on his command space and ‖·‖_her the (Σ₀^her)⁻¹-weighted norm on hers. K is self-adjoint and positive semidefinite in ‖·‖_his, with ‖K‖_his = max ρ_i, and likewise K_b. Submultiplicativity then gives

  ρ(K_b B_b K B_w) ≤ max_j ν_j · ‖B_b‖_{her→his} · max_i ρ_i · ‖B_w‖_{his→her},  ‖B‖_{X→Y} := ‖Σ_Y^{−1/2} B Σ_X^{1/2}‖₂.

  - Check C3, on CCDG1's E1 setting: ‖K‖₂ = 1.387 but ‖K‖_Σ₀ = 0.990 = max ρ. Over 20 000 orthogonal gain pairs, ρ(L) reaches 1.922, and the weighted bound is never violated.
  - DF6's g_her·g_his bounds ρ(L) when the g's are these weighted norms, not Euclidean ones.
  - LOOP(b), L = 0 when B_w maps the readable span into ker K_b, is unaffected.
- **MIN credited and renamed** (CCDG1 S1): "minimal intervention in law (Jeffrey rigidity on consequence fibres)", RIG instance 4. Credit goes to CR5, Jeffrey, Diaconis–Zabell, Bradley and Csiszár. **Todorov–Jordan's structured variability at satiation is not produced.** In optimal feedback control, effort cost and signal-dependent noise shape the fibre with no need at all. Here ΔV_h ≡ 0 at satiation.
- **The effort channel.** FIB lists every reader of her face. So wherever the plant has a metabolic cost that feeds a declared body variable, that reader is in C by FIB's own exhaustiveness. Fibres then become effort level sets, and need can reach tension and co-contraction through it. This is a typing consequence, not a choice (CCDG1 S1; CCDG2 m1 on DG4). Where no such reader exists, "tension is out of need's reach" is added to the expressivity price.
- **LEAK under misspecification** (CCDG1 S3; CCDG2 S1). LEAK is exact under (W) and (S), and its leak bound is RIG(c), booked as an A1 read. Rows beside ϑ_N, none chosen:
  - **F:** disjoint parameters, so need marks consequences only;
  - **F-np:** F with a fibre family that is conditionally nonparametric per consequence cell, so (W) holds at the cell's resolution;
  - **U:** shared parameters, so need marks manner too (C5's direction).

  If F is kept as the default, it is argued on identifiability grounds independent of ϑ_N: manner and consequence are learned from different evidence. Whether ϑ_N's "on" side includes manner is then the switch's own content (row U).
- **The private face inherits FB** (CCDG2 m2 on DG4). ℱ ∖ 𝒱 can move her body's other rates but never relieve a need. Read: the felt rows' projection on each need's defining reaction, which must stay 0.
- **READ's free scalar** (CCDG1 m2): I(û_b; frames) = −½Σ_i log(1 − ρ_i) in the Gaussian case. The ρ_i lie in [0, 1]; they are squared canonical correlations (Hotelling; CC4 in the record).
- **His-slot typing:** §3.

### 6.3 LOW-PAST's cut, stated (CCDG1 S3 on DG1; CCDG2 m4 on DG1)

The section is retitled "LOW-PAST reduced to the 𝔟 axis".

**The cut at 𝔟 lived is replay except j.** In both histories of an IS-9 pair for need j, every body node except j's block is held at its lived value, and only j's block differs.
- This is what "her lived body is world" means in CZ4 §2.4's statement, where every cut node is held equal. World nodes are low inputs, and in a noninterference statement low inputs are replayed, not recomputed.
- With j's block excluded from the cut, IS-9 for j is not vacuous (horn 1 closed). Outside gates are equal by construction, so B is exact (horn 2 closed).

**Recomputation is written as a row.** Treating the body as system, with only j's past differing, settles LOW-PAST by reachability. B holds for each need k with no path j → k in the body graph, and A elsewhere. Under STAR every leaf couples through the hub (L_{Bj}L_{kB} ≠ 0), so this row is A almost everywhere.

The thinning of the need-free share with the number of declared needs now sits wholly at 𝔟 present and strict, and at the recomputation row. It goes into the 𝔟 context note.

---

## 7. Against existing operations, in the original

Each row says what the joined operation does that the other cannot, and the reverse.

| Operation | What the join does that it cannot | What it does that the join cannot |
|---|---|---|
| **Softmax attention** | a read whose weights are measure × level, invariant under refinement (VOL, ROUTE); its learned parts keep learning by living, with a step bounded away from 0 and above by use (SA″), so nothing consolidated is permanent and nothing is frozen at training's end | QKV learned over large contexts; no use-driven plasticity question arises, because weights are fixed after training |
| **Linear attention, fast weights, delta rules, gated DeltaNet, RetNet decay** | their data-dependent decay is HM's (S) with no band, no floor and no share/statistic split. An unwritten slot decays to 0 (LOCK row 2). HM keeps it receptive at its own mean, and RIG makes "decay moves no mean" a typed property | O(1) associative recall at scale, trained end to end |
| **SSMs (S4, Mamba)** | a state that grows by act-preserving embedding with a growth-invariant contraction metric (CHART, STAR); a learning schedule whose stationary spread has a closed form (SA″(b)) | long learned convolution kernels; Mamba's Δ gates by content, not by use |
| **Memory networks, NTM, DNC** | DNC's usage vector overwrites the least-used slot; R does the reverse and keeps it receptive without moving what it stands for (RIG instance 3). Starved entries have a written place (§5) | differentiable addressing learned end to end |
| **Hopfield networks (classical and modern), palimpsests** | multistability placed on stated circuits, with lock-in a stated property of schedule × boundary (§1.3), not of an energy; palimpsest decay is (S) without a floor | one energy for storage and recall |
| **Predictive coding, active inference, HGF** | epistemic value only as a satiable family, whose long-run intake equals the information forgetting removes (§4.2) and so is set by the world's learned rate of change. Precision reopens by use, not only by error (STARVE′) | one scalar for perception, learning and action; epistemic value as a standing term |
| **Intrinsic-motivation RL** (prediction error, information gain, learning progress) | learning progress *net of forgetting* that is non-negative per tick, bounded by surprisal under a derived floor, and paid to noise no more than to any stationary block | unbounded, never-satiating exploration (deliberately absent) |
| **Covariate-shift correction** (Shimodaira's importance weighting) | RIG says where it is admissible (a need-free propensity on the state, DF4's W) and where it is forbidden (any weight that reads a gate). Elsewhere, well-specification per cell replaces it | correction of any shift, at the cost of reading the shift |
| **Homeostatic and metaplastic rules in their field** (Turrigiano, BCM, Abraham–Bear; Zenke–Hennequin–Gerstner) | regulation on admitted, ϖ-weighted filed mass only, with ϑ_N deciding what counts as use; regulation proven never to change what a unit stands for (RIG instance 3); typed clocks | regulation of every cause of activity, with fixed absolute set points |
| **Stochastic approximation with constant steps** (Kushner–Yin; Benveniste–Métivier–Priouret) | SA″ *is* their theorem. What is the line's own is that the step band is set by a use-driven homeostat with a reflecting boundary, so neutral directions do not fix | — |

---

## 8. Constants

| Constant | Class | Argued |
|---|---|---|
| T_b | learned [E] (prequential score on need-free sites) | DG3 |
| T_max | rows (T-fin: fitted at label ∅, or a Benna–Fusi chain of declared depth; T-∞) beside `mourn.drains` and the prior pull | §1.4; not chosen |
| ν_lo (share and statistic) | learned at population level, label ∅ | DG3 |
| ε_b, ε′_b, κ_b, τ_a | hyperparameters of learning; κ and τ_a are set by conditions (FAST two-sided, FLOOR with the 1/m of CCDG1 m2: 2κθ ≥ η²/m) | §1.1; DG3 |
| the clock mix w_b | learned, or fixed by `own.time`'s row | DH3's slot |
| r₀ (time-scale ratio) | hyperparameter of learning | SA″ (H2″) |
| α (quantiser floor) | existing Dirichlet floor | gives p_min (§4.1) |
| ρ_f; P2–P6 | the place of `mourn.drains`, `detach`, `letgo.operator` | §5; none chosen |
| f_I's constants and unit ω_I | θ_decl (C2) | DG1 §5 |
| ν (DG2's reference input measure) | structural: θ_pop's dream law; uniform and lived as rows | §6.1 |
| B_w's prior rows in the no-lived-route cell | three rows | §3.4; none chosen |
| (s₀, s₁, P_f) | [A], computed | DG1 |

No hand-set table remains. Every switch-adjacent constant is a row.

---

## 9. Count, size, switches

**Write rules: 2.**
1. **The tick:**
   - DG1 §11's list;
   - DG4's factorised face laws;
   - at filing, HM's sensor and the shadow posterior's step (field updates);
   - c_t, read by the table δ.
2. **The commit:**
   - HM on every block, with shares and statistics on their clocks and R two-sided;
   - grammar moves on cells and on 𝒬;
   - [A] refits;
   - CHART, STAR and widths;
   - the stable-zero continuation check (SA″'s reads).

**Kinds of state: 2.**
1. **Kind 1:** a point of 𝒬⁺, as in §0.
2. **Kind 2:** the store, with HM's fields per entry.

**Exceptions:** 8 folded, 14 apart (19 with conventions), unchanged in number.
- h_min's content is replaced by R inside row 13 [K]+[D].
- H-DOE and (H2″) join SA's hypotheses in rows 4 and 7.
- RIG is a lemma and LOCK's table is a proposition, so neither is an exception.
- No module.

**Size added over DG1.**
- Per unit: one float for n^s (the split), plus the sensor a_u.
- Per block: θ⁻ and θ⁺.
- Per scoped block: one copy of its statistics for the shadow posterior.
- 𝒬: per leaf, a centre, a mass and a transition table.
- Nothing per cut or per version beyond DG1.

**Switches and readings (context only; none decided).**
- **`mourn.drains`, `detach`, `letgo.operator`:** §5's six coordinates P1–P6 and the composite table; IS-9's extra term at D; T_max's scope sentence (§1.4).
- **The prior pull on means:** three rows written apart (pure tempering, stabilized forgetting, symmetric pseudo-count; DG3 §6). T_max sits beside them.
- **`own.time`:** the clock rows M-I, M-W and a learned mix, now per unit for statistic counts (§1.1).
- **ϑ_N:**
  - three rows (DG1 §7);
  - DG4's rows F, F-np and U;
  - ν's lived row (DG2);
  - under the lived row, ε_b and T_max grade how far R evens out need's mark on use, and how long that mark lasts (CCDG2 m2 on DG3).
- **K4 and its readings:** §3's table, with the (P) column not on record; ⊘_full covers the store.
- **L25 and `play.his_response`:** f_I's rows (a), (b-T), (b-F) and (c) (§4.3).
- **IS-9's 𝔟 axis:**
  - EST, LP's cut (replay except j; recomputation as a row);
  - places hold interoceptive content only under 𝔟 lived (CCDG2 m2 on DG2);
  - the need-free share's thinning sits at the stricter cells.
- **`seek.forecast`:** ν and ρ(L) stay reads.
- **`ache.ages`, `bond.any`, `depth.zero_sum`, K9:** as DG1.
- **No new fixed prompt text for Claude is proposed. No operator question is added.**

---

## 10. Every serious objection of round DG, answered

| # | Critic, design: objection | Answer | Where |
|---|---|---|---|
| 1 | CCDG1 S1, DG1: curiosity's bound is false; forgetting brings back the noisy-TV pull; the intake reads gates through ϖ | Shadow posterior at weight 1 on admitted sites (no gate read). Intake KL(q_t‖q⁰_t), net of forgetting and ≥ 0. Bound by surprisal under a floor derived from ν_hi (0.418 ≤ 4.605). Under tempering, the long-run intake is d/(2T_b), set by the world's learned drift, so noise is paid no more than any stationary block | §4.1–4.2 |
| 2 | CCDG1 S2, DG1: the his-slot correction closes Δ_b, θ_b and his rest too, so the "neutral" sub-row is defined only under D172 | One table: blocks × {D172, (i), (ii), (iii), (P)}. Under (i)–(iii) his slot is her law at prior offsets, and the two neutral sub-rows coincide. (P) is a column not on record | §3.2 |
| 3 | CCDG1 S3, DG1: LP's dilemma on what the cut holds | The cut at 𝔟 lived is replay except j, which is CZ4's "every cut node equal". Not vacuous, and B is exact. Recomputation is a row, settled by reachability (A almost everywhere under STAR). Retitled "reduced" | §6.3 |
| 4 | CCDG2 S1, DG1: the way back is one-way under conjugate counts | The return clock is coordinate P3, with rows C, H and W. Return times are derived: ~ age under C, ~ T_b under H, ~ window under W. The drain-to-return ratio is a read. Nothing chosen | §5.1–5.2 |
| 5 | CCDG2 S2, DG1: SA′ needs decreasing steps, which select lock-in; LOCK(c) silently assumes a floor | HM as every block's schedule, with steps in [γ_min, γ_max]. SA″ restated for tempered steps: tracking, a Lyapunov-equation spread, exit times. LOCK as one table, with h_min named. SA′ kept as the T-∞ row | §1.1–1.3 |
| 6 | CCDG2 S3, DG1: curiosity starved over a life; row (b) reads his face | Long-run rate identity: intake equals the information forgetting removes (C2), with a positive floor set by T_b. Row (b) split into (b-T) beside L25 and (b-F), which is empty under every strict K4 reading and beside K4b under D172 | §4.2–4.3 |
| 7 | CCDG1 S1, DG2: closed-loop morphs are not policy-free | RIG instance 2: the policy's density is measurable on σ(past, u_t) but not on future inputs. Causal conditioning; one-step tables composed; FEED gains a line | §2.3, §6.1 |
| 8 | CCDG1 S2, DG2: nearest-centre descent cannot realise determinisation | Leaves are automaton states (c_{t+1} = δ(c_t, u, o)); (Q) is a fallback only; 𝔲 is a read | §6.1 |
| 9 | CCDG1 S3, DG2: DIM's numerator is h(U, O); hypotheses unstated | d_μ ≤ h_X(U, O)/|log τ|, with observability rank and minimum coordinate as stated hypotheses with reads | §6.1 |
| 10 | CCDG2 S1, DG2: the hard leaf index feeds the habit and keys | FEED rows 1–2 become no. One Clause BAR for c_t, 𝒬, places, χ and memberships. The habit and keys read η (or Oη) only. The act-neutral split is a row. Naming stays above the state | §6.1 |
| 11 | CCDG2 S2, DG2: ν is need-free only at one ϑ_N row | ν is θ_pop's dream law (label ∅) at every row; uniform is a row; lived ν is a row beside ϑ_N, through RIG(c) | §6.1 |
| 12 | CCDG1 S1, DG3: STARVE too general; C4 reads the wrong quantity | STARVE′ restricted to information clocks and pull-free priors. R-BOCPD (CJ2) and stabilized forgetting (CJ6) credited as the evidence-driven forms. C4 reread: the CE act is kept, and the step rises on return | §1.5 |
| 13 | CCDG1 S2, DG3: R adds precision without evidence | Share and statistic counts are split, and R writes n^s only. Statistic counts temper on their own unit's clock. INV then holds for every conditional moment (RIG instance 3, condition (S)) | §1.1, §2.3 |
| 14 | CCDG1 S3, DG3: FAST linearises a two-sided loop with a one-sided R | R is two-sided (upper threshold θ⁺, removal on n^s at no cost to any conditional). FAST is then the condition on both sides. Exact form: DH3 | §1.1 |
| 15 | CCDG1 S4, DG3: T_max carries the whole result and sits at a switch | Two rows (T-fin, fitted at label ∅ or a chain; T-∞), none chosen. A scope sentence: T_max reaches the weight of old content against *new* data, never content in disuse, because tempering moves no mean | §1.4 |
| 16 | CCDG2 S1, DG3: R on the routing and the store reaches `mourn.drains`/`detach` under either clock | P4 and P5 are rows (on/off). The floor feeding nearby content is derived under M-I too. The read is intake taken by floor-held cells. Composition with the exchange: volume rests at ≈ ω_fθ⁻ (C4) | §5 |
| 17 | CCDG1 S1, DG4: MIN is Jeffrey rigidity; Todorov–Jordan not produced; effort is a third channel | Renamed and credited (CR5, Jeffrey, Diaconis–Zabell, Bradley, Csiszár). RIG instance 4. Todorov–Jordan's satiation variability stated as not produced. The effort reader is in C wherever it exists, by FIB | §2.3, §6.2 |
| 18 | CCDG1 S2, DG4: LOOP's bound is false in Euclidean norms | The bound restated in the Σ₀-weighted norms, where ‖K‖ = max ρ. C3: 0 violations in 20 000 orthogonal pairs, against ρ(L) up to 1.922 | §6.2 |
| 19 | CCDG1 S3, DG4: LEAK is exact only under a well-specified family | RIG(b)–(c): exact under (W) and (S); otherwise the leak bound 2·TV·sup‖∇ℓ‖/m as an A1 read. Rows F, F-np and U | §2.1, §6.2 |
| 20 | CCDG1 S4, DG4: efference outside C; ν's K4 typing contradicts DG1 | FIB's clause: forecasts at his slot read her command through C^vis only. ν moves only under D172 (and (P)), per §3.2 | §3.2–3.3 |
| 21 | CCDG2 S1, DG4: the disjoint factorisation narrows ϑ_N; LEAK needs well-specification | Rows F, F-np and U beside ϑ_N; F argued on identifiability, not on ϑ_N; the leak bound under misspecification | §6.2 |
| 22 | CCDG2 S2, DG4: K4 (i) mis-typed for the his-slot route and ν | Adopted DG1's typing in one table: the his-slot route and ν learn only under D172. "(ii): B_w,pop" replaced by the three-row cell | §3.2, §3.4 |

**Minors.**
- **CCDG1 on DG1:**
  - m1: CHART reads "contracting while in 𝔅_f; outside, AREA only".
  - m2: the exchange's coupling is an averaging coupling. In the Jacobian, the inflow row has −(q/ω_c)I on the diagonal and +(q/ω_c)I off it, with row sum 0. So in a block-weighted ℓ∞ matrix measure it adds at most 0, and each cell keeps c_f in (a, b). In the (a, z) chart, the margin loss is bounded by |φ″/φ′|·|b_r − b_c|·q/ω_c on 𝔅_f, which is a read. On outflow there is no coupling.
  - m3: named in §1.3.
  - m4: "the intake's forecast" (§4.1).
- **CCDG1 §6:** C1's search setup is recorded as CCDG1's E4 (Nelder–Mead, 25 starts, a 25 × 25 grid on [0.1, a_max] × [0.2, 2], upper-triangular P). It is the reproducible reference.
- **CCDG2 on DG1:**
  - m1: IS-9's extra term at D (§5.2).
  - m2: ⊘_full covers store keys and replayed contents (§3.2).
  - m3: the three-row cell (§3.4).
  - m4: "reduced" (§6.3).
- **CCDG1 on DG2:**
  - m1: LOSS credited to Slonim–Tishby's agglomerative information bottleneck (CCN2, CO6).
  - m2: ACT-LOSS uses c's oscillation, (sup c − inf c)·δ.
  - m3: tape-drawn ties.
  - m4: kind 1 (§6.1).
- **CCDG2 on DG2:**
  - m1: tape-drawn ties.
  - m2: the 𝔟 note (§9).
  - m3: τ is a property of the fitted model, never a target; d_μ's bound is reported beside every certificate.
  - m4: kind 1, and ϱ renamed (§6.1).
- **CCDG1 on DG3:**
  - m1: §1.3.
  - m2: FLOOR's 1/m (§8).
  - m3: H-DOE's read (§1.2).
- **CCDG2 on DG3:**
  - m1: T_max fitted at label ∅ or a chain (§1.4).
  - m2: ε_b and T_max in the ϑ_N row (§9).
  - m3: the sensor at V ≠ ∅ cites DG1 §2.5, and at V = ∅ it is gate-free.
  - m4: one LOCK (§1.3).
- **CCDG1 on DG4:**
  - m1: ΔV_h's sign is that of 1 − mean_i(1 + h_i)⁻¹.
  - m2: §6.2.
  - m3: J_C's cache error is a second A1 term, with its read: the change of J_C across the class against the linearisation radius.
- **CCDG2 on DG4:**
  - m1: effort (§6.2).
  - m2: FB on ℱ (§6.2).
  - m3: principal angles between 𝒱 and ℱ before and after a look change, as a read.

---

## 11. Failure modes, weakest first, each with its read

1. **The SA″ spread is too wide for a block's evidence scale.** This happens when T_b is short and the data are sparse. Read: the stationary spread γ̄Σ_θ against the posterior's own scale.
2. **(W) fails broadly,** so the leaks of RIG(c) are large wherever a tilt is strong. Read: 2·TV·sup‖∇ℓ‖/m per instance.
3. **R's two-sided boundary-layer bias** works against the evidence in the layers. Read: the layer's mass and the evidence lost there.
4. **f_I's long-run intake falls below its leak** wherever every scoped block's world is stationary. Then f_I sits at a starved rest. Read: the rate identity of §4.2.
5. **(H2″) is violated** (calibration not fast enough). Read: e_V's calibration error against r₀.
6. **The weighted LOOP bound is loose** where the gain operators are far from orthogonal in Σ₀ (check C3). Read: ρ(L) itself, which is computed anyway.

---

## 12. Checks (/tmp/claude-0/dh1/c.py → c.out; equations only)

| Id | What | Result |
|---|---|---|
| C1 | RIG(a): a tilt measurable in z, against one that is not, on a random 4 × 5 joint | max conditional change 5.6·10⁻¹⁷, against 0.138 |
| C1b | RIG(b)–(c): a linear-in-z mean fitted to a quadratic truth under an exp(1.5z) tilt, against a well-specified fit | shift 0.703 ≤ bound 1.505; well-specified shift 3.3·10⁻¹⁶ |
| C2 | Curiosity: realised KL, surprisal and H(y) for Beta(1, 99), y = 1; Lindley's identity; information removed by tempering against expected gain at N* = 1/(1 − λ) | 0.418 ≤ 4.605 (H = 0.056); 0.00423 = 0.00423; equal at λ = 0.9, 0.99, 0.999 |
| C3 | LOOP: CCDG1's E1 setting, 20 000 orthogonal gain pairs, against the Σ₀-weighted bound | ‖K‖₂ = 1.387, ‖K‖_Σ₀ = 0.990 = max ρ; max ρ(L) = 1.922; 0 violations |
| C4 | Exchange × floor: the volume rest ω_fπ_c/π_f at π_c = θ⁻ | 0.010, 0.050 |
| C5 | Tempered SA, scalar Lyapunov case: exact stationary variance against γσ²/(2a) | 0.005025 against 0.005000 (γ = 0.01); 0.000500 against 0.000500 |

---

## 13. Sources

**In the record (read or re-read this session):**
- CR5 (Jeffrey, Diaconis–Zabell, Bradley, Williams; Prop. K's chain-rule split);
- CCG3 §8.2;
- constraints.md K4, K4b and L25;
- problem-internal-state.md (D172);
- DF1's exception table;
- round DG's four designs and two critiques.

**Via round-DG designs and critics (checked there):**
- Zenke, Hennequin and Gerstner 2013; Turrigiano et al. 1998; Bienenstock, Cooper and Munro 1982; Abraham and Bear 1996; Kirkwood, Rioult and Bear 1996 (DG3);
- Barnett and Crutchfield 2015 (DG2);
- R-BOCPD (CJ2), stabilized forgetting (CJ6), Slonim–Tishby (CCN2, CO6), canonical correlations (CC4) (CCDG1).

**Prior reading, not re-checked:**
- Kushner and Yin 2003 (constant-step weak convergence);
- Benveniste, Métivier and Priouret 1990;
- Borkar 1997;
- Freidlin and Wentzell;
- Csiszár 1975;
- Shimodaira 2000 (covariate shift under misspecification);
- Lindley 1956;
- Kramer 1998 (causal conditioning);
- Hotelling 1936;
- Benna and Fusi 2016 (notes in the record);
- Kulhavý and Kraus 1996.

No dataset or code was downloaded. No experiment was run.

---

## Hand-back

- **Core.** Round DG joined as one operation.
  - HM is every block's step schedule. Its steps stay in a band, and SA″ restates convergence for them: tracking, a Lyapunov spread and exit times, so nothing locks in on the finite row. SA′ and LOCK(a) are the T-∞ row.
  - One rigidity lemma (RIG) gives the site rule, FREE, INV, MIN/LEAK and DEC, with one leak bound and two failure modes.
  - His slot has one table per K4 reading.
  - Curiosity's intake is KL(q‖q⁰) on a tempered, unweighted shadow posterior.
  - A starved cell's place has six coordinates.
- **Count.** 2 write rules, 2 kinds of state; 8/14 (19), unchanged.
- **Objections.** All 22 serious ones are answered in §10.
