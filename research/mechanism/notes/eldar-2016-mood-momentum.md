# Eldar, Rutledge, Dolan & Niv 2016: Mood as representation of momentum

E. Eldar, R. B. Rutledge, R. J. Dolan, Y. Niv. "Mood as Representation of Momentum." *Trends in Cognitive Sciences* 20(1):15–24, 2016. doi:10.1016/j.tics.2015.07.010. PMC4703769 (CC BY).

**What I read (2026-11-29):** the PMC full text **through a fetch tool that returns structured summaries with short quotes, in two passes**: one over the whole article, one over Box 2 and the dysfunction section. The author PDFs (nivlab.princeton.edu, UCL Discovery) were refused by this session's network. So I did not read the verbatim text. Equations below are as the tool rendered them. Supplementary Note S1 (the derivations) was not seen.

## The exact object (Box 2, as rendered)

- Standard RL: v_{t+1}(s) = v_t(s) + η_t (r_t − v_t(s)).
- **Mood m as momentum,** a running average of recent prediction errors across states: m_{t+1} = m_t + η′_t ((r_t − v_t(s)) − m_t).
- **Mood biases perception:** v_{t+1}(s) = v_t(s) + η_t (f_t m_t + r_t − v_t(s)), with f_t a scaling factor.
- **Function:** when rewards in many states share a factor (the paper's example: fruit across trees after rain), a learner that infers a general rise "would update expectations for all related trees accordingly". Positive mood "would bias perception of subsequent rewards upwards", so expectations "catch up with rising rewards".
- Box 2 gives no numerical simulation in the main text. Per the second pass, the learning *rate* η is not modulated by mood: **mood acts as a bias on the target**, not on the step size.

## Empirical claims cited (with their numbers, as rendered)

- Happiness depends on recent reward prediction errors, not on cumulative earnings (Rutledge et al. 2014). The model is a decaying sum of CR, EV and RPE terms, with RPE weights larger than EV weights. The smartphone replication had 18,420 participants.
- Wheel-of-fortune study (Eldar & Niv 2015): in less emotionally stable people, mood changes later reward responses and choices (n = 28 per group, behaviour; n = 13 per group, fMRI).
- Depressed mood fits better as reduced reward *valuation* than as a reduced learning rate.
- **Dysfunction:** mood should persist "only until expectations are fully updated". Asymmetric learning rates (negative surprises learned more slowly) keep low mood going. High f together with η ≪ η′ gives escalating cycles and oscillation, which the authors link to bipolar disorder. Lower serotonin function is associated with impaired learning from negative outcomes.
- No link of mood to volatility or uncertainty; anxiety as "momentum in aversive outcomes" is posed as an open question.

## What it offers here

- **What the affective state is.** A precise and small proposal: mood is **a state-general credit term**. It is one quantity, shared across all states, that carries the common part of recent prediction errors and is added to every update. That makes it a control of learning in the specific sense of **credit assignment across states**: one surprise in one place changes what is learned everywhere. It is the human-data version of the direction under test.
- **Emotion as structure in a self-modifying system.** A meta-learned plastic network could discover a momentum-like broadcast if its environment has shared factors. Conversations have them: the same person on a good day lifts every topic. The paper's own functional argument says the useful structure is **a low-rank component of credit shared across states**. That gives a testable prediction for a meta-learned modulator: its largest learned component should track the shared drift of prediction errors.
- **Learning by living from little data.** Momentum is a sample-efficiency device: inferring a shared factor lets one observation update many values. This is the strongest argument read in this round that affect-controlled credit *helps* learning from little data, rather than being a side effect.
- **Principle 6, L4, L12.** In the paper, r is reward. In the project, a mood term built from prediction errors on **his reactions** (his smiles, his attention) would be an approval route (L12). The only admissible r is the agent's own drive change, from satiable drives (Principle 6), and prediction errors on T-typed events. Even then, momentum built from his words is a slow integrator of him, so it falls under L3/L13 if it reaches gains.

## Limits

- A review; the model is illustrated, not fitted, in the main text; the derivations are in a supplement not seen here.
- "Reward" is monetary in the cited experiments; the time scales are trials, not days.
- My reading is through a summarising fetch tool, not the verbatim text.

## Relation to repo notes

- **mechanism/notes/eldar-niv-2015-mood-instability-feedback.md:** the empirical paper behind this review (f ≥ 1.2 gives oscillation; order-dependent valuation in high-HPS people). This review adds the *function*: momentum as shared-factor inference.
- **mechanism/notes/rutledge-2014-momentary-happiness-rpe.md:** the "causes" half (mood as a leaky sum of RPEs, γ ≈ 0.6 per trial).
- **faul-labar-2023-mood-congruent-memory.md:** a second route from mood to learning, via what is encoded rather than via the value target.
- **miconi-2019-backpropamine.md:** M(t) there is a learned, network-computed term that also enters updates. Momentum is a hand-derived special case with one shared scalar.

## Verdict

**Adopt (as the functional argument for affect as credit control).** Mood as a shared, slow term in every update lets one surprise teach many states. It predicts what a meta-learned modulator should converge to if conversations have shared factors. It adds the dysfunction risk (f high, asymmetric rates), which the design must bound.
