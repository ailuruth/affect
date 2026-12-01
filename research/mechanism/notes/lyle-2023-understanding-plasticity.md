# Lyle et al. 2023: "Understanding Plasticity in Neural Networks" (read in the original, 2026-12-01)

C. Lyle, Z. Zheng, E. Nikishin, B. Avila Pires, R. Pascanu, W. Dabney. "Understanding Plasticity in Neural Networks." *Proceedings of the 40th ICML*, PMLR 202, 2023. arXiv:2303.01486v4 (27 Nov 2023). https://arxiv.org/abs/2303.01486. Read via pdftotext: abstract, Sections 1–3 (definitions, method), Section 5.2 (falsification), parts of 5.3 and Section 7, and the conclusions. The interpretable case studies (Section 4) and most appendix figures were not read in detail.

## What it is / claims (exact)

- Abstract: "We find that loss of plasticity is deeply connected to changes in the curvature of the loss landscape, but that it often occurs in the absence of saturated units."
- Where it occurs (exact): "This loss of plasticity occurs most robustly when the relationship between inputs and prediction targets changes over time, and the network must learn to 'overwrite' its prior predictions".
- **Plasticity definition (Eqs. 4–5, exact):**
  - probe losses ℓ_{f,X}(θ) = E_{x∼X}[(f(θ, x) − g_ω(x))²], with g_ω "induced by a random initialization ω of a neural network";
  - P(θ_t) = b − E_{ℓ∼L}[ℓ(θ*_t)] where θ*_t = O(θ_t, ℓ);
  - "the loss of plasticity over the course of a trajectory (θ_t)_{t=0}^N as the difference P(θ_t) − P(θ_0)".
  - In practice: g(x) = a + sin(10⁵ f(x; ω_0)), with a set to the network's mean prediction, and a budget of 2000 optimizer steps.
- Gradient covariance (Eq. 3): C_k[i, j] = ⟨∇ℓ(θ, x_i), ∇ℓ(θ, x_j)⟩ / (‖∇ℓ(θ, x_i)‖ ‖∇ℓ(θ, x_j)‖). Negative off-diagonal entries indicate interference.
- **Falsification (exact):** "for any variable we consider, it is possible to construct a set of learning problems in which the variable exhibits either a positive or a negative correlation with plasticity". Weight norm, weight rank, dead units and feature rank all fail as causal explanations. Example: weight norm correlates positively with plasticity loss on CIFAR-10 observations and slightly negatively on MNIST.
- Interventions: "architectural choices which have been conjectured to smooth out the loss landscape, such as categorical output representations and normalization layers, provide the greatest improvements to plasticity, while methods which perturb the parameters or provide other forms of regularization tend to see less benefit."
- Layer normalisation added to double DQN gives significant gains on the Arcade Learning Environment. Where it helps, it "also induces weaker gradient correlation". In conv nets it "prevents an increase in sharpness".
- Conclusion (exact): "The findings of this paper point towards stabilizing the loss landscape as a crucial step towards promoting plasticity."

## Results and conditions

- Settings: block MDPs over 10 states with CIFAR-10 or MNIST observations (true-label, random-label and other variants); MLP and CNN; TD learning with target networks (update periods 1, 100, 1000); then DDQN on Atari.
- Plasticity loss is driven by non-stationary targets (TD bootstrapping), even with fixed policy and inputs.
- Some ALE games got worse with layer norm (e.g. double_dunk −52.4%), so it is not uniformly beneficial.

## Relevance to the internal-state design

- **A usable plasticity test.** Eq. 5 gives an operational check for "learning by living has not lost plasticity". Periodically (e.g. nightly), copy the online learner, fit it for a fixed budget to random-network targets on recent inputs, and track P(θ_t) − P(θ_0) across months. No labels are needed, so it fits the design.
- **Where the design is most at risk.** The design's online learning is largely bootstrapped prediction: predicting the partner's next response, or own future state, from targets produced by the agent's own model. That is the TD-like, target-overwriting regime where the paper finds plasticity loss most robust.
- **Mitigation priority, combined with Dohare 2024 (dohare-2024-loss-of-plasticity.md):** normalisation layers and categorical (distributional) output heads first, then small-weight regularisation and selective reinitialisation. Do not rely on any single statistic (dead units, rank, norm) as a monitor; measure P(θ) directly.
- **Proof relevance.** Curvature (Hessian sharpness λ₁ and conditioning) is what governs step-size stability in the SA analyses. A sharpening landscape is equivalent to a growing Lipschitz constant of the drift, which erodes the "stable step size" margin assumed in two-timescale proofs. Layer norm bounding sharpness can be read as keeping the drift's Lipschitz constant bounded (our reading, not the paper's).
- **Limits:** empirical; RL-centric; no theorem.

## Sources
- arXiv:2303.01486v4 PDF via pdftotext, 2026-12-01.
