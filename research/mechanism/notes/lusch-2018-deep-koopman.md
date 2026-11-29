# Lusch, Kutz & Brunton 2018: Deep learning for universal linear embeddings of nonlinear dynamics

Lusch, B., Kutz, J. N. & Brunton, S. L. "Deep learning for universal linear embeddings of nonlinear dynamics." *Nature Communications* 9:4950 (2018). arXiv:1712.09707v2 (13 Apr 2018). https://arxiv.org/abs/1712.09707

**What I read (2026-11-29):** the arXiv v2 PDF in full as extracted text: main text, the SI (model problems, dataset construction, explicit loss, architecture, training, results, eigenfunction figures) and Tables 1–4. Figures were read through their captions only.

## The exact object

**System.** Discrete-time dynamics x_{k+1} = F(x_k), with x ∈ ℝⁿ.

**Koopman operator.** K g ≜ g ∘ F, so K g(x_k) = g(x_{k+1}). It is linear and infinite-dimensional. An eigenfunction satisfies φ(x_{k+1}) = K φ(x_k) = λ φ(x_k).

**Network.** An autoencoder with encoder y = φ(x) ∈ ℝᵖ, decoder x = φ⁻¹(y), and a linear map K on the latent: y_{k+1} = K y_k.

**Loss (SI eq. 7).** L = α1 (L_recon + L_pred) + L_lin + α2 L_∞ + α3 ‖W‖²₂, with:
- L_recon = ‖x_1 − φ⁻¹(φ(x_1))‖_MSE;
- L_pred = (1/S_p) Σ_{m=1..S_p} ‖x_{m+1} − φ⁻¹(K^m φ(x_1))‖_MSE;
- L_lin = (1/(T−1)) Σ_m ‖φ(x_{m+1}) − K^m φ(x_1)‖_MSE;
- L_∞ penalises the worst point of reconstruction and one-step prediction.

S_p = 30 in every case.

**Continuous spectrum.** An auxiliary network Λ(y) outputs the eigenvalues as functions of the latent radius, and K is block-diagonal with Jordan blocks B(μ, ω) = exp(μΔt) [[cos ωΔt, −sin ωΔt], [sin ωΔt, cos ωΔt]].
- So K^m = K(λ_1) ⋯ K(λ_m): the operator varies with the state.
- A pendulum is then one conjugate eigenfunction pair, with a frequency that varies continuously. Without this, a high-dimensional harmonic expansion would be needed.

## Key results with numbers

- **Discrete-spectrum test system:** ẋ1 = μx1, ẋ2 = λ(x2 − x1²), with μ = −0.05 and λ = −1.
  - Recovered eigenvalues ≈ −0.0525 / −0.0494 and −0.9993 / −0.9984.
  - Eigenfunctions found: one linear, one quadratic. This matches the analytic pair y1 = x1, y2 = x2 − b x1².
- **Pendulum (continuous spectrum):** ω varies with the latent radius "from around −0.95 to −0.4" as energy increases. μ ≈ 0, as expected for a conservative system. The eigenfunction magnitude traces Hamiltonian level sets.
- **Cylinder-wake mean-field model:** frequency ≈ −1 throughout, while the damping μ changes sign across the limit cycle.
- **Test MSE (Table 4):** 1.5 × 10⁻⁷ (discrete), 1.1 × 10⁻⁷ (pendulum), 5.5 × 10⁻⁷ and 2.9 × 10⁻⁶ (fluid).
- **Data and compute (SI Table 1):**

  | case | training trajectories | trajectory length (steps) |
  |---|---|---|
  | discrete | 5,000 | 51 |
  | pendulum | 15,000 | 51 |
  | fluid 1 | 15,000 | 121 |
  | fluid 2 | 20,000 | 101 |

  Each case also has 5,000 validation and 5,000 test trajectories, drawn from random initial conditions that cover phase space. Training ran 2–6 h on a K80, with a random search over models.

## What it offers the engine

1. **A way to learn K_self from the agent's own trajectories.** The agent can produce unlimited self-data by babbling its own face in software. That data trains an encoder φ_self whose coordinates evolve linearly. Those coordinates are intrinsic to the agent's own body dynamics: eigenfunctions with eigenvalues (decay rate, frequency). That is the "own coordinate system" the brief asks for.
2. **Eigenvalues are coordinate-free invariants.** Decay rates and frequencies survive any change of coordinates (see `bollt-2018-matching-dynamical-systems-koopman.md`, Theorem 2). They are the only things a human face and the agent's face could share exactly, even if geometry and muscles differ. Matching "your 300 ms onset mode" to "my 300 ms onset mode" needs no labels.
3. **The state-dependent eigenvalue trick fits affect.** In the pendulum, frequency varies with energy along a single eigenfunction pair. An emotion-engine analogue: a small number of conjugate pairs whose rates depend on a slow variable (arousal, mood). That is a compact, interpretable state rather than a large harmonic expansion.
4. **For emotion forming in the state:** `foundations/sketches/dynamical-systems-mathematician.md` already places mood "along the slowest Koopman coordinates". This paper is a concrete learner for those coordinates.

## What it cannot do

- **It does not learn from little data.** 5,000–20,000 trajectories per system, covering phase space from random initial conditions, on noise-free ODEs. A partner gives hours of one noisy, non-autonomous trajectory. This is feasible for the self, not for the partner.
- **Autonomous, deterministic systems only.** No inputs, no noise, no hidden drive. A human face in conversation is driven by unobserved inner states and by the agent itself. The review (`brunton-2022-modern-koopman-theory.md`, §4.5.4, §6.1.2) gives the stochastic and controlled versions, but this paper does not test them.
- **Eigenfunctions are unique only up to scaling** (and, for repeated eigenvalues, up to mixing). The paper fixes scales implicitly through the decoder. Across two bodies, the scale of each matched mode is exactly what dynamics leave free (see the Bollt note).
- **Eigenfunctions may not exist.** "in some cases, eigenfunctions may not exist at all" (continuous spectrum). Mixing, noisy expression dynamics may have few true eigenfunctions to match.

## Relation to repo notes

- `chen-2018-neural-odes.md` and `hafner-2023-dreamerv3.md`: alternative learned self-dynamics models. Lusch adds the constraint that the latent evolve linearly, which yields a spectrum to match across bodies.
- `mastrogiuseppe-ostojic-2018-low-rank-rnn.md` and `nair-2023-vmhvl-line-attractor.md`: low-dimensional slow modes. Eigenvalues near 1 (line attractors) are exactly the slow Koopman modes this would identify.
- `foundations/sketches/dynamical-systems-mathematician.md`: supplies the learner for its "slowest Koopman coordinates".

## Verdict

**Adopt as the self-model learner** (K_self and its eigenfunctions from abundant self-data). It is not a partner model, because the data requirement is far beyond what a partner provides.
