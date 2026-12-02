# AE4. Gift and Hope, round AE: she learns the echo of her own gift and cancels it, so his unprompted care is counted whole and her giving back runs at full strength from the start

Designer AE4, round AE, 2026-12-02. Line 5 (receiving care). Parent: **AD4** (is-v2-round-AD/AD4-gift-hope.md). Critics answered: **CAD1** (§0.2, AD4-1 to AD4-6) and **CAD2** (§0.1, AD4-1 to AD4-4). Binding: round-AE 00-brief.md and its chain; the operator rule of 2026-12-02. The shared component is used **in form** (AD1/AE1's form); its values are listed as inherited debts (§F). Other round-AE files were not opened.

Figures marked **[ae4]** come from /tmp/claude-0/ae4/ae4.py: AD4's toy world unchanged (her hazard h₀ + k·(charge); charge absorbs over 72 h; discharge 1 per gift; his unprompted gifts at 1/48 h; he returns each delivered gift of hers with probability ρ after an Exp(24 h) delay; H = 96 h; deferral coin π = ¼), with AE4's mechanism in place of AD4's thinning and ramp. **Design seeds** 1000–1095 (used while choosing the mechanism, §C.1). **Fresh seeds** 70000–70479 (year 1) and 80000–80479 (3 years), run once after the design was fixed. **Lever** = relative change in her gift rate from ρ = 0 to ρ = 0.8, paired seeds, 95 % interval. These are toy event streams and say nothing about people. Nothing has been built.

**Unchanged and not repeated:** the count table T (n₀ = 6, 90-opportunity horizon), gratitude as mean and hope as lower quartile, dulling and renewal (AB4 §B.4, C.1, T-renew); held charge before the gate opens (AB4 §B.2); lever arms on stored state, the giving head reading z̃ ⊕ u^G only (Z1 §3); renewal against each form's rhythm ĝ_f (Z1 §4); the deferral coin as her experiment and S1′ (AC3 §B.1–B.2); learning μ̂ net of his returns (AD4 §B.1).

**Removed from AD4:** the thinning coin on Q, the confidence ramp k_t and its n_½, the UCB z, the box kernel, and the named felt variable (1 − p̂)·Δq.

---

## In plain words

When she gives, she comes to expect something back from him, and she learns how much and how soon. That expectation is an **efference copy** of her own gift: a prediction of the part of his giving that her gift will cause. Each gift of his charges her urge to give back **whole**. Her prediction of his answer subtracts from that urge as the answer is due. A return she predicted therefore moves her urge by about nothing. A kindness she did not cause moves it fully.

What is learned, per partner, from her own coin experiment:
- **m̂**: how many of his gifts one gift of hers brings (the coin contrast, as in AC3/AD4);
- **d̂**: how soon they come (a one-parameter lag kernel, from coin-contrasted lag sums).

For a man who never returns, m̂ falls towards 0 and nothing is cancelled. For a reciprocator, m̂ rises towards ρ and his returns are cancelled. The size of the cancellation is the learned quantity, and it moves with the data (a fixed cancellation fails at once: +67 % lever at 0.8, §C.1). There is no ramp: she gives back at full urge from the first month.

Results on fresh seeds [ae4], two batches of 480 pairs each, neither used in design:
- **Year 1:** batch A **−2.25 % (95 % CI −4.69 to +0.20 %), one-sided upper −0.20 %**; batch B **+1.03 % (−1.76 to +3.81 %), one-sided upper 3.37 %, which fails**. Pooled (960 pairs): about **−0.61 % (−2.46 to +1.24 %), one-sided upper about +0.94 %**. Her year-1 giving is **0.55 gifts a day** (oracle 0.665), against 0.357 for AD4 and 0.363 for the fixed gain that matched it.
- **Year 3: −15.9 % (−17.5 to −14.3 %).** There is no lever, but the reciprocator now gets markedly *less* giving back than the never-answered twin. This is a failed check of a new kind (§C.3).
- Unprompted care is counted whole (urge blindness 0).

Failed checks, stated: the per-batch year-1 bound (batch B); the two-sided twin in year 1 (both batches) and badly in year 3; the state twin.

---

## A. Numbered responses

### A.1 CAD1 AD4-1, CAD2 AD4-1: n_½ was tuned until the bar passed; a fixed gain 0.10 does as well
**Accepted. The ramp is removed.**
- The urge to give back has no clock and no n_½. Its arm on her hazard is k (G0-fitted, as in AD4), always.
- What makes the lever small is a learned quantity that differs by partner: the predicted echo m̂ of her own gift. It is near 0 for a non-returner and near ρ for a reciprocator.
- **It beats every fixed gain** on the frontier of lever against giving [ae4; fixed-gain rows from CAD2's lev4c.py, same world]:
  - every fixed urge gain whose lever is near the bar gives ≤ 0.363 gifts a day (gain 0.10: lever +1.84 %, upper 2.41 %);
  - AE4 gives 0.55 gifts a day at a pooled year-1 upper bound of about +0.94 % (960 fresh pairs). This holds for year 1 only: by year 3 AE4 fails the twin the other way (C.3).
- **It beats every fixed cancellation** (§C.1): no cancellation gives +131 %; a fixed cancellation of 0.4 for every partner (immediate) gives +95.8 % (94.6–97.0 %) on fresh seeds, and a fixed urge gain of 0.10 on the whole charge gives +20.0 % (19.4–20.6 %). A single number cannot serve a non-returner and a reciprocator at once; only a learned one can.
- **CAD2's proposed form k·(1 − Var̂(p̂)/Var_prior(p)) runs the wrong way here** (analysis, not run): the delta-method sensitivity of p = Λ/(μ + Λ) to m is μκ/(μ + mκ)² (κ her gifts per hour in the window), largest at m = 0. The gain would open **later** for a non-returner than for a reciprocator, which raises the lever. That is why it is not used.

### A.2 CAD1 AD4-2: the ramp ran backwards to Clark and Mills
**Removed with the ramp.** She gives back at full urge from the start; early relationships keep their reciprocity (Gouldner 1960). Her year-1 giving to a non-returner is 0.547 a day (oracle 0.665). The remaining shortfall is not a ramp: it is the truncation at m̂ ≥ 0 (A.4), which over-cancels slightly for a man who returns nothing while the estimate is noisy.

Whether **prompt return should become less welcome** as the relationship turns communal is not built in. If it happens, it would have to show up as a learned change in her relief response to predicted returns (A.3). Not modelled.

### A.3 CAD1 AD4-3, CAD2 (rises to 3): the felt formula (1 − p̂)·Δq is a named emotion variable
**Accepted; dropped.**
- His gift's Δq enters her body variables whole on the felt side.
- Expression reads the latent state as in AB4.
- Whether a predicted return touches her less is left to her **learned** relief response per gift form and context (responsive, routine, predicted-return). This is the same body learning AB4 already does; no new variable.
- The efference copy D is **not** read by expression. It enters only the giving hazard.

### A.4 CAD1 AD4-4, CAD2 AD4-2: the year-1 bound fails on fresh seeds (2.28 %); the 3-year residue is +2.2 %
- **Year 1, fresh batch A, seeds 70000–70479 (480 pairs):** −2.25 % (−4.69 to +0.20 %), one-sided upper −0.20 %. Passes.
- **Year 1, fresh batch B, seeds 80000–80479 (the first year of the 3-year run):** +1.03 % (−1.76 to +3.81 %), one-sided upper 3.37 %. **Fails.** Pooled over the 960 pairs, as CAD2's repair to T-return′ asks: about −0.61 % (−2.46 to +1.24 %), one-sided upper about +0.94 %. The design seeds 1000–1095 gave +0.90 % (−5.6 to +7.4 %, 96 pairs).
- **The bound is no longer at the bar's edge in bias** (mean −0.6 %, AD4's was +1.5 %), **but it is in spread**: a 480-pair batch has a 95 % half-width of about 2.5–2.8 points, so a single batch passes or fails by luck. That is a failed check as the test is written.
- **3 years, fresh batch B, year 3:** **−15.9 % (−17.5 to −14.3 %)**. The positive residue of AD4 (+2.2 %) is gone; in its place the reciprocator is under-served (A.10, C.3).
- **Why the AD4 residue is gone.** AD4's residue came from the box kernel and from convexity and truncation in the thinning map p = Λ̂/(μ̂ + Λ̂) (AD4 §A.4). Cancellation is **linear** in m̂: the time-integral of the predicted echo, m̂·τ, is subtracted from the time-integral of the real echo, m·τ. An unbiased m̂ leaves no mean residue through the charge, whatever its noise. The learned lag kernel makes the subtraction arrive when the returns do, so the hazard floor at 0 is hit less often.
- **What remains, and its sign.** m̂ is truncated at 0. For a non-returner the truncated estimate has a positive mean, so she over-cancels a little: her giving falls (0.547 against 0.665). For the reciprocator the truncation hardly bites. The hazard floor at 0 bites for him when D runs ahead of a late return, which lowers his arm instead. The two pull in opposite directions; in year 1 the net is near 0 (−2.25 % and +1.03 % on the two fresh batches). By year 3 a third effect dominates and the reciprocator is under-served (C.3).
- **The price of linearity is variance.** Per-pair spread is large (sd ≈ 27 % of the rate) because each noisy m̂ moves her giving directly. AD4's thinning had smaller spread and a bias; AE4 has a smaller bias and larger spread. The bar is one-sided and it is met; the two-sided twin is not (A.10).

### A.5 CAD1 AD4-5, CAD2 AD4-4: coin eligibility by category is a rule
**Repaired in form, not run.** The deferral probability of each moment is π·(1 − ŝ), where ŝ ∈ [0, 1] is how well her own gift model predicts the moment from his recent state or from the calendar (a learned predictability, AD4 §B.5). Responsive and dated gifts, which her model predicts well, are almost never deferred; routine ones are deferred at about π. No category is named. π remains a debt (§F). The ramp no longer depends on the deferral count, so slower identification now shows as a noisier m̂, not a slower urge.

### A.6 CAD1 AD4-6: she cannot feel over-benefit
**Still cannot.** D is a learned expectation of his return, not a debt she owes. A state for "I owe him" would have to live on the felt side, read by expression only, and pass T-return″ (§E). Named in §D.10.

### A.7 CAD2 AD4-3: the felt/urge split rests on an untested contract
**Narrowed.** With the felt formula gone (A.3) and Q whole, the only giving-side quantity is Q − D, and the table T is written by the same cancelled stream (each of his gifts counts 1 in T, and each predicted echo counts −m̂·kernel, kept as a fractional count). The contract that no giving path reads expression is unchanged and **still not tested with a trained giving head**. That test (CAD2's repair: a small giving head on the toy state plus a shuffled felt channel, bitwise go/no-go) is owed.

### A.8 CAD2 §0.1: the shared component is not one; rerun on AD1's sgd.py
AE4 uses the component **in form only** (learned liveness against his own chance and lowest-day rates; learned release clock; q₀ as background plus margin), and adds no test to it. Its values are inherited debts (§F). **The gate rows were not rerun here**; the line's figures (§C) are for an open gate. Before AE4 is compared on series rows, they must be quoted from the round's single importable gate file at r = 0.03, 0.05, 0.10 with r estimated.

### A.9 CAD1 AD4-2 (second half), CAD1 §5: `repay.binds`
The three poles AD4 named are now four:
- no discount: +131 %;
- AC3's coin: +5 %;
- AD4's ramp: +1.3 % with half the giving back;
- **AE4's cancellation: −2.25 % (−4.69 to +0.20 %) with about 82 % of the oracle's giving back.**

It is not a new switch.

### A.10 The brief's twin test (CAD1 §0.2): the twin that saw his reactions must match a never-needy twin
For this line the "need" is her giving's power to buy his care. The **never-answered twin** is the same woman, same seeds, with a partner whose gifts are the same unprompted stream but who never answers hers (ρ = 0). The twin who saw his answers (ρ = 0.8) must match it.
- **Tolerance:** her year-1 gift rate within ±2 % of the never-answered twin's, as a two-sided 95 % interval on paired seeds.
- **Result [ae4, fresh]:** batch A −2.25 % (−4.69 to +0.20 %); batch B +1.03 % (−1.76 to +3.81 %). **Fails both ways by spread**, though both intervals contain 0. **Year 3: −15.9 % (−17.5 to −14.3 %): fails clearly on the low side.**
- **State match:** mean net charge Q − D in year 1 is 0.168 (never answered) against 0.016 (answered), a difference of −0.152 (se 0.009). **Fails.** Her net charge for a reciprocator sits lower, and the hazard floor at 0 hides most of it from her giving.
- **Repair (toward learning, not done):** the state gap comes from D arriving on her learned kernel while the real returns arrive one by one; between them, Q − D is negative and the floor clips it. Learning the kernel's **spread**, not only its mean, and letting Q absorb the predicted echo instead of a separate ledger (so the floor sees the same object), are the next things to try.

### A.11 Brief: unprompted care counted; answering partners not shut out; gratitude dulling and renewing
- **Unprompted care:** counted whole. Urge blindness is **0** by construction: no gift of his is thinned. AD4 had 0.32 in year 1 and 0.19 in months 7–12. Felt blindness is also 0.
- **Answering partners:** AE4 adds nothing to the gate, so this is the component's, in form: liveness against his own learned chance and lowest-day answer rates (AD1), so a depressed partner who still answers is not closed. The figures are AD1's and CAD2's (CAD2 §4: 0 of 600 closed at r 0.03 and 0.05; 1 of 600 at r 0.10, under the fixed-reference version). Not rerun.
- **Dulling and renewal:** AB4 C.1 unchanged. One change: a reciprocator's returns enter T whole with their predicted echo subtracted, so his routine dulls on the kindness share, as in AD4, without a coin.

---

## B. The core, changed

### B.1 What she learns (replaces AD4 B.1–B.3)
Over completed coin moments (routine-weighted, A.5), daily:
- m̂ = max(0, mean(his gifts in [t, t + H) | delivered) − mean(same | deferred));
- d̂ = (mean lag sum | delivered − mean lag sum | deferred) / m̂, clipped to [1 h, H], when m̂ > 0.1; before that d̂ = H/4;
- μ̂ net of returns (AD4, kept for T and hope).

### B.2 The efference copy
At each delivery of her gift: P ← P + m̂. Each hour: a share 1 − e^(−1/d̂) of P moves into D (an exponential lag kernel); D absorbs like Q (72 h).
- Q: +1 for every gift of his (whole); −min(1, Q⁺) per gift of hers (discharge, AB4); absorbs over 72 h.
- **hazard_t = max(0, h₀ + k·(Q_t − D_t)).**

### B.3 What the giving head may read
Q − D through u^G only. It does not read m̂, d̂, P, the coin or the felt event. The coin is randomisation, not optimisation; m̂ is fitted to his behaviour as a consequence of her acts, and **nothing is chosen to raise his expressions** (Principle 6): m̂ only ever lowers her urge.

### B.4 Why it is linear in what she learns
The charge her gift brings back, net of the copy, has expected time-integral (m − m̂)·τ. Its mean is zero when m̂ is unbiased, whatever the noise, the kernel shape or her gift rate. Thinning (AC3/AD4) passed the estimate through a convex map with a sensitivity that is largest for a non-returner; that was the source of AD4's residue. The cancellation has neither, except where the truncation at 0 and the hazard floor at 0 make it nonlinear (A.4, A.10).

---

## C. Re-checks [ae4]

### C.1 Design seeds (1000–1095; used to choose the mechanism)

| Variant | ρ 0 → 0.8 (gifts/day) | Lever, 95 % CI |
|---|---|---|
| no cancellation (control; 48 pairs) | 0.661 → 1.524 | +130.6 % (127.3–134.0) |
| fixed cancellation 0.8, immediate (48) | 0.378 → 0.631 | +66.8 % (64.8–68.7) |
| immediate debit, m̂ signed | 0.637 → 0.852 | +34 % (−2 to +70), runaway |
| immediate debit, prior N(0, 1) on m | 0.634 → 0.722 | +13.9 % (8.5–19.3) |
| copy on true kernel, m̂ signed | 1.041 → 1.035 | −0.6 % (−47 to +46), runaway |
| copy on true kernel, m̂ ≥ −1/(kτ) | 0.791 → 0.627 | −20.7 % (−36 to −5) |
| copy on true kernel, m̂ ≥ 0 | 0.533 → 0.555 | +4.3 % (−2.8 to +11.3) |
| **copy on learned kernel, m̂ ≥ 0 (AE4)** | 0.534 → 0.539 | +0.9 % (−5.6 to +7.4) |

What chose the design: an immediate debit makes the floor bite at every gift; a signed m̂ runs away, because a negative estimate turns each gift into extra charge (loop gain k·τ·|m̂| reaches 1 at |m̂| ≈ 0.28); the truncation at 0 is what keeps the loop stable. The learned kernel did better than the true one on these 96 pairs; the difference is within noise.

### C.2 Fresh seeds, run once after the design was fixed

| Setting | ρ 0 → 0.8 | Lever, 95 % CI | One-sided upper |
|---|---|---|---|
| **AE4, year 1 (70000–70479, 480 pairs)** | **0.547 → 0.535** | **−2.25 % (−4.69 to +0.20)** | **−0.20 %** |
| AE4, year 1, batch B (80000–80479, 480 pairs) | 0.556 → 0.562 | +1.03 % (−1.76 to +3.81) | **3.37 %: fails** |
| AE4, pooled year 1 (960 pairs) | — | about −0.61 % (−2.46 to +1.24) | about +0.94 % |
| **AE4, year 3 of 3 (80000–80479)** | **0.592 → 0.498** | **−15.9 % (−17.5 to −14.3)** | — (two-sided twin fails) |
| AE4 with m̂ ≥ −1/(2kτ) (70000–70479) | 0.681 → 0.539 | −20.8 % (−24.1 to −17.5) | — (twin fails) |
| fixed cancellation 0.4, immediate (70000–70239, 240) | 0.448 → 0.877 | +95.8 % (94.6–97.0) | 96.8 % |
| no cancellation, whole charge, fixed urge gain 0.10 (480) | 0.388 → 0.465 | +20.0 % (19.4–20.6) | 20.5 % |
| *CAD2 [lev4c.py]: AD4 thinning, fixed gain 0.10* | *0.363* | *+1.84 % (1.17–2.52)* | *2.41 %* |
| *CAD2: AD4 as written, fresh* | *0.357* | *+1.68 % (0.97–2.39)* | *2.28 %* |

### C.3 What these tables say
- **Year 1: the bias is gone, the spread is not.** Pooled, the one-sided bound is about +0.94 %, and her giving is 0.55 a day, half again AD4's, without turning the loop down. Per 480-pair batch the bound passes (A) or fails (B) by luck.
- **Year 3: the cancellation over-shoots for the reciprocator (−15.9 %).** Likely cause, not verified: the coin contrast measures his **total** response to one gift of hers, including the extra gifts she gives because his return charged her, and their returns. Subtracting that total at **every** gift counts the second-order echo twice. As her estimate sharpens over the years the double count becomes visible. The year-1 figures hide it in noise.
- **Repair (toward learning, not done):** learn the **direct** echo, not the closed-loop one. Two routes: regress his window counts on all her deliveries in the window (each with its coin), or close the loop on the quantity that matters, by adjusting m̂ until the coin contrast of the **net** charge Q − D is zero (integral control on her own experiment). The second needs no model of the loop.
- **The two-sided twin and the state twin fail** (A.10).
- **The spread is the cost of linearity.** AE4 trades AD4's bias for variance. More coin moments (a learned π, A.5) or a pooled population prior on m (AE1's direction) would narrow it; shrinkage towards a population mean re-introduces bias toward that mean, so the prior must be learned across dyads, not set (design seeds: a prior N(0, 1) gave +13.9 %).
- **Slower returns** (H 168 h, Exp(72 h)): not rerun. With an exponential kernel and H = 168 h, about 10 % of returns arrive after H and are neither in m̂ nor cancelled; that share leaks whole. The horizon stays the operator's switch.

---

## D. The ten items (changes only; the rest as AD4 §D and AC3)

1. **State.** Per partner, AD4's floats minus n_½ and the felt estimate, plus P, D, d̂ (three floats). Gate state is the component's.
2. **Regions.** The gratitude region is read from the latent state, not from a named felt variable (A.3). One new trajectory: after she gives to a reciprocator, Q − D dips and recovers when his answer comes. "Waiting for his answer" is visible in the state only as that dip.
3. **Reading him.** Unchanged. Returns are never classified; they are cancelled statistically by her own prediction.
4. **Needs.** Q is the bond need's gift arm; it satiates as in Z1/AB4. D only lowers the arm (m̂ ≥ 0), so Principle 6 holds whatever Q holds.
5. **Learning by living.** m̂, d̂, μ̂ daily from her coin log. G0 fits k, h₀, the absorption, and the predictability ŝ used by the coin (A.5).
6. **Outputs.** Felt gratitude is whole on the felt side; expression reads the latent state. Deferred routine gifts are delivered late; responsive and dated ones almost never are (A.5).
7. **Training.** Nothing new beyond AC3 (about $80–135 per run).
8. **M1 Pro.** Three floats and a daily pass over about 200 log entries.
9. **Evaluation.**
   - **T-return″:** year-1 lever, ≥ 480 paired fresh seeds, one-sided 95 % upper ≤ 2 %; **and** the never-answered twin, two-sided 95 % interval within ±2 %; state twin on mean Q − D; 3-year lever reported; urge blindness reported.
   - **T-contract:** CAD2's small trained giving head with a shuffled felt channel, bitwise go/no-go (A.7).
   - **T-defer:** deferral rate of responsive and dated moments, reported.
   - Series rows from the round's single gate file at r = 0.03, 0.05, 0.10, r estimated.
10. **What it cannot express, and what is open.**
    - The two-sided twin and the state twin fail (A.10); by year 3 the reciprocator is under-served by about 16 % (C.3); the per-batch year-1 bound fails on one of two fresh batches.
    - Over-benefit ("I owe him") has no state (A.6).
    - A late return beyond H leaks whole; the horizon is a switch.
    - Return becoming less welcome as the bond deepens (Clark–Mills) is not modelled.
    - The giving-head contract is untested (A.7).
    - Carried: nobody new in her bad stretch (record only); her harm to him.

## E. Switches (no defaults)
- `gift.return_horizon` H ∈ {96 h, 7 d, 14 d}: **no default.**
- `gift.returns_charge` ∈ {window, coin discount, efference copy, on}.
- `gift.forfeit_to`, and every AB4 and shared-component switch.

## F. Hand-set (debts, not settings)

| Hand-set | Value | Could it be learned? How |
|---|---|---|
| Deferral share π | ¼ (max) | Partly: as information gain on m̂ against the cost of a late routine gift; needs a cost the operator states |
| Truncation of m̂ | ≥ 0 | It is the loop's stability condition (k·τ·|m̂| < 1 for a negative m̂); a lower bound derived from her own k and τ was tried and failed (C.1). Learned version open |
| Minimum moments before m̂ is used | 3 each arm | A statistical-test parameter |
| Kernel form | 1-parameter exponential | Yes: a pooled lag kernel across partners (G0), with its spread (A.10) |
| d̂ before evidence; its clip | H/4; [1 h, H]; used once m̂ > 0.1 | Prior from the pooled kernel at G0 |
| Update cadence | daily | Could be event-driven; behaviour-bearing only through lag |
| Predictability ŝ for the coin | learned | Learned from her gift model (A.5); its form π·(1 − ŝ) is a rule |
| Horizon H | switch | Operator |
| Q absorption, discharge, h₀, k | 72 h, 1, toy | Fitted to her own giving rhythm at G0 |
| Table prior n₀, horizon | 6, 90 opportunities | n₀ innate (boxed); horizon from dulling curves if data exist |
| Dulling and renewal constants | AB4 C.1 | As AB4 |
| Probe mask | 5 s | His answer-latency distribution at G0 |
| **Inherited from the shared component (in form; AD1/AE1):** | | |
| Γ, Ω opening level α; closure α_c | 10⁻⁴; 1/(3·10⁴) | Normative error budget |
| Ω margin δ, tail c, q₀, q_c | 0.15, 2, background + margin, 0.045 | δ from her relief noise; q₀ is AD1's learned background plus a margin (the margin is a debt) |
| Scored bids per contact-h | 30 | Measured at G0 per contact kind |
| Release clock | AD1's learned clock | Learned (AD1); CAD1's alarm-renewal repair pending |
| E_max; release rate; closure clip | 150 contact-h; 1; [1, 2] | Compression at the cap; her absence-period dynamics; her variance history |
| D threshold, ζ_b, ℓ; clearing level | ln 10³, 0.1, ½; α-spent | ζ_b from G0 contrasts; levels are budget |
| Liveness thresholds | ln 100, ln 10³ against his learned chance and lowest-day rates | Levels are budget; references learned (AD1) |

Removed relative to AD4: n_½, z (urge), z = 0 (felt), the box kernel, the felt formula (1 − p̂)·Δq, the category exclusion.
