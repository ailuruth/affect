# Critic CCDV1, round DV: both angles, reviewing DV1 and DV2

Critic CCDV1, round DV (a deepening round under the daily pace; the only critic), 2026-12-20. I cover both angles of 00-brief.md's Critique:
- **(a) Mathematics, internal consistency and originality.** Shapes, well-definedness, claimed results re-derived, stability, what is learned against what is set; prior work read in the original where I could reach it.
- **(b) The goal and the principles.** Hand-coding (anything that names a situation, and anything that amounts to a built-in episode, context or category), breadth of what could emerge, fit to brief.md's Principles (emotion from a rich learned state, reading the other through her own body, learning by living), and seams.

**Read (binding).**
- Round DV's 00-brief.md, with its Critique section and its interface; problem-core-operation.md; /home/user/affect/brief.md (Goal, Principles 1–10).
- report.md: the summary before Report 123, with the open-questions list and every context note; Report 123.
- Round DU: 00-brief.md, DU1 and DU2 (sections as needed), critic-CCDU1.md in full.
- DV1 and DV2 in full. For the K4 columns: DP1 §5.2 and constraints.md (K4, K4b, L27).

**Independence and checks.** I re-derived the claimed results by hand. Three private files of algebra checks are in /tmp/claude-0/CCDV1/ (c.py, c2.py, c3.py). They evaluate closed forms, one-dimensional ODEs, one-dimensional quadratures and Gaussian Fisher informations on fixed numbers. None models her, another party or a situation, and none is evidence. I cite them only as arithmetic (W1–W6). No git was run, nothing was downloaded, and no simulation was run.

---

## Summary table

