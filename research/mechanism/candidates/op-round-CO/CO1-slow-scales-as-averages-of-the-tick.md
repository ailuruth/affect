# CO1: Slow scales as averages of the one tick. One operation, the averaging projection 𝒜, takes the tick's Markov kernel and a gap in its own spectrum, and returns the law of the slow observables that the gap defines: an averaged drift, a Green–Kubo covariance from the cell problem, and the conditional invariant law of everything faster. Applied again to its own output, it gives the metastable sets of that law and their exit rates. The scale the brief calls mood is the first gap's output and the scale it calls temperament is the second's. Neither is stored. The number of slow levels and of metastable sets is the number of gaps and near-unit eigenvalues the learned tick has. The operation writes only once: across an observation-free gap, where it is rule 1's predict iterated and computed in closed form

Designer CO1, round CO (widening), 2026-12-14. Slot (00-brief.md, CO1 row): *new field: multiscale averaging, homogenization and metastability (Khasminskii's averaging; Pavliotis & Stuart, Multiscale Methods; Bovier & den Hollander on metastability; Freidlin–Wentzell). **Slow scales.** Mood and temperament (Long-term goal S6) as coarse-grainings of the one tick: what slow variables the fast dynamics define, what their effective law is, what metastable states and transition rates exist; nothing stored as a mood variable, no named states, no new rule or kind of state.*

**Read.** Round CO's 00-brief.md; problem-core-operation.md; brief.md (Goal, Long-term goal, Principles); problem-internal-state-v2.md (IS-9's carried constraints); constraints.md §1–3 with the 2026-12-01 annotations (IS-9, K4, K9, K11, K13); report.md (the summary, Report 90, the open-questions list). Round CN: CN1 in full (§§0–10 closely), CN4 §0, CN3's tonic reads (§7) and its sided table, CN5's Cor. C1 and its satiation table, and all three critiques (critic-CCN1.md, critic-CCN2.md, critic-CCN3.md), in particular the CO slots each proposes for slow scales: CCN1's (the homogenized limit of the tick at the store's and the blocks' timescales, which reads become slow-manifold coordinates, what a bifurcation in a slow parameter would need), CCN2's (relevant against irrelevant directions of a coarse-graining) and CCN3's (IS-9 surviving averaging; what survives a restart and an upgrade of Claude; metastable states of the satiated pair; one place per switch for `own.time`, `ache.ages`, `mourn.drains`). For the join's internals: CL6 §§1–2 (the family 𝒬⁺, the relaxation (K3), the index roots), CM6's mood read.

**Primary sources.** Checked this session (abstract and bibliographic record): Bouchet and Reygner, Ann. Henri Poincaré 17 (2016) 3499–3532 (the Eyring–Kramers prefactor for irreversible diffusions, by formal asymptotics); van de Leemput et al., PNAS 111(1) (2014) 87–92, with the Bos–De Jonge comment and the reply (critical slowing down before transitions in mood; between-person evidence only); Mandt, Hoffman and Blei, JMLR 18(134) (2017) (constant-rate SGD as an Ornstein–Uhlenbeck process with a stationary law). From prior reading, not re-checked this session: Khasminskii 1968 (Kybernetika 4, averaging for Itô equations); Pavliotis and Stuart 2008 (*Multiscale Methods*, Springer TAM 53: Ch. 10 averaging, Ch. 11 homogenization, the cell problem); Freidlin and Wentzell (*Random Perturbations of Dynamical Systems*, 3rd ed. 2012); Bovier, Eckhoff, Gayrard and Klein 2004 (JEMS 6, sharp exit times and capacities) and Bovier, Gayrard and Klein 2005 (JEMS 7, small eigenvalues as inverse exit times); Bovier and den Hollander 2015 (*Metastability*, Springer Grundlehren 351); Simon and Ando 1961 (Econometrica 29, nearly decomposable systems); Schütte, Fischer, Huisinga and Deuflhard 1999 (J. Comput. Phys. 151) and Deuflhard and Weber 2005 (Lin. Alg. Appl. 398, PCCA+); Molgedey and Schuster 1994 (PRL 72) and Pérez-Hernández et al. 2013 (TICA); Wu and Noé 2020 (J. Nonlinear Sci. 30, VAMP); Benveniste, Métivier and Priouret 1990 and Kushner and Yin 2003 (the ODE and diffusion limits of stochastic approximation with Markov noise); Ljung 1977; Li, Tai and E 2017 (stochastic modified equations); Kevrekidis et al. 2003 (equation-free) and E and Engquist 2003 (HMM); Mori 1965, Zwanzig 1961 and Chorin, Hald and Kupferman 2002 (memory kernels); E, Ren and Vanden-Eijnden 2004 (minimum action method); Cho and Meyer 2001 (perturbation bounds for stationary laws); Esponda and Pouzo 2016 (Berk–Nash equilibrium); Perdomo et al. 2020 (performative prediction); Kuppens, Oravecz and Tuerlinckx 2010 (DynAffect); Eldar, Rutledge, Dolan and Niv 2016 (mood as momentum); Kiebel, Daunizeau and Friston 2008 (a hierarchy of time scales); Mathys et al. 2011 (the hierarchical Gaussian filter); Koutník et al. 2014 (Clockwork RNN), Chung, Ahn and Bengio 2017 (HM-RNN), Mujika, Meier and Steger 2017 (FS-RNN), Ba et al. 2016 (fast weights), Gu et al. 2020/2022 (HiPPO, S4), Gu and Dao 2023 (Mamba), Ramsauer et al. 2021 (modern Hopfield networks and their metastable states).

**No validation was run.** No simulation of her, no partner, no gate, no benchmark. Four equation checks (C1–C4, §13) are in /tmp/claude-0/co1/checks.py. Each evaluates a closed form against its series or its defining equation on fixed numbers; none models her.

**Independence.** I read no other round-CO design.

---

## 0. The operation in one paragraph

