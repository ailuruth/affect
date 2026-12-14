# CD6: The random clock. Absence as a subordinated transition whose law is a posterior in the state

Designer CD6, round CD (core operation, deepening slot), 2026-12-14. Slot (00-brief.md, CD6 row): absence handled by a subordinator, a random time change, whose law is a posterior fitted from gap evidence, so that power laws and the behaviour over hours to days follow from inference and not from a family chosen in advance. The slot asks me to:
- unify CC1's two-clock survival, CC4's gap clock and CC6's barrier-crossing rates as cases;
- say exactly what minute-scale data can teach and what must rest on an innate prior, which stays at the place of `own.time`, `ache.ages` and `mourn.drains`;
- answer every serious objection the round-CC critics raised that bears on gaps and time scales (§6 lists them, each with its answer).

**No validation was run.** No simulation, scripted partner, gate or benchmark. The only computations are eighteen identity checks (C1–C10, §14) in /tmp/claude-0/cd6/checks.py, each checking one equation against quadrature, Monte Carlo or a closed form. Sources marked "confirmed" were checked this round by search (abstract or record); others are from prior reading and marked so.

---

## 0. The operation in one paragraph

Every state in the line so far has parts that carry their own time scales: CC1's items (existence, content drift, reversion), CC4's spectral modes, CC6's wells and barriers. Call each such part a **unit**, with a dissipative generator 𝒢_j given by its host. The random clock (RC) is one operation on any stretch of world time, a tick or a day:
- **Predict.** Each unit is carried by its own semigroup run for a **random operational time**, T_j = S(Λ_j). Here S is a subordinator with a learned shape ψ̄, and Λ_j is the unit's operational exposure: its own rates R_jk times a **shared activity** Γ_k of that stretch on each clock axis k. Mean and second moments are closed forms. They are the Laplace transform of the law of Λ_j, evaluated at ψ̄ of the generator's spectrum (Bochner–Phillips subordination).
- **Update.** Once evidence arrives, Bayes updates two things: the posterior over how much operational time the stretch contained (shared by every unit that spanned it), and each unit's own rate posterior. The likelihood is the host's own innovations as a function of Λ.

The rates and the activity are state, not parameters. **Every gap kernel is the Laplace transform of a posterior.** Its tail over long absences is fixed by that posterior's mass near zero rate (a Tauberian statement, Prop. 3). That mass is what data on a horizon E can reach only through counts and one weight, and not in shape (Prop. 4). That is the exact line between what minutes teach and what an innate prior must carry.

---

## 1. Objects

### 1.1 The host contract (what RC acts on)

