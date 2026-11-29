# Strijbosch et al. 2019: the peak-end rule fails for a complex, heterogeneous experience

Strijbosch, W., Mitas, O., van Gisbergen, M., Doicaru, M., Gelissen, J. & Bastiaansen, M. (2019). "From experience to memory: On the robustness of the peak-and-end-rule for complex, heterogeneous experiences." *Frontiers in Psychology* 10:1705. doi:10.3389/fpsyg.2019.01705. PMC6668632.

**What I read (2026-11-29):** the PMC full text via a fetch tool returning structured summaries with numbers (methods, all regression results, discussion, limitations). Tables were read through the summary; the summary flagged that the paper's Bonferroni thresholds are stated inconsistently (α = .007 in text vs .006 in Table 6). Read as a counter-test to the peak-end rule because the originals (Kahneman et al. 1993; Redelmeier & Kahneman 1996) and the Alaybek et al. 2022 meta-analysis were not reachable (see muller-2019-peak-end-anxiety.md).

## Design
- 40 students watched *XSTNCE*, a 14-min VR film with positive and negative scenes (two cuts differing in one key scene; the manipulation had no effect, data pooled).
- No real-time ratings. After viewing, each participant retold the film; the retelling was segmented at "and then" conjunctions (mean 11 segments, mean 57 s each, range 1–373 s); each segment was rated for valence and arousal (9-point SAM); the participant then re-watched with the experimenter to time-stamp the segments. This reconstructs a per-person profile.
- Global valence and arousal were rated right after retelling and again about a week later (M 8.7 days).
- Predictors (each in a separate univariate regression): peak, trough, end, peak-end, trough-end, most-memorable moment, average, variance, slope.

## Results (R², Bonferroni-significant predictors only)
- Immediate global valence: peak .42, average .29, variance .24; end, peak-end, trough-end **not** significant.
- One-week global valence: average .46, memorable moment .36, peak-end .29, peak .24.
- Immediate global arousal: average .47, memorable moment .41, peak-end .27, end .24, peak .22.
- One-week global arousal: average .44, peak-end .44, peak .44, end .35.
- Global valence fell (5.88 → 5.08) and arousal rose (4.35 → 5.68) over the week.
- Authors: "the PE-rule cannot be generalized to ecologically more valid experiential episodes"; it "loses its predictive power when time elapses."

## What it implies for an event-driven affective state
- **For long, mixed sequences, a time-average of the episode predicts the global judgement as well as or better than peak and end.** An order-insensitive summary (the mean) is the best single predictor in 3 of 4 tests. The end alone never wins.
- **The global judgement itself drifts over a week** (valence down, arousal up) with no new events: what is remembered is not a frozen readout of the state at the end.
- **For the engine's state this means:** the order effect that peak-end describes is weak once an experience has many heterogeneous parts, which is what a conversation is. A state model is not required to reproduce strong end-dominance for long mixed episodes.

## Limits
- The "momentary" ratings are themselves retrospective reconstructions, so peak and end are remembered peak and end; N = 40; one film; univariate regressions only (no head-to-head model comparison).

## Relation to repo notes
- russell-2003-core-affect.md: global evaluation here is an attributed, remembered judgement about an Object (the film), not core affect; the two must be kept apart in any test.
- faul-labar-2023-mood-congruent-memory.md: the week-long drift of the global judgement is the kind of reconstruction that note warns about.

## Verdict
Adopt as the counterweight to peak-end: for complex mixed experiences the episode average predicts global evaluation best, and the end alone does not. Peak-end is a property of retrospective judgement of short homogeneous episodes, not a general law of how affective events compose.
