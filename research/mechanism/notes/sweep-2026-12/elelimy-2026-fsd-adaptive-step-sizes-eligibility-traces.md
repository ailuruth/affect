# Elelimy & White 2026: "On Adaptive Step Sizes for Eligibility Traces in Deep Reinforcement Learning"

Citation: Esraa Elelimy, Martha White. "On Adaptive Step Sizes for Eligibility Traces in Deep Reinforcement Learning." arXiv:2611.29178, 22 Nov 2026. Code: github.com/esraaelelimy/ada_traces. Link: https://arxiv.org/abs/2611.29178
Read: arXiv v1 HTML, §3 (Theorem 3.1, Theorem 3.2, Proposition 3.3), §4 (Proposition 4.1, Corollary 4.2), §5 (FSD derivation for values and policies), §6 (MuJoCo and MinAtar results, text only).
Topic: 3 — Continual learning for one agent living with one person

## Idea in plain words
Streaming learners with eligibility traces (Stream-X and its successors) learn from each moment as it happens and spread credit back over the recent past via a decaying trace of gradients. In deep RL people put an adaptive per-parameter step size (Adam, RMSProp) in front of the trace update. The paper proves this "naive" placement is wrong: it no longer equals the λ-return (forward view) update, it can converge to a different fixed point, and the error grows with how fast the step sizes change times the trace size. The correct backward view puts the step size inside the trace. Worse, Adam/RMSProp/AdaGrad have no correct online backward view at all, because their statistics depend on future TD errors. The fix, FSD, is a preconditioner built only from the gradient of the prediction (not of the loss): a diagonal Gauss–Newton (for values) or Fisher (for policies) metric, i.e. step sizes measured as distance in function space. It is exact in the trace, needs no tuning beyond Adam-like defaults, and beats StreamAC/StreamQ.

## Core equations
Naive vs traced update (Eqs. 8–9):
$$\text{naive: }\ \mathbf w_{t+1}=\mathbf w_t+\boldsymbol\alpha_t\odot\delta_t\bar{\mathbf z}_t,\ \ \bar{\mathbf z}_t=\gamma\lambda\bar{\mathbf z}_{t-1}+\nabla_{\mathbf w}\hat v(S_t,\mathbf w_t)$$
$$\text{traced: }\ \mathbf w_{t+1}=\mathbf w_t+\delta_t\mathbf z_t,\ \ \mathbf z_t=\gamma\lambda\mathbf z_{t-1}+\boldsymbol\alpha_t\odot\nabla_{\mathbf w}\hat v(S_t,\mathbf w_t)$$
- $\boldsymbol\alpha_t$: vector step size; $\delta_t$: TD error; $\gamma,\lambda$: discount and trace decay. Theorem 3.1: the traced form equals $\sum_t\boldsymbol\alpha_t\odot\delta^\lambda_t\nabla\hat v$ (forward view with λ-return error $\delta^\lambda_t$) for any step-size sequence.

Error of the naive update (Prop. 3.3):
$$\Delta_e=\gamma\lambda\sum_{t=1}^{T-1}\delta^\lambda_t\,\boldsymbol\psi_t,\qquad \boldsymbol\psi_t=(\boldsymbol\alpha_t-\boldsymbol\alpha_{t-1})\odot\bar{\mathbf z}_{t-1}$$

FSD preconditioner, values (§5):
$$\mathbf w_{t+1}=\arg\min_{\mathbf w}\Big[\ell(\mathbf w_t)+\nabla\ell^\top(\mathbf w-\mathbf w_t)+\tfrac1\alpha D(\mathbf w_t,\mathbf w)\Big],\quad D\approx\tfrac12(\mathbf w-\mathbf w_t)^\top\mathbf G_t(\mathbf w-\mathbf w_t),\quad \mathbf G_t=\mathbb E_s[\nabla\hat v\,\nabla\hat v^\top]$$
$$\hat{\mathbf m}_t=\beta\hat{\mathbf m}_{t-1}+(1-\beta)(\nabla_{\mathbf w}\hat v(S_t,\mathbf w_t))^2,\ \ \mathbf m_t=\frac{\hat{\mathbf m}_t}{1-\beta^t},\ \ \boldsymbol\alpha_t=\frac{\alpha}{\sqrt{\mathbf m_t+\epsilon}},\ \ \mathbf z_t=\gamma\lambda\mathbf z_{t-1}+\boldsymbol\alpha_t\odot\nabla\hat v,\ \ \mathbf w_{t+1}=\mathbf w_t+\delta_t\mathbf z_t$$
- $D$: function-space distance (expected squared change of the value function, linearised); $\mathbf G_t$: Gauss–Newton matrix, approximated by its diagonal with an EMA; crucially it contains no TD error, so the traced update is an exact backward view.
- Policies: same with $\mathbf F_t=\mathbb E[\nabla\ln\pi\,\nabla\ln\pi^\top]$ (Fisher, second-order KL), EMA of $(\nabla_\theta\ln\pi(A_t|S_t))^2$, plus an EMA-smoothed entropy-gradient term.

## What it can do that earlier methods could not
- Establishes (Cor. 4.2) that Adam, RMSProp and AdaGrad cannot be combined correctly with online eligibility traces; earlier streaming methods (e.g. Stream-X's ObGD, TIDBD) placed step sizes outside the trace.
- MuJoCo (5 M steps, 30 seeds, lr 1e-4, β = 0.999, λ = 0.8, no per-task sweep): AC(λ)+FSD has the highest return in HalfCheetah and Humanoid-Standup, learns faster than all baselines in Ant and Humanoid; PPO/Gradient-PPO better in Walker2d; StreamAC had failed seeds in Reacher. With AC(λ), SGD and naive Adam did not learn Humanoid; FSD best everywhere except Hopper (tie with SGD).
- MinAtar: Q(λ)/QRC(λ)+FSD beat StreamQ in all five games; vs DQN with replay: better in Seaquest, similar in Freeway and SpaceInvaders, worse in Asterix and Breakout. (Curves only; no table numbers taken.)

## Compute at inference
- Same as streaming TD(λ): one forward/backward per step, one EMA vector and one trace vector per parameter group (O(P) memory), no replay, no target network. The preconditioner needs the gradient of the prediction (already computed for the trace), so no extra backward pass.

## Relevance here
- Learning by living: for any multi-step credit assignment in the agent (e.g. linking a partner's smile to something the agent did seconds earlier), this is the correct way to combine traces with adaptive step sizes; the naive Adam-in-front recipe silently changes what is learned.
- Function-space step sizes are the same principle as intentional updates (Sharifnassab 2026) and the Kalman gain (HiLoFi): measure learning in units of output change, not parameter change. Three independent 2025–2026 lines converge on this.
- Caveat: diagonal approximation; RL benchmarks only.
