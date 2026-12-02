# AD2. The Return Route, deeper: learned waiting, letting go by her life, AC1 in series

IS-v2 round AD, line 2 (expected return and letting go). **Parent:** AA2 (T2 before it). **Shared component:** AC1 in form, with CAC1's repair (liveness from his answers only). **Critics answered:** CAA1 and CAA2 on AA2. Written 2026-12-02 under round-AD/00-brief.md and the coordinator's later operator rule (no hand-coded behaviour; a hand-set table). I opened no other round-AD design.

**Tags.** [AA2 §x] / [T2 §x]: unchanged from the parent; its checks stand. **[ad2: file]**: my numpy scripts in /tmp/claude-0/ad2/ (gate.py, route.py, twin.py). Toy streams with stated constants. They test the mathematics and the wiring and say nothing about people. All hours are contact-hours; 2 contact-h per day.

**Renaming.** AA2's depth Ω_j is written **Λ_j** here, because AC1 uses Ω for the not-harm test.

---

## What changes from AA2

| AA2 | AD2 |
|---|---|
| "Overdue" = T2's S_j < 0.5, a fixed line | **P_j(gone \| d)**: a posterior that he is not coming back, learned from his own past overdue absences (§1.1). Waiting, lateness, letting go and the gate's latch all read it |
| Letting go at a_c F whenever overdue | at a_c · F · P(gone \| d), so a known traveller is waited for and a new partner less so (§1.2) |
| Depth falls on a 3-year clock, by construction | **`depth.falls`, no default** (§1.4) |
| Release to 0 with drains off | **`letgo.floor` ∈ {none, learned}, no default**. "Learned" is the share of her own need-free knowing that still runs through his tokens, so it is not a fixed δ (§1.3) |
| W might fund new depth | **`depth.zero_sum`, no default**, stated (§1.5) |
| `mourn.drains` share ρ fixed | still a switch, no default; when on, ρ_j is his timed bins' learned hit rate (§1.3) |
| F's reference undefined | her own throughput on days with him, frozen when P(gone) first passes ½ (§1.2) |
| Z2 gate, AA4 placeholder | **AC1 in series**, its form and stated constants, liveness from answers only (§2) |
| Twin control 9.5–10×, one run | new protocol: control reaches the gate, continuous measures, bootstrap lower bound. **It fails at 4–6×** (§3) |

---

## 0. Numbered responses

### 0.1 CAA1 on AA2

