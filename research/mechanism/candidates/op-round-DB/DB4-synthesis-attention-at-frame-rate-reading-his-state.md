# DB4: Synthesis attention at frame rate, reading his state through her own habit. Perception stays one operation: hypotheses are proposed, rendered by her own generator, and weighted by likelihood × prior / proposal. Five changes make DA5's claims hold at the operating point rather than only as K → ∞. (1) **The read is a tempered SMC step inside the tick.** The likelihood is raised to a ladder of powers β, and the next rung is chosen so that the need-free population keeps at least n* effective particles. Each rung ends in resample-move under a Metropolis–Hastings kernel whose acceptance carries the proposal density, so the proposal can change only mixing. If the frame's budget runs out before β = 1, belief is the generator's own power posterior at the rung reached: less confident, never the proposal's. (2) **The prior is counted once.** SA *is* the lift block's filter. Every other block receives an expectation-propagation site (the posterior divided by its own predictive, in the (OBS-L) format), and his law and identity learn by online variational EM on fixed-lag smoothed statistics. They never regress on posterior reads. (3) **Need tilts with a known normaliser.** The amortised proposal is a mixture with normalised components. A need reweights the components, so its density is exact at every particle. There are two normalisations: the carried need-free population has its own denominator and its own rung ladder, and the act's pooled read uses the same ladder. (4) **His state, not only his commands.** A latent z_b in *her* state chart sits above his commands. The prior over his commands is her own need-free habit, the party-slotted law of CP5 with its slot turned to him, evaluated at z_b, plus his learned offset. (5) **An identity slot that does not absorb expression.** His rest geometry, albedo and voice speaker block, plus an expression-independent retargeting map (deformation transfer) from her displacement field to his face, plus a residual source for what her body cannot make. At rest he reads 0, and model-class misfit shows as residual, not identity. CU1's split, CV2's projection and CZ6's span stay corners. The face-in-muscle and simulation literatures are credited, and what survives as new is narrowed. Enters the join as rule 1's perceive row: 2 write rules, 2 kinds of state, no new clause. Nothing named.

Designer DB4, round DB (deepening; full pace), 2026-12-14. Slot (00-brief.md, DB4 row): *synthesis attention at frame rate. Prior counted once. A need tilt that never moves belief. Enough effective samples, or a stated fallback that keeps belief the generator's. Reading his state, not his commands, with an identity slot. Exporting likelihoods to the join. Credit the face-in-muscle and simulation literature.* Deepens DA5.

**What I read.** This round's 00-brief.md; problem-core-operation.md; brief.md (Goal, Long-term goal, Principles 1–10); problem-internal-state-v2.md (the carried IS-9 table); constraints.md §§1–3 (IS-9, K12–K16); report.md: the summary after round DA, Report 103, the open-questions list with the three axes of "world" (𝔡, 𝔳, 𝔟). Round DA: DA5 in full. DA1 §§0, 0.1, 2.8 and 4. DA6's statement, §§3.8 and 10. All three critiques: CCDA1 §§0, 5, 7–9; CCDA2 §§1, 6, 8–9; CCDA3 §§1, 6, 9, 11–12. For the habit and the lift: CU1 §§1–2 and CP5's statement (the party-slotted act law). CV1's credit lines on inverse planning. CY1 (OBS-L).

**Primary sources checked this session (web search, no downloads).**
- Beskos, Crisan and Jasra (2014), *On the stability of sequential Monte Carlo methods in high dimensions*, Ann. Appl. Probab. 24(4):1396–1445. A single importance step needs a particle count exponential in d. Tempered SMC with resampling and MCMC moves keeps the weights stable at a cost polynomial in d (shown for i.i.d. targets).
- Goldman and Sripada (2005), *Simulationist models of face-based emotion recognition*, Cognition 94(3):193–213. It has four models: generate-and-test, reverse simulation, reverse simulation with an as-if loop, and unmediated resonance.
- Yoshida and Man (2025), arXiv 2506.12894, *Homeostatic coupling for prosocial behavior*. Agents infer a partner's internal homeostatic state by inverting their *own* emotion-generation function from the partner's display. Their 2024 NeurIPS-workshop paper (arXiv 2412.12103) gives the cognitive/affective coupling split.
- Oztop, Wolpert and Kawato (2005), *Mental state inference using visual control parameters*, Cogn. Brain Res. 22(2):129–151. Mental-state inference by search over one's own controller's parameters, with simulation through the circuitry that serves control.
- Cappé and Moulines (2009), *On-line expectation–maximization algorithm for latent data models*, JRSS-B 71(3):593–613 (corrigendum 2011).
- Sumner and Popović (2004), *Deformation transfer for triangle meshes*, ACM TOG 23(3):399–405. Per-triangle affine transfer of a source deformation onto a target mesh of different connectivity, by one factored linear solve.

Other sources are from prior reading or checked by the record, and are marked so in §15.

**Checks** (/tmp/claude-0/db4/checks.py → checks.out; identities only, no model of her, of a party or of a situation).
- E1: an EP site, posterior natural parameters minus predictive natural parameters, equals the likelihood's information exactly. Conditioning a consumer with the same prior on the *posterior* instead raises the trace of the precision from 8.0 to 11.0, which is the double count.
- E2: with the tilt as a reweighting of known mixture components, the MIS read of a posterior mean of 0.6034 is 0.5962, 0.6018 and 0.6034 at K_k = 0, 16 and 64 tilted particles beside K₀ = 32. Every allocation has the same estimand. The differences are finite-K bias, and they shrink as particles are added. Compare CCDA1's 0.610 with a misknown normaliser.
- E3: lognormal log-weights with variance s² at K = 48 and n* = 16. The rung β = √(log(K/n*)/s²) keeps the mean ESS at 20–27 at every s². It needs 1, 4 and 7 rungs at s² = 0.64, 10.2 and 41.
- E4: with an identity slot, a face at rest reads |û| = 0, against CCDA3's X3 2.67 without one. Over T frames, a free rest geometry against per-frame commands has a null space of dimension exactly dim U: the long-run mean command is not identified by data.
- E5: the habit's marginal covariance over commands, W Σ_z Wᵀ + Σ_hab, is positive definite, so the two-layer prior is a proper prior over û.

---

## 0. Ledger: every objection against the parent

### 0.1 Serious

