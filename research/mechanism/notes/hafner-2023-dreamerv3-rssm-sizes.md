# Hafner, Pasukonis, Ba & Lillicrap 2023: "Mastering Diverse Domains through World Models" (DreamerV3): RSSM sizes and compute (read in the original, 2026-12-01)

Citation: D. Hafner, J. Pasukonis, J. Ba, T. Lillicrap. "Mastering Diverse Domains through World Models." arXiv:2301.04104 (v2, Apr 2024); Nature 2025. https://arxiv.org/abs/2301.04104. Code: https://github.com/danijar/dreamerv3.

**What I read:** arXiv PDF, text-extracted: methods appendix sections "Networks", "Model sizes" (Table 3), "Benchmarks" (Table 2), Table 4 (hyperparameters), the Minecraft compute comparison. Also `dreamerv3/configs.yaml` from the GitHub repo (raw file, 2026-12-01), for the latent sizes the paper leaves out. The main text, objective and design implications are in `research/hafner-2023-dreamerv3.md`, whose author did **not** read the methods appendix; this note fills that gap only.

## What it is (exact)
- **RSSM state = (h_t, z_t).**
  - h_t is the deterministic recurrent state: a **GRU with block-diagonal recurrent weights, 8 blocks**, "to allow for a large number of memory units without quadratic increase in parameters and FLOPs". Its input is a linear embedding of z_t, a_t and h_t "to allow mixing between blocks".
  - z_t is the stochastic state: a vector of categorical latents, one-hot with straight-through gradients and 1 % unimix.
- **Size rule (Table 3).** Model dimension d = MLP hidden units. Recurrent units = 8d. CNN base channels = d/16. **Codes per latent = d/16.** "The number of hidden layers and number of latents is fixed across model sizes."

  | Params | d | recurrent units (paper) | codes per latent |
  |---|---|---|---|
  | 12 M | 256 | 1024 (paper; code: 2048) | 16 |
  | 25 M | 384 | 3072 | 24 |
  | 50 M | 512 | 4096 | 32 |
  | 100 M | 768 | 6144 | 48 |
  | 200 M | 1024 | 8192 | 64 |
  | 400 M | 1536 | 12288 | 96 |

  The 12 M row breaks the paper's own 8d rule; the repo config has `deter: 2048` for size12m. The paper does not give the *number* of latents. The repo default is `stoch: 32`. So the 200 M model's z_t is 32 categoricals × 64 classes (a 2,048-d one-hot vector with 32 active entries), and h_t is 8,192-d. A 1 M debug size also exists in the code (deter 512, hidden 64, 4 classes).
- **Other settings.** RMSNorm + SiLU; LaProp optimiser, lr 4e-5, AGC 0.3; batch 16 × length 64; replay 5 M; β_pred, β_dyn, β_rep = 1, 1, 0.1; free nats 1; imagination horizon 15 (Table 4; the main text states T = 16); return discount horizon 333 (γ ≈ 0.997).
- **Compute (Table 2), all on one A100 per agent:** Atari 57 tasks, 200 M frames, **8.9 GPU-days per task** at 200 M params. DMLab 2.9. ProcGen 16.1. Minecraft 7.7 (100 M steps). Atari100k 0.1 at 200 M params. Proprio and visual control 0.3 and 0.1 at 12 M params. Minecraft diamonds: "1 GPU for 9 days" vs VPT's "720 GPUs for 9 days" with human data.
- Images are encoded by stride-2 convs to 6×6 or 4×4; vectors by symlog + 3-layer MLPs; reward and continue heads are 1-layer MLPs.

## Results
- Performance rises monotonically from 12 M to 400 M parameters, and larger models need less environment interaction (Fig. 6). Main results: see hafner-2023-dreamerv3.md.

## Relevance to the internal-state design
- **The "hundreds to thousands of dims" state already exists here.** A 50-200 M DreamerV3 carries a 4,096-8,192-d recurrent state plus a 32×32-64 categorical code. The categorical part is literally a product of discrete regions. If affect is to appear as regions, this is a ready substrate: the 32 categoricals partition state space, and which code is active is inspectable.
- **Block-diagonal GRU** is the published trick for making a very wide recurrent state cheap (8 blocks, mixed only through the input embedding). It is directly reusable for an M1 Pro latent of thousands of dims.
- **What it could not express.** Reward is task-given. The recurrent state is reset per episode. Nothing in DreamerV3 models a second agent.
- **Laptop cost (estimate, mine).** Per step, inference needs encoder + GRU + posterior + actor. For the 50 M size, the block-diagonal GRU with 4,096 units in 8 blocks of 512 is about 8 × 3 × 512 × (512 + input) ≈ several M multiply-adds per step. That is far below real-time limits at 30 Hz on an M1 Pro. Training at Atari scale was ~9 A100-days per task.

## Sources
- arXiv:2301.04104 PDF: methods "Networks", "Model sizes" (Table 3), "Benchmarks" (Table 2), Table 4.
- https://raw.githubusercontent.com/danijar/dreamerv3/main/dreamerv3/configs.yaml (rssm defaults and size1m-size400m blocks), fetched 2026-12-01.
