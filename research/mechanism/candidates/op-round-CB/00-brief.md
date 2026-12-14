# Core-operation round CB (fixed 2026-12-14T05:00:47Z; second round under the operator's decision of 2026-12-13; 2 designers, 1 critic)

**Why:** this round deepens the strongest line named by critic CCA1 after round CA (Report 77): **the join, an evidential mobility flow**, where CA1's evidential items are the content and CA2's (J − R)∇E is the law, with R derived from evidence. No experiments are run.

**The goal (problem-core-operation.md, binding).** One general core operation, with the mathematical depth of attention, that builds and changes her internal state from experience. Nothing named in the mechanism; no validation.

**Binding:** read first:
- research/mechanism/problem-core-operation.md;
- candidates/op-round-CA/: 00-brief.md, CA1-evidential-reentrant-attention.md, CA2-mobility-flow.md and critic-CCA1.md (especially §4 on the join and §6 on the slots);
- brief.md at the repository root: Goal, Long-term goal, Principles;
- problem-internal-state-v2.md and constraints.md §1–3.

## Rules for a design

- **One operation, defined once,** with its equations: the objects it acts on (shapes, spaces), the forward map, how it is composed or iterated over time, and how its parameters and its state change with experience.
- **Nothing named in the mechanism.** No term, state, slot, gate, prior or loss may refer to a specific situation or behaviour (a partner who stops, leaves, protests, repairs, returns; a vigil; a spell). Behaviours appear only as things the operation could come to do after learning from data; you may illustrate one as a possible consequence, clearly marked as an illustration, never as a part.
- **No hand-set tables.** Every constant is listed with whether it is a learned parameter, a hyperparameter of learning, or a structural choice, and each structural choice is argued.
- **Depth over coverage.** Give the reasoning: what the operation can represent (expressivity, what functions or state dynamics it spans), what inductive bias it carries and why that bias fits an internal state, how it learns (objective, credit assignment over time, stability), its cost, and its failure modes.
- **Against existing operations, in the original:** say exactly how it differs from, and what it can do that cannot be done by, attention (softmax and linear), state-space models (S4, Mamba), fast-weight and delta-rule memories, memory networks / NTM, Hopfield networks, predictive-coding and active-inference updates, and any closer prior work you find. Derivations and arguments are welcome; rigorous proofs are not required.
- **No validation.** No simulations, scripted partners, gates or benchmarks. Do not run experiments. Short symbolic or numerical sanity checks of an equation (e.g. that a map is well-defined, a shape matches) are allowed if you need them, inside your own /tmp/claude-0/<id>/ folder.
- **Operator switches** (`hostile.binds`, `bond.any`, `detach`, `letgo.operator`, L27, `protest.valued`, `own.time`, `ache.ages`, `mourn.drains`, …) are never decided. Say only, from a neutral reading, where the operation leaves room for them.

## Designs

| File | Slot |
|---|---|
| CB1-*.md (designer chooses the name) | **Evidential mobility flow: the join written as one operation.** State: items/tokens carrying mean, per-coordinate precision and evidence counts. Energy: the tempered negative log-evidence of all current partial presentations, plus a token interaction, plus the body tilt. Mobility: inverse Fisher information (from counts) times a learned content modulation, plus a low-rank term. Circulation from the state's own attention asymmetries. Action: descent on her own output coordinates, shown to equal completion of them under the deficit-precision presentation. **Must derive:** CA1's write as the natural-gradient step; untied softmax attention, DPLR S4, gated linear attention and online EM as actual special cases of what is written; energy non-increase under held input with the count dynamics included; one stated objective serving as inner rule, outer loss and action potential, with no hand weight between prediction and her body. **Must settle and argue:** whether a need moves her state or only selects. |
| CB2-*.md (designer chooses the name) | **Time scales, consolidation and composition inside the join.** (1) Slow time scales learned by living: retention or mobility as a per-item posterior, an inferred hazard or volatility from the item's own surprise history, so months-long time constants are estimated, not set; say from the equations what the state does across gaps of hours to days. (2) Composition: factorial structure over people, topics, bodily state and time as a product of mixtures (heads as factors of one posterior), and depth as stacked applications of the one operation with deep untied key maps; derive what a low-dimensional or non-factorial ablation cannot do. (3) How the outer maps acquire bodily structure when offline data has no body channel. Build on the join as CCA1 states it; do not redefine its core. |

The two designers work independently; the critic reconciles them.

## Critique (one critic)


| Critic | Reviews |
|---|---|
| CCB1 | CB1, CB2 |

The critic judges each operation on depth, originality, internal consistency, and whether anything is hand-coded (anything that names a situation counts as hand-coded). Every objection carries a repair. It:
- gives the strongest form of each design first;
- checks the equations for consistency (shapes, well-definedness, what is learned versus set);
- names the closest prior work for each and states what is genuinely new;
- assesses breadth: what could emerge, not what is handled;
- calls a design fatal only if no repair keeps its core;
- names ONE most original design and ONE boldest;
- names the strongest operation(s) and two designer slots for the next round, deepening it.

Nothing is averaged. No experiments are run in this round.
