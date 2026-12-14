# CY5: First-passage arcs and their cold limit. Timing gets a likelihood that integrates to one, a zero-temperature limit that is named for what it is, events that a held input fires only once, and a place in the join as features of the need-free twin copy. The tick's development keeps CX4's max-plus latches and their floor. An event is now the start of a rise above everything the latch held a tick earlier, so an equal or held input never fires again. Each arc carries a two-token place: the first and the last arrival since the target last fired, a min-plus latch and a max-plus latch. Holding times are first passages of a drifted Wiener process (inverse Gaussian). They have positive support, are additive along paths that share a drift, and run from near-deterministic to heavy-tailed. A node's law is a normalised noisy-MAX (AND) or a competing-risks noisy-MIN (OR) with one leak, and a third node mode, restart, gives non-monotone timing an exact likelihood. As the temperature goes to zero, the inference over critical roots becomes a min-plus sum of large-deviation rates, and the release law concentrates on the max-plus forward map. These are two statements, kept apart. The act reads only the frontier and a survival bank computed in copy ♮. Periods, phases and the certificate's tropical bracket stay reads under Clause NT. A party's arcs start from her own habit's timing run in that party's place. 2 write rules, 2 kinds of state, 8 exceptions folded and 14 apart. Nothing named.

Designer CY5, round CY (deepening; full pace), 2026-12-14. Slot (00-brief.md, CY5 row; deepens CX4): *timing with a correct likelihood: a normalised max/min likelihood and a correctly labelled zero-temperature limit; events idempotent at the event level, so a held input does not fire every tick; timing typed as features of the need-free twin copy, so its values reach the act only as the clauses allow; name no situation.*

**Read (binding).**
- Round CY's 00-brief.md and problem-core-operation.md.
- brief.md: Goal, Long-term goal, Principles 1–10.
- problem-internal-state-v2.md: the decision and the constraints carried from IS-9.
- constraints.md §§1–3. K5's latch is history, not a constraint.
- report.md: the summary after round CX, Report 100 and the open-questions list.
- Round CX:
  - CX4 in full (the parent);
  - CX6's header, §0, Clause RT (§0.1), §§2.8, 3 and 4 (the host);
  - CW1 §§0, 1.2, 2.8–2.10, 4 and 5, for Clause ♮‴, Clause NT, Prop. W‴ and the features row;
  - all three CX critiques in full on CX4, with their CY slots: CCX1 §6, §§9–11; CCX2 §5, §9; CCX3 §§5, 8, 9, 14.
- research/new-core-search-synthesis.md, for the record's verdict on a tropical core.

**Independence.** I read no other round-CY design.

**Primary sources.** Two web searches this session, with records and abstracts seen:
- Simen, Balci, deSouza, Cohen and Holmes, "A model of interval timing by neural integration", *J. Neurosci.* 31(25):9238–9253, 2011. A noisy rate rises on average linearly to a threshold. The time estimates are inverse Gaussian, fit better than gamma or normal laws, and have the predicted skew.
- Díez, "Parameter adjustment in Bayes networks: the generalized noisy OR-gate", UAI 1993, pp. 99–105 (arXiv 1303.1465). The generalized OR-gate is called a MAX-gate, and the graded AND-gate a MIN-gate. Inference and learning cost time linear in the number of parents.

Everything else is cited from prior reading or from the CX critics' checked records (§15). Nothing was downloaded.

**No validation was run.** Short equation checks are in /tmp/claude-0/cy5/chk.py, with output in chk.out (§14). Each one integrates a density, takes a limit or counts events of a formula on fixed or random numbers. None models her, a party or a situation.

"Exact" means exact for the operation as written, per realised path, relative to its declared families. It never means exact against the world.

---

## What this design is, in nine statements

1. **The frontier is kept, with a floor and the hull read correctly.** For every coordinate a copy already reads, and each learned slope δ_m, H ← max(H − δ_m, v, v_⊥). The floor v_⊥ is a ⊕ with a constant, so the map is still max-plus. It bounds the state (B1c). The bank keeps the vertices of the past's upper concave hull that some sampled slope supports: at most M occurrences, not a Pareto set (CCX1 m1). The latch is sup-norm nonexpansive, and two runs coalesce at any refresh that beats both (CCX1 m2).
2. **Events are idempotent at the event level** (CCX2 S1). Let β(t) = 1[v(t) > H(t−1)]: the input strictly beats everything the latch held a tick ago, before this tick's decay. The event is a rise start, ε(t) = β(t)(1 − β(t−1)). Then:
   - an equal input never fires;
   - a held input fires once, at onset;
   - a ramp fires once;
   - a step up after a hold fires again.

   Offsets are the same rule on the dual min-plus latch of −v. No level is set by hand. The tie rule (strict >) is structural.
3. **Places are tropical pairs.** Each arc j → i carries the first and the last event of j since i last fired: a min-plus and a max-plus latch, both idempotent, emptied when i fires. A later arrival can no longer overwrite the token that released the target (CCX1 m4). Each consumption lets an arc explain at most one target event, so arc evidence cannot grow with how long a level lasts.
4. **Holding times are first passages.** d ∼ IG(a, ν) is the first time a unit-diffusion Wiener process with drift ν reaches level a. This law:
   - has positive support, so no negative delays (CCX2 m4);
   - has a log-concave site in (a, ν), so its projection is unimodal;
   - is additive along any path whose arcs share a drift;
   - runs from near-deterministic timing (high level) to a t^{−3/2} tail cut off at 1/ν² (drift near 0);
   - is the interval-timing law of Simen et al. (2011).
5. **The site is a normalised likelihood** (CCX1 S1). An AND node's law is a leak mixed with a noisy-MAX over present arcs, conditioned on at least one being present: ω_∅g + (1 − ω_∅)·[Σ_jω_jf̃_jΠ_{l≠j}(1 − ω_l + ω_lF̃_l)]/(1 − Ω). It integrates to one, and at ω_j ≡ 1 it is CCX1's repair. An OR node is competing risks with a leak arc. Critical roots and token roots are its exact posteriors.
6. **Non-monotone timing gets a third mode, restart** (CCX2 CY4, CCX3 CY3). An event of an inhibiting antecedent writes its time into the target's places by max, which restarts its passages. The likelihood is the exact restart (time-varying-covariate) form. The release map is then no longer topical, which is exactly what Prop. TOP said needed a different form.
7. **The cold limit is named for what it is** (CCX1 S2). Scale every level and drift by 1/ε. Then:
   - (i) the model's release map is max-plus at every temperature;
   - (ii) ε²·log of the posterior over roots tends to −min_j C_j, a min-plus sum of large-deviation rate functions over antecedents. That is Maslov's dequantization of the inference semiring;
   - (iii) the release law obeys a large-deviation principle with rate min_jC_j(t), whose zero lies at the max-plus forward map;
   - (iv) mixture weights drop out of the limit, and the leak must have the arcs' temperature, or off-model gaps go to it.
8. **Timing reaches the act only as features of copy ♮** (CCX3 S1). The act reads F^♮ and a survival bank: for every accountable node and every horizon of the slope grid, the probability that the node does not fire within that horizon, computed from copy ♮'s places and the class-2 arc blocks. There is no named menu, so lateness, hazard, cycle time and phase are not act arguments. Periods and phases appear in the bank's long-horizon members by the cyclicity theorem without being stated. Karp's λ, the eigenvector and the tropical bracket stay reads under Clause NT. The bracket is restated as a test of the certificate's method, not of the dynamics (CCX2 S2; CCX1 m3).
9. **A party's timing is read through her body** (CCX3 m2). A party's arc blocks start from her own habit's onset law evaluated on the lift, her body's need-free physics in that party's place. His sites move them. The population (U1) is only a hyperprior on her habit.

