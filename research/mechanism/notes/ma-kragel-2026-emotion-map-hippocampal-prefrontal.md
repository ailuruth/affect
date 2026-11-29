# Map-like representations of emotion knowledge in hippocampal-prefrontal systems (Ma & Kragel 2026)

Citation: Y. Ma, P. A. Kragel. "Map-like representations of emotion knowledge in hippocampal-prefrontal systems." *Nature Communications* 17:1518, 2026. doi:10.1038/s41467-025-68240-z. PMC12891686.

Found by searching for any paper that maps emotion onto a hippocampal-entorhinal cognitive-map code. This is one of two such papers I found (with ma-kragel-2026-emotion-grid-vmpfc.md, same authors).

What I read: PMC full text via the NCBI BioC open-access API, in full: Abstract, Introduction, all Results, Discussion and the whole Methods (data set, ROIs, the TEM simulation and its environment, trajectory computation, PLS decoding, similarity analyses, the mixed-effects comparisons and permutation inference). Not read: Supplementary Figures 1-22 and Tables 1-6.

## The design
- Emo-FilM data (OpenNeuro ds004892, ds004872): 29 participants (of 30) watched 14 films (mean 11 min 26 s; over 2.5 h in total per person) in 4 fMRI sessions (3 T, TR 1.3 s, 2.5 mm). Emotion ratings came from 44 **other** people, continuously at 1 Hz, 3-4 raters per item and film, averaged into consensus time series.
- Targets: 13 discrete emotion categories (anger, anxiety, fear, surprise, guilt, disgust, sad, regard, satisfaction, warmheartedness, happiness, pride, love), 4 valence/arousal items, and a 2-D "affective space" from metric MDS of the category ratings' time-series correlations (1 − r); a film's trajectory = rating matrix × category MDS coordinates.
- Decoders: PLS regression (SIMPLS, 20 components) from voxel time series (hippocampus 1,816 voxels, entorhinal 711, vmPFC 5,597, amygdala) to each target, leave-one-film-out; score = prediction-outcome correlation (Fisher z). Group inference by sign-flip permutation (10,000) on linear mixed-effects contrasts; parametric bootstrap CIs.

## The TEM simulation (the mathematical object)
- TEM (whittington-2020-tem.md) trained on 16 random 11×11 grid worlds with 45-dim one-hot sensory symbols, 5 actions (up, down, left, right, stay) at equal probability, 32,000 iterations (42,000 and 50,000 as checks).
- An **emotion environment** built by the authors: the 2-D MDS space of the 13 categories discretised to 11×11 nodes; each category placed at its nearest free node (seed chosen from 500 MDS runs to match city-block distances to rating correlations); each category given a unique random one-hot symbol, other nodes random non-category symbols.
- The trained TEM walks this environment 12,100 steps (about 100 visits per node); per-category mean activations of p (400 units) and g (120 units) over the second half; then a time series for each film = rating-weighted mixture of the category activations. PLS decodes these TEM time series from BOLD.

## Key results
- Hippocampus decodes category ratings better than affective-space position: z = 0.0525 vs 0.0428, Δz = 0.0097 [0.0025, 0.0169], d = 0.49, p < .001. Its predicted-category similarity structure is hierarchical and shared across participants (full model Spearman r = .978 vs valence-only .842; .486 remains after removing valence).
- Posterior hippocampus better for fine-grained categories (Δz = 0.0101, d = 0.78, p = .003). Amygdala below posterior hippocampus for categories.
- vmPFC decodes affective-space position better than categories: z = 0.0956 vs 0.0838 (Δz = 0.0118, p = .020; the paper prints d = 0.0118 here, apparently a typo). Double dissociation with hippocampus: Δz = 0.0215, d = 0.96, p = .001. Entorhinal cortex and amygdala show no difference.
- TEM: hippocampus decodes p better than g (Δz = 0.0017, d = 0.38, p = .015), increasingly at small scales (linear contrast Δz = 0.0352, d = 1.32, p < .001), and small-scale p better in posterior than anterior hippocampus (Δz = 0.0052, d = 0.99, p = .002). vmPFC decodes large-scale g better than p (Δz = 0.0712, d = 2.67, p < .001). Controlling for decoded p reduces category decoding more than space decoding.
- Limitations the authors state: valence and arousal oversimplify; fMRI cannot see navigation dynamics; TEM is one model; RL models may fit better.

## What it offers the emotion engine
- **What the state is.** Human evidence, at fMRI level, that emotion knowledge has a TEM-like split: conjunctive, category-specific, multi-scale codes in hippocampus and a smoother low-dimensional relational code in vmPFC. It supports representing emotion concepts as "places" (conjunctions of position and content) on top of a structural code, at multiple scales.
- **How emotion could form in it.** The paper's account is that the map comes from the statistics of transitions between emotional events. But its own simulation does not show that: the environment's layout was **imposed** from the MDS of emotion-category ratings (labels), and categories were given unique symbols. TEM learned nothing about which emotions neighbour which; the authors placed them. So the paper shows that TEM activations on a label-derived layout predict BOLD, not that emotion places emerge from bodily transitions.
- **Reading the other through one's own body.** Not addressed; ratings were other people's consensus, so the "emotion" decoded is the films' conventional emotional content, not participants' own felt state.
- **Coupling to a frozen LM.** None.
- **Learning from little data.** Not addressed.

## What it cannot do
- Effect sizes are very small in absolute terms: decoding correlations of 0.04-0.10 and differences of 0.002-0.07 (in z units), across 29 people and 2.5 h of data each. They show where information lies, not that a map dominates the code.
- Everything is label-based: targets are category and valence/arousal ratings; the TEM layout is label-based. Under the engine's Principle 1-2 none of this machinery can be used as is; only the representational claim transfers.
- Passive viewing; no body measures; no dyad.

## Relation to existing repo notes
- **russell-2003-core-affect.md**, **barrett-constructed-emotion.md**, **adolphs-2017-emotion-states-concepts-experiences.md**: the hippocampal result (category structure not reducible to valence and arousal) sides with structured concepts over a 2-D core alone; the vmPFC result supports a 2-D relational space at a coarser scale. Both coexist.
- **bush-2017-distributed-affect-mvpc.md** and other decoding notes in the repo: same family of fMRI decoding evidence, here organised by TEM layers.
- **george-2021-cscg.md**: CSCG's clones would be the label-free way to get context-specific emotion places; this paper uses labels instead.

## Verdict
watch (evidence; weak). The only paper found that fits a cognitive-map model to emotion data. It supports the TEM-like factorisation for emotion knowledge in the brain, but its map is built from emotion labels and its effects are small, so it is no evidence that emotion emerges as places on a learned map.
