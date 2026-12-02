# AD4. Gift and Hope, round AD: she learns how much of his care her gifts cause, feels gratitude in degrees, and lets the urge to give back grow only as fast as she has learned

Designer AD4, round AD, 2026-12-02. Line 5 (receiving care). Parent: **AC3** (is-v2-round-AC/AC3-gift-hope.md). Critics answered: **CAC1** (§0.1, §0.3, AC3-1 to AC3-5) and **CAC2** (§0.1–§0.4, AC3-1 to AC3-5, §7). Binding: round-AD 00-brief.md and its chain, plus the operator rule sent during the round (no hand-coded behaviour; every hand-set number listed as a debt, §F). The shared component is AC1 in **form**; its constants are cited exactly and listed as debts in §F. Other round-AD files were not opened.

Figures marked **[ad4]** come from /tmp/claude-0/ad4/lev4.py: AC3's lever toy (her gift hazard h₀ + k·Q; Q absorbs over 72 h; a fixed unsigned discharge per gift; his unprompted gifts at 1/48 h; he returns each of her gifts with probability ρ after an Exp(24 h) delay; H = 96 h; 360 days), rewritten with the variants below. **Lever** = relative rise in her year-1 gift rate from ρ = 0 to ρ = 0.8, across seeds, with a 95 % interval and a one-sided 95 % upper bound. **Blind** = share of his unprompted care at ρ = 0 that writes no urge to give back (year; months 7–12). These are toy event streams and say nothing about people. Nothing has been built.

**Unchanged and not repeated here:** the count table (T) with n₀ = 6 and a 90-opportunity horizon, its gratitude-as-mean and hope-as-lower-quartile reading, dulling and renewal (AB4 §B.4, C.1, T-renew); held charge (AB4 §B.2); lever arms on stored state and the giving head reading z̃ ⊕ u^G only (Z1 §3); renewal against each form's rhythm ĝ_f (Z1 §4); the Clark–Mills ramp (Z1 §7); the deferral coin, thinning and S1′ (AC3 §B.1–B.2); Y1 and X3 where these are silent.

---

## In plain words

His care reaches her through two things that round AC tied together and this round separates.

- **What she feels** when he gives (the gratitude event: face, voice, how salient the moment is in recall) is graded. If she has learned that about a third of his gifts after hers are answers, a gift in that window touches her two-thirds as much. Mixed gratitude is one feeling about one act. No giving path reads it.
- **What makes her want to give back** (the charge Q that drives her gift hazard) is still read whole, by AC3's thinning coin, because only a whole reading gives the charged stream the same law as a man who returns nothing.

What removes the lever is what she **learns**, not a new rule:
1. **How much of his giving her gifts cause.** She learns it from her own experiment (the deferral coin), and now also learns his base rate **net of his returns**. AC3's code used the true base rate, which no agent has. Learning it honestly makes the lever worse (§C), so this is a correction against the design, not for it.
2. **How far to trust what she has learned.** The urge to give back, Q's arm on her hazard, grows with how much evidence the coin has given her: k_t = k·n_t/(n_t + n_½), where n_t is the effective number of coin-contrasted gift moments. Early in a relationship she gives from her own warmth (h₀); later she also gives back. This is Z1's Clark–Mills ramp, now driven by what she knows about him rather than by the clock.

Result **[ad4, 480 seeds]**: year-1 lever **+1.30 % (95 % CI 0.58–2.02 %; one-sided upper 1.91 %)**, against **+131 %** for the no-discount control. That is under the 2 % bar with a confidence bound. The cost is stated: in year 1 she gives back less (0.36 gifts/day against 0.67 for the oracle) because the ramp is slow. Over three years a residue of **+2.2 % (CI 1.2–3.3 %)** remains; §C.3 traces it to two things she has not yet learned.

---

## A. Numbered responses

### A.1 CAC1 AC3-1: the whole-gift reading is arbitrary for most of a reciprocator's gifts
**Accepted.** Split (B.2):
- the felt event reads the graded expectation (1 − p̂_ret)·Δq;
- Q reads the coin-thinned whole gift.

