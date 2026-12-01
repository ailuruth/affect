# Schwarzer, Anand, Goel, Hjelm, Courville & Bachman 2021: "Data-Efficient Reinforcement Learning with Self-Predictive Representations" (read in the original, 2026-12-01)

Citation: M. Schwarzer, A. Anand, R. Goel, R. D. Hjelm, A. Courville, P. Bachman. "Data-Efficient Reinforcement Learning with Self-Predictive Representations." ICLR 2021. arXiv:2007.05929v4. https://arxiv.org/abs/2007.05929. Code: https://github.com/mila-iqia/spr.

**What I read:** arXiv v4 PDF, text-extracted: abstract, Sec. 1-2 (method, transition model), Sec. 4 results, Sec. 5 analysis (target encoder, prediction depth, quadratic loss, projections), Table 3 hyperparameters, appendix wall-clock section. This is the BYOL-in-RL reference that TD-MPC2's joint-embedding loss cites by lineage. I did not read BYOL (Grill et al. 2020) itself.

## What it is (exact)
- **Online encoder** f_o: the Nature-DQN conv stack (32, 64, 64 channels) on 4 stacked 84×84 frames, giving a **64 × 7 × 7** feature map. The Q head is distributional Rainbow with 256 hidden units.
- **Target encoder** f_m: EMA of f_o with coefficient τ; no gradient.
- **Transition model** h: two 64-channel 3×3 convs with batchnorm on the 64×7×7 map, with a one-hot action appended at each location. It is rolled out **K = 5** steps.
- **Projection heads** g_o (the first layer of the Q head) and g_m (EMA), plus a linear predictor q on the online side.
- **Loss:** the negative cosine similarity between q(g_o(ẑ_{t+k})) and g_m(f_m(s_{t+k})), summed over k = 1..K and added to the RL loss with λ = 2. "Cosine similarity is linearly related to the 'normalized L2' loss used in BYOL." Optional augmentation: random shifts ±4 px and intensity.
- **Size:** the conv encoder has "only some 80,000 parameters out of a total of three to four million".
- **Compute:** one Atari game, 100K steps (400K frames, ~2 h of play): ~4.5 h with augmentation, ~3 h without, on a single P100.

## Results
- Atari 100k, 26 games, 10 seeds: **median human-normalised 0.415**, mean 0.704. Without augmentation: median 0.161 → 0.307 (SPR no-aug vs controlled Rainbow). Superhuman on 7 of 26 games.
- **Ablations (Sec. 5):**
  - No separate target (online encoder, no stop-gradient): median 0.278 vs 0.415.
  - τ = 0 is best *with* augmentation and τ = 0.99 without. The authors attribute the success of τ = 0, which fails in BYOL, to the RL loss providing "an additional gradient which discourages representational collapse".
  - Prediction depth helps up to roughly K = 5. The non-temporal variant (≈ BYOL as an auxiliary loss) is worse.
  - **Un-normalised L2 ("Quadratic SPR") "performs only slightly better than random"**, i.e. it collapses.
  - Removing the projections, so the loss acts on the 64×7×7 map, is worse.

## Relevance to the internal-state design
- **What latent it offers.** A latent shaped by "predict my own future latent K steps ahead under my actions" with a slowly moving target copy of myself. That is the design's self-predictive core in its simplest working form. It works with tiny data (2 h of play per game). Most usable fact: **the loss must be normalised (cosine) and needs a stop-gradient target, or the latent collapses**, and an extra task gradient (here RL) helps keep it from collapsing.
- **What it could not express.** No recurrence: the state is 4 stacked frames. The horizon is 5 steps. No partner, no affect. The latent is tied to Atari reward through the shared encoder.
- **Laptop cost.** Negligible (3-4 M params). The recipe, not the model, is what transfers.

## Sources
- arXiv:2007.05929v4 PDF: Sec. 2-2.3, 4, 5, Table 3, appendix "Wall clock times".
