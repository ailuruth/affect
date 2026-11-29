# Roufosse, Sharma & Ovsjanikov 2019: Unsupervised deep functional maps (SURFMNet)

Roufosse, J.-M., Sharma, A. & Ovsjanikov, M. "Unsupervised Deep Learning for Structured Shape Matching." ICCV 2019, pp. 1617–1627. arXiv:1812.03794v3 (22 Aug 2019). https://arxiv.org/abs/1812.03794

**What I read (2026-11-29):** the arXiv v3 PDF in full as extracted text: §1–7, supplement A–D, and Tables 1–4. Plot values were read from the legends printed in the extracted text.

This is the primary follow-up that restates the Ovsjanikov et al. 2012 pipeline and its structural constraints (§3.1, §4.2). The 2012 paper itself was unreachable (see `litany-2017-deep-functional-maps.md`).

## The exact object

**Basic pipeline** (restated from the 2012 paper, citing the SIGGRAPH 2017 course):
1. Compute k_1 and k_2 Laplace–Beltrami eigenfunctions on the two shapes.
2. Compute descriptor functions that the map should preserve; store their coefficients as columns of A_1 and A_2.
3. Solve C_opt = argmin_C12 E_desc(C12) + α E_reg(C12), with E_desc = ‖C12 A1 − A2‖², and "the simplest" regulariser E_reg = ‖C12 Λ1 − Λ2 C12‖² (eq. 2). Here Λ_i are the diagonal eigenvalue matrices.
4. Convert C to a point map by nearest neighbour in the spectral embedding.

**Structural facts the paper states** (attributed to [30, 39, 40, 29]):
- "a point-to-point map is locally area preserving if and only if the corresponding functional map is orthonormal";
- "a pointwise map is an intrinsic isometry if and only if the associated functional map commutes with the Laplace-Beltrami operator";
- "a non-trivial linear transformation T across function spaces corresponds to a point-to-point map if and only if T(f ⊙ h) = T(f) ⊙ T(h)" (pointwise products are preserved). In the reduced basis this becomes C M_f = M_g C, with M_f = Φ⁺ Diag(f) Φ.

**SURFMNet objective (eq. 5–11).** min over the descriptor network T of Σ_pairs Σ_i w_i E_i(C12, C21). The maps C12 = argmin ‖C A_T(D1) − A_T(D2)‖ and C21 are solved in closed form inside the network, so they are differentiable functions of the learned descriptors. The four penalties:
- **E1, bijectivity / cycle consistency:** ‖C12 C21 − I‖² + ‖C21 C12 − I‖²;
- **E2, orthogonality:** ‖C12ᵀ C12 − I‖² + ‖C21ᵀ C21 − I‖²;
- **E3, Laplacian commutativity:** ‖C12 Λ1 − Λ2 C12‖² + ‖C21 Λ2 − Λ1 C21‖²;
- **E4, descriptor commutativity:** Σ_i ‖C12 M_fi − M_gi C12‖² + ‖C21 M_gi − M_fi C21‖², which promotes maps that come from point maps.

There is **no ground truth anywhere**. The only unknowns are the network weights. Weights are w1 = 10³, w2 = 10³, w3 = 1, w4 = 10⁵, the same for all experiments.

## Key results with numbers

- **Ablation on FAUST (Table 1, mean geodesic error):**

  | penalties | error |
  |---|---|
  | all four | 0.020 |
  | E3 alone | 0.073 |
  | E1 alone | 0.083 |
  | E2 alone | 0.152 |
  | E4 alone | 0.252 |

  The supplement's Table 4 gives different numbers: all four 0.044, E3 0.073, E1 0.111, Ours-sub 0.020, Ours-all 0.008, supervised FMNet 0.025. I cannot reconcile the two tables. **Laplacian commutativity alone is the strongest single penalty in both.**
