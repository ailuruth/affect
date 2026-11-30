# LoRA (Hu et al. 2021) and hypernetwork-generated LoRA: Text-to-LoRA (Charakorn et al. 2025), HyperLoRA (Li et al. 2025)

- Hu, E. J., Shen, Y., Wallis, P., Allen-Zhu, Z., Li, Y., Wang, S., Wang, L. & Chen, W. "LoRA: Low-Rank Adaptation of Large Language Models." ICLR 2022 (venue from memory). arXiv:2106.09685. https://arxiv.org/abs/2106.09685
- Charakorn, R., Cetin, E., Tang, Y. & Lange, R. T. "Text-to-LoRA: Instant Transformer Adaption." ICML 2025. arXiv:2506.06105. https://arxiv.org/abs/2506.06105 (the hypernetwork-generated LoRA paper chosen here)
- Li, M., Chen, J., Feng, W., Li, B., Dai, F., Zhao, S. & He, Q. "HyperLoRA: Parameter-Efficient Adaptive Generation for Portrait Synthesis." CVPR 2025 (venue from memory). arXiv:2503.16944. https://arxiv.org/abs/2503.16944 (second example: the generated LoRA is a coefficient-weighted sum of a learned LoRA basis)

**What I read (2026-11-30):** arXiv HTML as extracted text. LoRA: §4.1–4.2 (method, init, scaling, inference merging), §4 practical benefits and limitations, §7 (subspace analysis, amplification factor), App. B (adapter latency). Text-to-LoRA: §2–3 (LoRA and hypernetwork preliminaries, eqs. for ΔW = h_θ(φ), the L/M/S output heads, reconstruction vs SFT training), §4 setup, §5.1 results summaries, related work (Hyperdecoders, HyperTuning, HINT), §7 discussion and limitations. HyperLoRA: §3.1–3.3 (linear LoRA space, ID/Base decomposition, perceiver resampler), training settings, ablations, limitations. Hyperdecoders (Ivison & Peters 2022), HyperTuning (Phang et al. 2023) and HINT are known to me only through T2L's related-work paragraph.

## Mechanisms (exact equations)

### LoRA
- For a frozen W₀ ∈ ℝ^{d×k}: **h = W₀x + ΔWx = W₀x + BAx**, with B ∈ ℝ^{d×r}, A ∈ ℝ^{r×k}, r ≪ min(d, k). ΔWx is scaled by **α/r**.
- **Initialisation:** A random Gaussian, **B = 0**, so ΔW = 0 at the start (the same zero-start idea as the tanh gate and zero convolution in the other notes).
- Where: any dense matrix. The paper's main configuration adapts only W_q and W_v; r = 4 on GPT-3 175B.
- Deployment: W = W₀ + BA is merged, so there is **no extra inference latency**. Switching task means subtracting BA and adding B′A′.
- Analysis (§7): ΔW correlates more with W than a random matrix does, but it "only amplifies directions that are not emphasized in W", with an amplification factor ≈ 21.5 for r = 4 (6.91/0.32).

