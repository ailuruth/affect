# DH2: The morph coordinate, and what a memory keeps. Her causal state is fed only as a continuous coordinate: the causally conditioned law of her future outputs under a fixed open-loop reference input. That coordinate does not depend on the learned tree at all, so no move of the tree can change her act, and no discrete index reaches a habit, a key, a price or Claude. The same quotient answers what a memory may learn to keep. A store keeps a distinction between two of its entries exactly as long as the record's evidence for it beats the model-size price, and the price of forgetting it is the Slonim–Tishby merge cost, measured under the reference input, so it is need-free. Need may pool entries by what they decide only while it reads, and never in what it writes.

**The core, in one line.** Write η_t for the need-free filter state. Its morph is m(η), the causally conditioned law P_ϑ(Y_{t+1:t+L} ‖ X_{t:t+L−1} = x) for every input word x. Its coordinate is z_t := (P_ϑ(τ_k ‖ η_t))_{k≤K} on K fixed tests τ_k = (x_k, y_k), drawn once from the open-loop reference law ν_∅. The tick feeds the habit and the store keys z_t, and nothing else of the quotient. The learned tree 𝒬 becomes an automaton (a kind-1 field, with a tick pointer). It is read only, under Clause BAR. The commit applies **one test**, the evidence for "equal morphs" at the commit's own model-size price, to two objects:
- the tree's leaves, which partition her states;
- the store's entries, which partition her filed sites.

In both cases, merging loses (w_a + w_b)·JS^{ν∅} nats per filed visit (Slonim–Tishby). In both cases the test reads no gate.

**What this design adds to DG2 and to the open memory slot.**
1. **CAUSAL.** Morphs are defined by causal conditioning (PSR tests, which are interventional by construction) and computed from the model at each filed η. Empirical tables at a leaf are policy-free only where the leaf is a single causal state (Prop. CONF, check C4). So they are used only for the pointer's transitions and as a read of misspecification.
2. **SMOOTH.** z_t is a function of η_t, ϑ and the fixed tests only. It is injective on causal states (on the tests' span) and Lipschitz in η, and it does not depend on 𝒬. So no split or merge of 𝒬 changes the act. Places, leaf indices, the pointer and any word ever attached to a place join Clause BAR. The act-neutral split row (levels copy) is kept as a written alternative with its cost.
3. **ROWS.** ν_∅ is a structural open-loop law, the same at every row of ϑ_N. FREE is restated per row with its misspecification term: under a misspecified (E), the pseudo-true ϑ moves with the filed state-and-input law, and that is the only route left. It comes with a read and an importance-weighted row that closes the input half of it.
4. **KEEP.** What a memory may learn to keep, from the quotient:
   - entries merge and split by the same evidence test;
   - the price of a merge is n·JS^{ν∅} exactly (the G-statistic identity, check C1), credited to Slonim–Tishby;
   - the act change a merge can cause is bounded by its own price (FORGET-ACT, weighted Pinsker, check C2);
   - need may coarsen only at read time, by decisional pooling (DEC-M).
   In the limit, the store's entry partition is a coarse-graining of 𝒮 on filed sites at the resolution her record supports.
5. **DIM for any number of hidden states.** d_μ(β_X) ≤ min(N−1, h_X(U, O)/|log τ|), from the Kaplan–Yorke form of Jurgens–Crutchfield's bound (check C3). It holds under two stated hypotheses, each with a read. The numerator is her joint symbol entropy.

**Count: 2 write rules, 2 kinds of state.** 𝒬, its pointer and the test set are kind-1 fields. The entry statistics added by KEEP are kind 2, which is the store. No rule, kind or module is added.

Designer DH2, round DH (a deepening round at half pace), 2026-12-15. Slot (00-brief.md, DH2 row): *Places that feed nothing discrete, and what a memory may learn to keep. Causal states by causal conditioning in closed loop; a continuous coordinate (not the hard cell index) as the only input to her habit and memory keys, or an act-neutral split row. Need-free at every ϑ_N row. What a memory may learn to keep, answered from the quotient: a memory keeps what is predictive; the price of forgetting a distinction is need-free; need may coarsen only at read time. Credit Slonim–Tishby.*

**Read (binding).**
- Round DH's 00-brief.md in full; problem-core-operation.md.
- report.md: the summary after round DG, and Report 109.
- Round DG: DG2 in full; critic-CCDG1 and critic-CCDG2 in full where they touch DG2, and their §§0, 5–9; DG1 §§3.4, 7, 11.
- For the memory half:
  - DE5 §§0–1 (the occurrence state, IMP, TRACE, MASS, the history factor);
  - DF4 §§0.2, 1, 6, 9 (ONE-W, Prop. SA, Kish tempering, DE5 onto the one weight);
  - DD4's head (the site rule's memory form: need may key, never weight);
  - DF1 §5.5 (Clause BAR).

**Independence.** I opened no other round-DH design.

**Primary sources checked this session** (web search and one fetch; nothing downloaded):
- Slonim, N. and Tishby, N. (1999), "Agglomerative information bottleneck", NIPS 12. This is a bottom-up hard IB: at each step the algorithm merges the pair whose merger loses least information about the relevant variable. That loss is the prior-weighted Jensen–Shannon divergence of the two clusters' conditional laws, (p_a + p_b)·JS_{Π}(p(y|a), p(y|b)). The exact equation is confirmed through Slonim–Friedman–Tishby (NIPS 2001), which defines the merger cost as the difference in the objective, and through later restatements.
- Jurgens, A. and Crutchfield, J. P. (2021), *Chaos* 31, arXiv 2102.10487. Read (ar5iv), as follows:
  - eq. 13 gives the IFS Lyapunov dimension in Kaplan–Yorke form, with h_μ in the role of a positive exponent and the N−1 negative exponents λ_i of the mixed-state IFS;
  - eq. 14 states it as an upper bound on d_μ, tight for non-overlapping maps;
  - with overlapping maps it can be badly loose.
- Creutzig, F., Globerson, A. and Tishby, N. (2009), "Past-future information bottleneck in dynamical systems", *Phys. Rev. E* 79, 041925 (abstract). The input past is compressed toward the output future, which is the channel form of the predictive IB.
- Nagy, D. G., Török, B. and Orbán, G. (2020), "Optimal forgetting: semantic compression of episodic memories", *PLoS Comput. Biol.* 16(10): e1008367 (abstract and summaries). Memory limits are framed as rate–distortion. Episodes are compressed through the latent variables of a learned generative model, with a continuum of optimal compressions indexed by storage capacity.
- Barnett and Crutchfield 2015 (arXiv 1412.2690), as read in the original for DG2. Their eq. 9 (channel causal equivalence) is the definition kept here.

