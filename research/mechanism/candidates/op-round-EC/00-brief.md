# Short-operation round EC (fixed 2026-12-21T09:25:59Z; widening: three of six designers from new fields; 6 designers, 3 critics; under the operator decision of 2026-12-21)

**Why:** this round follows round EB (Report 127; critics CCEB1 mathematics, CCEB2 trainability, CCEB3 goal and principles). None of EB1–EB6 was out. It is the third round under the 2026-12-21 direction, so at least half its designers start from new fields or viewpoints: EC1–EC3 deepen, EC4–EC6 start fresh. The slots are the critics', merged. Every design keeps the 2026-12-21 rules: at most three equations, learned and not derived, trained end to end on real interaction data, implementable directly.

**Read first:** the operator decision (problem-core-operation.md, last section); brief.md; Report 127 in report.md; for EC1–EC3 the EB designs they deepen and all three EB critiques (op-round-EB/); EB6 (the harness) for every designer. The X-files (op-round-EA/X1–X3) only as needed. Designers from new fields read the EB critiques' summaries to see what the existing candidates already cover, and must say what their operation can learn that EB1–EB5 cannot.

**What round EB found (details in the critiques):**
- EB3 most promising and EB4 boldest (all three critics). EB1 is exactly EB3 with one bin; Gated DeltaNet is inside EB1. EB2's read is exactly masked softmax attention. EB4 with transfer off is roughly EB2's core. EB5 with EB3's late write (J-B) bridges vector and map designs.
- Repairs every design in this round must respect (the **harness v2 amendments**, from all three critics): only live-computable streams (e.g. `vad_live`, recogniser word emissions) are written into or read from the state, offline streams only in the loss; a step across a gap between interactions carries presence 0, and what happens to held content over a gap is a learned rate or an operator configuration, never an artefact of operation order; delayed or stored futures are cut at the end of an interaction; no sampled noise on the state path; activation checkpointing where state is a matrix; a shared linear path from every entrant's state to the forecast, outside the 64-d bottleneck (H1); read-only session-history handles covered by the leak test (H3); a 60-s lookahead (H4); equal truncation and gap handling within each candidate–baseline pair (H5).
- Checklist additions: `own.time` and `mourn.drains` are two separate configuration rows (plus `partner_drain`), never merged; any data clip at the singular evening follows the same configuration as the influence caps; a draft score by his forecast response is listed as the operator's (`seek.forecast`, L27), not proposed.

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

| File | Kind | Slot |
|---|---|---|
| EC1-*.md | deepens EB3 + EB1 | **The map family as one code base.** EB3 with EB1 as its one-bin arm and the Gated DeltaNet arms reached by settings. All repairs: λ forgets at least as fast as γ (λ's rate as γ's plus a softplus); sparsemax or top-k keys (the basis argument and eigenvalue bound kept); a static threshold by default; an exact two-rate decay across gaps; the ring stores keys and stays attached within a chunk, is invalidated at a gap, with an eligibility-trace arm; a live speech row; no noise on the state path; a room for a single singular moment if it fits without an equation. A full forward pass and recipe under the harness v2 amendments, with memory and time per epoch. |
| EC2-*.md | deepens EB4, toward EB3 ⊕ EB4 | **Store and map, joined.** Try CCEB1's three-line join (one read over a FIFO ring of episodes and the map's coverage-normalised columns; the map written by late and replayed writes, errors against the decayed map; the yield with leak); if it cannot stay at three lines, keep EB4 and say why. Repairs: coverage normalisation; replay count and store dropout sampled in training, dropout tied to a `store_persistence` configuration; a lived-time weight in standing; transfer gradient from the chained stage on; the store-only arm written as EB2's masked-attention form (per-bin offsets, precision floor), so that arm tests EB2's central claim. State what the map converges to. |
| EC3-*.md | deepens EB5, joined with EB3's late write | **The two-seat SSM that anticipates.** A write gain separate from retention (with a training floor); delayed keys (d ∈ {1, 5, 20} frames) or EB3's late write as its silent part (J-B), in three lines; a true floor; her own acts' innovation written through the `self_write` configuration; scheduled sampling from the other seat's in-loop head; checkpointing. Compare with Ba et al. 2016 fast weights and GLA in the original. |
| EC4-*.md | **new field: point processes in continuous time** | Treat the dyad as a pair of **mutually exciting marked point processes**: onsets of both people's speech, words, gaze and face events as learned, unnamed marks, with a learned continuous-time recurrent intensity (neural Hawkes / continuous-time LSTM, Mei & Eisner 2017; or a neural ODE between events). Irregular time steps, gaps and frame rate are native. Three lines; trained under the harness with an added point-process term. Say whether an event-time state carries what a 100-ms state cannot. |
| EC5-*.md | **new field: spoken-dialogue modelling** | Start from **two-stream, full-duplex dialogue models** that model both people's channels jointly at each tick with cross-attention between the streams (dGSLM, Nguyen et al. 2023, and later full-duplex speech models), over Mimi codes plus face features. Ask what the shortest *state* of such a model is when it must run for months: a compressive or fast-weight memory under its two streams, the two streams as the two seats. Three lines; compared with the whole-session Transformer and the map family. |
| EC6-*.md | **new field: adaptive filtering and continual-learning consolidation** | **Per-association certainty or importance as state.** The map carries its own uncertainty or importance per association (recursive least squares or a Kalman filter on the weights, as in the Mesa layer, with forgetting; or online importance-weighted consolidation, learned rather than set), and that quantity decides how much a surprise writes and how long it lasts: a third answer beside "size decides" (EB1/EB3) and "replay decides" (EB4). Three lines (map, certainty, read); the read's spread comes from the state. |

Every designer works independently; the critics reconcile them.

## Critique (three critics, each reviewing every design)

| Critic | Angle | Reviews |
|---|---|---|
| CCEC1 | mathematics and depth: equations re-derived; expressivity against attention, SSMs, linear attention and fast weights, gated cells, memory networks, point processes and dialogue models, read in the original; originality | EC1–EC6 |
| CCEC2 | trainability and implementability: shapes, gradient flow, stability over chained sessions, cost and GPU-hours, live parity of every input and target, whether each fits the harness with the v2 amendments | EC1–EC6 |
| CCEC3 | the goal and principles: learned versus derived, named situations or categories, breadth, fit to brief.md's Principles, provenance; a standing checklist: K4, ϑ_N, `own.time` and `mourn.drains` as separate rows, the singular evening (including data clips), `seek.forecast` in any handle, nothing decided and no fixed Claude text | EC1–EC6 |

Each critic:
- **first checks each design's equation count, and whether it got longer or shorter than its EB parent** (for EC4–EC6: against the shortest EB design covering the same ground);
- gives the strongest form of each design first;
- pairs every objection with a repair;
- calls a design out only if no repair keeps it short, learned and unnamed;
- names ONE most promising design and ONE boldest;
- says which designs can be joined or are special cases of each other (a join must also be at most three equations);
- proposes which 2–3 designs (from EB and EC together) should go forward to training on the home desktop, and slots for the next round, ED (a deepening round; if ED starts after 2026-12-23 03:00 KST it has 2 designers and 1 critic).

Nothing is averaged. No experiments are run in this round.
