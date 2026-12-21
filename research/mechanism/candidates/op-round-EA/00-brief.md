# Core-operation round EA (fixed 2026-12-21; consolidation round under the operator decision of 2026-12-21; up to 6 designers, 3 critics)

**Why:** by the operator's decision of 2026-12-21 (research/mechanism/problem-core-operation.md, last section), the DU–DW line stops and is kept as history. Every design from now on must be **short** (the whole operation in at most three equations, as attention is softmax(QKᵀ/√d)V) and **learned, not derived** (a differentiable, parametrised operation trained end to end on real interaction data, with its training data and objective stated). This first round consolidates: it reads reports 1–125, keeps only the ingredients that could live inside a short trained operation, drops the rest, and writes 2–3 short candidates from them. The round DX brief is superseded and not run.

## Phase 1: ingredients (three extractors, in parallel)

| File | Reads | Lines of report.md |
|---|---|---|
| X1-ingredients-reports-1-33.md | Reports 1–33 (rounds A–U and the early core searches) | 7964 to the end |
| X2-ingredients-reports-34-54.md | Reports 34–54 | 5052–7963 |
| X3-ingredients-reports-55-125.md | Reports 55–125 (rounds V–DW, incl. the core-operation line CA–DW) | 509–5051 |

report.md is ordered newest first; each extractor reads only its line range (in chunks), opening a design file in candidates/ only where a report's description is too thin to state an ingredient.

**An ingredient** is something that could be one part of a short differentiable operation: a structure (a kind of state, a factorisation, a coupling), an update form (how state is written, gated, forgotten, normalised), a read-out form, a training signal or objective, an invariance or constraint that a parametrisation can carry by construction. For each: a name; its form in one line of mathematics; where it came from (report number, round, design id); what it would let a trained operation learn; and a one-line reason it can live inside a short trained operation.

**Dropped:** everything else, listed briefly by kind with one line why: hand-derived behavioural laws, anything that names a situation or behaviour, bookkeeping and ledgers that no trained forward pass needs, certificates and proofs about hand-set dynamics, switch placements (these stay on the operator's list, untouched), and anything that exists only to patch another hand-built part. Do not drop an idea merely because it was once written as a hand law if its *form* could be learned (say so).

Each extractor ends with its top 8 ingredients ranked by how much they would add to a short trained operation.

## Phase 2: candidates (three designers, in parallel, after phase 1)

Each designer reads all three ingredient files and writes one candidate. Slots differ by the kind of state, so the three candidates are genuinely different:

| File | Slot |
|---|---|
| EA1-*.md | **A fixed-size recurrent state.** Her state is a vector or matrix of fixed size updated once per frame (as in a state-space model or a gated recurrent cell), built from the strongest ingredients. |
| EA2-*.md | **A growing memory read by attention.** Her state includes a store of what she lived, written and forgotten by learned rules and read by attention, built from the strongest ingredients. |
| EA3-*.md | **The designer's own strongest shape**, which must differ in kind from both of the above (for example: fast weights written by experience; two coupled states, hers and her read of the other through her own body; a slow and a fast state). |

## Rules for a design (every candidate, every round from now on)

1. **At most three equations** for the whole operation, each one display line. Standard primitives may be used by name (matrix product, softmax, sigmoid, tanh, LayerNorm, a stated MLP with its widths, a stated convolution, a linear recurrence); any other function must be one of the three equations. Write the three equations first, at the top, before any explanation. Count them honestly: no hidden sub-equations.
2. **Differentiable and parametrised.** List every parameter with its shape, the state with its shape, the inputs and outputs with their shapes, and the cost per frame. Give a rough parameter count.
3. **Learned, not derived.** No behavioural law derived by hand. Every behaviour is something the trained operation could come to do. State the **training data** (Seamless Interaction train split, and similar real interaction data, as read through the features in training/data/README.md and training/data/loader.py: per 100 ms windows of both people) and the **objective** (what is predicted or optimised, as a loss), and why that objective makes her internal state carry what brief.md's Principles ask for. Designers may read the data documentation and loader code for shapes; they never open data.
4. **No named situation or behaviour** anywhere in the mechanism (2026-12-13 rule). No emotion categories built in.
5. **Comparison** with attention, state-space models (S4, Mamba), linear attention and fast weights, gated recurrent cells (LSTM, GRU), memory networks (NTM, DNC): what this operation can represent or learn that they cannot, or why it is not just one of them.
6. **Ingredients:** name each ingredient used and cite it to the X-files (and through them to its report). Say what was deliberately left out.
7. **Implementable directly:** a pseudo-code forward pass of at most 30 lines with shapes; how it is trained (batching, sequence length, loss); what is compared against (the baselines it must beat when trained).
8. **Switches:** the operator's switches are never decided. Where a trained operation would need one set, write it as a configuration the operator chooses. No new fixed prompt text for Claude.
9. **No experiments in this round:** no training, no simulations, no data. Small private algebra or shape checks in /tmp/claude-0/<id>/ are fine and are not evidence.

## Critique (three critics, each reviewing every candidate)

| Critic | Angle | Reviews |
|---|---|---|
| CCEA1 | mathematics and depth: the equations re-derived; expressivity against attention, SSMs, linear attention and fast weights, gated cells, memory networks, read in the original; originality | EA1–EA3 |
| CCEA2 | trainability and implementability: shapes, parameters, gradient flow, stability over long sequences, cost per frame, whether the objective can be computed from the stated features, whether it could be implemented directly from the file | EA1–EA3 |
| CCEA3 | the goal and principles: learned versus derived (any hand law hidden in a parametrisation counts), named situations or categories, breadth of what could emerge, fit to brief.md's Principles, honesty of the ingredient provenance | EA1–EA3 |

Each critic:
- **first checks the equation count** (at most three; anything longer is out unless a repair makes it short);
- gives the strongest form of each candidate first;
- pairs every objection with a repair;
- calls a candidate out only if no repair keeps it short, learned and unnamed;
- names ONE most promising candidate and ONE boldest;
- says which candidates can be joined or are special cases of each other (a join must also be at most three equations);
- proposes slots for the next round, EB (up to 6 designers and 3 critics until 2026-12-23 03:00 KST), a deepening round on the candidates.

Nothing is averaged. No experiments are run in this round.
