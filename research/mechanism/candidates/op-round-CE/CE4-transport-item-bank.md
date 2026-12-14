# CE4: Estimated transport as the latent of an item (a bank of lived connections)

Designer CE4, round CE (deepening), 2026-12-14. Slot (00-brief.md): **estimated transport repaired, as the latent of an item.** Parent: CD4 (estimated transport). Borrowed: CD2's Proposition G (forgetting by congruence) and CD2's tempering-only salience.

**What binds this design.**
- problem-core-operation.md (one general operation; nothing named; no validation);
- this round's 00-brief.md;
- brief.md (Goal, Long-term goal, Principles);
- CD4, CD2 §3.1 and §3.8, and the three round-CD critiques (CCD1 mathematics, CCD2 originality, CCD3 principles); Report 80.

I worked without seeing the other CE designers.

**No validation was run.** No simulation, scripted partner, gate or benchmark. Eight identity checks of equations (C1–C8, §14) are in /tmp/claude-0/ce4/checks.py.

---

## 0. The operation in one paragraph

**The state.** Per head, a small bank of items j = 1..N. Each item is one hypothesis about how experience acts on her. It carries:
- a transport state G_j = [[A_j, 0], [B_j, Ỹ_j]] (key frame, value frame, and content between them), as in CD4;
- a matrix-normal posterior 𝓜_j over the **lived half of its own connection**;
- a mass n̄_j and a responsibility r_j.

**How experience acts.** Every stretch of experience acts on every item's state by right multiplication with that item's transport E_{k,j} = R_{k,j} J_{k,j}:
- R: a rotation of the two frames, driven by what reverses when the path reverses (spatial increments and spatial areas), plus a rotation driven by elapsed time, which never reverses;
- J: the exact flow of a write-and-erase on the content, driven by unsigned quantities (warped time and path length).

**How living writes.** Each item's lived connection is a Bayesian regression of corrections to its own generator on place ⊗ stretch features. The write is a Kalman step whose precision is the exact inverse of a **Kronecker sum** (prior plus evidence). The evidence is degree-one in the weights, and the weights are responsibility × salience ≤ 1. Forgetting is a congruence of the evidence by a contraction, so it never adds certainty.

**How the bank selects.** Items compete by their one-step predictive likelihood, which includes each item's own epistemic variance. A new item forks from the present state with an untested law. An item that has lost weight keeps its state, and keeps being transported by its own law, so it can come back.

**Reading him, and acting.** Both are reads, never writes:
- **The self-read** runs her own transports on his movements, placed on her own coordinates. It asks two things: which of my laws his movement looks like, and where I would be had I moved so.
- **The act** is an intervention. Her candidate command enters the law of change as an input. Item weights are never updated by a candidate act.

**One sentence.** *Attention retrieves vectors and sums them. This operation keeps several competing laws of composition, composes each along lived experience, and weighs them by how well each, with the certainty it has earned, predicts what comes next.*

---

## 1. Every serious objection against CD4, and where it is answered

