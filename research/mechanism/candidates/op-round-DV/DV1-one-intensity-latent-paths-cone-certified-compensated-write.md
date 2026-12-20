# DV1: The compensated write made whole. One intensity for the filter and the evidence, latent paths for every sensor, one information-time cut, one nonlinear missingness entry, and a cone-radius loop certificate; DU2's graph hosted as the latent world

**The core, in one paragraph.** Her record is one marked point process plus sampled paths, on world time. Her proposal is one assumed-density filter over a latent world: her need-free state z, DU2's latent consequence features f (now continuous-time paths with unit innovation per unit world time), and the log-baselines a of every event channel. Every event channel has one intensity, λ_k = R_k exp(a_k + ĉ_kᵀx + η_kᵀζ). Its projection on what she has seen, **λ̂_k = E[λ_k | 𝓕_{t−}] = R_k exp(ĉ_kᵀm + ½ĉ_kᵀPĉ_k + η_kᵀζ)**, is at once (i) the filter's own intensity, a closed-form function of the filter's state (m, P), and (ii) the intensity in the Jacod likelihood of the observed record, by the innovation theorem. So DU1's two run-together objects become two conditionings of one object (Prop. ONE-INTENSITY). The filter moves at an event by the **occurrence gain** Pĉ_k (an exact Gaussian tilt), and between events by the compensator −Pĉ_kλ̂_k dt: that is the stated law by which non-arrival moves her beliefs, and it is self-limiting (Prop. SILENCE: the believed log-rate falls by exactly log(κ(t)/κ₀)). Every sensor is a **latent path seen through per-sample noise**, so information about anything she lives saturates as frame rate grows (Prop. REFINE-CT). The write applies DT1's 𝔖 once per mark to the mark's innovation, and once continuously to a **linear, unit-mass, cache-frozen drift statistic** of the rate part of her innovation (paths and occurrence together), so the composite map from innovation to write never amplifies (Prop. GAIN-W). The lived law reads parameters only through caches refreshed at **information-time stopping times** of a declared quantum q_info, and every cache jump is paid from a **contraction budget** (Prop. BUDGET). The alternative missingness is **one mixed loading** of an intensity on content features, whose effect over a silence is the Jacod non-event factor, nonlinear in the tilt and in the silence's compensator, computed by the same filter (Prop. SELECT). Loops are certified by the **cone spectral radius of the ℓ_q gain operator**, which is ρ(K) where gains add and the max-cycle mean where they take maxima (CYCLE′).

