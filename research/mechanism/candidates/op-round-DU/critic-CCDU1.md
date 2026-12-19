# Critic CCDU1, round DU: both angles, reviewing DU1 and DU2

Critic CCDU1, round DU (a widening round under the daily pace; the only critic), 2026-12-19. I cover both angles of 00-brief.md's Critique:
- **(a) Mathematics, internal consistency and originality.** Shapes, well-definedness, claimed results re-derived, stability, what is learned against what is set; prior work read in the original where I could reach it.
- **(b) The goal and the principles.** Hand-coding (anything that names a situation, and anything that amounts to a built-in episode or category), breadth of what could emerge, fit to brief.md's Principles (emotion from a rich learned state, reading the other through her own body, learning by living), and seams.

**Read (binding).**
- Round DU's 00-brief.md, with its Critique section and its interface; problem-core-operation.md; /home/user/affect/brief.md (Goal, Principles 1–10).
- report.md: the summary before Report 122, with the open-questions list and its context notes; Report 122.
- Round DT: DT1 §8 (the loop certificate), DT2 §18–20, critic-CCDT1.md in full.
- DU1 and DU2 in full.

**Independence and checks.** I re-derived the claimed results by hand. Two private files of algebra checks are in /tmp/claude-0/CCDU1/ (c.py → c.out; c2.py → c2.out). They evaluate closed forms or one-dimensional integrals on fixed numbers. None models her, another party or a situation, and none is evidence. I cite them only as arithmetic (V1–V13 below). No git was run, nothing was downloaded, and no simulation was run.

---

## Summary table

| Design | Serious | Minor | Fatal | One operation with the line? |
|---|---|---|---|---|
| **DU1** one compensated write: arrivals, marks and clocks as intensities | 6 | 9 | no | yes: 2 write rules, 2 kinds, 4 commit laws (U1 now a property of the integrals, so ≤ 4), 4 tick laws, 1 true-state compartment |
| **DU2** the exchangeable consequence graph: buffet and clock franchise | 5 | 8 | no | yes: 2 / 2 / 4 / 4 / 1 (the graph and the franchise are statistics and caches inside U2 and U4; moves are U2 steps refused under U3) |

- **Most original: DU1** (Prop. TICK, a seam in the lived write that only a change of field could show, and the compensator as the one carrier of non-arrival).
- **Boldest: DU2** (every list of the line, its rows, patterns, lanes and outcome coordinates, replaced by an exchangeable random structure learned by living).
- **Join:** DU2's graph lives inside DU1's continuous-time write, as the selection model and as the latent processes the intensities and path drifts load on. Each design repairs one of the other's serious defects: DU2's REFINE repairs DU1's path model (DU1-S2), and DU1's NO-CUT and TICK repair DU2's windows (DU2-S1). The join stays 2 / 2 / 4 / 4 / 1 (§3).
- **Hand-coding:** neither design names a situation, a behaviour or an emotion category. Illustrations are marked. Two angle-(b) points are serious:
  - DU1's compensated write is a lived default at the place of `omission.stings` and `detach`, and DU1 states that these switches can never act on non-arrival (DU1-S5);
  - DU2's activation chain picks presence as the one modulator of episodes, and opens a new lived route by which a source's absence changes her widths, not placed beside any switch (DU2-S5).
- **Switches and Claude text:** neither design decides a switch, and neither proposes fixed text for Claude. Every switch named beside a note is already on the record's list (§4).
- **Widest doors:** DU1 partly opens Principle 3 (reading his timing through her own emission intensities, as a read). DU2 takes a step toward content-dependent selection. Neither opens Principle 4.

**The re-derivations the caller asked for.**
- **DU1 Prop. TICK holds** (V1). With a Laplace prior of rate 2, a unit floor and a steady whitened drift of 1 per unit time over 4 time units, applied to noiseless one-tick increments, the written share is 0.3177, 0.2688, 0.2573, 0.2545 and 0.2538 at 1, 4, 16, 64 and 256 ticks, against a slope at zero of 0.2536. That matches DU1's figures. With the floor noise averaged in, the limit is E[𝔖′(ε)], about 0.30, not 𝔖′(0) (0.318, 0.306 and 0.302 at 1, 4 and 64 ticks). The conclusion stands: the per-tick write tends to a fixed linear gain. The figure is noise-dependent (DU1-m3).
  - The seam holds whether the per-tick floor scales with tick length (Brownian innovations) or not (white per-tick innovations). In both cases the whitened signal per tick goes to zero.
- **DU1's claim that cycle products do not suffice where excitations add holds** (V2). Take K = [[0.9, 1.0], [0.8, 0.9]]. Every simple cycle's product is ≤ 0.9, and ρ(K) = 0.9 + √0.8 = 1.7944.
  - This is a finding about the line, not only about point processes. DT1 §8.2 states (CYC) as Dashkovskiy, Rüffer and Wirth's condition "in maximum form", with the max-type norm max_i‖σ_i‖. Her state is driven by a **sum** of innovations over channels, so the incremental bounds the line uses are sum-type unless each gain is inflated by its in-degree. The line's certificate was insufficient wherever this holds (DU1-m6).
  - Brémaud and Massoulié (1996) state the multivariate spectral-radius condition themselves (their Theorem 7, as secondary sources quote it). DU1 can cite it as theirs.
- **DU1 Prop. TILT holds only in a narrow sense** (V3, V4).
  - Exponentially tilting N(μ, σ²) by e^{αx} gives N(μ + σ²α, σ²). That is exact, and DU1's C2 is right.
  - Its consequence holds only for content that is independent from instant to instant. Under a persistent content field, a silence of compensator mass Λ₀ selects content by exp(−Λ₀e^{αẽ}), not by a tilt. The unseen mean is then nonlinear in α and depends on Λ₀ (V3: at α = 0.5 it is −0.247, −0.752 and −1.362 at Λ₀ = 0.5, 2 and 5).
  - Under DU1's log-linear intensity, a slope tilt (Δ ≠ 0) leaves a quadratic term in ŝ in the observed arrival intensity, with coefficient ΔΓ + Δ²Ω/2 (V4: 0.411). So the tilt is not absorbed into the baseline and β, and it is partly identified by functional form (DU1-S4).
