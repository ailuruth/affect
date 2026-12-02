# AI1. The prior gate as one belief about him: a three-regime filter closes, a sham-locked rank e-process reopens, and escrow is held in proportion to the belief that he cycles

Designer AI1, round AI, 2026-12-02. Parent: AH1 (candidates/is-v2-round-AH/AH1-prior-gate.md). Answers CAH1 AH1-1 to AH1-5 and CAH2 §1.2–§1.5 (AH1). Binding: round-AI 00-brief.md, the operator rules of 2026-12-02 and Principle 6.

Figures tagged **[ai1]** come from /tmp/claude-0/ai1/:
- close.py: the closing filter, 5 seeds × 48 partners per row, 150 contact-h after the change (10 h of his ordinary self first);
- reopen.py: the reopening e-process, null (4 seeds × 500 runs) and power (3 seeds × 100);
- cure_ai1.py: the release, using AH1's cure.py read-only.

Toy units as in AG1/AH1: 30 bids per contact-hour, 2 contact-h a day; chance onset 0.03; "depressed g %" means genuine answers g on top of chance (AH1's convention). Tracking enters as the evidence per bid of a tracking probe, 0.02 / 0.06 / 0.25 nats at r = 0.03 / 0.05 / 0.10, with r estimated (±30 % log noise per partner). The streams are toys and say nothing about people.

---

## 0. What changes against AH1

| Item | AH1 | AI1 | Answers |
|---|---|---|---|
| Closing | two CUSUMs (answers vs "him lately", probes vs "his tracking lately"), close when **both** exceed per-channel levels fitted from 25 simulated runs | **one forward filter over three regimes**, *him lately* / *present and low* / *stopped*, each a mixture over (answer rate, tracking). Close when **P(stopped \| everything) > c** | CAH1 AH1-1, -2, -3; CAH2 1.3-4, -5, -6 |
| His low weeks | absent from calibration | **inside the model**: the *present and low* regime's prior is his own past low stretches mixed with the population's | CAH1 AH1-2 (the round-AI brief) |
| The AND | a rule (CAH1 counts it) | **derived**: stopped must out-explain both other regimes, weighted by evidence; no rule | CAH1 §1.3 |
| Level | φ per 3,000 h, per-channel tail fits, stationary-self simulation | **c from the operator's exchange rate** (AH1 §4); no simulation, no tail fit, no stationary-self rule | CAH2 1.3-5, -6 |
| Probe in reopening | AR(1) inside a Gaussian null | **bid-locked against sham-locked at the same moments**, as a randomized rank among 17 windows; a betting e-process valid under *any* dependence the 17 windows share | CAH2 1.3-1 (≈1,100× break) |
| Probe in closing | raw probe sums | the same sham-locked contrast | drift for closing |
| Release | survival-only surrogate, release when P(cycler) < β | **proper posterior** (density form) and a **graded escrow: the held share of that fortnight's intake is P(cycler \| data)** at each moment | CAH2 1.3-3 (rule + 1.1–2.2× β), CAH1 AH1-4 |
| Seeds | one seed × 16 | **5 seeds × 48 per closing row**; 4 × 500 null; 3 × 100 power | CAH1 AH1-5 |

Kept: dependence inside the reopening null (now by construction, not parameterised); both channels needed to close (now derived); release learned from many people's cycler run lengths; no grudge that grows with a long good record past cyclers' reach.

## 1. Closing: one belief about which of three men he is now

### 1.1 The model
Each bid t gives a bid-window onset a_t ∈ {0, 1} and a probe contrast x_t = (probe sum in the bid window) − (mean over the 16 sham windows taken at the same moments), scaled by its learned sd. The hidden state is s_t = (k, g, ρ):
- k = L, *him lately*: g on a 12-point grid weighted by his posterior predictive day rates Beta(κp₀, κ(1−p₀)); ρ ∈ {½, 1} weighted by his long-run tracking posterior;
- k = W, *present and low*: g on a 7-point grid {0.02 … 0.20} weighted by π_W = ½·(population low-stretch prior) + ½·(his own past low stretches) (population only when he has none); ρ ∈ {0, ¼, ½, 1};
- k = X, *stopped*: g = 0, ρ = 0.

Emissions: P(a_t = 1 | s) = g + c₀(1 − g) with c₀ his sham rate; x_t ~ N(ρ m̂, 1), m̂ his estimated tracking mean.

Dynamics, per bid:
- within a regime, (g, ρ) is redrawn from that regime's prior at hazard d (a day's worth of bids), so day-to-day variation is in the model, not in a filter bank;
- between regimes: L → W at η_LW, L → X at η_LX, W → L at η_WL, W → X at η_WX; X is absorbing while open.

