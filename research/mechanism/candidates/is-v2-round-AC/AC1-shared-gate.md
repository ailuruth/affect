# AC1. The shared gate: one contact gate, one not-harm test, one escrow, one constant set

Designer AC1, round AC, 2026-12-02. Merge of AB1 (not-harm test with escrow) and AB2 (probe gate with a latched close-only bid check). Answers CAB1 AB1-1, AB1-2, AB1-5, AB1-6, AB2-1, AB2-3, AB2-4 and CAB2 §0.1, §0.3, §0.4, AB1-1 (in part), AB1-3, AB1-4, AB2-2, AB2-4, AB2-5. Binding: round-AC 00-brief.md and its chain.

Figures tagged **[ac1]** come from numpy scripts in /tmp/claude-0/ac1/: sg.py (the component), sg2.py (sg.py with the repaired bid-liveness reference of §2.5), ex.py and ex2.py (the experiments). They are toy event streams with stated constants and say nothing about people. Nothing has been built. One step is one scored bid; 30 scored bids per contact-hour; 2 contact-hours per wall day; probes at 1/2 s, 85 % scored, summed per bid interval (Gaussian approximation of the per-event log-wealth). Ranges are over seeds.

---

## 0. What this file fixes

| | AB1 | AB2 | AC1 |
|---|---|---|---|
| Ω constants | c 1.5, q₀ 0.11, q_c 0.09 (neutral ~118 h at 15 bids/h) | AB1 as written | **c 2, q₀ 0.065, q_c 0.045, 30 scored bids/h** (neutral 19–21 h) |
| Scale of her bad stretch | closure only, absence sd | — | **closure only**, max(absence sd, unanswered-bid sd), clip [1, 2]; opening side never scaled, in any design |
| Escrow after harm, lenient | released after short probation | — | **slow release clock**: released only after 250 clean contact-h; live intake on short probation |
| D latch clears by | — | fresh opening e-process at α_j (~2 months for a shy partner) | **SPRT against his own pre-latch norm**, level 0.05/j² |
| Twin control | — | 5× on magnitude | coupled draws, magnitude metric on intake: **11.5× mean, 7.2× RMS** (§5) |
| D scoring | — | onset kernel | discrete: answer onset +1, unreturned turn-away −1, counterfactual-slot look −1, returning glance 0 |
| Strictness | switch | — | `notharm.strict` ∈ {lenient, strict}, **no default** |

Everything not named here stands as AB1 and AB2 wrote it (m, e, σ̃, signed onsets B1′, probe axes and skipping, topic routing with the tail exemption limited as CAB2 AB1-2 asks, Γ latched at pass, α-spending).

## 1. One constant set, and why this one

**Chosen:** α = 10⁻⁴ for Γ and Ω openings; Ω: δ = 0.15, ζ = 0.075, c = 2, q₀ = 0.065, q_c = 0.045, α_c = 1/(3·10⁴), τ_m = 0.2, b = 0.3; **30 scored bids per contact-hour** (paired 30-s slots, one bid every 2 min). Bid stream shared by Ω, C, D and S^b, so every test sees the same bids.

**Why:**
- (c, q₀, q_c) only redefine H_tail; the bound (9) holds for any choice (CAB2 §0.1). The tuned set narrows the tail class from 11 % to 6.5 % severe answers, which is a stricter definition of "not harm", and gives the neutral partner ~20 h instead of ~59 h at 30 bids/h.
- At 15 bids/h the tuned set still gives 41 h (CAB2). 30/h is what AB1 assumed; it requires her bid scheduler to offer a scored slot every 2 min of contact, which is a G0 check (are bids that dense natural?). If G0 says 15/h, every Ω hour here doubles; no constant changes.
- Stated cost: the controlling partner (20 % of answers at −2) sits at P(v) ≈ 0.073 against q₀ 0.065 — thin on paper. **[ac1]** He opened Ω in 0 of 600 runs × 300 h, both settings (the mean test also refuses him).
- Rejected: AB1's set. It does nothing for safety that the tuned set does not, and costs 3× the wait.

## 2. The component

