# Core-operation round DA (fixed 2026-12-14T21:38:58Z; full pace; 6 designers, 3 critics; a widening round)

**Why:** this round widens the search (Report 102; critics CCZ1–CCZ3). Four of six designers start from a field not used so far; two deepen.

**Where the line stands.** The strongest line is a keyed join, at 2 write rules and 2 kinds of state:
- CY2's site rule (RK) on memories;
- CZ2's rule that need may be a key or a query, never a weight or a filter;
- CZ3's single timing family;
- CZ4's flow-sensitive check;
- CZ6's storage and retrieval strengths.

**The gaps where this round starts:**
- Need's reach through every derived quantity, carried and kept up to date.
- What a need is worth as part of her state.
- Attention as a priced channel that need may shape without shaping what lasts.
- Reading his face and body through a generative model of her own.
- On which body, and against which world, keys are measured.
- Claude's reinterpretation that can last.

**Every designer, whatever the field, must say:**
- what its operation can do that the join cannot, and the reverse;
- whether it enters the join without adding a rule or a kind of state, or replaces part of it.

Full pace runs until Wednesday 2026-12-16 03:00 KST. No experiments are run; comparisons are on paper.

**Fields used so far** (a widening designer must not simply restate them): attention; dynamical systems and state-space models; Bayesian evidence and clocks; optimal transport; operator theory; path algebra; nonequilibrium physics; multi-target tracking; causal decision theory and mediation; predictive state representations; hippocampal maps and replay; categorical cybernetics; cellular sheaves; intrinsic motivation and dual control; filter stability theory; system identification and optimal design; information geometry; effect handlers; evolutionary dynamics; sequential change detection; allostasis; information-flow typing; generalized and robust Bayes; dynamic-network identification; vector-symbolic architectures; rate–distortion theory; developmental robotics and sensorimotor contingency; coordination dynamics and learning in games; Stein's method; affective science (dimensional, appraisal, constructed, interoceptive accounts); in-context learning in language models; multiscale averaging and metastability; computational pragmatics and signalling games; identifiable nonlinear ICA and causal representation learning; extreme value theory and conformal calibration; conversation analysis and turn-taking; dyadic data analysis and the social relations model; rough paths and signatures; three-factor plasticity and neuromodulation; port-Hamiltonian systems and dissipativity; probability kinematics and Jeffrey conditioning; sensorimotor reafference and speech self-monitoring; epistemic game theory and global games; memory reconsolidation and continuous attractors; quantum-probability judgement; inverse planning and Bayesian theory of mind; missing-data theory; differential-privacy accounting; switched systems and the joint spectral radius; max-plus (tropical) systems; immunology.

**The goal (problem-core-operation.md, binding).** One general core operation, with the mathematical depth of attention, that builds and changes her internal state from experience. Nothing named in the mechanism; no validation.

**Binding:** read first:
- research/mechanism/problem-core-operation.md;
- brief.md at the repository root: Goal, Long-term goal, Principles;
- problem-internal-state-v2.md and constraints.md §1–3 (IS-9: every effect of a need is exactly zero when the present deficit is zero; K13 on named emotion variables);
- the summary, Report 102 and the open-questions list in report.md;
- candidates/op-round-CZ/: skim CZ1 and CZ2, and the design your slot touches. Read all three critiques (critic-CCZ1.md, critic-CCZ2.md, critic-CCZ3.md), especially the DA slots each proposes.

**A widening designer starts from its field, not from the family. DA1 and DA6 must answer or repair every serious objection raised against their parents.**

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
| DA1-*.md | deepening: CZ1 + CZ2–CZ6 | **The join written once with keys, repaired.**<br>- RK on memories only, not on belief copies, so the marks it lists stay meaningful.<br>- CZ2's keys measured on the lived state and the actual world.<br>- CZ3's timing, with visibility by minimum, in place of CZ1's.<br>- CZ4's check.<br>- Claude's reinterpretation reaching lasting memory even as labels pile up on the wire, with no new call or text.<br>- No diagnostic that degrades the belief she acts on.<br>- The final count. Nothing new added. |
| DA2-*.md | **new: provenance semirings and incremental view maintenance** (Green–Karvounarakis–Tannen; why- and how-provenance; differential dataflow) | **Need's reach as provenance.** Carry and maintain, through every derived quantity, which needs a value depends on. Satiation becomes a provenance query that can be updated incrementally. Compare with CZ4's taint check. |
| DA3-*.md | **new: state-dependent behavioural ecology** (dynamic state-variable models, Houston–McNamara; reserves, risk-sensitivity, state-dependent value) | **What a need is worth as part of state.** Value of internal reserves learned by dynamic programming over her own state; how that value shapes her act within IS-9. Name no situation. |
| DA4-*.md | **new: rational inattention** (Sims; information-cost channels; Matějka–McKay) | **Attention as a priced channel.** What she attends to, chosen at an information cost. Need may shape attention in the present without shaping what lasts. How attention composes with RK and keys. |
| DA5-*.md | **new: inverse graphics and analysis-by-synthesis** (generative scene models, amortised and iterative inversion, Yuille–Kersten) | **Reading him through a generative model of her own.** A shared observation space in which his face and body are explained by her own generator, learned by living. Say what may be amortised. Credit CU1's and CV2's self/world splits. |
| DA6-*.md | deepening: CZ2, CZ6 | **To key or to thin inside labels: one keyed memory family.**<br>- CZ2's keys with CZ6's storage and retrieval strengths.<br>- No lock-in from drop rules as blocks age.<br>- Spacing effects stated honestly for drifting Bayesian memories (credit Körding).<br>- The prior pull stays open. |

Every designer works independently; the critics reconcile them.

## Critique (three critics, each reviewing every design)


| Critic | Angle | Reviews |
|---|---|---|
| CCDA1 | mathematics and internal consistency: shapes, well-definedness, claimed derivations and special cases re-derived, stability, what is learned versus set | DA1–DA6 |
| CCDA2 | originality against prior work, read in the original (ML, neuroscience, physics, mathematics); what is genuinely new; expressivity against attention, SSMs, memories and each field's own standard operations | DA1–DA6 |
| CCDA3 | the goal and principles: hand-coding (anything that names a situation counts), breadth of what could emerge, fit to brief.md's Principles (emotion from a rich learned state, reading the other through her own body, learning by living), seams | DA1–DA6 |

Each critic:
- gives the strongest form of each design first;
- pairs every objection with a repair;
- calls a design fatal only if no repair keeps its core;
- names ONE most original design and ONE boldest;
- says which designs can be joined or are special cases of each other;
- says, for each design, whether the join stays one operation with it (count of write rules and kinds of state);
- names the strongest operation(s) and proposes slots for the next round, DB (up to 6), a deepening round.

Nothing is averaged. No experiments are run in this round.
