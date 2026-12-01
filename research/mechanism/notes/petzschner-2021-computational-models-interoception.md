# Petzschner, Garfinkel, Paulus, Koch & Khalsa 2021: "Computational models of interoception and body regulation" (read in the original, 2026-12-01)

Frederike H. Petzschner, Sarah N. Garfinkel, Martin P. Paulus, Christof Koch, Sahib S. Khalsa. *Trends in Neurosciences* 44(1):63–76 (2021). doi:10.1016/j.tins.2020.09.012. PMC8109616 (author manuscript), PMID 33378658.
URL read: https://pmc.ncbi.nlm.nih.gov/articles/PMC8109616/

**How it was read.** Two fetch-tool passes over characters 0–100,000. That covers the body, glossary, figure legends, Outstanding Questions and Concluding remarks; the unread tail is references. The tool returns short verbatim quotes plus a model-written account. An earlier round (research/stephan-2016-allostatic-self-efficacy.md) recorded this paper as unreachable; it is reachable now through the fetch tool.

## What it is / claims (exact)
- **A review. It has no equations.** The tool found no equations and no Boxes in the PMC text.
- **Structure.** "From reflexes to flexible, adaptive control" leads into three model families:
  - "Computational models of interoception";
  - "Computational models of homeostatic and allostatic body regulation";
  - "Computational models of forecasting".
- **Definitions (Glossary).**
  - Homeostasis: "The active processes by which a living organism maintains physiological states within a range conducive to survival..."
  - Allostasis: "The process of achieving stability, or homeostasis, by dynamically adjusting homeostatic setpoints..."
  - Interoception: "The overall process of how the nervous system senses, interprets, and integrates signals about the body..."
- **Internal model.** "The sensory-control loop can be divided into three stages". "We call this an internal model, because it refers to what the CNS computes and represents". It cites the good-regulator theorem: "every good regulator of a system must be a model of that system".
- **Actions.** "Importantly, actions can also include motor commands, if those affect the relevant internal state."
- **Homeostatic RL.** "the concept of reward in classical reinforcement learning is redefined in a homeostatic manner": drive reduction, i.e. a reduction in the distance between the current and desired internal state.
- **Allostasis as setpoint change.** "by changing the setpoints themselves (allostasis), e.g., in anticipation of a future perturbation".
- **Interoceptive active inference (IAI).** "IAI extends Predictive Coding by suggesting that the predictions themselves represent a desired future internal state." "Under active inference, agents stay alive by predicting the states that keep them alive".
- **HRL versus IAI.**
  - "the drive in HRL can be formally re-expressed as surprise in IAI".
  - "In contrast, reinforcement learning could also be performed in the absence of an explicit representation" of the desired state, which IAI requires.
- **Forecasting.**
  - "The CNS predicts not only how internal states change as a consequence of actions" (truncated).
  - Example: "when drinking is terminated minutes before any appreciable change in blood osmolarity".
  - "Yet, there are few frameworks that have formalized forecasting".
- **Cognition.** "Predictive Coding, IAI, and HRL have been used to formulate theories of emotions" and "a sense of self and embodiment". The review notes "metacognitive beliefs about the efficacy of one's own body regulation", after Stephan et al. 2016.
- **Outstanding Questions (verbatim).**
  1. "What aspects of body regulation are predetermined by evolutionary constraints and which ones are learned from experience?"
  2. "To what extent does body regulation require explicit representations of internal states?"
  3. "How do bodily signals affect neural computations in the peripheral and central nervous systems?"
  4. "What types of computational models are suitable to translate between animal and human studies?"
  5. "How can computational markers of interoception inform and improve physical and mental health?"

## Results and conditions
- There are no new results. The review confirms, from a second group, the formal identity of HRL drive with IAI surprise (D = −ln p). It does not add conditions beyond those in Keramati & Gutkin 2014.
- The text read has nothing on social or interpersonal regulation or co-regulation, nor any treatment of valence beyond "actions that reduce drive are treated as rewarding."

## Relevance to the internal-state design
- **Taxonomy for the design document.** There are three separable modules: an interoceptive estimator (Bayesian, precision-weighted), a regulator (HRL or IAI; drive = surprise), and a forecaster. The design's "learned state" is the estimator's posterior. Its "needs" are the regulator's setpoints. Allostasis is setpoint motion driven by the forecaster.
- **Explicit or implicit setpoint.** The HRL-versus-IAI distinction (Outstanding Question 2) is a real design choice. An HRL learner can regulate a bond need without representing the setpoint explicitly: the setpoint lives in the reward function. IAI needs it represented as a prediction. A satiation proof is easier with an explicit, fixed or bounded setpoint, because then the drive has a known minimum.
- **"Predetermined versus learned"** (Outstanding Question 1) is the brief's split: the drive form and setpoints are innate; the value function and the estimator are learned by living.
- **Limits.** This is a survey: no equations, and no social case. Cite it for taxonomy and open questions only.

## Sources
- https://pmc.ncbi.nlm.nih.gov/articles/PMC8109616/ (two fetch passes, 2026-12-01)
