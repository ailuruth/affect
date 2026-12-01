# Pang & Wu 2021: "Latent Space Energy-Based Model of Symbol-Vector Coupling for Text Generation and Classification" (read in the original, 2026-12-01)

Citation: B. Pang, Y. N. Wu. "Latent Space Energy-Based Model of Symbol-Vector Coupling for Text Generation and Classification." ICML 2021, PMLR 139. arXiv:2108.11556v1 (26 Aug 2021). https://arxiv.org/abs/2108.11556

What I read: arXiv v1 PDF, text-extracted. §1–2 in full (model, sampling, amortised learning, the two joint distributions, information bottleneck, labelled data, Algorithm 1); §3 experiments (synthetic 2-D, PTB generation, Daily Dialog and SMD interpretable generation, Yelp attribute control) read for setup and tables; related work skimmed. Two-column extraction interleaved some text; numbers below are the ones I could assign to their table rows with confidence.

## What it is (exact)
- **Coupled prior.** y is a one-hot symbol over K categories, z ∈ ℝ^d a continuous latent, x the text. p_θ(y, z, x) = p_α(y, z) p_β(x|z) (Eq. 1), with
  p_α(y, z) = (1/Z_α) exp(⟨y, f_α(z)⟩) p₀(z) (Eq. 2), f_α: ℝ^d → ℝ^K a small MLP. Given z, y and x are independent ("z is sufficient for y").
- **Two readings of one energy.**
  - Conditional: p_α(y|z) ∝ exp(⟨y, f_α(z)⟩), a softmax classifier with logits f_α(z) (Eq. 3).
  - Marginal: p_α(z) = (1/Z_α) exp(F_α(z)) p₀(z), with F_α(z) = log Σ_y exp(⟨y, f_α(z)⟩), a log-sum-exp energy (Eqs. 4–5).
  The authors call ⟨y, f_α(z)⟩ "an associative memory that couples the symbol y and the dense vector z".
- **Symbol-aware Langevin.** ∇_z log p_α(z) = E_{p_α(y|z)}[⟨y, ∇_z f_α(z)⟩] (Eq. 8): the drift on z is the softmax-weighted average of the per-category gradients. Posterior drift adds ∇_z log p_β(x|z) (Eq. 9).
- **Learning.** Amortised posterior q_φ(z|x) (VAE-style); persistent MCMC chains for the prior. ∇_α ELBO = E_{q_φ(z|x)}[∇_α F_α(z)] − E_{p_α(z)}[∇_α F_α(z)] (Eq. 11).
- **Information bottleneck** (Eqs. 17–21): L = KL(Q_φ(x,z) ‖ P_θ(x,z)) − λ I(z, y), which unpacks to reconstruction + KL(q_φ(z) ‖ p_α(z)) ("EBM learning") + I(x, z) − λ I(z, y). I(z, y) = H(y) − H(y|z) is computed with p_α(y|z) under the aggregate posterior. λ = 50 in all experiments, "not heavily tuned". This variant is SVEBM-IB.
- **Sizes.** z is 32-d for Daily Dialog (DD), K = 125 there; K = 2 for Yelp; GRU encoder/decoder of width 512.

## Results
- **2-D synthetic data:** the learned prior p_α(z) shows the same number of modes as the data; the DGM-VAE baseline's latent structure is "less clear" (figure only).
- **PTB generation (Table 1):** SVEBM reverse PPL 180.71, NLL 95.02; SVEBM-IB 177.59 / 94.68. The best non-EBM baseline listed is DGM-VAE + I(x,y) at 247.37 / 105.73.
- **Unsupervised discovery of dialogue emotion and act (DD, Table 2).** Homogeneity of the inferred symbol y = argmax_k p_θ(y=k|x) with *human emotion labels*: SVEBM-IB 0.56, SVEBM 0.01; baselines 0.02–0.16 (best: DGM-VAE + I(x,y), 0.16). With dialogue-act labels: 0.59 vs ≤0.23. Mutual information I(z,y): 2.42 vs ≤1.41. Without the IB term the latent "mostly encode[s] information for reconstructing x" and categories do not emerge.
- **Conditional dialogue generation (SMD, Table 3):** SVEBM-IB best on BLEU (12.01) and on three embedding metrics.
- **Attribute control (Yelp, K = 2):** sentences generated from a chosen y are classified by a pre-trained sentiment classifier (98.5 % accurate); the text says the model controls sentiment well. I did not extract the exact accuracy reliably.

## Relevance to the internal-state design
- **"Emotion as a region" with an exact form.** The latent space is partitioned softly by the softmax of one learned energy: region k = {z : f_α,k(z) dominates}. The categories are not supervised; on Daily Dialog they align with annotated *emotions* (homogeneity 0.56 vs ≤0.16 for the baselines) only when an information term forces z to carry them. This is the nearest existing construction to "named emotions are regions of a learned latent, found after the fact".
- **Caveat on that number.** Homogeneity rewards many clusters, and K = 125 against a handful of DD emotion classes inflates it. The comparison is only fair against baselines with the same K; the paper does not say whether the baselines used the same K.
- **The marginal energy is a soft-min over category energies.** F_α(z) = logsumexp_k f_α,k(z) makes the landscape a union of basins. A *need* could be one more coupled symbol, or an extra energy term; each region's pull is the softmax-weighted gradient (Eq. 8), which fades inside the region's interior only if f_α,k is flat or maximal there. That is a design choice, not given.
- **The IB term is the lesson for the engine.** Without a pressure that makes the latent informative about *something the agent cares about*, the latent organises for reconstruction and no affective regions appear. For the engine the analogue of y would be outcomes that matter to the body (need relief, partner response), not words.
- **What it cannot express.** Static per-utterance latent: no dynamics, no persistence, no transitions between regions, no attractor in the dynamical sense (regions are density modes, not stable sets of an update rule). Regions are mutually exclusive in the softmax; blends exist only as soft probabilities, not as states with their own structure.

## Sources
- arXiv:2108.11556v1 PDF (read). Code: https://github.com/bpucla/ibebm.git (as stated in the paper; not inspected).
- Predecessor: pang-2020-latent-space-ebm-prior.md (this folder).
- Related: alemi-2017-deep-variational-information-bottleneck.md (research/), ramsauer-2021-hopfield-is-all-you-need.md (log-sum-exp energies).
