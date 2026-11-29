# The behavioral and neural mechanisms underlying the tracking of expertise (Boorman, O'Doherty, Adolphs & Rangel 2013)

Citation: E. D. Boorman, J. P. O'Doherty, R. Adolphs, A. Rangel. "The behavioral and neural mechanisms underlying the tracking of expertise." *Neuron* 80(6):1558-1571, 2013. doi:10.1016/j.neuron.2013.10.024. Open access (CC BY), PMC3878380.

What I read: the full text via the NCBI BioC open-access API: summary, introduction, all Results, Discussion and Experimental Procedures (task, agents, behavioural models), figure captions. The model equations did not survive the text extraction (the posterior and soft-max formulas appear as blanks); I describe them from the surrounding text. Not read: Supplemental Information (asset model, RL variants, Tables S1-S3).

## Design
- n = 25 analysed (31 scanned). Simulated stock market. Four human agents (male faces) and four algorithms (fractals), each with a fixed, hidden probability α of predicting the asset correctly (0.3 to 0.7). 88 trials observing people, 88 observing algorithms, 44 asset trials.
- On agent trials the subject bets for or against the agent's prediction; payoff $1 per correct bet. Asset movement has a drifting probability; agent accuracy is independent of it, so the optimal learner updates only on correctness.

## Models and behaviour
- Four Bayesian model classes for learning α (beta posterior from judged good/bad guesses g_t, soft-max bet with sensitivity β): full joint model; **pure evidence** (g_t = correctness, at feedback; optimal here); **pure simulation** (g_t = 1 if the agent's prediction agrees with the subject's own belief q_t about the asset, at the time of the agent's choice); **sequential** (simulation update then evidence update).
- The sequential model fit best by BIC; it predicted subject bets well (Figure 2C) though it is suboptimal for the task. A weighted variant estimated per subject the weight on simulation (ρ) and evidence (σ) updates.
- **Interaction:** for people, correct predictions the subject agreed with gave an "agreement boost" (t(24) = 2.1, p < 0.05), absent for algorithms (t < 1), people > algorithms (t(24) = 2.0, p < 0.05). Agreement also mattered after incorrect predictions, more for algorithms (t(24) = 6.29) than people (t(24) = 2.75). Outcome type × agent type interaction F = 7.65, p < 0.01, present in both halves of the experiment. Group-level learning rates: larger for people than algorithms on agree-correct trials, smaller on agree-incorrect.

## Neural results
- Ability estimate at decision: rmPFC, ACCg, precuneus/PCC (whole-brain corrected), same for people and algorithms; rmPFC effect correlates with model fit (people r = 0.49, algorithms r = 0.54).
- Simulation-based unsigned ability prediction errors (when the agent's choice is seen): rTPJ, dmPFC, rSTS/rMTG, ventral and dorsal premotor cortex. rTPJ effect larger in subjects better fit by the sequential model.
- Evidence-based unsigned aPEs (at feedback): rdlPFC and lateral precuneus; rdlPFC tracks individual reliance on evidence over simulation (people r = 0.58, algorithms r = 0.48).
- The behavioural interaction ((AC − DC) − (AI − DI)) × (people − algorithms) appears in left lOFC and mPFC; lOFC effect correlates with the behavioural interaction across subjects, r = 0.55.

## What it offers for a relational affective state
- **Reading him through oneself, measured.** People judge another's quality by running their own prediction and comparing ("the subject must simulate his or her own prediction and then compare this with both the agent's prediction and the agent's estimated expertise level"), even when that is suboptimal. This is the behavioural form of "reading the other through one's own model": the update about him is a function of the product (my belief) × (his act), i.e. agreement.
- **A multiplicative structure, though not relation × outcome.** What moves the belief about him is a three-way interaction: agreement (self × other) × correctness (his outcome) × kind of agent (a crude relation: human like me versus algorithm). The authors speculate the people/algorithm difference comes from perceived similarity, which "may have led them to relate or sympathize more with people". In bilinear terms: the update to the relational state depends on his outcome through a map whose shape (not only size) differs by relation.
- **What the state is.** Two separable quantities are tracked: a belief about him (α, in rmPFC/ACCg) and the agent's own belief about the world (q_t); the simulation error is computed from their comparison. This argues that a relational design should keep the agent's reading of the world and its model of him as separate factors and let the comparison (their product) drive learning about him, rather than store one fused vector.
- **Emotion about him.** Not addressed: the variable is expertise, not affect.
- **Order effects.** The sequential model has an intra-trial order (simulation update, then evidence update); not tested for order reversal.

## Limits
- The "relation" is people versus fractals, not a learned interpersonal relation; nothing affective; regional fMRI; agents were not real.
- Unsigned prediction errors are nearly the same as surprise (r = 0.98), so the neural maps show where updating happens, not its direction.
- I could not read the model equations in the extraction, only their description.

## Relation to existing repo notes
- **preston-de-waal-2002-perception-action-model.md**: the PAM's "own representation as a precondition for reading" is supported in a cognitive domain: reading him goes through the agent's own prediction. It is reading, not copying: the agent's belief about the asset is not moved toward his.
- **park-2021-social-hierarchy-grid.md** (Boorman lab): others are placed in a learned relational map; here, beliefs about them are updated by comparison with oneself.
- **houlihan-2023-emotion-prediction-generative-tom.md**: inverse planning infers his preferences from his act; Boorman's simulation update is the cheap version: judge his act by whether I would have done it.

## Verdict
watch (evidence for "read him through my own model"). Supports separate self and other factors with learning driven by their comparison and modulated by kind of relation; it does not show relation × outcome for affect (use singer-2006-empathy-fairness.md for that).
