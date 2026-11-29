# Hosenfeld et al. 2015: bimodal week-by-week depressive symptoms (two states, abrupt jumps; hysteresis not tested)

Hosenfeld, B., Bos, E. H., Wardenaar, K. J., Conradi, H. J., van der Maas, H. L. J., Visser, I. & de Jonge, P. (2015). "Major depressive disorder as a nonlinear dynamic system: bimodality in the frequency distribution of depressive symptoms over time." *BMC Psychiatry* 15:222. doi:10.1186/s12888-015-0596-5. PMC4574448 (CC BY 4.0).

**What I read (2026-11-29):** the PMC full text via a fetch tool returning structured summaries with all numbers: sample, measurement, bimodality coefficient, HMM comparison, results, discussion, limitations. The summary flagged a small inconsistency (122 vs 121 women).

## Design
- 178 primary-care MDD patients with complete 2-year records (of 267 in a 1998–2003 Dutch trial); 69 % women, mean age 43.
- Nine DSM-IV symptoms per week for 104 weeks, **reconstructed retrospectively** in three-monthly telephone CIDI interviews covering the previous three months.
- Per patient: bimodality coefficient BC = (s² + 1)/(k + C) (> 0.55 = bimodal; a uniform distribution gives 0.55); 1-state vs 2-state binomial hidden Markov model by BIC.

## Results
- Time-series shapes: 7 % narrow fluctuation, 38 % continuous change, **56 % one or more clear sudden jumps**.
- Histograms: 31 % unimodal, 69 % bimodal or severely skewed. BC mean 0.65 (median 0.63, range 0.20–0.98); **66 % above 0.55**.
- HMM: 2-state model better for **160 of 178 (90 %)**; in those, weekly stay probabilities > 0.87 (mean dwell 1/(1 − p) > ≈ 8 weeks per state; my derivation).
- BC unrelated to age, sex, treatment arm, antidepressant use.
- Authors: "bimodality alone cannot prove that alternative stable states exist in a system"; bimodality "is a matter of degree". They call for demonstrating hysteresis "in particular": recovery requiring stress to fall below the level that triggered the episode. **Hysteresis was not tested.**

## What it implies for an event-driven affective state
- **Switch-and-hold exists in clinical depression at the scale of weeks to months**: most patients spend their time near two levels and jump between them, with states persisting for weeks. This is the strongest human evidence I found for a two-state (flip-flop-like) affective variable.
- **But the evidence is distributional, not dynamical.** Bimodality is predicted by bistability, and also by a single-attractor system driven by bimodal life events, and by the recall method (people summarising three months as "ill then well"). The authors name the last artifact themselves.
- **Hysteresis is the missing test.** Nothing in human mood that I read measures different up and down thresholds.
- **Time scale mismatch:** weeks-long states are far above conversational time. A conversational core would not show this unless it models mood across many sessions.

## Limits
- Retrospective weekly scores; complete cases only; sum score treated as one dimension; primary care only; repeated interviews might themselves trigger switches.

## Relation to repo notes
- van-de-leemput-2014-critical-slowing-down-depression.md: same group of ideas (tipping points) and the same missing within-person dynamics.
- chen-2015-sensory-detection-arcuate.md: AgRP neurons reverse ten times more slowly than they respond (τ 15 s vs 258 s), an asymmetry of time constants, not bistability; the human mood data here do not distinguish these either.
- scherer-2009-component-process-emergence.md proposes hysteresis tests; this paper confirms nobody has run one in depression.

## Verdict
Watch: the best evidence for two-state, abrupt, long-held mood is clinical and distributional (66–90 % of patients bimodal over 2 years), with hysteresis explicitly untested. Treat a switch-and-hold mood variable as a model of depressive episodes, not as a measured property of everyday affect.
