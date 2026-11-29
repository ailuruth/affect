# Neubauer et al. 2019: end-of-day affect is the day's mean, slightly pulled toward the peak and the last moment

Neubauer, A. B., Scott, S. B., Sliwinski, M. J. & Smyth, J. M. (2020; online 2019). "How was your day? Convergence of aggregated momentary and retrospective end-of-day affect ratings across the adult life span." *Journal of Personality and Social Psychology* 119(1):185–203. doi:10.1037/pspp0000248. PMC6842033 (author manuscript).

**What I read (2026-11-29):** the PMC author manuscript in two passes (characters 0–100k and 100k–161k), via a fetch tool returning structured summaries: samples, measures, all model tables for mean/peak/last, pseudo-R² table, age moderation, general discussion, strengths and limitations. The summary flagged that some table asterisks disagree with the reported SEs; significance is taken from the text.

## Design
- **Study 1:** N = 242, ages 25–65, Bronx NY; 14 days; 5 prompts/day, 2–3 h apart; evening report ("How ___ did you feel today?"); 9 adjectives (5 NA, 4 PA), 0–100.
- **Study 2:** N = 175, ages 20–79, Syracuse NY; three 7-day bursts about 9 months apart; 5 random prompts/day; evening report within 30 min of bed; 8 adjectives, 1–7.
- Per day: mean of momentary ratings, peak (highest), last (final prompt). Multilevel models, predictors person-mean centred, pseudo-R² for within-person variance.

## Results
- **End-of-day NA** (coefficients, SE): S1 mean 0.58 (0.07), peak 0.08 (0.04), last 0.18 (0.03); S2 mean 0.69 (0.06), peak 0.077 (0.031, p = .012), last 0.158 (0.028, p < .001).
- **End-of-day PA:** S1 mean 0.61, peak 0.00, last 0.20; S2 mean 0.85, peak −0.01 (p = .72), last 0.03 (p = .19). Peak PA mattered only in the oldest group (66–79; b = 0.29).
- **Unique within-person variance:** peak 0.2–0.3 % (NA), < 0.1 % (PA); last 1.4–1.6 % (NA), 0.1–2.4 % (PA); the mean alone explains 35–44 %. Authors: increments "under 3 %" above the mean.
- **Memory–experience gap:** retrospective NA exceeds the momentary mean by about 3 points on 100 (S1), shrinking with age.
- Authors: retrospective reports "might be slightly biased towards peak and recent affect" but are "not heavily biased"; the recency effect may partly be state-dependent memory because the last prompt is closest to the evening report.

## What it implies for an event-driven affective state
- **In daily life the order effect on the day's summary is small and is mostly recency.** The last of five daily samples adds 1–2 % of within-person variance; the peak almost nothing. A model whose day-level readout is a slightly recency-weighted mean is faithful at this time scale; strong end- or peak-dominance would be unfaithful.
- **Negative affect is more order-sensitive than positive** (peak and last both matter for NA; for PA only last, in one study). If anything is asymmetric in composition, it is negative events weighting more.
- **Time scale.** Samples are 2–3 h apart, so this speaks to hour-to-day composition, not to seconds-to-minutes of talk.

## Limits
- Five samples per day can miss brief intense peaks; momentary prompts may rehearse memory; single-region US samples; self-report adjectives.

## Relation to repo notes
- fan-2018-affect-labeling-minute-dynamics.md works at minutes; this is the hour-day scale above it.
- butler-2011-temporal-interpersonal-emotion-systems.md (coupled-oscillator dyad models) and subaharan-explicit-state-dynamics.md (recovery and hysteresis metrics): a day-level test of any engine should compare its own retrospective summary against its momentary trace in this way.

## Verdict
Adopt as the best daily-life measurement of peak-end: real but small (< 3 % beyond the mean), mostly recency, stronger for negative affect. It is evidence against building strong order dependence into the state at the hour-day scale.
