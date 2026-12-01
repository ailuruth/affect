# Schlag, Irie & Schmidhuber 2021: "Linear Transformers Are Secretly Fast Weight Programmers" (read in the original, 2026-12-01)

Citation: I. Schlag, K. Irie, J. Schmidhuber. "Linear Transformers Are Secretly Fast Weight Programmers." ICML 2021. arXiv:2102.11174v3 (9 Jun 2021). https://arxiv.org/abs/2102.11174

What I read: arXiv v3 PDF, text-extracted: §3 (equivalence), §4 (capacity; delta update; normalisation), §5 (φ functions incl. DPFP), §6.1 (synthetic), §6.2–6.3 tables, App. A.2 (sum normalisation derivation), App. B (comparison with Peng et al. 2021 gated rule), App. C. Not read: §2 history in detail, App. D–F beyond captions.

## What it is (exact)
- **Linear attention = outer-product fast weights (eqs. 17–19):** k, v, q = W_k x, W_v x, W_q x; W^(i) = W^(i−1) + v^(i) ⊗ φ(k^(i)); z^(i) = z^(i−1) + φ(k^(i)); y^(i) = W^(i) φ(q^(i)) / (z^(i) · φ(q^(i))). Without softmax/φ: W^(i) = W^(i−1) + v^(i) ⊗ k^(i), y^(i) = W^(i) q^(i) (eqs. 10–11).
- **Delta-rule update (eqs. 20–25):**
  v̄^(i) = W^(i−1) φ(k^(i)) (retrieve current value at the key)
  β^(i) = σ(W_β x^(i)) ∈ (0, 1) (learned, input-dependent write strength)
  v_new^(i) = β^(i) v^(i) + (1 − β^(i)) v̄^(i)
  W^(i) = W^(i−1) + v_new ⊗ φ(k) − v̄ ⊗ φ(k) (write minus remove)
  **= W^(i−1) + β^(i) (v^(i) − v̄^(i)) ⊗ φ(k^(i))** (eq. 24)
  y^(i) = W^(i) φ(q^(i)). W^(0) = 0.
- **Sum normalisation (eq. 29):** φ′(x) = φ(x)/Σ_j φ(x)_j applied to keys and queries; derived in App. A.2 as the condition Σ_j k_j k_i = k_i ⇔ Σ_j k_j = 1 that balances the "write" weight k_i on v against the total "remove" weight in w′^(i) = w^(i) + k_i v − Σ_j k_i k_j w^(j). The alternative "attention normalisation" with accumulator z is rejected as unstable (z grows without bound) and insufficient for the delta rule.
- **DPFP-ν (eq. 37):** φ_{iν}(k) = r([k; −k]_i) · r([k; −k]_{i+ν}), r = ReLU, i ∈ [1, 2d_key]; d_dot = 2 d_key ν. Designed so that keys in different orthants map to (near-)orthogonal sparse features.

## Results and conditions
- **Capacity argument (§4.1):** with retrieval by matrix–vector product, interference-free retrieval requires orthogonal keys; at most d_dot orthogonal vectors exist in ℝ^{d_dot}, so storing more than d_dot associations gives retrieval error ("overcapacity regime" when sequence length L > d_dot). Formal crosstalk statements are deferred to Smolensky 1990 Thms 3.1/3.3 (not reproduced in the paper).
- **Selective overwrite property (App. B):** with orthonormal k₁, k₂, W = v₁⊗k₁ + v₂⊗k₂, new pair (k₃ = k₂, v₃):
  gated rule of Peng et al. 2021, W′ = (1 − β)W + β v₃⊗k₃: W′k₃ = (1−β)v₂ + βv₃ but **W′k₁ = (1−β)v₁ (unrelated memory erased)**;
  delta rule, W′ = W + β(v₃ − v₂)⊗k₃: W′k₃ = (1−β)v₂ + βv₃ and **W′k₁ = v₁ (unrelated memory intact)**.
- Synthetic setting 1 (d_key = 64, L = S unique keys): linear attention starts erring at ~60 associations (capacity 64); DPFP-1/2/3 at ~128/256/384; FAVOR+ never reaches 0 loss; softmax best, struggles beyond 500.
- Setting 2 (keys re-assigned; L = 40, S = 20): delta rule outperforms sum rule and earlier variants; sum rule fails.
- WikiText-103 perplexity (Tb. 2, overcapacity configs): Linear Transformer small 37.1/38.3 (valid/test) → with delta rule 34.1/35.5; medium 31.1/33.0 → 29.7/31.5. Performer small 39.0/39.6 → 36.1/37.2. Softmax Transformer 33.0/34.1 (small), 27.9/29.6 (medium). WMT14 En-De BLEU: DPFP beats Linear and Performer at small d_dot.

## Relevance to the internal-state design
- **Exactly an online gradient step on a stated objective.** For loss ℓ(W) = ½‖W φ(k) − v‖², ∇_W ℓ = (Wφ(k) − v) ⊗ φ(k), so eq. 24 is W ← W − β ∇_W ℓ: one SGD step with learning rate β on the current association. (The paper calls it the Widrow–Hoff delta rule with a dynamic learning rate; the gradient identity is the standard one, made explicit in the DeltaNet paper.) This is "learning by living": each tick writes the current (situation key → affective value) pair, correcting what the memory currently predicts for that situation, at a rate the agent itself sets (β from x).
- **Selective forgetting without collateral damage** (App. B example) is the property an affective memory needs: re-appraising one person/situation should not decay unrelated associations, unlike a scalar forget gate.
- **Stability:** with sum-normalised non-negative φ (‖φ(k)‖₂ ≤ ‖φ(k)‖₁ = 1) and β ∈ (0,1), the transition W ↦ W(I − β φφᵀ) has I − βφφᵀ with eigenvalues 1 and 1 − β‖φ‖² ∈ (0, 1] — non-expansive (my derivation; the paper states the balancing argument, not a norm bound). Non-expansive transitions alone give only ‖W_t‖ ≤ ‖W_0‖ + Σβ‖v‖; a uniform bound needs an added decay (see the DeltaNet and Gated DeltaNet notes).
- **Capacity budget:** at most d_dot clean associations per head; DPFP gives 2 d_key ν features cheaply. For an agent with, say, 8 heads × d_dot = 128, ≈ 1000 near-orthogonal situation slots.
- Cost: per tick, per head: read d_v·d_dot, write d_v·d_dot MACs (≈ 2·64·128 = 16k). Trivial at 10 Hz.
- Limits: no decay/forgetting term (added later by Gated DeltaNet); capacity argument is informal (orthogonality count), not a probabilistic storage theorem.

## Sources
- arXiv:2102.11174v3 PDF, https://arxiv.org/pdf/2102.11174 (downloaded 2026-12-01).
