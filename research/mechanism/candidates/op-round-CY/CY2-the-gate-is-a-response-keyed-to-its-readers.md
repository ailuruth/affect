# CY2: The gate is a response, keyed to its readers. A need may decide which data a memory takes, and only for memories that this need alone opens. Every other gate is held at one, so the reference design charges every site and no block locks in. What a memory does with what it took never reads a need. Every statistic of the memory is then free of every need outside its readers, on every path. That covers age with its resets, jump mass, the hazard's labels and takeover times, not only linear sums.

Designer CY2, round CY (deepening; full pace), 2026-12-14. Slot (00-brief.md, CY2 row; deepens CX1 and CX6): *one reference design per block. Decide, by argument, whether a continuous gate is a response, a tempering or a weighting. Key every weight to readers, not writers, so that no positivity corner breaches IS-9. Make it exact per path, not only in law. Avoid lock-in for blocks gated by different needs, and cover age resets as well as linear statistics. Credit Rubin and off-policy estimation. Stay neutral on `own.time`.*

**Read (binding).**
- Round CY's 00-brief.md and problem-core-operation.md.
- brief.md: Goal, Long-term goal, Principles.
- problem-internal-state-v2.md, and constraints.md §§1–3 with the 2026-12-01 annotations (IS-9; K13).
- report.md: the summary after round CX, Report 100 and the open-questions list.
- Round CX:
  - CX1 in full;
  - CX6 §§0–2.8, 4–8 in full and the rest skimmed;
  - critic-CCX1.md §§1–3, 8–11;
  - critic-CCX2.md §§1, 2, 7–9;
  - critic-CCX3.md §§1, 2, 7–10, 14.

**Independence.** I read no other round-CY design.

**Primary sources.** Three web searches this session; abstracts or records were seen and nothing was downloaded:
- Bissiri, Holmes and Walker (2016), general Bayesian updating, of which a tempered (power) likelihood is an instance;
- Wager, Wang and Liang (2013), on dropout's expectation as an adaptive regulariser;
- Balle, Barthe and Gaboardi (2018), on privacy amplification by subsampling.

Every other work is prior reading, marked in §12.

**No validation.** Six equation checks are in /tmp/claude-0/cy2/checks.py, with output in checks.out (§11). Each evaluates an identity on random numbers. None models her, another party or a situation.

**Words.** "Per path" means equality on every realisation. "In law" means equality of distributions or expectations. Two per-path senses are used and kept apart:
- **record-relative:** the map from a memory's record to its state reads no need;
- **counterfactual:** holding the world record and her uniforms fixed, rewriting a need's whole past leaves the memory unchanged.

The second is the stronger sense, and it is what CY2 claims for every need outside a block's readers.

---

## What this design is, in seven statements

1. **Outside a block's readers, response, tempering and weighting are the same question, and its answer is a constant (Prop. DISSOLVE).** Fix a block b and a need j that does not gate every reader of b. A site rule leaves b counterfactually free of j on every path iff the rule's dependence on μ_j is constant. A response, a tempering and an importance weight that are constant in μ_j are all "take the site at a fixed level c_j".
   - Positivity requires c_j > 0.
   - The information taken increases with c_j.
   - At c_j = 1 the rule is the plain likelihood, which is optimal under correct specification (Shimodaira 2000).
   - So c_j = 1. CX1's J_b, CX5's exclusion and CX6's clock all hold such gates at 0. That is the one constant that charges nothing, so it locks blocks in.
2. **Inside a block's readers, the gate is a response, not a tempering or a weighting (Prop. RESP).** IS-9 is silent there, because no reader of b is evaluated while those needs are closed. The choice rests on the operation's semantics:
   - Thinning at the gate's value has, in expectation, exactly the tempered score and curvature (check K1).
   - Per path, the thinned state is a Bayes posterior of its own record, which Rubin's first tier covers.
   - The tempered state is a power posterior whose location moves deterministically with past need (K2).
   - An importance weight is exact only in law (Prop. NP of CX1).
3. **The one site map (RK).** Site s enters block b with response r^b_s = 1[U_s ≤ G_s(μ^{⟨R(b)⟩})], at weight 1, as its observed-data message. Here:
   - R(b) is the intersection of the gate supports of b's readers (CX6's reader set);
   - μ^{⟨R⟩} holds every gate outside R at 1;
   - U_s is one uniform per site, drawn on her tape from the site's identity.

   A site whose datum was shaped by a need outside R(b) is typed missing for b (its *taint*, §2.3).
4. **One record per block, so every statistic is per path (Prop. ANY).** Evidence, age, injected mass, the hazard's labels, takeover times and resets are all functionals of the same record. That record is counterfactually free of every need outside R(b). So every measurable functional of it is free of them too, nonlinear ones included. CX6's second label, typed resets, need-free centre and retired branch are no longer needed in the reference.
5. **No positivity corner, no lock-in (Prop. POS♭).** Whenever any reader of b is non-zero, every untainted site type of b has positive response probability. This covers a block whose site types are gated by different needs, and a block read at zero deficit whose every site is gated: R(b) = ∅, so every gate is held at 1. The only block that gathers no record is one whose world presents no site, and that is where `own.time` sits (§9). It is not decided.
6. **Estimands typed, credits placed (Prop. EST).**
   - Every class-2 block estimates a law of the world from its record. Its response is known, recorded and sequentially randomised, so it is ignorable for the likelihood (Rubin 1976, first tier; sequential ignorability of adaptive designs).
   - The design statistics are statistics of the block's own reference design, so they need no correction.
   - An estimand defined under a counterfactual design of her *acts* is an off-policy estimand (Robins' g-formula; per-decision importance sampling). It is identified in law by her exact act-law ratio and per path by nothing (CX1's Prop. NP). Such estimands arise only in the cells of the recorded reading on exposure, which stay unset.
7. **The count.** 2 write rules and 2 kinds of state. 0 learned parameters. 8 exceptions folded, 14 apart.
   - Removed from the reference: CX6's (DES) site weight (it becomes a row), w^R, τ^R_∘, θ^ν, the permanent retired branch, CX1's (REF) and its positivity corner.
   - Added: one typing clause (RT♭) replacing CX6's Clause RT. Taints and labels are read off the wiring. The uniforms are derived from site identities, so nothing is stored.

---

## 0. The operation in one paragraph

