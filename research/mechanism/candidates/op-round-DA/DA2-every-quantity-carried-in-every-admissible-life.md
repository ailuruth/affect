# DA2: Every quantity carried in every admissible life. Need's reach is stored as provenance in the strongest form the database field knows: a difference trace over a partially ordered time. Its two coordinates are the tick and the set of needs whose tilts are applied. Every carried quantity of the join (body coordinates, block statistics, places, fast copies, structure) is kept as its Möbius differences over that lattice, and is updated by the lifted form of the tick's own operators, as differential dataflow and DBSP maintain views. At a version S, nothing reads a need outside S, so every read is a read of the life in which only S ever tilted. Satiation is then a query: read the version given by the open needs. Per path, one tape uniform per tick selects the life {k : μ_k ≥ U}. This is the unique coupling under which every datum's visibility is computed by a semiring homomorphism, and it is min μ on a monomial. IS-9 holds because every lifted operator is causal in the version order. It needs no labels, no taint test and no graph analysis. Union labels, the strict wire label, (VIS), the per-label body copies and the Möbius pieces are all coarsenings or slices of this one object. CZ4's taint is its sound static abstraction. 0 new write rules, 0 new kinds of state; the run index widens from used labels to the version lattice, stored sparsely.

Designer DA2, round DA (a widening round; full pace), 2026-12-14. Slot (00-brief.md, DA2 row): *new: provenance semirings and incremental view maintenance (Green–Karvounarakis–Tannen; why- and how-provenance; differential dataflow). Need's reach as provenance. Carry and maintain, through every derived quantity, which needs a value depends on. Satiation becomes a provenance query that can be updated incrementally. Compare with CZ4's taint check.*

**Read (binding).**
- Round DA's 00-brief.md; problem-core-operation.md.
- brief.md: Goal, Long-term goal, Principles 1–10.
- problem-internal-state-v2.md (the decision and the constraints carried from IS-9); constraints.md §§1–3 with the 2026-12-01 annotations (IS-9; K9; K13).
- report.md: the summary after round CZ, Report 102, the open-questions list with its context notes.
- Round CZ: CZ4 in full (the design my slot touches); CZ1 §§0, 0.1, 2.7, 4; CZ2's eight statements, §0 and §§2.3–2.5; CZ3's §0 and (VIS); critic-CCZ2.md §§1, 2, 9 and its CZ4 section; critic-CCZ3.md §§1–3 and 14; critic-CCZ1.md §9 (its DA slots).
- From the record, to avoid restating it: CU4 §2.6 (the cube of partial twins read at the product of gates), CV1's credit row for provenance and Möbius, CX6's credit of the wire label to secure multi-execution, and CCW2's and CCU2's provenance remarks.

**Independence.** I read no other round-DA design.

**Primary sources checked this session** (web search; bibliographic record and abstract or summary only; nothing downloaded):
- Budiu, M., Chajed, T., McSherry, F., Ryzhyk, L. and Tannen, V., "DBSP: Automatic incremental view maintenance for rich query languages", PVLDB 16(7) (2023) 1601–1614 (arXiv 2203.16684). Streams over abelian groups; an incremental version of any program built from integration, differentiation and the chain rule; linear operators are their own incremental versions, and bilinear ones need three terms.
- Abadi, M., McSherry, F. and Plotkin, G. D., "Foundations of differential dataflow", FoSSaCS 2015, LNCS 9034, 71–83. Versions of data as functions over a partial order; a differential semantics by Möbius inversion over that order; types are abelian groups.
- McSherry, F., Murray, D. G., Isaacs, R. and Isard, M., "Differential dataflow", CIDR 2013. Incremental computation with a partial, rather than total, order on time (as summarised in the FoSSaCS record).
- Amsterdamer, Y., Deutch, D. and Tannen, V., "Provenance for aggregate queries", PODS 2011, 153–164 (arXiv 1101.1110). No semiring alone can annotate aggregation; values are annotated through the tensor product K ⊗ M of the semiring with the aggregate's commutative monoid.
- Green, T. J., Ives, Z. G. and Tannen, V., "Reconcilable differences", *Theory of Computing Systems* 49 (2011) 460–488 (ICDT 2009). Z-relations represent data and updates uniformly, so view maintenance is a union with a signed delta.
- Kimmig, A., Van den Broeck, G. and De Raedt, L., "Algebraic model counting", *J. Applied Logic* 22 (2017) 46–62. Weighted model counting over commutative semirings: it is correct on d-DNNF circuits under a neutral-sum condition, and on arbitrary formulas only in special semirings.

Green, Karvounarakis and Tannen (2007) is in the record (checked by CU4 and CCZ2). Everything else is prior reading, marked in §15.

**No validation was run.** One script of equation checks is in /tmp/claude-0/da2/ (checks.py → checks.out; §14). Each check evaluates a Möbius transform, a subset convolution, a least-squares fit or a Monte Carlo frequency on random or fixed numbers. None models her, another party or a situation.

**Words.** "Per path" keeps CY2's counterfactual sense: hold the world record W and her tape U fixed, and rewrite a need's whole past. "Exact" means exact for the operation as written, relative to the join's declared cuts. It never means exact against the world. The cells of IS-9's reading of "world" are carried as in CZ1. The reference is 𝔡 = 0, and the strict cell is a row. Neither is set.

---

## What the slot asks, and where each answer is

| The slot asks | Answer | Where |
|---|---|---|
| Carry, through every derived quantity, which needs a value depends on | Every carried quantity q is a finitely supported difference trace δq over 𝕍 = ℕ × 2^{[K]}. Its support in the need coordinate *is* its provenance: lineage is the union of the support, and why-provenance is the set of minimal versions at which the value equals the actual one. How much of q a set of needs owes is the size of its dividend ‖Δ_S q‖ | §1, §4.1 |
| Maintained | Every operator of the tick is lifted. A linear one acts on differences directly; a bilinear one is a subset convolution over unions; a nonlinear one is evaluated only on the union-closure of its inputs' supports. This is DBSP's chain rule on Abadi–McSherry–Plotkin's partially ordered time | §2 |
| Satiation as a provenance query, updated incrementally | A read at tick t evaluates every quantity at the version given by the present gates. A closing or opening need changes only which version is read; no stored quantity is touched. Kills are automatic: a value recomputed from need-free inputs has no differences left | §3, §4 |
| Compare with CZ4's taint check | CZ4's Γ_j is the Boolean abstraction "may a difference containing j be nonzero here", computed statically. This design computes the concrete object at runtime. The two compose: CZ4 becomes the static support predictor that tells the runtime which versions to allocate. CZ4's IS-9 obligations (NI⁺) and (CT) become one typing, version-causality, which every lifted operator has by construction | §6 |
| What it can do that the join cannot, and the reverse | §7, in both directions |
| Whether it enters the join without adding a rule or a kind | It replaces the join's labels, taint test, wire label, (VIS) draw, label copies and Möbius pieces with one object. 2 write rules, 2 kinds. The run index widens, sparsely | §10 |

