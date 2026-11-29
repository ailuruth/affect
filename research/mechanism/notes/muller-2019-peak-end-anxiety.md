# Müller et al. 2019: a peak-end memory bias in anxiety (an experimental end manipulation)

Müller, U. W. D., Witteman, C. L. M., Spijker, J. & Alpers, G. W. (2019). "All's bad that ends bad: There is a peak-end memory bias in anxiety." *Frontiers in Psychology* 10:1272. doi:10.3389/fpsyg.2019.01272. PMC6582762.

**What I read (2026-11-29):** the PMC full text (abstract, introduction, methods, results, discussion), through a fetch tool that returns structured summaries and the short quotes I asked for, not the page verbatim. Figures by caption only. Reference list not read.

**Why this source and not the originals.** The brief named Kahneman, Fredrickson, Schreiber & Redelmeier 1993 (*Psychological Science* 4:401–405, "When more pain is preferred to less: adding a better end") and Redelmeier & Kahneman 1996 (*Pain* 66:3–8). Neither was reachable: both are closed at the publisher (Semantic Scholar lists them CLOSED), and the open copies found by search sit on hosts outside this session's network (ius.uzh.ch, mrbartonmaths.com, yorkspace.library.yorku.ca for Redelmeier, Katz & Kahneman 2003). The Alaybek et al. 2022 meta-analysis (*OBHDP* 170:104149) is closed (ScienceDirect 403). **None of these is cited here for any number.** This study is the cleanest open experimental test of the same manipulation ("add a milder end"): same peak, longer exposure, milder ending.

## Design
- **Manipulation (between subjects, random assignment):** an episode of the horror film *The Strangers* either cut right after its peak-anxiety segment (10 min 28 s) or extended by about 3 min of *moderate* anxiety after the peak (13 min 28 s). The extended version contains strictly more anxiety-provoking material and the same peak.
- **Sample:** 64 female students (32 per arm), mean age 22.1.
- **Measures:** state anxiety (6-item STAI short form) right after the clip; then ≥ 20 min of filler (a 15-min nature documentary), then a single retrospective item, "how frightening was the sequence" (0–100). No real-time ratings (judged to disrupt induction); a separate pilot (n = 41) showed heart rate rising across the full sequence.

## Results
- State anxiety right after the clip: peak-end 17.7 (SD 2.60) vs moderate-end 15.5 (3.64); F(1,62) = 8.30, p = .005, η² = .118.
- Retrospective frightfulness after ≥ 20 min: peak-end 85.5 (11.98) vs moderate-end 74.7 (21.30); F(1,62) = 6.26, p = .015, η² = .092. Holds with trait anxiety as covariate (η² = .074) and with horror enjoyment as covariate (η² = .070; enjoyment itself η² = .20).
- No correlations of the retrospective rating with peak, end or mean anxiety were computed (no momentary data).

## What it implies for an event-driven affective state
- **Order matters, but the measured object is two things at once.** (1) The *current state* at the end differs (state anxiety is higher right after the peak ending, η² ≈ .12): this is plain recency, what any leaky integrator gives when the last input is the strongest. (2) The *remembered* evaluation 20 min later also differs (η² ≈ .09), in the direction of the end state. With no momentary record, the study cannot separate "memory reads the end" from "the higher end state persisted and coloured the later rating".
- **Effect size for a model to hit:** adding 3 min of milder material after a peak lowers the later global rating by about 11 points on 100 (≈ 0.6 SD of the pooled ratings). This is the human order effect to reproduce for an "end milder" sequence of a single affect.
- **Not commutativity in the algebraic sense.** The two arms are not permutations of the same events (one has an extra segment). What is shown is that adding a milder event at the end *lowers* the evaluation even though it adds negative content: evaluation is not additive (not monotone in total negative input). A state whose evaluation is a sum of event contributions cannot do this; a state that relaxes toward the last input can.
- **No hysteresis, no reset tested.**

## Limits
- One film, women students only, single-item retrospective measure, unequal durations by design; enjoyment of horror is a strong covariate and the ending may be reappraised. Lab, not conversation.

## Relation to repo notes
- berridge-2012-prediction-error-to-incentive-salience.md quotes Kahneman's four utilities: this study shows *remembered* utility departing from *experienced* utility, which is the distinction that note relies on.
- solomon-corbit-1974-opponent-process.md: an opponent b process would make the post-peak moderate segment feel milder still; nothing here tests that.
- fan-2018-affect-labeling-minute-dynamics.md: same caution about what a post-event rating measures (end state vs memory).

## Verdict
Adopt as the open experimental evidence that a milder ending lowers later global negative evaluation (η² ≈ .09, ~11/100 points), with the caveat that it does not separate end-state persistence from a memory rule. It says nothing about order effects within a conversation.
