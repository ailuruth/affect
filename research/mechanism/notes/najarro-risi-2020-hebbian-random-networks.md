# Najarro & Risi 2020: Meta-learning through Hebbian plasticity in random networks (evolved per-synapse rules, no reward during life)

E. Najarro, S. Risi. "Meta-Learning through Hebbian Plasticity in Random Networks." *NeurIPS* 2020. arXiv 2007.02686v5 (19 Apr 2022). Code: github.com/enajx/HebbianMetaLearning.

**What I read (2026-11-29):** the arXiv v5 PDF via text extraction, in full: §§1–5, Broader Impact and Appendix 6.1–6.4 (weight visualisation, training curves, rule ablations, co-evolving initial weights). Figures through captions and text only.

## The exact object

Every synapse has its own rule, a generalised Hebbian "ABCD" rule (Eq. 1):

  Δw_ij = η_ij · (A_ij o_i o_j + B_ij o_i + C_ij o_j + D_ij).

- **Inner loop (one lifetime of 1,000 steps):** the weights start **random** (U[−0.1, 0.1]) and change at every step by the rule above, driven only by the network's own pre- and postsynaptic activity. "During its lifetime the agent does not have access to this reward". No error, no reward, no modulator.
- **Outer loop:** an evolution strategy (Salimans et al.) searches the 5 coefficients per synapse (η, A, B, C, D) to maximise cumulative episode reward. Population 200 (car) or 500 (quadruped); α = 0.2 with decay 0.995; σ = 0.1 with decay 0.999.
- So **what is inherited is only the learning rules**. The weights are re-grown from noise in every life.

## Key results (their numbers)

- **CarRacing-v0 (pixels):** 92,690 weights (the convolutional layers are static) and 456,640 Hebbian coefficients. Hebbian 872 ± 11 against static weights 711 ± 16 over 100 rollouts, each rollout starting from different random weights. For comparison, PPO 865 ± 159 and the attention agent 914 ± 15, both cited.
- **Quadruped, 3 morphologies** (12,288 synapses, 61,440 coefficients; trained on the intact body and on right-front-leg damage):
  - seen morphologies: Hebbian 1051 ± 113 and 1019 ± 116; static 1604 ± 171 and 1431 ± 54;
  - **unseen left-front-leg damage:** Hebbian 452 ± 95 (solved); static 68 ± 56 (not solved). Variance across evolutionary runs on the unseen body is high.
- **Speed:** freezing plasticity at different times shows the weights need **30–80 Hebbian updates** to converge from noise to a working set.
- **Robustness:** after the actuators are held saturated for 100 steps, the agent recovers in about 50 steps. After a third of the weights is zeroed, it recovers within about 10 steps. The weight trajectory converges to an **attractor in weight space**; for the quadruped it is an oscillating 3-D curve under PCA. With random coefficients the trajectory has no structure.
- **Ablation (6.3):** a rule with only the A term (pure correlation) fails the car task; AD + η, ABC, ABC + η and ABCD + η all solve it. Co-evolving the initial weights does not help, and one of three car runs stalled (6.4).

## What it offers here

- **What the affective state is.** Not addressed. What is relevant is the *kind of learning*: life-time adaptation with **no evaluative signal at all**, by local rules whose effect is to settle the weights onto an attractor matched to the body the agent has. It is the cleanest existing case of "innate = learning rules, learning by living = running them".
- **Emotion as structure in a self-modifying system.** Weak support, one useful notion. The weights do not converge to a point; they settle on a body-specific *attractor in weight space* (an oscillating curve for the walker). If emotion were structure in a self-modifying system, one candidate is: which weight-space attractor the plastic system is on, and how it moves between them. The paper only shows the attractor exists and differs by body. It gives no analysis of multiple attractors within one life.
- **Learning by living from little data.** Strongest point: 30–80 updates to adapt, including to a body never seen in training. What is learned in life, however, is the agent's **own body**. That matches the project's innate body and newborn muscle patterns: a rule that calibrates the agent's own face and voice over its first sessions. It does not show learning about another agent.
- **Principle 6, L4, L12.** The inner loop reads no reward, so in *signal type* it satisfies Principle 6 exactly: there is no channel through which his smile could become credit. The risk moves to *content*. A reward-free Hebbian rule correlates whatever is active together. If his face units feed plastic synapses onto the agent's display units, the rule builds a mirror map, because people's faces co-vary in conversation. The evolved rules would also be selected *offline* to do whatever raised the outer fitness. If that fitness rewards listener-like behaviour, the rules learn to copy. Typed presynaptic sides (L2, L3) and a non-approval outer objective are both needed.

## Limits

- The tasks are single-agent motor control. "Learning" is adaptation to a fixed body within 1,000 steps, and nothing persists across lives.
- On seen bodies the Hebbian agents are worse than static ones (1051 against 1604). The authors attribute this to extra time needed to learn or a larger search space.
- No neuromodulation: the authors name it as future work, citing Backpropamine.
- 3 evolutionary runs per condition; high variance on the unseen body.

## Relation to repo notes

- **miconi-2018-differentiable-plasticity.md / miconi-2019-backpropamine.md:** there, plasticity coefficients are learned by gradient and weights are learned as well. Here the weights are random and only the rules are inherited. These are the two poles of "how much is innate".
- **critique-fast-weights.md §4(a):** that critique showed a surprise-gated memory settles in the copy basin. A reward-free Hebbian rule has the same risk by another route (co-activation), unless typed.
- **mcclelland-1995-complementary-learning-systems.md:** these are fast, local, unsupervised changes with no slow store. The 30–80-step attractor is the opposite of CLS's slow interleaved learning.
- **lottem-2018-serotonin-active-persistence.md:** not related in mechanism. Lottem's modulator acts on dwell time, not plasticity.

## Verdict

**Adopt as evidence** that innate, meta-learned local rules can do useful learning in a life with no evaluative signal (Principle 6 compatible in type). Not a mechanism for affect. Use it as the template for "the agent learns its own body by living".
