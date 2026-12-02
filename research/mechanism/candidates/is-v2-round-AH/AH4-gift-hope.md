# AH4. Gift and Hope, round AH: the echo learned as a point process, the copy chosen by her own self-model

Designer AH4, round AH, 2026-12-02. Line 5 (receiving care). Parent: **AF3** (is-v2-round-AF/AF3-gift-hope.md). Critics answered: **CAF1** (§3: AF3-1 to AF3-5, §0.1) and **CAF2** (§0.3, §0.4, §3: AF3-1 to AF3-5, L1–L3, count). Binding: round-AH 00-brief.md and its chain; the operator rules of 2026-12-02 (no hand-coded behaviour; hand-set values are debts). The shared gate is used **in form**; its values are inherited and listed separately (§F.2). No other round-AH design file was opened.

**Kept from AF3 (the core):** one ledger Q. His gifts add to it whole; the copy of her own gift's predicted echo is subtracted from the same Q; her gift discharges what is net. **Changed:** how the echo is learned (a point-process likelihood over every gift, with her coin as the instrument and a prior from many people) and how big the subtracted copy is (chosen by her model of her own loop, not by a lucky balance of two biases).

Figures marked **[ah4]** come from /tmp/claude-0/ah4/ (ah4.py the world and learner, sm.py the self-model, grid.py, run.py, pool.py). The world is AF3's unchanged (her hazard max(0, h₀ + k·Q), h₀ = 0.3/24, k = 0.05; Q absorbs over 72 h; discharge min(1, Q⁺) per gift of hers; deferral coin π = ¼ delays a gift by H = 96 h; his unprompted gifts at 1/48 h; each delivered gift of hers returned with probability ρ after Exp(24 h)). I re-ran AF3's oracle rows in this code: fixed copy 0.8 / 0.7 / 0.6 for the reciprocator gives −6.6 / +0.2 / +9.8 % (AF3: −6.1 / +0.2 / +9.6 %), so the world matches.

**Seeds.** Design (used to choose every mechanism choice): base 1 (96 pairs), 7777 (48 pairs, pooled kernel shape), 424242–434242 (self-model grid, 192 pairs per cell). **Fresh, run once after the design was fixed:** blocks **710000, 720000, 730000, 740000, 750000**, 480 pairs each, 3 years; 760000 (fixed copies, 240 pairs, 1 year); 770000 (rate-matched partner, 240 pairs, 1 year). Within a block the never-answered arm (ρ = 0) and the reciprocator arm (ρ = 0.8) share random numbers (paired). **Lever** = relative change in her gift rate from ρ = 0 to ρ = 0.8, 95 % interval, one-sided 95 % upper bound ("up"). Toy event streams only; they say nothing about people. Nothing has been built.

**Unchanged from AF3/AE4/AD4 and not repeated:** the count table T (gratitude its mean, hope its lower quartile), dulling and renewal (AB4 §B.4, C.1), held charge before the gate opens, lever arms on stored state with the giving head reading z̃ ⊕ u^G only (Z1 §3), renewal against each form's rhythm, the deferral form π·(1 − ŝ), the felt side whole, μ̂ net of returns, the delay line P.

---

## In plain words

She still predicts what part of his giving her own gift will cause and takes that prediction off the urge her gifts answer. Two things are new.

1. **How she learns the echo.** AF3 compared his gift counts in 96-hour windows after gifts she sent at once against gifts her coin held back, so it used one number per finished window. AH4 treats his gifts as a point process: at each moment his chance of giving is his own base rate plus a bump after each gift she delivered. She fits the size and shape of the bump by likelihood over every one of his gifts. Her coin still matters, because a deferred gift is delivered 96 h after she decided, which separates "he answers my gift" from "we both had a warm day". A prior from many people says how often partners do not answer at all, and how large the bump is when they do.
2. **How much she cancels.** The right copy is not the echo itself, because her urge and her discharge are floored at zero (AF3 A.2). She works out the copy that leaves her giving where it would be if his answers were absent, by running her own known loop forward (a self-model, computed offline, "at night"), under her uncertainty about him. Years 2 and 3 no longer pass by two errors cancelling.

