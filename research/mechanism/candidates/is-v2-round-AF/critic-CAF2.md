# Critic CAF2, round AF: mathematics, ML training, novelty, principles, M1 budget

Critic CAF2, 2026-12-02. I reviewed AF1–AF4 under the REPLACEMENT PROCEDURE (is-v2-round-A/00-critic-brief.md) and the operator rule of 2026-12-02. I designed none of them. critic-CAF1.md was not opened until §5 was written.

**How I count.** I mark each hand-coded behaviour rule and each hand-tuned value standing in for learning **[HC]**, and count each like a failed numerical check. Each comes with a repair toward learning.
- **Not counted against a design, but listed:** risk budgets and test levels (α, β, D repair level, confidence levels), as the rule's "how this session applies it" paragraph allows; values *pending G0* with a named data source and a validation test; purely numerical grids whose weights are learned.
- **Inherited shared-gate values are NOT counted against AF2–AF4.** I report them once, under AF1, and give the number each design carries by reference. (CAE1 counted them per design last round; my counts are therefore lower and comparable to CAE2's.)
- I *do* count a test level when my re-runs show it sets behaviour (AF1's closing level).
- For each "learned" value: (L1) is it learned from data in the mechanism as run; (L2) can a real relationship supply that data, and in how many days or events; (L3) can learning it become a lever on his expressions (Principle 6)?

**Re-runs.** All in /tmp/claude-0/caf2/. Own scripts: `ui_mine.py` (AF1 reopening e-process, written from AF1 §2), `kap.py` and `thr.py` (AF1 κ learning, closing and false closes), `ed.py` (AF4 guard evidence against bid count). Copies of designer code with my changes or new seeds: `af3c.py`, `af3d.py` (AF3 world plus three learning repairs), `e1f_mine.py` (AF2's e1f.py with 12 new seeds and k = 30), `guardmore.py`, `guard2.py` (AF4 guard on 30–40 new seeds and new partners), `rlev.py` (AF1/AE1 gate code, neutral partner at three r). All numbers come from toy streams and say nothing about people.

---

## 0. Cross-cutting findings

### 0.1 Validity proofs carry interface assumptions that must be measured at the precision the proof needs
AF1's reopening bound is correct as mathematics (§1). But it holds only if the sham windows have the same chance rate as the bid windows, and only if the probe noise variance is known. My runs show the bound breaks tenfold at a **one-point** sham mismatch (0.06 against 0.05). AF1's validation test (a two-proportion test at 5 %) would need about 8,000 windows per arm to see that gap with 80 % power. **Repair, common to every e-value in the gate:** put the nuisance into the composite null and take the supremum over it: p_a ≤ p_s + δ with δ up to a learned upper bound, and σ² free. Universal inference allows this directly. It costs power and keeps validity.

### 0.2 Speed claims must be compared at matched false-alarm rates
AF1's stopped partner closes in 1.4 h, against the AE1 replica's 2.3 h. Inside the same toy, AF1 also falsely closes his ordinary self in 10–16 % of 150-h runs, against 1–3 % for the replica. At a closing level that gives no false closes, AF1 needs 5.5 h (§1). Each row that reports a detection time should also report the false-alarm rate at that level, or an ROC curve.

### 0.3 On-policy estimands move when her own policy moves
AF3's m̂ is the coin contrast of a *closed* loop. Raising her deferral share moves it (0.91 → 0.76) and moves the lever (+8 % → +15 %, §3). Any learned value that is an on-policy contrast depends on her other settings. A balance tuned at one setting is then a hand balance, even when no number is typed in. **Repair:** learn open-loop (structural) quantities, such as a point-process kernel with the coin delays as the instrument, and derive the closed-loop effects from them.

### 0.4 "Learned" must beat the best fixed value online, not in hindsight
AF4's season hazard is chosen by marginal likelihood over each *whole* run (it says so). That is model selection with the future in hand. AF2's learned unit lost to a fixed one, and AF2 reports it honestly. The round should adopt one rule for learned-vs-fixed checks: the learned value is updated online, and it is compared with the best fixed value chosen on *other* seeds.

---

## 1. AF1, the prior gate repaired

### Strongest form
- His day-to-day spread is his own posterior. The population value becomes only a hyperprior.
- Closing is one mixture CUSUM against his own predictive day-rate distribution, crossed with residual tracking. There is no floor, no quantile and no AND.
- Reopening is a universal-inference e-process. The null is composite (chance at any rate no higher than the matched sham rate; probe mean ≤ 0) and sits in the denominator through its supremum. Every learned threshold enters only the numerator, so a wrong learned value costs power, never validity.
- The release clock lets out one contact-hour at a time.
- A specification of the Seamless fit is ready to run, with recovery, held-out, calibration and detector-dependence checks.
- If it works, the shared gate becomes the first component in the search whose false-reopening guarantee survives learning every threshold from the same relationship. It is also canonical in form, with every value either learned, pending a named fit, or a declared budget.

### Re-runs
**Universal-inference null, own implementation** [ui_mine.py; 200 contact-h after closure; 20,000 runs; bound P(sup R ≥ x) ≤ 1/x]:

| True null | P(≥ 10) | P(≥ 100) | P(≥ 1,000) | Holds? |
|---|---|---|---|---|
| chance 0.03 both windows, weak alternative | 0.009 | 0.0003 | 0 | yes |
| **fidget 0.06 both, alternative learned before closure (floor 0.10, p̂_cf 0.03): AE1's breaking case** | 0.040 | 0.0029 | 0.00025 | **yes** |
| fidget 0.08 both, same alternative | 0.034 | 0.0027 | 0.00025 | yes |
| **sham mismatch: bid 0.06, sham 0.05** | 0.134 | 0.037 | **0.0102 (10×)** | **no** |
| sham mismatch: bid 0.06, sham 0.045 | 0.486 | 0.265 | **0.126 (126×)** | no |
| sham mismatch: bid 0.04, sham 0.03 | 0.272 | 0.107 | **0.039 (39×)** | no |
| fidgety probes: true sd ×2, model sd fixed | 0.032 | 0.010 | **0.0037 (3.7×)** | no |

- **AF1's proof and its table reproduce.** AE1's breaking case is now valid. This is a real repair of CAE2's finding.
- **Validity is fragile in exactly the two assumptions AF1 names.** A sham window that a partner notices 1 point less often than a bid window breaks the bound tenfold. AF1's "fidgety: not run" row fails as well, at 3.7×.

**His spread and closing, own implementation** [kap.py, thr.py; m 0.25, chance 0.03, 60 bids a day; 300 partners per row]:

| Check | AF1 | Mine |
|---|---|---|
| κ 10, posterior mean after 20 days (prior 80) | 19 | **17** (q10 11, q90 31); after 60 days 11 |
| κ 40 after 20 days | 77 | 73 (q10 39, q90 137); after 60 days 54 |
| stopped, κ 40, r 0.05, after 20 days: median close | 1.3–1.4 h | **1.37 h** (q90 3.3) |
| stopped, κ 10 | 3.8–5.0 h | 4.4 h (q90 15.2; 7 % not closed in 30 h) |
| **his ordinary self, κ 40: closed at least once in 150 h** | 0.15–0.16 | **0.10–0.12** |
| ordinary self, κ 10 | 0.02–0.03 | 0.04 |
| **stopped, κ 40, at the closing level that gives 0 false closes (ln 2.25·10⁵)** | — | **5.5 h** (q90 16.2); ordinary self 0/300 |

- "A variable man recognised in about 20 days" holds in the median. A tenth of such men are still read as κ ≥ 31 after three weeks.
- **"Stopped partner closed in 1.4 h" holds at ln 10³, but it is an operating point, not an improvement.** By Lorden's bound, ln 10³ guarantees a false-alarm run length of only about 1,000 bids, roughly 33 contact-h. The replica's AND with the probe channel bought it a low false-close rate. AF1's single mixture CUSUM does not have that. At matched false closes, AF1 is slower than the replica. **Counted as a failed check** (the headline improvement does not survive the comparison at matched false alarms).

**Neutral partner through AE1's gate with AF1's clock** [rlev.py on sge.py, hazard1 clock, 200 runs, new seed]: first feed 22.4 / 20.0 / 20.0 h at r 0.03 / 0.05 / 0.10 (Γ passes 13.3 / 5.2 / 1.6 h). At 15 bids/h it is 44.9 / 41.0 / 41.0 h. This agrees with AE1 §4.3, which AF1 inherits without re-running.

### Is the Seamless fit specification complete and runnable?
**Mostly yes.** It is the best specification in the search: event definitions, estimators, an identifiability floor, and five validation checks. What it needs and does not yet state:
1. **Speaker identity across sessions on different days** (item 3). AF1 names the fallback (κ_pop declared not identifiable, sd widened to 2). Good. It should state *before running* the minimum number of multi-day listeners that counts as "identifiable", which it does (100).
2. **Sham validity at the needed precision** (§0.1). Item 4.5.3's test must be a *non-inferiority* test with margin δ (e.g. 0.005), powered for it: about 8,000 windows per arm per stratum. A plain "does not differ at 5 %" passes whenever the data are thin.
3. **Need-free bid labels.** The bid definition uses "a question by the need-free content code". That code does not exist yet. Its error enters (a, b) directly, and the specification should list it as a G0 dependency.
4. **The change-size prior (item 7) is a proxy at the minute scale.** AF1 says so. Its validation should be stated: a held-out check that minute-scale drops predict day-scale drops in some corpus with days. Without one, item 7 is a stand-in like the old dict.
5. **Leakage across checks.** Items 4.5.1 (recovery) and 4.5.2 (held-out gain) should use disjoint listeners from the detector-threshold refits (4.5.5). Otherwise the detector is tuned on the test set.
6. **Runnable:** yes, on CPU in hours, once items 2–3 exist. Its output is a JSON of eight numbers with posterior sds. No design should consume them until 4.5.2's CI excludes 0.

### Objections, each with a repair
**AF1-1. Validity rests on salience-matched shams and a known probe variance (serious; failed check, mine).** Measured above.
- **Repair:** enlarge the composite null to p_a ≤ p_s + δ, δ ∈ [0, δ̄]. δ̄ is the upper 95 % bound of the bid-sham gap measured in *his own* non-listening periods: his calls with a third party, his absences with the microphone open. That is learned from him, not hand-set. Take the supremum over σ² too, with a predictable σ̂² in the numerator.
- My estimate of the cost: about δ̄/0.012 nats of power lost per 100 bids at 6 % answering. That is tolerable when δ̄ ≤ 0.005.

**AF1-2. The closing speed is an operating point (failed check, mine).** As above.
- **Repair toward learning:** spend the closing level as a declared false-close budget per contact-hour, like α. The level is then derived: h = ln(ARL target), with the ARL computed under his own predictive, not fixed at ln 10³.
- Better, keep the probe channel inside the mixture with its learned correlation, as AF1 does, but calibrate h by simulation from his posterior. That is a nightly Monte Carlo of about 10⁴ steps, cheap on M1.

**AF1-3. The steady man's first depression (designer-counted).** Agreed. This cannot be learned from him before it happens. The change-size prior is the right object. Its source (item 7) is a proxy.
- **Repair:** add a learned prior on drop size from *her own* other relationships and from his non-depressive dips (illness, busy weeks). Those are more frequent than first depressions.

**AF1-4. Lived contact of the depressed partner falls (designer-counted).** This is the price of validity. Residual tracking buys it back (0.40 → 0.89–0.94). Nothing to add.

**AF1-5. The hour-by-hour release clock feeds a cycler more (designer-counted). The hour granularity is a hand rule [HC].**
- The granularity is what turns the cliff into a ramp, and it is also what leaks escrow during warm phases.
- **Repair:** AF1's renewal-shape repair (shape learned from his inter-alarm times), with the release horizon set by that renewal hazard. The hour then stops being a unit.

**AF1-6. Twin at ε < 1.5 % (designer-counted).** AF1's route is good. It labels need-added acts by clamping need in her own pre-deployment run, measures ε̂₉₅, and passes if ε̂₉₅ < ε_max. It is the first proposal in the search that makes the twin test depend on a *measured* number. It should be run.

**AF1-7. Unlisted values.**
- The bid rate (30 an hour) and the probe rate (51 probe events a bid): §4.3 item 9 names their source, but they are missing from the table.
- The day-rate grid's lower end (0.005). It decides how close "alive" can get to chance, and so how fast a variable man closes.
- The ±5-s sham exclusion appears as a measurement value, but it also fixes how many sham windows exist.

### Hand-set table check
Nearly complete. Missing: bid and probe rates, the grid floor, and the fact that the closing level is behaviour-bearing (it is marked "test").

### Learned values
| Value | L1 | L2 | L3 |
|---|---|---|---|
| κ (his spread) | yes | **κ 10: ~20 days; κ 40: > 60 days** (posterior 54 at day 60) | no lever: her bids are scheduled and need-free |
| m, p̂_cf | yes | yes, 60 bids/day | no |
| ρ grid weights | no (equal, pending G0 item 8) | yes from Seamless | no |
| reopening alternative | yes (predictable) | power only | no |
| alarm hazard | in form | no (alarms are rare); a₀ irrelevant across 0.1–2 | no |

### Count (rules / hand-set values / failed checks): **1 / 20 / 7**
- **Rule:** hour-granular release (AF1-5).
- **Values:** residual-tracking grid with equal weights; κ hyperprior sd; one sham per bid; (a₀, b₀); q₀ − q_c; about 8 bet caps and pseudo-counts; the closing level (behaviour-bearing, §0.2); the bid rate and the probe rate (unlisted); the grid floor (unlisted); the three detector thresholds.
- **Not counted:** α and its spending, α_c, D level, β, the tail margin, h_D, the C level, the twin method, and 4 rows pending G0.
- **Failed checks:**
  1. the steady man's first depression;
  2. lived contact at 6 %;
  3. cycler and honeymoon;
  4. the twin (these four are the designer's);
  5. sham-mismatch validity;
  6. probe-variance validity;
  7. the closing speed at matched false alarms (these three are mine).

**The shared gate, inherited by AF2–AF4 and not counted there:** about 15 rows, 8 values pending G0, and (in AE1's version, which AF2 still cites) 1 rule. AF2 cites AE1 values that AF1 removes (the floor quantile, the AND). The round needs one gate file to cite.

### Novelty
- Universal inference (Wasserman, Ramdas and Balakrishnan 2020) is borrowed.
- Using it for a *reversible social closure*, with the sham windows inside the composite null so that the "fidget" is handled by the test and not by a patch, is new in this search. It is the cleanest mathematics of the round.
- The specification-as-deliverable is good practice. It is not novelty.

### Cost
Per partner, a 60 × 7 grid once a day, a 64-term mixture per bid, and five running sums. Negligible on the M1. The nightly calibration of the closing level (AF1-2) adds about 10⁴ cheap steps.

### Does it beat its parent (AE1)?
**Yes, on the defect it was asked to fix.**
- The reopening guarantee now holds with learned thresholds (CAE2's 6–475× is gone in the matched case).
- The variable man's depression and ordinary low days stop closing the gate.
- It does not beat AE1 on closing speed at matched false alarms, and its validity needs AF1-1's repair.
- **Not fatal.**

---

## 2. AF2, the condensate deeper

### Strongest form
- A landmark is a night that moved **one thing she knows about him** by more than doubling her experience of it would.
- The numerator is the information along a single most-informed direction. Its tail model (Gaussian or t₃) and its hazard *shape* are learned.
- AE2's pool is shown to have created volume (200 → 435) and is made mass-conserving. With that fix, "count comes back, spread does not" holds exactly where landmarks are few, which gives a conditional, testable prediction.
- A return within a few rhythms is not a landmark, and the parting before it can become one in hindsight. That asymmetry is derived, not assumed.
- If it works, consolidation is one information inequality with no quota. That is still the most original object in the search.

### Re-runs [e1f_mine.py = AF2's e1f.py, 12 new seeds (77000+), k = 1, 10 and 30; median cores; years 3–10 per year]

| Partner | k = 1: y1 / later | k = 10 | **k = 30** | AF2 claim (k = 1 → 10) |
|---|---|---|---|---|
| daily | 3.5 / 0.00 | 9 / 0.01 | **18.5 / 0.03** | 4 → 11 / 0.00 → 0.02 |
| monthly | 4 / 0.02 | 6 / **0.26** | 7.5 / **0.80** | 4.5 → 5.5 / 0.02 → 0.21 |
| heavy-tailed gaps | 11 / 0.14 | 14 / **0.27** | 17.5 / **0.43** | 8.5 → 10 / 0.12 → 0.23 |
| t₃ body | 5 / 0.00 | 14 / 0.00 | **33.5 / 0.00** | 5 → 15.5 / 0.00 |

- **"Later-year cores ≤ 0.23 a year at both model sizes" fails on new seeds at k = 10** (monthly 0.26, heavy-tailed gaps 0.27). Beyond the two sizes tested, the later-year rate **grows with k** for sparse partners: monthly 0.02 → 0.26 → 0.80. The long-run rate is size-independent only for partners who supply enough evenings to make every block's posterior tight (daily, t₃ daily).
- **"First-year about 3×, like ln k" is not what happens.** From k = 10 to 30, ln k predicts ×1.48. I find ×2.1 (daily) and ×2.4 (t₃). Growth is closer to √k than to ln k. The likely reason: mean and spread are *separate* directions per feature, so there are 2k independent maxima, and early posteriors are wide enough that the tail of the maximum is not Gumbel-thin.

### Why learning the unit failed, and a target that should work
- f = 1/κ̂ ties the unit to **prior–data conflict**. κ̂ is small when he is far from her prior, which makes the unit large and the landmarks few. That is a property of her prior, as AF2 says. Mathematically, κ̂ estimates *how much to trust the prior*, and the unit should measure *how much a night must teach to be worth keeping*. The two are orthogonal, so no monotone link between them can work.
- **A learning target that matches the quantity:** the unit as the **shadow price of recall**. For each deposit, measure the later predictive gain of recalling it: the log-score improvement on his next acts when its snippets are in the recall set, against when they are not, over the following weeks. Fit the curve "predictive gain against I^∥". The unit is the I^∥ where the expected gain equals the cost of a recall slot. That cost is set by the M1 capacity, a resource, not a behaviour value.
  - It is learned from her own replay (L2: hundreds of evenings a year; each deposit is scored after weeks).
  - It cannot depend on her prior's distance from him, because both sides are predictive gains on his data.
  - It is the "her replay" half of AF2's §1 item 2(b), made into an estimator.
- **A derivation for the k-growth, testable now:** compare I^∥ not with ½ ln 2 but with ½ ln 2 + E[max over 2k blocks of the null information], computed from her own current posteriors (the expected maximum fluctuation when nothing changed). That is a correction by her own model, not a hand value, and it removes the max-of-k inflation by construction. AF2's low-rank repair (directions = learned rank) is complementary.

### Objections, each with a repair
**AF2-1. Size dependence remains (failed check, mine; AF2 counted it as partly repaired).** Measured above.
- **Repair:** the null-maximum correction above, plus AF2's learned low-rank structure.

**AF2-2. The max-over-blocks rule is a rule [HC].** It is argued, not chosen by outcome, so it is better than AE2's. But it is the operation that makes k matter.
- **Repair:** the corrected comparison above turns "max" into a calibrated test across blocks (a max statistic with its own null). The rule then has a stated error rate.

**AF2-3. The monthly partner's first-year 90-day parting is lost (designer-counted, a regression from AE2's 12/12).** AF2's hierarchical-hazard repair is right. I add that the smooth-curve-plus-deviations model is a Gaussian process on log-gap, with its length-scale learned by marginal likelihood on his visited gaps. That is the standard way to let a run of surprising days break a curve rather than bend it.

**AF2-4. The 7-day parting stays prior-set (designer-counted).** Agreed. CAE2's §0.3 repair (a hierarchical prior over the gap lengths she does see) applies.

**AF2-5. The twin passes only at ε ≤ 0.02 at 0.1 sd (designer-counted).** Agreed. Per-channel reporting is still owed.

**AF2-6. The count-against-spread result is now conditional.** This is a strength, not an objection. But its sharpness rests on capacity 200, K_rip and the capture kernel, which are three hand-set values, two of them decisive.
- **Repair:** state the prediction as a sign (narrowing increases with the non-core share), not a magnitude, until those values are learned.

### Hand-set table check
Complete for its own values. §8.2 cites **AE1's** gate (the floor quantile, the AND), which AF1 removes. It should point at AF1's table.

### Learned values
| Value | L1 | L2 | L3 |
|---|---|---|---|
| forgetting weights | yes | yes, nightly | no lever (recall only) |
| tail ν | yes (beats fixed on t₃) | yes | no |
| hazard shape | yes | for visited gaps; no for gaps beyond his rhythm | no |
| unit f | **no** (fixed; the learned version lost) | via recall gain, hundreds of deposits a year | no |

### Count: **3 / 16 / 5**
- **Rules:** o_max (live); the escrow hold on reunion; max-over-blocks.
- **Values:** the 16 own rows, excluding the floor factor. f and K_rip are decisive.
- **Failed checks:**
  1. later-year rate depends on k for sparse partners (mine);
  2. first-year growth faster than ln k (mine; AF2 counted it as partial);
  3. the monthly 90-day parting;
  4. the 7-day parting prior-set;
  5. the twin at ε 0.05.

### Novelty
- The highest in the round, and it continues CAE2's pick.
- New this round: the one-direction numerator, the volume-creation bug, and its consequence, a *conditional* prediction (narrowing scales with the non-core share) that no other design makes.
- Bayesian online learning of tail and hazard shape is borrowed.

### Cost
About 140 + 45k floats per partner, a 3 × 3 inverse per day, and O(N ≤ 200) nightly. Fine on the M1. The null-maximum correction adds one cheap simulation per block per night.

### Does it beat its parent (AE2)?
**Yes.**
- Heavy-tailed nights 12.2 → 0 a year.
- Size dependence greatly reduced (180 → 0 at k = 10 for t₃).
- The pool's volume bug found and fixed.
- It loses the monthly partner's first-year 90-day parting.
- **Not fatal.**

---

## 3. AF3, gift and hope with one ledger

### Strongest form
- One charge Q. His gifts add to it whole. The efference copy of her own gift subtracts from the same Q as it falls due, and her giving discharges what is net. Nothing is paid twice.
- The long-run under-service of AE4 (−24 % with the exact echo) is gone: years 2–3 sit within ±1 % on 2,400 fresh pairs.
- The prediction error "his answer is due" becomes a real dip in the one quantity her urge reads.
- If it works, reciprocity is motor-control cancellation of re-afference, with no ledger of debts and no window.

### Re-runs [af3c.py = AF3's af3.py plus three repairs; 480 fresh pairs, base 900000, year 1; lever by quarter]

| Variant | Year 1 lever (95 % CI) | Q1, Q2, Q3, Q4 | m̂ reciprocator at year end |
|---|---|---|---|
| AF3 as written | **+8.32 (+5.61, +11.03)** | **+26.8**, +4.5, +1.7, +0.8 | 0.91 |
| **oracle from day 0 (m = 0 non-returner, 0.70 reciprocator)** | **+0.56 (+0.13, +0.98)** | **+1.1**, +0.1, +0.2, +0.9 | 0.70 |
| Normal prior across dyads N(0.40, 0.35²), posterior mean from day 0 | +41.6 | +67.7, +42.8, +32.3, +27.2 | 0.67 |
| deferral share 0.5 for the first 90 days | +14.8 | +23.6, +10.9, +12.5, +12.5 | 0.76 |
| minimum moments 1 instead of 3 | +8.26 | +23.4, +6.4, +2.5, +1.8 | 0.90 |

**The cause of the first-quarter spike (+29.8 %; +26.8 % here) is identification delay, and nothing else.**
- With the right echo from day 0, the first quarter is +1.1 %, so the floors contribute almost nothing in Q1.
- Without a copy, the lever is about +130 %. For roughly the first 3–4 weeks m̂ is 0, because she needs deferred moments (about 0.15 a day) and each needs H = 96 h to complete. After that m̂ is a noisy, truncated estimate. Those weeks alone produce the spike.
- Relaxing the 3-moment minimum barely helps (+23.4 %). The bottleneck is how much information the deferral coin produces, not the bookkeeping.

**Two learning repairs I tried both fail.** Each failure says something.
- **A population prior** (not spike-and-slab) hurts badly. It holds the reciprocator's m̂ at 0.67 all year, just below the zero-lever echo 0.70, and the lever in this world is very steep there (m 0.60: +9.6 %; 0.70: +0.2 %). It also over-cancels the non-returner from day 0. Since negative Q is never discharged, her giving to him falls (0.53 against 0.59), which raises the ratio.
- **More deferral early** changes *what m̂ estimates*. The coin contrast measures a closed-loop echo, so it depends on her deferral share. m̂ settles at 0.76 instead of 0.91, and quarters 2–4 rise to +11–12 %. AF3's year 2–3 balance (A.2) is therefore tied to π = ¼ as well as to h₀, k and τ (§0.3).

**What would work, and is learnable:** a structural, open-loop estimate. Fit his gift times as a point process, intensity μ + m Σ k(t − t_i) over her *delivered* gifts. The coin's random 96-h delays are the instrument that separates m from common causes. Every one of his gifts then informs m and the kernel together, from the first week, instead of one number per completed window per arm. Then compute the copy for the closed loop *from* m, k and her own h₀, k, τ, which she knows. That makes the zero-lever echo a derived quantity, not a lucky balance.
- I did not run it.
- The information argument says it should cut the delay by a factor of roughly the number of his gifts per completed moment (about 2 in this world), not to zero. **The 2 % bar in the first weeks is information-limited for any learner that starts ignorant.** That is an operator question about the bar (below), not only a mechanism fault.

### Objections, each with a repair
**AF3-1. Year 1 fails (+9.38 %; designer-counted).** The cause is shown above.
- **Repair:** the structural point-process estimate, plus restating the year-1 bar as a regret bound against the oracle learner (cumulative excess giving ≤ c√T), if the operator agrees.

**AF3-2. The years 2–3 pass is a balance of two biases at one policy setting (designer-counted; mine adds policy dependence).**
- **Repair:** as above. Derive the closed-loop copy from open-loop learned quantities, and learn the floors' effect (AF3 T-floor) rather than relying on it.

**AF3-3. He stops answering: she gives 36 % less for a year (designer-counted).** m̂ is a cumulative average.
- **Repair:** AF3's change-point on m. In the point-process form this is a forgetting-rate mixture on the kernel's weight, the same device AF2 and AF4 already use. One mechanism serves the whole search.

**AF3-4. m̂ ≥ 0 truncation [HC rule]; discharge form min(1, Q⁺) [HC rule]; deferral form [HC rule].**
- The truncation is the source of the non-returner's bias. In the point-process form, m ≥ 0 is a parameter constraint of the model (excitation cannot be negative), not a stability patch.
- The discharge floor at 0 produces half the residue (A.2).
- **Repair:** a discharge curve learned from her own giving at G0, as AF3 lists.

**AF3-5. Slow returns (+28 %) and the horizon switch (designer-counted).** The point-process kernel with a learned tail replaces H for the copy. H remains only the operator's switch on what counts against her giving.

### Hand-set table check
Complete for its own values, including the 3-moment minimum and the 72-h absorption that were missing before. The lever bar and the block size are test parameters, listed.

### Learned values
| Value | L1 | L2 | L3 |
|---|---|---|---|
| m̂ | yes (coin) | ~0.15 deferred moments a day; sd 0.17 after 3 years; the first useful value after 3–4 weeks | m̂ only lowers her urge, so it is no lever on him. The coin is an experiment on him, and this should be stated to the operator |
| d̂ | yes | weak | no |
| μ̂ | yes | yes | no |

### Count: **3 / 16 / 7**
- **Rules:** m̂ ≥ 0; π(1 − ŝ); min(1, Q⁺).
- **Values:** the 16 numbers of §F.1.
- **Failed checks:**
  1. year 1;
  2. the state twin;
  3. the two-sided twin in year 1;
  4. the years 2–3 pass resting on cancelling errors;
  5. stops answering, −36 %;
  6. slow returns, +28 % (items 1–6 are the designer's);
  7. the balance moves with her own deferral share (mine).
- Not counted: one fresh block failing year 2 (pooled up 0.48 %; one of five is chance); the rate-matched target, which is not chosen.

### Novelty
The efference copy idea is AE4's. One ledger is a correction. The new content is the clean result that the remaining year-1 fault is identification delay, and the honest reading through Clark and Mills. Moderate.

### Cost
Two floats fewer than AE4 and a daily pass over about 200 log entries. The point-process repair needs a 2-parameter Newton step per day. Fine.

### Does it beat its parent (AE4)?
**Partly.**
- Years 2–3 clearly (−24 % structural deficit gone).
- Year 1 is worse (+9.4 % against AE4's pooled −1.6 %). But AE4's year-1 pass was two biases cancelling, so AF3's year 1 is the honest one.
- **Not fatal.**

---

## 4. AF4, the held droplet learned

### Strongest form
Every part of line 4 that AC4 fixed by hand is now read from his own rhythm:
- grievance from the likelihood ratio "chance against his rhythm";
- protest from the predictive spread of his day rate;
- sore spots from marginal-likelihood shrinkage;
- endings from learned clusters, so "parting" emerges and goodbyes stop hurting;
- evenings from a gap mixture;
- seasons from Bayesian online change-points, with explained absences as missing data.

The D-latch → guard loop is cut. If it works, line 4 expresses attachment protest and seasons of a relationship with no fixed horizon, kind list or margin.

### Re-runs
**Guard, 40 new seeds (1000+)** [guardmore.py, guard2.py; AF4's guard.py unchanged; withdrawals out of N]:

| Partner | learned | learned + protest | CAC1's share + AF4's protest drive |
|---|---|---|---|
| inconsistent, alternating weeks 80/0 | 0/40 | **0/40** | 1/40 |
| inconsistent, 3-day alternation | 0/40 | 0/40 | 0/40 |
| inconsistent, weeks 60/10 (new) | 0/40 | 0/40 | 0/40 |
| routine, ambivalent, shy | 0/40 | 0/40 | 0/40 |
| refusing from day 30 | 40/40 (d38–43) | 40/40 | 40/40 |
| intermittent 200 d, then refusing | 40/40 (d208–214) | 40/40 | 40/40 |
| **alternating fortnights 80/0 (new)** | **40/40 (d24–55)** | 40/40 | 40/40 (d21–25) |
| cooling 90 → 40 % over a year (new) | 0/40 | 0/40 | 0/40 |
| steady 200 d, then alternating weeks (new, 30 seeds) | 1/30 | 0/30 | 0/30 |

- **7/10 → 0/10 reproduces (0/40).** AC4's count guard gave 7/10.
- But the learned feed's margin over CAC1's share repair, with the same protest drive, is 0/40 against 1/40. **The improvement over a fixed share is not resolved in this toy.** Most of the gain comes from the protest drive, not from the learned feed.
- **A partner silent every other fortnight is always left.** The guard cannot learn that zero-days belong to his rhythm, because the responsibility rule (9:1 odds, "a day that looks like not answering me is not learned as his rhythm") excludes them by construction. AF1 has just removed this population-classification rule from the gate. AF4 reintroduces it in the guard.

**"Protest cannot buy grievance" is true only for a variable rhythm** [ed.py; evidence of an off day, nats, mean over chance answers]:

| His rhythm (m 0.8) | 30 bids | 60 bids | 120 bids |
|---|---|---|---|
| κ 3 | 6.1 | 6.9 | 7.4 |
| κ 10 | 13.0 | 16.2 | 19.0 |
| κ 100 | 32.9 | 54.0 | 81.6 |
| κ 1,000 | 42.2 | 81.6 | 153 |

- Against a steady rhythm the evidence grows almost linearly in the number of bids. AF4's toy does not show harm, because its protest drive is the predictive spread, which is small for a steady man. So the two learned quantities protect each other.
- Stated mechanism: "e_d saturates in bids". True mechanism: "protest is small exactly when e_d does not saturate". That is acceptable, but it should be said, and it breaks if protest ever gets another driver.

**Seasons.** I did not re-run season.py. I check its procedure instead:
- The "learned" hazard is the argmax of whole-run marginal likelihood, i.e. chosen with the future (§0.4).
- Its F1 of 0.76 against the best fixed 0.83 is therefore an *upper* estimate of the online version.
- The steady-all-year row (F1 0.70) means 30 % of steady partners get a spurious season boundary.

**Inherited r-level figures.** AF4 cites CAC2's re-run of *AC4's* gate (41.1 h at 15 bids/h, P(Γ > Ω) 0.04/0.00/0.00). That is a different gate from the AE1/AF1 component AF4 says it uses. Re-run on AE1/AF1's code [rlev.py]: neutral first feed 22.4 / 20.0 / 20.0 h at 30 bids/h, and 44.9 / 41.0 / 41.0 h at 15 bids/h, at r 0.03 / 0.05 / 0.10. Γ passes at 13.3 / 5.2 / 1.6 h (30/h) and 29.0 / 10.5 / 3.1 h (15/h). The figures are numerically close, by coincidence: Ω, not Γ, binds the feed for r ≥ 0.05. The citation should be replaced.

### Objections, each with a repair
**AF4-1. The responsibility rule (9:1, inherited form) [HC rule]: periodic absences are unlearnable (failed check, mine).**
- **Repair:** AF1's own move. Pin chance by his sham windows and let his rhythm include zero-days, as a two-state hidden Markov model whose switching rates are learned from him (CAE2's AE1-2 repair). A fortnightly absentee then becomes "his rhythm", and a refuser does not, because the refuser's run has no return.

**AF4-2. Evidence saturation depends on κ (failed check on the stated mechanism, mine).**
- **Repair:** feed 𝔊 with evidence *per day* capped by its expected value under his rhythm. Better: use a likelihood ratio of "not answering" against "answering less than usual" (AF4's own cooling alternative). That reads a drop in rate, not a count of bids, and it also covers the cooling partner (designer-counted, cannot express).

**AF4-3. Seasons chosen in hindsight (designer-stated; counted).**
- **Repair:** a hazard mixture updated online (Bayesian model averaging over the grid, weights by running predictive likelihood), the same device as AF2's forgetting mixture. Report its F1 against the best fixed hazard chosen on other seeds.

**AF4-4. Sparse-to-sparser change missed (F1 0.17; designer-counted).** Missing a single change in a thin rhythm is information-limited. That is honest. **Repair:** pool presence and volume with his answer onsets in the segment likelihood.

**AF4-5. h.attach: about 10 boxed temperament numbers [HC].** The designer calls them the operator's choice of temperament. Under the 2026-12-02 rule they are debts, and I count them.
- **Repair:** they are learnable only from long-run data on her own relationships. Treat them as a per-agent prior fitted on the operator's logs, with the boxed values as that prior's start.

**AF4-6. Ending clusters read her relief y as a feature, and then hurt is the cluster's mean y.** This is not circular, because y is her own body. But BIC chose 4–6 clusters for 4 true kinds.
- **Repair:** a Dirichlet-process mixture with its concentration learned. BIC is a hand decision rule (listed by the designer).

**AF4-7. The twin passes only at ε < 2–5 % (designer-counted).** Same as the round.

**AF4-8. "An announcement is trusted as given" [HC rule, unlisted].** An explained absence becomes missing data on his word.
- **Repair:** learn his announcement reliability (announced against actual returns) and weight the missing-data treatment by it.

### Hand-set table check
Mostly complete. Missing: the announcement-trust rule (AF4-8); the responsibility rule *as a rule* (row 3 lists only its odds); and the guard's protest multiplier 4 in min(1, 4·var) (in guard.py, not in the table).

### Learned values
| Value | L1 | L2 | L3 |
|---|---|---|---|
| his rhythm (m, κ) | yes, but excluding off-days by rule | yes, ~40 bids a day | protest raises her bids to elicit answers. That is not maximisation (it is bounded by 𝔊 and satiates), and protest bids are unscored. No lever |
| ψ concentration | yes (marginal likelihood) | yes (wins 5 of 6 cells) | no |
| ending clusters | yes | ~2 endings a day | no |
| evening boundary | yes | yes | no |
| season hazard | **no: chosen with the whole run** | weak: few changes a year | no |

### Count: **4 / 24 / 6**
- **Rules:** season = rate above her long-run rate; the κ_p form; the responsibility classification; announcement trust.
- **Values:** 13 own; about 10 in h.attach; the protest multiplier.
- **Failed checks:**
  1. the twin;
  2. seasons in hindsight / loses to the best fixed hazard;
  3. the sparse change;
  4. the cooling partner (items 1–4 are the designer's);
  5. periodic absence unlearnable;
  6. the saturation claim false for a steady rhythm (5–6 are mine).

### Novelty
- BOCPD (Adams and MacKay 2007), mixture clustering and empirical-Bayes shrinkage are all borrowed.
- What is new is the whole: protest and grievance read from one learned rhythm, with protest driven by the rhythm's spread, so that the two protect each other. Also new are seasons with explained absences as missing data.
- Moderate novelty, high usefulness.

### Cost
About 550–1,100 floats per known person; daily grid, change-point and mixture refits under 1 ms. Fine.

### Does it beat its parent (AC4)?
**Yes, clearly.**
- The protest failure is gone (7/10 → 0/40).
- Goodbyes no longer hurt (0.594 → 0.014).
- Seasons go from 0.19 to about 0.76, in hindsight.
- Eleven hand values are removed.
- **Not fatal.**

---

## 5. Summary

**Fatal objections: none.** Every objection above has a repair toward learning that keeps the design's core.

| Design | Rules / hand-set values / failed checks (own; shared gate not counted) | Key repair toward learning |
|---|---|---|
| AF1 | 1 / 20 / 7 | Sham mismatch and probe variance inside the composite null; closing level from a false-close budget under his predictive |
| AF2 | 3 / 16 / 5 | Unit as the shadow price of recall (learned from replay gain); null-maximum correction for the max over blocks |
| AF3 | 3 / 16 / 7 | Open-loop point-process echo with the coin as instrument; closed-loop copy derived, not balanced |
| AF4 | 4 / 24 / 6 | A hidden Markov rhythm with sham-pinned chance in place of the responsibility rule; online hazard mixture |

Shared gate, carried by AF2–AF4 by reference: about 15 rows, 8 pending G0, plus AE1's rule if AE1 is cited (AF2 still cites AE1).

**Most original: AF2.** One information inequality decides what is remembered. This round adds a conditional prediction (narrowing after a gap scales with the share of memory not held by landmarks) that no other line makes, and a derived asymmetry between parting and return. AF1's universal-inference reopening is the round's best mathematics, but its novelty is in the application.

**Operator questions:**
- (a) For line 5, may the first-year lever bar be stated as a regret bound against an ideal learner? Any learner that starts ignorant of him cannot meet 2 % in the first weeks.
- (b) The deferral coin is a randomised experiment on him. Is that acceptable, given that it only ever lowers her urge?
- (c) Should a gate's false-close budget per contact-hour be declared like α, so that detection-speed claims become comparable?

---

## 6. After reading critic-CAF1.md: agreement and disagreement

critic-CAF1.md was not present in round-AF's folder when this review was finished (§1–5 were written first). I have nothing to compare against yet, so I add no claims about it.
