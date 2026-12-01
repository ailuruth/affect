# Farr, Reddi, D'Eramo, Peters 2026: "Streaming Reinforcement Learning under Partial Observability with Real-Time Recurrent Learning"

Citation: Noah Farr, Aryaman Reddi, Carlo D'Eramo, Jan Peters. "Streaming Reinforcement Learning under Partial Observability with Real-Time Recurrent Learning." arXiv:2605.24709 (v2), 23 May 2026. Link: https://arxiv.org/abs/2605.24709
Read: arXiv v2 HTML, §2–6 (background, method, MemoryChain, POPGym, masked MuJoCo, staleness analysis, limitations). Appendix C (staleness bound) only skimmed via §4.4.
Topic: 3 — Continual learning for one agent living with one person

## Idea in plain words
Streaming RL (batch size 1, no replay) had only been shown with feed-forward networks, i.e. for fully observed problems. An agent with an internal state needs a recurrent network, but truncated backprop-through-time with a one-sample stream collapses to a one-step gradient, and exact real-time recurrent learning (RTRL) costs O(n^4) per step for a dense RNN. The paper inserts a layer of Recurrent Trace Units (RTUs; Elelimy et al. 2024) — a diagonal, complex-valued linear recurrence — between the encoder and the value/policy heads. Because each hidden unit only feeds back onto itself, exact RTRL costs time and memory linear in the parameter count, so the sensitivity of the hidden state to the recurrent weights can be carried forward step by step and fed into the usual eligibility trace. The encoder below gets only a one-step gradient. The result keeps credit over long gaps (up to 128 steps) where every truncated alternative collapses after 16.

## Core equations
Streaming eligibility-trace update (Eqs. 1–3):
$$\mathbf z_t=\gamma\lambda\,\mathbf z_{t-1}+\mathbf g_t,\qquad \mathbf w_{t+1}=\mathbf w_t+\alpha\,\delta_t\,\mathbf z_t$$
- $\mathbf g_t$: per-step gradient of the value (or log-policy) w.r.t. all parameters; $\delta_t$: TD error; $\gamma,\lambda$: discount and trace decay.

RTRL (Eq. 4) for $\mathbf h_t=\mathbf f(\mathbf h_{t-1},\mathbf x_t;\boldsymbol\psi)$:
$$\frac{\partial\mathbf h_t}{\partial\boldsymbol\psi}=\frac{\partial\mathbf f}{\partial\boldsymbol\psi}+\frac{\partial\mathbf f}{\partial\mathbf h_{t-1}}\frac{\partial\mathbf h_{t-1}}{\partial\boldsymbol\psi}$$
- $\boldsymbol\psi$: recurrent parameters; the sensitivity $\mathbf S_t=\partial\mathbf h_t/\partial\boldsymbol\psi$ is carried forward instead of unrolling backward.

RTU recurrence (Eq. 5):
$$\mathbf h_t=\boldsymbol\Lambda\mathbf h_{t-1}+\mathbf W\mathbf x_t,\qquad \boldsymbol\Lambda=\mathrm{diag}(\lambda_k),\quad \lambda_k=r_k(\cos\Omega_k+i\sin\Omega_k)$$
- $\mathbf x_t$: encoder features; $r_k$ (magnitude, sets memory length) and $\Omega_k$ (rotation frequency) are learned per unit; $\mathbf W$: input weights.
- Because $\boldsymbol\Lambda$ is diagonal, Eq. 4 reduces to per-unit recursions (my own reduction of Eqs. 4–5, not printed in the paper): $S^{\lambda}_{t,k}=h_{t-1,k}+\lambda_k S^{\lambda}_{t-1,k}$ and $S^{W}_{t,kj}=x_{t,j}+\lambda_k S^{W}_{t-1,kj}$, i.e. one extra number per recurrent parameter.
- Head gradient: ordinary backprop through the head to $\mathbf h_t$, then multiply by $\mathbf S_t$ to get the recurrent-parameter gradient "across the entire history at $O(|\boldsymbol\psi|)$ per step"; encoder: backprop through one recurrence step only.

## What it can do that earlier methods could not
- MemoryChain (cue at t=0, reward for reproducing it at t=L): streaming feed-forward, GRU-TBPTT(1) and RTU-TBPTT(1) drop to near-zero return beyond L=16; RTU with exact RTRL keeps performance up to L=128.
- POPGym (long-memory discrete control): competitive with batched recurrent PPO without replay or batches. Masked MuJoCo (velocities hidden): recovers "a substantial fraction" of batched performance.
- Staleness analysis: RTRL sensitivities are computed with weights that keep changing; the paper bounds this error (scales with per-step update size and with $(1-\rho)^{-2}$ for contraction $\rho$) and gives a first-order Taylor correction that helps most at long horizons.
- Earlier streaming deep RL (Stream-X, AVG) was limited to fully observable tasks.

## Compute at inference
- Forward: one diagonal recurrence, O(n) per step for n hidden units plus the encoder and heads.
- Learning: RTRL trace for the RTU costs O(|ψ|) time and memory (same order as the parameters); eligibility trace O(P). Constant memory in time, fully recurrent, backprop at test time (one step through the encoder). Fig. 1(a): per-step wall-clock of RTU+RTRL tracks feed-forward backprop as width grows; GRU/LSTM under RTRL show the O(n^4) blow-up.

## Relevance here
- Rich internal state + learning by living: a recurrent internal state whose own dynamics (decay rates $r_k$, rotation frequencies $\Omega_k$) are learned online from one stream, at constant cost — exactly the shape of a 10 Hz affect core that must tune its own time constants to one person.
- The RTU is a bank of damped oscillators; the learned $(r_k,\Omega_k)$ are directly readable as time constants and rhythms (e.g. turn-taking rhythm, mood drift), which suits interpretability goals.
- Caveat: the encoder only gets a one-step gradient, so slow representation learning still needs another mechanism; staleness grows with the optimiser's step size (ObGD's large steps made it worse than plain SGD).
- Caveat: evaluated on RL benchmarks, not on long real-world streams.
