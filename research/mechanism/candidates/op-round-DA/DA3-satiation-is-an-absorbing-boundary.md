# DA3: Satiation is an absorbing boundary. What an open need is worth is a first-exit value over her own body, learned by temporal differences on the lived ticks at which exactly that set of needs is open. The needs form a lattice, and the value splits into Möbius pieces over it. Each piece lives in a labelled block of the join, and the act is tilted by those pieces, each gated by the minimum of its members' deficits. IS-9 becomes a Dirichlet condition: the value is exactly zero wherever a need is closed. The join's tilt Σ μ_k Q_k is the corner where the cached value is zero and the pieces are separable. 2 write rules, 2 kinds of state.

Designer DA3, round DA (widening; full pace), 2026-12-14. Slot (00-brief.md, DA3 row): *what a need is worth as part of state.* Start from state-dependent behavioural ecology: dynamic state-variable models (Houston and McNamara), reserves, risk-sensitivity and state-dependent value. Learn the value of internal reserves by dynamic programming over her own state, and say how that value shapes her act within IS-9. Name no situation.

**Read (binding).**
- Round DA's 00-brief.md and problem-core-operation.md.
- brief.md: Goal, Long-term goal, Principles.
- problem-internal-state-v2.md, including the IS-9 table.
- constraints.md §§1–3 with the 2026-12-01 annotations.
- report.md: the summary after round CZ, Report 102 and the open-questions list.
- Round CZ: CZ1 (§§0, 0.1, 2.2, 3, 4) and CZ2 (statements, §§0–2.4), plus all three critiques. The critiques' DA slots that touch this field are CCZ2's DA4 and CCZ3's DA5 (both state-dependent behavioural ecology).
- For the act's cost Q_k: CK1 (𝒥_t), CS6 (model-based revaluation) and critic-CCQ3 m3 (reads that are blind at satiation), each found by search.

**Independence.** I read no other round-DA design.

**Primary sources.** Three web searches this session, for bibliographic records only; nothing was downloaded:
- McNamara and Houston (1986), *Am. Nat.* 127, 358–378;
- McNamara and Houston (1992), *Bull. Math. Biol.* 54, 355–378;
- Sutton et al. (2011), Horde, AAMAS, 761–768.

Every other work is prior reading (§11).

**No validation.** Five equation checks are in /tmp/claude-0/da3/checks.py, with output in checks.out (§10). Each evaluates an identity or a closed-form solution on fixed numbers. None models her, another party or a situation.

**Words.** "Per path" and "in law" are used as CZ1 and CZ2 use them. "Open" means μ_k > 0. O_t ⊆ K is the set of needs open at tick t.

---

## What this design is, in nine statements

1. **The field's object.** In a dynamic state-variable model, the agent's state is its reserves, and an act is worth what it does to the value of the reserves it leads to. That value is learned by backward induction (Houston and McNamara 1999; Mangel and Clark 1988). The value's gradient is the common currency between needs (McNamara and Houston 1986). Its curvature gives the agent's risk attitude, which therefore depends on its state (McNamara and Houston 1992).
2. **The collision with IS-9, and its resolution.** An unconstrained value is generally not zero where a need is satiated. Full reserves still have value, because they insure against the need reopening. IS-9 forbids every effect of a need whose present deficit is zero. The resolution has one line: **make satiation an absorbing boundary.**
   - A need that is closed now is dead in every forecast.
   - A need that closes inside a forecast stays dead for the rest of that forecast.
   - So the value is a first-exit value with the Dirichlet condition V = 0 on each need's satiated set.
   - **IS-9 is that boundary condition** (Prop. Z), and what it costs is exactly the boundary value that unconstrained DP would put there (Prop. GIVE).
