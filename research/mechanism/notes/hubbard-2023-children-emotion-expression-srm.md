# Hubbard et al. 2023: observed emotion expression among unfamiliar children, SRM with error separated by split halves; "happy" is 20–44 % actor, ≈ 0 % partner, 38–62 % relationship

Hubbard, J. A., Moore, C. C., Zajac, L., Marano, E., Bookhout, M. K. & Dozier, M. (2023/2024). "The importance of both individual differences and dyadic processes in children's emotion expression." *Applied Developmental Science* 28(2):193–206 (online 2023). doi:10.1080/10888691.2022.2163247. PMC11029069 (author manuscript).

**What I read (2026-11-29):** the whole PMC author manuscript (introduction, method, results with Tables 1–4, discussion, limitations, the reference list's first half), converted from HTML. Not read: the supplements (CPS-subgroup analyses, coding cues, gender analyses) and the OSF data.

## Design
- **202 nine-year-olds** (55 % boys) in **52 same-sex playgroups of 4 unfamiliar children**: 46 of 4, 6 of 3, with a fourth "child" imputed (Bond & Malloy 2018) because the ANOVA SRM needs at least 4 per group (Kenny & La Voie 1984, as cited).
- **Round robin of dyads:** each child met each of 3 partners (AB/CD, then AC/BD, then AD/BC). Each dyad did **two 5-min tasks**: a frustration task (searching for an object that is not there) and a cooperative planning task.
- **Coding:** every second, the child's dominant emotion (happy, sad, angry, anxious, neutral), D.O.T.S. system, from face, voice and body. Different coders for the two members. κ = 0.83 overall (happy 0.80).
- **Replicates (the key design point):** each 5-min task was cut into ten 30-s intervals and averaged into **two indicators, odd and even intervals**. Each emotion × task is a latent variable with two indicators (loadings 0.74–0.87). This is what lets **relationship variance be separated from error**. Probit-transformed percentages. SOREMO (Kenny's ANOVA program), with Kenny's advice.

## Results (Table 2: shares of variance)
| Task | Emotion | Actor | Partner | Relationship | Error | Dyadic reciprocity |
|---|---|---|---|---|---|---|
| Frustration | Happy | .20** | .00 | **.62*** | .18 | .66*** |
| Frustration | Sad | .38** | .31* | .11*** | .20 | .33* |
| Frustration | Angry | .19* | .08 | .50*** | .23 | .67*** |
| Frustration | Anxious | .27** | .20* | .34*** | .19 | .31 |
| Frustration | Neutral | .22** | .00 | .60*** | .18 | .71*** |
| Planning | Happy | .44*** | .01 | **.38*** | .17 | .67*** |
| Planning | Sad | .39* | .39* | .06** | .16 | .54 |
| Planning | Angry | .35** | .34* | .13*** | .18 | .49* |
| Planning | Anxious | .31** | .27* | .27*** | .15 | .39* |
| Planning | Neutral | .41*** | .02 | .40*** | .17 | .59*** |

- Actor variance was significant for all 10 variables (19–44 %). Partner variance was significant for 5 of 10 (sad, anxious, planning-angry; 20–39 %). Relationship variance was significant for all 10 (6–62 %). Error was 15–23 %.
- **Positive and neutral expression:** partner ≈ 0, relationship large, dyadic reciprocity strong (0.59–0.71).
- **Negative expressions** (sad, anxious) carry partner effects of 20–39 %.
- Stable-construct variance (reliability) was 0.76–0.84.
- Secondary, not read by me: the introduction reports that Ross & Lollis (1989), observing unfamiliar toddlers over 18 forty-minute sessions, found actor and partner effects consistent throughout but **relationship effects that "emerged gradually over time"**. Cited here as Hubbard et al.'s summary only.

## What it implies for the spec
- **This is the closest published decomposition to the spec's smile group:** observed facial and vocal expression of happiness in dyads of strangers, with error removed.
  - For "happy" the expected shares are actor 20–44 %, partner ≈ 0–1 %, relationship 38–62 % of interaction-level variance.
  - The partner term should be near zero for smiles. The spec's X group (another listener, same speaker) should be ≈ 0 for the smile group, and possibly non-zero for brow and lid groups if these index negative states.
- **The relationship here is dyad × occasion, not stable partner specificity.**
  - The two indicators are odd and even 30-s halves of the *same* 5-min task. They remove measurement error, but not the dyad's shared momentary state, topic or mood in that task.
  - So 38–62 % is the analogue of the spec's **W group** (same interaction, apart in time), not of its S group.
  - Each dyad did two different tasks, which could have served as an across-occasion replication. The authors analysed the tasks separately, and the SRM software did not allow testing task differences (their limitation 3).
  - The spec's S-group design (another interaction, another prompt, same pair) is a stronger replication than this published standard, and it is the right one for "partner-specific beyond the moment".
- **Reciprocity dominates the dyad term.** Dyadic reciprocity of 0.66 for happy means that when one child is unusually happy with a partner, so is the partner. The spec residualises the listener's target on the speaker's concurrent face and both people's laughs, removing this mutual component. The relationship share left after that is not reported anywhere I read.
- **The literature's split-half method is a cheap extra readout.** The spec could report, on interaction-level means of each channel group, an SRM decomposition with odd/even-window indicators (actor, partner, relationship-within-interaction, error). That gives a number directly comparable to this table, beside the spec's own per-window ICCs.

## Limits
- Children aged 9, a sample largely from Child Protective Services referrals, lab tasks with fixed order (not counterbalanced).
- Human coding of 5 categories, not AU intensities.
- ANOVA SRM with imputed group members.
- Analysed per task; no test of familiarity.

## Relation to repo notes
- [wood-2022-laughter-round-robin.md](wood-2022-laughter-round-robin.md): the same actor-dominant, partner-near-zero pattern for laughter in adult strangers.
- [sosa-hernandez-2026-new-peer-affect-one-with-many.md](sosa-hernandez-2026-new-peer-affect-one-with-many.md): a one-with-many design in toddlers; relationship(+error) is the largest component.
- [pillinger-2023-dynamic-social-relations-model.md](pillinger-2023-dynamic-social-relations-model.md): within-occasion repeated measures separate error but leave dyad × occasion.