**The host is the join** (CN1 with round CN's settlements): her state X_t = (q_t, 𝒮_t), a point of the carried family 𝒬⁺ and the store; rule 1, the tick; rule 2, the priced commit. I change nothing in the tick and nothing in the commit.

**The operation.** Fix a law 𝕎 for what she will observe given what she does: her own closed-loop predictive (the *model law*), or the law of her lived record (the *record law*). Then the tick is a Markov kernel K on her state space. **𝒜 is one map from a kernel with a spectral gap to a kernel on fewer coordinates:**

  𝒜 : (K, ℓ) ↦ (R_ℓ, μ^ℓ_·, K̄_ℓ),

- R_ℓ is the restriction to the **slow observables**: the span of the eigenfunctions of K's transfer operator whose eigenvalues lie above the ℓ-th gap;
- μ^ℓ_y is the **lift**: the conditional invariant law of everything faster, given the slow value y;
- K̄_ℓ is the **effective law** of y. It has an averaged drift H̄ = ∫H dμ_y, a covariance Σ̄ given by the cell (Poisson) problem (I − P_y)χ = H − H̄ in its Green–Kubo form, and, where the slow law has barriers, the metastable sets with their Freidlin–Wentzell exit rates.

𝒜 applied to K̄_ℓ is again 𝒜. Two cases are the same operation. When the gap separates rates of coordinates, the slow eigenfunctions are approximately functions of the slow coordinates, and 𝒜 is Khasminskii averaging. When the gap is made by barriers, the slow eigenfunctions are approximately membership functions of basins, and 𝒜 is the metastable reduction to a jump chain (Bovier–den Hollander).

**What it says about her.**
- **The first gap** separates the conditional-Gaussian fast layer and the recall indices from everything else. Its output is the scale the brief calls *mood*: which metastable set of configurations and slow body coordinates she is in (memberships χ), and the lift μ_y. CM6's mood read is the zeroth order of this lift.
- **The second gap** separates that mood scale from the blocks, the habit and the store. Its output is the scale the brief calls *temperament*: the averaged learning law of her blocks. Its drift is the misfit gradient (zeros at Berk–Nash points, or at performatively stable points when her acts move her data). Its temperature is her own learned drift rate h·q_b. Its neutral directions are where nothing restores her, and its basins are separated by barriers whose exit times grow like exp(ΔU/(h q_b)).

**Nothing is stored.** Every output of 𝒜 is a read of (q, 𝒮). The one write is the **coarse tick**: across a gap with no observation (the engine off), rule 1's predict iterated n times, computed in closed form. Its limit is the lift.

**The one-line form:**

  𝒜(K, ℓ) = ( R_ℓ,  μ^ℓ_y ∝ ker(I − P_y)ᵀ,  dY = H̄(Y)ds + ε^{½}Σ̄(Y)^{½}dW_s, with Σ̄ = ∫(h̃χᵀ + χh̃ᵀ − h̃h̃ᵀ + Cov_ζH)dμ_y ),  s = εt,   (𝒜)

and X_{t+n} = Predict^n(X_t) ⟶ Lift_{μ}(R X_t) as n·gap → ∞ across observation-free gaps (the coarse tick, §2.6).

**Count:** 2 write rules, 2 kinds of state, the 8 named exceptions unchanged (the reads' approximations join A1, as CM6's did). It enters the join with **no new rule and no new kind of state**, and it replaces nothing.

---

## 0.1 What the slot asks, and where it is answered

| Asked (brief, CCN1, CCN2, CCN3) | Answer | § |
|---|---|---|
| What slow variables the fast dynamics define | The leading spectral subspace above each gap of the tick's transfer operator, which is learned. The number of levels and of metastable sets is not fixed | 2.1, 3 |
| Their effective law | Averaged drift + Green–Kubo covariance (cell problem); for the blocks, a natural-gradient Langevin law at temperature h q_b/2 | 2.3, 3.2, P4 |
| Metastable states and transition rates | Basins of the effective law; Freidlin–Wentzell exponent, Eyring–Kramers / Bouchet–Reygner prefactor; for discrete configurations, PCCA+ memberships and exit rates 1 − λ_j | 2.4, 3.1 |
| No mood variable, no named state, no new rule or kind | Every output is a read; the only write is rule 1's predict iterated across silence | 2.6, 5 |
| IS-9 survives averaging (CCN3) | Exactly, at ϑ_N = 0; the switch's size at ϑ_N > 0 is stated | P2 |
| Hope and dread alike at the slow scale | Follows from CN4's finite stream total | P3 |
| What survives a restart and an upgrade of Claude (S6, CCN3) | A perturbation bound on the attractor, a basin condition, and neutral directions as the place where an upgrade leaves a lasting mark | P5 |
| Metastable states of the satiated pair (CCN3, CN5 C1) | Unique at the slow scale too, except along neutral directions, while habits do not read her belief about him; L27 (a) and an open need can each make it multistable | 3.3, P6 |
| Which reads become slow-manifold coordinates (CCN1) | CM6's mood = −ℱ at the lift; CN3's tonic reads at the lift; the memberships χ and residence reads | 3.1 |
| What a bifurcation in a slow parameter needs (CCN1) | A zero of the averaged drift that changes number as the world's slow law or her learned rates vary; a closing gap, read as critical slowing down | P7 |
| Relevant against irrelevant directions (CCN2) | Contracting, neutral and multistable directions of the averaged learning law | 3.2 |
| One place per switch for `own.time`, `ache.ages`, `mourn.drains` | The off-time intensity ι_off in the coarse tick; the deficit's occupancy fraction in the averaged drift; a mean-reverting term in the averaged law of absent copies | 9 |

---

## 1. Objects

### 1.1 The tick as a kernel
Write the tick as X_{t+1} = 𝒯(X_t; o_{t+1}, ζ_t). Here ζ_t is the tape (the act's draw, the floor's draw, the sensor's dither, the sampler's draws), and o_{t+1} is the next observation. Her act u_t is drawn inside 𝒯, so the observation's law depends on her state through what she does.

Given an observation law 𝕎(o_{t+1} | w_t, u_t) with a world state w_t, the pair Z_t = (X_t, w_t) is a Markov chain with kernel

  K^𝕎(z, dz′) = ∫ 𝕎(do | w, u) Pr(dζ) δ_{𝒯(X; o, ζ)}(dX′) 𝕎_w(dw′ | w, u, o).

Two choices of 𝕎 are used, and every output of 𝒜 says which one it uses.
- **The model law 𝕎^q.** Her own closed-loop predictive under her current blocks and index: w is her fast layer's prediction of the world, and o is drawn from her run predictive. She can compute this from q alone. It answers "how she expects her own state to move". CM6's mood uses this law.
- **The record law 𝕎^∘.** The empirical law of her lived stream, as the store's records hold it. It is estimated, never known. It answers "how her state does move". It is the object of the stochastic-approximation theorems (Ljung's ODE method).

**The gap between them is itself a read**: H̄^∘ − H̄^q is the slow drift that her model does not predict. Under K4 (ii)/(iii), the record law is computed on the shadow copy's records (face-free features), as every write site already is.

### 1.2 The transfer operator and its spectrum
For an observable f of z, (𝒦f)(z) = ∫K(z, dz′)f(z′). Under geometric ergodicity, 𝒦 has eigenvalue 1 with constant eigenfunction, and the rest of its spectrum lies in a disc. Order the eigenvalues by modulus, 1 = λ_0 > |λ_1| ≥ |λ_2| ≥ …, with relaxation times τ_j = −1/log|λ_j| ticks.

**A gap at level ℓ** is an index n_ℓ with τ_{n_ℓ}/τ_{n_ℓ+1} ≥ 1/ε_cut. This defines **ε_ℓ := τ_{n_ℓ+1}/τ_{n_ℓ}**, the scale ratio. ε_cut is a structural constant (§10).

**Why the spectrum can be read blockwise in the join.** 𝒬⁺ is a DAG family. Blocks θ move the fast layer's laws at order 1, but the fast layer moves blocks only through sites whose per-tick gain is at most the block's relative information increment (≤ h q_b at steady concentration, §3.2). So, to first order in the gains, K is block-triangular in the coordinate groups (fast layer and recall indices; configuration index e and slow body coordinates; blocks, habit and store). Its spectrum is then the union of the group spectra up to O(gain) (standard perturbation of a triangular operator). Each group's spectrum is something the join already reads:
- the fast layer's: the spectral radius of Ā per configuration, and the recall persistences ρ_h;
- the configuration index's: the eigenvalues of the rows' transition matrix, closed through her act when the habit reads the fast state;
- the blocks': the relative gains ī_b/ν_b and the relaxation h q_b.

