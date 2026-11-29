# Hippocampal representation during collective spatial behaviour in bats (Forli & Yartsev 2023)

Citation: A. Forli, M. M. Yartsev. "Hippocampal representation during collective spatial behaviour in bats." *Nature* 621:796 (first page), 2023. doi:10.1038/s41586-023-06478-7. PMC10533399.

Why this source: the task named Danjo, Toyoizumi & Fujisawa 2018 ("Spatial representations of self and other in the hippocampus", Science 359:213-218) and Omer, Maimon, Las & Ulanovsky 2018 ("Social place-cells in the bat hippocampus", Science 359:218-224). **Neither was read.** Both are paywalled at Science and not in PMC; the author copies found by search (toyoizumilab.riken.jp, weizmann.ac.il, and a copy on confluence.cornell.edu) are blocked by this session's network policy. I read this open primary paper and zhang-kropff-2024-social-vector-cells.md instead, as the best open primary texts on self and other in the hippocampus. Nothing below about Danjo or Omer is claimed.

What I read: PMC full text via the NCBI BioC API, in full: Abstract, all Results sections, Discussion, figure captions; Methods sections skimmed (behavioural set-up, social modulation analyses, object control, simulations of conjunctive cells). Extended Data figures not seen.

## The design
- Groups of 5-7 Egyptian fruit bats flew freely in a large room with one or more food sources, tracked by a real-time location system. 77 ± 41 flights per hour per bat; 87 sessions, 13 bats. Wireless tetrode recordings of dorsal CA1 and CA2 (254 single units over 46 sessions, 5 bats) and wireless calcium imaging (3 bats, 57-151 ROIs per field).
- Behaviour self-organised: a tiny fraction of possible group configurations was occupied (7.2 × 10⁻³ of possible states visited); individual resting sites and pairwise proximity preferences stable across days (C_self = 0.70 ± 0.05, C_others = 0.37 ± 0.10).
- About half of 57,806 flights landed near another bat ("social" flights), half far from any bat, with overlapping trajectories: a natural dissociation of social from spatial variables.

## Key results
- Spatial coding: 73% of flight-active cells spatially informative in 2-D (108/147), 72% along flight paths, mostly at take-off and landing; stable within session (Spearman 0.73 ± 0.21).
- **Social modulation independent of position**: a GLM with the social/non-social factor beat position-only models for 89% of cells (144/162); with stringent controls on position, heading and acceleration, 23% (31/135) of cells still changed firing between social and non-social flights.
- **Conspecific vs object**: with a remotely moved Styrofoam ball, 28% (29/103) of cells were bat-modulated and 16% (14/86) object-modulated, with small overlap; responses differed between bat and object in 84% of bat-modulated cells.
- **Identity**: 41% (58/142, stringent criteria) were modulated by the presence of a specific target bat at the landing spot, more than by any bat (P = 5 × 10⁻¹⁴) and far less by other bats (P = 9.5 × 10⁻¹¹). Target bats were more often socially close to the recorded bat (P = 0.03). Most such cells responded at one location for one bat: a conjunctive code of place × identity. Present 2 days after joining the group; not explained by reward (removing reward flights changed 41% to 38%).
- **Others' movement while stationary**: 72% of cells (128/177) were modulated around other bats' take-offs, mostly by transient suppression, partly aligned with others' echolocation, but carrying little identity information (8-10% selective).
- Population: ~15 socially modulated cells decode social vs non-social landing at ~90%; the same cells decode landing position at ~70%. Socially modulated cells are anatomically dispersed.

## What it offers the emotion engine
- **What the state is.** The hippocampal code in a natural group is **conjunctive**: one's own position bound with who is where (identity × place), not a separate map for the other. That supports a TEM-style p = structure ⊗ content binding where "content" includes partner identity.
- **How emotion could form in it.** Not addressed; the modulation is "social", tied to proximity preference, not to affect.
- **Reading the other through one's own body.** Weak support for "the partner on the same map by the same machinery": identity coding is strong **during the self's own movement toward others**, and weak when the self is still and others move. The other enters as content bound to the self's trajectory, more than as a second position path-integrated by the same machinery.
- **Coupling to a frozen LM.** None.
- **Learning from little data.** Identity-specific responses within 2 days in a new group, with no change in magnitude afterwards.

## What it cannot do
- Correlational; no manipulation. Social and spatial variables are disentangled statistically. Bats rely on cues (echolocation) that do not map to a face-and-voice dyad.
- It does not show allocentric "social place cells" for the other's position (that is Omer 2018's claim, not read here).

## Relation to existing repo notes
- **locatello-2020-slot-attention.md** and **symmetry-no-copy-synthesis.md**: the brain's solution here is binding the other as identity-tagged content to one's own map, not a symmetric second slot updated by the same dynamics. That avoids the self-other symmetry hazard those notes describe.
- **lanillos-2020-robot-self-other-distinction.md**: attribution of a sensory change to self or other is a precondition for binding identity to content; this paper shows the hippocampus carries that distinction.

## Verdict
watch (evidence). Conjunctive self-place × other-identity coding, strongest in self-generated approach. It argues against literally running the partner on a duplicate of the self's map.
