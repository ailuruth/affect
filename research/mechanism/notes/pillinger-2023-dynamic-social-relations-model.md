# Pillinger, Steele, Leckie & Jenkins 2023: a dynamic SRM separates the relationship effect from moment-to-moment fluctuation and error, and finds almost no cross-lagged partner influence

Pillinger, R., Steele, F., Leckie, G. & Jenkins, J. (2023). "A dynamic social relations model for clustered longitudinal dyadic data with continuous or ordinal responses." *Journal of the Royal Statistical Society Series A* 187(2):338–357. doi:10.1093/jrsssa/qnad115. PMC11090398.

**What I read (2026-11-29):** the whole PMC full text, converted from HTML: model sections 1–4, data, results, discussion, Tables 1–3 extracted cell by cell. Not read: the online supplement, which holds the non-dynamic and continuous-response fits (Tables S8, S12, S14) the text refers to, and Figure 1 (an image).

## Design and data
- Kids, Families and Places cooperation study (Toronto/Hamilton). **223 families, 825 people, 1,086 dyads** (mother, father, younger child about 7 years, older child about 10), all well acquainted.
- Each pair within a family did a **conflict discussion task for at most 5 min**. Mean 9.7 snapshots (3 min 14 s).
- Raters coded each person's **constructiveness every 20 s** ("snapshot") on an ordinal scale (κ 0.72–0.88). That gives **21,194 observations**.
- A family round robin: each pair observed once, so **one occasion per dyad**, but many repeated measures within it.

## Model
- y_tijk = μ_ij + f_k + a_ik + p_jk + d_ijk + e_tijk:
  - family f, actor a, partner p, directed-dyad relationship d;
  - a time-varying residual e, "temporal fluctuation (and measurement error)".
