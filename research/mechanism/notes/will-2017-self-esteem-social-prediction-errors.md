# Will et al. 2017: momentary self-esteem tracks social prediction errors from other people's approval, forgetting within a few trials

Will, G.-J., Rutledge, R. B., Moutoussis, M. & Dolan, R. J. (2017). "Neural and computational processes underlying dynamic changes in self-esteem." *eLife* 6:e28098. doi:10.7554/eLife.28098. PMC5655144.

**What I read (2026-11-29):** characters 0–100k of the 161k-character PMC text via a fetch tool returning structured summaries: task, sample, model equations, all fitted parameters, model comparison (BIC), CCA with symptoms, fMRI. Not read: the remaining 61k characters (later discussion, methods detail, references). The article has no separate limitations section in what I read.

**Why this source for item 5 (order in conversation).** The brief asked for the Aronson & Linder 1965 gain–loss effect or a modern replication. Aronson & Linder 1965 (*JESP*) is closed and not indexed openly; Koller 1991 ("The low robustness of the gain effect of interpersonal attraction", *EJSP*, doi:10.1002/ejsp.2420210306), a replication attempt by its title, returned 403 at Wiley; the 1971 *JESP* sequential-evaluation study and Legg & Sweeny 2014 (*PSPB*, news order) are closed; the open feedback-order working paper found by search (Kinne, ifo.de) is on a host outside this session's network. **None of these is cited for any result.** I found no open primary study of order-dependent felt affect in dyadic talk. Will et al. is the closest open primary source: affect-like ratings driven by a sequence of social evaluations from other people.

## Design
- 40 adults scanned (mean age 23.4). Participants had uploaded a profile; 184 "raters" in four groups (approval rates 85 %, 70 %, 30 %, 15 %; rank order known, probabilities not) gave thumbs up/down. Before each feedback, the participant predicted whether this rater liked them.
- Trial: fixation 2–5 s, 3 s to predict, 6 s delay, feedback. 80 approvals, 80 disapprovals, 24 no-feedback, three ≈ 17-min blocks.
- Every 2–3 trials: momentary self-esteem on a "very bad" to "very good" line; 78 ratings. Control task: evaluating someone else left self-esteem unchanged.

## Model and fits
- Self-esteem(t) = w0 + w1 Σ_j γ^(t−j) SPE_j; SPE = feedback (+1/−1/0) − expected social value (ESV); ESV_{t+1} = ESV_t + η·SPE_t; choices by softmax.
- Fits (mean, SD): γ = 0.66 (0.35); η = 0.04 (0.08); w1 = 0.04 (0.03); w0 = 0.73 (0.16); r² for self-esteem 0.32 ± 0.24.
- BIC: learning-plus-bias model −633 best; a model with a separate expectation term −502; a model using outcome valence only (no prediction error) loses to the prediction-error model (−5581 vs −5671, ratings-only fits).
- Largest rises after surprising approval from the 15 % group; largest falls after surprising disapproval from the 85 % group.
- A derived "interpersonal vulnerability" dimension (low self-esteem, depression, social anxiety) went with higher w1 (bigger swings per surprise) and lower initial approval beliefs; canonical r = .87, p = .029.
- fMRI: SPEs in ventral striatum/sgACC; self-esteem updates in vmPFC (medial OFC; p = .047 FWE); vulnerability increased anterior insula SPE responses and insula–vmPFC coupling.

## Time constants (my derivation)
- Felt term: half-life ln 0.5 / ln 0.66 = 1.7 trials; a trial is ≈ 12–15 s plus rating time, so **≈ 20–30 s**.
- Expectation of approval: η = 0.04 per trial, time constant ≈ 25 trials ≈ **5–7 min** of feedback.
- Two time scales: a fast felt state and a slow learned expectation about the other person.

## What it implies for an event-driven affective state in conversation
- **The same social event (approval or disapproval) has a different effect depending on what came before**, because what came before set the expectation. Praise from someone who has mostly criticised raises self-feeling most; criticism from someone who has mostly praised lowers it most. This is the mechanism the gain–loss literature postulated, measured here at the momentary level; it is order dependence through a slowly learned per-partner expectation.
- **Composition is affine, not switch-like:** ESV is a delta-rule average (each event maps ESV → (1−η)ESV + η·feedback), and the felt term is an exponential sum. Two such affine maps with different feedback do not commute, but the non-commutativity is the recency gradient of a linear filter.
- **Expectation is per partner** (here per rater group), which fits the repo's per-person structure.
- **No hysteresis or reset tested.**

## Limits
- Computer-generated feedback under a cover story, one-word evaluations, no actual conversation; n = 40; vulnerability dimension derived and tested in the same sample; trial order randomised, so order effects are model-inferred, not manipulated.

## Relation to repo notes
- rutledge-2014-momentary-happiness-rpe.md: the same model form with money; here with social approval.
- solomon-corbit-1974-opponent-process.md: per-object slow processes; Will's per-partner ESV is a slow, object-specific variable of the same structural kind but learned, not opponent.
- hareli-hess-2010-reverse-engineering-appraisals.md, van-kleef-2009-easi-model.md, manstead-fischer-2001-social-appraisal.md: social information shaping affect; Will supplies a fitted time course.
- hu-2025-interactive-repair-stress-recovery.md: repair after rupture in dyads is the developmental analogue of a gain sequence.

## Verdict
Adopt as the best open evidence for item 5: in social evaluation, felt self-regard follows prediction errors against a slowly learned per-partner expectation (η ≈ 0.04/trial), forgetting the felt term within ≈ 2 trials. Gain–loss style order effects follow from that, without a special order mechanism. The classic gain–loss studies themselves were not reachable, and the literature's robustness is unverified here.
