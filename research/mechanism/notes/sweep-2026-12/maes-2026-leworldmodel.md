# Maes et al. 2026: "LeWorldModel: Stable End-to-End Joint-Embedding Predictive Architecture from Pixels"
Citation: Lucas Maes, Quentin Le Lidec, Damien Scieur, Yann LeCun, Randall Balestriero. "LeWorldModel: Stable End-to-End Joint-Embedding Predictive Architecture from Pixels." arXiv:2603.19312v3 (13 Mar 2026). Link: https://arxiv.org/abs/2603.19312
Read: arXiv v3 HTML, abstract, §3 (architecture, Eqs. 1–5), §4 (results, ablations, training curves), §5 (probing, decoding, temporal straightening, violation-of-expectation), limitations, App. D implementation details.
Topic: 4 — world models and latent prediction

## Idea in plain words
LeWorldModel (LeWM) is a small action-conditioned world model that learns its own encoder from raw pixels and predicts the next frame's embedding, not the next frame. Earlier end-to-end latent world models (PLDM) needed a seven-term VICReg-style loss, and others (DINO-WM) avoided collapse by freezing a big pretrained encoder. LeWM uses only two terms: next-embedding squared error and SIGReg (the isotropic-Gaussian test from LeJEPA) on the embeddings. Everything trains jointly with gradients flowing through both encoder and predictor, no stop-gradient, no EMA. With about 15M parameters it trains on one GPU in hours, plans with the cross-entropy method in under a second, and its prediction error spikes on physically impossible events (a usable surprise signal).

## Core equations
Model (Eq. LeWM):
$$z_t=\mathrm{enc}_\theta(o_t),\qquad \hat z_{t+1}=\mathrm{pred}_\phi(z_{t-N+1:t},a_{t-N+1:t})$$
$o_t$ frame; $z_t$ embedding (ViT-tiny [CLS] token, 192-d, then a 1-layer MLP projector with BatchNorm, needed because the ViT's final LayerNorm blocks SIGReg); $a_t$ action (block of 5 frame-skipped actions) injected by AdaLN-zero; predictor is a 6-layer causal transformer over a history of $N$ frames (3 for PushT/Cube, 1 for TwoRoom).

Losses (Eqs. 1–3):
$$\mathcal{L}_{\rm pred}=\|\hat z_{t+1}-z_{t+1}\|_2^2,\qquad \mathrm{SIGReg}(Z)=\frac1M\sum_{m=1}^M T\big(Z u^{(m)}\big),\qquad \mathcal{L}_{\rm LeWM}=\mathcal{L}_{\rm pred}+\lambda\,\mathrm{SIGReg}(Z)$$
$Z\in\mathbb{R}^{N\times B\times d}$ embeddings over history and batch; $u^{(m)}$ random unit directions; $T$ the Epps–Pulley statistic; $M=1024$, $\lambda=0.1$ (only $\lambda$ matters; found by bisection).

Planning (Eqs. 4–5): roll $\hat z_{t+1}=\mathrm{pred}_\phi(\hat z_t,a_t)$ from $\hat z_1=\mathrm{enc}(o_1)$, minimise $\|\hat z_H-z_g\|^2$ with $z_g=\mathrm{enc}(o_g)$ by CEM (300 samples, 30 elites, horizon 5 = 25 env steps), MPC replanning.

Surprise for violation-of-expectation: discrepancy between predicted and observed future embedding along a trajectory.

## What it can do that earlier methods could not
- First JEPA world model stable end-to-end from pixels with two loss terms; tunable loss hyperparameters go from six (PLDM) to one. Training curves are smooth and monotone where PLDM's terms are noisy.
- 18% higher success than PLDM on PushT; on PushT, pixels-only LeWM beats DINO-WM even when DINO-WM gets proprioception; competitive on Reacher and OGBench-Cube; worse on the simplest TwoRoom (they attribute this to SIGReg forcing a high-dimensional Gaussian on low-intrinsic-dimension data).
- 48x faster planning than DINO-WM (whole plan under 1 s).
- Emergent temporal straightening of latent trajectories (higher than PLDM, which has an explicit smoothness term); physical quantities linearly decodable; surprise spikes for teleportation but much less for colour changes (significant across three environments).

## Compute at inference
- One encoder pass per frame (ViT-tiny ~5M params at 224x224) plus a predictor pass (~10M params) per predicted step; recurrent in the sense of a short sliding window (1–3 frames), constant memory.
- Surprise = one predictor pass + one encoder pass + an L2 distance: well within 10 Hz on Apple silicon.
- Planning: 300 candidates x 5 steps x up to 30 CEM iterations of the predictor; under 1 s on a GPU.
- No backprop at test time (see JEPA-TTT, 2610.00722, for adding it).

## Relevance here
- The cleanest recipe found for a small world model that learns its own encoder from one camera stream with a single hyperparameter; the obvious template for "predict the partner's next face/voice embedding given my own action (what I just said/did)" at 10 Hz.
- Its surprise signal (prediction error in a SIGReg-normalised space) is a ready-made, scale-calibrated prediction-error input for an affective state (violation of expectation about the partner).
- Caveats: the target is a single-frame embedding, so velocity is invisible (see zhang-2026-frozen-in-a-frame-ti-jepa.md); raw SIGReg biases variance toward slow, persistent features and suppresses fast residuals (see liu-2026-temporally-centered-sigreg.md), which for faces would suppress exactly the micro-expressions; trained offline on datasets with coverage, low-diversity data weakens SIGReg.
- Independent reproduction (2608.10145, screened) and the persistence-floor audit (2611.39709, screened) warn that evaluation protocol and "copy last frame" baselines change conclusions.
