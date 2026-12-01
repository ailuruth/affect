# Wang, Shi & Fox 2025: "Test-time regression: a unifying framework for designing sequence models with associative memory" (read in the original, 2026-12-01)

Citation: K. A. Wang, J. Shi, E. B. Fox. "Test-time regression: a unifying framework for designing sequence models with associative memory." arXiv:2501.12352v3 (2 May 2025). https://arxiv.org/abs/2501.12352

What I read: the arXiv v3 PDF, text-extracted. I read §3 (the framework), §4 Vignettes 1–3 (linear least squares, weighted least squares and gating, first-order methods including SGD = DeltaNet, Longhorn, NLMS, L2 → Leaky LMS = Gated DeltaNet), the opening of Vignette 4 (softmax attention as nonparametric regression), §6 (the online regression experiment and MQAR), related work and the conclusion. Skimmed: the higher-order attention derivation (local polynomial regression). Not read: Appendix A proofs.

## What it is / protocol (exact)
- **Memorisation as regression (Eq. 8):** m_t ≈ argmin_{m∈𝓜} ½ Σ_{i=1}^{t} γ_i^(t) ‖v_i − m(k_i)‖². **Retrieval (Eq. 9):** y_t = m_t(q_t).
- "A test-time regression layer first memorizes a set of key-value pairs and then produces y_t by retrieving." Three design choices: **(1) the weights γ_i^(t) (relative importance of each association), (2) the function class 𝓜, (3) the minimisation algorithm.**
- **Vignette 1 (unweighted, linear, exact solution = one Newton step):** M_t = V_tᵀK_t(K_tᵀK_t)⁻¹.
  - Linear attention is the crude approximation K_tᵀK_t ≈ I: "a crude associative memory that ignores the covariance between the dimensions of the key vectors".
  - The sequential exact form is recursive least squares (RLS) via Woodbury.
  - **Output bound (Eq. 13):** ‖y_t‖ ≤ ‖q_t‖ Σ_i ‖v_i‖‖k_i‖ / λ_min(K_tᵀK_t). Dropping the covariance loses this self-normalisation, which is why linear attention needs output normalisation.
- **Vignette 2 (weighted):** geometrically decaying weights γ_i^(t) = Π_{j=i+1}^{t} γ_j. With the same crude approximation this gives M_t = γ_t M_{t−1} + v_t k_tᵀ (Eq. 16), exactly GLA/RetNet/Mamba-2/mLSTM. The paper's phrasing: "Our derivation of gating from weighted least squares provides a mathematical grounding for the forgetting heuristic".
- **Vignette 3 (first-order solvers of streaming least squares):**
  - One step of full-batch GD from zero gives linear attention (Eq. 24). Perfect preconditioning by the Hessian K_tᵀK_t gives the exact solution (Eq. 25).
  - **Single-example SGD initialised from M_{t−1}:** **M_t = M_{t−1}(I − β_t k_t k_tᵀ) + β_t v_t k_tᵀ** (Eq. 29) = DeltaNet = Widrow–Hoff = LMS. "the prevalence of the update across disciplines comes from the fact that the update rule is actually an SGD update."
  - TTT layers = SGD with a nonlinear regressor. DeltaProduct = several SGD steps per token.
  - **Longhorn** (Eq. 31) is SGD with step size β_t = δ_t/(1 + δ_t‖k_t‖²). As δ → ∞ this becomes **NLMS / Kaczmarz, β_t = 1/‖k_t‖²** (Eq. 33), which is "hyperparameter-free" and "has not been explored as a sequence layer".
  - **L2 regularisation (Eqs. 34–37):** M_t = (1 − β_t λ_t)M_{t−1} + β_t(v_t − M_{t−1}k_t)k_tᵀ = **Leaky LMS**. **Gated DeltaNet is an equivalent reparameterisation of it**, via (α_t, η_t, v′_t) = (1 − β_tλ_t, β_t/(1 − β_tλ_t), (1 − β_tλ_t)v_t). The authors note that "decoupling weight decay from the step size" (AdamW-style) may help.