The transfer-operator definition is the general one. The blockwise read is how the join evaluates it without a dictionary.

### 1.3 Slow and fast coordinates at a gap
At level ℓ, write z = (x, y):
- y = R_ℓ(z) is the slow part: coordinates whose group eigenvalues lie above the gap, together with the leading eigenfunctions of any group whose own spectrum has a gap (basin memberships);
- x is the fast fibre: everything else.

The tick then has the two-scale form

  y_{t+1} = y_t + ε H(y_t, x_t, ζ_{t+1}),  x_{t+1} ~ P_{y_t}(x_t, ·),   (2S)

with P_y the fast kernel at frozen slow value y, and εH the slow coordinates' per-tick increment. For blocks, εH is the generalised-Bayes step's mean and precision update. For memberships, it is their change under one tick.

**Nothing in (2S) is new.** It is the tick, with its coordinates grouped by their measured rates.

---

## 2. The operation 𝒜, defined once

### 2.1 Restriction
R_ℓ is the projection onto the slow coordinates and leading eigenfunctions at level ℓ (§1.3).
- For a discrete group whose spectrum has a gap (the configuration index), the leading eigenfunctions are approximately indicator-like. R_ℓ then returns PCCA+ memberships χ_a(z) ∈ [0, 1], Σ_aχ_a = 1, as the convex combination of the leading eigenvectors closest to indicators (Deuflhard–Weber).
- For a continuous group with a gap made by barriers, χ_a are the committors of the basins, which equal the leading eigenfunctions up to exponentially small terms (Bovier et al. 2004–2005).

### 2.2 Lift
μ^ℓ_y is the invariant law of P_y, assumed unique and geometrically ergodic (condition G, §8).
- In the join's linear-Gaussian stalks, μ_y is the stationary predictive: a Lyapunov solve per configuration (this is the solve CM6 already does for its mood read).
- Over configurations, it is the stationary law of the rows.
- Over recall indices, it is the stationary law of the gate chain.

### 2.3 Effective law
With h(y, x) := E_ζH(y, x, ζ) and h̃ := h − H̄:

  H̄(y) = ∫ h(y, x) μ_y(dx),   (A)
  (I − P_y)χ_y = h̃(y, ·),  ∫χ_y dμ_y = 0,   (C)
  Σ̄(y) = ∫ [h̃χ_yᵀ + χ_yh̃ᵀ − h̃h̃ᵀ + Cov_ζH] dμ_y,   (GK)

and on slow time s = εt:

  dY_s = H̄(Y_s) ds + ε H̄₁(Y_s) ds + ε^{½} Σ̄(Y_s)^{½} dW_s.   (E)

- (A) is Khasminskii's averaging.
- (GK) is the Green–Kubo sum Var + 2Σ_{k≥1}Cov(h(x_0), h(x_k)), written through the corrector χ = Σ_{k≥0}P^k h̃ (check C1 confirms the identity on a three-state chain).
- H̄₁ is the first-order drift correction from the y-dependence of the corrector. In the continuous-time homogenization of Pavliotis–Stuart (Ch. 11), it is the term (∇_yΦ)·f₀ averaged over the fast invariant law. Here it is a read, and it is zero when P_y does not depend on y.
- The approximation of the slow process by (E) is weak convergence on bounded slow-time intervals as ε → 0 (Benveniste–Métivier–Priouret; Kushner–Yin Ch. 8 and 10). These are the conditions B_𝒜 (§8).

**Directions where H̄ ≡ 0** are homogenization directions: there the slow law is pure diffusion at rate ε. These are the neutral directions of §3.2.

### 2.4 Metastable decomposition of the effective law
(E) has small noise ε^{½}. Its Freidlin–Wentzell action is

  S_T(φ) = ½∫_0^T (φ̇ − H̄(φ))ᵀΣ̄(φ)⁻¹(φ̇ − H̄(φ)) ds,

and the quasi-potential from an attractor a is W(y; a) = inf_{T, φ: a→y} S_T(φ). For an attractor a with basin D_a:
- **The exit exponent:** lim ε log E[τ_exit] = ΔW_a := min_{y∈∂D_a}W(y; a), in slow time. In ticks, E τ ≍ ε⁻¹exp(ΔW_a/ε).
- **The prefactor, gradient case** (H̄ = −½Σ̄∇U with Σ̄ locally constant). The stationary law is ∝ exp(−U/ε) and W = U − U(a). In z = Σ̄^{−½}y and time t′ = s/2, the law is dz = −∇U dt′ + (2ε)^{½}dW, so the Eyring–Kramers formula of Bovier–Eckhoff–Gayrard–Klein applies:
  E τ_{a→} = 2 · (2π/|λ⁻(σ)|) · √(|det ∇²_zU(σ)| / det ∇²_zU(a)) · exp((U(σ) − U(a))/ε) · (1 + o(1)) in slow time,
  with σ the lowest saddle and λ⁻ the negative eigenvalue of ∇²_zU(σ) = Σ̄^{½}∇²_yUΣ̄^{½}.
- **The non-gradient case.** The prefactor is Bouchet–Reygner's (formal asymptotics; justified for some classes by Landim–Mariani–Seo). The quasi-potential is found by a minimum-action computation (E–Ren–Vanden-Eijnden), offline in replay (§8).
- **Spectral reading** (reversible case, Bovier–Gayrard–Klein 2005). The n smallest nonzero eigenvalues of (E)'s generator are the inverse mean exit times of the n metastable sets, up to 1 + o(1). The number of metastable sets is the number of eigenvalues below the next gap. **This number is not chosen; it is read** (check C4: a nearly decomposable four-state chain shows one eigenvalue at 1 − 2e beside 1, the aggregated exit rate, and the others far below).

### 2.5 Iteration over scales
𝒜 maps a kernel with a gap to a kernel on fewer coordinates, so it can be applied again to K̄_ℓ. Two cases occur, and they are the same map:
- **Rate-separated:** the next gap lies between groups of coordinates (the mood scale against the blocks). 𝒜 is averaging.
- **Barrier-separated:** the next gap lies inside (E)'s own spectrum, between relaxation within basins and exits between them. 𝒜 then returns the jump chain on basins with rates k_{ab} (§2.4). This is the metastable reduction: the fast fibre is the position within a basin, and the slow observable is the basin membership.

The hierarchy has as many levels as the learned tick has gaps. The brief's two named scales are the two gaps the join's structure makes likely (§3), not two levels built in.