---

## 0. The operation in one paragraph

Her state stays the join's X_t = (q_t, 𝒮_t): a point of the carried family 𝒬⁺ and the store. What changes is how each coordinate of the point is held. A coordinate is no longer one value. It is a value for every *version* v = (t, S), where S ⊆ [K] is a set of needs: the value it would have in the life in which only the needs in S ever tilted, on the same world record and the same tape. It is stored by its differences over the version order. The actual life is S = [K]; the need-free twin ♮ is S = ∅; CZ2's copy x^{[R]} is S = R. The tick computes each new coordinate by the lifted form of the same operator the join already uses. At version S every need outside S is read as closed. A read at tick t takes each quantity at one version, chosen by the present gates and one need-free tape uniform. The commit is lifted the same way.

**The one-line forms.** Here 𝕍 = ℕ × 2^{[K]} with the product order, and ⊑ is that order.

  version value:  q(t, S) = Σ_{(t′,S′) ⊑ (t,S)} δq(t′, S′);   dividend: Δ_S q(t) := Σ_{t′≤t} δq(t′, S),  so q(t, S) = Σ_{S′⊆S} Δ_{S′}q(t);   (TR)
  sources:  at version S, μ^{(S)}_{t,k} := μ_k(x^{(t,S)}) if k ∈ S, and 0 if k ∉ S;  every tilt, gate, response and query at S reads μ^{(S)}; body data at S read x^{(t,S)};  world inputs e_t and the tape at S = ∅;   (SRC)
  lift (linear L):  Δ_S(Lq) = L Δ_S q;   (bilinear B):  Δ_S B(a, b) = Σ_{A∪B′=S} B(Δ_A a, Δ_{B′} b);   (other F):  F(q)(S) := F(q(S)) for S ∈ ⟨supp q⟩_∪, then Möbius-invert;   (LIFT)
  presence:  a datum that exists only in some lives carries φ ∈ PosBool[X] and enters as Δ_S(contribution) = m·μ_φ(S), with μ_φ the Möbius transform of the indicator 1[φ(S)];   (PRES)
  record:  every block takes every present site at weight 1, at every version where it is present, with key κ^{(S)}_s read at that version (CZ2's KEY, versioned);   (KEY^𝕍)
  read version:  L_t = {k : μ^•_{t,k} ≥ U_t},  U_t = 𝔘(seed, t) on (0, 1];  reader ρ reads every input at (t, L_t ∪ supp G_ρ);   (VER)
  reader output:  G_ρ(μ^•_t)·f_ρ(x^{b}(t, L_t ∪ supp G_ρ));   (READ^𝕍)
  commit:  an edit's output at version S is priced on the record at versions ⊑ S;  structure is a K-relation of blocks, each block present at an up-set of versions;   (CMT^𝕍)
  compaction:  δq is kept time-compacted (only Δ_S q(t) is stored); any Δ_S may be dropped or moved up to Δ_{S∪T};   (CMP)

**The one sentence the design rests on (VC, version-causality).** Every operator of the tick and of the commit computes its output at version v from inputs at versions ⊑ v only.

(SRC), (LIFT), (PRES), (CMT^𝕍) and (CMP) each have this property by their form. (VER) reads only versions ⊆ the open set. Everything below follows from (VC) and (VER).

---

## 1. Objects

### 1.1 Tokens and the version lattice

- **Tokens.** X = {x_1, …, x_K}, one per innate body need: the satiable variables the brief allows to be innate (Principle 2, Principle 6). A token names a regulated body variable, never a situation, a behaviour or an emotion. The lattice 2^{[K]} is structural, for the same reason CZ4's label lattice is: IS-9 is stated per need.
- **Versions.** 𝕍 = ℕ × 2^{[K]}, ordered by (t′, S′) ⊑ (t, S) iff t′ ≤ t and S′ ⊆ S. This is differential dataflow's partially ordered time with a product of a total order and a Boolean lattice. In Naiad the second coordinate counts loop iterations. Here it is the set of needs whose tilts the life applies.

### 1.2 Traces

A quantity q with values in an abelian group M_q (a vector of moments, an information-form pair, a signed measure for a mixture, a vector of place probabilities) is held as a finitely supported δq: 𝕍 → M_q. Its value at v is the sum over the down-set of v (TR). The map δ ↦ q is the zeta transform of the order, and its inverse is the Möbius transform (Rota 1964; Abadi, McSherry and Plotkin 2015). For the subset coordinate:

  Δ_S q = Σ_{T⊆S} (−1)^{|S∖T|} q(T).

These are the Harsanyi dividends of the set function S ↦ q(S). They are the objects the record already met in pieces:
- CU4's cube of partial twins (dividends read at the product of gates);
- CV1's Möbius route;
- CZ1's (LW^S) and (LW^Φ) pieces;
- CZ5's dividends λ_{L,t}.

CCZ2 §1.5 asked for these to be written once. Here they are not a read built beside the state. **They are the state.**

**Why differences rather than one stored value per version.** Two reasons.
- *Sparsity in interaction order.* A quantity on which each need acts additively has nonzero dividends only at ∅ and the singletons: K + 1 entries, against 2^K distinct values per version (check D1: 6 of 32 at K = 5, with 32 distinct values). Faceted execution (Austin and Flanagan 2012) stores the values, one per facet. Differences store only the interactions that exist.
- *Linear operators act on differences directly* (§2.1). So the work per tick is paid only where differences are nonzero, which is the point of incremental view maintenance (DBSP's incremental version of a linear operator is the operator itself).

**Why a group, not a semiring, for values.** Bayesian blocks hold information-form statistics, which add and subtract, and differences of two lives are signed. A mixture is held as a finite signed measure over its components, so the difference of two lives' mixtures is a signed measure, while every version's sum is the life's own mixture, which is positive (§5.3). Semirings stay where they belong: on presence (§2.4) and on visibility (§3).

### 1.3 What provenance is, in this object

For a quantity q at tick t:
- **lineage** (Cui and Widom): Lin(q) = ∪{S : Δ_S q ≠ 0}. This is the join's union label T(s);
- **why-provenance** (Buneman, Khanna and Tan 2001): the minimal S with q(S) = q([K]). These are the lives in which the value is already what it actually is;
- **how-provenance:** the dividends themselves, each with its magnitude. A Shapley share of need j in q, Σ_{S∋j} Δ_S q/|S|, is a read (Livshits et al. 2020 for tuples). It is never an input (Clause NT).

Lineage is strictly coarser than why-provenance wherever dividends cancel. Check D2: q = 1[j or k tilted] has Δ_j = Δ_k = 1 and Δ_{jk} = −1. So q({j}) = q({k}) = q([K]): the value is already actual in a life with only j, and in a life with only k. The union label {j, k} admits neither. Cancellation is not a numerical accident. It is the normal pattern for any saturating selection (an argmax, a draft choice, a threshold), where either of two tilts alone moves the choice to the same place. CCZ3 Z2 measured per-token counterfactual labels at a mean size of 0.22 against 4 for union labels on a toy tilt. That gap is this cancellation.

---

## 2. The forward map: the tick, lifted

The tick is the join's: CW1's order, CZ1's (ONE) in its rows, CZ3's timing, CZ6's family, CZ2's keys. Nothing is reordered. Each row is lifted by the rule its algebraic type allows.

### 2.1 Linear rows

Forgetting by a known factor, adding a site's information-form contribution, summing a place's tokens, the zeta of a fast copy's pieces, a fixed readout matrix: Δ_S(Lq) = LΔ_S q, version by version, with no closure. Exponential forgetting with a need-free rate scales every dividend alike, so it never creates or removes provenance. It shrinks how much of the quantity a closed need owes, at the forgetting rate, without ever making that exactly zero. That is CZ4's failure mode 3, now with a magnitude attached (§4.2).

### 2.2 Bilinear rows

A product of two traced quantities (a gate times a reader output inside a write, a retention coefficient times a state, a likelihood term times a prior in information form) lifts as a subset convolution over unions:

  Δ_S(a·b) = Σ_{A∪B=S} Δ_A a · Δ_B b.   (UNI)

This is the union product of the subset lattice. Its correctness is the statement that the zeta transform turns union convolution into a pointwise product (check D4: max error 1.8·10⁻¹⁵ at K = 4). It is the version-lattice form of DBSP's bilinear rule. The time coordinate contributes the three-term form, and the need coordinate contributes the union convolution.

A selective state-space recursion h_t = a_t h_{t−1} + b_t x_t whose retention a_t is itself traced lifts the same way. Check D7: a 20-step recursion with a versioned retention matches per-version recursion to 4·10⁻¹⁶.

### 2.3 Other rows

The gate formula, the act's argmax, a projection (Promote ∘ Drop ∘ Lump), the HJB, a branch posterior: F(q)(S) := F(q(S)) for S in the union-closure ⟨∪_i supp q_i⟩_∪ of the input supports. The outputs are then Möbius-inverted. This is DBSP's D ∘ F ∘ I, restricted to the versions where something can differ.

**Prop. SUPP (provenance propagation is support propagation).** For every lifted row, supp_S F(q) ⊆ ⟨∪_i supp_S q_i⟩_∪.

*Argument.* At any version S not in the closure, every input equals its value at the largest closure element below S, so F's output does too, and the Möbius differences above that element vanish. ∎

So the lineage of an output is at most the union of its inputs' lineages, which is the K-relation product rule in the Boolean quotient. What lifting adds over labels is that the bound is not attained when the operator absorbs a difference: an argmax that every version answers alike has empty support whatever its inputs carried.

### 2.4 Presence: data that exist only in some lives

Some data cannot be computed at every version, because their counterfactual would need something the tick does not have:
- **World replies to an act that differs across versions,** under the strict cell of "world". At 𝔡 = 0 these are world, present at every version (⊤).
- **Claude's drafts generated from a context that differs across versions** (Clause V's voiced record).

Such a datum carries a presence annotation φ ∈ PosBool[X], the free distributive lattice on X: the formula for the lives in which this datum exists as it is. It enters an aggregate through K ⊗ M (Amsterdamer, Deutch and Tannen 2011). As differences, its contribution m sits at the Möbius transform of its indicator (PRES): a monomial ∧_{j∈S}x_j puts m at S alone, and x_j ∨ x_k puts m at {j} and at {k}, and −m at {j, k}. So presence and value traces are one object. A presence annotation is a value trace whose dividends are integer multiples of one contribution.

**Composition of presence.** A datum computed from inputs with annotations φ_1, …, φ_n exists as it is wherever all inputs do (∧). A datum produced by alternative derivations exists wherever any does (∨). This is the PosBool semiring's ⊗ and ⊕, the coarsest provenance semiring that still distinguishes alternatives from joint use.

### 2.5 Keys, per version (CZ2 placed)

CZ2's key κ_s is her label's deficit at write time, on the label's copy. Here a block takes every present site at weight 1 at every version, and its key at version S is μ^{(S)}_{t_s}, read on x^{(t_s,S)} by (SRC). A key coordinate for need k is therefore *present* only at versions containing k, since at the others μ^{(S)}_k ≡ 0 by (SRC). So it carries x_k as provenance, coordinate by coordinate.

For a linear-Gaussian keyed block y = θᵀ[1, κ] + ε, the information-form statistics split by coordinate:
- the intercept sub-block (Σ1, Σy) carries no key token;
- every entry that involves κ_k carries x_k.

A version S without k therefore reads the model without κ_k, fitted on the same sites. That is a sub-block of the same statistics, not a separate fit (check D6: error 0). This is where-provenance (Buneman, Khanna and Tan 2001): annotations on coordinates of a statistic, not only on tuples.

**CCZ3 S1 on CZ2 is closed by construction.** Keys and queries are read at the same version, on the same life's body, so they cannot disagree. This is CCZ3's repair (a), the matched copy query, as a consequence of (VC) rather than as a clause. The gate's magnitude G_ρ(μ^•) stays on her actual body (Prop. NOW of CZ2): that is the present read of Prop. B's corner, and nothing here touches it.

### 2.6 The act

The act's tilt Σ_k μ^•_k Q_k is a present read on her actual body, as in the join. Its *inputs* (beliefs, pieces, places) are read at the read version (§3). The act itself is a traced quantity: at version S it is the act chosen with only S's tilts, on the coupled tape. CX6 already evaluates this selection over subsets to compute D_r. So her emission, and every datum formed from it, carries a value trace where the counterfactual is computable, and presence where it is not (§2.4).

---

## 3. The read: satiation as a query over versions

### 3.1 The read version

At tick t, with present gates μ^•_t on her actual body and one need-free tape uniform U_t = 𝔘(seed, t):

  L_t = {k : μ^•_{t,k} ≥ U_t},   reader ρ reads at (t, L_t ∪ supp G_ρ).   (VER)

- L_t ⊆ O_t := {k : μ^•_{t,k} > 0}, since U_t > 0.
- A reader with G_ρ > 0 has supp G_ρ ⊆ O_t, so every read version is contained in the open set.
- Per path, each reader reads one whole life: every coordinate it touches is taken at the same version. CZ3's (VIS) drew each place separately, between the actual and the twin, so the act could read place A from one life and place B from another. Here the act reads one life.
- In law, a dividend Δ_S enters a read with weight P(S ⊆ L_t) = min_{k∈S} μ^•_{t,k}. That is Lipschitz-1 in μ, so the join's stability arguments in law (CZ4's INC-RK) carry over with min in place of the product.

