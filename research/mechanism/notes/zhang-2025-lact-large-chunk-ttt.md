# Zhang, Bi, Hong, Zhang, Luan, Yang, Sunkavalli, Freeman & Tan 2025: "Test-Time Training Done Right" (LaCT) (read in the original, 2026-12-01)

Citation: T. Zhang, S. Bi, Y. Hong, K. Zhang, F. Luan, S. Yang, K. Sunkavalli, W. T. Freeman, H. Tan. "Test-Time Training Done Right." arXiv:2505.23884v1 (29 May 2025). https://arxiv.org/abs/2505.23884 (MIT and Adobe Research).

What I read: the arXiv v1 PDF, text-extracted. I read §2 (TTT preliminaries, the efficiency argument), §3 (the LaCT block, chunk update Eqs. 4–7, apply/update orders, the nonlinear update Eqs. 8–10, window attention, context parallelism), §4–5 text (novel view synthesis (NVS), language modelling, AR video, analysis), related work and the limitation paragraph. Not read: the appendices in detail (pseudocode, momentum details beyond one line).

## What it is / protocol (exact)
- **Per-token TTT recap:** update W ← W − η∇_W L(f_W(k), v); apply o = f_W(q).
- **Large-chunk update (Eqs. 4–5):** **g = ∇_W Σ_{i=1}^{b} η_i L(f_W(k_i), v_i); W ← weight-update(W, g)**.
  - Chunk sizes run "from 2K to 1M tokens". η_i is a per-token learning rate predicted from the input.
  - All queries in a chunk use the same updated W.
- **Fast-weight net (Eq. 6):** SwiGLU-MLP without bias, f_W(x) = W₂[SiLU(W₁x) ∘ (W₃x)].
- **Inner loss (Eq. 7):** dot product, L = −f_W(k)ᵀv (Hebbian-type, not MSE).
- **Update rules (Eqs. 8–10):**
  - Vanilla: **weight-update(W, g) = L2-Normalize(W − g)**.
  - Muon: **L2-Normalize(W − Muon(g))**, Muon(g) ≈ UVᵀ for g = USVᵀ.
  - "Fast-weight updates in TTT repeatedly accumulate gradients, and thus suffer from magnitude explosion or decayed memory."
  - L2 normalisation is applied to the fast weights along the input dimension. "We do not use explicit weight-decay term."
  - Their analogy: sequence as depth, so TTT updates are "residuals over time" and normalisation is the "post-layer norm".
  - With Muon, "the learning rate ... now only reflects the relative importance of tokens within a chunk as Muon normalizes the absolute scale."
  - Momentum (appendix line): following Titans, a predicted scalar momentum β_i.
- **Apply/update orders = attention masks (Fig. 3):**
  - Update-then-apply on the whole sequence ≈ full attention.
  - Alternating gives a block-causal mask; swapping order gives a shifted block-causal mask, used for LM.
  - Updating only on some chunks gives a strided mask, used in video to update only on clean frames.
- Within-chunk structure is handled by **window attention**, which shares Q, K, V with the TTT layer in the LM version (GAU-style). LaCT is "a hybrid architecture with the quadratic-compute attention for local structure and linear-compute TTT for non-local context."
- Efficiency argument (Eq. 3): the compute-to-memory ratio of a fast-weight matmul is ≤ min(h/2, b). Small chunks (b = 16–64) give under 5% GPU utilisation. Large chunks allow a state-to-parameter ratio of ≥ 40% (vs 0.1–5% previously).
- **Learned at test time:** W = {W₁, W₂, W₃} per block. Pretrained: everything else, including the projections, the η_i predictor and the window attention.

## Results and conditions
- **NVS:**
  - Objaverse training, evaluated on GSO; 312M parameters of which 84M are fast weights; 1.25T tokens.
  - Quality is "comparable to full-attention models with significantly lower prefill latency".
  - On DL3DV scenes it beats LongLRM up to 1M-token contexts (128 views).
- **LM:**
  - 760M (40B tokens, SWA 2048) and 3B (60B tokens, SWA 4096) models on Long-Data-Collections at 32K length.
  - Per-position loss and retrieval accuracy are better than GLA and DeltaNet (both given the same SWA).
  - "our Muon variant consistently outperforms our Momentum variant."
- **AR video:** Wan 2.1 fine-tuned up to 14B parameters with 56K visual tokens per clip. Validation loss is comparable to full block-causal attention and better than SWA or Mamba2 + SWA.
- **Analysis (Figs. 7–8):**
  - Larger state is consistently better, and the gap grows with sequence length.
  - Muon > GD-with-momentum > GD.
  - Nonlinear SwiGLU fast weights beat linear ones even at a smaller state.
  - Linear large-chunk recurrence beats per-token bidirectional Mamba-2 on NVS but underperforms GLA on LM "likely because language data lacks the inherent chunk structures". With a nonlinear 1.5d² state plus Muon it surpasses the per-token baselines.
- **Stability:** handled by construction (weight normalisation, Muon scale normalisation). No theorem. Limitation stated: "absence of rotation invariance".

## Relevance to the internal-state design
- **Natural chunks exist in our data:** turns, utterances, sessions. LaCT shows that updating fast weights once per meaningful chunk, rather than per tick, is both cheaper and better when data has chunk structure (NVS), and worse when it does not (raw LM).
  - Dyadic interaction has strong turn structure. The design option "local recurrence/attention within a turn; one TTT update at turn end; one consolidation per session; one per night" is supported by this evidence of chunk benefit (our proposal).
  - The strided-mask trick also applies: update only on chunks the agent "trusts" (e.g. the person's own turns, or salient moments), apply everywhere.
- **Weight normalisation as a stability account:** ‖W row‖ = 1 after every update gives bounded fast weights for free. No decay is needed, and there is no "decayed memory" failure.
  - The cost: the norm is fixed, so information is stored only in direction, and old content is rotated away rather than decayed. A forgetting analysis would then be about angle drift, e.g. cos(W_t, W_{t−n}) as a retention metric (our proposal).
- **Muon in the fast-weight update** bounds each chunk's change in spectral norm, as in behrouz-2025-atlas.md. That is useful for proving a per-chunk drift bound.
- **Scale guidance:** a state-to-parameter ratio up to 40% is feasible and helps. For a tens-of-millions-parameter state model, several million parameters of fast weights per block is in-family. At 10 Hz with turn-sized chunks, the per-update cost is amortised.
- **Evaluation caveat:** LaCT measures within-sequence benefit (per-position loss, retrieval). Its "per-token loss vs position" curve is a useful within-session plasticity metric: a monotone decrease means context is being used. It says nothing about cross-session retention.

## Sources
- arXiv:2505.23884v1 PDF, https://arxiv.org/pdf/2505.23884 (downloaded and read 2026-12-01).