Her state is X_t = (q_t, 𝒮_t): one point of the carried conditional-Gaussian family 𝒬⁺ and the store (CX6 §0). Two rules change it: the tick and the commit. The tick's order is CX6's. CY2 changes one thing, which message each block takes from each site, together with the typing that follows from it:

  r^b_s = 𝟙[T(s) ⊆ R(b)] · 𝟙[U_s ≤ G_s(μ_{t_s}^{⟨R(b)⟩})],   U_s = 𝔘(seed, id(s)),   (RK)
  b's record: 𝓡_b(t) = {(s, t_s, R^{obs}_s y_s) : r^b_s = 1, t_s ≤ t},
  b's state: x^b_t = Φ_b(𝓡_b(t), t),   Φ_b the same map in every life (ℛ♯ in timestamp order, with observed information),   (ONE♭)
  a reader ρ of b contributes G_ρ(μ_t)·f_ρ(x^b_t).   (READ)

Here:
- μ^{⟨R⟩}_k = μ_k for k ∈ R and 1 for k ∉ R.
- G_s and G_ρ are the existing gate monomials of the site and of the reader, with supports supp G.
- R(b) = ∩_{ρ reads b} supp G_ρ, as in CX6 §0.1.
- T(s) is the site's taint (§2.3).
- R^{obs}_s is the causal observation operator of §2.4.
- 𝔘 is a counter-based uniform generator keyed by the site's identity.

The gate thus moves from the write to the read. At the write it can only decide *which* data a memory takes, and only for needs that gate every reader of that memory. At the read it multiplies the reader's output, as it always did.

---

## 1. Objection ledger: every serious objection the three CX critics raised against CX1 and CX6

### 1.1 Against CX1

