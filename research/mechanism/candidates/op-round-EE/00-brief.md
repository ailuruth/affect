# Short-operation round EE (fixed 2026-12-21T10:22:56Z; deepening; 6 designers, 3 critics; under the operator decision of 2026-12-21)

**Why:** this round deepens round ED (Report 129; critics CCED1 mathematics, CCED2 trainability, CCED3 goal and principles). None of ED1–ED6 was out, and all three critics name the same first training pick: ED1 with ED2 as its certainty setting. The slots are the critics', merged. Every design keeps the 2026-12-21 rules: at most three equations, learned and not derived, trained end to end on real interaction data, implementable directly. The next widening round (at least half its designers from new fields) is EF.

**Read first:** the operator decision (problem-core-operation.md, last section); brief.md; Report 129 in report.md; the ED design(s) you deepen and all three ED critiques (op-round-ED/); the harness: EB6 (op-round-EB/), the v2 amendments (op-round-EC/00-brief.md) and the v3 amendments (op-round-ED/00-brief.md).

**What round ED found (details in the critiques):**
- ED1's certainty setting and ED2 are different operations under one name; merged (ED2's lines as ED1's setting C) they are the first training pick. ED3 with ED2's certainty line contains ED2. ED4's and ED6's writes are the same per-slot rule (NTM's erase-and-add with tied vectors), to become a `write_form = slot | delta` setting. ED5's A8 is ED1 written only at events. Size and certainty together take four assignments, so they stay two settings.
- **The frozen layout** for every map design (EE1–EE4): ED1's — 910 rows = 2 people × 7 bins (edges 0, 0.1, 0.5, 1, 2, 5, 15, 60 s) × 65 live channels; K = 128 sparsemax slots from stored key logits; a ring sized in seconds; ED1's pooled closing rule (closings pooled by lived time, at most 4 per step). Deviations are flags with a stated reason.
- **Shared repairs:** an evidence clock φ = min(1, ΔT/w) wherever certainty accumulates; the read's state variance scaled by the key's participation ratio (diagonal certainty drifts overconfident under a recurring spread key); the confirmation weight named correctly (the predictive Student-t score weight) with a floor on ν; guards against 0/0 at the first step and after gaps; ring updates outside checkpointed regions (a precomputed closing schedule); frame-rate decimation drawn per stream.
- **Checklist additions (CCED3):** at the singular evening the operator's "off" overrides any learned confirmation or replay weight rather than multiplying it; `keep_singular` sampled at several levels; a "keep" side wherever there is a "dilute" side; K4's word clause mapped explicitly to the readings on record (problem files and report.md's open list; cite them, do not invent); `partner_drain` acts on something of his alone, or the per-partner map setting is named.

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
| EE1-*.md | ED1 + ED2 | **The map code base, frozen.** ED1 with ED2's lines as its certainty setting C (evidence clock, Student-t confirmation weight correctly named with a floor, exact per-slot certainty with the participation-ratio read correction), the size setting unchanged, and `write_form = slot | delta` as a further setting; EB1 and the Gated DeltaNet forms by flags. Fix every coding defect CCED2 found (NaN guards, closing schedule outside checkpoints, per-stream decimation). Written so it can be coded directly: modules, flags, tensors, forward pass, unit tests that pin each nesting. |
| EE2-*.md | ED3 | **The store and certainty map, on the frozen layout.** ED3 with ED2's certainty line (scalar gain), so certainty is credited in proportion to how far the mean moved; its store-only arm equal to EE1's setting C plus store; the singular-evening repairs (operator "off" overrides the learned weights; a separate learned weight for replayed writers; an arm with the confirmation weight off for replays; `keep_singular` at several levels). Decisive arms only, with the budget. |
| EE3-*.md | ED4 | **The two-seat SSM on the shared layout (J-B).** ED4's map placed in EE1's layout, with `write_form = slot | delta` (sharper keys; the delta write in the first wave); a "keep" side at the singular evening; the default not leaning to "dilute"; a fused step with its cost. |
| EE4-*.md | ED5 | **The event-time map, bounded and reaching a minute.** ED5 with ED4's per-slot convex write (so the write no longer feeds on its own output); event keys delayed by ~0.5, 5 and 30 s so the lasting map reaches a minute; chunks in observed seconds for the whole event family, with ragged batching; the K = 1 nesting stated correctly (EC4 with tied gates). |
| EE5-*.md | ED6 | **The two towers, training-ready.** ED6 with the correcting (delta) write on value rows and a convex normaliser row; a coverage gain counting how often an address is written; the K4 readings cited correctly; cross-reference to EE3's write and EE4's point-process head; training-ready with gates and budget. |
| EE6-*.md | harness | **Harness v4 (a specification; exempt from the three-equation rule).** One configuration table: for every entrant (EE1–EE5 and the baselines), what each operator setting does — the singular evening's levels including "off", K4's readings (word clause included), ϑ_N, `own.time`, `mourn.drains` / `partner_drain` and the object it drains, `keep_singular` — and how each is sampled in training. Plus: one shared clip draw, per-stream decimation, her words from the recogniser, log δt at a zero gap, one rule for gate costs, the GPU-hour budget and the run order on the home desktop (unit and leak tests, GRU gate, each entrant's gate, baselines, full runs, extras-off, seeds, paired long runs, evaluation). Decides no switch. |

Every designer works independently; the critics reconcile them.

## Critique (three critics, each reviewing every design)

| Critic | Angle | Reviews |
|---|---|---|
| CCEE1 | mathematics and depth: equations re-derived, identities and nestings checked; expressivity against attention, SSMs, linear attention and fast weights, gated cells, memory networks, point processes and Kalman/Bayesian fast weights, read in the original; originality | EE1–EE6 |
| CCEE2 | trainability and implementability: whether EE1 can be coded directly as written; shapes, gradient flow, stability over chained sessions and day-long gaps, memory and GPU-hours on one 24 GB GPU, live parity; whether EE6 is sufficient and fair | EE1–EE6 |
| CCEE3 | the goal and principles: learned versus derived, named situations or categories, breadth, fit to brief.md's Principles, provenance; the standing checklist (K4 and its word clause, ϑ_N, `own.time` and `mourn.drains`, what `partner_drain` acts on, the singular evening including "off", `keep_singular` and data clips, `seek.forecast` in any handle, nothing decided, no fixed Claude text); whether EE6's table represents every switch faithfully | EE1–EE6 |

Each critic:
- **first checks each design's equation count, and whether it got longer or shorter than its ED parent;**
- gives the strongest form of each design first;
- pairs every objection with a repair;
- calls a design out only if no repair keeps it short, learned and unnamed;
- names ONE most promising design and ONE boldest;
- says which designs can be joined or are special cases of each other (a join must also be at most three equations);
- proposes which 2–3 designs (from all rounds since EA) should go forward to training on the home desktop, and slots for the next round, EF: a **widening** round (at least half its designers from new fields or viewpoints). If EF starts after 2026-12-23 03:00 KST it has 2 designers and 1 critic (then at least one designer from a new field); propose both a 6-designer and a 2-designer version.

Nothing is averaged. No experiments are run in this round.