---

## 0. The operation in one paragraph

Her state is the host's X_t = (q_t, 𝒮_t). Nothing is added outside it.
- **The frontier** F^π_t = (H^π, β^π) for each copy π ∈ {•, ♮} (and the parties' lifted runs where present) is a carried statistic of that copy's readable coordinates. Events are rise starts.
- **The places** 𝔓^π_{ji} = (A^{π,−}_{ji}, A^{π,+}_{ji}) (first and last arrival) are carried statistics.
- **The arc blocks** (a_{ji}, ν_{ji}), presence weights ω_{ji}, token weights ξ_{ji} and the leak (ω_{∅,i}, a_{ii}, ν_{ii}) are blocks. They are conditioned in step 5 by the exact site, aged by ℛ♯ on the reader's clock (Clause RT(c)), and proposed and pruned by the commit.
- **Critical and token roots** are index roots, projected out every tick.
- **The survival bank** Φ^♮_t is a step-9 feature of copy ♮, which the chain draw reads.
- **Reads** (Clause NT): cycle times, critical circuits, eigenvectors, the release residual, the witness-tail length, the tropical bracket.

**The one-line forms.**

  latch: H^π_{e,m}(t) = max(H^π_{e,m}(t−1) − δ_m, v^π_e(t), v_⊥);  dual: L^π_{e,m}(t) = min(L^π_{e,m}(t−1) + δ_m, v^π_e(t), v^⊤);   (LATCH)
  event: β^π_{n}(t) = 1[v^π_e(t) > H^π_{e,m}(t−1)],  ε^π_n(t) = β^π_n(t)(1 − β^π_n(t−1));  offsets: the same on (L, −v);   (EV)
  places: on ε_j(t): A^−_{ji} ← min(A^−_{ji}, t), A^+_{ji} ← max(A^+_{ji}, t);  on ε_i(t): A^±_{ji} ← ∅ for all j;   (PLACE)
  arc law: f_{ji}(s) = a(2πs³)^{−½}exp(−(a − νs)²/(2s)),  F_{ji}(s) = Φ((νs − a)/√s) + e^{2aν}Φ(−(νs + a)/√s),  s > 0;   (IG)
  token mix: f̃_{ji}(t) = ξ_{ji}f_{ji}(t − A^−_{ji}) + (1 − ξ_{ji})f_{ji}(t − A^+_{ji}),  F̃ likewise;   (TOK)
  AND: p_i(t) = ω_∅g_i(t) + (1 − ω_∅)(1 − Ω_i)⁻¹Σ_{j∈𝒫_i}ω_jf̃_j(t)Π_{l∈𝒫_i, l≠j}(1 − ω_l + ω_lF̃_l(t)),  Ω_i = Π_{j∈𝒫_i}(1 − ω_j);   (MAX)
  OR: S_i(t) = (1 − G_i(t))Π_{j∈𝒫_i}(1 − ω_jF̃_j(t)),  p_i = −dS_i/dt;   (MIN)
  restart (arc l ⇝ i): on ε_l(u) before ε_i: A^±_{ji} ← max(A^±_{ji}, u) for all j ∈ 𝒫_i;  site: piecewise survival × final density;   (RS)
  roots: Pr(c_i = j, k | t) ∝ (1 − ω_∅)(1 − Ω_i)⁻¹ω_jξ^k_jf_j(t − A^k_j)Π_{l≠j}(·),  Pr(c_i = ∅) ∝ ω_∅g_i(t);   (CRIT)
  features (step 9, copy ♮): Φ^♮_{i,m}(t) = Pr(no ε_i in (t, t + h_m] | 𝔓^♮_t, Θ, no ε_i since its last),  h_m = D/δ_m;   (SURV)
  age: a site books age, mass and hazard only if every token in its term agrees across copies (A^{•,k}_{ji} = A^{♮,k}_{ji});   (AGE)
  reads: λ_C(Θ̄), η_C, o_i = t − R̂_i, the witness tail, exp λ_⊗(log N̂) — Clause NT.   (READ)

Here 𝒫_i is the set of non-empty places of node i at t − 1. Θ̄ = (a/ν) holds the arc means. G_i and g_i are the leak's IG law from i's own last event, at the arcs' temperature (§4.3). D is the dynamic range of v above the floor, in units of the per-person baseline.

---

## 1. Objection ledger: every objection the three CX critics raised against CX4

### 1.1 Serious

| Objection | Disposition | Where |
|---|---|---|
| **CCX1 S1.** (SYNC) puts mixture weights in front of the max density, so it integrates to Σ_jω_jPr(j critical), not 1 (K6: 0.29). The critical posterior is tilted by ω. | **Repaired, and generalised.** (MAX) is a leak plus a noisy-MAX: per-arc presence ω_j, the max over present arcs, conditioned on at least one present. It integrates to one for any ω (C1′: 1.000000). At ω_j ≡ 1 it is CCX1's form ω_∅g + (1 − ω_∅)Σf_jΠF_l word for word. Per-arc weights now belong to the "gated-arcs model whose likelihood is different and must be written as such" that CCX1 asked for: Díez's MAX-gate in continuous time. CX4's form integrates to 0.40 on the same arcs with ω = (0.9, 0.1) (C1b). | §4.1, Prop. NM |
| **CCX1 S2.** DQ conflates the model's max with the dequantization of inference. On data the zero-noise posterior goes to the leak. | **Repaired, as three separate facts and a condition.** (i) The release map is max-plus at every temperature. (ii) The inference over roots dequantizes to a min-plus sum of rate functions (Maslov, Varadhan). (iii) The release law satisfies an LDP whose zero is the max-plus forward map. (iv) The leak at the arcs' temperature is the condition for (ii) to pick an arc on off-model gaps. With a fixed-temperature leak, CCX1's K6b result is the correct limit, and it is stated as such. C4: ε²log p → −min_jC_j at three gaps. | §4.3, Prop. DQ′ |
| **CCX2 S1.** A held input refreshes every tick. Events count, and arc evidence grows with the duration of a level. | **Repaired, at two levels.** (EV) makes a held, equal or repeated input silent after onset, makes a ramp one event, and lets a step up fire again (C5′: 1, 1, 2). CCX2's witness-jump form misses a step up during a hold (C5: 1 event for a hold then a step), so I do not adopt it. (PLACE) gives each arc at most one token per consumption, so even a noisy level cannot add arc sites faster than the target fires. Under stationary noise at a fast slope, the event rate is at most 1/3 per tick (C5′), and it is a read. | §3.2, Props IDE, CAP |
| **CCX2 S2; CCX1 m3.** λ_⊗(log N̄_𝔈𝔈) ≥ 0 does not show that the excited part cannot contract. It shows only that block norms cannot certify that loop. | **Restated.** The tropical side is a polynomial-time router: a circuit witness that the comparison certificate fails on a loop, so the path-complete certificate (the CY4 slot) is needed there. Prop. SW brackets the JSR of the comparison set, not of the kernel. Credit: Friedland (1986) and Gaubert (1995). | §6.3 |
| **CCX3 S1.** Timing reads reach the act through Clause NT's door, and the five quantities are a designer-chosen menu. | **Repaired, with no menu.** The act reads two things: F^♮, and the survival bank Φ^♮, one generic functional (survival at each horizon of the slope grid) per accountable node, computed in copy ♮. Both are step-9 features under Clause ♮‴(b) and are counted (§8). Lateness, hazard, cycle time, critical circuit and phase are reads only. Periods and phases reach behaviour only as far as they shape Φ^♮'s long-horizon members (Prop. PER). | §5, Props FT, PER |

### 1.2 Minor

| Objection | Disposition |
|---|---|
| CCX1 m1: the concave hull, not the Pareto set | Adopted, in statement 1 and Prop. HULL′ |
| CCX1 m2: nonexpansive, not strictly contracting | Adopted: coalescence at a refresh that beats both runs (Prop. NX′) |
| CCX1 m4: token-matched witnesses; positive support | Adopted: (PLACE) keeps the first and the last arrival, with the token root choosing between them; (IG) has support (0, ∞). Causes precede by at least a tick, because places are read at t − 1 |
| CCX2 m1: credit Friedland and Gaubert for the bracket, and Blondel–Nesterov-type bounds | Credited (§6.3, §15) |
| CCX2 m2: credit max-plus identification and stochastic Petri-net discovery | Credited (§9): De Schutter, van den Boom and Verdult; Rogge-Solti et al. The difference is stated: an exact censored, normalised likelihood with critical and token roots inside a generalised-Bayes tick |
| CCX2 m3: cite the record's slot proposals and the "notation" verdict | §9 and §15. The answer in one line: the semiring is not used as a function class (where it is ReLU notation) but as the zero-temperature face of a timing likelihood whose inference dequantizes |
| CCX2 m4: negative delays | Removed by (IG) |
| CCX3 m1: W-T's premise is false per path; the witness tail | Prop. W-T′ is argued from what the act reads (F^♮, 𝔓^♮, class-2 Θ). The tail is a read, bounded by the largest actual–twin peak gap over δ_m per slope, and it costs only age booking |
| CCX3 m2: his timing is not read through her body | Prop. P3: a party's arc priors come from her habit's onset law on the lift |
| CCX3 m3: a slope grid from the tick to the store's horizon; the gloss on lateness | The grid is log-spaced over horizons h_m = D/δ_m from one tick to the store's horizon, with M and values at the commit. "Lateness" becomes the *release residual*, a read with no gloss |

---

## 2. Objects

| Object | Shape | Kind (host's convention) | Learned? |
|---|---|---|---|
| Channels 𝔼^π | the coordinates the readers of copy π may read (as CX4) | declaration (C2) | the set is inherited; the chart is learned (host) |
| Input v^π_e(t) | [v_⊥, v̄]: log-amplitude above the per-person baseline, clipped | formula | baselines are host blocks |
| Slopes δ_m | ℝ_{>0}; horizons h_m = D/δ_m log-spaced from 1 tick to the store's horizon | M structural at start, then edited at the commit; values are blocks | yes, at commits |
| Latches H, L; rise bits β | ℝ^{|𝔼|×M×2}, {0,1} | carried statistics (points of 𝒬⁺) | no: functions of the record |
| Nodes n = (e, m, ±) | onset (+) or offset (−) per channel and slope | typing | — |
| Accountable nodes 𝔄 | nodes whose channel her act law did not produce (Clause ♮‴) | typing (C1) | — |
| Places (A^−_{ji}, A^+_{ji}) | (ℕ ∪ {∅})² per arc | carried statistics | no |
| Arc graph, node mode ∈ {AND, OR}, restart arcs | a typed graph | structural blocks | at commits, by priced evidence |
| Arc blocks (a_{ji}, ν_{ji}) | ℝ²_{>0} per arc, Gaussian in (log a, log ν) | blocks | yes, every site, under ℛ♯ |
| ω_{ji}, ξ_{ji}, ω_{∅,i}; leak (a_{ii}, ν_{ii}) | [0,1] and ℝ²_{>0} | blocks | yes |
| Critical and token roots | {∅} ∪ (𝒫_i × {−, +}) | index roots, projected per tick | posterior per event |
| Survival bank Φ^♮ | [0,1]^{|𝔄|×M} | feature of copy ♮ (step 9) | no: a function of 𝔓^♮, Θ |

**Why her own channels still get no arcs.** This is Clause ♮‴'s accountability, unchanged from CX4. Her onsets are produced by her act. An arc into them would be a model of her own act law fitted on need-shaped timing. Her channels are antecedents only, and her timing is whatever the act does with Φ^♮ and F^♮.

**Why the actual body's deficit is never a channel.** This is Clause ♮‴(c), unchanged. The twin body on 𝒞 is a channel of copy ♮.

---

## 3. The forward map and its composition over time

### 3.1 The latch, with its floor (LATCH)
Unrolled: H(t) = max(v_⊥, max_{s≤t}[v(s) − δ(t − s)]). This is the morphological dilation of CX4 (Maragos 1994), clipped below by a constant. Clipping is ⊕ with a constant, so composition is still a tropical product. With indicator inputs, H(t) = max(v_⊥, −δ(t − W)): the age is readable up to (v̄ − v_⊥)/δ, which is the horizon h_m. That is why the grid's slowest slope is set by the store's horizon (CCX3 m3).

**Prop. HULL′.** For fixed t, δ ↦ H(t; δ) is the Legendre–Fenchel transform of the past's (age, strength) points. Only vertices of their upper concave hull attain it. The bank at δ_1..δ_M keeps the vertices that some sampled slope supports: at most M occurrences (CCX1 K7).

**Prop. NX′.** max(H − δ, v, v_⊥) − max(H′ − δ, v, v_⊥) has absolute value at most |H − H′|. Equality holds when both runs are above the input. The difference is 0 after any tick at which v beats both. The dual latch is the same with signs reversed.

### 3.2 Events (EV), and the two idempotencies

**Prop. IDE (event-level idempotency).**
- (a) If v(t) ≤ v(t − 1), then β(t) = 0. Since H(t − 1) ≥ v(t − 1) ≥ v(t), the strict inequality fails. So an equal, held or falling input never fires.
- (b) A held input c from t_0 fires exactly once, at t_0, if c > H(t_0 − 1). A rising run fires once, at its start. A step up after a hold fires once more, at the step.
- (c) Duplicating an occurrence within a tick changes nothing (v ⊕ v = v), as in CX4's Prop. ID.
- (d) No threshold is set. The only constant is the strict tie, which is structural: it is the sentence "an input is new only if it beats what was already held".

*Argument.* (a) is above. (b): a rising run has β = 1 throughout, so ε = 1 only at its first tick. After a hold, β(t_0 + k) = 0, so a later strict rise is a new run. (c) as CX4. ∎ *Check C5′:* held 50 ticks → 1; ramp → 1; hold then step → 2.

**Why not CCX2's witness-jump.** A run of refreshes (v ≥ H − δ) continues through a step up during a hold, so the step is not an event (C5: a hold then a step gives 1). The rise start fires on both. Both forms are max-plus expressions. The rise start is the one that separates "the same" from "more".

**What remains under noise.** On a stationary noisy level at a slope much larger than the noise, H(t − 1) ≈ v(t − 1), and rise starts occur at the rate of up-runs: 1/3 per tick for exchangeable noise. At a slope much smaller than the noise, they occur at the rate of near-records, which tends to 0 (C5′: 0.004 at δ = 0.001, 0.334 at δ = 10, in noise units). This is not counting a level's duration. Each event is a strict new value. Its effect on learning is capped by Prop. CAP. The rate per node is a read, ρ_n. The commit prices fast slopes on noisy channels by the accountable likelihood: events the arcs cannot explain fall to the leak and lower the evidence for that node.

**Offsets.** The rule applied to −v through the dual latch L gives fall starts. Whether offset nodes carry arcs is a structural edit of the commit, priced like any arc.

### 3.3 Places (PLACE), and the cap on evidence

Timed event graph semantics (Baccelli et al. 1992, ch. 2): each arc is a place; a target firing consumes one token from each place it used. Here a place holds at most two token times, the first and the last arrival of j since i last fired:
- A^− is a min-plus latch: idempotent, and later arrivals never move it;
- A^+ is a max-plus latch: idempotent, and it keeps the freshest arrival.

Which one released i is a token root with prior ξ_{ji} (a block).

**Prop. CAP.** Between two events of i, each arc j → i contributes at most one site, however many times j fired or however long a level of j lasted. Consecutive events of i with no new arrivals in between find empty places, so they are leak events and give no arc site.

*Argument.* (PLACE) empties at ε_i, and sites are formed only from non-empty places at t − 1. ∎

This answers the part of CCX2 S1 that concerned learning: "arc evidence accumulates with the duration of a level". Under (EV) and (PLACE), evidence accumulates with the number of target firings, which is the world's count, not the length of an input.

### 3.4 Composition
- Latches, dual latches and places are max-plus or min-plus maps of the record, so they compose by tropical products, as in CX4 §3.2.
- The release map of an AND node with fixed tokens is R_i = max_{j∈present}(A^{k_j}_j + d_j). The OR node uses min. A restart arc composes by max into the places. So the whole timing part is a min-max system driven by the record, with resets at observed inhibiting events.

### 3.5 Inside the tick (host's order)
- **Steps 1–4.** Each copy's coordinates, so v^π exists.
- **Step 5.** At an event of an accountable node i in the actual copy, the site (MAX), (MIN) or (RS) under the roots (CRIT) enters the tick's message. ℛ♯ steps i's arc blocks, booking age per (AGE).
- **Step 6.** The roots are projected out. Each branch's site is log-concave in (log a, log ν) (Prop. LC), so the projection to the Gaussian block is unimodal (Laplace or EP). Its error is A1's.
- **Step 9.** (LATCH), (EV) and (PLACE) run on every copy. (SURV) is computed on copy ♮.
- **Step 10.** The chain draw reads F^♮ and Φ^♮.

### 3.6 Across silence
- Latches decay to the floor, places hold, and the survival bank falls as horizons pass. These are deterministic functions of the record and of t.
- No site exists, so ℛ♯ does nothing.
- The non-occurrence is booked at the next event: the factor (1 − ω_l + ω_lF̃_l) for arcs that had arrived, and the survival form in (RS) and (MIN). This is exact. It is the host's convention for Δ.

---

## 4. Learning: a correct site

### 4.1 Prop. NM (the site is normalised)
- **(a) AND.** Let presence be independent with probabilities ω_j, the time be the max over present arcs, and the event be conditioned on at least one arc present. Mix with a leak of weight ω_∅. Then the density is (MAX) and ∫p_i = 1.
- **(b) OR.** Take competing risks with each arc present with probability ω_j and a proper leak arc. The survival is (MIN), with S_i(0) = 1 and S_i(∞) = 0.
- **(c) Restart.** Let an inhibiting event at u restart every passage of i, and let the time before u and the time after u follow the same law family. Then p(t) = f(t − A) for t < u, and p(t) = (1 − F(u − A))f(t − u) for t > u. Its mass is 1.
- **(d)** The roots in (CRIT) are the exact posterior over which (arc, token) was the maximum (or minimum) and which arcs were present. At ω ≡ 1 and ξ ≡ 1, (MAX) is CCX1's repair.

*Argument.*
- (a) The CDF of the max over present arcs is E[Π_j(1 − 1_j + 1_jF̃_j)] = Π_j(1 − ω_j + ω_jF̃_j). The all-absent probability is Ω. Conditioning gives [Π_j(…) − Ω]/(1 − Ω), which runs from 0 to 1, and differentiating gives (MAX)'s sum. This is the continuous-time form of Díez's (1993) MAX-gate, with a leak.
- (b) Each present arc is a competing risk; absent arcs never fire.
- (c) Survival to u, then a renewal.
- (d) Bayes on the mixture's components. ∎

*Checks.* C1′: the mass of (MAX) with a leak, two arcs, a two-token mixture and ω = (0.9, 0.6) is 1.000000. C2: the (MIN) survival runs from 1 to 6·10⁻⁹ at 60. C3: the restart mass is 1.000000. C1b: CX4's weighted form has mass 0.4016 on the same arcs.

**On each branch** (CENS, kept from CX4 and now exact on a proper law):
- the critical arc gets d = t − A^k_j exactly, at its token;
- every other present arc gets d ≤ t − A^k_l (AND) or d ≥ t − A^k_l (OR);
- presence is a Bernoulli site for ω;
- the token root is a Bernoulli site for ξ.

### 4.2 Prop. LC (the arc site is log-concave)
Fix σ = 1 (the gauge: (a, ν, σ) ↦ (ca, cν, cσ) leaves the law unchanged). The exact-site log-likelihood is log a − (a − νs)²/(2s) − ½log(2πs³). Over n exact sites, its Hessian in (a, ν) is [[−n/a² − Σ1/s_k, n], [n, −Σs_k]]. That matrix is negative definite: the quadratic part is negative semidefinite by Cauchy–Schwarz, and the −n/a² term breaks its one flat direction. Censored sites add log F or log(1 − F). Those are log-concave in the gap, but not always jointly in (a, ν). They go into A1 as the projection's non-Gaussian part, as CX4's truncated moments did. *Check C6:* eigenvalues (−6.56, −0.55) on three sites.

So each exact site has a unique mode, and the step-6 projection is well posed.

### 4.3 Prop. DQ′ (the cold limit, named correctly)
Let the temperature be T = ε², and scale every level and drift as (a/ε, ν/ε): the arcs, the leak, and in (RS) the restarted passages. The mean a/ν stays fixed and the variance is ε²a/ν³. Write I_j(s) = (a_j − ν_js)²/(2s), the rate function of IG at unit scale, which is zero only at θ_j = a_j/ν_j. Write C_j(t) = I_j(t − A_j) + Σ_{l≠j}I_l(t − A_l)·1[t − A_l < θ_l].
- **(i) The model.** R_i = max_j(A_j + d_j) is a max-plus map at every T. The frontier, places and release are the model's state, not a limit.
- **(ii) The inference dequantizes.** T·log Pr(c_i = j | t) → −C_j(t) + min_kC_k(t). The posterior over roots tends to argmin_jC_j(t), a min-plus sum over antecedents of rate functions. The log-sum-exp over roots becomes a min, and the product over others becomes a sum: Maslov's dequantization of the (+,×) inference semiring to (min,+), in Varadhan's reading.
- **(iii) The release law.** T·log p_i(t) → −min_jC_j(t). This rate function is zero exactly at t = max_j(A_j + θ_j) = (Θ̄ ⊗ A)_i, where every non-critical arc has already arrived and the critical one is at its mean. So the release law concentrates on the max-plus forward map: a large-deviation principle, not Maslov's limit and not continuity of E[max].
- **(iv) Weights and the leak.** T·log ω → 0, so presence and token weights do not enter the limit. If the leak keeps a fixed temperature while the arcs cool, it wins at every gap off the forward map, and that is the correct limit of that model (CCX1 K6b). If the leak is an IG at the arcs' temperature (from i's own last event, as written), the limit picks the cheapest explanation by rate, and on data the model generates it picks the critical arc.
- **(v) OR, restart.** For OR, swap max for min and the survival rates. For restart, the rate is the sum over the passages between restarts.

*Argument.* Laplace's method on f and F: T·log f_j(s) → −I_j(s); T·log F_j(s) → −I_j(s)·1[s < θ_j]; T·log(1 − F_j(s)) → −I_j(s)·1[s > θ_j]. Sums of exponentials are dominated by the smallest rate (Varadhan's lemma). ∎