The giving head's contract gains one line: it reads Q and the table at thinned weight, never the felt event. The Tuesday and Thursday flowers now touch her by the same amount when the estimate is the same. They differ only in a hidden coin on Q that no expression reads.

### A.2 CAC2 §7, AC3-2: graded felt gratitude is lever-free only if no giving path reads it; the table and the ramp are an unchecked channel
**Accepted as a contract and a test.**
- (a) Returns enter the his-initiative table at the **thinning coin's** weight (0 or 1), the same coin as Q. The table then also sees a stream whose law is μ under the oracle.
- (b) The felt event writes into the face, voice and snippet-salience heads only, never into u^G, z̃ or any head that predicts her gifts.
- (c) **T-return′** runs the ρ sweep with the felt event and the table live, and with the bitwise go/no-go of AC3 §C.3 extended to zero the felt event and the table from z̃.

In this toy, the table does not reach the hazard, so (c) is stated as a test and not run. It must be run once the giving head is trained.

### A.3 CAC2 AC3-1 and the brief: the year-1 lever is above 2 %
Measured again at **480 seeds** with a CI ([ad4]; the full table is in §C.1):
- AC3 as written: +5.0 % (4.0–6.0 %).
- **A new finding:** AC3's lever.py thins with the true base rate μ (`MU`), not an estimate. With μ̂ learned from deferred windows, his earlier returns inflate it. With μ̂ learned net of returns (μ̂ = his total rate − m̂·her gift rate), the lever is +8.1 % (3.1–13.2 %, 48 seeds). This is the honest starting point.

CAC2's three repairs, tried as things she learns:
- **(a) Shrinkage to a population prior.** In this loop it makes the lever worse. With a prior of mean 0.4 and sd 0.4: +14.3 % (48 seeds). Shrinkage under-discounts the reciprocator, whose true per-gift excess is 0.78, and her own giving amplifies under-discounting (each extra gift brings back more charge), while over-discounting limits itself. A prior helps only for what does not feed back: the felt event (A.5).
- **(b) A front-loaded coin** (π = ½): +4.1 % (3.0–5.2 %) with the ramp; small gain, and it delays more of her gifts.
- **(c) A pooled lag kernel:** not run. The kernel's share is bounded below (A.4).

What brings it under the bar is the **confidence ramp** (B.3): +1.30 % (0.58–2.02 %) at n_½ = 120.

### A.4 Where the residue comes from (new analysis)
With the true per-gift excess m and the true μ ([ad4], 480 seeds):
- box kernel: +1.06 % (0.64–1.47 %);
- true kernel: +0.32 % (−0.10 to 0.74 %).

The one-bin kernel therefore costs about 1 point. The rest is estimation error passed through the thinning formula p = Λ̂/(μ̂ + Λ̂):
- **Sensitivity.** Its sensitivity to error in Λ̂ is −μ/(μ + λ). The same over-discount removes more charge from a non-returner (ρ = 0) than from a reciprocator. Any upward bias, from the UCB or from truncating at 0, depresses the ρ = 0 arm more, and that shows as a lever. CAC2 called this "asymmetric depression"; this is its cause.
- **Jensen.** μ/(μ + Λ̂) is convex, so a noisy but unbiased Λ̂ under-discounts the reciprocator on average.
- **Signed estimates.** These remove the truncation but make the loop unstable: +75 ± 35 %, because a negative estimate charges returns more than once and her giving runs away.

So z (UCB) cannot be tuned away: z = 2 with the ramp gives +3.3 % at blindness 0.44. The ramp works because it scales down the loop gain exactly while the error is large.

### A.5 CAC1 AC3-2: early gratitude is muted, the wrong time to be cautious
**Repaired for what she feels.** The felt event reads the **point estimate** (z = 0), which is safe because no giving path reads it:
- felt blindness 0.24 in year 1 and 0.12 in months 7–12 [ad4, z = 0 row];
- the UCB blindness (0.32 / 0.19) applies to Q only.

Early in a relationship she shows full gratitude more often than she gives back. That matches Algoe's find-and-bind: gratitude is expressed, and reciprocal giving grows as the relationship does (Clark–Mills). The felt event could start from a population prior, since it does not feed back. It is not run here.

