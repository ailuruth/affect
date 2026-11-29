# Geometric hallucinations, Euclidean symmetry and input-driven neural fields (read via Tamekue, Prandi & Chitour 2022 and 2024)

## Citations and exactly what was read
- **Targets, not read.**
  - Ermentrout & Cowan, "A mathematical theory of visual hallucination patterns," *Biol. Cybern.* 34:137–150, 1979.
  - Bressloff, Cowan, Golubitsky, Thomas & Wiener, "Geometric visual hallucinations, Euclidean symmetry and the functional architecture of striate cortex," *Phil. Trans. R. Soc. B* 356:299–330, 2001 (PMC1088430).
  - Why they could not be read:
    - The PMC entry for Bressloff et al. 2001 is a scanned PDF. Through the fetch tool it returned only "Preparing to download"; through curl it returned a reCAPTCHA page.
    - The author copy (math.utah.edu) and the companion *Neural Computation* 2002 paper (smf.emath.fr) are on hosts outside this session's network allowlist.
  - I therefore do **not** report the shift-twist action on ℝ²×S¹, the contoured and non-contoured planforms, or the axial-subgroup tables of Bressloff et al. The PMC abstract page, read through the fetch tool, says only: lateral connections are E(2)-invariant with a "shift-twist" action; weak lateral connections break a degeneracy and select even or odd eigenfunctions; the planforms are the axial subgroups of E(2) under shift-twist; together they "represent all Klüver form constants".
- **Read 1:** C. Tamekue, D. Prandi, Y. Chitour. "Reproducing sensory induced hallucinations via neural fields." arXiv 2207.03901v1 (2022). Read in full (four pages plus references).
- **Read 2:** C. Tamekue, D. Prandi, Y. Chitour. "A mathematical model of the visual MacKay effect." arXiv 2311.07338v5 (2024; *SIAM J. Appl. Dyn. Syst.*). Read:
  - the abstract, contents and §1 (introduction, including its restatement of Ermentrout–Cowan 1979 and of Nicks et al. 2021);
  - §2.2 (the retino-cortical map and binary patterns);
  - the start of §3 (stationary states; the bound µ₀ = ‖ω‖₁⁻¹ ≤ µ_c);
  - the start of §4 (exact controllability of the Amari-type control system).

  Not read: the theorems and proofs of §4–5, the numerics of §5.4, the discussion, and the appendices (including Appendix A, the E(2)-equivariance proof).

## The mathematical objects
**The spontaneous-pattern story, as restated by Tamekue et al. (2024 §1; 2022 §3).**
- Ermentrout & Cowan used "bifurcation techniques near a Turing-like instability" on the two-layer Wilson–Cowan field on ℝ². They obtained spontaneous stripes (horizontal, vertical, oblique), squares, hexagons and rectangles.
- Pulled back through the retino-cortical map re^{iθ} ↦ (log r, θ), these become Klüver's form constants (funnel, tunnel, spiral, checkerboard). Vertical cortical stripes become circles (tunnels); horizontal stripes become rays (funnels).
- In a one-layer Amari form, ∂_t a = −αa + µ ω∗f(a) + I, take a radial kernel ω whose Fourier transform ω̂ peaks at a non-zero wavenumber q_c. A Mexican hat or difference of Gaussians qualifies; a plain Gaussian does not. Then:
  - with I ≡ 0, a ≡ 0 is exponentially stable for µ < µ_c = α/ω̂(q_c);
  - at µ = µ_c, the new marginally stable states are the kernel of L a = −αa + µ_c ω∗a, i.e. combinations of cos(2π⟨ξ_j, x⟩) with |ξ_j| = q_c.
  - **The kernel's spectrum selects the wavelength.** The *symmetry* (E(2)) selects which combinations of critical wavevectors appear (the planforms).

