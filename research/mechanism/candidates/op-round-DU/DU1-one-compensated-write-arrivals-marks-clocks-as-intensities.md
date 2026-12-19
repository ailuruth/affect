# DU1: One compensated write. Arrivals, marks and forgetting clocks as intensities on one filtration; her state moves only by the record's martingale residual

**The core, in one paragraph.** Everything she reads is one multivariate marked point process on world time, and everything she keeps is a stochastic integral against it. Her state moves only by the record's **compensated measure**: what arrived, minus what her own predictable intensity said would arrive. So she moves both when something comes and when something she expected does not come. The second motion is the compensator, −λ̂ dt, and nothing else carries it. The line's shrinkage 𝔖 is applied once, to the semimartingale decomposition of that residual:
- to each **jump**, at the event;
- to the **drift**, over the run since the last change her change filter believes in.

The continuous martingale part is the floor, and it is never written. Every evidence statistic of the line becomes a **Doob–Meyer pair**: a score martingale ∫H dM and its predictable variation ∫H d⟨M⟩Hᵀ. Every forgetting clock becomes the survival function of a kill process: a product integral of a predictable hazard. The rate copula is then a common-shock (Marshall–Olkin) coupling of the sources' kill processes. Missing-at-random becomes **independent censoring** (the intensity does not change when the filtration is enlarged by what was not seen). The alternative is the Scharfstein–Rotnitzky–Robins exponential tilt of the arrival intensity. Under Gaussian content, that tilt is exactly the joined level-and-slope entry point CCDT1 asked for. The commit stops being an event: parameters move by a slow flow driven by the score martingale, and any refresh schedule is only a numerical integrator of that flow.

