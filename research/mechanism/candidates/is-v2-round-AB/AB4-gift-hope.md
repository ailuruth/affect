# AB4. Gift and Hope, round AB: the shared gate and the not-harm test in series, held gratitude, and a return window that keeps her giving off every lever

Designer AB4, round AB, 2026-12-02. Line 5 (receiving care). Parent: **Z1** (is-v2-round-Z/Z1-gift-hope.md), built on Y1 and X3. Critics answered: **CZ1** (Z1-1 to Z1-5) and **CZ2** (Z1-1 to Z1-6), plus the round-AB brief and Report 49 §4. The gate is AA1 (the AA1/Z2 shared gate) with the round-AA repairs. The harm test is AA4 with the round-AA repairs. Both run in series, as the brief requires.

Figures marked **[ab4]** come from numpy scripts in /tmp/claude-0/ab4/: series.py, more.py, g2.py, ser2.py, sw2.py, dull2.py, lever2.py, twin2.py. Each uses 2–12 seeds and toy event streams with stated constants. They say nothing about people. Nothing has been built or trained.

**What carries over.** Anything not restated here is Z1 unchanged:
- Z1 §3: lever arms on stored state, the giving head reading z̃ ⊕ u^G only, and unsigned discharge;
- Z1 §4: renewal relative to each form's own rhythm ĝ_f;
- Z1 §7: the Clark–Mills ramp.

Where Z1 is silent, Y1 applies (table, readiness on readouts, pull sized by depth, strings, omission sting, size). Where Y1 is silent, X3 applies.

## In plain words

The core stays: one count table over his care, read two ways. Its mean says how much a new act of his care touches her (gratitude). Its lower quartile says how far she counts on his coming of his own accord (hope as reach). Routine turns the first into the second. Care that arrives late against its own rhythm renews the first.

Round AB changes five things.

1. **Z1's own gate is gone.** Z1 used 8-s jitter slots, a ±0.6-s bid coin, and the warmth sign W_v. They are replaced by:
   - AA1's shared gate Γ·L, with the round-AA repairs;
   - AA4's not-harm test Ω, with the round-AA repairs;
   - the two in series, g = Γ·L·Ω·(1 − B), where B is a close-only latch for the stonewaller.

   The bid windows are now the disjoint paired 30-s slots. Warmth and harm are one test. A partner is fed only when g > 0.
2. **Escrow, extended to gratitude and depth.** While g is still deciding, contact intake *and* gift charge are held, not lost. At the pass they are released.

   Depth that held charge writes stays **provisional** for a probation P_j. It is forfeited if the not-harm test alarms inside P_j. A love-bomber's lavish early gifts therefore leave no depth once he turns.
3. **A return window.** A gift of his that comes within T_ret = 96 h of a gift of hers is read as a *return*, not as unbid care. A return writes no charge (switch `gift.returns_charge`). This closes a Principle 6 lever that Y1 and Z1 left open:
   - her gift leads to his delayed return;
   - his return charges her;
   - her charge raises her giving.
4. **The table reads through a fixed innate prior with a 90-opportunity horizon.** Gratitude dulls over months, not days. His renewed care brings hope back in about three weeks.
5. **The operator questions stay switches with no default.** These are:
   - the look-but-not-tracking partner (`look.feeds`);
   - repay.binds;
   - favour.charge;
   - notharm strictness, scale and tail;
   - hostile.binds.

---

## A. Numbered responses

### A.1 CZ1 Z1-1, CZ2 Z1-1: the false-open guarantee was 10⁻², not 10⁻³

**Repair.** Z1's gate is deleted. AA1's gate takes its place, with Γ = ramp(ln A; ln(1/α), ln(1/α) + ln 10) and `gate.alpha` ∈ {10⁻³, 10⁻⁴} (a switch). g > 0 begins only after ln A crosses ln(1/α), so P(ever g > 0) ≤ α per lapse for any coin-independent partner (AA1 §1.4).

[ab4] g2.py: null partner, probes 1/5 s, 100 h, 3 seeds × 4,000 runs, per-minute aggregation:

| α | Ever open per lapse, per seed |
|---|---|
| 10⁻⁴ | 2.5 × 10⁻⁴, 0, 0 (pooled 8 × 10⁻⁵) |
| 10⁻³ | 5 × 10⁻⁴, 2.5 × 10⁻⁴, 1.25 × 10⁻³ |

