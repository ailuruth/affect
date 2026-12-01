# Taheri Yeganeh et al. 2025: "Deep Active Inference Agents for Delayed and Long-Horizon Environments"
Citation: Yavar Taheri Yeganeh, Mohsen Jafari, Andrea Matta. "Deep Active Inference Agents for Delayed and Long-Horizon Environments." arXiv:2505.19867 (v1 26 May 2025). Link: https://arxiv.org/abs/2505.19867
Read: arXiv HTML §2–5 in full (Eqs. 1–6, Algorithm 1, Table 1). Appendices (environment, evaluation scheme) not read.
Topic: 6 — interoception, homeostasis, allostasis, neuromodulation, active inference (amortised EFE, long horizons)

## Idea in plain words
Instead of rolling the world model forward one step per imagined action, the generative model is conditioned on the *policy itself* (a representation of the actor network's parameters) and predicts the latent state H steps ahead in a single jump ("multi-step latent transition" / overshooting). The expected free energy at t+H — extrinsic value via a preference mapping on predicted observations, plus state and parameter epistemic terms estimated by sampling and MC-dropout as in Fountas et al. 2020 — is then a differentiable function of the actor's parameters, and the actor is trained by plain gradient descent on it. Model (encoder, transition, decoder) is trained on the VFE (β-ELBO) from a replay buffer, alternating with actor updates. Shown on a stochastic, delayed industrial control problem (switching machines on/off for energy saving) with horizons H = 300 to 1000 steps.

## Core equations
EFE decomposition used (Eq. 4, after Fountas et al. 2020):
$$G(\pi,\tau)=-\mathbb E_{Q(\theta|\pi)Q(s_\tau|\theta,\pi)Q(o_\tau|s_\tau,\theta,\pi)}\big[\log P(o_\tau\mid\pi)\big]+\mathbb E_{Q(\theta|\pi)}\big[\mathbb E_{Q(o_\tau|\theta,\pi)}H(s_\tau\mid o_\tau,\pi)-H(s_\tau\mid\pi)\big]+\mathbb E_{Q(\theta|\pi)Q(s_\tau|\theta,\pi)}H(o_\tau\mid s_\tau,\theta,\pi)-\mathbb E_{Q(s_\tau|\pi)}H(o_\tau\mid s_\tau,\pi)$$
terms: extrinsic value (log-preference of predicted outcomes), state information gain, parameter information gain; $\theta$ model parameters (uncertainty via dropout).

Policy-conditioned jump model and actor update (§3, Algorithm 1):
$$\tilde s_t\sim Q_{\phi_s}(s_t\mid\tilde o_t),\qquad s_{t+H}\sim P_{\theta_s}(s_{t+H}\mid\tilde s_t,\hat\pi(\phi_a)),\qquad o_{t+H}\sim P_{\theta_o}(o_{t+H}\mid s_{t+H}),\qquad \phi_a\leftarrow\phi_a-\alpha\nabla_{\phi_a}\mathbb E\big[G_\theta(\tilde o,\phi_a)\big]$$
$\hat\pi(\phi_a)$ an embedding of the actor's parameters (via mapping Π); in the algorithm $G$ accumulates $-\log\Psi[P_{\theta_o}(o_{t+H}\mid\tilde s_{t+H})]$ + entropy differences; $\Psi$ an analytic map from predicted observations to a preference score in [0,1].

## What it can do that earlier methods could not
- Removes per-step planning and tree search (Fountas 2020 [repo: fountas-2020-deep-active-inference-mc.md] used MCTS with a habit network) and replaces exhaustive EFE evaluation with one gradient step per H interactions; scales to continuous actions and horizons of hundreds of steps.
- On the industrial problem: production loss 2.59% with 12.49% energy saving, versus DQN agents that trade these off along a curve (e.g. 4.82%/10.87% or 1.27%/7.00%) — i.e. off the DQN trade-off frontier reported in Table 1.

## Compute at inference
Acting needs only the actor network (one forward per step); EFE and the jump model are used for training. Training cost per update: S₁ + S₂ sampled jumps per batch element (MC-dropout passes), no step-by-step rollouts. Not recurrent: the model jumps from the current encoded state.

## Relevance here
- Learning by living: an amortised way to keep an EFE-trained policy on a single stream — the "policy as an input to the world model" makes the long-horizon consequence of *a whole way of behaving* predictable, which is the right object for slow relational effects (how a style of responding changes the partner over minutes).
- Caveats: evaluated in one simulated industrial domain; the policy embedding and preference mapping are task-specific; the agent must collect H steps before each update; the authors themselves flag sample-efficiency limits.
