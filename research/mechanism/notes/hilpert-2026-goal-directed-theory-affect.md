# Hilpert, Szűcs, Broekens & Moors 2026: a computational implementation of the Goal-Directed Theory of affect

Hilpert, B., Szűcs, T., Broekens, J. & Moors, A. "A Computational Implementation of a Goal-Directed Theory of Affect." arXiv:2609.06654v1 (6 Sep 2026); ACII 2026 submission.

**What I read (2026-11-30):** the full arXiv HTML text: abstract, §I–VII, Eqs. 1–17, the descriptions of Figs. 1–9, the ethics statement. The paper has no appendix; the OSF code was not opened.

## The model (exact)
- **Goals and states.** Goal states g_m = (t_1^m, …, t_I^m) with weights v_i. States s_j = (f_1^j, …, f_I^j), each with responses R_j.
- **Discrepancy:** D_ijm = t_i^m − f_i^j.
- **Expectancy and utility.** Expectancy p_ijm^k = p(D_ijm = 0 | s_j, r_k) · p(s_j); utility u_ijm^k = p_ijm^k · v_i.
- **Discrepancy-phase affect:**
  - A_ijm = v_i · p(s_j) if D = 0;
  - A_ijm = −v_i · D_ijm · p(s_j) if D > 0;
  - summed: A_D^j = Σ A_ijm.
- **Action-selection affect:** A_R^j = max_k u^k (one goal).
- **Total affect:** A_total^j = A_D^j + A_R^j. There is no temporal dependence or decay ("we disregard the serial dependence of affect").
- **Multi-step expectancy:** p^step = Π p′_{i+1|i}, or (p′)^n. An "oblivious" agent uses p′ = 1; an "accurate" one uses p′ = 0.9 (a 0.1 trap per step).
- **Tasks.** A single-step Dice task (goal: throw a 6), binary or gradual, and a 5-step Corridor task, binary or gradual × oblivious or accurate.

## Results (as reported, qualitative plots)
- **Dice.** A_D sits at −5 for misses and spikes on reaching the goal. Moving from "no viable action" to "can throw" lifts total affect by A_R = 1/6 (the anticipatory "lift"). In the gradual version, affect scales with the face value of the die.
- **Corridor (accurate).** A non-linear "expectancy lift": A_R = 0.59 → 0.66 → 0.73 → 0.81 → 0.9. With a gradual discrepancy, peak intensity comes just before the goal.
- **Failure.** Falling into the trap gives a "crash": A_R drops to 0, and in the gradual version A_D drops too. The authors read the A_D drop as loss and the A_R drop as disappointment.
- No learning, no decay, no comparison with human data yet.

## Against this project's constraints and candidates
- **Not a candidate mechanism for this project.**
  - It defines a named scalar "affect" as a hand-specified sum (K13). Its functional forms are hand-chosen (K12).
  - Its two traces are the immediate goal discrepancy and the best available option value. In RL terms these are a reward-like term and a V(s)/Q-max term, i.e. the familiar RPE/value accounts the authors cite (Moerland 2018-type models).
  - The "lift" and the "crash" are what any value function shows along a risky corridor.
- **Nothing here bears on K1–K11.** No partner, no face, no LM, no learning.
- **Why it is in the sweep.** It is the most recent "affect emerges from processing without dedicated modules" claim in the artificial-emotion architecture literature. It shows that this literature's 2026 frontier is still hand-specified scalar affect over goal discrepancy and option value. No recent architecture in this class threatens the project's novelty, and none supplies a mechanism.

## What it offers
- One distinction worth keeping as a measurement, not a mechanism: **loss (the discrepancy rises) versus disappointment (the option value collapses).** These can be told apart in any learned value-bearing state as two different directions of change.
  - A candidate's B_T could be probed for whether "his reply closed off an option" and "his reply made things worse" move it differently. That is a no-label structural test.

## Limits
- Toy tasks. Single goal. Certainty fixed at 1. Static transition probabilities.
- No serial dependence. Every functional form is an assumption flagged by the authors.
- No empirical validation.
