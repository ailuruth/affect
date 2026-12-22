# Short-operation round FA (restated 2026-12-22T07:10Z; widening; 6 designers, 3 critics; design only)

**Restated during the round** under the operator decision of 2026-12-22 (problem-core-operation.md, last section): the search is design only. The first version of this brief asked for a code base, listings, prices and repairs to code; all of that is withdrawn. The first version is in the git history.

**Why these slots:** the last round showed what the reaction network (EZ2) cannot do: hold three or more conditions that exclude each other, end a condition by itself, or keep the order of events. It also showed that nothing in the objective gives training a reason to hold a condition. The round spends itself on those ideas.

**Read:** the two operator decisions (problem-core-operation.md, 2026-12-21 and 2026-12-22); brief.md at the repository root (Goal and Principles); the summary of report.md; the design you deepen, for its operation and its reasoning only.

## What a design file contains, and nothing else

1. **The operation** in at most three equations, first. Standard primitives may be used by name; no hidden sub-equations.
2. **What is learned:** state, inputs, outputs and parameters with their shapes, in prose.
3. **The training data and the objective:** what is predicted, on which data, and why that would lead training to the ability the design claims.
4. **How it differs** from attention, state-space models and memory networks, and from the nearest earlier design; what it can represent that they cannot, or a plain statement that it cannot.

Reasoning and hand proofs that support these four points belong with them. Aim for a file a person can read in ten minutes.

**Not in a file:** code, pseudo-code, listings, code bases, harnesses, interfaces, file lists, build maps, run commands, test scripts, prices per card, token counts, tables of settings.

**Still binding:** learned, not derived; no named situation, behaviour or emotion category; no simulations or experiments, no data access; no scripts, even private ones: algebra is done by hand and shown; no operator switch decided (if the operation depends on one, say so in a sentence); no fixed text for Claude.

## Designs

| File | Origin | The idea |
|---|---|---|
| FA1 | new field: motor synergies | the state is which few learned movement patterns are under way and how far along each is |
| FA2 | new field: competing populations | any number of conditions that exclude each other and can give way to one another by themselves |
| FA3 | new field: non-commuting rotations, tensor networks | a bounded state that keeps the order in which things happened |
| FA4 | new field: immune memory | many weak recognisers, of which those that met something multiply and stay: can one rare event be kept without a flag that says "keep"? |
| FA5 | deepens EZ2, EZ3 | the reaction network: what kind of operation it is, how it could learn to hold a condition when nothing now rewards that, and what its order costs |
| FA6 | deepens EZ4, EZ5 | the exchange state and the neural field as operations, and what a need adds to a state that holds something |

## Critique (three critics, each reading every design in full)

- **CCFA1, depth and originality:** is the central claim true (checked by hand); what can the operation represent that attention, state-space models, memory networks and earlier designs cannot; is it a special case of something known.
- **CCFA2, trainability in principle:** does the objective give training a reason to find the claimed ability; do gradients reach it over long times; what simpler solution would training prefer.
- **CCFA3, consistency and hand-coding:** do the parts agree with each other and with brief.md's Principles; is anything derived, named or decided that should be learned or left to the operator.

Each critic counts the equations first and says whether the operation got longer or shorter; gives each design's strongest form; pairs every objection with a repair; names one most promising and one boldest design; says which designs can be joined in three equations; and proposes ideas for round FB. **Critics do not review code, prices or interfaces,** and write no scripts.
