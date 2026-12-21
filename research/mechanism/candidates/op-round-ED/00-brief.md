# Short-operation round ED (fixed 2026-12-21T09:50:30Z; deepening; 6 designers, 3 critics; under the operator decision of 2026-12-21)

**Why:** this round deepens round EC (Report 128; critics CCEC1 mathematics, CCEC2 trainability, CCEC3 goal and principles). None of EC1–EC6 was out. The slots are the critics', merged. Every design keeps the 2026-12-21 rules: at most three equations, learned and not derived, trained end to end on real interaction data, implementable directly. (The next widening round, with at least half its designers from new fields, is EF.)

**Read first:** the operator decision (problem-core-operation.md, last section); brief.md; Report 128 in report.md; the EC design(s) you deepen and all three EC critiques (op-round-EC/); EB6 (op-round-EB/) for the harness; the EC brief's harness v2 amendments (op-round-EC/00-brief.md).

**What round EC found (details in the critiques):**
- Most promising EC1 (CCEC1, CCEC2) and EC6 (CCEC3); boldest EC4 (CCEC2, CCEC3) and EC6 (CCEC1). All three critics want EC1 and EC6 as settings of one code base (they cannot be joined in three lines). EC2 ⊕ EC6 (J-C) and EC4 ⊕ map (J-M) join in three lines.
- **Harness v2 amendments** (EC brief) still bind. **Harness v3 amendments**, which bind too (CCEC2): one absence distribution for every entrant (no gap 10 % of the time, otherwise log-uniform from 10 s to 1 day); each candidate also reported with its extra loss term off, against the GRU; one named live source for each of her channels; her synthesized voice leaking into his microphone in the Mac parity check; state how slow rates get gradient under 60-s truncation; frame jitter can close zero, one or two delayed bins in one step and the design must say what it does; map designs (ED1–ED3) share one layout (rows, bins, keys, ring).
- **Checklist additions** (CCEC3): K4's word clause is a configuration row; need can enter (ϑ_N via a `need_acts_stored` row); the singular-evening clip is sampled in training like the caps; no second fixed cap on one moment's evidence outside the `innovation_bound` row; `partner_drain` must have something of his alone to act on, or say why not.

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

## Designs

| File | Deepens | Slot |
|---|---|---|
| ED1-*.md | EC1 (+ EC6 as a setting) | **One map code base, implement-ready.** The shared layout for ED1–ED3 (rows, bins, keys, ring), with "size decides" (EC1's yield) and "certainty decides" (EC6) as two settings at equal state, plus the EB1, Gated DeltaNet, two-rate and trace settings. Repairs: write gain divided by the key's largest entry; corrected memory (~4.3 MB per stream-step) and a budget of ~25–30 GPU-hours for the family (7-bin layout, fewer full runs); a defined rule for jitter (zero, one or two bins closing); the clip sampled in training; something for `partner_drain` to act on. Written so it can be coded directly: module layout, flags, tensors. |
| ED2-*.md | EC6 | **Certainty that counts confirmations.** EC6 inside ED1's layout. Repairs: a Student-t evidence weight on each row's normalised surprise, so certainty grows with confirmation, not with touch; no wind-down within a session (shorter starting lifetimes, a sampled minimum forgetting rate, a gain condition in the gate); address the overconfidence of the diagonal under spread keys; `ω_min` moved into the `innovation_bound` row; K4's word clause as a configuration. |
| ED3-*.md | EC2 ⊕ EC6 | **Store and map with certainty (J-C).** EC2's ring and learned replay over EC6's certainty map, in three lines (read, map, certainty), so replay raises certainty after the fact; guard against repeated replay inflating certainty. If it cannot stay at three lines, EC2 repaired instead. Repairs either way: sparsemax write addresses; rates held over a gap; gradient only for the top 16 episodes and the writers (memory budget stated); the late share split when two moments close a bin; a `keep_singular` eviction setting. Keep the store-only arm that tests EB2's claim. |
| ED4-*.md | EC3 | **The two-seat SSM made error-correcting.** Feed the memory's rows into the in-loop guess so the write corrects errors, or the lived-future arm (J-B) by default, with a bound that says something; the 60-s arm as the paired default; absences trained to a day (harness v3); K4's word clause as a configuration. |
| ED5-*.md | EC4 ⊕ map | **Event time joined to a map (J-M).** EC4's continuous-time state relaxing to a lived map as its target, in three lines, so it can hold many associations for months. Repairs: units robust to camera frame rate (resample by timestamp, frame dropout); simultaneous events merged; the unit rate sampled over a grid, the frames-plus-events arm decisive, optional fine-tuning on the forecast loss only; a way for need to enter (ϑ_N). |
| ED6-*.md | EC5 | **Two towers with a selective, correcting memory.** A learned write gate at eviction and the delta write by default, so the lasting memory selects and corrects; a bounded normaliser over months; correct the nesting claims (window 0 is scalar-decay linear attention; the whole-session Transformer only as a two-tower model); give the drain as an input when it is sampled; K4's word clause as a configuration. |

Every designer works independently; the critics reconcile them.

## Critique (three critics, each reviewing every design)

| Critic | Angle | Reviews |
|---|---|---|
| CCED1 | mathematics and depth: equations re-derived; expressivity against attention, SSMs, linear attention and fast weights, gated cells, memory networks, point processes, dialogue models and Kalman/Bayesian fast weights, read in the original; originality | ED1–ED6 |
| CCED2 | trainability and implementability: shapes, gradient flow, stability over chained sessions and day-long gaps, memory and GPU-hours on one 24 GB GPU, live parity, whether each fits the harness with the v2 and v3 amendments, whether ED1's code base can be coded directly | ED1–ED6 |
| CCED3 | the goal and principles: learned versus derived, named situations or categories, breadth, fit to brief.md's Principles, provenance; a standing checklist: K4 (including its word clause), ϑ_N, `own.time` and `mourn.drains` as separate rows (and what `partner_drain` acts on), the singular evening (including data clips and any cap on one moment's evidence), `seek.forecast` in any handle, nothing decided and no fixed Claude text | ED1–ED6 |

Each critic:
- **first checks each design's equation count, and whether it got longer or shorter than its EC parent;**
- gives the strongest form of each design first;
- pairs every objection with a repair;
- calls a design out only if no repair keeps it short, learned and unnamed;
- names ONE most promising design and ONE boldest;
- says which designs can be joined or are special cases of each other (a join must also be at most three equations);
- proposes which 2–3 designs (from all rounds since EA) should go forward to training on the home desktop, and slots for the next round, EE (a deepening round; if EE starts after 2026-12-23 03:00 KST it has 2 designers and 1 critic — propose both a 6-designer and a 2-designer version).

Nothing is averaged. No experiments are run in this round.
