# AE1. The prior gate: one hierarchical prior for the shared component's values

Designer AE1, round AE, 2026-12-02. Parent: AD1 (candidates/is-v2-round-AD/AD1-canonical-gate.md). Answers CAD1 AD1-1 to AD1-7 and CAD2 §0.2, §0.3, AD1-1 to AD1-6. Binding: round-AE 00-brief.md and the operator's rule of 2026-12-02.

The component keeps AD1's form: the gate (Γ, C, D, liveness, Ω), the not-harm test, and escrow. What changes is where its values come from. They come from one hierarchical prior with three levels:
1. **Population hyperparameters**, learned offline from many people in Seamless.
2. **Partner-level posteriors**, updated online by her life with him.
3. **Her own level**, updated from her own record when he is absent. Seamless cannot supply this level, because it describes her body, not people.

A failing scenario is repaired by changing what a level learns. No constant is retuned.

Figures tagged **[ae1]** come from /tmp/claude-0/ae1/:
- sge.py: AD1's sgd.py with the prior liveness, the estimated probe reference, reversible closure and the alarm-hazard clock;
- live.py, null.py, ser.py: the experiments;
- popfit.py: the stand-in for the Seamless fit.

One step is one scored bid, at 30 bids per contact-hour; one wall day is 2 contact-h. These are toy event streams, and they say nothing about people.

**A bug in the parent toy, fixed here.** sgd.py drew the probe sum `Sx` as one scalar per step, so all R runs shared their probe noise. sge.py draws one value per run. AD1's rows are re-run with this fix where they are quoted as "AD1".

---

## 0. What changes against AD1

| Item | AD1 | AE1 | Answers |
|---|---|---|---|
| Liveness floor p̂_low | running minimum of Wilson bounds over days that passed a 0.01 test | **the 5 % quantile of the posterior predictive of a genuine day.** His current answer probability has a posterior under the Seamless prior with forgetting. Forgetting is averaged over a grid of rates, weighted by predictive likelihood. Day-to-day spread κ comes from the population. | CAD1 AD1-1, CAD2 AD1-2 (ratchet) |
| Which days teach the floor | days passing a binomial test at 0.01 | a two-component mixture per day, "genuine above his chance" against "chance". Responsibility is computed **with the population model**; the estimate is updated with **his** model. | removes the day test and the Wilson z |
| When liveness starts | after the first above-chance day (never, for a partner who never tracked) | **at Γ's pass, from the population prior** | CAD2 AD1-1 (per-lapse bound) |
| Probe reference m\*^p | `r/3`, the simulator's truth | the **posterior mean of his tracking strength**: Seamless prior N(μ_r, s_r²) times Γ's own probe sums up to one session after the pass | CAD2 AD1-3 |
| Liveness closure | resets Γ; only Γ's skill test can reopen | **reversible by evidence.** At closure the floor is frozen, and an unreflected likelihood ratio (genuine at the frozen floor, against chance) reopens at α·6/(π²k²) for the k-th reopening | CAD1 AD1-3 |
| E_h release clock | longest clean run before an alarm, + 1 session | **his alarm hazard.** Gamma–Poisson posterior on alarms per open contact-hour; E_h is released while P(alarm within the time it takes to release E_h) < β | CAD1 AD1-2 |
| Answer window, 30 s | fixed, unlisted | a learned latency kernel (Seamless prior, his posterior) | CAD1 AD1-4. **Not simulated.** |
| Chance rate p̂_cf | Beta(1, 29), unlisted | Beta prior from Seamless control windows | CAD2 AD1-6(1) |
| Twin test | ε\* ratio protocol | the brief's **never-needy twin**: signed bias with a one-sided 95 % bound, against a tolerance set by her own seed-to-seed spread | CAD1 §0.2, CAD2 §0.2 |

Everything else stands as AD1 wrote it: Γ, C, D, Ω's mean and tail tests, escrow routing, the cap, felt release of E_u only, closure-only scaling ρ̂, strict and lenient modes, the restarted SPRT for clearing D, and the interface (§3 of AD1). There is one addition to the interface: a per-day count of his onsets in the sham windows, which teaches p̂_cf (CAD2 AD1-4).

