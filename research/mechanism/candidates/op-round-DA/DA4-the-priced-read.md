# DA4: The priced read. Attention is the solution of a rational-inattention problem: what she reads from her present senses and her memories is chosen to serve her readers at a price per nat of information. The optimal channel is softmax attention with a default, which is the mixture weight that best explains the contexts she expects. The default is recomputed at every read from her need-free predictive and is never stored. Need enters as stakes on need-free items and as a price discount on the memories its label opens, so it shapes what reaches her act now and nothing that lasts. Items worth nothing to any open need fall out of consideration exactly, and they come back at a threshold in need. 2 write rules, 2 kinds of state, nothing added.

Designer DA4, round DA (widening; full pace), 2026-12-14. Slot (00-brief.md, DA4 row): *new: rational inattention (Sims; information-cost channels; Matějka–McKay). Attention as a priced channel. What she attends to, chosen at an information cost. Need may shape attention in the present without shaping what lasts. How attention composes with RK and keys.*

**Read (binding).**
- Round DA's 00-brief.md; problem-core-operation.md.
- brief.md: Goal, Long-term goal, Principles 1–10 and the expressive-structure paragraph.
- problem-internal-state-v2.md (IS-9's carried constraints); constraints.md §§1–3.
- report.md: the summary after round CZ, Report 102 and the open-questions list.
- Round CZ: CZ1 §§0, 0.1, 2.1–2.2, 2.7, 3, 4; CZ2 §§0, 2.4–2.5, 3–6.
- critic-CCZ1.md §§0, 7–9; critic-CCZ2.md §§1, 8–9; critic-CCZ3.md §§1, 14.
- For prior work on this field in the line: CM2 (need chooses the channel) and CN1's sensor, as Report 89 describes them, with CM2 §0 read.

**Independence.** I read no other round-DA design.

**Primary sources.** I ran three web searches this session. I read only the records and abstracts, and downloaded nothing:
- Caplin, Dean and Leahy (2019), *Rev. Econ. Stud.* 86(3), 1061–1094: consideration sets under Shannon cost, and the role of priors in them;
- Steiner, Stewart and Matějka (2017), *Econometrica* 85(2), 521–553: dynamic rational inattention as a dynamic logit biased toward a default;
- a 2026 arXiv paper (2606.29081) that relates the RI logit to transformer attention. I found no source that identifies attention's bias with the RI default computed from a context law, which is what §2 does.

Everything else cited is prior reading (§12).

**No validation.** I ran five equation checks in /tmp/claude-0/da4/checks.py, with output in checks.out (§11). Each one tests an identity or a fixed point on random numbers. None models her, another party or a situation.

**Notation.** Notation is the join's (CZ1 §0; CZ2 §0):
- μ_t: the gates on her actual body, with μ_{t,k} = 0 exactly when deficit k is zero.
- R(b): a block's label; T(s): a datum's taint; 𝔘: the counter-based tape.
- p^∅: the need-free belief.
- G_R(μ) := min_{k∈R} μ_k, the gate of label R, visibility by minimum as in round DA's line; G_∅ := 1.

"Per path" and "in law" are used as in CZ2.

---

## 0. The operation in one paragraph

A **reader** ρ (any place that consumes content: the act's percept, a retrieval from a block, the composition of a context span) faces, for every label R it may read, a set 𝒜_R of **items**:
- stored sites or slots of blocks with label R;
- present feature sites, under R = ∅;
- or a continuous estimate space.

It also faces a **context** ω_t, which is the present need-free features and p^∅'s state. Rather than score items against ω by a fixed kernel, the reader **solves a rational-inattention problem**. It picks, for each label, a channel A^R(a | ω) that maximises its gated stakes minus λ times the mutual information between item and context, under the context law g_t it expects. Matějka and McKay's theorem gives the solution in closed form up to one fixed point:
- the channel is softmax attention with a log-default;
- the default is the maximum-likelihood mixture weight of the expected contexts, with the items' exponentiated stakes as fixed components.

Need enters in exactly two places, both present reads:
- as **stakes** μ_k·s_k on items of the need-free problem (the query);
- as the **gate** G_R(μ) on every label-R problem. That is a **price discount**, an effective price of λ/G_R, together with a gated output.

The default is never carried. It is the fixed point of the present problem over a need-free g_t. Records take every untainted site at weight 1 before any read (RK), so what the read selects is never what is learned.

---

## 1. Objects and the forward map

**Shapes.**
- Items: a ∈ 𝒜_R. Each item has a value v_a ∈ ℝ^{d_v} and a key k_a ∈ ℝ^{d_k}. For labelled blocks, k_a = [z_a, κ_a], with CZ2's stored key κ_a ∈ [0,1]^{|R|}.
- Context: ω ∈ Ω ⊂ ℝ^{d_ω}.
- Context law: g_t, represented by M draws ω^{(1..M)} from p^∅'s one-step predictive formed at t − 1. It is need-free, because p^∅ is (CU6 Prop. G♮).
- 𝓛_ρ: the labels in use by ρ.

**Stakes** (learned maps; §4):

  U^∅_μ(a, ω) = s_0(a, ω) + Σ_k μ_k·s_k(a, ω),   a ∈ 𝒜_∅;   (STK-0)
  U^R_μ(a, ω) = G_R(μ)·s_R(a, ω),   a ∈ 𝒜_R, R ≠ ∅.   (STK-R)

The reference form is the attention form, s(a, ω) = ⟨W_q ω, W_k k_a⟩/√d_k. The continuous corner is s(a, ω) = −(a − ω)ᵀW(a − ω) with W ⪰ 0 (§2.4).

**Price.** There are two forms, dual to each other:
- *price form*: λ = e^ℓ, a learned hyperparameter block;
- *capacity form*: λ_t is the smallest λ with Σ_{R∈𝓛_ρ} I_R(λ) ≤ C, where C is her real-time read budget in nats per tick.

The reference is the capacity form, because the bottleneck is physical (§8).

**The read.** For each R ∈ 𝓛_ρ with G_R(μ_t) > 0, and only those:

  D^R_t = argmax_{P ∈ Δ(𝒜_R)} { (1/M)Σ_m λ·log Σ_a P(a)·exp(U^R_μ(a, ω^{(m)})/λ) },  maximum-entropy optimum on ties;   (DEF)
  A^R_t(a | ω_t) = D^R_t(a)·exp(U^R_μ(a, ω_t)/λ) / Σ_{a′} D^R_t(a′)·exp(U^R_μ(a′, ω_t)/λ);   (LOGIT)
  y_ρ,t = Σ_{R∈𝓛_ρ} G_R(μ_t)·Σ_a A^R_t(a | ω_t)·v_a.   (OUT)

**Carriers.**
- A consumer that keeps no record takes y (the Rao–Blackwellised read).
- A consumer that needs one item takes the Gumbel-max draw a* = argmax_a[log D^R(a) + U^R_μ(a, ω_t)/λ + γ_a], with γ_a = −log(−log 𝔘(seed, id(a), t)) on the shared tape.

This mirrors RT^K(b): a draw for whatever keeps a record, its expectation for a copy.

**Iteration over time.** There is no carried read state. At each tick the only things that move are:
- g_t, which follows p^∅;
- the records, through the tick's RK step;
- μ_t;
- the stake blocks, through their own steps.

The one-line form is: read_t = PR(𝒜_t, ω_t, g_t, μ_t; s, λ). It is a pure function of present arguments, all of which except μ_t are need-free or are labelled blocks.

**Solver.** Blahut–Arimoto, which is EM for mixture weights: P ← P ⊙ (1/M)Σ_m e^{U(·,ω^m)/λ}/Σ_{a′}P(a′)e^{U(a′,ω^m)/λ}. It is warm-started from the μ = 0 default D^R_0, which is need-free. Run to tolerance ε_BA, with ties broken to maximum entropy, the result is a function of (U, g, λ) alone. So the warm start changes speed, never the answer (ε_BA is listed in A1).

---

## 2. What the read is, mathematically

### 2.1 Prop. RI (the read is the optimum of a priced channel)

For fixed U, g and λ, (DEF)–(LOGIT) maximise E_{g×A}[U(a, ω)] − λ·I_{g×A}(a; ω) over all channels A(a | ω).

*Argument.* This is Matějka and McKay (2015), Thm 1 and Cor. 2. Writing I = E_ω D(A(·|ω) ‖ D) with D the action marginal, the inner problem at fixed D is a Gibbs variational problem with solution (LOGIT). Substituting back gives (DEF)'s concave objective in D. ∎

### 2.2 Prop. NPMLE (the default is a mixture weight, and it is sparse)

(DEF) is the log-likelihood of the context draws under the mixture Σ_a D(a)·f_a(ω) with fixed components f_a = e^{U(a,·)/λ}. So D^R is the nonparametric maximum-likelihood mixing weight over the items, and:
- **(a)** Its value and the fitted mixture density at every ω^{(m)} are unique (strict concavity in the density). The maximum-entropy tie-break makes D unique.
- **(b)** The KKT conditions (Caplin–Dean–Leahy 2019) are e_a := (1/M)Σ_m f_a(ω^m)/Σ_{a′}D(a′)f_{a′}(ω^m) ≤ 1, with equality on supp D. Items with e_a < 1 have D(a) = 0, and by (LOGIT) they are read with probability exactly 0 in every context. That is the **consideration set**. Lindsay's (1983) bound limits its size by the number of distinct contexts.
- **(c)** An item is admitted when e_a crosses 1. As a function of μ this is a **threshold**. Below it the item is absent exactly. Above it the item's default grows from 0 continuously.

Check C1 (§11): an item whose stake comes only from s_k has default 0.0000 at μ_k ∈ {0, …, 0.8} and 0.18 at μ_k = 1. Check C2 confirms the KKT values (1, 1, 0.32, 0.67), so items with e < 1 are excluded.

### 2.3 Prop. SPECIAL (the corners)

| Setting | Gives |
|---|---|
| D fixed uniform, λ = √d_k | softmax attention (Vaswani et al. 2017), exactly (C3) |
| λ → 0 | hard attention: argmax of log D + U/λ, which is argmax U on supp D |
| λ → ∞, first order | y ≈ E_D[v] + λ^{-1}Cov_D(U(·,ω), v). With bilinear U this is linear attention with a default mean |
| the Shannon cost replaced by a posterior-separable Bregman cost (Caplin and Dean 2015) at fixed D | per context, the entmax and sparsemax family (Peters, Niculae and Martins 2019) centred at D; a row |
| continuous 𝒜, quadratic stakes, Gaussian g | Sims's (2003) LQ tracking, §2.4 |
| D fixed to the item's empirical frequency, U = Hopfield similarity | modern Hopfield retrieval with a pattern prior (Ramsauer et al. 2020). (DEF) is the minimum of the expected Hopfield energy −λ log Σ D e^{U/λ} over the context law |

### 2.4 The continuous corner (credit CM2 and CN1)

Take g = N(m, Σ) and s(a, ω) = −(a − ω)ᵀW_μ(a − ω), with W_μ = W_0 + Σ_k μ_k W_k and W_k ⪰ 0 learned in label-{k} blocks.

(LOGIT) is then the Gaussian posterior, with post-read covariance Σ̂ such that W^{1/2}Σ̂W^{1/2} = U diag(min(σ_i, λ/2))Uᵀ, where W^{1/2}ΣW^{1/2} = U diag(σ_i)Uᵀ. This is reverse water-filling (Sims 2003; Fulton 2017; Tanaka et al. 2017). The precision the read adds, Σ̂^{-1} − Σ^{-1}, is the join's class-1 precision, now derived rather than set per site:
- directions in which W_0 is zero receive no information at μ = 0;
- they enter when their σ_i(μ) passes the water level λ/2. That is the same threshold as §2.2(c).

Check C4 shows the levels (0, 0.219, 2.941) kept as (0, 0.219, 0.4) at a water level of 0.4. CM2's sensor and CN1's living sensor are this corner. What this design adds is that the same equation, with a discrete 𝒜, is the retrieval and selection read, with a default and consideration sets.

---

## 3. IS-9, exactly

### 3.1 Prop. ZERO (per tick)

At μ_{t,k} = 0, every place k enters the read outputs 0:
- μ_k s_k = 0 in (STK-0);
- every label R ∋ k has G_R = 0, so its problem is not evaluated and its term in (OUT) is 0;
- λ_t in the capacity form, D^R_t and A^R_t are functions of present (μ_{t,−k}, g_t, U) only.

So the read at μ_k = 0 is exactly the read of a self whose need k is satiated. At μ = 0 it is the need-free read, D^∅_0 and A^∅_0 (check C1b: difference 0.0). ∎

### 3.2 Prop. PATH (per need, per path)

Fix W and U. Let μ_{t,j} = 0 with other needs open. The read is the same functional in every history of j, except through:
- **(a)** g_t, through p^∅. This is need-free per path, with her exposure counted as world (cell 𝔡 = 0).
- **(b)** stake blocks s_k and s_R for k, R ∌ j. These are labelled records under RK and KEY, so they are free of j per path given the join's rule for body data in their targets (CZ2's LIFE or the lived-state rule DA1 settles; this design takes whichever holds).
- **(c)** present μ_{−j}, read on her actual body. This is Prop. B's corner (CZ2 NOW), which no operation removes.

**The read adds no route.** The read carries nothing from tick to tick. So a closed need's past cannot reach the act *through attention*. That holds in contrast to:
- NTM read-weight interpolation, w_t = g w^c_t + (1 − g)w_{t−1};
- Mamba's input-dependent Δ;
- carried precision beliefs in active inference;
- Steiner et al.'s history-conditioned default.

Each of these carries yesterday's need-shaped selection into today. ∎

### 3.3 Prop. NOLAST (need shapes attention now, never what lasts)

- **(a)** Every record takes its sites by RK at weight 1, before any read. So no record is a function of A.
- **(b)** The read's output y and the draw a* are data computed under the needs whose stakes or gates entered. So T(y) ⊇ {k : μ_k > 0 and s_k or a label-R ∋ k entered}. Under RT^K(a), only blocks whose label contains that taint could take them. Under CZ2's SUFF they never need to, because the keyed record plus present μ regenerates any read.
- **(c)** The default is recomputed, not stored. The one cached quantity, D^R_0 at μ = 0, is a functional of need-free g and label-R stake blocks. That makes it a statistic of records (ANY♯).

So the only lasting effect of need on attention is what label-k blocks learn about which items matter to need k: the stake map s_k and the label's keyed records. That effect is read only through μ_k. ∎

*Illustration only, not a part.* If one kind of stored content predicts relief of some body variable, s_k for that variable may learn to rank it high. While that deficit is open, such content enters consideration past a threshold and is read sharply. When the deficit closes, it leaves consideration exactly, and the need-free default is what it was.

### 3.4 Prop. MYOPIC (why the dynamic problem separates)

Steiner, Stewart and Matějka (2017) solve dynamic RI as a sequence of logits whose default is the predicted choice given past choices, with stakes augmented by the continuation value of information. Here information read at t does not change any future information set: records and p^∅ take everything by RK, and the read leaves nothing behind. So the continuation value of reading is zero. The dynamic problem separates into per-tick problems whose only dynamic object is the context law g_t.

Inertia of attention therefore exists. It is the need-free inertia of what she expects (g_t follows p^∅), never the needy self's own past reads. Whatever the act does to the world is the act's credit and world exposure, not the read's. ∎

---

## 4. Learning

**What is learned:**
- the stake maps: s_0 and its value and key projections in label-∅ blocks; s_k in label-{k} blocks; s_R in label-R blocks;
- λ (price form), or C as a structural constant (capacity form).

**What is not learned:**
- the attention weights and the default. These are solutions, not parameters. That is the inductive bias: at K10's scale the read adds no free parameter beyond the stakes.
- g. It is p^∅'s predictive, already carried.

**Targets: full information, not bandit.** Storage is pre-attentive, so the value of reading *any* item in *any* tick can be evaluated afterwards from the records, whether or not it was read. Each stake block's target is the reader's proper-score improvement from reading a, typed exactly as the join's C1 types that block's data:
- for s_0, the score of the need-free forecast;
- for s_k, the score of need k's relief forecast, with its body data under the join's rule.

Attention therefore never selects its own training data. The bias of learning only from what was attended, which every hard-attention learner has, is absent here.

**Gradient through the fixed point.** This uses the envelope theorem (Danskin): ∂V/∂U(a, ω^m) = (1/M)A(a | ω^m). The default's own derivative is not needed (check C5: 0.0075396 numerically against 0.0075396 by the formula). Where a block learns by the join's generalised Bayes step instead, the stake block's site is (k_a, ω, target), and its record is a regression record like any other.

**Stability.**
- The read is a 1/λ-Lipschitz softmax of U on a fixed support. A support change happens at a KKT crossing and is continuous in A, since D(a) leaves or enters at 0.
- No loop runs through the read, because nothing it outputs is stored outside labels. So it adds no term to the certificate's common storage function. CZ4's check sees it as reads gated by present μ only.

---

## 5. How it composes with RK and keys

| Join part | With the priced read |
|---|---|
| RK (c = 1 outside labels) | unchanged. RK is what makes the read pre-attentive and gives Prop. NOLAST(a) and MYOPIC |
| CZ2's KEY, inside labels | a label-R problem's items carry k_a = [z_a, κ_a]. Its stakes s_R may use κ_a against present μ_R as a query (READ^q's role). Keys are stored. The read never stores them |
| CZ2's READ^q f_ρ(x^b; μ) | **replaced in form** by (LOGIT)–(OUT): the query becomes the stakes, and the reader's free kernel becomes the optimal channel with a default |
| class-1 precision G_s(μ) on present sites | **replaced** by the continuous corner (§2.4), re-formed each tick from p^∅. **One consequence:** the precision part of class 1 no longer carries past need. Labelled belief copies and marks are left as DA1 settles them |
| CZ2's schedule (what is scored first) | the order of the consideration set and the default |
| CZ2's CAP (retention when capacity binds) | the target p_read(κ) is the read's own default marginal. For label-∅ blocks this is D^∅_0 at μ = 0 (need-free). For label-R blocks it is D^R at μ_R = κ. Items outside every reader's need-free consideration set are candidates for dormancy (CZ6's store), never for loss |
| CZ3's timing and visibility | untouched. G_R uses minimum visibility. The read's draws use the same tape |
| CZ4's check | the read is gated reads on the product graph. (OUT) types y by the gates that entered |
| the wire (K9) | can be *read* as an instance: draft selection is a K-item priced read with capacity log K, and span composition is a capacity-C read over spans. Each Gumbel draw has a **pivotal label**, {j : the draw changes when μ_j and every other subset containing j is zeroed on the same γ}. This is the join's strict label computed per draw, and it is usually smaller than the union of open needs (CCZ3 Z2's repair, realised). It costs one re-solve per subset of open needs. **Nothing on the wire is changed, no call or text is added, and K9's rows stay undecided** |

