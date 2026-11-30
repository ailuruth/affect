# Side networks on a frozen backbone: Side-Tuning (Zhang et al. 2020, arXiv:1912.13503), Ladder Side-Tuning (Sung, Cho & Bansal 2022, NeurIPS, arXiv:2206.06522), READ (Nguyen et al. 2023, arXiv:2305.15348), LongMem (Wang et al. 2023, NeurIPS, arXiv:2306.07174)

What I read (2026-11-30): the full arXiv PDFs, converted to text.
- Side-Tuning v4: all sections, Tables 1, 4 and 5, and the conclusions.
- LST v2: sections 1–6, Table 1, Figure 8 text, and Appendix A (the cross-attention variant).
- READ v2: the main text, Tables 2–3, and the Appendix A.2 derivation.
- LongMem v1: section 2 (methods) and the training setup. On results, only the ChapterBreak and perplexity statements.

All four keep the backbone frozen. The question here is how the side network reads the backbone and whether anything goes back into it.

## Mechanisms (exact)

**Side-Tuning.**
- Base model B (frozen, zero learnable parameters) and side model S are both functions of the raw input x. The target representation is R(x) ≜ B(x) ⊕ S(x).
- Default ⊕ is α-blending, B(x) ⊕ S(x) ≜ αB(x) + (1−α)S(x), with α learnable.
  - α = 1 is feature extraction.
  - α = 0 with S a copy of B is fine-tuning.
  - A schedule α(N) = k/(k+N) over epochs N gives a MAP-like curriculum.
- Per-task loss in incremental learning: L(x_t, y_t) = ‖D_t(α_t B(x_t) + (1−α_t) S_t(x_t)) − y_t‖, with D_t a readout.
- **Read:** none. S never sees B's internals, only the same input x.
- **Write:** late fusion only, at the output. B's computation is untouched.
- S is initialised as a copy of B, or by distillation when the architectures differ.
- Merge operators compared (Table 4, average rank on iTaskonomy, lower is better): product 3.64, α-blend 2.27, MLP (PNN-style) 2.18, FiLM 1.91. The differences other than product were "not … statistically significant", so they chose α-blending.

**Ladder Side-Tuning (LST).**
- Side network g is a width-reduced copy of the backbone f: every hidden size is 1/r, with r = 8 typical; 768 → 96 for T5-base.
- **Read:** at every layer i, a learned down-projection of the backbone activation h^f_i (word embeddings included) is fed in through a gated "ladder":
  - input to side layer i = μ_i · h^f_i + (1−μ_i) · h^g_{i−1};
  - μ_i = sigmoid(α_i / T), with α_i a zero-initialised scalar and T = 0.1.
- **Write:** none into the backbone. The side output is up-projected (×r) into the frozen LM head. Predictions come from the side network alone.
- Init: structural pruning of the backbone weights. Keep the top d_out/r rows by the importance s_i = Σ_j |I_ij|, with I = W or the empirical Fisher F_W = (1/N) Σ (∇_W log p(y_i|x_i))².
- LayerDrop: keep every 2nd side layer.
- Alternatives the authors tried and rejected (App. A):
  - Adapter-block side networks.
  - Cross-attention in place of the gates, with queries from the side and keys/values from the backbone. This "makes the training unstable and sensitive to the learning rates".

**READ (REcurrent ADaptation).**
- A small RNN (RNN, LSTM or GRU; hidden size 128 or 256) runs **across layer index i, not across time**. A "Joiner" builds its inputs from the cached backbone activations.
- The learned quantity is a *correction* δφ_i = φ′_i − φ_i to the frozen hidden state φ_i at each layer.
- Derivation (App. A.2). Write L_i = R_i + I. Then
  - δφ_i = δR_i(φ′_{i−1}) + J_{R_i} δφ_{i−1} + δφ_{i−1}.
  - Self-attention case, implemented: ψ^α_i = Φ_i · F_i δφ^α_{i−1} + Σ_β σ^{αβ}_i Ψ_i · F_i δφ^β_{i−1}; x^α_i = [φ^α_i, ψ^α_i]; δφ^α_i = G_i(H_i x^α_i + δφ^α_{i−1}).
  - F, G, H are FFNs that stand in for Jacobian terms.
  - Φ, Ψ, σ come from the backbone's cached attention.
- **Read:** every layer's cached output, plus the attention statistics.
- **Write:** additive, φ_N + δφ_N at the output. The backbone's own forward pass "is independent of READ".

