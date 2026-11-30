# Prefix-Tuning (Li & Liang 2021) and LLaMA-Adapter zero-init gated attention (Zhang et al. 2023)

- Li, X. L. & Liang, P. "Prefix-Tuning: Optimizing Continuous Prompts for Generation." ACL 2021 (venue from memory). arXiv:2101.00190. https://arxiv.org/abs/2101.00190
- Zhang, R., Han, J., Liu, C., Gao, P., Zhou, A., Hu, X., Yan, S., Lu, P., Li, H. & Qiao, Y. "LLaMA-Adapter: Efficient Fine-tuning of Large Language Models with Zero-initialized Attention." ICLR 2024. arXiv:2303.16199. https://arxiv.org/abs/2303.16199

**What I read (2026-11-30):** both arXiv HTML versions as extracted text with LaTeX alt-text. Prefix-Tuning: §3–4 (problem setup, the prefix equation, the MLP reparametrisation), §5 setup, §7 (prefix length, embedding-only ablation, infix vs prefix, initialisation), §8 (personalisation, batching across users). LLaMA-Adapter: §3.1–3.3 (adaption prompts, zero-initialised attention eqs. 1–8, multi-modal eqs. 9–10), training settings, ablations in §4.3, Appendix E.2 heading on hallucination. Also LoRA's (arXiv 2106.09685) §4/§5 remarks on prefix-tuning, read for the LoRA note.

## Mechanisms (exact equations)

### Prefix-Tuning
- Autoregressive LM: h_i = LM_φ(z_i, h_{<i}), where h_i = [h_i^(1); …; h_i^(n)] stacks all layers' activations at step i. For GPT-2 each layer's h_i^(j) "is composed of a key-value pair", so the prefix gives **keys and values at every layer**.
- Prepend a prefix: z = [PREFIX; x; y], with P_idx the prefix indices. A trainable matrix P_θ ∈ ℝ^{|P_idx|×dim(h_i)} holds the prefix activations:
  **h_i = P_θ[i,:] if i ∈ P_idx; else h_i = LM_φ(z_i, h_{<i})**.
  Non-prefix positions depend on P_θ because the prefix is always in their left context: every later query attends to the prefix keys and values at every layer.
- **Reparametrisation** (needed for stable optimisation): P_θ[i,:] = MLP_θ(P′_θ[i,:]), with P′_θ of width k = 512 (table-to-text) or 800 (summarisation). After training the MLP is dropped and only P_θ is stored.
- **Initialisation:** initialising with the activations of real words beats random (uniform(0,1)) initialisation, strongly so in low-data settings. Task-relevant words ("summarization") are slightly better than irrelevant ones ("elephant").
- **Embedding-only ablation** (train only virtual-token embeddings and let the LM compute upper layers; i.e. prompt tuning) "drops significantly": per-layer prefix activations are needed.
- **Infix** [x; INFIX; y] slightly underperforms the prefix, because an infix can influence only y, not x.

### LLaMA-Adapter (zero-initialised attention)
- Learnable adaption prompts P_l ∈ ℝ^{K×C} at each of the top L layers (K = 10, L = 30 of N = 32 for LLaMA-7B), concatenated as prefixes: [P_l; T_l] ∈ ℝ^{(K+M)×C}.
- For the token t_l being generated:
  Q_l = Linear_q(t_l); K_l = Linear_k([P_l; T_l; t_l]); V_l = Linear_v([P_l; T_l; t_l]) (the frozen projections);
  S_l = Q_l K_lᵀ / √C ∈ ℝ^{1×(K+M+1)}, split as S_l = [S_l^K; S_l^{M+1}]ᵀ.
- **Gated, separately normalised attention:**
  **S_l^g = [softmax(S_l^K) · tanh(g_l); softmax(S_l^{M+1})]ᵀ**,
  **t_l^o = Linear_o(S_l^g V_l)**.
  The two softmaxes are taken independently. The original-token attention softmax(S_l^{M+1}) is left unscaled ("to prevent the pre-trained knowledge from being disturbed"). The prompt branch is added on top, scaled by tanh(g_l). g_l is initialised at 0, so at the start the layer is exactly the pretrained layer. g_l is learned **per head**. Because the softmaxes are separate, total attention mass is 1 + tanh(g_l): it is added, not redistributed.
