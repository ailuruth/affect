# Wei, Sun & Zhao 2026: "Human-JEPA: A Human-Centric Vision Model that Perceives and Anticipates"
Citation: Hui Wei, Licai Sun, Guoying Zhao. "Human-JEPA: A Human-Centric Vision Model that Perceives and Anticipates." arXiv:2608.21160v1 (21 Aug 2026). Link: https://arxiv.org/abs/2608.21160
Read: arXiv v1 HTML, abstract, §3 (Eqs. 1–2, anchoring, forecasting masks, mixing), §4.1 setup, §4.3 anticipation (Table 3 and direct predictor readout). Ablation section §4.4 read by headings only.
Topic: 4 — world models and latent prediction (bodies, people)

## Idea in plain words
The authors specialise a released general video JEPA (V-JEPA 2.1-L) to people by continuing its self-supervised training on human video (Kinetics clips filtered to full bodies and to two engaged people, plus dance and person crops). They found two problems. Simply continuing training silently destroys the dense, per-patch features the model started with, and the training loss does not show it. And the standard "mask random space-time blocks" objective lets the model cheat by copying appearance from other frames, so continued training mostly strengthens a copy task. The fixes: (1) the dense part of the loss is distilled from a frozen copy of the initial network rather than from the drifting EMA teacher (an anchor), and (2) the mask becomes a pure past-to-future split: see the first half of the clip, predict the latents of the second half. The predictor trained this way is a real forecaster in the model's own embedding space.

## Core equations
Stock V-JEPA 2.1 continued-pretraining loss (Eq. 1) and the anchor:
$$\mathcal{L}=\big\|\hat z_{\rm msk}-\mathrm{sg}[f_{\bar\theta}(x)]_{\rm msk}\big\|_1+\lambda\big\|\hat z_{\rm ctx}-\mathrm{sg}[A(x)]_{\rm ctx}\big\|_1,\qquad \hat z=g_\phi(f_\theta(x_{\rm ctx}))$$
$f_\theta$ student encoder; $g_\phi$ predictor; $f_{\bar\theta}$ EMA teacher; $A$ context-target network: stock $A=f_{\bar\theta}$, Human-JEPA $A=f_0$ (frozen initial network); "msk" masked tokens, "ctx" visible tokens (multi-layer dense targets).

Forecasting mask (Eq. 2, described in text): context = first half of the temporal tubelets, target = second half; the masked-prediction term then requires continuation, not interpolation; the anchored context term is unchanged. Optional per-batch mixture with block masks, probability $p_i$ of the forecasting family at step $i$.

## What it can do that earlier methods could not
- First released video-JEPA predictor head that does not hurt anticipation: on NTU-120 early action (first half observed), base V-JEPA 2.1-L encoder 78.91 vs encoder + its shipped head 75.93 (−2.98); Human-JEPA 79.93 vs 79.99 (+0.06). The authors state that at this observation fraction the rollout adds essentially nothing over the encoder alone.
- Direct readout: on 20 held-out Kinetics clips, predicted second-half latents agree with the true continuation at 0.873 cosine vs 0.798 for holding the last observed latent fixed (persistence) and 0.735 against a different clip's future; margin grows from 0.057 at 0.5 s to 0.087 at 2 s; the forecast retrieves the exact target moment 40% of the time (chance 0.6%).
- Frozen probes lead pixel-anchored human specialists (Sapiens2-0.8B, HAP) on pose and person re-identification at 2.7x fewer parameters, while conceding high-resolution parsing; general action retention drops (K700 54.7 → 51.8).

## Compute at inference
ViT-L video encoder (~0.3B params) on 16 frames at 4 fps, 256 px, plus a predictor: far beyond a 10 Hz budget on a Mac for continuous use; usable as an offline teacher or at low rate. Training: 200 epochs, 4 GPUs. No test-time backprop.

## Relevance here
- Learning by living: "anchor the dense targets to a frozen copy of the starting network" is a cheap, general guard against silent collapse when a pretrained perceptual model keeps training on one person's stream; the loss alone will not reveal the damage, so an anchor (or periodic probe) is needed.
- Reading the partner: past-to-future masking in the model's own latent space is the right pretext for anticipating a person's next 0.5–2 s; the persistence comparison (0.873 vs 0.798) is the kind of skill-over-persistence number the project should demand from any partner predictor.
- Caveat: Kinetics clips, not face-to-face conversation; faces are a small part of the frame; the anticipation gain over the encoder alone is nil on the action benchmark.