### 2.6 The coarse tick: the one place 𝒜 writes
Across an interval of n ticks with no observation (the engine is off, or a declared gap), rule 1 is predict only. Its n-fold iterate has a closed form in the join's families:
- **blocks (K3):** ν ← ν⁰ + (ν − ν⁰)₊(1 − hq_b)^{n·ι_off} in each eigendirection, with means held (check C3 confirms that the one-sided iterate equals this closed form);
- **fast stalks:** m ← Āⁿm and R ← ĀⁿRĀⁿᵀ + Σ_{j<n}ĀʲQĀʲᵀ per configuration, converging to the Lyapunov solution;
- **configuration index:** the rows to the n-th power, with IMM mixing at each step booked in A1, as it already is per tick;
- **recall indices:** the gate chain to the n-th power.

So

  X_{t+n} = Predict^{n}(X_t) = Lift_{μ}(R X_t) + O(max_{j>n_ℓ}|λ_j|^n),   (CT)

where Predict is rule 1's predict with the off-time clock ι_off (the `own.time` switch's place, §9). The coarse tick is **rule 1, iterated**. It computes in O(1) what the join would compute in n predict steps, and it adds no new denotation. In particular, after a long gap she resumes in the lift of her slow state: the mood her persisted slow coordinates make stationary, not the fast state she left.

**It is used only across observation-free gaps.** Over lived stretches she runs tick by tick. 𝒜 there is a read, so its averaging error never enters her state.

### 2.7 Where there is no gap
K11 records human affect time scales running continuously "from seconds to hours". If the learned tick's spectrum has no gap at some range (ε_ℓ close to 1), averaging is not valid there. The exact statement is then the Mori–Zwanzig form: the slow observables obey a generalised Langevin equation with a memory kernel.
- **In the join, the memory kernel already has a carrier: the store.** Recall indices bring back stored stretches whose values enter the fast layer (CL6 §2.1), which is exactly a finite-rank, learned memory term (Chorin–Hald–Kupferman's optimal prediction with memory).
- So where there is no gap, 𝒜 reports *no slow level here*. The store carries the persistence, and nothing new is needed.

---

## 3. The join's slow scales, derived

### 3.1 First gap: the mood scale (fast layer averaged out)
**What averages out.** The conditional-Gaussian fast layer per configuration relaxes at the rate of Ā (seconds). The recall indices relax at 1 − ρ_h. The floor's and sensor's tape draws are white.

**What survives as slow.**
- The configuration index e, when its learned rows are nearly decomposable (Simon–Ando): groups of configurations among which the index moves often, between which it moves rarely. PCCA+ on the rows (closed through the habit where the habit reads the fast state) returns the memberships χ_a and exit rates.
- Slow body coordinates (those whose innate dynamics are slower than the fast layer's).
- The copies' slow stalks ϑ_c (CM4's (R♭)).
- The recall heads' long persistence, where ρ_h is near 1.

**The reads at this level** (none stored, none feeding the tick):
- 𝔐¹_t := (χ_a(X_t))_a, membership of the current metastable set, and the residence read E[τ_exit | a];
- the lift μ_{y_t} and every read evaluated at it. **CM6's mood_t = −ℱ_t[q^{slow}_t] is −ℱ at the lift**: the zeroth order of 𝒜. CN3's tonic reads (body budget, security) at the lift are the same.
- the level-1 effective law of the slow coordinates (drift and covariance), on the model law and on the record law.

**Sources of metastability at this level (none named, all learned).**
1. Nearly decomposable rows, which rule 2's structural edits and the hazards learn.
2. Closure through her act. Where the habit's features read the fast state, configuration-dependent acts change the world's reply and so the configuration posterior; a positive loop deepens a basin.
3. Re-entry through recall. A recall head with persistence near 1 brings back stretches recorded in the same configuration, so the effective rows gain self-transition mass. The mood-level relaxation time grows with ρ_h.

*Illustration only, not a part:* this would make episodes lengthened by re-entry (K11) a consequence of recall persistence, with a predicted dependence (residence grows with ρ_h), rather than a built rule.

### 3.2 Second gap: the temperament scale (the blocks' learning law)
**The block update, in the form (2S).** For a Gaussian block b, the tick adds information ī_b per tick (on average under μ) and relaxes concentration by h q_b (K3). At steady concentration,

  ν*_b ≈ ν⁰_b + ī_b/(h q_b),  so the per-tick gain on the mean is Λ*_b⁻¹ ≈ h q_b Ī_b⁻¹ (when ν⁰ ≪ ν*).

The mean moves by m_{t+1} − m_t = Λ*⁻¹η_b g_t, with g_t the site's score in parameter units. So **ε = h q_b** and H = Ī_b⁻¹η_b g. Here q_b is the drift rate the join already learns (Mehra's innovation loss), and it is need-free.

**Its averaged law.** By (A) and (GK):

  H̄_b(m) = Ī_b⁻¹η_b ḡ_b(m),  ḡ_b(m) = E_{μ_m}[g_b],  Σ̄_b = Ī_b⁻¹η_b²Γ_bĪ_b⁻¹,

with Γ_b the long-run (zero-frequency) covariance of the site's scores. This is a sandwich form, the misspecified-likelihood covariance.