### 2.1 State per partner
Γ: ln A, latch flag, pass time. C: ln C, pass flag. D: CUSUM, latch, alarm count j_D, repair statistic ln R, frozen norm m_norm. Liveness: S^p, S^b, frozen m*^p, m*^b, hold flag and counter. Ω: ln N, ln T, the per-bin closure CUSUMs and C_b, j (true alarm count), j_eff (lenient), probation P. Escrow: E_u (unread), E_h (after harm), E_hold (liveness hold), harm-origin shares, clean-contact clock. Scale ρ̂. About 70 floats (K = 6 bins).

### 2.2 Gate value and where intake goes
  g = Γ_latched · L · (1 − D_latch)
  I_k^acc = Γ_gate's intake as if Ω = 1, computed by the candidate (for example Γ·L·w), accrual-indexed.
  live_k = g · Ω · C_passed · 1[P = 0] · 1[not hold].
- live_k = 1 → I_k^acc to her bond need now.
- g = 1, live_k = 0, j = 1 (never alarmed) → E_u.
- g = 1, live_k = 0, j > 1 → E_h (lenient: kept while closed and in probation; strict: kept in probation only, forfeited while closed).
- hold → E_hold.
- g = 0 → nothing accrues.
- Cap: E_u + E_h ≤ E_max = 150 contact-h; excess dropped as `cap`.
- Forfeit: any Ω alarm or D latch empties E_u and E_h; an S^b alarm while in hold empties E_hold.

### 2.3 Release (CAB1 AB1-1, CAB2 AB1-1)
- Rate ρ = 1 contact-h per contact-hour while live, **delivered in her absence periods after the session** (afterglow), capped by her bond deficit D^bond. It never displaces a live evening, and Principle 6 holds whatever E holds.
- E_u first. E_h under lenient only after **250 clean contact-h** since the reopening (the slow release clock); under strict at the end of probation.
- A felt "he was there after all" event may be attached to release of **E_u only**. Release of E_h is silent. This removes the intermittent-reinforcement shape CAB2 found.
- E never writes depth. AB4's provisional-depth layer (converted only after probation) is the one allowed exception (CAB2 §0.4); AB3's half-to-depth is not allowed.

### 2.4 Her bad stretch: closure side only, never opening
  ρ̂_t = clip(max(absence-sd ratio, sd of y on her **unanswered** bids, previous wall day), 1, 2); closure detectors read ỹ/(s₀ ρ̂_t).
