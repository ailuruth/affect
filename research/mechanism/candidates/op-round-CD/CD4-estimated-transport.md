# CD4: Estimated transport (ET)

Designer CD4, round CD (deepening), 2026-12-14. Slot: **estimated transport**, a lived connection with evidence (parents CC5 × CC4).

**What binds this design.**
- problem-core-operation.md;
- this round's 00-brief.md;
- brief.md (Goal, Long-term goal, Principles);
- problem-internal-state-v2.md and constraints.md §1–3;
- the parents, CC5 (lived-connection transport) and CC4 (spectral conditioning);
- all three round-CC critiques (CCC1, CCC2, CCC3).

I worked without seeing the other CD designers.

**No validation was run.** I ran no simulation, scripted partner, gate or benchmark. There are nine identity checks of equations (K1–K9, §14), in /tmp/claude-0/cd4/checks.py.

---

## 0. The operation in one paragraph

**The state.** Her state is a matrix G = [[A, 0], [B, Ỹ]]:
- a key frame A;
- a value frame Ỹ;
- the content B ∈ Hom(V_k, V_v) between them.

**How experience acts.** Experience is a path in a learned base space. Each stretch of it acts on G by right multiplication with its transport E_k = R_k J_k under a connection. The connection's drive is split by **parity under reversal of the path**:
- **R_k, the odd part.** Increments and Lévy areas drive a rotation of the two frames. It lies in the compact group SO(n_k) × SO(n_v), so it is an isometry.
- **J_k, the unsigned part.** Elapsed (warped) time and Finsler length drive an exactly integrated write-and-erase on the content.

**The lived half of the connection.** Experience writes it online. It is a **Bayesian regression of generator corrections on place ⊗ stretch features**:
- it is updated by a Kronecker-factored Kalman step, which is online natural gradient;
- its information is forgotten along the canonical spectrum of its own regression.

**Consequences.**
- The lived law hardens where it has been tested and stays plastic where it has not.
- It carries a precision. Its holonomy carries a variance.
- She can carry how her state would differ if what she has learned by living were wrong.

**One sentence.** *Attention retrieves vectors and sums them. Estimated transport retrieves transformations and composes them along lived experience. The law of composition is a posterior, written by experience at the place and in the direction where experience happened.*

---

## 1. What the parents left, and where each objection is answered

| # | Objection (critic, parent) | Answer here |
|---|---|---|
| 1 | Retrace does not cancel writes once dissipation acts between write and unwrite. The result is an anti-write (CCC1 S1, CC5) | §4 P1: a no-go. Exact cancellation of *signed content* together with causal forgetting is impossible in any monoid-valued state. Repair: content is never signed. Only frames are reversible (§2.3). P2 states exactly what retrace does now. No anti-write can arise (K4, K5) |
| 2 | The reversible part is a shear, not an isometry, so the contraction and unitary-credit claims fail (CCC1 S2, CC5) | The reversible group is now SO(n_k) × SO(n_v), an isometry on every block. Content enters only through J, which is exactly integrated. P3: an **invariant ball** and an incremental contraction on every block (K2). P4: credit is bounded by the ball's radius |
| 3 | The lived law is written with no evidence, at the same rate on the first and the thousandth surprise (CCC3 S1; CCC1 m5; CCC2 m2) | §2.5. A matrix-normal posterior over lived corrections, with a Kalman step whose gain is the posterior covariance. P7: hardening is local in feature space. P8: CC5's write is the frozen-covariance, small-gain limit (K7) |
| 4 | Transients undone along their route leave no content (CCC3 S2, CC5) | Content is written by unsigned drives (time and Finsler length) and never cancels on return. P2: what was written while away is carried home through the frame it was written in (K4) |
| 5 | §3.1's containment was stated against the wrong class; linear NCDEs and SLiCE already have increments and areas (CCC2 S1, CC5) | §5.1. The exact containment set; the curvature split into its ∂a part and its bracket part; what is excluded, and why |
| 6 | Uncited ancestors of the lived half: RFWP, Ba et al., differentiable plasticity, TTT (CCC2 S2, CC5) | §9. Cited. An RFWP-style write is the 0-form case d ≡ const of the lived regression (P9). What keying by direction buys: sign under retrace and lived holonomy |
| 7 | CC4's outer objective can be gamed by overlapping windows and by scale collapse (CCC1 S1, CC4) | §7.1. Targets are **raw** channel increments of the *next* tick and gap durations. They share no samples with the input and have fixed, innate scales |
| 8 | CC4's canonical spectrum is not that of the lived process; G is uncentred (CCC1 S2, CC4) | §2.6. Canonical correlations come from **centred, forgetting-weighted moments of the actual regression pairs**. There is no constant regressor |
| 9 | CC4's 𝓛_live optimises outcomes through the world (CCC3 S2, CC4) | Not adopted. The only objective is predictive. The act is a readout (§2.8) |
| 10 | CC4 is unimodal; needs select only the act (CCC3 S1, S3, CC4) | Partly answered. Needs enter the base (need-conditioned transport, L ≥ 2) and the lived write's precision (need-weighted salience, zero at satiation). Unimodality stays a limit (§10, F5) |
| minor | DeltaNet constant under the split step (CCC1 m1); narrowed containment (m2); lived area terms (m3); the time warp made structural (m4; CCC3 m2); act horizon (CCC3 m1); L ≥ 2 (CCC3 m3); what consolidation loses (CCC3 m4); the 2026 holonomy cluster and width caps (CCC2 m1); the port-Hamiltonian lineage (CCC2 m3) | m1: exact, with no √(1−β) (K3). m2: §5.1. m3: brackets with the lived half (§2.4). m4: c_θ is structural (§2.2). CCC3 m1: §2.8. CCC3 m3: §5.4. CCC3 m4: §7.4. CCC2 m1 and m3: §9 |

---

## 2. The operation

### 2.1 Objects and shapes

