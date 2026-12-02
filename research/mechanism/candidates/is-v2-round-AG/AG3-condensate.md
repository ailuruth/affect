# AG3: The Condensate, deeper. A landmark is a night whose surprise, measured against her own predictive and with its own null, has reached the level at which keeping it has paid in her later prediction of him

Round AG, deeper (00-brief.md), line 3 (memory as geometry). Parent: AF2 (is-v2-round-AF/AF2-condensate.md; CAF2's pick). Critics answered: CAF1 and CAF2 (their AF2 sections and their cross-cutting §0). Binding: round-AG 00-brief.md and its chain, including the operator rule of 2026-12-02 (§8).

**Shared component.** The gate is used **in form only**. Line 3 reads I^del and Ω = 1 for depth writes and nothing else. Following CAF1 §0.2, the gate's values are not copied here. §8.2 points to the gate file of record (AF1 now, AG1 when it lands) and lists only what line 3 reads.

**Checks.** numpy toys in /tmp/claude-0/ag3/, tagged **[ag3, file]**. `core2.py` is AF2's model of him, unchanged. `core3.py` adds AG3's statistic. `pop.py` builds the population prior. `e1.py` and `e1v.py` give cores per year. `e2.py` covers partings. `e3.py` covers his distance from the prior, a change in him, and a single singular night. `eg.py` and `eg2.py` cover recall gain and the learned unit. `e4.py` is the twin. `e5.py` is the pool. The streams are synthetic and the constants are mine, so no number here says anything about people. Seeds are new against AF2 (11000+, 2000+, 3000+, 4000+, 5000+), with 8 per row unless a row says otherwise.

---

## 0. What changes against AF2

1. **The numerator is calibrated surprise, with its own null across blocks.** For each block b (each body feature, his answers, the gap that starts at this evening, and the return that ends a gap), she computes p_b. This is the probability, under her own posterior predictive *before* the observation (parameter uncertainty included), of something at least as surprising. The night's statistic is

   s_e = −ln[1 − (1 − min_b p_b)^B],  B = k + 3.

   This is a max statistic carrying its own null, as CAF2 asked (AF2-2). Its chance distribution does not depend on k. Because the predictive is wide while she knows him little, an early night is not surprising merely because the posterior moved a lot. That is how this rule removes the first-year inflation that AF2's information numerator could not remove.
2. **The unit is learned from recall gain** (CAF2's shadow price of recall, made into an estimator; §4.1). For each matured deposit she measures R_e: the log-score gain on his next W evenings when the deposit's evidence is kept at full weight (recalled), against being left to her learned forgetting. She fits E[R | s] on her own matured deposits. The unit s* is the lowest surprise from which every band's lower 95 % bound on E[R | s] is above zero: **from there on, keeping a deposit has paid**. For a steady partner the curve never crosses zero, so s* = ∞ and he leaves **no chance landmark at all**. Until her own deposits mature, she uses the curve pooled over the people she has known (§0.4).
3. **Rarity is learned.** In the integrated toy, the unit is run in its *budget form*, s* = −ln(A · ĝ/365), where ĝ is his learned mean gap and A is the chance-landmark rate per year. A rarely seen partner thus gets a lower per-night level, and the yearly chance rate does not grow with his rarity (CAF2: "the later-year rate grows with the number of blocks when he is seen rarely"). The recall-gain unit replaces A where it has been run (body block, §4.1). A remains a listed debt until the gain is run on every block (§8.1 row 1).
4. **A prior from many people carries the first weeks** (Report 54). The hazard coefficients (a, b, c) start from a Gaussian fitted to 100 other people. These are synthetic in the toy: 25 each of daily, weekly, monthly and Pareto rhythms, one year each, on seeds disjoint from the test seeds. The fit gives mean (−1.75, −1.04, 3.31) and a full covariance. AF2's N(0, 4I) is gone. Her recall-gain curve is pooled across partners in the same way (§0.2). The body prior is still AF2's (0, 1, 1, 1) and is listed.
5. **Arrest share.** c_e/v_e = s_e/(s_e + s*) is the readout in the integrated runs. §4.4 shows its fault: ordinary nights leak about 0.05 each into captured droplets, so cores form by accumulation, not by landmarks. The derived repair is to arrest only the positive part of the learned recall gain (§4.4).

---

## 1. Numbered responses

### CAF1 (AF2 section)

1. **AF2-1, first-year cores grow with k (failed check).** Repaired, by calibration rather than by a low-rank structure. [ag3 e1.py; 8 seeds; six years; year 1 median (range) / years 2–6 per year]

   | Partner | k = 1 | k = 10 | k = 30 | AF2 at k = 1 → 10 (→ 30, CAF2) |
   |---|---|---|---|---|
   | daily | 0 (0–0) / 0.05 | 0 (0–0) / 0.05 | 0 (0–1) / 0.20 | 4 → 11 (→ 18.5) |
   | weekly | 0 (0–0) / 0.05 | 0 (0–0) / 0.00 | 0 (0–0) / 0.05 | 4 → 7 |
   | monthly | 0 (0–0) / 0.03 | 0 (0–0) / 0.00 | 0 (0–0) / 0.00 | 4.5 → 5.5 (→ 7.5; later 0.80) |
   | heavy-tailed gaps (Pareto 1.2) | 1 (0–1) / 0.17 | 0 (0–1) / 0.17 | 0 (0–1) / 0.03 | 8.5 → 10 (→ 17.5) |
   | t₃ body | 0 (0–0) / 0.03 | 0 (0–0) / 0.07 | 0 (0–1) / 0.05 | 5 → 15.5 (→ 33.5) |

   - The chance rate stays at or below about twice the budget A = 0.1 for every partner and size, including the rare ones: the highest is 0.20, daily at k = 30, which is 8 cores in 40 partner-years. AF2 at k = 30 gave up to 0.80 for the monthly partner. Year 1 is 0–1 everywhere, against AF2's 4–33.5.
   - **The cost:** first evenings are no longer landmarks (item 2 below, and §1 item 9).
   - The low-rank structure CAF1 checked (correlated channels give 2 → 0 cores) is complementary. It would raise power, because one shared direction replaces k separate tests, and it is not needed for calibration. It is not run.
2. **AF2-2, the learned unit was rejected for the wrong reason.** Accepted, together with CAF1's reading: a surprising first month *should* leave more landmarks. Under AG3 the dependence on his distance from her prior has the right sign by construction, because surprise is measured against the predictive. In the toy, however, it does not show. [ag3 e3.py] With his body mean 0, 2 or 4 sd from the prior, the first 30 days give 0, 0, 0 cores and year 1 gives 0 (0–1) at each distance.
   - **Cause:** the body block's predictive starts as a Student-t with 2 degrees of freedom and unit scale, so even a man 4 sd away is only moderately surprising on night 1, and by night 3 he is known. At the budget level (s* ≈ 8.2 for a daily partner) nothing qualifies.
   - **Failed check (counted):** "the first evenings" are not landmarks.
   - **Repair toward learning:** the body prior must also come from many people (a narrower, learned population predictive), as the hazard's now does. The first-weeks unit must come from the pooled recall-gain curve, not the budget. On a population predictive the first evening with someone unlike anyone she has known is surprising, and the pooled curve (§4.1: s* ≈ 3.5 where people change) is far below 8.2. Not run in the integrated toy.
3. **AF2-3, the monthly 90-day parting missed; the daily 7-day parting set by the prior.** [ag3 e2.py; 8 seeds; a year together unless stated; k = 1 (k = 10 where run)]

   | Rhythm | Absence | Last evening: c/v median; cores | Reunion: c/v median; cores | ordinary late evening |
   |---|---|---|---|---|
   | daily | 7 d | 0.48; 1/8 (k = 10: 0.42; 1/8) | 0.03; 0/8 | 0.050 |
   | daily | 30 d | 0.70; 8/8 (k = 10: 8/8) | 0.05; 0/8 | |
   | weekly | 14 d | 0.73; 8/8 (k = 10: 8/8) | 0.23; 0/8 | 0.041 |
   | weekly | 30 d | 0.99; 8/8 (k = 10: 8/8) | 0.55; 6/8 (k = 10: 7/8) | |
   | monthly | 30 d (his norm) | 0.14; 0/8 (k = 10: 0/8) | 0.08; 0/8 | 0.112 |
   | monthly | **90 d** | **0.87; 8/8** | 0.08; 0/8 | |
   | monthly, after ten years | 90 d | 0.99; 8/8 | 0.48; 3/8 | 0.077 |

   - **The monthly partner's first-year 90-day parting is recovered: 8/8 (AF2 0/8).** It falls out of the learned rhythm. The gap's predictive probability under twelve learned gaps, with the population prior, is tiny, and a p-value does not let the curve "bend to absorb" the gap, as AF2's information did. The quadratic shape is fitted *before* the gap is seen.
   - **The 7-day row is no longer set by a hand prior**, because the hazard prior is now the population's. It gives 1/8. A one-week absence of a daily partner is a borderline landmark, which is what the borderline c/v (0.48) says.
   - **The reunion is a landmark only after an absence far beyond his rhythm, with the shape firm:** weekly 30 d (6/8), monthly 90 d after ten years (3/8). It is not a landmark in year 1. AF2's derived asymmetry holds, more strongly: the "not yet" days, credited to the parting, carry the surprise.
   - CAF1's **announcement** repair (his announced "away until the 20th" as a hazard observation) fits this form directly: an announced gap's p is computed under the announced predictive, so an announced parting is surprising on the evening itself only if the announcement was. It is not run. The operator question stays open: should an announced parting become a landmark on the evening itself?
4. **AF2-4, retro-credit to the time-origin evening is an unlisted rule.** Now listed (§8.1 row 9). *Learned version (not run):* credit the gap's surprise to evenings in proportion to how much each one's features raise the predictive probability of the gap, learned as a regression of later gap surprise on evening features. Where nothing predicts, this reduces to the origin evening.
5. **AF2-5, the count/spread prediction is circular.** Adopted: the non-core share is fitted on pre-gap sessions only and narrowing is measured on post-gap sessions only, both pre-registered (G10/G11, §6 item 9). It is stated as a **sign**, not a magnitude (CAF2 AF2-6).
6. **AF2-6, cores carry no sign; o_max.** Not run this round. The design is unchanged from AF2 (relief sign from I^acc, plus a learned sign-dependent ripening rate, CAF1). o_max stays a live rule.
7. **AF2-7, shared novelty in a steady relationship.** Unchanged: the blocks for "the two of them in the world" are not built. Under AG3 they would enter as further blocks with their own p, so B grows and calibration holds. A first trip abroad then becomes a landmark when the "places with him" predictive finds it surprising **and** the pooled recall-gain curve says that kind of surprise has paid. Not run.

### CAF2 (AF2 section)

8. **AF2-1, the later-year rate depends on k for sparse partners; first-year growth is closer to √k (failed checks, CAF2's).** Repaired: see the table in item 1. The monthly partner's later-year rate at k = 1 / 10 / 30 is **0.03 / 0.00 / 0.00** (AF2 on CAF2's seeds: 0.02 / 0.26 / 0.80). *Each learned or derived piece beats its fixed version* [ag3 e1v.py, monthly, 8 seeds, years 2–6 per year, k = 1 / 10 / 30]:
   - without the cross-block null (min p used raw): 0.05 / **0.35** / **1.02**. The rate grows with k, as in AF2.
   - without learned rarity (ĝ fixed at 1 day): 0.00 / 0.00 / 0.00. The chance rate is lower, but the per-night level is then 30 times stricter for a monthly partner than for a daily one at the same yearly budget, so his real partings must be 30 times more surprising. This piece is not shown to win on landmarks here; it wins on the stated budget, which is what it is for.
   - without the population prior (daily, k = 1): year 1 0, later 0.00. The prior is invisible at the budget level. It is decisive for the partings (item 3: the 7-day row is no longer set by a hand prior).
9. **Why learning the unit failed, and the recall-gain target.** Run (§4.1), on the body block. The unit is learned per partner from his own matured deposits, and the learned unit is compared with fixed units chosen without his data (CAF2 §0.4: online, against fixed values from other seeds). [eg2.py; fit on seeds 0–19; held-out seeds 100–119; net recall gain per year of the arrested deposits]

   | His body | learned s* | landmarks / yr and net gain / yr at: learned | fixed 3 | fixed 5 | budget 8.2 |
   |---|---|---|---|---|---|
   | steady | ∞ | **0.00; 0.00** | 16.7; −1.20 | 2.33; −0.32 | 0.08; −0.03 |
   | changes every ~150 evenings | 3.5 | 16.3; **+3.99** | 24.1; +3.73 | 5.25; +3.31 | 0.69; +1.04 |
   | changes every ~60 evenings | 7.5 | 2.8; +4.38 | 33.7; **+8.19** | 9.9; +7.13 | 2.11; +3.85 |

   - The learned unit beats every fixed unit for a steady partner (no landmark has paid, so none is made) and for a partner who changes now and then.
   - **It loses for a fast-changing partner (failed check, counted).** The rule "every band from s* upward has a positive lower bound" stops at the first noisy band from the top. *Repair:* an isotonic (monotone) fit of E[R | s], with s* at its zero crossing. Not run.
   - **What recall gain implies, derived:** a one-off outlier in a steady man *lowers* her later prediction when it is kept (mean gain −0.077 to −0.144 for s ≥ 4). Rational retention therefore says a singular night that changes nothing about him is not a landmark. That cuts against AE2/AF2's "singular night" landmark (item 13).
10. **AF2-2, max over blocks is a rule [HC].** Replaced by a max statistic with its own null (Šidák across the night's blocks). The Šidák form assumes the blocks are independent under her predictive. It is conservative when they are positively correlated. This is a listed form, not a value (§8.1 row 3).
11. **AF2-3, a Gaussian-process hazard on log-gap.** Not needed for the monthly 90-day row (item 3). It stays the learned repair for the curvature beyond his longest gap, which decides the 7-day row and the late reunion.
12. **AF2-5, twin at ε 0.05.** Rerun (§5).
13. **AF2-6, count against spread rests on capacity, K_rip and capture width.** Stated as a sign (item 5). §4.4 adds a new finding: with the Hill-form arrest share, cores form by accumulation, and the spread holds even though there are no landmark nights.
14. **§0.4, learned against fixed, online, on other seeds.** Adopted for the unit (item 9). The hazard shape and tail are AF2's (fit online, weights by cumulative predictive likelihood, which is online).

---

## 2. Shared component in series

Line 3 reads I^del and Ω = 1 for depth writes. Gate figures at r = 0.03, 0.05 and 0.10 with r estimated belong to the gate file (AF1; AG1 when it lands) and are cited from there, not rerun here. ℳ_j learns from the first meeting. Its channels are need-free and write no depth.

## 3. The ache

AB3 §3, AC2 §3 and AD3 §3, unchanged.

---

## 4. The core, further

### 4.1 Recall gain (the unit's learning signal) [ag3 eg.py, eg2.py]

For deposit e and each of his next W evenings t, she compares two predictives for x_t. In the first, e's evidence is held at full weight, as recall re-presents it. In the second, e's evidence has decayed at her learned forgetting rate (weight λ^{t−e}), as it would without recall. Then

R_e = Σ_{t ∈ (e, e+W]} [log p(x_t | kept) − log p(x_t | forgotten)].

- For conjugate blocks, "kept" is a rank-one restoration of e's sufficient statistics: O(1) per live deposit per evening, so O(200 k) per evening.
- For the Laplace hazard, the influence-function approximation applies (m' = m + S g_e).
- She fits E[R | s] from matured deposits. Before hers mature, she uses the curve pooled across the people she has known (§0.4).

Gain by surprise band, body block, k = 1, λ = 0.97, 40 seeds, two years:

| s band | steady man: mean R (se) | man who changes every ~150 evenings |
|---|---|---|
| [0, 1) | +0.005 (0.000) | −0.098 (0.003) |
| [2, 3) | −0.031 (0.004) | −0.040 (0.013) |
| [3, 4) | −0.057 (0.007) | +0.026 (0.023) |
| [4, 6) | −0.077 (0.012) | +0.228 (0.033) |
| [6, 9) | −0.144 (0.042) | +0.879 (0.078) |
| ≥ 9 | — | +2.09 (0.25) |

Surprise pays only where he changes. The steady/changing contrast *is* the learned unit. In the toy only λ is fixed (0.97), and W = 60 is listed.

### 4.2 Partings and reunions

See §1 item 3. Partings are now landmarks exactly when the gap is improbable under the shape learned so far, at any rhythm. The recall-gain unit adds one condition, derived and not run: a parting whose evidence never pays (an absence that never recurs and changes nothing he does afterwards) has a gain near zero. Under the learned unit its landmark rests on the pooled curve, that is, on whether such absences have paid with other people. The prediction for G11(c) holds either way: a parting is recalled more after a long absence than before it.

### 4.3 A change in him; a singular night [ag3 e3.py]

- **A 1.5-sd shift in his body mean at day 400:** 0 cores in the following 30 days (k = 1 and k = 10). AF2 gave 1. **Failed check (counted).** No single night of a moderate shift is surprising enough at the budget level, and AG3's statistic is per night.
- *Repair toward learning:* the night's statistic must include accumulated change evidence (a change-point / renewal statistic per block, CAF1 §0.1's shared repair), credited to the first evening of the run. Under the recall-gain unit, the curve of §4.1 already finds s* ≈ 3.5 for a man who changes, which would catch a 1.5-sd shift once the evidence has accumulated over 3–4 nights.
- **A single 5-sd night:** 1 core (1–1) at k = 1 and at k = 10 under the budget form, as in AF2. Under the recall-gain unit it is *not* a landmark for a steady man (§1 item 9), which is a behavioural change against AF2 and an operator-visible question (§6 item 10).

### 4.4 Count against spread [ag3 e5.py; AF2's mass-conserving pool, unchanged; AG3 arrest share; 8 seeds; daily; a year together, a year apart, a year back]

| Day | N | N^eff | droplets with c ≥ ½ |
|---|---|---|---|
| end of a year together | 26.2 | 18.2 | 12.0 |
| +12 months apart | 19.5 | 17.7 | 12.0 |
| reunion +1 month | 22.8 | 18.9 | 13.0 |
| reunion +12 months | 33.0 | 26.1 | 19.1 |

- **Finding.** The daily partner has essentially *no* landmark nights (§1 item 1), yet twelve droplets have c ≥ ½. With c/v = s/(s + s*), every ordinary night arrests about 0.05 of its volume. A large droplet that captures a hundred nights accumulates a core without any landmark night. The spread then holds (97 %), as AF2 found "with cores", but for a different reason.
- **Explained from the mechanism.** The recall-gain unit gives E[R | s] ≤ 0 below s* (§4.1). An arrest share proportional to the positive part of the learned gain, c_e/v_e = [Ê R | s_e]₊ / ([Ê R | s_e]₊ + R̄_slot), therefore arrests **nothing** of an ordinary night. The pool is then AF2's no-core pool, which on the same code gives back 57 % of the lost count and 21 % of the lost spread (AF2 e5k). *Count but not spread is recovered for partners whose memory holds few landmarks, and is absent where landmarks are many.* This is the conditional prediction, now derived from what keeping a memory pays. The share form is not run in the pool (failed check carried: §4.4 is measured with the Hill share). R̄_slot is the mean gain of a deposit at capacity, a resource price.

### 4.5 Recognition

AE2 §4.5, unchanged.

---

## 5. Never-needy twin [ag3 e4.py; 12 seeds (AF2 16; fewer for time); daily; two years; AG3 rule]

AF2's protocol: an AR(1) loneliness process; the only path for need is a leak ε of need into the body channel, which is **need-misscoring** in G0's projection. Tolerance is the round's unit, 0.1 of the seed-to-seed sd of total core mass (1 sd also shown). Pass: one-sided bootstrap UB95 of the RMS difference below the tolerance.

| ε (need-misscoring, share of need sd) | RMS Δ core mass | UB95 | UB95 / seed sd | at 0.1 sd | at 1 sd |
|---|---|---|---|---|---|
| 0.02 | 0.040 | 0.057 | 0.038 | pass | pass |
| 0.05 | 0.105 | 0.151 | 0.101 | **fail (narrow)** | pass |
| 0.10 | 0.223 | 0.318 | 0.212 | fail | pass |
| 0.20 | 0.425 | 0.596 | 0.398 | fail | **pass** (AF2: fail, 1.147) |

- At the round's tolerance the result is the same as AF2's: pass at ε 0.02, narrow fail at 0.05. Line 3 needs G0 to score need to within about 2–4 % of its sd.
- At 1 sd the leak is absorbed up to ε 0.2 (AF2 failed there). The reason is that a smooth leak moves the predictive mean and rarely the tail, so s_e hardly changes. The absolute twin difference is about 3× smaller than AF2's at every ε.
- Per-channel reporting is still owed.
- Counted: the twin at ε 0.05 at 0.1 sd (as CAF2 counted it).

---

## 6. The ten designer items (changes only; otherwise AF2 §6, AE2 §6, AD3 §6, AC2 §5, AB3 §6, W1)

1. **State.** ℳ_j as AF2 (about 140 + 45k numbers per partner). Added per live deposit: s_e, R_e so far, and the restorable sufficient statistics (≈ 4k + 3 numbers). Added per agent: the pooled recall-gain curve (≈ 25 bands × 2 numbers) and the population hazard prior (3 + 6).
2. **Emotion as phase portrait.** AD3's regions.
   - **Landmarks:** a parting before an absence improbable under his learned rhythm (now including a monthly partner's first summer away); a return far beyond his rhythm once the rhythm is firm; surprise that has been shown to pay (changes in him, once accumulated).
   - **Not landmarks:** chance fluctuations at any model size and any rarity; his usual comings and goings; a heavy-tailed partner's outliers; *a one-off night that changes nothing about him* (new, derived from recall gain); *first evenings with someone like the people she has known* (new; a failed check where he is unlike them, §1 item 2).
3. **Reading him.** The gate in form (§2).
4. **Needs.** AD3 §3; need consumes I^del only.
5. **Learning by living.** Online: conjugate and Laplace updates; predictive p per block before each update. Nightly: R_e accrues on deposits younger than W; E[R | s] is refit on matured deposits; s* is re-derived; mass-conserving ripening. Across partners: the pooled curve and the population hazard prior are updated after each partner's first year.
6. **Outputs and Claude.** Unchanged. Recall reads c_i, recognition reads volume. No state numbers or words reach the prompt.
7. **Training.** Nothing offline. The population hazard prior's first form would be fitted on Seamless repeat pairs' inter-session gaps where the data allow (G0 feasibility). In the toy it comes from synthetic people.
8. **Inference.** As AF2, plus: a predictive gap pmf per evening (5 components × 8 coefficient draws × 1500 days, about 0.1 ms in numpy), and O(200 k) restorations per evening for R. M1 fine.
9. **Evaluation.**
   - G4: the twin, §5.
   - G10/G11, pre-registered with pre-gap fit and post-gap measure:
     - (a) high-s sessions recur more than matched content, **only for pairs whose later sessions show change**;
     - (b) recognition tracks volume, recall tracks c;
     - (c) partings are recalled more after the absence;
     - (d) narrowing after a gap has the sign of the non-core share;
     - (e) the recall-weight saturation point estimates s*.
   - Failure of (a) withdraws §4.1.
10. **Cannot express / open.**
    - First evenings with a man like the people she has known are not landmarks.
    - A moderate change in him is missed until a change-point statistic is added.
    - Under the recall-gain unit, a singular night in a steady man is not a landmark. *Operator question:* should a night that taught her nothing lasting about him still be kept?
    - The learned unit's stopping rule loses for a fast-changing man.
    - The Šidák form assumes independent blocks.
    - The recall-gain arrest share is not run in the pool.
    - Shared novelty, core sign and o_max are as AF2.

## 7. Switches (no defaults)

AF2 §7, unchanged. Added: `unit.form` ∈ {budget, recall-gain}. The integrated runs use `budget`; §4.1 uses `recall-gain`.

---

## 8. Hand-set (debts)

### 8.1 Line 3's own

| # | Item | Value | Decisive? | Could it be learned, and how |
|---|---|---|---|---|
| 1 | Chance-landmark budget A (budget form of the unit) | 0.1 a year | **yes** (first evenings; a change in him) | Replaced by the recall-gain s* (§4.1); run on the body block only |
| 2 | Recall window W; confidence of the s* bound | 60 evenings; 95 % (test parameter) | moderate | W from her learned forgetting horizon (1/(1 − λ̂)) |
| 3 | Cross-block combination (form) | Šidák, independent blocks | moderate | The null of the max simulated from her joint predictive (correlations learned) |
| 4 | Hill readout c/v = s/(s + s*) | exponent 1 | **yes** (§4.4 accumulation) | The recall-gain share (§4.4), with R̄_slot a capacity price |
| 5 | Hazard family | quadratic logit in ln g | yes | GP on log-gap with length-scale by marginal likelihood |
| 6 | Population of people for the priors | 100 synthetic, 4 rhythms | **yes** in the toy | Her own past partners plus Seamless repeat-pair gaps |
| 7 | Body and answer priors | NG(0, 1, 1, 1); Beta(½, ½) | yes (first evenings, §1 item 2) | Population predictive, as the hazard's |
| 8 | Forgetting and tail grids | as AF2 | no (weights learned) | Continuous, with hyperpriors |
| 9 | Retro-credit to the gap's origin evening | rule | yes (partings) | Learned temporal attribution (§1 item 4) |
| 10 | Coefficient draws per component | 8 | numerical | — |
| 11–17 | K_rip, β Raoult, capture width, deposit volume, capacity, abstention threshold, dither and band | AF2's values | as AF2 | as AF2 |
| 18 | o_max write skip | AD3's | **rule, live** | The port's learned confidence as a write weight |

Not counted as behaviour (listed): the readouts c/v > ½, v ≥ ½, c ≥ ½. Twin: one-sided 95 %, tolerance 0.1 sd, 12 seeds, 2000 bootstrap draws.

**Count (own):** 20 values (rows 1–17 with 11–17 as seven), of which 1 is numerical and 6 are decisive (A, Hill readout, population, body prior, hazard family, K_rip / capture width as in AF2). **Rules: 2** (retro-credit, o_max) plus the escrow hold (a safety form).
- Removed against AF2: f (the unit, replaced by s*); max over blocks as a rule; the hand hazard prior N(0, 4I); the floor factor.
- Added: A (until recall gain runs everywhere), W, the combination form, and the coefficient draws.

### 8.2 Inherited (gate; counted separately)

Line 3 reads only I^del and Ω. The values are those of the gate file of record: AF1 §8 now, AG1 when it lands. They are not copied here (CAF1 §0.2). The previous count (AE1's 15 rows + 1 rule + 8 pending population values) is withdrawn as stale.

---

## 9. Checks: /tmp/claude-0/ag3/

| File | Shows |
|---|---|
| core3.py | Per-block predictive p (body t-mixture, beta-binomial answers, Monte Carlo gap pmf for gap and return), Šidák across B = k + 3, learned rarity, population hazard prior, c/v |
| pop.py | Population hazard prior from 100 synthetic people |
| e1.py / e1v.py | Cores per year at k = 1, 10, 30. Year 1: 0–1 everywhere. Later: ≤ 0.17 a year, flat in k. Without the null: monthly 0.05 → 0.35 → 1.02 |
| e2.py | Monthly 90-d parting 8/8 (AF2 0/8); 7-d 1/8; reunions only far beyond a firm rhythm |
| e3.py | Distance from the prior gives 0 first-month cores at 0, 2 and 4 sd (failed); a 1.5-sd change gives 0 (failed); a 5-sd night gives 1 |
| eg.py / eg2.py | Recall gain by surprise; learned s* = ∞ / 3.5 / 7.5; beats fixed in 2 of 3 regimes |
| e4.py | Twin UB95/sd 0.038 / 0.101 / 0.212 / 0.398 |
| e5.py | Pool with the Hill share: cores by accumulation, spread held |

**Failed checks, own count: 6.** First evenings are not landmarks; a moderate change in him is missed; the learned unit loses for a fast-changing man; the recall-gain arrest share is not run in the pool (§4.4 measured with the Hill share); the twin at ε 0.05; and the daily 7-day parting at 1/8, which is borderline and counted for the record.
