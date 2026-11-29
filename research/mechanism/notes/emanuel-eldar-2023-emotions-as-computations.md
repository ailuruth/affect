# Emanuel & Eldar 2023: emotions as three RL computations (value change, action advantage, uncertain prospects) whose integrals over time are moods

Emanuel, A. & Eldar, E. (2023). "Emotions as computations." *Neuroscience & Biobehavioral Reviews* 144:104977 (online 24 Nov 2022). doi:10.1016/j.neubiorev.2022.104977. PMC9805532 (author manuscript).

**What I read (2026-11-29):** the PMC author manuscript through a fetch tool that returns structured notes with short quotes. The first 100,000 characters held the whole body, §§1–9: reward, expected reward, action evaluation, uncertain prospects, mapping and moods, implications and limitations, brain implementation, relation to other theories. The next 100,000 were references only. **Not read:** the figures as images. Equations came through as transcribed text; a few symbols (the controllability term, the upper-confidence form) are only as precise as that transcription.

## The proposal
Emotions implement three classes of computation, each a standard RL quantity:
1. **Evaluating states (happiness, sadness; pleasure and pain are primary).** TD error δ = r + γV(s′) − V(s), update V ← V + ηδ. The emotion tracks **ηδ, the change in value**, not δ itself. Self-reports followed ηδ when the two were decoupled (Blain & Rutledge 2020, as cited). Mood is a discounted running sum of ηδ with persistence λ; λ = 0 gives a momentary emotion and λ → 1 a lasting mood. The mood feeds back as an emotion-congruent bias on updates (V ← V + ηδ + (1 − η)M, as transcribed). That bias is "rational" in environments with trends or correlated rewards, as in Eldar et al. 2016.
2. **Evaluating actions (anger, frustration, content, guilt, gratitude).** The advantage A(a, s) = Q(a, s) − V(s), weighted by **controllability** (the effect of the policy parameters on the outcome), drives a policy update. Anger and gratitude are advantage signals attributed to another agent's action, and they serve to change *that* agent's policy. A faster unchosen queue gives negative advantage without any prediction error.
3. **Evaluating uncertain prospects (fear, desire; anxiety, hope).** In model-based terms, the prospect deviation G = V(s) − E[V(s′)], weighted by controllability ("only … potentially controllable" prospects matter), with an upper-confidence-bound form whose width tracks uncertainty and skew. The mood is a discounted sum over future prospects, which generalises threat detection (startle, attention to threat).
- **Moods** "are constructed through temporal integration of momentary emotions". The emotion–mood boundary is a continuum of integration time, not a category.
- **Malfunction:** self-intensifying moods (mood-biased updates feeding mood) are a route to mood disorder. Learned helplessness (low controllability) predicts less anger and more resignation.
- **Stated limits:** the algorithms "likely underestimate the complexity" of the brain. Mood timescales are left open, as is "whether and how people infer specific relevant timescales". "Except for a handful of studies, most of this research has so far been qualitative." There are no new data or simulations.
- **On artificial agents:** the paper does not claim emotions must emerge in learning agents. Its normative claim is that these computations are rational for "an agent striving to maximize reward". Extending that to machines is my inference.

## What it implies for an engine where emotion must emerge
- **A label-free decomposition of "emotion" into quantities any actor-critic agent already computes:** value change (ηδ), controllability-weighted advantage, and controllability-weighted prospect deviation. Each comes with a persistence parameter that turns it into a mood. If the engine has a body-grounded value function, a policy and a forward model, these three signals exist *without any emotion variable being named*. An engine could let them form slow integrals that feed back into learning and attention. Emotion would then be **what the learner's own credit-assignment signals look like when integrated and broadcast**.
- **What would count as emergence here:** not the signals (they are defined by the RL algorithm) but (a) the *timescales* λ, learned to match the environment's trend statistics, and (b) the *feedback gains* from each integral to perception, valuation and policy, learned because they help. Neither is learned in this paper. This is where a mechanism could be new: learning how long and how widely to broadcast one's own credit signals.
- **Controllability is the extra ingredient over valence:** it separates sadness from anger and anxiety from fear. For a dyad, controllability attributed to the partner is what makes anger and gratitude (signals meant to change the partner's policy). That is a direct line to the influence routes the critiques police.

## Limits
- A review and theory; mappings to named emotions are argued, not tested; no fitted parameters; brain mappings hypothetical.

## Relation to repo notes
- eldar-2016-mood-as-momentum.md (this folder): computation 1, with its mood bias, is that paper's model.
- hernandez-marcos-ros-2024-self-learning-emotion-patterns.md (this folder): its eight clusters are shapes of (r, V) windows, i.e. mostly computation 1, with "fear" as falling V. It has no controllability term, so it cannot separate anger from sadness.
- research/dorfman-gershman-2019-controllability-pavlovian-instrumental.md and research/ligneul-2022-stress-sensitive-controllability-inference.md: controllability as a learned variable.
- research/huys-dayan-2009-bayesian-behavioral-control.md and research/maier-seligman-2016-learned-helplessness-at-fifty.md: helplessness as low inferred control.
- research/smith-ellsworth-1985-appraisal-patterns.md and research/moors-2013-appraisal-theories.md: the appraisal dimensions (pleasantness, agency, certainty) that the three computations re-express in RL terms.
