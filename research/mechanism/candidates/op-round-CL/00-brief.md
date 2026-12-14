# Core-operation round CL (fixed 2026-12-14T13:51:25Z; full pace; 6 designers, 3 critics; a widening round)

**Why:** this round widens the search (Report 87; critics CCK1–CCK3). Five of six designers start from a field not used so far; one deepens. **The main thread stays unity:** the strongest line is the join (CK1's projected tick as host, CK2's priced commit, CK3's misfit block, CK4's need projection and information load, CK5's content-addressed read and persons as a set, CK6 as the proof layer), which holds at **2 write rules and 2 kinds of state** (the tick and the commit; one point of a carried family and the store). Every designer, whatever the field, must say what its operation can do that the join cannot, and the reverse, and whether it would enter the join without adding a rule or a kind of state (or replace part of it). Full pace runs until Wednesday 2026-12-16 03:00 KST. No experiments are run; comparisons are on paper.

**Fields used so far** (a widening designer must not simply restate them): attention; dynamical systems and state-space models; Bayesian evidence and clocks; optimal transport; operator theory; path algebra; nonequilibrium physics; multi-target tracking; causal decision theory and mediation; predictive state representations; hippocampal maps and replay; categorical cybernetics; cellular sheaves; intrinsic motivation and dual control; filter stability theory; system identification and optimal design; information geometry; effect handlers; evolutionary dynamics; sequential change detection; allostasis; information-flow typing; generalized and robust Bayes; dynamic-network identification.

**The goal (problem-core-operation.md, binding).** One general core operation, with the mathematical depth of attention, that builds and changes her internal state from experience. Nothing named in the mechanism; no validation.

**Binding:** read first:
- research/mechanism/problem-core-operation.md;
- brief.md at the repository root: Goal, Long-term goal, Principles;
- problem-internal-state-v2.md and constraints.md §1–3 (IS-9: every effect of a need is exactly zero when the present deficit is zero);
- the summary, Report 87 and the open-questions list in report.md;
- candidates/op-round-CK/: skim CK1 (the host) and the design your slot touches; read all three critiques (critic-CCK1.md, critic-CCK2.md, critic-CCK3.md), especially the CL slots each proposes. **A widening designer starts from its field, not from the family. CL6 must answer or repair every serious objection raised against its parents.**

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
| CL1-*.md | **new field:** vector-symbolic architectures and tensor-product representations (Smolensky 1990; Plate's holographic reduced representations; Kanerva's hyperdimensional computing; Frady, Kleyko & Sommer on resonator networks) | **Reads that compose.** Binding and unbinding as the operation's read and write: reads that compose within a tick (one read's result keys the next), with learned query, key and value maps; what structured content (roles, relations, sequences) it can hold that the join's read cannot; whether it enters the join as a handler of the one tick with no new rule. |
| CL2-*.md | **new field:** rate–distortion theory and source coding with side information (Shannon; Wyner–Ziv; Tishby's information bottleneck; Sims on rational inattention; efficient coding) | **The state as one code.** Her state's budget, the store, eviction and recall as one code priced in nats, with the distortion set by her own decisions and the side information by what she already holds; need-conditioned salience as the code's allocation (satiation kept); what this says about how much she can hold and what she drops. |
| CL3-*.md | **new field:** developmental robotics and sensorimotor contingency theory (O'Regan & Noë 2001; Watson's contingency analysis; Gergely & Watson's social biofeedback; Meltzoff on imitation; Asada et al. on cognitive developmental robotics) | **Perception and the self–other line learned by living.** How the features she perceives and the line between what she causes and what others cause are learned from the contingencies of her own acts rather than given; what this does to the join's typing (world and self sides, release, instruments); nothing named. |
| CL4-*.md | **new field:** coordination dynamics and learning in games (Kelso's coordination dynamics; Haken–Kelso–Bunz; fictitious play and calibrated learning, Foster & Vohra; Fudenberg & Levine) | **The dyad as one coupled system.** Another who adapts to her acts while she adapts to him: one coupled dynamics for both; what this does to the commit's validity, to what her acts can identify (CK5's count), and to the stability of her state; what new joint states (phase relations, mutual adaptation) it can represent. |
| CL5-*.md | **new field:** Stein's method and kernel Stein discrepancies (Stein 1972; Gorham & Mackey 2015; Liu, Lee & Jordan 2016; Chwialkowski et al. 2016; Matsubara et al. on robust generalized Bayes with Stein discrepancies) | **Misfit beyond the Gaussian family.** Her model's misfit, the test's rates and the temperatures measured by a Stein discrepancy against her own model's score, valid for heavy tails and skew; whether it replaces or reads CK3's spectrum; what she can learn about her own model's errors without a normalising constant. |
| CL6-*.md | CK1 + CK2 + CK3 + CK4 + CK5 + CK6 | **The join written once with round CK's settlements.** One test rate (the one-step reading of the misfit block), one information load (CCK1's prior-range limit; weighted uniformly over lived classes), one need criterion (CK4's, with a level term, kept off the parameter rows), one place where content leaves the store (an edit of the commit, priced in nats, with one erase-or-overlay lever over every place superseded content is kept), one release statement (CK1's); the misfit block's temperature read at a finite statistic; the recall bound in high-probability form; the run's error recursion made uniform; the final count. Nothing new added. |

Every designer works independently; the critics reconcile them.

## Critique (three critics, each reviewing every design)


| Critic | Angle | Reviews |
|---|---|---|
| CCL1 | mathematics and internal consistency: shapes, well-definedness, claimed derivations and special cases re-derived, stability, what is learned versus set | CL1–CL6 |
| CCL2 | originality against prior work, read in the original (ML, neuroscience, physics, mathematics); what is genuinely new; expressivity against attention, SSMs, memories and each field's own standard operations | CL1–CL6 |
| CCL3 | the goal and principles: hand-coding (anything that names a situation counts), breadth of what could emerge, fit to brief.md's Principles (emotion from a rich learned state, reading the other through her own body, learning by living), seams | CL1–CL6 |

Each critic:
- gives the strongest form of each design first;
- pairs every objection with a repair;
- calls a design fatal only if no repair keeps its core;
- names ONE most original design and ONE boldest;
- says which designs can be joined or are special cases of each other;
- says, for each design, whether the join stays one operation with it (count of write rules and kinds of state);
- names the strongest operation(s) and proposes slots for the next round, CM (up to 6), a deepening round.

Nothing is averaged. No experiments are run in this round.
