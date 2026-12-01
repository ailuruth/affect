# Ramesh, Lewandowski, Schmidhuber 2026: "Learning to Forget: Continual Learning with Adaptive Weight Decay"

Citation: Aditya A. Ramesh, Alex Lewandowski, Jürgen Schmidhuber. "Learning to Forget: Continual Learning with Adaptive Weight Decay." arXiv:2604.27063, 29 Apr 2026. Code: github.com/Aditya-Ramesh-10/Fade. Link: https://arxiv.org/abs/2604.27063
Read: arXiv v1 HTML, §2 (derivation, Algorithm 1), §3.1 and §3.3 (linear tracking, streaming label-permuted EMNIST), §5 conclusion. App. A derivations not read in detail.
Topic: 3 — Continual learning for one agent living with one person

## Idea in plain words
Weight decay can be read as a forgetting mechanism: with decay rate λ a weight is an exponentially weighted sum of past updates with a memory horizon of about 1/λ. A single global λ forgets everything at the same speed, although some weights encode stable facts and others track things that change fast. FADE gives every weight its own decay rate and learns it online by meta-gradient descent on the next prediction error, in the style of Sutton's IDBD (which does the same for step sizes). A per-weight trace tracks how the weight depends on its own decay parameter. The result: weights tied to irrelevant or fast-changing inputs learn to forget quickly (λ ≈ 0.9 in a toy task), weights tied to stable relevant inputs learn long memories (λ ≈ 0.02). Applied to the last layer of a network, it beats weight clipping, the previous best method, on a streaming label-permutation benchmark.

## Core equations
Weight update with per-parameter decay (Eq. 1 / 4):
$$w^i_{t+1}=(1-\lambda^i_{t+1})\,w^i_t+\alpha\,\delta_t\,x^i_t,\qquad \lambda^i=\exp(\gamma^i)$$
- $w^i$: weight $i$ of a linear predictor $y_t=\langle\mathbf w_t,\mathbf x_t\rangle$; $\delta_t=y^*_t-y_t$: prediction error; $\alpha$: step size; $\lambda^i$: decay rate of weight $i$ (memory horizon $\sim1/\lambda^i$); $\gamma^i$: its log, the meta-parameter.

Meta-update and sensitivity trace (Eqs. 2–3):
$$\gamma^i_{t+1}=\gamma^i_t+\theta_\lambda\,\delta_t\,x^i_t\,g^i_t,\qquad g^i_{t+1}=g^i_t\,\big[1-\lambda^i_{t+1}-\alpha (x^i_t)^2\big]^+-\lambda^i_{t+1}\,w^i_t$$
- $g^i\approx\partial w^i/\partial\gamma^i$: forward-mode sensitivity of the weight to its own decay parameter (assumes $\gamma^i$ affects only $w^i$, as in IDBD); $\theta_\lambda$: meta step size; $[\cdot]^+=\max(\cdot,0)$ for stability.
- Reading: if the current error correlates with the direction in which more decay would have moved the weight ($\delta x g>0$), increase that weight's decay.
- Can be combined with IDBD (per-weight step sizes) and with Adam; for neural nets it is applied to the final (linear) layer only; App. A.3 gives the cross-entropy version.

## What it can do that earlier methods could not
- Learns where to forget, per weight, online, with no task boundaries: in the linear tracking task (20 inputs, 5 relevant ±1 weights, one flips sign every 20 steps) irrelevant weights go to λ≈0.9 and relevant ones to λ≈0.02. Lifetime MSE (noiseless, 200 k steps): SGD+fixed WD 2.726, FADE 1.653, IDBD 1.486, IDBD+WD 1.301, FADE+IDBD 1.246 (best).
- Streaming label-permuted EMNIST (one image per step, labels re-permuted every 2,500 steps, 5 M steps = 2,000 tasks, MLP 300-150): average online accuracy SGD 0.258, Adam 0.119, SGD + weight clipping (previous best, Elsayed et al. 2024) 0.612, FADE+SGD 0.807, FADE+Adam 0.750.
- Robust to the initial decay rate (starting at λ≈1e-5 still recovers to >0.7 accuracy).
- Finding of independent value: a fixed nonzero decay on the final layer only is a strong, overlooked baseline.
- Limitation stated by the authors: a naive extension to all layers helps but plateaus below head-only FADE.

## Compute at inference
- Two extra scalars per adapted parameter ($\gamma^i$, $g^i$) and O(d) extra work per step; no backprop beyond the normal update. Constant memory; fully online.

## Relevance here
- Learning by living: a person's stable traits and their momentary state change on different time scales. FADE lets each readout weight discover its own forgetting horizon from the stream, so "who she is" weights keep long memories while "what she is doing now" weights forget fast — without any task labels.
- Gives a measurable, interpretable quantity per weight (memory horizon $1/\lambda^i$) that could itself be part of the agent's internal state, or be modulated by affect (e.g. surprise raising decay).
- Pairs naturally with IDBD-style step-size adaptation and with the streaming RL recipe (Stream-X / intentional updates) for the heads that predict the partner.
- Caveat: derived for linear predictors; only the last layer is handled well. Benchmarks are synthetic (tracking, permuted labels).
