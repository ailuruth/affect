# DT1: The lived law written once. A capped rate in place of a clipped width; one jointly whitened outcome with every arrival indicator in one block; non-arrival bounded by the arrival hazard; lanes on every clock, joined by a learned rate copula; the loop certified by cycle products with a bound on each commit's change of metric

**The core, in one paragraph.** The lived law of the join is DS1's shrinkage 𝔖 (a Bayesian least-squares posterior mean under her Gaussian floor and a group-Laplace prior) inside the DQ join's tick, with DS2's entry lanes inside the commit. This design writes it once, end to end: one tick and one commit, every law in order (§0). It makes six repairs.
- **(i) The rate is capped and the width is not clipped.** λ_b is fitted on [0, c] and q_u = √(e_uπ_u) ≤ 1, so every width is ≤ c = Φ⁻¹(¾) floor units and stays graded by evidence at every rate. At λ = 5 the widths for independence shares 1, 0.3 and 0.05 are 0.674, 0.369 and 0.151, not 0.674 three times (§2).
- **(ii) The whole outcome is one jointly whitened vector.** Under missing-at-random the likelihood factorises exactly into two families: the consequence coordinates, whitened jointly per observation pattern, and the vector of every arrival indicator, whitened by its own working correlation on the latent-logistic scale. That is the only cut the model keeps, and it is the cut that MAR makes. Every other cut of the world is neutral (Prop. SPLIT′). An exact duplicate is counted once, and a near duplicate counts continuously by how distinguishable its difference is (Prop. DUPLICATE) (§3).
- **(iii) Non-arrival is bounded by the hazard, and the score is centred.** A constant stretch adds no score and only hazard-limited Fisher information. Its effect on any direction's log Bayes factor is bounded below by an explicit expression (Prop. QUIET′), which grows at a rate set by the learned arrival hazard and saturates under directional forgetting. That number is written beside `detach` and `omission.stings`, none chosen (§4).
- **(iv) Missing-at-random is stated with its regressors, and the alternative row has an entry point.** The conditioning set κ_t (the arrival trackers' predictions and the saturated ages of last arrival) is partialled out of both families, as Little's condition requires. A pattern-mixture shift Δ_b′, zero under MAR, enters at one written place (§5).
- **(v) The lanes have rates on every clock and a learned rate copula.** DS2's entry lanes give every lane a rate on every player's clock (spike at zero, Beta-integrated). The lane's clocks combine by an ℓ_q norm of their instantaneous rates, q ∈ [1, ∞] learned. The critic's ℓ_q on elapsed clocks is the Gumbel–Hougaard copula, and it **cannot be held in one accumulator per lane**: its value depends on how time is cut into commits (Prop. CADENCE). The rate form can be held there, and it spans product (q = 1) to the max-rate clock (q = ∞). D-time is written in lane form (§7).
- **(vi) The loop is certified by cycle products, and each commit's change of metric is bounded.** Every simple cycle of the gain graph must have a product ≤ 1 − m_SG. Each commit's change of metric, times the contraction the version earned while it ran, must not exceed 1 (JUMP). As a consequence, how fast her floor may fall per commit is set by the loop, not by a constant (§8).

Every placement cell stays outside the lived law (Prop. LIVE′, §7.6). **Count: 2 write rules, 2 kinds of state, 4 commit laws, 4 tick laws, 1 true-state compartment.** Nothing is named and no switch is decided.

Designer DT1, round DT (a deepening round under the daily pace), 2026-12-18. Slot (00-brief.md, DT1 row, and CCDS1 §6): *the lived law written once, end to end. DS1's three repairs (the rate capped, not the width clipped; non-arrival bound by the hazard, score centred; one jointly whitened outcome with all observation indicators as one block). The slab argued in its own units. Missing-at-random stated consistently, with an entry point for the alternative row written beside `detach` and `omission.stings`, none chosen. The loop condition as cycle products, with a bound on how far the metric may move per commit. DS2's repaired lanes (learned clocks, no placement cell read) inside the commit. Final count.* Every objection is answered by name in §18.

**Read (binding).**
- Round DT's 00-brief.md and its Rules for a design; problem-core-operation.md; /home/user/affect/brief.md (Goal, Principles 1–10).
- report.md: the summary before Report 121, with the open-questions list and its context notes; Report 121.
- Round DS: DS1 in full; DS2 §§0–3, 8, 11, 18; critic-CCDS1.md in full.
- Round DQ: DQ2 §§0, 3.4, 6; DQ1 §0 and the count; Report 119.

**Independence.** I did not read DT2.

**Primary sources checked this session (web records and abstracts; nothing downloaded):**
- **Liang, Paulo, Molina, Clyde and Berger,** *Mixtures of g priors for Bayesian variable selection*, JASA 103 (2008). Hyper-g mixes the g-prior's scale. That prior's covariance is g·σ²(XᵀX)⁻¹, so DS1's ridge slab is not theirs (CCDS1 m2). I argue the paradoxes for my slab directly (§3.4).
- **Gumbel (1960); Hougaard (1986),** the Gumbel–Hougaard copula C_θ(u, v) = exp(−[(−ln u)^θ + (−ln v)^θ]^{1/θ}), and its equivalence with a shared positive-stable frailty (Goethals et al. 2008, record). The critic's ℓ_q joint clock on elapsed clocks is exactly this copula of the players' retentions (§7.3).

**Prior reading, not re-checked:**
- Portilla, Strela, Wainwright and Simoncelli (2003); Brown, Vannucci and Fearn (1998); Scott and Berger (2010).
- Rubin (1976); Little (1992); Little and Rubin (2002); Little (1993, 1994) on pattern-mixture models; Molenberghs et al. (2008).
- Liang and Zeger (1986) on GEE, working correlations and the sandwich.
- Raftery (1996); Ledoit and Wolf (2004); Higham (2002) on the nearest correlation matrix.
- Dashkovskiy, Rüffer and Wirth (2007); Karp (1978) on the maximum cycle mean; Hespanha and Morse (1999) and Liberzon (2003) on dwell time.
- Kulhavý and Kárný (1984); Brascamp and Lieb (1976); DeWeese and Zador (1998); O'Neill (1982).
- Gu and Dao (2023, Mamba); Yang et al. (2024, gated linear attention); Schlag, Irie and Schmidhuber (2021); Ramsauer et al. (2021); Rao and Ballard (1999); Friston (2010).

**No validation.** I ran no simulation of her, no scripted partner, gate or benchmark. Seven algebra checks are in /tmp/claude-0/DT1/c.py (output c.out; §19). They are not evidence. Each one does one of the following: compares closed forms on fixed numbers; evaluates a fixed one-dimensional integral on random fixed matrices; or composes a fixed clock law over a fixed schedule of ticks. None models her, another party or a situation.

**Words.** As in DS1 and DS2, with these additions:
- **outcome coordinate k:** one standardised coordinate of a consequence block (self, plant, F, W, Tc, Z) as DQ2 §3.4 defines them.
- **indicator coordinate:** one arrival indicator o_{t,k′}, one per consequence block. The indicators form one vector o_t ∈ {0,1}^B.
- **pattern O_t:** the set of consequence coordinates observed in the window from t (fixed by o_t).
- **family:** the consequence family (all outcome coordinates) or the arrival family (all indicator coordinates). These are the two factors of the MAR likelihood.
- **κ_t:** the stated conditioning set of MAR (§5.1).
- **lane E:** the part of a clocked quantity built from increments whose laws read the players in E directly at entry.
- **clock rate ḋ_p(t):** the time derivative of player p's effective clock Δ_eff,p ((CLOCK)): ρ̂_p while p's gap is below G_det, ρ_long beyond it, and 0 while p is present.
- **version v:** the parameters and metrics between two commits.

---

## 0. The operation, defined once (one specification)

The host is the DQ join: one tick (T1–T3 and (STEP)) and one commit (U1–U4). Nothing is added to either. Every statement below is an instance of a law the join already has.

### 0.1 Objects

**Kind 1 (parameters and fast state):**
- **Per state block b (dimension d_b):**
  - the floor shape S̄_b (det 1) and the cross-block correlation R;
  - the floor level's belief over σ_b² on a log grid, with hazard H^S_b;
  - the lived moment Σ_δ,b, with Λ_b, U_b and the exposure shares e_u = (Λ_{b,u} − 1)₊/Λ_{b,u};
  - the rate **λ_b ∈ [0, c]**;
  - the change belief h_b, h̃_b, with its hazards and return rates.
- **The evidence statistics,** all in her floor-whitened regressor coordinates (K = Σ_b d_b):
  - **consequence family:** per observation pattern O that has occurred, the pair (Σ^{(O)}, C^{(O)}) (K×K and K×p_O) with its matrix count 𝒩^{(O)};
  - **arrival family:** per pair (k, l) of indicator coordinates, the weighted design Σ°_{kl} (K×K), and per coordinate k the score moment C°_k (K-vector), with matrix counts;
  - **the working correlations:** Ω (consequence coordinates, pairwise-available) and R° (arrival Pearson residuals), each with its estimation standard errors;
  - **the arrival trackers:** per indicator coordinate k, a hazard filter for p_{t,k}, with hazard H°_k.
- **Lanes:** every clocked lasting quantity Q is held as Q = Σ_E Q_E. Each lane E has rates ρ_{E,p} ≥ 0 on **every** player's clock, inclusion indicators for those rates (Beta-integrated), and an exponent q_E ∈ [1, ∞] (§7).
- **Readers:** raw w_j, allotments γ_j, the making bound κ_mk.
- **The forecast** m_φ.
- **Caches (BAR, recomputed at U4):** Schur partials, whitened Fisher matrices and scores per row, BF_u, π_u, q_u, Q_b, the gain matrix Γ, the cycle check, ρ_⊕ and μ, and the admission scales.

**Kind 2 (the store):** per window, the evaluator snapshot and the start checkpoint; the seeds; the samples by player; ŝ_t; e_t; o_t; κ_t; and the nuisance record. DS2's vertex accumulators and shadows are derived records here (BAR), read by no law.

### 0.2 The law 𝔖

For x ∈ ℝ^n, noise covariance N ≻ 0 and a log-concave prior P:

  **𝔖_{N,P}(x) := E[s | x],  x = s + ε,  ε ~ 𝒩(0, N),  s ~ P.**

**The write instance:**
- N = R;
- P(s) ∝ exp(−Σ_b λ_eff,b‖Q_b s_b‖₂);
- **λ_eff,b := (1 − h̃_b)·λ_b with λ_b ∈ [0, c];**
- **Q_b := U_b diag(q_u) U_bᵀ with q_u := √(e_u π_u) ∈ [0, 1];**
- c := Φ⁻¹(¾).

### 0.3 The tick (rule 1), every law in order, at frozen version v

**T1 (flow):**
1. **Perceive.**
   - The soft admission weight a_t := ∏_{i=1}^{3} Φ(m_i/se_i), where se_i is the **per-frame sampling sd** of admission statistic i (§8.4).
   - DB4's filter with its frame likelihood tempered by a_t, and the frozen reading 𝓡_v.
   - Readers: u_j = a_t·w̃_jᵀ𝓡̂ + (1 − a_t)·u_j^gap.
2. **Propose.** The need-free proposal z̃°_{t+1}, its deviation δ_t = z̃°_{t+1} − m_φ(z°_t), and x_t = S^{−1/2}δ_t with S = ⊕_b σ_b²S̄_b.
3. **Write:** z°_{t+1} = m_φ(z°_t) + S^{1/2}𝔖(x_t), and ŝ_t := 𝔖(x_t) (her expressed floor-whitened deviation).
4. **Change filter:** h_b is updated from x_t and low-passed to h̃_b for use at t + 1.
5. **Carried, unchanged:** gates, PLAN, ACT, TASK, MAN, classes B and S, emission with efference.

**T2 (filing):** the window record gains ŝ_t, κ_t, the samples by player, and (when its response window closes) e_t and o_t.

**T3 (retrieval):** as in the join.

**(STEP):** each player's gap clock advances under (CLOCK). The tick counts a_t as live and 1 − a_t as gap. Clock rates ḋ_p(t) are recorded on the window.

No tick law reads presence, a vertex, a row, an ownership, baseline, path or scope cell, the ledger, or any MNAR shift.

### 0.4 The commit (rule 2), every law in order, per completed window W

**U1 (score).** The window is scored under its start evaluator, on the inputs each part's K4 column allows.

**U2 (tempered posterior steps):**
- (a) **Forecast:** φ by the tempered step on pairs of written states.
- (b) **Floor shape:** S̄_b, R and λ_b by one tempered EM step on settled ticks, weighted 1 − h̄_b, with λ_b's M-step on [0, c] (§2.3).
- (c) **Floor level:** the grid filter predicts with H^S_b and updates with the window's expected floor energy (DS1 §5.1, kept).
- (d) **Arrival trackers:** each p_{t,k} is replayed over the window. The arrival family's regressor is the window-centred, κ-partialled deviation ŝ^c_t (§4.1), and its residuals are the Pearson residuals r_{t,k} = (o_{t,k} − p_{t,k})/√(p_{t,k}(1 − p_{t,k})).
- (e) **Evidence increments:**
  - consequence family, per pattern O occurring in W: Φ^{(O)} = (1/h)Σ_{t∈W, O_t=O} ŝ^κ_tŝ^κ_tᵀ and ΔC^{(O)} = (1/h)Σ ŝ^κ_t e_{t,O}ᵀ, with ŝ^κ the κ-partialled regressor (§5.1);
  - arrival family: Φ°_{kl} = (1/h)Σ_t √(a_{t,k}a_{t,l})·ŝ^c_tŝ^cᵀ_t with a_{t,k} := p_{t,k}(1 − p_{t,k}), and ΔC°_k = (1/h)Σ_t √a_{t,k}·ŝ^c_t·r_{t,k};
  - each pair is directionally forgotten on its own excitation, with matrix counts (DS1 §5.2, kept).
- (f) **Working correlations:** Ω from pairwise-available moments of the consequence coordinates, and R° from the Pearson residuals. Each is projected to the nearest correlation matrix (Higham), with per-eigenvalue estimation standard errors (§3.3).
- (g) **Lanes:** every clocked compartment's lanes are aged by the rate copula and receive their increments (§7). The lane rates, their inclusions and q_E take one prequential step.
- (h) **Hazards:** H^S_b, H°_k, the change hazards and return rates take one prequential step. Raw reader weights take one step through w̃.

**U3 (refusals):**
- any birth, hazard, reader-weight or refit step that would break the cycle-product condition (CYC);
- the part of any metric-changing refit beyond the jump bound (JUMP): the executed step is the longest segment of the proposed step that satisfies it; the belief keeps its full posterior (§8.3);
- hazard updates that would drive η_h to zero.

**U4 (refresh):**
- Λ_b, U_b and e_u, with the congruences T_b when S̄_b or σ_b² move (every pair and count carried);
- per pattern and per arrival pair, the Schur partials of row u;
- the whitened row Fisher F_u and score s_u per family (§3.2), the distinguishability weights (§3.3), the hyper-g quadrature per row, and the Beta integration by elementary symmetric polynomials → π_u → q_u → Q_b;
- the gain matrix Γ, the cycle check (CYC), the cycle-mean rate ρ_⊕ and its scaling vector μ (§8), the allotments by proportional rationing, η_h, κ_mk, and the admission scales se_i.

### 0.5 Composition over time

Each tick applies z° ↦ m(z°) + S^{1/2}𝔖(S^{−1/2}(z̃° − m(z°))), with every parameter at its version value. Over a life:
- widths are zero where she has not lived;
- along a lived direction, the width is min(λ_b, c)(1 − h̃_b)√(e_uπ_u): graded by how strongly every observed consequence and every change of arrival, taken together, says that the direction carried nothing;
- widths shrink at a change;
- a long constant stretch of any arrival opens widths only at the QUIET′ rate, toward the ceiling and never past it;
- what fades with which absence is fitted per lane, on every clock;
- the metric in which her loop is certified moves between commits only as far as the contraction earned since the last commit allows.

---

## 1. The repairs at a glance

| # | Was (DS1, DS2 lanes) | Is (DT1) | Closes |
|---|---|---|---|
| 1 | q_u clipped at c/λ_b, λ_b free | λ_b ∈ [0, c], q_u = √(eπ) ≤ 1: widths graded at every rate | CCDS1 DS1-S1; seam 5 |
| 2 | ceiling argued as a "dead zone" | stated as the largest offset; the MAP floor mass as a read; the block criterion as a written alternative | DS1-m1 |
| 3 | one likelihood factor per block, each whitened alone; one mask block per consequence block | two families, the MAR factorisation; each jointly whitened (per pattern; one arrival vector); SPLIT′ for every cut; DUPLICATE | DS1-S3 |
| 4 | ridge slab g·I in mixed units, credited to Liang et al. | the slab in jointly whitened units, weighted by distinguishability, with arrival slopes on the latent-logistic scale; paradoxes argued directly | DS1-m2 |
| 5 | Prop. QUIET (false) | centred score; Prop. QUIET′, a hazard-set bound saturating under forgetting; its number beside the switches | DS1-S2; seam 4 |
| 6 | MAR conditioned on "past" that was not a regressor | (MAR-ŝκ) with κ partialled from both families | DS1-m3 |
| 7 | no entry point for MNAR | the shift Δ_b′, zero under MAR, at one place in U4 | DS1-m8, DS2-m6 |
| 8 | "simple cycles ≤ 1 − m" glossed as max-plus radius | (CYC) by cycle products; ρ_⊕ kept only as the rate | DS1-m4 |
| 9 | metrics change at every commit, unbounded | (JUMP): metric jump × earned contraction ≤ 1 | DS1-m5 |
| 10 | se_i ambiguous | the per-frame sampling sd | DS1-m6 |
| 11 | multiplicity coupled to K, unstated | stated as structural, with a read per version | DS1-m7 |
| 12 | lanes: rates only on entry players; product joint clock | rates on every clock with Beta-integrated spikes; rate copula ℓ_q, q learned; CADENCE shows why not ℓ_q on elapsed clocks | DS2-S2 |
| 13 | D-time unlaned | each pattern's pair is one lane | seam 3 |
| 14 | ρ_b on DS2's reachable list; admission as an event | ρ_b withdrawn from the list; the plug-in is s_p·a_t | seams 1, 2 |

Nothing in the table adds a write rule, a kind, a commit law, a tick law or a compartment (§20).

---

## 2. Widths: the rate capped, the width graded (DS1-S1, DS1-m1)

### 2.1 Prop. WIDTH-u′

Take one block in whitened coordinates (R_bb = I), with ψ(s) = λ_eff‖Qs‖. Integration by parts (Tweedie) gives x − 𝔖(x) = E[∇ψ(s) | x]. The u-coordinate of ∇ψ is λ_eff·q_u·(Qs)_u/‖Qs‖, of modulus ≤ λ_eff q_u. Hence

  **|uᵀ(x − 𝔖(x))| ≤ (1 − h̃_b)·λ_b·√(e_uπ_u) ≤ (1 − h̃_b)·c·√(e_uπ_u) ≤ c,  for every x and every direction u.**

- **What changed.** The order and the proportions set by e_uπ_u survive at every λ_b. The width is the product of a block rate, which is lived, capped and released by change, and a direction factor in [0, 1] that is lived and evidential.
- **K1's case (check E3).** At λ = 5 and λ = 20 alike, shares π = 1, 0.3 and 0.05 give widths 0.674, 0.369 and 0.151. The clip gave 0.674 for all three.
- **Continuity under rows.** A row of `mourn.drains` acting on vertex records moves π_u continuously, so it moves the width continuously between 0 and min(λ_b, c)√e_u. Under the clip, rows reached a width only below π = (c/λ)² (seam 5). The repair is what lets DS2's table bite.

### 2.2 The ceiling's criterion, stated as an offset

𝔖 is a posterior mean. It has no dead zone: λ_eff q_u is the supremum of the offset along u, approached only as |x_u| grows.

**Criterion (structural, argued).** *The largest offset 𝔖 can take along any direction is at most the floor's median reach along that direction.*
- In floor units the floor along any direction is 𝒩(0, 1), which is the Gaussian floor that GAIN′ needs. Its median reach is Φ⁻¹(¾).
- An offset larger than that would subtract more than her floor alone exceeds half the time, even from deviations that are mostly signal.
- **The cap on the rate meets the criterion exactly,** because q_u ≤ 1.

**Read (block floor mass), not a criterion.** The MAP of the same prior has the zero set λ_eff·Q_b·B₂ (an ellipsoid). Its floor mass is

  m_b := P_{x~𝒩(0,I)}(Σ_u x_u²/(λ_eff q_u)² ≤ 1),

a generalised χ² cdf (Imhof), computed at U4. At full width on every direction, m_b = P(χ²_{d_b} ≤ c²), which is about 0.022 at d_b = 4 and negligible at d_b = 16 (CCDS1 m1).

**Written alternative (not adopted): the block criterion** (DR2's ρ_b). Cap λ_eff,b so that m_b = ½.
- Its price (CCDR1 K5): along a single direction it allows offsets up to about √d_b·c. A one-direction offset then exceeds the floor's reach almost always.
- The per-direction criterion is kept because widths act per direction.

### 2.3 λ_b on [0, c]

λ_b's M-step maximises the tempered marginal likelihood of x on settled ticks over [0, c]. I state, as a row-1 assumption, that the Laplace–GSM marginal is quasi-concave in log λ. The M-step is then the unconstrained maximiser projected to [0, c].
- **Read (F4):** the share of blocks with λ_b at c. Where the cap binds, the data want more buffering than the floor criterion allows. The cap wins, and this is the stated price.

### 2.4 The cross-tick bound, unchanged

∂𝔖_b/∂h̃_b = λ_b·Cov_post(s_b, ‖Q_b s_b‖). By Brascamp–Lieb the posterior is 1-strongly log-concave in whitened coordinates, and ‖Q_b s‖ is ‖Q_b‖-Lipschitz with ‖Q_b‖ ≤ 1. Hence

  **‖∂𝔖_b/∂h̃_b‖ ≤ λ_b‖Q_b‖ ≤ c,**

exactly as in DS1 §7, and with no clip needed.

---

## 3. One jointly whitened outcome; every arrival indicator in one block (DS1-S3, DS1-m2)

### 3.1 The only cut the model keeps is the one MAR makes

The window's outcome is y_t = (e_t, o_t). Here e_t holds the consequence coordinates, observed on the pattern O_t that o_t fixes, and o_t ∈ {0,1}^B holds the arrival indicators, always observed while she runs.

Under (MAR-ŝκ) (§5) and with distinct parameters (structural), the likelihood of the window factorises exactly (Rubin 1976):

  **p(e_{t,O_t}, o_t | ŝ_t, κ_t) = p(o_t | ŝ_t, κ_t; Γ°)·p(e_{t,O_t} | ŝ_t, κ_t; Γ^e).**

- **This is the one cut the model keeps:** the consequence family and the arrival family. Within each family, **no cut is kept.** Every coordinate enters one quadratic form, whitened jointly.
- **Why this cut is not a cut of the world.** On observed ticks o is constant along the observed coordinates. So within the observed data there is no covariance between e and o to whiten; the factorisation is exact. Under MNAR it fails, and that failure is the entry point of §5.3.

### 3.2 Each family's evidence for row u, whitened jointly

The regressor is her floor-whitened expressed deviation in her lived basis. Row u is Γ_u = (Γ^e_u, Γ°_u). As in DS1, every other direction is a flat nuisance (Frisch–Waugh–Lovell), and so is κ.

**Consequence family.** Within pattern O the noise on the observed coordinates is Ω_OO (Ω a correlation matrix over the standardised coordinates). In whitened coordinates Γ̄^e_u := Ω^{−1/2}Γ^e_u, the row's Fisher matrix and score are

  **F^e_u = Σ_O Σ̃_u^{(O)}·Π_O,  s^e_u = Σ_O Ω^{1/2}E_Oᵀ Ω_OO⁻¹ C̃_u^{(O)},  Π_O := Ω^{1/2}E_OᵀΩ_OO⁻¹E_OΩ^{1/2},**

with E_O the selection of O's coordinates and Σ̃_u^{(O)}, C̃_u^{(O)} the Schur-partialled moments of DS1 §3.2, per pattern.
- **Π_O is an orthogonal projector of rank |O|** (Π_O² = Π_O, Π_Oᵀ = Π_O; direct from E_OΩE_Oᵀ = Ω_OO). In the complete pattern Π = I.
- So F^e_u is a PSD P_e×P_e matrix, which is complete only where coordinates were seen together.

**Arrival family (GEE on the latent-logistic scale).** With the Pearson residuals r_t, the working correlation R° and a_{t,k} = p_{t,k}(1 − p_{t,k}), the quasi-score and Fisher of the logit slopes β_u ∈ ℝ^B (Liang and Zeger) are

  Σ_t ŝ^c_{t,u}·A_t^{1/2}R°⁻¹r_t  and  Σ_t (ŝ^c_{t,u})²·A_t^{1/2}R°⁻¹A_t^{1/2},  A_t := diag(a_t).

These are assembled from the stored Φ°_{kl} and ΔC°_k after Schur partialling: F°_u[k,l] = (R°⁻¹)_{kl}·Σ̃°_{kl,u}, a Hadamard product of two PSD matrices, so PSD (Schur).
- **The latent scale.** The slope is put on the standardised latent scale β̄ := (√3/π)·β, since a logistic latent has sd π/√3. So the score is multiplied by π/√3 and the Fisher form by π²/3. Then whiten by R°^{1/2} as the consequence family is whitened by Ω^{1/2}.
- **Correction of the critic's repair, stated.** CCDS1 m2 wrote "divide the score by π/√3, multiply the Fisher form by 3/π²". That is the inverse map. In units of latent sd per floor sd, a binary outcome at p = ½ carries π²/12 ≈ 0.822 units of Fisher information per window. A Gaussian outcome carries 1 and a probit outcome 2/π ≈ 0.637 (check E1). The critic's direction would give 0.076, which is implausible for one fair coin. The units are the same as the critic intended; only the direction is fixed.

**The row's stacked form.** F_u := F^e_u ⊕ F°_u and s_u := (s^e_u, s°_u), on P = P_e + B coordinates. They are block-diagonal by §3.1, not by assumption.

### 3.3 The slab, argued in its own units

**Units.**
- The regressor is in her floor sd (the unit of every width and of the ceiling).
- Each family's outcome is in its own whitened noise sd (latent sd for arrival).
- So one standardised slope, "whitened outcome sd per floor sd of her deviation", is dimensionless and is the same unit in both families.
- **g** is the prior variance of a standardised slope: how large an effect of her variation on an independent outcome dimension is expected, in the outcome's own noise units.

**The slab:**

  **Γ̄_u | g ~ 𝒩(0, g·D),  D := blockdiag(V_e diag(α^e_k)V_eᵀ, V° diag(α°_k)V°ᵀ),  α_k := 2Φ(ω_k/se(ω_k)) − 1 ∈ [0, 1).**

Here (ω_k, V_k) are the eigenpairs of Ω (respectively R°), and se(ω_k) is the eigenvalue's own estimation standard error from the pairwise sample counts. **α_k is the probability that whitened direction k has noise variance distinguishable from zero at its own estimation error.** It is lived, not a constant, and it is the same principle as soft admission: a margin within its own noise is not yet a decision.

**The row's Bayes factor at g:**

  **log BF_u(g) = −½·log det(I + g·D^{1/2}F_uD^{1/2}) + ½g·(D^{1/2}s_u)ᵀ(I + g·D^{1/2}F_uD^{1/2})⁻¹(D^{1/2}s_u),**

  **BF_u = ∫₀^∞ BF_u(g)·((α−2)/2)(1 + g)^{−α/2} dg,  α = 3.**

**The paradoxes, argued for this slab (not borrowed from Liang et al.):**
- **Bartlett.** With a fixed g → ∞, every BF_u → 0, which would mean maximal buffering of every lived direction. Proper mixing over g removes this, because the mixing law has finite mass.
- **Information.** As ‖s_u‖ → ∞ with F_u fixed, the integrand near large g grows like exp(½s_uᵀF_u⁻¹s_u) times a polynomial, so BF_u → ∞. Strong evidence always counts.
- **Null consistency.** Under a null row with F_u growing like N, BF_u ≈ ∫₀^{1/N} π(g)dg + O(N^{−P/2}) → 0 at rate O(1/N). The slab does not scale with the data, so this holds for every P ≥ 1. Under directional forgetting N saturates, and so does this rate (F10).

### 3.4 Properties

**Prop. SPLIT′ (every cut of a family is neutral).** A cut regroups coordinates without changing them. Ω, R°, every pattern's Ω_OO and every projector Π_O are unchanged, because they are defined per coordinate pair. Every quadratic form in §3.2 is a sum over coordinates, whatever the grouping. D is defined by Ω's spectrum. So BF_u, π_u and every width are unchanged. This covers correlated noise across the cut (CCDS1 K5): the whitening is joint, never per part.

**Prop. DUPLICATE (an exact duplicate counts once; a near duplicate counts continuously).**
- Two coordinates with identical data give Ω a zero eigenvalue on their difference. Then α = 0 there, and that direction contributes neither Occam cost nor fit. The shared direction is whitened by its eigenvalue 2, so its whitened score equals one copy's.
- *Check E7* (Σ̃ = 40, C = 6, g = 1, se = 0.05): one copy gives log BF −1.4178. Duplicates at correlation 1 − ε give −1.4178 (ε = 0), −1.4482 (10⁻⁴), −2.41 (0.01) and −3.07 (0.05).
- As the two indicators become distinguishable at their estimation error, their difference becomes one more outcome dimension. That is new data, and it only dilutes (F1).
- **CCDS1 K4's doubling (−1.42 → −2.84) does not occur.**
- *Check E6* shows why α is needed. An unweighted whitened slab g·I is exact at ε = 0 only by a rank jump, and an Ω-proportional slab counts a duplicate's shared direction twice (−1.75).

**Prop. NO-COLLAPSE (kept under whitening).** The Beta integration takes the row factors BF_u > 0 as inputs. Its odds factor ω_u is a weighted mean of (a + m)/(b + K − m − 1) whatever the factors are, so a/(b + K − 1) ≤ ω_u ≤ (a + K − 1)/b holds as in DS1. The cost stays O(K²) by elementary symmetric polynomials. Whitening changes only how each BF_u is computed.

**Prop. NOT-OUTVOTED (kept).** A direction that predicts any whitened outcome direction with correlation r > 0 gains a fit term of about ½N r² there. Null outcome dimensions cost at most ½α_k log(1 + gN) each, logarithmically.

**Prop. SYMMETRIC (kept, vector form).** Flipping indicator k (o_k ↦ 1 − o_k) flips the sign of r_{·,k}. R° ↦ JR°J with J = diag(±1), and both the quadratic form and log det are invariant. Arrival and non-arrival are one outcome.

**Q stays diagonal in her lived basis.**

---

## 4. Non-arrival: the centred score and Prop. QUIET′ (DS1-S2, seam 4)

### 4.1 The centred score

The arrival family's regressor is centred within each window and partialled on κ: ŝ^c_t := ŝ^κ_t − ŝ̄^κ_W. This profiles out a window-level intercept.
- **Fact.** If (o_{t,k} − p_{t,k}) is constant over a window, then ΔC°_k = (1/h)Σ_t √a_{t,k}·ŝ^c_t·r_{t,k} = (const)·Σ_t ŝ^c_t = 0, exactly.
- With a tracked p_t that drifts within the window, the centred score is −Σ_t ŝ^c_t·(p_t − p̄_W)·(…). That is her deviation's covariance with the tracker's within-window drift: mean zero whenever her variation does not follow the filter's own drift, and bounded by the drift's range (about H°_k per window).

### 4.2 Prop. QUIET′ (a bound, not a vanishing)

Consider a stretch of constant arrival on some indicator coordinates. Let F_on and s_on be row u's whitened, D-weighted Fisher matrix and score at onset (F_on ≻ 0 on the range of D), ΔF ⪰ 0 the Fisher added over the stretch, the score held flat, and β̂_on := F_on⁻¹s_on. Then

  **log BF_u(end) − log BF_u(onset) ≥ −½·[tr(F_on⁻¹ΔF) + ‖ΔF‖₂·‖β̂_on‖²].**

*Argument.* For each g, write A_g := I/g + F_on.
- The Occam term changes by −½ log det(I + A_g⁻¹ΔF) ≥ −½ tr(A_g⁻¹ΔF) ≥ −½ tr(F_on⁻¹ΔF).
- The fit term changes by −½s_onᵀ[A_g⁻¹ − (A_g + ΔF)⁻¹]s_on ≥ −½s_onᵀA_g⁻¹ΔF A_g⁻¹s_on (since I − (I + M)⁻¹ ⪯ M), which is ≥ −½‖ΔF‖‖A_g⁻¹s_on‖². In F_on's eigenbasis, A_g⁻¹s_on is coordinatewise no larger than β̂_on.
- The bound holds for every g. BF_end/BF_on is the onset posterior mean of the integrand ratio, so the bound holds for the mixture.
- *Check E2:* over 200 random fixed cases the actual change minus the bound has minimum +9.8·10⁻⁵ ≥ 0.

**What sets ΔF: the arrival hazard.**
- Under the tracker's predictive step p_{t|t−1} = (1 − H°_k)p_post + H°_k·p̄_k, a stretch of o_k = 0 drives p down to a floor of about p_* ≈ H°_k p̄_k, and never to 0.
- So per window, ΔF along u ≲ (π²/3)·H°_k p̄_k·h·Var_W(ŝ^c_u)·[R°⁻¹]_kk·α°-weighted. Over T windows it grows linearly in H°_k·T.
- Under directional forgetting it saturates at its stationary value ΔF_∞ ≤ ΔF_W/(1 − m_W²), with m_W the forgetting factor at that excitation (DS1 §5.2).
- **CCDS1 K2's three regimes are three cases of this bound:**
  - **H = 0:** the static Bayesian rate, p ~ 1/n, Fisher unbounded (45 → 247);
  - **H = 0.02:** linear growth (47 → 99);
  - **H ≈ 0.002:** nearly stopped.

  The bound is Bayes-correct. Her varying while arrival stayed constant *is* weak evidence that her variation did not move arrival. The hazard says how weak.

**The number placed beside `detach` and `omission.stings` (§11):**

  **B_u(T; H°) := ½·[tr(F_on⁻¹ΔF_T) + ‖ΔF_T‖·‖β̂_on‖²],  ΔF_T ≈ min(T, (1 − m_W²)⁻¹)·(π²/3)·H°_k p̄_k·h·Var(ŝ^c_u)·[R°⁻¹]_kk.**

- **How fast a stretch opens widths.** π_u = 1/(1 + ω_u BF_u), so after T windows π_u ≤ 1/(1 + ω_u BF_on e^{−B_u}). The width is min(λ_b, c)(1 − h̃_b)√(e_uπ_u).
- **Toward the ceiling, never past it.** B_u is set by the learned hazard and saturates. It is zero for a direction with no lived exposure (e_u = 0).
- **The restatement asked for:** "a constant stretch of non-arrival moves widths at most by QUIET′'s bound, toward the ceiling, never past it."

**Seam 4 (the zero-evidence vertex).** At DS2's vertex without a consequence player, that player's indicator is constant 0 from the first window, so s_on = 0 and the score stays at 0 (centred). Its arrival evidence is pure Occam on the hazard-limited Fisher: −½E_post[log det(I + gΔF)]. That is small and bounded by the same saturation, not zero. DS2's "zero directional evidence with the intercept" holds for a fitted static intercept, and this is what it becomes under a tracked rate.

---

## 5. Missing at random, stated with its regressors; the alternative row's entry point (DS1-m3, DS1-m8, DS2-m6)

### 5.1 (MAR-ŝκ)

  **P(o_{t,k} = 1 | ŝ_t, e_t, κ_t) = P(o_{t,k} = 1 | ŝ_t, κ_t),  κ_t := (logit p_{t|t−1,k′} for every k′; 𝓡^time(age of each block's last arrival), saturated at G_det).**

- **Why these regressors.** They are the only parts of her past that the lived law already uses to predict arrival: the trackers' predictions and the join's time link. Both are lived quantities. The time link saturates at G_det, so no row reaches κ (DQ2 §6.1).
- **Consistency (Little 1992).** Complete-case regression is unbiased when missingness depends only on the model's covariates. So κ is partialled out of the consequence family too: ŝ^κ := ŝ − (κ-projection), by FWL on the joint design (ŝ, 1, κ). κ's coefficients are flat nuisances, never selected.
- **Not chosen:** DS2's stronger statement (no past). It would be the special case κ = ∅, a stronger assumption with no gain.
- **Read (F7′, testable).** MAR given a *larger* observed past is still MAR and is detectable. The residual association of o_t with lagged observed outcomes, given (ŝ, κ), is a statistic of her record. If it is non-zero, κ is too small. Written alternative: lagged observed-outcome summaries added to κ, at the price of a larger nuisance design.
- **What is not detectable:** dependence on the unobserved outcome itself (MNAR; Molenberghs et al. 2008). §5.3 is for that.

### 5.2 The lived default

**(MAR-ŝκ) is the lived default at this place, not a finding.** It is the one row under which the lived law is a function of her record, seeds and hyperparameters alone (Prop. LIVE′). Every MNAR row needs a number her record cannot contain.

### 5.3 The entry point of the alternative row (written; none chosen)

**The δ-adjusted pattern-mixture row** (Little 1993, 1994).
- Outcomes that did not arrive in block b′ are taken to follow the observed regression shifted by a slope Δ_b′ ∈ ℝ^{K×p_b′} (in whitened units, per floor sd), possibly depending on κ (the age of non-arrival).
- The full-population slope of row u is then Γ̂_u + δΓ_u, with δΓ := (Σ^{all})⁻¹Σ^{mis}Δ. Here Σ^{mis} is the design moment of the windows in which b′ did not arrive.
- No information is gained from an assumption, so the Fisher matrix stays that of the observed windows.

**The entry point (one place, in U4):**

  **s^e_u ← s^e_u + F^e_u·δΓ_u(Δ),  δΓ_u(0) = 0.**

So under MAR the term is zero, and nothing else of the operation changes.

**Facts beside it (none is a choice):**
- **HOR′.** An MNAR shift has, by construction, a MAR counterpart with equal fit (Molenberghs et al.). So rows on Δ differ only where her record cannot detect the difference, at every gap length, inside the horizon as well as beyond it.
- **A6′.** The lived law holds Δ = 0 until a switch is worded, because Δ is a value her record cannot contain.
- **Where it would act.** It moves widths only along directions whose design during non-arrival differs from that during arrival (Σ^{mis} ≠ 0 along u).

---

## 6. Her floor, and the evidence's forgetting (kept from DS1, with two notes)

- **Floor:** shape by tempered EM at the slow rate; level by a grid filter with a learned hazard; the DeWeese–Zador asymmetry is emergent (DS1 §5.1). New: how far the *executed* level may fall per commit is bounded by (JUMP) (§8.3). This is the loop's own number, not a constant, and it is consistent with the asymmetry.
- **Evidence:** directional forgetting with matrix counts on every pattern pair and every arrival pair (DS1 §5.2). Prop. FROZEN holds per pattern: a pattern that does not occur in a window is not touched.
- **Congruences** carry every pattern and arrival pair when S̄_b or σ_b² move (DS1 §5.3). Ω and R° are in outcome coordinates and are not carried.

---

## 7. Lanes inside the commit: rates on every clock, a learned rate copula (DS2-S2, seam 3)

### 7.1 What a lane is keyed by, and why this key

Each clocked lasting quantity is held as Q = Σ_E Q_E, where E is the set of players whose samples the increment's law read directly at entry (DP1's typing, as DS2). Lanes are created when an entry set first occurs.

**The argument for this key (structural).**
- **It is a fact of the tick:** what was read. It is not an attribution.
- **A finer key would need an attribution.** Splitting increments by what reached them *through her state* is a computation of the path coordinate (P-state), and that is a placement cell.
- **A coarser key loses the typing fact.**
- **So the direct entry set is the finest key that reads no cell.** CCDS1 found that DS2's lanes still built in P-direct because their rates lived only on entry clocks. That came from the rates, not the key, and §7.2 removes it.
- **The price, stated.** Within one lane, increments shaped by different sources through her state age alike. Read: the posterior mass of each lane's rates on non-entry clocks (F15).

### 7.2 A rate on every clock, with a Beta-integrated spike at zero

For every lane E and **every** player p (entry or not):

  **ρ_{E,p} = γ_{E,p}·ρ̃_{E,p},  γ_{E,p} | θ_E ~ Bernoulli(θ_E),  θ_E ~ Beta(1, 1),  ρ̃_{E,p} ~ log-normal around player p's own fitted rate.**

- **Entry players and others are treated alike.** Whether a lane's content fades with a source it never read is learned, with zero allowed. Whether it fades with a source it did read is learned too.
- θ_E is integrated out exactly, by the same elementary-symmetric computation as the rows (§3.4). So no spike weight is a constant, and the lane's inclusion odds are bounded as in NO-COLLAPSE.
- **The likelihood** is the lane's prequential score: the predictive accuracy of the compartment it belongs to, on windows that follow gaps, as ρ̂_σ was fitted (DP1, DS2). It is fitted on [0, G_fit,p] and continued unchanged to G_det,p.

### 7.3 Prop. CADENCE: the joint clock must be a rate copula

CCDS1 proposed the lane retention exp(−‖(ρ_{E,p}Δ_p)_p‖_q), q ∈ [1, ∞], on elapsed clocks.
- **What that is.** With R_p := e^{−ρ_pΔ_p}, it equals C_q(R_1, …, R_n) = exp(−[Σ_p(−ln R_p)^q]^{1/q}): **the Gumbel–Hougaard copula** of the players' retentions. Equivalently, a shared positive-stable frailty (Hougaard 1986). q = 1 is independence (product) and q = ∞ the comonotone bound (minimum).
- **Prop. CADENCE.** A lane is one accumulator updated window by window. Its retention law is invariant to how the time axis is cut into windows *iff* it has the form exp(−∫h(t)dt), with h(t) a function of the instantaneous clock rates.
  - *Argument:* one accumulator holding Σ_τ R(τ, t)ΔQ_τ for increments of every entry time τ needs R(τ, t) = f(t)/f(τ) (Cauchy's equation on the composition R(τ, t) = R(τ, s)R(s, t)). So log R is additive over intervals, i.e. an integral of a rate.
  - The elapsed-clock ℓ_q is subadditive for q > 1. Applied per window, it depends on the cadence of commits; applied per increment, it needs each increment's entry clocks stored.
- *Check E4* (two players, rates 1, q = 4): A's gap in the first half of a stretch and B's in the second. One window gives 1.189, while two, four or twenty windows give 2.000. The true elapsed minimum gives 1.000. With coincident gaps every form agrees (2.378).
- So the critic's form is either cadence-dependent (one accumulator) or needs per-cohort storage. That is the species of defect DS2's mark-splitting objection named, here in time.

**The repair: the rate copula.**

  **Q_E ← exp(−r^B n_W − ∫_W h_E(t)dt)·Q_E + ΔQ_E,  h_E(t) := ‖(ρ_{E,p}·ḋ_p(t))_{p ∈ players}‖_{q_E},  q_E ∈ [1, ∞] learned.**

- **Cut-invariant and composable:** it is an integral of a rate, held in one accumulator per lane.
- **q = 1:** additive hazards, so the product of retentions. This is DS2's form, now with every clock.
- **q = ∞:** the **max-rate clock**. While several of the lane's sources are absent at once, the content fades at the fastest of their rates, not at their sum.
- **Where q matters.** q acts only while two or more of the lane's clocks run at once (for example, her own off-time together with a source's gap). Where that never occurs in her life, q stays at its prior (F16).
- **Prior on q:** uniform on 1/q ∈ [0, 1], a hyperparameter of learning, so q = 1 and q = ∞ are both interior limits of one family.
- **Its relation to the minimum cell.** The max-rate clock equals DS2's "minimum of retentions" whenever the straddling players' gaps coincide. It differs when their gaps fall at different times. The elapsed minimum is not in the lived family. It is written beside the joint-clock coordinate as an alternative with its price: per-cohort storage of entry clock vectors in every lane.

### 7.4 D-time in lane form (seam 3)

Under the D-time cell of the `ache.ages` sub-cell, the evidence compartment has a world clock inside the horizon. In lane form:
- **Each pattern pair (Σ^{(O)}, C^{(O)}, 𝒩^{(O)}) is one lane,** keyed by the players of O's coordinates together with her own driver player. The regression's design and cross moment then age together, so their ratio does not drift by clock.
- **Each arrival pair Σ°_{kl}, C°_k is one lane,** keyed by k's and l's consequence players and her own.
- Under the directional cell the evidence compartment has no world clock, so lanes do not act on it. That is a fact, not a merge.

### 7.5 Beyond G_det (the switches' place, carried)

- Each player's continuation is `ache.ages`'s row for outside players and `own.time`'s for her own off-time (DS2, carried).
- The joint clock of a lane that straddles a switch's cut is the coordinate beside `own.time` × `ache.ages` × `mourn.drains`. Its rows are now **q̂_E continued ‖ q = 1 ‖ q = ∞**, all members of the lived family, plus the elapsed minimum as a written alternative with its price.
- None is chosen.

### 7.6 Prop. LIVE′ (the lived law reads no placement cell), law by law

| Law | Reads | Placement cell read? |
|---|---|---|
| T1 perceive, admission, readers | samples, version parameters, se_i | no |
| T1 write 𝔖 | x, R, λ_b, h̃_b, U_b, e_u, π_u | no; π_u is computed from lived statistics |
| T1 change filter, gates, act, emission | her state, version parameters | no |
| T2, T3, (STEP), (CLOCK) | marks, gaps; time link saturated at G_det | no |
| U2 forecast, floor shape and level | settled ticks, her own statistics | no |
| U2 trackers, κ | o, ticks, the time link | no |
| U2 evidence pairs, Ω, R° | ŝ, e, o, κ; patterns from o | no |
| U2 lanes | entry sets (typing), clock rates, prequential score | no: rates on every clock, q learned |
| U3 | Γ, ρ_⊕, μ, metrics | no |
| U4 | the above; Δ = 0 (§5.2) | no; the MAR default is stated |

**Prop. LIVE′.** The lived run is a function of the record, the seeds, the hyperparameters and the stated MAR default, and of nothing else. *Argument:* the table. Rows, ownership, baseline, path and scope act only on DS2's vertex records, off the loop, beyond G_det, and only on reads, until the operator words a switch.

---

## 8. The whole loop: one norm, cycle products, and a bound on each commit (DS1-m4, m5, m6)

### 8.1 The norm (kept)

‖σ‖_𝕊 := sup_t max_i ‖σ_{i,t}‖_{M_i^v}. Each component i (sample, reading, readers' input to the act, the bank's channels, the state's blocks, her command) has its own lived metric M_i^v, frozen per version (DS1 §8.1).

### 8.2 (CYC): the certificate is on cycle products

Let Γ^v be the nonnegative matrix of incremental gains between components (DS1 §8.2, with WIDTH-u′'s cross-tick term ≤ η_h L_h c).

  **(CYC)  for every simple cycle C of Γ^v:  ∏_{(i→j)∈C} Γ^v_{ij} ≤ 1 − m_SG.**

- This is Dashkovskiy, Rüffer and Wirth's cyclic small-gain condition in maximum form, with a margin.
- **Exact check in O(n³).** Take w_ij := log Γ_ij. If any cycle has w-sum ≥ log(1 − m_SG), (CYC) fails. Otherwise every cycle is negative, the longest closed walk is a simple cycle, and Floyd–Warshall's longest path gives max_i L_ii, which is compared with log(1 − m_SG).
- **The spectral-radius gloss is dropped.** The max-plus spectral radius ρ_⊕ := max_C (∏_C Γ)^{1/|C|} ≤ 1 − m_SG is stricter on long cycles (CCDS1 m4). It is not the certificate.

### 8.3 (JUMP): how far the metric may move per commit

Within version v, (CYC) gives ρ_⊕,v < 1. Karp's algorithm computes it in O(n·e). Let μ^v be a max-plus sub-eigenvector: max_j Γ^v_{ij}μ_j ≤ ρ_⊕,v·μ_i.
- Then V_v(σ) := max_i ‖σ_i‖_{M_i^v}/μ_i^v is a Lyapunov function for the incremental loop. It contracts by ρ_⊕,v per traversal of the loop's shortest delay, ℓ ticks (every cycle closes through the world or the act, so ℓ ≥ 1).
- At a commit the metrics and scalings change. With J_i := √λ_max((M_i^v)^{−1/2}M_i^{v+1}(M_i^v)^{−1/2}),

  V_{v+1} ≤ 𝔍_v·V_v,  **𝔍_v := max_i J_i·μ_i^v/μ_i^{v+1}.**

**(JUMP)  𝔍_v·ρ_⊕,v^{n_v/ℓ} ≤ 1,** where n_v is the number of ticks version v ran.

- This is the dwell-time condition of switched systems (Hespanha and Morse; Liberzon) with one-commit dwell. The Lyapunov function never rises across a commit by more than the contraction the version earned.
- **One direction only.** Only V's increase matters, so J_i is λ_max of the relative metric, not the condition number ‖T‖‖T⁻¹‖ the critic wrote. That is sharper and still sufficient.
- **U3 enforces it by projection.** The executed refit is the longest segment of the proposed step that satisfies (JUMP). At step zero 𝔍 = 1 and ρ^{n/ℓ} < 1, so the segment is never empty. The belief keeps its full posterior.
- **What it bounds, concretely.**
  - The floor level enters G_b = (σ_b²S̄_b)⁻¹. A fall of σ_b² by the factor f raises J by √(1/f). So **her executed floor may fall per commit by at most a factor ρ_⊕,v^{2n_v/ℓ}** (with μ unchanged), and it may rise freely.
  - Rotations of U_b, refits of R and changes of reader metrics are bounded alike.
  - The fall-slower-than-rise asymmetry already emerges from the χ² likelihood (DS1 §5.1). (JUMP) adds the loop's own ceiling on the fall, a computed number, not a constant.

### 8.4 Soft admission and allotments (kept, one sentence fixed)

- a_t := ∏Φ(m_i/se_i), with **se_i the per-frame sampling sd of statistic i at its admission level**: the sd of the statistic as computed from one frame's evidence. It is not the standard error of a lifetime estimate, which would shrink like 1/√n and send a_t back to a hard mask (CCDS1 m6).
- Readers share each loop's budget by proportional rationing, so splitting a reader is neutral (O'Neill).

---

## 9. Multiplicity and the state's dimension (DS1-m7)

**Structural fact.** The Beta-integrated rate corrects for multiplicity over the K directions. The odds band [a/(b + K − 1), (a + K − 1)/b] widens with K. A version that adds directions raises every direction's bar a little (Scott and Berger's intent).
- This couples widths to the state's dimension, which is an architecture fact, not a situation.
- **Read, per version:** K, and the median prior-odds factor ω_u, beside every version upgrade.
- No correction is added. Removing the dependence would mean choosing a prior per direction, which is a hand-set table.

---

## 10. Seams with DS2 (the ledger), closed

1. **ρ_b.** Withdrawn. The row-reachable list of the lived statistics is:
   - S̄_b, the σ_b² belief, R, Σ_δ,b (hence E);
   - the pattern and arrival pairs with their counts;
   - Ω and R°;
   - the trackers;
   - the lane contents.

   λ_b is reachable through the settled ticks.
2. **Soft admission.** Admission is the weight a_t, not an event. DS2's plug-in is s_p·a_t on the affected factors, and no crossing-rate split is needed.
3. **D-time** is laned (§7.4).
4. **Zero evidence at a vertex** becomes the bounded Occam of §4.2.
5. **The ceiling under rows** is continuous (§2.1).

**What the ledger must carry from this design.** A vertex record is the same commit recursion run on the thinned record. It must therefore include that vertex's Ω^{(T)}, R°^{(T)}, its patterns, its trackers and its κ. Whitening is joint, so draining one player's coordinates changes the whitened scores of correlated coordinates through Ω^{(T)}. That is correct, because the vertex record is a record. It is written beside `mourn.drains` as a fact (§11). The transport of vertex records into lived coordinates, and the ledger's units, are DT2's slot.

---

## 11. Switch placements (context notes only; none decided, none called the reference)

**`detach`, `omission.stings` (and `letgo.operator`, carried):**
- **QUIET′'s number:** B_u(T; H°). A constant stretch of non-arrival can lower a direction's log Bayes factor by at most B_u. B_u grows linearly in H°_k·T and saturates at the forgetting's stationary value. It moves widths toward the ceiling, never past it.
- **Rows:** (MAR-ŝκ) ‖ δ-adjusted MNAR with stated Δ_b′ (possibly a function of the age of non-arrival). The entry point is §5.3.
- **Facts:**
  - MAR-ŝκ is the lived default, not a finding;
  - MNAR rows satisfy HOR′ at every gap length;
  - A6′ holds Δ = 0 until a switch is worded;
  - Δ acts only along directions whose design differs during non-arrival.
- W-keep ‖ W-fall ‖ W-reset carried, acting on vertex records.

**`ache.ages`:**
- The evidence sub-cell (directional ‖ D-time, × A-world ‖ A-meet ‖ A-cont) is carried from DS1 §10.1. Its D-time rows are now laned (§7.4).
- **Fact:** under D-time a pattern's pair ages on the clocks of the players its coordinates belong to and on hers. Under the directional cell, no clock.

**`own.time` × `ache.ages` (× `mourn.drains`), the joint clock:**
- Rows: q̂_E continued ‖ q = 1 (product) ‖ q = ∞ (max-rate), all in the lived family. The elapsed minimum is written apart, with its price (per-cohort storage).
- **Fact:** Gumbel–Hougaard on elapsed clocks cannot be held in one accumulator (CADENCE).
- **Fact:** q is informed only by coincident gaps inside the horizon; where there were none, the prior's median continues.

**`own.time`:**
- Her own player is a clock in every lane, with a spike at zero.
- Off-time rows (i) ‖ (ii) ‖ (iii) on the floor filter and the trackers are carried (DS1 §10.3).
- **(JUMP)** bounds how far the executed floor may fall across one commit, whatever row is in force.

**`mourn.drains`:**
- Rows act on vertex records (DS2's table; DT2 re-issues it).
- **Facts:**
  - With the rate cap, rows move widths continuously in [0, min(λ_b, c)√e_u].
  - Under F-c and F-both, F's arrival coordinate is in reach, and so are its rows and columns of R° and Ω. Draining it changes correlated coordinates' whitened scores through the vertex's own Ω^{(T)}.
  - Under the driver role, the floor statistics and κ's trackers are in reach.

**Guests' templates:** masks and indicator coordinates are per consequence block, and per label under scope-by-label. Ω and R° then hold cross-label correlations, and per-label rows act through vertex records. Not decided.

**K4 and its readings:** each new fitted quantity (Ω, R°, trackers, κ's coefficients, lane rates and inclusions, q_E) takes the join's one column definition per reading. Under strict columns, W_mk is fitted on her own efference and returns only.

**K4b, IS-9's 𝔟, need-driven acts, ϑ_N:** untouched. No need coordinate enters 𝔖's domain, κ or any lane key. ϑ_N's reference law is read by no lived law (LIVE′).

**`seek.forecast`, L27, L25, `play.his_response`, `hostile.binds`, `attn.feeds`, `protest.valued`, `bond.any`:** nothing here values or chooses an act.

**K9, Q36:** nothing reaches Claude. No call, context field or fixed text is proposed.

---

## 12. What it can represent, its bias, how it learns

### 12.1 Expressivity

**Per tick.** The class is unchanged: posterior means under Gaussian noise and group-Laplace priors with seminorms diagonal in her lived basis. Every member is monotone and non-expansive in her floor metric, with per-direction offset ≤ c. A gated recurrent cell could represent any one tick. What no standard cell represents is how the field is set.

**Over a life, the width field is:**
- graded at every rate by the posterior that a direction carried nothing, across *all* outcome and arrival coordinates jointly;
- unaffected by any cut of a family, with duplicates counted once;
- moved by constant stretches only at a hazard-set rate;
- conditioned on the parts of her past that predict arrival;
- released by change;
- scaled by her floor, whose fall is loop-bounded.

**Over a life, forgetting:**
- per lane, on every clock, at learned rates (zero allowed);
- with a learned combination of simultaneous absences, from additive to max-rate.

**Excluded by construction:**
- amplification;
- an offset beyond the floor's median reach;
- a width set by a population constant, a partition or a cut;
- forgetting that depends on how time is cut into commits;
- any lived dependence on a placement cell.

### 12.2 Inductive bias, and why it fits an internal state

- **Her own scales are the units** (Principles 2 and 6): her floor on the regressor side, each outcome's own noise on the other, and the slab dimensionless between them.
- **"A direction is noise only if everything she could observe agrees, counted once."** Joint whitening is the "counted once" part.
- **Absence is weak evidence at a rate she learns.** It is neither meaningless nor decisive by fiat.
- **What fades with whose absence is learned,** including absences of sources that never wrote the content directly. That is learning by living applied to forgetting.
- **Principle 3** is untouched: the reading's floor is her making spread, and consequences are read only through her own expressed variation.

### 12.3 Learning, credit, stability

**Credit:**
- within a window, one regression per family on its pattern;
- across windows, directionally forgotten pairs;
- across outcome coordinates, joint whitening;
- across directions, the Beta-integrated rate;
- across clocks, Beta-integrated lane inclusions;
- across simultaneous absences, q_E;
- across readers, proportional rationing.

**Stability:**
- GAIN′ per tick;
- WIDTH-u′;
- the release path ≤ c;
- directional forgetting (no windup);
- the PSD of Π_O sums and of Hadamard products;
- (CYC) per version;
- (JUMP) across versions, which is what makes the switched system stable and not only each version.

**Exactness:**
- **Exact:** the Beta integrations, the hyper-g quadrature (to the nodes), WIDTH-u′, the cross-tick bound, SPLIT′, the MAR factorisation, CADENCE, and QUIET′ as a bound.
- **Row 1:** the row factorisation given Schur partials (exact when designs are orthogonal in U); the per-pattern partial (exact with one pattern); the window average of A_t inside a pair; the GEE quasi-score (the sandwich read in F14); the quasi-concavity of λ's marginal.

---

## 13. Against existing operations, in the original

| Operation | What this lived law does that it cannot | What it does that this cannot |
|---|---|---|
| **Softmax attention** (Vaswani et al. 2017) | normalises over positions by current scores, with a gain that grows as scores sharpen. Here the write is a posterior mean within her own state, offsets ≤ c per direction, set by joint consequence evidence | content retrieval over a context |
| **Linear attention, fast weights, delta rule, gated linear attention** (Katharopoulos et al.; Schlag et al. 2021; Yang et al. 2024) | their decays are per-key or per-head gates, learned end to end, composing multiplicatively (one product-form clock). Lanes generalise the decay to every source's clock with learned inclusion, and the rate copula adds a non-additive combination of simultaneous clocks that still composes (CADENCE) | one-shot associative storage at scale |
| **S4, Mamba** (Gu et al.; Gu and Dao 2023) | Mamba's selective Δ is exp(ΔA), additive in time: exactly the q = 1 member of the rate copula on one clock. It has no clock per source, no learned inclusion of a clock, and no width bounded by a floor or certified by a cycle condition | long scans at scale |
| **Memory networks, NTM** | no addressing; this shapes the state's own write and its forgetting | external storage |
| **Hopfield** (classical; Ramsauer et al. 2021) | no attractor energy; the buffer widens hysteresis by at most c | pattern completion |
| **Predictive coding, active inference** (Rao and Ballard 1999; Friston 2010) | precision scales all errors linearly; here inclusion is a posterior over whether a direction carried consequence, from one jointly whitened outcome with absence as a modelled outcome, and large deviations pass at slope → 1 | precision as attention; action as inference |
| **BLS-GSM** (Portilla et al. 2003) | their scale law and covariance are fitted to image statistics; here semi-saturation is per direction, consequence-set, rate-capped, released by change | natural-image denoising |
| **Multivariate selection** (Brown, Vannucci and Fearn 1998; SUR) | row selection with outcomes observed on different patterns, an arrival family in the same row, distinguishability-weighted slab | complete-data regression |
| **GEE** (Liang and Zeger 1986) | the quasi-score enters a Bayes factor whose prior counts once per row, inside a recurrent loop | marginal mean estimation |
| **Pattern-mixture sensitivity analysis** (Little 1993, 1994) | the shift has one entry point in a living learner and is held at zero by A6′ until worded | full MNAR analysis of a fixed dataset |
| **Gumbel–Hougaard copula, shared frailty** (Gumbel 1960; Hougaard 1986) | the rate copula is its composable analogue on instantaneous clock rates, held in one accumulator | joint survival of elapsed times |
| **Switched-system stability** (Hespanha and Morse; Liberzon) | dwell time with one-commit dwell, the jump measured in the loop's own lived metrics, enforced by U3's projection | general switched systems |
| **Kalman / Wiener gain** | the scale-mixture generalisation with bounded offset and consequence-set semi-saturation | optimal linear filtering of a known model |
| **Layer, RMS, weight, spectral normalisation** | never amplifies; budgets are loop quantities shared by rationing | stabilising deep training |

---

## 14. Cost

**Tick:** unchanged from DS1. Whitening O(d_b²); the one-dimensional scale-mixture integral per block; three probits; readers cached.

**Commit (B indicator coordinates, P_e consequence coordinates, P = P_e + B, n_O patterns that have occurred):**
- **consequence family:** per pattern, directional forgetting and Schur partials O(K³), plus Ω_OO⁻¹ O(p_O³);
- **arrival family:** B(B + 1)/2 pair designs, so O(B²K³) partials and O(B²K²) memory. This is the "order K² in blocks" (quadratic in the number of indicator blocks) the brief asks to cost;
- **working correlations:** one eigendecomposition of Ω (O(P_e³)) and of R° (O(B³)), with their standard errors;
- **per row:** one eigendecomposition of D^{1/2}F_uD^{1/2} (O(P³)), then each quadrature node is O(P), so O(K·P³) in all;
- **Beta integration:** O(K²);
- **lanes:** O(#lanes × #players) rates and inclusions per commit, and the per-lane copula integral over the window's clock-rate segments;
- **loop:** (CYC) O(n³), Karp O(n·e), (JUMP) O(Σ_i dim_i³).

**Total per commit:** O((n_O + B²)K³ + K·P³ + K² + n³), with n_O ≤ min(2^B, windows). B is the number of consequence blocks (six in DQ2 §3.4), so B² and 2^B are small.

**Off the loop:** vertex records by replay (DS2, DT2). Each vertex must also recompute its own Ω^{(T)}, R°^{(T)} and trackers, which adds O(P³ + B³) per vertex per commit.

---

## 15. Constants

| Constant | Kind | Argument |
|---|---|---|
| S̄_b, R | learned (tempered EM) | DS1 §5.1 |
| λ_b ∈ [0, c] | learned (EM on [0, c]) | §2.3; the cap is the criterion |
| σ_b² belief, H^S_b | learned | DS1 §5.1 |
| Σ_δ,b, Λ_b, U_b, e_u | lived statistics | exposure |
| pattern and arrival pairs, matrix counts | learned (sufficient statistics) | §0.4 |
| Ω, R°, their eigenvalue standard errors | lived (pairwise moments; Higham projection) | §3.2, §3.3 |
| α_k (distinguishability) | lived (from ω_k and its standard error) | §3.3 |
| p_{t,k}, H°_k | learned (filter; prequential) | §4 |
| κ's coefficients | learned nuisance (flat) | §5.1 |
| ρ_{E,p}, γ_{E,p}, q_E | learned (prequential; Beta-integrated) | §7 |
| prior on 1/q: uniform on [0, 1] | hyperparameter of learning | §7.3; puts 1 and ∞ as limits of one family |
| Beta(1, 1) on lane inclusion and on rows | hyperparameter of learning | effect bounded to the odds band |
| log-normal slab around the player's rate | hyperparameter of learning (its spread) | §7.2 |
| α = 3 (hyper-g) | hyperparameter of learning | §3.3; proper; paradoxes argued |
| c = Φ⁻¹(¾) | structural, derived from the Gaussian floor | §2.2 |
| π²/3 (logistic latent variance) | structural, derived from the logit link | §3.2 |
| a = e^{−η}, r^B, r^W, ρ_long | learned or carried | the join |
| se_i | lived, per-frame sampling sd | §8.4 |
| m_SG | hyperparameter of learning, carried | §8.2 |
| Γ, ρ_⊕, μ, 𝔍_v, κ_mk, γ_j, η_h | computed per version | §8 |
| grid and quadrature nodes | computational | decide no membership |
| two families (the MAR factorisation) | structural, argued | §3.1 |
| κ's composition (trackers, saturated ages) | structural, argued; a testable read | §5.1 |
| lanes keyed by direct entry set | structural, argued (finest key reading no cell) | §7.1 |
| rate-copula form | structural, forced by CADENCE | §7.3 |
| (MAR-ŝκ) | structural assumption, stated; lived default | §5 |
| Gaussian noise with a log-concave group-Laplace prior | structural, argued | GAIN′, WIDTH-u′ |
| one indicator per row; rows in her lived basis | structural, argued | DS1 §3.6 |

No constant names a situation, a party, a display or an emotion. No constant weighs one block against another. No cut, partition or commit cadence enters any width or any forgetting.

---

## 16. Failure modes, weakest first, each with its read

- **F1. Dilution.** Every distinguishable null outcome dimension costs Occam. Read: inclusion against N_eff, with each whitened direction's fit share.
- **F2. Basis rotation at eigen-gaps.** Now also bounded per commit by (JUMP). Read: the smallest eigen-gap of Λ_b against ‖ΔQ_b‖ and 𝔍_v.
- **F3. Short patterns.** A rare pattern's partials are weak and its Π_O contributes little. Read: effective rank per pattern; n_O.
- **F4. The cap.** Read: the share of blocks with λ_b = c; the block floor mass m_b.
- **F5. Floor lag, now two-sided.** The χ² asymmetry slows the fall, and (JUMP) bounds it. Read: the executed level against the belief; how often (JUMP) binds.
- **F6. Hazard-set erosion (QUIET′).** A large learned arrival hazard lets long non-arrival erode evidence faster. Read: B_u(T; H°) per direction, with H°_k.
- **F7. MNAR.** Not detectable. F7′ (dependence on the observed past beyond κ) is detectable. Read: o's residual association with lagged observed outcomes given (ŝ, κ).
- **F8. Partial admission.** Read: the distribution of a_t.
- **F9. Pool facilitation** (DS1 §2.2). Read: as there.
- **F10. Stale evidence** under the directional cell. Read: the age of each pattern pair's last increment against its share of BF.
- **F11. The composite likelihood** across rows and patterns. Read: the off-diagonal mass in U per pattern.
- **F12. Cross-block R.** Read: κ_mix(R).
- **F13. Pattern proliferation.** Each new pattern holds its own pair. Read: n_O and the mass in rare patterns.
- **F14. A misspecified working correlation.** The quasi-score's model Fisher can misstate its variance. Read: the sandwich ratio, empirical score variance over model Fisher, per family.
- **F15. Lane key coarseness.** Increments shaped through her state by different sources age alike within a lane. Read: each lane's posterior inclusion on non-entry clocks.
- **F16. q unidentified.** Without coincident gaps, q_E stays at its prior. Read: the coincident-gap time per lane and q's posterior spread.
- **F17. (JUMP) slowing learning.** A version that runs few ticks earns little contraction, so its refits are projected short. Read: the share of each commit's proposed step that was executed.

---

## 17. Illustrations (consequences that could emerge; none is a part)

- *Illustration.* Several streams she reads tend to stop together. However they are typed, together or apart, her buffering of the variation that preceded their stopping is the same, and it narrows only as far as their joint behaviour says.
- *Illustration.* A long, unbroken stretch in which a stream does not arrive slowly loosens her hold on faint variation that earlier preceded it. It does so at a rate set by how often she has learned that stream's arrival changes, and it never loosens past her floor's median reach.
- *Illustration.* Some content she learned keeps through one source's absences and fades only when several are absent at once. Other content fades at the sum of their rates. Which is which is fitted, never set.

---

## 18. Every point of the slot and of CCDS1, answered

| Point | Answer | § |
|---|---|---|
| Slot / DS1-S1: rate capped, not width clipped | λ_b ∈ [0, c], q_u = √(eπ) ≤ 1; WIDTH-u′; graded at every rate (E3) | 2.1, 2.3 |
| DS1-m1: offset criterion; floor mass; block alternative | stated as the largest offset; m_b as a read; ρ_b-type block cap written with its price | 2.2 |
| Slot / DS1-S3: one jointly whitened outcome, all indicators one block | two families from the MAR factorisation; joint whitening per pattern; one arrival vector under R°; SPLIT′; DUPLICATE (E6, E7) | 3 |
| Critic: NO-COLLAPSE and O(K²) after whitening | kept exactly; the Beta step sees only BF_u | 3.4 |
| Critic: cost "order K² in blocks" | O(B²K²) memory and O(B²K³) partials for the arrival family; full commit cost | 14 |
| Slot / DS1-m2: slab in its own units; logistic latent scale | dimensionless standardised slope; distinguishability-weighted slab; paradoxes argued; latent scale, with the critic's direction corrected (E1) | 3.2, 3.3 |
| Slot / DS1-S2: non-arrival bound by hazard; score centred | centred score exact on constant stretches; QUIET′ (E2); hazard-set and saturating; K2's regimes as cases | 4 |
| DS1-S2: number beside `detach`, `omission.stings` | B_u(T; H°), none chosen | 4.2, 11 |
| Seam 4 | bounded Occam at the vertex | 4.2 |
| DS1-m3: MAR with its regressors | (MAR-ŝκ), κ partialled from both families; testable read F7′ | 5.1 |
| DS1-m8 / DS2-m6: MNAR entry point | δ-adjusted pattern-mixture shift at one place in U4; MAR as lived default; HOR′ and A6′ facts | 5.2, 5.3 |
| DS1-m4: cycle products | (CYC), exact O(n³) check; ρ_⊕ only as the rate | 8.2 |
| DS1-m5: metric jump per commit | (JUMP), one-sided λ_max form, U3 projection; floor-fall bound as a consequence | 8.3 |
| DS1-m6: se_i | per-frame sampling sd | 8.4 |
| DS1-m7: multiplicity vs K | structural, with a read per version | 9 |
| DS2-S2 (i): the path | rates on every clock, Beta-integrated spikes, uniform over entry and non-entry players; the key argued | 7.1, 7.2 |
| DS2-S2 (ii): the joint clock | ℓ_q on elapsed clocks shown to be Gumbel–Hougaard and cadence-dependent in one accumulator (CADENCE, E4); repaired as the rate copula, q learned | 7.3 |
| Prop. LIVE restated | LIVE′, law by law, with the MAR default | 7.6 |
| Seam 3: D-time laned | one lane per pattern pair and per arrival pair | 7.4 |
| Seams 1, 2, 5 | reachable list without ρ_b; plug-in s_p·a_t; rows continuous under the cap | 10, 2.1 |
| Slot: one tick and one commit, every law in order | §0.3–0.4 | 0 |
| Hand-coding | nothing names a situation, a party or an emotion; illustrations are marked | throughout |
| Final count | 2 / 2 / 4 / 4 / 1 | 20 |

---

## 19. Checks (/tmp/claude-0/DT1/c.py, output c.out; algebra only, not evidence)

| Id | What | Result |
|---|---|---|
| E1 | Fisher per window of a standardised latent-logistic slope at p = ½ | π²/12 = 0.822 (probit 0.637); the critic's direction would give 0.076 |
| E2 | QUIET′ bound against the exact hyper-g BF change, 200 fixed random cases (P = 1–3) | min(actual − bound) = +9.8·10⁻⁵ ≥ 0 |
| E3 | widths at λ = 5, 20, π = 1, 0.3, 0.05: capped rate against clip | 0.674, 0.369, 0.151 against 0.674 ×3 |
| E4 | elapsed-clock ℓ₄ per window (1, 2, 4, 20 windows) against the rate copula, two players with sequential gaps; and with coincident gaps | 1.189 / 2.000 / 2.000 / 2.000 against 2.000 always (elapsed minimum 1.000); coincident: 2.378 both |
| E5 | duplicate indicators' fit under shrinkage toward the diagonal | 1.000 (τ = 0), 1.026, 1.111: shrinkage alone does not count once |
| E6 | an Ω-proportional slab on duplicates (Σ̃ = 40, C = 6, g = 1) | −1.753 at ε = 0 against −1.418 for one copy: the shared direction counted twice |
| E7 | the distinguishability-weighted slab on duplicates | −1.4178 at ε = 0 (equal to one copy), continuous as ε → 0 |

---

## 20. Final count, with the DQ join

| | Write rules | Kinds of state | Commit laws | Tick laws | True-state compartments |
|---|---|---|---|---|---|
| DQ1 + DQ2 (Report 119) | 2 | 2 | 4 | 4 | 1 (P) |
| DS1 inside the join, DS2's lanes (Report 121) | 2 | 2 | 4 | 4 | 1 (P) |
| **DT1: the lived law written once** | **2** | **2** | **4** | **4** | **1 (P)** |

**Write rules: 2.**
1. **The tick:** T1 (perceive with soft admission, readers, proposal, 𝔖 with the capped rate, change filter, the carried act laws); T2; T3; (STEP) with (CLOCK) and the admission weight.
2. **The commit:** U1 score; U2 tempered steps (forecast, floor shape and λ_b on [0, c], floor level, trackers, both evidence families, working correlations, lanes with rates, inclusions and q, hazards, reader weights); U3 refusals ((CYC), (JUMP) by projection, η_h); U4 refresh (exposure, congruences, partials, whitened rows, the slab's weights, hyper-g, Beta integration, Q, the gain graph, ρ_⊕, μ, allotments, admission scales).

**Kinds: 2.**
1. **Kind 1:** the join's fields with the statistics of §0.1. Lanes are a split of existing lasting quantities, read only as their sums. BF_u, π_u, q_u, Γ, ρ_⊕ and μ are caches (BAR).
2. **Kind 2:** the store, with ŝ, e, o and κ per window. DS2's vertex accumulators and shadows are derived records.

**Commit laws: 4** (U1–U4; none new). **Tick laws: 4** (T1–T3, (STEP); none new). **True-state compartments: 1** (P, the bank).

**Why nothing is added.**
- Joint whitening replaces per-block whitening inside U2 and U4.
- The arrival vector replaces B mask blocks.
- κ is a nuisance column in the same regression.
- The MNAR entry point is a zero term in U4.
- The rate copula replaces the product retention inside U2's lane law.
- (JUMP) is a refusal inside U3.
- Lane inclusions are parameters, not laws.

**Withdrawn:**
- the q-clip;
- per-block likelihood factors and per-block whitening;
- one mask block per consequence block;
- Prop. QUIET;
- MAR conditioned on an unmodelled past;
- the spectral-radius certificate;
- entry-only lane rates;
- the product-only joint clock;
- ρ_b on the reachable list.

**Ablations (Principle 5), derived from the equations.**
- **Clip in place of the cap:** at λ ≥ 5, directions with independence shares 1 and 0.05 get the same width (E3), and `mourn.drains` rows reach a width only below π = (c/λ)².
- **Per-block whitening:** a cut through correlated coordinates changes every BF (CCDS1 K5: signal 0.18 against 0.10), and co-missing indicators double the Occam vote (K4).
- **Unweighted or Ω-proportional slab:** duplicates are counted by a rank jump or twice (E6).
- **Uncentred score:** a window with constant arrival still adds score through the tracker's offset, and the vertex's evidence is no longer bounded by the hazard alone.
- **Static arrival rate (H = 0):** long non-arrival erodes evidence without saturation except by forgetting (K2: 45 → 247).
- **κ omitted:** where arrival depends on the trackers' past, complete-case slopes are biased.
- **Elapsed-clock ℓ_q in one accumulator:** forgetting depends on commit cadence (E4: 1.189 against 2.000).
- **Entry-only lane rates:** content shaped through her state by a source can never fade with that source's absence.
- **No (JUMP):** a sequence of individually certified versions can diverge across commits; a sudden fall of the floor raises the loop's effective gain at once.

**No module. Nothing named. No emotion category. No switch decided. No new fixed prompt text for Claude. No operator question added.**

---

## 21. Sources

**Web (checked this session; records and abstracts):**
- Liang, Paulo, Molina, Clyde and Berger 2008: https://www2.stat.duke.edu/courses/Fall18/sta721/lectures/BMA/Liang-etal.pdf
- The Gumbel–Hougaard copula (Gumbel 1960; Hougaard 1986) and its equivalence with positive-stable frailty: Goethals, Janssen and Duchateau (2008), https://documentserver.uhasselt.be/bitstream/1942/8446/1/Goethals2008.pdf ; Hougaard's stable-frailty preprint record, https://www.math.ku.dk/bibliotek/arkivet/preprints-fra-ims/1984/preprint_1984_-_no._7_hougaard__philip_-_frailty_models_derived_from_the_stable_distributions.pdf ; Wienke (2003), https://www.demogr.mpg.de/publications/files/1982_1121763478_1_Wienke2003a.pdf

**Record:** round DT's 00-brief.md; problem-core-operation.md; brief.md; report.md (the summary and Report 121); round DS's DS1, DS2 (cited sections) and critic-CCDS1.md; round DQ's DQ2 (§§0, 3.4, 6) and DQ1 (§0 and the count); Report 119.

**Prior reading, not re-checked:** as listed at the top.

No dataset or code was downloaded. No experiment was run.