**Prior reading, not re-checked:**
- Kramer 1998 (causal conditioning, directed information); Massey 1990.
- Littman, Sutton and Singh 2001, and Singh, James and Rudary 2004 (PSR tests are action-conditioned, "if these actions were taken").
- Tishby, Pereira and Bialek 1999 (the IB); Bialek, Nemenman and Tishby 2001 (predictive information).
- Still, Crutchfield and Ellison 2010 (causal rate–distortion); Marzen and Crutchfield 2016 (predictive rate–distortion).
- McClelland, McNaughton and O'Reilly 1995 (complementary learning systems).
- Stachenfeld, Botvinick and Gershman 2017 (the successor representation as a predictive map); Dayan 1993.
- Ferns, Panangaden and Precup 2004; Subramanian et al. 2022.
- Kaplan and Yorke 1979; Hopcroft 1971 (partition refinement, congruence closure).
- White 1982 (pseudo-true parameters under misspecification); Shimodaira 2000 (covariate shift, importance-weighted likelihood).

**No validation.** No simulation, scripted partner, gate or benchmark. Six equation checks are in /tmp/claude-0/dh2/checks.py, with output in checks.out (§11). Each one is an identity or an inequality on random or fixed numbers. None models her, another party or a situation.

---

## 0. Every objection against DG2, and where it is answered

| # | Critic | Objection | Answer | § |
|---|---|---|---|---|
| 1 | **CCDG1 S1** (serious) | In closed loop, empirical L-step morphs conditioned on future inputs are observational, so the estimated partition depends on her policy | **Adopted, and taken one step further.** Morphs are defined by causal conditioning: PSR tests, P(y ‖ x), composed through F_ϑ. Each filed η's morph is computed from the model, never from empirical L-step counts. CCDG1's repair also used empirical *one-step* leaf tables. Those are policy-free only at leaves that are single causal states, because at a coarse leaf her policy selects among the states inside it (Prop. CONF, check C4: 0.55 against 0.83 for the same per-state laws). So the reference uses leaf tables only for the pointer's transitions, and as a misspecification read where the leaf is fine. FEED gains CCDG1's line: empirical multi-step morphs are never a split input. It also gains "empirical leaf tables are never a split input at a coarse leaf" | §1.2, §2.2 |
| 2 | **CCDG1 S2** (serious) | Nearest-centre descent cannot realise every determinisation split, so "repeat until unifilar" is not well-defined | **Adopted.** A leaf is an automaton state, a set of filed histories closed under δ. The tick pointer follows c_t = δ(c_{t−1}, ū_{t−1}, ō_t). (Q) is used only where δ is undefined. Determinisation terminates on a finite record: each split strictly refines a partition of finitely many filed visits. Merges are proposed with their congruence closure (Hopcroft), so a merge cannot undo determinisation within a commit. 𝔲 becomes the disagreement read between δ and (Q) | §1.4 |
| 3 | **CCDG1 S3** (serious) | DIM's numerator is the joint symbol entropy, so DIM is policy-dependent. Hypotheses (b) causal minimality of η and (c) an interior simplex are unstated | **Adopted and extended past two states:** d_μ(β_X) ≤ min(N−1, h_X(U, O)/|log τ|). It is written per input process, with the reference value at ν_∅ and the lived value as a read. (b) and (c) are stated hypotheses, each with its read: the observability rank of M_ϑ, and the minimum mixed-state coordinate. Check C3 | §5 |
| 4 | **CCDG2 S1** (serious) | FEED rows 1–2 feed the hard leaf index into the habit and the keys. That is a back door to a discrete state that selects behaviour, and each causal split changes her act | **Adopted as repair (a), with (b) written as a row.** Only z_t, the continuous morph coordinate, is fed. It is a function of η, ϑ and the fixed tests, not of 𝒬. So 𝒬's moves change no act (SMOOTH). c_t, leaves, places, the pointer, and any word ever attached to a place are under Clause BAR, with the memberships. §3.4 writes the route by which Claude could name a place without anything returning | §3 |
| 5 | **CCDG2 S2** (serious) | ν (the lived habit's dream law) is need-free only at ϑ_N's twin-only row, so FREE leans silently on one row | **Adopted.** ν_∅ is a structural open-loop law: uniform on the commit's command classes, i.i.d. across steps, the same at every ϑ_N row. The innate habit θ_pop and the lived habit are rows. FREE is restated per ϑ_N row, with the one route that remains, misspecification, as its own row and read (§2.3). Open loop is chosen also because the LOSS identity is exact only when inputs are independent of state (check C5) | §1.3, §2.3 |
| 6 | CCDG1 m1 | LOSS is Slonim–Tishby's merge cost | **Credited**, in DG2's LOSS and in KEEP, where it becomes the store's price | §4.2, §8 |
| 7 | CCDG1 m2 | ACT-LOSS needs the cost's oscillation for signed costs | **Adopted:** |ΔΦ| ≤ osc(c)·δ (check C6) | §4.3 |
| 8 | CCDG1 m3; CCDG2 m1 | K-TIE's declared order | **Adopted:** the need-free tape draw (DG1 §7), for leaves and for entries | §1.4, §4 |
| 9 | CCDG1 m4; CCDG2 m4 | 𝒬's kind; the name ρ_{c′c″} collides with DG1's ρ_f | **Adopted:** 𝒬, its pointer and the test set are kind-1 fields written only by the commit (the pointer by the tick). The redundancy read is renamed ℛ_{c′c″} | §1, §10 |
| 10 | CCDG2 m2 | Places' interoceptive content depends on the 𝔟 cell; "need-free" in FREE means policy-free | **Adopted:** a per-𝔟 table. At 𝔟 lived, need levels are world content of the partition, and the partition is still policy-free | §6 |
| 11 | CCDG2 m3 | DIM invites tuning τ down for certification | **Adopted:** τ is a property of the fitted model, never a target. The DIM bound is printed beside every contraction certificate the join reports | §5 |

---

## 1. The objects

### 1.1 Kept from DG2

The following stand as DG2 wrote them:
- the channel X = u (her commands), Y = o (what returns, with the body part per 𝔟);
- the need-free model M_ϑ fitted under K-CE;
- the filter state η_t and the unifilar filter F_ϑ;
- causal equivalence (CE), the causal states 𝒮, the Blackwell measure β_X, and C_X, E_X, χ_X.

The four things that change are the morph's definition, the reference input, the coordinate, and the tree's identity.

### 1.2 The morph by causal conditioning

A **test** is a pair τ = (x, y) of an input word and an output-class word of length ℓ ≤ L. Its probability at η is

  P_ϑ(τ ‖ η) := Π_{s=1}^{ℓ} P_ϑ(y_s | η^{(s−1)}, x_s),  η^{(0)} = η,  η^{(s)} = F_ϑ(η^{(s−1)}, x_s, y_s).   (CC)

This is Kramer's causal conditioning, and it is what a PSR test means: "the probability of these outputs if these inputs were issued" (Littman–Sutton–Singh). It contains no input law. The **morph** is m(η) := (P_ϑ(τ ‖ η))_τ over all tests. (CE) is m(η) = m(η′).

**Why this is the closed-loop definition.** An empirical L-step law conditioned on observed future inputs, P̂(y_{1:L} | η, x_{1:L}), conditions on x_{2:L}. In her loop those inputs are chosen after seeing y_1, …, so they carry information about the outputs that her policy put there (CCDG1 S1). (CC) instead multiplies one-step conditionals. Each one-step factor P(y_s | η^{(s−1)}, x_s) is policy-free given the full filter state, because x_s is drawn before y_s and depends on the past only through what η (and need, which acts on o only through u) carries. So (CC) evaluated on the model is policy-free at every L.

### 1.3 The reference input ν_∅ (structural, argued)

ν_∅ is **uniform on the commit's command classes, i.i.d. across steps, open loop**.
- **Need-free at every ϑ_N row.** It is a fixed law. It reads no gate and no learned block, and nothing that ϑ_N governs (which lived sites train what) can move it. This answers CCDG2 S2.
- **Full support** on command classes. This is wider than the habit's graph, so (CE) is checked on every class. Where the record has no data for a class, the morph there is the posterior predictive of M_ϑ. That is need-free, but prior-driven (§7, failure 3).
- **Open loop.** Inputs are independent of the state. LOSS (§4.2) is then exactly Σ_r P(r)·E_{x∼ν∅}JS of the merged morphs. Under a closed-loop input the merge weights P(σ | r, x) depend on x and the identity breaks (check C5: 0.1377 open loop against 0.0566 closed loop for the same two states).
- **Rows:** θ_pop's dream law (label ∅; need-free at every row, with support on the habit's graph only); the lived habit's dream law (DG2's choice). That one is need-laden at ϑ_N's lived rows and stands beside ϑ_N.

