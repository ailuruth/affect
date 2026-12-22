# Short-operation round FA (fixed 2026-12-22T06:59:51Z; widening; 6 designers, 3 critics; under the operator decision of 2026-12-21)

**Why:** this round follows round EZ (Report 151; critics CCEZ1 mathematics, CCEZ2 trainability on the home card, CCEZ3 goal and principles). None of EZ1–EZ6 was out; all three critics name EZ2 most promising. FA is the third round since EX, so at least half its designers start from new fields. The three new fields are chosen for gaps the last round proved: exclusive conditions that also end by themselves (EZ2 can have neither), a state that keeps the *order* of events across an absence (no short line has it), and a state close to what she shows (faces, heads, voices). Every design keeps the 2026-12-21 rules: at most three equations, learned and not derived, trained end to end on real interaction data, implementable directly.

**Read first:** the operator decision (problem-core-operation.md, last section); brief.md (at the repository root); Report 151 in report.md (including the context notes in the open list); all three EZ critiques (op-round-EZ/critic-CCEZ1..3.md); the EZ file(s) you deepen, in full; EZ1 (code base v10.11 + harness v25).

**What round EZ found (details in the critiques; every objection there against your parent is yours to answer):**
- **EZ1, EZ6 (host):** the chunk-head rule holds only through one public entry point; EZ6's trainer and EZ2's `train_step` bypass it, so drains are dead again; the planner's signature fits neither owner; EZ6's map points to EY1's old loop; `harness/events.py` names two files; CCEZ2 §9 is the one 27-row list for v10.12. Cutting an absence preserves seconds, not the state (CCEZ1).
- **EZ2:** five listing faults (constructor, `s.body`, short live chunks, single-precision plan, single-precision certificate); nothing in the objective pushes the rates to balance, and "one condition" is the likely first result; the lattice label is overstated; CCEZ1 §4's wider safe floor (0.640) needs a second reader.
- **EZ3:** its layout [her up, her down, his up, his down] does not match EZ2's kernel, silently; the his-only drain row must say it can refill; equal strength both ways is built in and unlabelled; `pair` is a required cell and may not replace main by a loss alone.
- **EZ4:** PH-u is born with a 100-second leak and no source, so it cannot test its question; one norm over the whole batch; stripes counted as peaks; floor sentences must name the stance ("under 'only fades' both placements are the same fade").
- **EZ5:** its 580-token rn·𝒮 is the text of record; `join.hold` fails a perfect two-condition switch (ceiling 1 − 1/(2K)); V-T cannot tell a need for presence from a clock; κ_t does carry the gap flag and log δt; "meeting a need ends its tilt, not what is held" must be printed in every join.
- **EZ6:** gate rows 9–12 must "report and wait for the operator", never drop an arm or a level.
- **Across designs (CCEZ3 §9.1):** a loss may replace a form only where no operator row changes meaning; otherwise both forms stay available.
- **The Seamless features are extracted** (operator, 2026-12-21). No designer opens them.
- **Carried:** as in round EW's brief (op-round-EW/00-brief.md, its "Carried" item, in full).

## Rules for a design (every candidate, every round from now on)

1. **At most three equations** for the whole operation, each one display line. Standard primitives may be used by name (matrix product, softmax, sigmoid, tanh, LayerNorm, a stated MLP with its widths, a stated convolution, a linear recurrence); any other function must be one of the three equations. Write the three equations first, at the top, before any explanation. Count them honestly: no hidden sub-equations.
2. **Differentiable and parametrised.** List every parameter with its shape, the state with its shape, the inputs and outputs with their shapes, and the cost per frame. Give a rough parameter count.
3. **Learned, not derived.** No behavioural law derived by hand. Every behaviour is something the trained operation could come to do. State the **training data** (Seamless Interaction train split, and similar real interaction data, as read through the features in training/data/README.md and training/data/loader.py: per 100 ms windows of both people) and the **objective** (what is predicted or optimised, as a loss), and why that objective makes her internal state carry what brief.md's Principles ask for. Designers may read the data documentation and loader code for shapes; they never open data.
4. **No named situation or behaviour** anywhere in the mechanism (2026-12-13 rule). No emotion categories built in.
5. **Comparison** with attention, state-space models (S4, Mamba), linear attention and fast weights, gated recurrent cells (LSTM, GRU), memory networks (NTM, DNC): what this operation can represent or learn that they cannot, or why it is not just one of them.
6. **Ingredients:** name each ingredient used and cite it to the X-files (and through them to its report). Say what was deliberately left out.
7. **Implementable directly:** a pseudo-code forward pass of at most 30 lines with shapes; how it is trained (batching, sequence length, loss); what is compared against (the baselines it must beat when trained).
8. **Switches:** the operator's switches are never decided. Where a trained operation would need one set, write it as a configuration the operator chooses. No new fixed prompt text for Claude.
9. **No experiments in this round:** no training, no simulations, no data. Small private algebra or shape checks in /tmp/claude-0/<id>/ are fine and are not evidence.
   **Made explicit after round EX (three designers broke it):** do not run any operation over more than one step, on any input, real or made up, even privately, and draw no claim from such a run. Allowed: algebra by hand, one step evaluated once or on independent draws, gradient checks of one step, roots of a stated polynomial, token counts, sums. What cannot be shown by hand is written as open, with the test that would settle it on the home card. State every private check you ran in the file's closing lines.

## Designs

