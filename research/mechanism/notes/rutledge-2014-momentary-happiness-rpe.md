# Rutledge et al. 2014: momentary happiness is an exponentially forgetting sum of recent expectations and prediction errors

Rutledge, R. B., Skandali, N., Dayan, P. & Dolan, R. J. (2014). "A computational and neural model of momentary subjective well-being." *PNAS* 111(33):12252–12257. doi:10.1073/pnas.1407535111. PMC4143018.

**What I read (2026-11-29):** the PMC full text in two passes via a fetch tool returning structured summaries and requested quotes: task, samples, model equation, fitted parameters, replications, smartphone study, fMRI, discussion. Not read: the SI (model-comparison details, per-subject parameters). Used here in place of Mellers et al. 1997, "Decision affect theory" (*Psychological Science* 8, 1997), which is closed at the publisher (Semantic Scholar: CLOSED) and had no reachable open copy; Mellers is not cited for any number. Rutledge is the open primary source for the same phenomenon (the affect produced by an outcome depends on what was expected before it) with a fitted time course.

## Design
- Lab (fMRI): 26 subjects (ages 20–40), 150 trials of choosing between a certain amount and a 50/50 gamble (gain, loss and mixed trials; prizes up to £3). Gamble outcomes revealed 6 s after choice, shown 1 s. Every 2–3 trials: "How happy are you at this moment?" after a 5-s delay, 4 s to respond; 63 ratings.
- Behavioural replications: n = 22 (earnings always shown), n = 21 (only some outcomes shown), 11 + 11.
- Smartphone game "What makes me happy?": N = 18,420 unpaid players, 30 choices and 12 ratings per play, > 200,000 ratings.

## Model and fits
- Happiness(t) = w0 + w1 Σ_j γ^(t−j) CR_j + w2 Σ_j γ^(t−j) EV_j + w3 Σ_j γ^(t−j) RPE_j, where CR = certain reward chosen, EV = expected value of a chosen gamble, RPE = outcome − EV, γ = forgetting factor.
- γ = 0.61 ± 0.30 (mean ± SD across subjects); mean r² = 0.47 ± 0.21. All three weights positive (t(25) > 4.6); EV weight below RPE weight (t(25) = 4.3).
- Splitting RPE into outcome and EV: outcome weight positive, EV weight **negative** at outcome time (t(20) = −4.3): the same outcome feels worse when more was expected.
- Authors' example: "a £0 prize decreases happiness if the alternative was winning £2," but "increases happiness if the alternative was losing £2."
- Earnings rose (£20 → £28.5) while happiness did not change (60 → 54, p = .33): affect tracks recent surprises, not accumulated wealth.
- With γ = 0.61, £1 five trials ago has 8 % of the impact of £1 now; "the last 10 trials" suffice to predict final happiness (residuals uncorrelated with earnings, r² = .003).
- Smartphone: CR, EV and RPE weights positive in all 92 subsets of 200 players; EV < RPE in 91 of 92.
- fMRI: ventral striatal responses at choice and outcome predicted later happiness (t(23) = 5.1 left, 3.9 right); right anterior insula activity at rating time tracked current happiness (t(23) = 4.3).
- Authors' own limit: homogeneous outcomes, so the model "does not capture peak-end effects"; stationary environment only.

## Time constants (my derivation, not the authors')
- Half-life = ln 0.5 / ln γ = 1.4 trials (time constant 2.0 trials) at γ = 0.61. The paper gives no trial duration in seconds. Each trial contains at least the 6-s choice-to-outcome delay and the 1-s outcome, and every 2–3 trials a ≈ 9-s rating episode, so a trial is of the order of 10–15 s: **the half-life of a reward's effect on happiness is of the order of 15–25 s**, with large between-person spread (γ SD 0.30).

## What it implies for an event-driven affective state
- **Order dependence is real and has a precise, linear form.** The state is a leaky sum (an exponential filter) of event terms, and each event's term depends on the expectation that preceded it. Two sequences with the same outcomes in a different order give different happiness for two reasons: (a) recency weighting, (b) different expectations at the time of each outcome. Neither needs a non-linear or switching composition: the per-event update is an affine map (decay, then add a term that depends on the event and on the current expectation).
- **Relief and disappointment are order effects of the expectation-then-outcome kind.** The same outcome after a high expectation lowers affect; after a low expectation raises it. A faithful state must hold an expectation variable separate from the felt term.
- **Time scale:** seconds to about a minute for the felt term. Long-run wealth does not accumulate into happiness; something like baseline (w0) carries the slow part.
- **No hysteresis, no bistability:** the model is linear and stable; it fits r² ≈ .47 without any.

## Limits
- Monetary gambles in a lab; self-report on a single line; the smartphone sample unpaid and uncontrolled. I did not read any independent replication.

## Relation to repo notes
- berridge-2012-prediction-error-to-incentive-salience.md: here experienced utility is driven by prediction error, the link that note discusses.
- joffily-coricelli-2013-valence-free-energy.md (valence as rate of change of free energy): Rutledge's happiness tracks *surprise* and forgets it within seconds, close in spirit.
- russell-2003-core-affect.md: momentary happiness on one line is a pleasure-axis readout of core affect, moved by events and by expectations of them.
- fan-2018-affect-labeling-minute-dynamics.md: post-event half-lives of 5–11 min in text; Rutledge's 15–25 s for small monetary surprises. The difference is a measure of event size and of the variable measured, and both are exponential.

## Verdict
Adopt as the central quantitative fact about order: affect after an event = f(event − expectation), integrated by an exponential with γ ≈ 0.6 per trial (half-life tens of seconds). The order effects it implies are those of a linear leaky integrator with an expectation state; they do not by themselves call for flip-flops, resets or a non-commutative semigroup beyond affine maps.