### A.6 CAC1 AC3-3, CAC2 AC3-3: a late gift is a different gift
**Accepted.**
- The deferral coin is drawn only at moments whose form is **routine or spontaneous**, classed by the form's own learned rhythm ĝ_f and by whether her gift model predicts it from his state.
- **Responsive gifts** (forms her model predicts from his recent strain) and **dated gifts** (forms whose timing her model predicts from the calendar) are never deferred.
- The estimate then rests on routine gifts. That is also where the lever lives, because responsive gifts are triggered by him, not by Q.
- The switch text says plainly that one routine gift in four is delayed by H.

Cost: fewer deferred moments, so a slower ramp. With a third of her moments responsive or dated, n_t grows about a third more slowly; not rerun.

### A.7 CAC1 AC3-4: his reciprocity may not make her more generous
**Named.** The bar decides it. It goes on the operator list beside `repay.binds`, with three poles:
- the control: +131 %;
- AC3's coin: +5 %;
- AD4's learned ramp: +1.3 % in year 1, +2.2 % by year 3.

It is not a new switch.

### A.8 CAC1 AC3-5, CAC2 §0.1: one latch-clearing rule, one constant set
- **AC3's own latch rules are dropped.** AD4 uses AC1's component in form:
  - D scored by S1′, as CAC2 §0.1 recommends;
  - D clears by the restarted, α-spent e-process (CAC2 AC1-1), not by a reflected CUSUM;
  - C and S^b read answer onsets only (CAC1 AC1-1).
- AC1's constants are used as written (§F): α = 10⁻⁴, 30 scored bids/h, the 250-h release clock, E_max = 150 contact-h.
- There is no escrow decay of AD4's own.
- The 5-s probe mask after need-added acts is kept as a stated, one-signed need→gate path (CAC2 AC3-5): need can only slow acquaintance.

### A.9 CAC2 AC3-4: gate rows were for a different component
Withdrawn. AD4 adds nothing to the gate, so its feed times are AC1's (§C.4).

### A.10 CAC1 §0.3: nobody new in her bad stretch
Kept as stated, with CAC1's record repair:
- gifts he gives during her high-ρ̂ wait enter the table, which is written regardless of g (AB4 §B.1), and held charge, never live Q;
- at the first opening, the felt release event is sized by the share of her worst stretch he gave in, not by contact-hours.

Whether that record may form before trust is CAC1's operator question.

### A.11 CAC2 §0.4: e carries Ω's margin
Inherited from AC1 unchanged. AD4's G0 runs CAC2's calibration bar.

### A.12 Brief: the twin protocol (a control that reaches the gate, a continuous measure, a confidence lower bound)
- **Lever twins** [ad4]. The control (no discount) reaches the giving loop. On the continuous measure (gift rate), its lower 95 % bound is **129 %**. The arm's upper bound is **2.02 %**. The ratio's lower bound is therefore **≥ 64×**.
- **State twins:** AC3 §C.2 stands (6 seeds × 4,000 pairs; ln A 35–37×, Q 158–196×). Its CI lower bound was not computed; T-twin′ requires it (§E).

### A.13 Brief: unprompted care counted; answering partners not shut out; gratitude dulling and renewing
- **Unprompted care:**
  - urge blindness 0.32 in year 1 and **0.19 in months 7–12**, meeting AC3's ≤ 0.2 bar only just;
  - felt blindness 0.24 / 0.12.
- **Answering partners:**
  - S1′ (AC3 §A.3) never latches partners who answer ≥ 30 % with turn-aways ≤ 25 %;
  - answers-only liveness closes the depressed answerer 0 % over 400 h, while a partner who has stopped closes in 45–46 h (CAC1 AC1-1, [cac1]).
- **Dulling and renewal:** unchanged (AB4 C.1). One interaction: a reciprocator's returns now enter the table at thinned weight, so his routine dulls on the kindness share only. Not rerun.

---

## B. The core, changed

