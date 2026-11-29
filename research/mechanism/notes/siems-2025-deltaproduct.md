# DeltaProduct: state tracking via Householder products (Siems, Carstensen, Zela, Hutter, Pontil & Grazzi 2025)

Citation: J. Siems, T. Carstensen, A. Zela, F. Hutter, M. Pontil, R. Grazzi. "DeltaProduct: Improving State-Tracking in Linear RNNs via Householder Products." NeurIPS 2025. arXiv:2502.10297v7 (22 Oct 2025). Implemented in the flash-linear-attention library.

What I read: the arXiv v7 PDF, text-extracted. In full: abstract, §1–6 (introduction, background, related work, the method and its expressivity theorems with Table 1, experiments on state tracking and language modelling, conclusion). Figures through captions and text (the per-length curves are not quoted numerically). Not read: Appendix B (proofs of Theorems 1, 2, 4, 7; Prop. 1; RWKV-7-matrix variant B.4; stability B.6) and C (experimental details, Chomsky-hierarchy results C.2, extra LM tables). Peng et al. (RWKV-7) is cited here and not read.

## The object
- DeltaNet: H_i = (I − β_i k_i k_iᵀ) H_{i−1} + β_i k_i v_iᵀ, one step of online gradient descent on L_i(H) = ½‖Hᵀk_i − v_i‖².
- **DeltaProduct**: n_h gradient steps per token with n_h keys, values and betas (β ∈ [0,1] or [0,2] via 2·sigmoid):
  A(x_i) = Π_{j=1}^{n_h} (I − β_{i,j} k_{i,j} k_{i,j}ᵀ), B(x_i) = Σ_j (Π_{k=j+1}^{n_h} (I − β_{i,k} k_{i,k} k_{i,k}ᵀ)) β_{i,j} k_{i,j} v_{i,j}ᵀ.
  A is identity plus a rank-≤ n_h matrix; ‖A‖ ≤ 1 always (product of norm-≤1 factors).
- **Gated DeltaProduct**: A(x_i) = g_i Π_j (…), scalar g_i ∈ [0,1] (from Mamba2); the gate supplies resets.
- Geometry: two reflections with normals at angle θ compose to a rotation by 2θ (Fig. 3); by Cartan–Dieudonné any n×n orthogonal matrix is a product of ≤ n reflections. Identical keys collapse to one Householder (no gain); orthogonal keys give identity plus a symmetric rank-n_h matrix; only non-trivially dependent keys give non-symmetric products with possibly complex eigenvalues.

## Theorems (as stated in the main text)
- **Thm 1.** For any n there is a DeltaProduct solving the S_n word problem with (i) one layer and n_h = n − 1 (Grazzi et al. Thm 3), (ii) 3 layers with n_h > 1, or (iii) 4 layers with n_h = 1; (ii)–(iii) need the second-last layer's MLP to compute a lookup table of size 2m × (n!)^{2m}, m = ⌈(n−1)/n_h⌉ (early layers factor m consecutive permutations into simpler ones applied with a delay).
- **Thm 2.** For any n_h ≥ 1 and any regular language there is a Gated DeltaProduct with finitely many layers recognising it (Krohn–Rhodes: permutation-reset components, gates for resets).
- **Thm 4 (appendix, stated in Table 1).** One layer with n_h products handles finite subgroups of O(n_h), and of SO(n_h + 1) for even n_h.
- Table 1: (Gated) DeltaNet, 1 layer: S_n with only 2-permutations; 2 layers: Z_n, D_n; 4 layers: S_n with the lookup table; Gated: regular languages. DeltaProduct n_h > 1, 1 layer: S_n with only (n_h+1)-permutations; 3 layers: S_n with lookup. RWKV-7 (cited) reaches all regular languages in 4 layers using "copy" matrices of norm √2, giving up the stability guarantee. Open question stated: a continuous, stable parameterisation that recognises any regular language in a fixed number of layers.

