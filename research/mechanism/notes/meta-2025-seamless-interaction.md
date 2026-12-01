# Agrawal et al. (Meta FAIR, Seamless Interaction team) 2025: "Seamless Interaction: Dyadic Audiovisual Motion Modeling and Large-Scale Dataset" (read in the original, 2026-12-01)

Citation: V. Agrawal, A. Akinyemi, K. Alvero, M. Behrooz, J. Buffalini, F. M. Carlucci, et al. (Meta). "Seamless Interaction: Dyadic Audiovisual Motion Modeling and Large-Scale Dataset." arXiv:2506.22554 (2025). https://arxiv.org/abs/2506.22554. Code and data: https://github.com/facebookresearch/seamless_interaction; HF `facebook/seamless-interaction`.

**What I read:** arXiv PDF, text-extracted: Sec. 1-2 (dataset tables), Sec. 3 (representations, in full), Sec. 4 (dyadic motion models, 4.1-4.5.1 in full), Sec. 5.1.1 and 5.2.3-5.2.4 (renderer, body adapter, Codec Avatar training cost), Sec. 6.2.1-6.2.3 (setup, Tables 14, 15, 18, 19). GitHub README re-fetched 2026-12-01. Not read: Sec. 6.1 in full, 7-8, most appendices.

**Scope.** This note is about the *models and their latent representations*: sizes, compute, what latent exists. Dataset files, IDs, licences and loader are in `research/seamless-interaction.md`; the paper's own limitations in `research/seamless-interaction-limitations.md`. Not repeated here.

## What it is (exact)
- **Data (Table 2-3).** 4,065.04 h of dyadic interaction; 64,739 interactions; 5,098 sessions; 4,284 participants; 1,283 prompts. Naturalistic 2,745.43 h / 47,333 interactions / 3,525 participants; Improvised 1,319.61 h / 17,406 / 1,011. Interactions are 2-10 min, cut from ~1 h sessions. Collected June 2024-May 2025, 4K 30 fps portrait video, in-person, same room. Raw footage was "over 14,000 hours" before QA.
- **Per-frame representations (Sec. 3).**
  - Body: SMPL-H via HMR 2.0 + HaMeR hands; shape fixed β = 0 for everyone.
  - Face, "Imitator": an expression encoder (ResNet34 + linear head) giving **128-d expression features per frame**, plus an alignment encoder giving head/body translation t ∈ R^{2×3} and head rotation ∈ R^3. Both were "trained end-to-end alongside a decoder as part of an internal model for talking head video generation" with an image-reconstruction objective, "in an unsupervised manner"; "not anchored to any interpretable units". Concatenated and normalised: **f ∈ R^{N×137}** per frame.
  - Speech: "an internally-built speech tokenizer", discrete tokens at **12.5 Hz**; the same tokens are used by Meta's speech LLM.
  - A separate "internal tool" gives a **46-d FAU vector** per frame (Sec. 4.4.2) and per-frame arousal/valence in [-1, 1] (Sec. 4.4.1). The released `FAUValue` is 24-d (README).
- **Dyadic Motion Model (Sec. 4).** A Diffusion Transformer (DiT) with RMSNorm and QK-norm, trained with conditional flow matching (linear path, σ_min = 1e-4). **12 Transformer layers, hidden 1024, FFN 4096** (Sec. 6.2.1). Not autoregressive: it denoises a whole window of N frames (evaluated on 20 s segments).
  - Target: face 137-d, body 258-d (6D rotations of SMPL-H joints, legs dropped), or joint face+body **395-d per frame** at 30 fps.
  - Conditioning: both partners' speech tokens through one shared embedding table, concatenated, resampled 12.5 → 30 Hz, projected and **added** to the noisy motion input. This beat cross-attention on lip sync (Table 15: Sync-C 2.48 self-attention vs 0.31 cross-attention).
  - Audiovisual variant: adds the *partner's* Imitator latent (face) or SMPL-H pose (body) to the condition. Stage 2 fine-tunes with "flow-matching loss reweighting" from "an automatic reward".
  - Variants: joint face+body; cascaded Face2Body / Body2Face.
  - Inference: condition dropout 0.2 in training; CFG 1.5; **100-step ODE** solver.
