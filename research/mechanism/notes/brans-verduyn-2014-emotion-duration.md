# Brans & Verduyn 2014: how long negative emotions last, and what lengthens or shortens them

Brans, K. & Verduyn, P. (2014). "Intensity and duration of negative emotions: Comparing the role of appraisals and regulation strategies." *PLoS ONE* 9(3):e92410. doi:10.1371/journal.pone.0092410. PMC3966809.

**What I read (2026-11-29):** the PMC full text via a fetch tool returning structured summaries with all reported numbers (sample, measures, descriptive log durations, regression results, discussion, limitations).

**Context.** Read for time scales in place of Verduyn & Lavrijsen 2015 ("Which emotions last longest and why", *Motivation and Emotion*) and Kuppens & Verduyn 2017; the first is behind a Springer login and its open PDF is on a host outside this session's network, the second had no reachable copy. Neither is cited.

## Design
- 408 first-year students (mean age 18.9; 332 women). Questionnaire: recall a recent episode of anger, fear, disgust, guilt, sadness, shame (random order). Intensity (0–7). **Duration** in days/hours/minutes/seconds, ending when the emotion was "no longer felt for the first time" (sleep interruptions allowed). Ten appraisals and five regulation strategies (rumination, reflection, reappraisal, suppression, distraction), 0–7.
- Separate regressions per emotion on log duration (seconds).

## Results
- **Log-duration means (SD):** sadness 11.07 (2.38), anger 9.12 (2.32), guilt 9.00 (2.40), fear 8.15 (2.77), shame 7.78 (2.65), disgust 7.49 (2.61).
- **My conversion, assuming natural log** (the paper does not state the base; base 10 would give impossible values): geometric-mean durations **sadness ≈ 18 h, anger ≈ 2.5 h, guilt ≈ 2.3 h, fear ≈ 1 h, shame ≈ 40 min, disgust ≈ 30 min**. With SDs of ≈ 2.4–2.8 log units, the spread is wide: one SD is a factor of ≈ 10–16 either way, so episodes of the same emotion range from minutes to days.
- All predictors: median 33 % of duration variance; appraisals uniquely ≈ 7 %, regulation ≈ 5 %.
- **Event importance lengthens every emotion** (β ≈ .21–.38). **Rumination lengthens every emotion** (β ≈ .24–.47, controlling for overall regulation). **Reappraisal shortens** sadness, anger, guilt and shame; **distraction shortens** only shame and disgust; suppression shortens anger, fear, shame, disgust (after controlling for overall regulation).
- Authors: "emotion duration was equally well predicted by appraisals and regulation strategies."

## What it implies for an event-driven affective state
- **Episode time scales span about three orders of magnitude** (tens of minutes to a day) and depend on the kind of emotion; sadness lasts roughly 30× longer than disgust. A single decay constant cannot be faithful; nor can one per "emotion label" (the engine has none): the duration must emerge from what the event means (importance) and what the system does afterwards.
- **Duration is driven by re-entry:** rumination, i.e. the event re-entering processing, is the strongest lengthening factor. In state terms, episodes are prolonged by internally generated re-presentations of the event, not by a slow intrinsic constant. Sleep interruptions were allowed within an episode, so sleep is not a reliable reset in these reports.
- **Shortening factors are regulation operations**, not abrupt resets, and their effect differs by emotion.

## Limits
- Retrospective self-report of a single remembered episode; students, mostly women; negative emotions only; cross-sectional; two-thirds of variance unexplained; "duration" is a judgement about when a feeling stopped.

## Relation to repo notes
- kuppens-2010-emotional-inertia.md: ESM inertia gives τ ≈ 1 h for the momentary state; these episode durations (0.5–18 h) sit above it, consistent with re-entry sustaining states beyond their intrinsic decay.
- fan-2018-affect-labeling-minute-dynamics.md: minutes-scale decay of expressed valence after labelling.
- lipinska-2022-sleep-emotional-reactivity-meta-analysis.md: sleep does not depotentiate reactivity; here sadness episodes run through sleep.
- memory-replay-synthesis.md: rumination is the human analogue of replay that re-weights a hard moment.

## Verdict
Adopt for time scales: negative episodes last from ≈ 30 min (disgust) to ≈ 18 h (sadness) as geometric means, with ≈ 10-fold spread; importance and rumination lengthen them, reappraisal shortens them. Durations come from re-entry and appraisal, not from a fixed decay constant.
