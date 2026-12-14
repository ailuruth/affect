# Core-operation round CC (fixed 2026-12-14T08:47:33Z; full pace under the operator's speed-up of 2026-12-14; 6 designers, 3 critics; a widening round)

**Why:** the operator raised the search to full pace until Wednesday 2026-12-16 03:00 KST: up to 6 designers and 3 critics per round, each critic reviewing every design, rounds back to back. Every third round gives at least half the designers new starting points, so the search widens as well as deepens. Round CC is the third round under the direction of 2026-12-13, so it widens: **2 slots deepen the strongest line, 4 start from fields not used so far.** No experiments are run.

**The goal (problem-core-operation.md, binding).** One general core operation, with the mathematical depth of attention, that builds and changes her internal state from experience. Nothing named in the mechanism; no validation.

**Binding:** read first:
- research/mechanism/problem-core-operation.md;
- brief.md at the repository root: Goal, Long-term goal, Principles;
- problem-internal-state-v2.md and constraints.md §1–3.
- **Deepening slots (CC1, CC2) also read:** candidates/op-round-CA/ and candidates/op-round-CB/ (designs and critics), especially critic-CCB1.md §4 and §6.
- **New-start slots (CC3–CC6):** you may skim round CA/CB's critics to know what has been tried, but start from your own field; do not build on the evidential flow. A design that ends up close to it must say so and say what its field adds.

## Rules for a design


- **One operation, defined once,** with its equations: the objects it acts on (shapes, spaces), the forward map, how it is composed or iterated over time, and how its parameters and its state change with experience.
- **Nothing named in the mechanism.** No term, state, slot, gate, prior or loss may refer to a specific situation or behaviour (a partner who stops, leaves, protests, repairs, returns; a vigil; a spell). Behaviours appear only as things the operation could come to do after learning from data; you may illustrate one as a possible consequence, clearly marked as an illustration, never as a part.
- **No hand-set tables.** Every constant is listed with whether it is a learned parameter, a hyperparameter of learning, or a structural choice, and each structural choice is argued.
- **Depth over coverage.** Give the reasoning: what the operation can represent (expressivity, what functions or state dynamics it spans), what inductive bias it carries and why that bias fits an internal state, how it learns (objective, credit assignment over time, stability), its cost, and its failure modes.
- **Against existing operations, in the original:** say exactly how it differs from, and what it can do that cannot be done by, attention (softmax and linear), state-space models (S4, Mamba), fast-weight and delta-rule memories, memory networks / NTM, Hopfield networks, predictive-coding and active-inference updates, and any closer prior work you find. Derivations and arguments are welcome; rigorous proofs are not required.
- **No validation.** No simulations, scripted partners, gates or benchmarks. Do not run experiments. Short symbolic or numerical sanity checks of an equation (e.g. that a map is well-defined, a shape matches) are allowed if you need them, inside your own /tmp/claude-0/<id>/ folder.
- **Operator switches** (`hostile.binds`, `bond.any`, `detach`, `letgo.operator`, L27, `protest.valued`, `own.time`, `ache.ages`, `mourn.drains`, …) are never decided. Say only, from a neutral reading, where the operation leaves room for them.

## Designs

| File | Kind | Slot |
|---|---|---|
| CC1-*.md | deepen | **One variational filter** (CCB1 §6, slot CC1): the join of CB1 and CB2 written as a single predict/update operation. State: items in natural parameters, with an evidence precision on the latent block. Predict: exact hazard posteriors on both clocks (world and opportunity time), Fisher-weighted volatility, an OU drift family with a learned reversion, the learned departures. Update: one mirror-descent step that is CB1's count step and mean flow together; interaction and circulation on the latent block, unsplit. **Must derive:** per-tick descent plus a bounded prediction increase, and convergence under held input; recursive least squares / Kalman (the Mesa layer) as the default latent step, with Longhorn, DeltaNet, GLA and S4 as stated approximations; power-law survival kept under uninformative tests; what the state does across gaps of hours to days for each clock regime. Leave the priors on the first long absence at the switches' place. |
| CC2-*.md | deepen | **Composition and the act inside the factorial posterior** (CCB1 §6, slot CC2): the additive model with a shared noise gauge and its count algebra from expected sufficient statistics; a structured posterior (top-k tuples or pairwise) for the outer loss so explaining away is not penalised; layers storing interaction residuals; the act presentation and the need dichotomy carried to joint assignments; the need precision as a learned monotone g with g(0) = 0; the untempered conditional loss plus the living score, with cross-interaction scoring and carried state. **Must derive:** what independent heads cannot do and additive factors can (out-of-hull content, explaining away, a coherent density), and what one layer cannot do and two can. |
| CC3-*.md | new start | **Optimal transport and gradient flows on measures.** Her state as a measure (or field of mass) over a learned space, moved by experience as a Wasserstein / JKO-type gradient flow or an unbalanced transport (mass created and destroyed). What one transport operation, defined once, can build and change. |
| CC4-*.md | new start | **Operator theory.** Her state as a learned linear operator on observables of experience (Koopman / transfer operators, conditional mean embeddings in an RKHS), changed by experience through composition and update of operators; spectral structure as what persists. |
| CC5-*.md | new start | **Algebra of sequences and paths.** Her state as an element of a learned group, monoid or algebra on which each experience acts by composition (path signatures and rough paths, tensor algebras, Lie-group or groupoid actions, sheaves over contexts); order, interaction and history carried by the algebra itself. |
| CC6-*.md | new start | **Nonequilibrium statistical physics.** Her state as a driven stochastic system whose stationary structure is learned: entropy production, fluctuation–response, metastability and transitions between basins, as the content of one operation that experience drives and reshapes. |

Every designer works independently; the critics reconcile them.

## Critique (three critics, each reviewing every design)

| Critic | Angle | Reviews |
|---|---|---|
| CCC1 | mathematics and internal consistency: shapes, well-definedness, claimed derivations and special cases re-derived, stability, what is learned versus set | CC1–CC6 |
| CCC2 | originality against prior work, read in the original (ML, neuroscience, physics, mathematics); what is genuinely new; expressivity against attention, SSMs, memories and each field's own standard operations | CC1–CC6 |
| CCC3 | the goal and principles: hand-coding (anything that names a situation counts), breadth of what could emerge, fit to brief.md's Principles (emotion from a rich learned state, reading the other through her own body, learning by living), seams | CC1–CC6 |

Each critic:
- gives the strongest form of each design first;
- pairs every objection with a repair;
- calls a design fatal only if no repair keeps its core;
- names ONE most original design and ONE boldest;
- says which designs can be joined or are special cases of each other;
- names the strongest operation(s) and proposes slots for the next round (up to 6), deepening the strongest line(s).

Nothing is averaged. No experiments are run in this round.
