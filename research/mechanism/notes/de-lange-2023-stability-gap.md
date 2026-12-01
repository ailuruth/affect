# De Lange, van de Ven & Tuytelaars 2023: "Continual Evaluation for Lifelong Learning: Identifying the Stability Gap" (read in the original, 2026-12-01)

Citation: M. De Lange, G. M. van de Ven, T. Tuytelaars. "Continual Evaluation for Lifelong Learning: Identifying the Stability Gap." ICLR 2023. arXiv:2205.13452v2 (30 Mar 2023). https://arxiv.org/abs/2205.13452. Code: github.com/mattdl/ContinualEvaluation.

What I read: the arXiv v2 PDF, text-extracted (both raw and layout modes, the latter for the tables). I read §1–3 (framework and all metric definitions, Eqs. 1–7), §4 (setup, Table 1, task-similarity Table 2), §5 (gradient explanation for ER, GEM, distillation) and the App. D.1 paragraph on online CL. Not read: App. B feasibility details, other appendices.

## What it is / protocol (exact)
- **Continual evaluator:** configured by "i) the evaluation periodicity ρ_eval ... ii) the process to construct S_E; iii) the set of evaluation metrics". Standard practice is task-based evaluation, which evaluates only after each task. **Continual evaluation** evaluates every ρ_eval training iterations, down to ρ_eval = 1. A new evaluation task E_k is added for each training task T_k, using held-out data.
- Notation: A(E_k, f_t) = accuracy on evaluation task E_k of the model after overall iteration t; t_{|T_k|} = the iteration at the end of task k.
- **Stability metrics:**
  - FORG (Chaudhry 2018): (1/(k−1)) Σ_{i<k} [A(E_i, f_{t|T_i|}) − A(E_i, f_{t|T_k|})].
  - **min-ACC_{T_k} = (1/(k−1)) Σ_{i<k} min_n A(E_i, f_n), ∀ t_{|T_i|} < n ≤ t** (Eq. 2). This is the average absolute minimum accuracy on each previous task after it was learned.
  - **Windowed forgetting:** Δ_{t,E_i}^{w,−} = max_{m<n} (A(E_i, f_m) − A(E_i, f_n)), m, n ∈ [t − w + 1, t] (Eq. 3); WF_{t,E_i}^w = max_{n≤t} Δ_{n,E_i}^{w,−} (Eq. 4); WF^w = the mean over evaluation tasks. Instantiated as WF¹⁰ and WF¹⁰⁰. This one does not need task boundaries.
- **Plasticity metrics:**
  - Current-task accuracy A(E_k, f_t).
  - **Windowed plasticity WP^w** = (1/N) Σ_i max_n Δ_{n,E_i}^{w,+}, the maximal accuracy *increase* in a window (m > n).
- **Trade-off:** ACC_{T_k} = (1/k) Σ_{i≤k} A(E_i, f_{t|T_k|}) and **WC-ACC_t = (1/k) A(E_k, f_t) + (1 − 1/k) min-ACC_{T_k}** (Eq. 6), with the guarantee **WC-ACC_{t|T_k|} ≤ ACC_{T_k}** (Eq. 7).
- **Stability gap (definition):** "substantial forgetting upon starting to learn new tasks, except that this forgetting is temporary and followed by a phase of performance recovery." It is invisible to task-transition evaluation.

## Results and conditions
- Setup:
  - Class-incremental benchmarks: Split-MNIST (5 tasks), Split-CIFAR10 (5), Split-MiniImagenet (20). Domain-incremental: Mini-DomainNet (clipart, painting, real, sketch).
  - ρ_eval ∈ {1, 10, 10², 10³} with a 1k-sample subset per evaluation task.
  - SGD with momentum 0.9 and 10 epochs per task in the main results. ER hyperparameters grid-searched for best ACC.
- **Table 1 (ER, Split-MiniImagenet; standard ACC 32.9 ± 0.8, FORG 32.3 ± 1.0):**

  | ρ_eval | WC-ACC | min-ACC | WF¹⁰ | WF¹⁰⁰ | WP¹⁰ | WP¹⁰⁰ |
  |---|---|---|---|---|---|---|
  | 1 | 4.1 | 0.5 | 56.6 | 64.6 | 49.3 | 67.6 |
  | 10 | 5.0 | 1.4 | 60.9 | 63.0 | 65.3 | 68.1 |
  | 100 | 6.7 | 3.1 | 58.8 | 60.5 | 67.0 | 67.2 |
  | 1000 | 7.1 | 3.6 | 57.7 | 59.3 | 66.1 | 66.3 |

  "the standard metric ACC measured on task transitions is negligent to the stability gap". Coarser evaluation hides the drops.
- **Task similarity (Table 2, ER with a 1k buffer, Rotated-MNIST, 3 tasks):**
  - From φ = 10° to φ = 80°, ACC falls only 96.6 → 90.0 (−6.6), while **min-ACC falls 94.3 → 69.2 (−25.1)**.
  - FORG 0.7 → 9.8; WF¹⁰ 3.5 → 17.8.
  - "the stability gap increases significantly for larger distribution shifts".
- **Explanation (§5):** split ∇L = α∇L_plasticity + (1 − α)∇L_stability.
  - For ER, right after a task switch the replay loss is near its minimum, so ‖∇L_stability‖ ≈ 0. The plasticity gradient dominates and causes forgetting. Once the old loss rises, the stability gradient grows and drives relearning.
  - "stability is at least partially preserved by means of relearning".
  - GEM shows a *larger* gap than ER. Distillation (LwF) and regularisation (EWC, SI) also show it.
- The gap persists in online CL (single pass; App. D.1) and in a speech experiment.

## Relevance to the internal-state design
- **The single most important protocol for a model that learns while it is being used.** The agent is *always* being evaluated: every tick it lives through is also a tick where its state and behaviour matter. Task-boundary metrics (ACC, BWT) would hide a transient collapse at the start of each new session, a new day, or the person's change of mood.
  - For an affective agent a stability gap would look like losing its model of the person for minutes after a context change, then recovering. That is a user-visible failure.
- **Adopt (our protocol proposal):**
  - ρ_eval = every N ticks (e.g. every 30 s of lived time), evaluated on fixed held-out probes from each past session or week.
  - Report min-ACC, WC-ACC, WF¹⁰/WF¹⁰⁰ and WP¹⁰/WP¹⁰⁰ alongside GEM's ACC/BWT/FWT (lopez-paz-ranzato-2017-gem-metrics.md).
  - WF/WP need no task boundaries, which fits a continuous life stream where "sessions" and "days" are only nominal.
- **Predictions to test:**
  - (i) The gap should be largest when consecutive sessions are least similar (Table 2), e.g. a new conversational partner or a very different emotional context in the Seamless sequence.
  - (ii) Pure replay consolidation (ER-style) will not remove it, because the stability gradient is ≈ 0 exactly when it is needed. Mechanisms that act *before* interference may: GEM-style projection (but GEM had a larger gap here), parameter isolation between fast and slow levels, or a fast-weight level that absorbs the new session while the slow level is untouched until night (the CMS idea in behrouz-2025-nested-learning-hope.md).
  - A design where the slow state model never takes gradient steps during the day should show no daytime stability gap in slow-level probes by construction. That is a checkable claim.
- **Cost:** evaluation on 1k-sample subsets per task every ρ_eval steps. With weeks of sessions, subsample evaluation tasks (their App. B relaxations).

## Sources
- arXiv:2205.13452v2 PDF, https://arxiv.org/pdf/2205.13452 (downloaded and read 2026-12-01).
