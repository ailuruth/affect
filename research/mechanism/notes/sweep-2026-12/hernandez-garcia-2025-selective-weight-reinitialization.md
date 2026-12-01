# Hernandez-Garcia, Dohare, Luo, Sutton 2025: "Reinitializing weights vs units for maintaining plasticity in neural networks"

Citation: J. Fernando Hernandez-Garcia, Shibhansh Dohare, Jun Luo, Richard S. Sutton. "Reinitializing weights vs units for maintaining plasticity in neural networks." arXiv:2508.00212 (v2), 31 Jul 2025 (CoLLAs 2025 per code repo name). Code: github.com/JFernando4/collas_2025_swr_paper. Link: https://arxiv.org/abs/2508.00212
Read: arXiv v2 HTML, §3 (algorithm, Algorithms 1–2, initial assessment on permuted MNIST), §4 (weights vs units in MLPs with/without LayerNorm, large/small), §5 summary (ViT class-incremental CIFAR-100).
Topic: 3 — Continual learning for one agent living with one person

## Idea in plain words
Continual backprop (Dohare et al. 2024, already in the repo) and ReDo keep a network plastic by re-initialising whole hidden units that look useless. This paper does the same at the level of single weights: every τ updates, score each weight by a first-order estimate of how much the loss would change if it were set to zero, |w·∂L/∂w|, and resample the lowest-scoring ones from the original initialisation distribution. Re-initialising to the distribution (not to zero) is what matters. Weight-level resets keep working in two settings where unit-level resets fail: small networks (few units to spare) and networks with LayerNorm.

## Core equations
Utilities (per weight $w$ in matrix $\mathbf W$):
$$U_{\text{mag}}(w)=|w|,\qquad U_{\text{grad}}(w)=|w\cdot g_w|,\quad g_w=\partial L/\partial w$$
- $U_{\text{grad}}$ is the first-order Taylor estimate of the loss change when $w$ is zeroed.

Pruning functions (Algorithm 1), with reinitialisation factor $k$:
$$\text{proportional: reset the }\lfloor k d\rfloor+\mathrm{Bernoulli}(\{k d\})\text{ lowest-utility weights};\qquad \text{threshold: reset all }w\text{ with }U(w)\le k\,\bar U(\mathbf W)$$
- $d$: number of weights in the layer; $\{\cdot\}$: fractional part; $\bar U$: mean utility in the layer (threshold rule as in ReDo).

Reinitialisation: resample $w\sim p_{\text{init}}$ (the layer's initial distribution; biases to their initial constant), applied every $\tau$ steps (Algorithm 2). "Mean" reinitialisation (set to the init mean, usually 0) did not maintain plasticity.

## What it can do that earlier methods could not
- Permuted MNIST (1,000 permutations, one pass each, 3×100 ReLU MLP, SGD): gradient utility + resample reinit maintains plasticity (flat online accuracy), sometimes matching L2 regularisation; mean reinit loses plasticity. Chosen default: gradient utility, threshold pruning, resample.
- Weights vs units (online accuracy per task, curves only): in a large MLP without LayerNorm, CBP, ReDo and selective weight reinit all stay stable. With LayerNorm, CBP does not maintain plasticity and ReDo is below selective weight reinit. In a small MLP (10 units/layer), CBP and ReDo drop (severely with LayerNorm) while weight reinit stays stable.
- In ViTs on class-incremental CIFAR-100, weight reinit is "viable ... although not entirely successful", and only with a reparameterised LayerNorm.
- No accuracy numbers quoted here; results are figures.

## Compute at inference
- Utility needs |w|·|grad| (already available after backprop) — O(P) every τ steps, plus a sort or a mean per layer. No extra state beyond the gradient. Cost amortised over τ; no effect on forward pass.

## Relevance here
- Learning by living: a cheap, local "variation" step to keep a small on-device network (the 10 Hz affect core will be small) plastic over months. The paper's specific finding — unit resets fail in small and LayerNorm networks — matters because Stream-X-type learners use LayerNorm.
- Caveat: resets inject noise into whatever the reset weights encoded; low |w·g| is measured on the current data, so weights serving rarely seen situations (rare partner states) are the ones at risk. Pair with a slow/sparse memory or protect weights that a separate importance measure flags.
- Caveat: benchmarks use mini-batches (30) and explicit task changes; not tested on a single natural stream.