3. **The lattice of alive sets.** The value depends on which needs are alive: V_A(x) for A ⊆ K. It splits into anchored Möbius pieces D_L, L ⊆ A. Each piece vanishes when any of its members is closed. The pieces are the join's labelled-piece form, and the act reads them at the join's gate, by minimum (CZ3's visibility, CCZ2's and CCZ3's repair).
4. **Learning, derived from RK rather than added.** A tick's Bellman site carries the taint O_t, because the act at that tick was tilted by the pieces of O_t. Under RK only blocks whose label contains O_t may take the site. The site's regressor is non-zero only on pieces whose label is contained in O_t. So exactly one piece learns from each tick: **the one whose label equals the open set.** Lower pieces enter its target as read offsets. The lattice is therefore learned top-down as residuals, and need never weights or filters a site (Prop. LAT).
5. **The join's tilt is a corner.** Set the cached value to zero and the pieces of order ≥ 2 to zero, and use the innate cost c_k as the flow cost. Then the act's tilt is exactly the join's Σ_k μ_k Q_k (Prop. ROLL). The join's tilt is one step of policy improvement from the habit, with a horizon. This operation iterates to a first-exit fixed point under her own continuing regulation.
6. **What it adds.**
   - Needs that interact through shared acts: the exchange rate between two needs depends on the whole reserve vector (Prop. SEP).
   - A risk attitude that is learned and changes sign with her state (Prop. R).
   - A need's worth as a carried, learned part of her state.
   - A value with no excess beyond closure (Prop. NX).
7. **What it costs.**
   - Each piece learns only on ticks with exactly its open set. That fragments data across the lattice (§5.2).
   - The cached part revalues slowly when her body's costs or the world change.
   - Its records carry the body corner of labelled records, not the per-path exactness of the join's need-free consequence blocks.
8. **The count.** The pieces are blocks of the existing family (kind 1). The Bellman site is a site type of the tick's generalised-Bayes step (rule 1). The commit edits pieces as it edits any block (rule 2). The act's cost term is **replaced**, not added to. So it stays at 2 write rules and 2 kinds of state, with no new exception. The body corner it carries is the one CZ1's table already lists for labelled records.
9. **Neutral on the switches.** `seek.forecast`, L27, K4b and `attn.feeds` are not decided. §8 says only where the operation leaves room for them.

---

## 1. Starting from the field

### 1.1 What a dynamic state-variable model says

Take the canonical model (Houston and McNamara 1999, ch. 2–4; Mangel and Clark 1988):
- **State.** A reserve vector x ∈ 𝒳.
- **Acts.** u ∈ 𝒰, each with a stochastic consequence for x, x′ ~ P(· | x, u).
- **Value.** A terminal or boundary reward, and backward induction V(x) = opt_u E[r(x, u) + V(x′)].

Four facts carry the theory. Each is a fact about V, not about any situation.

- **(F1) The common currency.** Qualitatively different acts are compared by their effect on V. The local exchange rate between two reserve coordinates is ∂_iV/∂_jV, a function of the whole state (McNamara and Houston 1986). There is no fixed weight per reserve.
- **(F2) Risk sensitivity from state.** Two acts with the same mean consequence differ by ½ tr(∇²V Σ_u) to second order. So an agent is variance-averse where V is convex in the deficit and variance-prone where it is concave. Since V's curvature varies with x, so does the risk attitude (McNamara and Houston 1992; Stephens 1981's energy-budget rule is the step-function corner).
- **(F3) Value beyond the present.** V counts consequences under the agent's own continuing optimal behaviour. That is not the consequence of one act followed by a default.
- **(F4) The insurance value of reserves.** At a reserve level where nothing is lacking now, ∇V is generally not zero, because reserves buffer future shortfalls (McNamara and Houston 1990). Optimal reserve levels are interior.

### 1.2 Where (F4) meets IS-9

IS-9: every effect of a need is exactly zero when its present deficit is zero. (F4) is exactly such an effect: the value gradient along a need that is satiated now. So an unconstrained state-dependent value cannot enter the join.

The question is what to keep. (F1)–(F3) need V, but they do not need V's value on the satiated set. Here is the claim this design is built on:

> **Every effect a need has at zero present deficit in a DP model passes through the value on, or across, that need's satiated set.** Setting that value to zero as a boundary condition, and stopping the forecast there, removes exactly those effects and keeps (F1)–(F3) everywhere a need is open.

In the language of the field, this is a model whose boundary is **satiation** rather than starvation. In standard models V is zero at death, at x ≤ x_c (Mangel and Clark 1988). Here a need's value is zero once the need is met. The boundary is the other end of the reserve axis, and it is absorbing for that need's contribution.

---

## 2. The operation

### 2.1 Objects and shapes

- **K:** the innate needs, a small set (|K| = n_K, one per regulated body coordinate group). This is a structural given of the body.
- **Body.** x^•_𝔅 ∈ ℝ^{n_B}. The deficits are μ_k = 1 − exp(−c_k(x^•_𝔅)·e^{v_k}) ∈ [0, 1), with the join's (GATE). μ_k = 0 exactly on the satiated set S_k = {c_k = 0}, which has interior because c_k is flat-topped (CK1).
- **Open set.** O(x) = {k : μ_k > 0}, with O_t = O(x^•_t).
- **Alive set in a forecast.** A_0 = O_t, and A_{s+1} = A_s ∩ O(x_{s+1}). It can only shrink.
- **Need-free features.** f^∅_t: the join's twin features (p^∅ and φ^♮ summaries). They are need-free per path at 𝔡 = 0 (CU6 G♮).
- **Pieces.** For each label L in the used lattice 𝓛 ⊆ 2^K ∖ {∅}, a block b_L with readout D_L(x) = θ_Lᵀ ψ_L(μ_L, f^∅) ∈ ℝ.
  - ψ_L: ℝ^{|L|} × ℝ^{d_f} → ℝ^{m_L} is a learned feature map with ψ_L(μ_L, ·) = 0 whenever any coordinate of μ_L is 0 (§2.4).
  - The block's state is a moment pair (θ_L, P_L) ∈ ℝ^{m_L} × 𝕊^{m_L}_+, or a bounded-branch family over it (CZ6's form). Either way it is a point of 𝒬⁺.
- **Value of an alive set.** V_A(x) := Σ_{∅≠L⊆A} D_L(x), with V_∅ ≡ 0.

### 2.2 The forward map (one tick)

