# CC5: Lived-connection transport (LCT)

Designer CC5, round CC (new start: the algebra of sequences and paths), 2026-12-14.

Bound by: problem-core-operation.md; this round's 00-brief.md; brief.md (Goal, Long-term goal, Principles); problem-internal-state-v2.md; constraints.md §1–3. I skimmed critic-CCA1 and critic-CCB1 only to learn what has been tried. I did not build on the evidential flow. §11 says where I end up close to it.

No simulation, partner, gate or benchmark was run. My only computations are twelve identity checks of the algebra (C1–C7, R1–R5), in /tmp/claude-0/cc5/checks.py and checks2.py; §13 lists them.

---

## 0. The operation in one paragraph

Her state is an element G of a learned matrix **monoid**: block-lower-triangular contractions of a fibre V = V_k ⊕ V_v (key space and value space). Experience is a continuous path X in a learned base space, with world time as one of its coordinates. Each stretch of experience acts on her by **right multiplication**: G ← G·E.

The factor E is the **transport** of that stretch under a **connection**: a 1-form on the base with values in the Lie algebra. It has two parts.
- The **signed** part takes the stretch's increment and its Lévy areas (its level-2 log-signature) into the reversible subalgebra 𝔯 = (so(V_k) ⊕ so(V_v)) ⋉ Hom(V_k, V_v). These are rotations of the key and value frames, and writes from keys to values.
- The **unsigned** part takes the stretch's learned length into a positive-semidefinite dissipation, which forgets.

The connection has two halves.
- A **slow half**, A^θ, learned by gradient.
- A **lived half**, A^M. It is written online by the transport's own prediction error, keyed by where she was in the base and which way she was going.

So the same object does two jobs at once. Moving along the path changes what she holds (the group element: memory, order, interaction, history). Being surprised while moving changes how she is moved (the connection: learning by living, felt later as curvature).

One sentence: **attention retrieves vectors and sums them; this operation retrieves transformations and composes them, in order, along lived experience, and the law of composition is itself written by experience.**

---

## 1. Why the algebra of paths (what the field offers)

Four facts from the field, each of which the operation uses.

1. **Chen's identity.** The signature of a concatenated path is the tensor product of the signatures: S(X * Y) = S(X) ⊗ S(Y) (Chen 1957). Every linear controlled differential equation (CDE) inherits this. Its solution map is a multiplicative functional, so the state after two stretches of experience is the product of the two stretches' transports. Two consequences:
   - **Order is carried by non-commutativity of the product, not by position codes.**
   - **Training parallelises by associative scan,** because products associate (check C1b).
2. **Universality through development.** Lyons's theory, Lou, Li and Ni (TMLR 2024) and Cirone et al. (NeurIPS 2024) together say this:
   - The development of a path into a matrix Lie group (the solution of dG = G·M(dX)) is a generating function of the signature.
   - Enough such developments separate paths up to tree-like equivalence.
   - A linear CDE with dense input-driven generators has hidden states that are projections of the full signature.
   - Diagonal generators (Mamba, S4D) reach only a strict part of it. Walker et al. (SLiCE, NeurIPS 2025) show structured non-diagonal generators recover the dense expressivity.
3. **Word problems and solvability.** Merrill, Petty and Sabharwal (2024) and Grazzi et al. (2024/25) show:
   - Abelian (diagonal) input-dependent recurrences cannot track the state of non-solvable groups.
   - Non-diagonal products can (DeltaProduct: Siems et al. 2025).

   Barrington's theorem makes word problems over non-solvable groups NC¹-complete. Which group the generators span decides which kinds of history the state can keep apart.
4. **Connections and holonomy.** On a bundle with a connection:
   - parallel transport along a path is the path-ordered exponential;
   - a retraced path gives the inverse;
   - a closed loop gives the holonomy, which by the non-abelian Stokes theorem is to leading order the exponential of the enclosed curvature.

   In the sheaf reading (Hansen and Ghrist 2019; Bodnar et al. 2022), transport gives the restriction maps between contexts, and curvature is exactly the obstruction to a consistent global section. In plain terms, it marks the places where "how she is" depends on the route taken and not only on where she is.

What the field had not done, as far as I found, is the following.
- **The connection is a memory that living writes.** The field's operations learn their generator maps offline and then hold them fixed (Neural CDE, Log-NCDE, path development, SLiCE, PaTH).
- **The algebra is split by a structural argument** into a signed, reversible part (a group) and an unsigned, irreversible part (a contraction semigroup), so that forgetting is never undone by retracing.

These two are the core of the design.

---

## 2. The operation

### 2.1 Objects and shapes

| Object | Space | Notes |
|---|---|---|
| raw channels x(τ) | ℝ^d, τ ∈ ℝ₊ world time in seconds | everything the constraints allow it to read: his face and voice features, his words' embeddings and times, her body variables, her own outputs. Piecewise linear between frames |
| base coordinates u(τ) = (τ, E_θ(x(τ))) | ℝ^{1+m} | u⁰ = τ, raw and not encoded (§10, S3). E_θ is learned |
| tick k | [τ_{k−1}, τ_k] | a fixed short tick while channels move. A gap is **one tick of whatever length** |
| tick summary λ_k = logsig^{≤2}(u\|[τ_{k−1}, τ_k]) | ℝ^{1+m} ⊕ Λ²ℝ^{1+m} | λ^{(1)}_j = u^j(τ_k) − u^j(τ_{k−1}); λ^{(2)}_{ij} = ½∫(u^i − u^i_{k−1})du^j − (u^j − u^j_{k−1})du^i, the Lévy area |
| base point p_k | ℝ^{1+m} ⊕ ℝ^{r} | the tick's midpoint ū_k, plus the readout path of the layer below at the same tick (§2.6) |
| fibre V = V_k ⊕ V_v | ℝ^{n_k} ⊕ ℝ^{n_v} | key space and value space |
| algebra 𝔭 | block-lower-triangular [[X, 0], [C, Y]], with X ∈ 𝔤𝔩(V_k), Y ∈ 𝔤𝔩(V_v), C ∈ Hom(V_k, V_v) | a parabolic subalgebra of 𝔤𝔩(V) |
| reversible part 𝔯 | X, Y skew; C free: 𝔯 = (so(n_k) ⊕ so(n_v)) ⋉ Hom(V_k, V_v) | closed under bracket (check R1) |
| dissipative cone 𝒟 | blockdiag(D_k, D_v), D ≽ 0 | |
| state G_k | the monoid P⁺ generated by exp(𝔯) and exp(−𝒟): G = [[A, 0], [B, Ỹ]] | B ∈ Hom(V_k, V_v) is the content held. A and Ỹ are the key and value frames. ‖G‖ is bounded (§5.3) |
| lived store M_k | at most N entries (key φ_s ∈ ℝ^q, direction d_s ∈ ℝ^{1+m}, correction Γ_s ∈ 𝔯 in factored form) | the lived half of the connection |

