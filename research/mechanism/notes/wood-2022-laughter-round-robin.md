# Wood et al. 2022: laughter in stranger conversations is mostly actor (56 %), barely partner (4 %); relationship plus error 39 %

Wood, A., Templeton, E., Morrel, J., Schubert, F. & Wheatley, T. (2022). "Tendency to laugh is a stable trait: findings from a round-robin conversation study." *Philosophical Transactions of the Royal Society B* 377(1863):20210187. doi:10.1098/rstb.2021.0187. PMC9489291.

**What I read (2026-11-29):** the whole PMC full text (introduction, method, results with Tables 1–2, discussion, limitations), converted from HTML, after a first pass through a fetch tool's structured summary. Not read: the figshare supplement (survey, personality results), the OSF data and code, the figures (images). The Royal Society PDF returned 403.

## Design
- **66 undergraduates** in **6 same-gender round-robin groups of 11** (3 female, 3 male groups).
- Each person was scheduled for **10 conversations of 10 min, one with each group member**: free topic, face to face, audio and video. At most 3 conversations per day. **322 conversations** done (8 missed).
- **Strangers:** prior acquaintance 8.98 on a 0–100 scale (SD 20.55).
- **Measure:** the number of laughter bouts per person per conversation, from professional transcripts checked against video by assistants. Mean **8.88** (SD 7.53, range 0–45).
- **Analysis:** univariate and bivariate round-robin SRM, TripleR (ANOVA estimator), Lashley–Bond significance tests (estimated within each group of 11, then pooled).

## Results (Table 2)
| Component | Share of variance | t | p |
|---|---|---|---|
| Actor | **56.46 %** | 5.21 | < .001 |
| Partner | **4.11 %** | 2.89 | .003 |
| Relationship (with error) | **39.44 %** | 14.49 | < .001 |

- **Relationship and error cannot be separated:** "because we have only one conversation per dyad it is not possible to separate relationship effects from measurement error."
- **Dyadic reciprocity (relationship covariance) r = 0.381:** "People laugh more than their average if they are with a partner who is laughing more than their average."
- **Generalized reciprocity (actor–partner covariance) r = 0.784:** people who laugh more also draw more laughter.
- Bivariate:
  - laughter and enjoyment: actor–actor covariance −0.311 (p = .024). People who laughed more enjoyed conversations *less*; there was no within-dyad link.
  - laughter and perceived similarity: partner–partner covariance 0.440 (p = .028); intrapersonal relationship covariance 0.091 (p = .030).
- No single personality predictor survived Bonferroni (n = 66; minimum detectable f² = 0.18).

## What it implies for the spec
- **Expected shares for an expressive, smile-group behaviour among strangers (per-conversation counts):**
  - actor dominates (≈ 55 %);
  - partner is tiny (≈ 4 %);
  - the dyad-specific term is large (≈ 40 %), but it is an upper bound: it includes error, dyad × occasion state, topic and mutual reciprocity.
  - For the spec: G1 (actor > 0) should pass easily, C_X should be near zero, and any partner-specific effect lives in the relationship term.
- **Much of the dyad term is reciprocity, which the spec residualises away.** Partners laugh more together (r = 0.38 at the dyad level). The spec's P0\* includes laugh-onset indicators for both people, his concurrent face and echo terms. So the mutual co-laughter part is removed by design, and what remains of Rel should be a small fraction of the 39 %. Good: the spec measures specificity beyond local reciprocity. But the literature's large relationship share should not be read as a prediction for Rel_S.
- **Replication matters:** this study had no repeat of a dyad, so it cannot say whether the 39 % is a *stable* partner-specific tendency. Each Seamless pair does about 9 interactions per session, which is the replication this study lacked. The spec's S group (another interaction, another prompt) is what turns "relationship + error" into an estimable relationship component.
- **The time scale matches.** Ten-minute stranger conversations in a full round robin are close to the Seamless stranger sessions (about 30 min, a median of 9 prompts). Seamless naturalistic participants meet "up to 10" partners, but most likely fewer; Wood's design is the complete version.
- **A scale warning for the repo's laugh rates.** Wood counts 8.88 laughs per person per 10 min from transcripts checked against video. The Mac's movement-only detector finds about 2.3–2.5 laughs per conversation (about 208 s) (mac-m3-measured-dyad-facts.md). The two are not comparable without calibration.

## Limits
- Counts per conversation, not moment-level responses.
- Same-gender pairs, US undergraduates, one site.
- No acquaintance manipulation; partner familiarity was low throughout.
- ANOVA estimator with 6 groups.
- Relationship is confounded with error.

## Relation to repo notes
- [hubbard-2023-children-emotion-expression-srm.md](hubbard-2023-children-emotion-expression-srm.md): the same pattern for "happy" in children (partner ≈ 0, relationship large), with error separated within occasion.
- research/golland-2019-zygomatic-synchrony.md and research/hess-bourgeois-2010-you-smile-i-smile.md: smile and zygomatic coupling between strangers. In SRM terms these are dyad-level reciprocity, not partner or actor effects.
- [mac-m3-measured-dyad-facts.md](mac-m3-measured-dyad-facts.md): smile-group coupling (D129), laugh rates (D127).