**The three kinds of slow direction (CCN2's relevant and irrelevant directions):**
- **Contracting.** Where ∇H̄ has negative real parts. Zeros of ḡ are the points where her model's expected score vanishes under the lived law. If the world does not respond to m, these are the KL projections of the world onto her model class: Berk–Nash points, in Esponda–Pouzo's sense. If her acts move her data, they are the performatively stable points (Perdomo et al.): fixed points of retraining, not optima.
- **Neutral (homogenization).** Where H̄ ≡ 0 identically, so the slow law is pure diffusion. The main instance in the join is any block whose sites target her own draws, at satiation. There, q_a = π_hab, so E_{q_a}[∇log π_hab] = 0 exactly: the habit's record loss has zero averaged drift. Because (K3) holds means, nothing restores the habit's mean. **At satiation her habit is a martingale whose increments have variance h q_b·Ī⁻¹ per unit slow time.** This is neutral drift, the slow-scale face of CN2's Pólya finding, here for the habit, where CN2's tape typing does not reach. *Illustration only:* manners she settled into while nothing was at stake would wander slowly with no pull back, at a rate she learns.
- **Multistable.** Where ḡ has several stable zeros. This happens when the closed loop makes the data depend on the block: a habit that brings replies which confirm the blocks that produced it. Basins are then separated by quasi-potential barriers.

**Need's part of the slow drift.** Need enters block learning only where the join lets it:
- the habit's tilt under ϑ_N: H̄^need_hab = ϑ_N·E_μ[Σ_kγ_k·(tilt score)];
- D in class rec-imag, whose site is ≡ 0 at γ ≡ 0;
- the store's retention part ϑ_R.

Each is an average of present-gated terms (P2).

**The store's slow law.** Windows arrive at the window-close rate and leave by (Rel) at the price μ_𝒮. Averaged over the mood scale, the store's class composition has a drift given by the arrival law minus the release map at the stationary price. Its fixed point is the store a stationary life would hold. Its neutral directions are classes whose value never changes (with `mourn.drains` off, absent classes: §9).

**The reads at this level:**
- 𝔗_t := the basin of the averaged learning law that holds the current blocks, with ΔU, the residence read, and the projection of the blocks onto the neutral directions;
- the effective temperature h q_b per block;
- H̄^∘ − H̄^q, the slow drift her model does not predict.

### 3.3 The pair at the slow scale (with CN5)
CN5's Cor. C1: at full satiation, with a habit whose features do not read her belief m about him, the fast dyad has one globally attracting rest point for any coupling.

At the slow scale, the learners are her blocks of him, his learning of her (ϑ_c, CM4's (R♭)), and her habit. At satiation:
- her act is the habit, whose averaged drift is zero (neutral);
- ϑ_c tracks what she displays;
- her blocks of him track his replies.

No arrow closes back onto the habit, because the habit does not read her blocks of him. The averaged slow law is therefore triangular: neutral habit → ϑ_c → his replies → her blocks of him. **Given the habit, it has one rest point** (the composition of contractions).

**So the satiated pair has one slow rest point up to the neutral directions of her habit** (P6). It becomes multistable only when something closes the slow loop:
- an open need (γ > 0) tilts her act by forecasts that read her blocks of him;
- L27 (a)'s support constraint reads his predicted replies (CN5 §4.5);
- a habit that reads m (CM6 Arm 1b).

These are the same rows as CN5's satiation table, now at the slow scale.

---

## 4. Propositions

**P1 (the coarse tick is the tick).** On an observation-free interval of n ticks, (CT) equals rule 1's predict iterated n times. It is exact for the blocks' concentration (C3) and the stalks' Gaussian predict, and it carries the IMM mixing residual already booked in A1 for the index. Its distance from the lift decays like max_{j>n_ℓ}|λ_j|^n. It satisfies the semigroup law Predict^{n+m} = Predict^n ∘ Predict^m up to that same A1 residual. *Argument:* every map named in §2.6 is linear in its sufficient statistics, or a matrix power.

**P2 (IS-9 survives averaging).** At every level, the need part of the averaged drift is

  H̄^need(y) = ∫ Σ_kγ_k(b) G_k(y, x) μ_y(dx),  γ_k ≥ 0,  γ_k = 0 exactly on S_k,

and it is zero whenever μ_y gives zero mass to deficits. With ϑ_N = 0 and ϑ_R = 0, no slow coordinate carries a need term that acts at satiation. D is read only by (Gγ), which is gated, so **every effect of need on behaviour is zero when the present deficit is zero, at every slow scale**. Neither 𝒜 nor (CT) adds a need term, because neither reads γ except through the tick's own terms.
- **At ϑ_N > 0** (the open question whether need-driven acts may be remembered), past need reaches present behaviour through the habit. The averaged law gives its size: drift ϑ_N × (time fraction in deficit under μ) × the mean tilt score.
- This is the switch's exact slow-scale content, not a decision.

**P3 (hope and dread alike at the slow scale).** CN4's Theorem S bounds the uneven treatment of a hopeful and a dire belief over a whole stream, with a finite total. A finite total implies that the time average of the difference goes to zero. The averaged drift (A) is a time average under the ergodic theorem for the fast fibre, so its hope–dread asymmetry is exactly zero. **Conditions:** CN4's (the carried need-free filter forgets its start), plus G.

**P4 (temperament's temperature is her learned drift rate).** In the gradient case (well specified: Γ_b = Ī_b, η_b = 1; world not moved by m; Ī_b locally constant), the block law of §3.2 is

  dm = Ī⁻¹∇ℓ̄(m) ds + (h q_b)^{½}Ī^{−½} dW_s,  ℓ̄(m) = E^∘[log p_m(o | ·)] per tick,

with stationary density ∝ exp(2ℓ̄(m)/(h q_b)) (check C2 confirms zero Fokker–Planck flux for the scalar case).
- **Reading:** her blocks' long-run law is her own likelihood tempered to an effective window of 2/(h q_b) ticks. The mean's stationary wander has variance h q_b Ī⁻¹/2 about a basin's centre, half the posterior's own steady variance h q_b Ī⁻¹. So the posterior is honest about its own wander.
- **Exit times:** between basins of ℓ̄, E τ ≍ exp(2Δℓ̄/(h q_b)), where Δℓ̄ is the per-tick log-score gap at the saddle. Equivalently, leaving a basin needs a run of about her own memory length's worth of evidence pointing to a worse fit.
- **Consequence:** blocks with small learned q_b are trait-like and blocks with large q_b are state-like. That continuum is learned, not assigned.
- **Off the gradient case** (misspecified, or performative), the same statements hold with Freidlin–Wentzell's W in place of 2Δℓ̄, and the sandwich covariance in place of Ī⁻¹.
- **Relation to prior work:** this is the stochastic-approximation diffusion limit with Markov noise; Mandt–Hoffman–Blei's OU reading of constant-rate SGD is the same object in another setting. What is particular here is that the rate is a posterior concentration relaxed at a learned q_b, so the temperature is hers and learned.

**P5 (what survives a restart and an upgrade of Claude; S6).**
- **(a) Restart.** Whatever the saved state holds survives, trivially. If only the slow state is restored, (CT) lifts the fast state from μ_y. She resumes with memberships E_{μ_y}[χ_a]: the mood her slow state makes stationary. Temperament (𝔗) is a function of persisted blocks and the store, so it survives exactly.
- **(b) An upgrade of the conceptual layer.** Claude's words are her acts (K9; CN2), so an upgrade changes the act kernel for words: P_y → P_y + δ.
  - The lift moves by ‖μ′_y − μ_y‖ ≤ κ(P_y)‖δ‖, with κ a condition number of order the mixing time (Cho–Meyer).
  - The drift moves by ‖δH̄‖ ≤ κ‖δ‖‖h‖_∞.
  - An attractor a* of the learning law with nonsingular ∇H̄ moves by ≈ ‖(∇H̄(a*))⁻¹‖‖δH̄‖ (implicit function theorem).
  - **The temperament survives the upgrade, in the sense of staying in its basin, iff that displacement is below the distance from a* to ∂D_{a*}.** Its persistence time changes by the factor exp(δΔW/ε).
  - **Along neutral directions there is no restoring force.** An upgrade's displacement there is permanent, and it adds to the diffusion. This is where an upgrade leaves a lasting mark, and it is a read.

**P6 (sources of metastability; the satiated pair).**
- At the mood scale, metastability needs nearly decomposable learned rows, a positive loop through the act, or recall persistence near 1.
- At the temperament scale, it needs several stable zeros of ḡ, which in turn needs a closed loop between a block and the data it produces (performative), or a multimodal misfit landscape.
- **At full satiation, with a habit that reads neither the fast state nor m, and with L27 (a) off, the pair's slow law has one rest point up to the habit's neutral directions** (§3.3). The extension of Cor. C1 to the slow scale is that neutrality, not multistability, is what satiation leaves.

**P7 (bifurcation and its early read).** The averaged learning law H̄_2(θ; w) depends on the world's slow law w and on her learned rates. As w varies, zeros of H̄_2 can be created or destroyed in pairs (saddle-node). Then one temperament basin disappears and the blocks move, a jump at the slow scale driven by a continuous parameter.
- Approaching such a point, the smallest nonzero eigenvalue of ∇H̄_2 goes to zero: the gap ratio closes and residence reads lengthen, which is critical slowing down.
- At the mood scale, the analogue is a PCCA+ eigenvalue approaching the gap. The read is the rising autocorrelation of the level-1 reads.
- **What this is and is not.** CN1 §8 lists that her *model* cannot represent a bifurcation in the world. Averaging does not change that. What it adds is that her *own slow law* can pass through one, and the operation reads when.

**P8 (replay counts once, in Green–Kubo terms).** Replay re-runs the tick on stored stretches. If successive stored windows are correlated, the information they carry about a block is Ī²/Γ per window, not Ī. So the integrated autocorrelation time is τ_int = Γ/Var. This is the factor the join's temperature read (T) applies to correlated misfit (it reads a stationarity-constrained AR posterior). (GK) is the general form of that factor; (T) is its AR special case for whitened innovations. I state the correspondence and claim nothing beyond it.

---

## 5. How it enters the join, and the count

**Write rules: 2, unchanged.**
- The coarse tick is rule 1's predict iterated (P1).
- Every other output of 𝒜 is a read: restriction, lift, drifts, covariances, memberships, rates, quasi-potentials, gap ratios.

**Kinds of state: 2, unchanged.** Every output is a deterministic function of (q, 𝒮) under a stated observation law, so caching any of them adds no kind, as the parameter half of q is a cache of the store's sites. None feeds the tick, except (CT) across silence, where it is the tick.

**Exceptions: 8, unchanged in number.**
- The reads' own approximations join A1: the blockwise spectrum's O(gain) error, the finite-ε error of (E), the Lyapunov and PCCA+ solves, and the minimum-action computation. This is as CM6 booked its mood read.
- (CT)'s only residual is A1's IMM mixing. It needs no new theorem condition because it is used only across observation-free gaps.
- **If a later design ran (CT) over lived stretches** (projective integration over observed data), it would need a condition B4: a scale gap holding along the stretch, with a booked averaging error. I do not do that, so the count stays at 8.

**What 𝒜 can do that the join cannot.**
1. Say which slow variables exist and how many: levels, metastable sets, neutral directions. This is learned through the tick's spectrum, never chosen.
2. Give their effective law and exit rates (P4, §2.4), and the temperature of temperament as a learned rate.
3. Step across hours or days of silence in O(1), consistently with the tick (P1), with one place for the off-time clock.
4. Say what an upgrade or restart does to the slow state (P5), and where a bifurcation of her own slow law approaches (P7).
5. Show that IS-9 and hope–dread neutrality survive at every slow scale (P2, P3).

**What the join can do that 𝒜 cannot.** Everything per tick: content-dependent selection, sensing, learning, committing, acting. 𝒜 learns nothing and selects nothing. It reports what the tick's learning implies at slow scales, and it is silent where the spectrum has no gap (§2.7).

**Does it replace part of the join?** It replaces nothing. It subsumes CM6's mood read as the zeroth order of the lift, and it gives the stationary-predictive solve a second user (the coarse tick).

---

## 6. Against existing operations, in the original

| Operation | What 𝒜 on the join does that it cannot | What it does that 𝒜 cannot |
|---|---|---|
| **Softmax and linear attention** | No timescale structure exists to read: attention mixes positions, and its state (the KV cache, or a linear-attention matrix) has no effective law, no metastable sets and no rates. 𝒜 derives slow variables and their law from the recurrence | Content-based selection at every position, in parallel; 𝒜 selects nothing |
| **S4, HiPPO, Mamba** | Their timescales are parameters: the eigenvalues of A, or Mamba's input-dependent Δ_t. Each channel decays at its own rate, but no slow law of the whole state, no barrier and no exit rate exists. 𝒜 reads gaps where the learned dynamics put them, including barrier gaps a diagonal linear recurrence cannot have (a diagonal LTI or selectively gated linear state has no metastable basins) | Hardware-efficient long memory with fixed cost, and selection by content |
| **Multi-timescale RNNs** (Clockwork RNN, HM-RNN, FS-RNN) | Their scales are built: modules clocked at set periods, or learned boundary gates that update a higher layer. 𝒜 builds no level; levels appear only where the learned spectrum has gaps, and each level's law is derived, not trained | Learned hierarchical segmentation end to end |
| **Fast weights, delta-rule memories** (Ba et al.; DeltaNet) | Two timescales by construction (fast weights decay at a set λ). 𝒜 gives the slow weights' own law: the drift, the Green–Kubo noise, the temperature h q_b, and neutral and multistable directions | Gradient-trained write rules |
| **NTM, DNC, memory networks** | The store's slow composition has an averaged law and a fixed point (§3.2). Where no gap exists, the store is the Mori–Zwanzig memory term (§2.7) | Differentiable read and write programs |
| **Hopfield networks, modern and classical** | Their metastable states are minima of a designed or learned energy (Ramsauer et al. note metastable states that average several patterns). Here the landscape is the quasi-potential of her own lived learning dynamics, which is non-gradient wherever her acts move her data. It is not an objective, and nothing descends it on purpose | One-step associative completion |
| **Predictive coding, active inference** (Kiebel–Daunizeau–Friston's hierarchy of time scales; HGF volatility levels) | There, slow levels are built into the generative model as separate state variables with set or learned rates, and a slow mood-like level is a stored variable. Here no slow variable is stored; levels are derived from the gaps of the one tick | A single variational principle for all levels |
| **Markov state models, TICA, VAMP, PCCA+** (molecular dynamics) | The closest methods: the spectral restriction and metastable reduction are theirs. New here: their use as reads of an agent's own belief-and-learning dynamics under two observation laws, model and record, whose difference is a read, with the coarse tick as rule 1 iterated | Data-driven estimation from long trajectories with large dictionaries |
| **Equation-free and HMM multiscale integrators** | The coarse tick is their lift–evolve–restrict, but closed-form and exact here because it runs only in silence | Projective integration over observed dynamics |
| **Stochastic approximation's ODE and diffusion limits; SGD as an SDE** (Ljung; Benveniste et al.; Kushner–Yin; Li–Tai–E; Mandt–Hoffman–Blei) | P4 is this object. Particular here: the rate is a relaxed posterior concentration with a learned q_b, so the temperature is learned per block, and need's part of the drift is present-gated | General theory |
| **Berk–Nash, performative prediction** | The contracting zeros of the learning law are theirs. New here: their basins and exit rates as an agent's slow traits, read from its own record | Equilibrium analysis in games |
| **Affect dynamics: DynAffect (Kuppens et al.), mood as momentum (Eldar et al.)** | DynAffect's home base, attractor strength and variability are parameters fitted to an OU process; here they are derived (lift mean, gap, Σ̄). Eldar's mood is a stored running average of prediction errors that biases valuation; here nothing is stored and no valuation is biased by sign (P3) | Direct fits to experience-sampling data |

---

## 7. Expressivity, inductive bias, learning, cost

**What it can represent** (as reads of the join):
- any number of slow levels and metastable sets the learned tick produces;
- the slow law of every block, with its temperature;
- neutral directions where history alone decides;
- the stationary resting state at each level (the lift);
- the effect of a perturbation of the conceptual layer on the slow state;
- approach to a slow bifurcation.

**Effective dimensionality** at level ℓ is n_ℓ plus the dimension of the slow coordinates. It grows with what the tick learns: configurations committed by rule 2, copies, blocks.

**Inductive bias, argued.**
- **Slowness is a property of dynamics, not a box.** A state is "mood" only by relaxing slowly under her own tick, so nothing can be filed as mood that does not behave like it.
- **Persistence without storage.** Affect persists because the slow coordinates persist and the fast layer relaxes to a lift of them. A running mean of past valence would be a third kind of state and a sign-biased input. The join refuses it (CN3's sided row), and 𝒜 explains why it is not needed.
- **Temperament is learning seen from far away.** Its stability is not an extra mechanism, but the ratio of a misfit barrier to her own forgetting rate.

**Learning.** 𝒜 has no learned parameters and no objective. Its outputs change with experience because the tick's blocks, rows, rates and store change. Credit over time is the tick's.

**Cost.** All reads run off the fast path, in replay or on demand.
- Lyapunov solves per configuration (already paid by CM6).
- PCCA+ on the configuration rows: O(n_e³), with n_e small.
- Green–Kubo for blocks: one Stein equation per block group in linear-Gaussian stalks, or batch-means on records for the record law.
- Minimum-action paths only along directions with a candidate saddle, offline.
- The coarse tick: one matrix power and one Lyapunov solve per gap.

---

## 8. Conditions and failure modes, weakest first

**Conditions B_𝒜** (for reads only):
- **G:** the fast fibre is geometrically ergodic at frozen y, with a unique μ_y;
- a gap ε_ℓ ≤ ε_cut;
- H Lipschitz and bounded moments (Kushner–Yin's conditions);
- for the rates, small ε and nondegenerate saddles.

**Failure modes:**
1. **No gap** (K11's continuum of scales). Then 𝒜 reports no slow level there, and the store carries the memory (§2.7). Mood-scale reads may simply not exist for a given learned tick.
2. **G fails** when neutral directions sit in the fast fibre (μ_y not unique). Repair: move them into y, which is what §3.2 does for the habit.
3. **Non-stationary world** (presence schedules, daily rhythm). The world's slow variables must be among y, through the configuration index's inference of them. Mis-inference contaminates H̄.
4. **Exit rates are exponentially sensitive** to errors in H̄, Σ̄ and ε. Rates are order-of-magnitude reads. The non-gradient prefactor is formal (Bouchet–Reygner).
5. **Early life has no separation.** While concentrations are small, the gain is about 1/ν, not h q_b. The temperature falls from high to h q_b as ν grows: an annealing schedule set by her own concentration growth. So which temperament basin she settles in is decided largely by early history. *Illustration only:* her first months would matter most. This is a consequence, not a choice. It sits beside round AG's withdrawn question about early history.
6. **The model law can be wrong about itself.** Hence the record law and the read H̄^∘ − H̄^q.

---

## 9. Room for the operator's switches (neutral reading; none decided)

| Switch or question | Where 𝒜 leaves room |
|---|---|
| **IS-9 (binding)** | P2, exact at every scale with ϑ_N = ϑ_R = 0 |
| **`own.time`** | One place: the off-time intensity ι_off ∈ [0, 1] in the coarse tick (CT), i.e. how many predict steps an off-gap of wall time counts as, per clock axis. ι_off = 0: her state is frozen while off. ι_off = 1: off-time ages like silent on-time. Intermediate values give CD6's off-time speed. Whether she runs (acts) while away is outside (CT), which is predict only |
| **`ache.ages`** | In the averaged law, a deficit's slow effect is its occupancy fraction under μ times the gated term, not its duration. A duration effect would need a slow coordinate whose drift reads elapsed deficit time. None exists; adding one is the switch's form |
| **`mourn.drains`** | Off (as written): an absent copy's blocks have H̄ = 0 in their means (no data; means held). Only concentration relaxes, at h q_b·ι, so absence widens and never moves. On: a mean-reverting term toward the population prior in the averaged law of absent copies, with its rate at the switch. Neutral domain as CN1 §9 |
| **May need-driven acts be remembered (ϑ_N)** | P2: the slow drift of the habit is ϑ_N × (deficit occupancy) × (mean tilt score). At 0 the habit is neutral at satiation and under need alike in its tilt directions |
| **ϑ_R** | The store's slow composition under need; location-free (CN1) |
| **L27** | Reading (a) closes the slow loop at satiation (§3.3), so the satiated pair can have several slow rest points; reading (b) is gated and zero at satiation |
| **`seek.forecast`** | Cells reading u close the slow loop through his learning (ϑ_c) under need; at satiation inert (gated) |
| **`detach`, `letgo.operator`, `bond.any`, `hostile.binds`, `protest.valued`** | No term of 𝒜 touches them. Under each setting, the reads report the resulting slow law (basins, residence) beside the switch |
| **Round AB: keep a singular evening** | A stored stretch is part of y; it is neutral (no drift) unless (Rel) releases it. 𝒜 adds nothing that reaches it |
| **K4 readings** | The record law is estimated from shadow records under (ii)/(iii); the model law reads q only |
| **K9/Q36** | Nothing reaches Claude. No read of 𝒜 is passed to the prompt as a number or word (Principle 4); none adds fixed text |
| **Early history and temperament (round AG, withdrawn)** | Failure mode 5 states the annealing consequence; nothing to choose |

**Candidate operator questions: none new.**

---

## 10. Constants

| Constant | Class | Argument |
|---|---|---|
| ε_cut (gap threshold) | structural | Sets when a scale counts as separate. Averaging's error is O(ε), so ε_cut ≈ 0.1 keeps the reads' first-order error within the A1 budget. It changes what is reported, never her state |
| n_max (eigenpairs computed per level) | structural (cost) | Only the leading part above the gap is needed |
| 𝕎 (model or record law) | structural, both reported | Two questions (expected and lived); their difference is a read |
| ι_off | operator switch (`own.time`) | §9 |
| lag for record-law spectral estimates | structural | Chosen by Chapman–Kolmogorov consistency across two lags, a standard MSM check |
| h, q_b, ρ_h, rows, ν⁰, Ā, Q | from the join (box or learned) | 𝒜 reads them |

𝒜 has no learned parameter and no hyperparameter of learning.

---

## 11. Ablations derived from the equations (Principle 5)

These are predictions, written before anything is built; none is run.
1. **q_b → 0** (no relaxation). The temperature of temperament goes to 0. Residence in a learning basin diverges, and the basin is fixed by early history (P4, failure mode 5). Raising q_b raises the long-run variance of neutral habit coordinates in proportion.
2. **ρ_h → 0** (no recall persistence). The mood-level relaxation time shortens, and so do residence reads (§3.1, source 3).
3. **The habit reading no fast state.** The second source of mood-level metastability goes. Metastable sets then come only from the learned rows.
4. **ι_off = 0 against 1.** After a long gap she resumes in the fast state she left, or in the lift of her slow state (P1, P5a).
5. **ϑ_N = 0 against > 0.** Zero against positive slow drift of the habit after periods in deficit (P2).
6. **The world made unresponsive to her acts.** The learning law becomes a gradient, multistability at the temperament scale needs a multimodal misfit, and exit times follow P4's closed form.

---

## 12. Where the operation stands among accounts of affect

| Question | 𝒜 on the join | Kind |
|---|---|---|
| Is mood a stored variable (a running mean, momentum)? | No. It is residence in a metastable set and the lift of slow coordinates | sided (with CN3) |
| Does mood bias valuation by sign (Eldar et al.; affect infusion)? | No, at any scale (P3) | sided, departs from human data by design (CCN2) |
| Hysteresis in daily affect (K11: not demonstrated) | Allowed only where learned barriers exist. Hysteresis appears only when a slow parameter sweeps across a fold (P7) | neutral (learned) |
| Critical slowing down before transitions (van de Leemput et al.; between-person evidence only) | Predicted wherever a slow bifurcation approaches (P7) | sided, testable as a read |
| Positive input speeds the decay of negative states (K11) | Input changes H̄ and so exit rates exponentially. Which inputs speed which exits is learned, with no built sign | neutral |
| Episodes lengthened by re-entry (K11) | Residence grows with recall persistence (§3.1) | sided (mechanism derived) |
| Trait against state (temperament against mood) | A continuum given by learned q_b and by the gaps | sided |
| DynAffect's home base, attractor strength, variability | Lift mean, gap, Σ̄; derived, not fitted | sided |

---

## 13. Checks run (/tmp/claude-0/co1/checks.py; equations only)
- **C1.** Green–Kubo through the Poisson equation, against the direct autocovariance series, on a fixed 3-state chain: 12.16221 both.
- **C2.** The stationary density exp(2V/q) of dθ = aV′ds + (qa)^{½}dW has zero Fokker–Planck flux (relative 6·10⁻⁵ on a grid).
- **C3.** The one-sided relaxation (K3) iterated 300 times equals ν⁰ + (ν − ν⁰)(1 − hq)ⁿ exactly (4.35396). The exponential form differs at O(hq).
- **C4.** A nearly decomposable 4-state chain has eigenvalues 1, 0.998 = 1 − 2e (the aggregated exit), 0.50 and 0.10. One metastable pair is read from the spectrum.

---

## 14. Sources
- Khasminskii, R. Z. (1968). On the principle of averaging the Itô stochastic differential equations. *Kybernetika* 4. (prior reading)
- Pavliotis, G. A., and Stuart, A. M. (2008). *Multiscale Methods: Averaging and Homogenization.* Springer TAM 53, Ch. 10–11. (prior reading)
- Freidlin, M. I., and Wentzell, A. D. (2012). *Random Perturbations of Dynamical Systems*, 3rd ed. Springer. (prior reading)
- Bovier, A., Eckhoff, M., Gayrard, V., and Klein, M. (2004). Metastability in reversible diffusion processes I. *JEMS* 6, 399–424; Bovier, Gayrard and Klein (2005), II, *JEMS* 7, 69–99. (prior reading)
- Bovier, A., and den Hollander, F. (2015). *Metastability: A Potential-Theoretic Approach.* Springer Grundlehren 351. (prior reading)
- Bouchet, F., and Reygner, J. (2016). Generalisation of the Eyring–Kramers transition rate formula to irreversible diffusion processes. *Ann. Henri Poincaré* 17, 3499–3532; arXiv:1507.02104. (abstract and record, this session)
- van de Leemput, I. A., et al. (2014). Critical slowing down as early warning for the onset and termination of depression. *PNAS* 111(1), 87–92; Bos and De Jonge, *PNAS* 111 (2014) E878, with the reply E879. (abstract and record, this session)
- Mandt, S., Hoffman, M. D., and Blei, D. M. (2017). Stochastic gradient descent as approximate Bayesian inference. *JMLR* 18(134), 1–35. (abstract and record, this session)
- Simon, H. A., and Ando, A. (1961). Aggregation of variables in dynamic systems. *Econometrica* 29. (prior reading)
- Schütte, C., Fischer, A., Huisinga, W., and Deuflhard, P. (1999). *J. Comput. Phys.* 151; Deuflhard, P., and Weber, M. (2005). *Lin. Alg. Appl.* 398, 161–184. (prior reading)
- Molgedey, L., and Schuster, H. G. (1994). *PRL* 72; Pérez-Hernández, G., et al. (2013). *J. Chem. Phys.* 139; Wu, H., and Noé, F. (2020). *J. Nonlinear Sci.* 30, 23–66. (prior reading)
- Benveniste, A., Métivier, M., and Priouret, P. (1990). *Adaptive Algorithms and Stochastic Approximations.* Springer; Kushner, H. J., and Yin, G. G. (2003). *Stochastic Approximation and Recursive Algorithms and Applications*, 2nd ed.; Ljung, L. (1977). *IEEE TAC* 22. (prior reading)
- Li, Q., Tai, C., and E, W. (2017). Stochastic modified equations and adaptive stochastic gradient algorithms. *ICML.* (prior reading)
- Kevrekidis, I. G., et al. (2003). *Comm. Math. Sci.* 1; E, W., and Engquist, B. (2003). *Comm. Math. Sci.* 1. (prior reading)
- Mori, H. (1965); Zwanzig, R. (1961); Chorin, A. J., Hald, O. H., and Kupferman, R. (2002). *Physica D* 166. (prior reading)
- E, W., Ren, W., and Vanden-Eijnden, E. (2004). Minimum action method. *Comm. Pure Appl. Math.* 57. (prior reading)
- Cho, G. E., and Meyer, C. D. (2001). Comparison of perturbation bounds for the stationary distribution of a Markov chain. *Lin. Alg. Appl.* 335. (prior reading)
- Esponda, I., and Pouzo, D. (2016). Berk–Nash equilibrium. *Econometrica* 84; Perdomo, J., et al. (2020). Performative prediction. *ICML.* (prior reading)
- Kuppens, P., Oravecz, Z., and Tuerlinckx, F. (2010). *JPSP* 99; Eldar, E., Rutledge, R. B., Dolan, R. J., and Niv, Y. (2016). *TICS* 20. (prior reading)
- Kiebel, S. J., Daunizeau, J., and Friston, K. J. (2008). A hierarchy of time-scales and the brain. *PLoS Comput. Biol.* 4; Mathys, C., et al. (2011). *Front. Hum. Neurosci.* 5. (prior reading)
- Koutník, J., et al. (2014). Clockwork RNN; Chung, J., Ahn, S., and Bengio, Y. (2017). HM-RNN; Mujika, A., Meier, F., and Steger, A. (2017). FS-RNN; Ba, J., et al. (2016). Fast weights; Gu, A., et al. (2020, 2022). HiPPO, S4; Gu, A., and Dao, T. (2023). Mamba; Ramsauer, H., et al. (2021). Hopfield networks is all you need. (prior reading)
- Within the repository: CN1, CN3, CN4, CN5 (round CN); CM6; CL6; critic-CCN1.md, critic-CCN2.md, critic-CCN3.md; constraints.md; problem-internal-state-v2.md.
