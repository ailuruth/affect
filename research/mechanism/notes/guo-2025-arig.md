# Guo, Liu, Zhen, Yan & Wei 2025: "ARIG: Autoregressive Interactive Head Generation for Real-time Conversations" (read in the original, 2026-12-01)

Citation: Y. Guo, X. Liu, C. Zhen, P. Yan, X. Wei (Meituan). "ARIG: Autoregressive Interactive Head Generation for Real-time Conversations." arXiv:2507.00472v1 (1 Jul 2025); ICCV 2025. https://arxiv.org/abs/2507.00472. Project page https://jinyugy21.github.io/ARIG/ (not fetched).

**What I read:** arXiv v1 PDF, text-extracted: abstract, Sec. 1-5, Appendix A.1-A.2 (network and inference details), B.1 (ablations), user study. Figures not seen.

## What it is (exact)
- **Frame-wise autoregressive model of the agent's face** from both parties' audio and motion: M^a_T = ARIG(A^a_T, A^u_{T−1}, M^a_{T−1}, M^u_{T−1}). Unlike INFP it **sees the user's motion** as well as their audio. 25 fps; one frame = 40 ms.
- **Motion space:** LivePortrait implicit keypoint/motion coefficients, **262-d per frame**; audio is Wav2Vec2, 768-d. Both are projected to 512-d.
- **IBU (Interactive Behavior Understanding):**
  - *Short range:* frames are grouped into chunks of **c = 6 frames (240 ms)**, one chunk cache per party.
  - *Bidirectional learning:* separate per-party weights with shared attention, MMDiT-style, depth 2. *Integrated learning:* the two parties are concatenated and one chunk summary is produced.
  - *Long range:* chunk summaries go into a **context cache of w = 512 chunks (~123 s)**. A causal decoder over it produces a "contextual interaction summary" (cis-token).
- **CSU (Conversational State Understanding):**
  - VAD of both parties gives 4 coarse states. Together with the cis-token these are refined, via cross-attention from the previous state, into **7 conversational states**: speaking, listening, receiving feedback while speaking, pausing to think, being interrupted, waiting during a pause, giving feedback.
  - The states are supervised with cross-entropy on **extra human state annotations**. The latent state feature S_T is carried frame to frame.
- **PMP (Progressive Motion Prediction):** coarse motion from audio, then refinement with cis-token, state and audio, then a temporal layer over 5 past frames, giving z.
  - A **DiffusionMLP** (3 MLP blocks, adaLN) samples continuous motion from p(M | z), MAR-style "non-quantized AR", 15 diffusion steps.
  - Embedding 512, FFN 2048 throughout.
- **Data:** MultiDialog + ViCo + RealTalk, cleaned to "more than 200 hours".
- **Speed:** "inference fps of the generation process is 31". The GPU is not stated. Params and training GPU hours: not stated.

## Results
- vs DIM retrained on their data (Table 1): lower RPCC (partner-motion synchronisation), higher SyncScore, SID, Var, PSNR, SSIM, lower FID.
- Ablations (Table 4): discrete-codebook AR vs continuous: RPCC 0.129 vs 0.125, FID 23.78 vs 21.64, SID 2.261 vs 2.428. Removing bidirectional-integrated learning: RPCC 0.173, FID 25.36.
- User study (25 raters × 20 RealTalk videos, 1-5) vs DIM: naturalness 4.43 vs 2.48; user-agent coordination 4.18 vs 2.04; diversity 4.52 vs 2.12; lip sync 4.36 vs 2.57.

## Relevance to the internal-state design
- **What latent it offers.** This is the most "agent-like" dyadic face model here: causal, frame-wise, 40 ms steps, a ~2-minute compressed memory of *both* people's audio and motion, and an explicit carried state vector S_T. The two-timescale cache (6-frame chunks summarised into a 512-slot context) is a concrete, real-time-proven template for the large latent state's memory.
- **What it could not express.**
  - The carried state is supervised onto 7 turn-taking categories from annotations. It is a conversational-floor state, not affect, and not learned without labels.
  - No affect variable at all. The memory is a FIFO cache, not a state that changes slowly with what happened.
  - Nothing persists beyond ~2 min and nothing is learned online.
- **Laptop cost.** 31 fps on an unstated GPU, 15-step DiffusionMLP per frame, 512-d transformers. Plausibly near real time on an M1 Pro if the renderer is excluded, but this is not measured. Weights: not checked as released.

## Sources
- arXiv:2507.00472v1 PDF, Sec. 3.1-3.4, 4.1-4.2, App. A.1-A.2, B.1, Tables 1, 4, 5.
