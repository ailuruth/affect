# Critic CCDT1, round DT: both angles, reviewing DT1 and DT2

Critic CCDT1, round DT (a deepening round under the daily pace; the only critic), 2026-12-18. I cover both angles of 00-brief.md's Critique:
- **(a) Mathematics, internal consistency and originality.** Shapes, well-definedness, claimed derivations and special cases re-derived, stability, learned against set; prior work read in the original where I could reach it.
- **(b) The goal and the principles.** Hand-coding (anything that names a situation counts), breadth of what could emerge, fit to brief.md's Principles (emotion from a rich learned state, reading the other through her own body, learning by living), and seams.

**Read (binding).**
- Round DT's 00-brief.md, with its Critique section; problem-core-operation.md; /home/user/affect/brief.md (Goal, Principles 1–10).
- report.md: the summary before Report 121, with the open-questions list and its context notes; Report 121.
- Round DS: 00-brief.md, DS1 (§5.2–5.3, the forgetting and congruence laws, which both DT designs lean on), DS2 at the sections cited, critic-CCDS1.md in full.
- DT1 and DT2 in full.
- Round DR's 00-brief.md for the "Fields used so far" line.

**Independence and checks.** I re-derived the claimed identities by hand. Nine algebra checks are in /tmp/claude-0/CCDT1/c.py, with output in c.out. They are not evidence and are cited only as arithmetic (Q1–Q8). Each evaluates a closed form on fixed numbers, or a fixed matrix identity on random fixed matrices. None models her, another party or a situation. No git was run, nothing was downloaded, and no simulation was run.

---

## Summary table

| Design | Serious | Minor | Fatal | One operation with the DQ join? |
|---|---|---|---|---|
| **DT1** the lived law written once | 3 | 8 | no | yes: 2 write rules, 2 kinds, 4 commit laws, 4 tick laws, 1 true-state compartment |
| **DT2** the unit-free ledger, one cube, one frame | 2 | 7 | no | yes: 2 / 2 / 4 / 4 / 1 (keyed draws change how laws address randomness; the ledger is BAR in kind 2) |