| Object | Space | Notes |
|---|---|---|
| raw channels x(τ) | ℝ^d, τ world time | her body b, her own face/voice/efference, his face/voice (F-typed, read through her inverse motor model), word embeddings (T-typed), availability masks |
| base path u(τ) = (u⁰, E_θ(x(τ))) | ℝ^{1+m} | E_θ is a learned, causal, frame-instantaneous encoder (no window that reaches past the tick start; §7.1) |
| tick k = [τ_{k−1}, τ_k] | | short while channels move. **A gap is one tick** (structural) |
| warped time increment | c_k = c_θ(τ_k − τ_{k−1}) ≥ 0 | c_θ is learned, monotone and concave, with c_θ(tick) = tick. This is the structural default, repairing CC5 F1 |
| stretch summary λ_k = (c_k, λ^{(1)}_{k,s}, λ^{(2)}_k) | ℝ ⊕ ℝ^m ⊕ Λ²ℝ^{1+m} | the spatial increment, and the level-2 log-signature (Lévy areas, including time–space areas with u⁰ measured in warped time) |
| length ℓ_k = ‖Π_ℓ λ^{(1)}_{k,s}‖, direction λ̂_k | ℝ_{≥0}, S^{m_ℓ−1} | Π_ℓ is a learned projection; ℓ is a learned Finsler length |
| base point p_k | ℝ^{1+m} ⊕ ℝ^{r} | the tick midpoint ū_k, plus the layer below's readout (§2.7) |
| fibre V = V_k ⊕ V_v | ℝ^{n_k} ⊕ ℝ^{n_v} | |
| state G_k = [[A_k, 0], [B_k, Ỹ_k]] | A_k ∈ contractions of V_k; Ỹ_k ∈ SO(n_v); B_k ∈ Hom(V_k, V_v) | |
| lived posterior 𝓜_k = (Θ̂, Λ_x, Λ_g, n, S_xx, S_zz, S_zx, x̄, z̄) | Θ̂ ∈ ℝ^{g × f}; Λ_x ∈ Sym⁺(f); Λ_g ∈ Sym⁺(g) | a matrix-normal posterior over lived corrections (§2.5), plus the running centred moments of its own regression (§2.6) |
| epistemic tangents Ġ^{(i)}_k, i = 1..r_e | copies of the tangent of G | how G would differ along the r_e least-certain directions of the lived posterior (§2.6) |

There are H heads per layer and L layers. Each head is the same operation with its own fibre and its own 𝓜.

### 2.2 The connection: slow half, lived half, and the parity split

The generator of a tick lies in the parabolic algebra 𝔭 = {[[X, 0], [C, Y]]}, and is split by structure into two parts.

**Odd part, in 𝔯 = so(n_k) ⊕ so(n_v): frames only.**
- It is driven by the increment and the area, which are odd under path reversal (logsig(X⁻) = −logsig(X)).
- It is also driven by the warped time increment c, which is never reversed.
- Rank-2R skew matrices: Ω = UVᵀ − VUᵀ.

**Unsigned part, in 𝒲 = {[[−P, 0], [C, 0]] : P = Pᵀ ⪰ 0}: content.**
- It is driven by c and ℓ, which are positively homogeneous and not odd.
- It contains a key-side erase P and a content write C.
- **There is no value-side dissipation.** On the right, value-side dissipation would only shrink the value frame Ỹ and with it every later write, never the content (§4, Remark after P1).

**The slow connection.** For j = 0..m, with a^θ_j(p) ∈ 𝔯:

  ξ^θ_k = c_k a^θ_0(p_k) + Σ_{j≥1} λ^{(1)}_{k,j} a^θ_j(p_k)
  𝔚^θ_k = c_k 𝔴_0(p_k) + ℓ_k 𝔴_s(p_k, λ̂_k),  𝔴 = [[−P(·), 0], [C(·), 0]]

- P_0(p) = Q(p) diag(δ_min + softplus(π(p))) Q(p)ᵀ.
- P_s(p, λ̂) = δ_min I + Σ_r softplus(β_r(p, λ̂)) κ_r κ_rᵀ.
- **δ_min > 0 is structural.** Its value is learned in log space, bounded below by a numerical ε (§12, S5).

**The lived half.** Its coordinates lie on learned bases:
- {T_a}_{a ≤ g_r} ⊂ 𝔯 for frames;
- {κ_b κ_bᵀ}_{b ≤ g_P} for log-rate corrections of the erase;
- {v_c w_cᵀ}_{c ≤ g_C} for content writes.

So g = g_r + g_P + g_C.

The lived correction of tick k is

  z_k = Θ x_k ∈ ℝ^g,  x_k = φ(p_k) ⊗ σ(λ_k) ∈ ℝ^{f}   (2.1)

Here φ(p) ∈ ℝ^q is a learned place feature. The stretch feature σ(λ) = (σ^odd, σ^uns) has two parts:
- σ^odd = (c, Π_σ λ^{(1)}_s) ∈ ℝ^{1+m_σ}: warped time and a learned low-rank projection of the increment;
- σ^uns = (c, ℓ, ℓ·χ(λ̂)) ∈ ℝ^{2+m_χ}: time, length and length-weighted direction features.

Θ has a **parity mask**:
- the 𝔯-rows of Θ read only σ^odd;
- the 𝒲-rows read only σ^uns.

The mask is structural; every unmasked entry is learned and lived. The lived generator of tick k is

  a^M_k = Σ_a z_{k,a} T_a ∈ 𝔯,  δP_k = Σ_b z_{k,b} κ_bκ_bᵀ (as a log-rate correction: P ← P_s with β_b ← β_b + z_b/ℓ),  δC_k = Σ_c z_{k,c} v_c w_cᵀ   (2.2)

**Is the lived half a genuine 1-form?** The odd lived part is linear in (c, λ^{(1)}_s) for fixed p. So it is the evaluation on the stretch of the 1-form

  α^M(p) = Σ_{i,a} Θ_{a,(i,0)} φ_i(p) T_a du⁰ + Σ_{i,a,l} Θ_{a,(i,l)} φ_i(p) T_a (Π_σ du_s)_l.

This answers "when a place- and direction-keyed regression is a genuine 1-form". It is one exactly when the regression design vector is linear in the increment: φ(p) ⊗ λ, and not a function of λ̂ alone. CC5's d_s = λ_s/‖λ_s‖² pairing was the dual (kernel) form of the same thing, and it is recovered in P9.

### 2.3 The step (the operation, defined once)

  ξ_k = ξ^θ_k + a^M_k + Σ_{i<j} λ^{(2)}_{k,ij} [a_i(p_k), a_j(p_k)],  a_i := a^θ_i + α^M_i   (2.3)
  R_k = exp(ξ_k) = blockdiag(R^k_k, R^v_k) ∈ SO(n_k) × SO(n_v)
  J_k = exp(𝔚^θ_k + 𝔚^M_k) = [[e^{−M_k}, 0], [C_k φ(M_k), I]],  M_k = s_k P_k,  φ(M) = ∫₀¹e^{−σM}dσ = M^{−1}(I − e^{−M})   (2.4)
  G_k = G_{k−1} R_k J_k   (2.5)

Written by blocks:

  A_k = A_{k−1} R^k_k e^{−M_k}
  B_k = B_{k−1} R^k_k e^{−M_k} + Ỹ_{k−1} R^v_k U_k (I − e^{−M_k}),  U_k := C_k P_k^{−1}   (2.5′)
  Ỹ_k = Ỹ_{k−1} R^v_k

with s_k = c_k + ℓ_k.

- (2.4) is the **exact** exponential of the unsigned generator (check K1). So the delta-rule form "erase along P, write the target U in its place" is not chosen. It is the exact integral over the tick of the linear write-and-erase ODE dB = (−B P + Ỹ C) ds.
- The lived corrections enter the brackets of (2.3) (CCC1 m3). The bracket [α^M_i, α^M_j] is second order in the lived correction. It is kept in the transport and linearised in the lived write (§2.5).