- **DU1's moving-metric contraction holds as algebra and fails as applied** (V11). Ṁ + FᵀM + MF ⪯ −2β₀M + 2ϑβ₀M = −2(1 − ϑ)β₀M is right. But in DU1's own operation the metric is not differentiable: the caches jump at the refresh stopping times, and θ is driven by a martingale with jumps at events. So (JUMP) is still needed (DU1-S3).
- **DU2's prior of no consequence is invariant to cutting only under cuts that keep exposure** (V7).
  - P(no link into A) = ∏(1 − q_u) = exp(−α_c Σe_u) is exact for one feature, and it is invariant to rotation inside a lived eigen-subspace and to adding unlived or duplicate-difference directions.
  - It is not invariant to a genuine re-cut, because e(Λ) = 1 − 1/Λ is not additive. One direction at Λ = 4 has e = 0.75. Split into two at Λ = 2.5 each (the same excess), the exposures sum to 1.2.
  - A second noisy sensor of her own variation raises e on the sum direction: 0.50 → 0.667 → 0.75 for one, two and three copies at signal-to-floor 1.
  - DU2's check R3 assumes the exposures sum to the same trace, so it is tautological (DU2-m1).
- **DU2's near-duplicate result holds in substance** (V5). Its figures come from F = 40ω with ω = 2ρ/(1 + ρ) and the score held at 6:
  - I get −1.4178, −1.4173, −1.4131, −1.3938 and −1.3070 at ρ = 1, 0.999, 0.99, 0.95 and 0.8;
  - DU2 gives −1.3941 and −1.3131 at the last two (small arithmetic drift);
  - with the score scaled by ω as the E-step implies, I get −1.4178, −1.4177, −1.4176, −1.4166 and −1.4104.

  Either way a near-copy counts once. The comparison with CCDT1 Q4 is fair only near ρ = 1, and an exact copy of a *noisy* coordinate is a different case, which breaks L8 (DU2-S2).
- **DU2's lane growth holds as the standard franchise expectation.** The expected number of tables per restaurant is α_ℓ log(1 + n_E/α_ℓ), and the expected number of dishes is γ_ℓ log(1 + T/γ_ℓ). But n_E counts window customers, so the rate depends on window length (DU2-S1).

**Arithmetic used (not evidence).**

| Id | What | Result |
|---|---|---|
| V1 | Laplace (rate 2), unit-noise posterior mean; written share of a steady drift of 1 over T = 4 at n ticks; noiseless, then noise-averaged | 0.3177, 0.2688, 0.2573, 0.2545, 0.2538 (n = 1…256); slope at 0 = 0.2536; noise-averaged 0.318, 0.306, 0.302 (n = 1, 4, 64) |
| V2 | K = [[0.9, 1], [0.8, 0.9]] | cycle products ≤ 0.9; ρ = 1.7944 |
| V3 | unseen mean of persistent N(0, 1) content after a silence of compensator mass Λ₀ under a tilt α | α = 0.5: −0.247, −0.752, −1.362 at Λ₀ = 0.5, 2, 5; α = 1: −0.447, −0.971, −1.444 |
| V4 | log E[e^{αẽ} \| s], ẽ \| s ~ N(Γs, Ω), α = δ + Δs; Γ = 0.7, Ω = 0.49, δ = 0.3, Δ = 0.5 | quadratic coefficient in s: 0.411 |
| V5 | link log BF, F = 40ω, ω = 2ρ/(1 + ρ); score fixed at 6, or scaled by ω | fixed: −1.4178, −1.4173, −1.4131, −1.3938, −1.3070; scaled: −1.4178, −1.4177, −1.4176, −1.4166, −1.4104 |
| V6 | one coordinate (λ = 1, ψ = ½) against an exact copy | ω = 0.667; copy read as independent noise 0.800; maximum-likelihood fit (Heywood) 1.000 |
| V7 | exposure e = 1 − 1/Λ: duplicated own sensors; a re-cut of Λ = 4 | 0.50 → 0.667 → 0.75; split (2.5, 2.5) sums to 1.2 against 0.75 |
| V8 | Fisher about γ over 10 time units with a unit-innovation latent per window | 10, 20, 40 at windows of 1, ½, ¼ |
| V9 | probit selection, E[f \| o = 0] − μ (Heckman shift) | −0.289, −0.564, −0.916, −1.320 at μ = −1, 0, 1, 2: nonlinear |
| V10 | p-thinning of an event channel | Fisher × p |
| V11 | contraction rate with metric motion share ϑ = 0.4, β₀ = 1 | 0.6 = (1 − ϑ)β₀ |
| V12 | a path read as point samples with white per-frame noise σ² = ¼, Y = ∫y dt, Σ̂ from quadratic variation | info on drift 40, 160, 640 at 10, 40, 160 frames: grows with frame rate |
| V13 | the run-mixture write with run weights that depend on the same innovation (c2.py) | dWrite/dx up to 1.79 > 1 where the run posterior switches sharply |

---

## 1. DU1: one compensated write

### 1.1 Strongest form

DU1 is genuinely its field. It does not rename the line. It takes one fact of counting-process theory, that a filter's innovation is dN − λ dt, and follows it through every law:
- **Her state moves by the compensated measure.** The compensator is the only place where non-arrival enters. The arrival family becomes Aalen's multiplicative intensity with the at-risk indicator R_k, under Jacod's likelihood. There is then no missing datum in an event channel: silence is an observed outcome, exp(−∫λ).
- **Prop. TICK.** This is a seam in the lived law that five rounds missed. A sparse log-concave prior is not closed under convolution, so "the same prior per tick" names a different signal process at every tick length, and the buffer tends to a fixed linear gain. I re-derived it (V1). The repair puts 𝔖 on the drift over the believed run, in units of her own expected run, and on each jump. It is the right kind of repair: the argument of 𝔖 becomes a path functional.
- **Prop. NO-WINDOW.** It turns CCDT1's EW centring from a choice into a derivation: profiling a baseline that changes at hazard H°_k is an exponential mean at time constant 1/H°_k. With the lag-kernel bank it also scores delayed effects. Where the blindness remains, it sits at a scale her record learns.
- **Coincidences.** ⟨M_k, M_l⟩ = 0 without common jumps, so R° is replaced by modelled coincidence intensities. NEAR-COPY for events is then continuous and does not move with sample counts.
- **CADENCE as product integration** (Gill and Johansen), with CCDT1-m4's widening built in. Prop. MO reads the rate copula as a Marshall–Olkin common-shock coupling, and the union rate ranges exactly over [max r, Σ r]. I re-derived both.
- **The one objective in a line (§8),** with the ½log N per direction stated in information time.
- **Sum-type composition needs ρ(K)** (V2). This is a real defect of the line's certificate, found by changing the field.
- **The SRR tilt** as the alternative to independent censoring, kept at zero by A6′ with one entry point.

