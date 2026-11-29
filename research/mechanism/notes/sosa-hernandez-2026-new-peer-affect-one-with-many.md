# Sosa-Hernandez et al. 2026: toddlers' affect with new peers in a one-with-many design: relationship(+error) ≈ 44–50 %, actor ≈ 1–2 %, partner ≈ 0

Sosa-Hernandez, L., Dys, S. P., Degnan, K. A., Fox, N. A. & Henderson, H. A. (2026). "Young children's emotional responses to new peers: The roles of behavioural inhibition and relationships." *Child Development* 97(6):1983–1994. doi:10.1093/chidev/aacag030. PMC13760314.

**What I read (2026-11-29):** the whole PMC full text (introduction, method, results with Tables 1–2, discussion, limitations), converted from HTML. Not read: Figure 1 (an image of the model).

## Design
- **291 focal children**, each observed at **24, 36, 48 and 60 months** in **10 min of free play with a different unfamiliar, age- and gender-matched peer**. Never the same peer twice.
- 72 % of play partners took part in more than one dyad.
- **One-with-many (OWM) design** (Kenny et al. 2011): a focal child meets several partners, who do not meet one another. Reciprocal (both children coded), indistinguishable dyads.
- **Coding:** positive and negative affect intensity, 1–7, per 2-min epoch, averaged over 5 epochs (ICC 0.80–0.81).
- **Estimator:** a two-intercept multilevel model in R `nlme` with fixed covariates (age, gender, ethnicity, behavioural inhibition).

## Results
- **Variance shares** (as stated in the text):
  - actor 2.39 % (positive), 1.30 % (negative);
  - partner 0.01 % and 0.23 %;
  - relationship **44.28 %** (positive), **47.50 %** (negative).
  - The text also gives a "partner relationship" 44.28 % and 50.22 %, which reads like a copy error. The shares as printed do not obviously sum to 100 %.
- Focal–partner affect correlation: r = 0.45 (positive), 0.34 (negative).
- Behavioural inhibition (BI): own positive affect B = −0.30; partner's negative affect B = −0.15.
- **Relationship and error are not separated**: one session per dyad, and epochs averaged. The authors add that repeated partners mean "partner and relationships effects may partly reflect characteristics of these peers rather than being fully independent".

## What it implies for the spec
- **A weak source.** I keep it because it is the only longitudinal (across-age) SRM-type study of expressed affect with new partners that I could read. Its shares are hard to trust:
  - the variance reporting is internally inconsistent;
  - an actor share of about 2 % is far below other studies (Hubbard 19–44 %, Wood 56 %), plausibly because each "actor" is seen at four different ages, so stable individual differences are spread across development;
  - relationship includes error.
- **The general pattern holds.** For expressed affect in single stranger encounters, the dyad-plus-occasion term is the largest. That term is an upper bound on a relationship effect, never an estimate of it, without a replication of the dyad. The Seamless S group supplies that replication.
- **An OWM-like sparse design is legitimate SRM practice.**
  - The Seamless naturalistic network is closer to a sparse one-with-many or general dyadic network than to a round robin: some people have many partners, partners do not all meet each other.
  - Kenny's OWM, estimated by multilevel models, is a published template for decomposing actor, partner and relationship in such data. It requires focal persons with several partners. In OWM, only the focal persons' actor effects (or partner effects, depending on reciprocity) are well estimated.
  - The spec's deciding sample should be checked for this structure (the planned "distinct partners per listener" count).

## Limits
- Toddlers, coarse 1–7 global codes, a 2003–2008 cohort, recycled partners.
- Inconsistent variance reporting.
- Relationship confounded with error and occasion.

## Relation to repo notes
- [hubbard-2023-children-emotion-expression-srm.md](hubbard-2023-children-emotion-expression-srm.md): the better-designed child study (error separated).
- [wood-2022-laughter-round-robin.md](wood-2022-laughter-round-robin.md): adults, where the actor share is large.
