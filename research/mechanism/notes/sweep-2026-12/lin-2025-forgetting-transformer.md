# Lin, Nikishin, He & Courville 2025: "Forgetting Transformer: Softmax Attention with a Forget Gate"
Citation: Zhixuan Lin, Evgenii Nikishin, Xu Owen He, Aaron Courville. "Forgetting Transformer: Softmax Attention with a Forget Gate." ICLR 2025. arXiv:2503.02130v2 (3 Mar 2025, rev. 31 Mar 2025). Link: https://arxiv.org/abs/2503.02130
Read: arXiv v2 HTML: abstract, §3 (Eqs. 11–14, ALiBi connection, Pro block), §4.1–4.2 (setup, per-token loss results, forget-gate visualisation), §4.5 (component analysis, data-independent vs data-dependent gates). NIAH and downstream tables skimmed.
Topic: 1 — new sequence and memory primitives beyond softmax attention

## Idea in plain words
Recurrent models owe much of their quality to a forget gate; softmax attention has none. FoX adds one: each token computes a scalar forget value f in (0,1), and the attention logit between a query at time i and a key at time j is lowered by the sum of log f over the tokens in between. So attention to the past decays by a learned, input-dependent amount — a head can keep everything (f≈1) or look only locally (f small), and the decay can speed up at a topic change. It is a data-dependent, learnable version of ALiBi, needs no positional embedding, and drops into FlashAttention. In this repo it was already cited in mechanism/candidates/cascade-round-1.md as a decay driver, but not noted.

## Core equations
Forgetting Attention (Eqs. 11–13):
$$f_t=\sigma(w_f^\top x_t+b_f),\qquad o_i=\frac{\sum_{j\le i}F_{ij}\exp(q_i^\top k_j)v_j}{\sum_{j\le i}F_{ij}\exp(q_i^\top k_j)},\qquad F_{ij}=\prod_{l=j+1}^{i}f_l$$
$$O=\mathrm{softmax}(QK^\top+D)V,\qquad D_{ij}=\log F_{ij}=c_i-c_j,\ \ c_i=\textstyle\sum_{l\le i}\log f_l$$
$x_t$ layer input; $q,k,v$ query/key/value; $f_t$ scalar forget gate per head; $D$ lower-triangular additive logit bias (−∞ above the diagonal). Fixed $f^{(h)}=e^{-m_h}$ recovers ALiBi.

KV-shift in the "Pro" block (Eq. 14): $k_t=\mathrm{RMSNorm}(\alpha^{key}_t\tilde k_{t-1}+(1-\alpha^{key}_t)\tilde k_t)$, $\alpha^{key}_t=\sigma(w_k^\top x_t)$ — a data-dependent one-step token shift.

## What it can do that earlier methods could not
- Keeps the Transformer's exact retrieval from the whole context (unlike fixed-state RNNs) while adding learned, content-dependent recency. On 760M models / ~48B tokens / 16K training context, FoX beats the Transformer both within and beyond training length on per-token loss; recurrent baselines (Mamba-2, HGRN2, DeltaNet) plateau after ~5–10K tokens while FoX keeps improving.
- Data-dependent forget gate beats data-independent and fixed (ALiBi) gates in every tested configuration (360M ablation).
- Heads specialise: some decay strongly (local attention), others barely (global) — learned, visible in $F$.
- Follow-up (Lin et al. 2025, arXiv:2504.06949, abstract only): adaptive computation pruning drops keys whose accumulated decay makes them negligible, so FoX's effective memory becomes bounded where heads forget.

## Compute at inference
Not constant memory: a KV cache like a Transformer, $O(t)$ per step, plus one cumulative sum $c_i$ per head (negligible). With pruning of fully decayed entries the cache is bounded by the largest learned time constant. For a 10 Hz agent, a FoX head over a buffer of the last N event embeddings (N in the thousands) is cheap; no backprop at test time.

## Relevance here
- An attention-based episodic buffer with learned, input-driven forgetting: emotionally salient moments can be retained (f≈1 heads) while routine ones decay; topic or interaction-phase changes can trigger fast forgetting.
- Maps directly onto the decay-driver idea already in the repo's candidate mechanisms; gives the exact form (logit bias = cumulative log forget gate) and evidence that data-dependence matters.
- Caveat: memory grows with time unless pruned; for a months-long life it must be paired with consolidation into a fixed-size state (log-linear levels, delta-rule memory, or sleep-time distillation).
