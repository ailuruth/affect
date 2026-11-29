# Brunton, Budišić, Kaiser & Kutz 2022: Modern Koopman theory for dynamical systems (spectral properties, conjugacy, eigenfunctions)

Brunton, S. L., Budišić, M., Kaiser, E. & Kutz, J. N. "Modern Koopman Theory for Dynamical Systems." *SIAM Review* 64(2):229–340 (2022). arXiv:2102.12086. https://arxiv.org/abs/2102.12086

**What I read (2026-11-29), from the arXiv PDF as extracted text:**
- §1.1 (overview);
- §2.1–2.2.2 (definitions, eigenfunctions, the eigenfunction monoid, level sets, isostables and isochrons, harmonic averages);
- §4.1–4.4.2 (eigenfunctions as conjugacies, phase portraits and symmetries, Perron–Frobenius, the continuous spectrum);
- §4.5.4 (stochastic Koopman);
- §5.4–5.5 (neural networks, convergence of data-driven approximations);
- the opening of §6.1.2 (Koopman with control).

Not read: §1.2–1.5, §2.3–3.4 (DMD), §4.5.1–4.5.3, §4.6, §5.1–5.3, the rest of §6, and §7. In §4.1 the PDF text is interleaved with an embedded figure from Mauroy et al. 2013, so a few sentences there were reconstructed from fragments; I quote only what was legible.

## The exact objects

**Koopman family.** K^t g(x) = g(F^t(x)) on a space of observables G(X), such as L²(X, μ) or an RKHS. It is linear because g sits "on the outside" of the composition (eq. 2.4). The generator is the Lie derivative: L g = ∇g · f (eq. 2.10).

**Eigenfunctions** (eq. 2.12–2.31):
- K φ = λ φ, or ∇φ · f = μ φ in continuous time.
- Products of eigenfunctions are eigenfunctions: K(φ1 φ2) = λ1 λ2 φ1 φ2. The eigenfunctions form a commutative monoid under pointwise multiplication, and the eigenvalues form a multiplicative lattice (an additive lattice for the generator).
- |φ| of a complex pair is a real eigenfunction with eigenvalue Re μ.
- Level sets of |φ| are isostables; level sets of arg φ are isochrons (eq. 2.22–2.29). Sub-level sets map into each other: F(M_φ(C)) = M_φ(rC).
- Eigenfunctions on the unit circle can be computed by harmonic averages, g̃_ω = lim (1/T) ∫ g(F^t x) e^{−iωt} dt.

**Topological conjugacy** (§4.1, eq. 4.1). A homeomorphism h: X1 → X2 with h ∘ F1^t ≡ F2^t ∘ h. "The orbit structure of two topologically conjugate dynamical systems is qualitatively the same."
- Hartman–Grobman gives a local conjugacy to the linearisation. Lan & Mezić observed that h(F^t x) = e^{At} h(x) makes the components of h Koopman eigenfunctions, which extends the linearisation to the whole basin.
- On constructing conjugacies, as legible in the extracted text: "Explicit construction of conjugacies is generally a difficult task that is often eschewed when existence of conjugacy can be inferred from other properties of the system." For one-dimensional systems the construction is straightforward, but in ℝⁿ "a more delicate approach" is required, "especially when dealing with eigenvalues with nontrivial geometric multiplicity". The construction itself is attributed to [46], Bollt et al. 2018; see `bollt-2018-matching-dynamical-systems-koopman.md`.
- C^k eigenfunctions exist and are unique around stable fixed points and periodic orbits (Kvalheim et al.), "rigorously justifying their use as conjugacies".

**Symmetries** (§4.2):
- Γ-equivariance f(γx) = γ f(x) "is defined as a conjugacy" (eq. 4.6).
- Theorem 4.1: K commutes with every γ. Proposition 4.2: every eigenspace is Γ-invariant.
- Koopman matrices on symmetry-related invariant sets are similar: K_A = T_γ⁻¹ K_B T_γ (eq. 4.8, from Sinha et al.).
- Isotypic decomposition block-diagonalises DMD (Salova et al.).

**Perron–Frobenius** (§4.3). P^t is the adjoint of K^t: ⟨P^t f, g⟩ = ⟨f, K^t g⟩ (eq. 4.14). Adjoint operators "have the same spectrum, although their eigenfunctions do differ". The generator is A ρ = −div(ρ f). Ulam's method gives a stochastic-matrix approximation, and almost-invariant sets come from it.

