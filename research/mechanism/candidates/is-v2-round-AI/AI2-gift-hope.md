# AI2. Gift and Hope, round AI: exact likelihood, a learned population, and a self-model that also simulates her own estimator

Designer AI2, round AI, 2026-12-02. Line 5 (receiving care). Parent: **AH4** (is-v2-round-AH/AH4-gift-hope.md). Critics answered: **CAH1** (§4, AH4-1 to AH4-5; §0.1, §0.3) and **CAH2** (§0.2 item 2, §4.2–4.5, §6.3). Binding: round-AI 00-brief.md and its chain; the operator rules of 2026-12-02 (no hand-coded behaviour; hand-set values are debts; state bars against the information limit; in the first quarter target that limit). No other round-AI design file was opened. The shared gate is used in form only; its values are inherited and listed separately (§F.2).

**Kept (the core, AF3 → AH4):** one ledger Q. His gifts add to it whole. A copy of the echo she predicts from her own gift is subtracted from the same Q. The size of the copy is set by simulating her own loop: it is the copy that leaves her giving where it would be if he never answered.

**Changed:**
1. The echo is learned with the exact marginal likelihood on a grid, under one prior.
2. That prior is learned across dyads by empirical Bayes from a population that is not the test world.
3. Her coin enters the likelihood as a live instrument.
4. The self-model now simulates two things: her own loop, and her own *estimator*. So the units of what she believes are mapped onto the units of what he does over the whole support, not at one point.

Figures marked **[ai2]** come from /tmp/claude-0/ai2/:
- ai2.py: the world and the learner;
- grid.py: the self-model of her loop;
- eb.py: the population prior;
- cal.py: the self-model of her estimator;
- run.py and fresh.sh: the fresh blocks;
- fresh.out: the raw output.

The world is AF3/AH4's, unchanged. Her hazard is max(0, h₀ + kQ) with h₀ = 0.3/24 and k = 0.05. Q absorbs over 72 h, and each of her gifts discharges min(1, Q⁺). The coin (π = ¼) delays a gift by 96 h. He gives unprompted at 1/48 h. Each gift of hers that is delivered is returned with probability ρ after a delay drawn from Exp(24 h). As a check of the code, the self-model's no-echo rate is R(0, 0) = 0.667 (AH4: 0.668), and the zero-lever copy at m = 0.8 is about 0.7 (AH4: 0.70).

**Seeds.**
- Design, used for every mechanism choice: 1, 3 (learner checks); 5000–5002 (self-model grid, 160 pairs per cell); 100–107 and 200–207 (design population for the prior, 960 dyads); 300–302 (estimator self-simulation).
- **Fresh, each run once after the design was fixed:**
  - 810000, 820000, 830000: 480 pairs each, 3 years;
  - 850000: 480 pairs, year 1;
  - 860000 and 870000: the information-limit learner, 480 pairs each, year 1;
  - 840000: a partner who returns every gift, 240 pairs, 2 years.
- None of these overlaps AH4's (710000–770000), CAH2's (780000–800000) or CAH1's (900001+, 910001+).
- The two arms of a block (ρ = 0 and ρ = 0.8) share random numbers.

**Lever** = the relative change in her gift rate from ρ = 0 to ρ = 0.8, with its 95 % interval and the one-sided 95 % upper bound ("up"). These are toy event streams only; they say nothing about people. Nothing has been built.

**Unchanged from AH4/AF3 and not repeated here:**
- the count table T (gratitude is its mean, hope its lower quartile);
- dulling and renewal (AB4);
- charge held before the gate opens;
- the lever arms on stored state, with the giving head reading z̃ ⊕ u^G only;
- the deferral form π·(1 − ŝ);
- the felt side kept whole;
- the delay line P.

---

## In plain words

She still subtracts from her urge the part of his giving that she expects her own gift to cause. AH4 learned that part badly: its estimator was about three times slower than the information allows. AI2 replaces it with the exact posterior over a small grid of what he might be like:
- how many returns each of her gifts earns;
- how quickly they come;
- his own base rate;
- whether his gifts follow her *decision* to give (a shared warm day) rather than its *delivery* (an answer).

What she expects of a new man is a prior learned from many other people, not from him. To choose how much to discount, she runs her own loop forward ("at night"). She also runs her own way of learning forward against men she invents, so she knows how her beliefs relate to what men actually do.

**Result on 1,440 fresh pairs (3 blocks, pooled):**