---

## 6. What it can do that the join cannot, and the reverse

**The read can, and the join as written cannot:**
1. **Exact, need-thresholded consideration.** In the join a need-only item is read through a gate that is non-zero whenever the need is (smooth). Here such an item is absent below a learned threshold and present above it, with the threshold set by the competition among items (§2.2c).
2. **A shared, derived default across contexts.** This is a habit of attention learned from the world she expects, at zero parameters. CZ2's query scores each context alone.
3. **Competition for one budget.** At fixed C, an open need's stakes draw information away from need-free reading, and return it exactly when the need closes. Distraction-like effects may follow from this without being named.
4. **One equation from hard to soft to linear attention and to the water-filling sensor.** Precision and retrieval become one read.
5. **Removal of the precision part of class 1** as a route of a closed need's past (Prop. PATH).
6. **A derived CAP target and per-draw pivotal labels.**

**The join can, and the read cannot:**
1. The read stores, learns content, times and certifies nothing. It is a read inside the tick. Records, the commit, CZ3's timing and CZ4's check are the join's.
2. It cannot give lasting need-shaped attentional habits outside labels. This is by design (IS-9), and is stated as a capability given up. **A related row:** attention-gated encoding by the need-free default D^∅_0 is admissible under IS-9, but it breaks RK's c = 1, so it lives only as CAP's retention.
3. Its default is only as good as g. Under a misspecified p^∅ predictive the consideration set is wrong. Caplin–Dean–Leahy show priors move consideration sets.
4. The Shannon cost is blind to similarity between contexts. Neighbouring contexts are as costly to tell apart as distant ones. The repair is a row with a neighbourhood-based cost (Hébert and Woodford), which gives continuity in Ω.