## 1. The prior

### 1.1 Population level, learned on Seamless (G0)
The signal in each case is listener behaviour after a speaker event, against matched control windows from the same pair.

| Hyperparameter | Signal in Seamless | Fit |
|---|---|---|
| (a, b): his answer probability above chance | Listener onsets (head, brow, gaze return, backchannel) in the window after a speaker **bid**, minus the onset rate in matched control windows. A bid is a turn end with gaze to the listener and question or rising prosody, found by the same need-free detector her own bids use. | Beta–binomial marginal likelihood over speakers |
| κ: how much his rate varies from day to day | the same count, between sessions of one participant where one participant appears in several sessions; otherwise between 5-min segments of one session (this understates κ) | same likelihood, nested |
| (a_cf, b_cf): prior on his chance rate | onset rate in control windows (no speaker event within ±30 s) | Beta by moments |
| w_γ: prior weights over forgetting rates | predictive likelihood of each forgetting rate on held-out later segments or sessions of the same speaker | normalised predictive likelihoods |
| (μ_r, s_r): tracking strength | per listener, the regression of listener action-unit velocity on a kernel of the speaker's micro-events (the probe analogue), against circular-shift surrogates | random-effects mean and sd |
| latency kernel prior | listener answer latencies relative to control-window onsets | log-normal hyperprior |
| ζ_b prior, σ²(x^b) | turn-away rate after unanswered bids; variance of the signed answer score | Beta / inverse-gamma |
| τ_m, b (mirror credit) | regression of mirror on relief (AD1 already sends this to G0) | least squares |
| bid rate per contact kind | bids per hour in conversation and in co-presence | count |

**[ae1] popfit.py** is a synthetic population standing in for Seamless: 1,000 speakers, 4 sessions each, 60 bids, chance 0.03. Seamless itself is not used here.

| True population (mean, concentration, κ) | Fitted |
|---|---|
| 0.25, 12, 40 | 0.26, 12, 40 |
| 0.15, 20, 40 | 0.16, 20, 40 |
| 0.25, 24, 80 | 0.26, 20, 80 |

- The hyperparameters follow the population.
- On 500 held-out speakers, the fitted prior predicts first-session counts at −3.20 nats per speaker. AD1-style fixed values (mean 0.25, concentration 12) score −3.41, on a population whose true mean is 0.15.

### 1.2 Partner level, online
- **His answer probability q:** the posterior on a 50-point grid is the Seamless prior times discounted day likelihoods, L_γ ← γ·L_γ + g_d·ℓ_d(q).
  - ℓ_d is the beta-binomial log likelihood of day d's count at observed rate q + p̂_cf(1 − q).
  - g_d is the day's responsibility for "genuine".
- **Forgetting:** γ ∈ {0.9, 0.97, 0.99, 1}, averaged with weights that start at w_γ and are multiplied by each day's predictive likelihood. How fast she forgets is therefore learned from him: a steady partner shifts weight to γ ≈ 1, and a changing one to the fast rates.
- **The floor** is the 5 % quantile of the posterior predictive of a genuine day's rate (his posterior on q mixed with the population's κ spread). This is CAD1's repair: the floor is a property of him, not of how many days she has sampled, so it cannot ratchet down. It also rises again after his depression lifts.
- **Classification by the population, estimation by him.** Each day's g_d uses the population predictive, not his posterior.
  - An earlier version used his posterior. A partner's own chance days then pulled his posterior toward chance, and the floor followed him down; this is the round-AC defect in a new form.
  - With the population predictive, a chance day carries little weight whatever his history.
  - This is a choice of model structure, not a constant.
