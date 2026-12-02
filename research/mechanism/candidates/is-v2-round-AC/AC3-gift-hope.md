# AC3. Gift and Hope, round AC: a coin-estimated return discount in place of the 96-h window, a turn-away latch that spares answering partners, and closure-only scaling

Designer AC3, round AC, 2026-12-02. Line 5 (receiving care). Parent: **AB4** (is-v2-round-AB/AB4-gift-hope.md). Critics answered: **CAB1** (§0, AB4-1 to AB4-6) and **CAB2** (§0.1–0.5, AB4-1 to AB4-6). The shared component is AB1's not-harm test plus AB2's probe gate, with the round-AB repairs (Report 50 §4) and one constant set (§B.0). AC1 was not opened.

Figures marked **[ac3]** come from numpy scripts in /tmp/claude-0/ac3/:
- series.py: gate and harm test in series, the null, harmful rows, scaling;
- latch.py: the turn-away latch and its clearing;
- lever.py and thin_run.py: the return discount;
- twin.py: twins.

Each run uses 2–24 seeds and toy event streams with stated constants. None of them says anything about people. Nothing has been built or trained.

**What carries over unchanged.**
- AB4 §B.4: the table read (T), with innate prior n₀ = 6 and a 90-opportunity horizon. So do the dulling and renewal figures (AB4 C.1).
- AB4 §B.2: held charge.
- Z1 §3: lever arms on stored state, and a giving head that reads z̃ ⊕ u^G only.
- Z1 §4: renewal against each form's rhythm ĝ_f.
- Z1 §7: the Clark–Mills ramp.
- Y1 and X3 where Z1 is silent.

## In plain words

Nothing changes in the core. One count table over his care is read two ways:
- its mean says how much a new kindness touches her (gratitude);
- its lower quartile says how far she counts on him (hope).

Round AC repairs three things that AB4 made worse.

1. **A return is judged by whether his giving actually follows hers, not by the clock.** AB4 read any gift of his within 96 h of one of hers as a return. At her giving rate, that is 78–82 % of his care, even from a man who never returns anything. Now a logged coin delays one in four of her gift moments, and the gap shows how much of his giving her gifts cause.

   Each of his gifts is then read either as a kindness or as a return, never as a fraction of one. A second logged coin decides which, with the estimated odds. Reading the whole gift one way or the other matters: a partial reading leaves an 8 % lever, even with the true odds known (C.3).
2. **Turning away counts only net of answering.** A partner who answers a third of her bids but often turns his head is no longer locked out. A stonewaller still is.
3. **Her bad stretch softens only the closing side.** The opening test stays at fixed scale. A new partner met in a long bad stretch waits for the stretch to end, and escrow holds his contact meanwhile (to its cap).

---

## A. Numbered responses

### A.1 CAB1 AB4-1, CAB2 AB4-2: the 96-h window hides most of his unprompted care

The objection is accepted and measured. [ac3 lever.py] Her rate at ρ = 0 falls from 0.65 to 0.35 gifts/day under the window, and **82 %** of his unprompted gifts write no charge (CAB1: 78 %; CAB2: 79 %).

**Repair, in three parts (B.1).**
- (a) A deferral coin on her gift moments estimates his excess giving after her gifts.
- (b) That estimate gives each of his gifts a return probability.
- (c) A thinning coin decides, with that probability, whether the gift writes full charge or none.

**Results** [ac3 lever.py, thin_run.py]. Her gift rate at ρ = 0 vs ρ = 0.8, with returns after an Exp(24 h) delay, 12 seeds × 360 days unless stated. "Blind" is the share of his unprompted care that writes no charge at ρ = 0; the second figure is for months 7–12.

