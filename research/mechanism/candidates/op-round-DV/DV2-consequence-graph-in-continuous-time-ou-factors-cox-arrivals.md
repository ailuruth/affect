# DV2: The consequence graph in continuous time. Latent features as Ornstein–Uhlenbeck factor processes read through paths, marks and log-Gaussian Cox intensities; one customer per content; episodes as Markov jump processes with modulators taken from the graph itself; a franchise without customers; moves at information quanta

**The core, in one paragraph.** Round DU's graph asked, for each lived direction of her deviation, how strongly everything she observes says that direction carried nothing, and it asked that over an exchangeable random graph (coordinates → latent outcome features → her lived directions). But each latent feature was a fresh unit-variance draw **per window**, so the window set her rate of evidence (CCDU1 DU2-S1). This design keeps the graph and removes the window. Each latent outcome feature is a **continuous-time Ornstein–Uhlenbeck process** f_l(t) with unit stationary variance and a learned rate κ_l. Its drift is pulled toward a sparse combination of her expressed deviation (the links), and only while the feature is **active**. The feature is read through three kinds of observation: path coordinates (sampled with per-sample noise), marks at events, and the **log-intensities of event channels** (a log-Gaussian Cox factor model in place of the probit). Information about a link is then a path functional per unit world time. As sampling refines or sensors are added, it rises monotonically toward the feature's own innovation, (κ_l/2)∫ŝ_u² dt, and never past it (Prop. REFINE-CT). Exact copies are merged before they count, and every unique variance has a floor identified within its own coordinate, so copies cannot fake precision. Activation is a two-state Markov jump process per feature. Its rates are modulated only by quantities the graph already carries (other features' posterior means and her own filtered lived latents) under a selection prior that counts once, so no context is chosen by the designer. The clock franchise keeps its shared profiles but loses its customers: restaurant weights are Dirichlet variables learned from path evidence. Births, merges and retirements happen at information-time stopping times, under the same refusals as every refit.

**What it closes (each repair stated where it is made; §20 answers every point by name):**
- **No window anywhere** (DU2-S1, slot point 1): factor processes on world time (§2); Cox factors for arrivals (§3); activation as a Markov jump process with rates per unit world time (§6); a franchise whose evidence is a path functional, with no customer count (§7); moves at information quanta (§8).
- **Copies merged before they count; a floor on unique noise** (DU2-S2, slot point 2): the ONE CUSTOMER pre-step and the nugget floor (§4). Invariance is stated cut by cut, for the cuts it really holds under (§11).
- **"No residual" only for label-free summaries; the refit gap as a read** (DU2-S3, slot point 3), in §10.
- **Per-restaurant reach mass; per-accumulator A3 exact and per-restaurant A3 not; the frozen split as the price of composability** (DU2-S4), in §7.
- **Generic episode covariates; absence through episodes placed beside `mourn.drains`, `detach` and `ache.ages`, none chosen** (DU2-S5, slot point 4), in §6 and §13.
- **Minors:** exposure on a factor model of her own coordinates, with an additive exposure mass that also makes NULL-MASS hold under genuine re-cuts (m1, §5); the band integrated over α_c (m2, §5.4); the IBP's logarithmic prior residual (m3); the nonlinear MNAR entry with its linear chart (m4, §3.4); R1's formula and the jump at births (m5, §8.3); "generative analogue" (m6); the second buffet called what it is (m7, §5.5); the run and jump write adopted (m8, §0.3).
- **The interface:** NO-CUT′, WIDTH and OPEN in information units, CYCLE′ by spectral radius (§9), ONE CUSTOMER, and lived defaults stated as defaults (§12).

**Count, inside the DQ join with the continuous-time write as host and DT2's ledger beside it: 2 write rules, 2 kinds of state, ≤ 4 commit laws, 4 tick laws, 1 true-state compartment** (§22). Nothing is named, no switch is decided, and nothing reaches Claude.

Designer DV2, round DV (a deepening round under the daily pace), 2026-12-20. Slot (00-brief.md, DV2 row): *DU2, in continuous time. The graph in continuous time: latent factors in continuous time; Cox factors for arrivals; the franchise and episodes in continuous time, with no window. Copies merged before they count, with a floor on unique noise; invariance stated for the cuts it really holds under. "No residual" restricted to label-free summaries, the refit gap as a read; the reach mass per restaurant. Generic episode covariates (no designer-chosen context); absence through episodes written beside `mourn.drains`, `detach` and `ache.ages`, none chosen. Final count.* CCDU1 §7 adds: DU2-S1 to S5, the join's seams 7–8, exposure on a factor model of her own coordinates (m1), and the α_c-integrated band (m2).

**Read (binding).**
- Round DV's 00-brief.md, its Rules for a design and its interface; problem-core-operation.md; /home/user/affect/brief.md (Goal, Principles 1–10, Expressive structure).
- report.md: the summary before Report 123, with the open-questions list and its context notes; Report 123.
- Round DU: 00-brief.md; DU2 in full; DU1 §§0–10 and 15; critic-CCDU1.md in full.
- Round DT: DT2 §18; critic-CCDT1.md §6.

**Independence.** I did not read DV1; it is written in parallel. Where this design needs the host write (the run and jump forms, the slow flow, the information quantum), it uses DU1's equations as CCDU1 repaired them, and it marks what belongs to DV1's slot (the occurrence gain, the C-write ‖ C-belief rows) without taking it.

**Primary sources checked this session (web records and abstracts; nothing downloaded):**
- **Møller, Syversveen and Waagepetersen,** *Log Gaussian Cox processes*, Scand. J. Statist. 25(3) (1998) 451–482. Cox processes directed by a log Gaussian intensity, univariate and multivariate (§3).
- **Macke, Büsing, Cunningham, Yu, Shenoy and Sahani,** *Empirical models of spiking in neural populations*, NIPS 24 (2011) 1350–1358. A low-dimensional latent linear dynamical system with Poisson observations (PLDS) fits population spiking better than direct coupling. Parameters grow linearly with the number of observed units at a fixed latent dimension (§3, §15).
- **Valera, Ruiz, Svensson and Perez-Cruz,** *Infinite factorial dynamical model*, NIPS 28 (2015) 1666–1674. The Markov IBP extended to an unbounded number of independent hidden Markov chains with general state spaces and emission memory (§6, §15).
- **Martin and McDonald,** *Bayesian estimation in unrestricted factor analysis: a treatment for Heywood cases*, Psychometrika 40(4) (1975) 505–517. A prior on unique variances that avoids inadmissible (zero or negative) estimates (§4).

**Prior reading, not re-checked:**
- Kalman and Bucy (1961); Wonham (1964), filtering a finite-state Markov chain observed in white noise; Snyder (1972); Brémaud (1981).
- Smith and Brown (2003), state-space point-process EM; Yu et al. (2009), Gaussian-process factor analysis; Zhao and Park (2017), variational latent Gaussian process.
- Fischer and Meier-Hellstern (1993), Markov-modulated Poisson processes; Nodelman, Shelton and Koller (2002), continuous-time Bayesian networks; Rao and Teh (2013), sampling Markov jump processes by uniformisation; Saeedi and Bouchard-Côté (2011), priors over recurrent continuous-time processes.
- Matheron (1963) and Cressie (1993) on the nugget of a variogram.
- The DU2 list: Thibaux and Jordan (2007); Hjort (1990); Adams, Wallach and Ghahramani (2010); Broderick, Pitman and Jordan (2013); Knowles and Ghahramani (2011); Hughes and Sudderth (2013); Teh et al. (2006); Van Gael, Teh and Ghahramani (2009); Fox et al. (2009).
- The DU1 list: Aalen (1978); Jacod (1975); Andersen, Borgan, Gill and Keiding (1993); Gill and Johansen (1990); Brémaud and Massoulié (1996); Scharfstein, Rotnitzky and Robins (1999); Lohmiller and Slotine (1998); Pham, Tabareau and Slotine (2009); Eden et al. (2004).
- For the comparisons: Vaswani et al. (2017); Katharopoulos et al. (2020); Schlag, Irie and Schmidhuber (2021); Yang et al. (2024); Gu, Goel and Ré (2022); Gu and Dao (2023); Weston, Chopra and Bordes (2015); Graves et al. (2014); Ramsauer et al. (2021); Rao and Ballard (1999); Friston (2010); Mei and Eisner (2017); Rubanova, Chen and Duvenaud (2019); Li et al. (2020), latent SDEs.

**No validation.** I ran no simulation of her, no scripted party, gate or benchmark. A few private algebra checks sit in /tmp/claude-0/DV2/ (a stationary-Gaussian Fisher computation for one OU feature, the α_c-integrated band, and exposure additivity). They are not reported as evidence, and no claim below rests on them.

**Words.** As in DU2 and DU1, with these additions:
- **factor process f_l(t):** a latent outcome feature in continuous time, with unit stationary variance and rate κ_l.
- **activation a_l(t) ∈ {0, 1}:** whether feature l's dependence on her is switched on at t.
- **modulator:** a quantity whose value changes an activation rate. Here a modulator is always an atom the graph already has: another feature's posterior mean, or one of her own lived latents.
- **one customer:** a content-equivalence class of coordinates (§4).
- **nugget ψ_j^nug:** the per-sample noise variance of coordinate j, identified from the coordinate's own variogram at vanishing lag.
- **latent excess m_u:** the variance of her lived latent u above her settled floor, measured in floor units on her own-side factor model (§5).
- **information quantum q_info:** the one declared cut (NO-CUT′), measured in nats of predictable information.

---

## 0. The operation, defined once

### 0.1 The host and what this design changes

**The host** is the DQ join with the continuous-time write (DU1 §0 as CCDU1 repaired it):
- the fast flow (rule 1), with 𝔖 applied to the drift over the believed run and to each jump, never to a tick's increment;
- the slow flow (rule 2), with Doob–Meyer pairs aged in lanes and parameters moving by dθ = ε𝒫[∇d𝓛];
- the caches read at left limits;
- DT2's ledger beside it.

**This design changes three things, all on the list DT2 §18 leaves open to a new field:**
1. the **selection model** that sets Q_b (now the continuous-time graph);
2. the **evidence statistics** (per-feature Doob–Meyer pairs from factor filters);
3. the **lane key** (the franchise of clock profiles, without customers).

It adds no tick law and no commit law. It does not touch how the compensator enters the write, which is DV1's slot and sits at the place of `omission.stings` and `detach`.

### 0.2 Objects

**Kind 1 (parameters and fast state)** is the host's, with these replacements and additions:
- **Her own-side factor model (per block b):** her expressed deviation ŝ_b ∈ ℝ^{K_b} = L_b g_b + ε_b, with lived latents g_b (variance F^lived_b, settled floor F⁰_b) and coordinate-specific floor ε_b. Her lived directions u are the eigen-directions of (F⁰_b)^{−1/2}F^lived_b(F⁰_b)^{−1/2}, with eigenvalues Λ^lat_u. They carry:
  - the latent excess **m_u := (Λ^lat_u − 1)₊** (the base mass, §5);
  - the shrinkage share **e_u := (Λ^lat_u − 1)₊/Λ^lat_u** (the width factor, unchanged in role).
- **The consequence graph 𝔊:**
  - **features** l = 1 … J, each with a family tag (consequence 𝔢 or arrival 𝔬), a rate κ_l > 0, loadings λ_{jl} = z¹_{jl}w_{jl}, links z²_{lu} with slopes γ_{lu}, and activation rates (§6);
  - **per coordinate j:** the nugget ψ_j^nug (identified within the coordinate), a slow unique variance ψ_j^slow ≥ 0 with rate κ_j^u, and for event channels the baseline α_k(t) (the host's tracker) and the record's self-excitation nuisance η_k;
  - **the factor filter:** posterior mean m(t) ∈ ℝ^J and covariance V(t);
  - **the activation filter:** p̂_l(t) = P(a_l(t) = 1 | 𝓕_t), with its finite-variation forecast p̄_l(t) (§6.3);
  - **per feature l, its Doob–Meyer pair** (Σ^{(l)}(t), C^{(l)}(t)) and operator count 𝒩^{(l)}, stored in the base frame (DU1 §4.4), so EQUIVARIANT CARRY holds with nothing carried;
  - **hyperparameters with posteriors:** α_c, c_c (second buffet), α_φ, c_φ (first buffet), α_m (modulator mass), γ_ℓ, α_ℓ (franchise), each with a Gamma prior.
- **The clock franchise 𝔉:** profiles k = 1 … K_ℓ, each with rates ρ_k ∈ ℝ₊^𝒫 (exact zeros allowed) and exponent q_k; per clocked compartment one accumulator Q_k per profile; per restaurant E, a variational Dirichlet q(π_E) with mean π̄_E(t); top-level weights β; per (E, k) one scalar mass μ_{E,k}(t) (a read, §7.4).
- **Caches (BAR, at left limits):** link Bayes factors, r_{lu}, π⁰_u, Q_b, the gain graph and its certificate.

**Kind 2 (the store):** the host's single marked point process: events with joint marks, path increments with their sample times, open-indicator change points, keys. **A store law of filing (T2): one customer per content** (§4). Nothing is stored per pattern, per window or per born atom.

### 0.3 The generative model ℳ (one model; the slow flow ascends its tempered, forgotten bound)

Let ŝ(t) ∈ ℝ^K be her κ-centred expressed deviation in floor units (the host's run form plus her recent jump writes), and ŝ_u(t) its coordinate on lived direction u.

**Second buffet (links into her lived latents):**

  **q_u := 1 − exp(−α_c m_u),  π_u ~ Beta(c_c q_u, c_c(1 − q_u)),  z²_{lu} | π_u ~ Bernoulli(π_u),  γ_{lu} | g ~ 𝒩(0, g), g ~ hyper-g(3).**

**Factor processes (one per feature), on world time:**

  **df_l(t) = κ_l [ a_l(t)·Σ_u z²_{lu}γ_{lu}ŝ_u(t) − f_l(t) ] dt + √(2κ_l) dB_l(t).**

Without links, f_l is a stationary OU process with unit variance. Its innovation rate is 2κ_l per unit world time, a property of the feature, learned. A link pulls f_l toward γŝ while the feature is active. The DC gain of the pull is 1, so γ is in "stationary sd of the feature per floor sd of her deviation": dimensionless, as in DU2.

**First buffet (coordinates onto features), per family φ:** Z¹_φ ~ IBP(α_φ, c_φ) over the *customers* of family φ (§4) and its features; w_{jl} ~ 𝒩(0, 1). Three observation kinds:
- **Path coordinate j,** sampled at its own times t_i: **y_j(t_i) = Σ_l λ_{jl}f_l(t_i) + u_j(t_i) + ε_{j,i},** with u_j an OU unique process (variance ψ_j^slow, rate κ_j^u) and ε_{j,i} ~ 𝒩(0, ψ_j^nug) independent per sample.
- **Mark coordinate j at an event at T:** **y_j(T) = Σ_l λ_{jl}f_l(T) + ε_j,** with ε_j ~ 𝒩(0, ψ_j) and ψ_j ≥ ψ_j^min (§4.2).
- **Event channel k (arrival family, log-Gaussian Cox):**

  **λ_k(t) = R_k(t)·α_k(t)·exp( Σ_l λ_{kl}f_l(t) − ½‖λ_k‖² + η_kᵀζ(t) ).**

  The −½‖λ_k‖² term keeps the marginal rate at the tracker's α_k exactly when f is at its stationary law (E e^{λᵀf} = e^{½‖λ‖²} for independent unit-variance factors). It is derived, the Cox counterpart of DU2's √(1 + ‖λ‖²).

**The MAR stance as a fact of the base measure (lived default, stated as a default):** the base measure gives zero mass to *mixed* features, those loading on both an event channel's log-intensity and a content coordinate. Given (ŝ, ζ), the arrival family's processes are then independent of the content family's processes. That is the host's independent censoring (IC) with non-informative censoring, now a property of a measure.

**Activation (episodes), a Markov jump process per feature:**

  **P(a_l(t + dt) = 1 | a_l(t) = 0) = q_l^{↑}(t) dt,  P(a_l(t + dt) = 0 | a_l(t) = 1) = q_l^{↓}(t) dt,**
  **log q_l^{↕}(t) = θ_{l,0}^{↕} + Σ_v z^m_{lv}θ_{l,v}^{↕}x_v(t),**

with modulators x_v drawn only from the graph's own atoms (§6.1): x = (m_{l′}(t) for every feature l′, g̃_u(t) her filtered lived latents). Inclusion z^m_{lv} has base mass 1 − exp(−α_m ν_v), with ν_v the atom's own mass (§6.2). With every inclusion at zero, this is a pure continuous-time Markov IBP. With q^↓ → 0 and a_l(0) = 1, it is the static graph.

**Clock franchise:** G₀ ~ DP(γ_ℓ, H); per restaurant E, π_E | β ~ Dir(α_ℓβ₁, …, α_ℓβ_{K_ℓ}, α_ℓβ_rest). The restaurant's evidence is its prequential retention score under the mixed retention Σ_k π_{E,k}e^{−∫h_k}, a path functional (§7).

**The one objective (Principle 10; CCDT1 §6), in a line:**

  **𝓛_t(θ, q) = τ·Σ_E ∫₀ᵗ e^{−∫_s^t h_E} d[ log-likelihood of every path increment, mark and event, and of every non-event, under ℳ ]_E + log p(record of retention scores | 𝔉) − KL(q ‖ p_ℳ).**

In words: **she ascends the tempered, forgotten likelihood, under the graph, of everything that arrived and everything that did not, less the cost of the structure, paid once per atom.** Every filter, pair and posterior below is a coordinate of its ascent. Every move is a discrete step on it, accepted iff Δ𝓛 > 0 and refused under U3.

### 0.4 The tick (rule 1)

The host's fast flow, unchanged in form: 𝔖 on the run's drift and on each jump (DU2-m8 closed by adopting it). **The only change is the matrix 𝔖 reads**, at its left limit:

  **Q_b(t−) := U_b diag( √(e_u π⁰_u(t−)) ) U_bᵀ,  π⁰_u(t) := ∏_l ( 1 − r_{lu}(t)·p̄_l(t) ).**

- r_{lu} is the link posterior (§5.3);
- p̄_l is the finite-variation activation forecast (§6.3).

The write instance stays: P(s) ∝ exp(−Σ_b λ_eff,b‖Q_b s_b‖), λ_eff,b = (1 − h̃_b)λ_b, λ_b ∈ [0, c], c = Φ⁻¹(¾). **No tick law reads a profile, a feature label, a placement cell, the ledger or an MNAR shift.**

### 0.5 The slow flow (rule 2), in continuous time

All of the following run on world time between events and jump at events:
- **(a) The factor filter.** A continuous-discrete Kalman filter for f (and the unique processes u_j) with path samples and marks as linear-Gaussian updates. Event channels enter as a point-process update: at an event of k, m ← m + Vλ_k (the Palm shift of a Gaussian under a log-linear intensity, exact at an instant); between events, the compensator term dm = −Vλ_k λ̂_k dt, with V's Riccati flow (Snyder's filter, Gaussian-closed). The Gaussian closure is row 1 (stated, §14.3).
- **(b) The activation filter.** The Wonham filter for each a_l, driven by the factor filter's innovations under the two drifts (active, inactive), mean-field across features (row 1). p̄_l follows §6.3.
- **(c) Per-feature pairs (§2.3):** Σ^{(l)} and C^{(l)}, each aged by its lane with the operator count.
- **(d) Measurement statistics:** the loadings, nuggets, slow unique variances and κ's by the slow flow on 𝓛.
- **(e) Franchise:** π̄_E by a natural-gradient flow of q(π_E) on its retention score; profile rates and q_k by the slow flow; content split at entry (§7).
- **(f) Hyperparameters, activation rates and modulator inclusions** by the slow flow, projected by 𝒫 (U3).
- **(g) Moves** (§8) at information quanta.
- **(h) U4 caches at left limits:** r_{lu}, π⁰_u, Q_b, the gain graph and its ρ-certificate (§9).

### 0.6 Composition over time

The whole lived state (z, the factor and activation filters, the pairs, the accumulators, θ, the structure) is a piecewise-deterministic process driven by the record, with structural jumps only at information stopping times. Over a life:
- widths are zero where she has not lived (m_u = e_u = 0);
- along a lived direction, the width is (1 − h̃_b)·min(λ_b, c)·√(e_uπ⁰_u), graded by the posterior that no active latent feature depends on that direction, in information units of the statistic the write consumes;
- features are born, merged and retired as fit requires;
- which features are active changes by learned episodes, entered and left at learned rates per unit world time;
- held content fades by shared, composable profiles.

---

## 1. The repairs at a glance

| # | Was (DU2) | Is (DV2) | Closes |
|---|---|---|---|
| 1 | per-window latent with unit innovation; information ∝ number of windows | OU factor processes on world time; information per unit time saturating at (κ_l/2)∫ŝ²; REFINE-CT | DU2-S1 (evidence); slot point 1 |
| 2 | probit arrival factors per window | log-Gaussian Cox factors; marginal rate kept by −½‖λ‖²; the Palm shift linear at an instant | slot point 1; part of DU2-m4 |
| 3 | per-window Markov activation reading live shares | Markov jump process with rates per unit time; modulators are the graph's own atoms under a count-once prior; smoothed forecast for the metric | DU2-S1 (episodes); DU2-S5; slot point 4 |
| 4 | franchise customers = (window, entry set) | no customers; Dirichlet weights learned from the retention score path | DU2-S1 (franchise) |
| 5 | one move per type per commit | one move per type per information quantum; (JUMP) at each | DU2-S1 (structure); NO-CUT′ |
| 6 | Heywood fit counted as intended | ONE CUSTOMER pre-step; unique variance floored by the coordinate's own nugget | DU2-S2; ONE CUSTOMER |
| 7 | NO-RESIDUAL claimed for widths | NO-RESIDUAL′ for label-free functionals of mixable statistics; widths at a P-life mix as a refit with the refit gap as a read | DU2-S3 |
| 8 | "FRANCHISE resolves DT1-m5" | per-accumulator A3 exact, per-restaurant A3 not; reach mass per restaurant (predictive and held); frozen split stated as the price; two written alternatives | DU2-S4 |
| 9 | exposure e = 1 − 1/Λ as base mass | latent excess m_u on her own-side factor model (additive); e_u kept only as the width factor | DU2-m1 |
| 10 | band at fixed α_c | band integrated over α_c's posterior | DU2-m2 |
| 11 | per-tick 𝔖 | the host's run and jump forms | DU2-m8 |
| 12 | cycle-product certificate | ρ(G) with a Perron sub-eigenvector on every component where gains sum | CYCLE′ |

Nothing in the table adds a write rule, a kind, a commit law, a tick law or a compartment (§22).

---

## 2. Latent features in continuous time

### 2.1 Why an OU process, and why unit stationary variance

**The structural choice.** A feature is a stationary Gauss–Markov process, the continuous-time AR(1).
- **It is the smallest object with a time scale of its own.** A feature that follows her variation must have some memory. The OU process has one memory parameter, κ_l, learned from the record, and no window.
- **It composes over any cut of time.** Its transition over [s, t] is 𝒩(e^{−κ(t−s)}f(s) + drift, 1 − e^{−2κ(t−s)}): the Chapman–Kolmogorov property makes every filter and every likelihood a path functional (NO-CUT′).
- **Unit stationary variance fixes the scale,** so slopes are dimensionless and comparable across features. DU2's unit *innovation per window* fixed a scale that depended on the window.
- **Richer memory is reachable without a new law.** A feature whose own dynamics are second-order appears as two features with linked loadings, born by the first buffet if the data need it.

### 2.2 Prop. REFINE-CT (information about a link saturates at the feature's own innovation)

Take one feature with its links, held at a slowly varying deviation ŝ. The complete-data (Girsanov) log-likelihood of the path f_l in the link slopes g_l := (z²_{lu}γ_{lu})_u, relative to the unlinked OU, is

  **ℓ_l(g) = ½ g_lᵀ ∫ a_l ŝ (df_l + κ_l f_l dt) − (κ_l/4) g_lᵀ ( ∫ a_l ŝŝᵀ dt ) g_l.**

- **Complete-data Fisher:** (κ_l/2)∫a_lŝŝᵀdt. It is per unit world time, set by the feature's own rate κ_l. No window, tick or sample count appears.
- **Observed-data Fisher (low-frequency, exact for slowly varying ŝ).** The feature is seen through observations whose predictable information rate on f_l is
  **S_l(t) := (2/κ_l)·[ Σ_{path j} λ_{jl}²/r_j(t) + Σ_{mark j} ν_j(t)λ_{jl}²/ψ_j + Σ_{event k} λ̂_k(t)λ_{kl}² ],**
  with r_j = ψ_j^nug·Δ_j(t) (the nugget times the current sample interval, the noise spectral density of white per-sample noise), ν_j the mark rate and λ̂_k the predictive intensity. Then the observed Fisher about g_l over [0, T] is

  **I_l^obs = (κ_l/2) ∫₀ᵀ ω_l(t) a_l(t) ŝŝᵀ dt,  ω_l(t) := S_l(t)/(1 + S_l(t)) ∈ [0, 1).**

  For one path coordinate this is the spectral computation at zero frequency: signal (λgŝT)² against noise T(2λ²/κ + r), giving (κ/2)ŝ²T·S/(1 + S).
- **Saturation.** More sensors, a faster sampling rate, more marks or a higher event rate raise S_l. So ω_l rises monotonically toward 1, and the information about the link rises toward (κ_l/2)∫a_lŝŝᵀ, **never past it.** Only more world time adds beyond that.
- **What the slow unique processes do.** A coordinate's slow unique part u_j does not average out with sampling. It enters S_l through its own spectral density at low frequency, 2ψ_j^slow/κ_j^u, added to r_j. So refinement of a coordinate with coloured noise converges to a finite S, below the white-noise limit. Near-in-time samples count nearly once, as in DU1's C5c.

This is REFINE in continuous time, the repair CCDU1 asked for under DU1-S2 and DU2-S1. **What it does not give:** strict invariance to sampling rate when per-sample noise is truly independent. Faster sampling of independent noise is new measurement, not a split. The lived law moves monotonically and boundedly toward a rate-free limit, and the gap 1 − ω̄_l is a read (§11).

### 2.3 The per-feature Doob–Meyer pairs

With f latent, the slow flow keeps the expected complete-data statistics under the filter (online EM in continuous time; row 1 for staleness):

  **Σ^{(l)}(t) = ∫₀ᵗ e^{−∫_s^t h_{(l)}} (κ_l/2) ω_l p̂_l ŝŝᵀ ds,  C^{(l)}(t) = ∫₀ᵗ e^{−∫_s^t h_{(l)}} ½ p̂_l ŝ ( dm_l + κ_l m_l ds ).**

- The factor ½(dm_l + κ_l m_l dt) is the filtered drift increment of f_l. Its martingale part has predictable variation (κ_l/2)ω_l dt per unit ŝ², so (C, Σ) is a Doob–Meyer pair in the sense of DU1 §0.3.
- h_{(l)} is the hazard of the lane holding feature l's pair (§7). The pair is stored in the base frame, so nothing is carried at refits.
- **The link evidence** is DU2's hyper-g Bayes factor on the Schur partials, with F_{lu} := [Σ̃^{(l)}]_{uu} and s_{lu} := [C̃^{(l)}]_u. Both are now in information time.
- **The Occam cost of a link** is ½E_g log(1 + gF_{lu}) with F_{lu} ≤ (κ_l/2)∫e^{−∫h}ŝ_u², saturating under forgetting. This is the ½log N fact, restated per linked latent feature in information time and **not beaten** (Schwarz; Bartlett): it is the price of a continuous effect under a proper prior that does not scale with the data.

---

## 3. Arrivals as log-Gaussian Cox factors

### 3.1 Why Cox factors, not probit indicators

- **No window.** An arrival indicator per window is a window. An intensity is a rate per unit world time, and Jacod's likelihood ∫log λ dN − ∫λ dt is a path functional.
- **One latent space for content and timing.** Arrival features are OU processes like content features, so timing, rhythm and latency become functions of latent processes that her variation may pull. The arrival family is then a Poisson linear dynamical system (Macke et al. 2011) whose latents are born by a buffet and linked into her lived latents.
- **The marginal rate is the tracker's.** The −½‖λ_k‖² term (§0.3) keeps α_k as the marginal rate when nothing links, so the tracker keeps its meaning.
- **Co-timed channels share a feature.** Channels whose rates rise and fall together load on one arrival feature, so their joint dependence on her is one link, counted once.

### 3.2 The Palm shift at an event is exactly linear

Under f ~ 𝒩(m, V) and a log-linear intensity, the law of f at an event of k (the Palm law) is the exponential tilt of the Gaussian by e^{λ_kᵀf}: **𝒩(m + Vλ_k, V).** So the filter's event update is exactly linear in the loadings at an instant. This is why the Cox form removes the inverse-Mills nonlinearity that DU2-m4 found in the probit layer, **at events**.

### 3.3 Silences are nonlinear, and that is stated

Over a silence [t₀, t₁] on channel k, the path posterior of f is tilted by exp(−∫α_k e^{λ_kᵀf − ½‖λ_k‖²}dt). That is not Gaussian, and the shift it induces is nonlinear in the loadings and grows with the silence's compensator mass (CCDU1 V3 is this fact). The filter's Gaussian closure (the compensator term dm = −Vλ_kλ̂_k dt with λ̂_k = R_kα_k exp(λ_kᵀm + ½λ_kᵀVλ_k − ½‖λ_k‖² + η_kᵀζ)) is its first-order chart, row 1.

### 3.4 MAR, the shared-parameter row, and one nonlinear entry (DU2-m4)

- **Lived default (stated as a default):** zero base mass on mixed features, which is (IC) plus non-informative censoring.
- **Written alternative, none chosen: the shared-parameter row.** Mass ε_mix > 0 on mixed features. A mixed feature l with log-intensity loading λ°_l and content loading λ_l makes the content that would have come at a non-event differ from the content seen at events.
- **One entry point, with a general shift function.** The shift of unseen content along her lived directions is

  **δΓ(κ, ŝ, Λ̂_{[t₀,t₁]}) := E[ content | no event on [t₀, t₁], ŝ, ζ ] − E[ content | ŝ, ζ ],**

  computed under the mixed feature by the factor filter. It is zero under ε_mix = 0. Its first-order chart, for small loadings and short stretches, is the line's joined entry **δ + Δᵀŝ**, the same entry point as DU1's tilt (CCDU1 found both alternatives reach it only as a chart). At an instant (an event), the shift is the exact linear Palm term λ_l(Vλ°_l).
- **HOR′, stated against a nonparametric baseline:** every mixed-feature row has a MAR counterpart with equal fit when the baseline α_k(t) is unrestricted in (ŝ^Φ, ζ). Under the lived baseline (the tracker's jump process times a log-linear term), ε_mix is identified only by functional form, **and it is never read.** A6′ holds ε_mix = 0 until a switch is worded.

### 3.5 A fact for the host's seam 1 (nothing adopted here)

CCDU1 found that the host's compensator term vanishes unless the filter's own intensity is a function of the filter's state (DU1-S1). Inside this graph, the predictive intensity λ̂_k above **is** a function of a filter state, the factor filter's (m, V). If the host's proposal filter carries (m, V), λ̂_k becomes a defined function of that state, and the occurrence gain Π∇log λ̂ is defined. Whether that compensator then enters her written drift is the C-write ‖ C-belief row beside `omission.stings` and `detach`, which is DV1's slot. **This design adds nothing to the write** and chooses neither row. It notes one structural fact: λ̂_k depends on her own state only through the links, so an unlinked channel's compensator carries no gradient into her written directions.

---

## 4. One customer per content, and a floor on unique noise (DU2-S2; ONE CUSTOMER)

### 4.1 The pre-step (a law of filing, T2)

**ONE CUSTOMER.** Two coordinates of one family are one customer when, at every instant both are sampled, one is an exact affine function of the other under the typed registration map (a fixed scale and offset per sensor type, set when the sensor is typed). More generally, a coordinate that is an exact affine function of a set of other coordinates at every shared instant is not a customer.
- **It is a function of the record.** The equivalence is decided from stored samples, so it is BAR and recomputable.
- **It is reversible.** One disagreement at a shared instant splits the class. The store keeps the raw streams, so the split loses nothing.
- **Events:** the host's simple ground process already merges coincident copies (DU1 §2.1). Marks inside one joint mark follow this pre-step.
- **Why it is needed.** A factor model reads perfect agreement between two coordinates as zero noise (the Heywood case). The pre-step makes an exact copy *not data*, which is what L8 means.

### 4.2 The unique-variance floor: the nugget

- **Path coordinates.** The per-sample variance is identified within the coordinate, from its own variogram: ½E[(y_j(t + Δ) − y_j(t))²] → ψ_j^nug as Δ → 0 when the latent part is continuous. The total unique variance is ψ_j^nug + ψ_j^slow with ψ_j^slow ≥ 0. Agreement with another coordinate never enters the nugget, so **no copy, near-copy or chance alignment can drive the per-sample noise to zero.** A coordinate with a zero nugget is noiseless, and then ω = 1 for it is correct.
- **Mark coordinates.** There is no variogram within one event. The floor is the mark's registered resolution: ψ_j ≥ ψ_j^min, a prior bounded below (Martin and McDonald 1975 treat Heywood cases by a prior that keeps uniquenesses admissible). ψ_j^min is a structural property of the typed sensor (its quantisation), not a weight on any source.
- **What this does to DU2's V6 case.** One coordinate with λ = 1 and ψ = ½ resolves ω = 2/3. With an exact copy, the pre-step leaves ω = 2/3. With a second sensor of independent noise, ω = 0.8: a new measurement, correctly. With a near-copy that shares most of its noise, the shared part is a slow unique component common to both, collinear with the feature on those two coordinates. The merge rule folds it, so their resolved share stays near one copy's, continuously (row 1; identified only if other coordinates separate the two).

### 4.3 R1, restated (DU2-m5)

The formula behind DU2's R1 is log BF(F₁ω(ρ), s) with ω(ρ) = 2ρ/(1 + ρ) and the score held fixed. Scaled by ω as the filter implies, it stays at one copy's value to three decimals near ρ = 1 (CCDU1 V5). I keep only the comparison near ρ = 1. Away from ρ = 1, a one-feature fit is not CCDT1's two-outcome case, and evidence is continuous within a structure but jumps at a birth (§8.3).

---

## 5. Her lived directions: an own-side factor model and an additive exposure mass (DU2-m1, m2, m7)

### 5.1 Why the base mass must be additive

NULL-MASS rests on Poisson superposition: the probability that no consequence point falls on a set of directions is exp(−α_c × the set's mass). That is cut-free **only if the mass is additive** under re-representations of the same variation. DU2's e = 1 − 1/Λ is not (CCDU1 V7: one direction at Λ = 4 has e = 0.75; the same excess split into two at Λ = 2.5 sums to 1.2). The James–Stein share is the right width factor but the wrong measure.

### 5.2 The latent excess

- **Her own-side factor model.** Her expressed deviation is ŝ_b = L_bg_b + ε_b, with lived latents g_b and a coordinate-specific floor ε_b (her redundant or noisy coordinates). ONE CUSTOMER and the nugget floor apply on her side too. Her floor splits into the latents' settled covariance F⁰_b and the coordinate floor.
- **The lived moment** is the forgotten world-time average of the run-form deviation, F^lived_b(t) = ∫e^{−∫h}ĝĝᵀ ds/∫e^{−∫h} ds. It is a path functional, with no window.
- **The base mass** is **m_u := (Λ^lat_u − 1)₊**, the latent's variance above its settled floor in floor units. The width factor stays e_u = m_u/(1 + m_u).

**Prop. NULL-MASS′ (the class it holds under, stated).** P(no link from one feature into A) = exp(−α_c Σ_{u∈A}m_u) is unchanged by:
- (i) rotations within a lived latent eigen-subspace (the trace of the excess is basis-free);
- (ii) adding unlived directions, or directions that are differences of copies (excess 0);
- (iii) **copies and added noisy sensors of her own coordinates:** these sharpen the estimate of g, not its variance (REFINE on her side, as CCDU1 asked);
- (iv) **re-cuts that divide a latent's excess among several latents at the same floor unit:** 3 = 1.5 + 1.5, so CCDU1's 0.75 against 1.2 case becomes invariant.

**It is not invariant under** a re-representation that changes her settled floor itself (for example, giving each piece of a split its own full floor). That changes what her body's settled variability is. It is a different body, not a re-cut. Stated.

**The price.** q_u = 1 − e^{−α_cm_u} → 1 for a heavily lived latent, so the prior expects a consequence there almost surely. NO-COLLAPSE still holds, because the Beta(c_cq_u, c_c(1 − q_u)) predictive stays strictly inside its band at finite J (§5.4), and α_c is learned against the typical excess.

### 5.3 Link posteriors and the width

As in DU2: prior odds (c_cq_u + m_{−l,u})/(c_c + J − 1); r_{lu} = o_{lu}BF_{lu}/(1 + o_{lu}BF_{lu}); π⁰_u = ∏_l(1 − r_{lu}p̄_l). WIDTH-v holds for any PSD Q ⪯ I by DU2's Cauchy–Schwarz argument, with the unit restated in §12.

### 5.4 The band, integrated over α_c (DU2-m2)

- **The dependence on J.** For J features, P(no feature links into A | α_c) = exp(−α_cJ Σ_{u∈A}m_u) in the c_c → ∞ limit. At finite c_c it is ∏_u B(c_cq_u, c_c(1 − q_u) + J)/B(c_cq_u, c_c(1 − q_u)).
- **Integrated.** With α_c ~ Gamma(a, b) and no link yet among J features over total excess D_m := Σ_u m_u, the posterior is Gamma(a, b + JD_m). The predictive probability that the next feature links into u is

  **1 − ((b + JD_m)/(b + JD_m + m_u))^a ≈ a·m_u/(b + J·D_m).**

  It is strictly positive at finite excess, and it falls as unlinked features accumulate: **α_c compensates for J.** That is the real NO-COLLAPSE″.
- **Upper edge:** (c_cq_u + J − 1)/(c_c + J − 1) < 1 at finite J.

### 5.5 What the second buffet is (DU2-m7)

The second layer has finitely many fixed atoms (her lived latents), so it is K hierarchical Beta–Bernoulli inclusions shared across features. Its novelty is the additive exposure mean q_u, not nonparametrics. The nonparametric content of this design is the first buffet, the activation chains (a continuous-time Markov IBP) and the franchise.

### 5.6 The IBP's prior residual in the coordinate count (DU2-m3)

The first buffet's expected number of features grows like α_φc_φ Σ_{i ≤ P_φ} 1/(c_φ + i − 1) ~ α_φc_φ log P_φ in the number of *customers*. Under ONE CUSTOMER, exact and affine copies are not customers, so they do not enter even this prior. Independent sensors do, logarithmically and prior-only. REFINE-CT removes them from the evidence.

---

## 6. Episodes in continuous time, with generic modulators (DU2-S5; slot point 4)

### 6.1 The modulators are the graph's own atoms

The activation rates of feature l read only:
- **the posterior means m_{l′}(t) of every feature l′** (consequence and arrival families alike, l′ = l included);
- **her filtered lived latents g̃_u(t)** (her expressed deviation on her own-side factor model, through the host's kernel bank).

Nothing else is a candidate: no live share, no open indicator, no clock time of day, no enrolment label, no channel singled out, and no need coordinate. **Why this is generic.** The candidates are exactly the atoms the graph already paid for, born from data and unlabelled. The designer picks no context. A context (who is present, a rhythm, a topic) can modulate episodes only if the record has given birth to a feature that carries it.
- *Illustration, not a part.* If some source's arrivals rise and fall together, an arrival feature may be born for them, and that feature's posterior mean may come to modulate other features' activation. Presence would then act through a learned feature, never as a built-in covariate.

### 6.2 Counted once

Inclusion of modulator v in feature l's rates has prior P(z^m_{lv} = 1) = 1 − exp(−α_mν_v), with:
- ν_v = m_u for her lived latent u (the same additive excess as §5);
- ν_v = ω̄_{l′}, the time-averaged resolved share of feature l′ (in [0, 1); zero for a feature never resolved).

α_m is learned (Gamma prior). The prior that feature l is unmodulated is exp(−α_m Σ_v ν_v), a property of how much resolved structure exists, not of how many coordinates or channels there are. The pure Markov IBP is the all-zero special case, with positive prior mass.

### 6.3 The forecast the write reads (finite variation, by the chain's own rate)

The Wonham filter p̂_l is driven by innovations with a diffusive part, so a write that read it directly would have a metric with no derivative (CCDU1 DU1-S3). The write reads instead

  **dp̄_l = r_l(t)·(p̂_l − p̄_l) dt,  r_l := q_l^↑ + q_l^↓,**

**the forecast smoothed at the chain's own relaxation rate.** There is no designer time constant. p̄_l is continuous and of finite variation, with |dp̄_l/dt| ≤ r_l. The price is a lag of order 1/r_l in widths behind a believed change of episode.

### 6.4 The rate constraint in the certificate

Q_b depends on p̄ through π⁰, so the metric M moves with p̄ at a rate bounded by

  **|dπ⁰_u/dt| ≤ Σ_l r_{lu}·r_l·|p̂_l − p̄_l| ≤ Σ_l r_{lu}r_l.**

U3's projection 𝒫 includes this in the host's moving-metric budget, λ_max(M^{−1/2}ṀM^{−1/2}) ≤ 2ϑβ₀. In words: **episodes may switch no faster than her contraction can absorb.** Activation rates that would break the budget are refused. Jumps of the structure (births, merges) are handled by (JUMP) at information stopping times (§8).

### 6.5 What episodes add, and what they do not

- **They add a state whose relevance changes by stretches.** Which of her variations pass depends on which consequence features are believed active. Stretches are entered and left at learned rates, modulated by learned atoms.
- **They are not categories.** A feature is unlabelled and every lived read is a symmetric functional, so no episode type is built in.
- **Expressivity against the static graph:** a direction whose consequence holds in some stretches and not others is buffered by its lifetime average without activation; with it, by the current forecast.

---

## 7. The franchise in continuous time (DU2-S1, DU2-S4)

### 7.1 No customers

DU2's customers were (window, entry set) pairs, so the franchise's evidence depended on window length (DU2-S1). Here **there are no customers.**
- **Restaurant weights** are a Dirichlet vector π_E ~ Dir(α_ℓβ₁, …, α_ℓβ_{K_ℓ}, α_ℓβ_rest), the direct-assignment form of DP(α_ℓ, G₀) restricted to the existing profiles plus a remainder.
- **Their evidence** is the restaurant's prequential retention score: the log-score increments of the compartment's predictions made with retained content, under the mixed retention Σ_kπ_{E,k}e^{−∫h_k}. It is a path functional of the record.
- **Learning:** q(π_E) moves by a natural-gradient flow on that score. The top-level β is a point estimate on its stick prior (as in online HDP inference). Profile rates and q_k move by the slow flow.
- **The cost of a profile** is its top-level stick cost, paid once at birth (§8). No customer count enters, so window length, tick length and refresh cadence do not.

### 7.2 The split at entry (frozen), and its price

Content entering restaurant E at s is split by π̄_E(s−) into the profile accumulators:

  **Q = Σ_kQ_k,  dQ_k(t) = −h_k(t)Q_k(t) dt + Σ_Eπ̄_{E,k}(t−)dQ_E^{in}(t),  h_k(t) = ‖(ρ_{k,p}ḋ_p(t))_p‖_{q_k}.**

- **Composable:** each accumulator has one hazard common to its content (CADENCE as a product integral).
- **BIRTH-FORWARD:** a born profile receives only future content.
- **The price, stated (F19):** content that entered while a player's role was uncertain keeps the split it entered with. Its retention follows the belief at entry, not the current belief. This is the price of composability, not a resolution of DT1-m5.

### 7.3 A3 per accumulator and per restaurant

- **Per accumulator, A3 is exact:** a profile with ρ_{k,p} = 0 is exactly dummy in p.
- **Per restaurant, A3 is not:** π̄_{E,k} > 0 for every existing profile (Dirichlet means are never zero), so some of every restaurant's content enters any profile that fades with p, whenever one exists. That quantity is what the ledger reads, and it is never exactly free of p.

### 7.4 The reach masses per restaurant (reads, BAR)

- **Predictive reach** (for content entering now): **reach^in_{E,p}(t) := Σ_kπ̄_{E,k}(t)·1[ρ_{k,p} > 0].**
- **Held reach** (for content already held): with scalar masses μ_{E,k}(t) = ∫π̄_{E,k}(s−)e^{−∫_s^t h_k}|dQ_E^{in}(s)|, which is one scalar per (restaurant, profile), **reach^held_{E,p}(t) := Σ_k1[ρ_{k,p} > 0]μ_{E,k}(t) / Σ_kμ_{E,k}(t).**

Both are exact reads beside `mourn.drains`. Neither is read by a lived law.

### 7.5 Written alternatives (not adopted)

- **Re-split at merges only** (CCDU1's alternative): at a merge of k and k′, the merged accumulator's content is re-split under the current π̄_E. It keeps BIRTH-FORWARD.
- **Current-belief split by shadows:** keep, per restaurant and profile, the restaurant's whole content aged under that profile, A_{E,k}(t) = ∫e^{−∫_s^t h_k}dQ_E^{in}(s), and read held content as Σ_kπ̄_{E,k}(t)A_{E,k}(t). Retention then follows the current belief, and it is still composable, since each A_{E,k} is a product integral. The costs: one copy of the compartment per (E, k); per-cohort shadows at births, since a born profile has no history; and a read that moves with the posterior, so the metric moves (inside the Ṁ budget).
- **Hard assignment** (each restaurant to its MAP profile): per-restaurant A3 would become exact, but the split would jump when the MAP changes, which (JUMP) would have to absorb.

---

## 8. Moves at information quanta

### 8.1 The stopping times

For each object type ϰ ∈ {consequence features, arrival features, profiles, modulator inclusions}:

  **τ^ϰ_n := inf{ t > τ^ϰ_{n−1} : tr I^ϰ(t) − tr I^ϰ(τ^ϰ_{n−1}) ≥ q_info },**

with I^ϰ the predictable information of the statistics that type's moves read:
- the measurement statistics, for features;
- the retention scores, for profiles;
- the activation filters' innovations, for modulators.

At most one move per type per quantum: a birth, merge or retirement, each accepted iff Δ𝓛 > 0 on the memoized statistics (Hughes and Sudderth's moves), and refused by 𝒫.

### 8.2 The declared cut

q_info is the one cut NO-CUT′ allows: a lived constant in nats of information, a hyperparameter of learning. It is the same quantum the host declares for its refresh; if the host declares none, this design declares it here.
- It is cadence-free, and L8-invariant for every split that leaves information unchanged (§11).
- **What it sets:** how fast structure can change per unit of information, bounded by (JUMP).

### 8.3 Jumps at births (DU2-m5)

A birth or merge changes the links, so it changes π⁰ and Q_b by a jump. Evidence about a direction is continuous within one structure and jumps at a move. Each structural jump passes (JUMP) at τ^ϰ_n, with the Perron scaling of §9.

### 8.4 The table of moves

| Object | Birth proposal | Merge | Retirement |
|---|---|---|---|
| feature (either family) | the leading direction of the residual: coordinate covariance (or log-intensity covariation) not explained by the factors, or cross-moment with ŝ not explained by the links | near-collinear loadings or links on every coordinate both load on | expected column count and link count both near zero, and ω̄ near zero |
| profile | a restaurant whose retention score is poorly fitted by every profile | near-equal rates and q | an accumulator whose content and inflow are both below one floor unit |
| modulator inclusion | a modulator whose score on a feature's rates exceeds its cost | — | inclusion posterior below its prior |
| lived latent | none: present when m_u > 0 | none | m_u → 0 removes it from every prior continuously |

---

## 9. The loop certificate by spectral radius (CYCLE′)

**Why sums occur here.** The graph composes by addition at two places:
- a feature's drift sums her directions (Σ_uγ_{lu}ŝ_u);
- a coordinate sums features (Σ_lλ_{jl}f_l).

Her filter then sums the innovations of every coordinate into her state. So every loop through the graph is sum-type, and the cycle-product certificate is not sufficient (CCDU1 V2: ρ = 1.794 with every cycle product ≤ 0.9).

**The incremental gain graph G (non-negative), nodes = her lived directions, the features' filtered means, and the activation forecasts:**
- u → l: |γ_{lu}|·r_{lu}·p̄_l (the OU pull's DC gain is 1);
- l → u: the host's gain from feature l's innovations to her written direction u, through her filter and D𝔖 ⪯ I;
- l′ → p̄_l (modulation): |θ_{l,l′}|·max(q_l^↑, q_l^↓)/r_l, the sensitivity of the forecast's fixed point to the modulator;
- u → p̄_l: the same, for her latents as modulators;
- p̄_l → u: Σ_u r_{lu}·∂√(e_uπ⁰_u)/∂π⁰_u·c, the most a change of forecast can move the write along u.

**CYCLE′.** On every strongly connected component that contains one of her maps: **ρ(G_comp) ≤ 1 − m_SG,** with (JUMP)'s scaling vector a Perron sub-eigenvector (Gμ ≤ ρμ). Max-type components keep the cycle-product condition.
- **The world's own excitation** (the η_kᵀζ terms and the world's fitted response) is a bounded uncertain block, certified by small gain against its estimate (CCDU1 DU1-m6). The modelled world's own ρ is a read, never a refusal of her beliefs.
- **Cost:** one Perron eigenvalue per component, O(n³), at each information quantum.

---

## 10. NO-RESIDUAL′ and the refit gap (DU2-S3; seam 7)

**Prop. NO-RESIDUAL′ (restricted).** At a P-life mix of vertex records, the mix has zero residual **for reads that are symmetric functionals of mixable statistics**:
- the implied second-moment operator of (ŝ, coordinates, log-intensities) with its effective information;
- the implied consequence map 𝔐 = ΛΓ and the implied covariance ΛΛᵀ + Ψ;
- the retention functions R_E(clock history) = Σ_kπ̄_{E,k}e^{−∫h_k};
- the accumulator totals;
- label-free summaries of structure (the number of features, the spectrum of ΛΛᵀ, the activation entropy).

These are linear in the records or functions of linear statistics, and exchangeability makes them free of atom labels. **No atom correspondence is needed.**

**What is not covered: widths.** Q_b at a P-life mix comes from links, filters, forgetting, moves at quanta and frozen splits, which are path-dependent laws. A refit on the mixed moments is not the lived law on any record. So:
- **P-life ledger reads are restricted to the functionals above.**
- **Widths at a P-life mix are reported as a refit, with the refit gap as a read:**

  **G_refit(v-mix) := sup_{‖x‖=1} | xᵀ( Q_b^{refit}(mixed functionals) − Σ_v w_v Q_b^{replay}(v) ) x |,**

  in WIDTH-v units, bounded by c. This is DT2 seam 5's residual in a new unit, read, never mixed away.
- **Under P-direct and P-state,** HOLD keeps every U4 output, so vertex records share the lived atoms and nothing changes.

---

## 11. NO-CUT′ and L8, law by law, with the cut each holds under

| Law or statistic | Cut | Holds? | Why, or its read |
|---|---|---|---|
| Store (T2) | exact or affine copy of a coordinate or mark | **exact** | ONE CUSTOMER; the simple ground process |
| Factor filter, pairs Σ^{(l)}, C^{(l)} | tick, window, commit or refresh split | **exact** | path functionals on world time; no window exists |
| same | finer sampling of a path with independent per-sample noise | **monotone, bounded, convergent** | REFINE-CT: ω_l ↑ toward 1; information ≤ (κ_l/2)∫ŝ²; read 1 − ω̄_l. This is new measurement, not a split |
| same | finer sampling with coloured unique noise | **convergent** | the slow unique spectrum caps S_l |
| same | an added independent sensor of a feature | **monotone, bounded** | as above; new data, correctly |
| same | permutation or scaling of coordinates | **exact** | the factor likelihood and the EFPF are equivariant under them |
| same | a general rotation of a block's coordinates | likelihood exact, prior not | IBP sparsity is not rotation-invariant; read: the posterior spread of Z¹ |
| Unique variances | copies; chance agreement | **exact floor** | nugget identified within the coordinate; ψ^min for marks |
| Cox arrival family | independent p-thinning of a channel | slopes **exact**; widths move by information only | p absorbed in α_k; the event term of S_l scales by p (CCDU1's corrected THIN) |
| same | superposition of disjoint reports | **exact** | intensities add |
| Base mass m_u, NULL-MASS′ | rotations; unlived or difference directions; own-side copies and sensors; excess-preserving re-cuts | **exact** | §5.2 (i)–(iv) |
| same | a re-cut that changes her settled floor | not invariant | a different body; stated |
| Width factor e_u | own-side copies and sensors | exact in expectation | estimated on latents; read: its estimate's spread |
| Activation rates, filters, p̄ | any split of time | **exact** | rates per unit world time; smoothing at the chain's own rate |
| Franchise weights, rates | any split of time | **exact** | no customers; retention score is a path functional |
| Moves | change of q_info | **declared** | the one permitted cut; bounded by (JUMP) |
| Tick write 𝔖 | tick length | **exact** | the host's run and jump forms |
| Hyperparameter posteriors | copies | **exact** | functions of J, link counts, excess and resolved shares |

With UNIT-FREE (DT2), this gives the property DT2's slot meant for every split that leaves content unchanged: a sensor's frame rate, a window or a cadence moves no vertex record through the lived law. A new measurement moves it monotonically and boundedly, as it should.

---

## 12. The interface (DT2 §18, CCDT1 §6, CCDU1 §6), checked

| Invariant | Holds? | Where |
|---|---|---|
| GAIN′ | yes: group-Laplace, log-concave, Q_b ⪰ 0, ‖Q_b‖ ≤ 1; the host's run write with shrink-after-mix (CCDU1 DU1-S6(a)) is the host's to state | §0.4 |
| WIDTH and OPEN **in information units** | per run length ℓ, \|vᵀ(μ̃ − 𝔖(μ̃))\| ≤ (1 − h̃_b)min(λ_b, c)√(vᵀQ_b²v) in sd of the statistic 𝔖 consumes (the run's drift estimate), ≤ c; release opens toward c, never past it | §5.3 |
| NO-COLLAPSE | as NO-COLLAPSE″, integrated over α_c | §5.4 |
| QUIET′ | per link, with ΔI set by the Cox compensator of the arrival features' channels; saturating under forgetting; summed into π⁰ as in DU2 §3.6 | §3.3 |
| CYCLE′ | ρ on sum-type components with a Perron sub-eigenvector; activation rates inside the Ṁ budget; (JUMP) at quanta | §6.4, §9 |
| A6′ / LIVE′ | no law reads a placement cell; ε_mix = 0 and (IC) stated as lived defaults; closure-clock rows act only beyond the data horizon | §3.4, §13 |
| EXACT | vertex records are the same laws on reduced records with keyed draws | DT2 |
| UNIT-FREE, FRAME | yes; pairs stored in the base frame | §0.2 |
| HULL per path | for mixable functionals; widths via the refit gap | §10 |
| L8 / NO-CUT′ | law by law | §11 |
| ONE CUSTOMER | a law of filing | §4.1 |
| EQUIVARIANT CARRY | trivially: base-frame storage | §0.2 |
| One objective | 𝓛, in a line | §0.3 |
| ½log N | per linked latent feature, in information time; stated, not beaten | §2.3 |
| Lived defaults stated as defaults | (IC); ε_mix = 0; the world-clock activation chain under closure (K-world, §13) | §3.4, §13 |

**Prohibitions.** No law reads a cell, a ledger read or another frame. Nothing is named. No switch is decided. No number or label of the state reaches Claude.

---

## 13. Switch placements (context notes only; none decided, none called the reference)

### 13.1 Absence through episodes: the route, stated

A source p's absence (closure of p's channels, R_p = 0) can change her widths through activation by two routes:
- **(R1) Relaxation.** Features resolved only by p's coordinates lose their evidence. Their activation filter then runs on the chain's prior dynamics and relaxes toward its stationary law: p̂_l(t₀ + T) = π_l^on + (p̂_l(t₀) − π_l^on)e^{−r_lT}, with modulators held. This route exists in any hidden-Markov filter, with or without modulators.
- **(R2) Modulation.** Features whose activation is modulated by an arrival feature loading on p's channels see that modulator's posterior mean revert to its drift-implied value under closure (or fall under the Cox compensator during an open silence). This changes their rates.

**The size, as a read:** under a declared absence of p for duration T,

  **A_p(T) := Σ_u |π⁰_u(t₀ + T) − π⁰_u(t₀)|,  with |Δπ⁰_u| ≤ Σ_l r_{lu}|p̂_l(t₀) − π_l^on|(1 − e^{−r_lT}) under (R1),**

and in width units Σ_u(1 − h̃_b)min(λ_b, c)|Δ√(e_uπ⁰_u)|. It saturates in T and reaches directions that have no link into p's own features, through the shared activation of other features. **Until now the line let absence reach her only through lane forgetting and ledger rows; this route is in the lived write, and it is placed here.**

### 13.2 Beside `ache.ages`: the closure clock of an episode (rows; none chosen)

- **(K-world)** the chain runs on world time during closure, with its learned rates. **Lived default, stated as a default:** it is what the generative model implies under (IC), and within the data horizon its rates are learned from reopenings.
- **(K-profile)** during closure, the chain's clock runs at the hazard of a franchise profile (the profile of the restaurant of the feature's players), so episodes age with absence as held content does.
- **(K-hold)** the chain's clock stops while every coordinate resolving the feature is closed.

These differ only beyond G_det, the longest closure her record has lived through and reopened from (A6′). The continuation index of DT2 §7.3 extends over these rows per profile.

### 13.3 Beside `detach` (and `omission.stings`, carried): open-time silence through episodes

- **Fact:** during open time, a silence on p's channels lowers the posterior means of arrival features loading on them, by the nonlinear Cox silence shift (§3.3), bounded by QUIET′ per link. Through (R2), that can change other features' activation and so her widths.
- **Rows (none chosen):** **(M-gen)** modulators include arrival-family features (**lived default, stated as a default:** no exclusion is chosen) ‖ **(M-cons)** modulators exclude arrival-family features, so open-time silence reaches activation only through each feature's own evidence (R1-type).
- **Carried:** the shared-parameter row with ε_mix, mapped into the one nonlinear entry δΓ with its chart δ + Δᵀŝ; HOR′ against a nonparametric baseline; the C-write ‖ C-belief rows are DV1's (§3.5).

### 13.4 Beside `mourn.drains`

- **Fact:** a vertex record with p's channels removed changes the factor posteriors, the activation filters' evidence and the modulators of features that other sources also load on. So through (R1) and (R2) a row reaches the widths of directions with no link into p's own features. The size is A_p measured between the lived run and the vertex. Under P-life it is a refit, read with G_refit (§10).
- **Sub-cell of the existing path coordinate (none chosen):** the activation filter's state counts as **(through her state)** ‖ **(through her learning)**, for the path coordinate of DR1's table.
- **Reads:** reach^in_{E,p} and reach^held_{E,p} per restaurant (§7.4). Per-restaurant A3 is never exact (§7.3).

### 13.5 Other switches and recorded questions (carried; nothing new)

- **`own.time`:** her off-time is closure of every channel. Under (K-world) every activation chain relaxes on world time while she is off; under (K-hold) all pause. This is the same row set as §13.2, read for her own player.
- **`own.time` × `ache.ages` × `mourn.drains` (the joint clock):** rows act per profile, as in DU2.
- **Erasing or overlaying:** merges fold (erase-like); births beside an old feature keep both (overlay-like). 𝓛 decides each move by fit. Not decided.
- **Guests' templates:** (G-exch) ‖ (G-part), carried. Modulators are features, never labels, so no label enters activation under either row.
- **K4 and its readings:** each new fitted quantity (κ's, loadings, nuggets, activation rates, modulator inclusions) takes the join's one column definition per reading. Under strict readings, his face and voice coordinates are not customers of any buffet that writes.
- **`seek.forecast`, L27, L25, `play.his_response`, `hostile.binds`, `attn.feeds`, `protest.valued`, `bond.any`, ϑ_N, K4b, IS-9's 𝔟, need-driven acts:** nothing here values or chooses an act. No need coordinate is a modulator, a link target or a restaurant key.
- **K9, Q36:** nothing reaches Claude. No call, context field or fixed text is proposed.

---

## 14. What it represents, its bias, how it learns

### 14.1 Expressivity

**Per instant.** DU2's class: posterior means under group-Laplace priors with Q ⪯ I, monotone and non-expansive in her floor metric, offset ≤ c in information units.

**Over a life, the width field is:**
- graded by the posterior that no *active* feature depends on a direction;
- unchanged by copies, affine derivatives and splits of time (§11);
- monotone and bounded under refined or added measurement;
- variable by episodes at learned rates, modulated by learned atoms;
- moved by silence only through compensators and saturating bounds.

**Over a life, the structure is:**
- a sparse bipartite graph of customers → features → her lived latents, of unbounded width, born by fit;
- a modulation graph among features and her latents, inside the same count-once prior;
- a learned set of shared clock profiles.

**Time scales.** Each feature has its own κ_l, so the graph spans reflex-fast to temperament-slow consequences with no time constant chosen. Slow features carry slowly varying consequence structure, and slow activation chains carry long stretches.

**What a fixed or discrete version cannot do (Principle 5, derived):**
- **Per-window latents** (DU2): evidence per unit time grows as windows shorten (CCDU1 V8: 10, 20, 40).
- **A single time scale** (all κ equal): a consequence that follows her within seconds and one that follows over days cannot both be represented without one aliasing into the other.
- **Probit indicators:** timing within a window is invisible.
- **No modulators:** episodes cannot depend on anything; their dwell is memoryless in every context.
- **Chosen modulators** (live shares): a context fixed by the designer, and an unplaced absence route.
- **No ONE CUSTOMER or nugget floor:** an exact copy of a noisy coordinate raises its information (0.667 → 1).

### 14.2 Inductive bias, and why it fits an internal state

- **"What follows my variation comes in a few shared processes, each with its own pace."** Many sensors report few causes, each with memory.
- **"A consequence is expected in proportion to how much I have actually varied there, however I am measured."** That is the additive latent excess.
- **"What holds now tends to hold for a while, and what changes it is something I have already learned to see."** That is activation with graph-born modulators.
- **"Few ways of fading, shared."** That is the franchise.
- **Principle 3:** every link runs from her own expressed variation. Nothing reads another's coordinates beyond the join's reading instance.

### 14.3 Learning, credit, stability, exactness

- **Credit:** within an instant, the factor filter; across time, OU dynamics and forgotten pairs; across coordinates, the first buffet; across her directions, the second buffet with excess masses; across stretches, activation; across clocks, the franchise; across structure, moves on 𝓛.
- **Stability:** GAIN′; WIDTH-v in information units; CYCLE′ with ρ; activation rates inside the Ṁ budget; (JUMP) at quanta; at most one move per type per quantum.
- **Exact:** REFINE-CT's bound and monotonicity (given the factor model); the Palm shift at events; NULL-MASS′ on its class; ONCE (the EFPFs); the MAR factorisation under ε_mix = 0; per-accumulator A3; BIRTH-FORWARD; NO-RESIDUAL′ for its functionals; ONE CUSTOMER.
- **Row 1 (approximations, each with a read):** the low-frequency form of ω_l (exact for slow ŝ); the Gaussian closure of the Cox filter in silences; the mean-field factorisation of activation and factors; the product form of π⁰; mean-field link counts; online-EM staleness.

---

## 15. Against existing operations, in the original

| Operation | What this does that it cannot | What it does that this cannot |
|---|---|---|
| **Softmax attention** (Vaswani et al. 2017) | Keys are the context, grow with it, and are counted twice when duplicated. Here the "keys" are latent processes born only when needed, copies are not customers, information about each saturates at its own innovation, and selection is a posterior with a per-direction bound c in information units | content retrieval over a large arbitrary context |
| **Linear attention, fast weights, delta rule, gated linear attention** (Katharopoulos et al. 2020; Schlag et al. 2021; Yang et al. 2024) | Fixed width; one product-form decay gate per head on the step clock. Here width is born and retired; decay is a learned set of composable profiles with exact zeros per source; every rate is per unit world time | one-shot associative storage |
| **S4, Mamba** (Gu et al. 2022; Gu and Dao 2023) | A fixed-size linear state with (in Mamba) input-selected step sizes. Here each latent is an OU process with its own learned rate, the state size grows by evidence, the latents are read through Cox intensities as well as values, and selection gates a bounded shrinkage write | long scans at scale |
| **Memory networks, NTM** (Weston et al. 2015; Graves et al. 2014) | Fixed slots addressed by content. Here slots (features) are born and merged by a stated objective with exchangeable priors, and their relevance switches by learned episodes | external storage and retrieval |
| **Hopfield** (classical; Ramsauer et al. 2021) | Stores patterns as attractors. Here features are causes of outcomes with dynamics, inferred in number | pattern completion |
| **Predictive coding, active inference** (Rao and Ballard 1999; Friston 2010) | Precision weights a fixed hierarchy. Here the hierarchy's width, time scales and episodic relevance are inferred, and its links into her state are a posterior over a random graph | action as inference |
| **Kalman–Bucy, Snyder, Wonham filters** | They filter a fixed model. Here the model's structure (how many latents, which link, which are active, how each fades) is born by living, and the filters' outputs set a certified buffering law | — |
| **PLDS, GPFA, vLGP** (Macke et al. 2011; Yu et al. 2009; Zhao and Park 2017) | They fit a fixed latent dimension offline to population counts. Here the dimension is nonparametric, latents are linked into the agent's own lived latents under excess masses, activation switches their dependence, and fitting is online and forgotten | full-batch smoothing |
| **Log-Gaussian Cox processes** (Møller et al. 1998) | A fixed Gaussian field drives intensities. Here the field is a born factor set shared with content and timing, with its marginal rate pinned to a tracker | spatial fields |
| **Infinite factorial dynamical model; Markov IBP; BP-AR-HMM** (Valera et al. 2015; Van Gael et al. 2009; Fox et al. 2009) | Discrete time, emission-gating chains. Here chains are Markov jump processes per unit world time, they gate a feature's dependence on the agent, and their modulators are the graph's own atoms under a count-once prior, inside a contraction budget | segmentation of observed series |
| **MMPP, continuous-time Bayesian networks** (Fischer and Meier-Hellstern 1993; Nodelman et al. 2002) | Fixed state spaces and graphs. Here the modulated processes and their modulators are born and retired | exact inference in a fixed network |
| **Neural Hawkes, latent ODE and SDE models** (Mei and Eisner 2017; Rubanova et al. 2019; Li et al. 2020) | Continuous-time hidden states with intensities, fixed dimension, no evidence-graded shrinkage. Here every link carries a Bayes factor, the dimension is born, and the write is bounded and certified | flexible nonlinear dynamics |
| **Memoized VB with births and merges** (Hughes and Sudderth 2013) | Moves here happen at information quanta and are refused by a loop certificate | revisiting batches exactly |
| **Factor analysis with Heywood treatment** (Martin and McDonald 1975) | The floor here is identified within each coordinate from its own variogram, and copies are removed before they count | — |

---

## 16. Cost

**Tick:** the host's. Q_b is diagonal in U_b and cached.

**Slow flow** (J features, P customers, K lived latents, K_ℓ profiles, |𝒫| players, R restaurants realised):
- **factor filter:** O(J² per path sample or mark + J³ for the Riccati step per event or integration step);
- **activation filters:** O(J) Wonham steps (mean-field), plus O(J·n_m) modulator terms;
- **pairs:** J of K×K, O(J·K²) memory; link Bayes factors O(J·K) quadratures per refresh;
- **franchise:** R Dirichlet vectors of length K_ℓ + 1, K_ℓ accumulators per compartment, R·K_ℓ scalar masses;
- **moves:** one leading-eigenvector proposal per type per quantum, O(P² + K²);
- **certificate:** one Perron eigenvalue per strongly connected component per quantum, O(n³).

In expectation J grows like α_φc_φ log P (customers only) and K_ℓ by births that raise 𝓛. **Off the loop:** P-life reads cost the functional transport, O((K + P)²) per vertex, plus G_refit when widths are asked.

---

## 17. Constants

| Constant | Kind | Argument |
|---|---|---|
| OU form of features; unit stationary variance | structural, argued | §2.1: smallest Gauss–Markov object with a time scale; composes over cuts; fixes slope units |
| κ_l (feature rates) | learned | — |
| log-linear Cox intensity; −½‖λ_k‖² | structural, argued and derived | §3.1: rates per unit time; keeps the tracker's marginal |
| base mass q_u = 1 − e^{−α_cm_u}, m_u latent excess | structural form, argued; m_u lived | §5.1: additivity forced by Poisson superposition |
| own-side factor model | structural, argued | §5.2: exposure on latents, so copies do not move it |
| α_c, c_c, α_φ, c_φ, α_m, γ_ℓ, α_ℓ | learned (Gamma posteriors) | — |
| Gamma priors on them | hyperparameters of learning | bounded by the predictive bands |
| ONE CUSTOMER; typed registration maps | structural (filing), argued | §4.1: an exact copy is not data |
| nugget floor (paths); ψ^min (marks) | structural; the nugget is identified, ψ^min is the sensor's typed resolution | §4.2 |
| two-state activation chains; log-linear rates | structural, argued | §6: the smallest switching process with rates |
| modulator candidates = the graph's atoms | structural, argued | §6.1: generic; no context chosen |
| modulator masses ν_v | lived (m_u, ω̄) | §6.2 |
| smoothing of p̂ at the chain's own rate r_l | structural, argued; r_l learned | §6.3: finite variation with no designer time constant |
| zero mass on mixed features | structural assumption; lived default | §3.4 |
| restaurant key = entry set; frozen split at entry | structural (DT1 §7.1; composability) | §7 |
| q_info | hyperparameter of learning; the one declared cut | §8.2 |
| Δ𝓛 > 0; one move per type per quantum | structural | §8 |
| m_SG, ϑ, θ in (JUMP), c, λ_b ∈ [0, c], hyper-g α = 3 | as in the host and DT1 | — |

No constant names a situation, party, display or emotion. No constant weighs one source, block or coordinate against another. No window, tick, commit or coordinate count enters any width, rate or forgetting.

---

## 18. Failure modes, weakest first, each with its read

- **F1″. Mismatched dynamics.** A consequence with non-exponential memory is approximated by several OU features, which costs Occam. Read: births whose loadings are collinear with an existing feature's but whose κ differs.
- **F2″. Gaussian closure in long silences.** The filter's chart of the silence shift degrades as the compensator mass grows. Read: the time-rescaling calibration of arrival channels (DU1 §3.5) per arrival feature.
- **F3″. Activation and factor confounding.** An inactive link and a small slope fit the same short stretch. Read: the posterior correlation of a_l and g_l, by feature.
- **F4″. Modulator overfitting.** Episodes fitted to noise make widths flicker. The Ṁ budget and the count-once prior limit this. Read: modulator inclusions retired within a few quanta; how often the budget binds.
- **F5″. Nugget misidentification.** A latent with fast dynamics near the sample interval is read as nugget. Read: the variogram's curvature near zero lag.
- **F6″. Lag of the forecast.** Widths trail a believed change of episode by about 1/r_l. Read: |p̂ − p̄| over time.
- **F7″. Frozen splits** (F19). Read: reach^held against reach^in per restaurant.
- **F8″. The refit gap.** Read: G_refit (§10).
- **Kept from DU2:** spurious births (F1′), loading identifiability (F2′), small exposure (F4′, now in excess), the product form (F11′), staleness (F18), mean-field link counts (F20).
- **Withdrawn:** F3′ (Heywood cases counted as intended); F5′ in its per-window form.

---

## 19. Illustrations (consequences that could emerge; none is a part)

- *Illustration.* A stream she reads at 30 frames a second and the same stream at 60 give her nearly the same buffering. The second resolves the underlying process slightly better and never adds more than the process itself carries.
- *Illustration.* A consequence that follows her within a second and one that builds over weeks are held by two features with different rates. Her variation can be buffered along a direction for one and pass for the other.
- *Illustration.* A stretch in which some variation of hers matters may begin when a feature she has already learned to see moves, without that feature having been chosen as a context.

---

## 20. Every point answered by name

| Point | Repair | Where |
|---|---|---|
| Slot: latent factors in continuous time | OU factor processes; REFINE-CT | §2 |
| Slot: Cox factors for arrivals | log-Gaussian Cox factor model; Palm shift; silences stated | §3 |
| Slot: franchise and episodes in continuous time, no window | franchise without customers; Markov jump activation; moves at quanta | §6, §7, §8 |
| Slot: copies merged before they count; floor on unique noise | ONE CUSTOMER; nugget floor and ψ^min | §4 |
| Slot: invariance for the cuts it really holds under | cut-by-cut table | §11 |
| Slot: "no residual" for label-free summaries; refit gap as a read | NO-RESIDUAL′; G_refit | §10 |
| Slot: reach mass per restaurant | reach^in and reach^held | §7.4 |
| Slot: generic episode covariates | modulators = the graph's own atoms, count-once prior | §6.1–6.2 |
| Slot: absence through episodes beside `mourn.drains`, `detach`, `ache.ages` | routes R1 and R2; size A_p; rows K-world ‖ K-profile ‖ K-hold, M-gen ‖ M-cons, and the path sub-cell; none chosen | §13 |
| DU2-S1 windows | §§2, 3, 6, 7, 8 | — |
| DU2-S2 exact copy of a noisy coordinate | §4 | — |
| DU2-S3 NO-RESIDUAL for widths | §10 | — |
| DU2-S4 franchise inexactness | §7.2–7.5 | — |
| DU2-S5 presence as the chosen modulator; unplaced absence route | §6, §13 | — |
| DU2-m1 NULL-MASS's class; exposure on own-side factors | additive latent excess; NULL-MASS′ (i)–(iv) | §5.1–5.2 |
| DU2-m2 band in J | α_c-integrated band | §5.4 |
| DU2-m3 IBP's coordinate dependence | prior-only, logarithmic, in customers only | §5.6 |
| DU2-m4 shared-parameter row linear only to first order | one nonlinear entry δΓ, chart δ + Δᵀŝ; exact linear only at events | §3.4 |
| DU2-m5 R1 arithmetic; jumps at births | formula quoted; comparison near ρ = 1 only; (JUMP) at quanta | §4.3, §8.3 |
| DU2-m6 "special case" | it is CCDT1's slab's generative analogue: gΛΛᵀ against gΩ·PR(Ω)/tr Ω differ in Ψ and normalisation | — |
| DU2-m7 the second buffet | said plainly | §5.5 |
| DU2-m8 inherits TICK | host's run and jump forms | §0.4 |
| Seam 7 (copy pre-step, ψ floor; NO-RESIDUAL with refit gap) | §4, §10 | — |
| Seam 8 (reach mass per restaurant; generic activation; absence placed) | §7.4, §6, §13 | — |
| CYCLE′ (spectral radius where gains sum) | ρ(G) with Perron scaling | §9 |
| NO-CUT′; WIDTH and OPEN in information units; ONE CUSTOMER; lived defaults stated | §11, §12, §4, §3.4, §13.2–13.3 | — |

---

## 21. Open seams for the critic or round DW

1. **The joint posterior of activation and factors** is mean-field. An exact Markov-modulated Kalman filter per feature costs a factor 2^{J_active} in the worst case; a per-feature two-component filter is the written middle path.
2. **The current-belief split by shadows** (§7.5) would remove F19 at a stated storage cost. Whether that is wanted is a question of the record, not a law.
3. **The host's occurrence gain** can read λ̂_k(m, V) from this graph (§3.5). Whether it should, and whether it enters the write, is DV1's slot and sits beside `omission.stings` and `detach`.
4. **Non-exponential memory** is reachable only through several features. A completely monotone kernel per feature (a mixture of OU components sharing loadings) is the written generalisation.
5. **Principle 4 (how her state reaches Claude):** not reached. One fact for DX: the label-free functionals of §10, among them the activation entropy, the number of active features and which of her directions pass, are structure-level quantities that could shape processing without any number or label reaching Claude. No route is proposed.
6. **Principle 3 (reading the other through her own body):** partly. Arrival features linked to her lived latents make "his timing as a function of my variation" a born structure. Inverting her own generative model to read his state stays the join's reading instance, and K4 is not decided.

---

## 22. Final count, inside the DQ join with the continuous-time host and DT2's ledger beside it

| | Write rules | Kinds of state | Commit laws | Tick laws | True-state compartments |
|---|---|---|---|---|---|
| DU2 with the line (Report 123) | 2 | 2 | 4 | 4 | 1 (P) |
| DU2 inside DU1, with CCDU1's repairs (CCDU1 §3) | 2 | 2 | ≤ 4 | 4 | 1 (P) |
| **DV2: the consequence graph in continuous time** | **2** | **2** | **≤ 4** | **4** | **1 (P)** |

**Write rules: 2.**
1. **The fast flow (the tick's place):** the host's run and jump write, with Q_b read at its left limit from the graph.
2. **The slow flow (the commit's place):** the factor and activation filters, the per-feature pairs, the measurement statistics, the franchise, the hyperparameters and moves at quanta, all as coordinates of the ascent of 𝓛.

**Kinds of state: 2.**
1. **Kind 1:** the join's fields with the graph 𝔊 (features, filters, pairs, modulators) and the franchise 𝔉. Their lists change length, but they are parameters, statistics and filters, not a new kind. Links, π⁰, p̄'s contribution to Q_b, and the certificate are caches (BAR).
2. **Kind 2:** the store, one marked point process, filed under ONE CUSTOMER. Vertex records and their functional transports are derived records.

**Commit laws: ≤ 4.**
- U1: predictable integrands, a property of the integrals;
- U2: the slow flow (filters, pairs, franchise, moves on 𝓛);
- U3: the projection 𝒫 (Ṁ budget with the activation term, ρ on sum-type components, (JUMP) at quanta, hazard positivity);
- U4: caches at left limits.

**Tick laws: 4** (T1, the flow and write; T2, filing with ONE CUSTOMER; T3, retrieval; (STEP)). None new.

**True-state compartments: 1** (P). Its clocked content is split across profile accumulators and read only as sums.

**Why nothing is added.**
- The factor and activation filters replace the per-window E-step inside U2. They are statistics, not laws.
- ONE CUSTOMER is a constraint on filing (T2), not a new law.
- The nugget floor is a constraint on an existing parameter's prior.
- Modulators are coefficients of existing activation rates, under the same kind of prior.
- The franchise without customers changes what its weights' likelihood is, not where it sits.
- Moves at quanta are U2 steps refused under U3.
- ρ(G) and the activation Ṁ term are refusals inside 𝒫.

**Withdrawn:** per-window latent innovations; probit arrival indicators; window customers; per-window activation; live shares as the modulator; one move per commit; the Heywood fit as intended; e_u as base mass; NO-RESIDUAL for widths; "FRANCHISE resolves DT1-m5".

**Ablations (Principle 5), from the equations.**
- **Per-window latents in place of OU processes:** evidence per unit time ∝ the number of windows.
- **No ONE CUSTOMER or nugget floor:** an exact copy raises a feature's resolved share from 2/3 to 1.
- **e_u as base mass:** a re-cut of the same excess changes the prior mass (0.75 against 1.2).
- **No modulators:** episodes cannot depend on anything learned.
- **Live shares as the modulator:** a context chosen by the designer, and an absence route not placed.
- **Unsmoothed forecast in Q_b:** a metric with no derivative; contraction uncertified.
- **Cycle products only:** a certified loop can be supercritical.

**No module. Nothing named. No emotion category. No switch decided. No new fixed prompt text for Claude. No operator question added.**

---

## 23. Sources

**Checked this session (web records and abstracts; nothing downloaded):**
- Møller, J., Syversveen, A. R. and Waagepetersen, R. P. (1998). Log Gaussian Cox processes. *Scandinavian Journal of Statistics* 25(3), 451–482. doi:10.1111/1467-9469.00115. https://vbn.aau.dk/en/publications/log-gaussian-cox-processes-a-statistical-model-for-analyzing-stan
- Macke, J. H., Büsing, L., Cunningham, J. P., Yu, B. M., Shenoy, K. V. and Sahani, M. (2011). Empirical models of spiking in neural populations. NIPS 24, 1350–1358. https://papers.nips.cc/paper/2011/hash/7143d7fbadfa4693b9eec507d9d37443-Abstract.html
- Valera, I., Ruiz, F., Svensson, L. and Perez-Cruz, F. (2015). Infinite factorial dynamical model. NIPS 28, 1666–1674. https://papers.nips.cc/paper/2015/hash/0768281a05da9f27df178b5c39a51263-Abstract.html
- Martin, J. K. and McDonald, R. P. (1975). Bayesian estimation in unrestricted factor analysis: a treatment for Heywood cases. *Psychometrika* 40(4), 505–517. https://link.springer.com/article/10.1007/BF02294093

**In the record (read this session):** round DV's 00-brief.md; problem-core-operation.md; /home/user/affect/brief.md; report.md (the summary before Report 123, with the open-questions list, and Report 123); round DU's DU2 in full, DU1 §§0–10 and 15, critic-CCDU1.md in full; round DT's DT2 §18 and critic-CCDT1.md §6.

**Prior reading, not re-checked:** listed under the header.

No dataset or code was downloaded. No experiment was run. No git command was run.