| # | Objection (critic) | Answer here |
|---|---|---|
| 1 | P2's "frames return exactly" fails when time drives the rotation (CCD1 S1) | §4, P2′. Drives are split three ways: spatial-odd, time-driven, unsigned. Frames return to the **time-only rotation**, up to a Trotter error bounded by the commutators of time with space (C5, C5b). Time–space areas are moved out of "odd". P1 is restated with time-driven factors included |
| 2a | Double accumulation of both Kronecker factors: precision grows like k log k (CCD1 S2a) | §2.5. The precision is Λ_0 + Ḡ ⊗ X: Ḡ is a weighted **average** of the observation information and X a **sum** of feature outer products. It is inverted exactly through generalised eigenbases (C1). It is degree one in the weights, and the F11 case gives ratio 1 at every k (C2) |
| 2b | Forgetting (2.10) was a similarity and could raise information (CCD1 S2b) | §2.6. Prop. G′: X⁻ = X^{1/2}VΓ²VᵀX^{1/2} with V orthonormal and Γ² ⪯ I. It is Loewner-decreasing for **every** V and θ (C3), and it leaves the null space untouched (C3b). The canonical analysis only chooses V. The certainty statement does not depend on it |
| 2c | Salience w ≥ 1 inflates evidence (CCD1 S2c; CCD3 S2) | §2.5. CD2's tempering form, π^w ≤ 1, equal to 1 at satiation. The write weight is r_j π^w ≤ 1 |
| 3 | The exact write-and-erase factor is EFLA (Dec 2025); Gated DeltaNet-2 decouples erase and write (CCD2 S1) | §5.1, from the primary sources. CD4's novelty claim 3 is **dropped**. EFLA is the rank-one, unfloored, timeless corner of (2.4) (C6). Gated EFLA is the case of an input-dependent floor. Gated DeltaNet-2 is a discrete one-step minimiser with a **non-symmetric** erase, whose norm can exceed 1 (C7). What remains here is stated narrowly |
| 4 | Reading him is contagion only; nothing inverts her model (CCD3 S1) | §2.9. The self-read has two parts. (i) An inversion: responsibilities over **her own laws** given his movements on her coordinates. (ii) A counterfactual transport: her present state carried by his recent movements under her own law, kept on a sliding window by an associative two-stack aggregator. Prop. S: nothing of either is ever written |
| 5 | Unimodal state (CCD3 S3; CD4 F5; CCD2's CE4 slot) | The design's slot: the bank (§2.7). Two incompatible readings are two items. Prop. M: the posterior must be earned for the bank's competition to be fair. P7′ gives the holonomy variance on the mixture |
| minor | CCD1 m1 (bounded lived write), m2 (P5 labels), m3 (Lipschitz condition for L ≥ 2), m4 (gap linearisation); CCD2 m1 (finite width), m2 (Lie-SSMs), m3 (delta method, decoupled EKF); CCD3 m1 (innate γ), m2 (ambiguity aversion), m3 (δ_min and c_θ at switches), m4 (his predicted means) | m1: radial squash, P3 for every θ (C8). m2: §5.2 labels. m3: §4 P3. m4: iterated (Gauss–Newton) Kalman step on gap ticks (§2.5). CCD2 m1: §5.2. m2 and m3: §9. CCD3 m1: §2.10, a calibrated horizon measure (the debt is reduced, not retired). m2: §2.10, ambiguity aversion derived as the open-loop Bayes score; the dual-control score values information. m3: §13. m4: §2.10 |
| seam | The act must be causal, not evidential (CCD3 §8.1; Report 80) | §2.10, Prop. A. Her command enters as a regressor of the law of change. Responsibilities are frozen against the candidate. The back-door condition is stated |

---

## 2. The operation

### 2.1 Objects and shapes

| Object | Space | Notes |
|---|---|---|
| raw channels x(τ) | ℝ^d | her body b, her own face/voice and efference a, his face/voice (read through her inverse motor model onto her own coordinates), word embeddings, availability masks |
| base path u(τ) = (u⁰, E_θ(x(τ))) | ℝ^{1+m} | E_θ is causal and frame-instantaneous. u⁰ is warped time |
| tick k | [τ_{k−1}, τ_k] | a gap is one tick (structural) |
| warped time c_k | ℝ_{≥0} | in session c_k = c_θ(Δτ_k); on an off-interval c_k = c^off(Δτ_k) (§13) |
| stretch summary λ_k = (c_k, λ^s_k, λ^{ss}_k, λ^{ts}_k) | ℝ ⊕ ℝ^m ⊕ Λ²ℝ^m ⊕ ℝ^m | spatial increment; space–space Lévy areas; time–space areas |
| length ℓ_k = ‖Π_ℓλ^s_k‖; direction λ̂_k | ℝ_{≥0}; S^{m_ℓ−1} | a learned Finsler length |
| base point p_k | ℝ^{1+m} ⊕ ℝ^r | the tick midpoint, plus the layer below's readout |
| fibre V = V_k ⊕ V_v | ℝ^{n_k} ⊕ ℝ^{n_v} | |
| item state G_{k,j} | A ∈ contractions of V_k; Ỹ ∈ SO(n_v); B ∈ Hom(V_k, V_v) | one per item |
| lived posterior 𝓜_j = (Θ̂_j, X_j, Ḡ_j, W_j, moment window Σ_j) | Θ̂ ∈ ℝ^{g×f}; X ∈ Sym⁺(f); Ḡ ∈ Sym⁺(g); W ≥ 0 | §2.5–2.6 |
| mass and responsibility | n̄_j ≥ 0; r_{k,j} ∈ [0, 1], Σ_j r = 1 | §2.7 |
| epistemic tangents Ġ^{(i)}_{k,j}, i ≤ r_e | tangents of G_j | as in CD4 (2.11) |

There are H heads per layer and L layers. Each head holds its own bank. The slow connection is shared by the items of a head. Only the lived half, the state and the posterior are per item.

### 2.2 The connection: three drive classes

The generator of a tick lies in the parabolic algebra 𝔭 = {[[X, 0], [C, Y]]}. CD4 split it in two by parity. CCD1 S1 showed that time-driven terms are odd in form but never reversed. So the split here has **three classes**, by how each drive behaves when the spatial path is retraced while time runs forward.

| Class | Drives | Flips on spatial retrace? | Algebra | Acts on |
|---|---|---|---|---|
| **spatial-odd** X | λ^s, λ^{ss} | yes, exactly | 𝔯 = so(n_k) ⊕ so(n_v) | frames |
| **time-driven** T | c (slow a_0 and the lived time column), λ^{ts} | no | 𝔯 | frames |
| **unsigned** 𝔚 | c, ℓ | no (never negative) | 𝒲 = {[[−P, 0], [C, 0]] : P = Pᵀ ⪰ δ_min I} | content |

Time–space areas sit in T. Under joint reversal of time and space they are odd. Under spatial retrace with time forward they are not, so they are no longer claimed as reversible (CCD1 S1).

**Slow connection (shared).**

  X^θ_k = Σ_{j≥1} λ^s_{k,j} a^θ_j(p_k) + Σ_{i<j} λ^{ss}_{k,ij}[a_i, a_j](p_k)
  T^θ_k = c_k a^θ_0(p_k) + Σ_j λ^{ts}_{k,j} [a^θ_0, a_j](p_k)
  𝔚^θ_k = c_k 𝔴_0(p_k) + ℓ_k 𝔴_s(p_k, λ̂_k)

with P_0 and P_s as in CD4, both ⪰ δ_min I, and the slow content write C^θ(·) = c̄_s tanh-squashed (radially, as in (2.4b)).

**Lived connection (per item).** As CD4 (2.1)–(2.2), with three masked row blocks of Θ_j:
- the X-rows read σ^X = Π_σλ^s;
- the T-rows read σ^T = (c, Π'_σλ^{ts});
- the 𝒲-rows read σ^𝒲 = (c, ℓ, ℓχ(λ̂)).

  z_{k,j} = Θ_j x_k,  x_k = φ(p_k) ⊗ σ(λ_k) ∈ ℝ^f   (2.1)

The X-rows are a genuine 1-form in the spatial increment (CD4 §2.2). The lived content correction δC is radially squashed:

  δC_{k,j} ← δC · tanh(‖δC‖_F / c̄_ℓ) / (‖δC‖_F / c̄_ℓ)   (2.4b)

So ‖C_{k,j}‖ ≤ c̄ := c̄_s + c̄_ℓ for every θ and every Θ (CCD1 m1; check C8).

### 2.3 The step (the operation, defined once)

For each item j, with a_i := a^θ_i + α^{M_j}_i:

  R_{k,j} = exp(X_{k,j} + T_{k,j}) ∈ SO(n_k) × SO(n_v)   (2.3)
  J_{k,j} = exp(𝔚_{k,j}) = [[e^{−M}, 0], [C φ(M), I]],  M = s_k P,  φ(M) = M^{−1}(I − e^{−M}),  s_k = c_k + ℓ_k   (2.4)
  G_{k,j} = G_{k−1,j} R_{k,j} J_{k,j}   (2.5)

**Read and predict, per item.**

  r_{k,j} = Ψ_θ(B_{k,j} q_θ(p_k), Ỹ_{k,j}ν_θ, A_{k,j}ν′_θ),  q_θ(o_{k+1} | r_{k,j}, V^epi_{k,j})   (2.6)

- o_{k+1} are raw next-tick channel increments and log Δτ_{k+1} (CD4 §7.1, kept).
- **The item's predictive includes its epistemic variance:** S_{k+1,j} = S^ale_{k+1,j} + H_{k,j} Σ^Θ_j H_{k,j}ᵀ, where Σ^Θ_j is the posterior covariance of the lived correction for this tick. This is the marginal (Bayesian) one-step predictive, not the plug-in.

### 2.4 Order of one tick (per head)

1. Observe the stretch: λ_k, ℓ_k, p_k, x_k.
2. Transport every item: (2.3)–(2.5), with the posterior mean Θ̂_j. Propagate tangents.
3. Read and predict per item (2.6). Form the mixture predictive Σ_j r⁻_{k+1,j} q_j.
4. Reads that are never written: the self-read (§2.9) and the mixture reads (§2.8).
5. Act (§2.10). The emitted command becomes part of the next tick's base path.
6. When o_{k+1} arrives: responsibilities (§2.7); then each item's lived write (§2.5) with weight w_{k,j} = r_{k,j} π^w_k.
7. Every k_s ticks: forgetting (§2.6), birth and pruning (§2.7).

### 2.5 The lived write: exact Kronecker-sum precision, weights ≤ 1

**Observation model (per item).** e_{k+1,j} = o_{k+1} − μ_{k+1,j}. Here H_{k,j} = ∂μ_{k+1,j}/∂z, by forward mode through one step, the squash included. Then

  e_{k+1,j} = H_{k,j}(Θ_j − Θ̂_j)x_k + ε,  ε ~ N(0, S^ale_{k+1,j}/w_{k,j}),  w_{k,j} = r_{k,j} π^w_k ∈ [0, 1]   (2.7)

**Salience, tempering only (CCD1 S2c, CCD3 S2).** From CD2 §3.8:

  π^w_k = 1 − (1 − π_θ(ζ_k))(1 − e^{−‖Ω_k‖}),  ζ_k = ‖Ω_k^{1/2} J^b_k‖   (2.7a)

- Ω_k = diag(g_θ(|b_k − b*| ⊘ σ_b)) is the deficit precision, with g_θ(0) = 0.
- J^b_k is the sensitivity of the horizon-predicted body to the lived correction: how much this tick's law bears on the need.
- π_θ ∈ (0, 1] is learned. At satiation π^w = 1 exactly.
- With a deficit, what does not bear on the need is doubted. Nothing is ever counted more than once.

**The posterior.** For vec Θ (row-major), the precision is a **Kronecker sum**, not a Kronecker product:

  Λ_j = Λ_{g,0} ⊗ Λ_{x,0} + Ḡ_j ⊗ X_j   (2.8)
  X_j ← X_j + w x_k x_kᵀ,  W_j ← W_j + w,  Ḡ_j ← Ḡ_j + (w/W_j)(H_kᵀ(S^ale)^{−1}H_k − Ḡ_j)   (2.8′)

- X_j is a **sum** over ticks: the feature evidence.
- Ḡ_j is a weighted **average**: the typical observation information per unit of evidence.
- This is K-FAC's expectation-factorisation (Martens and Grosse 2015, §3), E[G ⊗ xxᵀ] ≈ E[G] ⊗ E[xxᵀ], with the evidence counted once (CCD1's repair of S2a).

**The mean step.** Solve the generalised eigenproblems Ḡq = d_gΛ_{g,0}q and Xq = d_xΛ_{x,0}q, with eigenvector matrices Q_g, Q_x normalised so that Q_gᵀΛ_{g,0}Q_g = I and Q_xᵀΛ_{x,0}Q_x = I. Then Λ_j^{−1} acts on a g × f matrix M as

  Λ_j^{−1}[M] = Q_g [ (Q_gᵀ M Q_x) ⊘ (𝟙𝟙ᵀ + d_g d_xᵀ) ] Q_xᵀ   (2.9a)
  Θ̂_j ← Θ̂_j + w_{k,j} Λ_j^{−1}[ H_kᵀ(S^ale)^{−1} e_{k+1,j} x_kᵀ ]   (2.9)

(2.9a) is exact for (2.8) (check C1, error 6·10⁻¹⁶). This exact inversion of a sum of two Kronecker products through generalised eigenbases is the device behind K-FAC's damping and the Kronecker-factored eigenbasis (George et al. 2018). The step is the online natural-gradient / EKF step of Ollivier (2018), with this covariance.

**Gap ticks (CCD1 m4).** On a tick with Δτ above the in-session range, the one-step Jacobian of a day-long transport is a linearisation far from its range. The write then uses the **iterated** EKF: two or three Gauss–Newton relinearisations of μ_{k+1,j} about the updated Θ̂ (Bell and Cathey 1993). Whether gap ticks write at all is a place at `own.time` (§13).

**Proposition E (earned evidence).** For every θ and every experience:
- (a) **Degree one.** Scaling all weights by κ scales Ḡ ⊗ X by κ. So doubling the evidence doubles the information. In CD4's F11 case (H = S = x = 1) the precision is λ_0 + k exactly at every k (check C2, ratio 1.000 at k = 1 to 1000; CD4 had 7.49 at k = 1000).
- (b) **Exactness.** When H_kᵀS⁻¹H_k is constant, or when x_k is constant up to scale, Ḡ ⊗ X equals the exact evidence Σ_k w_k H_kᵀS⁻¹H_k ⊗ x_kx_kᵀ, and (2.8)–(2.9) are RLS.
- (c) **The residual, exactly.** If H_kᵀS⁻¹H_k = a_k I, then tr(exact) − tr(Ḡ ⊗ X) = W · Cov_w(a_k, g‖x_k‖²) (check C4). The factorisation overstates information exactly when ticks that are informative about the law tend to have small features. It understates it when they have large ones. This is the whole price of the factorisation, and it can be monitored.
- (d) **Count earned.** W_j = Σ_k r_{k,j}π^w_k ≤ Σ_k r_{k,j} ≤ k.

*Plain reading.* Precision now grows as evidence does, and the only approximation is the separation of "how informative a tick was" from "where it happened".

### 2.6 Forgetting: CD2's Proposition G, in the evidence's own metric

**Canonical directions.** Each item keeps a window of uncentred second moments of its own regression pairs (x_k, z*_k), with the same weights w and a window rate ρ_s. Here z*_k is the Gauss–Newton correction that would have explained tick k (CD4 §2.6):

  S_xx, S_zx, S_zz  →  S_zz^{−1/2} S_zx S_xx^{−1/2} = U diag(s) Vᵀ,  s ∈ [0, 1]

**Why uncentred.** A lived correction to a 1-form must vanish on a stretch of zero length. The regression therefore has no intercept. For a regression without intercept the uncentred moments *are* the regression's moments, and centring would add an intercept that breaks the 1-form property. This replaces CD4's centring, which created the mismatch CCD1 F12 exploited.

**The direction basis in the evidence's metric.** Let a_i = S_xx^{−1/2}v_i be the canonical feature weights, in order of decreasing s_i. Orthonormalise the vectors X^{1/2}a_i (Gram–Schmidt in that order) and complete the basis. Call the result V̂. Then

  X⁻ = X^{1/2} V̂ Γ² V̂ᵀ X^{1/2},  Γ² = diag(e^{−q_θ(s_i)Δ_s}) on the canonical span, e^{−q_θ(0)Δ_s} on its complement;  W⁻ = e^{−q_θ(0)Δ_s}W;  Ḡ unchanged;  Θ̂ unchanged   (2.10)

**Proposition G′ (forgetting only loses information).** For every θ, every V̂ orthonormal and every Γ² ⪯ I:
- (a) X⁻ ⪯ X, hence Λ⁻ = Λ_0 + Ḡ ⊗ X⁻ ⪯ Λ. Ḡ ⪰ 0, and A ⊗ · preserves the Loewner order for A ⪰ 0.
- (b) X⁻ ⪰ 0 and Λ⁻ ⪰ Λ_0. The null space of X is untouched (check C3b, 5·10⁻¹⁶). Information is forgotten only where it was gained, which is SIFt-RLS's property (Lai and Bernstein 2024), here with no extra mechanism.
- (c) When S_xx ∝ X, V̂ is exactly the canonical basis.

*Proof of (a).* Γ² ⪯ I and V̂ orthogonal give V̂Γ²V̂ᵀ ⪯ I. A congruence by X^{1/2} preserves the order. ∎ (Check C3: minimum eigenvalue of X − X⁻ over 2000 random draws is ≥ 0.)

The canonical analysis only chooses *which* directions lose evidence first: q_θ(s) learned, so whether lawful directions are protected is learned. The certainty statement holds for any choice.

**Corollary (certainty only earned, per item).** For every θ:

  Λ_j(t) ⪯ Λ_0 + Ḡ_j(t) ⊗ Σ_{s≤t} r_{s,j} x_s x_sᵀ.

That is, precision never exceeds the innate prior plus the responsibility-weighted evidence the item has actually seen, up to the factorisation residual of Prop. E(c). Λ_0 = Λ_{g,0} ⊗ Λ_{x,0} is a population constant, not a function of content.

**Epistemic tangents.** As CD4 (2.11), per item, from the leading directions of Λ_j^{−1}. These are available in closed form from (2.9a): the eigenvectors are Q_g e_a ⊗ Q_x e_b, with variances 1/(1 + d_{g,a}d_{x,b}). This is delta-method propagation of parameter uncertainty through the state (CCD2 m3). It is cited as a technique (§9). What is claimed is its use as a read.

### 2.7 The bank: responsibilities, forks and pruning

**Prior weights.** r⁻_{k+1,j} = Σ_i r_{k,i} T_{ij}, where T is a transition among items.
- **Default:** T_{ij} = σ_θδ_{ij} + (1 − σ_θ)n̄_j/Σn̄, a sticky chain with mass-proportional re-entry.
- **Host interface:** any host chain (CE1's ordered chain, CE3's laws under order) can replace T. This design needs from the host only the prior weights r⁻. It gives the host per-item predictive likelihoods, writes and reads.

**Responsibilities.** r_{k+1,j} ∝ r⁻_{k+1,j} q_j(o_{k+1} | r_{k,j}, V^epi_{k,j}). The item's predictive includes its own epistemic variance (2.6).

**No mixing of states (structural, argued).** Items do not exchange or average their G's. GPB-style or IMM mixing would replace each item's state by a weighted mean, and a mean of rotations leaves the group. The real reason, though, is the one the slot asks for: mixing averages contents, and holding two contents apart is the point. The bank is therefore a multiple-model bank without interaction (Magill 1965) under a switching prior. Each item is transported every tick by its own law. So an item that has lost weight is not frozen: its state is the state she would be in now had its law been the right one all along.

**Mass.** n̄_j ← e^{−ϱΔ}n̄_j + r_{k,j}, with ϱ learned.

**Fork (birth).** A null item ∅ competes in every responsibility step:
- **its state** is the state of the leading item ĵ;
- **its law** is the slow half only (Θ = 0), with its predictive widened by the prior epistemic variance H Λ_0^{−1} Hᵀ;
- **its prior weight** is ε_θ (learned).

When r_∅ exceeds r_ĵ over k_s ticks in a row, a new item is instantiated: G_new = G_ĵ, 𝓜_new = prior, n̄_new = r_∅. **A fork shares the present and differs only in its law from now on.** Contents diverge by living, never by fiat.

**Pruning.** Items with n̄_j < n̄_min, and with responsibility below ε_θ for longer than their own mass's half-life, are removed. The pair with the smallest symmetric KL between their predictives is merged when N reaches N_max: the heavier one survives, and its X absorbs the other's X congruently scaled by the light item's weight fraction. Merging keeps Prop. G′ because the merge adds only evidence that was earned.

### 2.8 Reads of the bank

- **Mixture predictive.** Σ_j r⁻_j q_j. Multimodal.
- **Committed read.** The read-out Ψ sees each item's r_{k,j}, together with its responsibility, mass and summaries: log n̄_j, tr Σ^Θ_j, the leading s_j, the class functions of A_j and of recent holonomies, and the self-read outputs (§2.9). It combines them by a learned attention over items, as in CD2's (R5): ρ_k = ⊕_h Σ_j softmax_j(⟨q_h, W f_j⟩ + log r̃_{h,j}) W_{v,h} f_j. Here r̃ is one of r, r^self, r^Ω, chosen per learned query. No summary is privileged by the designer.
- **The need-tilted read (r^Ω).** As CD2 (Ω-read). It is a query, and it never enters (2.8)–(2.9) or the responsibilities. At Ω = 0, r^Ω = r exactly.

### 2.9 The self-read: inversion and counterfactual transport, never written (CCD3 S1)

Principle 3 has two halves:
- perceived features drive her own pathways: the tied transport of CD4 §2.8, kept, so his channels drive the base on her coordinates;
- she infers his state by inverting her own generative mapping. CD4 lacked this half.

Let ũ^←_k be his movement over tick k, placed on her own face and voice coordinates by her inverse motor model. Let x^←_k be the corresponding stretch features, with her own other channels held at their observed values.

**(S-i) Inversion: which of my laws does his movement look like?**

  r^self_{k,j} ∝ r_{k,j} · q_j(ũ^←_{k+1} | r_{k,j}, V^epi_{k,j}) restricted to her own output rows   (2.11)

This is the posterior over her own hypotheses about how experience acts, given his movement taken as if it were her own next movement. It is Yoshida and Man's inversion done in this algebra: the likelihood is her own model, read backwards.

**(S-ii) Counterfactual transport: where would I be had I moved so?**

  G^o_{k,j} = G_{k,j} · Π_{i=k−w+1}^{k} E^←_{i,j},  r^o_{k,j} = Ψ_θ(G^o_{k,j} …)   (2.12)

E^←_{i,j} is item j's transport of tick i with his movement in place of her own, under item j's slow and lived law (Θ̂_j).
- The product over a sliding window of w ticks is maintained by the two-stacks sliding-window aggregator for associative operations (Tangwongsan, Hirzel and Schneider 2015). That costs amortised O(1) group products per tick, not w.
- A few window lengths w ∈ {2^0, …, 2^{m_w}} are kept. The read-out learns which to use.
- Starting from her **present** state makes the read "what I, as I am now, would become under his recent movement".

**Proposition S (the self-read is never written).** 𝓜_j, n̄_j, r_{k,j} and G_{k,j} are measurable functions of her lived ticks: the base path, her emitted commands and the observed o. They are not functions of r^self or r^o, except through the read-out's influence on what she does, which she then lives.
- *Argument.* (2.7)–(2.10) and §2.7 take as inputs only x_k, o_{k+1}, H_k, r_k and π^w_k. None of (2.11)–(2.12) appears in them.
- The self-read reaches the state only by the causal route: it changes her act, and the act's consequences are lived.
- His channels as write targets (K4 i), as transport drives (K4 ii) and as place keys (K4 iii) keep CD4's three separate masks. The self-read is a fourth, independent channel: it is a read only.

**What the self-read infers that tied transport cannot.** Tied transport moves her state by his movement whether or not any of her laws would produce it. (2.11) can say that his movement is unlike anything she does under her currently dominant law but like what she does under another. That is a reading of *his* state in terms of *her* hypotheses. Tied transport has no likelihood, so it cannot rank hypotheses.

### 2.10 The act: an intervention on the law of change (causal)

Her emitted command a is a channel of her own base path (efference). A candidate segment a_{1:h} is scored by **intervening** on it: do(a).

  For each item j: Ĝ_{k+t,j}(a) = G_{k,j} Π_{i≤t} E_{k+i,j}(û_{k+i,j}(a)),
  where û_{k+i,j}(a) has her command channels set to a_i and every other channel (his included) at item j's predictive mean given Ĝ_{k+i−1,j}(a).   (2.13)

  cost_j(a) = Σ_t μ_θ(t) E_{Θ_j}‖g(δ̂_{k+t,j}(a))‖²,  π(a) ∝ q_θ(a | r_k) Σ_j r_{k,j} exp(−cost_j(a))   (2.14)

**Proposition A.**
- **(a) Causal, not evidential.** The weights r_{k,j} are the responsibilities **before** the candidate act. They are never reweighted by how well an item's law "explains" the candidate. The act's effect reaches the score only through each law's transport of the command and through his predicted channels under that law (CCD3 m4: his predicted means come from the item's slow and lived law). An act that would be evidence of relief, but does not cause it under any law, gains nothing.
- **(b) When the lived law estimates the causal effect.** Θ_j is regressed on lived pairs in which her actual command is in the regressor and her state is in the base point p and in G. Her act's effect is therefore back-door-adjusted by her state (as CD2 argues). It is biased exactly when an unobserved common cause drives both her command and the next tick and is not carried by G or p. That is stated, not repaired.
- **(c) Satiation.** At Ω = 0, g(δ) = 0 and π(a) = q_θ(a | r_k): her own predicted continuation, exactly.
- **(d) Commitment.** The draw first picks an item with probability ∝ r_j Z_j(a), then an act within it. As the inverse temperature grows, it is one law's act, never an average of incompatible acts.
- **(e) Bounded (obligation C3).** cost_j ≤ Σ_tμ(t)‖g‖²_max with μ a probability measure, and ‖g‖ is bounded by the bounded body range. Nothing is extensive in what she holds.