- **Vignette 4:** softmax attention is Nadaraya–Watson (local constant) kernel regression. QK-norm is justified by it, and local linear (p = 1) regression gives a higher-order attention.
- **Learned in pretraining vs test time:** at test time the layer solves the regression over its own (k, v) stream within one forward pass. The projections producing k, v, q, the gates and the short convolutions are learned in pretraining. §6 stresses that "a well-designed model is only as effective as the data it" regresses on, i.e. how the key–value pairs are constructed.

## Results and conditions
- **Non-stationary online regression (§6, Fig. 2, no learned parameters):**
  - Keys come from a switching autoregressive process, D_k = 64, T = 256, with correlated noise Σ. Values v_t = k_{t+1}/‖k_{t+1}‖ and queries q_t = k_{t+1}, so the task is one-step-ahead forecasting.
  - The dynamics change regime after T/4.
  - "unweighted recursive least squares is unable to adapt to this change since it cannot discount datapoints from before the transition". Linear attention is worst. Nonparametric (softmax) regressors adapt fastest, and p = 1 is better than p = 0.
- **MQAR (§6):** one test-time regression layer plus one length-2 short convolution solves MQAR. Linear attention is perfect at P = 64 = d_model and fails at P = 128. Unweighted RLS solves it regardless of sequence length: "Memory capacity, not sequence length, limits model performance." No forgetting is needed because the map is stationary.
- **Stability statements:**
  - The output bound (Eq. 13).
  - Gating as weighted least squares.
  - Leaky LMS / L2 as the forget gate.
  - No new convergence theorem. The authors point to adaptive-filtering literature (Haykin) for LMS/RLS behaviour.

## Relevance to the internal-state design
- **This is the cleanest statement of what a fast-weight state model "learns by living":**
  - At every tick it solves a weighted regression of v (what follows, or what is felt) on k (what is perceived), over its history.
  - The weights γ_i^(t) are the forgetting horizon. Geometric γ gives an effective memory of ~1/(1 − γ) ticks; at 10 Hz, γ = 0.999 is ~100 s.
  - Months of retention therefore cannot come from a gated fast-weight layer alone. With γ close enough to 1 to span weeks (1 − γ ~ 10⁻⁷ at 10 Hz), plasticity is gone, as the RLS-without-decay failure in Fig. 2 shows. This is the stability–plasticity trade-off in one parameter, and it argues for a separate slow level.
- **Inherited stability theory (classical LMS facts, not from this paper):**
  - LMS/DeltaNet is mean-square stable for step sizes 0 < β‖k‖² < 2.
  - NLMS (β = 1/‖k‖²) is the projection that zeroes the current error exactly. With a relaxation factor μ ∈ (0, 2) it is stable for any key scale.
  - Leaky LMS adds a contraction (1 − βλ), which bounds W under bounded inputs.
  - These standard adaptive-filter results give the fast-weight layer a ready stability account if we stay with linear memory plus decay. For deep (MLP) memories no such account exists (see sun-2024-ttt-layers.md).
- **RLS vs SGD:** for a small state model on CPU, a d_k = 32–64 RLS memory (O(d²) per tick via Woodbury) is affordable. It is the exact second-order solution, so it retains old associations better at equal decay than SGD. Exponentially weighted RLS is the classical adaptive filter with a known tracking/misadjustment trade-off.
- **Evaluation idea (our proposal):** Fig. 2 is a template for a synthetic "regime switch" unit test of the state model.
  - Stream a person's behaviour with a planted change in their dynamics (e.g. a mood shift).
  - Plot one-step-ahead loss after the switch (adaptation speed).
  - Plot loss on held-out pre-switch data (retention).
  - This is the minimal version of the BWT/next-domain protocols in lopez-paz-ranzato-2017-gem-metrics.md and lin-2021-clear.md.

## Sources
- arXiv:2501.12352v3 PDF, https://arxiv.org/pdf/2501.12352 (downloaded and read 2026-12-01).