| Critic, objection | Disposition | Where |
|---|---|---|
| **CCX1 S1.** (R-lat) fails for window-level typing: a window typed occluded by an emission late in it discards samples she had already read, which is MNAR | **Repaired by causal typing.** A sample's observation operator may depend only on emissions drawn before the sample was read: occlusion and the envelope rung are decided per sample, from the emission over [σ − L, σ]. A window's pre-emission prefix stays observed with its own message. The response draw r^b_s reads μ at t_s, which is a function of the record before t_s and of her uniforms. SELF-MAR then holds as CX1 stated it | §2.4, Prop. SELF-MAR♭ |
| **CCX1 S2.** (REF)'s common divisor is the wrong lattice operation: sites gated by k and by l give J_b = ∅, and the block locks in | **Replaced.** The reference is keyed to readers (R(b)), and gates outside it are held at **1**, not 0. The lattice question disappears: at R(b) = ∅ every site type is charged (K3, K3b) | §2.1, Prop. POS♭ |
| **CCX1 S3.** Prop. DE covers linear statistics only. The age with resets at takeovers and the injected mass are not linear | **Repaired at the root.** The record itself is counterfactually need-free outside R(b), so every measurable functional of it is too, including the age with resets, the mass, the hazard's labels and the takeover times (K4). No path-level weight is needed | Prop. ANY |
| **CCX2 S1.** The design tier is not Rubin's second tier. It is an off-policy estimand | **Accepted and restated as estimand typing.** Rubin's first tier covers the responses that need draws. Design statistics refer to the block's own reference design, which needs no correction. Off-policy identification (the g-formula, per-decision ratios) is credited and confined to estimands defined under a counterfactual design of her acts, in law | Prop. EST, §7 |
| **CCX2 S2.** The reference comes from sites in CX1 and from readers in CX5 and CX6 | **Readers.** R(b) is the label. Sites enter only through their taint and their gate restricted to R(b) | §2.1 |
| **CCX3 S1.** The positivity corner is an IS-9 breach, from keying J_b to writers | **Gone.** A block read at zero deficit has R(b) = ∅. Every gate is held at 1 on its sites, so its record and clock are free of every need, per path (Prop. Z♭) | Props. POS♭, Z♭ |
| **CCX3 S2.** A continuous gate weight is a tempering, not a response | **Decided by argument:** outside the label every per-path rule is a constant, and the constant is 1. Inside the label, the gate is drawn as a response by thinning on the tape (CCX3's own repair, now keyed to readers) | Props. DISSOLVE, RESP |

### 1.2 Against CX6

| Critic, objection | Disposition | Where |
|---|---|---|
| **CCX1 S1.** CERT(a)'s tick-uniform r does not follow from joint PSD site curvature (K10: γ/m up to 1 000) | **Repaired as CCX1 offered.** A bounded information ratio β̄_ba per site type is declared in C2, with one r satisfying Σ_aβ̄_ba r_a ≤ r_b. As a read, the per-mode common r is checked by a linear program at each commit, and the share of ticks above β̄ is reported. RK makes this finite: a block's site curvature now enters at 0 or 1, never at a continuous μ, so the modes per block are the finite set of response patterns, not the need cube. Lifetime claims under a moving kernel take CX3's union typing and filtered fibre, which CY4 extends. CY2 only removes the continuous gate from learners' Jacobians | §5 |
| **CCX1 S2.** Weighted-conformal coverage needs the leak's law given the descriptors to be invariant, which need breaks (K11) | **Repaired as CCX1 offered.** Inside 𝔈, the rung uses the maximum of the conformal bound and a declared physical bound over the descriptor cell. The condition leak ⫫ y \| 𝔡(y) is booked in A1, with a stratified coverage read, and coverage is stated as marginal (CCX2 m2). RK does not touch the ladder | §5 |
| **CCX2 S1.** Per-tick Γ_t and the ‖ΔT‖ term miss switched Jordan chains | **Adopted:** CX3's union typing (Γ^∪, Rothblum on N^∪) and the filtered fibre for lifetime claims; SC per window for rates. That is CY4's slot. CY2 contributes the finite mode set | §5 |
| **CCX2 S2.** (DES) is weighting made the reference, then clipped, so it is not exact. It contradicts CX1 | **Decided:** evidence is unweighted in the reference (Prop. DISSOLVE: per path needs a constant). (DES) becomes a row, stated as "exact before clipping; clipped at ϖ̄ with bias booked; in law only", crediting truncated importance sampling (Ionides 2008) | §7 |
| **CCX3 S1.** RT(b) admits gated sites at G_s(μ) while RT(e) excludes them, and (DES) is exact only in law | **One clause, RT♭, replaces RT(b) and RT(e).** No site enters any block at a need-valued weight. Selection is a recorded response keyed to the label. No class-2 block carries an importance weight. Prop. G⁗'s "per path" becomes true in the counterfactual sense for every need outside R(b) | §2.2, Prop. Z♭ |

### 1.3 Minor objections

| Source | Disposition |
|---|---|
| CCX1 m1 (CX1): (RΣRᵀ)⁻¹ singular | R^{obs}_s is a selection matrix in ℝ^{r×n_s}: A^{obs} = HᵀR^{obs⊤}(R^{obs}ΣR^{obs⊤})⁻¹R^{obs}H |
| CCX1 m2 (CX1): ω assumes an energy linear in μ | Only in the rows (§7): ω^J = e^{E_μ(u) − E_{μ^J}(u)}Z_μ/Z_{μ^J}, with E the full act energy, labelled pieces included |
| CCX1 m3 (CX1): exp ΣD₂ needs deterministic D₂ | Rows only: E_{P^J}[Π_τe^{D₂,τ}] with predictable D₂,τ, ≤ exp Σ sup D₂,τ |
| CCX1 m4 (CX1): Prop. Z against POS(d) | POS(d) no longer exists (Prop. POS♭) |
| CCX1 m5 (CX1): thinning products non-negative only if X ≤ c | The mark bound X_n ∈ [0, c] is stated (PT′ needs it anyway) |
| CCX1 m6 (CX1): finite-sample support | Taken as CX6's conformal region 𝔈, with miscoverage in A1 |
| CCX2 m1, m3 (CX1): credits | The Poisson estimator (Wagner 1988; Beskos, Papaspiliopoulos and Roberts 2006; Fearnhead, Papaspiliopoulos and Roberts 2008); exp D₂ as importance-weight variance (Cortes, Mansour and Mohri 2010; Metelli et al. 2018); truncated weights (Ionides 2008) |
| CCX3 m1 (CX1): unit at satiation per tick, not per statistic | In the reference no weight exists. In the rows: "unit on satiated ticks; in law at satiation" |
| CCX3 m2 (CX1): the reset at a takeover is untyped | Resets are functionals of the one record, so need-free per path (Prop. ANY) |
| CCX3 m3 (CX1): (R-closed) against Principle 7 | (R-closed) is stated at feature level. Every site datum and every reflex input is a function of stored feature streams. Anything else is a typing error the store's schema rejects. This is also what lets RK take a site at 1 when its writer's gate was closed (§2.3) |
| CCX1 m1 (CX6): hybrid design | No act weight in the reference, and gates outside R(b) are at a constant. The reference is the design of a life with the same world and the same uniforms in which those gates were held open |
| CCX1 m2 (CX6): the centre carries need at first order | There is no separate centre. The single record is need-free outside R(b), so any centre computed from it is too |
| CCX1 m3 (CX6): her own row fitted on draws from its own law | The habit reads the copy of a_{0·} frozen at the last commit. The tick fits the live copy on chain draws of that fixed law, which is an ordinary M-estimate, and the commit swaps them. No new rule: the commit already swaps structure |
| CCX1 m4 (CX6): V_θ Lipschitz | Declared in C2 |
| CCX1 m5 (CX6): rung and mask per window | Causal per-sample typing (§2.4) |
| CCX2 m1 (CX6): credits | The effective reader set of the decentralized label model (Myers and Liskov 1997); coeffects (Petricek, Orchard and Mycroft 2014); the lattice model of information flow (Denning 1976); noninterference (Goguen and Meseguer 1982) |
| CCX2 m2 (CX6): ratio estimated; coverage marginal | Both stated (§5) |
| CCX2 m3 (CX6): the corner is locked unless `own.time` | No gate-made corner remains. Only world-absent data leave a block without record, which is `own.time`'s place, undecided |
| CCX3 m1 (CX6): (MASK) by window drops his face while she speaks | Masks are per sensor and per physical subspace of her own emission (her voice on the shared audio sensor; her render only on declared reflection paths of the camera). The full answer is CY6's slot; RK is compatible with either |
| CCX3 m2 (CX6): readers change at commits | Prop. COMMIT: a commit that shrinks R(b) refits b from the store with the same uniforms. That is exact per path where the store holds b's sites. Otherwise the commit splits b |
| CCX3 m3 (CX6): the R-labels' second-order route | Gone: there is one label, read from one need-free record |

All twelve serious objections against CX1 and CX6 (CX1: CCX1 3, CCX2 2, CCX3 2; CX6: CCX1 2, CCX2 2, CCX3 1) are answered above, none by a new rule, kind, call or text.

---

## 2. The operation

### 2.1 Labels, keyed to readers

A **reader** is any place where a carried quantity enters a computation that writes state or acts (CX6 §0.1): her own law, the act copy, a gate, the act's costs, a body run, a learning site, an accountable law, the access step. Each has a gate monomial G_ρ(μ) = Π_kμ_k^{e_{ρk}}, with support supp G_ρ. The **label** of a block is

  R(b) := ∩_{ρ reads b} supp G_ρ.   (LAB)

It is read off the typed graph of the tick, and it changes only at commits. A hyperparameter block (a hazard pool, a pool of survival shares) is a block whose readers are its members' steps. Its label is the intersection of its members' labels. Since members feed it data, its taint condition forces pools to be formed per label, which is CX6's ψ_{(j,R)} made strict.

**Why readers.** IS-9 is a statement about effects on what she does. A block can affect the act only through its readers, and at μ_k = 0 every reader with k in its support is exactly 0. So k may shape b only if *every* reader of b carries k. This is the intersection, and it is the effective reader set of the decentralized label model (Myers and Liskov 1997), here over needs instead of principals.

### 2.2 The typing clause RT♭ (replacing CX6's Clause RT and CX1's (d″))

> **RT♭. Each quantity takes its data and its gate from whoever reads it.**
> - **(a) What it may take.** Beliefs may take an imputation (class 1). A satisfier takes observation at weight 1 from samples free of her own emission, per sensor and per subspace. Every block books only the observed-data information of the samples it takes (Prop. FILL, CX1).
> - **(b) Which sites.** A block b takes site s iff its taint lies in its label, T(s) ⊆ R(b), and its response r^b_s = 1[U_s ≤ G_s(μ^{⟨R(b)⟩}_{t_s})] fires. A taken site enters at weight 1.
> - **(c) Its statistics.** Information age, injected mass, hazard data, branch weights, takeovers and resets are functionals of b's record and of time only.
> - **(d) Its gate.** A gate reads her actual body's deficit through a positive bounded learned gain (CW2's smooth gate). It multiplies readers. It never weights a site.
> - **(e) Its estimand.** A block estimates a law of the world given its record. An estimand defined under a counterfactual design of her acts is a row, identified in law only (§7).

At R(b) = ∅ and with no gated sites, this is CX6's RT at its R = ∅ cell. What changes is what happens to gated sites:
- in CX6 they are evidence at G_s(μ) and not age;
- in CX1 they are evidence at G_s(μ) and age at the J_b reference;
- here they are evidence and age at weight 1 for blocks whose readers do not all carry their gates, and thinned by those gates for blocks whose readers all do.

### 2.3 Taints: what the datum itself carries

