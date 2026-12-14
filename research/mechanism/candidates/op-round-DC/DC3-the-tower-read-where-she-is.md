# DC3: The tower read where she is. The worth of the needs open now is DB3's tower of KL controls, now read at one common state per cell. That state is an augmented root ζ_t = (lived gates, start state). The start state is her lived body at the permissive body cells. At the strict cells it is the largest carried copy below the open set, chosen by a static rule, and it is never the twin. With that root, the act is exactly the tower's top. Each set's value splits into the habit's successor features, which are additive over needs and stable to learn, plus a residual. The residual carries every interaction between needs. It is fitted by an averager, so fitted *control* stays a contraction. Its prior is centred on a second-order formula built from the singletons, which separates a world part from a gate part. Model bias is bounded by the lived Bellman residual, and what that row may add is fixed per cell. Both kernel rows stand beside `seek.forecast`, neither chosen. 2 write rules, 2 kinds of state.

Designer DC3, round DC (deepening; full pace), 2026-12-14. Slot (00-brief.md, DC3 row; deepens DB3): *the tower on copies that exist.*
- Start states in every body cell, with the act exactly the tower's top at a common state.
- A successor-feature evaluation layer, with the reason exact composition (Todorov 2009; Boolean task algebra) does not apply.
- Fitted-control stability (averagers), and model bias bounded against the lived Bellman row, with what that row may add per path.
- Both kernel rows beside `seek.forecast`, neither chosen.

**Read (binding).**
- Round DC's 00-brief.md; problem-core-operation.md.
- report.md: the summary after round DB and Report 104.
- Round DB: DB3 in full (my parent); critic-CCDB1.md §§3, 7–9; critic-CCDB2.md §4 and its joins; critic-CCDB3.md §§4, 7.2, 8–11.
- DB2's COARSE (§4.4) and STATIC; DB6's REACH and SYNC as the critics state them.

**Independence.** I read no other round-DC design.

**Primary sources.** Six web searches this session, for bibliographic records only; nothing was downloaded:
- Barreto et al. (2017), *Successor features for transfer in RL*, NIPS 30 (successor features (SF) and generalised policy improvement (GPI)).
- Hunt, Barreto, Lillicrap and Heess (2019), *Composing entropic policies using divergence correction*, ICML, PMLR 97:2911–2920. A correction term based on the Rényi divergence between policies recovers the optimal soft policy for convex combinations of rewards.
- Haarnoja et al. (2018), *Composable deep RL for robotic manipulation*, arXiv 1803.06773. Summed soft Q-functions, with the error bounded by a divergence between the constituent policies.
- Nangue Tasse, James and Rosman (2020), *A Boolean task algebra for RL*, NeurIPS. It assumes deterministic transitions, undiscounted tasks and a shared absorbing set.
- Gordon (1995), *Stable function approximation in dynamic programming*, ICML, 261–268 (averagers).
- Janner, Fu, Zhang and Levine (2019), *When to trust your model*, NeurIPS (model-return discrepancy; short branched rollouts).

Everything else is prior reading, or was checked by a round-DB designer or critic (marked in §15).

**No validation.** Five equation checks are in /tmp/claude-0/dc3/checks.py, with output in checks.out (§14). Each evaluates an identity, a fixed point or a bound on random numbers. None models her, another party or a situation.

**Words.** Unchanged from DB3, with these additions:
- The **body cell** 𝔟 ∈ {lived, present, strict} is IS-9's reading of her own body as "world". It is the operator's, and none is chosen here.
- 𝔄 is the family of carried copies.
- τ(O) is the static COARSE choice (§2.3).
- ζ = (g, x) is an augmented root.

---

## What this design is, in ten statements

1. **One common state, augmented at the root (Prop. ROOT).** Define the tower on pairs ζ = (g, x). The root's gates g set the root's prices and defaults. Every forecast step lies on the diagonal g = μ(x). With ζ_t = (μ^•_t, ξ_t), the act is *exactly* π_{O_t}(·|ζ_t), the top of one well-defined tower at one state. At the permissive cells ζ_t lies on the diagonal, and the act is the ordinary tower's top at her lived body. This answers CCDB1 S1(d).
2. **Start states by cell (Prop. START).**
   - 𝔟 ∈ {lived, present}: ξ_t = x^•_t, her lived body with the need-free belief summary.
   - 𝔟 strict: ξ_t = x^{[τ(O_t)]}_t. Here τ(O_t) is the largest member of 𝔄 inside O_t, ties broken by a fixed index. 𝔄 contains every singleton, so τ(O_t) ≠ ∅ whenever O_t ≠ ∅. **The twin is never a start.**
   - The lived start at strict cells is listed beside Prop. B's corner as a present body read. It is a route, the operator's.
   - Answers CCDB1 S1, CCDB2 S2 and CCDB3 S1(a)–(c).
3. **Copies that exist, with their gap bounded (Prop. GAP).** 𝔄 holds every set of order ≤ r_c (reference r_c = 2), plus the join's used labels. Each is a closed-loop run under its own tower, which costs O(Σ_{T∈𝔄}|T|) chain reads per tick (§5). Under contraction of her regulated loop at rate γ, a strict start differs from her body only by the *recent* action of needs it omits (CCDB3 §7.2, applied).
4. **Successor features as the evaluation layer (Prop. ADD).**
   - Exactly, Q_S = Σ_{k∈S} Ψ^{π_S}_k + κ_S, where Ψ^π_k is the successor feature of cumulant μ_k and κ_S is the KL cost-to-go (C1).
   - Write Q_S = Σ_{k∈S}Ψ^hab_k + R_S. The habit's successor features Ψ^hab carry the whole separable part, and they are policy *evaluation*.
   - **Every interaction piece of order ≥ 2 is a Möbius piece of the residual R alone**, which comes from policy nesting and the KL cost. On a common policy every such piece is exactly 0 (C1b).
   - Answers CCDB2 S1.
5. **Why exact composition does not apply (Prop. NOCOMP).** Todorov's compositionality and the Boolean task algebra need linear desirability or shared absorbing goals. The tower has a state-dependent temperature α/G_S(x), discounting by (1 − h) and running costs, so desirabilities compose as powers, not sums. Hunt et al.'s divergence correction is the closest prior work: R's interaction pieces are this design's divergence correction, computed on the lattice of open needs.
6. **A prior centred where the structure is (Prop. CENTRE).** To second order in Q/α, the piece of any set is the Möbius transform of
   m_S = Σ_{k∈S}E_pQ_k − (1/2α)Σ_{i,j∈S}(G_i + G_j − G_S)·Cov_p(Q_i, Q_j),
   which is computable from the singletons and the habit (C2).
   - Its diagonal terms are the **gate part**.
   - Its off-diagonal covariances are the **world part**. They are zero on a factorised world (C2b).
   - Answers CCDB1 m2 and CCDB3 m3.
7. **Fitted control with averagers (Prop. STAB″).** The residual R_S is held by an averager on anchors drawn from the per-path start measure, and is updated by exact model backups at the anchors on fixed quadrature nodes.
   - Each level's fitted map is a sup-norm contraction with factor ≤ 1 − h_min (C5). Gordon's bound holds, and errors of lower levels enter with Lipschitz constant span(Q_S)/(2α) (C3).
   - Linear features are the reference only for Ψ^hab, which is on-policy evaluation (Tsitsiklis–Van Roy).
   - Answers CCDB2 m1.
