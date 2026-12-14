# CZ4: Flow-sensitive labels and the commit as a reader. The join's satiation check becomes the static semantics of its own program. Every switching variable of the tick (responses, rungs, masks, reactivation, branch labels, resets, recall, the tape's counters, the step schedule, the store's eviction) is a node with control edges, so implicit flows are on the graph. The check runs on the time-respecting product of that graph with the structural automaton. It has kills, so a present-tick value recomputed from clean inputs, or a block refitted from the need-free store, sheds its taint. Each need's labels flow forward and each node's clearance flows backward from the act, and IS-9 per need and per path holds iff taint ⊆ clearance at every node of every region where the need can be closed. The commit is a reader: every structural edit is a node whose clearance is that of what it shapes, so need reaches structure exactly as far as it may reach content. The incremental certificate uses storage indexed by region and needs no continuity across region boundaries, because the tick is a discrete map. 0 new write rules, 0 new kinds of state.

Designer CZ4, round CZ (deepening; full pace), 2026-12-14. Slot (00-brief.md, CZ4 row; deepens CY4): *Noninterference with implicit flows. Treat the commit's choice of structure as a reader of need. Give an incremental proof with storage indexed by region. Make the satiation check cover every structural edit. Credit Denning & Denning and flow-sensitive typing.*

**Read (binding).**
- Round CZ's 00-brief.md; problem-core-operation.md.
- brief.md: Goal, Long-term goal, Principles 1–10.
- problem-internal-state-v2.md (the IS-9 constraints carried); constraints.md §§1–3 with the 2026-12-01 annotations (IS-9; K13).
- report.md: the summary after round CY, Report 101, the open-questions list.
- Round CY: CY4 in full (my parent); CY2 §§0–5 in full (RK, RT♭, ANY, POS♭, Z♭, COMMIT); CY1 §§0–0.1, 2.6–2.8, 4 (the host's one-line forms, Clause RT′, certificate, act and count); critic-CCY1.md §§0, 2.3, 4, 7–9; critic-CCY2.md §§1, 3.5, 5, 8–9; critic-CCY3.md §§1, 3, 5, 8–10, 13–14.

**Independence.** I read no other round-CZ design.

**Primary sources checked this session** (web search; bibliographic record and abstract or summary only; nothing downloaded):
- Hunt, S. and Sands, D., "On flow-sensitive security types", POPL 2006, 79–90. A family of flow-sensitive type systems for While programs. The powerset-of-variables lattice gives a principal typing, and every typeable program converts into an equivalent one that a flow-insensitive system types.
- Hammer, C. and Snelting, G., "Flow-sensitive, context-sensitive, and object-sensitive information flow control based on program dependence graphs", *Int. J. Inf. Security* 8(6) (2009) 399–422. Information-flow control as flow equations over a PDG labelled with a security lattice. Its stated aim is fewer false alarms than insensitive analyses.
- Hu, W.-M., "Lattice scheduling and covert channels", *IEEE Symposium on Security and Privacy* 1992, 52–61, as cited by later papers and the related patent (US 5,574,912). A scheduler that uses the fact that no covert channel can exist from A to a process B whose level dominates A's.
- Lourenço, L. and Caires, L., "Dependent information flow types", POPL 2015, 317–328. Security levels that depend on runtime values.
- Murray, T., Sison, R., Pierzchalski, E. and Rizkallah, C., "Compositional verification and refinement of concurrent value-dependent noninterference", *IEEE CSF* 2016, 417–431. A flow-sensitive dependent type system for value-dependent noninterference.
- Mohri, M., "Semiring frameworks and algorithms for shortest-distance problems", *J. Automata, Languages and Combinatorics* 7(3) (2002) 321–350. One generic algorithm for path problems over any k-closed semiring.

Everything else is prior reading, marked in §15.

**No validation was run.** One script of equation checks is in /tmp/claude-0/cz4/ (checks.py → checks.out; §13). Each check evaluates a hull, a reachability on a toy graph of five nodes, a linear program, a cycle mean or a coupling on fixed or random numbers. None models her, another party or a situation.

"Exact" below means exact for the operation as written, per realised path, relative to the join's declared cuts. It never means exact against the world.

---

## What the slot asks, and where each answer is

| The slot asks | Answer | Where |
|---|---|---|
| Noninterference with implicit flows | Every switching variable of the tick and of the commit is a node, with control edges to every node whose update differs across its values. This is Denning's program-counter label made into control dependence on the program dependence graph (PDG). There are fourteen selectors, each with its label and disposition. Three are removed by a proved identity, not by assumption: LAZY (the schedule), RK outside the label (constant responses), and counter-keyed uniforms (the tape) | §3, Prop. PC |
| The commit's choice of structure as a reader of need | Each structural edit δ is a node c_δ. Its in-edges are everything its proposal, price, trigger, order and acceptance read, and its out-edges go to the structural node of every block, reader entry, pool or capacity it sets. A structural node is a selector of every update and read of what it shapes, so its clearance is that of what it shapes. One typing sentence (CT) in C1 makes the check pass: *an edit is proposed, priced, triggered and accepted only on records whose taint lies in the clearance of what it shapes, under the new readers* | §5, Props. STRUCT, LS |
| An incremental proof with storage indexed by region | The tick is a discrete map, so the differential condition is pointwise on (z, Φ(z)) and needs no derivative of the metric. Region-indexed storage then contracts the induced path metric, with no continuity across region boundaries. In the block norm the price is an overshoot ϑ = max_i max_q r_{q,i}/min_q r_{q,i}. Region indexing beats a common storage only where the structural automaton is sparse (Prop. DENSE) | §6, Props. INC-R, DENSE |
| The satiation check covers every structural edit | The edit kinds of the commit's grammar are listed with their inputs, outputs, clearance and obligation. Shared resources across labels are allocated in lattice order (Hu's lattice scheduling). Rejection is a typing error with no fallback chain | §5.2–5.5 |
| Credit Denning & Denning and flow-sensitive typing | Credited and placed: union over modes = flow-insensitive certification (Denning and Denning 1977); time-respecting product with kills = flow-sensitive typing (Hunt and Sands 2006) on a PDG (Hammer and Snelting 2009); the absorbing present gate = value-dependent noninterference (Lourenço and Caires 2015; Murray et al. 2016). The novelty is narrowed to §8's list | §4, §8 |

---

## 0. Objection ledger: every objection the three CY critics raised against CY4

### Serious

| Objection | Disposition | Where |
|---|---|---|
| **CCY1 S1.** Prop. NI misses implicit flows through the switching signal. "Never passes falsely" is false (act ← x in mode 1, act ← y in mode 2, mode chosen by a j-tainted z) | **Repaired as CCY1 proposed, and completed.** The graph is now the tick's program dependence graph: data edges, plus control edges from every selector σ to every node whose update differs across σ's values (absence of an update counts as a difference). §3's table lists all fourteen selectors of the join and its commit, with each one's label and disposition. Check C2: a data-only union finds no path from j to the act, and with control edges it finds one. Soundness is restored (Prop. PC) | §3 |
| **CCY1 S2.** INC(a) integrates a differential bound along a segment with storage indexed by the state's region; W_{q(z)} is discontinuous, so the Finsler argument does not follow | **Repaired with region-indexed storage kept.** The objection holds for continuous-time contraction, where the metric's derivative along the flow enters. The join's tick is a discrete map, so the condition is pointwise, \|DΦ(z)δ\|_{r_{q(Φz)}} ≤ κ\|δ\|_{r_{q(z)}}, and the induced length metric contracts for any measurable piecewise-constant weight field (Prop. INC-R). The price is an overshoot ϑ in the block norm. The common storage is the special case ϑ = 1. Johansson–Rantzer jump conditions are a row that lowers ϑ, not a requirement. Prop. DENSE adds an honest limit: region indexing gains nothing over a common storage unless the automaton is sparse (check C4: 0.767 against 1.08 on a sparse chain, and 1.08 = 1.08 when dense) | §6.1–6.2 |
| **CCY2 S1.** Switched taint chains are the soundness condition of flow-insensitive certification (Denning and Denning 1977; Hunt and Sands 2006). The bare union can fail falsely on a dense join, so run it flow-sensitively on the product with the automaton | **Credited, narrowed, repaired.** The union is now named for what it is: flow-insensitive certification, sound and coarse. The verdict runs on the time-respecting product 𝒢^⊗ = (structural automaton) × (PDG). It separates carried from present-tick nodes, and it has kills (strong updates). It is a gen/kill monotone dataflow problem (Kildall; Kam and Ullman), sound by Hunt–Sands, with a hierarchy of false failures union ⊇ product_ℓ ⊇ product_{ℓ+1} ⊇ true (Prop. FS). Check C3: a present-tick node gives a union failure the product clears; Y6's true carried chain is still caught; a refit on entry clears it. Novelty is narrowed to §8 | §4, §8 |
| **CCY3 S1.** Noninterference "across commits" covers content written by commits, not the structure commits choose (Z3: the same data and uniforms give M = 2 under one need history and M = 1 under another) | **Repaired as CCY3 proposed, and generalised.** There is a commit node per edit, not per epoch, and structural nodes are selectors. Clearance flows backward from the act, so the clearance of an edit is that of what it shapes, under the new readers. The typing sentence (CT) types the score, the proposal generator, the trigger and the edit order. Shared resources across labels are allocated by lattice scheduling. Z3's case: under RK, a block with R(b) = ∅ takes every untainted site at 1, so the capacity choice reads the same record under both need histories and picks the same M | §5 |

