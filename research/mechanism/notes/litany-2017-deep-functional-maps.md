# Litany, Remez, Rodolà, Bronstein & Bronstein 2017: Deep functional maps (FMNet), with the functional-map formulation of Ovsjanikov et al. 2012

Litany, O., Remez, T., Rodolà, E., Bronstein, A. M. & Bronstein, M. M. "Deep Functional Maps: Structured Prediction for Dense Shape Correspondence." ICCV 2017, pp. 5660–5668. arXiv:1704.08686v2 (30 July 2017). https://arxiv.org/abs/1704.08686

**What I read (2026-11-29):** the arXiv v2 PDF in full as extracted text: §1–7, Table 1, figure captions, reference list.

**Not read:** the original Ovsjanikov, Ben-Chen, Solomon, Butscher & Guibas 2012, "Functional maps: a flexible representation of maps between shapes" (ACM TOG 31(4):30). The author PDF host (www.lix.polytechnique.fr) does not resolve from this session, and the paper is not on arXiv. I did not try further hosts. The SIGGRAPH 2017 course notes ("Computing and processing correspondences with functional maps") were also not read. Everything below about the 2012 formulation is as restated by Litany et al. (§3) and by Roufosse et al. 2019 (see `roufosse-2019-unsupervised-functional-maps.md`), not from the 2012 paper itself.

## The exact object

**Spaces.** Each shape is a 2-D Riemannian manifold X with area measure dμ. The function space is L²(X), with ⟨f, g⟩_X = ∫_X f g dμ.

**Basis.** The positive semi-definite Laplace–Beltrami operator Δ_X has eigenpairs Δ_X φ_i = λ_i φ_i, with 0 = λ_1 ≤ λ_2 ≤ …. The φ_i form an orthonormal basis of L²(X).
- Discrete version: L = A⁻¹W, where W holds the cotangent weights and A is the diagonal matrix of vertex areas, so that Φᵀ A Φ = I.

**Functional map** (Ovsjanikov et al. 2012, as restated). A correspondence is represented by a linear operator T: L²(X) → L²(Y). A point-to-point map is the special case "where delta functions are mapped to delta functions".
- In the bases {φ_i} on X and {ψ_j} on Y, T has the matrix C with c_ji = ⟨ψ_j, T φ_i⟩_Y, and T f = Σ_ij ⟨φ_i, f⟩ c_ji ψ_j (eq. 2).
- Truncating to the first k eigenfunctions gives a k × k matrix C, a "band-limited approximation of the original map", with k ≪ n, where n is the number of vertices.

**Estimation from corresponding functions.** Take descriptor fields f_i on X and g_i on Y, for example HKS or SHOT, that the unknown map should preserve. Their spectral coefficients form the matrices F̂ and Ĝ, and C solves min_C ‖C F̂ − Ĝ‖²_F (eq. 3), with closed form C = Ĝ F̂⁺.
- Litany et al. state only this descriptor-preservation term. They do not restate the Laplacian-commutativity or orthogonality constraints; those appear in Roufosse et al. 2019 (next note).

