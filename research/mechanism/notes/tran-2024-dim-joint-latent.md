# Tran, Chang, Siniukov & Soleymani 2024: "Dyadic Interaction Modeling for Social Behavior Generation" (read in the original, 2026-12-01)

Citation: M. Tran, D. Chang, M. Siniukov, M. Soleymani. "DIM: Dyadic Interaction Modeling for Social Behavior Generation." ECCV 2024. arXiv:2403.09069. https://arxiv.org/abs/2403.09069. Code: https://github.com/Boese0601/Dyadic-Interaction-Modeling.

**What I read:** arXiv PDF, text-extracted: Sec. 3 (representation, VQ-VAE, Dyadic Interaction Modeling, fine-tuning) in full, Sec. 4 implementation details, appendix D.2. Repo cloned shallow (2026-12-01): `code/config.yaml`, `config_speaker.yaml`, `config_speaker_old.yaml`, file list.

**Scope.** `research/tran-2024-dim.md` covers runnability, licence and benchmark numbers. This note covers only the **joint latent**: what it is, its sizes, and what it can carry.

## What it is (exact)
- **Per-frame signal:** EMOCA (FLAME) expression 50-d + head pose 6-d = **56-d per frame** (App. D.2; repo `in_dim: 56`). Camera and shape codes are discarded.
- **Stage 1, two VQ-VAEs:** one for speaker motion, one for listener motion. Each encodes l_{1:T} with a transformer encoder and quantises it to the nearest entry of a codebook C. Loss: reconstruction + commitment (β) + "codebook utilization loss". The paper text says "shared codebook C". Repo config: **`n_embed: 512` codes, `zquant_dim: 128`**, `quant_factor: 0` (one code per frame, no temporal downsampling). `face_quan_num` is 1 in `config.yaml` and 8 in `config_speaker.yaml`. The paper does not state codebook size.
- **Stage 2, Dyadic Interaction Modeling (pre-training on both people):**
  - Both partners' frozen VQ code sequences are randomly masked (p = 75 %) and passed through role-specific transformer encoders Enc^(s), Enc^(l).
  - A **contrastive loss** (InfoNCE on temporally mean-pooled features) matches each speaker clip with its real listener clip.
  - Features are **concatenated along the feature axis** and passed through a **joint transformer encoder**. This is the joint latent j^(s−l): one vector per frame holding both people.
  - j is split back. Each side is used, together with HuBERT audio, to predict the *other* side's masked codes with a joint decoder: z′^(s) from j^(l), z′^(l) from j^(s) (Eq. 7). Loss: cross-entropy on codes + L2 reconstruction through the frozen VQ decoders (Eqs. 9-10).
  - **Fine-tuning for listener generation:** speaker unmasked, listener fully masked (p_l = 100 %).
- **Sizes.** Paper: transformers with "8 hidden layers, 8 attention heads and an intermediate size of 768". Repo `config.yaml`: `hidden_size: 384`, `num_hidden_layers: 6`, `intermediate_size: 1536`. The paper and the released config disagree. Parameter count is not stated; with these shapes each transformer is a few million parameters (my estimate), so the whole model is well under 50 M.
- **Data and compute.** Pre-training on CANDOR (1,656 conversations, "over 850 hours", 7 M words), utterance-level speaker/listener segments from CANDOR's diarisation; 100 epochs, Adam 1e-5. Fine-tuned on ViCo or LM_Listener (25 fps). Hardware: "2 x NVIDIA L40S" (README). GPU hours: not stated.

## Results
- Ablation (Sec. 5, Table 3): the VQ-VAE is "the most crucial module"; both dyadic pre-training and the contrastive term help. Benchmark numbers are in tran-2024-dim.md.
- INFP and ARIG both later used DIM as their main baseline and beat it on lip sync and diversity (see zhu-2024-infp.md, guo-2025-arig.md).

## Relevance to the internal-state design
- **The only model in this set that trains a joint latent of both people from both people's behaviour, with cross-prediction.** "Predict the partner's masked motion from my side of the joint encoding" is close to the design's "read the partner through my own body". The difference is that DIM's latent is symmetric and role-labelled, not owned by one agent.
- **What it cannot express.** The latent has no persistence: utterance-level clips (seconds), bidirectional masking, no recurrence across turns. The state space is a 512-way per-frame code over 56-d FLAME parameters, which bounds expressivity (no gaze, no voice prosody in the latent; audio enters only at the decoder). It has no affect structure beyond what EMOCA's expression space carries. EMOCA itself was trained with an emotion-consistency loss, so "label-free" is only partly true for the input.
- **Laptop cost.** Small: a few transformer layers over 56-d inputs at 25 fps would run in real time on an M1 Pro (estimate). The bidirectional masked formulation would need a causal rewrite for online use.

## Sources
- arXiv:2403.09069 PDF (Sec. 3.1-3.3, 4 implementation, App. D.2).
- github.com/Boese0601/Dyadic-Interaction-Modeling, `code/config*.yaml` (cloned 2026-12-01).