**LongMem (SideNet).**
- Frozen GPT-2-style backbone: 407M parameters, 24 layers.
- SideNet: 12 layers, initialised from every 2nd backbone layer. It reuses the frozen embedding and LM head.
- **Read:** cross-network residuals, H^l_Side = f_{Θ^l_Side}(H^{l−1}_Side) + (H^{2l}_LLM − H^{2l−2}_LLM). The SideNet adds the backbone's *layer-to-layer increment*.
- Memory: the backbone's layer-18 keys/values for past segments go into a 65k-token cache, queued first in, first out.
- The SideNet's memory-augmented layer (layer 9) retrieves the top-K = 64 key/value pairs per token. Retrieval is token-to-chunk, with chunk size 4.
- **Write:** none into the backbone. The output distribution is softmax(W H^L_Side), with W the frozen LM head.

## Streaming, cost, what is trained

- **Side-Tuning.** Trains S, α and the readout. Cost: a second network forward pass. No streaming claim.
- **LST.** Trains the side transformer, the ladder projections and the gates. No backprop through f, because the parameters φ are not in f's forward pass.
  - T5-base: 5.5 GB peak training memory, against 17.6 GB for full fine-tuning and 12.6–13.0 GB for LoRA and Adapters.
  - Inference memory: 0.88 vs 0.86 GB.
  - "The same level of the backbone network and the side network can be computed in parallel."
- **READ.** Trains the RNN, the Joiner and the FFNs, at 0.8% of parameters for T5-base. Per Table 3:
  - training memory 6.90 GB, against 5.77 GB for LST and 17.86 GB for full tuning;
  - inference time 0.093 s, against 0.165 s for LST;
  - inference memory 0.966 GB, against 1.358 GB for LST.
  - The parameter count does not grow with backbone depth.
- **LongMem.** Trains the SideNet only. The backbone and LM head are frozen. Adaptation run: 26B tokens, batch 256, sequence length 1024. A causal, segment-level streaming memory is built in.
- None of the four is evaluated under a real-time streaming latency budget.

## Results

- **Side-Tuning.**
  - On par with or better than EWC, PSP, PNN and others on iCIFAR and iTaskonomy, with no forgetting by construction.
  - SQuAD v2 with a BERT base plus a second BERT as the side: "adapts … just as well as fine-tuning".
  - Both base and side contribute (Table 5): base-only 2.55, side-only 2.10, side-tuning 1.36.
- **LST, GLUE average.**
  - T5-base: 84.1, the same as BitFit and below Adapters (85.3) and full fine-tuning (85.2), at far less memory.
  - T5-large: 87.1.
  - T5-3B: 88.1, at 22.4 GB training memory.
  - Late fusion (the Side-Tuning design) "hurts the performance of the transformer architecture in NLP tasks". LST beats it "by a large amount" (Fig. 8).
- **READ.** GLUE average 84.97 for T5-base and 85.73 for READ-large. It reports 56% less training memory and 84% less GPU energy than full tuning. Removing recurrence changes little in quality but needs about 12× more parameters.
- **LongMem.**
  - ChapterBreak (AO3) suffix identification 40.5%, above the long-context baselines and GPT-3.
  - PG-22 perplexity improved by 1.38–1.62; arXiv by 1.0.

## Failure modes and limits

- **Late fusion is weak for transformers.** LST Fig. 8 shows it. The side net must read intermediate layers, not just the output.
- **Gated mixing is stabler than cross-attention.** Cross-attention from side to backbone was unstable and sensitive to the learning rate (LST App. A).
- **Read-only.** In Side-Tuning, LST and LongMem the frozen backbone never receives anything back. READ adds corrections to the outputs but does not change the backbone's own internal trajectory. None of these makes a *recurrent state in time* shape what the backbone generates next. The only temporal state is LongMem's key/value cache, and it is retrieval, not a learned dynamical state.
- **READ converges more slowly.** The authors say it needs more epochs on small datasets, and they did not test backbones as large as Llama-7B (PDF "Conclusion and Limitations").
- **For this project.** Every one of these designs puts its output on a separate head or adds a residual at the output. With MiniCPM-o the timing decision (`is_listen`) and the speech tokens come from inside the backbone. A read-only side network could therefore only drive a *separate* decision head, or would have to write back through some other channel (see film-2017.md, ssm-side-networks.md, rmt-and-pplm.md).

## Sources

- Zhang, Sax, Zamir, Guibas, Malik. Side-Tuning: A Baseline for Network Adaptation via Additive Side Networks. ECCV 2020. https://arxiv.org/abs/1912.13503 (v4 PDF read)
- Sung, Cho, Bansal. LST: Ladder Side-Tuning for Parameter and Memory Efficient Transfer Learning. NeurIPS 2022. https://arxiv.org/abs/2206.06522 (v2 PDF read)
- Nguyen, Wang, Li, Wu. READ: Recurrent Adaptation of Large Transformers. https://arxiv.org/abs/2305.15348 (v2 PDF read)
- Wang, Dong, Cheng, Liu, Yan, Gao, Wei. Augmenting Language Models with Long-Term Memory (LongMem). NeurIPS 2023. https://arxiv.org/abs/2306.07174 (v1 PDF read)