### Text-to-LoRA (T2L)
- For each target module type m and layer l, a hypernetwork h_θ generates that layer's LoRA from a task description z^i:
  **ΔW^i_{m,l} = h_θ(φ^i_{m,l})**, **φ^i_{m,l} = concat[f(z^i), E[m], E[l]]**,
  where f(z) is a text embedding (gte-large-en-v1.5 CLS, or an LLM's last-token activation) and E is a learned embedding table for module type and layer index. All (m, l) are batched, so one forward pass generates all adapters.
- **Output heads:** L outputs A and B together (|θ_head| = d_out·2·r·d); M has one shared head that emits A or B depending on an embedding (d_out·r·d); S emits one rank-one row at a time (d_emb·d). Totals: 55M / 34M / 5M trainable parameters, against 3.4M for the target rank-8 W_q/W_v LoRA on Mistral-7B.
- **Training:** (a) reconstruction, L = E_{ΔW^i∼Ω} |ΔW^i − h_θ(φ^i)| (L1 distance to a library Ω of trained LoRAs); or (b) SFT end-to-end through the frozen base: θ = argmin E_{D^i, z^i} L_SFT(D^i, Ψ, h_θ(φ^i)). SFT generalises zero-shot to unseen tasks; reconstruction does not (App. D argues trained LoRAs for similar tasks sit in different minima, so there is nothing smooth to interpolate).
- **Granularity:** one LoRA per task description. Hyperdecoders, by contrast, generates adapters per input sequence, and those "cannot be efficiently fused into the base model, leading to significant overhead for each query".

### HyperLoRA (portrait synthesis, SDXL)
- The LoRA weights live in a learned linear space: **M_id = Σ_{k=1}^K α_k M^k_id**, **M_base = Σ_{k=1}^K β_k M^k_base**, **M = M_base + M_id**. The bases {M^k} are trainable during training and fixed at inference. K = 128 in their reconstruction figure.
- Coefficients {α_k}, {β_k} come from two perceiver resamplers (4 layers, cross-attending to CLIP-ViT tokens and AntelopeV2 face-ID tokens). Base-LoRA absorbs identity-irrelevant content (background, clothing), so ID-LoRA does not.
- Ranks 8 (ID) and 4 (Base); about 60 GB at batch size 1; 16 A100 for ≈10 days; three-stage curriculum (Base warm-up → ID with CLIP → ID with face embedding).
- Because the space is linear, LoRAs can be interpolated between identities and blended (Base-LoRA weight 0.4 at inference).

## What is trained, what is frozen, cost

| | Trained | Frozen | Inference |
|---|---|---|---|
| LoRA | A, B per adapted matrix | W₀ (all pretrained weights) | merged: zero overhead; unmerged: one extra low-rank matmul per adapted matrix; training VRAM down by ≈2/3 (1.2 TB → 350 GB for GPT-3) |
| T2L | hypernetwork (5M–55M) + E tables | base LLM, text encoder | one hypernetwork pass per *task*; then an ordinary LoRA (mergeable, because it is fixed for the task) |
| HyperLoRA | LoRA bases, two resamplers, projections | SDXL, image encoders | one resampler pass per *reference image set*; then a fixed LoRA |
| Hyperdecoders (via T2L) | hypernetwork | base | per-sequence adapters, not fusable: overhead per query |

## Kind of control

- **LoRA:** static. A fixed weight change after training; input-dependence comes only through the frozen network's computation (ΔWx is linear in x).
- **T2L / HyperLoRA:** conditioned on an external input, but **piecewise-constant in time**: the weights are generated once per task description or reference image, then held. T2L lets "user-generated descriptions" steer style, so different descriptions give different answer styles on the same problem.
- **What an external time-varying state would mean here:** W(t) = W₀ + B(z_t)A(z_t), or HyperLoRA's Σ_k α_k(z_t) M^k (a state-dependent mixture of a learned LoRA basis). The latter is mathematically a **bilinear state-by-input modulation**: ΔW(t)x = Σ_k α_k(z_t) B_k A_k x. It is equivalent to rank-K multiplicative interaction (a mixture-of-LoRA-experts with soft weights from z). As a form it is taken, by HyperLoRA's linear space, by T2L's generated A, B, and by multiplicative/hypernetwork RNN literature (general knowledge, not read). Generating it per frame removes LoRA's merge advantage and costs one extra low-rank path per adapted matrix per token.

## Failure modes

- **LoRA:** batching inputs with different A, B is "not straightforward" if merged; serving per-sample adapters means keeping them unmerged (latency). The paper reports no coherence failures; it shows ΔW amplifies weak existing directions (≈21× at r = 4), i.e. LoRA mostly re-weights what is already there.
- **Adapters (LoRA App. B), relevant to any always-on side module:** the latency of serial adapter layers can exceed 30% "in an online, short-sequence-length scenario" (batch 1), the streaming regime.
- **T2L:** lossy compression (one-hot T2L keeps ≈65% of oracle LoRA performance once the reconstruction error is large); reconstruction-trained T2L does not generalise zero-shot; zero-shot SFT T2L still falls short of task-specific LoRAs; performance depends on high-quality descriptions ("users might not input high-quality descriptions"). The authors list as a limitation that "directly modulating the activations of the base model" may be more efficient than generating LoRA.
- **HyperLoRA:** large training cost; low rank forced by GPU memory; leakage between ID and Base LoRAs ("hard to avoid leaking mutually"); a fidelity/editability trade-off (Base-LoRA raises fidelity but pins layout to the training crop); CLIP-only training overfits structure, so the face becomes hard to edit.

## Sources
- https://arxiv.org/html/2106.09685 ; https://arxiv.org/abs/2106.09685
- https://arxiv.org/html/2506.06105 ; https://arxiv.org/abs/2506.06105
- https://arxiv.org/html/2503.16944 ; https://arxiv.org/abs/2503.16944
