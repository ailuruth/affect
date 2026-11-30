# Reading a transformer's state and writing it back during streaming: Recurrent Memory Transformer (Bulatov, Kuratov & Burtsev, NeurIPS 2022, arXiv:2207.06881) and Plug and Play Language Models (Dathathri et al., ICLR 2020, arXiv:1912.02164)

What I read (2026-11-30): both arXiv PDFs, converted to text.
- RMT v2: sections 1–6, Tables 1–3, Figures 3–6 captions.
- PPLM: sections 1–4, Tables 4 and 6, Appendix S11 (hyperparameters, degeneration, finite horizon, adaptive normalisation).

ARMT, the associative-memory successor to RMT, is in ssm-side-networks.md.

## Mechanisms (exact)

**RMT: memory tokens as a recurrent state threaded through the backbone.**
- m real-valued memory vectors are placed both at the start and at the end of each segment's token embeddings:
  - H̃⁰_τ = [H^mem_τ ∘ H⁰_τ ∘ H^mem_τ];
  - H̄^N_τ = Transformer(H̃⁰_τ);
  - [H^read_τ ∘ H^N_τ ∘ H^write_τ] := H̄^N_τ.
- The start group is "read memory": causal tokens can attend to it. The end group is "write memory": it attends to the whole segment.
- **Recurrence:** H^mem_{τ+1} := H^write_τ.
- **Read and write paths.** The state is *read* by the backbone as extra positions in its context. It is *written* by the backbone's own attention, producing the write tokens' final-layer outputs.
- No architecture change: "Memory tokens operate only on the input and output of the model."
- The causal mask applies only to sequence tokens; memory tokens within a block see each other.
- Training: backprop through time over 0–4 previous segments. In Transformer-XL, by contrast, the cache is stop-gradient.
- The paper writes out the Transformer-XL baseline for contrast: H̃^{n−1}_τ = [SG(M^{n−1}_{−m:}) ∘ H^{n−1}_τ], with K and V computed from H̃ and Q from H.

**PPLM: gradient steering of the frozen LM's key/value history.**
- The LM is treated as a recurrence over its key/value cache:
  - o_{t+1}, H_{t+1} = LM(x_t, H_t);
  - H_t = [(K^{(1)}_t, V^{(1)}_t), …, (K^{(l)}_t, V^{(l)}_t)].
- **Read:** an attribute model p(a|x). Either:
  - a bag of words, log p(a|x) = log Σ_i p_{t+1}[w_i]; or
  - a single linear layer on the time-mean ō_t of the LM's output embeddings, which is trained.
- **Write, at every generated token:**
  - ΔH_t is initialised at zero.
  - Update: ΔH_t ← ΔH_t + α · ∇_{ΔH_t} log p(a | H_t + ΔH_t) / ‖∇_{ΔH_t} log p(a | H_t + ΔH_t)‖^γ, with one normaliser per layer.
  - Repeated m = 3–10 times.
  - Then õ_{t+1}, H_{t+1} = LM(x_t, H_t + ΔH_t).
- **Fluency terms.**
  - A KL(p̃_{t+1} ‖ p_{t+1}) penalty, scaled by λ_KL = 0.01, is added to the gradient objective.
  - Post-norm geometric-mean fusion: x_{t+1} ∼ (1/β) p̃_{t+1}^{γ_gm} p_{t+1}^{1−γ_gm}, with γ_gm = 0.8–0.95.
- **Discriminator gradient.** It uses the soft distribution p̃_{t+1}, fed forward to estimate the next embedding, instead of a hard sample; this is biased.
- **Options.**
  - Finite horizon: update only H_t[t−w : t], with w = 5 for bag of words.
  - Early stopping of latent updates, for example after 20 steps.
  - Adaptive normalisation by the maximum gradient norm over time.
  - Sampling r candidates and reranking by p(a|x) plus a Dist-n filter.

## Streaming, cost, what is trained

