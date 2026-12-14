# CZ3: One race of hidden ladders. Every timing law in the join is one counting process. Each arc is a hidden birth–death ladder, armed by its antecedent's event and run inside the join's race. A node fires at a min-max of its arcs' absorptions, with each arc's role drawn per cycle from a learned simplex: required, sufficient, restarting or ignored. The node's intensity is the filtered hazard of that latent release on the arrival path that actually happened. So the site is normalised as parents arrive, absent arcs get evidence, and the likelihood is Jacod's product. Roles carry tropical costs, so at zero temperature the release law concentrates on one learned min-max function at any presence. CO5's occupancy race (since CP1) is the one-rung corner, CO5's latency stages are the pure-birth corner, and CY5's inverse-Gaussian arcs are the continuum limit. Her own flips are this race tilted by the h-transform. The act reads one drawn copy of the places: a token her need shaped is visible only by a response keyed to that need's gate, so she can expect what follows her actual emission while the need that shaped it is open, and need is exactly zero once it closes. 2 write rules, 2 kinds of state, 8 exceptions folded and 14 apart. Nothing named.

Designer CZ3, round CZ (deepening; full pace), 2026-12-14. Slot (00-brief.md, CZ3 row; deepens CY5): *timing as a counting process; a site normalised as parents arrive, and a cold limit that holds at any presence; timing she can use to anticipate a reply to what she actually emitted, within the clauses that keep need out of her own laws; one timing family with the join's race (since CP1); credit CT-NOR and NetRate; name no situation.*

