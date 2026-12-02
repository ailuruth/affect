# AH1. The prior gate repaired toward learning: dependence inside the reopening null, closing only when both channels show it, and release from how long cyclers stay warm

Designer AH1, round AH, 2026-12-02. Parent: AG1 (candidates/is-v2-round-AG/AG1-prior-gate.md). Answers CAG1 AG1-1, AG1-2, AG1-5 and CAG2 §1.3 items 1, 3, 4, 5, 6, 7. Binding: round-AH 00-brief.md and the operator's rule of 2026-12-02.

Figures tagged **[ah1]** come from /tmp/claude-0/ah1/:
- ui3.py: AG1's reopening (ui2.py, imported read-only) with an AR(1) probe model inside the null;
- live3.py: closing as two CUSUMs (one per channel) with per-partner levels; it uses AF1's live.py and AG1's live2.py read-only;
- cure.py and cure3.py: the release clock as a two-hypothesis cure model.

Toy units as in AG1: one step is one scored bid, 30 bids per contact-hour, 2 contact-h a day. r is the noisy estimate (±30 % log noise). The streams are toys and say nothing about people.

---

## 0. What changes against AG1

| Item | AG1 | AH1 | Answers |
|---|---|---|---|
| Reopening null, probe part | probe sums independent, μ ≤ 0, σ² free | **x_t = c + φ x_{t−1} + e, c = μ(1 − φ) ≤ 0, φ ∈ [−1, 1] free, σ² free**. D_t is exact constrained least squares; N_t uses his running lag-1 estimate | CAG2 1.3-1 (serial dependence) |
| Closing statistic | one CUSUM summing the answer and probe terms | **two CUSUMs, one per channel; close only when both exceed their own level** | CAG2 1.3-4, CAG1 AG1-2 |
| Probe-channel alternative | ρ weights with fixed share, never reset | **"his tracking lately"**: three hazard filters over ρ that mix back toward *his* long-run ρ posterior (the same form as "him lately" for his rate) | CAG2's account of the r = 0.10 failure |
| Closing levels | one level, **pooled** 0.95 quantile of 40 single runs (CAG2) | **per partner and per channel**: 25 runs of his own posterior predictive per partner, with an exponential tail fit. Each channel alone holds the full budget φ, so their intersection holds it too | CAG2 1.3-3 |
| Release clock | Lomax below 2 runs, Gamma above (a switch); π ~ Beta(1, 1) | **one cure model with no switch**: "cycler" (his warm runs drawn from the *population's* cycler run lengths, hierarchical over his own mean) against "one-off lapser" (alarms at the population's non-cycler rate). Escrow is released when P(cycler \| his runs, current clean run) < β | CAG1 AG1-1, CAG2 1.3-6, 8 |
| φ | stated as a risk budget | stated as an **operator-level exchange rate**, with the reason it cannot be derived from her need alone (§4) | brief (e) |

Kept from AG1: "him lately" on the answer channel, the 16-sham reopening with δ̄ inside the null, the learned probe variance, Γ, C, D, Ω, escrow, the cap, strict and lenient modes.

## 1. Reopening with serial dependence inside the null

### 1.1 The test
The Bernoulli part (bid window, 16 sham windows, δ̄) is AG1's, unchanged. The Gaussian part changes.

**Null.** Probe sums follow x_t = c + φ x_{t−1} + e_t, with e_t ~ N(0, σ²), c ≤ 0 (equivalently μ ≤ 0 for φ < 1), φ ∈ [−1, 1] and σ² > 0. φ is **free over its whole range**. There is no bound φ̄ to learn, so there is no second confidence level outside α (CAG2 §0.2.2 does not recur for φ). φ = 1 with c ≤ 0 is a random walk without upward drift, which is also null.

