# Dohare et al. 2024: "Loss of plasticity in deep continual learning" (read in the original, 2026-12-01)

S. Dohare, J. F. Hernandez-Garcia, Q. Lan, P. Rahman, A. R. Mahmood, R. S. Sutton. *Nature* 632:768–774, 2024 (published 21 Aug 2024). doi:10.1038/s41586-024-07711-7. PMC11338828. Preprint: "Maintaining Plasticity in Deep Continual Learning", arXiv:2306.13812v3 (9 Apr 2024). Code: github.com/shibhansh/loss-of-plasticity.

What I read:
- The arXiv v3 PDF, through pdftotext: Sections 1–6, including Algorithm 1 and Eqs. 1–8.
- The Nature version on PMC, through a fetch tool that returns a model-written summary with short verbatim quotes. That covered only the first 100k of 158k characters, so part of Methods and the Extended Data were not seen.
- nature.com redirected to a login page, and Springer showed a bot challenge.
- Numbers below are tagged [arXiv] or [Nature].

## What it is / claims (exact)

- [Nature abstract]: "standard deep-learning methods gradually lose plasticity in continual-learning settings"; "Plasticity is maintained indefinitely only by algorithms that continually inject diversity into the network"; "sustained deep learning requires a random, non-gradient component to maintain variability and plasticity."
- [Nature]: "Loss of plasticity is different from catastrophic forgetting." [arXiv]: forgetting is a failure of stability; plasticity is "the ability to keep learning from new data".
- Cause (the core argument, exact) [arXiv §4]: "The only difference in the learning algorithm across time are the network weights ... the initial weight distribution must have some unique properties that make backpropagation plastic in the beginning."
- **Three correlates (exact)** [arXiv]: "loss of plasticity is correlated with an increasing weight magnitude, a decrease in the effective rank of the representation, and an increase in the fraction of dead units. Each of these correlates partially explains the loss of plasticity." [Nature]: units become "dormant, overcommitted and similar to each other". [Nature, per summary]: dropout worsened plasticity loss without matching these correlates, so other causes exist.
- **Effective rank (Eq. 1, exact):** for Φ ∈ R^{n×m} with singular values σ_k, p_k = σ_k/‖σ‖₁, erank(Φ) = exp{H(p_1, …, p_q)}, H = −Σ_k p_k log p_k.
- Weight growth and stochastic-approximation theory (exact) [arXiv]: "a steady increase in the magnitude of the weights could lead to divergence of the stochastic approximation algorithms used for training the network ... the convergence of descent algorithms, such as stochastic gradient descent, require gradients to remain bounded."
- **Continual backpropagation (CBP)** (exact) [arXiv]: "Every time step, a fraction of hidden units ρ, called replacement-rate, are reinitialized in every layer. When a new hidden unit is added, its outgoing weights are initialized to zero ... they are protected from a reinitialization for maturity threshold m number of updates."
- **Utility (Eqs. 3–8)** [arXiv]:
  - f_{l,i,t} = η f_{l,i,t−1} + (1−η) h_{l,i,t};
  - f̂ = f_{t−1}/(1 − η^{a_{l,i,t}});
  - y_{l,i,t} = |h_{l,i,t} − f̂_{l,i,t}| · Σ_k |w_{l,i,k,t}| / Σ_j |w_{l−1,j,i,t}|, i.e. mean-corrected contribution times "adaptation utility", the inverse of the input-weight magnitude;
  - u_{l,i,t} = η u_{l,i,t−1} + (1−η) y_{l,i,t};
  - û = u_{t−1}/(1 − η^{a}).
  - On removal, the unit's average contribution f̂·w is moved into the consumers' biases.
- **Algorithm 1 defaults (exact):** "step size α, replacement rate ρ, decay rate η, and maturity threshold m (e.g. 10⁻⁴, 10⁻⁴, 0.99, and 100)".
- Principle (exact) [arXiv]: "good continual learning algorithms should do similar computations at all times." [Nature]: CBP is "a form of variation and selection in the space of neuron-like units, combined with continuing gradient descent."