- **Parameter count: not stated.** My estimate from the stated shapes: ~12.6 M per layer (4·1024² attention + 2·1024·4096 FFN) × 12 ≈ **150 M** plus small embeddings. **Training compute for the motion model: not stated.** The only stated training cost is for person-specific 3D Codec Avatar decoders: 300K iterations on 4 H100s, "approximately 1 day" each (Sec. 5.2.4). A 4-layer temporal diffusion body adapter has a 9-frame window per layer, 1.2 s receptive field.
- **Controllability (4.4).** Arousal/valence as bucketed condition tokens, p(lat_t | lat_{t-1}, b_a, b_v); expressivity as bucketed *dynamism* |s_t − s_{t−1}| of head rotation, brow FAUs (3), mouth FAUs (20), gaze (2-d); thresholds from statistics over a 300 h subset.
- **Speech-LLM coupling (4.5).** The speech LLM is frozen. An MLP adapter on its last-layer hidden states predicts 12 valence + 12 arousal tokens at 1 token/s and gesture tokens at 1-2 tokens/s. These condition the diffusion model.
- **Weights:** not released. README (2026-12-01): HyperModel features come from "proprietary models that are not yet being released publicly". Imitator v4 features were added December 2025; README lists "17 feature types".

## Results
- Table 14 (5 test-set generations each). Dyadic speech conditioning vs monadic: face FFD 0.26 vs 0.29, FID 1.89 vs 2.27; gesture diversity 3.91 vs 3.42. Monadic has better lip sync (Sync-C 2.54 vs 2.48). Adding partner vision (AV) lowers FID (1.70) and FGD (0.89). Best FFD: AV Dyadic Face2Body, 0.10.
- Emotion adapter (from speech-LLM states to face-derived valence/arousal): 3-class accuracy **0.51 valence, 0.52 arousal** (Sec. 6.2.3). Token counts: 4.4 M valence and arousal tokens in train. Gesture adapter macro-F1: 0.37 at 1 token/s, 0.49 at 2 tokens/s.
- Human studies and metric caveats: see seamless-interaction-limitations.md.

## Relevance to the internal-state design
- **What latent it offers.** There is no persistent internal state. There are three per-frame codes: a 128-d unsupervised face-expression code (Imitator), 258-d body pose, and 12.5 Hz speech tokens. The Imitator code is the closest released thing to a learned face latent trained without emotion labels. It is a *reconstruction* code for rendering, not a predictive or dynamical state. Imitator features are released per frame in the dataset (`movement` features), so a large sequence model can be trained on them directly without running Meta's encoder.
- **What it could not express.** Affect enters only as an external, classifier-derived A/V knob. The diffusion model has no memory beyond its window and no state that persists across turns or sessions. Nothing is learned from living. The emotion adapter's 0.51-0.52 3-class accuracy says that speech-LLM states predict face-derived valence/arousal only weakly at 1 s resolution.
- **Data scale for our model.** 4,065 h × 30 fps ≈ 439 M frames per person-stream, or ≈ 880 M person-frames for both partners (my arithmetic). At 12.5 Hz speech tokens that is ≈ 183 M token-steps per stream. This bounds what a tens-of-millions-parameter sequence model can be trained on. Only the V00 (and v4 V02) subsets carry face features (see seamless-interaction.md).
- **Laptop inference (estimate, mine).** A ~150 M DiT doing 100 ODE steps with CFG on a 600-frame window is about 2×100×2×150 M×600 ≈ 36 TFLOP per 20 s window. On an M1 Pro that is several seconds or more per window: not real-time without step distillation or an autoregressive redesign. The conditioning choice (add both partners' tokens to the motion stream rather than cross-attend) is cheap and transferable.

## Sources
- arXiv:2506.22554 PDF, Sec. 2.1, 3.1-3.4, 4-4.5.1, 5.1.1, 5.2.3-5.2.4, 6.2.1-6.2.3, Tables 2, 3, 14, 15, 18, 19.
- https://github.com/facebookresearch/seamless_interaction README (fetched 2026-12-01).
