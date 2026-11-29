# Bollt, Li, Dietrich & Kevrekidis 2018: Matching, and even rectifying, dynamical systems through Koopman eigenfunctions

Bollt, E. M., Li, Q., Dietrich, F. & Kevrekidis, I. G. "On Matching, and Even Rectifying, Dynamical Systems through Koopman Operator Eigenfunctions." *SIAM J. Applied Dynamical Systems* 17(2):1925–1960 (2018). arXiv:1712.07144v2 (6 Mar 2018). https://arxiv.org/abs/1712.07144

**What I read (2026-11-29):** from the arXiv v2 PDF as extracted text, §1–2 (background), §3 in full (Theorem 2, Corollaries 1 and 2, Examples 1–3), §4 (the EDMD-M framework, Lemma 1, Theorem 3 and its proof, the numerical implementation and the Van der Pol example), §5 (conclusion) and Appendix C (multiplicity counterexample). Read only partly: the worked examples in §3.2.1–3.3 and Appendices A–B. Figures were read through captions.

**This is the closest existing source to the hypothesis.** It learns a correspondence between two dynamical systems from **separately sampled data** of each, by intertwining their Koopman operators on a shared dictionary.

## The exact object

**Matching.** Two flows S^(1) on X and S^(2) on Y are topologically orbit equivalent if there is a homeomorphism h: X → Y with S^(2)_t(h(x)) = h(S^(1)_t(x)) for all t. The authors then call the two systems "matched".

**Theorem 2** (conjugacy transports eigenfunctions). If g^(2)_λ is a Koopman eigenfunction of system 2, then g^(1)_λ = g^(2)_λ ∘ h is an eigenfunction of system 1 *with the same eigenvalue λ*.

**Construction** (the paper "flip[s] what is usually considered known and unknown"):
- In one dimension (Cor. 1): h = g^(2)⁻¹ ∘ g^(1), given matched eigenfunctions with equal nonzero eigenvalues.
- In d dimensions (Cor. 2): stack d matched pairs into G^(1) and G^(2); if G^(2) is invertible, h = G^(2)⁻¹ ∘ G^(1) (eq. 36).
- Domain of validity: the intersection of the eigenfunctions' ranges (eq. 15, 37). The construction is local and may not be invariant under the flow.

**The obstacle: nontrivial geometric multiplicity** (§3.2, App. C). In d > 1, the eigenfunctions for one λ solve the first-order PDE ∇g · F = λ g with arbitrary initial data on a transverse section Σ, so "the set of functions G_λ ⊂ C¹ that solve Eq. (8) for each given λ ∈ ℂ may be uncountable".
- Equal eigenvalues therefore do not tell you *which* eigenfunctions match. Even matching a system to an identical copy can produce h ≠ identity (App. C, with F^(1) = F^(2) = [ax, by]).

**EDMD-M (matching EDMD, §4)** restricts the function space to fix this:
- (A1) a dictionary Ψ = (ψ_1..ψ_N) whose span U is invariant under both Koopman operators;
- (A2) the composition operator C_h φ = φ ∘ h maps U into U, with matrix H;
- (A3) linear independence;
- (A4) the coordinate projections lie in U, so P = BΨ;
- (A5) **access to one matching pair (z0^(1), z0^(2) = h(z0^(1)))**, non-degenerate for all left eigenvectors.

**Theorem 3.** Under A1–A3, with K^(1) and K^(2) diagonalisable with distinct eigenvalues:
- (i) K^(1) and K^(2) are similar;
- (ii) under A4–A5, h(z) = B V^(2)⁻¹ D V^(1) Ψ(z), where V^(i) hold left eigenvectors with matched eigenvalues and D is diagonal with D_jj = (Σ_k V^(2)_jk ψ_k(z0^(2))) / (Σ_k V^(1)_jk ψ_k(z0^(1))).

In the authors' words: "eigenfunctions … are only unique up to a constant—which must be fixed in order to perform matching", and the matching pair "can be interpreted as a pinning condition for symmetries that might be present in the systems."

**Numerical EDMD-M** (§4.4–4.5). A neural dictionary Ψ(·; θ), shared by both systems, is trained on the combined loss J = Σ ‖Ψ(x′) − K^(1)Ψ(x)‖² + ‖Ψ(y′) − K^(2)Ψ(y)‖² (eq. 110), using **independently sampled data** from each system. An inner step min_{A,B,P′} β‖P′A − B P′‖² + J(A, B, θ) (eq. 111) pushes K^(1) and K^(2) toward similarity:
- β = 100;
- SLSQP with ‖P‖²_F ≥ 1 to exclude the trivial zero solution;
- invertibility of P was not enforced, because "empirically" it held.

## Key results with numbers

- **Closed-form examples.** A 1-D quadratic system (ẋ = x², with finite-time blow-up) is matched to ẏ = y. The result is h(x) = e^{−λ/x} on each half-line (a "Cole–Hopf-type" transformation). Rectification to ẏ = 1 follows (the flow-box theorem made explicit), and a 2-D quadratic system is factorised to a diagonal linear one.
- **Van der Pol with inverted stability (μ = 1)**, matched to a conjugate copy under h_i(x_i) = ln(a + e^{b x_i}) with a = 1.2 and b = −1.5:
  - only one matching data point was used;
  - the dictionary was the constant, the two identity functions and 5 network-learned functions;
  - relative error was "about five percent for the initial conditions and then rapidly decays", averaged over 100 trajectories.
