# Nestler, Lüdtke & Robitzsch 2020: the Social Relations Model stated, and its estimators (ANOVA, ML, Bayesian)

Nestler, S., Lüdtke, O. & Robitzsch, A. (2020). "Maximum likelihood estimation of a social relations structural equation model." *Psychometrika* 85(4):870–889. doi:10.1007/s11336-020-09728-z. PMC8502151 (erratum: *Psychometrika* 86:842, 2021, not read).

**What I read (2026-11-29):** the whole PMC full text (abstract, SRM section, SR-SEM equations, ML derivation, both worked examples with Tables 1–2, the simulation with Table 3, discussion, appendices), converted from the PMC HTML. Not read: the OSF code and extra simulation results, the erratum.

**Why this source.** The brief asked for the SRM in a primary restatement by Kenny (Kenny 1994 book; Kenny & La Voie 1984, *Adv. Exp. Soc. Psychol.* 18; Back & Kenny 2010, *Soc. Personal. Psychol. Compass* 4:855–870; Kenny, Kashy & Cook 2006). **None of these was reachable**: Wiley (onlinelibrary.wiley.com) and ScienceDirect returned HTTP 403, davidakenny.net and the netlify copy of Back & Kenny 2010 are outside this session's network, Springer (Kenny & Malloy 1988, "Partner effects in social interaction", *J. Nonverbal Behav.* 12:34–57) redirects to a login host outside the network. They are **not cited for any result** here. Nestler et al. is the clearest open, peer-reviewed restatement of the univariate SRM by the group that wrote the current estimators; it cites Kenny 1994 and Kenny et al. 2006 for the model. The relationship-versus-error point is read in [pillinger-2023-dynamic-social-relations-model.md](pillinger-2023-dynamic-social-relations-model.md) and [kluger-malloy-2019-question-asking-srm.md](kluger-malloy-2019-question-asking-srm.md).

## The model (as stated, Eqs. 1–5)
- One round-robin score: y_ij = β + p_i + t_j + r_ij. β is the grand mean; p_i the perceiver (for behaviour: **actor**) effect of i; t_j the target (**partner**) effect of j; r_ij the **relationship** effect, "the unique component of the judgment after the individual-level effects have been removed".
- A dyad gives two directed scores (y_ij, y_ji). Person effects (p_i, t_i) ~ bivariate normal with σ_p², σ_t² and σ_pt (**generalized reciprocity**). Relationship effects (r_ij, r_ji) ~ bivariate normal with one σ_r² and σ_rr (**dyadic reciprocity**).
- Var(y_ij) = σ_p² + σ_t² + σ_r². In this single-measure form there is no separate error term: **relationship and error are one term** unless a design supplies replicates (multiple indicators, or repeated occasions; see the Pillinger and Kluger & Malloy notes).
- Multi-group data: group mean differences are removed by fixed group effects or group-mean centring.

## Designs (what this paper says)
- The standard design is the **round robin**: every member of a group rates or interacts with every other member, usually in several groups. Its group sizes matter: the simulation (below) shows **fewer, larger groups beat many small ones**.
- Block and half-block designs are named in the other notes (Kluger & Malloy use an asymmetric block, men × women), not here.
- Appendix A says a three-person group cannot be fitted. [hubbard-2023-children-emotion-expression-srm.md](hubbard-2023-children-emotion-expression-srm.md) cites Kenny & La Voie 1984 for a minimum of four per group under the ANOVA estimator.

## Estimators
- **ANOVA / method of moments** (Warner, Kenny & Stoto 1979; Bond & Lashley 1996; Lashley & Bond 1997), as in SOREMO and TripleR. It is the most used. Stated problems:
  - standard errors are hard to get with three or more variables;
  - it is hard to extend to longitudinal round robins;
  - it cannot take covariates on person or dyad effects.
