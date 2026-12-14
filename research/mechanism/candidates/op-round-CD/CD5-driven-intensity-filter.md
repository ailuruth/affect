# CD5: The driven intensity filter. An unnormalised measure of causes, filtered by a tempered intensity update and moved on a plastic metastable landscape, with one joint Lyapunov function

Designer CD5, round CD (deepening; slot "the driven landscape repaired, as a transport filter"; parents CC6 and CC3). Written 2026-12-14.

**Binding sources.** I read these first and am bound by them:
- 00-brief.md of this round;
- problem-core-operation.md;
- brief.md (Goal, Long-term goal, Principles);
- problem-internal-state-v2.md and constraints.md §1–3;
- the parents CC6-driven-landscape.md and CC3-unbalanced-transport-state.md;
- all three critiques of round CC (critic-CCC1.md, critic-CCC2.md, critic-CCC3.md).

I worked independently of the other CD designers.

**No validation was run.** I ran no simulation, scripted partner, gate or benchmark. The only computations are six identity checks, C1–C6, in /tmp/claude-0/cd5/checks.py (§13). Each checks a single equation used below.

---

## 0. The operation in one paragraph

Her state is an **unnormalised intensity measure** μ on a learned latent space Z. Read μ as the first moment of a Poisson process of *causes*: μ(A) is how many causes she holds in region A of content.
- Causes are **parts**, so several can be held at once.
- A spread of mass is uncertainty about where one cause is.

Each cause moves on a **landscape**. The landscape is a sum of log-sum-exp well systems, one per learned block of coordinates, so it composes factorially. It also has circulation, a learned non-reciprocal drive between wells, and a reaction part. In that reaction part, causes die where no well holds them, and the landscape's untracked resting population can be recruited.

When typed items arrive in a channel, the update is the intensity (PHD-type) Bayes factor Γ, which is a softmax of each item over the causes plus a null "new cause". A learned per-channel share κ_c of log Γ is applied at once as **selection**, and it *accumulates*. The rest, 1 − κ_c, is **held as a potential** for the item's own validity time and has to be traversed by **transport**. Δt only says how long to run her free dynamics.

The landscape is the slow part of the same state. It is written by descent of the same functional Φ that the fast state descends. In silence, and at any held present without the drive, Φ is a joint Lyapunov function of the particle–landscape state.

The act is a selection on her own efference. It is scored under a need-tilted copy of μ that is used once and then discarded, and the score includes the integrated relief the act predicts until her own dynamics forget it. Nothing in the operation names a situation or a behaviour.

