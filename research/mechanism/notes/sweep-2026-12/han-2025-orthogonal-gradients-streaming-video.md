# Han et al. 2025: "Learning from Streaming Video with Orthogonal Gradients"

Citation: Tengda Han, Dilara Gokay, Joseph Heyward, Chuhan Zhang, Daniel Zoran, Viorica Pătrăucean, João Carreira, Dima Damen, Andrew Zisserman. "Learning from Streaming Video with Orthogonal Gradients." arXiv:2504.01961, 2 Apr 2025 (CVPR 2025). Link: https://arxiv.org/abs/2504.01961
Read: arXiv v1 HTML, §3 (method, Algorithms 1–2), §4.1–4.3 (DoRA on one video, VideoMAE, future prediction; Tables 1–2), appendix headings.
Topic: 3 — Continual learning for one agent living with one person

## Idea in plain words
When a network learns from one continuous video in temporal order (instead of shuffled clips), consecutive mini-batches look almost the same, so consecutive gradients point the same way (cosine near 1). Ordinary optimisers then keep pushing in one direction and the representation collapses or drifts. The fix is geometric: before each step, remove from the current gradient its component along a running average of recent gradients, and update only with what is new. If the stream is effectively i.i.d., the projection removes almost nothing; if the stream is highly redundant, the step becomes small and points only in the new direction. It is a drop-in change to SGD or AdamW.

## Core equations
Orthogonal gradient against the previous gradient (Eqs. 1–2):
$$u_t=g_t-\mathrm{proj}_{g_{t-1}}g_t,\qquad \mathrm{proj}_{g_{t-1}}(g_t)=\frac{g_t\cdot g_{t-1}}{g_{t-1}\cdot g_{t-1}}\,g_{t-1}$$
- $g_t=\nabla_\theta\mathcal L_t$: gradient on the current batch (consecutive clips of one video).

Practical form with an EMA of raw gradients (Eqs. 3–4, Algorithm 1):
$$c_t=\beta c_{t-1}+(1-\beta)g_t,\qquad u_t=g_t-\mathrm{proj}_{c_{t-1}}g_t,\qquad \theta_t=\theta_{t-1}-\eta\,u_t$$
- $c_t$: EMA of the *original* gradients (not of $u_t$), $\beta=0.9$ by default; $\eta$: learning rate. In Orthogonal-AdamW, $u_t$ replaces $g_t$ as input to Adam's first/second moments.

## What it can do that earlier methods could not
- Sequential self-supervised training on one long walking-tour video (DoRA, ViT-S, DINO-ImageNet init; ImageNet linear probe / kNN top-1): AdamW collapses to 6.1 / 1.8; Orthogonal-AdamW keeps 64.5 / 51.8 (the DINO init itself scores 74.4 linear probe). From random init: 3.5 → 8.2 linear probe; from VideoMAE-SSV2 init: 7.9 → 11.2.
- VideoMAE pretraining with videos streamed in order: consistent gains over AdamW, e.g. SSV2 pretraining, batch-along-time, linear probe 16.4 → 18.4 and attentive probe 46.1 → 48.0; also slightly better on shuffled clips.
- Future-frame prediction on Ego4D streams (in-stream test-time adaptation): improvements in pixel MSE over the RMSProp baseline reported in Table 3 (numbers not copied here).
- Earlier stream-learning work handled the correlation with replay buffers or by shuffling; this needs no buffer.

## Compute at inference
- One extra vector of size P (the EMA $c_t$) and two dot products per step: O(P), negligible next to backprop. Stateless otherwise; no replay. It is a test-time learning method (backprop every step).

## Relevance here
- Learning by living: the agent's camera/mic stream of one person is the extreme case of temporally correlated data (same room, same face, minutes of near-identical frames). This optimiser change is the simplest known guard against the drift/collapse that ordinary Adam shows on such streams, and it costs almost nothing.
- Natural "novelty gate": $\|u_t\|/\|g_t\|$ is a free scalar measure of how much new learning signal the current moment carries — a candidate input to an interest/boredom variable in the affect core.
- Caveat: results are representation-learning probes on public video, not personal streams; tested with batch sizes of 32 clips on GPUs, not batch size 1.
- Same idea in streaming RL: Nilaksh et al. 2026 (arXiv:2602.09396) use orthogonal gradient updates relative to the momentum target to stabilise a self-predictive auxiliary loss in streaming RL (abstract only).