**Entering the join.** The read enters **without adding a write rule or a kind of state**. It is a read in step 9 of the tick and in the act. Its stake maps replace READ^q's query maps in the same kind (blocks), and its one constant is a hyperparameter block. It **replaces** READ^q's form, class-1 site precision, the schedule and CAP's target.

---

## 7. Against existing operations, in the original

- **Softmax and linear attention (Vaswani et al. 2017; Katharopoulos et al. 2020).**
  - These are corners (§2.3). Attention has no default and no information price, so it never reads an item with probability exactly 0 and cannot express a budget shared across heads.
  - Its bias terms are free parameters, where here the bias is the NPMLE of the expected contexts.
- **Entmax and sparsemax (Peters et al. 2019).** These are sparse per context by a fixed regulariser. Here sparsity is across contexts, set by the context law and the stakes, and it moves with need at a threshold.
- **State-space models (S4; Mamba).** Mamba's selectivity acts at the *write* (Δ_t decides what enters the state). Driven by need, that would make need shape what lasts. The priced read is selectivity at the read only, which is the form IS-9 admits.
- **Fast weights and the delta rule.** These write by the read's error. The read writes nothing.
- **Memory networks and NTM.** These use content addressing with a carried location weight. The carry is the route Prop. PATH forbids. Here the default replaces the carry.
- **Modern Hopfield networks.** These are a corner (§2.3). (DEF) chooses the pattern prior that minimises the expected energy of what she expects.
- **Predictive coding and active inference (Feldman and Friston 2010).** These treat attention as precision optimised for free energy, and treat information as a *bonus* (epistemic value). Here, information read is a *cost*, and its value to the readers comes only through the stakes. Precision is a per-tick solution, not a carried belief.
- **Closest prior work.**
  - Bounded-rational decision-making with a prior action marginal (Ortega and Braun 2013).
  - Policy compression in RL, π(a|s) ∝ P(a)e^{βQ} (Lai and Gershman 2021), and information-to-go (Tishby and Polani 2011).
  - The 2026 arXiv note relating the RI logit to attention.

  **Borrowed:** the logit, the default, the fixed point and the water-filling.
  **New:**
  - the default computed from a need-free context law, with need confined to present stakes and a label-gated price;
  - pre-attentive storage making the dynamic problem separate (MYOPIC) and the read carry nothing;
  - full-information training of stakes;
  - consideration as a need threshold on one family that also contains the precision sensor;
  - typing by labels.

