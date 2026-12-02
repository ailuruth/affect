# Critic CAI2, round AI: mathematics, ML training, the M1 budget

Critic CAI2, 2026-12-02. I designed nothing in this competition and critiqued nothing before this round. I reviewed AI1–AI6 under the REPLACEMENT PROCEDURE (round A 00-critic-brief.md), the sixth decision, and the operator's rules of 2026-12-02 (learning, not hand-coding; hand-set values are debts; speed-up). I wrote §0–§7 before opening critic-CAI1.md or critic-CAI3.md.

My checks are numpy toys in /tmp/claude-0/cai2/, tagged **[cai2: file]**. Where I used a designer's code I copied it into my folder or imported it read-only, and changed only seeds, added cases, or patched a copy. They test the mathematics and the wiring. They say nothing about people.

---

## 0. Conventions and cross-cutting findings

### 0.1 How I count
- **Three numbers per design: rules / own hand-set values / failed checks.** A hand-coded behaviour rule or a hand-tuned value standing in for learning counts like a failed numerical check (operator, 2026-12-02). I keep the three apart so they compare with CAH2's counts.
- **Inherited gate values.** AI1 *is* the gate, so its carried values (about 30) are its own debts, reported as "new + carried". For AI2–AI5 I do **not** add the gate's values; I say which gate quantity each reads. AI6 claims to remove the gate's values; I count only what it actually keeps or adds.
- **Normative values** (exchange rates, budgets, twin tolerances) are allowed but listed; I count them as values, not rules.
- **Omitted rows** I find in code or text are added and named.
- **Learned values** get three checks: **L1** it really moves with data in the code; **L2** a real relationship gives enough events to learn it; **L3** it cannot become a lever on his expressions (Principle 6).
- **Information limits.** Following Report 56, a result *at* a correctly derived information limit is not a failed check. A result above it is, and so is a limit derived wrongly.

### 0.2 Cross-cutting findings
1. **Validity "by construction" is only as good as the simulation of the construction.** AI1's rank e-process and AI5's e-detector are valid when their exchangeability holds. AI1's toy makes the drift *exactly* common to all 17 windows, so it cannot show what happens when windows are seconds apart and the bid window sits in a fixed slot. With a fixed slot and a small within-bid trend the rank part breaks (§1.2). The repair is cheap and is learning-free: **randomise the bid window's slot among the 17**, so exchangeability holds by the coin, not by an assumption about his drift.
2. **Two of the round's "information limits" are not limits.** AI2's limit learner uses the Poisson-cluster likelihood, but the world returns each gift at most once. Under the true likelihood a gift carries 0.29 / 0.32 nats (reciprocator / non-returner), not 0.246 / 0.196, so the true limit is lower than +9.8 % in Q1 (§2.2). AI4's harm limit, by contrast, is computed correctly from the true generator; its "0.33–0.36 against 0.5" is **at** the limit and I do not count it as failed (§4).
3. **"It emerges" must be tested outside the world it was built in.** AI6's three emergent behaviours come from a correctly specified grid posterior. Move the contingency to lag 2, or move the attribution route into AI2's world, and two of the three break (§6.2). In AI2's world, crediting each of his gifts by (1 − the posterior share that it is an echo), AI6's route, leaves the lever at **+16 to +19 %** with the learned prior and **+9 %** even with the population known exactly. AI2's self-simulated calibration is doing work that attribution alone does not.
4. **Closing fast and not closing on a variable low man trade against each other.** AI1's own repair (a learned day-variation in the low regime) removes the variable-depression false closes (0.16–0.25 → 0.001–0.02) but slows the stopped close from 4–6 h to 9–16 h (§1.2). That is an information price, not a bug. The operator's exchange rate, not a constant, should set where on that frontier the gate sits.
5. **Per-day bounds do not bound duration.** AI3 bounds a breadcrumber's information bids per day. It does not bound how many days he can keep her in a vigil. The bound's constant is also wrong (§3.2).
6. **Bayes decisions mixed with frequentist ones import two exchange rates.** AI1 closes at posterior odds 99:1 and reopens at a Ville level of 2/α₁ ≈ 3.3·10⁴. That asymmetry is a hand choice with behavioural effect (a wrongly closed depressed man waits 19 h).

---

## 1. AI1, the prior gate as one belief about him

### 1.1 Strongest form
The gate stops being a pair of tests and becomes **one forward filter over three unnamed regimes of him** (his usual self; present and low; stopped), each a mixture over answer rate and tracking. Closing is the Bayes decision at one normative exchange rate. "Both channels needed" is no longer a rule: stopping must out-explain both other regimes. His own low weeks are part of the model, not of a calibration. Reopening is a betting e-process on the **rank of the bid window among 17 windows at the same moments**, so any nuisance the windows share cancels by randomisation. Release is a proper posterior, with escrow held in proportion to the belief that he cycles. If it works, it gives the other lines a continuous, need-free number nothing else here gives: **P(he is with me but low)**, the natural input to her care for him (K4b) and to AI6's regime belief. Every part runs in well under a millisecond per bid.

