# Core-operation round CE (fixed 2026-12-14T10:00:57Z; full pace; 6 designers, 3 critics; a deepening round)

**Why:** this round deepens the strongest line named after round CD (Report 80; critics CCD1–CCD3): a factorial ordered filter on a random clock, with a causal act. Full pace runs until Wednesday 2026-12-16 03:00 KST. Round CC widened; CD and CE deepen; CF widens again (at least half its designers on fields not used so far). No experiments are run.

**The goal (problem-core-operation.md, binding).** One general core operation, with the mathematical depth of attention, that builds and changes her internal state from experience. Nothing named in the mechanism; no validation.

**Binding:** read first:
- research/mechanism/problem-core-operation.md;
- brief.md at the repository root: Goal, Long-term goal, Principles;
- problem-internal-state-v2.md and constraints.md §1–3;
- candidates/op-round-CD/: the designs your slot builds on, and all three critiques (critic-CCD1.md mathematics, critic-CCD2.md originality, critic-CCD3.md principles); round CC (candidates/op-round-CC/) where a CD design points back to it; Report 80 in report.md. **Every serious objection the critics raised against your parent designs must be answered or repaired.**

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
| CE1-*.md | CD1 + CD3 | **The factorial ordered filter as one operation, with every repair.** CD1's additive items assigned under CD3's learned chain of order, so several causes can be held at once and what follows what is still state. CCD1's repairs to both (a "certainty only earned" statement that survives a moving floor and the gap term; clock information identified only up to what the data separate; a row update as Gamma total times Dirichlet shares). A **causal act**: her command enters the law of change as an input, never as evidence (CCD3). Re-centre the claims on what CCD2 says survives. |
| CE2-*.md | CD6 (+ CE1 as host) | **The random clock as the time layer of the family.** A random speed per stretch (a Cox-type clock) so the shared latent does not vanish over long gaps (CCD1); an innate off-time intensity on every clock axis, left at the places of `own.time`, `ache.ages`, `mourn.drains`; a Lyapunov contract the host filter must satisfy; a mask so the shared activity cannot carry what your evidence settings keep out (K4). Restate exactly what minute data can and cannot teach (CD6 Prop. 4) under the repair. |
| CE3-*.md | CD2 under CD3 | **Laws of change as item content, under order.** Each item a posterior over its own law of change (CD2), the items ordered by CD3's chain, all clocks integer (Gamma-Poisson) so positivity holds (CCD1). Separation claims restated as reweighting laws by evidence; citations CCD2 asked for (variable-structure IMM, multiple-model RLS). A self-read driven by his trajectory; an act that chooses its law by expected relief, causally. |
| CE4-*.md | CD4 | **Estimated transport repaired, as the latent of an item.** Earned precision in the lived posterior (CCD1); CD2's Prop. G form of forgetting; the no-go P1 and its return property restated modulo the time-driven rotation; a self-read that runs her own transport on his movements without writing it (CCD3); EFLA and Gated DeltaNet-2 cited and the difference stated. |
| CE5-*.md | CD5 + CD1 | **A population of causes as labelled multi-Bernoulli components** (so "one cause in one of two places" is representable), joined with CD1's items as the other half of a Poisson multi-Bernoulli filter. Births from untracked mass; a causal act (her own expression is not evidence); a Lyapunov function on the state actually run (CCD1); Kuntz, Lim & Johansen 2023 cited. |
| CE6-*.md | across the family | **Derivation only: the causal act.** Define the act for the whole family (CE1–CE5 as special cases) as an intervention on the law of change, not a conditioning; prove or argue its boundedness and its stability when composed with the filter; state exactly how and when it differs from the evidential act and from active-inference expected free energy; say what is learned and what is structural. No new state. |

Every designer works independently; the critics reconcile them.

## Critique (three critics, each reviewing every design)


| Critic | Angle | Reviews |
|---|---|---|
| CCE1 | mathematics and internal consistency: shapes, well-definedness, claimed derivations and special cases re-derived, stability, what is learned versus set | CE1–CE6 |
| CCE2 | originality against prior work, read in the original (ML, neuroscience, physics, mathematics); what is genuinely new; expressivity against attention, SSMs, memories and each field's own standard operations | CE1–CE6 |
| CCE3 | the goal and principles: hand-coding (anything that names a situation counts), breadth of what could emerge, fit to brief.md's Principles (emotion from a rich learned state, reading the other through her own body, learning by living), seams | CE1–CE6 |

Each critic:
- gives the strongest form of each design first;
- pairs every objection with a repair;
- calls a design fatal only if no repair keeps its core;
- names ONE most original design and ONE boldest;
- says which designs can be joined or are special cases of each other;
- names the strongest operation(s) and proposes slots for the next round, CF (up to 6). **CF is a widening round:** at least half its slots must start from fields or viewpoints not yet used (used so far: attention, dynamical systems, Bayesian evidence and clocks, optimal transport, operator theory, path algebra, nonequilibrium physics); the rest may deepen the strongest line.

Nothing is averaged. No experiments are run in this round.