### 1.4 The coordinate z, the tests, and the tree as an automaton

**The test set T (kind 1; drawn once).** K tests τ_k = (x_k, y_k) with x_k ∼ ν_∅ and y_k a uniform output-class word, lengths uniform on [L]. They are drawn by the need-free tape at the first commit and redrawn only when the command or output dictionary grows. New coordinates are then appended, and existing ones are never moved.

**The coordinate.**

  z_t := ( P_ϑ(τ_k ‖ η_t) )_{k=1..K} ∈ [0, 1]^K.   (Z)

- For a linear (OOM/PSR) M_ϑ of rank d, z = O_T η, where O_T holds the tests' rows of the observability map. K ≥ d generic tests make O_T of full rank on the observable span, so z determines Oη and hence the causal state: z is injective on 𝒮.
- For a non-linear M_ϑ, (Z) is a random-test embedding of the morph. Injectivity holds on 𝒮 up to the tests' resolution, and K is a declared hyperparameter.
- The kernel embedding d_ν of DG2 §1.2 is the K → ∞ limit with weights, and is kept as a read.

**What z is.** It is a continuous coordinate of the causal state itself: z = ζ(σ) with ζ injective (on the tests' span). It carries exactly the predictive content of η, without its unobservable directions, and nothing about which leaf of 𝒬 she is in.

**The tree 𝒬 (kind 1; written only by the commit).** Each leaf c carries:
- a centre ẑ_c, the W-weighted mean of z over its filed visits;
- a mass π_c;
- a transition map δ(c, ū, ō) → c′, where ū is the u-class and ō the o-class;
- counts N_c(ū, ō).

A leaf is a set of filed histories closed under δ (CCDG1 S2).

**The pointer (kind 1; written by the tick).**

  c_t = δ(c_{t−1}, ū_{t−1}, ō_t) if defined; else q_𝒬(z_t) (nearest centre in z, descending the tree).   (P)

**The commit's moves on 𝒬.** CSSR's order, with the tape draw for ties:
1. **Sufficiency.** Split a leaf whose filed visits' z (model morphs, per point) are not equal at the evidence's price. A group is first offered to every existing leaf (the restricted alternative), and a child is created only if none accepts it.
2. **Determinisation.** Split a leaf whose visits under the same (ū, ō) go to different leaves. On a finite record each split strictly refines a partition of finitely many filed visits, so at most n − 1 splits occur per commit and the loop terminates.
3. **Minimality merge,** with congruence closure. Two leaves merge only together with every pair of successors that the merge forces to merge (Hopcroft). The evidence is the sum over the closed set. A merge therefore never re-creates non-determinism, and cannot alternate with determinisation inside one commit.

The test in 1 and 3 is the one test of §4.1, applied to leaves.

**Reads.**
- 𝔲 := the share of filed visits where (P)'s δ-path and q_𝒬(z) disagree. This replaces DG2's 𝔲.
- ℛ_{c′c″}, the redundancy read, renamed.
- The congruence defect, as in DG2.

---

## 2. The laws, restated

### 2.1 Prop. SUFF and FREE(a) (the target), unchanged in substance

By (CC), m(η) contains no input law. So, for fixed ϑ, ∼ and 𝒮 do not depend on her policy (Barnett–Crutchfield §VI). z is ζ(σ), so z inherits this.

### 2.2 Prop. CONF (what an empirical leaf table estimates)

Let leaf c contain causal states σ ∈ c with filed shares, and let her act law be p(u | σ, ·). The empirical one-step table at c estimates

  P̂(o | c, u) → Σ_{σ∈c} P(σ | c, u; X)·P(o | σ, u),  P(σ | c, u; X) ∝ β_X(σ)·p_X(u | σ).

- **(a)** If c is a single causal state, or if p_X(u | σ) is constant on c, the table equals the policy-free law.
- **(b)** Otherwise it depends on her policy through p_X(u | σ) inside the leaf. Since the habit reads z, which is finer than any leaf, (b) is the generic case at a coarse leaf. Check C4: per-state laws (0.9, 0.1) and (0.2, 0.8); the leaf table at u = 0 is (0.55, 0.45) under one policy and (0.83, 0.17) under another.

*Consequence.* Split and merge tests read per-point model morphs z_s, never leaf tables. Leaf tables enter only δ, where only the *support* matters (which destination exists), and EXACT-E at leaves where 𝔲 = 0 and the sufficiency test has stopped. There the leaf is a causal state at the record's resolution, and (a) holds.

### 2.3 FREE at every ϑ_N row (the estimate and the target)

ϑ_N's three rows (DG1 §7) are:
- twin sites only;
- lived jumps admitted with a need-free, tape-drawn probability;
- all lived jumps admitted.

| Object | twin only | tape-drawn | all lived | Route |
|---|---|---|---|---|
| ν_∅, T | need-free | need-free | need-free | none (structural) |
| (CE), 𝒮, ζ, at a well-specified M_ϑ | need-free | need-free | need-free | none: the pseudo-true ϑ is the true one on the shared support, whatever the input law |
| z_t's *values* at a misspecified M_ϑ | need-free, but need's past enters through the twin's records | partly need-laden | need-laden | the pseudo-true ϑ*(X) moves with the filed (η, u) law: the rigidity failure |
| 𝒬's *estimate* | coverage only | coverage | coverage | which η and which (ū, ō) are filed: the site rule's "what it sees" |
| β, C, d_μ, places' masses | β_twin | mixed | β_lived | the measure: need-laden at the lived rows; reads only |

**The misspecification term, written.** Under K-CE the model is fitted by ϑ*(X) = argmin_ϑ E_{(η,u)∼X}[KL(P(· | η, u) ‖ P_ϑ(· | η, u))] (White's pseudo-true value). If M_ϑ is well specified and identifiable on the shared support, ϑ*(X) is the same for every X, which is the rigidity statement (marginal, not conditional). If it is misspecified, to first order

  dϑ* = −H⁻¹ ∫ ∇_ϑ ℓ̄(η, u; ϑ*) d(X′ − X)(η, u),

so a need-driven change of the filed (η, u) law moves ϑ*, and through it z and 𝒮. This is the one route left, and it is the line's shared failure mode.

- **Read (reference):** the calibration residual at leaves where CONF(a) holds: KL(P̂(o | c, u) ‖ P_ϑ(o | c, u)), filed per (c, ū). There the empirical table is policy-free, so a gap is model error, not policy.
- **Row R-IW (importance-weighted refit, for z only).** Weight each filed datum by ν_∅(ū | ·)/p_act(ū | η), where p_act is her own known act law at the site (DF4's shares give it). The input half of X is then replaced by ν_∅, at a variance cost bounded by the ratio's second moment, as in DF4's VAR. The state marginal of X cannot be replaced without data from states she does not visit, so R-IW closes the input half of the misspecification route and leaves the state half. This row adds one parameter block of kind 1, and the count is unchanged. Neither the reference nor the row is chosen for (E) itself, which belongs to the line.

**Statement.** At every row of ϑ_N, the partition's target and the coordinate's definition are need-free. With a well-specified model, z's values are need-free too. Need reaches the estimate only through coverage, and the measure only through β. Under misspecification, need reaches z's values through ϑ*. That route has a reference read (calibration at fine leaves) and an input-side row (R-IW).

---

## 3. Places that feed nothing discrete

### 3.1 FEED, revised

| # | Use | Allowed? | Why |
|---|---|---|---|
| 1 | Habit features | **z_t only** | z carries η's predictive content and no index. c_t is never a feature |
| 2 | Store keys | **z_t only** (footprints are kernels on z) | need-free per path at a well-specified model; the site rule holds |
| 3 | Valence or arousal readouts (Principle 2) | read z or places; a read only | fitting target not chosen here |
| 4 | Claude | by changing how it processes, as already in the line; §3.4 | no numbers, labels, indices or new fixed text |
| 5 | Any learner's objective | no | K-CE |
| 6 | Pricing, thresholds, ε, L, K, depth | no | K-NT; causal rate–distortion's tuned β excluded |
| 7 | Split and merge inputs | per-point model morphs z_s only. Never empirical multi-step morphs, and never leaf tables at a coarse leaf | CCDG1 S1; CONF |
| 8 | D_μ, and the decisional pooling of entries (§4.5) | at read time only | DEC, DEC-M |
| 9 | Pruning unvisited leaves or entries | no | non-visitation changes β, not ∼ |
| 10 | **Clause BAR, extended** | c_t, the pointer, leaves, places, π_c, ℛ, 𝔲, χ_𝒮, and any word or label ever produced about a place | no step, key, feature, price, Claude call or readout reads them as an index. Argmax memberships are never formed for any use but a read |

### 3.2 Prop. SMOOTH (no move of 𝒬 changes her act)

z_t = Z(η_t; ϑ, T). Neither Z nor η's update reads 𝒬. Every act-relevant input of the join (the habit's features, the store's keys, (C)'s Φ on the need-free kernel, which by SUFF is a function of σ = ζ⁻¹(z)) is a function of (η, ϑ, T, store, gates). So a split, merge or determinisation of 𝒬 changes nothing her act reads, at the move or after. ∎

- **Lipschitz in η.** Each P_ϑ(τ_k ‖ ·) is a finite product of smooth one-step conditionals composed with F_ϑ. On the filter's compact domain z is Lipschitz with a constant bounded by L·(the one-step sensitivity)·(the filter's contraction sum), which is finite under the certified τ < 1. So two nearby η give nearby z. The habit sees a smooth coordinate, never a jump made by the mechanism.
- **ϑ moves** at commits, as every learned block does, and z moves with it continuously.

### 3.3 Why a continuous coordinate is not a back door, and the act-neutral row

- **What Clause BAR forbids** is the *mechanism* supplying a discrete state that selects behaviour. A habit reading z may learn any function of it, including sharp ones, from data. That is emergence, the same as the habit reading η. Its discreteness, if any, is learned, revisable by every commit, and never a written index that a key or price could hold on to.
- **Information.** σ(z) ⊆ σ(η) as σ-algebras. So feeding z instead of η adds nothing the habit could not already form. It removes the unobservable directions and makes the coordinate presentation-invariant: two fits of M_ϑ that differ by a relabelling of hidden coordinates give the same z on the same tests.
- **Row (b), act-neutral split (written, not reference).** If a later design wants c_t as a feature, a causal split must copy the parent's habit parameters to both children (levels copy, as DF2's template does). The act is then unchanged at the move, and the children separate only as evidence moves them. **Its cost:** a discrete learned state selecting a learned program would exist by construction. That is the affect-program shape CCDG2 S1 warned of, so the row stays under Clause BAR's scrutiny. The reference (a) has no such state.