**The input-driven regime (the authors' own results).**
- *Proposition 1 (2022), the subcritical regime.* For µ < µ₀ = α/‖ω‖₁, every bounded input I has a unique stationary output Ψ(I) = I/α + (µ/α) ω∗f(Ψ(I)). Every solution converges to it exponentially, and Ψ is bi-Lipschitz.
- *Remark 4.1 (2022), the key group-theoretic fact.* Because v ↦ ω∗f(v) commutes with E(2), "a subgroup Γ ⊂ E(2) is a symmetry group of I … if and only if it is a symmetry group of Ψ(I)". **Below threshold the field cannot break the input's symmetry.**
- *Theorem 1 (2022).* For µ < µ₀/2, a funnel input cos(λx₂) or tunnel input cos(λx₁) produces an output with exactly the same zero set, so no MacKay after-image. The MacKay effect requires the input's E(2) symmetry to be broken, for example by MacKay's "highly redundant" centre, modelled as a small localized patch εχ_Ω.
- *Numerics (2022).*
  - DoG kernel with σ₁ = 0.1 and σ₂ = 0.5, giving µ₀ = 0.217 and µ_c = 1.26; f = tanh; α = 1; µ = 0.99µ₀; ε = 0.025; domain [−10, 10]².
  - A funnel input plus a localized patch yields a superimposed tunnel-like pattern, the MacKay effect. A partial funnel input reproduces the Billock–Tsou observations.
  - This happens "quite far from the bifurcation point", and orientation-anisotropic connectivity was not needed.
- *2024.*
  - The linearised equation already reproduces the MacKay effect. The nonlinearity "only serves to dampen high oscillations".
  - The system is exactly controllable by the input I, except in particular functional frameworks.
  - The 2024 introduction contrasts this with Nicks et al. 2021 (not read), who obtained MacKay-type effects near µ_c through amplitude equations for fully distributed, state-dependent inputs.

## What it offers the engine
- **Reading the other through one's own sheet, with an exact symmetry rule.**
  - Below threshold, a field driven by a projected input returns a *unique, stable, input-shaped* pattern that keeps every symmetry the input has. Self-organisation adds only what the kernel's spectrum and the input's *broken* symmetries allow.
  - Translated to the engine: a partner's face projected onto the agent's sheet yields a pattern locked to that input. It cannot spontaneously turn into a different pattern; that requires µ near µ_c.
  - This gives one dial, excitability relative to criticality, separating two regimes. In the *perceived* regime the response is unique and input-locked. In the *self-generated* regime, near or above µ_c, patterns exist without input and the input only selects among them.
  - The mirror-touch threshold account (an over-excitable shared map; see the Banissy note) maps directly onto this dial.
- **Composition from structure.**
  - Near µ_c, which patterns can appear is fixed by group theory (the axial subgroups) and by which wavelengths the kernel passes, not by training.
  - The inventory of patterns is "free" given the symmetry and the kernel. That is the strongest version of "richness from field structure, not parameter count".
- **Little data.** A single radial kernel with a few parameters (two Gaussian widths and a gain) generates the whole repertoire.

## What it cannot do
- **It needs a large, nearly exact symmetry group.** V1 has one: retinotopy plus isotropy gives E(2), and orientation gives the shift-twist action. A somatotopic body sheet does not. Its only clear symmetry is bilateral reflection (ℤ₂), plus approximate translations along the length of a limb. Most of the planform machinery therefore has nothing to act on.
- **The patterns are periodic textures.** Emotional body maps (Nummenmaa 2014) are not stripes or hexagons; they are regional activations. No evidence was read that affective states are Turing-type patterns.
- **These papers are about vision.** Any transfer to affect is my analogy, not their claim.

## Relation to existing repo notes
- [golubitsky-2002-symmetry-perspective.md](../../golubitsky-2002-symmetry-perspective.md) (not read in the repo either) and [pecora-2014-symmetry-cluster-synchronization.md](../../pecora-2014-symmetry-cluster-synchronization.md): the same equivariant-bifurcation idea on networks, where the symmetry group of a coupling graph fixes which cluster patterns can appear. On a body graph the group is small (ℤ₂ left–right), so the predicted pattern inventory is small.
- [cohen-welling-2016-group-equivariant-cnn.md](../../cohen-welling-2016-group-equivariant-cnn.md): Remark 4.1 is the dynamical-systems twin of equivariance. A stable equivariant field map preserves input symmetry, as a G-CNN layer does.
- [banissy-ward-2013-mirror-touch-self-other.md](../../banissy-ward-2013-mirror-touch-self-other.md): its two subtypes, mirrored and anatomical, are exactly the two ℤ₂-equivariant ways of mapping another body onto one's own (identity or reflection). Its threshold account is the µ dial above.