- **RMT.**
  - Segment-level streaming, with all tokens in a segment processed in parallel.
  - State size is m vectors per segment, against m × N for a Transformer-XL cache.
  - When added to *pretrained* BERT, RoBERTa, DeBERTa or T5 (10 memory tokens on 512-token inputs), the whole model is fine-tuned; the backbone is not frozen.
  - In the language-modelling experiments the model is trained from scratch on the Transformer-XL code.
  - Deeper backprop through time is "computationally expensive and requires a lot of GPU RAM". The authors report "instabilities and out-of-memory issues … for larger memory sizes with deeper BPTT unrolls".
- **PPLM.**
  - The LM (GPT-2 345M) is frozen. Only the attribute model is trained, and for bag of words nothing is.
  - Cost per generated token: m extra forward and backward passes through the LM, to the key/value cache. The paper gives no wall-clock figure.
  - General knowledge, not read here: later work (for example FUDGE and GeDi) describes PPLM as much slower than plain decoding.

## Results

- **RMT.**
  - Copy and reverse: solved up to 9 segments where Transformer-XL fails.
  - Quadratic equations, 6 segments, memory 30: 0.99 vs 0.93 for Transformer-XL.
  - WikiText-103, segment 150:
    - RMT (memory 10, backprop through 3 segments): 25.04 perplexity, against 24.68 for Transformer-XL with memory 75.
    - Transformer-XL + RMT (150 + 10): 23.99, the best.
  - Segment 50: RMT with memory 1 matches Transformer-XL with memory 10.
  - Hyperpartisan F1 with RoBERTa + RMT: 98.11 at 4 segments, state of the art.
  - Attention maps show learned write, read and rewrite (read memory → write memory) patterns.
- **PPLM.**
  - Topic (human-rated): 11.1% uncontrolled, 46.9% with gradient control, 51.7% with gradient control plus reranking. That is comparable to CTRL (50.0%), which needed retraining.
  - Sentiment accuracy (human):

    | Condition | Accuracy |
    |---|---|
    | Uncontrolled | 19.3% |
    | Gradient control (BC) | 39.6% |
    | Gradient control + rerank (BCR) | 73.7% |
    | CTRL | 76.7% |

  - Fluency: BC drops to 2.79 against 3.54 uncontrolled; BCR holds 3.29.
  - Detoxification under adversarial triggers: average toxicity falls from 63.6% (GPT-2) to 4.6% with a toxicity classifier plugged in.

## Failure modes and limits

- **RMT.**
  - Needs backprop through time and fine-tuning of the backbone.
  - Associative retrieval degrades at 5 segments, where Transformer-XL passes it.
  - Gains saturate beyond 5–10 memory tokens.
  - The state is whatever the transformer chooses to write; there is no externally driven dynamics.
- **PPLM.**
  - Left unchecked, it produces "adversarial or fooling examples" as text drifts into low-probability regions, hence the KL and fusion terms.
  - When the step size α is too large, it "degenerate[s] towards repeating certain keywords".
  - BC alone costs noticeable fluency.
  - The attribute is a fixed target class, not a time-varying state.
  - Cost per token is several backward passes through the full LM, which is incompatible with a real-time 8B model on an M1 Pro. That is my inference from the m forward/backward passes per token; the paper reports no timing.
- **For this project, the two templates for write-back to a frozen backbone.**
  - RMT pattern, *state as extra key/value positions*. It works with an unmodified backbone but was only shown with backbone fine-tuning. In a frozen MiniCPM-o the injected positions would have to be produced by an outside network, in effect prefix or KV injection driven by the state.
  - PPLM pattern, *state edits the KV history ΔH_t online*. Fully frozen and per-token. But each step is a gradient optimisation, and the edit is driven by a fixed attribute model, not by a recurrent state.
  - A feed-forward amortisation, ΔH_t = g(state_t, H_t), is the obvious cheaper relative. Neither paper tests it.

## Sources

- Bulatov, Kuratov, Burtsev. Recurrent Memory Transformer. NeurIPS 2022. https://arxiv.org/abs/2207.06881 (v2 PDF read)
- Dathathri, Madotto, Lan, Hung, Frank, Molino, Yosinski, Liu. Plug and Play Language Models: A Simple Approach to Controlled Text Generation. ICLR 2020. https://arxiv.org/abs/1912.02164 (PDF read)