Everything except the lines marked ← is the join's tick.

  ← flow cost: ℓ_A(x) = Σ_{k∈A} μ_k(x);   (FLOW)
  ← alive forecast, H steps under the habit, bootstrapped:
     Q_A(x, u) = E^{hab}_{x,u}[ Σ_{s=0}^{H∧σ−1} ℓ_{A_s}(x_s) + 1[σ > H]·V_{A_H}(x_H) ],  A_0 = A,  σ = inf{s : A_s = ∅} or the influence hazard's stop;   (Q^V)
  ← pieces of the forecast: Q_A = Σ_{∅≠L⊆A} ΔQ_L,  ΔQ_L := Σ_{S⊆L} (−1)^{|L∖S|} Q_S;   (MÖB)
  ← act: π_act(u | ·) ∝ π_hab(u | ·)·exp(−(1/α)·Σ_{∅≠L⊆O_t} G_L(μ_t)·ΔQ_L(x_t, u)),  G_L(μ) = min_{j∈L} μ_j;   (ACT^V)
  ← Bellman site at tick t (one per tick with O_t ≠ ∅), with A = O_t and A′ = A ∩ O_{t+1}:
     target y_t = ℓ_A(x_t) − [ Σ_{L⊊A} D_L(x_t) − (1 − h_t)·Σ_{L⊆A′, L≠A} D_L(x_{t+1}) ],
     regressor z_t = ψ_A(x_t) − (1 − h_t)·1[A′ = A]·ψ_A(x_{t+1}),
     instrument ψ_A(x_t); taint T(s_t) = A;   (BELL)
  record and step: b_A takes s_t by RK at weight 1; Φ_{b_A} is regularised LSTD (an instrumental estimator) on its record.   (ONE♭)

Notes on each line:
- **(Q^V)** uses the join's forecast kernel: the consequence blocks under the habit, read on p^∅, the same kernel Q_k already uses (CK1's adjoint; CV2's split into her body program's direct part plus the world-mediated part).
  - The expectation over x_s is through that kernel. Absorption is applied inside the rollout.
  - h_t is the join's survival-of-influence hazard, the quantity that already sets H_t. 1 − h_t is the continuation probability.
  - At H = 0, Q_A(x, u) = ℓ_A(x) + E_{x,u}[V_{A_1}(x_1)]: one model step, then the cached value.
- **(MÖB)** is the anchored (cut-point) ANOVA of Q over subsets, anchored at the empty alive set. It is the same Möbius structure as the join's wire and timing pieces (LW^S, LW^Φ). By construction Σ_{L⊆A} ΔQ_L = Q_A (check M1).
- **(ACT^V)** has the join's Gibbs form on the habit. Its temperature α is the join's. Only the cost term changes.
- **(BELL)** is TD(0) for the piece whose label is the open set, with the lower pieces as offsets read from their blocks.
  - Its data are frozen at the tick's time stamp (CCY1 m1 as adopted).
  - The commit's refit cascades in label order when a lower piece changes (CZ1's COMMIT♯), the same cascade as any derived site.

### 2.3 How it is iterated

At every tick, (ACT^V) reads the pieces, the act is taken, and the next tick's (BELL) site writes one block. This is generalised policy iteration:
- **Evaluation:** the block's estimator, on-policy.
- **Improvement:** the Gibbs tilt, damped by the gate.

The fixed point is the value of her own gated policy, not of the soft-optimal one. At G ≡ 1 the fixed point is the KL-regularised optimal value relative to the habit, which is Todorov's (2009) linearly solvable form when acts set next-state laws. Below 1 the improvement is partial, in proportion to how open the least-open member is. Prop. STAB says when this converges.

### 2.4 Why each structural choice

| Choice | Status | Argument |
|---|---|---|
| Absorbing alive set (A_{s+1} = A_s ∩ O) | structural | It is the unique forecast semantics under which a need closed now has no term, no tilt and no worth anywhere in the forecast (Prop. Z). A forecast that let a closed need reopen would carry its worth at zero present deficit, which is (F4) and is forbidden. |
| Flow cost ℓ_k = μ_k (the gate), not c_k | structural | Three reasons. (i) It is bounded in [0, 1), so V_A ≤ \|A\|/h_min is finite with no further constant. (ii) It is exactly 0 on S_k, so the boundary condition and the flow cost agree. (iii) It is concave in c_k (1 − e^{−z}), so V can be concave where deficits saturate, which is what lets risk attitude change sign (Prop. R). The ℓ = c_k version is a row. It recovers the join's Q_k at the corner (Prop. ROLL). |
| Pieces gated by min, not by product | structural | Products of gates fade with label size (0.125 at three needs at μ = ½; CCZ2, CCZ3 on CZ3). Min is exactly 0 when any member is closed and does not fade. |
| ψ_L(μ_L, ·) = 0 when any coordinate of μ_L is 0 | structural | This makes each D_L an anchored piece by construction, so V_A at a state where j ∈ A is closed equals V_{A∖j}: absorption holds in the readout, not just in the forecast. A practical form is ψ_L = (min_{j∈L} μ_j)·ψ̃_L(μ_L, f^∅), with ψ̃_L learned. |
| Features ψ̃_L, f^∅ | learned (by the commit's grammar for features; ψ̃ inside the block's family) | Same status as every block's features in the join. |
| θ_L, P_L | learned (state) | The block's moment pair. |
| Prior on θ_L for \|L\| ≥ 2: mean 0, scale s_{\|L\|} | hyperparameter of learning | Shrinks unlearned interaction pieces toward the separable corner, which is the join's additive tilt (Prop. ROLL). s decays with order, as in hierarchical ANOVA priors. |
| TD noise variance per block | learned | Generalised-Bayes scale of the LSTD loss (§2.5). |
| H, h_t, α | the join's (learned or set as there) | Not new. |
| Instrument ψ_A(x_t) | structural | The plain Bayesian regression of y on z (residual-gradient, GPTD-style) is biased under stochastic transitions (the double-sampling problem). Using ψ_A(x_t) as the instrument gives LSTD (Bradtke and Barto 1996), consistent on-policy. |

