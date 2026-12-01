# Balestriero et al. 2025: "Gaussian Embeddings: How JEPAs Secretly Learn Your Data Density"
Citation: Randall Balestriero, Nicolas Ballas, Mike Rabbat, Yann LeCun. "Gaussian Embeddings: How JEPAs Secretly Learn Your Data Density." arXiv:2510.05949v1 (7 Oct 2025). Link: https://arxiv.org/abs/2510.05949
Read: arXiv v1 HTML, full main text (§2.1–2.3, Lemmas 1–2, Theorem 1, Eqs. 1–5), Listing 1. Proofs in App. A not read.
Topic: 4 — world models and latent prediction (anti-collapse theory; surprise/novelty readout)

## Idea in plain words
If an encoder is trained so its embeddings are spread like a standard Gaussian (which, in high dimension, is like a uniform spread on a sphere), then it must stretch regions of input space where data is rare and squeeze regions where data is dense, so that the output ends up evenly filled. That local stretching is measured by the encoder's Jacobian. So the anti-collapse term of a JEPA does more than prevent collapse: a trained JEPA implicitly stores the data density, and you can read the (log) probability of any input from the singular values of the Jacobian at that input. They call this JEPA-SCORE and show it ranks typical vs atypical images and assigns low scores to datasets unseen in pretraining.

## Core equations
Change of variables for a non-injective map (Eq. 1):
$$p_{f(X)}(f(x))=\int_{\{u: f(u)=f(x)\}}\frac{p_X(u)}{\prod_{k=1}^{\mathrm{rank}J_f(u)}\sigma_k(J_f(u))}\,d\mathcal{H}^r(u)$$
$J_f(x)$ Jacobian of the encoder at $x$; $\sigma_k$ its singular values; $\mathcal{H}^r$ Hausdorff measure on the level set.

Theorem 1 (data = generators ⊗ view transformations, $p_X=p_\mu\otimes p_T$): at JEPA optimality
$$p_\mu(\mu)\propto\mathbb{E}_{p_T}\Big[\frac{1}{\prod_k\sigma_k(J_f(\mu,T))}\Big]^{-1}$$

JEPA-SCORE (Eq. 5, single-sample, log scale):
$$\text{JEPA-SCORE}(x)=\sum_{k=1}^{\mathrm{rank}J_f(x)}\log\sigma_k\big(J_f(x)\big)$$

## What it can do that earlier methods could not
- Gives closed-form, non-parametric density estimates from any trained JEPA-family model (I-JEPA, DINOv2, MetaCLIP tested) with no extra training: outlier detection, data curation, readiness of a model for a domain. On synthetic GMM data, Pearson correlation of JEPA-SCORE with true log p(x) is 0.64–0.94 depending on dimension and sample count. Unseen datasets (MNIST, Galaxy) get lower scores than ImageNet.
- Connects JEPAs to score-based models: since the score approximates $\nabla\log p$, Langevin sampling from it recovers 2-D data distributions.

## Compute at inference
Needs the full encoder Jacobian at $x$ and its singular values: $K$ backward passes (or $D$ forward-mode passes) for a $K$-dim embedding, plus an SVD of a $K\times D$ matrix. For a 192–256-d embedding of a face crop this is a few hundred backward passes, too slow for every frame at 10 Hz on a laptop; feasible a few times per minute, or on a small encoder head (Jacobian of the last layers only, an approximation the paper does not test).

## Relevance here
- Gives two distinct surprise signals from one world model: predictive surprise (|prediction − observation|, LeWM) and typicality (JEPA-SCORE, how rare is this moment in my experience), with no extra density model. For an agent living with one person, low typicality of the partner's face/voice state is a natural novelty or "something is off" signal feeding arousal.
- Learning by living: as the encoder keeps training on one person's stream, the density it encodes becomes that person's personal distribution, so the score drifts toward "how unusual is this for you", which is the relevant quantity for reading a familiar partner.
- Caveat: the theorem assumes JEPA optimality and Gaussian embeddings; validation is qualitative on real images; cost is high per frame.