- **Multi-modal conditioning:** CLIP multi-scale global features → I_p = Projection(Concat({I_m})) ∈ ℝ^{1×C}; **P_l^v = P_l + Repeat(I_p)** (the same image token added element-wise to all K prompts at all L layers), then the same gated attention.

## What is trained, what is frozen, cost

| | Trained | Frozen | Size | Inference |
|---|---|---|---|---|
| Prefix-Tuning | P_θ (via MLP reparametrisation during training) | entire LM | ≈0.1% of parameters (GPT-2 / BART) | extra K/V per layer for |P_idx| positions; "negligible impact on inference speed"; uses part of the context length |
| LLaMA-Adapter | P_l (K×C per layer), g_l per head; plus a projection (≈0.6M) for images | LLaMA-7B, CLIP | 1.2M parameters, 4.9 MB; < 1 h on 8 A100 | K extra keys/values per adapted layer, one extra softmax |

Prefix length: performance rises up to a threshold (200 for summarisation, 10 for table-to-text) and then drops slightly (overfits). Prefix-tuning allows examples from different users or tasks with different prefixes in one batch (§8.2).

## Kind of control

- **Prefix-Tuning:** static per task. One learned set of per-layer K/V vectors that all queries can attend to; content-addressable (each query decides how much to read from the prefix through ordinary attention), but the prefix itself does not change with input or time.
- **LLaMA-Adapter (text):** static per task, as above, plus a learned per-head gain on the prompt branch. **Multi-modal:** input-dependent per example. One global image vector is added to all prompts, so the prefix content depends on the input image, but only through a single additive vector per example, not per token or per frame.
- **Mathematical forms taken:**
  1. Extra keys and values in self-attention (prefix memory) — Prefix-Tuning.
  2. A separately normalised extra attention branch whose output is added with a zero-initialised tanh gate — LLaMA-Adapter.
  3. Conditioning that memory by adding an external embedding to the prefix — LLaMA-Adapter multi-modal.

  An external time-varying state that *generates* prefix K/V per frame (z_t ↦ P(z_t)) is a straightforward extension of 1 and 3; HyperTuning-style prefix generators exist (general knowledge, not read here).

## Failure modes

- **Optimisation instability** (Prefix-Tuning): direct optimisation of P_θ "is very sensitive to the learning rate and initialization" and leads to "unstable optimization and a slight drop in performance", hence the MLP reparametrisation. LoRA (Hu et al. §5) adds that prefix tuning "is difficult to optimize and that its performance changes non-monotonically in trainable parameters". Reserving sequence length for the prefix "necessarily reduces the sequence length available to process a downstream task".
- **Overfitting with long prefixes**; poor results from random initialisation in low data.
- **Lags full finetuning on harder tasks:** XSUM summarisation, 0.1% parameters: 35.05 vs 37.25 ROUGE-L for full finetuning (36.05 with 2% parameters), attributed to more data, longer inputs and more reading comprehension.
- **Random-init disturbance** (LLaMA-Adapter's motivation): randomly initialised prompts "bring disturbance to the word tokens at the beginning of training". Ablation: without zero-init gating, ScienceQA validation accuracy is 40.77% (≈ random choice), and zero-init gating adds +43.08 points; the random-init loss plateaus at ≈0.15 instead of converging.
- **Too many adapted layers** "would adversely disturb the early encoding of input words" (an optimal insertion depth exists, from the top).
- **Hallucination** in the multi-modal variant is evaluated on POPE (App. E.2), i.e. the frozen LM's priors can still override the weak single-vector image conditioning (my reading of why they test it; the appendix reports scores, not a mechanism).

## Sources
- https://arxiv.org/html/2101.00190 ; https://arxiv.org/abs/2101.00190
- https://arxiv.org/html/2303.16199 ; https://arxiv.org/abs/2303.16199
- LoRA's comments on prefix tuning: https://arxiv.org/html/2106.09685 (§5 discussion of baselines)
