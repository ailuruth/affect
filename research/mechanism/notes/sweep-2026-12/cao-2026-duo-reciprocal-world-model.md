# Cao et al. 2026: "Duo: A Reciprocal World Model for Full-Duplex Interaction"
Citation: Hengyuan Cao, Biao Gong, Guoshan Lu, Qiyuan Zhang, Lin Liu, Yiding Tian, Yilei Jiang, Yuxin Ma, Chengzhang Wu, Kun Chen, Yiqian Xie, Ting Liu, Xin Zheng, Xijun Gu, Tianren Ma, Jiancheng Pan, Chi Zhang, Xuzhe Zheng, Siyi Li, Zhenzhong Lan. "Duo: A Reciprocal World Model for Full-Duplex Interaction." arXiv:2611.15131v1, 11 Nov 2026 (technical report). Link: https://arxiv.org/abs/2611.15131
Read: arXiv v1 HTML, §1, §3 (formulation, Intent Module, VAE, Realization Module), §4 (three training stages including DMD with dual rollout), §6 (streaming pipeline and KV management), §7 (human evaluation).
Topic: 5, generative models of dyadic face-to-face interaction

## Idea in plain words
Duo is a video-call agent that sees and hears the user and replies with generated video and stereo audio of a person, on one timeline cut into 17-frame chunks (about 0.71 s at 24 fps). An "Intent" module (a multimodal LLM with LoRA) reads the user's video and ASR text as they arrive. At every chunk it emits either `<wait>` or `<speak>` followed by text, so the timing decision is separate from the content. Its *hidden states* are passed to a "Realization" module, a causal audio-video diffusion Transformer. That module generates the next chunk of the agent's face and voice conditioned on those hidden states, the user's audio and video latents, a reference image, and its own previously generated chunks. The Realization module is distilled to 4 steps with distribution-matching distillation on **dual rollouts**: the frozen Intent module generates the last assistant turn itself, and the generator conditions on its own generated history, so training matches live use.

## Core equations
Chunk-wise reciprocal step:
$$C^{\phi}_k=(d,x^{v}_{u,<k},u_{t,<k},y_{<k}),\quad y_k\sim p_\phi(\cdot\mid C^{\phi}_k),\quad h_k=f_\phi(C^{\phi}_k,y_k)$$
$$C^{\theta}_k=(I_{\text{ref}},h_k,x^{v}_{u,<k},u_{a,<k},z^{a}_{<k},z^{v}_{<k}),\qquad (z^{a}_k,z^{v}_k)\sim p_\theta(\cdot\mid C^{\theta}_k)$$
$d$: global instruction; $x^v_u$: user video embeddings; $u_t$, $u_a$: user ASR text and audio; $y_k$: `<wait>` or `<speak>`+text; $h_k$: Intent hidden states; $z^a,z^v$: generated audio and video latents; $I_{\text{ref}}$: reference image of the agent.

Intent loss with action-aware weights:
$$\mathcal L_{\text{intent}}=-\mathbb E\!\left[\frac{\sum_{k,j}m_{k,j}w_{k,j}\log p_\phi(y_{k,j}\mid C^{\mathrm I}_k,y_{k,<j})}{\max(1,\sum_{k,j}m_{k,j}w_{k,j})}\right]$$
$w_{k,j}$: weight by token category (action vs content; idle wait vs wait during user speech; ordinary vs interruption opening), used to stop the model collapsing into always waiting; $m$: supervision mask. Histories are perturbed (truncated or repeated text, missed openings replaced by `<wait>`) with the loss masked, so the model learns to recover.

DMD update for the 4-step chunk-causal generator:
$$\kappa=\max\big(\langle|z_{\text{gen}}-\hat z_{\text{real}}|\rangle_w,\varepsilon_0\big),\quad z_{\text{DMD}}=\mathrm{sg}\Big[z_{\text{gen}}-\frac{\hat z_{\text{fake}}-\hat z_{\text{real}}}{\kappa}\Big],\quad \mathcal L_{\text{DMD}}=\tfrac12\sum_{m\in\{v,a\}}\lambda_m\mathrm{WMSE}(z^{m}_{\text{gen}},z^{m}_{\text{DMD}})$$
$\hat z_{\text{real}},\hat z_{\text{fake}}$: clean estimates from the frozen teacher and from a fake-score model fitted online to generator samples.

KV rule: for each chunk, 4 denoising passes *read* the committed KV; one extra clean forward on the generated latents *writes* KV for later chunks. The Intent module uses sliding-window KV, the Realization module uses periodic resets.

## What it can do that earlier methods could not
- Audio-video generators normally use a language model only as an instruction encoder. Here the language model decides participation every chunk from live audio and video, and its hidden states, not just its text, steer the face and voice. The result is a single system that can interrupt, wait, or keep talking while generating its own video.
- Human check (30 live cases × 6 binary criteria): 168/180 pass (93.3%). All language, intelligibility and identity checks pass; audio-visual emotional consistency 96.7%; lip sync 90.0%; content responsiveness 73.3% (failures need joint reading of speech and video, e.g. an indoor user reporting rain).
- This is a preliminary report: no baselines, no ablations of dual rollout, no timing metrics.

## Compute at inference
- One 8-GPU server: Intent on 4 GPUs with tensor parallelism (90–160 ms per chunk), Realization DiT on all 8 (200–450 ms at 768×576), VAE decoding about 30 ms per 4-frame latent overlapped with the next Intent pass. Cycle-time target ≤ 708 ms per chunk. Bounded memory through KV windows and resets. Far beyond a single Mac.

## Relevance here
- **Structure, not scale:** separate (a) a participation decision `<wait>`/`<speak>` made every chunk from everything perceived, (b) a hidden-state handoff to the expressive generator, and (c) training on self-generated histories (dual rollout) so the expressive loop works on its own outputs. The project faces the same exposure-bias problem when a 10 Hz state drives a face that feeds back into the partner's reactions.
- Action-aware rebalancing (weighting rare "speak" openings and interruption openings) is a practical fix for duplex agents that learn to stay silent.
- Caveats: huge compute; no explicit internal or partner state; no quantitative comparison.