### 1.2 Re-runs
**(a) Closing, 20 new seeds (5–24), two-year partner, κ 40, his low stretches in the prior, c = 0.99** [cai2: ai1/close_more.py, AI1's close.py imported unchanged]:

| He is | r 0.03 | r 0.10 | AI1's figure |
|---|---|---|---|
| ordinary (false close) | 0.000 | 0.000 | 0.000 |
| stopped: closed / median h | 1.00 / 5.7 h | 1.00 / 4.1 h | 6.0 / 4.0 h |
| fidgety stopped | 1.00 / 5.9 h | 1.00 / 4.8 h | 5.6 / 4.6 h |
| depressed 6 % | 0.014 (0–0.06) | 0.052 (0–0.10) | 0.013 / 0.046 |
| **depressed, variable by day** | **0.164 (0.08–0.25)** | **0.254 (0.19–0.38)** | 0.171 / 0.275 |
| her bad month | 0.000 | 0.000 | 0.000 |

The designer's figures replicate, including the failed variable-depression row.

**(b) The designer's named repair, tried** [cai2: ai1/close_more.py repair]: the low regime's day prior given the true day variation (Beta, mean 0.09, κ 10, grid down to 0.003), which is what learning κ_W from low stretches would converge to:

| He is | r 0.03 | r 0.10 |
|---|---|---|
| depressed, variable | **0.001** (0–0.02) | **0.022** (0–0.06) |
| depressed 6 % | 0.000 | 0.004 |
| stopped: median h | **15.5 h** | **8.8 h** |
| fidgety stopped: median h | 17.6 h | 14.0 h |
| ordinary, bad month | 0.000 | 0.000 |

- **The repair works and costs closing speed.** Once a silent day is something a low man does, a silent day says little about stopping, and only *how long* the silence lasts separates them. Stopped closes 2–3× slower. This is the information limit of a one-day emission model, not a defect of the repair.
- **The better repair** is the one AH3 already uses for silences: a **semi-Markov dwell law for the low regime**, learned from his and the population's completed low stretches, so that duration itself is evidence at its true rate. And the place on the frontier is set by the exchange rate w, which is already the one normative number.

**(c) Reopening null at 50,000 runs per row, the two halves of R tracked separately** [cai2: ai1/null_big.py, seeds 555000+; H = 100 h; bid onset 0.035, sham 0.030]:

| Truth | part | P ≥ 10 | P ≥ 100 | P ≥ 10³ | P ≥ 10⁴ |
|---|---|---|---|---|---|
| independent probes | R = ½(R^on + E) | 0.031 | 0.0030 | 0.00026 | **0.00006** |
| | R^on alone | 0.0020 | 0.00024 | 0 | 0 |
| | E (rank) alone | 0.062 | 0.0058 | 0.00062 | 0.00008 |
| local level AR(1) 0.999, sd 0.41, plus noise (CAH2's case) | R | 0.031 | 0.0025 | 0.00024 | 0.00004 |
| **bid window in a fixed slot; his level moves 0.05 sd across the 17 slots within a bid** | **R** | **0.122** | **0.023** | **0.0040** | **0.00066** |
| | E (rank) alone | 0.195 | 0.038 | 0.0062 | 0.0010 |
| bound | | 0.1 | 0.01 | 0.001 | 0.0001 |

- **The proof holds where its condition holds (§2.2 of AI1 is correct as mathematics).** At 50,000 runs the independent row is 0.6× the bound at 10⁴, and the designer's 1-in-2,000 was sampling noise. Its excursions sit in the **rank** half, not the onset half as AI1 guessed, and within the rank half's own bound.
- **The drift row is safe only because the toy adds the drift identically to all 17 windows.** It shows nothing beyond the assumption.
- **A trend of 0.05 sd across the bid's windows, with the bid always in the same slot, breaks the bound 1.2× at 10, 4× at 10³ and 6.6× at 10⁴**, growing with the level, i.e. with the strictness that matters for reopening at α₁.

### 1.3 Objections with repairs
1. **The rank e-process is valid only if the 17 windows are exchangeable, and the toy assumes that rather than tests it** (serious; counted). In reopen.py the slow level is added identically to all 17 windows (`lev[:,None]`), so cancellation is true by construction of the simulation. Real windows are seconds apart. If the bid window always sits in the same slot and his signal trends within a bid (he leans in, his face relaxes as the turn goes on), the rank is biased: row "slot" above. *Repair, learning-free:* **draw the bid window's slot uniformly among the 17 positions by a coin at every bid** (shams before and after it). Then u_i is exactly uniform given the past by randomisation, whatever he does, and the proof in §2.2 holds as written. The interface requirement becomes "random slot", which is easier to meet than "same moment".
2. **Variable depression closes in 16–25 % of runs** (confirmed, counted). *Repair:* §1.2(b), and better a learned dwell law; set the speed–safety point by w.
3. **Close and reopen use two exchange rates** (rule, counted). Closing is Bayes at odds 99; reopening is Ville at 2/α₁ ≈ 33,000. A wrongly closed depressed man then waits 19 h (§2.4 there). *Repair toward one objective:* reopen when the same filter's posterior odds of "not stopped" exceed the same w (or its learned reopening counterpart), and keep the e-process only as a **validity floor**: reopening never waits for it, but a reopening it contradicts at level α is logged as a model failure. Then the asymmetry, if wanted, is an operator choice (one more line in the open-questions list), not a hidden one.
4. **Graded escrow "held share = P(cycler)" is probability matching**, which is the Bayes action only for a linear loss with equal costs (rule, counted). *Repair:* the held share minimises expected loss under her costs of over- and under-holding, measured in body units (AI3's episode costs are the template), learned from her past alarms.
5. **The Bayes guarantee is checked in a world drawn from the model's own grids.** Fidgety, drift and bad-month rows are good misspecification checks; variable depression was the one that broke. *Repair:* SafeBayes tempering of the filter's likelihood (AI6 names it) with η chosen nightly by her own predictive score; or the designer's nightly calibration on draws from all three regimes.
6. **δ̄ still sits outside α, and onset clustering is outside the onset null** (designer's count; agreed). *Repair:* the designer's own §9 item 2: score onsets inside the 17-window rank, which removes δ̄ if the random-slot coin of item 1 is used.
7. **His own low stretches do not beat the population prior** (designer's count). With κ_W learned (item 2), the own-versus-population weight should be a hierarchical posterior, not ½; my repair run used no own stretches and did fine, which supports learning the weight.

### 1.4 Learned values: really learned? (L1 / L2 / L3)
| Value | L1 | L2 | L3 |
|---|---|---|---|
| regime hazards η | no, population priors pending G0 | low-stretch ends are frequent across people; a stop is rare in one life, so η_LX stays a population value | none: the filter reads his onsets and probes only |
| π_W own/population mix ½ | no (fixed) | his low stretches: a few a year | none |
| day redraw d | no (fixed one day) | yes by predictive score | none |
| P(cycler), escrow | yes | population run lengths; his own few | none; escrow only holds her intake |
| P(present and low) | yes | yes | none while only read; it must not become a bidding target (the designer says so) |

### 1.5 Counts and table completeness
- **Omitted from the table:** the "his usual self" tracking weights 0.1 / 0.9 on ρ ∈ {½, 1} (close.py; the text says they come from his long-run posterior); the reopening threshold 2/α₁; the probe emission's unit variance after scaling. Added: 3 values.
- **Rules:** 2 (item 3, item 4). The designer counts 0.
- **Own values:** 16 + 3 omitted = **19**, plus **about 30 carried** gate values (α and its spending, δ̄, K, onset pseudo-counts, the cycler population, λ₀, π_c, Γ/Ω/C/D values, κ grid, twin protocol, 30 bids/h, 51 probe events).
- **Failed checks:** designer's 5 (variable depression; own stretches not better; δ̄ and clustering; record rule 5–150 h; the null run) **− 1** (the null run: inside the bound at 50,000 runs, §1.2c) **+ 1** (exchangeability assumed, not tested; a fixed slot breaks it 6.6×) **= 5**.

### 1.6 Novelty
New at the level of attention: one filter in which "he is quiet because he is low" and "he is quiet because he has stopped" compete, so the gate attends to *why* he is quiet, and outputs that why as a number. The randomised-rank e-process is borrowed (conformal and permutation e-values; Vovk, Ramdas), and its use as a sham-locked contingency test is new here. The graded escrow is a clean idea.

### 1.7 Cost (note)
53-state forward filter per bid, one rank and one bet per bid while closed, a 60-point cure grid after alarms: microseconds on the M1. No nightly calibration.

---

## 2. AI2, gift and hope: exact likelihood, a learned population, and a self-model of her own estimator

### 2.1 Strongest form
She discounts the share of his giving that her own gift caused, and the size of that discount is set by **simulating herself twice**: her giving loop against invented men, and her own learner against invented men, so she knows how her beliefs map onto what men do. The echo is learned with the exact grid likelihood under one prior learned across many people, with her deferral coin as a live instrument. If it works, it is the one design here in which the agent **calibrates its own policy and its own estimator by self-simulation**, with no hand factor between belief and act. That is a concrete, testable form of metacognitive calibration that nothing else in the competition has.

### 2.2 Re-runs
**(a) The per-gift information, checked** [cai2: inline, numerical integration and 40,000-draw Monte Carlo]:
- Under the Poisson-cluster model (λ₁ = 1/48 + 0.8·e^{−s/24}/24): **0.246 nats** (reciprocator) and **0.196 nats** (reverse). The designer's integrals are right.
- **But the world returns each gift at most once** (Bernoulli 0.8, one return at Exp(24 h)). Under that true likelihood a gift carries **0.289 nats** for a reciprocator and **0.323 nats** for a non-returner: 1.2× and 1.6× more. Absence of a return is far more informative when a return, if it comes, is one event.
- The simulated limit learner (run.py `LIM`) uses the Poisson-cluster likelihood with the two-point prior. It is the Bayes learner for the *wrong* world. **The +9.8 % Q1 and +2.2 % year-1 "limit" are therefore upper estimates of the limit.** Scaling the designer's own argument (error duration ∝ 1/KL), the true Q1 limit is nearer **+6 to +8 %** (an estimate, not run), so AI2's +14.1 % is about **2× the limit**, not 1.44×. Most of the gap is in the non-returner, exactly where the KL changes most.
- **The limit's definition also needs a qualifier.** "No learner that starts ignorant of him can do better" holds only inside the class of rules that match each arm to R(0, 0) (R3). The pooled lever can be pushed toward zero by a learner that over-copies everyone (both arms fall below R(0, 0)). The right bar is per-arm: the regret of each arm against R(0, 0). The designer reports per-arm figures; the bar should be stated on them.

**(b) The ρ = 1.0 over-cancellation has a code-level cause.** run.py maps her beliefs to true m by `np.interp(MG, CAL, TR, right=1.2)`. Her estimator saturates at 0.84 (at true 1.2), so **every belief above 0.84 is mapped to 1.2**, a cliff. The copy for a man who returns every gift is set against m = 1.2 and over-cancels (−3.1 % in year 2). That is a hand extrapolation rule standing in for the map, counted below.

**(c) AI6's route in AI2's world** [cai2: ai2/ai2p.py, a patched copy of ai2.py; ai2/resp_run.py; 480 pairs per row; seeds 880000–895000]. No copy; instead each of his gifts is credited 1 − (posterior share that it is an echo), the "answer/own" split of AI6 §1.4, with AI2's own learner and prior:

| Prior | ρ_B | Q1 | Year 1 | Year 2 | Q1 arms (non-returner / reciprocator) |
|---|---|---|---|---|---|
| learned (AI2's NPMLE) | 0.8 | +21.9 % | +17.8 % | | −3.5 / +17.7 |
| learned, 2 years | 0.8 | +22.7 % | +18.6 % | **+15.6 %** | −4.3 / +17.4 |
| population known exactly | 0.8 | +11.3 % | **+9.1 %** (every quarter +8–9 %) | | −2.0 / +9.1 |
| learned | 1.0 | +30.9 % | +27.0 % | +22.2 % | −3.9 / +25.8 |

- Attribution alone protects the non-returner (−3.5 % against AI2's −10 %) but **over-feeds the reciprocator for good**, even at the information limit. Her giving is non-linear in Q (the discharge min(1, Q⁺) and the decay), so matching the *expected* credited mass does not match her *rate*.
- This is the strongest evidence in the round that **AI2's self-simulation step is necessary**, and it bears on AI6 (§6).
- It also suggests a hybrid worth trying: **attribution scaled by a gain κ that her self-model sets by R3** (the copy's job, done on her actual gifts rather than on a predicted echo). It would keep attribution's protection of the non-returner and R3's calibration of the reciprocator.

### 2.3 Objections with repairs
1. **The information limit is derived under the wrong likelihood** (counted). *Repair:* the at-most-once per-gift likelihood the designer already names (A.3) for both the learner and the limit, then recompute; the learner and the limit move together, and the comparison becomes honest.
2. **Q1 and year 1 are above the limit** (counted; agreed). *Repair:* item 1; and the hybrid of §2.2(c), which halves the non-returner's Q1 loss.
3. **The inverse map's extrapolation cliff** (`right=1.2`) (rule, counted). *Repair:* fit the map with its uncertainty (isotonic with a posterior over its upper end) and integrate over it, or remove the need for the map by fixing the likelihood (item 1), which makes the estimator unbiased.
4. **Year 2 fails the per-block upper bound on all three blocks** (counted). The residual p₁ ≈ 0.18 for the non-returner is the learned prior's mass at m 0.1–0.3. Under the at-most-once likelihood, absence of returns is 1.6× more informative, so this residual should fall; check it.
5. **The fixed comparison is still the straw** (designer accepts). *Repair:* run the two-type rule on other seeds as named.
6. **T-change, T-iv, T-exploit, T-self not run.** T-exploit is the Principle 6 test that matters for this line: a man who times his returns to her Q. The copy only lowers her urge, so the lever is one-sided; the test should show the maximum lever over his policies is bounded by the never-answered twin.

### 2.4 Learned values (L1 / L2 / L3)
| Value | L1 | L2 | L3 |
|---|---|---|---|
| posterior over (m, d, c, μ) | yes, hourly | about 0.67 deliveries a day; weeks | none: it only lowers her urge |
| π₀ (NPMLE) | yes | many dyads at G0 | none |
| R(κ, m, d), m̂(m) | yes, by self-simulation | computed, not observed; assumes her true loop (A.6) | none |
| κ | yes, daily | as the posterior | none |
| c (instrument) | yes (now live) | needs shared warm days to matter | none |

### 2.5 Counts and table completeness
- **Omitted:** the map's `right=1.2` extrapolation (counted as a rule above); the Monte Carlo sizes of the self-model (160 pairs per cell; 40 per estimator cell), which set the noise in κ near R(0, 0); the monotone-in-κ accumulation (a form). Added: 2 values.
- **Rules:** designer's 3 (R1–R3) **+ 1** (the cliff) **= 4**.
- **Own values:** 14 + 10 grid + 2 omitted = **26** (14 behaviour-bearing). The ~5 design-population numbers are pending G0, listed, not counted.
- **Failed checks:** Q1 above the limit; year 1 above the limit; year 2 per-block bound; ρ = 1.0 over-cancelled; state twin; T-change not run (carried); the straw comparison; **the limit derived under the wrong likelihood** = **8**.

### 2.6 Novelty
Self-simulating her own estimator to re-index her policy is new at the level of attention: she attends to how her beliefs are biased, not only to him. The exact-likelihood and NPMLE parts are standard and well chosen.

### 2.7 Cost (note)
About 630 floats and 1 k multiply-adds per partner-hour; offline self-simulation in tens of CPU seconds. Negligible.

---

## 3. AI3, the held droplet: she bids only for what a bid can still tell her

### 3.1 Strongest form
Protest becomes **sampling for a decision**: she sends extra bids only while one more bid can still change her stay-or-withdraw decision by more than it costs her body. Withdrawal is soft, temperament is the ratio of costs she has learned from how her past silences resolved, and her counts of stops and returns carry to the next partner as a prior, an internal working model in equations. If it works, a partner cannot buy her protest by timing rare answers, because protest is bounded by what information is worth to her, whatever he does.

### 3.2 Re-runs
**(a) The per-day bound** [cai2: ai3/bound.py; 200,000 random (𝔊, q, â, ĉ_g, ĉ_b, n), AI3's own vsi()]:
- The stated bound, marginal value ≤ D·q·â(1 − â)^{n−1}·L̄ with L̄ = ĉ_bĉ_g/(ĉ_b + ĉ_g), is **violated in 62 % of draws, by up to 281×**.
- The reason: (1 − q_n)·L(𝔊/(1 − q_n)) = min(ĉ_b𝔊, ĉ_g(1 − 𝔊 − q_n)), whose slope in q_n is ĉ_g, not L̄. **The correct bound is D·q·â(1 − â)^{n−1}·ĉ_g**, which held in all 200,000 draws.
- So N̄ = 1 + ln(ĉ_g·â/e)/ln(1/(1 − â)), not with L̄. At â 0.3, e 0.01: (ĉ_g, ĉ_b) = (1, 1), (4, 1), (10, 1) give stated N̄ 8.6 / 9.9 / 10.3 against correct **10.5 / 14.4 / 17.0**; the largest n* I could produce with no contact bids is 10 / 13 / 14.
- **The conclusion survives with the corrected constant:** the ceiling does not depend on his policy, and his only lever is through ĉ_g, logarithmically.

**(b) What the bound does not cover.** It is a bound per day. A breadcrumber holds her un-withdrawn for the whole year (withdrawn share 0.00 in AI3's own e2), so his lever moves from the height of her protest to the **length of her vigil**, which no per-day bound limits. And the "0.00 against 0.05–0.15" comparison is vacuous in this toy, because information bids are about zero for every partner: her 40 contact bids already reveal whether he answers today, so nothing is left to buy.

**(c) Stonewaller, 40 seeds** (7000+; AI3's exp.e1 unchanged): she gives up on **18/40** (median 53.5 days); false returns **1.8 per run (sd 2.7)**, against the designer's 9/12 and 3.5 on 12 seeds. The direction stands (worse than AH3's 0.7), the size is smaller, and fewer runs give up at all. Consistent refuser: 40/40, median 4 days, 0.23 false give-ups.

### 3.3 Objections with repairs
1. **The bound's constant is wrong** (counted). *Repair:* replace L̄ by ĉ_g (§3.2a); the proposition then holds as proved.
2. **The value of information is myopic** (one day, one decision), which is why the toy has no protest. The real decision is an optimal-stopping problem: a bid today is worth what it changes in every later day's decision. *Repair toward learning:* compute the bid's value under the Bayes-adaptive stopping problem over (𝔊, silence age), a one-dimensional dynamic programme updated nightly with her learned costs and his learned silence law. It is cheap, it produces a loud phase exactly where staying and leaving are close and his silence is young, and it stays policy-independent per day by the same Lipschitz argument (the value function is ĉ_g-Lipschitz in 𝔊).
3. **Duration lever** (item b). *Repair:* make the vigil's own cost part of what she learns: a futile vigil's cost should include the need deficit carried while engaged with a man who has stopped (her body's D integrated over the vigil), so a breadcrumber who keeps her waiting raises ĉ_b, not only ĉ_g. This also addresses the designer's "refuser direction is wrong" diagnosis without a model of other sources, since the unmet need is in her own body log.
4. **Learned costs lose to fixed on refusers** (designer's count; agreed). Item 3 is the learned repair; the cost metric in exp.e3 (missed need plus 0.4 per stopped day) is itself hand-chosen and should be the same body-unit loss she learns from.
5. **Stonewaller false returns** (agreed, smaller). *Repair:* the designer's sham-rate emission.
6. **Need-bids-at-chance twin case not run; the twin pass is degenerate** (agreed).

### 3.4 Learned values (L1 / L2 / L3)
| Value | L1 | L2 | L3 |
|---|---|---|---|
| ĉ_g, ĉ_b (episode costs) | yes, at resolution | resolved silences: a few to dozens a year; futile vigils rarely resolve | his returns raise ĉ_g, logarithmic in the bid ceiling (stated) |
| carried counts | yes, per partnership | very few partnerships in a life | none |
| silence law, cell prior | yes (AH3) | his completed silences | none |

### 3.5 Counts and table completeness
- **Omitted:** the one-day horizon of the VSI (a value with behavioural effect); D's dynamics constants in the toy (+0.2 a day, −0.05 per answer) used by the cost metric. Added: 3.
- **Rules:** 3 (row 10, two season rules; agreed) and the "withdrawn at w > ½" readout, which is counted only for statistics; **3**.
- **Own values:** about 24 + 3 = **27**.
- **Failed checks:** designer's (no loud phase; refuser temperament direction; learned loses to fixed; leaver history stays with refusers; stonewaller; seasons carried; twin degenerate) 7 **+ 1** (bound constant) **= 8**.

### 3.6 Novelty
Protest as the value of sample information for one's own decision, bounded per day independently of the other's policy, is new at the level of attention. Temperament as learned episode costs plus carried counts is a clean, borrowed-in-parts (Bowlby's working model, Bayesian decision theory) but new whole.

### 3.7 Cost (note)
≤ 200 VSI evaluations a day; the stopping DP of item 2 is a 1-D grid nightly. Negligible.

---

## 4. AI4, the return route: one jump-diffusion through his absence

### 4.1 Strongest form
His absence is one hidden stretch of a **jump-diffusion with two marks**: during the gap his attunement drifts, and a jump either ends the relationship or returns him at chance. "Gone" and "back but no longer tuned to me" become two marginals of one filter, with the jump hazard learned from population returns labelled by a prior-free test, depending on how he left. At return, latent kinds of return and his first acts toward her strain set her wariness, and the design reaches the Bayes limit of what she can see. If it works, she can welcome a traveller, mourn an abandoner slowly, and be wary of a returner, from one model and its learned population.

### 4.2 Re-runs
**(a) Jump world, 6 new seeds (31–36)** [cai2: ai4/reun_mis.py, AI4's reun_jump.py patched]: excess log-loss at 300 d **AI4 0.011–0.015**, drift-only 0.28–0.32, constant 0.17–0.21; at 30 d AI4 0.013–0.023. Replicates. Note what the comparison isolates: the "oracle constant" is fitted per gap length on the test set, and loses mostly because men differ in drift (in the pure-drift world AI4 already beats it 13–15×). **The jump's own value is AI4 against drift-only: 20–30× at 300 d.** That is the stronger claim, and it holds.

**(b) Misspecified worlds** (same seeds; same 300-day stop mass):
| World | 30 d: AI4 / drift-only / const | 300 d: AI4 / drift-only / const |
|---|---|---|
| constant hazard (control) | 0.013–0.023 / 0.067–0.084 / 0.22–0.38 | 0.011–0.015 / 0.28–0.32 / 0.17–0.21 |
| **Weibull hazard, shape 0.5** (most stops early in the gap) | **0.027–0.038** / 0.22–0.25 / 0.18–0.32 | 0.010–0.014 / 0.28–0.32 / 0.17–0.21 |
| **per-man frailty** (Gamma, shape 0.5) | 0.023–0.033 / 0.08 / 0.24–0.39 | **0.065–0.088** / 0.27–0.31 / 0.26–0.29 |
| labels noisier than the fit assumes (power 0.80, false 0.05) | 0.013–0.022 | 0.010–0.013 |

The learned hazard is robust to label noise, loses 2× at 30 days when stops cluster early, and loses 5× at 300 days under frailty (part of that is irreducible: a man's own frailty is unknowable from one return). It beats the constant everywhere.

**(c) The harm limit.** harm.py's Bayes column uses the generator's true parameters, so the limit is correct, and the abandoner's 0.33–0.36 against 0.36 is **at** it. The generator is also exactly the latent-class family (Gaussian class means with unit variance, Bernoulli announcement, class harm rates), so "within 0.002–0.006 nats of the limit" is a well-specified result.

### 4.3 Objections with repairs
1. **The hazard is constant in gap age** (counted from (b)). *Repair:* a piecewise-constant hazard on log gap age, with bins chosen by held-out likelihood, the same splice the designer already uses for the disruption level.
2. **No per-man frailty.** *Repair:* a hierarchical hazard h_j ~ population Gamma, updated by his own past returns (few, so mostly the population, which is honest).
3. **Every check is well specified.** *Repair:* run harm.py with heavy-tailed or correlated covariates and a different number of true kinds than K's range, and report the gap to the (then numerically computed) Bayes limit.
4. **The abandoner "failed check" is not a failure** under Report 56's rule; I do not count it. What should be shown instead is the decision cost at the limit: weight-hours fed to a harmful abandoner (8.5–9.9 of 40), against the cost of holding back a kind one.
5. **x₅ (his first-hour answer to her displayed strain) is his lever on her.** A harmful returner who learns to answer her strain in the first hour is fed more. That is not a Principle 6 breach (nothing optimises his face), but it is a manipulation route worth a row: T-exploit over his first-hour policy.
6. **Twin fails at ε = 0.10 on the sd scale** (agreed). *Repair:* the designer's whole-life baseline plus a learned need-to-strain map from her own need-only days.
7. **Days 30–60 in M and H, and the corpus mixture on W and H** (agreed, counted by the designer).

### 4.4 Learned values (L1 / L2 / L3)
| Value | L1 | L2 | L3 |
|---|---|---|---|
| h₀, γ, m_stop | yes, by likelihood | population returns with outcomes (pending G0; a real corpus with post-return probes does not yet exist) | none |
| latent classes, π_c, b₅ | yes, EM, K by held-out | population | x₅ is his lever on her (item 5) |
| spliced level, corpus weights | yes | his gaps for the weights; corpora for the rest | none |
| ρ̂_ann | yes | his announcements | an honest announcer earns a discount; a false one loses it |

### 4.5 Counts and table completeness
- **Omitted:** the jump generator's own form (exponential hazard, log-linear in z) is the model's form, listed as row 1; fine. The withdrawal window grid and the label horizon are listed. The x₄ standardisation and the AIC penalty are listed. I find no omission.
- **Rules:** 3 (agreed).
- **Own values:** **20 rows** (15 behaviour-bearing), as the designer counts.
- **Failed checks:** designer's 5 **− 1** (abandoner at the limit) **+ 1** (hazard constant in gap age) **= 5**.

### 4.6 Novelty
"Gone" and "stopped tuning to me" as two marks of one jump process during an unobserved stretch is new at the level of attention: she attends to the gap as evidence about *which kind of change* happened. Latent-class harm and corpus mixtures are borrowed and well used.

### 4.7 Cost (note)
41 Kalman steps per visit, two multiply-adds per bid, a K-class posterior at return. Microseconds.

---

## 5. AI5, the condensate in one currency

### 5.1 Strongest form
A memory is worth **what it later taught her, about him and about her own body, priced in her own strain at an exchange rate she learns** from her life, net of what recalling it costs and of the context of recall. A change in him is called by an e-detector whose false-alarm run length is guaranteed by a martingale, not by a fitted tail. If it works, a painful night that taught her something is kept and a night that only hurt is not, without an OR between two currencies, and the detector's guarantee does not erode with more blocks or heavier tails.

### 5.2 Re-runs
**(a) e-detector false alarms under AR(1) φ 0.3, 150 partners × 4 years = 600 partner-years** [cai2: ai5/ed.py, AI5's own, seeds 70000+]: **0.025 / 0.048 / 0.032 per year at k = 1 / 10 / 30** (budget 0.1; designer 0.030 / 0.070 / 0.020 on 100). Confirmed.

**(b) Twin, 48 new seeds (48000+)** [cai2: ai5/twin2b.py]: soft keep **passes at 2 % (UB95/sd 0.080)** and **fails at 5 % (0.170)** and 10 % (0.290). Confirmed (designer 0.075 / 0.198 / 0.280).

**(c) The conformal p is coded correctly.** p = (#{past > current} + U)/(t + 1) with t past points is exactly uniform; I checked for an off-by-one and there is none.

### 5.3 Objections with repairs
1. **"Whatever the dependence across blocks" is too strong.** ARL ≥ A needs each block's p to be uniform *given the joint past of all blocks* (so that the mean of the SR processes minus n is a martingale in the filtration where the alarm is a stopping time). That holds when the vector of blocks is i.i.d. over evenings with any contemporaneous dependence, not under lagged cross-block dependence and not under any temporal dependence. AR(1) at 0.3 passes empirically, not by the proof. *Repair:* state the condition; add a stronger AR row (φ 0.6) to show where it breaks; and use the designer's own drift repair (next item) for temporal dependence.
2. **Slow drift breaks the raw route; the residual route misses steps** (designer's count; agreed). *Repair toward learning:* score each evening by the likelihood ratio of "a step at j" against "no step" under a local-level model whose drift variance is learned **on a burn-in and frozen within each reference epoch**, and feed its conformal p to the same SR. Freezing is what stops the adaptive filter from absorbing the step; the epoch restart after an alarm keeps it learned.
3. **κ̂ is a correlational slope.** Her surprise u_t and her next-hour strain share causes (a bad day for him raises both), so κ̂ can be biased upward and prediction over-priced. *Repair:* fit κ within person with lagged surprise as an instrument for current surprise, or carry κ̂ as a posterior and keep a memory only if it is kept across that posterior.
4. **κ̂ loses to a fixed κ = 1 in one regime** (counted by the designer). Item 3 may explain part of it.
5. **Year-1 heavy-tail inflation 2.5–3.3×; daily-ish partings 6/12** (designer's counts; agreed). *Repair:* as the designer says (predictive likelihood for h; tail-index-weighted seed reference).
6. **Value, partings and detector not integrated** (counted).

### 5.4 Learned values (L1 / L2 / L3)
| Value | L1 | L2 | L3 |
|---|---|---|---|
| κ̂ | yes, regression | thousands of hours | none; confounded (item 3) |
| L̂_c | yes, CV | dozens of recalls per cluster | none |
| betting weights w | yes | a few changes per lifetime: mostly population | none |
| h (partings) | yes | a year of his gaps | none |
| context coefficients | yes | hours | removes his warmth from a memory's value |

### 5.5 Counts and table completeness
- **Omitted:** the responsibility cut-off 10⁻³ for leave-one-out scores; the 20 evenings used to learn the betting weights; the one-hour strain horizon in the κ̂ regression; the context covariate set (a form). Added: 3 values.
- **Rules:** 3 (agreed).
- **Own values:** 38 numbers + 3 = **41**.
- **Failed checks:** **6** (designer's; agreed). Item 1 is a corrected claim, not a failed check.

### 5.6 Novelty
Valuing a memory by what it later teaches her about her **own body**, in one currency with a learned exchange rate, is the most original idea in this round at the level of attention: what she keeps is decided by what it does for her future self, not by how it felt or how surprising it was. The e-detector is borrowed (Shin, Ramdas, Rinaldo; Vovk's conformal martingales) and well placed.

### 5.7 Cost (note)
O(k) SR updates and about 20 leave-one-out scores an evening; a 100-bag isotonic fit nightly. Under 1 ms an evening.

---

## 6. AI6, one mind (the boldest slot)

### 6.1 Strongest form
The five lines are one question about him (what is caused by him, what by her, and what it does to her body), answered by **one hierarchical generative model** of his and her streams, trained by **one multi-horizon ELBO with a sham-contrast term**, acting by **one rule**: keep her innate, satiable body variables in band, with information valued only for the decisions it serves. The gate, the echo discount and evidence-based giving up become readouts of one posterior: bond intake = (the posterior share of his act that answers hers) × (its effect on her body, read through her own model) × (not gone). If it works, it satisfies Principle 10 literally, replaces about 140 hand-set values across the lines with a body and a population, and makes every line's behaviour an ablation of one equation. Nothing else in the competition attempts that.

### 6.2 Re-runs [cai2: ai6/om.py, a patched copy of AI6's onemind2.py; ai6/exp2.py; seeds 100+]
| Case (24 seeds; steps 1,500–3,000) | bond intake / 100 | E[κ] | deficit |
|---|---|---|---|
| real, κ 0.5, answers at lag 1 (control) | 1.48 | 0.50 | 0.09 |
| **real, κ 0.5, answers at lag 2** (model assumes lag 1) | **0.006** | **0.001** | **1.00** |
| non-answerer (control) | 0.000 | 0.000 | 1.00 |
| non-answerer, shared warm blocks (20 % of 50-step blocks, both more active ×3) | 0.023 | 0.009 | 0.99 |
| harmful tracker, toy form (with the posterior-sign switch) | 0.000 | 0.49 | 1.00 |
| harmful tracker, design form ι = r·[e]₊ (no switch) | 0.001 | 0.49 | 1.00 |
| mixed partner, a = −0.25, design form | 0.020 | 0.51 | 0.99 |

- **Echo lever, 60 seeds:** twin **+1.7 % (se 1.2)**, live +1.0 % (se 1.5). The designer's +1.8 % (se 3.0) replicates; the one-sided 95 % upper bound is 3.7 %, so the 2 % bar is still unresolved.
- **The gate's emergence is the model's structure.** The toy's generative model contains the true contingency, κ·x_{t−1}, as a grid coordinate. A partner who answers one step later is read as a non-answerer and shut out completely. In the toy, "the gate emerges" means "a correctly specified posterior over the true contingency gives the right answer".
- **The harm readout holds without the sign switch** in the toy code (0.001 against 0.000): [e]₊ does the work. I withdraw that suspicion.
- **Shared warm days leak a little** (0.023 against 1.48 for a real partner): small in a correctly specified toy; unbounded in a learned network without an instrument (item 2 below).
- **In AI2's world the echo route over-feeds the reciprocator** (§2.2c: +16 to +19 % with a learned prior, +9 % with the population known, +22 to +27 % at ρ = 1). The toy's linear act hazard hides this.

### 6.3 Is one ELBO plus a sham contrast enough, or are hidden modules doing the work?
Mathematically, the ELBO learns a **predictive** model; the gate needs a **causal** quantity, Δ = ŷ(his act | her acts) − E_{Ã} ŷ(his act | Ã). Three things stand between them:
1. **The contrast identifies association, not direction.** On Seamless both people drive each other. Time-shifted copies of her acts break alignment, so 𝓛_sham teaches "her act at t predicts his at t + k". That includes his own rhythm entraining hers (she answers *him* and he continues), and shared turn-taking structure. A partner whose acts merely co-occur with hers can be read as answering.
2. **The do-query draws Ã from her habit prior p_ψ(a | z, u)**, and z contains his state. If the habit prior has learned to act when he is about to act, Ã carries the same confounding and Δ is biased toward zero or toward the confound.
3. **The lag and shape of answering are learned by ψ**, which is right, but then nothing guarantees the gate's error rates; the lines' nulls were built for exactly the drift and dependence a network will absorb into "answering".

**The hidden modules are therefore:** (i) the three innate intake forms, which *are* the gate's and the echo's logic stated as innate (answer → bond, own → gratitude, harm → strain); (ii) the regime set {present-answering, present-not-answering, away, gone} with semi-Markov durations, a hand-structured discrete latent; (iii) the toy's withdrawal at P(gone) > ½ with equal costs and one-step VSI; (iv) the proxy that defines e on Seamless (listener's own settling); (v) the calibration that AI2 shows is needed between attribution and her rate. None is fatal. Each is a stated form, and Principle 2 allows innate body forms; but they should be counted, and (i) and (v) are where the behaviour comes from.

*Repairs toward learning:*
- **An instrument in her life.** A random jitter of her act timing (a few hundred ms to a few s, the generalisation of AH4's deferral coin) makes Δ identified by randomisation on the Mac. On Seamless, restrict 𝓛_sham's credit to her acts that follow a long pause in his (a natural-experiment stratum), and report Δ's bias on held-out pairs with known turn structure.
- **Keep one e-value monitor on the gate's decision** (the designer's own open item 1), e.g. AI1's random-slot rank e-process, as a check on the posterior, not the mechanism.
- **Calibrate intake to her rate by self-simulation** (AI2's R3 applied to AI6's attribution): one gain per intake form, set so that a never-answering partner and an answering one leave her giving rate equal. That is learned by self-simulation, not set.

### 6.4 Training on Seamless: feasible?
- **FLOP arithmetic.** 6 × 6·10⁷ × 2.9·10⁸ ≈ 1.0·10¹⁷ per epoch is right. **But K = 8 sham copies each need a forward and backward pass through whatever layers see her acts**; if that is the backbone, the factor is about 9, not 2.5: ≈ 5·10¹⁸ over 5 epochs. At 30 % of an A100's 312 TFLOP/s that is about 50 A100-h, **$90 a run, $1,100 for a 12-run sweep**. Still cheap; the designer's $18–54 is low by about 2–4×. *Repair:* apply the sham contrast only at the prediction heads with her acts entering late (a late-fusion act pathway), which brings the factor back to about 2.5 and also makes Δ cheaper at inference.
- **What Seamless can teach.** ψ, the inverse model, the person level θ_H (people recur), and timing contingency. **It cannot teach e** (no interoception), the stop and harm hazards, or the body. The design says so. The first weeks of her life therefore rest on a proxy for e whose sign decides harm and bond. That proxy's definition is a hand choice and is counted.
- **SafeBayes nightly** needs posteriors at several η; with an amortised θ_D posterior and 16 particles it is minutes. Feasible.

### 6.5 M1 inference: feasible?
- **The 10 Hz loop** (forward pass plus 8 batched shams, about 1.1·10⁹ FLOP a step, 11 GFLOP/s) fits the M1 Pro GPU; 4–10 ms is plausible, launch overheads included. Memory under 0.6 GB is plausible.
- **The action rule does not fit as written.** Row 6 sets the planning horizon H to **one day of steps**; §8 budgets 10–25 ms for rollouts of the heads at 16 particles × 6 acts. A one-day rollout at 1–2 Hz is about 10⁵ steps × 96 rollouts ≈ 10⁷ head evaluations per decision, and rollouts of the heads without the backbone cannot carry the slow state that a day-long horizon needs. *Repair:* an **amortised value of D**, learned nightly by temporal-difference regression on her own model's imagined rollouts (the Dreamer construction), with a short explicit rollout (seconds) plus the learned value at its end. That is a second learned quantity, so it must be stated as a constraint the core derives (the Bellman equation of G), but it runs in milliseconds.
- **Keep-values by slot ablation** replay a day with and without each candidate slot. For the tens of new candidates a night this is minutes. For all 4,096 slots it is about 4·10¹⁷ FLOP, days on the M1. *Repair:* ablate only new candidates and track old slots' value by an influence approximation (gradient dot products, TracIn-style) updated during replay.

### 6.6 Are about 35 hand-set numbers truly all?
No. Beyond the body (set-points, bands, leaks, costs, weights: about 34), H, capacity, cadence and the ~5 population priors, I find these behaviour-bearing values:
- the weight of 𝓛_sham against the ELBO (it decides how much contingency the model learns);
- K (8) in training; the horizons {1, 5, 30};
- the four SSM time constants (1 s, 30 s, 10 min, 1 day), which set the timescales of mood and rhythm;
- the action temperature in π ∝ p_ψ·exp(−G) (implicitly 1);
- the scale of each intake form in body units (three; 0.4 in the toy);
- 16 particles (they set how fast the first weeks commit);
- the candidate act set (6) and the action rate (1–2 Hz);
- the e-proxy's horizon and features on Seamless.

That is **about 16 more numbers**, so **about 51 own values plus about 5 pending priors**. Still far fewer than the lines' 135–150 combined, which is the design's main debt argument, and it holds.

### 6.7 Objections with repairs (summary)
1. **Causal identification of Δ** (serious). Repair: §6.3 (jitter instrument; natural-experiment stratum; e-value monitor).
2. **Breadcrumbing raises protest 3.1×; transient withdrawals 5/12** (designer's counts; agreed). Repair: as the designer says, plus AI3's corrected per-day bound and the stopping-problem VSI of §3.3 item 2, which apply directly to G's VSI term.
3. **Attribution without calibration over-feeds a reciprocator in a non-linear world** (§2.2c; counted). Repair: §6.3, last bullet.
4. **The planning horizon cannot run as specified** (counted). Repair: §6.5.
5. **The gate's contingency structure is hand-specified in the toy** (lag 2 shuts out a real partner; counted). Repair: in the toy, a grid over lags (learned like the kernel in AI2); in the design, ψ learns it, under item 1.
6. **Guarantees traded for a tempered posterior** (designer's open 1). Repair: §6.3 second bullet. This is an operator question as much as a mathematical one.
7. **"Gifts as bids"** (§4 there): the total lever of a needy agent toward a reciprocator is positive by design. The bar question is genuine; I put it to the operator list.

### 6.8 Counts
- **Rules:** the three intake forms (counted as rules here, because they decide the gate and the echo); the toy's θ = ½ withdrawal (the design replaces it with body-unit costs, so it is a toy debt); **3** for the design.
- **Own values:** **about 51** (35 + 16), plus about 5 pending priors; **0 inherited gate values** (it uses none).
- **Failed checks:** designer's 6 + lag-2 shut-out + over-feeding in AI2's world + the infeasible horizon = **9**.

### 6.9 Novelty
New at the level of attention: **what she attends to in him is whatever resolves the decision that matters for her most deficient need**, and the same query splits each of his acts into "about her" and "his own". That is the whole competition's set of questions turned into one counterfactual query on one model. Borrowed parts (active inference's expected free energy, SafeBayes, Dreamer-style imagination, Seamless-scale sequence models) are many; the whole is new.

### 6.10 Cost (note)
Training about $90 a run by my estimate (the designer's $18–54 is low but the order is right). M1 inference fits at 10 Hz; the action rule needs the amortised value of §6.5 to fit; nightly work fits if slot ablation is limited to candidates. **No fatal cost.**

---

## 7. Summary

### 7.1 Counts (rules / own hand-set values / failed checks)
| Design | Rules | Own values | Failed checks | Designer's own count |
|---|---|---|---|---|
| AI1 | 2 | 19 new + about 30 carried | 5 | 0 / 16 (+~30) / 5 |
| AI2 | 4 | 26 (14 behaviour-bearing) | 8 | 3 / 14 + 10 grid / 5 |
| AI3 | 3 | 27 | 8 | 3 / ~24 / ~7 |
| AI4 | 3 | 20 rows | 5 | 3 / 20 / 5 |
| AI5 | 3 | 41 | 6 | 3 / 38 / 6 |
| AI6 | 3 | about 51 (+~5 pending priors), no gate values | 9 | 0 / ~35 / 6 |

Gate values are counted once, in AI1. AI2–AI5 read the gate in form only (AI2 reads nothing from it; AI3 reads p_cf; AI4 reads the probe scores and Ω's levels; AI5 reads I^del and Ω). AI6 replaces the gate and carries none of its values.

### 7.2 Fatal objections
**None.** Every objection above has a repair toward learning that keeps the core. The closest are AI6's causal identification of Δ (repair: an act-timing instrument in her life) and AI6's day-long planning horizon (repair: an amortised value of D).

### 7.3 Key repairs, toward learning
- **AI1:** randomise the bid window's slot among the 17 (validity by the coin); a learned dwell law for the low regime, with the speed–safety point set by w; one exchange rate for closing and reopening, the e-process as a validity floor; escrow from expected loss under learned costs.
- **AI2:** the at-most-once likelihood for both the learner and the limit (the limit is lower than claimed); remove the `right=1.2` cliff; try attribution × a self-simulated gain.
- **AI3:** the correct bound constant (ĉ_g); a stopping-problem VSI instead of the one-day VSI; the vigil's unmet need in ĉ_b.
- **AI4:** a gap-age hazard (spliced), a frailty level, misspecified harm generators.
- **AI5:** state the e-detector's condition; a frozen-epoch local-level likelihood-ratio for drift; κ̂ with an instrument or as a posterior.
- **AI6:** an act-timing instrument; an e-value monitor; intake gains calibrated by self-simulation (AI2's R3); an amortised value of D; slot ablation for candidates only; count the intake forms and the 16 omitted values.

### 7.4 Most original
**AI5.** Keeping a memory for what it later teaches her about her own body, priced in her own strain at a rate she learns, is a new answer to "what is worth remembering", and the operation is useful on its own beyond this engine.

### 7.5 Boldest
**AI6.** One model, one objective, one action rule for all five lines. Its toy overstates what emerges (the contingency is built into the toy's model, and attribution alone fails in AI2's world), but every failure has a learned repair, and it is the only design that makes Principle 10 literal.

### 7.6 Operator questions
- **The lever bar:** per arm (each partner type against her unanswered rate) or pooled; and in the first quarter, against the limit, which in AI2's world is lower than the +9.8 % stated (about +6–8 % by my estimate).
- **Gifts as bids (AI6):** must the total lever of a needy agent meet 2 %, or only its gratitude part?
- **One exchange rate or two (AI1):** may the gate reopen at a stricter rate than it closes?
- **Guarantees (AI6):** may the lines' frequentist bounds be replaced by a calibrated, tempered posterior with an e-value monitor?
- **The gate's speed–safety point (AI1):** faster closing on a stopped man (4–6 h) at 16–25 % wrong closes of a variable low man, or slower (9–16 h) at 0–2 %?
- Carried: a night kept for arousal alone (AI5); the record rule (AI1).

---

## 8. After reading CAI1 and CAI3

(Written after §0–§7.)

**Where we agree.** No fatal objection in any design (all three critics). AI6 is the boldest (all three). AI3's per-day bound is false as stated (CAI3 and I, independently, by different routes; CAI1 finds the same root cause, contact bids carry the information). AI1's variable-depression closes are real and learnable away (CAI1 names the W grid's 0.02 lower bound as a cause; my repair run extended the grid to 0.003 and they fall to 0–2 %). AI1's escrow-as-posterior is a hand form (CAI1, CAI3 and I). AI6's three intake forms count as rules (all three).

**What they found that I missed, and accept.**
- **CAI3, AI6:** the body law in §1.2 relaxes toward the set-point, so a need fills itself; and with H = one day, Proposition 1 fails inside the band (a sated agent is still drawn to top up). Both are failed checks I add: **AI6 → 11**. CAI3's repair (relax toward a starved resting level; discount the horizon by the forecast time to his next contact) fits my amortised-value repair: the learned value of D should be trained with that discount.
- **CAI1, AI6:** the keep-value is prediction only (𝓛 has no settling term), so a comfort memory is worth nothing; repair v = Δ𝓛 + ΔG priced at AI5's κ̂. Accepted; it is the natural AI5 × AI6 cross. Also CAI1's AI6-2: a man who always initiates feeds only gratitude, never the bond.
- **CAI3, AI1:** bids timed to his engagement break the rank e-process when shams sit at other moments. Same root as my fixed-slot break: exchangeability is an interface fact. **The random-slot coin covers both** if the 17 windows are interleaved within the same stretch of his engagement.
- **CAI3, AI3:** the simpler valid bound n* ≤ D·L̄/e. Both bounds are valid; mine (ĉ_g in place of L̄, per bid) is tighter when â is large, CAI3's when â is small. CAI3 also counts the contact-bid floor B·max(f, q) as the rule that actually carries the safety; I agree and add it: **AI3 rules → 4**.

**Where we differ.**
- **AI2's information limit.** CAI1 shows that a man who answers 10 % of gifts takes about 746 days to tell from a non-returner, so most of AI2's remaining gap is information under the population she learned. I show that the two-point limit learner uses the wrong (Poisson-cluster) likelihood and so overstates the limit. The two corrections pull in opposite directions. **Neither of us ran the honest limit**: the Bayes learner with the learned population and the at-most-once likelihood. Until then I withdraw the "+6–8 %" estimate as a figure and keep only the finding that the stated limit is derived under the wrong likelihood (still counted).
- **AI5's e-detector under lagged cross-block dependence.** CAI3 ran it and it held (0.008–0.021 a year). My point is that the proof does not cover it, not that it fails; the empirical pass stands, and I do not count it.
- **Most original.** CAI3 names AI6, with AI5 as runner-up; CAI1 names AI2's self-model of her own estimator as the most original single idea. I keep **AI5**: its operation (value a memory by what it later teaches her body, at a learned rate) is complete, tested in four regimes and useful alone, whereas AI6's responsibility query, in my runs, does not yet stand without AI2's calibration. All three picks stay on the shortlist under the sixth decision.

**Counts after reading** (changes only): AI3 4 / 27 / 8; AI6 3 / ~51 / 11.