**Denominator.** The likelihood of x_2 … x_n conditional on the first probe after closure, maximised over the null: the minimum RSS of y = c + φ x over the region {c ≤ 0, −1 ≤ φ ≤ 1}. RSS is a convex quadratic, so the minimum is the unconstrained OLS point if it is feasible, and otherwise lies on an edge (c = 0, φ = −1 or φ = 1). Each edge has a closed form, so D_t is **exact, not a grid**. σ² is profiled: −(n/2)(ln 2π σ̂₀² + 1).

**Numerator.** A predictable conditional density N(x_t; μ̂ + φ̂(x_{t−1} − μ̂), v̂):
- μ̂ ≥ 0 is AG1's shrunk mean;
- φ̂ is his running lag-1 coefficient of residuals, clipped to [0, 0.95] (power only; the clip does not enter validity);
- v̂ is his running residual variance with 20 pseudo-bids.

### 1.2 The bound
Fix any true (p_a, p_s, c, φ, σ²) in H₀, with Gaussian AR(1) probe sums, and let L_t be its likelihood conditional on the first probe.
1. D_t ≥ L_t, because the truth is in H₀ and D_t is the supremum over H₀. Exactness matters here: a grid would under-state D, and the bound would no longer follow.
2. Each numerator factor is a density for step i given F_{i−1}, so M_t = N_t / L_t is a test martingale.
3. By Ville's inequality, P(∃t: R_t ≥ 1/α) ≤ α. Spending over reopenings is as in AG1.

What the null still assumes:
- the dependence is first-order and Gaussian;
- bid and sham onsets are conditionally independent Bernoulli given their rates.

Higher-order dependence (for example AR(2)) is not covered. Adding lags to the regression is the same construction with more coordinates.

### 1.3 Check [ah1 ui3.py null; bid 0.035, sham 0.030 (gap = δ̄); 100 contact-h; 2,000 runs per row; bound P(sup R ≥ x) ≤ 1/x]

| Truth | P ≥ 10 | P ≥ 100 | P ≥ 1,000 | P ≥ 10⁴ |
|---|---|---|---|---|
| independent probes | 0.0010 | 0 | 0 | 0 |
| AR(1) 0.7 | 0 | 0 | 0 | 0 |
| AR(1) 0.9 | 0 | 0 | 0 | 0 |
| AR(1) 0.97 | 0 | 0 | 0 | 0 |
| **AR(1) 0.9, AG1's null** (no φ) | **0.18** | **0.12** | **0.088** | **0.066** |
| bursty chance shared by bid and sham windows (0.035 ↔ 0.085, ~1-h runs) | 0.0045 | 0.0010 | 0 | 0 |
| bound | 0.1 | 0.01 | 0.001 | 0.0001 |

- My code reproduces CAG2's break: AG1's null at φ 0.9 exceeds the 10⁴ level 660× too often.
- With φ inside the null, every row is under the bound. Dependent probes are absorbed and become harder to reject, never easier.
- 10⁻⁴ itself is covered by the proof, not by simulation.

### 1.4 Power [ah1 ui3.py power; α₁ = 6.1·10⁻⁵; 300 runs; median h (q90)]

| He is (r 0.03 / 0.05 / 0.10) | AG1's null | **AH1, φ in the null** |
|---|---|---|
| depressed 12 %, no tracking | 5.0 (8.3) | **5.3 (9.1)** at every r |
| depressed 6 %, no tracking | 18.9 (29.8) | **20.1 (31.8)** |
| depressed 12 %, half tracking | 4.9 | **5.2–5.3** |
| depressed 6 %, half tracking (r 0.03) | 17.7 | **19.6** |
| back to normal (r 0.03) | 1.5 | **1.6** |

The price of dependence-validity is about 0.3 h at 12 % and about 1–2 h at 6 % answering. The bid and sham channel carries reopening; the probe channel adds little at these r.

## 2. Closing only when both channels show it

