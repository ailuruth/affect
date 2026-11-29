# Ostrow, Eisen, Kozachkov & Fiete 2023: Dynamical Similarity Analysis (DSA)

Ostrow, M., Eisen, A., Kozachkov, L. & Fiete, I. "Beyond Geometry: Comparing the Temporal Structure of Computation in Neural Circuits with Dynamical Similarity Analysis." NeurIPS 2023. arXiv:2306.10168v3 (29 Oct 2023). https://arxiv.org/abs/2306.10168 (code: github.com/mitchellostrow/DSA)

**What I read (2026-11-29):** the main text in full, §1–4 including Limitations, as extracted PDF text. Not read: the Supplementary Information, including the proofs that DSA is a metric, its relation to Wasserstein distance between spectra, and the claim that conjugacy implies equal spectra.

## The exact object

**Conjugacy.** g ∘ ϕ = ϕ ∘ f, with ϕ invertible (eq. 1).

**Step 1, a separate linear model per system.** Each system's data is embedded in delay coordinates (a Hankel matrix with p lags), reduced by SVD to rank r, and fitted with a reduced-rank regression V′_r = A V_r. This is HAVOK/DMD, giving A_x, A_y ∈ ℝ^{r×r}. Only the ranks must agree.

**Step 2, "Procrustes Analysis over Vector Fields":**
- d(A_x, A_y) = min_{C ∈ O(n)} ‖A_x − C A_y C⁻¹‖_F (eq. 5);
- an angular form, arccos of ⟨A_x, C A_y C⁻¹⟩ / (|A_x| |A_y|) (eq. 6).

The optimisation is non-convex over O(n), using a Cayley-map parametrisation, ~200 Adam iterations at learning rate 0.01. "If only the identification of conjugacy is desired", C may range over GL(n).

**No pairing is needed.** Each system is fitted on its own data, and only the two operators are compared.

## Key results with numbers

- **3-bit flip-flop.** 240 RNNs (LSTM, GRU, UGRNN, vanilla; ReLU or tanh; several seeds), each saved only if MSE < 0.05.
  - HAVOK used 75 delays and rank 100, after PCA to 10 dimensions.
  - Procrustes clusters the networks by architecture; DSA mixes them, with near-zero pairwise distances. Linear-SVM accuracy is near chance on DSA, high on Procrustes.
  - Their reading: same dynamics (8 fixed points on a cube), different geometry.
- **Same geometry, different dynamics.** Three networks (bistable, line attractor, single stable point) whose inputs were adversarially tuned to give identical condition-averaged trajectories. 100 lags, rank 50, 200 noisy trajectories × 100 networks per class. DSA separates them almost perfectly; Procrustes does not. **Intrinsic noise is what makes the dynamics visible.**
- **Deformation invariance.** Ring attractor with r = 1/(1 + e^{−βs}), β from 0.1 to 4: DSA distance stays at 0.05–0.12 while Procrustes grows.
- **Topology change.** Ablating the ring into a line: DSA stays near 0 until α ≈ 0.9–1, then jumps to ≈ π/2.
- **Learning rules.** 88.5% linear-classifier accuracy from DSA on Nayebi et al.'s statistics, against ~55% reported there. 89% on small networks (Gradient Descent, Feedback Alignment, Hebbian).
- **Cost.** 30 s to a few minutes per comparison on a V100.

## What it offers the engine

1. **A "how much is this partner like me" scalar.** Fit A_self from the agent's own trajectories and A_partner from the partner's, then compute d. It needs no pairs and is invariant to geometry: a different face shape with the same timing structure scores as similar. It is a candidate innate quantity for the engine, a dynamical familiarity, and the obvious diagnostic for whether reading through one's own body is even possible with this partner.
2. **Noise helps.** Small amounts of noise "create a rich representation of neural dynamics in the estimated dynamics matrix". Natural micro-variability in faces and voices is signal for this method, not nuisance.
3. **Little data.** The ranks and delays needed were "relatively small", and the method is cheap, much cheaper than learning a deep Koopman embedding.

## What it cannot do

- **Its alignment class is wrong for conjugacy.** Godara, Tay & Mattar 2026 (`godara-2026-conjugacy-similarity-analysis.md`) show orthogonal similarity is neither necessary nor sufficient. Conjugate systems may need a non-orthogonal C, and non-conjugate systems can have orthogonally similar Koopman matrices. A small DSA distance does not certify a correspondence.
- **It gives a distance, not a correspondence.** The optimal C is a basis change between two HAVOK delay subspaces. It is not a map from partner states to self states, and each system's SVD picks its own basis.
- **Symmetries.** The optimum over C is not unique whenever A_y commutes with some orthogonal matrix (any symmetry of the linearised dynamics). The distance is unaffected, but the "correspondence" is ambiguous. This is not discussed in the parts read.
- **Square, equal-rank models, linear in delay coordinates.** No inputs, so the partner's response to the agent is lumped into the partner's dynamics.

## Relation to repo notes

- `kaushik-2024-cyclicity-analysis.md`, `bennett-2022-lead-lag-network-clustering.md` and `directional-influence-synthesis.md`: other dynamics-level, pairing-free comparisons. DSA is the operator-level member of that family.
- `foundations/sketches/dynamical-systems-mathematician.md`: its "like me" assumption ("A human is not F_θ, the MediaPipe coordinates are borrowed") could be *measured* by DSA/CSA before the copy is trusted.

## Verdict

**Watch, and use as a diagnostic.** It is a pairing-free "dynamical likeness" score. It is not a correspondence, and its orthogonal class should be replaced by a conjugacy-aware one (CSA) whenever a claim of equivalence is made.
