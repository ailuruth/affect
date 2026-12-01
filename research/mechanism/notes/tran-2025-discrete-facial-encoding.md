# Tran, Siniukov, Jin & Soleymani 2025: "Discrete Facial Encoding: A Framework for Data-driven Facial Display Discovery" (read in the original, 2026-12-01)

Citation: M. Tran, M. Siniukov, Z. Jin, M. Soleymani (USC ICT). "Discrete Facial Encoding: A Framework for Data-driven Facial Display Discovery." arXiv:2510.01662v1 (2 Oct 2025). https://arxiv.org/abs/2510.01662.

**What I read:** arXiv v1 PDF, text-extracted: abstract, Sec. 1, 3 (RVQ-VAE, losses, template visualisation), 4.1 datasets, 4.3 implementation. Result tables were skimmed, not read in full.

**Why here.** Priority 4: a label-free discrete dictionary of facial displays, i.e. affect-relevant *regions* of a learned face latent, from the DIM group.

## What it is (exact)
- **Input:** the EMOCA expression vector, 50-d per image, identity- and pose-disentangled. EMOCA was itself trained with an emotion-consistency loss, so the input space is already emotion-shaped.
- **RVQ-VAE:**
  - The 50-d vector is reshaped to T = 10 tokens of d = 5, passed through a Transformer encoder (hidden D = 128), mean-pooled to z_0.
  - **Residual quantisation, L = 4 stages, shared codebook K = 64 entries of 50-d.** Each face becomes 4 tokens, coarse to fine, whose code vectors sum.
  - The decoder is a single **linear** layer, so tokens are additive facial deformations.
  - Losses: VQ + orthogonality on codebook entries + ℓ1 on the reconstruction, which "promotes sparsity ... encouraging each token to specialize in distinct facial regions".
- **Data:** AffectNet, ~350 K images (labels unused); 500 epochs, batch 512, lr 1e-4.
- **Evaluation:** a bag-of-words over tokens for stress (StressID, 65 participants), personality (First Impressions) and depression (AVEC 2019, ~73 h), compared with FACS/AU pipelines and MAE-style encoders. Also expression-reconstruction fidelity and coverage of facial-display variety.

## Results
- Authors: DFE "consistently outperforms both FACS-based pipelines and strong image and video representation learning models such as Masked Autoencoders" on the three tasks, and "covers a wider variety of facial displays" than FACS. Per-task numbers were not read in detail.
- Token heatmaps (per-vertex distance from neutral mesh) show localised deformations "that resemble distinct combinations of muscle activations".

## Relevance to the internal-state design
- **What latent it offers.** A tiny, interpretable, *additive* discrete code (64 × 4 per frame) for face configurations. It could serve as the agent's own-face motor vocabulary or as a readable projection of the partner's face, cheaper and broader than 24 AUs.
- **What it could not express.** Static (single images), no time, no dyad, no voice. The regions are of face shape, not of an internal state. It also inherits EMOCA's emotion-supervised geometry, so it is not a clean "affect emerges without labels" result.
- **Laptop cost.** Negligible (one small encoder, a 64-entry codebook). It needs EMOCA per frame upstream, which is the costly step.

## Sources
- arXiv:2510.01662v1 PDF: Sec. 3.1-3.3, 4.1, 4.3.
