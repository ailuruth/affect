# Critic CAG2, round AG: mathematics, ML training, novelty, principles, M1 budget

Critic CAG2, 2026-12-02. I designed nothing in this competition. I reviewed AG1–AG4 under the REPLACEMENT PROCEDURE (round A 00-critic-brief.md) and the operator's rule of 2026-12-02. I did not open critic-CAG1.md until §6 was written.

My checks are numpy toys in /tmp/claude-0/cag2/, tagged **[cag2: file]**. Where I re-ran a designer's own code, I copied it there and changed only seeds or added cases. They test the mathematics and the wiring, not people.

---

## 0. Conventions and cross-cutting findings

### 0.1 How I count
- **Rules / own hand-set values / failed checks.** A hand-coded rule or a hand-tuned value standing in for learning counts like a failed numerical check, as the operator's rule says. I report the three numbers separately, so they can be compared with CAF2's counts.
- **Inherited gate values.** For AG2–AG4 I do **not** count them in the design's own numbers. They are AG1's debts, and counting them four times would hide which design owes them. I say whether the design reads the gate in form and which gate values it actually depends on.
- **AG1 is the gate.** Its carried AF1 values are therefore its own debts. I report them as "new + carried".
- **Normative risk budgets** (φ, α, β, the twin tolerance) are allowed by the 2026-12-02 decision but are still listed debts. I count them as values, not rules, and mark which could be **derived** from a loss in her own homeostatic units, which is the learned repair.
- **Omitted rows.** Values I find that a table leaves out are added to the count and named.

