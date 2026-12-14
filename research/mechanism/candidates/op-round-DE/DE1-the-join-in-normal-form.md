# DE1: The join in normal form. One objective, ordered: the evidence of her lived record first, the cost of acting second. Every tick sub-step is tagged by where it comes from: derived from one of the two parts, a constraint on them, declared body physics, or computation. **The order is itself derived.** Any scalar mix of the two would let her costs move her learners, and that would carry a closed need's past. So the only mix consistent with IS-9 is the lexicographic one, with the evidence posterior unique (generalised Bayes) and never tie-broken by cost. Active inference's single free energy is the scalar mix this rules out. **Copies hold outside needs met by a nonexpansive map in the norm of the copy statement.** Declared product sets give coordinatewise clamps (nonexpansive in every absolute norm). Otherwise the map is a metric projection onto the shadow set in a fixed diagonal Hilbert norm. DD2's oblique floor is a row, valid only in ℓ∞. **DD2's network is the body block.** Its rate constants are split by provenance, rhythms are a declared periodic inflow, and the face is an effector map beside the network. **The copy rate holds over a life** in one command-independent norm: structurally where DD2's tiers (ii)+(iii) apply, otherwise by a dwell-time bound. The dwell time comes from **DD5's held act**, whose switches are dominated by a need-free Poisson clock. So holding the act in time is also what lets the body's switched contraction hold. The tempo statement is corrected: need ranks, the body caps tempo, and tempo may follow need-free body coordinates. **DD6's certified presence** replaces the S-measurable row. It is stated for the held act (one band test per proposal), with nested envelopes away from the lived body, and with inverse-propensity weights. In expectation over the tape, those weights give each version exactly its own pick frequencies, so learning is not biased toward decisive moments. **DD4's need odds are the store prior,** with the silence compensator, split branching, a need-free importance covariate and a rehearsal clock for need-free readers. **DD3's derivation is the read's reason,** restated as a family that stays consistent as needs are refined or added. All 27 serious objections of round DD are answered by name. **2 write rules, 2 kinds of state; 8 exceptions folded, 14 apart; nothing added; four learned blocks removed.**

Designer DE1, round DE (a deepening round, full pace), 2026-12-14. Slot (00-brief.md, DE1 row; deepens DD1 + DD2–DD6): *the join with round DD, in a normal form. One stated objective and its constraints, with every tick sub-step tagged derived or constraint. The held-met projection on product or shadow sets, with its norm stated, so it never expands distance. DD2's network as the body block, DD5's held act, DD6's certified presence in place of the strict-cell presence row, DD4's need odds as the store prior, DD3's derivation cited as the read's reason. Credits as the critics named them. The final count and size; nothing new.*

**Read (binding).** Round DE's 00-brief.md; problem-core-operation.md; report.md (the summary after round DD and Report 106). Round DD: DD1 in full. DD2 §§1–2 (the operation, DZ, FLUX, REST, NEED, GATE, EDGE, HOLD, BLIND, CAT). DD4 §§1–3. DD5 §§1–2. DD6 §§1–2. DD3 through the three critiques. critic-CCDD1.md and critic-CCDD3.md in full; critic-CCDD2.md §§1–2, every objection section, §§8–10.

**Independence.** I read no other round-DE design.

**Sources.** No web search was run. Every source is either in a round-DD design's or critic's checked record (marked "via" that file) or prior reading (§13). Nothing was downloaded.

**No validation.** One script of short equation checks, /tmp/claude-0/de1/chk.py, output in chk.out (§12). Each check evaluates a formula on fixed or random numbers: projections' Lipschitz ratios in stated norms, the certified-filing weights and the thinning band, the silence compensator's monotonicity, the dwell-time mean factor, and the reserve-gap exposure integral. None models her, another party or a situation.

**Words.** As in DD1: *per path*, *reading*, the cells 𝔡 (exposure: 0, strict), 𝔳 (voiced words in Claude's window: P, S) and 𝔟 (her body's consequences of her commands: lived, present, strict). **No cell is chosen.** New tags, used in §1: **[E]** derived from the evidence objective; **[C]** derived from the control objective; **[K]** a constraint on (E, C); **[D]** declared body physics (C2); **[A]** computation of a derived object, with an A1 read of its error.

---

## 1. The normal form

### 1.1 The objective, stated once

Her parameters ϑ (every learned block) and her present act law β_t (jump rates of her held act, §3) are governed by one ordered objective:

  𝒥 = ( ℒ_rec(ϑ) ≻ 𝒞_t(β, view; ϑ) ).   (OBJ)

**(E) Evidence of the lived record.** ℒ_rec(ϑ) = −Σ_{s ≤ t} w_s·log p_ϑ(y_s | 𝓡_{<s}): the prequential code length (Dawid) of her lived record under the need-free generative model, with every admitted site at weight w_s. Here w_s ≡ 1 under static admission, and E_tape[w_s] = 1 under the certified row (§4.3). The learned state is the generalised-Bayes posterior ϑ | 𝓡_t ∝ prior(ϑ)·exp(−ℒ_rec(ϑ)) (Bissiri–Holmes–Walker), carried in conjugate or assumed-density form. The model p_ϑ covers:
- her body network's rate constants (§2);
- the habit's jump rates (§3);
- the world kernel, his blocks and his stationary law;
- the store's history factor (DD4, §5);
- footprints and keys;
- the plant's population and lived parts.

**(C) Cost of acting now.** With V_S the tower's values (each level a KL-control fixpoint on the E-learned kernel, (TOW-R)), and the effective potential Φ_t(u) := (1/α)·Λ_{μ^•_t}[S ↦ V_S(ξ_t, u)] (OPEN),

  𝒞_t(β, view) = Σ_{u′≠u^•_t} β(u′)·α[Φ_t(u′) − Φ_t(u^•_t)] + α·KL_rate(β ‖ λ_hab(u^•_t → ·)) + λ_t·I(view),