---

## 8. Constants

| Constant | Kind | Argument |
|---|---|---|
| s_0, s_k, s_R (projections) | learned (blocks) | as READ^q's query maps, which they replace |
| W_0, W_k (continuous corner) | learned (label-∅ and label-{k} blocks) | — |
| C, the read budget in nats per tick | structural | Set by the real-time budget of the act's inputs on the M1. A physical bottleneck is a fact of her body, not a behaviour. In the price form, ℓ = log λ is learned instead |
| M (context draws) | hyperparameter of computation | approximation in A1 |
| ε_BA, top-k candidate cut | hyperparameters of computation | A1 |
| Shannon against a Bregman cost | structural choice | Shannon gives softmax and the closed form. Bregman and neighbourhood costs are rows |
| G_R = min | structural, from the line | exact per need; does not fade as labels grow (CCZ2, CCZ3) |

No constant names a situation.

---

## 9. Cost and failure modes

**Cost.** Per reader, label and tick: n_it × |𝒜_R| × M multiply-adds, doubled for the μ = 0 solution. For example, 20 × 256 × 64 ≈ 3.3·10^5. With about 10 readers and a few labels this is about 10^7 per tick, which is small on the M1. Pivotal labels cost 2^{|open|} re-solves on the wire's selections only, and K (her innate body variables) is small.