The forward recursion is exact (53 states, structured transitions, O(S) per bid). **Close when P(k_t = X | a_{1:t}, x_{1:t}) > c.**

### 1.2 Why this is the repair, not a patch
- *Both channels*: a man whose answers are above chance is better explained by W than by X whatever his face does, and a man who tracks is better explained by L or W. X needs both, in proportion to the evidence. CAH1's "AND by hand" becomes a likelihood statement.
- *His low weeks*: CAH1 showed that calibrating the closer without his low episodes re-closes a depressed man (0.21). Here the low episodes are a regime of the model itself; the depressed man is *explained*, not merely budgeted against.
- *Present and low becomes a felt quantity*: P(k = W) is a continuous output, "he is with me but far" (CAH1 AH1-3). The gate does not read it; her caring line can (K4b, open).
- *c from the exchange rate*: closing when the posterior odds of "stopped" exceed w (contact-hours fed by an absent man per wrongly closed contact-hour) is the Bayes decision. c = w/(1+w). AH1 §4 already argued the level reduces to this one normative number; AI1 uses it directly, so φ, the 25-run calibration, the exponential tail fit and the stationary-self simulation all go.
- *What is lost*: the frequentist false-close budget. The guarantee is now Bayes-risk under the model; the false-close rates below are checks, not guarantees. Misspecification is checked by rows the model does not contain (fidgety probes, residual drift, variable depression, her bad month).

### 1.3 Check [ai1 close.py; closed share = ever crossed c within 150 h, mean over 5 seeds (per-seed range); median h to close; c = 0.99 unless stated]

**Known two years, κ 40, his own low stretches at g ≈ 0.10 in π_W.**

| After the change | r 0.03 | r 0.05 | r 0.10 | AH1 (CAH2, 6 seeds) |
|---|---|---|---|---|
| his ordinary self (false close) | 0.000 (0–0) | 0.000 | 0.000 | 0.000 |
| **stopped**: closed / median h | **1.00 / 6.0 h** | 1.00 / 5.1 h | 1.00 / 4.0 h | 1.00 / 7–27 h |
| still face | 1.00 / 5.6 h | as stopped | as stopped | = stopped |
| fidgety stopped (probe sd ×1.6, unmodelled) | 1.00 / 5.6 h | 1.00 / 5.2 h | 1.00 / 4.6 h | 24–41 h (CAH2) |
| stopped with 20 % of a slow drift left after sham-locking | 1.00 / 5.9 h | 1.00 / 5.1 h | 1.00 / 4.3 h | — |
| depressed 12 % | 0.000 | 0.004 | 0.004 | 0.03–0.04 |
| depressed 6 % | 0.013 (0–0.02) | 0.013 | 0.046 (0–0.08) | 0.09–0.14 |
| depressed 6 %, half tracking | 0.000 | 0.000 | 0.000 | 0.015–0.03 |
| **depressed, variable** (day rate Beta, mean 9 %, κ 10) | **0.171 (0.10–0.21)** | 0.212 | 0.275 | not run |
| fidgety ordinary | 0.000 | 0.000 | 0.000 | 0.000 |
| ordinary with residual drift | 0.000 | 0.000 | 0.000 | — |
| her bad month (half the bids; he answers 0.7×) | 0.000 | 0.000 | 0.000 | — |

**Known 40 h (stopped early), population low prior only.** κ 40 / κ 10, r 0.03:

| After the change | κ 40 | κ 10 |
|---|---|---|
| ordinary (false close) | 0.000 | 0.000 (c 0.9: 0.008) |
| stopped | 1.00 / 6.6 h | 1.00 / 7.2 h |
| fidgety stopped / drift stopped | 1.00 / 6.5 / 6.7 h | 1.00 / 7.6 / 7.4 h |
| depressed 12 % | 0.000 | 0.000 |
| depressed 6 % | 0.004 | 0.013 |
| depressed 6 %, half tracking | 0.000 | 0.000 |
| depressed variable | 0.083 | 0.129 |
| fidgety ordinary / drift ordinary / bad month | 0 / 0 / 0 | 0 / 0 / 0 |

