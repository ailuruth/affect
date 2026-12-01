# Cui 2026: "A Hippocampus for Linear Attention: An Exact Memory for What the Recurrent State Forgets"

Citation: Wanyun Cui. "A Hippocampus for Linear Attention: An Exact Memory for What the Recurrent State Forgets." arXiv:2607.02303, 2 Jul 2026. Link: https://arxiv.org/abs/2607.02303
Read: arXiv v1 HTML, §3 (delta rule background, semiparametric test-time regression, β·‖e‖ write score, sharpened read, GDN instantiation and overhead), §4.5 ablations (recency vs importance, read normalisation), §5 conclusion.
Topic: 3 — Continual learning for one agent living with one person (CLS-inspired architecture; complements the repo's DeltaNet / Gated DeltaNet / test-time-regression notes)

## Idea in plain words
A linear-attention / delta-rule recurrent state (DeltaNet, Gated DeltaNet — already in the repo) is a fixed-size associative memory: cheap and good at generalising, but once too many key–value associations compete, old exact facts get overwritten. HOLA adds a small "hippocampus" to each layer: a bounded cache of w = 64 exact key–value pairs, chosen not by recency but by how much each token changed the recurrent state when it was written — the delta-rule write magnitude β·‖e‖, i.e. the gated prediction error ("surprise"). Reading the cache uses a sharpened softmax (RMSNorm with learned scale on the cache path only), so it does near-exact retrieval instead of soft averaging. The output is the state's linear read plus a gated cache read. It is complementary learning systems inside one recurrent layer: compressive slow store plus a sparse, surprise-selected exact store.

## Core equations
Delta-rule state (Eq. 1; GDN adds a decay gate $\alpha_t$ to the prediction, §3.5):
$$S_t=S_{t-1}+\beta_t\,k_t\,e_t^\top,\qquad e_t=v_t-k_t^\top S_{t-1}\ \ (\text{GDN: }e_t=v_t-\alpha_tk_t^\top S_{t-1}),\qquad o^{\text{state}}_t=q_t^\top S_t$$
- $S_t\in\mathbb R^{d_k\times d_v}$: recurrent memory; $q_t,k_t$: unit-norm query/key; $v_t$: value; $\beta_t\in[0,1]$: write strength; $e_t$: residual (innovation).

Write score (Eqs. 5–6):
$$m_t=\|\beta_tk_te_t^\top\|_F=\beta_t\|e_t\|$$
- The cache keeps the exact $(k,v)$ of the top-$w$ tokens by $m_t$ seen so far ($w=64$ per layer); $m_t$ is fixed at write time, so the top-$w$ set is maintained online.

Semiparametric read (Eq. 3) with sharpened cache attention (Eq. 7):
$$o_t=q_t^\top S_t+\lambda_t\,o^{\text{cache}}_t,\qquad o^{\text{cache}}_t=\sum_{j\in\mathcal V_t}\mathrm{softmax}_j\!\big(\tilde q_t^\top\tilde k_j/\sqrt d\big)v_j,\quad \tilde q=\mathrm{RMSNorm}_\gamma(q),\ \tilde k=\mathrm{RMSNorm}_\gamma(k)$$
- $\lambda_t$: read-side mixing coefficient (a per-head cache gate); $\mathcal V_t$: cache + current block tokens + one null sink; RMSNorm keeps $\|\tilde q\|\approx\sqrt d$, giving logits ≈ $11\cos$ instead of ≈ $0.83\cos$ with unit-norm vectors (with which a perfect match gets only ~3.5 % of the mass among 64 entries). The state path keeps unit-norm keys so $I-\beta kk^\top$ stays stable.

## What it can do that earlier methods could not
- At 340M parameters / 15B tokens: Wikitext perplexity 27.32 (GDN) → 22.92 (HOLA), below a full-attention Transformer++ (26.88); LAMBADA 30.95 → 30.26; best linear in-context retrieval among compared models.
- Needle-in-a-haystack (RULER S-NIAH-1) at 32k tokens (16× training length): HOLA 0.58 vs GDN 0.14; the matched recency-cache control only 0.24 and Wikitext 25.04 — so selection by surprise, not having a cache, is what helps.
- Ablation: residual alone (‖e‖) or write strength alone (β‖v‖) as eviction score are both worse than the product β‖e‖. Read sharpening is the largest single lever (perplexity 70 → 60 in the small-model ablations, ~2× multi-key capacity).
- Earlier hybrids use sliding windows (StreamingLLM, NHA, RAttention), which cannot keep an old item because it mattered.

## Compute at inference
- Per token per layer: the GDN state update O(d_k d_v) plus attention over ≤ w + C cached pairs (w = 64): O((w+C)·d). Constant memory in sequence length: at 340M, cache ≈ 31 MB in bf16; peak decode memory 0.75 GB vs 0.72 GB for GDN, flat from 32k to 128k tokens. Only 12,480 extra trainable scalars. Recurrent; no test-time backprop (memory is written by the forward pass).

## Relevance here
- Rich internal state with episodic memory: a 10 Hz recurrent affect state could carry a small, fixed-size set of exact "moments" chosen by how much they changed the state (prediction error × gate) — a direct, cheap model of emotionally salient episodic memory. β is a learned gate, so arousal could modulate it, making salient moments more likely to be kept.
- The β‖e‖ rule is a parameter-free importance signal available in any delta-rule / Kalman-style learner (same quantity as the innovation in HiLoFi), so it can also decide what to replay or consolidate during a sleep phase.
- Caveat: language-model pretraining only; the cache is top-w over the whole history with no forgetting of stale surprises — for months of life it needs an ageing or consolidation rule. Single-author preprint.