**The horizon measure (CCD3 m1).** μ_θ is a mixture of Gamma laws on ticks, a probability measure. It is calibrated, not optimised through the world: its parameters maximise the likelihood of the μ-averaged realised deficit under the act's predictive, with a stop-gradient through the selection (CD1's Prop. 13c device).
- *What this learns:* how far ahead her law predicts her body.
- *What it cannot learn:* how far ahead she *should care*. That would need an outcome objective, which Principle 6 excludes.
- So the debt is reduced, not retired. The innate part is now a hyperprior on μ, not a fixed γ. Its place is in §13.

**Ambiguity aversion, derived (CCD3 m2).** E_Θ‖g‖² = ‖g(δ̂)‖² + tr(J_gV^epiJ_gᵀ) is the posterior expected cost of an **open-loop** plan. Its aversion to untested law is therefore not a disposition chosen by the designer. It is what minimising expected deficit gives when the plan cannot adapt.
- A **closed-loop** (dual-control) score, in which later steps of the plan use the posterior after the plan's own observations, adds the expected value of sample information (Feldbaum 1960–61). That value is never negative and vanishes at satiation. This is the core's own route to curiosity: bounded, need-indexed, and not a separate drive.
- In this algebra the anticipated posterior is cheap. The covariance update along the plan's features does not depend on the unseen observations ((2.8) uses x and H only).
- Its cost is planning depth. It is not on by default here. That is a compute choice, stated.

