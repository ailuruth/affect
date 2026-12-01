# Tadros, Krishnan, Ramyaa & Bazhenov 2022: "Sleep-like unsupervised replay reduces catastrophic forgetting in artificial neural networks" (read in the original, 2026-12-01; via a summarising fetch tool only, see below)

T. Tadros, G. P. Krishnan, R. Ramyaa, M. Bazhenov. *Nature Communications* 13:7742, 2022. doi:10.1038/s41467-022-34938-7. PMC9755223. https://pmc.ncbi.nlm.nih.gov/articles/PMC9755223/

**Reading caveat.** Direct downloads were blocked: nature.com and ncbi.nlm.nih.gov returned 403 to curl, link.springer.com served a bot challenge, and par.nsf.gov returned 403. The PMC article was read through a fetch tool that returns a model-written summary with short verbatim quotes, in two passes (characters 0–100k, and 60k onward for Methods). The exact sleep increment/decrement values, thresholds and sleep duration were *not found in the article text*; the authors defer them to the code repository. Quotes below are those the tool returned verbatim. Everything else is summary-level and should be re-checked against the PDF before it is used in a proof or a parameter table.

## What it is / claims (exact where quoted)

- Abstract: "Artificial neural networks are known to suffer from catastrophic forgetting". "Sleep was implemented as off-line training with local unsupervised Hebbian plasticity rules and noisy input." In an incremental setting, sleep recovered tasks that had been forgotten.
- **Sleep Replay Consolidation (SRC), as summarised:**
  1. Convert the trained ReLU network to a spiking network: Heaviside activation, with per-layer weight scaling by the maximum activation from the last training round. Thresholds and scales "were determined using a genetic algorithm aimed at maximizing performance on the training set."
  2. Input: Poisson spikes per input element, with rate from that element's "mean rate calculated as a mean intensity of that input element" over past training. Only the mean input is stored, no examples.
  3. Run T_s steps ("duration of sleep") of spiking dynamics. Apply a local rule: "a weight is increased between two nodes when both pre- and post-synaptic nodes are activated"; "a weight is decreased between two nodes when the post-synaptic node is activated but the pre-synaptic node is not".
  4. Rescale the weights back, restore ReLU, and resume training.
  - No labels are used during sleep.
- Mechanistic claim (exact): "information about old tasks remains present in the synaptic weights and can be resurrected by offline processing." After sleep, class representations become decorrelated and sparser. In the second hidden layer, input to old-task neurons rose and input to newest-task neurons fell. Weights kept positive cosine similarity to single-task networks even where accuracy showed forgetting.

## Results and conditions (summary-level numbers, Tables 1–2)

- Incremental MNIST:
  - sequential 19.49%
  - SRC 48.47%
  - EWC 20.37%
  - OWM 77.04%
  - rehearsal with 0.75% of the data: 79.91%
  - rehearsal + SRC: 86.47%
- Incremental CIFAR-10: sequential 19.01%, SRC 44.55%, OWM 34.23%, rehearsal + SRC 58.24%. Convolutional layers were frozen.
- CUB-200, two tasks: sequential 5.32% / 95.41% → SRC 63.2% / 45.4%.
- Multimodal MNIST: sequential 47.18%, SRC 61.33%, EWC 74.55%, so EWC was better here.
- iCaRL on MNIST: K = 100 gives 65.5% → 78.1% with SRC; K = 200 gives 76.9% → 84.5%. SRC also saved about 2.8–3.7 epochs per task.
- Limits stated by the authors (exact): "Biological sleep is a complex phenomenon and our implementation of sleep replay is likely oversimplified." It is unclear whether SRC would help convolutional layers. SRC alone trails rehearsal and generative methods and is presented as a complement to rehearsal.

## Relevance to the internal-state design

- **A label-free, data-free nightly phase.** SRC needs only the network weights and the mean input statistics. No stored episodes, labels or generator are needed. That suits a privacy-preserving nightly consolidation on an M1 (cheap forward-only spiking passes and a local rule).
- **Fit for this design:**
  - As a *repair* step after a day of online learning that has over-weighted the latest partner state. It rebalances weights toward older tasks and decorrelates representations.
  - It does not replace rehearsal of the day's own episodes, which is still needed to consolidate *new* content. The best numbers are rehearsal + SRC.
- **Proof status:** none. SRC is a heuristic with GA-tuned thresholds, so it gives no convergence or forgetting guarantee. Within the SA framework it is an unmodelled nightly perturbation. If it is used, the design's proofs must treat it as a bounded, vanishing perturbation (Deb et al. Theorem 4), or treat the guarantees as holding for the gradient part only.
- **Caution:** the published gains are on small, frozen-feature MLP problems. The Hebbian "decrease when post fires without pre" rule is a sparsifying, decorrelating force, comparable in spirit to the effective-rank and dead-unit concerns of Dohare 2024. Whether it helps or hurts plasticity over months is untested.

## Sources
- https://pmc.ncbi.nlm.nih.gov/articles/PMC9755223/ through a summarising fetch tool, 2026-12-01.
- Not read verbatim: the Nature Communications PDF and the code repository's hyperparameters.
