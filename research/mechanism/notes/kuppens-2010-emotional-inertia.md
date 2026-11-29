# Kuppens, Allen & Sheeber 2010: emotional inertia and psychological maladjustment

Kuppens, P., Allen, N. B. & Sheeber, L. B. (2010). "Emotional inertia and psychological maladjustment." *Psychological Science* 21(7):984–991. doi:10.1177/0956797610372634. PMC2901421 (author manuscript).

**What I read (2026-11-29):** the PMC author manuscript in full via a fetch tool returning structured summaries with all table values: both studies' samples, protocols, models, Table 1 (Study 1) and Study 2 coefficients, discussion. The summary flagged a likely typo (Study 2 angry slope SE "2.28" with B = 0.26, p = .024).

**Not read:** Kuppens & Verduyn 2017 "Emotion dynamics" (*Curr Opin Psychol* 17:22–26) and the DynAffect paper (Kuppens, Oravecz & Tuerlinckx 2010, *JPSP* 99:1042–1060): no open copy on a reachable host (the DynAffect PDF found by search is on sites.socsci.uci.edu, outside this session's network; the PMC search for DynAffect returned no copy). Neither is cited.

## Definition
- Inertia = how well the emotional state at one moment predicts the state at the next: the lag-1 autoregressive slope within person. High inertia = "resistance to change", states that persist and respond less to events and regulation. Distinct from variability.

## Study 1: self-esteem, experience sampling
- N = 79 students (mean age 24); palmtop beeps 10/day × 14 days, one random beep in each of 10 equal intervals of the waking day; compliance 82 %. Happy, excited, relaxed, satisfied, angry, anxious, depressed, sad on 0–100. First beep each day dropped (no overnight lag).
- Multilevel AR(1), lagged predictor person-centred; Level-2 predictor self-esteem.
- **Mean inertia (lag-1 slopes, all p < .001):** happy .30, excited .33, relaxed .27, satisfied .29, angry .20, anxious .22, depressed .22, sad .27.
- **Self-esteem → inertia (B, SE, p):** happy −.07 (.03, .032), excited −.08 (.03, .025), anxious −.14 (.04, .002), depressed −.11 (.05, .025), angry −.09 (.05, .051); relaxed, satisfied, sad n.s. Lower self-esteem = more inertia, in both positive and negative emotions.

## Study 2: depression, family interaction coded second by second
- 141 adolescents (mean age 16): 72 with current MDD, 69 controls. Families did 9-min positive, conflict and reminiscence discussions; blind coders scored happy, angry, dysphoric behaviour per second (LIFE system, binary).
- Three-level logistic AR with a 5-s lag.
- **Baseline inertia (controls, log-odds slopes):** happy 1.63, angry 1.79, dysphoric 1.84 (all p < .001). **Depression added:** happy +0.21 (p = .005), angry +0.26 (p = .024), dysphoric +0.24 (p = .010).
- **Context-dependent:** the depressed–control difference was present in conflict (happy +.40, dysphoric +.26) and reminiscence (happy +.33, dysphoric +.30) but not in positive tasks (happy −.03, dysphoric +.16, n.s.).

## Time constants (my derivation)
- Study 1's lag is roughly 1.5 h (10 beeps over a ≈ 15-h waking day; the exact mean lag is not given). An AR(1) slope φ at lag Δt implies τ = −Δt / ln φ: φ = .20–.33 at 1.5 h gives **τ ≈ 0.9–1.4 h**. So the self-reported state carries over with a time constant of about an hour in daily life, slightly longer in people with low self-esteem.
- Study 2 is on a 5-s grid of observed behaviour: inertia there is how sticky an expressed state is over seconds within a 9-min talk.

## What it implies for an event-driven affective state
- **Carry-over (memory of the previous state) exists at two very different scales**, seconds (expressed behaviour in conversation) and about an hour (felt state in daily life), and differs between people. The parameter that varies is a decay rate, not a switching structure.
- **Inertia is a property of the state's self-coupling, and maladjustment shows as slower decay**, in positive and negative affect alike, and only in demanding contexts (conflict, hard memories). In a state model this is a context-dependent time constant.
- **This is not hysteresis.** AR(1) with φ < 1 is a single stable attractor with slow return. High inertia is compatible with, but not evidence for, bistability; van-de-leemput-2014-critical-slowing-down-depression.md reads rising inertia as a symptom of an approaching tipping point, which is a further, separate claim.
- **Resets:** the first beep of each day was removed rather than modelled, so overnight resetting is assumed, not measured.

## Limits
- Correlational; one indicator per sample; Study 1 self-report, Study 2 observer codes of binary behaviour; no effect sizes beyond coefficients; inertia models do not control for mean level or variance (Bos & De Jonge 2014, read for van-de-leemput-2014-critical-slowing-down-depression.md, make the same objection to multilevel autocorrelation estimates).

## Relation to repo notes
- fan-2018-affect-labeling-minute-dynamics.md: minute-scale half-lives after naming (5–11 min); inertia gives the hour scale.
- butler-2011-temporal-interpersonal-emotion-systems.md: the inertia–coordination dyad model uses exactly this AR term per partner.
- solomon-corbit-1974-opponent-process.md: slow b processes would appear in ESM as inertia of the after-state.

## Verdict
Adopt: the state carries over with τ of the order of an hour in daily life and is sticky at the 5-s scale in conversation; maladjustment is slower decay in demanding contexts. A faithful model needs a learnable, context-dependent decay rate; inertia is not evidence of switch-and-hold.