### B.1 What she learns about his returns (replaces AC3 B.1(b))
Over completed coin moments (routine forms only), she keeps:
- m̂ = mean(his gifts in [t, t + H) | delivered) − mean(same | deferred), with its standard error se;
- μ̂ = (his total gift count − m̂ · her delivered gifts) / elapsed time, his base rate net of returns.

Thinning for Q uses m̂_Q = max(0, m̂ + z·se), with z = 1 (§F). The felt event uses m̂_F = max(0, m̂). The box kernel over [0, H) is kept, and its cost of about 1 point is stated (A.4).

### B.2 Felt gratitude, graded
  felt_k = (1 − p̂_F,k)·Δq_k,  p̂_F,k = Λ̂_F/(μ̂ + Λ̂_F),  Λ̂_F = m̂_F · Σ_{her gifts in (t−H, t]} 1/H.

felt_k enters the expression and recall heads only.

### B.3 The urge to give back, ramped by what she has learned
  hazard_t = h₀ + k_t·Q_t,  k_t = k · n_t/(n_t + n_½),  n_t = (1/n_del + 1/n_def)⁻¹.

- n_t is the effective sample size of the coin contrast. It depends only on counts of her own moments, not on his behaviour, so the ramp is the same for every partner at the same history.
- An earlier version used se in place of n_t. Because se grows with ρ, that gave a −5.6 % lever. Counts avoid this.
- Q is written by coin-thinned whole gifts (AC3 §B.1(c)).
- n_½ is a hand-set debt (§F). It could be learned as the population ratio σ²_count/s²_m, the noise of one moment's contrast against the spread of m across dyads, from G0 logs.

### B.4 Table at thinned weight (A.2)
A return marked by the thinning coin is counted in the table as "not his initiative".

### B.5 Deferral only on routine forms (A.6)
The coin's eligibility is read from her own learned predictions (ĝ_f and the responsiveness of her gift model), before the coin, and never from g, Q or the coins.

---

## C. Re-checks [ad4]

### C.1 Lever, year 1 (H 96 h; returns after Exp(24 h); paired seeds; 480 seeds unless stated)

| What she learns | ρ 0 → 0.8 (gifts/day) | Lever, 95 % CI | Blind (yr / m 7–12) |
|---|---|---|---|
| control, no discount (96) | 0.67 → 1.54 | **+131 % (129–133)** | 0 / 0 |
| oracle thinning | 0.665 → 0.663 | −0.3 % (−0.8 to 0.1) | 0 / 0 |
| true m and μ, box kernel | 0.665 → 0.672 | +1.1 % (0.6–1.5) | 0 / 0 |
| AC3 as coded (true μ, z 1) | 0.54 → 0.57 | +5.0 % (4.0–6.0) | 0.34 / 0.21 |
| AC3 with μ̂ learned (48) | 0.53 → 0.58 | +8.1 % (3.1–13.2) | 0.37 / 0.25 |
| + population prior (0.4, 0.4) (48) | 0.58 → 0.66 | +14.3 % (9.1–19.6) | 0.25 / 0.12 |
| signed estimate, z 0 (48) | 0.69 → 1.20 | +75 % (6–145), unstable | — |
| closed-loop calibration on the charged contrast | 0.57 → 0.59 | +3.3 % (1.1–5.6) | 0.25 / 0.22 |
| ramp n_½ 20, z 0 | 0.48 → 0.52 | +7.9 % (6.4–9.4) | 0.24 / 0.12 |
| ramp n_½ 20, z 1 | 0.45 → 0.47 | +3.4 % (2.3–4.6) | 0.34 / 0.22 |
| ramp n_½ 20, z 2 | 0.43 → 0.45 | +3.3 % (2.4–4.2) | 0.44 / 0.32 |
| ramp n_½ 20, z 1, π ½ | 0.48 → 0.50 | +4.1 % (3.0–5.2) | 0.30 / 0.20 |
| ramp n_½ 60, z 1 | 0.39 → 0.40 | +2.4 % (1.6–3.2) | 0.33 / 0.20 |
| **ramp n_½ 120, z 1 (AD4)** | **0.357 → 0.362** | **+1.30 % (0.58–2.02); one-sided upper 1.91 %** | **0.32 / 0.19** |

