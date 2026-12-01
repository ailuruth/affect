# Shin, Lee, Kim & Kim 2017: "Continual Learning with Deep Generative Replay" (read in the original, 2026-12-01)

H. Shin, J. K. Lee, J. Kim, J. Kim. "Continual Learning with Deep Generative Replay." *NIPS 2017* (Advances in Neural Information Processing Systems 30). arXiv:1705.08690v3 (12 Dec 2017). https://arxiv.org/abs/1705.08690. Read in full from the arXiv PDF via pdftotext (main text, Sections 1–5). The supplementary experimental details were not read.

## What it is / claims (exact)

- Idea: "Inspired by the generative nature of the hippocampus as a short-term memory system in primate brain, we propose the Deep Generative Replay, a novel framework with a cooperative dual model architecture consisting of a deep generative model ("generator") and a task solving model ("solver")."
- On the hippocampus as a generator (exact): "These properties suggest that the hippocampus is better paralleled with a generative model than a replay buffer."
- Definitions (exact):
  - "Definition 1 A task T_i is to optimize a model towards an objective on data distribution D_i".
  - "Definition 2 A scholar H is a tuple ⟨G, S⟩, where a generator G is a generative model that produces real-like samples and a solver S is a task solving model parameterized by θ."
- Full objective: "minimize the unbiased sum of losses among all tasks in the task sequence E_{(x,y)∼D}[L(S(x; θ), y)], where D is the entire data distribution".
- **Solver loss (Eq. 1, exact):** L_train(θ_i) = r E_{(x,y)∼D_i}[L(S(x; θ_i), y)] + (1 − r) E_{x′∼G_{i−1}}[L(S(x′; θ_i), S(x′; θ_{i−1}))], "where θ_i are network parameters of the i-th scholar and r is a ratio of mixing real data."
- **Test loss (Eq. 2):** L_test(θ_i) = r E_{D_i}[L(S(x; θ_i), y)] + (1 − r) E_{(x,y)∼D_past}[L(S(x; θ_i), y)], with D_past "a cumulative distribution of past data".
- Generator: "the new generator receives current task input x and replayed inputs x′ from previous tasks. Real and replayed samples are mixed at a ratio that depends on the desired importance of a new task compared to the older tasks. The generator learns to reconstruct cumulative input space". The generator is a WGAN-GP.
- **Equivalence claim (exact):** "The performance is therefore equivalent to joint training on accumulated real data as long as the generator recovers the input distribution." And: "training the networks with generative replay is equivalent to joint training on entire data when the generative model is optimal." Also: "the quality of the generative model is the only constraint of the task performance."
- Self-copy (exact): "training a single scholar model while referring to the recent copy of the network is equivalent to training a sequence of scholar models".

## Results and conditions

- Scholar-to-scholar transfer on MNIST (Table 1), each solver trained only from the previous scholar's generated data: 98.81% → 98.64% → 98.58% → 98.53% → 98.56%.
- Permuted MNIST: GR keeps old-task accuracy close to exact replay (ER, real past inputs labelled by the old solver). "Replaying random gaussian noises paired with recorded responses did not help".
- MNIST↔SVHN: GR "no worse than" ER on the old domain. LwF-GR greatly tempers LwF's forgetting.
- Class-incremental split MNIST (5 × 2 classes): only GR and ER come close to the upper bound. The generator's samples include "examples equally from encountered classes".
- Conditions: the equivalence to joint training holds only for an optimal generator. No theorem is given; it is a statement about the loss when G_{i−1} equals the past input distribution.

## Relevance to the internal-state design

- **What nightly generative replay converges to (our derivation from Eqs. 1–2, not the paper's).**
  - Suppose the generator is fitted each night to the mixture r·(today's inputs) + (1 − r)·(yesterday's generator). With a perfect generator, the replay distribution after day n is
    G_n = r Σ_{i=2}^{n} (1−r)^{n−i} D_i + (1−r)^{n−1} D_1,
    an exponentially recency-weighted mixture of all days, with memory length ≈ 1/r days.
  - With r_n = 1/n it becomes (1/n) Σ_i D_i, the uniform average of the lived distribution, which is the "joint training" limit the paper claims.
  - The solver, distilled on that mixture with targets from the previous solver, is then the minimiser of the expected loss under G_n.
  - So the mixing ratio *is* the design's forgetting law: constant r gives exponential forgetting at rate r per night and keeps plasticity; r_n = 1/n gives no forgetting, freezes at Robbins–Monro rate, and is the slow timescale in borkar-two-timescale-sa.md.
- **Online vs nightly split.** Online: the solver learns from the live stream (real D_i). Nightly: (i) refit the generator to real + replayed inputs; (ii) distill the solver on the r-mix. The generator is the only long-term store of raw experience, which matters for privacy, since no transcripts or face frames need to be kept.
- **Label problem.** Replayed targets come from the old solver S(x′; θ_{i−1}) (distillation). The design has no labels, but its "targets" (predicted partner response, own state) are self-generated, so the same trick applies: replay pseudo-experiences labelled by yesterday's model.
- **Limits:**
  - Errors compound across nights, since each generator learns from the previous generator. Table 1 shows a small loss over 5 generations on MNIST, while van de Ven 2020 (root note van-de-ven-2020-brain-inspired-replay.md) shows plain GR collapsing after about 15 permuted-MNIST tasks and on CIFAR-100.
  - A GAN on face/voice streams on an M1 is costly. Replaying in a learned latent space ("internal replay", van de Ven) is the practical variant.
  - No forgetting or plasticity guarantee beyond the "if the generator is optimal" equivalence.

## Sources
- arXiv:1705.08690v3 PDF via pdftotext, 2026-12-01.