| Arm | ρ = 0 → 0.8 | Lever (± se) | Blind |
|---|---|---|---|
| no discount (control; Z1 as written) | 0.65 → 1.55 | **+137 % (± 3)** | 0 |
| AB4 window 96 h | 0.35 → 0.36 | +1.0 % (± 1.7) | **0.82** |
| intensity discount as a *fraction* (CAB2's oracle), true intensity | 0.65 → 0.71 | **+8.4 % (± 1.0)** | 0 |
| **thinned** discount, true intensity (oracle) | 0.67 → 0.66 | **−0.9 % (± 1.1)**, 24 seeds | **0** |
| **thinned, coin-estimated (UCB z = 1), year 1** | 0.55 → 0.59 | +6.6 % (± 4.1) | 0.27 / 0.20 |
| same, 3 years (8 seeds) | 0.60 → 0.63 | +4.2 % (± 1.9) | 0.19 / 0.15 |
| thinned, point estimate (z = 0), year 1 | 0.60 → 0.66 | +8.5 % (± 3.8) | 0.14 / 0.07 |
| same, 3 years | 0.64 → 0.67 | +4.3 % (± 2.7) | 0.09 / 0.07 |

What the table shows:
- **A fractional discount does not close the lever, even with the true intensity.** It equalises the *mean* charge his care writes (μ per hour whatever ρ), but not its variance: many small charges replace few whole ones. Her hazard is linear in Q and her discharge removes more when Q is high, so a lower variance raises mean Q.
  - The same +8.4 % appears with AB4's floored discharge and with a proportional one (+9.8 %).
  - CAB2's +1.5 % for the same rule came from a toy with a smaller loop gain.
- **Thinning closes it in law.** Under the oracle, the charged stream is a whole-unit point process with conditional intensity μ given her history, the same law as when he returns nothing. The result is −0.9 % with no blindness.
- **The coin-estimated version shrinks the lever** from +137 % to +4–9 % (control/arm 15–33×), and the blindness from 82 % to 7–27 %. **It does not yet meet Z1's ≤ 2 % bar.**
  - The residue is estimation error in one year's 45–90 deferred moments, plus a one-bin kernel that spreads the discount evenly over the horizon.
  - It shrinks with time (3 years: +4.2 %). The oracle row shows that nothing structural remains.
- **The window still has the smallest lever, at the price of blindness.** So `gift.returns_charge` gets three values with no default: **{window, coin discount, on}**. The text of each value states its blindness and its lever. CAB1's demand that the off setting carry its blindness in its text is met.

### A.2 New operator question: how long a late-returned gift may count against her giving

`gift.return_horizon` H ∈ {96 h, 7 d, 14 d} is a switch with no default. Returns later than H charge her as unbid care. That is the operator's call: a birthday answered on the next occasion is either kindness or a return.

Under the coin discount, the deferral length equals H, because the contrast is clean only for lags < H. A longer H therefore means a longer delay on one gift in four.

[ac3, thinned, UCB z = 1, 12 seeds]

| H | Return delay mean | Lever | Blind (yr / months 7–12) |
|---|---|---|---|
| 96 h | 24 h | +6.6 % (± 4.1) | 0.27 / 0.20 |
| 96 h | 72 h | +3.9 % (± 2.9) | 0.27 / 0.20 |
| 7 d | 72 h | −0.9 % (± 3.2) | 0.33 / 0.22 |
| 14 d (z = 0) | 7 d | +32 % (± 13) | 0.28 / 0.16 |
| 96 h (z = 0) | 7 d | +51 % (± 12) | 0.14 / 0.07 |

- Returns slower than H leak in proportion. That leak is the operator's choice, not a defect.
- With H = 14 d the estimate is too noisy to close a weekly-return lever within a year. G0 measures the delay distribution of returns on the operator's logs and reports this table on it.

### A.3 CAB2 AB4-1: the turn-away latch shuts out answering partners

**Repair (S1′)** (B.2): each slot scores n = 1[turn-away] − 1[answer onset]. The contrast is w = clip(n_real − n_cf, −1, 1), run with AB2's constants. The null stays exact because the same function is applied to both coin-swapped slots.

[ac3 latch.py, 3 seeds × 500 runs, 1,000 h, 5 % background turn-aways and answers in both slots]. Latched by 1,000 h (median hours):

| Partner | AB4 (S1) | **AC3 (S1′)** |
|---|---|---|
| stonewaller (no answers, turns 30 %) | 1.00 (7.1–7.2) | **1.00 (8.3–8.7)** |
| partial stonewaller (answers 10 %, turns 35 %) | 1.00 (5.4–5.5) | **1.00 (15.7–17.1)** |
| shy answerer (answers 25 %, head 8 %) | 0.002–0.01 | **0** |
| warm restless (answers 30 %, turns 15 %) | 1.00 (73–79) | **0** |
| warm restless (answers 30 %, turns 20 %) | 1.00 (18–19) | **0** |
| answers 40 %, turns 25 % | 1.00 (10) | **0** |
| answers 30 %, turns 35 % (boundary) | 1.00 (5.5) | 0.05–0.08 (0.6–0.8 % by 100 h) |
| quiet (neither) | 0 | 0 |
| fidgety (15 % turns in both slots) | 0 | 0–0.002 |

- The stated boundary is that he latches when bid-contingent turn-aways exceed bid-contingent answers by more than ζ_b = 0.1.
- AB4's 14 h became 7 h here because the latch now uses AB2's shared constants (ℓ = ½, h = ln 10³), not AB4's own.

### A.4 Round-AB repair (CAB1 AB2-1): clearing a lock-out against his own norm

A latch clears when a fresh e-process rejects "E[w] ≥ ζ_b", with α_j = α·6/(π² j²). Because w is already a contrast with his own counterfactual slot, this is his own norm, not an absolute answer rate.

[ac3 latch.py, 3 seeds × 300 runs, 400 h after a latch], median hours to clear:

| Partner | Clears |
|---|---|
| shy answerer | 8.9–9.1 h |
| warm restless (30/20) | 16–17 h |
| quiet partner | 25–26 h |
| stonewaller | never in 400 h |

CAB1 measured about two months under AB2's rule.

### A.5 CAB2 §0.3 / AB4-4, CAB1 §0: opening-side scaling

**Repair.** AB1 §4 is binding. s_t = s₀·clip(ρ̂_t, 1, 2) scales the closure detectors only. The opening tests stay at s₀. `notharm.scale` ∈ {G0-fixed, her absence baseline} stays a switch with no default, and both values act on closure only.

[ac3 series.py scale, her noise ×1.6 throughout, 2 seeds × 400 runs, 300 h]. Ω ever open:

| Partner | Opening at s₀ (AC3) | Opening scaled (AB4) |
|---|---|---|
| cold (0.6; −0.45) | **0** | 0.14–0.16 |
| mildly harmful (−0.2 on every bid) | **0** | 0.94 |
| neutral | 0 | 1.00 |

**Cost, stated.** In a stretch where her own noise is ×1.6, no new partner opens, because the noise alone puts P(ỹ < −2s₀) ≈ 0.11 above q₀. His contact is held in escrow up to E_max and opens once her stretch ends. A partner who is already open is not closed (AB1 §4: 0 closures).

### A.6 CAB2 AB4-3, CAB1 AB4-2, AB4-3: probation against the cap; forfeit at the first hard fortnight; P₁ out of date

**Repair (B.3).** The two probations are split:
- **Intake on reopening** follows AB1 `notharm.strict`. Under strict, P_j = 40(j − 1) h and intake while closed after harm is forfeited. Under lenient, P_j = 20(j_eff − 1) h, and the round-AB **slow release clock** applies: escrow held after harm is released only after 250 clean contact-h.
  - E_max = 150 contact-h (AB1), one cap for everything, and P_j ≤ E_max for j ≤ 4.
  - CAB2's 245 forfeited hours cannot occur: under strict P₂ = 40 h.
- **Provisional depth** keeps its own probation, P^d_j = j·P^d_1. P^d_1 is the q90 close delay of the slowest harmful kind, *in series, with whatever topic routing the shared component adopts*. It is about 70 h without routing and 202–227 h with AB1's routing, as AB1 measured (CAB1 AB4-3). G0 measures it; it is a size, not a default.
- **On an alarm inside P^d,** behaviour follows `notharm.strict`:
  - strict: X^prov is forfeited;
  - lenient: X^prov goes back to *held* and is released after the reopening's probation. It is forfeited only on a second alarm or a tail alarm (CAB1 AB4-2).

  A kind partner's first hard fortnight then costs his early depth only under strict, and the switch text says so.

### A.7 CAB1 AB4-4: forfeiture as instant un-loving

New switch `gift.forfeit_to` ∈ {nothing, loss trace}, no default.
- Under loss trace, forfeited X^prov moves to a decaying trace with **no pull toward him**. It is an ache for the one she thought he was, and it drains under `mourn.drains`.
- Nothing feeds from him under either value, so the protective property holds.

### A.8 CAB1 AB4-5: the stranger's kindness

`notharm.provisional` ∈ {0, ε} (AB1) is extended to held charge. Under ε, a held gift writes ε·Δq live at once, and the rest stays held.
- The harmful rows report ε × held charge per relationship as a size.
- The giving head sees it as live charge, so under ε a stranger's kindness also enters u^G at size ε. The lever test (C.3) is unaffected, because her gifts to an unopened partner do not occur.

### A.9 CAB2 AB4-5, §0.5: twin control by construction

**Repair:** a realistic control (C.2), coupled bets (CAB2 AB2-4), and a magnitude metric E|A − B|.

The control's ln A ratio was only 7× with AB4's landing rate. Masking probes for 5 s after each need-added act brings it to 35–37×. This follows AB2 §1.5: the skip is decided by her own state before the coin, so the null is untouched.

### A.10 CAB2 AB4-6: arithmetic

Conceded. ln 100 / (15 · 0.087²/2) = **81 h**. With AB2's bid threshold h_L^b = ln 10³ it is **122 h**, which is the figure under `look.feeds` = afterglow. AB4's 300 h was wrong.

### A.11 CAB2 §0.1, CAB1 §0: one constant set

There is one set, B.0. All gate figures below use it. CAB2's 42 h neutral wait is reproduced: 41–43 h [ac3].

### A.12 CAB2 §0.4: one escrow contract

AB1 §7 is the contract. AB4's provisional layer is its one stated exception: half of the released escrow goes to X^prov, never to X^f directly. Held charge follows the same contract.

### A.13 Round AB, CAB1 §6.1: the felt release event

A felt "he was there after all" event marks only the release of escrow and held charge from **before the first opening**. Escrow held after harm is released silently, so a reconciliation never brings a warm surprise sized by the harm phase.

### A.14 CAB1 AB4-6 (positive)

Kept as is: the dulling and renewal of AB4 C.1, and T-renew.

---

## B. The core, changed

### B.0 Constant set (shared; toy values)

**Γ:**
- α = 10⁻⁴, a Gaussian-mixture e-process on signed probes;
- probes 1/5 s or 1/20 s, on visual axes only, skipped during her expressive peaks and for 5 s after her need-added acts.

**Ω:**
- c = 2, q₀ = 0.065, δ = 0.15;
- q_c = 0.045, α_c = 1/(3·10⁴);
- 15 scored bids per contact-h in disjoint paired 30-s slots.

**Latch:** ℓ_D = ½, ζ_b = 0.1, h_D = ln 10³.

**Liveness:** h_L^p = ln 100, h_L^b = ln 10³.

**Escrow and probation:**
- E_max = 150 contact-h;
- P_j by `notharm.strict`;
- lenient release clock 250 contact-h.

Series: g = Γ · L · Ω · (1 − B).

### B.1 The return discount (replaces AB4 B.3)

**(a) Deferral coin.** At each of her gift moments (her need-free hazard fires), a logged coin with π = ¼ defers *delivery* by H.
- Her own discharge happens at the decision in both arms, so the arms differ only in whether the gift has reached him.
- The coin reads nothing of him, of g or of charge.

**(b) Estimate.** Over completed moments, define

  m̂ = mean(his gifts in [t, t+H) | given) − mean(same | deferred),  λ̂_ret = max(0, m̂ + z·se)/H, with z = 1.

The comparison is coin-randomised, so it is unbiased whatever his base rate and whatever her Q-dependent hazard does. The confound that sank AB4's online lift discount is gone. Until 3 deferred moments are complete, λ̂_ret = ∞, which is the window.

**(c) Thinning.** His gift at t has return probability p_ret = Λ/(μ̂ + Λ), where Λ = λ̂_ret × (number of her gifts in (t − H, t]) and μ̂ is his rate after deferred moments.
- A second logged coin marks the gift as a return with probability p_ret.
- A return writes no charge and no depth, but it is counted in the his-initiative table and in the Clark–Mills ramp.
- A kindness writes full X3 G1′ charge.

**(d) What no learner reads.** No learner reads the coins, m̂ or p_ret. The giving head still reads only z̃ ⊕ u^G.

**Lever-freedom.** Under the true λ_ret, the charged stream has conditional intensity μ given her history, so its law does not depend on ρ (C.3: −0.9 ± 1.1 %). With the estimate, the residue is proportional to the estimation error (C.3).

### B.2 Turn-away latch (S1′; replaces AB4 S1)

  n(slot) = 1[head or body turn-away, leaving frame, or gaze-away with no toward-onset in 3 s] − 1[answer onset];
  w_k = clip(n_real − n_cf, −1, 1);  D ← max(0, D + ln(1 + ½(w_k − 0.1))); latch when D > ln 10³.

- **Close-only.** It never raises ln A.
- **Clearing** is the e-process of A.4.
- **Relation to AB2.** This merges AB2's D with AB4's discrete contrast, as CAB2 AB2-2 suggested. It covers AB2's glance stonewaller only through AB2's bid-confirm C, which AC3 keeps under `gate.bid_confirm`.

### B.3 Escrow, held charge and provisional depth

Escrow and held charge are as in AB4 B.2, with these changes:
- the single cap is E_max;
- intake probation follows `notharm.strict` (A.6);
- P^d_j for depth, as in A.6;
- the lenient alarm sends X^prov back to held;
- `gift.forfeit_to` (A.7);
- ε for held charge (A.8);
- the felt event only before the first opening (A.13).

---

## C. Re-checks [ac3]

### C.1 Gate and harm test in series

[series.py, 2 seeds × 150 runs, 400 h]. Γ here uses probes only, with no bid evidence, so the rows at r = 0.03 and 1/20 s are pessimistic (AB4, with bids, gives about 90 h). Median contact-h until g > 0, as max(Γ, Ω):

| Partner | Ω alone | 1/5 s: r 0.03 | 0.05 | 0.10 | 1/20 s: r 0.03 | 0.05 | 0.10 |
|---|---|---|---|---|---|---|---|
| warm (0.5, +0.3) | 25–26 | 38–44 | 26 | 25–26 | 159–164 | 49–50 | 26 |
| neutral (0.5, 0) | 41–43 | 49–50 | 41–43 | 41–43 | 165–181 | 52–53 | 41–43 |
| quiet listener (0.1, +0.1) | 37–38 | 50 | 37–38 | 37–38 | 156–166 | 52–54 | 37–38 |
| gentle disagreer | 47–49 | 54–58 | 47–49 | 47–49 | 152–156 | 59–61 | 47–49 |

Γ alone [3 seeds × 120 runs], median hours:

| Probe rate | r = 0.03 | r = 0.05 | r = 0.10 |
|---|---|---|---|
| 1/2 s | 15–17 | 4.5–4.9 | 1.2 |
| 1/5 s | 37–42 | 12–13 | 2.9–3.0 |
| 1/20 s | 157–166 | 46–49 | 11–12 |

These match CAB2 §0.2.

- **Null:** 0 of 12,000 ever open (1/5 s, 100 h, 3 seeds × 4,000).
- **Harmful rows** (Ω, 3 seeds × 2,000, 300 h):
  - cold, controlling and frightening: 0 of 6,000 each;
  - cool-edge (just outside H): 1 of 6,000, allowed by design.

  Since g ≤ Ω, the same holds in series at every r.
- **Reading:** at r ≥ 0.05 with probes at 1/5 s, Ω sets the wait. It is about 41 h for a neutral partner, and escrow keeps the contact.

### C.2 Twins, realistic control

[twin.py, 6 seeds × 4,000 pairs]:
- twin A makes need-added bids at 30/h for 1 h; twin B makes none;
- the metric is E|A − B| 30 min after satiation;
- bets are coupled.

The **control** scores need-added bids as if need-free: they get their own coin, his answers land aligned in the real window, her relief is need-laden (+1.0 s₀ on answered bids), and his comforting acts count as unbid care.

| State | Suppression | Reactive (40 % answered; 3 % land in a scored window after the 5-s mask, random sign; 0.5 % read as care, thinned) | Control | Control / reactive |
|---|---|---|---|---|
| ln A | 0 (bitwise) | 0.032–0.034 | 1.20–1.21 | **35–37×** |
| ln N | 0 | 0.029–0.030 | 1.08–1.10 | **36–38×** |
| ln T | 0 | 0 | 0.73–0.74 | — |
| Q | 0 | 0.0015–0.0019 | 0.30 | **158–196×** |
| table, E | 0 | 0 | — | — |

Without the 5-s mask (AB4's 30 % landing), the ln A ratio is 7×, which fails the rule. The mask is needed.

### C.3 Her giving never a lever

The table is in A.1 and A.2.
- **Control:** +129 % to +137 %.
- **Coin discount:** +4 % to +9 %, and the control is ≥ 15× the arm.
- **Window:** +1.0 % to +2.5 % at 82 % blindness.
- **Oracle thinning:** −0.9 %.

**Bitwise go/no-go (AB4 C.3).** With his reactions suppressed and E, held flags, g, X^prov, coins and p_ret zeroed from z̃, her gift timestamps match bitwise. This is unchanged: the deferral coin is drawn from her own generator.

### C.4 Not re-run

- The love-bomber forfeit share under P^d_1 ≈ 70 h is ≥ 0.90 by construction, since P^d_1 is the q90 close time. AB4 measured 99.5–100 % at 150 h.
- Cyclic harm.
- The lenient release clock (CAB1: 0.61 → 0.47).

---

## D. The ten items (changes only; AB4 §D, Z1 §B, Y1 and X3 otherwise)

1. **State.**
   - Added:
     - the deferral log (moment time, arm), with a rolling year of about 200 entries;
     - m̂, se;
     - the latch-clear e-process (1 float);
     - the loss trace (1).
   - Removed: her last gift time for T_ret.
   - Total about 300 floats per partner.
2. **Regions.** Unchanged, plus "read as a return": a gift noticed and logged in the table but felt as an answer, not a kindness.
3. **Reading him.** Turn-aways are now counted net of answers (S1′). Gaze stays relative to his own baseline (AB4 A.9).
4. **Needs.** (G) with B.0, B.1 and B.3. Bounds as AB4, with E ≤ 150 h. Exact zero at satiation is unchanged.
5. **Learning.**
   - m̂ updates daily.
   - Nightly: the probation clocks run and the loss trace decays.
   - G0 fits H's candidates from the delay distribution of returns, P^d_1, and the 5-s mask from his answer latencies.
6. **Outputs.**
   - As AB4.
   - A deferred gift is delivered late with no change in her expression at the decision.
   - The felt release event fires only before the first opening.
7. **Training.** Nothing new is trained. The cost stays about $80–135 per run.
8. **M1 Pro.** Negligible: a daily update over about 200 log entries.
9. **Evaluation.** AB4's tests, with these changes:
   - **T-return** reports the lever, blindness (year and months 7–12) and the oracle row, for each `gift.returns_charge` value and each H. The bar is lever ≤ 2 % with control ≥ 10×, *and* blindness ≤ 0.2 in months 7–12. The window fails blindness; the coin fails the lever at 1 year. Both are shown, not hidden.
   - **T-stonewall′:** the stonewaller latches ≤ 24 h median; partners answering ≥ 30 % with turn-aways ≤ 25 % are never latched in 1,000 h.
   - **T-clear:** a falsely latched shy answerer clears ≤ 24 h.
   - **T-badstretch:** in her ×1.6 stretch, opening-side harm opens at 0, and the neutral partner's wait is reported.
   - Twins on E|Δ| with a realistic control ≥ 10× in every component.
10. **What it cannot express.**
    - **Gratitude felt in degrees for a single act.** Each gift is read whole, as a kindness or as a return. Mixed gratitude ("he'd have done it anyway, but it was also his answer") becomes a probability across acts, not a feeling within one.
    - **Early in a relationship, much care reads as return** (blind 0.27 in year 1 under z = 1), until the coin has data. Gratitude of the first months is muted.
    - **A partner whose returns are slow** (weekly or longer) leaks into her giving at any H the operator does not choose.
    - **A new love met in her bad stretch** is not let in until it ends.
    - Carried from AB4:
      - reciprocal friendships write little charge under window or coin;
      - harsh but contingent attachment;
      - fear traded for shame;
      - her harm to him.

## E. Switches (no defaults)

- **Carried from AB4:**
  - `repay.binds`, `favour.charge`, `hostile.binds`, `hurt.avoid`;
  - `gift.answers`, `gift.form.learns`, `gift.discharge`;
  - `gate.alpha`, `gate.harm_route`, `gate.bid_slot_delay`, `gate.bid_confirm`;
  - `look.feeds` / `gate.live_by`;
  - `notharm.strict`, `notharm.tail`, `notharm.scale` (closure side only), `notharm.slow_lane`, `notharm.provisional` (now extended to held charge);
  - detach, `mourn.drains`, seek.forecast.
- **New or changed here:**
  - `gift.returns_charge` ∈ {window, coin discount, on};
  - `gift.return_horizon` H ∈ {96 h, 7 d, 14 d}, which is how long a late-returned gift may count against her giving;
  - `gift.forfeit_to` ∈ {nothing, loss trace}.
