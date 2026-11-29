# van de Leemput et al. 2014: critical slowing down as early warning for the onset and termination of depression (with the Bos & De Jonge critique and the reply)

van de Leemput, I. A., Wichers, M., … Scheffer, M. (2014) (full author list not checked). *PNAS* 111(1):87–92. doi:10.1073/pnas.1312114110. PMC3890822.

Bos, E. H. & De Jonge, P. (2014). "'Critical slowing down in depression' is a great idea that still needs empirical proof." *PNAS* 111(10):E878. doi:10.1073/pnas.1323672111. PMC3956175.

Wichers, M., Borsboom, D., Tuerlinckx, F., Kuppens, P., Viechtbauer, W., van de Leemput, I. A., Kendler, K. S. & Scheffer, M. (2014). "Reply to Bos and De Jonge: Between-subject data do provide first empirical support for critical slowing down in depression." *PNAS* 111(10):E879. doi:10.1073/pnas.1323835111. PMC3956158.

**What I read (2026-11-29):** the PMC full text of the article (via a fetch tool returning structured summaries; equations are images in PMC and were not recoverable), and both letters in full. **Not read:** the SI (Tables S1–S4 with the odds ratios and coefficients, the 20-variable network model, the coefficient-of-variation analysis). The main text reports effects as significance thresholds and figures, so I have no effect sizes.

## Design
- **General population:** female twins from the East Flanders Prospective Twin Survey, 535 analysed (of 621). ESM: a beep at a random moment in each of ten 90-min blocks, 07:30–22:30, on 5–6 consecutive days (≤ 50–60 samples per person). Cheerful, content, anxious, sad, 7-point scales. Depression: SCL-90-R at baseline and four follow-ups ≈ 3 months apart; 13.5 % moved from normal to a DSM-IV MDD diagnosis.
- **Patients:** 93 depressed patients (of 118) from two treatment trials; ESM at baseline; recovery = HDRS-17 decrease at 6–8 weeks, analysed in tertiles.
- **Indicators:** within-person lag-1 autoregression (inertia), SD, and between-emotion correlations; multilevel models (AR slope × follow-up score; tertile comparisons with Wald tests). Person-mean centring (per the reply).
- **Model:** a 4-emotion stochastic Lotka–Volterra-type system (same-valence emotions promote each other, opposite-valence compete), r1 = r2 = 1, r3 = r4 from 0.5 (low stress) to 1.5 (high stress), multiplicative noise σ = 0.15, μ = 1; it "has two alternative stable states over a range of conditions."

## Results (as reported in the main text)
- Autocorrelation and variance were "higher in individuals with upcoming transitions": strongest for negative emotions in the general population (onset) and for positive emotions in patients (recovery). Correlations between emotions were "consistently stronger" in those about to transition, which the authors call possibly "our most robust indicator."
- Numbers: in Fig. 2 and SI only. The text states P < 0.05 thresholds.
- Authors' own scope: the evidence "does not imply that all persons would have such tipping points"; findings "support the view that the mood system may have tipping points." **Hysteresis is not mentioned.** Bistability is a property of the illustrative model, not shown in data.

## The critique and the reply
- **Bos & De Jonge:** the claim is within-person (each individual approaching a tipping point slows down), but the evidence is between-person; "the indicators of critical slowing down were not measured repeatedly within individuals"; multilevel autocorrelation can absorb mean-level differences; variance tracks the mean under floor and ceiling effects; the "transitions" may be gradual. Reports no new numbers.
- **Reply:** person-mean centring separates the levels; coefficient of variation still predicts depression after correcting for the mean (SI); they concede "we cannot exclude the possibility that individual transitions may have been gradual or minimal" and that within-person time series through a transition are needed.

## What it implies for an event-driven affective state
- **Hysteresis in human mood is not shown here.** What is shown is that people with more inertia, more variance and more coupling between emotions in one week are more likely to change clinical state over the following months. That is the signature a system near a fold bifurcation would give, but also the signature of a system that is simply more labile or more negative. Bistability and hysteresis remain hypotheses.
- **The time scales are clinical:** states that last weeks to months, sampled at 90 min for a week. Nothing here concerns minutes of conversation.
- **What would be needed to claim switch-and-hold:** within-person series crossing a transition, and a demonstrated asymmetry between the stress level that pushes someone in and the level that lets them out. The paper does not provide either; Hosenfeld et al. 2015 (hosenfeld-2015-depression-bimodality.md) say explicitly that hysteresis has not been demonstrated.
- **If a model includes a bistable mood, it is a model of depression's lock-in,** not of healthy conversational affect.

## Limits
- Between-person inference; short ESM windows; four emotions; follow-up gaps of months; numbers in SI unread.

## Relation to repo notes
- fan-2018-affect-labeling-minute-dynamics.md shares authors (van de Leemput, Scheffer) and the same dynamical-systems reading, at minutes rather than months.
- scherer-2009-component-process-emergence.md predicts hysteresis (cusp for anger); emotion-elements-synthesis.md row 4 notes that only Scherer commits to hysteresis. This paper is the strongest human-mood support for multistability in the repo, and it is indirect.
- jung-2020-pcd-persistence-network.md cites hysteresis in mouse aggression (Lee et al. 2014); revay-2023 and scherer-2022 notes say contraction forbids hysteresis. The human evidence here does not settle whether the engine needs a non-contracting core.
- kuppens-2010-emotional-inertia.md: inertia is the main indicator used here.

## Verdict
Watch: suggestive, between-person evidence that clinical mood transitions are preceded by slowing and coupling, consistent with tipping points; no demonstration of hysteresis, at clinical time scales only. Not a basis for switch-and-hold in a conversational core.
