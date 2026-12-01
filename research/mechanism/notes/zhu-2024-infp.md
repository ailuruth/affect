# Zhu, Zhang, Rong, Hu, Liang & Ge 2024: "INFP: Audio-Driven Interactive Head Generation in Dyadic Conversations" (read in the original, 2026-12-01)

Citation: Y. Zhu, L. Zhang, Z. Rong, T. Hu, S. Liang, Z. Ge (ByteDance). "INFP: Audio-Driven Interactive Head Generation in Dyadic Conversations." arXiv:2412.04037v1 (5 Dec 2024); CVPR 2025. https://arxiv.org/abs/2412.04037. Project page https://grisoon.github.io/INFP/ (not reachable from this session).

**What I read:** arXiv v1 PDF, text-extracted: abstract, Sec. 1-5 (method, DyConv dataset, implementation, comparisons, ablations), conclusion. Figures not seen. Supplementary not available.

## What it is (exact)
- **Task.** Given **dual-track audio** (agent and partner) and one portrait image, generate the agent's talking *and* listening head video, with no explicit speaker/listener role switch.
- **Stage 1, Motion-Based Head Imitation (unsupervised motion latent).**
  - A motion encoder E_m (conv feature extractor + MLP) maps a face image to "a low-dimensional 1-D descriptor". The **dimension is not stated**.
  - Input is a "hybrid facial representation": most facial pixels are masked except eyes and lips, plus projected 3D-contour points. This keeps appearance out of the code.
  - Trained by face reenactment: motion codes from source and driving frames feed a flow estimator F; a 3D appearance volume from E_face is warped and decoded (Eq. 1). Objective is reconstruction of the driving video. No emotion or AU labels.
- **Stage 2, Audio-Guided Motion Generation.**
  - **Interactive motion guider:** two learnable memory banks, verbal M_v and non-verbal M_nv, each **K = 64 embeddings of d = 512**.
    - The agent's own audio (HuBERT) queries M_v by cross-attention; the partner's audio queries M_nv.
    - The two retrieved features are summed and passed through MLPs into an interactive motion feature f_m. When the agent speaks, the verbal feature dominates; when the partner speaks, the non-verbal one does.
  - **Style vector s_m:** from a motion style encoder over a reference clip of the person, squeezed over time, applied by StyleGAN2-style modulation to the memory-bank embeddings. Authors: s_m "contains some global information like emotions and attitudes".
  - **Motion mapper:** conditional DiT with **only 4 blocks** (self-attention, motion cross-attention to f_m, temporal attention). It denoises a window of motion codes, conditioned on the last 10 frames of the previous window. DDIM **20 steps**, CFG 2 (motion feature) and 1.5 (previous motion). AdamW 1e-4, batch 32.
- **Data: DyConv**, "over 200 hours" of internet dyadic video clips, both faces fully visible at ≥ 400×400, speech separated and matched by active-speaker detection. The authors say they "will publicly release" it; ARIG (2025) reports it "is not open-sourced".
- **Params / GPU hours:** not stated. "Real-time" is claimed; no fps or hardware is given in the paper text.

## Results
- On DyConv vs DIM (Table 1): better SyncScore, SID and Var (motion diversity), LPIPS, CSIM.
- User study, 20 raters × 20 videos, MOS 1-5 (Table 2): INFP vs DIM, naturalness 4.38 vs 2.71; motion diversity 4.49 vs 2.14; AV-align 4.33 vs 2.65; visual 4.13 vs 3.13. Without the style vector, naturalness drops to 4.02.
- Ablations: removing the memory banks degrades lip motion and drops SID/Var; the hybrid facial representation beats intact image or 2D landmarks as E_m input.

## Relevance to the internal-state design
- **What latent it offers.**
  - A per-frame motion code learned without labels by reenactment. It is appearance-free by construction because the input is masked to eyes and lips.
  - A **slow, global style vector** that the authors read as emotion/attitude.
  - Two small learned "prototype" dictionaries (64×512 each) for speaking and listening motion.
  - The style vector is the nearest analogue to a slow affective state, but it is set from a reference clip, not updated by the interaction.
- **What it could not express.** Only audio drives it; the partner's face is never seen. It has no state across windows beyond 10 frames of motion context and no persistent or learned-by-living component. Affect is not a region or trajectory of anything; it is a fixed per-identity modulation.
- **Laptop cost.** The 4-block DiT with 20 DDIM steps is designed to be light. The flow-warping renderer is the heavy part. For an internal-state model only E_m is needed, and only as an offline feature extractor. Weights are not released, so E_m is not available.

## Sources
- arXiv:2412.04037v1 PDF, Sec. 3.1-3.2, 4, 5.1-5.3, Tables 1-2.
