# DE2: The body network over a life. DD2's network is kept: one mass-action network for her body, her needs and her copies, run by the same two write rules. What this round adds is what holds over a life, where commands switch every tick, inflows change, and copy and lived body run different rate constants.

**Contraction under switching.** A first lemma (EXCH) shows that a deficiency-zero network in which every species is exchanged with the outside is first order. So DD2's "open body" and its tier (iii) are the linear tier, and a nonlinear body must leave some species unexchanged. On that split the copy statement is given in one norm valid for every command, inflow and learned rate:
- an ℓ1 norm at the turnover floor for the linear tier;
- a mass-weighted ℓ1 norm, made strict by a finite vertex certificate over the declared rate box, for the nonlinear tier. Quadratic norms can fail where this one succeeds.
- FLUX is kept as the per-command settling rate. It becomes a dwell-time bound only on bouts the copy and her lived body hold in common.

**Provenance.** Rate constants are split by provenance (declared, population, lived). That split is why a norm built from the graph and the rate box is needed: copy and lived body run different constants, and a rate-dependent metric cannot compare them. Their gap gets a third injection, read as a floor.

**The trade-off.** An exact area law says what a reserve gap can do to the regulated species. The time integral of the gap in a need's regulated species equals the log-reserve gap divided by the integrator's gain, for any rates, intakes or commands. So blindness to the reserve trades against the block's rate only at a fixed recycling flux. At a fixed rate, blindness is bought with recycling flux, an energy–speed–accuracy relation (Lan et al.) read as copy fidelity.

**Holds, rhythms, face, intake.**
- "Held met" becomes a held intake plus a metric projection onto a product of half-spaces. It is nonexpansive in ℓ1, ℓ2 and ℓ∞, is the identity on the exact flow after creation, and rests away from the satiation edge.
- Rhythms enter as declared rows, each with its own copy statement.
- The learned face is an effector block beside the network, entering it only as catalysis.

**Count.** 2 write rules, 2 kinds of state.

Designer DE2, round DE (a deepening round; full pace), 2026-12-14. Slot (00-brief.md, DE2 row; deepens DD2): *the body network over a life. A contraction statement under switching commands and inflows (one norm valid for every command, a dwell-time bound, or incremental contraction). Rate constants split by provenance (declared, population, lived), with the lived-against-copy gap as a read. Rhythms as declared blocks or periodic inflow, with their own copy statement; the learned face plant typed beside the network. The trade-off between a need block's blindness to the reserve and its rate, stated exactly.*

**Read (binding).**
- Round DE's 00-brief.md in full; problem-core-operation.md.
- report.md: the summary after round DD, and Report 106.
- DD2 in full.
- critic-CCDD1.md §0, §2, §7–9.
- critic-CCDD2.md §1, §3, §8–10.
- critic-CCDD3.md §1, §3, §8–11.
- DD1 §2.1–2.5 (PLANT, MET, COPY-LIFE, COUPLE′, NEC′).

**Independence.** I read no other round-DE design. A DE3 file appeared in the folder while I worked, and I did not open it.

**Record search (ripgrep over research/, this session).**
- **Dwell time and polytopic certificates:** Hespanha–Morse average dwell time, comparison matrices and the lifted polytope are in the record (CY4, CW6, CQ1).
- **Contracting learned plants:** Revay–Wang–Manchester's recurrent equilibrium networks are in the record (revay-2023 note).
- **Absent from the record:**
  - van der Schaft's balanced Laplacian and Kim–Enciso, outside CCDD2;
  - "monomolecular" or "first-order network", outside DD2's tier (i);
  - Lan et al.'s energy–speed–accuracy relation;
  - any statement that deficiency zero with full exchange forces a first-order network.

**Primary sources checked this session** (web search, records and abstracts; nothing downloaded):
- Lan, Sartori, Neumann, Sourjik and Tu, *The energy–speed–accuracy trade-off in sensory adaptation*, Nature Physics 8 (2012) 422–428. Adaptation needs continuous dissipation, and there is a relation between dissipation rate, adaptation speed and accuracy.
- Revay, Wang and Manchester, *Recurrent Equilibrium Networks*, arXiv 2104.05942. Every member of the class is contracting, by construction.

The critics' checked sources (van der Schaft–Rao–Jayawardhana; Kim–Enciso) are used as they report them. Everything else is prior reading, marked so in §12.

**No validation.** No simulation, scripted partner, gate or benchmark was run. Eleven equation checks are in /tmp/claude-0/de2/checks.py, with output in checks.out (§11). They are deficiency counts, log norms on random matrices, closed forms of a 2×2 linear response, and operator norms of two projection Jacobians. None models her, another party or a situation.