## Key results
- Group word problems (S₃, S₄, A₅, S₅; train 128, test to 512; eigenvalues [−1,1]). One layer: S₃ needs n_h = 2, S₅ n_h = 4; S₄ and A₅ extrapolate with only n_h = 2, because S₄ ≅ rotation group of the cube and A₅ ≅ rotation group of the dodecahedron, subgroups of SO(3). The learned S₄ head has β ≈ 2 for both factors (two reflections = a rotation) and its keys lie in a 3-D subspace (3 principal components > 95% of variance). With [0,1], no n_h fits even the training length.
- Depth instead of n_h (n_h = 1): to fit the training length S₃ needed 3 layers, S₄ 6, A₅ 3; S₅ not fitted with 10. Depth is less effective than n_h and hurts extrapolation.
- Language modelling (FineWeb; train context 4096): length extrapolation on CodeParrot, OpenThoughts-Math and TriviaQA improves sharply from n_h = 1 to 2, and degradation is minimal at n_h = 3; DeltaProduct₂ with 8 heads (392M) beats parameter-matched DeltaNet with 12 heads. Effective rank of H_i: DeltaNet's rank grows beyond the training context; some DeltaProduct heads refresh at BOS tokens and decay; gated variants drive rank near zero after BOS. The authors attribute better extrapolation to faster forgetting (n_h rank-1 erasures per token). DeltaProduct₃ without a gate is comparable to Gated DeltaNet. Training cost grows linearly in n_h.

## What it offers an event-driven affective state
- **A tunable, stable, parallel family that spans the whole algebra.** Per event: rank-n_h rotations/reflections (reversible re-orientations of the affective sub-state), a scalar gate for resets (mood switch, forgetting), identity for neutral ticks. Every event operator has norm ≤ 1, so long sessions cannot blow up.
- **Interpretable learned structure, demonstrated.** The S₄ head learned the geometric representation (rotations of a cube) and the keys concentrated in the 3-D subspace that representation needs. That is the kind of evidence the mechanism search needs: the learned per-event operators can be read off, composed, and checked against an algebraic hypothesis (are two event types' operators commuting? is a third an idempotent?).
- **Time scales from resets, observed.** The effective-rank traces show heads that refresh at boundary events and otherwise decay; in affect terms, components whose content lasts until a "boundary" event (a turn end, a topic shift, a disclosure) rather than for a fixed τ.
- **Compositional generalisation as extrapolation.** Correctly learned per-event operators extrapolate to 4× the training length on S₃–S₅; this is the property candidate 1 claimed and did not have (its "routes" were reorderings of a sum).

## What it cannot do
- Groups need many Householders or layers in practice; S₅ with 3-cycles remains hard.
- Resets come from a scalar gate on the whole head (all-or-nothing per head), or from n Householders for an exact zero; a reset to an arbitrary *learned target state* is expressed through B, coupled to the delta-rule key/value write.
- Everything shown is on discrete tokens with abundant supervision (word problems) or web-scale LM; nothing on small, noisy, continuous event streams.

## Relation to repo notes and the current core
- **sun-2024-test-time-training-layers.md.** DeltaProduct is literally "more inner gradient steps per token" in the TTT view; this paper shows that the number of inner steps sets the algebra (rank of the update, access to rotations), not only the fit.
- **irie-kirsch-2022-self-referential-weight-matrix.md.** Same delta-rule family; DeltaProduct gets expressivity by products of linear updates instead of self-reference.
- **chang-2019-antisymmetricrnn.md.** Both aim at norm-preserving dynamics; DeltaProduct obtains rotations as data-dependent products of reflections, outside the nonlinearity, so a scan applies.
- **koutnik-2014-clockwork-rnn.md.** Clockwork fixes time scales by schedule; here the effective time scale of a head is learned and event-driven (refresh at BOS, decay elsewhere).
- **foundations/design-cayley-ledger.md.** The core's slow state is per-channel and diagonal; DeltaProduct's matrix state mixes channels per event with a norm bound, which is the analogue, for the state, of the per-expression gain bound the wrap provides for the output. A norm-≤1 transition does not bound how much of his face a T-state carries (that is a type question: T-only inputs), but it does bound amplification over time.

## Verdict
Core source for the "learned semigroup" option: the best-evidenced stable, parallel, matrix-valued recurrence whose per-event operators can be rotations, reflections and (with gating) resets, with a demonstration that the learned operators are interpretable as a group representation.
