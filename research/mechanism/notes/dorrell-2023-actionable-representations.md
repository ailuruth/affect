# Actionable neural representations: grid cells from minimal constraints (Dorrell, Latham, Behrens & Whittington 2023)

Citation: W. Dorrell, P. E. Latham, T. E. J. Behrens, J. C. R. Whittington. "Actionable Neural Representations: Grid Cells from Minimal Constraints." *ICLR* 2023. arXiv:2209.15563v3 (28 Feb 2023). Code: github.com/WilburDoz/ICLR_Actionable_Reps.

What I read: arXiv v3 PDF, text-extracted. Read in full: Abstract, §1-5 (objective, the three optimality arguments, predictions, discussion), Appendix A (group and representation theory, Peter-Weyl, representational constraints, periodic vs infinite spaces), Appendix H (links to Gao et al., Whittington et al., Sorscher et al.), Appendix I (ablations), Appendix J's opening (lattice size and neuron number) and Appendix M (circles, spheres, 3-D). Skimmed only: Appendix B (numerical optimisation, GECO constraint handling, parameter values), the perturbative derivations of C-G and K-L (frequency biases, harmonic tussle, non-convexity, module angle, room geometry). Equations in the extraction lost some typesetting; the forms below are reconstructed from the text and checked against each other.

## The mathematical object
A representation g(x) ∈ ℝᴺ of a variable x (2-D position, approximated by a large torus) chosen to minimise a functional loss subject to biological constraints and an **actionability** constraint.
- **Functional loss**: L = ∫∫ exp(−‖g(x) − g(x′)‖² / 2σ²) χ(x, x′) p(x) p(x′) dx dx′, with χ(x, x′) = 1 − exp(−‖x − x′‖² / 2l²) (separate points farther apart than a resolution l) and occupancy p(x) = exp(−‖x‖² / 2L²) (only visited points matter). σ is a neural discrimination scale.
- **Biological constraints**: g_n(x) ≥ 0 for all n, x; ∫ g_n(x)² p(x) dx = 1 (bounded activity).
- **Actionability**: for every displacement Δx there is a matrix T(Δx) ∈ ℝᴺˣᴺ, independent of x, with g(x + Δx) = T(Δx) g(x). So T is a representation of the translation group. By the Peter-Weyl theorem (compact groups; hence the torus), T = S · blockdiag(I_1(Δx), …, I_D(Δx)) · S⁻¹ with real irreducible blocks, here 2×2 rotations [cos(k·Δx), −sin(k·Δx); sin(k·Δx), cos(k·Δx)]. Therefore every actionable code is
  g(x) = a_0 + Σ_{d=1..D} a_d sin(k_d · x) + b_d cos(k_d · x), with D < N/2,
  a linear mixing of a constant and D plane waves. The optimisation is over a_0, {a_d, b_d, k_d}.
- **The general recipe**: for any variable whose transformations form a group with known irreps (circle, torus, sphere via real Wigner-D matrices, 3-D), actionability turns "learn a representation" into "choose irreps and mixing coefficients".

Why grids come out (their argument, three steps):
1. **Non-negativity → a module of lattice cells.** With the simplified loss L_0 = −(1/4π²)∫∫‖g(θ) − g(θ′)‖², minimising means maximising the varying parts Σ(‖a_d‖² + ‖b_d‖²) under the budget ‖a_0‖² + Σ(…) = N, i.e. minimising the constant a_0 while keeping g ≥ 0. Harmonics push up minima, so a lattice of frequencies is cheapest; since only D < N/2 frequencies exist in the population, all cells in a module must be translated copies sharing one frequency lattice.
2. **χ and p → hexagons.** χ penalises frequencies above 1/l, p penalises frequencies below 1/L; the hexagonal lattice packs the most frequencies into that annulus.
3. **σ → multiple modules.** The population wants non-harmonically related frequencies (harmonic pairs alias more positions); single neurons want harmonic lattices for non-negativity. The "harmonic tussle" is resolved by several modules with non-harmonic ratios.