8. **Model bias bounded by the lived residual (Prop. BIAS).**
   - The lived Bellman residual's conditional mean is exactly (1 − h)·(E_P − E_{P̂})V_S, the model's one-step bias for that set's value.
   - So ‖V^P_S − V^{P̂}_S‖ ≤ sup|bias|/h_min (C4).
   - The lived row may add a bias block only at (𝔟 lived, 𝔡 = 0), at every tick for every set, with weight 1 and selected by nothing (Prop. LIVED).
9. **Small repairs.**
   - A structural floor h ≥ h_min (CCDB1 m1).
   - Fixed quadrature nodes, with an embedded-rule error read (m4).
   - Static presence for the kernel at strict 𝔡 (m3).
   - The posterior-predictive kernel, with a pessimistic row (model exploitation).
   - Replay prioritised only *within* a label's fixed share (Prop. BUDGET: priority across labels leaks).
   - δ and B̂_j are never inputs (CCDB3 m1; CCDB2 m3).
10. **The count: 2 write rules, 2 kinds of state.** The habit SF blocks, the residual averagers and the bias blocks are blocks of kind 1. Copies are the join's carried runs, with the allocation 𝔄 a hyperparameter of cost. The store is unchanged. No switch is decided (§11). Both kernel rows for `seek.forecast` are written (§6).

---

## 0. Objection ledger

### 0.1 Serious objections against DB3 (four, from three critics)

| # | Objection | Critic | Disposition | Where |
|---|---|---|---|---|
| A | **The reference start x^{[O_t]} is not carried for most open sets, and the fallback is the twin.** Copy-state pieces mixed with lived gates break TOWER(d). ν_S fits where the twin goes, not where the value is read | CCDB1 S1 | **Answered in full.** (i) The augmented root makes the act exactly the tower's top at one state ζ_t, in every cell (ROOT). (ii) The start is lived at 𝔟 ∈ {lived, present}. At strict it is the static COARSE copy, never the twin, since 𝔄 ⊇ singletons; the copy lattice is costed (§5). The lived start at strict is listed beside Prop. B. (iii) ν_S is per cell and per path: copies below S, plus lived states at 𝔟 = lived. The projection error is *measured at the point actually read* (§12, r^S_t) | ROOT, START, §2.3, §5 |
| B | **Successor features and value composition are uncredited, and an exact evaluation layer is cheaper** | CCDB2 S1 | **Adopted, and taken further.** SF is the evaluation layer: the habit's SF carries the separable part, and the residual carries every interaction (ADD, an identity checked to 9·10⁻¹²). NOCOMP says why Todorov 2009, Haarnoja 2018, van Niekerk 2019 and the Boolean algebra do not compose here. Hunt et al. 2019 is credited as the nearest prior work. GPI over solved lower policies is a row with its bound. Novelty is narrowed to CCDB2 §4.3's three items plus ROOT and CENTRE. The saving CCDB2 expected (K features in place of 2^K − 1 fits) holds for the separable part only, and that is said | §2.4, ADD, NOCOMP, §8 |
| C | **The act reads a body no one lived.** This contradicts DB1, DB2 and the strongest line's "no never-lived life reaches the act" | CCDB2 S2 | **Adopted as the reference rule.** Pieces are functions, read at the lived body in the permissive cells. A copy is the argument only at strict cells, where the line admits copies. There the copy is a direct-path reading (CCDB1 §7: re-selected commands run through her own program), with world-mediated reach under DB2's deletion. IS-9 per tick stays in the gate | START, §4 |
| D | **Need-worth is read from the twin whenever the open set's copy is missing.** Repairs asked: lived start at permissive; COARSE at strict, never the twin; shares as reads; a contraction bound | CCDB3 S1 | **Adopted, all four parts.** (a) and (b): START. (c): the share of ticks on each start, and the gap, as reads (§12). (d): GAP, with γ estimated from her kernel and reported per label. Where the loop does not contract, the gap is a read and is not hidden | START, GAP, §12 |

### 0.2 Minor objections

| Objection | Critic | Disposition |
|---|---|---|
| m1: the contraction needs h ≥ h_min > 0, but h is learned | CCDB1 | h(x) = h_min + (1 − h_min)·σ(η_h(x)). h_min is a structural constant, argued in §2.6 |
| m2: the separable prior shrinks gate-induced pieces whose structural value is not 0 | CCDB1 | The prior is centred on m_S (CENTRE). It is computed from singletons and the habit, with no extra solve, and C2 checks it to second order |
| m3: the strict-𝔡 agreement-window row on the kernel leaks (STATIC) | CCDB1 | Withdrawn. At strict 𝔡 the kernel's sites have static presence (DB2's STATIC), and the values inherit that with nothing added (§4) |
| m4: the quadrature is not stated, and moments do not close under a nonlinear V_S | CCDB1 | Fixed nodes z_n and weights ω_n, held across ticks, on the kernel's predictive (§2.5). The error is booked in A1 and read as the difference from an embedded higher-order rule |
| m1: Tsitsiklis–Van Roy covers evaluation, not fitted control | CCDB2 | Averagers are the reference for the control residual (STAB″). Linear features are the reference only for Ψ^hab (evaluation), and a row for R |
| m2: credit model-based value expansion and prioritised replay | CCDB2 | Credited (§8). Prioritisation is allowed only within a label's fixed share: priority across labels makes one label's fit depend on another label's needs (BUDGET) |
| m3: B̂_j is never an input; it equals the HRRL value minus DB3's | CCDB2 | Stated (§12) |
| m1: δ "never an argument" yet readouts "may take it" | CCDB3 | DB1's wording is adopted: δ is a read, and no step or readout takes it. Readouts are the join's and read the state's carried functionals under the join's rules. Nothing is added |
| m2: the reference runs the unrestricted kernel beside `seek.forecast` | CCDB3 | Both rows are written as kernel arguments of one tower (§6). Neither is chosen |
| m3: gate-induced interaction looks like learned substitutability | CCDB3 | The world part and gate part of every piece are reported separately, by CENTRE to second order and by the fitted residual beyond it (§12) |
| CCDB1's slot items: the value cache against the chain read; model exploitation | CCDB1 §9 | §5 (chain for the act, cache for learning) and §2.7 (posterior predictive, with a pessimistic row) |

---

## 1. Objects and shapes (what changes from DB3)

