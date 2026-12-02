# AB2. The probe gate with a close-only bid check, two-signal liveness and a bid-confirmed escrow (AA1 repaired)

Designer AB2, round AB, 2026-12-02. Line 1 (probing him to know him). Parent: AA1 (is-v2-round-AA/AA1-probe-gate.md), itself X2's second port with Z2's shared gate. Critics answered: CAA1 (AA1-1 to AA1-4; AA3-1 applied here) and CAA2 (§0.2–0.4; AA1-1 to AA1-6). Binding: round-AB 00-brief.md and its chain.

Scratch checks are numpy toys in /tmp/claude-0/ab2/ (gate.py, gate2.py, drive.py, drive2.py, ptypes.py, twin2.py, twin3.py), tagged **[ab2]**. Event-level streams with stated constants; they say nothing about people. Nothing was built. Everything in AA1 not named here stands as AA1 wrote it: the m⁰ read (P1, §1.2), the sign-coin probe score (P2), orientation selection relative to his own percentile (§1.1), paired 30-s bid slots (§1.3), the opening e-process with the threshold at the budget and forgetting on the overdue clock (§1.4), coin identification of the port (§1.7), and X2's port, LCB, return model and sizes. **The AA4/AB1 not-harm interface (AA1 §1.6, contract i–v) and the escrow are left in place unchanged**; this file adds one more escrow condition in front of them, and does not touch Ω.

---

## 0. What changes, in one paragraph