### 1.2 Serious objections (6)

**DU1-S1. As written, the compensator term vanishes, so the headline ("she moves when something expected does not come") does not follow. The filter's intensity and the arrival family's intensity are two objects run together.**
- **The algebra.** §0.2's jump innovation is ΔX = S^{−1/2}G_k(y − ŷ), with ŷ the predicted mark mean. Then the compensator term is ∫G_k λ̂ f̂(dy) dt = λ̂·G_k·E_f̂[y − ŷ] dt = 0. A gain linear in the mark innovation has zero compensator.
- **When it is not zero.** Only when the event's occurrence itself carries information about the filter's state, as in Snyder's filter: dẑ = P∇_ẑ log λ(ẑ)(dN − λ dt). That needs λ̂_k as a function of the **filter's** state z̃.
- **What DU1 has instead.** DU1's λ_k depends on ŝ^Φ (her past written deviation) and ζ, not on z̃. That is the arrival family's evidence model, a regression for widths, not the filter's predictive intensity.
- **Repair (keeps the core).**
  - Write G_k(z̃, y) = Π(z̃)∇_{z̃} log λ̂_k(z̃) + K_k(z̃)(y − ŷ): an occurrence gain plus a mark gain.
  - Define λ̂_k(z̃) as the proposal filter's predictive intensity, a learned function of z̃ inside the forecast flow f_φ's model.
  - State that the arrival family's λ_k(ŝ^Φ, ζ) is a separate object of the slow flow, used only for evidence.
  - The drift then gains −λ̂ Π∇log λ̂ dt, the term the design is about. GAIN′ and the loop certificate must include this edge (the occurrence gain is a z̃ → z̃ feedback through λ̂).

**DU1-S2. The path model makes information grow with frame rate for real sensors, so SPLIT-P(ii), "no lived law needs Σ_k's estimation error", and the floor all depend on sampling rate.**
- **The model.** A path is dY = h(z)dt + Σ^{1/2}dW, with Σ read from quadratic variation. A face or voice feature is a level sampled with per-frame noise of roughly constant variance σ².
- **The consequence.** Read as increments ΔY = y_iΔt, the quadratic variation gives Σ̂ = σ²Δt, and the information on a drift is T/Σ̂ = n/σ². It grows linearly with frames (V12).
- **DU1's own escape does not cover it.** DU1 lists this as failure mode 2 ("misspecified"), but white per-frame noise is the main case, not an edge case. Its case (iii), "a new measurement adds information", does not apply: a faster camera of the same face is refinement of one content, whose information must saturate at the face's own variability.
- **Where it reaches.** The same Σ sets the floor S that TICK's repair whitens by, so the run-form noise units inherit the rate.
- **Repair (keeps the core).** Make every path channel a state-space reading:
  - a latent feature path (an OU or diffusion with innovation rate per unit world time, learned);
  - observed through per-sample noise with its own variance.

  Information about her state then saturates at the latent path's own innovation as sampling refines. This is DU1's own C5c coloured case, and it is DU2's REFINE in continuous time. State SPLIT-P under this model. Keep the semimartingale form only for the latent path.

**DU1-S3. NO-CUT and the moving-metric contraction are idealisations. The lived law reads caches recomputed at the information-time stopping times τ_n, and θ is driven by a martingale, so the metric jumps and Ṁ does not exist.**
- **The cut that remains.** §0.3 makes U4's caches (Bayes factors, π_u, q_u, widths, Q_b, the gain graph) left limits recomputed at τ_n := inf{t : tr I(t) − tr I(τ_{n−1}) ≥ q_info}. The write reads them, so the lived trajectory depends on q_info.
- **The size of the error.** The caches track the Doob–Meyer pairs, which accumulate at rate O(1), not O(ε). So the staleness is O(q_info) in information, not "O(ε·q_info)".
- **The metric.** M = M(caches, θ) is piecewise constant with jumps at the τ_n. Between them, θ follows dθ = ε𝒫[∇ d𝓛], with jumps at events and a diffusive part from the path channels. Neither is differentiable, so the Lohmiller–Slotine Ṁ condition does not apply as written, and DT1-m3's repair is not closed by it.
- **Repair (keeps the core).**
  - Declare q_info a lived constant in information units, a hyperparameter of learning. It is cadence-free and split-invariant, which is better than DT1's windows, but it is a cut, and the design should say so.
  - Keep (JUMP) with θ at every τ_n and at every event.
  - Use the Ṁ term only for a finite-variation component of the metric: read M from an exponentially smoothed θ̄ with dθ̄ = (θ − θ̄)dt/τ_M.
  - For the martingale part, either bound it in expectation (stochastic contraction in the sense of Pham, Tabareau and Slotine 2009) or freeze it per stopping interval.
  - Alternatively, update the Bayes factors incrementally per event (rank-one updates), and drop the refresh from the write.

**DU1-S4. Prop. TILT, HOR′ and "the arrival family is not moved by the tilt" hold only for instant-to-instant independent content and a baseline that is unrestricted in ŝ. Neither holds in DU1's operation, and these are facts placed beside switches.**
- **Persistent content.** ẽ_k(t) is a "potential content field". Any realistic content persists, and then a silence selects by exp(−Λ₀e^{αẽ}). The unseen-content shift is nonlinear in α and depends on the silence's compensator (V3). So the "exactly level and slope" form is the instantaneous, first-order chart of the entry.
- **The baseline.** SRR's non-identification needs λ⁰ unrestricted in the observed history. DU1's λ⁰ = α_k·exp(βᵀŝ^Φ + ηᵀζ) is log-linear. Integrating the tilt with Δ ≠ 0 over ẽ | ŝ gives a term quadratic in ŝ (V4). So the observed arrival intensity is moved, and Δ is partly identified by functional form. That is exactly the kind of identification Molenberghs et al. warn must not be trusted.
- **A small error.** The entry δΓ = (I^{all})⁻¹I^{mis}·Ωα treats α as a vector, but α(t) = δ + Δᵀŝ^Φ(t) is a process.
- **Repair (keeps the core).**
  - State the entry as one function δΓ(κ, ŝ, Λ̂ over the stretch), with δ + Δᵀŝ its first-order chart. It is still one entry point, zero under (IC).
  - State HOR′ relative to a baseline that is nonparametric in (ŝ^Φ, ζ), and add: "under the lived log-linear baseline, Δ is identified only by functional form and is never read."
  - Write δΓ as the missing-set regression ∫_{mis} ŝ(Ω(δ + Δᵀŝ))ᵀ.
  - Correct the switch note in §10 accordingly.