**Words.** As in DD2, plus the following.
- **"Exchanged species":** a species X_i with a reaction X_i → ∅ or ∅ → X_i.
- **"Co-held bout":** a stretch of ticks on which the copy and her lived body hold the same command (DD5's held act on common thinning clocks).
- **"Rate box" Θ:** the declared compact domain of log-rates and catalytic gains.

---

## 0. Every serious objection against DD2, answered

| Objection | Answer | Where |
|---|---|---|
| **CCDD1 S1.** FLUX's metric M = diag(1/x̄(u)) moves with the command. A per-mode rate does not give contraction of the switched system, and copy and lived body sit far from x̄(u_t) | **Accepted and repaired three ways, in tiers.** (L) Lemma EXCH puts the "open" DZ body in the first-order class, where one ℓ1 norm contracts at the turnover floor for every command, inflow and rate (Prop. SW-L). (N) For a nonlinear DZ body, one mass-weighted ℓ1 norm is non-expansive for every rate. A strict uniform rate c comes from a finite vertex check over the declared rate box Θ (Prop. SW-N). The norm is built from the graph and Θ, so it is valid under any switching, and also across the provenance split, where copy and lived body have different constants. (F) FLUX is kept as the exact per-command settling rate. It becomes a bound on the gap only on co-held bouts, under an average-dwell condition with switch cost √max_i x̄_i(u)/x̄_i(u′) (Prop. SW-F). COPY-LIFE takes c from (L) or (N), never from (F) | §2 |
| **CCDD1 S2(a).** In the open motif the reserve gap is not neutral: b̄ is unique, and reserves converge | **Accepted.** BLIND's "neutral-like reserve coordinate" is withdrawn. The reserve gap decays. What it costs the rest of the body is stated exactly by the area law (Prop. AREA): ∫(a^R − a^•)dt = (1/k₁)[ln(b^R/b^•)]. That is a fixed area, whatever the rates | §4.1 |
| **CCDD1 S2(b).** The reserve gap enters a_j in transients at gain δ_b, so BLIND's "|Δb| never enters" is false. Blindness at linear order needs δ_b = 0, where EDGE's rate vanishes | **Accepted, and the trade-off is stated exactly (Props. AREA, SHAPE, COST).** The area is fixed by the integrator. The peak is between ρ_j/e and ρ_j times the area. Relative peak leakage ≤ 2θ_j\|Δ ln b\| with θ_j = δ_b/(k₂ + δ_b), the turnover share of the reserve's outflux. So at fixed k₂ blindness costs rate (CCDD1's reading). At fixed rate it costs recycling flux k₂b̄ = δ_b b̄(1 − θ_j)/θ_j. BLIND is restated as a steady-state statement plus this transient law | §4 |
| **CCDD1 S2(c).** HOLD (b)–(c) cite complex balance and Polettini–Esposito for a block that is neither weakly reversible nor conservative. The floor projection expands in ℓ₁ and ℓ₂. HOLD parks outside needs at their edge | **Accepted; HOLD replaced by HOLD′.** HOLD (b)–(c) are withdrawn. HOLD′ is a held intake ē_j (a zero-order reaction inside the flow) plus the Euclidean projection onto ∏_{j∉R}𝒮_j. That set is a product over disjoint species blocks, and the projection's Jacobian has norm 1 in ℓ₁, ℓ₂ and ℓ∞ (C6). 𝒮_j is forward invariant under ē_j, so the projection is the identity on the exact flow after the copy is created. The held block rests at reserve b°_j > 0, inside the satiated set and away from the edge | §5 |
| **CCDD2 S1.** FLUX is the linearisation of van der Schaft–Rao–Jayawardhana's balanced-Laplacian form. "The cycle part does not dissipate" is the orthogonality of forces and currents | **Credited and narrowed.** FLUX's identity and its spectral reading are theirs, with Kaiser–Jack–Zimmer and Renger–Zimmer for the orthogonality and Keizer for the fluctuation–dissipation reading. What stays the line's is the use: a per-command settling rate typed as tier (F), with its hypothesis stated (both compartments near one rest, on a co-held bout) | §2.3, §8 |
| **CCDD2 S2.** NEED's constructive use of deficiency zero and ACR is Kim–Enciso. BLIND is the internal-model corollary | **Credited and narrowed.** Kim–Enciso, Briat–Gupta–Khammash, Aoki et al., Xiao–Doyle and Araujo–Liotta are credited. BLIND is restated as "the internal-model corollary, typed as index fidelity". New here is only the quantitative form across compartments: AREA as a leakage budget, SHAPE's [1/e, 1] band, and COST's flux price. AREA itself is the definition of an integrator, and it is credited as that | §4, §8 |
| **CCDD3 S1.** Rate constants fitted from her lived record are untyped, so copies at 𝔟 ∈ {present, strict} silently carry closed needs' pasts through θ | **Repaired as asked (Prop. PROV).** θ = θ_decl + θ_pop + θ_liv on log-rates and catalytic gains. Copies at 𝔟 ≠ lived run θ_decl + θ_pop. Need-block constants are θ_decl only (reference), so every compartment has the same satiated sets. Every theorem holds for every θ in Θ. The lived-against-copy gap gains an injection ι_θ. Two reads come with it: the rest gap ‖x̄(θ^•, u) − x̄(θ^R, u)‖ and the rate gap \|ρ_B(θ^•) − ρ_B(θ^R)\| | §3 |

**Minor objections, answered.**

| Objection | Answer |
|---|---|
| CCDD1 m1: DZ needs e > 0 | Every exchanged species has a declared basal inflow ∅ → X_i whose rate exp(θ_decl) is > 0. World and learned intake add on top (§1.2) |
| CCDD1 m2: the whole network is not complex balanced | Stated once in §1.1. DZ and FLUX are about the body block with a_j as input, and the joined network is handled by Prop. JOIN (§6) |
| CCDD1 m3: BLIND must also forbid b_j as a product | Typing B (§4): b_j appears in no reaction outside its block, as reactant, product or catalyst |
| CCDD1 m4: EDGE's root should be read as Re | Done. The underdamped branch is given in SHAPE (§4.2) |
| CCDD2 m1: credits for tier (ii) | Blanchini–Giordano; Al-Radhawi–Angeli 2016; Russo–di Bernardo–Sontag; Gopalkrishnan–Miller–Shiu (§8, §12) |
| CCDD2 m2: credit for CAT | Hill's cycle kinetics is credited for the physics, and the typing is kept (§8) |
| CCDD2 m3: the expressivity price of DZ; rhythms | Stated in the field's terms in §7.1. Rhythms are rows R0–R2 with copy statements (§6.2) |
| CCDD3 m1: rhythms | §6.2 |
| CCDD3 m2: the face | Typed as an effector block beside the network (§6.3) |
| CCDD3 m3: E is innate, so the bond's satisfiers would be innate | The intake rate is the output of a learned, need-free intake map. E only types *which* species an intake may feed (§1.2) |

---

## 1. The operation (DD2's, with what this round changes)

### 1.1 Objects