There are H heads per layer and L layers. Each head is one copy of the operation with its own (V, A^θ, M).

### 2.2 The connection

**Slow half.** It is a learned map from base points to 𝔯 for each base coordinate, a_j^θ(p) = [[Ω^k_j(p), 0], [C_j(p), Ω^v_j(p)]] for j = 0..m. The Ω are skew of rank ≤ 2R, as Ω = U Vᵀ − V Uᵀ with U, V produced by a small network of p. C_j(p) = Σ_r c_{jr}(p) k_{jr}(p)ᵀ has rank ≤ R.

**Lived half.** It is a kernel read over the store:

  a^M(p)[λ] = Σ_{s ∈ M} w_s(p) ⟨d_s, λ^{(1)}⟩ Γ_s,  w_s(p) = softmax over M ∪ {∅} of φ(p)·φ_s/√q   (2.1)

Here φ is a learned feature map, ∅ is a null entry with a learned logit, and d_s = λ_s^{(1)}/(‖λ_s^{(1)}‖² + ε).

The pairing ⟨d_s, λ^{(1)}⟩ makes a^M **linear in the increment**, so it is a genuine 1-form. Pass the same place in the same direction and you are moved by Γ_s. Pass it in the reverse direction and you are moved by −Γ_s.

**Signed generator of tick k.** This is the depth-2 log-ODE (Magnus) step of the CDE dG = G·(a^θ + a^M)(dX), for right composition:

  ξ_k = Σ_j λ^{(1)}_{k,j} a^θ_j(p_k) + Σ_{i<j} λ^{(2)}_{k,ij} [a^θ_i(p_k), a^θ_j(p_k)] + a^M_k(p_k)[λ_k]   (2.2)

ξ_k ∈ 𝔯, because 𝔯 is closed under brackets. Check R2: adding the area term cuts the one-step error from 2.5e-3 to 3.7e-5.

**Unsigned dissipation of tick k.** It is positively 1-homogeneous in the increment, which makes it a learned Finsler length:

  D_k = λ^{(1)}_{k,0} P_0(p_k) + ‖λ^{(1)}_{k,s}‖ P(p_k, λ^{(1)}_{k,s}/‖λ^{(1)}_{k,s}‖) ∈ 𝒟   (2.3)

Here λ_{k,s} is the spatial (non-time) part of the increment. P_0(p) = Q(p) diag(e^{π(p)}) Q(p)ᵀ is a rate per second. P(p, ·) = Σ_r β_r(p, ·) κ_r κ_rᵀ with β_r ≥ 0 erases along learned directions as content moves.

### 2.3 The step (the operation, defined once)

  E_k = exp(−½D_k) · exp(ξ_k) · exp(−½D_k)   (2.4)
  G_k = G_{k−1} E_k   (2.5)
  r_k = Ψ_θ(B_k q_θ(p_k), Ỹ_k ν_θ)   (read)   (2.6)
  Γ_k = −η Π_𝔯(G_kᵀ ∂ℓ_{k+1}/∂G_k)   (lived write; appended to M at key (φ(p_k), d_k) when tick k+1 arrives)   (2.7)

- Γ_k is the lived correction. If it had been in the connection at tick k, it would have lowered the next prediction loss ℓ_{k+1} at first order.
- Π_𝔯 is the orthogonal projection onto 𝔯. It skew-symmetrises the diagonal blocks, keeps C and drops the upper-right block. Check R5 confirms that G_kᵀ ∂ℓ/∂G_k is the gradient with respect to a right perturbation G_k exp(δ).
- The query q_θ(p_k) ∈ V_k is computed from where she is, so the content that is read depends on the current point, the body included.

The prediction loss is

  ℓ_{k+1} = −log q_θ(λ_{k+1} | r_k)   (2.8)

It predicts the **next stretch of path**: its increment (including λ^{(1)}_0, the length of the next tick, so gaps are predicted as durations) and its areas (the order of what happens inside it). q_θ is a learned density. A mixture over increments with a heavy-tailed component on λ_0 is a structural choice (§10).

The **readout** r_k is the only thing the rest of the system sees: face and voice heads, timing, the next layer, and the interface to Claude, which stays out of scope here.

### 2.4 The two levels of change, side by side

| | what it is | how experience changes it | time scale |
|---|---|---|---|
| G (state) | what she holds, in which frame | every stretch acts on it by composition (2.5) | each tick; retained per direction for 1/eigenvalue of P_0 |
| M (lived connection) | how stretches of experience change her | surprise writes a correction keyed by place and direction (2.7) | lives until consolidated |
| θ (slow connection, encoder, read, decoder) | the innate and consolidated law | gradient of Σℓ over corpus and replay (§5) | offline |

### 2.5 Read through her own body, and needs (structural choices)

