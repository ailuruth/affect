# Behrouz, Li, Kacham, Daliri, Deng, Zhong, Razaviyayn & Mirrokni 2025: "Atlas: Learning to Optimally Memorize the Context at Test Time" (read in the original, 2026-12-01)

Citation: A. Behrouz, Z. Li, P. Kacham, M. Daliri, Y. Deng, P. Zhong, M. Razaviyayn, V. Mirrokni. "Atlas: Learning to Optimally Memorize the Context at Test Time." arXiv:2505.23735v1 (29 May 2025). https://arxiv.org/abs/2505.23735

What I read: the arXiv v1 PDF, text-extracted. I read §3.1–3.3 (capacity, the Omega rule, parallelisation), §5 (Atlas, Eqs. 32–43), and the §6 text (setup, BABILong, learnability, ablation, conclusion). I skimmed §4 (DeepTransformers / Dot). The numerical tables were garbled in extraction, so I quote only numbers that appear in the running text. Not read: the appendices beyond the setup paragraph.

## What it is / protocol (exact)
- The diagnosis (abstract): long-term recurrent memories fail at long context because of "(1) limited memory capacity ... (2) online nature of update, i.e., optimizing the memory only with respect to the last input; and (3) less expressive management of their fixed-size memory."
- **Capacity results (as stated, proofs in the appendix):**
  - Prop. 1: a matrix memory trained by GD on ‖M k − v‖² "can store the mapping of at most O(d_k) pairs ... with linearly independent keys".
  - Thm. 1: an MLP memory with L_M ≥ 2 layers stores at least O(d_k d_v) pairs, and at most O(d_k d_v Σ_i min_{j≥i} d_h^(j) d_h^(j+1)).
  - Prop. 2: with a polynomial feature map φ_p of degree ≤ p, a matrix memory stores at most O(d_k^p) pairs.
- **Polynomial feature map (Eq. 5):** exp(qᵀk) ≈ a₀ + a₁qᵀk + … + a_p(qᵀk)^p, with learnable a_i initialised at 1/i!. The paper also reads the a_i as "input feature gating".
- **Sliding-window objective (Eq. 8):** min_M Σ_{i=t−c+1}^{t} γ_i^(t) ℓ(M; k_i, v_i), where γ_i^(t) ∈ [0,1] are input-dependent "hard (direct) gates" on each past token in the window.
- **Omega rule (Eq. 9):** min_M Σ_{i=t−c+1}^{t} γ_i^(t) ‖M(k_i) − v_i‖². c = 1 gives the Delta rule (online); c = context length gives global least squares.
- **OmegaNet (Eqs. 10–11):** M_t = α_t M_{t−1} − ∇ Σ_{i=t−c+1}^{t} γ_i^(t) ‖M(φ(k_i)) − v_i‖², the "surprise of the context". For linear memory: M_t = (diag(α_t) − Σ_i γ_i^(t) φ(k_i)φ(k_i)ᵀ) M_{t−1} − Σ_i γ_i^(t) v_i φ(k_i)ᵀ, as printed.
- **Titans as a special case (Eqs. 12–13):** c = 1, γ = 1 and GD with momentum: M_t = α_t M_{t−1} + S_t, S_t = θ_t S_{t−1} − η_t ∇ℓ(M_{t−1}; k_t, v_t). The global linear case (Eq. 14) is von Oswald's Mesa layer.
- **Atlas update (Eqs. 32–33), Muon on the Omega objective:**
  **M_t = α_t M_{t−1} − η_t NewtonSchulz-k(S_t),  S_t = θ_t S_{t−1} + ∇ Σ_{i=t−c+1}^{t} γ_i^(t) ‖M(φ(k_i)) − v_i‖²**
  (φ is printed as φ* in Eq. 33). As k → ∞, NewtonSchulz-k(S) approaches "the nearest semi-orthogonal matrix" to S. The paper calls k "an internal test-time compute parameter".
- Parallel training (Eqs. 34–41): gradients are taken w.r.t. the last state of the previous chunk, M_{t′}. Momentum then becomes a linear recurrence, S_t = β_t S₀ − Θ ⊙ E ⊙ G, and Newton–Schulz is applied to every S_t in parallel.
- Memory module: a 2-layer residual MLP, M(x) = x + W₁σ(W₂x) (Eq. 42). Atlas++ uses a gated MLP, M(x) = x + W₁(σ(W₂x) ⊗ W₃x) (Eq. 43). Other parts: short convolution of size 4 after the q/k/v projections, "normalization on keys and queries to stabilize the training", and hybrids MAG/MAL with sliding-window attention.
- **Learned in pretraining vs at test time:** at test time only the memory parameters M (and S) change, through Eqs. 32–33. Everything else is trained in the outer loop by next-token prediction on FineWeb with a 4K training context: the projections, the convolutions, the gate networks that output α_t, θ_t, η_t, γ_i^(t), the polynomial coefficients a_i and the backbone.

