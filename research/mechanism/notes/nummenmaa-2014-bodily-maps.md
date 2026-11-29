# Bodily maps of emotions (Nummenmaa, Glerean, Hari & Hietanen 2014)

Citation: L. Nummenmaa, E. Glerean, R. Hari, J. K. Hietanen. "Bodily maps of emotions." *PNAS* 111(2):646–651, 2014. doi:10.1073/pnas.1321664111. PMC3896150 (PNAS open access).

## What was read
The PMC full text, fetched as HTML and converted to text locally, read in full: significance statement, abstract, introduction, all Results (experiments 1–5), Discussion, Conclusions, Materials and Methods (participants, stimuli, emBODY acquisition, statistics). Figures were seen only as captions. **Not read:** the Supporting Information (Tables S1–S3 with per-emotion classifier accuracies and cross-experiment correlations; Figs. S1–S5). Every number below comes from the main text.

## Design
- **Instrument (emBODY).** Two blank 2-D body silhouettes beside a stimulus. Participants paint with the mouse where they feel activity *increasing* (left body) or *decreasing* (right body). Brush 12 px; repeated strokes raise opacity; each body is 50,364 pixels, intensity 0–100. Activation and deactivation maps were combined into one signed bodily sensation map (BSM) per participant and stimulus. The silhouettes deliberately show no organs, "to avoid triggering purely conceptual associations".
- **Experiments.**
  - 1a/b/c: emotion *words* (6 basic: anger, fear, disgust, happiness, sadness, surprise; 7 non-basic: anxiety, love, depression, contempt, pride, shame, envy; plus neutral). Finnish (n = 302), Swedish (n = 52), Taiwanese Hokkien (n = 36). Participants reported where they *typically* feel each emotion; no emotion was induced.
  - 2: guided imagery from short stories that name no feeling or bodily action (n = 108); 5 vignettes per category; vignettes validated by a separate group of 72 people.
  - 3: 10-s silent movies (n = 94); fear, disgust, happiness, sadness, neutral only (anger and surprise are hard to induce with film).
  - 4: Karolinska faces (2 male, 2 female actors per emotion). Participants painted what *the person in the picture* would feel in their body (n = 109).
  - 5: forced-choice recognition of the group-average BSMs from experiment 1a. The Results say 87 participants and the Methods say n = 72; the paper does not resolve this.
- **Statistics.** Pixelwise one-sample t-tests against zero with FDR correction at α = 0.05 (t > 1.94). Classification: PCA to 30 components, then LDA with stratified 50-fold cross-validation, repeated 100 times. "One-out" means one emotion against all others; "complete" means all emotions at once. Similarity: Spearman correlation between maps, with unpainted pixels filled with Gaussian noise, then complete-linkage hierarchical clustering.

## Results (numbers from the main text)
- **Experiment 1 (words).**
  - Basic emotions: 72 % one-out (chance 50 %), 38 % complete (chance 14 %).
  - Non-basic emotions: 72 % and 36 %.
  - All 14 states: 72 % and 24 % (chance 50 % and 7 %).
  - Clusters: one positive cluster (happiness, love, pride). Negative emotions split into anger + fear; anxiety + shame; sadness + depression; disgust + contempt + envy. Surprise joins the last cluster; neutral stays separate.
- **Language and culture.**
  - Swedish vs Finnish maps: matched emotions mean rs = 0.75, mismatched 0.36.
  - Taiwanese vs Finnish: 0.70 and 0.40.
- **Induced emotion.**
  - Stories: 79 % one-out and 48 % complete (chance 14 %).
  - Movies: 76 % and 50 % (chance 20 %).
  - Stories vs movies: mean rs = 0.79.
- **Faces of others (experiment 4).**
  - Classification: 70 % one-out and 31 % complete.
  - The maps people painted *for the person in the photo* correlated with the maps from words (rs = 0.82), stories (0.71) and movies (0.78), which other participants painted for themselves.
- **Recognising maps (experiment 5).** 46 % correct (chance 14 %): anger 58 %, surprise 54 %, disgust 43 %, sadness 38 %, happiness 22 %, neutral 99 %, fear 8 % (not above chance).
- **Across experiments 1–4.**
  - Matched-emotion rs = 0.83, mismatched 0.52.
  - LDA on the pooled data: 40 % complete (chance 14 %).
  - Training on one experiment and testing on another: above 50 % for every pair (the per-pair table is Table S3, not read).
