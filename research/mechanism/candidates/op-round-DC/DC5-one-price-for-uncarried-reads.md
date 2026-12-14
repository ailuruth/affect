# DC5: One price for uncarried reads, with nothing priced in the store. Each tick solves two rational-inattention problems over the same readers. The **twin** is solved on the need-free reading of her one life (DB2's ∅-reading). It is reserved: it runs first, at the bare marginal cost of a nat, and only it may feed carried belief. The **increment** is what open needs buy on top of the twin. It is priced at one shared shadow price over the capacity the twin leaves, and it feeds only the act. Every reader hands the act an expectation. No reader draws, so no record ever holds a priced draw, and the emitted act is the only output of the present that lasts. Perception's items are DB4's normalised mixture components. A need buys which components its tilted particles come from, never how many particles the need-free ladder has and never its temperature. Stakes come in two rows of equal standing: valence-blind log-score stakes (DB5's VB) and value-of-information stakes under her own act's soft policy, which are asymmetric only where her acts are. PRICE-TYPE holds for both, and it is restated over every consumer that lasts: carried state, records, store decisions, learning targets, parameters and caches. The capacity form is credited as the field's: Bundesen's TVA, Kahneman's single resource, Maćkowiak–Wiederholt. 2 write rules, 2 kinds of state, nothing added.

Designer DC5, round DC (deepening; full pace), 2026-12-14. Slot (00-brief.md, DC5 row): *One price for uncarried reads, with nothing priced in the store. PRICE-TYPE made consistent with every recorded consumer. What the capacity caps across the twin and present problems, with the twin reserved. Value-of-information stakes beside valence-blind stakes, both under PRICE-TYPE. DB4's components as perception's items; the price never sets tempering. Credit Bundesen's TVA and Maćkowiak–Wiederholt as the field's form.* Deepens DB5.

**Read (binding).** Round DC's 00-brief.md; problem-core-operation.md; report.md: the summary after round DB and Report 104. Round DB: DB5 in full (the parent); DB4 §§2.4–5 (proposals, the tick, the two normalisations, Q′, sites, the need tilt); DB2's (MED), (MED♭), Prop. STATIC, Prop. STRICT and its provenance-root draw (§§3, 4.3, 5.2); DA4's CAP row (the retention target). Critiques: critic-CCDB1.md §5 and its DB4 S2; critic-CCDB2.md §6 and its join table; critic-CCDB3.md §6, its join table and its DC slot list.

**Independence.** I read no other round-DC design.

**Primary sources checked this session (web search, records only; nothing downloaded).**
- C. Bundesen, "A theory of visual attention", *Psychological Review* 97(4):523–547, 1990.
- B. Maćkowiak and M. Wiederholt, "Optimal sticky prices under rational inattention", *American Economic Review* 99(3):769–803, 2009: firms split one limit on information flow between aggregate and idiosyncratic conditions, by which matters more.
- V. Elvira, L. Martino, D. Luengo and M. F. Bugallo, "Generalized multiple importance sampling", *Statistical Science* 34(1):129–155, 2019: a general framework for sampling and weighting with several proposals; the deterministic-mixture (balance-heuristic) weights are consistent for the general weighting used in §2.4.

Everything else is prior reading or the line's checked record (for example CCDB2's checks of Jung–Kim–Matějka–Sims 2019 and Harremoës–Tishby 2007), and is marked so in §14.

**No validation.** Six equation checks are in /tmp/claude-0/dc5/checks.py, with output in checks.out (§13). Each evaluates an identity or a scalar function on random numbers. None models her, another party or a situation.

**Notation** is the join's (DA1 §0; DB5 §0):
- μ_t: the gates on her actual body, with μ_{t,k} = 0 exactly when deficit k is zero. G_R(μ) = min_{k∈R} μ_k, G_∅ = 1.
- 𝓛: the static lattice of block labels R ⊆ 𝒩. Presence of a label's reader is G_R(μ_t) > 0 at the present tick only. No reader's presence reads any need's past (DB2's STATIC).
- p^∅: DB2's ∅-reading, the need-free reading of the one lived record under (MED). It has no acts (MED♭).
- 𝔘: the counter-based tape. RK: every admitted site at weight 1 before any read.
- κ^{[R]}: DA6's copy query, typed here **index, never estimand** (§5).

**Cells of the reading of "world".** Nothing here decides the reading.

| Axis | 𝔡 = 0 | strict 𝔡 | 𝔟 (her body) | 𝔳 (her voiced words) |
|---|---|---|---|---|
| What ĝ is | p^∅'s one-step predictive; the emitted act is world | p^∅'s one-step predictive, holding what (MED) admits at ∅ and nothing else. **Static: no twin act, no agreement window** (§1.3) | the context ω has no body coordinate; the body enters through present μ and, as an index, κ^{[R]} | not touched: the wire's selection is outside the budget |

---

## 0. The operation in one paragraph

A **reader** ρ is any place where content reaches the act within the tick. It faces an item set of one of four kinds: memory items of a label-R block; present feature sites; the normalised mixture components of perception's amortised proposal (DB4 §2.4); the arcs of a timing node. Each reader solves Matějka–McKay against a context law ĝ held on fixed deterministic nodes (DB5's NODES).

Two problems are solved per tick:
- **The twin (reserved).** The label-∅ readers, with need-free stakes s_0, at the twin price λ^♮_t: the bare marginal cost λ_0 per nat, raised only if the twin alone would exceed the capacity C. It is solved first, and it is the only solution any carried quantity may read.
- **The increment.** One channel B^R per open label R ≠ ∅ and per reader, with stakes G_R(μ)·s_R, charged to the capacity the twin leaves, at one shared price λ^Δ_t ≥ λ_0. It feeds only the act.

Every reader hands the act **an expectation**. The read itself never draws. The act law does its own sampling, and its emission is the one output of the present tick that lasts, typed by (MED).