### 3.2 Prop. IS9^𝕍 (exact zero by version-causality)

Under (VC) and (VER), for every need j, at every tick t with μ^•_{t,j} = 0, every read, and hence the act's law, is the same for any two histories that differ only in j's past and agree on the world record, the tape and every declared cut.

*Argument.*
- j ∉ L_t, and since G_ρ = 0 for any reader whose support contains j, no read version contains j.
- By (VC), the value at a version v ∌ j is computed only from values at versions ⊑ v, all without j.
- By (SRC), no computation at such a version reads μ_j (it is held at 0) or anything j tilted.
- By induction over ticks and rows, the whole down-set of v is a function of (W, U) and of needs in v.
- The tilt at t reads μ^•_{t,j} = 0, and Prop. NOW's corner is unchanged. ∎

This is secure multi-execution's soundness theorem (Devriese and Piessens 2010), stated for a lattice of executions with shared differences and a read at a level chosen at runtime by a low predicate. The predicate "j is closed" is low because the body is a cut (CZ4's Prop. LOW, kept).

**What it needs, and what it does not.**
- It needs (VC) of every row. This is a property of how each row is *written*, checked once per row kind, not per commit graph.
- It needs no taint test, no labels, no clearance, no list of selectors. Implicit flows are covered because a selector at version v is itself computed at v: a mode chosen by a need-tainted value is a different mode at a version without that need, and the selection's consequences differ with it. This is what makes execution-based multi-execution precise for implicit flows, where a static type system must add control edges (CZ4 §3).
- It needs no kill proofs (§4.2).