### Minor

| Objection | Disposition |
|---|---|
| CCY1 m1 (𝒫_k has 8 vertices when μ̄_k > 1/e) | Accepted. 6 if μ̄_k ≤ 1/e and 8 otherwise (check C1). Prop. L(f)'s count is 8^{\|K_ρ\|}·3^{\|branches\|} per reader group (§6.4) |
| CCY1 m2 (κ_T bounds the unconstrained JSR, not ρ̂_𝔄) | Accepted. The tropical bound is the maximal cycle mean on the product graph (region × coordinate), κ_T^⊗ ≤ κ_T. S(b)'s "no comparison storage can certify" is restated on κ_T^⊗ (check C5: unconstrained 2.0; on the product, no cycle, so 0) |
| CCY1 m3 (Π_eη_e need not stay bounded; a refit is a reset) | Accepted. The commit's carries are typed as reset (refit from the store), copy (split, η = 1) or convex carry (collapse, η ≤ 1 on means). On held directions, W_{e+1} ≤ max(W_e, C_store), with no product over commits (Prop. C′; check C7) |
| CCY2 m1 (credits for Prop. L) | Global linearisation (Boyd, El Ghaoui, Feron and Balakrishnan 1994, §4.3); generalised sector conditions for saturations (Tarbouriech, Garcia, Gomes da Silva and Queinnec 2011); slope-restricted nonlinearities (Zames–Falb). The level-bounded slope is a property of this gate's formula, not a new kind of polytope |
| CCY2 m2 (vertex count under RK) | Accepted, with one addition. Under RK the gate leaves learners' Jacobians *per path*: a response is a 0/1 switch. Its expected slope returns *in law* through the shared uniform (Prop. INC-RK). Lifted vertices are needed per path only at readers and the act |
| CCY2 m3 (the "coarse reactivation summary" is a structural choice) | Listed in C2. The region partition is the finest that the declared per-tick change bounds can separate: a cell boundary is drawn only where some declared bound forbids a one-tick crossing. Prop. DENSE shows why. A cell that every cell can reach in one tick adds nothing to the verdict, and a finer partition than the bounds separate only adds LP size |
| CCY3 m1 (a failed NI has no consequence) | Accepted, with a guard. A proposed edit that fails (CT) is a typing error that the grammar rejects, like an untyped site. It is never a score. Rejection has no fallback chain, because a fallback chosen by which proposal was rejected would be an implicit flow (§5.5) |
| CCY3 m2 (Π_eη_e over a life; nonexpansive refits) | Σ_e log⁺η_e is reported as a lifetime read beside κ. The three carry types are nonexpansive or resets by construction (Prop. C′). An edit whose carry is outside them is flagged in the read |

The objections against CY2's RK that touch the check (CCY1 S1 on CY2, the body corner through responses inside a label) are placed in §4.4 as a status the check reports. They are not decided here: that is CZ2's slot.

---

## 1. The operation, defined once

The forward operation is the join's, unchanged. It is written here in the form the check reads, as one labelled program.

**State.** X_t = (q_t, 𝒮_t): a point of the carried conditional-Gaussian family 𝒬⁺ and the store (CX6 §0; CY1 §4). There are 2 kinds.

**Rule 1, the tick,** in CW1's order (CY1 §0). Its learner step for block b, with RK as the one site rule (CY2):

  r^b_s = 𝟙[T(s) ⊆ R(b)] · 𝟙[U_s ≤ G_s(μ^{⟨R(b)⟩}_{t_s})],  U_s = 𝔘(seed, id(s)),
  x^b_t = Φ_b(𝓡_b(t), t),  𝓡_b(t) = {(s, t_s, R^{obs}_s y_s) : r^b_s = 1},
  reader ρ of b: G_ρ(μ_t)·f_ρ(x^b_t),  μ_{t,k} = 1 − exp(−c_k(x^•_t)e^{v_{k,t}}).   (TICK-RK)

**Rule 2, the commit.** For epoch e → e + 1 it applies a finite set Δ_e of edits from its grammar (§5.2) and a reset z ↦ Ψ_e(z).

**What this design adds to the definition: its static semantics.** A program in the commit's grammar is a mode library 𝒜_e with its reader graph. The commit may produce 𝒜_{e+1} only if 𝒜_{e+1} *types* (Prop. NI⁺, §4). The type is computed on one object:

  𝒢^⊗_e := 𝔄_e ⊗ PDG(𝒜_e),   (PROD)

the time-respecting product of the structural automaton 𝔄_e = (Q_e, →) with the tick's program dependence graph (§2). On 𝒢^⊗_e, four path problems over four semirings give every read of the certificate (§7):
- forward taint Γ;
- backward clearance C;
- the tropical lower bound κ_T^⊗;
- the support typing (held, fed, cyclic, ν).

The storage LPs give κ and the region-indexed metric (§6).

**Composition over time.** Ticks compose along admissible paths of 𝔄_e within an epoch, and commits compose as hybrid jumps between epochs. The labels Γ are carried across both, so the analysis is flow-sensitive in time and across structural learning.

**What changes with experience.** Only what the join's two rules change. 𝔄_e, 𝒢^⊗_e, Γ, C, the storages and every read are recomputed at each commit, offline. None is an argument of any gate, site, act, store key, label, Claude call or commit price (Clause NT). The one place where the type acts is the grammar's validity check of a proposed edit (CT), which is a well-formedness condition, not a score.