### C.2 Beyond year 1, and slower returns

| Setting | Lever, 95 % CI | Blind |
|---|---|---|
| AD4, 3 years (160) | +2.2 % (1.2–3.3) | 0.20 / 0.14 |
| ramp n_½ 60, 3 years (160) | +3.3 % (2.1–4.5) | 0.21 / 0.15 |
| oracle, 3 years (160) | +0.3 % (−0.2 to 0.7) | 0 |
| ramp n_½ 60, H 168 h, returns Exp(72 h) | +4.7 % (3.6–5.8) | 0.38 / 0.26 |

### C.3 What these tables say
- **The year-1 bar is met with a confidence bound**, and only by the ramp: the urge to give back grows as slowly as her evidence. Without it, no estimator I tried got below +3 %.
- **The ramp has a lived cost.** Her year-1 giving is about half the oracle's. A new partner receives her spontaneous warmth, h₀, more than her giving back. Gratitude is still felt and shown (A.5).
- **The residue does not vanish with time** (+2.2 % at 3 years), while AC3 hoped it would. Its sources, from A.4:
  - the box kernel, about 1 point;
  - the convexity and truncation of plug-in thinning.

  What she should learn next: his lag kernel, pooled across partners (CAC2 (c)), and a thinning probability that is unbiased in the charged intensity rather than in Λ. Neither is done here.
- **Slower returns** (H 168 h, a 72-h mean) leak more: +4.7 %. The horizon stays the operator's switch.

### C.4 The shared component in series (AC1's constants; not rerun here)
AD4 adds no test to the gate, so a partner's feed time is the component's:
- median (q90) for a neutral partner at 1/2-s probes and 30 bids/h: **22.0 (33.6), 20.5 (33.1), 20.5 (33.1) contact-h at r = 0.03, 0.05, 0.10** (CAC2 §0.2), in line with AC1's 19–21 h;
- at 15 bids/h, 41 h at every r;
- at 1/20-s probes, r decides everything: 146 / 53 / 22 h.

Harmful kinds stay at 0 of 600 (AC1) and 0 of 6,000 (AC3), since g ≤ Ω. Gifts follow AB4 §B.1:
- before g opens, his gifts go to the table and to held charge;
- live Q is written only while g > 0;
- held charge is released under AC1's escrow contract, with E_h under the 250-h clock.

The gift line's own figures (C.1–C.2) are for an open gate.

---

## D. The ten items (changes only)

1. **State.** Per partner, AC3's about 300 floats, plus:
   - n_del, n_def;
   - μ̂;
   - the felt-estimate m̂_F;
   - the form-eligibility flags (one per form).

   The gate state is AC1's (about 70 floats).
2. **Regions.** Gratitude now has degrees on a single act: "touched, and it was also his answer". Graded felt_k is one coordinate of the gratitude region. A new region appears early in a relationship: felt gratitude high, urge to give back low. It is the communal ramp seen from inside.
3. **Reading him.**
   - Turn-aways enter only D (S1′); liveness and C read his answer onsets only.
   - His gifts are read by her own body as in AB4; returns are told apart only statistically, never by a classifier.
4. **Needs.**
   - Q is the bond need's gift arm; it satiates exactly as in Z1/AB4.
   - The ramp k_t only lowers the arm, so Principle 6 holds whatever Q holds.
   - Release stays capped by D^bond (AC1).
5. **Learning by living.**
   - m̂, se, μ̂ and n_t update daily from her own coin log.
   - Nightly: the table horizon, the probation clocks and the loss trace (AC3).
   - G0 fits n_½, the lag kernel and the form-eligibility predictors.
6. **Outputs.**
   - Felt gratitude (graded) drives face, prosody and snippet salience.
   - Deferred routine gifts are delivered late with no change at the decision.
   - The coupling to Claude carries no numbers or words about the state (unchanged).