### 3.3 Prop. COUPLE (why one uniform, and min)

Let b_k ∈ {0, 1} be per-path draws with P(b_k = 1) = μ_k, and define the visibility of a datum with presence φ ∈ PosBool[X] as P(φ(b) = 1).
- **(a)** Under the shared-uniform coupling b_k = 1[U ≤ μ_k], the visibility is φ evaluated in the semiring ([0, 1], max, min) at x_k ↦ μ_k. A monomial gets min_{k∈S}μ_k; x_jx_k + x_l gets max(min(μ_j, μ_k), μ_l).
- **(b)** The map φ ↦ P(φ(b) = 1) is a semiring homomorphism from PosBool[X] only under a coupling in which the events {b_k = 1} are nested almost surely, that is, comonotone. For a lattice homomorphism, P(A ∪ B) = max(P(A), P(B)) on generated events, which forces the smaller event inside the larger.
- **(c)** Every coupling is grounded: visibility is 0 whenever every witness of φ contains a closed need. So IS-9 does not choose among couplings.
- **(d)** The independent coupling (the product of gates, CZ3's (VIS), CU4's cube) is a homomorphism from N[X] into (ℝ, +, ×), but not from the idempotent quotient: it charges x·x as μ² where Boolean presence has x. Evaluating it on a formula correctly is model counting, #P-hard in general and tractable on compiled circuits under a neutral-sum condition (Kimmig, Van den Broeck and De Raedt 2017). (max, min) is idempotent in both operations, so evaluating it on any formula is correct and linear in the formula.

*Check D3:* on three needs at 0.5, the monomial gives 0.5006 (comonotone Monte Carlo), 0.5 (max-min) and 0.1235 (independent). x_0x_1 + x_2 gives 0.5006, 0.5 and 0.6236. Check D8: for a disjunction, the independent coupling sees more (0.75 against 0.5), and a countermonotone one sees most (1.0). So min is the Fréchet upper bound for conjunctions and the lower one for disjunctions. The coupling is chosen for (b), compositional evaluation that can be maintained incrementally, not for maximal visibility.

**Consequence for label inflation (CCZ3's shared seam).** With three open needs at 0.5, a datum shaped by all three is read with weight 0.5, not 0.125. A datum shaped by either of two needs is read whenever either is in L_t. CCZ2's repair of (VIS), min μ, is case (a) on a monomial. Per path, (VER) is the same draw for every datum and place: the one uniform per tick that makes the whole state one life.

### 3.4 What the read gives her that (VIS) did not

(VIS) shows a labelled place either as actual or as the twin's. Between those two there are 2^K − 2 lives, and (VER) reads the one the present gates select. When the place's value is already actual at L_t, which is when its why-provenance has a witness inside L_t, the read is the actual value. Otherwise it is the value of the nearest admissible life, not the twin's. So anticipation of what follows her own emission (CZ3's purpose for (VIS)) loses only what the open needs' magnitudes withhold, never what a closed need's influence would have added.

---

## 4. Maintenance: what changes when, and what never needs recomputing

### 4.1 Per tick

New sites arrive as the tick's input delta. Each row applies its lifted form: linear rows to each nonzero dividend, bilinear rows by (UNI), other rows on the closure. In DBSP's terms the tick is the incremental operator of the view "her state", applied to the stream of sites, and the store is the input collection.

### 4.2 When a need closes or opens

Nothing stored changes. Only L_t changes, so the read moves to another version that is already maintained. A need that reopens finds its differences where it left them. This is the incremental form of the satiation query: the query's answer for every possible open set is maintained at once, and a change of gates is a change of which answer is read.

**Kills are automatic.** If a refit, a reset or a latch fed by need-free inputs makes a quantity equal at every version, its dividends above ∅ are zero by Möbius inversion, and its provenance is empty. CZ4 admits a strong update only with a proof that every mode overwrites under an empty-labelled guard. Here the fact is observed rather than proved, and it is exact.

**Partial forgetting** keeps support but shrinks magnitude: ‖Δ_S q‖ decays at the forgetting rate. CZ4 reports such a block as "tainted for life". Here the same block reports how much of it each set of needs still owes, a how-provenance read CZ4's Boolean taint cannot give. It is a read, never an input.

### 4.3 Prop. DROP (every compaction is safe for IS-9)

Setting any dividend Δ_S q to 0, or moving it to Δ_{S∪T}q, changes q(v) only at versions v ⊇ S. So a read at a version that excludes some j ∈ S is unchanged, and Prop. IS9^𝕍 still holds.

*Argument.* q(v) = Σ_{S′⊆v} Δ_{S′}q. Changing Δ_S touches only v ⊇ S. Moving it up to S ∪ T removes it from versions containing S but not S ∪ T, and adds nothing below S. Both operations are version-causal. Check D5: dropping every dividend that contains j leaves every version without j unchanged (error 3·10⁻¹⁶). ∎