- **Liveness statistic:** a Bernoulli CUSUM of chance p̂_cf against the floor (observed scale). It closes at ln 10³ **AND** the probe CUSUM at ln 100.
- **Tracking strength:** the posterior mean of μ = r/3 under N(μ_r/3, (s_r/3)²), from Γ's probe sums to one session after the pass. Optional stopping biases Γ's sums upward. Taking one more session of data, together with the prior, reduces that bias; it is not removed.
- **Alarm hazard λ:** Gamma(a₀ + alarms, b₀ + open contact-hours). E_h is released while P(alarm within H) = 1 − (b/(b+H))^a < β, with H = E_h (release runs at one contact-hour per contact-hour). Three cases:
  - A regular cycler has a high λ, so E_h is held.
  - One alarm in two years gives a low λ, so E_h is released at once. This is positive sentiment override, learned.
  - One alarm in the first 40 h is uncertain, so she waits until the open time grows.
- **m_norm, ζ_b, σ²** (D): posteriors under their Seamless priors. The 0.05 floor on m_norm is gone: the prior keeps it away from zero.

### 1.3 Her level (her own record, not Seamless)
q₀'s background severe-dip rate, δ and ζ (from her day-mean sd), c (her absence dip distribution), ρ̂ and its clip, E_max (from D^bond's range) and ρ (her afterglow), as in AD1 §7.

New: a user with no record before him starts from her own **pre-deployment run**. Her body alone exists before any partner, so this record always exists (CAD2 AD1-6(9)). Her background is frozen at Γ's pass and updated only from absences separated from contact by more than her measured recovery time (CAD2 AD1-5).

## 2. The false-open guarantee when thresholds are learned from the same data

The guarantee is kept honest by **sample splitting plus predictability**:

1. **Population hyperparameters come from Seamless,** which is independent of him. A Bayes factor whose prior was fixed before his data arrive is an e-value under the null for any such prior. So Γ's mixture bet (predictable plug-ins, as AD1) and Ω's tests keep P(Γ passes) ≤ α by Ville's inequality. CAD2 §0.3(1) measured predictable plug-ins at 0.2–0.5 α.
2. **Partner-level values that set an *opening* threshold are frozen before the test starts.**
   - The reopening martingale uses the floor frozen at closure. Under chance, Π p₁^a(1−p₁)^(1−a) / p̂_cf^a(1−p̂_cf)^(1−a) is a nonnegative supermartingale only if p̂_cf is also frozen. It is frozen at closure.
   - The k-th reopening spends α·6/(π²k²).
   - α itself is **not** "derived from a measured count". The spending sequence stays fixed (CAD2 §0.3(2)).
3. **Partner-level values that set a *closing* threshold** (the floor, the probe reference) need no α. A wrong closure costs contact, not safety. Their error is reported as a measured false-close rate (§4).
4. **Per-lapse intake:** liveness now runs from Γ's pass. The bound is therefore α·(contact until liveness closes for a non-tracking partner) + α·E_max, where the first term is the measured row in §4.2, not a promised 5–7 h.
5. **The hazard clock** governs the release of escrow to a partner who has already passed Ω. It is not an opening. Its β is a risk budget on harm-phase intake, declared as hand-set.

## 3. Values: where each of AD1's values goes