- **Most original:** DT1 (Prop. CADENCE).
- **Boldest:** DT2 (presence redefined per source; a seam found in the lived law outside its own slot).
- **Join:** DT2 beside DT1 inside the DQ join stays one operation, 2 / 2 / 4 / 4 / 1, once six seams close (§3). None of my repairs adds a law.
- **Hand-coding:** neither design names a situation, a behaviour or an emotion category. Illustrations are marked.
- **Switches and Claude text:** neither decides a switch, and neither proposes fixed text for Claude. Every switch named beside a note is already on the record's list (§4).
- **The checks the brief asked for:**
  - **NO-COLLAPSE survives joint whitening, and the Beta step stays O(K²).** The Beta integration takes only the row factors BF_u as inputs, so the odds band [a/(b+K−1), (a+K−1)/b] is untouched. The cost of whitening sits in each BF_u: one P×P eigendecomposition per row, O(K·P³), plus the arrival pairs, O(B²K²) memory. DT1's §14 states this correctly.
  - **The learned clock family keeps the lived law free of every placement cell (DT1's rate copula).** Inside the horizon q_E is fitted, or sits at its prior where no coincident gaps occurred. That prior is a hyperparameter of learning, not a cell. One consequence is new: DS2's "minimum" joint-clock cell is no longer a member of the lived family (it is the elapsed minimum). DT1 writes this as a fact with its price. DT2 still calls q = ∞ "the minimum" (DT2-S1).
  - **The count holds:** 2 / 2 / 4 / 4 / 1 (§3).
- **The re-derivations the caller asked for:**
  - **The latent-scale factor in CCDS1 m2 was inverted. DT1 is right (Q1).** With β̄ = (√3/π)β the standardised latent slope, ∂ℓ/∂β̄ = (π/√3)∂ℓ/∂β, and the Fisher form is multiplied by π²/3. One fair coin then carries π²/12 = 0.822 units per window, against 1 for a Gaussian outcome and 2/π for a probit one. CCDS1's direction gives 0.076.
  - **The elapsed-clock ℓ_q in one accumulator depends on commit cadence. DT1 is right, and the repair is right; the characterisation is slightly too narrow (DT1-m4).** At two players with sequential gaps, one window gives 2^{1/4} = 1.189, and any finer cut gives 2. Cauchy's equation on R(τ,t) = R(τ,s)R(s,t) forces R(τ,t) = f(t)/f(τ). That is any hazard common to every cohort and adapted to the record (it may depend on current gap ages, Q5), not only "a function of the instantaneous clock rates".
  - **DT2's seam in DS1's directional forgetting is real, and it bites more often than DT2 says. DT1 inherits it (DT1-S3).** DS1 §5.2 forms Σ̄ = 𝒩^{−1/2}Σ𝒩^{−1/2} and carries 𝒩 by the same congruence T as Σ. Then Σ̄ is carried by a rotation O, not by T, and M is not equivariant. This happens already under a pure rescale T = I/s, which is every move of the floor level (Q2: error 0.019 at s = ½). DT2 only shows the general case. DT1 §6 keeps DS1's carry for every pattern pair and every arrival pair, so it inherits the seam and multiplies it. A count carried as an operator (by similarity) repairs it exactly (Q2, Q8).

**Arithmetic used below (Q-checks; not evidence).**

| Id | What | Result |
|---|---|---|
| Q1 | Fisher of a standardised latent-logistic slope at p = ½: DT1's factor against CCDS1's | 0.822 against 0.076 |
| Q2 | DS1's directional forgetting M under a floor-level rescale T = I/s, s = ½; under a general T; with the count carried by similarity and Σ̄ := sym(𝒩⁻¹Σ) | ‖M₁ − TM₀T⁻¹‖ = 0.019; general T 0.055; with the operator count 3·10⁻¹⁶ |
| Q3 | DT1 §3.2's per-pair Schur partials [Σ̃°_{kl,u}], B = 3, K = 3, weights a ∈ [10⁻⁴, ¼], 8 ticks | not PSD in 2500 of 5000 fixed draws (smallest relative eigenvalue −1.88). With 40 ticks and weights in [0.01, 0.25], 0 of 2000 |
| Q4 | Row log BF (g = 1, Σ̃ = 40, C = 6) for two equal-slope indicators at noise correlation ρ: DT1's slab once α → 1 against a spectral-share slab | ρ = 1: −1.418 both. ρ = 0.999: −3.274 against −1.428. ρ = 0.99: −3.272 against −1.510. ρ = 0.95: −3.263 against −1.778. ρ = 0.8: −3.226 against −2.299. ρ = 0: −2.836 both |
| Q5 | Composition of a cohort-common hazard that depends on current gap age | R(0,10) = R(0,4)R(4,10) exactly |
| Q6 | (JUMP) at equality over 10 versions | the Lyapunov ratio stays 1: no contraction |
| Q7 | Arrival score for a level shift in ŝ one window before an arrival change; window-centred against centring on an exponential mean with time constant 50 ticks | 0.000 against −21.9 |
| Q8 | One step of DS1's forgetting recursion with the count carried by similarity (𝒩 ← M𝒩M + n_W Ξ), under a general change of frame | Σ error 7·10⁻¹⁵, count error 2·10⁻¹⁵ |

---

## 1. DT1: the lived law written once

### 1.1 Strongest form

DT1 is the first design in this line that writes the whole lived law as one tick and one commit, every law in order (§0). In that form it is checkable end to end. Its real advances:
- **WIDTH-u′.** The rate is capped on [0, c] and q_u = √(e_uπ_u) ≤ 1, so widths are graded at every rate. The bound |uᵀ(x − 𝔖(x))| ≤ (1 − h̃)min(λ, c)√(eπ) is exact by Tweedie and the gradient bound; I re-derived it. It also makes `mourn.drains` rows act continuously (seam 5).
- **The MAR factorisation as the only cut kept.** Two families (consequence and arrival), each jointly whitened. Π_O = Ω^{1/2}E_OᵀΩ_OO⁻¹E_OΩ^{1/2} is an orthogonal projector (I re-derived Π² = Π from E_OΩE_Oᵀ = Ω_OO). SPLIT′ holds for every regrouping of coordinates.
- **DUPLICATE.** An exact duplicate counts once, through a zero eigenvalue of Ω and a distinguishability weight α_k.
- **QUIET′, a correct bound.** I re-derived it: the Occam change is ≥ −½tr(A_g⁻¹ΔF) ≥ −½tr(F⁻¹ΔF) because A_g ⪰ F. The fit change is ≥ −½‖ΔF‖‖A_g⁻¹s‖², with ‖A_g⁻¹s‖ ≤ ‖β̂‖ coordinatewise in F's eigenbasis. The mixture step is E_post[BF_end(g)/BF_on(g)] ≥ e^{−B}. It holds.
- **A correction of the previous critic, right on the arithmetic (Q1).**
- **Prop. CADENCE.** It identifies CCDS1's ℓ_q joint clock as the Gumbel–Hougaard copula of retentions (equivalently, a positive-stable frailty) and proves it cannot live in one accumulator. It replaces it with a rate copula h_E = ‖(ρ_{E,p}ḋ_p)‖_{q_E} that composes, spans product to max-rate, and is learned.
- **(CYC) with an exact O(n³) check, and (JUMP),** a dwell-time bound measured in her own lived metrics and enforced by projection in U3. Its one-sided λ_max form is sharper than CCDS1's condition number, and it is still sufficient.
- **(MAR-ŝκ) with its regressors and a testable read (F7′),** and a single-place MNAR entry.
- **LIVE′, law by law.**

### 1.2 Serious objections (3)

**DT1-S1. The slab counts a near-duplicate's difference direction as a full outcome dimension once life has estimated it. So CCDS1's co-missing case returns, and evidence for "inconsequential" grows with how finely the world is measured.**
- **The mechanism.** D weights whitened direction k by α_k = 2Φ(ω_k/se(ω_k)) − 1. se(ω_k) is an estimation error and shrinks with lived samples. For any fixed noise correlation ρ < 1, α_k → 1 on the difference direction as life goes on.
- **The arithmetic.** That direction then costs a full ½log(1 + gN) of Occam. In Q4 two indicators at ρ = 0.999 give −3.27, against −1.42 for one copy. That is K4's doubling, discontinuous at ρ = 1. DT1's own E7 (−2.41 at ε = 0.01, se = 0.05) already shows the slide at modest se.
- **Why it matters.** CCDS1-S3's motivating case was blocks of one sector that "typically go missing together". That is near-duplication, not exact duplication. DUPLICATE is continuous in estimation error, not in the correlation.
- **The general form.** SPLIT′ covers regrouping. It does not cover refinement: two sensors of one quantity, with independent noise, add a noise-only difference direction. Her buffering then rises with the sensor count, which is the "how the world is cut" dependence the slot was asked to remove.
- **A second unit leak.** se is computed from pairwise sample counts. If those are tick counts, it moves with the frame rate (see DT1-m6).
- **Repair (keeps the core).**
  - Weight the slab by **spectral share, normalised by effective dimension**: D := V diag(ω_k)Vᵀ·PR(Ω)/tr(Ω), with PR = (Σω)²/Σω² the participation ratio. This is structural and argued: effects are expected in proportion to how much an outcome direction varies, and the total slab mass is that of PR independent outcomes.
  - It is data-independent and continuous in ρ. It gives exactly one copy at ρ = 1 and exactly two independent outcomes at ρ = 0 (Q4: −1.43, −1.51 and −1.78 at ρ = 0.999, 0.99 and 0.95). It is E6's Ω-proportional slab with the double count of the shared direction removed by the normalisation.
  - Keep α_k only as a guard against estimation noise in Ω, as a factor on top.
  - **State the remainder as a structural fact,** of the same kind as DS1-m7's K-dependence: under any full-rank slab, every distinguishable outcome direction eventually costs ½log N. Add a read: the Occam share per whitened direction.
  - Compute se(ω_k) from effective sample counts (windows, or a HAC estimate), not ticks.

**DT1-S2. The arrival family is blind to every component of her variation slower than one commit window, and κ-partialling removes the same slow components from the consequence family.**
- **The centring.** ŝ^c := ŝ^κ − ŝ̄^κ_W profiles out a window intercept. Every effect whose lead from her state to an arrival change is a window or longer gives exactly zero score.
- **The arithmetic.** In Q7 a level shift in ŝ one window before an arrival change gives a centred score of 0.000. Centring on an exponential mean with the tracker's time constant gives −21.9.
- **κ-partialling.** κ includes the trackers' predictions logit p. Those are functions of past arrivals, and past arrivals may follow her past slow state. Partialling κ out of the consequence family (FWL) therefore removes the part of ŝ that co-moves with p, again the slow part.
- **What is lost.** Whether her slow states (the time scales of temperament and mood the brief asks for) precede what arrives is never evidence in either family. QUIET′ needed only a mean-zero score on constant stretches, not an exactly zero one.
- **This repair was CCDS1's own (S2: "centre ŝ in the score over the window").** DT1 implemented it faithfully. The defect is the critic's, carried forward.
- **Repair (keeps the core).**
  - **(i) Centre at the tracker's resolution.** ŝ^c_t := ŝ_t − ŝ̄^{EW}_t, an exponential mean with time constant 1/H°_k per indicator coordinate. The profiled intercept then moves no faster than the tracker that defines p. A constant-residual stretch gives a mean-zero score whose variance is bounded by the hazard.
  - Add a score-drift term to QUIET′: B_u gains ‖β̂_on‖·sup‖Δs‖. The bound and its saturation under forgetting survive.
  - **(ii) Use MAR's other standard device for the consequence family.** Weight complete cases by inverse arrival probability, 1/p_{t,k} (Robins, Rotnitzky and Zhao 1994), instead of partialling κ. This is unbiased under the same (MAR-ŝκ) and does not remove slow ŝ.
  - p floors near H°_k p̄_k, so the weights are bounded. State that bound as a read.
  - Keep κ-partialling as a written alternative, with its price (slow variation removed).

**DT1-S3. DT1 inherits DS1's frame-history seam (DT2 §6.3), it bites at every move of the floor level, and DT1 multiplies it over every pattern pair and every arrival pair.**
- **The law.** DS1 §5.2 forms Σ̄ = 𝒩^{−1/2}Σ𝒩^{−1/2}. §5.3 carries Σ, C and 𝒩 by T_b = S_new^{−1/2}S_old^{1/2}.
- **The general case.** For a general T, (T𝒩Tᵀ)^{−1/2} = O𝒩^{−1/2}T⁻¹ for an orthogonal O (polar decomposition). So Σ̄ ↦ OΣ̄Oᵀ while Φ ↦ TΦTᵀ, and M = I − (1 − √a)Φ(Φ + Σ̄)⁺ is not equivariant.
- **Even a pure rescale breaks it.** Take T = I/s, a fall of the floor level. Then Σ̄ is unchanged where it should scale by 1/s², so the next window's information looks larger against the past and M forgets more (Q2: 0.019 at s = ½). The grid filter moves σ_b² at almost every commit, so lived evidence depends on the history of her units. LIVE′ still holds, since frames are functions of the record.
- **DT1's spread of it.** DT1 §6 keeps "directional forgetting with matrix counts on every pattern pair and every arrival pair" and "congruences carry every pattern and arrival pair". (JUMP) limits how far frames move per commit, but not this dependence.
- **Repair (keeps the core; either one).**
  - **(a) An operator count.** A count is an operator, not a form. Carry it by similarity, 𝒩 ↦ T𝒩T⁻¹, update it as 𝒩 ← M𝒩M + n_WΞ, and set Σ̄ := ½(𝒩⁻¹Σ + Σ𝒩⁻ᵀ). Then Σ̄ is carried by T, and M and the whole recursion are equivariant under every change of frame (Q2, Q8: 10⁻¹⁵). In the commuting case it reduces to DS1's law exactly (M = mI gives 𝒩 ← m²𝒩 + n_WΞ).
  - **(b) DT2's base-frame storage.** Forget in the version-fixed base frame and whiten at read. This makes the forgetting's frame a stated structural choice.
  - Write (a) as adopted and (b) as the alternative, or the reverse, and say which.

### 1.3 Minor objections (8)

- **DT1-m1. The arrival quasi-score needs cross moments the commit does not store.**
  - Entry k of Σ_t ŝ_u A_t^{1/2}R°⁻¹r_t is Σ_l (R°⁻¹)_{kl} Σ_t ŝ_u √a_{t,k} r_{t,l}. §0.4(e) stores only ΔC°_k = Σ_t √a_{t,k} ŝ r_{t,k} (l = k), so s°_u cannot be formed unless R° is diagonal.
  - **Repair:** store C°_{kl} = Σ_t √a_{t,k} ŝ^c r_{t,l} per pair. That is O(B²K), inside the O(B²K²) already paid. R° can then change between commits without re-reading the store.
- **DT1-m2. "F°_u = R°⁻¹ ∘ Σ̃°_u is PSD by Schur" is false in general.**
  - Each Σ̃°_{kl,u} is partialled with its own pair weights √(a_k a_l). The matrix of these per-pair partials is not a Schur complement of one PSD matrix, and can be indefinite (Q3: 2500 of 5000 draws with few ticks and spread weights).
  - **Repair:** take the Schur complement of row u in the joint BK×BK design [(R°⁻¹)_{kl}Σ°_{kl}], which is the GEE information with nuisances, PSD by construction, O(B³K³) with B = 6. Or project to the PSD cone and add the projected mass as a read beside F11.
- **DT1-m3. (JUMP) gives non-expansion across commits, not contraction.**
  - At equality, 𝔍_v·ρ^{n_v/ℓ} = 1 for every version, so V never decays across versions (Q6). The switched loop is then bounded, not incrementally stable.
  - **Repair:** require 𝔍_v·ρ_⊕,v^{θn_v/ℓ} ≤ 1 with θ ∈ (0, 1), a hyperparameter of learning. Each version then keeps a share 1 − θ of the contraction it earned. Also state ρ^{n/ℓ} as conservative when edges have unit delay (per-tick contraction is then ρ^n).
- **DT1-m4. CADENCE's "iff a function of the instantaneous clock rates" is too narrow.**
  - Cauchy's equation forces only that the hazard be common to every cohort in the lane and adapted to the record. It may depend on current gap ages, as (CLOCK)'s ρ̂ / ρ_long switch already does (Q5).
  - **Repair:** restate the class. Note that duration-dependent rate copulas are inside the holdable family, which widens the lived family between q = 1 and q = ∞ without per-cohort storage. The elapsed minimum stays outside.
- **DT1-m5. Which retention a lane applies under the Beta-integrated spike is unstated, and the two natural choices pull against each other.**
  - At the posterior-mean rate, CADENCE holds, but ρ̄_{E,p} > 0 for every p (the spike's posterior mass is below 1), so no player is ever exactly dummy for any lane (DT2's A3 per lane never holds).
  - At the posterior-mean retention, P(γ=0) + P(γ=1)E[e^{−ρ̃Δ}], A3 holds on the spike branch, but a mixture of exponentials is not f(t)/f(τ), so CADENCE fails (one accumulator per inclusion pattern).
  - **Repair:** state the posterior-mean rate as the lived choice (composable). Add a read beside `mourn.drains`: the reach mass, Σ over lanes of ρ̄_{E,p}·|Q_E| for p ∉ E.
- **DT1-m6. The lived law is not audited for mark-splitting.** Three quantities can move with sampling rate even where content is unchanged:
  - α_k's se (from pairwise sample counts);
  - the admission se_i (per-frame sd, which is frame-rate specific by definition);
  - the tempered frame likelihood, which counts each copy of a mark.

  DT2's A8 then asks nothing of the ledger (DT2 F5).
  - **Repair:** a lived-law axiom L8 (written as DU interface, §6): every lived statistic is computed per tick or per window, with marks inside a tick pooled by a jointly whitened observation model (DUPLICATE's principle applied to marks), and every estimation error is computed from effective sample counts. Add a table, law by law: split-invariant, or split-dependent with its read.
- **DT1-m7. Two statements in QUIET′ are a little too strong.**
  - "If (o − p) is constant over a window the centred score is exactly zero" is right. But under a tracked p the Pearson residual is never constant over a stretch; DT1 says so one line later.
  - The π_u bound holds ω_u fixed, while ω_u moves inside its band as other rows change.
  - **Repair:** state the bound with ω_u at its band's lower end, and fold the drift into B_u (see S2's repair).
- **DT1-m8 (shared with DT2-m3). The MNAR entry points of the two designs disagree.**
  - DT1: a slope shift Δ_b′ (δΓ = (Σ^{all})⁻¹Σ^{mis}Δ).
  - DT2: a level offset δ_b′ entering C through centred ŝ on non-arrival ticks.
  - Each is a pattern-mixture family. Neither contains the other.
  - **Repair:** one entry point for the join: unobserved outcomes follow the observed regression shifted by δ_b′(κ) + Δ_b′ᵀŝ, with δ = Δ = 0 under MAR. Both designs' sufficient statistics (Σ^{mis} and Σ_{o=0}(ŝ − ŝ̄)) are already stored.

### 1.4 Is every CCDS1 objection on DS1 really closed?

| CCDS1 point | Closed? |
|---|---|
| S1, clip | **yes** (WIDTH-u′; E3 and K1 agree) |
| S2, QUIET | **in form yes** (QUIET′ re-derived and correct). The centring it carried in creates DT1-S2 |
| S3, split | **for regrouping yes** (SPLIT′). **For near duplicates and refinement no** (DT1-S1) |
| m1, dead zone | yes |
| m2, slab units | yes, with CCDS1's inverted factor corrected (Q1) |
| m3, MAR regressors | yes. The price of partialling is DT1-S2(ii) |
| m4, cycle products | yes |
| m5, metric jump | yes, as non-expansion (DT1-m3) |
| m6, se | yes |
| m7, K | yes, as a stated fact |
| m8, MNAR entry | yes. Seam with DT2 (m8) |
| DS2-S2 (lanes) | yes, by the rate copula, with CADENCE's class to widen (m4) and m5 |
| seams 1–5 | yes. Seam 4 is subject to S2's repair |

### 1.5 Goal and principles (angle b)

- **Hand-coding: none.** Indicator coordinates are per consequence block, generically. κ is built from lived trackers and the time link, never from a named event. Illustrations are marked.
- **Breadth.** Per tick nothing is added. Over a life, the width field and forgetting gain finer evidence. S2 shows one real narrowing: consequences of her slow states on arrival can never be learned. That cuts against the brief's demand for "time scales from reflex to temperament". The repair restores it.
- **Principle 3.** Untouched: consequences are read only through her own expressed variation.
- **Principle 10.** One core, no new law. The objective is the tempered posterior of U2. Neither DT design states it in one line; owed on DT2's one-page interface (DT2-m7).
- **Switches.** None decided. QUIET′'s number B_u(T; H°) sits beside `detach` and `omission.stings`. The joint-clock rows are within the lived family, plus the elapsed minimum written apart. MAR-ŝκ is a lived default.
- **Claude:** nothing reaches Claude.

---

## 2. DT2: the unit-free ledger

### 2.1 Strongest form

DT2 finds that on a stateful learner's ledger only one cell (O-deg) ever read the per-sample interior. It then redefines presence per source (PRES′), so every B-absent read is a fixed linear function of vertex records (UNIT-FREE). The ledger then adds no unit of its own. Beyond that:
- **O-deg is withdrawn on the cube** (Owen: it equals O-eq there) and kept with a stated unit under reference baselines, as Aumann–Shapley on input interpolation. Its affine invariance is re-derived: interpolation toward r_p commutes with x ↦ Ax + b.
- **HOLD** makes the paths nested (P-direct ⊂ P-state ⊂ P-life in what they re-run), and puts P-direct and P-state vertex records in the lived frame by construction. This settles CCDS1's §6.1 against §2.2.
- **COORD with Prop. FRAME.** I re-derived it: (G_cF̄G_cᵀ)^{−1/2}G_c = O·F̄^{−1/2} by polar decomposition, so whitened spectra are frame-free.
- **Counter-keyed randomness** (Salmon et al.) makes X(1_T) well defined and gives common random numbers at no cost.
- **The quotient for every non-but-for cell (A5′).** Banzhaf is correctly a difference of two rows.
- **Two new facts beside the switches:**
  - with rates on every clock, removal reaches content the source never entered;
  - every B-absent vertex record is indexed by the continuation rows of removed clocks, so `mourn.drains` meets `ache.ages` and `own.time` in the store, and the ownership cell decides whether `own.time` enters.
- **A real seam in the lived law, found outside its slot (§6.3).**
- **A one-page interface for DU.**
- **Re-derived:** A's 1/(n+1) → 1/(2n+1); the per-source share ½ for every n; the table's 1680 tuples and 1121 distinct reads; A1's 1.29375.

### 2.2 Serious objections (2)

**DT2-S1. DT2's lanes and joint-clock cells are written in the elapsed-clock ℓ_q form, which DT1's CADENCE shows cannot be held in one accumulator. "q = ∞ (minimum)" is not in the holdable family.**
- **Where.** §7.2 writes retention as exp(−r^Bn_W − ‖(ρ_{E,p}Δ_eff,p)_p‖_{q_E}). §11 and §12 issue the joint-clock rows as "q continued ‖ q = 1 ‖ q = ∞ (minimum)", "all members of the fitted family".
- **Why it fails.**
  - Under one accumulator per lane, this form depends on how time is cut into commits (DT1 E4: 1.189 against 2.000).
  - The vertex records of EXACT would then depend on fold cadence. Tier 1 folds per window; tier 2 replays from checkpoints at their own spacing.
  - Under DT1's composable rate copula, q = ∞ is the max-rate clock, which equals the minimum of retentions only when gaps coincide. So the third row is mislabelled, and the claim "none breaks continuity" holds only after relabelling.
- **Repair (keeps the core).**
  - Adopt DT1's rate copula in §7.2 (retention exp(−∫h_E), h_E = ‖(ρ_{E,p}ḋ_p)‖_{q_E}).
  - Re-issue the joint clock as q̂ continued ‖ q = 1 ‖ q = ∞ (max-rate), plus the elapsed minimum as a written alternative with its price (per-cohort storage of entry clock vectors).
  - State that the continuation index ranges over these rows.
  - Then EXACT holds for any fold cadence, because the lane law is an integral of a rate.

**DT2-S2. UNIT-FREE moves every unit dependence into the lived law, but the lived law is not audited for it. So A8 is satisfied vacuously exactly where it matters.**
- **What A8 says.** It conditions on unchanged vertex records (§2.1). If a lived law counts copies, A8 "asks nothing of the ledger" (F5).
- **Which lived laws count copies, on DT2's own interface:**
  - the tempered frame likelihood (two copies of a mark double it);
  - the admission scale se_i (per-frame sd);
  - α_k's estimation error (sample counts; DT1-S1, DT1-m6).
- **Consequence.** A sensor's frame rate still moves vertex records, and so every `mourn.drains` read. That is the species of defect DS2-S1 named, one level down. The slot's "ledger free of units" is met in letter. The joined operation is not free of units, and the one-page interface records no invariant that would make it so.
- **Repair (keeps the core).**
  - Add **L8, lived split-invariance**, to the interface's invariants: marks within a tick enter through one jointly whitened observation model, so exact copies count once and near copies by spectral share (DT1-S1's repair applied to marks); every estimation error uses effective counts.
  - Add a law-by-law table: invariant, or dependent with its read (the vertex record under a declared re-cut, replayed, which is DT2's own F5 read).
  - Then UNIT-FREE plus L8 gives the property the slot meant.

### 2.3 Minor objections (7)

- **DT2-m1. HOLD's P-direct is ambiguous about the regressor.**
  - The table re-runs "tick reads of removed marks" (likelihood, reading, a_t, (STEP)) but not the proposal and 𝔖, which belong to the fast flow. Yet §6.1 re-runs the floor statistics "on the deviation re-evaluated without the removed driver marks".
  - So it is unclear whether the evidence pairs at a P-direct vertex see the lived ŝ or a re-evaluated one.
  - **Repair:** say that P-direct re-evaluates T1.1–T1.3 once per tick from the held state z° and parameters (a one-step partial evaluation, cost c₁ as in §9.2's table), feeds ŝ^{(T)} to every row-reachable statistic, and never carries z°^{(T)} forward.
- **DT2-m2. "The centred score is exactly zero" at the vertex without F-c's arrivals (§8.2)** inherits DT1-m7: under a tracked p the residual is not constant. Under DT1-S2's repair, the vertex score is mean-zero with bounded drift.
  - **Repair:** cite QUIET′ with the drift term.
- **DT2-m3 (shared with DT1-m8).** The level-offset MNAR entry and DT1's slope-shift entry differ.
  - **Repair:** the joined δ(κ) + Δᵀŝ form. Both statistics are already stored.
- **DT2-m4. A3 per lane is "learned", but under a posterior-mean rate it never holds exactly** (DT1-m5). The reach of every row is then every lane, by a little.
  - **Repair:** write the reach mass as a read beside `mourn.drains`, and say that "dummy" is a posterior statement, not an exact one.
- **DT2-m5. Sun and Sundararajan (2011) is cited a little loosely.**
  - Their abstract (checked this session) states uniqueness under Dummy, Additivity, Conditional Nonnegativity, Affine Scale Invariance and Anonymity, for characteristic functions that are **the sum of a multilinear and an additive function**, with the converse failing outside that class. DT2 §0 and §4.2(c) state it as "if and only if multilinear" with two axioms.
  - The use is correct, since X under PRES′ is multilinear.
  - **Repair:** quote the class and the axiom set.
- **DT2-m6. §6.3 understates its own finding.**
  - The seam bites under a scalar rescale (every floor-level move, Q2), not only under a general congruence.
  - Repair (b), a scalar trace-normalised count, gives back DR2's known defect.
  - **Repair:** add the scalar case, and add the operator count (DT1-S3(a)) as the equivariant repair that keeps matrix counts.
- **DT2-m7. The one-page interface omits three things a widening field most needs:**
  - the single objective the commit maximises (Principle 10);
  - L8 (S2);
  - the structural fact that evidence costs ½log N per distinguishable outcome direction (DT1-S1).
  - **Repair:** three lines on the page (adopted in §6 below).

### 2.4 Is every CCDS1 objection on DS2 really closed?

| CCDS1 point | Closed? |
|---|---|
| S1, mark cut | **yes for the ledger** (PRES′, A8, O-deg withdrawn on the cube, kept with a unit under reference baselines). **Not for the join** (DT2-S2) |
| S2, lanes | **deferred to DT1, whose repair holds.** DT2's own text uses the cadence-dependent form (DT2-S1) |
| S3, frames | yes (HOLD, COORD, FRAME, HULL per path). HOLD's regressor needs one sentence (m1) |
| m1, A1 | yes |
| m2, FAMILY | yes |
| m3, seeds | yes |
| m4, quotient | yes |
| m5, Banzhaf | yes |
| m6, MNAR | yes, with a seam (m3) |
| m7, costs | yes |
| m8, stale interface facts | yes |

### 2.5 Goal and principles (angle b)

- **Hand-coding: none.** Players are (sector, role) uniformly. The continuation index is computed from the record's switch list, not the mechanism.
- **Breadth.** The ledger adds no behaviour, by design. Per-source presence matches how the switches are worded ("from a source"). The withdrawn "how much of its record" reading is correctly handed to the operator's wording as a unit, not chosen.
- **Principle 7.** Replay still needs feature streams only. The continuation index multiplies derived storage, not raw data.
- **Principle 10.** Nothing new runs in the tick except keyed draws, whose joint law is unchanged.
- **Switches.** None decided. The table is re-issued with six coordinates, none called the reference. The facts beside `mourn.drains`, `ache.ages`, `own.time`, `detach` and `omission.stings` are placements. The finding that the ownership cell decides whether `own.time`'s index enters a read is a fact, not a choice, and it should go beside both switches.
- **Claude:** nothing reaches Claude.

---

## 3. Joins and special cases

**Neither design is a special case of the other.** DT1 is the lived law. DT2 is presence, the frames, randomness and the ledger over DT1's statistics.

**Special cases, checked.**
- DS2's lane law is DT1's rate copula at q_E = 1 with rates only on entry players.
- DS1's per-block whitening is DT1's at Ω block-diagonal and R° = I.
- DS2's per-sample cube restricted to whole-source thinning is DT2's PRES′.
- DQ2's FROM-F is (O-F, B-cond, P-direct) in DT2's table.
- Under my S1 repair, DT1's slab at Ω = I is DS1's ridge slab.

**Seams for DT2 beside DT1 inside the DQ join (six).**
1. **Lane law:** the rate copula, not elapsed ℓ_q (DT2-S1).
2. **The frame-history seam:** the operator count (DT1-S3), which makes DT2's COORD trivially consistent with the lived carry.
3. **MNAR entry:** one δ(κ) + Δᵀŝ form (DT1-m8, DT2-m3).
4. **Split-invariance:** L8 in the lived law (DT1-m6, DT2-S2).
5. **P-direct's regressor:** a one-step partial evaluation (DT2-m1).
6. **Spike-integrated lane rates:** the posterior-mean rate is lived; the reach mass is a read (DT1-m5, DT2-m4).

**Count.**

| Join | Write rules | Kinds | Commit laws | Tick laws | True-state compartments | One operation? |
|---|---|---|---|---|---|---|
| DS2 on DS1 inside the DQ join (Report 121) | 2 | 2 | 4 | 4 | 1 | yes |
| DT1 inside the DQ join | 2 | 2 | 4 | 4 | 1 | yes: joint whitening, the arrival vector, κ, the MNAR entry, the rate copula and (JUMP) are statistics or refusals inside U2–U4 |
| DT2 beside DT1 | 2 | 2 | 4 | 4 | 1 | yes: PRES′ is a definition, HOLD and COORD are rules of reads, keyed draws change addressing only, the continuation index indexes derived records |
| **with my repairs** | **2** | **2** | **4** | **4** | **1** | **yes:** the spectral-share slab changes D; EW centring and IPW change one statistic's weights; the operator count changes how an existing statistic is carried; L8 is a constraint on existing likelihoods; θ in (JUMP) is a hyperparameter |

---

## 4. Hand-coding audit, switches, Claude

| Check | DT1 | DT2 |
|---|---|---|
| Names a situation or behaviour in the mechanism | no | no |
| Names an emotion category | no | no |
| Hand-set table | no. Constants are typed. c and π²/3 are derived. α = 3, Beta(1,1) and the 1/q prior are hyperparameters with bounded or stated effect | no. Axioms, HOLD, COORD and the generator are structural and argued |
| Decides an operator switch | no. MAR-ŝκ is a lived default at the place of `detach` and `omission.stings`, written as such. The joint-clock rows are none chosen | no. The table has none chosen and no reference cell. δ = 0 is a lived default |
| Switches named beside a note: all already on the record's list? | yes: `detach`, `omission.stings`, `letgo.operator`, `ache.ages`, `own.time`, `mourn.drains`, guests' templates, K4 and its readings, K4b, IS-9's 𝔟, need-driven acts, ϑ_N, `seek.forecast`, L27, L25, `play.his_response` (on the list as noted, not asked), `hostile.binds`, `attn.feeds`, `protest.valued`, `bond.any`, K9, Q36. W-keep ‖ W-fall ‖ W-reset are rows carried from rounds DL–DO, not switches | yes: the same set, plus erasing or overlaying. All exist |
| New fixed Claude text | none | none |
| New operator question | none | none |

The new rows (QUIET′'s B_u, the rate-copula joint-clock rows, the elapsed minimum as an alternative, the continuation index, the reach mass) are placements beside existing switches, not new switches.

---

## 5. Picks

- **Most original: DT1, for Prop. CADENCE.**
  - It shows that a joint forgetting clock held in one accumulator must be an integral of a hazard common to every cohort.
  - It identifies the obvious alternative (ℓ_q on elapsed clocks) as the Gumbel–Hougaard copula, a frailty law that composes only with per-cohort storage.
  - It builds the composable analogue on instantaneous rates.

  I know of no gated-decay memory (gated linear attention, Mamba) or frailty model that states this constraint for an online accumulator. DUPLICATE's distinguishability device and the one-sided (JUMP) are smaller original pieces.
- **Boldest: DT2.**
  - It withdraws a whole interior and a cell rather than patching them, and redefines presence.
  - It makes the paths nested by one rule.
  - It goes outside its slot to find a defect in the lived law that its own repair (COORD) does not need fixed.
  - It writes the interface for the widening round.
- **Strongest operation:** DT1's lived law inside the DQ join, with S1–S3 repaired (spectral-share slab; centring at the tracker's resolution with IPW; operator count), and DT2's ledger beside it with S1–S2 repaired (the rate copula in the ledger; L8). Count 2 / 2 / 4 / 4 / 1.
- **On the principles, for the record.** Six rounds have now deepened one buffering law and its bookkeeping. DT2's open seam 8 is right that the widest doors are elsewhere:
  - how the state reaches Claude without numbers (Principle 4);
  - reading the other through her own body beyond DQ1's reading instance (Principle 3);
  - content-dependent selection at the richness of attention (brief.md, "Expressive structure").

  DU should widen at the interface below, not deepen further.

---

## 6. Interface for DU (DT2's one page, with my amendments)

DU designers must respect DT2 §18's invariants: GAIN′, WIDTH-u, NO-COLLAPSE, OPEN, QUIET′, CYCLE, A6′/LIVE′, EXACT, UNIT-FREE, FRAME, HULL per path. They must also respect its four prohibitions: no law reads a cell, a ledger read or another frame; nothing named; no switch decided; nothing of the state reaches Claude as numbers or labels. I add:
- **L8 (lived split-invariance):** marks within a tick enter through one jointly whitened model, and estimation errors use effective counts (DT2-S2).
- **EQUIVARIANT CARRY:** every stored statistic is carried so that every lived law is equivariant under every change of frame (DT1-S3).
- **One stated objective:** U2's tempered posterior, written in one line (Principle 10).
- **A structural fact to beat, not hide:** any full-rank slab charges ½log N per distinguishable outcome direction (DT1-S1).

**Open seams a DU design may take:**
- DT2 §18's seams 1–8;
- the slow-variation blindness of the arrival family (DT1-S2);
- the near-duplicate and refinement dependence of evidence (DT1-S1);
- the posterior-mean versus mixture retention tension of spike-integrated lanes (DT1-m5).

---

## 7. Slots for round DU (a widening round: 2 designers, 1 critic, daily pace at 14:00 KST)

Both designer slots start from fields not on round DR's "Fields used so far" line. They also avoid this line's own fields: cost-sharing theory and axiomatic attribution, efficient coding and divisive normalisation, missing-data theory, sequential change detection, switched systems. So two of two are new, which meets "at least half".

| Slot | Field (new) | Task |
|---|---|---|
| **DU1** | **Counting processes and point-process theory** (Aalen's multiplicative intensity model; the Doob–Meyer compensator; independent and non-informative censoring; marked and self-exciting (Hawkes) processes; Andersen, Borgan, Gill and Keiding) | **One core operation in which every arrival, every mark and every forgetting clock is an intensity in continuous time.**<br>- What she reads and what returns are marked point processes whose intensities are functions of her state. Non-arrival evidence is the compensator. Lanes are cumulative hazards.<br>- Show whether DT1's arrival family, QUIET′ and the rate copula are discretisations of it, and whether the window-centring blindness (DT1-S2) and commit cadence (CADENCE) dissolve without windows.<br>- State MAR as independent censoring, with the MNAR entry as informative censoring, none chosen.<br>- State what superposition and thinning of marks do to its likelihood (L8).<br>- Respect §6's interface; nothing named; no switch decided. |
| **DU2** | **Bayesian nonparametrics and exchangeable feature allocation** (Indian buffet and beta processes; hierarchical Dirichlet processes; exchangeability à la de Finetti and Kingman; Griffiths and Ghahramani; Thibaux and Jordan) | **One core operation whose directions, lanes, patterns and outcome dimensions are born and retired under exchangeable priors that count once whatever the dimension.**<br>- Address: the K-dependence of the multiplicity correction (DS1-m7); the ½log N per distinguishable outcome direction and near-duplicate refinement (DT1-S1); lane proliferation (DT2 open seam 4); the frame residual under births (seam 5).<br>- Say what new state structure (sets of features over people, episodes and time, as brief.md's "Expressive structure" asks) the prior lets emerge, and what a fixed-dimension version cannot do.<br>- Respect §6's interface; nothing named; no switch decided. |
| **Critic (one)** | both angles | Mathematics and originality, goal and principles, reviewing both. Above all:<br>- whether each design is genuinely its field, and not a restatement of "Bayesian evidence and clocks", "missing-data theory" or "sequential change detection";<br>- whether it keeps every §6 invariant, with L8 and equivariant carry;<br>- whether the join with the DT line stays 2 / 2 / 4 / 4 / 1;<br>- whether either design opens DT2's widest doors (Principle 4's coupling, Principle 3's reading through her body), or says why not. |

---

## 8. Sources

**Web (checked this session; abstract only, nothing downloaded):**
- Sun and Sundararajan, *Axiomatic attribution for multilinear functions*, arXiv 1102.0989 (2011): uniqueness of the Aumann–Shapley–Shubik method under Dummy, Additivity, Conditional Nonnegativity, Affine Scale Invariance and Anonymity, for functions that are the sum of a multilinear and an additive function; not outside that class (DT2-m5). https://arxiv.org/abs/1102.0989

**In the record (read this session):** round DT's 00-brief.md; DT1 and DT2 in full; problem-core-operation.md; /home/user/affect/brief.md; report.md (the summary before Report 121, and Report 121); round DS's 00-brief.md, DS1 §5.2–5.3, critic-CCDS1.md in full; round DR's 00-brief.md (fields line).

**Prior reading, not re-checked:**
- Gumbel (1960); Hougaard (1986); Cauchy's functional equation.
- Liang and Zeger (1986); Robins, Rotnitzky and Zhao (1994) on inverse-probability weighting; Little (1992, 1993); Molenberghs et al. (2008).
- Hespanha and Morse (1999); Liberzon (2003); Dashkovskiy, Rüffer and Wirth (2007).
- Kulhavý and Kárný (1984); Owen (1972); Salmon et al. (2011).
- For DU: Aalen (1978); Andersen, Borgan, Gill and Keiding (1993); Hawkes (1971); Griffiths and Ghahramani (2005); Thibaux and Jordan (2007); Teh, Jordan, Beal and Blei (2006).

No experiment was run. Nothing was downloaded. No git command was run.