---

## 3. What it represents

- **Everything CD4 represented, per item:** order by non-commuting frames, non-solvable tracking in SO(n_k), n_k ≥ 3 (with the caps of §5.3), holonomy, irreversible content, retention by rotation, and content-dependent clocks.
- **Competing laws.** Two incompatible readings of the same experience are two items. Each carries the state that its law produces. The bank holds them apart, weighs them by predictive evidence, and lets an out-weighted reading return with its state up to date under its own law.
- **Law with earned certainty.** Each law hardens where tested (P10 of CD4, now with the correct rate 1/n) and forgets by lawfulness without ever gaining certainty.
- **A reading of the other in her own hypotheses** (§2.9).
- **A causal act** that can commit to one law.

---

## 4. Propositions

**P1 (no-go, restated with time-driven factors).** Let a monoid act on the state. Let W(c) be content writes with W(−c) = W(c)^{−1}. Let F be the product of everything that happens between a write and its retrace that the retrace does not undo: forgetting, and the rotation driven by elapsed time. Suppose retrace cancels writes exactly, W(c) F W(−c) = F for all c. Then F W(c) = W(c) F.
- For forgetting this says, as before, that it acts identically on content written before and after it: not causal.
- For a time-driven rotation it says the rotation commutes with every write. On the span that writes reach, the rotation then acts as the identity up to a scalar on each isotypic block. So a time-driven rotation cannot rescue signed content either.

