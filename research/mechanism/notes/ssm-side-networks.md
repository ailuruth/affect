# State-space and linear-RNN modules attached to pretrained transformers: MoMa (Yang et al., ICML 2025, arXiv:2506.23283), MambAdapter (Hussain Ali, Cappellazzo & Ravanelli 2026, arXiv:2606.15638), ARMT (Rodkin, Kuratov, Bulatov & Burtsev 2024, arXiv:2407.04841); plus what the search did not find

What I read (2026-11-30): three PDFs in full, converted to text.
- MoMa: method sections 3.1–3.5, Table 5 (fusion ablation), the speed and result summaries.
- MambAdapter: all sections, Tables 1–4.
- ARMT: main text and Appendices C, D, E, K.

I scanned two more but did not use them as SSM *side* modules:
- **State Space Prompting**, Zhou et al., NeurIPS 2025, arXiv:2510.12160. Its backbone is itself a frozen VideoMamba, prompted; it is not an SSM attached to a transformer.
- **DuplexMamba**, arXiv:2502.11123. Discussed in vap-turn-taking.md.

**What I looked for and did not find:** a Mamba or SSM *side network* (parallel, LST-style) on a frozen transformer LLM, or an SSM used as a streaming *controller* that reads a frozen LM and writes back during generation.
- Searches tried: "Mamba side network frozen transformer", "SSM side-tuning", "Mamba memory module frozen LLM".
- None returned such a paper. Hits were Mamba-to-Mamba PEFT (MambaPEFT 2411.03855, ProDiaL 2411.15224), not read; and TransMem (2607.29032), which uses a transformer block, not read.
- That is absence in two searches, not proof of absence.

## Mechanisms (exact)

**MoMa (Mamba adapter inside a frozen CLIP ViT, for video).**
- Each CLIP layer becomes V_{i+1} = FFN(Modulate(Divide(V_i))).
- Divide: frozen CLIP attention runs inside w×w spatial windows. x_i = [Attention(s_{i1}), …, Attention(s_{iN})], with N = HWT/w².
- Modulate: a trainable SSM reads the Divide output and emits two whole sequences: y¹_i, y²_i = SSM(x_i).
  - It uses multiple bidirectional scans over the spatial and temporal axes, following VideoMamba.
- **Write (SeqMod):** SeqMod(x, y¹, y²) = y¹ ⊙ x + x + y², then V_{i+1} = FFN(SeqMod(x_i, y¹_i, y²_i)) through the *frozen* CLIP FFN.
  - It is introduced as a token-wise generalisation of AdaN/FiLM. AdaN(x) = α_c·Φ(γ_c x + β_c) + x, which reduces to α_cγ_c·x + α_cβ_c + x.
  - In SeqMod the scale and shift are per token and per channel, not one scalar per condition.
- **Read:** the SSM reads the frozen attention output at that layer. The write goes into the input of the same layer's frozen FFN.

**MambAdapter (Mamba inside parallel bottleneck adapters on frozen AST and Whisper).**
- X_out = α · Mamba(X̂ W_down) W_up + F(X̂).
  - F is the frozen sublayer (FFN or attention).
  - W_down ∈ ℝ^{d×r} and W_up ∈ ℝ^{r×d} are *shared across all layers*.
  - α is a learnable per-layer scalar, initialised to 0.1.
- The Mamba core is the discretised selective SSM: h_t = Ā h_{t−1} + B̄ x_t, y_t = C h_t + D x_t, with input-dependent parameters and a short causal convolution in front.
- **Read and write:** the same frozen sublayer input X̂ goes in. The output is added in parallel to the sublayer output, so it writes back into the residual stream at every adapted layer.

**ARMT (Associative Recurrent Memory Transformer).**
- An RMT with a layerwise fast-weight (linear-attention-like) associative memory A^l_s carried across segments s:
  - [X^{l+1}_s ; M^{l+1}_s] = TrBlock(AssocBlock([X^l_s ; M^l_s], A^l_s));
  - A^l_s = MemUpdate(A^l_{s−1}; M^l_{s−1}).
- **Write to memory**, for each memory token m_i:
  - k_i, v_i = W_K m_i, W_V m_i; β_i = σ(W_β m_i);
  - recalled old value v̄_i = A_{s−1} φ(k_i) / (z_{s−1}ᵀ φ(k_i));
  - γ_i = 1 − z_{s−1}ᵀφ(k_i) / ‖φ(k_i)‖²;
  - A_s = A_{s−1} + Σ_i β_i (v_i − v̄_i) ⊗ φ(k_i), a delta rule;
  - z_s = z_{s−1} + Σ_i γ_i φ(k_i);
  - A_0 = 0, z_0 = 0; φ = DPFP-3.
- **Read into every token:** q_j = W_Q x_j, and y_j = A_s φ(q_j) / (z_sᵀ φ(q_j)) is passed to the next transformer layer.
- So ARMT is a recurrent matrix state that both *reads* the transformer (via memory tokens) and *writes* into every token's residual stream at every layer.

## Streaming, cost, what is trained

- **MoMa.**
  - All CLIP parameters are frozen. Only the SSM layers train, with classification loss plus a CLIP distillation loss "to ensure the output feature space is not altered too much".
  - Reported 25.6% fewer FLOPs than AIM and 8.5% fewer than DiST.
  - Not causal: bidirectional scans over the whole clip. Not streaming.
