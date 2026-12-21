# Short-operation round EG (fixed 2026-12-21T11:29:47Z; deepening; 6 designers, 3 critics; under the operator decision of 2026-12-21)

**Why:** this round follows round EF (Report 131; critics CCEF1 mathematics, CCEF2 trainability, CCEF3 goal and principles). None of EF1–EF6 was out. EG is a deepening round: each slot deepens one EF file on the critics' objections. The slots are the critics', merged. Every design keeps the 2026-12-21 rules: at most three equations, learned and not derived, trained end to end on real interaction data, implementable directly.

**Read first:** the operator decision (problem-core-operation.md, last section); brief.md; Report 131 in report.md (including the context notes in the open list); all three EF critiques (op-round-EF/critic-CCEF1..3.md); the EF file you deepen; EF1 (every operation slot is written on or against EF1's code base).

**What round EF found (details in the critiques):**
- EF1 is the first pick of all three critics and codable after numerical repairs: a square-root-free joint gain (G = (I + ΠB)⁻¹Π, fp64 LU for J > 2); an additive certainty line instead of division by a subtraction; 1 epoch with a pre-registered trigger; ψ as EE2's; kept moments written unclipped; hold's level as a percentile and by the stated criterion; a live store parity test.
- EF4, EF5 and EF6 each fit inside EF1 as one more setting in three lines (`second = cause | vol`, `target = td`).
- **Shared principle repairs (CCEF3 G1–G5), binding on every slot:** "off" means no learned quantity reads the written moment's own size (weights decided before the moment is seen, with an invariance test); a content-selecting gate's neutral value at "off" is an ordinary moment's gate, not 1; one keep code with one meaning of "level" in every file (no "keep never with dilute"; no inverted order); each operation states how size and persistence are coupled at every level; one permanence-floor row with `keep_vs_floor`, no default.
- **K4:** the word clause is met at factor 1; 0 is the broader third reading, labelled. Reading (iii) cannot be met on recorded data in its target half; give its two labelled forms, choose neither. Label any broader-than-(i) retention or code head.
- **Harness:** τ_max = 60 s and 1 epoch for every entrant; a 60–120 s horizon band reported for every entrant, outside the primary metric; the cross-family slice; every singular-evening level scored side by side.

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
| EG1-*.md | deepens EF1 | **The code base v2, frozen for training.** All numerical repairs (CCEF1 S1, m1; CCEF2 S1–S4, F1–F8): square-root-free joint gain and fp64 LU with a `cholesky_ex` fallback; the additive certainty line; 1 epoch with a trigger; ψ as EE2's; unclipped kept moments; hold by the stated criterion with a percentile level (CCEF3 S1); T39 live store parity; A0's K4 phase at a smaller batch; G1's heads. Host EF4 (`second = cause`), EF5 (`second = vol`) and EF6 (`target = td`, including EF6-C) as settings, interfaces with unit tests, not tuned. Budget restated. |
| EG2-*.md | deepens EF4 | **One cause per moment, neutral at erasing or overlaying.** The sequential prior carried in the ring (CCEF1 EF4-S1), responsibilities pooled per closing; `cause_birth`'s erase side made reachable (erase also files by context alone, with an α floor), the row drawn in training, every level scored (CCEF3 S1); capacity log; written inside EF1's modules; the η count stated for a ruling; the paired long run booked. |
| EG3-*.md | deepens EF6 | **TD futures, calibrated and guarded.** Surprise normalised by (1 − γ²)V (CCEF1 EF6-S1); the variance read through B(τ); gain heads from the previous context (CCEF3); the structural `seek.forecast` guard; v5 keep codes in the right order; EF6-C (TD on EE1-C/slot) as the main arm beside the averager; the 60–120 s band and a carry-across-gaps metric; the join with EF5's changeability as an arm. |
| EG4-*.md | deepens EF5 | **The HGF step, keyed and signed.** κ²-weighted volatility (CCEF1 EF5-S1); each association's own observation interval in the gain (S2); signed μ by default (CCEF3 S1); a log-error arm robust to one glitch under "off" (CCEF2); the read with the posterior variance; `keep_changeability` wording and `keep_vs_floor`; written as EF1's `second = vol`. |
| EG5-*.md | deepens EF2 | **Familiarity or precision, neutral at "off".** The convex count and KDN's bounded precision each written fully, with the scale tie, KDN's as the decisive arm, and a stated rule to choose between them by data (CCEF1 EF2-S1); the stream's mean gate as the "off" override (CCEF3); K4 filters per stream lifetime (CCEF2); v5's keep codes; the operator offer of `gain_form` struck. |
| EG6-*.md | specification | **Harness v6.** Re-tabulated from EF1 and EF2 **as written** (hold, overlay, `gap_replay`, ψ, the common criterion), and from EG1–EG5 where they change them; EF4–EF6 entered through the template with their bounds rows; τ_max = 60 s and 1 epoch stated; the 60–120 s reported band; the K4 phase for streams born inside it; c_w by per-stream selection; G1–G5 as harness rules (the invariance test, the mean-gate override, the size-and-persistence column, one permanence-floor row with `keep_vs_floor`); reading (iii)'s test as wide as (iii); budget and run order re-priced with the three picks (EF1, EF4 inside EF1, and EF2 or EF6). Exempt from the three-equation rule; decides no switch. |

Every designer works independently; the critics reconcile them.

## Critique (three critics, each reviewing every design)

| Critic | Angle | Reviews |
|---|---|---|
| CCEG1 | mathematics and depth: equations re-derived, identities and nestings checked (the square-root-free gain, the additive certainty line, the sequential cause prior, the calibrated TD surprise, the κ²-weighted volatility step, KDN's bounded precision); expressivity against attention, SSMs, linear attention and fast weights, gated cells, memory networks, Kalman/Bayesian fast weights, latent-cause and changepoint models, volatility filters, TD and successor models, read in the original; originality | EG1–EG6 |
| CCEG2 | trainability and implementability: whether EG1 can be coded directly and whether the hosted settings are; shapes, gradient flow, stability over chained sessions and day-long gaps, memory and GPU-hours on one 24 GB GPU, live parity; whether EG6 is sufficient, fair and consistent with the files as written | EG1–EG6 |
| CCEG3 | the goal and principles: learned versus derived, named situations or categories, breadth, fit to brief.md's Principles, provenance; G1–G5 in every file; the standing checklist (K4 with the corrected word clause and reading (iii)'s labelled forms, ϑ_N, `own.time` and `mourn.drains`, what `partner_drain` acts on, the singular evening at every level and the keep-criterion, erasing or overlaying and `cause_birth`, `seek.forecast` and its guard, the permanence floor, nothing decided, no fixed Claude text); whether EG6's table represents every switch faithfully | EG1–EG6 |

Each critic:
- **first checks each design's equation count, and whether it got longer or shorter than its EF parent;**
- gives the strongest form of each design first;
- pairs every objection with a repair;
- calls a design out only if no repair keeps it short, learned and unnamed;
- names ONE most promising design and ONE boldest;
- says which designs can be joined or are special cases of each other (a join must also be at most three equations);
- proposes which 2–3 designs (from all rounds since EA) should go forward to training on the home desktop, and slots for the next round, EH (a deepening round; if EH starts after 2026-12-23 03:00 KST it has 2 designers and 1 critic — propose both a 6-designer and a 2-designer version).

Nothing is averaged. No experiments are run in this round.
