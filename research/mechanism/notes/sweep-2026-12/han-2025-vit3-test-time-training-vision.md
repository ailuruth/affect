# Han, Li et al. 2025: "ViT³: Unlocking Test-Time Training in Vision"
Citation: Dongchen Han, Yining Li, Tianyu Li, Zixuan Cao, Ziming Wang, Jun Song, Yu Cheng, Bo Zheng, Gao Huang. "ViT³: Unlocking Test-Time Training in Vision." arXiv:2512.01643 (v2), submitted 2025-12-01. Link: https://arxiv.org/abs/2512.01643
Read: arXiv HTML v2: §3 (attention as MLP, linear attention as FC, TTT layer), §4 (six "insights" with Tables 1–4, 6, Fig. 3), §5 opening (ViT³ design), Table 5 (ImageNet comparison). Detection/segmentation/generation results not read.
Topic: 2 — Fast weights and test-time training (learning while running)

## Idea in plain words
A controlled study of how to build TTT layers for images, run on ImageNet with a DeiT-S backbone where each attention block is replaced by a TTT layer. The view: softmax attention is a width-N two-layer MLP whose weights are the keys and values; linear attention compresses them into one d×d matrix; TTT compresses them into the weights of a small learned network by one gradient step on "predict value from key", then runs the queries through it. The study finds six rules: (1) the inner loss must have a non-zero mixed second derivative, or the value projection gets no outer gradient; (2) for non-causal images, one full-batch step beats sequential mini-batches; (3) a large inner learning rate (1.0); (4) a wider inner model helps; (5) a deeper inner model hurts (optimisation difficulty); (6) a depthwise convolution makes a good inner model because the kernel stores global context while the convolution adds locality. The resulting ViT³ is a pure TTT backbone with linear complexity.

## Core equations
Attention as an MLP, linear attention as an FC layer (their reformulation):
$$O=\sigma(QK^\top)V\triangleq\sigma(QW_1)W_2,\ \ W_1=K^\top,\,W_2=V;\qquad O=Q(K^\top V)\triangleq QW$$
- $Q,K,V\in\mathbb{R}^{N\times d}$: queries/keys/values of $N$ tokens; $\sigma$: row-wise softmax.

TTT layer (inner step on a key–value "dataset"):
$$\hat V_{\mathcal{B}}=\mathcal{F}_W(K_{\mathcal{B}}),\qquad W\leftarrow W-\eta\,\frac{\partial\mathcal{L}(\hat V_{\mathcal{B}},V_{\mathcal{B}})}{\partial W},\qquad O=\mathcal{F}_{W^*}(Q)$$
- $\mathcal{F}_W$: inner model with fast weights $W$ (initial $W_0$ learned in the outer loop); $\mathcal{B}$: inner batch (here the whole image, $B=N$); $\eta=1.0$.

Why some losses fail (outer gradient to the value projection $W_V$ passes through the mixed derivative):
$$\frac{\partial G}{\partial W_V}=\frac{\partial\hat V_{\mathcal{B}}}{\partial W}\cdot\frac{\partial^2\mathcal{L}}{\partial\hat V_{\mathcal{B}}\,\partial V_{\mathcal{B}}}\cdot\frac{\partial V_{\mathcal{B}}}{\partial W_V},\qquad G=\frac{\partial\mathcal{L}}{\partial W}$$
- For L1 loss the mixed derivative is zero almost everywhere, so $W_V$ cannot learn.

ViT³ inner model: heads use $\mathcal{F}_1(x)=\mathrm{FC}(x)\odot\mathrm{SiLU}(\mathrm{FC}(x))$, plus one head with $\mathcal{F}_2=\mathrm{DWConv}_{3\times3}(x)$; dot-product loss, one full-batch step.

## What it can do that earlier methods could not
- Inner losses on DeiT-S/ImageNet top-1: MSE 79.2, dot product 78.9, L1 76.5. Full batch 78.9 vs 4 sequential mini-batches 78.1. Four full-batch epochs diverged.
- Inner model width r1→r4: 78.9 → 79.6. Depth: FC 79.1, 2-layer MLP 78.9, 3-layer MLP 77.5. Constraining the output layer to identity (SiLU(FC)) gives 79.4; gated unit with identity output 79.7; depthwise conv 80.1.
- H-ViT³ (hierarchical) is competitive with linear-attention and Mamba vision backbones: H-ViT³-T 83.5 (84.0 with MESA) at 29M parameters / 4.9 GFLOPs, vs VMamba-T 82.5 and MILA-T 83.5.
- Cost of capacity: one inner epoch costs about 4× the forward FLOPs of the same module used normally (forward on keys + backward ≈2 + forward on queries).

## Compute at inference
- Linear in tokens; state = inner-model weights per head (d×d-scale). Needs a gradient of a tiny inner model per layer per image, which is an analytic expression for these shallow forms, not general backprop.
- Each image is processed independently: the fast weights are reset per input, so there is no learning across images.

## Relevance here
- Mostly an architecture paper (a sequence-layer primitive for vision). It matters here as design guidance if the agent's visual front end (face crops at 10 Hz) uses TTT/fast-weight layers: keep inner models wide and shallow, use a loss with a non-zero mixed second derivative, and consider a convolutional inner model for spatial maps such as face meshes or feature maps.
- "Deep inner models underfit" means a deep plastic network inside a frozen model is hard to train end to end. Prefer a wide single layer or a gated unit as the plastic part.
- Caveat: no cross-sample persistence, so it is not learning by living. Also see the "TTT with KV binding is secretly linear attention" note: these layers behave as learned linear attention more than as memories.