A site's datum y_s is a function of the store and, possibly, of blocks: a residual against a block's prediction, an event of a block's label, a member's event in a pool. Its taint is

  T(s) := ∪_{b′ read in computing y_s} R(b′)  ∪  T_comp(s),   (TAINT)

where T_comp(s) is the set of needs whose gates enter the computation of y_s itself. By the audit of CX6 §3.3, no need enters a datum's computation in the join (need enters only gates, the act's tilt, the labelled pieces and Claude's wire), so T_comp = ∅ as the join stands. It is written in so that a later perception that is conditioned on need stays typed: such a datum would carry the needs that condition it.

Her acts shape what reaches her. That route is **exposure**, and how it is counted is the recorded reading on "world" (cell 𝔡). At the reference cell 𝔡 = 0, exposure carries no taint (§7).

**The rule is the lattice model of information flow** (Denning 1976). Needs are labels, blocks are containers, a site may flow into b only if its label is below b's (T ⊆ R), and a gate on a reader is where a label is absorbed: a reader gated by μ_k outputs exactly 0 at μ_k = 0. Noninterference (Goguen and Meseguer 1982) is then IS-9 per need, per path (Prop. Z♭).

**(R-closed) at feature level** (CCX3 m3 on CX1). Every site datum is a function of stored feature streams and of blocks. So a site whose writer did not score it while a gate was closed is still in the store, and a block that takes it at 1 reads it at its next step (Prop. LAZY). A gate decides who takes a datum, never whether it is recorded.

### 2.4 Causal observation (CCX1 S1 on CX1; m5 on CX6)

For a sample at time σ on a shared sensor, the observation operator R^{obs}_σ (a selection matrix, CCX1 m1) and its rung are functions of her emission over [σ − L, σ] only. L is the declared echo tail, and 𝔈's envelope test applies to that emission. A window is a set of samples, each typed this way. Its message is the sum of its samples' observed messages, so a prefix before her emission is observed as itself.

**Prop. SELF-MAR♭.** Let 𝓡 be her full record (observed shares, emitted acts, gates as computed, uniforms). For every sample and every block:
- R^{obs}_σ is a function of emissions drawn before σ was read;
- r^b_s is a function of U_s and of μ_{t_s}, which reads the record before t_s.

So p(R^{obs}, r | y, 𝓡_{<t}) = p(R^{obs}, r | observed part, 𝓡_{<t}), which is sequential MAR. The parameters of this selection are her program and uniforms, which are distinct from the world's θ. By Rubin's first tier, the selection is ignorable for every block's likelihood. ∎ This is CX1's derivation with its (R-lat) made a typing constraint, as CCX1 asked.

### 2.5 The block's step, from its record

Φ_b is CX6's ℛ♯ with one record:
- (R0) it is stepped at the ticks at which b takes a site, in timestamp order;
- (R1)–(R5): the three components, conditioning at each component's centre, exact evidence, collapse and read;
- information age δτ_b = d_b⁻¹tr(K_b⁻¹A^{obs}_s) per taken site;
- injected mass π_b = 1 − [S_j(τ_b)/S_j(τ_{b,∘})]·exp(−q_jΔ_b − κ_jδτ̂_b), with S_j(τ) = s_j + (1 − s_j)(1 + τ)^{−α_j} and pool (j, R(b));
- a reset of τ_b at the takeover w ≥ 1 − ε_N, which is now itself a functional of the record.

The **read-time completion** applies the prior over change accrued between b's last taken site and the read time t, through q_jΔ. That is a function of the record and of t. Whether Δ counts world time or contact time is `own.time`'s place (§9).

**Prop. LAZY (when the step runs does not matter).** If Φ_b processes taken sites in timestamp order with their stored times, and a read applies the completion to t, then the state read at t is the same whatever ticks the step actually ran on. So a reactivation schedule that need shaped does not reach the state. *Argument:* each step is a function of (state, site, time stamps), and the composition over the same time-ordered sequence is the same. ∎

What this removes from CX6 §2.5:
- the R-sub-message (the record *is* the R-typed message);
- the second label w^R, τ^R_∘ and the R-resolution event;
- θ^ν and the permanent retired branch (a centre of the one record is need-free outside R(b));
- the "R-labels' second-order route" (NF^R(c)), which existed only because evidence and clock read different streams.

---

## 3. Propositions

### 3.1 Prop. DISSOLVE (outside the label, every per-path rule is a constant; the constant is 1)

Fix b, a need j ∉ R(b), and a site s with j ∈ supp G_s. Consider any site rule m(μ, U, y) by which s enters b: a response 1[U ≤ p(μ)], a tempering power g(μ), or a weight w(μ, ·). Hold the world record W and her uniforms U fixed.

- **(a)** b's state is counterfactually invariant to μ_j's whole past on every path iff m is constant in μ_j.
- **(b)** Among constant rules, a response at c_j, a tempering at power c_j and a weight c_j agree in expected score and curvature. Positivity (the site enters with positive probability or weight) holds iff c_j > 0.
- **(c)** The expected observed information taken is c_j·A^{obs}, increasing in c_j. At c_j = 1 the three coincide exactly (no draw, no power, no weight), and the block is the plain posterior, which Shimodaira (2000) shows is asymptotically optimal under correct specification.
- **(d)** Hence c_j = 1. CX1 (J_b), CX5 (𝒦_b) and CX6 (R(b) for the clock) all use c_j = 0, the unique constant that charges nothing.

*Argument.*
- (a) "If": the rule does not read μ_j, and by induction no input of b does (Prop. ANY).
- (a) "Only if": a response flips for some U in the band between p(μ) and p(μ′); a tempering moves the posterior's location when there is a prior (K2); a weight that varies with μ_j enters the state per path (CX1 Prop. NP; CCX3 Y4).
- (b), (c): linearity of E over the draw (K1), and the definitions.
- (d): (b) and (c). ∎

**What it settles.** The slot's question, "response, tempering or weighting?", has no content outside the label. The answer there is: none of them, because the gate is held at one. The question has content only inside the label, which Prop. RESP settles.

### 3.2 Prop. RESP (inside the label, the gate is a response)

For k ∈ R(b), take r^b_s = 1[U_s ≤ G_s(μ^{⟨R(b)⟩})], with G_s restricted to R(b).
- **(a) Same first-order dynamics as tempering.** E_U[r^b_s·(u, A)] = G_s(μ^{⟨R⟩})·(u, A) (K1). Thinning is the unbiased randomisation of the tempered site. The tempered message is its Rao–Blackwellisation over U, as dropout's expectation is a regulariser (Wager, Wang and Liang 2013).
- **(b) A posterior per path.** The thinned state is the generalised-Bayes posterior of b's record with weight 1 on every taken site. By Prop. SELF-MAR♭ and Rubin's first tier, it is the selection-model posterior given what b observed.
  - The tempered state is the power posterior with path-varying powers G_s(μ_{t_s}). That is a generalised-Bayes update with a loss weighted by past need (Bissiri, Holmes and Walker 2016), but not the posterior of any model of the world given a record, and its location moves deterministically with past need (K2).