- **Her own body as the base for the other.** His face and voice blocks of x enter E_θ through her own inverse motor model: the map from her own face and voice coordinates to the features they produce, inverted. So they reach the base in her own body's coordinates.
  - Their 1-form components are tied at initialisation to the components of her own corresponding coordinates (a^θ_{his,j} = a^θ_{own,j} + Δ_j, with Δ_j learned and starting at 0).
  - Consequence: a movement of his face transports her as the same movement of her own face would, until data teach a difference.
  - This is Principle 3 written as a tie in the connection, not as a module.
- **Body variables.** Her innate body variables b enter the base only through learned monotone maps g_i(b_i − b_i*), with g_i(0) = 0. b* is the innate set point (constraint-level, innate).
  - Every effect of a need on her is then the difference between the connection at g(δ) and at g(0).
  - So at satiation that effect is exactly zero: both its spatial part (no increment) and its temporal part (a^θ_0 evaluated at the satiated point).
- **Held conditions act through time.** A condition that is held but not changing produces no spatial increment. It still moves her, through the time component a^θ_0(p) evaluated where she is: "time passes differently here". Changing conditions act through the spatial components.

### 2.6 Composition in depth and over time

- **Over time:** right products (2.5). Without lived writes, a layer's generators depend only on its driving path, so (2.5) is an associative scan: O(log T) depth in training.
- **In depth:** layer ℓ is the same operation, driven by the augmented path X^ℓ = (u, r^{ℓ−1}). The readout of the layer below is itself a path, with increments and areas. This is how the state conditions its own change (need- and expectation-conditioned selection) while each layer stays linear in its state.

  A fully state-dependent variant, a^θ(p, r_{k−1}^{ℓ}) (a nonlinear CDE on P⁺), is admissible at inference, where the computation is sequential anyway. It costs the parallel scan in training. I choose the stacked form (§10, S7).
- **Acts.** Her own output channels are coordinates of the path. Candidate own-segments a are scored by composing them:
  - G_{k+h} = G_k E(a_1) ⋯ E(a_h), with the other channels at their predicted means;
  - the predicted deficit path is read off it.

  π(a | r_k) ∝ q_θ(a | r_k) · exp(−Σ_{t≤h} Σ_i g_i(δ̂_{i,k+t})²).

  At satiation (g = 0) the act is the operation's own prediction of her continuation, and the pull disappears. This is a planning readout of the same algebra (rollouts are products), not a second mechanism. Its objective is the innate satiable deficit, not anything of his.

---

## 3. What it can represent

### 3.1 Containment: input-driven linear recurrences are the time component of a connection evaluated at the input point

Take a token-indexed sequence. Ticks are tokens, λ^{(1)}_0 = 1, the spatial increments are dropped, there are no areas, and M is empty. Then (2.4)–(2.5) reduce to G_k = G_{k−1} exp(−½D) exp(a_0(p_k)) exp(−½D) with p_k the current token. This covers each of the following (checks C1, C1c, R4).

| Model | Setting of the time component |
|---|---|
| Linear attention (Katharopoulos et al. 2020) | Ω = 0, D = 0, C_0 = v_k k_kᵀ. The Hom block is nilpotent, so the products commute and the state is Σ v kᵀ: the abelian, translation-only corner |
| Retention, GLA, Mamba-2 (scalar or diagonal decay) | D_k diagonal, input-dependent. Still abelian on the linear part |
| S4/S5 (LTI) | one fixed generator, a single one-parameter subgroup |
| DeltaNet (Schlag et al. 2021; Yang et al. 2024) | D_k = −log(1−β) kkᵀ (check C1c), C = β v kᵀ. The state [B, I] of (2.5) is DeltaNet's S exactly (C1, R4) |
| Gated DeltaNet | add scalar dissipation |
| DeltaProduct (Siems et al. 2025) | products of such factors inside a tick. In LCT the same effect comes from the rank-2R skew rotations Ω^k, which give eigenvalue pairs at −1 (rotation by π, check C7) without reflections |
| RoPE | Ω^k_0 constant and skew: the abelian development of the time coordinate |
| PaTH (Yang et al. 2025) | the key-frame transport A between two positions, applied to keys. In LCT the frame A is part of the state, and the read B q sees content through it |

So all of them use only a **0-form times dt**: a generator chosen by the current point, multiplied by elapsed ticks. LCT adds three things.
- **Spatial components:** being moved by *how the input changes*, signed. Retracing cancels (check C4).
- **Areas:** the order of what happens inside a tick. A closed loop with zero net increment still acts, as exp(area · [a_i, a_j]) (check R3).
- **A lived half of the connection** (§3.4).

### 3.2 Which group, and which histories it can tell apart

The reversible group exp(𝔯) contains SO(n_k) × SO(n_v). For n ≥ 3 these are non-solvable and contain A₅. With non-commuting learned generators, one layer can in principle track word problems of non-solvable groups. Diagonal models (Mamba, GLA) cannot (Merrill et al. 2024; Grazzi et al.).

What the data teach is **which subalgebra the generators actually span** in each region of the base.
- If the generators near a point commute, that region is abelian: order does not matter there, and only weighted totals do.
- If they span a nilpotent algebra of step s, the state keeps signature terms up to level s: interactions up to order s.
- If they span a semisimple part, order is kept without a bound on the level.

**The algebra is learned per region.** This is the precise sense in which "her state is an element of a learned group".

### 3.3 Path-dependence as curvature

The curvature of the slow half is F_{ij}(p) = ∂_i a_j − ∂_j a_i + [a_i, a_j].
- Where F = 0 on a simply connected region, transport between two points does not depend on the route: the state there is a function of where she is, plus dissipation.
- Where F ≠ 0, a loop that returns to the same base point leaves the holonomy exp(∬F) to leading order. She comes back changed by what lay between.

