# Chu et al. 2025: "UniLS: End-to-End Audio-Driven Avatars for Unified Listening and Speaking"
Citation: Xuangeng Chu, Ruicong Liu, Yifei Huang, Yun Liu, Yichen Peng, Bo Zheng. "UniLS: End-to-End Audio-Driven Avatars for Unified Listening and Speaking." arXiv:2512.09327v2, 10 Dec 2025 (v2 30 Mar 2026); CVPR 2026. Link: https://arxiv.org/abs/2512.09327
Read: arXiv v2 HTML, §3 (motivation analysis), §4 (codec, two-stage training) in full, §5 data, metrics, ablation and real-time prose, App. 7 (audio-free generator evaluation).
Topic: 5, generative models of dyadic face-to-face interaction

## Idea in plain words
Training an avatar end to end on both people's audio gives a dead, poker-faced listener. The reason: audio features cluster tightly with *speaking* motion but only loosely with *listening* motion, so the listening branch collapses to low-variance output. UniLS's answer is to treat listening as **an internal motion prior modulated by external audio**. Stage 1 trains an audio-free autoregressive generator on about 550 h of unpaired talking video, which learns spontaneous blinks, small nods and micro-expressions from past motion and a style code alone. Stage 2 adds two cross-attention layers per block (one to own audio, one to partner audio) and fine-tunes the stage-1 backbone with LoRA on about 660 h of Seamless Interaction, so audio modulates the prior without overwriting it.

## Core equations
Stage 1, audio-free next-chunk generator:
$$\hat M_{t:2t}=\mathcal G(M_{1:t},\mathbf s),\qquad \mathcal L=\sum_{t=1}^{T}\|\hat M_{t:2t}-M_{t:2t}\|$$
$M$: FLAME expression + pose (jaw, head, eye gaze) chunk; $\mathbf s$: learned speaker style embedding.

Stage 2, dual-audio modulation (new cross-attention layers trained from scratch, backbone through LoRA):
$$\hat M_{t:2t}=\mathcal G(M_{1:t},\mathbf a^{A}_{1:t},\mathbf a^{B}_{1:t},\mathbf s)$$
$\mathbf a^A$: own audio; $\mathbf a^B$: partner audio (frozen wav2vec features); roles are swapped to generate the other person.

Multi-scale residual VQ codec over 100-frame windows (scales [1, 5, 25, 50, 100], 256 codes of dimension 64):
$$\mathbf c^{(l+1)}=\mathrm{Interp}(\mathrm{Quant}(\mathbf f^{(l)}),k_l),\qquad \mathbf f^{(l+1)}=\mathbf f^{(l)}-\mathbf c^{(l+1)}$$

## What it can do that earlier methods could not
- DualTalk needs the partner's motion (not end to end); ARTalk is speak-only. UniLS generates both roles from two audio streams, causally, and keeps the listener alive.
- Ablations: without stage 1, listening dynamics metrics (upper-face, head-pose, jaw dynamic deviation) and FID all worsen; training stage 1 only on the conversational data (no multi-scenario video) is worse than with it; a single cross-attention on mixed audio hurts lip metrics. Run free with no audio at all, the stage-1 generator already produces natural temporal variation (App. 7). Table values were not extracted.
- 560.6 FPS on one RTX 5090 (DualTalk not runnable end to end).

## Compute at inference
- Chunk-autoregressive Transformer over multi-scale codes with two cross-attentions per block; 560 FPS on an RTX 5090, so far below 1 ms per frame. Training: about 40 H200 GPU-hours. No test-time backprop.

## Relevance here
- **Rich internal state:** the empirical point matters for the project. A listener's face is mostly *self-generated* (internal dynamics), only loosely driven by the partner's audio. An agent whose face is a pure function of input will look dead while listening; it needs an autonomous dynamical prior that the partner then modulates.
- The two-stage recipe (learn the autonomous prior on unpaired data, then add partner-conditioned cross-attention through low-rank adaptation) is a cheap way to keep self-dynamics intact while adding coupling. It also fits learning by living: the prior can come from the agent's own history and the coupling from the dyad.
- Caveats: audio-only partner input (no partner face); "internal prior" here is a motion prior, not an affective state. Results on its own Seamless-based split.