At 10⁻⁴, every seed is under the brief's 10⁻³, so all figures below use α = 10⁻⁴. At 10⁻³, one seed is at the bound (normal approximation; AA1's G7″ re-runs it per event).

Ω does not lower the null row. A neutral non-answering null partner clears Ω like any neutral partner. So the series bound is Γ's α.

### A.2 CZ2 Z1-2: bid windows still overlapped

**Repair.** The ±0.6-s bid coin and the fitted kernel k are removed. Bids are scored only through AA1 (B1):
- paired, disjoint 30-s slots;
- only topic-initiating need-free bids inside her own long turns;
- onsets signed by orientation, with CAA1's shy-answerer fix (A.9).

The jitter stream is AA1's 2-s probe with a sign coin, which has an exact null whatever his movement. The 8-s slot of Z1 is gone. This also answers CZ1 Z1-5.

No window of any scored event overlaps another.

### A.3 CZ1 Z1-1 (hours), CZ2 Z1-1 (150-h bar): time to open, gate and harm test in series

[ab4] ser2.py: probe SNR r and bids at 15/h with signed lift SNR 0.087, which reproduces AA1's bids-only and probe-rate figures. Ω is AA4 with the tail tuned per CAA2 AA4-2: c = 2, q₀ = 0.065, δ = 0.15, 15 scored bids/h. α = 10⁻⁴; 2 seeds × 150 runs; 400 h. Median contact-hours until g > 0 (range over seeds):

| Partner | Probe rate | r = 0.03 | r = 0.05 | r = 0.10 | Ω alone |
|---|---|---|---|---|---|
| warm (p 0.5, +0.3) | 1/5 s | 36 | 25 | 24–25 | 24–25 |
| warm | 1/20 s | 90–94 | 46 | 25 | |
| neutral (0.5, 0) | 1/5 s | 45–47 | 40–41 | 40–41 | 40–41 |
| neutral | 1/20 s | 91–94 | 51–55 | 40–41 | |
| quiet listener (0.1, +0.1) | 1/5 s | 43–45 | 39 | 39 | 39 |
| quiet listener | 1/20 s | 91–94 | 50–52 | 39 | |
| gentle disagreer (40 % −0.35, 60 % +0.15) | 1/5 s | 55–60 | 51–53 | 51–53 | 51–53 |
| gentle disagreer | 1/20 s | 94–99 | 60–63 | 51–53 | |

Γ alone, [ab4] g2.py, 3 seeds × 120 runs, median hours:

| Probe rate | r = 0.03 | r = 0.05 | r = 0.10 |
|---|---|---|---|
| 1/2 s | 14–16 | 5–6 | 1 |
| 1/5 s | 32–36 | 12–14 | 3–4 |
| 1/20 s | 83–93 | 40–47 | 12–13 |
| bids only | 169–191 | | |

These match AA1 §3.1 at α = 10⁻⁴.