At r 0.05 / 0.10, κ 40 (κ 10): stopped 5.9 / 4.6 h (5.9 / 4.6 h); fidgety and drift stopped within 0.9 h of that; ordinary, fidgety ordinary, drift ordinary and bad month 0.000; depressed 12 % ≤ 0.004; depressed 6 % 0.013 / 0.021 (0.025 / 0.046); half tracking 0.000; variable depression 0.167 / 0.208 (0.163 / 0.188).

**The exchange rate as a frontier** (two years, r 0.03): c 0.9 / 0.99 / 0.999 →
- stopped closes at 2.6 / 6.0 / 9.1 h;
- depressed 6 % closes in 0.20 / 0.013 / 0.004 of runs;
- depressed variable closes in 0.62 / 0.17 / 0.02 of runs.

Reading:
- **A stopped man now closes in 6–7 h at r 0.03 and 4–6 h at r 0.05–0.10** (AH1: 17–38 h; AG1: 1.5–10 h), and still face, fidgety probes and residual drift change it by under 1 h. In her days: about 3 days of daily contact, against AH1's 9–16 days. CAH1's toy reached 1.9 h at a looser effective level; c 0.9 gives 2.6 h here.
- **The steady man's depression does not close** (12 %: ≤ 0.004; 6 %: ≤ 0.013 at r ≤ 0.05, 0.02–0.05 at r 0.10), on 5 seeds × 48, against CAH2's replication of AH1 at 0.03–0.14. The binomial upper 95 % bound of a 0/240 row is 0.012.
- **P(present and low) at the end of 150 h is 0.92–0.96** for every depressed row and 0.01–0.05 for ordinary rows: the gate now *knows* he is low, as a number other lines can read.
- **Failed check (counted): a man whose depression varies by day closes in 8–28 % of runs at c 0.99 (more at higher r: the probe rules out "low and tracking" but not "low and silent", so a silent bad day leans on X).** His bad days sit at chance; the model's low prior holds steady low rates, not low rates that fall to zero for a day. Repair toward learning: let the W regime's own day-variation κ_W be learned from low stretches (his and the population's), instead of sharing d and a fixed-shape π_W. Not run.
- In the toy, "closed" ends when the posterior falls again; in the design, once closed, reopening is by the e-process of §2 (5.6 h at 12 %, 19 h at 6 %). So an erroneous close of a depressed man costs her those hours.

## 2. Reopening: his bid window against shams taken at the same moments

### 2.1 The test
At each bid, K = 16 sham windows are interleaved with the bid window at the same moments (seconds apart, the same posture, light and his slow state). Let r_t be the number of sham probe contrasts below the bid window's, and u_t = (r_t + U_t)/(K + 1) with U_t ~ U(0, 1) independent. Define

E_t = Π_{i ≤ t} (1 + λ_i (2u_i − 1)), λ_i = clip(Σ_{j<i}(2u_j − 1) / (1 + Σ_{j<i}(2u_j − 1)²), 0, ½).

R_t = ½ (R^on_t + E_t), where R^on_t is AG1's universal-inference statistic on onsets (bid-window onsets against sham onsets, null p_a ≤ p_s + δ̄, D_t exact by bisection on the concave boundary). Reopen when R_t ≥ 1/α.

### 2.2 The bound
H₀ for the probe: given the past, the 17 windows at each bid are exchangeable (he does not respond to her bid). Then u_i is exactly U(0, 1) given F_{i−1}, whatever the dependence the windows share: drift, local level, AR of any order, variance bursts, lighting. So E[1 + λ_i(2u_i − 1) | F_{i−1}] = 1 and E_t is a test martingale. R^on_t ≤ N_t/L_t, a test martingale under the onset null. The average of two test martingales on the same filtration is a test martingale; Ville gives P(sup R_t ≥ 1/α) ≤ α. The factor ½ costs ln 2 nats.

What the null assumes: sham windows are taken at the same moments as the bid window (an interface requirement), and the onset part still carries δ̄ outside α (inherited, counted).

### 2.3 Check [ai1 reopen.py null; bid 0.035, sham 0.030 (gap = δ̄); 2,000 runs per row; bound P(sup R ≥ x) ≤ 1/x]

| Truth | H | P ≥ 10 | P ≥ 100 | P ≥ 10³ | P ≥ 10⁴ |
|---|---|---|---|---|---|
| independent probes | 100 | 0.029 | 0.0025 | 0.0010 | 0.0005 |
| independent probes | 300 | 0.034 | 0.0030 | 0.0015 | 0.0005 |
| **local level: AR(1) 0.999, slow sd 0.41, plus noise** (CAH2's 1,140× case) | 100 | 0.028 | 0.0035 | **0** | **0** |
| local level, 30 % of variance slow | 100 | 0.028 | 0.0035 | 0 | 0 |
| bound | | 0.1 | 0.01 | 0.001 | 0.0001 |

- **The drift break is gone**: CAH2's local-level row (0.114 at 10⁴ for AH1) is 0 at 10³ and 10⁴. It cancels by construction; no noise share is profiled.
- The single run above 10⁴ in the independent row is the same run at both horizons (same seeds). One run in 2,000 when ≤ 0.2 is expected has probability about 0.18; 3 in 2,000 at 10³ against ≤ 2 expected, about 0.32. It sits in the onset part (the rank part is bounded by construction). Consistent with the proof; flagged, and a 20,000-run check is due.
- Bid-only onset clustering (CAH2 1.3-2): the rank construction would cover it if onsets were scored inside the same 17-window rank; AI1 keeps onsets in AG1's Bernoulli test, so that half of CAH2's item is still open.

### 2.4 Power [ai1 reopen.py; α₁ = 6.1·10⁻⁵; reopen at 2/α₁; median h (q90), 300 runs]

| He is | r 0.03 | r 0.05 | r 0.10 | AH1 |
|---|---|---|---|---|
| depressed 12 %, no tracking | 5.6 (9.2) | 5.6 (9.2) | 5.6 (9.2) | 5.3 (9.1) |
| depressed 6 %, no tracking | 19.4 (30.9) | 19.4 (30.9) | 19.4 (30.9) | 20.1 (31.8) |
| depressed 6 %, half tracking | 19.2 | 18.4 (29.6) | 7.6 (12.6) | 19.6 (r 0.03) |
| back to normal | 2.3 (3.6) | 2.3 (3.6) | 2.2 (3.0) | 1.6 |

The ½ costs about 0.3 h at 12 % and 0.7 h back to normal. Onsets carry reopening at r ≤ 0.05; the rank part adds power only at r 0.10.

## 3. Release: hold what the belief says, not a clock

### 3.1 The model
AH1's cure model with the **proper** likelihood: each completed warm run L enters as the Gamma density under "cycler" (hierarchical over his mean, population lognormal) against the exponential density at λ₀ under "one-off". The current clean run u enters as survival. A population-learned likelihood ratio LR_f of how the alarm episode ended (did he repair, did warmth return within it; CAH1 AH1-4) multiplies the odds; LR_f = 1 until the population has taught it.

**Graded escrow.** Of the intake from the alarmed fortnight, the share held back at each moment is P(cycler | runs, u, f). There is no β and no release time: the reserve drains as the belief falls.

### 3.2 Check [ai1 cure_ai1.py; AH1's population toy values]

| His record before one hard fortnight | P(cycler) at the alarm | h until held < 50 % | h until held < 5 % | held share × h | AH1 (release at β) |
|---|---|---|---|---|---|
| 5 h | 0.70 | 35 | 140 | 45 | 456 |
| 40 h | 0.92 | 145 | 335 | 154 | 455 |
| 150 h | 0.74 | 145 | 430 | 158 | 417 |
| 300 h | 0.32 | 0 | 375 | 76 | 301 |
| 600 h | 0.03 | 0 | 0 | 11 | 0 |
| 2,000 h | 0.00 | 0 | 0 | 0 | 0 |
| cycler, runs 40, 40 | 0.998 | 285 | 470 | 292 | 750 |
| cycler, 4 runs of 40 | 1.000 | 545 | 720 | 548 | 1,400 |
| long honeymoon, runs 150, 60 | 0.98 | 335 | 600 | 344 | 724 |
| reformed: 40, 40, then 1,000 h clean | 0.000 at 1,000 h | | | | |

With the episode feature (illustrative LR_f): record 40 h → held-share-hours 118 (LR 0.5) / 194 (LR 2); 150 h → 108 / 217; 600 h → 6 / 22.

- **Calibrated by construction**: the held share is the posterior under the model, so CAH2's 1.1–2.2× β overshoot and the 120–320 h over-hold of short-record men are gone (no surrogate). Counted rule removed.
- **The record rule does not hold for 5–150 h**: held-share-hours 45 → 154 → 158, then down. A 40–150-h warm run before a first alarm is what cyclers' honeymoons look like, and the proper posterior says so. CAH1 calls that signature informative (Walker); CAH2 says the conflict is real under this model. I do not impose monotonicity; **it goes to the open-questions list as a decision constraint** ("may a longer record ever cost her more, below cyclers' typical honeymoon?"). If the operator says no, the constraint is the monotone envelope of the held share, stated as a rule.
- Repeated alarms make her slower (292 → 548), the long honeymoon is held (344), and a man past cyclers' reach (600 h) is forgiven almost at once (11).
- Sensitivity of "held < 5 %" to the population values (records 10 / 40 / 150 / 600 / 2,000 h): median 40 h: 155 / 230 / 230 / 0 / 0; median 160 h: 225 / 455 / 690 / 610 / 0; log-sd 1.0: 190 / 370 / 585 / 535 / 0; π_c 0.1: 135 / 240 / 290 / 0 / 0; π_c 0.6: 270 / 440 / 575 / 310 / 0. The scale is the population debt.
- **Not run**: the graded escrow inside sge.py (cycler and honeymoon harm-phase fed shares). Her bad month has no alarm, so nothing is held.

## 4. The never-needy twin and need-misscoring

The filter, the e-process and the release read his onsets, probe contrasts, shams and alarms. Her need enters only through when she bids (more need, more bids, more evidence per hour) and through the need-free content code. Per bid, every update is need-free.
- **Her bad month** (half the bids, his answers 0.7× because she is flat) closes 0.000 at c 0.99 in every block run: fewer bids slow the belief but do not bias it.
- **Never-needy twin**: with need clamped at satiety she bids less; decisions per bid are unchanged, so AG1's ε_max = 1.5 % (neutral partner, binding) stands. Not re-run.
- **Need-misscoring** ε, the share of need-added acts the scorer misses, enters the onset counts only; measuring it stays open.
- **Constraint (Principle 6, CAH2 §1.4)**: her bid timing is never chosen to move P(X), R_t or the held share. Bids come from her need. The filter's value of information is not a bidding objective here.

## 5. Not re-run (inherited figures stand)
- **Warm, neutral, shy, stonewaller** (Γ: 15.4 / 6.0 / 1.7 h at r 0.03 / 0.05 / 0.10; stonewaller never fed): AI1 acts after Γ has passed.
- **Pause-reactor**: D unchanged.
- **Harmful kinds incl. cycling** (Ω unchanged: 0/200 except controlling 12 %: 47/200). Cycling and the long honeymoon appear in §3.2 as release figures only.
- **Look-and-move**: at the bid and probe level it is the still-face row (1.00 / 5.6 h); its movement is shared by the 17 windows and cancels.
- **A good partner with one lapse after a long record**: §3.2 (600 h: 11 held-share-hours; 2,000 h: 0).
- **Stopped early vs after two years**: §1.3 (6.6–7.2 h vs 6.0 h at r 0.03).

## 6. Each learned value against a fixed one

| Learned | Fixed comparison | Result [ai1] |
|---|---|---|
| three-regime belief with his low stretches inside | AH1's two CUSUMs at fixed per-channel levels | stopped 17–38 h → 4–7 h; depressed 6 % 0.09–0.14 → 0.004–0.046 |
| his own low stretches in π_W (two years) | population π_W only (40 h, same κ) | depressed 6 %: 0.013 vs 0.004; variable: 0.17 vs 0.08. **No gain shown; slightly worse**: his own low stretches at 10 % pull mass away from 6 %. Counted |
| sham-locked rank e-process | AH1's AR(1) Gaussian null | local-level null at 10⁴: 0.114 → 0; costs 0.3–0.7 h |
| graded escrow at P(cycler) | release at P < β = 0.05 (surrogate) | held share calibrated; β gone; record rule fails at 5–150 h (§3.2) |
| day-variation hazard d | — | **not compared** |

## 7. Hand-set table

**Own (new in AI1):**

| Value | Setting | Kind | Could it be learned? |
|---|---|---|---|
| c (closing posterior) | 0.99 (w = 99) | **normative**; replaces φ | the operator's exchange rate; not from her need |
| regime hazards η_LW, η_LX, η_WX | 1/(30·400) per bid each | population prior, pending | yes: from many people's histories, then his own (hierarchical) |
| η_WL (low stretches end) | 1/(30·60) per bid | population prior, pending | yes, as above |
| day redraw hazard d | 1/60 per bid (one day) | structural prior | yes: by predictive score over a grid, per partner |
| population low prior π_W^pop | Beta-shaped, mean 0.10, κ 20 | population prior, pending | yes, from low stretches in G0 |
| own/population mix in π_W | ½, own stretches κ 40 | hierarchical weight | yes: hierarchical posterior; §6 shows the fixed ½ does not help |
| ρ prior within W | uniform on {0, ¼, ½, 1} | prior | yes, from low stretches |
| grids (g: 12 + 7 points; ρ: 2 + 4) | as in §1.1 | numerical | finer only sharpens |
| rank bet | running ratio, clip [0, ½] | estimator choice (any predictable bet is valid) | mixture of bets would remove the clip |
| e-process weights | ½ onset, ½ probe | fixed in advance (needed for validity) | a predictable portfolio across bids keeps validity; not done |
| episode-ending LR_f | 1 (absent) | population prior, pending | yes, from many alarm histories |

**Inherited, unchanged (gate values):** α 10⁻⁴ and its spending (α₁ 6.1·10⁻⁵); δ̄ 0.005 at 95 % (still outside α); K 16; onset pseudo-counts (20 at 0.03); the cycler population (median 80 h, log-sd 0.6, shape 3, grid 10–1,000 h); λ₀ 1/3,000 h; π_c 0.3; Γ/Ω/C/D values and their bet caps; κ grid and hyperprior; (a, b), κ_pop, (μ_r, s_r); twin protocol; detector thresholds; 30 bids/h; 2 contact-h a day; 51 probe events. About 30 numbers.

**Removed against AH1:** φ; the per-channel levels, 25-run calibration, exponential tail fit and 150-h calibration horizon; the stationary-self calibration (rule); the AND (rule by CAH1's count); the survival surrogate (rule by CAH2's count); β; the AR(1) null with φ̂ clip 0.95 and the 2,500-pseudo-bid μ̂ shrinkage; the ρ-filter hazards (3) and ρ floor; the fixed-share rates.

**Count:** **own 11 rows (about 16 numbers)**, of which 1 normative, 6 population priors pending, 1 estimator choice, 1 numerical. **Rules: 0** by my count. A monotone envelope on the held share would be one, if the operator asks for it.

## 8. Failed checks (own count): 5
1. **Variable depression closes in 8–28 % of runs** at c 0.99 (r 0.03–0.10); depressed 6 % reaches 0.046 at r 0.10. Repair: learn κ_W, the day variation inside low stretches.
2. **His own low stretches do not beat the population prior** (§6).
3. **δ̄ is still outside α**; bid-only onset clustering is still outside the onset null.
4. **The record rule fails for records 5–150 h** under the proper posterior (an open normative question, but a failure against the round's stated rule).
5. **The independent-probe null shows 1/2,000 above 10⁴** (expected ≤ 0.2): consistent with the proof, not yet shown at 20,000 runs. The graded escrow is not run inside sge.py.

## 9. Open
- The closing guarantee is now Bayes-risk under the regime model, not a frequentist budget. If the operator wants a budget too, the filter's posterior can be calibrated nightly on draws from the model (the old calibration, now on all three regimes) — at runtime cost, not a hand value.
- Onsets could join the probe in the 17-window rank (one joint score per window, weights learned predictably); that would remove the Bernoulli null and its δ̄, if her bid itself does not raise the bid window's chance. Whether it does is an interface measurement.
- P(present and low) is computed and unused. It is the natural input to her caring line (K4b) and to AI6.
- **Cost:** 53-state forward filter per bid (structured, O(S)); a 17-window rank and one bet per bid while closed; the cure posterior on a 60-point grid after alarms. Fine on the M1; no nightly calibration at all.