*Derivation.* Right-multiply by W(c). ∎ Content therefore stays on the unsigned side.

**P2′ (return, modulo the time-driven rotation; repairs CCD1 S1).** Out-stretch: R_out = e^{T + X}. Exact spatial retrace with time forward: R_back = e^{T′ − X}. Then

  ‖R_out R_back − e^{T} e^{Ad_{e^X}T′}‖ ≤ ½‖[T, X]‖ + ½‖[T′, X]‖,

using e^X e^{T′} e^{−X} = e^{Ad_{e^X}T′}. *Derivation.* For skew-Hermitian A and B, ‖e^{A+B} − e^Ae^B‖ ≤ ½‖[A, B]‖ (the first-order Trotter bound; Childs et al. 2021). Apply it to both factors, and use that products of orthogonal matrices are isometries. (Checks C5 and C5b: 0 violations over 3000 and 2000 draws.)
- **Plain reading.** Retrace restores spatial addressing. The frames come home to the rotation that time alone drove (the back-stretch's time rotation seen through the out-stretch's spatial frame), up to how much time and space failed to commute on the way.
- **Exact cases.** If T = T′ = 0, return is exact. If T and T′ commute with X (time drives only a block that space does not touch), return is exactly e^{T}e^{T′}.
- **Content.** As CD4 P2: whatever was written or erased while away stays, carried home through the frame it was written in.
- **The statement now true of the equations:** *retrace restores how she addresses things in space. It never restores what she was given, what she lost, or what time did.*

**P3 (invariant ball, for every θ; incremental contraction).** With P ⪰ δ_min I and ‖C‖ ≤ c̄ (now true for every θ and Θ, by (2.4b)):

  ‖B_{k,j}‖ ≤ max(‖B_{0,j}‖, c̄/δ_min) for every item, tick length, gap, rotation and lived law.

- The derivation is CD4's, re-derived by CCD1.
- A forked item inherits a state inside the ball.
- **Hierarchical contraction for L ≥ 2 (CCD1 m3):** the composed system contracts if the base map of layer ℓ is Lipschitz in r^{ℓ−1} with constant L_ℓ, and the induced perturbation of the generators satisfies L_ℓ · ‖∂(X, T, 𝔚)/∂p‖ · c̄/δ_min < 1 − e^{−s δ_min} per tick. This is a condition on learned maps. It is stated, not imposed. A spectral-norm cap on the base map's last layer enforces it.

**P4 (credit).** As CD4, per item: credit to content is non-increasing and decays as retention does. Credit to frames is orthogonally transported. Credit through the responsibilities is a softmax over log-likelihoods, bounded by 1 in each weight.

**P7′ (lived holonomy variance on the mixture).** For a small loop γ and item j, CD4 P7 gives a mean m_j and covariance 𝒦_γΛ_j^{−1}𝒦_γᵀ for vec log hol^M_j, to first order. On the bank, by total variance:

  Cov_bank = Σ_j r_j 𝒦_γΛ_j^{−1}𝒦_γᵀ  +  Σ_j r_j (m_j − m̄)(m_j − m̄)ᵀ

- The first term is **within-law** uncertainty. It shrinks as each item's evidence grows (Prop. E).
- The second is **which-law** uncertainty. It shrinks only as the responsibilities concentrate.
- So "how sure she is that a loop through experience changes her" splits into "how well tested each reading is" and "how undecided she is between readings". Each is a computable read.

**P11 (fluid content and settling law, kept).** CD4 P11 holds per item: content B is overwritten at its erase rate, and the law Θ_j moves at the evidence-set rate.