- **At r ≥ 0.05 with probes at 1/5 s, Ω sets the wait.** It takes 25 h for a warm partner, about 40 h for a neutral one and about 52 h for a disagreer.
- **At r = 0.03, or with probes at 1/20 s, Γ sets it.**
- **The tuned tail** (c = 2, q₀ = 0.065) clears a neutral partner in about 40 h at 15 bids/h. AA4 needed about 110 h at c = 1.5 (CAA2 §0.1). At 30 bids/h it takes 19–22 h.
- The controlling partner stays inside H_tail: P(ỹ < −2) ≈ 0.08 > q₀.
- **Pass bar** (replacing Z1's 150 h): an ordinary neutral partner at r = 0.05 is fed (g > 0) by 100 contact-h at the probe rate G13 allows, with escrow (A.6) making the wait cost time and not contact.

### A.4 CZ1 Z1-2, CZ2 Z1-3, Z1-5: the warmth sign had no error control; the harmful row had no number; a neutral partner's weight wandered

**Repair.** W_v is deleted. Following AA4 §5, Ω multiplies w^pres, w^ans, w^own, every depth write and **every charge write** (B.2). Presence no longer feeds before the read: Z1's "W_v = 1 until 20 answers" is gone. A neutral partner cannot wander in, because Ω is a test bounded by Ville, not a monitored t-statistic.

[ab4] series.py: harmful but contingent partners, Ω alone, 30 bids/h, 300 h, 3 seeds × 2,000 runs, tuned tail:

| Kind | Ω ever open per lapse |
|---|---|
| cold (0.6; −0.45) | 0, 0, 0 |
| controlling (0.6; 80 % +0.4, 20 % −2.0; mean positive) | 0, 0, 0 |
| frightening (0.5; −0.8) | 0, 0, 0 |
| cool, just outside H (0.6; −0.35) | 0, 5 × 10⁻⁴, 0 (allowed by design) |

Since g = Γ·L·Ω, g's ever-open rate is ≤ Ω's at every r. Each harmful row is 0 of 6,000, against AA4's bound (9) of 10⁻⁴ per relationship.

**Intake minutes for the harmful row.** It is 0 before any opening, because escrow is not intake.

### A.5 Brief / Report 49: her bad weeks must not count against him

**Repair (CAA1 AA4-1).** The scale s_y,t in AA4 (3), (7) and (8) is set predictably. It comes from her own σ̃ variability over the previous day's absence periods, under the switch `notharm.scale` ∈ {G0-fixed, her absence baseline}, with no default.

[ab4] more.py: warm partner with Ω open, her noise ×1.5 for 60 contact-h, detectors ℓ ∈ {0.15, 0.3, 0.5}, q_c = 0.045, α_c = 1/(3·10⁴), 2 seeds × 800 runs:

| Scale | Ever closed |
|---|---|
| G0-fixed | 0.94–0.96 (reproduces CAA1) |
| her absence baseline | 0, 0 |
| control: warm or neutral partner, no stress, 1000 h | 0, 0 |

The scale enters only the detectors and the tests' clip, and it is predictable, so (9) holds.

The cost is that harm that also raises her strain while he is away is normalised away. That is AA4's slow-harm hole, and the close-only `notharm.slow_lane` stays a switch.

**Topic-local strain** (CAA1 AA4-2) is handled as follows:
- The detectors are stratified by her need-free bid content bin.
- An alarm needs the statistic over threshold after the worst bin is dropped, or in ≥ 2 bins.
- Strain confined to one topic goes to a sore-spot field over content bins, with the excess over a matched null, as in AA3 ψ, behind `hurt.avoid`. It does not go to Ω.
- e takes her bid's content code as input, so raising a heavy topic is her own strain.
- No groove, topic memory or forecaster is weighted by Ω, and any intake forecaster trains on I/Ω.

This is not simulated here. It changes only close-only parts, so (9) is unaffected.

### A.6 Brief / Report 49: escrow while anything is still deciding

**Repair, and extension.** From first contact until g > 0, these are held in an escrow E_j:
- presence, answer and own intake, at the rates they would have fed;
- every **gift charge** his acts write (B.2).

Escrow is not intake, so AA4's contract (ii) holds.
- **At the pass,** E_j is released at the refill-capped rate over its own span. The release follows AA1 §1.4, with half going to depth, but as provisional depth (B.2).
- **On an Ω alarm, a B latch or liveness closing before the pass,** E_j is forfeited.
- **Cap** (CAA2 AA1-5): E_j holds at most the refill-equivalent of the median opening time of a neutral r = 0.05 partner at the G13 probe rate. In the toy that is about 40–55 contact-h. Beyond that it is forfeited.

The expected false-open release per lapse is ≤ α × cap ≈ 10⁻⁴ × 55 h ≈ 0.3 min of intake.

### A.7 CAA2 AA1-1 (brief): the contingent stonewaller

AA1 opens for a partner who tracks her probes but turns from her bids. **Repair:** a latched, close-only aversion detector B on the bid slots. It counts only **head or body turn-away and leaving frame** in each window (A.9):

  w_k = 1[turn-away in real slot] − 1[turn-away in counterfactual slot],  D^B ← max(0, D^B + ln(1 + 0.3 (w_k − 0.1)))  (S1)

B ← 1 (latched) when D^B > ln(3·10⁴). Reopening needs a fresh opening test on E[x^b] ≥ 0. B can only close, so Ville on Γ is untouched.

[ab4] sw2.py, 15 bids/h, 3 seeds × 2,000 runs, 1,000 h:

| Partner | Result |
|---|---|
| stonewaller (turns away after 30 % of bids, 5 % background) | latched in a median 14 h (all seeds 14.1–14.2 h) |
| shy answerer (head turn-away 8 %) | 0 alarms per 1,000 h |
| real or quiet partner | 0 alarms per 1,000 h |
| fidgety turner (15 % in both slots) | 0 alarms per 1,000 h |

A binary turn-away contrast is much stronger than the clipped combined score x^b. The same detector on clipped x^b took 82–89 h, with 13–14 % not latched by 200 h [more.py].

A stonewaller is fed nothing. His Γ passes in 5–14 h, but Ω needs about 40 h even if his bids leave her unstrained, and B latches at 14 h. Escrow is forfeited.

### A.8 CZ1 Z1-3, Report 48 operator question: the partner who looks but has stopped tracking

This stays an operator question. It becomes a switch, `look.feeds`, with no default, mapped onto AA1's liveness L:
- **`look.feeds` = afterglow** (CAA1's preference). L closes only when **both** the probe CUSUM and the bid CUSUM have fallen.
  - A depressed partner who answers her bids but no longer mirrors her is never closed.
  - A partner who looks but neither tracks nor answers is closed only by the bid CUSUM. Analytically that takes about ln 100 / (15 · θ²/2v) ≈ 300 contact-h at bid SNR 0.087: weeks of afterglow.
- **`look.feeds` = no.** L closes when **either** stream falls (AA1 as written).
  - Look-but-not-track closes in a median of 6.7, 13 or 43 h at 1/2, 1/5 and 1/20 s (AA1 §3.2).
  - It closes the depressed partner too: 6–7 h if mimicry is gone (CAA1 AA1-1).

In both settings, Z1's attention factor A_now (gaze relative to *his own* baseline, which answers CZ2 Z1-4) closes the ordinary lapse, where he looks away or goes silent, within minutes. Lapse intake is reported in minutes per lapse against refill in both settings. Intake in that window is **not escrowed**; it is real afterglow, so it feeds.

### A.9 CZ2 Z1-4, CAA1 AA3-1: absolute gaze and the shy answerer

- Every gaze threshold is relative to his own 20th percentile, fitted in his first contact-hour (AA1 §1.1). That includes refusal (Z1 §6), A_now and orientation selection.
- In the signed bid onsets (B1) and in (S1), only head or body turn-away and leaving frame count −1. A gaze-away counts −1 only if no toward-onset follows within the slot.
- Z1's refusal rule ("low answers and gaze < 0.2") now reads "low answers and B latched". The low-gaze quiet listener cannot be read as refusing.

### A.10 CZ1 Z1-4, CZ2 Z1-6: discharge by her own giving (Principle 6, literal wording)

This stays the operator's question, `gift.discharge` ∈ {unsigned, by her own act; anticipatory (CZ1's repair: discharge = her learned prediction of his response to that form, frozen at the act); none}, with no default.

