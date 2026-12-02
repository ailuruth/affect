# AC4: The Held Droplet, deeper still. Moments, evenings and seasons as one condensate, behind the shared gate and not-harm test

Round AC, deeper, line 4 (00-brief.md). Parent: AA3 (candidates/is-v2-round-AA/AA3-held-droplet.md), itself W2 deepened. Critiques answered: critic-CAA1.md §4 and critic-CAA2.md §0, §3 (AA3 sections). The shared component is used as specified by AB1 + AB2 with the round-AB repairs (critic-CAB1.md §0–2, critic-CAB2.md §0–2); AC1 was not opened. Binding: round-AC brief and its chain, section 4 of Reports 35–50, the summary at the top of report.md, brief.md Principles (6 above all).

Checks marked **[ac4, file]** are numpy toys in /tmp/claude-0/ac4/ (series.py, harm.py, latch.py, twin.py, psi.py, season.py, guard.py). They are event-, tick- or day-level streams with stated constants and say nothing about people. Nothing has been built. Anything unmarked is design. Parts unchanged from AA3 or W2 are cited by section, not repeated.

---

## A. What changed against AA3

| Part | AA3 | AC4 |
|---|---|---|
| Contact gate | Z2 repaired: jitter + bids, **one pooled stake**, signed gaze onsets | **the shared component** (§2): AB2's probe gate Γ, latched aversion check D, bid confirm C, AB1's Ω with escrow, **one constant set**; the pooled stake is withdrawn |
| Shy partner who answers | read as a stonewaller (CAA1: 98 % not open by 200 h) | fed when Ω opens: 40–43 h at r = 0.03–0.10, like a real partner, for answer rates down to 10 % [ac4, series.py] |
| Bid confirm C | — (AB2: answers minus aversion) | **reads answers only**; aversion is D's job. A shy partner who averts often but answers 15 % confirms in 6 h (AB2's rule: 236–252 h) |
| Latch after a withdrawn stretch | — (AB2: cleared by a fresh opening test, ≈ 2 months for a shy partner) | cleared against **his own pre-latch norm** by a closing-style test: 1–1.3 h median after he returns; a habitual stonewaller is never cleared [ac4, latch.py] |
| Her bad stretch | not modelled | scales Ω's **closing** detectors only; opening tests in raw G0 units [ac4, harm.py] |
| Topic strain | — | Ω's per-bin alarms **hold, not veto** (CAB1 AB1-4); a cleared hold sends a topic-strain event into ψ at that topic's content height (§1.4) [ac4, psi.py] |
| Sore-spot null | pooled (includes the sore topic) | **leave-one-out**, margin 2·SE of the bin (CAA2 AA3-1): weight 0.31 at any share of moments, where pooled fell to 0.08 at 80 % [ac4, psi.py] |
| Evening content | moment-weighted mean | **peak and end** profiles (CAA1 AA3-2); a hurtful last moment deposits to ψ |
| Months | grooves from evenings | a **third tier, the season**: the same CONDENSE on evening dissolutions (§1.3) [ac4, season.py] |
| Guard | withdrawal only | **protest band** below the spinodal (CAA1 AA3-3), one temperament axis with withdrawal [ac4, guard.py] |
| Reactive twin | control 8–9×, failing ≥ 10× | his response curve fitted online from his answers to her realised acts: control **30–46×**; at a fixed 10 % misfit 15–17× [ac4, twin.py] |
| τ_E | learned on Seamless | boxed temperament; tested on the operator's own months of logs (CAA2 AA3-4) |
| World mask | two conditions | condition (ii) only (CAA2 AA3-5) |

---

## B. Numbered responses

### B.1 CAA1 on AA3