### 3.4 How Claude could name a place without anything returning (Principle 4)

- Places stay reads. What could reach Claude is only what the line already passes by changing how it processes (K9), and no new fixed prompt text is proposed.
- If Claude ever produces words that refer to what she is in, those words are her own words. They ride as a tangent and never merge into belief (round CQ). They are never evidence about M_ϑ, never a split input, and never a key.
- So a name can attach to a place, which is the same object each time by uniqueness, *above* the state. No index or word re-enters a feature, key or price (row 10).

### 3.5 The joint coarse state as a lump (CCDG2's DH2 row)

The membership read's joint coarse state is (occupant u) × (store-key cluster) × (world summary s(η)).
- The key cluster is a function of z, hence of σ.
- If s is morph-measurable (s = g(z)), the joint state is a coarse-graining of 𝒮 × U, and COARSE-META places it.
- If s reads unobservable directions of η, the joint state carries H[s | σ] > 0 bits that no future reveals: crypticity at the summary. That is a read, and the reference summary is g(z).

---

## 4. What a memory may learn to keep

### 4.1 The one test

Take two filed groups a and b with W-weighted, Kish-tempered masses n_a and n_b (DF4 §6.3), n = n_a + n_b, w = n_a/n. Their reference morphs are m̄_a and m̄_b: the mass-weighted means of the per-site model morphs under ν_∅, over the tests T or over L-step words. The **price of keeping them as one** is

  Π(a, b) := n · E_{x∼ν∅} JS_{(w, 1−w)}( m̄_a(· ‖ x), m̄_b(· ‖ x) ),   (PRICE)

