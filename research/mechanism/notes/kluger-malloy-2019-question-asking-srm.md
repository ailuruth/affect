# Kluger & Malloy 2019: question asking in 4-min speed dates, SRM with latent indicators: actor ≈ 31–34 %, partner ≈ 13–18 %, relationship ≈ 29–39 %, error ≈ 15–22 %

Kluger, A. N. & Malloy, T. E. (2019). "Question asking as a dyadic behavior." *Journal of Personality and Social Psychology* 117(6):1127–1138. doi:10.1037/pspi0000156. PMC6857721 (author manuscript).

**What I read (2026-11-29):** the PMC author manuscript, converted from HTML: introduction, method, analyses, results text, Tables 1–2 extracted cell by cell (Table 0 is the bivariate correlation table), discussion. Skimmed rather than read line by line: Tables 3–6 (other question constructs and second-date offers), the later discussion on listening. Not read: the Huang et al. (2017) original.

## Design
- A reanalysis of Huang et al.'s (2017) Study 3 speed-dating data: **110 people in 3 sessions**, each with **15–19 four-minute dates**. An **asymmetric block design** (men × women; no same-sex dates).
- **Measure:** questions detected automatically in the recorded dialogue (a turn containing a question mark). **1,961 dyadic scores.**
- **Replicates:** a latent question-asking variable with **two indicators**, the number of questions and the proportion of turns with a question (rescaled). "error variance can be separated from relationship variance when more than one measure is available. Otherwise, the error variance reflects both random error and relationship variance."
- **Estimators:**
  - BLOCKO (Kenny's ANOVA program for block designs). It needs equal block sizes, so missing cells were mean-imputed and people randomly dropped to 16 × 16 per session.
  - Multilevel SRM in SPSS (Ackerman et al. 2015) on the complete data; it took up to 3 days to converge.
  - The two gave identical results on the equal-size data.

## Results (standardised shares)
| Construct | Gender | Actor | Partner | Relationship | Error |
|---|---|---|---|---|---|
| Number / rate of questions (Table 1) | Male | .32 | .18 | .32 | .17 |
| | Female | .31 | .15 | .39 | .15 |
| Follow-up questions (Table 2) | Male | .34 | .15 | .29 | .22 |
| | Female | .31 | .13 | .34 | .22 |

- Equal-group subsample: male actor .38, partner .11, relationship .29.
- Across constructs: "actor and relationship effects accounted for roughly 1/3 of the variance, and … partner effects accounted for about 15%".
- Generalized reciprocity was negative (male −.60, female −.37): people who ask many questions are asked few. Dyadic reciprocity was also negative (−.12): within a date, one asks and the other answers.
- The authors overturn Huang et al.'s "trait-level" reading: a third of the variance is the specific date.
- For the second-date decision, most variance is relationship + error (not separable for a single binary measure).

## What it implies for the spec
- **A T-typed (words and turns) behaviour among strangers in a single 4-min encounter already shows about a third relationship variance** after measurement error is removed.
  - The partner share (≈ 15 %) is far larger than for smiling or laughter (Wood: 4 %; Hubbard: ≈ 0 for happy).
  - Turn-structure behaviours are, by nature, co-produced (if one asks, the other answers). For the spec's latency unit (readout L), expect clearly non-zero partner and relationship terms, consistent with the author's prediction "L clearly positive".
- **The replication is again within the occasion.**
  - The two indicators are two summaries of the same 4-min date, so "relationship" here is **dyad × occasion**.
  - With one date per pair, a stable relationship cannot be separated from that date's topic and state.
  - The spec's S group, the same pair in another prompt, is the across-occasion test this literature lacks.
- **Estimators for block designs.**
  - ANOVA SRM programs need balanced blocks and drop or impute data. Multilevel SRM handles unbalanced designs but is slow and limited (no bivariate model).
  - For the Seamless network (sparse, unbalanced, people in several sessions), the multilevel or ML route is the applicable one. The spec's pair-pair moment estimator is a third, non-standard route and needs its gate G2 (planted-effect recovery) precisely because no published validation covers it.

## Limits
- Automatic question detection from transcripts.
- Romantic context.
- Indicator error is only error between two summaries of the same count stream: it probably understates error.
- Asymmetric block design pooled by gender.
- I did not read Tables 3–6 cell by cell.

## Relation to repo notes
- [wood-2022-laughter-round-robin.md](wood-2022-laughter-round-robin.md) and [hubbard-2023-children-emotion-expression-srm.md](hubbard-2023-children-emotion-expression-srm.md): the nonverbal comparisons. Positive expressions have far smaller partner shares than this turn behaviour.
- [berrios-2015-affective-presence-speed-dating.md](berrios-2015-affective-presence-speed-dating.md): the same 4-min speed-dating format, for felt emotion.
