# Ma, Yu et al. 2026: "Fast Spatial Memory with Elastic Test-Time Training"
Citation: Ziqiao Ma, Xueyang Yu, Haoyu Zhen, Yuncong Yang, Joyce Chai, Chuang Gan. "Fast Spatial Memory with Elastic Test-Time Training." arXiv:2604.07350, submitted 2026-04-08. Link: https://arxiv.org/abs/2604.07350
Read: arXiv HTML: abstract, §2.1–2.3 (TTT, LaCT, Elastic TTT with Fisher-style importance and anchor policies, eqs. 1–6), §3.1 (architecture, partially), §4.1 and Table 1 (ablations of chunking, anchor policy, importance estimator), §7 (limitations). Main 4D benchmark tables only glanced at.
Topic: 2 — Fast weights and test-time training (learning while running)

## Idea in plain words
Large-chunk TTT (LaCT) stores a long video in the weights of a fast SwiGLU MLP, updated once per chunk of thousands of tokens. The updates are "fully plastic", so with several chunks in a row the fast weights drift, overfit the latest chunk and lose what was learned earlier (ghosting in 4D rendering). Elastic TTT adds a consolidation step after every chunk update, borrowed from elastic weight consolidation: each fast parameter is pulled back toward an *anchor* copy, more strongly the more important it has been. Importance is a running average of the squared (or absolute) size of past updates to that parameter. The anchor itself slowly follows the fast weights as an exponential moving average. The result is a memory that adapts to the present but resists cumulative drift, used as the backbone of a 4D novel view-time synthesis model (Fast Spatial Memory).

## Core equations
Chunk update (LaCT):
$$\theta'_c=\theta_c-\nabla_\theta\sum_{i=1}^{b}\eta_i(x_i)\,\mathcal{L}\big(f_\theta(k_i),v_i\big)\Big|_{\theta=\theta_c}$$
- $\theta$: fast weights of a bias-free SwiGLU MLP $f_\theta$; $k_i,v_i$: key/value of token $i$; $b$: chunk size (2048 input tokens in the ablations); $\eta_i(x_i)$: learned per-token learning rate. LaCT also uses weight normalisation and optional Muon-style orthogonalisation.

Elastic consolidation (after each chunk):
$$\theta_{c+1}=\theta'_c-\lambda\,F_c\odot\big(\theta'_c-\theta^\star_c\big)$$
- $\theta^\star_c$: anchor weights; $F_c$: per-parameter importance; $\lambda$: strength; $\odot$: elementwise product.

Importance as an EMA of update statistics:
$$F_{c+1}=\alpha F_c+(1-\alpha)\,\varphi(\mathbf{S}_c),\qquad \mathbf{S}_c=\begin{cases}\theta'_c-\theta_c&(\text{MAS/EWC})\\(\theta'_c-\theta_c)\odot(\theta'_c-\theta^\star_c)&(\text{SI})\end{cases},\quad \varphi=\begin{cases}|\cdot|&(\text{MAS/SI})\\(\cdot)^2&(\text{EWC})\end{cases}$$
- $\alpha\in[0,1)$: decay. The statistics are first-order (no Fisher matrix is actually computed): an importance is "how much this weight has been moving".

Anchor policy that works (Streaming-EMA):
$$\theta^\star\leftarrow\beta\,\theta^\star+(1-\beta)\,\theta$$
- Alternatives: *global* (anchor fixed at initialisation: becomes importance-weighted weight decay toward the prior) and *streaming* (anchor reset to the current weights each chunk: only limits within-chunk drift).

## What it can do that earlier methods could not
- Makes multi-chunk TTT work. Ablation on Stereo4D (12-layer model, 128×128, 32 views): LaCT with 1 chunk gives 26.02 PSNR; LaCT with 4 chunks 26.91; Elastic + streaming-EMA anchors 29.78–29.99 (EWC/MAS/SI nearly equal; LPIPS 0.099 → ~0.052). With a fixed global anchor: 28.35; with a streaming anchor without EMA: 26.96.
- Elastic TTT has a *higher* training loss but better test quality, i.e. it acts as a regulariser against overfitting the latest chunk.
- Train/test mismatch hurts. A model trained with 1 chunk and tested with 4 collapses to 21.99 PSNR, so the chunking schedule must be the same in training and deployment.
- Prior stabilisers in TTT layers were weight normalisation, decay gates or momentum (LaCT, Titans). This brings continual-learning importance weighting into the fast-weight recurrence itself.

## Compute at inference
- Per chunk: LaCT's forward/backward through the small fast MLP, plus elementwise operations on $F$, $\theta^\star$ and $\theta$ (3× the fast-weight memory). Constant memory in sequence length. Backprop is needed for the inner MLP only.
- No numbers for wall-clock; trained on H100s (ablations on 8 H100 for 32K steps ≈ 32B tokens).

## Relevance here
- Learning by living, stability: the most directly reusable stabiliser for a fast-weight memory that runs over a long stream. Three cheap state variables per plastic parameter: the weight, a slow EMA anchor, and a "how much it has moved" importance. This is a two-timescale synapse (fast weight + slow consolidated copy), close to Benna–Fusi-style cascades already in the repo, but derived and tested inside a TTT layer.
- The anchor EMA rate β sets how fast "who this person is" is consolidated, while the fast weight tracks "how they are right now". That maps onto mood (fast) versus relationship (slow).
- Caveat: tested over sequences of 4 chunks / ~128 frames, not over months. Unbounded-stream behaviour (does F saturate and freeze learning?) is untested. The α decay suggests it would not freeze permanently.
- Caveat: 4D vision task; transfer to affect/partner models is an inference by analogy.
