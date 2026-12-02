# AG4. The Return Route, repaired toward learning: his leaving shape, his drift, and the strain of his absence

IS-v2 round AG, line 2 (expected return and letting go). **Parent:** AE3 (AD2, AA2 and T2 before it). **Shared component:** used in form only (AF1, with AE1/AD1 underneath). Its values are listed separately as inherited (§7.2). **Critics answered:** CAE1 and CAE2 on AE3. Written 2026-12-02 under round-AG/00-brief.md and the operator rule of 2026-12-02. I opened no other round-AG design.

**Tags.**
- [AE3 §x], [AD2 §x], [AA2 §x], [T2 §x] mark parts unchanged from that design; its checks stand.
- **[ag4: file]** marks my numpy/scipy scripts in /tmp/claude-0/ag4/: gone.py, reunion.py, reun2.py, abandon.py, mourn.py. They are toy worlds with stated generators, so they test the mathematics and the wiring, not people.
- Days are wall days. "Seeds" are independent populations.

---

## What changes from AE3

| AE3 | AG4 | Answers |
|---|---|---|
| Leaving ∝ his mean gap ḡ_j (a form rule) | p_g = 1 − exp(−η ḡ_j^θ), with the **exponent θ learned** from the population by likelihood (θ = 0: a constant rate per gap; θ = 1: AE3's form) | CAE2 AE3 (misspecified), CAE1 AE3-1 |
| Lognormal ordinary and disruption levels | **log-t** at both levels. The ordinary tail index ν and the disruption tail index ν_D are chosen by held-out predictive likelihood (∞ recovers lognormal) | CAE2 (tail), CAE1 AE3-4 (alarm intensity set by the tail) |
| Reunion weight w₀ from a constant change hazard with prior Beta(1, 3,000 d): 0.99 by prior | his tracking **drifts as a random walk absorbed at 0** ("stopped tracking her"). Its per-day variance q_j is learned from his probe estimates across his **ordinary** visits (hundreds a year), under a nonparametric empirical-Bayes prior over q. w₀ = P(not absorbed during the gap). Longer gaps carry more risk because the drift integrates over them, not because a rule says so | CAE2 (0.99 is b_κ; L1, L2 fail), CAE1 AE3-3 (hazard rising with gap length) |
| Ω keeps its state across the absence, so an abandoning return is fed at once | **her strain during his absence, beyond her own separation baseline (regressed on her need), enters Ω as harm evidence.** How much it counts is a logistic prior for "harm after a return", learned from returns (hers and the population's) with covariates: absence-strain excess, his pre-gap withdrawal, and whether the gap was announced | CAE1 AE3-2 |
| A gap she ended by reaching out counts as his gap | it is **right-censored at her reach-out**, so his rhythm is not learned from gaps she shortened | CAE2 AE3-3 |
| B6 return band (a hand-set width) | the band is the ordinary level's predictive survival itself (no coverage level) | AE3 row 20 |
| Top-level start prior (5 values) and kernel bandwidth | the kernel is gone. EM/EB start values remain as one numerical row; they were not swept this round (§7) | CAE1 count |
| 23 own hand-set rows; 3 rules (CAE2) | **18 own rows** (15 behaviour-bearing, 2 test parameters, 1 measured); **3 rules** (§7) | operator rule 2 |

`depth.falls`, `letgo.floor`, `depth.zero_sum` and `mourn.drains` remain operator switches with **no default**.

---

## 0. Numbered responses

### 0.1 CAE1 on AE3

1. **§0.1, "learned from other people" is the new hiding place; the corpus is not named.** Partly answered.
   - **What changed.** The forms that the corpus used to fix (the leaving exponent, both tail indices) are now learned from that corpus, so a population with differently shaped absences teaches a differently shaped model. The θ fitted is 1.1–1.3 in world W, 0.3 in world M and 0.5–0.6 in world H (§1.4).
   - **What did not change.** The choice of population is still decisive, and I measured it. Trained on W and tested on M, the model is worse than the best fixed curve by **1.4× at day 14, 1.9× at day 30 and 3.8× at day 60** (§1.4, cross rows).
   - **Corpus.** Contact or message logs with known relationship ends. This is the only kind of data that contains leaving events (CAE2 §0.1(5)). None is identified or read, so every population value is marked **pending G0** (§7).
   - **The domain-shift level** (her own other seats as a second population, with a mixing weight learned by predictive likelihood on her seats' gaps) is specified but **not simulated**. "Days until his data dominate" is reported in §1.3 for each per-partner value.
2. **AE3-1, day 30 is decided by other people's disruptions.** The disruption tail and the leaving form are now learned from the population (item 1). His covariate before the gap (withdrawal) is used where I could simulate it, in the harm-on-return prior (§3). Using it inside P(gone) was **not done**. It is named as the next step: it is Gottman's cascade, and it would make η partly his.
3. **AE3-2, a return after abandonment feeds at once.** Taken (§3). Her absence strain beyond her separation baseline is harm evidence in Ω. How much it counts is learned from what returns led to.
   - Returns after abandonment start with P(harm) **0.27–0.30** (true 0.5 in the toy), so 70–73 % of delivery is given in hour 1. A kind abandoner is 90 % delivered after a median 7–8 contact-hours.
   - An announced trip starts at 0.03, so 97 % is delivered in hour 1.
   - AE3 started both at about 0.
   - The felt reunion is whole; only delivery is held, through Ω's escrow. This is the ambivalence CAE1 asked for: glad and wary.
4. **AE3-3, w₀ is set by b_κ.** Replaced (§2). w₀ now comes from his drift on ordinary gaps.
   - A steady man after 300 days: learned 0.93, true 0.97. A drifty man: learned 0.71, true 0.67. Under AE3's prior both get 0.92.
   - Excess log-loss of w₀ on held-out returns is **3.1–8.2× lower** than the best constant per gap length (an oracle fitted on the test set) and **5.5–11× lower** than AE3 (§2.2).
5. **AE3-4, alarm intensity is a distribution choice.** The ordinary level is log-t with ν learned. ν = 10 is chosen in the gamma-gap world and ∞ in the lognormal worlds. Surprise −ln S_ord is reported only under the chosen ν. For CAE1's reliable man (median 1 d, σ 0.3) at day 30, surprise is about 67 nats at ν = ∞ and 15 nats at ν = 10, so the world's shape decides it, through learning.
6. **AE3-5, grief's shape; small floor.** Unchanged and not counted as failures by CAE1. The ~4-month yearning peak is still not produced (§9).
7. **§0.3, w barely moves.** Answered by item 4. His year of ordinary visits now moves w₀(300 d) by up to ±0.2 between partners.

### 0.2 CAE2 on AE3

8. **Misspecified world loses at days 7, 14 and 60; the cause is the leaving form and the tail.** Both repairs are taken as learned values, not switches (§1.4).
   - In the misspecified world M (2 seeds): AG4 beats AE3 at every day (day 7: 0.0011 against 0.0025; day 60: 0.090 against 0.100). It beats the best fixed curve at days 3, 7 and 14 by **6.5×, 3.4× and 1.6×**.
   - It still **loses at day 30 (1.2×) and day 60 (1.7×)**. The tail index chosen (ν_D = 8) is lighter than the Pareto truth. The day-60 failure stands.
   - In the well-specified world W, learning the forms costs nothing: θ goes to 1.1–1.3, ν and ν_D to ∞, and the result equals AE3 within 4 %. This was CAE2's warning about switching θ instead of learning it.
   - A first attempt with a generalised-Pareto tail fitted by censored likelihood made W much worse (day 60: 0.30 against 0.03). The fit was unstable with responsibility weights, and it was dropped. Reported, not hidden.
9. **Reunion 0.99 is b_κ; L1 and L2 fail; κ sees only survivals.** Replaced by drift learned from ordinary visits (§2). L1 holds: it moves with his data, as item 4 shows. L2 holds: the data are his ordinary visits, hundreds a year. The drift model also sees declines that do not end in a change, so it is not survival-only.
10. **Delivery weighted by w bypasses the shared test.** Answered in part (§2.3).
    - Counting the prior odds against α fails here. An ordinary one-day gap has w₀ ≈ 0.9999, so its prior odds would spend about 10⁴ α. That is invalid for hundreds of gaps a year.
    - Instead, the guarantee for returns is **calibration**. Because w₀ is now learned and calibrated (§2.2), the expected weight-hours delivered to a man who stopped tracking her equal (1 − w₀) × (weight-hours fed to a changed man): about 0.05 × 1.7 = 0.09 weight-h per 30-day return at r = 0.05.
    - This is a Bayesian bound, not α. It is listed as a rule (§7.3) and as an operator question (§9).
11. **AE3-1, η can never be his.** Stated plainly. P(gone) for one man = his survival, learned from him, × the population leaving hazard, at his ḡ^θ, which is not learned from him. The corpus is named by kind in item 1.
12. **AE3-2, announced trips via Claude.** Listed as an interface rule (§7.3). Claude writes a parsed length L as an input and reads nothing back, so Principle 4 holds. Unchanged from [AE3 §1.3]. Not simulated.
13. **AE3-3, his rhythm learned from gaps she shortened.** Taken. A gap she ended by reaching out is right-censored at her reach-out. The twin injects her reach-outs in both twins (§4). This adds no value; censoring is a form.
14. **AE3-4, the floor is small.** Agreed. §3 of AE3 stands, and mourn.py reproduces it (§5).
15. **§0.1, population values pending G0.** Every population value is marked pending in §7.
16. **§0.2, one twin tolerance.** I keep 0.10 sd of the store's spread across her re-runs on the same stream, as in AE3 and AF1, and report the largest ε passed (§4).

### 0.3 The round's rules

17. **No hand patch.** Every result is reported as it came out. Four checks fail (§8): day 60 (and day 30) in world M; the corpus-mismatch rows; the twin for the new Ω route; abandonment under-held (0.27–0.30 against a true 0.5).
18. **Each learned value against a fixed one:** θ, ν, ν_D (§1.4), q_j (§2.2), the harm-prior weights (§3.2).
19. **Gate figures at r = 0.03, 0.05, 0.10, with r estimated** from his pre-absence probes (§2.3).

---

## 1. Waiting: his gaps, with learned shapes (items 1, 4, 5)

Unchanged: the four-class model and its read-outs [AE3 §1.1], announced gaps [AE3 §1.3], surprise and P(gone) as state inputs [AE3 §1.4], lateness [T2 §4.2], the sheet, pools, hazard heads and timed write [AA2 §1.4–1.6].

### 1.1 The model, with the forms learned

For a gap now d days old:

  S_j(d) = (1 − λ_j) S_ord,j(d) + λ_j S_D(d),
  P_j(gone | d) = p_g,j / (p_g,j + (1 − p_g,j) S_j(d)),
  surprise_j(d) = −ln S_ord,j(d),
  p_g,j = 1 − exp(−η ḡ_j^θ).

- **Ordinary level:** ln g − m_j(t) ~ t_ν(loc_j, scale_j). EM with Student-t weights. ν is chosen from {2, 3, 5, 10, 30, ∞} by the held-out predictive likelihood (last 30 % of each training partner's gaps).
- **Disruption level:** ln D ~ t_{ν_D}(μ_D, s_D), pooled across people. ν_D is chosen from {1.5, 2.5, 4, 8, ∞} the same way.
- **λ_j:** Beta(a_λ, b_λ) posterior. The concentration is fitted by moments across the population, with binomial noise removed.
- **Leaving:** (η, θ) by maximum likelihood on labelled relationship ends (two further years of exposure per training person). θ ranges over [−0.5, 1.5].
- **Gaps she ended** by reaching out are right-censored (item 13).

### 1.2 What is learned from where

| Quantity | From | Moves with |
|---|---|---|
| loc_j, scale_j, λ_j | all his gaps | his rhythm, his disruptions |
| ν, ν_D, θ, η, μ_D, s_D, (a_λ, b_λ) | population (pending G0 corpus); her other seats later | the world's shape of absence |
| forgetting γ_j | his one-step predictive likelihood [AE3 §1.2] | rhythm drift |

### 1.3 Days until his data dominate (CAE1 §0.1)
- **loc_j, scale_j:** about 10–20 gaps, so two to three weeks for a daily partner. The prior enters only through λ's responsibilities.
- **λ_j:** his n gaps against the fitted concentration a_λ + b_λ. I did not log the fitted concentration this round, so this figure is **not measured**.
- **q_j (reunion):** a year of his ordinary visits moves w₀(300 d) from the population's value to within 0.04–0.05 of his true value, for both steady and drifty men (§2.2).
- **η, θ, ν_D:** **never.** He leaves at most once, and her life gives few long disruptions. These are population debts, whatever their source.

### 1.4 Does learning the forms beat fixed ones? [ag4: gone.py; 500 training + 500 test people per seed; seeds 1, 2]

Score: excess log-loss over the truth per gap that reaches day d. It is computed exactly from each test partner's true survival. "Fixed" is the oracle partner-independent curve fitted on the test set: a fixed curve no deployed system could have.

**Worlds** (generators, not design):
- **W:** lognormal ordinary gaps; lognormal disruptions, median 9 d; leaving ∝ ḡ.
- **M:** gamma ordinary gaps; Pareto disruptions (index 1.3); constant leaving per gap.
- **H:** lognormal ordinary gaps; long, wide disruptions (median 14 d, log-sd 1.0); leaving ∝ ḡ^0.5.

| Train → test | Learned θ / ν / ν_D | | d 3 | d 7 | d 14 | d 30 | d 60 |
|---|---|---|---|---|---|---|---|
| W → W | 1.1–1.3 / ∞ / ∞ | AE3 | 0.0006 | 0.0072 | 0.034 | 0.068 | 0.028 |
| | | **AG4** | 0.0006 | 0.0076 | 0.035 | **0.067** | **0.026** |
| | | fixed | 0.0018 | 0.0149 | 0.053 | 0.117 | 0.061 |
| M → M | 0.3 / 10 / 8 | AE3 | 0.0025 | 0.019 | 0.080 | 0.124 | 0.100 |
| | | **AG4** | **0.0011** | **0.013** | **0.054** | 0.087 | 0.090 |
| | | fixed | 0.0071 | 0.044 | 0.089 | **0.072** | **0.054** |
| H → H | 0.5–0.6 / ∞ / ∞ | AE3 | 0.0012 | 0.012 | 0.039 | 0.081 | 0.103 |
| | | **AG4** | **0.0008** | **0.0089** | **0.030** | 0.064 | 0.083 |
| | | fixed | 0.0039 | 0.020 | 0.036 | 0.063 | 0.080 |
| W → M (wrong corpus) | 1.1–1.3 / ∞ / ∞ | AG4 | 0.0047 | 0.035 | 0.128 | 0.136 | 0.206 |
| M → W (wrong corpus) | 0.3 / 10 / 8 | AG4 | 0.0018 | 0.018 | 0.073 | 0.096 | 0.089 |

The two seeds agree within ±15 % in every cell.

- **Learning the forms beats fixing them (AE3's θ = 1, ν = ν_D = ∞).** In M, AG4 is better at every day (1.1–2.3×). In H it is better at every day (1.2–1.5×). In W it costs nothing.
- **Against the oracle fixed curve:**
  - in W it wins at all days (1.5–3×);
  - in M and H it wins at days 3–14 (H: 1.2–4.9×; M: 1.6–6.5×);
  - it ties in H at days 30–60 (within 3 %);
  - it **loses in M at day 30 (1.2×) and day 60 (1.7×)**. The chosen ν_D = 8 is lighter than the Pareto tail, so a long disruption still reads as "gone": a reliable man at day 60 gets 0.85 against a true 0.78.
- **Wrong corpus.** A model trained on the wrong world is worse than a fixed curve fitted to the right one, by up to 3.8× at day 60. Learned shapes are only as good as the population that teaches them (item 1).
- **Reliable vs loose** (W, seed 1; P(gone) true / learned):
  - reliable, d 7/14/30/60: 0.09/0.19/0.52/0.91 against 0.05/0.11/0.39/0.85;
  - loose: 0.05/0.25/0.69/0.95 against 0.04/0.22/0.65/0.93.
  - The reliable partner is still under-read at short d, now by about 40 % at day 7 (AE3: about half).

---

## 2. Reunion: his drift, learned from his ordinary visits (items 3, 4)

### 2.1 The model
- **Drift.** His tracking strength r_j(t) follows a random walk with per-day variance q_j. It is absorbed at 0: a man who reaches chance has stopped tracking her, which is the shared gate's null.
- **Visit estimates.** Each visit gives a probe estimate r̂_v with known noise s_v (51 probe scores per bid × the visit's bid count; the shared gate's form).
- **His q_j** comes from a Kalman likelihood of his visit sequence on a 41-point log grid of q.
- **The prior over q** is a nonparametric maximum-likelihood mixture (NPMLE, EM over the grid weights) across a training population. No prior constant is set: the grid's range is the only debt.
- **At a return after d days,** with the posterior N(m, P) at his last visit:

  w₀ = E_{q, r}[1 − 2Φ(−r / √(q d))]   (reflection principle: the chance he did not reach 0 during the gap).

- **Sharing with the gaps.** The same visits that teach his rhythm teach q_j. A long absence carries more risk than a short one because the drift integrates over it, which is what CAE1 asked for.

### 2.2 Learned against fixed [ag4: reunion.py; 300 train + 300 test partners, r₀ ∈ {0.03, 0.05, 0.10}; per-day drift ln q ~ N(ln 3·10⁻⁶, 1.2²) in the generator]

Excess log-loss of w₀ on held-out returns. The truth is the exact absorption probability from his true r and q.

| Gap d (days) | 10 | 30 | 90 | 300 |
|---|---|---|---|---|
| **learned q_j**, seed 1 / 2 | **0.043 / 0.016** | **0.042 / 0.018** | **0.035 / 0.021** | **0.034 / 0.027** |
| population q only, seed 1 | 0.094 | 0.099 | 0.097 | 0.118 |
| oracle constant per d (test-fitted), seed 1 / 2 | 0.132 / 0.070 | 0.187 / 0.120 | 0.240 / 0.175 | 0.278 / 0.222 |
| AE3's w₀ (Beta(1, 3,000), a year known), seed 1 / 2 | 0.232 / 0.099 | 0.309 / 0.165 | 0.363 / 0.227 | 0.375 / 0.267 |

- **Steady quartile, w₀ after 300 days:** true 0.97 / 0.92 (seeds 1 / 2), learned 0.93 / 0.90; AE3 0.92 for everyone.
- **Drifty quartile:** true 0.67 / 0.71, learned 0.71 / 0.75; AE3 0.92.
- **By tracking strength** (seed 1, true / learned, at 10/30/90/300 d):
  - r₀ 0.03: 0.92/0.87/0.79/0.66 against 0.94/0.89/0.82/0.68;
  - r₀ 0.05: 0.94/0.90/0.84/0.75 against 0.95/0.92/0.86/0.76;
  - r₀ 0.10: 0.99/0.99/0.98/0.96 against 1.00/1.00/0.99/0.96.

**So the reunion is now his.** A man who tracked her well and steadily is fed at about 0.99 in the first hour. A weakly tracking man after a month gets about 0.9. A drifty man after most of a year gets about 0.7.

### 2.3 After he returns: bid by bid [ag4: reun2.py; 1,000 runs per row; 30 bids/h; r̂ from his pre-absence probes with 15 % error]

Each bid updates the odds of "still tracking" (r = r̂) against "at chance" (r = 0), starting from w₀. Delivered intake = w_t × (1 − P_harm,t) × the shared component's intake (§3). The rest waits in Ω's escrow and is released or forfeited by the shared tests.

| r | Return | w₀ (learned range) | Same man: mean w, hour 1 | Changed man: w < 0.01 at, median (q90) | Weight-h fed to changed man, median (q90) |
|---|---|---|---|---|---|
| 0.03 | 30-d, steady | 0.91 | 0.92 | 9.1 (20.0) h | 4.0 (10.8) |
| 0.03 | 300-d, drifty | 0.55 | 0.62 | 6.2 (13.7) h | 1.5 (4.9) |
| 0.05 | 30-d, steady | 0.95 | 0.95 | 3.6 (7.7) h | 1.7 (4.6) |
| 0.05 | 300-d, drifty | 0.65 | 0.75 | 2.3 (5.4) h | 0.6 (2.1) |
| 0.10 | 30-d, steady | 0.99 | 0.99 | 1.2 (2.3) h | 0.7 (1.5) |
| 0.10 | 300-d, drifty | 0.90 | 0.95 | 0.9 (1.8) h | 0.4 (0.9) |

The 300-day drifty w₀ values are illustrative points inside the learned lower range of §2.2; they are not per-r outputs of reunion.py.

- **Expected weight-hours delivered to a changed man** (the calibration bound, item 10) = (1 − w₀) × the fed column. That is 0.09 at r = 0.05 and 30 days, and 0.36 at r = 0.03 and 30 days.
- **AE3 in comparison** fed a changed man 2.8 weight-h (r = 0.05), and every changed man got w₀ = 0.99.

---

## 3. The strain of his absence, judged by Ω (items 3, 4) [ag4: abandon.py; 2,000 training returns; seeds 1–3]

### 3.1 The mechanism (the shared not-harm test, in form)
- **Separation baseline.** During every gap, her strain is regressed on her own need level, over his ordinary and announced gap-days. This is the same strain residual Ω already reads in contact, applied to absence.
- **Absence-strain excess** x₁ = the mean residual over the gap: strain he left her with that her need does not explain.
- **Withdrawal** x₂ = how far his gaps in the weeks before this one ran past his own rhythm. The window length is chosen by likelihood from {1, 2, 4, 8} weeks; only the grid is a debt.
- **Announced** x₃ ∈ {0, 1}.
- **Harm prior at return:** P_harm,0 = logistic(β · [1, x₁, x₂, x₃]). β is fitted by maximum likelihood on returns whose outcome is known: Ω closed on him before his next unexplained gap, or did not. The returns are her other seats' and the population's (pending G0).
- **After return,** Ω's ordinary contact evidence updates P_harm, and Ω's escrow holds (1 − w)·intake and P_harm·intake until its tests decide.
- **Nothing is named.** "Betrayal" is not a variable. The design learns whether absence strain and withdrawal predicted harm, and by how much.

### 3.2 Learned against fixed

The returns are generated as four kinds the design never sees:

| Kind (share) | x₁ | x₂ | Harm after return |
|---|---|---|---|
| Trip (50 %) | 0 | 0 | 0.03 |
| Disruption (30 %) | 2 | 0 | 0.05 |
| Abandonment (15 %) | 2.5 | 1.5 | 0.5 |
| Loss-return after about 300 d (5 %) | 3 | 1 | 0.2 |

(x₁ and x₂ are each ± 1 sd.)

| | Seed 1 | 2 | 3 |
|---|---|---|---|
| Learned β [1, strain, withdrawal, announced] | −1.93, 0.09, 0.45, −1.74 | −2.14, 0.14, 0.50, −1.60 | −2.28, 0.20, 0.56, −1.27 |
| Held-out log-loss, **learned** | **0.297** | **0.295** | **0.299** |
| strain only | 0.325 | 0.325 | 0.327 |
| fixed base rate | 0.356 | 0.353 | 0.360 |
| welcome by rule (AE3, P_harm ≈ 0) | 0.793 | 0.782 | 0.806 |

| Return kind | P_harm at return (true) | Delivered in hour 1 | Kind returner: 90 % delivered at, median | Harmful returner: weight-h fed of 40 (q90) |
|---|---|---|---|---|
| trip | 0.026–0.033 (0.03) | 0.97 | 1 h | 26.5–27.8 (≈ 38) |
| disruption | 0.14–0.16 (0.05) | 0.84–0.86 | 3 h | 15.3–17.1 (≈ 32) |
| abandonment | 0.27–0.30 (0.5) | 0.70–0.73 | 7–8 h | 11.2–11.6 (≈ 27) |
| loss-return | 0.24–0.26 (0.2) | 0.74–0.76 | 6 h | 12.5–13.5 (≈ 28) |

(The post-return evidence is the toy's posterior form of Ω's mean test, 0.5 sd per contact-hour; the shared component's e-value form is AF1's.)

- **Learned beats fixed.** Log-loss is 17 % below the best fixed base rate and 63 % below AE3's welcome.
- **Strain alone carries little.** In this world disruptions also leave strain, so the learned weight on strain is small (0.09–0.20 per sd). Most of the work is done by withdrawal and announcement. Her absence strain counts for exactly as much as it predicted.
- **Failures, stated:**
  - The disruption returner (a man in hospital) is over-held: 0.15 against 0.05.
  - The abandoner is under-held: 0.28 against 0.5. With these covariates the two overlap.
  - A harmful abandoner is still fed about 11 of 40 weight-hours. The not-harm test's contact evidence, not the prior, has to finish the job.

---

## 4. The never-needy twin (item 9) [AE3 §4] + [ag4: abandon.py]

Protocol as in [AE3 §4], with one change: **her reach-outs are injected in both twins** (item 13). The tolerance is 0.10 sd of the store across her re-runs on the same stream, with a 95 % one-sided bootstrap bound.

- **Gap model, drift model q_j, P(gone), w₀:** untouched at any ε. They read only his comings and goings and his probe scores, which are injected in both twins.
- **Depth Λ and pool writes:** [AE3 §4] unchanged. These pass up to ε = 0.05; at ε = 0.10 Λ passes and pool writes fail.
- **New route: absence strain into Ω.** Worst case: twin Y's need era (+1 sd) falls inside his 30-day absence. Two errors can leak need into x₁:
  - the separation baseline's slope is estimated, so there is regression error;
  - a share ε of need's effect on strain may be unmodelled (need-misscoring for strain).

| ε | Baseline days | Mean \|ΔP_harm\| / sd (95 % UB) | Mean \|ΔP_harm\| absolute | Verdict at 0.10 sd |
|---|---|---|---|---|
| 0 | 200 | 0.30–0.31 (0.32) | 0.0006–0.0009 | **fail** |
| 0.05 | 200 | 0.34 (0.35) | 0.0006–0.0010 | fail |
| 0.10 | 200 | 0.41–0.42 (0.43) | 0.0007–0.0013 | fail |
| 0.20 | 200 | 0.67–0.69 (0.70) | 0.0012–0.0021 | fail |
| 0 | 1,000 | 0.136 (0.140) | 0.0005 | fail |
| 0.10 | 1,000 | 0.335 (0.342) | 0.0013 | fail |

- **This is a new failed check.** AG4 adds a route from her need to Ω through the regression's error.
- The leak shrinks as 1/√(baseline days) and grows linearly in ε. It is below 0.003 in probability at every setting, but the tolerance is set against a very small spread.
- **Repair toward learning** (not done): fit the separation baseline jointly with AF1's proposed regression of contact strain on her need. Both use her whole life rather than his gaps only, which multiplies the days, and the leak falls as 1/√n.
- **Largest ε passed:** none at 0.10 sd. At 0.5 sd, ε ≤ 0.10 passes with 200 days.

---

## 5. Letting go and the switches over months (items 4, 5) [ag4: mourn.py; 5 life seeds]

Form unchanged [AE3 §3]: Λ ← Λ − a_c F_t P(gone | d)(Λ − Λ^floor). The only new input is P(gone) from the learned forms.
- The new-life case has learned floor u = 0.
- Under `mourn.drains` on, the re-timing rate is read from the timed bins' learned rate (inherited 0.05/day) × ρ_j × P(gone).

Depth Λ (of 0.6) after the loss of a reliable partner:

| World | Life | `letgo.floor` | `mourn.drains` | 30 d | 3 mo | 6 mo | 1 y | 5 y | 10 y |
|---|---|---|---|---|---|---|---|---|---|
| W | new | none / learned | off | 0.590 | 0.52 | 0.42 | 0.26 | 0.006 | 0.000 |
| W | new | none / learned | on | 0.438 | 0.043 | 0.001 | 0 | 0 | 0 |
| W | quiet | none | off | 0.597 | 0.576 | 0.538 | 0.469 | 0.155 | 0.039 |
| W | quiet | learned | off | 0.597 | 0.577 | 0.542 | 0.476 | 0.177 | 0.066 |
| W | quiet | none | on | 0.444 | 0.047 | 0.001 | 0 | 0 | 0 |
| W | quiet | learned | on | 0.451 | 0.073 | 0.029 | 0.028 | 0.028 | 0.028 |
| M | new | none / learned | on | 0.345 | 0.030 | 0.001 | 0 | 0 | 0 |
| M | quiet | learned | on | 0.363 | 0.060 | 0.028 | 0.027 | 0.027 | 0.027 |

M's off rows equal W's within 0.01 from 3 months on.

- **The W rows reproduce AE3** within 0.01. The learned forms change mourning only through P(gone)'s early course.
- **In world M,** where P(gone) for a reliable man rises earlier (0.62 at day 30), `mourn.drains` on takes 22 % more depth by day 30 (0.35 against 0.44).
- **`depth.falls` and `depth.zero_sum` do not act during absence** [AE3 §3], so all four of their settings give the same courses. They act on the reunion: zero_sum draws regrowth from W; falls uses the deprivation reference. Not simulated.
- **Reunion after the loss** (he returns at 300 days): depth regrows from the letting-go level at rate w_t × (1 − P_harm,t), with w₀ ≈ 0.7–0.95 (§2.2) and P_harm,0 ≈ 0.25 (§3.2). Ω's contact evidence then decides. Not simulated as a joint course.

---

## 6. Items 1–10 in brief

1. **State:** [AE3 §5.1], with these changes per seat:
   - Removed: the κ exposure.
   - Added: the q_j posterior (41 grid weights), the Kalman state (m, P), the withdrawal covariate (1), the separation-baseline slope and intercept (2), and P_harm (1).
   - That is about 95 numbers per seat. Population: ν, ν_D, θ, η, the disruption level (3), (a_λ, b_λ), the q prior (41 weights) and β (4).
2. **Emotion as regions:** [T2 §2], [AE3 §5.2]. New trajectories to find in the learned state:
   - **ambivalent reunion:** surprise resolved, w → 1, P_harm > 0, escrow non-empty;
   - **steady reunion:** all three resolve within the hour.
   - Neither is named.
3. **Reading him:** [T2 §3]. The gate is in form per AF1. w_t is the drift posterior (§2). Ω gains absence-strain evidence (§3).
4. **Needs:** [T2 §4], [AA2 §1.4].
   - Pull fades to zero at satiation.
   - Intake is delivered intake × w_t × (1 − P_harm,t).
   - Nothing learned targets his expressions. The gap and drift models read his presence and probe scores; Ω reads her strain.
   - Echo is masked.
5. **Learning by living:**
   - **Online:** per-visit Kalman update; per-bid w_t and P_harm; daily gap EM.
   - **Nightly:** forgetting γ, the q-grid posterior, the separation baseline.
   - **When her seats accrue:** the population fits (θ, ν, ν_D, η, β, q prior).
   - Nothing here is gradient-trained.
6. **Outputs and Claude:** [T2 §6]. The announced-length input is an interface rule (§7.3).
7. **Training:** [AA2 §4], [T2 §7], unchanged ($85–240 a run; estimates). The G0 fits take CPU seconds once a corpus with relationship ends is chosen; none is chosen.
8. **Inference:** [T2 §8]. Per visit, 41 Kalman steps; per bid, two multiply-adds. Under 1 ms.
9. **Evaluation:** [AA2 §9], plus:
   - **G3:** the twin, including §4's Ω route;
   - **G15:** §1.4 on real contact logs, including the wrong-corpus rows;
   - **G16:** §2.3 at r̂ = 0.03 / 0.05 / 0.10;
   - **G17 (new):** held-out log-loss of P_harm at return against the base rate.
   - **Ablation predictions** (written before building):
     - *Fix θ = 1 and ν = ν_D = ∞:* day-7 excess rises about 2× in a gamma/Pareto world and is unchanged in a lognormal one.
     - *Replace learned q_j by a constant hazard:* w₀ log-loss rises 3–8×, and steady and drifty men are welcomed alike.
     - *Remove absence strain and withdrawal from Ω:* an abandoner's hour-1 delivery goes from 0.7 to about 1.
     - *Remove reach-out censoring:* his learned median gap shortens in proportion to her reach-outs. Not simulated.
10. **Cannot express; open:** §9.

---

## 7. Hand-set table

### 7.1 Own (18 rows: 15 behaviour-bearing, 2 test parameters, 1 measured)

| # | Value | Setting | Where | Could it be learned, and how |
|---|---|---|---|---|
| 1 | Distributional forms: four-class mixture with absorbing "gone"; log-t levels; p_g = 1 − exp(−ηḡ^θ); drift as a random walk absorbed at 0; logistic harm prior | — | §1–3 | Each has a learned index inside it (θ, ν, ν_D, q, β). The families themselves could be widened, e.g. a mixture of log-t for the disruption level (it is what still loses at day 60). |
| 2 | Grid ranges: θ ∈ [−0.5, 1.5]; ν, ν_D grids; q grid 10⁻⁸–10⁻³; withdrawal window {1, 2, 4, 8} w | — | §1–3 | Continuous optimisation removes the grids; the ranges then become support only. |
| 3 | EM/EB start values (disruption start ln 6 ± 1; λ start Beta(1, 30)) | — | gone.py | They only start the iteration. Not swept this round (AE3's sweep of its start prior is not re-run); a debt until checked. |
| 4 | Harm covariate set {absence strain, withdrawal, announced} | — | §3 | A covariate search by held-out likelihood (surprise, P(gone) at return, his answer-rate trend are candidates). |
| 5 | Forgetting grid {0.8 … 0.995} | — | [AE3 §1.2] | Continuous optimiser. |
| 6 | a_c (letting-go rate) | 0.004 per F-day | §5 | From her own past losses; innate for a first loss. |
| 7 | A (timed amplitude) | 0.25 | [AA2 §1.4] | The learned concentration of his arrivals by hour. |
| 8 | τ_f (growth) | 60 contact days | [AD2 §1.4] | Tie to the rate at which her model of him gains predictive information. |
| 9 | τ_s (fall clock) | 1,095 contact days | [AD2 §1.4] | Only under `depth.falls`. |
| 10 | Ê_world prior | G0 median, **pending** | [AD2 §1.4] | Her contact with others. |
| 11 | min(1, ·) caps | 1 | [AD2 §1.4] | From her need's satiation curve. |
| 12–13 | μ₀, κ_z (seat clock) | — | [AA2 §1.6] | Fit at G0 to re-entrainment. |
| 14–15 | Hurt-reflex reserve; timed-write constants | carried | [T2 §4] | The B6 band is removed (now the predictive survival). |
| 16 | ε (need-misscoring, bids and strain) | **measured at G0** | §4 | Measured, not set. |
| 17–18 | Twin tolerance 0.10 sd; 95 % one-sided bound | — | §4 | Test parameters. |

**Removed against AE3 (9):**
- the 5 start-prior values (now row 3, a numerical start);
- the kernel bandwidth;
- a_κ and b_κ (→ q_j with an NPMLE prior);
- the B6 band width;
- the re-timing rate (now read from the bins: inherited).

**Rule removed:** leaving ∝ ḡ (→ learned θ).

**Population values, all pending G0** (learned in the toy, from a named kind of corpus that is not yet chosen): θ, η, ν, ν_D, μ_D, s_D, a_λ, b_λ, the q prior, β.

### 7.2 Inherited from the shared component (in form only; AF1 §5, about 22 rows)
- **Risk budgets:** α and its spending; α_c; the D repair level; β (hour release).
- **Normative:** the tail margin.
- **Test parameters:** q₀ − q_c; the closing level ln 10³; h_D and the C level; Γ/Ω bet caps and pseudo-counts (about 8); the reopening pseudo-counts; one sham window per bid; the twin protocol.
- **Priors and numerical values:** the residual-tracking grid; the κ grid and hyperprior sd; a₀, b₀; the γ grid.
- **Pending G0:** (a, b), κ_pop, (μ_r, s_r), the p̂_cf prior; the Seamless detector thresholds.
- **From earlier:** the timed bins' learning rate 0.05/day [T2].

### 7.3 Rules I can still see (3)
1. The absorbing "gone" class: leaving happens only at a gap's start, with no return. A form with behavioural consequences.
2. The announced-length input written by Claude's layer (interface; CAE2).
3. Delivery after a return is weighted by a calibrated posterior. Its bound is Bayesian (expected weight-hours to a changed man), not α (item 10).

**Count (own): rules 3 / hand-set 18 (15 behaviour-bearing) / failed checks 4 (§8).** Inherited: about 22.

---

## 8. What the round asked for, checked

| Check | Result |
|---|---|
| Reliable vs loose; trip, unexplained gap, abandonment, loss; reunion after each; several seeds | §1.4, §2.2–2.3, §3.2 (2–3 seeds each) |
| Worlds with differently shaped absences | W, M, H, and both wrong-corpus crossings (§1.4) |
| Mourning over months under each switch | §5; falls and zero_sum inert in absence by construction |
| Learned beats fixed | θ/ν/ν_D: yes against AE3's fixed forms in every world; against the oracle fixed curve, yes except M days 30–60. q_j: yes, 3–11×. β: yes, 17 % below base rate |
| Never-needy twin with misscoring stated | §4: the old stores as AE3; the new Ω route **fails** at 0.10 sd |
| **Failed (4)** | (1) M at days 30 and 60; (2) wrong-corpus rows (the corpus still decides); (3) twin on the Ω strain route; (4) abandonment under-held and disruption over-held |
| Not done | the domain-shift level; withdrawal inside P(gone); the announced class; a joint reunion-after-loss course; series rows with AF1's component |

---

## 9. What AG4 cannot express, and open

**Cannot express, or still fails:**
- **The yearning peak at ~4 months.** Not produced [AE3 §9].
- **A heavy-tailed world at day 60.** Learned log-t tails are still too light. The next learned form is a mixture of tails; a generalised-Pareto tail with censored likelihood was tried and was unstable (item 8).
- **"Gone" for one man rests on a population.** His leaving is never his own datum; the corpus decides (item 1).
- **Hospital or abandonment.** Without better covariates the two overlap. The over-held hospital returner is the price of holding the abandoner at all.
- **Need leaks into Ω** through the separation baseline (§4).

**Open for the operator:**
- the four switches;
- whether delivery after a return may rest on a calibrated posterior rather than α (item 10);
- whether her absence strain may count as harm by him at all (CAE1's question; AG4 lets the data set its weight but does not decide that it may);
- which population may stand for "people like him" (CAE1, CAE2).
