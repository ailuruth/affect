# Arnez & Gomez-Villa 2026: "The SIGReg Objective as Variational Free Energy: A Theoretical Active-Inference Account of JEPA World Models"
Citation: Fabio Arnez, Alexandra Gomez-Villa. "The SIGReg Objective as Variational Free Energy: A Theoretical Active-Inference Account of JEPA World Models." arXiv:2607.13612v1 (15 Jul 2026). Link: https://arxiv.org/abs/2607.13612
Read: arXiv v1 HTML, §3 (Facts 1–3, Gaussian bridge Eq. 4), §4.2 (Def. 3, Thm. 1), §4.4 (Props. 5–6, Eq. 8). §4.1 hierarchy read only at the level of the abstract and headings; §4.3, §4.5, §4.6 and appendices not read. Theoretical paper, no experiments.
Topic: 4 — world models and latent prediction (theory of anti-collapse objectives)

## Idea in plain words
Active inference says an agent minimises variational free energy: a complexity term (how far its belief about the current state is from what its transition model predicted) minus an accuracy or informativeness term. This paper shows that a JEPA world model's loss, next-embedding squared error plus an anti-collapse regulariser, can be read as such a free energy, but only for some regularisers. With a small fixed noise added to a deterministic encoder, informativeness equals the entropy of the embeddings; the prediction error equals the Gaussian KL complexity term. VICReg and LogDet over-estimate entropy (upper bounds), so the free-energy bound on surprise can fail; SIGReg, by forcing the embeddings to be exactly the maximum-entropy Gaussian, makes the informativeness a known constant and the correspondence exact. Reading planning as expected free energy, a JEPA's goal cost and ensemble-uncertainty bonus are two of its terms, and one term is missing in every JEPA planner: a bonus for visiting a broad set of future states (state-epistemic value).

## Core equations
Free energy (Fact 1) and MI form:
$$F=D_{\rm KL}\big[q_\phi(s_t\mid x_t)\,\|\,p_\xi(s_t\mid s_{t-1},a_{t-1})\big]-\mathbb{E}_q[\log p(x_t\mid s_t)],\qquad F^+=D_{\rm KL}[q_\phi\|p_\xi]-I(S_t;X_t)$$

Constant-noise encoder (Fact 2): $Z=f_\phi(X)+\epsilon$, $\epsilon\sim\mathcal{N}(0,\sigma^2_{\rm noise}I)$ gives $I(Z;X)=h(Z)-C_\epsilon$.

Entropy sandwich (Eq. 3):
$$\hat H_{\rm PD}(Z)\le h(Z)\le\tfrac12\ln|\Sigma|+C\le\tfrac12\textstyle\sum_k\ln\sigma_k^2+C$$
PairDist lower bound; LogDet tight upper bound; VICReg loose upper bound; $\Sigma=\mathrm{Cov}(Z)$.

Gaussian bridge (Eq. 4): for $q=\mathcal{N}(\mu_q,\varepsilon I)$, $p=\mathcal{N}(\mu_p,\sigma^2I)$
$$D_{\rm KL}[q\|p]=\frac{1}{2\sigma^2}\|\mu_q-\mu_p\|^2+\frac d2\Big(\frac{\varepsilon}{\sigma^2}-1-\ln\frac{\varepsilon}{\sigma^2}\Big)$$
so with $\mu_q=z_t$, $\mu_p=\hat z_t$ the JEPA prediction loss is the complexity term.

Theorem 1: with SIGReg enforced ($p_Z=\mathcal{N}(0,\frac cdI)$), the LeJEPA loss equals $F^+$ up to constants, informativeness $=I^\star$ exactly, and $F\ge-\ln p(x)$ holds; under VICReg it is not guaranteed.

Expected free energy of a JEPA planner (Eq. 8):
$$G_\pi=\frac{1}{2\sigma_g^2}\sum_\tau\|z_\tau-z_g\|^2-\sum_\tau\big(h(Z_\tau\mid\pi)-C_\epsilon\big)-\frac1{2\sigma^2}\sum_\tau\sum_j\mathrm{Var}_k[P^k_j]+\text{const}$$
goal cost; state-epistemic coverage (absent in current JEPAs); ensemble disagreement over $K$ predictors $P^k$ (parameter information gain).

## What it can do that earlier methods could not
- Gives a normative reason to prefer SIGReg over VICReg-family regularisers: only it keeps the free-energy bound on surprise valid and makes Euclidean latent distances exact KL divergences (no anisotropy distortion).
- Names the missing term for JEPA-based active inference: $h(Z_\tau\mid\pi)$, a policy-conditioned entropy of predicted future states. No numbers: the paper states predictions for future empirical tests (algebra verified in Lean 4).

## Compute at inference
Theory only. The terms it identifies are cheap: goal cost is an L2 distance; ensemble variance is $K$ predictor passes; the missing coverage term would need an entropy estimate over sampled futures (e.g. log-det of a covariance of rolled-out latents, $O(d^3)$).

## Relevance here
- Bridges the project's active-inference notes (Seth/Friston interoceptive inference, Tschantz 2022, Millidge 2020) and the JEPA world-model line: an agent trained with prediction error + SIGReg is minimising a proper free energy, and its prediction error in a SIGReg space is a calibrated surprise. This licenses using JEPA prediction error directly as the "interoceptive / social prediction error" input to affect.
- Rich internal state: the decomposition of $G_\pi$ gives three separable drives an affective agent could weigh by its state (goal pull, curiosity about the model = ensemble disagreement, novelty seeking = future-state entropy), with the third currently unimplemented in JEPAs.
- Caveat: the constant-noise device is interpretive; nothing is tested empirically.
