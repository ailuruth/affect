# Orvieto, Smith, Gu, Fernando, Gulcehre, Pascanu & De 2023: "Resurrecting Recurrent Neural Networks for Long Sequences" (read in the original, 2026-12-01)

Citation: A. Orvieto, S. L. Smith, A. Gu, A. Fernando, C. Gulcehre, R. Pascanu, S. De. "Resurrecting Recurrent Neural Networks for Long Sequences." ICML 2023. arXiv:2303.06349v1 (11 Mar 2023). https://arxiv.org/abs/2303.06349

What I read: arXiv v1 PDF, text-extracted: §1–5 in full, App. A (JAX pseudocode), D.2 (training details), E.1.2 (Koopman argument, skimmed), F.2 heading. Not read: App. B (related work), C (extra tables beyond Tb. 8), E.1.1 proof, E.2–E.3, F proofs.

## What it is (exact)
- Starting point, vanilla RNN (eq. 1): x_k = σ(A x_{k−1} + B u_k), y_k = C x_k + D u_k, x_0 = 0. Dropping σ gives the linear RNN; unrolled (eq. 4): x_k = Σ_{j=0}^{k−1} A^j B u_{k−j}.
- Diagonalisation: A = PΛP⁻¹ (complex, generic A is diagonalisable); learn (Λ, B̄ = P⁻¹B, C̄ = CP⁻¹, D) directly; output y_k = Re[C̄ x̄_k] + D u_k.
- **LRU recurrence (eq. 7):** x_k = Λ x_{k−1} + exp(γ^log) ⊙ (B u_k), with
  **λ_j = exp(−exp(ν_j^log) + i·exp(θ_j^log))**, ν^log, θ^log ∈ ℝ^N learned.
  Then |λ_j| = exp(−exp(ν_j^log)) ∈ (0, 1) for every real parameter value: stability holds by construction for all parameter values during training. |λ| → 1 as ν^log → −∞; |λ| → 0 as ν^log → +∞. The exp (rather than ReLU) is chosen "to increase granularity around |λ| = 1".
- **Normaliser:** γ_j^log initialised to log √(1 − |λ_j|²) (trainable, smaller LR; footnote: recomputing γ_j = √(1 − |λ_j|²) each step works similarly).
- **Ring initialisation (Lemma 3.2):** u₁, u₂ ~ U[0,1]; ν = −½ log(u₁(r_max² − r_min²) + r_min²), θ = 2π u₂ (or max_phase·u₂); then exp(−ν + iθ) is uniform on the annulus r_min ≤ |z| ≤ r_max. r_min = 0, r_max = 1 recovers the Glorot spectrum (Thm 3.1, strong circular law: N×N real Gaussian entries of variance 1/N → spectrum uniform on the unit disk as N → ∞).
- Phase init: [0, 2π] for most tasks; **[0, π/10] for PathX** (16k tokens), phase parametrised as θ = exp(θ^log).
- B, C Glorot complex (re/im separately, half variance). Architecture: 6 layers of Norm → LRU → GLU/MLP → skip. No weight decay and smaller LR on Λ, B, γ.
- Pseudocode (App. A) uses jax.lax.associative_scan with operator (a_i, bu_i)∘(a_j, bu_j) = (a_j a_i, a_j bu_i + bu_j).

## Results and conditions
- **Stability condition (§3.2.1):** for diagonal Λ, |x̄_{k,j}| = O(|λ_j|^k); "a sufficient condition to ensure stability (x_k does not explode) is |λ_j| < 1 for all j."
- **Prop. 3.3 (forward-pass blow-up).** Λ diagonal, eigenvalues uniform on ring r_min < r_max < 1, constant or white-noise input, Glorot B: E‖x_∞‖² = [1/(r_max² − r_min²)] · log[(1 − r_min²)/(1 − r_max²)] · E‖Bu‖². With r_min = r_max = r: E‖x_∞‖²/E‖Bu‖² → 1/(1 − r²). 1-D derivation (eq. 6): white noise, E|x_k|² = Σ_{i<k} |λ|^{2i} → 1/(1 − |λ|²). This is why γ = √(1 − |λ|²) gives unit stationary variance per mode.
- Discretisation reading (§4): ZOH x_k = exp(ΔÃ)x_{k−1} + (exp(ΔÃ) − I)Ã⁻¹B̃u_k; replacing the input multiplier by ΔB̃ matches S4D performance; the Δ in front of B is an implicit normaliser (|x| = O(Δ⁻¹) without it). Parameter sharing of Δ between A and B "not necessary". S4D-Lin with Δ = 1e−3 has |λ| ≈ 0.9995, phase in [0, π/8].
- Koopman claim (App. E.1.2, stated as conceptual, no quantitative theorem): any regular nonlinear dynamical system is representable by a linear RNN after a nonlinear reparametrisation of inputs (an MLP); the authors say a quantitative version would need further work.
- Numbers (LRA test accuracy, Tb. 1–3): tanh RNN sCIFAR 69.9, linear dense 72.2, complex diagonal 86.5, exp param 85.4, stable exp 87.2, + ring init 88.1, + γ norm (LRU) 89.0. LRU: ListOps 60.2, Text 89.4, Retrieval 89.9, PathFinder 95.1, PathX 94.2 (S4 paper 96.4, S5 paper 98.6). Without stability enforced, sCIFAR degrades once r_max > 0.9; with it r_max up to 0.99 helps. PathX needed both γ normalisation and small phase; neither alone sufficed. Diagonal linear RNN ~8× faster to train than dense ReLU RNN.

## Relevance to the internal-state design
- **Stable-by-construction slow state.** λ = exp(−exp(ν) + iθ) gives |λ| < 1 for every parameter value, so neither online nor nightly updates of ν, θ can make the linear core diverge. For a bounded input ‖u‖ ≤ U, |x_j| ≤ γ_j |B_j u| /(1 − |λ_j|) per mode (geometric series; my derivation from eq. 4, not stated in the paper), so the state is bounded uniformly in time; with γ_j = √(1 − |λ_j|²) the bound is √((1+|λ|)/(1−|λ|))·|B_j|U.
- **Interpretable timescales at 10 Hz.** Each mode's half-life is ln 2 / exp(ν^log) ticks. A ring init with r_min..r_max chosen as e.g. 0.9..0.9999 spans ~0.7 s to ~12 min half-lives at 10 Hz: a mixture of fast affect and slow mood channels in one diagonal state. Phase θ gives oscillatory modes (rhythm, turn alternation); restrict phase near 0 for slow mood.
- **Unit-variance normaliser** γ = √(1 − |λ|²) is a closed-form way to keep long-memory channels from dominating; reuse directly.
- **Lyapunov function:** V(x) = Σ_j |x_j|² satisfies V(Λx) ≤ max_j |λ_j|² V(x), i.e. the autonomous map is a contraction with rate max|λ_j| in the eigenbasis; input-to-state stable. Usable in a proof.
- Limits: time-invariant (Λ does not depend on input), so no input-gated forgetting/reset (see Mamba, Gated DeltaNet); not an associative memory; no online-learning rule (trained by BPTT/scan). Diagonal ⇒ no state tracking beyond what positive-real/complex diagonal allows (see grazzi-2024 note).
- Cost: per tick O(N·H) complex MACs for Bu plus O(N) for Λx; N = 256, H = 128 is ~65k complex MACs per layer, negligible on M1 CPU at 10 Hz.

## Sources
- arXiv:2303.06349v1 PDF, https://arxiv.org/pdf/2303.06349 (downloaded 2026-12-01; §1–5, App. A, D.2, E.1.2).