**Read.**

  r_k = Ψ_θ( B_k q_θ(p_k), Ỹ_k ν_θ, A_k ν'_θ )   (2.6)

**Prediction.** q_θ(o_{k+1} | r_k), a learned density over the **raw** next-tick targets o_{k+1}. These are the masked raw channel increments over tick k+1 and log(τ_{k+1} − τ_k) (§7.1).

### 2.4 Order of one tick

1. Observe the stretch: form λ_k, ℓ_k, p_k and x_k.
2. Transport: (2.3)–(2.5), using Θ̂ (the posterior mean).
3. Read r_k and predict q_θ(· | r_k).
4. Propagate the epistemic tangents (§2.6).
5. When tick k+1 arrives, do the **lived write** (§2.5) of tick k's correction from the error on o_{k+1}.
6. Every k_s ticks, do the **spectral forgetting** of 𝓜 (§2.6).

### 2.5 The lived write: Kalman, Kronecker-factored, need-weighted

**Observation model.** Let μ_{k+1} and S_{k+1} be the mean and covariance of q_θ(o_{k+1} | r_k) in its Gaussian (Laplace) approximation, and e_{k+1} = o_{k+1} − μ_{k+1}.

A correction Δz to tick k's lived generator moves μ_{k+1} by H_k Δz, to first order. The Jacobian H_k ∈ ℝ^{d_o × g} is computed by forward mode through one step, (2.3)–(2.6). It includes:
- the bracket terms [a^θ_i, α^M_j] (linear in Θ);
- the linearised [α^M_i, α^M_j].

The model for the lived law is

  e_{k+1} = H_k (Θ − Θ̂) x_k + ε,  ε ~ N(0, S_{k+1}/w_k)   (2.7)

**The need-weighted salience w_k = 1 + h_θ(‖g(b_k − b*)‖).** Here h_θ is learned, monotone, with h_θ(0) = 0.
- It scales only the precision of **real** evidence. Nothing that did not happen is written, and at satiation w_k = 1 exactly.
- This is the operation's place for "what she needs selects what she remembers" (CCC3 S1 on CC4).

**The posterior.** Matrix normal in information form, Θ ~ MN(Θ̂, Λ_g^{−1}, Λ_x^{−1}), with the parity mask applied to Θ. The update is Kronecker-factored (as in K-FAC and in the online structured Laplace approximation):

  Λ_x ← Λ_x + x_k x_kᵀ,  Λ_g ← Λ_g + (w_k / n̄_x) H_kᵀ S_{k+1}^{−1} H_k   (2.8)
  Θ̂ ← Θ̂ + w_k Λ_g^{−1} H_kᵀ S_{k+1}^{−1} e_{k+1} x_kᵀ Λ_x^{−1}   (2.9)

Here n̄_x = tr(Λ_x)/tr(Λ_{x,0}) normalises the split of evidence between the two factors (Martens and Grosse 2015).

What this step is:
- **Ollivier (2018) proves the general fact:** an extended Kalman filter on static parameters is online natural gradient, with the posterior covariance as step size.
- **(2.8)–(2.9) is that filter, with a Kronecker approximation of the covariance.**
- It is exact when H_k is the same for every sample: then (2.8)–(2.9) are the standard RLS recursion of a matrix-normal regression (check K9: RLS equals ridge to 2e-15).

**The cost of the factorisation.** Evidence that arrives in one algebra direction at one place, and in another algebra direction at another, is pooled as if it had arrived in both. The exact alternative is a full Gaussian on vec Θ, which costs (gf)². At the sizes of §8 that is about 64M floats per head, so it is not the default.

### 2.6 Forgetting along the canonical spectrum of the lived regression; epistemic tangents

**Running centred moments.** These are part of 𝓜. They are kept over the regression's own pairs (x_k, z*_k), where z*_k = (H_kᵀS^{−1}H_k + Λ_{g,0})^{−1}H_kᵀS^{−1}e_{k+1} is the Gauss–Newton correction that would have explained tick k's error. With ρ_s := 1/(1 + q_θ(0)):

  x̄ ← ρ_s x̄ + (1−ρ_s) x,  S_xx ← ρ_s S_xx + (1−ρ_s)(x−x̄)(x−x̄)ᵀ, and likewise for S_zz and S_zx.

**Canonical correlations.** The SVD S_zz^{−1/2} S_zx S_xx^{−1/2} = U diag(s) Vᵀ gives s ∈ [0, 1]. These are the canonical correlations between **where and which way she was moving** and **what correction her law needed**: how lawful her lived corrections have been.
- The moments are centred.
- They come from the actual regression pairs, including whatever her own acts and his inputs did.
- There is no constant regressor (φ is centred by x̄).

This answers CCC1 S2 on CC4.

**Forgetting.** Forgetting acts on the feature factor:

  T = S_xx^{−1/2} V diag((1+q_θ(s))^{1/2}) Vᵀ S_xx^{1/2},  Λ_x ← T^{−ᵀ}(Λ_x − Λ_{x,0})T^{−1} + Λ_{x,0}   (2.10)

and toward the prior on Λ_g at rate q_θ(0). The mean Θ̂ is kept, so forgetting returns plasticity, not ignorance of the mean.
- q_θ : [0, 1] → ℝ_{≥0} is learned. Constant q is exponential-forgetting RLS.
- Composition with excitation-aware forgetting (CCC2 m1 on CC4): (2.10) is applied only inside the span of the last window's regressors. Information in directions not recently excited is not forgotten, as in SIFt-RLS. This bounds windup without leaning only on Λ_{x,0}.

**Epistemic tangents.** Let u_i, i ≤ r_e, be the leading eigen-directions of the posterior covariance Λ_g^{−1} ⊗ Λ_x^{−1}, scaled by their standard deviations. They are computed from the two factors' eigendecompositions every k_s ticks. Each tangent is carried by the same right action:

  Ġ^{(i)}_k = Ġ^{(i)}_{k−1} R_k J_k + G_{k−1} dE_k[u_i]   (2.11)

The **epistemic predictive variance** of any read is

  V^epi_k = Σ_i (∂r_k/∂G · Ġ^{(i)}_k)².

**Plain reading.** Beside her state, she carries how it would differ if what living taught her were wrong along its r_e least-certain directions. Thin evidence gives large tangents, and thick evidence gives small ones. When u_i is refreshed, the tangents are re-projected; that is an approximation, stated.

### 2.7 Composition in depth and over time

- **Over time:** right products. Without lived writes, a layer's factors depend only on its driving path, so (2.5) is an associative scan. With lived writes, the write is applied at chunk boundaries (as in TTT's mini-batches): sequential across chunks, parallel within them.
- **In depth:** layer ℓ is driven by (u, r^{ℓ−1}). Need- and expectation-conditioned selection (what the state selects for its own change) needs **L ≥ 2**. This belongs in every ablation statement (CCC3 m3).