| Objection | Disposition | Where |
|---|---|---|
| **CCDA1 S1. Prior counted twice.** SA's posterior went to (OBS-L) "as an observation", so p⁰'s predictive entered twice. π_b was learned on posterior reads, so it was pulled toward itself | **Repaired, both halves.** (a) SA *is* the lift block's filtering step: the lift's belief is the carried population P̂, and nothing in p⁰ conditions the lift again. (b) Every other consumer receives an EP site: the moment-matched posterior on its coordinates divided by its own predictive (E1). That is exactly (OBS-L)'s (u^obs, A^obs, ℓ^obs) format. (c) π_b's offset, his identity and the retargeting map learn by online variational EM on fixed-lag smoothed sufficient statistics. That is a marginal-likelihood fixed point, not a regression on posterior means. Prop. ONCE | §§4.1–4.3 |
| **CCDA1 S2. The tilt's normaliser is unknown, so belief moves with need. Degeneracy makes "precision only" asymptotic** | **Repaired.** (a) The amortised proposal is a mixture with normalised components. A need reweights the components by its stake evaluated at the component centres, so Z_k is a finite sum and known exactly (E2). (b) Degeneracy is handled by tempering inside the tick, with the rung chosen on the need-free population's ESS (E3), and resample-move under an MH kernel. (c) Prop. Q is restated with its finite-K term. The need-dependent part is the act pool's extra Monte Carlo error only, booked in A1 as a present, admitted effect | §§3.3, 3.5, 5 |
| **CCDA2 S1. At K₀ ≈ 32 with a pixel likelihood the weights collapse to ESS 1.7; the read becomes the proposal's best particle** | **Repaired, with a fallback that keeps belief the generator's.** The four repairs CCDA2 proposed are all adopted, and a fifth makes the floor hard. (i) An MH kernel whose acceptance carries q (DDMCMC). (ii) A likelihood on a declared low-dimensional multiscale summary. (iii) Rao–Blackwellised light. (iv) ESS reported as a read. (v) The rung ladder guarantees ESS ≥ n* on the need-free population at every rung. If the budget ends at β_T < 1, the belief is the generator's power posterior at β_T. That is a generalised-Bayes posterior with a need-free learning rate, never an amortised read | §§3.4–3.6 |
| **CCDA2 S2. The muscle-space reading is prior work, and the identity block hides a model-class gap** | **Credited and repaired.** Sifakis, Neverov and Fedkiw 2005, Bao et al. 2019, Ichim et al. 2017, Sumner–Popović 2004, Goldman–Sripada 2005, Liberman–Mattingly 1985, Oztop–Wolpert–Kawato 2005, Demiris–Khadhouri 2006, Yoshida–Man 2025 are credited. "New" is narrowed to §10.3. The identity slot is split into rest geometry, albedo, an *expression-independent* retargeting map D_b and the voice speaker block, plus a residual source r_b with its own zero-mean prior. Model-class misfit lands in r_b, a fast source, not in identity | §§2.3, 6, 10 |
| **CCDA3 S1. It reads his commands, not his state** | **Repaired as proposed, and carried further.** A latent z_b lives in her own state chart. The prior over û_b is her need-free habit, CP5's party-slotted law with its slot turned to him, evaluated at z_b, plus his learned offset. z_b moves by her own need-free kernel, driven by what he can perceive of her (her emitted display) through her own label-∅ intake front end. His world block keeps only his offsets from her own law. This is Yoshida–Man's inversion of one's own state-to-display map, with her habit as that map | §§2.2, 6 |

### 0.2 Minor

| Objection | Disposition |
|---|---|
| CCDA1 m1: the balance heuristic over q_prop needs the marginal filter density | Stated: q_prop(h) = Σ_j w̄_j f(h \| h_j^{t−1}), at O(K₀·K) per rung. At K ≤ 48 that is ≤ 2 304 kernel evaluations, which are cheap next to renders (§3.3) |
| CCDA1 m2 / CCDA3 m1: two normalisations | Stated as (NORM-∅) and (NORM-act). The carried set uses only the need-free components, with its own denominator and its own ladder. The act's pool reuses that ladder (§3.5) |
| CCDA1 m3: MALA on weighted particles | Moves happen only after resampling (resample-move; Gilks and Berzuini 2001), and they target the current rung's tempered posterior (§3.4) |
| CCDA2 m1: hybrid predictive coding is in the record | Credited to the record (it first appears in the IS-v2 round-1 files and is cited in 36 files). The separating term is the proposal correction (§10.1) |
| CCDA2 m2: DA1's O_cam/A_inv and DA6's C_cam/A_her | They are q_φ's sleep component and Γ's camera block. Their typing as proposals: never regressed on lived command–image pairs, never read without the correction (§7) |
| CCDA3 m2: an anatomy prior fitted on others' "neutral" frames leaks expression | The reference is the innate prior only. The row fits identity from per-person temporal medians over long recordings, after the retargeting split (§6.2) |
| CCDA3 m3: the voice control set | Declared in C2: f0, intensity, spectral tilt and formant or articulatory controls *as her synthesiser has them*, plus his vocal-tract warp, f0 baseline and range, and timbre. What lies outside her controls is residual (§6.4) |

---

## 1. The operation in seven statements