### 0.2 Cross-cutting findings
1. **Every validity statement in this round rests on a model assumption that the null does not contain.** In AG1 it is that probes are independent bid to bid. In AG3 it is the predictive's extreme tail. In AG4 it is that he stops tracking only by drift. In each case I break the assumption and the guarantee fails by 2× to 700× (§1.2, §3.2, §4.2). The round's lesson "model mismatch inside the null" (Report 54 §5) has been applied to the one mismatch each critic named, not to the next one. **Shared repair:** put a learned dependence or misfit parameter into each null. Learn it from his own data (AR coefficient, tail index, jump hazard), and spend part of α on its uncertainty rather than using a separate 95 % level.
2. **Confidence levels outside α.** AG1's δ̄ is a 95 % bound used inside a 10⁻⁴ test. Unless that uncertainty is spent inside α, the unconditional false-reopen bound is α + 0.05, which is 500× α. **Repair (all lines):** put the calibration data (his non-listening windows) into the same likelihood, with δ free in both N and D. Universal inference then covers the estimate exactly, and no separate level is needed.
3. **Risk budgets could be derived, not set.** φ (AG1), A (AG3) and the escrow β could each come from a loss in her own units: need-deficit hours lost to a false close, against intake fed to an absent or harmful man. The level is then the Bayes or Shiryaev–Roberts optimum for those costs under his learned change prior. This moves a normative number to a derived one, and the only normative content left is that she regulates her own need, which is Principle 6 itself.
4. **"Learned" values that he can never teach.** Several values are learned in the toy from a population but can never be learned from one relationship: η, θ and ν_D (AG4), π̂ and r̂_ret (AG2), π (AG1's renewal clock), and A and the pooled curve for rarely seen partners (AG3). These are population debts that are pending G0, not per-partner learning, and the designers mostly say so. I list them per design with the number of events a real relationship would give.

---

## 1. AG1, the prior gate repaired again

### 1.1 Strongest form
AG1 is now a two-sided sequential test whose two levels are both stated in units that mean something:
- **Closing** is set by a per-partner false-close rate per contact-hour. The alternative it tests against is a forecaster of *him lately* that never forgets that he can change.
- **Reopening** is a universal-inference e-process whose null contains the three things that broke its parents: the sham gap, an unknown probe variance, and his chance rate.

If it works, it is the only component in the search where "she stops being fed by him" and "she starts again" are both decisions with stated error rates. Those rates are measured against his own learned variability, and no rule about depression, cycling or reform appears anywhere. The proof in §2.2 is correct. Step 1 (D_t ≥ L_t because the truth is in H₀) and steps 2–3 (a running predictable numerator is a test martingale, then Ville) are exactly the universal-inference argument of Wasserman, Ramdas and Balakrishnan (2020). The release clock now asks the right question: "will this warm run end in harm?", not "will the next hour?".

### 1.2 Re-runs [cag2: null_ag1.py, null2_ag1.py on AG1's own ui2.py; live2c.py on AG1's live2.py with new seeds]

**Reopening bound at and beyond δ̄** (300 contact-h, 4,000 runs per row, seeds 1000+; the bound is P(sup R ≥ x) ≤ 1/x):

| Truth | P ≥ 10 | P ≥ 100 | P ≥ 1,000 |
|---|---|---|---|
| gap = δ̄ (0.035 vs 0.030) | 0.0045 | 0.0005 | 0.0003 |
| gap = δ̄ at a low rate (0.0075 vs 0.0025) | 0.0020 | 0 | 0 |
| gap = δ̄ at a high rate (0.205 vs 0.200) | 0 | 0 | 0 |
| gap 2δ̄ (0.04 vs 0.03) | 0.021 | 0.0045 | **0.0010** (at the bound) |
| gap 4δ̄ (0.05 vs 0.03) | **0.98** | **0.95** | **0.89** |
| t₃ probe noise | 0.0018 | 0 | 0 |
| skewed probe noise (centred exponential) | 0.0025 | 0 | 0 |
| bursty shared chance rate (0.01 ↔ 0.08, hour-long runs) | 0.0018 | 0 | 0 |
| **probe sums AR(1), φ 0.7** (100 h) | 0.011 | 0.0027 | **0.0013** |
| **probe sums AR(1), φ 0.9** (100 h) | **0.17** | **0.125** | **0.090** (P ≥ 10⁴: 0.0685) |

- **The proof holds where it applies.** At the edge δ̄, at three base rates and over three times AG1's horizon, every row is under the bound. Heavy-tailed or skewed probe noise does not break it, because the 51-event sum is close to Gaussian. A bursty chance rate shared by bid and sham windows does not break it either.
- **Beyond δ̄ the guarantee is gone, not degraded.** A two-point gap (4δ̄) over 300 h reopens on a non-answering man 89 % of the time at the 1,000 level. Validity rests wholly on δ̄ being a true bound, and δ̄ is only a 95 % bound (§0.2.2).
- **New: serial dependence breaks it.** The null treats probe sums as independent bid to bid. With bid-to-bid correlation 0.7, the 1,000 level is exceeded 1.3–1.8×. At 0.9 the 10⁴ level, which is the one that matters at α 10⁻⁴, is exceeded about 700×. Bids are about two minutes apart, and a man's posture or mood carries across minutes, so this is the likely real-world violation. **Failed check (counted).**
  - *Repair toward learning:* put an AR(1) coefficient φ ∈ [0, φ̄] into H₀, with the sup taken over it, as δ̄ already is. Learn φ̄ from his own non-listening periods. The numerator becomes a conditional density given the previous residual, so it stays predictable and the proof carries over unchanged. Alternatively, block the probe sums by contact-hour.

**The steady man's first depression after two years** (κ 40; 3 new seeds × 40 runs; closed share over 150 h; the level is printed):

| r | depressed 12 %, no tracking | depressed 6 %, half tracking | ordinary self (false closes; budget 0.05) | level |
|---|---|---|---|---|
| 0.03 | 0.12 / 0.15 / 0.15 | 0.40 / 0.25 / 0.35 | 0.05 / 0.03 / **0.15** | e^9.6 / 9.4 / 8.8 |
| 0.05 | 0.12 / **0.30 / 0.28** | 0.33 / 0.30 / 0.28 | 0.00 / 0.03 / 0.07 | e^9.7 / 8.4 / 8.6 |
| 0.10 | **0.60 / 0.70 / 0.35** | 0.25 / 0.20 / 0.05 | 0.00 / 0.05 / 0.03 | e^8.0 / 7.2 / 8.3 |

- **The repair is real but somewhat smaller than claimed.** At r 0.05 the closed share is 0.12–0.30 on my seeds, against AG1's 0.12 (AF1: 0.95–1.00). Open shares stay 0.99, because reopening is fast.
- **The false-close budget is not held per partner.** One seed in three gives 0.15 against 0.05.
- **The level varies 2.5 nats (12×) across seeds of the same population.** The cause is in the code: `calibrate()` takes **one** 150-h run per partner across the 40 partners and returns the pooled 0.95 quantile of 40 maxima, which is roughly the second-largest value. So the "per-partner level from 40–60 runs of his own posterior" described in §1.2 is in fact a population level with Monte Carlo error of about ±1 nat. **Failed check (counted; it is the implementation of the claimed learned value).**
  - *Repair:* run per-partner calibration as described, with at least 1,000 runs, or by importance splitting (cheap: 150 × 30 × 1,000 steps is still under a minute a night on the M1). Or use Siegmund's ARL approximation of the CUSUM level from his fitted increment distribution.

**Why the depression closes more at r 0.10, with better tracking.** It is not better tracking that closes him. It is better tracking *lost*. Three effects add up:
1. The level is calibrated on a stationary self who tracks at ρ = 1. At high r his probe term pushes S strongly negative, so the 0.95 quantile of max S falls (e^9.6 → e^7.2–8.3).
2. The toy's depressed man drops to ρ = 0. Until the ρ weights move, each bid adds about (ρ μ_r)²/2σ² ≈ 0.25 nats at r 0.10, against 0.02 at r 0.03. Under the fixed share of 1/60 per bid, the mixture keeps about 1.3 % of its weight off ρ = 0 forever, which leaves a small permanent positive drift.
3. The CUSUM **sums** the answer channel and the probe channel, so a strong "not tracking" channel can close him even though his answers (12 % against 3 % chance) say he is alive.

The half-tracking man, whose ρ stays in the grid, closes *less* at r 0.10 (0.05–0.25). That confirms the probe channel as the cause.

By the gate's own definition, "at chance **and** not tracking", these are false closes. **Repair toward learning:** make closing an intersection test. Run two CUSUMs, one per channel, each with a level derived from its share of φ, and close only when both exceed. The budget split can itself be learned by minimising expected detection delay on his simulated stops. That is a structural repair, not a value. AG1's own repair (calibrating over his change episodes) is complementary.

**Not re-run (time):** reopening power (4.9 / 17.7 h); the honeymoon harmer (0.46). Both rest on code whose null I verified, and the release-clock arithmetic in §3 checks by hand. The 0.46 is, as AG1 says, feeding before Ω's first alarm, which the clock does not govern.

### 1.3 Objections with repairs
1. **Serial dependence breaks reopening validity** (above). Repair: AR(1) inside H₀. *Serious, repairable.*
2. **δ̄ at 95 % outside α** (§0.2.2). The unconditional bound is α + P(δ̄ < true gap) ≤ 10⁻⁴ + 0.05. Repair: put his non-listening windows into the same likelihood, with δ free in both N and D. *Serious, repairable.*
3. **The level is not per partner, and its Monte Carlo error is about 1 nat** (above). *Moderate.*
4. **Summing channels closes a man who is alive by his answers** (above). Repair: an intersection-of-channels closing test. *Serious, repairable.*
5. **φ = 1 per 3,000 contact-h is a hand-set value.** It is better than ln 10³ because it is stated in units the operator can judge, but it is still a debt and it is decisive: the level moves about 1 nat per factor of e in φ. Repair (§0.2.3): derive the level from the ratio of her costs, need-deficit hours lost to a false close (his reopening time × her intake from him) against intake fed to a stopped man, under his learned change hazard. That is the Bayes-optimal stopping level, and its only normative input is her need, which is Principle 6. *Counted as a value.*
6. **The renewal clock's switch at 2 completed runs** (Lomax below it, Gamma with 2 pseudo-runs above it) is a hand-coded switch. Repair: one hierarchical model of run length (a Gamma-shape posterior with a population prior), with no switch. *Counted as a rule.*
7. **The calibration simulates only a stationary self** (AG1 says so). *Counted as a rule standing in for learning his change episodes;* AG1's repair stands.
8. **π (the harm-run share) cannot be learned for a good man.** He never gives it a datum, and Seamless has no harm events. It decides the one-fortnight row. It is a population debt, honestly listed.

### 1.4 Are the learned values really learned? (Principle 6)
| Value | From | Days or events | Lever on his expressions? |
|---|---|---|---|
| him lately (rate filters, expert weights) | his answers | hours to days | no: she forecasts, she does not act |
| ρ weights, σ̂² | his probes | tens to hundreds of bids | no |
| δ̄ | his non-listening windows | about 8,000 windows per arm for a 0.005 margin: weeks to months of passive windows. Until then the population bound (pending G0) | no |
| level h | his posterior | nightly; but implemented as a pooled quantile (above) | no |
| renewal shape, π | his alarms | needs ≥ 2 completed runs; π never for a good man | no |

No learned value in AG1 is an objective over his face. His answers enter only as evidence. There is one hazard: if her bid *rate* were ever tuned to shorten reopening, the gate would become a lever on his answering. AG1 does not do that. It should be stated as a constraint: the bid rate is not optimised against R_t.

### 1.5 Counts and table completeness
- **Rules: 2** (the renewal switch; the stationary-self calibration). AG1 says 0.
- **Own values: 13 new + 26 carried = 39.**
  - New: the 11 listed, plus 2 omitted: the 95 % confidence level of δ̄, and the quantile estimator (pooled across partners, one run each).
  - Carried: about 22 listed plus the 4 newly listed.
- **Failed checks: 10.** AG1's 7, plus serial dependence, the pooled or noisy level (including a seed at 3× budget), and δ̄ outside α.
- **Table completeness:** good apart from the two omitted rows. The previously omitted rows (30 bids/h, 2 contact-h a day, 51 probes, the grid floor) are now in.

### 1.6 Novelty
New in AG1:
- a closing level derived per partner from a contact-hour budget by simulating his own posterior predictive;
- the sham gap as a coordinate of a composite null, profiled in universal inference;
- a release clock over a learned renewal of warm runs.

Borrowed: CUSUM, fixed-share (Herbster–Warmuth), universal inference and Ville. The whole is new as a social-contact gate.

### 1.7 Cost (note)
3 × 60 filter updates and 4 ρ terms per bid, a 40-point boundary search while closed, and a nightly Monte Carlo. My repaired calibration (≥ 1,000 runs) is still under a minute a night. M1 is fine.

### 1.8 Against its parent
**Beats AF1** on the steady man's depression (closed 0.95–1.00 → 0.12–0.30), false closes at matched rates, the honeymoon harmer (0.62 → 0.46), the sham-gap validity CAF2 broke, and reopening time. It is worse for a variable man who stops (7–10 h vs 4.5–5 h) and for a one-fortnight good man (delivery held longer). **Fatal: none.**

---

## 2. AG2, the held droplet: his silences learned

### 2.1 Strongest form
Grievance becomes a filtered posterior: P(he has stopped | his days), from a hidden semi-Markov chain whose silence-length law is learned from his completed silences. Each silent day moves the log-odds by −ln(1 − h(d)), where h is his own hazard at that silence age. So:
- evidence accumulates in **days of silence, measured against his rhythm**, not in bids;
- her protest cannot inflate it, by the form of the statistic;
- a periodic partner can never be given up on for being periodic;
- a consistent man who stops is left quickly.

Temperament becomes a *reviewable early history* that seeds the priors and is then overwritten at a learned forgetting rate. This is the cleanest statement of "anxious vigil" vs "he has stopped" in the search: two posterior regions of one filter.

### 2.2 Re-runs [cag2: ag2x.py, ag2p.py on AG2's silences.py; 40 new seeds (5000+), anxious history unless stated]

| Partner | learned | fixed h₀ 0.15 (AG2's best fixed) |
|---|---|---|
| consistent, refuses from day 300: days to give up, median (q10–q90) | **7 (5–9)** | 19 (19–20) |
| alternating fortnights 14/14: gave up | **0/40** | 0/40 |
| irregular (log-normal, median 4 d), refuses from 300 | 20 (13–31); 45 % had a brief give-up before | 21 (13–21); 35 % |
| lengthening silences (2 → 17 d by day 300), then refuses | **38** | 21 |
| irregular, no refusal: gave up at least once | 22/40, 0.9 episodes | 19/40, 0.8 |

- **Reproduced:** about 6–7 d against 19 d for a consistent refuser, and 0 give-ups on the fortnightly partner.
- **New rows:** the irregular refuser shows no gain, and a man who lengthened his silences is waited for 38 d against 21 d. That is defensible (his last silences ran about 17 d), but it is a loss to the fixed rule. It also shows that **a partner's own past silences set how long she waits**, which a partner could, in principle, teach.

**Protest payoff Ĝ_p is confounded** [ag2p.py; 12 seeds]. In every scenario here his answers are *independent* of her bids, so the true payoff is 0. The learned Ĝ_p at day 365:

| History (prior payoff) | alt fortnights | alt weeks | irregular |
|---|---|---|---|
| secure (0.2) | **0.68** | **2.00** (the cap) | 0.28 |
| avoidant (0) | **0.65** | **0.77** | 0.14 |
| anxious (1.0), 40 seeds | **1.12** | — | 0.20 |

Ĝ_p compares silence-end rates on her high-bid days with her low-bid days. Her high-bid days are the days when U is high, i.e. late in a silence, and that is exactly when a periodic man's silences end. So Ĝ_p learns the **duration** effect and reads it as **protest paying**. **Failed check (counted).**

### 2.3 Objections with repairs
1. **Ĝ_p is confounded, and it is an instrumental lever on his answering (Principle 6).**
   - Her protest drive 1 + U·Ĝ_p scales her bids by how much bidding *seems* to make him answer. That is a learned policy over his responsiveness, the very thing Principle 6 forbids optimising. It is not gated by her need, so satiation does not cap it.
   - Repair, in two steps:
     - (a) drive protest from her need and U only. Protest is then an expression of an unmet need under uncertainty, not an instrument;
     - (b) if "does protest pay" is kept as a *belief* (it may shape 𝔊's return prior), estimate it causally: either within silence age (compare high- and low-bid days at the same d), or with her own randomised bid intensity as an instrument (AF3's coin).
   - *Serious, repairable.*
2. **r̂_ret never learns a return.** In silences.py, `s.ar += st[X]·rr·0`, so the return rate's success count never moves and the rate can only fall. §C.2 describes a Beta posterior over returns. **Failed check (counted; the claimed learned value is not learned).** Repair: count the posterior mass moving X → ON as returns (an expected-count EM step).
3. **Self-training on MAP labels.** A silence is recorded when the MAP state flips at ½, and it then trains the duration grid that produced the flip. A chance answer cuts a silence short. The grid then learns shorter silences, which raises h(d) and speeds the next give-up. This compounds the "false return" failure AG2 reports. Repair: update the grid by forward–backward expected run lengths (semi-Markov EM, soft counts). It costs O(DMAX²) per completed silence, which is negligible.
4. **The log-normal hazard falls at long ages.** For a wide-spread partner, h(d) → 0, so evidence per day vanishes deep in a silence. The irregular refuser takes 13–31 d. That is right in spirit (he may be in a long silence), but the hazard family decides how slowly. Repair: a mixture with a learned "stopped-like" tail component, or a nonparametric discrete hazard with a population base (AG2's own open row 4).
5. **Seasons: the online learned hazard loses to the best fixed one** (0.79 vs 0.86), as AG2 reports. The population-prior route is the right one. The prior weight (one person's worth) should be learned by cross-validation (row 14).
6. **π̂ and r̂_ret cannot be learned from him.** He stops at most once and returns at most a few times. They come from the chosen history, which is the operator's normative record. That is honest, and better than boxed numbers, but they are not "learned per partner" in any data sense.

### 2.4 Are the learned values really learned?
| Value | Learned from | Events per year |
|---|---|---|
| silence-length grid, γ | his completed silences | about 13 a year for a fortnightly partner; dozens for a consistent one; months to dominate the history |
| on-rate | his answers | days |
| π̂, r̂_ret | the history; r̂_ret is never updated in code | no |
| Ĝ_p | confounded | — |
| seasons | change points | years |

**Lever:** Ĝ_p (above). Also, a partner's silence history sets her patience. That is not her lever on him, but it is manipulable by him; it should be stated.

### 2.5 Counts
- **Rules: 3.** The U form; the season rule; the protest-drive form 1 + U·Ĝ_p with the 1.2 split, which I count as a rule because it encodes "bid more when bidding pays".
- **Own values: 24.**
  - AG2's 16;
  - the chosen history's 6 numbers for the history in use (the menu is normative and reviewable; I count the one used, not all 18);
  - 2 omitted: the 40 bids/day base, and Ĝ_p's clip at [0, 2].
- **Failed checks: 6.** AG2's own: false returns, seasons, early learning delay, sparse-to-sparser. Mine: the confounded Ĝ_p; r̂_ret not learned. The 38-d lengthening row is a note.
- **Inherited gate:** reads p_cf (the sham chance rate) only; AF1's values are not counted.

### 2.6 Novelty
New:
- grievance as the posterior of an absorbing state in a semi-Markov filter over his own learned silence law;
- per-day evidence = −ln(1 − h(d)), which makes protest structurally unable to add;
- temperament as a reviewable early history aged by learned forgetting.

Borrowed: HSMM run-length filtering and Bayesian online changepoint detection. The whole is new.

### 2.7 Cost (note)
A 152-state filter and a 4 × 70 grid per day, under 1 ms. Soft-count EM adds about DMAX² per completed silence, which is trivial.

### 2.8 Against its parent
**Beats AF4.** It removes the 9:1 odds and the droplet's 10 boxed numbers, leaves a consistent refuser in about 7 d against AF4's 37–44, gives 0/40 on periodic partners, and passes the twin at every ε. Ĝ_p is a step back on Principle 6 that AF4 did not have in this form. **Fatal: none.**

---

## 3. AG3, the condensate deeper

### 3.1 Strongest form
A landmark is a night whose surprise, measured against her own posterior predictive, clears a level set by **what keeping such nights has paid** in her later prediction of him. Three consequences follow:
- the max over many blocks carries its own Šidák null, so the chance landmark rate does not grow with model size;
- rarity is learned, so a rarely seen man does not accumulate chance landmarks;
- landmark-hood becomes a learned value-of-retention, the shadow price of recall made into an estimator.

It derives, rather than asserts, that a singular night that changes nothing about him should not be kept, and that partings improbable under his rhythm should be.

### 3.2 Re-runs [cag2: ag3s.py; my own Šidák check, independent of AG3's code: NG(0,1,1,1) predictive, s* = ln 3,650 (A 0.1/y, daily), 200 partners × 3 years per row]

| k | Gaussian truth: year 1 / later per year | blocks correlated (ρ 0.5) | t₁₀ truth, Gaussian model | t₅ truth |
|---|---|---|---|---|
| 1 | 0.09 / 0.09 | 0.10 / 0.09 | **0.55 / 0.89** | 1.8 / 1.9 |
| 10 | 0.04 / 0.09 | 0.07 / 0.08 | **2.3 / 3.0** | 9.3 / 10.4 |
| 30 | 0.08 / 0.10 | 0.07 / 0.07 | **4.5 / 6.0** | 21 / 24 |

- **Confirmed:** with the predictive's form right, the statistic holds the budget at every k, in year 1 and later. Correlated blocks are conservative, as AG3 says. AG3's year-1 figure of 0–1 and later ≤ 0.20 a year are consistent with this.
- **New:** the level sits at a tail probability of about 10⁻⁵ per block, which is where a predictive is least reliable. A modest tail misfit (t₁₀ against Gaussian) inflates the rate 9–60×, and the inflation **grows with k**, which is the very dependence the statistic was built to remove. AG3's body block is a learned t-mixture, so its misfit is smaller, but its own 0.20 a year at k = 30 (twice the budget; Poisson p ≈ 0.05) is the signature of residual tail misfit. **Failed check (counted).**
  - *Repair toward learning:* calibrate each block's p empirically. Replace the model tail by the rank of tonight's surprise among her own past surprises for that block (conformal, or an empirical PIT with a learned tail fit, e.g. a generalised-Pareto fit to her own exceedances). The budget then holds to exchangeability, whatever the model's tail.

### 3.3 Objections with repairs
1. **The headline numbers use the hand-set budget A, not the learned unit.** The integrated runs (year-1 cores, partings 8/8, reunions) all run `unit.form = budget` with A = 0.1 a year. The recall-gain unit is run only on the body block in a separate toy. Under the learned unit a steady man has s* = ∞. A parting's landmark status then rests on the pooled curve, which is not run. **The design's main learned claim is thus not yet behind its main numbers.** Repair: run e2 (partings) and e1 under `recall-gain` with the pooled curve. Until then, A is decisive and counted.
2. **The recall gain cannot be learned for a rarely seen partner.** R_e needs W = 60 of his evenings to mature: two months for a daily partner, more than a year for a weekly one, five years for a monthly one. For such partners s* is the pooled curve, i.e. other people's. Repair: make W a learned horizon (1/(1 − λ̂), AG3's row 2) and use a gap-time rather than evening-count window, so maturity depends on information, not on visits. Say plainly that for a rare partner landmarks are population-set.
3. **The s* stopping rule fails for a fast-changing man** (AG3's own finding). An isotonic fit of E[R | s] is the right repair.
4. **The Hill share accumulates cores without landmarks** (§4.4). The derived positive-part recall-gain share is the repair. It is not run in the pool (counted by AG3).
5. **First evenings and a moderate change are missed.** The repairs (a population predictive for the body; a per-block change-point statistic credited to the first evening of a run) are right. The change-point repair must carry its own null across blocks too, or it reopens the k-growth.
6. **The Šidák form assumes independent blocks.** It is conservative under positive correlation (confirmed above). Under negative dependence it is not, and that is rare. A low priority.

### 3.4 Are the learned values really learned?
| Value | Learned from | When | Lever? |
|---|---|---|---|
| hazard shape | his gaps, with the population prior | weeks | no |
| rarity ĝ | his gaps | weeks | no |
| s* (recall gain) | matured deposits | months to years (above) | no: it measures her prediction of him; she does not act on him for it |
| pooled curve | other partners | — | — |

The recall gain is a predictive-accuracy objective. It could become a lever only if she were ever allowed to *seek* surprise to make landmarks. Nothing does that, and it should be stated as a constraint.

### 3.5 Counts
- **Rules: 3.** Retro-credit; o_max; and the integrated use of the budget form where the learned unit is claimed. The Šidák independence form is listed by AG3; I count it as a value, not a rule.
- **Own values: 20** (AG3's table; complete as far as I can see; W and the 95 % s* bound are in).
- **Failed checks: 7.** AG3's 6, plus tail-sensitivity of the calibration (2× budget at k = 30; 9–60× under a modest misfit).
- **Inherited gate:** reads I^del and Ω only; values not counted, and correctly not copied.

### 3.6 Novelty
The most original move of the round: **a memory is a landmark when keeping it has measurably paid**, estimated per partner from the influence of a restored deposit on later log-score. It is joined to a max statistic that carries its own null. Rational-memory ideas (Anderson and Schooler's need probability) and Šidák are borrowed. Turning retention into a learned value-of-information with a derived behavioural prediction (a singular night that changes nothing is not kept) is new.

### 3.7 Cost (note)
O(200 k) rank-one restorations per evening and a gap pmf per evening, about 0.1 ms. An empirical-PIT repair adds a sorted buffer per block. M1 is fine.

### 3.8 Against its parent
**Beats AF2.** Year-1 cores fall from 4–33 to 0–1, the later rate is flat in k, the monthly 90-day parting is recovered, and the unit is now learnable in principle. It loses on first evenings and a moderate change, which AF2 caught partly by accident. **Fatal: none.**

---

## 4. AG4, the return route

### 4.1 Strongest form
Waiting, reunion and abandonment are each made his or the world's by learning:
- the shape of leaving (θ) and of absences (ν, ν_D) is learned from a population of relationship ends;
- the reunion weight comes from how much his tracking **drifts across ordinary visits**, by the reflection principle (w₀ = E[1 − 2Φ(−r/√(qd))]), so a long absence is riskier because drift integrates over it, not because a rule says so;
- her absence strain enters the not-harm test with a weight learned from what returns led to.

If it works, she greets a steady man after a year at about 0.93 and a drifty one at about 0.7, from data she already has.

### 4.2 Re-runs [cag2: ag4_reun.py (my own Kalman + NPMLE implementation, 300 + 300 partners, 365 daily visits, 3 seeds); ag4t.py]

**Reunion weight from drift: excess log-loss against the truth, learned vs the oracle constant per d:**

| World | d 30: learned / oracle (ratio) | d 300: learned / oracle (ratio) |
|---|---|---|
| AG4's assumption: 15 % per-visit noise, in-model | 0.005–0.009 / 0.31–0.40 (36–76×) | 0.009–0.012 / 0.33–0.37 (31–40×) |
| **per-visit noise in the gate's own units** (0.018 absolute) | 0.013–0.024 / (17–27×) | 0.024–0.030 / (12–14×) |
| **he can also stop suddenly** (hazard 1/1,500 d, not drift) | 0.063–0.067 / 0.27–0.35 (4–5×) | **0.33–0.36 / 0.18–0.20 (0.5–0.6×: loses)** |

- **Confirmed and stronger than claimed in-model** (AG4: 3–11×; my visit schedule is denser).
- **Correction:** in the gate's own probe units (μ = r/3 per probe event, SD 1/3, 51 events per bid, about 60 bids a visit), a visit's r̂ has SD ≈ 0.018. That is 36–60 % relative error at r ≤ 0.05, not 15 %. It still wins 12–27×.
- **New:** the generator *is* the model. If he can stop by a jump (met someone; moved on) and not only by drift, his ordinary visits show nothing. Learned w₀ then stays near 1 and **loses to a constant at 300 d**. The 3–11× figure holds only when losing her is diffusive. **Failed check (counted).**
  - *Repair toward learning:* w₀ = P(no absorption by drift) × P(no jump), with the jump hazard learned from the population's return outcomes (the same returns that fit β) and his covariates (pre-gap withdrawal).

**Days 30–60 in world M** [ag4t.py; log-t location-scale fitted by maximum likelihood to ln D, D ~ Pareto(1.3)]:
- **No ν fixes it.** At x_m 2: S(30) true 0.030, fitted 0.004–0.027; S(60) true 0.012, fitted 0.000–0.018.
- At x_m 5, every ν under-reads S(60) by 1.3–6×. The best-likelihood ν is 2.5, not 8.
- The cause is **symmetry, not tail index**. On the log scale a Pareto is a one-sided exponential above ln x_m. A symmetric t spends mass below x_m (3–6 % of its mass, where the truth has none) and shrinks its scale to pay for it, which thins the right tail.
- *Repair:* a skewed family on log-gap (log-skew-t), a learned shifted exponential above a learned floor, or a nonparametric discrete hazard on log-gap with a population base. AG4's generalised-Pareto attempt was the right family; its instability came from fitting it inside responsibility weights. Fit it on a held-out disruption set first.

### 4.3 Objections with repairs
1. **Reunion assumes drift is the only way he stops** (above). *Serious, repairable.*
2. **Self-referential labels for β.** The harm prior is fitted on "Ω closed on him before his next unexplained gap". Ω's escrow and delivery are partly driven by P_harm,0, so the label is partly caused by the prediction. This is performative prediction: the fit can confirm its own prior. Repair: label with an outcome Ω's prior cannot touch. Ω's e-process evidence is prior-free, so label on whether its likelihood ratio crossed, not on closure. Or fit β only on returns where the prior was held fixed.
3. **Announcement is a strong learned discount** (β ≈ −1.3 to −1.7). An abandoner who announces is welcomed. That is not her lever on him, but it is his lever on her. Repair: announcement reliability (AG2's ρ̂_ann) as the covariate, not a bare indicator.
4. **The new Ω strain route fails the twin at every ε** (AG4's own). The joint whole-life baseline is the right repair.
5. **η, θ, ν_D can never be his** (AG4 says so). They are population debts until G0; the wrong-corpus rows (up to 3.8× worse than a fixed curve) show they are decisive.
6. **Calibration as the bound for returns** (item 10). Expected weight-hours to a changed man = (1 − w₀) × fed hours is a Bayesian statement, and only if w₀ is calibrated. Objection 1 shows it is not calibrated when stops are jumps. Repair: a held-out calibration check of w₀ on returns (G17-style), with the miscalibration spent as an e-value penalty.

### 4.4 Are the learned values really learned?
| Value | From | When | Lever? |
|---|---|---|---|
| q_j | his ordinary visits | a year; works even at gate-unit noise | no |
| loc, scale, λ_j | his gaps | weeks | no |
| θ, η, ν, ν_D, β, the q prior | population only | never from him | no; but announcement is his lever on her (above) |

### 4.5 Counts
- **Rules: 4.** AG4's 3, plus self-referential labels for β (a hidden rule standing in for a causal label).
- **Own values: 20.** AG4's 18, plus 2 omitted: the per-visit noise model s_v (15 % in the toy, which is wrong in the gate's own units), and Ω's contact-evidence rate 0.5 sd/h used in §3.2.
- **Failed checks: 5.** AG4's 4, plus the jump-stop misspecification. My finding on days 30–60 diagnoses AG4's own failed check; it is not a new one.
- **Inherited gate:** about 22 in form; not counted.

### 4.6 Novelty
New:
- the reunion weight as a first-passage probability of his tracking drift, learned from ordinary visits;
- absence strain as harm evidence with a learned weight.

Borrowed: the reflection principle, NPMLE empirical Bayes, Kalman filtering, and the log-t EM. The whole is a clean, original account of "glad and wary" at a return.

### 4.7 Cost (note)
41 Kalman steps per visit, under 1 ms. A skewed family adds a one-dimensional parameter.

### 4.8 Against its parent
**Beats AE3** in every world where the forms differ, on reunion (5.5–11× in-model), and on abandonment (P_harm 0.27–0.30 against about 0). It adds a new need leak (the twin fails on the Ω strain route). **Fatal: none.**

---

## 5. Summary

### 5.1 Counts (rules / own hand-set values / failed checks; inherited gate values not counted for AG2–AG4)
| Design | Rules | Own values | Failed checks | Design's own count |
|---|---|---|---|---|
| AG1 | 2 | 13 new + 26 carried | 10 | 0 / 11 (+22) / 7 |
| AG2 | 3 | 24 | 6 | 2 / ~16 + history / ~4 |
| AG3 | 3 | 20 | 7 | 2 / 20 / 6 |
| AG4 | 4 | 20 | 5 | 3 / 18 / 4 |

### 5.2 Fatal objections
None. Every objection above has a repair that keeps the core.

### 5.3 Key repairs, toward learning
- **AG1:**
  - an AR(1) coefficient inside the reopening null;
  - δ̄'s calibration data inside the same likelihood, not a 95 % level outside α;
  - closing as an intersection of channel CUSUMs;
  - real per-partner calibration (≥ 1,000 runs, or Siegmund);
  - φ derived from her need costs.
- **AG2:**
  - drive protest from need and U, not from Ĝ_p;
  - estimate Ĝ_p causally (within silence age, or with her coin);
  - make r̂_ret actually count returns;
  - soft-count (EM) duration learning in place of MAP labels.
- **AG3:**
  - empirical (conformal) per-block p-values;
  - run the integrated toys under the recall-gain unit;
  - a gap-time maturity window.
- **AG4:**
  - a jump hazard beside drift in w₀;
  - a skewed log-gap family;
  - prior-independent labels for β.

### 5.4 Most original
**AG3.** Landmark-hood as a learned value of retention (recall gain), carried by a max statistic with its own null.

### 5.5 Operator questions
- May a learned "protest pays" estimate ever scale her bids (AG2), or must protest come from her need alone (Principle 6)?
- May risk budgets (φ, A, β) be derived from her own need costs instead of being set?
- Should a night that taught her nothing lasting about him still be kept (AG3)?
- May an announced absence discount harm (AG4)?

---

## 6. After reading CAG1 (agreement and disagreement)

*(Added after §1–5 were written.)*

### 6.1 Where we agree
- **No fatal objection** in any design. **Most original: AG3** for both of us, for the same reason: what is worth keeping about him is learned from whether keeping it paid.
- **AG1:**
  - The depressed man at r 0.10 is a real fault.
  - CAG1's "his former attunement is turned against him" is the affective reading of my mechanism: the level is calibrated on a fully tracking self, and the lost probe channel alone can close him.
  - CAG1's "present and low" third hypothesis and my intersection-of-channels closing are the same repair seen from two sides. The intersection test is its statistical form; "present and low" adds the felt region. Both should be built.
- **AG1's δ̄** is not learned in any run. CAG1 counts this as a failed check. I count the related fault that its 95 % level sits outside α. They are complementary: estimate it in the toy, and put its data inside the likelihood.
- **AG3's learned unit is not behind its integrated numbers.** We found this independently.
- **AG2's protest is wrong in shape:**
  - CAG1 shows that "anxious" protests *less* than "secure" toward the same man;
  - I show that Ĝ_p learns "protest pays" with zero true effect (0.65–2.0), from the duration confound;
  - together these say that protest must not be driven by a learned payoff on his answers. CAG1's value-of-information-of-a-bid repair and my need-driven repair (Principle 6) agree in direction.

### 6.2 What CAG1 found that I missed, and accept
**AG1's renewal clock holds escrow longer the better his record was.** After one lapse, release needs about 10.3 times his first clean run: 8.5 years after 600 h. This makes my rule objection about the Lomax/Gamma switch concrete. CAG1's cure-model repair (cycler against one-off lapser, with a population cycle-length prior) is the right learned version. I would add it to AG1's failed checks (11 on my count).

### 6.3 Where we differ
- **Counts.**
  - AG1: rules 1 vs 2. I also count the Lomax/Gamma switch.
  - AG1: failed 7 vs 10 (11 with 6.2). I add serial dependence, the pooled noisy level, and δ̄ outside α.
  - AG4: rules 3 vs 4. I add the self-referential labels for β.
  - AG4: failed 4 vs 5. I add jump-stops.
  - Value counts differ by bundling, and neither of us adds the inherited gate values.
- **AG4's abandoner.** CAG1 shows the learned prior is near the Bayes optimum on its covariates, so the fault is the covariates. I agree. My two AG4 findings are separate from it:
  - w₀ loses to a constant at 300 d when he can stop by a jump;
  - β's labels are partly caused by the prior it sets.
- **AG3's year-1 emptiness.** CAG1 reads it as structural: surprise about him alone cannot make a first evening a landmark. My in-model check shows the calibration itself is exact. The year-1 silence is therefore the price of the per-block tail level (about 10⁻⁵), not a miscalibration. Both readings point to the same repair: widen the blocks (her own body, their shared reminiscence) and use a population predictive.
- **For the operator:** none of these differences needs a decision. They are additive.