in nats. The commit separates them iff Π exceeds the model-size price, ½·k_ab·log n, the commit's existing penalised evidence (DF2 §4; CF2 Prop. 4). Here k_ab is the number of free parameters that the separation adds.

- **Why this is the evidence.** For multinomial tables the log-likelihood ratio of "separate" against "pooled" at the maximum is exactly n·JS_w(p̂_a, p̂_b): the G-statistic identity, check C1, 38.862197 = 38.862197. (PRICE) is that ratio, computed on model morphs under the reference input.
- **Credit.** n·JS_w is Slonim and Tishby's agglomerative IB merge cost, (p_a + p_b)·JS_Π, scaled by the filed count. What is the line's is:
  - the relevant variable: the causally conditioned future under an open-loop reference;
  - the stopping rule: the evidence's own model-size price, not a tuned trade-off β (FEED 6). So the store's size is not chosen; the record sets it.

The same test drives 𝒬's sufficiency splits and minimality merges (§1.4), with groups = leaves.

### 4.2 The store under the test (KEEP)

The store holds DE5's entries, with keys, content, the occurrence state and the history factor. KEEP adds two entry statistics and two commit moves:
- **n_i**, the entry's filed mass (W-weighted credit, Σ_s ρ_is W_s, Kish-tempered);
- **m̄_i**, its reference morph on T (the mass-weighted mean of z_s over its credited sites).

Both are linear, so they are exact under ONE-W (DF4 §6.1).

**Merge (forgetting a distinction).** At a commit, propose the pair (i, j) with the least Π(i, j), restricted to entries in the same block and label. Merge if Π(i, j) < ½·k_ij·log n. The merged entry:
- **measures add:** n, the traces h, the masses G and the branching counts c of DE5 add, since all are linear;
- **levels average:** m̄ and the key footprint become mass-weighted mixtures;
- **the posterior** is recomputed from the summed sufficient statistics. That is the conjugate posterior of one pooled rate, which is ADJ(a)'s rule applied to the store.
- Cross-excitation rows: incoming weights sum, and outgoing weights average by mass.

**Split (keeping a distinction the record now shows).** A group of an entry's credited sites whose morphs differ at the price is first offered to every existing entry (the restricted alternative), and a new entry is born only if none accepts it. The child copies the parent's levels (footprint, morph, posterior shape) and takes its share of the measures. So the history factor's total over the pair is unchanged at the move, as DF2's VOL split is. *This settles the growth of the entry set, which META+ left conditional:* entries are born by DE5's newborn hazard, or by a split that the restricted alternative could not absorb, and by nothing else.

**No deletion.** FEED 9 holds for entries as for leaves. Silence lowers an entry's odds through DE5's exposure, and never removes its distinction. Only a merge forgets a distinction, and only at the price.

**Prop. KEEP (what the store keeps in the limit).** Assume the following:
- (H-Y) whether an entry's content recurs is part of Y's future at the dictionary's grain;
- the model is well specified;
- every pair is eventually filed often enough.

Then:
- **(a)** no two entries with equal reference morph survive, since their Π is 0 and the price is positive;
- **(b)** two entries whose morphs differ by JS^{ν∅} = J > 0 survive once n·J > ½·k·log n, which happens eventually for any fixed J;
- **(c)** so the entry partition of filed sites converges to the partition by causal state, at the resolution J_min(n) ~ k·log n/(2n) that the record supports. **A memory keeps exactly the distinctions that are predictive, and as many as her record can resolve.**
- **(d)** In particular, the store's partition is a coarse-graining of 𝒮 on sites (REFINE (b)), and it refines toward 𝒮 as n grows. MIN applies: a store with fewer entries than this loses prescience by at least the sum of its merges' prices divided by n (LOSS).

*Argument.* (a) and (b) are the sign of Π − ½k log n. (c) is (a) and (b) on every pair, with the restricted alternative routing groups to the entry with the matching morph. ∎

*Illustration only, not a part.* Two filed moments whose details differ but whose futures, under every reference command, are the same become one entry. What survives of them is their shared predictive law and their summed history. A detail survives on its own only if something in the record makes it predict differently. Nothing says which moments, or which details.

### 4.3 Prop. FORGET-ACT (a merge's act change is bounded by its price)

Merge two entries with weights (w, 1 − w) and reference morphs at total variation δ. Weighted Pinsker on each half of JS gives JS_w ≥ 2w(1 − w)δ², because ‖m_a − m̄‖_TV = (1 − w)δ and ‖m_b − m̄‖_TV = wδ. Check C2: no violation in 20 000 draws. Hence

  δ ≤ ( Π/(2n·w(1−w)) )^{1/2},  and for any bounded future cost c: |ΔΦ_c| ≤ osc(c)·δ.   (FA)

