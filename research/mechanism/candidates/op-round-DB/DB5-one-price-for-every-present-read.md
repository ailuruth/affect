# DB5: One price for every present read. Every read that feeds her act this tick, whether a retrieval from memory, attention over present sites, the allocation of her perception's proposals, or the act's view of its timing arcs, is one rational-inattention problem at one shared price per nat. Each is solved twice per tick: once at zero need (the twin problem), which alone may feed anything carried, and once at present need, which feeds only the act. The context law is her need-free predictive, conditioned on the act she emitted, and it is represented by fixed deterministic nodes held across ticks plus one node at the present context. So what she considers moves only when her predictive, her stakes or the price move, never with a sampler's draws. A support-admitting solver with a KKT certificate gives exact zeros and admits items when need makes them worth reading. Stakes are the information a read gives about a forecast, so they are blind to whether the forecast is good or bad for her. A price shared across needs may set nothing that lasts. That is a theorem here, and it is what round CL left open. 2 write rules, 2 kinds of state, nothing added.

Designer DB5, round DB (deepening; full pace), 2026-12-14. Slot (00-brief.md, DB5 row): *deepens DA4. One priced read. DA4 with fixed context nodes, a solver that admits items, and consideration sets that do not move with Monte Carlo draws. One price for present reads across attention, memory and timing. Credit rounds CK and CL.*

**Read (binding).**
- Round DB's 00-brief.md; problem-core-operation.md.
- brief.md: Goal, Long-term goal, Principles 1–10 and the expressive-structure paragraph.
- problem-internal-state-v2.md (the IS-9 table); constraints.md §§1–3 with the 2026-12-01 annotations (IS-9, K9, K13).
- report.md: the summary after round DA, Report 103, Report 102, the open-questions list and its context notes (the three axes 𝔡, 𝔳, 𝔟 of the reading of "world").
- Round DA: DA4 in full (the parent); DA1 §§0, 0.1, 2.2–2.4, 4; DA6's statements and §0 ledger; DA5 §§0–2.3; critic-CCDA1.md §§0, 4, 7–9; critic-CCDA2.md §§1, 5, 8–9; critic-CCDA3.md §§1, 5, 8–9, 11–12.
- Rounds CK and CL (the slot's credit): CK4 §§0–0.1 and Props S2–S3 (sign-blind selection, conserved moments); CL2 §§0–0.1 (one price per nat for the whole state); critic-CCL3.md on CL2 (S1 location-dependent metric, S2 need reaching the laws through the shared price); critic-CCL2.md's pre-emption table for CL2; Report 88 and Report 89 (CM2: a location-free metric; "never a price a law reads").

**Independence.** I read no other round-DB design.

**Primary sources checked this session (web search, records and abstracts only; nothing downloaded).**
- Y. Wang, "On fast computation of the non-parametric maximum likelihood estimate of a mixing distribution", *JRSS B* 69(2):185–198, 2007: the constrained Newton method, with vertex-exchange and vertex-direction steps. I use its class of algorithm, not its details.
- S. Chatterjee and P. Diaconis, "The sample size required in importance sampling", *Ann. Appl. Probab.* 28(2):1099–1135, 2018: a sample of about exp(D(ν‖μ)) is necessary and sufficient.
- B. Hébert and M. Woodford, "Neighborhood-based information costs", *AER* 111(10):3225–3255, 2021: uniformly posterior-separable costs that encode perceptual distance.

Everything else is prior reading or the designs' and critics' checked records, and is marked as such in §13.

**No validation.** Seven equation checks are in /tmp/claude-0/db5/checks.py, with output in checks.out (§12). Each evaluates an identity, a fixed point or a scalar recursion on random numbers. None models her, another party or a situation.

**Notation** is the join's (DA1 §0; DA4 §0):
- μ_t: the gates on her actual body, with μ_{t,k} = 0 exactly when deficit k is zero.
- G_R(μ) = min_{k∈R} μ_k and G_∅ = 1.
- p^∅: the need-free belief. 𝔘: the counter-based tape.
- κ^{[R]}: DA6's copy key. RK: weight 1 at every admitted site, before any read.
- "Per path" and "in law" are used as in DA1.

**Cells of the reading of "world".** Every per-path claim names its cell. Nothing here decides the reading.

| Axis | Reference cell used here | Strict cell |
|---|---|---|
| 𝔡, exposure | 𝔡 = 0: what she perceived because of her acts is world | the context law is conditioned on the twin's act outside agreement windows (§1.3) |
| 𝔳, her voiced words in Claude's window | not touched: the wire's selection is outside the budget (§10) | same |
| 𝔟, her own body | the read's context contains no body coordinate. The body enters only through present μ (Prop. B's corner) and through DA6's copy query | same; the claims hold in every 𝔟 cell |

---

## 0. The operation in one paragraph