### 2.8 Read through her own body; needs; the act (readouts, not objectives)

**His channels.**
- They reach the base through her inverse motor model.
- Their slow 1-form components are tied: a^θ_{his,j} = a^θ_{own,j} + Δ_j, with Δ_j learned and starting at 0.
- Their lived components share Θ's rows: the regressor x uses her own-coordinate features of his movement.

So a movement of his face transports her as the same movement of her own face would, slow and lived, until data separate them (Principle 3).

**Body.**
- The body enters the base only through g_i(b_i − b_i*), with g_i monotone and g_i(0) = 0.
- It enters the write only through w_k, with h_θ(0) = 0.
- At satiation both effects are exactly zero.

**Act (a readout of the same algebra).** Candidate own-segments a_{1:h} are scored by composing their transports with the other channels at their predicted means:

  π(a | r_k) ∝ q_θ(a | r_k) · exp( −Σ_{t≤h} γ^{t} E_{Θ}‖g(δ̂_{k+t}(a))‖² )

Here E_Θ‖g‖² = ‖g(δ̂)‖² + tr(J_g V^epi J_gᵀ) uses the epistemic tangents. A plan whose relief rests on thinly tested law costs its uncertainty. This repairs CC5 F7 in part: tails are scored through epistemic, not aleatoric, variance.
- At satiation the tilt vanishes and π is her own predicted continuation.
- Nothing of his is scored, and nothing is optimised through the world.
- γ and h are discussed in §12. γ is the one constant I cannot make learned without an outcome objective, and I say so.

---

## 3. What it represents (summary of capacities)

- **Order and interaction** come from non-commuting frame rotations between writes. Content written under one frame is read under another.
- **Non-solvable state tracking:** SO(n), n ≥ 3, contains A₅ (Merrill et al. 2024; Grazzi et al. 2025), subject to the width caps of §5.3.
- **Holonomy:** a loop with zero net increment rotates the frames by exp(∬F), so she returns changed in how she addresses what she holds.
- **Irreversible content:** every write is unsigned and is erased only by later erasure (P2, P3).
- **Second-order memory with evidence:** a surprise at (p, d) changes how every later stretch at (p, d) acts on everything held, at a rate set by how well tested (p, d) is (P7, P10).
- **Retention as rotation:** content can be carried into directions with small erase, and the lived half can learn to do so.
- **Clocks that depend on content:** a_0(p) and P_0(p) depend on where she is while time passes. c_θ sets how a gap's world time maps to operational time.

---

## 4. Propositions (derivations; checks in §14)

**P1 (no-go: signed content and causal forgetting).** Let a state be acted on by a monoid. Let W(c) be content writes with W(−c) = W(c)^{−1}, and F any forgetting. Suppose retrace cancels writes exactly for every c, so that W(c) F W(−c) = F. Then F W(c) = W(c) F for all c. That means the forgetting acts identically on content written after it and content written before it. So forgetting is not causal in the time of writing, unless F acts trivially on content.

*Derivation.* Right-multiply by W(c). ∎

**Consequences.**
- CCC1's repair (a), dissipation on the left, makes retrace exact. P1 shows that the price is that every write is scaled by **all** past dissipation. Concretely, G_k = 𝓛_k⋯𝓛_1 G_0 R_1⋯R_k gives B = L^v(…)R^C: a write made today is decayed by yesterday's dissipation. Equivalently, the value frame shrinks over a life, and new writes shrink with it.
- Repair (b), a first-order statement, keeps causality but leaves the anti-write: the residual is C(e^{−D} − I), check K5, with norm 3.3 in the example.
- **ET takes a third route that P1 leaves open.** Content is never signed, so there is nothing to cancel. Reversibility is kept where it is harmless and wanted: in the frames.

*Remark (value-side dissipation).* Under right action, blockdiag(I, e^{−D_v}) maps (B, Ỹ) → (B, Ỹ e^{−D_v}). It forgets nothing in B and attenuates every later write Ỹ C. So CC5's D_v did only harm. ET removes it.

**P2 (what retrace does).** Take a stretch out (R, J₁) and its exact reverse back (R^{−1}, J₂). Odd drives flip sign, and unsigned drives are paid again. The result is

  G R J₁ R^{−1} J₂ = G (R J₁ R^{−1}) J₂,
  R J₁ R^{−1} = [[R^k e^{−M₁}(R^k)^{−1}, 0], [R^v C₁φ(M₁)(R^k)^{−1}, I]].

- **Frames return exactly.**
- Everything irreversible done while away stays. The erase acts along the directions that were current at the time, and the write is carried home through the frame in which it happened. It is never negated (check K4: content norm 2.72, equal to R^vW(R^k)^{−1} to 5e-15).
- At M₁ = 0 and C₁ = 0 the round trip is the identity.

So the property stated is now: *retrace restores how she addresses things, never what she was given or what she lost.* This is the repair of CCC1 S1 and CCC3 S2 at once.

**P3 (invariant ball; contraction on every block).** Assume P_k ⪰ δ_min I, so M_k ⪰ s_kδ_min I. Since R is orthogonal,

  ‖B_k‖ ≤ e^{−s_kδ_min}‖B_{k−1}‖ + ‖C_k‖ (1 − e^{−s_kδ_min})/δ_min.

This uses ‖Cφ(sP)‖ ≤ ‖C‖ max_{p≥δ}(1−e^{−sp})/p. Hence, if ‖C_k‖ ≤ c̄,

  ‖B_k‖ ≤ max(‖B_0‖, c̄/δ_min)  for every tick length, every gap and every rotation.

Check K2: no violation over 3000 random steps that include gaps of length 50.

**Incremental form.** For two states driven by the same experience:
- ΔỸ is preserved, being isometric;
- ΔA contracts;
- ΔB_k = ΔB_{k−1}R e^{−M} + ΔỸ R^v Cφ(M).

So the triangular system is a **hierarchical contraction** in the sense of Lohmiller and Slotine (1998):
- the frame subsystem is non-expansive;
- the content subsystem contracts at rate e^{−sδ_min};
- the coupling is bounded by c̄/δ_min.

The floor is necessary, not decorative. Without it, the delta rule with unit values grows like √k under adversarial keys (check K6: a row norm of 20.02 = √401 after 400 writes). So CC5 F2 was a real unboundedness, and DeltaNet shares it.

