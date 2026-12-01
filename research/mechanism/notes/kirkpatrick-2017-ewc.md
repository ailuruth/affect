# Kirkpatrick et al. 2017: "Overcoming catastrophic forgetting in neural networks" (read in the original, 2026-12-01)

J. Kirkpatrick, R. Pascanu, N. Rabinowitz, J. Veness, G. Desjardins, A. A. Rusu, K. Milan, J. Quan, T. Ramalho, A. Grabska-Barwinska, D. Hassabis, C. Clopath, D. Kumaran, R. Hadsell. *PNAS* 114(13):3521–3526, 2017. doi:10.1073/pnas.1611835114. arXiv:1612.00796. PMC5380101.

What I read:
- The arXiv v2 (25 Jan 2017) PDF in full, through pdftotext.
- The PNAS version on PMC through a fetch tool that returns a model-written summary, not raw text. That gave Eqs. 1–3 as published, short verbatim fragments, and a *paraphrased* account of the PNAS SI random-patterns analysis (Eqs. S1–S31). The PNAS SI equations themselves were not seen verbatim, so the SI numbers below are flagged as summary-level.
- pnas.org and Europe PMC were blocked (403).

**Overlap:** the repo already has /home/user/affect/research/ewc-si-2017-weight-importance.md (EWC + SI + Huszár 2018), read on 2026-11-25. This note adds the exact derivation in proof-ready form, the PNAS SI analytic result, and the timescale reading. It does not repeat the SI/Huszár material.

## What it is / claims (exact)

- Bayes (Eq. 1): log p(θ|D) = log p(D|θ) + log p(θ) − log p(D). Note: "log p(D|θ) is simply the negative of the loss function for the problem at hand −L(θ)."
- Split into independent D_A, D_B (Eq. 2): log p(θ|D) = log p(D_B|θ) + log p(θ|D_A) − log p(D_B). "All the information about task A must therefore have been absorbed into the posterior distribution p(θ|D_A)."
- Laplace step (exact): "following the work on the Laplace approximation by Mackay ..., we approximate the posterior as a Gaussian distribution with mean given by the parameters θ*_A and a diagonal precision given by the diagonal of the Fisher information matrix F. F has three key properties ...: (a) it is equivalent to the second derivative of the loss near a minimum, (b) it can be computed from first-order derivatives alone ..., and (c) it is guaranteed to be positive semi-definite."
- **Penalty (Eq. 3, exact): L(θ) = L_B(θ) + Σ_i (λ/2) F_i (θ_i − θ*_{A,i})²**, "where L_B(θ) is the loss for task B only, λ sets how important the old task is compared to the new one and i labels each parameter."
- More tasks: "This can be enforced either with two separate penalties, or as one by noting that the sum of two quadratic penalties is itself a quadratic penalty."
- The explicit Fisher formula is not written in the paper (confirmed in both versions). The penalty uses the diagonal Fisher at θ*_A.
- Bayesian reading (Discussion): "the network parameters are tempered by a prior which is the posterior distribution on the parameters given data from previous task(s). This enables fast learning rates on parameters that are poorly constrained by the previous tasks, and slow learning rates for those which are crucial."
- Self-diagnosed weakness: the diagonal Laplace point estimate "does constitute a significant weakness". Perturbing in the Fisher null-space hurt as much as Fisher-shaped perturbations, so "it is therefore likely that the chief limitation of the current implementation is that it under-estimates parameter uncertainty."
- Two memory timescales in the RL agent (exact): "over short time-scales, the experience replay mechanism allows learning in DQN to be based on the interleaved and uncorrelated experiences ... At longer time scales, know-how across tasks is consolidated by using EWC."
- Synapse interpretation (exact): "With EWC, three values have to be stored for each synapse: the weight itself, its variance and its mean." The authors tie early-phase LTP to the current weight and "late-phase ... or the consolidated phase" to the mean weight.

## Results and conditions

- Permuted MNIST (arXiv Table 1): 2 hidden layers of width 400–2000, learning rate 1e-3 to 1e-5, 20–100 epochs per task. Plain SGD forgets. Uniform L2 protects A but cannot learn B. EWC learns both.
- Fisher overlap is high in output-near layers even for very different input permutations, so representations are shared, not partitioned.
- Atari: 10 games out of a pool of 19; EWC multiplier λ = 400; the penalty is added only after a game has had 20M frames; the PNAS version (per summary) states the Fisher is computed from 100 minibatches at each task switch. Plain SGD "never learns to play more than one game"; total human-normalised score stays below 1 of a possible 10. EWC learns several games but stays below 10 separate DQNs. The task is inferred online by a forget-me-not HMM with switch rate α = 1/t.
- **PNAS SI random-patterns analysis (summary-level, not verbatim):**
  - Setup: a linear model with n = 1000 synapses stores random patterns one per step.
  - With the Fisher penalty, the effective weight on old patterns grows as λ_i = i/n, which "effectively lowers the learning rate over time". EWC is then a decreasing-step (≈1/t) learner, while plain gradient descent has a constant rate.
  - Gradient descent: SNR ≈ exp(−(t+1−i)/n)/(1 − exp(−t/n)), a power law for t ≪ n and exponential beyond.
  - EWC: SNR ≈ n/t for t ≪ n and n/(n+t) for t ≫ n.
  - EWC retains more memories near capacity (t ≈ n), but beyond capacity does *worse* than gradient descent, which the paper links to the "blackout catastrophe" of saturated Hopfield-like networks.

## Relevance to the internal-state design

- **EWC is the Laplace-filter form of nightly consolidation.** The recursive, single-penalty version (Huszár, see the root note) is approximate Bayesian filtering:
  - each night, set anchor θ* ← current consolidated parameters and precision F ← F_old + F_today;
  - the next day's online learning minimises L_today + Σ_i (λ/2) F_i(θ_i − θ*_i)².
  - Data needed: only gradients on the day's data (the diagonal Fisher from first-order derivatives), so it is cheap on an M1.
- **A convergence reading (ours).** With accumulated precision, the per-parameter effective step behaves like 1/(F_i·days), a Robbins–Monro schedule. The SI analysis makes this explicit (λ_i = i/n): EWC is the decreasing-step slow timescale of a two-timescale system (see borkar-two-timescale-sa.md). It inherits that theory's convergence and its freezing. The SI shows the freezing cost: beyond capacity, EWC degrades worse than constant-rate gradient descent.
  - Design consequence: accumulated Fisher needs a forgetting factor (decay F nightly), or a capacity bound, or months of one partner will saturate it. That converts EWC into a constant-effective-rate tracker with bounded memory, which is the Benna–Fusi trade-off (benna-fusi-2016-synaptic-consolidation.md).
- **Online vs nightly split.** The paper itself puts experience replay at the short timescale and EWC at the long one, the same split as CLS. For the design: online = gradient steps plus a small replay buffer of the current conversation; nightly = Fisher computation and anchor update.
- **Limits:**
  - Supervised and RL with task boundaries (Fisher at "task switch"). Living with one person has no task boundaries, so the night has to serve as the boundary.
  - The diagonal Fisher underestimates uncertainty (their own Fig. 4C).
  - The penalty protects parameters, not functions. van de Ven 2020 (root note van-de-ven-2020-brain-inspired-replay.md) shows parameter regularisation fails in class-incremental settings where replay succeeds.

## Sources
- arXiv:1612.00796v2 PDF, read in full (pdftotext), 2026-12-01.
- https://pmc.ncbi.nlm.nih.gov/articles/PMC5380101/ through a summarising fetch tool (PNAS Eqs. 1–3, Methods fragments, SI random-patterns summary), 2026-12-01.