In the sheaf reading:
- contexts are regions of the base;
- the stalk at a context is her frame there;
- restriction maps are transports;
- F measures how far the "same" context fails to be the same after different routes.

A learned F is a learned map of **where in experience the order of things matters**.

### 3.4 The lived half as second-order memory

There are two memories here.
- The Hom block B is a **first-order** fast memory: *what* she holds. DeltaNet's state is of this kind.
- M is a **second-order** fast memory: *how a kind of stretch changes her*. Its entries are elements of 𝔯 keyed by place and direction. They are read as a 1-form and composed with everything else.

Since a^M ≠ 0 on regions where she was surprised, living adds curvature there: F^M = d a^M + [a^θ, a^M] + [a^M, a^θ] + [a^M, a^M]. **Surprise bends the geometry of her experience where it happened.**

The write (2.7) has two parts, both cheap in factored form because the read is linear in B:
- a rotation of the key frame in the plane of the query q and the retrieved error direction Bᵀg. This is **re-addressing**: the same contents answer to different queries;
- a rank-1 write Ỹᵀ g qᵀ into the Hom block. This is **re-content**.

### 3.5 Reversibility, forgetting and retention

- **Signed part: a group.** Retracing a stretch undoes its rotations and writes (C4).
- **Unsigned part: a semigroup.** Dissipation is paid on length and on time and is never undone. Time is monotone, so nothing in her life is ever retraced exactly.
- **What is irreversible is learned.** The share of a stretch's effect that is irreversible is the share loaded on P_0 and P relative to a.
- **Retention is a rotation.**
  - Content along direction w decays at rate wᵀP_0 w per second.
  - A learned rotation can carry content into slowly dissipating directions (check C6: 1.0 retained against 0.0067).
  - So **what is retained can be learned by living** through M, even though the rates themselves are slow parameters.
  - Power-law forgetting is available as a mixture over the eigen-directions of P_0, whose log-rates span decades.
- **Clocks are content-dependent.** a_0(p) and P_0(p) depend on where she is while time passes. So both "how fast time works on her" and "how fast she forgets" depend on her state and surroundings. A separate learned clock, such as one that runs only in some regions, is a special case: a_0 ≈ 0 outside those regions.

### 3.6 Effective dimensionality

Per head, the state is dim P⁺ ≈ n_k² + n_k n_v + n_v². With n_k = 64 and n_v = 128 that is about 28k numbers. With H = 4 and L = 4 it is about 450k numbers, plus the lived store. A low-dimensional version cannot do the following.
- **Abelian ablation** (Ω ≡ 0: the Mamba or GLA corner). It cannot tell apart orders of the same events beyond weighted totals, it has no holonomy, and it has no re-addressing.
- **n_k ≤ 2 ablation.** so(2) is abelian, so the same loss of order follows.
- **M ≡ 0 ablation.** It cannot change its law by living. It can change only what it holds.

These are ablation predictions stated from the equations, as Principle 5 asks, not results.

---

## 4. Inductive bias, and why it fits an internal state

1. **Experience as change.** States are moved by increments and by elapsed time, not by levels re-presented each tick.
   - This matches the brief's demand for one law across time scales. The same 1-form handles a 30 fps face movement (inside a tick, through areas) and a two-day absence (one tick, through a_0 and P_0).
   - Reparametrisation invariance means only time, a coordinate, counts as speed. Everything else matters through what changed and in what order.
2. **Order and interaction are native.** Non-commutativity carries "A then B differs from B then A" with no position code and no hand-set interaction term.
3. **Reversible content, irreversible forgetting.** Undoing a stretch cancels what it wrote, but not what it made her forget. That asymmetry is an internal-state property worth having as structure, and it is argued, not tuned.
4. **Bounded, stable state.** Every factor is a contraction on the linear part (‖exp(−D)‖ ≤ 1 and exp(𝔯) is orthogonal on the diagonal blocks; check C2). The Hom block's growth is bounded by the write rank and the dissipation (§5.3).
5. **Context is a frame, not a slot.** Rotations of the key frame re-address everything she holds at once. Change of context is a coordinate change of her memory, not a lookup in a context table.
6. **Learning by living lives in the law.** What changes in her over weeks is the geometry: how places and directions of experience act on her. That is the level at which temperament and a relationship would be stored.

---

## 5. How it learns

### 5.1 Objective

