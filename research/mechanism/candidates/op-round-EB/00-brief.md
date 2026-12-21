# Short-operation round EB (fixed 2026-12-21T09:03:11Z; deepening; 6 designers, 3 critics; under the operator decision of 2026-12-21)

**Why:** this round deepens round EA (Report 126; critics CCEA1 mathematics, CCEA2 trainability, CCEA3 goal and principles). None of EA1–EA3 was out. The slots are the critics', merged. Every design keeps the 2026-12-21 rules: at most three equations, learned and not derived, trained end to end on real interaction data, implementable directly.

**Read first:** the operator decision (problem-core-operation.md, last section); brief.md; the three EA candidates and all three EA critiques (op-round-EA/); the X-files only as needed.

**What round EA found (details in the critiques):**
- EA1: the coupled seats are unstable as a pair; steady drive amplified up to ~3000×; the slow bank gets almost no gradient and is read directly; fixed constants at open switches.
- EA2: use lets one slot take every read; older keys learn only within 60 s; eviction ignores precision; mixtures will not train in 730 dimensions; a ~26 GB read tensor; a fixed 4-s horizon; a sign error in its reduction to attention; a hidden birth-gate term.
- EA3: the split depends on the key basis; durability depends on frame rate; both seats writing can reach eigenvalue −1; the contrast rewards worsening the shifted run; no consolidation by repetition; its stacked line is four assignments until rewritten.
- Shared: a good forecaster is not yet her state (repair with no new equation: a bottleneck term, turn phase as a known input, her output head named as a habit prior); the loader cannot chain a session's interactions as written; offline speech and word streams leak a little future; K4 (which of his streams she learns from) is decided by construction in all three, to be made a configuration; no candidate says what of its state could reach Claude.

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
| EB1-*.md | EA3 | **The elastoplastic map made exact.** Strict three lines (state (E, W) or (S, M)); sparse non-negative keys so the size split is basis-free; a write gain set by elapsed time; the two seats' writes balanced; the write error against the decayed map; a direct gradient to the threshold; a learned consolidation leak ζ (ζ = 0 as ablation); a chunkwise parallel training form adding no equation; boundedness argued. |
| EB2-*.md | EA2 | **The store of lived futures made trainable.** Raw inputs stored and keys recomputed at read; mass can only fall and use is bounded; eviction by the largest reachable logit, precisions capped; mixtures per block with presence stored; horizons not fixed at 4 s; the reduction to attention with the right sign; the birth gate reading a residual the forward pass already has; the read written as matrix products. |
| EB3-*.md | join of EA3 and EA2 | **The map of lived futures.** EA3's map written a few seconds late, with what actually followed for both people as its target, so EA2's idea runs at fixed cost; in three equations; compared against EA2 and against EA3's map plus plain future-valued attention. |
| EB4-*.md | join of EA2 and EA3 | **A complementary pair.** EA2's store (fast, episodic) and EA3's lasting map (slow, consolidated), with transfer between them learned, in three equations. |
| EB5-*.md | EA1 | **EA1 rebuilt.** Stable coupled seats (coupling scaled by each mode's damping, bounded rows); normalised gain; a slow part that gets gradient and is not read directly (a smooth play operator or a plastic input map); constants at open switches made configurations. |
| EB6-*.md | all | **The shared objective and harness, and the handle to Claude.** One common loss for every candidate and baseline (masked likelihood of both people's features at continuous horizons, a bottleneck term, turn phase as a known input, InfoNCE on the real run only); live-parity inputs; the session cache and stream iterator (shapes, size, what it reads, written as a specification); frame-rate dropout; baselines and their nesting; metrics, seeds and the run plan for the home desktop. Then, for each candidate, which part of its state could be offered to Claude, deciding none of `send_snippets`, K9, Q36 or K4 and proposing no fixed text. EB6 is a specification, not an operation, and is exempt from the three-equation rule. |

Every designer works independently; the critics reconcile them.

## Critique (three critics, each reviewing every design)

| Critic | Angle | Reviews |
|---|---|---|
| CCEB1 | mathematics and depth: equations re-derived; expressivity against attention, SSMs, linear attention and fast weights, gated cells, memory networks, read in the original; originality | EB1–EB6 |
| CCEB2 | trainability and implementability: shapes, gradient flow, stability over chained sessions, cost, whether every input and target can be computed from the stated features and loader, whether EB6's harness is sufficient and fair | EB1–EB6 |
| CCEB3 | the goal and principles: learned versus derived, named situations or categories, breadth, fit to brief.md's Principles, provenance; a standing checklist: K4, ϑ_N, `own.time` / `mourn.drains`, the singular evening, nothing decided and no fixed Claude text | EB1–EB6 |

Each critic:
- **first checks each design's equation count, and whether the revision made the equations longer or shorter than its EA parent;**
- gives the strongest form of each design first;
- pairs every objection with a repair;
- calls a design out only if no repair keeps it short, learned and unnamed;
- names ONE most promising design and ONE boldest;
- says which designs can be joined or are special cases of each other (a join must also be at most three equations);
- proposes which 2–3 designs should go forward to training on the home desktop, and slots for the next round, EC (up to 6 designers and 3 critics until 2026-12-23 03:00 KST; then 2 designers and 1 critic a day), a deepening round.

Nothing is averaged. No experiments are run in this round.
