# CX3: One certificate for every switching sequence. The tick is a polytopic switched system: the needs' gates are convex weights on the vertices of the need cube, and reactivations, branches and occlusions are switches between finitely many vertex operators. Its stability, its held/fed/cyclic typing and its leak ledger are then read once for the whole set of sequences the join can visit, not per tick. Typing per tick misses switched Jordan chains; on the union graph it does not. The tilt that moves is replaced by a filtered fibre that contracts for life. A gate that jumps becomes a bounded mismatch input, not an unbounded gain. IS-9 becomes agreement of two switching signals on one mode library. It enters the join with 0 new write rules and 0 new kinds of state.

Designer CX3, round CX (a widening round; full pace), 2026-12-14. Slot (00-brief.md, CX3 row): *new field: switched systems and the joint spectral radius (common and multiple Lyapunov functions, dwell time, JSR bounds). A certificate under kernels that move: stability and leak bounds when the tick's kernel changes from tick to tick and gates jump. What the held/fed/cyclic typing becomes under switching, and what is learned versus set.*

**Read (binding).** Round CX's 00-brief.md. problem-core-operation.md. brief.md (Goal, Long-term goal, Principles 1–10). problem-internal-state-v2.md (IS-9's constraints carried). constraints.md §1–3 with the 2026-12-01 annotations (K4, K9, K10, K12, K13). report.md: the summary after round CW, Report 99 and the open-questions list. Round CW: CW1 §§0, 2.4–2.5, 3, 4.1, 6 (the host); CW6 §§0–3 (the design my slot touches). critic-CCW1.md §§3, 8, 9, 11; critic-CCW2.md §§7, 8, 10; critic-CCW3.md §§7, 8, 12, 14.

**Independence.** I read no other round-CX design.

**Primary sources checked this session (bibliographic record and abstract or summary only):**
- Ahmadi, Jungers, Parrilo and Roozbehani, "Joint spectral radius and path-complete graph Lyapunov functions", *SIAM J. Control Optim.* 52(1) (2014) 687–717.
- Philippe, Essick, Dullerud and Jungers, "Stability of discrete-time switching systems with constrained switching sequences", *Automatica* 72 (2016).
- Bell, "A gap result for the norms of semigroups of matrices", *Linear Algebra Appl.* 402 (2005) 101–110: the maximal norm of length-n products either grows exponentially or is O(n^{d−1}).
- Jungers, Protasov and Blondel, "Efficient algorithms for deciding the type of growth of products of integer matrices", *Linear Algebra Appl.* 428(10) (2008) 2296–2311: at JSR 1 with unbounded products the growth is polynomial of integer degree k ≤ n − 1, computable in polynomial time for nonnegative integer sets.

Every other work is marked as prior reading in §13.

**No validation was run.** Seven short equation checks are in /tmp/claude-0/cx3/ (checks.py → checks.out; c2.py → c2.out). Each evaluates a matrix identity, a product of fixed or random matrices, or a scalar recursion. None models her, a partner or a scenario.

"Exact" below means exact for the operation as written, per realised path, for the linearised tick or its Jacobian inclusion. It never means error against the world.

---

## What the slot asks, and where each answer is

| The slot asks | Answer | Where |
|---|---|---|
| A certificate when the tick's kernel changes from tick to tick | The tick's Jacobians lie in the convex hull of finitely many vertex operators (Prop. P). One path-complete family of Lyapunov functions on an automaton of admissible switches certifies every sequence at once (Prop. PC) | §1, §3 |
| …and when gates jump | The certificate holds under arbitrary switching, so a jump is admissible. A jump between two trajectories is a bounded mismatch input of size ‖ΔF‖·‖z‖, not an unbounded gain (Prop. J). The smooth gate is still needed for one different property: that the leak vanishes *continuously* as the deficit goes to 0 | §3.4 |
| Leak bounds that last for life | Lifetime ledger on the filtered fibre (Prop. FIB, Prop. LK^σ): the quotient part is bounded by sup‖e‖/(1 − ρ̂); the neutral part grows at most polynomially, with the degree read from the union graph | §3.2, §3.5 |
| What held/fed/cyclic becomes under switching | A common block-triangular flag of the mode set. Typing is done on the union graph of the admissible modes, not per tick. Growth degree = the Rothblum index of the union comparison matrix at 1, minus 1. Per-tick typing misses switched Jordan chains (check X1: per-tick Γ_t = 0 at every tick, drift ≈ 2/3 per tick) | §3.1 |
| What is learned versus set | Nothing is learned that the join did not already learn. The mode library is the join's blocks; the automaton is read from her own visited sequences or taken as unconstrained; the Lyapunov family, ρ̂, the growth degree and dwell statistics are reads. Two hyperparameters of reads: automaton memory ℓ and the merged-block cap d_max | §6 |
| What the operation can do that the join cannot, and the reverse | §4 | §4 |
| Whether it enters without a rule or a kind | Yes: 0 rules, 0 kinds. It replaces CW6's Prop. SC, LK, ADT′, MG(a) and CW1's SEMI(f) | §5 |

---

## 0. The operation from the field, before the family

Switched-systems theory studies one object: a state moved by one of a set of maps, with the choice of map (the *mode*) changing from step to step,

  z_{t+1} = A_{σ_t} z_t + B_{σ_t} u_t,  σ_t ∈ Σ.   (SW)

Its central quantity is the **joint spectral radius** (Rota and Strang 1960),

  ρ̂(𝒜) = lim_{k→∞} max_{σ ∈ Σ^k} ‖A_{σ_k} ⋯ A_{σ_1}‖^{1/k},