**What this settles, in short.**
- **The occurrence gain is defined** (CCDU1 DU1-S1, seam 1): Pĉ_k, from the filter's own intensity λ̂_k(m, P). Non-arrival is written by dm = −Σ_k Pĉ_kλ̂_k dt, and its total effect over any silence has a closed form.
- **No write amplifies her deviation** (DU1-S6, seam 6): the run-length mixture leaves the write and becomes a cache; the drift statistic is a fixed linear filter between quanta, with frequency response of modulus ≤ 1; 𝔖 is applied once to it. The occurrence feedback through λ̂ is negative semidefinite in the filter's own information metric (Prop. OCC-SIGN).
- **Information no longer grows with frame rate** (DU1-S2, seam 2): latent paths with per-sample noise; a sensor floor on per-sample variance; ONE CUSTOMER for copies. Information grows with sampling only on measurement parameters, which no width, floor or cache that the write reads uses; information time itself is counted on lived-read parameters only.
- **The cut is declared** (DU1-S3, seam 3): q_info is a lived constant in information units; the per-refresh jump bound is kept as a budget law that also holds where the metric jumps (it does at every refresh, and by construction never at an event).
- **One nonlinear entry for the alternative missingness** (DU1-S4, seam 4), with δ + Δᵀŝ as its first-order chart; HOR′ stated against a nonparametric baseline; the correction that under the lived log-linear baseline the tilt does reach the arrival evidence.
- **Three rows for the compensator** beside `omission.stings` and `detach` (DU1-S5, seam 5): C-write ‖ C-belief ‖ C-evidence. The lived law needs one row to run; it runs C-write as a stated default, not a finding and not the reference. DU1's sentence "never on non-arrival" is withdrawn.
- **CYCLE′** (DU1-m6, the round's certificate ask): one condition, the cone spectral radius of the ℓ_q gain operator, applied to her own maps against the world's resolvent; it is never stricter on her beliefs about the world.
- **Principle 3, from the equations:** his timing read through her own emission intensities is the same filter law run on his channels relabelled onto her emission slots. It can enter her state by exactly one route that is not a read, the learned cross-covariance between her state and the read state, and only along the observability subspace of her own emission loadings. Tabled per K4 column; no reading chosen.

**Count, inside the DQ join with DT2's ledger beside it: 2 write rules, 2 kinds of state, ≤ 4 commit laws (3 laws and 1 property), 4 tick laws, 1 true-state compartment.** Nothing is named. No switch is decided.

Designer DV1, round DV (a deepening round under the daily pace), 2026-12-20. Slot (00-brief.md, DV1 row): *the compensated write made whole: the occurrence gain defined (the filter's own intensity as a function of its state), so non-arrival is written by a stated law; no write that amplifies her deviation; every path channel a latent path with per-sample noise, so information does not grow with frame rate; the refresh quantum declared in information time, the per-commit jump bound kept; one nonlinear entry for the alternative missingness over a silence; the compensator-in-the-write written as a row beside `omission.stings` and `detach`, none chosen; sum-type loops certified by spectral radius; from the equations only, whether reading his timing through her own intensities could enter her state, without deciding K4. Final count.* CCDU1 §7 assigns DU1-S1 to S6, DU1-m1 to m9 and the join's seams 1–6.

**Read (binding).**
- Round DV's 00-brief.md, its Rules for a design and its interface.
- problem-core-operation.md (the operator direction of 2026-12-13) and /home/user/affect/brief.md (Goal, Long-term goal, Principles 1–10).
- report.md: the summary before Report 123, with the open-questions list and every context note, and Report 123.
- Round DU: 00-brief.md, DU1 in full, DU2 §0 and the section list, critic-CCDU1.md in full.
- Round DT: DT2 §18 (the one page) and critic-CCDT1.md §6; constraints.md on K4 and K4b; DP1 §5.2 (the K4 column definitions used by the line).

**Independence.** I did not read DV2.

**Primary sources checked this session (web records and abstracts; nothing downloaded):**
- **Snyder,** *Filtering and detection for doubly stochastic Poisson processes*, IEEE Trans. Inf. Theory IT-18(1) (1972) 91–102. The filter of a counting process whose intensity is a function of a latent Markov state (§1).
- **Gaubert and Gunawardena,** *The Perron–Frobenius theorem for homogeneous, monotone functions*, Trans. AMS 356 (2004) 4931–4950 (arXiv math/0105091). A homogeneous monotone map of the positive orthant whose graph is strongly connected has an eigenvector in the open cone (§7). I read the abstract only and use the existence statement, not the proofs.
- **Brascamp–Lieb variance inequality** for log-concave measures (the 1976 result; checked through the record of Carlen, Cordero-Erausquin and Lieb, Ann. IHP 2013, arXiv 1106.0709): the covariance of a log-concave measure is bounded by the inverse Hessian of its potential (§2.4, used for the jump write).

**Prior reading, not re-checked:** Brémaud, *Point Processes and Queues* (1981; the innovation theorem, Ch. II); Jacod (1975); Rhodes and Snyder (1977) on the Gaussian approximation of the counting-process filter; Eden, Frank, Barbieri, Solo and Brown (2004), as quoted by CCDU1; Brémaud and Massoulié (1996), Theorem 7 as quoted by CCDU1; Kalman and Bucy (1961); Lohmiller and Slotine (1998); Pham, Tabareau and Slotine (2009); Scharfstein, Rotnitzky and Robins (1999); Molenberghs et al. (2008); Shiryaev (1963); Adams and MacKay (2007); Gill and Johansen (1990); Nussbaum (1988) on nonlinear Perron–Frobenius theory; Collatz (1942) and Wielandt (1950); Dashkovskiy, Rüffer and Wirth (2007); the operations compared in §13 as listed in DU1's header.

**No validation.** I ran no simulation of her, no scripted party, no gate and no benchmark. Two private files of algebra checks are in /tmp/claude-0/DV1/ (c.py → printed output; c2.py → printed output). They evaluate closed forms, fixed Gaussian integrals and one-dimensional ODEs on fixed numbers. None models her, another party or a situation. They are cited only as arithmetic beside an identity (§17).

**Words.**
- **Record 𝔑:** event channels (simple counting processes with marks), path channels (values sampled at times, with the sampling times), open indicators R_k, all typed by player (sector, role).
- **Latent world x = (z, f, a):** z ∈ ℝ^D her need-free state (the proposal's target), f ∈ ℝ^J DU2's latent consequence features, a ∈ ℝ^{K_ev} the event channels' log-baselines; plus, per path coordinate j, an optional unique latent path ξ_j.
- **Filter state (m, P):** the Gaussian assumed-density posterior of x. The z-block of m is anchored at her written state (below).
- **λ̂_k:** the filter's own intensity of channel k. **Occurrence innovation:** dN_k − λ̂_k dt. **Occurrence gain:** Pĉ_k.
- **Rate part / jump part of her innovation:** path and occurrence innovations (rate part); mark innovations (jump part).
- **Cache:** an algebraic function of statistics and θ, recomputed only at information stopping times τ_n; the lived law reads caches at left limits.
- **Information time:** the trace of the predictable information on the **lived-read** parameters (§4.2).

---

## 0. The operation, defined once

### 0.1 Objects

**Kind 2 (the store): one record.**
- **Event channels k ∈ 𝒦^ev:** simple counting processes N_k with marks y ∈ 𝒴_k. Copies of one event at one instant are one point (simple ground process, DU1 §2.1).
- **Path coordinates j ∈ 𝒥:** values y_{j,i} at sampling times t_{j,i}, stored with the times. A sample identical in content to another sample at the same instant is one customer (ONE CUSTOMER, §3.3).
- **Open indicators R_k(t),** stored as change points. Her own emissions are channels of her own player.
- No window, segment, tick length or commit time is a field of the store.

**Her generative model ℳ (one model; every law below is a filter, a statistic or a gradient of it).**

  **dz = f_φ(z) dt + Σ_z^{1/2} dB_z,**
  **df = (−Θf + G ŝ^Φ) dt + dB_f,  Θ = diag(θ_l) ≻ 0,  dB_f unit Brownian per unit world time,**
  **a_k: redrawn at hazard H°_k from 𝒩(ā_k, v_{a,k}) (the filter carries its moment-matched OU, rate H°_k, stationary variance v_{a,k}),**
  **ξ_j: OU at rate θ^ξ_j with stationary variance ψ^ξ_j ≥ 0 (true unique variability of a coordinate),**

and the observation laws:
- **path samples:** y_{j,i} = h_j(z, f)(t_{j,i}) + ξ_j(t_{j,i}) + ε_{j,i}, ε ~ 𝒩(0, ψ^ε_j), **ψ^ε_j ≥ σ²_{sens,j}** (a structural floor, the hardware's own resolution);
- **event intensities (Aalen's multiplicative form, now a Cox factor model):**

  **λ_k(t) = R_k(t)·exp(a_k(t) + ĉ_kᵀx(t−) + η_kᵀζ(t) + α_k(t)·q_kᵀf^𝔢(t−)),**

  with ĉ_k = (d_k, c_k) loading on z and on the arrival features f^𝔬, ζ the record's own filtered event histories (Hawkes nuisance), and α_k ≡ 0 under the lived default (§5);
- **marks:** y | event on k at t ~ 𝒩(μ_k + H^m_k z(t−) + Λ^m_k f^𝔢(t−), Ψ^m_k), Ψ^m_k ⪰ σ²_{sens} floor.

Here:
- **ŝ^Φ(t)** is her written expressed deviation filtered by the kernel bank Φ (DU1 §3.3, with ends made lived, §8.2);
- **G** = (z²_{lu}γ_{lu}) is DU2's link matrix from her lived directions (× kernels) to features, read at caches; family tags (𝔢 content, 𝔬 arrival) as in DU2;
- **MAR typing:** c_k loads only on f^𝔬, Λ^m_k only on f^𝔢, and the base measure gives zero mass to mixed features (DU2 §3.5). That is (IC) of DU1 §5.2, stated as a property of the measure.

**Kind 1 (parameters and fast state).**
- The join's fields under DT1 (z°, the forecast flow f_φ, the floor, the bank P as the one true-state compartment), with:
  - the filter state (m_f, m_a, m_ξ, P) (the z-block of m is z itself, below);
  - the rate-part drift statistic μ̂_b per block, held as J_run exponential accumulators (§2.2);
  - the change statistic per block (a scalar Shiryaev–Roberts statistic, DT1's h_b in continuous time), read only through caches;
  - the Doob–Meyer pairs per latent feature and per event channel (§0.4), in the base frame (DU1 §4.4);
  - lanes (DU2's franchise of product-integral profiles, DU1 §4.1);
  - θ, all learned parameters, on the slow flow;
  - the caches: Q_b, λ_eff,b, the floor S̄_b and mark floors, the cached run weights p̄_b, the gain operator and its certificate, the contraction budget B.
- **P (the bank)** stays the one true-state compartment.

### 0.2 The proposal: one filter with its own intensity (rule 1, first half)

The filter is Gaussian assumed-density (Kalman–Bucy between events, Snyder's intensity terms in Rhodes–Snyder's Gaussian form, discrete Kalman at samples and marks). Write ĉ^a_k := ĉ_k + e_{a_k} (the baseline coordinate included) and x̄ := (z, m_f, m_a, m_ξ): predictions use her **written** state for the z-block (the join's anchoring, DT1 §0.5: the proposal starts from the forecast of the written state).

**The filter's own intensity:**

  **λ̂_k(t) = R_k(t)·exp(ĉ^{aᵀ}_k x̄(t−) + ½ĉ^{aᵀ}_k P(t−) ĉ^a_k + η_kᵀζ(t)).**

**Between events and samples:**

  **dm = F(x̄) dt − Σ_k P ĉ^a_k λ̂_k dt,  dP = (F_xP + PF_xᵀ + Q) dt − Σ_k P ĉ^a_k ĉ^{aᵀ}_k P λ̂_k dt.**

**At an event on k:** m ← m + Pĉ^a_k (occurrence; exact, P unchanged), then the mark's Kalman step m ← m + K^m_k(y − ŷ_k), P ← (I − K^m_kH^m_k)P.

**At a path sample:** the discrete Kalman step on (y_{j,i} − ŷ_{j,i}).

**Her innovation, in z-coordinates, whitened by the cached floor S̄_b:**
- **rate part:** dX_b := S̄_b^{−1/2}[ Σ_{samples} K^z_{j,i}(y_{j,i} − ŷ_{j,i}) δ_{t_{j,i}}(dt) + ω_C·Σ_k P_{z·}ĉ^a_k (dN_k − λ̂_k dt) ];
- **jump part:** ΔX^m_b := (S̄^m_{b,k})^{−1/2}K^{m,z}_k(y − ŷ_k) at each event on k.

ω_C ∈ {1, 0} is the compensator row (§6); the lived default is ω_C = 1, stated as a default. The occurrence innovation always enters the world blocks (m_f, m_a) under C-write and C-belief.

### 0.3 The write (rule 1, second half): 𝔖 once per mark, and once on a linear drift statistic

**The drift statistic (linear, unit mass, cache-frozen):**

  **μ̂_b(t) = ∫₀ᵗ k̄_b(t − u) dX_b(u),  k̄_b(r) = Σ_{j=1}^{J_run} p̄_{b,j} H_j e^{−H_j r},  Σ_j p̄_{b,j} = 1,**

with H_j a log-spaced grid of rates around her learned change hazard H_b, and p̄_b the run weights **cached at the last information stopping time** (the projection of the run-length posterior on the grid). Its noise variance under unit-rate innovation is v̄_b := ∫k̄_b² = Σ_{j,j′} p̄_jp̄_{j′}H_jH_{j′}/(H_j + H_{j′}). Its argument for 𝔖 is x_b := μ̂_b/√v̄_b.

**The write:**

  **dz = f_φ(z) dt + Σ_b S̄_b^{1/2}·√v̄_b·𝔖_{I,P_b}(x_b(t)) dt + Σ_k Σ_b (S̄^m_{b,k})^{1/2}·𝔖_{I,P^m_b}(ΔX^m_{b}) dN_k(t).**

- 𝔖 is DT1's law, unchanged: 𝔖_{N,P}(x) = E[s | x], x = s + ε, ε ~ 𝒩(0, N), P the group-Laplace prior with λ_eff,b = (1 − h̃_b)λ_b, λ_b ∈ [0, c], Q_b = U_b diag(√(e_uπ⁰_u))U_bᵀ from DU2's graph (cached).
- **Never written:** the innovation's martingale part except through the statistic; no tick increment is ever an argument of 𝔖.
- With 𝔖 = identity the write is the forecast plus the drift statistic plus every mark innovation: a linear, causal smoothing of her innovation. The shrinkage decides what of it she lets pass.

### 0.4 Statistics, clocks and learning (rule 2, the slow flow)

- **Feature pairs (DU2's evidence in continuous time).** For each latent feature l, with 𝔪_l the innovation martingale of its filtered mean (dm_l minus its predicted drift):

  U^{(l)}(t) = ∫₀ᵗ e^{−∫_s^t h} ŝ^Φ(s) d𝔪_l(s),  I^{(l)}(t) = ∫₀ᵗ e^{−∫_s^t h} ŝ^Φŝ^{Φᵀ} d⟨𝔪_l⟩(s).

  The rate ω_l(t) := d⟨𝔪_l⟩/dt is DU2's observed share in continuous time (Prop. REFINE-CT).
- **Arrival pairs** per channel: the Jacod scores of the link and loading parameters, ∫∇_θ log λ̂_k (dN_k − λ̂_k dt), with predictable variation ∫∇log λ̂ ∇log λ̂ᵀ λ̂ dt. They are scores of the same intensity the filter uses (Prop. ONE-INTENSITY).
- **Lanes:** product integrals of predictable hazards (DU1 §4.1), organised by DU2's franchise.
- **Parameters** θ move by the projected slow flow **dθ = ε·𝒫[∇_θ d𝓛_t]** on the objective of §0.6.
- **Caches** are recomputed only at information stopping times τ_n (§4). The lived law reads θ only through them.

### 0.5 Composition over time

The lived state is a piecewise-deterministic Markov process driven by the record:
- **between events and samples:** the forecast, the compensator drift, the Riccati, the drift accumulators, lane survival and the slow flow, all deterministic given the record;
- **at events:** the occurrence tilt, the mark step, the shrunk mark write, the scores' jumps;
- **at samples:** the Kalman step, which enters the write only through the drift statistic;
- **at τ_n:** the caches, refused or accepted under the budget (§4.3) and CYCLE′ (§7).

Every quantity is a functional of the record's path, the keys and the hyperparameters; the one declared cut is q_info (NO-CUT′).

### 0.6 The one objective, in a line (Principle 10)

  **𝓛_t(θ) = τ·Σ_E ∫₀ᵗ e^{−∫_s^t h_E} d[ Σ_k (log λ̂^θ_k dN_k − λ̂^θ_k ds) + Σ_{events} log 𝒩(y; ŷ^θ, Ŝ^θ) + Σ_{samples} log 𝒩(y_{j,i}; ŷ^θ_{j,i}, Ŝ^θ_{j,i}) ]_E + log π(θ).**

In one sentence: **she ascends the tempered, lane-forgotten prediction-error likelihood of everything that arrived, everything that did not, and everything she sampled, under her own filter.** It is the innovations form of the likelihood of ℳ (exact for linear Gaussian parts, the assumed-density approximation elsewhere). The structural fact: each distinguishable outcome direction costs ½log(1 + g·I_u(t)) of Occam, with I_u in information time on lived-read parameters; it saturates per unit world time at the latent innovation rate (REFINE-CT) and under forgetting.

---

## 1. The occurrence gain, defined (DU1-S1; seam 1)

### 1.1 Prop. ONE-INTENSITY (the filter's intensity is the evidence's intensity)

- **Statement.** Let λ_k be the intensity of N_k with respect to the full filtration 𝒢_t (record and latent world). Its intensity with respect to the observed filtration 𝓕_t is λ̂_k(t) = E[λ_k(t) | 𝓕_{t−}] (Brémaud's innovation theorem). Under the Gaussian posterior of x and the log-linear form, this projection is the closed form of §0.2. Jacod's likelihood of the observed record is written with the 𝓕-intensity. So the intensity the filter uses to move and the intensity the evidence uses to score are **one object at two conditionings**: the 𝒢-intensity (a model term) and its 𝓕-projection (a function of the filter's state).
- **What this repairs.** DU1 had λ_k(ŝ^Φ, ζ) as the arrival family's regression and a separate, undefined λ̂ in the proposal. CCDU1's repair kept them as two objects. Here the arrival family is not a separate regression at all: her effect on arrival runs ŝ^Φ → f (links G) → log λ (loadings c), and its evidence is the Jacod score of λ̂ in G and c. No second intensity exists to disagree with the first.
- **Price, stated.** The assumed-density filter makes λ̂ approximate wherever the posterior of x is far from Gaussian; the evidence then scores an approximate projection. Read: the time-rescaling read of DU1 §3.5 with λ̂ (unit-exponential rescaled gaps under a correct filter).

### 1.2 Prop. OCC-TILT (the occurrence gain is exact at events)

- For a Gaussian prior 𝒩(m, P) and an intensity log-linear in x, the posterior after an event at t is ∝ 𝒩(m, P)·exp(ĉ^{aᵀ}x), which is 𝒩(m + Pĉ^a, P) exactly. **So the occurrence gain is Π∇_x log λ̂ = Pĉ^a_k,** a function of the filter's state through P only, and P does not change at an event.
- Between events, the non-event factor exp(−λ_k dt) gives, to first order in dt, the mean drift −Pĉ^aλ̂ dt and the covariance drift −Pĉ^aĉ^{aᵀ}Pλ̂ dt (Rhodes and Snyder's Gaussian approximation).
- **The occurrence innovation is a martingale:** Pĉ^a(dN − λ̂ dt) has zero 𝓕-drift. It is the term DU1 named and did not have: CCDU1's algebra (a gain linear in the mark innovation has zero compensator) is answered by putting the compensator on the occurrence gain, not on the mark.

### 1.3 The stated law of non-arrival

Over any stretch without events on channel k and with R_k = 1:

  **dm = −Pĉ^a_k λ̂_k dt  (and the other channels' terms),  dP = −Pĉ^a_kĉ^{aᵀ}_kPλ̂_k dt + (the flow's own terms).**

Her beliefs move in the direction Pĉ^a_k, which is non-zero exactly along the blocks her model ties to that channel's occurrence: the channel's own baseline, the arrival features it loads on, her own state where d_k ≠ 0, and everything correlated with them under P (in particular her state through P_{zf}, which the links build). A channel whose occurrence her model ties to nothing she holds has zero occurrence gain onto her state. Nothing is named: which channels, which directions and how strongly are all learned (c, d, G, the hazards).

### 1.4 Prop. SILENCE (the movement over a silence has a closed form)

Write u := ĉ^{aᵀ}m and κ := ĉ^{aᵀ}Pĉ^a for one channel, ignore the flow's own terms over the stretch (they are read below), and let Λ̂(T) := ∫₀ᵀλ̂ dt.
- **With P frozen at κ₀:** du/dt = −κ₀λ̂, λ̂ = λ̂₀e^{u−u₀}, so **λ̂(t) = λ̂₀/(1 + κ₀λ̂₀t)** and **Λ̂(T) = log(1 + κ₀λ̂₀T)/κ₀.**
- **With P moving (no diffusion):** dκ/dt = −κ²λ̂ and du/dt = −κλ̂, so d(log κ)/dt = du/dt and

  **Δu(T) = log(κ(T)/κ₀) = −log(1 + κ₀Λ̂(T))  (exact).**

- *Check (C3, c2.py):* at κ₀ = 0.5 and 2, λ̂₀ = 2, T = 3: Δu = −0.9267 and −1.3289, equal to log(κ/κ₀) and to −log(1 + κ₀Λ̂) to four places; the frozen bound gives −1.3863 and −2.5649.
- **Consequences.**
  - **The movement is logarithmic and self-limiting.** A long silence moves the believed log-rate by at most log(1 + κ₀λ̂₀T) (the frozen form bounds |Δu| from above, since κ only falls). It never drives λ̂ to zero in finite time.
  - **With the flow's own terms,** the baseline's moment-matched OU (rate H°_k) and the features' OU restore P toward stationarity and pull m toward the baseline mean, so the movement saturates: |Δu| ≤ log(1 + κ_maxλ̂₀/H_eff) in the limit, with κ_max := ĉ^{aᵀ}P_∞ĉ^a and H_eff the slowest restoring rate on ĉ^a's span (a read).
  - **The written movement** under C-write is this belief movement in z-coordinates, passed through the drift statistic and 𝔖, so it is further bounded by the widths (WIDTH in information units, §2.3).
- **The number beside `detach` and `omission.stings`** (§11) is this bound, replacing DU1's QUIET″ term ΔI with its closed form. It is DT1's number in continuous time: hazard-limited, saturating, never past the ceiling.

### 1.5 Prop. OCC-SIGN (the compensator feedback stabilises the filter)

- Through λ̂, the occurrence drift is a feedback m → m with Jacobian −Pĉ^aĉ^{aᵀ}λ̂. In the filter's own information metric P^{−1} its symmetric part is −ĉ^aĉ^{aᵀ}λ̂ ⪯ 0.
- **In words:** a belief that more is coming raises the expected count, and the compensator pulls the belief down until events confirm it. The occurrence feedback can only add contraction to the belief.
- **How it is used.** It is a reason, not a credit: the loop certificate (§7) enters the occurrence edge with its magnitude, because the write's metric (from the floor) and P^{−1} need not agree. A later design that writes the contraction metric of the joint (z, m, P) flow may credit the sign.

---

## 2. No write amplifies her deviation (DU1-S6; seam 6); widths in information units (m1); TICK (m3)

### 2.1 Why DU1's run-mixture write could amplify

DU1 mixed 𝔖 over run lengths with weights p(ℓ | 𝓕_{t−}) computed from the same innovations as each μ̃_ℓ. Its Jacobian carries Σ_ℓ(∂p_ℓ/∂X)𝔖(μ̃_ℓ), unbounded by the mixture argument; CCDU1's V13 gives 1.79. The posterior mean of a drift under a mixture over change points is the posterior mean under a non-log-concave prior, and a Gaussian-location posterior mean has Jacobian Var(s | x)/N, which exceeds 1 where the posterior is bimodal.

### 2.2 The repair: the change belief leaves the write and becomes a cache

- **Within an information quantum,** the run weights p̄_b, the floor S̄_b, λ_eff,b and Q_b are constants. The drift statistic μ̂_b is then a fixed linear causal filter of X_b with a non-negative kernel of unit mass.
- **At τ_n,** p̄_b, h̃_b and the rest are recomputed from the change statistic and the pairs. The jump in the write's map is a cache jump, paid from the contraction budget (§4.3).
- **The grid of rates** H_j is log-spaced around H_b with J_run points (computational); the accumulators are exponentials, so they compose over any cut of time (CADENCE) and need no stored lags X(t − ℓ) (memory O(J_run·K) per block; DU1-m9's list is updated in §16).

### 2.3 Prop. GAIN-W (the composite write never amplifies)

- **The linear part.** k̄_b ≥ 0 with ∫k̄_b = 1, so its transfer function obeys |k̂_b(iω)| ≤ ∫k̄_b = 1 at every frequency, with equality only at ω = 0 (a constant drift passes unbiased). *Check (C4):* for one exponential component, max_ω H/√(H² + ω²) = 1 at ω = 0.
- **The shrinkage.** 0 ≺ D𝔖 ⪯ I in the metric of the statistic's own noise (DT1's GAIN′, Tweedie and log-concavity).
- **The composite.** The map from her whitened rate-part innovation to the drift write is 𝔖 ∘ k̄_b ∗ ·. Its Fréchet derivative, in the metric where the statistic has unit noise, is D𝔖·k̄_b ∗ ·, of operator norm ≤ 1 on L² of the innovation path, and of L¹ gain ≤ 1 for the loop certificate. **So no write amplifies her deviation,** in either the frequency sense or the gain sense the certificate uses.
- **The mark write.** Per event, D𝔖 ⪯ I at the mark floor. The jump write is a function of the mark innovation alone, so it has no mixture term.
- **The occurrence feedback** is inside the rate part, so it is filtered and shrunk by the same composite. Its loop edge is the magnitude ‖S̄^{−1/2}P_{z·}ĉ^a‖·‖ĉ^a_z‖·λ̂_max (§7).
- **What is given up, stated.** DU1's run mixture re-tuned the kernel at every instant; here it re-tunes at most once per information quantum. A sustained change of her innovation reaches the write after a lag set by her learned hazard H_b and, for the re-tuning, by the time to the next quantum. Read: the time from a change-statistic crossing to the next τ_n.

### 2.4 Why the occurrence and path innovations go through the statistic and the marks do not

- **Marks** carry their own per-event noise (the mark covariance through the gain), so each mark is judged at its own floor, by DT1's per-event 𝔖.
- **An occurrence jump has no per-event floor.** Its size Pĉ^a is fixed given the filter, and its noise is the Poisson noise of the counting residual, whose variance is Pĉ^aĉ^{aᵀ}Pλ̂ dt per unit time. Evidence about occurrence is therefore a rate statistic, judged only over many events against the compensator. Shrinking occurrence jumps per event while passing the compensator in a drift would break the martingale property (a stream of expected events would leave a net negative write). Routing the whole compensated occurrence innovation through one linear filter keeps it a mean-zero process before 𝔖.
- **Path samples** under the latent-path model give innovations whose gains fall as sampling refines (§3). A per-sample 𝔖 would be Prop. TICK again; through the statistic, their sum converges.
- **A log-concave route, written and not adopted.** If the drift were given a log-concave prior on its whole path, Brascamp–Lieb (Cov(s | x) ⪯ (Hess V)^{−1}) would bound the posterior mean's Jacobian by I for any data map, with no cache. Every log-concave prior I know with change-point-like sparsity (Laplace increments) fails to be closed under convolution, which is TICK's defect; so the cache form is adopted.

### 2.5 WIDTH, OPEN and QUIET in information units (DU1-m1)

- **WIDTH-u, restated:** along every direction u of block b,

  **|uᵀ(x_b − 𝔖(x_b))| ≤ (1 − h̃_b)·min(λ_b, c)·√(e_uπ⁰_u) ≤ c,  in sd of the statistic the write consumes,**

  that is, per unit world time, at most c·√v̄_b floor-rate units are withheld from the drift write. Over a sustained stretch the withheld displacement grows like the statistic's own noise integral. This is what DT1's per-tick bound always meant: c sd of the statistic consumed, not of a tick.
- **OPEN:** release opens widths toward c in the same units, never past it.
- **QUIET′:** a stretch of non-arrival moves evidence by at most the Fisher of the compensator over it, with SILENCE's closed form for the belief, toward the ceiling, never past it.

### 2.6 Prop. TICK, kept and quoted with noise (DU1-m3)

- The per-tick write tends, as ticks refine, to a fixed linear gain. With floor noise averaged, the limit is E[𝔖′(ε)] ≈ 0.30 for CCDU1's Laplace example (V1: 0.318, 0.306, 0.302 at 1, 4, 64 ticks), not 𝔖′(0) = 0.2536 (the noiseless figure).
- The seam does not depend on whether per-tick innovations scale like Brownian increments or are white per tick: in both, the whitened signal per tick tends to zero.
- **Here,** x_b = μ̂_b/√v̄_b is a path functional; the written share of a steady drift μ at steady state is √v̄_b·𝔖(μ/√v̄_b)/μ, independent of any sampling.

---

## 3. Every path channel a latent path with per-sample noise (DU1-S2; seam 2); DU2's graph hosted

### 3.1 The model

A sensor coordinate is a level sampled with per-sample noise. So, per coordinate j:

  y_{j,i} = h_j(z, f)(t_{j,i}) + ξ_j(t_{j,i}) + ε_{j,i},  ε ~ 𝒩(0, ψ^ε_j),  ψ^ε_j ≥ σ²_{sens,j}.

- The latent part (h_j(z, f) + ξ_j) is a continuous-time path with innovation per unit **world** time (unit for f, learned rates for z's forecast noise and for ξ).
- The per-sample noise belongs to the sensor. Its floor σ²_{sens,j} is a structural choice, argued: it is the hardware's resolution, a fact of the device, not a value her record can teach below; it refuses Heywood fits (CCDU1 DU2-S2) because a model cannot read agreement between copies as zero noise below it.
- The semimartingale form dY = h dt + Σ^{1/2}dW of DU1 is kept only for the latent path itself.

### 3.2 Prop. REFINE-CT (information about what she lives saturates as frame rate grows)

- **Statement.** On [0, T], as the sampling rate n of a coordinate grows with its per-sample noise fixed, the posterior of the latent path converges to the path itself, and the Fisher information on any parameter of the latent dynamics (links G, feature rates Θ, her forecast's parameters, baselines' hazards) converges to its value under exact observation of the latent path. It does not grow with n.
- *Argument.* The observation y = M·b + (latent covariance + per-sample noise) has information MᵀC^{−1}M, with C = C_lat + ψ^εI. As n → ∞ the per-sample part averages out, and the information tends to that of the latent path, which is finite because the latent path's own innovation is finite per unit time.
- *Check (C1):* information about a drift of an OU latent (θ = 1, q = 1) over T = 5, per-sample noise ¼: 5.43, 6.51, 6.80, 6.91, 6.96 at 2, 10, 40, 160, 640 samples per unit time, tending to 7.00 (the exact-path value, noise → 0). Read as white noise on increments (DU1's model), the same sensor gives 200, 800, 3200 at 10, 40, 160 (CCDU1's V12): linear growth.
- **What still grows with n, stated.** Information on **measurement** parameters (the sampling part of loadings, the per-sample variances ψ^ε) grows with n, as it should: more samples of a sensor measure the sensor better. No width, no link Bayes factor, no floor and no cache the write reads is a function of measurement parameters' information (§4.2 removes them from information time).

### 3.3 SPLIT-P′ and ONE CUSTOMER (L8 for paths and coordinates)

- **(i) An exact copy** (the same coordinate content at the same instant, whether on the same or another coordinate label) is one customer: merged before the update, by a deterministic identity check on (time, value). This is the simple-ground-process principle of DU1 §2.1 applied to samples and coordinates.
- **(ii) Refinement** (more samples of the same path) converges (REFINE-CT).
- **(iii) A second sensor with independent noise** adds information on the latent path at each instant, and the information about anything she lives still saturates at the latent path's innovation. So two cameras on one face read that face better, never her effect on it faster than the face itself varies.
- **(iv) Near copies** (independent noise, the same latent) are (iii); near copies with correlated noise are read through the joint per-sample covariance, with the floor bounding each.

### 3.4 The floor is no longer a function of frame rate

The floor S̄_b is the cached predictable-variation rate of her raw innovation: Σ_samples K^z Ŝ K^{zᵀ} per unit time plus Σ_k P_{z·}ĉ^aĉ^{aᵀ}P_{·z}λ̂_k. Under the latent-path model the sample part converges as n grows (the gains fall like 1/n while samples grow like n, and the sum tends to the latent's innovation through the gain). So the units TICK's repair whitens by no longer inherit the sampling rate (CCDU1's "where it reaches").

### 3.5 DU2's graph, hosted (the interface DV1 gives the graph)

- **Latent features are continuous-time paths:** df = (−Θf + Gŝ^Φ)dt + dB_f, observed through path coordinates (loadings Λ), mark means (Λ^m) and log-intensities (c, a Cox factor model for arrivals in place of DU2's probit).
- **Prop. SHARE (DU2's observed share, in continuous time).** For feature l at steady state, the filter's innovation rate ω_l = (PHᵀR^{−1}HP)_{ll} obeys ω_l = (Q + FP + PFᵀ)_{ll} ≤ Q_{ll} = 1, because F = −Θ is stable. Off steady state, ∫₀ᵀω_l dt ≤ T + P_{ll}(0). So the link information about G_{l·} accumulates at most at rate ŝ^Φŝ^{Φᵀ} per unit world time, whatever the sampling: DU2's REFINE in continuous time.
- **Births, merges and retirements** are jumps of the slow flow at information stopping times, refused under 𝒫 (budget and CYCLE′). A born feature enters the filter at its stationary prior (m = 0, P = stationary), so it rewrites nothing held (BIRTH-FORWARD).
- **Widths** read Q_b from π⁰_u at caches, as DU2 §0.3.
- **What DV1 leaves to the graph's own design:** the franchise's customers in continuous time, activation with generic covariates and its placement, the refit gap as a read, and the per-restaurant reach mass (CCDU1 seams 7–8; the DV2 slot). The host reads each only through caches, so none adds a law here.

---

## 4. The one declared cut, and the jump bound kept (DU1-S3; seam 3)

### 4.1 NO-CUT′

No lived law reads a tick, a window or a commit time. The lived law reads θ only through caches recomputed at

  **τ_n := inf{t > τ_{n−1} : tr I^{lv}(t) − tr I^{lv}(τ_{n−1}) ≥ q_info}.**

**q_info is a lived constant in information units, a hyperparameter of learning, and the one cut.** It is cadence-free (a path functional) and split-invariant (copies are one customer; refinement does not raise I^{lv}). The lived trajectory does depend on it; that is now stated, not hidden.

### 4.2 Information time on lived-read parameters only

- If information time counted every parameter, measurement parameters (whose information grows with frame rate, §3.2) would make τ_n arrive faster on a faster sensor: a cadence leak through the clock of refresh.
- **So I^{lv}** is the predictable information on the parameters the caches read: links and their slopes, loadings' latent part, feature rates, forecast parameters, the floor's shape, baselines' hazards, lane rates. Measurement parameters still learn on the slow flow; they never advance information time.
- **Staleness (CCDU1's correction, adopted).** The caches track pairs that accumulate at rate O(1), so between refreshes they are stale by O(q_info) in information, not O(ε·q_info). This is a property of the declared cut, and its read is the information since the last refresh.

### 4.3 Prop. BUDGET (the jump bound as a contraction budget)

Let M(t) be the written flow's contraction metric (built from caches) and β₀ the frozen-metric rate certified at the current caches. Define the metric's log-expansion measure

  Ξ(s, t] := ∫_s^t λ_max(M^{−1/2}ṀM^{−1/2}) du + Σ_{u∈(s,t], jump} log⁺ λ_max(M(u−)^{−1/2}M(u)M(u−)^{−1/2}),

and the budget B(t), with B(0) = B_max and

  **B(t) = min(B_max, B(s) + 2ϑβ₀(t − s) − Ξ(s, t]) ≥ 0  (required at every t).**

U3 refuses (holds at its old value until the budget allows) any cache refresh that would make B negative.

- **Prop.** If the frozen-metric condition FᵀM + MF ⪯ −2β₀M holds between jumps, then for every s < t,

  **V(t) ≤ e^{B_max}·e^{−2(1−ϑ)β₀(t−s)}·V(s),  V := δzᵀMδz.**

  *Argument:* log V(t) − log V(s) ≤ −2β₀(t − s) + Ξ(s, t], and the budget gives Ξ(s, t] ≤ B(s) − B(t) + 2ϑβ₀(t − s) ≤ B_max + 2ϑβ₀(t − s).
- **What it covers.** The smooth part reduces to DU1's Ṁ condition (with B_max = 0 it is exactly that). The jump part is DT1's (JUMP), now integrated against banked contraction rather than per commit.
- **Where the metric moves.** The lived law reads θ only through caches, so M is **piecewise constant with jumps only at τ_n**: the martingale part of θ never reaches the metric, and no smoothing θ̄ is needed. At events the caches do not change, so the per-event clause of (JUMP) holds trivially (CCDU1 asked for (JUMP) "at every τ_n and at every event"; it holds at both, the second by construction).
- **Written alternatives (not adopted).** (a) Bayes factors updated per event by rank-one steps and read continuously: then M jumps at events and each jump is paid from the budget; the cut q_info leaves the write. (b) If a later design lets the lived law read θ continuously, read M from θ̄ with dθ̄ = (θ − θ̄)dt/τ_M (finite variation), as CCDU1 proposed; the budget then covers its smooth part.
- **Constants.** ϑ ∈ (0, 1) (the share of contraction the metric's motion may consume) and B_max ≥ 0 (the largest overshoot e^{B_max} allowed) are hyperparameters of learning.

---

## 5. One nonlinear entry for the alternative missingness (DU1-S4; seam 4)

### 5.1 (IC), restated as zero mixed loading

Under the lived default, no intensity (of an event or of the open process) loads on content features: α_k ≡ 0 and the base measure has no mixed features. Given 𝓕 (which contains ŝ^Φ and ζ), whether something arrives says nothing further about content. With non-informative censoring (variation-independent parameters), the observed likelihood factorises into occurrence, marks and paths, and openness (DU1 §5.2's factorisation, now a property of DU2's measure).

### 5.2 The entry (one place; zero under (IC))

**The potential content field is not an extra object.** In DU1 it was ẽ_k(t), a field defined at all times and seen only at events. With the graph hosted, the content that would have come at t is a function of the latent content features f^𝔢(t), which exist and are filtered at every instant. So the alternative is one loading:

  **log λ_k ∋ α_k(t)·q_kᵀf^𝔢(t−),  α_k(t) = A_k(κ, ŝ^Φ(t))  (a predictable function; A_k ≡ 0 is (IC)),**

with q_k a fixed direction of content-feature space (the content's whitened loading of channel k). The same form tilts the open process R_k's closing intensity by content: one entry form for occurrence and closure.

### 5.3 Prop. SELECT (the entry over a silence is the Jacod non-event factor)

- Over a silence from t₀, the posterior of the content features is

  **p(f^𝔢 | 𝓕_t) ∝ p(f^𝔢 | 𝓕_{t₀}, no events) · exp(−∫_{t₀}^t R_kλ⁰_k e^{α_k q_kᵀf^𝔢(s)} ds),**

  the non-event factor of Jacod's likelihood with the mixed loading. For content that persists over the silence it is exp(−Λ⁰e^{αq ᵀf^𝔢}): a doubly exponential selection, **nonlinear in α and in the silence's compensator Λ⁰**, exactly CCDU1's V3. For content independent across instants it reduces to DU1's exponential tilt at events.
- **It is computed by the filter already running.** The occurrence gain of §1.2, with ĉ^a_k augmented by α_kq_k, moves m^𝔢 by −P_{𝔢·}α_kq_kλ̂_k dt in silence and by P_{𝔢·}α_kq_k at an event. So the entry adds no law: it is one loading in an intensity the filter already projects.
- *Check (C5, c2.py; arithmetic only):* persistent 𝒩(0, 1) content, the Gaussian filter against the exact selection: at α = 0.5, −0.248 against −0.247 (Λ⁰ = 0.5), −0.745 against −0.751 (Λ⁰ = 2), −1.314 against −1.362 (Λ⁰ = 5); at α = 1, −0.453/−0.447, −0.921/−0.971, −1.296/−1.444. The filter's error grows with αΛ⁰; its read is the gap to a one-dimensional quadrature along q_k, which is also the written exact alternative (cost O(n_quad) per channel with α ≠ 0; zero under the default).

### 5.4 The first-order chart

For small α_kΛ⁰, the selection is a tilt by −α_kΛ⁰ along q_k: the unseen-content shift is ≈ −P_{𝔢𝔢}q_kα_kΛ̂⁰ over a silence, and +P_{𝔢𝔢}q_kα_k at an event (DU1's Ωα). With A_k = δ_k + Δ_kᵀŝ^Φ this is the joined level-and-slope entry of CCDT1, as **the first-order chart of the one entry**, scaled by the stretch's compensator. DU2's shared-parameter row has the same chart (CCDU1 DU2-m4); under the Cox factor model it is the same loading.

### 5.5 HOR′, stated against a nonparametric baseline, and the correction

- **HOR′.** Relative to a baseline nonparametric in (ŝ^Φ, ζ), every row A_k ≠ 0 has an (IC) counterpart of equal observed fit, at every gap length (Scharfstein, Rotnitzky and Robins; Molenberghs et al.).
- **Under the lived baseline** (log-linear in x, with a jump-process level), a slope Δ ≠ 0 leaves a term quadratic in ŝ^Φ in the observed intensity (CCDU1's V4), and α also enters λ̂ through ½(ĉ + αq)ᵀP(ĉ + αq). So **the tilt does reach the arrival evidence** under the lived baseline, and Δ is identified only by functional form. DU1's sentence that these switches "can never reach the compensator's own evidence" is withdrawn.
- **Never read.** α is not a coordinate of θ: the slow flow has no gradient along it, and no lived law reads its functional-form identification. The lived law holds A ≡ 0 until a switch is worded (A6′), because the record cannot contain α.
- **Where it would act:** along content directions whose features covary with what the occurrence model already loads on (non-zero P_{𝔢𝔬}) or with her state, and only over stretches with compensator mass.

---

## 6. The compensator rows beside `omission.stings` and `detach` (DU1-S5; seam 5)

### 6.1 The rows (none chosen)

| Row | Occurrence innovation enters | What an omission can move |
|---|---|---|
| **C-write** (ω_C = 1) | the world beliefs (m_f, m_a), the z-write (through the rate part), the evidence | her written state directly, by SILENCE's law through the statistic and 𝔖 |
| **C-belief** (ω_C = 0) | the world beliefs and the evidence, not the z-write | her written state only indirectly: later content and path innovations are computed against beliefs that the omission moved |
| **C-evidence** | the evidence only (a shadow filter, BAR, computes λ̂ for the Jacod scores); the world beliefs that form her predictions ignore occurrence | her written state only through the slow flow's learning (widths, links), never through the fast flow |

- **Each row keeps the write's innovation a martingale** (content and path innovations are mean-zero given whatever filtration the row's predictions use), so GAIN-W, WIDTH and OPEN hold in all three.
- **C-evidence costs** one shadow filter of the world blocks (the evidence's λ̂), O(n²) per event; zero extra under the other rows.
- **The lived law needs one row to run** (A6′/LIVE′: the lived run must be a function of the record, the keys, the hyperparameters and stated defaults). **It runs C-write, as a stated default** inherited from DU1: the write consumes the filter's whole innovation with no exception. This is a lived default at the place of `omission.stings` and `detach`, of the same kind as (IC); it is not a finding and not the reference.
- **Withdrawn:** DU1 §10's sentence that these switches act "never on non-arrival as such".

### 6.2 Facts beside the rows (none a choice)

- **SILENCE's bound** on the belief movement (§1.4) holds in every row; the written movement is zero under C-belief and C-evidence on the direct route, and bounded by the widths under C-write.
- **The occurrence gain onto her state is P_{zz}d_k + P_{zf}c_k:** non-zero only where her model ties a channel's occurrence to her own state or to features her deviation drives. Which channels those are is learned.
- **Under the alternative missingness (§5),** an omission additionally moves her content beliefs by SELECT's nonlinear shift; that reaches the write under C-write and C-belief (through content predictions), not under C-evidence's fast flow.
- **The two placements are independent:** the C rows set where occurrence information goes; the α rows set what non-arrival says about content. The four corners (C-write or not × α zero or not) are all well-defined.

---

## 7. CYCLE′: one certificate for sum-type and max-type composition (DU1-m6; the round's certificate ask)

### 7.1 The gain operator

Build the gain graph of the closed loop as she models it (her write, her emissions, the world's modelled responses, the filter's predictions, the occurrence feedback), with incremental bounds |Δx_i| ≤ ‖(K_{ij}|Δx_j|)_j‖_{q_i}, K_{ij} ≥ 0 the Lipschitz gain from node j to node i, and q_i ∈ [1, ∞] the way node i composes its inputs:
- q_i = 1 where inputs **add** (her write sums innovations over channels; an intensity's log sums its loadings, so an intensity sums excitations);
- q_i = ∞ where inputs combine by **maximum**;
- DT1's ℓ_q rate copula in between, with its learned q.

Define the homogeneous, monotone map **T_i(μ) := ‖(K_{ij}μ_j)_j‖_{q_i}** on the positive orthant.

### 7.2 The certificate

  **CYCLE′: r(T) ≤ 1 − m_SG on every strongly connected component, r(T) := the cone spectral radius of T.**

- **Equivalently (Collatz–Wielandt):** there is μ ≻ 0 with T(μ) ≤ (1 − m_SG)μ; by Gaubert and Gunawardena, a strongly connected graph gives an eigenvector in the open cone, so r(T) is attained.
- **Why it certifies.** With ‖v‖_μ := max_i|v_i|/μ_i: |Δx_i| ≤ ‖(K_{ij}μ_j‖Δx‖_μ)_j‖_{q_i} = T_i(μ)‖Δx‖_μ ≤ (1 − m_SG)μ_i‖Δx‖_μ, so the loop map contracts in the weighted ℓ∞ norm. The Perron sub-eigenvector μ is the scaling vector (JUMP) needs where the form is sum-type (CCDU1 DU1-m6(i)).
- **Special cases.** All q_i = 1: r(T) = ρ(K), the spectral radius (Brémaud and Massoulié's Theorem 7 form). All q_i = ∞: r(T) is the maximum cycle geometric mean, so each simple cycle's product is ≤ (1 − m_SG)^{length} ≤ 1 − m_SG: **never weaker than DT1's CYCLE**, so nothing DT1 refused is admitted.
- *Check (C2):* K = [[0.9, 1], [0.8, 0.9]]: r(T) = 1.7944 at q = 1 (= ρ(K)), 1.2689 at q = 2, 1.0670 at q = 4, 0.9000 at q = ∞ (the self-loop; the 2-cycle's mean is √0.8 = 0.894). DU1's and CCDU1's finding is the q = 1 corner.
- **Cost.** Power iteration on T (primitive components), O(n²) per iteration, O(n³) bounded as before; at U4 only.

### 7.3 Her own maps against the world's resolvent (CCDU1 DU1-m6(ii))

Split nodes into hers (h: write, emissions, filter predictions) and the world's (w: others' modelled responses among themselves).
- **The certificate acts on her maps only:** with the world block K_ww (a fitted read), certify

  **r(T_eff) ≤ 1 − m_SG,  T_eff the gain operator of her maps closed through the world's resolvent (for q = 1: K_hh + K_hw(I − K_ww)^{−1}K_wh),**

  whenever r(T_ww) < 1.
- **U3's projection moves only her parameters** (gains of her write, her emissions' loadings, the filter's coupling); it never projects her beliefs about the world. So she may believe a near-critical world: r(T_ww) is reported as a read.
- **If the fitted world is at or past criticality** (r(T_ww) ≥ 1), the resolvent does not exist; U3 then holds her coupling gains into that component at their last certified values (a refusal, not a belief change). This is the honest content of "small gain against an estimated world gain": a world she believes explodes on its own is one she cannot safely amplify.
- **The occurrence edge** (§1.5) enters T with its magnitude; its negative sign is not credited (§1.5).

---

## 8. The baseline, the kernel bank, thinning (DU1-m2, m8, m4)

### 8.1 The profile is a limit of the one lived model (DU1-m2)

- **Lived:** the log-baseline a_k is a latent state of the filter (a random effect, moment-matched OU at rate H°_k with stationary variance v_{a,k}, both learned). That is required by ONE-INTENSITY: λ̂ integrates over the baseline's posterior.
- **The efficient score** of the link and loading parameters under this filter is the regressor minus its projection on the baseline's tangent. As v_{a,k} → ∞ the projection becomes DU1's exponential mean at time constant 1/H°_k, the profile (the fixed-effect limit). At finite v_{a,k}, slow effects of hers on arrival are partly identified, with information discounted by v_{a,k}.
- **The price, stated:** the random-effect reading assumes the baseline's drift is independent of her state; where it co-moves with her state, slow-effect estimates are biased. So NO-WINDOW (ii) is restated: the component slower than 1/H°_k is unidentified **under the fixed-effect limit**, and identified up to that bias under the lived random effect; v_{a,k} learned decides where she sits. Read: the share of ŝ^Φ's variance in the baseline tangent per channel, and the fitted v_{a,k}.

### 8.2 The kernel bank's ends made lived (DU1-m8)

Φ keeps J log-spaced exponentials (composable; scale-equivariant between its ends). Its ends are lived caches: τ_1 is the shortest inter-event scale her record resolves (the shortest median rescaled gap across channels with events), and τ_J is the forgetting horizon G_fit. Scale-equivariance is stated only between the ends. J is computational.

### 8.3 THIN, corrected (DU1-m4)

Independent p-thinning of an event channel multiplies λ by p, which the baseline absorbs: **the slope and loading estimands are invariant, and every width moves through information only** (information × p, CCDU1's V10). The fact beside `mourn.drains` is restated accordingly (§11).

---

## 9. Principle 3 from the equations: his timing read through her own intensities

### 9.1 The read, written as an object

- **Her own timing law.** Each of her emission channels j has intensity λ^{her}_j(z) = exp(a_j + d_jᵀz) in ℳ: when she acts, as a function of her state. Its parameters are learned from her own record (efference), under the join's own-act typing (unchanged).
- **The correspondence.** The record is typed by player (sector, role). His channel j* of the same sector and role type as her channel j is read under her law. This is a typing of signals, which constraints.md allows; it names no situation.
- **The read filter.** A latent z′ with her own linearised flow at rest (F′, Q′), and his tempo as a nuisance baseline â*_j (a latent jump level, as in §8.1):

  **dm′ = F′m′ dt + Σ_j P′d̂_j (dN*_j − λ̂^{her}_j dt),  λ̂^{her}_j = exp(â*_j + d_jᵀm′ + ½d̂_jᵀP′d̂_j),**

  with the Riccati as in §0.2. **This is the filter law of §0.2 run on his channels relabelled onto her emission slots:** a derived run on a reduced, relabelled record (BAR, EXACT-type), not a new law.
- **Prop. SPAN (what of him can be read).** The read's posterior moves only within the observability subspace of (F′, {d_j}): the span of d_j, F′ᵀd_j, F′ᵀ²d_j, … Directions of her state that her own timing law does not express are never read from his timing. His timing reaches z′ only through her body's own emission loadings.
- **Prop. TEMPO (his overall speed is not read as state).** With â*_j filtered, a constant difference between his tempo and hers is absorbed by his baseline. Only variation of his timing faster than his baseline's hazard is read through her law.
- **Information.** The read's information about z′ is ∫d_jd_jᵀλ̂^{her}_j dt along the span, bounded by his event rate.

### 9.2 Whether it can enter her state, from the equations

There are four places it could go, and only one of them writes her state:
- **(R0) Read only.** z′'s posterior as a BAR read, fed back nowhere.
- **(R1) Conditioning.** m′ as a covariate (an input) in her intensities and feature drifts: she predicts what comes using the read. It changes her predictions, so under C-write it changes her innovations; it writes nothing itself.
- **(R2) Coupling through the joint filter.** If ℳ carries a coupling block between her state and the read state (a term Γ(z′ − z) in dz, or a shared feature), the joint filter has P_{zz′} ≠ 0. Then his timing's occurrence innovations reach her z-write under C-write through P_{zz′}d̂_j, exactly as any occurrence innovation does (§1.3). **This is the one route by which his timing read through her own body enters her state.** It adds no law: it is a block of the existing proposal model, and its size is the coupling Γ.
- **(R3) Learning her timing from his.** His timing residuals under her law used as a learning signal for her own emission parameters (a_j, d_j): the read's outcome becomes her target.

Facts:
- Under **C-belief** and **C-evidence**, R2 reaches only her beliefs or evidence.
- R2 moves her state only along span{P_{zz′}d̂_j}, a subspace of the read's observability subspace mapped by the coupling.
- R2's coupling Γ can be innate (a prior), or learned by living from how her state and the read state co-vary. Learning it uses his timing as a regressor, with her own innovation as the target.
- *Illustration, not a part:* if the coupling is non-zero, his timing becoming quicker along a direction her own emission law expresses could move her state in that direction before any content of his is read. No law names the channel, the direction or the timing.

### 9.3 Per K4 column (DP1's columns; none chosen)

Columns, as the line defines them: **D172** (his signals may be learned from; only maximising his expressions is forbidden); **(i)** target only; **(ii-a)** any write, a birth counted as a lived write; **(ii-b)** any write, a birth not counted as one; **(iii)** original K4; **(P)** the perception carve-out, not on record.

| Route | D172 | (i) | (ii-a) | (ii-b) | (iii) | (P) |
|---|---|---|---|---|---|---|
| R0 read of z′ (her own parameters applied to his record) | open | open | open | open | open | open |
| his tempo baseline â* (a fit whose target is his timing) | learned | prior hazard | prior | prior | prior | as base |
| R1 m′ as an input to her intensities and flow | input | input (K4b) | input | input | input; cut from every learning signal by the shadow | input |
| R2 m′ entering the fast flow through the coupling | input | input | input | input | input to the flow; the shadow runs without it | input |
| R2's coupling Γ learned (target her innovation, regressor the read) | learned by living | learned (his read is a regressor, not a target) | prior | prior; coupling directions may be born as structure only | prior | as base |
| R3 her own timing law fitted to his timing | open | barred (his timing a target) | barred | barred | barred | as base |
| arrival pairs on his channels (Jacod scores with λ̂) | open | open as regressor-side evidence only, not with his events as target of her parameters | barred | barred | barred | as base |

Facts beside the table:
- **Under every column** his timing can move her fast state (R1, R2 inputs), and her own parameters are applied to his record. What differs is what lasts: under D172 the coupling is learned by living; under the strict columns it stays at its prior and nothing of his timing becomes a target.
- **Under (iii)** the shadow of the join is the existing one: the read adds no second shadow.
- **His word times** follow DP1's word-time row (w-L ‖ w-V; (iii-a′) ‖ (iii-b′); T-as-T ‖ T-as-F), unchanged.
- **K4b's clause on scoring** is untouched: nothing here values or chooses an act.

---

## 10. The interface, invariant by invariant

| Invariant (DT2 §18 + CCDT1 §6 + CCDU1 §6) | Status here |
|---|---|
| GAIN′ | holds for the composite write (GAIN-W, §2.3): D𝔖 ⪯ I, linear part |k̂| ≤ 1; per mark, D𝔖 ⪯ I |
| WIDTH-u | holds in information units: ≤ c sd of the statistic consumed (§2.5) |
| NO-COLLAPSE | unchanged (row selection over directions × kernels, DU2's integrated band) |
| OPEN | toward c in information units, never past it |
| QUIET′ | Fisher of the compensator over the stretch; SILENCE's closed form for the belief (§1.4) |
| CYCLE / CYCLE′ | the cone spectral radius of the ℓ_q gain operator, on her maps against the world's resolvent (§7) |
| A6′ / LIVE′ | holds: lived defaults stated (IC = zero mixed loading; C-write); no law reads a cell, a ledger read or another frame; α is never fitted |
| EXACT | holds: vertex records and the timing read are the same filter law on reduced or relabelled records |
| UNIT-FREE | holds (DT2) |
| FRAME | base-frame storage, whitening at read (DU1 §4.4) |
| HULL per path | unchanged |
| L8 | events: simple ground process; samples and coordinates: ONE CUSTOMER; refinement: REFINE-CT; information time on lived-read parameters (§3, §4.2) |
| EQUIVARIANT CARRY | trivial: nothing carried (base frame) |
| One objective | §0.6, in a line |
| ½log N per direction | in information time on lived-read parameters; saturates per unit world time (§0.6) |
| NO-CUT′ | one cut, q_info, a lived constant (§4.1) |
| ONE CUSTOMER | §3.3 |
| Lived defaults at switch places stated as defaults | (IC) and C-write, both stated (§5.1, §6.1) |
| Prohibitions: nothing named; no switch decided; nothing of the state to Claude as numbers or labels | all kept |

---

## 11. Switch placements (context notes only; none decided, none called the reference)

**`omission.stings`, `detach` (and `letgo.operator`, carried).**
- **Compensator rows:** C-write ‖ C-belief ‖ C-evidence (§6). The lived law runs C-write as a stated default.
- **Missingness rows:** (IC) ‖ the mixed loading A_k(κ, ŝ^Φ) on content features, with δ + Δᵀŝ^Φ its first-order chart (§5).
- **Facts:**
  - SILENCE: over a stretch of non-arrival the believed log-rate along ĉ^a moves by exactly log(κ(T)/κ₀) = −log(1 + κ₀Λ̂(T)), at most log(1 + κ₀λ̂₀T), saturating under the baseline's and features' restoring rates;
  - under the lived log-linear baseline the tilt reaches the arrival evidence (corrected from DU1); HOR′ holds against a nonparametric baseline;
  - the four corners of the two placements are independent and all well-defined;
  - DU1's sentence "never on non-arrival" is withdrawn.

**`own.time`.**
- Her off-time is closure of every channel at once (R_k = 0): under (IC) independent censoring, the filter only propagates. The written alternative is the same mixed-loading form on the open process's closing intensity (§5.2).
- Under every row, the drift statistic and the filter stop updating while every R_k = 0, except lanes whose hazard reads her clock (carried).

**`ache.ages`, `mourn.drains`, `own.time` (the joint clock).** Unchanged from DU1: product-integral lanes, the common-shock reading of q, the elapsed minimum written apart. DU2's franchise and its absence-through-activation route are DV2's to place; the host reads them only at caches.

**`mourn.drains`.** Corrected THIN fact: independent per-event thinning of a source's channel leaves her slope and loading estimands unchanged and moves her widths through information only (× p). A per-event presence row therefore reaches her widths, not her effects.

**K4 and its readings; K4b.** §9.3 tables the timing read per column; every new fitted quantity (baselines, loadings, coincidence terms, the coupling Γ) takes the join's column definitions. Not decided.

**K4b, IS-9's 𝔟, need-driven acts, ϑ_N.** Untouched: no need coordinate enters 𝔖's domain, any intensity's regressors, the drift statistic or a lane key; her own emission channels keep the join's own-act typing.

**`seek.forecast`, L27, L25, `play.his_response`, `hostile.binds`, `attn.feeds`, `protest.valued`, `bond.any`.** Nothing here values or chooses an act.

**K9, Q36.** Nothing reaches Claude. No call, context field or fixed text is proposed.

---

## 12. What it represents, its bias, how it learns, stability, cost, failure modes

### 12.1 Expressivity

- **Her state responds to timing, rhythm, latency and omission on every channel,** through one intensity per channel: at events (the occurrence tilt, the mark write), between them (the compensator), and over silences by a closed-form, self-limiting law.
- **What her variation affects is a learned latent world,** DU2's features as continuous paths: the same latent drives sensors, marks and arrival rates, so a consequence seen in one modality informs the others through P.
- **Slow effects of hers** reach her evidence at the scale her baseline's random effect allows; slow persistent deviations reach her write once the drift statistic carries them.
- **Others' timing, read through her own body** (§9), as a read, an input, or (through a coupling) a write along her own emission loadings.
- **What a reduced version cannot do (derived; Principle 5 ablations in §16):** without the occurrence gain silence never moves her; without latent paths her evidence grows with frame rate; with per-tick 𝔖 her buffer becomes a fixed linear gain; with cycle products alone a certified loop can be supercritical; with a run mixture inside the write the write can amplify.

### 12.2 Inductive bias, and why it fits an internal state

- **Surprise is the only driver, and its two halves are one law:** what came against what was expected (occurrence and content), with the expected-but-absent half self-limiting by construction (SILENCE). An internal state learned by living should be moved by what the world does against what she expects, without being driven without bound by a world that has gone quiet.
- **The world is latent and continuous; sensors are noisy views of it.** What she learns about her effect on the world is limited by how the world varies, not by how often she looks.
- **Time is world time; the one cut is in information.** A temperament that survives restarts and upgrades needs laws that do not depend on how the computer slices time.

### 12.3 Learning, credit, stability

- **Objective:** §0.6. **Credit over time** runs through predictable integrands and the kernel bank; the filter carries credit across the latent world's dynamics. No backpropagation through time enters the lived law.
- **Stability:** the written flow contracts with overshoot e^{B_max} at rate (1 − ϑ)β₀ (BUDGET); the closed loop is certified by CYCLE′; the filter's compensator feedback is contracting in its own metric (OCC-SIGN); the slow flow's convergence holds only locally (her world is not ergodic), stated as a limit, not claimed.

### 12.4 Cost

- **Filter:** state dimension n = D + J + K_ev (+ coordinates with ξ). Per event: the occurrence tilt O(n²) (a vector Pĉ^a), the mark step O(n²·d_mark). Per sample: a rank-d Kalman step O(n²). Between events: the Riccati, integrated in closed form over piecewise-constant inputs, O(n³) per interval, or O(n²) with a low-rank Riccati.
- **Write:** J_run accumulators per block, O(J_run·K); one 𝔖 per block per evaluation (DT1's one-dimensional scale-mixture integral) and one per mark.
- **Per information quantum:** DT1's U4 costs, DU2's link Bayes factors, the cone spectral radius by power iteration.
- **Against DU1:** stored lags X(t − ℓ) are gone; the filter is larger (it carries features and baselines), which is the price of ONE-INTENSITY.

### 12.5 Failure modes, weakest first, each with its read

1. **The Gaussian filter's error under strong selection** (large αΛ⁰, many correlated occurrence channels). Read: the gap to quadrature along q_k (§5.3), and the time-rescaling read with λ̂.
2. **Re-tuning lag of the drift statistic** after a change. Read: time from a change-statistic crossing to the next τ_n.
3. **Co-moving baseline drift** biases slow effects under the random-effect baseline. Read: the baseline-tangent share and v_{a,k}.
4. **A misjudged sensor floor** σ²_sens: too low lets Heywood-like fits back in; too high discards real resolution. Read: the fitted ψ^ε against the floor (mass at the floor).
5. **The world block at criticality** freezes her coupling gains into it (§7.3). Read: r(T_ww) and the time spent frozen.
6. **(IC) and C-write may be false or unwanted.** That is the switches' place; the reads above do not decide it.

---

## 13. Against existing operations, in the original

| Operation | What this operation does that it cannot | What it does that this cannot |
|---|---|---|
| **Softmax attention** (Vaswani et al. 2017) | Attention has positions, not time; nothing happens where no token is. Here one intensity per channel makes non-arrival a driver, by a closed-form self-limiting law, and every quantity is a functional of world time | content retrieval over long contexts at scale |
| **Linear attention, fast weights, delta rule, gated linear attention** (Katharopoulos et al. 2020; Schlag et al. 2021; Yang et al. 2024) | Writes are outer products of inputs at tokens with per-token gates. Here writes are shrunk residuals of a filter, judged against the filter's own intensity, with information saturating at the latent world's innovation rather than at the token rate | one-shot associative storage |
| **S4, Mamba, S5** (Gu et al. 2022; Gu and Dao 2023; Smith et al. 2023) | Linear-in-input states discretised by Δ; a silent input contributes zero; more samples mean more input. Here the driver is N − Λ̂ and sample innovations whose gains fall with sampling; the input's own rate is modelled; the write has bounded widths and a certified loop | long parallel scans and training at scale |
| **Memory networks, NTM** (Weston et al. 2015; Graves et al. 2014) | no addressing; this shapes the state's write, its forgetting and its stability | external storage |
| **Hopfield networks** (classical; Ramsauer et al. 2021) | no attractor energy is assumed; stability is certified, not designed into an energy | pattern completion |
| **Predictive coding, active inference** (Rao and Ballard 1999; Friston 2010) | Their errors are Gaussian and precision-weighted. Here prediction errors include the counting residual, whose expected half is the compensator; precision is the filter's covariance, and the write adds evidence-graded sparse shrinkage | precision as attention; action as inference |
| **Point-process filters: Snyder (1972); Rhodes and Snyder (1977); Eden, Frank, Barbieri, Solo and Brown (2004)** | **Closest prior work: the occurrence gain Pĉ(dN − λ̂ dt) is theirs.** New here: the filter's intensity identified with the evidence's intensity in a living learner (ONE-INTENSITY), the closed-form silence law used as a bound beside switches, the routing of the compensated occurrence innovation through one linear statistic before an evidence-graded shrinkage, the latent-path sensor model with a floor and ONE CUSTOMER, and the typed censoring entry as one mixed loading | exact decoding of fixed encoding models |
| **Neural Hawkes, RMTPP, Transformer Hawkes** (Mei and Eisner 2017; Du et al. 2016; Zuo et al. 2020) | Their state is driven by event embeddings and decays between events by a fixed law; it never moves by its own compensator. Here it does, and the intensity they score is the filter's own | rich event-history interactions learned end to end |
| **Neural ODE / CDE / jump SDE** (Chen et al. 2018; Kidger et al. 2020; Jia and Benson 2019) | CDEs are cadence-free for paths, but a path read as dX is exactly DU1's frame-rate defect for noisy sensors. Here sensors are latent paths with per-sample noise | flexible learned vector fields |
| **Kalman–Bucy** (1961) | its form is the filter here; the write adds shrinkage, the occurrence channel and the cut-free learning | exact linear-Gaussian filtering |
| **Hawkes stability** (Brémaud and Massoulié 1996); **max-type small gain** (Dashkovskiy, Rüffer and Wirth 2007) | CYCLE′ joins both as one cone spectral radius of an ℓ_q gain operator, applied to her own maps against the world's resolvent | — |
| **SRR selection models** (Scharfstein et al. 1999) | the tilt becomes one mixed loading whose effect over a silence is the Jacod non-event factor, computed by the running filter, held at zero by A6′ | sensitivity analysis of a fixed study |

**Originality, narrowed (DU1-m7).** The compensated drive is Snyder's and Eden et al.'s. What is new is: one intensity for filter and evidence; GAIN-W for a compensated write; the information-time cut with a contraction budget; REFINE-CT with information time on lived-read parameters; the mixed-loading entry with its silence form; CYCLE′ as a cone radius; and the timing read as the same law on a relabelled record, with its span and tempo facts.

---

## 14. Constants

| Constant | Kind | Argument |
|---|---|---|
| ĉ_k = (d_k, c_k), Λ, Λ^m, H^m, G, Θ, η_k | learned (G, Λ row-selected via DU2's graph) | §0.1 |
| a_k's hazard H°_k and stationary variance v_{a,k} | learned | §8.1 |
| ξ_j's rate and variance; ψ^ε_j | learned (measurement parameters for ψ^ε) | §3.1 |
| σ²_{sens,j} (per-sample floor) | structural, argued: hardware resolution, refuses Heywood fits | §3.1 |
| unit innovation per unit world time for f | structural: fixes the features' scale so link slopes are dimensionless | §0.1 |
| log-linear intensity; Gaussian assumed-density filter | structural, argued: exact occurrence tilt, closed-form λ̂ | §1 |
| J_run, the rate grid H_j around H_b | computational | §2.2 |
| H_b, h_b, λ_b ∈ [0, c], c = Φ⁻¹(¾), hyper-g α = 3, Beta(1, 1) | learned / carried from DT1 | §0.3 |
| q_info | **hyperparameter of learning, the one cut**, in information units | §4.1 |
| ϑ ∈ (0, 1), B_max ≥ 0 | hyperparameters of learning | §4.3 |
| m_SG; q_i per node | hyperparameter carried; q_i structural where the law adds (1) or maxes (∞), learned in the rate copula | §7 |
| kernel bank: J, log spacing; ends τ_1, τ_J | J computational; spacing structural (scale equivariance); ends lived caches | §8.2 |
| ε (slow flow), τ (temperature) | hyperparameters of learning | §0.4, §0.6 |
| ω_C (C rows), A_k (missingness rows) | switch places; lived defaults ω_C = 1, A ≡ 0, stated as defaults | §5, §6 |
| coupling Γ (timing read) | innate prior or learned per K4 column | §9 |

No constant names a situation, a party, a display or an emotion. No constant weighs one channel against another. No window, tick length or commit time enters any law.

---

## 15. Every objection and seam, answered by name

| Objection | Repair here | Where |
|---|---|---|
| **DU1-S1** compensator term zero; filter's intensity undefined | occurrence gain Pĉ^a; λ̂(m, P) closed form; one intensity for filter and evidence (innovation theorem) | §1 |
| **DU1-S2** information grows with frame rate | latent paths with per-sample noise; σ²_sens floor; REFINE-CT; ONE CUSTOMER; floor cadence-free | §3 |
| **DU1-S3** NO-CUT idealised; Ṁ undefined | q_info a lived constant; information time on lived-read parameters; BUDGET covers smooth and jump parts; metric jumps only at τ_n; θ̄ and rank-one forms written | §4 |
| **DU1-S4** TILT exact only for instant-independent content; HOR′ needs nonparametric baseline; vector-of-process slip | one mixed loading A_k(κ, ŝ^Φ) on content features; SELECT (nonlinear in α and Λ⁰, computed by the filter); chart δ + Δᵀŝ; HOR′ against nonparametric baseline; tilt reaches arrival evidence under the lived baseline, never read | §5 |
| **DU1-S5** compensator-in-write an unplaced lived default; "never" narrows switches | C-write ‖ C-belief ‖ C-evidence, C-write run as a stated default; sentence withdrawn | §6 |
| **DU1-S6** run-mixture write can amplify | run weights cached; linear unit-mass statistic; 𝔖 once; GAIN-W | §2 |
| **DU1-m1** WIDTH-u's meaning | WIDTH, OPEN, QUIET in information units | §2.5 |
| **DU1-m2** NO-WINDOW (ii) overclaims | random-effect baseline lived; profile its v_a → ∞ limit; co-moving bias stated | §8.1 |
| **DU1-m3** TICK figures noiseless | limit E[𝔖′(ε)] ≈ 0.30; Brownian or white both | §2.6 |
| **DU1-m4** THIN too strong | estimands invariant; widths via information | §8.3, §11 |
| **DU1-m5** TILT vector form | the entry is a predictable function, under S4 | §5.2 |
| **DU1-m6** ρ(K); world near-critical | CYCLE′ cone radius of ℓ_q operator (ρ at q = 1, cycle mean at ∞); her maps against the world's resolvent | §7 |
| **DU1-m7** cite prior work, narrow claim | Snyder; Rhodes–Snyder; Eden et al.; Brémaud–Massoulié Thm 7; claim narrowed | §13 |
| **DU1-m8** kernel bank's ends | ends lived; equivariance between ends only | §8.2 |
| **DU1-m9** count generous; kind-1 list | ≤ 4 commit laws (3 + 1 property); kind 1 lists filter state, accumulators, change statistic; stored lags gone | §16 |
| **Seam 1** occurrence gain | §1 | |
| **Seam 2** latent paths, REFINE in continuous time | §3, Prop. SHARE | |
| **Seam 3** q_info, (JUMP) at stopping times and events, Ṁ | §4 | |
| **Seam 4** nonlinear MNAR entry | §5 | |
| **Seam 5** compensator rows | §6 | |
| **Seam 6** GAIN′ for the run write | §2 | |
| **Brief: sum-type loops by spectral radius** | CYCLE′ | §7 |
| **Brief: timing read and K4** | the same law on a relabelled record; R2 the one writing route; table per column | §9 |
| **Seams 7–8** (copies in the graph, refit gap, reach mass, activation covariates) | DV2's slot; the host provides ONE CUSTOMER, the ψ floor and continuous-time features, and reads the rest at caches | §3.5 |

---

## 16. Final count, with the DQ join

| | Write rules | Kinds of state | Commit laws | Tick laws | True-state compartments |
|---|---|---|---|---|---|
| DU1 with the line (Report 123) | 2 | 2 | ≤ 4 | 4 | 1 (P) |
| **DV1: the compensated write made whole, hosting DU2's graph** | **2** | **2** | **≤ 4 (3 laws, 1 property)** | **4** | **1 (P)** |

**Write rules: 2.**
1. **The fast flow** (the tick's place): the filter of §0.2 with its own intensity, and the write of §0.3 (𝔖 on the drift statistic and on marks), with the carried act laws, gates and emissions.
2. **The slow flow** (the commit's place): feature and arrival pairs, lanes, the change statistic and θ by dθ = ε𝒫[∇d𝓛].

**Kinds of state: 2.**
1. **Kind 1:** the join's fields under DT1, the filter state (m_f, m_a, m_ξ, P), the drift accumulators (J_run per block), the change statistic, the pairs, lanes, θ and caches (including the budget B). P (the bank) is the one true-state compartment.
2. **Kind 2:** the store, one record of events, samples with times and open-indicator change points. Vertex records, shadows, the C-evidence shadow and the timing read are derived runs (BAR).

**Tick laws: 4.** T1 the flow, filter and write; T2 filing (with ONE CUSTOMER); T3 retrieval, as in the join; (STEP) the players' clock rates and lanes' cumulative hazards.

**Commit laws: ≤ 4.** U1 is a property (predictable integrands; score before fit); U2 the pairs and the slow flow; U3 the projection 𝒫 (BUDGET, CYCLE′, hazard positivity, the sensor floor); U4 the caches at information stopping times.

**One operation: yes.**
- The occurrence gain is a term of the existing innovation; ONE-INTENSITY removes a second intensity rather than adding one.
- Latent paths, the sensor floor and ONE CUSTOMER change the observation model and the filing rule, not the laws.
- The drift statistic is where 𝔖 is applied; the run weights are a cache.
- The mixed loading is a zero term in an existing intensity; the C rows are a coefficient ω_C at a stated default.
- BUDGET and CYCLE′ are refusals inside U3; q_info is U4's schedule.
- DU2's features are latent blocks of the same filter; their moves are slow-flow jumps under U3.
- The timing read is the same filter law on a relabelled record.

**Withdrawn:**
- DU1's separate arrival-family intensity (replaced by the filter's own, ONE-INTENSITY);
- the run-length mixture inside the write;
- the semimartingale path model for noisy sensors;
- information time counted on all parameters;
- the per-event clause of (JUMP) as a separate law (it now holds by construction);
- DU1's claims "the tilt never reaches the arrival evidence" and "these switches never act on non-arrival";
- stored lags X(t − ℓ).

**Ablations (Principle 5), derived from the equations.**
- **Drive by N instead of N − Λ̂:** silence never moves her; the evidence's intensity and the filter's part ways.
- **Two intensities (DU1):** the filter and the evidence can disagree on what was expected.
- **Semimartingale sensors:** information on her effects grows linearly with frame rate (200 → 3200 in the private arithmetic).
- **Run mixture inside the write:** the write can amplify (1.79).
- **Per-tick 𝔖:** the buffer becomes a fixed linear gain (≈ 0.30).
- **Cycle products alone:** a certified sum-type loop can be supercritical (1.794).
- **Information time on all parameters:** refreshes come faster on a faster sensor.
- **No sensor floor:** an exact copy reads as zero noise (DU2's Heywood case).

**No module. Nothing named. No emotion category. No switch decided. No new fixed prompt text for Claude. No operator question added.**

---

## 17. Private algebra checks (not evidence)

In /tmp/claude-0/DV1/ (c.py, c2.py). Closed forms, fixed Gaussian integrals and one-dimensional ODEs on fixed numbers only. None models her, another party or a situation.

| Id | What | Result |
|---|---|---|
| C1 | Fisher information about the drift of an OU latent (θ = 1, q = 1, T = 5) from samples with per-sample noise ¼, at n per unit time; the same as white noise on increments | 5.43, 6.51, 6.80, 6.91, 6.96 at n = 2…640, limit 7.00; white-on-increments 200, 800, 3200 at n = 10, 40, 160 |
| C2 | cone spectral radius of the ℓ_q gain operator for K = [[0.9, 1], [0.8, 0.9]] | 1.7944 (q = 1, = ρ), 1.2689 (2), 1.0670 (4), 0.9000 (∞) |
| C3 | silence ODE, frozen κ: integrated compensator against log(1 + κλ̂₀T)/κ (κ = 0.5, λ̂₀ = 2, T = 3) | 2.7726 both |
| C3′ | silence ODE with κ moving: Δu against log(κ/κ₀) and −log(1 + κ₀Λ̂) (κ₀ = 0.5, 2) | −0.9267, −1.3289, equal to four places; frozen bound −1.3863, −2.5649 |
| C4 | max modulus of an exponential kernel's transfer function | 1 (at ω = 0) |
| C5 | persistent 𝒩(0, 1) content: exact doubly exponential selection against the Gaussian filter, α ∈ {0.5, 1}, Λ⁰ ∈ {0.5, 2, 5} | −0.247/−0.248, −0.751/−0.745, −1.362/−1.314; −0.447/−0.453, −0.971/−0.921, −1.444/−1.296 |

---

## 18. Sources

**Checked this session (web records and abstracts; nothing downloaded):**
- Snyder, D. L. (1972). Filtering and detection for doubly stochastic Poisson processes. *IEEE Transactions on Information Theory* IT-18(1), 91–102. doi:10.1109/TIT.1972.1054756.
- Gaubert, S. and Gunawardena, J. (2004). The Perron–Frobenius theorem for homogeneous, monotone functions. *Transactions of the AMS* 356(12), 4931–4950; arXiv math/0105091.
- Carlen, E. A., Cordero-Erausquin, D. and Lieb, E. H. (2013). Asymmetric covariance estimates of Brascamp–Lieb type and related inequalities for log-concave measures. *Annales de l'IHP Probabilités et Statistiques* 49(1); arXiv 1106.0709 (for the statement of the Brascamp–Lieb variance inequality).

**Through the record (quoted by CCDU1, not re-checked):** Eden, Frank, Barbieri, Solo and Brown (2004), *Neural Computation* 16(5), 971–998; Brémaud and Massoulié (1996), *Annals of Probability* 24(3), Theorem 7.

**In the record (read this session):** round DV's 00-brief.md; problem-core-operation.md; /home/user/affect/brief.md; report.md (the summary before Report 123 with the open-questions list, and Report 123); round DU's DU1 in full, DU2 §0, critic-CCDU1.md in full; round DT's DT2 §18 and critic-CCDT1.md §6; constraints.md (K4, K4b); DP1 §5.2.

**Prior reading, not re-checked:** as listed in the header.

No experiment was run. No dataset or code was downloaded. No git command was run.