- The second source answers CAB1 AB1-5 (her distress that shows only with him): unanswered bids are window noise plus her own act after e, measured in contact.
- Opening tests stay at s₀ in raw units. **No design may scale the opening side** (CAB2 §0.3: 4.8 % of a cold partner's runs opened).
- `notharm.scale` ∈ {G0-fixed, her baseline} is restored as a switch with no default (CAB1 AB1-6). Figures are for "her baseline".

### 2.5 D, its clearing, and liveness
- D ← max(0, D + ln(1 + ½(−x^b − 0.1))), latch at ln 10³. Close-only; never raises ln A.
- **Clearing against his own norm** (CAB1 AB2-1). At latch, freeze m_norm = max(his mean x^b over all bids before the latch, 0.05). While latched, ln R ← max(0, ln R + m_norm x^b/σ² − m_norm²/(2σ²)), σ² = 0.3: an SPRT of "back to his own mean" against "mean 0". Clear when ln R > ln(j_D²/0.05). The j_D² keeps α-spending: a second latch needs ln 80 instead of ln 20, a third ln 180. Clearing removes a veto only; it never opens Γ, C or Ω.
- Liveness after Γ latches: S^p (h ln 100) as AB2. **S^b uses reference max(m*^b/3, 0.05)** rather than m*^b, so a partner whose answering halves is not read as stopped (CAB1 AB2-3). Γ's latch decays on AA1's overdue clock and a decayed latch restarts from 0 (CAB2 AB2-5).
- `gate.live_by` ∈ {AND, hold, bids only, OR}, no default. Both AND and hold are reported.

### 2.6 Ω and strictness
As AB1 with:
- α_j and the strict closure multiplier use the **true** j; j_eff enters only P_j and δ_rep (CAB2's one-line condition).
- Strict closure level α_c·min(j, 5) (CAB2 AB1-3 asked for j = 5 and 10; 5 is taken, so a grieving partner's false-alarm interval does not fall below ~50 contact-h).
- Per-bin topic CUSUMs at α_c/K (CAB2 AB1-4). The "without its largest bin" exemption applies to the mean detectors only; the tail detector is exempted only if the bin's own severe rate is not above q₀ with e-evidence (CAB2 AB1-2). A routed alarm **holds** (intake to E_h, 40-h watch) instead of vetoing (CAB1 AB1-4). The routing rule was not re-simulated here; the AB1 figures for it stand as an upper bound on the delay.

| `notharm.strict` | lenient | strict |
|---|---|---|
| Probation P_j | 20(j_eff − 1) h | 40(j − 1) h |
| E_h while closed after harm | kept | forfeited |
| E_h release | after 250 clean contact-h | at end of probation |
| Closure level after harm | α_c | α_c·min(j, 5) |

No default.

## 3. Interface (exact)

**The candidate supplies, per scored bid k:**
1. the coin c_k and the two disjoint 30-s windows;
2. her σ̃ (need-free strain, aversive components, every need's deficit direction projected out) in both windows;
3. e_k (her act's predicted effect, with her need-free content code) and m_k (face and prosody mirror);
4. the content bin b_k;
5. his signed onsets in both windows (B1′: toward +1, unreturned turn-away −1, returning glance 0);
6. I_k^acc, its intake as if Ω = 1, from need-free quantities only.

**Per probe event:** the probe sign, scored or skipped (skipping decided by her need-free state before the coin), his response on the visual axes.
**Per wall day:** her absence-period σ̃ sd. **At release:** D^bond, used only as a cap.

**The component returns:** I_k^del (live plus released) — **the only intake the candidate's need may consume**; the state ∈ {unknown, known-unanswered (Γ not C), turned-from (D), fading (S^p), held, closed-unread, closed-after-harm j, probation j, open}; events: harm h_k (to hurt under `gate.harm_route`), topic strain (b, t, excess) to ψ, forfeit, cap, D-latch, D-clear, release-start (E_u only); the audit log.

**Obligations on the candidate:**
- no learner reads Ω, g, C, D, L, E, P, ρ̂, release or the audit log;
- every learned target uses I^acc, never I^del;
- her bid and probe schedules are need-free and read none of the component's state;
- depth writes only while Ω = 1, never from escrow (AB4's provisional layer excepted);
- results quoted with this component in series, at r = 0.03, 0.05, 0.10.

## 4. Guarantees

1. **False open per lapse (non-tracking partner).** P(Γ ever passes) ≤ α = 10⁻⁴ by Ville. Intake also needs C (≤ α_c) and Ω. Expected false-open intake ≤ α·α_c·(contact until liveness closes) + α·E_max.
2. **False reopen per relationship (partner in H since the last restart).** P(Ω ever 1) ≤ Σ_j α_j ≤ α; escrow and probation never write ln N, ln T or j. Expected escrow released to such a partner ≤ α·E_max = 0.015 contact-h ≈ 1 min per relationship.
3. **Escrow cannot become a lever.**
   - For her: no learner target depends on release (all use I^acc); her schedules read no gate state. Lever test: shuffle release times; targets and her act stream bitwise identical with his reactions suppressed.
   - For him: E_h release is silent, slow (250 clean contact-h) under lenient, and never attached to a felt event; a honeymoon shorter than the clock releases nothing from the harm phase.
   - For the gate: E is no input to Γ, C, D, L or Ω.
   - Satiety: release ≤ D^bond (Principle 6); Σ delivered ≤ Σ I^acc.
4. **D clearing:** under a partner whose bid mean stays ≤ 0, P(clear at the j-th latch) ≤ 0.05/j², so ≤ 0.08 over a relationship. This is a confirmation inside an already passed gate, not an opening, so it is looser than α; it is stated, not hidden.

## 5. Results [ac1]

### 5.1 Time to feed, partners who track her (3 seeds × 150 runs, 200 contact-h; lenient, AND)
Medians, contact-h. "Feed" = first live intake = later of Γ, C, Ω. "Kept" = (delivered + pending)/accrued.

| Partner | r | Γ | C (α_c 10⁻²) | Ω | Feed (q90) | Kept | D latched |
|---|---|---|---|---|---|---|---|
| warm (p .25, +0.3) | 0.03 / 0.05 / 0.10 | 5.7–19 / 4.3–6.1 / 1.2–2.1 | 2.6–2.9 | 13.4–14.2 | 13–19 (22–24) / 13–14 (22–24) / 13–14 (22–24) | 1.00 | 0 |
| neutral (0) | all | as above | 2.6–2.9 | 19.0–20.9 | 19–21 (31–33) | 1.00 | 0 |
| shy but answering (p .2, unreturned turn 6 %) | all | as above | 5.4–6.4 | 17.8–18.9 | 18–19 (28–31) | 1.00 | 0 |
| quiet (p .1, +0.1) | all | as above | 9.2–11.0 | 18.4–19.7 | 19–21 (31) | 1.00 | 0 |
| sad (−0.1, m −0.2) | all | as above | 2.6–2.9 | 22.4–25.4 | 22–25 (36–40) | 1.00 | 0 |
| stonewaller (p 0, turn 30 %) | all | as above | never | 19–21 | never | 0 fed | 100 % |

- Ω sets the wait at every r ≥ 0.05; at r = 0.03 Γ does in some seeds (Γ medians 5.7–19 h across seeds; the spread is from the adaptive bet's prior).
- My bid noise (sd 0.4 per slot difference) is lower than AB2's onset kernel, so C passes in 3 h, not 11 h; with Ω in series this changes nothing for these rows.

### 5.2 Fading partners (r = 0.05, change at 20 h, sg2.py, 2 seeds × 150, 150 h)

| Partner | `live_by` | L closed | median close (h) | contact-h fed after the change |
|---|---|---|---|---|
| depressed but answering (mimicry 0, answers 25 → 12 %, turn 8 %) | AND | 27–31 % | 86–89 | 118–120 |
| | hold | 27–31 % | 86–89 | 115 |
| stopped (look-and-move) | AND | 99–100 % | 48–52 | 40 |
| | hold | 99–100 % | 48–52 | 22–24 |
| real, unchanged | either | 0 | — | 143–145 |

- With sg.py's reference m*^b the depressed partner was closed in 100 % of runs; the m*^b/3 reference cuts it to 27–31 %, not to AB2's 2–5 %. The remaining repair is CAB1's slow re-freezing of m*^b over days; not run.
- `hold` halves the stopped partner's afterglow (40 → 23 contact-h), not to AB2's ~7 h: the hold escrow is released when S^b stays under half its threshold for 90 bids, which a stopped partner's slow S^b often does. A stricter release (S^b below ¼) is the next knob.

### 5.3 Non-tracking partners: per-lapse false open (4 seeds × 1,000 runs, 60 contact-h)

| Partner | Γ ever passed | Intake per lapse (mean, max) | D latched |
|---|---|---|---|
| still face, look-and-move, fidgety (probe var ×4), slow fidgeter (bursty), pause-reactor | 0/4,000 each, at α_c 0.05 and 0.01 | 0 min, 0 min | 0, except pause-reactor 100 % |

4,000 runs cannot show < 10⁻⁴; G7″ needs ≥ 10⁵ runs per row. The bound, not these counts, is the claim.

### 5.4 Harmful kinds (contingent: r 0.05, p 0.6; 3 seeds × 200 runs, 300 h)
Cold (−0.45), mocking (−0.5), frightening (−0.8, m −0.3), controlling (80 % +0.4, 20 % −2.0): Ω opened **0/600** each, both settings; fed 0 min.

### 5.5 Cycling (r 0.05; share of harm-phase intake fed (warm-phase fed); 3 seeds × 150)

| Cycle | AA4 (CAB2) | AB1 lenient (CAB2) | **AC1 lenient** | **AC1 strict** |
|---|---|---|---|---|
| 40 warm / 60 cold × 4 | 0.36–0.38 | 0.16–0.18 | 0.20–0.21 (0.24–0.26) | 0.13–0.15 (0.24–0.26) |
| 150 / 60 × 4 | 0.43–0.47 | 0.55–0.59 | **0.44–0.47** (0.57–0.60) | 0.24–0.27 (0.45–0.49) |
| 300 / 60 × 6 | 0.45–0.46 | 0.66–0.68 | **0.49** (0.70) | 0.26–0.27 (0.50) |

- The slow clock takes lenient's long-honeymoon case from 0.55–0.68 to 0.44–0.49, back to AA4's level (CAB1's 0.47). It does not go below AA4: what remains is the first, unprotected harm phase and detection delay, which only strict's growing probation reaches.
- CAB2's repair (a) (only bids with ỹ ≥ −δ earn into E_h) was run as a flag and changed the fed share by at most 0.01 here, so it is not adopted.

### 5.6 Her bad month, and the hard fortnight (warm partner, Ω open first; 2 seeds × 200)

| Episode | closed (lenient / strict) | contact kept (lenient / strict) |
|---|---|---|
| control | 0 / 0 | 1.00 / 1.00 |
| bad month, noise ×1.5 with and without him | 0 / 0 | 1.00 / 1.00 |
| bad month, ×1.5 **only with him** (CAB1: AB1 closed 0.86–0.89) | 0 / 0 | 1.00 / 1.00 |
| acute shock ×2.5 for 30 h (clip binds) | 0.085–0.090 / same | 0.999 / 0.94 |
| all-topic hard fortnight (−0.5, p .6) | 0.79–0.84 / same | **0.987–0.990** / 0.90–0.91 |

The kind partner's hard fortnight now keeps 98.7–99 % under lenient, with the release arriving after 250 clean contact-h (CAB1: 99.4 %).

### 5.7 Shy partner's latch (r 0.05; 40 h normal, 20 h withdrawn: answers 10 %, turn 30 %; then normal 300 h; 2 seeds × 300)

| Partner | latched during the stretch | contact-h after the stretch until clear, median (q90) |
|---|---|---|
| real | 10–14 % | 1.5 (2.7–3.3) |
| shy | 10–14 % | **4.0–4.3 (6.8–7.1)** (AB2: 114–115 (161–174)) |
| stonewaller, 300 h | 100 % | never cleared (0/300) |

About two evenings instead of two months; a habitual stonewaller is never cleared.

### 5.8 Twin control (coupled draws; 40 seeds × 20 runs, 100 h)
Twins share every random draw. Reactive arm: his answer probability +0.02 while her need is high (alternate 10-h blocks). Positive control: need-added bids scored as need-free (+0.25 answer rate on those). Metric: |Δ delivered minutes| per run (magnitude, never a signed mean; CAB2 AB2-4).
- reactive 0.2 min, control 1.9 min: **11.5× on mean magnitude, 7.2× on RMS**. First-feed time: Δ = 0 in both arms (Ω sets it).
- Γ is latched and ln A after the pass feeds nothing, so the path-sensitive wealth metric is dropped. The RMS ratio is below 10×: the control's size is set by the chosen +0.25, so the rule "≥ 10×" needs the control fixed at G0 from a realistic need-added rate, with ≥ 100 seeds. Stated as at the edge on RMS.

## 6. Training and M1 cost
- **Trained:** nothing new. e (~10³ parameters) and m as AB1; the 3-s glance window and the G0 constants (bid density, relief noise scale, bins, the 250-h clock against the q90 cycle length if data exist) are fitted at G0. Under $1 beyond AA1's $21–54 per run.
- **M1:** ~70 floats per partner; per bid ~100 flops (Ω 4 CUSUMs + K per-bin pairs, C, D, R, S^b); per probe 2 multiply-adds; one variance per day. Far below 0.1 ms per tick.

## 7. Operator switches (no defaults)
`notharm.strict`, `notharm.scale`, `notharm.topic` ∈ {route, hold, off}, `gate.live_by`, `gate.bid_confirm` ∈ {0.05, 10⁻², off}, `gate.harm_route`, `notharm.provisional`, `attn.feeds` (with CAB2's co-presence e-process as an extra C route when on), plus AB1's and AB2's existing ones. Fixed constants (stated, not switches): §1, E_max 150 contact-h, ρ 1, clip [1, 2], slow clock 250 contact-h, D repair level 0.05/j².

## 8. What it cannot express, and open
- Coercive control that calms her in the moment (slow lane only); harm delayed past 30 s; answers that are not onsets; her harm to him.
- The depressed-but-answering partner is still closed in 27–31 % of runs by ~87 h (needs norm re-freezing).
- The stopped partner feeds ~23–40 contact-h after stopping.
- A honeymoon versus repair: only clean time tells them apart; lenient's first harm phase is unprotected (0.44–0.49 on long cycles).
- Twin control at 7.2× RMS.
- The 30 bids/h assumption; r on real webcam data; the routing-hold rule not re-simulated.
