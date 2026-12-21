# Short-operation round EH (fixed 2026-12-21T12:04:49Z; deepening; 6 designers, 3 critics; under the operator decision of 2026-12-21)

**Why:** this round follows round EG (Report 132; critics CCEG1 mathematics, CCEG2 trainability, CCEG3 goal and principles). None of EG1–EG6 was out. EH is a deepening round: each slot deepens EG files on the critics' objections, and one slot writes the new join the critics found. The slots are the critics', merged. Every design keeps the 2026-12-21 rules: at most three equations, learned and not derived, trained end to end on real interaction data, implementable directly.

**Read first:** the operator decision (problem-core-operation.md, last section); brief.md; Report 132 in report.md (including the context notes in the open list); all three EG critiques (op-round-EG/critic-CCEG1..3.md); the EG files you deepen; EG1 (every operation slot is written on or against EG1's code base) and EG6 (harness v6).

**What round EG found (details in the critiques):**
- EG1 is the first pick of all three critics; its store-off first wave can be coded now. Remaining: at J > 2 build 𝐀diag(Σ̄)𝐀ᵀ in fp64 before the solve; store each moment's birth context in its ring record and recompute keys and weight heads at closing; trackers (running percentiles) as specified state with reset and parity tests; hold's tracker over unheld entries; the hosted TD setting must carry EG3's evidence clock and match EG3-C's forms; vol × td is three lines and must be supported.
- **New join:** causes of discounted futures (EG2 × EG3), three lines, one cause per moment by construction under TD.
- **Calibration at every level:** a statistic centred at "off" only biases every other level (EG4's bracket; the same bracket in EG3's changeability arm and EG1's vol interface). The squared form is the "off" form; a robust form is a bound on one moment and belongs to a dilute level.
- **Principle repairs (CCEG3), binding on every slot:** the permanence-floor row gets levels that span the gap law (for example none, 1 per week, 1 per day, 1 per hour), none chosen; "neutral at off" columns say where a forgetting-rate head can see the present moment (H1); hold is its own bit in every file (H3); a structural guard broader than "off" is labelled broader; overlay levels are scale-free.
- **K4:** word clause at factor 1; (iii)'s two labelled forms, neither chosen; shares (0.4, 0.2, 0.4) in every file.
- **Harness:** EG6's pending cells are stale and its budget 20–30 GPU-hours low; EH6 re-tabulates from the files as written.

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
| EH1-*.md | deepens EG1 | **The code base v3, frozen.** B = 𝐀diag(Σ̄)𝐀ᵀ in fp64 at J > 2 with its new test (CCEG1 EG1-S1, CCEG2 S1) and T26′'s tolerance; the birth context c_w stored in each ring record by default, every key and weight logit recomputed at closing (CCEG2 S2, H1); trackers as state with reset and parity tests (CCEG2 H2), hold's tracker over unheld entries (CCEG3); per-row J_eff dispatch and the LU timing plan; one `td_evidence` with φ^TD and EG3-C's forms as the hosted td-C, with EG3's tests renumbered (CCEG1 m2, CCEG2); EG4's vol lines behind the interface; vol × td supported; `hold_stat = certainty` in C; the G5 column with H1; u from harness v6/v7. |
| EH2-*.md | deepens EG2 | **Causes, numerically safe and scale-free.** The log-posterior table (CCEG1 EG2-S1); the nesting test exact (bypass the table when the likelihood is off, or an fp32 table) (CCEG2 S1); overlay scale-free, α = A_rel·(N + 1), erase labelled a construction and overlay a level (CCEG3); likelihood tempered by w_i; `ctx_at = last` at the gate and the refiling log; the far-bin comparison reported from the L = 1,200 run with checkpoints every 10; the α head's gradient per `cause_birth` level; written against EH1's interfaces. |
| EH3-*.md | new join (EG2 × EG3) | **Causes of discounted futures.** One cause per moment by construction under TD, in three lines (CCEG1 join 5, CCEG3 join 2); its nesting arms (EG2 with `target = lived`; EG3-C with one cause per slot); the calibrated surprise of EH4; `cause_birth` levels as in EH2; harness entry through the template; budget as an arm of EG1's code base. |
| EH4-*.md | deepens EG3 | **TD on the lived part.** The fresh-part statistic z_f with its test on switching keys (CCEG1 EG3-S1); B at a lower envelope; the key route shown in the size-and-persistence column with an invariance diagnostic (CCEG3); the `seek.forecast` guard labelled broader than "off"; K4 shares (0.4, 0.2, 0.4); EG3-A (changeability on TD) with the level-consistent bracket; the band in the C pair by default and the V pair by trigger; the carry metric handed to the harness. |
| EH5-*.md | deepens EG4 + EG5 | **Changeability and precision, consistent at every level.** One file, two sections. EG4: the level-consistent bracket c(level) (CCEG1 EG4-S1), the squared form at "off" and log1p only at dilute levels (CCEG3), far bins trained via the stored birth context with the key-only extended ring for τ (CCEG2), both seats in τ, hold its own bit. EG5: the moment-matched (forward-KL) arm `kdn_fwd`, equal to EF1-C's certainty line at J = 1 (CCEG1 EG5-S1); the corrected stationary gains (μβ/n*); a choice rule that can choose (significant flips only, pre-registered cell counts and minimum detectable differences; null at every level → KDN; level-dependent → keep both) (CCEG2, CCEG3); γ̄ overriding only key-flagged entries. |
| EH6-*.md | specification | **Harness v7.** Re-tabulated from EG1–EG5 **as written** and from EH1–EH5's briefs as pending; the running-percentile tracker specification; input layouts reconciled per entrant; EG3's carry metric; the centre column for squared statistics; `td_evidence` bound; the cause × td entrant through the template; one `OperatorRows` class; the permanence-floor row with levels spanning the gap law and the fact that the prior pull on means acts on the same rate (CCEG3); one hold layout; EG5's choice-rule repair as a harness rule for any arm choice; budget and run order re-priced from the files with the cut order, for the picks (EG1, EG2 inside EG1, EG3-C, EG5). Exempt from the three-equation rule; decides no switch. |

Every designer works independently; the critics reconcile them.

## Critique (three critics, each reviewing every design)

| Critic | Angle | Reviews |
|---|---|---|
| CCEH1 | mathematics and depth: equations re-derived on one token footing, identities and nestings checked (the fp64 build of B, the log-posterior carry, the causes × TD join, the fresh-part statistic, the level-consistent bracket, the moment-matched precision arm); expressivity against attention, SSMs, linear attention and fast weights, gated cells, memory networks, Kalman/Bayesian fast weights, latent-cause and changepoint models, volatility filters, TD and successor models; originality | EH1–EH6 |
| CCEH2 | trainability and implementability: whether EH1 can be coded directly with the store on and every hosted setting; shapes, gradient flow, stability over chained sessions and day-long gaps, memory and GPU-hours on one 24 GB GPU, live parity; whether EH6 is sufficient, fair and consistent with the files as written | EH1–EH6 |
| CCEH3 | the goal and principles: learned versus derived, named situations or categories, breadth, fit to brief.md's Principles, provenance; G1–G5 and H1–H3 in every file; the standing checklist (K4 with the corrected word clause and (iii)'s labelled forms, ϑ_N, `own.time` and `mourn.drains`, what `partner_drain` acts on, the singular evening at every level and the keep-criterion, erasing or overlaying and `cause_birth`, `seek.forecast` and its guard, the permanence floor and the prior pull, nothing decided, no fixed Claude text); whether EH6's table represents every switch faithfully | EH1–EH6 |

Each critic:
- **first checks each design's equation count, and whether it got longer or shorter than its EG parent** (EH3: against the shorter of EG2 and EG3-C);
- gives the strongest form of each design first;
- pairs every objection with a repair;
- calls a design out only if no repair keeps it short, learned and unnamed;
- names ONE most promising design and ONE boldest;
- says which designs can be joined or are special cases of each other (a join must also be at most three equations);
- proposes which 2–3 designs (from all rounds since EA) should go forward to training on the home desktop, and slots for the next round, EI (a **widening** round: at least half its designers start from new fields or viewpoints; if EI starts after 2026-12-23 03:00 KST it has 2 designers and 1 critic — propose both a 6-designer and a 2-designer version, and name the new fields).

Nothing is averaged. No experiments are run in this round.
