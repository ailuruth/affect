# Organizing conceptual knowledge in humans with a grid-like code (Constantinescu, O'Reilly & Behrens 2016)

Citation: A. O. Constantinescu, J. X. O'Reilly, T. E. J. Behrens. "Organizing conceptual knowledge in humans with a gridlike code." *Science* 352(6292):1464-1468, 2016. doi:10.1126/science.aaf0941. Author manuscript PMC5248972 (Europe PMC funders' manuscript EMS71012).

What I read: the PMC author manuscript, full text, in full: Abstract, main text, figure captions 1-4. Not read: the Supplementary Materials (methods, the explanation of why hexagonal fMRI modulation is predicted, Table S1, Figs. S1-S11), which hold the details of the analysis pipeline.

## The design
- 28 participants learned, over a day of training, associations between "bird" stimuli and outcome symbols. Birds varied continuously in neck length and leg length, a 2-D conceptual space presented only as a 1-D vertical image, with no angles visible on screen.
- In the scanner (2-4 sessions over two days at least a week apart), participants watched a bird morph with a fixed neck:legs ratio (a trajectory with direction θ in bird space) and imagined the outcome if it continued. Accuracy 72.8 ± 1.0%. 0 of 28 reported thinking of the birds as a spatial map.
- Trajectory angles were sampled evenly; sin(6θ), cos(6θ) shared < 5% variance (R² < 0.02 averaged) with any visual property, outcome or accuracy.

## The mathematical object (as analysed)
The fMRI marker of grid cells (Doeller et al. 2010): BOLD modulated by cos(6[θ − φ]), where θ is movement direction and φ the grid orientation, because conjunctive grid cells fire more when movement aligns with the shared grid axes. φ is estimated in one session from the sin/cos(6θ) betas and tested in another (cross-validation); a quadrature F-test (any combination of sin and cos 6θ) defines ROIs independently of φ. Control periodicities 4, 5, 7, 8.

## Key results
- Hexagonal modulation in vmPFC (peak Z = 4.09), entorhinal cortex (Z = 4.41), OFC (Z = 4.27), PCC (Z = 4.3), retrosplenial (Z = 4.73), lateral parietal (Z = 4.96), TPJ (Z = 4.13): the network seen in spatial navigation and the default-mode network.
- Grid orientation consistent across sessions half an hour apart: vmPFC t26 = 2.61, ERH t27 = 2.36 (p < 0.05), six-fold only (all controls p > 0.15). More than a week apart: vmPFC t20 = 3.65 (p < 0.01). ERH and vmPFC share orientation (t21 = 2.18).
- Hexagonal modulation in vmPFC correlates with task performance across participants (r = 0.432, p = 0.039; consistency effect r = 0.431, p = 0.039), not with learning speed.

## What it offers the emotion engine
- **What the state is.** Evidence that a continuous, non-spatial 2-D space can be organised by the same grid-like code as physical space, without the participant conceiving it as space. If affect has a low-dimensional continuous component, a grid-like code is a candidate format for it; the paper does not test affect.
- **How emotion could form in it.** Not addressed.
- **Reading the other.** Not addressed.
- **Coupling to a frozen LM.** None.
- **Learning from little data.** One day of training on a designed 2-D space; the code then persisted for over a week.

## What it cannot do
- fMRI only; grid cells are inferred from a six-fold BOLD signature. The space was built by the experimenters to be exactly 2-D and metric, and trajectories were straight lines; it says nothing about how a structure is discovered when its dimensionality is unknown.
- Effects are modest (t ≈ 2.2-3.7, r ≈ 0.43 with n = 28).

## Relation to existing repo notes
- **russell-2003-core-affect.md** (valence-arousal as a 2-D space): if core affect is such a space, this paper is the precedent for asking whether it carries a grid-like code; ma-kragel-2026-emotion-grid-vmpfc.md asks exactly that.
- **park-2021-social-hierarchy-grid.md**: extends this from a continuous morph space to discretely sampled people and inferred trajectories.

## Verdict
watch (evidence). The founding demonstration that conceptual spaces can carry a grid-like code. Its relevance to the engine is as a precedent for the emotion studies, not as a mechanism.
