# DB3: The worth of an open need, solved on her own model. What the needs open now are worth is the value of going on acting by her own act law, tilted only by those needs, computed by backward induction on her own need-free model of how her body and the world answer her acts. Absorption happens at the present only: a need closed now is absent from the whole forecast, while a need open now counts every time the forecast finds it open, including after it closes and reopens, so she can prefer a satiation that lasts. The values over the lattice of open sets form a tower of KL controls: each set's problem is a contraction whose default is the act law of the sets below it, and whose price of deviating grows as the set's least-open member closes. The act at the present is the top of the tower at her present state, so the act and the forecast are one law. Every piece is fitted on imagined Bellman sites drawn in replay from her own model, at every replay step, from start states of lives free of every need outside the piece, so no piece starves and no piece's data are chosen by other needs' gates. The join's tilt Σ μ_kQ_k is the corner. 2 write rules, 2 kinds of state.

Designer DB3, round DB (deepening; full pace), 2026-12-14. Slot (00-brief.md, DB3 row; deepens DA3): *need's worth learned per path. DA3 with absorption at the present only, so she can prefer a satiation that lasts. Value learned by planning on her own model, so single-need pieces do not starve. No filtering by other needs' gates. Credit Houston–McNamara and homeostatic RL.*

**Read (binding).**
- Round DB's 00-brief.md; problem-core-operation.md.
- brief.md: Goal, Long-term goal, Principles 1–10.
- problem-internal-state-v2.md (the decision and the constraints carried from IS-9); constraints.md §§1–3 with the 2026-12-01 annotations (IS-9; K13).
- report.md: the summary after round DA, Report 103, the DB plan and the open-questions list, with the three axes of IS-9's reading of "world" (𝔡 exposure, 𝔳 voiced words, 𝔟 her own body).
- Round DA: DA3 in full (my parent); DA1 §§0–0.1 and §4 (the join's one-line forms and its count); DA6's statements, §2 and §3.1 (copies, Props ONE and SPLIT); critic-CCDA1.md, critic-CCDA2.md and critic-CCDA3.md (their summaries, their DA3 sections, their joins and their DB slots).
- For the body: CV2's statements and P6 (her body a program; direct and world-mediated paths kept apart).

**Independence.** I read no other round-DB design.

**Primary sources.** Three web searches this session, for bibliographic records only; nothing was downloaded:
- Dulberg, Dubey, Berwian and Cohen (2023), "Having multiple selves helps learning agents explore and adapt in complex changing worlds", *PNAS* 120(28), e2221180120. Record and abstract: modular homeostatic RL, one subagent per need, outperforms a monolithic agent; one subagent's acts explore for the others.
- Yoshida, Sprekeler and Gutkin (2025), "Linking homeostasis to reinforcement learning: internal state control of motivated behavior", arXiv 2507.04998 (a review of homeostatically regulated RL, HRRL); and Yoshida and Man (2024), "Empathic coupling of homeostatic states for intrinsic prosociality", arXiv 2412.12103; and Yoshida, Daikoku, Nagai and Kuniyoshi (2024), *Neural Networks* 177 (integrated behaviour by direct optimisation for homeostasis). Records only.
- Humphrys (1995), "W-learning: competition among selfish Q-learners", Cambridge Computer Laboratory TR-362. Record: one Q-learner per goal, a state is won by the learner that would suffer most if it lost.

Everything else is prior reading, or was checked by the round-DA designer or critics (marked so in §13).

**No validation.** Six equation checks are in /tmp/claude-0/db3/checks.py, with output in checks.out (§12). Each evaluates a closed form, a fixed point or an ODE on fixed or random numbers. None models her, another party or a situation.

**Words.**
- "Open" means μ_k > 0. O_t ⊆ K is the set of needs open at tick t.
- "Per path" is CY2's sense: hold the world record W (exposure as world, 𝔡 = 0) and the tape uniforms U fixed, rewrite a need's whole past, and the quantity does not change.
- "The copy" x^{[S]} is CZ2's and DA6's run of her body under the act law tilted only by the needs in S, on the shared tape and world inputs. x^♮ = x^{[∅]} is the twin (CV2). x^• is her lived body.
- "Her own model" is the kernel P_θ: her body program 𝔊 (the direct path, known exactly, CV2) composed with the join's learned world-mediated consequence block (CV2's L6, label ∅, class 2). Nothing is added to it here.

---

## What this design is, in nine statements

