# Hu et al. 2025: "Comba: Improving Bilinear RNNs with Closed-loop Control"
Citation: Jiaxi Hu, Yongqi Pan, Jusen Du, Disen Lan, Xiaqiang Tang, Qingsong Wen, Yuxuan Liang, Weigao Sun. "Comba: Improving Bilinear RNNs with Closed-loop Control." arXiv:2506.02475v5 (3 Jun 2025, rev. 3 Dec 2025). Link: https://arxiv.org/abs/2506.02475
Read: arXiv v5 HTML: abstract, §2.2 (bilinear RNNs), §3 (Table 3 control view, Eq. 5, Table 4 SPLR, output correction). Experiments (§4) skimmed for claims only; appendix not read.
Topic: 1 — new sequence and memory primitives beyond softmax attention

## Idea in plain words
Delta-rule memories (DeltaNet, Gated DeltaNet, RWKV-7, TTT) multiply the state by the input key when they correct themselves, so they are "bilinear" systems — linear in state and in input separately but not jointly. The authors read them through control theory: Mamba-2/GLA are open-loop (the state never feeds back into how input is written), delta-rule models are closed-loop (the stored prediction is subtracted before writing). Comba makes the feedback explicit in two places: the state transition becomes "a scalar decay minus a key-projection" (scalar-plus-low-rank, SPLR), with a separate gain for how strongly the state's own prediction is subtracted, and the output is corrected by reading the memory with (query − d·key) instead of the query alone. The output correction is a one-line change that the authors report lowers perplexity, and the SPLR transition trains about 2× faster than RWKV-7's diagonal-plus-low-rank.

## Core equations
Comba update and readout (Eq. 5):
$$S_t=S_{t-1}\big(\alpha_t-\tilde\beta_tk_tk_t^\top\big)+\beta_tv_tk_t^\top\in\mathbb{R}^{d_v\times d_k},\qquad o_t=S_t\big(q_t-d\,k_t\big)$$
$S_t$ memory; $\alpha_t\in(0,1)$ scalar forget gate; $\tilde\beta_t$ state-feedback strength; $\beta_t$ input gate; $d$ learned output-feedback factor (default 1 at ≥1.3B, 0.02 init for small models); $k_t$ L2-normalised.

Control-view table (Table 3): input $S_t=\alpha_tS_{t-1}+\beta_tv^{new}_tk_t^\top$ with feedback $v^{new}_t=v_t-P_t(S_{t-1})$ and output $o_t=S_tq_t-dP_t(S_t)$, where $P_t(S)=Sk_t$ (state projected on the current key). Gated delta rule = same input/feedback with $P_t(S)=\alpha_tSk_t$ and no output feedback.

Transition eigenvalues (Table 4): Comba-iplr $\alpha_t(I-2\tilde\beta_tk_tk_t^\top)$ has eigenvalues in $(-1,1)$; Comba-splr $(\alpha_t-\tilde\beta_tk_tk_t^\top)$ has eigenvalues in roughly $(-1,1)$ — negative eigenvalues come for free, which the state-tracking literature needs.

## What it can do that earlier methods could not
- Decouples "how much to decay" (α) from "how much to correct along the current key" (β̃) and from "how much to write" (β); GDN ties decay and correction multiplicatively.
- Output correction (query − d·key) is a cheap, model-agnostic readout fix; the authors relate it to MesaNet's query preconditioning $(H+\Lambda)^{-1}q$ and to Mamba's D skip term.
- Reported: better language and vision modelling than GDN/RWKV-7 at 340M/1.3B, 2× faster pretraining and half the memory of RWKV-7's DPLR kernel (numbers not transcribed by me).

## Compute at inference
Same as Gated DeltaNet: recurrent, constant state $d_v\times d_k$ per head; per token one $Sk$ product, one rank-1 update, one readout with a modified query — $O(d_kd_v)$. No backprop at test time.

## Relevance here
- Gives a control-theoretic vocabulary that fits the project's homeostatic framing: the memory is a feedback controller of its own prediction error; $\tilde\beta$ is the loop gain, α the leak. Stability conditions are eigenvalue bounds on $(\alpha-\tilde\beta kk^\top)$, easy to enforce.
- Output feedback (read with q − d k) is a principled way to read "what is new relative to what the current cue already explains" — potentially a surprise/contrast readout for affect.
- Caveat: incremental over GDN; evidence is perplexity-level. Use as a design option, not a new capability.