**FMNet** (the paper's contribution). A Siamese residual network T_Θ refines the 352-dim SHOT descriptors on each shape. A non-parametric layer then solves (3), and a second layer forms a soft correspondence P = |Ψ C Φᵀ A|^∧ (column-normalised).
- Loss: the soft geodesic error ℓ_F = Σ_(x,y) P(x, y) d_Y(y, π*(x)) = ‖P ∘ D_Y‖_F (eq. 5). **This requires ground-truth matches π\* and the geodesic distance matrix D_Y. FMNet is supervised.**
- Upscaling: a robust ℓ_{2,1} refit of C on delta-function pairs (eq. 7), then nearest-neighbour recovery of the point map "by the nearest-neighbor approach of [33]".

## Key results with numbers

- **Setup.** 7 fully connected residual layers with ELU. k = 120 eigenfunctions (FAUST synthetic), 70 (FAUST real) and 100 (SHREC'16). Shapes are down-sampled to 15K vertices. Prediction takes 0.25 s per FAUST pair. 20K, 100K and 1K mini-batches of ~1K ground-truth matches.
- **FAUST real scans (Table 1, cm):**

  | method | inter-class AE | inter-class WE | intra-class AE | intra-class WE |
  |---|---|---|---|---|
  | FMNet | 4.83 | 9.56 | 2.44 | 26.16 |
  | Chen & Koltun | 8.30 | 26.80 | 4.86 | 26.57 |
  | Zuffi & Black (stitched puppet, a human-specific model trained on 6000 meshes) | 3.13 | 6.68 | 1.57 | 5.58 |

  FMNet used the 100 official training shapes, "almost two orders of magnitude less data" than Zuffi & Black.
- **FAUST synthetic** (80 train / 20 test): "98% correspondences with zero error" after refinement. Before refinement, MoNet has higher accuracy at zero error, but its curve does not saturate the way FMNet's does at ~0.06.
- **Transfer:** trained on FAUST, tested on SCAPE, FMNet beats methods that were trained on 60 SCAPE shapes.
- **Partiality:** SHREC'16 "dog/holes", with only 10 training shapes; results shown qualitatively only. It fails "under extreme partiality".
- **The key negative control (Fig. 4):** a Siamese metric-learning loss makes descriptors that are closer at true matches (better CMC), yet they "do not necessarily induce a good functional correspondence". Optimising the whole map beats optimising pointwise similarity.
- **Data efficiency claim:** "the number of effective training examples (i.e. pairs of shapes) increases quadratically with the number of shapes in the collection". The asymmetric loss lets each pair be used in both directions.

## What it offers the engine

- **The representation the hypothesis needs.** Reading the partner through one's own body would be a map between *function spaces*: functions on the partner's state go to functions on the agent's state, compactly represented as a k × k matrix in two intrinsic bases. Each body's basis comes from an operator native to that body (here a Laplacian; in the engine, each body's own Koopman or transfer operator). This keeps the coordinates of each side its own and avoids borrowed coordinates such as MediaPipe blendshapes. Only the k × k block relates them.
- **The structured-prediction lesson (Fig. 4).** Judge the perception of the partner by the quality of the whole induced map, not by per-frame similarity of embeddings. In the engine, a per-frame encoder of the partner's face that is good at nearest-neighbour matching may still induce a poor body-to-body map.
- **Little data, as a structural point.** Pairwise training multiplies the data. FMNet beats a human-specific model trained on 60× more meshes. Low-frequency truncation (k ≈ 70–120) is a strong regulariser.

## What it cannot do

- **It is supervised.** It needs ground-truth correspondences and geodesic distances, which are exactly what the engine does not have ("no labelled pairs"). The unsupervised version is Roufosse et al. 2019.
- **The setting is isometric matching of surfaces with similar intrinsic geometry,** and the spectral basis is "inherently sensitive to topological changes". Two bodies with different face geometry and muscles are not near-isometric. The analogue for dynamics is two systems that are not conjugate (see `bollt-2018-matching-dynamical-systems-koopman.md`).
- **Identifiability is not discussed in the parts I read.** From standard knowledge, not from this paper: Laplacian eigenfunctions have sign ambiguity and rotate within repeated eigenvalues, and intrinsically symmetric shapes (left/right) admit several equally good maps. SHOT is not deformation-invariant, which is part of how such symmetries get broken in practice.

## Relation to repo notes

- `bronstein-2021-geometric-deep-learning.md`: the same authors' framework. Functional maps are the correspondence counterpart of spectral convolution.
- `design-own-body-generative.md` (foundations) perceives the partner by inverting the agent's own body model, which needs the partner's face to be producible by the agent's face. A functional map instead relates the two *function spaces*, so neither body has to render the other.
- `hansen-ghrist-2019-spectral-theory-cellular-sheaves.md`: sheaf restriction maps are also linear maps between local function spaces. The learned-restriction result noted in `symmetry-no-copy-synthesis.md` ("learned maps drift to copy-in-a-frame") warns that learning such maps without constraints drifts to trivial solutions.

## Verdict

Read as the formulation source. It is the template for "a small linear operator between two intrinsically defined function spaces". It is not a usable method for the engine as it stands, because it needs ground truth. Adopt the representation and the "evaluate the whole map" principle.
