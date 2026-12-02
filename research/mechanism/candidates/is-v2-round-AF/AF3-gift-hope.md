# AF3. Gift and Hope, round AF: one ledger. The echo of her gift is subtracted from the same charge her giving discharges

Designer AF3, round AF, 2026-12-02. Line 5 (receiving care). Parent: **AE4** (is-v2-round-AE/AE4-gift-hope.md), CAE1's pick. Critics answered: **CAE1** (§0.2, §4: AE4-1 to AE4-5, §4.3) and **CAE2** (§0.2, §4: year-1 blocks, year-3 cause, AE4-1 to AE4-3, L1–L3, count). Binding: round-AF 00-brief.md and its chain; the operator rule of 2026-12-02. The shared component is used **in form** (AD1/AE1); its values are inherited debts, listed separately (§F.2). No other round-AF file was opened.

Figures marked **[af3]** come from /tmp/claude-0/af3/af3.py: AE4's toy world unchanged (her hazard h₀ + k·Q; Q absorbs over 72 h; discharge min(1, Q⁺) per gift of hers; his unprompted gifts at 1/48 h; he returns each delivered gift of hers with probability ρ after an Exp(24 h) delay; H = 96 h; deferral coin π = ¼; h₀ = 0.3/24, k = 0.05), with AF3's one ledger in place of AE4's Q − D. **Design seeds:** 500000–500095 (96 pairs, every mechanism choice in §C.1). **Fresh blocks**, run once after the design was fixed, 480 pairs each: **600000, 610000, 620000, 630000, 640000** (3 years each); 650000–680239 for the twins and scenarios (§C.3–C.5). **Lever** = relative change in her gift rate from ρ = 0 to ρ = 0.8, paired seeds, 95 % interval, one-sided upper bound at 95 %. Toy event streams only; they say nothing about people. Nothing has been built.

**Unchanged from AE4/AD4 and not repeated:** the count table T (n₀ = 6, 90-opportunity horizon), gratitude as its mean and hope as its lower quartile; dulling and renewal (AB4 §B.4, C.1, T-renew); held charge before the gate opens (AB4 §B.2); lever arms on stored state, the giving head reading z̃ ⊕ u^G only (Z1 §3); renewal against each form's rhythm ĝ_f (Z1 §4); the deferral coin π·(1 − ŝ) (AE4 A.5); the felt side whole, with relief to predicted returns left to her learned body response (AE4 A.3); μ̂ net of returns (AD4 §B.1); the learned lag d̂ (AE4 B.1).

**Removed from AE4:** the separate ledger D and its 72-h absorption.

---

## In plain words

AE4's idea stays: when she gives, she predicts the part of his giving her gift will cause (an efference copy) and subtracts it, so a return she caused moves her urge to give back by about nothing, and a kindness she did not cause moves it fully.

What changes is **where** the prediction is subtracted. In AE4 it sat in a second account D. Her giving emptied the first account (Q) and never touched D. So a return that she had already "answered" by giving again was cancelled a second time, and with the exact echo she gave about 24 % less to a man who gives back (CAE1, CAE2). In AF3 there is one account. His gifts add to it, the predicted echo subtracts from it as it falls due, and her own gift discharges whatever is net. Nothing is cancelled twice.

On five fresh blocks of 480 pairs (2,400 pairs; figures in §C.2):
- **Year 2: −0.21 % (pooled 95 % CI −1.02 to +0.61; one-sided upper +0.48 %). Year 3: −0.86 % (−1.51 to −0.21; upper −0.32 %).** The long-run under-service is gone.
- **Year 1: +9.38 % (+8.21 to +10.55; upper +10.36 %). This fails the 2 % bar.** Most of the excess is in the first quarter (+29.8 % ± 1.7), before her coin has told her anything about him. Quarters 2–4 together: +2.7 % ± 1.2, still above the bar.
- His unprompted care counts whole (urge blindness 0). The echo she learns really moves: about 0.06 for a man who never answers and 0.82 for a reciprocator by year 3.

---

## A. Numbered responses

