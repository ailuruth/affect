# Bai et al. 2025: "Whole-Body Conditioned Egocentric Video Prediction" (PEVA)
Citation: Yutong Bai, Danny Tran, Amir Bar, Yann LeCun, Trevor Darrell, Jitendra Malik. "Whole-Body Conditioned Egocentric Video Prediction." arXiv:2506.21552v1 (26 Jun 2025). Link: https://arxiv.org/abs/2506.21552
Read: arXiv v1 HTML, §3 (action representation, Eqs. 1–4, CDiT modifications, inference/rollout), §4.1–4.2 (setup, Table 1), §4.5–4.6, §5 limitations and planning attempts.
Topic: 4 — world models and latent prediction (bodies, egocentric)

## Idea in plain words
PEVA learns how a person's own whole-body movement changes what they see. Each "action" is the change in 3D body pose between frames (root translation plus the rotation change of 15 upper-body joints, 48 numbers). Frames are encoded by a frozen Stable-Diffusion image autoencoder into latents, and a conditional diffusion transformer predicts the next frame latent from the last few frame latents and the body action; rollouts are autoregressive. Random time-skips (16 frames from a 32 s window, with the skip given as an input) teach both short and multi-second effects. Trained on Nymeria (egocentric video with full-body motion capture), it can imagine the first-person consequences of candidate arm or body movements and rank them against a goal image.

## Core equations
Factorised dynamics with Markov window (Eqs. 1–2):
$$P(s_{t+1}\mid s_{t},\dots,s_0,a_{T..0})\approx P(s_{t+1}\mid s_t,\dots,s_{t-k+1},a_t),\qquad s_i=\mathrm{enc}(x_i)$$
$x_i$ frame; $s_i$ frozen VAE latent; $a_t\in\mathbb{R}^{48}$ relative pose action (3 root translation + 15 joints x 3 Euler-angle deltas, pelvis-centred, normalised); $k$ context frames (3–15).

Denoising loss per transition (Eq. 3) and objective (Eq. 4):
$$\mathcal{L}_{{\rm simple},t}=\mathbb{E}_{\tau,\epsilon}\big\|\epsilon-\epsilon_\theta(\sqrt{\bar\alpha_\tau}s_{t+1}+\sqrt{1-\bar\alpha_\tau}\epsilon,\ c_t,\ \tau)\big\|^2,\qquad \mathcal{L}=\sum_t\mathcal{L}_{{\rm simple},t}+\lambda\mathcal{L}_{{\rm vlb},t}$$
$c_t=(s_t,\dots,s_{t-k+1},a_t)$; $\tau$ diffusion step; actions enter via AdaLN; loss applied to every prefix of a 16-frame sequence in one pass (causal masks).

Planning: sample candidate action sequences, roll out, score final frame by LPIPS to a goal image (or CEM as in Navigation World Models).

## What it can do that earlier methods could not
- Conditions egocentric prediction on high-dimensional whole-body kinematics rather than the velocity/heading actions of Navigation World Models (Bar et al. 2025). Single-step 2 s ahead: LPIPS 0.303, DreamSim 0.193, FID 62.3 vs CDiT 0.313/0.202/63.7 and Diffusion Forcing 0.352/0.244/73.1. 16 s rollouts degrade gradually (DreamSim 0.178 at 1 s to 0.390 at 16 s).
- Counterfactual "what would I see if I moved my left/right arm like this" for action selection; the authors call planning preliminary (only arm actions, image-similarity goals).

## Compute at inference
Diffusion transformer up to CDiT-XXL (32 layers) over VAE latents, many denoising steps per frame, 4 fps body sampling: generative and heavy, not 10 Hz on a laptop. No test-time learning.

## Relevance here
- Conceptual template for "my body causes my sensations": a forward model from own pose change to own visual input, i.e. the self-part of self/other distinction. For the project the cheap analogue is a JEPA-style forward model from the agent's own facial/vocal action to its own camera/mic embedding change, not a pixel generator.
- The action representation (pelvis-centred, per-joint deltas in the kinematic tree, plus an explicit time-skip input for multi-second effects) is directly reusable for representing the partner's body/head motion as "actions" in a partner model.
- Caveat: no social content (single person in environments), pixel-generative and offline; gives no anti-collapse mechanism (frozen VAE).
