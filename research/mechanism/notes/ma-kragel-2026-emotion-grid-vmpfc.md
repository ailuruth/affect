# Emotion knowledge is structured in a grid-like coordinate system in the human ventromedial prefrontal cortex (Ma & Kragel 2026)

Citation: Y. Ma, P. A. Kragel. "Emotion knowledge is structured in a grid-like coordinate system in the human ventromedial prefrontal cortex." *PLoS Biology* 24(11):e3003795, 2026. doi:10.1371/journal.pbio.3003795. PMC13739216. (Citation details as reported by the fetch below; not checked against the publisher page.)

What I read, and how: **not the raw full text.** The PMC page was behind a bot check for direct download and the NCBI BioC API had no record for it. I read it through the WebFetch tool, which passes the page through a summarising model and returns answers to questions; it declined to return the text verbatim and covered only the first 100,000 of 179,692 characters. So everything below is a model-mediated extraction of the design, analysis, results and stated limitations, with numbers as returned. Treat the numbers as provisional until checked against the PDF. Not read at all: the second part of the page (most of the Methods and the references), supplementary material.

## The design (as extracted)
- 18 analysed participants (20 recruited; 13 female; age 39.6 ± 13.2).
- Two stimulus families: morphs between emotional face photographs from the Karolinska Directed Emotional Faces set (78 photos, 26 identities, 84 face trajectories) and sequences of everyday phrases from eight settings (126 phrases, 124 phrase trajectories).
- The affective space: valence and arousal from the participants' post-scan continuous ratings; a secondary space from MDS of seven emotion-category ratings. A trajectory is the straight line between start and end stimulus in that space (the authors say this geometry is assumed).
- In-scanner task: judge whether the probed dimension (valence or arousal, randomised) increased, decreased or stayed the same over the trajectory. Four runs, about 36.5 min.

## The analysis
Standard hexadirectional method: grid orientation φ = (1/6) arctan(β_sin / β_cos) from cos(6θ), sin(6θ) regressors in training runs, tested on held-out runs; trials within ±7.5° of φ "aligned"; pattern comparisons of aligned-aligned (0° ± 15° mod 60°) vs aligned-misaligned (30° ± 15°) pairs; control periodicities 3, 4, 5, 7, 8; sign-flip tests (10,000) and bootstrap CIs.

## Key results (as extracted)
- vmPFC six-fold effect: aligned-aligned r = .0801 vs aligned-misaligned .0729, Δr = 0.0072 [0.0031, 0.0115], d = 0.78, p = .0014; stronger than other periodicities (Δr = 0.0088, p = .0005); 3-8-fold controls all n.s.
- Entorhinal cortex: no effect (Δr = −0.0002, p = .56). Hippocampus: n.s. (Δr = 0.0011, p = .16), and weaker than vmPFC.
- Holds in an MDS-of-categories space (Δr = 0.0051, p = .020) and generalises across stimulus modality in the valence-arousal space (phrase→face Δr = 0.0117, p = .023; face→phrase Δr = 0.0072, p = .020); in the MDS space only one direction generalises.
- Each participant's own ratings did not give a reliable grid effect (Δr = 0.0041, p = .062); the authors attribute this to scale-use noise.
- vmPFC patterns encode 2-D Euclidean distance (r = 0.0127, p = .0021), better than valence or arousal alone; stronger distance coding predicts more consistent judgments (β = 0.079, p = .017). The grid signal itself does not differ between consistent and inconsistent trials (BF10 = 0.45).
- Limitations stated: fMRI cannot show necessity or single-neuron periodicity; individual-specific codes not detected; cross-modal generalisation inconsistent across space definitions; the task did not require integrating the two dimensions; n = 18.

## What it offers the emotion engine
- **What the state is.** Indirect evidence that a 2-D valence-arousal knowledge space carries a grid-like code in vmPFC, as conceptual and social spaces do (constantinescu-2016-conceptual-grid.md, park-2021-social-hierarchy-grid.md).
- **How emotion could form in it.** Not addressed; the space is defined by ratings, and the effect is about knowledge of others' expressions and of situations, not about the participant's own state.
- **Reading the other through one's own body.** Faces are other people's expressions placed on the participant's own valence-arousal map, which is "the other on my map" in a weak, conceptual sense. Nothing about bodily simulation.
- **Coupling to a frozen LM.** None. **Learning from little data.** Not addressed.

## What it cannot do
- Very small effects (Δr ≈ 0.007) at n = 18, no entorhinal effect, no individual-level effect, and a dissociation between the grid signal and behaviour. Label-defined space.

## Relation to existing repo notes
- **ma-kragel-2026-emotion-map-hippocampal-prefrontal.md**: same authors; that paper's vmPFC result (best at tracking position in affective space) is consistent with this one.
- **russell-2003-core-affect.md**: tests whether the circumplex is represented as a navigable space.

## Verdict
watch (evidence; weak, and read only through a summarising tool). Relevant only as the closest existing test of "affective space has a grid-like code"; it does not bear on the mechanism the engine needs.