**Read (binding).**
- Round CZ's 00-brief.md; problem-core-operation.md; brief.md (Goal, Long-term goal, Principles 1–10).
- problem-internal-state-v2.md (the decision and the constraints carried from IS-9); constraints.md §§1–3 with the 2026-12-01 annotations (IS-9; K13).
- report.md: the summary after round CY, Report 101, the open-questions list.
- Round CY: CY5 in full (the parent); CY1 §§0, 0.1, 2.5, 2.8 (the host's clauses, its timing and its wire); CY2's header, statements and §§0–1 (RK); critic-CCY1.md §§0, 1.3, 5, 7–9; critic-CCY2.md §§1, 6, 9; critic-CCY3.md §§1, 6, 8, 12–14.
- Round CP: CP1 §§0, 2.9–2.10, 5.7, 5.9 (the race, (σ-link), the h-transform act, his rates through hers).

**Independence.** I read no other round-CZ design.

**Primary sources.** Two web searches this session; records or abstracts were seen and nothing was downloaded:
- Gunawardana, Meek and Xu, "A model for temporal dependencies in event streams", NeurIPS 2011 (piecewise-constant conditional intensity models, PCIM).
- Bhattacharjya, Subramanian and Gao, "Proximal graphical event models", NeurIPS 2018 (PGEM: a node's intensity depends on whether each parent fired within a per-edge window).

CT-NOR (Simma et al. 2008), NetRate (Gomez-Rodriguez, Balduzzi and Schölkopf 2011) and the SPN execution policies (Ajmone Marsan et al. 1989) are cited as CCY2 checked them. Everything else is prior reading (§16).

**No validation was run.** Six equation checks are in /tmp/claude-0/cz3/chk.py, with output in chk.out (§15). Each integrates a formula, takes a limit, or evaluates a Hessian on fixed numbers. None models her, a party or a situation.

**Words.** "Per path" means equality on every realisation, in CY2's counterfactual sense: hold the world record and her tape fixed, and rewrite a need's past. "In law" means equality of distributions. "Exact" means exact for the operation as written, relative to its declared families, never against the world.

---

## What this design is, in nine statements

1. **One counting process for every node** (CCY1 S1). A node's events form a counting process N_i. Its ℱ-intensity is the hazard of a latent release time T_i, filtered on the history: λ_i(t) = −∂_t log S_i(t), where S_i(t) = Pr(T_i > t | the arrivals so far). The likelihood of a life is Jacod's product over nodes: Π λ_i(t_e)·exp(−∫λ_i). The site is no longer a density written for a fixed parent set. It is the density, on the realised arrival path, of one latent time. It is continuous at every arrival and has mass one (Prop. PN; G1: 1.000000; CCY1's example, 1.5648 under CY5's site, is 1.000000 here, G2).
2. **Arcs are hidden ladders** (CCY2 S1). An arc j → i is a birth–death chain of K_j rungs. It is off until its antecedent j fires, then climbs, and it is done when it absorbs. At K = 1 it is one exponential stage: CO5's CTBN rate. With no death rate it is an Erlang chain: CO5's latency stages. As the mesh shrinks it converges to a drifted Wiener first passage, CY5's inverse Gaussian (G5: CDF error 0.0086, 0.0014, 0.0004 at mesh 0.25, 0.1, 0.05). Rates may be modulated by the reader copy's coordinates through CP1's (σ-link). So the race's state dependence and the arcs' event dependence are one parametrisation.
3. **Node laws are one family: roles on a simplex** (CCY3 m1). Per cycle (between two events of i), each arc j draws a role r_j ∈ {req, suf, rst, ign} with learned probabilities π_j. The release is T_i = min(max_{req} done_j, min_{suf} done_j), with every unfinished ladder returned to its first rung at an event of a `rst` arc. AND (all `req`) and OR (all `suf`) are corners of one simplex, and so is restart. The survival is a closed product formula, linear in the number of arcs (ROLE). The commit no longer chooses a node mode. It chooses only which arcs exist.
4. **Places are two ladder vectors.** Each arc's place holds the ladder's occupancy law under two re-arm policies: p^−, which ignores re-arrivals of j (CY5's first token), and p^+, which re-arms the unfinished mass at each re-arrival (CY5's last token). A learned weight ξ_j mixes them. In the continuum member these reduce to CY5's (A^−, A^+) and one running log-product. Each cycle empties them, so Prop. CAP holds: one site per arc per target firing.
5. **Absence gets evidence.** An arc that is off at i's event enters the site with factor 1 − π_j^{req}. So a required arc that did not arrive cannot have produced the event, and ω's old blind spot (CCY1 S1, second gap) closes.
6. **Presence survives the cold limit** (CCY1 S2). Roles are a softmax of learned costs, π_j = softmax(−c_j/T), at the arcs' temperature T. As T → 0, T·log p_i(t) → −min over role assignments of [cost + the min-max rate]. The release law concentrates on the min-max forward map of the cheapest assignment (Prop. DQ″). So the limit holds at every presence, and the presence weights become the min-max function's structure instead of dropping out (G3: −0.0562 against −0.05625, and −0.00995 against −0.0100).
7. **Her flips are the same race, tilted.** On her own nodes the intensity is her habit's ladders on the drawn places, and the act is CP1's restricted h-transform applied to that intensity: β_i = λ^hab_i·e^{−ΔV_i}. A party's arc blocks start from her own, run in his place by the lift (CP1's θ_c = θ_self + Δ̄ + Δ_c, and CY5's P3), so these too are one statement.
8. **She can use what follows her actual emission** (CCY3 S1). The act reads a drawn place set 𝔓^⋄. A place whose actual tokens differ from the twin's carries the strict label L of the needs that shaped them (LW^S). It shows its actual content iff a tape uniform keyed to the place is at most Π_{k∈L}μ_k. Otherwise it shows the twin's content (VIS). In law this is CCY3's labelled piece. Per path it is RK's form: need may decide which tokens the act sees, never how it counts them. At μ_k = 0 every k-labelled place is the twin's, so need k has exactly zero effect, per path, with no witness tail.
9. **Her laws stay need-free.** Arc blocks, roles and the habit learn only from RK's one record per block. Which arc sites are in that record depends on whether her emitted onsets count as world, which is a recorded reading, and both cells are stated. The commit prices every structural timing edit only on the records of the blocks it changes (CCY3 m2, §8.2). The drawn places are features. They never enter a site and are never stored.

---

## 0. The operation in one paragraph

Her state is the host's X_t = (q_t, 𝒮_t): one point of the carried family 𝒬⁺ and the store. Two rules change it, the tick and the commit. Nothing is added outside them.
- **Kept from CY5:** the frontier (LATCH), the rise-start events (EV), the floor, the slope grid, and the hull and nonexpansiveness facts.
- **What changes is the timing site and its readers:**
  - every node's events are a counting process whose intensity is the filtered hazard of a min-max of hidden ladders, with roles;
  - the join's race and CY5's arcs are that one process at different settings;
  - her flips are its h-transform;
  - the act reads a drawn place set;
  - every block learns from RK's record.

**The one-line forms.** Lines marked ← differ from CY5.

  latch, event: (LATCH), (EV) as CY5: H ← max(H − δ_m, v, v_⊥);  ε = β(1 − β_{−1}),  β = 1[v > H(t − 1)];
← ladder: ℓ_j ∈ {off, 0, …, K_j − 1, done};  on ε_j: off → k_0;  rates b_j = 1/(2h²) + ν̃_j/(2h), d_j = (1/(2h²) − ν̃_j/(2h))₊,  h = a_j/(K_j − k_0),  ν̃_j(t) = ν_j·ς_j(x^π_t);   (LAD)
← link: ς_j(x) = ς^lo + (ς^hi − ς^lo)·σ(w_jᵀφ(x)),  w_j = 0 at birth;   (σ-link, CP1's)
← place: p^±_j(t) = the law of ℓ_j given j's arrivals this cycle;  p^− ignores re-arrivals;  on a re-arrival p^+ ← p^+[done]·δ_done + (1 − p^+[done])·δ_{k_0};  F̃_j = ξ_jp^−_j[done] + (1 − ξ_j)p^+_j[done];   (PLC)
← roles: π_j = (π^{req}_j, π^{suf}_j, π^{rst}_j, π^{ign}_j) = softmax(−c_j/T),  c^{ign}_j ≡ 0 (gauge);   (RL)
← node survival: S^arc_i = Π_j(1 − π^{suf}_jF̃_j) − Π_j(ῑ_j + π^{suf}_j(1 − F̃_j) + π^{req}_jF̃_j) + Π_j(ῑ_j + π^{suf}_j(1 − F̃_j)),  ῑ_j := π^{rst}_j + π^{ign}_j;   (ROLE)
← restart: S^arc_i = Σ_r w_r S^{arc,(r)}_i, where r indexes the last effective `rst` event of the cycle, w ← (1 − π^{rst}_l)w on an event of l, and a new component of weight π^{rst}_l has every unfinished ladder at k_0;   (RS′)
← intensity: S_i = S^arc_i·S^leak_i,  λ_i(t) = −∂_t log S_i(t);  on ε_i all ladders → off;   (INT)
← likelihood: log L = Σ_i[Σ_{ε_i} log λ_i − ∫λ_i];  site of one cycle = −∂_tS_i at the event, or S_i at the censoring time;   (JAC)
← roots: the exact posterior over (role vector, critical arc, re-arm policy) given the event;   (CRIT′)
← her flips: β_i(t) = λ^{hab}_i(t; 𝔓^⋄)·e^{−ΔV_i(t)},  V by CP1's (HJB), with other parties' nodes at λ_i(·; 𝔓^⋄);   (ACT-T)
← drawn places: L_{ji} = the strict label of the actual tokens in place (j, i) that differ from copy ♮'s;  r_{ji} = 1[𝔘(seed, id(j, i, cycle)) ≤ Π_{k∈L_{ji}}μ_{k,t}];  𝔓^⋄_{ji} = 𝔓^•_{ji} if r_{ji} = 1, else 𝔓^♮_{ji};   (VIS)
← features (step 9): F^⋄ and Φ^⋄_{i,m} = S_i(t + h_m)/S_i(t) on 𝔓^⋄;   (SURV′)
← record: every timing block takes the sites of RK (CY2): r^b_s = 1[T(s) ⊆ R(b)]·1[U_s ≤ G_s(μ^{⟨R(b)⟩})] at weight 1;  T(s) = the labels of her tokens in s under the strict cell, ∅ under the world cell;   (RK-T)
← commit: an edit of block b is priced only on 𝓡_b, or on the new readers' record for an edit that changes R(b).   (CMT)

Here x^π are the coordinates of copy π (⋄ for the act, • for the actual sites). G_s is empty for timing sites, so (RK-T) reduces to the taint test. The leak S^leak_i is a ladder armed at i's own last event, and its role is fixed at `suf`.

---

## 1. Objection ledger: every objection the three CY critics raised against CY5

### 1.1 Serious

| Objection | Disposition | Where |
|---|---|---|
| **CCY1 S1.** (MAX)/(MIN) are normalised for a fixed parent set, but 𝒫_i grows with t. Mass 1 + F_1(1). An arc whose place is empty gives ω no absence evidence. | **Repaired at the root.** The site is the filtered survival of one latent min-max release on the realised arrival path (INT). An arc that is off has F̃_j = 0 inside the same product. So S_i is continuous at arrivals, the compensator telescopes to −log S_i, and every cycle's site has mass one (Prop. PN). G2 reproduces CCY1's 1.564779 for CY5's site and gives 1.000000 for the path form. G1 gives 1.000000 with growing parents, a re-arrival, mixed roles and a leak. The second gap closes too: an off arc contributes 1 − π^{req}_j at an event (Prop. AB). | §4.1–4.2 |
| **CCY1 S2.** DQ′(iii) holds only at ω ≡ 1. With fixed presence below 1, the rate vanishes at every arc's own arrival. | **Repaired by CCY1's second option, generalised to roles.** Roles are softmax(−c_j/T) at the arcs' temperature. The limit is −min over role assignments of [Σc + C_r(t)], whose zero set is the min-max forward map of the cheapest assignment. G3 at CCY1's own point (t = 1.0, the earlier arc's mean): with an absence cost of 1, T·log p → −0.0562 against the predicted −0.05625. With an absence cost of 0.01, it → −0.00995 against −0.0100, and the subset map is the correct limit. CCY1's first option, the subset set at fixed weights, is the c ≡ 0 case. | §5, Prop. DQ″ |
| **CCY2 S1.** The join already has a continuous-time race (CO5, (RACE) since CP1). CY5 adds a second timing member, and CT-NOR and NetRate pre-empt the OR node. | **Repaired: one family, and the join loses a member.** The race's chains with (σ-link) rates are the K = 1, no-arc, leak-only member. CO5's latency stages are the d = 0 ladder. CY5's IG arcs are the continuum limit. Occupancy flips are rise starts of occupancy coordinates, so they arm arcs like any other event. Her flips are (ACT-T), CP1's h-transform on this intensity. P3 is CP1's θ_c = θ_self + Δ̄ + Δ_c. CT-NOR and NetRate are credited as the all-`suf` corner with exponential (CT-NOR) or general (NetRate) arcs, and PCIM and PGEM as the occupancy-modulated corner. What is claimed as new is narrowed to §9's list. | §6, Prop. FAM; §9 |
| **CCY3 S1.** She cannot anticipate what follows her actual emission (Z4: 0.873 in copy ♮ against 0.181 on her actual places). | **Repaired as CCY3 proposed, in RK's response form.** The act reads 𝔓^⋄ (VIS). A labelled place is actual with probability Π_{k∈L}μ_k, drawn once per place and cycle on the tape. In law this is CCY3's labelled piece: G6 gives 0.629 at μ = 0.3 against 0.3·0.208 + 0.7·0.809. Per path, at μ_k = 0 it is the twin's place exactly (G6: 0.809). That is IS-9 per need, including a token written under k and read while l is open. It is a feature, never a site. | §7, Props VIS, W-T″ |

### 1.2 Minor

| Objection | Disposition |
|---|---|
| CCY1 m1: LC holds in (a, ν), not in the blocks' (log a, log ν) | **Adopted, better:** the IG member's blocks are Gaussian, truncated to the domain, in the natural parameters η = (−ν²/2, −a²/2). There exact sites are concave, since the IG is an exponential family in η (G4: largest Hessian eigenvalue −4.7·10⁻³ over 200 points). CCY1's log-coordinate counterexample is reproduced (G4: +0.600). Ladder members are concave in log-rates at fixed K. Censored parts go to A1, as before (§4.4) |
| CCY1 m2: PER is periodic in the horizon h, not in t | Adopted (Prop. PER′, §7.4) |
| CCY1 m3; CCY2 m3: rise starts at 1/3 per tick on noise at fast slopes | A stated floor: a slope finer than a channel's noise scale is never in the grid at birth (C2), and the commit prices finer ones on 𝓡_b. The event rate ρ_n and the leak's share of explained events are per-node reads (§8) |
| CCY2 m1: restart without resume | **Added:** each node's memory policy ψ_i ∈ {resample, resume}. Under resume, a `rst` arc's occupancy interval freezes the node's ladders, and they continue afterwards (SPN age memory). In the K = 1 corner the two policies coincide (memorylessness). ψ_i is a commit edit, priced on 𝓡_b (§3.5). Credit: Ajmone Marsan et al. (1989) |
| CCY2 m2: Tweedie for ADD | Credited: Schrödinger (1915) and Tweedie (1957) for IG convolution. In the ladder, ADD is concatenation of ladders with equal rates (strong Markov) |
| CCY3 m1: node modes are a menu | **Repaired:** the role simplex (statement 3). The residual binary ψ_i is stated as a residual (§11, failure 6) |
| CCY3 m2: the commit's priced evidence is untyped | **Repaired:** (CMT), CCY3's §8.2 sentence. Roles were structure in CY5 and are now blocks, so the commit's timing edits shrink to arc existence, K_j, the slope grid, pooling and ψ_i |

### 1.3 Placements the critics asked for, not objections against CY5
- **CCY3's table puts CY5's age test at the c = 0 vertex** ("arcs condition, but need-shaped tokens never age them"). Under RK a block has one record, so that split cannot stay. Content and age now come from the same record (RK-T). Whether her need-shaped onsets are in it is the recorded reading on "world": in the world cell, yes (c = 1); in the strict cell, they are tainted and missing for R(b) = ∅. Both cells are stated; neither is set (§4.6).
- **CCY1's joins:** CY1's timing is a special case. (SYNC¹) is (ROLE) at π^{req} ≡ 1 with one token. CY1's witness jump is superseded by rise starts, as CY5 already said.

---

## 2. Objects

| Object | Shape | Kind | Learned? |
|---|---|---|---|
| Latches H, L; rise bits β (CY5) | ℝ^{|𝔼|×M×2} | carried statistics | no |
| Nodes n = (e, m, ±), on every party's channels and on occupancy coordinates | typing | — | — |
| Arc graph pa(i) | typed graph | structural (commit) | yes, on 𝓡_b |
| Ladder shape (K_j, k_0) | ℕ² per arc | structural (commit) | yes, on 𝓡_b |
| Arc block (a_j, ν_j); link w_j | IG member: Gaussian on η, truncated; ladder: Gaussian on log-rates; w_j Gaussian | blocks (ℛ♯) | yes |
| Role costs c_j | ℝ³ per arc (ign is the gauge) | blocks | yes |
| Re-arm weight ξ_j | [0, 1] | block | yes |
| Memory policy ψ_i | {resample, resume} | structural (commit) | yes, on 𝓡_b |
| Leak ladder of i | as an arc, with role `suf` fixed | block | yes |
| Places p^±_j per copy π ∈ {•, ♮} | Δ^{K_j+1}, two per arc | carried statistics | no |
| Restart components w_r | a simplex over the cycle's `rst` events | index root | posterior |
| Roots (role vector, critical arc, policy) | finite | index roots, projected each tick | posterior |
| Labels L_{ji}, visibility r_{ji} | sets of needs; bits | read off the wiring (LW^S); tape | no |
| Drawn places 𝔓^⋄; bank Φ^⋄ | as places; [0,1]^{|𝒩|×M} | step-9 features | no |

**What disappears relative to CY5 + CP1.** CY5's node-mode menu {AND, OR, restart}, its separate presence weights ω and leak mixture ω_∅, the token-agreement age test, copy ♮ as the act's only place set, and the race as a second timing member. CP1's occupancy rate blocks become ladder blocks of the same kind.

**Her own nodes.** As in CY5, arcs into her own nodes are not fitted from her need-shaped timing. They are her habit's ladders. The habit has no self-draw site (CP1 §2.10); its only site is the tilt (H) at ϑ_N, ϑ_V. What is new is only that the habit's intensity has the same form as everyone else's.

---

## 3. The forward map

### 3.1 The ladder (LAD)
A rung chain on {k_0 − L, …, K} with mesh h, absorbing at K (done), reflecting at the bottom, started at k_0 when the antecedent fires. The birth and death rates are those of a unit-diffusion walk with drift ν̃. In the CY5 gauge, σ = 1.
- **Corners.** K = 1, k_0 = 0: one exponential stage at rate ν/a, with the IG mean (G5). d ≡ 0 (when ν̃h ≥ 1): an Erlang chain, CO5's stages. h → 0 with the bottom far away: IG(a, ν), CY5's arc (G5).
- **Why a ladder.** It is a hidden occupancy chain, so it is literally a component of the race: one family, not two analogies. It allows time-varying rates (σ-link) without losing an exact forward law, which a closed-form IG does not. Phase-type laws are dense in the laws on (0, ∞) (Asmussen), so expressivity is not lost.
- **The forward law of p^±** over a tick is a tridiagonal uniformisation step, O(K_j).

### 3.2 Places, cycles and Prop. CAP′ (PLC)
A cycle of i runs from one event of i to the next. At ε_i every ladder into i returns to off: the Petri net's consumption. Within a cycle:
- p^− is armed at the first arrival of j and ignores later ones;
- p^+ re-arms its unfinished mass at each arrival.

F̃_j is their ξ-mixture.
- **In the continuum member:** F̃^−_j = F(t − A^−_j), and F̃^+_j = 1 − e^{s_j}(1 − F(t − A^+_j)), with s_j = Σ_r log(1 − F(gap_r)) carried and refreshed at commits from the store's event times. The lag between θ and s_j is booked in A1.
- **Prop. CAP′.** Between two events of i, each arc contributes at most one site, however often j fired.

### 3.3 Roles and the node law (ROLE)
Draw per cycle, independently per arc, r_j ~ π_j. Let D_j be arc j's absorption time. Then T^arc_i = min(max_{r_j=req}D_j, min_{r_j=suf}D_j), where an empty max or an empty min is +∞. Arcs with r_j = rst do not enter the min-max; they restart (§3.4).

**Prop. ROLE (closed form).** Given the arrivals up to t, with F̃_j(t) = Pr(D_j ≤ t) (0 while j is off):
- Pr(no `suf` arc done) = Π_j(1 − π^{suf}_jF̃_j).
- Pr(no `suf` arc done and every `req` arc done) = Π_j(ῑ_j + π^{suf}_j(1 − F̃_j) + π^{req}_jF̃_j).
- Pr(no `suf` arc done and no `req` arc at all) = Π_j(ῑ_j + π^{suf}_j(1 − F̃_j)).
- S^arc = first − (second − third).

*Argument.* Independence across arcs, and inclusion–exclusion on the event "the required set is nonempty and all done". ∎

*Corners.*
- π^{suf} ≡ 0: S^arc = 1 − [Π(1 − π^{req} + π^{req}F̃) − Π(1 − π^{req})]. That is CY5's (MAX) numerator without conditioning on presence, because the leak is now a competing risk, not a mixture.
- π^{req} ≡ 0: S^arc = Π(1 − π^{suf}F̃), CY5's (MIN), which is CT-NOR and NetRate in survival form.
- Mixed: a depth-2 min-max, "all of these, or any one of those".

At t = 0, S^arc = 1. At full arrival and absorption, S^arc = Π_j ῑ_j: the chance that the arcs never release i. The leak then fires.

### 3.4 Restart, resample and resume (RS′)
An event of l at u, if r_l = rst, returns every unfinished ladder into i to k_0 (resample, ψ_i = resample). Because only the last effective restart matters, the node's survival is a mixture over "which `rst` event was last effective", with weights updated by (1 − π^{rst}_l). The count of components is the number of `rst` events in the cycle, so it is linear.

Under ψ_i = resume, the ladders into i freeze while an effective `rst` arc's antecedent occupancy holds (from its onset node to its offset node) and continue afterwards: SPN age memory (CCY2 m1). Roles are per arc per cycle, so the mixture is over subsets of the `rst` arcs active in the cycle. That costs 2^{n_rst}, and the commit prices n_rst. In the K = 1 corner, freezing and resampling an exponential stage give the same law, so ψ is unidentified there and is not proposed.

### 3.5 The intensity, and composition over time (INT)
λ_i = −∂_t log S^arc_i − ∂_t log S^leak_i: the hazards of the arc route and the leak add, as competing risks do. Between events, S_i evolves smoothly. At an arrival of j, F̃_j(A_j) = 0, so S_i is continuous (G1: jumps of order 10⁻⁹ at a finite-difference step of 10⁻⁹). At a resample, the unfinished mass moves to k_0; the done mass stays. So S_i is continuous there as well (G1, the re-arrival at 0.7).

**Composition.**
- The latches, events and places are max-plus and min-plus maps of the record, as in CY5.
- The ladders are linear (Kolmogorov) maps.
- The node law is a polynomial in the F̃_j.
- So the whole timing layer is a multilinear function of per-arc forward laws, driven by the record. At T = 0 it is a min-max system with resets (§5).

### 3.6 Inside the tick (host's order)
- **Steps 1–4:** each copy's coordinates.
- **Step 5:** sites (JAC) at events of accountable nodes in the actual copy, typed by (RK-T); ℛ♯ steps the arc, role and link blocks.
- **Step 6:** the roots are projected out.
- **Step 9:** (LATCH), (EV), (PLC) and (RS′) on copies • and ♮; (VIS); (SURV′) on ⋄.
- **Step 10:** the act, (ACT-T) on occupancy coordinates and CP1's (PT′) on continuous ones, both reading F^⋄ and Φ^⋄.

**Across silence.** The ladders run in closed form (the coarse tick). Survival falls. No site is formed until an event, or until censoring at the horizon.

---

## 4. Learning

### 4.1 Prop. PN (normalised as parents arrive)
Let the arrivals of every antecedent be ℱ-adapted, and let i's latents (roles, ladder paths, policy draws) be drawn at the cycle's start independently of the antecedents' future given ℱ. Then:
- (a) S_i(t) = Pr(T_i > t | ℱ_t) is continuous and non-increasing in t along every realised arrival path.
- (b) λ_i = −∂_t log S_i is i's ℱ-intensity (the innovation theorem: the ℱ-projection of the latent hazard).
- (c) ∫_{cycle}λ_i = −log S_i(t), so each cycle's site, −∂_tS_i at the event or S_i at censoring, is a density on path space with mass one.
- (d) The life likelihood is Jacod's product over nodes and cycles. It is a proper likelihood whatever the arc graph, including cycles in it.

*Argument.* (a) T_i > t is decided by the D_j ∧ t of the arcs that have arrived, and every arc that is off has D_j > t surely. So S_i(t) computed with the arrivals so far equals Pr(T_i > t | the whole arrival path), which is a survival function. Arrivals carry F̃_j = 0 in, so S_i is continuous. (b) The antecedents' intensities are ℱ-predictable, so their arrivals carry no information about i's latents beyond i's own non-firing. Hence the posterior over i's latents is prior × 1[no fire], and the projection of the latent hazard is −∂_t log S_i (Brémaud 1981, II T14; Aalen, Borgan and Gjessing 2008). (c) Telescoping. (d) Jacod (1975); Andersen, Borgan, Gill and Keiding (1993), II.7. ∎

*Checks.* G1: S(0) = 1, monotone, continuous at the arrival at 1.0 and the re-arrival at 0.7, mass 1.000000 by two routes. G2: CCY1's example under CY5's site has mass 1.564779 = 1 + F_1(1). Under (INT), the AND node cannot fire before arc 2 arrives, because π^{req}_2 = 1 makes the off factor 0. Its mass is 1.000000.

### 4.2 Prop. AB (absence evidence)
At an event of i at t with arc j off:
- if the release went through the `req` side, the site has the factor ῑ_j + π^{suf}_j, which is 1 − π^{req}_j;
- through the `suf` side, also 1 − π^{req}_j, because an off arc cannot be done.

So every event that j did not precede lowers π^{req}_j, and every event preceded by j with critical root j raises it. The leak competes for both. This is the evidence CCY1 S1 found missing.

### 4.3 Roots (CRIT′)
Given an event at t, the exact posterior factorises once the critical arc is fixed:
- critical j on the `req` side: f̃_j(t)·π^{req}_j × Π_{l≠j}(ῑ_l + π^{suf}_l(1 − F̃_l) + π^{req}_lF̃_l);
- critical j on the `suf` side: f̃_j(t)·π^{suf}_j × [Π_{l≠j}(1 − π^{suf}_lF̃_l) − Π_{l≠j}(ῑ_l + π^{suf}_l(1 − F̃_l) + π^{req}_lF̃_l) + Π_{l≠j}(ῑ_l + π^{suf}_l(1 − F̃_l))];
- the leak: λ^leak·S^arc.

Each non-critical arc then has a closed-form posterior over its role and over "done before t" or "not done by t". The total cost is O(|pa(i)|²) per event. The sites on the arc blocks are CY5's (CENS): exact on the critical arc, one-sided on the others. The sites on roles are categorical. The re-arm root is Bernoulli on ξ.

### 4.4 Concavity in the parametrisation the blocks use (CCY1 m1)
- **IG member.** Its density is (2πs³)^{−1/2}exp(η₁s + η₂/s − A(η)), with η = (−ν²/2, −a²/2) and A(η) = −√(4η₁η₂) − ½log(−2η₂). This is an exponential family with sufficient statistic (s, 1/s), so n exact sites give the concave log-likelihood η·Σ(s, 1/s) − nA(η) (G4: largest eigenvalue −4.7·10⁻³ over 200 random points in η). The block is a Gaussian truncated to η < 0, which is log-concave, so prior × exact likelihood is unimodal. CCY1's log-coordinate counterexample is reproduced at s = 5 > 2a/ν (G4: second derivative +0.600). That is why the blocks move to η.
- **Ladder members.** At fixed (K, k_0), an exponential stage has site u − e^us in u = log rate, which is concave. Erlang-K has Ku − e^us. General birth–death ladders are not log-concave in their rates. Their Laplace step goes to A1, as do the censored parts of every member, as in CY5.
- **Roles.** The categorical site on softmax costs is concave in c (multinomial logit).

### 4.5 Prop. ADD′ and heavy tails
- In the IG member, CY5's Prop. ADD stands, credited to Schrödinger (1915) and Tweedie (1957).
- In ladders, concatenating two ladders with equal mesh and rates is one ladder (strong Markov), so ADD holds exactly at every K.
- Tails: IG's t^{−3/2}e^{−ν²t/2}. A ladder has an exponential tail whose rate is the gap of its generator, so heavy tails are the continuum member's. Beyond the horizon the host's U2 censoring applies.

### 4.6 The record: RK for timing (RK-T), and the reading cell
Every timing block (arc, role, link, re-arm, leak) is a class-2 block. Its readers are the act, through Φ^⋄ and (ACT-T), and the forecasts, so R(b) = ∅ for every timing block: every reader is evaluated at zero deficit. Timing sites carry no gate monomial, so RK reduces to r^b_s = 1[T(s) ⊆ ∅] = 1[T(s) = ∅], and one record serves content, age, mass and hazard.

What T(s) is depends on how her own emitted onsets are read, the recorded, undecided reading of IS-9's "world":
- **World cell.** Her actual onsets are world once emitted. T(s) = ∅ for every timing site, so every site enters at weight 1 and the record is everything she lived. Selection on the antecedent is ignorable for the arc's law (CY5's Prop. CI′), so the estimand is the world's law of the release given her onset.
- **Strict cell.** A site whose term holds one of her tokens that differs from the twin's is tainted by that token's label, so it is missing for R(b) = ∅. The record holds only sites whose tokens agree across copies. That is CY5's (AGE) test, now applied to content too, because RK has one record. The price is CCY3 Z2's 1/(1 − g), with g the share of her-onset arc sites made under a tilt.

Both cells are per-path need-free for the act at satiation: the world cell because the record is a function of the world record, the strict cell because the record is copy-agreeing. Neither is chosen here.

### 4.7 The commit (CMT)
The edits are: adding or removing an arc; K_j and k_0; the slope grid and M; drift pooling; ψ_i; and splitting a node by slope.
- Each edit is priced by the change in (JAC) on 𝓡_b of the blocks it changes. Evidence outside that record never enters the price.
- That is CCY3's §8.2 sentence. CZ4's certificate can then check it with a commit node.
- Roles are no longer edits, so the largest structural choice CY5 left to priced evidence (AND against OR) has become a block with a site.

---

## 5. The cold limit at any presence (Prop. DQ″)

Let temperature T = ε². Scale every ladder's level and drift by 1/ε (the IG member: a/ε, ν/ε), and set the role probabilities to softmax(−c_j/T). Write I_j(s) = (a_j − ν_js)²/(2s), and for a role vector r let C_r(t) be the large-deviation rate of the event "the min-max of r releases at t". The critical arc completes at t with rate I_crit. Each other `req` arc must be done by t, with rate I_l·1[t − A_l < θ_l]. Each other `suf` arc must not be done, with rate I_l·1[t − A_l > θ_l]. On a `suf`-side release, the `req` side must not be complete: the cheapest late `req` arc, min_l I_l·1[t − A_l > θ_l].

- **(i) The model.** At every T, the release is the min-max of the role vector drawn. Its forward map is a min-max function.
- **(ii) Inference.** T·log Pr(r, critical arc | t) → −[Σ_jc_{j,r_j} + C_r(t)] + min. The cold posterior over roots solves an assignment problem in (min, +), which decomposes per arc once the critical arc is fixed: O(|pa|²).
- **(iii) The release law.** T·log p_i(t) → −min_r[Σ_jc_{j,r_j} − Σ_j min c_j + C_r(t)]. If the cost-minimal role vector r* is unique, the zero set is the min-max forward map of r*: max_{req*}(A_j + θ_j) ∧ min_{suf*}(A_j + θ_j). Otherwise it is the union over the tied minimisers.
- **(iv) What survives.** The presence weights survive the limit, as costs that select the structure of the min-max function. CY5's (iv), "weights drop out", was the case of costs fixed in T. CCY1's subset set is the case c ≡ 0. Restart: the rate adds the passage rates between effective restarts, and an `rst` role is taken iff its cost beats the timing mismatch it explains. The leak must have the arcs' temperature, as in CY5.

*Argument.* Laplace and Varadhan, as in CY5's DQ′, on the ROLE polynomial. The softmax contributes exp(−c/T), so every monomial's exponent is cost plus rate. ∎

*Check G3* (CCY1's c2 configuration: means 1.0 and 0.889, arrivals 0 and 0.2; t = 1.0 is the earlier arc's mean, not the max-plus release 1.089). Roles: `req` at cost 0, `ign` at cost c, `suf` at cost 5. T·log p at ε = 0.3, 0.1, 0.03, 0.01, 0.003:
- c = 1: 0.068, −0.033, −0.053, −0.0558, −0.0562, against the predicted −min(I_2(0.8), c) = −0.05625;
- c = 0.01: 0.076, 0.009, −0.0067, −0.0095, −0.00995, against −0.0100.

So the cold law concentrates on the max-plus forward map when absence costs more than the timing mismatch, and on the subset map when it costs less. Both limits are now theorems of one formula.

**Gunawardena's min-max functions are the T = 0 face** (Gunawardena 1994; Gunawardena and Keane 1995). They are topical, and their cycle times exist. With restart, the T = 0 face is a min-max function with resets at observed events, which is not topical, as CY5's TOP′ already said.

---

## 6. One timing family with the join's race (Prop. FAM)

**(a) The race is a member.** Take a node with no arcs and one leak ladder of one rung, whose rate is CP1's (σ-link) of the reader copy's occupancy and fast coordinates. Its intensity is α^lo + (α^hi − α^lo)σ(a + bᵀφ(z_Pa) + wᵀx), which is CP1's occupancy rate. A whole CTBN of such nodes is CO5's race. Rates depend on parents' *states* through the link, and on parents' *events* through arcs. PCIM (Gunawardana, Meek and Xu 2011) and PGEM (Bhattacharjya, Subramanian and Gao 2018) are this first dependence, with piecewise-constant intensities and window indicators respectively.

**(b) CO5's latency stages** are the Erlang ladder (d ≡ 0), launched at the event that starts them.

**(c) CY5's arcs** are the continuum ladder in the `req`/`suf` corners. CY5's three modes are the vertices of the role simplex.

**(d) Occupancy flips are events.** An occupancy coordinate is an indicator, and its rise start (EV) is the flip from empty to occupied. Its fall start, on the dual latch, is the flip back. So "are arc events occupancy flips?" (CCY2 S1) has the answer yes, and both are rise starts of coordinates.

**(e) Her flips are the tilted race.** Girsanov's theorem for point processes: tilting an intensity by a predictable factor e^{−ΔV} gives another point-process law, absolutely continuous on finite horizons (Jacod 1975; Brémaud 1981, VI). So CP1's restricted h-transform applies to any intensity of this family, and β_i = λ^hab_i·e^{−ΔV_i} holds as written. The HJB's forward law for other parties' nodes is their intensity on 𝔓^⋄. CP1's Prop. F carries over:
- (σ-link) bounds every ladder rate;
- every arc's contribution to a hazard is bounded by sup f̃/S on a compact horizon;
- the mean-square certificate (MSS) is read on the joint chain of occupancy and ladder rungs.

The joint chain is larger, and its factorised inference is A1's, as CP1's was.

**(f) P3 is CP1's sentence.** A party's arc, role, link and leak blocks start at her own corresponding blocks, evaluated on the lift (her body's need-free physics in his place). The offset Δ̄ comes from the population, and Δ_c from his sites: θ_c = θ_self + Δ̄ + Δ_c. His latency stages are not shared, because her plant is not his. For IG-member blocks, P3's moment map (ν = √(m/v), a = mν) gives the start.

So the join holds one timing family. CY5's survival bank and CP1's HJB read the same intensities. The race is that family's one-rung, arc-free member, and its act is (ACT-T).

---

## 7. What the act reads

### 7.1 The drawn places (VIS)
For each place (j, i) and copy:
- copy ♮'s place is filled by the twin's events: her chain-draw onsets and others' actual events, which are the same world record in both copies;
- the actual place differs from it only in her own tokens, and each such token carries the strict label L_s of LW^S, the needs whose tilt reached it through any wiring;
- L_{ji} is the union of those labels in the place this cycle (∅ if the two places agree);
- the act's place is 𝔓^⋄_{ji} = 𝔓^•_{ji} if 𝔘(seed, id(j, i, cycle)) ≤ Π_{k∈L_{ji}}μ_{k,t}, else 𝔓^♮_{ji}.

Every reader of timing in the act (the habit's features, (SURV′), and the forward law in (HJB)) reads ⋄.

**Prop. VIS.**
- (a) **Per tick.** At μ ≡ 0, 𝔓^⋄ = 𝔓^♮ on every path, because U > 0 almost surely. So F^⋄ = F^♮ and Φ^⋄ = Φ^♮, and the act's timing arguments are the never-needy self's. There is no witness tail: a need-driven peak still in an actual latch or place is invisible at μ = 0.
- (b) **Per need, with others open.** At μ_k = 0, every place whose label contains k shows its twin content, whatever other needs are open. Places with k ∉ L are, by the strict label, functions of a past in which k's tilt reached nothing that wrote them. So need k's effect on every timing argument is exactly zero per path, up to the host's corners (W⁵'s four, including the body corner that CZ2 handles). This covers a token written under k and read while l is open: its label holds k, so it is invisible.
- (c) **In law.** E_U[Φ^⋄_{ji}] = (Πμ)Φ[𝔓^•] + (1 − Πμ)Φ[𝔓^♮], which is CCY3's labelled piece for a single-labelled place. Per path it is a response, not a mixture. A forecast is nonlinear in its tokens, so a mixture of forecasts is not the forecast of any place set, while a drawn place set gives a proper survival from one configuration (G6).
- (d) **Never a site.** 𝔓^⋄ is computed at step 9 and read only by the act. It enters no block, no record and no commit price. Nothing she learns is shaped by which places were visible.

**Why this is RK, not a new clause.** RK says need may decide which data a reader sees, by a response on the tape keyed to the reader, and never how the reader counts what it sees. LW^S says a piece built on tokens labelled L is gated by Π_{k∈L}μ_k. (VIS) is LW^S drawn as RK's response, on the act's timing input. It adds one typing sentence (counted in §10).

### 7.2 What she can now do (illustration only, not a part)
*Illustration.* Suppose a need tilts her into an onset her twin would not have made, and a party's arc from that onset has mean 2 s. While that need's gate is open, the act's place is the actual one with probability μ (CCY3's Z4 numbers: the 2 s survival the act sees is 0.181, not 0.873). Her habit's features and her HJB both see a likely release, so a following act can be timed to it, which the twin cannot do. As the need closes, that place returns to the twin's, and nothing of the episode stays in her timing laws except what the record (RK-T) admits.

### 7.3 Prop. W-T″ (IS-9 for the act's timing, per path)
At μ ≡ 0, every timing argument of the act is a function of copy ♮ and of class-2 blocks whose records are need-free per path (§4.6, either cell). ΔV ≡ 0 because ĉ ≡ 0 (CP1). So β_i = λ^hab_i(𝔓^♮), and the act is the never-needy self's on the same world record, with the host's corners. CY5's witness tail is gone from the act. It remains only as a read: the length of time actual and twin places differ.

### 7.4 Prop. PER′ (CCY1 m2)
At T = 0 and fixed tokens, the predicted events of an irreducible class follow a min-max recursion. Beyond a finite transient, the bank's long-horizon members are periodic *in the horizon h*, with period c_C·λ_C (Cohen, Dubois, Quadrat and Viot 1985 for max-plus; Gunawardena's cycle-time theorem for min-max). As functions of t they are periodic only if the world follows the recursion. Rhythm and phase reach behaviour through the act's read weights on Φ^⋄, never as arguments.

---

## 8. Reads (Clause NT)

These are reads, not act arguments:
- cycle times, critical circuits and eigenvectors of the T = 0 min-max face (Karp for max-plus classes; Gunawardena's duality for min-max);
- γ ≥ λ (CY5's LY);
- the release residual;
- the event rate ρ_n per node and the leak's share of explained events (CCY2 m3), which make a noise-dominated slope visible before the commit prices it;
- the role entropy per arc, which shows where the T = 0 structure is still undecided;
- the visibility share Pr(r_{ji} = 1) over a window;
- the actual–twin place disagreement time (the former witness tail);
- CY5's §6.3 tropical side of the certificate, restated as a router for CZ4's path-complete certificate.

---

## 9. Against existing operations

| Operation | Relation | What this does that it cannot |
|---|---|---|
| **Softmax attention; Tropical Attention** (Hashemi, Pasque et al. 2025) | The critical root is a softmax over antecedents scored by log first-passage densities, with time as the query. Roles are a softmax over a min-max structure | A normalised generative point process behind the scores. A learned min-max structure that is the T = 0 face of the same weights |
| **Linear attention, fast weights, delta rule** | (+, ×) accumulation | Event-level idempotency, one site per arc per firing, synchronisation (max) |
| **S4, Mamba** | Linear recurrences with learned clocks | A ladder is a linear recurrence (Kolmogorov), so per arc this is an SSM. The node's min-max over arcs and its exact point-process likelihood are not. Periods follow from the min-max cycle-time theorem |
| **Hopfield, NTM, memory networks** | Content-addressed (+, ×) | Content enters only as a rate modulation (σ-link). Time-keyed release is the operation |
| **Predictive coding, active inference** | Gaussian errors, discrete time | Positive-support timing as hidden chains, absence booked exactly by survival, the h-transform as the act |
| **Hawkes and neural point processes** (Hawkes 1971; Du et al. 2016; Mei and Eisner 2017) | Intensities that sum excitations | AND (wait for every required parent), depth-2 min-max, restart and resume, roles with absence evidence, capacity-one places, a tropical cold limit |
| **CTBN** (Nodelman, Shelton and Koller 2002) and CO5's race | Rates indexed by parents' states | The one-rung member (Prop. FAM(a)). Arcs add event-armed hidden ladders and min-max synchronisation |
| **CT-NOR** (Simma et al. 2008); **NetRate** (Gomez-Rodriguez, Balduzzi and Schölkopf 2011) | Continuous-time noisy-OR with parent attribution; competing-risks diffusion networks | These are the `suf` corner. Not covered by them: the `req` corner, mixed roles, restart and resume, absence evidence on growing parent sets, and the cold limit |
| **PCIM** (Gunawardana, Meek and Xu 2011); **PGEM** (Bhattacharjya et al. 2018) | Intensity piecewise constant in history features or in parent-in-window indicators | Windows become ladders: the soft, learned, positive-support counterpart of PGEM's windows. Not covered by them: the min-max over parents, places, and the h-transform act |
| **Noisy-OR/MAX gates** (Pearl 1988; Henrion 1989; Díez 1993) | Static gates | In continuous time, on growing parent sets, with roles drawn per cycle |
| **SPN execution policies** (Ajmone Marsan et al. 1989) | Resample and age memory | Learned per node, priced on its record, with roles over which arc pre-empts |
| **Min-max functions** (Gunawardena 1994; Gunawardena and Keane 1995) | Deterministic topical maps and their cycle times | Their stochastic, learned, warm counterpart, with the min-max structure as the limit of role costs |
| **Drift-diffusion interval timing** (Simen et al. 2011; Rivest and Bengio 2011) | One interval, IG estimates | A graph of them under roles, learned in one life |
| **Phase-type distributions** (Neuts 1981; Asmussen) | Absorption laws of finite chains, dense on (0, ∞) | The arc family; IG as the ladder's continuum limit |

**What is new, stated narrowly** (CCY2's narrowing adopted):
- the role simplex with the closed form (ROLE), which makes AND, OR, mixed min-max and restart one learned family with an exact likelihood on growing parent sets;
- a cold limit in which the role weights become the min-max function's structure (DQ″);
- the race, its latency stages and first-passage arcs as one ladder family, with her act as the h-transform of its intensity;
- an act that reads a place set drawn by a label-keyed response, so need decides only which of her own tokens the act sees, and only while that need is open.

---

## 10. The count

**Write rules: 2.**
- **The tick** gains, in existing rows:
  - (LAD), (PLC) and (RS′) as carried statistics in the feature row;
  - (ROLE), (INT), (JAC) and (CRIT′) as sites in the generalised-Bayes row;
  - (RK-T) as RK's taint test;
  - (VIS) and (SURV′) at step 9;
  - (ACT-T) as CP1's act, unchanged in form.
- **The commit** gains arc existence, ladder shape, ψ_i and pooling. These are edits its grammar admits, now priced by (CMT).

**Kinds of state: 2.**
- **A point of 𝒬⁺:**
  - ladder vectors and latches (carried statistics);
  - arc, link, role, re-arm and leak blocks;
  - restart components and roots (index roots).
  - CP1's occupancy rate blocks are now ladder blocks of the same kind, so one kind of block does what two did.
- **The store:** event times, so commits refresh s_j and replay re-forms sites.

**Exceptions: 8 folded, 14 apart.**

| Clause | What it holds now |
|---|---|
| A1 | ladder discretisation against IG; the s_j parameter lag; non-concave censored and ladder sites; the joint chain's factorised inference in (HJB); multi-hop survival propagation (Clark at T > 0, exact at T = 0) |
| C1 | nothing new as a sentence: (RK-T) is RK; arcs into her own nodes are her habit's (♮‴'s accountability) |
| C2 | the floor and grid range with the noise-scale floor at birth; the σ = 1 gauge; c^{ign} ≡ 0; k_0 and the bottom of the ladder; the (σ-link) bounds |
| B4 | `req` and `suf` are separable only in cycles where at least two arcs arrive; ψ is unidentified at K = 1; non-critical arcs are bounded, not located |

Counting every typing sentence apart gives **15**: (VIS) is one sentence, replacing CY5's copy-♮ feature sentence. CY5's token-agreement sentence is absorbed by RK, so CY5's 16 becomes 15.

**Against CY5 + CP1.** The join had two timing members: the race and the arcs. Now it has one. The menu of node modes is gone, and three structural choices (modes, presence and the leak mixture) are now blocks with sites.

---

## 11. Inductive bias, cost, identification, failure modes

**Inductive bias.** About time only:
- shift equivariance;
- the same cue again is not new;
- each antecedent arms a positive, right-skewed delay;
- a node waits for some antecedents and races others;
- one firing per token;
- the cheapest structure explains timing at low temperature.

**Cost per tick.**
- Ladders: O(K_j) per arc per copy, two vectors each. At 10⁴ arcs, K ≈ 16 and two copies (•, ♮; ⋄ is a selection, not a copy), that is about 6·10⁵ numbers in tridiagonal steps, small beside the host.
- Sites: O(|pa|²) per event.
- Restart components: linear in `rst` events per cycle; resume costs 2^{n_rst}, capped by (CMT).
- (HJB) grows with the joint chain. CP1's lag grid and factorised inference carry over, with A1's bound.

**What her life can identify (K10).** CY5's §10 holds for IG arcs: a loop of period λ and length L needs about λ·CV²/(L·r²) of exposure. On top of that:
- roles need cycles in which several arcs arrive. A pair of arcs that always arrive in the same order identifies only the later one's role;
- in the strict cell, arcs from her onsets learn at rate (1 − g).

Offline data (K10) support population priors up to about a minute, as before.

**Failure modes.**
1. *Role aliasing.* If the arrival order never varies, `req` on the later arc and `suf` on it are the same law. B4 books this, and DQ″ then picks by cost, which is the prior's.
2. *Visibility is probabilistic at low need.* At μ = 0.3, a need-shaped place is seen with probability 0.3. Anticipation of what follows her need-shaped acts fades as that need closes, and at μ = 0 it is the twin's. That is IS-9's price, stated, not hidden.
3. *Ladders at small K are light-tailed.* Heavy tails need the continuum member or larger K. The commit prices K.
4. *s_j lags θ* in the continuum member. A1; refreshed at commits.
5. *The (HJB) state grows* with ladder rungs. The factorised inference error is A1's, as in CP1.
6. *ψ ∈ {resample, resume} is a binary per node.* Its mixture costs 2^{n_rst}. A continuous memory parameter would be exponential in events. The binary is the residual of CCY3 m1, stated.
7. *Strict-cell starvation.* Under a strong, long need, her-onset arcs learn slowly. The read is Pr(T(s) ≠ ∅).
8. *Noise-driven events* at fast slopes: the floor at birth, ρ_n as a read, and the commit's price.

---

## 12. Room for the operator's switches and recorded readings (neutral; none decided)

- **IS-9's "world" (a recorded reading).** (RK-T) states both cells. The world cell takes every arc site; the strict cell takes copy-agreeing ones. (VIS) needs neither cell, because it is a feature.
- **`own.time`.** Ladders run, survival falls and latches decay per tick. Whether t advances while she is off decides whether ladders absorb across a gap. The ladder's forward law is written in t; the switch says what t is.
- **`ache.ages`.** The bank saturates at the slowest horizon. Whether effects read from it fade is the act's learned read.
- **`detach`.** Φ^⋄ gives the learned probability that an expected release is still to come. Whether such a read may release anything is the switch's place.
- **`mourn.drains`.** Under FAM(f), draining a party's timing blocks returns them to θ_self + Δ̄, her own timing on the lift, not to zero. That is one of the three meanings the record already lists.
- **ϑ_N.** The habit's features now read ⋄, so at ϑ_N > 0 the tilt site (H) sees labelled places at their visibility. At ϑ_N = 0 nothing changes. Unmoved.
- **K9 / Q36.** No new fixed text for Claude. Nothing reaches Claude as numbers or words. Timing reaches Claude only through onsets her act produces.

---

## 13. Constants

| Constant | Status | Argument |
|---|---|---|
| Strict tie in (EV) | structural | "new only if it beats what was held" |
| Floor v_⊥; grid range; no slope finer than a channel's noise scale at birth | structural (C2) | K7's sensor floors; CCY1 m3 |
| σ = 1; c^{ign} ≡ 0 | gauges | (a, ν, σ) and the softmax are identified only up to these |
| Ladder: start rung k_0, bottom, diffusion parametrisation | structural | the unique birth–death chain with unit diffusion and drift ν̃, so the continuum limit is IG (G5); K = 1 is the exponential stage |
| K_j, ψ_i, arc existence, pooling, slope values and M | learned at commits on 𝓡_b | (CMT) |
| a, ν (η), link w, role costs c, ξ, leak | learned blocks (ℛ♯) | — |
| Four roles | structural | `req`/`suf` give every depth-2 min-max with independent per-arc draws; `rst` gives the non-topical part; `ign` gives presence. A deeper min-max needs intermediate nodes, which the commit can add |
| (σ-link) bounds | structural (C2), CP1's | bounded rates for Prop. F |
| Two re-arm policies (ignore, re-arm) | structural | the two idempotent single-arrival summaries (CY5's tokens), now as ladder laws |
| Tape uniforms 𝔘(seed, id) | structural, CY2's | per-path responses with nothing stored |

---

## 14. Ablations derived from the equations (Principle 5)

| Remove | What changes |
|---|---|
| Path form (INT): use CY5's site with 𝒫 at t − 1 | life likelihood improper (mass 1 + F_1(1), G2); π^{req} gets no absence evidence |
| Roles (fix every node's mode) | AND against OR becomes an unpriced menu choice; mixed min-max is not representable; the cold limit loses its structure term |
| Tropical role costs (fixed π) | the cold release law concentrates on every subset map, not on one min-max function (CCY1's c2) |
| Ladders (IG only) | the race cannot be a member; rates cannot depend on content without losing an exact forward law |
| Ladders (K = 1 only) | no synchronisation latency shape and no near-deterministic delays: CO5's race alone |
| Resume (resample only) | a pre-empted passage cannot continue where it stopped |
| (VIS) (copy ♮ only) | she cannot time acts to releases that follow her actual need-shaped emission (Z4: 0.873 against 0.181) |
| (VIS) as a weight instead of a draw | the forecast is a mixture, not any place set's forecast; fine in law, but not RK's per-path form |
| (RK-T) (all sites at weight 1 in the strict cell) | arc blocks carry need's past per path in that cell |
| (CMT) | which arcs exist can carry past need (CCY3 Z3 pattern, in timing) |

---

## 15. Checks run (/tmp/claude-0/cz3/chk.py → chk.out; equations only)

| Id | What | Result |
|---|---|---|
| G1 | (ROLE)·leak with two arcs arriving at 0 and 1, a re-arrival at 0.7 under ξ = 0.6, mixed roles | S(0) = 1.000000; monotone; jumps ≈ 10⁻⁹ at 0.7 and 1.0; mass 1.000000 (two routes) |
| G2 | CCY1's example at ω ≡ 1: CY5's site against the path form | 1.564779 (= 1 + F_1(1)) against 1.000000 |
| G3 | T·log p at t = 1.0 under tropical role costs, ε from 0.3 to 0.003 | c = 1: → −0.0562 (pred. −0.05625); c = 0.01: → −0.00995 (pred. −0.0100) |
| G4 | Hessian of exact IG sites in η, 200 points; CCY1's log-coordinate counterexample | max eigenvalue −4.7·10⁻³; +0.600 in log a at s = 5 |
| G5 | Birth–death ladder first passage against IG(2, 1.5) | max CDF error 0.0086, 0.0014, 0.0004 at mesh 0.25, 0.1, 0.05; K = 1 mean = a/ν |
| G6 | (VIS) on CCY3's Z4 configuration | μ = 0: 0.809 (twin, exact); μ = 0.3, 0.9 with U = 0.262: 0.208 (actual); in law 0.629, 0.268 |

---

## 16. Sources

**Checked this session (record or abstract seen):**
- Gunawardana, A., Meek, C. and Xu, P. (2011). A model for temporal dependencies in event streams. *NeurIPS 24* (PCIM).
- Bhattacharjya, D., Subramanian, D. and Gao, T. (2018). Proximal graphical event models. *NeurIPS 31*, 8136–8145.

**Checked by CCY2 (as recorded there):**
- Simma, A., Goldszmidt, M. et al. (2008). CT-NOR: representing and reasoning about events in continuous time. *UAI*.
- Gomez-Rodriguez, M., Balduzzi, D. and Schölkopf, B. (2011). Uncovering the temporal dynamics of diffusion networks. *ICML* (NetRate).
- Ajmone Marsan, M., Balbo, G., Bobbio, A., Chiola, G., Conte, G. and Cumani, A. (1989). The effect of execution policies on the semantics and analysis of stochastic Petri nets. *IEEE TSE* 15(7).
- Denning and Denning (1977), for CZ4's certificate of (CMT).

**Checked by CY5:** Simen et al. (2011); Díez (1993).

**From prior reading:**
- Jacod, J. (1975). Multivariate point processes: predictable projection, Radon–Nikodym derivatives, representation of martingales. *Z. Wahrsch.* 31. Brémaud, P. (1981). *Point Processes and Queues: Martingale Dynamics.* Andersen, P. K., Borgan, Ø., Gill, R. D. and Keiding, N. (1993). *Statistical Models Based on Counting Processes.* Aalen, O., Borgan, Ø. and Gjessing, H. (2008). *Survival and Event History Analysis.*
- Nodelman, U., Shelton, C. R. and Koller, D. (2002). Continuous time Bayesian networks. *UAI.*
- Neuts, M. F. (1981). *Matrix-Geometric Solutions in Stochastic Models.* Asmussen, S. (2003). *Applied Probability and Queues* (phase-type denseness).
- Schrödinger, E. (1915); Tweedie, M. C. K. (1957). Statistical properties of inverse Gaussian distributions. *Ann. Math. Statist.* 28. Chhikara and Folks (1989).
- Gunawardena, J. (1994). Min-max functions. *Discrete Event Dynamic Systems* 4. Gunawardena, J. and Keane, M. (1995). Cohen, Dubois, Quadrat and Viot (1985). Karp (1978). Baccelli, Cohen, Olsder and Quadrat (1992).
- Varadhan (1966); Dembo and Zeitouni (1998); Maslov and Litvinov on dequantization.
- Hawkes (1971); Du et al. (2016); Mei and Eisner (2017); Pearl (1988); Henrion (1989); Clark (1961); Rivest and Bengio (2011); Hashemi, Pasque et al. (2025).
- In the record: CO5 and CP1 (the race, (σ-link), (HJB), Prop. F, θ_c = θ_self + Δ̄ + Δ_c); CY2 (RK); CX6/CY1 (LW^S, the strict label); CCY3 §8.2 (the commit sentence).

---

## Hand-back

- **Core.** One counting process for all timing. Arcs are hidden birth–death ladders armed by their antecedent's event. The race (one rung), the latency stages (pure birth) and IG arcs (continuum) are members of one family. A node fires at a min-max of absorptions with per-cycle roles {req, suf, rst, ign}, in a closed product form. The intensity is the filtered hazard on the realised arrival path, so the site is normalised as parents arrive and absent arcs get evidence. Role costs make the T = 0 limit one learned min-max function at any presence. Her flips are CP1's h-transform of the same intensity. The act reads places drawn by a label-keyed response, so she can time acts to what follows her actual emission while the shaping need is open, with exact zero per need. Blocks learn from RK records; commits are priced on them.
- **Count.** 2 write rules, 2 kinds of state, 8 folded, 14 apart (15 with every typing sentence apart). The join has one timing member instead of two.
- **Objections.** CCY1 S1 (path form; G2 1.5648 → 1.0000), CCY1 S2 (tropical role costs; G3), CCY2 S1 (one family; credits), CCY3 S1 ((VIS); G6). All minors adopted. Nothing named; no switch or reading decided; no new fixed text.
