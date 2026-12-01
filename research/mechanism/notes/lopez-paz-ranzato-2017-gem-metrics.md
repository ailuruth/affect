# Lopez-Paz & Ranzato 2017: "Gradient Episodic Memory for Continual Learning" (read in the original, 2026-12-01)

Citation: D. Lopez-Paz, M. Ranzato. "Gradient Episodic Memory for Continual Learning." NIPS 2017. arXiv:1706.08840v6 (13 Sep 2022). https://arxiv.org/abs/1706.08840. Code: github.com/facebookresearch/GradientEpisodicMemory.

What I read: the arXiv v6 PDF, text-extracted. I read §1–2 (framework, training protocol, metrics, Eqs. 2–4), §3 (the GEM constraint and QP, Eqs. 6–11, Algorithm 1) and §4 (datasets, architectures, baselines, result text, Tables 2–3 text). Not read: Appendix A/B (grids, full R matrices).

## What it is / protocol (exact)
- **Continuum (Eq. 1):** (x_i, t_i, y_i), observed "once and one by one". t_i is a task descriptor. The stream is "locally iid": (x_i, y_i) ∼ P_{t_i}. The predictor f(x, t) can be queried at any time for past, current or future tasks.
- **Training protocol (exact):** the target is the "more human-like" setting where "i) the number of tasks is large, ii) the number of training examples per task is small, iii) the learner observes the examples concerning each task only once, and iv) we report metrics that measure both transfer and forgetting." The learner gets one example (or a small mini-batch) at a time and "never experiences the same example twice".
- **Evaluation matrix:** "After the model finishes learning about the task t_i, we evaluate its test performance on all T tasks", giving R ∈ ℝ^{T×T}, where R_{i,j} = test accuracy on task t_j after the last sample of t_i. b̄ = the vector of test accuracies at random initialisation.
- **Metrics (Eqs. 2–4, exact):**
  - **ACC = (1/T) Σ_{i=1}^{T} R_{T,i}**
  - **BWT = (1/(T−1)) Σ_{i=1}^{T−1} (R_{T,i} − R_{i,i})**. Negative means forgetting; "Large negative backward transfer is also known as (catastrophic) forgetting".
  - **FWT = (1/(T−1)) Σ_{i=2}^{T} (R_{i−1,i} − b̄_i)**
  - "If two models have similar ACC, the most preferable one is the one with larger BWT and FWT."
- **Learning curves:** "one can build a matrix R with more rows than tasks, by evaluating more often. In the extreme case, the number of rows could equal the number of continuum samples n." Each column is then a learning curve. This is the precursor of De Lange's continual evaluation.
- **GEM method:**
  - Episodic memory M_k holds the last m examples of each task.
  - Constraint (Eq. 6): minimise ℓ(f_θ(x, t), y) s.t. ℓ(f_θ, M_k) ≤ ℓ(f_θ^{t−1}, M_k) for all k < t.
  - Linearised (Eq. 7): ⟨g, g_k⟩ ≥ 0.
  - If violated, project to g̃ = argmin ½‖g − g̃‖² s.t. ⟨g̃, g_k⟩ ≥ 0 (Eq. 8), solved through a dual QP with t − 1 variables.
  - The design allows positive backward transfer, unlike distillation.

## Results and conditions
- Datasets: MNIST Permutations, MNIST Rotations (fixed angle per task, 0–180°), Incremental CIFAR-100 (disjoint 100/T classes per task, per-task linear head). T = 20 tasks; 1000 examples per task on MNIST, 2500 per task on CIFAR. One pass, SGD with mini-batch 10, hyperparameters grid-searched.
- Baselines: single, independent, multimodal, EWC, iCaRL.
- Claims:
  - "GEM minimizes backward transfer, while exhibiting negligible or positive forward transfer". There is "positive backward transfer in CIFAR100".
  - "significantly better than ... EWC, while spending less computation".
  - Multiple passes (Table 3, 5 epochs per task) "exacerbate the catastrophic forgetting problem" for memory-less methods.
  - GEM "matches the 'oracle performance upper-bound' ACC provided by iid learning" (single model trained on shuffled data from all tasks).
- Limitation stated: GEM must compute previous-task gradients at every step.

## Relevance to the internal-state design
- **Adopt the R matrix as the primary bookkeeping for "Seamless sessions in sequence" (our protocol proposal):**
  - Task t_i = one recorded session (or one simulated day) of the target person. The "task descriptor" is just the date/index, so this is domain-incremental (same outputs, shifting inputs).
  - R_{i,j} = held-out predictive performance on session j after the agent has lived through sessions 1…i, with its online fast weights and any consolidation that happened between them. Use a 70/30 within-session split for j ≤ i; see lin-2021-clear.md for the streaming alternative.
  - The performance measure must be "higher is better" and on a fixed scale. Options: per-tick negative NLL of the person's next facial/vocal features, or accuracy of a frozen affect probe on the latent state. If loss is used, report BWT with the sign flipped.
  - **b̄ for FWT should be the frozen Seamless-pretrained model, not random init.** Our FWT then measures how much living with the person helps on *their next* session beyond what pretraining gave. This is the personalisation gain. The deviation from GEM must be stated in reports.
- **Data constraints on this protocol (from research/seamless-interaction.md, not from GEM):**
  - Session order and dates are not released, so order must be randomised and metrics averaged over several orders (see mai-2022-online-continual-learning-survey.md).
  - Per person there is only ~1–7.5 h of data: V00 median 56 min, p90 209 min; V02 median 90 min, p90 454 min. That is enough for T ≈ 10–40 "tasks" of a few minutes each, not literal weeks.
  - Naturalistic participants meet up to 10 different partners, which gives natural task shifts.
  - Repeat partners exist (195 improvised actor pairs in V00, up to 12 sessions each), which supports the CW20-style revisit test (wolczyk-2021-continual-world.md).
  - The "weeks-to-months" scale has to be emulated by compressed time plus consolidation "nights" between groups of sessions. Reports must state this.
- **Rows more often than tasks:** evaluating every few minutes of lived time turns columns into learning and forgetting curves, the input needed for de-lange-2023-stability-gap.md worst-case metrics.
- **Controls GEM uses, which we should mirror:**
  - "single" without any CL machinery = naive online fine-tuning of the state model.
  - The iid oracle = offline joint training on all of the person's sessions, shuffled. It gives the upper bound on ACC.
  - "independent" ≈ per-session fast weights reset at session start (pure TTT with no persistence).
- **GEM as a consolidation mechanism:** the projection is cheap when the number of constraints is small. With one constraint per past *week* (episodic memory of a few minutes of each week's sessions), the nightly consolidation can project its update so that no past week's replay loss increases. This gives a stated (linearised) non-forgetting guarantee per update: ⟨g̃, g_k⟩ ≥ 0, so the first-order change of each ℓ_k is ≤ 0. It holds only to first order and only for the stored samples.

## Sources
- arXiv:1706.08840v6 PDF, https://arxiv.org/pdf/1706.08840 (downloaded and read 2026-12-01).