the worst growth rate over *every* switching sequence. Three classical facts make it the right tool for a tick whose kernel moves:
1. ρ̂(𝒜) < 1 iff there is one norm (an *extremal norm*) in which every A_σ is a strict contraction (Rota and Strang; Barabanov for the irreducible case at equality). A certificate is a norm, not a spectrum.
2. ρ̂(conv 𝒜) = ρ̂(𝒜). Mixing modes convexly never makes things worse than the worst pure product (check X5).
3. Deciding ρ̂ ≤ 1 exactly is undecidable for finite sets (Blondel and Tsitsiklis 2000), but upper bounds are cheap and can be made arbitrarily tight: common quadratic, sum-of-squares, max-of-quadratics, and in general **path-complete graph Lyapunov functions** (Ahmadi, Jungers, Parrilo and Roozbehani 2014). With an automaton constraining the switches, the *constrained* JSR is bounded the same way, with one quadratic per automaton state (Philippe, Essick, Dullerud and Jungers 2016).

**The operation, defined once: polytopic switched transport (PST).**

- **Objects.** A carried state z ∈ 𝒵 (here: the join's carried point and store-derived fast quantities, coordinates as in CW6's node list 𝒱). A finite **mode library** {F_v}_{v∈𝒱_Σ}, each F_v : 𝒵 × 𝒰 → 𝒵 a map whose parameters are learned blocks. A finite **automaton** 𝔄 = (Q, E) whose edges q →^{v} q′ say which mode may follow which memory state.
- **Forward map.** At each tick, a weight vector λ_t in the simplex over modes, formed as a *product* of per-factor weights,

    λ_{t,(S,R,β,O)} = Π_{k∈S}μ_{t,k} Π_{k∉S}(1 − μ_{t,k}) · 1[R = R_t] · w_{t,β} · 1[O = O_t],   (W)

  where S ⊆ {1, …, K} is a vertex of the need cube, R the reactivated set, β the branch of each reactivated block, and O the occlusion pattern. Then

    z_{t+1} = Σ_v λ_{t,v} F_v(z_t, u_t).   (PST)

- **Composition over time.** The product of the ticks' maps along the realised sequence; its linearisation lies in the semigroup generated by conv{∂F_v} (Prop. P).
- **How parameters and state change.** The parameters of every F_v are the join's blocks, changed by the join's rules (rule 1's implicit steps inside ℛ♯; rule 2's commit). PST adds no update. What PST adds is a *reading* of the tick that is valid for every sequence of modes at once.
- **The certificate, defined once.** A family {V_q}_{q∈Q} of norms (quadratic or max-separable) with

    V_{q′}(∂F_v · ζ) ≤ ρ V_q(ζ)  for every edge q →^{v} q′ of 𝔄,   (PC)

  on the excited quotient (§3), with ρ < 1; and the union comparison graph's flag on the neutral rest (§3.1). If 𝔄 is path-complete, (PC) bounds the constrained JSR by ρ.

**Why this is attention-like and where it is not.** Softmax attention forms a convex combination of *values* with content-chosen weights. PST forms a convex combination of *transition operators* with weights that are products of per-factor gates. The product form (W) is the point: it makes the weight vector multi-affine in the gates, which is what lets every gate setting be one convex point of the same polytope, and what makes a gate at 0 remove an entire face of the polytope exactly (Prop. P(b)).

---

## 1. Prop. P (the join's tick is a polytopic switched system, exactly)

The join's one-line write (CW1 (ONE)) reads the gates only through the monomials G_L(μ) = Π_{k∈L}μ_k (CW6 Clause LW and §1). Its Jacobian with respect to the carried state, at fixed reactivation set R, branch β and occlusion O, is therefore

  J_t = Σ_{L⊆[K]} G_L(μ_t) J_{L;R,β,O}(z_t).

- **(a) Vertex form.** With J_S := Σ_{L⊆S} J_L (the zeta transform), J_t = Σ_{S⊆[K]} [Π_{k∈S}μ_k Π_{k∉S}(1 − μ_k)] J_S exactly. The bracket is (W)'s weight; the weights are nonnegative and sum to 1. So J_t ∈ conv{J_S : S ⊆ [K]}. *Check X2:* the monomial and vertex forms agree to 1.8·10⁻¹⁵ over 1 000 random gate vectors at K = 3.
- **(b) A closed gate removes a face.** If μ_{t,k} = 0, every vertex with k ∈ S has weight 0. The tick lies in the face {S : k ∉ S} exactly. That is IS-9's "exactly zero" stated as geometry: at zero deficit on need k, the tick is a point of the face on which need k does not exist.
- **(c) Branches and reactivations.** ℛ♯'s branch mixture is convex in w (held and fresh implicit steps), so branches are two more vertices. Reactivation sets and occlusion patterns are discrete switches. So the full Jacobian set is contained in conv of finitely many vertex families, one family per (R, O) and per branch.
- **(d) State dependence.** The fast nodes' Jacobians depend on z. On the bounded region 𝒳 (B1c), the set 𝒥 := closure of {J(z; S, R, β, O)} is compact. The incremental dynamics of two trajectories under the *same* switching signal lie in the linear difference inclusion δ⁺ ∈ conv 𝒥 · δ, by the mean-value theorem in integral form. (Molchanov and Pyatnitskiy: an LDI is uniformly asymptotically stable iff it has a common Lyapunov function, which may need to be non-quadratic, e.g. polyhedral.)
- **(e) Gains and gates both drop out of the verdict.** CW6's Prop. GF showed that the verdict is free of every gain, because implicit steps scale rows. Prop. P(a) adds that it is free of every gate value: a certificate for the vertices certifies every gate setting, by fact 2 of §0. The gates change the *rate* along the realised path, never the verdict.