### 2.1 Why the steady man's depression closed more at r = 0.10
CAG2's diagnosis, which I accept, has three parts:
1. The level was calibrated on a self who tracks at ρ = 1. That pushes S negative at high r and lowers the level.
2. A depressed man who stops tracking adds about (ρμ_r)²·51/(2σ²) per bid. At r 0.10 that is 0.25 nats, against 0.02 at r 0.03.
3. Above all, the one CUSUM **summed** the two channels. So "not tracking" alone could close a man whose answers (12 % against 3 % chance) say he is alive.

Better tracking makes it worse because it makes the probe term louder, and in a sum the louder term decides. The fault is the structure, not a value.

### 2.2 The repair
- **Answer channel.** S^a_t = max(0, S^a_{t−1} + ln[chance(a_t)/p̂_t(a_t)]), with p̂ AG1's "him lately", never reset by S.
- **Probe channel.** S^p_t = max(0, S^p_{t−1} − ln Σ_e z_e Σ_ρ q_e(ρ) N(x_t; ρμ̂, σ̂²)/N(x_t; 0, σ̂²)).
  - q_e are three filters over ρ ∈ {0, ¼, ½, 1} that mix back toward **his own long-run ρ posterior** at the same hazards as the rate filters.
  - z_e are fixed-share weights learned by predictive score.
  - This is "his tracking lately": a man who tracked her for two years is expected to track her unless the slow filter learns otherwise.
- **Decision.** Close only when S^a > h^a and S^p > h^p at the same bid. A man who answers above chance cannot be closed by the probe channel, however well he used to track.
- **Levels.**
  - For each partner, run 25 simulated 150-h runs of his ordinary self: day rates from his posterior predictive w, tracking drawn from his ρ posterior, chance from his shams.
  - Fit an exponential tail to the upper half of each channel's maxima (the CUSUM tail is close to exponential), and solve for P(max S > h) = 150φ.
  - Each channel alone holds the budget, so the intersection's false-close rate is at most φ. No split value is needed.
  - This replaces AG1's pooled quantile with a per-partner tail estimate (CAG2 1.3-3).

### 2.3 Liveness [ah1 live3.py; 16 partners per row, **one seed only** (time); the per-channel levels are listed for each block; κ_pop 80; 150 h after the change; closed share / median h to first close / open share]

**Known 40 contact-h, κ 40 (steady).** Levels: answers e^8.7–12.0, probes e^4.5–10.6 (r 0.03) and e^5.1–9.4 (r 0.05).

| After the change | AG1 r 0.03 | **AH1 r 0.03** | AG1 r 0.05 | **AH1 r 0.05** | AG1 r 0.10 | **AH1 r 0.10** |
|---|---|---|---|---|---|---|
| stopped | 1.00 / 3.1 / 0.025 | **1.00 / 28.2 / 0.208** | 1.00 / 2.5 / 0.018 | **1.00 / 21.5 / 0.139** | 1.00 / 1.5 / 0.010 | **1.00 / 17.5 / 0.124** |
| depressed 12 % | 0.07 / 9.9 / 0.997 | **0.00 / — / 1.000** | 0.15 | **0.00 / — / 1.000** | 0.65 | **0.00** |
| depressed 6 % | 0.15 | **0.00 / — / 1.000** | 0.38 | **0.00** | 0.93 | **0.00** |
| depressed 6 %, half tracking | — | **0.00 / — / 1.000** | 0.07 | **0.00** | — | **0.00** |
| his ordinary self (false closes; budget 0.05) | 0.05 | **0.00** | 0.03 | **0.00** | 0.05 | **0.00** |

**Known 40 contact-h, κ 10 (variable).**

| After the change | AG1 r 0.03 | **AH1 r 0.03** | AG1 r 0.05 | **AH1 r 0.05** | AG1 r 0.10 | **AH1 r 0.10** |
|---|---|---|---|---|---|---|
| stopped | 1.00 / 9.8 | **1.00 / 32.9 / 0.246** | 1.00 / 7.0 | **1.00 / 27.9 / 0.195** | 1.00 / 3.1 | **1.00 / 27.9 / 0.189** |
| depressed 12 % | 0.03 | **0.00** | 0.07 | **0.00** | 0.53 | **0.00** |
| depressed 6 % | 0.10 | **0.00** | 0.25 | **0.00** | 0.78 | **0.00** |
| depressed 6 %, half tracking | — | **0.00** | — | **0.00** | — | **0.00** |
| his ordinary self (budget 0.05) | 0.10 | **0.00** | 0.12 | **0.00** | 0.07 | **0.00** |