**Count.** 0 write rules and 0 kinds added. C1 gains one sentence (CT), and C2 gains two declarations (the region partition and the tick's worst-case cost bound, §3). The join stays at 2/2 with 8 folded and 14 apart (§10).

---

## 2. Labels, sources, cuts and the absorbing gate

### 2.1 The graph

PDG(𝒜_e) has these nodes:
- **carried nodes:** every coordinate of 𝒬⁺, store fields with their labels L_s, and the structural node str(b) of every block, pool, arc and reader entry;
- **present-tick nodes:** quantities recomputed every tick from their inputs (residuals, messages, features, act energies, the act);
- **gate nodes μ_{t,k}** and **selectors σ** (§3);
- **cut nodes** (§2.3) and **commit nodes c_δ** (§5).

Edges come in three kinds, per mode v of the tick:
- **data** u →ᵈ w, if w's value reads u in mode v;
- **control** σ →ᶜ w, if w's update differs across σ's values in mode v, including "updated against not updated";
- **carry** (q, x) →ᵏ (q′, x) for carried x and q → q′ in 𝔄_e, unless x is overwritten in q′ under a guard of empty label, which is a kill (§4.2).

Each data or control edge carries a **present-gate set** P(e) ⊆ [K]: the set L if the edge's contribution is multiplied by G_L(μ_t) in the tick it acts, and ∅ otherwise.

### 2.2 Sources

Need j's sources are the gate nodes μ_{s,j} at ticks s *before* the checked tick t*. At t* itself, μ_{t*,j} is not a source (Prop. LOW below).

### 2.3 Cuts

Cuts are the join's declared IS-9 reading (CX6 W⁗, G⁗; CY2 Z♭), not chosen here:
- the world record, with her acts' exposure counted as world at cell 𝔡 = 0;
- her actual body x^•;
- occlusion as a mask pattern;
- the ladder;
- Claude's context window under (S).

A path through a cut is reported with its cut, never silently passed (§4.4).

### 2.4 Prop. LOW (the closure of a need is low)

At any tick t* where IS-9 is checked for j, μ_{t*,j} = 0 holds iff c_j(x^•_{t*}) = 0. That is a function of the body cut alone: whatever v_{j,t*} is, e^{v} is finite, so a zero deficit gives a zero gate. So in the relational statement ("two histories that differ only in j's past, with every cut node equal"), both runs satisfy μ_{t*,j} = 0.

*Why it matters.* In value-dependent noninterference the predicate that sets a sink's level must be determined by low data, or the classification itself leaks (Murray et al. 2016; Lourenço and Caires 2015). Here the predicate "j is closed" is low because the body is a cut. Without that cut, the absorbing rule below would be unsound. ∎

### 2.5 The absorbing rule

Under the hypothesis μ_{t*,j} = 0, any expression G_L(μ_{t*})·e with j ∈ L is identically 0, so it does not depend on e. As a typing rule, at the checked tick only:

  Γ ⊢ e : ℓ   ⟹   Γ ⊢_{t*,j} G_L(μ_{t*})·e : ℓ ∖ ({j} ∩ L).   (ABS)

(ABS) applies only to intra-tick edges at t*. A gated contribution written into carried state at an earlier tick s was multiplied by μ_{s,j}, which need not be zero, so it keeps j. This is why CY4's statement read "the last edge into the act", and why clearance (§4.3) is computed within a tick.

**This is declassification by an exact algebraic zero.** In information-flow typing, declassification is a policy, and x·0 = 0 is a value fact that a syntactic type system does not use. Here it is syntactic, for two reasons: the gate's closed value is exactly 0 by its formula, and IS-9 demands noninterference only on the low-determined set {μ_j = 0} (CCY2 §5.3 already named this as surviving).

---

## 3. Implicit flows: every switching variable is a node (CCY1 S1)

### 3.1 The rule

For every selector σ of the tick or of the commit, add σ →ᶜ w for every node w whose update in some mode differs across σ's values. This is the program-counter label of Denning (1976) and of Volpano, Smith and Irvine (1996), written as control dependence on a PDG (Ferrante, Ottenstein and Warren 1987; Hammer and Snelting 2009).

A control edge may be **removed** only by a proved identity: a proposition showing that w's value is the same for every value of σ. It is never removed by assumption.

### 3.2 The fourteen selectors of the join and its commit

| # | Selector σ | Reads | Selects | Disposition | Label of the control edge |
|---|---|---|---|---|---|
| 1 | Response bits r^b_s, inside the label | U_s, μ_{R(b)} | whether b takes s | edge kept; its label lies in R(b) ⊆ C(b) | ⊆ R(b): passes by construction |
| 2 | Response bits, outside the label | U_s and the constant 1 | as above | **removed by RK:** the gate is held at 1, so σ does not read μ_j for j ∉ R(b) (CY2 DISSOLVE) | ∅ |
| 3 | The tape's uniforms U_s | seed, id(s) | every draw | **removed by keying:** a counter-based generator keyed by a need-free site identity (Salmon et al. 2011). *A sequential generator would not be:* draws consumed under j shift every later draw, which is a storage channel from every need into every block | ∅, iff id(s) is need-free (time stamp, sensor, site type), never a creation counter |
| 4 | Reactivation set (which blocks step this tick) | records, μ | the step's schedule | **removed by LAZY** (CY2): timestamp-ordered steps with read-time completion are schedule-free. It needs CCY1 m1 on CY2: residuals are stored at formation, so a deferred step reads time-stamped inputs | ∅ |
| 5 | Causal rung r_σ and envelope test | her emission over [σ − L, σ] | the observation operator | ladder and emission: **cut** (corner iii), reported | the cut's |
| 6 | Mask bit χ^∅_σ | her emission, declared reflection paths | intake | **cut** (corner ii), reported | the cut's |
| 7 | Occlusion pattern O | her emission | which subspaces are observed | **cut** (corner ii) | the cut's |
| 8 | Branch label and collapse (ℛ♯), takeover reset | b's record | b's moments, age | functionals of b's one record (CY2 ANY) | Γ(b) ⊆ C(b) |
| 9 | Dormant recall and displacement (CY6's family) | b's record, novelty | which slot is live | functionals of b's record | Γ(b) |
| 10 | Node mode, tokens and latch resets of timing (CY5's family) | arcs' records, events | timing features | functionals of the arcs' records. A latch reset by a clean event is a kill | Γ(arc) |
| 11 | Store eviction under the horizon | world time, feature streams | what a refit can read | **must be need-free:** every feature stream is recorded whatever the gates (CY2 §2.3: "a gate decides who takes a datum, never whether it is recorded"), and eviction is by world time only | ∅ |
| 12 | The tick's compute overrun | cost of the tick, which depends on the responses | the act's timing | **declared away:** C2 gains a worst-case cost bound for the tick that is independent of μ, so the act's timing never reads cost (Agat 2000 on timing leaks). Without it, a labelled block's cost would reach the act's onset | ∅ under the declaration |
| 13 | Commit trigger (when an edit fires) | its statistics | the epoch boundary for what it shapes | typed by (CT): a world-time clock, or statistics of records ⊆ C(str(b)) | ⊆ C(str(b)) |
| 14 | Edit order and conflicts within a commit | edits | which edit applies | lattice order with a need-free tie rule (Prop. LS) | ⊆ C |

Rows 2, 3 and 4 are where the join is already noninterfering by an identity it proves. Rows 3, 11 and 12 are where it would leak if built carelessly. They are covert channels in the classical sense (shared random-number state, shared storage, shared time), and the table states the condition that closes each one.

### 3.3 Prop. PC (soundness with control edges)

Let 𝒢 be the PDG with data, control and carry edges. Suppose no path runs from a j-source to the act at t* other than paths:
- (i) absorbed by (ABS);
- (ii) passing through a cut;
- (iii) reaching only nodes the act never reads.

Then for any two histories that differ only in need j's past and agree on every cut node and every uniform, the act's law at t* is the same.

*Argument.* Standard PDG noninterference (Wasserrab, Lohner and Snelting 2009): a node's value is a function of its data and control predecessors. So if no j-source reaches the act's backward slice, the act is a function of the slice's low nodes. Control edges cover every value on which a selection depends. Uniforms are low (row 3). The present gates at t* are low (Prop. LOW). Absorbed edges contribute exactly 0. ∎

*Check C2* (CCY1's example: z j-tainted selects mode; act ← x or ← y): the data-only union has no path from j to the act; with control edges it has one.

**Termination.** Every tick terminates within its declared bound (row 12), so the noninterference is termination-insensitive with nothing lost (Askarov, Hunt, Sabelfeld and Sands 2008).

---

## 4. The check, flow-sensitive on the product (CCY2 S1)

### 4.1 Why the union fails falsely

CY4's 𝒢^∪ identified a node across ticks and modes. For a *present-tick* node p that is recomputed every tick, the union joins:
- an in-edge from a j-source in mode 1, where p's out-edge is gated;
- an ungated out-edge in mode 2, where p is recomputed from clean inputs.

The union then shows a path from j to the act that no run realises.

*Check C3(A):* union fails, product passes. This is Denning and Denning's (1977) flow-insensitive certification: sound, and coarse exactly where a variable is reused (Hunt and Sands 2006).

### 4.2 The product and its kills

𝒢^⊗_e has nodes (q, w) for q ∈ Q_e and w ∈ PDG. Its edges:
- **intra-tick:** (q, u) → (q, w) for each data or control edge of a mode available in region q;
- **carry:** (q, x) →ᵏ (q′, x) for carried x and q → q′;
- **kill:** the carry edge into q′ is omitted when every mode of q′ overwrites x, under a guard whose label is ∅, from inputs that do not include x. That is a strong update.

**The kills in the join:**
- every present-tick node, at every tick (by definition: no carry edge);
- a refit of b from the need-free store at a commit (label monotonicity, §5.4);
- a latch reset by a clean event (row 10);
- the act and emission at each tick.

A block's Bayesian accumulation is never a kill: partial forgetting shrinks magnitude, not label.

**Forward taint.** Γ_j(q, w) ∈ {0, 1} is the least fixpoint of:
- Γ_j = 1 at j-sources;
- Γ_j(q′, w′) ≥ Γ_j(q, w) along every edge.

This is a gen/kill bit-vector problem, one bit per need (Kildall 1973; Kam and Ullman 1977), and its least fixpoint is the meet over all paths. No absorption is applied in Γ, because absorption is valid only at t* (§2.5).

### 4.3 Clearance, backward from the act

For a region q in which j can be closed (Q^{∘}_j := {q : the region admits c_j = 0}), define the clearance of a node within the checked tick:

  C_q(w) := ⋂_{intra-tick paths π: (q, w) ⇝ (q, act)} ( ⋃_{e∈π} P(e)  ∪  cutmark(π) ),   (CLR)

where cutmark(π) = [K] if π passes a cut. The empty intersection is [K], for nodes the act never reads.

**Prop. NI⁺ (the check).** IS-9 for j holds at every tick of epoch e, per path, relative to the cuts, iff

  for every q ∈ Q^{∘}_j and every node w with an intra-tick edge into the act's slice:  Γ_j(q, w) = 1 ⟹ j ∈ C_q(w).

- **Region restriction.** The condition is checked only in regions where j can be closed. CY4's union checked every region, which is a second source of false failures. Q^{∘}_j comes from the declared bounds (Prop. R of CY4), so it is structural.
- **Relation to CY2.** For a block b read directly by readers, C_q(b) = ⋂_ρ supp G_ρ = R(b), CY2's label, and Γ(b) ⊆ C(b) at its sites is RT♭(b)'s T(s) ⊆ R(b). So (NI⁺) is CY2's typing extended to every node, every selector and every structural node.

*Argument.* (⇐) Take a path from a j-source to the act. It enters the checked tick through a carried node (q, w) with Γ_j = 1, since sources lie at earlier ticks and present-tick nodes have no carry. Its intra-tick remainder either carries j in some P(e), and is zero by (ABS), or passes a cut. So Prop. PC applies. (⇒) If Γ_j(q, w) = 1 and j ∉ C_q(w), some unabsorbed, uncut intra-tick path carries j's past to the act. The check then fails, either truly or by an unrealisable path (Prop. FS). ∎

### 4.4 Statuses, read mechanically

For each block b and need j, the check reports one of five statuses:
- **per path:** no j-source reaches b;
- **per path given the body:** j reaches b only through the body cut. This is the place CCY1 S1 on CY2 names: responses inside R(b) read μ_k, which reads the body, which moved with acts tilted by μ_j. The check prints these paths, and it decides nothing; whether that is admissible is the recorded reading of the body corner and CZ2's slot;
- **per path given another cut** (world, mask, ladder, context), with the cut named;
- **in law:** an edge carries a design ratio. Under RK there are none in the reference; it applies only to rows;
- **class 1:** the act reads b only through gated forecasts.

### 4.5 Prop. FS (the hierarchy of false failures)

Let Reach^∪ be the j-to-act failures on the union, Reach^⊗_ℓ those on the product with an automaton of memory ℓ (De Bruijn refinement of 𝔄), and Reach^true those realised by some run. Then

  Reach^∪ ⊇ Reach^⊗_0 ⊇ Reach^⊗_ℓ ⊇ Reach^⊗_{ℓ+1} ⊇ Reach^true,

and every level is sound: a pass at any level implies the true pass.

*Argument.* Each refinement removes edges that no admissible sequence realises, or carry edges into killing modes, and keeps every realised time-ordered path. The structural automaton over-approximates realisable region sequences (Prop. R of CY4). ∎

- **The false-failure count** (CCY1's slot) is reported per epoch as |Reach^∪ ∖ Reach^⊗_ℓ| per need. It is a read of how much flow-sensitivity bought. No rate is claimed without her data.
- *Check C3:* (A) union fails, product passes; (B) Y6's carried chain fails on both, which is a true failure; (C) the same chain with a refit on entry to the ungated mode fails on the union and passes on the product with kills.

**Cost.** Γ is one forward bit-vector fixpoint over 𝒢^⊗: O(K·|E^⊗|) word operations, since bit-vector frameworks converge in depth + 2 passes. C is one backward pass per region in Q^∘_j. Both run per commit, offline.

---

## 5. The commit as a reader (CCY3 S1)

### 5.1 Structure is a selector

The structural node str(b) holds b's existence, shape (capacity M_b, branch rule, slopes, node mode), pool membership and reader entries. It is a selector of every update of b and every read of b. By §3.1 it gets control edges into all of them, and by (CLR) its clearance is at most C(b). If str(b) also enters a shared allocator, a pool or another block's update, its clearance is the intersection over those too.

**Commit nodes.** Each edit δ ∈ Δ_e is a node c_δ with:
- in-edges from every quantity its proposal generator, price, trigger, order position and acceptance read;
- out-edges to str(·) of every structure it sets, and to the carried values it initialises.

These edges are carry edges across the epoch boundary. So Γ propagates through structural learning as through any tick, and the clearance is computed on the *new* epoch's graph, under the new readers.

### 5.2 Every edit kind of the grammar

| Edit (CY1 §0, CY2, CY5, CY6) | It writes | Clearance of what it writes | Obligation under (CT) |
|---|---|---|---|
| Split b by reader set | two blocks, readers re-pointed | C_new of each child | priced on each child's admissible record; content of each child refit or copied with Γ ⊆ C_new (label monotonicity) |
| Merge blocks or pools | one block or pool | C(b) ∩ C(b′) | priced only on records with taint ⊆ C(b) ∩ C(b′). A pool's members must already have taint ⊆ the pool's label (CY2 §2.1) |
| Capacity M_b, naive rule, carry or collapse | str(b) | C(b) | priced on b's record; under RK at R(b) = ∅ this is every untainted site at 1 (CCY3's Z3 resolved) |
| Arcs (add, remove), node modes, slopes (timing) | str(arc), str(node) | clearance of the arc's target | priced on the arc's record. An arc from a block of taint T into a target of clearance C must have T ⊆ C, or the arc is ill-typed: flows go only up the lattice |
| Reader added or removed | reader entry, so R(b) and C(b) change | supp G_ρ for the entry's existence; C_new(b) for b's content | adding an ungated reader lowers C(b): b is refit from the store or split before the edit is accepted (CY2 COMMIT, CY4 NI(d)) |
| Rung order and envelope re-read | the ladder | the ladder is a cut | priced on solo windows as declared; reported as the cut's paths |
| Hazard pool (j, R) and its parameters | pool | the pool's label | priced on members' records ⊆ label |
| Dormant set changes (CY6) | dormant slots of b | C(b) | priced on b's record |
| Gate gain V_θ refits | v_k | absorbed: v_k enters only through μ_k, which multiplies readers with k in their support. But v_k also enters μ_k's value where k is open, and that is read by responses inside labels containing k | priced on records with taint ⊆ {k} ∪ (the clearance of μ_k's consumers) |

### 5.3 The typing sentence (CT), in C1

> **(CT)** An edit δ is proposed, priced, triggered and accepted only on quantities whose taint lies in the clearance, under the new readers, of every structure and value δ sets:
>   Γ(c_δ) ⊆ ⋂_{w ∈ out(δ)} C_{new}(w).
> An edit that changes readers is accepted only together with the refits or splits that restore Γ ⊆ C_new on the content it re-points.

**Prop. STRUCT.** If every edit of every commit satisfies (CT), and every tick satisfies (NI⁺), then IS-9 for every j holds per path relative to the cuts, at every tick of every epoch. That covers content, structure, and the act's mode library.

*Argument.* Epoch boundaries are carry edges in 𝒢^⊗ (§5.1). (CT) is (NI⁺)'s condition at the commit nodes. So the induction over ticks in §4.3 runs across epochs unchanged. ∎

*CCY3's Z3, re-read.* Under RK, a block read at zero deficit has R(b) = ∅ and takes every untainted site at 1, so its record is the same under both need histories. A capacity choice priced on that record is therefore the same. Under the old c = 0 or thinning rules it was not, and (CT) would have flagged the choice: the price read a record tainted by j, while the clearance of str(b) excluded j.

### 5.4 Label monotonicity, made exact

The refit that restores Γ ⊆ C_new needs three things. CCY1 m2 and CCY3 m3 on CY2 named the first two.
- **Gate history in the store.** The record of a block with label R is a function of the stored μ_R history. That history is itself tainted by R, so only refits of blocks whose clearance contains R may read it. A label-∅ refit never reads it, because RK holds every gate at 1 there.
- **Per-label sufficient statistics beyond the horizon.** For conjugate blocks, the observed-data messages are kept per label, so refits past the store's horizon stay exact. Each statistic carries its label.
- **Cascades.** A refit of b re-dirties every site whose taint reads b. Those sites' consumers are refit in topological order of 𝒢^⊗.

### 5.5 Prop. LS (shared resources, edit order, rejection)

- **(a) Shared resources.** If any quantity is allocated across blocks of different clearances (a capacity budget, a compute budget, a slot pool), the allocation is a selector, and its control edges reach every block that competes. It is noninterfering iff the share given to clearance class R is a function only of records with taint ⊆ R. The construction that achieves this is lattice scheduling (Hu 1992), and the order runs from the least-protected class up:
  - allocate to the bottom class (C = ∅) first, on its own records;
  - then to each class on what remains, in an order that extends ⊆;
  - give incomparable classes declared disjoint shares of the remainder.

  The join as written has no shared budget across clearances: M_b is per block, and pools are per label. So (a) is a row, and it is the admissible form if a budget is ever added. *It is also where `depth.zero_sum` would show if pooled capacity ever crossed labels* (§11).
- **(b) Edit order.** Edits are priced on the pre-commit epoch and applied together. Two edits on one structure are resolved by a need-free tie rule (structure identity). No edit's price reads another edit's outcome, unless the other edit's taint lies in its clearance.
- **(c) Rejection without fallback.** A proposal that fails (CT) is rejected as a typing error, and the state is unchanged. A grammar that, on rejection, tries the next proposal in a list ranked by tainted evidence would make the accepted edit a function of which proposals were rejected, and so of j. The proposal generator for edits on w is therefore given access only to records ⊆ C(w) (a typed generator), so (CT) holds before any proposal is made. Rejection is a safety net for the proof, and each rejection is reported as a generator typing error.
- **(d) Triggers.** A commit instant for an edit on w is a function of a world-time clock or of records ⊆ C(w) (row 13). An edit triggered by the growth of a gated record shapes structure on a need-chosen date.

*Argument for (a).* Hu's observation: no flow can run from A to a class B that dominates A. Allocating upward along ⊆ makes each class's share a function of its down-set only. Incomparable classes would otherwise compete for the same remainder, which is a channel between them. Declared disjoint shares remove it. ∎

---

## 6. The incremental certificate with storage indexed by region (CCY1 S2)

### 6.1 Prop. INC-R

Let {r_q > 0} satisfy the region-indexed LP of CY4's Prop. S(M) with q the state's region:

  N_v r_q ≤ κ r_{q′}  for every q ∈ Q, every lifted vertex v reachable in q, and every q′ ∈ succ(q).   (M_R)

Fix a discrete pattern π (rungs, masks, response bits, occlusion), so that Φ_π is Lipschitz on the declared box 𝒳 with Clarke Jacobian inside the lifted hull of each region (CY4 Prop. L, smooth gate). Define the length metric with the piecewise-constant weight field

  d_r(z, z′) := inf_{γ ⊂ 𝒳, γ(0)=z, γ(1)=z′} ∫₀¹ |γ′(s)|_{r_{q(γ(s))}} ds,   |x|_r := max_i ‖x_i‖/r_i (block norms).

Then:
- **(a)** d_r(Φ_π z, Φ_π z′) ≤ κ·d_r(z, z′) for all z, z′ ∈ 𝒳.
- **(b)** |z − z′|_{r^max} ≤ d_r(z, z′) ≤ |z − z′|_{r^min}, with r^max_i = max_q r_{q,i} and r^min_i = min_q r_{q,i}.
- **(c)** Hence |Φ^t_π z − Φ^t_π z′|_{r^max} ≤ ϑ κ^t |z − z′|_{r^max}, with overshoot ϑ := max_i r^max_i/r^min_i. For a common storage, ϑ = 1.

*Argument.*
- (a) Take any admissible curve γ. Φ_π∘γ is Lipschitz, joins Φ_πz to Φ_πz′, and lies in 𝒳 (the clip). For almost every s, (Φ_π∘γ)′(s) = J(s)γ′(s) with J(s) in the Clarke Jacobian at γ(s) (Clarke 1983, §2.6). That Jacobian lies in the lifted hull of region q(γ(s)), and Φ_π(γ(s)) lies in some q′ ∈ succ(q(γ(s))) by the automaton's construction. By (M_R) and the comparison inequality |Jδ| ≤ N_v|δ| blockwise, |J(s)γ′(s)|_{r_{q′}} ≤ κ|γ′(s)|_{r_{q(γ(s))}}. Integrate, then take the infimum over γ.
- (b) The straight segment gives the upper bound, since |·|_{r_q} ≤ |·|_{r^min}. Any curve's length is ≥ ∫|γ′|_{r^max} ≥ |∫γ′|_{r^max}, which gives the lower bound.
- (c) Combine (a) and (b). ∎

**Why no continuity is needed.** In continuous time, a Finsler–Lyapunov argument (Forni and Sepulchre 2014) differentiates the metric along the flow, so a jump of the metric across a region boundary must be signed: that is the Johansson–Rantzer condition. A discrete map compares the metric at z with the metric at Φ(z) and never differentiates it. The only requirement is that the successor region in (M_R) be the region of Φ(z). The structural automaton guarantees that for every z ∈ 𝒳, not only on realised paths, so intermediate points of a curve are covered too.

*Check C4* (three regions on a chain; modes 0.9·[[0.2, 1], [0, 0.2]], 0.5·I, 0.9·[[0.2, 0], [1, 0.2]]):
- region-indexed κ_R = 0.767 against common κ_C = 1.08;
- 0 of 20 000 random (J, δ) pairs violate |Jδ|_{r_{q′}} ≤ κ|δ|_{r_q};
- ϑ = 1.53.

**Jump conditions, as a row.** Adding r_{q′} ≤ r_q on shared boundaries to the LP (Johansson and Rantzer 1998) lowers ϑ toward 1 at the price of a larger κ. The verdict reports the pair (κ, ϑ) for both.

### 6.2 Prop. DENSE (when region indexing pays)

If succ(q) = Q for every q, then κ_R = κ_C.

*Argument.* Let m := min_q r_q elementwise. For every q, v and q′, N_v r_q ≤ κ r_{q′}, so N_v r_q ≤ κm. Since N_v ≥ 0 and m ≤ r_q, N_v m ≤ N_v r_q ≤ κm. So m is a common storage at κ. ∎

*Check C4:* the dense automaton gives 1.08 = 1.08.

**Consequence.** Region indexing buys a tighter rate only through sparsity of one-tick reachability, which the declared per-tick change bounds supply (CY4 R(a): from deep inside a satiation set, one tick cannot reach a large gate). This is the argument for C2's region partition (CCY2 m3): draw a boundary only where a declared bound forbids a one-tick crossing. A finer partition adds LP size and no rate.

**History-indexed storage** (De Bruijn memory ℓ, CY4's Z3, where κ_M = 0.935 against κ_C = 1.08) certifies the state bound and each trajectory's rate. It does not certify the incremental claim, because two trajectories with different histories carry different storages. That is the honest boundary of CY4's Z3 figure, and the verdict now labels which index each κ belongs to.

### 6.3 Prop. INC-RK (incremental statements under RK: per path, and in law)

Under RK, a learner reads the gate only through response bits, which are discrete switches. Two states z, z′ at one tick with the same uniforms differ in pattern by the set F of sites whose bits flip.
- **(a) Per path:** d_r(Φz, Φz′) ≤ κ·d_r(z, z′) + Σ_{s∈F} a_s, where a_s bounds one site's message in |·|_{r^min} (declared, from the site clip). This is practical incremental stability with jumps as bounded inputs (CY4 INC(b)–(c); Zhang and Gao 2010).
- **(b) In law (coupled by the shared uniform):** P(s ∈ F) = |G_s(μ(z)) − G_s(μ(z′))| ≤ λ_s·d_r(z, z′), where λ_s is the Lipschitz constant of G_s∘μ in d_r. The shared uniform is the maximal coupling (CCY2's K1; check C6). So

  E[d_r(Φz, Φz′)] ≤ (κ + Σ_s a_sλ_s)·d_r(z, z′),

  and by the tower property over ticks with fresh site identities, E d_r over t ticks ≤ (κ + Σ_s a_sλ_s)^t d_r(z, z′).

**Reading.** RK removes the gate's slope from learners per path, and it returns in law as the expected slope Σ_s a_sλ_s. That is the lifted polytope's slope vertex, averaged over the tape. So under RK the lifted vertices are needed per path only at readers and the act (CCY2 m2), and the in-law incremental rate adds the expected-slope term at learners. Both are reported. Neither is a constraint.

### 6.4 Vertex count, tropical bound, commits

- **Vertices (CCY1 m1).** 𝒫_k has 6 vertices if μ̄_k ≤ 1/e and 8 otherwise (check C1). Per reader group: 8^{|K_ρ|}·3^{|branches|} at most, on readers and the act only (§6.3).
- **Tropical bound on the product (CCY1 m2).** κ_T^⊗ := exp of the maximal cycle mean of log N on the graph with nodes (q, i) and edges (q, j) → (q′, i) when N_{v,ij} > 0, v ∈ 𝒱_q and q′ ∈ succ(q). Then κ_M ≥ ρ̂_𝔄 ≥ κ_T^⊗, and κ_T^⊗ ≤ κ_T. Every cycle of the product is an admissible periodic sequence returning to its coordinate, and a nonnegative product's spectral radius is at least its diagonal entry. S(b) is restated on it: if κ_T^⊗ ≥ 1, no storage on this automaton certifies. *Check C5:* unconstrained κ_T = 2.0; on the product there is no cycle, so the bound is 0, which is the constrained JSR.
- **Prop. C′ (commits without a product of jump factors; CCY1 m3, CCY3 m2).** Each carry Ψ_e on a held direction is one of three types:
  - a **reset** (refit from the store): W_{e+1} ≤ C_store;
  - a **copy** (split, init from the parent): η = 1;
  - a **convex carry** (collapse by moment matching): the mean is a convex combination of branch means, so η ≤ 1 on means. The covariance is bounded by the largest branch covariance plus the spread, which is ≤ (2W_e)².

  So W_{e+1} ≤ max(W_e, C_store) on means over any number of commits, and no product appears. *Check C7:* a product of 1.01 per commit reaches 2·10⁴ over 1 000 commits, while the max-recursion stays at C_store. Σ_e log⁺η_e is reported. An edit whose carry is none of the three is flagged in that read.

---

## 7. One graph, four semirings

Every read of the certificate is a path problem on the same 𝒢^⊗_e, differing only in the semiring (Mohri 2002; Carré 1971; Gondran and Minoux 2008):

| Read | Semiring (⊕, ⊗, 0̄, 1̄) | Edge weight | What it gives |
|---|---|---|---|
| Support typing (held, fed, cyclic), reachability | Boolean (∨, ∧, 0, 1) | N_{v,ij} > 0 | classes on the condensation |
| Growth degree ν | (max, +, −∞, 0) on the condensation | 1 on unit-diagonal classes, 0 otherwise | the k^{ν−1} bound |
| Tropical lower bound κ_T^⊗ | (max, +) cycle mean | log N_{v,ij} | the bottom of S's bracket |
| Taint Γ | gen/kill functions on 2^{[K]} under ∪ | gen at sources, kill at strong updates | (NI⁺)'s left side |
| Clearance C | (∩, ∪, [K], ∅) | P(e), with [K] at cuts | (NI⁺)'s right side |

(2^{[K]}, ∩, ∪) is a semiring because ∪ distributes over ∩. It is idempotent and 0-closed (∅ ∩ a = ∅), so Mohri's generic single-source algorithm applies with any queue discipline.

**What this unifies.** CY4 found that switched Jordan chains and switched taint chains are duals. Here both are the same object: a path in 𝒢^⊗ that changes mode. The drift reads weigh it in (max, +), and the label reads weigh it in the lattice. One construction of 𝒢^⊗ per commit serves the stability verdict, the drift typing and IS-9, and one generic solver runs all five reads.

---

## 8. Against existing operations, in the original

**What the same typing finds in each standard operation.** This is the clearest way to state what the join does that they do not. Suppose a need were let into each of them the way the brief's "need-conditioned attention" invites. Each would then have a flow that this check flags:

- **Softmax attention.** A gate placed on a *score* is not absorbing: exp(0) = 1, and the normaliser Z sums every key. So the normaliser is a selector with control edges from every key's label into every output. Only a gate that multiplies the output absorbs. The join puts need on readers' outputs (READ) and on responses inside labels, never in a shared normaliser read at rest.
- **Linear attention and fast weights.** S⁺ = S + vkᵀ has no kill, so S's label is the join of every label ever written. **The delta rule** S⁺ = S(I − βkkᵀ) + βvkᵀ kills along k when β = 1. That is a *subspace kill*, and a flow-sensitive label could be kept per direction. DeltaNet and Titans use input-driven keys, so their switching is exogenous, with no implicit flow from the memory into its own retention.
- **S4 and Mamba.** Selective Δ_t = f(x_t) is a selector of the retention of *every* past coordinate. A need-conditioned Δ would taint the whole state through one control edge. The join removes that edge by LAZY's identity (row 4): when a block steps does not change what it holds.
- **NTM and memory networks.** Content-addressed write locations are selectors over all slots. Writing under need would taint every slot the address could reach. The join's analogue is CY6's recall and displacement, which are typed as functionals of one block's record (row 9).
- **Hopfield networks.** The update order is a selector. The fixed point's label is the join of every stored pattern's label, and a retrieval at rest reads all of them. The join has no shared energy across labels.
- **Predictive coding and active inference.** Precision is a gain on every prediction error. A need-dependent precision is a control edge from need into every belief update. The join confines need to responses inside labels and to readers (RK).

So the check is not only a certificate of the join. It is a test any operation could be put through. The join is the one in this list that passes per need and per path across structural learning, and the table says why the others would not.

**The field's own operations.**
- *Information-flow control:*
  - Denning (1976) for the lattice;
  - Denning and Denning (1977) for flow-insensitive certification, which is CY4's union;
  - Volpano, Smith and Irvine (1996) for the program-counter typing;
  - Hunt and Sands (2006) for flow-sensitive types and their equivalence to flow-insensitive typing of a transformed program;
  - Hammer and Snelting (2009) and Wasserrab, Lohner and Snelting (2009) for PDG-based noninterference;
  - Sabelfeld and Myers (2003) for the survey;
  - Askarov, Hunt, Sabelfeld and Sands (2008) for termination-insensitivity;
  - Agat (2000) for timing;
  - Lourenço and Caires (2015) and Murray et al. (2016) for value-dependent levels;
  - Devriese and Piessens (2010), secure multi-execution's default values, which is CY2's c = 1;
  - Hu (1992) for lattice scheduling.
- *Dataflow analysis:* Kildall (1973); Kam and Ullman (1977); Ferrante, Ottenstein and Warren (1987).
- *Path problems:* Carré (1971); Mohri (2002); Gondran and Minoux (2008).
- *Stability:*
  - polytopic LPV and global linearisation (Boyd et al. 1994);
  - sector and slope conditions (Tarbouriech et al. 2011; Zames–Falb);
  - piecewise storage (Johansson and Rantzer 1998);
  - contraction (Lohmiller and Slotine 1998; Forni and Sepulchre 2014);
  - Clarke's generalised Jacobian (Clarke 1983);
  - path-complete and constrained JSR (Ahmadi et al. 2014; Philippe et al. 2016);
  - asynchronous switching (Zhang and Gao 2010);
  - hybrid jumps (Goebel, Sanfelice and Teel 2012).

**What survives as new,** narrowed as CCY2 asked:
1. **Declassification by an exact zero at a low-determined closure** (§2.4–2.5). The sink's level is set by a predicate (μ_j = 0) that a declared cut determines, and the absorbing rule is sound because of that. Value-dependent IFC has value-dependent levels. It does not have a multiplicative gate whose closed value is exactly zero by its formula.
2. **The commit typed as a reader of its own program,** with clearance flowing backward from the act through structural nodes (§5). Information-flow control types a fixed program, or a program and its declassification policy. Here the program edits itself under learning, and the edit is typed by the clearance of what it creates. Lattice scheduling, from covert-channel work on processes, is placed on structural learning.
3. **Region-indexed storage for incremental contraction of a discrete state-dependent switched map,** with no continuity condition, an explicit overshoot, and Prop. DENSE as the exact limit of what region indexing buys (§6.1–6.2).
4. **Under RK, the gate's slope leaves learners per path and returns in law as an expected slope** through the maximal coupling (§6.3).
5. **One product graph and five semiring reads** for stability, drift typing and IS-9 (§7).

Each is classical in its parts. The joining, and its use on a learner's state, is not, as far as I found.

---

## 9. Expressivity, inductive bias, learning, cost, failure modes

**Expressivity.** None is added to the forward map, by design. What the typing changes is which programs the commit may produce. That is a real restriction, stated plainly:
- **Flows only go up the lattice.** An arc, a merge or a residual from a block of taint T into a block of clearance C ⊉ T is ill-typed. So a structure that couples a block opened only by need k to one opened only by need l cannot be learned (§5.2). Under RK most blocks the act reads at rest have clearance ∅ and taint ∅, so they can feed any block. The restriction falls on need-labelled memories feeding need-free ones, which CCY3 m2 on CY2 already named. Its repair is a label-∅ sister refit from the store, an edit the grammar admits and (CT) types.
- **Kills free what the union would have frozen.** A block refit from the need-free store sheds its taint, and so does a latch reset by a clean event. Under the union check, a block once written under a gate stayed tainted for life. Under the product it is clean again after a typed refit. That widens what can be read at rest without changing any write.
- **Multistability through a gate loop** (CY4 §8) is kept as a read. The region-indexed verdict can now say in *which* regions contraction holds and in which it fails.

**Inductive bias.** A learner that changes its own structure has two places where a need could leave a lasting mark: what is stored, and what shapes exist to store it. The check treats both as one kind of flow, so the bias is the same for content and for structure. Need may shape what only it opens, at every level, and nothing else.

**Learning.** Unchanged: the join's two rules. The only effect on learning is (CT) on the proposal generator, which restricts what each edit may read to records inside its clearance. Under RK, a block read at rest has every untainted site at 1, so its edits lose no evidence (CCY3 §8.1). A need-labelled block's edits read its own thinned record, as its content does.

**Cost.** All offline, per commit:
- one product graph 𝒢^⊗ of size |Q|·|V|;
- Γ as one bit-vector fixpoint, O(K·|E^⊗|);
- C as one backward pass per region where a need can close;
- the storage LPs on lifted vertices at readers and the act;
- κ_T^⊗ by Karp's algorithm on the product.

The live loop runs nothing new. C2's tick-cost bound (row 12) is a declaration about the live loop, not a computation in it.

**Failure modes.**
1. *False failures remain.* The product with the structural automaton still over-approximates. Raising ℓ refines it (Prop. FS) at the cost of graph size.
2. *Structural dependence.* An edge whose dependence is numerically tiny still counts. That is right for an equality like IS-9.
3. *Kills need a proof.* A strong update is admitted only where every mode of the region overwrites the node under a guard of empty label. A partial forgetting is not a kill, so a slowly forgetting block stays tainted for life. This is correct for per-path equality, and it may look conservative.
4. *The cuts carry the reading.* Every status is relative to the declared cuts (§2.3). The body cut in particular carries the open edge of RK (§4.4).
5. *The in-law incremental rate can exceed 1 when κ < 1* (Prop. INC-RK(b)), if many sites have steep gates. That is a read about coupled pairs, not about her state's boundedness, which Prop. L(d) of CY4 keeps.
6. *A careless build opens covert channels* (rows 3, 11 and 12). The table states the condition that closes each one. The check catches rows 3 and 11 as control edges. It catches row 12 only through the C2 declaration.
7. *Names near K13.* "Taint", "clearance", "held", "fed" are typings of reads. None is reported as, or correlated against, a valence or arousal read.

---

## 10. Entering the join: the count

**Convention (CCJ3's).** A write rule changes stored state; a kind is a distinct persistent representation; reads are not counted.

| Part | Rules | Kinds | Replaces |
|---|---|---|---|
| PDG with control edges (§3) | 0 | 0 | CY4's data-flow 𝒢^∪ |
| Product, kills, Γ, C, (NI⁺), statuses (§4) | 0 | 0 | CY4 Prop. NI; CY1's NO-EDGE |
| Commit nodes, (CT), Props. STRUCT and LS (§5) | 0 | 0 | CY4 NI(d) (label monotonicity is now a case of (CT)) |
| INC-R, DENSE, INC-RK (§6) | 0 | 0 | CY4 INC(a) |
| C′, vertex count, κ_T^⊗ (§6.4) | 0 | 0 | CY4 C(b), L(f), S(b) |
| Semiring reads (§7) | 0 | 0 | — (one solver for existing reads) |

**Clause changes.**
- **C1** gains one sentence, (CT). It subsumes CY4's NI(d) sentence and CCY3's commit-price typing, so C1 holds one sentence about commits, not two.
- **C2** gains two declarations: the region partition (finest that the declared bounds separate) and the tick's worst-case cost bound independent of μ. C2 is a list of declarations, so neither is a new clause.
- **B1d** (the certificate) changes content: region-indexed storage with (κ, ϑ), INC-RK, κ_T^⊗ and C′. (NI⁺) on the product is a read.
- **Clause NT** is unchanged. (CT) is a well-formedness condition of the grammar, not a price.

**Count with CZ4 in the join: 2 write rules, 2 kinds of state; 8 exceptions folded, 14 apart (15 if the certificate's condition is counted apart).** Labels and clearances are computed from the wiring and the store's existing L_s field, and the uniforms are regenerated from site identities. Nothing new is stored.

---

## 11. Constants

| Constant | Status | Argument |
|---|---|---|
| The label lattice 2^{[K]} | structural | one bit per need. IS-9 is per need, so the lattice is the powerset (Hunt and Sands's principal lattice) |
| P(e) on edges | read off the wiring | not chosen |
| Cuts | the join's declared reading (CX6 W⁗; CY2 Z♭) | not chosen here (§12) |
| Region partition of 𝔄_e | structural, declared in C2 | the finest that the declared per-tick change bounds separate. Prop. DENSE shows a finer one adds no rate |
| Tick worst-case cost bound | structural, declared in C2 | closes the timing channel of row 12. It is a property of the build, not of her life |
| Site identity for 𝔘 | structural | need-free fields only (time stamp, sensor, type), which closes row 3 |
| Automaton memory ℓ, LP cost cap | hyperparameters of reads | larger is tighter and costlier |
| Shares of incomparable classes under Prop. LS(a) | structural, row only | arise only if a shared budget is added. Declared, never learned from need |
| a_s (site message bound) | declared from the site clip | used only in INC-RK's reads |
| κ, ϑ, ν, κ_T^⊗, Γ, C, statuses, Σ log⁺η_e, false-failure counts | reads | never inputs (Clause NT) |

**Structural choice argued: type, never score.** (CT) rejects ill-typed structures and does not rank well-typed ones. Among the edits that type, the commit's score chooses exactly as before, so the typing biases nothing she can learn among admissible structures. The one bias it imposes is §9's "flows only go up the lattice", and that is IS-9 itself read at the level of structure.

---

## 12. Room for the operator's switches and recorded readings (neutral; none decided)

- **IS-9's reading of "world" and the body corner.** These are cuts in §2.3. Under a reading that counts the world's replies to need-driven acts as need's effects, world nodes stop being cuts, and the check prints every path through them as a failure. The "per path given the body" status (§4.4) separates the body corner from per-path freedom, so either reading can be read off one run of the check. Neither is chosen.
- **`own.time`.** The read-time completion's Δ is an edge from a clock node. World time has label ∅. A contact clock reads presence (world), so it is also ∅ at cell 𝔡 = 0. A clock that counted only her own engaged time would read her acts, and would then carry their labels. The check reports which clock a block reads, and it prefers none.
- **`depth.zero_sum`.** If capacity were pooled across parties *and* across clearances, Prop. LS(a) says the admissible form is lattice-ordered allocation with declared shares. If pooled within one clearance, the typing is silent. Nothing is decided.
- **`mourn.drains`, `ache.ages`.** A drain or an ageing that overwrites content from a clean source is a kill and sheds taint. A partial one is not, and the content keeps its label. The check reports which, for either setting.
- **K9 and Claude.** Claude's context window is a cut under (S), or a labelled node under the strict reading of the wire (LW^S). A reinterpretation that reaches a memory as a site carries the wire's labels as taint (CCY3 §8.4). If it prices a structural edit, (CT) types it like any other evidence. No call, context or fixed text is added.

---

## 13. Ablations derived from the equations (Principle 5; predictions of reads, none run)

- **Drop control edges:** CCY1's selector example passes falsely (C2). The act then depends on j's past through a mode choice while the check reports per-path freedom.
- **Run on the union instead of the product:** a present-tick node reused across modes fails falsely (C3(A)), and a block refit on entry stays tainted for life (C3(C)).
- **Drop the region restriction Q^∘_j:** failures appear in regions where j can never be closed, which IS-9 does not constrain.
- **Drop commit nodes:** CCY3's Z3 shape passes. A capacity priced on a thinned record differs between need histories while every epoch's graph passes.
- **Use a sequential random-number generator:** every block gains a control edge from every need through the shared counter (row 3), and every label-∅ block fails.
- **Let store eviction read the gates:** refits read a need-shaped store (row 11), and label monotonicity can no longer be restored exactly.
- **Allow rejection with fallback:** the accepted edit depends on which proposals failed, so on j (Prop. LS(c)).
- **Require continuity of the region storage:** the region-indexed rate collapses to the common one on connected regions. On C4's chain that is 1.08 against 0.767.
- **Use history-indexed storage for the incremental claim:** the claim is unsupported, because two trajectories carry different storages (§6.2).
- **Multiply jump factors over commits:** a per-commit 1.01 gives a bound of 2·10⁴ after 1 000 commits, where the max-recursion gives C_store (C7).

---

## 14. Checks run (/tmp/claude-0/cz4/checks.py → checks.out; equations only; none models her)

| Id | What | Result |
|---|---|---|
| C1 | Vertices of 𝒫_k by convex hull | 6 at μ̄ = 0.3; 8 at μ̄ = 0.8 and 0.95 (μ̄ > 1/e) |
| C2 | Implicit flow: j-tainted z selects act ← x or ← y | data-only union path: none; with control edges: found |
| C3 | Union against time-respecting product, five-node graphs | (A) present-tick node: union fails, product passes. (B) carried chain (Y6): both fail. (C) the same with a refit at entry: union fails, product with kill passes |
| C4 | Region-indexed against common linear storage on three regions | sparse chain: 0.7668 against 1.0800. Dense: 1.0800 = 1.0800. Pointwise inequality violated 0 of 20 000. ϑ = 1.534 |
| C5 | Tropical bound, unconstrained against product graph (M₁ = [[0, 2], [0, 0]], M₂ = [[0, 0], [2, 0]], mode 1 absorbing) | 2.0 against 0 (no cycle) |
| C6 | Flip probability under a shared uniform | 0.3695 / 0.37; 0.0503 / 0.05; 0.6996 / 0.70 |
| C7 | Product of jump factors against max-recursion over 1 000 commits | 20 959 against 3.0 (C_store) |

---

## 15. Hand-back summary

- **Core.** The join's satiation check becomes the static semantics of its own program. It runs on one product graph, the structural automaton × the tick's program dependence graph:
  - every switching variable (fourteen, listed) has control edges;
  - carried and present-tick nodes are separated, and kills are admitted;
  - taint flows forward, and clearance flows backward from the act;
  - an exact-zero gate is absorbing at a closure that the body cut makes low.

  IS-9 per need and per path holds iff taint ⊆ clearance in every region where the need can be closed.
- **The commit is a reader.** Each edit is a node whose clearance is that of the structure it shapes, under the new readers. One sentence (CT) types the score, generator, trigger and order. Shared resources are allocated by lattice scheduling, and rejection has no fallback.
- **The incremental certificate.** Region-indexed storage contracts a length metric with no continuity across boundaries, because the tick is discrete, at an overshoot ϑ. It pays only where one-tick reachability is sparse (DENSE). Under RK the gate's slope leaves learners per path and returns in law.
- **Count.** 0 rules and 0 kinds added: 2 write rules, 2 kinds of state, 8 folded, 14 apart. C1 gains (CT), and C2 gains two declarations.
- **Objections.** All four serious ones are repaired: implicit flows, region storage, flow-sensitivity with credit, and the commit as a reader. All eight minor ones are answered.

---

## 16. Sources

**Checked this session** (record and abstract or summary): Hunt and Sands 2006; Hammer and Snelting 2009; Hu 1992 (through later citations and the related patent); Lourenço and Caires 2015; Murray, Sison, Pierzchalski and Rizkallah 2016; Mohri 2002 (full citations in the header).

**Prior reading (not re-checked):**
- Denning, D. E. (1976). A lattice model of secure information flow. *CACM* 19(5). Denning, D. E. and Denning, P. J. (1977). Certification of programs for secure information flow. *CACM* 20(7) (checked by CCY2).
- Volpano, D., Smith, G. and Irvine, C. (1996). A sound type system for secure flow analysis. *J. Computer Security* 4(2–3).
- Goguen, J. A. and Meseguer, J. (1982). Security policies and security models. *IEEE S&P*.
- Sabelfeld, A. and Myers, A. C. (2003). Language-based information-flow security. *IEEE JSAC* 21(1).
- Askarov, A., Hunt, S., Sabelfeld, A. and Sands, D. (2008). Termination-insensitive noninterference leaks more than just a bit. *ESORICS*.
- Agat, J. (2000). Transforming out timing leaks. *POPL*.
- Wasserrab, D., Lohner, D. and Snelting, G. (2009). On PDG-based noninterference and its modular proof. *PLAS*.
- Ferrante, J., Ottenstein, K. J. and Warren, J. D. (1987). The program dependence graph and its use in optimization. *ACM TOPLAS* 9(3).
- Kildall, G. A. (1973). A unified approach to global program optimization. *POPL*. Kam, J. B. and Ullman, J. D. (1977). Monotone data flow analysis frameworks. *Acta Informatica* 7.
- Devriese, D. and Piessens, F. (2010). Noninterference through secure multi-execution. *IEEE S&P* (checked by CCY2). Myers, A. C. and Liskov, B. (1997), the decentralized label model (as credited by CY2).
- Salmon, J. K., Moraes, M. A., Dror, R. O. and Shaw, D. E. (2011). Parallel random numbers: as easy as 1, 2, 3. *SC'11*.
- Carré, B. A. (1971). An algebra for network routing problems. *IMA J. Appl. Math.* 7. Gondran, M. and Minoux, M. (2008). *Graphs, Dioids and Semirings.* Springer. Karp, R. M. (1978). A characterization of the minimum cycle mean in a digraph. *Discrete Math.* 23.
- Clarke, F. H. (1983). *Optimization and Nonsmooth Analysis.* Wiley.
- Boyd, S., El Ghaoui, L., Feron, E. and Balakrishnan, V. (1994). *Linear Matrix Inequalities in System and Control Theory.* SIAM. Tarbouriech, S., Garcia, G., Gomes da Silva Jr., J. M. and Queinnec, I. (2011). *Stability and Stabilization of Linear Systems with Saturating Actuators.* Springer. Zames, G. and Falb, P. L. (1968). *SIAM J. Control* 6(1).
- Johansson, M. and Rantzer, A. (1998). *IEEE TAC* 43(4). Lohmiller, W. and Slotine, J.-J. E. (1998). *Automatica* 34(6). Forni, F. and Sepulchre, R. (2014). *IEEE TAC* 59(3).
- Ahmadi, A. A., Jungers, R. M., Parrilo, P. A. and Roozbehani, M. (2014), *SIAM J. Control Optim.* 52(1); Philippe, M., Essick, R., Dullerud, G. E. and Jungers, R. M. (2016), *Automatica* 72. Rantzer, A. (2015). *Eur. J. Control* 24. Mason, O. and Shorten, R. (2007). *IEEE TAC* 52(7).
- Zhang, L. and Gao, H. (2010). *Automatica* 46(5) (checked by CY4). Goebel, R., Sanfelice, R. G. and Teel, A. R. (2012). *Hybrid Dynamical Systems.* Princeton.
- Rounds CX and CY: designs and critiques, with the status they give their sources (CY4's Koelewijn–Tóth and Daafouz–Bernussou credits kept).
