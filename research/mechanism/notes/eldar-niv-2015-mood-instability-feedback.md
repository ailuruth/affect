# Eldar & Niv 2015: mood biases how the next rewards are perceived, a positive feedback that destabilises mood in some people

Eldar, E. & Niv, Y. (2015). "Interaction between emotional state and learning underlies mood instability." *Nature Communications* 6:6149. doi:10.1038/ncomms7149. PMC5338993. Corrigendum: PMC5216070 (not read; per the PMC page it concerns a Bayes-factor description and a figure).

**What I read (2026-11-29):** the PMC full text via a fetch tool returning structured summaries with numbers: design, both samples, mood and pupil results, test-game choice bias, model, fitting, fMRI, simulations, discussion. The critical-f expression is an image and was not recoverable.

## Design
- Three games of 42 trials each, choosing among slot machines (reward probabilities .2/.4/.6, 25 ¢). Between games 1 and 2, a wheel of fortune: a preset $7 win or loss (half each). Mood rated three times per game (manikin). Then a test game re-pairing machines learned before vs after the wheel, outcomes hidden.
- 56 participants (behavioural n = 30 analysed, fMRI n = 26/25). Mood instability: IPIP Hypomanic Personality Scale (HPS).

## Results
- Mood after the wheel: +0.38 ± 0.24 (win) vs −0.97 ± 0.16 (loss), t54 = 4.6; **the difference was gone by game 3** (P = .09), i.e. within ≈ 42 trials. Pupil +4.0 %.
- HPS × outcome on mood change F1,52 = 8.5 (P = .005; a trend when baseline mood is controlled).
- **Order effect on valuation:** high-HPS winners later preferred the machines learned *after* the win; high-HPS losers preferred those learned *before* the loss (F ≈ 4.1–4.2, P = .05 in each sample). Low-HPS participants showed no bias. Explicit probability estimates unbiased.
- Model: perceived reward = r·(1 + f·m), mood m a sigmoid of a running average of prediction errors. Fitted f correlated with HPS (r = .30); model mood vs reported mood r = .31 within person.
- fMRI: striatal reward response (game 2 − game 1) showed the same HPS × outcome pattern (F1,21 = 10.1); r = .43 between model mood bias and the striatal effect.
- **Simulation:** with constant reward, f ≤ 1 converges; **f ≥ 1.2 gives sustained bounded oscillations** of mood and value; the only fixed point is v = r, h = 0. No bistability or hysteresis reported. Simulations are in trials, not clock time; the authors relate them loosely to mood cycles over months.

## What it implies for an event-driven affective state
- **Mood makes composition order-dependent in a non-linear way:** an event's effect depends on the mood in which it arrives, because mood scales the perceived value of what follows. The same machine, learned in a good vs a bad mood, is later valued differently. This is a genuine state-dependent (multiplicative) update, not only recency.
- **The non-linearity found is oscillation, not switch-and-hold.** Strong mood–perception feedback produces cycles around one fixed point, not two stable states. A model that wants this behaviour needs a gain on the mood → perception loop, with a threshold near 1.
- **It is individual:** present in people with high hypomanic traits, absent in others; a fixed architecture would need a learnable gain.
- **Time scale:** the induced mood difference fades within ≈ 40 trials (minutes).

## Limits
- One mood-inducing event per person; small samples; HPS is a trait questionnaire, not a diagnosis; effects at P ≈ .05; a published correction not read.

## Relation to repo notes
- faul-labar-2023-mood-congruent-memory.md: mood-congruent encoding is the memory version of the same loop (mood biases what is taken in).
- rutledge-2014-momentary-happiness-rpe.md: same prediction-error currency, but Rutledge's model has no feedback from mood to perception; Eldar & Niv add it.
- fredrickson-2001-broaden-and-build.md: an upward-spiral claim of the same kind, in the positive direction.
- revay-2023-recurrent-equilibrium-networks.md / scherer-2022-dissipativity-iqc.md: a loop gain above 1 is exactly what contraction forbids; the human data say such gains exist only in some people and produce instability.

## Verdict
Adopt (as the evidence for a state-dependent, multiplicative update): mood changes the value of subsequent events, so order matters beyond recency; strong gain produces oscillation, not bistability. Treat the gain as a person-specific parameter with an instability threshold, not as a design goal.
