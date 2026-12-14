# Core-operation round CI (fixed 2026-12-14T12:10:41Z; full pace; 6 designers, 3 critics; a widening round)

**Why:** this round widens the search (Report 84; critics CCH1–CCH3). Five of six designers start from a field not used so far; one deepens. **The main thread is unity:** after round CH the joined host has become a system of modules (about twelve write rules, five kinds of state). The operator's goal is one operation, defined once. Every designer, whatever the field, must say how its operation is one operation and how it would make the host one. Full pace runs until Wednesday 2026-12-16 03:00 KST. No experiments are run.

**Fields used so far** (a widening designer must not simply restate them): attention; dynamical systems and state-space models; Bayesian evidence and clocks; optimal transport; operator theory; path algebra; nonequilibrium physics; multi-target tracking; causal decision theory and mediation; predictive state representations; hippocampal maps and replay; categorical cybernetics; cellular sheaves; intrinsic motivation and dual control; filter stability theory; system identification and optimal design.

**The goal (problem-core-operation.md, binding).** One general core operation, with the mathematical depth of attention, that builds and changes her internal state from experience. Nothing named in the mechanism; no validation.

**Binding:** read first:
- research/mechanism/problem-core-operation.md;
- brief.md at the repository root: Goal, Long-term goal, Principles;
- problem-internal-state-v2.md and constraints.md §1–3;
- Report 84 in report.md (the summary and the report): what the line has reached, CCH3's unity reduction (one box; two symmetries; one write rule with the ledger as temperature; four actions per tick), and what is unsolved;
- candidates/op-round-CH/: skim CH1 (the host) and the design your slot touches; read all three critiques (critic-CCH1.md, critic-CCH2.md, critic-CCH3.md), especially the CI slots each proposes. **A widening designer starts from its field, not from the family; it must still say what its operation can do that the strongest line (CH1's host with CH2–CH6) cannot, and the reverse, and how it bears on unity. CI6 must answer or repair every serious objection raised against its parents.**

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
| CI1-*.md | **new field:** information geometry and natural-gradient Bayesian learning (Amari 1998; Khan & Rue, the Bayesian learning rule, JMLR 2023; Ollivier 2018 on the Kalman filter as natural gradient) | **One write rule for every part.** Every learned block of the host written as one natural-parameter step of one rule, with the certainty ledger as its temperature; one Fisher–Rao metric in which credit, value and forgetting are measured, so credit equals value by construction (CCH1's failure in CH2); the Boyen–Koller projection as an m-projection. |
| CI2-*.md | **new field:** algebraic effects and the semantics of probabilistic programs (Plotkin & Pretnar handlers; Staton et al.; Ścibior et al.; interventions as effect handlers) | **One tick as one handler.** The operation as one program with four effects (predict/sample, condition, write, intervene); the act, every "off" form, the K4 shadow, replay and the decision-time rule as handlers of that one program, not as modules; what equational laws of the handlers guarantee (e.g. that "off" passes the no-effect test). |
| CI3-*.md | **new field:** evolutionary dynamics (replicator–mutator equation; Harper 2009 on replicator dynamics as Bayesian inference; Page & Nowak 2002; Eigen's quasispecies; Shalizi 2009 on Bayes under misspecification) | **Her state as a population.** The bank of causes, chain rows, habit and curiosity as one replicator–mutator dynamics (Bayes as replication, floors as mutation, birth and merge as speciation); forgetting as error-threshold phase transitions; what this one law represents and how it learns. |
| CI4-*.md | **new field:** sequential analysis and quickest change detection (Wald; Page's CUSUM; Lorden 1971; Shiryaev–Roberts; Adams & MacKay 2007) | **Forgetting with online guarantees.** Forgetting and birth as one sequential test, with floors set by a false-alarm budget rather than chosen; online (not hindsight) bounds on detection delay; one statistic that is both her surprise and her rate of forgetting. |
| CI5-*.md | **new field:** interoception and allostasis (Sterling 2012; Barrett & Simmons 2015; Stephan et al. 2016 on allostatic self-efficacy; Petzschner et al.; Seth) | **The need cost learned.** Every design so far takes her need cost as given; here it is learned as allostatic prediction of her own body (satiation kept, nothing named), so the act's objective comes from the same operation that builds her state; what stays innate. |
| CI6-*.md | CH1 + CH2 + CH3 + CH4 + CH5 + CH6 | **The line as one box.** CCH3's reduction applied with every round-CH repair: one box; persons as a port swap; time scales as clock subordination (CH4's tying); one write rule for every block with the ledger as temperature; the act, the two "off" forms that pass the no-effect test, one K4 shadow and replay as four actions on one tick; CCH1's joint forgetting bound across heads; CH6's identification for a hidden state; slow coordinates on world time where the world moves. Nothing new added. |

Every designer works independently; the critics reconcile them.

## Critique (three critics, each reviewing every design)


| Critic | Angle | Reviews |
|---|---|---|
| CCI1 | mathematics and internal consistency: shapes, well-definedness, claimed derivations and special cases re-derived, stability, what is learned versus set | CI1–CI6 |
| CCI2 | originality against prior work, read in the original (ML, neuroscience, physics, mathematics); what is genuinely new; expressivity against attention, SSMs, memories and each field's own standard operations | CI1–CI6 |
| CCI3 | the goal and principles: hand-coding (anything that names a situation counts), breadth of what could emerge, fit to brief.md's Principles (emotion from a rich learned state, reading the other through her own body, learning by living), seams | CI1–CI6 |

Each critic:
- gives the strongest form of each design first;
- pairs every objection with a repair;
- calls a design fatal only if no repair keeps its core;
- names ONE most original design and ONE boldest;
- says which designs can be joined or are special cases of each other;
- says, for each design, whether it is one operation in the operator's sense or a system of parts;
- names the strongest operation(s) and proposes slots for the next round, CJ (up to 6), a deepening round.

Nothing is averaged. No experiments are run in this round.
