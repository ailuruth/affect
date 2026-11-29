# Flavell, Gogolla, Lovett-Barron & Zelikowsky 2022: internal states are set by small neuron groups, broadcast by neuromodulators, and defined by five features

Flavell, S. W., Gogolla, N., Lovett-Barron, M. & Zelikowsky, M. (2022). "The emergence and influence of internal states." *Neuron* 110(16):2545–2570. doi:10.1016/j.neuron.2022.04.030. PMC9391310 (NIH author manuscript).

**What I read (2026-11-29):** the PMC author manuscript through a fetch tool that returns structured notes with short quotes, in two passes. The first 100,000 characters held the whole body: introduction, definitions and features (Fig. 1), fear as prototype, experimental approaches (Box 1), neural basis (Box 2), neuromodulation, emerging themes, open questions. The next 100,000 were references and acknowledgements only. **Not read:** figures as images. The review describes primary studies (e.g. Allen et al. 2019 on thirst), and I cite those only as the review reports them.

## What the review says
- **Definition:** an internal state is "a state that can be independently controlled and which can occur simultaneously with other states" (hunger with fear, for example). It includes brain–body loops (gut, hormones).
- **Five features (Fig. 1):** *pleiotropy* (it affects many behaviours and physiology in parallel), *persistence* (responses "outlast the termination of the stimulus"), *scalability* (responses scale with stimulus magnitude), *generalisability* (it produces responses to stimuli distinct from the original), and *valence*. Fear is the worked example: freezing scales with shock, generalises to similar tones, and outlasts the cue.
- **How states are inferred without labels:** low-dimensional embedding and clustering of posture (MotionMapper), HMMs, and MoSeq. MoSeq separated drug effects that standard assays confused and "was even able to predict drug dosage". The review's caveat: "these techniques rely on variables that are quantified and identified by the experimenter." It does not discuss GLM–HMM or rSLDS in the body. It cites Calhoun 2019 in the references.
- **Neural basis:**
  - *Small groups set states:* "Brief activation of these cells drives persistent states". Examples are AgRP (hunger, with each projection target carrying a different facet), thirst neurons, VMHvl (aggression), *C. elegans* PDF and serotonin neurons (roaming vs dwelling), and fly P1 (persistent social arousal that boosts courtship or aggression depending on context).
  - *Brain-wide effect:* as the review reports Allen et al. 2019, thirst was "widely encoded as a low-dimensional population state" across dozens of regions, and optogenetic reinstatement reproduced much but not all of it.
  - *Neuromodulation is the broadcast:* fan-in/fan-out anatomy ("receives diverse synaptic inputs and sends diffuse projections"), volume transmission persisting "100s of milliseconds to many seconds", and metabotropic cascades that outlast receptor activation. Fly Corazonin neurons integrate cAMP over minutes to switch copulation drive. CaMKII stays active for 5–7 min. Gene expression changes span hours to days (in AgRP neurons, "hundreds of genes").
- **Themes:**
  1. Parallel distributed control: one peptide (Tac2) governs aggression, persistent fear and acute fear after isolation, each in a different region.
  2. Modulators act in concert; single cells express many receptors, against "labeled lines".
  3. Mutually inhibiting populations make flip-flops (worm roaming/dwelling, sleep–wake). The authors caution these "may not generalize to internal states that exhibit continuous variation".
  4. Persistence by recurrent loops (fly pC1, pCD) and by neuromodulation. VMHdm models needed both.
- **Open questions:** are brain-wide dynamics required or a by-product? Can states "always be inferred from behavior and/or physiology?" Do optogenetic states match natural ones?

## What it implies for an engine where emotion must emerge
- **A testable checklist for "emotion-like structure":** pleiotropy, persistence, scalability, generalisation, valence. Each is a measurable property of a learned latent: does one coordinate change several output channels and the processing of several inputs; does it outlast its input; does it scale with input; does it fire to new inputs; does it carry sign. None of the ML studies in this batch tests more than two of the five.
- **Architecture in biology is innate:** the states are not learned. They are set by dedicated small populations and broadcast by slow chemistry. What is learned is their triggers and expression. For the brief this cuts both ways. Innate parts allowed are body, reflexes and newborn muscle patterns; a broadcast slow channel is part of the body in this sense (it is the chemistry). But a dedicated "fear population" would be a named emotion variable.
- **The persistence mechanism is a timescale property of the broadcast channel, not of the recurrent weights.** This agrees with Vinograd 2024 (slow transmission deletes the weight-tuning parameter). For an engine: give the body slow, diffuse, fan-in/fan-out variables (a few, each read by everything). Persistence and globality are then properties of the body. Whatever the engine learns about the world will be conditioned on them.

## Limits
- A review: qualitative, with sparse numbers. Evidence is mostly from flies, worms, fish and rodents. "Emotion" in animals is inferred from these features, which the authors acknowledge some reject.

## Relation to repo notes
- research/anderson-adolphs-2014-emotion-primitives.md: the five features are the same "emotion primitives" (Flavell et al. present them for internal states generally).
- research/nair-2023-vmhvl-line-attractor.md, research/vinograd-2024-causal-line-attractor.md, research/mountoufaris-2024-neuropeptide-line-attractor.md: the VMH line attractor is one of the review's persistence examples. Its peptide basis is the "slow broadcast" theme.
- research/marder-2012-neuromodulation-switches-circuits.md: the invertebrate foundation the review cites.
- research/lottem-2018-serotonin-active-persistence.md and research/kennedy-2020-stimulus-specific-persistent-state.md: persistence by neuromodulation and by slow synaptic channels.
- calhoun-2019-glm-hmm-internal-states.md (this folder): the unsupervised state-inference method.