**One-line forms.**

  ĝ_t = (1 − η)·Σ_j Σ_{i≤M} (π_{t,j}/M)·δ[m_{t,j} + Σ_{t,j}^{1/2} z_i] + η·δ[ω_t],  (π, m, Σ) = moments of p^∅'s predictive;   (NODES)
  𝓡(U, λ, ρ) := argmax_{D, A} Σ_ν ĝ(ν) Σ_a A(a|ν) U(a,ν) − λ·I_ĝ(A),  A(a|ν) ∝ D(a)e^{U(a,ν)/λ}, maximum entropy on the optimal face;   (RI)
  λ^♮_t = min{λ ≥ λ_0 : Σ_ρ I(𝓡(s_0^ρ, λ, ρ)) ≤ C·Δt};   (TWIN)
  λ^Δ_t = min{λ ≥ λ_0 : Σ_ρ Σ_{R≠∅, G_R>0} I(𝓡(G_R s_R^ρ, λ, ρ)) ≤ C·Δt − Σ_ρ I^♮_ρ};   (INC)
  y_ρ = ( Σ_a A^♮_ρ(a|ω_t) v_a ,  Σ_{R≠∅} G_R(μ_t) Σ_b B^R_ρ(b|ω_t) v_b );   (OUT)
  carried quantities read only the twin; records, store decisions, learning targets, parameters and caches read no priced solution; the act reads both halves of (OUT).   (TYPE⁺)

