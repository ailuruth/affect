# Short-operation round EZ (fixed 2026-12-22T06:36:19Z; deepening; 6 designers, 3 critics; under the operator decision of 2026-12-21)

**Why:** this round follows round EY (Report 150; critics CCEY1 mathematics, CCEY2 trainability on the home card, CCEY3 goal and principles). None of EY1–EY6 was out; all three critics name EY2 most promising; EY5's bound-code line is parked, untested, and gets no slot. EZ is a deepening round with one aim beyond repair: that the first wave and the best new field can be **built** from what is written. The slots merge the three critics' six-designer versions. Every design keeps the 2026-12-21 rules: at most three equations, learned and not derived, trained end to end on real interaction data, implementable directly.

**Read first:** the operator decision (problem-core-operation.md, last section); brief.md (at the repository root); Report 150 in report.md (including the context notes in the open list); all three EY critiques (op-round-EY/critic-CCEY1..3.md); the EY file(s) you deepen, in full; EY1 (code base v10.10 + harness v24) and EY6 (first wave).

**What round EY found (details in the critiques; every objection there against your parent is yours to answer):**
- **EY1:** `takes_row_time` must be False for EW3 main (each absence was counted twice; test `own_time.gap_once`); births and drains inside a chunk never reach families that own their tick plan, so `mourn.drains` would look live and be dead (CCEY3 E1-9, serious; CCEY2 Y1-a); CCEY2 §3's 17-row list for v10.11; false floor sentences for PH-u and the bound code; one text of record for the need's read; EY5's ending rule reads a loss, so it needs its own kind.
- **EY2:** the proofs hold on every grid. Limits to state: 0.25 is the threshold for all eight pools together, one pool alone needs 2 (a factor of 16 from birth); conditions form a lattice, so three or more mutually exclusive ones cannot be held; the threshold at unequal rates is open; "not settled" needs its own print. The adjoint omits the gradient to c̄₀ (serious for the pull row). N3 needs a written consequence if `free` wins (serious). Labels: a held condition does not end itself; meeting a need does not end one; position along a row is never read as intensity, valence or arousal.
- **CCEY3 §4.5's form with one row of pools per person** (302 tokens as displayed there, three lines, four pools per seat): a his-only drain for the reaction network; proofs unchecked.
- **EY3:** gap weights starve λ and u, so "not needed" and "not taught" cannot be told apart (serious); what is held over an absence depends on the grid (test at growth 2 and 1.25); the read may not need the seats to exchange (one evaluation with per-seat reads); the data-scaled start breaks the fresh-weights check; drain labels.
- **EY4:** the grid rule compares state units with radians; Proposition D needs a free phase; `dr = k·df` divides by zero under "only fades"; under `each` the floor stops at each field's horizon (serious label).
- **EY6:** J-iv-a's path list: her outcome rows of Γ♭ and ι∘ move at s + 1 and a_t at s (CCEY1, serious), `max_delay` at least 642; the ladder must accumulate per life and merge lives that share a person (CCEY2, serious); a mask that does not broadcast; W1–W8, what is missing before a person can follow the walk.
- **Prices:** the shared host time per run was counted four ways. Until phase 0a times it, book 13.5 GPU-h a run and print the state loop apart (EY2 1.3, EY3 3.7, EY4 1.5).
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

