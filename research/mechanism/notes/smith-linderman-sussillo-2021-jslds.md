# Smith, Linderman & Sussillo 2021: "Reverse engineering recurrent neural networks with Jacobian switching linear dynamical systems" (read in the original, 2026-12-01)

Citation: J. T. H. Smith, S. W. Linderman, D. Sussillo. "Reverse engineering recurrent neural networks with Jacobian switching linear dynamical systems." NeurIPS 2021. arXiv:2111.01256v1 (1 Nov 2021). https://arxiv.org/abs/2111.01256

What I read: arXiv v1 PDF, text-extracted: abstract, §1–3 in full (review of fixed-point reverse engineering and SLDS, the JSLDS model, the co-training loss), §4 setup and the reported numbers for the 3-bit memory and context-dependent integration tasks. Not read: the LFADS / monkey reaching application in detail, the appendices.

## What it is (exact)
- **Standard method (their Eq. 1).** Fixed/slow points by minimising L(h) = ‖h − F(h, u*; θ)‖₂², then linearising. Justified locally by Hartman–Grobman for hyperbolic points.
- **Three problems they name:** a separate post-hoc optimisation is needed; it is ambiguous which fixed point to linearise around at a given state; and simulating with linearisations accumulates error, forcing one-step-ahead evaluation.
- **JSLDS: a second state a_t that switches linearisations of the RNN itself** (Eq. 5):
  a_t − e*_t = ∂F/∂h(e*_t, u*; θ)(a_{t−1} − e*_t) + ∂F/∂u(e*_t, u*; θ)(u_t − u*),
  with the expansion point produced by a learned **expansion network** e*_t = E(a_{t−1}; φ) (Eq. 6), a 2-layer MLP. The Jacobians share θ with the RNN.
- **Co-training loss** (Eqs. 7–9):
  - L = λ_RNN L_RNN + λ_JSLDS L_JSLDS + λ_e R_e + λ_a R_a.
  - Fixed-point regulariser R_e = ‖e*_t − F(e*_t, u*; θ)‖² and approximation regulariser R_a = ‖a_t − h_t‖².
  - All parameters are updated together by BPTT.
- **What it buys:** E is a learned map from *any state* to the fixed point that governs it. It generalises SLDS to "continuous manifolds of switching points" with shared parameters, and the number of switches is not a hyperparameter.

## Results
- **3-bit memory:** co-trained GRU learns 8 marginally stable fixed points. Mean relative error of the linearised description on held-out trials: standard linearisation 0.290 ± 0.021 (one-step-ahead only), JSLDS 0.036 ± 0.004 (full forward simulation). Co-training changes the fixed-point solution compared with a plain GRU.
- **Context-dependent integration:** two line attractors, one per context, with the top left eigenvector acting as the selection vector. Error 0.3854 ± 0.0378 (standard) vs 0.0091 ± 0.0004 (JSLDS).
- **Stated limit:** no stochastic formulation, unlike the standard SLDS.

## Relevance to the internal-state design
- **Regions become a learned function, not a post-hoc search.** E(state) → governing fixed point is exactly a *region assignment* over the latent. Each state is labelled by the attractor whose linearisation explains its local motion. Co-trained with the engine's latent dynamics, E would partition the state into basins (candidate emotion regions) and give, for each, a local linear system: decay rates, and which inputs (appraisals) move the state along which modes.
- **It shapes the dynamics.** R_e and R_a regularise the RNN toward solutions that are well described by switching linear systems around fixed points. That is a mild inductive bias toward "a few attractors with local linear behaviour", which is the qualitative shape wanted for emotion regions. It is also a risk: it may impose attractor structure rather than reveal it.
- **Satiation hook.** If a need input is part of u*, then E(a, u*) moves the governing fixed point with need level, and the Jacobian there gives the restoring rate. Satiation "as structure" would read as: the fixed point for the satiated condition coincides with the current state, so the local linear system has zero drive.
- **What it cannot express.** Deterministic. Expansion points only near fixed or slow points, so fast transients between regions are approximated, not characterised. It analyses whatever the RNN learned and does not supply needs or energies.

## Sources
- arXiv:2111.01256v1 PDF (read). Code (as stated): https://github.com/jimmysmith1919/JSLDS_public
- Companions: maheswaranathan-2019-line-attractor-sentiment.md, maheswaranathan-2019-universality-individuality.md, sussillo-barak-2013-opening-the-black-box.md (not read), calhoun-2019-glm-hmm-internal-states.md (discrete switching states in behaviour) (this folder).
