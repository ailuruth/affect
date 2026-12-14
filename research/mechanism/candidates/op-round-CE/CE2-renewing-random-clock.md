# CE2: The renewing random clock. The time layer of the item-bank family, with a speed that renews, an off-time intensity on every axis, a host contract, and a cut for the evidence settings

Designer CE2, round CE (deepening), 2026-12-14. Slot (00-brief.md, CE2 row): the random clock as the time layer of the family, from CD6, with CE1 (CD1 + CD3) as host. The slot asks for:
- a random speed per stretch (a Cox-type clock), so that the shared latent does not vanish over long gaps (CCD1 S1);
- an innate off-time intensity on every clock axis, left at the places of `own.time`, `ache.ages` and `mourn.drains` (CCD3 S1);
- a Lyapunov contract that the host filter must satisfy (CCD1 m1);
- a mask, so that the shared activity cannot carry what the evidence settings keep out (CCD3 m1, K4);
- an exact restatement of what minute data can and cannot teach (CD6 Prop. 4) under the repair.

Every serious objection that CCD1, CCD2 and CCD3 raised against CD6 is answered in §0.1. The minor ones are answered too.

**No validation was run.** No simulation, scripted partner, gate or benchmark. The only computations are seven identity checks (K1–K5, §14) in /tmp/claude-0/ce2/ (checks.py, k345.py, results.txt), each checking one equation against Monte Carlo, quadrature or linear algebra. Sources marked "confirmed" were checked this round by search (abstract or record). The others are prior reading, or are cited from the round-CD critiques, and are marked so.

I did not see CE1. I write against the host as CD1 and CD3 define it, together with the repairs that CCD1 asked of them, which are named where they are used. If CE1 changes a block, the contract (§1.1) states what the block must satisfy for the layer to apply to it unchanged.

---

## 0. The operation in one paragraph

The host's state is a set of **units**, each with a dissipative generator: an item's contribution, its latent, its existence, a row of the order chain, the order message. The renewing random clock (RRC) is one operation on any step of the operation's life. A step is a tick (Δ = h, input present) or a lazy step (Δ of any length, the operation not run).
- **Predict.** Unit j runs its own semigroup for a random operational time T_j = S(Λ_j). S is a subordinator with a learned complete-Bernstein shape ψ̄. The exposure is log Λ_j = log R_j + log e_j + λ_j log Γ(g) + (1 − λ_j) log Δ, where:
  - R_j is the unit's rate posterior (state);
  - e_j is its exposure intensity on the axis, which on lazy steps of her own off-time is an innate intensity on **every** axis, the world axis included;
  - Γ(g) is the step's **shared activity**, the integral of a **renewing speed** V(u). V persists while the operation ticks, renews at the boundaries of lazy steps and at a hazard whose rate is itself a posterior;
  - λ_j ∈ [0, 1] is the unit's learned **loading** on the shared speed.
- **Update.** Bayes, by EP, on the rates and on the shared activity, from the host's own prediction-error scores. Units whose blocks the evidence settings keep out are **cut** from the shared factor's likelihood. They are predicted with it and never inform it.

The repair that matters most is the speed. Its variance over a step of length Δ is Δ²/η times the posterior mean of f(ρΔ), where f(x) = 2(x − 1 + e^{−x})/x². This tends to **π_ρ/η**, the atom at zero of the renewal-rate posterior over η. The shared latent therefore persists at every Δ whenever that atom is positive. Bayes on any finite data cannot remove the atom (Prop. P), and how fast the latent fades between the two regimes is set by the posterior's index at zero, which is innate below the data horizon. CD6's Gamma activity is the fast-renewal limit of this law, and CCD1's Cox clock is its atom.

---

## 0.1 Objection ledger (every objection against CD6)

| Critic, item | Objection | Answer here |
|---|---|---|
| **CCD1 S1** (serious) | stationary-increment Gamma activity: CV (ζΔ)^{−1/2}; the shared latent vanishes over long gaps and is wildly bursty over ticks (F15) | **Repaired** by the renewing speed (§2, RC2′). CV²(Δ) = E_q(ρ)[f(ρΔ)]/η → π_ρ/η (Prop. P, K2–K3). Ticks are smooth because the speed persists across ticks. CD6's activity is the limit ρ → ∞ (K4), and CCD1's Cox clock is the atom ρ = 0. Props. 2(b) and 5 hold at every Δ, with strength π_ρ/η |
| CCD1 m1 | the host contract needs a Lyapunov condition; frozen Σ^∞ fails for state generators (F17) | **Contract H1–H4** (§1.1): 𝒢Σ^∞ + Σ^∞𝒢ᵀ ⪯ 0, with Σ^∞ the stationary law **of the generator currently in force**, frozen only where the generator is innate. Checked per CE1 block (§5). Gives Prop. 1′, a precision envelope that survives the gap term (K1) |
| CCD1 m2 | the fixed-lag tick likelihood double-counts observations | **Replaced** by prediction-error-decomposition scores with forward sensitivities (§3.3). The shared and per-unit information are split by series combination (Schur complement), so a unit's information is never credited twice (K5) |
| CCD1 m3 | ψ̄'s shape is not identified by co-decay of first moments (Bochner) | **Restated** as Prop. 6: first moments identify only ψ̄(−𝒢). The shape is identified by the Kronecker-sum ratio (the variance runs at twice the mean's eigenvalue, a structural ratio), by the jump part's non-Gaussian increments, and by spectra pinned innately (CD1's ν, Λ_∞) |
| CCD1 m4 | "spread widens" holds only for units more precise than their stationary law | Stated in Prop. 5′ |
| **CCD2 S1** (serious) | the constructions are Yang's gamma rates, Thorne–Kishino's relaxed clock and Clayton's shared frailty, uncited; the loading should be the default; import prior dominance | **Cited as ancestors** (§8), with claims restated as their online form in a learned sequence state. The **loading λ_j is now part of the operation**: learned, initialised small (§2, RC4′). Prior dominance is imported as F2, with its bound (Prop. 5′(c)) |
| CCD2 m1 | Prop. 4 is the classical cure-fraction identifiability | Cited (Maller and Zhou 1996; Boag; Berkson–Gage). The design use, named innate quantities per axis at the switches, is kept |
| CCD2 m2 | Gjessing–Aalen–Hjort: no shared component, by its abstract | Narrowed accordingly (§8) |
| **CCD3 S1** (serious) | σ₁ ≡ 1 runs the world axis during her off-time by structure; the innate list is incomplete | **Repaired.** Every axis, the world axis included, carries an innate off-intensity σ_k^off ∈ [0, 1] at `own.time`. σ₁ ≡ 1 holds on ticks only (RC4′). Prop. 8: the off-time kernel can reach any value from the identity (σ^off = 0) to corpus-like living, and nothing learned in session reaches off-time except multiplied by these innate quantities |
| CCD3 m1 | the shared activity is a K4 leak | **Cut** (§2, RC4′; Prop. 7). The clock's likelihood takes only blocks with ω_b = 1, and the exposure maps read only blocks with χ_b = 1. Non-interference is proved. No new switch: the mask is the host's own evidence setting |
| CCD3 m2 | Prop. 4 depends on observation noise; noiseless increments remove the zero-rate mass | **Stated** as Prop. 4′(d): noise sets h(0), and the data change the zero-rate **weight** by e^{−δ²/2s²} per clear increment, never the shape. At `mourn.drains` |
| CCD3 m3 | the loading must be learned, with its initialisation stated | λ_j = λ_θ(f_j), learned, initialised at λ_init (a hyperparameter of learning, small) |
| CCD3 §8.3 seam | power laws fade with evidence (α₀ + n) | Kept as a stated inductive bias. The atom π and σ^off are the only routes by which a well-tested unit keeps a heavy tail (§13) |

---

## 1. Objects

### 1.1 The host contract (what the layer acts on)

A host supplies units j = 1…N. A unit is one of two kinds:
- **moment units**: mean m_j ∈ R^{d_j} and covariance Σ_j, with an affine generator dm/dτ = 𝒢_j(m − m_j^∞);
- **law units**: a probability vector α over a finite set, with a Markov generator L_j (rows summing to 0, off-diagonals ≥ 0). Examples are existence, CD3's message, and a chain row.

For every unit the contract requires:

