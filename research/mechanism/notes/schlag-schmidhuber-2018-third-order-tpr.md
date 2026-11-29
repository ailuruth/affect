# Learning to reason with third-order tensor products (Schlag & Schmidhuber 2018)

Citation: I. Schlag, J. Schmidhuber. "Learning to reason with third order tensor products." *NeurIPS* 2018 (Advances in Neural Information Processing Systems 31). arXiv:1811.12143 (v2, January 2019). Code: github.com/ischlag/TPR-RNN.

What I read: the arXiv PDF in full, including Appendix A (hyper-parameters), B (per-task runs) and C (similarity matrices).

## The object
- **State:** an order-3 tensor F_t ∈ V_Entity ⊗ V_Relation ⊗ V_Entity, updated additively, F_t = F_{t−1} + ΔF_t, F_0 = 0. It is a fast-weight memory: its values are "context-specific weights which are not trained by gradient descent but constructed incrementally during inference".
- **Input:** each sentence → s_t = Σ_i d_i ⊙ p_i (word embeddings times learned position vectors).
- **Five MLPs** (two layers, tanh) read s_t into two entities e⁽¹⁾, e⁽²⁾ and three relations r⁽¹⁾, r⁽²⁾, r⁽³⁾.
- **Three write operations, each "remove the old binding, write the new one":**
  - write: ŵ = (F •₃₄ e⁽¹⁾) •₂₃ r⁽¹⁾; W = −(e⁽¹⁾ ⊗ r⁽¹⁾ ⊗ ŵ) + (e⁽¹⁾ ⊗ r⁽¹⁾ ⊗ e⁽²⁾).
  - move: m̂ = (F •₃₄ e⁽¹⁾) •₂₃ r⁽²⁾; M = −(e⁽¹⁾ ⊗ r⁽²⁾ ⊗ m̂) + (e⁽¹⁾ ⊗ r⁽²⁾ ⊗ ŵ).
  - backlink: b̂ = (F •₃₄ e⁽²⁾) •₂₃ r⁽³⁾; B = −(e⁽²⁾ ⊗ r⁽³⁾ ⊗ b̂) + (e⁽²⁾ ⊗ r⁽³⁾ ⊗ e⁽¹⁾).
  - ΔF = W + M + B.
- **Inference:** from the question, an entity n and three relations l⁽ʲ⁾; î⁽¹⁾ = LN((F •₃₄ n) •₂₃ l⁽¹⁾), î⁽²⁾ = LN((F •₃₄ î⁽¹⁾) •₂₃ l⁽²⁾), î⁽³⁾ likewise; ŷ = softmax(Z Σ_i î⁽ⁱ⁾). Repeated unbinding is graph traversal.
- Sizes: single-task dim(V_Entity) = 15, dim(V_Relation) = 10; all-tasks 40 and 20, hidden 90.

## Results (bAbI 10k, no supporting-fact supervision)
- All-tasks, 10 runs: mean error 1.34 ± 0.52%, failed tasks (> 5%) 0.86 ± 1.11; against DNC 12.8 ± 4.7, SDNC 6.4 ± 2.5, REN 9.7 ± 2.6. Under 5% error within 250k steps (48 h).
- Single-task, 5 runs: mean 1.12 ± 1.19% (best 0.17%); task 19 (path finding) unstable, 12.64 ± 17.39 (seeds either solve it or fail).
- Ablation (single-task): write only fails tasks 3, 6, 9, 10, 12, 13, 17, 19; write + move fails 9, 10, 13, 17; write + backlink fails only 3.
- **Learned factors are near-orthogonal and interpretable:** in task 3, e⁽¹⁾ clusters into 4 near-orthogonal groups, one per person, independent of other content; r⁽¹⁾ into three clusters matching move / pick up / drop.
- **Systematic generalisation:** five new names, trained on 8/8, 6/8, 4/8, 2/8 and 1/8 of eight tasks, tested on all 40 name-task pairs: high accuracy on pairs never trained (Figure 5; read from the figure only, the text gives no table).
- Limits stated by the authors: memory cost of backprop through many time-varying variables; vanishing/exploding activations from multiplicative fast weights (occasional NaN at initialisation, handled by restarts); sentence-level input makes the DNC comparison "a bit inconclusive".

## What it offers for a relational affective state
- **What the state is.** The closest working precedent for the design idea: a learned, multiplicative, rank-structured state in which an entity (him, me) and a relation are bound and the result is read by contraction. A relational affective state could be F ∈ V_mine ⊗ V_relation-aspect ⊗ V_his, or the order-2 slice M = F •r for the current relation.
- **Emotion about him without labels.** The paper is the evidence that, trained only on a task loss, the factor MLPs separate "who" from "what relation" into near-orthogonal clusters. For the engine, that would be a person factor and a relation factor emerging without labels, and the sign pattern of the binding between his outcome and the agent's reaction would be the "about him" structure.
- **Sample efficiency and recombination.** The one capability with numbers that a concatenated state plus MLP lacks here: a new entity trained on a fraction of tasks is handled on the rest, because the entity vector is reused by every relation. For the engine, the analogue is: once a relation to him is learned in some situations (his good outcome → my pleasure), it transfers to situations about him the agent has not seen, and a new person needs only his entity vector, not a new map.
- **Events as operators, and where order effects come from.** The write is not additive in effect: it reads the old binding and subtracts it before writing. Such updates do not commute (write A then B leaves B's binding; B then A leaves A's), so order effects arise from overwrite, not from the tensor product. Purely additive writes (Smolensky) commute.
- **Reading him through its own body.** Not addressed; entities are words.

## Limits
- bAbI is synthetic, symbolic and discrete; nothing here is continuous affect, a dyad or a body.
- The comparison is against memory networks and the DNC, not against a size-matched LSTM given the same sentence encoder for the generalisation test; the systematicity result is shown only for this model, so the advantage over a concatenation baseline on that test is not measured.
- Instability of multiplicative fast weights is real (task 19 seeds, NaN restarts).
- **Flat-to-copy.** The write rule's "subtract the old target, add the new" is a gain-1 replacement. In the engine, writing his current state as the filler of the agent's own role would be copying with a learned address. The relation factor has to be what carries the sign, and the identity binding must be excluded.

## Relation to existing repo notes
- **whittington-2020-tem.md** and **dyadic-map-memory.md** (candidates): TEM and the dropped dyadic map memory bind "what" to "where" with outer-product memory; this paper is the same mechanism applied to entity-relation-entity triples. The dropped candidate's failure (a stored copy route) is the risk named above.
- **irie-kirsch-2022-self-referential-weight-matrix.md** (repo root): the same fast-weight family.

## Verdict
watch (closest working precedent). It shows that a learned order-3 binding state trains end-to-end, discovers near-orthogonal entity and relation factors and recombines them; it is not evidence about affect and has no copy protection.