**DU1-S5 (angle b). The compensated write puts a lived default at the place of `omission.stings` and `detach`, and DU1's typing fact narrows those switches' reach.**
- **What the record asks.** It words `omission.stings` as "may a missed routine kindness sting?". Under S1's repaired write, a missed routine arrival on any channel moves her written state by the compensator, buffered by 𝔖.
- **What DU1 says.** §10 states that "these switches act on the content that would have come, and on closure, never on non-arrival as such".
- **Why that is a choice.** It is a choice of where the switches can act, made by the mechanism. Their "off" side ("an omission does not move her") is then unimplementable.
- **What would be neutral.** Nothing named is involved, and a Bayesian filter must update on non-events. But the filter's belief (z̃) and the write (z) are different things. That non-arrival enters the **write** is a lived default, of the same kind as MAR-ŝ.
- **Repair (keeps the core).**
  - Write two rows beside `omission.stings` and `detach`: (C-write) the compensator drift enters the written drift ‖ (C-belief) it enters the proposal filter and the evidence only, not the written drift.
  - State the lived default as a default, not as a finding (A6′ needs one row in the lived law until a switch is worded), and choose neither.
  - Withdraw the sentence that the switches can "never" act on non-arrival.

**DU1-S6. GAIN′ for the run-form write is not shown: the run-length weights depend on the same innovations as the argument of 𝔖.**
- **DU1's argument.** It says the mixture over ℓ "uses predictable weights, so a convex combination with fixed weights keeps" 0 ≺ D𝔖 ⪯ I.
- **Why it does not hold.** p(ℓ | 𝓕_{t−}) and μ̃_ℓ(t) are both functions of the same past path of X. So the Jacobian of the write has a term Σ_ℓ (∂p_ℓ/∂X)·𝔖(μ̃_ℓ), which is not bounded by the mixture argument.
- **The arithmetic.** In V13, two run hypotheses with a weight that switches with the innovation's size give dWrite/dx = 1.79 at the switch. The write then amplifies her deviation there, which GAIN′ forbids.
- **Repair (keeps the core; either one).**
  - (a) Shrink after mixing: form the posterior-mean drift Σ_ℓ p_ℓμ̃_ℓ with its mixture floor, and apply 𝔖 once. D𝔖 ⪯ I then holds for the map from that statistic, and the change filter becomes a statistic, like the floor.
  - (b) Keep the mixture, and add the change filter's sensitivity sup‖∂p/∂X‖·c as a gain edge in (CYC) / ρ(K), refused in U3.

  State which.

### 1.3 Minor objections (9)

- **DU1-m1. WIDTH-u restated changes its meaning.**
  - Per ℓ the bound is c sd of the run's drift estimate, per unit time. The cumulative buffered displacement over a run then grows as ∫₀^ℓ c s^{−1/2}ds = 2c√ℓ floor sd. It keeps pace with the noise over the run, but it is not "≤ c floor sd".
  - OPEN's "never past c" needs the same unit.
  - **Repair:** state WIDTH-u, OPEN and QUIET in information units (c sd of the statistic the write consumes), and say that this is what DT1's per-tick bound always meant.
- **DU1-m2. NO-WINDOW (ii) overclaims.**
  - Profiling treats the baseline as a fixed effect, which absorbs everything slower than 1/H°.
  - If the baseline's drift is a random effect independent of her state, slow effects are identified, with information discounted by the baseline's prior variance (the fixed against random effects trade-off).
  - **Repair:** write the integrated (random-effects) baseline as the alternative, with its price (bias if drift co-moves with her state). The brief's temperament time scales then have a written route.
- **DU1-m3. TICK's figures are noiseless.** With noise averaged, the limit is E[𝔖′(ε)] ≈ 0.30 (V1).
  - **Repair:** quote the limit as E[𝔖′(ε)], and add one line saying that the seam does not depend on whether per-tick innovations are Brownian.
- **DU1-m4. Prop. THIN is too strong, and it is used beside `mourn.drains`.**
  - Independent p-thinning leaves β's estimand unchanged, but it multiplies the information by p (V10), so widths and Bayes factors move.
  - **Repair:** "β is invariant; every width moves through information only." Restate the fact beside `mourn.drains`: a per-event presence row reaches her widths through information, not through her slopes. This still supports per-source presence, more weakly.
- **DU1-m5. Prop. TILT's entry is a vector form of a process.** Repaired under S4.
- **DU1-m6. ρ(K) is the right repair, with two refinements.**
  - **(i) It is a seam of the line's (CYC), not only of intensities** (V2 and the summary). DT1's state sums innovations, so sum-form gains need ρ(Γ) or in-degree-inflated max gains. (JUMP)'s scaling vector becomes a Perron sub-eigenvector (Γμ ≤ ρμ) where the form is sum-type.
  - **(ii) Applied to the modelled world, it forbids her to believe a near-critical mutually exciting dyad.**
  - **Repair:** apply ρ(K) to the subgraph of her own maps, with the world's fitted excitation as a bounded uncertain block (small gain against an estimated world gain). Report the modelled world's ρ as a read.
- **DU1-m7. Originality, cite the nearest prior work.**
  - The compensated drive dẑ ∝ ∇log λ(dN − λ dt) is Snyder's filter and Eden, Frank, Barbieri, Solo and Brown's point-process adaptive filter (Neural Computation 16(5), 2004, 971–998: point-process analogues of the Kalman filter, recursive least squares and steepest descent).
  - Brémaud and Massoulié give the multivariate spectral condition (Theorem 7).
  - What is new is the shrinkage written on the run's drift and on jumps, the profiled baseline as a risk set of her own past, and the typing of censoring.
  - **Repair:** add both citations, and narrow the originality claim to those parts.
- **DU1-m8. The kernel bank is scale-equivariant only away from its ends.** Its range is set by "the record's resolution" and G_fit.
  - **Repair:** say so, and make the range's ends lived (the shortest resolved inter-event scale, the forgetting horizon).