1. **AA2-1(a), `depth.falls` decided by construction.** Taken. The fall term runs only under `depth.falls` = on; with it off, depth only grows on contact days. Which days count when he is present but the gate is closed is set by `detach` (AC1's g = 0: nothing accrues, so under `detach` = off those days are skipped like announced absences). Beyond the switch, what she learns: the fall term compares the day's contact with **her learned reference Ê_j** (§1.4), not with a fixed hour, so "less than usual" is relative to their own history.
2. **AA2-1(b), release to zero.** Taken. `letgo.floor` applies to both letting go (§1.2) and draining (§1.3), with no default. The "learned" setting replaces AA2's fixed δ = 0.15 with **u_j**, the share of her need-free knowing flow that still runs through his tokens (places, routines, words of his). A floor exists only where her life still passes through him, and it falls if her life re-routes. Continuing bonds (Klass et al. 1996) appear as something she keeps doing, not as a constant [ad2: route.py, §4.3].
3. **AA2-1(c), `depth.zero_sum`.** Stated: in AD2, new depth is new volume and does not draw from W. Drawing from W is `depth.zero_sum` = on, no default (§1.5).
4. **AA2-2, the 0.48 figure.** It does not follow from AA2's equation; CAA1 and CAA2 both get 0.547. Withdrawn. Corrected figures, with a cut-back from 2 h to 20 min a day [ad2: route.py]: `depth.falls` off, 0.600 after a year (depth never falls); on, with the learned reference, **0.517** (Ê_j moves 2.0 → 1.53 h on the same slow clock, so the fall slows as she relearns him). Every contact day updates depth; days without contact that are not overdue do not. A partner who comes every other day loses nothing between visits. Stated.
5. **AA2-3, hours, not how they felt.** Taken in the down-weight-only form. E_j counts **answered need-free bids** (responsiveness), not time sat together: E_j = (hours) × (answers to her need-free acts)/(reference answers). The reference for growth is **Ê_world**, learned from her contact with anyone; with one partner it starts from a G0 prior (a debt, §6). Relief never enters, so CT2's O1 loop cannot return. A mild-cold partner inside AC1's δ who rarely answers deepens slowly.
6. **AA2-4, no rise, no oscillation, no rumination.**
   - **Oscillation:** F is her day's throughput, so a full day lets go and a withdrawn day holds. The course is jagged, not smooth.
   - **Waiting before grief:** §1.1 gives a waiting phase. Letting go is slow while his absence is still inside his own history, then speeds up (§4.2). This is protest then despair in the order Bowlby described, from one learned quantity.
   - **Peak at ~4 months:** not produced. The level equals depth on the daily mean and depth never rises while he is away. Listed in §8.
   - **Rumination:** still cannot slow letting go, by design (Principle 6). Listed.
   - **a_c as temperament:** listed as a debt (§6).

### 0.2 CAA2 on AA2

7. **AA2-1, depth blind to amount.** Taken through items 4–5: growth reads E/Ê_world, and the fall (under `depth.falls`) reads E/Ê_j, so both are amount-sensitive. Three minutes a day no longer holds half depth when the fall is on. When it is off, it holds whatever was grown, which is what "off" means.
8. **AA2-2, F's reference.** Taken, learned rather than fixed: F_t = her need-free knowing throughput today / her mean throughput on days he was present, frozen when P(gone) first passes ½. The weak positive feedback (W grows → more to know → F up) is stated and bounded: F counts throughput, not the size of W.
9. **AA2-3, reactive leak and control at the edge.** Rerun under the new protocol (§3). It does not pass.
10. **AA2-4, quote hours as max(Γ, Ω).** Done (§2.2). The liveness threshold is AC1's; with liveness read from answers only, false closures on a depressed partner who answers are 0 % (CAC1's figure, not re-run here).
11. **AA2-5, the seat clock.** Ablation prediction stated before building: *remove the seat clock and, after a one-week move to new hours, her anticipation re-locks only as the timed bins re-learn (on the order of the bin learning rate's 5–10 visits), instead of within 1–2 visits above half depth.* Still not simulated (§8).

### 0.3 The round's known repairs and the operator rule

12. **AC1 plugged in with its constants, its escrow, no decay of my own.** §2. Escrow never writes depth (AC1 §2.3).
13. **Reactive-twin control by the new protocol.** §3.
14. **`mourn.drains` stays a switch.** §1.3.
15. **Operator rule (no hand-coded behaviour).** Two places where AA2 hard-coded behaviour are replaced by things she learns: the overdue line (now P(gone | d) from his own absences), and the floor (now u_j). No scenario below was fixed by changing a rule or constant: the twin failure in §3 is reported, not patched. Every remaining hand-set number is in §6 with how it could be learned.

---

## 1. The return route (items 1, 2, 4)

Unchanged: the sheet, pools per seat, the read and write solves, hazard heads, B6 return band, the hurt reflex and reserve, the timed write and its exact conservation, weekday mourning, the level profile with daily mean exactly Λ_j, every carried constraint [AA2 §1.4–1.6, T2 §1, §4].

### 1.1 Waiting: a learned posterior that he is gone

She keeps, per seat, the lengths of his past **overdue** absences h_j = {d₁, d₂, …}: absences that ran past at least one timed bin she expected him in. Ordinary gaps between visits are already carried by the timed bins and are not counted. The survival of an absence is a Dirichlet-process posterior:

  S_j(d) = [#{dᵢ > d} + c · S₀(d)] / (|h_j| + c),

with an innate prior S₀ (lognormal, median 2 days, log-sd 1.5) and weight c = 2. Bayes on "this absence is permanent" with an innate prior π:

  P_j(gone | d) = π / (π + (1 − π) S_j(d)),  π = 0.05.

- Everything about waiting reads P(gone):
  - letting go (§1.2);
  - the mourning step's re-timing rate [T2 §4.4], now scaled by P(gone);
  - the AC1 Γ latch, which decays when P(gone) > ½ (the candidate's "overdue clock" input to AC1 §2.5).
- Lateness ℓ is unchanged [T2 §4.2]: it is the hazard of the hour (is he late tonight?). P(gone) is the hazard of the relationship (is he coming back?). The two are separate and both learned from occurrence.
- **Announced trips:** an understood announcement (Claude's layer, via the route's existing B6 band) sets the expected return; until then P(gone) is held at π. As [AA2 §1.7].
- **Reunion teaches waiting.** When he returns, the absence length goes into h_j. A partner who once came back after a year will be waited for longer next time (§4.4). Nothing about this is a rule; it is his own history.

### 1.2 Letting go by her life, gated by the posterior

On each absent day d:

  Λ_j ← Λ_j − a_c · F_t · P_j(gone | d) · (Λ_j − Λ_j^floor),

with the removed volume moved to the world pool W. F_t as in item 8. Λ^floor is 0 or u_j·Λ_j(loss) under `letgo.floor` (§1.3).

### 1.3 `letgo.floor` and `mourn.drains` (switches, no defaults)

- **`letgo.floor`** ∈ {none, learned}. Learned: u_j = (30-day mean share of her need-free knowing flow that runs through his tokens). If her days still pass through his places and routines, a residue stays. If new people and places replace those routes, u_j falls and the residue goes with it.
- **`mourn.drains`** (on/off). When on, each mourning step's re-timed volume ΔT also drains a share ρ_j of Λ_j above the floor: Λ ← Λ − ρ_j (ΔT/T₀)(Λ − Λ^floor). ρ_j is **his timed bins' learned hit rate**, so missed evenings from a reliable partner drain more than from an erratic one. Whether missed evenings may lower yearning at all remains the operator's question.

### 1.4 What feeds depth, and `depth.falls` (no default)

On each contact day: E_j = Σ (contact-hours while AC1 delivers live intake, I^del excluded) × (answers to her need-free acts that day)/(Ê_world).
  Λ_j ← Λ_j + (Λ_max − Λ_j) · min(1, E_j/Ê_world)/τ_f − **[`depth.falls`]** Λ_j (1 − min(1, E_j/Ê_j))/τ_s,
  Ê_j ← Ê_j + (E_j − Ê_j)/τ_s.

- Depth writes only while AC1's Ω = 1, never from escrow, and E reads I^acc-side quantities only (AC1 §3).
- Λ_max = 0.6 is a unit, not a behaviour. τ_f = 60 and τ_s = 1,095 contact days are debts (§6).

### 1.5 `depth.zero_sum` (no default)

Off: new depth is new volume; W only receives. On: Σ_j Λ_j + W is conserved over her life; growth on seat j draws from W pro rata to the routes his tokens used. Under on, a new love can only grow out of what she has let go of or never spent.

---

## 2. Contact: AC1 in series (items 3, 4)

Reading him through her body is unchanged [T2 §3]. The gate is AC1 as written, with CAC1's repair: **liveness reads his answers only** (S^b); turning away belongs to AC1's D check.

### 2.1 What AD2 supplies and takes (AC1 §3)
- **Supplies:** the coin and disjoint windows for her scored bids (30/h); σ̃ need-free; e and m; content bin; his signed onsets; I^acc from need-free quantities; her absence-period σ̃ sd; D^bond at release; and the overdue input P(gone) > ½ for Γ's latch decay.
- **Takes:** I^del as the only intake her bond need consumes; harm events to the hurt reflex under `gate.harm_route`; the state.
- **Obligations kept:** no learner reads Ω, g, C, D, L, E, P or the log; depth writes only while Ω = 1; learned targets use I^acc.

### 2.2 Time to feed in series, and depth after it [ad2: gate.py]

My gate.py is a **simplified** AC1: Γ is a Kelly e-process on per-bid sums of 51 probe scores at SNR r; Ω is a single mean test (H: mean relief ≤ −δ) with sd 0.86, calibrated to AC1's neutral wait; C at 3 h. No tail test, D or bins. 3 seeds × 150 runs, 200 h. Hours = max(Γ, C, Ω).

| r | Γ median (h) | Neutral: feed median (q90) | Warm: feed median (q90) | AC1 (neutral / warm) |
|---|---|---|---|---|
| 0.03 | 14–16 | 23–26 (38–39) | 16 (25–26) | 19–21 / 13–19 |
| 0.05 | 5–6 | 22–24 (36–37) | 10 (16–17) | 19–21 / 13–14 |
| 0.10 | 1.3–1.5 | 20–24 (36–40) | 9–10 (15–17) | 19–21 / 13–14 |

- Ω sets the wait at r ≥ 0.05 and shares it with Γ at 0.03, as AC1 found. My warm partner opens faster than AC1's because my Ω has no tail test.
- Contact between Γ passing and Ω opening (~17 h for a neutral partner at r = 0.05) goes to AC1's E_u. It is released as afterglow and **never writes depth**.
- **Depth with the gate in series** (2 h a day; arithmetic from §1.4 at w = 1):

| | day 60 | day 180 |
|---|---|---|
| AA2, no shared gate | 0.38 | 0.57 |
| neutral, r 0.03–0.10 (feeds from day 11–13) | 0.33 | 0.56 |
| warm, r 0.05–0.10 (day 5) | 0.36 | 0.57 |
| warm, r 0.03 (day 8) | 0.35 | 0.57 |

The shared gate costs the first two months about an eighth of their depth and is invisible by six months.

---

## 3. Twin test under the new protocol (item 9) [ad2: twin.py]

**Set-up.** 400 coupled pairs (every random draw shared), 90 days, 60 scored bids per contact day, simplified Ω in series from day 0. Twin A has a deficit era on days 3–13, adding 20 need-added bids a day. The era lies **before** Ω opens (feed is on about day 11), so it reaches the gate. Twin B never has the era.
- **Reactive arm:** his answer rate +0.02 and her relief mean +0.008 for 10 days after the era (his mood). Her need-added acts never enter the gate, the pool or depth.
- **Positive control (the bug the arm guards against, CAA2 §0.4):** need-added bids scored as need-free. They enter Ω's evidence with relief +0.1, and their answers (+0.25) write the pool and E.
- **Metrics:** continuous magnitudes per pair, no ceiling: |Δ delivered contact-h|, |Δ pool writes|, |Δ Λ| at day 90. Ratio of means with a one-sided 95 % bootstrap lower bound (2,000 resamples).

| Measure | Reactive mean | Control mean | Ratio | 95 % lower bound |
|---|---|---|---|---|
| delivered contact-h | 1.28 | 8.03 | 6.3× | 5.6× |
| pool writes (answers) | 25.4 | 137.9 | 5.4× | 5.1× |
| depth Λ | 0.016 | 0.069 | 4.3× | 3.8× |

**It fails the tenfold rule on every measure.** The residue is not a bug that a mask removes. Her need-added acts already write nothing. The residue is his later behaviour: a happier partner answers more and calms her more, and that is real experience of him. It moves Ω's opening day and so every downstream store. Under the operator rule I did not tune the control or the era to pass.
- What learning could change: nothing in AD2 should learn to *discount* a partner's genuine change.
- The open question is the rule, not the design. Either G3 accepts a stated residue in minutes (here ~1.3 contact-h of 180 delivered, 0.7 %), or `reply.to_need.writes`-style switches must extend to "his mood after her need" (no mask can see it). Recorded for the critics.

---

## 4. Courses over months [ad2: route.py]

Toy constants: a_c 0.004, π 0.05, S₀ as §1.1, mourning rate 0.05/day × P(gone), u₀ 0.3. "New life" re-routes her flow at 1 %/day (u decays); "quiet" does not. Λ at loss = 0.6. Deterministic; no seeds needed.

### 4.1 A trip against a loss (known traveller: four past overdue trips of 5, 8, 12, 14 days; F = 1; floor none; drains off)

| Day absent | P(gone), known traveller | Λ, known traveller | P(gone), new partner (no history) | Λ, new partner |
|---|---|---|---|---|
| 10 | 0.12 | 0.598 | 0.27 | 0.596 |
| 30 | 0.82 | 0.568 | 0.60 | 0.574 |
| 91 | 0.97 | 0.453 | 0.91 | 0.472 |
| 182 | 0.99 | 0.317 | 0.98 | 0.334 |
| 365 | 1.00 | 0.152 | 1.00 | 0.162 |

- A 10-day unannounced trip costs a known traveller 0.3 % of depth (AA2: 2.4 %), and 96 % of the timed share is kept (0.575 of 0.6; AA2's evening volume fell to 0.74 of start).
- At 30 days the known traveller is given up on **faster** than a stranger: his trips never ran past 14 days, so day 30 is outside his own history, while a stranger's history is only the broad prior.
- The announced trip is exact, as in AA2.

### 4.2 Mourning a known partner, under each setting of the switches

| Life | `letgo.floor` | `mourn.drains` | 30 d | 6 mo | 1 y | 5 y | 10 y |
|---|---|---|---|---|---|---|---|
| new life (F 1) | none | off | 0.568 | 0.317 | 0.152 | 0.000 | 0.000 |
| | none | on | 0.377 | 0.142 | 0.068 | 0.000 | 0.000 |
| | learned | off | 0.576 | 0.349 | 0.174 | 0.001 | 0.000 |
| | learned | on | 0.432 | 0.209 | 0.107 | 0.000 | 0.000 |
| quiet (F 0.2) | none | off | 0.593 | 0.528 | 0.456 | 0.142 | 0.033 |
| | none | on | 0.395 | 0.236 | 0.204 | 0.063 | 0.015 |
| | learned | off | 0.595 | 0.550 | 0.499 | 0.279 | **0.203** |
| | learned | on | 0.456 | 0.345 | 0.323 | 0.224 | **0.190** |
| quiet, slowly changing (0.1 %/day) | learned | off | 0.595 | 0.548 | 0.492 | 0.192 | 0.053 |

- A full life lets go of him almost entirely, even with a learned floor, because the floor falls as her routes change.
- A quiet life whose days still pass through him keeps about a third of the bond for good. A quiet life that slowly changes keeps under a tenth by ten years.
- The first month of letting go is slow while P(gone) is still low: the waiting phase of §0.1 item 6.

### 4.3 His return after a long absence

- **He returns after 300 days** (F = 1, switches off). Λ is 0.198 at his return. Γ's latch has decayed (P(gone) > ½ since about day 20), so AC1's Γ must pass again: 14–16 / 5–6 / 1.3–1.5 h at r = 0.03 / 0.05 / 0.10. During that time g = 0 and nothing accrues, not even escrow. Ω keeps its state, so Ω does not re-test.
- **Regrowth** at 2 h a day, starting once Γ passes: 0.36 at 30 days, 0.45 at 60, 0.58 at 180. Depth comes back on the fast clock; the lost years do not count against him.
- **She will wait longer next time.** With 300 added to his history, a later 180-day absence gives:

| Second absence, day | P(gone), before he ever came back | Λ | P(gone), after he came back once | Λ |
|---|---|---|---|---|
| 30 | 0.82 | 0.568 | 0.26 | 0.587 |
| 90 | 0.97 | 0.455 | 0.27 | 0.551 |
| 180 | 0.99 | 0.319 | 0.27 | 0.500 |

- Prediction: a partner who left once and came back is waited for, longer and with more of the bond kept, the next time he goes. The same mechanism makes her slow to let go of a partner who leaves and returns repeatedly. That is the cost of learning waiting from him, and it is stated, not patched.

### 4.4 Reunion, what she feels (item 2)

On his return, the hazard of the hour and the relationship posterior both resolve. With the gate still re-passing at low r, **the reunion's first hours are experienced but do not feed her need**. Recognition is the face-identity path, not the gate. Whether a recognised returning partner should bypass a re-test is not decided here. Changing it would mean the Γ latch decays on identity rather than on P(gone), which is the learning route the operator rule asks for. It is left as an open question for AD1, the owner of the shared component.

---

## 5. Items 1–10 in brief

1. **State:** [T2 §1], [AA2 §1]. Added per seat: h_j (absence lengths, capped at 64), u_j, Ê_j, P(gone), F reference. About 70 more numbers per seat, plus AC1's ~70.
2. **Emotion as regions:** [T2 §2], [AA2 §5]. Added trajectories: waiting (P(gone) low, timed share intact, yearning concentrated at his hours), then despair and letting go (P → 1, Λ falls at the F rate), then reunion (§4.3); and "waited for longer after he once came back".
3. **Reading him:** [T2 §3]; gate per §2.
4. **Needs:** [T2 §4], [AA2 §1.4] with §1 here. Pull fades to zero at satiation; intake only I^del; per-seat pool; nothing learned targets his expressions; echo masked.
5. **Learning by living:** [T2 §5]. Added, all from her own experience of him: h_j at each return; u_j daily from her knowing flow; Ê_j and Ê_world on contact days; F reference frozen when P(gone) first passes ½; ρ_j as his bins' hit rate. Replay writes none of them.
6. **Outputs and Claude:** [T2 §6], unchanged.
7. **Training:** [AA2 §4] and [T2 §7]: $85–240 per run, sweep of 6 ≈ $0.5–1.5k (estimates). Added G0 fits: S₀ and π from Seamless and published separation data where possible (§6); AC1's G0 under $1.
8. **Inference:** [T2 §8]: ≈ 0.5–0.6 GB, 8–25 ms per tick (estimate). The new per-seat updates are daily and negligible; AC1 is below 0.1 ms per tick.
9. **Evaluation:** [AA2 §9], with these changes:
   - **G3** uses §3's protocol (gate-reaching control, three continuous measures, bootstrap lower bound) and currently fails.
   - **G13** checks §4's courses: the daily mean level equals Λ; half-life a_c F P(gone).
   - **G15 (new), learned waiting:** feed a synthetic absence history and check P(gone | d) against the closed form; an announced trip must stay exact.
   - Ablation predictions written before building:
     - *remove h_j* (P from S₀ alone): a known traveller's 10-day trip costs as much as a stranger's (P 0.27 instead of 0.12), and a partner who once returned is not waited for longer;
     - *remove u_j* (floor none): quiet-life depth at ten years falls from 0.20 to 0.03.
10. **Cannot express; open:** §8.

---

## 6. Hand-set table (debts, not settings)

| Constant | Value | Where | Could it be learned, and how |
|---|---|---|---|
| α (Γ, Ω opening) | 10⁻⁴ | AC1 | It is an error budget, not a behaviour. It could be set from her own cost of a false open against a missed partner, but a learned α breaks Ville's guarantee unless it is fixed in advance. Debt kept deliberately. |
| δ, ζ, c, q₀, q_c, α_c, τ_m, b | 0.15, 0.075, 2, 0.065, 0.045, 1/(3·10⁴), 0.2, 0.3 | AC1 Ω | They define "harm". q₀ and q_c could be fitted at G0 from the severe-strain rate in ordinary Seamless sessions; δ from her relief noise. A per-partner fit would let a harmful partner set his own bar, so they stay fixed per person. |
| 30 scored bids per contact-h | 30 | AC1 | Measure at G0 (natural topic-initiating rate); it then scales every Ω hour. |
| E_max, ρ (release rate) | 150 contact-h, 1 | AC1 | E_max could follow her learned bond deficit range; ρ from her afterglow at G0. |
| 250-h slow release clock | 250 | AC1 | From the cycle lengths of cycling harm, where any data exist (AC1 says the same). |
| clip [1, 2], D latch ln 10³, repair 0.05/j² | — | AC1 | The clip could be learned from her absence-variance history; the D levels are error budgets (as α). |
| Liveness threshold h | AC1's | AC1 | Set by run length on live partners at G0. |
| Λ_max | 0.6 | §1.4 | A unit. Harmless. |
| τ_f (growth) | 60 contact days | §1.4 | It could be fitted to how fast her anticipation hazards sharpen on a new partner (both are learning about him), tying growth to her own learning rate rather than a clock. Not done. |
| τ_s (fall, and Ê_j's clock) | 1,095 contact days | §1.4 | Only active under `depth.falls`. It has no data source short of years; a temperament axis. |
| Ê_world prior | G0 median answers per contact-h | §1.4 | Replaced by her own contact with others as they accrue. |
| a_c (letting-go rate) | 0.004 per F-day | §1.2 | A temperament axis (Bonanno 2004: courses differ widely). It could be learned only from her own past losses (other seats), so it is innate for a first loss. |
| π (prior that an absence is permanent) | 0.05 | §1.1 | It could be learned from her world: the share of other seats' overdue absences that never ended. Innate until she has lost someone. |
| S₀ (median 2 d, log-sd 1.5), weight c = 2 | — | §1.1 | Prior over absence lengths, fittable to published separation-duration data at G0; c sets how fast his history overrides it. |
| Γ latch decays at P(gone) > ½ | ½ | §1.1, AC1 input | A decision threshold. Could follow her loss from a false re-test against a false hold; not learned. |
| mourning rate | 0.05/day × P(gone) | §1.1 | It could be her timed-bin learning rate itself (the bins un-learn his hours as they learned them). Partly learned. |
| A (timed amplitude) | 0.25 | [AA2 §1.4] | It could be the learned concentration of his arrivals by hour (entropy of the bins). Should be learned; not yet. |
| ρ_j (drains share) | learned (his bins' hit rate) | §1.3 | Learned. |
| Floor u_j | learned | §1.3 | Learned. |
| F reference | learned (her days with him) | item 8 | Learned. |
| μ₀, κ_z (seat clock) | — | [AA2 §1.6] | Fit at G0 to re-entrainment in long Seamless series; unsimulated. |

Every switch (`depth.falls`, `letgo.floor`, `mourn.drains`, `depth.zero_sum`, `detach`, `reply.to_need.writes`, AC1's, [AA2 §10.1]) has no default. Under each switch's "on" setting, what she learns (Ê_j, u_j, ρ_j, h_j) sets how much it does.

---

## 7. What the round asked for, checked

- AC1 in series at r = 0.03, 0.05, 0.10: §2.2.
- A trip against a loss: §4.1.
- Mourning over months with and without new life, under each switch: §4.2.
- His return after a long absence: §4.3.
- Twin test under the new protocol: §3 (fails, reported).

---

## 8. What AD2 cannot express, and open

- **Yearning that rises after a loss** (peak at ~4 months). Depth never rises in absence.
- **Rumination slowing grief.** Excluded by Principle 6.
- **Depth that falls during an announced, loveless separation.**
- **Letting go with the engine off**, unless `own.time`.
- **Twin rule:** the reactive residue is 4–6× below the control (lower bound 3.8×). It is his genuine later behaviour, and it cannot be masked.
- **Reunion at low r** feeds nothing for 14–16 h while Γ re-passes. Identity-based latch retention is for AD1 to decide.
- **A partner who leaves and returns repeatedly** is waited for ever longer, which can keep her bound.
- **Open:** gate.py is a simplified AC1 (no tail test, D, bins or liveness). Not simulated: the seat clock; F under real deployment; u_j's dynamics, which are a toy rate here; the frozen-heads question (CT1 X2) [AA2 §10.2].
