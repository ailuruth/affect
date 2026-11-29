# Lim et al. 2020: rating short sequences of liked and disliked pictures — averaging wins, recency weights are mild

Lim, S., Yoon, S., Kwon, J., Kralik, J. D. & Jeong, J. (2020). "Retrospective evaluation of sequential events and the influence of preference-dependent working memory: A computational examination." *Frontiers in Computational Neuroscience* 14:65. doi:10.3389/fncom.2020.00065. PMC7516338.

**What I read (2026-11-29):** characters 0–100k of the 162k-character PMC text via a fetch tool returning structured summaries (two passes: overview, then task timing, model equations, Table 1 weights). Not read: the last 62k characters (later model fits, fitted discounting rates, part of the discussion). Its secondary description of the 1993 cold-water study ("50% more pain, 90 vs 60 s") is not used here.

## Design
- 66 male students, 3 days. Pictures of faces pre-rated for attractiveness (the "moment utilities").
- Sequence task: 4 pictures × 1.3 s each (96 trials), also a 7-picture version (36 trials), then "Evaluate your overall satisfaction of the four pictures" (1–9) and a position-memory probe. A continued version had 100 pictures with cumulative ratings every 8–13 pictures.
- Models: Average, Peak, End, Peak-End (½(max + last)), an order-dependent weighted mean (weights by position, fitted), simple exponential discounting, preference-dependent discounting, windowed variants.

## Results
- Length 4, correlation with ratings: Average r = .72, Peak .51, End .43; ordering Average > Peak-End > Peak > End (sign test p ≈ .001 for Average best).
- Fitted position weights (length 4): .233, .222, .267, .279. Recency favoured with a small primacy bump; the order-dependent model's r = .742 was **not** distinguishable from the plain average (.722; p = .18).
- Length 7: Average again best.
- 100-picture task: a windowed (recent-items) preference-dependent model r = .65 vs .46 without a window: for long streams, only a recent window is integrated.

## What it implies for an event-driven affective state
- **Order dependence at the seconds scale is small for short sequences:** the last item weighs ≈ 0.28 against ≈ 0.22–0.23 for the middle ones, i.e. a mild recency gradient on a near-uniform average. A linear recency-weighted sum reproduces it; nothing requires a non-linear or switching composition.
- **For long streams the summary forgets:** a finite window does better than integrating everything, which is what an exponentially leaky state gives.

## Limits
- Pictures rated for attractiveness are mild "liking" events, not felt emotional episodes; male students only; part of the paper unread.

## Relation to repo notes
- fan-2018-affect-labeling-minute-dynamics.md (exponential decay before and after a labelled event) and rutledge-2014-momentary-happiness-rpe.md (exponential forgetting of past outcomes) give the same leaky-sum picture at longer scales.

## Verdict
Adopt as a quantitative ceiling on seconds-scale order effects in evaluation: mild recency on an average; peak-end loses to the mean.