1. **Absorption at the present only** (CCDA3 S1 adopted). The alive set of a forecast made at t is A = O_t, fixed for the forecast. Needs closed at t never count anywhere in it. Needs open at t count at every forecast step at their forecast deficit, which is zero while they are satiated and positive again if they reopen. So a satiation that lasts is worth more than one that is lost at once (17.1 against 3.3 in CCDA3's X1; C1 here).
2. **The forecast policy is her act law, held to the open set** (Prop. SUB). At a forecast state x, she is assumed to act by the same law she acts by now, but tilted only by the members of A that are open at x. IS-9 forces this: a forecast that let a need closed now tilt the forecast policy would carry that need's effect at zero present deficit. This is the stated subset-policy semantics CCDA1 m2 asked for, and it is DA6's copy life x^{[A]} and DA2's version A, computed on the model.
3. **A tower of KL controls over the lattice** (Prop. TOWER). Write the gated tilt as G_S·Q_S plus lower terms. Then each set's value is the optimal value of a KL-control problem whose default is the act law of the sets below it, and whose price of deviating from that default is α/G_S(x). Each problem is a contraction with factor 1 − h_min, solved bottom-up. There is no chasing and no two-timescale condition (DA3's Prop. STAB(b) falls).
4. **The act is the top of the tower at the present.** π_act(·|x_t) = π_{O_t}(·|x_t). Its cost Σ_{L⊆O_t} G_L ΔQ_L equals E_U[Q_{O_t ∩ L_U}] over a comonotone random alive set (CCDA1's identity, checked in C3), so the act's cost is a mixture of honest forecasts.
5. **Learning by backward induction on her own model** (CCDA2 S1 adopted). Every piece is fitted on *imagined* Bellman sites, drawn in replay from the kernel under her own forecast policy. Targets are computed from the model and from her innate costs, never from a lived reply. So every piece learns at every replay step from every tick's data through the kernel. Revaluation is as fast as the kernel and the replay budget, not as fast as lived visits.
6. **No filtering by other needs' gates** (CCDA1 S1 answered at the root). A piece's data are imagined sites whose start states are drawn from lives free of every need outside the piece (the twin, and the piece's own copy where the join carries it), on a schedule fixed by the lattice, not by which needs were open. Which needs happened to be open at a lived tick decides nothing a piece learns.
7. **Per path in every cell of the "world" reading, with one row.** The value is a function of the kernel, the innate costs, the lower pieces and the start measure. The reference reads it from the copy x^{[O_t]}, with the gate on the lived body (DA6's ONE). The lived start is SPLIT's row under the permissive 𝔟 cell. No cell is chosen (§4).
8. **What stays from DA3.** The lattice of alive sets, the anchored Möbius pieces with a separable prior, min gates, the corner (ROLL), interaction between needs (SEP), a risk attitude that can change sign (R, with its cause now stated), and an exact statement of what IS-9 costs (GIVE, restated at present closure). What goes: absorption inside the forecast, the zero forced into the value's features, lived Bellman sites as the reference (now a correction row), the habit-only H-step forecast, and the used lattice selected by lived open sets.
9. **The count: 2 write rules, 2 kinds of state.** Pieces are blocks (kind 1). Imagined Bellman sites are A2 sites taken in the tick's replay row (rule 1). Refits at commits are rule 2. The act's cost term is replaced, not added to. Nothing enters the store. The switches (`seek.forecast`, L27, K4b, `attn.feeds`) are not decided (§10).

---

## 0. Objection ledger

### 0.1 Serious objections against DA3 (three, one per critic)

| Objection | Critic | Disposition | Where |
|---|---|---|---|
| **S1. Absorption inside the forecast is stricter than IS-9.** She cannot prefer a lasting satiation (1.0 and 1.0 against 17.1 and 3.3), and Prop. GIVE overstates the price | CCDA3 | **Adopted.** Alive set A = O_t fixed for the forecast; open members count whenever open in it, reopening included. The exact zero sits in the act's gate (which already has it), not in the value's features. GIVE restated as the value read at present closure only | §2.2, Props LAST, GIVE′ |
| **S1. Lived TD fragments the data (a singleton's open set on 0.13% of ticks at p = 0.8) and drops the field's own method, backward induction on a model** | CCDA2 | **Adopted as the reference.** Every piece is solved by fitted value iteration on the need-free kernel, on imagined sites in replay and at commits. Each piece gets data at every replay step. DA3's §5.2 claim that fragmentation is "IS-9 plus RK, not a design choice" is withdrawn: it held only for model-free learning on lived sites. Lived Bellman sites survive as a correction row | §2.4, Prop. FULL |
| **S1. Prop. LAT's "need never filters a site" is false: the taint O_t makes a piece's sample the ticks at which every outside need was closed, so whether a tick enters b_L depends on outside gates; Z(b) is per path only given the body path, at 𝔟 = lived** | CCDA1 | **Answered at the root, not booked.** No piece takes lived sites in the reference. Imagined sites for piece S start from the twin and from x^{[S]}, are drawn for every S on a fixed schedule, and read only the need-free kernel, the innate costs and pieces of subsets of S. Inclusion is by the label, never by μ_{¬S}. Prop. Z is split as CCDA1 asked: the gate gives IS-9 per tick; per path comes from the records being imagined in lives free of outside needs | Props Z′, FULL |

### 0.2 Minor objections

| Objection | Critic | Disposition |
|---|---|---|
| m1 anchored pieces read where they were not fitted (fitted on O(x) = L, read at O_t ⊋ L) | CCDA1 | The pieces are now fitted on the discounted occupancy of the forecast from their start measure, which covers states where other needs are open, and their features include a need-free body summary. The remaining gap is a read at x^{[O_t]} of a piece fitted on x^{[S]} and twin states. It is booked in A1 with SPLIT's bound, L·‖x^{[O_t]} − x^{[S]}‖ on the reach 𝒦_{O_t∖S} (§3, Prop. Z′(c)) |
| m2 "under her own continuing regulation" overstated: the value is that of a stitched subset policy | CCDA1 | Stated as the semantics, and shown forced by IS-9 (Prop. SUB). One law now serves both forecast and act (TOWER), which also answers CCDA3 m2 |
| m3 R2's sign change comes from the reflecting wall, not from anything learned | CCDA1 | Checked and stated (Prop. R′, C4, C5). On an unbounded range with constant drift, the sign change under present-only absorption comes from the influence hazard h (a deep-deficit concavity of order h) and is amplified several-fold when her control weakens deep in deficit, a feature of the learned kernel. At h → 0 with constant drift, V is convex everywhere (DA3's R3) |
| m4 GIVE says "exactly" and "to first order" | CCDA1 | GIVE′ states the value gap exactly and the policy effect to first order, separately. The convergence caveat of STAB(b) is gone (TOWER) |
| m1 credit stochastic shortest path, Todorov's first-exit LMDP, the controlled-diffusion Dirichlet problem | CCDA2 | Credited (§7). The first-exit form is now a row; present-only absorption is a discounted problem with a fixed cost support, which these works also cover |
| m2 credit Stephens and the field's dynamic risk sensitivity as Prop. R's content | CCDA2 | Credited; what is added is that the sign is computed on her own learned kernel |
| m3 credit cut-HDMR for the anchored pieces and Q-decomposition for SEP | CCDA2 | Credited (§7) |
| m4 say in the field's terms what is given up; anticipation still exists | CCDA2 | Done (Prop. GIVE′). Present-only absorption gives part of (F4) back: while a need is open, she values reserves that carry past its boundary. What IS-9 still removes is the worth of reserves read while the need is closed now |
| m1 fragmentation; lengthen H in the model-based part | CCDA3 | Superseded: the whole tail is model-based (FULL) |
| m2 one forecast, two policies (habit for H steps, then the gated policy) | CCDA3 | Fixed: the forecast policy is the act law held to the open set at every step (SUB, TOWER) |
| m3 the body corner is DA1's lived key; use SPLIT's columns | CCDA3 | Adopted: the reference start is the copy x^{[O_t]} and the gap Δ^{¬O_t} enters only as SPLIT's row under the permissive 𝔟 cell (§4) |

---

## 1. From the field

### 1.1 What the two literatures each give

**State-dependent behavioural ecology** (Houston and McNamara 1999; Mangel and Clark 1988; McFarland and Houston 1981). The agent's state is its reserves, and an act is worth what it does to the value of the reserves it leads to, computed by backward induction over a model of the state dynamics. Four facts carry the theory: the value's gradient is the common currency between needs (F1; McNamara and Houston 1986); its curvature sets a risk attitude that depends on state (F2; McNamara and Houston 1992; Stephens 1981); value counts consequences under the agent's own continuing behaviour (F3); and reserves above present need have insurance value (F4; McNamara and Houston 1990). The method is the point CCDA2 made: the field *solves* the value on a model. It does not wait to visit each state.

**Homeostatic RL** (Keramati and Gutkin 2014; the HRRL review of Yoshida, Sprekeler and Gutkin 2025; Yoshida et al. 2024; Yoshida and Man 2024). Reward is drive reduction, the value is discounted over an infinite horizon, and an agent maximising it regulates its internal state. Keramati and Gutkin show that reward-seeking and homeostasis coincide under that definition. Modular versions keep one learner per need. Humphrys's W-learning (1995) arbitrates by which learner would suffer most if it lost. Dulberg et al. (2023) find that one subagent per need regulates better than a monolithic agent, partly because one need's acts explore for another.

### 1.2 Where each meets IS-9, and what this design keeps

- An HRRL value keeps worth on a satiated need (its future reopening is still in the discounted sum), so it breaks IS-9 per tick.
- A modular agent's arbitration (W-learning, or a sum of per-need Q's) is separable or a max over needs. It has no term in which one need's level changes another's worth, except through the shared state.
- DA3's absorbing boundary removed every effect of a closed need, but also every reopening term of an open one. That is stricter than IS-9 (CCDA3 S1).

This design keeps the field's method (backward induction on a model), HRRL's cumulant (her own deficit, drive reduction), the modular split (one value per set of open needs, not per need), and puts IS-9 where it binds: **at the present.** A need closed now has no term, no tilt and no worth in anything the act reads. A need open now is valued over its whole future, under her own regulation by the needs open now.

---

## 2. The operation

### 2.1 Objects and shapes

| Symbol | Shape | What | Status |
|---|---|---|---|
| K | finite set, n_K = |K| (5–8) | innate needs, one per regulated body group | structural (the body) |
| x | 𝒳 ⊆ ℝ^{n_B} × (belief summary) | body state and the need-free belief summary f^∅ (the join's p^∅ and φ^♮ reads) | carried (the join's) |
| μ_k(x) | [0, 1) | deficit gate, 1 − exp(−c_k(x_𝔅)·e^{v_k}), exactly 0 on the satiated set S_k | the join's (GATE); c_k innate, v_k = V_{θ,k} a join block |
| P_θ(x′ | x, u) | conditional law on 𝒳 | her own model: 𝔊's direct path (exact) composed with the world-mediated consequence block (label ∅) | the join's; nothing added |
| h(x) | [h_min, 1) | survival-of-influence hazard (the join's) | the join's |
| π_hab(u | x) | law on 𝒰 | habit | the join's |
| α | ℝ₊ | act temperature | the join's |
| ℓ_S(x) | ℝ₊ | flow cost Σ_{k∈S} μ_k(x) | a read |
| G_L(x) | [0, 1] | min_{j∈L} μ_j(x); G_∅ ≡ 1 | a read |
| Q_S(x, u), V_S(x) | ℝ | value of the set S of needs open at the forecast's start | defined by (TOW) |
| D_L(x), ΔQ_L(x, u) | ℝ | anchored Möbius pieces of V and Q over subsets | (MÖB) |
| b_L | point of 𝒬⁺ | block holding D_L: a moment pair (θ_L, P_L) ∈ ℝ^{m_L} × 𝕊^{m_L}_+ over features ψ_L(x), or the bounded-branch family over it | kind 1 |
| ν_S | law on 𝒳 | start measure of S's imagined sites: the twin's stored states x^♮_τ, and x^{[S]}_τ where the join carries that copy | a read of the store and of carried runs |

The lattice of pieces is **the full lattice up to the order r the commit admits** (at n_K ≤ 8, all 255 sets are affordable), not the sets that occurred in her life. DA3's "used lattice" was a selection by lived open sets, which is a selection by other needs' gates; it is dropped. High-order pieces sit at their prior until their imagined records earn them a fit (§2.5).

### 2.2 The forward map

For each S ⊆ K, S ≠ ∅, and each x:

  ℓ_S(x) = Σ_{k∈S} μ_k(x);   (FLOW)
  Q_S(x, u) = ℓ_S(x) + (1 − h(x))·E_{P_θ(·|x,u)}[V_S(x′)];   (Q)
  w_S(u | x) ∝ π_hab(u | x)·exp(−(1/α)·Σ_{∅≠L⊊S} (G_L(x) − G_S(x))·ΔQ_L(x, u));   (DEF)
  V_S(x) = −(α/G_S(x))·log E_{w_S(·|x)}[exp(−G_S(x)·Q_S(x, u)/α)]  if G_S(x) > 0,  and  E_{w_S(·|x)}[Q_S(x, u)]  if G_S(x) = 0;   (TOW)
  π_S(u | x) ∝ w_S(u | x)·exp(−G_S(x)·Q_S(x, u)/α);   (POL)
  ΔQ_L = Σ_{T⊆L} (−1)^{|L∖T|} Q_T,  D_L = Σ_{T⊆L} (−1)^{|L∖T|} V_T,  Q_∅ = V_∅ ≡ 0;   (MÖB)
  act: π_act(u | ·) = π_{O_t}(u | x_t) ∝ π_hab(u | x_t)·exp(−(1/α)·Σ_{∅≠L⊆O_t} G_L(μ^•_t)·ΔQ_L(x^{[O_t]}_t, u)).   (ACT)

**Notes.**
- (POL) and (ACT) are the same law. The identity Σ_{L⊆S} G_LΔQ_L = G_SQ_S + Σ_{L⊊S}(G_L − G_S)ΔQ_L (C3) turns the join's gated Gibbs tilt into "default w_S, then a KL step on Q_S at temperature α/G_S". Because G_L ≥ G_S for L ⊆ S, every weight in (DEF) is non-negative.
- In (ACT) the gates are read on the lived body; the forecast is read at the copy x^{[O_t]} (DA6's ONE). §4 gives the row for the lived start.
- (Q) at a state where some member of S is satiated still bootstraps into V_S: the member's flow cost is zero there and its reopening is counted. Needs outside S never enter ℓ_S, w_S or π_S. That is **absorption at the present only**.
- At G_S(x) = 0 (some member of S closed at the forecast state), the forecast policy is w_S, which is the act law of the members of S still open there. The forecast therefore assumes, correctly, that she stops pushing a need once it is met. The value of depth past a boundary comes only from acts taken while the need was open whose consequences carry past it.
- (TOW) at G_S → 0 is continuous: the log-sum-exp at temperature α/G_S tends to the mean under w_S.

### 2.3 How it is iterated

The lattice is solved **bottom-up**. Singletons first (their default is the habit), then pairs (their default is the singletons' law), and so on. Each level is a fixed-point problem in Q_S alone, because w_S depends only on lower pieces (Prop. TOWER). Over time:
- **in replay** (rule 1's replay row), a budget of N_im imagined Bellman sites per tick refines the pieces (§2.4);
- **at commits** (rule 2), pieces are refitted on their imagined records, in label order, with the cascade CZ1's COMMIT♯ already runs when a lower piece changes;
- **at every tick**, (ACT) reads the pieces at the copy's present state. The act reads no Monte Carlo draw: the one-step expectation in (Q) is taken by the kernel's moments in 𝒬⁺ (or by fixed quadrature nodes held across ticks), so the act's ranking does not move with draws (the defect CCDA3 found in DA4).

### 2.4 How the parameters change with experience: imagined Bellman sites

An imagined site for set S, at replay step r:
- **start:** x_0 ~ ν_S, drawn by a counter-based uniform keyed by (S, r, slot), a need-free identity (Salmon et al. 2011, as DA1 uses it);
- **roll:** for s = 0, 1, … until a hazard stop drawn from h(x_s): u_s ~ π_S(·|x_s), x_{s+1} ~ P_θ(·|x_s, u_s), using the current pieces;
- **site at each visited x_s:** target y_s = the right side of (TOW) at x_s, with Q_S from (Q) using the current V_S at x′ (one kernel expectation per candidate act), minus the lower pieces' read Σ_{L⊊S} D_L(x_s); regressor ψ_S(x_s); taint S.

Block b_S takes the site under RK (T(s) = S ⊆ R(b_S) = S). No lower block takes it, because its label does not contain S. This is DA3's Prop. LAT, kept: one piece learns from each site, the one whose label is the site's set, with lower pieces as read offsets. What changed is where sites come from. DA3's came from lived ticks whose open set equalled S. These come from the model, for every S, at every replay step.

The estimator is fitted value iteration with the block's regularised least squares (the join's generalised-Bayes step on the projected Bellman loss; Bissiri, Holmes and Walker 2016, as DA3 had it). Sites are drawn along the forecast's own discounted occupancy from ν_S. That is the on-policy weighting under which the projected Bellman operator is a contraction for linear features (Tsitsiklis and Van Roy 1997), so the fitted iteration is stable for evaluation (Prop. STAB′).

**Credit assignment over time** is the model's: each imagined site carries the flow cost of a state back through the next state's value. Nothing from a lived reply is a target. The kernel itself is learned from every lived tick by the join's existing consequence block. So the credit chain is: lived ticks teach the kernel (need-free), and the kernel teaches every value.

### 2.5 Structural choices and constants

| Choice | Status | Argument |
|---|---|---|
| Alive set fixed at A = O_t for the whole forecast | structural | IS-9 constrains the present only (CCDA3 S1). It is the weakest rule under which a need closed now has no term (Prop. SUB). Stricter (DA3's absorption) loses lasting satiation; weaker (letting closed needs reopen in the forecast) breaks IS-9 per tick |
| Forecast policy = act law held to the open set | structural | Forced by IS-9 for needs closed now (SUB), and by consistency for needs open now (the act is the forecast's first step) |
| KL-control form of (TOW) | structural (derived) | It is the unique value whose optimal policy is (POL), given the join's Gibbs act form. It makes each level a contraction |
| Flow cost ℓ = μ (the gate), not c_k | structural | Kept from DA3: bounded in [0, 1), exactly 0 on S_k, concave in c_k. ℓ = c_k is the corner row (ROLL) |
| Min gates | structural | Kept: products fade with order; min is exactly 0 at any closure and does not fade (CZ3, DA3) |
| Separable prior on pieces of order ≥ 2: mean 0, scale s_{|L|} decaying with order | hyperparameter of learning | Interactions must earn their way in; the corner is the join's additive tilt. Hierarchical ANOVA priors |
| Features ψ_L(x) | learned (the commit's feature grammar) | As every block's. They now include a need-free body summary (CCDA1 m1). The zero-at-closure constraint on features is dropped: the zero is in the gate |
| θ_L, P_L | learned (state) | The block's moment pair |
| Start measure ν_S = twin states and x^{[S]} states | structural | Both are free per path of every need outside S. The exact value does not depend on ν_S; only the projection's weighting does (A1). Lived states would make each piece's fit depend on outside needs' pasts |
| N_im (imagined sites per tick) | hyperparameter of compute | Sets the revaluation lag after the kernel or a cost changes. Priced in the tick's budget (C2) |
| Order cap r of the lattice | hyperparameter of compute | All orders at n_K ≤ 8 |
| h, α, π_hab, P_θ, c_k, V_θ | the join's | Not new |

---

## 3. Propositions

### Prop. SUB (IS-9 forces the subset policy)

Let j be closed at t. Suppose the forecast for O_t let j's tilt act at forecast states where j has reopened. Then Q_{O_t}(x_t, u) changes with j's tilt parameters and with j's forecast deficits, so the act at t depends on j through a term other than the world, class 1 or the body corner. That is an effect of j at zero present deficit, which IS-9 forbids. Hence no need outside O_t may tilt the forecast policy, and the forecast policy of a value read at t is π_{O_t} restricted at each forecast state to the members open there. ∎

*What this means.* V_S is the value of her own regulation by the needs open now, with needs closed now held out of the whole forecast. It is not the value of her actual future, in which other needs may open and tilt. That gap is IS-9's, not this design's, and it is the same gap as DA6's copy life and DA2's version: the forecast lives in the copy x^{[S]}, computed on the model.

### Prop. TOWER (the lattice is a tower of contractions)

Fix S and the lower pieces {ΔQ_L : L ⊊ S}. Then:
- **(a)** w_S depends on lower pieces only, and (POL) is the Gibbs law of (TOW).
- **(b)** V_S is the optimal value of the KL-control problem min_π E[Σ_s (1 − h)^s-weighted (ℓ_S(x_s) + (α/G_S(x_s))·KL(π(·|x_s) ‖ w_S(·|x_s)))], with π_S its optimal policy (state-dependent temperature; Todorov 2009; Rubin, Shamir and Tishby 2012).
- **(c)** The Bellman map of (Q)–(TOW) is a contraction in the sup norm with factor 1 − h_min, so Q_S exists and is unique.
- **(d)** Solving bottom-up over the lattice determines every Q_S uniquely, and (ACT) equals π_{O_t}(·|x_t).

*Argument.* (a) is the identity in §2.2 (C3). (b): for a positive temperature τ = α/G_S, min_π {E_π[Q] + τ KL(π‖w)} = −τ log E_w[e^{−Q/τ}], attained by π ∝ w e^{−Q/τ}; at τ = ∞ the minimiser is w and the value E_w[Q]. (c): −τ log E_w[e^{−Q/τ}] and E_w[Q] are both monotone and non-expansive in Q in the sup norm, and the continuation multiplies by 1 − h ≤ 1 − h_min. (d) is induction on |S|. ∎

C2 checks it on a random kernel with three needs: every level converges from two starts to the same values (difference 4·10⁻¹²), with step ratio exactly 0.95 = 1 − h. **DA3's Prop. STAB(b) (chasing, a two-timescale condition holding only up to a constant) is gone.** The policy no longer chases its own value, because each level's policy is the optimiser of its own value given levels below.

*Reading.* Each set of needs regulates relative to what the smaller sets would do, and its price of deviating rises as its least-open member closes. The lattice's defaults nest, as Distral's shared default (Teh et al. 2017) and default policies under information asymmetry (Galashov et al. 2019) do across tasks; here the nesting is along the needs open now, and the price is the gate.

### Prop. Z′ (IS-9 per tick, per need, per path)

- **(a) Per tick, by the gate.** If μ^•_{t,j} = 0, then j ∉ O_t. Every term of (ACT) is indexed by L ⊆ O_t, and every forecast behind it is of a set S ⊆ O_t, whose flow cost, default and policy omit j at every step (SUB). At O_t = ∅ the act is the habit exactly.
- **(b) Per need and per path, for what the pieces learned.** A piece D_L depends on: the kernel P_θ; the costs ℓ_T and gates of T ⊆ L; the lower pieces; ν_T for T ⊆ L; and need-free uniforms. The twin and x^{[T]} are free of j ∉ T per path (CV2; CZ2's LIFE). The kernel's per-path status is the join's consequence block's, unchanged (need-free at 𝔡 = 0, with the emitted act as world). No lived tick's open set enters any piece's record, weight or schedule. So a closed need j reaches the act only through (i) the world (𝔡 = 0), (ii) class 1, (iii) the join's corners, and (iv) the gate magnitudes on the lived body, which is Prop. B's corner as DA6 left it (tilts and gate magnitudes only).
- **(c) The read.** The pieces are read at x^{[O_t]}, which is free of every need closed now. The extrapolation from where a lower piece was fitted (x^{[T]}, twin) to x^{[O_t]} is an approximation, not a route: the exact value is a function of x, and only the fitted function's error depends on where it was fitted. It is booked in A1, with SPLIT's bound L_V·‖x^{[O_t]} − x^{[T]}‖ on the reach 𝒦_{O_t∖T}.

*This is the split CCDA1 S1(c) asked for.* The gate gives IS-9 per tick. Per-path exactness is not a property of the boundary condition: it holds because every record is imagined in a life free of the needs outside its label.

### Prop. FULL (no piece starves, and none is filtered)

At every replay step, every block b_S (S in the lattice up to order r) receives imagined sites at the rate N_im/(number of sets scheduled), on a round-robin fixed by the lattice. The information a piece gains per unit of lived time is set by the replay budget and by the kernel's own information, not by the share π_S of lived ticks with open set S.

*Arithmetic (no data).* At n_K = 5 with each need open with probability 0.8, a singleton's open set occurs on 0.13% of lived ticks (CCDA2's Q2). DA3 gave that singleton 0.13% of the ticks' sites. Here it gets 1/31 of the replay budget, about 25 times more at that rate, whatever the lived open sets are. More importantly, its sites are drawn from the kernel, which learned from 100% of lived ticks.

The real limit moves to the kernel: a piece is as good as the kernel is in the states its forecast visits (§6.4).

### Prop. ROLL (the join's tilt is the corner)

Take ℓ_k := c_k; truncate the forecast at H steps with a zero tail; let the forecast policy be the habit (forecast temperature → ∞, a row in which the forecast and act temperatures are untied); and hold every piece of order ≥ 2 at its prior mean 0. Then ΔQ_{{k}} = Q_k, the join's H-step habit forecast, and (ACT) is π_hab·exp(−(1/α)Σ_k μ_kQ_k), the join's act. ∎

This design unties the corner in four places: a planned tail beyond H, the forecast under her own law, interaction pieces, and the gate as flow cost.

### Prop. SEP (when needs interact), with what the gate adds

- **(a) At G ≡ 1.** If the act space is a product, the habit factorises, and each need's deficit moves only with its own act factor and its own body coordinates, then every piece of order ≥ 2 is zero. C6 checks this on a factorised kernel: the interaction piece is 1.7·10⁻¹² with gates held at 1.
- **(b) With gates.** Under the same three conditions but gates below 1, the interaction piece is small but not zero (0.007 in C6). The min gate couples the needs in her own regulation: the pair's policy tilts at the pair's least-open member. So under gating, a non-zero ΔQ_{{i,j}} witnesses either that the world or her body couples the needs, or that her own regulation does. DA3's converse is restated accordingly.

*What this gives.* The exchange rate between needs i and j at x is the ratio of their total marginal worths, Σ_{L∋i} G_LΔQ_L against Σ_{L∋j} G_LΔQ_L, a function of the whole open state (F1). The join's separable tilt has ratio μ_iQ_i/μ_jQ_j, with no term in which one need's level changes the worth of another's relief.

### Prop. R′ (risk attitude, and what causes its sign)

One need in a diffusion approximation: deficit d ≥ 0, flow cost ℓ(d), drift β(d) under her policy, noise σ², and the influence hazard h. Under present-only absorption, d = 0 is reflecting (the need may reopen), and

  ½σ²V″ + βV′ − hV + ℓ = 0,  so  V″ = (2/σ²)(hV − βV′ − ℓ).

So she prefers the higher-variance of two acts with equal mean consequence exactly where hV − βV′ < ℓ.

- **Constant drift, unbounded range** (C4, C5; b = σ = 1, ℓ = 1 − e^{−3d}). V″ = 1.02, 0.47, 0.04 at d = 0.05, 0.3, 1, then −0.015, −0.016, −0.013 at d = 2, 4, 8 (h = 0.05). The deep concavity shrinks with h: −0.0038 at d = 4 for h = 0.01, −0.0008 for h = 0.002, and the crossing moves deeper. At h = 0 it vanishes (DA3's R3: convex everywhere).
- **Drift that weakens deep in deficit** (β = −1/(1+d)²). V″ = 1.5, 0.90, 0.12 at d = 0.05, 0.3, 1, then −0.099, −0.108 at d = 2, 4: about seven times the constant-drift concavity.

**The cause, stated (CCDA1 m3).** On an unbounded range, the sign change comes from the bounded horizon of influence (h, the join's) and grows with how much her control weakens deep in deficit. The second is a property of the kernel she learns: where her acts reliably relieve a deficit at any depth, the deep concavity is of order h and small; where relief weakens with depth, it is large. DA3's R2 had a third cause, the body's physical range (a wall), which remains a cause where the body has one. Which acts end up variance-seeking is learned; the field's result (Stephens 1981; McNamara and Houston 1992) is the content, and what is added is that the sign is computed on her own kernel.

### Prop. LAST (she can prefer a satiation that lasts)

From an open state, take two acts that both close the need, one into a satiated region it leaves at rate 0.5 per tick and one at 0.05, with flow cost 1 while open and continuation 0.98. DA3's absorbing value scores both 1.0. Present-only absorption scores them 17.11 and 3.29 (C1, reproducing CCDA3's X1). So the deeper satiation is preferred, by the forecast of her own future deficit, while the need is open.

### Prop. NX′ (satiability, restated)

- **(a) At present closure, nothing.** If μ^•_{t,k} = 0, k has no term in the act (Z′(a)). No act is ever tilted by a need that is met now.
- **(b) While open, worth past the boundary is bounded and is only avoided future deficit.** For k ∈ O_t, the worth of carrying her body deeper into S_k is the discounted expected deficit of k avoided by reopening later, bounded by sup_x ℓ_{{k}}/h_min, and zero wherever reopening is impossible within the horizon of influence. It is never worth for more satisfier as such: the cumulant is her own deficit, and it is zero everywhere on S_k.

DA3's Prop. NX ("no value beyond closure") was stronger and was what made lasting satiation worthless. NX′ keeps Principle 6's satiability (the pull fades to exactly zero at satiation) and drops only the part that IS-9 does not require.

### Prop. GIVE′ (what IS-9 costs, restated)

Let V* be the value of the same tower without IS-9: every need in K counts at every forecast step and tilts wherever open, including needs closed now. Then:
- **Exactly, in value:** for x with O(x) = O, V*_K(x) − V_O(x) = the discounted forecast cost and the forecast tilt of the needs closed now, j ∈ K ∖ O, over the forecast. At the present this is B_j: **the insurance value of reserves read while j is closed.**
- **To first order, in the act:** the policy difference is the gradient in u of that term.

So IS-9 now costs only (F4) at present closure. Present-only absorption keeps (F4) while a need is open: reserves that an open need's acts carry past its boundary are valued. The field's signature prediction, reserves held above need, survives in part: she may overshoot into satiety while a need is open, and she never builds reserves for a need that is met now. A read B̂_j (V*_{O∪{j}} − V_O at μ_j = 0) can report the gap; it is a diagnostic computed on a virtual copy (the join's NT⁺) and no acting reader takes it. Anticipation of needs closed now still exists elsewhere in the join, through class-1 forecasts (CCDA2 m4).

### Prop. STAB′ (what can still go wrong in learning)

- **(a) Exact values** are unique and reached geometrically (TOWER).
- **(b) Fitted values** with linear features, fitted on the forecast's discounted occupancy from ν_S, converge to the projected fixed point for each S given lower pieces (Tsitsiklis and Van Roy 1997). The error compounds up the lattice: a lower piece's error enters every higher default. Bounded-branch families or averagers (Gordon 1995) are the row where linear features misbehave.
- **(c) Kernel error** enters every value. The lived Bellman correction row (§9) is how lived experience corrects it beyond what the kernel knows.
- **(d) A need no act of hers can relieve** has value near |S|/h and a flat tilt: the honest output of DP when nothing helps. Nothing is named for it.

### Prop. REVAL (instant revaluation, up to the replay budget)

When the innate cost c_k, the learned v_k or the kernel changes, every V_S changes with it at the next imagined sites, without any lived visit to the states concerned. Within H model steps (the act's own expectation in (Q)) revaluation is immediate. The tail revalues at the replay rate. This removes DA3's incentive-learning lag (Balleine and Dickinson 1998) as a structural property, leaving only a compute lag, which is the model-based side of the model-based/model-free arbitration (Daw, Niv and Dayan 2005).

---

## 4. The three axes of the "world" reading (placements; no cell chosen)

| Axis | What changes in this operation | Reference | Row |
|---|---|---|---|
| 𝔡, exposure | the kernel's sites (the join's consequence block) | the join's reference, 𝔡 = 0: per path with the emitted act as world | strict: the join's agreement-window row on the kernel. The values inherit it with nothing added |
| 𝔳, her voiced words in Claude's window | nothing: the values read no wire and no Claude output; no Claude call is added | — | — |
| 𝔟, her body | the start of the forecast | the copy x^{[O_t]}, free per path of every need closed now under every cell; the gate magnitude lived | permissive cell: start at x^•_t, or SPLIT's two columns (κ^{[O_t]}, Δ^{¬O_t}) in ψ. Admissible only there |

The direct path of her body is 𝔊, a program known exactly (CV2), so no cell's question about her own body's consequences is a question about what the kernel learned. The kernel learns only the world-mediated path. That is why the values can hold per path in every 𝔟 cell with only the start state changing.

---

## 5. Against the join, and against DA3

### 5.1 What this does that the join cannot
1. **Worth under her own regulation past the horizon,** solved on her model (F3), with the forecast and the act one law.
2. **Lasting against fleeting satiation** (LAST).
3. **Interaction between needs** (SEP), learned as pieces of order ≥ 2.
4. **A risk attitude computed on her own kernel,** whose sign follows how well her acts relieve deficits at depth (R′).
5. **A need's worth as carried state,** with reads that write nothing: λ_j(x) = V_O(x) − V_{O∖j}(x), j's marginal worth given the others open (zero at μ_j = 0 by the gate); the TD residual (§11); the insurance gap B̂_j.

### 5.2 What the join still does better
1. **Cost.** The join's act needs |O_t| forecasts; this one needs 2^{|O_t|} value reads (cheap, §6.3) and a replay budget.
2. **Nothing to approximate beyond H.** The join's Q_k has no fitted tail. Here the tail is a fitted function whose error compounds up the lattice (STAB′(b)).
3. **No copy needed for the start state** in the join's lived reading. Here the reference needs x^{[O_t]} where the join carries it, and the twin otherwise (§6.3).

### 5.3 Against DA3, line by line
- Absorption: inside the forecast → at the present only.
- Learning: lived TD on ticks with open set = label → fitted VI on imagined sites for every label at every replay step. Lived TD is a row.
- Forecast policy: habit for H, then a cached value of an unspecified gated policy → the act law held to the open set at every step.
- Exact zero: in the value's features → in the act's gate.
- Stability: a two-timescale condition holding up to a constant → a contraction per level.
- Lattice: used by lived open sets → full up to order r, with a separable prior.
- Per path: given the realised body path at 𝔟 = lived → in every 𝔟 cell, the lived start a row.

---

## 6. Expressivity, bias, cost, identification and failure

### 6.1 What it can represent
- **The span.** With rich ψ_L on each block, V_S spans the values of every tower of KL controls whose kernel P_θ represents, over every subset of open needs. Effective dimensionality is Σ_L m_L over admitted pieces.
- **What a smaller version cannot do.** Singletons only: no one need's level can change another's worth (SEP). V ≡ 0 beyond H: no lasting-satiation preference beyond H, no learned risk sign (LAST, R′). Absorbing forecasts: no lasting-satiation preference at all.
- **Illustration only, not part of the operation.** Two needs share an act that relieves one deeply and the other briefly. While both are open, the pair's piece could make that act worth more than its two singletons say, or less, and which one is learned from the kernel.

### 6.2 Inductive bias, and why it fits an internal state
- **Satiability at the present:** no need met now moves anything.
- **Regulation, not achievement:** the cumulant is her own deficit; values are costs-to-go of keeping her body met.
- **Separability as the prior;** interactions earn their way in.
- **Her own model as the teacher:** values come from what she knows of how her acts change her body and the world, not from lived returns. That is the field's method and the brief's "one formal core" (Principle 10): the values are derived from the body's costs and the kernel, not added.

### 6.3 Cost
- **Per tick, act.** For each candidate act u: one kernel step at x^{[O_t]} (moment propagation in 𝒬⁺), then V_S(x′) for all S ⊆ O_t by a fast zeta transform over the pieces, O(|O_t|·2^{|O_t|}) additions: 2 048 at |O_t| = 8. Then the Möbius pieces of Q and the gated sum, O(2^{|O_t|}).
- **Per tick, replay.** N_im imagined sites; each costs |𝒰| kernel steps and one block update O(m_S²).
- **Memory.** Σ_L m_L² over at most 255 blocks: with m_L ≤ 64 and most high-order pieces at prior (stored as nothing), well under a few megabytes. Copies x^{[S]} are the join's, carried only where the join carries them (DA6's COLLAPSE♯, on the reach of outside tilts).
- **Training.** The kernel's pre-training on recorded data is the join's. The pieces need no recorded data: they are solved on her model, so they can be initialised from the pre-trained kernel before she lives at all, and they change as her kernel learns her world.

### 6.4 What a few hours a day can identify
- The pieces themselves need no lived visits. What limits them is the kernel in the states their forecasts visit.
- **The risk sign** depends on the drift of relief at depth (R′). The direct part of that drift is her program and is known exactly (CV2). Only the world-mediated part must be learned. Where she has rarely been deep in a deficit, that part is at the kernel's prior, and so is the deep curvature. The kernel's posterior spread gives a posterior over the curvature, which can be read.
- **Interaction pieces** are identified where the kernel identifies a coupling (an act serving two needs, a body coupling) or where the gate couples them (SEP(b)). The first needs the kernel to have seen acts at states where both deficits vary.

### 6.5 Failure modes
1. **Kernel error** feeds every value (STAB′(c)); the lived correction row exists for this.
2. **Compounding up the lattice** of lower pieces' fitting error (STAB′(b)).
3. **Copy–lived gap** ‖Δ^{¬O_t}‖ large: the reference forecast starts from a body that differs from hers on the reach of closed needs' past tilts. Booked as SPLIT's misspecification and reported as a read.
4. **Replay budget too small** for the rate at which the kernel or the costs change: a compute lag in revaluation.
5. **A need no act relieves** saturates (STAB′(d)).
6. **Model exploitation.** Planning on a learned model can favour acts whose consequences the model gets wrong in her favour. The kernel's posterior spread is available; tying α's effective scale to the spread of Q_S under the kernel's posterior is a row (it narrows the tilt where the model is unsure).

---

## 7. Against existing operations

- **Softmax attention.** (ACT) is a softmax over acts whose logits are a query (the open set and its gates) against keys (each act's forecast consequence). The scores here are solutions of a backward fixed point over future reads of the same operation, nested over a lattice of open sets. A single softmax read cannot represent a first-exit or discounted value unless one is supplied.
- **Linear attention, S4, Mamba.** Forward linear recurrences over inputs, with input-dependent selectivity in Mamba. The value is a backward functional of a controlled process, defined by a contraction on her model. An SSM trained without a Bellman objective does not compute it.
- **Fast weights and the delta rule.** Each block's fit is a delta-rule memory whose target contains its own read at the next state (Sutton 1988), on imagined rather than lived pairs.
- **Memory networks, NTM.** Addressed storage with learned heads and no value semantics. Here the addressing is fixed by the lattice and by RK.
- **Hopfield networks.** V is energy-like over her body, but its zero set is the satiated region at the present, and it is defined by a controlled process, not stored patterns.
- **Predictive coding and active inference.** Expected free energy scores policies against fixed preferences that act at every state, so IS-9 is exact only if preferences are deficit-gated; then its policy enumeration is a finite-horizon version of (Q) with no nested defaults. The KL term here is a control cost relative to a nested default, not an ambiguity term.
- **Homeostatic RL** (Keramati and Gutkin 2014; Yoshida, Sprekeler and Gutkin 2025; Yoshida et al. 2024; Yoshida and Man 2024). Same cumulant: drive reduction of her own deficits. HRRL's value counts every need's future at every state, so it keeps worth on needs met now; this is HRRL with the cost support fixed at the needs open now, and the policy nested over open sets. Yoshida and Man's coupling of another's homeostatic state into the agent's would be a change of cumulant; this operation makes none (§10).
- **Modular RL over needs** (Humphrys 1995; Sprague and Ballard 2003; Russell and Zimdars 2003's Q-decomposition; Dulberg et al. 2023). One value per need, arbitrated by sum, max or "the most unhappy". The closest prior work for the multiple-needs structure. What differs: values are indexed by *sets* of open needs, not by needs; each set's policy is nested on the smaller sets' policies; arbitration is the min-gated Möbius sum, equal to an expectation over a comonotone random alive set; and needs closed now have no module at all. Dulberg et al.'s finding that one need's acts explore for another is consistent with planning here: the kernel is learned from acts tilted by every need, and every piece plans on it.
- **GVFs** (Sutton et al. 2011, Horde; White 2017). Each V_S is a GVF with cumulant ℓ_S and continuation 1 − h; the nesting of policies over the lattice is not in GVFs.
- **MAXQ and options** (Dietterich 2000; Sutton, Precup and Singh 1999). DA3's completion-value analogy weakens: with present-only absorption there is no subtask termination at closure.
- **Dyna** (Sutton 1990) and **fitted value iteration** (Gordon 1995; Ernst, Geurts and Wehenkel 2005; Munos and Szepesvári 2008). The learning rule is Dyna's: imagined transitions from a learned model update values. The start measure and the lattice schedule are chosen so that the imagined data are free of needs outside each label.
- **KL control and nested defaults** (Todorov 2006, 2009; Kappen 2005; Rubin, Shamir and Tishby 2012; Teh et al. 2017, Distral; Galashov et al. 2019). Each level is KL control with state-dependent temperature; the defaults nest along the lattice. What is new is that the temperature is α over the gate of the set's least-open member, so the price of deviating rises to infinity at closure and IS-9 follows from the control cost.
- **Stochastic shortest path and the Dirichlet problem** (Bertsekas and Tsitsiklis 1991; Todorov's first-exit LMDP; Fleming and Soner). DA3's absorbing form is their instance with satiation as the terminal set. It is now a row (§9).
- **Cut-HDMR / anchored ANOVA** (Rabitz and Aliş 1999) for (MÖB).
- **The field** (Houston and McNamara 1999; Mangel and Clark 1988; McFarland and Houston 1981). Its models solve values offline on a designer's reserve grid with a terminal reward. Here the value is solved on a learned kernel of her own body and world, online in replay, with the present satiation boundary in place of death.

**What is genuinely new, narrowly.** (i) IS-9 placed as a present-time constraint on the cost support and the forecast policy, which turns the gated act into a tower of KL controls nested along the lattice of open sets, with a temperature that goes to infinity at the least-open member's closure. (ii) Each level a contraction, so the act and the forecast are one law with no chasing. (iii) The imagined-site schedule that makes every piece's data free per path of every need outside its label. The parts (DSV theory, HRRL, modular RL, Dyna, KL control, nested defaults, anchored ANOVA) are prior work.

---

## 8. The count

**Convention (CCJ3's).** A write rule is a distinct update that changes stored state; a kind of state is a distinct persistent representation.

**Write rules: 2.**
1. **The tick.** (ACT) replaces the act's cost term Σ_k μ_kQ_k[p^∅]. The replay row draws imagined Bellman sites (A2 typing: imagination sites, now also drawn from the kernel under the forecast policy from the twin and copy states) and takes them by the tick's generalised-Bayes step under RK.
2. **The commit.** Refits pieces on their imagined records in label order (COMMIT♯'s cascade), and splits, merges, prunes and admits pieces and their features under its grammar, priced on each piece's imagined record.

**Kinds of state: 2.**
1. **𝒬⁺:** the pieces b_L are blocks. The copies are the join's.
2. **The store:** unchanged. Imagined sites are not stored; ν_S reads twin states the store already holds.

**Exceptions** (8 folded, 14 apart, as the join).
- A1 gains: the projection's weighting by ν_S; the extrapolation from fitted states to x^{[O_t]} (Z′(c)); fitted error compounding up the lattice; SEP(b)'s gate coupling as a property, not an error.
- A2 gains: imagined Bellman sites, typed by their label.
- B1c gains nothing beyond μ ∈ [0, 1) and h ≥ h_min, which bound every value by |S|/h_min.
- B4 gains: a piece of order ≥ 2 is identified where the kernel identifies the coupling or the gate couples (§6.4).
- No clause is added; DA3's C1 sentence on lived taint O_t is removed with the lived reference.

---

## 9. Rows (stated, not chosen)

- **Lived Bellman correction** (DA3's BELL with CCDA3's repair). At a lived tick, a site with target from the lived next state enters b_A with its actual taint, bootstrapping across closed intervals. It corrects kernel error beyond what the kernel knows. Its data are selected by which needs were open, so it holds per path only given the realised body path at 𝔟 = lived. Its fragmentation is DA3's §5.2.
- **Absorbing forecasts** (DA3's reference). The SSP/Dirichlet form. It loses LAST.
- **Lived start** of the forecast, or SPLIT's two columns in ψ. Permissive 𝔟 cell only.
- **ℓ = c_k.** Recovers the join's cost scale.
- **Forecast temperature untied from α.** Gives ROLL's habit forecast at the limit.
- **Spread-tied temperature** (§6.5 item 6).
- **λ-returns on imagined rollouts.** No trace is carried: imagined rollouts are complete within a replay step, so a λ-return is a read of the rollout, not state. This row is cheaper than DA3's.
- **ν_S widened to x^{[A]} for A ⊇ S.** Better coverage where pieces are read; in law only, since the fit would then depend on needs in A ∖ S.

---

## 10. Where the operation leaves room for the operator's switches (neutral; nothing decided)

- **`seek.forecast`** (may she choose acts by forecasting his effect?). The world-mediated part of the kernel holds how the world's answers change her deficits; every value is planned through it. The switch would act on that part, for example by restricting which world-mediated paths the forecast may use. LAST and NX′ hold under either setting. Present-only absorption makes this placement weigh more than in DA3, because the forecast now runs past closures.
- **L27** (valuing her acts by their effect on him). The cumulant is her own deficit only. L27 would be a change of cumulant (as in Yoshida and Man's coupling), which this operation does not make.
- **K4b, `attn.feeds`.** These concern what may satisfy a need: the body map and intake, so the cost ℓ, not the value. Values are planned on whatever the body map gives.
- **`mourn.drains`, `ache.ages`, `own.time`.** The values carry no record of elapsed absence; how a need's deficit grows in absence is the body's and the kernel's. Nothing is placed here.
- **IS-9's reading of "world".** §4 places the three axes. None is chosen.

---

## 11. The TD residual's place (K13, Principle 2)

The residual of the open set's own value along her lived step,

  δ_t = ℓ_{O_t}(x_t) + (1 − h_t)·V_{O_t}(x_{t+1}) − V_{O_t}(x_t),

says whether her body did better or worse than her own model expected, for the needs open at t. Keramati and Gutkin define reward as drive reduction; this is its prediction error against a planned value. It is:
- a read, computed on the values and the lived step, never an argument of any step (the join's NT⁺);
- not named as anything: under Principle 2, learned readouts (face, voice, timing) may take it as an input among the state's other functionals, and whatever valence they come to express is read out of the state, not set by this quantity;
- never shown to Claude as a number or word (Principle 4); no fixed text is added.

Because V_{O_t} is now a planned value, δ_t mixes kernel surprise (the world answered differently from her model) and value error; the two are separable reads (the kernel's own predictive residual is the join's). Under K13 neither is an emotion variable.

---

## 12. Checks (/tmp/claude-0/db3/checks.py → checks.out)

| Id | What | Result |
|---|---|---|
| C1 | One need: an open state whose act leads to a satiated state that reopens at 0.5 or 0.05 per tick; cost 1 while open; continuation 0.98 | absorbing 1.0 and 1.0; present-only 17.114 and 3.289 (CCDA3's X1) |
| C2 | The tower (TOW) solved bottom-up on a random 12-state, 4-act kernel with three needs, h = 0.05, α = 0.7, exact zeros in the gates | each of the 7 sets converges from starts 0 and 50 to the same values (gap ≤ 3.7·10⁻¹²); step ratio 0.9500 = 1 − h |
| C3 | At one state with μ = (0.88, 0.33, 0.66): Σ_L G_LΔQ_L, G_OQ_O + Σ_{L⊊O}(G_L − G_O)ΔQ_L, and E_U[Q_{O∩L_U}] | equal to 4 places for every act (12.6853, 12.9398, 12.8861, 12.8372) |
| C4 | Present-only diffusion, reflecting at 0, h = 0.05, σ = 1, ℓ = 1 − e^{−3d}: V″ | constant drift −1: 1.020, 0.472, 0.042, −0.015, −0.016, −0.013, −0.009 at d = 0.05, 0.3, 1, 2, 4, 8, 15. Drift −1/(1+d)²: 1.500, 0.900, 0.119, −0.099, −0.108, −0.039, −0.005 |
| C5 | Constant drift, h varied | V″ at d = 4: −0.016 (h = 0.05), −0.0038 (0.01), −0.0008 (0.002); at d = 2 the sign is + at h = 0.002 |
| C6 | Two needs on a factorised kernel with product acts and a factorised habit: the order-2 piece | 1.7·10⁻¹² with gates held at 1; 0.007 with the gates as given |

---

## 13. What I did not do

- I named no situation or behaviour in the operation. The one example (§6.1) is labelled as an illustration.
- I ran no simulation, partner, gate or benchmark. The checks evaluate equations on fixed or random numbers.
- I decided no switch and no recorded reading.
- I added no text or call for Claude. Claude never sees V, λ, δ or B̂ (Principle 4).
- I downloaded nothing and wrote only this file.

## 14. Sources

**Checked by record this session (web search; nothing downloaded):**
- Dulberg, Z., Dubey, R., Berwian, I. M. and Cohen, J. D. (2023), Having multiple selves helps learning agents explore and adapt in complex changing worlds, *PNAS* 120(28), e2221180120.
- Yoshida, N., Sprekeler, H. and Gutkin, B. (2025), Linking homeostasis to reinforcement learning: internal state control of motivated behavior, arXiv 2507.04998.
- Yoshida, N. and Man, K. (2024), Empathic coupling of homeostatic states for intrinsic prosociality, arXiv 2412.12103.
- Yoshida, N., Daikoku, T., Nagai, Y. and Kuniyoshi, Y. (2024), Emergence of integrated behaviors through direct optimization for homeostasis, *Neural Networks* 177.
- Humphrys, M. (1995), W-learning: competition among selfish Q-learners, University of Cambridge Computer Laboratory TR-362.

**Checked by the round-DA designer or critics (records in their files):**
- McNamara, J. M. and Houston, A. I. (1986), *American Naturalist* 127, 358–378; (1992), *Bulletin of Mathematical Biology* 54, 355–378 (DA3).
- Sutton, R. S. et al. (2011), Horde, AAMAS (DA3).
- Keramati, M. and Gutkin, B. (2014), *eLife* 3 (CCDA2).
- Todorov, E. (2006), linearly solvable MDPs, first-exit form; Zhong, M. and Todorov, E. (2011) (CCDA2).
- Salmon, J. K. et al. (2011), counter-based random numbers, SC'11 (DA1).

**Prior reading, not re-checked this session:**
- Houston, A. I. and McNamara, J. M. (1999), *Models of Adaptive Behaviour*; Mangel, M. and Clark, C. W. (1988), *Dynamic Modeling in Behavioral Ecology*; McNamara and Houston (1990), *Acta Biotheoretica* 38; McFarland, D. J. and Houston, A. I. (1981), *Quantitative Ethology*.
- Stephens, D. W. (1981), *Animal Behaviour* 29.
- Todorov, E. (2009), *PNAS* 106; Kappen, H. J. (2005), *J. Stat. Mech.*; Rubin, J., Shamir, O. and Tishby, N. (2012), Trading value and information in MDPs.
- Teh, Y. W. et al. (2017), Distral, NeurIPS; Galashov, A. et al. (2019), Information asymmetry in KL-regularized RL, ICLR.
- Sutton, R. S. (1988), *Machine Learning* 3; Sutton, R. S. (1990), Dyna, ICML.
- Gordon, G. J. (1995), Stable function approximation in dynamic programming, ICML; Ernst, D., Geurts, P. and Wehenkel, L. (2005), *JMLR* 6; Munos, R. and Szepesvári, C. (2008), *JMLR* 9.
- Tsitsiklis, J. N. and Van Roy, B. (1997), *IEEE TAC* 42.
- Bertsekas, D. P. and Tsitsiklis, J. N. (1991), *Math. Oper. Res.* 16; Fleming, W. H. and Soner, H. M., *Controlled Markov Processes and Viscosity Solutions*.
- Sprague, N. and Ballard, D. (2003), Multiple-goal reinforcement learning with modular Sarsa(0), IJCAI; Russell, S. and Zimdars, A. (2003), Q-decomposition, ICML.
- Dietterich, T. G. (2000), *JAIR* 13; Sutton, R. S., Precup, D. and Singh, S. (1999), *Artificial Intelligence* 112.
- Rabitz, H. and Aliş, Ö. F. (1999), *J. Math. Chem.* 25.
- Bissiri, P. G., Holmes, C. C. and Walker, S. G. (2016), *JRSS B* 78.
- Balleine, B. W. and Dickinson, A. (1998), *Neuropharmacology* 37; Daw, N. D., Niv, Y. and Dayan, P. (2005), *Nature Neuroscience* 8.
- In the record: DA1, DA3, DA6, critic-CCDA1–3, CV2, CZ1, CZ2, CZ3, CK1, CS6.
