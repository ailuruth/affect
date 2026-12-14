# Core-operation round CF (fixed 2026-12-14T10:30:58Z; full pace; 6 designers, 3 critics; a widening round)

**Why:** this round widens the search (Report 81; critics CCE1–CCE3). Five of six designers start from a field not used so far, and one deepens the strongest line. Full pace runs until Wednesday 2026-12-16 03:00 KST. No experiments are run.

**Fields used so far** (a widening designer must not simply restate them): attention; dynamical systems and state-space models; Bayesian evidence and clocks (filters, frailty, subordination); optimal transport; operator theory (Koopman); path algebra and connections; nonequilibrium physics; multi-target tracking (random finite sets); causal decision theory.

**The goal (problem-core-operation.md, binding).** One general core operation, with the mathematical depth of attention, that builds and changes her internal state from experience. Nothing named in the mechanism; no validation.

**Binding:** read first:
- research/mechanism/problem-core-operation.md;
- brief.md at the repository root: Goal, Long-term goal, Principles;
- problem-internal-state-v2.md and constraints.md §1–3;
- Report 81 in report.md (the summary and the report): what the line so far has reached and what it still cannot do (a stability statement across ticks, curiosity when no need presses, replay, an open place for `seek.forecast`, her own words as evidence);
- candidates/op-round-CE/: skim CE1 and CE6 at least, to know the strongest line you must be compared with; read all three critiques (critic-CCE1.md, critic-CCE2.md, critic-CCE3.md), especially the CF slot each proposes. **A widening designer starts from its field, not from the family; it must still say what its operation can do that the strongest line (CE1 + CE3 + CE2 + CE6) cannot, and the reverse. CF6 must answer or repair every serious objection raised against its parents.**

## Rules for a design



- **One operation, defined once,** with its equations: the objects it acts on (shapes, spaces), the forward map, how it is composed or iterated over time, and how its parameters and its state change with experience.
- **Nothing named in the mechanism.** No term, state, slot, gate, prior or loss may refer to a specific situation or behaviour (a partner who stops, leaves, protests, repairs, returns; a vigil; a spell). Behaviours appear only as things the operation could come to do after learning from data; you may illustrate one as a possible consequence, clearly marked as an illustration, never as a part.
- **No hand-set tables.** Every constant is listed with whether it is a learned parameter, a hyperparameter of learning, or a structural choice, and each structural choice is argued.
- **Depth over coverage.** Give the reasoning: what the operation can represent (expressivity, what functions or state dynamics it spans), what inductive bias it carries and why that bias fits an internal state, how it learns (objective, credit assignment over time, stability), its cost, and its failure modes.
- **Against existing operations, in the original:** say exactly how it differs from, and what it can do that cannot be done by, attention (softmax and linear), state-space models (S4, Mamba), fast-weight and delta-rule memories, memory networks / NTM, Hopfield networks, predictive-coding and active-inference updates, and any closer prior work you find. Derivations and arguments are welcome; rigorous proofs are not required.
- **No validation.** No simulations, scripted partners, gates or benchmarks. Do not run experiments. Short symbolic or numerical sanity checks of an equation (e.g. that a map is well-defined, a shape matches) are allowed if you need them, inside your own /tmp/claude-0/<id>/ folder.
- **Operator switches** (`hostile.binds`, `bond.any`, `detach`, `letgo.operator`, L27, `protest.valued`, `own.time`, `ache.ages`, `mourn.drains`, …) are never decided. Say only, from a neutral reading, where the operation leaves room for them.

## Designs

| File | Starts from | Slot |
|---|---|---|
| CF1-*.md | **new field:** predictive state representations and observable operator models (Littman, Sutton & Singh 2001; Jaeger 2000; Hsu, Kakade & Zhang 2012; Boots et al.) | **State as action-conditioned predictions** of what she will next observe, with no latent causes, so her act is causal by construction. The operation as one update of a predictive state; how needs enter; how it learns online; what it can represent that a latent-cause filter cannot, and the reverse. |
| CF2-*.md | **new field:** hippocampal map models and memory consolidation (Tolman–Eichenbaum Machine; clone-structured cognitive graphs; cloned HMMs; successor representations; replay in systems consolidation) | **Structure apart from content:** a learned relational structure reused across contents, clones for higher-order order, and **replay as part of the operation** (offline passes that move the state), defined once. |
| CF3-*.md | **new field:** categorical cybernetics and Markov categories (Bayesian lenses, Smithe; open games; Fritz's Markov categories; string diagrams for conditioning and intervention) | **The operation as a composable lens:** predict forward, update backward, act as an intervention; conditioning, intervention, her cut of her own output and the total-versus-direct split that leaves `seek.forecast` open, all as diagram rewrites. Say what the categorical view adds as an operation, not only as notation. |
| CF4-*.md | **new field:** cellular sheaves and sheaf diffusion (Hansen & Ghrist; Bodnar et al. neural sheaf diffusion) | **State as sections of a learned sheaf** over a learned complex of contexts; updates by sheaf-Laplacian diffusion with learned restriction maps; disagreement between contexts (first cohomology) as a read-out she can feel. |
| CF5-*.md | **new field:** developmental robotics and intrinsic motivation (learning progress, Oudeyer & Kaplan; Schmidhuber's compression progress; empowerment) | **Curiosity from the core:** learning progress of her own operation as a satiable need, so exploration at rest follows from the same operation rather than being added; boundedness; how it differs from active inference's epistemic term. |
| CF6-*.md | CE1 + CE3 + CE2 + CE6 (CE5 as alternative) | **The joined family as one operation, with every round-CE repair:** lived zero-mean command effects except on her own face and voice; the non-optimistic act everywhere; a separate appraisal channel for Claude's reading of him; an open place for `seek.forecast`; CCE1's closed-form repairs; a stability statement across ticks for the closed loop of act and filter. State how CE5 is its alternative form. |

Every designer works independently; the critics reconcile them.

## Critique (three critics, each reviewing every design)


| Critic | Angle | Reviews |
|---|---|---|
| CCF1 | mathematics and internal consistency: shapes, well-definedness, claimed derivations and special cases re-derived, stability, what is learned versus set | CF1–CF6 |
| CCF2 | originality against prior work, read in the original (ML, neuroscience, physics, mathematics); what is genuinely new; expressivity against attention, SSMs, memories and each field's own standard operations | CF1–CF6 |
| CCF3 | the goal and principles: hand-coding (anything that names a situation counts), breadth of what could emerge, fit to brief.md's Principles (emotion from a rich learned state, reading the other through her own body, learning by living), seams | CF1–CF6 |

Each critic:
- gives the strongest form of each design first;
- pairs every objection with a repair;
- calls a design fatal only if no repair keeps its core;
- names ONE most original design and ONE boldest;
- says which designs can be joined or are special cases of each other;
- names the strongest operation(s) and proposes slots for the next round, CG (up to 6), a deepening round: it may join a widening design with the strongest line, or deepen a widening design that proves stronger.

Nothing is averaged. No experiments are run in this round.