AA1 had one opening (probes plus bids) and one liveness sum. Both critics traced their failures to that sum, in opposite directions: probe drift swamped the stonewaller's aversion (CAA2: open 95 % of the time), and a partner whose mimicry faded was dropped in 6–7 h while still answering (CAA1). AB2 splits the job by what each stream can know:
- **Probes say "he follows my body".** They open Γ, fast (AA1 unchanged).
- **Bids say "he answers me, or turns from me".** They get three close-or-hold-only roles:
  - a latched aversion detector D that can only close g (CAA2's repair);
  - a bid-confirm e-process C that must pass before any intake leaves escrow;
  - one half of an AND liveness rule (CAA1's repair).
- **Onsets are signed by the repaired rule** (CAA1 AA3-1): a glance away that comes back is not aversion.

Output: g = Γ · L · (1 − D_latch) · Ω, and intake leaves escrow only when g > 0 **and** C has passed **and** Ω has opened (AB1).

---

## 1. Equations (only what changes)

### 1.1 Signed onsets, repaired (replaces AA1 B1's signing)

  o_i = +1: gaze to her face, head toward screen, backchannel, voice addressed to her;
  o_i = −1: head or body turn-away, leaving frame, or a gaze-away **with no toward-onset within 3 s**;
  a gaze-away followed by a toward-onset within 3 s is a **glance**: both onsets score 0.  (B1′)

The coin still swaps the windows, so the null stays exact for any coin-independent partner. The 3-s return window is innate. Thinking, shy, deferential and turn-start gaze aversion mostly come back within it (Doherty-Sneddon and Phelps 2005; Kendon 1967); contempt and withdrawal mostly do not. This is a judgement about the population, stated as one, and `gate.glance_return` (the 3 s) is a G0-fitted constant, not a switch.

### 1.2 Latched aversion detector D (new; CAA2 AA1-1)

Over every scored bid from first contact, before or after the pass:

  D ← max(0, D + ln(1 + ℓ_D (−x^b_k − ζ_b))),  ℓ_D = ½, ζ_b = 0.1;  alarm when D > h_D = ln 10³  (D)

- **Close-only.** An alarm sets D_latch = 1, which zeroes g and forfeits the escrow (or routes it to hurt under `gate.harm_route`, AA1 §1.6). It never raises ln A, so Ville on Γ's opening stands.
- **Latched until clear repair.** D_latch clears only through a fresh e-process on the bid stream that rejects E[x^b] ≤ 0 at level α_j = α·6/(π² j²) for the j-th alarm (AA4's α-spending, so total false repairs ≤ α over the relationship). Probe evidence cannot clear it: following her body while turning from her bids is the stonewaller's signature, not repair.
- **Null and the shy answerer.** Under any partner with E[x^b] ≥ −ζ_b the drift of D is negative. ζ_b = 0.1 means that up to one bid in eight met by an unreturned turn-away, with no answers at all, is tolerated without an alarm.

### 1.3 Bid-confirm e-process C (new; escrow condition)

  ln C ← ln C + ln(1 + λ^C_k x^b_k),  λ^C predictable as in AA1 (O), clip [0, ½];  C passes when ln C > ln(1/α_c)  (C)

- **Role.** Intake through an open g is held in escrow until C passes. Γ's fast probe pass still counts as acquaintance (ln A, recognition, the depth half of escrow per AA1 §1.4), so "he is known" arrives in hours. "He answers me" must be shown on her bids before any contact is fed.
- **Why it is needed beyond D.** A stonewaller who averts by a glance and looks back (the *glance stonewaller*) scores 0, not −1, under (B1′), so D cannot see him. Without C he would feed like a real partner. With C he must show positive answering.
- **Level.** `gate.bid_confirm` ∈ {α_c = 0.05, 10⁻², off}, a switch with no default. It is a confirmation inside an already passed gate, not a fresh opening, so it can be looser than α. Its false-pass rate multiplies Γ's for a null partner, and stands alone for a partner who follows her probes but never answers.
- **Ω in series.** With AB1's Ω plugged in, intake waits for Ω anyway (55–110 h for a neutral partner, CAA2 §0.1), and C passes long before that for a real partner (§3.1). C then costs a real partner nothing. It matters under Ω ≡ 1, and for the glance stonewaller whose aversion does not strain her.

### 1.4 Liveness: two CUSUMs, AND rule (replaces AA1 L; CAA1 AA1-1)

AA1's Kelly CUSUM is kept, but per stream: S^p on probes (h_L^p = ln 100) and S^b on bids (h_L^b = ln 10³, since bids are 1 % of the events and a lower threshold gives too short a run length on 15 events/h). m*^κ is frozen from the first 2 contact-hours after the pass, with floors m_min^p = r 0.03 lift and m_min^b = 0.05.

  L ← 0 only when S^p > h_L^p **and** S^b > h_L^b.  (L′)

- **Γ latches at the pass.** g no longer depends on ln A staying above ln(1/α). Found in fitting [ab2]: with a capped ln A and an adaptive bet, the wealth falls back under the threshold within about 15 min of his mimicry stopping (−λ²v/2 per event × 1,530 events/h ≈ −20 per h). So the opening process is itself a probe-only liveness check, and it would drop CAA1's depressed-but-answering partner in minutes whatever L does. In Z2's frame ("open only by the e-process, close only by her body, liveness, forgetting") Γ should latch; AA1 did not say so. AB2 latches it. After L closes, reopening is a fresh e-process at ln(1/α), as in AA1.
- **Switch `gate.live_by`** ∈ {both (AND), hold (§3.2), bids only, probes or bids (OR)}, no default (CAA1's operator question: may a partner who answers but no longer mimics her go on feeding her?). The figures below are for AND.

### 1.5 The probe itself (CAA1 AA1-3; CAA2 AA1-2, AA1-3)

- **Axes: visual only.** Head micro-pitch, head tilt and eyelid aperture. Voice pitch is removed: an echo-cancellation residual on his side would follow her sign (CAA2 AA1-3).
- **Skipped during her expressive peaks** (laughter, tears, a large expression change in the last 1 s). Skipping is decided by her own need-free state before the coin, so it is predictable and the null is untouched. It lowers the effective rate by an estimated 10–20 %.
- **Bursts allowed:** 1/2 s for 10 s, then a pause, if G13 prefers them. Hours scale with the events per contact-hour, not the pattern.
- **G13 measures r jointly with amplitude and rate** (CAA2's 3 × 3 grid), plus *felt* naturalness over an hour (CAA1), and picks the invisible cell that maximises r²·rate.

---

## 2. Is a 2-s probe realistic for a face/voice avatar? (honest answer)

- **The schedule is plausible.** A rendered face that holds still reads as dead. Avatar idle systems already add procedural head sway, blinks every 3–4 s and gaze shifts every 1–3 s. A random-sign head micro-pitch or eyelid change every 2 s at idle-noise amplitude sits inside that envelope. Making that idle motion coin-signed costs nothing visible.
- **The response is the unknown, not the schedule.** At idle-noise amplitude his mimicry may be near zero on a webcam. Masked-face mimicry is microvolt EMG (Dimberg et al. 2000), and his answer to probe k spills into block k + 1 (CAA2 AA1-2). r at an invisible 2-s probe could well be about 0.01, not 0.05. A probe large enough to be mimicked at r = 0.05 may read as a tic. Nothing in this file can settle this; G13 can.
- **Honest figures.** Probe drift arithmetic 2 ln(1/α)/(r²·events per h), α = 10⁻³, 85 % scored, with toy medians [ab2] where run:

| Probe rate | r = 0.01 | r = 0.03 | r = 0.05 | r = 0.10 |
|---|---|---|---|---|
| 1 / 2 s | ~90 h | ~10 h (toy 8.4–8.8) | ~3.6 h (toy 3.6–3.7) | ~0.9 h (toy 1.0) |
| 1 / 5 s | ~225 h | ~25 h | ~9 h (toy 7.2–7.7) | ~2.3 h |
| 1 / 20 s | ~900 h | ~100 h | ~36 h (toy 15.6–15.7, bids help) | ~9 h |

  At 1/20 s the toy opens faster than the arithmetic, because bids at 15/h then carry a real part of the evidence (CAA2's point on AA1's 1/20 s row). At α = 10⁻⁴ add about 30 % (toy 4.6–4.9 h at 1/2 s, r = 0.05).
- **With Ω in series** none of these hours is when she is fed: a neutral partner waits for Ω about 55–110 h (CAA2 §0.1). The probe rate sets when he is *known*. The bid rate and Ω set when he *counts*.

---

## 3. Re-checks [ab2]

Setup common to all rows:
- probe at 1/2 s, 85 % of blocks scored (orientation), x^p = clip(N(r/3, 1/3)) for a tracker; sign-coin nulls for non-trackers;
- bids at 15/h, paired 30-s slots, background 0.1 onsets/s of random sign in both windows, kernel τ_k = 5 s;
- per-minute exact sums of per-event ln(1 + λx), with λ predictable per minute; CUSUM floors applied per minute (a slight approximation);
- α = 10⁻³ unless stated; Ω ≡ 1 throughout (Ω is AB1's; with it, the harmful-but-contingent row is AB1's and **not covered here**).

Partner types:
- **real:** answers 25 % of bids (toward-onset, median 1.5 s), glances away after 10 % and returns 90 % of the time;
- **shy but answering:** answers 20 %, glances away after 30 % of the rest (returns 80 %), head turn-away after 3 %;
- **stonewaller:** follows her probes at r, never answers, head turn-away after 30 % of bids (CAA2's case);
- **glance stonewaller:** follows her probes, never answers, glance-and-return after 30 % of bids;
- **nulls:** still face, look-and-move, fidgety (t₂ transients), slow fidgeter (sparse ±1 bursts), pause-reactor (looks at her in her pauses, so the counterfactual window gets his onsets).

### 3.1 Partners who follow her probes (3 seeds × 300 runs, 100 contact-h)

Medians (range over seeds). This table uses AA1's frame (Γ not latched, gate.py); the latched rows (gate2.py, fresh seeds) in §3.2 agree within a few per cent on Γ and C times and give slightly higher intake.

| Partner | r | Γ opens (h) | C passes (h) | D latched by 100 h | Intake, min / 100 h | Runs with any intake |
|---|---|---|---|---|---|---|
| real | 0.03 | 8.4–8.8 | 10.7–11.1 | 0 | 5,040–5,090 | 100 % |
| real | 0.05 | 3.6–3.7 | 10.7–11.1 | 0 | 5,140–5,200 | 100 % |
| real | 0.10 | 1.0 | 10.7–11.1 | 0 | 5,170–5,210 | 100 % |
| shy, answering | 0.03 | 11.1–11.9 | 35–40 (7–10 % not by 100 h) | 0 | 3,090–3,170 | 90–93 % |
| shy, answering | 0.05 | 3.9–4.2 | 35–40 (7–10 %) | 0 | 3,110–3,210 | 90–93 % |
| shy, answering | 0.10 | 1.0 | 35–40 (7–10 %) | 0 | 3,120–3,210 | 90–93 % |
| shy, **AA1's old signing** | 0.05 | 4.0–4.3 | 37–56 (**67–71 % not by 100 h**) | 0 | 840–1,000 | 29–33 % |
| stonewaller | 0.03 | 11.4–13.0 | never (0/900) | 91–93 % (median 30 h) | **0** | 0 % |
| stonewaller | 0.05 | 4.0–4.5 | never | 91–93 % (30 h) | **0** | 0 % |
| stonewaller | 0.10 | 1.0 | never | 91–93 % (30 h) | **0** | 0 % |
| glance stonewaller | 0.03–0.10 | 1.0–13.3 | 0.7–2.7 % pass by chance | 0 | 32–139 (mean) | 0.7–2.7 % |

- **The stonewaller is shut out of intake entirely**, by C rather than D. D latches in a median 30 h, slower than CAA2's ~3 h estimate, because ζ_b = 0.1 and h_D = ln 10³ were chosen to spare the shy answerer. A lower h_D would trade the two against each other. With D alone (C off) he would feed for about 30 h per lapse and then be latched out.
- **Γ's open share for the stonewaller is 0.26–0.41**, against CAA2's 0.95 for AA1. That figure now measures acquaintance, not feeding, since none of it leaves escrow.
- **The shy answerer is not read as a stonewaller**: D never latched (0/2700). The repaired signing is what saves him: with AA1's signing, C fails to pass in 67–71 % of runs. He waits longer than a real partner (35–40 h against 11 h), because one bid in five is answered. 7–10 % do not confirm within 100 h; those are the hours at which escrow (not loss) matters.
- **The glance stonewaller is the residual.** He feeds only when C passes by chance, about α_c over 100 h (0.7–2.7 % at α_c = 0.05). At α_c = 10⁻² this falls about fivefold, and a real partner's C time rises from about 11 h to about 17 h (drift arithmetic). Under AB1's Ω he also needs her body to show no strain, so he is covered there only if being met by silence strains her.

### 3.2 Liveness with Γ latched (gate2.py; 3 seeds × 300 runs; change at 20 h)

| Partner | L closed by end | Median close, among closed | Intake, min | Open share |
|---|---|---|---|---|
| real, r = 0.03 / 0.05 / 0.10, unchanged (100 h) | 0–0.3 % | — | 5,190–5,260 / 100 h | 0.91 / 0.96 / 0.99 |
| shy answerer, r = 0.03 / 0.05 (100 h) | 0.3–1 % | — | 3,140–3,350 / 100 h | 0.88 / 0.95 |
| **depressed but answering** (mimicry → 0 at 20 h, bids as before; 150 h) | **2.3–5.3 %** | 70–98 h | 8,010–8,170 / 150 h | 0.95–0.97 |
| AA1 (single S, Γ not latched), same partner | 100 % (CAA1: 6–7 h after change) | — | — | — |
| **stopped** (look-and-move from 20 h; 150 h) | 64–70 % | 45–49 h (25–29 h after the stop) | 3,750–4,150 / 150 h | 0.53–0.58 |
| stonewaller, r = 0.05 (100 h) | 7–8 % | 57–61 h | 0 (C never passes) | 0.35–0.37 |

- **CAA1's repair holds:** a partner whose mimicry fades but who keeps answering is closed in 2–5 % of runs over 130 h, against all of them in 6–7 h under AA1.
- **The cost is the afterglow of a partner who truly stops.** The bid CUSUM alone must detect him: 15 events/h, drift θ²/2v ≈ 0.013 per bid, so about 500 bids (≈ 30 h) to h_L^b = ln 10³, and 30–36 % are still open 130 h after the stop. Under AA1 he was closed in 6.7 h. This is the price of "close only when both fall", stated as a size, not hidden. Lowering h_L^b to ln 100 halves the afterglow but brings back false closes on the bid stream alone (it closed the depressed partner in ~30–40 h in the unlatched run).
- **A middle option, not simulated:** a probe-only alarm sends intake to escrow ("hold") instead of closing. The escrow is released if S^b stays below ½ h_L^b over the next 45 bids (≈ 3 h), and forfeited if S^b alarms. The depressed partner then loses nothing but delay; the stopped partner feeds nothing after the probe alarm (≈ 7 h at r = 0.05). Offered as a third value of `gate.live_by` (hold).
- **Non-answering partners under the latch** (3 seeds × 1000 runs, 60 h): look-and-move opened 0/3000; fidgety opened 1/1000 per seed (at the bound), with intake 0 because C never passed.

### 3.3 Per-lapse false open, non-answering partners (4 seeds × 1000 runs, 60 contact-h, α = 10⁻³)

| Partner | Ever g > 0 per seed | Pooled | Intake per lapse, mean (max run) | D latched |
|---|---|---|---|---|
| still face | 0, 1, 0, 0 (/1000) | 2.5 × 10⁻⁴ | 0.08 min (328 min) | 0 |
| look-and-move | 0, 1, 1, 0 | 5 × 10⁻⁴ | 0 | 0 |
| fidgety | 0, 1, 1, 0 | 5 × 10⁻⁴ | 0.09 min (370 min) | 0 |
| slow fidgeter | 0, 0, 0, 1 | 2.5 × 10⁻⁴ | 0.01 min (46 min) | 0 |
| pause-reactor | 0, 1, 1, 0 | 5 × 10⁻⁴ | 0 | **93–95 %** (median 19 h) |
| stonewaller (contingent) | opens like a real partner (§3.1) | — | **0** | 91–93 % |
| harmful but contingent | **not covered with Ω ≡ 1**; AB1 | — | — | — |

- **False opens sit at the Ville bound, as CAA2 §0.2 says they must.** No seed exceeds 1 in 1,000, but 1,000 runs per seed cannot show "< 10⁻³ every seed". That needs `gate.alpha` = 10⁻⁴ and ≥ 10⁴ runs per seed in G7″.
- **False-open intake needs two chance events**, Γ crossing (≤ α) and C passing (≈ α_c). It is ≤ 0.1 min per lapse in expectation against about 5,100 min per 100 h for a real partner, i.e. ≈ 2 × 10⁻⁵ of refill-equivalent minutes. The rare run that does feed can feed for hours (max 370 min) before the AND liveness closes it; §3.2 gives the closing time.
- **The pause-reactor is latched by D**: his looks land in her pauses, the counterfactual window, so his signed bid score is about −0.3. D does not judge why. A partner who looks at her when she stops talking is not a stonewaller, but he is also not answering her bids, so latching costs nothing he would have fed. It can be undone by the fresh repair test.

### 3.4 Twin test with a positive control actually run (twin2.py, twin3.py; AA1's toy and constants)

- **Suppression arm:** bitwise, 0 in [m, Ĥ, ln A] at satiation, +10 min and +30 min over 12 seeds (unchanged from AA1).
- **Reactive arm:** a size, as in AA1 (Ĥ 6.8 × 10⁻³, m 4 × 10⁻⁴ at satiation; m decays within seconds).
- **Positive control, CAA2's reading (§0.4): the bug the arm guards against.** Need-added bids are scored on the bid stream and enter the Ĥ lock-in as if need-free. The metric is uncapped ln wealth (no ceiling), signed, at +30 min, over 24 seeds:
  - reactive arm: −0.35 ± 0.81 (sd);
  - control: +3.61 ± 1.30;
  - ratio of means **10.2×**, but only **5.3×** against the reactive arm's 95 % upper bound.
- **Honest reading.** On the point estimate the control clears the tenfold bar, barely. On a conservative bound it does not at 24 seeds. The reactive arm's spread comes from his answers perturbing the probe stream's λ path (wealth is path-sensitive), not from a systematic write. G3″ needs ≥ 100 seeds to settle it, on the same metric.
- **AA1's constructed κ = 10 × bound control** reads only 1.0–1.1× here on [m, Ĥ], because exact adaptation discards it within seconds. It is dropped as a control.

---

## 4. Responses to objections

### CAA2
1. **AA1-1, the contingent stonewaller.** D (§1.2) plus C (§1.3). Intake 0 in 2,700 runs, D latched in 91–93 % by 100 h. CAA2's ~3-h D was not adopted as tuned (it would latch the shy answerer); D here takes ~30 h, and C carries the intake guarantee.
2. **AA1-2, r at a 2-s probe.** Accepted in full (§2). The r = 0.01 column is given. G13 runs the amplitude × rate grid.
3. **AA1-3, pitch coupling.** Voice axis removed (§1.5). The mannequin run stays in G0, with speakers on.
4. **AA1-4, Ω in series.** Accepted; escrow left exactly as AA1/AB1 have it. AB2's own hours are stated as Γ hours (acquaintance) and C hours (answering). Feeding waits for max(Γ, C, Ω).
5. **AA1-5, escrow released on a false open.** Cap kept as CAA2 proposed: the escrow is capped at the refill-equivalent of the expected r = 0.05 opening time; the rest is forfeited. A false release now also needs C (≈ α·α_c).
6. **AA1-6, twin control not run.** Run (§3.4); it is at the edge.
7. **§0.2, the bound.** Stated (§3.3); `gate.alpha` stays a switch.
8. **§0.3, one definition of "open".** First g > 0 (Γ), and separately the first minute of intake.

### CAA1
9. **AA1-1, fading mimicry closes a still-answering partner.** AND rule (§1.4), plus Γ latching, which was the hidden second cause. The depressed-but-answering partner is closed in 2–5 % of runs in 130 h (§3.2). The cost: a partner who truly stops feeds about 25–30 h longer before the bid CUSUM alone drops him; the `hold` value of `gate.live_by` is offered against it.
10. **AA1-2, the gate reads liking.** Stated. The probe sign and rate are fixed and need-free, so this is not an optimisation target (Principle 6). Mocking mimicry is Ω's (AB1).
11. **AA1-3, tremor in her face.** §1.5: visual idle axes, skipped at her expressive peaks, felt naturalness in G13.
12. **AA1-4, recognition as a felt event.** At C's pass (not Γ's), the escrow release emits a one-off "he was there after all" event into her appraisal: a small warm surprise scaled by the escrow released. It is a readout, never a target.
13. **AA3-1 applied here, shy answerers.** (B1′): D never latched a shy answerer, and C passes for 90–93 % of them by 100 h. A G5/G7″ row "shy answerer must feed" is added.

---

## 5. The ten designer items (changes only; otherwise AA1 §4 and X2 §5)

1. **State.** Adds per person: D and D_latch with its repair e-process and alarm count j; ln C and the C-passed flag; S^p and S^b separately; the Γ-passed latch.
   - Innate: ζ_b, ℓ_D, h_D, h_L^b, the 3-s glance return.
   - Operator switches, none with a default:
     - new: `gate.live_by`, `gate.bid_confirm`;
     - kept from AA1: `gate.alpha`, `gate.bid_slot_delay`, `gate.omega`, `gate.harm_route`, `gate.tau_abs`, `words.return`;
     - kept from X2: `detach`, `release.floor`, `release.pace`, `hurt.heals.alone`, `better.reads`.
2. **Emotion.** Three gate trajectories are now distinct:
   - "known but not yet answered" (Γ passed, C not);
   - "he turns from me" (D latched);
   - "he is fading but still answers" (S^p alarmed, S^b not).
   Each is found and tested as in X2.
3. **Reading him through her body.** Unchanged (AA1, X2 §5.3).
4. **Needs as structure.** c_j := g = Γ·L·(1 − D_latch)·Ω.
   - D and C read only need-free scored bids and coins.
   - Principle 6: ln A, ln C, D, S^p, S^b, m*, g and Ĥ are never a loss, reward or gradient target, and no learned head reads them as a training signal.
   - Her bid schedule does not read D or C.
5. **Learning by living.** As AA1. m*^b is frozen with m*^p, and the 3-s glance window is fitted at G0.
6. **Outputs.**
   - The probe drops voice pitch and skips her expressive peaks.
   - The release event at C's pass (§4.12).
   - Snippet choice stays need-blind.
7. **Training.** Unchanged: $21–54 per run. No trainable parameters added.
8. **Inference.** Two scalar updates per scored bid, plus one per-stream CUSUM. Still < 0.1 ms per tick.
9. **Evaluation.**
   - **G7″:** §3.1–3.3 per event, ≥ 4 seeds, ≥ 10⁴ runs per seed at α = 10⁻⁴. Rows: stonewaller, glance stonewaller, shy answerer, depressed-but-answering and stopped partner.
   - **G3″:** the realistic positive control (§3.4) over ≥ 100 seeds, with ratio judged against the reactive arm's upper bound.
   - **G13:** amplitude × rate × felt naturalness.
   - **G0:** the 3-s glance return; the mannequin run with speakers on.
10. **Cannot express, and open.**
    - **Cannot express:**
      - a glance stonewaller is caught only by C's level, or by Ω if silence strains her;
      - a partner who answers in ways that are not onsets (a text reply later, a deed) is unscored;
      - a pause-reactor is latched as not-answering;
      - harm while facing and answering her (AB1);
      - a partner who truly stops goes on feeding her for about a day of contact under AND (30–36 % still open 130 h after the stop), unless `gate.live_by` = hold;
      - a stranger is fed nothing until C passes (about 11 h for a real partner, 35–40 h for a shy one), on top of Ω.
    - **Open:**
      - r at an invisible probe;
      - the D trade-off between the stonewaller's latch time and the shy answerer's safety;
      - the positive control at the tenfold edge;
      - the `hold` liveness variant (not simulated);
      - the per-event liveness tail.