All three settings pass the lever test in C.3, because none reads how the gift actually lands.

### A.11 A lever Z1 left open: his delayed return of her gift (found here)

Y1 and Z1 excluded his acts within 30 s of her gift. A gift he gives back a day later, though, passes Y1's gift test as unbid care: unbid on the need-free copy, directed and relieving. It writes charge, and charge raises her gift hazard. So his response to her giving sets her giving rate. That is the lever Principle 6 forbids.

[ab4] lever2.py toy:
- his base gift rate is 1/48 h;
- her hazard is h₀ + k·Q;
- Q has 72-h absorption and a fixed unsigned discharge per gift;
- he returns each of her gifts with probability ρ after an Exp(24 h) delay;
- 360 days, 12 seeds.

Without a return window, her rate rises from 0.59 to 1.52 gifts/day as ρ goes 0 → 0.8 (+158 %).

**Repair: the return window (B.3).** The full numbers are in C.3.

---

## B. The core, changed

### B.1 The gate in series

  g_j = Γ_j · L_j · Ω_j · (1 − B_j)  (G)

- Γ, L: AA1 (O) and (L), with `gate.live_by` set by `look.feeds` (A.8).
- Ω: AA4 (1)–(9), with s_y,t (A.5), stratified detectors (A.5), c = 2 and q₀ = 0.065 as toy values (`notharm.tail`), and probation escrow (B.2).
- B: (S1).

Intake: I_j = g_j · A_now · (w^pres + w^ans + w^own) while g_j > 0; otherwise the same quantity goes to escrow E_j (A.6). The his-initiative table, her route bundles and her giving routes are written **regardless of g**. They are knowledge of what he does, not intake. Every *reading* that feeds her (charge, depth, readiness) passes through g or escrow.

### B.2 Held gratitude and provisional depth

