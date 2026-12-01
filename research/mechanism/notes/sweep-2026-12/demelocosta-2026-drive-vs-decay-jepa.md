# De Melo Costa et al. 2026: "Drive vs. Decay: On the Training Dynamics of Joint-Embedding Predictive Architectures"
Citation: José Lucas De Melo Costa, Seong Woo Ahn, Fabrice Popineau, Arpad Rimmel, Bich-Liên Doan. "Drive vs. Decay: On the Training Dynamics of Joint-Embedding Predictive Architectures." arXiv:2610.02344v1 (5 Oct 2026). Link: https://arxiv.org/abs/2610.02344
Read: arXiv v1 HTML, §3 (Lemma 3.1, Jacobian Eq. 3, Assumption 3.2, Eqs. 4–8, Corollary 3.3, Lemma 3.4), §5 (three mechanisms, Eqs. 9–10), §6 (ResidualPred, Table 4). Appendices not read.
Topic: 4 — world models and latent prediction (theory of collapse prevention)

## Idea in plain words
The paper linearises the joint training of a JEPA (context encoder, predictor, EMA target encoder) around the collapsed solution (all weights zero) and asks which directions grow away from it. Along each data/predictor mode there is a "drive" (how much the target view's correlation with the context view pulls the encoder to grow) and a "decay" (how much the predictor's own squared magnitude times the context-view energy shrinks it). If drive/decay = μ > 1 for a mode, that mode escapes collapse and grows; if μ < 1 it dies. The number of modes with μ > 1 bounds the rank of the representation that can emerge. Known heuristics fall out as knobs on μ: a large predictor initialisation lowers μ (as 1/scale), masking changes the drive/decay ratio, and the EMA rate only changes timescales, not whether a mode escapes. Their fix, ResidualPred, makes the predictor start as the identity.

## Core equations
Linear JEPA loss (Eq. 1) and coupled flow (Lemma 3.1, Eq. 2):
$$\mathcal{L}=\tfrac12\mathbb{E}\big\|W_pWx_1-\mathrm{sg}(M_2W_ax)\big\|^2,\qquad \dot W=-W_p^\top W_pW\Sigma_{11}+W_p^\top\bar M_2W_a\Sigma_{X1},\quad \dot W_a=\beta(W-W_a)$$
$x$ input; $x_1=m_1\odot x$ masked context; $W$ context encoder; $W_a$ EMA target encoder; $W_p$ predictor; $M_2$ target feature mask ($\bar M_2$ its mean); $\Sigma_{11}=\mathbb{E}[x_1x_1^\top]$, $\Sigma_{X1}=\mathbb{E}[xx_1^\top]$; $\beta$ EMA speed.

Per-mode drive, decay, stability ratio (Eqs. 4–7) and characteristic equation:
$$\gamma_i\in\mathrm{Spec}(\Sigma_{X1}^\top\otimes W_p^\top\bar M_2),\quad \sigma_i\in\mathrm{Spec}(\Sigma_{11}\otimes W_p^\top W_p),\quad \mu_i=\frac{\gamma_i}{\sigma_i},\quad \lambda^2+(\beta+\sigma_i)\lambda+\beta\sigma_i(1-\mu_i)=0$$
$\mu_i>1$ gives a positive real root (escape/learning), $\mu_i\ll1$ a stable collapsed fixed point. Under approximate spectral decoupling:
$$\mu_{k\ell}=\Big(\frac{c_k}{a_k}\Big)\Big(\frac{q_\ell}{p_\ell}\Big)$$
$a_k,c_k$ eigenvalues of $\Sigma_{11},\Sigma_{X1}$ (cross-view retention); $p_\ell,q_\ell$ eigenvalues of $W_p^\top W_p$, $W_p^\top\bar M_2$ (predictor alignment).

Rank budget (Cor. 3.3): $\mathrm{rank}(W_+(t))\le\min(|\pi_\ell\mathcal{U}|,|\pi_k\mathcal{U}|,d,N)$ with $\mathcal{U}=\{(k,\ell):\mu_{k\ell}>1\}$.
Predictor scale (Eq. 9): $W_p\leftarrow\alpha W_p\Rightarrow\mu(\alpha)\propto\alpha/\alpha^2=1/\alpha$.
ResidualPred: $W_p=I+\Delta W_p$, $\Delta W_p\approx0$ at init; in a transformer predictor, attention logits get a diagonal bias $\mathrm{Softmax}(QK^\top/\sqrt d+\beta_{\rm init}I)$, $\beta_{\rm init}\approx10$.

## What it can do that earlier methods could not
- Unifies predictor scaling, masking ratio and EMA (previously separate heuristics, analysed with a proportional-target assumption by Tian et al. 2021) as distinct doses on one quantity μ, and predicts a phase boundary μ = 1 confirmed across 800+ Tabular-JEPA configurations.
- Shows EMA cannot decide escape for a real drive spectrum; it only slows collapse (μ ≪ 1) or throttles growth (μ ≫ 1).
- ResidualPred improves I-JEPA linear probes: CIFAR-10 64.55 → 68.61, CIFAR-100 36.83 → 40.85, STL-10 71.25 → 75.31, ImageNet-100 37.09 → 42.73; every ResidualPred seed above every standard seed in an ImageNet-1k pilot.

## Compute at inference
Analysis paper; ResidualPred adds a constant diagonal logit bias, zero cost. μ can be estimated at initialisation from data covariances and predictor spectra ($O(d^3)$ once).

## Relevance here
- For a temporal predictor of the partner (next face/voice embedding from the current one), "predictor = identity + residual" is exactly "persistence + learned change", the baseline that dyadic emotion forecasting struggles to beat. This paper says that initialisation is also the one that keeps the encoder out of collapse at the start of online training: cross-moment correlation (drive) then directly feeds representation growth.
- Learning by living: gives a cheap online health check, the effective rank of embeddings, and a theory of which knob (predictor scale, how much of the future is hidden, EMA rate) moves it; useful if the agent's encoder is trained continually and must be monitored without labels.
- Caveat: linear analysis near collapse only, EMA-teacher JEPA (not SIGReg); post-escape dynamics are empirical.
