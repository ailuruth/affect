# Visually-driven maps in area 3b (Kuehn, Haggard, Villringer, Pleger & Sereno 2018)

Citation: E. Kuehn, P. Haggard, A. Villringer, B. Pleger, M. I. Sereno. "Visually-Driven Maps in Area 3b." *Journal of Neuroscience* 38(5):1295–1310, 2018. doi:10.1523/JNEUROSCI.0491-17.2017. PMC6596270.

## What was read
I read this paper in place of Keysers, Kaas & Gazzola 2010 (*Nat Rev Neurosci*) and Keysers & Gazzola 2009 (*Curr Opin Neurobiol*). Neither is open access. The author manuscript of the 2010 review (pure.uva.nl) is on a host this session's proxy refuses. This paper is the primary test of the claim at issue: that the observer's own somatotopic map carries another's touch.

The PMC full text was read through the fetch tool, which returns a model-written account with quoted sentences, not the raw text. That covered the first 100,000 of 144,522 characters: introduction, methods, results and discussion. The remainder, mostly references, was not read. Figures were not seen. Treat the numbers below as the fetch tool's transcription of the paper.

## Design
- **Participants.** 16 women (aged 20–36) in the phase-encoded study and 13 women in the blocked-design study (9 took part in both). A further 12 took part in EMG control experiments. Only women were tested, because of equipment size.
- **Scanning.** 7 T Siemens, 1.5 mm isotropic voxels, TR 2 s.
- **Felt touch.** A nonmagnetic stimulator moved sandpaper over the fingertips of the right index, middle, ring and little fingers, cycling through the fingers in 9-s steps.
- **Observed touch.**
  - The phase-encoded study showed videos of sandpaper stroking the fingertips of a hand in first-person view, palm up.
  - The blocked study rotated the same videos by 180° to give a third-person view.
  - In the control videos the sandpaper stopped about 1 cm short of the finger.
- **Analysis.** Fourier phase maps, surface-based circular-correlation searchlights, and an alignment index (AAI) between the tactile and visual finger-phase maps.

## Results
- **First-person view.**
  - Group circular correlation between the visual and tactile finger maps was k = 0.93 (SD 0.12; p < 10⁻¹⁵).
  - AAI within the tactile area-3b region of interest was 0.63 ± 0.11, against 0.49 ± 0.02 for random maps (t(15) = 4.99; p = 1.6 × 10⁻⁴).
  - The effect was significant in 13 of 16 participants.
  - The peak positions of the visual and tactile maps did not differ in x, y or z (all p > 0.28).
- **Amplitude.** Responses to observed touch were about a third of those to felt touch: 0.50 ± 0.13 % against 1.48 ± 0.25 % signal change (t(15) = 17.2).
- **Third-person view.**
  - Responses were larger in the region of the finger shown being touched than in the regions of the other fingers (t(12) = 2.88; p = 0.014).
  - The vertex-wise correlation was 0.10 for matching fingers and −0.03 for non-matching ones (p = 0.026).
  - Specificity was strongest for the little finger and weak for the index, middle and ring fingers; the ANOVA across fingers was not significant.
- **Control videos.** There was no finger-specific effect when the sandpaper stopped short of the finger (p = 0.58).
- **EMG.** Observing touch produced no muscle activation (p = 0.65), whereas instructed small movements did (p = 0.015).
- **Authors' reading.**
  - The visually driven maps are "weak but precise" and seem to "encode actual tactile contact or simulated actual contact".
  - They describe them as a modulatory "foreign source map", sharpened "on the way back down" from visual cortex.
  - They suggest a cellular basis that "would have to be empirically tested".
  - Layer distribution was "not addressed in this report".

## What it offers the engine
- **Reading the other through one's own body, made somatotopic.** This is direct evidence for the topic's hypothesis at single-finger precision. Seeing another's finger touched produces a pattern on the *observer's own* finger map, in register with felt touch (no positional shift) and at about one-third gain. It needs real contact, so it is not driven by motion in the video alone. It produces no motor output, so it is not mimicry.
- **For a body-field state, this pins down three properties of the vicarious channel.**
  1. It projects in register onto the self sheet.
  2. It is attenuated, at roughly 0.34 of felt gain.
  3. It is gated off from motor output.
- In field terms, this is a subcritical, input-locked response on the agent's own sheet (see the Tamekue note). It is a *perceived* other-pattern, not a felt or acted one.
- **Mirrored or anatomical frame.** The first-person view is anatomically congruent. The weaker third-person effect, with possible confusion over which finger is which, says the projection's frame matters.

## What it cannot do
- It concerns touch on fingers, not emotion or the face. Vicarious *affective* body maps are not shown here.
- The samples are small and women only. The effect was not found in every participant.
- It does not say whether the vicarious pattern then spreads laterally (field dynamics) or stays put. It reports where the pattern is, not how it evolves.

## Relation to existing repo notes
- [banissy-ward-2013-mirror-touch-self-other.md](../../banissy-ward-2013-mirror-touch-self-other.md): this is the "everyone has implicit vicarious somatosensation" premise, measured at fine grain. The one-third gain and the absence of motor output are the normal, non-synaesthete regime.
- [maister-2013-mirror-touch-enfacement.md](../../maister-2013-mirror-touch-enfacement.md): in mirror-touch synaesthetes, seen touch alone shifts self-face recognition. A field with a higher vicarious gain, or a weaker separation between self and other, would produce that.
- [foundations/design-own-body-generative.md](../../foundations/design-own-body-generative.md): there, the partner is inferred in a separate "other slot" of the agent's own body model. Here, in the brain, the vicarious pattern sits *on the self map itself*, weakened and kept from motor output. A field version of the engine would need the same two guards, gain and motor gating, to stay within the design's no-copy rule.