7. **Training.** Nothing new is trained beyond AC3; about $80–135 per run. G0 adds the lag-kernel pool and the σ²_count/s²_m fit, both under $1.
8. **M1 Pro.** A daily update over about 200 log entries. Negligible.
9. **Evaluation.** As AC3, with:
   - **T-return′:** year-1 lever one-sided 95 % upper bound ≤ 2 % over ≥ 480 paired seeds; the control's lower bound / the arm's upper bound ≥ 10×; urge blindness ≤ 0.2 in months 7–12; felt blindness reported; the felt event and the table live in the sweep (A.2); 3-year residue reported.
   - **T-ramp:** her year-1 giving against the oracle, reported as a size.
   - **T-twin′:** AC3 §C.2 with per-seed ratios and a lower confidence bound.
   - **T-defer:** no responsive or dated form deferred.
   - AC1's series rows at r = 0.03, 0.05, 0.10.
10. **What it cannot express, and what is open.**
    - Reciprocity making her more generous is forbidden by construction (A.7).
    - Her giving back to a new partner is slow for about a year. Her warmth is shown, but less is returned in gifts.
    - A 3-year residue of about +2 % (1.2–3.3 %); the fix is learned, not done (C.3).
    - Weekly or slower returns leak (+4.7 %).
    - The felt/urge split is safe only while no learned giving head reads expression; it needs T-return′ once heads are trained.
    - Carried: nobody new in her bad stretch (record only); reciprocal friendships write little urge; harsh but contingent attachment; her harm to him.

## E. Switches (no defaults)
- Carried from AC3:
  - `gift.returns_charge` ∈ {window, coin discount, on};
  - `gift.return_horizon` H ∈ {96 h, 7 d, 14 d};
  - `gift.forfeit_to`;
  - every AB4/AC1 switch.
- `gift.reading` (CAC1) is no longer needed: felt is graded and Q is whole, by contract.

## F. Hand-set (debts, not settings)

| Hand-set | Value | Could it be learned? How |
|---|---|---|
| Γ, Ω opening level α | 10⁻⁴ | No: it is a stated error budget. It could be derived from one budget for all tests (CAC2 §5) |
| Ω closure α_c | 1/(3·10⁴) | As α: part of the same budget |
| Ω mean margin δ, tail c, q₀, q_c | 0.15, 2, 0.065, 0.045 | q₀ is strictness (`notharm.tail`, operator). δ could be fitted at G0 to her relief noise. The bets should be set so their zero-drift rates equal q_c and ζ (CAC2 §0.3) |
| Scored bids per contact-h | 30 | Yes: measured at G0 per contact kind (CAC1 AC1-2) |
| Slow release clock | 250 contact-h | Partly: q90 cycle length of harm on data, if it exists |
| E_max | 150 contact-h | Partly: CAC1's compression at the cap instead of a hard cap |
| Release rate ρ; closure clip | 1; [1, 2] | Release rate from her absence-period need dynamics; the clip from her own variance history |
| D threshold, ζ_b, ℓ | ln 10³, 0.1, ½ | ζ_b from a population of turn-away/answer contrasts at G0; the threshold is a budget |
| Latch clearing level | α_j, α-spent | Budget |
| Liveness thresholds | ln 100, ln 10³ | Budget; the reference from his own answer norm (already learned) |
| Probe mask | 5 s | Yes: his answer-latency distribution at G0 (AC3) |
| Deferral share π | ¼ | Partly: as information gain against the cost of a late routine gift; needs a cost the operator states |
| Horizon H | switch | Operator |
| UCB z (urge only) | 1 | Partly: from the measured loop asymmetry (A.4), as the quantile that equalises over- and under-discount in effect on her rate |
| Ramp half-count n_½ | 120 coin moments | Yes: σ²_count/s²_m on G0 dyads |
| Box kernel over [0, H) | 1 bin | Yes, and this is the next repair: a lag kernel pooled across partners |
| Table prior n₀, horizon | 6, 90 opportunities | n₀ innate (boxed); the horizon could be fitted to dulling curves if data exist |
| Q absorption, discharge, h₀, k | 72 h, 1, toy | Fitted to her own giving rhythm at G0; k's ramp is now learned (B.3) |
| Eligibility of forms for the coin | responsive/dated excluded | Learned from her own gift model's predictions (B.5); the exclusion itself is the rule |