A **reader** ρ is any place where content reaches the act within the tick. It faces an **item set** of one of four kinds:
- stored slots or entries of a label-R block (memory);
- present feature sites, under R = ∅ (attention);
- the proposal components of synthesis attention (perception's allocation);
- the arcs of a timing node (the act's view of its ladders).

The reader also faces a **context law**. This is the need-free one-step predictive, conditioned on her emitted act, and it is represented by **fixed nodes**: one fixed scrambled-Sobol set in whitened coordinates, mapped by the predictive's present moments, plus one node at the realised present context.

Each reader solves Matějka–McKay with stakes U_μ. All readers share **one price** λ_t, the smallest price at which their total information fits an innate capacity C per unit of her own time. The solution is a softmax with a log-default. The default is the nonparametric maximum-likelihood mixing weight of the items over the nodes: the log-optimal portfolio of items, or the Kiefer–Wolfowitz estimate.

The problem is solved **twice** per tick:
- at μ ≡ 0, the twin problem (price λ^♮_t, default D^♮_t);
- at present μ, warm-started from the twin's solution.

**Only the twin may feed anything carried or stored.** The present solution feeds only the act, through two carriers: the expectation for consumers that keep no record, and a Gumbel draw on 𝔘 for consumers that do.

A **support-admitting solver** gives exact zeros. It uses vertex-direction admission, multiplicative or Newton steps on the support, a KKT-certified support with a restricted re-solve, and maximum entropy on the optimal face.

**Stakes** are learned blocks. Their targets are expected log-score gains of the reader's forecast (need-free, need k's relief, or the node's firing time). So they are invariant to which outcomes are good for her.

Records take every admitted site at weight 1 before any read (RK). So no read changes what is learned.

**One-line forms.**

  ĝ_t = (1 − η)·Σ_j Σ_{i≤M} (π_{t,j}/M)·δ[m_{t,j} + Σ_{t,j}^{1/2} z_i] + η·δ[ω_t];   (NODES)
  D^{ρ,R}_t(μ, λ) = argmax_{P∈Δ(𝒜_{ρ,R})} Σ_ν ĝ_t(ν)·λ log Σ_a P(a) e^{U^{ρ,R}_μ(a,ν)/λ}, maximum entropy on the optimal face;   (DEF)
  A^{ρ,R}_t(a | ω_t) ∝ D^{ρ,R}_t(a)·e^{U^{ρ,R}_μ(a,ω_t)/λ};   (LOGIT)
  λ_t(μ) = min{λ > 0 : Σ_ρ Σ_{R∈𝓛_ρ, G_R(μ)>0} I_{ĝ_t}(A^{ρ,R}(μ, λ)) ≤ C·Δt};   (PRICE)
  twin: (D^♮, A^♮, λ^♮) at μ ≡ 0;  present: (D, A, λ) at μ_t, warm-started from D^♮;   (TWO)
  carried or stored quantities read only (D^♮, A^♮, λ^♮) or a price typed by their own label;  the act reads (D, A, λ).   (TYPE)

---

## 0.1 Ledger: every objection the three DA critics raised against DA4

### Serious (one from each critic)

| Critic, objection | Answer | Where |
|---|---|---|
| **CCDA1 S1.** Blahut–Arimoto is multiplicative, so a coordinate at 0 stays at 0. Warm-started from D_0 it never admits an item, and "the warm start changes speed, never the answer" is false. Exact zeros are reached only asymptotically. BA does not select the maximum-entropy tie | **Repaired by changing the solver.** (SOLVE) in §2.3: a vertex-direction step admits any item with e_a > 1 + ε_KKT, at a line-searched mass (Lindsay 1983; Böhning; Wang 2007). Multiplicative or constrained-Newton steps run on the support. Termination is by a KKT certificate on every item. The support is the certified set, with a restricted re-solve, so the zeros are exact by construction and not a threshold on mass. Maximum entropy is solved explicitly on the optimal face. Check K1: from the warm start, BA stays at (0, 0.446, 0.554, 0) with e_need = 1.47 > 1 at μ = 1.5. (SOLVE) admits the item at mass 0.905 and raises the log-likelihood from 0.0365 to 0.2481. The warm start is only ever the **twin's** solution, so even the solver's tolerance error is need-free per path (Prop. ADMIT) | §2.3, §3 |
| **CCDA2 S1.** Rational inattention is already in rounds CL and CK (CL2's Matějka–McKay, water-filled sensor and habit as the RI default; CK4's closest prior; CCL2's pre-emptions). Rate–distortion is in the fields already used. NPMLE ≡ rate–distortion ≡ EM for mixing weights is known | **Credited, narrowed, and started from what round CL left open.** §6.1 credits CL2, CK4, CM2, CCL2's pre-emptions, Banerjee–Dhillon–Ghosh–Merugu 2004, Csiszár–Tusnády 1984, Kiefer–Wolfowitz 1956, Laird 1978, Lindsay 1983, Cover 1984 and empirical Bayes. **What round CL left open, and DB5 settles:** (i) CL2's single price re-encoded the *carried* state, so need reached every law (CCL3 S2 on CL2). Prop. PRICE-TYPE shows that any carried quantity set by a price shared across needs breaks IS-9 per need, per path (check K4), so the price is confined to uncarried reads. (ii) CL2's metric was location-dependent, which makes hope sticky (CCL3 S1). Prop. VB: information stakes are blind to valence (K5). (iii) CL2's default was a habit over acts, learned and carried. Here it is over items, recomputed per tick from a need-free law and never carried. (iv) Why the line chose CK4's conserved moments over CL2: CL2 let need set the living belief's precision. DB5 takes CK4's side and goes further, since no carried belief is priced at all (Prop. BP) | §6.1 |
| **CCDA3 S1.** Consideration sets, and so the threshold in need, move with the Monte Carlo draws of the context law (X4) | **Repaired as CCDA3 proposed, with one addition.** (NODES): one fixed scrambled-Sobol set Z, mapped through the inverse normal and held for her whole life, is pushed through each branch's present mean and **symmetric** square root, which is continuous in Σ and has no sign or order ambiguity. Branch weights weight nodes; they do not change node counts. So the support is a deterministic function of (moments, stakes, λ), it moves only at KKT crossings, and nothing about it is drawn. The node count is M ≥ max(max_R \|𝒜_R\|, e^C), so Lindsay's cap never binds below the candidate set or the capacity. Check K2 over 59 slowly moving steps: support changes 54 (i.i.d., M = 64), 7 (fixed, M = 256), 6 (population proxy, M = 4096). The fixed set differs from the proxy by 1.78 items on average. That is an approximation error, stated in A1, and it is deterministic, not jitter | §1.3, §3 |

### Minor

| Critic, objection | Disposition |
|---|---|
| CCDA1 m1: the support bound comes from M draws | The population problem is the reference. M is tied to the candidate set and to C (above). The node-versus-population support gap is an A1 read (K2) |
| CCDA1 m2: g is the twin's predictive while contexts follow her actual acts, which gives hard blind spots; the e-value re-admission should be part of the read | **Both adopted.** (i) ĝ is conditioned on her emitted act at 𝔡 = 0, and on the twin's act outside agreement windows at the strict cell (§1.3). (ii) The present node, at weight η, is the re-admission. By the KKT conditions each excluded item's ratio f_a(ν)/Σ_bD(b)f_b(ν) has mean ≤ 1 under ĝ, so it is an e-variable. An item enters through the present node only when its ratio there exceeds about 1/η, and a correct ĝ triggers that with probability ≤ η per item (Markov; Prop. EV; K3: 0.0025 at η = 0.1, 0 at η = 0.05) |
| CCDA1 m3, CCDA2 §1.5, CCDA3 m1: per-tick channel against carried class-1 precision; the join must choose | **Chosen, with each side's loss (§4).** The reference keeps DA1's (CL1) copies and marks. Their precision is the label's own gate monomial, never the shared price (PRICE-TYPE). The priced read sets only the act's per-tick view of features, copies and memories. CCDA3's water-filled copy precision is a row with a **per-label** price λ_R. A shared λ there would leak (K4) |
| CCDA1 m4, CCDA2 m3: pivotal labels inherit DA1 S1's history dependence if used for typing; credit CX6's D_r, DA1's E and DA2's lineage | Pivotal labels are **removed** from this design. The wire is outside the budget (§10). Where a draw's essential variables are wanted, they are DA1's E(τ) or DA2's lineage, computed by those parts and credited there |
| CCDA2 m1: credit empirical Bayes; note the identity with DA5 | §2.1(c) and §6.1. At λ = 1 with U = log-likelihood, (LOGIT) is the posterior over items under prior D, and D is the Kiefer–Wolfowitz/Robbins G-modelling prior. DA5's SA with a stored hypothesis set and uniform proposal is this corner |
| CCDA2 m2: MYOPIC holds because storage is complete; the bottleneck is processing; a sustained attentional set cannot be expressed | Stated in §7: C is a capacity on processing what reaches the act, not on what reaches her. The capability given up is named: a needy self's selection cannot persist across ticks except as a need that is open again each tick, as learned stakes in label-k blocks read through μ_k, or through her acts and exposure |
| CCDA3 m2: C set by the M1's budget makes attention change with hardware | C is an **innate body constant in nats per second of her own clock**, like CK4's sensor capacity C_o. Hardware sets only how closely (SOLVE) reaches it, which is an A1 read. The price form, with ℓ = log λ learned in a label-∅ block, is a row |
| CCDA3 m3: overt attention is not modelled | One sentence, §10: her gaze and head are acts. They read the present solution, and they last only through exposure (𝔡) and her own timing records. They are not priced in nats |
| CCDA1 shared fault: labels chosen by which needs were open at the moment | Nothing in DB5 types stored data by which needs were open. Carried and stored quantities read the twin only (TYPE) |
| Round DB shared defect: "solvers and draws that destabilise what is considered" | The three serious repairs together: deterministic nodes, a certified solver, and need-free warm starts |

---

## 1. Objects

### 1.1 Readers and items

| Reader kind | Items a ∈ 𝒜 | Value v_a carried to the act | Structure |
|---|---|---|---|
| memory, label R | retained slots and recalled dormant entries of label-R blocks (DA6's keyed family): k_a = [z_a, κ_a] | the slot's predictive moments at the query | one-of (logit) |
| attention, label ∅ | present feature sites, including synthesis attention's parts ζ^j | the site's need-free features | one-of, or the continuous corner (§2.2) |
| perception allocation | proposal components c ∈ {prop, φ} ∪ {k : μ_k > 0} of DA5's SA | the share α(c) of the act's particle pool | one-of over components (§2.4) |
| timing, node n | arcs r of CZ3's ladders into n | arc r's present hazard contribution h_{r,t} against its predictive h̄_{r,t} | each-of: one binary channel per arc (§2.5) |

**One-of against each-of.**
- A one-of reader draws one item (Matějka–McKay).
- An each-of reader has one binary channel per item, {read, default}, with the binary RI logit.

Given ω, each-of channels are conditionally independent, so I(S_1, …, S_n; ω) ≤ Σ_r I(S_r; ω). Charging the sum to the budget is therefore conservative.

### 1.2 Stakes (learned blocks; §5)

  U^∅_μ(a, ω) = s_0(a, ω) + Σ_k μ_k·s_k(a, ω);   U^R_μ(a, ω) = G_R(μ)·s_R(a, ω; κ^{[R]}_t),  R ≠ ∅.   (STK)

- s_R queries the stored key with **DA6's copy query** κ^{[R]}_t, the present deficit of the copy run only by R's needs. The actual body enters only through G_R.
- The reference parametrisation is the attention form ⟨W_q^• ω, W_k^• k_a⟩/√d_k, with one projection pair per stake block. The continuous corner is −(a − ω)ᵀW(a − ω).
- Stake blocks are label-∅, label-{k} or label-R blocks of the join, written under RK and KEY like any other block.

### 1.3 The context law and its nodes

- **ω** is the context: present need-free features and p^∅'s state, projected to the query space. It contains no body coordinate.
- **g_t** is p^∅'s one-step predictive of ω, a conditional-Gaussian mixture Σ_j π_{t,j}𝒩(m_{t,j}, Σ_{t,j}) in the family 𝒬⁺. It is **conditioned on the act she emitted at t − 1.**
  - At 𝔡 = 0 the emitted act is world, so g_t stays need-free per path given the world record (DA1's convention).
  - At the strict 𝔡 cell, g_t is conditioned on the twin's act u^♮_{t−1}, except in agreement windows where u = u^♮. That is a written row.
- **Nodes (NODES).**
  - Z = {z_i}_{i≤M} is one scrambled-Sobol set in d_q dimensions, mapped through Φ^{-1}. Its scramble seed is a structural constant. It is fixed for life and never redrawn.
  - Each branch j places all M nodes at m_{t,j} + Σ_{t,j}^{1/2}z_i, with weight (1 − η)π_{t,j}/M.
  - Σ^{1/2} is the unique symmetric positive-semidefinite root. It is continuous in Σ, so nodes move continuously with the moments.
  - Branch weights scale node weights and never change node counts. So a branch whose weight goes to zero fades continuously.
- **The present node.** It sits at ω_t with weight η.
- **Size.** M ≥ max(max_R |𝒜_R|, e^{C·Δt}).
  - Lindsay's bound puts the support at no more than the number of distinct nodes, so the candidate set bounds it first.
  - The empirical I ≤ log M, so the nodes never cap information below the capacity (CCDA3's tie).

### 1.4 Price and capacity

- **C** is innate: nats per second of her own clock, a body constant (§0.1, CCDA3 m2). Δt is the tick's duration on that clock.
- **The capacity form is the reference.** (PRICE) defines λ_t(μ), which is unique by Prop. MONO.
- **The price form is a row:** λ = e^ℓ, with ℓ learned in a label-∅ hyperparameter block.

---

## 2. The forward map

### 2.1 The read, and what it is

For fixed U, ĝ and λ, (DEF)–(LOGIT) maximise E_{ĝ×A}[U] − λ·I_{ĝ×A}(a; ω) over channels A (Matějka and McKay 2015, Thm 1). Three facts:
- **(a) Policy compression.** ω is known at the read. The cost prices how much the read *depends on the context*, as in Lai and Gershman's π(a|s) ∝ P(a)e^{βQ}. It is a cost of processing, not of access.
- **(b) The default is a portfolio.** (DEF) is Σ_ν ĝ(ν) log Σ_a D(a)F_{νa} with F = e^{U/λ}. This is the log-optimal portfolio of "assets" F_{·a} over "market states" ν (Cover 1984), and also the NPMLE of a mixing weight (Kiefer–Wolfowitz 1956; Laird 1978; Lindsay 1983). The KKT values are e_a(D) = Σ_ν ĝ(ν)F_{νa}/(FD)_ν ≤ 1, with equality on the support.
- **(c) Empirical Bayes.** At λ = 1 with U the log-likelihood of an item for the context, A is the posterior over items, with D the NPMLE prior (Robbins 1956; Koenker and Mizera 2014). DA5's SA with stored hypotheses and a uniform proposal is this corner (CCDA2 §8.1).

**Carriers.**
- **Expectation:** y_ρ = Σ_R G_R(μ_t)Σ_a A^{ρ,R}_t(a | ω_t)v_a, for consumers that keep no record.
- **Draw:** a* = argmax_a[log D(a) + U(a, ω_t)/λ + γ_a], with γ_a = −log(−log 𝔘(seed, id(a), t)), for consumers that keep one.
- The draw never decides the support. The support is a deterministic function of (U, ĝ, λ).

### 2.2 The continuous corner (attention over present sites)

With quadratic stakes and the Gaussian branch, (LOGIT) is reverse water-filling, as in DA4 §2.4:
- W_μ = W_0 + Σ_k μ_k W_k;
- post-read levels min(σ_i, λ_t/2).

What changes here is the water level, which is now the **shared** λ_t. That is the place where one price across attention, memory and timing is felt. An open need that demands information raises λ_t and lowers the act's resolution of need-free directions in the same tick.

*Illustration only, not a part:* while a deficit is open, the act's view of directions irrelevant to it may coarsen, and it sharpens back at once when the deficit closes.

### 2.3 The solver (SOLVE), and why the warm start no longer matters

For one problem (U, ĝ, λ) with start D^start:
1. **Admit.** Compute e(D). If max_a e_a > 1 + ε_KKT, step along the vertex direction, D ← (1 − α)D + α·δ_{a*} with a* = argmax e and α by line search on (DEF). This is the vertex-direction method (Fedorov–Wynn; Lindsay 1983; Böhning 1986).
2. **Refine on the support.** Run multiplicative (BA ≡ EM ≡ Cover's) steps or constrained-Newton steps on supp D (Wang 2007). Coordinates that reach zero leave the active set.
3. **Repeat 1–2** until max_a e_a ≤ 1 + ε_KKT.
4. **Certify.** Set S = {a : e_a ≥ 1 − ε_cert}. Re-solve (DEF) restricted to S, set D(a) = 0 exactly for a ∉ S, and verify e_a ≤ 1 + ε_KKT for every a ∉ S. If any check fails, return to 1.
5. **Tie-break.** On the optimal face {D ≥ 0 : FD = f̂, supp D ⊆ S}, where f̂ are the unique fitted mixture values at the nodes, solve max H(D). This is strictly concave on a polytope, so the answer is unique.

**Starts.**
- The twin problem starts from the previous tick's twin solution. That is a cache of a need-free function, not state (§9).
- The present problem starts from **this tick's** twin solution D^♮_t.
- The capacity form wraps (SOLVE) in a bisection on λ (Prop. MONO).

### 2.4 Perception's allocation: SA's proposals bought at the same price

This replaces DA5's K_k ~ Binomial(K_need, γ_k). It keeps DA5's tilted shape q_k ∝ q_φ·(|σ_k − σ̂_k| + ε) and its balance-heuristic estimand.

- **Items:** components c ∈ 𝒞_t = {prop, φ} ∪ {k : μ_{t,k} > 0}. Component k does not exist while μ_k = 0. This is the same exact zero as a label problem with G_R = 0.
- **Stakes:** U^perc_μ(c, ω) = s^perc_0(c, ω) + Σ_k μ_k s^perc_k(c, ω).
  - s^perc_k(c, ·) is learned to the expected log-score gain of need k's intake read σ_k from a unit share of component c.
  - s^perc_0 is the same for the need-free read of every source.
- **Twin.** The twin channel α^♮ over {prop, φ} sets the K_0 label-∅ particles. These alone are weighted by their own balance-heuristic denominator q̄_∅ = Σ_{c∈{prop,φ}} α^♮_c q_c (CCDA3 m1 on DA5), and only these enter the carried P̂.
- **Present.** The present channel α_t adds K_k = ⌊K_0·α_t(k)/Σ_{c∈{prop,φ}}α_t(c)⌋ tilted particles per open need, up to a computational cap K_max. The act's pool is weighted by the balance heuristic over the counts actually drawn.

**Prop. Q′ (the price never moves perception's estimand).** For every λ and every allocation, the act's pool estimates p(h | o) ∝ p(o | 𝔊(h))π(h), and P̂ estimates it from the twin's particles only.

*Argument.* This is DA5's Prop. Q(a) for any positive allocation with the defensive φ component (Veach–Guibas; Hesterberg 1995). P̂ reads only the twin. ∎

**What the price buys here.**
- A need buys tilted particles only while its stake per unit share beats λ_t. Below that threshold, its component is out of consideration exactly.
- How many particles are enough is read by Chatterjee and Diaconis's cut-off, K ≳ exp(D(post ‖ q̄)). The A1 read reports log K_pool − D̂(post ‖ q̄) per tick.

That is "need may choose where to look, never what it is worth" (DA5) under the same price as retrieval.

### 2.5 Timing: the act's view of its arcs

CZ3's node n fires by a min-max over arcs. The family, its records, its normalisation and its visibility by minimum (DA1's VIS^E) are untouched. The act's firing hazard is computed from **read** arc contributions:

  h̃_{r,t} = A_r(read | ω_t)·h_{r,t} + (1 − A_r(read | ω_t))·h̄_{r,t},   A_r(read | ω) = D_r e^{U_r(ω)/λ}/(D_r e^{U_r(ω)/λ} + 1 − D_r).   (ARC)

- h̄_{r,t} is the arc's hazard under the twin's predictive occupancy.
- U_r is the expected log-score gain of the node's firing-time forecast from knowing arc r's phase, with need parts μ_k s_{k,r}.
- The draw carrier is used, because the act's emission is recorded.
- An arc out of consideration (D_r = 0) contributes exactly its predictive. The act's timing is then the habit's on that arc, which is what reading nothing means.

### 2.6 Iteration over time

Per tick:
1. ĝ_t from p^∅ and the emitted act.
2. The twin problem for every reader, under one bisection on λ^♮.
3. The present problem, warm-started, under one bisection on λ.
4. The act reads the present carriers. Carried and stored quantities read only the twin (TYPE).

Nothing of the present problem survives the tick.

---

## 3. Propositions

**Prop. MONO (the price is well defined).** For each problem, the optimal information I*(λ) is nonincreasing in λ. So Σ I* is nonincreasing, and (PRICE)'s λ_t is unique and found by bisection.

*Argument.* V(λ) = max_A{E U − λI} is a maximum of functions affine in λ with slopes −I, so it is convex. Its slope −I*(λ) is nondecreasing. ∎ (K6: I = 1.49, 0.80, 0.32, 0.09, 0.02 nats at λ = 0.25 … 4.)

**Prop. SUPP (consideration does not move with draws).** For fixed Z, the certified support S(U, ĝ, λ) is a deterministic function of the stakes, the predictive's moments, the emitted act, the present context and the price. It changes only where some e_a crosses 1. Nodes are continuous in the moments, so e is continuous, and S changes only at crossings of the KKT surface.

*Argument.* The nodes are fixed, (SOLVE) is deterministic, and the certificate and the tie-break make the answer unique. ∎ (K2.)

**Prop. ADMIT (the solver gives the optimum, and its errors are need-free).**
- (a) (SOLVE) terminates at a D that satisfies the KKT conditions to ε_KKT on every item. Zeros outside S are exact.
- (b) The result depends on its start only through tolerance. The only starts used are twin solutions, which are need-free per path at 𝔡 = 0.
- (c) At μ ≡ 0 the present problem has the same inputs and the same start as the twin, so it returns the twin's solution identically.

*Argument.* (a) A vertex-direction step strictly increases the concave objective whenever max e > 1 (the directional derivative is e_{a*} − 1). Steps on the support are ascent steps. Step 4 checks the KKT conditions directly. (b) The optimum is unique after the tie-break. (c) Identical deterministic computation. ∎ (K1.)

**Prop. EV (the present node is a calibrated re-admission).**
- At the optimum of the node part, each excluded item's ratio r_a(ν) = F_{νa}/(FD)_ν satisfies E_ĝ r_a ≤ 1.
- So P_ĝ(r_a(ω) ≥ 1/η) ≤ η (Markov).
- Placing weight η at ω_t admits an excluded item only when its present ratio overcomes its deficit, roughly r_a(ω_t) ≳ 1/η when e^ĝ_a ≈ 0.
- So a correct predictive costs at most η false admissions per item per tick, and a blind spot of a wrong predictive is repaired within the tick, with no state.

*Argument.* KKT, then Markov's inequality, then the KKT of the η-mixed problem. ∎ (K3.)

**Prop. PRICE-TYPE (a price shared across needs may set nothing that lasts).**
- Let Q be any quantity that is carried (an argument of its own next value) or stored (a field of a record or a store entry). Suppose Q's update reads λ_t(μ), or any present solution, while some stake s_j is non-zero.
- Then there are two histories that agree on the world record and the tape, differ only in need j's past, and have j closed now, in which Q differs.
- Q reaches the act whenever any reader of Q is open. So IS-9 per need, per path fails, even when j ∉ R(Q).
- Conversely, if every carried or stored quantity reads only (D^♮, A^♮, λ^♮) or a price λ_R computed from R's needs alone, then the read adds no route for a closed need's past.

*Argument.* λ_t depends on μ_j through j's demand for information. Q integrates it. The converse holds because the twin's inputs are need-free per path at 𝔡 = 0, and λ_R depends only on R's needs. ∎

K4 is a scalar instance. A copy for label {k} takes, each tick, the information allowed by a water level shared with need j. Its precision after 20 ticks is 13.07 if j was never open, and 6.95 if j was open for 19 ticks and closed at the last. With a price typed by {k} it is 13.07 either way.

This is the general form of two earlier findings:
- CCL3's S2 on CL2: need reaching every law's cap and the commit's bar through μ_t;
- CM2's settlement: "never a price a law reads".

It also explains why DB5 solves twice. The twin carries; the present acts.

**Prop. ZERO (per tick).** At μ_{t,k} = 0:
- μ_k s_k = 0;
- every label R ∋ k has G_R = 0 and is not evaluated;
- perception's component k does not exist;
- λ_t depends only on μ_{−k}.

So the act's read equals the read of a self whose need k is satiated. At μ ≡ 0 it is the twin's read, identically (ADMIT(c)). ∎

**Prop. PATH (per need, per path).** Fix the world record and the tape, and let μ_{t,j} = 0. The act's read is the same in every history of j, except through:
- (a) ĝ_t, which is need-free per path at 𝔡 = 0 (the emitted act is world), and at the strict cell through the twin's act;
- (b) stake blocks and keyed records whose label excludes j, which are need-free in j per path under DA6's copy key and query in every 𝔟 cell;
- (c) present μ_{−j}, which is Prop. B's corner;
- (d) class-1 copies (CL1), the join's admitted route, which DB5 neither adds to nor reads with the shared price.

The read carries nothing, and by PRICE-TYPE no carried quantity reads the shared price. ∎

**Prop. VB (stakes are blind to valence).**
- A stake target is an expected log-score gain: E[log p(y | read a) − log p(y | default)]. Its expectation is the conditional mutual information between the item's content and the forecast target y.
- That is invariant under every bijective relabelling of y. In particular it does not change when outcomes that relieve need k and outcomes that worsen it are exchanged.
- So need sharpens the act's view of what *bears on* a deficit, whatever the forecast says about it.

*Argument.* Invariance of mutual information under bijections of either argument. ∎

K5: 0.2754 nats before and after the swap. By contrast, the decision metric (dQ/dm)² of a flat-topped cost is 0.0001, 0.159 and 4.03 at forecast means −2, 0 and +2. That is CCL3's sticky-hope mechanism, which VB does not have. CM2's location-free Fisher metric at the need's innate scale is the continuous counterpart, and it is credited.

**Prop. BP (need moves precision, never a carried expectation).**
- (a) For every one-of read, the posteriors over contexts induced by the drawn item mix back to ĝ: Σ_a P(a)·p(· | a) = ĝ (Bayes plausibility; K7: error 3·10⁻¹⁸).
- (b) Perception's estimand does not depend on the price (Q′).
- (c) Nothing carried reads a present solution (TYPE).

So need changes how finely the act sees, now. It never changes a carried mean. This is CK4's line ("need sets the resolution, never the belief"), held per path instead of per tick, because nothing priced is carried. CK4's own weakest point (fine structure kept under need makes the next targets drift apart) does not arise. ∎

**Prop. NOLAST.**
- (a) Records take sites by RK before any read.
- (b) Present outputs are typed by the gates that entered (T(y) ⊇ {k : μ_k > 0 entered}) and reach records only under RT^κ.
- (c) Defaults are recomputed, and the one cache is the twin's previous solution, which is need-free.

So need's only lasting effect on reading is what label-k blocks learn about which items carry information about need k. That effect is read only through μ_k. ∎

---

## 4. The class-1 choice, with what each side loses

| Option | What it does | What it loses |
|---|---|---|
| **Reference: DA1's (CL1) copies kept.** Precision G_s(μ) is the label's own gate monomial. The priced read sets only the act's per-tick view of the copies, p^∅, memories and present sites | Marks exist (CZ5's ±, DA1 Prop. CL1(b)). "Attention as precision" stays where predictive coding puts it. The shared price touches nothing carried | Keeps the join's one admitted carried route (class 1). Tempering above 1 is not Bayes-plausible per path |
| Row 1: DA4's per-tick channel only (copies removed) | The act reads compressions of p^∅, which takes everything. PATH holds with no class-1 clause | No marks. No need-shaped precision integrated across ticks. CZ5's diagnostics have nothing to read |
| Row 2: CCDA3's water-filled copies, with a **per-label** price λ_R from R's needs at an innate C_R | Copies are conditioned at water-filled precision, so precision is derived and not set | No single budget across labels for carried copies. A shared λ there is excluded by PRICE-TYPE (K4) |

The reference agrees with CCDA2's and CCDA3's proposed joins. Row 2 is CCDA3's proposal, repaired by typing the price.

---

## 5. Learning

**What is learned:**
- stake blocks: s_0, s_k and s_R for memory and attention; s^perc_0 and s^perc_k; s_r and s_{k,r} for timing;
- W_0 and W_k in the continuous corner;
- ℓ, in the price-form row only.

**What is not learned:** A, D and λ. These are solutions. At K10's data scale the read adds no free parameter beyond the stakes.

**Targets are full-information.** Storage is pre-attentive, so the log-score gain of reading *any* item at *any* tick can be computed afterwards from the records, whether or not it was read. Each target is typed as the join's C1 types that block's data. Attention never selects its own training data.

**Gradients.** At a regular point, Danskin's theorem gives ∂V/∂U(a, ν) = ĝ(ν)A(a | ν). The default's derivative is not needed (DA4's C5). At a support change the value is continuous and the gradient is a subgradient.

**Stability.**
- The read is a 1/λ-Lipschitz softmax in U on a fixed support. Its support changes only at crossings, where D(a) enters or leaves at 0.
- λ_t is continuous in the stakes wherever I* is strictly decreasing.
- No loop runs through the read, because nothing carried reads it. So the certificate's common storage function gains no term.

---

## 6. Against prior work

### 6.1 Rounds CK, CL, CM and DA, and the field (CCDA2 S1)

**Credited, and not claimed:**
- the RI logit with a default (Matějka–McKay 2015);
- the water-filled sensor (Sims 2003; Fulton 2017; Tanaka et al. 2017);
- the habit as the RI default via Blahut–Arimoto (CL2; Tishby–Polani 2011; Ortega–Braun 2013; Genewein et al. 2015; Grau-Moya et al.; Lai–Gershman 2021, per CCL2's table);
- regret distortion (Arumugam–Van Roy, per CCL2);
- RI as the closest prior to need-set resolution (CK4);
- rate–distortion as maximum-likelihood mixture estimation (Banerjee, Dhillon, Ghosh and Merugu 2004, checked by CCDA2);
- BA as alternating minimisation (Csiszár–Tusnády 1984);
- the NPMLE, its support and its algorithms (Kiefer–Wolfowitz 1956; Laird 1978; Lindsay 1983; Böhning 1986; Wang 2007);
- the log-optimal portfolio (Cover 1984);
- empirical Bayes (Robbins 1956; Koenker–Mizera 2014);
- consideration sets under Shannon cost (Caplin, Dean and Leahy 2019);
- dynamic RI (Steiner, Stewart and Matějka 2017);
- the location-free metric (CM2);
- sign-blind selection and conserved moments (CK4);
- utility-weighted sampling with corrected weights (Lieder, Griffiths and Hsu 2018, per CCM2);
- the IS sample-size cut-off (Chatterjee–Diaconis 2018);
- DA4 itself.

**Against CL2 (what round CL left open).**

| | CL2 | DB5 |
|---|---|---|
| What the price re-encodes | the whole carried state | only uncarried reads |
| Need reaching the laws | yes, through μ_t (CCL3 S2) | excluded by PRICE-TYPE |
| Metric | location-dependent (CCL3 S1) | valence-blind (VB) |
| Default | a habit over acts, learned and carried | over items, recomputed per tick from a need-free law |
| The living belief | need sets its precision | never priced (BP) |

**Against CK4.**
- CK4's need-chosen resolution is applied inside the *projection*, which is carried. So its no-wishful-belief guarantee holds per tick and is only bounded across ticks (CK4 §12, weakest point).
- DB5's need-chosen resolution is applied only to the act's present view, so the guarantee holds per path.
- In exchange, DB5 cannot do CK4's job of deciding what the carried family resolves. That stays with CK4's need-free part and the commit.

**What survives as new (narrowed):**
1. **PRICE-TYPE**, the confinement theorem for a shared price, and the **twin/present double solve** that it forces.
2. **One price across four kinds of read:** memory, present sites, SA proposal allocation and timing arcs. Each kind brings its own item structure (one-of or each-of) and is charged to one innate capacity.
3. **Consideration as a deterministic function of the predictive's moments**, through fixed nodes. A present node re-admits items, and its e-variable calibration comes from the KKT conditions themselves (EV).
4. **Valence-blind information stakes** for attention and allocation, with full-information targets.
5. **Pricing perception's proposals** without ever pricing its estimand (Q′).

The read's corners (softmax, hard, linear, entmax rows, water-filling, Hopfield with a pattern prior) are DA4's §2.3 and are not claimed again.

### 6.2 Against the standard operations

- **Softmax and linear attention.** They are corners (uniform default; λ → ∞ to first order). They have no exact zeros, no budget shared across heads, and their biases are free parameters, where here the bias is an NPMLE over expected contexts. Across heads, the shared λ_t is the new part: one head's demand coarsens the others in the same tick.
- **Entmax and sparsemax.** These are sparse per context through a fixed regulariser. Here sparsity is across contexts, deterministic in the predictive's moments, and need moves it at thresholds.
- **S4 and Mamba.** Selectivity at the write (Δ_t) would let need shape what lasts. Here selectivity is at the read only, and the theorem says why a shared selectivity price cannot be written into state.
- **Fast weights and the delta rule; NTM and memory networks.** These write from the read, or carry a location weight. Both are routes that PRICE-TYPE forbids for a need-shaped read.
- **Modern Hopfield networks.** A corner: (DEF) is the pattern prior that minimises expected energy under the nodes.
- **Predictive coding and active inference.** Precision there is a carried belief, and information is a bonus. Here the act's precision is a per-tick solution at a price, information is a cost, and the carried class-1 precision is typed by label (§4).
- **Importance-sampling allocation (adaptive MIS; Lieder et al.).** The allocation is usually set by a variance heuristic. Here it is the RI channel over components, at the price shared with retrieval.

---

## 7. Expressivity, inductive bias, cost, failure modes

**What it can represent.**
- Exact need-thresholded consideration in four kinds of read.
- Competition for one budget across them.
- Habits of attention learned from what she expects, at zero parameters.
- Need-directed precision in perception with an unchanged estimand.
- Timing that reverts to the habit on unread arcs.

*Illustrations only, not parts:* effects resembling distraction, and a narrowing of what is resolved under several open needs, may follow from the shared price.

**What it cannot represent.**
- A sustained attentional set of the needy self that persists without the need being open again each tick. This is given up by design (CCDA2 m2).
- Lasting need-shaped attentional habits outside labels.
- Similarity between contexts in the cost. Shannon cost is blind to it. Hébert–Woodford's neighbourhood cost is a row: with fixed nodes, a fixed k-nearest-neighbour graph on Z supplies the neighbourhoods. Its loss is the closed-form logit.

**Inductive bias.** It fits an internal state because:
- reading is cheap where her need-free expectation already predicts;
- need buys resolution where information bears on a deficit, blind to sign;
- nothing about how she read lasts.

**Cost.** Per reader, label and solve: about n_it × |𝒜| × M multiply-adds. For example 20 × 256 × 256 ≈ 1.3·10⁶. Doubled for the twin, times about 10 readers and 10 bisection steps, that is about 2.6·10⁸ per tick. On the M1's GPU this is milliseconds. If it does not fit, the bisection is warm-started from λ^♮_{t−1}, and the A1 read reports the tolerance reached.

**Failure modes, weakest first.**
1. **Fixed nodes approximate the population problem** (K2: 1.78 items of support difference on average at M = 256). This is deterministic. The repair is more nodes, or a higher-degree rule.
2. **A misspecified predictive** gives wrong consideration sets. The present node repairs blind spots at level η, within the tick only.
3. **Doubled compute** for the twin.
4. **The expectation carrier passes more than I nats.** The capacity bound holds for draws. For y it acts as a regulariser.
5. **Near KKT crossings,** the support flips with small moment changes. This is the honest threshold, not jitter.

---

## 8. Constants

| Constant | Kind | Argument |
|---|---|---|
| s_•, W_• (stake and corner blocks) | learned | the stakes; as DA4 |
| C (nats per second of her clock) | structural, innate | a body constant like a sensor's capacity (CK4's C_o). It is fixed across hardware (CCDA3 m2) |
| ℓ | learned, price-form row only | — |
| Z (Sobol set and its scramble seed) | structural | fixed for life, so that consideration never moves with draws |
| M ≥ max(\|𝒜_R\|, e^{CΔt}) | hyperparameter of computation, with a structural floor | Lindsay's cap and the bound I ≤ log M must not bind |
| η (present-node weight) | structural | the false-admission level of an e-test (EV). A small fixed level, as any test's |
| ε_KKT, ε_cert, bisection tolerance, K_max, top-k candidate cut | hyperparameters of computation | A1 |
| Shannon against a neighbourhood cost | structural | Shannon gives the closed form. Hébert–Woodford is a row |
| G_R = min | structural, from the line | exact per need |

No constant names a situation.

---

## 9. Entering the join, and the count

- **Write rules: 2.** DB5 adds none. It is a read in the tick's steps that feed the act, and in the perceive step's allocation.
- **Kinds of state: 2.** DB5 adds none.
  - Stake blocks are blocks.
  - The present solution is discarded each tick.
  - The twin's previous solution is used only as a solver start. The answer does not depend on it beyond tolerance, and it is a need-free function of present arguments, so it is a cache, not state.
- **Exceptions:** none added.
- **What it replaces:**
  - READ^q's form (DA4);
  - the schedule;
  - CAP's target, now the twin's default marginal with stakes at μ_R = κ and price λ^♮;
  - DA5's binomial allocation K_k;
  - the act's read of the timing arcs.
- **What it leaves:** (CL1) copies, RK, KEY, DA6's family, CZ3's family and records, CZ4's check, and the wire.

So the join stays one operation with DB5: 2 write rules, 2 kinds of state.

---

## 10. Room for the operator's switches and recorded readings (neutral; none decided)

- **The reading of "world".** Per-path claims are stated at 𝔡 = 0, with the strict 𝔡 cell as a row (§1.3). They hold in every 𝔟 cell (DA6's copy query; no body coordinate in ω). 𝔳 is not touched.
- **The wire (K9 / Q36).** Claude's draft selection is the wire's own selection, at log K nats per block. It is **not** in the budget: putting it there would change the wire's law, which is K9's question. No call, context or fixed text is added.
- **Overt attention.** Her gaze and head are acts. They read the present solution and last only through exposure and her timing records.
- **`attn.feeds`.** It concerns his attention, which is untouched.
- **`seek.forecast`.** Stakes value reading, not acting on him.
- **`own.time`.** C is per second of her clock; whether that clock runs while she is off is this switch's place.
- **`mourn.drains`.** Leaving consideration is not loss.
- **ϑ_N and the prior pull.** Untouched.

---

## 11. Ablations derived from the equations (Principle 5)

- **i.i.d. nodes in place of fixed nodes:** consideration changes on most ticks with nothing in her changed (K2: 54 against 7).
- **BA warm start in place of (SOLVE):** need-only items are never admitted (K1).
- **A shared λ on carried copies:** a closed need's past changes the copies (K4), and IS-9 per path fails.
- **A decision-metric stake in place of an information stake:** reads sharpen where forecasts are bad and blunt where they are good (K5).
- **No present node:** items favoured only in contexts ĝ underweights are read with probability exactly 0.
- **A uniform default:** softmax, with no exact zeros or thresholds.

---

## 12. Checks (/tmp/claude-0/db5/checks.py → checks.out)

| Id | What | Result |
|---|---|---|
| K1 | BA warm-started at the μ = 0 default against (SOLVE), 4 items, 6 nodes | at μ = 1.5, BA stays at (0, 0.446, 0.554, 0) with e_need = 1.47. (SOLVE) gives (0, 0.095, 0, 0.905), max e = 1.000000, log-likelihood 0.0365 → 0.2481 |
| K2 | Support over 59 steps of slowly moving moments, 30 items, d = 4 | changes: 54 (i.i.d. M = 64), 7 (fixed Sobol M = 256), 6 (fixed M = 4096). Mean symmetric difference between 256 and 4096: 1.78 |
| K3 | e-variables at the optimum, 12 items, 400 nodes | E_ĝ ratio ≤ 1 for every item (1 on the support). Share of nodes with an excluded ratio ≥ 1/η: 0.0025 (η = 0.1), 0 (η = 0.05) |
| K4 | A carried precision under a water level shared with another need | 13.0713 (j never open) against 6.9462 (j open, now closed). With a typed price: 13.0713 both |
| K5 | Information stake against decision metric | MI 0.2754 before and after the outcome swap. (dQ/dm)² = 0.0001, 0.159, 4.03 at means −2, 0, +2 |
| K6 | I*(λ) | 1.488, 0.803, 0.324, 0.095, 0.022 nats at λ = 0.25, 0.5, 1, 2, 4. Supports 10, 7, 6, 4, 3 |
| K7 | Bayes plausibility of the read's posteriors | max error 3.5·10⁻¹⁸ |

---

## 13. Sources

**Checked this session (records and abstracts):** Wang 2007, *JRSS B* 69(2):185–198; Chatterjee and Diaconis 2018, *Ann. Appl. Probab.* 28(2):1099–1135; Hébert and Woodford 2021, *AER* 111(10):3225–3255.

**From the line's checked records:** Caplin, Dean and Leahy 2019; Steiner, Stewart and Matějka 2017; arXiv 2606.29081 (DA4); Banerjee, Dhillon, Ghosh and Merugu 2004 (CCDA2); Tanaka, Kim, Parrilo and Mitter 2017 and Matějka–McKay 2015 (CL2); Lieder, Griffiths and Hsu 2018 (CCM2).

**Prior reading (not re-checked):** Sims 2003; Fulton 2017; Kiefer and Wolfowitz 1956; Laird 1978; Lindsay 1983; Böhning 1986; Fedorov 1972; Wynn 1970; Cover 1984 (IEEE Trans. IT 30); Csiszár and Tusnády 1984; Blahut 1972; Arimoto 1972; Robbins 1956; Koenker and Mizera 2014 (JASA); Tishby and Polani 2011; Ortega and Braun 2013; Genewein et al. 2015; Lai and Gershman 2021; Veach and Guibas 1995; Hesterberg 1995; Danskin 1967; Owen (scrambled nets); Vaswani et al. 2017; Katharopoulos et al. 2020; Peters, Niculae and Martins 2019; Ramsauer et al. 2020; Gu et al. (S4); Gu and Dao (Mamba); Graves et al. 2014; Feldman and Friston 2010.

**Line:** DA4, DA1, DA5, DA6; CL2, CK4, CM2; critic-CCDA1–3, critic-CCL2, critic-CCL3.

---

## Hand-back

- **Core.** Every present read (memory, attention, perception's proposal allocation, the act's view of its timing arcs) is one rational-inattention problem at one shared price set by an innate capacity. It is solved at zero need (the twin, which alone may feed anything carried) and at present need (which feeds only the act).
- **The serious objections against DA4, answered.**
  - Fixed Sobol nodes and a present node make consideration deterministic in the predictive's moments (CCDA3 S1).
  - A vertex-direction solver with a KKT certificate admits items and gives exact zeros (CCDA1 S1).
  - Credit to CL2, CK4 and CM2, with the novelty narrowed to what round CL left open: PRICE-TYPE (a shared price may set nothing that lasts) and valence-blind information stakes (CCDA2 S1).
- **Count.** 2 write rules, 2 kinds of state, no exception added.
