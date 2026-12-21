# EG4: the HGF step, keyed and signed. Changeability per association, written by the HGF's precision-weighted volatility step at each association's own observation interval

Designer EG4, round EG, 2026-12-21. Slot (op-round-EG/00-brief.md, EG4 row): **deepens EF5** (changeability as state). It makes five changes:
- the volatility step is κ²-weighted, as in the HGF (CCEF1 EF5-S1);
- the gain uses each association's own observation interval, not the frame interval (CCEF1 EF5-S2);
- μ is signed by default (CCEF3 EF5-S1);
- a log-error arm keeps one glitch from driving the volatility to its clamp under "off" (CCEF2 EF5-S1);
- the read includes the posterior variance (CCEF1 EF5-m1).

It also carries the `keep_changeability` wording and a `keep_vs_floor` coordinate with no default (CCEF3 m1, m2). It is written as **EF1's `second = vol`**, and it applies CCEF3's G1–G5.

**First statement (the brief's first check).**
- **Three equations**, the same three assignments as EF5: M (content), A (changeability), and the read.
- **Counting convention:** CCEB1's, as kept by CCEF1. A recurrence, or a selection that changes state, is an equation. Underbraced sub-expressions that are not stored are accepted. A ring buffer, cumulative sum, comparison or rank over it, and a stated MLP are primitives.
- **Length against EF5.** One hand token convention is applied to both files: atoms with their sub- and superscripts count as one, as do operators and function names; brackets and juxtaposition do not count. Script: /tmp/claude-0/EG4/len.py, not evidence.
  - Line (1): 37 tokens against EF5's 34.
  - Line (2): 27 against 27.
  - Line (3): 30 against 30.
  - **Total: 94 against 91, about 3 % longer in the lines.** The growth is the interval τ and the share K inside the gain, where EF5 had Δt and the multiplier K̂.
  - Line (2) is the same length. The κ² weight replaces EF5's eligibility factor φ_h m K, which π and κ already carry.
  - **The where-list grows by two items net:** the interval τ, and the posterior variance P⁺. It loses K̂ and the separate eligibility.
  - EF5's own count (117 against 92–104, ruled +13–27 % by CCEF1) used a different convention, so the two figures are not comparable.
- **In short: three equations, about 3 % longer than EF5 in its own lines, and two where-list items longer.**

**Read:**
- the EG brief, followed as written;
- problem-core-operation.md, both decisions, the 2026-12-21 one in full;
- brief.md: Goal, Principles;
- report.md: the summary, the open list with its context notes (rounds EA–EF), and Report 131;
- the three EF critiques in full where they touch EF5 or bind every slot: CCEF1 (count, EF5, joins, slots); CCEF2 (§0, F1–F8, §2.5, slots); CCEF3 (count, summary, checklist, G1–G5, §5, §7, §11, §12);
- EF5 in full;
- EF1: equations, objects, where-list, §1–§2 (modules, flags, rows, tensors, forward pass, tests), §4, §5, §8;
- EF3 §2.2, §3.1–§3.4, §3.10–§3.12, §10 (harness v5's keep code, joint rule, template);
- training/data/README.md, for shapes only.

**No data was opened. Nothing was trained, simulated or run on data.**

**Primary sources:**
- **Mathys, Daunizeau, Friston and Stephan 2011** (Front. Hum. Neurosci. 5:39), read this round in the PMC text (PMC3096853), where the update equations are text, not images.
  - Eq. 27: σ̂₂ = σ₂^{(k−1)} + e^{κμ₃^{(k−1)}+ω}.
  - Eq. 29: π₃ = π̂₃ + (κ²/2) w₂(w₂ + r₂δ₂).
  - Eq. 30: **μ₃ = μ₃^{(k−1)} + σ₃ (κ/2) w₂ δ₂.**
  - Eq. 32: **w₂ = e^{κμ₃^{(k−1)}+ω} / (σ₂^{(k−1)} + e^{κμ₃^{(k−1)}+ω})**.
  - Eq. 34 (garbled in the extraction, and agreeing with the verbal definition): **δ₂ = (σ₂ + (μ₂ − μ₂^{(k−1)})²) / σ̂₂ − 1.**
  - So CCEF1's quotation from memory is confirmed in the original. On the log volatility A = κμ₃ + ω the step is κΔμ₃ = (κ²/2)σ₃w₂δ₂. Here κ is the HGF's coupling, written κ_c below so that it is not confused with the gain κ(·).
- **Mathys et al. 2014** (Front. Hum. Neurosci. 8:825): continuous inputs with Gaussian observation noise, the case used here. It is as EF5 read it ("the updates of the means are precision-weighted prediction errors"). It was not re-read this round.
- **Taken as EF5 read them, and not re-read:** Behrens et al. 2007; Yu and Dayan 2005; Piray and Daw 2020 and 2021; Gerstner et al. 2018; Miconi et al. 2019 (Backpropamine). Each claim used here is the one EF5 quotes.
- **From memory, said so wherever used:** the local-level Riccati gain (Harvey 1989); IDBD (Sutton 1992); Adam and RMSprop as per-parameter rates.

**Private checks** (/tmp/claude-0/EG4/chk.py; not evidence; each confirms only algebra derived in the text):
- (a) **At the Riccati fixed point, δ₂ = κ(Z² − 1) and w₂ = κ**, to 10⁻¹⁶ for x from 10⁻⁴ to 100;
- (b) the centring c₁ = E[log1p(Z²)] = 0.5335 for standard normal Z, with variance 0.268 (against 2 for Z² − 1, and 4.93 for log Z² with ε → 0; that form's centring is −ψ(½) − log 2 = 1.2704, as CCEF2 states);
- (c) **intermittent observation**: a local-level filter observed in random frames at rate f has a mean gain at a touch within 0.3–3 % of κ(qπΔt/f), and E[Z²] = 1.00 at f = ½ and ⅛ (0.97 at f = 1/64, from random intervals);
- (d) a constant fractional share k gives exactly κ(qΔtπk);
- (e) for small gains, Σ_j κ_j² over a key spread evenly over s slots equals the one-hot κ² within 1 %, so a spread key cannot manufacture volatility evidence;
- (f) the efficiency of one volatility step (sensitivity to a variance ratio over the error's SD) is 0.707 for the squared form and 0.665 for log1p. A Z = 20 glitch gives 399 against 5.46.

---

## The three equations

Seats r ∈ {∘ her, • him}. Processed step t. The record i(r, h) is the moment whose bin h closes for seat r at t (pooled over closings with the schedule's weights, as EF1's keys are). Every product is entrywise over [P, K]: row vectors broadcast over slots, slot vectors over rows. The layout is EF1's: P = 910 rows (person in seat order × 7 bins × 65 channels), K = 128 slots.

$$
\textbf{(1) content}\qquad M_t=\underbrace{W_0+e^{-\Delta t_t\,e^{A_{t-1}}\oslash 2S_0}\odot\big(M_{t-1}-W_0\big)}_{\bar M_t}\;+\;\sum_r \mathcal N_r\Big[\varsigma^r_t\odot\kappa\big(\underbrace{e^{\bar A_t+u^r_{i}}\odot\tau^r_{i}\odot\pi^r_t\odot K^r_t}_{X^r_t}\big)\Big]\odot\big(Y^r_t\mathbf 1^\top-\bar M_t\big)
$$

$$
\textbf{(2) changeability}\qquad A_t=\operatorname{floor}_{\mathcal A}\Big(\underbrace{A_0+e^{-\Delta t_t\,r_A}\odot(A_{t-1}-A_0)}_{\bar A_t}\;+\;\sum_r \mu^r_{i}\odot\kappa\big(X^r_t\big)^{\odot 2}\odot\Big[\big(\varsigma^r_t\odot Z^r_t\big)^{\odot2}-1\Big]\Big)
$$

$$
\textbf{(3) read}\qquad \big(\mu^r_t(\tau),\ \sigma^{2\,r}_t(\tau)\big)=\Big(L\,G_\tau\,M_tk^r_t,\ (L\,G_\tau)^{\odot2}\,(P^+_t+V_t)\,k^r_t\Big)\;\oplus\;D_\theta\Big(\mathrm{VIB}\big(\Pi[\,M_tk^r_t;\ P^+_tk^r_t;\ V_tk^r_t;\ M_tq^r_t;\ c^r_t\,]\big),\ \kappa_t,\ \varphi(\tau)\Big)
$$

**Underbraced or named (none stored):**
- **Z^r_t = (Y^r_t 𝟏ᵀ − M̄_t) ⊙ √(π^r_t ⊙ K^r_t ⊙ (1 − κ(X^r_t))):** each association's surprise against the spread it predicted, for an observation of precision πK.
- **P⁺_t ⊙ k = ω_t ⊙ κ(e^{A_t} ⊙ τ_t ⊙ k_t ⊘ ω_t) 𝟏** at the present key: the steady-state posterior variance of each touched association, summed with the key's weights.
- **V_t = S₀ ⊙ (1 − e^{−e^{A_t} τ̄_h ⊘ S₀}):** the drift spread over the bin's lag (EF5's).

**The arm `vol_pe = log1p`** replaces the bracket in (2) by log1p((ςZ)²) − c₁ with c₁ = 0.5335 (§Identities). It adds no line and no state.

**The keep side** (the operator's `keep_singular`, v5's codes, override semantics) replaces values inside (1) and (2), as in EF5:
- on an entry touched by a moment that crosses the keep criterion, the gain is 1 − (1 − κ)^n, and the target is the unclipped Y;
- the increment in (2) is −log n under `keep_changeability = lower`, and exactly 0 under `unchanged`.

**floor_𝒜** is the permanence floor with its `keep_vs_floor` precedence (§8). It is a clamp with two placements, not a state.

### The objects

- **M_t ∈ ℝ^{P×K}:** the map, EF1's and EE1's. Row p = (o, h, c) is "what person o does on channel c in bin h after a moment"; column j is a slot of lived context. W₀ is the trained population map.
- **A_t ∈ ℝ^{P×K}:** the changeability of each association, a log drift variance per second in standardised units². A₀ (log-factorised row ⊕ slot) is trained. Under a permanence floor A_min, A₀ is read as max(A₀, A_min).
- **S₀ ∈ ℝ^{P×K}_{>0}:** the population spread (row ⊕ slot), trained. It ties forgetting to changeability through the OU identity and caps V.
- **Y^r_t, m^r_t, K^r_t, φ_h:** EF1's pooled lived targets, presence × write factors (applied once, in m), pooled delayed write keys on the simplex, and the evidence clock. **Kept moments read the unclipped Y (EF3 §3.2's joint rule).**
- **π^r_t = φ_h m^r_t ⊘ ω^r_i:** the precision of one full observation. **π K** is the precision with which this moment observes association (p, j). This is EF1-C/slot's evidence π·Ǎ (X3 B2, evidence tempered by responsibility), now inside the steady-state gain.
- **τ^r_i ∈ ℝ^K_{>0}, each association's own observation interval** (new; CCEF1 S2):
  - It is the lived time before the moment's own time t_i during which slot j received, from the seat's earlier write keys in the ring, as much key mass as this moment brings (K_j at t_i).
  - In formula: τ_j = min{T : Σ_{records ℓ ∈ (t_i − T, t_i)} k_{ℓ,j} ≥ k_{i,j}}, capped at the ring's lived span. A gap record inside the span counts its whole Δt from the `absence_clock`.
  - It is a cumulative sum over the ring and a comparison: a selection that assigns no state. It is computed at step t_i, stored in record i, and pooled at closing like the key.
  - **It nests the exact cases:**
    - a slot keyed in every frame with share k has τ = Δt, so X = qΔtπk, the exact gain for that observation (check d);
    - a slot touched every 1/f frames has τ = Δt/f, so X = q(Δt/f)π, the exact gain at its own interval (check c);
    - the first touch after an absence has τ equal to the absence on the operator's clock.
- **The modulators are heads of the moment's own context c_{t_i}, stored in its ring record and pooled at closing** (G1, sharpened; §7):
  - **ω^r_i ∈ ℝ^P_{>0}** (expected uncertainty): softplus(a_ω,g + b_ω,p), floored at ω_min;
  - **u^r_i ∈ ℝ^{14} ⊕ ℝ^{128}** (momentary log-plasticity): a head per row group plus one per slot, initialised at 0;
  - **μ^r_i ∈ ℝ^{14}, signed** (the third factor): μ = s_g tanh(a_μ,g), where s_g = softplus(b_s,g) is a learned scale, initialised at 0.05. The head a_μ is initialised at 0 and its weights small, so **neither direction of metaplasticity is favoured at birth**. The arm `mod_sign = positive` is EF5's softplus, the HGF's direction.
- **κ(x) = 2√x/(√x + √(x + 4)):** the steady-state gain of a local-level Kalman filter whose drift-to-noise ratio per observation is x (κ²/(1 − κ) = x). Arms:
  - `gain_map = sigmoid`: sigmoid(½ log x), the same asymptotes;
  - `gain_map = learned` (CCEF3 m5): sigmoid(a_g log x + b_g) with a_g > 0 and b_g learned per row group, so that the data can depart from the Bayes-optimal shape.
- **𝒩_r:** the two seats' gains divided by max(1, their sum), so Σ_r ≤ 1 per entry (the hull).
- **ς^r_t:** the singular-evening factor, harness v5's one function with override semantics:
  - `off`: 1;
  - `learned`: (ν_g + 1)/(ν_g + Z²);
  - dilute at ℓ: ℓ·rsqrt(max(Z², ℓ²)).
  
  In (1) it multiplies the gain, so the influence is ≤ ℓ. In (2) it enters squared, so the evidence is ≤ ℓ² (or log1p(ℓ²) − c₁).
- **r_A ∈ ℝ^{14}_{>0}:** how fast changeability relaxes to the population's (static).
- **The read's present quantities:** τ_t is the interval for the present read key, computed as for a record; ω_t is the present noise head; τ̄_h is the bin's midpoint lag.
- **L, G_τ, Π, VIB, D_θ, κ_t, φ(τ):** EF1's read and the harness's decoder.
- **k, q:** EF1's sparsemax keys and need query (`need_query` zero and frozen on Seamless).
- **c:** EF1's context, MLP 556 → 576 → 512 (GELU) on EF1's x. Its 14 row-group summaries give the mean Ā at the last key.

### Honest count

- **Three display lines, three assignments:** M, A and the read.
- M̄, Ā, X, Z, P⁺, V and τ are underbraced or named, and none is stored across steps. τ is computed once per step and **stored in the ring record**, as EF1 stores the write-key logits and EE2 stores the birth surprise ε_j. The ring is the primitive buffer the convention accepts (attention's KV cache).
- The heads ω, μ and u of record i are cached in the same record. That is EF1's "rates for the next step" moved to the moment's own time.
- The keep side and floor_𝒜 replace values inside lines (2) and (3). They add no assignment.

### Identities behind the lines

- **The gain is the Kalman gain at the association's own interval and share.**
  - For a local-level association with drift q per second, last informed τ ago and observed now with precision πK, the stationary prior variance gives the gain κ(qτπK) (checks c, d).
  - So (1) is a Kalman step whose process noise is lived state (e^{Ā+u}). Its interval is the association's own, read from the ring, not the frame's Δt. **This is CCEF1 S2's repair, and it removes the ~64× forgetting inflation at its source:** A no longer needs to inflate by 1/f to reach the right gain, so the OU rate e^A/2S₀ it also sets is not inflated.
  - EF5's per-slot bias for u (CCEF1's interim repair) is no longer needed, and u starts at 0.
- **Line (2) is the HGF's level-3 mean step at the steady state.** With prior variance P, gain κ = Pπ_o/(1 + Pπ_o) and π_o = πK:
  - Mathys 2011 eq. 32 gives w₂ = qτ/P = κ at the fixed point (P = (1 − κ)P + qτ);
  - eq. 34 gives δ₂ = (1 − κ) + κ²δ²/P − 1, and δ²/P = Z²/κ, so **δ₂ = κ(Z² − 1)** (check a);
  - eq. 30 on A = κ_cμ₃ + ω gives ΔA = (κ_c²/2) σ₃ w₂δ₂ = **(κ_c²σ₃/2) · κ²(Z² − 1)**.
  - Line (2) is this with κ_c²σ₃/2 folded into μ, which is signed and context-decided at t_i. The κ² is computed in line (1) already. **That is CCEF1 S1's repair, exact.**
  - What is not the HGF: σ₃ is not a state (eq. 29's precision update is left out, as in EF5). μ stands in for it per row group and context.
- **Why κ² matters** (CCEF1 S1). Z² − 1 has variance 2 whatever κ is, while its sensitivity to a misestimated q scales like κ. Without κ², barely informed entries (a small key share, high ω, far bins with φ < 1) take full-size steps that are mostly noise. With it, they take steps in proportion to how much the moment informed them.
  - **Evidence conservation holds to first order:** Σ_j κ_j² over a key spread evenly over s slots equals the one-hot κ² (check e). So the κ² weight replaces EF5's eligibility φmK, which π and K inside X already carry.
- **Z has unit mean square at the right changeability, now also for fractional keys** (CCEF1 m2). The predicted innovation variance of an observation of precision πK is 1/(πK(1 − κ)). So E[Z²] = 1 when e^{Ā+u} is the true q (checks c, d). EF5's normalisation was off by the key share; this one is not.
- **The log1p arm, centred** (CCEF2 S1, "with its centring derived").
  - The bracket's alternative is log1p((ςZ)²) − c₁, with c₁ = E[log(1 + Z²)] for Z ~ N(0, 1): c₁ = 0.5335 (quadrature, check b).
  - **It is 0 in expectation exactly when the changeability is calibrated,** like the squared form. It is monotone in the variance ratio: its sensitivity at calibration is E[Z²/(1 + Z²)] = 0.344.
  - Its variance is 0.268, so its per-step efficiency is 0.665 against the squared form's 0.707 (check f). It loses about 6 % of the information per step.
  - **A 20-SD glitch adds 5.46 instead of 399.** Under κ² weighting and μ ≈ 0.05, that is a step of order 0.3κ² rather than 20κ², and it never nears the clamp.
  - **Why log1p and not CCEF2's log(Z² + ε) with ε → 0:**
    - the latter has centring 1.2704 (= −ψ(½) − log 2) but variance 4.93;
    - its left tail turns an exact confirmation (Z ≈ 0) into a step of log ε (−9 at ε = 10⁻⁴), so it is fragile in the opposite direction;
    - log1p is bounded below by −c₁ and loses only ~6 % efficiency.
  - **This is a form of the volatility error, not a bound on one moment** (§7, G1). It is unbounded (logarithmic). It acts at every level identically. It never touches the content write.
- **Forgetting is set by changeability** (the OU identity, kept from EF5). M̄ is the exact predict step of an OU process with stationary variance S₀ and drift e^A per second over any Δt, a gap included. The arm `forget = free` replaces the rate by an independent head, and is now decisive (CCEF1 S2).
- **The read carries the posterior variance** (CCEF1 m1).
  - At the steady state the posterior variance of an association observed with precision π_o is κ/π_o. P⁺k sums it over the present key with the key's weights. The k_j in π_o and in the weight cancel, giving ω Σ_j κ(X̄_j), with no division by a key share.
  - V adds the drift over the bin's lag.
  - **The weights are k, not k ⊙ k** (the slot form is a mixture: CCEF1 m1, CCEE1 EE1-m3). EF1's `slot_var = mixture` adds the disagreement term Σ_j k_j(M_j − Mk)² as a where-list definition; `linear` (k ⊙ k) is the arm.
  - Both P⁺k and Vk also go to the decoder as separate inputs.
- **Hull bound.** M̄ is a convex mix of W₀ and M_{t−1}. κ ∈ [0, 1), and the keep gain is ≤ 1. After 𝒩, Σ_r ≤ 1. So M_t stays in the hull of W₀, M_{t−1} and the targets at every level, keep code and seat combination (EF5's V4; the kept target is the unclipped Y, which is inside the data's own range).
- **A gap is one step.** On a gap step there is no closing (windows cut at an interaction's end are dropped, EF1 §1.3), so (1) and (2) are pure relaxations. They compose exactly over substeps.
  - The gap enters later gains only through τ: the first touch of a slot after a gap has its interval lengthened by the gap on the operator's clock. That is the filter's prior variance growing while unobserved, scaled by each association's changeability (e^A τ).
  - **This partly repairs EF5's O2** within the same lines: a changeable association reopens after an absence; a stable one, with small e^A, stays stable.
  - Under `absence_clock` "stopped", the gap's Δt is 0, so nothing reopens.
- **Gradients.**
  - ∂κ/∂A = κ(1 − κ)/(2 − κ) → 0 smoothly. κ² has a finite gradient at X = 0. ∂κ/∂ω is finite.
  - τ is data from the ring and carries no gradient.
  - K enters X and Z through `sqrt_safe` with a gradient floor at K_ε = 10⁻³. The value is exact; the gradient is bounded by about K_ε^{−½} near a vanishing share. Test V12 pins this.
  - The arm `key_grad = linear` is EF5's K̂ ⊙ κ form, kept to show the floor costs nothing.
- **Rate invariance** (EF5's argument, unchanged). For bins whose windows overlap (φ < 1), π ∝ Δt and τ = Δt for a steadily keyed slot. So X ∝ Δt², κ ∝ Δt for small gains, and the time constant per lived second is the same at decimations 1–3.

### Nestings and arms (each pinned by a unit test, §2.4)

| Arm | Flags | What it is | Role |
|---|---|---|---|
| **VOL-off** | `vol_line = off`: A ≡ A₀ | a per-association slot write with gain κ(e^{A₀+u}τπK): the population's changeability at the association's own interval | **decisive** (rule 1) |
| **MOD-const** | μ a learned constant per row group (signed) | the HGF's fixed coupling | **decisive for μ** (rule 2) |
| `read = none` | V ≡ 0 and P⁺ ≡ 0 in (3) | changeability trained only through later gains | **decisive for the gain claim** (rule 3; CCEF2 minor 3) |
| `forget = free` | the OU rate from an independent head | changeability sets gain and spread, not lifetime | **decisive for the OU tie** (rule 4; CCEF1 S2) |
| `vol_pe = log1p` | the bracket in (2) is log1p((ςZ)²) − c₁ | the robust volatility error | gate; rule 5 |
| `vol_weight = none` | κ² ≡ 1 in (2) | EF5's unweighted step | gate |
| `mod_sign = positive` | μ = softplus(·) | EF5's, the HGF direction | gate |
| `obs_interval = frame` | τ ≡ Δt, K → K̂ outside κ | EF5's gain | gate (reported) |
| `head_time = closing` | ω, μ, u from c_{t−1} at closing | EF5's head timing (fails the strict G1 test, §7) | gate (reported only, never adopted) |
| `gain_map` | κ \| sigmoid \| learned | the shape of the gain | gate |
| `slot_var` | mixture \| linear | the read's weights | gate |
| PH-off | u ≡ 0 | no momentary plasticity | gate |
| `key_grad = linear` | EF5's K̂ ⊙ κ | the gradient-floor check | gate |
| EF1 C/slot at equal state | `second = cert` | "how sure" against "how changeable" | rule 6 (shared run) |

---

## In words

- She keeps EF1's map from "the lived context now" to "what each of us does over the next minute", written late as each window is lived.
- **Beside each association she keeps how changeable it has proved.** A changeable association takes much from a surprise, forgets fast over time and forecasts wide. A stable one takes little, holds its content through an absence and forecasts narrow.
- **How much a surprise rewrites an association now depends on how long it has gone without being informed,** on its own clock, not on the frame rate. An association informed constantly takes small steps. One last informed a minute ago, or before an absence, takes a larger step, in proportion to how changeable it is.
- **Changeability is learned from living by the HGF's step.** When an association's window closes, its surprise is compared with the spread its changeability predicted. More surprise than predicted makes it more changeable, less makes it stiffer, and each step is weighted by how much the moment actually informed that association.
- **Whether a large surprise makes an association more or less changeable is itself learned** (signed μ), per row group and context, decided at the moment's own time.
- Her forecast's spread has three parts:
  - how uncertain the association still is;
  - how far it can drift over the bin's lag;
  - the decoder's residual.
- Nothing names a slot, a channel that matters, a kind of change, a lifetime, a situation or a feeling.

---

## 1. As EF1's `second = vol`

EF1 §1 is kept whole: rows, bins, widths, K, sparsemax keys from stored logits, the pooled closing rule (C_max = 4), the precomputed schedule and `lived` targets, G_τ and the H1 path, and the fixed-block ring written out of place. `second = vol` changes only the following.

- **Write form `slot` only** (EF5 §1): changeability is per association, so each needs its own error. `second = vol, write_form = delta` raises a configuration error.
- **`store = off` only, in this file.**
  - With the store on, replays would be further writers in (1), and line (3)'s mixture is EF1's, so no line would be added.
  - But a replayed record's volatility evidence needs its own rule: power-likelihood evidence (CCEF1 EF1-m2) would count one moment twice in A. That rule is left out, and the combination raises a configuration error.
- **The hold side** (EF1/EG1 `hold.py`, as EG1 gives it) works unchanged: held entries take no write, factor 1 in the OU step, and dA = 0. Under `keep_vs_floor = floor_first` they still relax at the floor's rate (§8).
- **Ring record fields added** (per seat, per record):
  - the head pre-activations for ω (14), μ (14) and u (14 + 128): 170 numbers, bf16;
  - log τ (128), bf16;
  - Δt (1), fp32.
  
  With the write logits (128), that is 427 numbers per seat per record, against EF1's 128. Under a strict K4 reading the heads and τ come from the write context and write keys (§8).
- **The `key_regrad = head` arm** (CCEF2 F3; EG1's): records store c (512, fp16) instead of head pre-activations. Keys and heads are then recomputed at closing with the current head weights, so far bins give gradient to both.

### 1.1 Modules (added to EF1's tree; nothing else changes)

```
mapfamily/second/vol.py   forget_V (OU step at e^A/2S0, Ā toward max(A0, A_min), drain rows, held factor per keep_vs_floor),
                          gain_V (X, κ, ς, keep gain, seat normalisation), vol_write ((1), (2), vol_pe, keep increments,
                          floor placement), drift_read (P⁺k, Vk; slot_var)
mapfamily/ring.py         + record fields (head logits, log τ, Δt); interval(): cumulative key mass per slot over the ring,
                          searchsorted to each record's own share (no grad)
mapfamily/context.py      + head_logits(c) for ω, μ, u; decode_heads(record) (softplus floors; s_g·tanh; row ⊕ slot)
mapfamily/config.py       + flags of §Nestings; + rows keep_changeability, keep_vs_floor (u bits)
tests/                    + V1–V14 (§2.4)
```

### 1.2 Tensors (per step; B streams, both seats in one pass; n_m maps)

| Tensor | Shape |
|---|---|
| M, A (state) | [B, n_m, 2, 7, 65, K] fp32 each |
| ring blocks | ≤ 3 × [600, 2, 427] bf16 (store off) |
| pooled keys K; pooled τ, u-slot | [B, 7, 2, K] |
| pooled ω; μ, u-row | [B, 2, 2, 7, 65]; [B, 2, 1, 7, 1] |
| X, κ, Z, h (per seat) | [B, 2, n_m, 2, 7, 65, K] (formed in the fused elementwise region) |
| read P⁺k, Vk, Mk, Mq | [B, 2, 2, 7, 65] each → Π |
| u (operator codes) | harness v6's layout + 2 bits (`keep_changeability`, `keep_vs_floor`) |

---

## 2. Forward pass and tests

### 2.1 Forward pass (28 lines)

```python
# second = 'vol' in EF1's ef1_step; write_form = slot; store = off. seats s=0 her, 1 him; rows (o,h,c)=(2,7,65); K=128
def vol_step(inp, sch, st, W, cfg):                                   # pure: (inputs, schedule slice, state) -> (reads, state)
    st = tree_where(inp.reset, W.init_state(), st)                    # births at (W0, A0), empty ring
    M, A, ring, kp, kw = st; u = inp.u                                # M, A [B,nm,2,7,65,K]
    Tg = cfg.absence_clock(inp.dt, inp.gap, u)                        # Δt the decays see (own.time)
    H = W.hold(M, u)                                                  # EF1/EG1 hold.py (keep.decay = exempt); None otherwise
    Mb, Ab = W.forget_V(M, A, Tg, inp.gap, H, u)                      # OU step at e^A/2S0; Ā -> max(A0, A_min); drain rows (live)
    rec = ring.gather(sch.pos)                                        # the closing moments' own records, written at their t_i
    K = pool(sch.w, sparsemax(rec.lw / W.T))                          # pooled write keys [B,7,2,K]
    om, mu, uu = W.decode_heads(pool(sch.w, rec.hd))                  # ω, μ (signed), u from c_{t_i}: decided before the moment
    tau = pool(sch.w, rec.logtau.exp())                               # each association's own interval [B,7,2,K]
    pi = W.phi(sch.dT) * sch.m / om                                   # m carries the write factors once [B,2,2,7,65]
    X = exp(Ab[:, None] + uu) * rows(tau) * pi[..., None] * rows(K)   # drift over own interval × precision of this look
    k0 = W.kap(X)                                                     # κ: κ | sigmoid | learned
    d = sch.Y[..., None] - Mb[:, None]                                # each association's own error (clipped at dilute)
    z = d * sqrt_safe(pi[..., None] * rows(K) * (1 - k0), W.K_eps)    # Z, unit mean square when calibrated
    s, kp_ = W.sing(z, cfg, u), W.keep(z, sch, u)                     # ς with override; keep by v5 codes on the criterion
    h = where(kp_.on, 1 - (1 - k0) ** kp_.n, s * k0)                  # kept: n repeats
    h = h if H is None else h * ~H[:, None]; h = h / h.sum(1, keepdim=True).clamp_min(1)     # masked; seats by their sum
    M1 = Mb + (h * where(kp_.on, sch.Yu[..., None] - Mb[:, None], d)).sum(1)                  # (1): kept moments unclipped
    dA = where(kp_.on, -kp_.logn * cfg.keep_lower(u) * (rows(K) > 0), mu * k0 ** 2 * W.vol_pe(s * z))
    dA = dA if H is None else dA * ~H[:, None]                        # held entries: dA = 0
    A1 = W.floor_V(Ab, dA, kp_.on, H, u)                              # (2): floor_first clamps the state; keep_first the ordinary part
    x = W.build_x(inp, Mb, Ab, K, sch, kp, u); hd = W.heads(W.mlp(LN(x)))                    # c_t and its heads
    hw = W.heads(W.mlp(LN(W.build_xw(inp, Mb, Ab, sch, kw, u)))) if cfg.strict(u) else hd     # write context (K4)
    k, q = sparsemax(hd.l / W.T), sparsemax((hd.q + cfg.need(u) @ W.Gn.T) / W.T)              # read key, query [B,2,K]
    tau_w = ring.interval(sparsemax(hw.l / W.T), Tg)                  # this moment's own interval, from records before it
    Pk, Vk = W.post_read(A1, hd, k, ring.interval(k, Tg)), W.drift_read(A1, k, cfg)           # P⁺k, Vk (weights k)
    r = cat(W.Pi[0](rd(M1, k)), W.Pi[1](Pk), W.Pi[2](Vk), W.Pi[3](rd(M1, q)), hd.c, -1)       # -> W_z, VIB, D
    ring = ring.write(inp.head, lw=hw.l, hd=W.head_logits(hw), logtau=tau_w.log(), dt=Tg)     # out of place
    return (r, W.L(rd(M1, k)), (W.L * W.L)(Pk + Vk)), (M1, A1, ring, k, sparsemax(hw.l / W.T))
```

**Helpers** (one where-list item each):
- `kap(x) = 2*sqrt_safe(x)/(sqrt_safe(x) + sqrt(x+4))`.
- `sqrt_safe(x, eps)`: the exact value, with a gradient floor where an argument's key factor is below eps.
- `vol_pe(v) = v**2 - 1` or `log1p(v**2) - 0.5335`.
- `ring.interval(k, Tg)`: per slot, a cumulative sum of earlier records' key mass, newest first, searched for k's own share. It returns the lived time to reach it, capped at the ring's span (a gap record counts its Δt on the clock). No gradient.
- `floor_V`:
  - `floor_first`: clamp(Ā + dA, A_min, A_max), and the floor also reaches held entries' OU factor;
  - `keep_first`: Ā + max(dA_ord, min(0, A_min − Ā)) + dA_keep, so the ordinary write never pushes below the floor or lifts what keep lowered, and held entries keep factor 1;
  - plus the numerical clamp |A| ≤ 30, with its share logged.

### 2.2 Notes

- **G1 by construction:** everything that weighs the closing moment (K, τ, ω, μ, u) is read from its own record, written at t_i from a context that had not seen its future. The only quantities at closing time are the state (Ā, M̄) and the moment's target.
- **The present-step heads** (hd, hw) give the keys, the read and the record written now. They weigh nothing at this step.
- The keep criterion (`W.keep`) is v5's (§8): the common statistic (the harness's z̄² through the shared decoder) or the own statistic (|Z| of this file), at the stream's running percentile.

### 2.3 Live parity

The live step is the same function, with the live scheduler (EF1's T24). `ring.interval` reads only records already written, so live and precomputed agree bit for bit (V11).

### 2.4 Unit tests (code tests, not experiments; nothing trains until all pass)

**EF1's T1–T38 carry over where they apply to `second = vol`:**
- gap as one step;
- reset finiteness;
- checkpoint identity;
- schedule;
- capacity;
- leak;
- override;
- evidence clock;
- seat swap;
- ring gradient;
- T24 live schedule;
- T29(c) slot hull with hold;
- T30 shapes;
- T31 K4 compliance;
- T32 one dilute function;
- T36 `maps = two`;
- T37 blocks.

**EF5's V1–V7 are kept**, with V3, V4 and V6 restated (marked).

| # | Test | Pins |
|---|---|---|
| V1 | κ²/(1 − κ) = x; κ equals the iterated Riccati gain (10⁻¹⁰, x ∈ [10⁻⁸, 10⁴]) | the gain |
| V2 | `vol_line = off`: A ≡ A₀; the step equals a reference slot write with gain κ(e^{A₀+u}τπK) | VOL-off |
| V3* | a stream generated with fixed q, ω, and keys either one-hot intermittent (rates f ∈ {1, ⅛, 1/64}) or constant fractional (k ∈ {1, ½, ¼}): mean of (ςZ)² − 1 at A = log q is 0, and mean of log1p − c₁ is 0 (statistical tolerance); logged per key-support bin | the error is centred for fractional keys (CCEF1 m2) |
| V4* | hull over random two-seat steps, every ς level, keep n ∈ {10, 30, 100}, hold on and off, unclipped kept targets | (1) bounded |
| V5 | first step after a reset and after a gap: every gradient finite, π = 0, Z = 0, K → 0⁺, every level, fp32 | `sqrt_safe` and the floor |
| V6* | **strict G1 at "off"**: perturbing the input stream at any frame after t_i, and Y, leaves the pooled K, τ, ω, μ and u of every closing of record i unchanged. Under `head_time = closing` the test fails, and is reported | G1, sharpened (§7) |
| V7 | the OU step over Δt equals n substeps at held A | a gap is one step |
| V8 | **HGF identity:** at the Riccati fixed point, δ₂ (Mathys 2011 eq. 34) = κ(Z² − 1) and w₂ (eq. 32) = κ; line (2)'s increment equals eq. 30 on A with κ_c²σ₃/2 = μ (10⁻¹²) | CCEF1 S1 |
| V9 | **interval:** `ring.interval` returns Δt for a slot keyed every frame at share k; Δt/f for a slot keyed every 1/f frames; and the gap's clock Δt plus the elapsed time for the first touch after a gap. Capped at the ring's lived span | CCEF1 S2 |
| V10 | `vol_pe = log1p`: a single Z = 20 changes A by ≤ |μ|·κ²·5.5 on every entry at "off" | CCEF2 S1 |
| V11 | live = precomputed: the live ring's τ and head fields equal the training ring's bit for bit over a cached stream with jitter, gaps and interaction ends | live parity |
| V12 | gradient finiteness and the floor's bound at K ∈ {10⁻⁶, 10⁻³, 10⁻¹} | the key gradient |
| V13 | keep semantics: `keep_changeability = unchanged` gives dA = 0 exactly on kept entries (not "left to learn"); `lower` gives −log n; `keep_vs_floor` both placements as written; held entries under `floor_first` relax at least at the floor's rate | CCEF3 m1, m2 |
| V14 | **structural `seek.forecast` guard:** no module outside the decoder consumes a linear functional of M, A, P⁺ or V, and no gradient reaches keys or heads from any act-selection or draft-scoring path (there is none; the test keeps it so) | the guard (CCEF3 §7.5, applied here) |

---

## 3. Shapes, parameters, state, cost

**Parameters** (P = 910, K = 128; hand count):

| Parameter | Shape | Count |
|---|---|---|
| W₀ | 910 × 128 | 116,480 |
| A₀, S₀ (row ⊕ slot each) | 2 × (910 + 128) | 2,076 |
| b_ω per row; r_A, ν, s_g per row group | 910; 3 × 14 | 952 |
| LN on x; MLP 556 → 576 → 512 | EF1's | ≈ 616,000 |
| heads: ℓ 128, q̃ 128, a_ω 14, a_μ 14, u 14 + 128 | 512 × 426 + 426 | 218,538 |
| P_m with LN; Π (four reads); L; T | | ≈ 60,124; 8,384; 4,554; 1 |
| `gain_map = learned` (arm only) | 2 × 14 | 28 |
| G_need | n_d × 128 | 0 (zero, frozen) |
| **Core total** | | **≈ 1.03 M** (EF5 ≈ 0.98 M; the difference is EF1's wider x) |

**State per stream:**
- M and A: 2 × 116,480 fp32;
- the ring: live, 640 records × 2 seats × 427 ≈ 0.55 M bf16; in training, ≤ 3 blocks of 600 steps ≈ 1.5 M bf16;
- k_{t−1}, k_{w,t−1}: 512.

**About 1.3 MB live per stream** (EF5: 1.3 MB with EE1's ring). It does not grow with the life lived.

**Cost per step (both seats), in PK = 116,480 elementwise multiply-adds** (estimates from shapes):

| Forget | X, κ, κ² | Z, ς, keep, h, M | dA, floor | Reads (Mk, Mq, P⁺k, Vk) | Ring interval (2 × 640 × 128) | Total |
|---|---|---|---|---|---|---|
| 5 | 10 | 12 | 6 | 13 | ≈ 1.4 | **≈ 47 PK ≈ 5.5 M** |

- Adding the encoder and heads gives **≈ 7 M multiply-adds per step**, under 0.1 GFLOP/s at 10 Hz on the Mac.
- **Against EF5:** ≈ 37 PK. The growth is P⁺ and the interval. It is elementwise and needs no solve and no hand-written backward.

**Training memory** (B = 64, L = 600, checkpoint every 25; by analogy with EF5 and CCEF2 F6, not measured):
- about **10.5 GB with `torch.compile`, 16 GB eager**;
- the long run at L = 1,200 is ≈ 21 GB eager, so it runs compiled, or eager with checkpoints every 10 steps (≈ 13 GB) (CCEF2 minor 1).

**Time:** about **2.3–4.0 h per epoch** (EF5 2.2–3.8, plus ≈ 5 % for the interval and P⁺).

---

## 4. Training data and objective

### 4.1 Data
- Seamless Interaction, `official_split = train`, both people of every interaction, at 100 ms, through training/data/loader.py's `Windows`, as EF1 §4 serves it.
- Selection on `eval_disjoint` dev; test on `eval_disjoint` test and the person-disjoint `v3_split` test.
- "Similar" corpora only if extracted by the same pipeline. None is named here.
- **Streams as EF1:** B = 64, L = 600, lives of 4–40 interactions, gap steps between them (Δt 0 with p = 0.1, else log-uniform on [10 s, 1 day]), decimation drawn per stream (k ∈ {1, 2, 3}), the schedule precomputed per chunk.

### 4.2 Objective (the harness's; nothing new)

$$
\mathcal L=\mathcal L_{\rm pred}(\circ)+\beta\sum_t\sum_{d}\max(\lambda_{\rm fb},\mathrm{KL}_d)-\alpha\sum_t\log\frac{e^{s(\mu_t,\psi^+_t)}}{\sum_{\psi}e^{s(\mu_t,\psi)}}
$$

- L_pred is the masked Gaussian likelihood of both people's channels and words, with mean μ_lin + μ_D and variance σ²_lin + σ²_D from line (3).
- **Horizons τ ∈ (0, 60] s** (τ_max = 60 s for every entrant, CCEF2 F1).
- **The 60–120-s band is scored and reported, not trained** (CCEF2 F8; this entrant's G_τ ends at 60 s, so the band reaches it only through the decoder).
- Targets are clipped at ±2ℓ at dilute levels and scored unclipped. λ_• = 0 (his seat's read is EF1's arm). β is chosen on the GRU only. The contrast is on the real run only.
- **One epoch** (1.0·10⁸ processed steps) per full run, with the pre-registered trigger for a second epoch on the final pick only (CCEF2 F2).
- **The write is not a loss.** Lines (1) and (2) regress the map and its changeability online. BPTT trains everything that shapes them: W₀, A₀, S₀, r_A, the encoder, keys, T, the heads (ω, μ with s_g, u), and ν.

### 4.3 Why this objective makes her state carry what brief.md's Principles ask
- **Changeability gets three gradients, all from the one likelihood:**
  - through the read: V and P⁺ enter the predictive variance at once, which calibrates A as a spread;
  - through later gains: a higher A at t raises how much later windows in the same association rewrite it, which pays only if the change persisted;
  - through forgetting: the OU rate e^A/2S₀ sets how much content survives the gaps sampled inside chunks.
  
  `read = none` and `forget = free` separate the three (rules 3, 4). This answers CCEF2 minor 3, that the read gradient alone could carry the comparison.
- **The split between expected and unexpected uncertainty is learned, not set:**
  - ω (expected noise of this moment's future) and μ (how much, and in which direction, this moment's surprise teaches about change) are decided at the moment's own time;
  - BPTT trains them on whether surprises persisted (EF5 §4.4, kept);
  - the **sign** is now learned too (CCEF3 S1).
- **Persistence across turns and conversations (Goal):** what lasts over a gap is (M − W₀, A − A₀). How much lasts is set per association by its lived changeability. How strongly it is rewritten on return is set by the same changeability and the interval the clock passed (τ).
- **Others through her own body (Principle 3):** one map in seat order, written by both seats. His lived futures write her rows and their changeability. Mirroring can emerge.
- **Homeostasis (Principle 6):** every term is a proper score or a discrimination of his real future. Nothing maximises his expressions, and no learning rate is rewarded for its own sake.
- **One objective (Principle 10):** one likelihood, one bottleneck, one contrast. No term names a situation; there is no label and no reward.
- **Learned, not derived:**
  - The two stated primitives are κ (the local-level Riccati gain) and the HGF step's form. They are update forms, like the delta rule.
  - The arm `gain_map = learned` lets the data depart from κ's shape (CCEF3 m5).
  - The sign and size of metaplasticity, the noise, the momentary plasticity, keys, lifetimes and population spread are all learned.
  - No behaviour is derived by hand.

### 4.4 What gets no gradient
- How changeable an association should be over weeks.
- The interval beyond the ring's span without a gap (τ is capped; §13 O2).
- ϑ_N: this design has **no generator of her own acts**, so ϑ_N has no effect here.

---

## 5. Recipe, gate, budget, decision rules, logs

### 5.1 Recipe
- Training setup:
  - AdamW, lr ∈ {10⁻³, 3·10⁻⁴} at the gate, cosine with 1,000 warm-up steps;
  - weight decay 0.01 on the MLP and heads (not W₀, A₀, S₀);
  - clip 1.0;
  - bf16 matrix products; M, A, κ and the exponentials in fp32.
- **Initialisation:**
  - A₀ log-spaced per slot over OU lifetimes 2S₀e^{−A₀} of 1–60 s, with S₀ = 1;
  - μ = 0 (a_μ = 0, s_g = 0.05);
  - u = 0; ω ≈ 1; r_A ≈ 1/10 min; ν_g = 8;
  - T for about 2 slots in support (CCED1 ED4-S1).
- **Curriculum:** single interactions for the first 15 %, then chained sessions.
- **Operator rows drawn per stream** from harness v6's table, with this file's map (§8). Keep codes start after the curriculum. The K4 phase follows CCEF2 F4: strict readings only for streams born after the phase starts. c_w is computed for every stream in the phase and selected per stream (F5).

### 5.2 Gate (one-epoch subsample, 1 seed; ≈ 14 runs × 0.15–0.27 h)
- EG4 at 2 learning rates;
- VOL-off; MOD-const; `read = none`; `forget = free`;
- `vol_pe = log1p`; `vol_weight = none`; `mod_sign = positive`;
- `obs_interval = frame`; `head_time = closing`;
- `gain_map = learned`; `slot_var = linear`; PH-off.

`key_grad = linear` rides on a 0.05-epoch check, inside phase 0.

**Alive** (all must hold for EG4's own arm; each is logged for every arm):
- the spread of A − A₀ over touched entries is neither 0 nor at the clamp (clamp share < 1 % at "off");
- the volatility error is centred: mean of the bracket within ±0.2, **per key-support bin** (CCEF1 m2);
- μ is alive: median |μ| > 10⁻³. **Its sign distribution per row group is logged, not judged;**
- the state read's 68 % interval covers 55–80 % per bin;
- more than 8 slots are in use, with median key support ≤ 3;
- the hull holds.

### 5.3 Run plan and budget (one 24-GB GPU; estimates, not measurements)

| Phase | Runs | GPU-hours |
|---|---|---|
| 0 | unit tests (EF1's that apply, V1–V14), throughput, the `key_grad` check | < 0.3 |
| 1 Gate | §5.2 | 2.1–3.8 |
| 2 Full, 1 seed, 1 epoch | EG4 2.3–4.0; VOL-off 2.0–3.5; MOD-const, `read = none`, `forget = free` 2.3–4.0 each. EF1-C/slot is shared with EF1's runs | 11.2–19.5 |
| 3 Seeds (2 more) | EG4 and VOL-off | 8.6–15.0 |
| K4 phase | inside each run, +5–9 % (CCEF2 minor 2) | 1–3 |
| Long runs | EG4 and VOL-off at L = 1,200, compiled (CCEF2 minor 1, H5) | 4–7 |
| Evaluation | every singular-evening level and keep code side by side; the 60–120-s band; carry per gap decade; calibration per bin; A against later persistence; lesions | 0.8–1.4 |
| **Total** | | **≈ 28–50, central ≈ 38** |

**Lean (≈ 24–41, central ≈ 32):** the `read = none` and `forget = free` full runs only on a pre-registered trigger (each alive and within the GRU's seed spread of EG4 or better at the gate). This weakens rules 3 and 4 to gate scale, and is stated as such.

### 5.4 Decision rules (fixed before any run)

1. **Decisive nesting:** EG4 against VOL-off.
   - EG4 counts only if it beats VOL-off on L_pred at 2–30 s on interactions k ≥ 2, by more than both twice the seed SD and the bootstrap half-width.
   - **It must do so at every singular-evening level and keep code, side by side, scored on unclipped targets** (no headline level). A sign flip at any level makes the result "level-dependent", with the levels named.
   - EG4 may also count by better calibration per bin at equal L_pred.
2. **The third factor:** μ from context is kept only if EG4 beats MOD-const by rule 1's margin. Otherwise MOD-const replaces it.
3. **The gain claim** (that lived changeability helps through later gains, not only as a spread): EG4 with `read = none` must beat VOL-off by rule 1's margin. VOL-off has the static spread of A₀ available through its read. Otherwise the file reports that A earns its place through the spread only.
4. **The OU tie:** if `forget = free` beats EG4 by the margin, forgetting is untied (the OU identity is kept for the spread only). If it loses by the margin, the tie stays. Otherwise both are reported.
5. **Arms:**
   - **`vol_pe = log1p` replaces the squared form** if the squared form fails the alive check (μ collapsed, or clamp share ≥ 1 % at "off") while log1p passes, or if log1p wins by the margin.
   - `vol_weight = none` replaces κ² only if it wins by the margin.
   - **`mod_sign = positive` replaces the signed μ only if it wins by the margin.** The signed form nests it, so a tie keeps the learned sign.
   - `obs_interval = frame` replaces τ only if it wins by the margin.
   - `gain_map`, `slot_var` and PH-off: a full run by trigger, as EE1 §5.3.
6. **How changeable against how sure, at equal state:** EG4 against EF1's C/slot, with its interval. A winner is named only under rule 1's margin. Nothing is averaged.
7. **`head_time = closing` is reported only,** as the cost of the strict G1 timing. It is never adopted, because it fails V6* at "off".
8. **Across families:** on the baseline-representable slice (D172, no keep, `partner_drain` unset, the shared ℓ draw scored unclipped), against the harness's GRU, Mamba-2, Gated DeltaNet, TXL and WST. Restrictive settings are compared within the family only.

### 5.5 Logs (every 1,000 steps; decide nothing)
- A − A₀ per row group, against each slot's touch rate (1/τ) (CCEF1 S2);
- the mean of the bracket per key-support bin;
- μ per row group, with its sign;
- **A's response to Z beyond the stream's 99th percentile at each level, with its sign** (CCEF3 S1: the G5 column's data);
- the correlation of a touched association's A with how long its next deviation persisted;
- the clamp share; OU lifetimes against S₀;
- τ's distribution per bin, and after gaps;
- coverage and PIT per bin;
- P⁺k against Vk per bin;
- slot usage;
- the floor's binding share under each `keep_vs_floor` value;
- dA on kept entries under `unchanged` (must be 0).

---

## 6. Comparison with existing operations

| Operation | What it shares | What EG4 can represent or learn that it cannot, or why EG4 is not just it |
|---|---|---|
| **Softmax attention** | a content-selected read; a cache of past items | Attention keeps items and has no notion of how fast an item should change or how long since it was informed. EG4's ring is a 64-s cache used for **when each association was last informed** and for each moment's own weights. The memory is a fixed P × K map. EG4 cannot recall one moment exactly |
| **Linear attention, DeltaNet, Gated DeltaNet** | a gated correcting write into a matrix | GDN's gain is one scalar per head and step from the present input, the same for every row. **EG4's gain is a P × K matrix that is state (A) times each association's own interval (τ) and share**, so two associations under the same key learn at different rates according to their own histories. One GDN layer cannot feed a stored matrix back into β entry by entry. VOL-off is the slot-form, per-entry-gain relative of GDN-γ |
| **S4, Mamba** | elapsed-time steps; a selective Δ | Mamba's Δ is a function of the present input per channel. EG4's timescale per association (e^A/2S₀) is accumulated from its lived surprises, persists across gaps, and also sets its gain and spread. Its step interval τ is the association's own, not the sequence's |
| **Fast weights; differentiable plasticity; Backpropamine** | a plastic matrix with a learned plasticity and a network-controlled modulator | Their α_ij are fixed within a life, and their Hebbian term is a correlation with a clip. EG4's plasticity per association is lived state, rewritten by a precision-weighted volatility error with a learned signed modulator |
| **LSTM, GRU** | gates that read state | O(C) numbers and no binding of context to future. EG4 holds P × K bindings, each with its own lived rate |
| **NTM, DNC, memory networks** | content addressing over slots | DNC's usage decides allocation. EG4's ring statistic (τ) is a usage-like quantity, but it sets each association's **gain**, not where to write |
| **Kalman filters; KDN; Gated KalmaNet / KLA** | a precision-weighted correcting write | Their process noise is constant or from the input, and the interval is the step. EG4's process noise is per-association state learned by the HGF step, and its interval is each association's own. No variance is stored: the steady state at (A, τ) replaces it |
| **HGF; volatile Kalman filter** (Mathys 2011, 2014; Piray and Daw 2020) | the volatility level and its precision-weighted error | **Line (2) is the HGF's level-3 mean step at the steady state** (eq. 30 with eqs. 32 and 34, V8). EG4 differs in four ways: its coupling is a signed, context-decided head trained end to end instead of a fitted constant; 116,480 coupled associations share one encoder; keys decide which associations a moment informs; σ₃ is not a state. MOD-const with `mod_sign = positive` is the HGF-like nesting |
| **IDBD; Adam, RMSprop** (from memory) | per-parameter adaptive rates | IDBD adapts log rates by a meta-gradient with a trace state. Adam normalises by running gradient moments, an outer optimiser over parameters. EG4 adapts each association's rate **inside the forward pass**, by a calibrated volatility error, and BPTT trains its modulator |
| **Latent cause models (EF4)** | answers to a contradiction | EF4 files apart (overlay). EG4 revises in place, at a rate the association has learned it needs |

**Against EF1's certainty setting (how sure) at equal state:**
- EF1-C/slot counts confirmations, so it has a transient after a birth. Its gain falls as 1/n, and a confirmed association is slow to follow a real change.
- EG4 has no count. Its gain settles where surprises match their predicted spread. A sustained shift raises A, so the shift is absorbed faster and the association stays easier to rewrite afterwards.
- **EG4 now also reopens an association after it goes uninformed** (τ), which EF5 could not and EF1-C does only through its forgetting toward Λ₀.
- They do not join within three lines (M, Λ, A and the read are four assignments).

---

## 7. G1–G5 applied (CCEF3)

**G1, "off" means no learned quantity reads the written moment's own size.**
- **A sharper reading than EF5's.** EF5 took its heads from c_{t−1} at **closing**. For a bin whose window spans more than one frame, c_{t−1} has read the window's latest frames through x (the present features and the innovation), and those frames are part of the moment's own target. EF5's V6 perturbed only the precomputed Y, not the input stream, so it could not see this.
- **Here every weight on moment i** (key K, interval τ, ω, μ, u) **is decided at t_i and read from its ring record.** V6* perturbs the stream after t_i.
- Bin 0 (one frame) was already clean. Far bins now are too.
- The arm `head_time = closing` measures what the strict timing costs, and is never adopted.
- **The state (Ā, M̄) at closing has been written by the same moment's nearer bins.** That is the operation's law, not a learned per-moment weight, and it appears in the G5 column, as EF1-C's certainty does.

**G2, a content-selecting gate's neutral value at "off".** EG4 has no content-selecting gate. Keys select by the context at t_i, before the future. **Not applicable, stated.**

**G3, no "keep never with dilute".** EF3 §3.2's joint rule is adopted:
- keep is drawn independently of ℓ;
- a moment crossing the keep criterion is written at the keep gain with its unclipped content;
- below it, H_ℓ dilutes and the data clip applies.

**G4, one keep code.** v5's codes:
- level {low, mid, high} = the stream's running {99th, 99.9th, 99.99th} percentile of the chosen criterion statistic;
- budget {small, mid, large} = n ∈ {10, 30, 100} (EF1's values);
- `keep_criterion` ∈ {common, own};
- `keep.decay` ∈ {ages, exempt}.

**G5, size and persistence, stated for every level.** "What 'off' leaves to the operation" in EG4:

| Level | A larger moment's effect on its own persistence |
|---|---|
| **off** | Its Z² (or log1p Z²) enters A with weight μκ². **The direction is learned, per row group and context (signed μ):** where μ > 0 it makes its association more changeable (its content forgotten and rewritten faster); where μ < 0, stiffer (its content lasts longer). No direction is set by hand. The logged response beyond the 99th percentile shows which the data chose |
| learned | as off, with ς = (ν + 1)/(ν + Z²) on the content gain and on Z |
| dilute ℓ | the evidence is capped at ℓ² (or log1p ℓ²), so the coupling is bounded in either direction. A singular moment's content can then last longer or shorter than at "off", **according to the learned sign** |
| keep (crossing) | override: content at the gain of n repeats; A lowered by log n (`lower`) or unchanged with dA = 0 (`unchanged`). Under `exempt`, held, as EF1's hold |

**EF5's lean toward diluting at "off" (CCEF3 S1) is removed by construction:** the sign is no longer set by the parametrisation. What remains is the data's answer, which the harness table shows beside the switch.

---

## 8. Configurations the operator chooses (nothing decided; every one trained where it can be)

| Row | What it sets in EG4 | Training |
|---|---|---|
| `innovation_bound` (singular evening, dilute side) | ς with override semantics. `off`: ς ≡ 1, and no weight on the moment reads its future (G1, V6*). `learned`: Student-t, ν per row group. Dilute ℓ: H_ℓ in (1), (ςZ)² ≤ ℓ² in (2), ω_min = ℓ⁻². The reference of z is her own forecast in that association, normalised by the spread its changeability and interval predict | harness's draw at equal shares; every level scored side by side |
| `keep_singular` (keep side) | v5's codes (§7 G3, G4): level, budget n ∈ {10, 30, 100}, criterion, `keep.decay`. Gain 1 − (1 − κ)^n on touched entries, unclipped target. `ages`: kept content relaxes at its association's OU rate. `exempt`: the touched entries enter EF1's held set (hold.py as EG1 gives it) | harness's draw after the curriculum |
| **`keep_changeability`** (sub-row of keep; CCEF3 m1 wording) | **`lower`**: the kept entry's changeability drops by log n (drift variance ÷ n, so its content lasts about n times longer under (1)). **`unchanged`**: dA = 0 exactly on the kept entry. The moment's own Z² does not enter A there, so it cannot undo the keep. **Neither is chosen** | drawn ½ each when keep is drawn (+1 bit in u) |
| **Keep criterion** | `common`: the harness's z̄² through the shared decoder. `own`: \|Z\| of this file, her surprise in that association against the spread its changeability and interval predict. The same surprise is less singular in an association that has proved changeable, or that has gone long uninformed | ½ each |
| **Permanence floor** (one row, the harness's name; EF5's `volatility_bounds` maps to it) | A_min caps how permanent any content can become: lifetime ≤ 2S₀e^{−A_min}. A_max caps how plastic. **"none" is a value** | A_min ∈ {none, 1 h, 10 min} at equal shares; A_max none in training (live only) |
| **`keep_vs_floor`** (CCEF3 m2; no default) | **`floor_first`:** the floor clamps the state after keep, so kept content cannot outlast the floor's lifetime, and held entries relax at least at the floor's rate. **`keep_first`:** the floor bounds only ordinary writes; keep's −log n and held entries are exempt, so kept content may outlast the floor. **Neither is chosen** | drawn ½ each when both a floor and a keep are drawn (+1 bit in u); otherwise inert |
| `keep_vs_drain` | whether `partner_drain` reaches held entries and kept changeability; no default | live only (the drain is not drawn) |
| `self_write` | the factor on her rows, in m (both lines) | {0, ½, 1} per v6's shares |
| `k4_write` per group (face, head, voice, words) | his groups' factor in m: whether his features write content and changeability; at 0 they still condition c | per v6's shares |
| **K4 readings** | written through EF1's c_w. **(i):** the per-moment weights (ω, μ, u) come from c_w at t_i and are stored in the record; keys, τ and the rates (OU rate is state; r_A static) from c. **(ii-a)/(ii-b):** (i) plus the write keys ℓ_w, and τ computed from write keys. **(iii):** every write quantity from c_w, τ included; its target half cannot be met on recorded data (her rows' targets carry what his face moved), so EG1's two labelled forms are used, neither chosen. "(i), rates masked" is labelled as the broader variant | the K4 phase, streams born in it (F4) |
| **K4's word clause** | **This operation credits no act**, so both readings on record (w-L, w-V) are met with his words at full weight, `k4_write[words] = 1`. `k4_write[words] = 0`, `k4_words_input = off` and `w_other_words = 0` are **broader settings, labelled as broader** | inside the K4 phase |
| `need_acts_stored` (ϑ_N) | `lived`'s source for her rows; **no effect here (no generator of her own acts)** | n/a |
| `absence_clock` (`own.time`) | the Δt the OU step and Ā's relaxation see on gap steps, **and the gap's length in τ**, so how strongly associations reopen after an absence. Raw, warped or stopped; "stopped" reopens nothing | raw; a zero gap trains "stopped" |
| `partner_drain` (`mourn.drains`) | an extra decay e^{−dΔt} on gap steps of the object named by `partner_maps`. **One map:** M − W₀ on the other-person rows (which also hold what his seat wrote about her; stated). **Per partner:** (M, A) per partner over shared (W₀, A₀, S₀), his alone. Sub-row **`drain_changeability`**: **"yes"** (A − A₀ there also drained) is labelled **the record's neutral scope** (CCI3: "every memory and coefficient specific to him"); **"no"** is labelled **narrower** (it keeps how changeable he proved while forgetting what he did). Neither is chosen | not drawn |
| `partner_maps` | one map, or per partner | identical on Seamless |
| `map_rebuild` | rewrite (M, A) under new weights by replaying the stored feature stream | n/a |
| **Erasing or overlaying** | **Erase side:** every later contradiction revises the association in place, at a gain set by its changeability and the time since it was last informed. **Overlay side:** held entries under `keep.decay = exempt` (the old content stays, and contradicting writes do not reach it). No other copy survives a revision | — |
| `seek.forecast` / L27 | not used. The structural guard V14 keeps "off" true by construction | — |
| Switches with no place | `ache.ages`, `detach`, `letgo.*`, `hostile.binds`, `protest.valued`, L25, `omission.stings`, `attn.feeds`, `disclose.valued`, `bond.any`, guests' templates, `send_snippets`, K9/Q36, `cause_birth`: **no place in EG4**; listed so that nobody assumes they are wired | — |

**Harness v6 entry (EF3 §10's template, filled):**
- `innovation_bound`: as above. No fixed bound that "off" must reach. log1p is a form of the error, the same at every level.
- `keep_singular`: as above. Accumulated (non-singular) content is not keepable except through hold's state criterion (EG1's).
- `keep_vs_drain`: as above.
- Erasing or overlaying: as above.
- K4: built through c_w at the moment's time, at +1 LN + MLP pass in the phase. No births. Word clause met at 1.
- ϑ_N: no act generator.
- `own.time`: the clock reaches the OU step, Ā and τ. No computation during an absence.
- `mourn.drains`: as above.
- `seek.forecast`: none; V14.
- Nesting baseline: VOL-off, 2.0–3.5 GPU-hours per run.

**No operator switch is decided here, and no default is labelled as chosen for any of them.** The arms of §Nestings are the comparison's, not the operator's.

---

## 9. Every objection from the EF critics against EF5, and its repair

| # | Critic, item | Objection | Repair | Where it sits |
|---|---|---|---|---|
| 1 | CCEF1 count | EF5's stated 13–25 % should read 13–27 % | stated; EG4 reports its own length against EF5 in one convention (+3 %) | first statement |
| 2 | CCEF1 S1 | the volatility step drops the HGF's κ² precision weighting | κ(X)² in (2); δ₂ = κ(Z² − 1) and w₂ = κ checked against Mathys 2011 eqs. 30, 32 and 34 in the original; V8; arm `vol_weight = none` | line (2); Identities; V8; §5.2 |
| 3 | CCEF1 S2 | the gain uses the frame interval; A inflates by 1/f, so forgetting is ~64× too fast; u = 0 at init | **τ, each association's own interval, inside the gain** (exact for steady and intermittent keys, and after a gap); u starts at 0 with no bias needed; A − A₀ logged against touch rate; `forget = free` decisive | line (1); objects (τ); V9; rule 4; §5.5 |
| 4 | CCEF1 m1 | the read omits the posterior variance and uses k ⊙ k weights | P⁺k added to the read and given to the decoder; mixture weights k; `slot_var` arm | line (3); Identities |
| 5 | CCEF1 m2 | E[Z²] = 1 only for one-hot keys | Z normalised by the observation's own precision πK, so it is centred for fractional keys; V3* per key-support bin | Z; V3*; alive check |
| 6 | CCEF1 EG slot | as EF1's `second = vol` | §1: modules, flags, record fields, tests | §1, §2 |
| 7 | CCEF2 S1 | under "off" one glitch drives A to the clamp, and the loss collapses μ | `vol_pe = log1p` with its centring derived (c₁ = 0.5335, efficiency 0.665 against 0.707); κ² also shrinks steps on barely informed entries; rule 5 adopts log1p if the squared form fails alive; V10 | line (2) arm; Identities; rule 5 |
| 8 | CCEF2 minor 1 | memory 15–20 GB eager; long run not booked | compiled or checkpoint every 10; the L = 1,200 pair booked (4–7 h) | §3; §5.3 |
| 9 | CCEF2 minor 2 | keep "never with dilute", absolute κ_keep, u layout; K4 phase not booked | v5's codes and joint rule; harness u + 2 bits; K4 phase booked (+1–3 h) | §7 G3–G4; §8; §5.3 |
| 10 | CCEF2 minor 3 | the decisive comparison may be carried by the read alone | `read = none` decisive for the gain claim (rule 3) | rule 3; §4.3 |
| 11 | CCEF2 minor 4 | the ring becomes EF1's blocks | EF1's fixed blocks, with three record fields added | §1 |
| 12 | CCEF2 F1 | τ_max 30 s against 60 s | τ_max = 60 s; the 60–120-s band reported | §4.2 |
| 13 | CCEF2 F2 | epochs | 1 epoch with the trigger | §4.2 |
| 14 | CCEF2 F3 | far-bin keys get no filing gradient at decimation 1; the same for EF5's eligibility | EG1's `key_regrad = head`, extended to the heads (records store c) | §1 |
| 15 | CCEF2 F4, F5 | K4 phase mid-life; sub-batching | strict readings only for streams born in the phase; c_w per stream with `where` | §5.1 |
| 16 | CCEF2 budget | K4 phase and long run omitted | both booked; ≈ 28–50, central ≈ 38 | §5.3 |
| 17 | CCEF3 S1 | μ ≥ 0 fixes the direction of metaplasticity by hand; at "off" it leans toward diluting | **signed μ by default** (s_g tanh, initialised at 0); `mod_sign = positive` an arm that replaces it only by the margin; the sign logged per row group; G5 column | objects (μ); rule 5; §7 G5; §5.5 |
| 18 | CCEF3 m1 | "unchanged" must mean dA = 0 | worded and tested: dA = 0 exactly on kept entries | §8; V13 |
| 19 | CCEF3 m2 | the floor overrides keep | `keep_vs_floor` ∈ {floor_first, keep_first}, no default, drawn when both act | line (2) floor; §8; V13 |
| 20 | CCEF3 m3 | `drain_changeability` labels | "yes" is the record's neutral scope; "no" is narrower; neither chosen | §8 |
| 21 | CCEF3 m4 | "never with dilute"; κ_keep in SD | v5's joint rule and percentile codes | §7 G3, G4 |
| 22 | CCEF3 m5 | κ(x) a fixed Riccati law with only a same-asymptote arm | `gain_map = learned`: sigmoid(a_g log x + b_g) per row group | objects; §5.2 |
| 23 | CCEF3 G1 | "off" must hold for every per-moment weight | sharpened: weights decided at the moment's own time and stored in its record; V6* perturbs the stream, not only Y | §7 G1; V6* |
| 24 | CCEF3 G5 | EF5's inversion beside the switch | the G5 column stated per level, with the learned sign | §7 G5 |
| 25 | CCEF3 §7.5 (shared) | `seek.forecast` held "off" only by promise | V14 structural guard | V14; §8 |
| 26 | EF5's own O2 (sharpened by S2) | no reopening after a long unobserved stretch | partly repaired by τ, within the ring's span and across any gap; beyond the span without a gap, still capped (§13) | Identities; §13 |

---

## 10. Ablation predictions (Principle 5; written before training)

| Removed or changed | Predicted change |
|---|---|
| VOL-off (A ≡ A₀) | 2–30-s L_pred on later interactions rises most in contexts whose lived futures shifted partway through a session; calibration per association worsens |
| MOD-const | changeability rises after noisy stretches as much as after real shifts; L_pred worse right after noisy stretches; ω takes up more |
| `mod_sign = positive` | equal where the learned μ is positive everywhere. Worse where μ learned negative values (rows whose large surprises predicted a return to baseline) |
| `vol_weight = none` | A noisier on sparsely keyed slots and far bins; calibration worse there; clamp share higher at "off" |
| `vol_pe = log1p` | about equal on average (−6 % per-step efficiency); fewer clamp hits and no μ collapse at "off" |
| `obs_interval = frame` | A − A₀ inflated on rarely touched slots, correlated with 1/touch rate; carry across gaps worse for those associations (forgetting too fast) |
| `head_time = closing` | slightly better L_pred on bins 1–2 (the heads read part of the window); fails V6* |
| `read = none` | coverage lost; L_pred about equal if the gain route carries A's value, worse if A's value was its spread |
| `forget = free` | carry gain across gaps no longer differs between associations with low and high A |
| P⁺ removed from the read | coverage worse in the first seconds after a slot is newly used or reopened |
| `keep_singular` (mid, 30) forced at test, `lower` against `unchanged` | `lower` holds a kept moment's forecast longer across gaps; `unchanged` lets a changeable association drift back sooner |
| permanence floor forced at test | after long chained streams, associations that settled stiff drift back; L_pred on sessions after a shift worsens |
| `absence_clock` stopped at test | after long gaps, the first observations rewrite less; L_pred on the first minute after a gap changes in the direction the gap statistics favour |
| K = 8 | the changeability contrast between associations is lost on diverse sessions |

---

## 11. Ingredients (cited to the X-files) and what was left out

| Ingredient | X-file (reports) | Where in EG4 |
|---|---|---|
| Matrix fast-weight state | X3 A3 (R79, R80, R95); X1 U1 | M |
| Values filled in by what followed; an event-gated retroactive write with an eligibility trace as key | X1 S8 (R22–R31); X2 I9 (R35, R39) | the ring, carrying each moment's key, weights and interval until its windows close |
| Write by innovation | X3 B1 (R123–R125) | Y − M̄ |
| Evidence tempered by responsibility | X3 B2 (R77, R78, R85) | πK as the precision of each association's observation, inside κ |
| Drift volatility on evidence; two clocks per item | X3 B5 (R78 CB2; R79 CC1; CCC1's objection) | A; the modulator trained by BPTT on outcomes |
| Learned forgetting hazards per slot, log-spaced | X3 B5 (R77, R81) | the OU rate, log-spaced at birth |
| Elapsed-time step; a gap is one step | X3 B7 | the OU step, Ā, and τ across gaps |
| Presence as missing data | X3 B8 | m in π |
| Memory carrying its own uncertainty; Q > 0 as a floor | X1 U10 (R23–R30, CF4) | process noise as lived state; P⁺ in the read; the permanence floor |
| Bounded-influence weight | X3 B11 (R88, R89) | ς |
| Low-dimensional modulation of the operation's own learning rates | X1 R4 (R22, R25, R27) | u, μ |
| Gains from broadcast modulators through a receptor matrix | X3 D5 (R94 CR3, R95 CS6) | μ and u heads per row group and slot |
| State-dependent timescale | kin to X1 U6, X2 I13 | A sets each association's timescale |
| Births at zero weight | kin to X3 B13 | (W₀, A₀) |
| One law for both people | X3 A8 | one map in seat order |
| Population prior plus a per-pair fast part | X2 I5; X3 D4 | (W₀, A₀, S₀) against (M − W₀, A − A₀) |
| Multi-horizon likelihood; contrast; bottleneck | X3 D1–D3 | the harness loss |
| Need keys a read, never shifts a mean | X3 D6 | G_need in q only |
| Affect as reads of the operation | X3 C4 | §12, evaluation only |

**From outside the X-files:**
- read in the original this round: the HGF's level-3 step (Mathys 2011, eqs. 27–34);
- as EF5 read them: Mathys 2014; Behrens 2007; Yu and Dayan 2005; Piray and Daw 2020, 2021; Gerstner 2018; Backpropamine;
- from memory: the local-level steady-state gain (Harvey 1989); IDBD (Sutton 1992).

**New here** (beyond EF5):
- the HGF's precision weighting κ² inside a keyed, trained memory;
- **each association's own observation interval read from the late-write ring's key mass,** which gives the exact gain at intermittent or fractional observation and reopens associations after an absence in proportion to their changeability;
- a signed, context-decided third factor taken at the moment's own time;
- a centred log1p volatility error.

**Left out, deliberately:**
- **σ₃, the volatility's own uncertainty** (Mathys eq. 29): a fourth state. μ stands in.
- **The transient variance** (EF1-C's certainty): a fourth assignment. The join with EF1-C is refused at three lines.
- **A per-association timestamp of last observation** (exact τ beyond the ring's span without a gap): a fourth state.
- **A stochasticity state** (Piray and Daw's second latent): ω is a head.
- **The delta write form** (per-entry gains break the no-reflection bound) and the store with `second = vol` (no rule for replayed volatility evidence).
- **A lag-one innovation term** (EF5's reason: overlapping far-bin windows).

---

## 12. What of the state could reach Claude (named, nothing decided)

- Ā at her present key: how changeable she has found what she now expects, per row group;
- u: how plastic she is now;
- μκ²·(bracket) at the present writes: how far the present runs beyond what she expected to be possible, as a read, not a named variable;
- P⁺k and Vk: how unsettled and how changeable her present forecast is;
- τ at the present key: how long what she now expects has gone uninformed;
- the living share ‖(M − W₀)k‖ and ‖(A − A₀)k‖.

They drive nothing inside the operation. Whether any is offered to the coupling is the operator's (`send_snippets`, K9, Q36), not decided here. **No numbers or words are proposed for Claude's prompt, and no fixed text for Claude is proposed.**

---

## 13. Relations, joins, and what is left open

**Relations and joins:**
- **EF1 / EG1:** EG4 is `second = vol`. It needs `second/vol.py`, three ring fields, `ring.interval`, and V1–V14.
- **EG3 (EF6 deepened), CCEF1's join 5:** line (2) applies to any per-entry correcting write. On a TD map, the bracket's Z would be the TD error normalised by (1 − γ²)V (CCEF1 EF6-S1), and τ the bootstrap's own interval. It is still three lines (M, A, read). Named as EG3's arm, not written here.
- **EF4 / EG2:** the overlay complement. EF4 with EG4 is refused (M, A, births and the read).
- **EF2 / EG5:** coverage on a delta form with changeability is refused (the bound is lost).

**Left open (my own objections, each with its repair or its honest limit):**
- **O1. Change against noise is still confounded within one association's history.** The heads split them by context. Repair: the logged correlation of A with later persistence. If A does not track persistence at the gate, the design is scored as VOL-off.
- **O2. τ is exact only within the ring's span (64 s) or across a gap inside it.** An association untouched for ten minutes without a gap is treated as untouched for 64 s, so it reopens less than a full filter would. Repair within three lines: none that adds no state. A timestamp per association would be a fourth state, refused. Logged as τ hitting the cap.
- **O3. The gradient floor on the key share** makes the write's key gradient approximate near vanishing shares. Repair: `key_grad = linear` at phase 0. If it differs beyond seed spread, EF5's form is used for the key gradient only.
- **O4. The ring grows 3.3×** (427 numbers per record per seat). Repair if memory binds: store only the row-group heads and recompute u's slot part from c, or use `key_regrad = head` (c only). The cost is under 2 % of the step.
- **O5. Whether log1p at "off" is a "form" or a bound on one moment** is a ruling for CCEG3. My reading:
  - it is a form, because it is unbounded, the same at every level, and never touches content;
  - if ruled a bound, rule 5 confines it to non-"off" levels, and "off" uses the squared form only.
- **O6. The interval reopens associations after an absence.** This is the filter's own consequence, routed through the operator's `absence_clock`, and it sits beside `own.time` as a placement fact. It decides nothing.

---

No experiments, training or simulations were run for this file. No operator switch is decided, and no fixed text for Claude is proposed.