## Key results
- Optimising over actionable codes under the constraints yields multiple modules of roughly hexagonal grid cells (Fig. 2B).
- **Ablations** (small torus, Appendix I): without non-negativity, a random wavy code of non-harmonic frequencies; without the functional term, few frequencies and a large offset; without actionability, non-negative bumps with no lattice. All three constraints are needed.
- **Predictions**: neurons per module scale as N ∝ (ν/μ)² (lattice spacing over field width); modules optimally offset by small angles, about 4° (range 3-8°), matching Stensola et al. 2012 on a first look; optimal frequencies morph with room geometry (multiples of 2π/L in square rooms, Bessel zeros in circular rooms, giving wavelengths 0.82, 0.45, 0.31, 0.24, 0.19 × the diameter), matching the grid changes Stensola saw when a square was squashed.
- 3-D: the theory predicts regular 3-D lattices, but bats and mice show irregular multimodal fields like the no-actionability ablation; the authors suggest animals give up path integration in 3-D.
- Links: TEM (Whittington et al.) is "a direct application" with blurrier pressures; Gao et al. add an isotropy term, not needed here; Sorscher et al. reach hexagons via place-cell covariance, not via actionability.

## What it offers the emotion engine
- **What the state is.** A precise answer to "what does it mean for a state to be a position on a structured map": the state transforms under events by matrices that do not depend on where it is. If affect transformations formed a group, the state would be a sum of that group's irreps, and the space of possible codes would be small and analysable. This is the strongest form of "structure, not parameters" the brief asks for.
- **How emotion could form in it.** Not addressed. In this theory the code's shape comes from the group, the occupancy p(x) and the discrimination scale; places would be visited regions of the space. Occupancy shapes the code (room-geometry results), which is a formal hook for "a life lived in certain states shapes how those states are represented".
- **Reading the other through one's own body.** One formal consequence (mine, not the paper's): in an actionable code, the partner's position relative to self is T(−x_self) g(x_other) = g(x_other − x_self). The relative code is computed by applying the inverse of one's own transformation matrix to the other's code. It is invariant to joint motion, and a partner who mirrors exactly sits at relative position zero, a distinguished point. This matches the self-referenced "social-vector" coding found in mice (zhang-kropff-2024-social-vector-cells.md) and would make copying an explicit, detectable configuration rather than a hidden route.
- **Coupling to a frozen LM without text.** None.
- **Learning from little data.** Actionability means a representation is fixed once the irreps and mixing are fixed; a new location is placed by integrating the actions that reached it. Zero-shot shortcuts are the selling point. But the group must be known.

## What it cannot do
- It needs a **group**: identity, inverses, associativity, and position-independent action. Affective dynamics are dissipative (states decay toward set points), bounded and saturating; "the same body change" does not have the same effect everywhere, and changes do not in general have inverses. Such dynamics are at best a semigroup action, to which Peter-Weyl does not apply. TEM's learned W_a can handle non-group graphs (family trees), but then this paper's analytic guarantees are lost.
- Normative and abstracted from implementation: no learning rule, no noise, no sensory correction, no dynamics in time.
- The authors note phenomena it cannot predict (varying peak intensities, grids bending in trapezoids).

## Relation to existing repo notes
- **cohen-welling-2016-group-equivariant-cnn.md**, **bronstein-2021-geometric-deep-learning.md**: the authors place themselves near geometric deep learning but stress the difference: equivariant networks do not build representations in which every input transformation is a matrix on the code. **alet-2021-noether-networks.md** is the nearest learned-symmetry relative in the repo.
- **symmetry-no-copy-synthesis.md** and **locatello-2020-slot-attention.md** (the two-agent symmetry hazard): the relative-position identity above gives the same distinguished "self = other" configuration those notes warn about, but as a readable quantity.
- **whittington-2020-tem.md**: this paper explains why TEM's g becomes grid cells.

## Verdict
watch (as a test of the map hypothesis). It states exactly what has to be true for a "map" state to give zero-shot generalisation: event-transformations must act as a group on the code. The first experiment for any map design is to check, on recorded dyads, whether affective transitions compose consistently enough (loop closure) to approximate a group or a consistent graph.