- **ML** (Snijders & Kenny 1999; Li & Loken 2002; Nestler 2016, 2018) and **Bayesian** (Gill & Swartz 2001; Hoff 2005; Lüdtke et al. 2013, 2018). These handle multivariate and unbalanced data.
- **This paper:** the SR-SEM. y = Xβ + Σ_i Z_i u_i + Σ_d W_d r_d, with factor models on the person and dyad effects, fitted by full-information ML (Fisher scoring) in the R package `srm`. FIML handles missing round-robin cells.
- **Two-step approaches are biased.** Estimating the SRM effects first and then using them as data is "statistically problematic".
  - Simulation, 1,000 replicates per cell; groups G ∈ {15, 50, 100}; group size n ∈ {5, 10, 15}.
  - The two-step approach's relative bias for the target-effect factor variance was **41–44 % at n = 5**, with coverage down to 22 %.
  - ML bias was ≤ 6 % except with few small groups (n = 5, G = 15: coverage 75 %).

## Typical sizes the authors build into the simulation (from "previous SRM research (Kenny 1994; Kenny et al. 2006)")
- "the variance of the individual level effects is lower than the variance of the dyad level effects, and the perceiver variance is higher than the target variance";
- the person and relationship effects are typically positively correlated.
- They set: relationship-factor variance 0.60 (dyadic covariance 0.15, r ≈ 0.10 by their statement); perceiver 0.40; target 0.20 (covariance 0.05).
- **This is the authors' summary of the literature, not my reading of Kenny.** It concerns mostly perceptions (ratings), not behaviour.

## Worked example (perceptions, zero acquaintance)
- EXACT study: 24 round-robin groups of 5–6 (n = 141). Members introduced themselves briefly, then rated one another.
- On shy, nervous and calm (SR-CFA, ML), the factor variances were: relationship 0.95 (SE 0.14), target 1.23 (SE 0.27), perceiver 0.18 (SE 0.09). The loadings differ, so the variances are not directly comparable. The authors' verbal conclusion: "a large part of the round-robin rating variance of a specific item can be attributed to dyad-specific perceptions."
- Dyadic reciprocity of the relationship factor was ≈ 0 (r = −0.01).

## What it implies for the spec (partner-specificity-source.md v2)
- **Estimand naming is right.** The spec's Rel component is the SRM relationship effect r_ij for a directed dyad (listener i toward speaker j). Its O and X groups target σ_actor² and σ_partner².
- **The estimator is not standard SRM practice.** The spec uses a pair-pair moment estimator: products of residuals in matched groups, combined as C_S − C_O − C_X + C_N.
  - That is a hand-built method of moments. It is close in spirit to the ANOVA approach, but it is not one of the validated estimators.
  - The Seamless network is sparse and unbalanced (people meet 1–10 partners; dyads are one session each). Current practice for such data is a **cross-classified random-effects model fitted by ML/REML or Bayes**: random actor, partner and dyad, plus here dyad×interaction and residual, with actor–partner and dyadic-reciprocity covariances (Snijders & Kenny 1999, cited here and by Pillinger et al.).
  - The spec should add this as a sensitivity at least, and preferably as the primary point estimate, keeping the pair-pair estimator as a transparent cross-check.
- **Variance shares are model-defined proportions of total variance.** The spec's "ICC ≈ 0.005" is the same kind of quantity, but at the level of one 3.7-s response window, not of a whole interaction. Literature shares (this paper's examples and the behavioural notes) are on interaction-level aggregates or ratings, so they are not directly comparable. The spec should say so, and it could add an interaction-aggregate readout so the comparison is possible.
- **Few, small "groups" weaken person-effect estimates.** In the Seamless partner graph many listeners have few partners. Actor and partner effects are then poorly estimated, and the subtraction leaks actor or partner variance into Rel. The deciding sample should require a minimum number of distinct partners per listener and per speaker (≥ 2, preferably ≥ 3), sealed from the train counts the spec already plans.

## Limits
- A methods paper; the examples are perceptions, not behaviour or nonverbal expression.
- The "typical sizes" are the authors' summary, not data I read.
- Nothing here on separating relationship from error by replication.

## Relation to repo notes
- [mac-m3-measured-dyad-facts.md](mac-m3-measured-dyad-facts.md): the correction there ("partial round-robin … the relationship component is estimable") is consistent with this model, given enough partners per person.
- Measurement spec and critique: research/mechanism/measurements/partner-specificity-source.md §2, critique Finding 1.