- **The authors' own limits:** "spectral matching is not sufficient for system matching in the general scenario: two systems can be related by a spectral isomorphism, but not have a spatial isomorphism". Even when one exists, "finding it through eigenfunctions is a challenge due to the geometric multiplicity". The construction is local; "how big a patch can we match" is open.

## What it offers the engine

1. **The hypothesis is a known, working construction.** Learn K_self from the agent's own trajectories and K_other from the partner's, on a shared learned dictionary, without pairs. Push them toward similarity with an intertwiner P (P K_self = K_other P). Read the correspondence off matched eigenvectors. This is "reading the other through one's own body" as an operator statement.
2. **What dynamics fix and what they leave free, made exact.** With distinct eigenvalues, dynamics determine *which* mode of yours goes with which mode of mine: equal eigenvalues mean equal timescales and frequencies. They leave **one complex scalar per mode** free, the matrix D. **One matched moment** fixes all those scalars at once. The engine's "little data" is then explicit: the structure comes from unpaired dynamics, and the calibration comes from a handful of contingent moments.
3. **What a pin is, for the engine.** A pin is one instant where the agent knows that "your state now corresponds to my state now". Candidates:
   - **being imitated** (the partner reproduces the agent's act at a known lag): ASL's richest source; `ray-heyes-2011-wealth-of-the-stimulus.md`;
   - **a shared exogenous event** (both startle to the same sound);
   - **a named act** ("that's a frown", the acquired-equivalence route).
4. **For emotion in the state.** If affect lives on the agent's slow eigenfunctions (mood as the slowest Koopman coordinates in the repo's dynamical-systems sketch), Theorem 2 transports *those very functions* to the partner: g_self ∘ h is the partner's state measured in the agent's affective coordinates. That is empathic reading as a pullback of the agent's own affect functions. It acts on functions, not states, so the agent's state is not moved: reading and expression stay separate, as D81 requires.

## What it cannot do (identifiability)

**Per-mode gain and sign are unidentifiable from dynamics** [own consequence of Theorem 3(ii)].
- For a real eigenvalue, D_jj can be any nonzero real, including −1. Dynamics alone cannot tell your smile from my "anti-smile" if the two have the same rate.
- For a complex pair, a phase is free: a time shift within the oscillation.
- Any system conjugate to a linear one in a basin (Lan–Mezić) has the conjugate centraliser, so nonlinearity within a basin does not remove this freedom.
- Only pins, or a shared input whose sign is known, fix it.

**Further limits:**
- **Multiplicity → rotations.** Repeated eigenvalues leave a free rotation within the eigenspace. A bilaterally symmetric face whose left and right halves have identical dynamics leaves the mirror-versus-anatomical reading open [own application].
- **Trivial solutions.** P = 0, and more generally maps that collapse onto an invariant set, satisfy the intertwining. A norm or coverage constraint is required (‖P‖_F ≥ 1 here).
- **Restrictive assumptions.** A finite dictionary invariant under *both* operators *and* under C_h (A1–A2), distinct eigenvalues, an exact conjugacy, and noise-free low-dimensional systems with thousands of samples. None holds between a human and an agent face. The authors call their results "preliminary" and their assumptions "significantly restrictive".
- **Non-conjugate bodies.** A human face and the agent's face are not conjugate. The relevant weaker object is a semiconjugacy, a factor map from partner to self: "I read the part of you my body can follow". The paper does not treat it.

## Relation to repo notes

- **`cook-2014-mirror-neurons-origin.md`, `ray-heyes-2011-wealth-of-the-stimulus.md`, `heyes-2016-homo-imitans-seven-reasons.md`.** ASL learns the see–do map from contingent pairs, one association per act, with no innate similarity metric. EDMD-M learns the map's *structure* from unpaired dynamics and needs pairs only to pin per-mode scalars.
  - A distinguishing prediction [own]: **crossed training (Catmur et al. 2007) should reverse the map cheaply only along dynamical symmetries** (e.g., index vs little finger, if their dynamics match). Pure ASL predicts reversal is equally easy for any pair.
  - Heyes 2016 reports "no elementally novel imitation". That counts against humans using a strong dynamics-based intertwiner, which would generalise to never-paired acts that share dynamics.
- **`foundations/sketches/critique-coupled-dynamics.md`** (the auxiliary-system generalized synchronization clone) and **`lu-bassett-2020-invertible-generalized-synchronization.md`.** Generalized synchronization yields the state the *driven* self takes. EDMD-M yields the state of the *autonomous* self that evolves like the partner. Only the latter is independent of the coupling channel's coordinates.
- **`foundations/design-own-body-generative.md`** (inverting the agent's own body model on the partner) needs the agent's renderer to produce the partner's face. EDMD-M needs only that the dynamics match.

## Verdict

**Adopt as the precise prior art for the hypothesis.** Its Theorem 3 is the identifiability statement the engine needs: structure from dynamics, one scalar per mode from pins. The hypothesis is therefore not new as mathematics. The new step would be using it as the perception mechanism, with K_self learned by self-observation and pins supplied by contingency.
