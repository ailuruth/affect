# Shaj et al. 2026: "Kalman Linear Attention: Parallel Bayesian Filtering For Efficient Language Modelling and State Tracking"
Citation: Vaisakh Shaj, Cameron Barker, Aidan Scannell, Andras Szecsenyi, Elliot J. Crowley, Amos Storkey. "Kalman Linear Attention: Parallel Bayesian Filtering For Efficient Language Modelling and State Tracking." ICML 2026. arXiv:2602.10743v2 (11 Feb 2026, rev. 10 Jun 2026). Link: https://arxiv.org/abs/2602.10743
Read: arXiv v2 HTML: abstract, §4.1–4.5 (Eqs. 7–19, Theorems 1–2, Table 3), §5.4 ($A_5$ state tracking), §5.5 intro. Appendices not read.
Topic: 1 — new sequence and memory primitives beyond softmax attention

## Idea in plain words
KLA treats each channel of a sequence layer's hidden state as a latent variable with a belief (mean and precision) that drifts under an Ornstein–Uhlenbeck prior and is updated by noisy token evidence — a diagonal Kalman filter. The usual objection is that a Kalman filter is sequential and cannot be trained in parallel. The paper shows that in information form (precision λ and precision-weighted mean η), the precision update is a Möbius (fractional-linear) map, and Möbius maps compose by 2×2 matrix products, so the whole precision sequence is a parallel prefix scan; given the precisions, the mean is an affine scan. The result is a layer whose forget gate is not free but determined by accumulated confidence, and whose per-step map is nonlinear in the state (through the precision), which lets one or two layers solve the $A_5$ permutation-composition task that linear SSMs cannot.

## Core equations
OU prior, exactly discretised, and token likelihood (Eqs. 7–9):
$$z_t\mid z_{t-1}\sim\mathcal N(\bar a\odot z_{t-1},\,\bar p),\quad \bar a=e^{-a\Delta t},\ \ \bar p=\tfrac{p^2}{2a}\odot(1-e^{-2a\Delta t});\qquad v_t\mid z_t\sim\mathcal N\big(k_t\odot z_t,\,(\Lambda^v_t)^{-1}\big)$$
$z_t$ latent per channel; $a,p$ learned time-invariant decay and diffusion; $v_t$ token value (evidence), $k_t$ observation operator, $\Lambda^v_t$ token-dependent evidence precision. Output $y_t=q_t\odot\mu_t$ (posterior mean read by the query).

Precision as Möbius map (Theorem 1, Eqs. 16–18):
$$\lambda_t=\frac{(1+\bar p\,\phi_t)\lambda_{t-1}+\bar a^2\phi_t}{\bar p\,\lambda_{t-1}+\bar a^2}=\underbrace{\rho_t\odot\lambda_{t-1}}_{\text{confidence history}}+\underbrace{\phi_t}_{\text{confidence in token}},\quad \phi_t=k_t^2\odot\Lambda^v_t,\ \ \rho_t=\frac{1}{\bar a^2+\bar p\,\lambda_{t-1}}$$
Information mean as affine map (Theorem 2, Eq. 19):
$$\eta_t=\underbrace{\rho_t\odot\bar a}_{f_t\ \text{forget gate}}\odot\eta_{t-1}+k_t\odot\Lambda^v_t\odot v_t,\qquad \mu_t=\eta_t/\lambda_t$$
Equivalent online objective (Table 3): $\Lambda^{prior}_t\|S-\bar AS_{t-1}\|_F^2+\Lambda^v_t\|S^\top k_t-v_t\|^2$ — precision-weighted least squares. Setting $\bar p=0$ makes $\rho_t$ constant and collapses KLA to a fixed-forgetting linear recurrence.

## What it can do that earlier methods could not
- A history-dependent forget gate: as precision accumulates, new evidence is admitted less (selectivity from uncertainty rather than from a token-predicted gate as in Mamba).
- Explicit per-channel uncertainty carried with the state, trainable with a log-marginal-likelihood loss.
- Solves the $A_5$ word problem (NC¹-complete) with constant depth of 1–2 layers, while linear SSM/attention baselines need depth growing with sequence length (Fig. 1a); expressivity comes from the Möbius nonlinearity, not from negative eigenvalues.
- Trained stacked to 180M parameters / 10.9B tokens with stable training; matches or improves on modern SSMs/GLAs on MAD synthetic tasks and zero-shot commonsense (exact numbers not transcribed).
- Weaknesses seen elsewhere: in hejabi-2026-voltic.md's MQAR tests KLA was markedly worse than delta-rule memories (standard MQAR 84.9% vs ≈100%), because its state is per-channel diagonal, not a key–value matrix with a delta correction.

## Compute at inference
Recurrent form per channel: a handful of scalar operations for $\lambda_t$ (one division) and $\eta_t$; state = mean + precision per channel (×N with state expansion), so 2× a diagonal SSM state. $O(D N)$ per token. Training via two parallel scans with $O(T)$ work, $O(\log T)$ depth. No backprop at test time.

## Relevance here
- Rich internal state: each internal variable (e.g. a core-affect dimension or a partner-trait estimate) can carry its own precision, updated in closed form; "confidence" becomes part of the state at no real cost. The OU prior is the natural continuous-time drift for an affective variable sampled at 10 Hz with irregular evidence ($\Delta t$ can be the true elapsed time).
- The confidence-history term $\rho_t\lambda_{t-1}$ gives habituation-like behaviour: the more certain, the less each new cue moves the state — a cheap mechanism for mood inertia (cf. kuppens-2010-emotional-inertia.md).
- Expressivity result is useful: a filter with state-dependent gain is already beyond TC⁰-style linear recurrences.
- Caveat: process noise is time-invariant (cannot detect a sudden change in volatility) — Voltic fixes this for key–value memories; for scalar affect variables one could make $\bar p$ input-dependent at 10 Hz without needing the scan.