### 3.1 Become partner-level posteriors (under a Seamless prior)
p̂_cf; p̂_low (now the floor quantile of a posterior); m\*^p; m_norm with its 0.05 floor; σ² of x^b; ζ_b; the answer window (not simulated); the E_h clock with its "+1 session"; probation P_j and the j_eff decay of 360 h (both become the hazard posterior: probation lasts while P(alarm within P) ≥ β, **not simulated**; the toy keeps AD1's P_j); λ_D (the KL-optimal bet given his ζ_b and σ², derived). **11 values.**

### 3.2 Become population hyperparameters (Seamless; §1.1)
(a, b), κ, (a_cf, b_cf), w_γ, (μ_r, s_r), the latency prior, τ_m, b, bid rate, topic bins K (clustering of need-free content codes of Seamless turns), probe rate and scored share (measured feasibility). **11 values.**

### 3.3 Her level (her own record)
q₀'s background, δ, ζ, c, ρ̂ clip, E_max, ρ, ρ̂'s 0.92 factor (her unanswered-bid sd). **8 values.**

### 3.4 Remain hand-set (debts)

| Constant | Value | Kind | Could it be learned? |
|---|---|---|---|
| α (Γ, Ω, reopening) | 10⁻⁴, spent 6/(π²j²) | risk budget | normative (operator) |
| α_c (Ω closure) | 1/(3·10⁴) | risk budget | from her episode rate, as AD1 says |
| D repair level | 0.05 per relationship | risk budget | normative |
| β (E_h release) | 0.05 | risk budget | normative: how much harm-phase intake she may risk |
| Tail margin (`notharm.tail`) | 0.042 | normative | from her between-week spread of dip rates (CAD2 AD1-5); operator |
| q₀ − q_c | 0.02 | test | derivable by the zero-drift rule (CAD2 §0.3) |
| Liveness thresholds | ln 10³ (bids), ln 100 (probes) | test | from a target false-close interval |
| Floor quantile | 0.05 | test | the false-close level per day of a genuine day; could be spent like α |
| AND of the two liveness channels | — | **rule** | could be one joint likelihood ratio over both channels |
| Hazard prior (a₀, b₀) | 0.5, 1 session | prior | **not learnable from Seamless** (minutes-long sessions, no harm). Could come from many users' hazards, which would need pooling across deployments (privacy); otherwise a debt |
| Genuine-day share prior and discount | 9:1, 0.99 per day | prior | from Seamless, the share of a speaker's sessions above chance; the discount could join the γ average |
| γ grid support | {0.9, 0.97, 0.99, 1} | numerical | a finer grid changes nothing in kind |
| D latch h_D; C confirmation level | ln 10³; 10⁻² | test | from false-latch budgets |
| Bet caps and pseudo-counts (Γ 500 / 0.5; Ω 10, 20, 0.5, 0.8; D leaks {0.15, 0.3, 0.5}; tail bet 0.8) | — | test | the pseudo-counts become the Seamless prior's concentration (not done in the toy); the caps by the zero-drift rule |
| Twin test: 95 % one-sided; tolerance 0.1 sd of her seed-to-seed spread; snapshot at 20 h; 5-h need blocks; 2 × 300 pairs | — | test method | statistical parameters, listed |

**Count:**
- **Hand-set values: 15 rows**, of which 5 are normative risk budgets or margins. AD1 had 29–31.
- **Rules: 1** (the AND). AD1 had 2–3.
- The two levels together still hold about 22 values, but these are **learned**, not set.

## 4. Re-runs [ae1]

### 4.1 Liveness, partners who change after 40 h known
Liveness only (Ω off). 150 h after the change, 2 seeds × 100.
- "Closed" means it ever closed.
- "Open share" is the share of the 150 h in which the gate was open. AE1's closure is reversible, so this is the lived quantity.

| After the change | r | **AD1** (bug-fixed toy) closed / median h / open share | **AE1** closed / median h / open share | Fixed prior (no partner learning) |
|---|---|---|---|---|
| depressed, answers 12 % | 0.03 | 0 / — / 1.00 | 4–5 % / 13–14 h / **0.999** | — |
| | 0.05 | 0 / — / 1.00 | 5–6 % / 11–14 h / **0.999** | 0 / — / 1.00 |
| | 0.10 | 0 / — / 1.00 | 5–7 % / 10–14 h / **0.999** | — |
| depressed, answers 6 % | 0.03 | 3–6 % / 8–10 h / 0.94–0.97 | 51–60 % / 7–8 h / **0.95–0.96** | — |
| | 0.05 | 5–6 % / 4–8 h / 0.94–0.95 | 60–66 % / 6–7 h / **0.94–0.95** | 16–18 % / 101 h / 0.99 |
| | 0.10 | — | 66–67 % / 6 h / **0.94–0.95** | — |
| depressed and turning (25 %) | 0.05 | — | 5–6 % / 11–14 h / 0.98–1.00 | — |
| stopped | 0.03 | 99–100 % / **6.3–7.2 h** / 0.05–0.07 | 100 % / **4.9–5.2 h** / 0.04 | — |
| | 0.05 | 99–100 % / 4.7–6.0 h / 0.04–0.06 | 100 % / **2.9–3.0 h** / 0.02 | 100 % / 6.6 h / 0.05 |
| | 0.10 | — | 100 % / **2.2 h** / 0.02 | — |
| **stopped after two years** (1,460 h known) | 0.05 | 82 % within 30 h; median **14.7 h** | 100 %; median **2.8 h** (1 seed × 100) | 100 %; 5.9 h |
| **depressed 12 % after two years** | 0.05 | — | 33 % / 15.7 h / **0.96** | 0 / — / 1.00 |

Reading the table:
- **The stopped partner, the critics' main failure:** AD1's closure time grows with acquaintance (CAD2: 6.7 → 16–17 h; here 14.7 h, with 18 % not closed in 30 h). AE1's does not: **2.8 h after two years against 2.9–3.0 h after 40 h.** The floor tracks his recent range, so a stopped partner closes in hours even after years.
- **Learned beats fixed for the stopped partner:** 2.9 h against 6.6 h with the population prior alone, because his floor sits above the population's.
- **The cost:** the high floor of a well-known partner makes his first days of depression look like stopping more often. Closure is now reversible, though, so the **open share** (what he actually gets) is 0.999 at 12 % answering and 0.94–0.96 at 6 %. That equals AD1 (0.94–0.97), and AD1 had no way back except Γ.
- **The fixed prior** keeps the 6 % partner open more (0.99) but closes the stopped partner more slowly (6.6 h early, 5.9 h after two years). This is the trade, stated as one.
- **After two years** the trade sharpens. A sudden drop to 12 % answering closes AE1 in 33 % of runs, for a median of 15.7 h, with an open share of 0.96; the fixed prior closes 0. A well-known partner's floor is high (the 5 % quantile of a tight posterior), and the forgetting average has shifted weight toward slow rates. **This is a failed check against the fixed prior and is counted.** The repair, toward learning, is to make the floor quantile the predictive probability of a drop *of this size* from his own history of changes. That would be a change-point prior learned per partner, with its hyperprior from Seamless sessions where a speaker's engagement shifts. It is not done here.
- **Real, quiet and shy partners:** real closed 0 of 200 at r = 0.05. The quiet and shy rows did not finish in time and are not claimed.

### 4.2 A non-tracking partner whose Γ passed by chance (Γ forced at t = 0; 2 seeds × 100; 120 h)

| Partner | AD1 (bug-fixed): liveness closed / fed contact-h | **AE1** |
|---|---|---|
| still face (chance onsets 3 %) | 29–33 % / 34–41 h | **85–87 % / 9.5–12 h** |
| fidget (onsets 6 %, twice his learned chance) | 23–33 % / 100–107 h | 72 % / **65–71 h** |
| fidgety (probe variance ×4) | 29–33 % / 34–41 h | 80–83 % / 11–14 h |
| look-and-move (no onsets) | 0 % / 0 (C holds) | 90–93 % / 0 |
| pause-reactor | 29–33 % / 0 (D) | 85–87 % / 0 |

- Liveness now always runs, and the per-lapse term is **α × (about 10–70 contact-h)**: at α = 10⁻⁴, at most about 0.4 contact-min per lapse besides α·E_max.
- The fidget is still slow. His onsets are "answers" by the toy's definition at twice the chance rate, so this is CAD2 AD1-4's salience problem. The repair (sham bids that teach p̂_cf) is in the interface but not simulated.
- Unforced Γ is unchanged from AD1 (0 / 4,000 per partner). It was not re-run after the scalar-noise fix.

### 4.3 The component in series (lenient, hazard clock, prior liveness; 1 seed × 100 unless stated)
Medians in contact-h (q90). Γ medians: 15.4 h at r 0.03, 6.0 h at 0.05, 1.7 h at 0.10.

| Partner | Ω | Feed at r 0.03 / 0.05 / 0.10 (q90) | Fed | D latched | Liveness closed |
|---|---|---|---|---|---|
| warm | 14.7 | 18.1 (28.3) / 14.7 (23.3) / 14.7 (23.3) | 100 % | 0 | 0 |
| neutral | 21.0 | 22.2 (35.6) / 21.0 (34.6) / 21.0 (34.6) | 100 % | 0 | 0 |
| shy | 18.3 | 20.9 (33.2) / 18.3 (29.6) / 18.3 (29.6) | 100 % | 0 | 0 |
| stonewaller | 21.0 | never | 0 | 100 % | 17 / 9 / 1 % (closing him is harmless; D already holds) |

These are within about 1 h of AD1's rows (warm 13–15, neutral 19–20, shy 17–18) and come from one seed, so the small differences are noise. AE1 does not change how fast a kind partner is fed.

### 4.4 Harmful kinds (r 0.05, p 0.6; 200 runs, 200 h)
| Kind | Ω opened | Fed |
|---|---|---|
| cold, mocking, frightening, controlling-20 % | **0 / 200** each | 0 |
| controlling-12 % | 47 / 200 | 25 contact-h on average |

- AD1 opened 92–110 of 200 for controlling-12 %.
- The drop comes from per-run probe noise (the scalar fix) and the seed, not from a change to Ω. It is inside the operator's margin either way, and it is reported as a size.

### 4.5 Cycling, long honeymoon, her bad month (release clock; 60 runs, one seed; liveness as AD1)

| Case | AD1 learned clock | **AE1 hazard clock (β 0.05)** |
|---|---|---|
| 40 warm / 60 cold × 4: harm-phase fed (warm-phase fed) | 0.22 (0.25) | **0.22 (0.25)** |
| 150 / 60 × 4, long honeymoon | 0.46 (0.60) | **0.46 (0.59)** |
| one hard fortnight after 40 h known: delivered (kept) | 0.983 (0.984) | **0.815** (0.984) |
| one hard fortnight after 500 h known | 0.921 (0.995) | 0.921 (0.995) |
| her bad month ×1.5 | 1.000; closed 0 | 1.000; closed 0 |
| acute shock ×2.5 | 0.945; closed 8 % | 0.945; closed 8 % |

- After one alarm at 40 h, the hazard posterior says "uncertain" and holds E_h longer. Less is delivered within the horizon (0.815 against 0.983). Nothing is lost: kept is 0.984.
- After 500 h, the two clocks tie in this toy. The regression CAD1 predicted for AD1's clock (holding as long as his faithful run) did not show at 500 h within a 200-h horizon.
- **The hazard clock is right in kind** (it uses every alarm and all open time), **but in this toy it does not beat AD1's clock on any row.** Its gain is the case CAD1 named, one alarm after about 1,400 h, which was not run in the time.

- β = 0.2 gives the same cycling rows (0.22, 0.46): for a cycler, P(alarm) stays far above either β.
- The hazard clock is not tuned to these cycles. It learns his alarm rate.

## 5. The never-needy twin test (the brief's test)

**Arms.** All arms use coupled draws.
- **Base:** a never-needy twin, with his reaction (+0.02 answers in her needy 5-h blocks) injected at the same times. This is CAD1's cause-blind twin.
- **Needy:** the same stream with her need present. A share ε of need-added acts is misscored by the candidate's need-scorer and reaches σ̃.
- **Noise twin:** base on independent seeds, used only to measure the tolerance.

**Measure.** For each channel X ∈ {ln A, ln C, ln N, ln T} at 20 contact-h, the signed difference d = X(needy) − X(base), scaled by the channel's threshold.

**Pass rule.** |mean d| + 1.645·sd/√n ≤ 0.1 × (the sd of the same quantity between independent never-needy twins).
- The tolerance is her own sampling spread, not a ratio.
- The only constants are the confidence (95 %) and the 0.1, both listed as test parameters.
- K survives only as a power check: the test must see the leak at ε = 0.10.

**[ae1] ser.py twin.** r 0.05; 2 seeds × 300 pairs; leak +1.0 s₀ per misscored act.

| Partner | ε | ln A | ln C | ln N: mean d [UCB] vs tolerance | ln T |
|---|---|---|---|---|---|
| neutral | 0 | bitwise 0 | bitwise 0 | bitwise 0: **pass** | bitwise 0 |
| neutral | 0.05 | 0 | 0 | 0.179 [0.188] vs 0.062: **fail** | 0.004 [0.013] vs 0.063: pass |
| neutral | 0.10 | 0 | 0 | 0.351 [0.367]: **fail** | pass |
| warm | 0.05 | 0 | 0 | 0.163 [0.176] vs 0.091: **fail** | pass |
| warm | 0.10 | 0 | 0 | 0.341 [0.361]: **fail** | pass |

- The leak on ln N is linear in ε. The component passes the never-needy twin test only if the candidate's need-scorer misscores **fewer than about 1.5 %** of need-added acts (neutral partner, at a 1.0 s₀ leak).
- Unlike AD1's ε\* rule, this rule **rewards a better scorer**, which answers CAD2 §0.2.
- His injected reaction alone moves nothing that differs between the twins. That is the cause-blind property: his warmer week moves her identically in both twins.

- At ε = 0 the needy and base twins are bitwise equal.
- This is **not** CAD2's tautology: the need-added acts are generated and pass through the misscoring path. But it is a test of the component given a scorer, not a test of a scorer. Each line design runs it with its own need-scoring and mask.

## 6. Training spec (G0) and M1 cost
- **Seamless (offline, once):**
  - the need-free bid detector and onset detector (shared with the candidates);
  - per-speaker counts in bid and control windows;
  - a random-effects fit of (a, b, κ, a_cf, b_cf) and of (μ_r, s_r) from micro-event coupling against circular-shift surrogates;
  - the latency hyperprior; w_γ from held-out later segments; τ_m, b; bid rates.
  - All of these are counts and small likelihood fits: CPU-hours, not GPU, apart from running the existing face and voice front-end over about 4,000 h, which the candidates need anyway.
  - **Go/no-go:** held-out speakers' first-session predictive likelihood must beat a fixed prior (§1.1 shows the form).
- **Online (M1):** per partner, 4 × 50 floats for the forgetting bank, 4 weights, 2 Gamma parameters, plus AD1's ~70 floats. One beta-binomial pass over 50 grid points per wall day, and one Bernoulli CUSUM per bid. Negligible.
- The toy's cost is in scipy calls per day, not in the method.

## 7. What it cannot express, and open
- **Depression against a well-known partner:** a sharp drop to near chance (6 %) closes liveness for a few hours in about 60 % of runs before the posterior follows him. Reversibility keeps his open share at 0.94–0.96, equal to AD1, but the moment of closure exists. Whether she should feel that dip is CAD1's question about her adjusting to his depression (AD1-7). It is not modelled.
- **The fidget** who orients to any sound stays fed for about 65 h after a chance Γ pass until sham bids teach p̂_cf (not simulated).
- **The alarm-hazard prior** cannot come from Seamless. Learning it from many users would mean pooling across deployments.
- **Controlling-12 %** stays inside the operator's margin, as in AD1. CAD1's breadth-of-strain statistic is not added.
- **Not simulated:** the latency kernel; hazard-based probation; Seamless pseudo-counts in Ω and Γ; the joint replacement of the AND rule.
- **Not finished in the time:** the quiet and shy liveness rows, and the hazard clock after one alarm at 1,400 h.
- **Failed checks (own count): 3.** A well-known partner's sudden depression (§4.1, against the fixed prior); the hazard clock delivers less than AD1's after an early alarm (§4.5); the twin test fails at ε ≥ 0.05 (§5).
- Everything in AD1 §8 not repaired here still stands.