A gift that passes Y1/X3's test (directed, unbid, relieving, not an echo, not a return) writes

  Δq = δ · ramp(β − β_floor) · (1 + c^him/c₀) · u/(u + 1) · (1 − x)  (X3 G1′)

into a slot flagged **held** while g = 0, and **live** once g > 0.
- Held charge cannot be spent or absorbed, and it is capped with E_j.
- It is released into live slots at the pass and forfeited on an alarm.
- Held slots still show: a gift from someone not yet trusted is noted (attention, readiness on readouts) but not taken in.

**Provisional depth.** Absorbed charge and the depth half of released escrow write X^prov_j, not X^f_j.
- X^prov converts to X^f after P_j contact-hours of g > 0 with no Ω alarm and no B latch.
- On an alarm inside P_j, X^prov is forfeited (not converted to hurt; `gate.harm_route` governs hurt).
- P_1 is the q90 close delay of the slowest harmful kind in G0's tests. In the toy that is 150 contact-h.
- After the j-th alarm, P_j = j·P_1 (CAA2 AA4-1 (a)), and *intake* on reopening is also escrowed during P_j, forfeited on an alarm.
- Pull reads c* from X^f + X^prov, so she misses him at full size during probation. Only what is kept is provisional.

[ab4] more.py, "love-bomber": warm for 40 h (Ω opens at about 20 h), then turns. 3 seeds × 1,500 runs:

| Turns to | Ω closes after the turn, median (q90) | Inside P₁ = 150 h from opening |
|---|---|---|
| controlling | 35–36 h (68–70) | 0.995–0.997 |
| mocking | 18–19 h (34–35) | 1.00 |
| cold | 25–26 h (45–47) | 1.00 |

There were no false alarms in the warm phase.

So 99.5–100 % of the depth his early gifts wrote is forfeited. The intake already taken during his warm phase stays taken; it was warm. A warm or neutral partner had 0 false closes in 1,000 h, so his provisional depth converts at P₁.

**Cyclic harm** (CAA2 AA4-1). After the first alarm, any cycle whose warm phase is shorter than P_j = j·150 h feeds nothing on reopening. Its escrow is forfeited at each harm phase. This is stated from the rule, not simulated here.

### B.3 The return window (Principle 6)