**Failure modes, weakest first:**
1. **A misspecified g gives a wrong consideration set.** The repair is to read e_a against the realised context as an e-value for re-admission, which is a read and needs no state.
2. **Slow convergence near support changes.** BA is sublinear there. The repair is accelerated BA or a few Newton steps on supp D, with the tolerance error listed in A1.
3. **Under the capacity form, a single strongly open need can starve need-free reading.** This is a property, not a defect, but it is reported as a read (the share of C per label).
4. **The expectation carrier passes more than I(a; ω) nats.** The capacity bound holds for the draw. For y, the cost acts as a regulariser. This is stated, not hidden.

---

## 10. Room for the operator's switches and recorded readings (neutral; none decided)

- **`attn.feeds`** concerns his attention, not hers. The read changes nothing about it.
- **`seek.forecast`.** The read's stakes value *reading*, not acting on him. Whether act stakes may forecast his effect is untouched.
- **`own.time`.** The read runs over memories whether or not he is present. What runs when he is absent is not decided here.
- **K4 and K4b.** Stake targets are typed as each block's data already are. No new target touches H_F beyond what the join's C1 admits.
- **`mourn.drains`.** Leaving consideration is not loss: entries outside consideration stay in records or dormancy. Whether detail drains is not decided here.
- **IS-9's "world" cell.** Prop. PATH(c) is Prop. B's corner as it stands.