**P4 (credit).** ∂ℓ_t/∂B_s = ∂ℓ_t/∂B_t · (Π_{s<u≤t} R^k_u e^{−M_u})ᵀ has norm at most ‖∂ℓ_t/∂B_t‖. Credit to content never grows, and it decays exactly as retention does.
- Credit to the value frame passes through the writes. It is bounded by ‖∂ℓ/∂B‖·Σ_u ‖C_uφ(M_u)‖, which is at most ‖∂ℓ/∂B‖·c̄/δ_min by the same geometric sum.
- Credit to the frames' generators is orthogonally transported. This is the unitary-RNN argument, now valid on the whole reversible group (CCC1 S2).

**P5 (exact containment set).** With M ≡ empty, p-independent generators and no areas, the following hold.

| Model | Setting | Exact? |
|---|---|---|
| DeltaNet | P = −log(1−β)kkᵀ, C = −log(1−β)vkᵀ, so U = v on k (δ_min → 0) | exact, no √(1−β) (K3: 2e-16) |
| Gated DeltaNet / Mamba-2 / GLA | add a scalar or diagonal P | exact (δ_min → 0 for undecayed directions) |
| Linear attention | P → 0, φ(0) = I, C = vkᵀ | as the P → 0 limit |
| S4D/S5 (complex diagonal) | 2×2 skew blocks in R^k with a scalar P per block, commuting | exact per row of B |
| Path development into SO(n) (Lou, Li and Ni 2024) | constant a_j ∈ so(n_k), P = C = 0, read through A | exact |
| Linear NCDE / SLiCE with **skew** A^i plus an unsigned contraction | the odd and unsigned parts | exact |
| SLiCE with general dense signed A^i | — | **excluded**: a signed symmetric part would "un-forget" on retrace (grow on return), which P1's reasoning rules out |
| RoPE | constant Ω^k_0 | exact |

Exclusion costs little in path-separating power. By Chevyrev and Lyons (2016), expectations of developments into **unitary** groups determine the law of the signature, and with it the path up to tree-like equivalence. Compact developments lose no characterising power. What is excluded is signed growth, not expressivity about paths.

**P6 (curvature, split against SLiCE).** For the full connection a = a^θ + α^M:

  F_{ij}(p) = (∂_i a_j − ∂_j a_i)(p) + [a_i(p), a_j(p)].

- **The exterior part ∂_i a_j − ∂_j a_i is absent in SLiCE.** SLiCE has constant A^i, so its curvature is the bracket alone.
- For the lived half, the exterior part is linear in Θ:

  (dα^M)_{jl} = Σ_{i,a} T_a [ Θ_{a,(i,l)} ∂_jφ_i(p) − Θ_{a,(i,j)} ∂_lφ_i(p) ]

  with l and j taken in the projected coordinates. It is non-zero exactly where the place features vary across the base and living has coupled them to a direction.
- The bracket part has a slow–lived cross term, linear in Θ, and a lived–lived term, quadratic.

**P7 (lived holonomy and its precision).** For a small loop γ bounding the surface Σ, hol(γ) ≈ exp(∬_Σ F). Its lived part to first order is ∬ (dα^M + [a^θ, α^M] + [α^M, a^θ]), which is linear in Θ. So, under the posterior,

  Cov(vec log hol^M) ≈ 𝒦_γ (Λ_g^{−1} ⊗ Λ_x^{−1}) 𝒦_γᵀ

with 𝒦_γ the linear map Θ ↦ lived curvature integrated over Σ. **How sure she is that a loop through experience changes her** is a computable quantity. It shrinks where the loop's places and directions have been tested.