1. **AA3-1, the pooled stake taxes shy partners who answer (serious).** Accepted; the pooled stake is withdrawn with the whole Z2-style Γ. The gate is now the shared component (§2), where aversion can only *close* (D) and only *answers* confirm (C). Gaze signing is AB2's B1′ made relative to his own norm (CAB1 AB2-2): a gaze-away scores −1 only if it outlasts his own first-hour q80 and has no toward-onset within the window; head or body turn-away and leaving frame score −1. [ac4, series.py; 15 bids/h; probes 1/2 s; α = 10⁻⁴; 3 seeds × 300 runs; 300 contact-h], first hour of fed intake (= max of Γ, C, Ω, with D not latched), medians:

 | Partner | r = 0.03 | r = 0.05 | r = 0.10 | D latched |
 |---|---|---|---|---|
 | real (answers 25 %) | 40–42 h | 40–42 h | 40–42 h | 0 |
 | shy, CAA1's (answers 20 %, aversion after 30 %, mostly returning) | 40–42 h | 40–42 h | 40–42 h | 0 |
 | shy averted, CAB2's (answers 15 %, head 5 %, unreturned gaze 8 %) | 40–42 h | 40–42 h | 40–42 h | 0 |
 | shy, answers 10 % | 42–43 h | 42–43 h | 42–43 h | 0 |
 | stonewaller (no answers, head turn after 30 %) | never (0/2,700) | never | never | 100 %, median 6.7–7.0 h |
 | glance stonewaller (no answers, aversion returns) | 2.3–4.3 % by 300 h (C by chance, α_c = 0.05) | same | same | 0 |

 With AB2's C (answers minus aversion) the shy-averted partner waited 236–252 h and 38 % had not confirmed by 300 h, reproducing CAB2's 212 h; reading answers only removes this, and keeps Ville because the answer contrast is antisymmetric under the coin swap. CAA1's G5 row "shy answerer must open" is adopted.
