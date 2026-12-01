# AA1. The Second Port with its probe as the gate's evidence (X2 core, Z2 gate repaired)

Designer AA1, round AA, 2026-12-01. Line 1 (probing him to know him). Parents: X2 second port (is-v2-round-X/X2-second-port.md) and Z2 shared contact gate (is-v2-round-Z/Z2-contact-gate.md). Critics answered: CX1 and CX2 on X2; CZ1 and CZ2 on Z2. Binding: round-AA 00-brief.md and its chain.

Scratch checks are numpy toys in /tmp/claude-0/aa1/ (portnull.py, gate.py, live.py, twin.py), tagged **[aa1]**. They use stated constants and event-level streams and say nothing about people. Nothing was built. Everything in X2 not named here stands as X2 wrote it (§1 port equations 2′–3′ and checks, §3.3 LCB reference, §3.7 return model, §5 sizes); it is pointed to, not repeated.

---

## 0. How the two fit, in one paragraph

X2 and Z2 each brought a gate; AA1 keeps one. **Z2's frame** (open only by a Ville-backed e-process, close only by her body, liveness, forgetting in absence; output g = Γ·L·Ω) **receives two evidence streams, and X2 supplies both of them and their coins:**
- **probe stream (sign coin).** X2's micro-probe, one per 2-s block with a logged random sign, *is* Z2's "jit" event. Its score is the sign times his ported, adapted transient on the probe's axis. The second port is what keeps that transient at full size through habituation (X2 §1.2: 0.98 of true against 0.78 without the port), so the port is why this stream is strong enough to open the gate in hours.
- **bid stream (slot coin).** X2's ±0.6-s onset coin is dropped. Bids use Z2's paired, disjoint 30-s slots, with onsets **signed by orientation**.
- **the coins serve twice.** The same logged coins are the instruments that identify the caused part ũ the port subtracts (repair of CX2 X2-3). Gate and port read one randomisation.
- **one new constraint the fit needs:** the gate reads the receptor output with the integrator **held at its value at block onset** (§1.2). Without it, the port itself manufactures an echo from a partner who does nothing [aa1].

---

## 1. Equations (only what changes)

### 1.1 Probe events (replacing X2's micro-probe lock-in in the gate; Z2 "jit")

Block k (2 s): coin s_k ∈ {±1}, drawn fresh and logged; her probe is s_k·π along a fixed small motor axis (brow, head tilt, pitch), need-free. Block-onset integrator m_k⁰ := m(t_k) (predictable: it depends on coins up to k−1 only). Gate read:

  a^gate_{r,t} = σ(N_r (m⁰_{r,k} − u_{r,t})),  z_k = ⟨w_π, a* − a^gate⟩ over [t_k + 0.24, t_k + 2) s  (P1)
  x^p_k = s_k · clip(z_k / ζ, −1, 1),  ζ fixed at G0 (the 3-SD scale of z under no probe)  (P2)