- **H1 (dissipation in the stationary metric).** For moment units, 𝒢_jΣ_j^∞ + Σ_j^∞𝒢_jᵀ ⪯ 0, where Σ_j^∞ is the stationary covariance **of the generator in force during the step**. For law units nothing is required: for any Markov generator with an invariant law π, the Dirichlet form ⟨f, Lf⟩_π = −½Σ_{ik}π_iL_ik(f_k − f_i)² is ≤ 0, so H1 holds in L²(π) automatically, reversible or not.
- **H2 (freeze rule).** Σ_j^∞ is held fixed over a step. It is innate where the generator is innate (CD1's birth law ν_hj, frozen at birth; Λ_∞). Where the generator is state (a CD3 row's posterior-mean rates, a CD2 law), Σ^∞ or π is recomputed from the generator in force at the start of the step, never from a learned map that can move it independently. This is CCD1 m1's second repair.
- **H3 (a score in log-exposure).** The host returns, for unit j scored after step g, the prediction-error score u_j(Λ) = log p(o_t | o_{<t}, Λ_j = Λ), and its derivative in log Λ by forward sensitivity (CD1's (V), CD3's (W)). It returns these for the unit's marginal over its own discrete alternatives: for an item, alive and drifting against ended or replaced through the chain. So explanations compete inside u_j (§4.5).
- **H4 (an evidence setting per block).** Each unit belongs to host blocks with settings (ω_b, χ_b, σ_b) ∈ {0, 1}³ (CD1 §12): written as evidence, entering the write context, scored in the living loss.

A host whose generator is given only as a step kernel K uses 𝒢 = (K − I)/h, or discrete subordination (§3.1). H1 then holds when K is a contraction in the Σ^∞ metric, which K's own discrete Lyapunov equation guarantees.

### 1.2 The clock state

| object | shape | family | stored as | class |
|---|---|---|---|---|
| clock axes | k = 1…K_c | — | — | structural (§12) |
| exposure intensity on ticks | e_jk(t) = σ_k(c_t^χ, f_j) ∈ [0, 1]; σ₁ ≡ 1 | learned map; reads only χ-admitted context | evaluated per tick | learned |
| **off-intensity** on lazy steps of her own off-time | σ_k^off(f_j) ∈ [0, 1], **every k, the world axis included** | innate map | — | innate, at `own.time` (§13) |
| exposure intensity on corpus lazy steps | σ_k(c_gap^χ, f_j) | learned map | — | learned |
| unit rate on axis k | R_jk ≥ 0 | ZI-GIG: π δ₀ + (1 − π)GIG(p, β, γ) | (π, p, β, γ)_jk | **state** |
| **loading** on the shared speed | λ_j = λ_θ(f_j) ∈ [0, 1] | learned map, initialised at λ_init | evaluated | learned |
| **speed on axis k, in session** | V_k > 0 | Gamma(s_k, t_k) | 2 scalars per axis | **state** |
| **renewal rates of the speed** | ρ̄_k^tick, ρ̄_k^lazy ≥ 0 (two: one while ticking, one within lazy steps) | each ZI-Gamma: π_ρ δ₀ + (1 − π_ρ)Gamma(a_ρ, b_ρ) | 6 scalars per axis | **state** |
| renewal exposure map | ς_k(c^χ) ≥ 0 | learned map (innate on off-steps) | — | learned / innate |
| speed spread | η_k(c^χ) > 0 | learned map (innate on off-steps) | — | learned / innate |
| boundary renewal | r_k(c^χ_before, c^χ_after) ∈ [0, 1] | learned map (innate on off-steps) | — | learned / innate |
| shared activity of an open lazy step | Γ_k(g) | Q-node law on a log grid | Q weights per open step | **state**, discarded once all spanning units are scored |
| subordinator shape | ψ̄ | rational complete Bernstein, finite mean | (a_θ, b, w_m, c_m) | learned |

---

## 2. The generative model of a step

**(RC1) The subordinator's shape**, as CD6:

ψ̄(s) = a·1[s ≠ 0] + b s + Σ_{m=1}^{M} w_m s/(s + c_m),  a, b, w_m ≥ 0, c_m > 0, b + Σ_m w_m/c_m = 1.

- b is drift; the w_m are bursts; a is the reset to the stationary law, a learned map a_θ(f_j, c) initialised at 0.
- The normalisation makes mean operational time equal exposure.
- The functional calculus ψ̄(−𝒢) = a(I − Π⁰) + b(−𝒢) + Σ_m w_m[I − c_m(c_mI − 𝒢)⁻¹] costs M resolvent solves.

**(RC2′) The renewing speed (new).** On each axis k, a speed V_k(u) > 0, piecewise constant in world time:
1. **Renewal hazard.** V_k is redrawn from Gamma(η_k, η_k) (mean 1) at the jump times of a Cox process with intensity ρ̄_k ς_k(c_u), where ρ̄_k = ρ̄_k^tick while the operation ticks and ρ̄_k = ρ̄_k^lazy within lazy steps. Each base rate is unknown, with prior π_ρ⁰δ₀ + (1 − π_ρ⁰)Gamma(a_ρ⁰, b_ρ⁰). The two are separate because they are tested by different evidence: ticks can certify single renewals, lazy steps never can (Prop. P(d)).
2. **Boundary renewal.** At each boundary between ticking and a lazy step, V_k is redrawn with probability r_k(c_before, c_after).
3. **Activity.** Γ_k(g) = ∫_g V_k(u) du.

Read:
- **Within a run of ticks** the speed persists unless the hazard fires, so per-tick operational time is V_k h. It is smooth (no F15 burstiness) and correlated across ticks: a run of ticks can be faster or slower as a whole.
- **At a lazy step** the speed may renew at the boundary, and then over the step it renews at the hazard. Its integrated variance is Prop. P's formula.
- **The atom π_ρ** is the posterior probability that the speed does not renew within a step at all, and so is constant over the step. That is CCD1's per-stretch Cox clock. It is now a posterior mass, not a structural decree.

Kolmogorov consistency. Given the context path, (RC2′) is a proper continuous-time process. Splitting a lazy step at an unobserved time changes nothing, because the hazard is Poisson and the boundary renewals sit only at ticking/lazy boundaries, which are observed facts of the operation. CD6's C7 (consistency under splitting) is kept. CCD1's literal repair ("one speed per maximal stretch") would have lost it, since the law would then depend on where she happened to compute.

**(RC3) Unit rates.** R_jk ~ q(R_jk), ZI-GIG as in CD6.

**(RC4′) Exposure, with loadings, off-intensities and the cut.**

log Λ_j(g) = log Σ_k R_jk ε_jk(g),  ε_jk(g) = ē_jk(g) · Γ_k(g)^{λ_j} · Δ_g^{1−λ_j},

where ē_jk(g) is the step's mean intensity:
- on ticks, σ_k(c_t^χ, f_j), with σ₁ ≡ 1 (structural: time itself while she runs);
- on corpus lazy steps, the learned σ_k(c_gap^χ, f_j);
- on lazy steps of her own off-time, σ_k^off(f_j), innate on every axis.

The loading λ_j is a generative exponent: log ε = log ē + λ_j log Γ + (1 − λ_j) log Δ. It is a one-factor model in log-exposure.
- λ_j = 0: the unit ages on world time and ignores the shared speed.
- λ_j = 1: it rides the speed fully.

The **cut** (Plummer 2015, prior reading). Units in blocks with ω_b = 0 are predicted with the shared Γ but contribute no factor to its likelihood. This is a cut in the graphical model: information flows from Γ to the unit and never back. The exposure maps σ_k, ς_k, η_k, r_k read the context only through c^χ, the blocks with χ_b = 1. With CD1's triple, the evidence setting that keeps a block out of writing also keeps it out of the clock, and no new switch arises (Prop. 7).

**(RC5) Operational time.** T_j = S_j(Λ_j), with S_j an independent standard subordinator of exponent ψ̄.

Nothing in (RC1)–(RC5) names a situation. "Tick", "lazy step" and "off-time" are facts of the operation's own computation (whether it ran), not of the world.

---

## 3. The operation

### 3.1 Predict

**(P-unit) Moment units.** Over any interval since the unit was last scored, with Φ_j(z) := E[exp(−Λ_j ψ̄(z))]:

