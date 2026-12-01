# Smith, Warrington & Linderman 2023: "Simplified State Space Layers for Sequence Modeling" (read in the original, 2026-12-01)

Citation: J. T. H. Smith, A. Warrington, S. W. Linderman. "Simplified State Space Layers for Sequence Modeling." ICLR 2023. arXiv:2208.04933. https://arxiv.org/abs/2208.04933

What I read: arXiv PDF, text-extracted: abstract, §3.2–3.4 (diagonalised MIMO parametrisation, init, conjugate symmetry, recurrence, Prop. 1), §4.1–4.2 (Prop. 2, Corollary 1), §6.2–6.3 (resampling, irregular-interval pendulum). Not read: §2 background in full, appendices (proofs, ablations, hyperparameters beyond the Δ init line).

## What it is (exact)
- One **MIMO** linear SSM per layer (instead of S4's H independent SISO SSMs): dx/dt = A x + B u, y = C x + D u, x ∈ ℝ^P, u, y ∈ ℝ^H.
- **Diagonalised (eqs. 4–5):** A = VΛV⁻¹, x̃ = V⁻¹x, B̃ = V⁻¹B, C̃ = CV: dx̃/dt = Λx̃ + B̃u, y = C̃x̃ + Du.
- **ZOH discretisation (eq. 6):** Λ̄ = e^{ΛΔ}, B̄ = Λ⁻¹(Λ̄ − I)B̃, C̄ = C̃, D̄ = D; learnable B̃ ∈ ℂ^{P×H}, C̃ ∈ ℂ^{H×P}, diag(D) ∈ ℝ^H, diag(Λ) ∈ ℂ^P, **a vector of timescales Δ ∈ ℝ^P** (one per state; better than tied). Recurrence x̃_k = Λ̄ x̃_{k−1} + B̄ u_k computed by parallel scan.
- **Initialisation:** eigenvalues of the diagonalised HiPPO-N matrix (normal part of HiPPO-LegS; HiPPO-LegS itself "cannot be diagonalized stably"); optional block-diagonal with J HiPPO-N blocks; Δ initialised log-uniformly in [δ_min, δ_max] (Path-X used δ_min = 0.0001, δ_max = 0.1). Conjugate symmetry enforced (store half the eigenvalues) → real outputs, half the cost.
- **Irregular sampling:** supply a different Δ_t per step (time-varying Λ̄_t = e^{ΛΔ_t}); resampled data handled by rescaling Δ globally by the ratio of sampling rates.

## Results and conditions
- **Prop. 1.** With latent size P = O(H), S5 has the same order of runtime and memory as S4.
- **Prop. 2.** Under Assumptions 1–4 (H→H maps; all S4 SSMs share A and Δ; S5 uses the same A, P = N, B = [B^(1) | … | B^(H)]): S5's outputs equal a linear combination of the H S4 latent states, y_k = C_equiv x_k^(1:H), C_equiv = [C ⋯ C] — same state dynamics, different read-out.
- **Corollary 1** (extension of Gu et al. 2022 Thm 3): dx′/dt = A^Normal_LegS x′ + ½B_LegS u converges to dx/dt = A_LegS x + B_LegS u as N → ∞ (multi-input).
- Numbers: LRA average 87.4% (87.46 in table), Path-X 98.5% (98.58). Speech: applied zero-shot at 8 kHz after 16 kHz training by rescaling Δ. Pendulum regression with irregular samples: MSE ×10⁻³ 3.41 ± 0.27 vs CRU (own run) 3.94 ± 0.21, and 86× faster than CRU.
- Stability is not stated as a theorem in what I read; it follows from Re(λ) < 0 of the HiPPO-N init and Δ > 0 (|e^{λΔ}| = e^{Re(λ)Δ} < 1) — whether Re(λ) < 0 is enforced during training I did not find in the main text.

## Relevance to the internal-state design
- **Continuous-time, per-state timescales with exact irregular-tick handling:** x̃_k = e^{ΛΔ_k} x̃_{k−1} + Λ⁻¹(e^{ΛΔ_k} − I)B̃u_k is the exact solution for piecewise-constant input over an interval Δ_k. If the 10 Hz loop jitters or the agent sleeps for hours, plugging the real Δ_k gives the correct decay — a principled answer to "how much should mood have relaxed while nobody talked".
- **Stable-by-construction condition:** |λ̄_j| = e^{Re(λ_j)Δ_j} < 1 iff Re(λ_j) < 0 and Δ_j > 0; parametrise Re(λ) = −exp(·) or −softplus(·) (as LRU does) to make it hold for all parameter values. Bounded-input bounded-state then follows per mode with |x̃_j| ≤ |B̄_j u|_max /(1 − e^{Re(λ_j)Δ_min}) for regular ticks (my derivation).
- MIMO state (shared across channels) rather than independent per-channel SSMs: a single P-dimensional affective state that all input features drive — natural for a compact "core affect" vector whose modes are interpretable as (decay rate, oscillation frequency) pairs.
- Cost at 10 Hz: P = 64 complex states, H = 128: B̄u (P·H) + C̃x̃ (H·P) ≈ 16k complex MACs per layer per tick. Trivial.
- Limits: linear time-invariant dynamics (no input-dependent forgetting unless Δ is made input-dependent, which is Mamba's step); no associative memory or online rule.

## Sources
- arXiv:2208.04933 PDF, https://arxiv.org/pdf/2208.04933 (downloaded 2026-12-01).
