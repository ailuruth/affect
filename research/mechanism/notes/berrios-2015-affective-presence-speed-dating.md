# Berrios, Totterdell & Niven 2015: after 4-min speed dates, felt positive affect is 30 % actor, 15 % partner ("affective presence") and only ≈ 5 % relationship

Berrios, R., Totterdell, P. & Niven, K. (2015). "Why do you make us feel good? Correlates and interpersonal consequences of affective presence in speed-dating." *European Journal of Personality* 29(1):72–82 (online 2013). doi:10.1002/per.1944. PMC4342761.

**What I read (2026-11-29):** the whole PMC full text (introduction, method, SRM analysis, Table 1, correlates, mediation, discussion, limitations), converted from HTML. Not read: the cited Eisenkraft & Elfenbein (2010) original (*Psychological Science*), so its numbers below are as quoted here.

## Design
- **40 strangers** (20 women, 20 men; postgraduate-heavy) in 3 speed-dating groups (14, 14 and 12). Each person had **6–7 dates of 4 min**: **134 dates, 268 observations**.
- **Measure:** felt emotion with that partner, rated right after each date (enthusiastic, happy, bored reversed → positive affect, α = 0.81; stressed, relaxed and calm reversed → negative, α = 0.60).
- **Design and estimator:** an asymmetric (men × women) block. An indistinguishable-dyad model fitted better (ΔAIC 7.0 and 7.4), so it was treated as a symmetric block design. A cross-classified multilevel SRM with random actor, partner, dyad and group intercepts ("Kenny & Livi, 2009"). Power: about 80 % for a partner share of 0.3 with three groups of N = 12 (Lashley & Kenny 1998).

## Results (Table 1, shares of variance)
| Emotion | Actor | Partner | Relationship | Error |
|---|---|---|---|---|
| Positive affect (scale) | 30 %** | **15 %**** | **5 %** | 50 % |
| Enthusiastic | 32 %** | 10 %* | 4 % | 54 % |
| Happy | 37 %** | 8 %* | 2 % | 53 % |
| Bored (reversed) | 9 %* | 18 %** | 0 % | 73 % |
| Negative affect (scale) | 37 %** | 0 % | 1 % | 62 % |
| Stressed | 29 %** | 0 % | 2 %* | 69 % |

- Within-dyad agreement of the two partners' reports: ICC = 0.58 (positive), 0.33 (negative).
- Positive affective presence (the partner effect) predicted the partner's wish to meet again: b = 1.15; about +29 % probability of a "yes".
- Positive affective presence correlated with the partner's own emotion regulation, expressivity, attachment, agreeableness and extraversion.
- As quoted from Eisenkraft & Elfenbein (2010), MBA work groups after a month: affective presence explained 23 % of others' negative and 10 % of others' positive feelings.

**How the relationship/error split was obtained is not stated** in what I read. There is one rating set per directed dyad, and the multilevel model has a dyad intercept. My reading is that "relationship" may be only the part shared by both members of the dyad, with the rest in "error". So the 5 % is not a clean, replication-based relationship variance, and relationship + error (50–73 %) is the safe upper bound.

## What it implies for the spec
- **How fast a dyad-specific component appears among strangers is unclear for felt affect after 4 min.**
  - Actor and partner effects are present at once (30 % and 15 % for positive affect).
  - The separately estimated relationship term is small (≈ 0–5 %).
  - This contrasts with the large within-occasion relationship shares for expressed behaviour (Hubbard 38–62 % for happy; Kluger & Malloy about 33 % for questions; Wood 39 % for laughter plus error).
  - Given the uncertain split, the most defensible reading is: **partner effects on positive affect arise within minutes; a dyad-specific component beyond them is not established at 4 min** in this study.
- **For the stranger stratum (Q1a and Q1b, formation within a session):**
  - The literature supports a non-zero partner effect for positive states (affective presence). The spec's X group is the place to find it, and it is removed from Rel by design.
  - It gives no assurance that a *relationship* component exists among strangers in the first minutes. This is consistent with the author's predicted "lower in strangers", and with Q1 nulls being an informative outcome rather than a failure.
- **Partner effects for positive states differ by measure.** Felt positive affect: 15 % partner. Observed smile or laugh expression: about 0–4 % partner (Hubbard, Wood). A face-based target may show an even smaller partner effect than felt affect would.

## Limits
- Self-reported affect, not expression.
- Only 40 people and 3 groups.
- Romantic context.
- Relationship/error split method unclear.
- One occasion per dyad.

## Relation to repo notes
- [kluger-malloy-2019-question-asking-srm.md](kluger-malloy-2019-question-asking-srm.md): the same 4-min speed-date format, for a behaviour.
- [will-2017-self-esteem-social-prediction-errors.md](will-2017-self-esteem-social-prediction-errors.md): per-partner expectations learned slowly (η ≈ 0.04 per trial), which would make dyad-specific affect slow to form.