A host supplies units j = 1…N. Unit j has:
- a state in moment form (mean m_j ∈ R^{d_j}, covariance Σ_j), or as probabilities over a finite set (existence; CC6's coarse wells);
- an affine generator 𝒢_j: dm/dτ = 𝒢_j(m − m_j^∞), with spectrum in {Re λ ≤ 0}. Its kernel is the stationary subspace, with projector Π_j^0; for a probability generator this is the stationary law;
- a stationary second moment Σ_j^∞. Its value is innate: a population constant, or a function of the key only, frozen after offline training (the CCC1 S3 repair adopted, §6);
- a summary vector f_j (natural-parameter summaries, as CC1 and CCC3 S2 define them) and the context c_t.

Examples (§5 derives each):
- CC1: per item, an existence unit (alive → ended at unit rate, ended → alive at the host's return rate) and per-coordinate content units (OU toward m⁰ at unit rate ½ν₀);
- CC4: canonical modes of the operator, with 𝒢 = (K̄ − I)/h (Poissonised; no logarithm of K is ever taken);
- CC6: the full Fokker–Planck generator, so its within-well OU modes and its Kramers inter-well modes are units together.

A host whose matrices are only given in discrete form uses 𝒢 = (K − I)/h. Its spectrum lies in {Re ≤ 0} whenever K's lies in the unit disc, including negative and complex eigenvalues (CCC1 CC4 m2).

### 1.2 The clock state

| object | shape | family | stored as | class |
|---|---|---|---|---|
| clock axes | k = 1…K_c | — | — | structural (§12) |
| exposure intensity of unit j on axis k | e_jk(u) = σ_k(c_u, f_j) ∈ [0,1] | learned map; σ_1 ≡ 1 (world axis) | evaluated each tick | learned |
| unit rate on axis k | R_jk ≥ 0 | **zero-inflated GIG**: π δ₀ + (1−π)·GIG(p, β, γ), density ∝ r^{p−1}e^{−βr−γ/r} | (π, p, β, γ)_jk | **state** |
| shared activity of stretch g on axis k | Γ_k(g) ≥ 0 | Gamma random measure, mean Lebesgue, burstiness ζ_k | the posterior (shape, rate) per open stretch | **state** while any unit spans g |
| subordinator shape | ψ̄ | complete Bernstein, finite mean (RC1) | (a, b, w_m, c_m) | learned |

GIG contains Gamma (γ = 0; shape p, rate β) and inverse-Gamma (β = 0; shape −p, scale γ). So CC1's two kinds of clock posterior (Gamma hazards, IG volatilities) are one family here. It is conjugate to both kinds of test (§3.3).

---

## 2. The generative model of a stretch of time

Let g = (t₀, t₀ + Δ] be any interval of world time: a tick (Δ = h) or a gap (Δ of minutes to days). The operation is exact or projected Bayes for this model.

**(RC1) The subordinator's shape.** A Bernstein function in Lévy–Khintchine form, restricted to the complete-Bernstein rational class:

ψ̄(s) = a·1[s ≠ 0] + b s + Σ_{m=1}^{M} w_m · s/(s + c_m),  with a, b, w_m ≥ 0, c_m > 0, b + Σ_m w_m/c_m = 1.

Read term by term:
- b is drift: operational time flows smoothly.
- w_m s/(s + c_m) is a compound-Poisson part: bursts of operational time at rate w_m, sizes Exp(c_m), with Lévy density w_m c_m e^{−c_m x}.
- a is a jump of infinite size: a **reset** that sends a unit to its stationary law. It does not act on the stationary mode, since e^{∞·0} = 1.
- The normalisation b + Σw/c = 1 makes the mean operational time equal the exposure. That separates the shape (ψ̄) from the scale (R, Γ).

a may be a learned function a_θ(f_j, c) ≥ 0, initialised at 0 (§5.1).

Functional calculus (C3, exact to 10⁻¹⁵):

ψ̄(−𝒢) = a(I − Π⁰) + b(−𝒢) + Σ_m w_m [I − c_m(c_m I − 𝒢)⁻¹].   (RC1′)

Each burst term is one **resolvent solve**, the computation S4 does with its Cauchy kernel.

**(RC2) Shared activity.** For each axis k, Γ_k is a Gamma random measure on world time: independent increments, E Γ_k(du) = du, and Laplace functional

E exp(−∫ f dΓ_k) = exp(−ζ_k ∫ log(1 + f(u)/ζ_k) du).

So Γ_k(g) ~ Gamma(shape ζ_kΔ, rate ζ_k). It is consistent under splitting the interval (C7), with coefficient of variation (ζ_kΔ)^{−1/2}. ζ_k → ∞ is deterministic world time.

Unit j's **exposure** on axis k over g is A_jk(g) = ∫_g e_jk(u) Γ_k(du):
- σ_1 ≡ 1 gives world time (structural);
- σ_k = ϖ_j, CC1's key-match likelihood ratio, gives opportunity time;
- other σ_k are learned exposure functionals of context and of the unit's own summaries, the body block included (CCC3 CC1 m1).

**(RC3) Unit rates.** R_jk ~ q(R_jk), the unit's zero-inflated GIG posterior. The atom π is the posterior probability that the unit does not age on axis k at all.

**(RC4) Operational time.** With S_j an independent standard subordinator of exponent ψ̄:

Λ_j(g) = Σ_k R_jk A_jk(g),  T_j(g) = S_j(Λ_j(g)).

**Composition is a subordinator** (Bochner): given the rates, T_j has exponent ζ_k log(1 + R_jk e_jk ψ̄(s)/ζ_k) per unit world time on each axis, so the whole construction stays inside one class.

**Why these choices** (argued in §12): subordination commutes with every host semigroup; the Gamma measure is the conjugate, infinitely divisible, scale-carrying positive noise (it is the Variance-Gamma clock of Madan and Seneta 1990); the ZI-GIG is closed under both kinds of test; the rational complete-Bernstein class is dense in the complete Bernstein functions (their Stieltjes representation; Schilling, Song and Vondraček, prior reading), and resolvent-computable.

---

## 3. The operation

### 3.1 Predict (lazy, exact over any interval)

**(RC5) The gap kernel.** Define, for z in the closed right half-plane,

Φ_j(z; g) := E[exp(−Λ_j(g)·ψ̄(z))],

with the expectation over q(R_j·) and the law of Γ·(g). Then, for unit j over g:

m_j⁻ = m_j^∞ + Φ_j(−𝒢_j; g)(m_j − m_j^∞),
M_j⁻ = Σ_j^∞ + unvec[ Φ_j(−(𝒢_j ⊕ 𝒢_j); g) vec(Σ_j − Σ_j^∞ + d_j d_jᵀ) ] − d_j⁻ d_j⁻ᵀ,   (RC5)

with d = m − m^∞, d⁻ = m⁻ − m^∞, and ⊕ the Kronecker sum.

Derivation:
- Given T, the host's stationarity-preserving map gives mean m^∞ + e^{T𝒢}d and covariance Σ^∞ + e^{T𝒢}(Σ − Σ^∞)e^{T𝒢ᵀ}. This is CC1's (P3) form; Q(T) = Σ^∞ − e^{T𝒢}Σ^∞e^{T𝒢ᵀ}.
- The law of total covariance gives (RC5) once two facts are used: E[e^{T𝒢}Xe^{T𝒢ᵀ}] = unvec E[e^{T(𝒢⊕𝒢)}] vec X, and Phillips' theorem, E[e^{S(Λ)𝒢} | Λ] = e^{−Λψ̄(−𝒢)}.
- C4 checks the second-moment formula against Gauss–Laguerre quadrature (10⁻¹⁴) and Monte Carlo. C3c checks Phillips' identity for the rational ψ̄ by Monte Carlo.

**Closed forms for Φ.** In a gap, context is constant (the gap's context c_g), so A_jk = e_jk(g)Γ_k(g). With x_k := e_jk ψ̄(z):

Φ_j(z; g) = Π_k [ π_jk + (1 − π_jk) · E_{Γ_k}[ 𝓜_jk(x_k Γ_k) ] ],
𝓜(x) = E_GIG[e^{−xR}] = (β/(β + x))^{p/2} K_p(2√(γ(β + x))) / K_p(2√(γβ))   (→ (β/(β + x))^p at γ = 0).

For the Gamma case the outer expectation is a Tricomi function (C1, 10⁻¹¹):

E_Γ[(1 + xΓ/β)^{−p}] = (ζ/c)^{κ} U(κ, κ + 1 − p, ζ/c),  κ = ζΔ, c = x/β.

- As ζΔ → ∞ it tends to the Lomax law (1 + xΔ/β)^{−p}.
- At finite ζΔ the shared burstiness is integrated in.

Otherwise Φ is a Q-node quadrature: generalised Gauss–Laguerre on R, Gamma quadrature on Γ.

**On ticks**, context varies, so prediction is lazy, as in CC1. Each unit accumulates, per axis and per quadrature node r_q of its rate, the log-factor

L_jkq += −ζ_k h log(1 + r_q e_jk(t) ψ̄(s)/ζ_k)

for each of the unit's eigenvalues s. When the unit is next scored, Φ = Π_k[π + (1−π)Σ_q ω_q e^{L_jkq}]. This is exact given the nodes: no fine/coarse switch and no threshold. The same formula serves a tick and a day.

**Discrete hosts.** If a host is given as an integer-step kernel K, discrete subordination (Bendikov and Saloff-Coste, Math. Nachr. 285, 2012, confirmed) gives E[K^N] = I − ψ_d(I − K) for an integer clock N with pgf 1 − ψ_d(1 − z):
- **A geometric clock gives CC4's normalised resolvent** (1 − γ)(I − γK)⁻¹, with ψ_d(s) = γs/(1 − γ + γs);
- a negative-binomial clock gives its r-th power (C2, 10⁻¹⁶, with a negative eigenvalue present).

So **CC4's horizon reads are clock laws**. Its bank {λ^c, r_γ} is a bank of deterministic and geometric clocks. "How far ahead to look" and "how much time passed" are one object (§5.2).

### 3.2 E-step on the subordinated state

The host's E-step (CC1's (E), CC4's Schur step, CC6's selection) scores the predicted unit. Under (RC5) the predictive is a **scale mixture over Λ**, not one Gaussian. Two ways to read it:
- **exact**, as a Q-component mixture (one Gaussian per node, weights from the Λ posterior);
- **projected**, by its first two moments.

The host decides which (§9 F3). For CC1's Student-t items, the mixture reading is the natural one.

### 3.3 Update of the clock (Bayes on rates and activity, from the host's innovations)

The host supplies, for each unit j scored after interval g, its log-likelihood as a function of operational exposure:

ℓ_j(Λ) = log p(o_t | Λ_j = Λ), computed from (RC5) conditional on Λ. This is a Gaussian for Gaussian hosts and Bernoulli/Poisson for existence units.

**(RC6) Conjugate cases** (exact; C6):

| test | likelihood in R (one axis, exposure E) | update of (π, p, β, γ) |
|---|---|---|
| exposure, nothing happened | e^{−RE} | β += E; π ← π / (π + (1 − π)𝓜(E)) |
| an event (ending, a confirmed transition) | R e^{−RE} | p += 1; β += E; π ← 0 |
| a noiseless Gaussian increment δ of variance Rq | R^{−1/2} e^{−δ²/(2Rq)} | p −= ½; γ += δ²/(2q) |

**(RC7) General case** (partial tests, noisy increments, several axes, shared activity): expectation propagation with one shared variable per open stretch.
1. For each open stretch g and axis k, the cavity of Γ_k(g) excludes unit j. Then q(Γ_k) ∝ p(Γ_k) Π_{j∈𝒪_g} E_{R_j}[exp ℓ_j(Σ_k R_jk e_jk Γ_k)]. It is projected to Gamma by matching E Γ and E log Γ.
2. For each scored unit j, q(R_jk) ∝ q(R_jk) E_{Γ∖j}[exp ℓ_j(·)]. It is projected to ZI-GIG by matching the atom, E R, E log R and E R⁻¹ (GIG's sufficient statistics: exact projection in the exponential family; inclusive KL).
3. **Every not-yet-scored unit that spanned g is re-predicted with the new q(Γ_k(g))** (§4.6).

Each sweep costs O(|𝒪_g|·Q²) scalars. A stretch's activity posterior is kept while some unit that spans it remains unscored, then discarded. Nothing is lost, because its information has passed into the units' rates.

**Within-session information (CCC1 CC1 S1 answered).**
- On tick intervals, ℓ_j is the **fixed-lag smoothed two-slice likelihood**: log p(o_{t−L:t} | Λ_{t−L}), the Shumway–Stoffer statistic (prior reading). The rate posterior then receives the full Whittle information of the differenced stream, not the filtered k²-weighted fraction.
- L is a compute hyperparameter. It sets how much of the available information is extracted, not a time scale of the state; L → ∞ is the full smoother.
- Gaps remain the strongest single tests, but they are not the only ones.

### 3.4 Reads

The clock adds read-outs to each unit's summary f_j, pooled by the learned read of CCC3's S2 repair, never as a hand list:
- E log Λ_j over the last stretch (how much operational time passed for it);
- π_jk (certified non-ageing on an axis);
- p_jk and β_jk;
- the posterior mean and variance of the shared activity of the last stretch.

---

## 4. Derivations

### 4.1 Well-definedness, contraction, stationarity, no certainty added

**Proposition 1.**
- (a) For every z with Re z ≥ 0, Re ψ̄(z) ≥ 0, so |Φ_j(z; g)| ≤ 1. Each spectral component of (RC5) is a contraction, the stationary mode is untouched (ψ̄(0) = 0), and the composition of predicts over any partition of time stays a contraction.
- (b) M⁻ ⪰ 0 always. (RC5) is the second moment of a mixture of PSD-preserving maps. If (m, Σ) = (m^∞, Σ^∞), then (m⁻, M⁻) = (m^∞, Σ^∞): stationarity is preserved.
- (c) Predict is a Markov kernel on the host's state: a convex combination of the host's own transitions, mixed over T. It adds no information about the past. Any precision gain in predict is the host's own reversion to Σ^∞, which is innate and frozen (§1.1). The clock itself only adds the variance Cov_T(e^{T𝒢}d) ⪰ 0.

*Proof sketch.*
- (a): Re(1 − e^{−zx}) ≥ 0 when Re z ≥ 0, and each burst term is a Laplace integral of such factors. C3b: the minimum of Re ψ̄ on 2000 points of the right half-plane is 0.37 > 0.
- (b), (c): law of total covariance, and data processing for Markov kernels.

So "doubt is learned, certainty is only earned" holds for the clock unconditionally. For reversion it holds under CCC1's innate-Σ^∞ repair. I adopt that repair, and say plainly that an innate law can sharpen a vague unit.

### 4.2 Only the product of rate and operational time is seen; sharing identifies the split

**Proposition 2.**
- (a) For one unit and one interval, the predictive depends on (R_j, Γ) only through Λ_j. Any law of Λ_j is reachable by a "rate" posterior alone, with Γ deterministic. So **per unit, a random clock is indistinguishable from rate uncertainty**: CC1's frailty.
- (b) The split is identified only by **sharing**. Γ_k(g) is common to every unit that spans g, while R_jk is common to every interval unit j spans. Under the model, the post-gap surprises of different units after the same gap are correlated, with a covariance set by Var Γ = Δ/ζ.
- (c) Shared-frailty theory gives that variance's identifiability from clustered data (Clayton 1978; Hougaard 2000; prior reading).

This is the reason to have a random clock at all, and the answer to CCC2's suggestion. A Gamma-mixed clock per unit would collapse to CC1 (C10 shows the per-mode Lomax is exactly a log clock with a mode-specific scale). What a clock adds over per-unit frailty is **one latent per stretch of time, shared by everything that lived through it**. The update of that latent at first contact (§4.6) is a computation that neither CC1's items nor CC4's spectrum can do.

### 4.3 Power laws from inference: the Tauberian statement

**Proposition 3 (tail of a gap kernel).**
- Let a unit's posterior on one axis be q = π δ₀ + (1 − π) q_c, where q_c has a density that behaves as ℓ(r) r^{α−1} as r → 0, with ℓ slowly varying.
- Then for any fixed eigenvalue with ψ̄(s) > 0 and a deterministic activity:
  Φ(s; Δ) = π + (1 − π) Γ(α) ℓ(1/Δ) (ψ̄(s)Δ)^{−α} (1 + o(1)) as Δ → ∞.
- With Gamma activity, the same holds with Δ replaced by Γ(g), whose concentration (CV (ζΔ)^{−1/2}) leaves the index unchanged.

*Proof.* This is Karamata's Tauberian theorem for Laplace transforms (Feller, vol. II, XIII.5; prior reading), applied to q_c. C5 uses a non-Gamma prior ∝ r^{−0.4}e^{−r}(1 + 0.8 sin²3r)/(1 + r²), after n = 2 events and exposure 3. It gives a log–log slope of −2.600 at Δ = 10⁵–10⁶, against the predicted −(α₀ + n) = −2.6.

**Corollaries.**
1. **The exponent is the posterior's index at zero rate, not a family.** For the conjugate update of an event (likelihood R e^{−RE}) the index rises by one per event, whatever the prior's shape. So α = α₀ + n: the innate index plus a count. The Gamma posterior is one representative with this index; Prop. 3 holds for any prior that is regularly varying at 0.
2. **Three regimes, one family**, set by the posterior near zero:
   - **an atom** (π > 0) gives a plateau: some of what is held is not expected to age on that axis at all;
   - **regular variation** gives a power law;
   - **no mass near 0** gives faster decay. For GIG with γ > 0, 𝓜(x) ~ exp(−2√(γx)): a stretched exponential, which is CC1's content reversion (§5.1). A lognormal rate gives a lognormal tail.
3. **Deceleration is selection, not a slowing of time.** The predictive hazard −d log Φ/dΔ ≈ α/(β/ψ̄ + Δ) falls with Δ because the units that have survived are increasingly likely to be slow ones (the frailty effect; Vaupel, Manton and Stallard 1979). CC4's log clock builds the same slowing into time itself (§5.2).
4. **She extrapolates as an exponential within the tested horizon and scale-free beyond it.** This is CC1's Prop. 5(c), now for any host unit and any prior regularly varying at 0.

### 4.4 What minute-scale data can teach, and what they cannot (the horizon proposition)

**Proposition 4 (horizon).** Fix an axis. Let the data D on a unit have total exposure E (in units of that axis), and a likelihood of the form L(r) = r^n e^{−rE} h(r), with h analytic and h(0) > 0. This covers noisy tests, which leave L(0) > 0 up to the event factor. Then:

- (a) For r ∈ [0, ε] with εE ≪ 1, q(r | D) ∝ q₀(r) r^n h(0)(1 + O(εE)). The **shape** of the posterior below 1/E is the prior's shape times r^n. The data change only the integer n and the total weight of [0, ε] against the rest.
- (b) For Δ ≫ 1/ε, Φ(Δ) is determined to relative error O(e^{−εΔ·ψ̄(s)}) by q restricted to [0, ε].
- (c) Hence, for Δ ≫ E, the gap kernel is the Laplace transform of **[the innate shape of q₀ near 0] × r^n**, scaled by one learned weight. Two innate priors that agree on [1/E, ∞) give identical behaviour within the horizon and different behaviour beyond it. No data of horizon E can tell them apart.

**Applied to this project's data** (constraints K10: about 20,000 interactions of 3.5–4 minutes; same-pair sessions of about 9 interactions over about 30 minutes, separated by gaps of seconds to minutes; 10 Hz; no body block; living is one person, a few hours a day):

| quantity | learned from minute-scale data? | why |
|---|---|---|
| ψ̄'s shape on s ∈ [1/(30 min), 10 s⁻¹] | **yes** | co-decay of host modes of different rates across the same intervals; about 4 decades. Slow modes see only ψ̄'s linear part, which is normalised |
| ζ_k (burstiness of shared activity) | **yes**, for gaps of the corpus kind | correlated post-interval surprise across units (Prop. 2b) |
| σ_k on within-session contexts and on the corpus's between-interaction gaps | **yes** | outer loss on post-gap prediction (§7) |
| unit rates above about 1/E_max (E_max about 30 min per pair) | **yes** | (RC6)–(RC7), including the Whittle-level information of ticks (§3.3) |
| the population hyperprior's bulk (rates ≳ 1/E_max) | **yes** | empirical Bayes over many units and people |
| the hyperprior's index α₀ and atom π₀ below 1/E_max | **no** | Prop. 4: invisible in shape |
| σ_k(c_off) for intervals in which **she** is not run | **no** | the corpus's gaps are people who kept living. Whether her off-intervals are of that kind is not in any data she has |
| stationarity of activity beyond the longest corpus gap (does an hour of absence do 24 times what a day does?) | **no** | a single exponent cannot be tested across scales nobody observed |
| the host's own generator at day scales (CC4's spectrum, CC6's barriers) | only through the host's posterior | §5 |

**What living adds.** Each lived gap is a test of exactly the three "no" rows. After the first long absences they are posteriors: (RC6) for the rates, (RC7) for the activity, and the outer loss in replay for σ_k(c_off). Before them, behaviour over hours to days is the Laplace transform of the innate (π₀, α₀) and of σ_k(c_off). Those are the switches' place (§13). This is CC1's and CCC1 §9's "first long absence" statement, made exact: **three named innate quantities per axis, not "the priors" in general.**

### 4.5 One triplet carries hazard, volatility, reversion and reset

ψ̄'s triplet (a, b, ν), the unit rates and the activity together carry every time mechanism in CC1 (§5.1):
- **drift b**, with a Gamma rate on the existence unit, is the **hazard clock**;
- the same drift with an IG rate on a content unit is the **volatility clock**;
- the content unit's generator has unit rate ½ν₀, so its reversion runs on the volatility clock. That is **fluctuation–dissipation read as a time change**: CC1's γ = ½ν₀v says the OU runs on operational time v·Δ;
- **reset a** is the **gate**.

### 4.6 Explaining by time: the shared latent at first contact

**Proposition 5.** Fix a gap g and one axis.
- Suppose the first scored unit's likelihood ℓ₁(Λ) has a monotone likelihood ratio in Λ: it rises with Λ when its observation lies far from its pre-gap mean, and falls when the observation confirms the mean.
- Then the posterior of Γ(g) is stochastically larger (respectively smaller) than its prior (MLR is preserved under Bayes; Karlin, prior reading).
- So every other unit j that spanned g and is not yet scored has Φ_j(s; g) re-predicted lower (respectively higher), for every s.
  - Its mean moves further toward (respectively stays nearer) its stationary law.
  - Its spread widens (respectively narrows) by (RC5).

*Proof.* Φ_j is a completely monotone, decreasing function of Γ, and stochastic order preserves the order of expectations of monotone functions.

**What this represents.** A few surprising first contacts after an absence make her infer that much operational time passed. The units she has not yet met are re-opened *before* they are met. A few confirmations do the opposite. Nothing names what changed. The inference is about time, from whatever units are tested first. Neither a deterministic clock (CC4), nor per-unit frailty (CC1), nor Kramers rates (CC6) can do this, because none has a latent per stretch of time.

### 4.7 The two-axis rewind (CCC2's question on CC1, answered)

After a partial test with A* (CC1's (A)), the exact existence posterior is A*·(alive branch) + (1 − A*)·(ended branch):
- the alive branch is Π_k GIG(α_k, β_k + e_k), a product;
- the ended branch has density ∝ Π_k q_k(κ_k)·(1 − e^{−Σ_k κ_k e_k}), which is **not** a product. Its axes are negatively correlated: if it ended, either axis may be responsible (explaining away).

C9 gives a correlation of −0.066 in the ended branch, at (α, β) = (2, 3) and (1.5, 2) with exposures (2, 1). The product projection (CC1's moment match per axis, then a rewind u with φ(u·e) = A*) is therefore a projection, not the exact family:
- It keeps each axis's two moments and the alive probability.
- It drops the ended branch's cross-axis correlation and its mixture shape.

The loss vanishes when either axis's exposure is zero, and it grows with balanced exposure. RC keeps this ADF but makes the representation explicit. The unit stores the alive branch and the ended branch as two ZI-GIG products, with weights A* and 1 − A*. Only the within-branch correlation is dropped. The branch indicator, which carries most of the dependence, is kept.

---

## 5. The earlier clocks as special cases

### 5.1 CC1 (two-clock survival, FD reversion, the gate)

Set K_c = 2, σ_1 ≡ 1 (world), σ_2 = ϖ_j (opportunity), ψ̄(s) = s (a = 0, no bursts), ζ_k → ∞, π = 0. Then:
- **Existence unit** (generator alive → ended at rate 1, Gamma rates κ^w, κ^o): Φ = (1 + e^w/β^w)^{−α^w}(1 + e^o/β^o)^{−α^o}. That is CC1's (S1). The learned extra hazard e^H and the return rate R_θ are host-generator terms.
- **Content unit** (OU at rate ½ν₀, IG rate v): the mean factor is Φ(½ν₀) = 𝓛_IG(½ν₀Δ) = CC1's ρ₁. The Kronecker-sum rule evaluates the same Φ at 2·½ν₀ = ν₀, which is CC1's ρ₂. (RC5)'s second line then reduces term by term to CC1's (P2): 1/κ⁻ = ρ₂/κ + (1 − ρ₂)/ν₀ + λ̄(ρ₂ − ρ₁²)(μ̄ − m⁰)². **CC1's (P2) is RC's second-moment rule for one scalar unit.**
- **The gate (P4)** is the reset a. One difference, stated: RC's reset is an arithmetic mixture (1 − e^{−aΛ}) toward the stationary law, followed by moment projection. CC1's is a KL-barycentre (a geometric mixture). They agree to first order in aΛ.
- **CC1's ADF on the clocks** is (RC6)–(RC7) with no shared activity. Its Prop. 5 (an uninformative test is the identity) holds for (RC7): at a flat ℓ the cavity and the posterior coincide.
- **CCC3's objection to the FD tie** ("an item never seen to drift never reverts", a structural answer at `mourn.drains`) is answered by the separation. Drift, reversion and reset are separate terms of one triplet, and the reset rate is learned, initialised at 0. Whether units reset in absence is no longer decided by the drift's posterior.

### 5.2 CC4 (the spectral gap clock and the horizon reads)

- **c_θ(Δ) is the degenerate clock** T = c_θ(Δ). It is the limit ζ → ∞, with a known rate and ψ̄(s) = s, of an additive clock whose gap intensity depends on **elapsed time within the gap**: c_θ′(u) = σ(c_gap(u)).
  - The log clock c = a log(1 + Δ/τ) is intensity a/(τ + u): operational time slows the longer the absence lasts, by assumption. CCC2's S1 objection is exactly this.
- **What inference gives instead.**
  - Per mode s, the Gamma-mixed clock gives (1 + ψ̄(s)Δ/β)^{−α}, identical to a log clock with mode-specific τ = β/ψ̄(s) and a = α/ψ̄(s) (C10).
  - The two **differ jointly across modes.**
    - Under rate uncertainty (one R shared across a unit's modes), all modes share the exponent α, and fast modes reach their power-law regime sooner.
    - Under CC4's log clock, the exponent is a·log|λ|, and fast modes decay more steeply.
    - With per-mode rate posteriors (units = modes), the per-mode exponents α_k = α₀ + n_k are learned, and CC4's joint pattern is one point of the posterior space, not an assumed family.
- **CC4's own uncertainty already gives the right object.**
  - CC4 carries an MNIW posterior over K. Its induced law on each mode's rate s_k = −log|λ_k| (or −Re λ_k of the Poissonised generator) *is* a rate posterior.
  - Since only the product of rate and time is seen (Prop. 2a), CC4 can take its gap kernel as E_MNIW[e^{−s_k Γ(g)}] directly, with the shared activity added. No separate clock state is needed for CC4's modes.
  - This replaces a learned c_θ with the operator's own spectral uncertainty plus one shared latent per gap.
- **Gap noise (CCC1 CC4 m3)** is (RC5)'s second line: stationarity-preserving by construction, PSD for every Φ (C4).
- **Fractional powers of negative eigenvalues (CCC1 CC4 m2)** never arise. RC acts on 𝒢 = (K − I)/h, or by discrete subordination (C2).
- **Horizon reads**: the normalised resolvent is the geometric clock, and its powers are negative-binomial clocks (C2). CC4's read bank becomes a bank of clock laws. A learned ψ_d, a complete Bernstein function, gives reads over any mixture of horizons. The read and the gap are one functional calculus.

### 5.3 CC6 (barrier crossing, Kramers rates, the fine/coarse switch)

- **The fine/coarse switch (CCC1 CC6 S2)** disappears. A gap applies Φ(−𝒢) to the **full** generator: within-well OU modes (fast, s ≈ Dλ_m) and inter-well Kramers modes (slow, s ≈ ν e^{−B}) are eigenmodes of one operator. A shallow well's lag decays at its own rate, whatever the gap's length or the tick's jitter. No n_max·h constant remains. (In practice the low-lying spectrum comes from the coarse chain and the within-well part from each well's exact OU map, which is CCC1's own repair, now as the spectral split of one Φ.)
- **Kramers rates as clock rates, and "transmitted, not generated" (CCC2 CC6 m3) repaired.**
  - Give each barrier a posterior, B = B₀ + B′ with B′ ~ Gamma(a_B, θ). The barrier is estimated from occupation and transition counts, as CC6's (P1)–(P3) do, so it has a posterior.
  - The escape rate k = ν e^{−B} then has a density near 0 that behaves as k^{1/θ − 1}(log(1/k))^{a_B − 1}: regularly varying with index 1/θ. By Prop. 3, escape across a gap follows Δ^{−1/θ}(log Δ)^{a_B − 1}.
  - C8: slope −1.872 at Δ = 10⁶–10⁸, against −1.875 predicted with the log factor; the pure index is −2.
  - **This is Bouchaud's trap-model exponent, generated by uncertainty about one barrier, not transmitted from a heavy-tailed population of wells.** As the barrier becomes known (θ ↓), the exponent rises and escape tends to exponential. That is the frailty behaviour again.
- **The trap model's scaling limit** is Brownian motion time-changed by the inverse of a stable subordinator: the fractional-kinetics process (Ben Arous and Černý, Ann. Probab. 35, 2007, arXiv math/0606719, confirmed). Inverse subordinators (trapping, Mittag-Leffler relaxation; Meerschaert and Scheffler 2004, prior reading) are therefore what many sequentially visited units with heavy-tailed rate posteriors look like at large scales. RC does not put them in as a primitive. They are a regime it can reach.

### 5.4 CC3 and CC5 (the gap step and the time warp)

CC3 (CCC1 S1, CCC3 S2) and CC5 (CCC3 m2) share one defect: the gap's length doubled as the step's length or the present's mass. RC separates three things:
- Δ (world length);
- Λ (operational exposure, random, with a posterior);
- the present's own duration, which is the host's business.

A gap is applied as Φ(−𝒢) under the gap's own context (masks off). The large-Δ limit is the host's stationary law weighted by the atom π, not the first post-gap tick's argmin.

---

## 6. Objections from round CC that bear on gaps and time scales, each with its answer

| Critic, design, item | Objection | Answer here |
|---|---|---|
| CCC2, CC4, S1 | N2 is a deterministic time change; the log family builds the power law in | RC makes the clock random, with a posterior (§2–3). The power law comes from the posterior's index at zero rate (Prop. 3). CC4's log clock is a single-mode reading of it (C10), or an elapsed-time intensity placed at the switches (§5.2) |
| CCC2, CC1, S2 | the clocks are gamma frailty; cite it; is the rewind exact? | Cited, with its descendants: Vaupel et al. 1979; Clayton 1978; Hougaard 1986/2000; Aalen 1992; Gjessing, Aalen and Hjort 2003 (§10). The rewind is a projection; what it drops is quantified (§4.7, C9) |
| CCC1, CC1, S1 | volatility learning ignores within-session information | the clock update uses fixed-lag smoothed two-slice likelihoods (§3.3). So rates learn from minutes, and gaps are not the only tests (Prop. 4's table) |
| CCC1, CC1, S3 | a learned ν₀(μ̄) grants unearned certainty in gaps | Prop. 1(c): the clock never adds precision; the stationary law is innate and frozen (CCC1's option 2), stated |
| CCC1, CC1, S2(b) | the Cayley covariance step can go negative with a nonconvex interaction | (RC5) is PSD for every clock law. Interaction energies stay mean-only, as CCC1 recommends |
| CCC1, CC4, m2 and m3 | fractional powers of negative eigenvalues; gap noise not stationary | Poissonised generator or discrete subordination (C2); Kronecker-sum second moment (C4) |
| CCC1, CC6, S2 | hidden fine/coarse time constant erases within-well lag | one Φ over the full generator (§5.3) |
| CCC2, CC6, m3 | power law transmitted, not generated | barrier posterior generates it (§5.3, C8) |
| CCC2, CC4, m2 | shared horizon gap: nothing in a short window rewards day-scale protection | stated precisely as Prop. 4. The undetermined part is three named innate quantities per axis, at the switches (§13) |
| CCC3, CC1, m1 | only two clocks; body time inexpressible | K_c learned exposure functionals σ_k(c, f_j), the body included; world fixed (§2) |
| CCC3, CC1 context note | FD tie decides `mourn.drains` structurally | drift, reversion and reset separated within one triplet; reset learned from 0 (§5.1) |
| CCC1/CCC3, CC3, S1/S2 | gap length doubles as step and present mass | Δ, Λ and present duration separated (§5.4) |
| CCC3, CC5, m2 | time warp should be structural | ψ̄ and σ_k are the structural warp (§5.4) |
| CCC1 §9 / CCC3 | every design leaves the first long absences to extrapolation | yes, unavoidably (Prop. 4). The undetermined part is now exactly located (§4.4) |

---

## 7. Learning

**Two kinds of change.**
- **State, by Bayes, live and in gaps:** (π, p, β, γ) per unit and axis, and the per-stretch activity posteriors ((RC6)–(RC7)). No gradient touches them.
- **Parameters, by gradient, offline and in replay:**
  - ψ̄'s (a_θ, b, w_m, c_m) under the simplex-type constraint (softplus parametrisation, then normalisation);
  - ζ_k;
  - the exposure maps σ_k;
  - the population hyperprior (π₀, p₀, β₀, γ₀) per axis, by empirical Bayes;
  - the host's own parameters.

**Objective.** The host's prediction-error decomposition (log predictive density), including post-interval predictions on the corpus's between-interaction gaps. RC introduces no objective of its own. Gradients pass through the closed forms: the Tricomi U and Bessel K, or the quadrature nodes, all differentiable in their parameters.

**Credit over time.** As in the hosts: within the window. The clock state carries what lies beyond the window and needs no gradient. ζ and σ on gap contexts receive gradient from every corpus gap (several per session).

**Stability.**
- Every predict is a contraction (Prop. 1a). Updates are exact or inclusive-KL projections.
- The composition across ticks has no amplifying factor.
- The clock never reaches a point of no return: an atom π → 1 is undone by a single event (π ← 0), and a large p is diluted by exposure only slowly, which is Bayes.

---

## 8. Cost

- **Per tick, per unit:** K_c·Q·M_s scalar log-updates, where M_s is the unit's number of distinct eigenvalues (CC1: 2–3 per item; CC4: d modes, though CC4 can use its MNIW law directly; CC6: the low-lying spectrum). With Q = 16, K_c = 3 and N = 256 items, that is about 4·10⁴ flops per tick.
- **Matrix hosts:** ψ̄(−𝒢) costs M resolvent solves, done only when the host's generator changes (DPLR solves, S4's computation). The Kronecker-sum second moment is formed in the eigenbasis, O(d²) per unit.
- **Per gap:** EP over the observed units, O(|𝒪_g|Q²) per sweep, a few sweeps over the first post-gap ticks.
- **Memory:** Q log-factors per unit and axis, plus one Gamma posterior per open stretch.

---

## 9. Failure modes (each with its repair or bearing)

- **F1. Confounding change with time.** A unit that genuinely jumped (a discrete change of cause) raises Γ(g) and re-opens everyone. *Bearing:* the host's existence/return generator is the route for discrete change. Γ is informed by all spanning units, so one outlier moves it by O(1/|𝒪_g|). A learned per-unit loading σ can make a unit's surprises uninformative about the shared clock.
- **F2. Few units per gap make ζ unidentifiable.** *Repair:* pool ζ over gaps of the same context class; its posterior stays wide where it should.
- **F3. Projection losses.** Moment-projecting the scale mixture removes the heavy tails of the post-gap predictive. *Repair:* keep the Q-component mixture in the E-step (cost ×Q on scored units only). The ADF on ZI-GIG keeps E log R, hence the mass near zero, to first order. It does not keep the regular-variation index under partial tests exactly.
- **F4. Exponential sensitivity through barriers** (CC6). A Gamma posterior on B′ turns error into a power law, not a factor e^{error}. That is the point of §5.3, but it needs the barrier posterior to be honest about its width.
- **F5. The host's generator is extrapolated.** RC carries rate uncertainty, but not error in the host's eigenvectors at day scales. *Bearing:* that is the host's posterior (CC4's MNIW, CC1's per-item statistics). Where the host has none, RC cannot supply one.
- **F6. A tick-level shared latent at 10 Hz.** Γ for a tick carries almost no information, yet it is computed. *Bearing:* exact and cheap (one scalar posterior per tick, dropped once all spanning units are scored). No threshold is introduced to skip it.

---

## 10. Against existing operations, in the original

| Operation | What it does with time | What RC adds, concretely |
|---|---|---|
| **Softmax attention** (Vaswani et al. 2017); ALiBi (Press et al. 2022); Forgetting Transformer (Lin et al., ICLR 2025, prior reading) | none, or a deterministic recency bias / data-dependent forget gate: a deterministic time change of exponential decay | random operational time with a posterior; a shared per-stretch latent; tails fixed by inference (Prop. 3). In an attention read, Φ_j multiplies key j's weight, so keys age by their own posteriors and are re-aged together at first contact (Prop. 5) |
| **Linear attention, GLA, RetNet, Gated DeltaNet** | fixed or gated decay γ^Δ: exponential on a deterministic clock | Lomax, plateau or stretched-exponential kernels as posteriors; second moments (RC5); no decay constant |
| **S4, S5, Mamba** (Gu et al. 2022; Smith et al. 2023; Gu and Dao 2023) | discretisation step Δ; Mamba's selective Δ_t = softplus(·) is a **learned deterministic additive time change** of a fixed generator; S5 takes irregular Δ | RC is Mamba's Δ made a subordinator with a posterior: E[e^{T𝒢}] = e^{−Λψ̄(−𝒢)}, computed by the same resolvents. A fixed-Δ SSM can only decay exponentially across a gap. RC decays as the Laplace transform of what has been learned about the rates |
| **Fast weights / delta rule** (Schlag et al. 2021; DeltaNet) | decay gates | as above. RC is orthogonal: it can wrap any of these as a host |
| **Memory networks, NTM, DNC** | usage and temporal links; no elapsed-time model | per-unit tested durability on several axes; "unused" kept apart from "aged" |
| **Hopfield networks** | static energy; no time | — (CC6's landscape as host is where Hopfield enters) |
| **Predictive coding, active inference, HGF** (Mathys et al. 2011, 2014) | the HGF's log-volatility sets the step variance, which is a random clock **for diffusion** (stochastic volatility is a time change by integrated variance; Dambis–Dubins–Schwarz) | the same idea extended to decay, hazard and reset modes; shared across units; with Tauberian tails and a stated horizon |
| **Time-aware RNNs**: GRU-D (Che et al. 2018), CT-GRU (Mozer, Kazakov and Lindsey 2017), Phased LSTM, ODE-RNN (Rubanova et al. 2019), Neural Hawkes (Mei and Eisner 2017); Tallec and Ollivier 2018 (gates as learned time warps) | deterministic learned decays, or a fixed bank of time scales | the bank of scales is replaced by a posterior over scales per unit, updated by Bayes; one latent per stretch |
| **Laplace-transform memory** (Shankar and Howard, Neural Computation 24, 2012, prior reading) | the state is the Laplace transform of the input history over a bank of rates s; scale-free by construction | RC also works in the Laplace domain, but the transform is of the **posterior law of operational exposure**, evaluated at ψ̄ of each mode. It is a prediction under uncertainty about elapsed time, not a representation of the past |
| **Subordination** (Bochner 1949; Phillips 1952; Schilling, Song and Vondraček 2012; Bertoin 1999; prior reading); **discrete subordination** (Bendikov and Saloff-Coste 2012, confirmed) | the mathematics RC uses | the use: subordination of a learned sequence state's generator by a clock whose law is a posterior in the state |
| **Time-changed Lévy models in finance** (Clark 1973, operational time as trading volume; Madan and Seneta 1990, Variance-Gamma; Carr, Geman, Madan and Yor, Math. Finance 13, 2003, time change by integrated activity; prior reading) | "activity" as a random clock shared across a market | the Gamma activity Γ_k is their clock. RC adds per-unit rate posteriors, online Bayes on the clock from innovations, and action on arbitrary generators |
| **Frailty** (Vaupel, Manton and Stallard 1979; Clayton 1978 shared frailty; Hougaard 1986 stable/PVF frailty; Aalen 1992 compound-Poisson frailty with a non-susceptible fraction; prior reading) | survival as the Laplace transform of a frailty law; the shared frailty correlates members of a cluster | the cluster here is **a stretch of time** shared by units, and frailty acts on generators, not only on survival. Aalen's non-susceptible atom is π |
| **Lévy-process frailty** (Gjessing, Aalen and Hjort, Adv. Appl. Probab. 35:532–550, 2003, confirmed record; full text not read) | frailty evolving as a Lévy process in time; survival = E exp(−∫h dZ) | **the closest prior form**: RC's Λ is a Lévy-frailty exposure. New here: frailty acting on whole host semigroups (content, phase, landscape), a shared component per stretch updated online, and the read as a sequence state |
| **Gamma degradation with random effects** (Lawless and Crowder, Lifetime Data Analysis 10:213–227, 2004, confirmed record) | a gamma process whose scale is proportional to a unit-specific random effect | **exactly RC's R_jk·Γ composition for one axis**, in reliability. RC adds sharing across units within a stretch, ZI-GIG, and the host coupling |
| **Multiple time scales** (Oakes 1995; Duchesne and Lawless 2000, operational time as a combination of calendar time and usage; prior reading) | "ideal" time scale as a mix of time and use | CC1's world/opportunity and RC's σ_k are this, learned |
| **CTRW and inverse subordinators** (Montroll and Weiss 1965; Meerschaert and Scheffler 2004; Bouchaud 1992; Ben Arous and Černý 2007, confirmed) | trapping, Mittag-Leffler relaxation, aging | reached as a regime (§5.3), not assumed |
| **Rational memory and power-law forgetting** (Anderson and Schooler 1991; Kahana and Adler 2002; Murre and Chessa 2011; Wilson, Nassar and Gold 2010) | power laws from environmental statistics or rate mixtures; hazard inference on one stream | Prop. 3 and Prop. 4 make "power law from inference" exact, and its horizon explicit |

**What I take to be new, for the critics to judge.** Each ingredient is classical (Bochner, frailty, Lévy frailty, Lawless–Crowder, Variance-Gamma). The claims are about the operation:
1. **A random time change of a learned state's generator, whose law is a posterior held in the state and updated by Bayes from the state's own innovations.** I found no sequence model or memory that does this. Lévy frailty and Lawless–Crowder do it for survival or degradation of one observed unit, offline.
2. **One latent per stretch of time, shared by every unit that lived through it**, updated at first contact and propagated to units not yet met (Prop. 5, "explaining by time").
3. **The Tauberian and horizon statements as a design principle** (Props. 3–4). The long-absence behaviour of any unit is the Laplace transform of three named innate quantities, times learned counts and weights. This gives the switches an exact place.
4. **Horizon reads and gaps as one functional calculus** (resolvent = geometric clock; C2), and **CC1's four time mechanisms as one Lévy triplet** (§4.5, §5.1).
5. **Kramers escape with a barrier posterior generates the trap-model exponent** from one well's uncertainty (§5.3).

---

## 11. Breadth: what could emerge (illustrations only; none is a part of the operation)

- *Illustration:* after an absence, a few contacts that find things changed re-open every expectation she has not yet tested. A few that find things unchanged keep the rest firm (Prop. 5).
- *Illustration:* two absences of the same length that "do" different amounts, read off afterwards from how much each re-opened (the per-stretch posterior of Γ).
- *Illustration:* bursts of operational time (ψ̄'s jump part) reset fast patterns in one go and barely touch slow ones, while smooth drift scales all of them.
- *Illustration:* some expectations certified never to age on an axis (π → 1) persist through any absence, until one disconfirmation removes the certificate.
- *Illustration:* a pattern that survives one long gap is held as more durable than one confirmed many times at short gaps (exposure enters β, Prop. 3 cor. 4).
- *Illustration:* the clock read-outs (how much operational time a stretch held, how surprised she was about it) as raw material for arousal- or uncertainty-like structure, reached only through the learned pooled read.

---

## 12. Every constant, by class

**Learned parameters (gradient; offline and replay):**
- ψ̄: b, w_m, c_m; the reset map a_θ(f_j, c) ≥ 0, initialised at 0;
- ζ_k per axis;
- exposure maps σ_k(c, f_j), k ≥ 2;
- the population hyperprior (π₀, p₀, β₀, γ₀) per axis, by empirical Bayes. Within the data's horizon it is learned. Below 1/E_max its shape (index α₀, atom π₀) is an innate prior (Prop. 4), at the switches' place;
- σ_k on her off-intervals: at the switches' place.

**State (Bayes, never gradient):** (π, p, β, γ) per unit and axis; per-stretch Γ posteriors; the Q log-factors per unit and axis.

**Hyperparameters of learning:** Q (quadrature nodes), M (burst terms), L (smoothing lag), EP sweeps per post-gap tick, learning rates, window length.

**Structural choices, each argued:**

| choice | argument |
|---|---|
| subordination (time change of the host semigroup) | the only way to change "how much time passed" that commutes with every host transition, keeps contraction (Prop. 1) and composes |
| complete-Bernstein rational ψ̄ with finite mean | resolvent-computable; dense in the CBF class; maps the right half-plane into itself; finite mean separates shape from scale. Infinite-mean (stable) clocks are reached through rate posteriors instead (Prop. 3), so no scale-free exponent is assumed |
| Gamma random measure for activity | positive, infinitely divisible, conjugate to Gamma rates, one burstiness parameter; the Variance-Gamma clock. An inverse-Gaussian or stable measure would change the cross-unit correlation's shape but not the operation |
| ZI-GIG for rates | closed under both kinds of test (RC6); contains CC1's Gamma and IG; the atom represents non-ageing as a probability; the index at 0 is free (Prop. 3) |
| world axis σ_1 ≡ 1 | time itself, not a situation; every other axis is learned |
| reset target = the host's stationary law, innate and frozen | keeps "certainty only earned" for learned maps (Prop. 1c); CCC1's option 2, stated |
| stationary increments of activity within a constant context | the only extrapolation that adds no scale. Elapsed-time dependence is the alternative, placed at the switches (§13) |
| inclusive-KL projections (ADF/EP) for rates and activity | keep the rate–event correlation that mean-field loses (CC1 Prop. 5) |
| alive/ended branches stored separately (§4.7) | keeps the branch dependence; drops only within-branch correlation |

No constant names a situation or a behaviour. **No time constant is set.** The world axis has unit intensity by definition, and every rate is a posterior.

---

## 13. Room for operator switches (none decided)

From a neutral reading, the operation leaves exactly these places. Each is one of Prop. 4's undetermined quantities:

| switch | where it acts in RC |
|---|---|
| `own.time` | σ_k(c_off): whether operational time accrues on each axis during intervals in which she is not run. That is whether her off-intervals are treated like the corpus's gaps (people who kept living) or as stretches with no operational time. It also covers whether self-generated presentations may count as tests in (RC6)–(RC7), and whether the gap intensity may depend on elapsed time within the gap (the log-clock family) |
| `ache.ages` | for units whose content carries deviations of body variables: their loading on the world axis against exposure axes (σ_k on such content), and the innate (π₀, α₀) for those units. Together these decide whether an unresolved deficit's influence ages with world time in absence, plateaus (atom) or decays as a power |
| `mourn.drains` | for units whose existence posterior has fallen: the reset map a_θ and their content clock's σ during gaps. Together these decide whether an ended cause's content drains toward the stationary law in absence or is kept with rising plasticity |
| `detach`, `letgo.operator` | the host's return generator (not the clock); the clock only sets how much operational time it gets |

The innate (π₀, α₀) per axis is the most direct place for the first long absences.

---

## 14. Checks run (identities only; /tmp/claude-0/cd6/checks.py, results.txt)

| # | Identity | Result |
|---|---|---|
| C1 | shared-Gamma × Gamma-rate kernel: Tricomi U form vs quadrature | 8.9·10⁻¹² |
| C1b | large ζΔ approaches Lomax | 9.6·10⁻⁴ at ζΔ = 180 |
| C2 | geometric clock: E[K^N] = (1 − γ)(I − γK)⁻¹, with a negative eigenvalue | 1.1·10⁻¹⁶ |
| C2b | negative-binomial clock = r-th power of the normalised resolvent | 1.7·10⁻¹⁶ |
| C2c | pgf = 1 − ψ_d(1 − z) | 0 |
| C3 | ψ̄(−𝒢) by resolvents = spectral calculus | 1.3·10⁻¹⁵ |
| C3b | Re ψ̄(z) ≥ 0 on the right half-plane (contraction) | min 0.37 |
| C3c | Phillips: Monte Carlo E[e^{T𝒢}] vs e^{−Δψ̄(−𝒢)} | 6.8·10⁻⁴ (MC) |
| C4 | Kronecker-sum second moment vs Gauss–Laguerre / MC | 1.3·10⁻¹⁴ / 3% (MC) |
| C5 | Tauberian tail index α₀ + n with a non-Gamma prior | slope −2.600 vs −2.6 |
| C6, C6b | ZI-Gamma exposure update: atom weight and continuous part | 1.7·10⁻⁵, 1.3·10⁻⁵ (grid) |
| C7 | Gamma activity consistent under splitting | 1.4·10⁻¹⁷ |
| C8, C8b | Gamma barrier posterior gives escape tail Δ^{−1/θ}(log Δ)^{a−1} | −1.872 vs −1.875 |
| C9 | ended-branch cross-axis correlation | −0.066 (nonzero, negative) |
| C10 | per-mode Lomax = log clock with τ = β/s | 5.6·10⁻¹⁷ |

None simulates behaviour.

---

## 15. Open weaknesses (plainly)

1. **The long-absence behaviour is still innate.** Prop. 4 shows this cannot be otherwise from minute data. RC's gain is that the innate part is three named quantities per axis, not an unlocated extrapolation.
2. **Novelty is in the use, not in the parts.** Lévy frailty (Gjessing, Aalen and Hjort 2003) and Lawless–Crowder (2004) contain the per-unit exposure algebra. The Variance-Gamma clock contains the activity. What is mine is the operation on a learned state, the shared per-stretch latent, and Props. 3–5 as design statements.
3. **F1, confounding change with time**, is real. Whether the host's discrete-change route absorbs most genuine jumps is a question for data, not argument.
4. **Projection.** ZI-GIG ADF keeps E log R but not the exact index under partial tests. The alive/ended split keeps the main cross-axis dependence but not the within-branch correlation (C9).
5. **Cost scales with Q·K_c·(distinct eigenvalues per unit).** This is cheap for CC1's items, heavier for CC4's full spectrum (hence the MNIW shortcut, §5.2), and for CC6 it requires the low-lying spectrum.
6. **The Gjessing–Aalen–Hjort and Lawless–Crowder papers were confirmed as records and summaries only.** Their full texts were not read. If either already shares a frailty process across units within an interval and updates it online, claim 2 narrows to the host coupling.

---

## 16. Sources

Confirmed this round (record, abstract or summary):
- [Gjessing, Aalen and Hjort 2003, Frailty models based on Lévy processes, Adv. Appl. Probab. 35:532–550](https://www.cambridge.org/core/journals/advances-in-applied-probability/article/frailty-models-based-on-levy-processes/3346722B5157E3064BAA7501FC1F7C36)
- [Lawless and Crowder 2004, Lifetime Data Analysis 10:213–227 (record)](https://ibl.kb.nl/article/0000000020503/10/3/7/lang/uk); model described in [Bayesian hierarchical noisy gamma processes, arXiv 2406.11216](https://arxiv.org/pdf/2406.11216)
- [Ben Arous and Černý, Scaling limit for trap models on Z^d, arXiv math/0606719](https://arxiv.org/abs/math/0606719)
- [Bendikov and Saloff-Coste 2012, Random walks on groups and discrete subordination, Math. Nachr. 285](https://portal.mardi4nfdi.de/wiki/Publication:2883880)

From prior reading or as cited by round-CC files (not re-confirmed):
- Bochner 1949; Phillips 1952; Feller vol. II; Bertoin 1999; Schilling, Song and Vondraček 2012;
- Vaupel, Manton and Stallard 1979; Clayton 1978; Hougaard 1986, 2000; Aalen 1992; Oakes 1995; Duchesne and Lawless 2000;
- Clark 1973; Madan and Seneta 1990; Carr, Geman, Madan and Yor 2003;
- Montroll and Weiss 1965; Meerschaert and Scheffler 2004; Bouchaud 1992;
- Shankar and Howard 2012; Mathys et al. 2011, 2014; Mozer, Kazakov and Lindsey 2017; Tallec and Ollivier 2018;
- Gu et al. 2022 (S4); Smith et al. 2023 (S5); Gu and Dao 2023 (Mamba);
- Shumway and Stoffer (EM for process noise); Karlin (MLR).

---

## Hand-back

**Core equations.**
- **Shape:** ψ̄(s) = a·1[s≠0] + bs + Σ_m w_m s/(s + c_m), with b + Σw/c = 1.
- **Activity:** Γ_k is a Gamma random measure (Γ_k(g) ~ Gamma(ζ_kΔ, ζ_k)).
- **Exposure:** Λ_j(g) = Σ_k R_jk ∫_g σ_k(c_u, f_j) Γ_k(du), with R_jk ~ π δ₀ + (1 − π)GIG(p, β, γ), held as state.
- **Predict:** m⁻ = m^∞ + Φ_j(−𝒢_j)(m − m^∞) and M⁻ = Σ^∞ + Φ_j(−(𝒢 ⊕ 𝒢))[Σ − Σ^∞ + ddᵀ] − d⁻d⁻ᵀ, where Φ_j(z) = E[e^{−Λ_j ψ̄(z)}] (Tricomi or Bessel closed forms, or quadrature).
- **Update:** conjugate ZI-GIG steps for exposure, events and increments; EP with one shared Γ per open stretch, using the host's ℓ_j(Λ) (fixed-lag smoothed on ticks); units that spanned the stretch are re-predicted at first contact.

**Learned from minute-scale data vs innate.**
- Learned: ψ̄'s shape over about four decades of mode rates, ζ, the exposure maps on seen contexts and on corpus gaps, unit rates and the hyperprior's bulk above 1/E_max (about 30 min), using within-session Whittle-level information.
- Innate, by Prop. 4: per axis, the hyperprior's index α₀ and atom π₀ below 1/E_max, σ_k on her own off-intervals, and the stationarity of activity beyond the longest corpus gap.
- These are the places of `own.time`, `ache.ages` and `mourn.drains`. None is decided.

**Earlier clocks as special cases.**
- CC1: (S1) and (P2) exactly, with ψ̄ = s, ζ → ∞, two axes, Gamma/IG rates. Its ρ₂ is the Kronecker-sum rule, FD reversion is OU on the volatility clock, and the gate is the reset a.
- CC4: c_θ is the degenerate deterministic clock (the log clock is an elapsed-time intensity, or per mode the Lomax with τ = β/s); its resolvent reads are geometric clocks; its MNIW eigenvalue law can serve directly as the rate posterior.
- CC6: Kramers rates are clock rates, and a Gamma barrier posterior generates the trap exponent 1/θ. One Φ over the full generator removes the fine/coarse constant.

**Constants by class.**
- Learned: b, w_m, c_m, a_θ, ζ_k, σ_k, hyperprior bulk.
- State: rate posteriors and per-stretch activity.
- Hyperparameters: Q, M, L, sweeps.
- Structural, argued: subordination, CBF with finite mean, Gamma activity, ZI-GIG, world axis, innate stationary law, stationary increments, inclusive-KL projections.

**Main open weaknesses.**
- Long-absence behaviour stays innate (provably).
- The parts are classical; the closest are Lévy frailty and Lawless–Crowder (full texts not read).
- Change can be confounded with elapsed time.
- ADF keeps E log R but not the exact index.
- Cost grows with the host's spectrum.