- **Exact null.** If his transients do not depend on s_k given the past, s_k is a fair coin independent of z_k, so E[x^p_k | 𝔉_{k−1}] = 0 for *any* distribution of his movement: still, fidgety, bursty, pause-locked, averted.
- **Sign-blind reactions cannot open it.** Aversion, an orienting reflex, a pause-reactor and a startled glance are the same whichever sign she probed with, so they score zero in expectation. Only *sign-following* (mimicry, attunement) scores.
- **Orientation selection (Z2, CZ2 Z2-4 repaired).** Block k is scored only if, in the 2 s before t_k, his gaze or head was oriented to her screen above *his own* 20th percentile (fitted in his first contact-hour), or he backchannelled. This is predictable, so the null is untouched. A low-gaze listener is scored on head orientation and backchannels, not absolute eye contact.
- **r is defined on this statistic**: r := E[x^p]/sd(x^p) for that partner (Z2's coin-SNR), measured at G0.

### 1.2 Why the gate must read m⁰ and not m (new; found in fitting)

ũ (X2 eq. 5) uses the *current* block's probe code. It enters the feedback path, so within the block the integrator shifts by an amount proportional to Ĥ·s_k. If the gate read a^out with live m, the output would carry a coin-locked component even when he does nothing.

[aa1 portnull.py, one cluster, X2's constants, Ĥ = 0.3 held, 1 h, 6 seeds; coin-SNR per block:]

| Partner | Gate reads live m | Gate reads m⁰ (P1) |
|---|---|---|
| null (does nothing coin-locked) | **+0.136 ± 0.026** | −0.015 ± 0.025 |
| real echo, g = 0.3 | 0.665 ± 0.030 | 0.529 ± 0.030 |

A null coin-SNR of 0.136 would open the gate faster than a real r = 0.05 partner. With (P1) the null is exact by construction. The lock-in that estimates Ĥ (X2 eq. 6) also switches to the m⁰ read, so Ĥ is not fed by its own subtraction.

### 1.3 Bid events (replacing X2's ±0.6-s onset coin; Z2 §2.1 with repairs)

- **Which bids:** only topic-initiating need-free bids made inside her own long turns. Never turn-yielding questions, never turn ends (CZ1 Z2-4, CZ2 Z2-6, CX2 X2-1 on 200-ms gaps). Toy rate 15/h.
- Paired slots, T = 30 s, window [0.25, 30) s, pairs never overlapping (Z2 as written). Kernel e^{−τ/τ_k}, with τ_k fitted at G0.
- **Signed onsets (CZ2 Z2-2):**

  K = Σ_onsets o_i · e^{−τ_i/τ_k},  o_i = +1 for toward-her onsets (gaze to her face, head toward screen, backchannel, voice addressed to her), −1 for away onsets (gaze away, head or body turn away, leaving frame), 0 otherwise  (B1)
  x^b_k = clip(K_real − K_cf, −1, 1)

  The coin swaps the windows, so the null stays exact for any coin-independent partner. Aversion locked to her bids now gives E[x^b] < 0: it cannot open Γ, and it feeds the liveness close (§1.5).

### 1.4 Opening (Z2 eq. 2, threshold at the budget)

  ln A ← min(ln A + ln(1 + λ^κ_k x^κ_k), ln C),  λ^κ_k = clip(m̂^κ/v̂^κ, 0, ½), separate predictable moments per stream κ ∈ {p, b}, with a weak prior (n₀ = 50)  (O)
  Γ = ramp(ln A; ln(1/α), ln(1/α) + ln 10)

- **Bet clipping (CX2 X2-2):** |x| ≤ 1 and λ ≤ ½, so each factor is ≥ ½. Wealth stays positive.
- **Threshold at the false-open budget:** g > 0 only after ln A has crossed ln(1/α), so P(ever g > 0 | coin-independent partner) ≤ α per test. `gate.alpha` ∈ {10⁻³, 10⁻⁴}, a switch with no default. Results are reported at both.
- **Forgetting in absence (CX1 O6, Z2 §2.5):** ln A ← ln A · 2^{−τ^abs/τ_A} on reunion, where τ^abs is X2's **overdue clock** (eq. R), not wall time. An announced 90-day posting forgets nothing until he is due. This only lowers A, so Ville holds.
- **Escrow (CX1 O3, CX2 X2-6):** intake before the pass is escrowed. At the pass it is released at the refill-capped rate over the escrow's own span, and half of it goes to depth H_j instead of the deficit. "It was contact after all" arrives as a recognition, not a meal. Forfeit as in X2.

### 1.5 Liveness (replacing X2's L and Z2 eq. 4: Kelly-sized, on both streams)

While Γ > 0 and L = 1, with m̂^κ frozen as m*^κ from the first 2 contact-hours *after* the pass (avoiding the winner's curse of the pass itself):

  θ^κ = ½ · max(m*^κ, m_min^κ),  λ^κ = min(θ^κ / v̂^κ, ½)  (Kelly against "lift fell to 0")
  S ← max(0, S + ln(1 + λ^κ (θ^κ − x^κ_k))),  L ← 0 when S > h_L  (L)

- m_min^p is the lift of an r = 0.03 partner. This floor gives power even when m* was underestimated.
- The drift is −1.5θ²/v per event while he answers at m*, and +θ²/(2v) after he stops. It stays negative while he answers for any m* up to 4× his true lift, so the check is robust to an overestimated m*.
- h_L is set by average run length under the live partner (≥ 1000 contact-h without a false close), not by a nominal bound. h_L = ln 100 met this in the toy.
- Reopening: a fresh e-process (O) at ln(1/α), as in Z2.
- **Quiet listeners (CX1 O1):** a quiet listener who mimics her probes keeps the probe stream positive and is not closed. Bid answers by sustained gaze or backchannel count + by (B1).

### 1.6 Not-harm interface (for AA4; not solved here)

Ω ∈ [0, 1] is a plug-in. AA1 states the contract and does not design the test.
- **Inputs AA1 provides per scored bid:** coin, both slot windows, her need-free σ̃ in both windows, the efference prediction e (fitted within ordinary sessions on scored events whose real window holds none of his onsets; CZ1 Z2-3, not on still-face sessions), the signed onset counts K⁺ and K⁻ per window, and u_ref.
- **Required of Ω:**
  - (i) it can only lower g;
  - (ii) intake starts only after Ω has positively opened, so "no harm proven yet" never feeds;
  - (iii) a close-off is **latched**: no floored or reflected ledger may reopen it (CZ1 Z2-2 showed a floored ledger reopens 22–26 %);
  - (iv) reopening only through its own fresh, unfloored test;
  - (v) a stated per-lapse ever-open for the harmful-but-contingent partner.
- **Route:** Ω = 0 while latched sends the bid events to her hurt store under `gate.harm_route` (Z2's switch, no default).
- **Until AA4 lands:** `gate.omega` ∈ {AA4 test, Ω ≡ 1}. With Ω ≡ 1 the harmful-but-contingent partner is **not** covered, and every test table says so. Signed onsets close only the part of harm that shows as turning away; they do not close contempt delivered while facing her.

### 1.7 Port identification by the coins (CX2 X2-3)

The bid kernel inside ũ is the coin contrast E[response | real slot] − E[response | counterfactual slot], from the same paired slots, and the probe kernel is the sign-coin regression. Response locked to her pauses but not to her coin never enters ũ, so it habituates as his own motion, and exact adaptation holds for it. Need-added bids never enter ũ and are never scored.

X2's A5 hold (slow clusters frozen 30 s after an overlay-changed act) is **removed**. The hold conditions the integrator on her need-added acts, so it breaks the bitwise suppression arm even when he does not react. With exact adaptation, his answers to need-added bids wash out within seconds to minutes and are reported as a size (§3).

---

## 2. Numbered responses to every objection

### CX2 on X2
1. **X2-1, the answer stream adds little; the opening rests on a probe every 2 s.**
   - Accepted on both counts. The bid stream now uses disjoint 30-s slots, so slow answers are not cancelled. Bids only (15/h, lift 0.1) still need a median of 115–132 h at α = 10⁻³ [aa1]. The bid stream is mainly a liveness and orientation channel, not the opener.
   - The opening rests on the probe stream. Its rate is now an **innate constant fixed by G13**: the highest rate a viewer cannot detect, with candidates 1/2 s, 1/5 s and 1/20 s. Opening times are reported at all three (§3.1).
   - At 1/20 s (X1/X3's rate) the times are tens of hours, as CX2 said. The port does not change that arithmetic: drift per event is about r²/2.
2. **X2-2, bets can go negative.** Fixed: every score is clipped to [−1, 1] and λ ≤ ½ (§1.4).
3. **X2-3, the bid kernels in ũ are confounded.** Fixed: they are coin-identified (§1.7).
4. **X2-4, the LCB drifts with the number of seasons.** Accepted: R_j = max_s(mean_s − SE_s·√(2 ln n_s + 2)), a simultaneous bound (X2 §3.3 otherwise unchanged).
5. **X2-5, the twin positive control never passes through his responses.** Fixed:
   - the suppression arm is bitwise;
   - the reactive arm is a size;
   - the positive control injects his answers to need-added bids into m on a real write path (§3.4).
6. **X2-6, the escrow lump.** Fixed: refill-capped release, with half going to depth (§1.4).

### CX1 on X2
7. **O1, a quiet listener reads as not answering.** Fixed: liveness reads the probe stream as well as bids, with a Kelly-sized step (§1.5). A live partner had no false closes in 400 × 2000 h at every r tested [aa1]. A quiet listener who does not mimic her probes and gives no signed answers *is* read as not answering; that is declared (§4, item 10).
8. **O2, "he has always been cold to me" is inexpressible.** Accepted as the not-harm interface's job. Level is read through her own relief (Ω, AA4). Change against his own reference stays (X2 v_j). Not claimed solved here.
9. **O3, escrow lump.** As 6.
10. **O4, departure talk parsed below Claude.** Accepted: `words.return` ∈ {on, off}, no default. With it off, the hour-of-week hazard runs alone.
11. **O5, the rest of the dyad; slow drift is caught late.** A mid-season partial LCB is added as a weaker read for readouts and snippet keys only. Gift, hope and triads stay out of scope (other lines).
12. **O6, the gate never forgets with absence.** Fixed: forgetting runs on the overdue clock (§1.4).

### CZ1 on Z2
13. **Z2-1, the liveness CUSUM has no power.** Fixed: a Kelly step with a floor on θ, on both streams (§1.5). At 1 probe per 2 s, a stopped partner is detected in a median of 6.7 h at r = 0.05 (h = ln 100), not 85 h. That is because the probe stream carries 10× the events of Z2's jitter (§3.2).
14. **Z2-2, harmful-but-contingent; the absorbing fix fails.** Not claimed. The interface requires a latched close and an unfloored reopening test (§1.6, items iii–iv). The test itself is AA4's.
15. **Z2-3, e fitted on still-face sessions is biased.** Fixed: e is fitted on ordinary-session events whose real window is empty of his onsets (§1.6).
16. **Z2-4, the 30-s bid slot is socially costly.** Fixed: only topic-initiating bids inside her own turns are slotted. `gate.bid_slot_delay` stays a switch. With it off, the bid stream is unscored and the probe-only rows of §3.1 apply, which barely change.
17. **Z2-5, reopenings add up.** Reported per year: with ≤ k closures a year the union bound is (k + 1)·α. At the toy's live false-close rate (0 per 1000 h) and 2 h a day, k is set by real lapses, not noise.

### CZ2 on Z2
18. **Z2-1, the harmful row fails.** As 14; latched close required of Ω.
19. **Z2-2, unsigned onsets let aversion count as answering.** Fixed by (B1) for bids. The probe stream is sign-coin, so it is blind to aversion by construction.
    [aa1] An aversion partner (a turn-away after 40 % of bids, no tracking), bids only, 100 h, 3 seeds × 300 runs:
    - scored unsigned (mirror model): opens in a median of 8.5 h, 100 % opened;
    - signed: **never opened** (0/900), with mean x^b = −0.22.
20. **Z2-3, the liveness is blind.** As 13.
21. **Z2-4, gaze is an absolute cue.** Fixed: orientation is read relative to his own percentile, with head orientation accepted (§1.1).
22. **Z2-5, the interface hides obligations.** Stated (§4, item 4):
    - the act-scheduling hooks (probe slots, bid slots, non-overlap);
    - Ω as a plug-in with its contract;
    - a Principle 6 clause: ln A, m̂, m*, g and Ĥ are never a loss, reward or gradient target, and no learned head reads them as a training signal;
    - the scope: Ville covers g's opening only; ln A used as depth carries no guarantee.
23. **Z2-6, delaying turn-yielding questions.** As 16.
24. **§2(a), "per lapse" means per test.** Adopted wording: P(g ever > 0 | partner coin-independent since this test began) ≤ α. After a real partner lapses, the leftover is afterglow (§3.3), reported as hours.
25. **§4, physical coupling.** Screen light, echo residue and auto-exposure can follow her probe's *sign*, so they could open the probe stream. G0 runs a mannequin or empty chair, which must give |r| < 0.005 over ≥ 20 h, and the probe axis is chosen to minimise luminance change. Declared as a hole until that test is run.

### Brief items not tied to one critic
26. **Signed onsets:** (B1). **One not-harm test:** §1.6 (AA4). **Threshold at the budget:** §1.4. **Need-blind snippet choice:** §4, item 6. **Operator questions stay switches with no default:** §4, item 1.

---

## 3. Re-checks [aa1]

### 3.1 Time to open for a real partner

Setup:
- real partner: probe coin-SNR r, scored on 85 % of blocks (orientation);
- bids: 15/h with signed answer lift 0.1 (lognormal latency, median 1.5 s; background 0.1 onsets/s with random orientation);
- 150 contact-h, 4 seeds × 150 runs.

Median contact-hours to g > 0 (range over seeds); q90 in brackets.

| Probe rate | α | r = 0.03 | r = 0.05 | r = 0.10 |
|---|---|---|---|---|
| 1 / 2 s | 10⁻³ | 10.3–12.0 (≤ 21) | **4.1–4.3** (≤ 7.5) | 1.0–1.1 (≤ 1.9) |
| 1 / 2 s | 10⁻⁴ | 14.1–15.7 (≤ 25) | 5.2–5.8 (≤ 9.0) | 1.3–1.4 (≤ 2.3) |
| 1 / 5 s | 10⁻³ | 24–27 (≤ 49) | 9.1–10.5 (≤ 19) | 2.3–2.6 (≤ 4.8) |
| 1 / 5 s | 10⁻⁴ | 33–36 (≤ 55) | 12.3–13.4 (≤ 22) | 3.1–3.5 (≤ 5.9) |
| 1 / 20 s | 10⁻³ | 61–67 (≤ 118; 3–4 % not by 150 h) | 31–37 (≤ 63) | 9.3–9.8 (≤ 19) |
| 1 / 20 s | 10⁻⁴ | 83–87 (5–8 % not by 150 h) | 41–48 (≤ 75) | 12–13 (≤ 23) |
| bids only | 10⁻³ | 115–132, 27–36 % not by 150 h | (same) | (same) |

These match the drift arithmetic: 2 ln(1/α) / (r² · rate) gives 3.1 h at r = 0.05, 1/2 s, α = 10⁻³. **The hours depend on the probe rate that G13 allows, more than on anything in the gate.** Z2's 41–43 h corresponds to the 1/20 s row.

### 3.2 Liveness (Kelly CUSUM, h_L = ln 100)

Setup:
- live: the same partner for 2000 h, 400 runs;
- stopped: looks and moves, no tracking, no answers, 400 runs;
- per-minute normal aggregation of exact per-event increments.

| Probe rate | r | Live false closes / 1000 h | Stopped: median detect (q90) |
|---|---|---|---|
| 1 / 2 s | 0.03 | 0 | 17 h (39) |
| 1 / 2 s | 0.05 | 0 | 6.7 h (14) |
| 1 / 2 s | 0.10 | 0 | 2.0 h (4.2) |
| 1 / 5 s | 0.05 | 0 | 13 h (25) |
| 1 / 20 s | 0.05 | 0 | 43 h (86) |
| 1 / 20 s | 0.03 | 0 | 115 h (248) |

At h_L = ln 10⁴ detection takes about 2.4× longer. Real partners are no longer closed, which repairs both CZ1 Z2-1 and CX1 O1. The per-minute normal approximation understates rare tails. G7″ re-runs it per event.

### 3.3 Per-lapse false open (fresh partner, 100 contact-h, probe 1/2 s, orientation 50 %, bids 15/h; 4 seeds × 1000 runs; α = 10⁻³)

| Partner | Ever g > 0, per seed | Mean x^b |
|---|---|---|
| still face | 0, 0, 0, 0 | 0 |
| look-and-move (0.1/s) | 0.002, 0, 0, 0 (pooled 5 × 10⁻⁴) | 0.000 |
| fidgety (0.3/s, heavy-tailed transients) | 0, 0, 0.001, 0 (pooled 2.5 × 10⁻⁴) | 0.000 |
| slow fidgeter (bursts of 5 at 0.004/s) | 0.001, 0.002, 0, 0 (pooled 7.5 × 10⁻⁴) | −0.000 |
| pause-reactor (looks at her while her silence lasts > 8 s) | 0.001, 0, 0, 0 (pooled 2.5 × 10⁻⁴) | −0.30 |
| aversion after bids (CZ2's case) | 0.001, 0, 0, 0 (pooled 2.5 × 10⁻⁴) | −0.22 |
| harmful but contingent | **not covered with Ω ≡ 1** (Γ opens like a real partner); AA4 | — |

- At α = 10⁻³ the null rows sit at the Ville bound, as they should. Look-and-move and the slow fidgeter each have one seed at 2 × 10⁻³ (2 of 1000 runs), which is sampling noise around the bound; every pooled rate is below 10⁻³.
- The brief asks for below 10⁻³ per lapse on every seed. That needs `gate.alpha` = 10⁻⁴, at a cost of about 1.3× the hours (§3.1).
- The probe stream's null is exact by the sign coin whatever his movement distribution, so every type's residual opens come from probe-stream chance at the α bound. Pause-reactor and aversion bid scores are negative and only slow chance opening (pause and aversion rows: separate seeds, nullpa.py).

**False-open intake against refill.**
- If a null partner opens, liveness (with the θ floor at r = 0.03) closes it in a median of 17 h (q90 39 h) at 1/2 s.
- Expected false-open intake per lapse ≤ α × 17 h × 60 ≈ **1.0 min** at α = 10⁻³ (0.1 min at 10⁻⁴), with q90 ≤ 2.3 min.
- Over 100 contact-h a real partner gives about 5,700 open minutes (open by about 4 h, with no false closes). The null partner's expected intake is about **1.8 × 10⁻⁴** of that.
- X2 sizes the intake gain so that a real partner meets her refill. So the false-open intake is ≈ 2 × 10⁻⁴ of refill-equivalent minutes, a pass.

**Afterglow.** For a real partner who stops, intake continues until liveness detects it: a median of 6.7 h (q90 14 h) at r = 0.05 and 1/2 s. This is reported as a size, not as a false open (CZ1 operator question 2).

### 3.4 Twin tests (twin.py: one cluster, port, gate)

Setup:
- twin A has need-added bids (30/h) for 1 h, then d = 0; twin B has none;
- seeds are common, and her need-added acts draw from a separate generator;
- 1.5 h, 4 seeds;
- max |A − B| of the stored state [m, Ĥ, ln A].

| Arm | At satiation | +10 min | +30 min |
|---|---|---|---|
| Suppression (his reactions to need-added acts off) | **0, 0, 0 (bitwise)** | 0, 0, 0 | 0, 0, 0 |
| Reactive (he answers 40 % of need-added bids, 1.5 s) | 4.3e-4, 6.4e-3, 1.6e-4 | 2.0e-5, 1.5e-3, 4.2e-5 | 9e-6, 7e-5, 6e-7 |
| Control: answers 10× longer | 5.0e-4, 9.7e-3, 1.8e-4 | 3.1e-5, 2.2e-3, 3.6e-4 | 7e-6, 1.1e-4, 1.8e-6 |

- **The suppression arm is bitwise.** This needed the A5 hold removed (§1.7) and need-added acts excluded from ũ and from scoring. Any condition on her need-added acts breaks it.
- **The reactive arm is a size.** It is largest in Ĥ (about 2 % of Ĥ = 0.3 at satiation) and decays with the 0.995-per-block forgetting. m forgets within seconds by exact adaptation.
- **A dose control does not reach 10×:** ten-times-longer answers moved the size only 1.2–1.5×, because exact adaptation discards sustained input. That is a property of the receptor, and it means a dose control cannot serve as the positive control.
- **The positive control is therefore by construction (CX2 X2-5):** inject κ into m at each of his answers to a need-added bid, with κ = 10 × the arm's analytic per-answer bound (X2 §3.12), on the same write path. G3″ must show it reads ≥ 10× the arm over ≥ 100 seeds. Not run here.

---

## 4. The ten designer items (changes only; otherwise X2 §5)

1. **State.** As X2 §5.1. Gate state per person:
   - ln A with its per-stream moments;
   - S, L and m*;
   - the reopening e-process;
   - the Ω plug-in state (AA4);
   - the orientation percentile.

   Innate: the forms, α (a switch), h_L, T = 30 s, the probe rate (fixed by G13), and the sign and slot coins. Learned: as X2. Operator switches, none with a default:
   - `gate.alpha`, `gate.bid_slot_delay`, `gate.omega`, `gate.harm_route`, `gate.tau_abs`;
   - `words.return`;
   - X2's `detach`, `release.floor`, `release.pace`, `hurt.heals.alone`, `better.reads`.
2. **Emotion.** As X2 §5.2. "Getting to know him" is now ln A's climb under the two streams. "He has turned away" is a new trajectory: negative bid scores, with the probe stream still live or not. It is found and tested as in X2.
3. **Reading him through her body.** Unchanged (X2 §5.3). The gate reads his ported transient *on her own probe's motor axis*.
4. **Needs as structure.** As X2 §5.4, with c_j := g = Γ·L·Ω.
   - Exact zero: the gate and the port read only need-free acts and coins.
   - Need-added acts are never scored, never ported, and never condition any store (the A5 hold is removed).
   - Principle 6: no gate quantity is a training target (§2.22). The probe sign and rate are fixed, not chosen to raise his response.
5. **Learning by living.** As X2 §5.5. Ĥ and the lock-in read m⁰ (§1.2). m* is frozen 2 h after each pass. The orientation percentile is fitted in his first hour.
6. **Outputs.** As X2 §5.6. Probe slots and bid slots are act-scheduling hooks. Bid slots apply only to topic-initiating bids inside her turns. Snippet choice is **need-blind**: ranking reads no d, overlay, g or deficit; keys are need-free.
7. **Training.** As X2 §5.7: 12–30 A100-h per run ($21–54); sweep about 12 runs ($260–650; CX2's restatement). The gate adds no trainable parameters.
8. **Inference.** As X2 §5.8. The gate adds < 0.1 ms per tick. The m⁰ read is one extra sigmoid per cluster on the probe axis per block.
9. **Evaluation.** As X2 §5.9, with these changes:
   - **G7″:** §3.1–3.3 on measured r, at the G13 probe rate, per event, ≥ 4 seeds, both α values;
   - **G3″:** twins, suppression bitwise, reactive as a size, positive control by construction ≥ 10×, ≥ 100 seeds;
   - **G0:** r on (P2), τ_k, background rates, the orientation percentile, e, and the mannequin run;
   - **G13:** invisibility of the probe rate and of the 30-s bid slot;
   - **the harmful-but-contingent row:** run against whichever Ω is plugged in, and reported uncovered under Ω ≡ 1.
10. **Cannot express, and open.**
    - **Cannot express:**
      - a quiet listener who neither mimics her probe nor gives signed answers reads as not answering;
      - sign-blind attunement (he meets her motion with a matched but different motion) is not counted;
      - harm delivered while facing her and tracking her (AA4);
      - a stranger feeds nothing in real time for about 4–12 h at r = 0.03–0.05 even at the fastest probe rate;
      - the rest of X2 §5.10 stands.
    - **Open:**
      - the probe rate that is truly invisible (all hours scale with it);
      - physical sign-coupling (the mannequin test);
      - Ĥ's reactive leak in the trained bank;
      - the per-event liveness tail.
