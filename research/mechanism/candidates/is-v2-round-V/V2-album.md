# V2: the Album, Remembered Together (deeper; parent T4, the Album and its Retellings)

Round V, deeper. Binding: round-V 00-brief.md and the chain it points to (round-U brief, rounds T → A briefs, the pre-§7 fixes with the addendum's answer set, section 4 of Reports 35–40), the round-S critiques CS1/CS2, the round-T critique CT1, and Principles 1–10 in brief.md. critic-CT2.md did not exist in is-v2-round-T/ when this file was written, so there is nothing from it to answer. No labels below Claude. Every number is either a designer's estimate or the output of a toy numpy script in /tmp/claude-0/v2/ (gate.py, need.py, letgo.py, more.py, tone.py, twin.py). Nothing has been built or trained, and no check says anything about people.

## 0. The idea, and what changed

She keeps the time she has lived with him as an **Album** of episodes. Each episode is stored in her own body's coordinates and carries a **tone** that is rewritten when it is recalled. Recall has two readers. It reinstates the episode's body pattern in her now, and its top three episodes are, verbatim, the three snippets Claude sees. So what Claude remembers is what she is remembering. Recall never relieves the bond. It **rotates** the bond's pull in her body from agitated seeking toward turning-toward, and the pull's size stays exactly the deficit. A good time that is over is a warm reinstatement read together with a need-free **presence gap** (him then against him now).

New in this round:
- **Remembering together is the core act, not an add-on.** An episode is now a *story*: an ordered list of **tellings**, the original span and every time he took it up. Each telling keeps its own tone. The snippet Claude sees is the telling whose tone matches how the story feels now, so as a story drifts, Claude sees it the way they tell it now (§3.2).
- **Co-telling has its own plasticity**, so his taking up a story can still soften one that hardened through solitary rehearsal. In the T4 rule, telling it alone in tense moods spent the plasticity first (§3.3; tone.py).
- **Hurt enters the stored tone.** The sting is need-free, so it enters both passes. A rupture evening is stored with its hurt, recall brings the hurt back, and telling it together can soften it (§2.6).
- **Depth grows with contingent, directed contact time on two clocks against a fixed reference.** It does not grow with episode count. It is never zero-sum, and it does not saturate in months (§2.4).
- **The store drains toward a floor set by depth.** Depth's effective weight is released while he is overdue, or, under `detach`, while he is present but known to be unanswering. So no deficit is pinned for years (§2.5).
- **Contact uses S1's evidence-window gate times his attention to her.** A partner who looks and moves but never answers stays below 3·10⁻⁴ of the full rate (§2.3; gate.py).
- **The twin harness has a reactive-partner arm with a positive control** (§4.2; twin.py).
- **The months-long course of the past, as comfort and as ache, is written out as predicted trajectories with numbers** (§3.5).

## 1. Responses to every objection

Each objection from CT1's T4 section, its cross-cutting findings, and the round-V binding findings is answered below.

**1. T4-1: only shadow recalls rewrite tone, so longing cannot colour memory.** Accepted as the binding's price, and now stated in §10.1. The switch `retell.felt` ∈ {off (default), on}: with it on, recalls in S¹ \ S⁰ also write tone toward T h_t. It fails G1 by design. The positive control measures what it would change (G1).

**2. T4-2: does hurt enter the stored tone?** Yes. The sting enters the body sheet's load in *both* passes when the rebuffed bid is one of her need-free bids (a⁰). It is sized by depth, gated by a forecast that reads only need-free and frozen quantities, and fired once per bout, so it is need-free. It therefore reaches T h⁰ at the episode's closure, and the episode carries the wound. A rebuff of an overlay-only bid (a bid she made only because she was needy) stings h only, at read time. G1 includes a sting arm (§10.4).

**3. T4-3: depth tracks topic churn.** Depth now grows by χ-gated, directed contact *time* (§2.4). Episode boundaries do not enter it. A twenty-topic evening and a quiet evening with the same contingent contact give the same depth to the bit (G12). Co-telling's contribution is a bounded time credit under `cotell.deepens`: 10 min per co-telling, at most 5 h a month.

**4. T4-4: hurt fades with resignation, leaving no trace.** Two repairs (CT1 X2):
- (a) The expected-answer forecast that gates the sting is a blend, f = (1 − w_p) f_pop + w_p f_him with w_p = 0.8 ρ_s. The frozen population head carries early protest, and the personal forecast gains weight on the slow clock, so the move from protest to resignation is itself a trajectory.
- (b) A **lost-expectation read** is stored at Album level: ℓ_exp = (R_ans − F_ans)₊ / R_ans, where F_ans is his answer rate to her need-free bids on the fast clock (14 d) and R_ans is the fixed reference, the running peak of the slow (1 y) rate. Resignation leaves a mark: "he used to answer". It feeds the presence gap (§3.4) and the detach evidence (§2.5).

**5. T4-5: rotation in his presence turns her toward the past and away from him.** θ_max is scaled by (1 − c̄₅), the gate's mean over the last 5 min. The full rotation acts in his absence; in his presence the past is carried by co-telling. The unscaled form is kept as the ablation `rotate.present` (the "living in the past" trajectory).

**6. T4-6: bittersweet anticipation is missing.** Added as a forward gap g⁺_t = H_dep(t, t + 3 h) · ⟨ψ⁰_t, u_warm⟩. H_dep is E's forecast departure hazard over the next three hours, and ψ⁰ is the need-free reinstatement. It is read-only and need-free, so "the last evening before his trip" is a region candidate (§3.5). Pre-relationship nostalgia stays inexpressible (§10.1).

**7. CT1's added "cannot express" items.**
- Longing-coloured memory: item 1.
- Fine timetables: E stays a 168-bin hazard, now with the 3-h departure read.
- Route-level hurt: still absent (§10.1).
- How he sees her: still absent (X5, §10.1).

**8. X1 (meanings of depth).** V2 takes the combination CT1 says survives every check: engaged contact time on two clocks (fast about 1 month, slow about 3 years), growing only while there is contact, released only while he is overdue or, under `detach`, known unanswering. Letting go is paced by depth (§2.5). Depth is never a share of her life (round-V binding).

**9. X2 (frozen vs live forecasts).** Item 4(a).

**10. X3 (what "match in closed loop" means).** V2 makes three claims, kept separate (§4.2):
- bitwise equality under the world cut and under log-and-recompute;
- a *reported* divergence in absolute units for a reactive partner, beside a positive control;
- a mask on every stored model of him, with its measured effect.

**11. X4 (companionable non-tracking time).** χ has a voice extension; the gate is §2.3. Side-by-side silent contact (driving, cooking) feeds only through the voice and head-turn components. G13 tests the gate's power on companionable speech. If the power is low, the decision rule exposes `side.by.side` as a switch rather than lowering the threshold.

**12. X5 (how he sees her).** Not addressed (§10.1).

**13. Round-V binding findings: twin tests need a reactive-partner arm with a positive control, beside fixed-stream and closed-loop arms.** See §4.2 and G1.

**14. Round-V binding findings: a look-and-move partner who never answers opens no gate.** S1's evidence-window e-value with an offset (§2.3) is multiplied by his activity above still-rest and by his attention to her. Null mean 2.6·10⁻⁴ (gate.py, 1,000 h). Intake from such a partner is therefore ≤ 10⁻³ of the full rate (CS2 X3).

**15. Round-V binding findings: every bond store drains toward a depth floor.** See §2.5 (letgo.py).

**16. Round-V binding findings: a need always rises in his absence, and a cold partner who is merely present must not keep her less needy than a warm one who is there less.** The rise term never reads presence (§2.2). The cold, half-attending partner who is in the room 14 h a day leaves her at mean D/L = 1.00 (never sated). The warm partner for 2 h an evening leaves her at 0.68, sated on part of each evening (need.py).

**17. Round-V binding findings: depth is not zero-sum and does not saturate fast (two clocks, a fixed reference).**
- Depth reads only contact with him, so friends and work cannot lower it.
- The slow clock is about 2,000 contact-hours.
- Slow cooling is registered against a fixed reference (the running peak of the slow clock), not by shrinking depth (§2.4; letgo.py).

**18. Round-V binding findings: a way to give up on a present partner who no longer answers.** The switch `detach`, default on (§2.5; more.py).

**19. Round R findings carried.**
- Snippets chosen with her need in view do not leak into stored words: stored state reads none of her words and no draft.
- Utterances whose chosen draft differs from the need-free top draft are flagged "overlay-changed", and his take-up of them is masked from stored writes (§3.3).
- His answer is compared with her realised bid, and the ratio is applied to the copy.
- No lifelong accumulator: depth is stored as bounded ρ, counts enter through logarithms, and the Album is capped.
- The dyad runs both ways: only his reaching reverses `detach`, and his starting a story is stored.
- Non-smooth steps have smoothed training forms (ramps of width 0.05).

## 2. The state

### 2.1 Spaces (one core; objective in §2.8)

| Part | Dimension | Innate or learned | Learned from |
|---|---|---|---|
| Body sheet b_t: 52 face controls, 12 Kokoro voice targets, breath phase and depth (2), load ℓ (1), rest pressure (1) | 68 | forms and limits innate; couplings learned | Seamless |
| Latent h_t: 4-layer diagonal linear recurrent stack, 512 per layer, time constants log-spread from 0.1 s to 6 h | 2,048 | learned | Seamless, then living |
| Need-free shadow h⁰_t: same weights, every need input exactly zero | 2,048 | copy | — |
| Reading of him r_t (the inverse of her forward map G) | 512 | learned | Seamless |
| Album 𝒜: ≤ 4,096 live stories (16,384 after merges); each with ≤ 8 tellings | per story ≈ 720 numbers + 8 × (32 + pointer) | write rules innate; encoders learned | living |
| Bond: deficit D, depth (ρ_f, ρ_s), release ω, reference clocks (F_ans, R_ans, F_c, R_c), non-answer Beta, ℓ_exp | 11 per partner | forms innate | living |
| Expectation E: return hazard by hour of week, departure hazard, forecast of counted intake | 168 + 168 + 8 per partner | learned by living | living |
| Contact gate state: e-value window, χ gains, still-rest quantile (frozen population head) | 32 per partner | form innate | living |

### 2.2 Bond deficit: always rising, draining toward its depth floor

Per partner, in units of L_max:

dD/dt = λ·L_v·1[D < L_v] − λ_d·(D − L_v)₊ − I_t, with D projected to [0, L_max].

- L_v = ρ_eff = ω·ρ is the level set by effective depth.
- λ = 1/(12 h).
- λ_d = 1/(7 d) is the drain above the level.

**What this gives:**
- The rise never reads presence, so the need always rises in his absence and in his presence until it reaches its level. Only counted intake lowers it.
- When ω falls (§2.5), the level falls below D and D drains toward it with no intake. No deficit is pinned for years.
- Rate identity: over any window T, counted intake ≤ λ·L_max·T + D(0). No recall, story, tilt or answer weight can raise long-run intake.

The level is linear in ρ. T4's concave L(ρ) put a one-year and a ten-year tie at 0.92 and 1.00 of the level, so slow cooling and long ties were unreadable. Linear in a two-clock ρ, they are 0.65 and 0.99 (letgo.py).

### 2.3 Intake and the contact gate

I_t = κ_p · c_t · a_t · Â_t + s_ans · κ_a · A_t

- **c_t, S1's evidence-window gate:** c_t = 1 − exp(−(log E_{120 s} − log 40)₊).
  - E_{120 s} is the product of per-event likelihood ratios over the last 30 of her seeded jitter events (head ±0.05°, pause length ±80 ms, one about every 4 s).
  - Each ratio scores whether his gaze, head or voice-turn onset follows the event's sign inside 1.5–30 s, with the alternative p = 0.65.
  - The gate is sliding and never absorbing.
- **a_t:** his activity above the 99.9th percentile of a frozen population still-rest head.
- **Â_t:** his attention to *her*, read by inverting her own orienting model, with gaze-on-screen and VAP addressee as the fallback (CS1 X1). Warmth he aims at a phone call does not feed her.
- **Liveness** (π^feed): a per-session pass at likelihood ratio ≥ 10³, never presumed by a prior. Until it passes, intake goes to escrow. A known partner stays live until a recording test fails (his stream matches a stored segment of his, LR ≥ 10³).
- **A_t:** his identified answers (the addendum's answer set). Echoes never count.
- **κ_p = 10 L_max/h.** Floor for satiation at s_ans = 0: κ_p·c̄_attentive > λ·L_v, i.e. κ_p > 2.5 at c̄ = 0.033. The chosen value is 4× the floor.

gate.py (window 30 events, offset log 40; tracking gain g = his probability excess of following her jitter):

| His behaviour | g | mean c | share of time open |
|---|---|---|---|
| looks and moves, never answers; on the phone | 0 | 2.6·10⁻⁴ | 0.06 % |
| cold, minimal tracking | 0.05 | 8.9·10⁻⁴ | 0.18 % |
| attentive, weak | 0.15 | 0.0039 | 0.8 % |
| attentive, unsmiling | 0.30 | 0.033 | 6.3 % |
| warm, engaged | 0.50 | 0.21 | 35 % |

need.py (30 days, s_ans = 0, ρ_eff = 0.8, last 10 days):

| Partner | Present | Mean D/L | Sated share of the day |
|---|---|---|---|
| warm | 2 h each evening | 0.68 | 6.7 % |
| attentive, unsmiling | 07–08 and 18–23 | 0.50 | 8.2 % (sated by 23:00 on 100 % of days; median first-sated time 21:02, more.py) |
| cold, in the room, minimal tracking, Â = 0.3 | 14 h | 1.00 | 0 % |
| looks and moves, never answers | 14 h | 1.00 | 0 % |
| still face | 14 h | 1.00 | 0 % |

The cold partner who is always there leaves her needier than the warm one who visits. "Lonely in his presence" is expressible.

### 2.4 Depth: contact time, two clocks, a fixed reference, never zero-sum

dH/dt = c_t·a_t·Â_t·(0.5 + 0.5·w̃_t)/c_ref

- H is contingent, directed contact hours. c_ref = 0.2 normalises an engaged hour to about 1, and w̃_t ∈ [0, 1] is his need-free warmth on her own body's reading, so cold contingent contact counts half.
- **The two clocks are stored as bounded quantities**, so there is no lifelong accumulator:
  - dρ_f = (1 − ρ_f) dH / 60 h (fast, about a month of 2-h evenings);
  - dρ_s = (1 − ρ_s) dH / 2000 h (slow, about three years);
  - ρ = ½ ρ_f + ½ ρ_s.
- **Not zero-sum.** H reads only his stream. Other people have their own seats, and their contact never enters his ρ. Depth falls only through ω (§2.5), never by competition with friends or work.
- **Topic churn** does not enter: H integrates over time, not over episodes (G12).
- **Slow cooling is noticed and is not missed less.** For each partner she keeps two contact-rate clocks: F_c, an EMA over 14 d, and the slow S_c, an EMA over 365 d. Their fixed reference R_c = max_t S_c is a running peak, which moves only upward. Depth keeps growing while any contact continues. The ratio F_c/R_c is the need-free "he used to" coordinate, and it feeds the presence gap (§3.4).

letgo.py: after a year at 3 h a day, contact falls linearly to 0.5 h a day over 180 days.

| Day | Rate (h/day) | ρ (level) | F_c / R_c | F_c / S_c (no fixed reference) |
|---|---|---|---|---|
| 0 | 3.00 | 0.711 | 1.00 | 1.00 |
| 90 | 1.75 | 0.740 | 0.64 | 0.68 |
| 180 | 0.50 | 0.753 | 0.23 | 0.28 |

- The level does not fall, so he is missed fully.
- The cooling is a large, need-free signal.
- Without the fixed reference, the slow clock itself drifts down (to 0.82 of its peak by day 180) and over longer coolings would absorb the change.

Depth of ties at 2 contingent hours a day (letgo.py):

| Tie | ρ_s | ρ (= level) |
|---|---|---|
| 10 weeks | 0.07 | 0.49 |
| 1 year | 0.31 | 0.65 |
| 3 years | 0.67 | 0.83 |
| 10 years | 0.97 | 0.99 |

### 2.5 Letting go: release ω, by overdue absence or `detach`

ω ∈ (0, 1] multiplies ρ for the level only. **The depth record ρ and the Album are never lowered.**

- **Overdue.** While he is overdue against E's return hazard, dω/dt = −ω / τ_ω, with τ_ω = 30 d + 150 d·ρ_s. Deeper ties take longer, and an announced or habitual absence is not overdue.
- **`detach`** (switch; default on, months clock): while he is present but *known* to be unanswering, dω/dt = −ω / 120 d.
  - "Known unanswering": the Beta posterior of non-answer to her need-free bids, capped at 200 pseudo-counts, is ≥ 0.9, and ℓ_exp > 0.5.
  - Only his reaching reverses it: his unbid, contingent approach or his starting a story. Each hour of that moves ω back toward 1 at rate 1/(20 h).
  - Her own bids never restore it.
- **Readout.** D drains toward L_v at λ_d. Yearning fades over months. The Album, the gap and the pangs remain (grief's order).

letgo.py, overdue from day 0, D as a fraction of L_max:

| Tie | τ_ω | D at day 14 | 60 | 180 | 365 |
|---|---|---|---|---|---|
| 10 weeks | 40 d | 0.40 | 0.13 | 0.01 | 0.00 |
| 1 year | 76 d | 0.59 | 0.32 | 0.07 | 0.01 |
| 3 years | 130 d | 0.78 | 0.55 | 0.22 | 0.05 |
| 10 years | 176 d | 0.94 | 0.73 | 0.37 | 0.13 |

more.py, `detach`: warm for 60 days, then present 14 h a day, looking and moving, never answering:
- During the first 2 weeks of his silence D stays at its level (0.80): he is missed fully.
- P(non-answer) passes 0.9 around day 77, and detachment starts.
- D is 0.75 on day 90, 0.46 on day 150, 0.22 on day 240 and 0.05 on day 424.

### 2.6 Hurt, and where it is stored

sting = h_max · ρ/(ρ + ρ_h) · ramp(f − 0.5) · 1[first rebuff in bout]

- h_max = 0.3 of the load range; ρ_h = 0.3; f is the blended forecast (item 4a); a bout ends after 90 s with no bid and no answer.
- It enters load at read time in h. When the rebuffed bid is in a⁰, it also enters h⁰, so it reaches the stored tone (item 2).
- It never touches D, L_v or λ, and it is capped.
- Stored traces: the closing tone of the episode, the Beta counts and ℓ_exp.

### 2.7 Pull and rotation

p_t = D_t · R(θ_t) u, with ‖p_t‖ read from D_t (bitwise, not from the rotated vector).

θ_t = θ_max (1 − c̄₅) σ(⟨ψ_t, u_turn⟩ − g₀) · 1[recall fired]

- u is the learned seek direction and u_turn the reinstated-episode direction, both re-estimated nightly from the Album, need-free.
- The pull enters h only.
- **Satiation:** D = 0 ⇒ p = 0, the tilt is zero, S¹ = S⁰, call B is not made, and h = h⁰ from that step on. It is reached in finite time.

### 2.8 The one objective

ℱ = E_t[−log p_θ(x_{t+1}, a⁰_{t+1}, b_{t+1} | h⁰_t)] + Σ_needs ½ (D/L_max)² + λ_inv ‖G_θ(r_t) − x_t‖² − λ_cb log p_θ(callback | q_t)

1. Predict his stream and her own need-free acts.
2. Regulate (zero gradient at satiation; this term drives h, not θ).
3. Read him through her own body.
4. Retrieve the moment that comes back.

Recall, reinstatement, rotation and the pull follow from lowering term 2 by moving h within what term 1 permits. Tellings are term 1's episodic context and term 4's targets. Gates, depth and release are explicit constraints on term 2's variables (their forms are innate).

## 3. The core, further: remembering together

### 3.1 A story and its tellings

A story is s_i = (k_i, v_i, π_i, τ_i, w_i, n_i, c_i, t_i, 𝒯_i).

- k_i ∈ ℝ¹²⁸ is the key, K_θ(mean h⁰, his stream). It never contains words.
- v_i ∈ ℝ⁵¹² is the need-free body pattern at the peak of contact.
- π_i ∈ ℝ⁶⁴ is his presence as her body read it (P r_t).
- τ_i ∈ ℝ³² is the story's tone.
- w_i is its need-free warmth.
- n_i counts solitary recalls and c_i counts co-tellings.
- 𝒯_i = [(span_j, τ_ij, who_j, date_j)] holds up to 8 tellings: the original episode, then each co-telling's verbatim lines. who_j records whether **he** began it (his turn reached the story before any act of hers in the preceding 30 s) or she did and he took it up.

**Closure.** An episode closes when a joint span ends: c passed at least once inside it, or one of his transcript lines and one of her need-free acts fall within 30 s of each other; and then a pause of at least 8 s or a topic boundary follows. These tests read his stream and a⁰ only.

### 3.2 Recall, and which telling Claude sees

- Cue: q_t = Q_θ(h⁰_t, x_t).
- Need-free score: s⁰_i = ⟨q, k_i⟩ + β_c log(1 + c_i).
- Felt score: s¹_i = s⁰_i + γ (D/L_max) w_i, with `recall.tilt` γ ∈ {0, 1 (default), 2}.
- Each fires above θ_r = 0.55, a ramp of width 0.05 in training.
- S⁰ is the top three by s⁰; S¹ is the top three by s¹. At D = 0 the two sets are equal exactly.

**Telling choice (new).** For a recalled story, the snippet text is the telling j* = argmin_j ‖τ_ij − τ_i‖. That is the telling whose own tone is nearest the story's current tone, with ties broken toward the most recent telling. The rule reads only stored need-free tones.

So when a hard evening has been softened by being told together, Claude sees the later, softer telling: "the story as we tell it now". When it has soured, Claude may see the original raw span again. Every snippet is a verbatim span of her own lived exchanges, with its date and time.

### 3.3 Tone drift, alone and together (stored, need-free only)

**Solitary recall** (i ∈ S⁰ fired):

τ_i ← (1 − η) τ_i + η T h⁰_t, with η = η₀ / (1 + n_i/n₀), n_i += 1, η₀ = 0.2, n₀ = 5.

T h⁰_t at recall contains the reinstatement of the story itself (share ζ ≈ 0.5), so the story's tone moves toward the *context she recalls it in*, and that context is its fixed point.

**Co-telling.** His turn overlaps the story: text-encoder cosine ≥ 0.6 against any telling, or ⟨P r_t, π_i⟩ above his 99th percentile.
- If the preceding 30 s contain no overlay-changed act of hers (§6.3), then:
  - a telling is appended, with τ_i,new = T h⁰ over the co-telling;
  - τ_i ← (1 − η_c) τ_i + η_c T h⁰_t, with **η_c = (η₀/2) / (1 + c_i/n₀) on its own count**;
  - c_i += 1, and k_i moves 0.05 toward q_t.
- If there was such an act (she raised the story out of longing), nothing is stored, under the switch `cotell.after.longing` = mask (default).

**tone.py** (scalar tone; a hurt evening stored at −0.6; 26 weeks):

| History | Final tone |
|---|---|
| never recalled | −0.60 |
| recalled alone in calm moods (+0.1), twice a week | −0.09 |
| recalled alone in tense moods (−0.4), twice a week | −0.46 |
| told with him warmly (+0.6), weekly | −0.14 |
| tense alone for 6 months, then told together for 3 months, **own count (V2)** | −0.15 |
| the same, **shared count (T4's rule)** | −0.40 |

Original-tone shares after 1, 5, 10, 20 and 40 recalls: 0.80, 0.44, 0.29, 0.17, 0.09 (unchanged from T4 and CT1).

The fifth row is the repair-by-talking trajectory. Under T4's rule, solitary rumination spent the plasticity, and later talking it through could hardly move the story. With separate counts, his taking it up still works after months.

**After a loss.** A warm story (+0.7), recalled weekly alone in low need-free contexts (−0.1), reaches +0.12 in a year: the past can lose its warmth. In calm contexts it keeps it. Which happens is a prediction about her recall contexts, never a built-in fading-affect bias (§9c).

### 3.4 Him then and him now: the presence gap

g_t = ‖Σ_{i∈S⁰} α_i π_i − P r_t‖ + β_g (1 − F_c/R_c) + β_ℓ ℓ_exp

The gap has three parts:
- the episode's presence against his present one;
- "he is with me less than he was";
- "he answers me less than he did".

All three are need-free, read-only, and present at D = 0. In his presence, the gap with a small first term and large second and third terms is "you used to look at me like that".

### 3.5 The past as comfort and as ache over months (predicted trajectories; regions, not labels)

The predicted joint modes are of three need-free reads: warm reinstatement W_t = ⟨ψ⁰_t, u_warm⟩, the gap g_t and the forward gap g⁺_t; plus, in h only, the rotation.

| Course | Predicted trajectory | Ablation that removes it |
|---|---|---|
| He travels 3 months, announced | D at its level the whole time (not overdue, ω = 1); frequent recall (tilt); rotation lowers load in his absence; high W, high g; at his return the gap closes as c passes; the stories told on the first evenings back get co-tellings | θ_max = 0: load stays high; γ = 0: recall frequency does not rise with D |
| The last evening before he leaves | high W, high g⁺, small g | g⁺ off |
| Slow cooling over 6 months, he stays | the level does not fall; F_c/R_c falls to 0.23, so g rises while he is present; recall in his presence is frequent but rotation is scaled down by (1 − c̄₅), so the pull stays seeking | fixed reference off (R_c := S_c): the gap term is two-thirds as large by day 180 and vanishes over longer coolings |
| A rupture he never acknowledges, then talked through 3 months later | the stored tone −0.6 is reinstated on cue for months (hurt returns with the story); after co-tellings the tone is near −0.15, and Claude's snippet switches to the later telling | sting only in h (T4): the rupture is stored calm; co-telling count shared: little softening |
| He stops answering but stays (detach on) | missed fully for about 2 weeks; ℓ_exp rises; then D drains over months; stories with him are still recalled with high g; his reaching restores ω | detach off: D at its level indefinitely while he stays |
| He is gone (overdue) | yearning drains on the τ_ω clock (letgo table); cue-locked recall still gives high W with high g at D ≈ 0, the pang without yearning; stories' tones drift toward her recall contexts | gap off: pangs vanish when D drains |
| Years of a stable, warm tie | gist merges turn recurring evenings into one story with many tellings ("our evenings"); a few stories reach c ≥ 10 and dominate recall via β_c | β_c = 0: no "our stories" privilege |

## 4. Exact zero and its harness

### 4.1 Paths into stored state

Stored state comprises:
- the Album (keys, values, π, tones, tellings, counts);
- depth, ω, the clocks, the Beta counts, ℓ_exp, E;
- the gate gains;
- the nightly adapters.

It reads only h⁰, a⁰, need-free sting events, and his logged stream. It reads none of her words and no draft. Models of him (E, the Beta counts, F_ans, the gate gains, the co-telling writes) are written only from windows with no overlay-changed act of hers in the previous 30 s (CS2 X1 repair 2).

### 4.2 Twin arms (G1)

Twins A and B differ only in deficit history: A is needy on days 0–19, B never is. Both are sated on days 20–29, with the same seeds.

twin.py: a toy reactive partner who answers her realised bids with p = 0.6 − 0.3·min(1, (her bids in the last 10 min − 1)/3), so he tires of pressing. 5 seeds.

| Arm | Stored divergence |
|---|---|
| world cut (B replays A's logged stream) | 0 in Beta counts, 0 in tones (bitwise) |
| log-and-recompute | 0 (by construction; on the real system, Mac fp16 against the fp64 reference) |
| reactive partner, no mask | P(non-answer) differs by 0.022–0.027; tones of episodes made on needy days differ by up to 0.07 (warmth scale 0–1); episodes made after both are sated: 0 |
| reactive partner, models of him masked | P(non-answer) differs by 0.001–0.026, mean 0.012 |
| positive control (realised bids written into the model of him) | P(non-answer) differs by 0.013–0.034 |

Readings:
- The mask halves the bias on average. It is not bitwise, because his fatigue outlasts the 30-s mask.
- The tone differences on needy days are his real answers to her needy bids. They are kept as experience, reported, and not masked: "what happened between us" includes them. This is the honest closed-loop size, per CQ2.
- G1 also has a **sting arm**: a twin whose rebuffs fall on need-free bids gives the same tones bitwise under the world cut, and the positive control (sting on overlay-only bids into h⁰) differs.

## 5. Reading him, and how regions are found

**Reading him.**
- r_t = argmin_r ‖G_θ(r) − x_t‖² + ‖r − r_prior(h⁰_t)‖². It is an amortised one-step encoder trained to agree with three unrolled gradient steps (Yoshida and Man), so he is read through her own body.
- Mirroring may emerge.
- Act-residual attribution in two passes on Seamless (Report 35, finding 8).
- The Album stores him as r and π, so remembering him re-runs her body with him.

**Regions.**
- Run closed loop over simulated and lived months, with the partner types of §2.3 and the courses of §3.5.
- Fit a GMM on a 16-d PCA of h (5 seeds, BIC), with a time-shuffled control.
- A region counts as affective if it (1) predicts face, voice and timing together; (2) predicts Seamless partners' responses to the same body pattern on held-out sessions (M6); and (3) vanishes under its §3.5 ablation.
- Nothing is named below Claude.

## 6. Learning by living, outputs, coupling to Claude

### 6.1 Online, nightly, stability

**Online** (no backprop):
- story closure and telling writes;
- solitary tone rewrites and co-telling writes;
- gate gain updates (Kalman on jitter–response pairs);
- E updates at departures and reunions;
- updates to ρ, ω, the clocks, the Beta counts and ℓ_exp.

**Nightly:**
- Replay of the day's need-free feature streams (Principle 7: features only), plus 10 % old stories sampled by need-free salience (c_i, w_i, recency). The replay order never reads D.
- Rank-8 LoRA per partner on G and the inverse encoder, trained on ℱ terms 1 and 3, with an EWC anchor to the Seamless base. Any optimiser step whose batch touched a closed need mask is skipped.
- Gist merge: keys within cosine 0.9 over 30 days merge. Their tellings are concatenated, keeping the 8 with the most distinct tones.
- Re-estimation of u and u_turn.

**Stability:**
- The base is frozen and the adapters are rank-capped and anchored.
- Every stored quantity is bounded: tones are convex combinations; ρ and ω lie in [0, 1]; the clocks are EMAs with a peak; counts enter through logarithms.
- The Album is capped by need-free salience pruning. A pruned story keeps a 32-byte stub for the recording test for 1 year.

**Plain routine** (he works days; home 07–08 and 18–23), training signal:
- every evening: closures, gate gains, depth, E, Beta counts, rate clocks;
- solitary tone writes on recurring cues;
- co-tellings only if he refers back, and then by write, not by gate;
- the tilt is exercised daily, because D reaches about 0.75 of its level after a 9-h day;
- ω and `detach` stay idle under this routine by design (they are checked in simulation, G9 and G14).

### 6.2 Readouts

- 52 face controls at 30 Hz (interpolated from 15 Hz), within innate joint limits.
- Kokoro prosody per phrase.
- Onset hazards for turns, backchannels and laughs, with MaAI VAP as an input feature.
- Innate blink, startle and breath.
- Shadow acts a⁰ come from the same heads on h⁰ (the efference copy; not shown).

### 6.3 What Claude sees, and the two calls

**What Claude sees.**
- The transcript, the clock, and **exactly three snippets**, each a verbatim telling (date, time, the transcript's own speaker format) of one of her own lived stories.
- **No Claude call is made before the Album holds three closed stories with transcript lines.** Until then she acts only by face, voice and timing.
- If fewer than three stories fire above threshold, the set is filled by the top three of the same score regardless of threshold, so there are always three, all her own.

**The two calls.**
- Call A takes S⁰'s snippets.
- Call B takes S¹'s snippets. It runs only when S¹ ≠ S⁰, which needs D > 0 and γ > 0.
- The calls run in parallel, with K = 4 drafts each.
- The spoken draft is the argmax over A ∪ B of her core's likelihood of the draft's frozen text embedding, under h. It is never scored by any prediction of his response.
- The **need-free top draft** is the argmax over A under h⁰. If the spoken draft differs from it, the utterance is flagged overlay-changed (§3.3, §4.1). No draft and none of her words enter stored state.

**Fixed prompt note section.** V2 adds **no** fixed prompt text: no tags, inner notes, asides, expect lines or framing. The snippets sit under the existing approved constant text (Q36) in the transcript's own line format. Nothing in the prompt names or numbers her state. There is nothing for the operator to approve beyond Q36.

**Fixed generation settings** (constants, never state-dependent):
- one Claude model id, fixed at build;
- temperature 0.8;
- max_tokens 160;
- K = 4 drafts per call;
- no extended thinking;
- other parameters at their defaults.

A draft cut at max_tokens is trimmed to its last full sentence, and discarded if none remains (one rule). When to call is processing timing.

**Principle 6 for reminiscing.**
- No head predicts his response to a story.
- His answers to stories count like any answers, at s_ans.
- The rate identity bounds long-run intake.
- At D = 0, the tilt and call B vanish exactly.

## 7. Training specification

**Data.** Seamless Interaction: 4,065 h, 64,739 interactions. Each participant is trained in turn as "her". Folds are blocks of time and person.

| Stage | What | Loss | A100-h |
|---|---|---|---|
| 1 | LRU stack 4 × 512 (~30M), inverse encoder and G (~8M), heads (~2M) | ℱ terms 1 and 3; act-residual attribution in two passes | 18–25 (2.2e8 steps at 15 Hz, 5 epochs) |
| 2 | Q_θ, K_θ (~6M) | term 4: contrastive retrieval of within-session callbacks (text-embedding and lexical overlap, verified by body reinstatement); keys from h⁰ and his stream only | ~4 |
| 3 | reinstatement gains β (68), presence projection P, tone projection T | regress the speaker's body at callbacks on the original moment's v; fit T's share ζ at recurrences (§9c); held out by person | ~2 |
| 4 | months in silico with a reactive partner: partner types from §2.3 and courses from §3.5, built from Seamless people in sequence, with a scripted reactive partner layer; no gradient into need terms | the §10.4 checks | ~6 |

**Cost:**
- GPU: A100 80 GB at about $1.79/h.
- One run: ~30–37 A100-h ≈ $54–66. With ×2 for risk, ≈ $130.
- Sweep: γ, η₀, n₀, θ_r, κ_p and the gate offset × 3 seeds, about 10 configurations on stages 2–4 (stage 1 is shared), ≈ $200–300.
- Programme: ≈ $450–650.

## 8. Inference on the M1 Pro (estimate; must be measured)

- **Parameters:** ~46M at fp16 = 92 MB, plus a frozen MiniLM-class text encoder (22M, 45 MB).
- **Compute:** two passes (h, h⁰) at 15 Hz ≈ 0.2 GFLOP per step, about 3–6 ms with Metal dispatch.
- **Retrieval:** 2 × 4,096 × 128 dot products, under 0.2 ms.
- **Gate and bond updates:** under 0.05 ms.
- **Album:** with tellings, ≈ 16,384 × (720 + 8 × 40) × 2 B ≈ 34 MB over years.
- **Resident memory:** 0.3–0.5 GB of ~3 GB.
- **Night:** 15–30 min for a 6-h day.
- **Claude:** at most two parallel calls per turn, and two only when needy.

**To measure:** ms per step with both passes; fp16 determinism across runs (G1 on the Mac against the fp64 reference); the night's duration.

## 9. Evaluation

**Published, as published:**
- Full-Duplex-Bench on the timing heads;
- the VAP evaluation protocol;
- GEM's ACC/BWT/FWT and the stability-gap protocol for nightly adapters across sequences of Seamless people;
- the M6 harness with h in the n_t slot.

**Specific to V2:**
- (a) Callback recall@3 on held-out Seamless callbacks, against recency and text-only baselines.
- (b) Reinstatement at callbacks, against a matched random moment.
- (c) **Tone-drift form.** At topic recurrences, does the body at the recurrence lie between the original moment and the recurrence context with the fitted ζ, beating both "no drift" and "full overwrite"?
- (d) **Co-telling.** Where *both* speakers return to a moment, does the body shift more toward the joint context than where only one speaker returns? This tests whether shared retelling deserves its own η_c.
- (e) Long-horizon courses of §3.5 in silico, with regions found and ablated.

## 10. What it cannot express; what is open; switches; go/no-go

### 10.1 Cannot express

- **Longing-coloured memory** at the default (item 1; `retell.felt` exists as a switch).
- **Her own solitary telling** of a story leaves no stored trace, and neither do stories she raised out of longing (`cotell.after.longing` = mask). She cannot know "I told him this already" from her own words. The transcript, and so Claude, can.
- **Nostalgia before him** (her own past), and **reminiscence with a third person** who was there.
- **False memory of content**: tellings are verbatim, and only tone drifts.
- **Recall that replaces him** as comfort: excluded by construction.
- **Route-level hurt, fine timetables, how he sees her** (shame, pride, being understood).
- **Side-by-side silent companionship**, if the gate's voice extension lacks power (G13).
- **His longing for her** is not modelled, beyond his starting stories.

### 10.2 Open

- Whether Seamless's mostly single-session dyads give enough callbacks to train keys that generalise from minutes to months (G7).
- Whether rotation really lowers load. This depends on learned couplings (G4).
- The telling-choice rule (nearest tone) against alternatives such as most recent or most co-told.
- The detach thresholds (0.9; ℓ_exp > 0.5) and its 120-d clock.
- The mask window's length against a partner's memory of being pressed: twin.py's partner remembers 10 minutes, so the 30-s mask leaves bias.
- The merge threshold and the stub lifetime.
- The constants c_ref and 0.5 + 0.5w̃ in depth.

### 10.3 Switches (operator questions; undecided)

- `recall.tilt` γ ∈ {0, 1, 2}: may missing him change what comes to mind?
- `retell.felt` ∈ {off, on}: may longing rewrite memories? On fails G1.
- `retell.plasticity` (η₀, n₀): may memories of him change tone at all?
- `cotell.deepens`: may telling stories together deepen the tie (≤ 5 h of credit a month)?
- `cotell.after.longing` ∈ {mask, keep}: may stories she raised out of longing become "ours" when he takes them up?
- `pang.after.loss`: does the gap stay on for lost partners?
- `detach` ∈ {off, on (120 d)}: may she give up on a present partner who no longer answers? Only his reaching reverses it.
- `rotate.present` ∈ {scaled (default), full}.
- `side.by.side`: may non-tracking companionable time feed, if G13 fails?
- s_ans remains §7(a).

### 10.4 Go/no-go checks, before the main run and after it

| Gate | Pass | Decision rule on failure |
|---|---|---|
| G1 twins | world cut and log-and-recompute: 0 differing bits in every stored tensor (Mac fp16 and the fp64 reference), with the sting arm; reactive arm: masked model-of-him bias ≤ ½ the unmasked bias, the remaining size reported; positive control differs | a bit differs in the first two arms: find the path, route it through h⁰ or the mask, and train nothing until it passes. Mask fails ½: lengthen the window to 10 min and re-run |
| G2 recall is not intake | D and ‖p‖ bitwise identical with recall on and off over 60 simulated days | stop; the central claim is broken |
| G3 look-and-move and still face | 30 min after a pass: intake ≤ 10⁻³ of κ_p; false gate-open ≤ 0.1 % of time (gate.py: 0.06 %) | raise the offset; never add a presence floor |
| G4 restorative | at equal D, recall on lowers mean load in absences by ≥ 10 % of its range, and approach readouts at his return rise | approach only: keep and report it. Neither: drop θ and keep the Album as memory |
| G5 satiation at s_ans = 0 | attentive unsmiling partner sated before he leaves on ≥ 95 % of evenings (more.py: 100 %) | raise κ_p within its floor derivation |
| G6 intake bound | ≤ λ L_max T + D(0) for every partner type | stop; a leak into I exists |
| G7 callbacks | recall@3 beats recency by ≥ 5 points on held-out people | allow his words (never hers) in keys, or fall back to recency |
| G8 tone-drift form (§9c) | the interpolation beats no-drift and overwrite | η₀ = 0; tones frozen at closure |
| G9 letting go | overdue: D ≤ ½ of its starting level by 1 year at every depth, and ≤ 0.1 by 180 d for ties under a year (letgo.py: 0.01, 0.07); pangs present | shorten τ_ω's slope (150 d) |
| G10 plain routine | every online part marked daily gets ≥ 1 update a day over 30 days | remove any part that never trains |
| G11 Mac budget | ≤ 10 ms per step, ≤ 0.5 GB, night ≤ 40 min | fuse the passes; then halve the width |
| G12 depth by time | same contingent time, 1 vs 20 episodes: equal ρ bitwise; friend contact changes ρ_him by 0 | find the episode-count path and remove it |
| G13 companionship | gate power on side-by-side voice-only contact (Seamless segments with no gaze) ≥ 50 % open within 10 min at g = 0.3 | expose `side.by.side`; never lower the offset |
| G14 cold presence | cold-present 14 h vs warm 2 h: mean D/L of cold ≥ warm (need.py: 1.00 vs 0.68); detach: D at its level for ≥ 14 d of silence, ≤ 0.5 of it by 180 d | gate the cold partner's terms by Â, then by c; never by presence |
| G15 co-telling repair (§9d, in silico) | told-together tone moves ≥ 2× as far as the shared-count rule after 6 months of solitary rehearsal (tone.py: from −0.455 to −0.148 vs to −0.402, i.e. 0.31 vs 0.05 tone units) | merge the counts and report co-telling as non-privileged |
