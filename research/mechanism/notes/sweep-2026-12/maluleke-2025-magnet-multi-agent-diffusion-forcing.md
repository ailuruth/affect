# Maluleke et al. 2025: "Diffusion Forcing for Multi-Agent Interaction Sequence Modeling" (MAGNet)
Citation: Vongani H. Maluleke, Kie Horiuchi, Lea Wilken, Evonne Ng, Jitendra Malik, Angjoo Kanazawa. "Diffusion Forcing for Multi-Agent Interaction Sequence Modeling." arXiv:2512.17900v2, 19 Dec 2025 (v2 26 Mar 2026). Link: https://arxiv.org/abs/2512.17900
Read: arXiv v2 HTML, §1, §3 (representation, network, sampling strategies) in full, §4 results prose, App. A.1–A.5 (data, limitations, architecture, speed, extra results).
Topic: 5, generative models of dyadic face-to-face interaction

## Idea in plain words
MAGNet is one Transformer that models the body motion of $P$ interacting people as a grid of tokens, one token per person per time step (4 frames). Each token holds that person's VQ-VAE pose latent, their own step-to-step root motion, and the rigid transform from them to every other person, all in a per-frame ground-projected canonical frame. Training uses **diffusion forcing**: every token in the grid gets its own independently sampled noise level. At test time, which tokens are clean (observed) and which are noisy (to generate) is a free choice. The same weights therefore do partner inpainting, partner prediction, joint future prediction, in-betweening, and "agentic" sampling where each agent denoises only its own tokens conditioned on the others. Agentic sampling can run asynchronously, one agent after the other.

## Core equations
Motion token for agent $p$ at token step $i$:
$$\mathbf m^{p}_i=\big[\mathbf z^{p}_i;\ \Delta\mathbf T^{\text{can}_p}_i;\ \mathbf T^{\text{self}\to\text{partner}_1}_i;\dots;\mathbf T^{\text{self}\to\text{partner}_{P-1}}_i\big]$$
$\mathbf z$: VQ-VAE pose latent (4-frame stride); $\Delta\mathbf T^{\text{can}}$: 9-D (6 rotation + 3 translation) step transform in the canonical frame; $\mathbf T^{\text{self}\to\text{partner}}$: 9-D relative transform to each other agent.

Independent per-token noising (cosine schedule):
$$\mathbf m^{p}_i(k^{p}_i)=\sqrt{\bar\alpha(k^{p}_i)}\,\mathbf m^{p}_i+\sqrt{1-\bar\alpha(k^{p}_i)}\,\boldsymbol\epsilon^{p}_i,\qquad k^{p}_i\overset{\text{iid}}{\sim}\{0,\dots,K\}$$
The denoiser $f_\phi$ predicts all clean tokens $\hat{\mathbf M}_0$ from the noisy grid and the per-token noise levels, with a learned agent-identity embedding $\psi(p)$ and temporal RoPE. Loss: Huber on $\mathbf M_0$.

Kinematic consistency of predicted inter-agent transforms:
$$\mathcal L_c=d_T\Big(\hat{\mathbf T}^{\text{self}\to\text{partner}},\ (\Delta\hat{\mathbf T}^{\text{self}})^{-1}\,\hat{\mathbf T}^{\text{self}\to\text{partner}}_{-1}\,\Delta\hat{\mathbf T}^{\text{partner}}\Big)$$
$d_T$: geodesic rotation distance plus L1 translation; the subscript $-1$ marks the previous token step.

Sampling modes (all from the same model):
$$\text{partner prediction: } P(A_{t:t+L}\mid A_{0:t-1},B_{0:t-1});\qquad \text{asynchronous agentic: } P(A_t\mid A_{<t},B_{<t})\ \text{then}\ P(B_t\mid A_{\le t},B_{<t})$$
An "offset" between when agent A's and agent B's tokens start denoising sets how reactive B is: smaller offsets give more responsive motion, larger offsets smoother but less reactive motion.

## What it can do that earlier methods could not
- Previous interaction generators are task-specific (ReMoS: inpainting; Duolando: follower given leader; Ready-to-React: agentic only) and fixed to two people through pairwise cross-attention. One MAGNet model covers all these tasks and runs with 2–4 people without architectural change.
- DuoBox partner prediction against Ready-to-React: FD 0.067 vs 0.181, interpenetration 0.019 vs 0.309. Ultra-long (1800 frames) dyadic rollout: FD 2.781 vs 24.810, with no drift apart.
- Embody3D, 2→4 people: FD 0.298→0.590 (nearest-neighbour retrieval: 0.659→2.143).
- Removing the explicit pairwise transforms nearly triples interpenetration (0.116→0.342); removing the VQ-VAE gives FD 86 times worse.

## Compute at inference
- 30-step DDIM per window; up to 56 FPS for partner and dyadic prediction on one RTX A6000 (one frame under 18 ms). Autoregressive windows with overlap. Standard post-norm Transformer encoder. No test-time backprop.
- Token count grows as $P\cdot T'$ and token width as $d_{\text{vq}}+36P$ (the transforms), so attention cost grows quadratically in agents times time.

## Relevance here
- **Reading the partner through its own body:** this is the cleanest generative realisation of "one model of interaction dynamics, used both to act and to predict the other". The same denoiser that generates my tokens, run on the partner's slots, is the partner model. Diffusion forcing makes "observed vs to-be-predicted" a per-token switch, so the agent can predict the partner's next behaviour, its own, or both, from one network.
- The asynchronous agentic mode (A at $t$, then B conditioned on A at $t$) with a tunable denoising offset is a concrete knob for reactivity versus smoothness.
- Caveats: body motion only (no face, no audio, no internal state); trained on mocap datasets; the 30 DDIM steps are heavy for a Mac at 10 Hz unless distilled. The relative-transform trick is specific to spatial bodies; for faces the analogue would be partner-relative gaze direction.
