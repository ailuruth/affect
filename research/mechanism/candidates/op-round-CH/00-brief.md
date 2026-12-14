# Core-operation round CH (fixed 2026-12-14T11:36:37Z; full pace; 6 designers, 3 critics; a deepening round)

**Why:** this round deepens the joined host named after round CG (Report 83; critics CCG1–CCG3): CG1's laws in CG6's three-level diagram, CG5's tied section as its Gaussian layer, CG3's ledger and replay, CG4's instrument, CG2's act. Full pace runs until Wednesday 2026-12-16 03:00 KST. Round CG and CH deepen; CI widens again. No experiments are run.

**The goal (problem-core-operation.md, binding).** One general core operation, with the mathematical depth of attention, that builds and changes her internal state from experience. Nothing named in the mechanism; no validation.

**Binding:** read first:
- research/mechanism/problem-core-operation.md;
- brief.md at the repository root: Goal, Long-term goal, Principles;
- problem-internal-state-v2.md and constraints.md §1–3;
- candidates/op-round-CG/: the designs your slot builds on, and all three critiques (critic-CCG1.md mathematics, critic-CCG2.md originality, critic-CCG3.md principles); round CF (candidates/op-round-CF/) where a CG design points back to it; the summary, Report 83 and the open-questions list in report.md. **Every serious objection the critics raised against your parent designs must be answered or repaired.**

## Rules for a design



- **One operation, defined once,** with its equations: the objects it acts on (shapes, spaces), the forward map, how it is composed or iterated over time, and how its parameters and its state change with experience.
- **Nothing named in the mechanism.** No term, state, slot, gate, prior or loss may refer to a specific situation or behaviour (a partner who stops, leaves, protests, repairs, returns; a vigil; a spell). Behaviours appear only as things the operation could come to do after learning from data; you may illustrate one as a possible consequence, clearly marked as an illustration, never as a part.
- **No hand-set tables.** Every constant is listed with whether it is a learned parameter, a hyperparameter of learning, or a structural choice, and each structural choice is argued.
- **Depth over coverage.** Give the reasoning: what the operation can represent (expressivity, what functions or state dynamics it spans), what inductive bias it carries and why that bias fits an internal state, how it learns (objective, credit assignment over time, stability), its cost, and its failure modes.
- **Against existing operations, in the original:** say exactly how it differs from, and what it can do that cannot be done by, attention (softmax and linear), state-space models (S4, Mamba), fast-weight and delta-rule memories, memory networks / NTM, Hopfield networks, predictive-coding and active-inference updates, and any closer prior work you find. Derivations and arguments are welcome; rigorous proofs are not required.
- **No validation.** No simulations, scripted partners, gates or benchmarks. Do not run experiments. Short symbolic or numerical sanity checks of an equation (e.g. that a map is well-defined, a shape matches) are allowed if you need them, inside your own /tmp/claude-0/<id>/ folder.
- **Operator switches** (`hostile.binds`, `bond.any`, `detach`, `letgo.operator`, L27, `protest.valued`, `own.time`, `ache.ages`, `mourn.drains`, …) are never decided. Say only, from a neutral reading, where the operation leaves room for them.

## Designs

| File | Parents | Slot |
|---|---|---|
| CH1-*.md | CG1 + CG6 + CG5 | **The joined host written once.** CG1's two-input laws as the box in CG6's three-level diagram, CG5's tied section as its Gaussian layer, CG5's guarded merge everywhere; CG6's gain matrix with level 2's update included (CCG1); the copied wire's gate split by block (CCG3); every operator switch's place stated under each of the three readings of strict K4 (CCG3). Every serious CCG1–CCG3 objection to CG1, CG5 and CG6 answered. |
| CH2-*.md | CG3 + CG2 + CG1 | **One certainty ledger.** Stored missing information (CG3's Cert, Louis) on the laws; a prediction-error certificate; window-sum clipping; one formula for both what she is credited with believing and what curiosity values; proved never to exceed the observed information, including when the hidden state is poorly seen (CCG1's ×30 counterexample); memoized variational inference cited. |
| CH3-*.md | CG1 + CG4 + CG5 + CG6 | **Stability where it is true.** Boundedness for the filter actually run; forgetting per head in a layered weighted metric with per-head floors; error from discarded beam mass counted; forgetting tied to what she can observe, not to floors (so the rates mean something); learning drift included; Boyen–Koller and network-contraction templates cited and the claims narrowed to what is new. |
| CH4-*.md | CG4 | **The instrument at every lag, and slow state learnable.** Regressors computed when the act is chosen, for every lag of a held act (CCG1's counterexample); what strict K4 still costs under each reading (CCG3); CG4's scale blocks with parts shared across scales so day-scale prediction is learned by living, and exactly what must stay innate below the data's horizon (at `own.time`, `ache.ages`, `mourn.drains`). |
| CH5-*.md | CG2 + CG3 | **Habit, act and replay.** CG2's dual act on the host with two open exponents on the habit write (need and curiosity; CCG3); curiosity that is spent under the line's own forgetting (CCG1); the newborn derived on her real, asymmetric command range; information valued from the instrument; CG3's replay kept from re-crediting her habit to hindsight (CCG1); probing cited to decision-theoretic design and Klenske & Hennig 2016. |
| CH6-*.md | CG6 + CG1 + CG5 | **The other's node and the "off" estimand.** Three estimands for `seek.forecast`'s "off" form (marginal randomised interventional, given the situation, separable/edge), each with its no-effect property under her mixture beliefs (Miles 2203.00245; Stensrud et al. 2022), all left open; how his responses' effect on her body is identified when her act's noise cannot serve; the options for reading his words (frozen encoder trained without affect labels; fork of the approved call) with what each loses, under K9/Q36 and each reading of K4. |

Every designer works independently; the critics reconcile them.

## Critique (three critics, each reviewing every design)


| Critic | Angle | Reviews |
|---|---|---|
| CCH1 | mathematics and internal consistency: shapes, well-definedness, claimed derivations and special cases re-derived, stability, what is learned versus set | CH1–CH6 |
| CCH2 | originality against prior work, read in the original (ML, neuroscience, physics, mathematics); what is genuinely new; expressivity against attention, SSMs, memories and each field's own standard operations | CH1–CH6 |
| CCH3 | the goal and principles: hand-coding (anything that names a situation counts), breadth of what could emerge, fit to brief.md's Principles (emotion from a rich learned state, reading the other through her own body, learning by living), seams | CH1–CH6 |

Each critic:
- gives the strongest form of each design first;
- pairs every objection with a repair;
- calls a design fatal only if no repair keeps its core;
- names ONE most original design and ONE boldest;
- says which designs can be joined or are special cases of each other;
- names the strongest operation(s) and proposes slots for the next round, CI (up to 6). **CI is a widening round:** at least half its slots must start from fields or viewpoints not yet used (used so far: attention; dynamical systems and state-space models; Bayesian evidence and clocks; optimal transport; operator theory; path algebra; nonequilibrium physics; multi-target tracking; causal decision theory and mediation; predictive state representations; hippocampal maps and replay; categorical cybernetics; cellular sheaves; intrinsic motivation and dual control); the rest may deepen the strongest line.

Nothing is averaged. No experiments are run in this round.
