# Duran-Martin, Sánchez-Betancourt, Cartea, Murphy 2025: "Martingale Posterior Neural Networks for Fast Sequential Decision Making"

Citation: Gerardo Duran-Martin, Leandro Sánchez-Betancourt, Álvaro Cartea, Kevin Murphy. "Martingale Posterior Neural Networks for Fast Sequential Decision Making." arXiv:2506.11898 (v2, 8 Oct 2025); NeurIPS 2025 per arXiv journal-ref. Link: https://arxiv.org/abs/2506.11898
Read: arXiv v2 HTML, §3.2–4.1 (EKF for online learning, HiLoFi algorithm, Proposition 4.1 error bound, posterior predictive, complexity), App. B (EKF equations), App. D.2 complexity lines; §5 experiment headings and text only. Roots of the line, not noted separately: LoFi (Chang et al. 2023, arXiv:2305.19535) and the BONE framework (Duran-Martin et al., arXiv:2411.10153), abstracts only.
Topic: 3 — Continual learning for one agent living with one person

## Idea in plain words
Treat the network's weights as a hidden state that slowly drifts (a random walk), and each new observation as a noisy measurement of the network's output. Then online learning is Kalman filtering: each step moves the weights by a gain times the prediction error, and the covariance says how sure the model is about each direction in weight space. Full Kalman filtering is impossible for big networks (P² memory, P³ compute), so HiLoFi keeps a full covariance only for the last layer and a low-rank covariance (rank d_h) for all hidden layers, linearising the network around the current weights every step. The drift noise Q keeps the covariance from collapsing, so the learner never becomes infinitely confident and keeps adapting in a non-stationary world. The same covariance gives a predictive uncertainty (epistemic + aleatoric) for decisions — here used for Thompson-like sampling directly from the one-step predictive, 10–100× faster than classical Thompson sampling.

## Core equations
State-space model (Eqs. 4–5, 8; App. B Eq. 11–12):
$$\boldsymbol\theta_t=\boldsymbol\theta_{t-1}+\mathbf u_t,\ \ \mathrm{Var}(\mathbf u_t)=\mathbf Q_t;\qquad \mathbf y_t\approx f(\boldsymbol\theta_{t-1|t-1},\mathbf x_t)+\tilde{\mathbf J}_t(\boldsymbol\theta_t-\boldsymbol\theta_{t-1|t-1})+\mathbf e_t,\ \ \mathrm{Var}(\mathbf e_t)=\mathbf R_t$$
- $\boldsymbol\theta=(\boldsymbol\ell,\mathbf h)$: last-layer and hidden-layer weights; $f=\boldsymbol\ell^\top\phi(\mathbf x,\mathbf h)$; $\tilde{\mathbf J}_t=[\tilde{\mathbf L}_t\ \tilde{\mathbf H}_t]$: Jacobian of the output w.r.t. last- and hidden-layer weights at the previous estimate; $\mathbf Q_t=\mathrm{diag}(q_\ell\mathbf I,q_h\mathbf I)$: drift covariance; $\mathbf R_t$: observation noise.

EKF recursion (App. B, Eqs. 18–19):
$$\boldsymbol\Sigma_{t|t-1}=\boldsymbol\Sigma_{t-1|t-1}+\mathbf Q_t,\quad \mathbf S_t=\tilde{\mathbf J}_t\boldsymbol\Sigma_{t|t-1}\tilde{\mathbf J}_t^\top+\mathbf R_t,\quad \mathbf K_t=\boldsymbol\Sigma_{t|t-1}\tilde{\mathbf J}_t^\top\mathbf S_t^{-1}$$
$$\boldsymbol\theta_{t|t}=\boldsymbol\theta_{t|t-1}+\mathbf K_t\boldsymbol\epsilon_t,\quad \boldsymbol\epsilon_t=\mathbf y_t-f(\boldsymbol\theta_{t-1|t-1},\mathbf x_t),\quad \boldsymbol\Sigma_{t|t}=(\mathbf I-\mathbf K_t\tilde{\mathbf J}_t)\boldsymbol\Sigma_{t|t-1}(\mathbf I-\mathbf K_t\tilde{\mathbf J}_t)^\top+\mathbf K_t\mathbf R_t\mathbf K_t^\top$$
- $\mathbf K_t$: gain (per-direction learning rate set by uncertainty); $\boldsymbol\epsilon_t$: innovation (prediction error).