- **(c) One map for every block.** Under RESP, Φ_b has no μ argument for any block. FILL then holds literally, because the information booked is observed information, never μ·A.
- **(d) Nested records.** Records nest across labels (Prop. NEST).
- **(e) A finite mode set for the certificate.** A block's curvature takes the values of its response patterns, not a continuum in μ (§5).
- **(f) Priced selection.** The selection is a recorded draw. The ledger (CY3's slot) can charge it as subsampling, which amplifies privacy (Balle, Barthe and Gaboardi 2018), instead of as a hidden mark.

The price is variance: per site, information A with probability p and 0 otherwise, against p·A deterministically. That is the dropout price, and Wager et al.'s first-order account bounds it.

**IS-9 is silent here,** because b is not read while any k ∈ R(b) is closed. RESP is chosen for (b)–(f), not for IS-9. Tempering inside the label is kept as a row (§7), and it is IS-9-admissible.

### 3.3 Prop. NEST

If R ⊆ R′ and two blocks of labels R and R′ share a site type, their records satisfy 𝓡(R′) ⊆ 𝓡(R) on every path. *Argument:* G_s(μ^{⟨R′⟩}) ≤ G_s(μ^{⟨R⟩}), since more factors in [0, 1) appear, and one U_s is shared. ∎ (K5.)

So a memory that more needs open is a sub-record of one that fewer needs open. A commit that splits b by reader set (CX6 §1.5) therefore creates nested sub-records, never contradictory ones.

### 3.4 Prop. ANY (every statistic, per path, per need outside the label)

For every block b and every j ∉ R(b), every measurable functional F(𝓡_b(t), t) is counterfactually invariant to the whole past of μ_j on every path, given W and U. This includes:
- the posterior moments;
- branch weights and takeover times;
- the age with its resets;
- the injected mass;
- the hazard's labels and its event and exposure counts;
- anything read from them.

*Argument.* Induction over the tick order and time. Suppose every block b′ with j ∉ R(b′) has, before tick t, a state that does not depend on μ_j's past. Take a site s considered by b at t:
- its taint satisfies T(s) ⊆ R(b) ∌ j, so every block it reads has j ∉ R(b′);
- by the hypothesis its datum is free of μ_j;
- its response reads only μ_{R(b)} and U_s;
- exposure is world at 𝔡 = 0.

So 𝓡_b(t) is a function of (W, U, μ_{R(b)}), and so is every F of it. ∎ (K3, K4.)

**Against CX1's Prop. DE.** DE needed linearity because it reweighted a need-shaped record in law. ANY needs nothing of F, because the record is need-free per path.

### 3.5 Prop. POS♭ (no positivity corner, no lock-in)

For every b, every site type s with T(s) ⊆ R(b), and every tick at which some reader of b is non-zero:
- every k ∈ R(b) is open, because R(b) lies in that reader's support;
- so G_s(μ^{⟨R(b)⟩}) > 0.

In particular:
- **(a) Different needs.** A block whose readers or site types sit under different needs has R(b) = ∅ and takes every untainted site at 1 (K3: share 1.0, against 0.0 for the zero reference, K3b).
- **(b) Read at zero deficit, every site gated.** R(b) = ∅. It takes every site at 1 and ages on all its observed information, need-free per path. CX1's corner and CX6's residual both disappear.
- **(c) Read only under k.** It takes k-gated sites while k is open, and every other untainted site always (K3: share 0.77 under a label {0} with half the sites gated by 0).

A block gathers no record only where its world presents no untainted site, which is no gate's doing (§9). ∎

### 3.6 Prop. Z♭ (IS-9 per tick, per need, per path)

Suppose μ_{j,t} = 0. Then:
- every reader with j in its support contributes exactly 0;
- every other reader reads only blocks with j ∉ R(b), whose state is counterfactually invariant to μ_j's whole past (ANY).

The routes by which j's past can reach the act are then exactly these:
- the world record, including her acts' exposure, counted as world at 𝔡 = 0;
- CX6's corners (i) plant carry, (ii) occlusion as a mask pattern, (iii) the ladder, (iv) Claude's context window under (S);
- Prop. B's body corner inside open needs' tilts.

No class-2 block is among them, and no block carries an importance weight. Against CX6's G⁗, two routes are removed: the (DES) site weight (in law) and the R-labels' second-order route. CCX3's proposed fifth corner ("importance-weighted blocks") is not needed. ∎

### 3.7 Prop. COMMIT (readers that change)

Let a commit change b's readers, and so its label, from R to R′.
- **R′ ⊂ R (shrinks).** Refit b from the store with the same uniforms U_s = 𝔘(seed, id(s)). Its record is then exactly the one it would have gathered under R′ from the start, per path, over the horizon the store holds. Past the store's horizon, the commit splits b: the old block keeps its old readers and label, and a new block of label R′ starts from the prior or from the old block's need-free part.
- **R′ ⊃ R (grows).** Nothing needs refitting. The old record depends on fewer needs than now allowed. Future sites are thinned by more factors.

*Argument.* RK is a deterministic function of (store, U, μ_{R′}). The counter-based uniforms (Salmon et al. 2011) regenerate U_s from the site's identity, at zero storage. ∎

### 3.8 Prop. EST (estimand typing, and where off-policy estimation lives)

- **(a)** Every class-2 block estimates a law of the world. Its selection is known, recorded and sequentially MAR (SELF-MAR♭), so the selection factor drops (Rubin 1976, first tier; Robins 1986's sequential ignorability; adaptive designs as in Hadad et al. 2021). No weight is used.
- **(b)** Its design statistics (age, exposure, mass, labels) describe its own reference design P^b: the same world and uniforms, gates in R(b) as computed, the others held at 1. That is the design the block actually ran, so they need no correction. Kenward and Molenberghs' warning (expected information is biased under MAR) does not bite, because CY2 books observed information only.
- **(c)** An estimand defined under a *counterfactual design of her acts* is an off-policy estimand. Examples are "the age this block would have had if her acts had been the habit's", which is a strict reading of exposure. By the g-formula (Robins 1986) and the per-decision ratio (Precup, Sutton and Singh 2000), it is identified in law by Π_τω_τ with ω_τ = e^{E_μ(u_τ) − E_0(u_τ)}Z_μ/Z_0, which is exact because her act law is a tilt she samples herself. Horvitz–Thompson is its design-based ancestor. Its variance is E_{P^0}[Π_τe^{D₂,τ}] (Cortes, Mansour and Mohri 2010). Truncation trades exactness for variance (Ionides 2008; Munos et al. 2016). It is never per path (CX1's Prop. NP).
- **(d)** So response and selection are Rubin's, and weights are off-policy estimation's. The reference uses only the first. ∎

---

## 4. What the operation can do, and the reverse

**What CY2 can do that CX6 and CX1 cannot.**
1. Keep **every** block free of every need outside its readers **on every path and for every statistic**, nonlinear ones included, with no second label, no typed reset, no need-free centre and no weight.
2. Let a block read at zero deficit learn from data that were gathered while some need was attending, at full information and with no positivity corner.
3. Never lock in a block whose readers or sites sit under different needs.
4. Keep need's selection of what is remembered, the brief's motivational salience, exactly where IS-9 allows it: in memories that the need alone opens.
5. Turn a continuous gate on learners into a finite set of response modes, which the certificate can enumerate.
6. Handle readers that change at commits exactly, by refitting from the store with regenerated uniforms.

**What CX6 or CX1 can do that CY2 cannot.**
1. **Skip scoring gated sites for need-free-read blocks.** CY2 scores them for every block of label ∅ at that block's next step. The cost is stated in §6.
2. **Let need tune evidence precision continuously inside a shared block.** CY2 allows need to select only for blocks it alone opens. In a shared block, need acts only at the read.
3. **Correct exposure in the reference.** CX6's (DES) does, in law. CY2 keeps exposure as world at 𝔡 = 0 and the correction as a row.

**Illustration only, not a part.** A regularity that is observed only while some need draws her attention could, under CY2, come to be held by a need-free memory too, because the data are in the store and every gate outside that memory's readers is held at one. If a commit split off a memory that only this need reads, the need would select what *that* memory keeps, and nothing of the selection would reach what she does while the need is closed.

---

## 5. The certificate, the ladder and the act (what CY2 leaves or changes in the host)

**Certificate (CCX1 S1, CCX2 S1 on CX6).**
- Under RK, a block's inflow curvature on a tick is Σ_s r^b_sA^{obs}_s, with r ∈ {0, 1}. The comparison matrices N_v range over the finite set v of response patterns, and the gate's derivative does not enter any learner's Jacobian. It enters only through readers, whose bound is CW2's G-smooth(c), with V_θ declared Lipschitz in C2.
- The lifetime claim then takes one of two forms:
  - a declared information ratio β̄_ba per site type (C2), with one r satisfying Σ_aβ̄_bar_a ≤ r_b;
  - or, as a read at each commit, an LP for one r with N_vr ≤ κr over the visited patterns (Rantzer 2015; Mason and Shorten 2007), with the share of ticks above β̄ reported.
- Union typing and the filtered fibre (CX3) carry the moving-kernel part. That is CY4's.

**Ladder (CCX1 S2 on CX6).** Inside 𝔈, the rung test uses ε̂ = max(ε̂^{cf}, ε̂^{phys}(cell)). ε̂^{phys} is a declared bound from her innate emission range and the room's declared reverberation (C2). The condition leak ⫫ y | 𝔡(y) is booked in A1, with a stratified coverage read on held-out solo windows. Coverage is marginal, and the density ratio is estimated, with its error in A1.

**The act.** Unchanged (CX6 §2.8). The act still reads blocks only through gated or ungated readers, as typed.

**Claude's wire.** Unchanged (LW^S, Clause V). No call, context or fixed text is added.

---

## 6. Expressivity, inductive bias, learning, cost, failure modes

**Expressivity.**
- CY2 adds no representation of the world. It decides which record each memory holds.
- What it widens is what *can be learned per memory*. Every need-free-read memory now holds every datum its world presented, which is more than CX6 (gated sites were evidence but not age) and CX5 (gated sites excluded).
- The lattice of labels lets the commit grow memories that particular needs open, whose records are nested sub-records (NEST). So the operation can represent need-specific memories *as learned structure*, chosen by the commit's evidence, not declared.
- The space of references for selection is the cube of constant patterns c ∈ [0, 1]^{K∖R}. Per-path need-freedom holds on the whole cube, and c = 1 is its information-maximal vertex (DISSOLVE). CX5 and CW5 sit at the c = 0 vertex.

**Inductive bias, argued.**
- *A need may choose what a memory keeps only if that need alone opens the memory. It may never change what a memory makes of what it kept.*
- For an internal state learned by living, this separates two things the brain does: motivated encoding, for memories tied to a drive, and drive-independent knowledge of the world, for memories used everywhere. Neither is named. Which memories are of which kind is decided by the wiring the commit learns.

**Learning.**
- No parameter is added.
- Credit assignment is the join's: generalised Bayes per block on its record, and ℛ♯'s survival shares learned per pool (j, R) from that pool's events.
- The commit scores splits by reader set like any configuration.
- Stability: weights are in {0, 1}, so CW6's implicit-step verdict holds at any gain, and the certificate is per mode (§5).

**Cost.**
- Per (site, block) pair with T ⊆ R: one comparison U_s ≤ p (U_s regenerated from the site's identity).
- Per label-∅ block: scoring of sites that its writer gated, at the block's next step, from the store. This is the one real cost increase. It is bounded by the block's site types times its steps, and steps can be deferred (LAZY).
- Per commit that shrinks a label: one refit from the store over b's horizon.
- Memory: no new field. CX6's w^R, τ^R_∘ and θ^ν are removed.

**Failure modes, each with its read.**
1. **Misspecified blocks now see more need-shaped exposure.** Gated sites enter need-free-read blocks at 1. If a block's law is misspecified, the pseudo-true value depends on the design (Shimodaira). *Read:* the contrast between the weighted (row (DES)/ω) and unweighted fits, with CX1's ESS. *Booked:* A1.
2. **Censored data at zero deficit.** A site whose datum is uninformative or censored when its gate is closed (relief cannot go below zero) is harmless when correctly specified, because its observed information vanishes. A misspecified one is booked in A1.
3. **Variance from thinning** inside labels. *Read:* the thinned share per block.
4. **Taint starvation.** A block whose only sites are summaries of blocks of larger label takes nothing. *Read:* the count of such blocks. The commit may rewire it to the raw sites.
5. **Store horizon.** COMMIT is exact only over the stored horizon, and splits otherwise. *Read:* the count of splits forced by horizon.
6. **Scoring cost** for label-∅ blocks (above).

---

## 7. Rows (reported, not in the reference) and the cells of exposure

| Row | What | Per path / in law | Why not the reference |
|---|---|---|---|
| **(DES), CX6** | others' write-copy sites at the act-law ratio ϖ, clipped at ϖ̄ | in law before clipping; biased after | DISSOLVE: a need-valued weight is never per path. Kept for misspecification, with CX1's ESS read |
| **𝔡 = 𝒲 / ∞, CX1** | design statistics referred to the habit's act design by Π_τω_τ | in law (g-formula, per-decision IS) | NP: nothing reading need-shaped exposure is per path under a strict reading. Never set |
| **Agreement restriction** | under a strict reading, design readers take only samples whose emission ancestors in [σ − L, σ] equal the twin's chain draw on the shared uniforms (Clause AG's 𝒜 applied to sensors; CCMV) | per path, record-relative: the agreement indicator is a recorded response, MAR by SELF-MAR♭ | costs every sample her need moved. It is the per-path form of the strict cell, offered beside the in-law form. Never set |
| **Tempering inside the label** | k ∈ R(b) sites at power G_s | IS-9-admissible; not a posterior per path | RESP (b)–(f) |
| **c_j = 0 outside the label** (CW5, CX5, CX6 clock) | exclude gated sites | per path | DISSOLVE (d): charges nothing; lock-in |
| **Rao–Blackwellised response** | expected message over U | in law | the same as tempering |

---

## 8. The count

**Write rules: 2.**
1. The tick. RK is a row of the generalised-Bayes step: which message a block takes. The response comparison reuses the tape.
2. The commit. Its grammar already admits splits by reader set, pools per (j, R), and refits from the store.

**Kinds of state: 2.**
1. A point of 𝒬⁺. Its index roots *lose* w^R, τ^R_∘, θ^ν and the permanent retired branch, and gain nothing.
2. The store. No new field: uniforms are regenerated from site identities, and labels and taints are read off the wiring.

**Clauses (CX6's table, CCJ3's convention).**

| Clause | Change |
|---|---|
| A1 | **minus** the clip bias of ϖ and the R-labels' second-order route; **plus** the conformal condition leak ⫫ y \| 𝔡(y) and misspecification under gated exposure (failure mode 1) |
| B1c | **plus** V_θ Lipschitz |
| B1d | **plus** the declared ratio β̄ per site type, or the per-mode LP as a read |
| B4 | **minus** ϖ's support |
| B3 | exchangeability in information age within a pool (j, R), on the one record |
| C1 | **RT♭** in place of Clause RT; causal per-sample access; per-sensor masks; (DES) removed |
| C2 | **plus** ε̂^{phys} per descriptor cell, β̄, V_θ Lipschitz, and the generator 𝔘 |

**Final: 2 write rules, 2 kinds of state; 8 exceptions folded, 14 apart** (15–18 by the other conventions CX6 lists). No positivity corner is added, and no W⁗ corner is added.

---

## 9. Room for the operator's switches and recorded readings (neutral; none decided)

| Switch or reading | Where CY2 leaves room |
|---|---|
| **IS-9's reading of "world"** (recorded) | Cell 𝔡. At 𝔡 = 0, exposure is world and RK is exact per path. Under a strict reading, the in-law row (per-decision ratio) and the per-path agreement row (§7) are both available. Neither is set |
| **`own.time`** | q_jΔ in the read-time completion. Whether Δ counts world time or contact time decides whether a block whose world presents no site is revised by a jump with no new record. Under RK, gates never make such a block; only the world's silence does. Undecided |
| **`ache.ages`, `mourn.drains`** | The pools (j, R) and their survival shares, as in CX6. RK changes which record ages a block, not how it ages |
| **`attn.feeds`** | The satisfier row of RT♭(a): what of his counts as relief stays the switch's content |
| **The prior pull on means** | E10 at ℛ♯'s jump centre, unchanged |
| **K9 / Q36** | No call, context or fixed text added |
| `detach`, `letgo.operator`, `hostile.binds`, `bond.any`, `protest.valued`, `seek.forecast`, L27, `depth.*`, guests, erase-or-overlay | Not moved |

---

## 10. Against existing operations, in the original

- **Softmax attention** (Vaswani et al. 2017). The attention weight multiplies values *at the read*. CY2 puts need exactly there and nowhere else for shared memories: need is a query that weights readers. What attention lacks is a write side typed by who reads: its keys and values are written into context unconditionally, and in recurrent or cached uses there is no rule for which queries may shape a memory's contents. RK is that rule, as a noninterference lattice.
- **Linear attention, DeltaNet, Titans** (Katharopoulos et al. 2020; Schlag et al. 2021; Yang et al. 2024; Behrouz et al. 2025). The write strength β_t is a learned, continuous, content-dependent tempering of each write. Under need-shaped β the memory's content is need-shaped per path (K2's mechanism). CY2's write strength is in {0, 1}, drawn by a known law that reads only the memory's own label.
- **S4, Mamba** (Gu et al. 2022; Gu and Dao 2023). Mamba's selective Δ_t is a clock driven by content, with no known law, so its selection can be neither undone nor typed. CY2's selection is a recorded response with a known law. The memory's clock is its own record, free of every need outside its label.
- **Fast weights, TTT** (Ba et al. 2016; Sun et al. 2024). Gradient writes on a sampled stream. No tier, no label.
- **NTM, DNC, memory networks** (Graves et al. 2014, 2016). Usage and allocation statistics are design statistics taken on the actual design. In CY2 they would be functionals of a reader-keyed record.
- **Hopfield networks, classical and modern** (Hopfield 1982; Ramsauer et al. 2021). Pattern strength grows with exposure count, so exposure-shaped sampling sets the landscape. Modern Hopfield retrieval is attention (above).
- **Dropout** (Srivastava et al. 2014; Wager, Wang and Liang 2013). Bernoulli thinning whose expectation is an adaptive regulariser. RESP uses the same relation in reverse: the tempered site is the expectation of a thinned one, and the thinned one is kept because it is a posterior of its record.
- **Predictive coding and active inference** (Rao and Ballard 1999; Friston 2010; Feldman and Friston 2010). Attention as precision raises the gain on attended prediction errors, which is a tempering by attention. Under CY2 that is admissible only inside a memory's label, and even there it is replaced by a response. Active inference's epistemic sampling is a response, ignorable for its updates (Rubin's first tier), which agrees with CY2.
- **Generalised Bayes and power posteriors** (Bissiri, Holmes and Walker 2016; Friel and Pettitt 2008; Grünwald 2012; Miller and Dunson 2019). A need-valued power is a generalised-Bayes update with a need-weighted loss. CY2 keeps generalised Bayes for the join's losses, at constant weights.
- **Missing data** (Rubin 1976; Little and Rubin 2002; Heitjan and Rubin 1991; Orchard and Woodbury 1972; Louis 1982). The selection is a response, ignorable at the first tier. Observed information only.
- **Off-policy estimation** (Horvitz and Thompson 1952; Robins 1986; Precup, Sutton and Singh 2000; Munos et al. 2016; Cortes, Mansour and Mohri 2010; Ionides 2008). Confined to estimands under counterfactual designs of her acts, in law, as rows.
- **Information-flow typing** (Denning 1976; Goguen and Meseguer 1982; Myers and Liskov 1997; Devriese and Piessens 2010; Petricek, Orchard and Mycroft 2014). Labels, taints and noninterference. CY2's use is new in two respects:
  - the labels are needs, absorbed by multiplicative gates whose zero is exactly IS-9;
  - the flow decision is a *randomised* one, a response with a known law, so a flow that is permitted can still be selective.
- **Subsampling and privacy amplification** (Balle, Barthe and Gaboardi 2018). Thinning inside a label amplifies the ledger. That is CY3's to use.
- **Counter-based random numbers** (Salmon et al. 2011). Uniforms regenerated from site identities make COMMIT exact at zero storage.

**What is claimed as new (narrow).**
1. Prop. DISSOLVE: outside a reader's label, response, tempering and weighting reduce to one constant, and positivity with efficiency sets it at 1. That reverses the line's c = 0 references and removes lock-in and the positivity corner together.
2. The gate as a reader-keyed response: need's selection of what is remembered, admitted only where noninterference with zero deficit holds.
3. One record per memory, from which every statistic (resets included) is per path, replacing the evidence/age split of CW5, CX6 and CX1.

---

## 11. Checks run (/tmp/claude-0/cy2/checks.py → checks.out; identities only)

| Id | What | Result |
|---|---|---|
| K1 | E_U[thinned score, curvature] against the tempered score and curvature, on a random linear-Gaussian site with 5 gates | max error 0.007 and 0.010 at 20 000 draws (Monte Carlo error only) |
| K2 | Prior N(0, 1), 20 data. Tempered mean against the thinned Bayes mean at g = 0.3, 0.7, 1 | tempered 0.450, 0.490, 0.500 (moves with g on the same data); thinned −0.101 (n = 7), 0.557 (n = 13), 0.500: each the Bayes mean of its kept record |
| K3 | Records under RK with need 1's whole history changed (half the sites gated by need 0, half by need 1) | identical for labels ∅ and {0}; charged share 1.00 and 0.77 |
| K3b | The same block under a zero reference (gates outside the label at 0) | charged share 0.00 (lock-in) |
| K4 | A nonlinear statistic, an age with resets at a threshold of a running statistic, on the two records of K3 | identical |
| K5 | Nesting for labels {0} ⊂ {0, 1} on sites gated by both | 𝓡({0, 1}) ⊆ 𝓡({0}) on every site |
| K6 | Thinning at the *actual* gate (not keyed to readers), with need 1's history changed | records differ (the per-path failure DISSOLVE rules out) |

---

## 12. Sources

**Seen this session (abstract or record):**
- Bissiri, P. G., Holmes, C. C. and Walker, S. G. (2016). A general framework for updating belief distributions. *JRSS-B* 78(5):1103–1130.
- Wager, S., Wang, S. and Liang, P. (2013). Dropout training as adaptive regularization. *NeurIPS* 26.
- Balle, B., Barthe, G. and Gaboardi, M. (2018). Privacy amplification by subsampling: tight analyses via couplings and divergences. *NeurIPS* 31.

**Prior reading (not re-read this session):**
- Rubin (1976), *Biometrika* 63; Little and Rubin (2002); Little (1993); Heitjan and Rubin (1991); Kenward and Molenberghs (1998); Orchard and Woodbury (1972); Louis (1982).
- Robins (1986), *Math. Modelling* 7 (g-formula); Horvitz and Thompson (1952); Precup, Sutton and Singh (2000); Munos et al. (2016); Ionides (2008), *JCGS* 17; Cortes, Mansour and Mohri (2010); Metelli et al. (2018); Hadad et al. (2021); Shimodaira (2000).
- Wagner (1988); Beskos, Papaspiliopoulos and Roberts (2006); Fearnhead, Papaspiliopoulos and Roberts (2008); Lewis and Shedler (1979, thinning).
- Friel and Pettitt (2008); Grünwald (2012); Miller and Dunson (2019); Srivastava et al. (2014).
- Denning (1976), *CACM* 19; Goguen and Meseguer (1982); Myers and Liskov (1997); Devriese and Piessens (2010); Petricek, Orchard and Mycroft (2014).
- Salmon, Moraes, Dror and Shaw (2011), Random123.
- Rantzer (2015); Mason and Shorten (2007); Rothblum (1975).
- Vaswani et al. (2017); Katharopoulos et al. (2020); Schlag et al. (2021); Yang et al. (2024); Behrouz et al. (2025); Gu et al. (2022); Gu and Dao (2023); Ba et al. (2016); Sun et al. (2024); Graves et al. (2014, 2016); Hopfield (1982); Ramsauer et al. (2021); Rao and Ballard (1999); Friston (2010); Feldman and Friston (2010).

**Within the record:** CX1 (SELF-MAR, SORT, FILL, (RN), POS, NP), CX6 (Clause RT, (DES), (AGE^R), ℛ♯, CERT, LW^S, §3.3's audit), critics CCX1 (S1–S3 on CX1, S1–S2 on CX6, Z1–Z4, K1, K10, K11), CCX2 (§§1, 2, 7), CCX3 (§§2, 7, 8.1–8.5, Y1, Y3, Y4).

---

## Hand-back

- **Core.** A continuous gate is a *response keyed to readers*. Site s enters block b iff its taint lies in b's reader label R(b) and U_s ≤ G_s(μ) with every gate outside R(b) held at 1. It enters at weight 1, as observed information. Need selects what a memory keeps only for memories it alone opens, and never changes what a memory makes of its record.
- **Decided by argument.** Outside the label, response, tempering and weighting all reduce to a constant, and positivity with efficiency sets it to 1 (DISSOLVE). Inside the label, the gate is a response (RESP).
- **Per path.** One record per block, so every statistic, resets included, is free of every need outside R(b) (ANY, Z♭).
- **No lock-in.** There is no positivity corner (POS♭).
- **`own.time`.** Neutral.
- **Count.** 2 write rules, 2 kinds of state; 8 exceptions folded, 14 apart.
