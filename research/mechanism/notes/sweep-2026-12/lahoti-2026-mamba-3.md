# Lahoti et al. 2026: "Mamba-3: Improved Sequence Modeling using State Space Principles"
Citation: Aakash Lahoti, Kevin Y. Li, Berlin Chen, Caitlin Wang, Aviv Bick, J. Zico Kolter, Tri Dao, Albert Gu. "Mamba-3: Improved Sequence Modeling using State Space Principles." ICLR 2026. arXiv:2603.15569v1 (16 Mar 2026). Link: https://arxiv.org/abs/2603.15569
Read: arXiv v1 HTML, abstract, §1, §2.2, §3.1–3.4 (Props. 1–4, MIMO), §4.2–4.4 (Table 5 ablation and formal-language results, Table 6 kernel latency, Fig. 3 state-size Pareto). Appendix proofs not read.
Topic: 1 — new sequence and memory primitives beyond softmax attention

## Idea in plain words
Mamba-3 goes back to the continuous-time picture of a state-space model (a linear ODE driven by the input) and changes three things relative to Mamba-2. (1) It discretises the input integral with a trapezoid-like rule that mixes the previous and the current input, which acts like a learned width-2 convolution inside the recurrence and makes the usual separate short convolution unnecessary. (2) It lets each pair of state coordinates rotate by a data-dependent angle (a complex-valued state), which gives the "rotation" dynamics needed for counting modulo n and parity — things real, positive-decay SSMs provably cannot do. This rotation is implemented cheaply as a data-dependent rotary embedding on the B/C (key/query) projections. (3) It widens the input and output of the state update from rank 1 to rank R (multi-input multi-output), which uses idle compute during memory-bound decoding without increasing the state size.

## Core equations
Continuous-time SSM and Mamba-2's recurrence (paper Eq. 1):
$$\dot h(t)=A(t)h(t)+B(t)x(t),\quad y(t)=C(t)^\top h(t);\qquad h_t=\alpha_t h_{t-1}+\gamma_t B_t x_t,\ \ y_t=C_t^\top h_t$$
$h\in\mathbb{R}^N$ state; $x$ scalar input channel; $A_t=A_t I$ scalar-times-identity transition; $\alpha_t=e^{\Delta_t A_t}$ decay; $\Delta_t>0$ data-dependent step size (Mamba-2 uses $\gamma_t=\Delta_t$); $B_t,C_t\in\mathbb{R}^N$ data-dependent input/readout vectors.

Exponential-trapezoidal discretisation (Prop. 1, Eqs. 5–6):
$$h_t=e^{\Delta_tA_t}h_{t-1}+(1-\lambda_t)\Delta_t e^{\Delta_tA_t}B_{t-1}x_{t-1}+\lambda_t\Delta_t B_t x_t \;=\;\alpha_t h_{t-1}+\beta_t B_{t-1}x_{t-1}+\gamma_t B_t x_t$$
$\lambda_t\in[0,1]$ data-dependent; $\lambda_t=1$ recovers Mamba-2 ("exponential-Euler"), $\lambda_t=1/2$ the classical trapezoid rule.

Complex state as rotations (Prop. 2, Eq. 9):
$$h_t=e^{\Delta_tA_t}R_t h_{t-1}+\Delta_t B_t x_t,\qquad R_t=\mathrm{Block}\{R(\Delta_t\theta_t[i])\}_{i=1}^{N/2},\ R(\theta)=\begin{pmatrix}\cos\theta&-\sin\theta\\ \sin\theta&\cos\theta\end{pmatrix}$$
$\theta_t\in\mathbb{R}^{N/2}$ data-dependent angles. Prop. 3: equivalent to a scalar-decay SSM with $B_t,C_t$ multiplied by the cumulative rotation $\prod_{i\le t}R_i^\top$ ("RoPE trick"), so cost stays that of a real SSM.

MIMO (Eqs. 12–14, simplified): $B_t\in\mathbb{R}^{N\times R}$, $x_t\in\mathbb{R}^{P\times R}$, $C_t\in\mathbb{R}^{N\times R}$, state $h_t\in\mathbb{R}^{N\times P}$:
$$h_t=\alpha_t h_{t-1}+\Delta_t B_t x_t^\top,\qquad y_t=C_t^\top h_t$$
$R$ = MIMO rank (they use $R=4$); FLOPs per decode step grow by $R$ while memory traffic (dominated by $h_t$) barely changes.

## What it can do that earlier methods could not
- State tracking with a cheap diagonal-like recurrence: on Parity / modular arithmetic without brackets / with brackets (scaled accuracy, Table 5b) Mamba-3 gets 100.0 / 98.51 / 87.75, versus Mamba-2 0.90 / 47.81 / 0.88; Mamba-3 with standard (data-independent) RoPE or no RoPE fails (≤20.7). Gated DeltaNet with eigenvalues in [−1,1] reaches 100 / 99.25 / 93.5, so Mamba-3 matches the negative-eigenvalue route (grazzi-2024-negative-eigenvalues-linear-rnn.md) by a different mechanism (rotation instead of reflection).
- Same perplexity at half the state: Mamba-3 MIMO with state 64 matches Mamba-2 with state 128 (440M models, Fig. 3).
- Short convolution becomes optional (440M ablation: 15.72 ppl without conv vs 15.85 with conv; removing bias and trapezoid gives 16.68).
- At 1.5B, +0.6 points downstream over Gated DeltaNet (SISO), +1.8 (MIMO).
- Caveat seen in another paper (hejabi-2026-voltic.md, Table 1): Mamba-3 is very weak on multi-query associative recall in small 2-layer settings (≈12% on standard MQAR where delta-rule models reach ~100%). It is a good state tracker / smoother, not a key-value store.

## Compute at inference
Recurrent, constant memory: state per head $N\times P$ (e.g. $N=64$–$128$, $P$ = head dim 64). SISO decode ≈ $5NP$ FLOPs per head per token; MIMO ≈ $4NPR+NP$. Kernel latency (Table 6, H100, bf16, $d_{state}=128$): Mamba-3 SISO 0.156 ms vs Mamba-2 0.203 ms vs GDN 0.257 ms; MIMO ($R=4$) 0.179 ms. No backprop at test time. On a Mac at 10 Hz with a state of a few thousand numbers this cost is negligible; the rotation costs one 2×2 rotation per coordinate pair.

## Relevance here
- Rich internal state: a complex/rotating state gives oscillatory and phase-like dynamics (counting, cyclic phases, turn-taking rhythm) inside a cheap linear SSM; the angle $\theta_t$ can be driven by the partner's signals, so "where we are in an exchange cycle" can be tracked as a phase.
- The exponential-trapezoidal step is a principled discretisation for a continuous-time internal state running at a fixed 10 Hz but driven by irregular events (each step uses both the previous and current input).
- MIMO is the cheap way to make a small state more expressive: more input/output directions per step without more state memory.
- Caveat: no key–value recall; for "remembering what this person said / did" pair it with a delta-rule memory (KDA, Voltic) — the hybrid pattern most 2026 papers converge on.
