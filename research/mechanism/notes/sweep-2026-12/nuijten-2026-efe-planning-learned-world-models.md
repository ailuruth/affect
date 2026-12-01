# Nuijten & de Vries 2026: "Planning with Expected Free Energy in Learned World Models"
Citation: Wouter W. L. Nuijten, Bert de Vries. "Planning with Expected Free Energy in Learned World Models." arXiv:2611.36588v1 (26 Nov 2026). Link: https://arxiv.org/abs/2611.36588 . Code: github.com/biaslab/gradefe
Read: arXiv v1 HTML §1–4 in full (Eqs. 1–16), §5 results text and Table 1, §6 limitations, App. B (settings).
Topic: 6 — interoception, homeostasis, allostasis, neuromodulation, active inference (deep active inference)

## Idea in plain words
Most "deep active inference" agents either train a policy network or quietly drop the information-gain terms; this one keeps the full expected-free-energy (EFE) planning objective and makes it tractable with a learned neural world model. The trick is a **Bayesian last layer**: transition and observation networks are learned feature extractors followed by a linear layer whose weights have a closed-form Gaussian (matrix-normal) posterior. That posterior gives a cheap per-prediction uncertainty — a single quadratic form φᵀSφ — and therefore closed-form information gain about the model at every imagined step. The agent plans by a few Adam steps per environment step on the parameters of a Gaussian, state-feedback action plan, backpropagating through sampled imagined trajectories; there is no value function and no learned policy. The task enters only as a preference prior over observations; its temperature plays the role of an exploration weight, and a single setting works for all four sparse-reward problems.

## Core equations
Learned model with Bayesian last layer (Eqs. 4–8):
$$p(x_t\mid x_{t-1},u_t,\theta)=\mathcal N\big(x_{t-1}+W_x^\top\phi(x_{t-1},u_t),\,\Sigma_x\big),\qquad p(y_t\mid x_t,\theta)=\mathcal N\big(W_y^\top\psi(x_t),\,\mathrm{diag}(\sigma_y^2)\big)$$
$$q(x_t\mid x_{t-1},u_t)=\mathcal N\big(x_{t-1}+M_x^\top\phi,\,(1+\phi^\top S_x\phi)\Sigma_x\big),\qquad S_x=(\alpha I+\Phi^\top\Phi)^{-1},\quad S_y=(\alpha I+\bar\sigma_y^{-2}\Psi^\top\Psi)^{-1}$$
$x_t$ learned latent state (never observed); $u_t$ action; $y_t$ observation; $\phi,\psi$ MLP features; $\theta=(W_x,W_y)$ last-layer weights with matrix-normal posterior (means $M_x,M_y$, row covariances $S_x,S_y$); $\Phi,\Psi$ feature matrices of all collected data; $\alpha$ prior precision.

Planning objective (Eqs. 9–13; with future state beliefs tied to the model):
$$F_{\mathrm{EFE}}[q]=\sum_{t=1}^T\mathbb E_q[\ell_t]+\mathrm{const},\qquad \ell_t=-\log\hat p(y_t)-\mathbb H[q(x_t\mid x_{t-1},u_t)]+2\mathbb H[p(y_t\mid x_t,\theta)]-\mathbb H[q(y_t\mid x_t)]$$
$$\mathbb H[q(x_t\mid x_{t-1},u_t)]=\mathrm{const}+\tfrac{d_x}{2}\log\big(1+\phi^\top S_x\phi\big),\qquad \mathbb H[p(y_t\mid x_t,\theta)]-\mathbb H[q(y_t\mid x_t)]=-\tfrac12\sum_j\log\big(1+\psi^\top S_y\psi/\sigma_{y,j}^2\big)$$
So $\ell_t$ = negative log-preference − information gain about transition weights − information gain about observation weights. Preference $\hat p_\tau(y)\propto\exp(r(y)/\tau)$; choosing $\tau$ is identical to choosing an exploration-bonus weight.

Plan parameterisation and optimisation (Eqs. 15–16):
$$q(z_t\mid x_{t-1})=\mathcal N\big(\mu_t+K_t(x_{t-1}-\bar x_{t-1}),\,\mathrm{diag}(\sigma_t^2)\big),\quad u_t=u_{\max}\tanh(z_t),\qquad F_{\mathrm{EFE}}\approx\tfrac1N\sum_{n=1}^N\sum_{t=1}^T\ell_t^{(n)}$$
$\lambda=\{\mu_t,K_t,\sigma_t\}$ optimised by reparameterised gradients through $N$ sampled trajectories (each with one sampled $\theta$); receding horizon, warm-started from the previous plan.

## What it can do that earlier methods could not
- Keeps the epistemic terms of EFE with a generic learned neural model in continuous control (earlier EFE planners: known model structure; deep AIF agents: policy nets or no information gain; Tschantz et al. 2020 used a related "free energy of the expected future").
- Sparse-reward pendulum, mountain car, acrobot, cart-pole swing-up, 10 episodes from scratch, one configuration: fraction of steps in goal in episode 10 — pendulum 0.75, acrobot 0.21, cart-pole 0.89; no baseline (PETS, PETS + tuned disagreement bonus, MBPO, SAC) exceeds 0.42 on any problem. Without the epistemic terms the same agent never reaches the goal on pendulum, mountain car, acrobot (a random policy does).
- Information gain is large in unvisited states, decays as the model learns (≈0.03 nats/step by episode 10), and the preference takes over; performance holds over 100 episodes. Works across τ from 0.1× to 1×.

## Compute at inference
Per environment step: 10 Adam steps (100 at episode start) × N = 16 trajectories × horizon T = 40 × (two MLP feature passes + two quadratic forms $\phi^\top S\phi$ of size = feature width); plus 128-trajectory selection between two candidate plans and 20 Newton steps. Requires backprop through the model at every step (test-time gradient on plan parameters, not on weights). Model retraining every 100 steps (250 Adam steps); $S_x,S_y$ in closed form after each retrain. Memory: features of all data enter only through the d×d matrices S, so belief storage is constant. With 64-unit MLPs this is tens of thousands of small matmuls per step: feasible at 10 Hz on Apple silicon for low-dimensional states, not for pixel latents without shrinking N, T.

## Relevance here
- Learning by living: the Bayesian last layer gives an online, closed-form "how much would this teach me" signal from a single stream with no ensemble — a direct, cheap curiosity term for a partner model ("which act would tell me most about how this person responds?").
- Rich internal state: shows that the exploration/exploitation balance can be a single interpretable scale (preference temperature) that an affect variable could set (e.g. low arousal/security → lower τ, more exploitation).
- Caveats: low-dimensional classic control; the per-step information gain uses a Bethe-type factorisation (authors expect trajectory-level gain to be better); goals beyond the horizon T give no gradient; non-representable dynamics (inelastic wall collisions) defeat it.