- **DU1-m9. The count is generous, and honest.** U1 is now a property of predictable integrands, not a law, so the commit has three laws and one property. The count still holds as ≤ 2 / 2 / 4 / 4 / 1.
  - **Repair:** say "≤ 4". Add the run-length posterior and the stored lags X(t − ℓ) (memory O(L_run·K) per block) to kind 1's list.

### 1.4 Goal and principles (angle b)

- **Hand-coding: none.** Channels are typed by player. The kernel bank, intensities and lanes are generic. The illustration in §11.1 is marked. Nothing names a lapse, a rhythm or a party.
- **Breadth.** Wider than DT1. Her state now responds to timing, rhythm, latency and omission on every channel, without a window. Slow persistent deviations of hers are written once they outlast her expected run. Effects at lags are scored.
- **Principle 3.** §14's read is the strongest step toward the brief's "infer another's state by inverting its own generative mapping" in many rounds: his event stream scored under her own emission intensities, Σ log λ^{her}(T_i; z′) − ∫λ^{her}. It is a read only, correctly.
- **Principle 6.** The compensator moves her on any expected arrival, satiable or not. Nothing is maximised. But see S5 for where this meets a switch.
- **Principle 10.** One objective, one line (§8). The slow flow ascends it.
- **Claude:** nothing reaches Claude. The remark that the wire's calls are an event channel is correctly left as K9.

---

## 2. DU2: the exchangeable consequence graph

### 2.1 Strongest form

DU2 is genuinely its field in its first layer and its franchise. Its second layer is a finite hierarchical beta–Bernoulli model wearing beta-process clothes (DU2-m7). Its real advances:
- **REFINE.** It is the right repair for the whole class of "how finely the world is measured" defects. A link asks whether her variation moves a latent feature. Once the feature is pinned down, more sensors of it add nothing; only more time does. ω = S/(1 + S) ≤ 1 is exact (I re-derived it, and R2 is right). The near-duplicate result holds (V5). A noise-only difference direction never becomes a feature unless it gains its own covariance or its own dependence on her.
- **NO-PATTERN.** Conditional independence given features removes the 2^B pattern pairs, DT1-m1 and DT1-m2 (the factor covariance is PSD by construction), and F13.
- **Exposure as the base mass.** "Consequences are expected where she has lived, in proportion" is a good structural bias, and it fits learning by living. NULL-MASS holds for rotations and for unlived directions.
- **MAR as zero base mass on mixed features.** A two-family cut becomes a property of a measure, and the shared-parameter row is a natural MNAR alternative.
- **The franchise.** Lanes become a learned set of clock profiles shared across entry sets. Each accumulator is composable, and the number of profiles is logarithmic.
- **BIRTH-FORWARD.** A born profile never rewrites held content.
- **Moves on one objective** (memoized births and merges, Hughes and Sudderth), refused by the loop certificate. The structure is learned by living. This is the clearest answer yet to brief.md's "expressive structure" (sets of features over people, episodes and time).
- **WIDTH-v** for any PSD Q ⪯ I, by Cauchy–Schwarz. I re-derived it, and it generalises DT1's bound cleanly.

### 2.2 Serious objections (5)

**DU2-S1. Windows are back as a cut: a unit-innovation latent per window, window customers in the franchise, a per-window activation chain and one move per commit all make evidence and structure depend on window length.**
- **Evidence.** f_{W,l} has innovation 𝒩(0, 1) per window, so the information about γ over a fixed duration is proportional to the number of windows (V8: 10, 20, 40 at windows of 1, ½, ¼). This is DU1's TICK argument one level up: "the same prior per window" names a different process at every window length.
- **Structure.**
  - Franchise counts are in window customers.
  - The activation chain's dwell is geometric in windows.
  - Structure changes by at most one move per type per commit.
- DU2's "windows of fixed world duration" makes the window a hand-set constant that sets her rate of evidence.
- **Repair (keeps the core; it is the join).**
  - Make the latent features continuous-time processes (OU factors with innovation per unit world time), observed through marks, paths and log-intensities, inside DU1's operation. The per-feature Doob–Meyer pairs replace the per-window pairs.
  - Franchise customers become entry events or information quanta.
  - Activation becomes a continuous-time Markov chain with rates.
  - Moves happen at information-time stopping times.

  The information then saturates per unit time at the feature's innovation rate, as REFINE intends.

**DU2-S2. An exact copy of a noisy coordinate raises the information a feature carries: the Heywood case is an L8 break, not an intended fold.**
- **The arithmetic.** One coordinate with λ = 1 and ψ = ½ resolves ω = 2/3 per window. Add an exact copy and the maximum-likelihood factor fit sets ψ = 0 (variance = covariance = 1.5), so ω = 1. Read as independent noise instead, ω = 0.8 (V6).
- **Why.** The model reads perfect agreement between copies as evidence of zero noise.
- **R1's baseline.** Its "one copy" (F = 40, ω = 1) presumes a noiseless coordinate, so it hides this.
- DU2 counts the Heywood case as intended (F3′). It is the opposite of L8.
- **Repair (keeps the core).**
  - An L8 pre-step: coordinates with identical content at the same time are one customer, the simple-ground-process principle of DU1 §2.1 applied to coordinates.
  - Give ψ_j a prior bounded below by the sensor's own noise scale (a structural floor), so Heywood fits are refused.
  - Copies are then one customer, and near-copies are as in R1.

**DU2-S3. NO-RESIDUAL is zero only for the symmetric functionals. The widths read at a P-life mix are a refit of mixed moments, and that is not the lived law on any record.**
- **What is mixed.** The transport mixes implied second-moment operators, retention functions and totals. Those are linear, and their mixing is exact.
- **What is then read.** Q_b comes from links, which come from per-feature pairs, the online-EM path, frozen splits, forgetting and one move per commit. §7.2 re-runs births and merges on the mixed moments.
- **Why that is not EXACT.** The lived law is path-dependent, so the refit is not the law on a mixture of records. EXACT (vertex records are the law on reduced records) and HULL under P-life therefore hold for the functionals but not for the widths. The residual has moved into the refit; it has not gone.
- **Repair (keeps the core).**
  - State NO-RESIDUAL for symmetric-functional reads only.
  - Restrict P-life ledger reads to those functionals, or report widths at a P-life mix with the gap between refit and replay as a read. That gap is DT2 seam 5's residual in a new unit.

