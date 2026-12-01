# Rusch & Rus 2025: "Oscillatory State-Space Models"
Citation: T. Konstantin Rusch, Daniela Rus. "Oscillatory State-Space Models" (LinOSS). ICLR 2025 (oral); arXiv:2410.03943 (v1 Oct 2024, v3). Link: https://arxiv.org/abs/2410.03943
Read: arXiv v3 HTML, §2 (model, both discretizations, scan), §3 (Props. 3.1–3.2, Thm. 3.3), §4.1–4.3 tables, App. B.2.
Topic: 7, differentiable operations from physics/maths turned into layers (root of the oscillatory-SSM line; not in repo before this sweep)

## Idea in plain words
Each state unit is a forced harmonic oscillator (a mass on a spring pushed by the input), with a position y and a velocity z. The layer is linear and diagonal (oscillators are not coupled to each other), so it runs as an elementwise recurrence or a parallel scan, like S5 or the LRU. The trick is the choice of discretization: an implicit step (LinOSS-IM) gives oscillation with slight built-in damping (forgetting), while a symplectic implicit-explicit step (LinOSS-IMEX) conserves energy exactly (no forgetting, time-reversible). Stability needs only one constraint: the squared frequencies A must be non-negative. A nonlinear GLU between layers makes the stack universal for causal continuous operators.

## Core equations
Continuous system (diagonal $A \ge 0$):
$$ y''(t) = -A\,y(t) + B\,u(t) + b, \qquad x(t) = C\,y(t) + D\,u(t) $$
written first-order with $z = y'$: $z' = -Ay + Bu$, $y' = z$.
- $y\in\mathbb{R}^m$ oscillator positions (hidden state), $z\in\mathbb{R}^m$ velocities; $u\in\mathbb{R}^p$ input; $x$ output; $A$ diagonal (squared natural frequencies); $B,C,D$ dense projections; $b$ bias.

Implicit (IM) step, state $\mathbf{x}_n=[z_n, y_n]$:
$$ z_n = z_{n-1} + \Delta t(-A y_n + B u_n),\quad y_n = y_{n-1}+\Delta t\, z_n \;\Rightarrow\; \mathbf{x}_n = M^{IM}\mathbf{x}_{n-1} + F^{IM}_n,\quad M^{IM}=\begin{bmatrix} S & -\Delta t A S\\ \Delta t S & S\end{bmatrix},\; S=(I+\Delta t^2 A)^{-1} $$
Implicit-explicit (IMEX, symplectic) step:
$$ z_n = z_{n-1} + \Delta t(-A y_{n-1} + B u_n),\quad y_n = y_{n-1}+\Delta t\, z_n,\qquad M^{IMEX}=\begin{bmatrix} I & -\Delta t A\\ \Delta t I & I-\Delta t^2 A\end{bmatrix} $$
- $\Delta t$ step size; $S$ is diagonal so $M$ is four diagonal blocks (cost O(m)).

Eigenvalues (Prop. 3.1): for IM, $|\lambda_j|^2 = S_{kk} = 1/(1+\Delta t^2 A_{kk}) \le 1$; for IMEX, $|\lambda_j| = 1$ exactly (energy conserving; the IMEX scheme preserves a Hamiltonian $H=\tfrac12\sum_k A_k y_k^2 + z_k^2 - 2(\sum_l B_{kl}u_l)y_k$ up to discretization, and phase-space volume).
Parameterization: $A=\mathrm{ReLU}(\hat A)$ (or $\hat A^2$); init $A_{kk}\sim U[0,1]$, $\Delta t=1$.

## What it can do that earlier methods could not
- Stability from a single sign constraint, with no need for the careful eigenvalue-on-the-ring parameterizations of LRU/S5 or HiPPO initialization (S4). The IM variant forgets at a rate tied to frequency; the IMEX variant never forgets (exact unit-modulus spectrum), which earlier first-order diagonal SSMs (S5, LRU, Mamba) cannot give without sitting on the stability edge.
- Second-order (position + velocity) state gives smoother outputs and native oscillation/resonance: the state can phase-lock to periodic input.
- Reported: average accuracy over six UEA long time-series classification sets 67.8% (IM) vs 64.3% Log-NCDE and 62.0% S6; PPG-DaLiA heart-rate regression (sequences ~50k) test MSE 6.4e-2 (IM) vs 10.65e-2 Mamba, 12.17e-2 LRU; best MAE on 720-step weather forecasting among compared SSMs and transformers.

## Compute at inference
Per step and per layer: O(m) multiply-adds for the 2m-dimensional state (four diagonal blocks) plus the dense $B u$ (O(mp)) and $C y$ (O(qm)) projections. Recurrent, constant memory, no backprop at test time. Tuned sizes in the paper: state 16–256, 2–6 layers; e.g. m=256, p=q=128 is ~70k MACs per layer per step, far below 1 ms on an M-series CPU at 10 Hz. Training uses an associative parallel scan (O(log N) depth).

## Relevance here
- Rich internal state: gives a bank of affective "resonators" with interpretable frequency (sqrt A) and phase; IMEX units are a lossless rhythm/arousal carrier, IM units are slowly damped. Suits rhythmic signals of the partner (speech rate, nodding, breathing, turn cycles).
- Reading the partner through its own body: a forced oscillator driven by the partner's prosody/motion entrains to it; phase difference between own and driven units is a direct synchrony readout.
- Caveat: in LinOSS damping and frequency are coupled (IM) or damping is zero (IMEX); D-LinOSS (boyer-2025-d-linoss-learned-damping.md) removes this. Uncoupled units cannot represent cross-channel interactions inside the recurrence (see CAMOS, rahman-2026-camos-coupled-oscillatory-ssm.md).
- Explicit discretization diverges; for irregular frame gaps (dropped frames) the IM scheme is the safe choice.