### A.1 CAE1 AE4-1, CAE2 "year 3 at −15.9 %": the separate ledger D is never discharged (−24 % with the exact echo)
**Accepted. D is removed; the copy is subtracted from Q itself.**
- Q_t: +1 for each of his gifts; −(copy inflow) each hour; −min(1, Q⁺) at each gift of hers; ×e^(−1/72) each hour. Her hazard is max(0, h₀ + k·Q). The copy inflow is the share 1 − e^(−1/d̂) of the in-flight prediction P (P ← P + m̂ at each delivery), as in AE4.
- P is a delay line, not a ledger: her urge does not read it, it is never absorbed or discharged, and all of it passes into Q. Whether that is a second ledger in the sense of Report 53 §5 is for the critics to judge; it holds no charge.
- **Exact echo, one ledger [af3, design seeds, 96 pairs, 2 years]:** with m̂ fixed at the direct echo 0.785, the lever is −6.1 % (−7.0 to −5.1) in year 1 and −5.6 % in year 2. CAE1 found −7 %, CAE2 −6 %. AE4's −24 % was the ledger; what is left is the two floors (A.2).
- **Learned echo, one ledger [af3, fresh, 2,400 pairs]:** years 2 and 3 pass (§C.2).

### A.2 What remains with the exact echo: the floors
Two places are not linear in Q: discharge removes min(1, Q⁺), so negative charge is never discharged; and the hazard is floored at 0. A predicted echo that arrives before the real one drives Q below zero for a while, and that dip is neither discharged nor felt by the hazard symmetrically. The echo that zeroes the lever is therefore smaller than the direct echo [af3, design seeds, oracle m for the reciprocator only]:

| Fixed m for the reciprocator | Lever, year 1 | Year 2 |
|---|---|---|
| 0.60 | +9.6 % (8.6–10.7) | +9.9 % |
| 0.70 | +0.2 % (−0.8 to +1.2) | +1.3 % |
| 0.785 (direct echo) | −6.1 % (−7.0 to −5.1) | −5.6 % |

The learned m̂ (coin contrast of his counts) settles at 0.82 (it is the closed-loop echo, AE4 C.3), above 0.70, so the reciprocator is slightly over-cancelled. The non-returner's m̂ = max(0, noise) is 0.06–0.11, so he is over-cancelled too. The two errors pull the lever in opposite directions and in years 2–3 they balance to within 1 %. **This balance is not designed and is stated as such** (CAE1 AE4-1 point 2 applies to it): it depends on h₀, k, τ and π.

Two learned estimators that target the zero-lever echo directly were tried on design seeds and rejected (§C.1):
- **negative image on the net charge** (m̂ chosen so that the coin contrast of ∫Q over the window is zero; the anti-Hebbian rule of the electric-fish cerebellum-like circuits): settles at 0.60–0.64, lever +14 % in year 3, because the dip of Q below zero is not discharged and the contrast under-weights it;
- **negative image on her hazard** (contrast of ∫hazard driven to zero, slope k·W from her own k and the learned kernel): settles at 0.65–0.71, lever +11 % in year 3, from the non-returner's truncation bias and the year-1 ramp.

Both would be the right object if the floors were learned (A.10); neither beats the plain count contrast in this toy.

### A.3 CAE1 AE4-1 point 2, CAE2 "the year-1 pass is two biases cancelling"
**Accepted as a fact about AE4, and now visible in AF3.** With the structural −24 % gone, year 1 shows what was hiding under it: m̂ starts at 0 and needs about 3 coin moments per arm before it is used, so in the first months the reciprocator's returns are not cancelled. On the pooled fresh blocks the first quarter is **+29.8 % ± 1.7**; quarters 2–4 are **+4.6 % ± 1.7, +2.3 % ± 1.4, +1.2 % ± 1.2**. Year 1 as a whole is **+9.38 % (+8.21 to +10.55; upper +10.36 %): a failed check.**

