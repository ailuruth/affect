# Rosseau, Müller, Nowé 2026: "Preserving Plasticity in Continual Learning via Dynamical Isometry"

Citation: Andries Rosseau, Robert Müller, Ann Nowé. "Preserving Plasticity in Continual Learning via Dynamical Isometry." arXiv:2606.09762, 8 Jun 2026 (ICML 2026 per arXiv journal-ref). Link: https://arxiv.org/abs/2606.09762
Read: arXiv v1 HTML, §2.3–4 (dynamical isometry, GroupSort networks, Gram-deviation penalty, dead-ReLU revival, AdamO), §5 (reinterpretation of NaP, ReDo, L2-Init, weight decay), §6 summary of results (figures; no numbers extracted).
Topic: 3 — Continual learning for one agent living with one person

## Idea in plain words
A network stays trainable when gradients pass through every layer without being squashed or blown up, i.e. when each layer's Jacobian has singular values near one ("dynamical isometry"). Under long non-stationary training, weight norms and condition numbers grow, the singular values spread out, and gradient transport collapses — one of the known faces of plasticity loss. The paper (1) shows that networks with orthogonal weight matrices and GroupSort/MaxMin activations are isometric almost everywhere yet still universal 1-Lipschitz approximators, and (2) for ordinary networks adds a cheap penalty pushing each weight matrix towards orthonormal rows/columns. That penalty also rotates dead ReLU units back into the active region, because it couples a dead unit's weight vector to the moving active ones. AdamO applies this penalty outside Adam's moment estimates, like AdamW does for weight decay. Prior fixes (ReDo, L2-Init, NaP, weight decay) are reinterpreted as partial isometry controls.

## Core equations
Gram-deviation penalty (Eqs. 16–17), layer $\ell$ with $W_\ell\in\mathbb R^{d_\ell\times d_{\ell-1}}$:
$$\mathcal R_{\text{iso}}(W_\ell)=\begin{cases}\|W_\ell^\top W_\ell-I\|_F^2,& d_\ell\ge d_{\ell-1}\\ \|W_\ell W_\ell^\top-I\|_F^2,& d_\ell<d_{\ell-1}\end{cases}\qquad \|W^\top W-I\|_F^2=\sum_i(\sigma_i(W)^2-1)^2$$
- $\sigma_i$: singular values; the penalty pushes all of them to 1 without any SVD.

Objective (Eq. 18): $\min_\theta \mathbb E_{(x,y)\sim P_t}[\ell(f_\theta(x),y)]+\lambda\sum_\ell\mathcal R_{\text{iso}}(W_\ell)$, with $P_t$ the current (drifting) data distribution and $\lambda\ge0$.

AdamO (Eqs. 19–20):
$$m_t=\beta_1m_{t-1}+(1-\beta_1)g_t,\quad v_t=\beta_2v_{t-1}+(1-\beta_2)g_t\odot g_t,\quad \theta_{t+1}=\theta_t-\eta\frac{\hat m_t}{\sqrt{\hat v_t}+\varepsilon}-\eta_{\text{iso}}\lambda\,r_t$$
- $g_t$: task gradient only; $r_t=\nabla_\theta\sum_\ell\mathcal R_{\text{iso}}(W_\ell)$: isometry gradient kept out of the adaptive moments; $\hat m,\hat v$: bias-corrected moments; $\eta_{\text{iso}}$: isometry step (default $=\eta$).

## What it can do that earlier methods could not
- Keeps raw trainability across long task sequences: Random-Label Memorization (CIFAR-10, 200 tasks), Permuted MNIST/CIFAR-10 (1,000 tasks), Label-Shuffled CIFAR-100 — "consistently outperform competing approaches" (NaP, ReDo, L2-Init, weight decay; curves in Fig. 1, narrower margins on label shuffling).
- Continual RL: PPO on continual MinAtar (4 games × 20 cycles, channels permuted at each switch, 1.2 B steps) and continual Octax (8 games × 3 cycles): AdamO (with ReLU or GroupSort) preserves plasticity where baseline PPO loses it.
- Mechanism for reviving dead ReLUs without resets (unlike ReDo/CBP, which discard what the reset units encoded).
- Read: no numerical table extracted; claims above are the paper's text summaries of its figures.

## Compute at inference
- Training only: the Gram product $W^\top W$ costs $O(d_\ell d_{\ell-1}^2)$ per layer per step (comparable to one forward pass at batch size ≈ $d_{\ell-1}$) plus one Gram matrix in memory. Can be applied every k steps to amortise. No change to the forward pass; no extra persistent state beyond Adam's.

## Relevance here
- Learning by living: an always-on, reset-free regulariser that keeps a small online network trainable for months; at batch size 1 the Gram cost dominates the per-step gradient, so apply it every N steps.
- Orthogonal/isometric recurrent or feed-forward maps also preserve signal norms, which fits the project's interest in well-conditioned internal-state dynamics (no vanishing/exploding internal signals).
- Caveat: tested with mini-batch training and explicit task switches; the penalty fights any genuinely useful anisotropy (e.g. a low-rank structure the data really has).
- Related, not noted separately: SingularClip (Kastner, De La Vega, Farahmand, arXiv:2608.18319) periodically clips all singular values of every weight matrix — the hard, SVD-based version of the same idea (abstract read only).
