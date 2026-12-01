# Chen et al. 2026: "MindFlow: Harmonizing Cognitive Semantics and Acoustic Dynamics for Facial Animation Generation in Dyadic Conversations"
Citation: Hejia Chen, Haoxian Zhang, Xu He, Xiaoqiang Liu, Pengfei Wan, Shoulong Zhang, Shuai Li. "MindFlow: Harmonizing Cognitive Semantics and Acoustic Dynamics for Facial Animation Generation in Dyadic Conversations." arXiv:2606.27779v1, 26 Jun 2026; accepted at ECCV 2026. Link: https://arxiv.org/abs/2606.27779
Read: arXiv v1 HTML, §3 (formulation, Ventral and Dorsal modules) in full, §4 implementation, comparison and ablation prose, App. 0.B (full Ventral prompt; Dorsal drift fixes).
Topic: 5, generative models of dyadic face-to-face interaction

## Idea in plain words
MindFlow runs two loops at two rates. A slow "Ventral" loop feeds 1.5 s chunks of the mixed dyadic audio to a multimodal LLM (the text cites MLLMs generically; the only audio MLLM in the reference list is the Qwen3-Omni report, so it is probably that model, but the paper does not name it in the method). The LLM is prompted to output one emotion label for the target person at the end of each chunk. Its own previous labels are kept in the context ("Chain-of-State") so the label evolves smoothly instead of being reclassified from scratch. A fast "Dorsal" loop is an autoregressive Transformer with a flow-matching head that outputs 25 fps ARKit blendshapes and head pose. It is conditioned on the latest label, which is reused until the next one arrives, and on the two separate audio tracks. The Dorsal module interleaves self and partner audio tokens instead of mixing them. The paper shows that its motion queries learn, without supervision, to attend to the self track while speaking and to the partner track while listening.

## Core equations
Two-rate decomposition ($w$ = chunk length, $k=\lfloor t/w\rfloor$):
$$S^{k}_a=\mathrm{Ventral}\big(A^{\le k}_a,A^{\le k}_b,S^{<k}_a\big),\qquad M^{t}_a=\mathrm{Dorsal}\big(A^{\le t}_a,A^{\le t}_b,M^{<t}_a,S^{\lfloor t/w\rfloor}_a\big)$$
$A_a,A_b$: own and partner audio; $S_a$: emotion state of person $a$ (one of 8 labels from a prompted MLLM); $M_a$: facial motion.

Selective acoustic injection (interleaved, not fused, audio context):
$$A_{\text{ctx}}=\mathrm{Interleave}(A_a,A_b),\qquad F_{\text{inject}}=\mathrm{Softmax}\!\Big(\frac{Q_mK_{\text{ctx}}^{\top}}{\sqrt d}\Big)V_{\text{ctx}}$$
$Q_m$: queries from the motion history; the baseline it replaces is $\mathrm{Attn}(H_m,\mathrm{MLP}(\mathrm{Concat}(A_a,A_b)))$.

Flow-matching head:
$$\mathcal L_{\text{flow}}=\mathbb E\big\|v_\theta(Z_\tau,\tau\mid C)-(Z_1-Z_0)\big\|^2,\qquad C^{t}_a=\mathrm{Backbone}(M_{<t},S^{t}_a,A_{\text{ctx}})$$
5 Euler steps at inference. The emotion embedding is appended to the motion sequence at $t=wk$ and seen causally by later frames.

Drift fixes (App. 0.B): predict head angular velocity instead of absolute Euler angles; perturb the teacher-forced history, $M^{\text{noised}}=(1-\sigma)M+\sigma N$ with $\sigma\in[0.01,0.05]$ in training and 0.02 at inference.

## What it can do that earlier methods could not
- Earlier LLM-guided listeners (e.g. CustomListener) reason per sentence on transcripts, so reactions come late and lose prosody. MindFlow updates a state every 1.5 s directly from audio, and the Dorsal loop never waits for it.
- Ablation: an evolving Ventral state gives lower FD and MSE on VICO listening than random or fixed (sentence-level ground-truth) states. The chunk length trades accuracy (longer is better) against perceived synchrony (shorter is better); 1.5 s was chosen by user study.
- The interleaved injector improves lip sync when transplanted into Audio2Photoreal (A2P) too. A bidirectional A2P with the injector still beats the causal MindFlow, as expected.
- Streaming autoregressive generation runs for 2 min without the fixed 10 s windows of DualTalk and A2P. Table numbers were not extracted.

## Compute at inference
- Ventral: one MLLM call per 1.5 s chunk, 1.38 ± 0.10 s per chunk, so it barely keeps up. Dorsal: real-time 25 fps autoregressive Transformer (6 blocks) + 5-step MLP flow head. The whole system needs 59 GB of VRAM; memory does not grow over 2-minute sequences. No test-time backprop.

## Relevance here
- **Rich internal state at 10 Hz, expression at 25 fps:** the architecture is a concrete instance of a slow state process feeding a fast motor process asynchronously, with "reuse last state until the next arrives". This is the scheduling pattern the project needs between a ~10 Hz internal state and a face renderer.
- **Reading the partner:** the emergent self/partner attention switch is evidence that a single attention layer over *separate* self and partner streams can learn speaking/listening role gating without labels.
- Caveats: the "state" is a single categorical label from a prompted foundation model; nothing is learned online and the label set is fixed. The slow loop costs most of a 59 GB budget. The paper provides the mechanism pattern, not a usable state model.
