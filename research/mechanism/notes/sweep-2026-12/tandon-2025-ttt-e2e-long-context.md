# Tandon, Dalal et al. 2025: "End-to-End Test-Time Training for Long Context"
Citation: Arnuv Tandon, Karan Dalal, Xinhao Li, Daniel Koceja, Marcel Rød, Sam Buchanan, Xiaolong Wang, Jure Leskovec, Sanmi Koyejo, Tatsunori Hashimoto, Carlos Guestrin, Jed McCaleb, Yejin Choi, Yu Sun. "End-to-End Test-Time Training for Long Context." arXiv:2512.23675 (v2), submitted 2025-12-29. Code: github.com/test-time-training/e2e. Link: https://arxiv.org/abs/2512.23675
Read: arXiv HTML v2: abstract, §1, §2 (all of 2.1–2.4, incl. implementation details), §3.5 (needle in a haystack), §3.7 latency/training-efficiency paragraphs. Did not read the appendices.
Topic: 2 — Fast weights and test-time training (learning while running)

## Idea in plain words
Instead of designing a new memory layer, keep an ordinary Transformer with short sliding-window attention and simply keep training part of it (the MLPs of the last quarter of blocks) on the incoming stream with the normal next-token loss, one gradient step per chunk of 1K tokens. The weights thus become the long-term memory: everything older than the attention window survives only as a change in the MLP weights. The new part is that the *starting* weights are meta-learned ("learning to learn at test time"): during pre-training each sequence is treated as a test sequence, the inner gradient steps are run on it, and the loss *after* those steps is back-propagated (gradients of gradients) into the initial weights. Without this meta-learning ("dynamic evaluation", called TTT-naive here) the same test-time updates help only a little. To protect pre-trained knowledge, each updated block keeps a second, frozen MLP as "safe storage".

## Core equations
Toy form (online, b = 1):
$$\ell_t(W)=\mathrm{CE}\big(f(x_{t-1};W),\,x_t\big),\qquad W_t=W_{t-1}-\eta\,\nabla\ell_t(W_{t-1})$$
- $f$: the network with weights $W$ (only the fast part is updated); $x_t$: token $t$; CE: cross-entropy; $\eta$: inner learning rate; $W_0$: initial (meta-learned) weights.

Outer (meta) objective, which is exactly the test loss along the trajectory of updates:
$$\mathcal{L}(W_0;X)=\frac{1}{T}\sum_{t=1}^{T}\ell_t(W_{t-1})\quad\text{vs. naive}\quad \mathcal{L}_{\text{naive}}(W_0;X)=\frac{1}{T}\sum_{t=1}^{T}\ell_t(W_0)$$
- $X=(x_1,\dots,x_T)$: one training sequence; minimising $\mathcal{L}$ w.r.t. $W_0$ needs gradients through the inner updates (second-order). $\mathcal{L}_{\text{naive}}$ is ordinary pre-training followed by dynamic evaluation.

Mini-batch version actually used (with sliding-window attention of width $k\ge b$ covering the inside of each chunk):
$$W_i=W_{i-1}-\eta\,\frac{1}{b}\sum_{t=(i-1)b+1}^{ib}\nabla\ell_t(W_{i-1}),\qquad \mathcal{L}(W_0;X)=\frac{1}{T}\sum_{i=1}^{T/b}\sum_{t=(i-1)b+1}^{ib}\ell_t(W_{i-1})$$
- $b$: TTT chunk size (1K tokens in the main runs); $k$: attention window (8K); $T$ up to 128K.

Contrast drawn in §2.4 (TTT with key–value binding, the layer-wise objective of TTT layers / Titans / MesaNet / DeltaNet):
$$\ell^{(l)}_t\big(W^{(l)}_{t-1}\big)=\big\|g(\theta_K^{(l)}x^{(l)}_t;W^{(l)}_{t-1})-\theta_V^{(l)}x^{(l)}_t\big\|^2$$
- $g$: small per-layer model; $\theta_K,\theta_V$: outer-loop projections. TTT-E2E replaces all these per-layer reconstruction losses by the single next-token loss at the network output.

## What it can do that earlier methods could not
- Scales with context like full attention: for 3B models trained on 164B tokens, its loss advantage over full attention stays constant out to 128K context, whereas Mamba 2, Gated DeltaNet and sliding-window attention fall further behind as context grows (Fig. 1).
- Constant per-token latency: 2.7× faster prefill than full attention at 128K on an H100.
- With the same 760M budget, updating whole MLPs in 1/4 of the blocks gives a 5× larger state (88M vs 18M parameters) at half the latency of updating small multi-head LoRA-MLPs in every block (0.0086 vs 0.017 s per 1K prefill tokens).
- Honest limits: on needle-in-a-haystack, full attention "dramatically outperforms" TTT-E2E — compression keeps gist and drops arbitrary details. Training is 3.4× slower than full attention at 8K context (1.2× faster at 128K) because of gradients-of-gradients.

## Compute at inference
- Recurrent in weight space: the state is the updated MLP weights (88M of 760M parameters; fixed size). Memory is constant in sequence length (plus the 8K attention window).
- Needs backprop at test time: one backward pass through the last 1/4 of blocks per 1K-token chunk (gradients stopped below). Decoding is plain SWA decoding until a chunk fills, then one TTT step costing the same as prefilling that chunk.
- Freezing embeddings, norms and attention during TTT was needed for outer-loop stability. Online b = 1 updates were unstable ("gradient explosion by chance"), which is why chunks are used.

## Relevance here
- Learning by living: the cleanest template for "the agent's weights are its autobiography". The inner objective is just prediction of the next input, so it needs no labels. Applied to the project, the "token" would be a multimodal frame of the partner and the update one chunk (say 10–60 s at 10 Hz) at a time.
- Key lesson: test-time updates only pay off when the initial weights were meta-trained *for* being updated. Plain online fine-tuning of a normally pre-trained model (TTT-naive) barely helps.
- The two-MLP split (one plastic, one frozen "safe storage") is a cheap guard against forgetting, worth copying for a slow/fast weight split.
- Caveat: tested over one 128K sequence, not over months. No reset/decay; stability over unbounded streams is not addressed. Backprop through 1/4 of a 3B model per chunk is heavy for a Mac at 10 Hz but fine at chunk rate if the plastic model is small.
- Gist, not detail: suits affect and relationship models (slow statistics of the partner). Explicit episodic recall would still need a separate store.