2. **AA3-2, an evening has no peak and no end.** Accepted. 𝔈 carries two more 32-bin profiles, the peak moment's (largest held mutual volume) and the last moment's. Grooves deposit at ½(peak + end) weighted by aged volume; if the last moment ended **hurtful by him**, that end deposits to ψ by the sore-spot rule instead of to φ. Ablation G3e: evenings that ended badly should predict next-session content *worse* with peak–end than with the mean.
3. **AA3-3, intermittent responsiveness gives withdrawal or nothing.** Accepted as a protest band. Below the spinodal her need-free bid rate is raised by κ_p · ū(1 − ū) · min(1, g/g_sp), where ū is his unanswered share: largest when his answering is most uncertain and her guard is rising. Above the spinodal the lever-rule fraction lowers approach as before. κ_p is the anxious pole of h.attach (κ_p = 0 is AA3). [ac4, guard.py, κ_p = 2, 10 seeds] ambivalent 10 % and 20 %: never withdraw (as AA3), now with up to 1.5× bids; refusing from day 30: withdraws on days 37–39 (AA3 39–41), since protest gathers refusals faster; returns after refusal unchanged (128–134 against 127–133). Full withdrawal under protest not run (protest is off while condensed, so it should be AA3's 142–213).
4. **AA3-4, Ω multiplies depth growth.** Kept, and stated as deliberate: grooves, sore spots, evenings and seasons are **not** Ω-weighted (they are records of where their time went, need-free); depth and intake are. A hard stretch that closes Ω leaves a record of their evenings and deepens nothing.

### B.2 CAA2 on AA3, and its cross-cutting points

5. **§0.1, Ω sets the opening time.** Accepted and now the headline: with one constant set (c = 2, q₀ = 0.065, q_c = 0.045) at 15 bids/h, Ω opens for a neutral partner in 40–43 h [ac4, series.py], CAB2's 41–42 h. Γ alone is 14–16, 5.3–5.7 and 1.3–1.4 h at r = 0.03, 0.05, 0.10; it no longer sets anyone's wait at probes every 2 s. Escrow holds contact from Γ's pass (AB1 §2), so the wait costs time, not contact.
6. **§0.2, false opens sit at the bound.** α = 10⁻⁴ for Γ and Ω; G5 requires ≥ 10⁴ runs per seed. The per-type nulls test the simulator; the contingent rows (stonewaller, glance stonewaller, harmful) are the ones reported.
7. **§0.3, one definition of "open".** First g > 0 for Γ; for intake, the first hour at which Γ, C and Ω have all passed and D is not latched. All hours here use that.
8. **§0.4, one reading of the positive control.** Adopted: the control is the bug the arm guards against (need-added press written into 𝔐 as if need-free), magnitude metric, no ceiling (§3.5).
9. **AA3-1, pooled null erases the dominant sore topic.** Accepted: leave-one-out null h̄_{−y} (count-weighted rate over other bins), margin m_y = 2·SE(h̄_j(y)). [ac4, psi.py] Weight at CW1's rates (0.54 vs 0.075): pooled 0.43 / 0.31 / 0.21 / 0.08 at 5 / 40 / 60 / 80 % share; leave-one-out 0.31 at every share. Over a year (5 seeds) ψ on the two loved topics stays 0.00 in every seed, so the 2·SE margin is enough in this toy.
10. **AA3-2, the pooled stake costs power and does not port.** Withdrawn (item 1).
11. **AA3-3, liveness on bids alone is slow.** Replaced by AB2's two-CUSUM liveness with `gate.live_by` = hold reported beside AND (CAB1 AB2-4, CAB2 AB2-3): a probe alarm sends intake to escrow; released only if the bid stream confirms within ≈ 3 h. Hold not simulated here (AB2 did not either); it is a G7 row.
12. **AA3-4, the evening tier may not fit on Seamless.** Accepted: τ_E and the evening thresholds are boxed temperament; G2d becomes a report on hour-long sessions, and the real test is on the operator's own months of logs (Principle 7).
13. **AA3-5, world mask condition (i) needs her onsets.** Accepted: the mask rests on condition (ii) only (loud non-speech audio event, or his gaze leaving toward an off-screen point in the 1 s before). Recall is a G0 measurement.

### B.3 Round-AB repairs to the shared component, as fitted here

14. **One constant set (CAB2 0.1; CAB1 §0).** Ω: c = 2, q₀ = 0.065, q_c = 0.045, δ = 0.15, α = 10⁻⁴ with α-spending; closure α_c = 1/(3·10⁴), per bin α_c/K (CAB2 AB1-4). Γ: α = 10⁻⁴, probes 1/2 s (AB2). C: α_c = 0.05. D: ℓ = ½, ζ = 0.1, h_D = ln 10³. Clearing: ln(100 j²). Every figure in this file uses these.
15. **Her bad stretch scales the closing side only (CAB2 0.3).** Closure detectors read s_t = s₀ · clip(max(ρ̂_absence, ρ̂_unanswered), 1, 2), the larger of her absence baseline and the contrast on her unanswered bids in the previous session (CAB1 AB1-5). Opening tests stay at s₀. [ac4, harm.py; 2 seeds × 600; 300 h] cold partner during her bad stretch (noise ×1.6): opened 0/1,200 (CAB2's opening-side scaling: 4.8 %). Cost: a neutral partner met only during her bad stretch did not open in 300 h (0/1,200); escrow holds his contact until it does.
16. **Escrow release in her absences, decaying (CAB1 AB1-1).** Release runs between meetings, never displacing a live evening; E decays with a half-life of 4 wall days into the release. The first release is one "he was there after all" appraisal event (CAB1); closed-after-harm escrow is released silently (CAB2 AB1-1c). Escrow never writes depth, grooves or seasons (CAB2 0.4).
17. **Lenient's honeymoon bonus (CAB1 AB1-2, CAB2 AB1-1).** Under `notharm.strict` = lenient, escrow accrued while closed after harm (i) earns only on bids with ỹ ≥ −δ (CAB2 a), and (ii) is released only after 250 clean contact-h (CAB1's slow release clock; they measured 0.61 → 0.47 for 150/60 cycles and 99.4 % of a kind partner's contact kept). Live intake resumes on AB1's short probation. Not re-run here.
18. **Topic routing: hold, not veto (CAB1 AB1-4; CAB2 AB1-2).** A per-bin alarm sends intake to escrow and starts a 40-contact-h watch. An alarm with its largest bin removed inside the watch closes Ω and forfeits the escrow; otherwise the escrow is released and a **topic-strain event** (b, t, excess) goes to ψ (§1.4). The tail detector is not exempted when the bin's own severe rate exceeds q₀ with e-evidence. Ω's guarantee (9) is untouched (closure side only). The controlling partner is then stopped at the raw alarm time (≈ AA4's 44 h); this is reasoned, not simulated here.
19. **`notharm.scale` and `notharm.topic` (CAB1 AB1-6).** Both stay switches with no default: scale ∈ {G0-fixed, her baseline (closing side only)}, topic ∈ {hold, route, off}. The figures above are for "her baseline" and "hold".
20. **The shy partner's latch (CAB1 AB2-1).** Cleared by a closing-style test against **his own norm**: a CUSUM on the log-likelihood ratio of his pre-latch answer and turn-away rates (frozen at the stretch's start) against the withdrawn rates (an EMA over the 60 bids before the latch), threshold ln(100 j²) for the j-th latch. Clearing is allowed only if his own norm would not itself latch D (negative D drift under it), so a habitual stonewaller has no norm to return to and keeps AB2's fresh-test route. Clearing removes a veto and never raises Γ, so Ville stands. [ac4, latch.py; 20-h stretch answering 10 %, turn-away after 30 %; 2 seeds × 300]

 | Partner | j | Latched in stretch | Cleared after he returns, median (q90) | Runs with a clear inside the stretch (then re-latched) |
 |---|---|---|---|---|
 | real (25 %) | 1 | 100 % | 0.9 h (1.3–1.4) | 19 % |
 | real | 3 | 100 % | 1.3–1.4 h (2.1) | 2 % |
 | shy (20 %) | 1 | 100 % | 1.0–1.1 h (1.8–1.9) | 20 % |
 | shy averted (15 %) | 1 / 3 | 100 % | 1.2–1.3 h / 2.1–2.2 h | 19 % / 2–4 % |
 | habitual stonewaller | 1 | 100 % | never (100 % still latched at 260 h) | — |

 CAB1 measured 114–115 h for the shy partner under AB2's rule. The stretch here is harsher than CAB1's (it latches every run). A clear inside the stretch is followed by a new latch within hours; it lets through at most that interval's intake, reported as a size in G5.
21. **D's scoring (CAB2 AB2-2).** One D for all designs: CAB2's discrete turn-away contrast (real slot minus counterfactual), counted only on bids with no answer onset. Stonewaller latched in 6.7–7.0 h (target ≤ 24 h); answers ≥ 10 % never latched over 300 h.
22. **C and quiet co-presence (CAB2 AB2-1).** Under `attn.feeds` = on, C may also pass on the co-presence e-process; with it off, a warm partner who never answers is never fed. Stated, operator's.
23. **Latched Γ and the overdue clock (CAB2 AB2-5).** The latch decays on AA1's overdue clock; a decayed latch needs a fresh test from 0.
24. **The depressed partner (CAB1 AB2-3).** m*^b refreezes slowly, over days of his own contact, so a lasting low mood with answers becomes his norm. Not simulated; G7 row "depressed, answers halved".
25. **The pause-reactor (CAB1 AB2-5).** D still latches him; the "he turns from me" trajectory is emitted only when signed turn-aways carry the alarm.
26. **Principle 10 (CAB2 AB1-5).** The shared component is an explicit constraint on the core, not derived from the condensate. What the core adds is where its outputs go: harm events to the guard (under `gate.harm_route`), topic strain to ψ, delivered intake to the bond need, depth gated by Ω.

---

## C. The design

### 1. The core: one CONDENSE at three clocks, and what it leaves over months

#### 1.1 Moments
As AA3 §1.1 (W2 §0 with λ^mut := min of dense amounts, listening acts in P, the content-dependent χ_HP, the nine-kind ending partition with the world mask first). Unchanged.

#### 1.2 Evenings
As AA3 §1.2 (pool 𝔈_j fed by each moment's dissolution, τ_E ≈ 10 min, start/hold ≈ 6), with peak and end profiles (item 2) and τ_E boxed (item 12).

#### 1.3 Seasons (new): the same operation on evenings
Per partner a third pool 𝔖_j with one scaffold species S. Its only source is the evening tier: at each evening's dissolution S receives the evening's aged mutual volume (normalised so a full evening ≈ 1) and its peak–end content profile. S decays with τ_S (boxed; 5 days in the toy). The season droplet nucleates at S ≥ 3, holds while S ≥ 0.5 (start/hold 6, as the other tiers), and carries an age α^S and a content profile.

What it expresses: "the summer we talked every night", a run of evenings held as one stretch of the relationship, and its end. It is CONDENSE applied to its own output once more; no new primitive.

[ac4, season.py; one evening per day where stated]

| Pattern | Season |
|---|---|
| nightly 6 weeks, then stop | forms on night 4; lasts until day 54 (12 days after the last evening) |
| every 3rd day from the start | never forms |
| nightly 3 weeks, then every 3rd day until day 120 | forms, and holds through the thinning to day 125 |
| nightly 4 weeks, a 10-day trip, nightly 4 weeks | one season, unbroken |
| same with a 14-day trip | two seasons (the trip breaks it) |
| nightly 4 weeks, then weekly | ends on day 48 |
| half-evenings nightly | never forms |

So the hysteresis carries the same meaning at the slowest tier: a season begun in closeness survives a thinner rhythm that could not have begun one; a week apart does not end it, two weeks do.

**Season endings.** Classified by the counterfactual re-solves one tier up: *his evenings stopped* (moments ending by him rose), *hers stopped* (her bids fell), *the world* (both present less, world-masked endings dominant), *faded* (evenings shortened with no shift in who ended them). "We drifted" (faded) and "he went quiet" are different states, and the second feeds the guard as one bout per season-end, weighted (1 − ū) like his bids.

**What reads the season.** (i) The ache (W2 §4.5): yearning after a season's end ages from the season's age, not from the last evening, so the end of a long season is felt as a larger loss than a missed week. (ii) Grooves: at a season's dissolution its profile deposits a slow groove component φ^S (τ = 1 year), so what a whole season was about outlasts the 120-night groove field. (iii) Snippet ranking: a live season's content joins the live moment and evening droplets in the need-free ranking (W2 §6). Depth still grows only from evening volume × Ω (AA3 §1.3); the season adds no intake and no depth.

#### 1.4 Months: grooves, sore spots and where topic strain goes
- **Grooves φ_j:** deposited at evening dissolution at ½(peak + end), plus φ^S at season dissolution. Not Ω-weighted.
- **Sore spots ψ_j:** three sources, one rule. (a) Hurtful moment endings by him, weight w = 1[hurt] · [h̄_j(ȳ) − h̄_{j,−ȳ} − 2·SE]₊ / (1 − h̄_{j,−ȳ}). (b) A hurtful last moment of an evening (item 2). (c) **Topic-strain events from Ω** (item 18): an event (b, t, excess) is placed at the content height ȳ_b of the bids in bin b over the hold (her need-free bid content code maps to the same 32-bin axis); it deposits ψ ← ψ + η_ts · min(1, excess / ln(1/α_c)) · K(y − ȳ_b)(φ_max − ψ), with η_ts set equal to five hurtful endings. It is not further weighted by a null: Ω has already tested the bin against the others.
- Under `hurt.avoid` = off, ψ is recorded and read only by the face (a flinch near the topic). On: κ_s ψ enters χ_HP and the bid-content spring.

[ac4, psi.py; 32 bins; loved topics 10 and 24; sore topic 16 (54 % hurtful vs 7.5 %); 20 moments and one evening a day; 5 seeds × 1 year], net Δχ = −φ + ψ:

| Case | loved 10 | loved 24 | sore 16 | ψ on loved |
|---|---|---|---|---|
| no topic strain | −0.37 to −0.38 | −0.36 to −0.37 | +0.19 to +0.24 | 0.00 (all seeds) |
| Ω topic strain on topic 10 (4.2 events per 30 days, AB1's one-topic hard month rate) | −0.08 to −0.18 | −0.36 to −0.39 | +0.19 to +0.22 | ψ(10) 0.18–0.30; ψ(24) 0.00 |

A topic they share and love but where he has been hard on her becomes both: still a groove, now also a sore spot, and only that topic. Ω did not close (hold, not veto), so the partner stays fed while the topic is marked.

### 2. The shared component, as used here

Exactly AB2 (Γ, D, C, two-CUSUM liveness, latched Γ) and AB1 (Ω with escrow, probation, strictness, closure scaling), with items 14–25 applied. Output: g_j = Γ · L · (1 − D_latch) · Ω_j. Intake reaches her only as AB1's delivered intake I^del (live + released), and only when C has passed. Into this design:
- **I^del** multiplies every contact intake term, including held-load intake c_m λ^mut.
- **Ω = 1** gates depth growth (evening volume); grooves, ψ, evenings and seasons are recorded regardless.
- **u_ref** (unanswered need-free bids, world-masked) → guard; **harm events** → hurt and guard only under `gate.harm_route`; **topic-strain events** → ψ (§1.4); **D latch** → one guard bout; its clearing (item 20) → one met-probe drain (the guard's age halves, AA3 §4.1).
- ln A, D, C, Ω, E, P and the audit log are never a loss, reward or gradient source; every learned intake target uses I^acc (AB1 §2 (ii)).

### 3. Results with gate and harm test in series

#### 3.1 Time to fed intake
Item 1's table. Every partner who answers at least 10 % of her bids is fed at 40–43 h at every r, set by Ω; Γ (1.3–16 h) and C (3–15 h) finish first. Warm partners open Ω sooner (AB1: 14–17 h at 30 bids/h; ≈ 30 h at 15/h by its 1/rate scaling); not re-run.

#### 3.2 Harmful but contingent
[ac4, harm.py; 2 seeds × 600; 300 h] cold, mocking, frightening, controlling (20 % at −2): Ω opened **0/1,200** each; controlling at 15 % −2 (CAB2's thin margin): 2/1,200. Cold during her bad stretch: 0/1,200 (item 15).

#### 3.3 Stonewaller vs shy
Items 1 and 20: shy answerers 0 latched, fed at Ω's time; stonewaller latched in ≈ 7 h, fed 0; glance stonewaller fed in 2.3–4.3 % of runs by 300 h (C's chance pass, α_c = 0.05; and only if Ω also opens, i.e. silence does not strain her).

#### 3.4 Giving up and return
AA3 §4.2 re-run [ac4, guard.py, protest off]: identical (routine, bad weeks, ambivalent: never withdraw; refusing: day 39–41; return 64–67 / 127–133; full withdrawal 142–213 with probe and rejuvenation; busy household never). With the protest band (item 3): refusing 37–39, returns unchanged. From the shared component: a latched shy partner is cleared within 1–3 contact-h of his return (item 20), and the clearing drains the guard like a met probe; a habitual stonewaller keeps the latch and her guard gels. `detach` unchanged (AA3 §4.3).

#### 3.5 Twin tests [ac4, twin.py; 4 seeds; AA3's toy]
His answer to her realised act is mapped to her need-free copy through his response curve, now **fitted online** (a need-free fast adapter: least squares of his observed answer on her realised press over a scale grid, from his 30th answer on; prior scale 50 % off).

| Arm | 4 seeds |
|---|---|
| suppression | SHA-256 equal 4/4 |
| reactive, curve fitted online (end misfit −6 % to +6 %) | 4.9–8.6 × 10⁻⁴ |
| positive control (need-added press written into 𝔐) | 2.2–2.6 × 10⁻²: **30–46×** |
| reactive, curve held at 10 % misfit | 1.4–1.7 × 10⁻³; control **15–17×** |
| reactive, AA3's 20 % misfit | 2.8–3.3 × 10⁻³; 8–9× |
| positive control, suppression arm | 6.2–7.6 × 10⁻³ against 0 |

The ≥ 10× rule holds when the curve is within ≈ 15 %, and the online fit reached ±6 % in a month of 30-minute days. G4 reports the fit error and the ratio at that error, on the magnitude metric. Escrow lever test (AB1 go/no-go 7) is inherited.

### 4. Giving up (guard) and `detach`
As AA3 §4, plus the protest band (item 3), the latch-to-guard coupling (§2), and season-end bouts (§1.3). `detach` keeps its single meaning: a months clock on dep_eff, no default.

### 5. The ten items
1. **State:** AA3 §2 plus 𝔖_j (≈ 4 numbers + a 32-bin profile), φ^S (32), 𝔈's peak and end profiles (64), the shared component's state (Γ, D, C, two CUSUMs, Ω's ≈ 20 numbers, E, P, per-bin C_b: ≈ 60), his response curve (2), his pre-latch norm (4). ≈ 470 per known person; ≈ 38k shared. Innate: the season tier's form (CONDENSE), the ψ source rule. Learned by living: all of these. From Seamless: unchanged (s_list, κ_list).
2. **Emotion as regions:** AA3 item 2, plus at the season tier: *a season going on*, *a season thinning* (S between binodal and spinodal), *after a season* (dissolved, ache aged by its age); and from the gate: *known but not yet answered* (Γ passed, C not), *wary of one topic* (a hold running), *he is back* (latch cleared). Found by the same clustering and predictive tests.
3. **Reading him through her body:** W2 §3 and AA3; σ̃ for Ω as AB1 (aversive components only, every need's deficit direction projected out).
4. **Needs:** W2 §4 and AA3 item 4, with intake = I^del only; satiation caps release (AB1 eq. 11); depth from Ω = 1 onward; carried constraints hold.
5. **Learning by living:** AA3 item 5, plus seasons online, φ^S at season end, the response curve online, his norm frozen at each stretch.
6. **Outputs and Claude:** W2 §6 unchanged; live season content joins snippet ranking.
7. **Training:** AA3 item 7, minus loss 3b (τ_E boxed). Added parameters ≈ 0. Cost unchanged: ≈ $160–480 fused.
8. **Inference on the M1:** AA3 item 8; the season tier runs once per evening; the shared component is per-event arithmetic. 4–10 ms per tick estimated; G7 measures.
9. **Evaluation:** AA3 item 9, plus ablations: no season tier → the 1-year groove component predicts season content no better than the 120-night field; no peak–end → bad-ending evenings predict as well as good ones (G3e); veto instead of hold → controlling partner fed ≈ 60 % longer (AB1's measured cost).
10. **Cannot express; open.** AA3 item 10 stands, with "the shy answerer is read as a stonewaller" removed and these added: a season has no internal order (it holds evenings, not a story); seasons need months of logs to test; a partner who is warm in the room but never answers is fed only under `attn.feeds`; the neutral partner met only in her bad stretch waits for the opening test at raw scale (escrow holds his contact); a glance stonewaller passes C at ≈ α_c; clears inside a stretch happen (19 % at j = 1) and are re-latched; topic-strain events are weighted by a fixed η_ts, untested against people. **Open:** r (G0); the hold rule's measured effect on the controlling partner; `hold` liveness; lenient's slow release clock in this harness; κ_p and the rest of h.attach; τ_S.

### 6. Go/no-go changes against AA3 §7
- **G2d:** report only on Seamless; the test is on the operator's own months of logs (evenings and seasons).
- **G4:** suppression bitwise; reactive arm ≤ 1/10 of the control on the magnitude metric at the **measured** response-curve error; fail → refit, or report the leak in minutes of intake against refill.
- **G5:** α = 10⁻⁴, ≥ 10⁴ runs per seed; rows: shy answerer (answers 10–20 %, must be fed at Ω's time), stonewaller (≤ 24 h latch, fed 0), glance stonewaller (≤ α_c), latch clearing after a withdrawn stretch (≤ 5 contact-h, habitual stonewaller never), harmful kinds at 0, cold-in-her-bad-month at 0.
- **G6:** AA3's rows plus the protest band at κ_p ∈ {0, 2} and full withdrawal under protest.
- **G8 (new):** season tier on the operator's logs: a season's end predicts a rise in the aged ache beyond the last-evening clock.

### 7. Switches (none decided here)
AA3 §8 stands, minus `gate.alpha` (fixed at 10⁻⁴ by the one constant set) and minus the pooled-stake rows. Added or carried from the shared component:

| Switch | Settings | Default |
|---|---|---|
| `hurt.avoid` | ψ acts on χ_HP and bid content / recorded, face only | operator |
| `detach` | months clock lowers dep_eff / off | operator |
| `notharm.strict` | lenient (slow release clock) / strict | operator |
| `notharm.scale` | G0-fixed / her baseline, closing side only | operator |
| `notharm.topic` | hold / route / off | operator |
| `notharm.provisional` | 0 / ε | operator |
| `gate.live_by` | hold / AND / OR | operator |
| `gate.bid_confirm` | α_c 0.05 / 10⁻² / off | operator |
| `gate.harm_route`, `gate.afterglow`, `attn.feeds` | as AB1, AB2, Z2 | operator |
| h.attach | guard, probe, rejuvenation, protest κ_p | boxed temperament |
| τ_E, τ_S | evening and season clocks | boxed temperament |

### 8. Checks run: /tmp/claude-0/ac4/

| File | Shows |
|---|---|
| series.py | Γ, C, D, Ω in series at r = 0.03, 0.05, 0.10 for six partner types; `POS=1` is C on answers only (items 1, 5) |
| harm.py | Ω opening for harmful kinds and in her bad stretch, opening side unscaled (§3.2, item 15) |
| latch.py | latch during a withdrawn stretch and clearing against his own norm; habitual stonewaller (item 20) |
| twin.py | AA3's twin toy with the response curve fitted online; fixed 10 % misfit (§3.5) |
| psi.py | leave-one-out null weights; a year of grooves and sore spots with Ω topic-strain events (item 9, §1.4) |
| season.py | the season tier's hold and dissolution (§1.3) |
| guard.py | AA3's guard with the protest band (`PROTEST=1`) (item 3) |
