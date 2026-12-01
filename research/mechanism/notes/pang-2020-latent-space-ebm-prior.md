# Pang, Han, Nijkamp, Zhu & Wu 2020: "Learning Latent Space Energy-Based Prior Model" (read in the original, 2026-12-01)

Citation: B. Pang, T. Han, E. Nijkamp, S.-C. Zhu, Y. N. Wu. "Learning Latent Space Energy-Based Prior Model." NeurIPS 2020. arXiv:2006.08205v2 (29 Oct 2020). https://arxiv.org/abs/2006.08205

What I read: the arXiv v2 PDF, text-extracted. All of §1–4 (model, maximum likelihood, short-run MCMC, Algorithm 1, theory of the perturbed objective, amortised variant, experiments, discussion), Appendix B (architectures, short-run hyperparameters), Appendix C (ablations) and Appendix D (the one-page PyTorch code). Not read closely: Appendix A (theoretical derivations).

## What it is (exact)
- **Model.** Latent z ∈ ℝ^d, observation x. Joint p_θ(x, z) = p_α(z) p_β(x|z) (Eq. 1).
- **Energy prior as an exponential tilt of a fixed reference** (Eq. 2):
  p_α(z) = (1/Z(α)) exp(f_α(z)) p₀(z), with p₀ = N(0, I), f_α a *small MLP* (the negative energy), Z(α) = E_{p₀}[exp f_α(z)].
  The authors call it "an energy-based correction or exponential tilting of the original prior".
- **Generator.** Images: x = g_β(z) + ε, ε ~ N(0, σ²I) (Eq. 3). Text: autoregressive LSTM conditioned on z (Eq. 4).
- **Learning gradient for the energy** (Eq. 7):
  δ_α(x) = E_{p_θ(z|x)}[∇_α f_α(z)] − E_{p_α(z)}[∇_α f_α(z)].
  The energy is pushed *down* (f up) where posteriors of real data sit and *up* where the current prior puts mass. "α is updated based on the difference between z inferred from empirical observation x, and z sampled from the current prior." Generator: δ_β(x) = E_{p_θ(z|x)}[∇_β log p_β(x|z)] (Eq. 8).
- **Sampling = Langevin dynamics in the latent** (Eq. 9, short-run):
  z₀ ~ p₀(z), z_{k+1} = z_k + s ∇_z log π(z_k) + √(2s) ε_k, k = 1..K,
  with π = p_α(z) (prior, "negative phase") or π = p_θ(z|x) (posterior, "positive phase"); ∇_z log p_α(z) = ∇_z f_α(z) − z (for the standard-normal reference). Always restarted from p₀ with fixed K and s.
- **What short-run learning optimises** (Eq. 12): at iteration t it follows the gradient of
  l̃_θ(x) = log p_θ(x) − KL(p̃_θt(z|x) ‖ p_θ(z|x)) + KL(p̃_αt(z) ‖ p_α(z)),
  where p̃ are the distributions produced by K Langevin steps. The first KL is the EM-like term; the second "serves to cancel the intractable log Z(α)". The fixed point is the estimating equation (15)–(16), a Robbins–Monro solution, which is MLE only if the short-run chains were exact.
- **Amortised variant** (Eq. 17): replace the posterior chain by an inference net q_φ(z|x) and the prior chain by a synthesis net q_ψ(z) (e.g. a flow); learn max_{θ,φ} min_ψ. Then p_α is "a critic of q_ψ". Not used in the experiments.
- **Sizes.** z is 100-d for SVHN/CelebA, 128-d for CIFAR-10, 32-d for text. Energy MLP: z → 200 → 200 → 1 with LeakyReLU(0.2). K₀ = 60 prior steps (s₀ = 0.4), K₁ = 20 posterior steps (s₁ = 0.1; 40 for CIFAR-10).

## Results
- **Image FID / reconstruction MSE (Table 1):** SVHN 29.44 / 0.008 (VAE 46.78 / 0.019; best baseline SRI L=5 35.23 / 0.011); CIFAR-10 70.15 / 0.020 (RAE 74.16, 2sVAE 72.90); CelebA-64 37.87 / 0.013 (RAE 40.95).
- **Text (Table 2):** lowest forward and reverse perplexity on SNLI, PTB and Yahoo (e.g. PTB FPPL 107.45 vs ≥145 for SA-VAE, FB-VAE, ARAE); NLL comparable to FB-VAE and ARAE.
- **The prior earns its keep (Table 8):** a fixed Gaussian prior gives FID 43.39 with the same generator, and still 39.50 with a generator 4× larger, against 29.44 with the latent EBM.
- **More MCMC steps help monotonically (Table 9).** K₀ 40→80: FID 31.49→28.32; K₁ 20→60: 29.44→26.13.
- **Long-run chains stay sane.** Trained with K₀ = 40, chains of 2,500 steps still decode to reasonable faces, with the energy fluctuating around a constant (Fig. 4); the authors contrast this with oversaturation of long-run chains in data-space EBMs. They expect learning "may form shallow local modes for p_α(z)".
- **Anomaly detection (Table 4):** MNIST held-out-digit AUPRC 0.336–0.630, best on all five digits vs VAE, MEG, BiGAN-σ, using log p_θ(x, z) of posterior samples as the score.
- **Cost:** about 4× slower than a VAE on images; no penalty on text.

## Relevance to the internal-state design
- **The cleanest recipe for "an energy over a learned latent".** The latent is learned by a generator; a small scalar network f_α on that latent is trained only by the positive/negative-phase contrast (Eq. 7). Nothing names the modes; they are wherever inferred states of real data concentrate. This is the minimal training rule if needs or affect are to be *structure in the latent* rather than named variables.
- **The energy gives a vector field for free.** ∇_z f_α(z) − z is the Langevin drift. An energy prior over the internal state is therefore already a gradient field: states slide toward high-f regions. A need could be an energy term f_need(z) whose gradient is the pull.
- **Satiation as structure: what this paper does and does not give.** At a mode of f_α the drift ∇f vanishes, so "the pull fades to zero at satiation" holds automatically if satiated states are energy minima. But here the minima are *where the data is*, not where the body is regulated. To make satiation a property of the landscape one would have to (a) condition the tilt on an interoceptive or need code, f_α(z, n), so that the minimum moves with deprivation; or (b) train the positive phase only on states labelled "regulated" (an empirical-Bayes set-point). Both are extensions, not in the paper.
- **Finding emotion regions.** Modes of p_α are the candidate regions; long-run Langevin from p₀ (Fig. 4) settles into them, and the energy trace shows when. Nothing here enumerates modes or their basins; for that, combine with fixed-point finding (see maheswaranathan-2019 notes) applied to the deterministic drift ∇f.
- **What it cannot express.** (1) Only a *density*: a conservative field ∇f, no rotation, so no cycles, no oscillation, no lingering trajectory that is not just noise around a mode. (2) No time and no dynamics of z itself; the chain is a sampler, not the agent's state evolution. (3) No action or control. (4) Short-run learning is not MLE: the learned energy is only meaningful *together with* the sampler (K, s, p₀), so its landscape away from the region the chains reach is unconstrained.

## Sources
- arXiv:2006.08205v2 PDF (read). Code page cited by the paper: https://bpucla.github.io/latent-space-ebm-prior-project/
- Successor read alongside: pang-wu-2021-symbol-vector-coupling-ebm.md (this folder).
- Related repo notes: ramsauer-2021-hopfield-is-all-you-need.md (another energy whose minima are stored patterns); keller-welling-2021-topographic-vae.md (structured latent prior without energy).
