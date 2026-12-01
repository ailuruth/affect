# Wołczyk, Zając, Pascanu, Kuciński & Miłoś 2021: "Continual World: A Robotic Benchmark For Continual Reinforcement Learning" (read in the original, 2026-12-01)

Citation: M. Wołczyk, M. Zając, R. Pascanu, Ł. Kuciński, P. Miłoś. "Continual World: A Robotic Benchmark For Continual Reinforcement Learning." NeurIPS 2021. arXiv:2105.10919v3 (28 Oct 2021). https://arxiv.org/abs/2105.10919. The authors are from the PDF's first page (Jagiellonian University, DeepMind, Polish Academy of Sciences, …). The NeurIPS venue is from memory; the PDF header was not checked for it.

What I read: the arXiv PDF, text-extracted. I read §4.1 (metrics, exact), §4.2 (CW10/CW20, transfer matrix, the reference forward transfer RT), Table 1 (CW20 results, layout mode) and the discussion of PackNet, replay and the A→B→C interference triplets. Not read: the method appendices and most ablations.

## What it is / protocol (exact)
- **Setting:**
  - Meta-World Sawyer-arm tasks. CW10 is 10 ordered tasks; **CW20 = CW10 repeated twice**, which is recommended for final evaluation.
  - Each task is trained for Δ = 1M steps, for a total budget T = N·Δ = 20M.
  - Performance p_i(t) ∈ [0, 1] is the success rate under stochastic policies.
  - SAC with a separate output head per task. Task identity is known.
- **Metrics (exact, §4.1):**
  - **Average performance P(t) = (1/N) Σ_i p_i(t)**. P(T) is the tuning objective.
  - **Forward transfer:** the normalised area between the method's training curve and a single-task reference curve:
    **FT_i = (AUC_i − AUĈ_i)/(1 − AUĈ_i), AUC_i = (1/Δ) ∫_{(i−1)Δ}^{iΔ} p_i(t) dt, AUĈ_i = (1/Δ) ∫_0^Δ p̂_i(t) dt**, with FT = mean_i FT_i.
    - FT_i ≤ 1 and may be negative. Trivial tasks with AUĈ = 1 are excluded.
  - **Forgetting F_i = p_i(iΔ) − p_i(T)**, F = mean_i F_i. Negative F_i would be backward transfer, which they found negligible.
  - **Reference transfer RT = (1/N) Σ_{i≥2} max_{j<i} FT(t_j, t_i)**, from the pairwise transfer matrix. This is the transfer a learner should get by at least fine-tuning from the best previous task. RT = 0.46 for CW20.

## Results and conditions
- **CW20 (Table 1, 20 seeds, 90% CIs):**

  | Method | performance | forgetting | f. transfer |
  |---|---|---|---|
  | Fine-tuning | 0.05 | 0.73 | 0.20 |
  | L2 | 0.43 | 0.02 | −0.71 |
  | EWC | 0.60 | 0.02 | −0.17 |
  | MAS | 0.51 | 0.00 | −0.52 |
  | VCL | 0.48 | 0.01 | −0.49 |
  | PackNet | 0.80 | 0.00 | 0.19 |
  | Perfect Memory (replay) | 0.12 | 0.07 | −1.34 |

- Claims:
  - "many approaches can deal relatively well with catastrophic forgetting at the expense of ... forward transfer".
  - No method reaches RT. Even when the second ten tasks are repeats, there is no relearning boost.
  - In A → B → C triplets an interfering B reduces transfer to C even with CL methods.
  - "replay based methods (Perfect Memory and A-GEM) suffer from poor performance" in RL, unlike in supervised learning.
  - PackNet (parameter isolation) is best but needs task identity and a known sequence length.

## Relevance to the internal-state design
- **Main lesson for us:** regularisation that stops forgetting (L2, EWC, MAS) can *destroy forward transfer and plasticity*: FT −0.17 to −0.71. A design that proves stability by anchoring weights must also show it still learns new sessions fast. Report FT alongside BWT, or the stability claim is cheap.
- **Adopt the AUC-based forward transfer as the plasticity metric for each new session (our protocol proposal):**
  - For each target-person session i, compare the area under the within-session predictive-performance curve of (a) the agent that has lived sessions 1…i−1 with (b) a reference: a fresh copy of the Seamless-pretrained model adapting to session i alone.
  - FT_i > 0 means living helped. This is a learning-speed measure that the end-of-task R matrix (lopez-paz-ranzato-2017-gem-metrics.md) misses. It complements Dohare's plasticity correlates (dohare-2024-loss-of-plasticity.md).
- **Forgetting F_i = p_i(end of i) − p_i(T)** is the simplest end-of-life retention number, and is easy to report for each lived week.
- **Repeat-the-sequence test (CW20 idea):** replay the same early sessions again late in the lived sequence. A good continual learner should relearn them faster (positive FT on repeats). Continual World found no such boost for any method, so this is a sharp test of whether consolidation stores reusable knowledge.
- **RL caveat:** our state model is mostly trained self-supervised, so replay should behave as in supervised CL (helpful), not as in this RL benchmark. If any part of the agent is trained by RL (e.g. policies for expressive behaviour), the replay failure reported here applies to that part.

## Sources
- arXiv:2105.10919v3 PDF, https://arxiv.org/pdf/2105.10919 (downloaded and read 2026-12-01).