**The one-line form.** With 𝓛_M the free generator of §2.3 (transport, reaction and drive) and 𝒜_{c,t} the arrival map of §2.4,

  **μ_{t} = 𝒜_{c_t,t}^{κ} ∘ exp(Δt_t · 𝓛_{M, h_{t−1}}) μ_{t−1},   M_t = M_{t−1} − 𝐆 ∇_M Φ(μ, M)·Δt  (+ the drive's Poisson step).**   (O)

---

## 1. Objects

| Object | Space / shape | Kind |
|---|---|---|
| latent point | z ∈ Z = ℝ^d, d ≈ 128 | |
| blocks | orthonormal projections P_b ∈ ℝ^{d_b×d}, b = 1..B (Σ d_b ≤ d), z_b = P_b z; the complement z_⊥ has only U_0 | learned (outer) |
| **state (fast)** | μ_t ∈ M_+(Z); particle form Σ_i m_i δ_{z_i}, i ≤ N_max ≈ 256, m_i ≥ 0 | state |
| **landscape (slow)** | per block b: K_b wells (c^b_m ∈ ℝ^{d_b}, depth b^b_m, diagonal precision Λ^b_m, count n^b_m); background well 0 of depth 0 | state (plastic) |
| drive | α^b ∈ ℝ_{≥0}^{K_b×K_b}, sparse over the k_nb nearest wells; optional cross-block conditioning β^{b←b′} (§2.3) | state (plastic) |
| experience | per tick, per typed channel c: a finite set of items U_{t,c} = {u_a} ⊂ ℝ^{p_c}, an availability mask, and each item's validity time d_c (sensor frame period) | input |
| channels | his face, head, gaze, prosody; his words; her own face and voice efference; her words; body (observed interoceptive values); timing. Typing follows constraints.md §1 | |
| slow parameters θ | decoders G_c: Z → ℝ^{p_c}, with G_{his face} = G_{her face} := G_F; precisions Π_c; detection fields p_c: Z → (0,1); U_0; mobility D; circulation Q = LRᵀ − RLᵀ; κ_c ∈ [0,1]; gains ζ_c ≥ 0; resting scale λ; background death rate γ_0; interaction kernel W_θ; readout R_θ; act temperature κ_o | learned (outer) |
| innate | body set points h*_k, spreads σ_k, the physical output box Y | given (Principle 6) |

The body enters the state **only as observed values in an interoceptive channel**, through its decoder G_B. The set points h* never enter the state's energy (§2.6). His face and her face are explained by **different causes**, decoded through one face decoder G_F (§2.5).

---

## 2. The operation

### 2.1 The landscape and the functional Φ

Each block carries wells:

  V^b(z_b) = −log(1 + Σ_m exp(b^b_m − ½‖z_b − c^b_m‖²_{Λ^b_m})),  r̃^b_m(z_b) = that well's softmax responsibility (r̃^b_0 for the background).

The free energy of a cause and the resting intensity are

  E^free_M(z) = U_0(z) + Σ_b V^b(P_b z),  π^free_M(z) = λ e^{−E^free_M(z)}.

With a held present h (§2.4) and a symmetric, bounded learned interaction W_θ(z, z′), **the one functional** is

  **Φ(μ, M) = ∫ μ (E^free_M + h + log(μ/λ) − 1) + ½ ∬ W_θ dμ dμ + λ ∫ e^{−E^free_M}.**   (Φ)

Read it in three parts:
- **The Poisson negative log-likelihood of her state under her own resting landscape.** For a configuration, this is ∫ intensity − Σ log intensity(z_i), which here is λ∫e^{−E^free} + ∫μ(E^free − log λ).
- **The coupling to what the present still holds** (h).
- **Minus the entropy of her state**, plus the interaction between causes.

Its first variation is δΦ/δμ = log(μ / π_W[μ]), with π_W[μ] := λ e^{−E^free − h − W∗μ}.

### 2.2 Why Φ, and not CC6's ℱ or CC3's F

- **CC6's ℱ** = ∫ρE + ∫ρ log ρ is a functional of a normalised ρ, with the landscape fixed. Its plasticity was a separate rule with no common function, which is why CC6 had no joint Lyapunov function.
- **CC3's F** was an entropic UOT whose product reference left a rent εν(U) and a steady mass ≠ present mass. Its outer loss was a different (debiased) function (CCC1 CC3 S2).
- **Φ** is one functional of the pair (μ, M). Fast transport and reaction descend it in μ (§3.3). Plasticity descends it in M (§2.7). The term λ∫e^{−E^free} supplies the negative phase.

### 2.3 The free generator: transport, reaction, drive

Between arrivals each cause follows

  dz = [ −(D + Q)∇_z(E^free + h + W∗μ) + D F^nc(z) ] dτ + √(2D) dB_τ,

and the intensity has a **linear birth–death reaction**:

  ∂_τ μ|_react = γ(z) ( π_W[μ] − μ ),   γ(z) = γ_0 Π_b r̃^b_0(z_b).

So the full density law between arrivals is

  **∂_τ μ = ∇·(μ (D+Q) ∇ log(μ/π_W[μ])) − ∇·(μ D F^nc) + γ (π_W[μ] − μ).**   (G)

The parts:
- **−D∇(·): dissipative transport.** This is the Wasserstein part.
- **−Q∇(·): circulation.** It leaves π_W stationary and adds currents (Ma, Chen and Fox 2015).
- **F^nc(z) = Σ_b P_bᵀ Σ_m r̃^b_m(z_b) Σ_{m′} α^b_{mm′}(z) (c^b_{m′} − c^b_m):** the non-reciprocal drive, CC6's.
  - Its optional cross-block conditioning α^b_{mm′}(z) = α^b_{mm′} + Σ_{b′≠b} Σ_j r̃^{b′}_j(z_{b′}) β^{b←b′}_{mm′j} lets the order in one block depend on the well occupied in another. That is the coupled-HMM form (Brand 1997), as opposed to the factorial HMM (Ghahramani and Jordan 1997).
- **γ(π_W − μ): reaction.**
  - Causes die where *no* block's wells hold them: γ is non-zero only where every block is in its background.
  - In that same region the resting population is restored.
  - Inside any well the death rate is exponentially small. **A held cause persists until it leaves its wells**, at Kramers rates (§3.7). There is no decay constant for held content.
  - γ_0 sets only how fast unheld content (outside every well) is cleared, and that is identifiable from minute-scale data.

**The reaction is a gradient flow of Φ.** Write it as −𝕂(μ) δΦ/δμ with the Onsager operator 𝕂 = γ·Λ_log(μ, π_W), where Λ_log(a, b) = (a − b)/(log a − log b) is the logarithmic mean. This is Mielke's gradient structure for detailed-balanced reaction–diffusion (Mielke 2011, WIAS preprint 1485; Liero and Mielke 2013; Maas 2011 for Markov chains).

So **(G) without F^nc is a WFR-type gradient flow of Φ**: Wasserstein transport with mobility D, plus log-mean reaction with rate γ, plus the skew Q. Check C2 gives dΦ/dt = ∫γ(log μ − log π_W)(π_W − μ) ≤ 0, with a finite difference that agrees to 9 digits.

### 2.4 The arrival: an intensity Bayes factor, split between selection and transport

Take a tick with items U_{t,c} = {u_a}_{a=1..A} in an available channel c, with likelihood g_c(u | z) = 𝒩(u; G_c(z), Π_c^{−1}) and detection p_c(z).

**Untracked resting mass (the source of births).** For block-well cell m, the free resting intensity minus what she holds there is

  ϖ_m = [ Π^free_m − P_m ]_+,  Π^free_m = ∫ r̃_m dπ^free,  P_m = ∫ r̃_m dμ,

carried at that well's local equilibrium 𝒩(c*_m, H_m^{−1}). The background is a cell of its own. The birth evidence of an item is

  β_c(u_a) = Σ_m ϖ_m ∫ p_c g_c(u_a | z) 𝒩(z; c*_m, H_m^{−1}) dz

(Laplace, or a few importance samples).

**Per-item normaliser (the predictive intensity of item a):** K_a = ∫ p_c g_c(u_a | ·) dμ + β_c(u_a).

**The intensity factor (PHD-type update; Mahler 2003; Streit and Stone; García-Fernández and Vo):**

  Γ_{c,t}(z) = 1 − p_c(z) + Σ_a p_c(z) g_c(u_a | z) / K_a.

It has two parts:
- the factor 1 − p_c is **evidence of absence**: the channel is on, and a cause that should be visible there was not matched;
- each term p_c g_a / K_a is item a's **softmax over the held causes plus a null key**, where the null key is "a cause not yet held", with weight β_a.

**Born mass:** ν^born_{c,t}(dz) = Σ_a Σ_m ϖ_m p_c g_c(u_a | z) 𝒩(z; c*_m, H_m^{−1}) dz / K_a, whose total mass is Σ_a β_a/K_a.

**The arrival map, with a learned share κ:**

  **𝒜^κ_{c,t}: μ ↦ Γ_{c,t}^{κ_{c,t}} · μ + κ_{c,t} ν^born_{c,t}**  (selection; accumulates)
  **h ← h + (1 − κ_{c,t}) (−log Γ_{c,t}) on [t, t + d_c)**  (held potential; must be traversed)

The share κ_{c,t} is κ_c ∈ [0,1], raised by need relevance (§2.6, at satiation exactly κ_c).

Notes:
- An unavailable channel contributes no factor and no potential. That is **absence of evidence**, separated from evidence of absence by sensor typing, not by situation (CC3's distinction kept).
- Several channels in one tick compose multiplicatively. Each has its own plan, so one cause can be co-explained in several channels (CC3's binding argument, kept).
- The held potential lasts for the item's own validity d_c, a sensor fact such as the frame period. When no new item arrives, the channel's potential ends. **So every gap runs on E^free. No present is extrapolated across it, and Δt is never the present's mass** (repair of CC3 S1 / CCC3 S2, and of the coupling ambiguity in CCC1 CC6 S2).

### 2.5 Self and other

- Her face efference and his face are costed through the **same decoder G_F**. That is Principle 3: his face is read in the coordinates of her own face.
- The two channels have **separate learned detection fields** p_{his F}, p_{her F}. A cause that explains his face is a different point of Z from the cause that explains hers, unless the learned fields make one cause visible in both. So **his face is not assumed to equal hers** (repair of CCC3 CC6 S2).
- **Reading him through her body.** The cause explaining his face has a body decoding G_B(z): the interoceptive state her own body would have in that content.
  - Whether that prediction is *tested* against her interoception is the learned field p_B(z) at that cause.
  - Contagion (his face moving her body predictions) is therefore learned co-explanation, neither built in nor forbidden.
- **Mirroring** can emerge through the interaction W_θ. It is a learned symmetric kernel, bounded, with low rank: W_θ(z, z′) = −Σ_r a_r φ_r(z) φ_r(z′), with a_r of either sign. It can learn to attract causes visible in her face channel toward causes visible in his. Nothing requires it.

### 2.6 Needs: a discarded copy, exact satiation, and the wish closed

Let δ_{k,t} be the observed deviation of innate body variable k. The deficit-gated need cost of a cause at z is

  u_t(z) = ½ Σ_k g_k(|δ_{k,t}|/σ_k) (G_{B,k}(z) − h*_k)²,  g_k learned, monotone, g_k(0) = 0.

Its value function under her free dynamics is

  v_t = (−𝓛_0^†)^{−1} u_t,  i.e. v_t(z) = 𝔼_z ∫_0^{T_death} u_t(Z_s) ds.

Here 𝓛_0 is the linear part of (G) in silence: transport plus death, without births or W. Since γ_0 > 0 and the background is reachable, −𝓛_0 is invertible. v is the need cost that a cause at z would carry over its remaining life under her free dynamics. The horizon is **her own lifetime spectrum**, and no horizon constant appears. At the coarse level this is a linear solve on the well chain: v = (Γ_death − K_θ)^{−1} ū.

**Uses of the need** (all inside the operation; none writes):
1. **The act** (§2.8) is scored by ⟨v_t, Δμ⟩ under the act's predicted change.
2. **Salience.** The selection share of an arrival is κ_{c,t} = κ_c + (1 − κ_c) tanh(ζ_c |⟨v_t, 𝒜_{c,t}μ − μ⟩|).
   - An arrival relevant to the need, *in either direction*, is absorbed more by selection (accumulated) and less by lagging transport.
   - The rule is **unsigned**, so it prefers neither relieving nor aggravating content. A need selects what is taken in strongly, not what is believed.
3. **Read-outs** of the need-tilted copy μ^a_t = μ_t e^{−u_t}, used once and discarded.

**Proposition W (wish closed; exact satiation).**
- (i) u_t, v_t and the tilt vanish identically when δ = 0, so the need has zero effect at satiation.
- (ii) h* and δ enter E^free, h, Γ, ν^born and the plasticity statistics only through |⟨v_t, Δμ⟩| in κ_{c,t}. With ζ = 0 the evidence state and every write are exactly independent of (h*, δ).
- (iii) With ζ > 0, swapping an arrival that relieves the deficit for one that aggravates it by the same |⟨v, Δμ⟩| changes nothing in κ. So no statistic that writes prefers content in which the deficit is relieved.

The body's observed values are an ordinary interoceptive channel, so her belief about her body is the posterior given what her body reports. **She does not believe her body is nearer its set point than observed.** CCC3's E1 bias (0.8 believed against 1.0 observed) cannot arise, because no term pulls belief toward h*.

### 2.7 Plasticity: descent of the same Φ, with earned step sizes

The landscape's derivatives of Φ are exact (check C1, with a finite difference agreeing to 8 digits):

  ∂Φ/∂b_m = Π^free_m − P_m,  ∂Φ/∂c_m = −∫ (μ − π^free) r̃_m Λ_m (z_b − c_m),

and similarly for Λ_m. The rules, per block and well, over an interval Δt, are:

- **Depth:** b_m ← b_m + (Δt / n_m) (P_m − Π^free_m).   (P1)
- **Centre:** c_m ← c_m + (Δt / n_m) [∫ μ r̃_m (z_b − c_m) − ∫ π^free r̃_m (z_b − c_m)].
  - The second integral is ≈ Π^free_m (c*_m − c_m) by Laplace, which is zero for a well whose minimum is its centre.
  - The precision follows the same pattern in second moments, clipped to the stability cap.   (P2)
- **Counts (no time constant):** n_m ← e^{−k^out_m Δt} n_m + Δt P_m.
  - k^out_m = Σ_{m′} k_{mm′} is the well's own Kramers exit rate (§2.9).
  - **A well's evidence is forgotten at the rate at which she leaves it.** This replaces CC6's τ_n (CCC3 m1).
- **Drive:** log k_{mm′} = log ν_{mm′} − [B_{mm′} − W^nc_{m→m′}(α)]_+, which is linear in α on its active set.
  - W^nc_{m→m′} = ∫_0^{s*} F^nc(γ(s))·γ′(s) ds, with the mobility removed (CCC1 m2).
  - α is fitted by **recursive Fisher scoring of the Poisson log-likelihood** of the observed jumps n̂_{mm′} against the exposure ê_{mm′} = Δt k_{mm′} P_m:
    - F_α ← e^{−k^out Δt} F_α + Σ ê ∇log k ∇log kᵀ;
    - α ← [α + F_α^{−1} Σ (n̂ − ê) ∇log k]_+.   (P3)
  - So η_α is gone, and certainty in the drive is earned by exposure.
- **Recycling** by count comparison, as in CC6: the least-counted well moves to the background's held mass when the background count exceeds it. No threshold.

The step sizes 1/n_m are a positive diagonal preconditioner. So (P1)–(P2) are **descent of Φ in M**, which is what §3.3 needs. The fixed point of (P1)–(P3) is CC6's: her free dynamics reproduce the intensity at which living held her, and the order in which it moved her. CCC2 m2 is right that this is the moment-matching fixed point of maximum likelihood, the same contrast as Boltzmann learning. "Anticipation" is its reading. Hopfield, Feinstein and Palmer's "unlearning" (1983) is the opposite-sign rule.

Plasticity reads μ only (the evidence state), never μ^a, u or v.

### 2.8 The act

Her output channel o (face actuators, voice parameters) is a channel like the others, with the efference copy as its items. Candidates y_j ∈ Y are drawn from her habitual predictive density q_o(y | μ_t) = ∫ p_o g_o(y | z) dμ_t / ∫ p_o dμ_t (mean-shift modes). Each is scored by

  𝒮_t(y) = −log q_o(y | μ_t) + ⟨ v_t, 𝒜_{o,t}^{κ_o}[y] μ_t − μ_t ⟩,

and the act is sampled ∝ exp(−𝒮_t(y_j)).

The terms:
- **The first term is habit,** the attention read of CC3 §6 without Sinkhorn biases: a Hopfield / mean-shift retrieval with mass priors.
- **The second term is the need-integrated relief** of the change her own act would make to her state, carried through her free dynamics until it is forgotten. Through the drive F^nc, what tends to follow a content in her lived experience is part of that propagation. So the act can select content whose lived consequences, as her landscape anticipates them, relieve a deficit **beyond the next tick** (the objection raised against CC2, which binds every act).

At satiation the second term is zero and she acts by habit alone. The act is computed on a copy. The state is updated only when the produced y actually arrives as efference.

Nothing here optimises his channels. The score sees his face only through what her landscape learned follows her own content (L27's place, §12).

### 2.9 Integrating the free generator over any interval, with no hidden constant (CCC1 CC6 S2)

Two regimes are chosen by a **protocol fact** (whether any held potential is active), never by a time constant.

**(a) Held present active** (within validity windows; continuous streaming).
- Local-linearisation steps (Ozaki; Jimenez): z ← z* + e^{−A(z)τ}(z − z*) + ξ, where A = (D+Q)∇²Ê at the current point.
- This is exact for quadratic energy. Its error goes to zero with the step, which is chosen by error control.

**(b) Silence** (no channel valid; E = E^free). Each particle's block coordinates are assigned to the basin of largest responsibility, and then:
- **Within the basin, the exact OU map.** z_b ← c*_m + e^{−A_m τ}(z_b − c*_m) + ξ, with ξ ~ 𝒩(0, H_m^{−1} − e^{−A_m τ} H_m^{−1} e^{−A_mᵀ τ}) and A_m = (D+Q)H_m.
  - H_m^{−1} is the stationary covariance for every skew Q: A Σ + Σ Aᵀ = 2D at Σ = H^{−1} (check C3, to 3·10⁻¹⁶).
  - **Within-well lag decays at e^{−A_m τ}, never by redraw.**
- **Between basins, exact CTMC jumps** with the rates k_{mm′} of §2.7 (competing exponentials). After a jump, the particle continues by the OU map of the new basin from the saddle point s_{mm′}.
- **Reaction:** m_i ← m_i exp(−∫γ). Births at γπ^free are spawned in the background cell.

The rates use Kramers–Langer as in CC6 §2.6. They take CCC1's correction W^nc = ∫F^nc·dγ, and keep the stated approximations (a straight path and a 1-D prefactor), which can be refined by the string method and the full Bouchet–Reygner prefactor.

**The switch between (a) and (b) changes only discretisation error, not the modelled dynamics.** The coupling switches off exactly when its validity ends, which answers CCC1's "when do the couplings switch off".

### 2.10 Read-out

s_t = R_θ({(z_i, m_i, ϕ_{i,t})}_i), a learned set-attention pooling (CCC3's "learned read-out instead of a hand-picked list"). The per-particle features ϕ_{i,t} are:
- its selection log-factor log Γ(z_i);
- its held potential h(z_i) (lag);
- its well membership r̃(z_i);
- its born or held status.

The thermodynamic and filtering quantities are functionals of these features, so the pooling can learn them. Examples: the surprise −log K_a; the missed mass ∫p(1−Σ_a p g_a/K_a)dμ; the unexplained mass Σ_a β_a/K_a; the work and dissipated work of the held share. **None is a named variable.** Valence or arousal, if wanted, are learned read-outs (Principle 2).

---

## 3. Derivations

### 3.1 At κ = 1 the operation is a filter, and memory survives full reweighting (CCC1 CC6 S1)

At κ_c = 1 the held potential is zero, and each arrival applies μ ← Γμ + ν^born. This is the PHD update with the landscape's untracked resting intensity as its birth term and 1 − p as missed detection. Between arrivals the prediction is (G).

The PHD update is the exact first moment of the multi-cause posterior when the predicted process is Poisson. It is closed by the KL-optimal Poisson projection (Streit and Stone; García-Fernández and Vo). So **κ = 1 is an assumed-density Bayes filter on a Poisson process of causes, whose motion model is her landscape.**

Evidence **accumulates**: Γ multiplies the existing intensity and does not remove the previous tick's factor. CC6's selection by ΔE = ℓ(x_t) − ℓ(x_{t−1}) is gone.

**Special case: one cause.** Take p_c ≡ 1, one item per tick, ϖ = 0 (nothing untracked) and γ = 0. Then K = ∫ g dμ and μ⁺ = g μ / K, which is Bayes' rule on a unit mass. With one quadratic well and a linear-Gaussian decoder, it is the continuous–discrete Kalman filter.

Check C5 repeats CCC1's E21 (the same observation every tick, prior variance 0.5, observation variance 0.5). The variance goes 0.25, 0.167, 0.125, which equals the Kalman values to 4 digits, and the mass stays exactly 1. CC6's κ = 1 kept 0.5 for ever.

The Kalman–Bucy and FIVO claims of CC6 are withdrawn. The statement now made is the one above.

### 3.2 The lag–evidence identity (CC6's lag identity, generalised)

Write μ = ψ · π_W, with F^nc = 0 and W fixed during the step.

**At an arrival.** μ is multiplied by Γ_t^κ (births aside). The held potential h rises by −(1−κ) log Γ_t, so π_W is multiplied by Γ_t^{1−κ}. Hence

  **ψ ← ψ · Γ_t^{κ} · Γ_t^{−(1−κ)}.**

The selection share raises ψ where the items are (evidence). The held share lowers it there: the present has moved her equilibrium toward the items, and she is not there yet. That deficit is CC6's lag relative to the present.

**During the validity d_c.** Transport acts on ψ through the π-adjoint generator. In linear response, a component of the lag on a relaxation mode j with rate λ_j is absorbed by the fraction f_j = 1 − e^{−λ_j d_c}.

**When the validity ends.** π_W is divided by Γ^{1−κ} again. The part of the lag that transport did *not* absorb disappears with it. The part that it did absorb, (1−κ) f_j log Γ on mode j, now stands as displacement relative to her free landscape.

**Afterwards.** All remaining departures decay at the relaxation spectrum (position) and at the reaction spectrum (amount).

So, relative to her rest state, an arrival leaves

  **log ψ ≈ κ log Γ (accumulated evidence) + Σ_j (1−κ) f_j [log Γ]_j (absorbed transport work),**

and both then decay only through where she is:
- position memory decays at the landscape's relaxation spectrum (seconds within a well, Kramers times across barriers);
- amount memory decays at the reaction spectrum, which is effectively zero inside wells.

Relative to the present, the unabsorbed part Σ_j (1−κ) e^{−λ_j d_c}[log Γ]_j is CC6's lag. The two readings are the same identity seen from the present and from rest.

Consequences:
- Fast modes absorb an arrival's transport share almost fully within one frame. Slow, barrier-crossing modes absorb little of a single frame, but sustained input keeps adding to them.
- So a brief input leaves its transport share in fast, soon-forgotten coordinates. A sustained one also moves slow ones.
- **κ_c chooses, per channel, how much of each arrival becomes evidence (independent of duration) and how much becomes work, whose lasting part scales with how long the input is sustained.** At κ = 0 the design is CC6's pure transport. At κ = 1 it is the filter of §3.1.

That a filter forgets old observations at the mixing rate of its dynamics is filter stability (Atar and Zeitouni 1997; Chigansky). Here, that rate *is* the learned landscape. **κ_c now chooses, per channel, how much of each arrival becomes lasting evidence and how much becomes transient work.** At κ = 0 the design is CC6's pure transport. At κ = 1 it is the filter of §3.1.

### 3.3 One Lyapunov function for the joint particle–landscape state

**Proposition L.** Take a held present h that is constant over an interval, F^nc = 0, any constant skew Q, any symmetric bounded W, and plasticity (P1)–(P2) with the fine negative phase Π^free. Then

  dΦ(μ_τ, M_τ)/dτ = − ∫ μ ‖∇ log(μ/π_W)‖²_D − ∫ γ (log μ − log π_W)(μ − π_W) − Σ_m (1/n_m) [(∂Φ/∂b_m)² + …] ≤ 0.

Proof sketch:
- **Transport.** ∂μ = ∇·(μ(D+Q)∇δΦ). The Q quadratic form vanishes, and the W term is the McKean–Vlasov variation (symmetric W).
- **Reaction.** (a − b)(log a − log b) ≥ 0; check C2.
- **Plasticity.** Φ depends on M only through E^free and λ∫e^{−E^free}, and ∂_b of the latter gives exactly the negative phase Π^free_m (check C1). A positive-definite preconditioner keeps descent.

At an arrival Φ jumps. The jump is the work done by the arrival (the selection and the change of h), which is CC6's thermodynamic reading of experience, now on the joint state.

**What the Lyapunov function shows.**
1. **No limit cycles or chaos** of the joint (μ, M) system at fixed present without the drive. Every trajectory approaches stationary points of Φ. Rhythm and order can come only from F^nc, from Q acting inside the transport, and from the world.
2. **Silence has a continuum of rest points.** With h = 0, minimising over μ gives μ = π^free_M and Φ = 0 for *every* landscape (check C6). During a silence, relaxation (μ → π^free_M) and plasticity (M toward μ) are a joint descent that stops on this continuum, somewhere between the pre-gap state and the pre-gap landscape.
   - If plasticity runs in gaps, a lingering state is consolidated into the landscape. If it does not, the landscape is unchanged and the state relaxes into it.
   - This is the exact place of `own.time` and `ache.ages` (§12). It is a property of Φ, not of a numerical scheme.
3. **Self-fulfilling basins (CC6 F3) are local minima of Φ.** They are not runaways. With h informative, the minima move with the present. With weak coupling (small Π, small p) they are entrenched. That is now a statement about Φ's landscape, open to analysis.

**With F^nc ≠ 0** the drive does housekeeping work, and dΦ/dτ ≤ ∫ μ ⟨D F^nc, ∇ log(μ/π_W)⟩. That is bounded by ‖F^nc‖·(Φ's own dissipation)^{1/2}, but it is not sign-definite. The joint Lyapunov property then holds only for the reversible part. The drive's own rule (P3) is ascent of a concave Poisson log-likelihood, a separate monotone quantity. I give no Lyapunov function for the full non-reversible joint system. This is a real limit, and it is the price of order (§3.6).

### 3.4 Factorial composition: product landscapes

With U_0 separable over blocks, D and Q block-diagonal, and the reaction off (inside wells, γ ≈ 0):
- The silent generator is a sum of block generators. The semigroup factorises, e^{τ𝓛} = ⊗_b e^{τ𝓛_b}.
- The relaxation spectrum is the **Minkowski sum** of the block spectra. The coarse chain is the Kronecker sum K = ⊕_b K_b (check C4: spectra agree to 8·10⁻¹⁵, and the joint survival equals the product of block survivals).

Consequences:
- **K_1·K_2·… joint basins from Σ_b K_b wells.** The parameter count is linear in the factors, the number of represented configurations is multiplicative. This repairs CC6's §4 gap ("two factors need K_1K_2 wells").
- **Conjunctions are forgotten faster than their parts.** An injection that is not separable (a decoder that mixes blocks) has components on products of eigenfunctions φ^{(1)}_j ⊗ φ^{(2)}_k, which decay at λ_j + λ_k. Memory of a conjunction therefore lasts at most as long as its shorter-lived part.
- **Power laws compose by adding exponents.** Joint survival is S = Π_b S_b, so if S_b ~ τ^{−a_b} then S ~ τ^{−Σa_b}.
- **Order across blocks** needs the cross-block drive β^{b←b′}. That breaks the product form exactly to the extent that order is learned across factors. The reaction couples blocks only through γ, which acts only where every block is in its background.

### 3.5 Births and the two surprises, with Bayes semantics (CC3's gains kept, its defects removed)

- **Derived births.**
  - The share of item a that goes to a new cause is β_a/K_a. That is the posterior probability that the item came from a cause not yet held.
  - The prior for where such causes can be is **her own landscape's untracked resting mass**, so no birth intensity is designed.
  - This replaces CC3's cone threshold 2δ²/Δt. That threshold made births tiny (∝ Δt³, CCC1 m1) and tied them to the tick length.
  - The modify-or-create boundary is now content-located. An item is "new" where the state explains it less than the landscape's untracked mass would. It is not new where held mass explains it. And it is easier to reawaken where she has lived but holds nothing now.
- **The rest state is not counted twice.** At rest μ = π^free, so ϖ = 0 and no births come from the rest population, which is already held.
- **Two surprises.** The missed mass ∫p(1 − Σ_a p g_a/K_a)dμ (expected, not met) and the unexplained mass Σ_a β_a/K_a (met, not expected) are PHD's missed-detection and birth terms. They stay distinct, as CC3 required, and now carry posterior semantics.
- **Mass is bounded.** Since x^κ ≤ 1 + κ(x − 1) for κ ≤ 1, and Σ_a (∫p g_a dμ + β_a)/K_a = A, one arrival raises mass by at most κA, and missed detections lower it. In silence, mass relaxes toward ∫π_W, which is bounded because W is bounded. This repairs CCC1 CC3 m4 at the level of a per-step inequality.
- **Steady mass = number of causes.** A cause detected once per frame keeps mass 1 at any frame rate (C5). This repairs CCC1 CC3 S2 (CC3's steady mass was off by the entropic bias).

### 3.6 Order needs a non-gradient drive: now a theorem with its exception

For any dynamics with Gibbs invariant measure (the D and Q parts), the metastable limit chain is **reversible**, prefactor included. This is Lee and Seo, *Non-reversible metastable diffusions with Gibbs invariant measure* I (PTRF 2022: Eyring–Kramers, with non-reversibility only speeding transitions) and II (J. Stat. Phys. 2022: convergence to a reversible chain on the deepest valleys).

CCC1's Stokes identity adds the exception. The net coarse current across an interface equals q·π(junction), which is exponentially subleading only when the junction where three basins meet lies above the saddles. A learned landscape with a low junction can let Q carry order.

So a learned order between regimes needs F^nc, or a low junction, and in either case shows up as entropy production. CC6's §3.6 is replaced by this citation and condition (CCC2 m1, CCC1 m1, CCC3 m4).

### 3.7 Time scales

- **Within a well:** the eigenvalues of A_m = (D+Q)H_m, exact (§2.9).
- **Across barriers:** Kramers, k ≈ ν e^{−[B − W^nc]_+}, exponential in learned geometry.
- **Of mass:** the background death rate γ_0, reached only by leaving every well.
- **Power laws are transmitted, not generated** (CCC2 m3). Under (P1), depths track log-occupation, so a heavy-tailed occupation gives exponential depths and, through Bouchaud's trap model, power-law escape times.
- **Under composition**, the exponents add (§3.4).

The operation does *not* generate a power law from rate uncertainty, as CC1's frailty does. Where that is wanted, the Kramers rate of a well can serve as the prior mean of a Gamma posterior over its exit rate, fitted from observed exits. That is CCC3 §10's interface to CC1, left as room.

### 3.8 Salience as linear response (a reading, CCC2 m4, with CCC1 m3's sign)

At κ = 1 and equilibrium, the sensitivity of a read-out A to a shift δ of channel c is

  ∂⟨A⟩/∂δ = −Cov_μ(A, e_c),  e_c = Π_c(x_c − G_c(z)).

This is linear response of an exponential-family tilt, given as a reading and not claimed as new. Need-conditioned salience proper is the unsigned gain κ_{c,t} of §2.6.

---

## 4. Every serious objection against the parents, and its answer

| Objection | Answer here | Status |
|---|---|---|
| CCC1 CC6 S1: κ = 1 is memoryless; the Kalman–Bucy limit is false | Selection accumulates log Γ, and the held share is withdrawn after its validity. κ = 1 is the PHD/Bayes filter; one cause gives Kalman (C5). The lag identity is generalised (§3.1–3.2) | **holds** |
| CCC1 CC6 S2: the fine/coarse switch is a hidden constant that erases within-well memory | The regime is chosen by protocol (held potential on or off). Silence uses the exact OU map per basin plus exact CTMC jumps, with no redraw. Couplings end at the item's validity (§2.9) | **holds**, inside the Laplace (harmonic-well) approximation |
| CCC2 CC6 S1: κ's novelty against WFR, birth–death Langevin and particle flows | (G) is written as a WFR-type flow with log-mean reaction (Mielke). Claimed as new only: per-channel κ as *evidence versus transient work*, the lag–evidence identity, and the joint Lyapunov Φ (§8) | holds |
| CCC3 CC6 S1: the body term is a wish prior, satiation fails, centres learn the bias | No body set point is in any energy. The body is an observed channel. The need acts only through the deficit-gated u, v (zero at satiation) on a discarded copy and an unsigned gain (Prop. W) | **holds** (exact at ζ = 0; sign-symmetric at ζ > 0) |
| CCC3 CC6 S2: self and other in one latent | Causes are parts. His face and her face are explained by different causes through one decoder, with separate detection fields. Mirroring is a learned W (§2.5) | holds |
| CCC3 CC6 S3: no act | The act is selection on her efference, scored by habit plus need-integrated relief through her own free dynamics (§2.8) | holds. The relief is predicted only through her landscape, not through a model of him |
| CCC1 CC3 S1 / CCC3 CC3 S2: one Δt does three jobs; the gap is decided by the scheme | Δt is only the length of the free semigroup. An item's mass is one observation. Gaps run on E^free exactly; held content persists by Kramers exit, not by a step formula | **holds** |
| CCC1 CC3 S2: the entropic bias; two functions | No entropic UOT. The arrival's normalisers K_a are the predictive intensities, so the inner step and the outer log score are one function (§6). Steady mass = cause count | holds |
| CCC2 CC3 S1: proximal-filter line missing; PHD as analogy only | PHD is now a containment (κ = 1). Halder and Georgiou (Fisher–Rao and Wasserstein proximal filters) and the feedback particle filter are cited as the closest gradient-flow filters (§8) | holds |
| CCC3 CC3 S1: the wish problem | As CCC3 CC6 S1: no need atom is ever presented to the evidence step | holds |
| Brief: a Lyapunov function for the joint state | Φ, under F^nc = 0 (§3.3) | **partly**: with the drive it is only a bound |
| Brief: product landscapes | §3.4 | holds for separable U_0, D and Q; the cross-block drive breaks the product exactly where order crosses blocks |

Minors:
- **CC6.**
  - m1: Stokes condition (§3.6). m2: ∫F^nc·dγ (§2.7). m3: the FDT sign (§3.8). m4: with Q the decay rate is at least the reversible one (stated, not used).
  - CCC2's minors: Lee and Seo cited; Hopfield–Feinstein–Palmer cited; power law "transmitted" (§3.7); FDT as a reading.
  - m5: CC6's nostalgia regulariser λ_diss is **dropped** (CCC3 m2: value-laden; CCC2 m5: unread equation). So nothing depends on the Still et al. identity.
  - CCC3 m1: τ_n replaced by the exit rate.
- **CC3.**
  - m1: births are no longer ∝ Δt³. m2: no implicit JKO sweeps, so no divergence. m3: capacity by GM-PHD-style moment-preserving merging; Φ descent is stated between merges.
  - CCC2 m1–m3: the cone threshold is dropped in favour of the Bayes birth share. The softmax limit: Γ's item terms are one-sided softmax with a null key ("attention sink"), and Sinkhorn two-sidedness is given up (§5).
  - CCC3 m1: η₀ is gone with the UOT. m2: learned read-out (§2.10). m3: order now comes from F^nc, not an age direction. m4: the act's efference mass is one item and has no gap dependence.

---

## 5. What it can represent, and its inductive bias

**Expressivity.**
- **Parts and hypotheses at once.** Two bumps of mass 1 are two causes. Two bumps of mass ½ are one cause in one of two places. CC6 could hold only hypotheses, CC3 only parts without posterior semantics.
- **Amount, with Bayes semantics:** an expected count of causes, with missed and unexplained mass as two surprises.
- **Location-dependent persistence** for both evidence and lag (§3.2). Time scales are exponential in learned barriers, and their spectrum composes by Minkowski sum.
- **Factorial regimes:** Π_b K_b configurations from Σ_b K_b wells, with conjunction forgetting as a derived property.
- **Learned non-reciprocal order** within and (optionally) across blocks.
- **Interaction between causes** (W): self-sustained clusters (CC3 §5.5) and mirroring as a learned attraction.
- **Low-dimensional ablations,** each removing one capability:
  - N_max = 1, one block, one well, κ = 1 gives a continuous–discrete Kalman filter (a linear SSM): no multimodality, no amount, no regimes;
  - B = 1 loses composition;
  - F^nc = 0 loses order (Lee–Seo);
  - κ ≡ 1 loses transient lag;
  - κ ≡ 0 loses accumulated evidence.

**What it cannot represent.**
- Verbatim recall after causes merge.
- Order beyond first-order Markov between wells plus lag.
- Calibrated uncertainty beyond the Poisson approximation. The Poisson projection discards correlations between causes; CC3's two-sided capacity effect is given up for that.
- Day-scale rates not extrapolated through Kramers.

**Inductive bias, and why it fits an internal state.**
1. **What lasts is decided by where it sits.** Evidence and lag decay at the same learned relaxation spectrum. Amount decays only where no well holds it.
2. **She rests as living made her.** In silence μ → π^free_M, and Φ = 0 on the whole continuum of such rests.
3. **Experience is partly believed and partly endured,** per channel (κ).
4. **Wanting never changes believing** (Prop. W). Need selects how strongly arrivals are taken in and what she does, never their content.
5. **Order costs entropy production.**

---

## 6. Learning

**Outer objective (slow θ; offline on Seamless, slow replay in living).** The predictive log score of every arrival under the pre-arrival intensity. For the Poisson model of channel c's item set:

  J(θ) = − Σ_t Σ_{c available} [ Σ_a log K_{a,t} − ∫ p_c dμ^-_t − Σ_m ϖ_m ∫p_c 𝒩_m ].

The K_{a,t} are the arrival's own normalisers, so **the inner step and the outer loss are one function** (CCC1 CC3 S2). At κ = 1 this is the PHD filter's marginal likelihood under its Poisson closure, a proper score. At κ < 1 it is a proper predictive score for a deliberately non-Bayes state. Her own efference channel is in J, which gives imitation of recorded listeners offline (K4b(ii)). His channels are predicted, never scored for outcome.

**Credit over time.**
- BPTT through the reparameterised OU and Langevin noise, the factors Γ, births (differentiable masses), the CTMC jump times (score-function estimator, or the coarse probabilities in expectation), and plasticity (P1)–(P3).
- Resampling and merging are cut with a stop-gradient.
- Windows of about 4 min.
- Day-scale rates are inherited through Kramers from the same parameters, not fitted (the shared weakness).

**Learning by living:** μ is the memory and M is written by Φ-descent and Poisson scoring. θ is updated by replay of feature streams only (Principle 7).

**Stability:**
- Φ-descent between arrivals (§3.3, F^nc = 0).
- Mass bound per arrival (§3.5).
- OU maps exact.
- The precision cap is derived from the integrator.
- Robbins–Monro steps 1/n.
- Fisher-scored (P3) with exposure forgetting.

---

## 7. Cost

With N_max = 256, d = 128, B = 4 blocks of 32 with K_b = 64 wells, A ≲ 20 items per channel and tick, and a decoder d → 512 → p (p ≈ 300):
- **Arrival:** decoder on N particles plus A items, about 0.5 GFLOP.
- **Births:** per item, k_nb Laplace cells, under 1 MFLOP.
- **Held transport:** n_f = 2–4 local-linearisation steps with block Hessians (d_b³ per block per particle), about 0.1 GFLOP.
- **v_t:** a sparse solve on Σ_b K_b cells, warm-started, under 1 MFLOP, recomputed only when δ changes appreciably.
- **The act:** J candidates × one arrival map, under 0.1 GFLOP.

That is about 25 GFLOP/s at 30 Hz, inside the M1 Pro budget. A silence of any length costs one OU map and a few jump draws per particle. Training memory is comparable to CC6.

---

## 8. Against existing operations, in the original

| Operation | Relation | What this adds / cannot do |
|---|---|---|
| **Softmax attention** | Γ's item terms are each item's softmax over held causes with a **null key** (new cause, weight β_a): a query from the world over her state, with an attention sink that is derived, not added. The act's habit term is Hopfield / mean-shift retrieval (Ramsauer et al. 2021) with mass priors | Persistence, accumulation with κ, amount, births, landscape time scales. **Cannot** recall a token verbatim |
| **Linear attention / fast weights / DeltaNet** | A fixed moment of the past | Keeps the measure, not a moment. Reads are nonlinear in content. Writes are local to occupied wells (P2 is a contrastive delta rule) |
| **SSMs (S4, Mamba)** | One well, linear decoder, κ = 1, one cause: a continuous–discrete Kalman filter. The OU map is an exact ZOH discretisation with Δt-selectivity (Mamba's Δ) | Multiple basins, location-dependent persistence, regimes, order, a plastic A. Weaker at exact long-range reproduction |
| **Memory networks / NTM / DNC** | Allocation (DNC usage) | Allocation is a Bayes birth share against her own untracked resting mass. Erase is missed detection. Neither is a gate |
| **Hopfield / EBMs** | V_M is a modern Hopfield energy. (P1) is the Boltzmann contrast with negative phase λ∫e^{−E} | Fitted to *driven, evidence-only* occupation. Joint Lyapunov with the state (§3.3). Hopfield–Feinstein–Palmer unlearning is the opposite sign |
| **Predictive coding / active inference** | Gaussian error descent ≈ the held-share transport. The act's relief term resembles expected free energy | Selection/transport split κ; an intensity, not a normalised belief. The need never biases the belief (in active inference, priors over preferred outcomes enter the generative model). Horizon from her lifetime spectrum, not a planning depth |
| **PHD filter** (Mahler 2003; Streit and Stone; García-Fernández and Vo, KL-projection derivation) | κ = 1 **is** a PHD filter | The motion model is a plastic metastable landscape. Birth is her own untracked resting mass. κ splits evidence from transient work. The state's own functional Φ is a Lyapunov function with the landscape. Learned decoders and detection fields. Learned motion models in PHD filters exist (Emambakhsh, Bay and Vazquez 2019, convolutional LSTM predictor; LNN-PHD, arXiv 2510.25020), but the PHD there is a tracker of external targets, not a recurrent internal state with plastic geometry |
| **Proximal and gradient-flow filters** (Halder and Georgiou 2017, arXiv 1710.00064, Fisher–Rao proximal = Kalman–Bucy; arXiv 1704.00102, Wasserstein; Laugesen, Mehta, Meyn and Raginsky 2015; feedback particle filter, Yang, Mehta and Meyn 2013) | The Bayes update as a Fisher–Rao step (the selection share) and as transport (the held share) | Uses *both* at once, with the split as memory rather than as an equivalent route to one posterior |
| **Birth–death Langevin / WFR** (Lu, Lu and Nolen 2019; Chizat 2022; Yan, Wang and Rigollet 2024) | (G) is a WFR-type flow; the reaction is log-mean Onsager (Mielke 2011; Maas 2011) | Those flows sample a *fixed* target. Here the target is moved by experience and by plasticity, and the residual of incomplete tilting is the memory |
| **Markov state models / VAMPnets** | The coarse chain is an MSM on well indicators | Online, fitted by Poisson scoring of lived (driven) jumps, with Kramers rates from the same geometry |
| **Factorial and coupled HMMs** (Ghahramani and Jordan 1997; Brand 1997) | Product landscapes give factorial regimes; β^{b←b′} gives coupled transitions | Continuous content within each regime, metastable rates, plastic geometry, amount |
| **Lee and Seo 2022** | The theorem behind §3.6 | Used, not claimed |

**What I claim as new** (CCC2 to judge):
1. **The lag–evidence identity.** A per-channel share κ splits each arrival's intensity factor into accumulated evidence and held transport work. The part of the work absorbed during the item's validity becomes lasting displacement, and the unabsorbed part is lag relative to the present. All of it decays at the learned landscape's relaxation spectrum.
2. **One functional Φ of (state, landscape).** The fast WFR flow and the landscape's contrastive plasticity are joint descent of it. Its silent rest points form a continuum on which consolidation is decided.
3. **Births from her own untracked resting mass:** the landscape is both motion model and birth prior, with no double counting.
4. **A need that never writes:** a deficit-gated value function from the free generator's resolvent, used for the act and an unsigned gain.
5. **Product metastable landscapes** with the conjunction-forgetting and exponent-adding consequences.

Each ingredient is known. The operation, as I searched, is not.

---

## 9. Failure modes, each with a repair

- **F1. Poisson projection loses correlations between causes.** Two causes that explain one item jointly are treated independently. *Repair:* a CPHD cardinality distribution, or labelled multi-Bernoulli components for the few heaviest causes.
- **F2. Weight and mass concentration** at κ near 1 with sharp Π. *Repair:* ESS-triggered resampling within each cause's mass, rejuvenation by OU maps, and tempering of Π in early training.
- **F3. Entrenchment** (a local minimum of Φ, §3.3). *Repair:* the outer score penalises the surprise it causes, so Π, p and κ learn against it, and counts forget at the exit rate. Whether entrenchment should be possible is not decided here.
- **F4. Gap-rate error.** Kramers rates are exponentially sensitive to barrier errors. *Repair:* string paths, the Bouchet–Reygner prefactor, and refitting of (P3) by lived long jumps.
- **F5. High dimension.** Barriers between distant wells are huge in d_b. *Repair:* blocks keep d_b small (32), which is one more reason for the product form.
- **F6. The harmonic-basin approximation in silence** is poor for particles near saddles. *Repair:* use local-linearisation steps for particles whose committor is uncertain (a property of the particle, not a time constant).
- **F7. Birth churn** from noisy channels. *Repair:* learned p_c and Π_c (low detection for unreliable content), and γ_0 clears background causes.
- **F8. The NESS** (F^nc ≠ 0) breaks the exact gradient of (P1). *Repair:* the exact sensitivity through the coarse chain's group inverse, ∂Π/∂θ = Π (∂K/∂θ) K^# (Schweitzer 1968), which is the same linear algebra as v_t.

---

## 10. What could emerge (illustrations only; none is a part)

- *Illustration:* moods as basin occupancy per block. A change in one factor need not disturb another (§3.4).
- *Illustration:* her own expression, arriving as efference, as evidence about her own state, through the same arrival map as anything she sees.
- *Illustration:* "expected but missing" (missed mass) distinct from "new" (born mass), and both distinct from a sensor being off.
- *Illustration:* reawakening. Content she has lived but no longer holds is recruited readily by a matching item, because births come from untracked resting mass where wells are deep.
- *Illustration:* contagion, if p_B learns to test the body decoding of causes that explain his face.
- *Illustration:* an act chosen because what her landscape learned follows it relieves a deficit some time later. It is not done at satiation.

---

## 11. Every constant, by class

| Constant | Class | Argument |
|---|---|---|
| G_c (G_F shared), Π_c, p_c, U_0, D, Q (L, R), κ_c, ζ_c, λ, γ_0, W_θ (a_r, φ_r), P_b, R_θ, κ_o, g_k, initial landscape | **learned** (outer) | |
| c^b_m, Λ^b_m, b^b_m, n^b_m, α^b, β^{b←b′}, F_α | **learned in living** | |
| h*_k, σ_k, Y | innate | Principle 6; the body's physical limits |
| BPTT window, optimiser, θ learning rates, training N | learning hyperparameters | The plasticity step sizes are 1/n and Fisher-scored, so not hyperparameters |
| S1. d, B, d_b, K_b, k_nb, N_max | structural (capacity) | richness from structure; fits the cost in §7 |
| S2. T = 1, background depth 0 | structural (gauge) | only E/T and D·T enter |
| S3. Intensity state (Poisson first moment) | structural | amount, parts and missed/unexplained mass with Bayes semantics (§3.5) |
| S4. LSE Gaussian wells per block on orthonormal projections | structural | Hopfield limit, Laplace negative phase, factorial composition (§3.4) |
| S5. Drift −(D+Q)∇ + D F^nc; linear reaction toward π_W with γ = γ_0 Π_b r̃^b_0 | structural | complete recipe + the minimal non-gradient term (§3.6); the reaction is the log-mean gradient flow of Φ (§2.3); death only where no well holds content |
| S6. Births from untracked resting mass ϖ | structural | Bayes birth with the landscape as prior; no double counting (§3.5) |
| S7. Arrival = PHD factor; κ split; validity d_c from the sensor | structural | a filter at κ = 1; the gap never inherits a present; d_c is a sensor fact |
| S8. Shared face decoder with separate detection fields | structural | Principle 3 without a copy assumption |
| S9. Need only in u (g(0) = 0), v, the act and the unsigned gain | structural | exact satiation; wish closed (Prop. W) |
| S10. Act scored by habit + resolvent relief | structural | horizon from her own lifetime spectrum |
| S11. Plasticity = Φ-descent with 1/n; counts forgotten at the exit rate; κ = 0 for self-change | structural | joint Lyapunov (§3.3); no time constant |
| S12. Integrator: local linearisation while held, OU + CTMC in silence | structural (numerics) | exact within the harmonic approximation; no switch constant |
| S13. Gap-rate approximations (straight path, 1-D prefactor) | structural (approximation) | refinable without new constants |
| S14. Merge at capacity (moment-preserving) | structural (numerics) | Φ descent holds between merges |
| S15. p_c ∈ (0,1) | structural | keeps Γ > 0 and log Γ finite |

**Dropped:** CC6's τ_n, η_b, η_α and λ_diss, the fine/coarse n_max·h, and CC3's η₀, ε_τ, δ and cone threshold.

---

## 12. Room for operator switches (neutral; nothing decided)

- **`own.time`, `ache.ages`:** whether plasticity runs during silence. By §3.3 that decides whether a lingering state is consolidated into the landscape on the rest continuum. Also, which clock drives (P1)–(P3).
- **`mourn.drains`, `detach`, `letgo.operator`:** γ_0 and the depths. Held content is drained only by leaving wells (Kramers) and then dying in the background. Count forgetting at the exit rate decides how fast a deep well can be rewritten.
- **`hostile.binds`, `bond.any`:** (P1) is blind to the body's sign, and p_c and G_F are not identity-gated. A switch could weight occupation, or gate detection, by identity.
- **`protest.valued`, L27:** whether the act's relief term may propagate through drives learned from his channels. Whether J's terms on his channels train θ.
- **K4 (conditioning without writing):** a per-channel flag routing an arrival to the act copy μ^a only, never to μ. The operation admits it, and plasticity then cannot read that channel.

---

## 13. Open weaknesses (plainly)

1. **Long time scales are extrapolated.** Hours to days come through Kramers from minute-scale training (shared with every design).
2. **The joint Lyapunov function excludes the drive.** With F^nc ≠ 0 only a bound holds, and no Lyapunov function for the full non-reversible joint system is given.
3. **The Poisson closure loses correlations between causes** (F1). The posterior semantics are those of an ADF.
4. **The silent integrator** rests on the harmonic-basin and straight-path approximations.
5. **The relief term is only as good as her landscape's anticipations.** It is calibrated by evidence-only plasticity, but within a 4-minute training window.
6. **(P2)'s negative phase** is Laplace, exact only for separated wells. The exact version needs ∫π^free r̃(z − c), by sampling.
7. **The body block** is learned only by living (Seamless has no interoception), so reading him through her body arrives late.

---

## Checks and sources

**Identity checks** (/tmp/claude-0/cd5/checks.py; one equation each; no behaviour simulated):
- C1. ∂Φ/∂b_m = Π^free_m − P_m: finite difference against analytic, to 8 digits, for two wells on a grid with an arbitrary held h.
- C2. Under linear reaction toward π_W[μ] with symmetric W, dΦ/dt = ∫γ(log μ − log π_W)(π_W − μ) ≤ 0. Finite difference −37.38721361 against analytic −37.38721359.
- C3. Σ = H^{−1} solves (D+Q)HΣ + Σ((D+Q)H)ᵀ = 2D for random skew Q (error 3·10⁻¹⁶). The OU transition covariance is PSD.
- C4. The product chain's generator is the Kronecker sum, its spectrum is the Minkowski sum (8·10⁻¹⁵), and joint survival equals the product of block survivals.
- C5. The intensity factor with p = 1, one item and no births is Bayes on unit mass. Repeated identical observations give variance 0.25, 0.167, 0.125 = Kalman, with mass exactly 1.
- C6. In silence, min_μ Φ = 0 at μ = π^free_M for three different landscapes.

**Sources confirmed by search this round:**
- Lee and Seo, Non-reversible metastable diffusions with Gibbs invariant measure I (PTRF 2022; arXiv 2008.08291) and II (J. Stat. Phys. 2022; arXiv 2008.08295).
- Mielke, gradient structure for reversible reaction(–diffusion) systems (WIAS preprint 1485, 2011), with Liero–Mielke on the logarithmic-mean Onsager operator.
- Streit and Stone, Bayes derivation of multitarget intensity filters. García-Fernández and Vo, PHD by direct KL minimisation. Streit, Bayes posterior of the PHD filter (arXiv 1510.06732). Singh, Vo, Baddeley and Zuyev, Filters for spatial point processes (2009).
- Halder and Georgiou, Gradient flows in filtering and Fisher–Rao geometry (arXiv 1710.00064), and the Wasserstein predecessor (arXiv 1704.00102).
- Emambakhsh, Bay and Vazquez, convolutional recurrent predictor for GM-PHD (arXiv 1811.00313; 1902.07630). LNN-PHD (arXiv 2510.25020).

**From prior reading or from the parents and critics, not re-checked:**
- Mahler 2003; Ma, Chen and Fox 2015; Maas 2011.
- Lu, Lu and Nolen 2019; Chizat 2022; Yan, Wang and Rigollet 2024.
- Bouchet and Reygner 2016; Kramers 1940; Langer 1969; Bouchaud 1992.
- Ghahramani and Jordan 1997; Brand 1997.
- Hopfield, Feinstein and Palmer 1983; Ackley, Hinton and Sejnowski 1985.
- Schweitzer 1968; Atar and Zeitouni 1997.
- Yang, Mehta and Meyn 2013; Laugesen et al. 2015.
- Ozaki 1992 and Jimenez (local linearisation).
- Ramsauer et al. 2021; Gu and Dao 2023.

---

## Hand-back

**Core equations.**
- **State:** an intensity μ = Σ m_i δ_{z_i} of causes on Z, and a landscape M of per-block LSE wells (c, b, Λ, n) with a drive α.
- **One functional:** Φ(μ, M) = ∫μ(E^free_M + h + log(μ/λ) − 1) + ½∬W dμdμ + λ∫e^{−E^free_M}.
- **Between arrivals:** ∂μ = ∇·(μ(D+Q)∇log(μ/π_W)) − ∇·(μ D F^nc) + γ(π_W − μ), with γ = γ_0 Π_b r̃^b_0.
- **Arrival:** Γ = 1 − p + Σ_a p g_a/K_a, with K_a = ∫p g_a dμ + β_a and births from the untracked resting mass [Π^free − P]_+. Then μ ← Γ^κ μ + κ ν^born, and −(1−κ) log Γ is held for the item's validity.
- **Plasticity:** Φ-descent with 1/n steps (Δb_m ∝ P_m − Π^free_m); counts forgotten at the Kramers exit rate; α by Fisher-scored Poisson likelihood.
- **Act:** sample ∝ exp(−[−log q_o(y|μ) + ⟨v, 𝒜[y]μ − μ⟩]), with v = (−𝓛_0^†)^{−1}u and u deficit-gated.

**Objections answered.**
- **CCC1 CC6 S1:** evidence accumulates; κ = 1 is a PHD/Bayes filter; Kalman for one cause (C5).
- **CCC1 CC6 S2:** no switch constant; exact OU per basin plus CTMC jumps; couplings end at the sensor's validity.
- **CCC2 CC6 S1:** cast as a WFR flow with log-mean reaction; the claims narrowed to the lag–evidence identity, joint Φ, births from untracked mass, the non-writing need, and product landscapes.
- **CCC3 CC6 S1:** body set points never in any energy; deficit-gated need on a discarded copy plus an unsigned gain; exact satiation.
- **CCC3 CC6 S2:** separate causes, one decoder, separate detection fields; mirroring as learned W.
- **CCC3 CC6 S3:** an act.
- **CCC1 CC3 S1 / CCC3 CC3 S2:** Δt is only the semigroup length; one item is one observation.
- **CCC1 CC3 S2:** one function for the inner step and the outer score; steady mass = cause count.
- **CCC2 CC3 S1:** PHD containment; proximal-filter line cited.
- **CCC3 CC3 S1:** the wish problem, closed as above.
- **Minors:** Lee–Seo plus the Stokes condition; ∫F^nc·dγ; FDT sign; power law transmitted; λ_diss and the Δt³ births dropped.

**What holds and what only partly.**
- **Holds:** the filter limit; the lag–evidence identity; satiation and the wish; no hidden time constant (inside the harmonic approximation); product spectra.
- **Partly:**
  - the joint Lyapunov function (exact only without the drive);
  - the Poisson closure (an ADF);
  - silent integration (harmonic basins, straight paths);
  - (P2)'s negative phase (Laplace).

**Constants by class.**
- **Learned (outer):** G, Π, p, U_0, D, Q, κ, ζ, λ, γ_0, W, P_b, readout, κ_o, g.
- **Learned in living:** c, Λ, b, n, α, β.
- **Innate:** h*, σ, Y.
- **Learning hyperparameters:** BPTT window, optimiser, θ learning rates, training N.
- **Structural, argued (S1–S15):** capacity, gauge, intensity state, block wells, drift and reaction form, birth source, arrival and validity, shared decoder, need placement, act score, plasticity form, integrator, rate approximations, merging, p < 1.

**Main open weaknesses.**
- Day-scale rates are extrapolated through Kramers.
- No Lyapunov function with the drive.
- Correlations between causes are lost to the Poisson closure.
- The relief term inherits the landscape's 4-minute-window calibration.
- The body block is learned only by living.
