# Sharifnassab, Elsayed, De Asis, Mahmood, Sutton 2026: "Intentional Updates for Streaming Reinforcement Learning"

Citation: Arsalan Sharifnassab, Mohamed Elsayed, Kris De Asis, A. Rupam Mahmood, Richard S. Sutton. "Intentional Updates for Streaming Reinforcement Learning." arXiv:2604.19033, 21 Apr 2026. Link: https://arxiv.org/abs/2604.19033
Read: arXiv v1 HTML, §3–7 (derivations, algorithms, experiments, ablations, Table 1), App. E summary (FLOPs).
Topic: 3 — Continual learning for one agent living with one person

## Idea in plain words
A learning rate set in parameter units does not say how much the network's output will change on this step; with batch size 1 that change can be huge or tiny from one step to the next. "Intentional updates" turn this around: first decide how much the prediction (or the policy) should change, then solve for the step size that makes that happen under a first-order approximation. For value learning the intended outcome is "close a fixed fraction η of the current TD error"; for policy learning it is "change the log-probability of the taken action by about η, scaled by the normalised advantage", a cheap proxy for a per-step KL budget. In the linear case this is the classic Normalised LMS rule. The authors extend it to eligibility traces (where one update changes a fading history of predictions) and to RMSProp-style diagonal scaling, and get streaming agents that are stable with one setting across benchmark families.

## Core equations
General rule (Eqs. 3–5):
$$y_t(\mathbf w_{t+1})\approx y_t(\mathbf w_t)+\Delta_t,\qquad \mathbf w_{t+1}=\mathbf w_t+\alpha_t\mathbf d_t\ \Rightarrow\ \alpha_t=\frac{\Delta_t}{\nabla y_t(\mathbf w_t)^\top\mathbf d_t}$$
- $y_t$: the scalar quantity to control on this step (a value, an action value, a log-probability); $\Delta_t$: intended change; $\mathbf d_t$: update direction from any learning rule. Safeguard: $\alpha_t=\Delta_t/(\|\mathbf d_t\|\|\nabla y_t\|)$ (Cauchy–Schwarz).

Intentional TD(0) (Eqs. 6–7):
$$V_{\mathbf w_{t+1}}(s_t)\approx V_{\mathbf w_t}(s_t)+\eta\,\delta_t\ \Rightarrow\ \alpha_t=\frac{\eta}{\|\nabla_{\mathbf w}V_{\mathbf w_t}(s_t)\|_2^2}$$
- $\eta\in(0,1]$: fraction of the TD error to remove per step; the momentary error then contracts by $(1-\eta)$.

Intentional TD(λ) with diagonal scaling (Eqs. 8–12):
$$\mathbf w_{t+1}=\mathbf w_t+\alpha_t\,\delta_t\,\boldsymbol\rho_t\,\mathbf z_t,\qquad \boldsymbol\rho_t=1/\sqrt{\boldsymbol\nu_t+\epsilon},\qquad \sigma_\tau=\langle\mathbf g_\tau,\boldsymbol\rho_\tau\mathbf g_\tau\rangle,\quad \bar\sigma_t=\sum_{\tau\le t}(\lambda\gamma)^{t-\tau}\sigma_\tau$$
$$\alpha_t=\frac{\eta}{\sqrt{\bar\sigma_t\,\langle\boldsymbol\rho_t\mathbf z_t,\mathbf z_t\rangle}}$$
- $\mathbf z_t$: eligibility trace; $\boldsymbol\nu_t$: EMA of squared gradients (RMSProp); $\mathbf g_\tau$: value gradient at step $\tau$; $\bar\sigma_t$: discounted running sum kept online. This choice makes the discounted RMS change of recent predictions $\lesssim\eta|\delta_t|$ (Eq. 9). The naive $\alpha_t=\eta/\langle\boldsymbol\rho\mathbf z,\mathbf z\rangle$ is shown to scale wrongly with the trace.

Intentional policy gradient (Eqs. 13–16):
$$\log\pi_{\theta_{t+1}}(a_t|s_t)-\log\pi_{\theta_t}(a_t|s_t)\approx\eta\frac{A_t}{\bar A_t},\qquad \alpha_t=\frac{\eta}{\bar A_t\,\|\mathbf g_t\|_2^2},\qquad \mathbf g_t=\nabla_\theta\log\pi_{\theta_t}(a_t|s_t)$$
- $A_t$: advantage estimate; $\bar A_t$: bias-corrected EMA of $|A_t|$. For small steps $D_{KL}(\pi_t\|\pi_{t+1})\approx\tfrac12\mathbb E_a[(\Delta\log\pi)^2]$, so $\eta$ sets the per-step KL scale.

## What it can do that earlier methods could not
- Meta-parameter in functional units: $\eta$ means "fraction of error removed" or "per-step policy change", so one setting transfers across MuJoCo, DM Control, MinAtar and Atari; Stream-X (Elsayed et al. 2024) needed its normalisation wrappers to get comparable transfer.
- Beats Stream-X's StreamAC/StreamTD in the same codebase; "frequently on par with batch and replay-buffer approaches" (abstract). Lower value-prediction error under a fixed policy than StreamTD(λ) throughout learning.
- Much more robust to removing Stream-X's crutches (Table 1, Ant): without reward scaling Intentional AC 5423 vs StreamAC 558; without sparse init 3818 vs 2039; without input normalisation 4509 vs 3604; standard 5513 vs 4898.
- Approximate FLOPs (App. E): one SAC update costs more than 100× one Intentional AC update; Intentional AC runs on one CPU.

## Compute at inference
- Same as streaming TD/AC: one forward + one backward per step, plus O(P) for the trace, the RMSProp accumulator and two inner products ($\langle\boldsymbol\rho\mathbf z,\mathbf z\rangle$, $\sigma_t$). Scalar extra state: $\bar\sigma_t$, $\bar A_t$. Constant memory, no replay, test-time backprop every step.

## Relevance here
- Learning by living: a principled way to set per-step plasticity for any online predictor of the partner or of the agent's own body: "each new observation should move my prediction by η of my surprise". This makes the learning rate itself an interpretable internal variable (it could be modulated by arousal or by confidence) — a candidate place to couple affect to learning.
- The policy version gives a per-step behaviour-change budget in KL units, useful to keep an agent living with one person from lurching after one strong reward.
- Caveat: sample-dependent step sizes reweight states/actions (App. B); harmless in their tests, but with a single person's skewed stream this bias should be monitored.
- Caveat: tested on RL benchmarks only, not on multi-month non-stationary streams.