- e follows a first-order VAR: e_tijk = φ1_ij·e_(t−1)ijk (persistence) + φ2_ij·e_(t−1)jik (**cross-lag**: the partner's previous deviation) + η_tijk. The innovations (η_ij, η_ji) are correlated within the snapshot (ρη).
- The authors show this equals an SRM extension of the autoregressive cross-lagged / panel VAR model.
- Ordinal probit version (var(η) = 1). Bayesian MCMC in JAGS: 5 chains, 200,000 burn-in.

## The key methodological statement (verbatim sense)
- In cross-sectional SRM studies "individual behaviours are measured only once and so the relationship effect is confounded with and therefore inflated by measurement error".
- "previous SRMs confound the relationship variance and residual error, with the result that researchers overstate the importance of relationship effects".
- **Repeated measures within the dyad are what separate them.** Here the repeats are within one occasion, so d_ijk is "the individual's mean response over the entire period of the interaction in a particular dyad". It is still **dyad × occasion**, not a relationship shown to be stable across occasions. This is my reading of the design; the paper does not discuss occasion.

## Results (Tables 2–3)
- **Variance components** (latent probit scale, innovation variance fixed at 1):
  - family 0.031;
  - actor 0.10–0.20 (mother 0.200, father 0.183, younger child 0.121, older child 0.101);
  - partner 0.06–0.12;
  - relationship 0.096–0.451 by directed dyad type (e.g. mother→younger child 0.451; younger child→older child 0.096).
- **Shares of the time-invariant variance** (family + actor + partner + relationship; Table 3):
  - relationship **0.29–0.60** (e.g. M▸F 0.349, M▸S1 0.564, S1▸M 0.595, S1▸S2 0.287);
  - actor 0.19–0.45;
  - partner 0.12–0.26;
  - family < 0.10.
- **Shares of total snapshot variance (my derivation).** The total is the time-invariant sum plus a residual of about 1/(1 − φ1²) ≈ 1.0–1.06.
  - Relationship ≈ **7–24 %** of a single 20-s snapshot's variance: M▸S1 0.451/≈1.85 ≈ 0.24; S1▸S2 0.096/≈1.39 ≈ 0.07.
  - Actor ≈ 7–13 %; partner ≈ 4–8 %; residual ≈ 55–75 %.
  - The authors' summary: "most of the variation is attributable to the residual … the remainder is mostly attributable to the actor, partner, and relationship effects in roughly equal measure".
- **Adding dynamics barely changed the relationship variances.** "neither the actor's own response or their partner's response at the previous snapshot seem to explain much of the relationship variance."
- **Persistence:** φ1 0.07–0.24, 10 of 12 credible.
- **Cross-lags:** φ2 credible for **1 of 12** dyad types (younger→older sibling, 0.099; the rest −0.054 to 0.056, intervals spanning 0).
- **Same-snapshot innovation correlations:** −0.02 to 0.33, 5 of 6 credible.
- **Dyadic reciprocity:** credible for 1 of 6 (mother & younger child 0.503). Generalized reciprocity credible for 1 role (older child 0.360).
- The authors conclude, with "limited evidence", that people "respond in kind more to their partner's general behaviour towards them than to their behaviour at any specific moment".

## What it implies for the spec
- **The relationship effect needs replications within the dyad, or it is inflated by error.**
  - The spec's W group (same interaction, |Δt| ≥ 30 s) is this paper's design: repeats within one occasion. It yields relationship plus dyad × occasion.
  - The spec's S group (another interaction of the same session, a different prompt) is the stronger, across-occasion replication. That makes **S the right primary**, and W − S the right label for the within-occasion surplus (Q1w).
  - S is still within one session. Session-level dyad state (that day's mood, setup, tracker conditions) remains in it, as the spec's SC readout acknowledges.
- **Expected size at a fine time grain.**
  - For coded global behaviour among well-acquainted family members, the relationship-plus-dyad×occasion share of a 20-s snapshot is ≈ 7–24 % (my derivation).
  - A 3.7-s AU window, residualised on the partner's words, face and laughs and taken from strangers, should be far below that. A stable-relationship ICC of order 10⁻³–10⁻² is plausible, so the spec's minimal effect of 0.005 is not unreasonably small.
  - No study I read gives a relationship ICC at this grain for facial behaviour, so this is an extrapolation, stated as such.
- **The contingent component (Q1b) should be expected small.**
  - Here, partner-driven cross-lags at 20 s were essentially absent, while dyad-level offsets and same-moment correlations were present.
  - This supports the author's predicted CRel_S ≈ 0–0.005 and "Q1a passes, Q1b null" as the most likely outcome.
  - The spec's "contingent" key is not a cross-lag, though: it is similarity of the speaker's input across pair-pairs. The analogy is partial.
- **Estimator.** A cross-classified random-effects model with a VAR residual is the published route for exactly this data shape: many repeated measures per dyad, several partners per person. The spec could fit it to per-window targets (actor, partner, dyad, dyad×interaction, residual) as an SRM-standard estimate of Rel_S(1), next to the pair-pair estimator.

## Limits
- Families, not strangers; children; one coded construct (constructiveness), not facial action units.
- Relationship is dyad × one occasion.
- The ordinal latent scale makes shares model-dependent.
- My total-variance shares are approximate (stationary residual variance taken as ≈ 1/(1 − φ1²), ignoring φ2 and the first-snapshot variance).

## Relation to repo notes
- [nestler-2020-ml-social-relations-sem.md](nestler-2020-ml-social-relations-sem.md) (the model and estimators); [hubbard-2023-children-emotion-expression-srm.md](hubbard-2023-children-emotion-expression-srm.md) (a within-occasion split-half replication, the same limitation).
- [kuppens-2010-emotional-inertia.md](kuppens-2010-emotional-inertia.md): φ1 is an inertia parameter, here varying by dyad type.
- [mac-m3-measured-dyad-facts.md](mac-m3-measured-dyad-facts.md): D129's weak minute-scale face coupling fits the near-zero cross-lags found here.