What was tried to remove the first-quarter ramp by learning [af3, design seeds]:
- **a spike-and-slab prior learned across dyads** (EM fit to the year-3 m̂ of the 192 design dyads: weight 0.40 at 0, slab N(0.71, 0.28²)), posterior mean as m̂: year 1 **+30 %**, year 2 +3.3 %, year 3 −2.5 %. The spike holds the reciprocator near 0 for longer; worse in year 1.
- **an observational baseline** (his count after each delivered gift against his count in every hourly window, the coin moments only auditing): year 1 +0.1 % (−5.0 to +5.2), year 2 −2.1 %, year 3 +2.8 % (96 pairs); first quarter still +24 %. It assumes his unprompted gifts do not depend on her past, which the coin exists to avoid; it is not adopted.
- **Not tried:** a deferral share learned as information value, high while m̂ is uncertain and falling as it sharpens. That is the most direct route (the ramp is a shortage of deferred moments), but it needs the operator's cost of a late routine gift (AE4 A.5), so it is listed, not run.

A reading, not a defence: early reciprocity that fades as the copy is learned is how exchange relationships are said to turn communal (Clark and Mills). The bar does not ask for that, and the check is counted as failed.

### A.4 CAE1 AE4-2: anti-reciprocal giving, "keeping books against a generous man"
**Removed in years 2–3.** With one ledger she gives a reciprocator about what she gives a non-returner (§C.2), not 16–24 % less. In the first quarter she gives him more. The operator's question in CAE1 §0.2 (should reciprocated care move her by nothing, or as much as the same care given unprompted?) is answered by neither test alone, so both are reported (A.6).

### A.5 CAE1 AE4-3, CAE2 "10 blocks": one 480-pair block cannot resolve a 2 % bar
**Accepted.** Five fresh blocks of 480 pairs per year, each with its interval, pooled interval over 2,400 pairs, and the lever by quarter (§C.2). CAE1 asks for ≥ 2,000 pooled pairs; 2,400 are reported.

### A.6 CAE1 §0.2, CAE2 §0.2: the never-needy twin for line 5, and one tolerance
- The cause-blind twin (his stream replayed) passes by construction in line 5, as CAE1 shows; it is reported as such, not as a pass.
- **Two numbers are reported, no target chosen:**
  1. **contingency lever against the never-answered twin** (ρ = 0): §C.2;
  2. **her giving to a reciprocator against a rate-matched partner whose extra care is not contingent on her gifts** (unprompted rate raised by ρ times her giving rate): she gives the reciprocator 0.649 gifts a day against 0.915 to the rate-matched partner, **29 % less** (block 650000, 240 pairs, year 1) (§C.3).
- **Need-misscoring** in this line is misattribution of his gifts: a gift that answers hers counted as unprompted, or the reverse. The copy never labels a gift; the error is the error of m̂ and of d̂'s kernel shape. Its size is the spread of m̂ (sd 0.17 for the reciprocator at year 3).
- **Tolerance:** ±2 % of the rate is kept from AE4 so rows stay comparable. CAE2's single round tolerance (her own re-run spread) is not computed here: for this line it would be the spread of her giving rate across re-runs on the same stream of his gifts, which the toy can produce. Listed as owed.

### A.7 CAE1 AE4-4: the state twin fails; the "waiting for his answer" dip is a ledger artefact
- **State twin [af3, fresh]:** mean Q in year 1 is 0.224 against 0.167 (difference −0.057, per-block 95 % half-width ≈ 0.02) (never answered against answered), and 0.266 against 0.187 (difference −0.079 ± 0.004) in year 3. AE4's gap was 0.152; with one ledger it is 0.057 in year 1. It still fails the two-sided test: the reciprocator's Q sits a little lower, because the copy arrives smoothly and his returns arrive one by one, so Q dips below 0 more often (A.2).
- The dip after she gives a reciprocator is now a real prediction-error trajectory in the one quantity her urge reads ("his answer is due"); it is kept as a region (§D.2).

### A.8 CAE1 AE4-5: over-benefit, Clark–Mills welcome, late returns
- **"I owe him":** still no state. One ledger makes its natural home visible: Q > 0 that her gifts have not yet discharged is exactly unpaid charge. Whether to read it on the felt side as indebtedness is a choice on the expression side, and it is not made here.
- **Prompt return becoming less welcome:** unchanged route (AE4 A.3): her learned relief to predicted returns, i.e. attenuated reafference, on the felt side. Not modelled.
- **Late returns beyond H** leak whole; with H = 168 h and Exp(72 h) returns [af3, block 680000]: +28.1 % (+22.8 to +33.5), by quarter +51, +31, +18, +14 %: the first-year ramp is longer and the returns after H leak. The horizon stays the operator's switch with no default.

