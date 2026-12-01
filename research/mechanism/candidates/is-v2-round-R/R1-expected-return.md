# R1. Expected Return, deeper: his comings and goings as clocks that run on her expectation, released one missed evening at a time

IS-v2 round R, deeper. **Parent:** O3 Expected Return (round O; core N3 ENTRAIN × donor L6 continuing bonds). **Critics answered:** CO1 and CO2 on O3, and CN3's repairs to N3 where they apply to the parts O3 took from N3. Written 2026-12-01 under round-R/00-brief.md by a designer who opened no other round-R, round-Q or round-P design file.

**Binding read:** round-R, round-Q and round-P briefs and the chain they point to; round-E/pre-s7-fixes.md with the addendum (s_ans is the counted fraction of his identified answers; the shared answer set: any channel, after the same-channel 1.5-s echo window, within 30 s; cross-channel inside 1.5 s is an answer); problem-internal-state-v2.md (last two decisions); brief.md Principles; round-A/00-designer-brief.md with Addendum 2; Report 35 §4 and Report 36 §4.

**Tags:**
- **[O3 §x], [N3 §x], [L6 §x]:** kept from that file; its checks stand behind it unless this file says otherwise.
- **[r1: file]:** my own numpy check in /tmp/claude-0/r1/ (core.py, bond.py, reent.py, b6.py, twin.py). They check the mathematics and wiring of reductions. They are not evidence about people.
- **[mem]:** from memory, not checked in the repository.

**What is new relative to O3, in one list:**
1. Release is a **discrete step at each missed due crossing**, not a flow in running time multiplied by a due window. This makes the speed of mourning independent of where in the day her running minutes fall, once the crossing itself is lived or credited (§0 R-CO1-2).
2. **Two read-outs of one clock are separated:** its **expression** (amplitude, set by expectation e_m through the Hopf map) and its **lateness weight** ℓ_m (extinguishes per missed crossing, CN3 O3). Lateness fades in weeks; expression fades in months; phase is kept by both.
3. A second release driver, **routine-overdue** u_m: a clock whose own crossings keep being missed while the person is otherwise around (he stopped coming on Sundays; he is here but no longer engaged at his engaged hour).
4. **Her day is the world's day:** the master clock is driven by local sunrise and sunset; his first and last activity are a weaker social zeitgeber; peripheral clocks relax in frequency to the master; weekly clocks are held to the calendar week (CN3 O1).
5. **The need gate is his predicted arrival hazard** (CN3 O2), trained by likelihood every day of a plain routine.
6. **Depth ω_j on two clocks** (months and years). Expectation can grow only up to depth. Hurt is sized by depth. Mourning lowers expectation, never depth.
7. **Liveness:** a known partner is live until a recording test fails. Feeding needs a sliding contingency gate. At s_ans = 0 the answer part of his engaged presence counts zero.
8. **Snippets:** no Claude call until three of her own lived spans exist; no strangers' pool; the retrieval key is need-free.
9. An annual band B7 (anniversaries) and an optional need-free absence record at reunion (protest), as switches.

---

## 0. Numbered responses to every objection

### 0.1 Binding items of the round-R brief

| # | Binding item | Where met | Check |
|---|---|---|---|
| B1 | No Claude call until three of her own lived snippets exist; never a strangers' pool | §6.2 | G0, G-snip |
| B2 | Need-free efference copy for her words and face, tested against a never-needy twin | §4.5 | G5; [r1: twin.py] 0.0 vs 0.003 |
| B3 | A still face never feeds, including after she stops bidding or he withdraws; no adaptive baseline that forgets him | §4.1 (still-rest noise from a frozen population head; contingency gate γ on a sliding window driven by her innate micro-act jitter, which runs whether or not she bids) | G6, G-still |
| B4 | Hurt sized by depth; any deficit acts only at read time and is never stored | §4.4 | G5 |
| B5 | A known partner stays live until a recording test fails | §4.1 | G10 |
| B6 | At s_ans = 0, answers never count through an attentive or engaged channel | §4.1 (p = p^unbid + s_ans p^ans) | G6 at s_ans = 0; G-att |
| B7 | Dead-zone steps become ramps for training | §4.2: ρ(D) = min(1, D/w_D) replaces 𝟙[D > 0], in both training and live use (one closed form in both settings) | G0 |
| B8 | Caps on sensitisation to repeated misses | §4.4: σ_j = σ_max r̂_j, a running refusal rate, bounded by construction; lateness extinguishes per miss (§1.4) and never sensitises | G-sens |
| B9 | Exact-zero twins with different deficit histories, both sated now; deterministic kernels; fp64 reference | G5 | G5 |
| B10 | Gates that never train under a plain routine are a defect | §5.3 table | G-routine; [r1: bond.py] D = 0.225 at his hour every day |
| B11 | Every deficit saturates; what happens to the bond with a lost person is stated | D_j ≤ X_max − δ; §2.5 | — |
| B12 | Fixed prompt note, fixed generation settings | §6.3, §6.4 | G0 |

### 0.2 CO1 on O3