| Design | Serious | Minor | Fatal | One operation with the line? |
|---|---|---|---|---|
| **DV1** one intensity, latent paths, cone-certified compensated write | 4 | 9 | no | yes: 2 write rules, 2 kinds, ≤ 4 commit laws (3 + 1 property), 4 tick laws, 1 true-state compartment |
| **DV2** consequence graph in continuous time: OU factors, Cox arrivals | 2 | 8 | no | yes: 2 / 2 / ≤ 4 / 4 / 1 (factor and activation filters are kind-1 state; ONE CUSTOMER is a filing rule in T2; moves are U2 steps on U4's schedule) |

- **Most original: DV1.** ONE-INTENSITY (the filter's intensity and the evidence's intensity are one object at two conditionings), the exact silence law −log(1 + κ₀Λ̂), and CYCLE′ as one cone spectral radius that holds sum-type and max-type certificates as its two corners.
- **Boldest: DV2.** Episodes as continuous-time Markov jump processes whose modulators can only be atoms the graph has already grown, a franchise with no customers, and a structure whose rate of change is counted in information, not in windows.
- **Join:** DV2's graph is the latent world of DV1's filter. The two were written independently and agree on the core equations (the Palm shift m + Pĉ at an event, the compensator −Pĉλ̂ dt in silence, the Cox factor form, the nonlinear missingness entry with δ + Δᵀŝ as its chart). The join stays 2 / 2 / ≤ 4 / 4 / 1 once eight seams close (§3).
- **Hand-coding:** neither design names a situation, a behaviour or an emotion category. DV2's episode covariates are generic: I checked every candidate modulator and found no designer-chosen context, built-in episode or category (§2.4). One DV2 illustration overstates how presence could act (DV2-m6).
- **Switches and Claude text:** neither design decides a switch, and neither proposes fixed text for Claude. Every switch named beside a note is already on the record's list (§4). DV1's K4 table has one incoherent cell and one unlisted constant that decides whether a route exists under the strict columns (DV1-S4). That is a pre-emption to repair, not a decision.
- **The headline findings of this critique:**
  - **DV1's compensated write makes her own acts surprise her** (DV1-S2). Her emission channels are in the filter's sum, and the filter's intensity exceeds the one she acts by, by the factor e^{½κ}. So under C-write each of her own possible acts pushes her written state along her own emission loading, on average. The repair is the own-act typing, written into the filter.
  - **REFINE-CT holds for drift parameters, not for diffusion-scale ones** (DV1-S3, DV2-S1). With fixed per-sample noise, the information on a latent path's diffusion coefficient grows like √n (Gloter and Jacod 2001; W3: 0.86 → 11.19 from 10 to 2000 samples, with I/√n → 0.25). DV1 counts the loadings' latent part in information time. DV2 clocks feature moves on the information of the measurement statistics, and its unit-variance parametrization makes κ_l a diffusion parameter. Both clocks therefore run faster on a faster sensor.
  - **GAIN-W is a statement at frozen caches** (DV1-S1). The run weights are recomputed at τ_n from the same innovations, so the amplification CCDU1 found (1.79) moves into the refresh (W4: total derivative 1.4 and 2.2 at weight slopes 4 and 8). It needs a cache edge in CYCLE′.

**The re-derivations the caller asked for.**

| Claim | Verdict | Check |
|---|---|---|
| DV1 Prop. ONE-INTENSITY | **holds for the world blocks** under the assumed-density filter (Brémaud's innovation theorem). On the z-block it is the projection under a filter whose mean is anchored at the **written** state, so it is the 𝓕-intensity only when 𝔖 is the identity (DV1-m2). Under C-evidence two intensities return (DV1-m3) | by hand |
| DV1 Prop. OCC-TILT | **holds.** 𝒩(m, P)·e^{ĉᵀx} = 𝒩(m + Pĉ, P), exact, with P unchanged | by hand |
| DV1 Prop. SILENCE | **holds for u = ĉᵀm** (the posterior mean of the log-intensity): dκ = −κ²λ̂ dt and du = −κλ̂ dt give d log κ = du, so Δu = log(κ/κ₀), and 1/κ = 1/κ₀ + Λ̂ gives −log(1 + κ₀Λ̂). **It does not hold for the filter's own log-rate** log λ̂ = u + ½κ, which falls by a further ½κ₀²Λ̂/(1 + κ₀Λ̂). The frozen bound log(1 + κ₀λ̂₀T) holds for u but **fails for log λ̂** at large κ₀ (DV1-m1) | W1: Δu = −0.9267 and −1.3289, as DV1 says; Δ log λ̂ = −1.0777 and −2.0641. W5: at κ₀ = 5, λ̂₀ = 0.2, T = 1, Δ log λ̂ = −1.208 against the bound −0.693 |
| DV1 Prop. GAIN-W | **holds at frozen caches.** The kernel is non-negative with unit mass, so \|k̂\| ≤ 1, and D𝔖 ⪯ I. **The total derivative through the cache refresh is not bounded** (DV1-S1) | W4 |
| DV1 Prop. OCC-SIGN | **holds.** The Jacobian of −Pĉλ̂ in m is −Pĉĉᵀλ̂; in the metric P⁻¹ it is −ĉĉᵀλ̂ ⪯ 0. Correctly not credited in the write's metric. It covers m only, not the joint (m, P) or the anchored z | by hand |
| DV1 Prop. REFINE-CT | **holds for drift-type parameters** (C1's mean level: 7.00 = θ²T/q + 2θ, which I confirm, W3b: 6.60 → 6.95). **It fails for diffusion-scale parameters** (loading magnitudes against a unit-innovation latent, ξ's variance and rate, Σ_z, DV2's κ_l): their information grows like √n (DV1-S3, DV2-S1) | W3: Brownian motion with noise ¼, I(σ²) = 0.86, 1.62, 3.18, 6.33, 11.19 at n = 10, 40, 160, 640, 2000; W3b: OU diffusion I(q) = 4.19, 8.16, 16.06 at n = 10, 40, 160 |
| DV1 Prop. BUDGET | **holds as algebra**, with B a clamped leaky bucket: B(t) ≤ B(s) + 2ϑβ₀(t − s) − Ξ(s, t], so log V(t) − log V(s) ≤ B_max − 2(1 − ϑ)β₀(t − s). Two gaps: β₀ changes at refreshes (DV1-m8), and the two trajectories compared share caches that in fact depend on her path (DV1-S1) | by hand |
| DV1 Prop. SELECT | **holds.** The non-event factor with a mixed loading is exp(−Λ⁰e^{αqᵀf}) for persistent content, nonlinear in α and Λ⁰. The Gaussian filter's error is stated, with quadrature as the exact read | W6: exact −0.2468, −0.7515, −1.3621 (α = 0.5) and −0.4467, −0.9710, −1.4443 (α = 1), matching DV1's C5 and CCDU1's V3 to rounding |
| DV1 CYCLE′ | **holds.** It is Collatz–Wielandt in a weighted max-norm: \|Δx_i\| ≤ T_i(μ)‖Δx‖_μ ≤ (1 − m)μ_i‖Δx‖_μ. Since ‖·‖_q decreases in q, r(T_q) ≥ r(T_∞) = the maximum cycle geometric mean, so **CYCLE′ is never weaker than a cycle certificate at any q**. At q = ∞ it is strictly stronger than a product margin: a cycle of length L passes only if its product is ≤ (1 − m)^L (DV1-m7) | W2: 1.7944, 1.2689, 1.0670, 0.9000 at q = 1, 2, 4, ∞, as DV1 says |
| DV2 NULL-MASS′ (3 = 1.5 + 1.5) | **The arithmetic holds; the invariance does not.** m = (Λ − 1)₊ is additive by construction. CCDU1's two cases (one direction at Λ = 4; two at Λ = 2.5) are different spectra, not two cuts of one variation. The generalised eigenvalues of (F^lived, F⁰) are invariant under every invertible linear re-representation, and that holds for e as well. The real gain is (iii), exposure computed on her own latents, which copies do not move (DV2-m1) | by hand |
| DV2 copy merging, noise floor | **holds.** With the pre-step, an exact copy leaves ω = 2/3; an independent sensor gives 0.8. The nugget ½E[(y(t + Δ) − y(t))²] → ψ^nug is identified within the coordinate. Two gaps: the registration maps (DV2-m3), and the frame-rate leak through the moves' clock (DV2-S1) | CCDU1 V6 re-used |
| DV2 REFINE-CT for links | **holds.** The Girsanov log-likelihood is ½g∫ŝ(df + κf dt) − (κ/4)g²∫ŝ², with complete Fisher (κ/2)∫ŝ². At zero frequency the observed Fisher is (κ/2)ŝ²T·S/(1 + S), with S = 2λ²/(κr) | by hand |
| DV2 episode covariates | **generic; nothing designer-chosen slips in** (§2.4) | audit |
| DV2 absence routes | **(R1) and (R2) placed correctly.** One overstatement: closure is invisible to every feature filter under (IC), so presence cannot be "carried by a born feature" (DV2-m6) | by hand |

**Arithmetic used (not evidence).**

| Id | What | Result |
|---|---|---|
| W1 | silence ODE with κ moving, λ̂ = λ̂₀e^{Δu + ½(κ − κ₀)}, λ̂₀ = 2, T = 3 | κ₀ = 0.5: Δu = −0.9267 = log(κ/κ₀) = −log(1 + κ₀Λ̂); Δ log λ̂ = −1.0777. κ₀ = 2: −1.3289; −2.0641 |
| W2 | cone spectral radius of T_i(μ) = ‖(K_ijμ_j)‖_q, K = [[0.9, 1], [0.8, 0.9]] | 1.7944, 1.2689, 1.0670, 0.9000 |
| W3 | Fisher on σ² of Brownian motion on [0, 1], noise variance ¼, n samples | 0.86, 1.62, 3.18, 6.33, 11.19; I/√n → 0.250 |
| W3b | OU (θ = 1, q = 1, T = 5, noise ¼): Fisher on the mean level and on q | mean level 6.60, 6.82, 6.92, 6.95 (limit 7); q: 4.19, 8.16, 16.06 at n = 10, 40, 160 per unit time |
| W4 | write after a refresh, w = p(X)·X + (1 − p(X))·0.2X with p = σ(k(X − 1)) and 𝔖 = identity, at X = 1 | dw/dX = 1.0, 1.4, 2.2 at k = 2, 4, 8 |
| W5 | silence: Δ log λ̂ against log(1 + κ₀λ̂₀T) | (5, 2, 3): −3.162 vs −3.434 (inside); (5, 0.2, 1): −1.208 vs −0.693; (8, 0.5, 1): −2.383 vs −1.609; (2, 0.1, 1): −0.303 vs −0.182 (all three outside) |
| W6 | persistent 𝒩(0, 1) content under exp(−Λ⁰e^{αf}) | listed in the table above |

---

## 1. DV1: one intensity, latent paths, cone-certified compensated write

### 1.1 Strongest form

DV1 closes the defect the line carried for two rounds, and closes it the right way: it removes an object instead of adding one.
- **ONE-INTENSITY.** DU1 had an arrival-family regression λ(ŝ^Φ, ζ) and an undefined proposal intensity. DV1 writes one 𝒢-intensity, log-linear in the latent world x = (z, f, a). Its 𝓕-projection λ̂ = R·exp(ĉᵀm + ½ĉᵀPĉ + ηᵀζ) is at once the filter's own intensity, a closed form in (m, P), and the intensity of Jacod's observed likelihood (the innovation theorem). Her effect on arrivals becomes ŝ^Φ → f (links) → log λ (loadings), with no second regression to disagree with the first. This is the cleanest answer to CCDU1-S1 available. It also turns DU2's arrival family into a Cox factor model inside the filter, which DV2 reached independently.
- **The stated law of non-arrival.** dm = −Pĉλ̂ dt, non-zero exactly along what her model ties to the channel. With SILENCE, the movement over any silence has a closed form, logarithmic and self-limiting. I re-derived it (W1). It holds for the posterior mean of the log-rate; DV1-m1 corrects the statement for λ̂ itself.
- **Latent paths with a sensor floor.** Sensors become noisy views of a latent continuous world, so information on drift-type parameters saturates as frame rate grows (C1, confirmed by W3b). Information time is counted only on lived-read parameters, which is the right idea, even though its list needs one correction (DV1-S3).
- **The write.** 𝔖 is applied once per mark and once to a linear, unit-mass, cache-frozen drift statistic. TICK stays closed, and at frozen caches the composite has gain ≤ 1. §2.4's argument for routing occurrence through the statistic is correct and important: shrinking occurrence jumps per event while passing the compensator as a drift would leave a net negative write under a stream of expected events.
- **BUDGET.** The jump bound becomes a leaky contraction budget that covers both smooth and jump motion of the metric, with DU1's Ṁ condition as its B_max = 0 case. Under DV1's own reading rule (θ only through caches), the metric jumps only at τ_n, so no smoothing θ̄ is needed.
- **SELECT.** The missingness alternative is one mixed loading. Its silence form is the Jacod non-event factor, computed by the filter already running. That is a genuine unification of CCDU1's V3 and V4 points.
- **CYCLE′.** One cone spectral radius of an ℓ_q gain operator. It is ρ(K) where gains add and the cycle mean where they take maxima, and it is never weaker than a cycle certificate (W2). It acts on her own maps against the world's resolvent, so she may believe a near-critical world.
- **Principle 3 as an object.** His timing is read through her emission intensities by the same filter law on a relabelled record. SPAN (observability along her own loadings) and TEMPO (his overall speed absorbed by his baseline) are exactly the right facts. The single writing route (R2, the coupling) is isolated and tabled per column.

### 1.2 Serious objections (4)

**DV1-S1. GAIN-W holds at frozen caches only. The run weights p̄_b (and h̃_b, Q_b) are recomputed at τ_n from the same innovations they then filter, so the amplification CCDU1 found moves into the refresh. BUDGET compares two trajectories as if they shared caches, but the caches depend on her path.**
- **The algebra.** After τ_n the write is 𝔖(Σ_j p̄_j(X_{≤τ_n})·μ_j(t)). Its derivative with respect to innovations before τ_n has the term Σ_j (∂p̄_j/∂X)·D𝔖·μ_j, which is the V13 term, now evaluated once per quantum instead of continuously. W4: with two run hypotheses (full and 0.2 response) and a weight of slope k at the switching point, the total derivative is 1.0, 1.4 and 2.2 at k = 2, 4 and 8.
- **Why BUDGET does not cover it.** BUDGET bounds the expansion of the metric at a cache jump. It does not bound the sensitivity of the cache to the state. The caches are functions of statistics that read ŝ^Φ: the change statistic, the pairs U^{(l)} and I^{(l)}, and P through the anchored z. So δz between two nearby trajectories also changes their caches. That is a feedback edge (state → statistic → cache → write), delayed by up to one quantum. It is in neither T nor the budget.
- **Repair (keeps the core).**
  - State GAIN-W as a partial-derivative statement at frozen caches.
  - Add to T, at U4, one cache edge per block: L_cache,b := sup ‖∂(write map)/∂(cache)‖·‖∂(cache)/∂(statistic)‖·‖∂(statistic)/∂z‖, with the statistic's sensitivity integrated over one quantum. Refuse refreshes whose cache map is steeper than the certificate allows. This is CCDU1's option (b), applied to the cache.
  - Or make p̄_b predictable-only: the prior run-length law under the learned hazard H_b, with the change statistic entering only λ_eff through h̃_b, and h̃_b's own edge in T. That leaves one cache edge instead of two.

**DV1-S2. Her own emissions are in the filter's sum, so under C-write her own possible acts surprise her, with a systematic bias.**
- **What is written.** §0.2 sums the occurrence innovation over every event channel, and §0.1 makes "her own emissions … channels of her own player". §9.1 gives her emission law λ^{her}_j(z) = exp(a_j + d_jᵀz), evaluated at her written state. The filter's projection of that channel is λ̂_j = exp(a_j + d_jᵀm + ½d_jᵀPd_j), with m_z = z (the anchoring).
- **The bias.** If she emits at exp(a + dᵀz), then E[dN_j − λ̂_j dt | 𝓕] = −(e^{½dᵀPd} − 1)·λ^{her}_j dt ≠ 0. Under C-write her written state then drifts along P_{z·}d_j by −(e^{½κ} − 1)λ^{her}_j per unit time whenever she could act. At κ = 0.5 that is 28 % of her emission rate, before 𝔖. Each emission jumps her state by +P_{zz}d_j, toward emitting more. The occurrence innovation on her own channels is then not a martingale under the law her acts actually follow, which breaks §6.1's "each row keeps the write's innovation a martingale".
- **The deeper point.** Her act is not evidence about her state at the intensity she used. The join's own-act typing (her draw is an instrument, never a target; CCM3's grammar) already says so. §9.1 invokes that typing for learning her emission parameters, but the filter of §0.2 does not apply it.
- **Repair (keeps the core).** Write the own-act typing into the filter. Her emission channels enter as known inputs at the intensity she used: they carry no occurrence innovation into the z-write or into P_{zz}. They may still enter the world blocks as conditioning (what she did, as a covariate in others' intensities and in the features' drifts). The table in §6.1 gains one line, "own channels: input only under every C row".

**DV1-S3. REFINE-CT overclaims, and information time leaks frame rate through the parameters that set a latent path's diffusion scale.**
- **The claim.** §3.2 says that the Fisher information on "any parameter of the latent dynamics" converges to its exact-path value and "does not grow with n". §4.2 then counts "loadings' latent part", "the floor's shape" and "feature rates" in I^{lv}, the clock of τ_n.
- **The fact.** Exact observation of a diffusion path identifies its diffusion coefficient exactly, through quadratic variation, so the exact-path information is infinite. With fixed per-sample noise, the information on a diffusion parameter grows like √n: the rate n^{−1/4} of Gloter and Jacod (2001, ESAIM P&S 5, 225–242). W3: I(σ²) = 0.86, 1.62, 3.18, 6.33, 11.19 at n = 10 … 2000, with I/√n → 0.25. W3b: an OU diffusion's information 4.19, 8.16, 16.06 at 10, 40, 160 per unit time.
- **Which of DV1's parameters are diffusion-scale.** f has unit innovation, so the magnitude of a loading Λ_{jl} sets the latent diffusion seen on coordinate j. So do ξ_j's variance and rate (2θ^ξψ^ξ), and Σ_z, which enters the floor S̄ through P. Drift-type parameters (G, Θ with unit diffusion, the mean level of C1) are as DV1 says.
- **Consequence.** τ_n arrives faster on a faster sensor, as √n, through I^{lv}. That is exactly the cadence leak §4.2 set out to remove. The Occam ½log(1 + gI) on those parameters also grows by about ¼ log n.
- **Repair (keeps the core).**
  - Restate REFINE-CT for drift-type parameters. Add the Gloter–Jacod fact for diffusion-scale parameters.
  - Move every diffusion-scale parameter into the measurement class: no contribution to I^{lv} and no Occam term read by a lived law. Caches may read their point estimates, which converge, but never their information.
  - Or count information time only on the low-frequency (zero-frequency spectral) information of each latent, which saturates (DV2's S_l/(1 + S_l) form). That is the cleanest single rule, and the join should adopt it (seam 3, §3).

**DV1-S4 (angle b). The K4 table pre-empts two readings in small ways: one cell invents a use not on record, and an unlisted constant decides whether R2 exists under the strict columns.**
- **Cell (i), "arrival pairs on his channels".** It reads "open as regressor-side evidence only, not with his events as target of her parameters". A Jacod score ∫∇log λ̂(dN − λ̂ dt) on his channel has his events as its response by definition. There is no regressor-side form of it. Under reading (i) ("target only", DP1 §5.2), such a score is barred if K4's scope covers that channel. If the channel is his word times, DP1's word-time clause applies (w-L ‖ w-V; open ‖ barred). Writing a third status pre-empts how reading (i) treats his timing.
- **Γ's prior.** Under the four strict columns, R2's coupling "stays at its prior". §14 lists Γ only as "innate prior or learned per K4 column" and does not say what the prior is. If the prior is 0, his timing cannot write her state under any strict column, and only R1 (conditioning) remains. If it is not 0, an innate coupling from his read state to hers is a hand-set constant. Either way the prior's value decides what Principle 3's writing route is under strict K4, and that is not stated.
- **Neither decides K4.** Both are repairable placements.
- **Repair (keeps the core).**
  - Cell (i): "barred where K4's scope covers the channel; DP1's word-time row where it is his word times; open for world channels".
  - Γ: a placement row beside K4's readings, Γ-prior = 0 ‖ Γ-prior learned from her own self-coupling (her emission state against her own z, which is her own record and K4-free), none chosen. The lived default is stated as a default.
  - Add a scope fact: which of his event channels K4 covers (face and voice onsets, word times, arrivals as such) is the operator's K4 wording. The table should be indexed by it, not assume it.

### 1.3 Minor objections (9)

- **DV1-m1. SILENCE's number beside the switches is for u, not for λ̂.**
  - Δ log λ̂ = −log(1 + κ₀Λ̂) − ½κ₀²Λ̂/(1 + κ₀Λ̂). The extra term is the collapse of uncertainty.
  - "The believed log-rate falls by exactly log(κ/κ₀)" holds for the posterior mean of the log-intensity. The bound log(1 + κ₀λ̂₀T) fails for λ̂ itself where κ₀ is large against λ̂₀T (W5: −1.208 against −0.693).
  - The closed form is for one channel. With several channels, du_k = −Σ_j ĉ_kᵀPĉ_jλ̂_j dt, and a silence on j raises u_k where ĉ_kᵀPĉ_j < 0.
  - **Repair:** quote both numbers (|Δu| ≤ log(1 + κ₀λ̂₀T) and |Δ log λ̂| ≤ log(1 + κ₀λ̂₀T) + ½κ₀), say "for one channel", and give the information-form ODE for the joint case. The saturation bound with restoring rates is sound in form: the steady state solves |Δu|e^{|Δu|} = κλ̂₀/H, and W(x) ≤ log(1 + x).
- **DV1-m2. ONE-INTENSITY on the z-block is a quasi-likelihood.** m_z is her written (shrunk) state, so λ̂ there is not E[λ | 𝓕] under ℳ, and §0.6's "innovations form of the likelihood of ℳ (exact for linear Gaussian parts)" is not exact even there.
  - **Repair:** say "the likelihood under her own filter", exact on the world blocks under the assumed density, and on z exact only when 𝔖 is the identity.
- **DV1-m3. C-evidence reintroduces two intensities.** Its shadow computes λ̂ for the scores while her predictions ignore occurrence, which is DU1's run-together pair as a row.
  - **Repair:** state that ONE-INTENSITY holds under C-write and C-belief only, and that C-evidence pays for its placement with a second intensity.
- **DV1-m4. Link slopes are not dimensionless.** With df = (−Θf + Gŝ^Φ)dt + dB (unit innovation per unit time), f is in √time units and G in 1/√time, so the hyper-g prior on G depends on the unit of world time. The dimensionless slope is G√(2/θ) (the DC response in stationary sd).
  - **Repair:** keep the unit-innovation dynamics (it avoids DV2-S1's κ problem) and put the prior on the dimensionless γ = G√(2/θ), DV2's unit.
- **DV1-m5. Direct loadings d_k bypass the graph.** ĉ_k = (d_k, c_k) lets her state load on any channel's intensity directly, outside the buffet's count-once prior and NULL-MASS.
  - **Repair:** keep d only on her own emission channels (where S2's typing applies) and route every other channel's dependence on her through features.
- **DV1-m6. A supercritical world block certifies nothing.** If r(T_ww) ≥ 1, "holding her coupling gains at their last certified values" keeps gains certified against a world that no longer exists.
  - **Repair:** certify against the world block clipped to r ≤ 1 − m_SG (a bounded uncertain block), or shrink her coupling into that component to the largest gain certified against the clipped block. Also give T_eff for general q, as the fixed point of the monotone world map, which exists when r(T_ww) < 1.
- **DV1-m7. "Never weaker" is right; the max-type corner is strictly stronger.** At q = ∞, CYCLE′ refuses any cycle whose product exceeds (1 − m)^L. A product margin admitted those (a 2-cycle with product 0.85 at m = 0.1 has mean 0.922 > 0.9).
  - **Repair:** say so, so that a DT1-certified loop refused under CYCLE′ is not read as a defect.
- **DV1-m8. BUDGET uses one β₀.** β₀ is certified at the current caches and changes at refreshes.
  - **Repair:** use β₀ := the minimum certified rate over the window, or index the bucket's refill by β₀(t).
- **DV1-m9. ONE CUSTOMER by exact (time, value) identity misses affine copies** (a rescaled duplicate of a coordinate), which give the same Heywood fit.
  - **Repair:** adopt DV2's affine rule, decided from the data (DV2-m3).

### 1.4 Goal and principles (angle b)

- **Hand-coding: none.** Channels are typed by player. The intensities, kernels, run grid and rows are generic. The illustration in §9.2 is marked.
- **Breadth.** Wider than DU1: timing, rhythm, latency, omission and content are read through one latent world. Silence moves her by a stated law. Slow effects of hers on others' arrivals are partly identified under the random-effect baseline.
- **Principle 3.** The best treatment in the line so far: the read is her own law on his record (EXACT), with SPAN and TEMPO. R2 is a coupling block of the proposal model, so his timing enters only along her own emission loadings, as the brief asks. It is "through her own body" in the strict sense. DV1-S4 repairs the table.
- **Principle 6.** Nothing is maximised. The compensator moves her on every expected arrival, satiable or not.
- **Principle 10.** One objective, in a line (§0.6). The slow flow ascends it (m2 qualifies "likelihood").
- **Claude:** nothing reaches Claude, correctly.

### 1.5 CCDU1's objections against DV1: closed?

| CCDU1 | Asked | DV1 | Closed? |
|---|---|---|---|
| DU1-S1 | occurrence gain; filter's own intensity | Pĉ; λ̂(m, P); ONE-INTENSITY | **yes**, with own channels excepted (S2) |
| DU1-S2 | latent paths with per-sample noise | §3; floor; REFINE-CT | **yes for drift-type parameters**; diffusion-scale ones still leak (S3) |
| DU1-S3 | q_info declared; (JUMP) at τ_n and events; Ṁ | q_info a lived constant; BUDGET | **yes**, given S1's cache edge and m8 |
| DU1-S4 | nonlinear MNAR entry; HOR′ nonparametric | mixed loading; SELECT; chart; correction | **yes** (W6) |
| DU1-S5 | C rows; "never" withdrawn | C-write ‖ C-belief ‖ C-evidence; default stated | **yes** (m3 on C-evidence) |
| DU1-S6 | GAIN′ for the run write | cache-frozen linear statistic | **partly**: at frozen caches only (S1) |
| DU1-m1 | widths in information units | §2.5 | yes |
| DU1-m2 | random-effect baseline | §8.1 | yes |
| DU1-m3 | TICK with noise | §2.6 | yes |
| DU1-m4 | THIN | §8.3 | yes |
| DU1-m5 | TILT as a process | §5.2 | yes |
| DU1-m6 | ρ(K); world near-critical | CYCLE′; resolvent | yes (m6, m7) |
| DU1-m7 | citations; narrowed claim | §13 | yes |
| DU1-m8 | kernel bank's ends | §8.2 | yes |
| DU1-m9 | count; kind-1 list | §16 | yes |
| Seams 1–6 | | §1–§7 | 1, 3, 4, 5 yes; 2 partly (S3); 6 partly (S1) |

---

## 2. DV2: the consequence graph in continuous time

### 2.1 Strongest form

DV2 removes the window from DU2 completely and keeps the graph.
- **OU factor processes** with unit stationary variance and learned rates κ_l. Slopes are dimensionless, the transition composes over any cut, and a single family spans reflex-fast to temperament-slow consequences with no time constant chosen.
- **REFINE-CT for links,** exact in its low-frequency form: I_l^obs = (κ_l/2)∫ω_l a_l ŝŝᵀ with ω_l = S_l/(1 + S_l). I re-derived both the Girsanov form and the zero-frequency computation. More sensors, faster sampling, more marks and more events all raise ω monotonically toward 1, never past it. The coloured unique part caps S. This is REFINE stated at the right level, as information about **her effect**, not about the sensor.
- **Cox factors.** The −½‖λ‖² term pins the marginal rate to the tracker, the Palm shift is exactly linear at events, and silences are stated as nonlinear (§3.3). DV2's §3.5 points the host to exactly the definition DV1 adopts.
- **ONE CUSTOMER and the nugget.** An exact or affine copy is not data, and per-sample noise is identified within the coordinate from its own variogram, so agreement between coordinates can never fake precision. That is the principled form of CCDU1's ψ floor. It needs no hardware constant for paths.
- **Exposure on her own latents.** It removes CCDU1's V7 copy effect on her side ((iii) of NULL-MASS′), and the α_c-integrated band is the honest NO-COLLAPSE″.
- **Episodes with graph-born modulators.** Two-state Markov jump processes with log-linear rates. The only modulators allowed are other features' posterior means and her own filtered lived latents, under a count-once prior with positive mass on "unmodulated". A context can modulate episodes only if the record has grown a feature that carries it. The forecast p̄ smoothed at the chain's own rate r_l gives a finite-variation metric with no designer time constant, and the rate constraint puts episodes inside the contraction budget.
- **A franchise without customers,** learned from a prequential retention score; per-accumulator A3 exact, per-restaurant A3 not, with reach masses as reads. This is the honest form of what DU2 overclaimed.
- **NO-RESIDUAL′ restricted,** with the refit gap as a read; and an L8 table law by law that says, for each law, the cut it holds under.

### 2.2 Serious objections (2)

**DV2-S1. The clock of feature moves reads the information of the measurement statistics, which grows with frame rate. The unit-variance parametrization also makes κ_l a diffusion parameter. So structure changes faster, and births cost more, on a faster sensor.**
- **The clock.** §8.1 sets τ^ϰ for features by "the predictable information of … the measurement statistics". These are the loadings, nuggets, slow unique variances and κ's of §0.5(d).
  - Information on a nugget (a per-sample variance) grows like n.
  - Information on loadings against a unit-variance latent, and on κ_l, grows like √n (Gloter–Jacod; W3, W3b).
  - So at most one move per quantum means more moves per unit world time on a faster sensor. §11's row for moves reads "declared"; the frame-rate dependence is in fact there.
- **κ_l.** df = κ(…)dt + √(2κ)dB ties the diffusion to κ. Exact paths identify κ by quadratic variation; noisy dense samples give it √n information. A born feature's Δ𝓛 includes the Occam term on κ_l, which grows by about ¼ log n, so births become slightly harder on faster sensors. That is a logarithmic L8 break in the structure.
- **Repair (keeps the core).**
  - Clock feature moves on the low-frequency information of the **lived-read** statistics only: the per-feature pairs Σ^{(l)}, which already saturate through ω_l, plus the arrival scores. That is DV1 §4.2's rule with DV1-S3's correction.
  - Integrate κ_l's Occam term on its drift-side information. Or adopt unit-innovation dynamics (DV1's form) with the prior placed on the dimensionless slope γ = G√(2/θ). This keeps slopes dimensionless and removes κ from the diffusion.
  - State the retention score of the franchise as a score of the factor filter's innovations, so REFINE applies to it too (otherwise a score summed per sample also grows with n).

**DV2-S2. The episode edge in CYCLE′ and the episode rate constraint are written in π⁰ units, but the write reads √(e_uπ⁰_u). Its sensitivity is unbounded as π⁰ → 0, so neither the certificate nor the budget bound holds where a link is nearly certain.**
- **The edge.** §9's p̄_l → u gain contains ∂√(e_uπ⁰_u)/∂π⁰_u = √e_u/(2√π⁰_u), which is infinite at π⁰ = 0. At π⁰ = 0.01 it is 5√e per unit change of π⁰.
- **The budget.** §6.4 bounds |dπ⁰/dt| ≤ Σ r_{lu}r_l. But the metric is built from Q_b, so its relative rate is about (dπ⁰/dt)/(2π⁰), and that is unbounded near zero. An episode that switches off a nearly certain consequence opens that width from almost zero at an unbounded relative rate.
- **Repair (keeps the core).**
  - Use the band's lower edge (§5.4: π⁰ stays strictly positive at finite J and finite excess) as a lived floor π⁰_min in the gain: the edge becomes √e/(2√π⁰_min)·c·r_{lu}·(sensitivity).
  - Or write the rate constraint on d log π⁰/dt, which is what λ_max(M^{−1/2}ṀM^{−1/2}) actually sees.
  - Or parametrize Q_b on π⁰ rather than √π⁰. That changes the line's group-Laplace instance, so the first option is the conservative one.

### 2.3 Minor objections (8)

- **DV2-m1. NULL-MASS′ (iv) is additivity, not invariance.** "3 = 1.5 + 1.5" compares two different spectra. No invertible re-representation turns one generalised eigenvalue 4 into two of 2.5, because the eigenvalues of (F^lived, F⁰) are congruence-invariant, and that held for e too. What m buys is a choice of measure: a consequence is expected in proportion to excess variance. That choice is argued by Poisson superposition over variance units. Its price is q_u → 1 on heavily lived latents, so where she has varied most the prior alone expects a consequence and narrows the width before any evidence.
  - **Repair:** state (iv) as the choice of measure with its argument, keep (iii) as the real invariance, and add the read "prior π⁰ on the most-lived latents".
- **DV2-m2. The modulator prior depends on structure size.** P(unmodulated) = exp(−α_mΣ_vν_v), and Σν grows with J (each ω̄ ≤ 1).
  - **Repair:** give the α_m-integrated band, as in §5.4.
- **DV2-m3. The typed registration maps are a per-sensor table.** "A fixed scale and offset per sensor type, set when the sensor is typed" is unnecessary: the general clause (exact affine dependence at every shared instant) is decidable from the record.
  - **Repair:** drop the maps. Also state that a split of a class after a late disagreement is a jump of the lived state, paid by (JUMP).
- **DV2-m4. The host's metric is not piecewise constant with episodes.** p̄ is a filter state read continuously by the write, so M moves smoothly. DV1's claim that M jumps only at τ_n must be withdrawn in the join, and BUDGET's Ṁ part is the one that applies. Compatible, but a seam.
- **DV2-m5. Two baselines.** DV2 multiplies a tracker α_k by exp(Σλf − ½‖λ‖²). DV1 makes the log-baseline a latent random effect a_k inside the filter. Both pin the marginal rate, by different laws, and the join needs one.
  - **Repair:** DV1's latent a_k, with −½‖λ‖² absorbed into its mean. ONE-INTENSITY needs the baseline inside λ̂.
- **DV2-m6. Closure is invisible to feature filters, so the §6.1 illustration overstates.** Under (IC), R_k multiplies λ_k, so a closed channel contributes no compensator and no evidence. Presence as such cannot be "carried by a born feature". Only open-time silence can (R2 via the Cox compensator), and closure acts by relaxation (R1).
  - **Repair:** correct the illustration. Add to §13.1 that under (IC) closure reaches activation only through (R1).
- **DV2-m7. "Only through the links" (§3.5) differs from DV1's direct d_k.** The join must take DV2's form for others' channels (DV1-m5).
- **DV2-m8. The gain graph's l → u edge is left to "the host".** Its size is the host's occurrence gain and path gain through D𝔖, including DV1's cache edge (DV1-S1) and own-channel typing (DV1-S2).
  - **Repair:** write it from DV1's equations in the join.

### 2.4 Goal and principles (angle b)

- **Hand-coding: none.** I audited the episode covariates against the slot's demand that no designer-chosen context, built-in episode or category slip in:
  - **Candidates:** every feature's posterior mean (both families) and her filtered lived latents. Both are atoms the graph grows from data, unlabelled.
  - **Excluded:** live shares, open indicators, clock time, enrolment labels, any singled-out channel, need coordinates. These exclusions remove built-ins; they add none.
  - **Masses:** ν_v = m_u or ω̄_{l′}, both lived. The prior has positive mass on the pure Markov IBP.
  - **The chain:** two states, log-linear rates, smoothing at its own rate. These are generic structural choices, argued. No episode type exists, because features are unlabelled and every lived read is a symmetric functional.
  - **Defaults at switch places** (K-world, M-gen, ε_mix = 0, IC) are stated as defaults.
  - **Verdict:** nothing designer-chosen slips in. The only correction is m6's illustration.
- **Breadth.** The widest of the line: unbounded latent structure on every time scale, episodes that depend only on what she has learned to see, shared ways of fading.
- **Principle 3.** Links run from her own variation. It is not touched further, and that is correct for this slot.
- **Principle 7.** Feature streams only; nothing per atom is stored raw.
- **Principle 10.** One objective (§0.3), with moves as steps on it.
- **Claude:** nothing reaches Claude.

### 2.5 CCDU1's objections against DV2 (its DU2 objections): closed?

| CCDU1 | Asked | DV2 | Closed? |
|---|---|---|---|
| DU2-S1 | no windows: evidence, franchise, activation, moves | OU factors, Cox, CTMC, no customers, quanta | **yes for windows**; the moves' clock leaks frame rate (S1) |
| DU2-S2 | copy pre-step; ψ floor | ONE CUSTOMER; nugget; ψ^min | **yes** (m3 on registration maps) |
| DU2-S3 | NO-RESIDUAL restricted; refit gap | §10 | **yes** |
| DU2-S4 | per-accumulator vs per-restaurant A3; reach mass; frozen split as price | §7 | **yes** |
| DU2-S5 | generic activation covariates; absence placed beside three switches | §6, §13 | **yes** (m6; S2 on the episode edge) |
| DU2-m1 | exposure on her own factor model | §5.2 | **yes** for copies; (iv) is a choice of measure (m1) |
| DU2-m2 | α_c-integrated band | §5.4 | yes (m2 asks the same for α_m) |
| DU2-m3 | IBP prior residual | §5.6 | yes |
| DU2-m4 | nonlinear MNAR entry | §3.4 | yes |
| DU2-m5 | R1's formula; jump at births | §4.3, §8.3 | yes |
| DU2-m6 | "generative analogue" | §1 | yes |
| DU2-m7 | the second buffet named | §5.5 | yes |
| DU2-m8 | run and jump forms | §0.4 | yes |
| Seams 7–8 | | §4, §7, §10, §6, §13 | yes |

---

## 3. Joins and special cases

**Neither design is a special case of the other.** DV1 is the time base, the filter, the write and the certificate. DV2 is the selection model, the evidence statistics and the lane key. They were written independently, and they agree on every point where they overlap: the Palm shift at events, the compensator in silence, the Cox factor model, the nonlinear entry and its chart, the reading of NO-RESIDUAL, and CYCLE′ at q = 1.

**Special cases, checked.**
- DU1's arrival family is ONE-INTENSITY's marginal over f with c fixed. DU1's ẽ_k field is DV1's q_kᵀf^𝔢.
- DT1's per-tick write is DV1's write in the per-tick limit (TICK).
- DU2's per-window latent is DV2's OU sampled at the window with κ chosen so that e^{−κW} matches. That is why window length set its evidence.
- DV2's static graph is its own q^↓ → 0 case. The pure Markov IBP is its zero-modulator case.
- The ρ(K) and cycle-product certificates are the q = 1 and q = ∞ corners of CYCLE′.

**Can DV2's graph be the latent blocks of DV1's filter? Yes.** DV1 §3.5 provides the interface, and DV2 §3.5 asks for exactly it. Eight seams remain:

1. **Own-act typing in the filter** (DV1-S2): her emission channels are inputs, with no occurrence innovation into z.
2. **The cache edge in CYCLE′** (DV1-S1, DV2-m8): GAIN-W at frozen caches plus the cache's sensitivity as an edge.
3. **One information clock, drift-side** (DV1-S3, DV2-S1): low-frequency information on lived-read statistics only, with diffusion-scale parameters in the measurement class. **One parametrization:** DV1's unit-innovation dynamics with DV2's dimensionless slope prior (DV1-m4).
4. **The episode edge in log or with a floor** (DV2-S2), and the metric read as smoothly moving (DV2-m4).
5. **One baseline:** DV1's latent a_k (DV2-m5). **One link route:** d only on her own channels (DV1-m5, DV2-m7).
6. **ONE CUSTOMER:** DV2's affine rule, decided from the data, with no registration maps; the nugget identified for paths, with ψ^min for marks only. DV1's hardware σ²_sens survives only as ψ^min (DV1-m9, DV2-m3).
7. **SILENCE's two numbers** beside the switches (DV1-m1), with DV2's (R1)/(R2) absence sizes alongside.
8. **The K4 table repaired** (DV1-S4), and DV2's new fitted quantities (κ, nuggets, activation rates, modulator inclusions) placed under the same column definitions.

**Count.**

| Join | Write rules | Kinds | Commit laws | Tick laws | True-state compartments | One operation? |
|---|---|---|---|---|---|---|
| DU2 inside DU1, with CCDU1's repairs (Report 123) | 2 | 2 | ≤ 4 | 4 | 1 | yes |
| DV1 with the line | 2 (fast flow with filter and write; slow flow) | 2 | ≤ 4 (U1 a property) | 4 | 1 (P) | yes: ONE-INTENSITY removes an object; BUDGET and CYCLE′ are U3 refusals; q_info is U4's schedule |
| DV2 with the line | 2 | 2 | ≤ 4 | 4 | 1 | yes: factor and activation filters are kind-1 state; ONE CUSTOMER is filing in T2; moves are U2 steps at U4 quanta |
| **DV2 inside DV1, eight seams closed** | **2** | **2** | **≤ 4** | **4** | **1** | **yes.** Every seam changes a term, a typing or a refusal inside an existing law. The own-act typing is a typing of the filter's inputs; the cache edge is an entry of T; the drift-side clock is U4's schedule; the episode floor is a constant in U3's gain; one baseline and one link route remove objects. None adds a law, a kind or a compartment |

---

## 4. Hand-coding audit, switches, Claude

| Check | DV1 | DV2 |
|---|---|---|
| Names a situation or behaviour in the mechanism | no | no |
| Names an emotion category | no | no |
| Built-in episode, context or category | no: kernels, run grid and rows are generic | no: modulators are the graph's own atoms; features unlabelled; reads label-free (§2.4) |
| Hand-set table | no. σ²_sens is argued as a device fact (better as ψ^min for marks only, seam 6). Γ's prior is unlisted (S4) | no, except the per-sensor registration maps (m3) |
| Decides an operator switch | no. C-write, (IC) and A ≡ 0 stated as defaults. The K4 table pre-empts two readings in small ways (S4), repairable | no. (IC), ε_mix = 0, K-world, M-gen stated as defaults |
| Switches named beside a note: all already on the record's list? | yes: `omission.stings`, `detach`, `letgo.operator`, `own.time`, `ache.ages`, `mourn.drains`, K4 and its readings, K4b, IS-9's 𝔟, need-driven acts, ϑ_N, `seek.forecast`, L27, L25, `play.his_response`, `hostile.binds`, `attn.feeds`, `protest.valued`, `bond.any`, K9, Q36 | yes: the same set, plus erasing or overlaying and guests' templates. Each was checked against the open-questions list and the context notes |
| New fixed Claude text | none | none |
| New operator question | none | none |

The new rows (C-evidence; the Γ-prior row of S4's repair; M-gen ‖ M-cons; K-world ‖ K-profile ‖ K-hold; the activation sub-cell of the path coordinate) are placements beside existing switches, not new switches.

---

## 5. Picks

- **Most original: DV1.**
  - ONE-INTENSITY makes the line's arrival evidence and its filter one object, by a theorem of point-process theory rather than by a new law.
  - SILENCE gives the line's quantity beside `detach` and `omission.stings` in closed form (with m1's correction).
  - CYCLE′ joins Brémaud–Massoulié's spectral condition and the max-type small gain as two corners of one cone spectral radius, never weaker than either.
  - Each piece has prior parts (Snyder; Rhodes–Snyder; Eden et al.; Gaubert–Gunawardena). Their assembly into a certified, shrunk, cut-free write is not in any work I know.
- **Boldest: DV2.** Episodes whose modulators must be grown before they can act, so no context is chosen by the designer; a franchise without customers; a consequence structure whose births, merges and retirements are counted in information. It gives her a state whose structure, relevance and fading are all learned by living.
- **Strongest operation:** DV2's graph as the latent blocks of DV1's filter, inside the DQ join, with DT2's ledger beside it and the eight seams of §3 closed. Count 2 / 2 / ≤ 4 / 4 / 1.
- **Doors.**
  - DV1 opens Principle 3 further than any round: his timing read by her own law, entering her state only along her own emission loadings, with one coupling.
  - DV2 makes the structure of consequence fully learned.
  - Neither opens Principle 4 (how her state reaches Claude). After eight rounds it is the largest unopened part of the brief.

---

## 6. Interface for DW (DT2 §18, CCDT1 §6, CCDU1 §6, with my amendments)

Keep every invariant: GAIN′, WIDTH-u and OPEN in information units, NO-COLLAPSE″, QUIET′, CYCLE′, A6′/LIVE′, EXACT, UNIT-FREE, FRAME, HULL per path, L8, EQUIVARIANT CARRY, the one objective, the ½log N fact, NO-CUT′, ONE CUSTOMER, and lived defaults stated as defaults. Keep the four prohibitions. I add:
- **OWN-ACT:** her own emissions enter every filter as known inputs at the intensity she used. No occurrence innovation of her own act enters her write.
- **DRIFT-CLOCK:** information time and every lived Occam term count only low-frequency information on lived-read statistics. Diffusion-scale parameters are measurement parameters (Gloter–Jacod).
- **TOTAL GAIN:** GAIN′ and CYCLE′ include the caches' sensitivity to her path as an edge.
- **LIPSCHITZ EDGES:** every edge of T is Lipschitz on the region the lived law can reach, by a stated floor where a square root or a log enters.

---

## 7. Slots for round DW (a deepening round: 2 designers, 1 critic, daily pace at 14:00 KST)

| Slot | Deepens | Task |
|---|---|---|
| **DW1** | **DV1, hosting DV2's graph: the join written as one operation** | Close DV1-S1 to S4 and the join's seams 1, 2, 3, 5, 7, 8:<br>- own-act typing in the filter (OWN-ACT);<br>- the cache edge in CYCLE′ and GAIN-W as a total-derivative statement;<br>- one drift-side information clock, with diffusion-scale parameters moved to measurement and REFINE-CT restated;<br>- unit-innovation dynamics with the dimensionless slope prior;<br>- one baseline, and d only on her own channels;<br>- SILENCE's two numbers and the multichannel form;<br>- the K4 table repaired (cell (i), the Γ-prior row, the scope of his channels), none chosen.<br>Then take R2 as an object: what the coupling can and cannot carry under each C row, from the equations. Final count. |
| **DW2** | **DV2, inside DW1's host: episodes and structure certified** | Close DV2-S1, S2 and the join's seams 4 and 6:<br>- feature moves clocked on lived-read, low-frequency information;<br>- κ's Occam term drift-side;<br>- the franchise's retention score as a score of filter innovations;<br>- the episode edge in log-rate or with the band's floor; the metric read as smoothly moving;<br>- ONE CUSTOMER decided from the data, without registration maps; ψ^min for marks only;<br>- the α_m-integrated band;<br>- NULL-MASS′ restated as a choice of measure, with its read;<br>- closure's route to activation corrected; (R1)/(R2) sizes beside `mourn.drains`, `detach` and `ache.ages`, none chosen.<br>Also: what dynamics of her state the joined operation can span (the class of written trajectories as functionals of the record), derived, not listed. Final count. |
| **Critic (one)** | both angles | Above all:<br>- whether OWN-ACT, DRIFT-CLOCK, TOTAL GAIN and LIPSCHITZ EDGES now hold law by law;<br>- whether the join stays ≤ 2 / 2 / 4 / 4 / 1;<br>- whether any K4 cell or coupling prior pre-empts a reading;<br>- whether any context enters episodes other than through grown atoms. |

**For DX (the widening round after DW).** Give a full slot to Principle 4: how her state reaches Claude only by changing how it processes, never as numbers, labels or state words in its prompt. The slot should derive the route from the core's equations (for example, what of the written state, the widths or the episode forecasts may shape Claude's processing, and through what typed channel), keep `send_snippets`, K9, Q36 and K4 undecided, and propose no fixed text. The second DX slot could take the expressivity question from a different field, if DW2 leaves it open.

---

## 8. Sources

**Web (checked this session; records and abstracts only, nothing downloaded):**
- Gloter, A. and Jacod, J. (2001). Diffusions with measurement errors. I. Local asymptotic normality. *ESAIM: Probability and Statistics* 5, 225–242. doi:10.1051/ps:2001110 (https://www.numdam.org/item/PS_2001__5__225_0). The abstract gives the rate (ρ_n/n)^{1/4} for the diffusion parameter, n^{−1/4} when the error variance does not depend on n, with an explicit limiting Fisher information. I used the rate only.

**In the record (read this session):** round DV's 00-brief.md, DV1 and DV2 in full; problem-core-operation.md; /home/user/affect/brief.md; report.md (the summary before Report 123, with the open-questions list and context notes, and Report 123); round DU's critic-CCDU1.md in full; DP1 §5.2; constraints.md on K4, K4b and L27.

**Prior reading, not re-checked:**
- Brémaud (1981), the innovation theorem; Snyder (1972); Rhodes and Snyder (1977); Eden, Frank, Barbieri, Solo and Brown (2004); Brémaud and Massoulié (1996).
- Gaubert and Gunawardena (2004); Collatz (1942); Wielandt (1950); Dashkovskiy, Rüffer and Wirth (2007).
- Møller, Syversveen and Waagepetersen (1998); Macke et al. (2011); Wonham (1964); Van Gael, Teh and Ghahramani (2009); Valera et al. (2015); Hughes and Sudderth (2013); Martin and McDonald (1975).
- Scharfstein, Rotnitzky and Robins (1999); Molenberghs et al. (2008).

No experiment was run. No dataset or code was downloaded. No git command was run.