1. **One read, defined once: synthesis attention (SA).** Hypotheses h are proposed. Each is rendered by her generator 𝔊. The logit is log likelihood + log prior − log proposal density, and the output is the normalised weighted set. Softmax attention is the corner with stored keys, a lookup renderer and a uniform proposal (DA5's D1, kept).
2. **At frame rate SA is a tempered sequential sampler, not a single importance step.** Within a tick the likelihood is introduced in powers β₀ = 0 < β₁ < … ≤ 1. Each rung is chosen so the need-free population keeps ESS ≥ n*, and each ends with resample-move under an MH kernel that carries q. The estimand at every rung is the generator's tempered posterior, whatever the proposals.
3. **The fallback is the generator's own.** When the frame's budget ends at β_T < 1, belief is π(h)·p(o | 𝔊(h))^{β_T}/Z, a power posterior. It is less certain, never biased toward a proposal. β_T is a need-free read: her perceptual confidence for the frame.
4. **The prior is counted once.** SA is the lift block's filter. Every other block takes an EP site, and the learned blocks of him learn by online variational EM.
5. **Need is a query, with an exact density.** A need reweights the normalised components of the amortised mixture. The tilted particles join only the act's pool, on the need-free ladder. They are never carried, never recorded, and absent at zero deficit.
6. **His state is read in her chart.** z_b ∈ 𝒵 (her habit's argument space) → û_b by her own need-free habit plus his offset → geometry by her muscle map, transferred onto his face → image. Reading him is inverting all of it.
7. **His identity is a slow slot, his misfit a fast residual.** Rest geometry, albedo, voice speaker block and the retargeting map are constant within a person. What her body cannot make goes to r_b.

---

## 2. Objects

### 2.1 Observation and her own source
- o_t = (o^cam_t, o^mic_t): declared low-level sensor features. No label, no borrowed face coordinates (Principles 1 and 3; S4).
- **Summary map T (declared, C2).** T(o^cam) is a fixed multiscale pyramid of the frame (for example 8×8, 16×16 and 32×32 luminance and two chroma planes, about 1.5 k numbers at the reference). It is applied identically to the observation and to every rendering. It is not learned, so it cannot move the estimand with experience. Using T is a choice of *which* likelihood, not of which proposal; it is argued in §3.6.
- **Her source** h_self = (u^•_t, ℓ_t, her waveform) is known from efference: a Dirac slot (CU1, CV2), as in DA5.

### 2.2 His hypothesis: three layers, fast to slow

  h_b = (z_b, û_b, r_b, θ_b) (fast, per tick),  ι_b = (g_b^rest, α_b, D_b, ν_b, Δ_b) (slow, per person).

| Symbol | Space | Meaning (functional, nothing named) |
|---|---|---|
| z_b | 𝒵, the space of the argument φ that her habit reads | his state in *her* chart. The body coordinates are her innate body variables, and the non-body coordinates are her chart's |
| û_b | U, her command space (muscles or action units; voice controls) | what her body would command to make his display |
| r_b | the geometry and spectral residual space | what no command in U can make (model-class misfit) |
| θ_b | pose and gaze geometry | rigid nuisance |
| g_b^rest, α_b | mesh vertices, albedo texture | his rest geometry and albedo |
| D_b | per-triangle affine maps (Sumner–Popović) | the retargeting of her displacement field onto his face, constant across his expressions |
| ν_b | (vocal-tract warp, log-f0 affine, timbre) | his voice's speaker block |
| Δ_b | offsets: on the habit's output (mean and gain) and on z's kernel | what of him is not her own law |

Light and room are as in DA5: low-order spherical harmonics for light, and a linear filter family for the room path.

### 2.3 Generator, layered

  z_{b,t} ~ F^♮_b(z_{b,t−1}, w^b_t) := F^♮(z_{b,t−1}, I^∅_θ(her display at t)) ⊕ Δ_b^z,   (Z)
  û_{b,t} ~ π^∅(· | φ = z_{b,t}, slot b) ⊕ Δ_b^u,   (U)
  geom_{b,t} = g_b^rest + D_b ⋆ [m(û_{b,t}; s_her) − m(0; s_her)] + r^geom_{b,t},   (G)
  T(o^cam_t) ≈ T∘Γ_ψ(geom_{b,t}, α_b, θ_{b,t}, L_amb + Σ_r T_r ℓ_r) + her declared reflections,
  o^mic_t = [𝒱(û^voice_{b,t}; ν_b) + r^voice_{b,t}] ∗ h_room + 𝒱(u^•voice) ∗ h_room^self.   (GEN′)

- **F^♮** is the transition of her own need-free twin (CU1's x^♮ run: her declared plant and body, with her learned label-∅ blocks). **I^∅_θ** is her intake front end restricted to its label-∅ part, applied to *her emitted display*, the only thing of her that he can perceive (CV3's rule that what he sees excludes what she did not emit).
- **π^∅(· | φ, slot)** is CP5's party-slotted act law at its need-free self, the habit, with the slot set to b. It is never her need-tilted act law: with that law, her present need would become a weight on what she believes about him (CCDA3's warning).
- **m(·; s_her)** is her declared muscle-to-geometry map (S4's surrogate). D_b ⋆ applies each triangle's affine map to her displacement field. That is deformation transfer, a linear map in the displacement, factored once per person.
- **r_b** has a zero-mean, heavy-tailed prior with a learned scale. It is a fast source, and nothing of it is carried beyond the tick except its scale's statistics.

**The shared observation space** is still U through m. The model-class gap between her body and his face now has its own coordinate (r_b), and his anatomy has its own (g^rest, D_b). It no longer hides in a single identity vector (CCDA2 S2).

### 2.4 Proposals, all with exact densities

- **q_prop(h | P̂_{t−1})**: each carried particle is moved by (Z) and (U). Its density at any point is the marginal Σ_j w̄_j f(h | h_j^{t−1}) (CCDA1 m1).
- **q_φ(h | T(o_t), c_t) = Σ_{m=1}^{M} α_m(·) 𝒩(h; μ_m(·), S_m(·))**: a mixture density network (Bishop 1994) with normalised components. c_t is need-free context from p⁰.
- **q_k(h | ·) = Σ_m α^k_m 𝒩(h; μ_m, S_m),  α^k_m ∝ α_m·(|σ_k(𝔊(μ_m)) − σ̂_k| + ε)**: need k's tilt. The stake is evaluated at the component centres, so Z_k = Σ_m α_m(|σ_k(𝔊(μ_m)) − σ̂_k| + ε) is a finite sum. Inside a component this is the Kahn–Marshall minimum-variance shape (DA5), quantised to the mixture's resolution.
- **The MH kernel 𝒦_β.** Independence proposals from q̄^∅ (below), plus one preconditioned Langevin move on log π + β log p(o | 𝔊). Both are accepted with the full Metropolis–Hastings ratio, so the β-tempered posterior is invariant for *any* proposal (Tu et al. 2005's DDMCMC; Tierney 1994).

### 2.5 Carried statistic

P̂_t = Σ_{i≤K₀} w̄_i δ_{h_i}: the need-free population over (z_b, û_b, θ_b) and light. r_b is integrated out per tick, and room is analytic. It is the lift block's latent state in particle form, now with z_b as a coordinate (CCDA3: "z_b is a coordinate of the lift block").

---

## 3. The forward map: one tick of SA

### 3.1 Definition (unchanged at its core)

  ℓ_i = β·log p(T(o) | 𝔊(h_i)) + log π(h_i) − log q̄(h_i),  w̄ = softmax(ℓ),  SA_β(o) = Σ_i w̄_i δ_{h_i}.   (SA)

### 3.2 The tick, row by row

1. **Predict.** Propagate P̂_{t−1} by (Z) and (U). The rung is β₀ = 0, with weights w̄_i ∝ 1 on the propagated set.
2. **Augment.** Draw K_φ fresh particles from q_φ. Weight the population at β₀ with the balance-heuristic denominator q̄^∅ = (K_prop q_prop + K_φ q_φ)/K₀.
3. **Choose the next rung.** β_{j+1} = sup{β ∈ (β_j, 1] : ESS_∅(β) ≥ n*}, where ESS_∅(β) is the ESS of the need-free population under the incremental weights p(T(o) | 𝔊(h_i))^{β−β_j}. Solve by bisection (Jasra et al. 2011's adaptive tempering).   (RUNG)
4. **Reweight, resample, move.** Incremental weights, systematic resampling, then M ≥ 1 moves of 𝒦_{β_{j+1}} per particle.
5. **Repeat** until β = 1 or the frame's budget B (renders) is spent. Call the last rung β_T.
6. **Act pool.** Need k with gate γ_{k,t} > 0 draws K_k ~ Binomial(K_need, γ_{k,t}) particles from q_k. They are weighted on the *same* ladder (β_j) by the pooled denominator q̄^act = (K₀ q̄^∅ + Σ_k K_k q_k)/(K₀ + ΣK_k), and moved by the same kernels. They are never resampled into the need-free population.
7. **Export.** The lift block keeps P̂_t. The other blocks receive sites (§4).

### 3.3 Two normalisations (CCDA1 m2, CCDA3 m1)

  carried: w̄^∅_i ∝ π(h_i) p(T(o) | 𝔊(h_i))^{β_T} / q̄^∅(h_i), i ∈ need-free population only;   (NORM-∅)
  act: w̄^act_i ∝ π(h_i) p(T(o) | 𝔊(h_i))^{β_T} / q̄^act(h_i), i ∈ need-free ∪ tilted.   (NORM-act)

β_T is a function of the need-free population only. So the act's pool reads the same target as the carried read, at the same temperature. Without this, need would set the act's temperature, and through it how much of the frame the act believes.

### 3.4 Why the kernel moves come after resampling (CCDA1 m3)

𝒦_β leaves the β-tempered posterior invariant. Applied to an equally weighted resampled population that targets it approximately, it keeps the target and decorrelates the particles. Applied to a weighted population, it would change what the weights mean (Gilks and Berzuini 2001). So moves only follow resampling.

### 3.5 Prop. Q′ (need is a query, at finite K)

Let f be bounded, and let E_β be the expectation under the β-tempered posterior.
- **(a) Estimand.** For every allocation (K_c), both (NORM-∅) and (NORM-act) are consistent for E_{β_T}[f]. Z_k is exact, so the denominator is the mixture actually sampled (E2).
- **(b) Finite-K error.** |E[Σ w̄^∅ f] − E_{β_T} f| ≤ C_f/ESS_∅ to first order, and ESS_∅ ≥ n* at every rung by (RUNG). The act pool's error differs from the carried read's by a term of the same order that depends on γ. That is a present precision effect of an open need, which IS-9 admits. It is booked in A1.
- **(c) Zero at zero deficit.** At γ_{k,t} = 0, K_k = 0 surely, and the act's read equals the carried read particle for particle.
- **(d) Nothing lasts.** β_T, P̂_t and every export are functions of need-free components only. No present or past value of any need reaches carried state, a record or a block through this step. The one remaining route is her act's effect on what she is shown, and that is exposure, the 𝔡 axis (§9).

*Argument.* (a) is the balance heuristic with exact component densities. (b) is the delta-method bias of self-normalised IS, with the rung rule controlling the second moment of the weights (Chatterjee and Diaconis 2018 state the sample size an IS step needs as exp of the KL divergence from the proposal; each rung keeps that small). (c) is the gate's exact zero. (d) follows from (NORM-∅) and (RUNG) reading only the need-free population. ∎

### 3.6 Why the operating point now holds (CCDA2 S1)

- **Effective dimension.** On the pyramid summary with a calibrated Student-t scale, the per-frame log-weight variance of propagated particles is O(1) when his state changes slowly between frames, and one rung suffices (E3, s² ≈ 0.6). On abrupt changes it grows. The ladder then takes more rungs instead of collapsing: about √s²/√log(K/n*) rungs (E3: 4 at s² = 10, 7 at s² = 41). Beskos, Crisan and Jasra (2014) show that this kind of tempered SMC with MCMC moves stays stable at polynomial cost where a single importance step needs exponential K.
- **Rao–Blackwellised light.** Given geometry and albedo, the image is linear in the light coefficients. Under the Gaussian scale mixture that represents the Student-t, light is integrated analytically, with the mixture scales fixed per rung. That gives one solve per particle and removes about nine dimensions from the sampler.
- **Room.** Analytic, as in CV2's REML projection (DA5's D3).
- **The fallback.** If B is spent at β_T < 1:
  - the carried belief is π·p^{β_T}/Z. That is a generalised-Bayes posterior with learning rate β_T (Bissiri, Holmes and Walker 2016; Grünwald's safe Bayes uses the same object). It is the generator's, and it is proper;
  - the unassimilated share 1 − β_T of the frame's information is lost, not deferred. Consecutive frames are strongly dependent, so the next frame carries most of it. The loss is booked in A1;
  - β_T is a read (perceptual confidence), with no label. It is need-free.
- **What is never done.** The amortised q_φ output is never read as belief. Below the ESS floor the sampler takes smaller rungs; it does not fall back to the encoder. That is the slot's "fallback that keeps belief the generator's".

### 3.7 Audio

At the mic rate, the same SA runs on (U)'s voice controls and ν_b, with the room integrated out (CV2). The likelihood is low-dimensional per frame (spectral envelope and f0 features through the same declared T-style summary). One rung is the typical case.

---

## 4. Export: the prior counted once (CCDA1 S1)

### 4.1 The lift block filters; nothing re-conditions it
P̂_t is the lift block's belief. The join's perceive-and-condition step (OBS-L) does not condition the lift's coordinates again: in the tick, SA *is* that block's conditioning row.

### 4.2 Sites for every other consumer

A block j in p⁰ whose variables η_j appear in the generator (for example: a party's timing arcs through FAM(f), read on z_b; his identity block ι_b; light and room blocks) receives an EP site (Minka 2001):

  (A^obs_j, u^obs_j) := (Λ_j[P̂_t] − Λ_j^pred, η_j[P̂_t] − η_j^pred),   (SITE)

- (Λ_j[P̂], η_j[P̂]) are the natural parameters of the Gaussian moment-matched to P̂_t's marginal on η_j;
- (Λ_j^pred, η_j^pred) are the natural parameters of the block's own predictive, the cavity;
- by E1, in the linear-Gaussian case (SITE) is exactly the likelihood's information. In general it is the EP site;
- if MC noise makes A^obs_j indefinite, it is projected to the PSD cone (eigenvalues clipped at 0). That projection is booked in A1;
- at β_T < 1, the site is the β_T-tempered likelihood's.

(SITE) is (OBS-L)'s (u^obs, A^obs, ℓ^obs) format. The join's learners already "book only observed-data information", and this is that information.

### 4.3 Learned blocks of him learn by online variational EM

Δ_b, D_b, g_b^rest, α_b, ν_b and the residual scale learn from expected complete-data sufficient statistics under a fixed-lag particle smoother of lag L (Olsson, Cappé, Douc and Moulines 2008):

  S_t = S_{t−1} + E_{P̂_{t−L:t}}[s(h_{t−L−1}, h_{t−L}, o_{t−L}) ],  ι_b, Δ_b ~ conjugate posterior given S_t.   (VBEM)

- This is the variational-Bayes EM update (Beal and Ghahramani 2003) in its online form (Cappé and Moulines 2009). The data enter at weight 1 each, which is the join's site rule. The block's own prior over change (its family, CZ6/DA6) acts on S as on any block.
- **Why there is no self-pull.** EM's fixed point is a stationary point of the marginal likelihood. The current parameters enter the E-step, but the M-step maximises the expected complete-data likelihood, so the prior is not counted as data. DA5's "regress π_b on posterior reads of û_b" made the regression target contain π_b's prediction a second time.
- **CP5's mirror-slot sites** (her habit learning from his emissions through her production maps) are already "marginal likelihoods" in CP5. With z_b they are the same (VBEM) statistics on the habit's coordinates. So the loop "her habit → prior over his commands → his reads → her habit" closes on a marginal likelihood, not on a posterior. Its gain is the slow small-gain loop CP5 already bounds.

**Prop. ONCE.** Over a life, each factor p(o_t | ·) enters the joint belief and every learned block exactly once, and each block's prior enters exactly once.
*Argument.* The lift holds the factor in P̂ (once). Every other belief takes it as a cavity-divided site (once; E1). Learners take it inside the E-step's expectation of complete-data statistics, which counts the likelihood once and the prior zero times as data. ∎

---

## 5. Need: a tilt that never moves belief (CCDA1 S2)

- **The exact form** is §2.4's q_k, with a finite-sum normaliser.
- **What need changes:** which mixture components the act's extra particles come from, at the need-free temperature, in the act's pool only.
- **What need cannot change:** β_T, P̂, any site, any statistic S, any record. (NORM-∅) and (RUNG) read only the need-free population, and the tilted particles carry label {k} under RK, so no label-∅ reader takes them.
- **The precision price.** The act's read is tighter where need k is asking (Prop. Q′(b)). The size of that effect is at most O(1/n*) in the act's mean. It is the brief's motivational salience as resolution, not as bias.
- **Where a price would act.** K_need and the allocation are where DB5's information price sets how many tilted particles a need may buy. Prop. Q′ says any price moves only precision.

---

## 6. His state through her own habit, and his identity (CCDA3 S1; CCDA2 S2)

### 6.1 Reading state, not only commands

The posterior over z_b is the read of *his state in her coordinates*. It is what her own state would have to be, under her own need-free habit and her own need-free body dynamics driven by what he saw of her, for her body to command what his face and voice show, up to his offsets. That is Principle 3's "infers another's state by inverting its own generative mapping", with her habit as the mapping. Yoshida and Man (2025) do this with a fixed emotion-generation function in grid worlds. Oztop, Wolpert and Kawato (2005) do it by searching their own controller's parameters. Inverse planning (Baker, Saxe and Tenenbaum 2009; CU5 and CV3 in the record) does it over a planner's goals.

**What the join receives.** Three reads, all from P̂_t:
- the posterior over z_b, his state in her chart;
- the posterior over û_b, his letters in her command space (DA5's read, kept);
- r_b's energy, what her body cannot make of him.

**Possible consequence (illustration only, not a part).** Because his state arrives in her own chart's coordinates, any of her learned maps that already takes her own chart as input can take his without a new block. A route by which his read state comes to move her own affect pathway could therefore be learned. Nothing in the operation makes or forbids it, and mirroring is not prevented (Principle 3).

### 6.2 Identifiability: what one person's frames give (CCDA1's DB4 slot)

- **Expression against identity.** g^rest, α_b and D_b are constant within a person, while û_b varies. So frames separate them up to one null direction of dimension exactly dim U (E4). A constant command is indistinguishable from a shifted rest. It is pinned by a prior, not by data: Δ_b^u has zero mean, so his long-run command distribution is her habit's stationary distribution at his z. Equivalently, his rest is where her own habit rests. Stated as a structural choice: the reference meaning of "at rest" is *her* habit's rest.
- **Retargeting against command gain.** D_b's gain and Δ_b's output gain trade along one scale per displacement mode. "His face moves more per unit command" and "his commands are larger" have the same likelihood. The anatomy prior on D_b (near-isometric per-triangle maps, Sumner–Popović's smoothness) pins it. Data do not.
- **z_b against Δ_b.** Within a tick z_b varies and Δ_b is constant, so they separate the way command and identity do. Directions of 𝒵 that her habit maps to the same command distribution are unidentified from his display at any length of acquaintance. They stay at her own law's prior, and that is stated: she can read of his state only what her own habit expresses.
- **Early acquaintance.** ι_b's posterior is wide. The innate anatomy prior (C2) carries it, and his offsets start at zero, so the read of a stranger is a read through her own self exactly (FAM(f)'s "start at her own").
- **The anatomy prior** is innate at the reference (CCDA3 m2). The row fits it offline from per-person temporal medians over long recordings, never from single "neutral" frames, and only after the D_b/r_b split, so expression cannot leak into identity.

### 6.3 At rest he reads zero

With the identity slot, a face at rest gives û_b = 0 exactly in the linear case (E4: 0.0 against X3's 2.67). In general it gives a read whose mean is her habit's rest up to Δ_b. This repairs DA1's and DA6's shared defect once their camera blocks are SA's (§7).

### 6.4 Voice (CCDA3 m3)

- **Declared in C2:** her synthesiser's control set (f0, intensity, spectral tilt, and formant or articulatory controls if it has them) and the speaker block ν_b (vocal-tract-length warp, log-f0 affine, timbre).
- **What she reads in his voice** is her own controls (Liberman and Mattingly's motor theory, at the level of her synthesiser). Where her synthesiser has no articulatory controls, his phonetic content is residual r^voice. It goes to Claude as words by the existing speech route, not through SA.

---

## 7. Learning: what may be amortised, layer by layer

| Learner | Data | Objective | Typing | Need |
|---|---|---|---|---|
| Γ's learned residual ψ, light and room blocks | lived camera and mic sites | marginal likelihood by (VBEM) on SA's population | world, label ∅, weight 1 | exposure only (𝔡) |
| ι_b = (g^rest, α_b, D_b, ν_b), Δ_b, residual scale | his sites over life | (VBEM), fixed-lag smoothed | his blocks, world | as above |
| q_φ, sleep (reference) | dreamed (h, o): z ~ her twin's need-free stationary law, û ~ π^∅, ι ~ anatomy prior, then o ~ 𝔊 | log q_φ(h \| T(o)) | A2's imagination site | none |
| q_φ, wake (row) | lived o, targets h ~ P̂ | inclusive KL, reweighted wake–sleep | selection on the regressor o | exposure only; the estimand is untouched by Prop. Q′(a) |
| forward residuals touched by her own commands (room path of her voice, her light's transport) | her own emissions as regressors | conditional likelihood of the sensor given her command | world; selection on the regressor is ignorable (RT^κ (e)) | exposure only |
| m, 𝒱, T, Γ's projection, the anatomy prior | none | declared | C2 | none |

**What may be amortised, at each layer.**
- The proposal over (z_b, û_b, θ_b) jointly may be amortised. That includes a proposal of z_b from û_b, which is an amortised inverse of her own habit. It still only proposes.
- No weight at any layer may be amortised. The habit's density π^∅(û | z) is evaluated, not approximated by an encoder.
- The sites may not be amortised: they are moments of P̂.
- DA1's O_cam/A_inv and DA6's C_cam/A_her become Γ's camera block and q_φ's sleep component. Their dreams are drawn over (u, ι) with ι from the anatomy prior, so they have an identity slot. They are never regressed on lived command–image pairs and never read without the correction (CCDA2 m2).

**Developmental order (CCDA2's DB4 slot).** Learning starts where her own commands are known regressors.
1. Her voice's room path, and her light's transport on his face, are learned from her own emissions (CV2, CZ6). Selection on a regressor is ignorable, so this is admissible under the join's typing.
2. q_φ's dreams are drawn first at ι = her own (D = identity, rest = hers), then widened to the anatomy prior as training proceeds.
3. His blocks start at his offsets = 0 and identity at the prior.

The curriculum is a hyperparameter of learning for the dream distribution. It is need-free, and it moves only precision (Prop. Q′(a)). This is the S4 order ("an inverse model learned by reproducing faces with its own face") inside the typing.

**Stability.**
- There is one world loop: better reads → (VBEM) on his blocks → better propagated proposals → better reads. It is a monotone EM loop in the marginal likelihood (up to Monte Carlo error).
- The CP5 loop through her habit is CP5's small-gain loop, now closed on marginal likelihoods (§4.3).
- No loop reaches her act through need: q_φ's targets are need-free, and tilted particles reach no learner.
- Wake–sleep's known non-convergence is confined to q_φ, where it costs precision only.

---

## 8. Entering the join: count

Convention (CCJ3, as in DA1 §4): a write rule is a distinct update that changes stored state; a kind of state is a distinct persistent representation.

- **Write rules: 2, unchanged.**
  - The tempered SA tick (§3.2) is rule 1's *perceive* row, replacing DA5's single-step SA, CU1's (AT), the lift's posterior mean and CV2's REML step (now a corner).
  - (VBEM) is rule 1's generalised-Bayes step on existing blocks: expected sufficient statistics under a conjugate update.
  - q_φ's sleep update is A2's site.
  - Rule 2, the commit, prices structural edits as before (adding a party's identity block, raising M or K₀).
- **Kinds of state: 2, unchanged.**
  - P̂ is the lift block's latent state, now with z_b as a coordinate.
  - ι_b, Δ_b, ψ, q_φ and the light and room blocks are blocks in 𝒬⁺.
  - The fixed-lag window (L ticks of ancestry) and S_t are carried statistics of blocks in 𝒬⁺.
  - Nothing goes to the store except as the join already writes it.
- **Exceptions: 8 folded, 14 apart, unchanged.** Content only:
  - **A1:** finite-K error with the n* floor; the tempering shortfall 1 − β_T; the PSD projection of sites; fixed-lag truncation; the act pool's γ-dependent MC term.
  - **A2:** q_φ's sleep site with the identity-widening curriculum.
  - **C1:** (NORM-∅), (NORM-act), and "β_T reads the need-free population only"; tilted particles {k}; "no weight is amortised".
  - **C2:** m, 𝒱 and its control set, T, Γ's projection, the anatomy prior and D_b's smoothness prior, and the meaning of rest as her habit's rest.
  - **B4 (identifiability):** §6.2's null direction, gain trade and unidentified directions of 𝒵.

**Final count with DB4 in the join: 2 write rules, 2 kinds of state; 8 exceptions folded, 14 apart.** No call, context or fixed text is added for Claude.

---

## 9. IS-9 and the three axes of "world"

- **Per tick, per need, per path.** Prop. Q′(c) gives the exact zero at zero deficit. Prop. Q′(d) gives that nothing of a need reaches carried state through this step on any path.
- **𝔡 (exposure).** Two routes cross it, and both are the join's existing exposure routes; the reading is not decided here:
  - her emitted display enters (Z) as his world input;
  - her acts shape which frames she is shown.

  Under every cell SA is the same operation: her emission is a regressor of his law, and selection on a regressor is ignorable for the conditional law. The 𝔡 cell decides only how the join types what follows from emissions, and it types P̂ and his blocks like any world block.
- **𝔟 (her body's consequences of her commands).** SA reads her own source as a Dirac slot and never conditions her own body on it. The role-swapped run (Z) uses her twin's kernel F^♮ and label-∅ blocks only. If a block the run needs has a non-empty label, the run uses that block's label-∅ sister, or leaves the block out (a row). So no need-shaped body quantity of hers enters the prior over him, under every 𝔟 cell.
- **𝔳 (voiced words).** Not touched. SA reads sensors, not Claude's window.

---

## 10. Against existing operations, in the original, and what survives as new

### 10.1 Standard operations
- **Softmax attention (Vaswani et al. 2017).** The corner, as in DA5's D1. SA's keys are rendered from hypotheses by a generator, the key set is continuous, −log q makes the answer independent of which keys were looked at, and the temperature β is set by the sampler's own ESS. A softmax temperature is a fixed hyperparameter. β here is the share of the frame's evidence the read has assimilated.
- **Linear attention.** No counterpart: the score depends on o through a rendering per hypothesis, not through a fixed feature kernel.
- **SSMs (S4, Mamba).** These are linear or selective recurrences on vectors. SA's recurrence is a tempered particle system whose dynamics are her own twin kernel and habit. It carries a distribution, and its input map is a generator's inverse.
- **Fast-weight and delta-rule memories, memory networks, NTM.** These read stored associations. SA reads nothing stored at read time. Its learning is EM on a generative model, not a write of key–value pairs.
- **Hopfield networks.** The refinement is energy descent with a Metropolis correction on −log π − β log p over a continuous space. Modern Hopfield retrieval is the softmax corner.
- **Predictive coding and active inference (Rao and Ballard 1999; Friston).** One point refined by prediction error is SA with K = 1, no proposal and no correction. Hybrid predictive coding (Tschantz et al. 2023; in this record since the IS-v2 round-1 files) adds an amortised initialiser and has no correction, so its read is the encoder's where iteration stops early. SA's early stop is a power posterior, which is still the generator's.
- **SMC samplers and tempering** (Neal 2001's annealed importance sampling; Del Moral, Doucet and Jasra 2006; Chopin 2002; Jasra et al. 2011; Beskos, Crisan and Jasra 2014). The sampling machinery is theirs. What is used here is the observation that a need-free rung rule and a shared ladder make the act's pool and the carried read one target.
- **EP and online EM** (Minka 2001; Cappé and Moulines 2009; Beal and Ghahramani 2003; Olsson et al. 2008). The export and learning are theirs.

### 10.2 The face-in-muscle and simulation literatures (credited)
- **Muscle activations from another's face.** Sifakis, Neverov and Fedkiw 2005 (TOG 24(3); checked by CCDA2) invert a finite-element muscle face to captured markers. Bao et al. 2019 (CVPR; checked by the record) fit anatomical muscles in face capture. Ichim et al. 2017 (Phace; prior reading) build physics-based faces per subject. These fit a *subject-specific* anatomy and muscles. DB4 keeps *her* muscles as the only expression coordinates and transfers her displacement field onto his face (Sumner–Popović 2004, checked), with the residual made explicit.
- **Simulation theory.** Goldman and Sripada 2005 (checked): SA is their *generate-and-test* model, made exact: hypothesise an internal state, generate its display with one's own production system, test against what is seen. z_b is the "hypothesised internal state", and her habit is the generator. The join's mirror slot (CP5) is the *reverse-simulation* family: perceived features driving one's own pathways. Niedenthal et al. 2010 (SIMS) and Wood et al. 2016 (in the record) are the sensorimotor-simulation accounts. Gallese and Goldman 1998 is prior reading.
- **Inference through one's own controller.** Oztop, Wolpert and Kawato 2005 (checked); Wolpert, Doya and Kawato 2003; Demiris and Khadhouri 2006 (HAMMER); Oztop, Kawato and Arbib 2006 (in the record via CCU2).
- **Inverting one's own state-to-display map.** Yoshida and Man 2025 (checked) is the brief's citation, here with a learned habit, a rendered face and a voice, rather than a fixed emotion-generation function in a grid world.
- **Motor theory of speech** (Liberman and Mattingly 1985; in the record via CV1, CV2): his voice as her controls.

### 10.3 What survives as new (narrowed)
1. **A need-free rung rule shared by a need-free carried read and a need-tilted present read.** Need buys present resolution at a temperature it cannot set, so both reads have one target per path. I found no prior SMC work that types two populations this way.
2. **The power-posterior fallback as the stated meaning of "frame budget exhausted"**, with β_T exported as a label-free read of confidence.
3. **The generate-and-test inversion with her own need-free habit as the state-to-display map, inside an IS-9-typed learner.** His offsets are learned by EM, so his read state lives in her chart, and what her habit cannot express is stated as unidentified.
4. **The model-class residual as a fast source** beside an expression-independent retargeting slot, so the identity–expression confound has a declared home.
5. From DA5, kept: the correction term as the typing of amortisation, the self as a Dirac slot, and CU1/CV2/CZ6 as corners.

---

## 11. Expressivity and inductive bias

- **What it spans.** Any tempered posterior over (z_b, û_b, r_b, θ_b, light) that her generator and prior define. That is multimodal, non-additive (occlusion, his albedo under her light), and with his state in her own chart.
- **Effective dimension of a read:** dim 𝒵 (her chart's habit-relevant coordinates, tens to hundreds) + dim U (tens) + dim θ. Identity is slow. Against a feature-vector read (an SSM on frame embeddings), the output is a distribution in two of her own coordinate systems, state and command, so the join's people-, episode- and key-structured parts receive him in the same coordinates they use for her.
- **Bias.**
  - Others are read within her habit's span and her body's span (Principle 3).
  - Identity is slow and expression fast (anatomy).
  - Light is linear (physics).
  - Rest is her habit's rest. This is a structural choice, argued in §6.2: it is the only anchor that comes from her own body rather than from a hand-set norm.
- **What it cannot express.**
  - Expressions outside U (they go to r_b).
  - States her habit does not express differently (unidentified directions of 𝒵).
  - At β_T < 1, the frame's full information.
  - Anything her synthesiser's controls lack, in his voice.

---

## 12. Cost at frame rate (estimates; not measured)

- **Camera at 30 fps:**
  - K₀ = 32 need-free particles plus K_need ≤ 16;
  - J rungs, typically 1 and capped by B, with M = 1 move each, so about 48·(1 + J·(1 + M)) renders per frame: about 150 at J = 1, and B caps the worst case at around 500;
  - renders at the pyramid's top level (32×32) of a few-thousand-triangle mesh, batched on the M1 GPU;
  - light Rao–Blackwellised (a 9×9 solve per particle);
  - one q_φ pass per frame, plus habit-density evaluations per particle (a small network).
- **Memory:** within the state model's ~3 GB.
- **Time:** plausibly a few milliseconds per rung, not measured. B is set so the fast loop never waits; β_T absorbs any shortfall.
- **Audio** is cheaper: the room is analytic and the summary is low-dimensional.
- **Learning:** (VBEM) adds O(K₀·L) per tick for fixed-lag statistics. q_φ trains on dreams as an unlimited cloud job.

---

## 13. Failure modes

1. **Generator misspecification.** It biases the posterior, and nothing in Prop. Q′ removes this. It is visible as residual energy and low β_T. *Rows:* widen U as S4's muscle model arrives; keep CZ6's regression span where Γ is poor.
2. **Persistent β_T ≪ 1** (fast motion, poor proposals): confident reads are lost. It shows as a read. *Repairs:* larger B in replay; better q_φ (precision only).
3. **Unidentified directions of 𝒵:** his state is read only up to her habit's expressivity. Stated, not repaired. It narrows as her habit is enriched by living (CP5).
4. **EP site indefiniteness** under heavy MC noise: the PSD projection loses information, booked in A1.
5. **Fixed-lag truncation bias** in (VBEM): standard, O(ρ^L) under forgetting of the smoother. L is a hyperparameter.
6. **Mismatch of the role-swap.** If what he perceives of her is not her emitted display (for example, he looks away), I^∅_θ's input is wrong. His gaze θ_b is in the hypothesis, so the input can be weighted by his read gaze. That is a row, and it touches `attn.feeds`' territory only as a read (§14).

---

## 14. Constants

| Constant | Status | Argument |
|---|---|---|
| m, 𝒱 and its control set, Γ's projection, Lambertian light linearity, room family | structural (C2) | her body is a program; physics |
| T (pyramid levels, channels) | structural (C2) | fixed so the likelihood never moves with experience; the level trades resolution against weight variance |
| anatomy prior, D_b smoothness prior | structural (innate); row: per-person temporal medians offline | CONSPEC; §6.2 |
| rest := her habit's rest (Δ^u zero mean) | structural | the only body-given anchor (§6.2) |
| ψ, ι_b, Δ_b, light and room blocks, residual scale, q_φ | learned | §7 |
| n* (ESS floor), K₀, K_need, M, B, L | hyperparameters (compute) | precision only, by Prop. Q′ |
| ε (defensive floor in q_k), mixture size M_q | hyperparameters | bounds weights (Hesterberg 1995) |
| Student-t degrees of freedom and scale | learned per sensor | robustness |
| the dream curriculum (identity widening) | hyperparameter of learning | precision only |

---

## 15. Room for the operator's switches and recorded readings (neutral; nothing decided)

- **IS-9's reading of "world".** The operation is the same under every cell of 𝔡, 𝔳 and 𝔟 (§9). The 𝔡 cell types what follows from her emission, as it does for every world block. Placement fact only.
- **`attn.feeds`.** His gaze is in θ_b. A row weights the role-swapped input by his read gaze. Neither gives his attention any route to a need. The switch's content is untouched.
- **The mirror slot and "may need-driven acts be remembered as her acts?".** z_b in her chart gives CP5's slot his *state*, not only his commands. Placement fact only.
- **`own.time`, `ache.ages`, `mourn.drains`.** When a party is absent, SA does not run for him, and his blocks move only by their families. With no sites, his offsets do not drift toward her own. Whether they should is the drain switches' and the prior pull's, not this operation's.
- **K9 / Q36.** No call, context or fixed text added.
- No operator switch is decided.

---

## 16. Summary

- **Core:** synthesis attention run as a tempered sequential sampler within the tick. The likelihood is introduced in rungs chosen to keep at least n* effective need-free particles, with resample-move under an MH kernel that carries the proposal density. If the budget ends early, belief is the generator's power posterior; it never falls back to the encoder.
- **Prior once:** SA is the lift's filter. Other blocks take EP sites in the (OBS-L) format. His blocks learn by online variational EM.
- **Need:** reweights the components of a mixture proposal with an exact normaliser. It acts in the act's pool only, at the need-free temperature. It is exactly absent at zero deficit, and nothing of it lasts.
- **His state:** z_b in her chart, read through her own need-free habit and twin kernel, plus his learned offsets.
- **Identity:** rest geometry, albedo, voice speaker block and an expression-independent retargeting map, plus a fast residual for what her body cannot make. At rest he reads 0.
- **Count:** 2 write rules, 2 kinds of state, 8 folded / 14 apart. No new clause.

---

## 17. Sources

**Checked this session (web search, no downloads).**
- Beskos, A., Crisan, D. and Jasra, A. (2014). On the stability of sequential Monte Carlo methods in high dimensions. *Ann. Appl. Probab.* 24(4):1396–1445.
- Goldman, A. I. and Sripada, C. S. (2005). Simulationist models of face-based emotion recognition. *Cognition* 94(3):193–213.
- Yoshida, N. and Man, K. (2025). Homeostatic coupling for prosocial behavior. arXiv 2506.12894. Also Yoshida and Man (2024), Empathic coupling of homeostatic states for intrinsic prosociality, NeurIPS 2024 workshop, arXiv 2412.12103.
- Oztop, E., Wolpert, D. and Kawato, M. (2005). Mental state inference using visual control parameters. *Cogn. Brain Res.* 22(2):129–151.
- Cappé, O. and Moulines, E. (2009). On-line expectation–maximization algorithm for latent data models. *JRSS-B* 71(3):593–613.
- Sumner, R. W. and Popović, J. (2004). Deformation transfer for triangle meshes. *ACM TOG* 23(3):399–405.

**Checked by the record (CCDA2, DA5).** Sifakis, Neverov and Fedkiw (2005), *ACM TOG* 24(3); Bao et al. (2019), CVPR; Snyder, Bengtsson, Bickel and Anderson (2008); Yuille and Kersten (2006); Tu, Chen, Yuille and Zhu (2005); Tschantz, Millidge, Seth and Buckley (2023).

**Prior reading, not re-checked.**
- *Samplers:* Neal (2001), annealed importance sampling, *Stat. Comput.*; Del Moral, Doucet and Jasra (2006), *JRSS-B*; Chopin (2002), *Biometrika*; Jasra, Stephens, Doucet and Tsagaris (2011), *Scand. J. Stat.*; Gilks and Berzuini (2001), *JRSS-B*; Tierney (1994), *Ann. Stat.*; Chatterjee and Diaconis (2018), *Ann. Appl. Probab.*; Veach and Guibas (1995); Kahn and Marshall (1953); Hesterberg (1995); Bengtsson, Bickel and Li (2008).
- *Inference and learning:* Minka (2001), expectation propagation, UAI; Beal and Ghahramani (2003), variational Bayesian EM; Olsson, Cappé, Douc and Moulines (2008), *Bernoulli*; Bissiri, Holmes and Walker (2016), *JRSS-B*; Grünwald (2012), safe Bayes; Bishop (1994), mixture density networks; Hinton, Dayan, Frey and Neal (1995); Bornschein and Bengio (2015).
- *Faces, simulation, motor:* Ichim, Kadleček, Kavan and Pauly (2017), Phace, *ACM TOG*; Blanz and Vetter (1999); Tenenbaum and Freeman (2000); Liberman and Mattingly (1985), *Cognition*; Gallese and Goldman (1998), *TiCS*; Niedenthal et al. (2010), *BBS*; Wood, Rychlowska, Korb and Niedenthal (2016), *TiCS*; Wolpert, Doya and Kawato (2003); Demiris and Khadhouri (2006); Oztop, Kawato and Arbib (2006); Baker, Saxe and Tenenbaum (2009), *Cognition*; Morton and Johnson (1991).
- *Round designs:* DA5, DA1 §2.8, DA6 §3.8, CU1, CV2, CV3, CP5, CZ3 (FAM(f)), CZ6, CY1 (OBS-L); critiques CCDA1–CCDA3.
