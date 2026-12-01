# Guo et al. 2025: "Log-Linear Attention"
Citation: Han Guo, Songlin Yang, Tarushii Goel, Eric P. Xing, Tri Dao, Yoon Kim. "Log-Linear Attention." arXiv:2506.04761v3 (5 Jun 2025, rev. 1 Mar 2026). Link: https://arxiv.org/abs/2506.04761
Read: arXiv v3 HTML: abstract, §3.1–3.5 (Fenwick partition, Eq. 3–5, decoding, chunkwise algorithm, log-linear Mamba-2/GDN), §4 results text (MQAR, LM, per-position loss, NIAH). The decoding recurrence equation was garbled in the HTML extraction and is described in words below.
Topic: 1 — new sequence and memory primitives beyond softmax attention

## Idea in plain words
A linear-attention or SSM layer squeezes the entire past into one fixed-size state; softmax attention keeps every token. Log-linear attention keeps a logarithmic number of states: the past is split into buckets of sizes 1, 1, 2, 4, 8, … (a Fenwick tree, i.e. by binary digits of the current time), so recent tokens are held at fine resolution and older ones in progressively coarser summaries. Each bucket has its own linear-attention (or Mamba-2 / Gated DeltaNet) state, and the query reads all buckets with data-dependent weights λ per level, so the model can choose which timescale to listen to. When a new token arrives, it enters the finest bucket and full buckets merge upward, like carrying in binary addition. Memory grows as O(log T) and training cost as O(T log T).

## Core equations
Output as a weighted read of multi-scale bucket states (Eq. 3):
$$o_t=\sum_{\ell=0}^{L-1}\lambda_t^{(\ell)}\,q_t^\top\Big(\sum_{s\in\mathcal B_t^{(\ell)}}v_sk_s^\top\Big)=\sum_{\ell=0}^{L-1}\lambda_t^{(\ell)}\,q_t^\top S_t^{(\ell)}$$
$\mathcal B_t^{(\ell)}$ the level-$\ell$ bucket of the prefix $[0,t)$ under Fenwick partitioning (size $2^{\ell-1}$ for $\ell\ge1$, plus a size-1 sentinel); $L=O(\log T)$; $S_t^{(\ell)}\in\mathbb{R}^{d\times d}$ that bucket's state; $\lambda_t^{(\ell)}\ge0$ per-level weights, a linear function of $x_t$. Equal $\lambda$ across levels collapses to ordinary linear attention.

Parallel (matrix) form (Eq. 4) and gated variants (§3.4):
$$O=(QK^\top\odot M^{\mathcal H})V,\qquad M^{\mathcal H}_{ts}=\lambda_t^{\ell(t,s)}\ (s\le t);\qquad O_{\text{LL-Mamba2}}=(QK^\top\odot M^{\mathcal S}\odot M^{\mathcal H})V$$
$M^{\mathcal S}_{ij}=\prod_{k=j+1}^i\alpha_k$ the usual gated (semiseparable) decay mask; $M^{\mathcal H}$ a hierarchical (HODLR-type) matrix. Log-linear GDN multiplies the same $M^{\mathcal H}$ into the delta-rule's parallel form.

Decoding (§3.2, in words): at step $t$, $v_tk_t^\top$ enters level 0; levels up to $\mathrm{lssb}(t)$ (least significant set bit of $t$) are summed and promoted to the next coarser level; when $t$ is a power of two a new level appears.

## What it can do that earlier methods could not
- Sub-linear but growing memory with explicit multi-resolution access, as a drop-in lift of any chunkwise linear-attention layer (Mamba-2, GDN).
- ~800M models, 50B tokens, 16K context: log-linear GDN beats linear GDN on perplexity and all but one commonsense task and beats a layer-matched Transformer on all reported metrics; per-position loss is lower at all positions for both lifted models; NIAH: log-linear Mamba-2 improves 8/9 single-needle and 8/9 multi-needle metrics, log-linear GDN improves all multi-needle metrics. A parameter-matched Transformer still wins on some long-context metrics.
- Extra parameters: <3% (Mamba-2), <0.4% (GDN). Custom kernel faster than FlashAttention-2 beyond 8K tokens.

## Compute at inference
Recurrent with $O(\log T)$ states: after $T$ steps, $\lceil\log_2T\rceil+2$ matrices of the base layer's size. At 10 Hz, a day (864k steps) needs ≈21 levels; a month (≈26M steps) ≈26 levels — i.e. ~25 matrices instead of 1. Per step $O(\log T)$ times the base cost (reading all levels) plus an amortised O(1) merge. No backprop at test time.

## Relevance here
- Rich internal state over months: a natural "multi-timescale memory of the relationship" — the last second, last minute, last hour, last day... each a compact summary, and the current context decides (via λ) which timescale to consult. Fits living with one person where both the moment and the history matter.
- The Fenwick merge is a free, deterministic consolidation schedule (fine → coarse), which could be replaced by a sleep-time consolidation (see behrouz-2026-language-models-need-sleep.md) without changing the read-out.
- Caveat: buckets are fixed by time, not by events; a salient moment from last week is averaged into its bucket with everything else. Combining with an event-driven cache (e.g. HOLA, arXiv:2607.02303; noted by another sweep agent in cui-2026-hola-hippocampal-linear-attention.md) or delta-rule per level helps.
