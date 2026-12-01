# Kimi Team (Zhang, Lin, Yao, Hu, ... Yang, Du) 2025: "Kimi Linear: An Expressive, Efficient Attention Architecture"
Citation: Kimi Team, Yu Zhang, Zongyu Lin, Xingcheng Yao, Jiaxi Hu, Fanqing Meng, ..., Songlin Yang, ..., Zhilin Yang, Yulun Du (full list on arXiv). "Kimi Linear: An Expressive, Efficient Attention Architecture." Technical report, arXiv:2510.26692v2 (30 Oct 2025, rev. 1 Nov 2025). Link: https://arxiv.org/abs/2510.26692
Read: arXiv v2 HTML: abstract, §2.2 (linear attention / DeltaNet / GDN as online learning), §3 (KDA, Eq. 1, chunkwise algorithm overview), §4 (parameterisation, Eq. 10, hybrid layout, NoPE), §5.1 synthetic tasks, §5.6 efficiency. Scaling-law and RL sections skimmed only.
Topic: 1 — new sequence and memory primitives beyond softmax attention

## Idea in plain words
Kimi Delta Attention (KDA) is a fast-weight memory: a matrix S that maps keys to values and is corrected at every step by the delta rule (subtract what the memory currently predicts for this key, write the true value). Gated DeltaNet already added one forgetting number per head per step. KDA replaces that single number with a vector, so each key channel (each "row" of the memory) can forget at its own data-dependent rate. This gives the memory per-channel time constants that change with the input, i.e. some features are held for a long time and others refresh quickly, decided token by token. It is the sequence mixer in a 48B-parameter production model (3 KDA layers per 1 full-attention layer) that the authors report beats full attention under matched training.

## Core equations
Delta rule as online gradient descent (§2.2):
$$\mathcal{L}_t(S)=\tfrac12\|S^\top k_t-v_t\|^2,\qquad S_t=S_{t-1}-\beta_t\nabla\mathcal{L}_t(S_{t-1})=(I-\beta_tk_tk_t^\top)S_{t-1}+\beta_tk_tv_t^\top$$
Gated DeltaNet: $S_t=\alpha_t(I-\beta_tk_tk_t^\top)S_{t-1}+\beta_tk_tv_t^\top$ with scalar $\alpha_t\in[0,1]$.

KDA (Eq. 1):
$$S_t=(I-\beta_tk_tk_t^\top)\,\mathrm{Diag}(\alpha_t)\,S_{t-1}+\beta_tk_tv_t^\top\in\mathbb{R}^{d_k\times d_v},\qquad o_t=S_t^\top q_t$$
$S_t$ fast-weight state; $k_t,q_t\in\mathbb{R}^{d_k}$ (L2-normalised), $v_t\in\mathbb{R}^{d_v}$; $\beta_t=\sigma(W_\beta x_t)\in[0,1]$ write strength; $\alpha_t=f(W_\alpha^\uparrow W_\alpha^\downarrow x_t)\in[0,1]^{d_k}$ per-channel decay (low-rank projection, Mamba-style decay function $f$); $d_k=d_v=128$.

Output (Eq. 10): $o_t=W_o\big(\sigma(W_g^\uparrow W_g^\downarrow x_t)\odot\mathrm{RMSNorm}(\mathrm{KDA}(q_t,k_t,v_t,\alpha_t,\beta_t))\big)$ — low-rank sigmoid output gate.

## What it can do that earlier methods could not
- Per-channel, input-dependent forgetting inside an error-correcting memory (GDN has one decay per head; Mamba-2 has no delta correction). The transition stays "diagonal-plus-rank-one", for which they give a chunkwise algorithm cheaper than general DPLR (RWKV-7 style).
- Synthetic tasks (2 layers, 2 heads, dim 128): the authors report that KDA has the highest accuracy on palindrome, multi-query associative recall and a 64-stack push/pop state-tracking task as length grows from 256 to 2,048, converges significantly faster than GDN on palindrome and MQAR, and that Mamba-2 fails on all three in this setting (§5.1 text; plot values not transcribed).
- At 48B total / 3B active, Kimi Linear (3:1 KDA:MLA hybrid, no positional encoding in the attention layers) outperforms full MLA under the same recipe, with up to 75% less KV cache and up to 6× decoding throughput at 1M context; prefill/decoding latency is indistinguishable from a GDN hybrid.
- Theory follow-up (Siems et al. 2026, arXiv:2609.24797, read abstract only): letting KDA gates take values in [−1,1] and β in [0,2] ("Complex KDA") makes one KDA step realise 2D rotations; every orthogonal diagonal-plus-rank-one matrix is a CKDA transition and one layer tracks any finite subgroup of SO(3).

## Compute at inference
Recurrent, constant memory: per head a $d_k\times d_v=128\times128$ matrix (16k numbers). Per token per head: one matrix–vector product for the prediction $S^\top k$, one rank-1 update, an elementwise row scaling — $O(d_kd_v)$ FLOPs, ≈ 50–100k FLOPs per head. No backprop at test time (the "gradient step" is closed-form). Several heads at 10 Hz on a Mac: trivially cheap.

## Relevance here
- Rich internal state: per-channel decay is exactly a bank of learned, input-controlled time constants on a key–value memory — e.g. fast channels for momentary expressions, slow channels for the partner's dispositions, with the input deciding which to refresh.
- Learning by living: the delta rule is an online regression that stores "in context c, the partner does v" one-shot and overwrites stale associations; it runs forever with bounded state (with α<1).
- Reading the partner through its own body: keys could be the agent's own internal-state features, values the partner's observed expression; $S^\top k$ is then "what my state predicts they show".
- Caveat: the write strength β is a free learned gate, not tied to uncertainty; see hejabi-2026-voltic.md, which shows KDA's update is the isotropic-uncertainty special case of a Kalman filter and fails when associations change (volatile MQAR 48.8% vs 99.5% for Voltic).