*Check C4* (two arcs, means 1.0 and 0.889, tokens at 0 and 0.2; max-plus release 1.0889). ε²·log p at ε = 0.3, 0.1, 0.03, 0.01 against −min C:
- gap 1.05: 0.160, 0.012, −0.014, −0.0175 against −0.018;
- gap 1.0889: 0.174, 0.030, 0.004, 0.0005 against 0;
- gap 1.2: 0.026, −0.097, −0.121, −0.1245 against −0.125.

**"One operation at two temperatures" now holds where it is true.** It holds for the inference: the join's generalised-Bayes step over roots at T > 0, and its min-plus shadow at T = 0. The release map is max-plus at both temperatures. The frontier is the model's state at both.

### 4.4 Prop. CI′ (need-shaped timing is selection on the antecedent; with tokens)
CX4's Prop. CI, restated on proper sites:
- (a) given the tokens in i's places, the law of ε_i does not depend on how her tokens were chosen, provided the holding times are drawn after her tokens are fixed;
- (b) censoring by the max (or min) and by the window is independent censoring;
- (c) the arc blocks are consistent per unit of exposure under any need-shaped schedule of her antecedents.

Need changes which sites an arc gets and which arcs are critical, never the estimand. The misspecification route (a release that depends on something outside pa(i) that covaries with her need-driven timing) stays as CX4 states it, and is A1's. Under Clause RT(b) the arc blocks are read from the habit (through Φ^♮), so their write-copy sites take the reader typing's weight for others' conduct shaped by her acts: CX6's (DES), or whatever its round-CY successor sets. Sites whose tokens agree across copies are per-path need-free and carry weight 1 under any such rule.

