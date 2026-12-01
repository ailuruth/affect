# Ramsauer, Schäfl, Lehner, Seidl, Widrich, Adler, Gruber, Holzleitner, Pavlović, Sandve, Greiff, Kreil, Kopp, Klambauer, Brandstetter & Hochreiter 2021: "Hopfield Networks is All You Need" (read in the original, 2026-12-01)

Citation: H. Ramsauer et al. "Hopfield Networks is All You Need." ICLR 2021. arXiv:2008.02217v3 (28 Apr 2021). https://arxiv.org/abs/2008.02217

What I read: arXiv v3 PDF, text-extracted: §1–2 in full (energy, update, Theorems 1–5, metastable states, attention equivalence), §3 opening, BERT operating-class analysis (§4), and the appendix passages on the Jacobian J = β Var_p[x] and contraction / Banach fixed-point arguments (Lemmas around A2, A5–A7). Not read: the full ~90-page appendix proofs, MIL / immune-repertoire / UCI experiment details.

## What it is (exact)
- Stored patterns X = (x₁, …, x_N) ∈ ℝ^{d×N}, M = max_i ‖x_i‖; state (query) ξ ∈ ℝ^d; lse(β, x) = β⁻¹ log Σ_i exp(β x_i) (convex).
- **Energy (eq. 2):** E(ξ) = −lse(β, Xᵀξ) + ½ ξᵀξ + β⁻¹ log N + ½ M². Bounds: **0 ≤ E ≤ 2M²** (Lemma A1). The quadratic term keeps ‖ξ‖ finite (needed for continuous states).
- **Update (eq. 3):** ξ^new = f(ξ) = X p = X softmax(β Xᵀ ξ).
- **Attention equivalence (eq. 10):** with X = Kᵀ = (YW_K)ᵀ, Ξ = Qᵀ = (RW_Q)ᵀ, β = 1/√d_k, and multiplying by W_V: Z = softmax(β Q Kᵀ) V — one Hopfield update is one transformer attention step.
- Jacobian (appendix): **J = ∂f/∂ξ = β X(diag(p) − ppᵀ)Xᵀ = β Var_p[x]** (covariance of the patterns under the softmax weights p).
- Separation of pattern i (eq. 5): Δ_i = x_iᵀx_i − max_{j≠i} x_iᵀx_j.

## Results and conditions
- **Thm 1 (global convergence).** The update (3) is the CCCP (concave–convex procedure) for E = (convex ½ξᵀξ) + (concave −lse); hence E(ξ^t) → E(ξ*) for a fixed point ξ*. **E is non-increasing along iterations** — an energy/Lyapunov function for the discrete map.
- **Thm 2.** E(ξ^t) → E* at some stationary point; ξ^{t+1} − ξ^t → 0; either the sequence converges or its limit set is a connected compact subset of stationary points with energy E*; if that set is finite, the sequence converges.
- **Def. 1 + Thm 3 (storage capacity).** Patterns i.i.d. on the sphere of radius M = K√(d−1), failure probability p: with probability 1 − p, **N ≥ √p · c^{(d−1)/4}** patterns can be stored (stored = a unique fixed point in a sphere S_i around x_i attracting all of S_i, spheres disjoint); c = b / W₀(exp(a + ln b)) with a = (2/(d−1))(1 + ln(2βK²p(d−1))), b = 2K⁴β/5 (as printed). Proven c ≥ 3.1546 for β = 1, K = 3, d = 20, p = 0.001; c ≥ 1.3718 for β = 1, K = 1, d = 75, p = 0.001. Exponential in d.
- **Thm 4 (one-step retrieval).** ‖f(ξ) − x_i*‖ ≤ ‖J^m‖₂ ‖ξ − x_i*‖ with ‖J^m‖₂ ≤ 2βNM²(N−1) exp(−β(Δ_i − 2 max{‖ξ − x_i‖, ‖x_i* − x_i‖}M)): exponentially small in separation.
- **Thm 5 (retrieval error).** ‖f(ξ) − x_i‖ ≤ 2(N−1) exp(−β(Δ_i − 2 max{‖ξ − x_i‖, ‖x_i* − x_i‖}M)) M; and if ‖x_i − x_i*‖, ‖x_i − ξ‖ ≤ 1/(2βM): ‖x_i − x_i*‖ ≤ 2e(N−1)M exp(−βΔ_i).
- **Contraction conditions (appendix):** ‖J‖₂ = β‖Var_p[x]‖₂ ≤ β m_max² (m_max = max_i ‖x_i − m_x‖, spread around the mean); **if β m_max² < 1, f is a contraction on compact sets and has a unique fixed point (Banach)**: the global-average fixed point. Near-uniform p and M ≤ 1/√(2β) also give ‖J‖₂ < 1. Around a well-separated pattern, f maps S_i into S_i and is a contraction there (Lemmas A5–A6), giving local fixed points.
- **Three regimes:** (a) no pattern separated → single global fixed point near the mean (p ≈ uniform); (b) a well-separated pattern → fixed point near it; (c) a group of mutually similar but jointly separated patterns → metastable state near their average.
- BERT heads classified by k = number of softmax entries summing to 0.90: class (I) very large metastable/global averaging abundant in lower layers; (II) large and (IV) small metastable states in middle layers; (III) medium in last layers.

## Relevance to the internal-state design
- **A proven energy function for an associative affective memory:** E(ξ) bounded in [0, 2M²], decreasing under ξ ← X softmax(βXᵀξ). If the agent's "current felt state" ξ settles by a few Hopfield iterations onto stored affective episodes X (keys = situations, values via W_V = appraisals), Thm 1 gives monotone energy descent per iteration and Thm 2 convergence to stationary points — directly reusable as a Lyapunov argument for the recall sub-step.
- **β is an interpretable mood/arousal knob with a sharp stability threshold:** β m_max² < 1 ⇒ unique global fixed point (diffuse, averaged recall: "general mood"); large β with separated patterns ⇒ episode-specific attractors; intermediate β ⇒ metastable states that average a cluster of similar episodes ("this feels like those times"). Contraction holds whenever β m_max² < 1, so a low-β regime is stable by construction.
- **Capacity:** exponential in d for random patterns on the sphere; at 10 Hz storing one episode per second for a day (~86k patterns) is far below the bound for d ≈ 64, but retrieval error depends on separation Δ_i, so embeddings must spread episodes (ℓ2-normalise, learn W_K).
- Online learning: the network itself has no learning rule; storage = appending a pattern to X (non-parametric, like a KV cache). Growth is linear in lived time, so it pairs with nightly consolidation (prune/merge into prototypes, or distil into fast weights such as Gated DeltaNet's S). TTT's Theorem 2 (sun-2024 note) states that attention is the Nadaraya–Watson learner, the same object.
- Cost at 10 Hz on CPU: one update = N·d (scores) + N·d (readout) MACs; N = 10⁵, d = 64 ≈ 13 M MACs per iteration, ~1–2 ms on M1 with BLAS; several iterations per tick still fine. Memory 10⁵·64·4 B = 25.6 MB.
- Limits: guarantees are for fixed X (static memory); storage theorem assumes random patterns on a sphere; convergence to saddle points is possible in principle (Thm 2).

## Sources
- arXiv:2008.02217v3 PDF, https://arxiv.org/pdf/2008.02217 (downloaded 2026-12-01).
