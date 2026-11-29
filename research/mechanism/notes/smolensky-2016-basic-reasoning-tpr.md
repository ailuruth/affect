# Basic reasoning with tensor product representations (Smolensky, Lee, He, Yih, Gao & Deng 2016), as the open restatement of Smolensky 1990

Citation: P. Smolensky, M. Lee, X. He, W. Yih, J. Gao, L. Deng. "Basic reasoning with tensor product representations." arXiv:1601.02745, 2016. It restates the tensor product representation (TPR) of P. Smolensky, "Tensor product variable binding and the representation of symbolic structures in connectionist systems," *Artificial Intelligence* 46(1-2):159-216, 1990.

What I read: arXiv:1601.02745 in full (8 pages: §0 synopsis of TPR, §1 the bAbI example, §2 the simplifications, §3 general treatment; the §3 equations are partly garbled in the text extraction). **Smolensky 1990 itself was not read**: it is closed (Semantic Scholar lists no open copy) and no author copy was reachable. Statements about TPR below are from the 2016 restatement, of which Smolensky is first author.

## The object
- **Filler/role decomposition.** A structure s is a set of bindings {f_k / r_k}. Fillers are encoded by vectors f_k in V_F, roles by vectors r_k in V_R ("Role tensors are a principal innovation of TPR").
- **Binding is the tensor product, superposition is the sum:** s = Σ_k f_k ⊗ r_k ∈ V_F ⊗ V_R. For order 2, f ⊗ r = f rᵀ, a matrix.
- **Unbinding is the inner product.** With orthonormal roles, s •₂₃ r_j = s r_j = f_j exactly. Orthonormality is not required: with linearly independent role vectors, unbind with the dual vectors r_k⁺ (rows of the inverse of the matrix whose columns are the r_k), r_j · r_k⁺ = δ_jk. Fillers are distributed vectors, not one-hot.
- **Contextual roles give higher order.** A proposition P(a, b, c) is P ⊗ a ⊗ b ⊗ c; a knowledge base is the sum over propositions. Querying P₂(a₂, b₂, x) is a contraction: x = B •(P₂ ⊗ a₂ ⊗ b₂), which returns c₂ because every other term has a zero inner-product factor.
- **Inference rules are multilinear operators on the state.** Transitivity (x at y and y at z implies x at z) becomes, after dropping the single predicate and the time stamps, plain matrix multiplication: X = f mᵀ, Y = m gᵀ gives XY = f (mᵀm) gᵀ = f gᵀ. Persistence is a linear operator (1 + P(t)) on the state tensor; a negated fact is a negative tensor that cancels the persisted one ("John dropped the apple" adds −@⊗a⊗j⊗t).
- **A "model" instead of stored facts.** For path finding, directions are matrices N, E with S = N⁻¹, W = E⁻¹, and "x is north of y" is the relation x = N y. Inverse relations then follow from algebra rather than from stored rules. Needs range(N|L) and range(E|L) independent, so 2|L| ≤ d.
- **Result (programmed, not learned):** the hand-built simplification (Lee et al. 2016) scores 100% on all bAbI categories except C5 99.8% and C16 99.5%; the authors say this cannot be compared with learned models.

## What it offers for a relational affective state
- **What the state is.** The relational idea is literally an order-2 TPR: M = Σ_k m_k ⊗ h_k, where h_k is a pattern in the agent's reading of him (role) and m_k is the agent's own felt pattern bound to it (filler). Unbinding M h = m is "what I feel when he is like this". The design's "map from my reading of him to my felt state" is exactly the TPR unbinding operation.
- **Emotion about him without labels.** In TPR, structure lives in which fillers are bound to which roles, not in named variables. "Glad for him" would be a binding whose filler (my pleasure direction) is bound to the role "his good outcome" with positive sign; gloating is the same role bound to the same filler with the opposite sign, or bound to a different (his bad outcome) role. Four OCC cells become sign patterns of one learned binding, readable by unbinding with probe vectors. Nothing in the representation names them.
- **Events as operators.** The 2016 paper shows the TPR way of handling updates: a fact is added as a tensor, a retraction as its negative, a rule as a multilinear map. For the engine: an event about him acts on the role factor (I ⊗ B, changes his reading), an event about the agent acts on the filler factor (A ⊗ I), and an event that changes the relation (he insults me) writes a new binding, an entangling update.
- **Rank as a readable quantity.** A single binding is rank 1. A relation in which several aspects of him map to several distinct feelings has rank > 1. Rank and the signs of singular directions are inspectable without labels.
- **Order effects.** Writes are additive and commute; unbinding is linear. Order effects appear only with non-additive updates (the persistence operator, or Schlag-style write-with-removal; see schlag-schmidhuber-2018-third-order-tpr.md).
- **Reading him through its own body.** TPR is agnostic about the role space. If the role vectors h are the agent's own body-state coordinates (his face read through the agent's own face model), the binding maps "his state, in my body coordinates" to "my state". TPR itself says nothing about this.

## Limits
- Everything here is hand-designed: role/filler decompositions and the vectors are chosen by the modeller. The paper does not learn them.
- Capacity: exact unbinding needs linearly independent roles, so at most d bindings in d dimensions; beyond that, superposition interferes.
- **The flat-to-copy concern in TPR form.** If the role and filler spaces are the same body space and M is learned to predict the agent's response, the trivial solution M = I (bind each pattern of him to the same pattern in me) is copying, and M = c·I is the scalar dial. TPR gives the vocabulary to forbid it (constrain M to have no component along I, or to have signs set per binding by the relation), but it does not forbid it.

## Relation to existing repo notes
- **altafini-2013-signed-consensus.md**: Altafini's signed consensus is the special case M = sign × I per edge; structural balance is the existence of a ±1 gauge. A TPR relational map generalises the edge sign to a full matrix per relation, of which the sign is the top singular value's sign.
- **preston-de-waal-2002-perception-action-model.md**: the PAM is M = g·I with g set by familiarity: rank-full, sign-positive, the copy map. Any relational design must show its learned M is not drawn to I.

## Verdict
adopt (as the formal vocabulary). TPR is the exact language for "a map from his reading to my state": binding, unbinding, rank, signs, and events as operators on factors. It supplies no learning and no protection from the identity solution.