HiLoFi approximation: $\hat{\boldsymbol\Sigma}_t^{1/2}=\mathrm{diag}(\hat{\boldsymbol\Sigma}_{\ell,t}^{1/2},\mathbf C_t)$ — full Cholesky factor for the last layer, rank-$d_h$ factor $\mathbf C_t\in\mathbb R^{d_h\times D_h}$ for hidden layers, refit each step by the best block-diagonal, rank-$d_h$ approximation of the updated covariance (error bounded in Prop. 4.1).

Posterior predictive (Eq. 10):
$$p(\mathbf y_{t+1}|\mathbf x_{t+1})=\mathcal N\big(f(\boldsymbol\ell_{t|t},\mathbf h_{t|t},\mathbf x_{t+1}),\ \tilde{\mathbf L}_{t+1}\boldsymbol\Sigma_{\ell,t}\tilde{\mathbf L}_{t+1}^\top+\tilde{\mathbf H}_{t+1}\boldsymbol\Sigma_{h,t}\tilde{\mathbf H}_{t+1}^\top+\mathbf R_{t+1}\big)$$

## What it can do that earlier methods could not
- Second-order, uncertainty-aware online learning of a whole network from one pass, replay-free, with a per-direction learning rate (the gain) that shrinks where the model is confident and grows where it is not — what SGD-based streaming learners lack.
- Calibrated "in-between" uncertainty like a Gaussian process (§5.1); on the MNIST contextual bandit (LeNet-5, binary feedback, 10 runs) the top three methods by cumulative reward are HiLoFi, LoLoFi, LRKF (ahead of LoFi and an online last-layer Laplace baseline); 10–100× faster decisions than classical Thompson sampling at comparable or better reward (abstract; Table 2 not copied).
- Non-stationarity is handled by $\mathbf Q_t$ (prevents covariance collapse); the BONE framework (2411.10153) adds changepoint/run-length variables on top for abrupt shifts.

## Compute at inference
- Per step: $O(D_\ell(D_\ell+D_y)^2+D_h(d_h+D_y)^2)$; the LoLoFi variant $O(D_\ell^3+D_hd_h^2)$. $D_\ell$: last-layer size, $D_h$: hidden parameter count, $d_h$: rank (small, e.g. tens), $D_y$: output dimension. Memory $O(D_\ell^2+D_hd_h)$.
- Needs the Jacobian of the output w.r.t. all weights each step ($D_y$ backward passes or one Jacobian-vector pass per output). My estimate from the complexity formula (not a measured number): for a small affect-core network ($D_h\sim10^5$, $d_h\sim10$, $D_y\sim10$) the hidden-layer term is about $4\times10^7$ operations per step — feasible at 10 Hz on a Mac. Constant memory, recursive, no replay.

## Relevance here
- Learning by living with calibrated confidence: the agent's prediction of the partner (next expression, next turn) gets an explicit uncertainty that is both a decision input and a natural affective variable (uncertainty / surprise = innovation normalised by $\mathbf S_t$).
- The drift variance $q$ is an interpretable "how fast do I expect this person to change" knob; making it state-dependent (raised by surprise) gives adaptive forgetting with a Bayesian reading.
- Kalman-filter gain is a principled stability–plasticity controller: directions the model is sure about barely move (protection against forgetting), uncertain ones move fast.
- Caveat: linearisation error is not bounded; tested on bandits, MNIST/CIFAR online classification and Bayesian optimisation, not on long multimodal streams.