## Results and conditions

- Continual ImageNet [arXiv]: 2000 binary tasks, 600 train and 100 test images per class at 32×32, a 3-conv + 3-FC net, SGD with momentum 0.9, 250 epochs per task, heads reset per task, 30 runs. Accuracy fell "from 89% ... on an early task down to 77%, about the level of a linear network, on the 2000th task." For step 0.01, performance ended below the linear baseline. [Nature, summary]: early tasks reach up to 88%.
- Online Permuted MNIST [arXiv]: 3 × 2000 ReLU units. Up to 25% of units dead after 800 tasks at step 0.01. "Adam [25] and dropout [26], significantly exacerbate loss of plasticity, while ... L2 regularization ... and Shrink and Perturb ... substantially ease" it.
- CBP [arXiv]: "Among all the algorithms, only continual backpropagation has a non-degrading performance." It is stable over ρ ∈ {1e-6, 1e-5, 1e-4}; ρ = 1e-4 with 2000 units means one unit per layer every 5 examples. On Continual ImageNet, CBP's "classification accuracy on the 5000th task is better than on the first task."
- [Nature, summary]: class-incremental CIFAR-100: CBP 76.13% on all 100 classes, with ρ = 1e-5 and m = 1000. RL (Ant, PPO): standard PPO degrades; CBP + L2 keeps improving; m = 10000. η = 0.99. "Plasticity loss is often severe when learning continues for many tasks, but may not occur at all for small numbers of tasks."
- Mechanism of the remedies [arXiv]: "All algorithms that maintain a low weight magnitude reduced loss of plasticity." S&P and CBP also "inject randomness", which gives higher effective rank and fewer dead units. CBP does so "selectively".

## Relevance to the internal-state design

- **Online learning over months will lose plasticity unless designed against.** Living with one person is a single long non-stationary stream with thousands of "tasks" (days, moods, topics). The paper's data says plain SGD/Adam on a deep network becomes no better than linear. Any claim that learning by living "keeps learning" needs one of:
  - (a) weights kept small (L2 toward zero or toward the initial distribution; shrink-and-perturb);
  - (b) continual, selective reinitialisation of low-utility units (CBP: ρ ≈ 1e-5 to 1e-4 per step, maturity 100–10000 updates);
  - (c) a fixed or linear online learner on a slowly consolidated representation, so the online part cannot lose rank.
- **Online vs nightly placement (our proposal):**
  - CBP's utility bookkeeping (running averages of activation and weight magnitudes) is cheap and local, so it can run online.
  - The *replacement* decision fits naturally into nightly consolidation. There, a reset unit's function can be relearned by replay before the next day, which avoids an online drop in the middle of a conversation.
  - Moving f̂·w into the bias keeps the function nearly unchanged at reset.
- **Proof implications:**
  - Two-timescale SA convergence (borkar-two-timescale-sa.md) assumes Lipschitz drifts and bounded iterates. Weight growth is exactly the violation the paper names. L2 / weight decay gives a dissipative term, which helps prove the (B) stability conditions (deb-bhatnagar-2025-multi-timescale-sa.md).
  - CBP's random resets are not a Lipschitz drift. They can be modelled as a jump process or as vanishing perturbations only if ρ → 0, and ρ → 0 would give up plasticity in the limit. So "converges AND stays plastic" cannot be obtained from standard SA theorems with CBP as is. A stationary-distribution statement (as in Benna–Fusi) is the honest target.
- **Plasticity measure for the design's test suite:** effective rank of hidden representations (Eq. 1), fraction of dormant units, mean |w|, tracked across simulated months. Lyle 2023 warns these are not causal (lyle-2023-understanding-plasticity.md).
- **Limits:** supervised and RL benchmarks with discrete task changes. No replay-based consolidation was studied in combination with CBP. Results are empirical; nothing is proven.

## Sources
- arXiv:2306.13812v3 PDF via pdftotext, 2026-12-01.
- https://pmc.ncbi.nlm.nih.gov/articles/PMC11338828/ through a summarising fetch tool (first 100k characters), 2026-12-01.