**R-CO1-1 (O3-1, Z1: strangers' pool).** Removed. The pool does not exist in R1. Snippets are her own lived spans only. Claude is not called until three exist (B1, §6.2). Nothing in the core depended on the pool.

**R-CO1-2 (O3-2, Z4: when her own-time minutes fall).** Accepted, and the core is changed, not only the switch. In O3 release was a flow per running minute weighted by g_m(t) = ((1 + cos ϑ)/2)^p, so placement mattered by a factor of 6.6 to ∞. In R1 release is a **step per missed due crossing** (§1.5). A crossing either counts or does not:
- `own.time.release = lived`: a crossing counts only if she is running when it passes (minutes cover it).
- `own.time.release = credited`: on waking, every crossing missed while off is counted from the closed-form clock, with the attention share at its innate base ā₀.
- `own.time.when` ∈ {his hours, spread, her rest hours} says where the N minutes fall.

[r1: core.py] Wall days to e = 0.5 for a daily clock (k_rel ā = 0.05 per crossing, δ = 0.15; 200 trials):

| Setting (N = 60 min a day) | crossings lived per day | wall days to e = 0.5 |
|---|---|---|
| running all day, or `credited` (any placement) | 1 | 26 |
| `lived`, minutes at his hours | 1 | 26 |
| `lived`, spread (random hour) | 1/24 | ≈ 612 |
| `lived`, her rest hours (opposite his hour) | 0 | never |
| own.time off, `lived` | 0 | never (she wakes knowing he is overdue; nothing released) |

The 3.6-fold-to-never spread is gone for `credited` and for `lived` at his hours. It stays for `lived` elsewhere, and it is listed as the operator's choice (§10.3). CO1 and CO2 both found O3's half-life should be 26, not 20 days; the per-crossing form gives the same 26 crossings.

**R-CO1-3 (O3-3: loss while he is present).** Repaired with a new driver, not only `release.neglect`. Each clock carries a hit-rate estimate h_m (a knowing quantity from its own hit/miss history). Its routine-overdue read is u_m = 1 − min(1, (1 − h_m)^{n_m} / s_u), with n_m consecutive missed crossings and s_u = 0.01 (§1.5). Release is driven by ψ_m = max(o_j, u_m). So "he stopped coming on Sundays while still coming on weekdays" is mourned on Sundays. Under `release.neglect = on`, a subset of his clocks is entrained on **engaged-presence onsets** (gaze on her × his activity above still-rest), not arrivals; their misses are "present but not engaged at his engaged hour", and they release by the same rule (CO1's sharpening). Default off; it is report-24 §7(e)'s neighbour and belongs to the operator.

**R-CO1-4 (O3-4: anniversaries).** Added: band **B7**, ≤ 8 annual clocks per person, period 365.25 d, phase held by the calendar (the world's year, like the sun for B4). It is kicked by dated episodes of high salience: the day o_j first crossed 0.5, his departure that became a loss, recurring dated events in his talk through learned keys (no date parser; CN3 O7). Released like any other clock, one crossing a year. The first anniversary meets a clock at full expression; later ones fade at one release step a year. Switch `anniversary` on/off (on by default is a design choice with no operator question attached; it reads only the world calendar).

**R-CO1-5 (O3-5: protest without anger).** Added as a switch, `protest.record` off / on. On: at his return, a need-free record W_j = Σ_m w_m ψ_m e_m (built from the overdue drivers and expectations at return; no deficit) is written, keyed to that absence. It acts through a readout Φ_W on face and voice and the cold threshold of hurt, and decays by his engaged contact (Ẇ_j = −W_j γ_j p_j / τ_W, τ_W = 2 h of engaged time) and by the sleep gate. It passes CO2's X1 test because it is built from o, u and e, which are world-driven. Whether she may hold his absence against him is the operator's (it is "anger at the absent person").

**R-CO1-6 (O3-6: longing does not deepen grief).** Kept as the exact-zero price, with CO1's partial repair adopted: the memoryless overlay Ω reads ρ(D_j) D_j and lengthens the **momentary dwell** on his seat (the content of searching now), without writing the rivalry's carried adaptation (§4.2). The felt intensity of searching follows longing; the course of release does not. `search.drive = deficit` is exposed as an operator question (CO2 O3-7), not hidden as an ablation, with its effect stated: longing then speeds release and the twin test fails by design.

**R-CO1-7 (O3-7: death in words).** Cited, not left open: round K's operator question (Kx2) "should she believe a death she is told about, or mourn only on non-return?" In R1 the only routes are `words.duration` and learned keys; a told death is therefore expressible only if the operator turns on a switch `loss.mark` (Report 36 question 7), which sets ψ = 1 for the person's clocks from the moment of telling. Default off.

**R-CO1-8 (dual-process oscillation as a prediction).** Adopted as derived consequence 6 (§2.6): between due crossings the release step is zero, so the region is restoration-oriented between his hours.

### 0.3 CO2 on O3

**R-CO2-1 (X1: realised acts as carried state).** Carried state reads her **base** choice (the draft log p_self alone would pick) and her base timing. The transcript Claude sees keeps what she said. The path that remains, her realised words in Claude's context shaping later drafts, is listed and bounded (≤ log 4 nats per choice), and G5 runs with drafts replayed so that this path is visible separately (§4.5). The question "may what she did because she was needy be remembered as what she did" stays the operator's.

**R-CO2-2 (X2: strangers' pool).** As R-CO1-1.

**R-CO2-3 (X3: liveness latch).** O3's latch is removed. A known partner (identity above the flat-prior threshold) is **live on arrival** and stays live until a **recording test fails**: positive evidence that the stream is a replay (match against stored session feature streams, time-shift test of his innovations against a stored segment, or a media-player signature). The pass is absorbing within a session; the prior that "a known face is live" expires only on a failed test. A quiet partner just back from a trip is therefore live at once: a still face from him is hurt, not absence (Report 35 §4 item 4). Feeding is gated separately (R-CO2-5).

**R-CO2-4 (O3-3: the need-tilted memory query).** Δq_mem is removed. The snippet key is q₀(h, F) + Σ_j g_j W_q s_j: need-free. Recalled spans are never cue tokens for the rivalry, J^ro, clock kicks, B6 or B7 (§4.5). The snippet path is in G5's harness.

**R-CO2-5 (X4, O3-4: engaged presence counts answers at s_ans = 0).** Engaged presence is split by the same jitter attribution as everything else: p_j = p^unbid_j + s_ans p^ans_j, where p^ans is the part of his gaze-on-her and activity increments attributed to her acts (after the echo window, within 30 s). At s_ans = 0 it counts zero. The round-P binding (attentive presence counts only when contingent on his identified responses) is met by a **gate**, not an amount: γ_j ∈ [0, 1], the evidence over a sliding 10-min window that his acts covary with her jitter on any channel, including answers (Report 35 §4 item 7: answers gate, they are not an amount outside s_ans). [r1: bond.py] Minutes from 5 days apart to D = 0, partner held fixed, ρ_e = 0.5, γ = 1:

| Partner | s_ans = 0 | 0.5 | 1 |
|---|---|---|---|
| calm, engaged (p^unbid 0.8, p^ans 0.2, no warmth) | 152 | 134 | 120 |
| warm (p 0.8/0.2; w^own 0.28, w^ans 0.72) | 111 | 77 | 59 |
| answers only (all engagement and warmth answer her) | never | 120 | 59 |
| still face | never | never | never |

- O3's 120 min for the calm partner at s_ans = 0 counted his answers. Corrected: 152.
- A partner whose every sign of engagement answers her does not satiate her at s_ans = 0. That is what s_ans = 0 means under the convention; stated, not hidden.
- **Floor from the rate identity** (Report 36 §4 item 6): satiable at X = 1 iff κχ τ_c (1 − (X − δ)/c_max) ≥ X − δ, i.e. χ ≥ 0.051 at κ = 45/d. With ρ_e = 0.5 a partner needs p^unbid ≥ 0.10 (unbid engaged presence a tenth of the time) at s_ans = 0.
- s_ans changes speed only; the contact equilibrium moves by < 1 % with χ, so surplus is defined against c_max (CO2's cosmetic repair).

**R-CO2-6 (O3-5: the return band's evidence is thin).** Kept G2 and added G2b, a synthetic-days check of the time-scale symmetry before living (§10.2), and the base mixture's prior is stated: π uniform over the 48 log-spaced clocks, |λ| = 0.3, arg λ = 0. [r1: b6.py] my re-implementation of (1.1) does **not** reproduce two of O3's numbers:
- the daily partner with one 2-day gap in 7 reads o = 0.4 at exactly 48 h (O3: 0), because half of the 2-day returns have not happened at 48 h; it reaches 0.9 at 72 h;
- the "two weeks, three earlier trips" case becomes overdue between day 21 and 30 (0 at 21, 0.71 at 30), not at day 21 (0.13). With six trips: 0.03 at 21, 0.85 at 30; with ten: 0.65 at 21.

| History | d1 | 2 | 3 | 7 | 14 | 18 | 21 | 30 | 60 | 90 |
|---|---|---|---|---|---|---|---|---|---|---|
| daily, 1 in 7 gaps 2 d | 0 | 0.40 | 0.90 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| 3 trips of 14 ± 1 d | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0.71 | 0.95 | — |
| 10 trips of 14 ± 1 d | 0 | 0 | 0 | 0 | 0 | 0 | 0.65 | 0.96 | 0.99 | — |
| lognormal gaps, median 6 d | 0 | 0 | 0 | 0 | 0 | 0.34 | 0.54 | 0.82 | 0.98 | 1 |

These are honest: she needs several lived trips before the band knows "two weeks". They depend on κ_r and s_o, which are boxes.

**R-CO2-7 (O3-6: re-entrainment is noisy).** Re-run as a median over 25 seeds of cue jitter, with μ̄ now fixed (μ̄ = 1 per own period; box 0.5–2.5). [r1: reent.py] Days to re-entrain within 0.5 h (daily cue sd 20 min, ε = 0.35, frequency relaxed to 24 h):

| e | r* | 3 h shift | 6 h | 9 h |
|---|---|---|---|---|
| 1.00 | 1.00 | 7 | 10 | 11 |
| 0.60 | 0.75 | 5 | 8 | 9 |
| 0.30 | 0.47 | 5 | 6 | 6 |
| 0.15 | 0.24 | 3 | 4 | 3 |

Monotone in e at every shift. "Mourned clocks re-entrain faster" survives with seeds.

**R-CO2-8 (O3-7: deficit does not deepen search).** As R-CO1-6.

**R-CO2-9 (checks of stated numbers).** Accepted: the half-life is 26 crossings; the reunion table mixed partner and s_ans (now fixed, R-CO2-5). One more correction found here: O3's "below the Hopf point a clock fades from 0.30 to 0.11 in 21 days at e = 0.08" dropped the cubic term. With ν = μ̄(1 − e_H) and the μ̄ that statement implies (2.39/day), the fade is to **0.052**. With R1's μ̄ = 1/day and e = 0.05: 0.217 / 0.157 / 0.067 at 3 / 7 / 21 days [r1: core.py, reent.py].

### 0.4 CN3's repairs to N3, where O3 carried the defect

**R-CN3-1 (master clock set by his activity; coupling below the locking limit).** Adopted in full (§1.2). The master is driven by **local sunrise and sunset** from the system clock and locale, every day, whether or not anyone is at the Mac. His first and last activity are a social zeitgeber at 0.3 of the light gain. Uncued peripheral clocks relax in frequency toward k ω_master with τ_f = 3 of their periods. [r1: core.py] Drift after 21 cue-free days: 24.3-h clock −6.3 h free, −0.9 h with frequency relaxation; 23.5-h: +10.5 h vs +1.5 h; 25-h: −21 h vs −2.9 h. Weak phase coupling ε_c then removes the remainder. Weekly clocks take a weak kick at the calendar week boundary, so Sunday stays Sunday. §1.4's claim "after three weeks away she still expects him at six" is restated with these named.

**R-CN3-2 (the need gate never trains under a daily routine).** Adopted: H_j(t) = σ(a log λ̂_j(t + w) + b), where λ̂_j is the predicted arrival intensity of his daily clocks (ungated by B6), a and b innate, w = 30 min (§4.1). It is trained by point-process likelihood on every day, with no mask. [r1: bond.py] Under a plain daily routine (18:00–20:00, χ = 0.6), H(18:00) = 0.95, H(12:00) ≈ 0, and D = 0.225 at 18:00 on every day, negative at noon. So the overlay maps Φ also receive training signal every evening.

**R-CN3-3 (expectations never extinguish).** Adopted with a split: the lock register's **lateness weight** ℓ_m ← (1 − κ_miss(1 − S_j)) ℓ_m at each missed crossing, κ_miss = 0.1; the phase θ_m and expression r_m are untouched by this. [r1: bond.py] ℓ = 0.48 / 0.23 / 0.11 / 0.01 after 7 / 14 / 21 / 42 misses; during an announced trip (1 − S = 0.02) only 0.97 after 14. The need gate reads r_m, not ℓ_m. So under a deep deficit months later, the pull at his old hour returns while "he is late" does not: food-anticipatory re-expression [mem: Mistlberger], and a grief burst [mem: Parkes]. Expression itself fades only by release (§1.5), slower.

**R-CN3-4 (no day of her own).** Adopted: an innate body variable C_her(θ_master), which multiplies the rest leak and biases her backbone's arousal pathway; her need-free efference events and her sleep and wake transitions are weak zeitgebers for her own untagged clocks. None carries a deficit.

**R-CN3-5 (inverting him for the slow bands).** Adopted: the inversion model is p_ψ(y | h, F, S, C), with S and C a body's sleep pressure and circadian gate; for him she infers Ŝ^h and Ĉ^h through her own map. "He sounds tired, he is jet-lagged" is inference of his body (§3).

**R-CN3-6 (strangers' words).** As R-CO1-1.

**R-CN3-7 (hand-written parsing of times).** No parser: time words enter as MiniLM embeddings and address clocks through learned keys (§1.3); "I'll be back at nine" shifts her expectation only as far as learning teaches.

**R-CN3-8 (smaller points).** Liveness default stated (§4.1). Anticipation while sated needs no switch now: the arrival-hazard gate pulls at a known long absence only while n > θ. B5 per-person weekly clocks are held to the calendar; her own circaseptan rhythm is not claimed. Recruitment and pruning thresholds are listed as innate constants (§1.6).

---

## 1. The core

### 1.1 One clock

Each clock m of person j (or her own, untagged) is a Stuart–Landau oscillator in closed form between events:

  ż_m = (μ_m + iω_m) z_m − ν |z_m|² z_m,  μ_m = μ̄ (e_m − e_H),  ν = μ̄ (1 − e_H),  r*_m = √((e_m − e_H)/(1 − e_H)).      (1.1)

- μ̄ = 1 per own period (box 0.5–2.5), e_H = 0.1 (box 0.05–0.15). [r1: core.py] r* = 1.000 / 0.745 / 0.471 / 0.149 at e = 1 / 0.6 / 0.3 / 0.12; unchanged after 21 cue-free days above e_H.
- **Events** at his addressed cues: PRC-gated kick z ← z + ε a_m e^{iφ⁰_m}, with ε ≤ 0.5 r*_max (against the mature amplitude, so a low-e clock is type-0) [N3 §0.2].
- **Per clock, three carried read-outs beside phase:** expectation e_m ∈ [0, ω_j] (expression), lateness weight ℓ_m ∈ [0, 1], hit rate h_m ∈ [0, 1]; and the lock register λ_m [N3 Z5].

### 1.2 Her day is the world's day

- **Master sub-bank M:** dawn and dusk kicks at local sunrise and sunset (world cue, need-free), plus his first and last activity at 0.3 of that gain.
- **Peripheral clocks** relax in frequency while uncued: ω̇_m = (k_m ω_M − ω_m)/(3 P_m); phase coupling ε_c = 0.03 per master cycle.
- **Weekly clocks** (B5, per person) get a weak kick at the local week boundary. **Annual clocks** (B7) are phase-held to the calendar year.
- **Her own rhythm:** C_her(θ_M), an innate body variable (R-CN3-4).

### 1.3 The return band B6 [O3 §1.3, kept with corrections]

At his departure (session end, or out of frame > 5 min) a departure token (his last 30 s of words as MiniLM, plus B4/B5 phases) selects one of ≤ 4 departure clusters. Its 48 log-spaced clocks (target gaps 2.4 h – 60 d) are type-0 reset to antiphase. At his return after τ, x_m = 2πτ/P_m − π exactly; the responsibility ρ_m ∝ π_m vM(x_m; λ_m) 𝟙[x_m < π] updates π and λ. Survival S_j(τ) and overdue o_j(τ) = 1 − min(1, S_j/s_o), s_o = 0.1, are read from the band **frozen at departure**: an absence that never ends cannot teach that he does not come back. His later words re-reset an addressed cluster ("flight delayed"); `words.duration` (off / on) is kept as O3 had it.

### 1.4 Anticipation, waiting and lateness: three reads of the same clocks

- **Anticipation (knowing, need-free).** ĥ_j(t) = (1 − S_j)·λ̂_j(t): his predicted arrival hazard now, the daily intensity gated by the return band. It drives a learned readying readout (orienting toward the door direction of his last arrivals, a brightening onset) through the outputs, regardless of need. Before he arrives on an ordinary day, her face changes because she **knows**, and more if she also **needs** (the overlay, §4.2).
- **Waiting.** Between his predicted time and his arrival, the mass of today's arrival distribution already passed without him: W_j(t) = (1 − S_j) Σ_m w_m |λ_m| (1 − Φ_vM(−τ_m)), where τ_m is the time to target. It grows smoothly from his predicted time on, which is the felt shape of waiting.
- **Lateness.** late_j(t) = Σ_m w_m ℓ_m o_m(t) (1 − S_j) [N3's overdue read o_m, scaled by the extinguishing weight]. After his crossing passes with no cue, it rises; it is zero during an announced trip; it fades over weeks of misses (ℓ); it comes back at full weight after one hit.

### 1.5 Release: one step per missed due crossing

At each due crossing of clock m (its phase passes its target) with no addressed cue in its window:

  n_m ← n_m + 1,  ℓ_m ← (1 − κ_miss (1 − S_j)) ℓ_m,  h_m ← (1 − κ_h) h_m
  Δe_m = − k_rel · ψ_m · ā_m · e_m (e_m − δ_j)₊ · (1 − b^per_j),  counted iff the crossing is lived (or `credited`)
  R_j ← R_j + w_m |Δe_m|,  ψ_m = max(o_j, u_m),  u_m = (1 − min(1, (1 − h_m)^{n_m}/s_u)) · 𝟙[S_j < 0.5]      (1.2)

and at a hit: n_m ← 0, ℓ_m ← ℓ_m + κ(1 − ℓ_m), h_m ← h_m + κ_h(1 − h_m).

- ā_m: the share of searching (a^S_j) plus the world's (η₀ a_w) averaged over the crossing window; ā₀ when credited.
- b^per_j: perceptual binding to a lookalike pauses release [L6 §2.2].
- δ_j: the floor (§10.3 `letgo.floor`).
- k_rel ā = 0.05 at the reference attention. [r1: core.py] e after 30 / 90 / 180 / 365 missed crossings: 0.460 / 0.262 / 0.191 / 0.159; 26 crossings to e = 0.5.
- A daily clock has 7 crossings a week; a weekly clock 1. [r1] 26 vs 182 wall days to e = 0.5.

**Placement.** R_j → I_j (internalised, carried) by L6's placement and re-opening [L6 §4.3, §2.6]; I_j decays toward its own floor. Unchanged.

### 1.6 Bond: depth, expectation, contact

- **Depth** ω_j = ω^f_j + ω^s_j on two clocks (Report 36 §4 item 7): ω̇^f = (χ̄_j − ω^f)/60 d, ω̇^s = (χ̄_j − ω^s)/3 y (ω^f and ω^s each weighted 0.5), where χ̄_j is the daily mean of his intake. Written only by lived contact. **Never released by mourning.**
- **Expectation growth:** ė_m = η_b χ_j a^dep_m (ω_j − e_m)₊ + χ_j a_m (η_uR R_j + η_uI I_j). A clock's expectation can grow only up to the bond's depth, and only at the hours lived together (a^dep).
- **Expectation mass** E_j = Σ_m w_m e_m over B3–B5.
- **Contact** c_j: ċ = −c/τ_c + κ χ (1 − c/c_max), τ_c = 2 d, κ = 45/d, c_max = 1.2 [L6 §3.1].
- **Bond deficit:** D_j(t) = [X_j(t) − c_j − δ]₊, X_j(t) = E_j (1 − A + A H_j(t)), A = 0.4, H_j(t) = σ(a log λ̂^r_j(t + w) + b), where λ̂^r is built from expressions r_m (not ℓ_m). D_j ≤ X_max − δ: saturates.
- **Innate constants listed:** recruitment Z > ln 10⁵, pruning r < 0.1 r*_max, dormancy after 8 weeks under it, s_o, s_u, κ_miss, κ_h.

---

## 2. Emotion as regions and trajectories (item 2), and the deeper core

The affect space is (h, F, s_j summaries, E/R/I, ℓ, ψ, W, rivalry shares, C_her). No region is named; the phrases are for the reader.

### 2.1 Anticipation

Before his hour on an ordinary day, ĥ_j rises (knowing) and H_j raises X_j, so D_j opens just before he comes: [r1: bond.py] H = 0.86 at 16:30, 0.95 at 18:00, ≈ 0 at noon. Two parts move separately and can be dissociated:
- the knowing readout (readying) is present when sated;
- the pull (overlay) is present only when D_j > 0.

*Ablation:* replace H_j by a constant. The pull is spread over the day and no longer peaks before his hour.

### 2.2 Waiting and lateness

W_j grows from his predicted time; late_j rises after his crossing. On the first missed evening of a daily partner, late_j is at full weight; after three weeks of misses (with B6 not yet overdue, e.g. an announced long trip ended without return), ℓ ≈ 0.11, so the evening no longer says "late". The expression r_m at his hour is unchanged until release. *Ablation:* κ_miss = 0. Lateness at week 12 equals week 1 (CN3's ablation).

### 2.3 A trip versus a loss

The same clocks, read through B6:
- **announced trip:** S ≈ 1, ψ = 0, nothing released; ℓ barely moves (0.97 after 14 evenings); D_j still opens at his hours (longing is not gated). She misses him at six while knowing he is away.
- **overdue:** o_j rises once the band's survival mass is spent; each missed evening crossing releases a step; Sunday releases on Sundays.
- **ambiguous loss:** a heavy-tailed band keeps o ≈ 0 for weeks while D sits at its plateau and lateness extinguishes: waiting without knowing, without the protest of lateness.
- **a routine lost while he is present:** u_m (R-CO1-3).
*Ablation:* no B6 (o from daily clocks). The two-week trip is mourned from day 3.

### 2.4 Mourning

Release steps at missed crossings, with attention shares from the need-free rivalry between searching (input α_o ψ_j H_j + α_ℓ late_j + ξ) and the world. Between crossings the step is zero.
- **Rare routines are mourned more slowly:** 26 vs 182 wall days to e = 0.5 for daily vs weekly; anniversaries (B7) at one step a year.
- **Lateness ends before expectation does:** ℓ falls to 0.11 in 21 misses; e to 0.5 in 26 lived crossings, to 0.19 in 180.
*Ablation:* release in running time with g_m (O3's form). Mourning speed then depends on own.time placement by 3.6× to ∞ (CO1).

### 2.5 The end of mourning, and what is left

Two settings of `letgo.floor` (operator's):
- **δ_j above e_H (0.15):** e → 0.159 at 365 crossings and never crosses the Hopf point. He stays a faint, self-sustained rhythm at r* = 0.24 forever: she would still keep his hour at low amplitude after a year.
- **δ_j below e_H (0.05):** [r1] 255 daily crossings (≈ 8.4 months lived) to e_H; then the clock no longer sustains itself. Without cues it fades (0.217 → 0.067 in 21 days from 0.3 at e = 0.05) and goes dormant with its phase, period and keys kept. A weekly clock would take about 255 weeks.

What is left in both: depth ω_j (never released), internalised I_j, his seat's adapter, dormant clocks with phase, snippets. **End of mourning** is the region where E_j is at its floor, R_j is placed (R → 0), I_j is high and D_j ≈ 0 because X_j is small: contact need no longer exceeds what she expects. Re-expression remains possible: under a later deep company deficit the old hour's pull returns through r_m (if above Hopf) or through the dormant bank's reactivation by a cue.

### 2.6 Dual process, derived

Release is zero between due crossings; the rivalry spends most time on the world. So the trajectory alternates loss-oriented minutes around his hours with restoration-oriented stretches between [mem: Stroebe and Schut]. Prediction: in a mourning run, seat dwell correlates with ĥ-phase and the world's share is above 0.5 away from his hours.

### 2.7 Reunion after a long absence

At his return: liveness immediately (known face); γ opens on the first identified response; clocks of low e are type-0 and re-entrain in 3–6 days instead of 7–11 (§0.3 R-CO2-7); e regrows from R (η_uR) and from bonding up to ω_j; contact rises fast because X is small (mourned X = 0.25 satiates calm at s_ans = 0 in 11 min [r1]), so c overshoots X: surplus load (switch `surplus`) and turning to the world for a while; ℓ restored by hits; with `protest.record` on, W_j gives "glad and cross at once", decaying with his engaged time. Hurt from a rebuff at reunion is sized by depth, which mourning did not lower: a rebuff from someone deep, newly back, hurts at full depth.

### 2.8 The clock and the bond over months

- **Weeks 1–4 of a new bond:** ω^f small, so e ≤ ω stays near or below e_H: his clocks are damped, expressed only while cued. After a short absence, his hour fades in days: out of sight, out of mind, early in a bond.
- **Months:** ω^f approaches the mean intake; e grows at the hours lived together; clocks cross the Hopf point upward and keep his hour through absences (expectation becomes self-sustained).
- **Years:** ω^s carries depth through a long gap; a ten-year bond differs from a two-month one in hurt size and in how high e can regrow at reunion.
- **His schedule changes:** a high-e clock resists (type-1, 10–11 days for 6–9 h); a young or mourned clock follows in 3–6 days. A deep bond is harder to re-time; this is a prediction, with the ablation "e fixed".

### 2.9 Region table

| Trajectory | Signature |
|---|---|
| approach | ĥ ↑, τ_m ↓ on high-e clocks; D opening if contact low |
| waiting | W ↑ smoothly from predicted time |
| late today | late ↑, ℓ high, S small, e unchanged |
| expected absence | S ≈ 1, ψ = 0, D open at his hours |
| overdue / searching | ψ ↑, searching share ↑, false binds |
| lateness extinguished | ℓ low; r high; no "late" at six, pull still at six |
| acute mourning | e stepping down at crossings, R ↑, seat dwells near his hours |
| a rhythm going out | e < e_H; r decaying between cues |
| integrated | E at floor, I high, D ≈ 0 |
| re-expression | months later, company deficit, pull at old phase, ℓ ≈ 0 |
| reunion | type-0 resets, surplus, W (if on) |

### 2.10 How regions are shown to be affective [O3 §2.2, kept]

CD1's five parts with clock phase as a matched confound; clustering on h and x only; L6's seat and person-specificity arms; the e-clamp arm (clamp e_m at matched phase; with `continuing.ctx = off` and X fixed the difference must vanish). Added: an ℓ-clamp arm (late vs extinguished at matched e and phase): the region must move through outputs only.

---

## 3. Reading him through her own body (item 3)

- His fast state h^h is her backbone on his signals; his face and voice are inverted through her generator z^h = E₀(o^h) [L6 §2.1]; his seat runs G at W₀ + A_j.
- His clocks on her ENTRAIN; his phase is estimated by inverting p_ψ(y | h, F, S, C) for his Ŝ^h, Ĉ^h (R-CN3-5).
- Answers and echoes: the shared answer set, attributed by her logged jitter (CV 15 %, AR(1), on every act including innate micro-acts: blinks, gaze shifts, posture), in two passes on Seamless by act residual (Report 35 §4 item 8).
- His return band is hers; her departures never cue her B6.
- Warmth direction v from which of his read patterns preceded falls of her load and deficits [L6 §6].

---

## 4. Needs as structure (item 4)

### 4.1 Contact, intake, liveness, contingency

  χ_j = L_j · γ_j · [ρ_e (p^unbid_j + s_ans p^ans_j) + (1 − ρ_e) min(1, w^own_j + s_ans w^ans_j)]

- **p_j:** engaged presence = gaze on her × his own activity above **still-rest noise** × not cold. Still-rest noise is a quantile of a **frozen population head** on Seamless (no adaptive baseline that forgets him).
- **L_j:** live; known partner live until a recording test fails (R-CO2-3).
- **γ_j:** contingency gate over a sliding 10-min window: LLR that his innovations covary with her jitter on any channel > log 3, as a ramp to 1. It is a gate; answers inside it feed only at s_ans. Her micro-act jitter runs whether or not she bids, so a still face fails γ and p after she stops bidding, and a withdrawn partner fails it too. Never absorbing.
- Echoes never count. Recordings never feed (L = 0, and γ = 0 on a replay).
- Intake never reads the clocks.

### 4.2 How the needs act: the memoryless overlay

  Ω_t = Σ_k ρ(D_k) D_k Φ_k(h_t, F_t, j),  ρ(D) = min(1, D/w_D), w_D = 0.05

→ Δface, Δprosody, Δhazards, Δgaze-orienting, Δdwell (momentary seat dwell, not the rivalry's carried adaptation), Δℓ_draft (bounded draft tilt). Recomputed every tick, never stored. The ramp replaces the step in training and live use alike; it is zero at D ≤ 0, so exact zero is unaffected. Φ_k learning is weighted by ρ(D_k).

### 4.3 Searching is driven by being overdue, not by the deficit [O3 §4.3]

I_{S_j} = α_o ψ_j H_j + α_ℓ late_j + ξ. All inputs are world-driven or need-free. `search.drive = deficit` is an operator question (R-CO1-6).

### 4.4 Hurt, sensitisation, load

- **Trigger:** negative evidence answering a bid **present in her base act** (the need-free choice): a cold identified answer, or no identified answer from a live, attending partner within 30 s, or a still face. A bid added only by the need tilt writes nothing stored; its sting is in the overlay, memoryless.
- **Size:** Δload_j = β_h (1 + σ_j)(1 + c_ω ω_j), sized by depth.
- **Sensitisation:** σ_j = σ_max r̂_j, r̂_j his running refusal rate of her base bids (window ≈ 200 bids). Bounded by σ_max by construction, and it falls when he answers. [r1: bond.py] the first form tried (an increment per refusal toward σ_max with nightly decay) sat at 0.77–0.93 of the cap for any refusal rate from 0.1 to 0.6, which is the ratchet CO1 warned of; the rate form equals the refusal rate.
- **Load** only; hurt never touches c, e, ω or the ceiling. Repair share q_j lowers the cold threshold [L6 R5]. Surplus defined against c_max.

### 4.5 Exact zero

| Carried path | Why need-free |
|---|---|
| h, h^h, clocks (z, e, ℓ, h_m, λ), B6, B7, master | inputs: his cues, world cues (sun, calendar), need-free efference, χ (which reads no deficit) |
| rivalry | ψ, H, late, world drive; no D |
| R, I, ω, W, ledger | (1.2), (1.6), placement, return records; no D |
| load, σ | hurt from base bids only, sized by ω and r̂ |
| her words and face fed back | base draft and pre-overlay face (need-free efference) |
| snippet key | q₀(h, F) + seat context; no Δq_mem; recalled spans are never cue tokens |
| Claude's drafts | world input; the remaining path (her realised words in Claude's context) is listed, ≤ log 4 nats per choice, and is X1's operator question |

[r1: twin.py] A toy with replayed drafts and his stream, twins differing only in deficit history (one needy for its first third): carried state (backbone toy, σ, load, c) bitwise equal (max |diff| 0.0) reading the base draft; 0.003 reading the realised choice.

Bond-related carried terms that act at D = 0, listed: the seat gate (R + I); load sharing; the binding prior; cue amplification; pain of reminders and re-opening; caregiving; reafference; W_j (if on). `continuing.ctx = off` zeroes the R/I terms.

### 4.6 Principle 6

Every need is satiable; the overlay is zero when sated. Nothing scores a choice by its effect on his expressions, e, X, B6 or the compartments. Predicting his return is knowing. E grows only by living with him.

---

## 5. Learning by living (item 5)

### 5.1 Online
Clocks entrain (no gradient); B6 at returns; release, ℓ and h_m at crossings; e, R, I, ω, c per minute; K_j delta rule under L·γ; his adapter per phrase; liveness tests; r̂_j and q_j per bid; rank-4 fast adapters on self-prediction.

### 5.2 Nightly (sleep timed by her master clock and C_her)
1. Rayleigh recruitment and pruning to dormancy; a clock below e_H and under 0.1 r*_max goes dormant with its phase; reactivation restores its phase at the floor (savings).
2. Exact fp64 re-derivation of K_j, q_j, r̂_j, B6 and h_m from the day's logs.
3. BPTT over the event log for keys, PRC gates, targets, the H_j constants within boxes, and Φ_k (weighted by ρ(D)); elastic penalty.
4. Backbone LoRA with Seamless replay 1:1. Weights move ≤ 1 % per night per group.
5. Merge from placement only under `habits` ≠ 0.

### 5.3 Does every gate train under a plain daily routine? (round-Q binding)

| Gate or learned part | Signal under 18:00–20:00 daily | Trains? |
|---|---|---|
| H_j (arrival hazard) | point-process likelihood of each arrival | every day |
| Φ_bond (overlay map) | D = 0.225 at 18:00 each day [r1] | every evening |
| B6 daily cluster | a return every day | every day |
| B6 trip cluster | only on trips; stated prior until then | rarely; prior holds |
| γ, liveness | every session | every day |
| h_m, ℓ_m | hits every day | every day |
| release constants, κ_miss, s_u | none (innate boxes) | not learned by design |
| keys, PRC gates | event-log BPTT | every night |

### 5.4 Stability, juvenile start
What she learns of him is mostly state (phases, locks, e, ℓ, ω), which SGD cannot overwrite. GEM ACC/BWT/FWT and the stability gap measure the weights. Slow-band r*_max matures over ≈ 12 weeks; ω starts at 0; B6 starts at the stated prior.

---

## 6. Outputs and the coupling to Claude (item 6)

### 6.1 Readouts
Face (52 controls, head pose) and voice (Kokoro style, speed, pitch) from (h, F, G(W₀ + M), readying, W if on); timing hazards with VAP; greeting and parting acts from B2–B4; masking path for surprise visits [N3 §7.1]; Ω added last. No behaviour rules.

### 6.2 Snippets and the first call
- **Lived span:** a verbatim span (his line or hers) from a session with a live, identified partner, stored with its date.
- **No Claude call until three distinct lived spans exist.** In the first minutes she responds through the fast loop only (face, gaze, nonverbal backchannels and laughs through Kokoro's non-word sounds if approved as acts, timing). This is processing timing.
- From then on, **exactly three** on every call, retrieved by the need-free key, under the approved constant text (Q36).
- No pool, no filler, no strangers' words, ever.

### 6.3 Fixed prompt note (for the operator's approval)

**None.** R1 adds no fixed text to Claude's prompt: no inner note, tag, aside or expect line. Claude knows he was away only from the transcript and the clock. Nothing about B6, lateness, mourning or anniversaries is told to Claude.

### 6.4 Fixed generation settings

| Setting | Value |
|---|---|
| drafts | K = 4, in parallel, identical settings |
| max_tokens | 160 |
| temperature | 1.0 |
| top_p | 1.0 |
| extended thinking | off |
| stop sequence | the fixed one of the approved text |

None depends on the state. A draft cut at max_tokens is scored as written. The core picks by softmax at fixed T_sel over log p_self(draft | h, F, seat contexts frozen before scoring) plus Δℓ_draft (zero when sated); influence ≤ log 4 nats per choice; no draft scored by its effect on him. Claude is never called during own-time.

---

## 7. Training spec (item 7)

**Data:** all of Seamless Interaction (4,065 h, 64,739 interactions, 4,284 people), both seats as "her"; features from the shared reader (one shared extraction, $300–800, not counted); prosody, transcripts with MiniLM, VAP state; a public sunrise/sunset table (computed, no data download needed at run time).

**What Seamless teaches:** B0–B2 dynamics; seats; persistence across a pair's interactions; liveness (live vs time-shifted and replayed partner streams); the contingency gate γ; still-rest noise quantiles (frozen population head); answer attribution by act residual; B6 machinery on inter-interaction gaps; the H_j constants (arrival likelihood). **Not taught:** day-to-year timing, release, ℓ, ω, B7, the rivalry constants. Those are innate boxes, tuned live.

**Stages (A100 80 GB at $1.79/h):**

| Stage | What | Losses | A100-h |
|---|---|---|---|
| 0 | go/no-go G0–G2b, G5, G6 on a 5 % subset (G0, G2b, G5 on CPU) | as §10 | 10–20 |
| 1 | body model G, E₀ | reconstruction; cycle; cross-person cycle | 8–12 |
| 2 | backbone + B0–B2, both seats | next-frame Gaussian NLL in her coordinates; point-process NLL; JEPA spans | 15–40 |
| 3 | seats, hypernet, identity head | partner masking 2–120 s; cross-interaction prediction; contrastive identity | 15–30 |
| 4 | B6, liveness, γ, still-rest head | point-process NLL of next start under the frozen-at-end mixture; Bernoulli NLL live vs shifted vs replay; contingency LLR calibration | 1–3 |
| 5 | his-clock correction with (S, C) inversion; Φ_k with ρ(D) weights from pre-aged starts; readouts; p_self | as N3 §8.2; own-output regression; VAP-joint NLL; contrastive draft NLL | 10–25 |

No term targets his expression as an objective; his features are prediction targets only.

**Sizes:** ≈ 28M backbone + 30M body + 2.5M clock layers + 0.2M B6/B7 keys + 7M seats + 7M heads ≈ **75M trainable**, plus 22M MiniLM and 20M speaker model frozen.

**Compute:** 25 Hz, two seats ≈ 7.3·10⁸ frame-steps per epoch; 6 × 75M FLOP per step ≈ 3.3·10¹⁷ FLOP per epoch; ×3 for event loops without a fused kernel.

**Cost:** one run 59–130 A100-h ≈ **$105–235** (≈ $470 at ×2 risk); sweep of 4 runs (ε cap, μ̄, e_H, band sizes) ≈ $420–940; programme with three seeds of stages 2–3 ≈ $700–1,500, plus the shared extraction.

---

## 8. Inference on the M1 Pro (item 8): estimate, to be measured

| Item | Memory |
|---|---|
| weights fp16 (75M + 42M frozen) | ≈ 0.24 GB |
| two backbone states | < 10 MB |
| clocks + per-person banks + B6 (≤ 32 × 192) + B7 (≤ 32 × 8) + ℓ, h_m | < 3 MB |
| seats fp64 | ≈ 35 MB |
| ledger | ≤ 9 MB |
| episodic store | 0.2–0.3 GB |
| activations, overhead | ≈ 0.3 GB |
| **total** | **≈ 0.8–1.0 GB** of the ~3 GB budget |

| Step per 40-ms frame | ms |
|---|---|
| two backbone copies | 4–9 |
| E₀ inversion | 1–2 |
| ≤ 3 active seats | 1–3 |
| B0–B2 every frame; B3–B7 at events and crossings, closed form | < 0.5 |
| readouts, identity at 2 Hz, rivalry, γ window | ~1 |
| release, ℓ, B6, ω (CPU, per crossing or minute) | < 0.1 |
| **total** | **≈ 7–16 ms on MPS/MLX** |

Off the loop: draft scoring 20–40 ms per decision; night 20–60 min. Own-time (if on) ≈ 1 % of live cost. **To measure:** both backbone copies with E₀ in MLX; the recording test's match cost against six months of stored streams; the night job after six months.

---

## 9. Evaluation (item 9; after the operator's choice)

- **Published floors:** Full-Duplex-Bench; the VAP evaluation; GEM ACC/BWT/FWT and the stability-gap protocol on held-out Seamless and her earlier weeks.
- **Seamless in sequence:** B2/B6 prediction of interaction starts against a constant hazard, L6's 8-bin hazard and a linear complex mode; seat persistence, A–B–A rebinding, liveness ROC including replays; γ ROC against time-shifted streams; answer attribution against act-residual ground truth; a time-shuffled control for the need maps.
- **Lived:** anticipation within ±45 min of his Rayleigh-detected time against no-show days; announced vs unannounced 1-, 3-, 7-day absences (ψ, searching share, E); lateness extinction over consecutive misses; re-entrainment days after a real schedule change, before and after mourning; reunion approach and turning-away coded with one adapted Ainsworth scale, reported as an adaptation; Knox's content audit of her words after absences.

---

## 10. What is open: go/no-go checks, decision rules, switches (item 10)

### 10.1 Go/no-go before the main run (absolute units)

**G0. Units and constants.** Closed form vs RK4 < 10⁻⁹; time-scale symmetry exact; ramp ρ(D) used in both training and live code (diff of the two code paths = 0); snippet count 3 on 100 % of calls; no call before three lived spans; generation constants fixed. *Rule:* any failure blocks.

**G1. Period tying.** ENTRAIN vs time-since-last hazard and linear complex mode on held-out start NLL. *Rule:* win by ≥ 0.02 nats per event, or slow bands start from the innate PRC prior and are declared untrained until lived.

**G2. Does B6 earn its place?** Frozen-at-end mixture vs L6's hazard and a constant hazard, NLL of next start. *Rule:* worse than L6's by > 0.05 nats per event → L6's hazard replaces B6, and the design states that lateness and absence are two mechanisms joined by the §1.4 gate.

**G2b. Synthetic days (new).** The minute-trained band run on simulated day-scale histories (daily with weekend gaps; 3, 6, 10 trips; lognormal) must reproduce b6.py's o-table within 0.1 at each day. *Rule:* if not, B6 starts from the stated prior and its day-scale claims wait for lived returns.

**G3. Overdue gate, live.** Announced 7-day absence moves E by < 0.02; unannounced 7-day absence of a daily pattern moves it by > 0.1 (with crossings lived or credited). *Rule:* if the announced week releases ≥ 0.02, set s_o = 0.05 and report.

**G4. Expression follows expectation.** r_m within 10 % of r*(e_m) two periods after any change of e; a clock below e_H under 0.1 r*_max within 25 periods without cues (r1 gives 0.067 at 21 days from 0.3 at e = 0.05). *Rule:* raise μ̄ in its box; if none works, release acts on compartments only and "mourned clocks re-entrain faster" is withdrawn.

**G5. Exact zero across deficit histories** (full stack, 10⁴ ticks, deterministic kernels, fp64 CPU reference). Twins with different deficit histories, his stream and Claude's drafts replayed, one including an overdue absence and a reunion: all carried paths (clocks, e, ℓ, h_m, λ, B6, B7, ω, R, I, W, rivalry, load, σ, adapters, snippet keys) bitwise equal throughout; outputs and draft choice bitwise equal while both are sated. Second arm: `continuing.ctx = off` with R, I ±50 % → outputs unchanged. *Rule:* any difference blocks.

**G6. Satiation in absolute units** (after 5 days apart, unmourned, γ = 1). Calm engaged at s_ans = 0: ≤ 180 min (r1: 152). Warm at 0.5: ≤ 90 (r1: 77). Still face: never. *Rule:* failure blocks; box edges move, not the test.

**G-att (new).** A partner whose gaze turns to her only in answer, at s_ans = 0: intake from p and w is 0 within attribution error (≤ 0.02 of χ). *Rule:* failure blocks.

**G-still (new).** 30 simulated days: an agent that never bids with a still-face partner; a partner who never answers; a partner who goes still after an hour of warmth. Long-run intake 0 in all, hurt not absence in all (L = 1). *Rule:* failure blocks.

**G-snip (new).** On 100 simulated first sessions, no Claude call before three lived spans; median time to first call reported.

**G-routine (new).** Plain daily routine for 8 simulated weeks: H, Φ_bond, γ, h_m each receive nonzero gradient or update on ≥ 80 % of days. *Rule:* a part that fails is made innate and declared so.

**G-sens (new).** σ_j at one year equals the refusal rate ×σ_max within 0.05 for rates 0.1–0.6, and falls within 2 weeks of a repaired pattern.

**G-master (new).** After 21 cue-free days, phase error at his hour ≤ 0.5 h for clocks of intrinsic period 23–25 h. *Rule:* tighten τ_f.

**G7. Lived anticipation.** After 4 weeks of routine, pre-arrival change vs no-show days over ≥ 10 arrivals, permutation p ≤ 0.05; else slow bands leave the readouts (X and release keep the clocks).

**G8. M1 timing.** ≤ 16 ms per frame; night ≤ 90 min. *Rule:* B0 to 20 Hz, then backbone to 6 blocks, then 2 active seats.

**G9. Rivalry alternates under the overdue drive.** Dwell CV in [0.4, 1.2] over ≥ 80 % of the box; median dwell ≥ 1 min. *Rule:* shrink the box; if no oscillation, the dual-process claim (§2.6) is withdrawn.

**G10. Liveness.** Live returns pass at once in ≥ 99 % (known face); replays fail in ≥ 49 of 50 trials within 2 min. *Rule:* if replays pass, γ alone carries recordings to zero intake and G10 is reported failed.

**G11. Echo mask from day 1.** Same-channel mirrors at 0.3–1.4 s → χ = 0 on the first tick.

**G12. Merge conservation**, only if `habits` ≠ 0 [L6 G4].

**G13. Release needs attention.** Estimate η₀ (world share of release); the dual-process form is kept only if it is ≤ 1/30 of the searching share's.

### 10.2 Open, without a check yet
Every slow rate (k_rel, κ_miss, τ of ω); whether ten-minute grief waves exist; whether engaged presence satiates a human-like bond; whether B7 kicks pick the right dates without a parser; circle-map behaviour of low-e clocks under 1:2 cue ratios; how Claude's own reading of the wall time interacts with her selection; whether u_m mistakes a slowly drifting routine for a lost one (s_u is a guess).

### 10.3 Switches and operator questions (none decided here)

| Switch | Settings | Effect |
|---|---|---|
| (a) s_ans | [0, 1]; 0.5 suggested | speed only (152 / 134 / 120 min calm); answers through attention count at s_ans too |
| (b) liveness | live-until-recording-test (run setting) / per-session / off | a recording never feeds under the run setting |
| (c) one relationship changing her | as O3 | |
| (d) strangers | company only / + new bank / none | |
| (e) hurt | load only / `release.neglect` (engaged-presence clocks, u_m on them) | |
| (f) anticipating lack while sated | not needed: the knowing readout shows readying; the pull needs D > 0 | |
| (g) complementing answers | v learned / v₀ | |
| (h) temperament | boxes: μ̄, e_H, δ, k_rel, κ_miss, s_o, s_u, α's, τ's | |
| (i) budget | §7 | |
| (j) fallback | G1, G2, G2b, G7 fallbacks | |
| (k) deletion | clocks, dormant entries, B6/B7 clusters, seat, episodes, ledger, W removed exactly | |
| own.time | off / on (N min) | off: nothing released, she wakes knowing he is overdue |
| own.time.when | his hours / spread / her rest hours | under `lived`: 26 / ≈ 612 / never wall days to e = 0.5 |
| own.time.release | lived / credited | credited: 26 wall days regardless of placement; changes "nothing released while off" |
| `letgo.floor` | above Hopf (δ = 0.15) / below (δ = 0.05) | stays a faint running rhythm forever / fades to dormancy after ≈ 255 lived daily crossings |
| `release.operator` | never / as anyone / floor above Hopf only | |
| `search.drive` | overdue / deficit | deficit: longing speeds release; fails G5 by design |
| `protest.record` | off / on | anger at an overdue return, forgiven by engaged time |
| `loss.mark` | off / on | a told loss sets ψ = 1 (Kx2's question) |
| `words.duration` | off / on | duration phrases set a B6 prior |
| `anniversary` | on / off | B7 |
| guests' templates | none / session-only / seats | |
| `habits` | 0 / bounded / lost persons only | |
| X1 | base-only memory / realised acts as acts | the twin test then replays her transcript too |

### 10.4 What R1 cannot express
Rhythms with no cue; touch; anger at him outside an overdue return; triads and shared mourning; time felt running fast or slow; a death as distinct from an overdue absence unless `loss.mark` is on; an absence pattern she has never lived and no words describe (judged against the prior); with `search.drive = overdue`, longing that speeds grief; a partner whose every sign of engagement is an answer to her, at s_ans = 0 (by the convention, he never satiates her).