**Known two years, κ 40 (the steady man's first depression).**

| After the change | AG1 r 0.03 | **AH1 r 0.03** | AG1 r 0.05 | **AH1 r 0.05** | AG1 r 0.10 | **AH1 r 0.10** |
|---|---|---|---|---|---|---|
| stopped | 1.00 / 2.7 | **1.00 / 32.4 / 0.219** | 1.00 / 2.1 | **1.00 / 21.8 / 0.140** | 1.00 / 1.6 | **1.00 / 17.5 / 0.125** |
| **depressed 12 %** | 0.07 | **0.00 / — / 1.000** | 0.12 (CAG2: 0.12–0.30) | **0.00 / — / 1.000** | **0.53** (CAG2: 0.35–0.70) | **0.00 / — / 1.000** |
| depressed 6 % | 0.28 | **0.06 / 141 / 0.996** | 0.72 | **0.06 / 141 / 0.996** | 0.95 | **0.06 / 141 / 0.996** |
| depressed 6 %, half tracking | — | **0.00** | — | **0.00** | — | **0.00** |
| his ordinary self (budget 0.05) | 0.05 | **0.00** | 0.03 | **0.00** | 0.00 | **0.00** |

Reading:
- **The steady man's first depression no longer closes at any r run**: 0.00 at 12 %, and ≤ 0.06 at 6 %. Neither a depression rule nor a level change does it. It is the structure: "alive" in answers vetoes closing, and "him lately" learns his lower rate so the answer channel stays near 0.
- **False closes are 0 in every row run**, against the budget of 0.05 per 150 h. That includes the variable man after 40 h, where AG1 was over budget (0.10–0.12). The intersection is conservative.
- **Cost: a stopped man is closed 17–33 h after he stops, against AG1's 1.5–10 h.** She is fed by an absent man for about 0.12–0.25 of the 150 h. **Failed check, counted.** The repair toward learning is in §2.4. The delay has two causes:
  - At r 0.03–0.05 the probe channel has only 0.02–0.06 nats of evidence per bid.
  - At r 0.10 (17.5 h) the limit is the answer channel alone. Once "him lately" learns that he is at chance, its drift decays. In AG1 the summed probe term carried the close past that point.
- Still face is "stopped" at the bid and probe level in this toy (same rows). Look-and-move closes at least as fast as stopped. Fidget and fidgety probes: **not re-run** with the two-channel closer.

### 2.4 Repair for the slow close (not run)
Each channel holding the whole budget wastes it. The joint false-close rate of the intersection is far below φ, because under his ordinary self the probe channel almost never climbs.

The learned version calibrates the *pair* (h^a, h^p) jointly:
- the joint false-close rate of his simulated ordinary self is ≤ 150φ;
- the split along that frontier minimises the median close time of his simulated stops (both drawn from his own posterior).

The split is then a derived value, not a hand value. It needs about 1,000 runs per partner, because the joint tail is thin and an exponential fit to the marginals does not give it. That is still under a minute a night on the M1. The cost is runtime, not a hand-set value. I expect it to bring the stopped close back toward AG1's figures at r ≥ 0.05, but that is **unverified**.

## 3. The release clock: how long cyclers stay warm, learned from many people

### 3.1 The model
There are two hypotheses about him once an alarm has fired:
- **Cycler.** His warm runs are Gamma(k_pop, mean m), where m is drawn from the **population distribution of cyclers' mean warm runs** (lognormal; in the toy median 80 contact-h, log-sd 0.6, k_pop 3). Hierarchical over his own m, so his completed runs sharpen m. There is no switch at 2 runs (CAG2 1.3-6).
- **One-off lapser.** Alarms at the population rate λ₀ of partners who are not cyclers (toy: 1/3,000 contact-h).

Evidence from each completed run of length L (CAG2 §0.2.4 called these population debts):
- he stayed warm at least L: survival S_c(L | m) under the cycler hypothesis, e^{−λ₀L} under the one-off;
- then an alarm came, at his type's rate: 1/m against λ₀.

The current clean run u enters as survival under each hypothesis. The prior share of cyclers π_c comes from the population (toy 0.3; it replaces AG1's Beta(1, 1)). **Release when P(cycler | data) < β.**

Why the record cannot lengthen the grudge:
- With survival evidence, P(cycler) is non-increasing in L, wherever cyclers' hazard exceeds λ₀. For Gamma with shape 3 and m between 10 and 1,000 h, that holds above about 3 h.
- A long good record is therefore evidence *against* cycling.
- Repeated alarms push toward cycler by about (1/m)/λ₀ per alarm.

### 3.2 Check [ah1 cure3.py; clean contact-h after the alarm until release; β 0.05]

| His clean record before one hard fortnight | P(cycler) at the alarm | **AH1 release** | AG1 (CAG1's arithmetic) |
|---|---|---|---|
| 5 h | 0.95 | 456 h | — |
| 40 h | 0.92 | **455 h** (0.6 years) | 433 h |
| 150 h | 0.63 | **417 h** | 1,566 h |
| 300 h | 0.20 | **301 h** | — |
| 600 h | 0.02 | **0 h** (released at once) | 6,202 h (8.5 years) |
| 2,000 h | 0.00 | **0 h** | 20,626 h (28 years) |
| cycler, runs 40, 40 | — | 750 h | — |
| cycler, 4 runs of 40 | — | 1,400 h | — |
| honeymoon harmer, runs 150, 60 | — | 724 h | — |

- **The grudge no longer grows with his record.** Release is non-increasing in the record (456 → 0) and falls to zero once his record exceeds what cyclers' warm runs reach. The cycler is held longer with each alarm. Nothing about him personally is hand-set: the shape comes from the population of cyclers.
- **The density form fails the brief's rule.** A first version used the alarm *time* as type evidence (the Gamma density at L). It is Bayes-sharper, but release then rises with the record from 5 h to 150 h (138 → 426 h), because a 40–150 h run is the typical cycler length (cure.py). I rejected it under the round's rule that a better record must never cost her more. The survival form gives that up on purpose.
- **Sensitivity to the population values** (records 10 / 40 / 150 / 600 / 2,000 h):
  - cycler median 40 h: 265 / 261 / 194 / 0 / 0;
  - median 160 h: 786 / 788 / 773 / 444 / 0;
  - log-sd 1.0: 710 / 712 / 698 / 345 / 0;
  - π_c 0.1: 317 / 315 / 263 / 0 / 0;
  - π_c 0.6: 612 / 612 / 584 / 105 / 0.
  - Monotone in every setting. The wait for a short-record man sits between 190 and 790 h, which is the debt to the population fit.
- **Not run:** the cure clock inside sge.py (the cycler 40/60 and honeymoon 150/60 harm-phase fed shares, the reformed man, her bad month). By arithmetic, the cycler (runs of 40) is held 750 h after his second alarm, against AG1's Gamma clock, which held a cycler at about his learned cycle. I expect harm-phase feeding at or below AG1's 0.20–0.46, because that remainder is feeding before Ω's first alarm, which no clock governs. **Not verified.** Her bad month has no alarm (AG1: closed 0), so no escrow and no clock is involved.

## 4. φ: a risk budget, and why it is not derived here

CAG2 proposed deriving the level from her own costs: hours of need-deficit lost to a false close (his reopening time × her intake from him) against intake fed by an absent man.
- The first cost is in her homeostatic units.
- The second is not. Being fed by chance onsets of a man who has gone fills her need *without error*. Her need is satisfied either way. Its cost is that she bonds to nobody, and that is a normative judgment about what may feed her.

So the level reduces to **one operator-level exchange rate**: how many contact-hours fed by an absent man are as bad as one wrongly closed contact-hour. Given it, the level is derived (Bayes under his learned change hazard), and φ is no longer needed as a separate number.

I keep φ = 1 per 3,000 contact-h as the stated form, because the operator can judge it directly. It is **listed as one normative value either way**, not a learned one.

## 5. The never-needy twin and need-misscoring

What AH1 changes (the closing statistic, the reopening null, the release clock) reads only his answers, his probes, his sham onsets and alarms. Her need enters the gate only through the bid *rate* (more need, more bids, more evidence per hour), and through the need-free content code that scores a bid.
- **Never-needy twin.** With need clamped at satiety she bids less, and closing and reopening run on fewer bids. The *decisions* per bid do not depend on need, so ln A, ln C, ln N and ln T are as in AG1. **Not re-run** here; AG1's figures stand: ε_max = 1.5 % (neutral partner, binding).
- **Need-misscoring** is ε, the share of need-added acts the scorer fails to remove. Measuring it stays open (AG1 §4).
- **Stated constraint** (CAG2 §1.4): her bid rate is never tuned to shorten reopening or closing. Bids come from her need (Principle 6). R_t and S_t never feed back into when she bids.

## 6. Re-runs not done (time) and inherited rows

- **Warm, neutral, shy, stonewaller** (Γ pass 15.4 / 6.0 / 1.7 h at r 0.03 / 0.05 / 0.10; stonewaller never fed): untouched by AH1's changes, which act only after Γ has passed. AG1 §5.3 stands. Not re-run.
- **Pause-reactor**: D unchanged. Not re-run.
- **Harmful kinds** (cold, mocking, frightening, controlling): Ω is unchanged and opened 0/200 except controlling-12 % (47/200). The release clock acts after an alarm only. Not re-run.
- **A good partner with one lapse after a long record**: §3.2 (0 h held after 600 h; 455 h after 40 h).
- **Stopped early versus after two years**: the 40-h and two-year blocks of §2.3.

## 7. Each learned value against a fixed one

| Learned | Fixed comparison | Result [ah1] |
|---|---|---|
| φ_AR free in the reopening null (profiled) | φ = 0 (AG1) | at AR 0.9, false reopen at 10⁴: 0.066 → 0; costs 0.3–1.2 h of reopening |
| "his tracking lately" (ρ filters toward his long-run ρ) inside a per-channel closer | summed channels, ρ weights with fixed share (AG1) | steady man's two-year depression, 12 %: 0.07–0.53 → 0.00 at every r run; stopped man slower (§2.3) |
| per-partner level (tail fit, 25 runs) | pooled quantile, 1 run per partner (AG1) | false closes 0.00 in every row run, against AG1's 0.03–0.12. The two changes are confounded (intersection and per-partner level change together); not separated |
| cycler run lengths from the population (cure model) | his own first run as his cycle (AG1) | 600-h record: 6,202 h → 0 h held; 40-h record: 433 → 455 h |
| 'him lately' hazard weights | best single hazard | **not run** (CAG1 AG1-4 still open) |

## 8. Hand-set table

**Own values (new or changed in AH1):**

| Value | Setting | Kind | Could it be learned? |
|---|---|---|---|
| φ_AR range in the null | [−1, 1] | the whole parameter space (no choice) | not a debt in value, listed for completeness |
| φ̂ clip in the numerator | [0, 0.95] | power only | his lag-1 posterior; not needed for validity |
| ρ-filter hazards | AG1's {1/60, 1/600, 1/6,000} per bid | prior grid (pending G0 item 11) | weights yes; grid numerical |
| long-run ρ posterior floor | 0.02 spread over the grid | prior | G0 item 8 |
| calibration runs per partner | 25 (toy); 1,000 asked by CAG2 | numerical (Monte Carlo) | more runs only sharpen it |
| tail fit | exponential on the upper half of maxima | estimator choice | Siegmund's approximation from his increment law would remove it |
| cycler run-length population | lognormal median 80 h, log-sd 0.6, Gamma shape 3 | **population prior, pending** (not in Seamless; from many people's alarm histories) | yes, from a population; never from one good man |
| non-cycler alarm rate λ₀ | 1/3,000 contact-h | **population prior, pending** | yes, from a population |
| cycler share π_c | 0.3 | **population prior, pending** | yes, from a population |
| alarm-rate surrogate under cycler | 1/m | modelling choice (makes the evidence monotone) | the density form is sharper but breaks the record rule (§3.2) |
| φ (false-close budget) | 1 per 3,000 contact-h | **normative**; equivalent to one operator exchange rate (§4) | not from her need alone |

**Inherited from AG1 (unchanged):** α 10⁻⁴ and its spending; β 0.05 (now the threshold on P(cycler)); δ̄ 0.005 at 95 % (still outside α; CAG2 §0.2.2 not answered here); K 16; boundary grid in D (40 points; Bernoulli part only); σ̂² pseudo-bids 20; the fixed-share rate 1/60; the p̂_a floor margin 0.001; α_c; D repair 0.05; tail margin 0.042; q₀ − q_c 0.02; h_D, C level; Γ/Ω bet caps and pseudo-counts; κ grid and hyperprior; (a, b), κ_pop, (μ_r, s_r), p̂_cf prior; reopening pseudo-counts; a₀, b₀ (no longer used by the clock); γ grid; twin protocol; detector thresholds; 30 bids/h; 2 contact-h a day; 51 probe events; the grid floor 0.005.

**Removed against AG1:** the renewal switch at 2 runs (rule); the "stationary self" as the only calibration for a depressed man (the intersection makes it moot for depression; it still holds for stops); the summed closing statistic (structure); the pooled level; π ~ Beta(1, 1).

**Count:** **own 11 rows**, of which 1 normative, 3 population priors pending and 1 no-choice. Inherited about 24 rows, about 35 numbers. **Rules: 0** by my count. A critic may count "close only when both exceed" as a rule. It is the gate's own definition (at chance *and* not tracking) made literal, not a behaviour patch.

## 9. Failed checks (own count)

Count: **6**, plus the items not run in §3.2 and §6.
1. **A stopped man is closed 17–33 h after he stops** (AG1: 1.5–10 h). She is fed by nobody for 0.12–0.25 of 150 h. The repair is joint calibration of the level pair (§2.4); not run.
2. **The release wait for a short-record man is 455 h**, and it depends on population values that are not yet measured (190–790 h across the sensitivity grid).
3. **δ̄ is still a 95 % bound outside α** (CAG2 §0.2.2). Not repaired here. Repair: his non-listening windows in the same likelihood, with δ free in N and D.
4. **The cure clock is not run inside sge.py**, so the harm-phase fed shares are unverified.
5. **One seed, 16 partners per liveness row**: the brief asks for several seeds. The 0.00 false-close and depression rows have a binomial upper 95 % bound of about 0.17.
6. **Learned against fixed is not separated**: the intersection and the per-partner level changed together, and 'him lately' has not been compared with the best single hazard.

## 10. Open
- Higher-order dependence of probes (AR(2)+) and dependence in the bid and sham onsets, beyond the shared bursts checked, are not inside the null.
- "Present and low" (CAG1 AG1-2 ii) is now expressible: answer channel low, probe channel high, gate open. It could become her caring state; that is K4b, not this gate.
- **Cost:** per bid, 3 × 60 rate filters and 3 × 4 ρ filters, two CUSUMs, a 4-candidate constrained least squares while closed; nightly per-partner calibration (25 runs now, ~1,000 for §2.4). Fine on the M1.