## Results and conditions
- Setup: 340M/400M/790M/1.3B models on 15/15/30/100B tokens. Baseline numbers are copied from the Titans, Miras and Gated DeltaNet papers, so this is not a same-run comparison.
- Text claims:
  - Among non-hybrid models, Atlas and OmegaNet have the best perplexity and accuracy. They outperform Titans, which uses the same ℓ2 objective with c = 1. "Our models, alone without any attention, can outperform hybrid models."
  - BABILong (MAC architecture without persistent tokens, fine-tuned): Atlas is on par with Titans up to 1M tokens. At 10M, Titans drops and Atlas "maintains its performance and achieve[s] +80% accuracy".
  - In-context recall (SWDE, NQ, …): "Transformers still achieve the best results". Atlas is the best recurrent model.
  - Ablation (Table 6 text): gated MLP > MLP; MAG > MAL; "Polynomial mappings as well as deep memory are particularly important when we use context memorization (i.e., Omega rule)". Larger c is better, attributed to the γ gates pruning the context (Fig. 5).
- **Learnability experiment (§6.4, a direct test of online learning by a small MLP):**
  - An MLP is trained online with Adam, RMSprop or SGD on streams i_j → o_j of five kinds: low-rank linear, random MLP, attention + MLP, attention outputs, and sliding-window attention + MLP. d = 256.
  - Normalised loss ‖i_j − o_j‖²/‖o_j‖² falls below 1 in all settings.
  - Worst settings: those that require memorising inputs (3 and 5). Sliding-window (5) is worse than global attention (3), which the authors hypothesise is because "the learning algorithm is unable to make the model 'forget' old inputs".
- **Stability/forgetting:**
  - No convergence or boundedness theorem for the memory dynamics.
  - Forgetting is handled by α_t (weight decay) plus the per-token gates γ_i^(t). Stability is handled empirically (q/k normalisation, Muon).
  - The capacity propositions are the only formal content relevant to retention.

## Relevance to the internal-state design
- **Capacity is the binding constraint for weeks-to-months living.**
  - By Prop. 1, a d_k = 64 matrix fast-weight memory holds at most O(64) independent associations, and a 2-layer MLP memory holds O(d_k d_v)-ish.
  - Months of one person's sessions cannot sit in the fast weights as episodes. Anything persistent has to move to slower parameters (consolidation, see behrouz-2025-nested-learning-hope.md), or be compressed to regularities rather than episodes.
  - This is the quantitative reason the design needs a level above test-time training.
- **The Omega rule is a ready "moment" learner.**
  - Optimising over the last c ticks with learned gates γ_i^(t) means the state model learns from a gated window, e.g. the last 1–3 s of a dyadic exchange at 10 Hz, rather than from single frames.
  - The γ gates give a per-tick "this moment counts / does not count" signal. That is a natural place for salience or affect gating of what is learned (our proposal).
- **Muon as a stability device (our reading, not claimed in the paper):**
  - NewtonSchulz-k(S) has singular values near 1. Assume they are bounded by a constant c_NS, to be checked numerically for the k used. Then each step changes M by ‖ΔM‖₂ ≤ c_NS η_t (spectral norm), whatever the gradient magnitude. A burst of surprising input cannot produce an arbitrarily large weight jump.
  - With α_t ≤ α_max < 1 this gives the bound ‖M_t‖₂ ≤ α_max ‖M_{t−1}‖₂ + c_NS η_max, so ‖M‖₂ ≤ c_NS η_max/(1 − α_max) uniformly (my derivation).
  - That is a simple, provable bounded-state statement, which plain GD-with-momentum (Titans) lacks.
- **Evaluation implication:** Atlas's own evaluations (NIAH, BABILong, perplexity) measure retrieval within one long context. They do not measure retention after the context is gone, nor BWT across sessions. For learning by living, the GEM/De Lange protocols (lopez-paz-ranzato-2017-gem-metrics.md, de-lange-2023-stability-gap.md) must be added on top.
- Cost: Newton–Schulz-5 on a d × d momentum per update is ~5 × 3 d³ flops (d = 64: ~4 Mflop). Per chunk rather than per tick, this is fine on CPU at 10 Hz.

## Sources
- arXiv:2505.23735v1 PDF, https://arxiv.org/pdf/2505.23735 (downloaded and read 2026-12-01).