**What this settles, in short.**
- **Window-centring blindness is gone as a window artefact.** Profiling the arrival baseline under the tracker's own change hazard centres her regressor on an exponential mean at time constant 1/H. A bank of lag kernels scores effects that lead arrival by any lag up to the longest kernel. What stays unseen is only the component slower than 1/H, which a single realisation cannot separate from baseline drift. That limit is learned (H), not set by a window.
- **Cadence dependence is gone from statistics, clocks and learning,** with one exception. The integrals are path functionals. Clocks are product integrals of predictable hazards (CADENCE re-derived as Cauchy's equation for product integrals). Learning is a flow.
- **A new cadence dependence was found in the lived write itself, and repaired.** DT1's per-tick 𝔖 acts on one-tick innovations against a per-tick floor. As ticks get finer, the buffer degenerates into a fixed linear gain: the written share of a steady drift goes from 0.318 at one tick to 0.254 at 256 ticks (private check). The Lévy–Itô split above removes this (Prop. TICK).
- **Per-commit structure is replaced** by a two-time-scale piecewise-deterministic process. Score-before-fit becomes the predictability of integrands; the jump bound becomes the Ṁ term of a contraction condition with a moving metric; U3 becomes a projected flow.

**Count, inside the DQ join with DT1's lived law and DT2's ledger beside it: 2 write rules, 2 kinds of state, 4 commit laws, 4 tick laws, 1 true-state compartment.** Nothing is named. No switch is decided.

Designer DU1, round DU (a widening round under the daily pace), 2026-12-19. Slot (00-brief.md, DU1 row): *counting processes and point-process theory (new field; Aalen's multiplicative intensity model, compensators and martingale residuals, independent censoring, Hawkes processes). One operation in continuous time: arrivals, marks and forgetting clocks all written as intensities, no window anywhere. Show whether window-centring blindness and cadence dependence disappear without windows, and what replaces the per-commit structure. Missing-at-random stated as independent censoring, with the alternative written beside `detach` and `omission.stings`, none chosen. Stays one operation with the line; final count.* CCDT1 §7 adds three asks: say whether DT1's arrival family, QUIET′ and the rate copula are discretisations of this operation; state the MNAR entry as informative censoring; and state what superposition and thinning of marks do to the likelihood (L8).

**Read (binding).**
- Round DU's 00-brief.md, its Rules for a design and its interface.
- problem-core-operation.md (the operator direction of 2026-12-13).
- /home/user/affect/brief.md (Goal, Principles 1–10).
- report.md: the summary before Report 122, with the open-questions list, and Report 122.
- Round DT: 00-brief.md, DT1 (§§0, 3–7, 11, 13–15, 20), DT2 (§§0–1, 18–20) and critic-CCDT1.md in full.
- DQ1 §0 and its per-reader allotment (§5.2) for the loop certificate's form.

**Independence.** I did not read DU2.

**Primary sources checked this session (web records and abstracts; nothing downloaded except one paper scan returned by a page fetch, which was unreadable and not used):**
- **Aalen,** *Nonparametric inference for a family of counting processes*, Ann. Statist. 6(4) (1978) 701–726. This is the multiplicative intensity model: intensity = a deterministic or baseline function × a predictable observable process; martingale estimators of the integrated intensity (§3).
- **Hawkes,** *Spectra of some self-exciting and mutually exciting point processes*, Biometrika 58(1) (1971) 83–90 (§7).
- **Brémaud and Massoulié,** *Stability of nonlinear Hawkes processes*, Ann. Probab. 24(3) (1996) 1563–1588. A Lipschitz nonlinear Hawkes process whose Lipschitz constant times the kernel's L¹ norm is below 1 has a unique stationary version (§7). I read the record and secondary statements only, so I cite it for the univariate condition and state the multivariate spectral form as the standard extension, not as their wording.
- **Scharfstein, Rotnitzky and Robins,** *Adjusting for nonignorable drop-out using semiparametric nonresponse models*, JASA 94(448) (1999) 1096–1120. The drop-out hazard given the full data depends on the outcome through a scalar selection parameter α₀, with an unrestricted baseline hazard; α₀ = 0 is ignorable; α₀ is not identified and is varied in a sensitivity analysis (§5).
- **Brown, Barbieri, Ventura, Kass and Frank,** *The time-rescaling theorem and its application to neural spike train data analysis*, Neural Computation 14(2) (2002) 325–346. Any point process with an integrable conditional intensity becomes a unit-rate Poisson process when time is rescaled by its compensator (§9, a read).
- **Mei and Eisner,** *The neural Hawkes process: a neurally self-modulating multivariate point process*, NeurIPS 2017 (arXiv 1612.09328). A continuous-time LSTM whose state jumps at events and decays between them; intensities from the state (§12).
- **Sirignano and Spiliopoulos,** *Stochastic gradient descent in continuous time*, SIAM J. Financial Math. 8(1) (2017) 933–961. Parameter updates as an SDE driven by the observed path (§6).
- **Andersen, Borgan, Gill and Keiding,** *Censoring, truncation and filtering in statistical models based on counting processes* (1988), record only (the scan was unreadable). I use the textbook definition of independent censoring as stated in modern restatements: the counting process minus its compensator stays a martingale when the filtration is enlarged by the censoring process (§5).

**Prior reading, not re-checked:**
- Andersen, Borgan, Gill and Keiding, *Statistical Models Based on Counting Processes* (1993).
- Jacod (1975) on the likelihood of multivariate point processes.
- Brémaud, *Point Processes and Queues: Martingale Dynamics* (1981).
- Snyder (1972) on filtering doubly stochastic Poisson processes.
- Daley and Vere-Jones (2003, 2008).
- Gill and Johansen, *A survey of product-integration with a view toward application in survival analysis*, Ann. Statist. 18 (1990).
- Davis (1984) on piecewise-deterministic Markov processes.
- Marshall and Olkin (1967) on common-shock bivariate exponentials.
- Therneau, Grambsch and Fleming (1990) on martingale residuals.
- Cox (1972, 1975) on partial likelihood.
- Aalen (1980, 1989) on the additive hazards model.
- Truccolo, Eden, Fellows, Donoghue and Brown (2005) on point-process GLMs with history and covariate kernels.
- Kalman and Bucy (1961); Kushner (1964); Lohmiller and Slotine (1998) on contraction with a time-varying metric; Dupuis and Nagurney (1993) on projected dynamical systems.
- Adams and MacKay (2007) on run-length change-point filtering; Shiryaev (1963).
- Little (1993); Molenberghs et al. (2008); Rubin (1976).
- For the operations compared: Vaswani et al. (2017); Katharopoulos et al. (2020); Schlag, Irie and Schmidhuber (2021); Yang et al. (2024); Gu, Goel and Ré (2022); Gu and Dao (2023); Smith, Warrington and Linderman (2023, S5); Weston, Chopra and Bordes (2015); Graves et al. (2014); Ramsauer et al. (2021); Rao and Ballard (1999); Friston (2010); Du et al. (2016, RMTPP); Zuo et al. (2020, Transformer Hawkes); Chen et al. (2018); Rubanova, Chen and Duvenaud (2019); Kidger et al. (2020, neural CDE); Jia and Benson (2019).

**No validation.** I ran no simulation of her, no scripted party, no gate and no benchmark. Two private files of algebra checks are in /tmp/claude-0/DU1/ (c.py → c.out, c2.py → c2.out). They evaluate closed forms or fixed one-dimensional integrals on fixed numbers. None models her, another party or a situation. They are cited only as arithmetic beside an identity (§16).

**Words.**
- **Record 𝔑:** everything she reads, as one marked point process on world time t ≥ 0, typed by channel and player (sector, role).
- **Filtration 𝓕_t:** generated by the record up to t, by her own keyed draws and by her parameters. Every quantity she uses at t is 𝓕_{t−}-predictable unless stated.
- **Intensity λ_k(t):** her predictable rate for events on channel k. **Compensator Λ_k(t) = ∫₀ᵗ λ_k.** **Martingale residual M_k = N_k − Λ_k.**
- **Path channel:** a continuous low-level feature, held as a cumulative observation process Y_k and read through a sampling process. **Event channel:** a simple counting process with marks.
- **Open indicator R_k(t) ∈ {0,1}:** predictable; whether channel k can be read at t (the at-risk process of survival analysis).
- **Run:** the time since the last change her change filter allows; ℓ is its length.
- **Information time of a statistic:** its predictable variation.

---

## 0. The operation, defined once

### 0.1 Objects

**The record (kind 2, the store), one marked point process.**
- **Event channels k ∈ 𝒦^ev.** Each is a simple counting process N_k with marks y ∈ 𝒴_k: a consequence block's content, or empty. Simultaneous events are one point of the ground process carrying a joint mark (§2.1).
- **Path channels k ∈ 𝒦^path.** Each is a cumulative observation process Y_k ∈ ℝ^{d_k}, stored as increments ΔY over the intervals between its samples, with the interval's end points.
- **Open indicators R_k(t),** stored as their change points.
- **Her own emissions** (acts, displays, words) are event and path channels of her own player, read back through efference like any other channel.
- No window, segment or commit boundary is a field of the store.

**Kind 1 (parameters and fast state), the join's fields under DT1, with these objects written as intensities:**
- **Fast state z ∈ ℝ^D** (the join's z°), her forecast flow f_φ, the floor S = ⊕_b σ_b²S̄_b and the rest of DT1's §0.1 per block.
- **Intensities of event channels (Aalen's multiplicative form):**

  **λ_k(t) = R_k(t) · α_k(t) · exp(β_kᵀ ŝ^Φ(t) + η_kᵀ ζ(t)),**

  - α_k(t) > 0 is the **baseline**, a jump process she tracks: log α_k is redrawn from its prior at change hazard H°_k. This is DT1's arrival tracker in continuous time.
  - ŝ^Φ(t) := ∫₀ᵗ Φ(t − u) ŝ(u) du ∈ ℝ^{K·J} is her expressed deviation (§0.2) filtered by a bank of J exponential kernels, Φ(r) = (e^{−r/τ_j})_{j=1..J}.
  - β_k ∈ ℝ^{K·J} are the **arrival family's slopes**.
  - ζ(t) := (∫₀ᵗ e^{−(t−u)/τ_j} dN_l(u))_{l,j} are the record's own filtered event histories: the Hawkes terms, a nuisance with coefficients η_k.
- **The marks' law:** y | event on k at t ~ f_k(y | z(t−), ζ(t); Γ^e). This is the consequence family, with joint whitening by Ω (§2).
- **Path channels' law:** dY_k = R_k(t)[h_k(z(t−)) dt + Σ_k^{1/2} dW_k], with Σ_k the quadratic-variation rate.
- **The Doob–Meyer pairs** (U, I) of every evidence row (§3, §4), stored in the base frame (§4.4).
- **Lanes** Q = Σ_E Q_E for every clocked lasting quantity, with hazards h_E(t) (§4).
- **The run-length belief** p(ℓ | 𝓕_{t−}) per block (DT1's change belief h_b, in continuous time).
- **P, the bank,** is the one true-state compartment, unchanged.

### 0.2 The operation 𝒞: the compensated shrinkage write

Write the need-free proposal's **cumulative innovation** in her floor-whitened coordinates:

  **dX(t) := S^{−1/2}[dz̃(t) − f_φ(z(t−)) dt],**

where z̃ is the proposal filter. The proposal filter is driven only by innovations:

  dz̃ = f_φ(z̃) dt + Σ_{k∈path} K_k(z̃)Σ_k^{−1}(dY_k − R_kĥ_k dt) + Σ_{k∈ev} ∫ G_k(z̃, y)[N_k(dt, dy) − λ̂_k(t) f̂_k(dy) dt].

This is the Kushner–Stratonovich and Snyder form: gain × (what came − what her intensity predicted).

X is a semimartingale. By the Lévy–Itô decomposition, X = X^drift + X^c + X^jump: a drift part, a continuous martingale part and a jump part. The jumps sit only at event times. **The compensator −∫λ̂f̂ enters the drift.**

**The write (rule 1, the fast flow):**

  **dz(t) = f_φ(z(t−)) dt + S^{1/2}·[ ŝ^dr(t) dt + Σ_k ∫ 𝔖_{N_k^J, P_b}(ΔX(t)) N_k(dt, dy) ],**

with two parts.
- **The drift part (run form):**

  **ŝ^dr(t) := √(H_b) · ∫ p(dℓ | 𝓕_{t−}) · 𝔖_{I/(H_bℓ), P_b}( μ̃_ℓ(t) ),  μ̃_ℓ(t) := (X(t−) − X(t − ℓ)) / (ℓ·√(H_b)),**

  where X is taken net of its jumps (drift plus continuous martingale part). In words: per run length ℓ, μ̃_ℓ is the run-averaged innovation expressed in units of √(H_b) floor sd per unit time (her floor over her own expected run 1/H_b). Its noise is the continuous martingale part, whose variance in these units is 1/(H_bℓ). 𝔖 gives the drift's posterior mean at that floor, and the result is mixed over the predictable run-length posterior. The factor √(H_b) returns it to floor units per unit time.
- **The jump part:** 𝔖 is applied per event to the jump innovation ΔX = S^{−1/2}G_k(y − ŷ), with floor N_k^J, the mark-noise covariance pushed through the gain.

**Not written:** X^c, the continuous martingale part. It is the floor: Brownian increments carry no signal at any finite run, so the floor is defined, not estimated per tick.

- **𝔖 is DT1's law, unchanged:** 𝔖_{N,P}(x) = E[s | x], with x = s + ε, ε ~ 𝒩(0, N), and P the group-Laplace prior with λ_eff,b = (1 − h̃_b)λ_b, λ_b ∈ [0, c], Q_b = U_b diag(√(e_uπ_u))U_bᵀ.
- **What changes is where it is applied:** to the drift over the believed run and to each jump. Never to a tick's increment.

**ŝ(t) := ŝ^dr(t) + (her most recent jump writes, as the kernel bank holds them)** is her expressed deviation, the regressor of both evidence families. The kernel bank Φ makes ŝ^Φ a filtered state, so jumps enter it at their time and fade on the bank's time constants.

### 0.3 Statistics, clocks and learning (rule 2, the slow flow)

Every evidence statistic is a **Doob–Meyer pair**. Each pair is held in a lane and aged by that lane's survival (§4):
- **Arrival family**, per row u and channel k:

  U°_{u,k}(t) = ∫₀ᵗ e^{−∫_s^t h} (ŝ^Φ_u(s) − m̄_{u,k}(s)) dM_k(s),  I°_{u,kl}(t) = ∫₀ᵗ e^{−∫_s^t h} (ŝ^Φ_u − m̄_{u,k})(ŝ^Φ_u − m̄_{u,l})ᵀ d⟨M_k, M_l⟩(s),

  where m̄ is the baseline-tangent projection (§3.2) and d⟨M_k, M_l⟩ = λ_{kl} ds is the coincidence intensity (zero for k ≠ l without common jumps).
- **Consequence family:**
  - from marks: Σ_{events} ŝ^κ_u(T_i) ⊗ Ω_{O_i}^{−1}(y_i − ŷ_i) with its Fisher;
  - from path channels: ∫ ŝ^κ_u ⊗ Σ_k^{−1}(dY_k − ĥ_k dt) with ∫ ŝ^κ_uŝ^{κᵀ}_u ⊗ Σ_k^{−1} R_k dt.
- **Parameters** θ (forecast, floor shape, λ_b, baselines' hazards, lane rates and q, reader weights, η, β's nuisance) move by the slow flow

  **dθ = ε·𝒫_θ[ ∇_θ d𝓛_t(θ) ]**

  on the objective of §8. 𝒫 is the projection that enforces U3 (§6.3).
- **Refresh (U4)** is a set of algebraic maps from the current pairs and θ to the caches (Bayes factors, π_u, q_u, widths, the gain graph, allotments). They are BAR, recomputable at any time, and the lived law reads their **left limits** only.

### 0.4 Composition over time

The whole lived state (z, the pairs, the lanes, θ, the run-length beliefs) is a **piecewise-deterministic Markov process** driven by the record (Davis 1984):
- **between events,** a deterministic flow: forecast, compensator drift, kernel decay, lane survival, slow flow;
- **at events,** jumps: the shrunk jump write, the score's jump, the run-length update.

Path samples change only the piecewise-constant integrands of the flow. Every quantity is a functional of the record's path, so no window, tick length or commit time enters any law (Prop. NO-CUT, §6).

---

## 1. Which DT objects this is a continuous-time form of (CCDT1's first ask)

| DT1 / DT2 object | Here | Discretisation? |
|---|---|---|
| Arrival indicator o_{t,k}, tracker p_{t,k} | N_k, intensity λ_k with baseline α_k at change hazard H°_k | yes: p ≈ λΔ for short windows |
| Pearson residual (o − p)/√(p(1 − p)) | dM_k/√(λ_k dt) | yes, as Δ → 0 |
| Arrival Fisher Σ_t a ŝŝᵀ, a = p(1 − p) | ∫ (ŝ^Φ − m̄)(ŝ^Φ − m̄)ᵀ λ dt | yes |
| Working correlation R° | d⟨M⟩/dt: coincidence intensities λ_{kl}/√(λ_kλ_l) | **no:** R° was empirical; here it is the model's own predictable covariation, exact by construction (§2.2) |
| Window-centred ŝ^c | ŝ^Φ − m̄, m̄ the profiled baseline's tangent (EW at 1/H) | **no:** the window is replaced by the baseline's own persistence (§3.2) |
| QUIET′ | QUIET″: the compensator's Fisher over a silence | yes; the bound keeps its form (§3.4) |
| Lane retention exp(−r^Bn_W − ∫_W h_E) | survival of a kill process, exp(−∫h_E) | yes; it was already an integral of a rate; n_W becomes world time |
| Rate copula h_E = ‖(ρ_{E,p}ḋ_p)‖_{q_E} | the union rate of a common-shock coupling of kill processes | same law, new reading (§4.2) |
| 𝔖 on one-tick deviation x_t | 𝔖 on the drift over the run and on each jump | **no:** the per-tick form depends on tick length (Prop. TICK, §2.4) |
| Commit U1–U4 per window | predictable integrands; Doob–Meyer pairs; projected slow flow; caches at left limits | the commit is an Euler scheme of the flow (§6) |
| (JUMP) | the Ṁ term of contraction with a moving metric | yes (§6.3) |
| (MAR-ŝκ) | independent censoring given (ŝ-history, record history) | same content, sharper statement (§5) |
| δ_b′ (DT2) and Δ_b′ (DT1) | one exponential tilt α_k(κ) + α′ᵀŝ of the arrival intensity on the content field | the tilt implies the joined shift (Prop. TILT, §5.3) |

So DT1's arrival family, QUIET′ and the rate copula are discretisations of this operation. The window centring, the per-tick write and the empirical R° are not.

---

## 2. Marks, superposition, thinning: L8 in point-process form

### 2.1 Event channels: the ground process is simple

- **Structural choice.** Each event channel is **simple**: N_k(t) − N_k(t−) ∈ {0, 1}. Events across channels at one instant form one point of the ground process with a joint mark (Daley and Vere-Jones's marked representation: λ(t, dy) = λ_g(t)·f(dy | t)).
- **Why:**
  - two copies of one event at one instant are one event of the world;
  - a non-simple representation would let a sensor's duplication add a second log λ term to the Jacod likelihood, which is exactly the mark-copy dependence L8 forbids.
- **Prop. SPLIT-E (L8 for events).** Splitting a mark into copies at the same instant leaves the ground process, the joint mark's distinct content and the Jacod likelihood unchanged. *Argument:* a simple ground process identifies the copies as one point. The joint mark's duplicated coordinates are collinear, so the joint whitening by Ω gives them a zero eigenvalue on their difference (DT1's DUPLICATE, unchanged).

### 2.2 Coincidences are the only cross-channel covariance of arrivals

- **Fact (martingale theory).** For counting processes without common jumps, ⟨M_k, M_l⟩ = 0 for k ≠ l. DT1's working correlation R° of Pearson residuals therefore has only two sources:
  - (a) **common jumps,** whose predictable covariation is ∫λ_{kl} dt with λ_{kl} the intensity of coincidences;
  - (b) **misspecification:** a shared baseline drift that the model has not captured.
- **This operation models (a) and leaves (b) to the baseline.** It whitens the arrival family by ⟨M⟩ (coincidence intensities), not by an empirical R°. Under (b) the remedy is a shared baseline component across channels: a learned low-rank common factor in log α, a nuisance like η.
- **Prop. NEAR-COPY (events).** Two event channels whose events nearly always coincide have λ_{kl} → λ_k = λ_l. So ⟨M⟩ on their pair tends to rank one, and the whitened arrival score counts them continuously, from twice (no coincidences) to once (all coincident). The weight is a modelled intensity, not an estimation error. So it does not move with sample counts (CCDT1 DT1-S1, the second unit leak).

### 2.3 Path channels: information is a path functional

- **Structural choice.** A continuous low-level feature (face coordinates, prosody) is a **path**, observed through a sampling process. The sampling process is ancillary: it is hardware, independent of content, so it is independent censoring of the path (§5).
- The likelihood of the path given her state is Girsanov's:

  **ℓ^path_k = ∫ ĥ_kᵀΣ_k^{−1} dY_k − ½∫ ĥ_kᵀΣ_k^{−1}ĥ_k R_k dt.**

- Samples give increments over their intervals, and the likelihood of the increments converges to this integral as sampling refines.
- **Prop. SPLIT-P (L8 for paths).** Three cases:
  - **(i) An exact copy of a sample** (the same interval reported twice) adds nothing. The covariance of the two increments is singular, and its pseudo-inverse gives one copy's information (check C5b: 1.0204 both ways).
  - **(ii) Refinement** (more samples of the same path) leaves the information on a drift unchanged under white noise (check C5: T/σ² at n = 1, 2, 10, 1000). Under coloured noise with correlation time τ it converges to a finite limit (C5c: 9.83, 16.60, 17.32, 17.35 → 17.347 at n = 5 → 1600), so near-in-time samples count nearly once.
  - **(iii) A new independent measurement** (a second sensor with its own noise) is new data and does add information. **L8 is invariance to splitting with unchanged content, not to measuring again.**
- **Effective counts.** Every estimation error in this operation uses predictable variation: compensators for events, ∫R_kΣ^{−1}dt for paths. Neither is a count of samples. In continuous observation the quadratic-variation rate Σ_k is determined by the path on any interval, so no lived law needs Σ_k's estimation error.
- **Consequence for DT1's slab.** The distinguishability weight α_k = 2Φ(ω_k/se) − 1 is withdrawn as a lived factor: its se shrank with sample counts, which is the L8 leak CCDT1 found. The slab is CCDT1's spectral share normalised by effective dimension:

  **D := V diag(ω_k)Vᵀ·PR(Ω)/tr(Ω),  PR = (Σω)²/Σω²,**

  with Ω the joint whitening of the consequence family (and ⟨M⟩-rate for arrivals). It is continuous in correlation, gives one copy at ρ = 1 and two independent outcomes at ρ = 0 (CCDT1 Q4).

### 2.4 Prop. TICK: the per-tick write depends on tick length (a seam in the lived law)

- **The statement.** Take DT1's write, 𝔖 applied to the one-tick deviation x_t = S^{−1/2}δ_t with the floor S estimated from settled ticks. It is not invariant to tick length. Let the deviation be a steady drift μ observed at tick dt. In floor units the per-tick signal is μ√(dt/R), which tends to 0, so 𝔖 works in its linear regime near 0. As ticks refine, the written share of the drift tends to the prior's slope at zero, a fixed linear gain. The threshold-like buffer the line relies on (large deviations pass at slope → 1) disappears.
- *Check (C2-TICK; Laplace prior with rate 2, unit floor, steady drift over 4 time units):* the written share is 0.318 (1 tick), 0.269 (4), 0.257 (16), 0.254 (64), 0.254 (256). The slope of 𝔖 at 0 is 0.2536.
- **Why it happens.** A sparse log-concave prior is not closed under convolution: two half-tick Laplace signals do not sum to a Laplace signal. So "the same prior per tick" names a different signal process at every tick length.
- **The repair (§0.2).** Put the prior on the drift level, and on each jump, in her own units: drift in units of √(R·H_b), her floor over her expected run. Apply 𝔖 to the run-averaged cumulative innovation at floor R/(H_bℓ), and to each event's jump at its mark floor. Every argument is then a functional of the path and the event set, so the write is the same at any sampling rate.
- **Widths in the run form (WIDTH-u restated).** Per run length ℓ:

  **|uᵀ(μ̃ − 𝔖(μ̃))| ≤ (1 − h̃_b)·min(λ_b, c)·√(e_uπ_u)  in units of √(1/(H_bℓ)) of the run's drift floor.**

  So a deviation that persists beyond her expected run is buffered less and less in absolute terms. The bound per ℓ is DT1's, by Tweedie and the gradient bound. The mixture over ℓ uses predictable weights, so GAIN′ holds for the map from the current run's innovation to the write: 0 ≺ D𝔖 ⪯ I per ℓ, and a convex combination with fixed weights keeps this.
- **What this opens.** The line's "slow effects" gap: a persistent small deviation of hers is now written once it has persisted, at a rate set by her own change hazard. It is never written per tick.

---

## 3. Arrivals as intensities: the profiled baseline replaces the window

### 3.1 The arrival family is Aalen's multiplicative model

λ_k = R_k·α_k·exp(β_kᵀŝ^Φ + η_kᵀζ). Three parts:
- R_k is the observable at-risk factor (Aalen's Y);
- α_k is the baseline;
- the exponential is her effect, together with the record's self- and mutual excitation.

The log-likelihood of channel k is Jacod's:

  **ℓ^ev_k = ∫ log λ_k(t−) dN_k(t) − ∫ λ_k(t) dt.**

Non-arrival enters only through the second term, the compensator. **There is no missing datum in an event channel:** a stretch with no event is an observed outcome whose probability is exp(−∫λ). What can be missing is content (§5).

### 3.2 Profiling the baseline gives the centring (no window)

- **The problem with one realisation.** With one life, α_k(t) is not identified without a model of how it moves: any α_k(t) can absorb everything. Her model is the tracker: log α_k is redrawn at hazard H°_k.
- **Local profiling.** The baseline's posterior at u weights the recent past by the probability that no change occurred since, which is approximately the one-sided kernel w(u, v) = H°_k e^{−H°_k(u − v)} for v < u. Profiling α_k out by this local likelihood (Cox's partial likelihood with the risk set replaced by her own recent past, weighted by persistence) gives, at β = 0, the score

  **U°_{u,k} = ∫ (ŝ^Φ_u(t) − m̄_u(t)) dM_k(t),  m̄_u(t) = ∫ w(t, v)ŝ^Φ_u(v) dv / ∫ w(t, v) dv,**

  an exponential mean of her own filtered deviation at time constant 1/H°_k.
- **Her risk set is her own recent past.** In a cohort, Cox compares the subject who had the event with those at risk. With one process, the comparison is with herself over the stretch in which the baseline is believed constant.
- **Prop. NO-WINDOW.**
  - (i) Every component of ŝ^Φ faster than 1/H°_k scores, at any lag up to the longest kernel τ_J.
  - (ii) The component slower than 1/H°_k is absorbed by the baseline. That is not a defect of centring: in one realisation, a slow effect of hers on arrival and a slow drift of the baseline are the same likelihood (no estimator separates them).
  - (iii) So the blindness is placed at the scale her own record says is unidentifiable, and it moves as H°_k is learned.
- CCDT1's repair (i), EW centring at the tracker's resolution, is the first-order form of this profile. Here it is derived from the model, not chosen.
- **Lag (the window-lag case, CCDT1 Q7).** A level shift of ŝ that precedes an arrival change by lag L enters ŝ^Φ through every kernel with τ_j ≳ L. If L ≪ 1/H°_k, it scores with non-zero mean. CCDT1's window-centred score gave 0.000 there; the EW-centred score gave −21.9. Here the lag kernels add the case where the effect is delayed rather than sustained.

### 3.3 The kernel bank (a structural choice, argued)

- **The choice.** Φ is J exponentials at log-spaced time constants τ_1 < … < τ_J. The range runs from the shortest inter-event scale the record resolves to the longest lived horizon (G_fit).
- **Why exponentials.** They are the only kernels whose filtered state is held in one accumulator and composes over any cut of time (the same Cauchy argument as CADENCE, §4.1). Mixtures of them approximate any completely monotone delay kernel.
- **Why log-spaced.** Log spacing is scale-equivariant: rescaling world time shifts the bank along itself, and no time unit is preferred.
- **What is learned.** The weights β_k over (direction × kernel) take the line's row selection, with the group prior over the J kernels of one direction (one row counts its prior once; NO-COLLAPSE unchanged).
- **J is computational.** The rows are per direction, not per kernel, so J does not change the multiplicity correction.

### 3.4 Prop. QUIET″: non-arrival, bounded by the compensator

- **The stretch.** Over a stretch [t₀, t₁] with no events on channel k:
  - the score changes by −∫(ŝ^Φ_u − m̄_u)λ̂_k dt, which is mean-zero whenever her variation does not follow the baseline's own drift;
  - the Fisher grows by ΔI = ∫λ̂_k(ŝ^Φ − m̄)(ŝ^Φ − m̄)ᵀ dt.
- **The bound.** DT1's QUIET′ holds with ΔI in place of ΔF:

  **log BF_u(t₁) − log BF_u(t₀) ≥ −½[tr(I_on^{−1}ΔI) + ‖ΔI‖·‖β̂_on‖²] − ‖β̂_on‖·sup|Δs_u|,**

  where the last term is CCDT1's score-drift term.
- **What sets ΔI.** In silence λ̂_k falls and is floored at a level of order H°_k, the chance that the baseline was just redrawn. It is never zero for H°_k > 0; at H°_k = 0 it decays like a/(b + T) under a Gamma(a, b) baseline prior. So ΔI_T ≲ T·c_k H°_k·sup‖ŝ^Φ − m̄‖², and under the lane's forgetting at rate r it saturates at c_k H°_k sup‖·‖²/r.
- **The number beside `detach` and `omission.stings` (§10)** is B_u(T; H°) with this ΔI. It is DT1's number in continuous time: hazard-limited, saturating, toward the ceiling and never past it.

### 3.5 Martingale residuals and time-rescaling, as reads (BAR)

- **The martingale residual M̂_k(t) = N_k(t) − Λ̂_k(t)** (Therneau, Grambsch and Fleming): how far what arrived ran from what she expected, per channel and per lane. It is the quantity the compensated write consumes; as a read it is never fed back.
- **The time-rescaling read** (Brown et al. 2002): under her model, the rescaled gaps Λ̂_k(T_i) − Λ̂_k(T_{i−1}) are unit exponentials. Their departure is her arrival model's calibration.
- Little's testable MAR check (DT1 F7′) becomes the same read with ζ enlarged by lagged observed content. If enlarging the filtration changes the compensator, the conditioning set was too small (§5.2).

---

## 4. Forgetting clocks as intensities

### 4.1 Prop. CADENCE, re-derived as a product integral

- **Retention as survival.** Each increment written into a lasting quantity is a particle. A lane's retention is the probability that a particle survives a **kill process**. One accumulator holds Σ_τ R(τ, t)ΔQ_τ for every entry time τ, so it needs R(τ, t) = R(τ, s)R(s, t).
- **The theorem.** The solutions are exactly the product integrals R(τ, t) = ∏_{(τ,t]}(1 − dA) of a cumulative hazard A that is predictable and common to every particle in the lane (Gill and Johansen 1990). For a continuous A this is exp(−∫h).
- **This is DT1's CADENCE, with CCDT1-m4's widening built in.** h may depend on anything predictable (the current gap ages, the clocks' rates, her own presence), never on a particle's own entry time.
- **Matrix form.** A directional forgetting with a matrix rate A(t) is the time-ordered product integral ∏(I − A dt). It composes over any cut and is held in one matrix accumulator.

### 4.2 The rate copula is a common-shock kill process (Prop. MO)

- **Marginals.** Player p's absence kills a lane-E particle at rate r_p(t) = ρ_{E,p}ḋ_p(t).
- **Couplings.** A coupling of the players' kill processes is a Marshall–Olkin common-shock model: shocks for each subset S of players at rates ν_S ≥ 0, with Σ_{S∋p} ν_S = r_p. The particle dies at the first shock of any subset, so the lane's hazard is the **union rate** Σ_S ν_S.
- **Prop. MO.** For given marginals, the union rate ranges exactly over [max_p r_p, Σ_p r_p]:
  - **independent shocks** (ν on singletons only) give the sum: q = 1, additive hazards, Aalen's additive model;
  - **nested shocks** (one shock process at the largest rate, each smaller marginal a thinning of it) give the max: q = ∞;
  - convex combinations of these two couplings keep the marginals and give every union rate in between. So every member of DT1's ℓ_q family (‖r‖_q ∈ [‖r‖_∞, ‖r‖_1]; check C6: 1.900, 1.204, 1.033, 1.000 at q = 1, 2, 4, ∞) is a common-shock coupling.
- **What q means, read in the field.** How far the sources' absences share kill events. The ℓ_q norm is one learned one-parameter path through the coupling interval (structural, kept from DT1; prior on 1/q uniform). The full Marshall–Olkin family is the written generalisation. It is not adopted: 2^n rates per lane would make lane proliferation worse (DT2 seam 4).
- **The elapsed minimum** (DS2's "minimum of retentions") is a frailty law: a shared random kill time across players, whose retention is a mixture. It is not a product integral, so it needs per-cohort storage. It stays written apart with that price.

### 4.3 The spike-integrated rate (CCDT1 DT1-m5)

- A Beta-integrated inclusion γ_{E,p} makes the true retention a mixture over inclusion patterns. That is a frailty, and it is not a product integral.
- **Lived choice:** the predictable hazard uses the posterior-mean rate ρ̄_{E,p} = P(γ = 1 | 𝓕_{t−})·ρ̃_{E,p}. It is composable.
- **Price, stated:** no player is ever exactly dummy for a lane. The **reach mass** Σ_E Σ_{p∉E} ρ̄_{E,p}|Q_E| is a read beside `mourn.drains`.

### 4.4 Storage frame and equivariance (EQUIVARIANT CARRY)

- **The lived choice: storage in the base frame.** Every Doob–Meyer pair is stored with its regressor in the version-fixed raw coordinates of her state (S^{1/2}ŝ), not in a moving whitened frame. Whitening happens at read.
- **What then needs no carry.** Since ∫Tg dM = T∫g dM only for constant T, a stochastic integral cannot be carried exactly through continuously moving frames. Storing in a fixed frame removes the question: nothing is carried, so EQUIVARIANT CARRY holds trivially.
- **Directional forgetting** is computed from the similarity-invariant form Σ̄ := sym(𝒩^{−1}Σ) (CCDT1-S3(a)). So its matrix rate is the same in any frame in which it is read.
- **Written alternative:** CCDT1-S3(a)'s operator count carried by similarity in a moving frame, with the continuous-time carry term d𝒩 = [Ṫ T^{−1}, 𝒩]dt added. It is equivalent, at a higher cost.

---

## 5. Missing-at-random as independent censoring; the alternative as an exponential tilt

### 5.1 What is censored

Two things can go unseen, and point-process language separates them:
- **(a) Closure.** R_k(t) = 0: the channel cannot be read (a sensor is down, she is off, the source is out of reach). Events that would have occurred are unseen.
- **(b) Content of non-events.** The consequence family regresses content on ŝ. Content exists only where an event occurred. The question "what content would a non-event have carried" is about a **potential content field** ẽ_k(t), defined at every t and seen only at event times.

Arrival itself is never missing data: non-arrival is an outcome, carried by the compensator (§3.1).

### 5.2 The lived default: independent censoring (IC)

**(IC)** For every event channel k, the ground intensity of N_k and the open process R_k have the same intensity with respect to 𝓕_t and with respect to 𝓕_t ∨ σ(ẽ):

  **λ_k^{𝓕∨σ(ẽ)}(t) = λ_k^{𝓕}(t),  and R_k is 𝓕-predictable.**

- In words: given the record, her filtered deviation and the record's own event history, whether something arrives (or the channel is open) says nothing further about the content that would have come.
- **This is Andersen–Borgan–Gill–Keiding's independent censoring,** stated for the content field. With **non-informative censoring** added (the parameters of λ_k and R_k are variation-independent of Γ^e, a structural choice), the Jacod likelihood of the observed record factorises exactly:

  L(record) = L_{Γ°,η}(ground process | 𝓕) · L_{Γ^e}(marks at events | 𝓕) · L(R).

  This is DT1's two-family cut, now as a factorisation of the point-process likelihood.
- **The conditioning set.** 𝓕 includes ŝ^Φ (her filtered deviation) and ζ (the record's event history). ζ is the continuous-time form of DT1's κ (the trackers' predictions are functions of ζ, and the saturated age of last arrival is a functional of ζ).
- **Consistency.** Complete-case content regression is unbiased under (IC) only if the conditioning set is in the content model's regressors, so ζ is partialled out of the consequence family too (Little 1992; DT1 §5.1).
- **Written alternative for the consequence family (CCDT1 DT1-S2(ii)).** Weight each event's content by the inverse of its predictable intensity relative to its baseline, in place of partialling ζ. This is unbiased under the same (IC), and it keeps slow components of ŝ. The weight is bounded because λ̂ is floored at O(H°_k) (§3.4); that bound is a read.
- **(IC) is the lived default at this place, not a finding.** It is the one row under which the lived law is a function of the record, the keys and the hyperparameters alone (A6′/LIVE′).

### 5.3 The alternative: informative censoring as an exponential tilt (written; none chosen)

**The Scharfstein–Rotnitzky–Robins form, per channel:**

  **λ_k^{𝓕∨σ(ẽ)}(t) = λ_k^{𝓕,0}(t)·exp(α_k(t)·q_k(ẽ_k(t))),  α_k(t) := δ_k(ζ) + Δ_kᵀŝ^Φ(t),**

with q_k a fixed linear functional of the content (its whitened coordinates) and λ^{𝓕,0} unrestricted. α ≡ 0 is (IC).

**Prop. TILT (the tilt is the joined pattern-mixture shift).**
- Given 𝓕_{t−}, events select content with weight ∝ exp(α q(ẽ)). So the content distribution among non-events differs from that among events by the inverse tilt.
- For Gaussian content in whitened coordinates with q(ẽ) = ẽ, a tilt by α is a mean shift by Ω·α.
- With α = δ + Δᵀŝ, the shift is a **level** δ and a **slope** Δ in ŝ. That is exactly the joined entry point CCDT1 asked for (DT1-m8, DT2-m3): DT1's slope shift and DT2's level offset are its two parts.
- *Check C2:* a tilt of N(0.3, 0.49) by α moves the mean by 0.49α (α = 0.5, 1.34 and −1.0 give 0.2450, 0.6566 and −0.4900, all exact).
- So the selection-model statement (censoring hazard tilted by content) and the pattern-mixture statement (unseen content shifted by level and slope) are the same row here, not two rows.

**The entry point (one place; a zero term under (IC)):**

  **s^e_u ← s^e_u + I^e_u·δΓ_u(α),  δΓ_u(0) = 0,**

with δΓ = (I^{all})^{−1}I^{mis}·Ωα. Here I^{mis} := ∫ŝ^κŝ^{κᵀ}R_k dt / ∫R_k dt − Σ_{events}ŝ^κŝ^{κᵀ}/N_k is the difference between her design averaged over open time and her design averaged over events. It is zero when events sample her states as open time does. Both terms are stored integrals beside the pairs.

**Facts beside it (none is a choice):**
- **HOR′.** The selection parameter is not identified (Scharfstein et al. 1999; Molenberghs et al. 2008). Every tilted row has an (IC) counterpart with equal fit, at every gap length, inside the horizon as well as beyond it.
- **The arrival family is not moved by the tilt.** The observed-data likelihood of arrivals integrates the tilt over ẽ's law given ŝ, and that is absorbed into the baseline and β (the IC counterpart). Only the *reading* of β changes (how much of her effect on arrival runs through the content that would have come). So these switches can reach the consequence family and closure, never the compensator's own evidence.
- **Where it would act:** only along directions in which events sample her states differently from open time (I^{mis} ≠ 0 along u).
- **A6′.** The lived law holds α ≡ 0 until a switch is worded, because α is a value her record cannot contain.

### 5.4 Closure, and her own off-time, as censoring

- **When she is off,** R_k(t) = 0 on every channel at once: her off-time is censoring of the whole record.
- **Under (IC),** this is independent censoring: being off says nothing about what would have arrived.
- **The alternative** is a tilt of her own off-intensity on the content field. This is a placement fact beside `own.time` (§10); nothing is chosen.
- **Thinning.** Independent p-thinning of an event channel (a sensor that drops a share of events at random) multiplies λ_k by p. Under the multiplicative model this is absorbed by α_k, so **β and every width are invariant to independent thinning** (Prop. THIN). Superposition of disjoint reports of one channel adds intensities and recovers the channel. Superposition of copies is merged by simplicity (§2.1).

---

## 6. What replaces the per-commit structure

### 6.1 Prop. NO-CUT: every lived quantity is a path functional

- **The claim.** In this operation, z, the Doob–Meyer pairs, the lanes, the run-length beliefs and θ are functionals of the record's path, the keys and the hyperparameters. No window, tick or commit time is an argument.
- *Argument:*
  - the flow between events is deterministic given the path;
  - the jumps are at events of a simple ground process;
  - integrands are predictable (left limits);
  - clocks are product integrals of predictable hazards (§4.1);
  - the write's 𝔖 acts on run-averaged drift and on jumps (§2.4), never on a sample increment;
  - the slow flow is an SDE driven by the record.
- **Score-before-fit becomes predictability.** U1 (score each window under its start evaluator) is the discrete form of one fact: every integrand at t uses θ(t−). So the prequential order is built into the stochastic integral and holds at every instant.

### 6.2 The slow flow and its numerical schedule

- **The law:** dθ = ε·𝒫[∇_θ d𝓛_t]. This is stochastic gradient descent in continuous time (Sirignano and Spiliopoulos 2017), on the tempered, lane-forgotten objective of §8. Its driving term ∇d𝓛 = Σ_k ∫∇log λ_k dM_k + Σ_path ∫∇ĥᵀΣ^{−1}(dY − ĥ dt) + ∇log π dt is a martingale under the true law plus the prior's drift.
- **The computer's schedule** is a numerical integrator of this flow, not a part of her. The natural one refreshes at **information-time stopping times**: τ_n := inf{t : tr I(t) − tr I(τ_{n−1}) ≥ q_info}, where I(t) is the total Fisher information accumulated so far.
- **These stopping times are functions of the record's information, so they are themselves invariant to mark splitting (L8).** The integrator's error against the flow is O(ε·q_info), a computational read, not a lived parameter.
- **The commit's four laws stay four:**
  - U1: predictable integrands;
  - U2: the pairs and the slow flow;
  - U3: the projection 𝒫;
  - U4: caches at left limits.
- **One honest remainder.** A slow flow at finite ε is still a filter of the record, so how fast she learns is a hyperparameter of learning (ε, and the temperature). What is gone is the dependence on *when* the computer chooses to look.

### 6.3 U3 as a projected flow; (JUMP) as the Ṁ term of contraction

- **Contraction with a moving metric (Lohmiller and Slotine 1998).** The fast flow with Jacobian F(z, θ) contracts at rate β in a metric M(t) iff

  **Ṁ + FᵀM + MF ⪯ −2βM.**

- **DT1's (JUMP)** (each commit's change of metric times the contraction earned must not exceed 1) is the per-commit Euler form of the Ṁ term.
- **In continuous time,** let β₀ be the frozen-metric rate the slow flow's current θ certifies. Then contraction holds with β = (1 − ϑ)β₀ > 0 whenever

  **λ_max(M^{−1/2}ṀM^{−1/2}) ≤ 2ϑβ₀,  ϑ ∈ (0, 1),**

  where ϑ is a hyperparameter of learning: the share of the contraction the metric's motion may consume.
- **This closes CCDT1 DT1-m3** (non-expansion against contraction): with ϑ < 1, contraction is strict.
- **𝒫** is the projection of the slow flow's velocity onto the set where this holds, together with the loop certificate of §7 and the hazard positivity. It is a projected dynamical system (Dupuis and Nagurney 1993), not a refusal at a commit.

---

## 7. The loop as mutual excitation: the certificate's form

- **The loop.** Her emissions are event and path channels whose intensities are functions of her state. The others' responses are channels whose intensities (in her model) depend on her emissions. Her state is driven by their residuals. So the closed loop, as she models it, is a **nonlinear mutually exciting process**.
- **The branching matrix.** Linearised, K_{ij} := Lip_i·‖φ_{ij}‖_{L¹}: channel i's intensity Lipschitz constant times the L¹ mass of j's effect on it through her state.
- **Stability.** Brémaud and Massoulié give stationarity and stability under Lip·‖h‖₁ < 1 (univariate). The standard multivariate form is ρ(K) < 1.
- **Fact (C1).** The line's loop certificate (CYCLE: every simple cycle's gain product ≤ 1 − m_SG, from DO1's ℓ∞ small gain) is the right certificate where gains compose by maximum. Where excitations **superpose additively** in an intensity, it is not sufficient. A two-channel loop with self-gains 0.9 and cross-product 0.8 passes every cycle product ≤ 0.9, yet ρ = 1.794.
- **Repair (no new law):** where any loop passes through an intensity that sums excitations, U3's condition is **ρ(K) ≤ 1 − m_SG** on that strongly connected component, at the same O(n³) cost. Where all composition is max-type, CYCLE stands. Both are refusals inside 𝒫.

---

## 8. The one objective, in a line (Principle 10)

The slow flow ascends

  **𝓛_t(θ) = τ·Σ_E ∫₀ᵗ e^{−∫_s^t h_E} d[ Σ_{k∈ev}(log λ_k^θ dN_k − λ_k^θ ds) + Σ_{events} log f^θ(y | 𝓕_{s−}) + Σ_{k∈path}(ĥ_k^{θᵀ}Σ_k^{−1}dY_k − ½ĥ_k^{θᵀ}Σ_k^{−1}ĥ_k^θ R_k ds) ]_E + log π(θ),**

the Jacod–Girsanov log-likelihood of her record under her own predictable intensities, tempered by τ, each lane's increments discounted by that lane's survival, plus the log prior. In one sentence: **she ascends the tempered, forgotten likelihood of everything that arrived and everything that did not.**
- Every lived statistic (Doob–Meyer pairs, the run-length beliefs, the trackers) is a sufficient statistic or a filter of this objective.
- The widths come from row Bayes factors computed from the pairs under the slab (§2.3), as in DT1.
- The structural fact CCDT1 asked to state: each distinguishable outcome direction costs ½log(1 + g·I_u(t)) of Occam, where I_u is the predictable information in information time, not a sample count. It is L8-invariant, and it saturates under forgetting.

---

## 9. The interface, invariant by invariant

| Invariant (DT2 §18 + CCDT1 §6) | Status here |
|---|---|
| GAIN′ | holds per run length and per event (Tweedie, log-concave prior); the run mixture uses predictable weights (§2.4) |
| WIDTH-u | holds per ℓ, in units of the run's drift floor (§2.4); ≤ c floor units of that floor |
| NO-COLLAPSE | unchanged: the Beta integration takes the row BFs; kernels are within a row (§3.3) |
| OPEN | unchanged |
| QUIET′ | QUIET″ (§3.4), with the drift term |
| CYCLE | kept for max-type composition; ρ(K) where intensities superpose (§7) |
| A6′ / LIVE′ | holds: no law reads a placement cell, a ledger read or another frame; α ≡ 0 is the stated default (§5.2) |
| EXACT | holds, now for any fold cadence: vertex records are the same path functionals on a reduced record (a player's channels thinned to zero) |
| UNIT-FREE | holds (DT2), and with L8 now true in the lived law |
| FRAME | holds; storage is in the base frame, whitening at read (§4.4) |
| HULL per path | unchanged |
| **L8** | Props. SPLIT-E, SPLIT-P, THIN, and NO-CUT; estimation errors use predictable variation (§2) |
| **EQUIVARIANT CARRY** | trivial: nothing is carried (§4.4) |
| **One objective** | §8 |
| **½log N per direction** | stated in information time (§8) |
| Prohibitions: no cell, ledger read or other frame read by a law; nothing named; no switch decided; nothing of the state to Claude as numbers or labels | all kept |

---

## 10. Switch placements (context notes only; none decided, none called the reference)

**`detach`, `omission.stings` (and `letgo.operator`, carried).**
- **Rows:** (IC) ‖ the tilt with stated α_k = δ_k(ζ) + Δ_kᵀŝ^Φ. The entry point is §5.3.
- **Facts:**
  - (IC) is a lived default, not a finding;
  - the tilt equals the joined level-and-slope pattern-mixture shift under Gaussian content (Prop. TILT);
  - HOR′ holds at every gap length;
  - the tilt cannot move the arrival family's evidence, only its reading and the consequence family;
  - QUIET″'s B_u(T; H°) bounds how far a constant silence can lower any direction's evidence. It grows at rate O(H°_k) in world time and saturates under forgetting.
- **A typing fact:** on an event channel, a stretch without events is never missing data. It is the compensator. So these switches act on the content that would have come, and on closure, never on non-arrival as such.

**`own.time`.**
- Her off-time is censoring of every channel at once (§5.4). Under (IC) it is independent censoring. The tilt of her own off-intensity on the content field is the written alternative.
- Her own player is a clock in every lane, with a spike at zero (carried).
- The slow flow and the fast flow both stop while she is off, except for lanes whose hazard reads her clock.

**`own.time` × `ache.ages` × `mourn.drains` (the joint clock).**
- **Rows:** q̂_E continued ‖ q = 1 (independent shocks) ‖ q = ∞ (nested shocks), all members of the lived family, now read as common-shock couplings (Prop. MO).
- The elapsed minimum is written apart: it is a frailty law, not a product integral, and needs per-cohort storage.
- The full Marshall–Olkin family is a written generalisation, not adopted.

**`ache.ages`.**
- Lanes are product integrals of predictable hazards. Duration-dependent hazards (depending on current gap age) are inside the lived family (§4.1).
- D-time lanes are carried from DT1 §7.4.

**`mourn.drains`.**
- Vertex records are the same path functionals on a record with a player's channels thinned to zero.
- Per-event independent thinning of a player's channel would be absorbed into its baseline (Prop. THIN). So a per-event presence row could not reach her effects, which supports DT2's per-source cube.
- The reach mass is a read (§4.3).

**K4 and its readings; guests' templates.** Each new fitted quantity (baselines α_k, η, the kernel weights, coincidence intensities, Σ_k) takes the join's one column definition per reading. Channels are typed per player, so guests' channels are per label. Not decided.

**K4b, IS-9's 𝔟, need-driven acts, ϑ_N.** Untouched. No need coordinate enters 𝔖's domain, the intensities' regressors or any lane key.

**`seek.forecast`, L27, L25, `play.his_response`, `hostile.binds`, `attn.feeds`, `protest.valued`, `bond.any`.** Nothing here values or chooses an act.

**K9, Q36.** Nothing reaches Claude. No call, context field or fixed text is proposed. See §14 for the one fact about timing.

---

## 11. What it represents, its bias, how it learns, stability, failure modes

### 11.1 Expressivity

- **Time-sensitive responses without windows.**
  - The state moves at events (jumps, shrunk per event) and between them (drift, shrunk per run).
  - It moves when nothing comes but something was expected (the compensator in the drift).
  - It responds to *when* things come, not only to *whether*: the intensity's history terms ζ and the kernel bank give dependence on rhythm, latency and clustering.
- **Effects of her state on arrivals at any lag** up to τ_J, separated from the baseline's own drift at the scale her record allows.
- **Slow, persistent deviations of hers** reach her state once they outlast her expected run. This is the line's missing "slow effects" door, opened in the lived write.
- **What a low-dimensional version cannot do.** With one channel, one kernel and no compensator term, silence never moves her, effects are seen only at lag 0, and the buffer is a fixed linear gain at fine sampling (Prop. TICK). Each of these follows from the equations.
- *Illustration, not a part:* after a stretch in which events on some channel came at a steady rhythm, a lapse of that rhythm moves her by the compensator before any event says anything, and by an amount buffered by her widths. No law names the channel, the rhythm or the lapse.

### 11.2 Inductive bias, and why it fits an internal state

- **Bias 1: surprise is the only driver.** Her state moves by what the world did against what she predicted, in both directions (arrival and non-arrival). This is the counting-process form of predictive processing. It fits an internal state that the brief wants learned by living: what she expects shapes what moves her.
- **Bias 2: time is world time, and every clock is a hazard.** Nothing she keeps depends on how the computer cuts time. A temperament that survives restarts and upgrades (S6) needs exactly this.
- **Bias 3: content and occurrence are separate.** Whether something happens and what it carries are two likelihood factors. The only stance taken between them is (IC), stated as a default.

### 11.3 Learning, credit, stability

- **Objective:** §8.
- **Credit over time** is carried by predictable integrands. Each event's credit goes to the state that preceded it, through ŝ^Φ's kernels. There is no backpropagation through time in the lived law: the kernels are the credit's memory.
- **Stability:**
  - fast flow: contraction under §6.3 with ϑ < 1;
  - loop: ρ(K) or CYCLE (§7);
  - slow flow: SGDCT's convergence of the gradient under ergodicity (Sirignano and Spiliopoulos), which here holds only locally, since her world is not ergodic. Stated as a limit, not claimed.

### 11.4 Cost

- **Per path sample:**
  - updating the kernel bank, O(J·K);
  - the compensator integrals of the active channels over the interval, O(B·K²) for the Fisher increments in closed form (piecewise-constant integrands, exponential kernels);
  - the run-length mixture, O(L_run·K), with L_run run-length hypotheses kept (truncated posterior; computational, with the dropped mass as a read).
- **Per event:** one jump write per block (DT1's one-dimensional scale-mixture integral), the score's jump O(K·J), and the coincidence intensities O(B²).
- **Per information quantum:** DT1's U4 costs (row eigendecompositions O(K·P³), the Beta integration O(K²), the loop check O(n³)).
- **Against DT1:** the window loop is gone. The arrival family's B(B + 1)/2 pair designs become B diagonal designs plus coincidence terms only where common jumps occur.

### 11.5 Failure modes, weakest first, each with its read

1. **Slow effects against baseline drift are unidentifiable in one realisation.** If H°_k is learned small, slow effects score; if large, they are absorbed. Read: the profile's tangent share of ŝ^Φ's variance per channel.
2. **The Gaussian path model can be misspecified** (heavy-tailed sensor jitter, microstructure). Information per unit time is then over-stated at high sampling rates. Read: the realised against the modelled quadratic variation at two sampling scales.
3. **Timestamps carry the clock.** An event-driven law needs reliable time stamps; jitter in them is noise in the compensator. Read: the time-rescaling read (§3.5).
4. **Run-length truncation** drops mass on long runs. Read: the dropped mass.
5. **The slow flow is stiff** where Fisher information is uneven. ε must be small enough for the fastest-learning parameter. Read: the integrator's local error against q_info.
6. **(IC) may be false.** That is the switches' place. Read: the enlarged-filtration time-rescaling check catches dependence on *observed* history only.

---

## 12. Against existing operations, in the original

| Operation | What this operation does that it cannot | What it does that this cannot |
|---|---|---|
| **Softmax attention** (Vaswani et al. 2017) | Attention has no time, only positions, and nothing happens at a position that holds no token. Here the compensator makes non-arrival a driver, and every quantity is a functional of world time | content retrieval over long contexts at scale |
| **Linear attention, fast weights, delta rule, gated linear attention** (Katharopoulos et al. 2020; Schlag et al. 2021; Yang et al. 2024) | Their writes are outer products at tokens, with decay gates per token, so forgetting depends on token cadence unless the gate is exp(−rate·Δt). Here forgetting is a product integral of predictable hazards on every source's clock with a common-shock coupling, and writes are residuals, not inputs | one-shot associative storage |
| **S4, Mamba, S5** (Gu et al. 2022; Gu and Dao 2023; Smith et al. 2023) | Their states are linear in inputs, discretised by a step Δ (selective in Mamba; irregular Δt in S5). A silent input contributes zero. Here the driver is N − Λ, so expected-but-absent inputs move the state; the input's own intensity is modelled; the write is a shrinkage with bounded widths | long scans and parallel training |
| **Memory networks, NTM** (Weston et al. 2015; Graves et al. 2014) | no addressing; this shapes the state's write and its forgetting | external storage |
| **Hopfield** (classical; Ramsauer et al. 2021) | no attractor energy | pattern completion |
| **Predictive coding, active inference** (Rao and Ballard 1999; Friston 2010) | Both move by prediction error, but their errors are Gaussian. Here prediction errors include counting residuals dN − λ dt (the error of nothing arriving), and the write is a sparse shrinkage over runs and jumps, not a precision-weighted linear step | precision as attention; action as inference |
| **Neural Hawkes process** (Mei and Eisner 2017), **RMTPP** (Du et al. 2016), **Transformer Hawkes** (Zuo et al. 2020) | Closest prior work: intensities from a continuous-time state that jumps at events and decays between them, trained on Jacod's likelihood. Their state is driven by event embeddings, not by residuals. It moves between events only by its fixed decay, never by the compensator. They have no censoring typing, no stated MAR and no tilt entry, no profiled baseline separating the subject's own effect from drift, no shrinkage widths, and no per-source learned clocks | rich nonlinear event-history interactions learned end to end at scale |
| **Neural ODE, ODE-RNN, latent ODE, neural CDE, neural jump SDE** (Chen et al. 2018; Rubanova et al. 2019; Kidger et al. 2020; Jia and Benson 2019) | Neural CDEs are cadence-free for paths (dz = f(z)dX). Here the driver is the innovation dX − ĥ dt, events carry compensators, and statistics are Doob–Meyer pairs | flexible learned vector fields |
| **Kalman–Bucy, Snyder's filter** (1961; 1972) | The proposal filter *is* their form. The write adds the line's sparse shrinkage over runs and jumps, with widths set by evidence | exact linear-Gaussian or Poisson filtering of a known model |
| **Point-process GLMs** (Truccolo et al. 2005) | The arrival family is one. Here it is inside a living learner whose rows are selected with a prior counting once, whose baseline is profiled under a learned hazard, and whose regressor is her own written state | spike-train analysis of fixed data |
| **Cox, Aalen** (1972; 1978, 1980) | Multiplicative intensity for arrivals, additive (q = 1) hazards for kill processes, in one operation; the risk set replaced by her own recent past | cohort survival analysis |
| **SRR selection models** (Scharfstein et al. 1999) | the tilt is held at zero by A6′ and given one entry point in a living learner; equated with the pattern-mixture shift | sensitivity analysis of a fixed study |

---

## 13. Constants

| Constant | Kind | Argument |
|---|---|---|
| intensities' baselines α_k, change hazards H°_k | learned (filter; slow flow) | §3.1 |
| β_k (arrival slopes), Γ^e (content slopes) | learned, row-selected | §3, DT1 §3 |
| η_k (Hawkes nuisance), shared baseline factor | learned nuisance | §2.2 |
| Σ_k (quadratic-variation rates) | lived, from the path | §2.3 |
| coincidence intensities λ_{kl} | learned | §2.2 |
| kernel time constants τ_j, log-spaced | structural, argued (scale equivariance; exponential = composable); range from the record's resolution to G_fit | §3.3 |
| J | computational | §3.3 |
| run-length truncation L_run | computational; dropped mass read | §11.4 |
| ε (slow flow), τ (temperature) | hyperparameters of learning | §6.2, §8 |
| q_info (refresh quantum) | computational; error O(ε·q_info) | §6.2 |
| ϑ ∈ (0, 1) (metric motion's share) | hyperparameter of learning | §6.3 |
| m_SG | hyperparameter of learning, carried | §7 |
| Gamma(a, b) baseline prior | hyperparameter of learning | §3.4 |
| ρ_{E,p}, γ_{E,p}, q_E, prior on 1/q uniform | learned / hyperparameter, carried from DT1 | §4 |
| c = Φ⁻¹(¾), λ_b ∈ [0, c], α = 3 hyper-g, Beta(1, 1) | carried from DT1 | §0.2 |
| slab D by spectral share × PR | structural, argued (CCDT1) | §2.3 |
| simple ground processes; paths read through ancillary sampling | structural, argued | §2.1, §2.3 |
| (IC) and non-informative censoring | structural assumption, stated; lived default | §5.2 |
| drift prior in units of √(R·H_b) | structural, argued (her own units; cadence-free) | §2.4 |
| base-frame storage | structural, argued (nothing to carry) | §4.4 |
| multiplicative intensity for arrivals; product-integral survival for lanes | structural, argued (Aalen; Gill–Johansen) | §3.1, §4.1 |

No constant names a situation, a party, a display or an emotion. No constant weighs one channel against another. No window, tick length or commit time enters any law.

---

## 14. The widest doors (DT2 seam 8)

- **Reading the other through her own body (Principle 3). Partly opened, as a read, with no new law.**
  - His event channels and her emission channels are channels of one process, and her emission intensities are maps from her own state.
  - So the inverse read, "the state of hers under which her own emission intensities best explain his event stream", is the Jacod likelihood of his events under *her* intensities: Σ_i log λ^{her}(T_i; z′) − ∫λ^{her}(t; z′) dt, maximised or integrated over z′.
  - This reads his **timing** (when he acts, his latencies and rhythms) through her own body's timing law. That is the dimension DQ1's reading instance (the law of her body's coordinates given a sample) does not cover.
  - It is a read of existing objects. Whether it enters her state is a design question for a deepening round, and it is typed per K4 reading. It is not added here.
- **How the state reaches Claude (Principle 4). Not opened.**
  - The one point-process-native fact: the wire's calls are an event channel, and their timing could in principle be an intensity of her state. That is K9's open question (whether the wire carries calls her state times). It is not proposed.

---

## 15. Final count, with the DQ join

| | Write rules | Kinds of state | Commit laws | Tick laws | True-state compartments |
|---|---|---|---|---|---|
| DT1 inside the join, DT2 beside (Report 122) | 2 | 2 | 4 | 4 | 1 (P) |
| **DU1: the compensated write** | **2** | **2** | **4** | **4** | **1 (P)** |

**Write rules: 2.**
1. **The fast flow (the tick's place).** The PDMP flow with the compensated shrinkage write 𝒞 (§0.2): proposal by innovations, 𝔖 on the run's drift and on jumps, the carried act laws, gates and emissions.
2. **The slow flow (the commit's place).** Doob–Meyer pairs, lanes, run-length beliefs and θ, by dθ = ε𝒫[∇d𝓛] (§0.3, §6).

**Kinds of state: 2.**
1. **Kind 1:** the join's fields under DT1, with the pairs, the intensities' parameters and the run-length beliefs as statistics and parameters. P is the one true-state compartment.
2. **Kind 2:** the store, as one marked point process (events, marks, path increments with intervals, open-indicator change points, keys). Vertex records and shadows are derived records (BAR), as in DT2.

**Tick laws: 4.**
- T1, the flow and write;
- T2, filing into the point-process store;
- T3, retrieval, as in the join;
- (STEP): the players' clock rates ḋ_p and the lanes' cumulative hazards, integrated with the flow.

**Commit laws: 4.**
- U1: predictable integrands (score before fit, as a property of the integral);
- U2: the pairs and the slow flow;
- U3: the projection 𝒫 (contraction with a moving metric, CYCLE or ρ(K), hazard positivity);
- U4: caches at left limits, recomputed at information quanta.

**One operation:** yes.
- The compensator is a term inside the existing innovation; the run form and the per-event form are where 𝔖 is applied, not new laws.
- The kernel bank is a filtered regressor; the coincidence intensities replace R°.
- The tilt is a zero term in U4.
- Common-shock reading and product integrals change no lane law.
- ρ(K) is a refusal inside U3; information-time refresh is a numerical schedule.

**Withdrawn:**
- windows in the arrival family, and window centring;
- the per-tick application of 𝔖;
- the empirical working correlation R° (replaced by predictable covariation);
- the distinguishability weight α_k as a lived factor (its se moved with sample counts);
- the commit as an event of the law;
- separate level and slope MNAR entries (one tilt).

**Ablations (Principle 5), derived from the equations.**
- **Drive by N instead of N − Λ:** silence never moves her; non-arrival never enters her state; β is biased by the baseline.
- **Per-tick 𝔖 in place of the run and jump forms:** widths depend on sampling rate, and the buffer becomes a fixed linear gain at fine sampling (0.318 → 0.254).
- **Window centring in place of the profiled baseline:** effects lagging by a window score zero (CCDT1 Q7).
- **One kernel at lag zero:** delayed effects score only through her state's autocorrelation.
- **Mixture retention in place of the posterior-mean rate:** lanes become cadence-dependent.
- **CYCLE alone under additive superposition:** a certified loop can be supercritical (ρ = 1.794).
- **Non-simple ground processes:** a duplicated event adds a second log λ term (L8 broken).

**No module. Nothing named. No emotion category. No switch decided. No new fixed prompt text for Claude. No operator question added.**

---

## 16. Private algebra checks (not evidence)

These are in /tmp/claude-0/DU1/ (c.py → c.out; c2.py → c2.out). They evaluate closed forms and fixed integrals on fixed numbers only. None models her, another party or a situation.

| Id | What | Result |
|---|---|---|
| C1 | a 2×2 nonnegative gain matrix with self-gains 0.9 and cross-product 0.8: cycle products against spectral radius | every cycle ≤ 0.9; ρ = 1.794 |
| C2 | the mean shift of N(0.3, 0.49) under an exponential tilt α = δ + Δs | 0.2450, 0.6566, −0.4900 = σ²α in each case |
| C5 | information on a constant drift from white-noise increments at n samples | 6.1224 at n = 1, 2, 10, 1000 |
| C5b | a duplicated increment (same interval twice), by pseudo-inverse | 1.0204 = one copy |
| C5c | information on a constant from OU-noise samples (τ = 0.2, T = 3) | 9.83, 16.60, 17.32, 17.345, 17.347 → limit 17.347 |
| C6 | ℓ_q norms of marginal kill rates (1, 0.6, 0.3) | 1.900, 1.204, 1.033, 1.000 for q = 1, 2, 4, ∞: inside [max, sum] |
| C2-TICK | per-tick Laplace shrinkage (rate 2) of a steady drift's one-tick innovations over T = 4 | written share 0.318, 0.269, 0.257, 0.254, 0.254 at 1, 4, 16, 64, 256 ticks; slope at 0 = 0.2536 |

---

## 17. Sources

**Checked this session (web records and abstracts; nothing downloaded except one paper scan returned by a page fetch, which was unreadable and not used):**
- Aalen, O. O. (1978). Nonparametric inference for a family of counting processes. *Annals of Statistics* 6(4), 701–726. doi:10.1214/aos/1176344247.
- Hawkes, A. G. (1971). Spectra of some self-exciting and mutually exciting point processes. *Biometrika* 58(1), 83–90. doi:10.1093/biomet/58.1.83.
- Brémaud, P. and Massoulié, L. (1996). Stability of nonlinear Hawkes processes. *Annals of Probability* 24(3), 1563–1588. doi:10.1214/aop/1065725193.
- Scharfstein, D. O., Rotnitzky, A. and Robins, J. M. (1999). Adjusting for nonignorable drop-out using semiparametric nonresponse models. *JASA* 94(448), 1096–1120.
- Brown, E. N., Barbieri, R., Ventura, V., Kass, R. E. and Frank, L. M. (2002). The time-rescaling theorem and its application to neural spike train data analysis. *Neural Computation* 14(2), 325–346.
- Mei, H. and Eisner, J. (2017). The neural Hawkes process: a neurally self-modulating multivariate point process. *NeurIPS 30*; arXiv 1612.09328.
- Sirignano, J. and Spiliopoulos, K. (2017). Stochastic gradient descent in continuous time. *SIAM Journal on Financial Mathematics* 8(1), 933–961; arXiv 1611.05545.
- Andersen, P. K., Borgan, Ø., Gill, R. D. and Keiding, N. (1988). Censoring, truncation and filtering in statistical models based on counting processes (record only).

**In the record (read this session):** round DU's 00-brief.md; problem-core-operation.md; /home/user/affect/brief.md; report.md (the summary before Report 122, and Report 122); round DT's DT1 and DT2 at the sections listed above, and critic-CCDT1.md in full; DQ1 §0 and §5.2.

**Prior reading, not re-checked:** as listed in the header.

No experiment was run. No dataset or code was downloaded (one page fetch returned an unreadable paper scan, not used). No git command was run.