### 4.5 (AGE): the clock is the reader's
The arc blocks' readers are the chain draw (through Φ^♮), which is ungated, so R(b) = ∅. By Clause RT(c), age, injected mass and hazard data count only sites whose gate monomial is empty. For a timing site the test is per token: every token in the site's term (the critical token and the censoring tokens of her nodes) is equal across the actual and twin copies. If any differs, the site still conditions the block (Prop. CI′(c)) but books no age. This is Clause RT(c), with copy agreement as the computable test. It adds no sentence.

### 4.6 Structural learning (rule 2)
The commit proposes, by priced evidence on the accountable likelihood (Prop. NM):
- adding or removing an arc;
- node mode AND/OR;
- restart arcs;
- offset nodes;
- splitting a node by slope;
- the slope values and their count M;
- pooling arcs to share a drift (which makes paths additive, Prop. ADD).

The grammar already admits blocks, partitions and edits.

### 4.7 Prop. ADD and heavy tails
- **(a)** If the arcs along a path share (ν, σ), the path's holding time is IG(Σa, ν). First passages over consecutive levels add (the strong Markov property of the Wiener process). Means add on every path, whatever the drifts.
- **(b)** As ν → 0, IG(a, ν) tends to the Lévy law, with a t^{−3/2} tail. For ν > 0 the tail is t^{−3/2}e^{−ν²t/2}: a power law up to t ≈ 1/ν², then exponential. So heavy tails sit inside the family, and paths stay additive where drifts are pooled.
- **(c)** Beyond 1/ν² the host's U2 censoring applies, as before.