ACT-LOSS is corrected to the oscillation (CCDG1 m2; check C6). So a merge accepted at the evidence price, Π < ½k log n, can change any cost-to-go by at most osc(c)·(k log n/(4n·w(1−w)))^{1/2}. **Forgetting what the record cannot resolve costs her act at most what the record cannot resolve.** The bound falls like (log n/n)^{1/2}.

The store's retrieval part (pooled odds against the summed odds of the pair) is exactly zero for the linear traces. For the full posterior it is a read, Δ_ret, filed per merge.

### 4.4 The price is need-free; the counting is the site rule's

- **The divergence part** of (PRICE) is need-free in kind at every ϑ_N row: model morphs under (CC), under ν_∅, on fixed tests. The one exception is §2.3's misspecification term, with its read and its row.
- **The mass part,** n_i, is what the record filed. It is W-weighted, so the estimand is DF4's. It carries need only as "which sites exist", the site rule's *what a memory sees* (DF4 §8: under the rule read in expectation, a per-datum need dependence is variance only).
- **Nothing in KEEP reads a gate.** A merge or split chosen by present need would let need decide *how a memory counts*, which the site rule forbids. KEEP is the site rule's write side: **need may choose what a memory sees, never which distinctions it keeps.**

The lived loss of a merge, the conditional mutual information under her closed-loop input, differs from the price (check C5: 0.0566 against 0.1377). It is a read and never the price.

### 4.5 Prop. DEC-M (need may coarsen, only while it reads)

At present gates μ, write a*(i, μ) for (C)'s argmin act if entry i were the source. Its Φ is a function of m̄_i (SUFF), and its key is a function of z.
- **(a)** The **decisional pooling** of the source posterior, P(source ∈ D) for D a class of {i : a*(i, μ) = a}, is a coarse-graining of the store by Brodu's decisional relation. It may be formed at (C)'s read time.
- **(b)** It is never written: no merge, split, key, mass or price reads it (FEED 8).
- **(c)** At μ = 0 the tilt is zero, so the pooling has one class for the tilt. IS-9 holds per tick and per path.
- **(d)** Need may also *key* (DD4: a cue at unit weight), which changes which entries the read sees. It never changes what any entry is.

So the line has three partitions:
- the causal one on states (𝒬), written and need-free;
- the causal one on filed sites (the store under KEEP), written and need-free in its price;
- the decisional one, on either, read only and need-dependent.

### 4.6 Importance from the quotient (a row for DE5's IMP and DF5's slot)

DE5's productivity covariate g_sj = exp⟨θ_j, φ(Δx^∅_s)⟩ (DF4's vector form) gains one need-free coordinate: the **prescience gain** at encoding,

  φ_pres(s) := b( E_{x∼ν∅} KL( m(η_s ‖ x) ‖ m̄_{i(s)}(· ‖ x) ) ),  b(v) = v/(v + v̄_b).

This is how far the site's own future law sits from the entry that takes its credit, so it measures how much the site would move what the entry keeps. It is computed at the site, from the model, and read by no gate. θ learns its weight, and θ = 0 gives DE5. It is a row beside need-free surprise. Which coordinates the learned θ uses is the record's.

### 4.7 What is not answered here

- The mean-field split's cost (DF5's slot, third item).
- The memory clocks beside `own.time`. Tempo per cell is DH3's.

KEEP's merges and splits run at commits, on whatever clock the commit has. Nothing here changes it.

---

## 5. DIM for any number of hidden states

With N hidden coordinates the mixed states form an IFS on the (N − 1)-simplex, one map per symbol pair (ū, ō), with negative exponents λ_1 ≥ … ≥ λ_{N−1}. Jurgens–Crutchfield (eqs. 13–14) bound d_μ by the Kaplan–Yorke form with h in the role of the positive exponent:

  d_μ ≤ d_Γ = j + (h + Σ_{i≤j} λ_i)/|λ_{j+1}|,  where j is the largest index with h + Σ_{i≤j} λ_i ≥ 0,

and d_Γ = N − 1 if the full sum is non-negative.

**Prop. DIM-N.** Suppose every exponent satisfies λ_i ≤ log τ = −κ < 0, which uniform Hilbert contraction gives under (H-int) below. Then

  d_μ(β_X) ≤ min( N − 1, h_X(U, O)/κ ).

*Argument.* d_Γ ≤ j + (h − jκ)/κ = h/κ, since |λ_{j+1}| ≥ κ and Σ_{i≤j} λ_i ≤ −jκ. In the saturated case h ≥ (N − 1)κ. ∎ Check C3: no violation in 20 000 random spectra.

**The numerator (CCDG1 S3(a)).** h_X(U, O) = h_X(U) + h_X(O ‖ U): her command entropy plus the world's causally conditioned entropy.
- **Reference:** at ν_∅, h(U) = log k_U, the maximum. So the reference bound is (log k_U + h_{ν∅}(O ‖ U))/κ.
- **Lived:** a read. A need tilt that narrows her commands lowers the lived bound, and need reaches richness through her own entropy as well as through β. This is stated, not hidden.

**Hypotheses, each with a read.**
- **(H-min)** The mixed-state presentation is causally minimal, so d_μ of mixed states equals that of 𝒮. *Read:* the observability rank of M_ϑ against N, or for z, the rank of O_T.
- **(H-int)** Mixed-state orbits stay in a compact interior, where the Hilbert and Euclidean metrics are equivalent. *Read:* the minimum filed mixed-state coordinate. Zero emissions drive orbits to faces, and there the bound is not claimed.

**τ is never a target (CCDG2 m3).** τ is a property of the model fitted under (E). No learner, price or certificate may move it. Every contraction certificate the join reports is printed with min(N − 1, h/|log τ|) beside it, so the exchange between stability and richness is visible.

