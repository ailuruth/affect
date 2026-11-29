# Evidence for a large-scale brain system supporting allostasis and interoception in humans (Kleckner et al. 2017)

Citation: I. R. Kleckner, J. Zhang, A. Touroutoglou, L. Chanes, C. Xia, W. K. Simmons, K. S. Quigley, B. C. Dickerson, L. Feldman Barrett. "Evidence for a large-scale brain system supporting allostasis and interoception in humans." *Nature Human Behaviour* 1:0069, 2017. doi:10.1038/s41562-017-0069. PMC5624222 (author manuscript).

## What was read
I read the PMC author manuscript through the fetch tool, which returns a model-written account with quoted sentences, not the raw text. I made two passes over the body text, which is in the page's first 100,000 characters: a general account, then targeted questions with verbatim quotes. A third pass confirmed that characters 100,000–200,000 hold only the reference list. Fetching the text directly with curl was blocked by a reCAPTCHA page. The bioRxiv PDF returned HTTP 429.

**Not read:**
- the supplementary tables and figures, including Supplementary Table 2 (percent overlap with Yeo networks) and Supplementary Figure 8;
- the exact r and n for the brain–behaviour test, which the main text does not give.

Numbers are as the fetch tool transcribed them.

## Design
- **Hypothesis from anatomy.** Macaque tract-tracing predicts a network linking:
  - visceromotor cortices: subgenual ACC (sgACC), pregenual ACC (pACC), anterior midcingulate (aMCC), and the medial and lateral ventral anterior insula (mvaIns, lvaIns);
  - the dorsal amygdala (dAmy);
  - primary interoceptive cortex, which spans the dorsal mid insula to the dorsal posterior insula (dmIns, dpIns) along a dysgranular-to-granular gradient;
  - subcortical and brainstem nuclei: hypothalamus, PAG, parabrachial nucleus, NTS.
- **Samples.** Resting-state fMRI in three samples:
  - discovery, N = 280;
  - replication, N = 270 (both drawn from the Yeo et al. 1,000-subject dataset, 3 T);
  - validity, N = 41.
- **Method.**
  - Eight 4-mm seeds; seed-based connectivity, surface-based for cortex, without global signal regression.
  - Discovery maps thresholded at p < 10⁻⁵ uncorrected.
  - Similarity between maps measured by η² (mean 0.56, SD 0.17), then k-means with k = 2.

## Results
- **Two networks.** The two clusters resemble the default mode network and the salience (ventral attention) network. The paper checks the correspondence by percent overlap with reconstructions from Yeo et al.; the values are in the unread supplement.
- **Reliability.**
  - Discovery to replication: cortical η² = 0.99 (SD 0.004); subcortical η² = 0.98.
  - Validity sample: η² = 0.84 (cortical) and 0.76 (subcortical).
- **Predicted connections.** Resting connectivity "failed to confirm only five monosynaptic connections (8 %)" of those predicted from tract-tracing: hypothalamus–dAmy, hypothalamus–dpIns, PAG–dAmy, PAG–mvaIns, NTS–sgACC. The authors summarise this as "observed 92 % of the predicted connectivity results".
- **Hubs.** "Many hubs of the allostatic/interoceptive system have been previously identified as members of the 'rich club'". The default mode and salience networks "contain the highest proportion of hubs belonging to the brain's 'rich club'". Together they form "a highly connected functional ensemble for integrating information across the brain".
- **Brain–behaviour test.**
  - Task: 90 IAPS pictures, 6 s each, with arousal rated 1–5; skin-conductance responses counted.
  - Stronger dpIns–aMCC connectivity predicted closer agreement between objective (SCR) and subjective arousal, p = 0.003.
  - The fetch tool's account mentions 66 participants with 16 excluded, while the validity sample is N = 41. I did not resolve this.
  - The authors call the test "merely a preliminary evaluation".
- **Definitions.**
  - Allostasis is "the process by which the brain efficiently maintains energy regulation in the body". "Allostasis is not a condition or state of the body".
  - "all brains accomplish the same core task … to efficiently ensure resources for physiological systems within an animal's body".
- **Somatotopy.** The fetch tool's account found **no discussion of somatotopic or topographic body maps** in the insula or elsewhere in the paper.
- **Stated limits.**
  - Homology between monkey and human regions.
  - Functional connectivity is indirect and can reflect vascular effects.
  - The fMRI was not optimised for subcortex or brainstem.
  - Anticorrelation results are disputed.
  - Electrodermal activity is "arguably too specific" a measure of sympathetic activity.

## What it offers the engine
- **What the state is.** It supports the brief's "innate body to regulate". There is one integrated system whose job is predictive body-budget regulation, and the interoceptive cortex is embedded in it. For the body-field hypothesis, though, it is mostly **evidence against a sheet**. The allostatic and interoceptive substrate described here is a *graph of hubs* (rich club, default mode plus salience network), not a topographic field. Body-part topography lives in primary somatosensory and posterior insular cortex. Integration, and whatever would make a state an emotion, happens in hubs that are not laid out like the body.
- **The architecture this suggests for a body-field engine:**
  1. a somatotopic sheet as the *input and output layer* (afference, efference, vicarious projection);
  2. a small, densely connected hub graph doing allostatic prediction over it.

  The rich structure would then come from hub-mediated *pattern completion over the sheet*, not from Turing-type self-organisation on the sheet.
- **A link to reading the other.** The brain–behaviour result concerns how well bodily arousal and felt arousal agree, i.e. how faithfully the hubs read the body. For an agent this suggests a learnable gain on sheet-to-hub readout, but the result is preliminary.

## What it cannot do
- It is resting-state correlation. It does not show what computation the network performs.
- It has nothing on emotion categories, faces or social perception directly.
- It gives no account of how a spatial body pattern is read out.

## Relation to existing repo notes
- [barrett-simmons-2015-epic-interoceptive-predictions.md](../../barrett-simmons-2015-epic-interoceptive-predictions.md): this paper is EPIC's predicted circuit tested in human connectivity. The agranular visceromotor regions are the predictors, and dmIns/dpIns is the primary interoceptive cortex.
- [craig-2009-anterior-insula-awareness.md](../../craig-2009-anterior-insula-awareness.md): Craig's posterior-to-anterior insula gradient matches the dpIns-to-vaIns axis here. Craig's "global emotional moment" in the AIC corresponds to a hub, not a map.
- [sterling-2012-allostasis.md](../../sterling-2012-allostasis.md), [ramsay-woods-2014-homeostasis-allostasis.md](../../ramsay-woods-2014-homeostasis-allostasis.md): the allostasis concept itself. This paper supplies its proposed large-scale substrate.
- [nummenmaa-2018-maps-of-subjective-feelings.md](nummenmaa-2018-maps-of-subjective-feelings.md): a domain-general hub system is consistent with homeostatic, somatic, cognitive and emotional feelings sharing one space.