| Period | AI2 | Information limit | AH4 | Bar |
|---|---|---|---|---|
| Q1 | **+14.1 % (13.3–14.9)** | **+9.8 %** (960 pairs: +9.9, +9.6) | +32.5 % | the limit |
| Year 1 | **+4.92 % (4.49–5.36), up 5.29** | **+2.2 %** (+2.19, +2.14) | +12.06 % | 2 % from Q2 on |
| Year 1, Q2–Q4 | **+2.09 % (1.58–2.61)** | about 0 | +5.7 % | 2 % |
| Year 2 | **+1.43 % (0.99–1.87), up 1.80: passes** | | +1.30 % | 2 % |
| Year 3 | **+1.18 % (0.73–1.63), up 1.56: passes** | | +0.13 % | 2 % |

The first quarter is now **1.44× the information limit**, against AH4's 3.3×. Year 1 is 2.2× the limit, against AH4's 5.5×.

---

## A. Numbered responses

### A.1 CAH2 §4.2 obj. 1, CAH1 AH4-1: AH4's estimator sits about 3× above the information limit
**Repaired. Q1 goes from +32.5 % to +14.1 %, against a limit of +9.8 %.**

- **Estimator.** His intensity is λ(t) = μ + m·S_d(t) + c·D_d(t).
  - S_d is the trace of her *delivered* gifts and D_d the trace of her *decisions*, both under a kernel with mean d.
  - The grid: m ∈ {0, 0.1, …, 1.2}; d ∈ {12, 24, 48 h}; c ∈ {0, 0.3}; μ ∈ (1/48)·{0.5, 0.67, 0.8, 1, 1.25, 1.5, 2}. That is 546 cells.
  - Each hour, every cell's exact log-likelihood is updated: ℓ += n·log λ − (m S_d + c D_d) − μ.
  - The posterior is the prior times exp(ℓ), recomputed daily.
  - There is no EM, no MAP and no Laplace step. There is one prior, not two (CAH2's three causes are all removed).
- **The prior** is learned across dyads by empirical Bayes: the NPMLE of the grid weights, from the marginal likelihoods of 960 year-long design dyads [ai2 eb.py].
  - Those dyads come from a population that is *not* the test world: ρ = 0 with probability 0.4, otherwise U(0.1, 1.0); d drawn from {12, 24, 48}; μ drawn from U(1/72, 1/36).
  - It learns P(m = 0) = 0.375 (truth 0.40), a broad spread over m = 0.1–0.8, and almost no mass on the decision-locked gain (P(c = 0.3) ≈ 0.001), because this population has no shared warm days.
  - Here it stands in for the G0 fit on many people's gift streams (§F).
- **The kernel shape** is not hard-coded anywhere (CAH2 obj. 3: AH4's SH is gone). It is a grid dimension with a learned prior.
- **What it did [ai2, fresh].**
  - The reciprocator's posterior mean m̂ is 0.60 (sd 0.07) at the end of Q1, 0.67 (0.03) at the end of year 1, and 0.68 (0.02) at year 3.
  - The non-returner's is 0.10 at the end of Q1, 0.02 at year 1, and 0.006 at year 3.
  - The reciprocator's p₁ (the posterior that he answers at all) is 0.94–0.95 in Q1 and 1.00 from Q2 on.
  - The posterior under-reads the true 0.8 because the toy partner returns a gift at most once, which a Poisson-cluster model cannot represent. A.3 shows how her self-model absorbs this instead of a hand factor.

### A.2 The information limit, derived and approached (operator rule; CAH2 §0.2 item 2, §6.3)
- **Definition.** The information limit is the lever reached by the Bayes learner that knows the test population exactly (half m = 0, half m = 0.8, kernel 24 h, μ = 1/48) and nothing about *him*, with the copy taken from the same self-model. No learner that starts ignorant of him can do better on this rule (R3), because R3's copy is the Bayes-optimal one for each arm given what she knows.
- **Why it is about 10 % (derivation).** Each delivered gift carries Kullback–Leibler information about his type:
  - ∫[λ₁ log(λ₁/λ₀) − (λ₁ − λ₀)] ds = **0.246 nats** for a reciprocator (λ₁ = 1/48 + 0.8·e^(−s/24)/24);
  - **0.196 nats** for a non-returner (the reverse divergence).
  - At about 0.67 deliveries a day, moving the posterior by a factor of 10 (2.3 nats) takes **about 14 days** for a reciprocator and **about 17 days** for a non-returner.
  - During those 2–3 weeks the copy is a mixture, so she under-cancels the one and over-cancels the other. The early per-arm error is about ±(30–50) %, and it lasts about 15–20 % of a 90-day quarter, so the Q1 lever comes to about 6–10 %.
  - Simulated [ai2, fresh 860000, 870000]: **Q1 +9.9 % and +9.6 %; year 1 +2.19 % and +2.14 %**. Per arm in Q1: non-returner −7.0 %, reciprocator +2.2 % against R(0, 0). This agrees with CAH2's +9–11 %.
- **How close AI2 gets:** Q1 **+14.1 %** pooled; per block +13.6, +14.8, +14.0; the year-1-only block 850000 gives +13.9. That is **4.3 points (1.44×) above the limit**. From Q2 on, quarters run +1.1 to +3.5 %, against about 0 for the limit.
- **Where the remaining gap is.** Almost all of it is the non-returner: −10.0 % against the limit's −7.0 % in Q1, while the reciprocator is +2.6 % against +2.2 %.
  - A learned population that is spread over small m (0.1–0.3) cannot rule out "he answers a little" for months. His p₁ is still 0.18–0.19 at the end of years 1–3, and the copy for him is 0.09 in Q1 and 0.01 by Q4.
  - This is information, not estimator error: a man who answers 10 % of gifts *is* in the population. The two-point limit is optimistic because it knows that no such man exists.
  - Against the limit for *the population she learned* (a Bayes learner with the true heterogeneous prior), the gap would be smaller. That limit was not run; it is open.
- **Counted as a failed check:** Q1 is +14.1 % (the bar targets the limit, +9.8 %) and year 1 is +4.9 % (limit +2.2 %). The lever from Q2 on is +2.09 % (1.58–2.61): borderline against the 2 % bar.

### A.3 CAH1 AH4-2, CAH2 obj. 5: the 0.95 calibration was one point; ρ = 1.0 failed year 2 (+6.9 %)
**Repaired toward learning; the escalation is gone, but there is now an over-cancellation of −3.1 % (failed check).**

- **Her self-model has two parts.**
  1. *Her loop:* grid.py computes R(κ, m, d), her giving rate with a copy κ·S_d against a partner (m, d). The grid covers κ 0–1.6, m 0–1.2 and every d, with 160 pairs per cell, and is made monotone in κ. It is indexed by the kernel too (CAH2 obj. 3).
  2. *Her estimator:* cal.py runs her own learner, with her prior and her copy, against invented partners of true m ∈ {0, 0.2, …, 1.2} at every d. Her posterior means are 0.03, 0.19, 0.38, 0.55, 0.69, 0.79 and 0.84. This is a full map from true m to her estimate; its inverse re-indexes R into the units of her beliefs.
  - So no number is read from design seeds at one m. Both maps are her own simulations, recomputed whenever her prior or settings change.
- **A man who returns every gift [ai2, fresh 840000, 240 pairs, 2 years].**
  - Year 1: +7.36 % (6.54–8.19); Q1 +21.3 %.
  - **Year 2: −3.10 % (−4.19 to −2.02)**, against +6.9 % for AH4.
  - The copy rises to 0.94. Her estimate saturates near the top of the map (her estimate is 0.79 at m = 1.0 and 0.84 at m = 1.2), so the inverse map is flat there and over-reaches.
  - The cause is that the prior learned almost no mass above 0.9. The design population's ρ ≤ 1.0 is read low by the misspecified likelihood, and the NPMLE inherits that.
- **Repair (learned, not run):** make the likelihood exact for a partner who answers at most once per gift. Each gift of hers is a latent "answered at τ, or never", which is a per-gift mixture with a forward–backward over open gifts; it is cheap with ≤ 10 gifts open. Then the estimator is unbiased, and the map and the NPMLE stop compounding. Until then the ρ = 1.0 row is a failed check on the per-arm reading: she under-gives to him by 3 %.

### A.4 CAH2 §4.2 obj. 2: the coin instrument was dead code
**Repaired.** The decision-locked gain c is a grid dimension. Its likelihood includes its compensator, it enters p₁, and the copy cancels only the delivery-locked part m·S_d. The c posterior moves.

In a world with no shared warm days, the learned prior gives c = 0.3 a mass of about 0.001, so the instrument is live but costs almost nothing. That is the value CAH2 predicted.

**T-iv** (a world where 20 % of days are warmer for both of them, `shock` in ai2.py, with the prior learned on a design population that has such days) was **not run**. It is open.

### A.5 CAH1 AH4-1: per-arm checks for the first year
Reported throughout (§C), against R(0, 0) = 0.667.
- **Q1, AI2:** non-returner −9.7 / −10.3 / −10.0 %; reciprocator +2.6 / +3.0 / +2.6 %.
- **Q1, information limit:** −7.0 / −7.2 % and +2.2 / +1.6 %.
- AH4 was −8 % and +22 %, so **the escalation with an answering man is gone (+22 → +2.6 %)**. What remains is mostly holding back from a man who does not answer, which is the cheaper error under Principle 6.
- **Boundedness:** her rate never exceeds 0.68 a day in any quarter or arm, against 0.82 for AH4.
- **Regret bound and non-exploitability** (the maximum lever over a family of his return policies, such as selective or timed returns) were not run. They are open, and they are the right Principle 6 test (§D.9).

### A.6 CAH1 AH4-3: the self-model assumes she knows her own loop
**Partly repaired in form.** The self-model is now a simulator that *also* contains her estimator, so it is a model of her as a learner, not only as a hazard.

The loop parameters (h₀, k, 72 h, the discharge) are still the true ones. The learned route is to fit a forward model of her own giving from her logged decisions (thousands of them), to propagate its posterior into E_post R, and to test T-self against the true loop. Not run.

### A.7 CAH1 AH4-4 and AH4 A.3: a change in him (−36 % for a year) and "I owe him"
- **Change, not run here.** In the grid learner this is a discount on the cells' log-likelihoods, ℓ ← γ·ℓ, run with a small bank of γ values weighted by their recent predictive likelihood (CAH2's simpler form of AH4's own repair). It needs one extra copy of the grid per γ. AF3's −36 % stands as the figure to beat; carried as a failed check.
- **"I owe him":** unchanged (AH4 A.4).

### A.8 CAH1 AH4-5: the state twin fails
Not repaired. Mean Q in the reciprocator arm is 0.252–0.255 and in the never-answered arm 0.294–0.295, a difference of −0.04 (failed).

The repair named by CAH1 fits this learner directly: subtract the *predicted event distribution*, Σ_open gifts P(not yet answered)·hazard_d(age), not the smooth intensity. Its event-level form is the at-most-once likelihood of A.3. Not run.

### A.9 CAH2 obj. 4: the fixed-copy comparison was a straw man
Accepted. The fair fixed rule is a two-type rule chosen on other seeds: a fixed copy applied once a fixed count of his returns has been seen. It was not run here.

What was shown instead is that every learned value beats its fixed predecessor on fresh seeds:
- the exact-likelihood posterior beats AH4's EM and Laplace step: Q1 +14.1 against +32.5 %;
- the self-simulated estimator map beats the single 0.95: the ρ = 1.0 partner in year 2 is −3.1 against +6.9 %, about half the distance from 0 but in the opposite direction.

AH4's comparison of one copy for every partner (A.8 there) stands as a lower bar.

### A.10 CAH1 §0.1: no felt gradient before the switch
The posterior over (m, d, c, μ) is continuous state, and so are p₁, the attribution share and κ. The latent can read them (Principle 2).
- The trajectory "does he answer me at all" can now be measured: the reciprocator's p₁ is 0.94 in Q1 and 1.00 after; the non-returner's is 0.34 in Q1 and 0.18 after.
- Whether a felt region forms along it ("hoping he will answer") is open.

---

## B. The core in equations

**State per partner:** Q; the traces S_d and D_d (3 + 3 floats); the log-likelihood grid ℓ (546 floats); the compensator per (m, d, c) cell (78 floats).

**Shared across partners:**
- the prior π₀(m, d, c, μ), learned across people;
- R(κ, m, d), 17 × 13 × 3 floats;
- the estimator map m̂(m), 7 floats.

**Hourly:**
- His gift: Q ← Q + 1. Every gift, whole.
- Her decision: Q ← Q − min(1, Q⁺); deferred with probability π(1 − ŝ); D_d += kernel.
- Delivery: S_d += kernel.
- ℓ(m, d, c, μ) += n·log(μ + m S_d + c D_d) − (m S_d + c D_d + μ).
- Copy: Q ← Q − κ·Σ_d P(d | data)·S_d.
- Q ← Q·e^(−1/72); hazard = max(0, h₀ + kQ).

**Daily:**
- w = π₀·e^ℓ / Z;
- κ solves Σ_{m,d} w(m, d)·R(κ, m̂⁻¹(m), d) = R(0, 0) (R3).

**Offline, whenever her settings or prior change:**
- R by simulating her loop;
- m̂(m) by simulating her learner;
- π₀ by NPMLE over many dyads' marginal likelihoods.

**Principle 6.**
- The copy only lowers her urge.
- The target of R3 is her own giving rate when unanswered, never his expressions.
- The instrument separates his answer from shared weather and does not try to shape him.
- Bids and protest are untouched (Report 55 §5).
- A partner who answers more gets a copy that cancels the answering part only, and unprompted gifts count whole.

---

## C. Re-checks [ai2, fresh, run once]

### C.1 Blocks (lever %, 95 % interval, one-sided upper bound)

| Block | Q1 | Year 1 | Year 2 | Year 3 |
|---|---|---|---|---|
| 810000 | +13.6 (12.3, 14.9) | +4.44 (3.72, 5.16), up 5.04 | +1.43 (0.63, 2.22), up **2.09** | +0.83 (0.02, 1.63), up 1.50 |
| 820000 | +14.8 (13.4, 16.2) | +5.33 (4.54, 6.11), up 5.99 | +1.48 (0.73, 2.22), up **2.10** | +1.55 (0.77, 2.33), up **2.20** |
| 830000 | +14.0 (12.6, 15.5) | +5.01 (4.25, 5.76), up 5.64 | +1.40 (0.65, 2.15), up **2.03** | +1.17 (0.42, 1.92), up 1.80 |
| 850000 (year 1 only) | +13.9 (12.5, 15.3) | +4.77 (4.08, 5.45), up 5.34 | | |
| **Pooled 810–830 (1,440)** | **+14.1 (13.3, 14.9)** | **+4.92 (4.49, 5.36), up 5.29** | **+1.43 (0.99, 1.87), up 1.80** | **+1.18 (0.73, 1.63), up 1.56** |
| Information limit 860000 / 870000 | +9.9 / +9.6 | +2.19 / +2.14 | | |
| ρ 1.0 partner, 840000 (240) | +21.3 | +7.36 | **−3.10 (−4.19, −2.02)** | |

- **By quarter, pooled:** Q2–Q4 +2.2 to +3.5 then +1.1 to +2.1; year 2 +0.5 to +2.1; year 3 +0.1 to +2.1.
- **Gift rates (ρ 0 → 0.8):** year 1 0.640 → 0.671; year 2 0.660 → 0.669; year 3 0.662 → 0.670.
- **Pass and fail:**
  - Year 2 passes pooled but fails the per-block upper bound on all three blocks, by 0.03–0.10.
  - Year 3 passes pooled and on two of three blocks.
  - Years 2–3 sit about 1.2–1.4 % above zero, against AH4's +1.3 and +0.1. The cause is the slow release of the non-returner's small residual p₁ (A.2), not escalation: the reciprocator arm's rate equals R(0, 0) ± 0.003.

### C.2 Twins
- **Never-answered twin:** the lever above.
- **State twin:** fails (A.8).
- **Need-misscoring** here is attribution error. The reciprocator's m̂ has sd 0.07 in Q1 and 0.02 at year 3. The non-returner's residual p₁ is 0.18.
- **Tolerance:** ±2 % (her own re-run spread is still owed).

### C.3 Unprompted care counted
- Every gift of his adds 1 to Q, so blindness of the urge and of the felt side per gift is 0 by construction.
- The diagnostic attribution share ("how much of this was me") at Q4 is 0.44 for the reciprocator and 0.02–0.03 for the non-returner (limit learner: 0.50 and 0.00).
- The share is not used by the urge.

### C.4 A gift-returning partner (ρ = 1.0)
Year 2 is −3.1 % (A.3): no longer escalation, but an over-cancellation. Failed check.

---

## D. The ten items (changes only; everything else as AH4 §D, AF3 §D, AE4 §D)

1. **State.** Per partner: Q, 6 traces, 546 log-likelihoods and 78 compensators. Shared: π₀, R and m̂(m). Gate state belongs to the gate.
2. **Regions.** "His answer is due" (a dip in Q, refilled by his answer) is kept. The posterior trajectory over (p₁, d) is new continuous state, and whether "hoping he will answer" forms there is open.
3. **Reading him.** By likelihood; gifts are never labelled.
4. **Needs.** As AH4. R3 targets her own unanswered rate.
5. **Learning by living.**
   - Hourly: likelihoods.
   - Daily: the posterior and κ.
   - Offline: R, m̂(m) and the population prior.
   - Forgetting is open (A.7).
6. **Outputs.** As AE4.
7. **Training.** Nothing new. The self-model grids took 18 s (loop) and 32 s (estimator) of CPU here, and the NPMLE 23 s.
8. **M1.** About 630 floats per partner and about 1 k multiply-adds per hour per partner. Negligible.
9. **Evaluation.**
   - The lever per quarter and per year on ≥ 3 fresh 480-pair blocks, with the pooled interval, **always reported next to the information-limit learner on the same footing**.
   - Per-arm rates against R(0, 0).
   - The ρ ∈ {0.2, 0.4, 1.0} rows.
   - T-iv (shared warm days).
   - T-exploit: the maximum lever over his return policies (selective, timed to her Q).
   - T-change; T-self.
   - Series rows from the gate file (AI1) at r = 0.03, 0.05, 0.10 with r estimated; not re-run here, since this design reads no gate quantity in its line-5 mechanism.
10. **What it cannot express, and what is open.**
    - Q1 +14.1 % against a limit of +9.8 %; year 1 +4.9 % against +2.2 %.
    - Year 2 fails its per-block upper bound on all three blocks.
    - ρ = 1.0 is over-cancelled by 3 %.
    - The likelihood is wrong for a man who answers at most once per gift. The exact per-gift model is the next step, and it also repairs the state twin.
    - T-iv, T-exploit, T-change and T-self were not run.
    - The limit for her learned population was not computed.
    - The self-model assumes her true loop.
    - "I owe him" has no felt reading.
    - Carried: nobody new in her bad stretch; her harm to him; Clark–Mills attenuation.

## E. Switches (no defaults)
- `gift.return_horizon` H ∈ {96 h, 7 d, 14 d}: **no default**. This is what counts against her giving; the copy does not depend on it (the kernel grid fits late returns).
- `gift.returns_charge`.
- `gift.instrument` (decision-locked gain on or off; on by default in form, with its weight learned).
- The line-5 target: never-answered twin or rate-matched partner. **Not chosen.**
- The year-1 bar: 2 %, the information limit, or the per-arm, regret and non-exploitability checks. **Not chosen.**

## F. Hand-set (debts, not settings)

### F.1 Own

| # | Hand-set | Value | Learned route |
|---|---|---|---|
| R1 | Discharge form (rule) | min(1, Q⁺) | Fit to her giving at G0 |
| R2 | Deferral form (rule) | π(1 − ŝ) | ŝ learned |
| R3 | Copy target (rule, normative) | E_post R(κ, ·) = R(0, 0) | The never-answered-twin bar as her objective |
| 1 | π | ¼ | Value of information on c, given the operator's cost of a late gift |
| 2 | Q absorption | 72 h | G0 |
| 3 | Discharge per gift | 1 | G0 |
| 4 | h₀, k | toy | G0 (2 numbers) |
| 5 | Posterior and κ cadence | daily | Event-driven possible |
| 6 | Table prior n₀, horizon | 6, 90 | As AH4 (2) |
| 7 | Dulling and renewal | about 4 | As AB4 |
| 8 | Probe mask | 5 s | G0 |
| 9 | Twin tolerance | ±2 % | Her re-run spread, owed |
| G | Grid resolutions: m (range, step), d basis (3), c levels (1), μ (range, count), κ (range, step) | 10 numbers | Numerical; refine until the result stops moving |

**Count: 3 rules; 14 numbers, plus 10 grid-resolution numbers** (24 if grids are counted as CAH1 counts them). AH4 had 15 (CAH2: 23; CAH1: 24).

**Removed:**
- the EM Gamma prior (2);
- μ's pseudo-counts (2);
- the kernel shape SH (3);
- the 0.95 calibration (1);
- the second EM cadence number (1);
- the spike-and-slab values (3), now learned by NPMLE.

**Population-pending (flagged, not counted as hers):** the toy design population that the NPMLE was fitted on (ρ = 0 with probability 0.4, U(0.1, 1.0), the μ range, the delays: about 5 numbers). It stands in for G0's many dyads. It was chosen *not* to equal the test world, so the prior is not an oracle (CAH1 §0.3).

**Learned or derived:**
- the posterior (per dyad);
- π₀ (across dyads);
- R and m̂(m) (self-simulation);
- κ (from them).

L3 holds for every one of them: each only lowers her urge.

### F.2 Inherited gate values
By reference to the round's gate file (AI1), not added. None is read by the line-5 mechanism.
