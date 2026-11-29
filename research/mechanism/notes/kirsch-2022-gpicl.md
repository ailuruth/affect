# Kirsch, Harrison, Sohl-Dickstein & Metz 2022: General-purpose in-context learning by meta-learning transformers (GPICL)

L. Kirsch, J. Harrison, J. Sohl-Dickstein, L. Metz. "General-Purpose In-Context Learning by Meta-Learning Transformers." arXiv 2212.04458v2 (9 Jan 2024).

**What I read (2026-11-29):** the arXiv v2 PDF via text extraction: the main text in full (§§1–6, Tables 1–2, all figure captions). **Not read:** Appendix A (longer contexts, the last transition, grokking, CLIP features, Figures 15–23). Figure values were read only where the text states them.

## The exact object

- **Task generation:** from one base dataset D̄ = {x̄_i, ȳ_i}, a task is D = {A x̄_i, ρ(ȳ_i)}, with a random projection A_ij ∼ N(0, 1/N_x) and a random label permutation ρ. The number of tasks K is the controlled variable.
- **Meta-objective (Eq. 2):** J(θ) = E_{D∼p(D)} Σ_j l( f_θ(D_{1:j−1}, x_j), y_j ), the loss on each query after every prefix of the support sequence.
- **Model:** a vanilla Transformer. Each token is [transformed x_i, one-hot y_{i−1}], and the model predicts y_i. At meta-test time there are no gradients: learning is the forward pass over the growing context.

## Key results (their numbers)

- **Phases with task count (Insight 3):** task memorisation, then task identification (gets better within a sequence, but only on seen tasks), then general learning-to-learn (gets better on unseen tasks and unseen datasets). "To transition to the learning-to-learn regime, we needed at least 2^13 = 8192 tasks." An MLP classifier fits linearly more tasks with more parameters and never generalises.
- **State, not parameters (Insight 4):** across LSTM, outer-product LSTM, VSML without symmetries and Transformers, the *accessible state size* predicts learning-to-learn performance. The parameter count does not.
- **Table 2** (meta-trained on augmented MNIST; prediction of the 100th example after 99): GPICL 73.70 % MNIST, 62.24 % Fashion-MNIST, 53.39 % KMNIST, 100 % Random, 19.40 % CIFAR-10, 14.58 % SVHN. VSML 79.04 / 68.49 / 54.69 / 100 / 24.09 / 17.45. LSTM 25.39 / 28.12 / 18.10 / 58.72 / 12.11 / 11.07. SGD 70.31 / 50.78 / 37.89 / 100 / 14.84 / 10.16. MAML 53.71 / 48.44 / 36.33 / 99.80 / 17.38 / 11.33.
- **Meta-optimisation:**
  - The meta-loss plateaus for a long time (about 35k steps in Fig. 6), while generalisation *worsens* inside the plateau, before the loss drops sharply.
  - Plateau length falls with batch size as a power law and rises with the number of tasks.
  - A smaller Adam ε, or sign-of-momentum updates, more than halve the plateau.
  - Biasing the task distribution (a fixed permutation for a fraction of each batch) removes the plateau: easy memorisation first, then generalisation.
- **Domain features:** with ImageNet ResNet features, about 45 % on CIFAR-10 after 100 examples, while still generalising across datasets.
- **Stated limit:** "learning algorithms often process millions of inputs before outputting the final model. In the current black-box setting, this is still difficult to achieve".

## What it offers here

- **What the affective state is.** Indirectly, a lot. If a black-box state learns-to-learn and its *state size* sets its capability, then a rich learned state that learns from one person is achievable without plastic weights. Emotion as structure in that state needs no separate weight-plasticity substrate. This weakens the claim that *plastic weights* are what is new.
- **Emotion as structure in a self-modifying system.** The phase picture is the useful part. A meta-trained learner can end up in one of three regimes: memorising, identifying tasks, or learning. For an engine trained on strangers, the middle regime has a plain meaning: **the agent recognises which kind of stranger he is**, a point in a population space learned offline, and does not *learn him*. That would make every "per-person" state a population type, the same failure L8/L15 describe for reading methods.
- **Learning by living from little data.** A sobering number: general in-context learning needed **≥ 8,192 distinct tasks** built by random projection, a much more diverse family than conversations. The Seamless corpus offers on the order of 20,000 strangers' conversations, so the task count is near the threshold, but their diversity is not of the same kind. The likely outcome is task identification. Context length is the other limit: the authors say millions of inputs are out of reach, while months of living with one person is that order of events.
- **Principle 6, L4, L12.** The in-context learner learns from whatever "label" sits in its tokens; here, the previous label. In the project, the token stream would hold his face, his words and the agent's own body. What counts as the learning target is set only by the outer loss. If the outer loss is self-prediction of own body and drives, the learner learns to predict itself. If it includes predicting his face, it learns him, with the copy and approval routes that follow (L4, L12). The learned algorithm offers no internal place where his face could be kept out of credit except the outer loss and the input typing.

## Limits

- The tasks are synthetic augmentations of image classification. The input-size and long-context limits are stated by the authors.
- Appendix not read, so the last-transition and grokking analyses are not used here.

## Relation to repo notes

- **xie-2021-icl-bayesian.md, hendel-2023-icl-task-vectors.md:** the "task identification" phase is the regime those notes describe for LLM in-context learning (a posterior over concepts already known; task vectors). GPICL shows when a model escapes it: enough task diversity and state.
- **kirsch-schmidhuber-2021-vsml.md:** VSML reaches better generalisation with an inductive bias (sharing, symmetries); GPICL gets close without one, given more tasks.
- **sun-2024-test-time-training-layers.md:** TTT's motivation (a fixed-size state limits long context) is GPICL's Insight 4 stated for language modelling.

## Verdict

**Watch (it sets the bar and names the failure regime).** It does not argue for plastic weights as the novel element; it argues that state size and task diversity decide. For the project, its task-identification regime is the predicted failure of any meta-learned "learning by living" trained on strangers.
