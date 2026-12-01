# Feng, Luo et al. 2026: "In-Place Test-Time Training"
Citation: Guhao Feng, Shengjie Luo, Kai Hua, Ge Zhang, Di He, Wenhao Huang, Tianle Cai (ByteDance Seed; Peking University). "In-Place Test-Time Training." arXiv:2604.06169, submitted 2026-04-07. Link: https://arxiv.org/abs/2604.06169
Read: arXiv HTML: abstract, §3.1–3.4 (in-place framework, chunk-wise update, LM-aligned objective, Theorem 1 statement, context-parallel implementation, reset at boundaries), §4.1–4.3 (RULER tables, 4B from-scratch table, ablations). Appendix proofs not read.
Topic: 2 — Fast weights and test-time training (learning while running)

## Idea in plain words
Rather than adding a new memory layer, In-Place TTT makes an existing part of a pre-trained LLM plastic: the down-projection matrix of every (selected) MLP block. The up and gate projections stay frozen ("slow weights"). The sequence is cut into chunks of ~1K tokens. Each chunk is first processed with the current down-projection, then the down-projection receives an additive outer-product update that binds that chunk's MLP hidden activations (keys) to a target built from the *next* tokens' embeddings (values). Because the update target looks one step ahead, the fast weights store "what tends to follow this pattern in this document", which is the induction-head operation behind in-context learning. The weights reset to their pre-trained values at each document boundary.

## Core equations
Gated MLP with the down-projection as fast weights:
$$\mathbf{Z}=\phi(\mathbf{H}\mathbf{W}_{\mathrm{gate}}^\top)\odot(\mathbf{H}\mathbf{W}_{\mathrm{up}}^\top),\qquad \mathbf{O}_{[i]}=\mathbf{Z}_{[i]}\big(\mathbf{W}^{(i)}_{\mathrm{down}}\big)^\top\quad(\text{apply, then update})$$
- $\mathbf{H}$: hidden states entering the MLP; $\phi$: activation; $\mathbf{Z}\in\mathbb{R}^{n\times d_{\mathrm{ff}}}$: MLP hidden activations; $[i]$: chunk $i$ of size $C$ (512–1024 best).

LM-aligned target and update (loss $\mathcal{L}=-\langle\cdot,\cdot\rangle_F$, so one gradient step is a Hebbian outer product):
$$\hat{\mathbf{V}}=\mathrm{Conv1D}(\mathbf{X}_0)\,\mathbf{W}_{\mathrm{target}},\qquad \mathbf{W}^{(i)}_{\mathrm{down}}=\mathbf{W}^{(i-1)}_{\mathrm{down}}+\eta\,\hat{\mathbf{V}}_{[i]}^\top\mathbf{Z}_{[i]}$$
- $\mathbf{X}_0$: token embeddings; Conv1D (causally padded within chunk) mixes in following-token embeddings so the target carries future information; $\mathbf{W}_{\mathrm{target}}$: learned projection; $\eta$: learning rate. With an identity projection and a kernel that picks the next token, $\hat{\mathbf{V}}_t=\mathbf{E}_{x_{t+1}}$.

Theorem 1 (paraphrased, induction setting): after one update the correct next-token logit rises by at least $\lambda\,c_{\mathrm{norm}}^2\,c_{\mathrm{align}}$ while other logits move by at most $\lambda\,\epsilon\,c_{\mathrm{align}}$; a reconstruction target $\mathbf{V}_t=\mathbf{E}_{x_t}$ does not give this.
- $c_{\mathrm{align}}$: expected alignment of MLP activations for repeated keys; $\epsilon$: bound on embedding overlap.

Because updates are additive, all chunks are computed in parallel by a prefix sum: $\mathbf{W}^{(i-1)}_{\mathrm{down}}=\mathbf{W}^{(0)}_{\mathrm{down}}+\eta\sum_{j<i}\hat{\mathbf{V}}_{[j]}^\top\mathbf{Z}_{[j]}$.

## What it can do that earlier methods could not
- Drop-in for an existing LLM (Qwen3-4B-Base with continued training): RULER 64K 74.3 → 78.7, 128K 74.8 → 77.0, 256K 41.7 → 43.9. Also small gains on LLaMA-3.1-8B and Qwen3-14B (e.g. Qwen3-14B 64K 67.9 → 70.6). Earlier TTT layers (Sun 2024, LaCT, Titans) replace or add attention-like layers and need training from scratch.
- From scratch at 4B (120B tokens, 8K context): with full attention, RULER-16K 6.58 → 19.99; with sliding-window attention, RULER-8K 9.91 → 26.80. At 500M/1.5B it beats GLA, DeltaNet and LaCT on sliding-window perplexity up to 32K.
- Ablation: performance rises with the number of TTT-enabled layers (state size); both the Conv1D future target and the learned projection are needed.

## Compute at inference
- No backprop: the "gradient step" is a closed-form outer product $\hat V^\top Z$ (cost $O(C\,d_{\mathrm{ff}}\,d_{\mathrm{model}})$ per chunk per layer, the same order as the MLP forward pass). The authors report negligible prefill-throughput and memory overhead on 4B models.
- State: the full down-projection matrices of the TTT layers ($d_{\mathrm{ff}}\times d_{\mathrm{model}}$ each, i.e. a large share of the model). Constant in sequence length; recurrent chunk-to-chunk.
- No decay or normalisation of the accumulated update is described; weights reset at document boundaries. So it is a within-document memory as tested.

## Relevance here
- A cheap, backprop-free plasticity rule applicable to any pre-trained transformer MLP: Hebbian outer product of hidden activation × *next-step* target. In the project, the target could be the embedding of the partner's next frame/utterance, giving a fast "what this person does after X" memory inside a frozen perception/dialogue model.
- The "predict-the-future target" rather than "reconstruct-the-present target" is the key design point, and transferable to affect dynamics (bind current internal state to the partner's next expression).
- Caveat: pure accumulation without an error term or forgetting. Over a long, unsegmented stream the update grows without bound, so a decay, delta-rule correction or periodic consolidation would be needed (cf. the Elastic TTT note and the "Error correction in trained TTT layers" screening entry).
- Caveat: gains are measured on long-context retrieval benchmarks, not on behaviour or personalisation.