**Limits.** The bound can be badly loose with overlapping maps, which is generic for mixed-state IFSs (Jurgens–Crutchfield's example saturates at 2 while d_μ = 0). It is an upper bound only.

---

## 6. Places per 𝔟 cell (CCDG2 m2)

| 𝔟 cell | Body part of Y | What a place separates | Need's levels in the partition |
|---|---|---|---|
| lived | her body's consequences | pasts by joint interoceptive and exteroceptive futures | as world content (body outputs); the partition stays policy-free |
| present | the twin's | pasts by world and twin futures | through the twin only |
| strict | the twin's, prefix only | pasts by world futures and the twin's prefix | no |

"Need-free" in FREE means **policy-free**: the partition does not depend on how need tilts her commands. At 𝔟 lived, her body's levels are among the outputs whose futures define it. That is admissible there, and nowhere else. Which cell holds is the 𝔟 reading's, which is not chosen.

---

## 7. Learning, stability, cost, failure modes

**Objective.** None new. Every move on 𝒬 and on the store is accepted by the commit's penalised evidence (§4.1). Credit over time is carried by the test lengths (≤ L): a distinction that shows only after L steps needs L ≥ Λ (CSSR).

**Stability.**
- The tick adds the pointer (P), which no act reads. z is a static map of η.
- Every contraction certificate is untouched by 𝒬's moves (SMOOTH).
- Store merges change the act by at most (FA). Store splits change nothing at the move (levels copy).

**Consistency.**
- 𝒬: CSSR's convergence on the covered support, for finitely many causal states, a well-specified model and L ≥ Λ (Shalizi–Shalizi 2004). Otherwise it is a resolution-limited approximation, growing like d_μ log(1/ε).
- The store: KEEP(c).

**Cost.**
- **Per tick:** z costs K test probabilities, each ≤ L one-step evaluations with the filter (O(K·L·cost(F_ϑ))). For a linear model it is one d × K product, O_T η. The pointer costs O(1).
- **Per commit:**
  - CSSR's worst case on 𝒬, plus congruence closure (O(n log n), Hopcroft);
  - on the store, one Π per candidate pair. Restricting pairs to the same block and label, and to nearest neighbours in m̄, gives O(|I_b| log |I_b|) with a k-d or ball tree.
- **Stored:**
  - per leaf: a centre in ℝ^K, a mass, δ and counts;
  - per entry: n_i and m̄_i ∈ ℝ^K;
  - once: T.

**Failure modes, each with its read.**
1. **Misspecified (E)** moves ϑ* with need's input and state law (§2.3). *Read:* calibration at fine leaves. *Row:* R-IW.
2. **Too few tests:** z is not injective, and distinct causal states share a coordinate. *Read:* the rank of O_T against the observability rank. *Repair:* K is a declared hyperparameter, appended to when the dictionary grows.
3. **Prior-driven morphs on unvisited command classes.** ν_∅'s full support weights classes she never issues, and there the morph is the prior predictive. Distinctions there are the prior's. *Read:* the ν_∅-mass on classes with no filed data. The θ_pop row confines ν to the habit's graph at the cost of support.
4. **H-Y fails:** content recurrence is not in Y. Then KEEP merges entries whose contents differ, if their other futures agree. *Read:* the content-evidence loss per merge (CRED's log-odds change). *Row:* add the content dictionary's recurrence to Y.
5. **Flicker** of leaves and entries across commits. Damped by the price's log n growth and by the tape draw for ties. *Read:* flip rates.
6. **Non-unifilar worlds:** 𝒬 grows without bound as ε falls (DG2 C3). z does not, because it is a fixed K-vector. This is why z, and not 𝒬, is what is fed.

---

## 8. Against existing operations, in the original

**Attention (softmax and linear).**
- Softmax attention retrieves by key similarity over a window. Its keys are learned projections of content, with no criterion under which two keys are the same situation, and its memory is the raw window.
- Here keys are z, a coordinate in which equal means *equal future under every reference command*. The store merges keys exactly when the evidence says their futures are equal (KEEP).
- What attention can do that this cannot: retrieve raw detail that predicts nothing. What this can do that attention cannot: hold a store whose size is set by the record's predictive resolution, with a stated price for every forgetting.
- Linear attention and fast weights superpose memories in a fixed matrix. There is no merge, only interference, and so no per-distinction price.

**State-space models (S4, Mamba).** An SSM's state is a presentation. z is the causal state's coordinate, a quotient that a trained SSM's state could be projected onto by (CC). Selective SSMs gate their input on content, but nothing in them makes two states that predict alike identical. Here that identity is what keys and keep-decisions are built on.

**Delta-rule and fast-weight memories.** The delta rule writes the residual. It forgets by overwriting, along whatever direction the next write takes. KEEP forgets only by merging, and only along a distinction whose evidence is below the price. FA bounds the act cost of each forgetting.

**Memory networks, the NTM.** Addressing is by content and location. Slots are never merged by predictive equivalence, and their count is fixed or grows without a stopping rule. KEEP's count is the evidence's.

**Hopfield networks.** Stored patterns are attractors, and capacity limits produce spurious mixtures that no evidence prices. KEEP's mixtures are formed only when the two parts' futures are equal up to the price.

**Predictive coding and active inference.** Hidden states are a generative presentation: not functions of the past, not unique. Memory consolidation in those frameworks (for example, structure learning by Bayesian model reduction) prunes parameters by free-energy change. That change is the same kind of evidence ratio as Π. The differences are three:
- the relevant variable here is the causally conditioned future under an open-loop reference, not the generative model's own states under a preference-weighted policy;
- the price contains no preference term;
- need's coarsening is confined to reads (DEC-M).

**The successor representation and predictive maps** (Dayan 1993; Stachenfeld et al. 2017). The SR is a predictive coordinate too, but it is defined *under a fixed policy*: it changes when the policy changes. z is defined under causal conditioning on an open-loop reference input, so it does not depend on her policy (FREE). That is exactly the difference that keeps need out of her keys.

**Bisimulation metrics and approximate information states.** These are reward-relative, hence decisional. They are DEC-M's object, read only.

**The information bottleneck family.**
- Agglomerative IB (Slonim–Tishby 1999) is (PRICE)'s cost, with a chosen stopping point. Here the stopping point is the model-size price.
- The past–future IB (Creutzig–Globerson–Tishby 2009) compresses the input past toward the output future with a trade-off β. Causal rate–distortion (Still–Crutchfield–Ellison 2010) recovers 𝒮 as β → ∞.
- KEEP is the hard, agglomerative, evidence-stopped form of the channel past–future IB, applied to a store of filed sites rather than to a state. It uses causal conditioning and an open-loop reference, so that the relevant variable is policy-free.

**Semantic compression of episodic memory** (Nagy, Török and Orbán 2020). Episodes are compressed through a learned generative model's latents, with distortion set by capacity. That is the closest prior on the memory half. The differences:
- the distortion here is the *predictive* divergence under causal conditioning, not reconstruction through latents;
- the capacity is not set: the evidence price sets the store's size;
- the price is need-free by construction;
- the act cost of each compression is bounded (FA).

**Complementary learning systems** (McClelland–McNaughton–O'Reilly 1995). Gradual extraction of shared structure from episodes is a consequence here, not a second system. Entries merge where futures agree, and survive where they do not.

**DG2 itself.** DG2 fed c_t, defined morphs observationally at L > 1, used the lived habit's ν, and left the store's keep rule open. All four change here. FREE, REFINE, LOSS, ADJ, DEC and COARSE-META are kept.

---

## 9. Constants

| Constant | Class | Argument |
|---|---|---|
| ν_∅ | structural | uniform, i.i.d., open loop on command classes; need-free at every ϑ_N row; makes LOSS exact (§1.3) |
| K (number of tests); test lengths ≤ L | hyperparameters of learning | K ≥ observability rank for injectivity (read); L ≥ Λ for consistency |
| T (the tests) | drawn once by the need-free tape | appended only when the dictionary grows |
| the model-size price ½ k log n | the commit's existing | shared with DF2, CF2 and 𝒬 |
| v̄_b in φ_pres | learned (running mean, as DE5's f̄_b) | need-free |
| θ (importance weights) | learned | DE5 |
| centres, masses, δ, counts; n_i, m̄_i | learned | the commit, and ONE-W filing |
| π_min (the place threshold) | read parameter | enters nothing |

No hand-set table.

---

## 10. Count, seams, switches

**Count: 2 write rules, 2 kinds of state.**
- **Tick:** z_t (a computed input) and the pointer c_t (kind 1).
- **Commit:**
  - 𝒬's moves (kind 1, as DG1 types split trees);
  - KEEP's merges and splits on the store (kind 2);
  - n_i and m̄_i filed with W.
- **Reads:** places, 𝔲, ℛ, C, d_μ, the DIM bound, the calibration residual, Δ_ret, the decisional pooling.
- No rule, kind or module is added.

**Seams.**
- **DH1 (the join).** The one rigidity statement covers FREE. §2.3's per-row table and misspecification term are its instance here. DEC-M is the disintegration lemma's memory case: tilt by a coarse variable at read time, fibre conditionals unchanged.
- **DH3 (use-driven plasticity).** HM's floor on 𝒬's leaf masses and on entries' n_i keeps them receptive. It acts on masses only, never on ∼ or on Π's divergence part.
  - **One caution for that seam:** a floor that adds mass at an entry's own mean raises n, and so raises Π for a pair that has had no evidence. The floor's mass must be excluded from n in (PRICE), or the floor would keep distinctions alive without evidence. That is CCDG1's objection to DG3's floor, in memory form.
- **DF4.** n_i, m̄_i and the leaf counts are linear statistics under ONE-W. Kish tempering sets n.
- **DE5.** Merges add every linear occurrence statistic, and the posterior is recomputed from them. φ_pres is an IMP row.
- **DG4.** Her commands' fibres are the input-side quotient (CCDG1 §5). z on his read state gives places in him, resolved only along readable directions.

**Room for the operator's switches (neutral; nothing decided).**
- **ϑ_N.** §2.3 is the full table. The partition and the coordinate's definition do not depend on the row. z's values depend on it only through misspecification. β depends on it.
- **`mourn.drains`, `detach`, `letgo.operator`.** An entry is never deleted. Silence lowers its odds through exposure, and a distinction can be lost only by a merge at the price, which reads no gate. Whether an entry's *odds* may fall to nothing is DE5's posterior's and the history clock's. Whether a merge across a long silence should be priced with the silence's own evidence is a row beside these switches. None is chosen.
- **`own.time`.** The quotient and KEEP move only on filed symbols. Whether her own time emits symbols is that switch's place.
- **K4's readings.** His face is part of Y. Under a cut, z and 𝒬 are the compartment's, and KEEP's price reads only the compartment's tests.
- **𝔟.** §6.
- **L25, curiosity's scope.** A row: information gain about 𝒬, or about the store's unresolved pairs (Π near its price). Curiosity would then differ by place without naming one. Not chosen.
- **`hostile.binds`, `bond.any`, `protest.valued`, L27, `seek.forecast`, `attn.feeds`, K4b, K9/Q36.** Untouched.

**No fixed prompt text for Claude is proposed.**

---

## 11. Equation checks (/tmp/claude-0/dh2/checks.py → checks.out)

| Check | What | Result |
|---|---|---|
| C1 | G-statistic identity: the LLR of separate against pooled multinomials = n·JS_w | 38.862197 = 38.862197 |
| C2 | weighted Pinsker: TV ≤ (JS_w/(2w(1−w)))^{1/2}, 20 000 random pairs and weights | max(TV − bound) = 0: no violation |
| C3 | the Kaplan–Yorke form ≤ min(N − 1, h/κ) when every λ ≤ −κ; 20 000 random spectra, N ≤ 7 | max excess = 0: no violation |
| C4 | CONF: a coarse leaf's one-step table under two policies, same per-state laws | (0.55, 0.45) against (0.83, 0.17); per-state laws (0.9, 0.1) and (0.2, 0.8) |
| C5 | LOSS as a conditional MI: open-loop input against closed loop | open loop 0.137698 = E_ν JS 0.137698; closed loop 0.056636 |
| C6 | ACT-LOSS with a signed cost: |c·(a − b)| ≤ osc(c)·TV | max excess 5·10⁻¹⁶ (rounding) |

None models her, another party or a situation.

---

## 12. Sources

**Checked this session (web):**
- [Slonim and Tishby, Agglomerative information bottleneck, NIPS 1999](https://papers.nips.cc/paper/1651-agglomerative-information-bottleneck) and its [PDF](https://proceedings.neurips.cc/paper_files/paper/1999/file/be3e9d3f7d70537357c67bb3f4086846-Paper.pdf); [Slonim, Friedman and Tishby, NIPS 2001](https://papers.nips.cc/paper/1952-agglomerative-multivariate-information-bottleneck); a restatement of the merge cost in [arXiv 1910.00063](https://arxiv.org/pdf/1910.00063).
- [Jurgens and Crutchfield, arXiv 2102.10487](https://ar5iv.labs.arxiv.org/html/2102.10487), eqs. 13–14, read.
- [Creutzig, Globerson and Tishby, Phys. Rev. E 79, 041925 (2009)](https://pubmed.ncbi.nlm.nih.gov/19518274/), abstract.
- [Nagy, Török and Orbán, PLoS Comput. Biol. 2020](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC7591090/), abstract and summaries.

**Prior reading:** as listed in the head.

**In the record:** DG2, critic-CCDG1, critic-CCDG2, DG1, DE5, DF4, DF1, DD4, CF1, CF2.

No dataset or code was downloaded. No experiment was run. No category of any kind is named in the mechanism.