- **Unsupervised, beating supervised.** Mean geodesic error (from plot legends):

  | dataset | SURFMNet-all (no ground truth) | best other | supervised FMNet |
  |---|---|---|---|
  | FAUST original | 0.0079 | BCICP 0.0155 | 0.0250 |
  | FAUST remeshed | 0.0185 | BCICP 0.0501 | 0.1128 |
  | SCAPE remeshed | 0.0175 | BCICP 0.0223 | 0.1726 |

  Ours-sub (trained on 80 shapes, no labels) reaches 0.0198 on FAUST original.
- **Runtime (Table 2):** 35 s total, against 1650 s for FMNet and 240 s for BCICP.
- **The loss tracks the truth.** The unsupervised loss correlates strongly with the true geodesic error during training (supplement Fig. 7). That gives a label-free model-selection criterion.
- **Basis size:** best at 120 eigenfunctions on SCAPE. Large bases over-fit across datasets (supplement C).

## What it offers the engine

1. **Proof of concept that structure alone can find a correspondence without pairs.** Commutativity with each domain's own intrinsic operator, invertibility (C12 C21 = I) and orthogonality are enough to train the descriptors. The analogue for the engine: learn the map between partner-space functions and self-space functions so that it commutes with each side's own dynamics operator. Replace Λ1 and Λ2, the Laplacian spectra, with the two bodies' Koopman spectra.
2. **E4 is the decisive constraint for "a real correspondence".** Linear commutativity admits soft, non-pointwise operators. Preserving pointwise products (C(fg) = C(f)C(g)) is what forces C to come from an actual map. The same point is made for Koopman operators by Godara et al. 2026 (`godara-2026-conjugacy-similarity-analysis.md`): only multiplicative intertwiners are composition operators of state maps.
3. **A label-free health signal.** The commutation residual tracks correspondence quality. The engine could monitor ‖C K_self − K_other C‖ online as a measure of how well it is reading the partner. That quantity has no counterpart in a learned face encoder.
4. **Little data.** It needs only tens of unlabelled shapes and 10,000 iterations of batch 10. The structure carries the load.

## What it cannot do

- **Its premise is near-isometry**, which is what makes E2 and E3 valid. Human faces and the agent's face are not isometric, and their dynamics are not conjugate. When the premise fails, E3 and E2 penalise the true map.
- **Symmetry ambiguity.** E3 is satisfied by every isometry, including the left–right reflection of a symmetric body. The authors list "promoting orientation preserving maps [35]" as future work. In this pipeline, what breaks the symmetry is the descriptors (SHOT is orientation-sensitive), not the structural losses. For faces, the bilateral symmetry of the face leaves a mirror-versus-anatomical ambiguity that dynamics alone cannot remove.
- **Eigenvalue multiplicity and sign.** Repeated eigenvalues let C rotate within an eigenspace; signs of eigenfunctions are arbitrary. The paper does not discuss this; it is standard knowledge about Laplacian bases, not stated in this text.
- **The descriptor input is a hidden anchor.** SURFMNet still starts from the same SHOT descriptors on both shapes, a shared, hand-designed "coordinate system" for local geometry. The unsupervised claim is "no ground-truth maps", not "no shared features". The engine has no such shared descriptor between a human face and its own face.

## Relation to repo notes

- `symmetry-no-copy-synthesis.md` and `golubitsky-2002-symmetry-perspective.md`: Schur's lemma says intertwiners of equal irreducibles can be the identity. Here, commutation with an operator constrains C to be block-diagonal on its eigenspaces, and multiplicity leaves a free rotation per block. This is the same algebra, with an opposite use: there it allows copying, here it leaves the correspondence ambiguous.
- `math-objects-synthesis.md`: the four penalties are a ready-made list of algebraic constraints for any "map between two learned spaces" object in the engine.

## Verdict

**Adopt the constraint set as the template:** commutativity with each side's own operator, bijectivity/cycle, a point-map (multiplicativity) constraint, and the commutation residual as a label-free quality signal. Do not adopt the isometry assumptions (orthogonality, equal spectra) without replacing them with what holds between two different bodies.