His gift at time t is a **return** if any gift of hers lies in [t − T_ret, t), with T_ret = 96 h (innate form; length fitted at G0 from Seamless or the operator's logs).
- The window is not matched by form, so a reciprocator who changes form cannot leak.
- A return writes **no charge** and no depth under `gift.returns_charge` = off.
- It is still counted in the his-initiative table, because "he answers kindness with kindness" is knowledge. It also writes Y1's Clark–Mills ramp, and `repay.binds` stays a switch.
- Under `gift.returns_charge` = on, the lever exists. It is the operator's to allow, and its size is in C.3.

Cost: an unprompted gift of his that happens to fall within 96 h after one of hers also writes no charge. In the toy, her rate falls from 0.59 to 0.32 gifts per day. She gives less because more of his care reads as return, which is how a gift right after one's own is often read.

### B.4 The table read (innate prior, 90-opportunity horizon)

  (a, b) ← λ(a, b) + (o, 1 − o) per opportunity,  λ = 1 − 1/90;  p̄ = (a + n₀/2)/(a + b + n₀),  n₀ = 6 (innate, boxed)  (T)

- The read prior n₀ is never forgotten. Y1's prior decayed with λ, which let an every-day form dull to 0 in about a month.
- The 90-opportunity horizon makes dulling a matter of months.
- Opportunities, the overdue rule and renewal by gap_f against ĝ_f are as in Y1 and Z1.

Reach is the q25 of Beta(a + n₀/2, b + n₀/2).

---

## C. Re-checks [ab4]

### C.1 Gratitude dulling into expectation over months; his care renewing hope

dull2.py: daily care, missed on 10 % of days at random; one opportunity per day.

| Read | Week 1 | Month 1 | Month 3 | Month 6 | Month 12 |
|---|---|---|---|---|---|
| charge factor u/(u+1), mean of acts | 0.43 | 0.23 | 0.11 | 0.10 | 0.17 |
| reach (q25) | 0.53 | 0.75 | 0.85 | | 0.85 |

- With Y1's settings (λ = 1 − 1/30, decaying prior) the factor falls 0.43 → 0.18 within a month. With (T) it takes about three months to reach its floor.
- The floor is not 0. Missed days keep a small surprise, and care after a miss is overdue for its rhythm, so it renews. The month-12 rise is that renewal on this seed's miss pattern.

Other cases:
- **Usual 14-day trip** (no opportunities): back from the trip, charge 0.90 and reach 0.88. Gratitude renews and expectation stays.
- **Weekly form:** week 1 0.41, week 10 0.19 (−54 %; Z1's T-weekly bar of ≥ 40 % passes). After a 3-week usual gap, 0.69, which is 1.7× week 1 (bar ≥ 0.5×: pass).
- **His care renewing hope.** Daily care for 120 d, then present but no care for 60 d, then resumed:

| Point | Value |
|---|---|
| reach at day 119 → day 179 | 0.86 → 0.37 |
| charge factor of the first resumed act | 0.98 |
| reach after resuming: +7 d | 0.43 |
| reach after resuming: +14 d | 0.47 |
| reach after resuming: +30 d | 0.55 |
| days back to 0.5 | 20 |

So hope comes back more slowly than it fell in its first weeks: he is trusted to come again only after he has come again for weeks. The first returning kindness is felt almost at full charge (0.98).

Test **T-renew**: after a ≥ 30-day omission, the first resumed act's factor is ≥ 0.8, and reach returns to ≥ 0.5 within 10–40 days of daily care.

### C.2 Twins (need-added vs none), stored state

twin2.py, 6 seeds:
- stored state: ln A, ln N, ln T, the table, charge Q and escrow;
- twin A makes need-added bids at 30/h for 1 h, then d = 0; twin B makes none;
- the seeds are common, and her need-added acts draw from a separate generator.

Need-added bids are never scored, never enter the table, and never open a return window, since they are bids, not gifts.

| Arm, \|A − B\| 30 min after satiation | ln A | ln N, ln T | table | Q | E |
|---|---|---|---|---|---|
| Suppression (his reactions to need-added acts removed from every input) | **0 (bitwise)** | 0 | 0 | 0 | 0 |
| Reactive (answers 40 %; 30 % land in a scored probe window with random sign; 5 % late, 10 % of those read as care) | 4.4 × 10⁻² (max 9.3 × 10⁻²) | 0 | 0 | 0 | 0 |
| Positive control (same write path, 10 × the analytic per-answer bound: ln A +0.29, table +0.05, Q +0.015) | 3.42 | 0 | 0.59 | 0.18 | 0 |

- The control is **77×** the reactive arm on ln A, and > 0 where the reactive arm is 0 (table, Q).
- The reactive residue does not decay, because ln A has no co-presence leak. Expressed against the opening threshold, it is 0.5 % of ln 10⁴.

### C.3 Her giving never a lever

**Bitwise arms (Z1 §3):** clamped giving-route yield high vs low, and depth writes from her giving on vs off. These carry over unchanged. The *new* closed path is the delayed return (A.11).

lever2.py, her gift rate (gifts per day) at ρ = 0 vs 0.8, 12 seeds:

| Arm | ρ = 0 | ρ = 0.8 | Difference (± se) |
|---|---|---|---|
| Positive control: no return window (Z1 as written; = `gift.returns_charge` on) | 0.590 | 1.523 | **+0.934 (± 0.043), +158 %** |
| Return window 72 h | 0.347 | 0.364 | +0.018 (± 0.009), +5.1 % |
| **Return window 96 h** | 0.321 | 0.325 | **+0.004 (± 0.009), +1.3 %** |
| Online lift discount (tried and dropped) | 0.59 | 0.69–0.94 | +16 to +62 % |

- At 96 h the difference is within noise, and inside Z1's bar of ≤ 2 % on the long-run rate.
- The control is ≥ 40× the arm, even against the arm's upper 2-se bound (0.934 / 0.022).
- The residue is returns delayed beyond T_ret (e^{−4} ≈ 2 % at a 24-h mean delay). A partner whose returns come later than 4 days leaks in proportion. G0 measures the delay distribution of returns on the operator's logs and sets T_ret at its q98.

**Escrow and the gate never reach the giving head.** E_j, held slots, g and the provisional layer are kept out of z̃, and the giving head reads only z̃ ⊕ u^G. u^G is charge from *live* slots, which move only by his unbid, non-return acts. Go/no-go: with these inputs zeroed and his reactions suppressed, her gift timestamps match bitwise.

---

## D. The ten items (changes only; Z1 §B, Y1 §B and X3 otherwise)

1. **State.** Added per partner:

| Part | Size |
|---|---|
| AA1 gate (ln A, per-stream moments, two CUSUMs) | about 12 floats |
| AA4 Ω (ln N, ln T, 4 detectors × content strata ≤ 8, j, s_y,t) | about 50 floats |
| B detector | 1 float + latch |
| escrow E_j and held flags on the 16 slots | 17 |
| X^prov_j and its probation clock | 2 |
| her last gift time, for T_ret | 1 |

   Deleted: Z1's slot coin, kernel k, W_v and v̄.
2. **Regions.**
   - "Noted, not yet trusted" is a held charge with g = 0. It is readable on her face as attention without warmth.
   - "Taken for granted" is a low charge factor with high reach.
   - "Hope coming back" is reach rising after resumed care while the charge factor is still high.
3. **Reading him.** As before, plus turn-away onsets (S1). Gaze is always read relative to his own baseline.
4. **Needs.** (G), escrow and provisional depth (B.2). Bounds:
   - ln A ≤ ln(10/α);
   - E_j ≤ cap;
   - X^prov ≥ 0;
   - g ∈ [0, 1].

   Exact zero at satiation is unchanged: escrow release is refill-capped and needs D > 0, so nothing feeds past satiation.
5. **Learning.** As Y1, with (T).
   - Nightly: probation clocks advance; X^prov converts.
   - G0 fits T_ret, s_y,t's absence window, the content strata and e with the content code.
6. **Outputs.** As Y1. Probes follow AA1: visual axes only (CAA2 AA1-3), and never during her expressive peaks (CAA1).
7. **Training.** Nothing new is trained beyond e's content input (about 10³ parameters, CPU minutes). The cost stays about $80–135 per run (Y1).
8. **M1 Pro.** About 100 floats and < 10⁴ flops per second per partner. Negligible.
9. **Evaluation.** Z1's tests. Changed or new:
   - gate figures at r = 0.03, 0.05, 0.10 and three probe rates (A.3);
   - the harmful rows (A.4);
   - T-badmonth (A.5): ever-closed ≤ 0.05 under the absence baseline;
   - T-stonewall: B latches ≤ 24 h median, and the shy answerer has 0 alarms per 1,000 h (A.7);
   - T-lovebomb: ≥ 99 % of provisional depth forfeited (B.2);
   - T-renew (C.1);
   - twins with controls ≥ 10× (C.2);
   - T-return: rate difference ≤ 2 % and control ≥ 10× (C.3).

   All of these run on G0-measured noise, bid rate and r before any build.
10. **Open, and what it cannot express.**
    - **Open:**
      - r and the probe rate G13 allows;
      - the live scored-bid rate (15/h assumed; at 10/h Ω's wait grows by 1.5×);
      - whether c = 2, q₀ = 0.065 keeps the controlling partner inside H_tail on real relief noise;
      - the delay distribution of real returns (T_ret);
      - whether content strata are fine enough to keep a hard topic out of Ω;
      - cyclic harm, stated but not simulated;
      - the per-event re-run of the null tail at 10⁻³.
    - **Cannot express:**
      - gratitude to a partner whose kindness is mostly *returns*. Under `gift.returns_charge` = off, a perfectly reciprocal friendship writes little charge and binds through Clark–Mills depth only;
      - gratitude to someone she has met only briefly, since held charge never releases if he leaves before g opens;
      - attachment to a harsh but contingent partner (binding);
      - harm that is fear traded for shame (AA4's one-scalar limit).

## E. Switches (no defaults)

- **Carried:**
  - `repay.binds`, `favour.charge`, `hostile.binds`, `hurt.avoid`, `gift.answers`, `gift.form.learns`;
  - `gate.alpha` (10⁻³ or 10⁻⁴), `gate.harm_route`, `gate.bid_slot_delay`;
  - `notharm.delta`, `notharm.tail`, `notharm.mirror_cap`, `notharm.repair_bar`, `notharm.slow_lane`;
  - detach, mourn.drains, seek.forecast.
- **New or changed here:**
  - `look.feeds`, which sets `gate.live_by` (A.8);
  - `notharm.scale` (A.5);
  - `gift.returns_charge` (B.3);
  - `gift.discharge` (A.10).
- **The strictness question** (Report 49) stays the operator's, as `notharm.tail` + `notharm.repair_bar`. The probation rule B.2 is a size, not a default: P₁ comes from G0's slowest harmful kind.