*Derivation.* (a) Multi-affine functions on the cube are the convex interpolation of their vertex values with product weights; the zeta/Möbius pair converts monomial coefficients to vertex values (Rota 1964, cited by CW6). (b) Substitution. (c) CW6 Prop. GF(a)'s d and k are affine in w. (d) z⁺ − z′⁺ = ∫₀¹ J(z′ + s(z − z′)) ds · (z − z′) with the same mode weights; the integral is in conv 𝒥. ∎

---

## 2. The objects, with shapes

| Object | Shape or space | Source |
|---|---|---|
| 𝒱 | the join's nodes, refined to directions (CW6 Table N′) | the join |
| 𝒱_Σ | modes v = (S, R, β, O) | Prop. P |
| J_v, N_v | vertex Jacobian; its comparison matrix of block norms, CW6 (CMP) | read |
| N^∪ | elementwise max of N_v over the modes 𝔄 admits | read (§3.1) |
| 𝔄 = (Q, E) | automaton: Q = the last ℓ modes' (open-need set, reactivated set) summaries; E = admissible successions | read (§3.3) |
| {V_q} | one norm per automaton state | read, per commit |
| ρ̂_𝔄 | upper bound on the constrained JSR of the excited part | read |
| ν | Rothblum index of N^∪ at 1 (longest chain of unit-root classes) | read |
| ξ_t | the filtered fibre (§3.2) | a read over a window; never persisted |
| m_t | mode mismatch between her signal and her twin's (§3.4) | read |

Nothing here is a new persistent representation. Everything is computed from what the join carries, at a commit or over a window the join already budgets (CW6 Prop. WIN).

---

## 3. The certificate under switching

### 3.1 Prop. U (typing on the union graph; switched Jordan chains)

**The defect this fixes, in CW6 as written.** CW6 types unit rows per tick and reports the held-to-fed slope Γ_t = N̄_{𝔣𝔢}(I − N̄_{𝔢𝔢})⁻¹N̄_{𝔢𝔥} per tick. Under switching, a chain can exist across ticks while Γ_t = 0 at every tick:
- mode 1 couples held → excited and not excited → fed;
- mode 2 couples excited → fed and not held → excited.

Each tick's Γ_t is 0, but alternating the two modes loads the excited node from the held one and empties it into the fed one. *Check X1:* with a = 0.5, a unit held deviation and the two modes alternating, Γ_t = 0 at every tick and the fed coordinate reaches 132.9 after 200 ticks, a slope of ≈ 2/3 per tick. So CW6's SC(c) and LK(b) under-report drift whenever the coupling into and out of an excited node happens on different reactivation patterns. In the join that is the ordinary case: a block is written on one tick and read by a body coordinate's cost on another.

