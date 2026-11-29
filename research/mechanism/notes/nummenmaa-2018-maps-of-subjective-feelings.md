# Maps of subjective feelings (Nummenmaa, Hari, Hietanen & Glerean 2018)

Citation: L. Nummenmaa, R. Hari, J. K. Hietanen, E. Glerean. "Maps of subjective feelings." *PNAS* 115(37):9198–9203, 2018. doi:10.1073/pnas.1807390115. PMC6140475.

## What was read
The PMC full text (HTML converted to text locally), read in full: significance statement, abstract, introduction, Results, Discussion (including Limitations), Conclusions, Materials and Methods. Figures were seen only as captions.

**Not read:**
- the SI Appendix (Table S1 of the 100 tokens with means; Figs. S1–S5);
- the numeric RSA matrix in Fig. 4. The text reports only which RSA cells are significant, so **no RSA correlation values are given below**;
- the Zenodo datasets (not downloaded, per project rules).

## Design
- **Tokens.** 100 "core feelings" drawn from the APA glossary and supplemented with physiological states and illnesses. They fall in seven a priori groups: cognition, sensation and perception, motivation, emotion, homeostatic states, physiological processes, illnesses (with psychiatric feelings among them).
- **Participants.** 1,026 in online surveys (880 female). Each participant rated batches of 20 random tokens.
- **Experiment 1 (n = 339; 88 excluded).** Visual-analogue ratings per token:
  - how much it is felt in the body;
  - how much it is felt in the mind;
  - pleasantness;
  - controllability;
  - lapse since it was last felt.
- **Experiment 2 (n = 226; 138 excluded for moving fewer than 25 % of tokens).** A Q-sort: participants dragged all tokens into a box so that feelings that *feel* similar sit close together. Pairwise Euclidean distances were averaged, then analysed with DBSCAN clustering and t-SNE.
- **Experiment 3 (n = 461).** emBODY with a *single* blank body: colour where the state is felt. There is no separate deactivation body, unlike the 2014 study. BSMs are pixelwise t-tests with FDR correction across all pixels and tokens. BSM similarity is the Euclidean distance between unthresholded mean effect-size maps. The Methods contradict themselves on the exclusion rule ("one whole batch of 10 tokens" against batches of 20).
- **Neural similarity.** NeuroSynth reverse-inference maps for the 44 of 100 tokens that had a matching term (9,821 studies), compared by Spearman correlation across voxels.
- **Semantic similarity.** LSA plus WordNet (UMBC SimService).
- **RSA.** Correlations between the off-diagonal elements of nine similarity matrices.

## Results (main-text statements)
- All feelings carried salient mental and bodily components, and the strength of the two was linearly related, with separate regression lines for two big clusters. Almost every feeling was valenced. Emotional intensity tracked both mental and bodily intensity. Unpleasant feelings were felt as less controllable than pleasant ones, and bodily feelings as less controllable than mental ones.
- **Five clusters:**
  - positive emotions;
  - negative emotions;
  - cognitive processes;
  - somatic states and illnesses;
  - homeostatic states.
- **The t-SNE map.** The vertical axis follows mental intensity and the horizontal axis follows valence. Bodily intensity sits in the bottom corners, with positive emotions and illnesses on the anti-diagonal. Split-half reliability of the feeling space is 0.94 (Spearman).
- "Almost all feeling states were associated with a unique, discernible bodily sensation map", including "purely cognitive" states such as attending and reasoning. t-SNE on the BSMs themselves gives "a linear continuum along the distributed versus focal fingerprints".
- **RSA (significance only, FDR):**
  - The felt (Q-sort) similarity is associated with every basic dimension, with the BSMs and with semantics.
  - The BSMs are associated with every other dimension except controllability and lapse.
  - Neural similarity is associated with bodily saliency, the BSMs and semantics.
  - There was **no** association between subjective feeling space and neural similarity.

## Authors' stated limits
- The tokens are crude.
- Bodily feedback cannot be the sole contributor. The authors cite pure autonomic failure and complete bilateral insula lesions, neither of which abolishes emotion.
- The link between body maps and neural maps is limited by fMRI resolution and NeuroSynth's univariate nature.
- "we cannot ascertain how closely the self-reported subjective sensations associate with the underlying neural and cognitive machinery".

## What it offers the engine
- **What the state is.** The body sheet carries *every* feeling, not just emotions. Hunger, fever, thinking and attending all have bodily fingerprints, and these lie on a continuum from focal to distributed. This supports a single body-sheet state shared by homeostatic, somatic, cognitive and affective states. That matches the brief's "innate: a body to regulate". Emotion would then be one region of a larger feeling space over the same sheet, with no separate emotion module.
- **How emotion could form in it.** The organising axes that come out are valence and mental-versus-bodily salience, not discrete patterns. A body field would need a readout of "how much is in the body" against "how much is elsewhere". That readout is a global integral over the sheet, the kind of quantity a field makes cheap.
- **Reading the other.** The authors argue that our own feeling dimensions "provide the anchors against which to attribute mental states of other beings". They argue it; they do not test it here.
- **Learning from little data.** A shared sheet for 100 states, with focal-to-distributed structure, means states could be learned as patterns on a fixed sheet rather than as new channels.

## What it cannot do
- It is all self-report and all group-level. No physiology was measured. The neural comparison is meta-analytic and coarse, and it fails for mental states.
- The bodily maps of cognitive states ("reasoning" felt in the head) show how much of the emBODY signal can be *where people locate a process*. That strengthens the objection that the 2014 emotion maps are partly conceptual.
- Bodily maps are only one determinant of felt similarity among several. A body-field state alone would not reproduce the feeling space.

## Relation to existing repo notes
- [nummenmaa-2014-bodily-maps.md](nummenmaa-2014-bodily-maps.md): the same instrument, extended from 14 states to 100. It shows that maps are not specific to emotions.
- [barrett-simmons-2015-epic-interoceptive-predictions.md](../../barrett-simmons-2015-epic-interoceptive-predictions.md), [seth-2013-interoceptive-inference.md](../../seth-2013-interoceptive-inference.md): homeostatic, illness and emotional feelings sharing one space and one body is what an allostatic or interoceptive account predicts.
- [kragel-labar-2016-decoding-emotion.md](../../kragel-labar-2016-decoding-emotion.md): the five-cluster result is categorical at a coarse level. Inside "negative emotions" the paper does not show discrete sub-clusters.
- [russell-2003-core-affect.md](../../russell-2003-core-affect.md): valence comes out as the dominant axis of the whole feeling space.
