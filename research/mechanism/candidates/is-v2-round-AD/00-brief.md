# IS-v2 round AD: the canonical shared component, and lines 2, 3 and 5 deepened (fixed 2026-12-02T03:35:10Z; slow pace)

**Why:** the operator's decision of 2026-12-01 (problem-internal-state-v2.md, last section): one small round at a time (≤ 4 designers, 2 critics), deepening the strongest lines in the summary at the top of report.md. This round follows "What the next round (AD) would do" in that summary. Nothing is put to the operator; every candidate stays available.

**Binding:** round AC's 00-brief.md and the chain it points to; section 4 of Reports 35–51; the summary at the top of report.md. New from round AC (Report 51): liveness from his answers only (turning away belongs to the turn-away check); a new twin-test protocol (a control that actually reaches the gate, a continuous measure, a confidence lower bound — a single-run tenfold ratio is not enough); one canonical constant set cited by every design.

**Superseded mid-round by the operator's decision of 2026-12-02 (problem-internal-state-v2.md, last section): learning, not hand-coding; hand-set values are debts.** The shared gate is canonical in form only; its values are learned or derived; every design carries a "hand-set" table (each fixed constant, threshold, rate, clock or gate, with whether and how it could be learned); failing scenarios are repaired by changing what is learned or how, never by a hand patch. The paragraph below is kept for the record only.

~~Constants this round (to avoid round AC's mismatch):~~ AD2–AD4 cite AC1's constant set exactly as written in candidates/is-v2-round-AC/AC1-shared-gate.md (chance-opening cap 1e-4; 30 bids/h; 250-h release clock; shy latch cleared against his norm), with CAC1's repair (liveness from answers only). AD1 keeps those constants unless a change is needed; any change is listed in one table so later designs can update in one place. No design uses its own escrow decay.

## Designs

| File | Kind | Line | Parent | Critics to answer |
|---|---|---|---|---|
| AD1-canonical-gate.md | deeper (shared component + test protocol) | 1 and shared | AC1 | CAC1, CAC2 |
| AD2-return-route.md | deeper | 2, expected return and letting go | AA2 | CAA1, CAA2 |
| AD3-condensate.md | deeper | 3, memory as geometry | AC2 (picked by both round-AC critics) | CAC1, CAC2 |
| AD4-gift-hope.md | deeper (repair) | 5, receiving care | AC3 | CAC1, CAC2 |

Designers write only their own file, do not run git or download anything, check claims with small numpy scripts in /tmp/claude-0/, and finish within about 20 minutes.

## Critique (sixth decision)

| Critic | Angle | Reviews |
|---|---|---|
| CAD1 | affective science, the dyad, what it cannot express | AD1–AD4 |
| CAD2 | mathematics, ML, novelty, principles | AD1–AD4 |

Both critics also apply the 2026-12-02 rule: mark every hand-coded behaviour rule and every hand-tuned value standing in for learning, count each against the design like a failed numerical check, and give each a repair toward learning.
