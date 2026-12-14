# Core-operation round CD (fixed 2026-12-14T09:23:21Z; full pace; 6 designers, 3 critics; a deepening round)

**Why:** this round deepens the strongest lines named after round CC (Report 79; critics CCC1–CCC3). Full pace runs until Wednesday 2026-12-16 03:00 KST. Round CC widened; CD and CE deepen; CF widens again. No experiments are run.

**The goal (problem-core-operation.md, binding).** One general core operation, with the mathematical depth of attention, that builds and changes her internal state from experience. Nothing named in the mechanism; no validation.

**Binding:** read first:
- research/mechanism/problem-core-operation.md;
- brief.md at the repository root: Goal, Long-term goal, Principles;
- problem-internal-state-v2.md and constraints.md §1–3;
- candidates/op-round-CC/: the designs your slot builds on, and all three critiques (critic-CCC1.md mathematics, critic-CCC2.md originality, critic-CCC3.md principles). **Every serious objection the critics raised against your parent designs must be answered or repaired.**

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
| CD1-*.md | CC1 + CC2 | **The factorial evidential filter as one operation, with every repair.** CCC1's: volatility learned from within-session information (a smoothed two-slice update); the interaction term inside the transition corrected so the stationary law holds; certainty only earned (no precision raised during predict); an exact multi-item write (variational, so descent carries over). CCC3's: a self-read (his face presented as a query on her own coordinates, never written), a learned read-out instead of a hand-picked list, a per-block evidence setting where your K4 question acts, a need scored beyond the next tick. CCC2's: re-centre the claims on what survives (mixture, existence, composition); derive what a mixture of filters represents that one exact Kalman layer cannot; a parallel-scan form; cross-precision among items selected together; the two-clock survival stated against the gamma-frailty literature. |
| CD2-*.md | CC1 × CC4 | **Operator-valued items:** each item carries a posterior over its own transition operator, so her memory is a content-addressed mixture of Koopman operators (a switching operator filter). A horizon act through powers and resolvents of the selected operators; calibration in place of CC4's living loss (no objective that optimises outcomes through the world); CC4's repairs (a VAMP-type objective that cannot be gamed by overlapping windows or a shrinking lift; a forgetting spectrum that is her data's under input modulation; a centred G); spectral forgetting as each item's gate. |
| CD3-*.md | CC1 + CC6 | **Order between causes:** a learned non-reciprocal chain between items as the filter's transitions, so what tends to follow what is part of the state. Fit it from the transitions experience made her take; derive its relation to CC6's coarse chain, to CC4's coarse operator on item indicators, and to the reversibility theorem (Lee & Seo 2022); time scales from learned barriers or hazards, not set. |
| CD4-*.md | CC5 × CC4 | **Estimated transport:** a lived connection with evidence. A posterior over place- and direction-keyed corrections to the law of change, written by recursive least squares / Kalman and forgotten by its canonical spectrum; CCC1's composition repairs (dissipation placed so retracing behaves as claimed, or the property stated to first order; a contraction that holds on every block); its holonomy and precisions; position against linear CDEs, SLiCE and recurrent fast-weight programmers. |
| CD5-*.md | CC6 + CC3 | **The driven landscape repaired, as a transport filter.** CC3's unnormalised mass and derived births; memory that survives full reweighting (CCC1: at κ = 1 the state forgets earlier inputs); no hidden fine/coarse time constant; a deficit-gated body term with zero effect at satiation and no bias of belief toward it; separate self and other latents (his face not assumed to equal hers); an act; the wish problem closed; product landscapes for factorial composition; a Lyapunov function for the joint particle–landscape state. |
| CD6-*.md | CC1 / CC4 / CC6 | **A random clock for gaps:** absence handled by a subordinator (a random time change) whose law is a posterior fitted from gap evidence, so power laws and the behaviour over hours to days follow from inference, not from a family chosen in advance. Unify CC1's two-clock survival, CC4's gap clock and CC6's barrier-crossing rates as cases; say exactly what can be learned from minute-scale data and what must rest on an innate prior, which stays at the place of `own.time`, `ache.ages` and `mourn.drains`. |

Every designer works independently; the critics reconcile them.

## Critique (three critics, each reviewing every design)


| Critic | Angle | Reviews |
|---|---|---|
| CCD1 | mathematics and internal consistency: shapes, well-definedness, claimed derivations and special cases re-derived, stability, what is learned versus set | CD1–CD6 |
| CCD2 | originality against prior work, read in the original (ML, neuroscience, physics, mathematics); what is genuinely new; expressivity against attention, SSMs, memories and each field's own standard operations | CD1–CD6 |
| CCD3 | the goal and principles: hand-coding (anything that names a situation counts), breadth of what could emerge, fit to brief.md's Principles (emotion from a rich learned state, reading the other through her own body, learning by living), seams | CD1–CD6 |

Each critic:
- gives the strongest form of each design first;
- pairs every objection with a repair;
- calls a design fatal only if no repair keeps its core;
- names ONE most original design and ONE boldest;
- says which designs can be joined or are special cases of each other;
- names the strongest operation(s) and proposes slots for the next round (up to 6), deepening the strongest line(s).

Nothing is averaged. No experiments are run in this round.