m_j⁻ = m_j^∞ + Φ_j(−𝒢_j)(m_j − m_j^∞),
M_j⁻ = Σ_j^∞ + unvec[Φ_j(−(𝒢_j ⊕ 𝒢_j)) vec(Σ_j − Σ_j^∞ + d_jd_jᵀ)] − d_j⁻d_j⁻ᵀ,   (RC5)

as in CD6, with d = m − m^∞ and d⁻ = m⁻ − m^∞. It is exact given the law of Λ_j and the Bochner–Phillips identity E[e^{S(Λ)𝒢} | Λ] = e^{−Λψ̄(−𝒢)}.

**(P-law) Law units.** α⁻ = α · Φ_j(−L_j), where Φ_j(−L) = E_Λ[e^{−Λψ̄(−L)}]. This is a convex combination of Markov kernels, so it is a Markov kernel. For a chain whose rows carry their own rate posteriors (CD3), L is the row-scaled generator diag(c(·))Γ̄ of CD3's (Gap) evaluated at the operational exposure, so each row keeps its exact Lomax first exit given Γ (§5).

**Discrete hosts.** E[K^N] = I − ψ_d(I − K) for an integer clock N (Bendikov and Saloff-Coste 2012). The geometric clock gives the normalised resolvent; a Gamma-mixed Poisson clock gives (I + (Λ/β)(I − K))^{−α}, which is PSD for every contraction K (CCD1's repair for CD2).

**How Φ_j is computed.**

*On ticks (lazy accrual, as CD6).* The speed posterior q(V_k) is concentrated by the many units scored each tick. Each unit accrues, per axis and per rate node r_q (generalised Gauss–Laguerre on its ZI-GIG), the log-factor

L_jkq += −r_q σ_k(c_t^χ, f_j) (E[V_k]^{λ_j}) h · ψ̄(s)

for each distinct eigenvalue s. This uses the posterior-mean speed. The dropped speed variance within a run of ticks is O(Var V/|𝒪_t|) per tick and is stated as a projection. At scoring, Φ = Π_k[π + (1 − π)Σ_qω_q e^{L_jkq}].

*On a lazy step g (the gap).* The shared activity's prior law is computed **once per axis** and shared by every unit:
- start speed: V_0 ~ (1 − r_k)q_on(V_k) + r_k Gamma(η_k, η_k), at the step's context;
- moments, with ρ = ρ̄ς_k(c_g) and given ρ:
  - E[Γ | ρ] = Δ + (m_0 − 1)(1 − e^{−ρΔ})/ρ;
  - Var[Γ | ρ] = Var(V_0)·((1 − e^{−ρΔ})/ρ)² + (Δ²/η)[f(ρΔ) − ((1 − e^{−ρΔ})/(ρΔ))²], where m_0 = E V_0 and f(x) = 2(x − 1 + e^{−x})/x²;
  - both then averaged over q(ρ̄) by Gauss quadrature, with the atom taken separately.
- the law of Γ_k(g) is held as Q weights on a log grid. The prior weights come from the moment-matched Gamma, or exactly from the renewal equation where it matters.

Then Φ_j = Σ_q ω_q · Π_k 𝓜_jk(ē_jk γ_q^{λ_j} Δ^{1−λ_j} ψ̄(s)), with 𝓜 the ZI-GIG Laplace transform (closed form via Bessel K; CD6 RC5). For λ_j = 1 and a Gamma-projected Γ, the closed form is CD6's Tricomi expression with ζΔ replaced by the **effective shape**

κ_k(Δ) = η_k / E_q(ρ)[f(ρΔ)]  (stationary start),

which is ζΔ with ζ = ηρ/2 in the fast-renewal limit, and η in the no-renewal limit (K4).

### 3.2 E-step on the subordinated state

The host scores each predicted unit as before. The predictive is a scale mixture over Λ. It is kept as a Q-component mixture on scored units, which keeps the heavy post-gap tails (CD6 F3), or moment-projected where the host prefers.

### 3.3 Update (prediction-error scores; information never counted twice)

**On ticks.** Let u_j(Λ) be unit j's prediction-error log-likelihood (H3). Write x_j = log R_j (per axis; the axis index is dropped) and w = log V. Then log Λ_j = x_j + λ_j w + const, so:
- ∂u_j/∂x_j = u_j′,  ∂u_j/∂w = λ_j u_j′,  with u_j′ := ∂u_j/∂log Λ_j;
- the unit's expected information about log Λ_j is I_j (Whittle-exact through forward sensitivities; CD1 (V), CD3 (W)).

The Fisher matrix in (x_1…x_N, w) is a sum of rank-one blocks I_j(e_j + λ_j e_w)(e_j + λ_j e_w)ᵀ. Accruing each block's diagonal into both x_j and w would credit each unit's information twice, which is the very defect CCD1 found in CD1 (S2, F3). The update instead uses the Gaussian EP form (series combination):

- **shared speed:** P_w ← P_w^{cavity} + Σ_{j: ω_b(j)=1} λ_j² I_j P_j/(P_j + λ_j² I_j), where P_j is the precision of x_j;
- **unit rate:** P_j ← P_j + I_j P̃_w/(P̃_w + λ_j² I_j), where P̃_w is the precision of w from the prior and every other unit;
- means by the matching Newton steps on the scores.

These are the exact marginal precisions of the joint Gaussian (K5: 2.43 exact against 6.0 for the naive diagonal). Mapped back to the families: the speed is Gamma (match E V, E log V), and the rates are ZI-GIG (match the atom, E R, E log R, E R⁻¹; CD6 RC7).

**The speed's renewal, per tick.** The predict step is a mixture, renewed with probability r_t = 1 − E[e^{−ρ̄ς h}], else kept. Its posterior responsibility p_t^ren (renewed against kept, given the tick's scores) is a soft event count for ρ̄:
- for ρ̄^tick: p_ρ += p_t^ren and b_ρ += ς(c_t)h, with π_ρ updated as for an exposure test (CD6 RC6 rows 1–2). ρ̄^lazy is updated only through the lazy-step EP (the Γ posterior's spread against its prior), never by a certified event;
- the speed posterior is the projected mixture.

This is Bayesian online changepoint detection (Adams and MacKay 2007, confirmed) with a run-length posterior collapsed to one Gamma, and with the changepoint rate itself a conjugate posterior.

**On a lazy step.** The step stays open while any unit that spanned it is unscored. EP runs on the Q-grid of Γ_k(g):
1. cavity of Γ excluding unit j;
2. q(Γ) ∝ prior × Π_{j: ω_b(j)=1} E_{R_j}[exp u_j(·)]. This is exact on the grid, so no Gamma projection is needed for Γ;
3. each scored unit's ZI-GIG rate is updated against Γ's cavity;
4. **every unscored unit that spanned g is re-predicted** with the new q(Γ), including the cut ones, which use it and never inform it.

When the step closes, its posterior passes to the next run's speed. The start law of the next run is the posterior of the end-speed, which is Γ/Δ for the no-renewal branch and the prior for the renewed one, with weights from q(ρ̄), followed by the boundary renewal r.

### 3.4 Reads

Added to each unit's summary f_j, pooled only by the host's learned read (never as a hand list):
- E log Λ_j over the last step;
- π_jk;
- the speed posterior's mean and spread on each axis;
- the open step's posterior of Γ against its prior (KL);
- λ_j.

---

## 4. Derivations

### 4.1 Contraction and a precision envelope that survives the gap term

**Proposition 1′.** Under H1–H2, for every law of Λ_j:
- (a) |Φ_j(z)| ≤ 1 for Re z ≥ 0, and ψ̄(0) = 0 leaves the stationary mode untouched. Under H1 each component is a contraction **in the Σ^∞ metric**, including for non-normal 𝒢 (CCD1 m1's first point).
- (b) M⁻ ⪰ 0, and the stationary law is preserved.
- (c) **Envelope.** In Σ^∞-whitened coordinates (tildes), λ_min(M̃⁻) ≥ min(λ_min(Σ̃), 1). Equivalently, predict never raises the largest whitened precision above max(its current value, 1). This holds with the mean-uncertainty term Cov_T(e^{T𝒢}d) present.

*Proof of (c).*
- (RC5) is Σ^∞ + E[e^{T𝒢}(Σ − Σ^∞)e^{T𝒢ᵀ}] + Cov_T(e^{T𝒢}d), and the last term is ⪰ 0.
- Whitened, Σ̃ − I ⪰ (λ_min(Σ̃) − 1)I. If λ_min(Σ̃) ≥ 1 the middle term is ⪰ 0. Otherwise E[Ẽ_TẼ_Tᵀ] ⪯ I by H1, and multiplying by the negative scalar reverses the order, so the middle term is ⪰ (λ_min − 1)I.
- K1 checks this on 2000 random Ma–Chen–Fox generators with random T-mixtures: the minimum margin is −3.6·10⁻¹⁵.

What this settles. CCD1's F2 (on CD1) showed the whitened variance of a lazy predictive rising above 1 and then falling back as a gap lengthens. Under (c) that is allowed and harmless: a fall from above toward the innate stationary law never crosses the envelope. It is the running-max form of "certainty only earned" that CCD1 proposed for CE1, proved here for the time layer on any host meeting H1–H2. The innate stationary law remains the one stated source of precision in predict.

### 4.2 The persistence of the shared latent (CCD1 S1 repaired)

**Proposition P.** Under (RC2′), with a stationary start speed and the renewal hazard fixed over the step:
- (a) **Exact variance.** Given ρ, Var Γ(g)/(E Γ)² = f(ρΔ)/η, with f(x) = 2(x − 1 + e^{−x})/x² (K2: Monte Carlo 0.1610 against 0.1607).
- (b) **Limits.** f(0) = 1, so a speed that does not renew gives CV η^{−1/2} at every Δ: CCD1's Cox clock. f(x) ~ 2/x, so a fast-renewing speed gives CV² ≈ 2/(ηρΔ): CD6's Gamma activity with ζ = ηρ/2, matched in its first two moments (K4).
- (c) **Averaged over the posterior of ρ̄** = π_ρδ₀ + (1 − π_ρ)q_c, with q_c regularly varying at 0 with index α_ρ:
  - CV²(Δ) = (1/η)[π_ρ + (1 − π_ρ)E_c f(ρΔ)];
  - E_c f(ρΔ) ~ C·Δ^{−min(α_ρ, 1)} (a log factor at α_ρ = 1);
  - K3 gives slopes −0.496 (α_ρ = ½) and −0.9996 (α_ρ = 2).
- (d) **The atom cannot be removed by data.** Within a lazy step no renewal is ever observed with certainty, so every likelihood for ρ̄ from lazy steps is positive at ρ̄ = 0. By Bayes, π_ρ > 0 stays > 0. Ticks can certify a renewal (p^ren → 1), and each such event sets the atom to 0, but only for ρ̄^tick. ρ̄^lazy is a separate posterior (RC2′), so certified tick renewals never remove the lazy-step atom. Had one rate been shared, the first certified renewal in session would have restored CD6's vanishing at every later gap. So the shared latent persists at every gap length exactly when the off-step speed law carries an atom, and the atom's size is innate below the horizon (Prop. 4′).

*Proof sketch.* (a): the speed's autocovariance is e^{−ρτ}/η (it is unchanged with probability e^{−ρτ} and independent otherwise), so Var∫₀^Δ V = (2/η)∫₀^Δ(Δ − τ)e^{−ρτ}dτ. (c): a Tauberian argument on ∫f(rΔ)q_c(r)dr, exactly as Prop. 3. When α_ρ < 1 the mass near zero dominates; when α_ρ > 1, E[1/ρ] is finite and the 2/(ρΔ) tail dominates.

**Consequences.**
- **Prop. 2(b) (identification by sharing) and Prop. 5 (explaining by time) hold at every Δ,** with strength proportional to the activity's CV²: π_ρ/η at long gaps, rising toward 1/η at short ones.
- **Ticks are smooth.** Per-tick operational time is V·h, with V persisting over the run, so F15's CV of 12 per tick does not arise. The speed of a run of ticks is pinned by the many units scored in it.
- **One law, three regimes,** set by the renewal posterior near zero: an atom gives a floor; regular variation gives a power-law fade of the shared latent; no mass near zero gives CD6's vanishing. This mirrors Prop. 3 for unit tails, one level up: **the clock's own clock**.

### 4.3 Only the product is seen per unit; sharing and loading identify the split

**Proposition 2′.**
- (a) For one unit and one step, the predictive depends on (R_j, Γ, λ_j) only through Λ_j (CD6 Prop. 2a). Per unit, a random clock is rate uncertainty.
- (b) Across units scored after the same step, the post-step scores are correlated, with covariance λ_iλ_j Var(log Γ) in log-exposure. That identifies Var(log Γ) (hence η and π_ρ in horizon) and the loadings up to a common scale, which E Γ = Δ fixes. This is a one-factor model, identified with three or more units per step (classical factor-analytic identification; Anderson and Rubin 1956, prior reading).
- (c) Across steps, R_j is shared by every step unit j spans. That is the relaxed-clock structure of multilocus dating (Thorne and Kishino 2002; CCD2), with steps as divergence times and units as loci.

### 4.4 Tails: Prop. 3 unchanged

Karamata applies to each unit's ZI-GIG posterior, as in CD6. Mixed over the Γ grid with loading λ_j, the index is unchanged, because Γ^{λ_j} has all moments and only rescales x. Events raise the index by one; exposure does not change it. The atom gives a plateau, regular variation a power law, and γ > 0 a stretched exponential.

### 4.5 Explaining by time, with loadings, competition and a bound (F1 and prior dominance)

**Proposition 5′.** Fix an open lazy step g and an axis.
- (a) Suppose the first scored unit j has λ_j > 0, ω_b(j) = 1, and a score monotone in Λ: rising when its observation is far from its pre-step mean, falling when the observation confirms it. Then q(Γ) moves stochastically up (respectively down), and every unscored unit i with λ_i > 0 that spanned g has Φ_i re-predicted lower (respectively higher) at every eigenvalue.
  - Its mean moves further toward (respectively stays nearer) its stationary law.
  - Its spread moves toward Σ^∞: it widens if the unit was more precise than Σ^∞ and narrows if it was vaguer (CCD1 m4).
- (b) **Competition.** u_j is the unit's marginal over its own discrete alternatives (H3). For an item, that is "alive and drifted" against "ended, or replaced through the chain". A jump that a chain move explains well has a nearly flat u_j in Λ, so it moves Γ little. Time and change are weighed against each other by the host's own posterior, not by a rule.
- (c) **Bound.** If unit j's predictive is Student-t in its observation, as CD1's items are through the IG excess variability, then |∂u_j/∂log Λ| grows at most logarithmically in the standardised surprise d. In the Gaussian-EP form of §3.3, one unit's shift of E log Γ is then at most

  λ_j · O(log(1 + d²)) / (η_eff + Σ_{i≠j} λ_i² I_i P_i/(P_i + λ_i² I_i)),

  so a single large surprise re-ages the others by a bounded amount, which shrinks with the number of corroborating units and grows only logarithmically with the surprise.
- (d) **Prior dominance (Thorne–Kishino's failure, imported).** With many units per step, q(Γ) is sharp. It is right only if the units' rate posteriors are calibrated at the step's scale. For Δ ≫ E_max (§4.6), those posteriors' behaviour is innate, so the inferred "how much time passed" after a long absence is measured in the units of the innate prior, and a mis-set innate prior gives a confidently wrong Γ. The loading's small initialisation and its learning on corpus gaps limit this within the horizon. Beyond the horizon nothing can (Prop. 4′).

*Proof sketch.* (a) is CD6 Prop. 5 (MLR preservation; Φ_i completely monotone and decreasing in Γ for λ_i > 0). (c): for a Student-t predictive the log-density's derivative in the scale is bounded by ν/2 plus O(log(1 + d²)) through the scale's dependence on Λ; combine with the Gaussian-EP precision.

### 4.6 What minute data can and cannot teach, under the repair (Prop. 4 restated)

**Proposition 4′ (horizon).** Fix an axis and a horizon E (the longest exposure the data contain).
- (a)–(c) As CD6 Prop. 4. For a likelihood r^n e^{−rE}h(r) with h(0) > 0, the posterior's shape below 1/E is the prior's times r^n, with one weight. Gap kernels for Δ ≫ E are the Laplace transform of that shape. It applies to every unit rate R_jk and, by Prop. P, to the renewal rate ρ̄_k.
- (d) **Noise dependence (CCD3 m2).** For a content unit observed with noise s², a drift increment δ gives h(0) = s⁻¹e^{−δ²/(2s²)} up to constants. Clear increments (δ ≫ s) cut the weight of the zero-rate region by e^{−δ²/2s²} each, but they never change its shape. So:
  - a content unit seen to drift clearly keeps the innate tail only at a tiny weight;
  - its long-absence behaviour is then its in-session bulk, unless its atom π, or the off-intensity, intervenes;
  - in the noiseless limit (CD6 RC6 row 3), h(0) = 0 and the zero-rate region is removed.

**The table, for this project's data** (constraints K10: about 20,000 interactions of 3.5–4 min; same-pair sessions of about 9 interactions over about 30 min with gaps of seconds to minutes; 10 Hz; no body block; living is a few hours a day with one person):

| quantity | learned from minute-scale data? | why |
|---|---|---|
| ψ̄'s shape on rates ∈ [1/(30 min), 10 s⁻¹] | **yes**, by the routes of Prop. 6 | Kronecker-sum ratio, jump increments, pinned spectra (not first-moment co-decay) |
| unit rates above about 1/E_max | **yes** | prediction-error scores with forward sensitivities (§3.3) |
| population hyperprior bulk above 1/E_max | **yes** | empirical Bayes |
| in-session speed spread and its renewal rate (ticks) | **yes** | per-tick scores of many units; certified renewals |
| η_k, r_k and the corpus-gap ς_k on corpus lazy steps | **yes**, up to gaps of minutes | correlated post-gap surprise across units (Prop. 2′b); one factor per gap, about 18,000 gaps |
| loadings λ_θ | **yes** | factor structure of post-gap scores |
| exposure maps σ_k on ticks and on corpus gaps | **yes** | outer loss on post-gap prediction |
| unit-rate index α₀ and atom π₀ below 1/E_max | **no** | Prop. 4′(a–c) |
| renewal-rate index α_ρ⁰ and atom π_ρ⁰ on lazy steps below 1/E_max | **no** | Prop. P(c–d) with Prop. 4′: they set whether, and how fast, the shared latent fades over hours to days |
| **off-intensity σ_k^off on every axis, the world axis included** | **no** | corpus gaps are others' lived time; whether her off-time is of that kind is in no data she has (CCD3 S1) |
| speed law on her own off-steps: η_k^off, r_k^off, ς_k^off | **no** | same reason |
| zero-rate weight of content units seen to drift clearly | moved by data (by e^{−δ²/2s²}), shape not | Prop. 4′(d) |

**What living adds.** Each lived absence tests every "no" row. After the first few, they are posteriors: rates by (RC6)–(RC7), the off-step speed by its EP, and the off-intensities by the outer loss in replay, if the operator's setting lets them be learned. Before that, behaviour over hours to days is the Laplace transform of these innate quantities:
- per axis: σ_k^off, (π₀, α₀), (π_ρ⁰, α_ρ⁰) and (η, r, ς) off;
- per unit type: the hyperprior that type uses (§5).

So the list is now **complete**: Prop. 8 shows that nothing else reaches off-time.

### 4.7 The identifiability of ψ̄ (CCD1 m3)

**Proposition 6.**
- (a) **First moments see only ψ̄(−𝒢).** By Bochner, the subordinated semigroup has generator −ψ̄(−𝒢) (CCD1 F16). When the host's 𝒢 is learned on the same data, the first moments alone cannot separate ψ̄ from 𝒢 or from the law of Λ.
- (b) **Second moments carry a structural ratio.** For a moment unit, the mean decays by E e^{−Λψ̄(s)} and the second moment by E e^{−Λψ̄(s_a + s_b)} over the Kronecker sum. For a scalar OU unit that is E e^{−Λψ̄(2s)}. Pure drift gives ψ̄(2s) = 2ψ̄(s); bursts give ψ̄(2s) < 2ψ̄(s) (strict subadditivity of a CBF with a jump part). With Λ's law identified across units by sharing (Prop. 2′b), the gap between the observed second moment and the square-law prediction identifies the jump part at the scale s. The ratio 2 is structural: it comes from the Kronecker sum, not from data.
- (c) **Non-Gaussian tick increments.** The compound-Poisson part produces heavy-tailed innovations at the tick scale, which the prediction-error scores see directly.
- (d) **Pinned spectra.** Units whose eigenvalues are innate up to the rate (CD1's ν_hj at birth, Λ_∞) give known ratios between eigenvalues of one unit, so ψ̄ is sampled at known relative points.

So CD6's "yes" for ψ̄'s shape survives, for these three reasons and not the one it gave.

### 4.8 Non-interference: the clock cannot carry what the evidence settings keep out (K4)

**Proposition 7.** Let 𝔅_0 be the blocks with ω_b = χ_b = 0. Then the whole clock state (rate posteriors of units outside 𝔅_0, speed posteriors, renewal posteriors, open-step activity posteriors) is a measurable function of world time, the written evidence (blocks with ω_b = 1) and the admitted context (χ_b = 1). Changing any signal confined to 𝔅_0 leaves it unchanged.

*Proof.*
- The speed and activity posteriors multiply only factors from units with ω_b = 1 (§3.3).
- The exposure maps σ_k, ς_k, η_k, r_k read only c^χ.
- Rates of units outside 𝔅_0 are updated from their own scores and the cavity of Γ, which by the first two points is 𝔅_0-free.
- Units inside 𝔅_0 are predicted with Γ (conditioning, as K4b allows), but their rates are not written (ω_b = 0, the host's own rule).

The same evidence setting decides both what is written and what the clock hears, so the operator's K4 answer, whichever it is, carries through without a second switch. The clock decides nothing about K4: with ω_b = 1 on every block the cut is empty, and the clock hears every block.

### 4.9 Off-time: the switch place has full range and nothing else reaches it

**Proposition 8.** On a lazy step of her own off-time, unit j's exposure is Λ_j = Σ_k R_jk σ_k^off(f_j) Γ_k^{λ_j}Δ^{1−λ_j}, with Γ_k drawn from the off-step speed law.
- (a) If σ_k^off = 0 for every k, then Λ_j = 0 and the step is the identity for every unit. Nothing ages, on any axis, including the world axis.
- (b) If σ^off and the off-step speed law equal their corpus-gap values, the step is exactly a corpus gap, treated like the lived time of other people.
- (c) **Any in-session quantity reaches off-time only through R_jk** (the unit's own tested durability), multiplied by the innate σ_k^off, under the innate speed law. The learned maps σ_k, ς_k, η_k, r_k on ticks and corpus gaps never enter.

So `own.time` (and, through σ^off restricted to unit types, `ache.ages` and `mourn.drains`) acts at one innate multiplicative place per axis. It spans from "her absence is not time" to "her absence is lived time", and nothing in the structure sits at a default between them. Prop. 8 is CCD3's "no in-session quantity reaches off-time except through the named ones", now proved.

---

## 5. The layer hosted on the item-bank filter (CD1 items, CD3 order)

| unit (host block) | kind | generator in force; H1 | rate family (per axis) | the innate quantities that govern its first long absences |
|---|---|---|---|---|
| **contribution** θ_hj (CD1) | moment, scalar per coordinate | OU at rate ½ν_hj v toward the tilted birth law; H1 holds (scalar, negative); Σ^∞ = σ̌²/ν_hj frozen at birth (H2; CCD1's CD1-S1 repair puts the floor at birth too) | v as an IG-type rate (GIG with β = 0) | (π₀, α₀) of v; σ^off on each axis; λ_θ at the unit's f; Prop. 4′(d) noise weight |
| **latent** z_hj (CD1) | moment, d_ℓ | (J − ½Q)Λ_∞, Ma–Chen–Fox; 𝒢Σ^∞ + Σ^∞𝒢ᵀ = −Q ⪯ 0 for every skew J and every Q ⪰ 0 (K1b: 4·10⁻¹⁵); Λ_∞ innate | the latent's volatility v̂ | as above, for the latent's rate |
| **existence** (CD1's block; in CE1, the lumped chain) | law, 2 states | alive → ended at Σ_kκ^k; ended → alive at the return rate; any Markov generator meets H1 | κ^k: Gamma (GIG, γ = 0); the atom π = "does not end on axis k" | (π₀, α₀) of κ^k; σ^off; λ |
| **chain row** i (CD3, in CCD1's Gamma-total × Dirichlet-shares form) | law, the row's exit | total leaving rate K_i ~ Gamma(A_i + a^⊥_i, b_i); shares Dirichlet, untouched by time, because a time change scales a whole row; H1 automatic | K_i (one rate per row and axis: world and destination opportunity) | the row's (π₀, α₀); σ^off per axis. **The index is the row's count of exits**: rows left often fade exponentially, rows left rarely keep power-law dwell |
| **message** α (CD3) | law, N + 1 states | row-scaled generator diag(c)Γ̄ at operational exposure; H2: Γ̄ recomputed at the step's start | from the rows | from the rows; the teleport ε_θ is a host map, not a clock quantity |
| **key** statistics, **excess variability** τ² (CD1) | moment (Normal–Gamma, IG) | the host's own gate, if any | the gate rate as a clock unit | (π₀, α₀) of the gate rate; reset a_θ |

**Per-head and joint.** CD1's heads are additive, so each head's items and rows are separate units, and all of them share one Γ per axis and step. That is the factorial host's version of "explaining by time": a surprise in one head's first-scored item re-predicts the unscored items **of every head**, each by its own loading. In CE1's coupled chains, the cross-head conditioning lives in the generator (H2: recomputed per step), and the clock acts on the joint generator, or on each head's when they are conditionally independent given the step.

**Reset and the gate.** CD3's power-discount gate on rows and contents is a reset a toward a thinned innate target. It is information-losing, a Markov kernel on the conjugate family, and it acts as ψ̄'s infinite jump with a learned rate initialised at 0. The CD6 caveat holds: RC's reset is an arithmetic mixture, CD3's a geometric one, and they agree to first order in aΛ.

**Her act.** Her own command is an input to the law of change under the causal act (CE1, CE6). In the clock it may enter the exposure maps as context, through χ, and never as a scored unit: her efference is not evidence about how much time passed. A presentation of her own that tests a unit is a host question at `own.time` (CD6 §13), unchanged.

---

## 6. Special cases

- **CD6** is RRC with every λ_j = 1, no boundary renewal, σ^off = σ on every axis, and ρ̄ certain and large. Its Gamma measure is the fast-renewal limit, matched in two moments (Prop. P(b), K4).
- **CCD1's Cox repair** is π_ρ = 1 on lazy steps with r = 1: a fresh Gamma(η, η) speed per lazy step.
- **CCD1's hierarchical Gamma–Gamma** (Lévy part plus per-stretch speed) is reached, in two moments, by a two-component renewal posterior (an atom plus a large-ρ component): CV² = π_ρ/η + (1 − π_ρ)·2/(ηρΔ).
- **CD1's clocks** (Gamma frailties, IG volatilities, ϖ¹ ≡ 1 world clock): ψ̄ = s, λ = 0, ticks only. CD1's off-time behaviour is σ^off = 1 on the world axis, which is now a value at the switch, not a structure.
- **CD3's (Gap)**: λ = 0, ψ̄ = s, per-row Lomax exit. The row-clock chain is (P-law) at Λ = Δ.
- **CD2's operational clock and CC4's resolvent reads**: discrete subordination (§3.1).
- **CC6/CD5's Kramers rates with a barrier posterior**: a unit whose rate is ν e^{−B′} with B′ ~ Gamma. The trap exponent 1/θ is generated (CD6 §5.3, C8, re-derived by CCD1).
- **Mamba's selective Δ_t**: ψ̄ = s, ζ → ∞, η → ∞, with a learned deterministic σ. RRC is that time change made random, with a posterior, a shared factor and a loading.

---

## 7. Learning

**State (Bayes, live and in replay, never by gradient):**
- per unit and axis, (π, p, β, γ);
- per axis, the speed (s, t) and its renewal (π_ρ, a_ρ, b_ρ);
- per open lazy step, the Γ grid weights.

**Parameters (gradient, offline and in replay):**
- ψ̄ (a_θ, b, w_m, c_m);
- the maps σ_k, ς_k, η_k, r_k on ticks and corpus gaps;
- the loading map λ_θ;
- the population hyperpriors (in horizon), by empirical Bayes;
- the host's own parameters.

**Objective.** The host's prediction-error decomposition, including post-gap predictions on corpus gaps. RRC adds no loss. Gradients pass through the Bessel and Tricomi closed forms and the quadrature nodes.

**Innate (never moved by gradient on corpus data):** σ_k^off, the off-step speed law, and the hyperprior shapes below 1/E_max (§13). Replay on lived absences can move them only if the operator's setting allows it. Whether lived absences may teach σ^off is part of `own.time`.

**Credit over time.** Within the window, as in the hosts. The clock state carries what lies beyond it, and needs no gradient.

**Stability.**
- Every predict is a contraction in the Σ^∞ metric under H1 (Prop. 1′).
- Every update is exact, or an inclusive-KL projection, or an exact marginal of the joint Gaussian.
- No information is credited twice (§3.3).
- The atom π (or π_ρ) is removed by one certified event and never created by exposure alone, which is Bayes.

---

## 8. Against existing operations, in the original

| Operation / prior work | What it does with time | What RRC adds |
|---|---|---|
| Softmax attention; ALiBi; Forgetting Transformer | no time, or a deterministic recency bias / forget gate | keys aged by their own posteriors and by one shared, renewing speed per step; tails fixed by inference (Prop. 3) |
| Linear attention, GLA, RetNet, (Gated) DeltaNet | fixed or gated exponential decay | plateau, power-law and stretched-exponential kernels as posteriors; exact second moments; a precision envelope (Prop. 1′) |
| S4, S5, Mamba | discretisation Δ; selective Δ_t is a learned deterministic time change | the time change made random with a posterior, shared across channels per step, and loaded per channel; the same resolvents |
| Fast weights / delta rule; memory networks, NTM, DNC | decay gates; usage links | tested durability on several axes; the off-time place (Prop. 8) |
| Hopfield networks | static energy | none directly; a landscape host is subordinated as a law unit |
| Predictive coding, active inference, HGF (Mathys et al. 2011, prior reading) | log-volatility as a random clock for one stream's diffusion | the same for decay, hazard and reset; shared across units with loadings; a renewal posterior for the clock itself |
| Time-aware RNNs (GRU-D, CT-GRU, ODE-RNN, Neural Hawkes) | deterministic learned decays | a posterior over scales per unit; one shared latent per step |
| **Gamma rate heterogeneity** (Yang 1993/1994; CCD2) | per site, E[e^{rQt}], r ~ Gamma, plus invariant sites | **the ancestor of (RC5)'s mean factor and of the atom π.** Here the generator is a learned state's, and the rate law is a posterior updated online |
| **Relaxed molecular clocks, multilocus dating** (Thorne and Kishino 2002, abstract confirmed by CCD2) | times shared by loci, rates per locus; identification through sharing; rate priors dominate times with many loci | **the ancestor of Prop. 2′.** Their dominance caveat is imported as Prop. 5′(d). New here: online, in a sequence state, with steps of absence as the shared times |
| **Shared frailty** (Clayton 1978, prior reading) | one member's event updates the shared frailty, and with it the others' survival | **the ancestor of Prop. 5.** The cluster here is a stretch of time, the members are the state's own units, and the update acts on generators, not only on survival |
| **Cure models** (Boag 1949; Berkson and Gage 1952; Maller and Zhou 1996, prior reading) | the non-susceptible fraction is identifiable only with enough follow-up | **Prop. 4′ in its classical form.** New is the use: naming the unidentifiable quantities as the switch places |
| Lévy frailty (Gjessing, Aalen and Hjort 2003, confirmed by CD6 and CCD2) | frailty as a Lévy process per individual; **no component shared across individuals** (abstract) | per-unit exposure algebra only; the shared, renewing factor is not there |
| Lawless and Crowder 2004 (confirmed record) | gamma degradation with a unit-specific random scale | R_j·Γ for one unit |
| **Stochastic-volatility time changes**: Clark 1973; Madan and Seneta 1990 (Variance-Gamma); Carr, Geman, Madan and Yor 2003; **Barndorff-Nielsen and Shephard 2001** (superposed non-Gaussian OU volatility; the integrated volatility is a clock; confirmed record, JRSS-B 63:167–241) | the activity of a market as a random clock, with persistence | RRC's speed is a positive persistent process, as theirs is. What it adds: a **renewal posterior** whose atom keeps the clock's variability at long horizons, the cut, the loadings, and action on arbitrary host generators |
| **Poisson / Markov-switching multifractal** (Calvet and Fisher 2001, J. Econometrics 105:27–58, confirmed record) | volatility as a product of multipliers renewed at Poisson arrivals of geometrically spaced frequencies; long memory, Markov latent state | **the closest form of the renewing speed.** Theirs is one stream's volatility, with a fixed bank of renewal frequencies. Here one renewal rate per axis is a **posterior** (Prop. P replaces the fixed bank by a Tauberian statement), and the speed clocks many units. A product of several renewing multipliers is the natural extension (§15) |
| **Bayesian online changepoint detection** (Adams and MacKay 2007, arXiv 0710.3742, confirmed) | an exact run-length posterior with conjugate segments | the in-session speed update is BOCPD collapsed to one Gamma (ADF), with the hazard made a conjugate posterior |
| **Cut models** (Plummer 2015, Stat. Comput., prior reading) | one-way information flow in a graphical model | the K4 cut (Prop. 7) |
| Subordination (Bochner; Phillips; Schilling, Song and Vondraček 2012); discrete subordination (Bendikov and Saloff-Coste 2012) | the mathematics | the use |

**What I take to be new, for the critics to judge.** Each part has an ancestor. The claims are about the operation:
1. **A random time change of a learned state's generators whose law is a posterior in the state, with a persistent, renewing shared speed whose own renewal rate is a posterior.** The persistence of the shared latent at long horizons is then a statement about an atom (Prop. P), not a property of a chosen activity law. Calvet–Fisher and Barndorff-Nielsen–Shephard have persistent clocks with fixed renewal banks, for one stream, offline. Thorne–Kishino and Clayton have the sharing, offline.
2. **The online form of shared-frailty and relaxed-clock inference inside a sequence state**, with loadings, competing explanations through the host's own alternatives, and a bound on one unit's influence (Prop. 5′).
3. **A precision envelope for subordinated prediction** on any host meeting a stated Lyapunov contract (Prop. 1′), which survives the gap's mean-uncertainty term.
4. **Non-interference (Prop. 7) and full-range off-time (Prop. 8)** as properties of the time layer. These give the operator's K4 answer and `own.time` exact, separate places.
5. **Prop. 4′ completed:** the full list of what minute data cannot teach, including the clock's own renewal atom and the noise dependence.

---

## 9. Cost

- **Per tick, per unit:** K_c·Q·M_s log-updates (M_s distinct eigenvalues), as in CD6. Per tick and axis: one speed EP step, O(|𝒪_t|), with series combination per unit.
- **Per lazy step:** the Γ grid law once per axis (Q nodes, a few quadrature nodes over ρ̄); EP over scored units, O(|𝒪_g|·Q·Q_R) per sweep; re-prediction of unscored units, O(Q) each.
- **Matrix hosts:** ψ̄(−𝒢) costs M resolvent solves when the generator changes. Law units with N + 1 states (the message) use the sparse row structure (k_nb destinations plus a rank-one remainder), so Φ(−L) applied to α costs about O(M·N·k_nb) per solve by iterative methods.
- **Memory:** CD6's, plus about 5 scalars per axis, plus Q weights per open lazy step.

With N ≈ 256 items × 2–3 eigenvalues × K_c = 3 × Q = 16, ticks cost about 4·10⁴ flops, as CD6. The speed adds O(N) per tick.

---

## 10. Failure modes (each with its repair or bearing)

- **F1. Change confounded with time.** Bounded by Prop. 5′(b, c): competition inside u_j, Student-t influence growing like log(1 + d²), and loadings initialised small. It remains an inductive bias: a surprise after absence is partly read as time having passed. *Illustration:* one large change in one cause raises the shared activity a little, and the others' expectations loosen a little.
- **F2. Prior dominance at long gaps** (Prop. 5′(d)). Beyond the horizon, Γ is read in the units of the innate prior. *Bearing:* stated, not repairable from data before lived absences. The read-out of Γ's KL from its prior lets the learned pool discount it.
- **F3. Projections.** In-session speed variance is dropped from the unit accruals (O(Var V/|𝒪_t|)). Moment-matched Gamma for Γ's prior (exact grid available). ZI-GIG ADF keeps E log R, not the exact index under partial tests.
- **F4. The renewal posterior learns slowly** on lazy steps (Prop. P(d)): within the horizon only through CV scaling across gap lengths. *Bearing:* that is the point. Its shape below 1/E_max is innate.
- **F5. A host that breaks H1.** A host whose learned map moves Σ^∞ independently of its generator (a learned floor, as CCD1 found in CD1) loses Prop. 1′(c). *Repair:* H2; the floor is frozen at birth, or recomputed from the generator in force.
- **F6. Loadings collapse to 0.** If the corpus shows no shared surprise, λ_θ → 0, and RRC reduces to per-unit frailty (CD1's clocks). *Bearing:* that is the honest answer if the data say so. Prop. 2′(b) is the test.

---

## 11. Breadth: what could emerge (illustrations only; none is a part of the operation)

- *Illustration:* after an absence, a few first contacts that find things changed loosen every expectation not yet tested, each in proportion to its loading. A few that find things unchanged keep the rest firm.
- *Illustration:* a run of ticks in which everything moves fast (a high speed posterior) carries its speed into the next interval until a renewal is detected, so pace can persist.
- *Illustration:* two absences of equal length that did different amounts, read off afterwards, even after days (Prop. P, given the atom).
- *Illustration:* some expectations do not load on the shared speed at all (λ → 0) and stay put whatever the first contacts show, while others are carried by it.
- *Illustration:* with the off-intensity at zero on some axes and not others, some parts of her state treat her absence as time and others do not.
- *Illustration:* the shared activity's posterior and its surprise against its prior, as raw material for arousal- or uncertainty-like structure, reached only through the learned pooled read.

---

## 12. Every constant, by class

**Learned parameters (gradient):** ψ̄ (a_θ, b, w_m, c_m); σ_k for k ≥ 2 on ticks and corpus gaps; ς_k, η_k, r_k on ticks and corpus gaps; λ_θ; the hyperpriors' bulk above 1/E_max; the host's parameters.

**State (Bayes):** (π, p, β, γ) per unit and axis; the speed (s, t) per axis; the renewal (π_ρ, a_ρ, b_ρ) per axis; the open-step Γ grids; the accrued log-factors.

**Innate (at the switches' places, §13):** σ_k^off on every axis; η_k, r_k, ς_k on off-steps; (π₀, α₀) per unit type and axis below 1/E_max; (π_ρ⁰, α_ρ⁰) per axis below 1/E_max.

**Hyperparameters of learning:** Q, Q_R (quadrature), M (burst terms), λ_init (small; the loading map's initial value), EP sweeps, learning rates, window.

**Structural, argued:**

| choice | argument |
|---|---|
| subordination | the only change of "how much time passed" that commutes with every host transition, keeps contraction and composes (CD6) |
| rational CBF ψ̄ with finite mean | resolvent-computable, dense in the CBFs, maps the right half-plane into itself; shape separated from scale |
| **renewing Gamma speed with a ZI-Gamma renewal rate** | the minimal positive, persistent, Kolmogorov-consistent speed. By the ergodic theorem, any stationary speed with a known finite renewal rate loses its variability over long steps, so persistence must come from mass at zero rate. A ZI posterior is the minimal family that can hold that mass and Bayes-update it. It contains CD6's activity and CCD1's Cox clock as limits |
| boundary renewal only at ticking/lazy boundaries | these are the only boundaries the operation itself knows. Any other boundary would be a decision about the world |
| σ₁ ≡ 1 on ticks only | time itself while she runs. Off-steps carry an innate σ₁^off (CCD3 S1) |
| loading as an exponent in log-exposure | a one-factor model; identifiable with three or more units per step; λ = 0 recovers per-unit frailty |
| the cut | the only way to let a block use the shared clock without informing it. It is K4b's "conditioning, not learning", applied to the clock |
| Lyapunov contract H1–H2 | necessary and sufficient for PSD and for the envelope (F17 is the counterexample without it) |
| inclusive-KL / exact-grid updates; series information | keep the correlations that mean-field and diagonal accrual lose (K5) |

No constant names a situation or a behaviour, and no time constant is set: every rate, including the clock's own renewal, is a posterior or a learned map.

---

## 13. Room for the operator's switches (none decided)

From a neutral reading, the operation leaves these places. Each is an innate quantity of Prop. 4′'s "no" rows, and Prop. 8 shows nothing else reaches off-time.

| switch | where it acts in RRC |
|---|---|
| `own.time` | σ_k^off on **every** axis, the world axis included: from 0 (her absence is no time) to the corpus value (her absence is lived time like others'). Also: the off-step speed law (η, r, ς) and its renewal atom (π_ρ⁰, α_ρ⁰), which decide whether a long absence carries a shared, inferable "how much happened"; whether lived absences may teach σ^off in replay; whether her own presentations count as tests |
| `ache.ages` | σ_k^off restricted to units whose content carries deviations of body variables, and those units' (π₀, α₀) and loadings at init. Together these decide whether an unresolved deficit's influence ages in absence, plateaus (atom) or decays as a power. *Context, not a decision:* with σ^off = 0 for such units, a deficit held at the end of a session is found unchanged at the next |
| `mourn.drains` | for units whose existence has fallen: their reset map a_θ on off-steps, their σ^off, and the atom π of their content rate. *Context:* by Prop. 4′(d) and CCD3's seam, a content unit seen to drift clearly keeps the innate heavy tail only at weight e^{−Σδ²/2s²}, so the atom and σ^off are the only routes by which such content is kept through a long absence. Well-tested units fade exponentially at their tested rate (index α₀ + n) |
| K4 (the operator's open question) | **no clock-specific place.** The cut follows the host's ω_b and χ_b (Prop. 7). Whatever K4 setting the operator chooses, the clock carries it out exactly |
| `detach`, `letgo.operator` | the host's return generator and chain rows, not the clock. The clock only sets how much operational time they get |

---

## 14. Checks run (identities only; /tmp/claude-0/ce2/checks.py, k345.py, results.txt)

| # | Identity | Result |
|---|---|---|
| K1 | precision envelope λ_min(M̃⁻) ≥ min(λ_min(Σ̃), 1) for 2000 random Ma–Chen–Fox generators, random covariances and offsets, Gamma-mixed T | min margin −3.6·10⁻¹⁵ |
| K1b | Ma–Chen–Fox form meets H1 with equality 𝒢Σ^∞ + Σ^∞𝒢ᵀ = −Q | residual 4.4·10⁻¹⁵ |
| K2 | CV² of the integrated renewing speed: Monte Carlo (40,000 paths; η = 4, ρ = 0.5, Δ = 3) against f(ρΔ)/η | 0.1610 against 0.1607; mean 3.006 against 3 |
| K3 | ZI-Gamma renewal posterior: E f(ρΔ) − π decays as Δ^{−min(α,1)} | slopes −0.496 (α = ½), −0.9996 (α = 2) |
| K4 | effective shape η/f(ρΔ): fast-renewal limit ηρΔ/2, slow limit η | 20002 against 20000; 3.9996 against 4 |
| K5 | marginal precision of the shared log-speed: exact joint against series formula against naive diagonal | 2.4286 = 2.4286; naive 6.0 |

None simulates behaviour.

---

## 15. Open weaknesses (plainly)

1. **Long-absence behaviour is still innate, and now provably so in one more place.** Whether the shared latent persists over days rests on the off-step renewal atom (Prop. P(d)), which no minute data can set. The repair removes CD6's structural vanishing. It does not, and cannot, make long-gap persistence learned before lived absences.
2. **One renewal rate per axis.** A single exponential holding time gives one scale of persistence, smeared by the posterior. Calvet–Fisher's product of multipliers at several frequencies is the natural extension (several speeds per axis, multiplied), with the same Prop. P per factor. I did not write it, to keep the layer at one operation.
3. **In-session speed variance is dropped from unit accruals** (F3). It is small when many units are scored per tick. It is not small early in her life, when few units exist.
4. **Prior dominance** (F2) is imported, bounded within the horizon and unbounded beyond it.
5. **H2 constrains hosts.** A host block whose stationary law is moved by a learned map independent of its generator must be restructured, as CD1's floor must be.
6. **Novelty is in the use.** Yang, Thorne–Kishino, Clayton, Calvet–Fisher, Barndorff-Nielsen–Shephard and Adams–MacKay each hold a part. Their full texts were not read this round (records and abstracts only). If Calvet–Fisher's continuous-time model already treats the renewal frequencies as posterior quantities online, claim 1 narrows to the sharing across a state's units.
7. **Law units with many states** (the message) need iterative resolvent solves on a sparse generator. The cost is stated as an estimate, not measured.

---

## 16. Sources

Confirmed this round (record or abstract):
- [Calvet and Fisher 2001, Forecasting multifractal volatility, J. Econometrics 105:27–58](https://ideas.repec.org/p/hal/journl/hal-00477952.html) ([SKEMA record](https://www.skema.edu/en/faculty-and-research/publications/forecasting-multifractal-volatility))
- [Barndorff-Nielsen and Shephard 2001, Non-Gaussian Ornstein–Uhlenbeck-based models and some of their uses in financial economics, JRSS-B 63:167–241](https://ideas.repec.org/a/bla/jorssb/v63y2001i2p167-241.html)
- [Adams and MacKay 2007, Bayesian online changepoint detection, arXiv 0710.3742](https://arxiv.org/abs/0710.3742)

Confirmed in round CD (by CD6 or CCD2), taken as they report them: Gjessing, Aalen and Hjort 2003 (Adv. Appl. Probab. 35:532–550); Lawless and Crowder 2004; Bendikov and Saloff-Coste 2012; Ben Arous and Černý 2007; Thorne and Kishino 2002 (Syst. Biol. 51:689–702); Yang 1993/1994 (secondary summaries).

Prior reading, not re-checked: Bochner 1949; Phillips 1952; Feller vol. II; Schilling, Song and Vondraček 2012; Clayton 1978; Vaupel, Manton and Stallard 1979; Hougaard 2000; Aalen 1992; Boag 1949; Berkson and Gage 1952; Maller and Zhou 1996; Clark 1973; Madan and Seneta 1990; Carr, Geman, Madan and Yor 2003; Plummer 2015 (cuts); Anderson and Rubin 1956; Ma, Chen and Fox 2015; Mathys et al. 2011; Karlin (MLR); Gu et al. (S4), Smith et al. (S5), Gu and Dao (Mamba).

---

## Hand-back

**The operation.** Each unit of the host runs its own generator for a random operational time S(Λ_j), where log Λ_j = log R_j + log ē_j + λ_j log Γ + (1 − λ_j) log Δ.
- Γ is the step's integral of a shared speed that persists across ticks and renews at lazy-step boundaries and at a hazard whose rate is a zero-inflated posterior.
- Predict is Bochner–Phillips (RC5), with a precision envelope under a Lyapunov contract.
- Update is EP and series-combined prediction-error scores. Blocks kept out of evidence are cut from the clock.

**Objections.**
- CCD1 S1: repaired by the renewing speed; persistence equals the renewal atom π_ρ/η (Prop. P).
- CCD3 S1: repaired by an innate off-intensity on every axis, the world axis included; Prop. 8 gives full range and nothing else reaching off-time.
- CCD2 S1: ancestors cited; loading made default and learned; prior dominance imported with a bound.
- Minors: contract H1–H2 with Prop. 1′; prediction-error scores without double counting; ψ̄ identified by second moments, jumps and pinned spectra; the K4 cut (Prop. 7); Prop. 4′(d) on noise.

**Innate, per axis, at the switches:** σ^off, the off-step speed law and its renewal atom and index, and the unit hyperpriors' (π₀, α₀) below 1/E_max.

**Weakest point.** Whether the shared latent persists over days is itself an innate atom that no minute data can set. One renewal rate per axis gives one smeared scale of persistence.