There is one objective: the predictive negative log-likelihood of the next stretch of path, ℒ(θ) = Σ_k ℓ_{k+1}.
- Training is on corpus dyads (Seamless, with her channels being one participant's) and then on her own lived replay.
- The prediction covers increments and areas, so it scores *order inside a tick* and *when the next stretch begins* (gap durations).
- Which channel blocks enter ℓ is a mask, and it is the operator's (K4 strictness, §12).
- The act readout (§2.6) uses the same density plus the innate satiable deficit. Nothing of his face or engagement is an objective (Principle 6).

### 5.2 Credit over time

The gradient with respect to the generator at tick s, from the loss at t > s, is

  ∂ℓ_t/∂ξ_s ≈ Π_𝔯( G_sᵀ (∂ℓ_t/∂G_t) T_{s→t}ᵀ ),  T_{s→t} = E_{s+1} ⋯ E_t

This is first order in ξ_s; the dexp correction is dropped. It follows from perturbing E_s → E_s exp(δ), which gives G_t → G_s exp(δ) T_{s→t}. That is, the error cotangent is carried back by the **transpose of the forward transport**.
- On the reversible part, the transpose is the inverse (orthogonal blocks). Credit neither vanishes nor explodes there, which is the unitary-RNN argument of Arjovsky et al. (2016).
- On the dissipative part, credit decays exactly as content does. **What she retains, she can be credited for; what she forgot, she cannot.** This is a consistent bias, not a tuned horizon.
- Training uses the associative scan forward and its adjoint backward. With lived writes on, writes are applied at chunk boundaries (as in TTT's mini-batch inner loop: Sun et al. 2024), sequential across chunks and parallel within them.

### 5.3 Stability

- Every E_k is a contraction on the diagonal blocks.
- For the Hom block, B_k = B_{k−1}e^{−D_k}… + (write). Its norm is bounded by Σ_s ‖C_s‖ times the product of the dissipations since s. That is finite whenever P_0's smallest eigenvalue on the directions written into is positive.
- Directions with exactly zero dissipation are kept by rotations only, with bounded norm. Writes into them accumulate. This is the one unbounded case, and it is a failure mode (§8, F2). Its repair is a floor of e^{π_min} on P_0.
- The lived write (2.7) is a normalised first-order step. It is bounded by η‖Π(Gᵀ∂ℓ)‖ ≤ η‖G‖‖∂ℓ/∂G‖, and its effect is gated by the kernel weight, which the null entry can absorb.
- The store has a budget N. On overflow, or on schedule, **consolidation** runs. θ is trained on replayed lived data with M present as context, and then again with M emptied, so that the slow half absorbs what the lived half carried. This is complementary-learning-systems consolidation (McClelland et al. 1995) in this algebra: the lived 1-form is distilled into the slow 1-form.
- Forgetting of θ over weeks is controlled by replay mixed with corpus data. That is the standard continual-learning answer, not a new one.

---

## 6. Cost

With n_k = 64, n_v = 128, R = 8, H = 4, L = 4, m = 64, q = 32, N = 8192:
- **Tick step:** the exponential of a rank-2R skew is computed on its 2R-dimensional support in O(nR² + R³). The product G·E with E = identity plus low-rank plus Hom costs O(n²R) ≈ 3·10⁵ flops. The lived read is N dot products of size q, plus a factored sum, about 10⁶. Per tick, over all heads and layers: about 10⁷–10⁸ flops. That is negligible on the M1 at 30 Hz.
- **Memory at inference:** the state is about 450k floats. The store is about 16 · 8192 · (2n_k + n_v + q + m + 1) ≈ 4.7·10⁷ floats ≈ 190 MB in fp32 (half that in fp16). The connection networks are a few million parameters. Inside the ~3 GB budget.
- **Training:** a parallel scan over T ticks costs O(T n²R log T) per head-layer, plus the decoder. On Seamless at 10–30 Hz ticks, that is GPU-hours, not GPU-days. The cost profile is similar to DeltaProduct or SLiCE, plus the log-signature preprocessing, which is O(m²) per frame.

---

## 7. Against existing operations (read in the original)

**Softmax attention (Vaswani et al. 2017).**
- Its read is a convex combination of stored value vectors chosen by query–key similarity. Its state is the whole cache. It is permutation-equivariant without a position code, and it composes nothing.
- LCT's state has a fixed size. Order is native. Its retrievals in M are algebra elements, which are **composed** into the state, not averaged into an output.
- LCT cannot match attention's exact recall of an arbitrary old item. Its recall of held content is limited by n_k (as linear attention's is), and M stores corrections, not episodes.
- Attention cannot represent holonomy (a return with a twist) or reversible versus irreversible change, because it has no composition.

**Linear attention.** Exactly the nilpotent Hom corner of 𝔭 (§3.1): abelian, with no forgetting and no frame.

**SSMs.**
- S4 is a one-parameter subgroup driven by time.
- Mamba is an abelian (diagonal) input-selected subgroup, inside TC⁰ on state tracking (Merrill et al. 2024).
- Cirone et al. show that their states are projections of the signature, with diagonal models reaching less of it. LCT is a structured dense linear CDE in their sense, so their expressivity results apply to its slow half.
- What LCT adds: increments and areas as drivers, the 𝔯/𝒟 split, and the lived half.

**Fast-weight and delta-rule memories** (Schmidhuber 1992; Ba et al. 2016; Schlag et al. 2021; DeltaNet; Gated DeltaNet; DeltaProduct; TTT, Sun et al. 2024; Titans, Behrouz et al. 2025).
- DeltaNet's state and transition are a special case (C1). Its fast weights are first-order: they store *what*.
- TTT's inner model is a learned function updated by its own loss. In LCT the inner model updated by its own loss is the **connection**, and its "forward pass" is transport. That is test-time training of the law of state change, not of a memory read.
- I found no prior operation whose fast-written object is a Lie-algebra-valued 1-form read along the path.

**Memory networks and NTM** (Weston et al. 2015; Sukhbaatar et al. 2015; Graves et al. 2014).
- Slot memories with content and location addressing. The NTM's location shift is a circular convolution, an action of the cyclic group on addresses.
- LCT turns this into a learned continuous group acting on a continuous key space. Re-addressing (key-frame rotation) is driven by experience, not emitted by a controller.
- LCT has no discrete slots and no explicit episode store. M is the nearest thing, and it stores transformations.

**Hopfield networks** (Hopfield 1982; Ramsauer et al. 2020).
- Retrieval there is energy descent to stored attractors, with pattern completion and clean-up. LCT's read is one linear map, with no attractor dynamics within a tick and no clean-up.
- Repair, if needed: read B through one modern-Hopfield step. That adds an operation, so I leave it as an option and do not adopt it.
- Hopfield networks have no order and no transport.

**Predictive coding and active inference** (Rao and Ballard 1999; Friston 2010; Smith, Parr and Friston 2019).
- There the state is a posterior, inferred by iterative descent of prediction error, with precisions.
- LCT's state is **transported**, not inferred. Prediction error writes only the lived connection, and LCT carries **no explicit uncertainty**. This is a real gap (§8, F4).
- The field's own repair is the invariant extended Kalman filter on Lie groups (Barrau and Bonnabel 2017). It carries a covariance in the algebra, propagated by the adjoint Ad_{E_k}. That would give LCT precisions in its own geometry, and it is where LCT could meet a filtering design.
- The act readout (§2.6) is control-as-inference in spirit, with the satiable deficit as the only cost.

**The field's own standard operations.**
- **Signature transform** (Lyons 1998; Kidger et al. 2019, deep signatures). A fixed, exponentially large feature map, with no state that experience can change. LCT is a learned low-dimensional development of it (Lou, Li and Ni), plus a lived law.
- **Log-signature RNNs** (Liao et al. 2019) and **Neural RDEs / Log-NCDEs** (Morrill et al. 2021; Walker et al. 2024).
  - Log-signatures of sub-intervals are the input to a recurrent net or a log-ODE step. Log-NCDEs use Lie brackets of learned vector fields for the area term, exactly as (2.2) does in the linear case.
  - LCT keeps that step. Its vector fields are linear in the state, which buys scan parallelism and group structure, and it adds the 𝔯/𝒟 split and the lived half.
- **Neural CDEs** (Kidger et al. 2020). A nonlinear CDE with a fixed learned vector field: universal, but not parallel, and its law is frozen after training.
- **Path development networks** (Lou, Li and Ni 2024). A fixed linear map into a matrix Lie algebra, with no point-dependence, no dissipation and no lived writes.
- **SLiCE** (Walker et al. 2025). The closest structural prior. It has structured input-dependent dense transitions that reach maximal linear-CDE expressivity with parallel scan. LCT's slow half is a SLiCE in a specific algebra (block-lower parabolic, reversible plus dissipative split). LCT adds the split's argument, the Finsler dissipation, the 1-form drive and the lived connection.
- **PaTH and LieRE** (Yang et al. 2025; Ostmeier et al. 2024). Data-dependent or Lie-group relative position transforms inside attention. LCT shares the idea that history is a product of transforms applied to keys, but it holds no cache, and its transforms are written by living.
- **Group-equivariant and gauge-equivariant networks** (Cohen and Welling 2016; Cohen et al. 2019).
  - There the group is a **known symmetry of the data** and the network commutes with it. Gauge CNNs use a fixed connection on a fixed manifold.
  - In LCT the group is **the medium of the state**: it is not a symmetry, the connection is learned and lived, and the base manifold is learned.
  - The gauge freedom (G ↦ TGT⁻¹ with q, Ψ adjusted) is a symmetry of the parametrisation only. The readout (2.6) is invariant under it by construction.
- **Sheaf neural networks** (Hansen and Ghrist 2019; Bodnar et al. 2022). Learned restriction maps on a graph, with diffusion by the sheaf Laplacian. LCT's transports are restriction maps on a continuous, learned base, traversed in time rather than diffused.
- **Holographic reduced representations and tensor product representations** (Plate 1995; Smolensky 1990). Binding as multiplication in an abelian group algebra (circular convolution) or as outer products. In LCT binding is non-abelian composition, so bound order is kept.

**Recent holonomy preprints** I found while searching (not read in depth, and not peer-reviewed as far as I could tell):
- an SO(N) recurrent network whose memory is a path-ordered product (arXiv 2601.05240);
- a "parallel transport instead of attention" preprint with a learned low-rank connection (Zenodo 18883346);
- "Gauge-invariant representation holonomy" as a diagnostic (ICLR 2026).

None writes its connection online from prediction error, and none splits signed transport from unsigned dissipation. CCC2 should check them in the original.

**What is new, stated narrowly.**
1. A lived, online-written, Lie-algebra-valued 1-form as the fast memory. Surprise writes curvature at the place and direction of experience. It is second-order, against DeltaNet and TTT.
2. The structural split. Signed 1-form into the reversible subalgebra (so ⊕ so) ⋉ Hom. Unsigned Finsler length into the dissipative cone. The consequences: retrace cancels writes but not forgetting, credit decays exactly as retention, and retention is learnable as rotation.
3. The containment statement: every input-driven linear recurrence is the time component of a point-evaluated connection. LCT adds the spatial components and the areas.
4. Contexts as frames: re-addressing as rotation of the key frame, and holonomy as "coming back changed".

Not new: linear CDEs and their expressivity; log-ODE steps with brackets; Householder and Lie products in sequence models; TTT; consolidation by replay.

---

## 8. Failure modes

- **F1. Rotation aliasing over long gaps.** Over a gap of Δτ = 10 h, a time generator with ‖Ω_0‖ tuned for seconds rotates by a huge angle. The state after the gap is then a near-random function of the exact gap length.
  - Partial cure: Ω_0(p) is evaluated at the gap's own midpoint (an absent or quiet point), where it can learn to be small.
  - Still a risk for long gaps spent present but quiet.
  - Repair: bound the time component's spectrum by a learned function of Δτ. A cleaner repair is a learned monotone time warp u⁰ = ψ_θ(τ) per head. Both are argued constants (§10).
  - A learned slow rotation with a daily period is an expressivity, not a bug (illustration, §9).
- **F2. Undissipated accumulation.** See §5.3. Repair: a rate floor.
- **F3. Store growth and interference in M.** Corrections at nearby keys with conflicting directions cancel or interfere. The linear kernel in direction makes passing at right angles invisible to an entry. Repair: consolidation; a learned per-entry decay folded into w_s (one more learned field); and a direction pairing with its own learned metric.
- **F4. No uncertainty.** The state carries no precision, so equally confident transport follows thin and thick evidence. This is the main gap against predictive coding and the CA/CB line. Repair: the invariant-EKF covariance in 𝔯 (§7).
- **F5. Gauge and identifiability.** Only gauge-invariant quantities are meaningful. Interpretability tools must read class functions (traces of holonomies), not raw entries.
- **F6. Increment-driven blindness to levels.** A level held from the start of a session moves her only through a_0(p). If the encoder flattens it, it is invisible. Mitigation: p includes the absolute point, not only increments.
- **F7. The planning readout is short-horizon and myopic.** Rollouts compose predicted means, so tail risks are unscored.
- **F8. Depth for conditioning.** One layer cannot select by its own state (it is linear in G). Need- and expectation-conditioned selection requires L ≥ 2. If the stacked form proves too weak, the nonlinear variant gives up parallel training.

---

## 9. What breadth could emerge (illustrations, not parts)

Each item below is an *illustration* of what the operation could come to do after learning. None of it is a term, slot or prior of the mechanism.

- *Illustration:* the same two exchanges in the opposite order leave different states, through non-commuting generators and the area term. A warm remark after a sharp one need not land like a sharp one after a warm one.
- *Illustration:* she returns to a topic after a detour through a high-curvature region, with every channel back at its earlier value, and addresses her memories of that topic differently (holonomy as a key-frame rotation).
- *Illustration:* a rise in arousal that is exactly reversed leaves little trace except what it made her forget, because retrace cancels but dissipation does not.
- *Illustration:* an unmet body need, held steady, slowly rotates and writes her state through the time component. At satiation that influence is exactly zero.
- *Illustration:* where she was repeatedly surprised (a person's particular way of pausing, say), the lived connection acquires corrections. The next pass through that place moves her differently before any outcome is seen. That is learning by living, stored as geometry.
- *Illustration:* his smile, read through her own motor coordinates, moves her as her own smile would (tied components), so mirroring may emerge. Learned departures Δ_j could make his smile act differently from hers.
- *Illustration:* a slow learned rotation in a_0 with a period of about a day, from data that has one.
- *Illustration:* readouts that a probe would call valence or arousal are class functions of G (traces of transports). They are not set anywhere.

---

## 10. Constants by class

| Constant | Class | Argument or note |
|---|---|---|
| E_θ, a^θ_j networks (U, V, c, k), Q, π(·), β, κ, q_θ, ν_θ, Ψ_θ, φ, decoder density q_θ | learned | — |
| η (lived write rate, per head), null-entry logit | learned (meta-learned through the outer loss, as TTT learns its inner step size) | — |
| g_i (deficit maps) | learned, monotone, g_i(0) = 0 | the zero is structural (S9) |
| Δ_j (his-versus-own departures) | learned, initialised at 0 | the tie is structural (S8) |
| b* | innate (constraint-level) | body set points are innate per the brief |
| optimiser, learning rates, chunk length, N, consolidation schedule, init spread of log-rates π | learning hyperparameters | — |
| ε in d_s | learning hyperparameter (numerical) | — |
| S1: right composition on a block-lower parabolic algebra (key/value fibre) | structural | It is the smallest algebra containing the fast-weight memories (C1, R4) and frame rotations, and it is closed under bracket (R1) |
| S2: the split into signed 𝔯 (group) and unsigned 𝒟 (semigroup) | structural | Retrace should undo content but not forgetting. It also guarantees contraction (C2) and keeps brackets inside 𝔯 (R1) |
| S3: world time as a raw base coordinate | structural | Gaps become one tick, and time's effect is learned through a_0(p), P_0(p). A warp ψ_θ is the F1 repair |
| S4: log-signature depth 2 | structural | Depth 2 is the first level carrying order (areas). Deeper order comes from composition across ticks. Log-ODE error is third order in tick size (R2) |
| S5: dissipation positively 1-homogeneous in the increment (Finsler) | structural | This is reparametrisation invariance for the irreversible part, mirroring the 1-form's |
| S6: tick length while channels move | structural or hyperparameter | It must be short against the connection's variation for (2.2) to hold |
| S7: stacked layers driven by (u, r^{ℓ−1}) instead of a nonlinear CDE | structural | Keeps scan parallelism. The cost is F8 |
| S8: his channels in her own motor coordinates, with tied 1-form components | structural | Principle 3 |
| S9: body enters only through g(δ) with g(0) = 0 | structural | Principle 6 and the satiation property carried over from IS-9 |
| S10: rank R, n_k, n_v, H, L, q, m | structural (size) | Effective dimensionality, §3.6 |
| S11: a kernel read over M with a null entry; linear pairing in direction | structural | The linear pairing is what makes a^M a 1-form. The null entry lets an unfamiliar place retrieve nothing |
| S12: decoder family (mixture with a heavy-tailed gap component) | structural | Gaps range over seconds to days |

No constant names a situation or a behaviour. The only innate numbers are the body set points and the innate inverse motor model, both of which the brief places as innate.

---

## 11. Closeness to the evidential mobility flow (CA/CB)

I end close to it in one respect, and I say so. The linear block of my generator, Ω − D, is a skew-minus-PSD split. That is the port-Hamiltonian (J − R) form that CB1's skew flow (J − R)∇E carries. Both designs also contain DeltaNet, GLA and S4 as settings.

What this field adds:
- **Composition as the state law.** The state is a product, not a flow on items. Order, areas and holonomy are carried natively, and non-solvable group tracking comes with them.
- **Signed increments.** Retrace gives the inverse, and the reversible/irreversible split is by sign, not by a Fisher metric.
- **A lived law of change.** The connection's fast half is written by surprise. That is second-order, where CB1's items are first-order evidence.

What it lacks, which the CA/CB line has:
- probabilistic semantics: evidence counts, precisions, Bayes as the default step size (F4);
- clocks with posteriors. Mine are point-dependent generators.

The invariant-EKF repair (F4) is where the two could meet. I do not join them here.

---

## 12. Where the operation leaves room for the operator's switches (neutral reading; none decided)

| Switch | Where |
|---|---|
| `own.time` | a_0(p) and P_0(p) at the points she occupies in a gap: whether time alone rotates or writes her, and how fast it dissipates. Also the gap density in q_θ |
| `ache.ages` | whether a held deficit's influence, through a_0 at g(δ) ≠ 0, keeps rotating her or saturates. This depends on whether the time-component generators at deficit points are learned to be bounded |
| `mourn.drains` | P_0 at the absent point, versus rotation of content into protected directions (retention as rotation, §3.5) |
| `detach`, `letgo.operator` | whether entries of M keyed by one person's identity cues may be overwritten, decayed or consolidated away, and whether consolidation may remove them from θ |
| `hostile.binds`, `bond.any` | the innate deficit maps g_i and set points, and the tie of his channels to her own body (S8) |
| `L27`, `protest.valued` | the act readout scores only her own predicted deficits. Whether her outputs are valued by their effect on him is not in the operation |
| K4 strictness | the channel mask in ℓ (2.8), and therefore in the lived writes (2.7): whether his face blocks may be prediction targets that write the connection, or are conditioning only |

---

## 13. Identity checks (in /tmp/claude-0/cc5/; no experiments)

| Check | What it confirms | Result |
|---|---|---|
| C1 | DeltaNet's update equals right composition in the block-lower group | 4e-16 |
| C1b | Chunked products equal the sequential product (scan validity) | 1e-16 |
| C1c | log(I − βkkᵀ) = log(1−β)kkᵀ (DeltaNet's transition is dissipation in 𝒟) | 3e-16 |
| C2 | ‖exp(S − P)‖₂ ≤ 1 for S skew and P ≽ 0 | 0.94, 0.97, 0.99 |
| C3, R2 | The depth-2 log-ODE with the Lévy-area bracket reduces the step error by about 15–70× | as stated |
| C4 | Out-and-back under a 1-form gives the identity | 1e-16 |
| C5, R5 | The gradient with respect to a left or right group perturbation is e Gᵀ or Gᵀ e | ratios 1.000002, 0.999998 |
| C6 | Rotation into a protected direction keeps content (1.0 against 0.0067) | as stated |
| C7 | Rotation by π gives an eigenvalue pair at −1 | as stated |
| R1 | 𝔯 is closed under bracket | 0 |
| R3 | A zero-increment loop gives holonomy ≈ exp(area · [a_i, a_j]) | 3e-3 deviation from I; 9e-5 from prediction |
| R4 | The read B k after one write equals βv | exact |

---

## 14. Sources (primary; the ones marked * were confirmed by search this round)

- Chen, K.-T. (1957). Integration of paths, geometric invariants and a generalized Baker–Hausdorff formula. Annals of Mathematics.
- Lyons, T. (1998). Differential equations driven by rough signals. Rev. Mat. Iberoamericana.
- * Lou, H., Li, S., Ni, H. Path Development Network with Finite-dimensional Lie Group Representation. TMLR 2024; arXiv:2204.00740.
- * Cirone, N. M., Orvieto, A., Walker, B., Salvi, C., Lyons, T. Theoretical Foundations of Deep Selective State-Space Models. NeurIPS 2024; arXiv:2402.19047.
- * Walker, B., Yang, L., Cirone, N. M., Salvi, C., Lyons, T. Structured Linear CDEs: Maximally Expressive and Parallel-in-Time Sequence Models. NeurIPS 2025; arXiv:2505.17761.
- * Siems, J., Carstensen, T., Zela, A., Hutter, F., Pontil, M., Grazzi, R. DeltaProduct: Improving State-Tracking in Linear RNNs via Householder Products. NeurIPS 2025; arXiv:2502.10297.
- * Yang, S., Shen, Y., Wen, K., et al. PaTH Attention: Position Encoding via Accumulating Householder Transformations. NeurIPS 2025; arXiv:2505.16381.
- Merrill, W., Petty, J., Sabharwal, A. The Illusion of State in State-Space Models. ICML 2024.
- Grazzi, R., Siems, J., et al. Unlocking State-Tracking in Linear RNNs Through Negative Eigenvalues. ICLR 2025.
- Kidger, P., Morrill, J., Foster, J., Lyons, T. Neural Controlled Differential Equations for Irregular Time Series. NeurIPS 2020.
- Morrill, J., Salvi, C., Kidger, P., Foster, J. Neural Rough Differential Equations for Long Time Series. ICML 2021.
- Walker, B., McLeod, A. D., Qin, T., Cheng, Y., Li, H., Lyons, T. Log Neural Controlled Differential Equations. ICML 2024.
- Liao, S., Lyons, T., Yang, W., Ni, H. Learning stochastic differential equations using RNN with log signature features. 2019.
- Kidger, P., Bonnier, P., Perez Arribas, I., Salvi, C., Lyons, T. Deep Signature Transforms. NeurIPS 2019.
- Vaswani et al. 2017; Katharopoulos et al. 2020; Schlag, Irie, Schmidhuber 2021; Yang et al. 2024 (parallel DeltaNet); Sun et al. 2024 (TTT); Behrouz et al. 2025 (Titans); Gu et al. 2022 (S4); Gu and Dao 2023 (Mamba).
- Weston, Chopra, Bordes 2015; Sukhbaatar et al. 2015; Graves, Wayne, Danihelka 2014; Hopfield 1982; Ramsauer et al. 2020; Rao and Ballard 1999; Friston 2010; Smith, Parr, Friston 2019.
- Arjovsky, Shah, Bengio 2016 (unitary RNNs). Barrau and Bonnabel 2017 (the invariant extended Kalman filter). McClelland, McNaughton, O'Reilly 1995.
- Cohen and Welling 2016; Cohen, Weiler, Kicanaoglu, Welling 2019 (gauge-equivariant CNNs); Ostmeier et al. 2024 (LieRE); Hansen and Ghrist 2019; Bodnar et al. 2022; Plate 1995; Smolensky 1990.
- * Found but not read in depth: arXiv:2601.05240 (SO(N) holonomy RNN); Zenodo 18883346 (parallel-transport preprint); arXiv:2601.21653 (representation holonomy, ICLR 2026).