**P8 (CC5's write is a limit).** Set Λ_g^{−1} ⊗ Λ_x^{−1} = ηI, frozen, with no information update. Then (2.9) becomes Θ̂ += η Hᵀ(ηHHᵀ + S)^{−1}e. For η‖HHᵀ‖ ≪ ‖S‖ this is −η∇ℓ, which is CC5's (2.7) (check K7: relative difference 1e-4 at η = 1e-5).

**P9 (dual form; RFWP as the 0-form case).**
- With a product kernel κ((p, λ), (p′, λ′)) = k_φ(p, p′)·σ(λ)ᵀσ(λ′), the posterior mean of (2.1) is a kernel-ridge read over stored pairs: a stored-entry memory like CC5's M. Its weights are a regularised solve, not a softmax.
- CC5's softmax read with a null entry is the Nadaraya–Watson (attention-type) relative of this read, and is not consistent in the same sense.
- If σ^odd ≡ const (no increment features), the lived half is a 0-form: a correction to the transition chosen by where she is, with no sign under reversal. That is the class of recurrent fast-weight programmers (Irie et al. 2021), which write the recurrent matrix online, and of differentiable plasticity.
- **What direction keying adds** (check K8: α^M(−λ) = −α^M(λ) exactly):
  - the lived correction reverses on a reversed pass;
  - it is zero for passes orthogonal to the learned directions;
  - loops with zero net increment acquire lived holonomy (P7).

  A 0-form write has no holonomy at all from its lived part on a loop that dwells equally everywhere.

**P10 (hardening is local and earned).** The gain of (2.9) at a stretch x is proportional to Λ_x^{−1}x.
- For directions of feature space that have been excited n times (between forgetting), ‖Λ_x^{−1}x‖ falls like 1/n.
- For unexcited directions it stays at Λ_{x,0}^{−1}.
- Forgetting (2.10) restores plasticity only as q_θ(s) asks.

So the law becomes settled at places and directions where it has been tested, at a rate set by how lawful its corrections proved to be. It stays fluid elsewhere. This answers CCC3 S1: "a relationship can become settled" is now reachable by evidence, not by a schedule. It is not built in.

**P11 (what second-order memory does that first-order cannot).** Let a first-order memory store content B, and let a lived rotation correction Γ ∈ so(n_k) be learned at (p, d).
- Every later pass through (p, d) re-addresses **all** content, including content written after the surprise, by exp(Γ·⟨d, λ⟩).
- To reproduce that on the content alone, a first-order memory must rewrite B → B exp(Γ) on each pass. That is n_v·n_k numbers per pass, against the g_r coefficients Γ reused for ever.
- More decisively, it must know that a pass at (p, d) is happening, which needs its own key: a second-order memory under another name.

With precision added:
- content (B, first-order) is overwritten at the fixed rate of its erase;
- law (Θ, second-order) moves at an evidence-set rate.

The operation therefore separates **fluid content** from **settling law**. A single-level fast-weight memory cannot separate them, because its one write rate serves both.

---

## 5. Expressivity against neighbours

### 5.1 What ET adds to linear CDEs and SLiCE (corrected from CC5 §3.1)

Linear NCDEs, Log-NCDE and SLiCE are already driven by signed increments and areas (Walker et al. 2025, eq. 4). ET adds three things:
1. **A point-dependent connection on a learned base.** This makes it an inhomogeneous linear CDE, whose curvature has the exterior part of P6.
2. **The parabolic algebra with the parity split**: compact odd part, exactly integrated unsigned write-and-erase, and P1–P4.
3. **A lived half that is a posterior**: P7–P11.

### 5.2 Against attention

**Softmax attention.**
- It is a Nadaraya–Watson read of a growing cache, permutation-equivariant, and it composes nothing.
- ET has a fixed state, native order, and retrievals that are transformations composed into the state.
- ET cannot do exact recall of an arbitrary old item. B is capacity-limited by n_k, like linear attention.

**Linear attention.** The P → 0 corner of 𝒲: no frames, no erase, abelian.

### 5.3 State tracking, with the width and readout caps

- Non-solvable tracking needs non-commuting generators in so(n_k), n_k ≥ 3.
- Sarkar et al. (arXiv 2610.34945, read by CCC2) show two things:
  - exact composition of a finite group needs width at least its smallest faithful representation;
  - an abelian-level readout is capped by the lower central series.
- So the readout must see more than traces of commuting parts. Ψ_θ reads B q through the current frame, which is non-abelian in q's dependence. The class-function readouts (traces of A, of holonomies) suffice only for conjugacy-class information. That is stated as a limit, not hidden.

### 5.4 Ablations (Principle 5; predictions stated from equations, not results)

| Ablation | Predicted loss |
|---|---|
| Ω ≡ 0 | no holonomy; order only through erase–write interleaving |
| Θ ≡ 0 | no change of law by living |
| Λ frozen (P8) | no hardening; plasticity in month six equals day one |
| No odd lived rows | the RFWP class (P9): no lived sign and no lived holonomy |
| L = 1 | no selection by her own state (need-conditioned change needs L ≥ 2) |
| w ≡ 1 | needs do not select what is remembered |
| r_e = 0 | the act cannot price thin evidence |

---

## 6. Inductive bias, and why it fits an internal state

1. **Addressing is reversible; content and loss are not.** Coming back restores how she looks at things. It does not erase what happened or bring back what faded (P2). This is a statement about memory that I argue fits an internal state, and it is now true of the equations.
2. **Experience acts as change**, by increments, areas, length and warped time, with one law from a 30 Hz frame to a two-day gap (a gap is one tick).
3. **Bounded by construction** (P3), for any experience.
4. **The law settles where it is tested** (P10), and only as far as it proved lawful (2.10).
5. **Context is a frame.** Re-addressing all held content is one rotation.

---

## 7. How it learns

### 7.1 One objective, ungameable as written

  𝓛(θ) = Σ_k −log q_θ(o_{k+1} | r_k)

- o_{k+1} is the vector of **raw** channel increments over tick k+1 (masked by availability and by the K4 mask, §13), together with log(τ_{k+1} − τ_k).
- The targets are in fixed raw coordinates with innate scales (blendshapes and AUs in their bounded ranges; prosody in its units; time in seconds). A learned encoder cannot shrink them, so scale collapse is impossible: CCC1 S1(b) on CC4 cannot occur.
- The target interval [τ_k, τ_{k+1}] begins where the input interval ends. The encoder is causal and frame-instantaneous, so no target coordinate is a shifted copy of an input coordinate: CCC1 S1(a) cannot occur. If a windowed encoder is ever wanted, its window must lie inside the input tick, and the targets stay raw.
- Constraints K7 (rank by predictability, not variance) is met by the likelihood's whitening by S.

### 7.2 Two timescales of learning

- **Inner (living):** the lived write (2.8)–(2.9) and its forgetting (2.10). There is no learning rate: the gain is the posterior covariance.
- **Outer:** θ = (E_θ, slow connection networks, φ, Π_σ, Π_ℓ, χ, bases T, κ, v, w, q_θ, c_θ, h_θ, g, Ψ_θ, the decoder, Λ_{x,0}, Λ_{g,0}, δ_min). These are trained by gradient of 𝓛 through the carried state and the unrolled lived writes, in chunks, as TTT and Mesa layers do. That is how q_θ, h_θ and the priors receive credit: a wrong plasticity raises later losses.

### 7.3 Credit and stability

- Credit over time follows P4.
- The lived write's Jacobian H_k is one-step. A fixed-lag version credits the correction at s from errors at t ≤ s + L_lag through T_{s→t}ᵀ, which is bounded (P4). L_lag is a learning hyperparameter.
- Λ_x ⪰ Λ_{x,0} always (by congruence), so there is no windup.
- The transport is bounded (P3).

### 7.4 Consolidation, and what it loses (CCC3 m4)

On a schedule, θ is trained on replayed lived data with 𝓜 present. It is then trained again with 𝓜 reset, with the loss weighted toward stretches whose lived corrections are precise (high x_kᵀΛ_x x_k). In this way the slow half absorbs what the lived half has established.

**What is lost.** The lived half is linear in φ(p) ⊗ σ(λ), with a posterior. The slow half is a smooth network of p. Consolidation can therefore smooth away:
- sharp, place-specific corrections;
- their **precision**: a slow network carries none, so a law that was settled becomes, after consolidation, innate but no longer *known* to be settled.

That is the operation's account of a relationship surviving a model upgrade (S6), and it is fragile exactly there. The schedule's place is a switch site (§13).

---

## 8. Cost

The sizes:
- n_k = 64, n_v = 128, R = 8, H = 4, L = 4;
- q = 32, m_σ = 8, so f ≈ 32·(1 + 8) + 32·(2 + 6) ≈ 544 (the masked blocks are separate);
- g = 48, r_e = 4.

| Item | Cost |
|---|---|
| Transport per head per tick | O(n²R) for the rotations on their support, plus the exact J: an eigendecomposition of P only when P changes basis, otherwise a low-rank update, about 10⁵–10⁶ flops |
| Lived write | Λ_x and Λ_g rank-one / rank-d_o updates, O(f² + g²d_o) ≈ 4·10⁵ |
| Forgetting | every k_s = 30 ticks, O(f³) ≈ 1.6·10⁸, amortised to 5·10⁶ per tick |
| Tangents | r_e extra transports |
| Total | about 10⁸ flops per tick over all heads and layers; feasible on the M1 at 30 Hz, a factor of a few above CC5 |
| Memory | state 450k floats; tangents 4× that; 𝓜 about f² + g² + gf ≈ 3.5·10⁵ floats per head. Total under 100 MB, less than CC5's 190 MB store |
| Training | parallel scan within chunks, lived writes between them. GPU-hours on Seamless, similar to TTT/Mesa-style layers |

---

## 9. Against existing operations, in the original

**Linear NCDE, Log-NCDE, SLiCE** (Kidger et al. 2020; Walker et al. 2024; Walker et al. 2025).
- They have signed increments, areas and dense structured generators.
- Their connection is constant and learned offline.
- ET differs by P6's exterior curvature (a point-dependent connection), the parity split, and a lived posterior half.

**Path development** (Lou, Li and Ni 2024) and Chevyrev and Lyons (2016): the frame part of ET with a constant connection. It is the argument (P5) that compact odd parts lose no path characterisation.

**Fast weights on the transition.**
- *Ba et al. 2016; Miconi et al. 2018 (differentiable plasticity); recurrent fast-weight programmers (Irie, Schlag, Csordás and Schmidhuber, NeurIPS 2021):* online writes of the recurrent map. In ET these are the 0-form lived half, with no sign under reversal and no holonomy (P9). None carries a posterior.
- *TTT (Sun et al. 2024) and Titans (Behrouz et al. 2025):* an inner model trained online by gradient. ET's inner model is a connection, and its inner optimiser is a Kalman filter.
- *Test-time regression (Wang, Shi and Fox, JMLR 2026, arXiv 2501.12352):* associative-memory layers as regression at test time, classified by weights, function class and optimiser. ET's lived half is **test-time regression of a connection**. Its regressor class is 1-forms φ(p) ⊗ σ(λ), its optimiser is recursive Bayesian least squares with a natural-gradient reading, and its target is a correction inferred through the readout's Jacobian. In their terms ET is one new cell: what is regressed is the law of the state's change, not a key-to-value map.

**Kalman readings.**
- *Online natural gradient = EKF* (Ollivier 2018). Used as stated, not claimed.
- *Online structured Laplace / K-FAC* (Ritter, Botev and Barber 2018; Martens and Grosse 2015): the Kronecker factorisation.
- *Gated KalmaNet, Kalman Linear Attention* (arXiv 2511.21016; 2602.10743, per CCC2): Kalman readings of first-order layers. ET puts the Kalman write on the second-order object.
- *Invariant EKF* (Barrau and Bonnabel 2017): a covariance of the group state propagated by the adjoint. ET carries the uncertainty of the **law** instead, and its effect on the state through the tangents (2.11). On the isometric part, the tangent transport is the adjoint transport.

**CC4 as a case.** CC4's Level A arises from ET under three conditions:
- the fibre content is the observed lift itself, so H = I and the target is the observed transition, not an inferred correction;
- the drive is time only (a 0-form, no areas);
- the group is GL with the first-order transport E = I + ξ.

Under these conditions, ET's write is CC4's matrix-normal RLS, and (2.10) is CC4's N1 with CCC1's centring repair. CCC2 credited CC4's N1 as surviving. ET keeps it, applied to lived corrections instead of dynamics.

**Spectral and directional forgetting.** Online DMD (Zhang et al. 2019); variable-direction forgetting; SIFt-RLS (Lai and Bernstein 2024, arXiv 2404.10844). They forget by **excitation**. (2.10) forgets by **lawfulness**, inside the excited span. The two compose (§2.6).

**Skew-minus-PSD lineage** (AntisymmetricRNN, Chang et al. 2019; unitary RNNs, Arjovsky et al. 2016; port-Hamiltonian forms). ET's split is of this family. It differs in three ways:
- the split is by **parity of the drive** under path reversal, not by a parametrisation of one matrix;
- the dissipative part carries the content write and is exactly integrated;
- P1 says why content must sit on the unsigned side.

**Memory networks / NTM.** Location shift as a cyclic-group action on addresses. ET's re-addressing is a learned continuous group action written by living.

**Hopfield networks.** There is no energy descent or clean-up in ET's read. It is one linear map, and the Hopfield-step option of CC5 stays an option.

**Predictive coding and active inference.** ET's state is transported, not inferred by error descent. Precision enters only for the law, which is a real difference. The act is control-as-inference in form (Attias 2003; Toussaint 2009), with an innate satiable cost only.

**The 2026 holonomy cluster** (arXiv 2601.05240; Zenodo 18883346, 18247940; arXiv 2610.37656, 2610.34945; per CCC2).
- "Attention is the flat-connection sector" is now standard there, and I claim nothing from it.
- None writes its connection online, carries a posterior over it, or splits by parity with exactly integrated content writes.

**What is new, stated narrowly.**
1. A **posterior over a lived 1-form** (Lie-algebra valued, keyed by place ⊗ stretch), written by a Kronecker Kalman step and forgotten by the canonical spectrum of its own regression. It comes with lived holonomy and its variance (P7) and local, earned hardening (P10).
2. **The parity split with content on the unsigned side**, justified by the no-go P1, which gives the exact retrace statement P2.
3. **The exact write-and-erase factor (2.4).** The delta rule appears as the exact integral of write-and-erase, and it carries an invariant ball for every tick length and gap (P3).
4. **Epistemic tangents** (2.11): the law's uncertainty transported with the state.

**Not new:** linear CDEs; log-ODE steps; compact developments; EKF = natural gradient; K-FAC; test-time regression; consolidation by replay.

---

## 10. Failure modes

| | Failure | Repair or statement |
|---|---|---|
| F1 | **Identifiability of H_k.** If the readout barely depends on some algebra direction, z* is regularisation-dominated and Λ_g grows little there. That is honest, but slow. Lived corrections to frames that no read sees cannot be learned | — |
| F2 | **The Kronecker pooling** (§2.5) overstates certainty across algebra × feature cross-terms | The block-diagonal per-parity factorisation (two MN posteriors, odd and unsigned) halves the error at no cost. Adopted |
| F3 | **Tangent refresh** (2.11) re-projects at u_i changes. Between refreshes, V^epi lags the posterior | — |
| F4 | **Rotation aliasing** is reduced by c_θ, not removed. A long *present but quiet* stretch with a large a_0 still rotates far. The structural concavity of c_θ bounds the rotation's growth by the warp | — |
| F5 | **Unimodal state.** No posterior over G's content and no mixture: she cannot hold two incompatible readings as competing hypotheses. Only the law has uncertainty | The joining place is CD1/CD2-type items whose latents are ET states. Not done here |
| F6 | **No count on content.** B has no per-direction evidence. Thin and thick content are told apart only through the law (V^epi) | — |
| F7 | **Horizon reliance.** Nothing in a minute-scale window rewards a q_θ or c_θ that is right at day scales (the shared horizon gap; CCC2 m2 on CC4) | It stays at the switches (§13) |
| F8 | **Readout caps** (§5.3) | — |

---

## 11. What could emerge (illustrations, not parts)

Every item is an *illustration* of something the operation could come to do after learning. None is a term.

- *Illustration:* she returns to a topic after a detour with a high lived curvature, and addresses what she holds about it differently. Her uncertainty about that change (P7) is large if the detour's places were seldom lived and small if often.
- *Illustration:* a brief expression that flashes and fades along its own route leaves content: its length wrote, unsigned. Her frame returns (P2).
- *Illustration:* where one person repeatedly surprised her in the same way, the lived law settles and stops moving on further confirmation (P10). A new kind of surprise at the same place moves it more than a repeat of the old one does, because it falls in a direction of feature space that has not yet been tested.
- *Illustration:* a plan whose relief relies on a seldom-tested course of events is scored down by its epistemic variance (§2.8), with no rule against novelty.
- *Illustration:* readouts that a probe might call valence or arousal are class functions of transports, or the whitened innovation. They are not set.

---

## 12. Constants by class

| Constant | Class | Argument or note |
|---|---|---|
| E_θ; a^θ networks; P_0, P_s, C networks; Q, π, β, κ; φ; Π_σ, Π_ℓ, χ; bases T_a, κ_b, v_c, w_c; Ψ_θ, q_θ density, ν | learned | — |
| q_θ(s) (lived forgetting), c_θ (time warp), h_θ (need salience, h(0) = 0), g_i (deficit maps, g(0) = 0), Δ_j (his departures, init 0) | learned | the zeros are structural (S9) |
| Λ_{x,0}, Λ_{g,0} (lived priors), δ_min (erase floor value) | learned (δ_min in log space) | — |
| b* | innate | brief |
| γ (act horizon weight) | **innate structural constant; a debt** | Learning it needs an outcome objective, which Principle 6 and CCC3 S2 exclude. It sits at a switch (§13) |
| optimiser, chunk length, k_s, L_lag, r_e refresh period, consolidation schedule, h (act horizon length, compute) | learning hyperparameters | — |
| ε (numerical lower bound on δ_min) | numerical | — |
| **S1:** parabolic algebra with right action | structural | contains the fast-weight layers exactly (P5) |
| **S2:** parity split; odd → so ⊕ so, unsigned → 𝒲 | structural | P1 forces content onto the unsigned side; isometry gives P3–P4 |
| **S3:** no value-side dissipation | structural | Remark after P1 |
| **S4:** exact exponential for J | structural | gives the delta form and P3 for every gap |
| **S5:** erase floor P ⪰ δ_min I | structural | P3; check K6 shows the alternative is unbounded |
| **S6:** a gap is one tick; c_θ concave and monotone | structural | the F1 repair; concavity bounds gap rotation |
| **S7:** log-signature depth 2 | structural | the first order-carrying level |
| **S8:** his channels in her motor coordinates, slow and lived tied | structural | Principle 3 |
| **S9:** the body enters only through g(δ) and h(·), with zeros | structural | satiation |
| **S10:** lived regression linear in φ(p) ⊗ σ(λ), with the parity mask | structural | makes the lived half a 1-form (§2.2) |
| **S11:** Kronecker MN posterior, per parity | structural | cost (§2.5, F2) |
| **S12:** raw targets | structural | §7.1 |
| **S13:** sizes n_k, n_v, R, H, L, q, m_σ, g, r_e | structural (size) | — |

No constant names a situation or a behaviour.

---

## 13. Where the operation leaves room for the operator's switches (neutral; none decided)

| Switch | Where |
|---|---|
| `own.time` | c_θ beyond the trained gap range; a_0 and P_0 at points occupied in gaps; whether gap ticks produce lived writes (the gap's o_{k+1} includes its duration) |
| `ache.ages` | whether g's effect through a_0 keeps rotating or saturates; whether h_θ keeps raising write precision under a sustained deficit |
| `mourn.drains` | P_0 at absent points against retention by rotation; q_θ at the s of corrections tied to one person's features |
| `detach`, `letgo.operator` | forgetting (2.10) of feature directions keyed to one person's cues; the consolidation schedule, and whether consolidation may drop a settled lived law (§7.4) |
| `hostile.binds`, `bond.any` | g and b*; the tie S8; the priors Λ_{x,0} over person-feature directions (isotropic by default) |
| `L27`, `protest.valued` | the act scores only her own predicted deficits, and γ is innate. Whether her outputs are valued by their effect on him is not in the operation |
| K4 strictness | three separate masks: (i) whether his channels are targets in o (and so in lived writes); (ii) whether his increments drive R and J at all (first-order writes); (iii) whether his features enter x (place keys of lived writes). The operation separates them. CCC3's "not separable" verdict for CC5 is repaired by (ii) being its own mask |

---

## 14. Identity checks (/tmp/claude-0/cd4/checks.py; not validation)

| Check | Confirms | Result |
|---|---|---|
| K1 | the exact block exponential (2.4) | 3e-16 |
| K2 | the one-step bound of P3 over 3000 steps with gaps | 0 violations; ‖B‖ = 2.8 ≤ radius 5 |
| K3 | DeltaNet containment with no √(1−β) | 2e-16 |
| K4 | retrace = conjugated J; the write is carried home, not negated | 0; 5e-15 |
| K5 | the anti-write of a signed write under dissipation (P1's contrast) | residual = C(e^{−P} − I) to 2e-16 |
| K6 | no erase floor means unbounded growth of the delta rule | √401 exactly |
| K7 | EKF at frozen P = ηI is the gradient step | relative difference 1e-4 |
| K8 | the lived odd part is a 1-form (sign flip) | 0 |
| K9 | MN-RLS equals ridge | 2e-15 |

---

## 15. Sources

**Confirmed this round by search:**
- Chevyrev, I. and Lyons, T. Characteristic functions of measures on geometric rough paths. Ann. Probab. 44(6) 2016; arXiv 1307.3580.
- Ollivier, Y. Online natural gradient as a Kalman filter. Electron. J. Stat. 12(2) 2018; arXiv 1703.00209.
- Ritter, H., Botev, A., Barber, D. Online structured Laplace approximations for overcoming catastrophic forgetting. NeurIPS 2018; arXiv 1805.07810.
- Wang, K. A., Shi, J., Fox, E. B. Test-time regression. JMLR 27 (2026); arXiv 2501.12352.
- Irie, K., Schlag, I., Csordás, R., Schmidhuber, J. Going beyond linear transformers with recurrent fast weight programmers. NeurIPS 2021; arXiv 2106.06295.

**From the parents and critics, not re-read:**
- Walker et al. 2025 (SLiCE, arXiv 2505.17761); Walker et al. 2024 (Log-NCDE); Kidger et al. 2020; Lou, Li, Ni 2024 (TMLR).
- Merrill, Petty, Sabharwal 2024; Grazzi et al. 2025; Siems et al. 2025.
- Sarkar et al. arXiv 2610.34945; arXiv 2610.37656, 2601.05240; Zenodo 18883346, 18247940.
- Lai and Bernstein arXiv 2404.10844; Zhang et al. 2019 (online DMD); Gated KalmaNet arXiv 2511.21016; Kalman Linear Attention arXiv 2602.10743.
- Barrau and Bonnabel 2017; Arjovsky et al. 2016; Chang et al. 2019.

**From prior reading:**
- Martens and Grosse 2015 (K-FAC, ICML); Lohmiller and Slotine 1998 (contraction analysis, Automatica); Ba et al. 2016; Miconi et al. 2018.
- Sun et al. 2024 (TTT); Behrouz et al. 2025; Attias 2003; Toussaint 2009; McClelland, McNaughton, O'Reilly 1995.