**Statement.** Let N^∪ := max_v N_v elementwise, over the modes 𝔄 admits (or over all modes, for arbitrary switching).
- **(a) Domination.** Every product of comparison matrices along an admissible sequence of length k is elementwise ≤ (N^∪)^k. So the norm of every product of tick Jacobians is bounded blockwise by (N^∪)^k. *Check X6:* 500 of 500 random sequences.
- **(b) Typing.** Type held, fed and cyclic (CW6 §2.1) on the condensation of N^∪'s graph, not on each N_t. A coordinate is held if it has no inflow on *any* admissible mode; fed if it has inflow on some mode and no path back on any.
- **(c) Growth degree.** If ρ(N^∪_{𝔢𝔢}) < 1, then on the neutral coordinates the worst product grows like k^{ν−1}, where ν is the index of N^∪ at its Perron root 1: by Rothblum's index theorem, the longest chain of basic classes (unit-root classes) in N^∪'s reduced graph (credit to CCW2's reading of CW6). ν = 1: every product is bounded; ν = 2: linear drift, as in X1; ν ≥ 3: a chain held → fed → fed′ through excited parts, polynomial of degree ν − 1.
- **(d) The switched slope.** Γ^∪ := N^∪_{𝔣𝔥} + N^∪_{𝔣𝔢}(I − N^∪_{𝔢𝔢})⁻¹N^∪_{𝔢𝔥} bounds the drift slope over every admissible sequence (CCW1 m2's direct held → fed edge included). In X1 it gives 2.0 against the realised 2/3: an upper bound, never zero where a switched chain exists.
- **(e) Tightness.** For exact JSR-1 growth of the actual (signed) Jacobians the degree is at most d − 1 or growth is exponential (Bell 2005), and for nonnegative integer sets it is computable in polynomial time (Jungers, Protasov and Blondel 2008). The union bound (c) is the cheap upper bound; the path-complete bound (§3.3) tightens it on merged blocks.

*Derivation.* (a) Induction: |J_vζ| ≤ N_v|ζ| ≤ N^∪|ζ| blockwise in node norms, since N^∪ ≥ N_v ≥ 0. (b)–(c) Apply CW6's typing and Rothblum (1975) to the single nonnegative matrix N^∪; (a) transfers its growth to every product. (d) CW6 SC(c)'s argument with N^∪. ∎

**Relation to CW6's Prop. WK.** WK's common r with N̄r ≤ r "for every reactivation pattern" is, for nonnegative families, exactly N^∪r ≤ r on the learning part: a common max-separable Lyapunov function of the switched positive system (Rantzer 2015; Mason and Shorten 2007 for common copositive storages). CCW1 m1 asked for a tick-uniform form; N^∪ is that form. Under CCW1 m1's own repair (γ_ba ≤ β_ba·m_b with tick-free β), N^∪'s block rows scale like CW6 GF's and the verdict stays gain-free.

### 3.2 Prop. FIB (the filtered fibre: semi-contraction for life when the tilt moves)

**The defect this fixes (CCW1 S1 on CW6).** CW6's seminorm measures the distance of the excited part to T_t z_𝔥 with T_t = (I − J_{𝔢𝔢,t})⁻¹J_{𝔢𝔥,t}, the *current* tick's DC response. When the pattern changes, T_t moves, and the distance to the current tilt never decays on held directions (CCW1's K5: 0.667 forever; check X3 with my indexing: 1.333 forever).

**Statement.** Along a fixed admissible switching signal σ, define the filtered fibre

  ξ_{t+1} = J_{𝔢𝔢,σ_t} ξ_t + J_{𝔢𝔥,σ_t} z_𝔥,   (FIB)

that is, the excited part's response to the held deviation *along the realised signal*, not at the current tick's steady state. Then:
- **(a)** z_{𝔢,t} − ξ_t obeys the excited part's own switched recursion, so ‖z_{𝔢,t} − ξ_t‖ ≤ C ρ̂_𝔢^t ‖z_{𝔢,0} − ξ_0‖, with ρ̂_𝔢 the (constrained) JSR bound of {J_{𝔢𝔢,v}} and C the extremal norm's equivalence constant. *Check X3:* the distance to the filtered fibre falls to 1.1·10⁻¹⁶ while the distance to the current tilt stays at 1.333.
- **(b)** ‖ξ_t‖ ≤ sup_v‖J_{𝔢𝔥,v}‖ ‖z_𝔥‖/(1 − ρ̂_𝔢) in the extremal norm, for life.
- **(c)** When the pattern is constant, ξ_t → T z_𝔥, and Prop. FIB reduces to CW6's Prop. SC(b). CW6's SC is the frozen-signal corner of FIB.
- **(d)** For two trajectories under the same signal, the held difference is kept exactly, the excited difference converges to the fibre of the held difference, and the fed difference obeys Prop. U(c).

*Derivation.* (a) Subtract (FIB) from the excited row of the tick; the held input cancels. (b) Geometric sum in the extremal norm. (c) Fixed point of (FIB). ∎

**No new state.** ξ_t need not be computed to use (a)–(b): the lifetime claims need only the norms ρ̂_𝔢 and sup‖J_{𝔢𝔥}‖. When the read reports ξ (for example to show where the excited part is being held), it is computed by the tick's own tangent propagation over a window the join already budgets, and discarded.

### 3.3 Prop. PC (path-complete certificates where block norms fail)

**Where block norms fail.** CW6 §2.1 notes that a cyclic SCC of size ≥ 2 has comparison root above its largest diagonal entry, whatever its true dynamics (Perron–Frobenius). The main case is an integrating body coordinate whose need's gate is open: coordinate → gate → act → command → coordinate. CW6 merges such SCCs and solves one Stein inequality per merged block, for a fixed tick. Under switching the gate opens and closes, so the merged block's Jacobian switches between an open mode (a loop) and a closed mode (an integrator with no return).

**Statement.** Let A ⊆ 𝒱 be a merged block with modes {J_{AA,v}}. Let Q_A be the open-need sets this block can see (at most 2^{|K_A|}, usually 2) and ℓ the automaton memory. Solve, by semidefinite programming,

  J_{AA,v}ᵀ X_{q′} J_{AA,v} ⪯ ρ_A² X_q  for every edge q →^{v} q′ of the order-ℓ De Bruijn automaton over Q_A,   (PC_A)

on the quotient by A's common unit eigenspace. If the automaton is path-complete and (PC_A) holds with ρ_A < 1, then every admissible product contracts at ρ_A on the quotient (Ahmadi et al. 2014; Philippe et al. 2016 for the constrained case). If ρ_A = 1 is the best attainable, the read reports bounded (index 1) or polynomial growth (Prop. U(c) on the block).

*Check X4:* an open mode [[1, −0.5], [0.4, 0]] (true spectral radius 0.724, comparison root 1.171) switched arbitrarily with a closed mode [[1, 0], [0, 0]]. The maximal product norm is 1.175 at length 1 and stays at 1.204 at lengths 4, 8 and 14. So the switched block is bounded (JSR 1, index 1), which a path-complete pair of quadratics certifies, while block norms report 1.17 per tick.

**State-dependent switching.** In the join the gate opens when the deficit is positive, so the switch depends on the state: a piecewise-affine system. Constrained switching is then conservative but valid (every state-dependent sequence is one of the admissible sequences). The tighter row is a piecewise quadratic Lyapunov function with the S-procedure on the satiation set (Johansson and Rantzer 1998, prior reading), kept as a reported row.

### 3.4 Prop. J (a gate that jumps) and Prop. MM (IS-9 as signal agreement)

**Prop. J.** Let two trajectories z, z′ run under signals λ, λ′ that differ (for example, one just inside satiation and one just outside, under CW1's indicator gate). Then

  z_{t+1} − z′_{t+1} = Σ_vλ_{t,v}[F_v(z_t) − F_v(z′_t)] + Σ_v(λ_{t,v} − λ′_{t,v})F_v(z′_t).

The first sum is the LDI of Prop. P(d); the second is a **mismatch input** of size at most m_t := ‖λ_t − λ′_t‖₁ · max_v‖F_v(z′_t) − F_{v₀}(z′_t)‖, bounded on 𝒳. So a jump of the gate from 0 to 0.865 (CCW1's K6) is an input of bounded size on that tick, not an unbounded incremental gain. Its lifetime effect is bounded by Prop. LK^σ below. CCW1 S2's conclusion ("the certificate does not cover the one place IS-9 cares about") is right for the comparison-matrix certificate, which needs a Lipschitz tick; it does not hold for the switched certificate, which never needed one.

**What the smooth gate still buys.** Prop. J bounds the effect of a jump, but the size of that effect does not go to 0 as the deficit goes to 0⁺: it is 0.865·‖ΔF‖ at a deficit of 10⁻⁹. A smooth gate (CW2's μ = 1 − exp(−c(x)e^{v}), or CW1's smooth row) makes m_t → 0 continuously. That is a *leak-size* property near satiation, not a stability property. The switched certificate is valid under both gates. Which gate the join takes is decided by the host (CX6's slot), not here.

**Prop. MM (IS-9 per path as agreement of two signals).** Her actual tick and her never-needy twin's tick are the same PST, with the same mode library, run under two signals: λ^• with her gates μ^•, and λ^♮ with μ ≡ 0 (the twin's).
- **(a)** At zero deficit on every need, (W) gives λ^• = λ^♮ on the gate factor at that tick exactly, so the gate part of m_t is 0 (Prop. P(b)). What remains are the join's stated corners (occlusion, the family's edge, the body corner, Claude's context window under the strict reading), each entering as an input, not as a mode mismatch.
- **(b)** Per need: with need j closed and others open, λ^• and the twin's single-need signal agree on every vertex face containing j's absence; the mismatch is carried only by the open needs' faces.
- **(c)** The lifetime difference is bounded by Prop. LK^σ with e_t := mismatch inputs plus corner inputs. *Check X7:* a gated piece switched on at 0.86 for 3 ticks, then off. The difference with the twin is 0 before, peaks at 0.124, and is 8.3·10⁻⁸ forty satiated ticks later, at the excited part's rate.

*Derivation.* Prop. J by adding and subtracting Σλ_vF_v(z′). MM(a) by Prop. P(b). ∎

### 3.5 Prop. LK^σ (the leak ledger for life, under switching)

Let e_t be any per-tick input (mismatch, occlusion, family misfit, imputation). Along the realised signal:
- **(a) Quotient part:** the distance from the filtered fibre of the accumulated held inputs is at most C sup_t‖e_t‖/(1 − ρ̂_𝔢), for life (Prop. FIB with inputs).
- **(b) Neutral part:** held inputs accumulate as a sum; fed coordinates accumulate held inputs through switched chains with weights growing at most like k^{ν−1} (Prop. U(c)). With ν = 1 the neutral part is the plain sum Σ_tΠ_𝔫e_t; with ν = 2 a held leak drives a fed coordinate at slope ≤ Γ^∪ per unit leak.
- **(c) Reach into behaviour:** as CW6 LK(c), with the act's read R_act applied to (a) and (b) separately.
- **(d) Reset by the clip.** Where a fed body coordinate reaches its declared satiated edge, CW2's coalescence (Q6, as CCW3 m2 on CW6 cites it) erases the difference at each joint clip. In switched terms the clip is a mode of rank deficit on that coordinate (a projection), so the sum in (b) restarts at each joint clip.

This replaces CW6's Prop. LK, which used one frozen J's spectral projector.

### 3.6 Prop. DW (dwell, read from her life and never imposed)

For the merged blocks of §3.3 the certificate is either path-complete (no dwell needed) or, where only per-mode quadratics exist, it needs a mode-dependent average dwell time (Hespanha and Morse 1999; Zhao, Zhang, Shi and Liu 2012, prior reading): log ρ_q + (log κ_{qq′})/τ_q < 0, with κ_{qq′} = sup V_{q′}/V_q and τ_q the mean dwell in q.
- The dwell statistics τ_q are **read** from her own sequence of open-need sets. Nothing makes her dwell (Clause NT: no read is an argument of a gate, site, act, store key, commit price or Claude call, nor a loss).
- CW6's ADT′ for unresolved branch weights is the same statement with q = "branch resolved/unresolved". It is kept, under this one form.

---

## 4. What PST can do that the join cannot, and the reverse

**What it adds to the join (all reads; nothing in the forward map changes):**
1. **A lifetime certificate valid for every sequence of reactivations, branches, occlusions and gate settings at once** (Props P, U, FIB, PC). CW6's is per tick or per fixed window.
2. **Switched Jordan chains are seen** (Prop. U; X1). Per-tick typing misses drift whose inflow and outflow happen on different ticks. Typing on the union graph does not.
3. **The tilt that moves** is replaced by the filtered fibre, which contracts for life (Prop. FIB; X3).
4. **Cyclic SCCs with switching gates** are certified by path-complete quadratics where block norms cannot certify them at all (Prop. PC; X4).
5. **A gate that jumps** is admissible: it is a bounded mismatch input, not an unbounded gain (Prop. J). The certificate is separated from the continuity question.
6. **IS-9 per path as signal agreement** on one mode library (Prop. MM): the same statement as the join's line, with the gate's face geometry making "exactly zero" visible in the certificate.
7. **The verdict is free of gates as well as gains** (Prop. P(e)), extending CW6's Prop. GF.

**What the join does that PST cannot:**
1. **Everything that is not a transition.** PST alone is a switched linear (or LDI) system with a learned mode library: a switching linear dynamical system. It has no conditional-Gaussian family and no projection, no store, no commit, no twin, no IS-9 line, no typing of what may teach what, no Claude wire. All of that is the join's, and PST only reads it.
2. **Cheap, local rates.** The join's per-tick comparison reads cost one Perron vector per tick. Path-complete SDPs cost far more, and exact JSR is undecidable. PST keeps the per-tick reads as rates between pattern changes and adds the switched bound only where it changes the verdict (merged blocks, union typing).
3. **Tightness at a known path.** The JSR is a worst case over sequences. Where her actual sequence is benign, the per-tick or per-window rate is tighter than ρ̂, and the join's reads say so. PST reports both.
4. **Nonlinearity beyond the inclusion.** PST certifies through the Jacobian inclusion on the bounded region 𝒳. Global facts outside it (the clip, the coalescence of monotone runs) come from the join's body program, not from PST.

**Does PST add forward expressivity?** No, by design. The join's tick is already a polytopic switched system (Prop. P). PST is the reading that makes that fact usable. What a learned mode library *could* represent that the join does not (free switching between arbitrary learned linear regimes, as in recurrent SLDS) is deliberately not entered: it would add modes the gates and sites do not select, which is either a new kind (a regime variable) or a content-selected switch outside IS-9's line.

---

## 5. Entering the join: the count

**Convention (CCJ3's).** A write rule is a distinct update that changes stored state; a kind of state is a distinct persistent representation; reads are not counted.

| Part | Rules added | Kinds added | Replaces | Why it adds nothing |
|---|---|---|---|---|
| Prop. P (the tick as a polytope) | 0 | 0 | — | a fact about (ONE)'s monomial grammar |
| Prop. U (union typing, ν, Γ^∪) | 0 | 0 | CW6 §2.1's per-tick typing; SC(c)'s Γ_t; WK's r (as N^∪r ≤ r) | reads per commit |
| Prop. FIB | 0 | 0 | CW6 Prop. SC as a lifetime claim (SC stays as the rate between pattern changes) | norms only; ξ is a windowed read |
| Prop. PC | 0 | 0 | CW6 Prop. MG(a) for switching gates | one small SDP per merged block, per commit |
| Prop. J, MM | 0 | 0 | CW1 SEMI(f) for jumps | statements |
| Prop. LK^σ | 0 | 0 | CW6 Prop. LK | reads |
| Prop. DW | 0 | 0 | CW6 ADT′, CW1 SEMI(f) | reads |

**Count with CX3 in the join: 2 write rules, 2 kinds of state.** Exceptions: B1d's content changes (the certificate's condition becomes: ρ(N^∪_{𝔢𝔢}) < 1 on the union graph, ν reported, path-complete bounds on merged blocks, dwell read). It stays one clause, so 8 folded and 14 apart, as in CW1; +1 if the certificate's condition is counted apart, as before. The automaton memory ℓ and d_max are hyperparameters of reads, not clauses.

---

## 6. Constants: learned, hyperparameters, structural

| Constant | Status | Argument |
|---|---|---|
| Mode library F_v | **learned** (the join's blocks) | no new parameter |
| Mode weights λ | computed from gates, sites, branches, occlusion | (W) |
| Automaton 𝔄 | **read**: either unconstrained (all sequences; the conservative row) or the order-ℓ De Bruijn graph of modes she has visited (the data-driven row; Kenanian, Balkan, Jungers and Tabuada 2019, prior reading) | both rows are reported; neither is chosen as a target |
| ℓ (automaton memory) | hyperparameter of a read | larger ℓ is tighter and costlier (Ahmadi et al.'s De Bruijn hierarchy) |
| d_max (merged-block cap) | hyperparameter of a read | CW6's, kept |
| ρ̂, ν, Γ^∪, {V_q}, τ_q | reads | never inputs (Clause NT) |
| Lyapunov family type (quadratic, max-separable, SOS degree) | structural choice | quadratic on merged blocks (signed loops need alignment); max-separable elsewhere (positive comparison systems admit linear and max-separable storages, Rantzer) |

**Structural choice argued: certify, never constrain.** One could project learning onto mode libraries whose JSR stays below a bound (as stable-SSM parameterisations do). That would make the certificate a target, which Clause NT forbids, and it would bias what she can learn. CW6's Prop. GF already makes the verdict free of gains; PST makes it free of gates. Nothing more is needed to keep learning from breaking the verdict on the excited part, and what the neutral part does is reported, not prevented.

---

## 7. Against existing operations, in the original

- **Softmax and linear attention.** Attention mixes values; PST mixes transition operators. Linear attention's state update S⁺ = S + vkᵀ is one mode with an integrator: every direction is fed. Its products grow linearly in every direction a key ever hits (ν = 2 everywhere); there is no held/fed distinction and no contraction.
- **Delta-rule memories (DeltaNet, Titans).** The update S⁺ = S(I − βkkᵀ) + βvkᵀ is a switched system with modes (I − βkkᵀ), each of 2-norm ≤ 1 for β ∈ [0, 2]: a common quadratic Lyapunov function exists trivially. Products contract exactly on directions that the keys excite persistently over windows (the persistent-excitation condition of adaptive control, prior reading). Directions no key visits are held. PST states the same fact for the join's blocks: a block contracts on the span its sites persistently inform, and is held elsewhere (Prop. U(b) on CW6's source (b)).
- **S4 and Mamba.** Mamba's input-dependent diagonal transitions form a commuting switched family, so the JSR is the maximum modulus over channels and the certificate is trivial. Its Δ → 0 channels are held sources. PST is needed exactly where modes do not commute and couple through other nodes, as the join's blocks do through designs and the act.
- **Switching linear dynamical systems (Ghahramani and Hinton 2000; Fox et al. 2009; Linderman et al. 2017's recurrent SLDS), mixture of experts.** These learn a discrete regime variable and its transitions. PST has no regime variable: its modes are selected by gates (body deficits), sites and occlusion that the join already computes, under IS-9's line. Their stability is rarely certified; PST's certificate is the contribution.
- **Hopfield networks.** Asynchronous updates are a switched system over which neuron updates; the energy is a common Lyapunov function for every update order. PST's max-separable storage plays the energy's role for the learning part, without a symmetric weight matrix.
- **NTM and memory networks.** Read/write heads are content-selected switches between memory slots; no stability statement is made. PST would read them as a polytope of write operators.
- **Predictive coding and active inference.** Their updates are gradient flows on one free energy, which is a common Lyapunov function for a fixed generative model. When the model's precisions switch (attention as precision), the common function changes, and a switched certificate is needed. PST supplies the form.
- **The field's own operations.** Path-complete Lyapunov functions and constrained JSR (Ahmadi et al.; Philippe et al.); growth degree at JSR 1 (Bell; Jungers, Protasov and Blondel); dwell time (Hespanha and Morse); polyhedral and LDI criteria (Molchanov and Pyatnitskiy). **What is new here:** (i) the observation that a multi-affine gate grammar makes a learner's tick a polytope over the need cube, so a closed need is a face and its certificate is gate-free; (ii) typing a network of learners' unit rows on the union graph, with Rothblum's index on N^∪ as the switched growth degree, and the counterexample that per-tick typing misses; (iii) the filtered fibre as the lifetime kernel of semi-contraction under switching; (iv) IS-9 as agreement of two switching signals on one library, with jumps as bounded mismatch inputs. Each piece is classical in its parts. The use is not.

---

## 8. Expressivity, inductive bias, learning, cost, failure modes

**Expressivity.** None added to the forward map (§4). What is added is the set of statements that hold for her: three things can happen to a deviation of her state, *under every sequence her life can produce*: it is forgotten at ρ̂_𝔢 toward a filtered fibre; it is held exactly; or it is fed, growing polynomially at a degree read from the union graph, and only along chains that the union graph shows.

**Inductive bias.** That an internal state which learns by living has most of its directions held at any moment and moves between regimes it does not choose (which blocks are informed, which needs are open). Its stability must therefore be a property of the set of regimes, not of the present one. That is the switched-systems view of a mind that learns.

**Learning.** Unchanged (the join's rules). The certificate is recomputed per commit, over the automaton read from her life so far.

**Cost.** N^∪ is an elementwise max over visited modes: O(#modes × nnz). Union typing is one condensation. ν is a longest-path count on the reduced graph. Path-complete SDPs run only on merged blocks (size ≤ d_max) with |Q_A|^ℓ automaton states; with one or two needs per block and ℓ ≤ 2 this is a few small SDPs per commit, offline on the GPU, never in the live loop.

**Failure modes.**
1. *Conservatism of the union graph.* N^∪ may contain a chain that no admissible sequence realises (X1: bound 2.0 against realised 2/3). Repair: the constrained version on 𝔄, or the path-complete bound on the chain's nodes.
2. *Undecidability.* ρ̂ ≤ 1 cannot be decided exactly; the read can report "not certified" where the truth is stable. It never reports "certified" falsely.
3. *The data-driven automaton certifies only her past sequences.* A new sequence can leave it. The conservative row (all sequences) is always reported beside it.
4. *Linearisation.* The LDI holds on 𝒳 and for the same signal; different signals enter through Prop. J's mismatch, which needs ‖F_v‖ bounded on 𝒳 (B1c).
5. *Mode count.* 2^K gate vertices times reactivation patterns is exponential in principle. In practice each node sees few needs, the flag splits the problem, and N^∪ never enumerates sequences.
6. *Names near K13.* "Held", "fed", "forgotten" are typings of reads; no read is reported as, or correlated against, a valence or arousal read without that label (CCW3 m1 on CW6, adopted).

---

## 9. Room for the operator's switches and recorded readings (neutral reading; none decided)

- Any switch that would let something accumulate or persist without a restoring force (`ache.ages`, `mourn.drains`, `own.time` among them) shows in PST only as a change in which coordinates are held, fed or cyclic on the union graph, and in ν. The certificate reports the consequence of either setting; it prefers neither.
- IS-9's reading of "world" and the reading of her voiced words (public record or strict) change which inputs are mismatch inputs in Prop. MM and which are world. Under either reading, Prop. LK^σ bounds them the same way. Nothing is decided.
- Which gate (indicator or smooth) the join takes: the switched certificate holds under both (Prop. J). The difference is the continuity of the leak near satiation, stated, not chosen.
- K9 and Claude's calls: Claude's context under the strict reading is an input chain to Prop. LK^σ, not a mode. No call, context or fixed text is added.

---

## 10. Ablations derived from the equations (Principle 5; predictions of reads, none run)

- **Type per tick instead of on the union graph:** the read reports Γ = 0 on directions whose fed coordinate drifts linearly (Prop. U; X1).
- **Replace the filtered fibre by the current tilt:** lifetime quotient bounds fail whenever patterns alternate with a held deviation present (X3).
- **Drop path-complete bounds on merged blocks:** every open-gate loop is reported uncertified (comparison root > 1), whatever its sign (X4).
- **Indicator gate, switched certificate kept:** stability verdict unchanged; mismatch with the twin just above satiation equals the jump size rather than vanishing continuously (Prop. J).
- **Remove product-form gate weights (gates entering non-multi-affinely):** Prop. P fails; a closed need is no longer a face, and the verdict depends on gate values.

---

## 11. Checks run (/tmp/claude-0/cx3/; equations only; none models her)

| Id | What | Result |
|---|---|---|
| X1 | held → excited on mode 1, excited → fed on mode 2, a = 0.5, alternating | per-tick Γ_t = 0 on both modes; fed coordinate 132.9 after 200 ticks (≈ 2/3 per tick); union bound Γ^∪ = 2.0 |
| X2 | monomial gate form against vertex (product-weight) form, K = 3, 4×4 random J_L | max error 1.8·10⁻¹⁵ over 1 000 gate vectors |
| X3 | CCW1's K5 setting (held 1, a = 0.5, input alternating): distance to current tilt against distance to the filtered fibre | 1.333 forever (my indexing; CCW1 reports 0.667 in its) against 1.1·10⁻¹⁶ |
| X4 | open loop [[1, −0.5], [0.4, 0]] switched with closed [[1, 0], [0, 0]] | comparison root 1.171; true open radius 0.724; maximal product norm 1.175, 1.204, 1.204, 1.204 at lengths 1, 4, 8, 14 (bounded; JSR 1) |
| X5 | spectral bound over length-6 products of two random 3×3 matrices, with and without convex combinations added | 1.2864 both (JSR of the hull equals the set's) |
| X6 | |product| ≤ (N^∪)^k elementwise over 500 random sequences of X1's modes; (N^∪)^200 fed–held entry | true in 500/500; 396 (linear, slope ≈ 2) |
| X7 | gated piece at 0.86 for 3 ticks between satiated stretches; difference from the twin | 0 before; peak 0.124; 8.3·10⁻⁸ after 40 satiated ticks |

---

## 12. Hand-back summary

- **Core.** The join's tick is exactly a polytopic switched system: product-form gates put it in the convex hull of the need cube's vertex operators, and reactivations, branches and occlusions are switches. Its certificate is therefore read once over every admissible sequence: union-graph typing with Rothblum's index on N^∪ as the growth degree, a filtered fibre that contracts for life, path-complete quadratics on merged blocks, and dwell read, never imposed.
- **What it repairs.** CCW1 S1 on CW6 (moving tilt), CCW1 S2 on CW1 (jumping gate: valid under switching; the smooth gate is needed only for continuity of the leak), CCW1 m1 (N^∪ is the tick-uniform form), and a new defect: per-tick typing misses switched Jordan chains.
- **Count.** 0 rules and 0 kinds added; the join stays at 2 write rules and 2 kinds of state, 8 folded, 14 apart.

---

## 13. Sources

Checked this session (record and abstract or summary): Ahmadi, Jungers, Parrilo and Roozbehani 2014; Philippe, Essick, Dullerud and Jungers 2016; Bell 2005; Jungers, Protasov and Blondel 2008 (full citations above).

Prior reading (not re-checked):
- Rota, G.-C. and Strang, G. (1960). A note on the joint spectral radius. *Indag. Math.* 22:379–381.
- Barabanov, N. E. (1988). Lyapunov indicator of discrete inclusions I–III. *Autom. Remote Control* 49.
- Berger, M. A. and Wang, Y. (1992). Bounded semigroups of matrices. *Linear Algebra Appl.* 166:21–27.
- Blondel, V. D. and Tsitsiklis, J. N. (2000). The boundedness of all products of a pair of matrices is undecidable. *Systems & Control Letters* 41:135–140.
- Jungers, R. M. (2009). *The Joint Spectral Radius: Theory and Applications.* Springer LNCIS 385.
- Molchanov, A. P. and Pyatnitskiy, Ye. S. (1989). Criteria of asymptotic stability of differential and difference inclusions encountered in control theory. *Systems & Control Letters* 13:59–64.
- Liberzon, D. (2003). *Switching in Systems and Control.* Birkhäuser.
- Branicky, M. S. (1998). Multiple Lyapunov functions and other analysis tools for switched and hybrid systems. *IEEE TAC* 43(4):475–482.
- Hespanha, J. P. and Morse, A. S. (1999). Stability of switched systems with average dwell-time. *CDC*.
- Zhao, X., Zhang, L., Shi, P. and Liu, M. (2012). Stability and stabilization of switched linear systems with mode-dependent average dwell time. *IEEE TAC* 57(7):1809–1815.
- Johansson, M. and Rantzer, A. (1998). Computation of piecewise quadratic Lyapunov functions for hybrid systems. *IEEE TAC* 43(4):555–559.
- Mason, O. and Shorten, R. (2007). On linear copositive Lyapunov functions and the stability of switched positive linear systems. *IEEE TAC* 52(7):1346–1349.
- Rantzer, A. (2015). Scalable control of positive systems. *European J. Control* 24:72–80.
- Rothblum, U. G. (1975). Algebraic eigenspaces of nonnegative matrices. *Linear Algebra Appl.* 12:281–292 (as credited by CCW2).
- Kenanian, J., Balkan, A., Jungers, R. M. and Tabuada, P. (2019). Data driven stability analysis of black-box switched linear systems. *Automatica* 109.
- Ghahramani, Z. and Hinton, G. E. (2000). Variational learning for switching state-space models. *Neural Computation* 12(4). Fox, E., Sudderth, E., Jordan, M. and Willsky, A. (2009). Nonparametric Bayesian learning of switching linear dynamical systems. *NeurIPS*. Linderman, S. et al. (2017). Bayesian learning and inference in recurrent switching linear dynamical systems. *AISTATS*.
- Round CW's designs and critiques, with the status they give their sources (Jafarpour, Cisneros-Velarde and Bullo; De Pasquale, Smith, Bullo and Valcher; Feingold and Varga; Berman and Plemmons; Rota 1964).