So a support budget is an accuracy knob and never an IS-9 risk. It degrades reads only in lives where every need of the dropped set is open. The coarsest compaction moves every dividend of a datum up to its lineage, a single version. **That is the join's union label.** The join is this operation compacted to one version per datum; CZ2's copies are the compaction that keeps one version per used label.

### 4.4 Exact deletion from the store

Store eviction by world time (CZ4 row 11) removes sites from linear statistics by subtracting their contributions at every version where they were present: a Z-relation delta (Green, Ives and Tannen 2011). This is the summation form of exact unlearning (Cao and Yang 2015), applied to whichever versions the site occupied. A nonlinear block refits on the closure at the next commit, as the join refits now. What changes is that a reader change never forces a refit (§5.4).

### 4.5 Time compaction

Only Δ_S q(t) is stored, never the per-tick δq. Differential dataflow compacts logical times below the frontier the same way. Here every tick is below the frontier as soon as it is processed, because reads are always at the present time.

---

## 5. Learning: the tick's learners and the commit, versioned

### 5.1 Objective and credit

Unchanged: the join's generalised-Bayes step on each block, CZ3's likelihood on timing nodes, the commit's prices. Each is evaluated per version on the closure, or per dividend where linear. Credit assignment over time is the join's. What is learned per version is that life's posterior on the same sites with that life's keys.

### 5.2 What learns at which version