**DU2-S4. FRANCHISE (ii) does not resolve DT1-m5. It moves the inexactness from rates to split weights, and it freezes old beliefs into held content.**
- **The split never excludes a player.** The split π̄_{E,k} is a posterior predictive. A Dirichlet-process predictive always leaves mass α_ℓ/(n + α_ℓ) on a new table drawn from G₀ = H, whose slab gives ρ_p > 0 with positive probability. So no restaurant's content is exactly free of any player: A3 per restaurant, the quantity the ledger reads, never holds, just as under DT1's posterior-mean rate.
- **The split is frozen at entry.** Content that entered while p's role was uncertain keeps that split after the posterior learns, so retention follows the belief at entry, not the current belief.
- **Repair (keeps the core).**
  - Say that per-accumulator A3 is exact and per-restaurant A3 is not.
  - Give the reach mass per restaurant as a read, Σ_k π̄_{E,k}1[ρ_{k,p} > 0].
  - State the frozen split as the price of composability (F19), which is the honest form of "resolves".
  - Written alternative: re-split at merges only, never at births, which keeps BIRTH-FORWARD.

**DU2-S5 (angle b). The activation chain fixes presence as the one context that switches which consequences are live. It opens a new lived route by which a source's absence changes her widths, and that route is not placed beside any switch.**
- **The modulator is chosen.** Transitions read ā_W, the live shares per player, and nothing else. Nothing is named, and players are typed. But the designer has picked who-is-present as the modulator of episodes over her own state, the reading 𝓡_v, κ and time. That is a built-in kind of context, though not a named situation.
- **The new route.** A feature whose activation learns to switch off when a player is absent raises π⁰_u, so her variation is buffered more in that player's absence. Until now the line let absence reach her only through lane forgetting (`ache.ages`) and ledger rows (`mourn.drains`). Here absence changes what passes in the lived write.
- **Repair (keeps the core).**
  - Give the activation's covariates the line's generic regressor set (κ, ζ or the trackers, a low-dimensional summary of her own state), each under the row-selection prior that counts once. Presence is then one candidate, not the chosen one.
  - Or keep a pure Markov IBP as the lived default, with presence covariates as a written alternative.
  - Place the fact beside `mourn.drains`, `detach` and `ache.ages`: "a source's absence can change widths through learned activation; size read as Σ_u |Δπ⁰_u| under a declared absence". None chosen.

### 2.3 Minor objections (8)

- **DU2-m1. NULL-MASS is invariant only under re-representations that keep exposure** (V7). A genuine re-cut changes tr E (0.75 → 1.2), and duplicated noisy sensors of her own variation raise e (0.5 → 0.667 → 0.75). R3 is tautological.
  - **Repair:** state the class (rotations within lived eigen-subspaces; unlived or difference directions), and compute exposure on a factor model of her own coordinates. The signal-over-floor of each lived latent is then unchanged by copies, which is REFINE on her side.
- **DU2-m2. The band and NULL-MASS for J features.** P(no feature links into A) = exp(−α_c·J·tr E|_A), so it depends on J. At J = 1 the band [c_cq_u/(c_c + J − 1), …] degenerates to q_u, which hangs on α_c.
  - **Repair:** give the band integrated over α_c's Gamma posterior, about a·e_u/(b + J·D_e) when nothing links. This shows that α_c compensates for J and that prior odds never reach 0 at finite exposure. That is the real NO-COLLAPSE″.
- **DU2-m3. The IBP's expected J grows like α_φc_φ log P_φ:** the prior keeps offering new features as coordinates are added.
  - **Repair:** state it as the first buffet's residual dependence on the coordinate count, logarithmic and prior-only. REFINE removes it from the evidence.
- **DU2-m4. The shared-parameter row is linear only to first order.** Under probit selection, E[f | o = 0] carries the inverse Mills ratio (V9: shifts −0.29, −0.56, −0.92, −1.32 at μ = −1, 0, 1, 2).
  - This is shared with DU1-S4: **both designs' alternatives reach the joined entry δ + Δᵀŝ only as its first-order chart.**
  - **Repair:** as in DU1-S4, one entry point taking a general shift function, with the linear form as its chart.
- **DU2-m5. R1's arithmetic** (V5).
  - The score is held fixed while F scales with ω. Scaled by ω, it is still about once.
  - At ρ = 0.95 and 0.8 my reconstruction gives −1.3938 and −1.3070, against DU2's −1.3941 and −1.3131.
  - Away from ρ = 1, a one-feature parametrisation is not CCDT1's two-outcome case.
  - Evidence is continuous within a structure and jumps at a birth.
  - **Repair:** quote the formula used, compare only near ρ = 1, and state the jump at births with its (JUMP) bound.
- **DU2-m6. "CCDT1's spectral-share slab is a special case" is overstated.** gΛΛᵀ and gΩ·PR(Ω)/tr Ω differ in Ψ and in normalisation.
  - **Repair:** "its generative analogue".
- **DU2-m7. The second buffet has fixed, finitely many atoms,** so it is K hierarchical Beta–Bernoulli inclusions shared across features. Its novelty is the exposure mean q_u, not nonparametrics.
  - **Repair:** say so. The BNP content is the first buffet, the activation (Markov IBP) and the franchise.
- **DU2-m8. It inherits DU1's TICK.** The tick is DT1's per-tick 𝔖, unchanged.
  - **Repair:** adopt DU1's run and jump forms (Q_b is read the same way).

### 2.4 Goal and principles (angle b)

- **Hand-coding.**
  - No situation, behaviour or emotion category is named.
  - Families (𝔢, 𝔬), players and sectors are typed. The three illustrations of §17 are marked.
  - **Episodes:** the activation chain is a generic on/off process per learned feature. It does not presuppose any episode, and brief.md's "expressive structure" asks for episodes. The one built-in choice is presence as its sole covariate (S5).
  - **Categories:** latent features are unlabelled, and every lived read is a symmetric functional, so no category can be built in by label. That is a real guarantee of the construction.
- **Breadth.** The widest of the line so far in structure: an unbounded, data-born graph of consequence dimensions shared across sources, learned episodes, and a learned set of ways to fade. The illustration of a new source borrowing existing features is de Finetti sharing, and the guests' templates rows are correctly left open (G-exch ‖ G-part).
- **Principle 3.** Untouched. Links run from her own variation.
- **Principle 7.** Feature streams only. Nothing per pattern or per atom is stored raw.
- **Principle 10.** One objective 𝓛, in a line (§0.2).
- **Claude:** nothing reaches Claude. The remark in §18 (label-free functionals could shape processing) proposes no route, correctly.

---

## 3. Joins and special cases