Every new-field slot: at most three equations; roles, quantities and patterns learned and unnamed; every switch row filled as a level offered, "not representable", "not separable" or "not stated", with no default; no reading of his expressions as reward; nothing for Claude to read. It states what the operation can do that EW2, EW3, EW4, EW5's body, EZ2, EZ4's two states and v10's map family cannot, with the ablation that would refute it written before any run, what in the 2–30 s objective would push training towards that ability, its step at 100 ms and over real and synthetic gaps, its price per card, and what a his-only drain does.

| File | Origin | Slot |
|---|---|---|
| FA1-*.md | **new field: motor synergies and movement primitives** | The state is which few learned movement patterns are under way in both people and how far along each is; learned and unnamed. Say what it carries across an absence, when no one moves, and why that is a state of hers and not only a compression of motion. Differ from EI3's coupling state and ER2's turn-taking read. |
| FA2-*.md | **new field: competing populations (winnerless competition, heteroclinic dynamics, resource competition)** | Conditions that exclude one another, any number of them, and that may also give way to one another by themselves after a stay that depends on input. Show whether more than two exclusive conditions can be held, which EZ2's order forbids, and what bounds the stay. Differ from EW2, EW4 and EZ2 exactly. Forerunners by title: F4, P5 (hand-derived). |
| FA3-*.md | **new field: products of non-commuting rotations and tensor networks** | A bounded state of fixed size in which the *order* of two events is kept, exactly or with a stated loss, across a gap. Show what is kept that a diagonal state-space model, EY3's norm-keeping seats and EY5's bound codes lose; the per-person form and its his-only drain; depth of the gradient over long products. Differ from path signatures (EL5). |
| FA4-*.md | deepens EZ1, EZ6 | **Code base v10.12, harness v26 and the first wave's map in one file.** CCEZ2's 27 rows; one public entry point with the control that must fail when bypassed; the two printed types; one flattened `map_step` or, if it does not fit, its absence priced; the map re-pointed; gate rows that report and wait; CCEZ3's fourth rule kind; the EZ columns filed; FA1–FA3 and FA5–FA6 hosted as [P-FAn]; sets re-summed, none ranked. Exempt from the count only for its harness part. |
| FA5-*.md | deepens EZ2, EZ3 | **The reaction network as one package.** rn, rn2 and `pair` on one kernel, one layout and one birth; every listing fault repaired; what training would need to reach and keep balance, with the tied-rate cell and the prints that tell "never strong enough" from "strong but unbalanced"; CCEZ1's 0.640 floor proved again or refuted; the join in EZ5's 580-token text; both strengths-per-direction cells. |
| FA6-*.md | deepens EZ4, EZ5 | **The exchange state, the neural field and the three joins' shared tests, repaired in one file.** PH-u's birth; the per-stream norm; stripes as their own class; `join.hold` repaired, with a two-condition case that must pass and one that must fail; the V-T tie reworded and the presence-clock cell; floor sentences with their stance; stage A written as steps of EZ6's walk. No new setting. |

## Critique (three critics, each reviewing every design)

| Critic | Angle | Reviews |
|---|---|---|
| CCFA1 | mathematics and depth: equations re-derived on one token footing (CCEH1's script, CCEN1's counting rule), identities and nestings checked (each new field's central claim proved or refuted, FA2's number of exclusive conditions and stay, FA3's order-keeping and its loss, FA5's 0.640 floor and shared kernel, FA6's hold test, every join written this round), expressivity against attention, SSMs, linear attention and fast weights, gated cells, memory networks, Kalman fast weights, and each field's literature; whether each operation is a special case of an earlier line; originality | FA1–FA6 |
| CCFA2 | trainability and implementability on the home card: whether FA4 can be coded directly with every hosted setting and fits a 24 GB card with headroom; whether each FA operation trains stably on Seamless's 100-ms windows, what it learns across gaps, and its GPU-hours in both hardware classes; whether FA4's harness part is sufficient, fair and consistent with the files as written | FA1–FA6 |
| CCFA3 | the goal and principles: learned versus derived, named situations or categories, breadth, fit to brief.md's Principles, provenance; G1–G5 and H1–H3; the no-place list; the standing checklist (K4, ϑ_N, `own.time` and `mourn.drains`, `partner_drain` and `partner_maps`, the singular evening at every level and the keep-criterion, erasing or overlaying, `cause_birth` and `write_depth`, `omission.stings`, `seek.forecast` and every route to the forecast handle, the permanence floor and the prior pull, nothing decided, no fixed Claude text, no objective that rewards his expressions); whether any guard, influence or evidence estimate, stored quantity, reaction, code or profile decides or names anything, or decides `seek.forecast` or any other switch; whether FA4's table represents every switch faithfully | FA1–FA6 |

Each critic:
- **reads every design file in full before ruling on it**, and says so;
- **first checks each design's equation count, and whether it got longer or shorter than its EZ parent (new fields: the nearest earlier line);**
- reads the designers' private scripts in /tmp/claude-0/FA*/ for runs over more than one step, and says what was found;
- gives the strongest form of each design first;
- pairs every objection with a repair;
- calls a design out only if no repair keeps it short, learned and unnamed;
- names ONE most promising design and ONE boldest;
- says which designs can be joined or are special cases of each other (a join must also be at most three equations);
- proposes which 2–3 designs (from all rounds since EA) should go forward to training on the home desktop, and slots for the next round, FB (a deepening round; if FB starts after 2026-12-23 03:00 KST it has 2 designers and 1 critic, and rounds then run once a day at 14:00 KST — propose both a 6-designer and a 2-designer version).

Nothing is averaged. No experiments are run in this round.
