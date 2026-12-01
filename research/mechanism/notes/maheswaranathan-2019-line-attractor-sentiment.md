# Maheswaranathan, Williams, Golub, Ganguli & Sussillo 2019: "Reverse engineering recurrent networks for sentiment classification reveals line attractor dynamics" (read in the original, 2026-12-01)

Citation: N. Maheswaranathan, A. H. Williams, M. D. Golub, S. Ganguli, D. Sussillo. "Reverse engineering recurrent networks for sentiment classification reveals line attractor dynamics." NeurIPS 2019. arXiv:1906.10720v2 (4 Dec 2019). https://arxiv.org/abs/1906.10720

What I read: arXiv v2 PDF, text-extracted: §1–5 in full, Appendix A figure captions (all architecture × dataset summaries), Appendix B (accuracies), Appendix C (time constants). Figures were read only through their captions.

## What it is (exact)
- **Setting.** h_{t+1} = F(h_t, x_t); LSTM, GRU, UGRNN and vanilla RNN, each trained on binary sentiment (Yelp 2015, IMDB, Stanford Sentiment Treebank). The best network per cell (by validation) is analysed.
- **Fixed points.** Minimise q = (1/N)‖h − F(h, 0)‖₂² over h from many starts "sampled randomly from the distribution of state activations explored by the trained network"; accept q < 10⁻⁸. About 500 fixed points per network.
- **Manifold coordinate.** PCA on visited states; locally linear embedding on the fixed points gives θ_i ∈ [−1, 1]; m is the principal direction of the fixed-point manifold.
- **Linearisation** around a fixed point h* with x* = 0 (Eqs. 1–2):
  Δh_t = J^rec Δh_{t−1} + J^inp x_t, with J^rec = ∂F/∂h, J^inp = ∂F/∂x at (h*, 0).
- **Eigen-decomposition of a non-normal J^rec = RΛL**, L = R⁻¹. Effect of input x_t after k steps (Eq. 3):
  (J^rec)^k J^inp x_t = Σ_a λ_a^k r_a ℓ_aᵀ J^inp x_t.
- **Time constant of a mode** (App. C): λ = e^{−1/τ}, τ = 1/|ln|λ||, in tokens.
- **Readouts of the mechanism.**
  - "Input projection" ℓ₁ᵀ J^inp x: how much word x moves the state along the slowest mode.
  - Alignment r₁ᵀ m: whether the slowest mode's right eigenvector lies along the fixed-point manifold.

## Results
- **Low dimension.** The top 2–3 PCs explain ~90 % of hidden-state variance after training; untrained networks are much higher-dimensional.
- **Line attractor.** The fixed points lie on an approximately 1-D manifold, aligned with the readout. Started from a random visited state with no input, the normalised speed ‖h_{t+1} − h_t‖/‖h_t‖ drops to ~0 within a few steps.
- **One slow mode.** At every fixed point nearly all modes are fast; one has |λ| ≈ 1 with τ ≈ 1,000 tokens, the next two ~100, against an average Yelp review of ~175 words.
- **Valence is integrated along the line.** Positive and negative words have input projections of opposite sign; neutral words are near zero. This holds at all fixed points. r₁ is aligned with m far above a random-vector null.
- **Linearisation is only locally faithful.** One-step relative error ~10 %. Run forward, errors accumulate and trajectories diverge. The linearised LSTM classifies much worse, whereas a directly trained linear model is only ~3 % worse than the LSTM.
- **Universality.** The same mechanism is seen in all four architectures on all three datasets. Exception: one vanilla RNN on Yelp has "an unstable oscillation". Accuracies (App. B), e.g. Yelp: bag-of-words 93.37 %, LSTM 95.05 %, GRU 95.84 %.
- **Authors' limit.** The mechanism "does not make use of word order". Something else must handle bigram negation ("not bad"), which they did not find.

## Relevance to the internal-state design
- **The procedure for finding emotion regions in a learned state.** It is concrete and cheap: speed minimisation from visited states → fixed/slow points → local Jacobians → modes, time constants and input projections. For the engine: run it on the trained latent dynamics with each input condition held static (partner present/absent, need level fixed) and read off stable points (candidate emotion attractors), saddles (decision boundaries between them) and slow manifolds (moods that integrate evidence).
- **Valence appears as a line attractor without being named.** A network trained only to classify sentiment builds a 1-D marginally stable manifold whose coordinate *is* accumulated valence. This is the strongest ML evidence that a valence-like axis emerges as a slow direction when the training signal requires integrating good/bad evidence over time. It matches the line-attractor notes already in research/ (nair-2023, mountoufaris-2024, vinograd-2024, liu-2024).
- **Satiation as structure: the contrast.** A line attractor *has no pull* along the line (λ ≈ 1): it remembers but does not regulate. A homeostatic need is the opposite: one stable point with |λ| < 1 along the need direction, its time constant setting how fast deprivation is relieved. The eigenvalue spectrum gives a direct test of whether a trained latent treats a quantity as *memory* (|λ| ≈ 1) or as *regulated* (|λ| < 1 toward a set point).
- **The input projection ℓ₁ᵀ J^inp x is an appraisal readout.** It measures which inputs move the state along the slow direction. That is the "what matters to it" signature without labels.
- **What it cannot express.** Analysis only, of a fixed trained network. The linearisation is not a usable model of the dynamics, because errors accumulate. A single scalar evidence variable and a supervised readout: no multiple attractors, no needs, no action.

## Sources
- arXiv:1906.10720v2 PDF (read).
- Companion: maheswaranathan-2019-universality-individuality.md; method origin sussillo-barak-2013-opening-the-black-box.md (not read); trained-in alternative smith-linderman-sussillo-2021-jslds.md (all this folder).
- Related: radford-2017-sentiment-neuron.md, tigges-2023-linear-sentiment-direction.md (this folder); mante-2013-selection-vector.md (research/).