- **Need-free coordinates** (a block whose sites and keys carry no token) have support {∅}. They learn once, exactly as in the join.
- **Coordinates that some need touched** learn at the versions in their closure. Under COLLAPSE-type conditions (CZ2 §2.5: her commands cannot reach a label's deficits), the body's trace has no dividend on those coordinates, so the copy costs nothing. That is CZ2's COLLAPSE as a per-path, per-tick fact, not a structural one: even where reach exists, a tick on which the act was the same at every version adds no dividend.

### 5.3 Structured quantities

CZ6's bounded-branch family is held as a signed measure over components. At each version in the closure, the family's projection (Promote ∘ Drop ∘ Lump) runs on that version's measure, giving that life's family. The stored dividends are signed measures whose partial sums are the lives' families. Different versions may hold different branch counts. That is honest: in different lives a memory may have split differently. Its cost is reported as the number of atoms in the support.

### 5.4 The commit (CMT^𝕍)

The commit is one more lifted operator. An edit whose output is read at version S is priced on the record at versions ⊑ S. Structure is a K-relation of blocks, readers and arcs, each present at an up-set of versions given by its presence formula.
- An edit priced on need-free records is present everywhere.
- An edit that only a need-shaped record would accept exists only in lives containing that need. Readers at other versions never see the structure.

This is CZ4's (CT), "an edit's clearance is that of what it shapes", restated as version-causality. Its consequences come free:
- **Implicit flow through structure** (CCY3's Z3: the same data giving M = 2 under one need history and M = 1 under another) is two presences of one block, read at their versions.
- **A reader change costs no data operation.** A reader is a query on a maintained trace, so adding one with a different support reads a different version. The join must refit or split the block before the edit is accepted (CY2 COMMIT, CZ4 §5.2). This answers CCZ2's DA2 slot, "the cost of a reader change as a view-update bound": the bound is zero, and the price moves into the trace's support.
- **Lattice scheduling** (CZ4 Prop. LS) is not needed for IS-9. A shared budget allocated at version S reads only versions ⊑ S, which is Hu's order made pointwise. It remains a row if a budget must be identical across versions.
- **Rejection without fallback** (CZ4 LS(c)) is automatic. A fallback ranked by evidence is computed per version, so the fallback at a version without j does not depend on j.

---

## 6. Against CZ4's taint check, in detail

| | CZ4 (flow-sensitive labels) | DA2 (version traces) |
|---|---|---|
| Object | Bit Γ_j(q, w) on the product of the structural automaton and the PDG | Dividends Δ_S q ∈ M_q for every S, at runtime |
| Implicit flows | 14 selectors with control edges; removal only by proved identity | Covered by running each selector at each version; nothing listed |
| Kills | Admitted with a proof that every mode overwrites under an empty guard | Observed: equal values at every version leave zero dividends |
| False failures | Union ⊇ product_ℓ ⊇ … ⊇ true (Prop. FS) | None for IS-9: a read *is* the admissible life |
| Alternatives (x_j ∨ x_k) | Lost: Γ is a union | Exact, through Möbius cancellation (D2) |
| Magnitude | None (Boolean) | ‖Δ_S q‖, Shapley shares, as reads |
| Cost | Offline, per commit, O(K·\|E^⊗\|) bits | Online, per tick, proportional to support |
| Guarantee | Static, for all paths, before running | By construction, on the path run |
| Structure | (CT) on commit nodes | (CMT^𝕍), the same operator rule |

**Prop. ABS-INT (CZ4 is the sound Boolean abstraction of the trace).** Let α map a trace to the set of needs occurring in its nonzero support, α(q) = Lin(q). Then CZ4's forward taint is an over-approximation of α: Γ_j(w) = 0 ⟹ Δ_S w = 0 for every S ∋ j. CZ4's (ABS) at a closed j is the statement that a read at a version without j does not see those dividends.

*Argument.* Γ propagates along every data, control and carry edge and is killed only by strong updates. Prop. SUPP propagates support along data edges and is never larger, because absorbed differences vanish. Control edges are represented because a selector's value at each version determines its successors' values there. Strong updates make dividends vanish (§4.2). ∎

**How they compose, and what that changes in the join.**
- CZ4's analysis, run at commit time, predicts statically which (S, coordinate) pairs can ever be nonzero. The runtime allocates traces only there. This is how compilers of incremental programs use static analysis to bound the dynamic state.
- CZ4's IS-9 statement ((NI⁺) and (CT)) becomes the obligation that every row is written in the lifted algebra ((VC) per row kind). Its stability half (INC-R, DENSE, INC-RK, the tropical bound, C′) stays as written, with INC-RK's expected slope taken at min instead of the gate.
- CZ4's covert-channel rows keep their force: 3 (counter-keyed uniforms), 11 (eviction by world time) and 12 (a tick cost bound independent of μ). (VER)'s U_t is keyed by tick, and a trace's support size is a cost that depends on need, so the declared worst-case tick bound must cover the maximal support budget (§9).

---

## 7. What it can do that the join cannot, and the reverse

### 7.1 Only this operation can

1. **Read the life the open needs allow, not only the actual life or the twin.** Every place, block and copy is available at all 2^K versions at once, and the act reads one coherent life per tick.
2. **Keep alternatives.** A datum two needs could each have produced alone is read whenever either is in L_t (D2). Union labels drop it unless both are.
3. **Grade by min, not by product,** with every datum's visibility computed by one homomorphism (COUPLE). Label inflation (CCZ3: 0.125 at three needs) is removed without giving up per-path exact zeros.
4. **Change readers with no refit** (§5.4).
5. **Shed provenance without proofs** (automatic kills), and report how much is owed where provenance remains.
6. **Carry Claude's reinterpretation in every life where it is computable.** A batch of K drafts from a context present at version S yields, at each version S′ ⊇ S, the draft that life's tilt would have selected on the coupled uniforms. That is computable from drafts already in hand (CX6 already evaluates these selections for D_r). So a reinterpretation reaches lasting memory at the need-free version whenever the need-free life would have voiced *some* draft from that call: it is that draft's content, not the voiced one's, that the ∅-life holds. Creep remains, but only as the conjunction of the context words' why-provenance, which is ⊤ for every earlier word whose selection no need changed. Union labels would quarantine the whole call once any word in its context carried any label. No call, context field or fixed text is added.
   - *Illustration only, not a part:* a reading Claude offers in a call made while a need is open, among drafts where the need-free selection would have kept a different reading of the same exchange, reshapes what she holds at rest with that other reading. The voiced one reshapes only the versions that contain the need.
7. **Delete exactly** (§4.4): a site's contribution is subtracted at exactly the versions it occupied.

### 7.2 Only the join can

1. **Run at O(K) bits per datum.** Union labels are the maximal compaction of a trace. Where interactions are dense and K is large, the trace's support approaches 2^K per touched coordinate, and only compaction (Prop. DROP) brings it back. Every compaction is IS-9-safe, but each costs accuracy in the lives above it.
2. **Certify before running.** CZ4's check is static, for all paths. Here IS-9 is guaranteed for every executed path by construction, but runtime cost and support size are known only from the static predictor, not certified.
3. **Avoid counterfactual evaluation of nonlinear rows.** The join evaluates the act, the HJB and projections once (plus the twin and CZ2's used labels). Here they run on the closure.
4. **Read at full actual magnitude under every open need, without a coupling.** CZ1's in-law pieces enter the fast copy with exact expectations and no per-path draw. Under (VER) a per-path draw remains (Rao–Blackwellised in law at min). Row: read the open set's version O_t itself, which is exact, has no draw and gives up continuity of the act at μ_j = 0⁺.

### 7.3 Neither can

- Give a strict-cell life the world's replies to an act it did not take. Presence is all either has there (§2.4), and the data missing at a version are missing because the act differed. That is the same selection the join's taint filter makes.
- Remove Prop. B's corner (present reads on her actual body), which (VER) does not touch.

---

## 8. Against existing operations, in the original

**The lifting is a functor on operations.** It takes any operation written over an abelian group and returns its version-causal trace form. So the comparison has two halves: what each standard operation becomes when lifted, and what lifting adds that none of them has.

- **Softmax attention.** Its normaliser couples all keys, so it is a nonlinear row: it is evaluated on the closure, and at version S only items present at S enter the normaliser. Need placed on a *score* is then exact-zero only at versions without it. Attention alone has no way to answer "what would this output be had need j never acted". Lifted, it answers that for every j at once.
- **Linear attention and fast weights.** S = Σ v kᵀ is linear: its trace is Σ_s (presence of s) ⊗ v_s k_sᵀ, which is Amsterdamer–Deutch–Tannen's K ⊗ M exactly. **The delta rule** S(I − βkkᵀ) + βvkᵀ is bilinear in (S, β): a need-gated β lifts by (UNI), with support growing by union. DeltaNet and Titans have input-driven, need-free gates, so their traces stay at ∅.
- **S4 and Mamba.** A fixed-A SSM is linear and lifts per dividend. A selective Δ_t is bilinear with the state (D7). A need-conditioned Δ would put every coordinate of the state in that need's support at once. That is CZ4's observation in magnitude form, and Prop. DROP's budget is what contains it.
- **NTM and memory networks.** Content addressing is a softmax row. Writes at a need-dependent address are presence-annotated by the address's support.
- **Hopfield networks.** The energy is a sum over stored patterns, so it is linear in the pattern relation. Retrieval at version S uses patterns present at S.
- **Predictive coding and active inference.** A precision that depends on need is a bilinear factor on every prediction error. Lifted, every belief it touches carries that need's dividend. The join's design keeps precision need-free outside labels.
- **Secure multi-execution and faceted execution** (Devriese and Piessens 2010; Austin and Flanagan 2012; in the record). One run per level, or one facet per level. This design stores Möbius differences instead of values (exponentially fewer where interactions are of low order), reads at a level chosen at runtime by a low predicate, grades visibility by a homomorphic coupling, and maintains everything incrementally.
- **Provenance semirings** (Green, Karvounarakis and Tannen 2007). Annotations in N[X] on positive relational algebra. Here they cover presence only. Values carry dividends, which K-relations do not model (they model deletion, not modification). Aggregation goes through K ⊗ M (Amsterdamer et al. 2011). Visibility evaluates the free distributive lattice in ([0, 1], max, min), with uniqueness under (COUPLE).
- **Incremental view maintenance** (counting and DRed, Gupta, Mumick and Subrahmanian 1993; Koch's ring of databases 2010; Z-relations, Green, Ives and Tannen 2011; DBSP 2023; differential dataflow 2013 and 2015). The machinery is theirs. The second time coordinate, the set of needs whose tilts apply, and the reading of version-causality as IS-9 are not.
- **Exact machine unlearning** (Cao and Yang 2015; Bourtoule et al. 2021). Deleting data from a summation-form learner. Here nothing is deleted: every "unlearned" version is kept beside the learned one and read when the gates select it.

**What survives as new,** as far as I found:
1. **Need as a time coordinate.** Differential dataflow's partially ordered time with a Boolean lattice of tilts as the second axis, so that IS-9 per need, per path is version-causality, with no labels, taint test or graph analysis.
2. **Values and presence in one trace.** Dividends for computable counterfactuals and the Möbius transform of PosBool presence for non-computable ones, aggregated through K ⊗ M.
3. **Prop. COUPLE.** Among couplings of the gates' per-path draws, the comonotone one is the unique coupling under which visibility is a semiring homomorphism of provenance. It gives min on monomials, removes label inflation, and lets one uniform per tick choose one coherent life.
4. **Prop. DROP.** Every compaction of the trace is safe for IS-9, so union labels and per-label copies are compactions of it, and the support budget is purely an accuracy and cost knob.
5. **Prop. ABS-INT.** CZ4's taint is the Boolean abstraction of the trace, which makes the static check a support predictor for the runtime.

---

## 9. Expressivity, inductive bias, learning, cost, failure modes

**Expressivity.** The forward map of each version is the join's. What is added is that the state holds 2^K lives at once (sparsely), and that the act and every reader read the most informative life IS-9 admits at the present magnitudes. Its effective dimensionality grows with the number of need interactions the data actually produce, not with K's power set. A version-free ablation (every trace compacted to its lineage) gives back the join. The reads that differ between the two are exactly those of data whose why-provenance has a witness smaller than its lineage.

**Inductive bias.** The bias is that a need's influence is additive across the lattice until the data show an interaction. The Möbius basis puts an additive effect in K + 1 dividends, and a pairwise one in K(K − 1)/2 more. This fits a body with a handful of satiable variables whose tilts mostly act separately. Interactions are paid for only when they occur. Need never weights a datum or filters it by having been open (CZ2's sentence). It chooses which life is *read*, so it is a query, the kind of selection CZ2 allows.

**Learning.** As in §5. Every version's learner is the join's, on that version's sites and keys. No new objective, and nothing optimises any other party's expressions (Principle 6). The trace adds no learned parameter to the operation's form.

**Cost.**
- *Memory:* Σ_q |supp q| · dim M_q. With additive effects, at most (K + 1)·dim per touched coordinate. With the support budget B (a hyperparameter), at most B·dim.
- *Per tick:* linear rows O(|supp|), bilinear rows O(|supp_a|·|supp_b|) (or O(2^K K) by the fast zeta transform), nonlinear rows one evaluation per closure element. The act's evaluations over the closure are those CX6 already makes for D_r. The body's evaluations are CZ2's copies, restricted to ticks on which some dividend exists.
- *M1:* with K a handful of innate needs and B in the tens, this is tens of copies of the touched coordinates, in the range CZ2 already costed (|𝓛|·dim 𝒦). The worst case 2^K must be declared in C2's tick bound (CZ4 row 12).

**Failure modes.**
1. *Support blow-up through repeated bilinear rows.* Prop. DROP contains it at an accuracy cost in high versions, reported as the dropped mass per version.
2. *Per-path discontinuity of a read at L_t's jumps.* In law it is Lipschitz (min). The row "read O_t" is discontinuous at μ_j = 0⁺ in law too.
3. *Branch structures differing across versions* (§5.3) raise atom counts.
4. *Presence data at the strict cell* select on whether the act differed (§7.3), as the join's taint filter does.
5. *Wire creep is reduced, not removed* (§7.1 item 6).
6. *A row written outside the lifted algebra breaks (VC) silently.* This is the analogue of CZ4's careless build. Prop. ABS-INT's static predictor catches it as a support the runtime did not allocate.
7. *Names near K13.* "Version", "life", "dividend" and "presence" are bookkeeping of counterfactual executions. None is read as, or correlated with, a valence or arousal read.

---

## 10. Entering the join: the count

**Convention (CCJ3's).** A write rule changes stored state; a kind is a distinct persistent representation; reads are not counted.

| Part | Rules | Kinds | Replaces |
|---|---|---|---|
| Traces (TR) on every coordinate of 𝒬⁺ | 0 | 0 | CZ2's (RUN^𝓛) copies; the twin ♮ as a separate run (it is version ∅) |
| (SRC), (LIFT) as the tick's rows | 0 | 0 | CZ1's (LAB), (TAINT) and RK's taint test 1[T(s) ⊆ R(b)] as IS-9 devices |
| (PRES) | 0 | 0 | the wire's strict label L_s = ∪(D_r ∪ L_r) (now presence plus per-version drafts); the store's label field L_s (now a presence formula: same entry, another field type) |
| (KEY^𝕍) | 0 | 0 | CZ2's (KEY) and (LIFE); CCZ3's matched query |
| (VER), (READ^𝕍) | 0 | 0 | CZ3's (VIS); CZ1's (LW^S) and (LW^Φ) pieces (they are dividends); CZ5's dividends as a separate read |
| (CMT^𝕍) | 0 | 0 | CZ4's (CT) and Prop. LS for IS-9; split-by-reader-set refits |
| CZ4's Γ as the static support predictor | 0 | 0 | CZ4's (NI⁺) as the IS-9 verdict; its stability half kept |

**Write rules: 2.** The tick and the commit, each written once in lifted form.

**Kinds of state: 2.** The 𝒬⁺ point, whose run index widens from {•, ♮} ∪ 𝓛 to the version lattice, stored as dividends; and the store, whose entries carry a presence formula in place of a label set. A strict critic may call the widened run index a new kind. By the convention CZ2 used for its copies ("runs of a kind already indexed"), it is not. I state the widening plainly as the cost: support × dimension.

**Clauses.**
- C1 replaces RT^K(a)'s taint test with (VC) as its one IS-9 sentence.
- C2 gains the support budget B and declares the tick bound at B.
- Clause NT is unchanged: dividends' magnitudes, Shapley shares and dropped mass are reads.

The exception list (8 folded, 14 apart) is not recounted here; that is the host's (DA1). The items it holds about labels and the strict wire label become rows of (PRES) and (DROP).

---

## 11. Constants

| Constant | Status | Argument |
|---|---|---|
| Version lattice ℕ × 2^{[K]} | structural | IS-9 is per need. One axis per innate body need, the time axis as the join's |
| Value groups M_q | structural, read off each coordinate | the coordinate's own algebra (information form, signed measure) |
| PosBool[X] for presence | structural | the coarsest provenance semiring that keeps alternatives; idempotent, so evaluation is exact on any formula |
| Coupling of the read: comonotone, one uniform per tick | structural, argued | Prop. COUPLE: the unique homomorphic coupling. Row: read O_t (no draw) |
| U_t = 𝔘(seed, t) | structural | counter-keyed by tick, need-free (CZ4 row 3) |
| Support budget B; drop or move-up policy | hyperparameter | accuracy against cost; never IS-9 (Prop. DROP) |
| Block parameters, keys' coefficients, V_θ, everything learned in the join | learned, per version where traced | unchanged |
| Cuts and the "world" cell | the join's declared reading | not chosen here (§12) |

There is no hand-set table of situations, and no constant depends on any named behaviour.

---

## 12. Room for the operator's switches and recorded readings (neutral; none decided)

- **IS-9's reading of "world".** At 𝔡 = 0, exposure is present at every version. Under the strict cell it carries the act's provenance as presence. Both run on the same trace, and the difference between them is a read.
- **`own.time`, `ache.ages`, `mourn.drains`.** A clock or a drain that reads only world time is need-free and leaves supports alone. One that reads her engaged time carries her acts' provenance. A drain that resets content from need-free sources removes dividends (an automatic kill); a partial one shrinks them. The trace reports which. It prefers none.
- **`depth.zero_sum`.** A capacity pooled across versions is a row of §5.4. Pooled within a version, the trace is silent.
- **K9 and Claude.** §7.1 item 6 uses only drafts and coupled uniforms the batch already holds. Whether per-version drafts may be carried into memory at versions where they were not voiced is a reading of the wire under K9. It is offered as a row, the reference keeps it, and the row without it gives back CZ1's typing. No call, context or fixed text is added.
- **`seek.forecast`, L27, `protest.valued`, `detach`, `hostile.binds`, `bond.any`, `letgo.operator`, `attn.feeds`.** Nothing in this design touches what the act values or whom it addresses. Each switch would sit, as now, in the objective or the cuts.

---

## 13. Ablations derived from the equations (Principle 5; predictions of reads, none run)

- **Compact every trace to its lineage:** gives back the join's union labels. Reads of data with alternatives (D2-type) drop at versions where only one of the needs is open.
- **Replace the comonotone draw by independent per-place draws:** gives back (VIS) with product visibility. At three open needs at 0.5, a jointly shaped datum is read 0.125 of the time instead of 0.5 (D3).
- **Draw per reader instead of per tick:** readers read different lives in one tick. The act's inputs mix lives, which is (VIS)'s incoherence.
- **Store values per version instead of differences:** memory grows from K + 1 to 2^K per additively touched coordinate (D1), and linear rows lose their per-dividend form.
- **Write one row outside the lifted algebra** (for example, a selector computed once on the actual life and broadcast to every version): that row's consumers leak, and the static predictor (ABS-INT) flags a support the runtime lacks.
- **Price a commit edit on the actual-version record and apply it at every version:** CCY3's Z3 returns: structure chosen by a closed need's past.
- **Drop (KEY^𝕍)'s per-coordinate provenance:** a version without k reads keys on k's deficit, and the read depends on k's past deficit while k is closed. That is an IS-9 failure, caught by (VC) because the key coordinate was read at a version not containing k.

---

## 14. Checks run (/tmp/claude-0/da2/checks.py → checks.out; equations only; none models her)

| Id | What | Result |
|---|---|---|
| D1 | Möbius sparsity of an additive per-need effect, K = 5 | 6 nonzero dividends of 32; 32 distinct per-version values |
| D2 | q = 1[j or k tilted], K = 3 | dividends {j}: 1, {k}: 1, {j,k}: −1; as-actual at {j} and at {k}; the union label admits neither |
| D3 | Visibility under shared uniform, max-min and independence, three needs at 0.5 | monomial 0.5006 / 0.5 / 0.1235; x_0x_1 + x_2: 0.5006 / 0.5 / 0.6236; N[X] gives x·x = 0.25 where Boolean gives 0.5 |
| D4 | Union convolution of dividends against the per-version product, K = 4 | max error 1.8·10⁻¹⁵ |
| D5 | Drop every dividend containing j; versions without j | max change 2.8·10⁻¹⁶ |
| D6 | Information-form statistics by presence class, evaluated at O, against a fit on the admissible subset; intercept sub-block against the no-key mean | errors 1.9·10⁻¹⁵ and 0 |
| D7 | Linear recursion with a versioned retention, 20 steps, K = 3: union-convolution form against per-version recursion | max error 4.4·10⁻¹⁶ |
| D8 | Disjunction at (0.5, 0.5) under three couplings | comonotone 0.5, independent 0.75, countermonotone 1.0 |

---

## 15. Sources

**Checked this session** (record and abstract or summary): Budiu, Chajed, McSherry, Ryzhyk and Tannen 2023 (DBSP); Abadi, McSherry and Plotkin 2015; McSherry, Murray, Isaacs and Isard 2013 (through the FoSSaCS record); Amsterdamer, Deutch and Tannen 2011; Green, Ives and Tannen 2011; Kimmig, Van den Broeck and De Raedt 2017 (full citations in the header).

**In the record:** Green, Karvounarakis and Tannen 2007 (PODS; checked by CU4 and CCZ2); Devriese and Piessens 2010 (checked by CCW2); Austin and Flanagan 2012; Hoeffding 1948 and Owen 1972 (CV1); Rota 1964 (CX6); rounds CU–CZ, designs and critiques, with the status they give their sources.

**Prior reading (not re-checked):**
- Buneman, P., Khanna, S. and Tan, W.-C. (2001). Why and where: a characterization of data provenance. *ICDT*.
- Cui, Y. and Widom, J. (2000). Practical lineage tracing in data warehouses. *ICDE*.
- Cheney, J., Chiticariu, L. and Tan, W.-C. (2009). Provenance in databases: why, how, and where. *Foundations and Trends in Databases* 1(4).
- Gupta, A., Mumick, I. S. and Subrahmanian, V. S. (1993). Maintaining views incrementally. *SIGMOD*.
- Koch, C. (2010). Incremental query evaluation in a ring of databases. *PODS*.
- Suciu, D., Olteanu, D., Ré, C. and Koch, C. (2011). *Probabilistic Databases.* Morgan & Claypool.
- Livshits, E., Bertossi, L., Kimelfeld, B. and Sebag, M. (2020). The Shapley value of tuples in query answering. *ICDT*.
- Cao, Y. and Yang, J. (2015). Towards making systems forget with machine unlearning. *IEEE S&P*. Bourtoule, L. et al. (2021). Machine unlearning. *IEEE S&P*.
- Fréchet, M. (1951) and Hoeffding, W. (1940) on the bounds of joint laws with given margins.
- Hu, W.-M. (1992), lattice scheduling (as credited by CZ4). Denning (1976); Hunt and Sands (2006), as credited by CZ4.

---

## Hand-back

- **Core.** Every carried quantity is a Möbius difference trace over (tick × the set of needs whose tilts apply), maintained by the tick's own operators in lifted form (DBSP and differential dataflow on a partial order). Provenance is the trace's support. Why-provenance is exact through cancellation, and magnitudes are dividends. Satiation is a read at the version the present gates select: one tape uniform per tick, L_t = {k : μ_k ≥ U_t}. That is the unique homomorphic coupling, min on monomials. IS-9 holds per path by version-causality, which every lifted row has by form. Every compaction is IS-9-safe.
- **Against the join.** It replaces labels, the taint test, the strict wire label, (VIS), CZ2's copies, and the Möbius pieces and dividends, which are all compactions or slices of the trace. CZ4's taint becomes its static Boolean abstraction and support predictor. Reader changes need no refit. It costs support × dimension and counterfactual evaluation of nonlinear rows. The join is its cheapest compaction.
- **Count.** 2 write rules, 2 kinds of state. The run index widens from used labels to the version lattice, stored sparsely. C1's IS-9 sentence becomes (VC), and C2 gains the support budget.