| File | Deepens | Slot |
|---|---|---|
| EZ1-*.md | EY1 | **Code base v10.11 and harness v25 in one file.** CCEY2's 17 rows; births and drains inside a chunk for every family, with one stated rule and a test that fails on a dead drain; absences counted once; corrected floor sentences; one need-read text; the EY columns filed; prices with the state loop and host time apart; EZ2–EZ6 hosted as [P-EZn]; sets re-summed, none ranked. Exempt from the count only for its harness part. |
| EZ2-*.md | EY2 | **The reaction network, ready to code, with rn·𝒮.** Both thresholds and the lattice limit stated; the threshold at unequal rates; the birth value weighed against one pool alone; the c̄₀ gradient; N3's consequence; every label; the full listing (step, adjoint, birth, drain, read, loss) a person could type in. |
| EZ3-*.md | EY2, by CCEY3 §4.5 | **The reaction network with one row of pools per person.** Prove or refute that EY2's holding proof carries over; the his-only drain exact in her seat, what stays in hers said plainly; the cost of losing joint rates, with its cell; its join with the body; compared at equal state with EY2 and with EY3's seat drain. If it fails, say so and why. |
| EZ4-*.md | EY3, EY4 | **The exchange state and the neural field, repaired in one file.** Every open objection against each, answered; no new setting; `nf.synthetic_hold` ready to run on the home card; EY3's shorter line offered if its cell ties. |
| EZ5-*.md | EY2, EY3, EY4 with EW5 | **The three body joins side by side.** One need-read text for rn·𝒮, nf·𝒮 and ph·𝒮; one sham, one hold test and one set of cells; what each can and cannot satisfy, hold and drain at equal state; what one run order would tell them apart soonest. Nothing ranked, nothing chosen. |
| EZ6-*.md | EY6 | **The first wave, buildable.** Step 0: one map "file to create ← round file, section", with owner, order and size, and the smallest module set for each named set; one command per step with its output file and pass value; one list of gate numbers; stop and resume with its test; both run orders by day, neither chosen; the two path-list rows and the ladder's units repaired. It writes no engine code into the repository. |

## Critique (three critics, each reviewing every design)

| Critic | Angle | Reviews |
|---|---|---|
| CCEZ1 | mathematics and depth: equations re-derived on one token footing (CCEH1's script, CCEN1's counting rule), identities and nestings checked (EZ1's event rule inside a chunk, EZ2's thresholds and adjoint, EZ3's holding proof and drain, EZ4's grid rules, EZ5's one read, EZ6's path lists, every join written this round), expressivity against attention, SSMs, linear attention and fast weights, gated cells, memory networks, Kalman fast weights, and each field's literature; whether each operation is a special case of an earlier line; originality | EZ1–EZ6 |
| CCEZ2 | trainability and implementability on the home card: whether EZ1 can be coded directly with every hosted setting and fits a 24 GB card with headroom; whether each EZ operation trains stably on Seamless's 100-ms windows, what it learns across gaps, and its GPU-hours in both hardware classes; whether EZ1's harness part is sufficient, fair and consistent with the files as written | EZ1–EZ6 |
| CCEZ3 | the goal and principles: learned versus derived, named situations or categories, breadth, fit to brief.md's Principles, provenance; G1–G5 and H1–H3; the no-place list; the standing checklist (K4, ϑ_N, `own.time` and `mourn.drains`, `partner_drain` and `partner_maps`, the singular evening at every level and the keep-criterion, erasing or overlaying, `cause_birth` and `write_depth`, `omission.stings`, `seek.forecast` and every route to the forecast handle, the permanence floor and the prior pull, nothing decided, no fixed Claude text, no objective that rewards his expressions); whether any guard, influence or evidence estimate, stored quantity, reaction, code or profile decides or names anything, or decides `seek.forecast` or any other switch; whether EZ1's table represents every switch faithfully | EZ1–EZ6 |

Each critic:
- **reads every design file in full before ruling on it**, and says so;
- **first checks each design's equation count, and whether it got longer or shorter than its EY parent;**
- reads the designers' private scripts in /tmp/claude-0/EZ*/ for runs over more than one step, and says what was found;
- gives the strongest form of each design first;
- pairs every objection with a repair;
- calls a design out only if no repair keeps it short, learned and unnamed;
- names ONE most promising design and ONE boldest;
- says which designs can be joined or are special cases of each other (a join must also be at most three equations);
- proposes which 2–3 designs (from all rounds since EA) should go forward to training on the home desktop, and slots for the next round, FA (a WIDENING round: at least half the designers start from new fields or viewpoints; if FA starts after 2026-12-23 03:00 KST it has 2 designers and 1 critic, at least one from a new field, and rounds then run once a day at 14:00 KST — propose both a 6-designer and a 2-designer version).

Nothing is averaged. No experiments are run in this round.