| Symbol | Shape | Meaning | Class |
|---|---|---|---|
| x^{[R]} | ℝ^{n}_{>0} per compartment R ∈ 𝒞_r ∪ {•} | concentrations: body block, need blocks | state (kind 1) |
| z^{F,[R]} | ℝ^{d_F} per compartment | face effector state (§6.3) | state (kind 1) |
| z^𝒪 | ℝ^{d_O}, once, or per compartment in row R2 | declared oscillator state (§6.2) | state (kind 1) |
| Y, s, t | complexes, sources, targets | the graph | structural (C2) |
| θ = θ_decl + θ_pop + θ_liv | ℝ^{\|ℛ\|} | log-rates, by provenance (§3) | declared, population-learned, lived-learned |
| A = A_decl + A_pop + A_liv | ℝ^{\|ℛ_u\|×d_u} | catalytic gains of commands | as θ |
| Θ | a compact box in (θ, A) | the parameter domain | structural (§3.3) |
| φ | intake-map parameters | learned, need-free intake map (§1.2) | learned (the perceive step's provenance) |
| b°_j | ℝ_{>0} per need | held reserve depth (§5) | population-learned, with a structural floor |
| k_{j1}, k_{j2}, δ_{aj}, δ_{bj} | per need | need-block constants; c\*_j = (k_{j2} + δ_{bj})/k_{j1} | θ_decl (reference) |

The whole network is not complex balanced: the need blocks are deficiency one and not weakly reversible. Every DZ statement (DZ, FLUX, REST) is about the body block, with the regulated species a_j entering it as inputs. The joined network is Prop. JOIN's (§6.1).

### 1.2 The forward map

For compartment R, at world observation o_t, command u^{[R]}_t and face output y^{F,[R]}_t:

  F^{[R]}(x) = Σ_{r∈ℛ} κ^{[R]}_r(t) x^{y_{s(r)}} γ_r + E·ε^{[R]}_t,

with:
- κ^{[R]}_r(t) = exp(θ^{[R]}_r + ⟨A^{[R]}_r, (u^{[R]}_t, y^{F,[R]}_t)⟩·𝟙[r ∈ ℛ_u]);
- ε^{[R]}_t = ε_φ(o_t) on need blocks j ∈ R, and on j ∉ R in R = •;
- ε^{[R]}_{t,j} = ē_j on j ∉ R (HOLD′, §5).

Notes.
- **Basal inflow.** Every exchanged species has a basal inflow reaction ∅ → X_i in ℛ with rate exp(θ_{decl,i}) > 0 (CCDD1 m1). World intake ε adds on top. DZ's weak reversibility therefore never depends on the world.
- **The intake map (CCDD3 m3).** ε_φ: o ↦ ℝ^{d_e}_{≥0} is the line's perceive-step output, need-free, computed once per tick from lived observations and shared by every compartment except where HOLD′ replaces it. Its parameters φ carry the perceive step's provenance typing. E ∈ {0,1}^{n×d_e} (C2) types only which species an intake may feed. So what counts as a satisfier of any need is learned, and only the port is declared.
- **The tick** is DD2's: u^{[R]}_t from the line's act (DD5's held act, on common thinning clocks), then x^{[R]}_{t+1} = Π_R ∘ Φ_h(x^{[R]}_t). Φ_h is the flow over one tick, and Π_R is HOLD′'s projection (§5; the identity on 𝒮-invariant exact flow). The face and oscillator blocks are part of the same flow (§6).

### 1.3 The commit

The commit fits θ_liv, A_liv (and the intake map's lived part) from her lived record, and θ_pop, A_pop, b°_j offline on data that are not her life, label ∅, frozen between commits. Every fit is projected onto Θ. That projection is part of the existing commit rule (a constrained fit), not a new rule. No new objective.

---

## 2. Contraction under switching commands and inflows

### 2.1 Lemma EXCH (an exchanged deficiency-zero network is first order)

**Statement.** Suppose every species of a reaction network is exchanged, i.e. has a reaction to or from ∅. Then its deficiency equals the number of complexes that are neither ∅ nor a single species, minus the number of linkage classes made only of such complexes. In particular, deficiency zero holds iff every complex is ∅ or a single species, i.e. iff the network is first order (mass action is then affine).

**Proof.**
- Exchange puts ∅ and every singleton X_i in one linkage class L₀ (linkage is undirected connectivity, so weak reversibility is not needed). It also gives e_i ∈ S, so dim S = n.
- Let k be the number of other complexes. k₀ of them lie in L₀, and the rest form ℓ′ further classes, each with at least 2 complexes.
- Then δ = (1 + n + k) − (1 + ℓ′) − n = k − ℓ′ ≥ k₀ + ℓ′ ≥ 0. Equality forces k₀ = ℓ′ = 0, so k = 0. ∎

**Check C1.** Adding A + B ⇌ C to a fully exchanged three-species network raises δ from 0 to 1. Exchanging only A and B keeps δ = 0. In ∅ ⇌ A, 2A ⇌ B, δ = 0, and adding ∅ ⇌ B makes δ = 1.

**Consequence for DD2.**
- DD2's "open body (inflow and turnover of every species)" under DZ is a first-order network.
- DD2's tier (iii) ("add turnover ≥ δ_min to every species") voids DZ for any nonlinear body, since it raises δ to k − ℓ′.

So the three tiers were not independent. The body is either:
- **(L)** first order and fully exchanged; or
- **(N)** nonlinear with some species unexchanged. It can still be open in the sense S = ℝ^n: in ∅ ⇌ A, 2A ⇌ B, S = ℝ² with B unexchanged, so REST's "nothing neutral" survives.

Which of the two holds is a C2 declaration. Both are checked by counting.

### 2.2 The incremental equation every tier uses

Two compartments with the same rate path κ(t) and inflow path e(t), however these switch, satisfy

  d/dt (x − y) = J̄(t)(x − y),  J̄(t) = ∫₀¹ ∂F(y + s(x − y); κ(t)) ds = Γ D̄(t).

Here D̄(t) is a reaction × species matrix of averaged partials ∂R_r/∂x_i, nonnegative and supported on the reactant pattern.
- Zero-order inflow and the basal inflows drop out.
- Catalysis rescales rows of D̄ by positive factors.

So the set 𝒥 = {ΓD : D ≥ 0 on the pattern, D in the box the rate domain and a forward-invariant compact K allow} contains every J̄ that any command path, inflow path or θ ∈ Θ can produce. One norm whose log norm μ is ≤ −c on 𝒥 bounds every switched gap: ‖x(t) − y(t)‖ ≤ e^{−ct}‖x(0) − y(0)‖ (Coppel's inequality).

This is the switched-systems lesson CCDD1 S1 cites, applied once: the bound must hold on the convex set of Jacobians, not mode by mode. It is a polytopic linear differential inclusion. The record's CY4 (lifted polytope) and CW6 (comparison matrices) have the machinery, and it is credited there.

### 2.3 The three tiers

**Prop. SW-L (first-order body: exact, global, any switching).** In tier (L), J = K(κ) − diag(out-rates to ∅). Here K is a compartmental transfer matrix: column j holds j's transfer rates to other species, and its diagonal holds −(their sum). Then

  μ₁(J) = max_j (−δ_j) = −δ_min,

where δ_j is j's total rate to ∅ (check C2: zero error over 2 000 random compartmental matrices). The ℓ1 gap contracts at δ_min for every command, inflow, θ and switching path.
- **Typing (C2).** No command may catalyse a turnover reaction downward. Commands enter as exp(⟨A, u⟩) ≥ e^{−‖A‖‖u‖}, and Θ bounds that from below, so δ_min := min_j exp(θ_{min, j→∅}) over Θ.
- This is DD2's tier (i), now known to be the whole of "open DZ".

**Prop. SW-N (nonlinear body: one weighted ℓ1 norm, strict by a vertex check).** Let tier (N) satisfy the declaration 𝒦₁ (C2):
- every reactant complex of a non-inflow reaction is a multiple m·X_i of one species;
- there is w > 0 with wᵀγ_r ≤ 0 for every non-inflow reaction.

Then:
- **(a) Non-expansive for every rate.** Column j of J = ΓD collects d_r γ_r over reactions whose single reactant species is j. Their other entries are ≥ 0, so
  μ_{1,w}(J) = max_j (1/w_j) Σ_r d_r wᵀγ_r ≤ 0
  for every D ≥ 0. The w-weighted ℓ1 gap is non-increasing under every command, inflow, θ and switching path. Check C3: max μ_w = 0.0 over 5 000 random partials for ∅ ⇌ A, 2A ⇌ B with w = (1, 2).
- **(b) Not strict in general.** Under weak reversibility every internal reaction lies on a cycle, so wᵀγ_r = 0 except on reactions to ∅. By EXCH, those are few in a nonlinear DZ body. Some columns therefore sit at 0.
- **(c) Strict uniform rate from a vertex check.** On a forward-invariant compact K, with θ ∈ Θ, each partial lies in an interval. So 𝒥 lies in the convex hull of finitely many vertex Jacobians J_v (J is linear in D). μ is convex, so
  c_𝒦 := −max_v μ_{1,w+εv′}(J_v)
  certifies a uniform rate over all of 𝒥 for a perturbed weight. Check C4b: on ∅ ⇌ A, 2A ⇌ B with partials in [0.2, 2], the weight (1, 2.095) gives c = 0.0091. That equals the slowest frozen vertex rate (0.00911), so the polyhedral certificate is tight there. No diagonal quadratic norm (C4: best −0.36) and no general 2×2 quadratic norm (C4b: best −0.05) certifies any positive rate on the same box. For a learned body the norm must be polyhedral, as Al-Radhawi–Angeli–Sontag argue.
- **(d) Bimolecular reactant complexes** (A + B → ·) break (a): their column carries 2w_B/w_A > 0 (C3: +2.0). For those bodies, use Al-Radhawi–Angeli–Sontag's or Duvall et al.'s graph conditions where they hold (rate-independent polyhedral norms), or the vertex check (c) in a declared polyhedral norm. If no certificate is found, c_𝒦 is a negative read and only tier (F) applies.

**Prop. SW-F (FLUX as the per-command rate; a dwell-time bound on co-held bouts).**
- **(a) Per command.** Near x̄(u), FLUX's ρ_B(u) is the exact settling rate of one compartment toward its own rest, in M_u = diag(1/x̄(u)). Credit: the linearised balanced-Laplacian form (van der Schaft–Rao–Jayawardhana); the orthogonality of the cyclic part (Kaiser–Jack–Zimmer; Renger–Zimmer); Keizer for the fluctuation reading. It is the body's settle time after a command change, and is offered to DE3 as the read behind r⁰_hab (§10).
- **(b) The gap, only when commands agree.** On a co-held bout under command u, define 𝒰_u := {x : −max eig_S sym_{M_u} J(x; u) ≥ ρ_B(u)/2}. If the segment between x^{[R]} and x^• stays in 𝒰_u, the M_u-gap on S contracts at ρ_B(u)/2.
- **(c) Switch cost.** When both switch u → u′ together, ‖v‖_{M_{u′}} ≤ σ_{uu′}‖v‖_{M_u} with σ_{uu′} = √(max_i x̄_i(u)/x̄_i(u′)) (C8: sampled 1.865 ≤ bound 1.868).
- **(d) Average dwell.** If co-held bouts have average dwell τ_a with ln σ_max < τ_a ρ_min/2, the gap contracts at rate ≥ ρ_min/2 − ln σ_max/τ_a over those bouts (Hespanha–Morse average dwell time; in the record at CY4).
- **Hypothesis stated, as CCDD2 S1 asks.** (F) says nothing when the copy and her lived body hold different commands, since they then sit near different rests. COPY-LIFE never takes its rate from (F).

### 2.4 Prop. COPY-NET: the one copy statement for the network

Let c be the tier (L) or (N) rate, in its norm ‖·‖_𝒦, for the body block. For copy R against her lived body:

  ‖x^{[R]}(t) − x^•(t)‖_𝒦 ≤ e^{−ct}‖Δ₀‖ + ∫₀ᵗ e^{−c(t−s)} [‖ι_u(s)‖ + ‖ι_θ(s)‖ + ‖ι_a(s)‖] ds,

where every injection is evaluated on her lived state x^• (the telescoping of DD1's COPY-LIFE (a)):
- **ι_u** = Σ_{r∈ℛ_u} κ^{[R]}_r (e^{⟨A_r, u^{[R]}⟩} − e^{⟨A_r, u^•⟩}) x^{• y_{s(r)}} γ_r: the command difference, as a flux difference. It is exactly 0 on co-held bouts. Under DD5's common thinning clocks it is nonzero only on ticks where one compartment's candidate is accepted and the other's is not. That is CCDD1 §7's tighter D_u·Σ|λ^{copy} − λ^{lived}|Δt rate.
- **ι_θ** = Σ_r (κ^{[R]}_r − κ^•_r) x^{• y_{s(r)}} γ_r: the provenance difference (§3). It is persistent.
- **ι_a**: the difference in regulated species a_j entering the body from need blocks (§4–5). Under typing B it is the only route by which a need block reaches the body.

Discretised, λ_𝔊 = e^{−hc} enters DC6's SMALL-GAIN and DD1's COPY-LIFE (c) unchanged in form.

---

## 3. Rate constants by provenance (Prop. PROV)

### 3.1 The split

As DD1's (PLANT), on log-rates and catalytic gains:
- **θ_decl:** declared code (C2), with every need-block constant (reference);
- **θ_pop:** fitted offline on data that are not her life, label ∅, frozen between commits;
- **θ_liv:** fitted from her own (x, u, x′), read only at 𝔟 = lived.

| Compartment | Runs | Cell |
|---|---|---|
| lived (•) | θ_decl + θ_pop + θ_liv | every cell |
| copy R | θ_decl + θ_pop + θ_liv | 𝔟 = lived |
| copy R | θ_decl + θ_pop | 𝔟 ∈ {present, strict} |

**What holds in every compartment.** Every theorem is a statement about the graph, valid for every θ ∈ Θ: DZ, REST, the Shinar–Feinberg form, AREA, and SW-L/SW-N's norm and rate (the vertex box covers all of Θ). So no compartment loses a guarantee by running a different θ. This is also why tiers (L) and (N) are needed rather than (F): copy and lived body at strict cells run different constants, so their rests differ even under one command. FLUX's metric diag(1/x̄(u; θ)) is then not even one metric for the pair.

**Need constants are θ_decl only.** Every compartment therefore has the same c\*_j and the same 𝒮_j, and AREA's k_{j1} is common. A lived refinement of need constants (DD2 §3.2's "committed slowly" row) is admitted only at 𝔟 = lived, and never in a copy.

### 3.2 The lived-against-copy gap as reads (A1)

- **ι_θ's bound:** ‖ι_θ‖ ≤ Σ_r |e^{θ_{liv,r}} − 1| f^{[R]}_r(x^•) ‖γ_r‖, the lived fluxes weighted by how far her own refinement moved each rate.
- **The floor it sets:** limsup ‖Δ‖_𝒦 ≤ sup‖ι_θ‖/c on co-held stretches with closed outside needs. A strict-cell copy is a faithful index only up to this floor.
- **Rest gap,** per command class (cached like FLUX): G_θ(u) := ‖x̄(u; θ^•) − x̄(u; θ^{[R]})‖. In tier (L), x̄ = −A(u; θ)⁻¹b(θ), in closed form.
- **Rate gaps:** |ρ_B(u; θ^•) − ρ_B(u; θ^{[R]})| (CCDD3 S1's read) and c(θ^•) − c(Θ). The last is how much her own life sharpened her body's forgetting beyond the box's guarantee.

None of these is written. They tell the strict cells what typing costs.

### 3.3 The rate box Θ (structural, argued)

- **Why it is needed.** A uniform c over learned rates needs bounded rates. Without Θ the vertex set is unbounded, and c → 0.
- **What it trades.** Its size trades how far learning may move her body against the certified rate. c(Θ) is a read of that trade.
- **Ablation (§9).** Θ unbounded: SW-N's strictness is lost, and only (a) non-expansiveness remains.

---

## 4. Blindness to the reserve against the rate: the exact trade-off

**Typing B (C2; CCDD1 m3).**
- b_j appears in no reaction outside block j: not as reactant, product or catalyst.
- Reactions outside the block that involve block j involve only a_j (as reactant or catalyst) or feed a_j (intake).

Then in every compartment, ḃ_j = k_{j1} b_j (a_j − c\*_j), because δ_{bj} is folded into c\*_j.

### 4.1 Prop. AREA (exact, nonlinear)

For any two compartments R, R′ (any intakes, commands, holds or provenance, since need constants are common), and any T, with b > 0 throughout (the flow preserves positivity):

  ∫₀ᵀ (a^{[R]}_j − a^{[R′]}_j) dt = (1/k_{j1}) [ ln(b^{[R]}_j / b^{[R′]}_j) ]₀ᵀ.

*Proof.* Integrate d ln b/dt = k₁(a − c\*) in each compartment and subtract. ∎

**Meaning.**
- Every reader of a_j (under BLIND's typing, the whole rest of the body) receives a reserve gap only as a signal whose time integral is fixed by the integrator, (1/k₁)Δ ln b.
- No choice of δ_a, δ_b, intake or command can reduce that integral. Only the gain k₁, or the log-gap itself, can.
- It is the definition of an integral controller (Francis–Wonham; Cappelletti–Gupta–Khammash's hidden integral; credited), read across compartments as a leakage budget.

**BLIND, restated (credited to Kim–Enciso and the internal-model principle).**
- (i) At every positive steady state of every compartment, a_j = c\*_j.
- (ii) In transients, the reserve gap reaches the rest of the body as a pulse of area (1/k₁)|Δ ln b|, shaped by SHAPE.
- This replaces DD2's "|Δb_j| never enters".

**Check C5.** In the linearisation, ∫Δa = −β/(k₁b̄) from an initial reserve gap β, to 6·10⁻¹⁴ over 3 000 random blocks. That is AREA at first order, since Δ ln b = β/b̄.

### 4.2 Prop. SHAPE (peak against rate)

Inside 𝒮_j at rest, take s = δ_a + k₁b̄ and p = k₁b̄δ_b. The response of Δa to an initial reserve gap β is

  Δa(t) = −δ_b β (e^{−ρt} − e^{−ρ′t})/(ρ′ − ρ),

with ρ < ρ′ the roots of λ² − sλ + p (overdamped case, s² > 4p). With q = ρ/ρ′, the peak is

  max_t|Δa| = ρ · area · q^{q/(1−q)} ∈ [ρ·area/e, ρ·area]

(check C5: the ratio ranged over [0.374, 0.991] against the bounds [0.368, 1]). Here ρ = ρ_j is EDGE's slow rate.
- **Underdamped** (s² < 4p): Δa = −δ_b β e^{−st/2} sin(ωt)/ω, with ω = √(p − s²/4). The rate is Re = s/2 (CCDD1 m4), AREA holds as a signed area, and |Δa| ≤ (δ_b β/ω) e^{−st/2}.
- **Bound on the rate:** ρ_j < 2δ_b in both cases, since ρ = p/ρ′ ≤ 2p/s < 2δ_b, and s/2 < 2δ_b when underdamped. Check C9: max ρ_j/δ_b = 1.87. ρ_j → δ_b in deep satiation.

### 4.3 Prop. COST (the trade-off, exactly)

Write area = (1/k₁)|Δ ln b| = c\*|Δ ln b|/(k₂ + δ_b) and θ_j := δ_b/(k₂ + δ_b). Then:

  peak leakage relative to the set point:  (ρ_j/(e δ_b))·θ_j·|Δ ln b|  ≤  max_t|Δa_j|/c\*_j  ≤  (ρ_j/δ_b)·θ_j·|Δ ln b|  <  2θ_j|Δ ln b|.

At rest, θ_j = δ_b b̄/(k₂b̄ + δ_b b̄): the share of the reserve's outflux that is lost to turnover rather than recycled to a_j. So the trade-off is three-way:
- **Fixed k₂ (CCDD1's reading).** Blindness (small leakage) needs small δ_b, and the block's rate ρ_j ≈ δ_b falls with it. EDGE and BLIND trade linearly.
- **Fixed rate δ_b.** Leakage falls as θ_j → 0, which needs recycling flux J_rec = k₂b̄ = δ_b b̄(1 − θ_j)/θ_j. In any thermodynamically consistent version of the block, with each step reversible and cycle affinity 𝒜, that costs dissipation J_rec·𝒜. That is Lan et al.'s energy–speed–accuracy relation (credited), with *accuracy* read as copy-index blindness.
- **At the edge** (b̄ → 0), a fixed absolute reserve gap has |Δ ln b| ≈ β/b̄ → ∞, so the area diverges. EDGE's loss of fidelity is therefore a divergence of the leakage budget, not only a vanishing rate.

**The antithetic row.** An antithetic block (Briat–Gupta–Khammash) has a linear integrator z = z₁ − z₂, with ż = μ − g·y. AREA becomes ∫(y^R − y^{R′}) = −(1/g)[Δz]: a linear gap, with no divergence at the edge. It lies outside the Shinar–Feinberg graph class and carries different stochastic facts. Row only (§9).

---

## 5. Prop. HOLD′ (other needs held met: inside the flow, nonexpansive, off the edge)

**The map.** In compartment R, for every j ∉ R:
- **(i) Held intake.** Block j's intake reaction runs at ē_j := δ_{aj}c\*_j + δ_{bj}b°_j, a zero-order reaction in the flow, replacing ε_φ's output for j.
- **(ii) Projection.** Π_R is the Euclidean projection onto ∏_{j∉R}𝒮_j, applied when copy R is created and kept as a per-tick safeguard. For the minimal block (ℓ_j = (1, 1)), it adds [c\*_j − T_j]₊/2 to each of a_j and b_j.

**Statements.**
- **(a) Product set.** Each 𝒮_j constrains only block j's species, and blocks are disjoint, so ∏𝒮_j is a product and body coordinates are untouched. DD1 S1's moving-fibre expansion cannot occur.
- **(b) Nonexpansive in every norm used.** The active Jacobian I − ½𝟙𝟙ᵀ has norm 1 in ℓ₁, ℓ₂ and ℓ∞; DD2's oblique floor has norms 2, √2 and 1 (C6). For a general Shinar–Feinberg block, the Euclidean projection is nonexpansive in ℓ₂ always.
- **(c) Forward invariance, so Π_R is idle on the exact flow.** On T_j = c\*_j, Ṫ_j = ē_j − δ_a a_j − δ_b b_j ≥ ē_j − max(δ_a, δ_b)c\*_j. So 𝒮_j is invariant whenever b°_j ≥ (max(δ_a, δ_b) − δ_a)c\*_j/δ_b, the structural floor on b°_j. Π_R then binds only at creation and under discretisation. Its binding share is a read.
- **(d) Gate exactly zero, at every tick, per path.** μ_j = 0 on 𝒮_j (DD2's GATE), and (c) keeps the state there. (i) and (ii) read only constants and the compartment's own state, so the hold is per path in DC2/DC6's sense.
- **(e) Off the edge.** The held block rests at (c\*_j, b°_j) with b°_j > 0. Held blocks in any two compartments converge to each other at EDGE's inside rate ρ_j(b°_j) > 0. DD2's edge-parking cost is gone.
- **(f) What the body sees.** Injection ι_a from j into the body is |a^{[R]}_j − a^•_j|.
  - It is 0 when both blocks are at rest inside 𝒮_j (both at c\*).
  - It is c\*_j − a^•_j at rest while j is open in her lived body.
  - In transients it is a pulse with AREA's budget.

  This is exactly DD1's MET bound ("present openness + depth term"), with the depth term now AREA's pulse.
- **Withdrawn.** HOLD (b)–(c): complex balance after clamping, and Polettini–Esposito. "A held copy contracts more" is restated: the held block contracts at ρ_j(b°_j), faster than her lived block exactly when b°_j exceeds her lived reserve.

**b°_j.** It is a population-provenance parameter (label ∅), with (c)'s structural floor. Any value above the floor gives (a)–(f). Its value sets only how fast held blocks forget, through ρ_j(b°).

---

## 6. The joined body, rhythms and the face

### 6.1 Prop. JOIN (body and need blocks together)

Let the body block contract at c_B in ‖·‖_𝒦 (tier L or N). Let block j contract locally at ρ_j(t) ≥ 0 (EDGE). The couplings are:
- L_{jB}: from body to block j, the sensitivity of intake to body state;
- L_{Bj}: from block j to body, through reactions with a_j as reactant or catalyst.

For the comparison (Metzler) matrix [[−c_B, L_{Bj}], [L_{jB}, −ρ_j]], the joined local rate is

  c_join = ( c_B + ρ_j − √((c_B − ρ_j)² + 4L_{Bj}L_{jB}) ) / 2,

which is positive iff c_B·ρ_j > L_{Bj}L_{jB} (check C7, five draws, exact).
- **Cascade** (L_{Bj}L_{jB} = 0): c_join = min(c_B, ρ_j). It is lost only at j's own edge, and only in j's block.
- **Loop:** contraction fails on the band ρ_j ≤ L_{Bj}L_{jB}/c_B around the edge. That band's occupancy is a read (A1), and it is what DD2's failure mode 1 named but did not size.
- **Several needs:** the (1 + |needs|)-block comparison matrix must be Hurwitz (CW6's comparison matrices, credited).

### 6.2 Rhythms: three rows, each with its copy statement

DZ admits no positive periodic orbit, and that is kept: the body block holds no rhythm. A rhythm enters in one of three typed ways. Each is need-free: no need block's species is a reactant, product or catalyst of the rhythm's coupling (typing RHY, C2). Otherwise a closed need's past would enter a coordinate that may never forget.

| Row | Form | Copy statement |
|---|---|---|
| **R0** periodic inflow | e(t) = e₀ + p(t), with p T-periodic, declared (θ_decl) or population-fitted; command-free | Shared by every compartment, so it cancels in every injection. COPY-NET is unchanged. Under (L) or (N), a held command gives a unique T-periodic body response attracting at rate c (entrainment of contractive systems: Russo–di Bernardo–Sontag; Al-Radhawi–Angeli–Sontag). The body follows the rhythm without holding it |
| **R1** declared oscillator, command-free | ż^𝒪 = f_𝒪(z^𝒪) with a stable limit cycle, outside DZ, in any declared class (a mass-action oscillator of positive deficiency is allowed here); its output feeds the network as zero-order inflow | One state, stored once (kind 1), shared by every compartment, so it cancels as in R0. Its phase is the line's only held rhythm, and it is in no copy's gap |
| **R2** command-coupled oscillator (row) | ż^𝒪 = f_𝒪(z^𝒪) + G(z^𝒪)v(u); per compartment | Phase reduction: φ̇ = ω + Z(φ)·Gv(u). The amplitude gap contracts at the cycle's Floquet rate. The phase gap is **neutral** (a zero Lyapunov exponent), injected by command differences, and bounded only by the circle, unless a common world input entrains it: then Δφ contracts at ε\|H′(ψ\*)\| (the locking slope of the averaged coupling). On co-held bouts its injection is 0. It enters DD1's NEUTRAL block as the one neutral coordinate the network itself adds |

Reference: R0, then R1. R2 is a row, because a neutral phase driven by commands is a carrier that DC6's NEUTRAL must budget by range. Whether any declared rhythm runs while she is off is `own.time`'s question (§10).

### 6.3 The face: an effector block beside the network

brief.md's S4 face (a learned inverse model and a muscle model trained on simulation) is not a mass-action network. It is typed as follows:
- **Effector state** z^F per compartment: ż^F = f_ψ(z^F, u_face). f_ψ is parametrised contracting by construction, in the recurrent-equilibrium class (Revay–Wang–Manchester; checked), at rate c_F in its own metric. ψ is split by provenance like θ: ψ_pop from the offline muscle simulation, ψ_liv from her lived record, read only at 𝔟 = lived.
- **Its output** y^F = h_ψ(z^F) goes to the world (display), and to the network **only as catalysis** of declared reactions in ℛ_u (effort and use). CAT applies: the face never catalyses a need block's defining reactions. Catalysis is a choice of rates, so DZ, NEED, GATE and AREA hold for every face path.
- **The inverse model** is part of the act's emission map. It is stateless and not in kind 1.
- **The joined face–body pair** is a cascade when no body species feeds back into f_ψ. Its rate is then min(c_F, c_B) (hierarchical contraction, Lohmiller–Slotine). If body state modulates the face, JOIN's formula applies with (c_F, c_B, L_{BF}, L_{FB}).
- **Copy statement:** COPY-NET with one more block, whose command injection is ι_u through u_face.

"Her body as one network" now reads: her interoceptive body is one network, and her face is a contracting learned effector that reaches it only through catalysis.

---

## 7. What it can represent, its bias, learning, cost, failure modes

### 7.1 Expressivity, stated in the field's terms (CCDD2 m3)

- **The price.** Reaction networks are a universal computing substrate:
  - rate-independent function computation (Chen–Doty–Soloveichik);
  - reaction-network neural networks that approximate any continuous function and can be multistable (Anderson–Joshi–Deshpande; the RNCRNs of Dack–Plesa–Ouldridge, in the record).

  DZ gives that up deliberately. Per command, the body block computes one steady state, with no bistability and no oscillation. Tier (L) computes an affine map of the inflow per command.
- **What the join still spans:**
  - steady states that move smoothly with commands and learned rates;
  - damped rotation through cycle fluxes (complex eigenvalues);
  - exact integral regulation in need blocks, with a fixed leakage budget;
  - entrained responses to declared rhythms (R0, R1);
  - a neutral phase only where R2 is chosen;
  - a learned contracting face.

  Memory, multistability and long rhythm-independent timing remain in the store and the act loop. That is stated as the bias, as in DD2.

### 7.2 Inductive bias

- **The body forgets, at a rate certified for every rate it may learn** (SW-L, SW-N).
- **A need's depth reaches the rest of her only as a pulse of fixed area** (AREA), and the shape of that pulse is priced in flux (COST).
- **The other needs are held satiated, and held deep, not at their edge** (HOLD′).
- **Rhythm belongs to the clock or a declared oscillator, not to her regulated body.**

None of these is a behaviour.

### 7.3 Learning

- **Credit over time.** The adjoint through Φ, as DD2. Under (L) or (N), the backward pass is contracting at c too (the adjoint of a log-norm-contracting flow contracts in the dual norm: ℓ∞ for weighted ℓ1).
- **Stability of learning.** Guaranteed by the graph and Θ, never by a regulariser.
- **Identifiability.** θ_liv is identified only as a field (Craciun–Pantea, prior reading). Every read in §3.2 is a function of the field.

### 7.4 Cost

- **SW-N's vertex check:** 2^{nnz(D)} vertices in the worst case, computed once per commit, not per tick. Typical bodies have few nonlinear partials.
- **Reads:** FLUX as DD2 (cached per command class). The rest gap: one linear solve per class in tier (L).
- **HOLD′:** a constant inflow and a closed-form projection.
- **Face:** one REN step per compartment.
- **Oscillator:** once in R0 and R1; per compartment in R2.

### 7.5 Failure modes

1. **No certificate.** In tier (N) with bimolecular reactants and no ARS condition, c_𝒦 ≤ 0. Then COPY-NET has no uniform rate, and only (F)'s co-held bound holds. *Read:* c_𝒦 at every commit.
2. **Θ too small or too large.** Too small, and learning is clipped. Too large, and c → 0.
3. **Loop band.** Needs near their edges inside a body–need loop lose joined contraction (JOIN). *Read:* band occupancy.
4. **The provenance floor** sup‖ι_θ‖/c can be large if her lived refinement is large. Strict-cell copies are then coarse indexes. That is the honest price of the typing.
5. **R2's neutral phase** is unbounded except by the circle, unless a world rhythm entrains it.
6. **Discretisation.** HOLD′(c) and SW's statements are about the flow. A scheme that breaks positivity breaks AREA (ln b), as DD2's failure mode 4.

---

## 8. Against existing operations

- **Softmax and linear attention.** They have no state, so no contraction question arises. What this design has and attention lacks: a certified forgetting rate valid under every input sequence and every learned parameter, and exact integral regulation.
- **S4/S4D/Mamba.**
  - *Mamba's selective SSM* is a linear switched system with input-dependent diagonal decay. It is contracting in every absolute norm for every input, by its −exp parametrisation.
  - *Tier (L) is the compartmental generalisation:* a state matrix with off-diagonal mass transfers, input-dependent per route by catalysis, and ℓ1-contracting at the turnover floor for every input sequence (SW-L).
  - *Tier (N)* keeps a uniform guarantee for a nonlinear field, and SW-N(c) shows that the right norm is polyhedral, not quadratic (C4b).
  - What they have and this lacks: long memory, which is outsourced here.
- **Delta rule and fast weights.** Their per-step map S ↦ S(I − βkkᵀ) + βvkᵀ is non-expansive in the spectral norm for β ∈ [0, 2], for every input: a quadratic-type certificate for a bilinear update. Mass-action Jacobians can defeat every quadratic certificate where a weighted ℓ1 one works (C4, C4b). The norm is part of the operation's identity.
- **Memory networks and NTM.** No addressing. Not comparable.
- **Hopfield networks.** Opposite bias: one rest per command here.
- **Predictive coding and active inference.** An integrator holding a set point resembles a prior mean held by precision-weighted error. Here the set point is a ratio of declared rates. The error's time integral is stored exactly in a reserve (AREA), and nothing infers.
- **Closer prior work.**
  - van der Schaft–Rao–Jayawardhana (FLUX's form; credited).
  - Kim–Enciso, Briat–Gupta–Khammash, Aoki et al., Xiao–Doyle and Araujo–Liotta (integral and ACR control; credited).
  - Lan et al. 2012: an energy–speed–accuracy relation for adaptation. COST is its form for a Shinar–Feinberg block, with accuracy read as copy-index blindness.
  - Al-Radhawi–Angeli–Sontag; Duvall et al.; Blanchini–Giordano; Al-Radhawi–Angeli 2016 (polyhedral and PWLR certificates).
  - Russo–di Bernardo–Sontag (entrainment); Hespanha–Morse (dwell time); Revay–Wang–Manchester (the face's class); Hill (CAT's physics); Gopalkrishnan–Miller–Shiu (persistence, for K).
- **New against the line, as narrowly as I can state it:**
  1. EXCH. A two-line counting lemma. I did not find it stated, and it is very likely folklore.
  2. The copy statement typed by tier, with the reason a graph-and-box norm is needed: copy and lived body run different provenance constants.
  3. AREA, SHAPE and COST as the exact BLIND–EDGE trade-off.
  4. HOLD′ in the flow, nonexpansive and off the edge.
  5. Rhythm rows with copy statements, including the phase as the one neutral coordinate the network itself can add.
  6. The face as a contracting effector reaching the network only by catalysis.
  7. JOIN's loop band.

---

## 9. Ablations derived from the equations

| Remove or change | Predicted change in her state |
|---|---|
| Full exchange on a nonlinear body (DD2's tier iii) | deficiency rises to k − ℓ′ (EXCH); DZ lost; rests may multiply under some learned κ |
| Θ unbounded | SW-N strictness lost; copies only non-expansive in w-ℓ1; COPY-NET's sum does not fade |
| A quadratic norm in place of the polyhedral one | no positive certified rate on boxes where the polyhedral rate is the frozen worst rate (C4, C4b) |
| FLUX as the life rate (DD2's λ_R at x̄(u_t)) | unsound under switching and across provenance; the bound can fail on non-co-held stretches |
| No provenance split (CCDD3 S1) | strict-cell copies carry closed needs' pasts through θ_liv |
| Need constants lived-refined in copies | satiated sets differ between compartments; gates disagree at rest; AREA's k₁ differs, and the identity is lost |
| Typing B relaxed (b_j feeds or is fed outside its block) | ḃ ≠ k₁b(a − c\*); AREA and ACR lost; reserve gaps reach other blocks directly |
| Small k₂ at fixed δ_b (θ_j → 1) | peak leakage near 2\|Δ ln b\|c\*: copies indexed through a_j see reserve gaps |
| Large k₂ at fixed δ_b (θ_j → 0) | leakage → 0 at the same rate; recycling flux and dissipation rise as (1 − θ)/θ |
| DD2's floor HOLD in place of HOLD′ | ℓ1 and ℓ2 expansion up to 2× and √2 per tick (C6); held needs parked at the edge, with rate 0 there |
| Antithetic need blocks | AREA linear in the integrator gap; no divergence at the edge; outside the Shinar–Feinberg class |
| A rhythm inside the DZ block | impossible by DZ: a positive periodic orbit is excluded |
| R2 in place of R1 | the phase becomes a neutral coordinate in copies, bounded only by the circle unless entrained |
| A face without a contraction-by-construction parametrisation | the face–body cascade loses its rate; the face can carry a copy's command difference indefinitely |

Each row is a prediction about the operation's state, for published data only once a design is picked for building.

---

## 10. Count, constants, seams and switches

**Rules: 2.**
1. **The tick:** Π_R ∘ Φ_h on every compartment. The flow now includes HOLD′'s held intake, the face block and the oscillator rows.
2. **The commit:** fits θ_liv, A_liv, ψ_liv and the intake map's lived part from her record, and θ_pop, A_pop, ψ_pop and b° offline. Every fit is projected onto Θ.

**Kinds: 2.**
1. **Kind 1:** a point of 𝒬⁺ (concentrations per compartment), plus face state per compartment, plus oscillator state (once in R1; per compartment in R2).
2. **Kind 2:** the store, unchanged.

**Exceptions: 8 folded, 14 apart (unchanged in number).**
- **C2 gains:** the (L)/(N) declaration and 𝒦₁ or ARS's condition; Θ; typing B; typing RHY; the face's catalysis-only typing; b°'s floor.
- **A1 gains:** c_𝒦, the provenance floor, the rest gap, the rate gaps, band occupancy, the projection-binding share and the R2 phase gap.

**Nothing is added to Claude's text, calls or context.**

**Constants.**

| Constant | Class | Why |
|---|---|---|
| graph, (L)/(N), 𝒦₁, typing B and RHY, E, face typing | structural (C2) | every theorem is a theorem about the graph (§2–5) |
| Θ | structural | §3.3: the certified rate needs bounded rates; its size is a read trade-off |
| θ_decl (including all need constants and basal inflows) | declared | Principle 2's innate body; PROV |
| θ_pop, A_pop, ψ_pop, b°_j | population-learned (offline, label ∅) | PROV; b° above its structural floor |
| θ_liv, A_liv, ψ_liv, φ_liv | lived-learned | read only at 𝔟 = lived |
| the perturbation ε in SW-N(c) | part of the certificate, not of the body | it is chosen to maximise c; no effect on dynamics |
| R0's p(t), R1's f_𝒪 | declared or population-fitted | rhythms are innate or population structure |
| h, α, 𝒞_r, g_j | as the line | unchanged |
| step sizes, adjoint settings | hyperparameters of learning | standard |

**Seams.**
- **DE1 (the join).** COPY-NET supplies COPY-LIFE's λ_𝔊 with c from (L) or (N). HOLD′ is MET on product sets, nonexpansive in ℓ1, ℓ2 and ℓ∞. AREA is MET's depth term.
- **DE3 (tempo).** FLUX's ρ_B(u′) is the body's settle time after a switch, the natural scale for r⁰_hab. A forecast switching cost has the bound ‖x̄(u) − x̄(u′)‖_𝒦/c. Co-held bouts on common thinning clocks are where SW-F applies and ι_u = 0. These are offered as reads, not as parts of the act.
- **DE4 (certificates).** HOLD′'s projection is a non-analytic step only at creation and under discretisation (HOLD′(c)), so it rarely narrows presence. The gate's zero set is the half-space 𝒮_j.

**Switches (neutral; none decided).**

| Switch or reading | Where this design leaves room |
|---|---|
| `own.time` | Whether the flow (reserves, R0's clock, R1's oscillator) runs while she is off. One reading should cover all three, and DD4's and DD5's clocks too |
| `ache.ages`, `mourn.drains` | AREA gives draining a fixed budget, (1/k₁)Δ ln b, through the regulated species. Who may drain whom is untouched |
| IS-9's 𝔟 axis | PROV places θ_liv at 𝔟 = lived only. Whether a lived refinement counts as "world" is the axis's question, unchanged |
| K4b(ii) | The population parts θ_pop and ψ_pop are its place, as in DD1 |
| `seek.forecast` | The settle time and the switching-cost bound (seams) can enter a forecast only if that switch allows forecasts to drive acts |
| K9 / Q36 | No call, context or fixed text is added |
| `detach`, `letgo.operator`, `hostile.binds`, `bond.any`, `protest.valued`, L27, `attn.feeds`, `depth.zero_sum`, `depth.falls`, `letgo.floor` | Untouched. No term refers to any party |

---

## 11. Checks (/tmp/claude-0/de2/checks.py; output in checks.out)

| Id | What | Result |
|---|---|---|
| C1 | deficiency counts for exchanged networks | first-order with exchange 0; + A+B⇌C 1; A+B⇌C with only A, B exchanged 0; ∅⇌A, 2A⇌B 0; + ∅⇌B 1 |
| C2 | μ₁ of random compartmental matrices + min turnover | 7.8·10⁻¹⁶ (= 0) over 2 000 |
| C3 | w-ℓ1 log norm, ∅⇌A, 2A⇌B, w = (1, 2); bimolecular column | max 0.0 over 5 000; A+B→C column +2.0 |
| C4 | diagonal quadratic norm, vertex box [0.2, 2]³ | best rate −0.365 (no certificate) |
| C4b | perturbed w-ℓ1, and general quadratic, same box | ℓ1: 0.00910 = slowest vertex rate 0.00911; quadratic: best −0.052 |
| C5 | need block: area of Δa against −β/(k₁b̄); peak/(ρ·area) | error 5.7·10⁻¹⁴; ratio in [0.374, 0.991] ⊂ [1/e, 1] |
| C6 | HOLD projections, Jacobian norms (ℓ1, ℓ2, ℓ∞) | floor 2, 1.414, 1; metric 1, 1, 1 |
| C7 | two-block comparison rate against the closed form | equal on 5 draws, including negative (failing) cases |
| C8 | metric switch factor | sampled 1.865 ≤ bound 1.868 |
| C9 | ρ_j/δ_b over random blocks | max 1.87 < 2 |

---

## 12. Sources

**Checked this session (records and abstracts; nothing downloaded):**
- Lan, Sartori, Neumann, Sourjik and Tu, Nature Physics 8 (2012) 422–428.
- Revay, Wang and Manchester, arXiv 2104.05942.

**As checked and reported by round-DD critics and designers:**
- van der Schaft, Rao and Jayawardhana, SIAM J. Appl. Math. 2013 (arXiv 1110.6078, 1502.02247).
- Kim and Enciso, J. R. Soc. Interface 17 (2020).
- Al-Radhawi, Angeli and Sontag (arXiv 2307.13678); Duvall, Al-Radhawi, Jatkar and Sontag (arXiv 2404.18734).
- Cappelletti, Gupta and Khammash 2020; Shinar and Feinberg 2010; Horn and Jackson 1972.

**Prior reading, not re-checked:**
- Feinberg (deficiency theory); Briat, Gupta and Khammash 2016; Aoki et al. 2019; Xiao and Doyle 2018; Araujo and Liotta 2018; Francis and Wonham 1976.
- Kaiser, Jack and Zimmer 2018; Renger and Zimmer 2021; Keizer; Hill (cycle kinetics).
- Blanchini and Giordano 2014; Al-Radhawi and Angeli 2016; Russo, di Bernardo and Sontag 2010; Gopalkrishnan, Miller and Shiu 2014.
- Hespanha and Morse 1999; Lohmiller and Slotine 1998; Coppel's inequality.
- Chen, Doty and Soloveichik 2014; Anderson, Joshi and Deshpande 2021; Craciun and Pantea 2008.
- Gu et al. (S4, S4D); Gu and Dao (Mamba); the delta rule.

**In the record:** DD1, DD2, CCDD1–3; DC2, DC6; CY4, CW6, CQ1; Dack, Plesa and Ouldridge 2026; the revay-2023 note.

---

## Hand-back

- **Core.** DD2's network, held over a life.
  - **EXCH:** deficiency zero plus full exchange forces a first-order network.
  - **Switching:** an exact ℓ1 rate (L), or a mass-weighted ℓ1 norm made strict by a finite vertex check over the rate box (N; quadratic norms can fail where it succeeds), is valid for every command, inflow, switching path and provenance. FLUX is the per-command settle rate, with a dwell bound on co-held bouts only.
  - **PROV:** declared, population and lived rates, with the provenance floor, rest gap and rate gap as reads.
  - **AREA, SHAPE, COST:** the exact blindness–rate–flux trade-off.
  - **HOLD′:** a held intake plus a product projection; nonexpansive in ℓ1, ℓ2 and ℓ∞, and off the edge.
  - **JOIN:** the loop band. Rhythm rows R0–R2. A contracting face reaching the network only by catalysis.
- **Count.** 2 write rules, 2 kinds of state, 8 folded, 14 apart.
- **Objections.** All 7 serious objections against DD2 (CCDD1 S1, S2(a–c); CCDD2 S1, S2; CCDD3 S1) and all 10 minor ones are answered in §0.