No switch is set.

**Ablations derived from the equations (Principle 5).**
- Fixing D uniform (softmax) removes exact consideration and thresholds: need-only items are always read a little.
- λ → ∞ removes need's sharpening: the read becomes the default.
- Carrying the default between ticks (Steiner et al.'s form) predicts that a closed need's past would change present reads. Its absence is what Prop. PATH asserts.

---

## 11. Checks run (/tmp/claude-0/da4/checks.py; equations only)

- **C1.** BA default over 4 items and 6 contexts. A need-only item has D = 0.0000 for μ_k ≤ 0.8 and 0.183 at μ_k = 1.
- **C1b.** The read at μ = 0 equals the need-free read: difference 0.0.
- **C2.** KKT values: e = (1, 1, 0.320, 0.671), with equality on the support.
- **C3.** Softmax is (LOGIT) with a uniform default.
- **C4.** Water-filling: levels (0, 0.219, 2.941) are kept as (0, 0.219, 0.4).
- **C5.** Envelope gradient: finite difference 0.00753962 against the formula's 0.00753962.

---

## 12. Sources

**Checked this session (records only):**
- Caplin, Dean and Leahy 2019, RESTUD 86(3);
- Steiner, Stewart and Matějka 2017, Econometrica 85(2);
- arXiv 2606.29081.

**Prior reading:**
- Sims 2003, J. Monet. Econ. 50:665–690;
- Matějka and McKay 2015, AER 105(1):272–298;
- Caplin and Dean 2015, AER 105(7);
- Hébert and Woodford, neighbourhood-based information costs;
- Fulton 2017;
- Tanaka, Kim, Parrilo and Mitter 2017, IEEE TAC 62;
- Blahut 1972; Arimoto 1972;
- Lindsay 1983, Ann. Statist. 11;
- Ortega and Braun 2013, Proc. R. Soc. A;
- Tishby and Polani 2011;
- Lai and Gershman 2021;
- Peters, Niculae and Martins 2019;
- Ramsauer et al. 2020;
- Vaswani et al. 2017; Katharopoulos et al. 2020;
- Gu et al. (S4); Gu and Dao (Mamba);
- Graves et al. 2014 (NTM);
- Feldman and Friston 2010;
- Danskin 1967.

**Line:** CZ1, CZ2, CM2 and CN1, as cited.

---

## Hand-back

- **Core.** Attention as a rational-inattention read. The channel is softmax with a default that is the NPMLE mixture weight of the contexts she expects. It is recomputed each read from the need-free predictive and never stored.
- **Need.** Need enters only as present stakes on need-free items and as a min-gate price discount on labelled memories. IS-9 holds exactly per tick and per need per path, and the read adds no route.
- **What is new against the join.**
  - Exact consideration sets with need thresholds;
  - one budget shared by reads;
  - one equation spanning hard, soft and linear attention and the water-filling sensor;
  - pre-attentive storage, so the dynamic problem separates;
  - full-information training of stakes;
  - CAP's target derived;
  - per-draw pivotal labels.
- **What it replaces.** READ^q's form, class-1 site precision (its past-need route closes), the schedule and CAP's target.
- **What it cannot do.** Store, time, certify, or hold need-shaped habits outside labels. The Shannon cost is also blind to similarity between contexts.
- **Count.** 2 write rules, 2 kinds of state; nothing added.
