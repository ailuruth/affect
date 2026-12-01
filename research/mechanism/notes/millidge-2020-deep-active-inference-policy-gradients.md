# Millidge 2020: "Deep Active Inference as Variational Policy Gradients" (read in the original, 2026-12-01)

Citation: B. Millidge. "Deep Active Inference as Variational Policy Gradients." arXiv:1907.03876v1 (8 Jul 2019). https://arxiv.org/abs/1907.03876. The brief dates it 2020; a journal version is said to appear in *Journal of Mathematical Psychology* (2020), which I did not see. I read only the arXiv v1 preprint, and all claims below are from it.

What I read: arXiv v1 PDF, text-extracted, in full: introduction, tabular active inference recap, deep active inference derivation (Eqs. 1–22), Algorithm 1, relation to policy gradients (Eqs. 23–32), related work, model details, results on CartPole including ablations and per-run plots. The Acrobot and Lunar-Lander results were only skimmed.

## What it is (exact)
- **Generative model.** p(s, a, o, s_{<t}, a_{<t}) = p(o|s) p(a|s) p(s|s_{t−1}, a_{t−1}) (Eq. 7), with variational Q(s, a) = Q(a|s) Q(s).
- **Free energy as written in the paper** (Eq. 9):
  −F = ∫Q(s) log p(o|s) + KL[Q(s) ‖ p(s|s_{t−1}, a_{t−1})] + E_{Q(s)} KL[Q(a|s) ‖ p(a|s)].
  The sign of the middle term as printed is inconsistent with a lower bound. I record it as printed.
- **Action prior is a Boltzmann distribution over expected free energy** (Eq. 11): p(a|s) = σ(−γ G(s, a)).
- **One-step EFE** (Eqs. 14–19): G(s_t, a_t) = −log p(o) + ∫Q(s)[log Q(s) − log Q(s|o)], and the preference is replaced by reward, −log p(o) → −r(o), "due to the complete class theorem … p(o) ∝ exp(r(o))".
- **Recursive EFE and its bootstrapped estimate** (Eqs. 20–22):
  G(s, a) = −r(o) + ∫Q(s)[log Q(s) − log Q(s|o)] + E_{Q(s_{t+1}, a_{t+1})} G(s_{t+1}, a_{t+1});
  a value network G_φ(s, a) is regressed onto Ĝ(s, a) = −r(o) + epistemic term + G_φ(next) with an L2 loss, a memory buffer and a target network (frozen for 50 epochs).
- **Policy objective vs. policy gradient** (Eqs. 31–32):
  J_AI(θ) = E_{Q(s)}[∫ Q_θ(a|s) log p(a|s) da + H(Q(a|s))] vs J_PG(θ) = E_{p(s,a)}[log p_θ(a|s) G(s, a)].
  The differences the author lists:
  - an entropy bonus;
  - a log-softmax of the value in place of the raw value;
  - optimising probabilities rather than log-probabilities;
  - an explicit sum over actions rather than sampling;
  - an expectation under the learned transition model, which makes the method "off-policy".
- **Networks.** Two-layer MLPs with 100 units (policy, transition, value), Adam, lr 0.001. The tasks are fully observed MDPs, so the observation-to-state encoder is "dispensed with".

## Results
- **CartPole (20 runs × 15,000 episodes).** The full agent's mean reward reaches the maximum of 500 and beats actor-critic and Q-learning baselines. A figure caption says "+200", which is inconsistent with the 500 stated in the text.
- **Ablations.** Removing the entropy term brings performance down to roughly actor-critic level. Removing the epistemic term (transition model) makes "little to no difference" on all tasks.
- **Runs are bimodal.** Each run ends near-optimal or near-zero ("policy collapse"). The entropy term does not prevent collapses; it stops them becoming permanent.
- **Why the epistemic value did nothing.** Tasks needed no directed exploration; bootstrapped estimates were noisy; and transition prediction errors "rapidly declined … reaching a steady state far smaller than the average extrinsic reward".

## Relevance to the internal-state design
- **G_φ(s, a) is a learned scalar field over the latent.** It is an amortised expected-free-energy landscape trained by temporal-difference bootstrapping. Of the deep active inference schemes, this is the one whose energy is a stored network that could be analysed for minima and basins. With a homeostatic preference, −r(o) = −log p(o_intero), its low regions are "where needs will be met".
- **Satiation in this construction.** If p(o) peaks at the set-point, the immediate term is flat at satiation. The *bootstrapped* field, however, also contains future terms, so its gradient need not vanish at the set-point while depletion is predicted (anticipatory, allostatic pull). That is arguably right for allostasis, but it means satiation is a property of value, not of the state's own dynamics.
- **The epistemic term fades by construction** as the model learns. It is a curiosity drive with built-in satiation: transition error → 0. That shows a drive whose pull vanishes as its object is consumed, here information rather than food.
- **What it cannot express.** The latent dynamics have no internal structure beyond prediction. Needs enter only as reward-equivalent preferences, and the paper's own ablations show the active-inference-specific terms did little beyond max-entropy RL. Nothing here produces or locates emotion regions.

## Sources
- arXiv:1907.03876v1 PDF (read).
- Related: fountas-2020-deep-active-inference-mc.md (MCTS instead of a bootstrapped G), tschantz-2022-interoceptive-control-active-inference.md, keramati-gutkin-2014-homeostatic-rl.md (this folder); hafner-2020-action-perception-divergence.md and millidge-2024-reward-bases.md (research/).
