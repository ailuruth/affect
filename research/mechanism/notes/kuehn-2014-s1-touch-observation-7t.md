# The functional architecture of S1 during touch observation, at 7 T (Kuehn, Mueller, Turner & Schütz-Bosbach 2014)

Citation: E. Kuehn, K. Mueller, R. Turner, S. Schütz-Bosbach. "The functional architecture of S1 during touch observation described with 7 T fMRI." *Brain Structure and Function* 219(1):119–140, 2014 (published online January 2013). doi:10.1007/s00429-012-0489-z. PMC3889700.

## What was read
I read the PMC full text through the fetch tool, which returns a model-written account with quoted sentences, not the raw text. It covered the first 100,000 of 186,295 characters (methods, results, and the main discussion); the rest was not read. Figures were not seen, and the numbers below are as that account transcribed them. I read this paper together with Kuehn et al. 2018, in place of the Keysers reviews, which could not be reached (see [kuehn-2018-visually-driven-maps-area-3b.md](kuehn-2018-visually-driven-maps-area-3b.md)).

## Design
- **Participants and scanning.** 15 right-handed adults analysed (16 recruited); 7 T, 1.5 mm voxels.
- **Observation run (always first).**
  - 6-s videos of paintbrushes stroking the right index finger (IF), middle finger (MF), or both (BF).
  - Control videos showed the brushes stroking the tabletop instead.
  - The hand was filmed either as one's own (first-person view) or as another's (third-person view).
  - Participants judged the roughness of the brushes.
- **Physical-touch run.** Brushes stroked the participant's own fingers in 24-s blocks, with eyes closed.
- **Suppressive interaction.** IR = 100 − (BF/(IF+MF)) × 100, the sub-additivity that marks overlapping receptive fields. An IR above zero means the response to both fingers together is smaller than the sum of the responses to each finger alone.

## Results
- **Location of the observed-touch response.**
  - Observed touch (against the no-touch videos) activated contralateral *posterior* S1, peaking in area 2: IF t = 6.05 (139 voxels); BF t = 6.27 (127 voxels); MF subthreshold.
  - No observation activity survived in an area-3b region of interest.
  - M1 showed no increase.
- **Physical touch, for comparison.** BF t = 9.37 (991 voxels), IF t = 9.03.
- **Overlap.** Observed-touch clusters overlapped physical-touch clusters for IF and MF. Overlapping voxels were present in 75–92 % of participants, depending on the finger.
- **Suppressive interaction.**
  - Physical touch: mean IR 37.2 %.
  - Observed touch overall: 50.2 % (n = 10).
  - Self-perspective observed touch: 54.9 % (n = 9).
  - Other-perspective observed touch: no group effect (only 4 individuals met criterion).
  - The authors: "the index and middle finger RFs not only shrank during physical touch perception, but also during touch observation."
- **Behaviour.** Self-perspective IR correlated with roughness accuracy (r ≈ 0.77, n = 9).
- **Stated limits.**
  - The observation and touch runs were not designed to be analogous: different stimuli, a task only during observation, different baselines.
  - Attention differed between the runs.
  - Samples were small for IR and for behaviour.
  - "Future studies should use completely analogue designs."

## What it offers the engine
- **The vicarious map has the same *interaction structure* as the self map, not just the same location.** Receptive-field sub-additivity is a lateral-interaction property: neighbouring finger representations suppress each other. It appears during observation as well as touch. If the engine's state is a field, the vicarious input should go through the *same* lateral kernel as self input. Its composition rule (here, sub-additivity of two nearby sites) then comes for free from the field.
- **The self/other perspective modulates it.** The interaction appears for one's own perspective but not robustly for another's. That is a gain or frame factor on projection, of the kind a field would need, and it is consistent with the engine's need to tell self from other.
- **The vicarious response is posterior.** Its peak is in area 2, which is higher-order and less precisely somatotopic. Read with the 2018 paper's area-3b maps, the vicarious pattern exists at several levels of the hierarchy, and it is weaker and more posterior than felt touch.

## What it cannot do
- It is touch on two fingers, not affect.
- The topography claim (IF lateral, anterior and inferior to MF) was not tested statistically, and the peak coordinates in Table 1 do not clearly show it (as the fetch tool's account noted).
- Self and other perspectives were tested on videos of a hand, not of a person.

## Relation to existing repo notes
- [banissy-ward-2013-mirror-touch-self-other.md](../../banissy-ward-2013-mirror-touch-self-other.md): this is the self–other account's substrate. The same map, with self-perspective modulation, is present in non-synaesthetes.
- [carandini-heeger-2012-normalization-canonical.md](../../carandini-heeger-2012-normalization-canonical.md): sub-additive responses at neighbouring sites are what divisive normalization over a neighbourhood produces. A body field with normalization would show this IR for self and vicarious input alike.