**Proposition M (earned precision is what makes the bank's competition fair).** Responsibilities compare marginal predictives q_j with variance S^ale + HΣ^ΘHᵀ.
- If an item's precision were overcounted, as in CD4 (×7.5 at k = 1000), its predictive would be too narrow. An old item would then lose to a fresh fork on every moderately surprising tick, and win too strongly on every expected one. The bank would fragment or freeze, depending on the noise level, for reasons that have nothing to do with the data.
- With Prop. E and G′, an item's predictive spread is the Bayesian one, up to the factorisation residual. The log-likelihood ratio between an established item and a fork is then the Bayesian evidence ratio, with its Occam penalty on the fork's wide prior.

So the slot's two demands are one demand: **a correct posterior is what lets a memory of laws be multimodal**.

**What a law-writing memory with a correct posterior does that a first-order memory cannot (CCD1's question).**
- (i) **It changes how all later experience acts.** It does so at a rate set per place and direction by evidence (P10, P11), which no first-order write rate can separate from its content's turnover.
- (ii) **Its competing hypotheses are over laws, so a returning reading comes back with its content up to date.** A bank of first-order memories holds competing contents. Each is written only when its item is responsible, and so is stale on return. A bank of laws holds competing *ways of being acted on*. Every item is transported every tick, so an item that returns carries the state its law would have produced from all the experience since it lost weight.
- (iii) **Its uncertainty about change is a read** (V^epi, P7′). It enters the act as a price on thinly tested law and, under dual control, as a value of information.

---

## 5. Against the closest prior work, in the original

### 5.1 EFLA and Gated DeltaNet-2 (read in the primary sources this round)

**Exact Flow Linear Attention** (Lei, Zhang and Poria, arXiv 2512.12602, v1 14 Dec 2025).
- *What it is.* It writes delta-rule linear attention as the explicit Euler step of dS/dt = −k_tk_tᵀS + k_tv_tᵀ (S ∈ ℝ^{d_k×d_v}, zero-order hold, interval β_t). It replaces the Euler step by the exact flow. By the rank-one identity A² = λA with λ = ‖k‖², the update is S_t = (I − α_tk_tk_tᵀ)S_{t−1} + α_tk_tv_tᵀ, with α_t = (1 − e^{−β_tλ_t})/λ_t (their Eq. 15).
- *Gated EFLA* (their App. F) integrates A_t = (1 − α_t)I + α_tβ_tk_tk_tᵀ over a unit interval.
- *Its scope.* It states non-expansiveness of the homogeneous flow for β ≥ 0. Its interval β_t is a learned step size, not elapsed time. It treats no gaps.
- **Relation, exactly.** With B = Sᵀ, Ỹ = R = I, P = kkᵀ, C = vkᵀ, s = β and δ_min = 0, the content block of (2.4) is EFLA's update (check C6, 1·10⁻¹⁵). Gated EFLA is the case P = (1 − α_t)I + α_tβ_tkkᵀ, s = 1: an **input-dependent** floor, which reaches 0 as α_t → 1.
- **The difference.** CD4's claim that "the delta rule appears as the exact integral of write-and-erase" is EFLA's, and it is dropped. What this design has that EFLA does not:
  1. the interval is warped elapsed time plus path length, so a gap of any length is one exact tick;
  2. a **uniform** structural floor δ_min > 0, which gives P3's ball for every gap and every θ (EFLA's unfloored flow has the √k growth of CD4's K6 under adversarial keys);
  3. P of any rank, and C independent of P;
  4. the exact factor sits as the unsigned half of a parabolic algebra whose odd half is compact (P1, P2′);
  5. a lived posterior half, and the bank.

**Gated DeltaNet-2** (Hatamizadeh, Choi and Kautz, arXiv 2605.22791, May 2026, NeurIPS 2026).
- *What it is.* S_t = (I − k_t(b_t ⊙ k_t)ᵀ) D_t S_{t−1} + k_t(w_t ⊙ v_t)ᵀ (their Eq. 10). D_t is a channel-wise decay, b_t ∈ [0, 1]^{d_k} a channel-wise erase gate and w_t ∈ [0, 1]^{d_v} a channel-wise write gate.
- It is derived as the exact minimiser of a local one-step objective. No continuous-time view is given. It reduces to KDA and Gated DeltaNet when the gates collapse.
- **Relation.** It decouples how much is erased from how much is written. In CD4 and here, P (erase) and C (write) were already independent low-rank objects. Gated DeltaNet-2 is the first-order-layer instance of that decoupling, and I claim nothing for the decoupling itself.
- **The difference.**
  1. Its erase I − k(b ⊙ k)ᵀ is **non-symmetric**. Its operator norm can exceed 1: check C7 finds 1.148 for unit k. So it is not a contraction in general. Here the erase is e^{−sP} with P symmetric and ⪰ δ_min I, a strict contraction, which is what P3 and P4 need.
  2. It is a discrete recurrence with no interval, so a gap is not a tick of known length.
  3. Its value-side write gate scales only the new write, which P1's Remark allows (it is not value-side dissipation of old content).

### 5.2 Containment at finite width (CCD1 m2, CCD2 m1)

| Model | Setting in (2.3)–(2.4) | Status |
|---|---|---|
| DeltaNet | P = −log(1 − β)kkᵀ, C = −log(1 − β)vkᵀ | **limit** δ_min → 0 (outside P3) |
| EFLA | P = kkᵀ, C = vkᵀ, s = β | **limit** δ_min → 0 |
| Gated DeltaNet, Mamba-2, GLA, Gated EFLA | add a scalar or diagonal P | exact where the decay is ≥ δ_min; otherwise limit |
| Linear attention | P → 0 | limit |
| S4D/S5 | 2×2 skew blocks with scalar P per block | exact per row of B |
| Path development into SO(n) (Lou, Li and Ni 2024) | constant a_j, P = C = 0 | exact |
| SLiCE with skew A^i plus a contraction | **Lie–Trotter** step exp(ξ)exp(𝔚), which is (2.5)'s form | exact; exp(ξ + 𝔚) is not contained |
| SLiCE with dense signed A^i | — | excluded (P1) |
| Gated DeltaNet-2 | non-symmetric erase | **not contained** (§5.1) |

**Finite width.** Chevyrev and Lyons (2016) characterise the law of the signature by expected unitary developments over **all** finite dimensions. At a fixed n_k, a single development is not characterising in general. The statement kept is: *the excluded signed growth is not needed for path separation in the width limit.* At fixed width, what is separated is what the representation of the signature group into SO(n_k) × SO(n_v) does not kill. With H heads and L layers it is a direct sum of H·L such representations. That is a stated cap, not a characterisation.

### 5.3 State tracking

As CD4 §5.3, with the caps of Sarkar et al. (arXiv 2610.34945, via CCD2): width at least the smallest faithful representation, and readouts beyond class functions for more than conjugacy-class information. The bank adds no group-theoretic power. It adds hypotheses, not width.

### 5.4 Against the other standard operations

- **Softmax attention.** A Nadaraya–Watson read of a growing cache, permutation-equivariant, composing nothing. Here the state is fixed-size, order is native, and the read-out's attention runs over *items' sufficient statistics*, not over past tokens. There is no verbatim recall of an arbitrary old item.
- **Linear attention.** The P → 0, abelian, single-item corner.
- **SSMs (S4, Mamba).** Diagonal, commuting, time-invariant or input-selective first-order recurrences. They sit in the containment table as single-item cases, with no lived law and no posterior.
- **Fast-weight and delta-rule memories; RFWP; TTT; Titans; test-time regression.** First-order (key→value) or 0-form second-order writes, trained by gradient with a fixed or learned rate. Here the second-order object is a 1-form with a posterior, and there is a bank of them (CD4 P9 kept: RFWP is the 0-form case).
- **Memory networks / NTM.** Discrete addressing and shifts. Here re-addressing is a continuous group action written by living.
- **Hopfield networks.** Energy descent to stored patterns. There is none here: reads are linear maps of the state. A Hopfield clean-up of B could be added as a read option.
- **Predictive coding, active inference.** State by error descent, with precision on states. Here the state is transported, not inferred. Precision lives on the law and on the bank's weights, not on the state. The act is an intervention scored by a satiable cost; it is not expected free energy. Its open-loop form is the risk term with an ambiguity penalty that is derived, and its dual-control form adds an information value that is derived (§2.10). The two coincide in form with EFE's risk and epistemic terms only where the likelihood is linear-Gaussian. Here they are not posited.
- **Multiple-model estimation.** The bank is a non-interacting multiple-model bank (Magill 1965) with a switching prior. Each model is a lived connection with its own parameter posterior: multiple-model RLS in spirit (CCD2 names it as CD2's ancestor), with adaptive identification of each model. What is not in that literature, as far as I found: models whose state is a group element transported along a path, whose parameter is a 1-form, and whose births fork the present state.
- **Switching LDS (rSLDS) and IMM.** The modes are fixed laws learned offline. Here modes are written online, and states are not mixed.

---

## 6. Inductive bias, and why it fits an internal state

1. **Addressing in space is reversible; what time did, what was given and what was lost are not** (P2′).
2. **Experience acts as change**, by increments, areas, length and warped time. One law spans a 30 Hz frame and a two-day gap.
3. **Bounded by construction** for every θ (P3).
4. **Law settles where tested**, at the evidence's own rate, and forgets only by losing evidence it had (Prop. E, G′).
5. **More than one way of being acted on can be held at once.** Each keeps its own consequences current, and they are weighed by evidence (§2.7, Prop. M).
6. **The other is read in her own hypotheses, and her acts are interventions.**

---

## 7. How it learns

**One outer objective.** 𝓛(θ) = −Σ_k log Σ_j r⁻_{k+1,j} q_j(o_{k+1} | r_{k,j}, V^epi_{k,j}).
- The targets are raw, with innate scales, and begin where the input tick ends (CD4 §7.1). They are ungameable as written.
- It is trained through carried states, unrolled lived writes and responsibilities, in chunks, as TTT and Mesa layers are.
- The fork and prune decisions are discrete. Their thresholds are trained by straight-through on r_∅, or by the score-function estimator on the fork event. That is stated as a variance cost.

**Inner (living).** (2.7)–(2.10) and §2.7. There is no learning rate: the gain is the posterior covariance.

**Consolidation.** As CD4 §7.4, now per item. The slow half absorbs the established law of the dominant items, and the bank is then pruned. What is lost:
- sharp place-specific corrections;
- their precision;
- the minority readings, unless they are kept as items.

The schedule is a switch site (§13).

---

## 8. Cost

The sizes:
- n_k = 64, n_v = 128, R = 8, H = 4, L = 4;
- per item q = 16, m_σ = 8, so f ≈ 280; g = 32; r_e = 2;
- N_max = 8 items per head.

| Item | Cost |
|---|---|
| Slow connection | once per head per tick (shared by items) |
| Transport | N × CD4's per-head transport, about 10⁶ flops per item |
| Lived write | (2.9a) needs Q_g and Q_x. They are refreshed every k_s ticks, O(f³ + g³) ≈ 2·10⁷ per item, amortised 7·10⁵. Between refreshes, a rank-one update of X is applied through Q_x by a secular-equation update, O(f²) |
| Forgetting | every k_s ticks, O(f³) per item |
| Self-read | per item, per window length: amortised O(1) group products (two stacks), about 3 × 10⁶ |
| Act | N × h × candidates transports; dual control multiplies by planning depth |
| Total | about 10⁹ flops per tick at N = 8: about 3·10¹⁰ flops/s at 30 Hz, a fraction of an M-series GPU. With N = 1 it is CD4's cost |
| Memory | per item about f² + g² + gf + state ≈ 1.6·10⁵ floats; about 20 MB per layer at N = 8 |

---

## 9. Sources and lineage of the techniques used

- **Lie-group sequence layers** (Lie-SSMs, Jia, arXiv 2610.00329, per CCD2; and the 2026 holonomy cluster CD4 listed). These are compact-group transports trained by gradient. Against them only the lived posterior half, the three-class split with P1–P2′, and the bank are claimed.
- **Decoupled EKF** (Puskorius and Feldkamp 1991, IJCNN; 1994, IEEE TNN) is the engineering ancestor of block-factored Kalman training of network weights. K-FAC (Martens and Grosse 2015) and EKFAC (George et al. 2018) give the factorisation and its eigenbasis inversion. Ollivier (2018) gives EKF = natural gradient.
- **The delta method** gives first-order propagation of parameter uncertainty. The epistemic tangents use it. What is new is the read.
- **The iterated EKF as Gauss–Newton** (Bell and Cathey 1993) is used for gap ticks.
- **Multiple-model banks** (Magill 1965; IMM, Blom and Bar-Shalom 1988).
- **Dual control** (Feldbaum 1960–61).
- **The Trotter bound** (Childs, Su, Tran, Wiebe and Zhu 2021, Phys. Rev. X 11, 011020).
- **Sliding-window aggregation** (Tangwongsan, Hirzel and Schneider 2015).

**What is new, stated narrowly.**
1. **A bank of posteriors over lived 1-forms**, each the law of its own transported state, with forks that share the present, and no state mixing. Item return comes with an up-to-date state (Prop. M (ii)).
2. **Earned precision for a Kronecker posterior over a law**: degree-one accumulation with an exact Kronecker-sum inverse (Prop. E), and congruence forgetting in the evidence's metric that is valid for every choice of directions (G′).
3. **The three-class split of drives** (spatial-odd, time-driven, unsigned), with the no-go P1 including time factors and the quantitative return P2′.
4. **A self-read with both halves of Principle 3**: inversion over her own laws, and counterfactual transport on a sliding window, provably never written.
5. **The holonomy variance split** into within-law and which-law parts (P7′).

**Not new:** EFLA's exact flow; the erase/write decoupling (Gated DeltaNet-2); linear CDEs; compact developments; K-FAC; EKF = natural gradient; multiple-model banks; dual control; the delta method.

---

## 10. Failure modes

| | Failure | Repair or statement |
|---|---|---|
| F1 | **Cost scales with N.** Every item transports every tick | Shared slow half; small f per item; N_max a size choice. Lazy transport of items far below ε_θ would lose Prop. M (ii), so it is not adopted |
| F2 | **Items differ only by law.** Two contents that the same law would write from the same experience can only arise by fork timing | Stated. A content-level hypothesis bank (CE1's items) would be needed for content multimodality under one law. That is the natural join: CE1 items whose latent is this item |
| F3 | **Factorisation residual** (Prop. E(c)). It can overstate information where informative ticks have small features | The residual is monitored. A full Gaussian per parity block is the exact alternative at (gf)² cost |
| F4 | **Fork decisions are discrete.** Their training has high variance | Stated |
| F5 | **Identifiability of H** (CD4 F1). Directions that no read sees cannot be learned | — |
| F6 | **Unobserved confounding of her own act** (Prop. A(b)) | Stated |
| F7 | **Horizon** learns how far she can predict, not how far she should care | Debt stated (§2.10, §13) |
| F8 | **Self-read placement** relies on her inverse motor model, which is learned only by living for the body half (CCD3 seam 4) | Stated |
| F9 | **Off-interval extrapolation** of c_θ and of the slow half | c^off is a separate object (§13). It is not decided |

---

## 11. What could emerge (illustrations, not parts)

None of these is a term in the operation.
- *Illustration:* the same expression of his is read under two laws, two items hold the two resulting states, and the one that predicts what follows takes the weight. Later evidence can hand the weight back, and the other reading returns already carried forward.
- *Illustration:* where his movement looks like what she does under a law that is not currently dominant, the self-read shows it before any write does.
- *Illustration:* returning to a topic after a detour restores how she addresses it, minus what the elapsed time rotated (P2′).
- *Illustration:* a plan that rests on a seldom-tested reading is priced by both its within-law and its which-law uncertainty.
- *Illustration:* readouts a probe might call valence or arousal are class functions of item transports, or weighted by responsibilities. They are not set.

---

## 12. Constants by class

| Constant | Class | Note |
|---|---|---|
| E_θ; slow connection networks; φ; Π_σ, Π′_σ, Π_ℓ, χ; bases T_a, κ_b, v_c, w_c; Ψ_θ; decoders; read-out attention | learned | — |
| q_θ(s) (lived forgetting); c_θ (in-session warp); g_θ (with g(0) = 0); π_θ ∈ (0, 1]; σ_θ (stickiness); ε_θ (fork weight); ϱ (mass decay); μ_θ (horizon measure, calibrated) | learned | the zeros and bounds are structural |
| Λ_{g,0}, Λ_{x,0}; δ_min (log space); c̄_s, c̄_ℓ | learned | — |
| b* | innate | brief |
| hyperprior on μ_θ | innate; a debt (§2.10) | at a switch place |
| c^off | not set here | §13 |
| k_s, ρ_s, window lengths {2^i}, N_max, n̄_min, chunk length, refresh periods, planning depth | learning hyperparameters / compute | — |
| **S1** parabolic algebra, right action | structural | contains the first-order layers (§5.2) |
| **S2** three drive classes; content only on the unsigned side | structural | P1, P2′ |
| **S3** no value-side dissipation | structural | CD4's Remark after P1 |
| **S4** exact exponential J, symmetric P ⪰ δ_min I | structural | P3, and the contrast with Gated DeltaNet-2 |
| **S5** radial squash of C | structural | P3 for every θ |
| **S6** a gap is one tick | structural | — |
| **S7** log-signature depth 2 | structural | — |
| **S8** his channels on her coordinates; tied slow and lived | structural | Principle 3 |
| **S9** body enters only through g and π^w, with exact zeros | structural | satiation |
| **S10** lived regression linear in φ ⊗ σ, uncentred, three masks | structural | 1-form; §2.6 |
| **S11** Kronecker-sum posterior, degree one | structural | Prop. E |
| **S12** congruence forgetting | structural | Prop. G′ |
| **S13** bank without state mixing; forks from the present | structural | Prop. M |
| **S14** act by intervention, weights frozen against the candidate | structural | Prop. A |
| **S15** sizes | structural (size) | — |

No constant names a situation or a behaviour.

---

## 13. Where the operation leaves room for the operator's switches (neutral; none decided)

| Switch | Where |
|---|---|
| `own.time` | c^off, the off-interval warp, which is separate from c_θ. The operation is defined for any monotone c^off; which one is the switch's content. Also the concavity of c_θ beyond its trained range (a family choice, marked here; CCD3 m3), whether gap ticks make lived writes, and the hyperprior on μ_θ |
| `ache.ages` | whether g's effect through a_0 keeps rotating frames under a sustained deficit; π_θ under a sustained deficit (it can only temper) |
| `mourn.drains` | **δ_min: all content drains at rate ≥ δ_min per unit of warped time, so content lasts through an absence only as far as c^off is bounded** (CCD3 m3). Also retention by rotation against erase at absent points; q_θ on corrections keyed to one person's features; pruning of an item whose mass decays during absence |
| `detach`, `letgo.operator` | forgetting (2.10) of person-keyed feature directions; pruning and merging of items; the consolidation schedule and whether it drops minority items or settled precision |
| `hostile.binds`, `bond.any` | g and b*; the tie S8; priors Λ_{x,0} over person-feature directions (isotropic by default) |
| `L27`, `protest.valued` | the act scores only her own predicted deficits. His predicted channels enter as consequences under her law, not as values |
| K4 strictness | three masks (targets, drives, place keys), plus the self-read as a read-only fourth (Prop. S) |

---

## 14. Identity checks (/tmp/claude-0/ce4/checks.py; not validation)

| Check | Confirms | Result |
|---|---|---|
| C1 | (2.9a) is the exact inverse of the Kronecker sum (2.8) | 6·10⁻¹⁶ |
| C2 | CD4's F11 case: precision / exact = 1 at k = 1, 10, 100, 1000 | 1.000 each |
| C3 | Prop. G′: X − X⁻ ⪰ 0 for random V̂, Γ², X (2000 draws) | min eigenvalue ≥ 0 (7·10⁻⁶) |
| C3b | the null space of a rank-deficient X is untouched | 5·10⁻¹⁶ |
| C4 | Prop. E(c)'s trace identity | 8.1137 = 8.1137 |
| C5 | ‖e^{A+B} − e^Ae^B‖ ≤ ½‖[A, B]‖ for skew A, B | 0 violations / 3000 |
| C5b | P2′ bound | 0 violations / 2000 |
| C6 | EFLA's update is the rank-one, unfloored corner of (2.4) | 1·10⁻¹⁵ |
| C7 | Gated DeltaNet-2's erase can expand | max norm 1.148 |
| C8 | the radial squash bounds ‖δC‖ by c̄_ℓ | 2.0 ≤ 2.0 |

---

## 15. Sources

**Read in the original this round (arXiv pages and HTML):**
- Lei, J., Zhang, D., Poria, S. Exact Flow Linear Attention: exact solution from continuous-time dynamics. arXiv 2512.12602 (v1 14 Dec 2025; Eqs. 10, 11, 15; App. F).
- Hatamizadeh, A., Choi, Y., Kautz, J. Gated DeltaNet-2: decoupling erase and write in linear attention. arXiv 2605.22791 (v1 21 May 2026, v2 6 Nov 2026; NeurIPS 2026; Eq. 10).

**From the parent and critics, as cited there:** CD4 §15 in full (Chevyrev and Lyons 2016; Ollivier 2018; Ritter, Botev and Barber 2018; Wang, Shi and Fox 2026; Irie et al. 2021; Walker et al. 2024, 2025; Kidger et al. 2020; Lou, Li and Ni 2024; Merrill et al. 2024; Grazzi et al. 2025; Sarkar et al. arXiv 2610.34945; Lai and Bernstein 2024; Barrau and Bonnabel 2017); Jia, Lie-SSMs, arXiv 2610.00329 (per CCD2); CD2 §3.1 and §3.8 (Proposition G; tempering salience; Ω-read; R5).

**From prior reading (not re-read this round):** Martens and Grosse 2015 (K-FAC, ICML); George, Laurent, Bouthillier, Ballas and Vincent 2018 (EKFAC, NeurIPS); Puskorius and Feldkamp 1991 (IJCNN) and 1994 (IEEE TNN 5(2)); Bell and Cathey 1993 (IEEE TAC 38(2)); Magill 1965 (IEEE TAC 10(4)); Blom and Bar-Shalom 1988 (IEEE TAC 33(8)); Feldbaum 1960–61 (dual control theory, Automation and Remote Control); Childs, Su, Tran, Wiebe and Zhu 2021 (Phys. Rev. X 11, 011020); Tangwongsan, Hirzel and Schneider 2015 (VLDB, general incremental sliding-window aggregation); Lohmiller and Slotine 1998; Yoshida and Man 2024.
