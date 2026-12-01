# Assran, Bardes, Fan, Garrido et al. 2025: "V-JEPA 2: Self-Supervised Video Models Enable Understanding, Prediction and Planning" (read in the original, 2026-12-01)

Citation: M. Assran, A. Bardes, D. Fan, Q. Garrido, et al. (Meta FAIR). "V-JEPA 2: Self-Supervised Video Models Enable Understanding, Prediction and Planning." arXiv:2506.09985 (2025). https://arxiv.org/abs/2506.09985. Code: https://github.com/facebookresearch/vjepa2.

**What I read:** arXiv PDF, text-extracted: abstract, Sec. 1, Sec. 2 (pretraining objective, scaling ingredients, VM22M table, progressive-resolution training, Fig. 5 caption), Sec. 3 (V-JEPA 2-AC: inputs, losses, architecture, planning), Sec. 4 (robot results, Table 2, Cosmos comparison, limitations), Sec. 8 future work. Not read: Sec. 5-7 (probe, anticipation and VideoQA details), most appendices. V-JEPA 1 is in `research/bardes-2024-v-jepa.md`.

## What it is (exact)
- **Stage 1, action-free pretraining.** Mask-denoising in representation space: predict an EMA-encoder's features of masked patches from visible ones (L1). ViT encoder with 3D-RoPE.
  - **Scaling:** encoder from ViT-L (300 M) to **ViT-g (~1 B)**; data from 2 M to **22 M videos (VideoMix22M)**; 90K → **252K iterations**; resolution 256 → 384 and clip length 16 → **64 frames (16 s)** at cooldown. Cumulative average gain +4.0 points over the ViT-L baseline.
  - **VM22M (Table 1):** SSv2 168 K clips / 168 h; Kinetics 733 K / 614 h; HowTo100M 1.1 M / 134 K h; YT-Temporal-1B 19 M / **1.6 M h** (curated by retrieval); ImageNet 1 M images. Over 1 M hours in total.
  - **Compute:** training the ViT-g at 64×384×384 from scratch "would require roughly 60 GPU-years". Progressive resolution (warmup 12K + 228K iterations at 16 frames 256², then 12K cooldown at high resolution) gives an "8.4× reduction in GPU time". A100 GPU-days are shown in Fig. 5; the exact total is not given in text. (VideoQA alignment stages used 512 H100s; not read in detail.)
- **Stage 2, V-JEPA 2-AC (action-conditioned latent world model).**
  - The encoder is frozen. Each frame is encoded separately to a feature map of **16 × 16 × 1408** (ViT-g; 256 tokens × 1408-d per frame).
  - **Predictor:** ~300 M-parameter transformer, **24 layers, 16 heads, hidden 1024**, GELU, **block-causal** attention over interleaved (action a_k, end-effector state s_k, frame tokens z_k).
  - Actions are 7-d end-effector deltas; states are 7-d.
  - **Loss:** teacher-forcing L1 next-frame representation over T = 15 steps, plus a 2-step rollout L1 loss.
  - **Data:** "under 62 hours" of unlabeled Droid robot video, 4 s clips at 4 fps, 256²; 23k trajectories, successes and failures, no reward.
  - **Planning:** minimise E = ‖P(â_{1:T}; s_k, z_k) − z_goal‖₁ by the cross-entropy method; execute the first action; receding horizon.

## Results
- Understanding (frozen, attentive probe): SSv2 77.3 top-1; Epic-Kitchens-100 anticipation SOTA; VideoQA SOTA at 8 B (PerceptionTest 84.0, MVP 44.5, TempCompass 76.9), with the video encoder pretrained without language.
- Zero-shot Franka manipulation in 2 labs, 10 trials each (Table 2), averages: reach 100 %; grasp cup 65 % / box 25 %; reach-with-object 75 % / 75 %; pick-and-place 80 % / 65 %. Octo: grasp 15 % / 0 %, pick-and-place 15 % / 10 %.
- Planning cost on one RTX 4090: **16 s per action** for V-JEPA 2-AC vs 4 min for the Cosmos video-generation world model.
- Stated limits: camera-position sensitivity (the action frame must be inferred from monocular video); error accumulation; image goals only; predictions up to ~16 s.

## Relevance to the internal-state design
- **What latent it offers.** A per-frame, per-patch feature state (256×1408 ≈ 360 K numbers per frame), trained with no labels and no pixel reconstruction. A second, separately trained predictor rolls it forward under the agent's own actions. This is the cleanest published instance of the split "learn the world latent passively at scale, then learn own-action dynamics from a small amount of embodied data". The analogue here: pretrain on Seamless, then post-train on the agent's own lived interaction.
- **What it could not express.** The state is spatial and frame-wise, not a compact recurrent state. It has no persistent memory beyond the clip, no affect, no partner. The world is a scene, not a second agent whose state depends on ours. "Value" is distance to a goal image, chosen from outside.
- **Laptop cost (estimate, mine).** ViT-g (1 B) on a 16-frame 256² clip ≈ 2,048 tokens ≈ 4 TFLOP per clip: seconds per clip on an M1 Pro. ViT-L (300 M) is ~3× cheaper. The 300 M predictor with CEM planning took 16 s per action on a 4090, so planning in this latent is not real-time on a laptop. Of the published recipes, a ViT-L-scale encoder used offline as a frozen face-video feature extractor is the most usable here.

## Sources
- arXiv:2506.09985 PDF: abstract, Sec. 1, 2 (Table 1, Fig. 5), 3.1-3.2, 4 (Table 2, Sec. 4.3), 8.