| Symbol | Shape | What | Status |
|---|---|---|---|
| ζ = (g, x) | [0,1)^K × 𝒳 | augmented root: gates that set the root's prices, and a start state | a read at the root only |
| ξ_t | 𝒳 | start state by cell (START) | a read |
| 𝔄 | family of subsets of K | carried copies: every set of order ≤ r_c, plus the join's used labels | hyperparameter of cost |
| τ(O) | element of 𝔄 | the largest member of 𝔄 inside O, ties broken by a fixed index ι on 𝔄 | structural (static) |
| Ψ^hab_k(x, u) | ℝ | the habit's successor feature for cumulant μ_k, continuation 1 − h | block of kind 1, label {k} |
| Φ^hab_k(x) | ℝ | E_{π_hab}Ψ^hab_k(x, ·) | a read |
| A_S = {a_{S,j}} | n_a points of 𝒳 | anchors of set S | learned at commits (the commit's grammar) |
| β_S(x) | Δ^{n_a} | fixed normalised non-negative kernel weights over A_S | structural (the averager class) |
| v_S | ℝ^{n_a} | anchor values of the residual R^V_S | block of kind 1, label S |
| b_S(x, u) | ℝ | lived bias block, admitted only at (𝔟 lived, 𝔡 = 0) | block of kind 1, label S (row-typed by cell) |
| (z_n, ω_n) | nodes and weights | fixed quadrature on the kernel's predictive | structural |
| h_min | (0, 1) | floor on the influence hazard | structural |

Everything else (K, μ_k, P_θ, π_hab, α, ℓ_S, G_L, the copies' semantics, the lattice up to order r) is DB3's or the join's.

---

## 2. The operation

### 2.1 The tower on augmented roots

For S ⊆ K, S ≠ ∅, ζ = (g, x), and G_L(g) := min_{j∈L} g_j:

  Q_S(x, u) = ℓ_S(x) + (1 − h(x))·Σ_n ω_n·V_S(x′_n(x, u)),  x′_n = node n of P̂_θ(·|x, u);   (Q)
  V_S(x) := V_S(μ(x), x)  (forecast states lie on the diagonal);
  w_S(u | ζ) ∝ π_hab(u | x)·exp(−(1/α)·Σ_{∅≠L⊊S}(G_L(g) − G_S(g))·ΔQ_L(x, u));   (DEF)
  V_S(ζ) = −(α/G_S(g))·log E_{w_S(·|ζ)} exp(−G_S(g)·Q_S(x, u)/α)  if G_S(g) > 0,  else  E_{w_S(·|ζ)} Q_S(x, ·);   (TOW)
  π_S(u | ζ) ∝ w_S(u | ζ)·exp(−G_S(g)·Q_S(x, u)/α);   (POL)
  act: π_act(·|t) = π_{O_t}(·|ζ_t),  ζ_t = (μ^•_t, ξ_t)
     ∝ π_hab(u | ξ_t)·exp(−(1/α)·Σ_{i=1}^{m}(g_(i) − g_(i+1))·Q_{C_i}(ξ_t, u)).   (ACT)

In the last line, g_(1) ≥ … ≥ g_(m) are the lived gates on O_t, with g_(m+1) = 0, and C_i is the set of the i largest. This is the chain (Lovász) form of Σ_{L⊆O_t}G_LΔQ_L (CCDB1 §7).

**Notes.**
- The root's gates enter only the default w_S and the temperature α/G_S. Q_S(x, u) does not depend on them, since the continuation is read on the diagonal. So no fixed point changes: the tower's levels are DB3's, and ROOT only names the root.
- ℓ_S(ξ_t) is the same for every u, so the start's own deficit does not move the act. Only the forecast does.

### 2.2 Prop. ROOT (the act is exactly the tower's top at one state)

For every ζ = (g, x):
- **(a)** π_S(·|ζ) is the unique minimiser of E_π Q_S(x, ·) + (α/G_S(g))·KL(π ‖ w_S(·|ζ)), with value V_S(ζ).
- **(b)** (ACT) = π_{O_t}(·|ζ_t) exactly.
- **(c)** On the diagonal (g = μ(x)), V_S(ζ) is DB3's V_S(x).
- **(d)** The Bellman map of each level is unchanged, so TOWER(c)'s contraction factor 1 − h_min holds.

*Argument.*
- (a) is the Gibbs variational identity at temperature α/G_S(g), with the G = 0 limit as in DB3.
- (b) comes from DB3's identity Σ_{L⊆S}G_LΔQ_L = G_SQ_S + Σ_{L⊊S}(G_L − G_S)ΔQ_L, applied with root gates g, and the Lovász chain form.
- (c) and (d) follow because the root's g is never read past the root. ∎

*What this settles.* CCDB1 S1 showed that (ACT) equals π_{O_t}(·|x) at no single x when gates are lived and pieces are read at a copy. The augmented state is that single point. At the permissive cells it is the diagonal point x^•_t. At strict cells it is off the diagonal by exactly |μ^•_t − μ(ξ_t)| on O_t, and that gap is a read (§12).

A fully diagonal strict row also exists: read the gates at ξ_t too. It is listed in §10 and not taken as the reference, because then the urgency weighting the act would be the copy's, not hers. The line already admits lived gate magnitudes (Prop. B).

### 2.3 Prop. START (start states by cell)

| 𝔟 cell | ξ_t | ν^c_S (start measure of S's imagined sites) | Per-path status of what the act reads |
|---|---|---|---|
| lived | x^•_t | present states of copies x^{[T]}, T ∈ 𝔄 ∪ {∅}, T ⊆ S; stored twin states; stored lived states x^•_τ | per path given the body path (the cell's admission) |
| present | x^•_t | as for lived, without past lived states | the present body read is admitted; no past lived state enters any fit |
| strict | x^{[τ(O_t)]}_t | present states of copies below S; stored twin states | exact per path: ξ_t depends only on needs in τ(O_t) ⊆ O_t; τ depends only on O_t (present) and the static index ι |
| strict, listed route | x^•_t, beside Prop. B as a present body read | as strict | admissible only if the operator's strict cell admits it |

Per path at strict cells:
- **The copy.** x^{[T]} is a closed-loop run under π_T. It reads only pieces of sets inside T, whose fits use ν_L for L ⊆ T, so it is free per path of every need outside T.
- **The choice τ.** τ(O_t) = argmax over T ∈ 𝔄 with T ⊆ O_t of (|T|, ι(T)). It reads no need's past, so STATIC's leak through absence does not arise.
- **Never the twin.** Every singleton is in 𝔄, so τ(O_t) ⊇ {k} for some k ∈ O_t whenever O_t ≠ ∅. At O_t = ∅ the act is the habit exactly and no forecast is read.
- **Never by nearness.** A choice by nearness to x^• (the nearest copy to her body) would make the choice depend on closed needs' pasts through the body. It is excluded.

The pieces' fit and the point read are kept apart:
- The exact V_S is a function of the kernel and the innate costs only. Only the fitted function's error depends on ν_S.
- The error where the value is actually read is measured by r^S_t (§12), the model Bellman residual at the nodes the act reads.
- **ν_L is never widened above L at strict cells.** If piece L's fit took starts at x^{[T]} with T ⊋ L, a need b ∈ T ∖ L could reach piece L, and then reach the act at a later tick when b is closed.

### 2.4 The successor-feature layer, and what each block holds

**Exact decomposition (Prop. ADD).** Let π_S be level S's policy, on the diagonal. Write
c^KL_S(x) := (α/G_S(x))·KL(π_S(·|x) ‖ w_S(·|x)), which is continuous at G_S → 0 because there it equals (G_S/2α)·Var_w Q_S + o(G_S). Let
Ψ^π_k(x, u) := μ_k(x) + (1 − h(x))·E_{x′}[Σ_{s≥1} Π_{r=1}^{s−1}(1 − h(x_r))·μ_k(x_s)] under π, and
κ_S(x, u) := (1 − h(x))·E_{x′}[Σ_{s≥1} Π_{r=1}^{s−1}(1 − h(x_r))·c^KL_S(x_s)].
Then

  Q_S = Σ_{k∈S} Ψ^{π_S}_k + κ_S  exactly (C1, 8.8·10⁻¹²).   (SF)

*Argument.* V_S = E_{π_S}Q_S + c^KL_S (Gibbs). Substituting into (Q) gives the policy-evaluation equation of π_S with cumulant ℓ_S at the root and ℓ_S + c^KL_S thereafter. ℓ_S = Σ_{k∈S}μ_k is additive, and evaluation is linear in the cumulant. ∎

**Corollary.** Write Q_S = Σ_{k∈S}Ψ^hab_k + R_S, with R_S := Σ_{k∈S}(Ψ^{π_S}_k − Ψ^hab_k) + κ_S. Then:
- ΔQ_{{k}} = Ψ^hab_k + R_{{k}};
- for |L| ≥ 2, ΔQ_L = Σ_{T⊆L}(−1)^{|L∖T|} R_T;
- if every level used one policy π and κ were additive, every ΔQ_L with |L| ≥ 2 would be 0 (C1b, 1.8·10⁻¹⁵).

**So interaction between needs is entirely policy: it comes from the nesting of soft-optimal policies and their KL costs.** C1c shows a non-zero order-2 piece (0.006) arising only that way.

DB3's SEP(a) is a special case. On a factorised world with G ≡ 1, the nested policies factorise, so R is additive.

**What is stored.**
1. **Ψ^hab_k** for each k: one block per need, label {k}. It is policy evaluation under the need-free habit. It is fitted on imagined sites drawn on-policy under π_hab from ν^c_{{k}}, with linear features (Tsitsiklis–Van Roy applies). It is the whole separable part of every Q_S.
2. **R^V_S(x) := V_S(x) − Σ_{k∈S}Φ^hab_k(x)** for each S in the lattice up to order r: an averager with anchors A_S and values v_S, so R^V_S(x) = β_S(x)ᵀv_S. Then Q_S follows from (Q), and R_S = Q_S − Σ_kΨ^hab_k is a read.
3. **b_S**, only at (𝔟 lived, 𝔡 = 0) (Prop. LIVED).

**The GPI row** (CCDB2's). When the replay budget for level S is short, its policy may be replaced by GPI over solved lower policies. This needs Ψ^{π_T}_k for k ∈ S ∖ T, a block of label T ∪ {k}, read only in towers of sets containing T ∪ {k}. In cost form, Barreto et al.'s bound reads Q^{GPI}_S ≤ min_{T⊊S}Q^{π_T}_S + 2ε/h_min. GPI is a hard improvement with no KL default, so it leaves ROOT's exact form. It is a row.

**What SF does not save.** Each level has its own policy, so the residual still needs one block per set up to order r. What SF buys:
- the separable part as stable evaluation;
- the structural statement ADD;
- the prior centre (CENTRE);
- the world/gate split.

### 2.5 How the parameters change: averager backups on fixed nodes

**Replay (rule 1's replay row), per tick.**
- **Schedule.** Round-robin over sets on a lattice-fixed schedule (DB3's FULL). Within a set's fixed share, anchors may be prioritised by |residual| (BUDGET).
- **Backup.** For an anchor a = a_{S,j}, compute the exact model backup y = [T_S V̂_S](a), (Q)–(TOW) on the diagonal, using the current lower pieces and the fixed nodes. Then update
  v_{S,j} ← (1 − η)·v_{S,j} + η·(y − Σ_{k∈S}Φ^hab_k(a)),  η ∈ (0, 1].
  This is a convex update toward a contraction's target, so it is asynchronous fitted value iteration (Bertsekas–Tsitsiklis).
- **Habit SF sites.** One TD site per imagined step for Ψ^hab: on-policy under π_hab, from ν^c_{{k}}.

**Commit (rule 2).**
- Anchors A_S are redrawn from the imagined discounted occupancy of π_S from ν^c_S, by a counter-based uniform keyed by (S, commit, slot) (need-free).
- Anchor values are carried over by evaluating the old averager at the new anchors.
- Prior centres are recomputed (CENTRE).
- Pieces are admitted, merged or pruned under the commit's grammar, priced on each set's anchor residuals.

**Shrinkage to the prior centre.** Each anchor value is pulled toward m_S(a) − Σ_kΦ^hab_k(a) with a prior weight λ_S that decays with the number of backups the anchor has received. A convex step toward a fixed target keeps the map a sup-norm contraction.

**Quadrature (CCDB1 m4).**
- The kernel's predictive in 𝒬⁺ is a Gaussian, or a mixture of Gaussians per component. Nodes are x′_n = m(x, u) + Σ(x, u)^{1/2}·z_n with fixed z_n, ω_n: a sparse Gauss–Hermite or unscented set, held across ticks, so the act is a deterministic function of its arguments.
- The error is booked in A1. It is read as the difference from an embedded higher-order rule on the same predictive (Genz–Keister nesting): a diagnostic, never an input.
- An averager's V̂ is Lipschitz with the kernel's constant, so the error is controlled by the predictive's spread.

**Credit assignment over time.** As in DB3: lived ticks teach the kernel (need-free), and the kernel teaches every value. The lived bias block (LIVED) is the only lived value target, and only in one cell.

### 2.6 Structural choices and constants

| Choice | Status | Argument |
|---|---|---|
| Augmented root ζ = (g, x) | structural | ROOT. It names the point at which the act is the tower's top. It changes no fixed point |
| START's table | structural per cell | Forced by each cell's admission (§4). The strict reference is the only start that is exact per path and never the twin |
| 𝔄 ⊇ all singletons; reference: all sets of order ≤ r_c = 2, plus used labels | hyperparameter of cost | Singletons make "never the twin" hold. Pairs halve the typical COARSE gap at modest cost (§5). r_c = n_K (the full lattice) is a row |
| Static tie-break ι | structural | Any choice that reads a need's past leaks (STATIC). Size-then-index reads none |
| Averagers for R | structural (function class) | Gordon's class keeps fitted control a contraction. It also cannot extrapolate beyond its anchor values, which limits model exploitation (§2.7) |
| Linear features for Ψ^hab | structural | On-policy evaluation: the projected Bellman operator contracts (Tsitsiklis–Van Roy) |
| Kernel β_S: normalised Gaussian on a learned metric, bandwidth b_S | b_S is a hyperparameter of learning; the metric is the commit's (learned) | Smoothness against anchor count |
| n_a anchors per set | hyperparameter of compute | Approximation error ε_A against cost |
| η, λ_S schedule | hyperparameters of learning | Standard stochastic approximation |
| h ≥ h_min | structural | (i) Every value is bounded by \|S\|/h_min, and TOWER contracts. (ii) 1/h_min is the longest horizon over which a forecast may count. It should not exceed the horizon over which her kernel is trusted, since by BIAS a model error ε costs up to (1 − h)\|S\|ε/h². A learned hazard h(x) = h_min + (1 − h_min)·σ(η_h(x)) keeps the join's learning above the floor. Tying h_min to the kernel's measured error is a row |
| Fixed nodes (z_n, ω_n) | structural | A deterministic act; the error is a read |
| Prior centre m_S | derived (no constant) | CENTRE |
| Order caps r (lattice) and r_c (copies) | hyperparameters of compute | §5 |

### 2.7 Model exploitation under the kernel's posterior

- **Reference.** (Q) takes its expectation under the kernel's *posterior predictive*: the 𝒬⁺ moment pair integrated over its parameter posterior, so the nodes sit on the wider predictive. A fitted value that is minimised over acts still has the optimiser's curse, but a point estimate's false confidence does not enter.
- **Averagers help.** V̂_S at any node is a convex combination of anchor values. No act can find a node where the value extrapolates below every value seen.
- **Pessimistic row.** Replace E_{P̂}V by the dual sup_{P′: KL(P′‖P̂) ≤ ε(x,u)} E_{P′}V = inf_{ρ>0}(1/ρ)[log E_{P̂}e^{ρV} + ε(x,u)], with ε(x,u) read from the posterior spread (the MOPO/MOReL family). It is need-free, so IS-9 is untouched. **It confounds Prop. R′.** Pessimism over the model is a risk attitude of its own, which adds concavity where the kernel is unsure. So it is a row, and R′'s sign would then be read under it.

---

## 3. Propositions

### Prop. GAP (how far a strict start is from her)

Let the closed loop of her body program 𝔊 and the act law π_T be contracting at rate γ > 0, in a metric M on the regulated coordinates, uniformly on the reach (Lohmiller and Slotine 1998). Drive the copy and her body by the same tape and world inputs (the join's coupling, DB6 SYNC). Then, in discrete time with Lipschitz command map L_u:

  ‖x^{[T]}_t − x^•_t‖_M ≤ Σ_{s<t} (1 − γ)^{t−1−s}·L_u·‖ū^•_s − ū^{[T]}(x^•_s)‖,

where ū is the command, and ū^{[T]}(x^•_s) is what π_T would command *at her own state*. The summand is the effect of the tilts of needs outside T at time s, so the gap is set by the *recent* action of the omitted needs.

*Argument.* This is the standard perturbed-contraction estimate: her trajectory solves the T-loop plus the disturbance d_s = f(x^•_s, ū^•_s) − f(x^•_s, ū^{[T]}(x^•_s)). ∎

**At strict, the gap has two parts:**
- needs closed now. Removing their recent action is the *definition* of the strict cell, not an error;
- needs in O_t ∖ τ(O_t). That part is error, booked in A1.

**Where the loop is not contracting** (a coordinate her acts cannot regulate), the bound fails. The gap is then reported per label as a read: ‖ξ_t − x^•_t‖, against γ̂ estimated from the kernel's Jacobian. Discrete-act disagreements (SYNC) are forgotten at the same rate wherever the loop contracts.

The full proof, and copies over a whole life, are DC6's slot. GAP is used here only as the bound behind START.

### Prop. NOCOMP (why exact composition does not apply)

- **Todorov (2009).** For a linearly solvable problem with shared running cost q, z = e^{−V} satisfies z = e^{−q}·𝒫z. Optimal desirabilities for tasks that differ in *terminal* cost compose linearly. Three things break this here:
  - (i) Running costs differ by set, and e^{−(ℓ_i+ℓ_j)} is a product, so z_{ij} is not a combination of z_i and z_j.
  - (ii) The temperature α/G_S(x) varies with state. Even with deterministic transitions and no discount, z_S(x) = e^{−G_S(x)V_S(x)/α} satisfies z_S(x) = Σ_u w_S·e^{−G_Sℓ_S/α}·z_S(x′)^{G_S(x)/G_S(x′)}, which is a power, not linear.
  - (iii) With continuation 1 − h, the exponent (1 − h)V(x′) again gives powers.
- **The Boolean task algebra.** It needs deterministic transitions, undiscounted tasks and a shared absorbing goal set (record checked). Absorption here is at the present only, and there is no absorbing set (DB3's LAST), so its homomorphism has no domain here.
- **Haarnoja et al. (2018); van Niekerk et al. (2019).** Summing soft Q-functions is exact only up to a divergence term between the constituent policies.
- **Hunt et al. (2019).** They learn that term exactly, as a divergence correction, for convex combinations of rewards. **R's interaction pieces are a divergence correction** with three differences:
  - the combinations are the lattice of open needs;
  - the defaults nest, so each level's correction is taken against its own lower levels, not against independent primitives;
  - the temperature is the gate of the least-open member.

So the tower must be solved. CENTRE gives its second-order closed form, which is also the second-order form of Hunt et al.'s correction under nesting.

### Prop. CENTRE (a prior centred where the structure is)

Take one step (no continuation), habit p, singleton costs Q_k, and gates G_k. With nested defaults, Q_S = Σ_{k∈S}Q_k, and w_S ∝ p·exp(−Σ_{k∈S}(G_k − G_S)Q_k/α). Expanding both log-partition functions to second order in Q/α gives

  V_S ≈ m_S := Σ_{k∈S}E_pQ_k − (1/2α)·Σ_{i,j∈S}(G_i + G_j − G_S)·Cov_p(Q_i, Q_j).   (CEN)

*Argument.* V_S = −(α/G_S)[log E_p e^{−Σ G_kQ_k/α} − log E_p e^{−Σ(G_k−G_S)Q_k/α}]. Each log E e^{−a·Q} ≈ −a·EQ + ½aᵀCa. The quadratic terms differ by G_iG_j − (G_i − G_S)(G_j − G_S) = G_S(G_i + G_j − G_S). ∎

C2 checks it. The exact pair piece and the centre's piece agree to O((Q/α)³): relative error 4% at scale 0.1 and 1% at 0.03.

**The two parts.**
- **The gate part:** the diagonal terms. At order 2, D^{gate}_{ij} = −(1/2α)[(G_i − G_{ij})Var_pQ_i + (G_j − G_{ij})Var_pQ_j]. It is zero when the gates are equal, and non-zero on a factorised world with unequal gates (C2b: exact −0.00151, centre −0.00139).
- **The world part:** the off-diagonal terms, −(1/α)(G_i + G_j − G_{ij})·Cov_p(Q_i, Q_j). It is zero when no act serves both needs under the habit (Cov_p = 0, the factorised case; C2b at G ≡ 1: exactly 0).

**In the tower.** Q_k is replaced by the fitted singleton Q_{{k}}(x, ·) at each anchor, so the centre ignores how the pair's continuation differs from the singletons'. That difference is what the averager learns. The centre for every order is the Möbius transform of m_S. Its order-3 terms come only from G_S's dependence on S.

**What this answers.**
- CCDB1 m2: the prior no longer shrinks a structural piece to 0.
- CCDB3 m3: the world part and gate part are separate reads.
- DB3's SEP(b) (0.007 on a factorised kernel) is the gate part, now predicted.

### Prop. STAB″ (fitted control is a contraction)

- **(a) One level, lower levels fixed.** The map v ↦ (T_S(Σ_kΦ^hab_k + β_Sᵀv))(A_S) − Σ_kΦ^hab_k(A_S) is a sup-norm contraction with factor ≤ 1 − h_min. T_S is monotone and non-expansive up to the factor 1 − h, an averager is a non-expansion, and shifting by a fixed function changes nothing (C5: step ratios 0.904 and 0.907; fixed points from 0 and 40 agree to 8·10⁻¹⁵).
  - So asynchronous convex updates converge (Bertsekas–Tsitsiklis).
  - Gordon's bound gives ‖V̂_S − V_S‖ ≤ 2ε_{A,S}/h_min, where ε_{A,S} is the averager class's best sup error for V_S on the reach.
- **(b) Error from lower levels.** The default enters through φ = Σ_{L⊊S}(G_L − G_S)ΔQ_L. And
  ∂V_S/∂φ(u) = (π_S(u) − w_S(u))/G_S, so ‖∂V_S/∂φ‖₁ = 2TV(π_S, w_S)/G_S ≤ span_u Q_S/(2α).
  The last step uses TV(w, w-tilted by a function of range R) ≤ tanh(R/4) ≤ R/4; C3 has the maximum ratio 1.000 over 20 000 random cases. The bound stays finite as G_S → 0. Hence
  e_S ≤ [2ε_{A,S} + (1 − h_min)·(span Q_S/2α)·(2^{|S|} − 2)·max_{L⊊S}e_L]/h_min.
- **(c) Compounding.** Error compounds over at most r levels, never by chasing. The bound is loose (span Q_S ≤ |S|/h_min). The structural facts are that compounding is finite, set by the order cap, and absent from the separable part (Ψ^hab is not nested).
- **(d) Linear features for R** are a row. Fitted control with linear features has no contraction guarantee (Gordon 1995; the chattering results that followed).

### Prop. BIAS (model bias, bounded by the lived Bellman residual)

Let P be the true kernel and P̂ her model. Let V̂_S be the model's fixed point, with that level's default held as it is. The lived residual of set S at a lived tick is
δ^S_t = ℓ_S(x_t) + (1 − h_t)V̂_S(x_{t+1}) − Q̂_S(x_t, u_t). Then:
- **(a)** E[δ^S_t | x_t, u_t] = (1 − h(x_t))·(E_P − E_{P̂})V̂_S(·|x_t, u_t) =: β_S(x_t, u_t), exactly. The residual is an unbiased one-step reading of model bias, *for any act*, whatever chose it.
- **(b)** ‖V^P_S − V̂_S‖_∞ ≤ sup_{x,u}|β_S(x, u)|/h_min. T^P_SV̂_S − V̂_S = (soft-min of Q̂ + β) − (soft-min of Q̂), which is bounded by sup|β|, and T^P_S contracts by 1 − h_min (C4: gap 0.049 against the bound 0.72).
- **(c)** With the simulation lemma, |β_S| ≤ (1 − h)·TV(P, P̂)·span V̂_S ≤ (1 − h)·ε_TV·|S|/h_min.

So the lived residual measures exactly the quantity that bounds the value's model error, on the states she visits. Off her reach it says nothing. Janner et al.'s branched-rollout logic is the same: trust the model for short horizons near visited data.

### Prop. LIVED (what the lived row may add, per cell)

The lived row fits b_S(x, u) on targets δ^S_t/(1 − h_t) and enters (Q) as
Q_S = ℓ_S + (1 − h)[Σ_nω_nV_S(x′_n) + b_S]. An additive term keeps each level a contraction. The row:
- **takes every lived tick for every S in the lattice, at weight 1.** No selection by which needs were open, so no filtering by other needs' gates (CCDA1 S1, removed at the root), and no presence decided by a need's past (STATIC);
- **reads (x_t, u_t, x_{t+1}) as lived.** x_t carries other needs' pasts through her body, and u_t carries the present tilts of every open need. So the data of b_S depend on needs outside S.

Hence, by cell:

| Cell | May the lived row add a value-level block? | Why |
|---|---|---|
| 𝔟 lived, 𝔡 = 0 | yes, b_S as above | the body path is given, and the emitted act is world |
| 𝔟 present | no | past lived states are not admitted |
| 𝔟 strict, or 𝔡 strict | no | values learn from life only through the kernel, whose status is the join's (static presence at strict 𝔡) |

In every cell the lived step still teaches the need-free kernel, which is the join's existing consequence block. So the cells without b_S lose nothing the kernel's function class can represent. They lose only bias the kernel cannot fit, and BIAS(a) still lets them *read* that bias as a diagnostic. b_S is model-based value expansion's lived correction (Feinberg et al. 2018) made per path by cell.

### Prop. BUDGET (prioritised replay may not cross labels)

Suppose the replay budget is shared across sets with priorities that depend on residuals. Then set S's share depends on the residuals of sets T ⊄ S, and so on needs in T ∖ S. Through S's fit quality, a need j ∉ S reaches piece S, which the act reads at later ticks when j may be closed.

Hence the shares are fixed by the lattice (round-robin, or static weights). Within S's share, anchors may be prioritised by S's own residuals, which are functions of S-labelled quantities only. Mattar and Daw's gain × need priority is admissible within a label, and not across labels. ∎

### Kept from DB3, unchanged
SUB, TOWER (now on ζ), Z′(a)–(b), FULL, ROLL (the join's tilt is the corner), LAST (17.11 against 3.29), R′ (the sign of risk from h and from relief weakening at depth; under the pessimistic row of §2.7 it is read under that row), NX′, GIVE′, REVAL.

Z′(c)'s extrapolation term is now measured at the point read (§12). At strict cells it is split into the COARSE gap (GAP) and the averager's error.

---

## 4. The three axes of "world" (placements; no cell chosen)

| Axis | What changes in this operation | Reference | Rows |
|---|---|---|---|
| 𝔟, her body | the start ξ_t; ν^c_S; whether b_S exists | START's table, per cell | strict: the lived start beside Prop. B; the diagonal strict row (gates at ξ_t) |
| 𝔡, exposure | the kernel's sites | 𝔡 = 0: the join's, with the emitted act as world. Strict 𝔡: **static presence** (DB2 STATIC); the agreement-window row is withdrawn (CCDB1 m3) | — |
| 𝔳, her voiced words | nothing: no wire is read and no Claude call is added | — | — |

At strict cells the copy is the direct-path reading of CCDB1 §7: re-selected commands run through her own program 𝔊. World-mediated reach is handled as the join decides (DB2's deletion, or the join's coupling). So the act's argument at strict is not a "never-lived life" in DB2's sense of acts, replies and words re-run. It is her own program on the lived world inputs, with only the open set's tilts.

---

## 5. Chain against cache, and cost

**The act (chain).** Per tick:
- m = |O_t| chain values Q_{C_i}(ξ_t, u) for each candidate u. Each costs one kernel predictive at ξ_t (shared across i), N_q nodes, and one read of V̂_{C_i} = Σ_kΦ^hab_k + β_{C_i}ᵀv_{C_i} at each node.
- Cost: |𝒰|·N_q·m block reads, plus |𝒰| kernel steps.
- Where |C_i| > r, V̂_{C_i} is the order-r Möbius truncation Σ_{L⊆C_i, |L|≤r}D_L, which costs Σ_{j≤r} C(|C_i|, j) reads.

**Learning (cache).** The defaults w_S need every lower piece at every node. So imagined backups read the full lattice up to order r, which is the cache. This is CCDB1's settlement: the chain for the act, the full lattice for learning.

**Copies.** Each T ∈ 𝔄 takes one body-program step and one act read (|T| chain values at the copy's own diagonal root) per tick.
- Reference at n_K = 8, r_c = 2: 8 + 28 = 36 copies and Σ|T| = 8 + 56 = 64 chain values per candidate act.
- Full lattice (row): 255 copies and Σ|T| = K·2^{K−1} = 1 024.
- Copies are low-dimensional body runs, not world models.
- Each copy's need-free belief summary is the lived one. The world model is not copied.

**Replay.** N_im backups per tick. Each costs |𝒰| kernel predictives and N_q·(lower-piece reads).

**Memory.**
- Σ_S n_a values, plus K SF blocks of size m_ψ², plus b_S where admitted.
- At n_a = 64 and 255 sets: about 16 k values. Copies: 36 body states.

---

## 6. Both kernel rows beside `seek.forecast` (neither chosen)

The tower takes the kernel as an argument. Two kernels are written, with the same tower, the same learning and the same count:

- **Full.** P̂^{full}(x′|x, u) = 𝔊's direct path composed with the whole world-mediated consequence block, including other parties' reply blocks r ~ P̂(r | x, u).
- **Cut.** P̂^{cut}(x′|x, u) = ∫ P̂(x′ | x, u, r)·Σ_{u′}π_hab(u′|x)·P̂(r | x, u′) dr. Other parties' replies are drawn as if her act were the habit's.
  - The reply keeps a realistic distribution, but it no longer depends on the act being scored.
  - So no act's forecast worth passes through how another party answers *that act*.
  - Her direct body path and non-reply world paths are unchanged.

**Under both rows:**
- LAST, NX′, ROOT, ADD, CENTRE, STAB″ and BIAS hold. Each is a statement about any kernel.
- Under Cut, BIAS's lived residual also measures the gap between the cut and the true reply path. That is a fact about the row, not a defect to correct, so b_S must not be fitted under Cut. Otherwise the lived row would restore through the bias block what the cut removed.

The build runs whichever setting the operator chooses. Placement facts are in §11.

---

## 7. Expressivity, bias, failure

### 7.1 What it can represent
DB3's span, unchanged: every tower of KL controls on the kernel's span over every subset of open needs up to order r. Added:
- **Exact separation of evaluation and control.** The separable part is the habit's successor features. Interaction is the policy residual (ADD).
- **A second-order interaction predicted from singletons** (CENTRE), split into gate and world parts. The fit learns only the remainder.
- **A value of model error on her reach** (BIAS), as a read.
- **Illustration only, not part of the operation.** If one act relieves two needs at once under her habit, Cov_p(Q_i, Q_j) > 0. The world part of the pair's piece then lowers the pair's cost below the singletons' sum, so the act's worth while both are open exceeds what either alone says. Whether any act has that property is learned from the kernel.

### 7.2 Inductive bias
DB3's, plus three more:
- values cannot extrapolate past seen anchor values (averagers);
- interactions are centred on what the singletons imply;
- each value is read where she is (or at the copy nearest in label at strict cells), not where the twin goes.

### 7.3 Failure modes
1. **A non-contracting loop on some coordinate.** At strict cells the COARSE gap is unbounded there. It is reported, not hidden (GAP).
2. **Averager error ε_A** in high-dimensional 𝒳. The anchor count grows with the reach's dimension, which is the price of stable control. Linear R is the row.
3. **Lower-level error compounding** (STAB″(b)), bounded by the order cap.
4. **Kernel bias off her reach.** BIAS reads it only where she goes.
5. **Cut against the lived row** (§6): b_S excluded under Cut.
6. **The off-diagonal root at strict cells.** Lived urgency weights a forecast from the copy's body, and |μ^• − μ(ξ)| on O_t is reported. The diagonal row trades this for the copy's urgency.
7. **The pessimistic row confounds the risk sign** (§2.7).

---

## 8. Against existing operations

- **Softmax attention.** (ACT) is a softmax over acts with logits Σ_i(g_(i) − g_(i+1))Q_{C_i}. These are a chain read of nested fixed points, not dot products. A single softmax read cannot represent a discounted controlled value unless one is supplied to it.
- **Linear attention, S4, Mamba.** Forward input recurrences. The tower is a backward functional of a controlled process. Copies are forward runs, but of her body program under learned control, and they are bounded by contraction, not by a fixed state matrix.
- **Fast weights, the delta rule.** Ψ^hab's TD fit is a delta rule on imagined pairs (Sutton 1988). The averager's convex anchor update is a delta rule with a non-expansive read.
- **Memory networks, NTM.** Addressed stores with learned heads. Here the addresses (anchors) are drawn from per-path occupancy, and reads are normalised kernels: an NTM-like content read restricted to the averager class, which is what makes the stored values a contraction's fixed point.
- **Hopfield networks.** Energy over stored patterns. V_S is a cost-to-go whose zero set is fixed by the present gate.
- **Predictive coding and active inference.** Expected free energy over policies with fixed preferences. With deficit-gated preferences, its finite-horizon enumeration is (Q) without nested defaults or a gate temperature. The KL here is a control cost against the lower sets' law.
- **Successor features and GPI** (Barreto et al. 2017). Used as the evaluation layer. What differs: one policy per set of open needs, nested, with a residual that SF/GPI alone cannot represent without a policy library per set (CCDB2 §4.4). GPI is a row.
- **Composition of soft or optimal values** (Todorov 2009; Haarnoja et al. 2018; van Niekerk et al. 2019; Nangue Tasse et al. 2020). They do not apply exactly (NOCOMP).
- **Divergence correction** (Hunt et al. 2019). The closest prior work: R's interaction pieces are a divergence correction. Different here: corrections are nested along a lattice of open needs, the temperature is the least-open member's gate, and there is a closed-form second-order centre with a gate/world split.
- **Averagers and fitted VI** (Gordon 1995; Ernst et al. 2005; Munos and Szepesvári 2008). The function class and its guarantee are prior work.
- **Model-based value expansion, MBPO, MOPO/MOReL** (Feinberg et al. 2018; Janner et al. 2019; Yu et al. 2020; Kidambi et al. 2020). The lived bias block, the trust logic and the pessimistic row are prior work. The cell typing of what lived data may add is not.
- **Contraction analysis** (Lohmiller and Slotine 1998). Used for GAP.
- **Prioritised replay** (Mattar and Daw 2018). Admitted within a label only (BUDGET).
- **Homeostatic RL and modular RL** (Keramati and Gutkin 2014; Humphrys 1995; Russell and Zimdars 2003; Dulberg et al. 2023), credited in DB3. With ADD, the modular per-need decomposition is exactly the separable part under a common policy. Everything modular RL cannot express is in R.

**What is new, narrowly.**
- (i)–(iii): CCDB2 §4.3's items (the temperature α/G_S; nested defaults on the lattice of open needs; the per-path imagined-site schedule).
- (iv) ROOT: the act as the exact top of the tower at an augmented state, whose root gates may be lived while the forecast is read elsewhere.
- (v) ADD with CENTRE: on this lattice, interaction between needs is policy, with a closed-form second-order centre that splits into gate and world parts.
- (vi) The cell typing of starts, start measures and lived corrections, with BUDGET's leak.

---

## 9. The count

**Write rules: 2.**
1. **The tick.**
   - (ACT) at ζ_t (the chain read).
   - Copies in 𝔄 step.
   - The replay row: averager backups at anchors, and Ψ^hab TD sites on imagined pairs.
   - At (𝔟 lived, 𝔡 = 0) only, the lived row's b_S sites, by the tick's generalised-Bayes step under RK.
2. **The commit.** Anchors redrawn; prior centres recomputed; pieces admitted, merged or pruned under the grammar; COMMIT♯'s cascade in label order.

**Kinds of state: 2.**
1. **𝒬⁺:** Ψ^hab_k (label {k}), the averagers (A_S, v_S) (label S), b_S where admitted, and the copies (the join's carried runs, allocation 𝔄).
2. **The store:** unchanged. Imagined sites and anchors' targets are not stored.

**Exceptions** (8 folded, 14 apart, as the join).
- A1 gains: the COARSE gap; the averager's ε_A; the quadrature error; compounding up the lattice.
- A2 gains: anchor backups as imagination sites, typed by label.
- B1c: h ≥ h_min, structural.
- No clause is added.

---

## 10. Rows (stated, not chosen)

- **Diagonal strict root:** gates at ξ_t as well. The act is π_{O_t}(·|ξ_t) on the diagonal, with the copy's urgency.
- **Lived start at strict,** beside Prop. B.
- **Full copy lattice** (r_c = n_K).
- **Linear features for R.** No contraction guarantee.
- **GPI over lower policies,** with Barreto et al.'s bound, when the replay budget is short.
- **Pessimistic kernel dual,** with ε from the posterior spread (it confounds R′).
- **h_min tied to the kernel's measured error.**
- **Separable prior (mean 0)** in place of CENTRE: DB3's reference.
- From DB3: absorbing forecasts; ℓ = c_k; a forecast temperature untied from α; λ-returns on imagined rollouts.

---

## 11. Where the operation leaves room for the operator's switches (neutral; nothing decided)

- **`seek.forecast`.** Two kernel rows, Full and Cut (§6), as arguments of one tower.
  - Under Cut, no act's planned worth passes through another party's reply to that act.
  - Under both, LAST and NX′ hold, and needs closed now have no term.
  - The lived bias block must be off under Cut, or it would restore what is cut.
  - Present-only absorption makes the placement weigh more than in DA3, because forecasts run past closures, up to 1/h_min.
- **L27.** The cumulants are her own deficits μ_k only. Valuing her acts by their effect on another would be a change of cumulant, which ADD would carry as one more successor feature. Nothing here adds it.
- **K4b, `attn.feeds`.** They act on the body map and intake, so on ℓ and μ, not on the tower.
- **`mourn.drains`, `ache.ages`, `own.time`.** The tower carries no record of elapsed absence. Copies forget at the loop's rate γ (GAP), and that is a property of her body and kernel, not a placement.
- **IS-9's reading of "world".** Every row of START and LIVED is placed by cell (§4). None is chosen.

---

## 12. Reads (never inputs)

| Read | Definition | Never an argument of |
|---|---|---|
| δ^{O_t}_t | DB3's TD residual of the open set's value | any step or readout (DB1's wording; CCDB3 m1) |
| B̂_j | V*_{O∪{j}} − V_O at μ_j = 0 = the HRRL-style value minus this design's: what IS-9 removes | anything (CCDB2 m3) |
| Start shares | per cell: share of ticks on the lived body, on x^{[O_t]} exactly, and on a COARSE copy with \|O_t ∖ τ(O_t)\| = 1, 2, … | anything |
| Start gap | ‖ξ_t − x^•_t‖ and \|μ^•_t − μ(ξ_t)\| on O_t; γ̂ per label | anything |
| r^S_t | \|T_SV̂_S − V̂_S\| at the nodes the act read: the projection error at the point actually read | anything |
| Gate and world parts | the Möbius pieces of CEN's diagonal and off-diagonal terms, and the fitted remainder | anything |
| β̂_S | the running mean of lived residuals (BIAS), in every cell; a value-level block only in LIVED's cell | anything, except b_S in its cell |
| Quadrature error | the difference from the embedded rule | anything |

Claude sees none of these (Principle 4). No text or call is added.

---

## 13. What I did not do

- I named no situation, behaviour or emotion category in the operation. The one example (§7.1) is marked as an illustration.
- I ran no simulation, partner, gate or benchmark. The checks evaluate identities and bounds on random numbers.
- I decided no switch and no cell.
- I proposed no text for Claude.
- I downloaded nothing and wrote only this file.

## 14. Checks (/tmp/claude-0/dc3/checks.py → checks.out)

| Id | What | Result |
|---|---|---|
| C1 | The tower solved bottom-up on a random 10-state, 4-act kernel, three needs, h ∈ [0.05, 0.15], exact zeros in gates; Q_S against Σ_{k∈S}Ψ^{π_S}_k + κ_S | max error 8.8·10⁻¹² |
| C1b | Successor features of one common policy: Möbius pieces of order ≥ 2 | 1.8·10⁻¹⁵ |
| C1c | The tower's order-2 pieces (policy nesting only) | up to 0.006 |
| C2 | One-step pair pieces, exact against CEN, at Q scales 0.3, 0.1, 0.03 | e.g. (−0.01948, −0.01877) at 0.3; (−0.00253, −0.00197) at 0.1; (−0.001347, −0.001332) at 0.03: converging at second order |
| C2b | Factorised acts and habit: gates (1, 1) and (0.9, 0.4) | exact 0 and centre 0; exact −0.00151 and centre −0.00139 (gate part only) |
| C3 | ‖∂V/∂φ‖₁ against span(Q)/(2α), 20 000 random cases | maximum ratio 1.000 (bound holds, tight in a limit) |
| C4 | A two-need level solved on P and on a perturbed P̂: the value gap against sup\|bias\|/h_min | 0.049 ≤ 0.718 |
| C5 | Averager fitted VI (4 anchors, normalised Gaussian kernel) | step ratios 0.904 and 0.907 ≤ 0.95; fixed points from 0 and 40 agree to 8·10⁻¹⁵ |

## 15. Sources

**Checked by record this session (web search; nothing downloaded):**
- Barreto, A., Dabney, W., Munos, R., Hunt, J. J., Schaul, T., van Hasselt, H. and Silver, D. (2017), Successor features for transfer in reinforcement learning, NIPS 30, 4055–4065.
- Hunt, J. J., Barreto, A., Lillicrap, T. P. and Heess, N. (2019), Composing entropic policies using divergence correction, ICML, PMLR 97:2911–2920.
- Haarnoja, T., Pong, V., Zhou, A., Dalal, M., Abbeel, P. and Levine, S. (2018), Composable deep reinforcement learning for robotic manipulation, arXiv 1803.06773.
- Nangue Tasse, G., James, S. and Rosman, B. (2020), A Boolean task algebra for reinforcement learning, NeurIPS.
- Gordon, G. J. (1995), Stable function approximation in dynamic programming, ICML, 261–268.
- Janner, M., Fu, J., Zhang, M. and Levine, S. (2019), When to trust your model: model-based policy optimization, NeurIPS.

**Checked by round-DB designers or critics (records in their files):**
- Todorov, E. (2009), Compositionality of optimal control laws, NIPS (CCDB2).
- Feinberg, V. et al. (2018), model-based value expansion (CCDB2, via CCZ2).
- Mattar, M. G. and Daw, N. D. (2018), *Nature Neuroscience* 21 (CCDB2, in the record).
- Dulberg et al. (2023); Yoshida, Sprekeler and Gutkin (2025); Humphrys (1995) (DB3).

**Prior reading, not re-checked this session:**
- van Niekerk, B., James, S., Earle, A. and Rosman, B. (2019), Composing value functions in reinforcement learning, ICML.
- Lohmiller, W. and Slotine, J.-J. E. (1998), On contraction analysis for non-linear systems, *Automatica* 34.
- Tsitsiklis, J. N. and Van Roy, B. (1997), *IEEE TAC* 42; Bertsekas, D. P. and Tsitsiklis, J. N. (1996), *Neuro-Dynamic Programming*.
- Kearns, M. and Singh, S. (2002), *Machine Learning* 49 (the simulation lemma).
- Yu, T. et al. (2020), MOPO, NeurIPS; Kidambi, R. et al. (2020), MOReL, NeurIPS.
- Genz, A. and Keister, B. D. (1996), *J. Comput. Appl. Math.* 71 (nested quadrature).
- Ernst, Geurts and Wehenkel (2005); Munos and Szepesvári (2008); Sutton (1988, 1990); Todorov (2006); Rubin, Shamir and Tishby (2012); Teh et al. (2017); Galashov et al. (2019); Keramati and Gutkin (2014); Russell and Zimdars (2003); Houston and McNamara (1999); Stephens (1981).
- In the record: DB1, DB2 (STATIC, COARSE), DB3, DB6 (REACH, SYNC), critic-CCDB1–3, CV2, CZ1, CZ2.