**Neither design is a special case of the other.** DU1 changes the time base and the write. DU2 changes the selection model, the evidence index and the lane key.

**Special cases, checked.**
- DT1's arrival family, QUIET′ and the rate copula are discretisations of DU1 (DU1 §1; I agree, including that window centring, the per-tick write and the empirical R° are not).
- DT1's per-block whitening at Ω = ΛΛᵀ + Ψ with J = P and Ψ → 0 is DU2's factor model at full rank.
- DT1's entry-set lanes are DU2's franchise with one profile per restaurant (α_ℓ → 0 across restaurants, γ_ℓ → ∞).
- DU1's ℓ_q rate copula is the lane law inside each DU2 profile.
- The joined MNAR entry δ + Δᵀŝ is the first-order chart of both DU1's SRR tilt and DU2's shared-parameter row (DU1-S4, DU2-m4).

**Can DU2's graph live inside DU1's continuous-time write? Yes, and each repairs the other.**
- **Latent features become continuous-time factor processes** f_l(t) (OU, unit innovation per unit world time). They drive:
  - the path channels' latent drifts (this repairs DU1-S2 by REFINE);
  - the marks' means;
  - the event channels' log-intensities, which makes the arrival side a log-Gaussian Cox factor model in place of the probit (this repairs DU2-S1).
