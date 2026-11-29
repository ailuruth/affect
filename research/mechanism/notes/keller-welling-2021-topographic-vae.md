# Topographic VAEs learn Equivariant Capsules (Keller & Welling 2021)

Citation: T. A. Keller, M. Welling. "Topographic VAEs learn Equivariant Capsules." *NeurIPS* 2021. arXiv 2109.01394v2.

## What was read
The arXiv PDF, text extracted with pdftotext. **Read:** abstract, §1–§7 (introduction, related work, background, generative model, Topographic VAE, experiments, future work and limitations, conclusion). The two results tables came through the extraction as scrambled columns. I re-read them against the text's claims, and the numbers below are the ones I could assign with confidence. **Not read:** the appendices (§A–D: implementation of Roll, dataset details, the combined-transformation results in §B.4, extra traversals).

## The mathematical object
- **Topographic Product of Student's-t, built from Gaussians.**
  - A univariate Student's-t is T = Z / √(Σᵢ Uᵢ²), with Z and Uᵢ drawn from N(0,1).
  - Topography comes from letting *neighbouring* latents share their U variables: T = (Z − µ) / √(W U²). W is the adjacency matrix of a lattice, and µ is a learned location parameter.
  - Neighbours on the lattice then have correlated scales, or "energy".
  - Disjoint neighbourhoods give independent "capsules".
- **Shifting temporal coherence.**
  - T_l = (Z_l − µ) / √(W [U_{l+L}; …; U_{l−L}]), with W·[…] = Σ_δ W_δ Roll_δ(U_{l+δ}).
  - Each time offset δ uses a copy of U cyclically rolled by δ along the capsule. Variables at *shifted* positions are thereby correlated across time steps: cov(T²_{l,i}, T²_{l−1,i−1}) > 0.
  - Observed input transformations are thus encouraged to appear as rolls inside each capsule. That gives approximate equivariance, f(τ_ρ x) ≈ Roll(f(x)), learned without labels.
- **Training.** Standard variational inference on Z and U with an ELBO summed over the sequence.
- **Setup.**
  - 3-layer MLPs throughout.
  - MNIST: 18 circular capsules of 18 dimensions, transformed by colour, scale and orientation.
  - dSprites: 15 capsules of 15 dimensions, transformed by x position, y position, orientation and scale.
  - Without temporal coherence (L = 0): a single 2-D torus with a 5×5 neighbourhood, implemented as a 2-D convolution with cyclic padding. On MNIST the latent organises itself by class, width and style.

## Results (as far as the tables could be read)
- **dSprites.** TVAE with coherence window L ≥ S/3 (S = sequence length) reaches CapCorr = 1.0 on all four transformations, meaning capsule activations roll exactly as the input transforms. Baselines sit at roughly 0.1–0.5: the standard VAE, a VAE with non-shifting temporal coherence (BubbleVAE), and the TVAE with L = 0. CapCorr falls toward baseline as L shrinks.
- **MNIST.** The TVAE with shifting coherence and L = S/2 has the best log-likelihood among the models compared (about −186 to −187 nats) and the lowest equivariance error (Eeq ≈ 574). The standard VAE has Eeq ≈ 13,274.
- **Partial-sequence generalisation.** After encoding only 2/3 of a sequence, rolling the capsule decodes the rest "nearly perfectly".
- **Combined transformations.** Models trained only on single transformations can generate *combined* ones (e.g. colour and rotation together) from partial input. The authors call this "promising for data efficiency" but leave its study to future work. The supporting figures are in the unread §B.4.
- **Stated limits.**
  - The topography W must be specified a priori. The authors suggest learning W in future work.
  - The temporal coherence is non-causal: t₀ depends on future inputs.
  - The study is "inherently preliminary": sample complexity and invariance benefits are not measured.
  - Equivariance is approximate and has "no known formal guarantees".

## What it offers the engine
- **What the state is.** A learned latent whose units sit on a *fixed, innate lattice*, with dependence between neighbours as the only topographic prior. This is the ML counterpart of "an innate body sheet with learned patterns". The lattice could be the body mesh, with neighbourhoods defined anatomically.
- **How emotion could form in it.** Correlated energy among neighbours makes activity come in spatially coherent blobs, so patterns over the sheet emerge without labels. With shifting coherence, *regular transformations over time* (an expression unfolding, a bodily change propagating) become structured motion of activity across the sheet.
- **Learning from little data.** The useful result is that structure in the prior buys generalisation. Partial sequences complete, and single transformations compose into unseen combinations, *because of the lattice*, not because of more parameters. That is the concrete version of "composition and richness from the field's structure".
- **Reading the other.** Nothing in the paper concerns this. One could imagine a shared lattice, encoded once from the agent's own face and once from the partner's, but the paper offers no evidence for it.

## What it cannot do
- It is static VAE inference. No dynamics, no regulation, no body, no persistence.
- Rolls within a capsule need a cyclic transformation group. A body sheet has no such group, apart from the coarse left–right reflection (ℤ₂).
- The equivariance is not causal: it uses future frames.

## Relation to existing repo notes
- [cohen-welling-2016-group-equivariant-cnn.md](../../cohen-welling-2016-group-equivariant-cnn.md): equivariance built in, set against equivariance learned through a topographic prior.
- [lowe-2022-2023-complex-autoencoder-rotating-features.md](../../lowe-2022-2023-complex-autoencoder-rotating-features.md): another structured-latent scheme, in which grouping lives in the phase or orientation of activations rather than in their position on a lattice.
- [mordvintsev-2020-neural-cellular-automata.md](../../mordvintsev-2020-neural-cellular-automata.md): an NCA has a lattice plus learned *dynamics*. A TVAE has a lattice plus a learned *prior*. A body-field engine would need both.
