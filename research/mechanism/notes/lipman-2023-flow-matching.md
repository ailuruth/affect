# Lipman, Chen, Ben-Hamu, Nickel & Le 2023: "Flow Matching for Generative Modeling" (read in the original, 2026-12-01)

Citation: Y. Lipman, R. T. Q. Chen, H. Ben-Hamu, M. Nickel, M. Le. "Flow Matching for Generative Modeling." ICLR 2023. arXiv:2210.02747v2 (8 Feb 2023). https://arxiv.org/abs/2210.02747

What I read: arXiv v2 PDF, text-extracted: §1–6 (CNF preliminaries, FM and CFM objectives, Theorems 1–3, Gaussian conditional paths, diffusion and OT instances, related work, ImageNet/CIFAR experiments, sampling efficiency). Not read: the appendices (proofs, the continuity-equation details, implementation, conditional generation).

## What it is (exact)
- **Continuous normalising flow.** A time-dependent vector field v_t(x; θ) defines a flow dφ_t(x)/dt = v_t(φ_t(x)), φ₀(x) = x (Eqs. 1–2). It pushes a simple p₀ to p_t = [φ_t]_* p₀ (Eq. 3). v_t "generates" p_t if they satisfy the continuity equation.
- **Flow Matching objective** (Eq. 5): L_FM(θ) = E_{t~U[0,1], x~p_t} ‖v_t(x) − u_t(x)‖². This is intractable because p_t and u_t are unknown.
- **Build the target from per-sample paths.**
  - Choose a conditional path p_t(x|x₁) with p₀(·|x₁) = N(0, I) and p₁(·|x₁) = N(x₁, σ_min² I), together with a conditional field u_t(x|x₁) that generates it.
  - Marginal path: p_t(x) = ∫ p_t(x|x₁) q(x₁) dx₁ (Eq. 6).
  - Marginal field: u_t(x) = ∫ u_t(x|x₁) p_t(x|x₁) q(x₁)/p_t(x) dx₁ (Eq. 8).
  - **Theorem 1:** the marginal field generates the marginal path.
- **Conditional Flow Matching** (Eq. 9): L_CFM(θ) = E_{t, q(x₁), p_t(x|x₁)} ‖v_t(x) − u_t(x|x₁)‖². **Theorem 2:** ∇_θ L_FM = ∇_θ L_CFM. The network regresses onto per-sample targets and learns the marginal field.
- **Gaussian paths** p_t(x|x₁) = N(µ_t(x₁), σ_t(x₁)² I), with flow ψ_t(x) = σ_t(x₁)x + µ_t(x₁) (Eqs. 10–11). **Theorem 3:** the unique generating field is u_t(x|x₁) = (σ_t'/σ_t)(x − µ_t) + µ_t' (Eq. 15). Variance-exploding and variance-preserving diffusion paths are special cases (Eqs. 16–19).
- **Optimal-transport path.**
  - µ_t = t x₁ and σ_t = 1 − (1 − σ_min)t (Eq. 20), giving u_t(x|x₁) = (x₁ − (1 − σ_min)x)/(1 − (1 − σ_min)t) (Eq. 21).
  - Loss (Eq. 23): L_CFM = E ‖v_t(ψ_t(x₀)) − (x₁ − (1 − σ_min)x₀)‖², with ψ_t(x₀) = (1 − (1 − σ_min)t)x₀ + t x₁.
  - Conditional trajectories are straight lines at constant speed, and the conditional field has constant direction in time. The authors note that "although the conditional flow is optimal, this by no means imply that the marginal VF is an optimal transport solution".
  - They also note that infinitely many fields generate the same path, for instance by adding divergence-free components, and choose the simplest.

## Results
- **Same U-Net, different objectives (Table 1).**

  | | CIFAR-10 | ImageNet 32 | ImageNet 64 |
  |---|---|---|---|
  | FM-OT | 2.99 BPD, FID 6.35, 142 NFE | 3.53 / 5.02 / 122 | 3.31 / 14.45 / 138 |
  | DDPM | 3.12 / 7.48 / 274 | – | – |
  | Score matching | 3.16 / 19.94 / 242 | – | 3.40 / 19.74 / 441 |

- **ImageNet 128:** FID 20.9, NLL 2.90, best except IC-GAN, which uses self-supervised conditioning.
- **Training and sampling cost.** Converges faster than the diffusion baselines. With fixed-step solvers, FM-OT needs roughly 60 % of the function evaluations of diffusion models for the same numerical error, and its sampling cost stays constant during training.

## Relevance to the internal-state design
- **A way to *learn a vector field by regression* without simulating it.** For the engine, the useful idea is the conditional trick: specify simple per-example "return paths" and let a network learn the marginal field that averages them. Concretely, one could regress a need's restoring field on a learned latent from pairs (deprived latent state x₀, satiated latent state x₁) taken from the agent's own experience. The learned field then moves deprived states toward the distribution of satiated states.
- **Why it does *not* give "satiation as structure" as is.**
  - The field is **non-autonomous** (indexed by t ∈ [0, 1]), and arrival at the target happens because the clock reaches t = 1, not because the field vanishes there.
  - At a satiated point and intermediate t, v_t is generally non-zero.
  - It is **not a gradient field** in general: there is no energy whose minimum is satiation, and divergence-free parts are unconstrained.
  So the "pull fades at satiation" property would have to be added, for instance by learning an autonomous field (dropping t) and checking or forcing that its zeros lie on the satiated set. The paper mentions related work that assumes a gradient field (Neklyudov et al. 2023), which I have not read.
- **Distribution, not state.** FM transports a *distribution* of states; the engine needs the trajectory of *one* agent's state. The per-sample conditional paths are closer to that: straight OT lines from a given deprived state to a given satiated state.
- **Emotion as trajectories.** The construction is a generic way to learn a field from example trajectories. If emotion episodes are recorded as latent trajectories, a CFM-style regression could fit the flow that produces them. Regions would then still have to be found afterwards, by fixed-point analysis of the autonomous part.
- **What it cannot express.** Attractors (the field is a finite-time transport map), conservation or dissipation guarantees, control inputs, and persistence beyond t = 1.

## Sources
- arXiv:2210.02747v2 PDF (read).
- Related repo notes: chen-2018-neural-odes.md, kidger-2020-neural-cde.md (research/); manek-kolter-2019-stable-deep-dynamics.md (this folder), the autonomous, stable alternative.
