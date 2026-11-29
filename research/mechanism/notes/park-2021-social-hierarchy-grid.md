# Inferences on a multidimensional social hierarchy use a grid-like code (Park, Miller & Boorman 2021)

Citation: S. A. Park, D. S. Miller, E. D. Boorman. "Inferences on a multidimensional social hierarchy use a grid-like code." *Nature Neuroscience* 24(9):1292-1301, 2021. doi:10.1038/s41593-021-00916-3. Author manuscript PMC8759596 (the PMC record lists 2022).

What I read: the PMC author manuscript, full text obtained through the NCBI BioC open-access API (the PMC web page served a bot check). Read in full: Abstract, Introduction, all Results, Discussion; Methods sections on the hierarchy design, stimuli, training, GLM2 (hexadirectional analysis) and the cross-validation; the other Methods sections skimmed. Not read: Supplementary Figures and Tables, Extended Data figures (captions only).

## The design
- 16 entrepreneurs (face photographs) on a 4×4 hierarchy: competence rank × popularity rank, four individuals per rank level, ranks independent across dimensions. The structure, the number of ranks and the 2-D layout were never shown.
- Training: feedback on binary comparisons only between individuals one rank apart on one dimension, each dimension on a separate day (on average 2 days apart). The 2-D hierarchy is recoverable only by transitive inference within dimensions and integration across days.
- fMRI task (n = 21, passed a > 95% accuracy criterion): choose the better partner F1 or F2 for entrepreneur F0. Value = "growth potential" (GP) = the area spanned by the pair's higher rank on each dimension, never learned from feedback. Accuracy in scanner 98.68 ± 0.27%.

## The mathematical object (as analysed)
- A **2-D latent space** of individuals; an inferred trajectory from F0 to F1 (or F2) has angle θ. The hexadirectional regressor cos(6[θ_t − φ]), with the grid orientation φ estimated per participant from held-out runs as φ = (1/6) atan2(β_sin, β_cos) from a sin(6θ), cos(6θ) GLM in an entorhinal ROI; tested on the left-out runs (and across days). Control periodicities 4, 5, 7, 8.
- RSA: Mahalanobis pattern distance between faces against Euclidean distance in the true 2-D hierarchy.

## Key results
- HC and EC pattern dissimilarity scales with 2-D Euclidean distance (p < 0.001 FWE over ROIs); each 1-D distance also contributes (τ_A ≈ 0.04-0.07) but 2-D fits better. Whole-brain searchlight adds mPFC, OFC, PCC/precuneus, RSC. MDS of HC patterns recovers the layout.
- Hexadirectional modulation for **inferred, never-travelled** trajectories, aligned to the cross-validated EC grid orientation, in bilateral EC and mPFC (p < 0.05 TFCE), six-fold specific (4-, 5-, 7-, 8-fold n.s.; 6-fold significantly stronger). Also in TPJ and STS (theory-of-mind regions; the task requires taking F0's perspective). Consistent over 8.95 ± 0.81 days.
- Holds for pairs presented for the first time (88 novel pairs on day 1 for 17 participants).
- GP (decision value) encoded in TPJ, mPFC, EC; stronger for grid-aligned trajectories. Across participants, EC grid modulation correlates with TPJ GP effect (r = 0.58 left, 0.44 right). |GP1 − GP2| in vmPFC and EC/HC.
- No behavioural effect of grid alignment on RT or accuracy (little behavioural variance).
- The authors' caveat: training encouraged treating ranks as equally spaced; participants could have solved the task with two 1-D number lines, so the 2-D code is not demanded by the task.

## What it offers the emotion engine
- **What the state is.** Evidence that humans place discrete social entities (people) at positions in a learned low-dimensional relational space and reuse a grid-like code to compute relations never experienced. It supports "people on a map" as a format for the agent's knowledge of persons, not for its own momentary affect.
- **How emotion could form in it.** Not addressed: the dimensions are task-defined ranks (competence, popularity), not affect.
- **Reading the other through one's own body.** The perspective-taking result (TPJ, STS aligned with the EC grid when choosing on F0's behalf) suggests the same map supports evaluation from another person's position. This is evaluation from another's vantage on a shared map, not modelling the other's body.
- **Coupling to a frozen LM.** None.
- **Learning from little data.** The map was integrated from piecemeal binary comparisons on separate days and used for first-time inferences: the human brain does generalise from discrete samples into a structured space. This is the behavioural target a map mechanism should reproduce, and it involved explicit training to a > 95% criterion, not a few hours of living.

## What it cannot do
- fMRI hexadirectional signals are an indirect proxy of grid cells; it does not show neuronal grids, the mechanism of integration, or causality.
- The space is two-dimensional and designed by the experimenters to be metric; the authors cannot distinguish linear from some monotone nonlinear dimension scalings.
- No affect, no body, no dynamics.

## Relation to existing repo notes
- **social-appraisal-synthesis.md**, **zaki-2014-motivated-empathy.md**: those concern how another's emotion shapes one's own; this concerns locating others in a relational structure. A map of persons could be the substrate where the engine's per-person traces (ω, K_id in the build core) live as positions rather than as separate scalars.
- **whittington-2020-tem.md**: TEM's family-tree and transitive-inference tasks are the computational counterpart of this experiment.

## Verdict
watch (evidence, not mechanism). It shows that a grid-like code over a learned 2-D social space is used for novel inferences in humans. It does not bear on affect itself.
