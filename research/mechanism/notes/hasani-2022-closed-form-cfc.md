# Hasani, Lechner, Amini, Liebenwein, Ray, Tschaikowski, Teschl & Rus 2022: "Closed-form Continuous-time Neural Networks" (read in the original, 2026-12-01)

Citation: R. Hasani, M. Lechner, A. Amini, L. Liebenwein, A. Ray, M. Tschaikowski, G. Teschl, D. Rus. "Closed-form continuous-time neural networks." Nature Machine Intelligence 4, 992–1003 (2022). arXiv:2106.13898v2 (2 Mar 2022). https://arxiv.org/abs/2106.13898

What I read: arXiv v2 PDF, text-extracted: derivation section (eq. 1–8, Theorem 1, Lemma 1 with sharpness), "From theory to practice" (eqs. 9–10, gradient fix, gating, backbone, handling of t), CfC variants, PhysioNet speed statement. Not read: Lemma 1 proof in Methods, most experiment tables, Algorithm 1 details.

## What it is (exact)
- LTC IVP (eq. 1): dx/dt = −(w_τ + f(x, I, θ)) x(t) + A f(x, I, θ).
- **Theorem 1 (approximate closed form):** one cell, scalar input, no self-connection: x(t) ≈ (x₀ − A) e^{−[w_τ + f(I(t), θ)] t} f(−I(t), θ) + A (eq. 2).
- Exact integral solution used in the proof (eq. 5), for dx/dt = −(w_τ + f(I))x + A(w_τ + f(I)) (an added symmetry assumption: the drive is A·(w_τ + f), not A·f): x(t) = (x(0) − A) e^{−w_τ t} e^{−∫₀ᵗ f(I(s))ds} + A. For piecewise-constant input (eq. 7) the integral is an exact sum.
- **CfC cell (eq. 10):** x(t) = σ(−f(x, I; θ_f) t) ⊙ g(x, I; θ_g) + [1 − σ(−f(x, I; θ_f) t)] ⊙ h(x, I; θ_h); f, g, h are heads on a shared backbone; σ is the logistic sigmoid replacing the exponential decay (better gradients). t is the elapsed time of the sample (time stamp) for irregular data, or sampled equidistantly in [a, b] otherwise.
- Variants: Cf-S (eq. 9, the direct closed form), CfC-noGate (without the 1 − σ branch), CfC (eq. 10), CfC-mmRNN (CfC as memory inside an LSTM-like mixed-memory RNN).

## Results and conditions
- **Lemma 1 (approximation error).** For Lipschitz, positive, monotonically increasing, bounded f and continuous I: with x̃(t) = (x(0) − A) e^{−(w_τ t + f(I(t)) t)} f(−I(t)) + A, **|x(t) − x̃(t)| ≤ |x(0) − A| e^{−w_τ t} for all t ≥ 0**; sharp: sup over inputs of (x − x̃)/c = e^{−w_τ t}, inf = e^{−w_τ t}(e^{−t} − 1), c = x(0) − A. Error decays exponentially since w_τ > 0.
- Exact solution (eq. 5) shows the LTC cell converges exponentially to A at a rate ≥ w_τ for any input (because f ≥ 0): |x(t) − A| ≤ |x(0) − A| e^{−w_τ t}.
- Speed: CfC variants "at least one order of magnitude faster" than ODE-based models (abstract: 1–5 orders of magnitude); PhysioNet: competitive AUC with 160× faster training than ODE-RNN, 220× faster than continuous latent models, ~3× faster than discretised gated RNNs on average.
- No stability/boundedness theorem for the CfC cell (eq. 10) itself is stated; it is motivated as an approximation of the bounded LTC.

## Relevance to the internal-state design
- **Bounded by construction (my derivation from eq. 10):** σ(·) ∈ (0, 1), so x(t) is a pointwise convex combination of g and h; if g and h have bounded outputs (e.g. tanh heads), |x_i(t)| ≤ max(|g_i|, |h_i|) ≤ 1 for any input, any t, any parameters. This is the simplest stable-by-construction continuous-time affect unit, but note CfC's state is recomputed from (x, I) each step through g and h, so stability of the recurrence x_{k+1} = CfC(x_k, I_k, Δt) beyond boundedness (e.g. contraction) requires Lipschitz bounds on g, h, f in x — not given.
- **Explicit elapsed-time handling:** the time gate σ(−f t) makes the cell's response depend on the real Δt between ticks — directly usable if the 10 Hz loop jitters or skips (M1 under load), without an ODE solver.
- **Exact LTC solution (eq. 5) is a clean affect-relaxation law:** deviation from the set point A decays as exp(−w_τ t − ∫f(I)) — baseline leak w_τ plus input-driven extra relaxation; a candidate closed-form "emotion decay" model with a provable exponential rate ≥ w_τ.
- Cost: one CfC step = backbone + three heads; for a 64-unit cell with a 128-unit backbone ≈ 50k MACs/tick — negligible.
- Limits: no associative memory or online-learning rule; Theorem 1 holds for a single neuron with scalar input and no self-connection, and the proof changes the drive term for symmetry.

## Sources
- arXiv:2106.13898v2 PDF, https://arxiv.org/pdf/2106.13898 (downloaded 2026-12-01).