### 2.5 How the parameters change with experience

The block b_A's state is a functional of its record (ONE♭). Its map is regularised LSTD:

  θ̂_A = (Λ_A + Σ_{s∈𝓡_A} ψ_A(x_s) z_sᵀ)^{−1} (Λ_A m_A + Σ_{s∈𝓡_A} ψ_A(x_s) y_s),

where Λ_A and m_A are the prior's precision and mean. Its spread is the instrumental-variable sandwich. As a generalised-Bayes posterior, this is the Gibbs posterior under the projected Bellman loss (Bissiri, Holmes and Walker 2016), which is the class the join's blocks already belong to. The estimate is updated incrementally by Sherman–Morrison per site, at cost O(m_A²).

**Credit assignment over time** is the bootstrap: (BELL) carries each tick's flow cost backward through the next tick's read. No eligibility trace is stored. A λ-return would need a trace, a carried vector in the block's state, so it stays a row.

---

## 3. Propositions

### Prop. Z (IS-9 is the Dirichlet condition)

**(a) Per tick.** If μ_{t,j} = 0, every term of (ACT^V) whose label contains j is absent, because j ∉ O_t. Every Q_S that enters a present piece has S ⊆ O_t, and its forecast's alive sets satisfy A_s ⊆ S ∌ j at every step. So j's cost, its tilt and its worth appear nowhere in the act. At O_t = ∅ the act is the habit exactly.