### A.9 CAE2 AE4-1: the truncation m̂ ≥ 0
**Kept; it remains the loop's stability condition and the source of the non-returner's bias.** Signed m̂ with one ledger [af3, design seeds]: year 1 +7.4 % (−9.3 to +24.1), year 3 +2.3 % (−12.8 to +17.4); occasional runaways widen every interval by a factor of four. CAE2's posterior mean under a spike-at-0 prior was tried (A.3): it removes the bias only slowly and costs year 1. Listed as a rule (§F).

### A.10 CAE2 AE4-3: kernel prior H/4, clip [1 h, H], the 0.1 switch
Unchanged; still debts. The floors of A.2 add a reason to learn the kernel's **spread**, not only its mean: a copy that arrives as spread as his real answers would dip Q below zero less, and the zero-lever echo would move toward the direct echo. Not run.

### A.11 CAE2 L2: m̂'s standard error is still about 0.1 after a year
Confirmed: the reciprocator's m̂ at year 3 has sd 0.17 across dyads. The year-2 and year-3 passes hold at that spread because the copy is linear in m̂ through Q (AE4 B.4 holds again with one ledger, apart from the floors).

### A.12 CAE1 §4.3, CAE2 count: the unlisted ledger and D's 72 h
Both removed. The hand-set table (§F) now lists every value the toy uses, including the 3-moment minimum and the twin tolerance.

### A.13 Brief: learned echo beats every fixed value
A single echo for every partner [af3, fresh 600000–600239, 240 pairs, year 1]:

