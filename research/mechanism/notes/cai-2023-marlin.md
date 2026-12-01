# Cai, Ghosh, Stefanov, Dhall, Cai, Rezatofighi, Haffari & Hayat 2023: "MARLIN: Masked Autoencoder for facial video Representation LearnINg" (read in the original, 2026-12-01)

Citation: Z. Cai, S. Ghosh, K. Stefanov, A. Dhall, J. Cai, H. Rezatofighi, R. Haffari, M. Hayat. "MARLIN: Masked Autoencoder for facial video Representation LearnINg." CVPR 2023. arXiv:2211.06627v3. https://arxiv.org/abs/2211.06627. Code and models: https://github.com/ControlNet/MARLIN.

**What I read:** arXiv v3 PDF, text-extracted: abstract, Sec. 1, 3 (Fasking, MAE, adversarial term, downstream adaptation), 4.1 implementation, the emotion/sentiment, deepfake and lip-sync results paragraphs, ablation text (Table 7), limitations. Table 3's numbers did not extract cleanly; only figures quoted in the text are given below.

**Why here.** This is priority 4: is affect linearly present in a large face-video latent trained without labels? MARLIN is the standard label-free facial-video encoder that reports a frozen linear probe on conversational emotion.

## What it is (exact)
- **Objective:** a VideoMAE-style masked autoencoder on face-cropped clips, 3 × 16 × 224 × 224, temporal stride ≥ 2. Cube embedding gives 8 × 14 × 14 tokens of 2×16×16 pixels.
- **"Fasking":** facial-region-guided tube masking. A face parser (FaceXZoo) tracks eyes, nose, mouth/lips, skin and background, and masks facial parts across frames first. Masking ratio **90 %**.
- **Loss:** pixel reconstruction of the masked cubes plus an **adversarial discriminator** term for sharper reconstruction.
- **Backbone:** **ViT-B, latent embedding 768-d per token**; ViT-S and ViT-L in the ablation ("larger model size enhances the performance").
- **Pretraining data:** **YouTube Faces, 3,425 videos** (Table 1). No labels. Hardware "Nvidia RTX A6000"; GPU hours not stated.
- **Downstream:** linear probing (frozen encoder) or fine-tuning on CelebV-HQ (attributes, actions), CMU-MOSEI (6-class emotion, 7- and 2-class sentiment), FF++ (deepfakes), LRS2 (lip sync).

## Results
- CMU-MOSEI, visual only: "outperforms unsupervised SOTA CAE-LR by 2.64 % (71.06 % → 73.70 %) on 2-class sentiment", and "for emotion and 7-class sentiment ... outperforms supervised benchmarks [MViTv1] marginally". Whether these figures are linear probe or fine-tune was not recoverable from the extracted table.
- Ablation: 90 % masking is best for emotion/sentiment on MOSEI; Fasking + adversarial term beats plain VideoMAE.
- Attributes (CelebV-HQ) +1.13 % over the supervised benchmark; lip-sync FID −29.36 %.
- Stated limitation: possible race and culture bias from YTF and the face detector.

## Relevance to the internal-state design
- **What it shows.** Sentiment and emotion classes are **linearly recoverable** (with LP) from a 768-d face-video latent learned by masked reconstruction on 3,425 unlabeled videos, at least as well as supervised video models. This is the "sentiment-neuron" pattern (radford-2017-sentiment-neuron.md) for face video. Affect is present as linearly separable regions of a label-free predictive latent of faces.
- **What it does not show.** That affect is a *dynamical* or *trajectory* variable. The clip is 16 frames, about 1 s. There is no dyad and no persistence, and only a probe is reported, not an emergent single unit. MOSEI is monologue YouTube, not interaction.
- **Use for the design.** As a frozen per-clip face encoder (released weights) it could supply face input features to the large latent instead of Imitator codes. Laptop cost: ViT-B (~86 M) on 1,568 tokens per 16-frame clip ≈ 0.3 TFLOP per clip (estimate), fine for offline Seamless feature extraction on an M1 Pro, marginal for live 30 fps.

## Sources
- arXiv:2211.06627v3 PDF: Sec. 3-4 (implementation details, Table 1, emotion/sentiment paragraph, ablations), conclusion and limitations.