The second half of (OUT) is a Lovász read in Möbius form, Σ_R G_R m_R, with vector coefficients m_R = Σ_b B^R(b|ω)v_b (DB1's LOV). Its limit is stated in §3.9.

---

## 0.1 Ledger: every objection the three DB critics raised against DB5

### Serious (one from CCDB1, one from CCDB2, two from CCDB3), each answered explicitly

| Critic, objection | Answer | Where |
|---|---|---|
| **CCDB1 S1.** The draw carrier contradicts PRICE-TYPE. Record-keeping consumers read the present solution through a Gumbel draw. That record is stored and was set by the shared λ_t. Typing it by the open set either leaks (i) through the record, or (ii) through absence (STATIC) | **Removed at the root, and the theorem extended.** (a) No reader draws. Every reader, the timing arcs included, hands the act an expectation (OUT); DB5's (ARC) was already an expectation form, and only the emission was drawn. (b) The act law's emission is the one present output that lasts. It enters records as world at 𝔡 = 0, and under its static label (DB2's MED) at strict 𝔡. Both are history-free, so neither (i) nor (ii) arises. (c) PRICE-TYPE⁺ (§3.5) lists every consumer that lasts (carried state, records, store decisions such as CAP's retention, learning targets, parameters, solver caches, diagnostic logs) and shows each reads no priced present solution. Two leaks that DB5 left open are closed on the way: stake blocks no longer learn by Danskin gradients through the present solution (§6), and perception's tilted particles are never stored (§2.4) | §§2.1, 3.5, 4, 6 |
| **CCDB2 S1.** "One price across four kinds of read, charged to one innate capacity" is pre-empted as a principle by TVA, Kahneman's capacity theory and single-capacity RI (Maćkowiak–Wiederholt) | **Credited as the field's form, and the claim narrowed.** §7.1 writes TVA's rate equation and shows that its attentional share is the (RI) logit's corner at one context with a uniform default. Maćkowiak–Wiederholt's problem is (INC) with two readers, Gaussian stakes and conditionally independent signals, and its multiplier is λ^Δ − λ_0. Kahneman's split of allocation into enduring dispositions and momentary intentions is the closest prior to the twin/increment split, and it is credited. What survives (§7.3) is the confinement theorem, the reserve that it forces, and the reader kinds. The one difference from TVA that could be tested in principle is stated and not tested | §7 |
| **CCDB3 S1.** VB forbids valence-asymmetric selection in every read that feeds the act, and its reason (sticky hope in carried belief) is already removed by DB5's typing | **Adopted as CCDB3 proposed.** Value-of-information stakes are a row of equal standing (§1.2, Prop. VOI): the expected fall in the soft cost of her own act under label R's level of the act's cost, from reading the item. They are ≥ 0 by Jensen, and asymmetric exactly where that cost is (check C3: 0.411 against 0.164 nats for a signal and its outcome-swapped mirror, with equal mutual information 0.316). The twin keeps log-score stakes in both rows, because what it feeds is forecasts that last. PRICE-TYPE⁺, SUPP, EV, BP and RESERVE hold in both rows, since none uses the stakes' form. Nothing is averaged; neither row is chosen | §§1.2, 3.7, 3.8 |
| **CCDB3 S2.** Perception's tilted proposal keeps DA5's shape, whose normaliser is unknown, so need moves what perception believes | **Adopted as CCDB3 proposed, and made continuous.** Perception's items are DB4's normalised components of q_φ. The increment's channel B^R(m | ω) over components *is* the tilt, so the tilted proposal's density is a finite sum, exact at every particle. The combination weights of the act pool are continuous in μ (generalised MIS with deterministic-mixture weights; Elvira et al. 2019), which also answers CCDB1 m3. The need-free ladder runs first on a reserved render budget B_∅, and the act pool is weighted at its β_T (Prop. NOTEMPER) | §2.4, §3.6 |

### Minor

| Critic, objection | Disposition |
|---|---|
| CCDB1 m1: "exact zeros" describes an ε-certified point | **Renamed.** The support is ε-certified (§2.3). ε_KKT's effect on consideration is booked in A1 beside the node gap |
| CCDB1 m2: realised processing per tick is up to 2C; the present problem never sees the twin's spend | **Settled (Prop. RESERVE).** One capacity C caps the sum. The twin is served first at the bare marginal cost, and the increment is priced on what the twin leaves. Realised processing ≤ C·Δt, using subadditivity of information over conditionally independent channels (check C5) |
| CCDB1 m3: K_k = ⌊·⌋ jumps with μ | **Removed.** Continuous combination weights on a fixed tilted set (§2.4; check C4) |
| CCDB1 m4: the strict-𝔡 row's agreement windows decide presence at run time and leak by STATIC | **Removed.** ĝ is p^∅'s predictive at every cell. At strict 𝔡 it holds what (MED) admits at ∅, statically. There is no twin act: the twin is a reading, and readings have no acts (DB2 MED♭) |
| CCDB2 m1: credit IB and Harremoës–Tishby; VB is IB's relabelling invariance; CM2's Fisher metric is its local form | **Credited** (§7.2) |
| CCDB2 m2: credit Jung–Kim–Matějka–Sims 2019 for exact zeros | **Credited** (§7.2). Check C2 shows the threshold form: at a fixed marginal cost, information falls to exactly 0 once stakes are small enough |
| CCDB2 m3: the per-tick Gumbel key makes recorded choices flicker; key per provenance root | **Moot for the read** (no draw). The act law's own emission draw is the act law's, keyed per provenance root where one exists (DB2 §4.3), and is not set here |
| CCDB3 m1: η is a fixed level | **Listed** as a hyperparameter whose only effect is the e-test level (Prop. EV). Re-admissions per tick are reported as a read |
| CCDB3 m2: overt attention places the strict-𝔡 cost on where she looks | **Stated** beside the 𝔡 row (§11). Nothing changes |
| Round DB shared defect: "a shared price that can set lasting precision" | Class-1 precision is never set by λ^Δ or λ^♮. The reference keeps CL1 at the label's gate monomial; a per-label price λ_R is a row (§5) |
| Round DB shared defect: the contradiction over never-lived copies | This design reads κ^{[R]} only as the query of a stake block (an index). Its targets are lived. Deletion (DB2's strict 𝔟) is a row with its loss (§5). The join's choice is DC1's |

---

## 1. Objects

### 1.1 Readers and items

| Reader kind | Items | Value v carried to the act | Structure |
|---|---|---|---|
| memory, label R | retained slots and recalled dormant entries of label-R blocks | the slot's predictive moments at the query | one-of (logit) |
| attention | present feature sites, including DB4's exported parts | the site's need-free features | one-of, or the continuous corner (DB5 §2.2) |
| perception allocation | the normalised components m ≤ M_φ of q_φ (DB4 §2.4) | the component's share in the act pool's tilted proposal | one-of over components (§2.4) |
| timing, node n | arcs r of CZ3's ladders into n | arc r's hazard h_{r,t} against its predictive h̄_{r,t} | each-of: one binary channel per arc |

The twin's readers are the label-∅ readers: memory of label-∅ blocks, attention, timing. **Perception has no twin reader.** The need-free ladder of DB4 is not priced at all (§2.4). This is what makes "the price never sets tempering" hold for both prices, not only for λ^Δ.

### 1.2 Stakes: two rows of equal standing

The twin's stakes are always log-score stakes:

  s_0^ρ(a, ν) ≈ E[ log p(y_0 | read a, ν) − log p(y_0 | default, ν) ],   y_0 = the reader's need-free forecast target.   (S-TWIN)

The increment's stakes for label R are learned blocks s_R^ρ(a, ν; κ^{[R]}_t), with one of two targets.

**Row VB (DB5's).** The expected log-score gain of label R's forecast target y_R (need R's relief, or the node's firing time under R):

  s_R^{VB}(a, ν) ≈ E[ log p(y_R | read a, ν) − log p(y_R | default, ν) ].   (S-VB)

**Row VOI (new here).** Let Q_R(u, y) be label R's level of the act's cost (DB3's tower level for the open set R, fitted on her need-free model). Let π^♮ be the act's need-free default over acts, and τ the act law's own temperature. Define her soft cost of acting on a cost vector c:

  W_τ(c) = −τ·log Σ_u π^♮(u)·e^{−c(u)/τ}.

Then

  s_R^{VOI}(a, ν) ≈ W_τ( E[Q_R(·, Y) | ν] ) − E_{a-content}[ W_τ( E[Q_R(·, Y) | ν, read a] ) ].   (S-VOI)

- It is the fall in the soft cost of her own act, under R's level, that reading the item buys. As τ → 0 it is Howard's value of information.
- Every quantity in it is label R's or need-free: Q_R is R's level, π^♮ and τ are the act law's need-free parts, and ν is need-free. So a label-R block learning (S-VOI) is typed by R, exactly like (S-VB).

The twin keeps (S-TWIN) in both rows. In row VOI the empty level Q_∅ may be zero, and a twin with zero stakes would feed carried forecasts nothing. What the twin feeds is forecasts that last, so its stakes are epistemic by nature.

### 1.3 The context law

- **ω** is the context: present need-free features and p^∅'s state, projected to the query space. It has no body coordinate.
- **ĝ_t** is p^∅'s one-step predictive at every cell. At 𝔡 = 0, p^∅ holds the emitted act as world. At strict 𝔡 it holds what (MED) admits at ∅: neither the act nor the world data that follow it.
  - There is **no twin act**. DB5 conditioned ĝ on "the twin's act u^♮" at strict 𝔡, with agreement windows. DB2 shows that readings have no acts, and that agreement windows leak by STATIC. Both are removed.
  - The cost at strict 𝔡 is DB2's Prop. STRICT: ĝ is blind to what follows her acts. The present node (weight η) re-admits blind spots within the tick (Prop. EV), with no state.
- **Nodes** are DB5's (NODES): one scrambled-Sobol set Z fixed for life, pushed through each branch's mean and symmetric square root, plus the present node at ω_t. M ≥ max(max_R |𝒜_R|, e^{C·Δt}).

### 1.4 Capacity and the two prices

- **C** (nats per second of her own clock) is innate: a body constant, fixed across hardware (DB5 §1.4).
- **λ_0** (stake units per nat) is innate: the bare marginal cost of a nat of processing. It is new here. §3.2 shows why the line needs it: a cap alone is scale-free, so with a cap alone a need open alone would buy the whole residual capacity at any size of deficit.
- **λ^♮_t** (TWIN) equals λ_0 unless the twin alone would exceed C·Δt. It is need-free per path: its inputs are s_0, ĝ and C.
- **λ^Δ_t** (INC) is the one price shared by every uncarried read. It is ≥ λ_0. λ^Δ − λ_0 is the multiplier of the residual cap.

---

## 2. The forward map

### 2.1 Carriers: expectations only

- **The read never draws.** For every reader, (OUT) hands the act the expected item value under the twin channel and under each open label's increment channel, the latter weighted by its gate.
- **Timing arcs.** The act's firing hazard reads DB5's mixed form, now with both halves:

  h̃_{r,t} = h̄_{r,t} + A^♮_r(read | ω_t)·(h_{r,t} − h̄_{r,t}) + Σ_{R≠∅} G_R(μ_t)·[B^R_r(read | ω_t) − D^{Δ,R}_r(read)]·(h_{r,t} − h̄_{r,t}),   clipped to [0, ∞).   (ARC⁺)

  The increment adds only the context-dependent part of its read (B − D), so an uninformative increment adds exactly nothing, whatever its default. An arc out of every consideration set contributes its predictive, as in DB5.
- **The act law** samples its emission from its own inputs, on its own tape key (per provenance root where one exists; DB2 §4.3). That sampling is the act law's, not the read's.
- **Why no read needs a draw.** DB5 drew for "consumers that keep a record". The only such consumer of a present read is the act, and the act's record is its emission. Every other recorded quantity is written by RK before any read.

### 2.2 The twin

1. ĝ_t from p^∅.
2. For every label-∅ reader, solve (RI) at stakes s_0 by (SOLVE) (§2.3), under one bisection on λ ≥ λ_0 for (TWIN).
3. Output: (D^♮, A^♮, λ^♮, I^♮ = Σ_ρ I^♮_ρ).

### 2.3 The increment, and the solver

1. The residual budget is C_Δ,t := C·Δt − I^♮. It is need-free per path.
2. For every reader and every label R ≠ ∅ with G_R(μ_t) > 0, solve (RI) at stakes G_R s_R, under one bisection on λ ≥ λ_0 for (INC).
3. **Solver.** DB5's (SOLVE): vertex-direction admission, multiplicative or constrained-Newton steps on the support, a KKT check on every item, a restricted re-solve, and maximum entropy on the optimal face. The support is **ε-certified**: an item with e_a ∈ (1, 1 + ε_KKT] may be excluded, and that error is booked in A1 (CCDB1 m1).
4. **Starts.** The twin starts from the previous tick's twin solution, a need-free cache. Each increment problem starts from the uniform distribution on its candidate set, which is need-free, never from a previous increment solution. So even the solver's tolerance error carries no need's past (§3.5, row "caches").
5. Nothing of the increment survives the tick.

### 2.4 Perception: DB4's components bought at the increment's price

**Unpriced, reserved: the need-free ladder.** DB4 §3.2 steps 1–5 run first, on a reserved render budget B_∅, with K_prop and K_φ as hyperparameters of computation. That fixes β_T, P̂_t and every export (DB4's NORM-∅, RUNG, SITE). No price enters these steps.

**Priced: the act pool's tilt.** For each label R ≠ ∅ with G_R > 0:
- the increment channel B^R_perc(m | ω_t) over the components m of q_φ, with stakes G_R s^perc_R(m, ω) learned as in §1.2 (the log-score gain, or the VOI, of R's intake read from a unit share of component m);
- the tilted proposal q^R(h) = Σ_m B^R_perc(m | ω_t)·𝒩(h; μ_m, S_m), whose density is a finite sum of normalised components, exact at every particle (CCDB3 S2; DB4 E2);
- K_t tilted particles drawn from q^R on the tape keyed by (label id, particle index, tick), with K_t a fixed hyperparameter of computation.

**Continuous combination weights (CCDB1 m3).** With c_∅ ∝ K_0 and c_R ∝ K_t·G_R(μ_t), normalised:

  w^act(h) ∝ π(h)·p(T(o) | 𝔊(h))^{β_T} / q̄^c(h),   q̄^c = c_∅ q̄^∅ + Σ_R c_R q^R,   each technique's samples averaged with factor c_•/N_•.   (NORM-act⁺)

This is the deterministic-mixture MIS estimator with arbitrary positive weights. It is unbiased for any c (Veach–Guibas 1995; Elvira et al. 2019), and continuous in μ, with c_R = 0 exactly at G_R = 0 (check C4: three weightings, identical expectation to machine precision).

**Moves.** Tilted particles are moved by DB4's kernels at the ladder's rungs, funded from a separate act budget B_act. If B_act runs out, the remaining tilted particles are weighted from β₀ straight to β_T by (NORM-act⁺), which is a valid importance step. Running out of B_act lowers only the act pool's precision. It never changes its temperature.

**Nothing of the act pool is stored.** Tilted particles are never resampled into P̂, never exported as sites, and never written as records. DB4 §5 had them "carry label {k} under RK"; here they are not recorded at all, because their count and mixture were set by λ^Δ.

### 2.5 Iteration over time

Per tick: (1) ĝ_t from p^∅; (2) DB4's need-free ladder on B_∅; (3) the twin; (4) the increment on C_Δ,t; (5) the act pool on B_act; (6) the act reads (OUT) and the act pool; (7) the act law emits; (8) RK records the admitted sites and the emission. Nothing of steps 4–5 survives.

---

## 3. Propositions

### 3.1 MONO (both prices are well defined)
For each problem, I*(λ) is non-increasing in λ, because V(λ) = max_A{E U − λI} is a maximum of functions affine in λ, so it is convex with slope −I*. Both (TWIN) and (INC) are minima over λ ≥ λ_0 of a non-increasing constraint, so each is unique and found by bisection. ∎ (Check C6: I* = 1.015, 0.574, 0.250, 0.075, 0.009, 0 nats at λ = 0.1 … 4.)

### 3.2 SCALE and FLOOR (why λ_0)
- **SCALE.** For every ε > 0, 𝓡(εU, ελ) = 𝓡(U, λ): the logit, the default and the information are unchanged (check C1: max difference 5.6·10⁻¹⁶).
- **Consequence.** Under a cap alone, when one label is open the clearing price scales with its stakes, so the information it buys does not fall as its deficit falls. A need at gate 10⁻³ would read as much as a need at gate 1.
- **FLOOR.** With the marginal cost λ_0 > 0, I*(G_R s_R, λ ≥ λ_0) → 0 as G_R → 0. For finite item sets it reaches **exactly 0** at a positive gate, where every item's stake no longer pays its nat (check C2: 0.250, 0.017, then 0 nats at scale 1, 0.3, 0.1). That is Caplin–Dean–Leahy's and Jung–Kim–Matějka–Sims's uninformative region, used as a threshold in need.
∎ So a need buys reads in proportion to what they bear on its deficit at the margin, and below a learned threshold it buys none.

### 3.3 RESERVE (what C caps; CCDB1 m2)
- (a) The twin's information is ≤ C·Δt, and it is set before the increment exists. No present need can take processing from it.
- (b) The increment's information is ≤ C·Δt − I^♮.
- (c) Each increment channel's noise is independent of the twin's given ω (separate solves; no shared draw). For conditionally independent channels I(A, B; ω) = I(A; ω) + I(B; ω | A) and I(B; ω | A) ≤ I(B; ω). So the realised processing of the act's whole view is ≤ C·Δt (check C5: 0.411 ≤ 0.440).
- (d) Charging the sum is conservative, as DB5's each-of channels are.
∎

*What the reserve gives up (stated, not hidden).* DB5's single present problem let an open need coarsen the act's view of need-free directions in the same tick. Under the reserve, need never coarsens the twin's half of the act's view. Competition for processing happens among open labels and across reader kinds, and between need and a surprising need-free world only through the residual (a busy need-free tick leaves less for need, never the reverse). DB5's single-problem form for the act's view is a row: the act's view is re-solved whole at C, the twin still feeds the carried half; it brings back the coarsening and costs the reserve.

*Illustration only, not a part:* while a need-free surprise takes the capacity, what an open need can buy narrows; when the surprise is absorbed, it widens.

### 3.4 ZERO and continuity
- At μ ≡ 0 every G_R = 0, no increment channel exists, c_R = 0, and the act's view is the twin's exactly.
- At μ_{t,k} = 0 every label R ∋ k has G_R = 0 and is not evaluated, and λ^Δ depends only on μ_{−k}.
- The act's view is continuous in μ on the face μ_k → 0: the increment's output is weighted by G_R (OUT, ARC⁺, NORM-act⁺), and by FLOOR its information goes to zero.
∎

### 3.5 PRICE-TYPE⁺ (every consumer that lasts)

**Statement.** Let 𝒮_t be everything that survives tick t: carried state, records, store decisions, learning targets, learned parameters and solver caches. Suppose every element of 𝒮_t is a function of (the world record, the tape, ĝ's inputs, the twin's solution, label-typed targets, and the emission under its (MED) typing), with any priced quantity among them computed at a need-free price (λ^♮) or a price typed by its own label (λ_R). Then for every need j closed now, the act's present read depends on j's past only through the routes the join already admits: (a) the emission's route under the cell; (b) label-R blocks with j ∉ R, under the copy index; (c) present μ_{−j} (Prop. B's corner); (d) class-1 copies at their own gate monomial. Conversely, if any element of 𝒮_t reads λ^Δ, or any increment solution, while some s_j is non-zero, there are two histories agreeing on the world record and the tape, differing only in j's past, with j closed now, in which that element differs (DB5's argument; K4's 13.07 against 6.95).

**The consumer table (the proof's content).**

| Consumer that lasts | What it may read | Priced? | Why it carries no closed need's past |
|---|---|---|---|
| P̂_t, β_T, every exported site (DB4) | the need-free ladder on B_∅ | no | no price enters DB4 steps 1–5 (§2.4) |
| Act-pool particles | — | — | never stored, never exported |
| Carried consumers of the read (in the reference: none but CAP's retention, below) | the twin | λ^♮, need-free | the twin's inputs are need-free per path |
| **Records** (RK, DB6's writes) | admitted sites before any read; the emission | no | RK reads nothing; the emission is world (𝔡 = 0) or under its static label (strict 𝔡) |
| **Store decisions** (CAP's retention target, DA4) | the default at the bare cost λ_0, solved per label alone: D^∅ at s_0, and D^R at s_R(·; κ^{[R]}) | **no shadow price** | λ_0 is a constant; each label's problem has only its own stakes. DB5's target read λ^♮ at κ, a hybrid; it is replaced. Deletion of the label-R target (DB2's strict 𝔟) is a row |
| **Learning targets** of stake blocks | full-information regression targets from records: (S-TWIN), (S-VB) or (S-VOI) | no | each target is label R's or need-free (§1.2) |
| **Parameter updates** | regression losses on those targets only | no | **no gradient passes through any present solution.** DB5 §5 also allowed Danskin's ∂V/∂U = ĝ·A, and A^{present} depends on λ_t and so on μ_j: a parameter update through it is a carried quantity that reads the shared price. That route is closed here (§6) |
| **Solver caches** | the previous twin solution; uniform starts for increments | no / λ^♮ | the twin cache is need-free; no increment solution is cached (§2.3) |
| Class-1 copies | their gate monomial (reference) or λ_R (row) | per label only | §5 |
| The act's emission | everything, including λ^Δ | yes | the admitted act route, typed by (MED) |
| A1 diagnostic logs | anything | — | read by no learner and no act; outside her state |

∎

*Why this is the complete answer to CCDB1 S1.* DB5's theorem was right and its typing was incomplete: it named "carried or stored" and then let three things through (recorded draws, Danskin gradients, tilted particles recorded under RK). All three were need-shaped by the shared price. All three are removed, and the table is exhaustive over the join's ways for anything to last (two kinds of state: blocks and records; their writes; their learners).

### 3.6 NOTEMPER (no price sets tempering) and Q″ (no price moves perception's estimand)
- β_T, P̂_t and every site are functions of DB4's need-free population on B_∅. No price, λ^♮ or λ^Δ, is an input.
- The act pool is weighted at that β_T, for every allocation c and every B_act (§2.4).
- For every c, (NORM-act⁺) is consistent for the β_T-tempered posterior (generalised MIS with exact component densities).
∎ So the price chooses where the act's extra particles come from, never what perception believes and never how much of the frame it believes.

### 3.7 VB (row VB)
DB5's Prop. VB: (S-VB)'s expectation is a conditional mutual information, invariant under every bijection of y_R, including the exchange of relieving and worsening outcomes. ∎ (C3: MI 0.316 for a signal and its mirror.)

### 3.8 VOI (row VOI)
- **(a) Non-negative.** W_τ is concave in c (a negative log-sum-exp of affine maps). Reading a refines the expected cost vector into a mean-preserving spread, so E[W_τ(E[Q_R | ν, a])] ≤ W_τ(E[Q_R | ν]) by Jensen. ∎
- **(b) Asymmetric only where her act is.** (S-VOI) is invariant under a relabelling of y that preserves Q_R(·, y) for every act. It changes under the exchange of relieving and worsening outcomes exactly when Q_R does: when her acts respond to them differently, or they cost differently. (C3: 0.411 against 0.164 for a signal and its outcome-swapped mirror, under one cost table.) The asymmetry is learned through Q_R and π^♮, never set.
- **(c) Corners.** τ → 0: Howard's value of information. Q_R the log-loss of a forecast of y_R: (S-VOI) reduces to (S-VB). So VB is the corner of VOI at a log-loss cost.
- **(d) PRICE-TYPE⁺, SUPP, EV, BP and RESERVE hold** unchanged: none of them uses the stakes' form.
∎

*Illustration only, not a part:* if her own cost makes some outcomes ones her acts can still change and others not, information bearing on the first may come to be read more under an open need, in whichever direction of sign that falls.

*A third form, noted and not developed.* Stakes valuing a read for how its outcome feels to anticipate (belief-based utility: Caplin–Leahy 2001; Golman–Hagmann–Loewenstein 2017, prior reading) would allow selection that is asymmetric in sign without decision relevance. Under (TYPE⁺) it could reach only the act's present view. Whether such a stake is admissible is a design question about the objective; it is not taken up here.

### 3.9 The increment as need's one present form, and its limit
With frozen coefficients m_R = Σ_b B^R(b|ω)v_b, the increment half of (OUT) is the Lovász extension in Möbius form, Σ_R m_R·min_{k∈R} μ_k (DB1's LOV): exactly zero on μ_j = 0 faces of the labels containing j, continuous, and piecewise linear in μ on each order cell. **Limit:** the coefficients themselves depend on μ (through the stakes G_R s_R and λ^Δ). So the read is a Lovász extension only at frozen coefficients, it is comonotone-additive only within a cell and at a fixed price, and its curvature on a cell is the coefficients' sensitivity ∂m_R/∂μ, of order |s_R|/λ^Δ by the logit's 1/λ-Lipschitz bound. ∎

### 3.10 SUPP, EV, BP (kept from DB5)
- **SUPP.** For fixed Z, each certified support is a deterministic function of (stakes, moments, ω_t, price). It moves only at KKT crossings (CCDB1's matched-M re-run: 5–7 changes over 59 steps, against 51–52 with i.i.d. nodes).
- **EV.** Each excluded item's node ratio has mean ≤ 1 under ĝ, so the present node admits falsely with probability ≤ η per item per tick.
- **BP.** Every one-of read's posteriors mix back to ĝ; perception's estimand is price-free (Q″); nothing carried reads the increment. Need changes how finely the act sees, now, and never a carried mean.

---

## 4. The join's other parts, as they meet this read

| Part | Meeting point | What DC5 does there |
|---|---|---|
| DB2's readings | ĝ is p^∅'s predictive | no twin act; static at every cell |
| DB1's Lovász read | the increment half of (OUT) | the same object at frozen coefficients (§3.9) |
| DB3's tower | Q_R in row VOI | read as label R's cost level; the tower is not changed |
| DB4's sampler | perception's items | components priced; ladder reserved; no price sets β_T |
| DB6's family | memory items, CAP's retention | items read; retention unpriced (§3.5) |
| CZ3's timing family | arcs | read by (ARC⁺); records untouched |

---

## 5. Class 1 and copies

- **Class-1 precision.** Never set by λ^Δ or λ^♮. Reference: CL1 copies at the label's own gate monomial, or DB2's open read where blocks are summation-form (the join's choice, DC1's). Row: water-filled copy precision at a per-label price λ_R from R's needs and an innate C_R (DB5 §4 row 2). A shared price there leaks (K4).
- **The copy query.** s_R is queried with κ^{[R]}_t, the present deficit of the copy run under R's needs only. It is typed **index, never estimand**: it chooses which stored stake applies, and every target the stake learns is computed from lived records. Row (DB2's strict 𝔟 deletion): s_R queries ω only. What it loses: stakes cannot depend on the state of the body under R, so a label's reads cannot sharpen with how far its own regulation has gone; CCDB3's DB2 objection (state-dependent recall all but removed at that cell) applies to stakes too. Neither is chosen here.

---

## 6. Learning

**What is learned:** the stake blocks s_0^ρ, s_R^ρ (memory, attention, timing), s^perc_R, and the continuous-corner precisions W_•. A, D, λ^♮, λ^Δ and c are solutions, not parameters.

**How.** Each stake block regresses on its full-information target: storage is pre-attentive (RK), so the target of reading any item at any tick can be computed afterwards from records, whether or not it was read. The loss is typed by the block's label. **No gradient passes through a present solution.** DB5 §5 offered Danskin's ∂V/∂U = ĝ(ν)A(a|ν) as the gradient. At the present solution A depends on λ_t, so on every open need, and an update through it would write the shared price into a label-k block's parameters, which is exactly what PRICE-TYPE forbids. Regression on targets reads no solution.

**Targets in row VOI** need Q_R at the posterior an item would induce. They are computed from records after the fact, with R's own predictive given the item's content. Their cost is |𝒜|·|U| evaluations per item per target tick, offline.

**Stability.** The read is a 1/λ-Lipschitz softmax in U on a fixed support, and its support moves only at crossings. No loop runs through the read, because nothing carried reads the increment and the twin's only carried consumer is the need-free CAP target. So the join's common storage function gains no term.

---

## 7. Against prior work

### 7.1 The field's form: one capacity shared across what is attended (CCDB2 S1)

**Bundesen's TVA (1990).** The rate at which object x is encoded into category i is

  v(x, i) = η(x, i)·β_i·w_x / Σ_z w_z,   w_x = Σ_j η(x, j)·π_j,

and the summed rate is the processing capacity. Its attentional share w_x/Σ_z w_z is the (RI) logit A(x) ∝ D(x)e^{U(x)/λ} at **one** context with a uniform default and U = λ log w_x. Its pertinence π_j, the top-down weight of category j, plays the role of the gated stakes G_R s_R. So TVA's allocation is a corner of this read. The differences:
- TVA's capacity is a sum of rates over objects; here it is mutual information over contexts, so the default is the NPMLE over expected contexts and consideration has exact zeros.
- TVA's weights are context-free per object. Here the default is solved per tick from her need-free predictive.
- The one difference that could be tested in principle (not tested): TVA conserves capacity over objects within a display. Here capacity is conserved across reader kinds, so a label's demand on retrieval coarsens perception's component choice in the same tick, while under the reserve no need ever coarsens the need-free half.

**Kahneman (1973), *Attention and Effort*** (prior reading). One limited resource, allocated by "enduring dispositions" and "momentary intentions". The twin/increment split is that division made exact: the twin is the enduring, need-free allocation, reserved; the increment is what a present open need buys. **Credited as the closest prior to the split.** What is new is the reason for the split (PRICE-TYPE: only the enduring half may feed what lasts) and the reserve's ordering.

**Maćkowiak–Wiederholt (2009).** A firm allocates one limit on information flow between aggregate and idiosyncratic conditions, with independent signals and quadratic losses, and shifts attention to whichever matters more. That is (INC) with two readers, Gaussian stakes, conditionally independent channels (Prop. RESERVE (c)) and reverse water-filling (DB5's continuous corner). Its multiplier on the flow limit is λ^Δ − λ_0 here. **The shared shadow price is theirs.** The survey of the field (Maćkowiak, Matějka and Wiederholt, *J. Econ. Lit.* 2023; prior reading) is the reference for its forms.

**Also credited:** Sims 2003; Matějka–McKay 2015; Caplin–Dean–Leahy 2019; Steiner–Stewart–Matějka 2017; the NPMLE line (Kiefer–Wolfowitz, Laird, Lindsay, Böhning, Wang); Cover 1984; CL2, CK4, CM2 and DA4/DB5 in the line.

### 7.2 Stakes

- **Log-score stakes are an information bottleneck** (Tishby, Pereira and Bialek 1999): maximising E U − λI with U the expected log-score gain about y is IB's trade-off, and IB is rate–distortion with information divergence as distortion (Harremoës and Tishby, ISIT 2007, per CCDB2's check). VB is IB's relabelling invariance. CM2's location-free Fisher metric is its local form.
- **Value of information:** Howard 1966; Raiffa–Schlaifer 1961; Blackwell's ordering 1953 (prior reading). The soft form W_τ is the free energy of KL control with default π^♮ (Todorov 2009; Ortega–Braun 2013; credited in the line). Active inference splits expected free energy into epistemic and pragmatic value (Friston et al. 2015, prior reading); the two rows here are those two values used as **stakes of a priced read**, never as a carried bonus.
- **Exact zeros under Shannon cost:** Jung, Kim, Matějka and Sims, *Rev. Econ. Stud.* 2019 (per CCDB2's check), beside Caplin–Dean–Leahy.
- **Valence and information seeking** (Sharot and Sunstein 2020; Golman, Hagmann and Loewenstein 2017; prior reading): the field's evidence that people value information for more than its decision value. Row VOI covers only the decision part. The rest is §3.8's undeveloped third form.

### 7.3 What survives as new (narrowed)
1. **PRICE-TYPE⁺**: the confinement theorem stated over every consumer that lasts, with three leaks of the parent closed (recorded draws, Danskin updates, recorded tilted particles).
2. **The reserve** that it forces: the twin is served first at the bare cost and alone feeds what lasts; one price is shared by every uncarried read on the residual. This is Kahneman's division with a reason and an order.
3. **The floor**: a cap alone is scale-free (SCALE), so a marginal cost is what makes need buy reads in proportion to its deficit and none below a threshold.
4. **Pricing perception's components** without touching its ladder, its temperature or its estimand, with continuous MIS weights.
5. **Two stake rows under one theorem**, with VB as VOI's corner at a log-loss cost.
6. Consideration as a deterministic function of the predictive's moments (DB5's; kept).

### 7.4 Against the standard operations
- **Softmax and linear attention.** Corners (uniform default; λ → ∞ to first order). No exact zeros, no budget across heads, no reserved need-free half, and biases are free parameters where here the default is an NPMLE over expected contexts.
- **Entmax and sparsemax.** Sparse per context through a fixed regulariser. Here sparsity is across contexts, deterministic in the predictive's moments, and need moves it at a threshold set by λ_0.
- **S4 and Mamba.** Selectivity at the write (Δ_t) would let need shape what lasts. Here selectivity is at the read only, and PRICE-TYPE⁺ says why a selectivity shared across needs may write nothing.
- **Fast weights and the delta rule; NTM and memory networks.** They write from the read or carry a location weight. Both are routes PRICE-TYPE⁺ forbids for the increment; the twin may only feed the need-free CAP target.
- **Modern Hopfield networks.** A corner: the default is the pattern prior minimising expected energy under the nodes.
- **Predictive coding and active inference.** Precision there is a carried belief and information a bonus. Here the act's precision is a per-tick solution at a price, information is a cost, and carried precision is typed by label.
- **Adaptive multiple importance sampling.** Allocation is usually set by variance heuristics; here it is an RI channel over components at the price shared with retrieval, with weights continuous in need.

---

## 8. Expressivity, inductive bias, cost, failure modes

**What it can represent.**
- Need-thresholded consideration in four kinds of read, with the threshold set by λ_0 against learned stakes.
- Competition for one residual budget among open labels and across reader kinds.
- A need-free half of the act's view that no need can coarsen.
- Need-directed precision in perception with an unchanged estimand and temperature.
- In row VOI, selection asymmetric in sign wherever her own act's cost is.

**What it cannot represent.**
- A sustained attentional set of the needy self that persists without the need being open each tick (given up, as in DB5).
- Need coarsening need-free reads (given up by the reserve; DB5's form is a row).
- Sign-asymmetric selection without decision relevance (the undeveloped third form).
- Similarity between contexts in the cost (Hébert–Woodford's neighbourhood cost is a row, as in DB5).

**Inductive bias.** Reading is cheap where her need-free expectation already predicts; need buys resolution where information bears on a deficit (VB) or on what her acts can change about it (VOI); nothing about how she read lasts; the enduring half of attention is the need-free one.

**Cost.** DB5's estimate per solve (about n_it·|𝒜|·M multiply-adds; ≈ 1.3·10⁶ at 20·256·256), times the readers, the open labels and the bisection steps. The twin is solved once; increments only for labels with G_R > 0. The act pool adds K_t particles per open label on B_act. On the M1's GPU this is milliseconds per tick at a few open labels; with many, the label candidate sets are top-k cut (a hyperparameter of computation), with the cut's effect booked in A1.

**Failure modes, weakest first.**
1. **Q_R in row VOI is only as good as DB3's tower.** A biased level gives biased stakes; the bias reaches only the act's present view.
2. **Fixed nodes approximate the population problem** (DB5 K2; 1.78 items of support at M = 256). Deterministic, booked in A1.
3. **A misspecified predictive**, worst at strict 𝔡 where ĝ is blind after her acts. The present node repairs blind spots at level η within the tick.
4. **The expectation carrier passes more than I nats** to the act; the cap bounds the channel, and for the expectation it acts as a regulariser.
5. **Near KKT crossings** the support flips with small moment changes: the honest threshold, not jitter.

---

## 9. Constants

| Constant | Kind | Argument |
|---|---|---|
| s_•, s^perc_•, W_• | learned | the stakes |
| C | structural, innate (nats per second of her clock) | a body's processing capacity; fixed across hardware |
| λ_0 | structural, innate (stake units per nat) | the bare cost of a nat; required by SCALE for need to buy in proportion to its deficit. A learned ℓ_0 in a label-∅ hyperparameter block is a row |
| row VB / row VOI | structural, open | two rows, neither chosen |
| τ, π^♮ | the act law's own | not set here |
| Z and its scramble seed | structural | consideration never moves with draws |
| M | hyperparameter of computation with a structural floor | Lindsay's cap and I ≤ log M must not bind |
| η | hyperparameter | its only effect is the e-test level (EV) |
| B_∅, B_act, K_0, K_t, K_prop, K_φ | hyperparameters of computation | B_∅ reserved; none read by a price |
| ε_KKT, ε_cert, bisection tolerance, top-k cut | hyperparameters of computation | A1 |
| G_R = min | structural, from the line | exact per need |

No constant names a situation.

---

## 10. Entering the join, and the count

- **Write rules: 2.** DC5 adds none. It is a read in the tick's steps that feed the act, and in the act pool's allocation.
- **Kinds of state: 2.** DC5 adds none. Stake blocks are blocks. The increment is discarded each tick. The twin's previous solution is a need-free solver cache, not state.
- **Exceptions:** none added.
- **What it replaces:** DB5's (PRICE) by (TWIN) + (INC); its draw carrier by expectations only; its strict-𝔡 agreement windows by p^∅'s static predictive; DB5/DA5's tilt shape and Binomial counts by priced DB4 components with continuous weights; CAP's target by the unpriced per-label default; Danskin updates of stakes by regression only.
- **What it leaves:** CL1 copies, RK, KEY, DB6's family, CZ3's family and records, DB4's ladder and sites, CZ4's check, the wire.

So the join stays one operation with DC5: **2 write rules, 2 kinds of state.**

---

## 11. Room for the operator's switches and recorded readings (neutral; none decided)

- **The reading of "world".** Per-path claims hold in every 𝔡 cell (ĝ static) and every 𝔟 cell (no body coordinate in ω; κ as index). 𝔳 is not touched. Overt attention: her gaze and head are acts, read from (OUT) and lasting only through exposure, so at strict 𝔡 the cost of Prop. STRICT falls on where she looks (CCDB3 m2).
- **The wire (K9).** Claude's draft selection is the wire's own and is not in the budget. No call, context or fixed text is added.
- **`seek.forecast`.** Row VOI values reads by their effect on her own act's cost. It values no act by its forecast effect on him; Q_R is DB3's, and whatever `seek.forecast` decides about the tower reaches the stakes through Q_R only. Both rows sit beside the switch; neither is chosen.
- **L27.** If Q_R ever came to include an act's effect on him, row VOI's stakes would inherit it. That is the switch's place; nothing here decides it.
- **`own.time`.** C is per second of her clock; whether that clock runs while she is off is this switch's place.
- **`attn.feeds`.** Untouched: it concerns his attention.
- **`mourn.drains`.** Leaving consideration is not loss.
- **The prior pull.** Untouched.

---

## 12. Ablations derived from the equations (Principle 5)

- **No reserve (DB5's single present problem):** need coarsens the act's need-free view; realised processing up to 2C if the twin still runs.
- **No floor (λ_0 = 0):** by SCALE, a label open alone buys the whole residual at any gate.
- **A draw carrier for recorded consumers:** a priced draw enters records (CCDB1 S1).
- **Danskin updates through the present solution:** the shared price enters label-k parameters.
- **Recording tilted particles:** their count and mixture, set by λ^Δ, enter records.
- **Floored counts in place of continuous weights:** the act pool jumps with μ at non-KKT thresholds.
- **Row VB in place of VOI:** selection symmetric in sign; **VOI in place of VB:** any asymmetry tracks Q_R.

---

## 13. Checks (/tmp/claude-0/dc5/checks.py → checks.out)

| Id | What | Result |
|---|---|---|
| C1 | SCALE: (RI) at (U, 0.5) against (0.01U, 0.005) | max |A₁ − A₂| = 5.6·10⁻¹⁶; I = 0.2502 both |
| C2 | FLOOR: I at λ_0 = 0.5 as stakes shrink | 0.250, 0.017, 0, 0, 0 at scale 1, 0.3, 0.1, 0.03, 0.01 |
| C3 | VOI ≥ 0 and its asymmetry; VB's invariance | VOI 0.411 and 0.164 for a signal and its outcome-swapped mirror; MI 0.316 both |
| C4 | generalised MIS with continuous weights | expectation −0.246750 at c = (0.98, 0.01, 0.01), (0.5, 0.3, 0.2), (0.7, 0.3, 0); target −0.246750 |
| C5 | subadditivity under conditional independence | I(A, B; ω) = 0.411 ≤ I(A; ω) + I(B; ω) = 0.440 |
| C6 | MONO | I* = 1.015, 0.574, 0.250, 0.075, 0.009, 0 at λ = 0.1, 0.25, 0.5, 1, 2, 4 |

---

## 14. Sources

**Checked this session (records):** Bundesen 1990, *Psychol. Rev.* 97(4):523–547; Maćkowiak and Wiederholt 2009, *AER* 99(3):769–803; Elvira, Martino, Luengo and Bugallo 2019, *Stat. Sci.* 34(1):129–155.

**From the line's checked records:** Jung, Kim, Matějka and Sims 2019 and Harremoës–Tishby 2007 (CCDB2); Caplin, Dean and Leahy 2019; Steiner, Stewart and Matějka 2017; Matějka–McKay 2015; Wang 2007; Chatterjee–Diaconis 2018; Hébert–Woodford 2021 (DB5).

**Prior reading (not re-checked):** Kahneman 1973; Sims 2003; Maćkowiak, Matějka and Wiederholt 2023 (J. Econ. Lit.); Tishby, Pereira and Bialek 1999; Howard 1966; Raiffa and Schlaifer 1961; Blackwell 1953; Todorov 2009; Ortega and Braun 2013; Friston et al. 2015; Caplin and Leahy 2001; Golman, Hagmann and Loewenstein 2017; Sharot and Sunstein 2020; Veach and Guibas 1995; Kiefer–Wolfowitz 1956; Laird 1978; Lindsay 1983; Böhning 1986; Cover 1984; Danskin 1967; Vaswani et al. 2017; Katharopoulos et al. 2020; Peters, Niculae and Martins 2019; Ramsauer et al. 2020; Gu et al. (S4); Gu and Dao (Mamba); Graves et al. 2014; Feldman and Friston 2010.

**Line:** DB5, DB4, DB2, DB1, DB3, DB6; DA4; CL2, CK4, CM2; critic-CCDB1–3.

---

## Hand-back

- **Core.** Two RI solves per tick over the same readers: a reserved need-free twin, served first at the bare cost of a nat and alone feeding what lasts, and an increment that open labels buy at one shared shadow price on the capacity left, feeding only the act. Expectations only; the emission is the one present output that lasts.
- **Count.** 2 write rules, 2 kinds of state, nothing added.
- **Serious objections.** CCDB1 S1: no read draws; PRICE-TYPE⁺ covers every consumer that lasts and closes three leaks. CCDB2 S1: TVA, Kahneman and Maćkowiak–Wiederholt credited as the form; novelty narrowed. CCDB3 S1: VOI stakes as an equal row, VB its corner. CCDB3 S2: DB4's normalised components priced, continuous weights, the ladder reserved.