- **Topography (the Discussion's verbal summary of Fig. 2).**
  - Most basic emotions: upper chest raised (breathing, heart).
  - Head: raised in all emotions.
  - Upper limbs: raised in anger and happiness (the approach emotions); lowered in sadness.
  - Throat and digestive tract: mainly disgust.
  - Happiness: raised all over the body.
  - Non-basic emotions: weaker maps and less spatial independence. Fear and sadness resemble their clinical variants, anxiety and depression.

## Authors' interpretation and stated limits
- They propose that emotions "are represented in the somatosensory system as culturally universal categorical somatotopic maps". The BSMs are "a compound measure of skeletomuscular and visceral sensations", one that individuals cannot separate.
- Stated limits:
  - The study "cannot completely rule out the possibility that the BSMs could nevertheless reflect conceptual associations between emotions and bodily sensations, which are independent of the culture".
  - It "cannot … establish a direct link between the BSMs and an underlying physiological activation pattern". The authors propose whole-body ¹⁵O-H₂O PET for this.

## What it offers the engine
- **What the state is.** It is the clearest published evidence that people's *reports* of emotional states have spatial structure over a body sheet. That structure is coarse and regional (chest, head, limbs, throat and gut), it is signed (raised or lowered), and it is consistent across languages and across the ways the emotion was elicited. The engine could take this as a target geometry: a latent laid out on a body mesh, whose learned patterns ought to show this kind of regional separability.
- **How emotion could form in it.** Nothing in the data says the maps form by self-organisation. They look like the sum of region-level activations (heart, breath, limb tone, gut), not like periodic or symmetry-broken patterns. What the data support is "states are separable as patterns over a body sheet". They do not support "pattern formation produces the states".
- **Reading the other through one's own body.** Experiment 4 is the relevant result. Asked what *another* person feels in their body, observers produce the same maps that people produce for their own feelings (rs 0.71–0.82). This supports reading the other as a pattern on one's own body template. It does not show that the observer's *own* body moved; the observers were asked about the other person, not about themselves.
- **Learning from little data.** One spatial template, the same in both cultures and for all four kinds of stimulus, means a fixed innate body sheet could be shared by every state, and perhaps by self and other. Only the patterns over it would need learning.

## What it cannot do
- **It is self-report about imagined or attended sensation, painted on a 2-D silhouette.** No physiology was measured. Experiment 1 asked for *typical* sensations, which is close to asking for beliefs.
- **The maps are group t-maps.** The variance within a person, across occasions, is not reported. A single person's map may be far noisier.
- **Separability is modest.** Complete classification is 24–50 % against chance levels of 7–20 %. Fear, the canonical bodily emotion, is recognised from its map at chance (8 %). Anger and fear cluster together in experiment 1. So the body map alone does not individuate emotions finely.
- **It gives no dynamics or time course.** One map is painted per stimulus.

## Relation to existing repo notes
- [kragel-labar-2016-decoding-emotion.md](../../kragel-labar-2016-decoding-emotion.md): brain decoding finds distributed, category-like patterns. This paper finds category-like patterns in *bodily report*, with accuracies of the same modest order. The caveat Kragel & LaBar give ("classifiers do not learn the essence of emotion categories") applies here too.
- [bush-2017-distributed-affect-mvpc.md](../../bush-2017-distributed-affect-mvpc.md): that study predicted valence and arousal from distributed patterns. Here the hierarchical clustering splits first by valence (one positive cluster), which is consistent with a dominant valence axis under the categories.
- [craig-2009-anterior-insula-awareness.md](../../craig-2009-anterior-insula-awareness.md) and [barrett-simmons-2015-epic-interoceptive-predictions.md](../../barrett-simmons-2015-epic-interoceptive-predictions.md): both locate feeling in the re-representation or prediction of the body. Under EPIC, maps from emotion *words* are exactly what conceptual predictions of the body would produce. The interpretation Nummenmaa et al. favour (afferent somatosensation) is not forced by these data.
- [banissy-ward-2013-mirror-touch-self-other.md](../../banissy-ward-2013-mirror-touch-self-other.md): experiment 4 is a weak, explicit, report-level analogue of vicarious somatosensation, mapped onto the other person's body rather than felt in one's own.
- [damasio-carvalho-2013-nature-of-feelings.md](../../damasio-carvalho-2013-nature-of-feelings.md): that note claims topographic body maps in the upper brainstem. This paper is the behavioural side of the same claim.
