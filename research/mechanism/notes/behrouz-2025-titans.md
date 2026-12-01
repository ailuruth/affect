# Behrouz, Zhong & Mirrokni 2025: "Titans: Learning to Memorize at Test Time" (read in the original, 2026-12-01)

Citation: A. Behrouz, P. Zhong, V. Mirrokni. "Titans: Learning to Memorize at Test Time." arXiv:2501.00663v1 (31 Dec 2024). https://arxiv.org/abs/2501.00663

What I read: arXiv v1 PDF, text-extracted: §3.1–3.3 (long-term memory, surprise, forgetting, retrieval, parallelisation, persistent memory), §4.1–4.4 (MAC, MAG, MAL, details, Theorem 4.1), §5.1 setup, §5.4 BABILong text, §5.9 ablation text, App. C (LMM vs Gated DeltaNet / Longhorn). Not read: numerical tables in detail (extraction garbled), §5.2–5.8 text beyond fragments, other appendices. Note: later arXiv versions may differ; this note is v1.

## What it is (exact)
- **Neural long-term memory (LMM)** M_t, an MLP with L_M ≥ 1 layers (matrix-valued when L_M = 1), trained online in the inner loop.
- Keys/values (eq. 11): k_t = x_t W_K, v_t = x_t W_V. **Associative loss (eq. 12): ℓ(M_{t−1}; x_t) = ‖M_{t−1}(k_t) − v_t‖²₂.**
- Plain surprise update (eq. 8): M_t = M_{t−1} − θ_t ∇ℓ(M_{t−1}; x_t) ("surprise" := gradient of the loss).
- **Momentum surprise + forgetting (eqs. 13–14):**
  **M_t = (1 − α_t) M_{t−1} + S_t,  S_t = η_t S_{t−1} − θ_t ∇ℓ(M_{t−1}; x_t)**,
  α_t ∈ [0,1] forgetting gate (α → 0 keep, α → 1 clear all), η_t data-dependent "surprise decay" (past surprise), θ_t data-dependent weight on momentary surprise. All three are functions of x_t (or optionally of the chunk).
- Retrieval (eq. 15): y_t = M*(q_t), q_t = x_t W_Q, forward pass without weight update.
- Parallel form (eq. 16): mini-batch chunks of size b: M_t = β_t M_0 − Σ_{i≤t} θ_i (β_t/β_i) ∇ℓ(M_{t′}; x_i), β_i = Π_{j≤i}(1 − α_j), t′ = t − mod(t, b); momentum (eq. 18) S_t = η_t S_{t−1} − θ_t u_t computed by parallel scan.
- **Persistent memory (eq. 19):** N_p learnable input-independent tokens prepended (task knowledge, fixed at test time).
- Architectures: **MAC** (memory as context: retrieve h_t = M*_{t−1}(q_t) for segment S^(t), attend over [persistent ∥ h_t ∥ S^(t)], update memory with attention output y_t, output o_t = y_t ⊗ M*_t(y_t)); **MAG** (sliding-window attention branch ⊗ memory branch, normalised, nonlinear gate); **MAL** (memory layer then SWA); **LMM** alone. Details: SiLU on q, k, v; ℓ2-normalised q, k; 1-D depthwise conv after projections; residuals; output norm + gate.
- App. C (eqs. 32–33, matrix memory): M_t = diag(1 − α_t)M_t + S_t, S_t = diag(η_t)S_{t−1} − diag(θ_t)(M_{t−1}k_tᵀk_t − v_tᵀk_t) (as printed). Setting η_t = 0 recovers Gated DeltaNet (eq. 34: S_{t+1} = S_t(I − θ_t k_t k_tᵀ) + θ_t v_t k_tᵀ plus decay).

## Results and conditions
- **Theorem 4.1 (as stated, no proof in main text):** Transformers, diagonal linear recurrences and DeltaNet are limited to TC⁰ (citing Merrill et al. 2024); Titans can solve problems beyond TC⁰ (nonlinear inter-chunk recurrence). No stability, boundedness or convergence theorem is given for the memory update.
- Claimed: scales beyond 2M context in needle-in-haystack with higher accuracy than baselines; BABILong few-shot: Titans (MAC) beats Mamba-2.8B, RWKV-6-7B, RecurrentGemma-9B, Gemma-9B, Llama3.1-8B, GPT-4, GPT-4o-mini with far fewer parameters; also best in fine-tuning setting.
- Ablation (Table 5 text): all components help; "greatest contribution comes from weight decay [forgetting], momentum, convolution, and persistent memory, respectively"; deep memory > linear memory. MAC ≈ MAG on LM/reasoning, MAC significantly better on long-context NIAH; both > MAL.
- Models 170M–760M, 15B–30B FineWeb-Edu tokens (stated as preliminary in v1).

## Relevance to the internal-state design
- **Exactly an online optimiser on a stated objective:** (13)–(14) are SGD with momentum η_t and decoupled weight decay α_t on ℓ = ‖M(k) − v‖², with per-tick, input-dependent hyperparameters. For a learning-by-living affective memory this gives three interpretable knobs: θ_t = how strongly the present moment teaches (salience), η_t = how long a surprise keeps teaching after it happened (an affective "afterglow/aftershock" — explicitly motivated by events that stay memorable after the initial surprise), α_t = global forgetting (context change, sleep).
- **Momentum = persistence of surprise**, which is closer to how affect works than DeltaNet's momentary update: a shock keeps updating the memory for ~1/(1 − η) ticks.
- **Stability (my derivation, not in the paper):** for the matrix memory with fixed k, v and α = 0, the error e_t = M_t k − v along k obeys the heavy-ball recursion e_t = e_{t−1} + η(e_{t−1} − e_{t−2}) − θλ e_{t−1} with curvature λ = 2‖k‖² (loss without ½). Polyak's classical condition for this to converge is 0 ≤ η < 1 and 0 < θλ < 2(1 + η); for unit keys: θ < 1 + η. Directions orthogonal to k are untouched by the gradient and decay only through (1 − α_t), so a uniform bound needs α_t ≥ α_min > 0 (or decay on S via η < 1 and on M via α). For time-varying keys/gates a proof needs a joint Lyapunov function for (M, S); the paper provides none.
- **Persistent memory tokens** correspond to the nightly-consolidated slow knowledge (fixed during the day), long-term memory to the day-time fast weights, sliding-window attention to short-term memory: the MAC/MAG split is a ready template for a three-timescale affective state.
- Cost at 10 Hz: matrix LMM as Gated DeltaNet plus a momentum buffer (2× state memory); a 2-layer MLP memory with d = 64, hidden 256 costs ~3×(2·64·256) ≈ 100k MACs per head per tick including the backward pass — still trivial on M1 CPU.
- Limits: v1 results are preliminary; nonlinear deep memory has no guarantees; per-token gradients through an MLP need autograd or hand-derived backprop at runtime.

## Sources
- arXiv:2501.00663v1 PDF, https://arxiv.org/pdf/2501.00663 (downloaded 2026-12-01).
