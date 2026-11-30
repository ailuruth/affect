# Hand-off: the F22 diagnostic run (engine diagnosis, not a falsifier; for D162)

Handed off 2026-12-01. The analysis behind it is research/mechanism/analysis/f22-failure.md.

## Why

F22.seamless.v1 fired: the leftover slope is about 0.2–0.37 on all six channels. The scored run did not record whether the governor acted on the copy, so we cannot yet tell three explanations apart:
- **(i)** the governor never latched, or latched late, so only the ledger's proportional leak remained;
- **(ii)** it latched but could not attenuate;
- **(iii)** the specification's maximum over windows, lags and people sits above any guarantee.

## What to run

Choose **two people and one channel**: LD, the worst, plus one person near the median. Use the sealed run's own inputs and settings, and **do not re-score F22**. This is a diagnostic of the same inputs, so F22.seamless.v1 stays the record.

For each copy column, at each delay, log:
- **the governor:** `gov.first` (the time of the first latch), `gov.a` over time, `latched_key()`;
- **its evidence at the end:** n_eff, β̂ and its standard error;
- **the ledger:** hits on the copy columns, and the fraction of frames it changed.

Then three comparisons:
- **(1)** Rerun with `net="ledger_only"`. If the result matches the sealed run, the governor never acted.
- **(2)** Compute the F22 metric on `r_routes` alone (the counted routes' own slope), and on the output **from the first latch onward**.
- **(3)** Repeat with invalid frames **held** at their last valid value instead of 0, and with each source file's level jump removed at the joins. This tests whether the clip-and-join artefacts are what keep n_eff low.

## What it decides

| Finding | Design direction |
|---|---|
| The governor never latched, or latched late, and (3) raises n_eff | Real-signal estimator failure. The design direction is a structural route guard plus an always-on projection filter on the uncounted part (analysis §4), with the test realism of (3) |
| It latched early, but the output stays above c | An actuator failure. That needs a different analysis; report it back |
| The counted routes alone already sit near c | The specification is stricter than the net's guarantee. It goes to the operator as an F22 v2 question |

## Rules

- **Aggregates only:** times, gains and slopes. No frames go to git.
- **No change** to any threshold, ceiling or governor constant (D162).

## Where to write

research/mechanism/results/f22-diagnosis.md