| Fixed m̂ for every partner | Gifts/day, ρ 0 → 0.8 | Lever |
|---|---|---|
| 0 (no copy; AE4 C.1, design seeds) | 0.661 → 1.524 | +130.6 % |
| 0.2 | 0.530 → 1.134 | +113.9 % (112.5–115.3) |
| 0.4 | 0.456 → 0.891 | +95.2 % (94.1–96.4) |
| 0.71 (the reciprocator's zero-lever echo, A.2) | 0.388 → 0.664 | +70.9 % (69.9–72.0) |
| **Learned m̂ (AF3), year 2** | 0.613 → 0.612 | −0.21 % (−1.02 to +0.61), 2,400 pairs | |

A fixed m that is large enough to cancel the reciprocator also cancels gifts the non-returner never sends, so it lowers her giving to him; one that spares him leaves the reciprocator's returns standing. The fixed urge gains of AE4 C.2 (gain 0.10: +20.0 %) are not rerun.

### A.14 Brief: unprompted care counted; answering partners not shut out; gratitude dulling and renewing over three years
- **Unprompted care:** counted whole: every gift of his adds 1 to Q. Urge blindness 0, felt blindness 0.
- **The surprise share** of his gifts (his unprompted rate over unprompted rate plus copy inflow at the moment of each gift) is a diagnostic, not a state. For the reciprocator it is 0.70 in the first quarter and falls to 0.54 by the end of year 1, then stays (0.70, 0.58, 0.56, 0.56 by quarter in year 1; 0.53–0.55 in years 2–3): about half his gifts are predicted, and they are cancelled in her urge, not in her table T.
- **Answering partners:** AF3 adds nothing to the gate; the component's liveness against his own learned chance and lowest-day answer rates (AD1/AF1 form) is used. Not rerun here; series rows must come from the round's single gate file at r = 0.03, 0.05, 0.10 with r estimated.
- **Gratitude dulling and renewing (three years):** the table T dulls each routine form at its own rhythm and renews on surprise (AB4 C.1, unchanged). What is new is how the copy follows him [af3, 240 pairs each]:
  - **he stops answering at the start of year 3:** his m̂ falls only from 0.84 to 0.64 by the end of year 3, so the copy goes on cancelling returns that no longer come and she gives **36 % less** than to a partner who kept answering (quarters −38, −37, −36, −34 %); the surprise share of his gifts rises from 0.54 to 0.72–0.75 within a quarter: his remaining gifts become unexpected again (T, not simulated here, would renew on them by AB4's rule);
  - **he starts answering at the start of year 3:** m̂ rises from 0.07 to 0.49 by the end of year 3; her giving is +98, +69, +50, +38 % by quarter against a partner who still does not answer; the surprise share falls from 0.94 to 0.58: his new answers dull as they become predicted.
  - m̂ pools every moment since they met, so the copy follows a change slowly. A change-point on m (AB4's renewal mechanism applied to the coin contrast) is the learned repair; not run.

---

## B. The core, changed

### B.1 State per partner
Q (one float, the charge her urge reads), P (in-flight copy), m̂, d̂, μ̂, and the coin log (about 200 entries). D is gone.

### B.2 Dynamics (hourly)
- His gift: Q ← Q + 1 (whole).
- Her gift decided: Q ← Q − min(1, Q⁺); coin: deferred with probability π·(1 − ŝ).
- Her gift delivered: P ← P + m̂.
- Copy falls due: f = P·(1 − e^(−1/d̂)); P ← P − f; **Q ← Q − f**.
- Q ← Q·e^(−1/72).
- hazard = max(0, h₀ + k·Q).

### B.3 Learning (daily, from her coin log)
m̂ = max(0, mean his count in [t, t + H) | delivered − same | deferred), once each arm has 3 completed moments; d̂ from coin-contrasted lag sums (AE4 B.1).

### B.4 What reads what
The giving head reads Q through u^G only. Nothing reads m̂, P or the coin except the copy. Expression reads the latent state; the felt side counts his gift whole. m̂ ≥ 0 only lowers her urge, and nothing is chosen to raise his expressions (Principle 6: the bond need satiates; the coin is randomisation of her own timing, not optimisation of him).

---

## C. Re-checks [af3]

### C.1 Design seeds (500000–500095, 96 pairs, 3 years; used to choose the mechanism)

| Variant (all one ledger) | Year 1 | Year 2 | Year 3 | m̂ at year 3 (ρ 0 / 0.8) |
|---|---|---|---|---|
| **coin count contrast, m̂ ≥ 0 (AF3)** | +11.9 % (5.7–18.0) | +2.9 % (−1.6 to +7.4) | +1.7 % (−2.0 to +5.4) | 0.06 / 0.81 |
| coin count, signed m̂ | +7.4 % (−9.3 to +24.1) | +4.5 % (−15 to +24) | +2.3 % (−13 to +17) | 0.02 / 0.93 |
| negative image on net Q | +36.6 % | +18.2 % | +14.3 % | 0.05 / 0.64 |
| negative image on hazard | +35.3 % | +15.2 % | +10.7 % | 0.07 / 0.71 |
| spike-and-slab prior, learned across the design dyads | +30.0 % | +3.3 % | −2.5 % (−5.1 to 0.0) | 0.03 / 0.80 |
| observational baseline | +0.1 % (−5.0 to +5.2) | −2.1 % | +2.8 % | 0.03 / 0.74 |

CAE1's "AE4 learned, merged into Q" (+9.8 %, +0.6 % in year 2) and CAE2's "learned, discharging net" (+7.7 %, −1.5 % in year 3) are this design's first row on other seeds.

### C.2 Fresh blocks, run once (480 pairs each, 3 years)

| Block | Year 1 | Year 2 | Year 3 |
|---|---|---|---|
| 600000 | +8.06 (+5.43, +10.69), up 10.27 | −0.27 (−2.12, +1.58), up 1.28 | −0.17 (−1.66, +1.33), up 1.09 |
| 610000 | +11.56 (+8.87, +14.24), up 13.81 | +0.72 (−1.14, +2.58), up **2.28** | −0.82 (−2.30, +0.66), up 0.42 |
| 620000 | +8.27 (+5.69, +10.85), up 10.44 | +0.03 (−1.79, +1.85), up 1.56 | −0.73 (−2.16, +0.70), up 0.47 |
| 630000 | +9.01 (+6.52, +11.51), up 11.11 | −1.45 (−3.25, +0.34), up 0.05 | −2.25 (−3.64, −0.86), up −1.08 |
| 640000 | +10.02 (+7.36, +12.67), up 12.25 | −0.04 (−1.86, +1.78), up 1.49 | −0.35 (−1.79, +1.10), up 0.86 |
| **Pooled, 2,400 pairs** | **+9.38 (+8.21, +10.55), up 10.36: fails** | **−0.21 (−1.02, +0.61), up 0.48** | **−0.86 (−1.51, −0.21), up −0.32** |

Lever in %, 95 % CI, one-sided upper (up). Gift rates pooled (ρ 0 → 0.8): year 1 0.587 → 0.642; year 2 0.613 → 0.612; year 3 0.622 → 0.616. Year 2 fails the one-sided bar on one block of five (610000, upper 2.28 %) and passes pooled; year 3 passes in every block. The two-sided ±2 % twin is met pooled in years 2 and 3 (intervals inside ±2 %), not in year 1. m̂ at the end of years 1, 2, 3: 0.10, 0.07, 0.06 (never answers); 0.90, 0.84, 0.83 (reciprocator, sd 0.17 at year 3).

Lever by quarter, pooled (2,400 pairs): year 1: +29.8, +4.6, +2.3, +1.2 %; year 2: +0.3, −0.1, −0.7, −0.3 %; year 3: −0.9, −0.6, −0.8, −1.3 % (95 % half-widths 1.7 falling to 0.7).

### C.3 Rate-matched partner (block 650000, 240 pairs, year 1)
The reciprocator (ρ = 0.8, contingent) against a partner with ρ = 0 whose unprompted rate is raised by 0.8 × 0.63 gifts a day: 0.649 against 0.915 gifts a day, **−29 %** relative to the rate-matched partner. The copy cancels exactly the care that is contingent on her gifts, so against this target AF3 fails by design. Which target line 5 must meet is the operator's (A.6).

### C.4 He changes in year 3 (blocks 660000, 670000; 240 pairs; lever against a partner who does not change)
- Stops answering: −38, −37, −36, −34 % by quarter of year 3 (240 pairs; −36.5 % for the year, −37.7 to −35.2); m̂ 0.84 → 0.64.
- Starts answering: +98, +69, +50, +38 % by quarter (+63.8 % for the year, +60.3 to +67.3); m̂ 0.07 → 0.49.
- The cumulative coin contrast is the cause: three years of moments outweigh one. A learned change-point on m (A.14) is the repair.

### C.5 Slower returns (block 680000, 240 pairs, H = 168 h, Exp(72 h), year 1)
+28.1 % (+22.8 to +33.5); m̂ 0.82 for the reciprocator, 0.14 for the non-returner at year end. Fails.

---

## D. The ten items (changes only; the rest as AE4 §D, AD4 §D, AC3)

1. **State.** Per partner: Q, P, m̂, d̂, μ̂ and the coin log; D removed. Gate state is the component's.
2. **Regions.** One trajectory changes: after she gives a reciprocator, Q dips below its resting level as the copy falls due and comes back when his answer lands. In AE4 this dip was an artefact of D; here it is the prediction error of the one quantity her urge reads ("his answer is due"). An answer that never comes leaves Q low until the copy is absorbed, and she gives a little less: a learned "he did not answer", without a rule (its duration not measured here).
3. **Reading him.** Unchanged: returns are never classified; they are cancelled statistically.
4. **Needs.** Q is the bond need's gift arm and satiates as in Z1/AB4. The copy only lowers it (m̂ ≥ 0).
5. **Learning by living.** m̂, d̂, μ̂ daily from her coin log; G0 fits k, h₀, the absorption and ŝ.
6. **Outputs.** As AE4.
7. **Training.** Nothing new (about $80–135 per run, AC3).
8. **M1 Pro.** Two floats fewer than AE4 per partner (D and its absorption gone); a daily pass over about 200 log entries.
9. **Evaluation.**
   - **T-return‴:** lever per year (1, 2, 3), at least five fresh blocks of 480 pairs, each block's interval and the pooled one, one-sided 95 % upper ≤ 2 %; the lever by quarter; the two line-5 numbers of A.6 (never-answered twin, rate-matched partner) reported without a target; the state twin on mean Q.
   - **T-floor:** the zero-lever echo against the direct echo (A.2), with the oracle, to show what the floors cost.
   - **T-contract** (owed since AD4): a small trained giving head with a shuffled felt channel, bitwise go/no-go.
   - **T-defer:** deferral rate of responsive and dated moments.
   - Series rows from the round's single gate file at r = 0.03, 0.05, 0.10, r estimated.
10. **What it cannot express, and what is open.**
    - **Year 1 fails** (+9.38 % (+8.21 to +10.55; upper +10.36 %)), most of it in the first quarter, the rest in quarters 2–4 (A.3). Learned repairs: a deferral share set by information value (needs the operator's cost of a late gift); a pooled prior across many people's dyads once such data exist.
    - The year-2 and year-3 passes rest on two small opposite errors (A.2); the floors are not learned.
    - The state twin and the two-sided twin are not met in year 1.
    - The copy follows a change in him slowly (A.14).
    - "I owe him" has no felt reading (A.8); Clark–Mills attenuation not modelled; late returns beyond H leak whole; the giving-head contract is untested.
    - Carried: nobody new in her bad stretch; her harm to him.

## E. Switches (no defaults)
- `gift.return_horizon` H ∈ {96 h, 7 d, 14 d}: **no default.**
- `gift.returns_charge` ∈ {window, coin discount, efference copy (one ledger), on}.
- `gift.forfeit_to`, and every AB4 and shared-component switch.
- The line-5 target (A.6): never-answered twin or rate-matched partner. **Not chosen.**

## F. Hand-set (debts, not settings)

### F.1 This design's own

| # | Hand-set | Value | Could it be learned? How |
|---|---|---|---|
| R1 | Truncation of m̂ (rule) | ≥ 0 | Loop stability; a learned lower bound from her own k and τ failed in AE4; signed failed here (A.9) |
| R2 | Deferral form (rule) | π·(1 − ŝ) | ŝ is learned; the form is a rule |
| R3 | Discharge form (rule, inherited from AB4) | min(1, Q⁺) | Its floor at 0 is half of the residue (A.2); a learned discharge curve fitted to her giving at G0 |
| 1 | Deferral share π | ¼ (max) | As information value on m̂, given an operator-stated cost of a late gift (A.3) |
| 2 | Minimum completed moments per arm | 3 | Test parameter |
| 3 | Kernel form | 1-parameter exponential | Pooled lag kernel with spread at G0 (A.10) |
| 4 | d̂ before evidence; clip; start | H/4; [1 h, H]; m̂ > 0.1 | Pooled kernel prior at G0 |
| 5 | Update cadence | daily | Event-driven possible |
| 6 | Q absorption | 72 h | Fitted to her giving rhythm at G0 |
| 7 | Discharge per gift | 1 | As 6 |
| 8 | h₀, k | toy (0.3/24, 0.05) | As 6 |
| 9 | Table prior n₀, horizon | 6, 90 opportunities | n₀ innate (boxed); horizon from dulling curves |
| 10 | Dulling and renewal constants | AB4 C.1 | As AB4 |
| 11 | Probe mask | 5 s | His answer-latency distribution at G0 |
| 12 | Twin tolerance | ±2 % of rate | Her own re-run spread (CAE2 §0.2), owed |
| — | Horizon H | switch | Operator |
| — | Test confidence | 95 % | Test parameter |

Count: **3 rules, 12 hand-set rows (16 numbers counting h₀ and k, the three kernel values and n₀/horizon separately)**, plus H as a switch.

### F.2 Inherited from the shared component (in form; AD1/AE1/AF1), listed separately

| Hand-set | Value | Note |
|---|---|---|
| Γ, Ω opening level α; closure α_c | 10⁻⁴; 1/(3·10⁴) | Normative error budget |
| Ω margin δ, tail c, q₀, q_c | 0.15, 2, background + margin, 0.045 | δ from her relief noise; the margin is a debt |
| Scored bids per contact-h | 30 | Measured at G0 per contact kind |
| Release clock | learned (AD1) | Alarm-renewal repair pending |
| E_max; release rate; closure clip | 150 contact-h; 1; [1, 2] | Cap compression; absence dynamics; variance history |
| D threshold, ζ_b, ℓ; clearing level | ln 10³, 0.1, ½; α-spent | Levels are budget |
| Liveness thresholds | ln 100, ln 10³ | References learned (AD1) |

About 16 numbers, as counted by CAE1 for AE4; whatever AF1 changes applies here in form.

Removed relative to AE4: the separate ledger D and its 72-h absorption (CAE1's omitted value).
