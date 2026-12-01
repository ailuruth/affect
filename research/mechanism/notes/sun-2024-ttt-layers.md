# Sun, Li, Dalal, Xu, Vikram, Zhang, Dubois, Chen, Wang, Koyejo, Hashimoto & Guestrin 2024: "Learning to (Learn at Test Time): RNNs with Expressive Hidden States" (read in the original, 2026-12-01)

Citation: Y. Sun, X. Li, K. Dalal, J. Xu, A. Vikram, G. Zhang, Y. Dubois, X. Chen, X. Wang, S. Koyejo, T. Hashimoto, C. Guestrin. "Learning to (Learn at Test Time): RNNs with Expressive Hidden States." arXiv:2407.04620 (2024). https://arxiv.org/abs/2407.04620

What I read: arXiv PDF, text-extracted: §2.1–2.7 (TTT layer, outer loop, mini-batch TTT, dual form, Theorems 1–2, implementation details incl. learnable η and LN+residual in f), Table 1 ablation, §3.1 observations. Not read: §3.2+ long-context Books3 details, wall-clock section, appendices (dual form for MLP, Nadaraya–Watson details, recipe).

## What it is (exact)
- Hidden state = weights W_t of an inner model f. Output rule (eq. 1/5): z_t = f(θ_Q x_t; W_t). Update rule (eq. 2): **W_t = W_{t−1} − η ∇ℓ(W_{t−1}; x_t)**.
- **Self-supervised inner loss (eq. 4):** ℓ(W; x_t) = ‖f(θ_K x_t; W) − θ_V x_t‖² (multi-view reconstruction; θ_K, θ_V, θ_Q learned in the outer loop by next-token prediction, like K, V, Q projections).
- "Our W remembers inputs that produce large gradients – intuitively, inputs that make W learn a lot."
- **Mini-batch TTT (eq. 6):** W_t = W_{t−1} − η G_t, G_t = ∇ℓ(W_{t′}; x_t) with t′ = t − mod(t, b) (last step of previous mini-batch); b = 1 is online GD, b = T batch GD; b = 16 used throughout.
- **Dual form** (linear f, θ = I, first mini-batch): W_b = W_0 − 2η(W_0X − X)Xᵀ; Z = W_0X − 2ηΔ, Δ = (W_0X − X)·mask(XᵀX). >5× faster in JAX than primal.
- Instantiations: **TTT-Linear** f(x) = x + LN(Wx) (W square); **TTT-MLP** f(x) = x + LN(MLP(x)), 2 layers, hidden 4×, GELU. LN + residual in f "for better stability during TTT". Learnable W_0 ("significantly improves training stability"). **Learnable, input-dependent inner LR: η(x) = η_base σ(θ_lr · x)**, η_base = 1 (Linear), 0.1 (MLP). Mamba backbone (temporal conv before the layer).

## Results and conditions
- **Theorem 1.** f(x) = Wx, batch GD, η = ½, W_0 = 0 ⇒ the TTT layer equals linear attention: W_t = Σ_{s≤t}(θ_V x_s)(θ_K x_s)ᵀ, z_t = W_t θ_Q x_t.
- **Theorem 2.** With the nonparametric Nadaraya–Watson learner f(x; x_{1:t}) = Σ_s κ(x, x_s) y_s / Σ_s κ(x, x_s), y_s = θ_V x_s, κ(x, x′) ∝ exp((θ_K x)ᵀ θ_Q x′), the TTT layer equals softmax self-attention.
- Ablation (Table 1, 125M): from linear attention: improved implementation −0.68 ppl; TTT equivalence; + learnable W_0 +0.04; + LN and residual in f −1.22; **+ mini-batch TTT (b = 2048 → 16) −1.70 (largest)**; + learnable η −0.36; + Mamba backbone −0.90; final 11.09.
- Pile: at 2k context TTT-Linear ≈ Mamba ≈ Transformer; at 8k both TTT variants significantly better than Mamba; advantage over Mamba widens with context; Mamba stops improving after 16k on Books3, TTT keeps reducing perplexity.
- No stability or convergence theorem for the inner loop is given; stability is achieved empirically (LN, residual, learnable W_0, gated η).

## Relevance to the internal-state design
- **"Learning by living" stated as an exact online gradient step on a stated objective:** W_t = W_{t−1} − η(x_t)∇_W ‖f(θ_K x_t; W) − θ_V x_t‖². For an affective agent: θ_K x_t = what is perceived, θ_V x_t = the affective/interoceptive target to predict; W is a small model of "how situations feel", trained every tick at a rate the agent gates (η(x) is the same object as β_t in DeltaNet).
- With f linear and the squared loss (and without LN/residual), the online-GD step is exactly the DeltaNet update (W ← W − 2η(Wk − v)kᵀ), so DeltaNet's eigenvalue condition applies: stable iff 2η‖θ_K x‖² ∈ [0, 2] (my derivation, using the DeltaNet note). TTT-MLP/LN variants have no such guarantee; any stability proof would have to bound the inner step size by the inner loss's local smoothness (standard GD condition η < 2/L_smooth — not stated in the paper).
- **Mini-batch TTT as a timescale device:** at 10 Hz, b = 16 ≈ 1.6 s of experience per gradient step; the batch is a natural "moment".
- The learner abstraction (train/predict with internal storage, possibly optimizer state like Adam moments) lets the affective state carry momentum — which is what Titans adds explicitly.
- Cost: TTT-Linear per tick ≈ 3d² MACs per head (d = 64: ~12k); TTT-MLP ≈ 3·8d² — both fine on CPU at 10 Hz; memory = size of W (tens of kB).
- Limits: no decay/forgetting term (unlike Gated DeltaNet/Titans); inner objective is reconstruction, not an affect-specific target unless we design θ_V.

## Sources
- arXiv:2407.04620 PDF, https://arxiv.org/pdf/2407.04620 (downloaded 2026-12-01).
