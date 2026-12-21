# Short-operation round EF (fixed 2026-12-21T10:55:44Z; widening: three of six designers from new fields; 6 designers, 3 critics; under the operator decision of 2026-12-21)

**Why:** this round follows round EE (Report 130; critics CCEE1 mathematics, CCEE2 trainability, CCEE3 goal and principles). None of EE1–EE6 was out. It is the sixth round under the 2026-12-21 direction, so at least half its designers start from new fields or viewpoints: EF1–EF3 deepen, EF4–EF6 start fresh. The slots are the critics', merged. Every design keeps the 2026-12-21 rules: at most three equations, learned and not derived, trained end to end on real interaction data, implementable directly.

**Read first:** the operator decision (problem-core-operation.md, last section); brief.md; Report 130 in report.md (including the context notes in the open list); all three EE critiques (op-round-EE/). EF1–EF3: the EE files they deepen. EF4–EF6: EE1 (the frozen map code base and layout) and the summaries of the EE critiques, to see what the existing candidates already cover; each must say what its operation can learn that EE1–EE5 cannot.

**What round EE found (details in the critiques):**
- EE1 is nearly ready to code (repairs listed by CCEE2 and CCEE1). EE1's certainty setting is EE2 with the store off once EE2 imports EE1's modules. The per-slot write is one setting across EE1, EE3, EE4, EE5. EE5-K (coverage as the certainty of EE5's own delta step) joins in three lines.
- **Harness v4 (op-round-EE/EE6) binds, with these corrections** until harness v5 (EF3) replaces it: the singular evening is scored at every level side by side, and no design picks its winning setting at one level only; "dilute at ℓ" is one function for every entrant (a monotone cap), with the near-zero form only at "learned" or as a separately labelled level; your "off" overrides every learned or fixed bound on one moment; across families the comparison uses the slice the baselines can represent.
- **K4, the clause on his words (corrected, CCEE3):** both readings on record (CCH3, CCI3) concern credit for her acts, and his words keep the knowing route under every reading. In designs that credit no act, both readings are met with his words at full weight; writing them at 0 is the broader third reading and must be labelled as broader. "Weight" in reading (i) covers per-moment weights (evidence, write gains, replay and eviction weights), not forgetting rates.
- **Checklist additions:** say which criterion makes a moment "singular" in your design (a keep-criterion); `partner_drain` is not drawn in training (drawing it while the same partner returns teaches the weights to undo it); ϑ_N has no effect without a generator of her own acts — say whether your design has one; the erasing-or-overlaying row is owed.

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
| EF1-*.md | deepens EE1 + EE2 + EE3 | **One code base, final.** EE1 with EE2's store and EE3's keep side as flags (one ring interface, one write function for any number of observations). All repairs: the two seats' gains normalised by their sum in the size setting; the write factor applied once; the determinant in its always-positive form; Huber in rsqrt form; the read correction only in the delta form; the missing tests (gradient check of the hand-written backward, live versus precomputed schedule, store-off identity with EE2's arm); flags without a code path pruned and the gate reduced to ~30 runs; EE3's keep per row with a top-n cap; EE2's replay cap floored. A write context that can carry K4's readings (i) and (ii). Decision rules at every singular-evening level. |
| EF2-*.md | deepens EE5 (EE5-K) | **Two towers whose coverage is certainty.** EE5 with its coverage row used as the diagonal certainty (precision) of its own correcting write, normalised as in Longhorn and Kalman Delta Networks, in three lines (the clock moved into the definitions); a number for the value-amplification gate; tests; the K4 word clause labelled per the correction above. |
| EF3-*.md | specification | **Harness v5, re-tabulated from the files.** Rebuild the configuration table from what EF1, EF2 and the EE files actually say (keep sides and keep-criteria per design, EE2's joint gain and `ages`, EE3's two maps, the dilute mapping as one function, keep and cap drawn consistently, `keep_vs_drain`, the erasing-or-overlaying row); the K4 phase with equal shares and one whole-run bias run; the cross-family slice; the budget and run order reconciled (first wave EE1/EF1, EE2 reduced, and EF2 or EE3). Exempt from the three-equation rule; decides no switch. |
| EF4-*.md | **new field: latent-cause inference and changepoint detection** | **A new cause instead of overwriting.** From latent-cause models of animal learning (Gershman, Blei and Niv; Gershman and Niv) and Bayesian online changepoint detection (Adams and MacKay): when what follows a moment no longer fits what a slot holds, the state can start a new cause (a learned "new cause" logit, a slot birth) rather than overwrite the old one. Learned, unnamed causes; three lines; on EE1's layout where possible. Say what it learns that EE1–EE5 cannot (e.g. keeping an old association intact beside a new one). |
| EF5-*.md | **new field: volatility and neuromodulated plasticity** | **The rate of learning as state.** From the hierarchical Gaussian filter (Mathys et al.), volatility learning (Behrens et al.; Yu and Dayan's expected and unexpected uncertainty) and neuromodulated plasticity with eligibility traces (three-factor rules; differentiable plasticity, Miconi et al.): the state carries how changeable each association is, and a learned modulatory signal sets how much a surprise rewrites it, possibly with traces in place of the ring. Three lines; compared with EE1's certainty setting (which learns how sure, not how changeable). |
| EF6-*.md | **new field: temporal-difference learning and γ-models** | **A state that predicts discounted futures.** From temporal-difference learning, successor representations and features (Dayan; Barreto et al.) and γ-models (Janner et al.): the state holds learned, discounted expectations of what follows, updated by bootstrapping from its own next prediction rather than by waiting for the future (EE1 writes lived futures up to 60 s late). Several learned discounts in place of fixed bins; three lines; say what bootstrapping gives that a late write cannot, and what it risks. |

Every designer works independently; the critics reconcile them.

## Critique (three critics, each reviewing every design)

| Critic | Angle | Reviews |
|---|---|---|
| CCEF1 | mathematics and depth: equations re-derived, identities and nestings checked; expressivity against attention, SSMs, linear attention and fast weights, gated cells, memory networks, Kalman/Bayesian fast weights, latent-cause and changepoint models, volatility filters, TD and successor models, read in the original; originality | EF1–EF6 |
| CCEF2 | trainability and implementability: whether EF1 can be coded directly; shapes, gradient flow, stability over chained sessions and day-long gaps, memory and GPU-hours on one 24 GB GPU, live parity; whether EF3 is sufficient, fair and consistent with the files | EF1–EF6 |
| CCEF3 | the goal and principles: learned versus derived, named situations or categories, breadth, fit to brief.md's Principles, provenance; the standing checklist (K4 with the corrected word clause, ϑ_N, `own.time` and `mourn.drains`, what `partner_drain` acts on, the singular evening at every level and the keep-criterion, erasing or overlaying, `seek.forecast`, nothing decided, no fixed Claude text); whether EF3's table represents every switch faithfully | EF1–EF6 |

Each critic:
- **first checks each design's equation count, and whether it got longer or shorter than its EE parent** (for EF4–EF6: against the shortest EE design covering the same ground);
- gives the strongest form of each design first;
- pairs every objection with a repair;
- calls a design out only if no repair keeps it short, learned and unnamed;
- names ONE most promising design and ONE boldest;
- says which designs can be joined or are special cases of each other (a join must also be at most three equations);
- proposes which 2–3 designs (from all rounds since EA) should go forward to training on the home desktop, and slots for the next round, EG (a deepening round; if EG starts after 2026-12-23 03:00 KST it has 2 designers and 1 critic — propose both a 6-designer and a 2-designer version).

Nothing is averaged. No experiments are run in this round.
