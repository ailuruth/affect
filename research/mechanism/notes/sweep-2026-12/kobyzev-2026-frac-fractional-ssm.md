# Kobyzev et al. 2026: "Fractional State Space Transition for Long Sequence Modeling"
Citation: Ivan Kobyzev, Abbas Ghaddar, Ali Nasiri-Sarvi, Lifeng Shang, Yufei Cui. "Fractional State Space Transition for Long Sequence Modeling" (Frac). NeurIPS 2026 (oral); arXiv:2609.36314, Sep 2026. Link: https://arxiv.org/abs/2609.36314
Read: arXiv v1 HTML, §2 (Caputo FDE, Mittag-Leffler kernels, diffusive representation, Thms. 1–2), §3 (Prop. 3, Frac state transition, layer), §4.1–4.2 (synthetic, 1.3B LM), App. F (implementation, latency table).
Topic: 7, operations from mathematics (fractional calculus) turned into layers

## Idea in plain words
Ordinary SSM units forget exponentially, with one time constant each. A fractional-order derivative instead gives power-law forgetting: recent events dominate, but old events keep a long algebraic tail. The fractional ODE itself needs the whole history, so the paper uses the fact that its memory kernel is a positive mixture of exponentials over a continuum of timescales and approximates it with M=16 exponential "modes" on a log-spaced grid of timescales. Each mode is an ordinary leaky integrator, so the layer stays a diagonal affine recurrence (scan in training, O(1) state in decoding). Token-dependent controls set the fractional order α (how heavy the tail is), the rate λ, the step Δ, and softmax read/write weights over the modes.

## Core equations
Fractional relaxation (Caputo derivative, $0<\alpha<1$):
$$ {}^C D_t^\alpha h(t) = -\lambda h(t) + u(t),\qquad {}^C D_t^\alpha f(t)=\frac{1}{\Gamma(1-\alpha)}\int_0^t \frac{f'(\tau)}{(t-\tau)^\alpha}d\tau $$
Solution: $h(t)=E_\alpha(-\lambda t^\alpha)h(0)+\int_0^t g_{\alpha,\lambda}(t-\xi)u(\xi)d\xi$ with Mittag-Leffler kernels; tails $E_\alpha(-\lambda t^\alpha)\sim t^{-\alpha}/(\lambda\Gamma(1-\alpha))$ (power law, not exponential).
- $h$ state, $u$ input, $\lambda$ rate, $E_\alpha$, $E_{\alpha,\alpha}$ Mittag-Leffler functions.

Finite mode bank (Thm. 2, Prop. 3): geometric timescales $\tau_m=\tau_0 q^{m-1}$, $m=1..M$,
$$ \dot s_m = -\frac{1}{\tau_m}s_m + \frac{1}{\lambda\tau_m}u,\qquad \tilde h = \sum_m c_m(\alpha,\lambda)\,s_m,\qquad c_m \approx \frac{(\log q)\sin(\pi\alpha)}{\pi\lambda}\tau_m^{-\alpha} $$
approximates $h$ uniformly on $[0,T]$.

Selective discrete transition (per head and feature):
$$ \tilde\rho_{t,m} = \exp\!\big(-\Delta_t\lambda_t^{1/\alpha_t}/\tau_m\big),\quad \tilde\beta_{t,m}=\frac{1-\tilde\rho_{t,m}}{\lambda_t},\quad s_{t,m}=\tilde\rho_{t,m}s_{t-1,m}+\tilde\beta_{t,m}b_{t,m}u_t,\quad h_t=\sum_m c_{t,m}s_{t,m} $$
$$ c_{t,m}=\mathrm{softmax}_m\big(-\alpha_t\log\tau_m + g_{\text{read}}(u_t)_m\big),\quad b_{t,m}\text{ same form with } g_{\text{write}} $$
- $\Delta_t$ = softplus(linear), $\alpha_t$ = sigmoid(linear) ∈ (0,1), $\lambda_t$ = softplus(linear); $g$ learned linear maps; the $-\alpha\log\tau_m$ prior comes from the theory's readout asymptotics.

## What it can do that earlier methods could not
- Replaces the exponential memory law of Mamba-2/GDN/Mamba-3 with a tunable power law per token, while keeping a diagonal affine scan. The fractional order is input-dependent, so salient tokens can be written into slow modes with heavy tails.
- Heavy-tail synthetic task (trained on length 512, tested to 128K): smallest degradation among Mamba-2, GDN, Mamba-3 and attention (attention near chance from 8K). MADLab average 75.4 vs 74.8 Mamba-3. At 1.3B params / 100B tokens: improved long-context (NIAH, LongBench) over SSM baselines while within 0.2% of Transformer on LM-Harness.
- Related, earlier and smaller: VORT (arXiv:2605.08966) gives each token its own learnable Grünwald–Letnikov order with an S = O(log(T/ε)) sum-of-exponentials bank and proves exponential mixtures with a fixed minimum decay rate cannot match α>1/2 power laws on long horizons (synthetic experiments only; abstract and §2–3 read).

## Compute at inference
Per step per channel: M=16 multiply-adds for the modes plus the read/write softmax over 16 modes; the state is M× a Mamba-style scalar state (16 numbers per channel per head). Recurrent, constant memory, no test-time backprop. Paper's decode throughput is in the same range as Mamba-2/GDN (Triton kernels). For a 10 Hz affect state of, say, 64 channels: 1k state numbers, a few thousand flops per step.

## Relevance here
- Rich internal state with multi-timescale memory: the project needs the effect of an emotional event to persist over minutes to weeks with a long tail (emotional inertia, grudges, attachment). A fractional unit gives this with one parameter (α) instead of hand-tuned banks of time constants; at 10 Hz, a 16-mode geometric bank from 1 s to ~1 week covers the whole range (q ≈ 2.4; my arithmetic, not the paper's).
- Salience-dependent retention: making α (or the write weights) depend on appraised intensity gives "intense moments decay as a power law, trivial ones exponentially", an explicit and inspectable mechanism.
- Caveat: the power-law tail only holds up to the largest τ_M; past events cannot be selectively erased (linear accumulation), and tested mostly on language.
