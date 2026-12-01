# Hejabi, Dehghani & Piray 2026: "Voltic: Distinguishing Volatility from Stochasticity in Recurrent Memory"
Citation: Parsa Hejabi, Morteza Dehghani, Payam Piray. "Voltic: Distinguishing Volatility from Stochasticity in Recurrent Memory." arXiv:2610.05700v1 (5 Oct 2026). Link: https://arxiv.org/abs/2610.05700
Read: arXiv v1 HTML: abstract, §1–3 complete (Eqs. 1–9), §4.1–4.3 and §4.5 (Table 1 MQAR, variance ablation, LM, throughput), §5. Appendices not read.
Topic: 1 — new sequence and memory primitives beyond softmax attention

## Idea in plain words
A recurrent key–value memory must decide, at each input, how strongly to overwrite what it holds. If the memory is treated as the posterior mean of a hidden, drifting matrix observed through noisy key-projections, the right write strength is a Kalman gain. That gain depends on two kinds of uncertainty that push in opposite directions: volatility (the true associations are changing, so write more) and stochasticity (this observation is noisy, so write less). The authors show that the gated delta rules used in Gated DeltaNet and Kimi Delta Attention are exactly this filter when uncertainty is the same in every key direction, with the learned write gate playing the role of the gain. Voltic keeps a per-coordinate (diagonal, or block-quasi-diagonal) uncertainty, makes both volatility and observation noise input-dependent, and so gets a vector-valued gain that remembers where the memory is uncertain — while keeping the delta-rule form and its fast kernels. It is directly built on Piray & Daw's volatility/stochasticity account of learning (piray-daw-2021-stochasticity-volatility.md in this repo).

## Core equations
Generative model per value column $j$ (Eq. 1):
$$z_{t,j}\mid z_{t-1,j}\sim\mathcal N\big(A_tz_{t-1,j},\,\mathrm{diag}(v_t)\big),\qquad x_{t,j}\mid z_{t,j}\sim\mathcal N\big(k_t^\top z_{t,j},\,s_t\big)$$
$Z_t\in\mathbb{R}^{N\times P}$ latent associations; $k_t\in\mathbb{R}^N$ unit key; $x_t\in\mathbb{R}^P$ value; $A_t=\mathrm{diag}(\alpha_t)$, $\alpha_t\in(0,1]^N$ decay; $v_t\in\mathbb{R}^N_{>0}$ volatility; $s_t>0$ stochasticity (observation noise). All are learned functions of the current token.

Kalman step and memory update (Eqs. 2–3):
$$P_t=A_tU_{t-1}A_t^\top+\mathrm{diag}(v_t),\quad \gamma_t=\frac{1}{s_t+k_t^\top P_tk_t},\quad g_t=\gamma_tP_tk_t,\quad U_t=P_t-g_tk_t^\top P_t$$
$$M_t=(I-\gamma_tP_tk_tk_t^\top)A_tM_{t-1}+\gamma_tP_tk_t\,x_t^\top,\qquad o_t=M_t^\top q_t$$
$U_t$ posterior covariance shared by all columns; $g_t$ gain; $M_t$ memory (posterior mean); $q_t$ query.

Isotropic case $P_t=\rho_tI$ (Eq. 4) gives $g_t=\beta_tk_t$, $\beta_t=\rho_t/(s_t+\rho_t)$, i.e. exactly GDN/KDA:
$$M_t=(I-\beta_tk_tk_t^\top)\,\mathrm{diag}(\alpha_t)\,M_{t-1}+\beta_tk_tx_t^\top$$

Voltic-D, diagonal uncertainty $u_t\in\mathbb{R}^N$ (Eqs. 7–8):
$$p_t=\alpha_t^{\odot2}\odot u_{t-1}+v_t,\quad d_t=s_t+\textstyle\sum_ip_{t,i}k_{t,i}^2,\quad g_t=(p_t\odot k_t)/d_t,\quad u_t=p_t-(p_t\odot k_t)^{\odot2}/d_t$$
Voltic-Q keeps the exact covariance within blocks of $Q$ tokens (with $A_t=I$) and zeroes off-diagonals at block boundaries (moment-matching projection).

## What it can do that earlier methods could not
- Separates "the world changed" from "this observation is wrong" inside a trainable sequence layer; the gain is a vector along the key axis carrying accumulated uncertainty, not a free per-head scalar.
- Controlled MQAR (2 layers, width 128; mean of K=16 and 64; Table 1): Standard / Volatile / Stochastic / Vol&Sto accuracy — Voltic-Q 100.0 / 99.48 / 87.61 / 72.89; Voltic-D 99.98 / 99.29 / 88.33 / 69.86; KDA 100.0 / 48.76 / 84.08 / 70.88; GDN-2 99.85 / 70.25 / 71.40 / 65.12; xLSTM(mLSTM) 99.95 / 86.39 / 84.52 / 66.78; KLA 84.94 / 75.26 / 69.44 / 47.62; Mamba-3 SISO 11.67 / 5.14 / 4.84 / 1.55; Transformer 99.98 / 2.96 / 3.39 / 3.16 (the Transformer recovers much of this with a warm-up curriculum).
- Ablation: freezing volatility to a constant makes the covariance isotropic and accuracy collapses on every task, including Standard MQAR — anisotropy is what matters; freezing stochasticity mainly hurts Stochastic MQAR.
- 45M LMs: Voltic-Q has the highest eight-task average among seven recurrent models (spread ≈1 point), better retrieval beyond training length than gated baselines.

## Compute at inference
Recurrent, constant memory. State: memory $N\times P$ plus uncertainty $N$ (Voltic-D) per head. Extra cost per token $O(N)$ (Voltic-D) or $O(QN)$ (Voltic-Q, Q=4) on top of the $O(NP)$ delta-rule update. Cached decoding: Voltic had the lowest per-token latency among the recurrent models tested at 45M/180M (H200). Training throughput 92.6% of KDA at batch 8, worse at small batch/long sequences (the uncertainty recursion is sequential). No backprop at test time.

## Relevance here
- Learning by living: this is the per-coordinate, input-dependent learning rate an agent needs when the partner changes (mood shift, new habit) versus when a single reading is noisy (occluded face, mumbled word). Volatility and stochasticity are affect-relevant latent variables in their own right (Piray & Daw link volatility to anxiety-like over-updating).
- Rich internal state: $u_t$ is an explicit, cheap, interpretable "how sure am I about each part of my model of you" vector that can feed the affective state (uncertainty → arousal) and be read out.
- Reading the partner through its own body: keys = agent's own state features; the gain decides how much each new observation of the partner rewrites the self→other map.
- Caveat: only 45M-scale evidence; rates are amortised from the input (no inference over $v,s$ from prediction errors — the authors deliberately drop that dependence to keep the update parallel). In a 10 Hz online agent we could restore that dependence (sequential is fine at our rate).
