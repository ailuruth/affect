# Core-operation round CA (fixed 2026-12-12T15:50Z; first round under the operator's decision of 2026-12-13; 2 designers, 1 critic)

**Why:** the operator stopped the IS-v2 line and redefined the goal (problem-core-operation.md, binding; read it first). Rounds AT–BB are history: you may read them for what they learned about the problem, but you build nothing on their mechanisms and carry over none of their named devices.

**The goal.** One general core operation, with the mathematical depth of attention, that builds and changes her internal state from experience. Attention is the model: one operation, defined once, from which many behaviours follow without being named in it.

**Binding:** read first:
- research/mechanism/problem-core-operation.md (the decision);
- brief.md at the repository root: Goal, Long-term goal, Principles;
- research/mechanism/problem-internal-state-v2.md (what her state is for: emotion emerging from a rich learned state, reading the other through her own body, learning by living);
- research/mechanism/constraints.md, sections 1–3 (signals, channels, typing: what the operation reads and writes).

## Rules for a design
- **One operation, defined once,** with its equations: the objects it acts on (shapes, spaces), the forward map, how it is composed or iterated over time, and how its parameters and its state change with experience.
- **Nothing named in the mechanism.** No term, state, slot, gate, prior or loss may refer to a specific situation or behaviour (a partner who stops, leaves, protests, repairs, returns; a vigil; a spell). Behaviours appear only as things the operation could come to do after learning from data; you may illustrate one as a possible consequence, clearly marked as an illustration, never as a part.
- **No hand-set tables.** Every constant is listed with whether it is a learned parameter, a hyperparameter of learning, or a structural choice, and each structural choice is argued.
- **Depth over coverage.** Give the reasoning: what the operation can represent (expressivity, what functions or state dynamics it spans), what inductive bias it carries and why that bias fits an internal state, how it learns (objective, credit assignment over time, stability), its cost, and its failure modes.
- **Against existing operations, in the original:** say exactly how it differs from, and what it can do that cannot be done by, attention (softmax and linear), state-space models (S4, Mamba), fast-weight and delta-rule memories, memory networks / NTM, Hopfield networks, predictive-coding and active-inference updates, and any closer prior work you find. Derivations and arguments are welcome; rigorous proofs are not required.
- **No validation.** No simulations, scripted partners, gates or benchmarks. Do not run experiments. Short symbolic or numerical sanity checks of an equation (e.g. that a map is well-defined, a shape matches) are allowed if you need them, inside your own /tmp/claude-0/<id>/ folder.
- **Operator switches** (`hostile.binds`, `bond.any`, `detach`, `letgo.operator`, L27, `protest.valued`, `own.time`, `ache.ages`, `mourn.drains`, …) are never decided. Say only, from a neutral reading, where the operation leaves room for them.

## Designs (independent; each writes a complete operation)

| File | Starting angle (an angle, not a constraint) |
|---|---|
| CA1-*.md (designer chooses the name) | Start from attention's read/write structure: what generalization of query–key–value retrieval, applied to her own state and her experience, builds and rewrites that state. |
| CA2-*.md (designer chooses the name) | Start from dynamics: a state that changes itself, and how one learned law of change over a rich state can carry what experience leaves behind. |

The two must not coordinate; the critic compares them.

## Critique (one critic)

| Critic | Reviews |
|---|---|
| CCA1 | CA1, CA2 |

The critic judges each operation on depth, originality, internal consistency, and whether anything is hand-coded (anything that names a situation counts as hand-coded). Every objection carries a repair. It:
- gives the strongest form of each design first;
- checks the equations for consistency (shapes, well-definedness, what is learned versus set);
- names the closest prior work for each and states what is genuinely new;
- assesses breadth: what could emerge, not what is handled;
- calls a design fatal only if no repair keeps its core;
- names ONE most original design and ONE boldest;
- names the strongest operation(s) and two designer slots for the next round, deepening it.

Nothing is averaged. No experiments are run in this round.