**(b) Per need, per path, at 𝔡 = 0, given the realised body path.** The blocks read at tick t are b_L with L ⊆ O_t. b_L's record consists of sites from ticks with open set exactly L (Prop. LAT), and each site's target reads only blocks with labels ⊆ L. So a closed need j reaches the act only through:
- (i) the present body (Prop. B's corner, CU6), which every present read carries;
- (ii) which body states the L-ticks visited. That is a covariate path, never a target, weight or key computed from j, and it is the body corner CZ1's table lists for labelled records;
- (iii) the join's other routes (world, corners, class 1), unchanged.

**(c) Continuity at closure.** G_L → 0 as min_{j∈L} μ_j → 0, so the tilt goes continuously to its value at closure. The value V_A itself may jump at a boundary of S_j in discrete time, but the act does not.

*Argument.* (a) follows from the alive-set recursion and the support of the sum in (ACT^V). (b) is CZ2's ANY♯ induction on the lattice, with the label-equals-open-set record of LAT in place of CZ2's key. (c) holds because G_L is continuous and the ΔQ_L are bounded (ℓ ≤ 1 and the hazard). ∎

### Prop. LAT (RK forces top-down residual learning)

A Bellman site at a tick with open set A is admissible to block b_L under RK iff A ⊆ L, and it is informative about θ_L iff L ⊆ A. So it writes exactly b_A. The lower pieces enter only as read offsets in its target, which is admissible because their labels lie inside A.

*Argument.*
- **Taint.** The act at t read the pieces ΔQ_L for L ⊆ A, so T(s) = A. RK admits s to b iff T(s) ⊆ R(b).
- **Information.** The TD relation V_A(x_t) = ℓ_A(x_t) + (1 − h)V_{A′}(x_{t+1}) + ε involves the pieces D_L with L ⊆ A only.
- **Lower pieces.** For L ⊊ A, the regressor on θ_L is non-zero, but b_L is closed to s by RK. Its value is therefore read, not written.
- So the only block both open to s and informed by it is b_A. ∎

No clause was added: the "one piece per tick" rule is RK applied to the TD relation. Need does not filter or weight the site. It enters only through which block's label contains the site's taint, which is CZ2's "need is a key or a query" read on the lattice.

### Prop. ROLL (the join's tilt is the corner)

Take ℓ_k := c_k, all D_L ≡ 0 (so V ≡ 0 at the bootstrap), and the gate G_{{k}} = μ_k. Then ΔQ_{{k}} = Q_k (the join's H-step habit forecast of c_k, with absorption, which is inert when c_k = 0 means μ_k = 0), and ΔQ_L = 0 for |L| ≥ 2, because a sum of separate per-need forecasts is additive over subsets. So (ACT^V) reduces to π_hab·exp(−(1/α)Σ_k μ_kQ_k), the join's act.

In the language of approximate DP:
- **The join's act** is one step of KL-regularised policy improvement from the habit, with the habit as the rollout base policy and horizon H (Bertsekas's rollout).
- **This operation** replaces the truncation at H by a learned first-exit value under her own gated policy, and lets the pieces interact. ∎

### Prop. SEP (when needs interact)

Suppose three conditions hold:
- the act space is a product 𝒰 = Π_k 𝒰_k;
- the habit factorises;
- each need's deficit evolves only with its own act factor and its own body coordinates.

Then the soft value is additive, V_A = Σ_{k∈A} V_{{k}}, and every interaction piece D_L with |L| ≥ 2 is zero. Conversely, a non-zero ΔQ_{{i,j}} at some (x, u) witnesses that one of the three conditions fails there: an act serves both needs, the habit couples them, or one need's state moves the other.

*Argument.* Under the three conditions, the log-partition of a product of factorised terms is the sum of logs (check M2: the interaction piece is −0.0 to 14 places). The alive sets evolve independently, so absorption of one need does not change another's policy. For the converse, the Möbius piece of order 2 is the mixed difference, which is zero only under additivity. ∎

**What this gives.** The exchange rate between two needs at state x is (ΔQ_{{i}} + Σ_{L∋i,|L|≥2}ΔQ_L)/(ΔQ_{{j}} + Σ_{L∋j,|L|≥2}ΔQ_L), a function of the whole open state. That is (F1). The join's form has fixed per-need costs scaled by present gates, so its exchange rate is μ_iQ_i/μ_jQ_j, with no term in which one need's level changes the worth of another's relief.

### Prop. R (risk attitude from the value's curvature, and its sign)

Take one need in a diffusion approximation: deficit coordinate d ≥ 0, absorbed at d = 0, drift β(d) under her policy, noise σ², flow cost ℓ(d). The first-exit value satisfies

  ½σ²V″ + βV′ + ℓ = 0,  hence  V″ = (2/σ²)(−βV′ − ℓ)   (check R1).

So between two acts with equal mean consequence, she prefers the higher-variance one exactly where −βV′ < ℓ: where her expected progress toward satiation, valued at V′, is less than the present flow cost.
- **(a) Unbounded deficit, constant drift toward closure (β = −b), increasing ℓ.** Here bV′ − ℓ = kσ²e^{−kd}/(2b + kσ²) > 0 for ℓ = 1 − e^{−kd} (check R3). So V is convex everywhere and she is variance-averse everywhere.
- **(b) Bounded deficit range (the body's physical range, reflecting at D).** At b = σ = 1, k = 3 and D = 4, V″ runs 1.16, 0.66, 0.27, 0.05, −0.03, −0.27, −1.64 at d = 0.01, 0.2, 0.5, 1, 2, 3, 3.9 (check R2). She is averse near closure and prone deep in deficit. The sign change is learned, because β and V′ are the values of her own lived policy against her world.

**What the join can and cannot do.** The join's Q_k = E^{hab}[c_k(b_{t+H}) | u] has risk attitude set by the curvature of the innate c_k at the forecast point. That is innate and fixed per body region (a flat-topped convex c_k is variance-averse everywhere off its top). The state-dependent sign change (F2) is unreachable there without changing the innate cost. Here it follows from what her acts actually achieve. This is a property of the value, not a named behaviour. Which acts end up variance-seeking is learned.

### Prop. NX (no excess value beyond closure)

For every A and every x′ with A ∩ O(x′) = ∅, the bootstrap term is V_∅ = 0. So any consequence that carries her body further into S_k than closure has value exactly 0 for k. The first-exit value cannot reward a satisfier beyond satiation.

This is Principle 6's satiability written as a property of the value, in addition to the gate's. It holds for every cumulant the operation has: the cumulant is her own deficit μ, never any feature of another party's signals. ∎

### Prop. GIVE (what IS-9 costs, exactly)

Let V* be the unconstrained value of the same gated policy family, in which needs may reopen in the forecast and closed needs keep their worth. On each satiated set S_j, V* has a boundary value B_j(x) = V*(x) for x ∈ S_j, which (F4) says is generally positive. This design replaces B_j by 0. By the strong Markov property at the first entry τ_j into S_j:

  V*_A(x) − V_A(x) = E_x[ Σ_{j∈A} 1[τ_j < ∞] (B_j(x_{τ_j}) + reopening terms after τ_j) ],

to first order in the policy change. The policy difference is driven by ∇_u of this term.

So IS-9 costs exactly one thing: **the insurance value of reserves at satiation**, together with every anticipatory act it would buy. What IS-9 removes, the field names precisely, and it is (F4) and nothing else. (F1)–(F3) survive on the open region.

A read B̂_j that writes nothing could report this boundary value (critic-CCQ3 m3's anticipatory read is of this kind). Whether such a read belongs in the join is not decided here. It would be a diagnostic block that no acting reader takes.

### Prop. STAB (when the iteration settles)

- **(a) Evaluation, policy fixed.** On-policy linear TD(0) and LSTD converge to the projected Bellman fixed point (Tsitsiklis and Van Roy 1997). The (1 − h) continuation bounds the contraction factor by 1 − h_min < 1, and ℓ ≤ 1 bounds V ≤ |A|/h_min.
- **(b) Improvement.** The soft-improvement operator relative to the habit is non-expansive in the sup norm. With G ≤ 1 the improvement is damped. A two-timescale condition is sufficient for convergence of the coupled pair: the block's posterior shrinks faster than the act's law moves (Konda and Tsitsiklis 2000). The block's precision grows with its record, so its effective step decays as 1/n_A. The act's law moves only as the pieces' means move, which is the same rate. So the condition holds only up to a constant. The row is: tie α's effective scale to the pieces' posterior spread (a wider spread gives a smaller tilt), which is a read of the block's own state.
- **(c) Failure mode.** If no act of hers can close a need, its value saturates at |A|/h. Every piece then carries that ceiling, and the tilt is flat in u. That is the honest output of DP when no act helps. Nothing is named for it.

---

## 4. Against the join: what each can do that the other cannot

### 4.1 What this operation does that the join cannot

1. **Worth under her own continuing regulation, past the horizon.** The join forecasts under the habit for H steps (Prop. ROLL). This operation values an act by what follows under her own regulation until closure. That is (F3).
2. **Needs that interact** (Prop. SEP). One need's level can change how much another's relief is worth. That is a non-separable common currency, learned as pieces of order ≥ 2.
3. **A state-dependent, learned risk attitude** (Prop. R), with sign changes inside one need's range.
4. **A need's worth as a carried part of her state.** The pieces are blocks with posteriors. From them, reads follow that write nothing:
   - λ_j(x) := V_{O}(x) − V_{O∖j}(x): j's marginal worth given the others open. By Prop. Z(b), λ_j = 0 at μ_j = 0;
   - the TD residual δ_t = ℓ_{O_t}(x_t) + (1 − h_t)V_{O_{t+1}}(x_{t+1}) − V_{O_t}(x_t): whether her reserves did better or worse than her own value expected (Keramati and Gutkin 2014 define reward as drive reduction; this is its prediction error over a first-exit value). Principle 2 allows such reads for readouts, and nothing here sets them as affect.
5. **No excess** as a property of the value (Prop. NX), not only of the gate.

### 4.2 What the join does that this operation cannot

1. **Instant revaluation.** The join's Q_k is computed at readout from consequence blocks, so a change in the innate cost or the world's response revalues the act at once (CS6). This operation revalues at once only within the H-step rollout of (Q^V). The cached tail revalues as fast as new Bellman sites arrive. That is the incentive-learning lag (Balleine and Dickinson 1998). It is the field's model of an agent with cached values, and it is a real loss for distal consequences.
2. **Data from every tick.** The join's consequence blocks are open (need-free) and learn from every tick. Each piece here learns only on ticks with exactly its open set (§5.2).
3. **Per-path exactness.** The join's consequence blocks are need-free per path at 𝔡 = 0. The pieces are labelled records with the body corner (Prop. Z(b)(ii)).
4. **Nothing to settle.** The join's act has no fixed point to reach. This one does (Prop. STAB).

### 4.3 Whether it enters the join without a rule or a kind of state

**Yes, by replacing one term.**
- (ACT^V) replaces the act's cost Σ_k μ_kQ_k[p^∅].
- (Q^V) and (MÖB) are reads.
- The pieces b_L are blocks of the existing family, in 𝒬⁺ (kind 1).
- (BELL) is a site type taken by the tick's generalised-Bayes step under RK (rule 1).
- The commit splits, merges and prunes pieces and their features under its existing grammar (rule 2), priced on each piece's own record (CCY3 m4 as adopted).
- Nothing enters the store beyond the sites' frozen data, which the store already holds for derived sites.

**The count: 2 write rules, 2 kinds of state.**
- No exception is added.
- The body corner is CZ1's labelled-record row.
- The learned parameters added are the pieces' θ_L over the used lattice. A row of the act is replaced, not added.

**Fit with the line's other parts.**
- **CZ2's keys.** The DP state variable *is* the key. A keyed block queried by present deficit is what a state-variable model is. CZ2 stores conditional laws of the world given the key. This operation adds what DP adds: a recursion over keys through time. The two are compatible: (BELL)'s ψ_A takes μ_A as its key coordinate.
- **CZ3's timing.** The influence hazard h_t and the alive-set absorption are the same kind of object as CZ3's normalised counting site. Visibility by minimum is used here for the same reason.
- **CZ4's check.** Every piece has label L and is read only under G_L, so the check passes by construction. Its product graph needs one more node type, the bootstrap read in (BELL), which is labelled like any derived site.
- **On which body.** This design takes the lived body and the actual world, which is where the line now points. The reason from the field: a DP value is a property of a controlled process, so it must be learned against the world that received the acts. A copy life (CZ2's LIFE) gives per-path exactness and data at every tick, but its world never answered the copy's acts. It is therefore right only for the direct part of the transition (her body program, CV2). The copy version is a row (§7).

---

## 5. Expressivity, bias, cost and failure

### 5.1 What it can represent

- **The span.** With rich ψ̃_L and the bounded-branch family on each block, V_A spans the first-exit values of every gated policy whose consequence law the kernel represents. The lattice gives up to 2^{n_K} − 1 pieces. The used lattice 𝓛 is those that occur in her life.
- **Effective dimensionality** is Σ_{L∈𝓛} m_L.
- **What a low-dimensional version cannot do.** A version with only singletons (|L| = 1) cannot have one need's level change another need's priority (Prop. SEP). A version with V ≡ 0 cannot have risk attitudes that change sign (Prop. R).
- **Illustration only, not part of the operation.** Take two needs that one act serves partly and that compete for the act. The priority between them could invert as one approaches closure. Whether it does is learned.

### 5.2 Data at K10's scale (arithmetic only)

Let π_L be the share of ticks with open set exactly L. Piece L's information grows as π_L·T, divided by the serial correlation of TD sites. If n_K = 5 and each need is open independently half the time, every exact pattern has π_L = 1/32. Patterns with many needs open may be far rarer in practice.

**What this means.**
- **Singletons and pairs** that occur often are learnable within days at a few hours per day.
- **High-order pieces** mostly stay at their prior, the separable corner. That is the join's additive form, so the default is safe, not empty.
- **This fragmentation is IS-9 plus RK**, not a design choice. A piece read while only L is open may learn only from L's own lives.

### 5.3 Inductive bias, and why it fits an internal state

The bias is three things:
- **Satiability by boundary condition:** value is zero at closure.
- **Separability as the prior:** interactions must earn their way in.
- **Value under one's own regulation:** not under a default.

All three are statements about a regulated body that the brief's Principles 6 and 10 already make (satiable needs, one core objective). DP derives them from the body's own costs instead of assuming per-need weights.

### 5.4 Cost

- **Per tick:**
  - one LSTD update on one block, O(m_A²);
  - (Q^V) for each candidate act: the join's H-step forecast, plus one bootstrap read per alive-set outcome. The number of outcomes is bounded by 2^{|O_t|}, and in practice by the few absorption events the kernel gives positive mass.
- **Memory:** Σ_L m_L² over the used lattice. With n_K ≤ 8 and m_L ≤ 64 that is well under a megabyte.
- **Training:** pre-training the consequence kernel on recorded data is the join's. The pieces are learned only by living, because they are values of her own policy.

### 5.5 Failure modes

1. **Fragmentation** (§5.2).
2. **Chasing.** The value of a moving policy chases itself (Prop. STAB(b)). Damping by the gate and the spread-tied temperature are the repairs.
3. **Kernel error.** It enters both the join's Q_k and the H-step part here. The cached tail is learned on lived transitions, so it partly corrects kernel error beyond H. That is an advantage.
4. **Covariate body corner** (Prop. Z(b)(ii)). It is a finite-sample effect. The estimand is the same in every history of a closed need.
5. **A need that never closes** saturates its value (Prop. STAB(c)).
6. **Frozen offsets.** A lower piece's later change leaves upper pieces' targets stale until the commit cascades.

---

## 6. Against existing operations

- **Softmax attention.** (ACT^V) is a softmax over acts whose logits are −(1/α)Σ G_LΔQ_L: a query (the open set and its deficits) scored against keys (acts' forecast consequences). The difference is that the scores are solutions of a fixed-point equation over future reads of the same operation, a backward recursion, with an absorbing boundary set by her own state. Attention has no such recursion, and a single softmax read cannot represent a first-exit value unless one is supplied.
- **Linear attention, S4 and Mamba.** These are forward linear recurrences over inputs, with input-dependent selectivity in Mamba's Δ. A first-exit value is a backward functional with state-dependent termination. An SSM trained without a TD objective does not compute it. The alive-set absorption plays the role of a selective "reset", but driven by her own satiation and applied to a future-facing quantity.
- **Fast weights and the delta rule.** TD(0) with linear features is a delta rule whose target contains its own read at the next state (Sutton 1988). The delta rule is the γ = 0 corner. The pieces are delta-rule memories over keys, with bootstrapped targets and a lattice of labels.
- **Memory networks and NTM.** These are addressed storage with learned read and write heads, and no value semantics or boundary condition. Addressing here is by label (= open set) and key (= deficit), fixed by RK and IS-9 rather than learned.
- **Hopfield networks.** V acts like an energy over her body state, but its zero set is a flat region (the satiated sets), not a set of stored point attractors. It is defined by a controlled process, not by stored patterns.
- **Predictive coding and active inference.** Expected free energy scores policies by risk (a KL to prior preferences over outcomes) plus ambiguity. Fixed preferences over interoceptive outcomes act at every state, including satiation. So IS-9 is not exact there unless the preferences are made deficit-gated, and then the policy-horizon enumeration is a finite-horizon version of (Q^V) with no cached tail. Risk sensitivity there comes from the KL form, not from the value's curvature over the agent's own reserves.
- **Homeostatic RL** (Keramati and Gutkin 2014; Yoshida and Man). Reward is drive reduction, and the value is discounted over an infinite horizon. That value keeps insurance terms at satiation (F4) and so breaks IS-9. This operation is its Dirichlet-boundary version, with a lattice over needs.
- **General value functions (Horde; Sutton et al. 2011; White 2017 on transition-based discounting).** Each V_A is a GVF with:
  - cumulant ℓ_A;
  - pseudo-termination at a change of the alive set;
  - bootstrap into the GVF of the smaller set.

  This is the closest prior work, and the form is credited to it. What is new here:
  - the termination is the satiation set of the needs themselves;
  - the GVFs form a Möbius lattice whose pieces are gated by minimum;
  - RK on that lattice forces the top-down residual learning of LAT, so IS-9 holds per need.
- **Options and MAXQ (Sutton, Precup and Singh 1999; Dietterich 2000).** MAXQ splits a value into a subtask's value plus a completion value. The alive-set recursion is that split, with subtasks indexed by the subset of needs still open and termination at their closure. MAXQ's subtasks are designer-given. Here the lattice is given by the innate needs only, and no subtask names a behaviour.
- **UVFA (Schaul et al. 2015).** A value conditioned on a goal vector. Here the "goal" is replaced by the deficit key, and the value is zero on the goal set by construction.
- **KL control (Todorov 2009; Kappen 2005).** (ACT^V) at G ≡ 1 is the KL-regularised optimum relative to the habit. The gate makes it partial and keeps it zero at closure.
- **The field itself** (Houston and McNamara 1999; Mangel and Clark 1988; McFarland and Houston 1981's state-space approach to motivation). Its models are solved offline by backward induction over a designer-given reserve grid and terminal reward. Here the value is learned online by living, over a learned feature map, with satiation and not death as the boundary, and with IS-9 per need.

**What is genuinely new, stated narrowly:** IS-9 as a Dirichlet condition on a lattice of first-exit values, with RK deriving the learning schedule. The parts (GVFs, MAXQ split, KL control, DSV theory) are prior work.

---

## 7. Rows (stated, not chosen)

- **Copy-life sites (CZ2's LIFE).** (BELL) on x^{[A]}. This gives per-path exactness and data at every tick, but it is biased on the world-mediated part of the transition.
- **λ-returns.** These need a carried trace per block.
- **ℓ = c_k.** This recovers the join's cost scale and loses Prop. R(b)'s concavity from the gate.
- **Product gates.** This is the join's older convention, and it fades with order.
- **The anticipatory read B̂_j** (Prop. GIVE). A diagnostic with no acting reader.

---

## 8. Where the operation leaves room for the operator's switches (neutral; nothing decided)

- **`seek.forecast`** (may she choose acts by forecasting his effect?). (Q^V)'s transition kernel and the lived transitions behind (BELL) include the world-mediated part of how her deficits change, which is the same place the join's Q_k already holds it (CV1, CV2). The switch would act there, for example by restricting the kernel and the sites to the direct part. Prop. NX holds under either setting.
- **L27** (valuing her acts by their effect on him). The cumulant here is her own deficit only. L27 would be a change of cumulant, which this operation does not make.
- **K4b and `attn.feeds`.** These concern what may satisfy a need, that is, the body map and the intake, not the value. The value is learned on whatever the body map gives.
- **IS-9's reading of "world" (𝔡).** Prop. Z(b) is stated at 𝔡 = 0. Under the strict cell, the covariate corner is joined by the world corner, as everywhere in the join.

---

## 9. What I did not do

- I named no situation or behaviour in the operation. The one example in §5.1 is labelled as an illustration.
- I ran no simulation, partner, gate or benchmark.
- I decided no switch or recorded reading.
- I added no text for Claude. Claude never sees V, λ or δ (Principle 4).
- I downloaded nothing and wrote only this file.

## 10. Checks (/tmp/claude-0/da3/checks.py; output in checks.out)

- **R1:** the first-exit ODE gives V″ = 2(−βV′ − ℓ)/σ².
- **R2:** the closed form on [0, 4], reflecting at 4, with b = σ = 1 and ℓ = 1 − e^{−3d}: V″ = 1.1639, 0.6576, 0.2659, 0.0548, −0.0337, −0.2705, −1.6374.
- **R3:** on the half-line, bV′ − ℓ = kσ²e^{−kd}/(2b + kσ²) > 0.
- **M1:** the anchored Möbius pieces sum to Q_O.
- **M2:** under a factorised habit with separable values, the soft-Bellman interaction piece is zero to 14 places.

## 11. Sources

**Checked by record this session:**
- McNamara, J. M. and Houston, A. I. (1986), The common currency for behavioral decisions, *American Naturalist* 127, 358–378.
- McNamara, J. M. and Houston, A. I. (1992), Risk-sensitive foraging: a review of the theory, *Bulletin of Mathematical Biology* 54, 355–378.
- Sutton, R. S., Modayil, J., Delp, M., Degris, T., Pilarski, P. M., White, A. and Precup, D. (2011), Horde, AAMAS, 761–768.

**Prior reading, not re-checked this session:**
- Houston, A. I. and McNamara, J. M. (1999), *Models of Adaptive Behaviour*, Cambridge.
- Mangel, M. and Clark, C. W. (1988), *Dynamic Modeling in Behavioral Ecology*, Princeton.
- McNamara, J. M. and Houston, A. I. (1990), The value of fat reserves and the tradeoff between starvation and predation, *Acta Biotheoretica* 38.
- McFarland, D. J. and Houston, A. I. (1981), *Quantitative Ethology: The State Space Approach*.
- Stephens, D. W. (1981), The logic of risk-sensitive foraging preferences, *Animal Behaviour* 29.
- Keramati, M. and Gutkin, B. (2014), *eLife* 3.
- Balleine, B. W. and Dickinson, A. (1998), *Neuropharmacology* 37.
- Todorov, E. (2009), *PNAS* 106.
- Kappen, H. J. (2005), *J. Stat. Mech.*
- Sutton, R. S. (1988), *Machine Learning* 3.
- Bradtke, S. J. and Barto, A. G. (1996), *Machine Learning* 22.
- Tsitsiklis, J. N. and Van Roy, B. (1997), *IEEE TAC* 42.
- Konda, V. R. and Tsitsiklis, J. N. (2000), NeurIPS.
- Sutton, R. S., Precup, D. and Singh, S. (1999), *Artificial Intelligence* 112.
- Dietterich, T. G. (2000), *JAIR* 13.
- Schaul, T. et al. (2015), ICML.
- White, M. (2017), ICML.
- Bissiri, P. G., Holmes, C. C. and Walker, S. G. (2016), *JRSS B* 78.
- Engel, Y., Mannor, S. and Meir, R. (2005), ICML.
- In the record: CZ1, CZ2, the CZ critiques, CK1, CS6, CU6, CV1, CV2, critic-CCQ3.
