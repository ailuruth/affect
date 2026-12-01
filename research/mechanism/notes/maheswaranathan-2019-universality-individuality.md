# Maheswaranathan, Williams, Golub, Ganguli & Sussillo 2019: "Universality and individuality in neural dynamics across large populations of recurrent networks" (read in the original, 2026-12-01)

Citation: N. Maheswaranathan, A. H. Williams, M. D. Golub, S. Ganguli, D. Sussillo. "Universality and individuality in neural dynamics across large populations of recurrent networks." NeurIPS 2019. arXiv:1907.08549v2 (4 Dec 2019). https://arxiv.org/abs/1907.08549

What I read: arXiv v2 PDF, text-extracted: abstract, §1, §2 (architectures, training, tasks, similarity measures), §3.1–3.3 (flip-flop, sine wave, context-dependent integration) and the figure captions. Not read closely: §3.4 (the SVCCA-vs-function dissociation), the appendices (equations, CKA comparison, loss histograms).

## What it is (exact)
- **Population.** 4 architectures (Vanilla, UGRNN, GRU, LSTM) × 2 activations (relu, tanh) × 3 widths (64, 128, 256) × 4 L2 strengths = 96 configurations, each tuned by random search and trained with 30 seeds: 2,880 networks per task.
- **Tasks.**
  - 3-bit flip-flop: inputs in {−1, 0, +1}; output k remembers the last non-zero input k; T = 100; flip probability 5 %.
  - Frequency-cued sine wave: static x ~ U(0,1); output sin(2πωt) with ω = 0.04x + 0.01.
  - Context-dependent integration (CDI): one-hot context selects which of K noisy streams N(µ, 1) to sum.
- **Geometry measures.** SVCCA (project onto PCs keeping ~95 % of variance, then CCA; distance = 1 − mean ρ) and CKA.
- **Topology measure.** Fixed points h*_i ≈ F(h*_i, x*), with x* holding only the *static* condition inputs (frequency, context) and time-varying inputs set to 0. Linearise: h_t ≈ h* + J(h*, x*)(h_{t−1} − h*).
- **Fixed-point graph (the key construction).**
  - Nodes are fixed points. Start 100 times "a small distance away" from each fixed point, run the dynamics, and record where it ends.
  - Edge weights are the transition probabilities. Stable points have only a self-loop; each unstable point has ≥2 outgoing edges to nearby stable points.
  - Dissimilarity between networks is the Euclidean distance between connectivity matrices. Nodes are ordered by readout value to avoid graph isomorphism. Networks with a non-modal number of fixed points (<10 %) are discarded.
  - Embed the distances with MDS.

## Results
- **Geometry is individual.** SVCCA/CKA distances cluster networks by architecture and by nonlinearity. In some cases trained and untrained networks of one type are more similar to each other than trained networks of different types.
- **Topology is universal.**
  - Flip-flop: every architecture encodes the 2³ outputs as 8 stable fixed points, with saddles of 1, 2 or 3 unstable dimensions routing activity to the right one. The fixed-point-graph MDS does not separate by architecture or activation.
  - Sine wave: one input-dependent fixed point per frequency, at the centre of each oscillation, with a pair of complex eigenvalues ("a mildly unstable oscillatory mode") whose angle tracks the commanded frequency. The match is good, with small systematic per-architecture offsets.
  - CDI: approximate line attractors (only skimmed).
- **Authors' conclusion:** "the underlying computational scaffold—the topological structure of fixed points, transitions between them, limit cycles, and linearized dynamics—often appears universal across all architectures."

## Relevance to the internal-state design
- **How to characterise emotion regions so the description survives retraining.** If emotion is a set of attractors and the transitions between them, the comparable object across seeds, architectures or agents is the *fixed-point graph*: nodes are stable states, saddles connect them, edges are basin-transition probabilities. The location and shape of the states (geometry) is not comparable. For the project this says: specify and test the internal state at the level of its attractor graph and linearised modes, not by representational similarity (CCA/CKA/RSA) to a reference.
- **A test for "affect emerged".** Train several seeds or architectures of the latent model. Extract fixed-point graphs under fixed need and partner conditions. Universal topology across seeds is evidence that the regions are forced by the task and body, not by the parameterisation.
- **Input-dependent fixed points are how a need could act.** In the sine task a static input moves the fixed point and changes its local modes. A need level held static is exactly such a condition input: the prediction is a family of fixed points indexed by need, with the restoring mode's eigenvalue changing with deprivation.
- **What it cannot express.** Topology is collected only under *static* inputs, and graphs with non-modal fixed-point counts are discarded. Continuous attractors (lines) and non-hyperbolic points are awkward for the graph measure. There is no energy: an attractor graph does not say how strongly each state pulls, only where trajectories go.

## Sources
- arXiv:1907.08549v2 PDF (read).
- Companions: maheswaranathan-2019-line-attractor-sentiment.md, smith-linderman-sussillo-2021-jslds.md; method origin sussillo-barak-2013-opening-the-black-box.md (not read).
- Related: ostrow-2023-dynamical-similarity-analysis.md and godara-2026-conjugacy-similarity-analysis.md (this folder) compare dynamics rather than geometry by other means.