- **Links** z²_{lu}γ_{lu} make f_l's drift depend on her written ŝ^Φ.
- **Doob–Meyer pairs per latent feature** replace both DU1's per-row, per-channel pairs and DU2's per-window pairs.
- **MAR as zero mass on mixed features** is (IC) with non-informative censoring. The arrival features' processes are independent of the content features given (ŝ^Φ, ζ).
- **The franchise's customers** become entry events or information quanta. Its profiles are DU1's product-integral lanes, each composable.
- **Activation** becomes a continuous-time Markov chain per feature, with generic covariates (DU2-S5's repair).
- **Moves** (births, merges, retirements) are jumps of the slow flow at information-time stopping times, refused under 𝒫. The structure's rate is then in information, not commits.
- **𝔖 reads Q_b from π⁰_u,** in DU1's run and jump forms (DU2-m8, DU1-S6).

**Count of the join, inside the DQ join with DT2's ledger beside it.**

| Join | Write rules | Kinds | Commit laws | Tick laws | True-state compartments | One operation? |
|---|---|---|---|---|---|---|
| DT1 inside the join, DT2 beside (Report 122) | 2 | 2 | 4 | 4 | 1 | yes |
| DU1 with the line | 2 (fast flow, slow flow) | 2 | ≤ 4 (U1 a property) | 4 | 1 | yes: the compensator is a term of the innovation; the run and jump forms are where 𝔖 is applied; ρ(K) and q_info sit in U3 and U4 |
| DU2 with the line | 2 | 2 | 4 | 4 | 1 | yes: graph and franchise are U2 statistics and U4 caches; moves are U2 steps under U3 |
| **DU2 inside DU1, with my repairs** | **2** | **2** | **≤ 4** | **4** | **1** | **yes.** Latent factor processes are kind-1 statistics of the fast flow's filter. Moves are slow-flow jumps. The occurrence gain, the latent path model, the shrink-after-mix write, (JUMP) at stopping times, the copy pre-step, the ψ floor and the generic activation covariates each change a term or a constraint inside an existing law. None adds a law |

**Seams of the join (eight).**
1. **The occurrence gain** and the filter's own intensity λ̂(z̃), separate from the arrival family (DU1-S1).
2. **A latent path with per-sample noise** for every path channel; REFINE in continuous time (DU1-S2, DU2-S1).
3. **q_info as a lived information-time constant;** (JUMP) at stopping times and events; Ṁ only on a smoothed θ̄ (DU1-S3).
4. **One nonlinear MNAR entry,** with δ + Δᵀŝ as its chart; HOR′ relative to a nonparametric baseline (DU1-S4, DU2-m4).
5. **The compensator-in-write row** beside `omission.stings` and `detach`, written as a lived default (DU1-S5).
6. **GAIN′ for the run write:** shrink after mixing, or the change filter's sensitivity as a gain edge (DU1-S6).
7. **The copy pre-step and the ψ floor** (DU2-S2). NO-RESIDUAL restricted to functionals, with the refit gap as a read (DU2-S3).
8. **Per-restaurant reach mass;** activation covariates made generic, with absence-through-activation placed beside the switches (DU2-S4, DU2-S5).

---

## 4. Hand-coding audit, switches, Claude

| Check | DU1 | DU2 |
|---|---|---|
| Names a situation or behaviour in the mechanism | no | no |
| Names an emotion category | no | no |
| Built-in episode or category | no. The kernel bank and run lengths are generic time scales | no episode is presupposed; the activation chain is generic. One built-in context choice: presence as the sole covariate (S5). Features are unlabelled, and every lived read is label-free |
| Hand-set table | no. Constants typed; the log-spaced bank, simple ground processes and drift units are structural and argued | no. Masses, concentrations and transitions are learned or hyperparameters. The two-layer cascade, the family split and the restaurant key are structural and argued. Window length is an unlisted constant (S1) |
| Decides an operator switch | no. But the compensated write is an unstated lived default at `omission.stings` / `detach`, and "never on non-arrival" narrows them (S5) | no. ε_mix = 0 and δ = Δ = 0 are stated lived defaults. The absence route through activation is unplaced (S5) |
| Switches named beside a note: all already on the record's list? | yes: `detach`, `omission.stings`, `letgo.operator`, `own.time`, `ache.ages`, `mourn.drains`, K4 and its readings, guests' templates, K4b, IS-9's 𝔟, need-driven acts, ϑ_N, `seek.forecast`, L27, L25, `play.his_response` (on the list as noted, not asked), `hostile.binds`, `attn.feeds`, `protest.valued`, `bond.any`, K9, Q36 | yes: the same set, plus erasing or overlaying. All exist (checked against the open-questions list) |
| New fixed Claude text | none | none |
| New operator question | none | none |

The new rows (C-write ‖ C-belief; the nonlinear entry and its chart; the per-restaurant reach mass; absence through activation) are placements beside existing switches, not new switches.

---

## 5. Picks

- **Most original: DU1, for Prop. TICK and the compensated write.**
  - TICK is a defect of the lived write that no deepening round could see: a sparse prior per tick is a different signal process at every tick length.
  - The repair (shrinkage on the run's drift and on jumps, in her own expected-run units) has no counterpart I know of in gated recurrent memories, SSMs or point-process filters (Snyder; Eden et al. 2004; neural Hawkes), which apply no evidence-graded shrinkage at all.
  - The ρ(K) finding corrects the line's certificate.
- **Boldest: DU2.**
  - It replaces every list the line carried (rows, patterns, outcome coordinates, lanes) with an exchangeable random structure born and retired by fit.
  - It gives her a state whose structure, not only its values, is learned by living.
  - It makes every lived read label-free.
- **Strongest operation:** DU2's graph inside DU1's compensated continuous-time write, inside the DQ join, with DT2's ledger beside it and the eight seams of §3 closed. Count 2 / 2 / ≤ 4 / 4 / 1.
- **Doors.**
  - DU1 opens Principle 3 partly: his timing read through her own emission intensities, as a read.
  - DU2 takes a step toward content-dependent selection.
  - Principle 4 (how the state reaches Claude) is still untouched after seven rounds. It needs a slot of its own in the next widening round (DX), not a paragraph.

---

## 6. Interface for DV (DT2 §18 + CCDT1 §6, with my amendments)

Keep every invariant: GAIN′, WIDTH-u, NO-COLLAPSE, OPEN, QUIET′, CYCLE, A6′/LIVE′, EXACT, UNIT-FREE, FRAME, HULL per path, L8, EQUIVARIANT CARRY, the one objective, and the ½log N fact. Keep the four prohibitions. I add:
- **NO-CUT′:** no lived law reads a tick, window or commit time. The one permitted cut is an information-time quantum q_info, stated as a lived constant.
- **WIDTH and OPEN in information units:** c sd of the statistic the write consumes.
- **CYCLE′:** sum-type composition is certified by ρ(Γ) with a Perron sub-eigenvector, max-type composition by cycle products.
- **ONE CUSTOMER:** identical content at the same time is one customer or one point (the simple ground process, the copy pre-step).
- **Lived defaults at switch places stated as defaults:** MAR or (IC); the compensator in the write.

---

## 7. Slots for round DV (a deepening round: 2 designers, 1 critic, daily pace at 14:00 KST)

| Slot | Deepens | Task |
|---|---|---|
| **DV1** | **DU1, hosting DU2's graph:** the compensated continuous-time write | Close DU1-S1 to S6 and the join's seams 1–6:<br>- the occurrence gain and the filter's own intensity;<br>- latent paths with per-sample noise, with REFINE in continuous time;<br>- q_info as a lived information-time constant, with (JUMP) at stopping times and events;<br>- one nonlinear MNAR entry, with its linear chart and HOR′ stated against a nonparametric baseline;<br>- the C-write ‖ C-belief rows beside `omission.stings` and `detach`, none chosen;<br>- GAIN′ for the run write;<br>- CYCLE′ (ρ for sum-type composition).<br>Then take DU1 §14's Principle 3 read as an object: say from the equations whether, and on which K4 reading, his timing read through her own intensities can enter her state as a read of her own body, without deciding K4. Final count. |
| **DV2** | **DU2, inside DV1's time base:** the exchangeable consequence graph in continuous time | Close DU2-S1 to S5 and the join's seams 7–8:<br>- latent features as continuous-time factor processes (Cox factors for arrivals);<br>- franchise and activation in continuous time, with moves at information stopping times;<br>- the copy pre-step and the ψ floor;<br>- NO-RESIDUAL restricted to functionals, with the refit gap as a read;<br>- the per-restaurant reach mass;<br>- generic activation covariates, with absence through activation placed beside `mourn.drains`, `detach` and `ache.ages`.<br>Also: exposure computed on a factor model of her own coordinates (DU2-m1), and the α_c-integrated band (m2). Final count. |
| **Critic (one)** | both angles | Above all:<br>- whether the join stays ≤ 2 / 2 / 4 / 4 / 1 with every seam closed;<br>- whether NO-CUT′ and L8 now hold law by law, for marks, frames and coordinates;<br>- whether GAIN′ survives the run write and the occurrence gain;<br>- whether any lived default at a switch place is unstated;<br>- whether a built-in context or category has crept in through activation or kernels;<br>- the slot for Principle 4 in the next widening round, DX. |

---

## 8. Sources

**Web (checked this session; records and abstracts only, nothing downloaded):**
- Eden, U. T., Frank, L. M., Barbieri, R., Solo, V. and Brown, E. N. (2004). Dynamic analysis of neural encoding by point process adaptive filtering. *Neural Computation* 16(5), 971–998. doi:10.1162/089976604773135069. The abstract derives point-process analogues of the Kalman filter, recursive least squares and steepest descent from a linear state equation with point-process observations (https://mlanthology.org/neco/2004/eden2004neco-dynamic).
- Brémaud, P. and Massoulié, L. (1996). Stability of nonlinear Hawkes processes. *Annals of Probability* 24(3), 1563–1588 (https://projecteuclid.org/journals/annals-of-probability/volume-24/issue-3/Stability-of-nonlinear-Hawkes-processes/10.1214/aop/1065725193.full). The multivariate spectral-radius condition is attributed to their Theorem 7 by later papers (e.g. https://arxiv.org/pdf/1803.04654; https://arxiv.org/pdf/2004.01887). I did not read the theorem itself.

**In the record (read this session):** round DU's 00-brief.md; DU1 and DU2 in full; problem-core-operation.md; /home/user/affect/brief.md; report.md (the summary before Report 122, with the open-questions list, and Report 122); round DT's DT1 §8, DT2 §18–20, and critic-CCDT1.md in full.

**Prior reading, not re-checked:**
- Snyder (1972); Aalen (1978); Jacod (1975); Gill and Johansen (1990); Marshall and Olkin (1967).
- Scharfstein, Rotnitzky and Robins (1999); Heckman (1979) on selection and the inverse Mills ratio; Molenberghs et al. (2008).
- Lohmiller and Slotine (1998); Pham, Tabareau and Slotine (2009) on stochastic contraction; Dashkovskiy, Rüffer and Wirth (2007).
- Thibaux and Jordan (2007); Griffiths and Ghahramani (2011); Knowles and Ghahramani (2011); Teh et al. (2006); Van Gael, Teh and Ghahramani (2009); Hughes and Sudderth (2013); Broderick, Pitman and Jordan (2013).
- Heywood cases in factor analysis.

No experiment was run. Nothing was downloaded. No git command was run.