**Continuous spectrum** (§4.4). For measure-preserving invertible dynamics, K is unitary on L²(μ), and K^n g = Σ_k e^{inω_k} P_k g + ∫ e^{inω} dE_c(ω) g (eq. 4.22). That is an atomic part (eigenfunctions, regular dynamics) plus a continuous part with no eigenfunctions.
- Absolutely continuous spectral measure ⇒ autocorrelations decay ⇒ mixing ("asymptotically equivalent to independent random variables").
- Singular-continuous measure ⇒ weak mixing.

**Stochastic Koopman** (§4.5.4). K_S^t g(x) = E_y[g(F^t_y(x))]. For an SDE dx = f dt + σ dw, the generator is L_S g = ∇g · f + ½ Tr(σ ∇²g σᵀ) (eq. 4.50).

**Control** (§6.1.2). Use the extended state x̃ = [x, u] with a shift on the input space. The Koopman operator on G(X, U) is then autonomous.

**Convergence** (§5.5):
- eDMD is a Galerkin projection. It converges in operator norm to the compression on the dictionary for ergodic dynamics "in the limit of long trajectories" (Korda & Mezić).
- Strong-operator convergence "is not enough to guarantee convergence of the spectrum"; true eigenvalues are only accumulation points of the eDMD eigenvalues.
- Harmonic averages converge at O(N⁻¹) for regular dynamics and O(N^{−1/2}) for mixing dynamics.

## What it offers the engine

1. **The precise form of the hypothesis.** Let the partner's state space be Y, the agent's X, and h: Y → X a semiconjugacy (h ∘ F_other = F_self ∘ h). Its pullback C_h g = g ∘ h satisfies **C_h K_self = K_other C_h** on observables. Taking adjoints gives **h_# P_other = P_self h_#** on densities. So the brief's "C K_other = K_self C" is exactly true for *transfer* operators with C = h_# (pushforward of beliefs about the partner into self coordinates). With Koopman operators the order reverses. [Own restatement of eq. 4.1 and 4.14.]
2. **Symmetries are a theorem, not a nuisance.** By Thm 4.1, every γ commuting with F_self gives another intertwiner γ ∘ h. The set of valid readings is a coset of the centraliser of the agent's own dynamics. Identifiability is therefore a property of the agent's own body: the fewer self-symmetries, the more determinate the reading. The repo already deliberately builds symmetries into the agent (sign twists in `symmetry-no-copy-synthesis.md`, `foundations/design-fibred-attribution-core.md`). If the agent's *flow* has those symmetries, reading by dynamics cannot resolve them. [Own inference.]
3. **For emotion in the state.** Isostables and isochrons give "how far from rest" and "what phase of an episode" as eigenfunction level sets. Almost-invariant sets of P (§4.3) are the "emotion types as metastable sets" of the repo's dynamical-systems sketch.
4. **Little data.** The heavy, data-hungry operator (K_self) can be estimated from the agent's own unlimited babbling. Only the intertwiner needs partner data.

## What it cannot do

- **Spectrum is not enough.** A spectral isomorphism need not come from a conjugacy (the review's §4.1 relies on additional regularity; Bollt et al. state it explicitly). Mixing dynamics have continuous spectrum and no eigenfunctions to match (§4.4). Noisy, irregular facial dynamics may sit mostly in the continuous part. In that part, intertwining carries far less information than in the regular part.
- **Data-driven spectra are fragile.** Convergence needs long ergodic trajectories, and spectra converge only weakly (§5.5). With hours of partner data, estimated partner eigenvalues will be biased and noisy.
- **Faces in a dyad are coupled and driven.** The skew-product and stochastic formulations exist, but a partner whose drive includes the agent breaks the "two independent systems" premise behind conjugacy.

## Relation to repo notes

- `foundations/sketches/dynamical-systems-mathematician.md` (Koopman slow coordinates; transfer-operator metastable sets) and `foundations/sketches/critique-interoception-neuroscience.md` (analog forecasting with the Koopman shift): the review supplies the definitions those sketches use.
- `golubitsky-2002-symmetry-perspective.md`, `pecora-2014-symmetry-cluster-synchronization.md` and `symmetry-no-copy-synthesis.md`: Theorem 4.1 is the Koopman form of their equivariance. Twisted intertwiners there are the same commutation algebra.
- `noether-1918-invariant-variation-problems.md` and `alet-2021-noether-networks.md`: invariant eigenfunctions (λ = 1) are conserved quantities.

## Verdict

Reference text, read in the relevant sections. It confirms that conjugacy implies intertwined Koopman (and transfer) operators. It shows that symmetry of the self dynamics makes the intertwiner non-unique by a theorem (4.1), and that continuous spectra and weak convergence limit how much a spectrum can say.