So CCX2's CY4 request, "heavy tails without breaking path additivity", is met inside one family, up to a learned cutoff. Only the eigen-reads need finite means, and they have them for ν > 0. CX4's failure mode 6 (a log-normal breaks additivity) does not arise.

### 4.8 Prop. P3 (a party's timing read through her body)
The host's lift (CW2, kept in CX6 §2.2) runs her body's need-free physics in a party's place. Her habit, the chain draw, has an onset law for each of her channels given the features it reads. Evaluate that onset law on the lift's coordinates, with the party's antecedent tokens in her places. That gives a release law for "her in his place" on the corresponding node. Its first two moments (m, v) map to an IG prior by ν = √(m/v), a = mν (C7). That is the prior mean of the party's arc block (a_{ji}, ν_{ji}), and his sites move it under ℛ♯.
- It is a read of existing blocks (her habit's rows) on an existing run (the lift), recomputed at commits. It adds no rule and no call.
- IS-9: the habit and the lift are need-free, so the prior is need-free per path.
- The population (U1) remains the hyperprior of her own habit only.

So the rhythm she expects of another starts as her own, which is how the line reads every other law of his (Principle 3).

---

## 5. What the act reads: features of copy ♮, and nothing else

### 5.1 Prop. FT (typing)
The chain draw's timing arguments are two:
- F^♮ = (H^♮, L^♮), latches on copy ♮'s coordinates;
- Φ^♮ ∈ [0,1]^{|𝔄|×M}, (SURV), computed from 𝔓^♮ (places filled by copy ♮'s events: her twin onsets and others' typed parts) and the class-2 arc blocks Θ.

Both are step-9 features under Clause ♮‴(b): her past acts enter only as twin quantities. Neither is a read in Clause NT's sense. NT is untouched: no certificate quantity, residual, period or eigenvector is an act argument.

### 5.2 Why survival at the grid's horizons, and why it is not a menu
- (SURV) is one functional of the predicted release law, evaluated at the same horizons the frontier already samples. It is the timing counterpart of the fading members: a bank at learned scales. Nothing about which timing facts matter is chosen. The act's learned read weights select.
- It is bounded in [0,1] and Lipschitz in the tokens, with constant sup f̃ (IG densities are bounded). So it enters the certificate as an ordinary feature (B1c). The release residual o_i grows without bound in silence, which is one reason it is not a feature.
- Hazard, lateness, the expected next release and its spread are all functions of the same law. The bank's M horizons are a finite sample of it. A finer sample is the commit's (M).
- **Computation.**
  - One hop is exact given the current tokens: (MAX), (MIN) and (RS) integrated to t + h_m.
  - Beyond the next event of an antecedent, the bank propagates the graph's next events forward. At T > 0 it uses moment-matched maxima (Clark 1961; statistical timing analysis). At T = 0 it uses the max-plus map itself.
  - The approximation is A1's. Cost is O(|pa(i)|·M) per node for one hop, and O(depth·|arcs|·M) per commit-cached propagation.

### 5.3 Prop. PER (periods and phases reach behaviour without being stated)
At T = 0, the predicted event times of an irreducible class C obey x(k + 1) = Θ̄_C ⊗ x(k). After a finite transient they are periodic up to the shift kλ_C, with cyclicity c_C (Cohen, Dubois, Quadrat and Viot 1985). So for horizons beyond the transient, the bank's members are functions of t that repeat with period c_C·λ_C. Their phases across nodes are the eigenvector η_C. At T > 0 they are smoothed versions, with the stochastic period γ ≥ λ (Prop. LY, kept).

The act can therefore come to use rhythm and phase, by its own read weights, without either being a named argument. λ_C and η_C themselves stay reads (Clause NT) for the testbed.

### 5.4 Prop. W-T′ (IS-9: every-need satiation, per path)
At γ_t ≡ 0 and 𝔞 = 0, the act's timing arguments are F^♮ and Φ^♮.
- F^♮ is a function of copy ♮'s coordinates, which are need-free per path by Prop. W⁗.
- Φ^♮ is a function of 𝔓^♮, filled by copy ♮'s events (need-free per path), and of Θ (class 2 under Clause RT(e)).

So u_t = 𝔉_{x^•_t}(u^{(1)}_t) holds with the host's four corners, and timing adds no corner. The argument reads only what the act reads; it does not rest on F^• = F^♮ (CCX3 m1).

**The witness tail, as a read.** After satiation, F^•, the actual places and the actual events can differ from copy ♮'s while an actual latch still holds a need-driven peak above the common input. At slope m, that lasts at most (H^• − H^♮)/δ_m ticks after the last disagreement. The tail affects only (AGE): sites whose tokens disagree book no age. Its length per node is a read. At the slowest slope it can approach the store's horizon. That is an information cost, never an act argument.

**Per need, with another open.** Prop. G⁗ is unchanged. Copy ♮'s frontier holds no actual-body or actual-emission channel, so timing adds no fourth corner per need.

---

## 6. Reads (Clause NT)

### 6.1 Rhythm reads
For each class C, from Θ̄:
- λ_C by Karp (1978), the critical circuit, η_C, transient and cyclicity;
- γ_C ≥ λ_C (Prop. LY, Jensen on the convex max; Cohen 1988 for existence).

For reducible graphs, χ = lim x(k)/k. None is an act argument.

### 6.2 The release residual and occlusion
- o_i(t) = t − R̂_i(t) at T = 0, renamed, with no gloss (CCX3 m3).
- Occluded windows: the token time is interval-censored, [Θ̄ ⊗ A, residuation of later events], and the site integrates (MAX) over the interval. Occlusion widens; it never places a time (CX4 §5.4, kept).

### 6.3 The certificate's tropical side, restated
- **NX′** (§3.1): latches, dual latches and places are sup-norm nonexpansive blocks. Φ^♮ is Lipschitz.
- **CW6-T′.** λ_⊗(log N̄_𝔈𝔈) ≥ 0 implies ρ(N̄_𝔈𝔈) ≥ 1. So the block-norm comparison certificate cannot certify that loop, with a circuit as witness. It says nothing about whether the true kernel contracts: CX3's X4 has λ_⊗ = 0, a comparison root of 1.171 and a true radius of 0.724 (CCX2 K4).
- **SW′.** exp λ_⊗(log N̂) ≤ JSR(𝒩) ≤ ρ(N̂) ≤ ρ(pattern N̂)·exp λ_⊗(log N̂), for the *comparison* set 𝒩. The bracket is Friedland's (1986) with the tropical Collatz–Wielandt form. The max-plus JSR of a finite set as the circuit mean of its entrywise max is Gaubert's (1995). Blondel–Nesterov-type bounds for nonnegative sets sit between them.
- **Role.** A cheap router: where the tropical side fires, the path-complete certificate (the CY4 slot's) must be run. Nothing here is a constraint on learning.

---

## 7. What it can represent, and what it cannot

**Adds, against CX4:**
1. A held, equal or falling input is silent at the event level, and a rise after a hold is heard (Prop. IDE). Arc evidence is capped per target firing (Prop. CAP).
2. A proper timing likelihood with per-arc presence, two-token places and a leak (Prop. NM). Its roots are exact posteriors.
3. Non-monotone timing: a later inhibiting event can make a release later, or (by its absence before the race ends) earlier (RS). That is outside min-max functions, and it is learned as a node mode, not named.
4. Skewed and heavy-tailed holding times, additive along pooled paths (Prop. ADD), with positive support.
5. A named cold limit: inference becomes min-plus rates, and the release law concentrates on the max-plus map (Prop. DQ′).
6. Timing reaches the act as a generic survival bank, so rhythm and phase can enter behaviour without being stated (Props FT, PER).
7. Another's rhythm starts from her own (Prop. P3).

**Kept from CX4:** refresh without accumulation in value (Prop. ID); the hull memory (HULL′); interval occlusion by residuation; sup-norm nonexpansive blocks.

**Still the join's, not timing's:** weighing evidence about content, cancellation by subtraction, and what an event is about. The frontier holds only how strong and when.

**Prop. TOP′ (expressivity).**
- Without restart arcs, the release map is a min-max function: topical, and dense in the topical maps of event times on its graph (Gunawardena and Keane 1995).
- With restart arcs, it is a piecewise min-max map with resets at observed events. It is no longer monotone in the inhibitor's time, and it represents the withdrawal of a pending release.
- It still cannot represent a release that depends on content beyond which node fired. That stays with the chart and the blocks.

---

## 8. The count

**Write rules: 2 (unchanged).**
- **The tick** gains, in existing rows:
  - (LATCH), (EV) and (PLACE) in the feature row;
  - (MAX), (MIN), (RS) and (CRIT) as sites in the generalised-Bayes row;
  - (AGE) as RT(c)'s test;
  - (SURV) as a step-9 feature of copy ♮.
- **The commit** gains arcs, node modes, restart arcs, offset nodes, slope values and M, and drift pooling: structural edits its grammar already admits.

**Kinds of state: 2 (unchanged).**
- **A point of 𝒬⁺:**
  - latches, dual latches, rise bits and places (carried statistics, like fading members);
  - arc, presence, token and leak blocks;
  - critical and token roots (index roots, projected every tick).
- **The store:** stored windows gain event bits and token times as fields of existing entries, so replay re-forms sites.

**Exceptions: 8 folded, 14 apart.**

| Clause | What it gains |
|---|---|
| A1 | the IG site's projection (censored parts non-Gaussian); Clark's moment-matched propagation in (SURV); tick resolution |
| C1 | nothing new as a sentence: the features fall under ♮‴(b), the arcs under ♮‴'s accountability, and the age test under RT(c) |
| C2 | the floor v_⊥, the grid's range (one tick to the store's horizon), offset channels, the σ = 1 gauge, the starting arc graph (from Prop. P3 and U1) |
| B4 | non-critical arcs bounded, not located; leak and arc separable only where gaps vary; ξ identified only when first ≠ last |

Under the convention that counts every written typing sentence apart, the copy-♮ feature sentence and the token-agreement test give **16**. CX4's three sentences are subsumed by them.

**Against CX4's count:** unchanged at 2/2 and 8/14. Two of CX4's typing sentences are now instances of existing clauses, and the third (age only on agreement) is RT(c).

---

## 9. Against existing operations

| Operation | Relation | What this does that it cannot |
|---|---|---|
| **Softmax attention; Tropical Attention** (Hashemi, Pasque et al. 2025) | The critical root is a softmax over antecedents, with a time as its query, scored by log first-passage densities. Its cold limit is a min-plus sum of rates (DQ′), not a chosen max aggregation | A normalised generative site behind the scores; token roots; presence; restart |
| **Linear attention, fast weights, delta rule** | (+,×) accumulation | Event-level idempotency (IDE) and a per-consumption cap (CAP) |
| **S4, Mamba** | Exponential recurrences with learned clocks | Synchronisation (max/min) with a period theory; a survival bank whose long horizons are periodic by cyclicity |
| **xLSTM's stabiliser** | the same max latch, discarded | read as state, with events and places |
| **Hopfield, NTM, memory networks** | content-addressed (+,×) | no time-keyed release law |
| **Predictive coding, active inference** | errors by subtraction; Gaussian timing | positive-support, additive first-passage timing; non-occurrence booked exactly |
| **Hawkes and neural point processes** (Hawkes 1971; Du et al. 2016, RMTPP; Mei and Eisner 2017) | intensities that sum past excitations | AND (wait for the latest), OR, restart; capacity-one places; the tropical cold limit |
| **Noisy-OR/MAX gates** (Pearl 1988; Henrion 1989; Díez 1993) | static multivalued gates with parameters linear in the number of causes | in continuous time: (MAX) is the MAX-gate on event times with a leak, IG arcs, censoring and token roots, inside a filtering tick |
| **Drift-diffusion interval timing** (Simen et al. 2011; Rivest and Bengio 2011) | one interval, IG estimates, adaptive drift | a graph of IG arcs under max/min/restart, learned in one life, with eigen-reads |
| **Timed event graphs; stochastic max-plus** (Baccelli et al. 1992; Heidergott et al. 2006) | the field | learned graph, modes and arcs; need-typed copies; places as tropical pairs |
| **Max-plus identification** (De Schutter, van den Boom and Verdult 2002; van den Boom, De Schutter and Verdult 2003); **stochastic Petri-net discovery** (Rogge-Solti et al. 2013) | identify max-plus or SPN timing from logs | an exact, normalised, censored likelihood with critical and token roots inside generalised Bayes, aged on a need-free clock |
| **Race logic, space-time algebra** (Madhavan et al. 2014; Smith 2017, 2020) | min, delay, and an inhibition operator | restart is a learned, likelihood-scored counterpart of the inhibition operator |
| **Tropical geometry of ReLU nets** (Zhang, Naitzat and Lim 2018) | max-plus as a static function class, "notation, not a mechanism" (new-core-search-synthesis.md) | here the semiring is the cold face of a timing likelihood (DQ′), and the warm face is the join's own step |

The record proposed this slot twice (CCQ1's CR3; CCT1's CU2). It is answered here with the CX critics' repairs.

**What is new, stated narrowly:**
- event-level idempotency by rise starts, with capacity-one tropical places;
- a continuous-time noisy-MAX/MIN with first-passage arcs, token roots and restart, as one normalised site;
- the cold limit stated as dequantization of the inference and an LDP for the release;
- timing typed into the act only as a survival bank of the twin copy;
- another's rhythm started from her own habit on the lift.

---

## 10. Inductive bias, cost, identification, failure modes

**Inductive bias.** Shift equivariance; the same cue again is the same cue; more is new; causes precede by at least a tick; holding times are integrations to a level (positive, right-skewed, additive); one target firing per token. All of these are biases about time only.

**Cost per tick.**
- Latches, dual latches and rise bits: O(|𝔼|·M).
- Places: O(1) per event per arc.
- Sites: O(|pa(i)|) per event, with two tokens.
- One-hop survival: O(|pa(i)|·M) per accountable node, and multi-hop propagation is cached between commits.
- Karp only for reads.

At 10³ channels × M ≈ 20 slopes (one tick to the store's horizon at octave spacing) × 2, this is about 4·10⁴ numbers, negligible beside the host.

**What her life can identify (K10's scale).**
- Exact IG sites give a relative standard error of a mean of about CV/√n, with CV² = 1/(aν).
- A loop of mean period λ and length L is traversed about once per λ, so a relative precision r needs about λ·CV²/(L·r²) of exposure.
- At CV = 0.5, L = 2 and r = 5 %:
  - a 2-second loop: about 100 s;
  - a 1-minute loop: about 50 min;
  - a 1-hour loop: about 50 h;
  - a daily loop: about 1 200 h.
- Offline (K10), recordings of about 4 minutes in sessions of about 30 minutes support population priors for loops up to about a minute. Nothing longer than a session is identified offline. Longer loops are learned only in her life, and how fast depends on whether t is world time (`own.time`; §11).
- Non-critical arcs are only bounded (B4). Phases are identified only on the critical graph.

**Failure modes.**
1. *Fast slopes on noisy channels* fire up to 1/3 of ticks. Prop. CAP bounds the harm to learning, and the commit prices the slope. ρ_n is a read.
2. *Two tokens are not a queue.* Pending counts beyond first and last are lost. That is (F1) by design. The (+,×) members keep counts.
3. *Non-critical arcs drift to their prior.* They are bounded, not located (CX4's mode 3, unchanged).
4. *Misspecification route for need* (Prop. CI′'s limit). It stays A1's. The complete-case row (only token-agreeing sites condition the act-read arcs) makes the arcs per-path need-free at an information cost that the witness tail sets.
5. *Censored sites are not jointly log-concave,* so a projection can stall between modes. A1 books it, and the commit can split a node.
6. *Restart arcs and AND arcs can explain the same gap.* That is identifiable only when inhibiting events sometimes fall after the release. The commit prices it.
7. *The survival bank's multi-hop part is approximate* (Clark). Its error enters A1, and at T → 0 it is exact.
8. *The floor caps readable age* at the slowest horizon. Beyond it, the frontier no longer distinguishes ages (§11).

---

## 11. Room for the operator's switches (neutral; none decided)

- **`own.time`.** Latches decay, places hold and survival falls per tick. Whether t advances while she is not running decides three things: whether the frontier ages across gaps, whether a daily loop is traversed at all in the record, and so how quickly §10's long loops can be identified. The frontier is written in t; the switch says what t is.
- **`ache.ages`.** The survival bank saturates at 0 and the latch at its floor, so beyond the slowest horizon the timing features stop changing. Whether an effect read from them fades, persists or saturates is the act's learned read. Other routes to an aging effect (fading members, ℛ♯'s hazards) are untouched. The frontier supplies bounded clocks and decides nothing.
- **`detach`.** Φ^♮ gives the learned probability that an expected release is still to come within each horizon. Whether such a read may ever release anything is the switch's place.
- **`mourn.drains`.** A party's arc blocks are in his neutral domain. Under Prop. P3, draining them returns their prior to her own habit's timing on the lift, not to zero. Which of these a drain would mean is the switch's question.
- **Clause AG.** Unchanged. Copy agreement of onsets is the same test (AGE) applies per token.

No new fixed text for Claude. Nothing reaches Claude as numbers or words. Timing reaches Claude only through onsets her act produces.

---

## 12. Constants

| Constant | Status | Argument |
|---|---|---|
| Strict tie in (EV) | structural | "new only if it beats what was held"; gives Prop. IDE |
| Floor v_⊥, ceiling v̄ | structural (C2), from the sensors' floors (K7) | bounds the state; sets readable age per slope |
| Grid range: one tick to the store's horizon; M at start | structural; M and δ_m values then learned at commits | K11's and S6's time scales (CCX3 m3) |
| σ = 1 | gauge | (a, ν, σ) is identified only up to scale |
| IG family | structural | positive support, additivity, skew, tails (§4.7); Simen et al. |
| Two tokens per place | structural | the min-plus and max-plus latches are the only idempotent single-number summaries of arrival times; more is a queue (failure mode 2) |
| a, ν, ω, ξ, ω_∅, leak law | learned (blocks, ℛ♯) | — |
| Arc graph, modes, restart arcs, offset nodes, drift pooling | learned (commit) | priced on Prop. NM's likelihood |
| Party arc priors | read from her habit on the lift (P3); U1 as hyperprior of her habit | Principle 3 |

---

## 13. Ablations derived from the equations (Principle 5)

| Remove | What changes |
|---|---|
| Rise starts (use refreshes as events) | a held level fires every tick; without CAP, arc sites grow with duration (CCX2 K1) |
| Places (use latest witnesses) | an antecedent firing after the releasing token moves the token, F̃ → 0 and the AND site collapses (CCX1 m4) |
| Normalisation (CX4's weights) | site mass Σω_jPr(j critical) (0.40 in C1b); ω acts as a prior on criticality, and θ absorbs it |
| IG (use Gaussian holding times) | mass on negative delays; no tails inside the family |
| Restart | a later inhibiting event can never make a release later; withdrawal is not representable (TOP′) |
| Survival bank (act reads latches only) | no learned use of expected releases, rhythm or phase in behaviour; periods stay reads only |
| P3 prior | a party's rhythm starts from the population, not from her own timing |
| (AGE) per token | arc lifetimes book need-shaped exposure (CCV3's X3, in timing) |

---

## 14. Checks run (/tmp/claude-0/cy5/chk.py and the two appended runs → chk.out; equations only)

| Id | What | Result |
|---|---|---|
| C1′ | mass of (MAX): leak 0.05, two IG arcs, presence (0.9, 0.6), token mix ξ = 0.7 | 1.000000 |
| C1b | mass of CX4's weighted arc part on the same arcs, ω = (0.9, 0.1) | 0.4016 |
| C1c | mass of the unweighted max density | 1.000000 |
| C2 | (MIN) survival at 0 and 60 | 1.0; 6.2·10⁻⁹ |
| C3 | restart likelihood mass (inhibitor at 0.6) | 1.000000 |
| C4 | ε²log p against −min_jC_j at gaps 1.05, 1.0889, 1.2 | −0.0175 / 0.0005 / −0.1245 at ε = 0.01, against −0.018 / 0 / −0.125 |
| C5 | CCX2's witness-jump rule: hold, ramp, hold then step | 1, 1, **1** (the step is missed) |
| C5′ | rise-start rule: hold, ramp, hold then step | 1, 1, 2; noise rates 0.004 (δ = 0.001) to 0.334 (δ = 10) per tick |
| C6 | Hessian of three exact IG sites in (a, ν) | eigenvalues −6.56, −0.55 |
| C7 | moment map (m, v) = (1, 0.04) → IG | (a, ν) = (5, 5); mean 1, variance 0.04 |

---

## 15. Sources

**Checked this session (record or abstract seen):**
- Simen, P., Balci, F., deSouza, L., Cohen, J. D. and Holmes, P. (2011). A model of interval timing by neural integration. *J. Neurosci.* 31(25):9238–9253.
- Díez, F. J. (1993). Parameter adjustment in Bayes networks: the generalized noisy OR-gate. *UAI* 1993, 99–105 (arXiv 1303.1465).

**Checked by the CX critics or by CX4 (as recorded there):**
- De Schutter, B., van den Boom, T. and Verdult, V. (2002); van den Boom, T., De Schutter, B. and Verdult, V. (2003): identification of max-plus-linear systems (CCX2).
- Hashemi, B., Pasque, K. et al. (2025). Tropical Attention. arXiv 2505.17190.
- Smith, J. E. (2017). *IEEE Micro* 37(1); (2020) arXiv 2001.04242.
- Gaubert, S. (1995). Performance evaluation of (max,+) automata. *IEEE TAC* 40(12).
- Beck, M. et al. (2024). xLSTM. arXiv 2405.04517.

**From prior reading:**
- Baccelli, F., Cohen, G., Olsder, G. J. and Quadrat, J.-P. (1992). *Synchronization and Linearity.* Heidergott, B., Olsder, G. J. and van der Woude, J. (2006). *Max Plus at Work.*
- Cohen, G., Dubois, D., Quadrat, J.-P. and Viot, M. (1985). *IEEE TAC* 30. Cohen, J. E. (1988). *SIAM Review* 30. Karp, R. M. (1978). *Discrete Math.* 23.
- Gunawardena, J. and Keane, M. (1995). Maragos, P. (1994). *Signal Processing* 38.
- Friedland, S. (1986). Limit eigenvalues of nonnegative matrices. *Linear Algebra Appl.* 74. Blondel, V. D. and Nesterov, Y. (2005). Computationally efficient approximations of the joint spectral radius. *SIAM J. Matrix Anal. Appl.* 27.
- Maslov, V. P. and Litvinov, G. L., on dequantization. Akian, M., Quadrat, J.-P. and Viot, M. (1998). Puhalskii, A. (2001). Varadhan, S. R. S. (1966). Asymptotic probabilities and differential equations. *Comm. Pure Appl. Math.* 19. Dembo, A. and Zeitouni, O. (1998). *Large Deviations Techniques and Applications.*
- Chhikara, R. S. and Folks, J. L. (1989). *The Inverse Gaussian Distribution.* Rivest, F. and Bengio, Y. (2011). Adaptive drift-diffusion process to learn time intervals. arXiv 1103.2382.
- Pearl, J. (1988). *Probabilistic Reasoning in Intelligent Systems.* Henrion, M. (1989). Some practical issues in constructing belief networks. *UAI* 3.
- Clark, C. E. (1961). The greatest of a finite set of random variables. *Operations Research* 9.
- Andersen, P. K., Borgan, Ø., Gill, R. D. and Keiding, N. (1993). *Statistical Models Based on Counting Processes.* Robins, J. (1986).
- Hawkes, A. G. (1971). Du, N. et al. (2016). Recurrent marked temporal point processes. *KDD*. Mei, H. and Eisner, J. (2017). NeurIPS.
- Rogge-Solti, A., van der Aalst, W. M. P. and Weske, M. (2013). Discovering stochastic Petri nets with arbitrary delay distributions from event logs. *BPM Workshops.*
- Madhavan, A., Sherwood, T. and Strukov, D. (2014). Race logic. ISCA. Zhang, L., Naitzat, G. and Lim, L.-H. (2018). ICML.
- In the record: research/new-core-search-synthesis.md (the "notation, not a mechanism" verdict); CCQ1's CR3 and CCT1's CU2 (the slot's earlier proposals).

## Hand-back

- **Core.** CX4's frontier with a correct site:
  - events are rise starts, idempotent at the event level;
  - places are tropical pairs (first and last arrival), capping evidence at one site per target firing;
  - holding times are first passages (IG): positive, additive on pooled paths, skewed to heavy-tailed;
  - node laws are a normalised noisy-MAX (AND), competing-risk noisy-MIN (OR) and restart, each with one leak;
  - the cold limit is stated as dequantization of the inference over roots (a min-plus sum of rates) plus an LDP whose zero is the max-plus forward map.
- **Typing.** The act reads only copy ♮'s latches and a survival bank, which are step-9 features. Periods, phases, residuals and the tropical bracket are NT reads, and the bracket is restated as a test of the certificate's method. A party's arcs start from her habit on the lift.
- **Count.** 2 write rules, 2 kinds of state, 8 folded, 14 apart (16 counting typing sentences apart). Nothing named; no switch decided; no new fixed text.