- **MambAdapter.**
  - Trains Mamba, the shared projections and α: 0.06–0.11M parameters on AST; 1.1M on Whisper, about 0.45% of Whisper.
  - Adapters sit in Whisper's encoder only, with the decoder frozen.
  - Latency on an H100 (Table 4). Whisper alone in the "streaming" setting (batch 1, 5 s): 13.03 ms, 874 MB.

    | Adapter | ms | MB |
    |---|---|---|
    | Bottleneck | 14.04 | 880 |
    | Conformer | 16.15 | 884 |
    | MambAdapter | 17.66 | 881 |

  - The authors: the selective-scan fixed cost "dominate[s] for short, unbatched inputs … This positions it more for offline and long-form processing than for streaming."
- **ARMT.**
  - GPT-2 (137M) *fine-tuned* with the memory, not frozen.
  - Curriculum over the number of segments: 2, 3, 5, 8, 16, 32, with segments of 512 tokens.
  - Constant time and memory per new segment. But segments are processed strictly in order, and on sequences under 300k tokens it is "much slower than … Mamba and RWKV" (App. K).

## Results

- **MoMa.**
  - Best reported on K400 and SSv2 among CLIP-adapter methods.
  - Fusion ablation, Table 5 (K400, ViT-B/16, 16 frames), top-1:

    | Fusion | Top-1 |
    |---|---|
    | skip the SSM | 72.4 |
    | Add (x + y) | 69.3 |
    | Max | 70.2 |
    | Concat + linear | 75.5 |
    | Raw-AdaN (α_y·x + x + β_y) | 78.9 |
    | SeqMod (y¹⊙x + x + y²) | 84.8 |

- **MambAdapter.**
  - Houlsby configuration on AST: 89.85% average accuracy, best among the PETL baselines.
  - Whisper ASR: 49.9% average word error rate across five low-resource languages, against 50.7% for Bottleneck adapters and 45.18% for full fine-tuning.
  - Removing Mamba from the adapter costs 3–4 points on ESC and GSC and about 30 points on FSC (intent).
  - Best SSM state size: 20–40. Bigger "introduces redundancy".
- **ARMT.**
  - BABILong QA1: 79.9% at 50M tokens, trained on 16k.
  - Associative retrieval: rewrite holds to 10× the training length.
  - Beats RMT and Mamba-130m on memory capacity.

## Failure modes and limits

- **Naive additive injection into a frozen transformer is harmful.**
  - MoMa: "simple fusion methods such as Add and Max performs even worse than purely skip the whole SSM block … may lead to information 'confusion', especially when the two features are misaligned".
  - Also: "directly inserting a completely new Mamba framework into an already trained Transformer may confuse the model, especially when the Transformer parameters are frozen."
  - Multiplicative, identity-preserving modulation (x + y¹⊙x + y²) fixed it.
- **SSM adapters are not automatically cheap for streaming.** MambAdapter is the slowest adapter at batch 1 on short clips.
- **ARMT normalisation.** Without the γ_i correction, the normaliser keeps erased keys, giving "catastrophic forgetting on some tasks" after hundreds of rewrites.
- **ARMT on language modelling.** It "tends to keep in memory only the last segment" and struggles to extrapolate on the language-modelling task.
- **What none of these do.** None of the three keeps an SSM state that runs on its own clock alongside a frozen *autoregressive generator* and steers what it generates next.
  - MoMa: bidirectional, clip-level.
  - MambAdapter: an encoder adapter whose state lives inside each forward pass.
  - ARMT: not frozen, and its recurrent state is a memory for retrieval, not a controller.
- **For this project.** The closest shape to "a learned dynamical state written into a frozen backbone" is ARMT's layerwise A_s read by every token, y_j = A_s φ(q_j)/(…), combined with MoMa's lesson that the write must be multiplicative and identity-preserving.
  - In this combination the recurrent state would be the engine's own, not a function of the backbone's memory tokens alone.
  - Nobody has tested it on a frozen LLM, as far as these searches show.

## Sources

- Yang, Ma, Mao, Yao, Zhang, Wang. MoMa: Modulating Mamba for Adapting Image Foundation Models to Video Recognition. ICML 2025. https://arxiv.org/abs/2506.23283 (v1 PDF read)
- Hussain Ali, Cappellazzo, Ravanelli. MambAdapter: Lightweight Mamba-Based Adapters for Parameter-Efficient Transfer Learning in Speech and Audio. https://arxiv.org/abs/2606.15638 (v1 PDF read)
- Rodkin, Kuratov, Bulatov, Burtsev. Associative Recurrent Memory Transformer. ICML 2024 NGSM workshop. https://arxiv.org/abs/2407.04841 (v2 PDF read)
- Zhou et al. State Space Prompting via Gathering and Spreading Spatio-Temporal Information for Video Understanding. NeurIPS 2025. https://arxiv.org/abs/2510.12160 (abstract and method lines scanned only)
- Not read; titles and abstracts only, via search: MambaPEFT https://arxiv.org/abs/2411.03855; ProDiaL https://arxiv.org/abs/2411.15224; Mamba-SAM https://arxiv.org/abs/2602.00650; TransMem https://arxiv.org/abs/2607.29032
