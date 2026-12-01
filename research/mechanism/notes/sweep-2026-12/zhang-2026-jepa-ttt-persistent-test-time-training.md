# Zhang et al. 2026: "JEPA-TTT: Persistent Test-Time Training of Latent World Models for Planning under Dynamics Shifts"
Citation: Zheyuan Zhang, Suyu Ye, Nakul Agarwal, Hossein Nourkhiz Mahjoub, Ehsan Moradi Pari, Daniel Khashabi, Tianmin Shu, Vaishnav Tadiparthi. "JEPA-TTT: Persistent Test-Time Training of Latent World Models for Planning under Dynamics Shifts." arXiv:2610.00722v1 (30 Sep 2026). Link: https://arxiv.org/abs/2610.00722
Read: arXiv v1 HTML, abstract, §3 (Eqs. 2–4, Algorithm 1, dense replay), §4.4 ablations, §5–6 conclusion and limitations, §7.1 pretraining details.
Topic: 4 — world models and latent prediction (online adaptation)

## Idea in plain words
Take a pretrained LeWorldModel-style world model (frozen image encoder, latent predictor) and deploy it where the physics differs from training. During deployment, store every observation and action, cut the stream into short prediction windows starting at every time step ("dense" windows), keep them in a growing buffer, and after each replanning step take at most one optimiser step on the predictor only, using the ordinary next-embedding error against the frozen encoder's embeddings. The encoder and the reward head never change, so the targets cannot drift and the task does not change; only the model of consequences adapts. The predictor weights, the optimiser state and the buffer all persist across episodes, so adaptation accumulates.

## Core equations
Test-time loss (Eq. 4):
$$\mathcal{L}_{\rm TTT}(\theta,\mathcal{B})=\frac{1}{|\mathcal{B}|Cd_z}\sum_{w\in\mathcal{B}}\sum_{j=0}^{C-1}\big\|\hat z_{w,j+1}(\theta)-\mathrm{sg}(z_{w,j+1})\big\|_2^2,\qquad \hat z_{w,j+1}=F_\theta(z_{w,0:j},b_{w,0:j})$$
$z=E_\phi(x)$ frozen-encoder latents; $b$ action blocks; $C$ context length (3); $d_z=192$; $\mathcal{B}$ minibatch sampled uniformly from buffer $\mathcal{Q}$ of all dense windows; $\theta$ predictor + action encoder; one AdamW step (lr $5\times10^{-5}$) per replanning step when a full batch is available.

Planning objective (Eq. 3), unchanged: $\hat J_k(\mathbf b)=\sum_{h=1}^H\gamma^hR_{\omega^\star}(\hat z_{k+h}(\mathbf b,\theta_k))$ with a frozen reward head, CEM.

Persistence: $(\theta_{e+1,0},\nu_{e+1,0},\mathcal{Q}_{e+1,0})=(\theta_{e,T_e},\nu_{e,T_e},\mathcal{Q}_{e,T_e})$ (predictor, optimiser state, buffer carried over episodes).

## What it can do that earlier methods could not
- Improves planning on all eight dynamics shifts in four environments; after 500 test episodes, autoregressive latent prediction error drops 83% on average and planning performance rises 153% over the frozen model.
- Ablations: dense temporal windows beat sparse ones at matched compute; replay adds a small further gain (mean AUC 0.571 vs 0.548 streaming); keeping predictor and optimiser state across episodes vs resetting each episode raises best score 0.289 → 0.729 at the same number of updates.
- Stated limits: one fixed shift per run; no study of forgetting the training dynamics or of sequences of shifts.

## Compute at inference
- Planning cost as in LeWM; adaptation adds one backward pass through the ~10M-parameter predictor per replanning step (batch of windows), encoder never backpropagated. Buffer memory grows linearly with experience (latents can be cached: 192 floats per frame ≈ 0.75 kB, i.e. ~27 MB per hour at 10 Hz).
- Requires test-time backprop, but only through the small predictor.

## Relevance here
- Learning by living, minimal version: freeze the perceptual encoder (stable targets, no collapse risk) and keep training only the dynamics of the partner (how their face/voice evolves given what I did) on one stream, with dense windows and a persistent optimiser. This is a direct recipe for personalising a partner model over months on a Mac.
- The split "frozen encoder, adapting predictor, frozen value head" is a clean division of what may change with experience; for the affective agent the value head could be the slow homeostatic set-points.
- Caveats: forgetting is untested; a single partner whose behaviour shifts with mood and context is a sequence of shifts, which is exactly the untested case (SE-JEPA, 2611.39434, screened, keeps per-domain slow predictors for this).
