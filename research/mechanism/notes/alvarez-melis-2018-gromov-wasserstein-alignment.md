# Alvarez-Melis & Jaakkola 2018: Gromov–Wasserstein alignment of word embedding spaces

Alvarez-Melis, D. & Jaakkola, T. S. "Gromov-Wasserstein Alignment of Word Embedding Spaces." EMNLP 2018, pp. 1881–1890. arXiv:1809.00013v1 (31 Aug 2018). https://arxiv.org/abs/1809.00013

**What I read (2026-11-29):** the arXiv v1 PDF in full as extracted text: §1–6, Algorithm 1, and Tables 1–2. Figures 2–4 were read from captions and the printed values.

## The exact object

**Spaces.** Two embedding point sets X = {x^(i)} ⊂ ℝ^{d_x} and Y = {y^(j)} ⊂ ℝ^{d_y}. They may differ in dimension and are not registered: "an overall rotation unspecified".

**Only within-space structure is used.** C_ik = cos(x_i, x_k), C′_jl = cos(y_j, y_l), with weights p and q (uniform in the experiments).

**Gromov–Wasserstein problem (eq. 8).** GW(C, C′, p, q) = min_{Γ ∈ Π(p, q)} Σ_{ijkl} L(C_ik, C′_jl) Γ_ij Γ_kl, with L = ½(a − b)².
- Π(p, q) is the set of couplings with marginals p and q.
- It is non-convex, and its Monge form is the NP-hard quadratic assignment problem.
- Solved by projected gradient with entropic Sinkhorn steps on the pseudo-cost Ĉ_Γ = C_st − 2 C Γ C′ᵀ (Peyré et al. 2016), at O(N1² N2 + N1 N2²) per iteration.

**Properties.** With L = L2, GW^{1/2} is a distance on metric-measure spaces (Mémoli 2011). Γ* is itself a soft translation, with no hubness post-processing.

**Scaling up.** Solve GW on the top K = 20,000 words, then fit an orthogonal Procrustes map P* = UVᵀ from the barycentric projection (eq. 10), and extend it to the rest of the vocabulary.

## Key results with numbers

- **Conneau et al. data (Table 1, P@1).** G-W with λ = 10⁻⁵ and no supervision:

  | pair | G-W | supervised Procrustes (5K words) |
  |---|---|---|
  | EN→ES | 81.7 | 77.6 |
  | EN→FR | 81.3 | 74.9 |
  | EN→DE | 71.9 | 68.4 |
  | EN→IT | 78.9 | 73.9 |
  | EN→RU | 45.1 | 47.2 |

  Runtime is 37 min on CPU, against 957 for Conneau et al.'s adversarial method. With λ = 10⁻⁴, EN→RU drops to 26.1.
- **Dinu et al. data (Table 2), the harder set.** Plain G-W: EN–FI 6.8, EN–ES 12.5. With cost-matrix normalisation: EN–IT 49.21, EN–DE 46.5, EN–FI 18.3 and EN–ES 37.60, against Artetxe et al. 48.53 / 48.47 / 33.50 / 37.60.
- **Diagnosis.** It fails when the corpora are "non-comparable": "the wide discrepancy between word distance across languages … leads to poor results for G-W".
- **Training behaviour.** The objective falls monotonically and "closely follows" true accuracy, so it can be used for unsupervised model selection. Distant pairs converge more slowly.
- **G-W distance between languages (×10²):** Chinese is 6.2–8.2 from all others; European pairs are 1.5–2.9 apart.

## What it offers the engine

1. **Alignment from within-space relations only.** The agent has a geometry over its own states (distances between its own expressions or episodes). The partner has one over theirs, estimated from their face and voice in any coordinates. G-W couples the two without pairs and without a shared coordinate system or dimension. It is the static (time-free) counterpart of the operator intertwiner.
2. **A distance between "how I am organised" and "how you are organised"**, usable as a dyad-level "like me" quantity. Here it is static; DSA is the dynamic one.
3. **Little data.** It needs no training, has one hyperparameter, and its objective tracks quality.

## What it cannot do

- **Identifiability fails exactly where the structures have symmetries** [own; not discussed in the paper]. G-W is invariant to every isometry of each space. If the agent's state geometry has a symmetry (a valence-sign reflection; left/right), G-W cannot choose between the symmetric couplings. The objective is non-convex, and those symmetric optima are equally good. A bilaterally symmetric face, or an agent with a sign-symmetric state, is the worst case.
- **It needs comparable structures.** Results collapse for distant pairs (EN–FI 6.8 without normalisation). A human's expressive repertoire and an agent's may be as "non-comparable" as two unrelated corpora.
- **Static.** It ignores time. Two systems with similar geometry and different dynamics would be aligned wrongly; DSA's Fig. 3 is the counterexample.
- **Quadratic memory.** It handles ~20K points per side on a PC. That is fine for episodes, borderline for frames.

## Relation to repo notes

- `bronstein-2021-geometric-deep-learning.md` (metric invariances) and `zhang-naitzat-lim-2018-tropical-geometry-dnn.md` (geometry of learned maps): background.
- `ostrow-2023-dynamical-similarity-analysis.md`: the dynamic analogue. DSA's same-geometry/different-dynamics result is the case G-W cannot handle.
- `roufosse-2019-unsupervised-functional-maps.md`: on shapes, Laplacian commutativity plays the role that distance preservation plays here (isometry ⇔ commutation).

## Verdict

**Background; adopt as a fallback for static, episode-level alignment.** It is powerful when structures are comparable and asymmetric, and blind to symmetries by construction. For the engine's face-to-face reading it is weaker than an intertwiner, because it discards dynamics.
