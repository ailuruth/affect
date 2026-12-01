# Farsang, Hasani, Rus & Grosu 2026: "Riccati State Space Models: Non-iterative Parallelization for Nonlinear Sequence Modeling"
Citation: Mónika Farsang, Ramin Hasani, Daniela Rus, Radu Grosu. "Riccati State Space Models: Non-iterative Parallelization for Nonlinear Sequence Modeling." arXiv:2609.35441, Sep 2026. Link: https://arxiv.org/abs/2609.35441
Read: arXiv v1 HTML, §3 (Riccati dynamics, projective lift, Möbius scan, stability), §4.3–4.5 (runtime, ablations, limitations), App. A.1 (stable parameterization proofs).
Topic: 7, operations from mathematics (Riccati ODE / projective geometry) turned into layers

## Idea in plain words
Most SSMs are linear in the state so they can be computed with a parallel scan; nonlinear RNNs lose that. This paper picks the one nonlinear scalar ODE family that still composes exactly: the Riccati equation (state derivative is a quadratic polynomial in the state). Writing the state as a ratio x = p/q turns it into a 2×2 linear system, whose exact one-step solution is a Möbius (fractional-linear) map. Möbius maps compose by 2×2 matrix products, so a whole nonlinear trajectory is one associative scan. A parameterization keeps every state inside a fixed interval [−B, B] and makes the dynamics contractive there, so the fraction never hits a pole. It is a "liquid" (state-dependent time constant) unit like LTC/CfC, but exactly integrable and scannable.

## Core equations
Per state dimension $i$ (diagonal):
$$ \dot x_i = \varepsilon_i(u)\big[\alpha_i(u) + \beta_i(u)\,x_i + \gamma_i(u)\,x_i^2\big],\qquad \frac{\partial \dot x_i}{\partial x_i} = \varepsilon_i(\beta_i + 2\gamma_i x_i) $$
- $x_i$ hidden state; $u$ input; $\alpha$ input drive, $\beta$ linear leak, $\gamma$ quadratic curvature, $\varepsilon\in(0,1)$ speed; all four produced by small input-dependent heads. The local decay rate depends on the state through $\gamma$.

Projective lift and exact zero-order-hold step (index $i$ dropped):
$$ x=\frac{p}{q},\quad \frac{d}{dt}\begin{pmatrix}p\\q\end{pmatrix} = L\begin{pmatrix}p\\q\end{pmatrix},\; L=\varepsilon\begin{pmatrix}\beta/2 & \alpha\\ -\gamma & -\beta/2\end{pmatrix},\quad M_t = \cosh(\omega_t\Delta t)I + \frac{\sinh(\omega_t\Delta t)}{\omega_t}L_t,\; \omega_t=\sqrt{\varepsilon_t^2(\beta_t^2/4-\alpha_t\gamma_t)} $$
$$ x_t = \frac{a_t x_{t-1} + b_t}{c_t x_{t-1} + d_t},\qquad M_t=\begin{pmatrix}a_t&b_t\\c_t&d_t\end{pmatrix};\qquad P_t = M_t\cdots M_1,\; x_t = \frac{P^{(11)}_t x_0 + P^{(12)}_t}{P^{(21)}_t x_0 + P^{(22)}_t} $$
Stable parameterization (raw head outputs $\hat\cdot$, fixed bound $B$, margin $s_{\min}$):
$$ \varepsilon=\sigma(\hat\varepsilon),\; s=s_{\min}+\mathrm{softplus}(\hat\beta),\; \gamma=\hat\gamma,\; \alpha=(sB+|\gamma|B^2)\tanh(\hat\alpha),\; \beta=-(s+2|\gamma|B) $$
This gives $\dot x\le 0$ at $x=B$ and $\ge0$ at $x=-B$ (interval $[-B,B]$ forward-invariant, no pole) and Jacobian $\le -\varepsilon s$ inside it (contraction with margin $s$).

## What it can do that earlier methods could not
- Exact parallel evaluation of a state-dependent nonlinear recurrence in one scan, where DEER/ELK/quasi-DEER (used by LrcSSM) need K Newton-style sweeps that may stall; within-step integration is exact (closed-form matrix exponential), not Euler.
- Guaranteed boundedness and contraction by construction (an explicit invariant box), unlike LTC/CfC where boundedness is argued but not built in.
- Reported: 22–33% lower end-to-end runtime than LrcSSM with matched 6-layer, state-64 architectures (A100); competitive accuracy on UEA/PPG/forecasting (PPG test MSE 7.15e-2; removing input-dependent speed gives 8.45e-2).

## Compute at inference
Step-by-step recurrence: per dimension evaluate 4 coefficients (small head), cosh/sinh, and one fractional-linear update (~20 flops). With D=64 state dims this is ~1–2k flops plus the coefficient heads (O(D·d_in) MACs). Constant memory, no test-time backprop. Equally cheap as a linear diagonal SSM up to a constant.

## Relevance here
- Rich internal state with guarantees: a bounded affect variable whose responsiveness depends on its own level (quadratic term), e.g. saturation, tipping or "already upset, reacts faster" effects, while staying provably inside [−B, B] and contractive (forgets bad states).
- The Riccati form is also the natural form for logistic growth and for Bayesian precision/variance updates (Kalman-Riccati), so a unit can carry an uncertainty/confidence trace with exact integration at irregular frame rates (Δt enters exactly).
- Caveat: contraction means a unit cannot hold a persistent bistable memory (one attractor per input); bistability/limit cycles need other units (see EDEN, RNCRN notes). Coefficients depend on input only, not on other state dims.
