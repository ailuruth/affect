# Vanhasbroeck et al. 2022: stimulus-driven affective change — a nonlinear multistable model vs a linear one, with the inputs known

Vanhasbroeck, N., Loossens, T., Anarat, N., Ariens, S., Vanpaemel, W., Moors, A. & Tuerlinckx, F. (2022). "Stimulus-driven affective change: Evaluating computational models of affect dynamics in conjunction with input." *Affective Science* 3(3):559–576. doi:10.1007/s42761-022-00118-5. PMC9537408.

**What I read (2026-11-29):** characters 0–100k of the 117k-character PMC text via a fetch tool returning structured summaries: design, models, input functions, model selection, absolute fit, caveats. Not read: the last 17k characters (end of discussion, references).

## Why it matters
Earlier claims of nonlinearity in affect came from experience sampling with no record of what happened to people. This study fixes the inputs (a known sequence of wins and losses) and asks whether a nonlinear, potentially multistable model still beats a linear one once the inputs are in the model.

## Design
- N = 178 (Prolific; 46 % female, mean age 27). Probabilistic reward task: choose one of four doors; win or lose; **every participant saw the same fixed sequence of outcomes**. After each trial, positive and negative affect on a modified Evaluative Space Grid (0–1). Not preregistered.
- Models: the nonlinear **Affective Ising Model (AIM)**, a continuous-time diffusion on an affect surface that can have several attractors (L-shaped "canyons"), vs a linear **bounded Ornstein–Uhlenbeck (BOU)** with one attractor; each with 7 input functions (outcome, running total, both, none), 14 models.

## Results
- Models with stimulus input won for ≈ 99 % of participants; models without input were worst for ≈ 84 % (AIC) / 76 % (cross-validation).
- **AIM best for 54 % (AIC) / 51 % (cross-validation); BOU for the rest: the two are comparable overall.**
- Best input: outcome and running total together 69 %, outcome only 29 %, total only 2 %.
- Absolute fit: AIM covered the observed bimodality coefficient better (65 vs 53) and the PA–NA correlation better (76 vs 59); curvature equal (75 vs 75); both under-predicted R² (PA coverage AIM 34, BOU 46).
- Authors: "we found no evidence of affect-related nonlinearity for the other half"; "we were still unable to account for all possible stimulus-driven effects on affect"; single self-report measure; one outcome string for all.

## What it implies for an event-driven affective state
- **Inputs explain most of what looked like intrinsic dynamics.** Once the event sequence is in the model, a linear single-attractor process is as good as a multistable one for half of people. Intrinsic multistability is at best a property of some people, not of affect in general.
- **Two inputs, two time scales:** the immediate outcome and the accumulated total both drive affect; the state integrates over the session, not only the last event.
- **No hysteresis test:** a fixed outcome sequence cannot show path dependence (that needs the same events in different orders, or up and down sweeps).
- **Design lesson for the engine:** the right test of order dependence or hysteresis in a learned state is with controlled input sequences (permutations, up-down sweeps), which this study shows is feasible but did not do.

## Limits
- Monetary outcomes, minutes-long session, one grid measure; half the paper's conclusion depends on model-selection criteria with small differences.

## Relation to repo notes
- rutledge-2014-momentary-happiness-rpe.md: the same kind of task; Rutledge's linear filter fits; here a linear BOU is competitive with a nonlinear model.
- subaharan-explicit-state-dynamics.md: its "hysteresis area" metric would be meaningful only with the up-down sweep this study lacks.
- eldar-niv-2015-mood-instability-feedback.md: a different non-linearity (mood biasing perceived outcomes) that the AIM does not include.

## Verdict
Adopt as the evidence that, with inputs controlled, nonlinear multistable dynamics are needed for at most about half of people and not robustly; a linear input-driven state is the honest default. Hysteresis remains untested.
