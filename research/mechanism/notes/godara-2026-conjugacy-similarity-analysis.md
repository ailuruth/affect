# Godara, Tay & Mattar 2026: Conjugacy-based Similarity Analysis (CSA), beyond DSA

Godara, P., Tay, P. S. & Mattar, M. G. "Beyond DSA: Conjugacy-based Comparison of Dynamical Systems." arXiv:2607.04493v1 (5 July 2026), q-bio.NC, preprint. https://arxiv.org/abs/2607.04493

**What I read (2026-11-29):** the main text in full (§1–6) as extracted PDF text. Not read: the appendices, including the Bernoulli-shift counterexample (App. B), the unitarity conditions (App. C), the proofs (App. H) and the pseudocode (App. I).

Found by an arXiv search for Koopman-based conjugacy and alignment. It is a recent preprint, not peer reviewed.

## The exact object

**Conjugacy:** h ∘ f = g ∘ h, with h: X → Y a bijection.

**Composition operator:** C_h: H_Y → H_X, (C_h v)(x) = v(h(x)).

**Intertwining (eq. 3–4).** Conjugacy implies C_h K_g = K_f C_h. "The intertwiner is not an arbitrary operator on observables, but specifically the composition operator induced by the same state-space map h."

**Matrix form (eq. 5–9).**
- Φ(f(x)) = F Φ(x), Ψ(g(y)) = G Ψ(y), and Ψ(h(x)) = P Φ(x).
- Then **P F = G P**; when P is invertible, G = P F P⁻¹.
- The rows of P are the pulled-back observables ψ_j ∘ h, so "P is not an arbitrary change of coordinates but the coordinate representation of a pullback".

**Why DSA fails (§3).** The orthogonal class O(m) and the class of composition operators are "not in containment in either direction".
- **Too permissive.** A composition operator "is distributive over multiplication of observable functions" (C_h(uv) = C_h u · C_h v), and a generic orthogonal matrix is not. Classical ergodic theory has systems whose *true* Koopman operators are unitarily equivalent without being topologically conjugate (Rédei & Werndl 2012; Bernoulli shifts, App. B, not read).
- **Too restrictive.** C_h is unitary only when h preserves measure.
- **Representational.** DSA compares bare arrays and ignores which subspaces (dictionaries or SVD-chosen lags) the operators live in.

**CSA (eq. 11–12).** Choose a parametric family of candidate bijections h_θ. For each θ, fit P_θ = argmin_P Σ_i ‖Ψ(h_θ(x_i)) − P Φ(x_i)‖², the finite-data projection of the pullback. Score d_CSA = inf_θ ‖P_θ F − G P_θ‖_F / ‖P_θ‖_F.
- P_θ may be rectangular, so the dictionaries can differ in size.
- CSA is not a metric, and it depends on the supplied family.

## Key results with numbers

- **Logistic-map family** f_k = kx(1 − x), with 10 values of k in [2, 4], EDMD with Fourier or Legendre dictionaries (m = 25):
  - **Conjugate twins** with h_θ(x) = x + θ sin(πx), θ up to 0.30: CSA's correlation with the reference stays ≈ 1 and it recovers θ̂ ≈ θ. DSA's correlation falls below 0.5.
  - **Same dynamics in two bases** (Fourier vs Legendre): CSA nRMSE 0.212, Pearson 0.977; DSA nRMSE 0.741, Pearson 0.671.
- **Hankel-DMD/Krylov pipeline.** Contracting linear map f_r, conjugated by h_{a,n}(x) = x − (a/2πn) sin 2πn(x − ½), with 50 trajectories of length 150 and delay 100:
  - CSA distance ≤ ~0.08 across sweeps of n and a, and ~0.02 flat across ranks 5–99;
  - DSA rises to 0.5–0.8 as the bijection departs from the identity.
- **Caveat stated by the authors.** In every experiment CSA was "given a parametric family that contains the true bijection", plus the relevant basis information.

## What it offers the engine

1. **The correct form of the hypothesis.** "Reading the other through one's own body" is not "find any C with C K_other ≈ K_self C". It is: find a *state map* h whose pullback intertwines the two operators. That forces C to be multiplicative, an algebra homomorphism of observables. This is exactly the functional-map product constraint E4 in `roufosse-2019-unsupervised-functional-maps.md`. Two literatures, shape matching and Koopman comparison, independently reach the same requirement.
2. **A recipe that handles different bodies.** The dictionaries Φ (self) and Ψ (partner) can differ in size and kind, with P_θ rectangular. The engine can keep its own body basis and a partner basis of a different dimension.
3. **A parametric, low-capacity family is the identifiability lever.** CSA works because θ ranges over a small family. For the engine, restricting h to a smooth, low-dimensional family (e.g., a monotone map per muscle group plus a sparse mixing) is the analogue. Little data is feasible only because the family is small.

## What it cannot do

- **No family given, no CSA.** It needs a candidate family containing the true map; family misspecification is "deferred". Between a human face and an agent face there is no true bijection at all, only, at best, a factor map.
- **The ergodic-theory counterexample cuts both ways.** If the partner's expressive dynamics are strongly mixing, they behave like Bernoulli-type systems. Their Koopman operators can then be unitarily equivalent to many non-conjugate systems, so operator matching says little unless the composition structure is imposed.
- **Controlled 1-D examples only.** There is no noise model, no inputs and no high-dimensional test.

## Relation to repo notes

- `ostrow-2023-dynamical-similarity-analysis.md`: the method this critiques.
- `bollt-2018-matching-dynamical-systems-koopman.md`: P F = G P with a shared dictionary is Bollt et al.'s eq. 111. CSA adds the requirement that P be induced by a state map.
- `roufosse-2019-unsupervised-functional-maps.md`: the product-preservation constraint.

## Verdict

**Adopt the clarification:** an intertwiner must be a composition operator, which is multiplicative. Any engine mechanism stated as "C K_other = K_self C" must carry this constraint, or it certifies nothing about a correspondence.
