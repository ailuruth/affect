# Deb, Ganesh & Bhatnagar 2025: "Multi Timescale Stochastic Approximation: Stability and Convergence" (read in the original, 2026-12-01)

R. Deb, S. Ganesh, S. Bhatnagar. "Multi Timescale Stochastic Approximation: Stability and Convergence." arXiv:2112.03515v3 [eess.SY], 15 Oct 2025. https://arxiv.org/abs/2112.03515. Read: abstract, Sections 1–3 (assumptions, Theorems 1–4, application summaries) and the proof sketch in Section 3.2. The full proofs in Section 4 and the RL applications in Section 5 were skimmed, not checked.

## What it is / claims (exact)

- Abstract: "This paper presents the first sufficient conditions that guarantee the stability and almost sure convergence of multi-timescale stochastic approximation (SA) iterates. It extends the existing results on one-timescale and two-timescale SA iterates to general N-timescale stochastic recursions, for any N ≥ 1, using the ordinary differential equation (ODE) method."
- Recursion (5): x^(j)_{n+1} = x^(j)_n + α^(j)_n (h^(j)(x^(1)_n, …, x^(N)_n) + M^(j)_{n+1}), j = 1…N.
- **Ordering convention:** j = 1 is the FASTEST scale, because the step-size ratio condition is α^(j)_n / α^(j−1)_n → 0.
- **Standard assumptions (exact):**
  - (A:1) "h^(j), 1 ≤ j ≤ N are Lipschitz continuous functions."
  - (A:2) The M^(j) are martingale differences with E[‖M^(i)_{n+1}‖² | F_n] ≤ K^(i)(1 + Σ_j ‖x^(j)_n‖²).
  - (A:3) "(i) α^(j)_n > 0, ∀n, Σ_n α^(j)_n = ∞ ... (ii) Σ_n Σ_j (α^(j)_n)² < ∞, (iii) α^(j)_n / α^(j−1)_n → 0".
- **Convergence conditions (C.N.i), paraphrased closely.** For each i < N, the i-th ODE, with all faster variables replaced by their nested equilibria and all slower variables frozen, has a globally asymptotically stable equilibrium λ^(i)(x^(i+1), …, x^(N)), Lipschitz. For i = N, the fully reduced slowest ODE has a GAS equilibrium x*.
- **Stability conditions (B.N.i), the Borkar–Meyn type scaled-ODE conditions.** Define h^(i)_c(·) = h^(i)(c·)/c, evaluated with faster variables at their scaled limiting equilibria, and require h^(i)_c → h^(i)_∞ uniformly on compacts as c → ∞. For i < N, the ODE ẋ^(i) = h^(i)_∞(x^(i), x^(i+1), …) has a unique GAS equilibrium λ^(i)_∞(·), Lipschitz, with λ^(i)_∞(0, …, 0) = 0. For i = N, "the origin in R^{d_N} is the unique globally asymptotically stable equilibrium".

## Results and conditions

- **Theorem 1 (exact form).** "Under the assumptions (A:1)-(A:3), (B.N.i)_{1≤i≤N} and (C.N.i)_{1≤i≤N}": x^(N)_n → x^(N)_*, and for each faster j, x^(j)_n → λ^(j:N−1)(x^(N)_*), the nested equilibrium. Convergence is almost sure.
- **Theorem 2:** the same conclusion if a.s. boundedness (B.N.N+1), sup_n Σ_j ‖x^(j)_n‖ < ∞, is assumed instead of the (B) conditions.
- **Theorem 3:** the (B) conditions imply that boundedness.
- **Theorem 4:** the same limit holds if each recursion carries an extra perturbation ε^(i)_n with Σ_i ε^(i)_n → 0.
- Applications in the paper: GTD with heavy-ball momentum as a 3-timescale scheme; off-policy actor–critic with baseline, actor and critic on separate scales, without projection; constrained average-reward actor–critic–dual. In each, the authors verify (A), (B) and (C).

## Relevance to the internal-state design

- **The design has at least three timescales, and this is the theorem that covers them:**
  - (1) the fastest: the inferred affective/partner state within an utterance or turn;
  - (2) online parameter learning during conversations;
  - (3) nightly consolidated parameters.
  - Possibly (4): a yet slower homeostatic set-point or temperament.
  - Theorem 1 gives the convergence target: the slowest variables go to x*, and every faster layer goes to its nested equilibrium evaluated at x*. "What learning by living converges to" is the zero of the slowest drift with all faster layers solved out.
- **Stability without projection.** The (B) conditions are checkable on the design's equations. Scale every variable by c, take c → ∞ (the "ODE at infinity"), and show that each scaled layer has a unique GAS equilibrium through the origin. For linear-plus-bounded-nonlinearity dynamics, such as leaky integrators with saturating inputs, the ODE at infinity is the linear part, so the condition reduces to Hurwitz-type checks layer by layer. That is a practical route to proving that the online/nightly iterates stay bounded.
- **Perturbations allowed.** Theorem 4 lets the design add vanishing perturbations, for example the bias from batching a day's updates into one nightly step, or approximate replay, without changing the limit, as long as they → 0.
- **Limits:**
  - Martingale (not Markov) noise as stated in (A:2). The applications assume i.i.d. samples from a stationary distribution, which the authors call "a restrictive" assumption.
  - Decreasing step sizes on every scale, so plasticity → 0 asymptotically. This conflicts with a partner who changes. It is a convergence statement about a stationary relationship, not about tracking.
  - A unique GAS equilibrium at every level is required. If the affect dynamics are deliberately multistable, these conditions fail, and one falls back on Borkar 2024's set-valued limits.

## Sources
- arXiv:2112.03515v3 PDF via pdftotext, 2026-12-01.
