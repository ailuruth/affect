# Teotia et al. 2026: "STEER: Steerable Dyadic Head Avatars"
Citation: Kartik Teotia, Helge Rhodin, Hyeongwoo Kim, Marc Habermann, Christian Theobalt. "STEER: Steerable Dyadic Head Avatars." arXiv:2607.23840v1, 26 Jul 2026 (ACM TOG format). Link: https://arxiv.org/abs/2607.23840
Read: arXiv v1 HTML, §1, §3.1–3.5 (annotation, latent prior, control injection, training and streaming, avatar driving) in full, §4 experiments and §5 limitations. The supplement was not available.
Topic: 5, generative models of dyadic face-to-face interaction

## Idea in plain words
STEER is a causal flow-matching Transformer that generates one person's head and face motion from their own audio plus the partner's audio and partner motion. It exposes three controls: per-token gaze (contact/avert), per-token head rhythm (still/nod/shake/tilt) and a window-level 7-class emotion. The labels come from an automatic pipeline (trackers, kinematic decomposition, LibreFace) run on RealTalk video. The new operation is the **gap-driven residual**. Small "observer" heads read the network's hidden state and predict which behaviour it is already about to produce. Only the difference between the requested and the predicted behaviour is injected back as a zero-initialised residual. A request that matches what the model would do anyway therefore changes nothing. The model is distilled to 2 steps and runs live at 25 fps, driving a photoreal Gaussian head through a learned FLAME-to-avatar translator.

## Core equations
Causal latent flow matching over motion tokens:
$$\mathbf Z_\tau=(1-\tau)\boldsymbol\epsilon+\tau\mathbf Z_T,\qquad \mathcal L_{\text{flow}}=\mathbb E\big\|v_\theta(\mathbf Z_\tau,\tau,\mathbf c)-(\mathbf Z_T-\boldsymbol\epsilon)\big\|_2^2,\quad \mathbf c=\{\mathbf a^T,\mathbf c^P,\mathbf s,\mathbf b_{1:K},\mathbf y^{\text{emo}}\}$$
$\mathbf Z_T$: target motion latents ($K=25$ tokens of $D=256$ per 4 s window, from a causal VAE over a 61-D FLAME state); $\mathbf a^T$: own audio (causal Wav2Vec2); $\mathbf c^P=\mathcal E_P(\mathbf Z_P,\mathbf a^P)$: partner context from partner motion latents and partner audio; $\mathbf s$: 128-D style code; $\mathbf b$: behaviour controls; $\mathbf y^{\text{emo}}$: emotion distribution.

Behaviour control vector and gap-driven residual (last three DiT layers):
$$\mathbf b_k=[\mathbf q^{g}_k;\mathbf q^{h}_k]\in\mathbb R^{6},\qquad \hat{\mathbf b}_\ell=\phi_\ell(\mathbf h_\ell),\qquad \mathbf h^{\text{ctrl}}_\ell=\mathbf h_\ell+\mathcal R_\ell\big([\mathbf h_\ell;(\mathbf b_{1:K}-\hat{\mathbf b}_\ell)\odot\mathbf M_{1:K}]\big)$$
$\mathbf q^g\in\Delta_2$: gaze softmax; $\mathbf q^h\in\Delta_4$: head-rhythm softmax; $\phi_\ell$: observer head trained with masked cross-entropy against the pseudo-labels; $\mathcal R_\ell$: small MLP with zero-initialised output; $\mathbf M$: per-token validity mask (also used at inference to switch a channel off).

Emotion by AdaLN-Zero:
$$\mathbf h_{\ell+1}=\mathbf h_\ell+\boldsymbol\alpha_\ell\odot\mathcal F_\ell\big((1+\boldsymbol\gamma_\ell)\odot\mathrm{LN}(\mathbf h_\ell)+\boldsymbol\beta_\ell\big),\quad (\boldsymbol\gamma_\ell,\boldsymbol\beta_\ell,\boldsymbol\alpha_\ell)=\mathcal G^{\text{emo}}_\ell(\mathbf y^{\text{emo}})$$

Phase-1 asymmetric energy floor (stops listening motion from collapsing):
$$\mathcal L_{\text{energy}}=\sum_d\mathrm{ReLU}\big(\alpha E^{\text{gt}}_d-E^{\text{pred}}_d\big),\qquad E_d(\mathbf m)=\sqrt{\tfrac{1}{T-1}\textstyle\sum_{t=2}^{T}\|\Delta\mathbf m_{t,d}\|_2^2}$$
$d\in\{\text{exp, jaw, neck, eye}\}$; $\alpha=0.9$; the penalty fires only when predicted motion energy is below 90% of the ground truth.

Phase 2 adds $\lambda_{\text{emo}}\mathcal L_{\text{emo}}$ (cross-entropy of a frozen affect classifier on the decoded motion against the requested emotion) plus a preservation loss that matches null-condition predictions to a frozen Phase-1 copy. Distillation: $\mathcal L_{\text{distill}}=\|\mathbf Z^{\text{stud}}_T-\mathbf Z^{\text{teach}}_T\|_2^2$ (10 steps to 2 steps).

## What it can do that earlier methods could not
- Earlier dyadic head models (DualTalk, UniLS, AV-Flow) leave gaze and backchannel behaviour implicit; Seamless Interaction offers only global emotion and expressivity controls. STEER adds temporally local (160 ms token) gaze and head-rhythm control, plus emotion, in both listening and speaking roles.
- The gap-driven residual avoids the failure of plain conditioning, where the model would have to re-predict a behaviour it already produces.
- With controls set to their null tokens, it beats DualTalk and UniLS on lip error, realism, dynamics and diversity on its RealTalk split (765 test clips); DualTalk is marginally better only on neck-level partner coupling. In a 2AFC study (10 raters, 18 clips) STEER is preferred on every facet against every baseline. Exact table values were not extracted.
- Ablation (qualitative): a mirror-laugh is elicited by partner audio alone or partner motion alone, and disappears when both are removed.

## Compute at inference
- Streaming: each emit takes a 3-token clean prefix, predicts $K=25$ candidate tokens and commits 1 token (160 ms, 4 frames), blending overlaps with a raised-cosine taper of 8 tokens. 2-step student, so 2 DiT evaluations per 160 ms plus the causal VAE decoder and the avatar translator.
- End-to-end 25 fps on one RTX 5090, including the Gaussian renderer. The per-stage latency is in the supplement (not seen). No test-time backprop. Not a constant-size recurrent state: windowed attention with a prefix.
- The authors report that committing tokens before future context arrives adds high-frequency head motion not seen offline.

## Relevance here
- **Rich internal state → face:** the gap-driven residual $\mathbf h+\mathcal R([\mathbf h;(\mathbf b-\phi(\mathbf h))\odot\mathbf M])$ is a clean way to let a slow internal state request expressive behaviour without overriding what the reactive generator already does. Only the mismatch pushes. It is cheap: three small MLPs.
- **Reading the partner:** partner audio and partner face motion both carry the mimicry cue (redundancy shown by ablation). This supports giving the agent's face generator the partner's tracked face, not only audio.
- The energy floor $\mathrm{ReLU}(\alpha E^{\text{gt}}-E^{\text{pred}})$ is a simple guard against the dead listening face.
- Caveats: controls are discrete and externally supplied ("a behaviour planner is future work"); labels are kinematic proxies, not intent. It needs a high-end GPU; a Mac would need a much smaller DiT.