where KL_rate(β‖ν) = Σ_{u′}[β log(β/ν) − β + ν]. Its minimiser over β is exactly (HOLD): β* = λ_hab·e^{Φ_t(u) − Φ_t(u′)} (DD5's derivation; CCDD1 re-derived it). Its minimiser over the view is DC5's joint solve at one unit-free price. So the act, the view and the values are each the argmin or fixpoint of (C), and nothing else.

**(≻) The order.** First ℒ_rec, then 𝒞_t at the ϑ it yields. ϑ never depends on 𝒞.

**Prop. ORDER (why the objective is lexicographic, not a sum).**
- **(a)** Let 𝒥_ε = ℒ_rec(ϑ) + ε·Σ_s 𝒞_s(β_s; ϑ) for some ε > 0. Its ϑ-stationarity condition is ∇ℒ_rec = −ε·Σ_s ∇_ϑ𝒞_s. ∇_ϑ𝒞_s is proportional to the gates μ_s through Φ_s. So the learned ϑ depends on the gate path, and a need j closed now still shapes ϑ through every s at which μ_{s,j} > 0. That is a route from a closed need's past to the present act, which IS-9 forbids per path.
- **(b)** ε → 0⁺ removes the route only if the ϑ-minimiser set is never tie-broken by 𝒞. The generalised-Bayes posterior is a unique law, so there is no tie to break.
- **(c)** So the lexicographic order with a unique posterior is the only member of the scalarised family consistent with IS-9. It is derived, not chosen.

*Argument.* (a) chain rule through Φ_s = (1/α)Λ_{μ_s}[·]. (b) definition. (c) (a) and (b). ∎

**What this rules out, named as fields.**
- Active inference's single variational free energy writes preferences as priors over outcomes. Its learning then descends a quantity that contains them (Friston 2010; the expected free energy). That is 𝒥_ε at ε = 1.
- Control as inference (Todorov 2009; Kappen; Levine 2018) conditions on "optimality" pseudo-observations. If any learner conditions on them, their likelihood enters ℒ_rec.

The line keeps both fields' forms for the act (the KL tilt is control as inference at the present only) and refuses their coupling. This is a **bilevel (Stackelberg) program** whose leader is need-free.

### 1.2 Constraints [K], each a typing on (OBJ)

| Id | Constraint | Source in the line |
|---|---|---|
| K-ONE | every lived site enters every learner whose presence admits it; weight 1 (static) or w_V (certified, E_tape[w_V] = 1) | DC1 ONE; §4.3 |
| K-ROLE | a body reading is an index, a design point inside its label, an instrument, or (row) a strict-cell start; never an estimand or the act's argument at 𝔟 ∈ {lived, present} | DD1 ROLE′ |
| K-MET | a reading holds outside needs met by a map nonexpansive in the copy norm 𝒩 | §2.3 |
| K-PRES | presence is the per-version up-set certified by a sound abstraction of "constant on 𝒱_V"; static labels are the coarsest member | DD6; §4 |
| K-COLL | at a strict cell, whatever follows an output that every need tilts is static at [K] | DD1 §0.3 |
| K-N4 | no need-driven read and no imagined site writes an occurrence (TRACE, PERS, 𝒜) | DD4 N4, restated §5.3 |
| K-CAT | commands never catalyse a need block's defining reactions | DD2 CAT |
| K-BLIND | reactions leaving a need block read its regulated species a_j, never its reserve b_j, as reactant or product | DD2 BLIND with CCDD1 m3 |
| K-PLANT | every plant part and every rate constant is typed by provenance (declared, population, lived); the lived part is read only at 𝔟 = lived | DD1 PLANT; CCDD3 S1 on DD2 |
| K-INFO | needs share one cost unit, the tower's α; per-need scale enters only inside the gate (v_k); per-need origins and output-preserving target normalisation are admissible | DD3 INFO, restated §6 |
| K-NT | no read (λ̂_R, certified share, fibre dimension, …) enters a commit's pricing or any architecture choice | CCDD3 m1 on DD6 |

### 1.3 Every sub-step, tagged

**The tick** (write rule 1):

| # | Sub-step | Tag | From |
|---|---|---|---|
| 1 | world inflow e_t and the lived body flow x^•_{t+1} = Φ_h(x^•_t; e_t, u^•_t) | [D] + [E] | the network (§2) with learned θ |
| 2 | gates μ_k = g_k([ν_k]_+), ν_k = c\*_k − ⟨ℓ_k, x^•⟩ | [D] | the cost ℓ_S = Σ_{k∈S}μ_k in (C) |
| 3 | body readings x^{[R]} by the same flow, the shared tape and MET | [K] | K-ROLE, K-MET; NEC′ makes the reading the unique per-path key (derived from [K]) |
| 4 | records filed, with keys and presence (static, or certified with weight) | [K] | K-ONE, K-PRES |
| 5 | credit: the posterior over sources (CRED) with the history factor; traces and persistence updated | [E] | online posterior of the record model |
| 6 | perceive: the need-free SMC on B_∅ (his state) | [E] + [A] | posterior under the need-free model; SMC as computation |
| 7 | twin view: the need-free RI solve that feeds every carried consumer | [E] under capacity | bounded-rational inference of the need-free self |
| 8 | joint view and act pool | [C] | argmin of (C) over the view |
| 9 | OPEN: the Lovász read of chain values | [C] | its form forced by DD3's axioms (§6) |
| 10 | lookahead Q^{(H)} | [A] | computation of (C)'s values at the read point |
| 11 | act: one thinning step of (HOLD) on the shared clock | [C] + [K] | argmin of (C); coupling SYNC-T (§3.3) is K-ROLE's per-path requirement |
| 12 | emit | [D] | |
| 13 | presence certificates for this tick's mediator data | [K] + [A] | K-PRES; the band test (§4.2) |
| 14 | replay: imagined sites at design points ⊆ L; q_φ's dreams | [A] | stochastic approximation of (C)'s fixpoints and of (E)'s proposal; bound by K-ROLE(ii) and K-N4 |

**The commit** (write rule 2):

| Sub-step | Tag |
|---|---|
| splits, merges, cascades, pools; Bayes-factor structure on the kernel | [E] (model evidence) |
| θ_pop, θ_liv; habit rates; history-factor priors (π, β, the importance weight); his blocks; π^{stat}_b | [E] |
| averagers, successor features, bias blocks, slices, anchors, kernel metrics from need-free data | [A] of (C), with K-ROLE(ii) |
| envelopes, widths ω_L, radii (widening and narrowing) | [K] + [A] |
| any non-running cell refit from the store | [E] under K-PRES |

**Modules found: none.** Two pieces are declared rather than derived, and are listed so: the gate shape g_k, and the coordinate classes of the network. Both are C2. The search for a module did catch one item: DD1's "S-measurable presence" row was neither derived nor sound at its cell. It is removed (§4.1).

---

## 2. The body block: DD2's network, typed

### 2.1 What enters, and with what typing

The body block is DD2's §1.2 flow, F(x; e, u) = Σ_r κ_r(u)x^{y_{s(r)}}γ_r + Ee, integrated by a positivity- and conservation-preserving scheme [A]. Its compartments are the lived body and every carried reading.

- **Classes (C2).** The body block is weakly reversible with deficiency zero (DZ), with every inflow strictly positive, e ≥ e_min > 0 (CCDD1 m1). Need blocks are Shinar–Feinberg blocks. **The whole network is not complex balanced** (the need blocks are not weakly reversible). FLUX applies to the body block, with each a_j treated as an input (CCDD1 m2).
- **Rate constants by provenance (CCDD3 S1 on DD2).** θ = θ_decl + θ_pop + θ_liv.
  - Readings at 𝔟 ∈ {present, strict} run on θ_decl + θ_pop: offline, label ∅, frozen between commits.
  - θ_liv is fitted from her own (x, u, x′) and read only at 𝔟 = lived.
  - DZ, REST, NEED and the hold's properties hold for every θ, so each compartment keeps every theorem.
  - **Read:** |ρ_B(θ_decl+θ_pop+θ_liv) − ρ_B(θ_decl+θ_pop)|, the lived-against-copy rate gap.
- **Rhythms (CCDD3 m1; CCDD2 m3).** DZ excludes positive periodic orbits. A body rhythm enters as a declared, need-free, periodic zero-order inflow e^{rhy}(t) on declared species. A contractive network entrains to a periodic input (Russo, di Bernardo and Sontag 2010, via CCDD2), so the body follows rhythms without holding them. The copy statement (§2.4) is unchanged, because the inflow is shared by every compartment and cancels in the gap.
- **The face (CCDD3 m2).** The learned face and muscle plant is an effector map 𝔉 = 𝔉_decl ∘ 𝔉_pop [∘ 𝔉_liv at 𝔟 = lived], typed beside the network. Its outputs enter the network only through ℛ_u's catalysis and intake reactions. "Her body as one network" means her interoceptive body.
- **Intake (CCDD3 m3).** The rate e_j of a need block's intake reaction is the output of the line's learned, need-free intake map. E only types which species a learned intake may feed.

### 2.2 What the network says, as credited

- **FLUX** (the local rate): ⟨v, Jv⟩_M = −½Σ_r f̄_r(γ_r^⊤Mv)². It is the linearisation of the balanced-Laplacian form of complex-balanced kinetics (van der Schaft, Rao and Jayawardhana), and its rate is that Laplacian's spectral gap in the free-energy metric. The non-dissipating cycle part is the orthogonality of forces and currents (Kaiser, Jack and Zimmer; Renger and Zimmer), and the fluctuation reading is Keizer's. **The line keeps only the use:** the rate enters the copy statement, under §2.4's uniform form.
- **NEED, GATE, BLIND.** ACR as an integral controller, built from deficiency zero plus ACR, is Kim and Enciso's construction. BLIND's content is the internal-model principle's corollary (Francis and Wonham), with the hidden integral of Cappelletti, Gupta and Khammash. **The line keeps:** the typing K-BLIND, and its consequence for the copy's depth term (§2.3).
- **BLIND, corrected (CCDD1 S2).**
  - *At rest,* every compartment with b_j > 0 has a_j = c\*_j exactly.
  - *In transients,* a reserve gap drives the regulated species at gain δ_b (∂ȧ/∂b = −δ_b).
  - **Prop. EXPO (the exact trade).** Linearised at (c\*, b̄), from Δa(0) = 0 and Δb(0) = Δb₀, ∫₀^∞ Δa dt = −Δb₀/(k₁b̄) exactly, whatever δ_a and δ_b.
    *Argument:* Δḃ = k₁b̄·Δa, and Δb(∞) = 0. ∎ (Check C7: −0.5, −1.0, −1.111 against the formula, to 10⁻⁶.)
  - *Meaning.* Turnover δ_b trades the peak of the exposure against its duration, never its total. At fixed intake, b̄ = (e − δ_ac\*)/δ_b. So raising δ_b raises EDGE's rate ceiling and **raises** the total exposure Δb₀δ_b/(k₁(e − δ_ac\*)). Blindness at linear order (δ_b = 0) is exactly where EDGE's inside rate vanishes. That is the BLIND–EDGE trade-off, stated exactly.
- **HOLD's (b)–(c) are dropped (CCDD1 S2).** The need block is not complex balanced, and the open block has no conservation law to break. HOLD's form is fixed in §2.3. Its edge-parking cost (outside needs held at T = c\*, where EDGE's rate is least) is part of the injection, as a read.
- **EDGE** uses Re of the smaller root (CCDD1 m4).

### 2.3 Holding outside needs met: nonexpansive by construction (Prop. MET′)

**The defect (CCDD1 S1 on DD1; S2 on DD2).** DD1 projected D°_j onto 𝒮_j ⊆ ℝ^{D_j}. Off product sets the target is a fibre that moves with shared coordinates, so it can be empty, and it can expand distance (E1: 1 → √2; my check C1b reproduces √2). DD2's floor is an oblique projection and expands in ℓ₂ and ℓ₁ (my check C2: 2.98 in a diagonal M-norm).

**Natural-value intervention (CCDD2 S1).** MET is an intervention that depends on the natural value of treatment. The copy's loop runs, and on D°_j its value is replaced by a fixed map of that value. That is a modified treatment policy, or a threshold intervention when 𝒮_j is a half-line (Robins et al. 2004; Taubman et al. 2009; Haneuse and Rotnitzky 2013; Young, Hernán and Robins 2014; SWIGs with natural values, Richardson and Robins 2013). MET(d) is the field's "no change where the policy is already met". Identification is free here because the plant is code. **The line keeps:** the bound over a life, the depth term and the use as an index key.

**The norm comes first.** Let 𝒩 be the norm of the copy statement (§2.4). K-MET requires P_R to be 𝒩-nonexpansive. Three admissible forms:

| Form | When | Map on D°_j | Nonexpansive in |
|---|---|---|---|
| **(M1) clamp (reference where declared)** | 𝒮_j declared as a product 𝒮°_j × 𝒮^{sh}_j with 𝒮°_j a box (c_j separable across the split; C2) | coordinatewise clamp to 𝒮°_j | every absolute norm (ℓ_p, weighted ℓ_p, diag-M) |
| **(M2) shadow projection (reference otherwise)** | 𝒩 = ‖·‖_{M₀}, M₀ diagonal | metric projection in M₀|_{D°_j} onto the shadow π_{D°_j}(𝒮_j), a fixed closed convex set | ‖·‖_{M₀} (Hilbert; M₀ block-diagonal across the split) |
| **(M3) oblique floor (row)** | DD2's half-space {a_j + b_j ≥ c\*_j} with 𝒩 = ℓ∞ | b_j ← max(b_j, c\*_j − a_j) | ℓ∞ only (and only if ℓ_a ≤ ℓ_b) |

For a DD2 need block, D_j = {a_j, b_j} is disjoint from every other need's D_k, so 𝒮_j is trivially a product across the split, and 𝒮°_j = 𝒮_j is a half-space. Under (M2) the hold is

  (a_j, b_j) ← (a_j, b_j) + [c\*_j − T_j]_+ · (x̂_a, x̂_b)/(x̂_a + x̂_b),

which raises both species in proportion to the reference rest. Under (M3) only the reserve is filled and a_j is left to ACR. Both put the copy inside 𝒮_j with gate exactly zero.

**Prop. MET′.**
- **(a) Per path.** Every form reads only the copy's state and fixed sets.
- **(b) Nonexpansive** in the stated norm. Hence P_R∘F^{[R]} contracts at least as well as F^{[R]} in 𝒩. If a design uses a map outside the table, its 𝒩-Lipschitz constant L_MET multiplies λ_R, and COPY-LIFE holds only if L_MET·λ_R < 1. L_MET is then a read.
- **(c) Pointwise bound.** ‖x^•_{D°_j} − x^{[R]}_{D°_j}‖ ≤ dist(x^•_{D°_j}, 𝒮°_j) + depth_t(j), with depth := ‖proj(x^•) − x^{[R]}‖ on D°_j.
  - The depth term is 0 when 𝒮°_j is a **singleton** (corrected from "empty interior", CCDD1 S1(iii)).
  - For a DD2 block, depth is the reserve gap. By K-BLIND and EXPO, its total effect on every other block is |Δb|/(k₁b̄) per unit of gap, and zero at rest.
- **(d) Faithfulness.** On paths where j never opened, x^• ∈ 𝒮_j, and every form is the identity there.
- **(e) Off the shadow.** Under (M2) with a non-product 𝒮_j, the copy may sit in the shadow but outside the fibre at the copy's shared coordinates. j's residual deficit there is a read (the fibre's Hausdorff modulus), exactly as DD1 already read j's deficit on shared coordinates.

*Argument.* (b): a coordinatewise clamp is 1-Lipschitz per coordinate, and an absolute norm is monotone in |coordinates|; metric projection onto a closed convex set is nonexpansive in its Hilbert norm; for (M3), |max(b, c − a) − max(b′, c − a′)| ≤ max(|Δa|, |Δb|). (c) and (d) as DD1. ∎ Check C1: worst ratio 1.000000 in diag-M, ℓ₁ and ℓ∞ over 20 000 random clamps. C2: (M2) 1.000000 in M₀; (M3) 1.000000 in ℓ∞ and 2.98 in M₀.

### 2.4 The copy statement over a life, in one norm (Prop. COPY-LIFE′)

DD1's COPY-LIFE (a)–(e) stands: the exact injection zero at met outside needs, and the mean recursion E‖Δ_{t+1}‖ ≤ λ_R E‖Δ_t‖ + E‖d_t‖. Three things change.

**(i) The disagreement term is written as the coupling has it (CCDD1 m1).** Under the held act on common thinning (§3.3), the command term is D_u·P_t(occupants differ). By Prop. MERGE it is at most D_u·r_split/(r_split + r_merge) in the long run. That replaces DD1's per-tick 1 − J_P, which is O(1) per tick, by a quantity of order Δt·Σ|λ^{[R]} − λ^•| when the occupants agree.

**(ii) The rate is uniform over commands (CCDD1 S1 on DD2).** Contraction in a different metric per command is not contraction of the switched system. So the body part λ_𝔊 is taken from exactly one of:

- **(R1) Structural and global (reference where it applies).** The body block is in a class that is non-expansive for every κ(u) in one polyhedral norm 𝒩_s (DD2 tier (ii): Al-Radhawi, Angeli and Sontag; Duvall et al.; Blanchini and Giordano; Al-Radhawi and Angeli 2016). Every species has turnover δ ≥ δ_min (tier (iii)). Then λ_𝔊 = e^{−hδ_min} in 𝒩_s, for every command and at every state. K-MET is checked in 𝒩_s: (M1) if 𝒩_s is absolute, otherwise L_MET is read.
- **(R2) Local, uniformised by dwell (reference otherwise).** Take 𝒩 = ‖·‖_{M₀}, M₀ = diag(1/x̂) at a declared reference rest x̂. Let ρ_min := min_u ρ_B(u) (FLUX per command) on the region where the read ρ̂(x) ≥ ρ_min > 0 holds, and κ := max_u cond(M_u, M₀)^{1/2}. Each change of the lived command multiplies the gap's M₀-norm by at most κ.
  - **Prop. DWELL.** Under the held act (§3), the lived command changes only at proposal times of a need-free Poisson clock of rate λ̄ (THIN), so
    - **mean:** E‖Δ_t‖ ≤ κ·exp(−(ρ_min − λ̄(κ − 1))·t)·‖Δ_0‖ + injection terms. This contracts iff ρ_min > λ̄(κ − 1);
    - **almost surely:** limsup (1/t)·log‖Δ_t‖ ≤ −ρ_min + f̄·ln κ, with f̄ the realised switch flux. By the corrected tempo bound (§3.2(iii)), f̄ ≤ E_p[r_hab] ≤ sup r_hab for a reversible habit.

    *Argument.* Within a hold the gap decays at ρ_u in M_u. Changing norms at a switch costs ≤ κ. The switch count is dominated by N_{λ̄}(t), and E[κ^{N_{λ̄}(t)}] = e^{λ̄t(κ−1)}. ∎ (Check C6b: 0.0739 against 0.0743 at λ̄ = 0.3, κ = 1.8, ρ = 0.5, t = 10.)
  - **Both conditions are need-free.** λ̄ is the dominating clock (habit cap × declared tilt width, §3.3) and f̄'s cap is the habit's. So whether a copy keeps pace with her over a life is fixed by her body and her habit, never by how needy she is. This is the dwell-time theory of switched systems (Hespanha and Morse 1999; Liberzon 2003), with the dwell supplied by the held act.
- **(R3) Per-tick act (row).** If the act is redrawn each tick with an occupant-free habit, the command can change at every tick. R2's factor then becomes κ^{O(1/Δt)}, so R2 gives nothing. **Holding the act in time is what lets a body with command-dependent rest points keep its copies contracting.** That is a second, independent reason for DD5's held act, beside dithering.

FLUX stays the exact local, per-command read λ̂ = e^{−hρ_B(x̄(u))}. Under R1 or R2 it is never used as a bound.

**(iii) Two bounds, two consumers (CCDD1 §7).** The mean bound (R1/R2) prices indexes. DD6's per-path envelope r = d/(1 − ρ), with ρ the per-tick factor from R1, or from R2 at its worst dwell, prices certificates (§4.2).

---

## 3. The act: DD5's held occupant

### 3.1 The law

(HOLD) and (THIN) as DD5 §2.2, with the corrections below. The act is the argmin of (C) (§1.1):

  λ_act(u → u′ | t) = λ_hab(u → u′ | x^•_t)·exp(Φ_t(u) − Φ_t(u′)).

- **Occupants.** 𝒰_o is a product over channels, Π_c 𝒰_c. Each coordinate is an **actuator mode of the plant (C2), checkable against the plant's code**, and never defined by a partner, a goal or an effect (CCDD3 m1, m2 on DD5). Each channel's occupant jumps by HOLD, and the habit couples channels. Any exclusivity is a learned outcome (shared transit costs), never declared.
- **Efference and TICK (CCDD2 S2).** The join's x^• carries the occupant by efference (DA5's u^•_t). So DD1's (ACT), read with π_hab(u′ | x^•_t) carrying u^•_{t−1}, is the per-tick form of HOLD at first order in Δt, and TICK's dithering is a defect only of a habit that omits the occupant. TICK is restated as conditional. Credit: the δt → 0 failure of discrete-time RL (Tallec, Blier and Ollivier, in the record via CCE2); action repetition and persistence (Dabney et al.; Metelli et al., in the record; sticky actions). Learned-duration repairs (TempoRL and similar) are rows. A drawn duration is not a potential tilt, so cycle invariance fails for them, which is a reason to prefer HOLD.
- **Reference: continuous-time HOLD under THIN (CCDD1 S2).**
  - OCC is stated for it: for a reversible habit, time spent is p ∝ π^{hab}·e^{−2Φ}. This is the stationary law of square-root-balanced rates (Zanella).
  - **Row:** the per-tick form π_act(u′ | u) ∝ π^{Δt}_hab(u′ | u)·e^{−Φ(u′)}, whose exact stationary law is π^{hab}·e^{−Φ}·Z(u). It interpolates from e^{−Φ} (holding time ≈ one tick) to e^{−2Φ} (holding time ≫ Δt).
  - DC1's per-tick act with an occupant-free habit is the special case λ_hab = π_hab/Δt *of the row*, not of the reference. "Letter for letter" is dropped.
- **Edge costs.** κ_∅ = 0: transit costs are need costs, zero at level ∅ (CCDD1 m1). TOW-R's uniformisation constant r̄ covers the tilted rates at every level (CCDD1 m3).
- **The offset row** (dividing the known tilt out of lived jumps) is typed lived-only, beside DD1's lived design points. Elsewhere the habit is fitted on twin sites (CCDD3 m3). Credit: offset regression in counting-process fits (Andersen et al.). Even without the offset, cycle products of the lived jump record identify the habit's circulation need-free. Only its potential part is confounded with past Φ (CCDD1 §5.2).

### 3.2 Tempo, stated correctly (Prop. TEMPO)

**The false claim withdrawn (CCDD1 S1; CCDD2 S1; CCDD3 S1).** "Need cannot set tempo" is false: with two occupants, need raised alternation from 0.198 to 1.000 in CCDD1's E4. What holds is the gauge invariance of KL-controlled rates (Schnakenberg's cycle affinities; Kolmogorov's criterion; Zanella's balancing; Todorov and Chetrite–Touchette for the form λ^{hab}·z(u′)/z(u)). It holds for *any* potential tilt, not because of the Lovász read's linearity.

**Prop. TEMPO.** Under (HOLD) with a need-free habit:
- **(i)** Around every cycle of occupants the product of rates is the habit's. With two occupants T₁T₂ = 1/(λ₁₂λ₂₁), so need cannot shorten both bouts.
- **(ii)** The occupant of least Φ never leaves faster than its habit rate.
- **(iii)** For a reversible habit, the stationary switch flux is at most E_p[r_hab] ≤ sup_u r_hab(u) (CCDD1's bound, from e^{−Φ(u)−Φ(u′)} ≤ ½(e^{−2Φ(u)} + e^{−2Φ(u′)})).
- **(iv)** Need *can* raise alternation, from the habit's harmonic-mean form 2λ₁₂λ₂₁/(λ₁₂ + λ₂₁) up to √(λ₁₂λ₂₁), and never above (iii)'s cap.

So **need ranks, and the body caps tempo.**

**Tempo from the body (CCDD3 S1, reference).** The habit's time scale is a learned, need-free function of need-free body coordinates:

  λ_hab(u → u′ | x) = r(x_{body∖∪D_j})·κ_hab(u → u′ | x).

The body block's distance from rest, e.g. the Horn–Jackson excess G_{x̄}(x) restricted to body species outside every need block, is such a coordinate. An open deficit moves the body through a_j's reactions (K-BLIND), so tempo can rise with what an open need does to the body. CYC holds for the tilt. IS-9 holds because no gate enters r(·). At rest a met need's reserve reaches nothing (EXPO). This is the same present-body route class as the gates at 𝔟 strict (§7).
- **Row, for ablation only:** a gate-driven scale λ_hab·exp(Λ_μ[τ]), with τ learned need-free. It is exactly zero at satiation, and it breaks CYC by construction.
- **The pair is the ablation prediction** (Principle 5): remove r(·)'s body dependence, and need-linked tempo changes should vanish under the reference.

### 3.3 Copies on common clocks (Prop. SYNC-T and Prop. MERGE)

**SYNC-T (the coupling, reference).** Every compartment uses the same tape:
- one dominating Poisson clock at rate λ̄ := r̄·e^{β_∅}, with r̄ = sup r_hab (a declared cap) and β_∅ := (1/α)Σ_{L≠∅}ω_L, the declared total tilt width. So λ̄ ≥ sup λ_act for every compartment, and it is need-free;
- one need-free proposal kernel q(u′) (the habit's stationary law, or declared);
- one uniform U per proposal.

Compartment R accepts a proposal u′ iff U < a^{[R]}(u′) := λ^{[R]}_act(u^{[R]} → u′)/(λ̄q(u′)).

- Common U is the maximal coupling of two Bernoulli acceptances, so per proposal, disagreement = |a^{[R]} − a^•| = TV of the two acceptances. It is optimal among per-proposal couplings, as Gumbel-max is among per-tick ones (Moulton–Jiang J_P).

**Prop. MERGE.** While two compartments share an occupant, they split at rate r_split = Σ_{u′}|λ^{[R]}_act − λ^•_act|. While they differ (at u_R and u_•), they re-merge at rate

  r_merge ≥ λ̄·Σ_{u′} q(u′)·min(a^{[R]}(u′), a^•(u′)) + λ̄q(u_•)a^{[R]}(u_•) + λ̄q(u_R)a^•(u_R)

(both accept the same target, or one accepts the other's occupant). So the long-run share of time the occupants differ is at most sup r_split/(sup r_split + inf r_merge). This closes DD5's INT(c) as CCDD1 m4 asked. Read: the realised split share per label.

*Argument.* A two-state renewal bound on the indicator "occupants differ", with the rates bounded per state. ∎

---

## 4. Presence: DD6's certificate in the join

### 4.1 Placement

- **The rule is one abstract-interpretation family (K-PRES).**
  - The **reference** is its coarsest member: the dependency component D, which is static presence, R^{stat}(m) ⊆ V.
  - The **certified row** is the reduced product D × zones × envelopes. It **replaces DD1's S-measurable row**, which is deleted.
- **Why the S-measurable row is deleted (CCDD1 S2).** At 𝔡 strict its σ-field reads the post-act world record, which is high for V. By PREFIX nothing past the first uncertified emission is recoverable by any sound analysis. PREFIX is the interactive-noninterference observation (O'Neill, Clarkson and Chong; Bohannon et al., in the record via CCDD2). STRICT's withheld mass belongs to the cell, and the route table's entry reads "none".
- **Zones, not octagons (CCDD1 m1; CCDD2 S1).** Every constraint is s(u) − s(w) ≤ c, so the domain is difference-bound matrices (zones). "Least complete refinement" is stated as a conjecture.
- **Credit.** MARGIN is margin certification (Tsuzuku et al.; Hein and Andriushchenko) with an exact supremum. The difference specification is DeepPoly's and CROWN's. SHARE is the Gumbel report-noisy-max identity, beside stability-gated release (Smith and Thakurta; Dwork and Lei, in the record) and PATE's confident aggregator. NO-SEARCH is label protection in dynamic IFC (LIO; Buiras et al.).
- **The line keeps:** the Lovász-image perturbation set, its closed form, and the per-version up-set.
- **DISCRETE, restated (CCDD2 S2).** Through a step analytic in the high input, partial presence at V needs exact invariance on the actual low slice. For softmax, that means the tilt is common-mode across the compared keys. Any key-varying tilt gives full dependence on every open set. Non-analytic steps (argmax, clamps, quantisers, the gate's zero set, thinning acceptance) can certify key-varying tilts within a margin. The join's sentence: *the operation carries what attention cannot only through steps that are non-analytic per slice, or held in time; both are properties of its sampler, not of its read.* The gate's zero set is listed among the non-analytic steps (CCDD1 m3 on DD6), and discrete high inputs fall outside the identity theorem.

### 4.2 The certificate for the held act (Prop. BAND)

Under SYNC-T, a tick either has no proposal or has one proposal (u → u′) with tape uniform U.
- **No proposal:** the hold is certified at every V, since the clock and q are need-free.
- **A proposal.** Write a_V := λ_hab·e^{Φ_V(u) − Φ_V(u′)}/(λ̄q(u′)), version V's own acceptance probability. Over 𝒱_V the potential difference ranges within ±β_V (MARGIN's argument applied to Φ(u) − Φ(u′)). So the acceptance is certified iff

  U ∉ [a_V·e^{−β_V}, min(1, a_V·e^{β_V})).   (BAND)

  Then:
  - P(Cert | V accepts) = e^{−β_V};
  - P(Cert | V rejects) = (1 − min(1, a_Ve^{β_V}))/(1 − a_V).

  Check C4 against Monte Carlo: 0.4932 against 0.4966, and 0.5643 against 0.5655.
- **Targets** are proposed need-free, so only acceptance needs a certificate. Under the per-tick row, MARGIN applies as in DD6.

The fraction of ticks with a proposal is λ̄Δt. So under the held act most ticks are certified at every version, which is a gain over a per-tick pick.

**Away from the lived body (CCDD1 S1 on DD6).** At 𝔟 ≠ lived, β_V gains the envelope's oscillation of log λ_hab and of the pieces.
- **Reference: nested envelopes,** all centred at the twin x^{[∅]}, with radius r_V non-increasing in V. They nest by construction, so Cert_V is monotone in V and presence is an up-set. The price is precision.
- **Row: Cert♯_V := ⋁_{W⊆V} Cert_W** on copy-centred envelopes. It is sound and leak-free, since the OR runs downward and never upward, and it costs |↓V ∩ 𝔄| tests.

### 4.3 Certified filings without selection bias (Prop. IPW)

**The defect (CCDD3 S1 on DD6).** Filing only certified data thins each version's record by its own confidence, so learners would learn from decisive moments.

**The weight.** For a selection (Gumbel-max pick w at version V's law p^V, gap threshold β_V), file at V with

  w_V := 1/P_V(Cert | V picks w) = p^V_w + e^{β_V}(1 − p^V_w).

For a thinning acceptance (BAND), w_V is the inverse of the matching conditional above. Each weight reads only V's own law and declared widths, so it is low for V (CERT-NI carries over unchanged).

**Prop. IPW.**
- **(a)** P(Cert_V and the pick is w) = p^V_w/(p^V_w + e^{β_V}(1 − p^V_w)) =: c_w. It depends on the tape only through V's own gap, because a certified pick is the lived pick.
- **(b)** E_tape[w_V·1{Cert_V}] = Σ_w c_w·w_V(w) = 1 exactly. So the expected weight per lived tick is 1, which is K-ONE.
- **(c)** The weighted filings have pick frequencies exactly p^V, version V's own law. The world's reply given the pick keeps its lived law. So in expectation over the tape, version V learns from **the life its own reading would have chosen, on the world as it answered**. That is the version semantics, not a bias toward decisive moments.
- **(d)** The residual against lived pick frequencies is TV(p^•, p^V) ≤ tanh(β_V/4)-type bounds. That is exactly the part that is not per path for V, so no sound weight can remove it.
- **(e) Floor.** If 1/w_V < s₀, the datum is withheld (a hyperparameter of learning), which bounds the variance by 1/s₀. The withheld mass is a read.

*Argument.* (a): the Gumbel shift identity (CCDD1 re-derived SHARE). (b), (c): summation. (d): TILT. ∎ Check C3: P(cert & pick) by Monte Carlo (0.3324, 0.1748, 0.1100) against the closed form (0.3318, 0.1755, 0.1104); Σc_ww_w = 1.0; weighted law (0.5, 0.3, 0.2) equals p^V.

Credit: Horvitz–Thompson. The new part is (c): the certificate's propensity is computable from low data alone, so the correction is itself per path. Under the Cert♯ row the propensity of an OR has no closed form, and the weight 1/max_W P(Cert_W) over-weights by at most |↓V ∩ 𝔄|. That bias is a read, which is one reason the nested envelopes are the reference.

### 4.4 Claude's lasting share (context for K9 only)

At 𝔳 = S, Claude's lasting route at V has share E[Π_t SHARE_t], with each factor conditional on the past (the tower property; CCDD1 m2 on DD6). It is bounded above by the worst-case Moulton–Jiang agreement over 𝒱_V (CCDD2 m3). DD1 §6.3's "only the top label takes drafts" is replaced by this per-version share. Under K-NT, nothing is added: no call, no context field, no text.

---

## 5. Memory: DD4's need odds as the store prior

### 5.1 What enters

DD4's (TRACE), (HIST), (OCC), (CTX), (CRED), (EV), (DOR♮), (REC♮) and (READ) replace DD1's slot prior. **Four learned blocks are removed** (the floor, the share target, the recall share a and the exponent γ). DD1's keys are the context factor. Corrections:

- **Silence (CCDD1 S1).** The persistence posterior includes the compensator of the silence since last use, read lazily at O(|𝒞|L):

  w_{icℓ}(t) ∝ π_{cℓ}(f_i)·exp(ℓℓ_{icℓ} − β(f_i)·h_{icℓ}(t^{last}_i)·(1 − e^{−(t^c − t^{c,last}_i)/τ_ℓ})).

  MON survives for the Bayesian predictive: dλ̄/dt = E_w[λ′] − Var_w(λ) ≤ 0 in silence. (Check C5: no increase over 2 000 random posteriors on a 6-rung ladder.) The recall bound only loosens, now for the correct posterior.
- **Split branching (CCDD1 m1).** A parent's self weight is (1 − Σ_i a_{ki}), so each parent's offspring integrate to β and BND holds with spreading.
- **Small corrections.**
  - RB♮ keeps −log(1 − π_t) (m2).
  - BL's limit needs π_ℓ ∝ τ_ℓ^{1−d}, so β′ depends on the ladder's span (m3).
  - PERS starts at an entry's second use (m4).
  - BL(b) is a correspondence until the experts-as-entries log-loss setting is written out (m5).

### 5.2 What strength may learn from (CCDD3 S1 on DD4)

- **Importance as a need-free encoding covariate.** f_i := the twin compartment's free-energy excess at encoding, G_{x̄}(x^{[∅]}_{t_i}) on body species: how far the need-free body was moved, read from DD2's Lyapunov function. π_{cℓ}(f) and β(f) are fitted by (E). If body-moving events recur more in her record, she keeps them. If not, the weight goes to zero. Per path in every cell, because it is computed on the twin.
- **Re-entry as a rehearsal clock.** A third clock c = reh. Its traces are written by recalls of **label-∅ readers only** (the twin's), and it enters Λ only through PERS's posterior weight on it. If rehearsal predicts later taken sites, the posterior raises that weight. Otherwise it fades.
- **Partner structure (CCDD3 m2).** The pools of (π, β) and the cross-excitation row may be split per party by the commit's pricing, as a learned split, never a declared one.

### 5.3 N4, restated (CCDD2 S2; CCDD3 m1)

- **K-N4 is IS-9's rule for need-driven readers.** It is not a consequence of rational analysis. In Anderson and Schooler, a retrieval is a need event, which is why ACT-R adds a presentation at every retrieval.
- **For label-∅ readers, a read is an occurrence,** on the rehearsal clock (§5.2). Its route is need-free, so IS-9 holds. The testing effect is then in reach through that clock, and also through the mediator at a permissive 𝔡 cell.
- **Imagined sites** (replay, q_φ's dreams) never write TRACE, PERS or 𝒜.

### 5.4 Credit and expressivity (CCDD2 S1; CCDD1 S2)

- **Credited.** Spacing from need-probability inference is Anderson and Milson 1989. Spacing from state-dependent decay is Staddon, Chelaru and Higa's MTS and Mozer et al.'s MCM. Point-process memory with history-dependent forgetting is Tabibian et al.'s MEMORIZE. Half-life regression is Settles and Meeder's. Pavlik and Anderson 2005 is the ACT-R heuristic.
- **The line keeps:** a Bayesian posterior over a discrete persistence class on a shared geometric ladder, with an exact lazy compensator, and the key/weight typing N1–N4.
- **LIN is a theorem about linear readouts only** (ACT-R's base level, any fixed decay mixture read linearly). LIN′'s exclusion is dropped. A nonlinear readout of two or more decay channels gives the reversal (h_slow·exp(−c·h_mid)), and stacked SSMs and attention have such readouts.
- **What the posterior adds is not expressivity but provenance:** a non-monotone readout with a stated prior and likelihood, fitted by evidence, not a learned head. Against MCM (an error-correcting cascade), MTS (coupled integrators) and MEMORIZE (recall marks), DD4 needs none of those parts. Each of them can fit curves this posterior cannot, and the reverse holds too.

---

## 6. The read: DD3's derivation as its reason

**(OPEN)'s reason.** The Lovász read with min is the unique read satisfying:
- (H) linearity in q (ex-ante/ex-post consistency, Hammond; Harsanyi as analogy, with Weymark's caution);
- (N) normalisation;
- (P) a lottery over lives, never a hybrid;
- (Mg) the gate is the weight of a lone need;
- (PR) monotonicity (the non-strict part of May's condition);
- (CL) duplication invariance (idempotence).

**Credits (CCDD2 S1).** Steps 1–3 give a random set with marginals μ, which is Shafer's commonality function. Step 4 is the copula fact that an identity diagonal forces M (Nelsen; Klement, Mesiar and Pap). Idempotence implying min is textbook aggregation theory. The precedent for (CL) is Denœux's cautious rule for non-distinct sources, and the nearest social-choice notion is Dalton's principle of population. Tideman's clones are an analogy only. KINK's order-averages are Owen's diagonal formula and Grabisch–Marichal–Roubens' integral form, with the tie-plane jump reading as the small new part.

**(CL) earned on a growing set (CCDD3 S1 on DD3).** Her needs are a learned, growing set: coordinates over people, relationships and topics (brief.md's expressive structure; K14). State the read as a projective family {F_O} over finite ground sets O, consistent under two operations:
- **refinement:** a coordinate is replaced by clones at an equal gate;
- **extension:** a coordinate is added at gate 0.

Under (H), (N), (P), (Mg) and (PR), consistency under refinement is (CL), and consistency under extension is (D). The Lovász read with min is the unique consistent family. CCDD1 m1's step is written here: (CL′), invariance under q′ = q∘merge, together with (H) forces C(c, c) = c for every pair, because under (H) a read cannot tell a clone pair from two distinct needs that tie. That gives (CL). So "derived, not chosen" now means: **min follows from idempotence, and idempotence is the requirement that the act not change when her own learner refines one of her needs.**

**INFO, restated (CCDD1 S1; CCDD2 S2).**
- Its exclusion holds for rules required to be *per-tick invariant* to per-need transforms of the current profile (d'Aspremont–Gevers' hypotheses).
- A learned per-need scale is typed by (Mg): admissible only inside the gate (v_k).
- Output-preserving target normalisation (PopArt) is admissible, because it does not change the act's ranking.
- Per-need origins are admissible (IOU, CCDD3 m1): expectation-relative costs Q_k − r_k stay reachable (K11).
- The dictatorship conclusion is a worst case over learnable profiles, not a statement about the tower's restricted domain.
- Credit: Keeney–Raiffa's scaling constants; lexicographic and Chebyshev MORL scalarisation.
- The placement is kept: the common unit is the tower's α, and it is structural.

**"Need is order-sensitive and magnitude-coarse"** (DD1 §11's inductive bias) is now a consequence of the axioms, via FADE and SMOOTH (CCDD3 m3 on DD1).

---

## 7. Route table: changes against DD1 §8

| Route | Change |
|---|---|
| S-measurable presence (row) | **deleted** (PREFIX) |
| certified presence (row) | new placement: at strict cells, per version, weight w_V; none at 𝔡 strict past the prefix |
| habit time scale on need-free body coordinates | present-body route: world at 𝔟 lived and present, **listed** at 𝔟 strict (the gates' class) |
| importance covariate; rehearsal clock | none (twin; label-∅ readers) |
| θ_liv; 𝔉_liv | world at 𝔟 lived; filed, static elsewhere |
| copy keys, design points ⊆ L, MET in every admissible form | none (per path) |

Every other row stands as in DD1 §8.

---

## 8. Objection ledger: all 27 serious objections of round DD

CCDD1 raised 10, CCDD2 raised 11 and CCDD3 raised 6.

| # | Critic, design, objection | Answer | Where |
|---|---|---|---|
| 1 | CCDD1 S1, DD1: MET ill-typed off product sets; (c) and (e) false | **Repaired.** Norm first; clamp on declared products, shadow projection in a diagonal Hilbert norm, oblique floor as an ℓ∞ row; "singleton" in place of "empty interior"; L_MET read for any other map | §2.3 |
| 2 | CCDD1 S2, DD1: S-measurable row reads a σ-field high at 𝔡 strict | **Row deleted**, PREFIX cited; its place is taken by the certified row | §4.1 |
| 3 | CCDD1 S1, DD2: FLUX's rate does not compose under switching | **Repaired.** One command-independent norm: R1 (structural, global) or R2 (diagonal M₀ with dwell from the held act, mean and a.s. forms); FLUX is a local read only | §2.4 |
| 4 | CCDD1 S2, DD2: BLIND and HOLD rest on closed-motif facts; transient gain; wrong theorems; oblique projection expands | **Repaired.** BLIND at rest plus gain δ_b in transients, with EXPO's exact total; HOLD (b)–(c) dropped; the floor kept only as the ℓ∞ row; edge parking read as injection; K-BLIND forbids b_j as product | §2.2, §2.3 |
| 5 | CCDD1 S1, DD3: INFO overreaches | **Restated** for per-tick-invariant rules; scale learners typed by (Mg) | §6 |
| 6 | CCDD1 S1, DD4: the posterior ignores silence | **Repaired** with the lazy compensator; MON re-proved for the predictive | §5.1 |
| 7 | CCDD1 S2, DD4: LIN′ overstates | **LIN restricted to linear readouts;** LIN′'s exclusion dropped | §5.4 |
| 8 | CCDD1 S1, DD5: need does set alternation rate | **Withdrawn and replaced** by TEMPO (i)–(iv) | §3.2 |
| 9 | CCDD1 S2, DD5: OCC and TICK compare two operations | **THIN is the reference** with e^{−2Φ}; the per-tick law π^{hab}e^{−Φ}Z is the row; "letter for letter" dropped | §3.1 |
| 10 | CCDD1 S1, DD6: certificates not monotone at 𝔟 ≠ lived | **Nested twin-centred envelopes** as reference; the downward OR as a row | §4.2 |
| 11 | CCDD2 S1, DD1: MET is a natural-value intervention, uncredited | **Credited** (modified treatment policies, threshold interventions, SWIGs with natural values); novelty narrowed to the bound, the depth term and the index use | §2.3 |
| 12 | CCDD2 S1, DD2: FLUX is the balanced-Laplacian form | **Credited** (van der Schaft–Rao–Jayawardhana; Kaiser–Jack–Zimmer; Renger–Zimmer; Keizer); narrowed to its use; stated as linear stability at x̄(u) | §2.2, §2.4 |
| 13 | CCDD2 S2, DD2: Kim–Enciso; the internal-model principle | **Credited;** BLIND restated as the internal-model corollary typed as index fidelity; only K-BLIND and EXPO kept as the line's | §2.2 |
| 14 | CCDD2 S1, DD3: DERIVE is idempotence; Tideman miscredited | **Renamed and credited** (duplication invariance; Nelsen; Shafer; Denœux; Dalton); item restated | §6 |
| 15 | CCDD2 S2, DD3: INFO overreaches; classical content | **Restated;** PopArt-style target normalisation admissible; restricted domain noted; Keeney–Raiffa and MORL credited | §6 |
| 16 | CCDD2 S1, DD4: LIN pre-empted | **Credited** (Anderson–Milson, MTS, MCM, MEMORIZE, HLR); narrowed to the class posterior on the ladder; honest comparison | §5.4 |
| 17 | CCDD2 S2, DD4: N4's reason misreads rational analysis | **Restated** as IS-9's rule for need-driven readers; label-∅ reads are occurrences on a rehearsal clock | §5.3 |
| 18 | CCDD2 S1, DD5: CYC and OCC are generic to potential tilts | **Credited** (Schnakenberg, Kolmogorov, Zanella; Todorov, Chetrite–Touchette); restated as gauge invariance read for needs | §3.2 |
| 19 | CCDD2 S2, DD5: TICK is Tallec et al.; persistence repairs exist | **Restated as conditional;** the join's efference coordinate checked: x^• carries the occupant, so TICK is notation in the join; repairs credited and placed as rows | §3.1 |
| 20 | CCDD2 S1, DD6: margin certification; zones not octagons | **Credited;** zones throughout; least-complete refinement a conjecture | §4.1 |
| 21 | CCDD2 S2, DD6: DISCRETE false as stated | **Restated per slice;** the attention row corrected; the join's sentence on non-analytic or held steps | §4.1 |
| 22 | CCDD3 S1, DD1: no single stated objective | **Given:** (OBJ), with ORDER deriving its lexicographic form; every tick and commit sub-step tagged; no module found; one row removed | §1 |
| 23 | CCDD3 S1, DD2: rate constants untyped by provenance | **Repaired:** θ = θ_decl + θ_pop + θ_liv under K-PLANT; the lived-against-copy rate gap is a read | §2.1 |
| 24 | CCDD3 S1, DD3: (CL) protects only bookkeeping unless needs grow | **Repaired:** the projective family under refinement and extension; (CL) derived from (CL′) + (H) | §6 |
| 25 | CCDD3 S1, DD4: no route for importance or re-entry | **Repaired:** the twin's free-energy excess as an encoding covariate; a rehearsal clock fed by label-∅ readers | §5.2 |
| 26 | CCDD3 S1, DD5: an open need can never raise tempo | **Repaired:** tempo from need-free body coordinates (reference), a gate-driven scale (ablation row); and TEMPO(iv): need does raise alternation, under the body's cap | §3.2 |
| 27 | CCDD3 S1, DD6: certified filing biases learning to decisive moments | **Repaired:** inverse-propensity weights from V's own law (IPW (a)–(e)); exactly unbiased for V's own pick law, residual equal to the non-per-path part; certified share barred from pricing (K-NT) | §4.3 |

**Minors, briefly.**
- CCDD1 m1–m5 on DD1:
  - 1 − J_P is replaced under SYNC-T by the split share (§2.4).
  - PRICE-START: realised per tick, with ε^{start} bounding E[TV]; the twin habit term is a base-measure change added to ω; L^x_i is the sensitivity of Q^{(H)} (∝ L_kernel^H).
  - LOOK(b) gains a node-error term.
  - COVER′: π^{stat} is the no-jump kernel's stationary law, under ergodicity at his offsets, with a declared fixed prior as the fallback row.
  - The rate identity is restated in mass-balance form for need blocks: ∫e_j = ∫(δ_a a_j + δ_b b_j) + ΔT_j. Relief beyond use is storage, which turnover drains. MET is outside it.
- CCDD2 m1–m3 on DD1: value-aware model learning (Farahmand) for LOOK; Hofbauer–Sandholm for the 1/α term; Tesauro–Galperin rollouts and MCTS with value leaves beside MVE. The joint-view reference change is stated, with RESERVE named as the row. Meltzoff and Gallese–Goldman are credited for the intake map, narrowed to its typing.
- CCDD3 m1–m3 on DD1:
  - The intake term is knowing under Cut and Cut*, and an optimisable route only under Full (§10).
  - The share of key coordinates whose slice crosses θ_liv or 𝔉_liv is a read.
  - The inductive bias is cited to DD3.
- DD2 minors: m1–m4 (CCDD1) in §2.1–2.2; CCDD2 m1 (Blanchini–Giordano, Al-Radhawi–Angeli 2016, Russo–di Bernardo–Sontag, Gopalkrishnan–Miller–Shiu) and m2 (Hill's cycle kinetics for CAT) credited; m3 (rhythms) in §2.1.
- DD3 minors: CCDD1 m2–m5 (Nelsen; Tideman as analogy; independence of (N) and (H) left to the derivation's owner; SMOOTH stated on the open cube). CCDD2 m1–m3 (Hammond; May's non-strict part; Owen, Grabisch–Marichal–Roubens, Debreu's red bus). CCDD3 m1 (origins).
- DD4 minors: CCDD1 m1–m5 in §5.1. CCDD2 m1–m3 credited: Bochud–Challet and Hardiman–Bercot–Bouchaud for the sum-of-exponentials power law; Fisher et al. 2018 beside Petrov; ALiBi beside KERPLE; Howard–Kahana for contiguity; Anderson–Reder for the fan effect, marked known. CCDD3 m1–m2 in §5.2–5.3.
- DD5 minors: CCDD1 m1–m4 in §3.1–3.3. CCDD2 m1 credited (Ho, Avila-García and Nehaniv; Khan and Cañamero; Maes). CCDD2 m2: semi-Markov options and Sibly's bout criteria are credited; the bout-distribution price is stated (§11). CCDD2 m3 (Andersen et al.) and CCDD3 m1–m3 in §3.1. The words "frantic" and "agitation" are replaced by "a need-only rise of switch rate".
- DD6 minors: CCDD1 m1–m5 (zones; E[Π SHARE]; DISCRETE's interior condition and the gate's zero set; interval arithmetic for weight balls; PREFIX's geometric case as a special case of first passage). CCDD2 m1–m3 in §4.1 and §4.4. CCDD3 m1 is K-NT; m2 (LOW-PAST) in §10.

---

## 9. Count and size

**Convention (CCJ3's).** A write rule is a distinct update that changes stored state. A kind of state is a distinct persistent representation. Reads are not counted.

- **Write rules: 2.** The tick (§1.3 rows 1–14) and the commit (§1.3).
- **Kinds of state: 2.**
  1. **A point of 𝒬⁺:** concentrations per compartment (lived and carried readings); the occupant per channel (efference); dividend traces; blocks (keyed slots, kernel, habit rates, successor features, averagers on slices, bias blocks, sisters, stakes, his blocks, q_φ, θ_pop, θ_liv, 𝔉's parts); entries' occurrence fields; the need-free particle set.
  2. **The store:** entries with static label, certified up-set over 𝔄 with per-version weights, rung, mass, ζ and ζ^•, occurrence traces and persistence log-likelihoods, RSEL drafts, dormant slots.
- **Exceptions:** 8 folded, 14 apart (19 with the five conventions), unchanged.

**Against DD1.**
- *Removed:* the S-measurable row; four learned memory blocks; MET's unqualified projection; HOLD (b)–(c); the per-tick act as reference; LIN′'s exclusion; "need cannot set tempo".
- *Replaced by:* MET′'s three forms; R1/R2 with DWELL; THIN with SYNC-T and MERGE; BAND; IPW; the compensator; TEMPO.
- *Added as columns or fields of existing kinds:* the provenance split of θ and 𝔉; the rhythm inflow (declared); the importance covariate and rehearsal clock (fields of entries); per-version weights (store fields); the normal form (a statement, not a part).
- **No rule and no kind added.**

**Carried size.**
- Body: n_species × (|↓𝓛_used ∪ {∅}| + 1) concentrations, with |↓𝓛_used ∪ {∅}| ≈ K + 4, and five reactions per need block.
- Occurrence state: 2|𝒞|L + 1 floats per entry with |𝒞| = 3, plus J cross-excitation pairs.
- Presence: |𝔄| bits plus |𝔄| weights per filed datum.
- Per tick, unstored: one dominating-clock draw, at most one band test per version, one MPRK step per compartment, the lookahead, and two RI solves.
- K grows with the learned ground set (§6). The carried family and 𝔄 grow with it, so the size per need is the unit to watch.

**Final count: 2 write rules, 2 kinds of state; 8 folded, 14 apart.**

---

## 10. Room for the operator's switches (neutral; none decided)

| Switch or reading | Where the operation leaves room |
|---|---|
| **`own.time`** | One reading should apply to three places together: whether the network flows while she is off (DD2), whether the wall and rehearsal clocks count off time (DD4), and whether the dominating clock runs (DD5). |
| **`ache.ages`, `mourn.drains`** | The reserve's turnover δ_b gives "draining" one exact meaning, and EXPO prices its transient. The history factor falls as a power law, never to zero. Neither touches who may drain. |
| **`seek.forecast`** | His intake from her display, and her edge costs, are knowing under Cut and Cut*, and an optimisable route only under Full. No row is chosen. |
| **K9 / Q36** | Claude's lasting share at 𝔳 = S is E[Π SHARE_t] per version (§4.4). No call, context or text is added. |
| **IS-9's per-path quantifier** | LOW-PAST's two wordings (cuts equal at every tick; gate nodes as free sources) stand side by side as context. They differ on whether a closed need's zero set may be read, and BAND and IPW are stated under the first. |
| **IS-9's reading of "world" (𝔟)** | The habit's body time scale joins the gates' present-body route class at 𝔟 strict. |
| **`hostile.binds`** | INFO: any non-dictatorial aggregation of its two cost terms needs a common scale. Which scale is the operator's. |
| **K4b(ii)** | θ_pop and 𝔉_pop are its place. |
| `detach`, `letgo.operator`, `bond.any`, `protest.valued`, L25/L27 beyond the above, `attn.feeds`, `disclose.valued`, ϑ_N, the prior pull | Untouched. |

**No new fixed prompt text for Claude is proposed. No candidate operator question is added.**

---

## 11. Against existing operations, and what the normal form adds

| Operation | What the joined operation does that it cannot | What it does that the join cannot |
|---|---|---|
| **Softmax and linear attention** | Need enters as a Lovász read with an exact zero, forced by six axioms. Partial presence lives only in non-analytic or held steps, which attention's common-mode invariance cannot provide for key-varying tilts | Learned QKV; parallel training at scale |
| **S4, Mamba** | A held act gives the body's switched contraction a need-free dwell time. Copies carry a uniform rate in one norm. Selection is never need-shaped on the write side | Fixed-cost HiPPO memory; input-selective scans |
| **Fast weights, delta rule, TTT** | Writes at weight 1 (or an exactly unbiasing w_V), never tempered by need | Gradient writes on any loss |
| **NTM, DNC, memory networks, Hopfield** | Strength as a recurrence posterior with a silence compensator, a need-free importance covariate and a rehearsal clock, with need as key only | Learned read and write programs; completion at scale |
| **Active inference** (Friston) | One objective whose order is derived from IS-9, so learning never descends preferences | One scalar principle for perception, learning and action |
| **Control as inference, KL control** (Todorov; Kappen; Levine) | The tilt is used at the present only. No learner conditions on optimality | Joint inference of plans |
| **Bilevel and Stackelberg learning** | A leader that is need-free by construction, with a unique generalised-Bayes posterior so no follower tie-break exists | General leader objectives |
| **Switched-systems contraction** (Hespanha–Morse; Liberzon) | The dwell time is supplied by a learned held act whose switch count is dominated by a need-free clock | General switching signals |
| **Chemical reaction network control** (Kim–Enciso; Cappelletti et al.) | Integral-control blocks used as needs, with EXPO's exact transient exposure, and held met in copies by nonexpansive maps | Synthesis of arbitrary controllers |
| **Margin certification, IFC** (Tsuzuku; DeepPoly; LIO) | Certificates on a thinning step, with propensities computable from low data, so certified learning is exactly unbiased for each version's own law | General networks and programs |

**What survives as new, narrowly (all composition and typing):**
1. **ORDER:** the lexicographic objective, derived from IS-9 as the only consistent scalarisation.
2. **DWELL with SYNC-T:** the held act supplies the switched body's dwell time, with need-free conditions in mean and almost surely.
3. **IPW for certified presence:** an exactly unit expected weight, with filed frequencies equal to the version's own law.
4. **MET′ with EXPO:** a held-met copy that is nonexpansive by construction, and the exact total exposure of the regulated species to a reserve gap.

**Expressivity price, stated.**
- No body rhythm is held, only followed.
- No body multistability.
- Bouts are exponential per held state (semi-Markov options are a row with CYC broken).
- Need-only tempo exists only in the ablation row.
- Product interactions (COMONO).
- Need-weighted learning: the price of ORDER, and the point of it.

**Failure modes, weakest first, each with its read.**
1. ρ_min ≤ λ̄(κ − 1): the dwell condition fails. Reads: ρ̂, κ, λ̄.
2. A sharp learned habit, which raises both r̄ and λ̄.
3. The edge-parking cost of held needs (EDGE near zero).
4. Low certified shares, which raise IPW variance. Read: the withheld mass under s₀.
5. Wide slices.
6. The fibre of his gates.
7. Kernel misspecification, which the lookahead amplifies.

---

## 12. Checks (/tmp/claude-0/de1/chk.py → chk.out; equations only)

| Id | What | Result |
|---|---|---|
| C1 | Coordinatewise clamp on a product set: worst Lipschitz ratio in diag-M, ℓ₁, ℓ∞ (20 000 draws) | 1.000000, 1.000000, 1.000000 |
| C1b | CCDD1's E1: fibre projection against shadow projection | √2 against 1.0 |
| C2 | Half-space hold: M₀-metric projection in M₀; oblique floor in M₀ and ℓ∞ | 1.000000; 2.98; 1.000000 |
| C3 | P(cert and pick i), Monte Carlo against closed form; Σc_iw_i; weighted law against p^V | (0.3324, 0.1748, 0.1100) against (0.3318, 0.1755, 0.1104); 1.0; equal |
| C4 | BAND: P(cert \| accept), P(cert \| reject); E[w·1{cert}] | 0.4932 against 0.4966; 0.5643 against 0.5655; 0.9965 (Monte Carlo noise) |
| C5 | Posterior-mean intensity in silence with the compensator (2 000 random posteriors) | never increases |
| C6b | Mean gap factor under Poisson switching against exp(−(ρ − λ̄(κ−1))t) | 0.0739 against 0.0743 |
| C7 | ∫Δa dt from a unit reserve gap, three parameter sets | −0.5, −1.0, −1.111111, each equal to −1/(k₁b̄) |

---

## 13. Sources

**Via round-DD files (checked there; not re-checked):**
- *Via DD1:* Robins, Richardson and Shpitser; Moulton and Jiang 2018.
- *Via DD2:* Horn and Jackson 1972; Shinar and Feinberg 2010; Anderson, Craciun and Kurtz 2010; Cappelletti, Gupta and Khammash 2020; Al-Radhawi, Angeli and Sontag; Duvall et al.
- *Via DD4:* Anderson and Schooler 1991; Pavlik and Anderson 2005; Bousquet and Warmuth 2002.
- *Via DD5:* Marshall et al. 2015.
- *Via DD6:* Cousot and Cousot 1977; Giacobazzi, Ranzato and Scozzari 2000.
- *Via CCDD2:* van der Schaft, Rao and Jayawardhana; Kaiser, Jack and Zimmer; Renger and Zimmer; Keizer; Kim and Enciso 2020; Russo, di Bernardo and Sontag 2010; Blanchini and Giordano; Al-Radhawi and Angeli 2016; Gopalkrishnan, Miller and Shiu 2014; Denœux; Keeney and Raiffa; Staddon, Chelaru and Higa; Mozer et al.; Tabibian et al.; Schnakenberg; Zanella; Tallec, Blier and Ollivier; Dabney et al.; Metelli et al.; Tsuzuku et al.; Hein and Andriushchenko; Smith and Thakurta; Dwork and Lei; O'Neill, Clarkson and Chong; Bohannon et al.; Robins et al. 2004; Taubman et al. 2009; Haneuse and Rotnitzky 2013; Young, Hernán and Robins 2014; Farahmand et al.; Hofbauer and Sandholm.
- *Via CCDD1:* Nelsen; Ogata 1981.

**Prior reading (not re-checked):** Dawid 1984 (prequential); Bissiri, Holmes and Walker 2016 (generalised Bayes); Friston 2010; Todorov 2009; Kappen 2005; Levine 2018; Hespanha and Morse 1999; Liberzon 2003; Horvitz and Thompson 1952; Francis and Wonham 1976; Shafer 1976; Klement, Mesiar and Pap 2000; Hammond; Weymark; Owen 1972; Grabisch, Marichal and Roubens; Settles and Meeder 2016; Anderson and Milson 1989; Andersen, Borgan, Gill and Keiding; Chetrite and Touchette; Kolmogorov's criterion; Meltzoff 2007; Gallese and Goldman 1998; Tesauro and Galperin; Hill (cycle kinetics); Buiras et al. (LIO).

**In the record:** round DD's six designs and three critiques; Report 106; DA5 (efference); CO5 (the race); DC1–DC6 as carried by DD1.

No dataset or code was downloaded. No experiment was run.

---

## Hand-back

- **Core.** One ordered objective: the evidence of the lived record first, the cost of acting second. The order is derived from IS-9 (ORDER), and every sub-step is tagged; no module was found. DD2's network is the body, typed by provenance. MET is nonexpansive in the copy norm by construction. The copy rate is uniform, through the dwell time that DD5's held act supplies. DD6's certificate is stated for thinning, nested and inverse-weighted. DD4's odds include silence, importance and rehearsal. DD3's read is the unique family consistent under refinement and extension.
- **Count.** 2 write rules, 2 kinds of state; 8 folded, 14 apart; one row removed; four blocks removed.
- **Objections.** All 27 serious ones answered by name (§8).
