# Hebbian learning and predictive mirror neurons for actions, sensations and emotions (Keysers & Gazzola 2014)

Citation: C. Keysers, V. Gazzola. "Hebbian learning and predictive mirror neurons for actions, sensations and emotions." *Philosophical Transactions of the Royal Society B* 369(1644):20130175, 2014. doi:10.1098/rstb.2013.0175. PMC4006178.

## What was read
This is the open-access paper from the same group as the two reviews the task named: Keysers, Kaas & Gazzola 2010 (*Nat Rev Neurosci* 11:417–428) and Keysers & Gazzola 2009 (*Curr Opin Neurobiol*). I read it because neither review could be reached. Neither is open access, and the author copy of the 2010 review is on a host (pure.uva.nl) that this session's proxy refuses. **Neither of those reviews was read, so nothing here cites them.**

The PMC text was read through the fetch tool, which returns a model-written account with quoted sentences, not the raw text. That account covered sections 1–6, the whole body of the paper, but not the second half of the reference list. Figures were not seen.

## The argument and its specifics
- **The mechanism is spike-timing-dependent plasticity (STDP) applied to re-afference.**
  - When one acts, one sees and hears one's own action.
  - Premotor (PM) activity for an action phase therefore precedes the superior temporal sulcus's (STS) sensory response to that phase. This takes about 100 ms to execute and about 100 ms more for the sensory consequences to reach STS, roughly 200 ms in all.
  - STDP thus strengthens STS→PM connections from each observed phase to the motor representation of the *next* phase: "the motor and sensory delays therefore directly determine the predictive horizon of the sensorimotor connectivity".
  - Add inhibitory PM→STS feedback and the loop becomes predictive coding. PM activity during observation then reflects "an actively predicted probability distribution" over the next action.
- **Contingency, not only contiguity.** STDP "depends on both contiguity and contingency". Contiguity works on a scale of about 40 ms, contingency over about 10 minutes, the latter citing Bauer et al.
- **Sensations.**
  - Seeing others touched activates secondary somatosensory cortex, and seeing others act activates "the highest levels of the primary somatosensory cortex".
  - Felt and seen touch have similar latencies, so Hebbian pairing works within narrow windows.
  - Prediction: little predictive coding between STS and SII, because the latency differences are small.
  - The fetch tool's account found **no discussion of somatotopy** of vicarious activity in this paper.
- **Emotions.**
  - Vicarious activation is reported in the insula (disgust, pain, pleasure), rostral cingulate (pain) and striatum (reward).
  - The proposed pairing is one's own felt state with one's own facial expression. The expression is perceived through "indirect re-afference": "Parents imitate the facial expressions of their babies". Mirrors may also contribute.
  - The authors call this route possibly "less rapid than direct re-afference" because parents' imitation varies.
- **Stated limits.**
  - "We still lack single-cell recordings" showing that vicarious somatosensory or emotional fMRI activity comes from mirror-type cells.
  - The statistical premise about infants' sensorimotor contingencies is "largely untested".
- **Other predictions reported.**
  - Observation-driven PM activity should follow transition probabilities.
  - Duet pianists synchronise within 30 ms, which a predictive loop allows.
  - An fMRI comparison of human and robot actions, with r = 0.5 for the similarity measure (detail as given in the fetch tool's account).

## What it offers the engine
- **Learning the self→other map from the agent's own data.** This is the most useful point for "learns by living with one person from little data". The vicarious map onto one's own body need not be innate. It is learnable by Hebbian pairing of *one's own* felt state with *one's own* perceived expression.
  - The engine renders its own face, so it has perfect direct re-afference.
  - The partner's imitation of the agent supplies indirect re-afference.
  - After training, the partner's face drives the agent's own state, and does so *predictively*, one step ahead, by the loop delay.
- **For a body field, this supplies the learning rule for the projection.** Connections run from perceived face features to positions on the sheet. They are learned from self-generated pairings, with STDP's temporal asymmetry giving prediction rather than copy.
- **It predicts what the agent would learn from a partner who mirrors it.** If the partner imitates the agent, the indirect route strengthens. If the partner does not, only the agent's own rendering trains the map.

## What it cannot do
- This is a theoretical review. No new data on emotion were read.
- It says nothing about whether the vicarious representation is somatotopic or field-like. It describes pathways between regions (STS, PM, insula).
- A Hebbian projection trained on self-pairings risks producing a copy. Predictive, inhibitory feedback is the authors' answer; the engine's no-copy constraint would still have to be imposed separately.

## Relation to existing repo notes
- [cook-2014-mirror-neurons-origin.md](../../cook-2014-mirror-neurons-origin.md) and [heyes-2016-homo-imitans-seven-reasons.md](../../heyes-2016-homo-imitans-seven-reasons.md): the associative-learning account of mirror neurons. This paper is the same kind of account, sharpened by STDP timing and with contingency added. It answers Cooper et al.'s contiguity-only reading.
- [gergely-watson-1996-social-biofeedback.md](../../gergely-watson-1996-social-biofeedback.md) and [rayson-2017-maternal-mirroring-motor-system.md](../../rayson-2017-maternal-mirroring-motor-system.md): parental mirroring as the teacher of the infant's self–other affect map. "Indirect re-afference" here is the same proposal.
- [foundations/design-own-body-generative.md](../../foundations/design-own-body-generative.md): its weight-tied per-person response map S_j is learned from the agent's own motor variability. This paper's Hebbian re-afference is a biological precedent for learning such maps from self-generated data.
