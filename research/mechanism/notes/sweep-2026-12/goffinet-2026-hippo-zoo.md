# Goffinet, Hanks & Carlson 2026: "HiPPO Zoo: Explicit Memory Mechanisms for Interpretable State Space Models"
Citation: Jack Goffinet, Casey Hanks, David E. Carlson. "HiPPO Zoo: Explicit Memory Mechanisms for Interpretable State Space Models." ICML 2026; arXiv:2602.21340 (v2), Feb 2026. Link: https://arxiv.org/abs/2602.21340
Read: arXiv v2 HTML, §2 (HiPPO background), §3.1–3.6 (all five extensions, experiments), §4 (trade-offs).
Topic: 7, operations from mathematics (orthogonal-polynomial projections) turned into layers; HiPPO-like optimal projections

## Idea in plain words
HiPPO keeps an online summary of the recent past as coefficients of orthogonal polynomials (Legendre), updated by a fixed linear ODE; the coefficients can be decoded back into the past signal at any lag. Modern SSMs (Mamba) dropped this explicit meaning in exchange for learned gates. The "zoo" adds five explicit, interpretable extensions that recover modern capabilities while keeping the polynomial meaning: (1) Volterra readouts for nonlinear interactions between lags, (2) Salience HiPPO, where a scalar salience signal speeds up "memory time" for important inputs, (3) an associative key–value memory stored as polynomial functions over a continuous address, (4) Multiscale HiPPO, one state that can be queried at any horizon over orders of magnitude, (5) Forecasting HiPPO, which learns a linear map from past coefficients to future coefficients and exposes which parts of the past matter for prediction.

## Core equations
Base HiPPO: $f(t-\tau)\approx\sum_{n=0}^{N-1}s_n(t)P_n(\tau)$ with
$$ \dot{\mathbf s}(t) = A\,\mathbf s(t) + \mathbf b f(t) $$
- $\mathbf s\in\mathbb{R}^N$ polynomial coefficients; $P_n$ orthogonal polynomials for a history measure $\omega(\tau)$; $(A,\mathbf b)$ fixed by the basis (Leg-T, Leg-S).

Volterra readout (order $K$, here 2):
$$ y(t)=\beta^{(0)} + \mathbf s^\top\beta^{(1)} + \mathbf s^\top\beta^{(2)}\mathbf s $$
- $\beta^{(k)}$ coefficient tensors = Volterra kernels expressed in the polynomial basis (directly plottable as lag–lag interaction maps).

Salience HiPPO:
$$ \dot{\mathbf s}(t) = g(t)\,[A\mathbf s(t)+\mathbf b f(t)],\qquad t_1=\varphi(t)=\int_0^t g(s)ds $$
- $g(t)>0$ scalar salience (input-dependent). Equivalent to ordinary HiPPO in warped time $t_1$; the induced real-time history measure is $\omega_{0,T}(s)=\omega_1(\varphi(T)-\varphi(s))\,g(s)$: salient moments get more resolution and are pushed back in memory more slowly in "event time".

Multiscale HiPPO: inverse timescale $u=\log g\in[\log\epsilon,0]$, state as a polynomial in $u$:
$$ \mathbf s(u)\approx S\,\boldsymbol\psi(u),\quad \dot S = A S G + B f(t) $$
- $S\in\mathbb{R}^{N\times M}$; $\psi_m$ orthonormal polynomials in $u$; $G$ = matrix of multiplication by $e^u$ in that basis. Query horizon $H$ by $u=-\log H$.

Associative memory: per channel a function $m_j(x)=\sum_n w_{jn}P_n(x)$ on address $x\in[0,1]$; write = minimum-norm coefficient change so $m_j(x_{\text{key}})=y_t[j]$ (adds a reproducing-kernel bump at $x_{\text{key}}$); read $r_t[j]=m_j(x_{\text{query}})$.

Forecasting HiPPO: three HiPPO systems; a linear map $T$ (reduced-rank) predicts future-window coefficients from past coefficients, $\hat{\mathbf s}_{\text{future}}=T\mathbf s_3(t)$; the induced metric $Q=T^\top W T$ shows which history features are predictive.

## What it can do that earlier methods could not
- Adaptive memory allocation (salience) and associative recall with explicit, decodable state, which Mamba achieves only implicitly; multiscale queries from one state rather than a bank of fixed-timescale HiPPOs.
- Associative Memory HiPPO: 100% on a synthetic key–value recall task where parameter-matched S4D, LSTM and Transformer stayed near chance (~33%).
- Honest limits: on WikiText-2 character LM, vanilla HiPPO+MLP 6.80 ppl vs Mamba 5.54; Salience 7.52; associative variant 20.41. Interpretability over raw performance.

## Compute at inference
Base and Salience: O(N^2) per step for dense Leg-S/Leg-T $A$ (N = 16 coefficients in the multiscale experiment), or O(N) with structured/diagonalized forms; Multiscale: O(NM^2) per update (paper's note) versus O(NM) for tridiagonal coupling; Volterra order-k readout O(N^k). All recurrent, constant memory, streaming updates, no test-time backprop (they also train online with truncated BPTT).

## Relevance here
- Rich internal state with meaning: a memory of the last seconds/minutes of the partner's face/voice features that can be decoded back ("what did the face do 3 s ago") and inspected, rather than an opaque vector.
- Salience HiPPO is a ready-made operation for affect-weighted memory: let appraised intensity or surprise drive g(t), so emotional moments get more memory resolution and stay accessible longer; the time-warp interpretation makes this analyzable.
- Multiscale HiPPO answers "summarize the last 5 s / 5 min / 5 h" from one state; Forecasting HiPPO gives a linear, inspectable predictor of the partner's next seconds (useful for simulating the partner).
- Caveat: dense N×N updates and polynomial readouts degrade for very long horizons with fixed N; associative variant performed poorly on language.