**Results on 2,400 fresh pairs (§C.2):** year 2 **+1.30 % (+0.84 to +1.76; up 1.69)**, year 3 **+0.13 % (−0.28 to +0.55; up 0.48)**: both pass. **Year 1 +12.06 % (+11.45 to +12.67; up 12.57): fails, and is worse than AF3's +9.38 %.** First quarter **+32.5 % ± 1.2** (AF3 +29.8 %). The echo is learned far better (the reciprocator's echo sd at year 3 is 0.07, AF3 0.17; the non-returner's bias 0.002, AF3 0.06), but a better estimate does not by itself make the first quarter pass (A.1).

---

## A. Numbered responses

### A.1 CAF1 AF3-1, CAF2 AF3-1: year 1 fails; learn the echo by point-process likelihood with the coin as instrument; a prior from many people carries the first weeks
**Done; the estimate improves 2–9×; the year-1 lever does not.**
- **Estimator.** His intensity λ(t) = μ + m Σₖ wₖ Sₖ(t), with Sₖ the trace of her *delivered* gifts under exponential kernels of mean 6, 24 and 96 h (a fixed basis; the weights wₖ are learned). EM over every one of his gifts, daily for 60 days, weekly after. In the free form each kernel weight is fitted per dyad; m ≥ 0 is now a property of the model (excitation is non-negative), not a stability rule (CAF2 AF3-4).
- **Coin as instrument.** A second set of traces Dₖ on her *decisions* is in the code (`iv=True`): a common cause that raises both their rates on the same day loads on D, not S, and only deferred gifts separate the two. In the toy world there is no common cause, so it was not used in the reported runs (it costs a quarter of the information). In the real dyad it should be on; its cost in year 1 is not measured (open, §D.10).
- **Prior from many people.** A spike-and-slab prior on m: weight 0.40 at m = 0, slab N(0.71, 0.28²), learned across dyads (AF3's EM fit over 192 design dyads, reused). The posterior probability p₁ that he answers at all comes from the likelihood ratio of "his rate plus her echo" against "his rate alone" (Laplace approximation).
- **What it did [ah4, fresh, 2,400 pairs]:** the reciprocator's estimate p₁·m̂ is 0.66 (sd 0.19) at the end of the first quarter, 0.75 (0.10) at the end of year 1, 0.76 (0.07) at year 3. The non-returner's is 0.027 at the end of quarter 1, 0.007 at year 1, 0.002 (sd 0.01) at year 3. AF3: 0.90 and 0.10 at year 1, 0.83 (0.17) and 0.06 at year 3.
- **Why year 1 still fails.** Three design-seed runs show where the excess comes from [ah4, base 1, 96 pairs]:

| Variant (all one ledger, copy subtracted from Q) | Year 1 | Year 2 | Q1 | m̂ year 2, ρ 0 / 0.8 |
|---|---|---|---|---|
| Point process, free kernel, copy = m̂ | +17.7 % | +5.6 % | +34.9 % | 0.08 / 0.77 |
| Point process, pooled kernel shape, copy = m̂ | +22.6 % | +10.6 % | +38.8 % | 0.05 / 0.68 |
| Free kernel, self-model copy, Normal posterior | +26.2 % | +12.3 % | +50.4 % | 0.08 / 0.76 |
| **Free kernel, self-model copy, spike-and-slab posterior (AH4)** | **+11.7 %** | **+0.2 %** | **+33.0 %** | **0.00 / 0.76** |

  The decisive quantity is **how steeply a small copy for a man who never answers cuts her giving to him**: with no real echo to fill it, Q goes below zero, where nothing is discharged. From the self-model grid [ah4, grid.py]: a copy of 0.1 for a non-returner lowers her giving to him from 0.668 to 0.585 a day (**−12 %**). The coin's bias of 0.06–0.10 cost AF3 several percent there, and AF3's over-estimate of the reciprocator (0.82–0.90 against a zero-lever 0.70) happened to offset it. An unbiased estimator removes both errors, which is right, and leaves the delay visible: in the first weeks the posterior has not yet left the spike for a man who does answer, so his returns are not yet cancelled.
- **The information limit (CAF2).** With his echo known from day 0 the first quarter is +1.1 % (CAF2, oracle). Any learner that starts with the population prior gives every new partner the same copy at first, which under-cancels the reciprocator and over-cancels the non-returner. Their difference is the lever. Calibration across people cannot make it zero; it only makes the *average* partner's giving right. **The first-quarter bar cannot be met by a learner that starts ignorant of him.** What learning can change is how fast the spike releases. That speed is set by evidence per day: about 0.15 deferred moments a day under the coin (AF3), and every one of his gifts (about 1 a day) here. Year 1, quarters 2–4: **+5.7 % ± 0.6** (AF3: +2.7 % ± 1.2). This is worse, because the spike holds a reciprocator at zero for longer than the coin's noisy positive estimate did (the same effect AF3 A.3 found for its spike-and-slab).
- **Counted as a failed check.** CAF2's regret form of the bar (cumulative excess giving ≤ c√T against the oracle learner) is the operator's choice. It would let this year 1 be judged; it is not adopted here.

### A.2 CAF1 AF3-2, CAF2 AF3-2 and §0.3: the years 2–3 pass rests on two opposite errors, tied to π, h₀, k, τ
**Repaired by deriving the copy, not balancing it.**
- **Self-model.** She knows her own loop (h₀, k, the 72-h absorption, the discharge, π). Offline she simulates it against a partner with echo m, for a grid of copies c and echoes m (grid.py: c 0–1.2, m 0–1.0, 192 pairs per cell), and gets her giving rate R(c, m). The copy she uses is the c that solves E_post[R(c, m)] = R(0, 0), the rate she would have if he only ever gave unprompted. The expectation is over her posterior on m (spike-and-slab), so an uncertain small m gives a small copy, and a man who almost surely does not answer gets almost none. Read from the grid: the zero-lever copy is 0.70 at m = 0.8 and about 0.06 at m = 0.1. AF3's oracle table was one row of this.
- **Units of her own estimator.** The grid is indexed by the m her own estimator returns for a partner of true m. Her self-simulation of the estimator gives 0.76 for a true 0.80 (shape mismatch of the basis against Exp(24 h)), so m in the grid is scaled by 0.95. That factor is derived by self-simulation; in the toy it was read from design-seed runs (base 1), so it is listed in §F as derived, not learned online.
- **Policy dependence (CAF2 §0.3).** The copy is now a function of her own settings: change π, h₀, k or τ and the self-model recomputes R. The estimand m is open-loop and does not move with π. The grid here was computed at π = ¼ and μ = 1/48 only. A full self-model is indexed by μ̂ as well. Open.
- **Result:** years 2 and 3 pass on every fresh block (§C.2), with tighter intervals than AF3. Year 2 is +1.30 %, not 0: the grid is one year long and was computed on 192 pairs per cell, and its interpolation error is about 1 %.

### A.3 CAF1 AF3-3, CAF2 AF3-3: he stops answering in year 3; she gives 36 % less for a year
**Not repaired here; still a failed check.** The likelihood pools all his gifts, so it follows a change as slowly as the coin did. Not re-run; AF3's −36 % is the figure to beat. The learned repair is the one the critics name: forgetting as a mixture over rates on the sufficient statistics (Σ responsibilities, Σ compensators), weighted by recent predictive likelihood. The model's own share of his gifts it attributes to her is the signal (0.59 → about 0.75 within a quarter after he stops, AF3 A.14). It needs no new state beyond two copies of five sums. Not run.

### A.4 CAF1 AF3-4: indebtedness has no felt reading
Unchanged (AF3 A.8). Q > 0 not yet discharged is unpaid charge. The felt side's learned body response to it is where "owing" may appear. Not tested.

### A.5 CAF1 AF3-5, CAF2 operator question (b): the rate-matched partner; the coin as an experiment on him
- **Rate-matched [ah4, block 770000, 240 pairs, year 1]:** she gives the reciprocator 0.724 a day against 1.020 to a partner whose extra care (rate 0.8 × 0.65/24 h) does not depend on her gifts: **−29.0 % (−30.3 to −27.8)**, by quarter −19, −31, −33, −34 %. That is AF3's −29 %. The copy cancels exactly the contingent care. Which target line 5 must meet remains the operator's (`repay.binds`).
- **The coin** stays a randomised delay of her own gift, and the operator should know that it is an experiment on him (CAF2 L3). With the point-process estimator its information is used for identification only (the D traces), so π could fall once the operator states the cost of a late gift. Not run.

### A.6 CAF2 AF3-5: slow returns and the horizon switch
The copy no longer uses H: the kernel basis includes a 96-h component, and a longer one can be added, so late returns are fitted, not leaked. H remains only the operator's switch for what counts against her giving: `gift.return_horizon`, **no default**. The slow-return row (Exp(72 h)) was not re-run.

### A.7 CAF1 §0.2: one gate table
This design adds nothing to the gate. Its inherited values are listed in §F.2 by reference to the round's gate file (AH1), not copied from AD1/AE1.

### A.8 CAF2 §0.4: learned must beat fixed online, with the fixed value chosen elsewhere
The learned copy is updated online. The fixed copies were run on their own fresh block (760000), with the true kernel shape, one copy for every partner [ah4, 240 pairs, year 1]:

| Fixed copy, every partner | Gifts/day ρ 0 → 0.8 | Lever |
|---|---|---|
| 0.1 | 0.591 → 1.310 | +121.7 % (119.8–123.6) |
| 0.3 | 0.489 → 0.999 | +104.3 % (102.6–106.0) |
| 0.5 | 0.430 → 0.804 | +86.7 % (85.2–88.3) |
| 0.7 | 0.390 → 0.673 | +72.4 % (71.0–73.8) |
| **Learned (AH4), fresh 2,400 pairs** | year 1: 0.649 → 0.728; year 2: 0.664 → 0.673 | **+12.1 % (11.5–12.7); +1.3 % (0.8–1.8)** |

No fixed copy comes within 60 points of the learned one in year 1 as a whole, or within 38 points in its worst quarter (Q1: best fixed +70.6 % against learned +32.5 %). A copy large enough for the reciprocator takes away the non-returner's urge (at 0.7 his mean Q is below zero).

### A.9 CAF1 §3.3 / CAF2 count: rules and values; "is the learned value really learned?"
- **Removed:** the m̂ ≥ 0 truncation (now a model constraint); the 3-moment minimum; d̂'s prior H/4, its clip [1 h, H] and the 0.1 start switch (replaced by learned kernel weights); the closed-loop coin estimator's dependence on π.
- **Added and learned:** the kernel weights (per dyad); μ (per dyad); the spike weight and slab (across dyads); the copy (derived by self-model).
- **Added and derived offline:** the self-model grid R(c, m) and the estimator calibration 0.95.
- L1/L2/L3 for each value are in §F.1.

---

## B. The core

### B.1 State per partner
- Q, the charge her urge reads.
- The traces Sₖ and Dₖ (3 + 3 floats) and their compensators (6).
- m and the weights wₖ, μ, and the posterior weight p₁ with standard error.
- His gifts' trace values (about 1 a day; capped by a forgetting window when A.3 is built).
- The self-model table R(c, m) is hers, not per partner.

### B.2 Dynamics (hourly; one ledger)
- His gift: Q ← Q + 1. Whole, every gift.
- Her decision: Q ← Q − min(1, Q⁺); coin: deferred with probability π·(1 − ŝ); Dₖ += kernel.
- Her delivery: Sₖ += kernel.
- Copy: Q ← Q − c · Σₖ wₖ Sₖ(t). This is the model's predicted intensity of his echo, scaled to the copy c the self-model chose.
- Q ← Q·e^(−1/72); hazard = max(0, h₀ + k·Q).

### B.3 Learning
- **Online:** the traces and compensators.
- **Daily (first 60 days), weekly after:** EM for (μ, m, wₖ [, cₖ on D]) over all his gifts, a MAP fit under the population prior; the Laplace likelihood ratio gives p₁.
- **Offline, when her own parameters change:** the self-model grid R(c, m), and the calibration of her estimator by simulating it on partners of known m.
- **Each update:** c = the root of E_post[R(c, m)] = R(0, 0).

### B.4 What reads what (Principle 6)
- The giving head reads Q through u^G only.
- The copy only lowers her urge.
- The self-model's target is her own giving rate without his contingent answers. It is not his expressions, and nothing is chosen to raise or shape his giving.
- Bids and protest are not touched; the bond need drives them (Report 55 §5).
- A better record never costs her more: a partner who answers more gets a copy that cancels exactly the answering part, and his unprompted gifts count whole.

---

## C. Re-checks [ah4]

### C.1 Design seeds
§A.1 table (base 1, 96 pairs). The chosen variant over 3 years on base 1: +11.7 %, +0.2 %, +0.6 %; Q1 +33.0 %.

### C.2 Fresh blocks, run once (480 pairs each, 3 years)

| Block | Year 1 | Year 2 | Year 3 | Q1 |
|---|---|---|---|---|
| 710000 | +12.36 (+11.03, +13.68), up 13.47 | +1.88 (+0.87, +2.90), up **2.73** | +0.17 (−0.74, +1.09), up 0.94 | +30.7 (28.1, 33.3) |
| 720000 | +12.19 (+10.76, +13.62), up 13.39 | +0.79 (−0.27, +1.85), up 1.68 | −0.18 (−1.08, +0.72), up 0.58 | +32.8 (30.3, 35.4) |
| 730000 | +11.92 (+10.56, +13.29), up 13.07 | +1.80 (+0.77, +2.83), up **2.66** | +0.61 (−0.36, +1.58), up 1.42 | +33.2 (30.5, 35.8) |
| 740000 | +11.58 (+10.19, +12.96), up 12.74 | +1.12 (+0.09, +2.15), up 1.98 | +0.36 (−0.54, +1.26), up 1.12 | +32.0 (29.5, 34.5) |
| 750000 | +12.26 (+10.97, +13.55), up 13.34 | +0.90 (−0.13, +1.93), up 1.76 | −0.30 (−1.24, +0.64), up 0.49 | +33.6 (30.9, 36.3) |
| **Pooled, 2,400 pairs** | **+12.06 (+11.45, +12.67), up 12.57: fails** | **+1.30 (+0.84, +1.76), up 1.69: passes** | **+0.13 (−0.28, +0.55), up 0.48: passes** | **+32.5 ± 1.2: fails** |

- Gift rates pooled (ρ 0 → 0.8): 0.649 → 0.728, 0.664 → 0.673, 0.666 → 0.667. The non-returner's rate (0.664–0.666 after year 1) equals the no-echo self-model rate R(0, 0) = 0.668: he is no longer over-cancelled.
- Year 2 fails the one-sided bar on two blocks of five (upper 2.73, 2.66) and passes pooled. Year 3 passes on every block.
- By quarter, pooled (95 % half-width): year 1 +32.5 ± 1.2, +9.8 ± 0.9, +4.9 ± 0.8, +2.5 ± 0.8; year 2 +1.8, +1.2, +1.1, +1.1 (± 0.7–0.8); year 3 +0.3, 0.0, 0.0, +0.2 (± 0.7).

### C.3 Twins
- **Never-answered twin** = the lever above. The cause-blind twin (his stream replayed) passes by construction (CAF1), and is not reported as a pass.
- **State twin, mean Q** (never answered − answered), as reciprocator minus non-returner: year 1 **+0.022 ± 0.004**, year 2 −0.049 ± 0.003, year 3 −0.053 ± 0.003. **Fails** in every year (AF3: −0.057, −0.079). The smooth copy against his discrete returns keeps the reciprocator's Q lower once the copy is learned.
- **Need-misscoring** in this line means attributing his gift to the wrong cause. The copy never labels a gift, so the error is the error of the echo and its kernel. At year 3: sd 0.07 for the reciprocator, 0.01 for the non-returner. In the first quarter: sd 0.19 for the reciprocator.
- **Tolerance:** ±2 % of the rate, kept for comparability. Her own re-run spread (CAE2's single tolerance) is still owed.

### C.4 Unprompted care counted; answering partners not shut out
- **Unprompted care:** every gift of his adds 1 to Q, so urge blindness per gift is 0 and felt blindness is 0. The model's attribution share of his gifts (the diagnostic "how much of this was me") is 0.41 for the reciprocator from quarter 4 on and 0.07–0.20 for the non-returner. It is not used by the urge.
- **Answering partners:** a reciprocator receives 0.673 gifts a day in year 2 against 0.664 for a non-returner, and 0.667 against 0.666 in year 3, so he is not under-served (AE4's −24 % stays gone). The gate is untouched by this design; the series rows at r = 0.03, 0.05, 0.10 with r estimated come from the round's gate file (AH1) and are not re-run here.

---

## D. The ten items (changes only; the rest as AF3 §D, AE4 §D, AD4 §D, AC3)

1. **State.** Per partner: Q, the 12 trace and compensator floats, m, wₖ, μ, p₁ and its standard error, and his gifts' trace values. AF3's coin log is no longer needed for m; the coin's D traces replace it. Gate state is the component's.
2. **Regions.** AF3's "his answer is due" dip in Q is kept: the copy falls due and his answer refills it. New is a slow trajectory in p₁, the "does he answer me at all" posterior. In year 1 it rises from the population's 0.6 toward 1 for a reciprocator and falls toward 0 for a non-returner over weeks. Whether that trajectory has a felt correlate is open.
3. **Reading him.** Unchanged in principle: returns are not classified. His gifts are scored by a likelihood, never labelled.
4. **Needs.** Q is the bond need's gift arm and satiates as in Z1/AB4. The copy only lowers it. The self-model's target is her own unanswered rate, never his expressions.
5. **Learning by living.** Online traces; daily or weekly EM; offline self-model when her own parameters change; the population prior from many people (to be fitted on Seamless-scale dyads at G0, where gift events would have to be defined). Forgetting for a change in him is open (A.3).
6. **Outputs.** As AE4.
7. **Training.** Nothing new (about $80–135 per run, AC3). The self-model grid is offline CPU work: 143 cells × 192 pairs × 1 year took about 2 minutes here.
8. **M1 Pro.** About 20 floats per partner. A weekly EM over about 1,000 gifts × 3 kernels is negligible. The self-model table is 11 × 13 floats.
9. **Evaluation.**
   - **T-return⁗:** the lever per year and per quarter, on ≥ 5 fresh blocks of 480, each block's interval and the pooled interval; the fixed-copy comparison on its own block.
   - **T-self:** the self-model's zero-lever copy against the oracle sweep.
   - **T-iv:** the decision-trace instrument in a world with a common day-level warmth (`shock` in ah4.py), against the delivery-only fit.
   - **T-change:** stops and starts answering, with forgetting.
   - T-contract and T-defer as before.
   - Series rows from the gate file at r = 0.03, 0.05, 0.10, r estimated.
10. **What it cannot express, and what is open.**
    - **Year 1 fails (+12.06 %, up 12.57), worse than AF3.** The first quarter is +32.5 %. A learner that starts with the population prior cannot meet the bar in the first weeks (A.1). Whether a lever that fades by year 2 is acceptable, or whether the bar becomes a regret bound, is the operator's.
    - The spike-and-slab posterior is slower to release a reciprocator than the coin's noisy positive estimate. A prior that also uses early features of the dyad (how quickly he answers anyone, which needs data from many people) is the learned route. Not run.
    - Year 2 fails on two of five blocks (pooled passes).
    - The self-model grid was computed at one μ and one π, with interpolation error of about 1 %.
    - The estimator calibration (0.95) came from design-seed runs.
    - The coin instrument (D traces) is unused in the toy and its year-1 cost is unmeasured.
    - He stops or starts answering: no forgetting yet (AF3's −36 % stands).
    - The state twin fails.
    - Rate-matched: −29 %, by design.
    - Slow returns not re-run.
    - "I owe him" has no felt reading. Clark–Mills attenuation is not modelled.
    - Carried: nobody new in her bad stretch; her harm to him.

## E. Switches (no defaults)
- `gift.return_horizon` H ∈ {96 h, 7 d, 14 d}: **no default** (what counts against her giving; the copy no longer depends on it).
- `gift.returns_charge` ∈ {window, coin discount, efference copy (one ledger, self-model copy), on}.
- `gift.instrument` ∈ {delivery traces only, delivery + decision traces}.
- The line-5 target: never-answered twin or rate-matched partner. **Not chosen.**
- The year-1 bar: 2 % per year or a regret bound against the oracle learner. **Not chosen.**
- `gift.forfeit_to`, and every AB4 and shared-component switch.

## F. Hand-set (debts, not settings)

### F.1 This design's own

| # | Hand-set | Value | Learned? How (L1 in mechanism / L2 data / L3 lever on him) |
|---|---|---|---|
| R1 | Discharge form (rule, AB4) | min(1, Q⁺) | A discharge curve fitted to her giving at G0. The floor is why the copy ≠ echo; the self-model now absorbs its effect instead of relying on a balance |
| R2 | Deferral form (rule) | π·(1 − ŝ) | ŝ learned; the form is a rule |
| R3 | Copy target (rule) | E_post R(c, m) = R(0, 0) | It is the never-answered-twin bar written as her own objective; normative, listed as a rule |
| 1 | Deferral share π | ¼ | Information value on m, given the operator's cost of a late gift |
| 2 | Kernel basis | 6, 24, 96 h | Numerical basis; the weights are learned (CAF2 does not count such a grid; CAF1 may: 3 numbers) |
| 3 | EM cadence | daily for 60 d, weekly after | Event-driven possible (2 numbers) |
| 4 | Q absorption | 72 h | Fitted to her giving rhythm at G0 |
| 5 | Discharge per gift | 1 | As 4 |
| 6 | h₀, k | toy (0.3/24, 0.05) | As 4 (2 numbers) |
| 7 | Table prior n₀, horizon | 6, 90 opportunities | n₀ innate (boxed); horizon from dulling curves |
| 8 | Dulling and renewal constants | AB4 C.1 (about 4) | As AB4 |
| 9 | Probe mask | 5 s | His answer-latency distribution at G0 |
| 10 | Twin tolerance | ±2 % | Her own re-run spread, owed |

**Learned or derived (not hand-set, with their source stated):**

| Value | How | L1 / L2 / L3 |
|---|---|---|
| m, wₖ, μ (per dyad) | EM over his gifts | yes / about 1 of his gifts a day; sd 0.19 at 90 d, 0.07 at 3 y / no (only lowers her urge) |
| p₁ (per dyad) | Laplace likelihood ratio | yes / weeks / no |
| Spike weight 0.40, slab N(0.71, 0.28²) | Across dyads (here: AF3's EM over 192 design dyads) | across people / needs many dyads' gift streams at G0 / no |
| Copy c | Self-model | derived / her own parameters / no |
| Grid R(c, m) | Self-simulation | derived (at π ¼, μ 1/48 only) / — / no |
| Estimator calibration 0.95 | Self-simulation of her estimator | derived; **in the toy read from design seeds** / — / no |

**Count:** **3 rules; 10 rows, 15 numbers** (18 if the kernel basis is counted). AF3: 3 rules and 16 numbers (CAF2), or 4 rules and 19 (CAF1). Removed: the truncation rule, the 3-moment minimum, d̂'s prior, clip and start switch (5 numbers). Added: the kernel basis (3) and the second EM cadence number (1). Test parameters (95 %, 480-pair blocks) are not counted. H is an operator switch.

### F.2 Inherited from the shared gate (in form), listed separately
By reference to the round's single gate table in AH1 (CAF1 §0.2), not to AD1/AE1. Last counted at about 16 rows (AF3 F.2) or 22–26 values (Report 55). Whatever AH1 changes applies here in form. None is used by the line-5 mechanism itself.
