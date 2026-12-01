# Manek & Kolter 2019: "Learning Stable Deep Dynamics Models" (read in the original, 2026-12-01)

Citation: G. Manek, J. Z. Kolter. "Learning Stable Deep Dynamics Models." NeurIPS 2019. arXiv:2001.06116v1 (17 Jan 2020). https://arxiv.org/abs/2001.06116

What I read: arXiv v1 PDF, text-extracted, in full: §1–5 (background on Lyapunov and LMI stability, the projection construction, properties of V, Theorem 1 and proof, random networks, n-link pendulum, VAE video textures, conclusion).

## What it is (exact)
- **Goal.** Learn ẋ = f(x) that is *provably* globally exponentially stable to x = 0, for any weights. This is a hard constraint, unlike earlier work that penalised V̇ > 0 on training points.
- **Projection onto the Lyapunov half-space** (Eq. 10). Nominal network f̂, Lyapunov candidate V:
  f(x) = f̂(x) − ∇V(x) · ReLU(∇V(x)ᵀ f̂(x) + α V(x)) / ‖∇V(x)‖₂².
  If f̂ already satisfies ∇Vᵀ f̂ ≤ −αV it is untouched; otherwise only the component along ∇V is removed, just enough to meet the decrease condition. Tangential motion along level sets is kept.
- **V must have no local minima other than 0**, or ‖∇V‖ → 0 there and the dynamics are undefined. Construction:
  - an input-convex network (ICNN): z₁ = σ₀(W₀x + b₀), z_{i+1} = σ_i(U_i z_i + W_i x + b_i), U_i ≥ 0, σ_i convex and non-decreasing (Eq. 11);
  - shift and regularise: V(x) = σ_{k+1}(g(x) − g(0)) + ε‖x‖₂² (Eq. 12);
  - a smoothed ReLU so that V is C¹: σ(x) = 0 for x ≤ 0, x²/2d for 0 < x < d, x − d/2 otherwise (Eq. 13);
  - optionally a warped input, V(x) = σ(g(F(x)) − g(F(0))) + ε‖x‖² with F invertible (Eq. 14), which allows non-convex level sets with still no spurious minima.
- **Theorem 1.** With f from (10) and V from (12) or (14), ẋ = f(x) is globally exponentially stable to 0 "for any (bounded weight) networks". From ε‖x‖² ≤ V ≤ M‖x‖² and V̇ ≤ −αV: V(x(t)) ≤ V(x(0))e^{−αt} and ‖x(t)‖ ≤ √(M/ε) ‖x(0)‖ e^{−αt/2}.
- **In a learned latent** (Eq. 21): a VAE encoder gives z_t, the stable f gives z_{t+1} ← z_t + f(z_t), and the decoder must reconstruct y_{t+1}. The VAE and the dynamics are trained jointly end to end; the latent is 320-d.

## Results
- **Random networks are already stable:** 2-100-100-2 f̂ with a 2-100-100-1 ICNN V at PyTorch default initialisation gives varied but stable fields (Fig. 3).
- **Damped n-link pendulum.** f̂ is 2n-100-100-2n and V is a 2n-60-60-1 ICNN. Learned fields match the simulated ones for n = 1. For n = 8 the unconstrained model's error grows over 1,000 steps, while the stable model's error *falls* toward the end, because "the true and simulated dynamics are both stable". The average error over 999 steps is lower at every n up to 8 (log-scale figure; exact numbers not extracted).
- **Video textures.** Integrating the stable latent dynamics from one encoded frame gives long sequences of realistic frames. The unconstrained latent dynamics diverge (latent coordinates of order 10³⁰) and decode to a static image.

## Relevance to the internal-state design
- **The most direct construction of "satiation as a property of the structure".** Read x as the latent displacement from a need's set-point and V as the learned *drive*. Then:
  - (a) the drive is zero exactly at satiation (V(0) = 0) and positive everywhere else;
  - (b) the dynamics are guaranteed to reduce it at least at rate α, from any state, before and after training;
  - (c) the learned part f̂ is free to shape *how* the state returns (curved, rotating, slow along some directions), because only the component along ∇V is clipped.
  The pull is ∝ ReLU(∇Vᵀ f̂ + αV), so it vanishes as V → 0: the "pull fades to zero at satiation" requirement holds by construction. The level sets of V are an energy landscape over the learned latent, and the satiated state is its unique minimum.
- **Several needs.** One option is one (V_i, set-point) per need on overlapping latent subspaces, projecting onto the intersection of half-spaces. That intersection needs a QP, not the closed form; the paper does not do it. A second option is a single V over a learned need-subspace.
- **The latent can carry it.** The VAE experiment shows the constraint can be imposed on a learned, high-dimensional latent trained end to end, and that it prevents the divergence an unconstrained latent model shows when rolled out. That divergence is a real risk for a long-running internal state.
- **What it cannot express. This is the decisive limit for emotion.**
  - *Exactly one* global equilibrium. There are no multiple attractors, no basins, no line attractors, no limit cycles, so emotion regions cannot be attractors of this field.
  - *Autonomous only.* Control, inputs and a moving set-point are named as future work. A homeostat whose equilibrium shifts with context (allostasis) or with partner input is not covered.
  - The guarantee is a *global* contraction to the set-point, so an agent built this way cannot be "pushed and stay pushed" (no mood persistence) except through slow directions that f̂ happens to learn.
- **A caveat from my reading, not the authors'.** At x = 0, ∇V(0) = 0 (smoothed ReLU and ε‖x‖² both have zero gradient there), so Eq. 10 reduces to f(0) = f̂(0). Nothing in the construction forces f̂(0) = 0. The paper does not discuss this. In an implementation I would subtract f̂(0) or build f̂ to vanish at 0.
- **Combination suggested by the reading list.** Emotion regions from a multi-attractor learned field (Hopfield-type energy, latent EBM, or a trained RNN analysed by fixed points), with needs as Lyapunov-stable homeostatic sub-fields whose set-points the regions can shift. This note supplies only the second ingredient.

## Sources
- arXiv:2001.06116v1 PDF (read).
- Related repo notes: lohmiller-slotine-1998-contraction.md, revay-2023-recurrent-equilibrium-networks.md, martinelli-2023-noderen-dissipative-neural-odes.md, desai-2021-neary-2023-port-hamiltonian-nn.md, greydanus-2019-hamiltonian-nn.md, chen-2018-neural-odes.md (research/); keramati-gutkin-2014-homeostatic-rl.md, laurencon-2021-continuous-time-hrrl.md (this folder).
