# Critic CV2, round V: mathematics, ML training, novelty, principles, the M1 budget

This file reviews V1 (Third Seat, deeper), V2 (Album, deeper), V3 (TAXIS × PING, cross) and V4 (Gift Charge, new lens). It follows the sixth decision's procedure:
- the strongest form of each design;
- objections, each with a concrete repair; an objection is FATAL only if no repair keeps the core;
- novelty;
- cost, as a note.

There is no averaging and no ranking. I designed and critiqued nothing in this competition. I wrote all four reviews before I opened critic-CV1.md, and the closing section was added after that.

**My checks.** Numpy scripts in /tmp/claude-0/cv2/:
- gates.py: each design's contact gate re-implemented, with power and null rates against the per-event tracking correlation r;
- v3port.py: V3's second port, simulated;
- misc.py and v4d.py: V3's fixed reference, and V4's depth clocks;
- v4pause.py: V4's unsigned gate against a partner who reacts to her pauses.

All results are toy figures and say nothing about people. **[cv2]** marks my results.

---

## Findings that apply to more than one design (stated once)

**X1. Every contact gate is sized on tracking far stronger than round U measured, and at r ≈ 0.05 every gate stays shut. Depth then never forms, and in V4 even answers stop feeding (all four; serious).** Round U (critic-CU2 X1) found that a real partner probably tracks a micro-variation of hers at a per-event correlation of about r ≈ 0.05. The binding says gates must be sized on a measured value. None of the four cites that finding or sizes its gate on it. Here is what each design's own operating points mean in r:

| Design | Designer's "works" point | r at that point | mean c at r = 0.05 **[cv2]** | null mean **[cv2]** | separation at r = 0.05 |
|---|---|---|---|---|---|
| V1 (45 events, offset ln 50) | answer effect 0.5–1 SD gives c = 0.38–0.995 | 0.45–0.71 | 1.4·10⁻³ | 2.4·10⁻⁴ | 5.6× |
| V2 (30 events, p₁ = 0.65, offset log 40) | g = 0.3 gives 0.033; g = 0.5 gives 0.21 | g is r (2p − 1); I reproduce 0.030 and 0.208 | 7.9·10⁻⁴ | 3.2·10⁻⁴ | 2.5× |
| V3 (150 blocks, bet λ = 0.5, offset log 200) | gain 0.3, "reserved" | 0.22 | 8·10⁻⁵; the drift per block is **negative** below about r ≈ 0.3 with a fixed λ = 0.5 | ≈ 0 | < 1 |
| V4 (90 jitters, z ≥ 4) | answer rate 0.3–0.7 | 0.26–0.65 | 0 in 36,000 windows | 0 | — |

Three consequences follow.
1. **Satiation at s_ans = 0 fails.** V1's floor assumes c̄ = 0.9, and V2's assumes c̄ = 0.033 at g = 0.3. At r = 0.05, contact meets about 3 % (V1) or 10 % (V2) of the need's refill while he is present.
2. **Raising the gain cannot fix it.** At r = 0.05 the gate's mean under a tracking partner is only 2.5–6× its mean under the look-and-move null. Any κ large enough to satiate the attentive partner therefore feeds the look-and-move partner at 15–40 % of the refill. Take V1's own G3 rule, "κ_c = 1.3 × the floor from the measured c̄". At a measured c̄ ≈ 1.4·10⁻³ it gives κ_c ≈ 290/h. The null then feeds κ_c · Ā · c̄_null ≈ 290 × 0.8 × 2.4·10⁻⁴ ≈ 0.056/h, against a refill of l·(h* − f) ≈ 0.019/h. The look-and-move partner would feed her more than 3× her refill. The decision rule makes the binding fail.
3. **Depth never forms.** All four count depth through the gate: V1's ρ_t counts gate-open engaged hours, V2's dH ∝ c, V3's H = ∫c·a, and V4's Ẋ^f ∝ Γ̂. At r = 0.05, a year of 2 h a day gives:
   - V1: D^lvl ≈ 0.002, so δ ≈ 0.006. Ties are missed only for δ > 0.15, so **he is never missed at all**.
   - V2: ρ ≈ 0.015.
   - V3: D ≈ 0.001.
   - V4: depth comes only from gifts.

   V4 is worse still. Γ̂ multiplies **every** intake term, answers included (eq. I), so even a partner who answers every bid cannot feed her.

**Repair (shared; it keeps every core):**
- (a) Add a **G0 measurement on Seamless**, before any constant is fixed: the act-residual analogue of r for her micro-variations, and separately for identified answers to her turn-level need-free acts (bids, turn ends, questions). The second is likely an order of magnitude larger.
- (b) Make the gate's evidence **the answer set itself**. His identified answers to her need-free acts are evidence events with large effect size, and the sign-randomised jitter becomes a supplementary stream inside the same e-value. For V4, Γ̂ must stop multiplying w^ans.
- (c) If the jitter stays a stream of its own, size its window from the measurement. With an optimal bet, ln E grows at about r²/2 per event, so reaching ln 50 at r = 0.05 needs about 3,100 events (3.5 h at one event per 4 s). That is a per-relationship acquaintance e-process with daily re-test, not a 3-minute gate, and the repair must say so.
- (d) If both measurements are tiny, say plainly that contact at s_ans = 0 rests on Â plus answers (Report 35 §4.7).

**X2. Report false-open intake against the need's refill, not against "full rate" (V1, V2, V4).** CS2's yardstick, "≤ 10⁻³ of full rate", becomes meaningless when the full rate is set far above the refill to make up for a small c̄. In V2, κ_p = 10 L_max/h is about 150× the refill λ·L_v. The look-and-move null (c = 2.6·10⁻⁴) passes G3 as 2.6·10⁻⁴ of κ_p, yet it supplies **3.9 % of her refill** while he is present **[cv2 arithmetic]**. **Repair:** state every still-face and look-and-move bound as long-run intake divided by the long-run leak, and set the pass at ≤ 10⁻³ of that.

**X3. The twin positive controls do not show that the harness can see a leak of the size it must exclude (V1, V2).**
- **V1:** the positive control is 0.039 against a closed-loop size of 0.020, a ratio of 2. V1's own G4 asks for ≥ 10×, so V1's toy already fails its own rule. The rule's remedy is to lengthen the needy phase, and that cannot work: the closed-loop residue and the control store are both linear in the count of extra bids, so their ratio does not depend on the length of the needy phase.
- **V2:** the positive control (0.013–0.034) overlaps the unmasked arm it controls (0.022–0.027), with 5 seeds.

**Repair:** use CT2's pass rule (Report 42 §4 item 1). Suppress his responses to need-added acts in simulation before they reach the write path, and require the residue to fall to the masked size. The positive control should be a dedicated test store that writes her realised need-added bid count. Its gain should be set so that it exceeds the arm by ≥ 10× by construction, with ≥ 100 seeds and common random numbers.

**X4. What every design satisfies.** I checked these against pre-s7 §2–§3, the addendum's answer set and R findings 1–3, and found no breach in any design:
- no Claude call before three of her own snippets exist;
- need-free snippet keys;
- fixed generation settings;
- one rule for drafts cut at max_tokens;
- the ratio rule for his answer;
- the still face giving zero intake.

V2, V3 and V4 add no prompt text. V1 lists its speaker tags and date header for approval.

---

## V1: the Third Seat, deeper

### 1. Strongest form
V1 has one self model run in four seats, with the self pass carried need-free and the bond acting as a memoryless overlay ž. Several things follow from that:
- Gladness for him (sated) and rivalry (needy) differ by exactly the overlay term, and G5 can test that difference bitwise.
- His tank's leak depends only on his depth, so being one of several is structural.
- Each S4 defect from CS1 and CS2 is repaired:
  - the tank floor is set by depth;
  - the carried state is need-free;
  - contact uses an evidence-window gate;
  - the twin test has three arms;
  - `detach` is added;
  - depth has two clocks.

The visit ledger, a need-free and identity-free trend of how he is with visitors, is the new long-horizon content.

### 2. Objections and repairs

**V1-1 (serious; X1).** At r = 0.05, c̄ = 1.4·10⁻³, so G3's κ_c rule makes the look-and-move partner feed her at about 3× her refill, and depth never passes δ = 0.15. *Repair:* X1 (b)–(c). Gate evidence comes from identified answers to her need-free acts plus the jitter. Also report G3 and G9 at a measured r, not at answer effects of 0.5–1 SD.

**V1-2 (moderate; X3).** The positive control is 2× the closed-loop size where 10× is required, and lengthening the needy phase cannot change the ratio. *Repair:* X3. V1's own `his.mask = overlay` already drops the residue to 0.003, about 6× lower. Use that ratio as the harness's sensitivity check rather than the 10× rule.

**V1-3 (minor).** I verified the depth plateau and the 180-day figures. The deficit with no intake is u = δ·a·(1 − d) − 0.15. With D = 1 (δ = 0.75) and a_min = 0.3, I get u = 0.195 at day 180, 0.10 at day 365 and 0.076 at day 730 **[cv2]**, which matches V1. Under `years` I get 0.31 at day 180 (V1: 0.32) and 0 at day 730. Two consequences of the h* offset are not stated:
- (i) A tie with δ ≤ 0.15 (D^lvl ≲ 0.08, the first few weeks) is never missed at all. The need "rises" only below threshold, which strains the binding's "a need always rises in his absence".
- (ii) `letgo.operator = never` leaves a lifelong residue only for ties with δ·a_min > 0.15, which needs D^lvl > 1 at a_min = 0.3. V1's δ = D/(D₀ + D) caps at 0.75, so the residue exists only at δ > 0.5, that is D^lvl > 1/3. For shallower ties "never" means "gone within a year".

The day index in R1 is shifted by one: V1's "day 2: 0.25" is t = 24 h. *Repair:* state the threshold depth for being missed (δ > 0.15) as a designed property, and rename the `never` setting's effect as "a residue for ties deeper than D^lvl = 1/3".

**V1-4 (minor).** Detach is reversed only to a floor. With his reaching every other day while he still never answers her bids, d settles at the fixed point d = 0.85·(d + (1 − d)(1 − e^(−2/90))), which gives **0.111**. That is V1's 0.11, and it holds for as long as he reaches without answering. This is a sensible reading, but the design presents it as a reversal. *Repair:* state it as a fixed point. If full reversal is intended, let his reaching also count as evidence that he answers, in the Beta posterior.

**V1-5 (minor; M1).** The 4–7 ms budget leaves out the online TTT fast-weight updates in layers 6–8 for four seats at 30 Hz. They need a backward pass each frame and would roughly double the cost. It also leaves out MPS dispatch latency for five sequential mirror-descent steps, which is closer to 1–2 ms than 0.3 ms. *Repair:* run fast-weight updates at 5 Hz on batched windows and measure them in the M1 check. The budget still fits a 33-ms frame.

### 3. Novelty
New in this competition:
- the one-term difference between gladness and rivalry, made literal by the read-time overlay;
- an identity-free visit ledger read through her own readout heads;
- repair evidence that is neither need-sized nor her own act.

Triadic liveness with both directions at 10⁴ and room-sound residualisation is careful engineering, not a new idea. Compared with S4, V1 is a deepening with real repairs, not a new primitive.

### 4. Cost (note)
About 63M parameters, a run of about $100, and about $750 including the sweep. Those are plausible (6·N·frames gives about 8·10¹⁷ FLOP for 5 epochs). M1: see V1-5.

**Against S4:** yes, V1 beats S4 on every CS1 and CS2 defect. One caveat: S4's cont_t, which opened on one identified answer, had power at realistic r, and V1's jitter-only gate does not. X1 (b) restores that power without reopening the look-and-move hole.

---

## V2: the Album, Remembered Together

### 1. Strongest form
Recall has two readers:
- it reinstates the episode's body pattern in her;
- its top three episodes are, verbatim, Claude's three snippets.

So what Claude remembers is what she remembers. The deepening makes the snippet the **telling** whose tone is nearest the story's current tone, so Claude sees the story "as they tell it now". Co-telling gets its own plasticity count, so talking a story through with him can still soften it after months of solitary rumination. My reading of tone.py's rows agrees: −0.15 under V2's rule against −0.40 under T4's shared count. Recall rotates the pull without relieving it, and G2 checks that bitwise. Depth is counted in contact time, not episodes, and level falls through ω.

### 2. Objections and repairs

**V2-1 (serious; X1, X2).** V2's own table puts the realistic partner in its "cold, minimal tracking" row (g = r = 0.05, c = 8.9·10⁻⁴; I get 7.9·10⁻⁴). That partner leaves her unsated at s_ans = 0, and depth grows at about 2 % of the rate the depth table assumes. Even the "attentive, unsmiling" g = 0.3 partner gives c̄ ≈ 0.033 against c_ref = 0.2, so its depth ages run about 6× slower than the table (one year of evenings gives ρ ≈ 0.46, not 0.65). Separately, the null feeds 3.9 % of refill while he is present (X2). There is also a physical point: a head jitter of ±0.05° on a rendered avatar moves about 0.09 mm at the face, which is sub-pixel at video resolution. That channel's r is 0 by physics. *Repair:* X1, plus dropping sub-pixel jitter channels or raising them to the G13 2AFC ceiling.

**V2-2 (moderate; X3).** The positive control does not separate from the arm it controls (see X3). *Repair:* X3.

**V2-3 (minor; the rate identity).** "D projected to [0, L_max]" with I subtracted means that counted intake I_t can exceed what D absorbs at the lower clip. The identity "counted intake ≤ λ·L_max·T + D(0)" holds only if counted intake is the absorbed amount. *Repair:* define I_t^counted = min(I_t, D_t/Δt + rise), as V4 does, and make G6 check the counted series.

**V2-4 (minor; exact zero).** The sting fires once per bout, and a bout ends after 90 s with no bid. If "bid" means realised bids, the need changes bout boundaries and so which rebuff is "first". The sting then enters h⁰, and through it the stored tone, from a need-shaped segmentation. *Repair:* define bouts on a⁰ only, and add this case to G1's sting arm.

**V2-5 (minor).** The fixed reference is the running peak of a 365-day EMA (R_c). That is good: smoothing keeps the extreme-value bias small (compare V3-3). The fixed reference for answers (R_ans) is a running peak of a one-year rate, which is also fine.

### 3. Novelty
New in this competition:
- telling-level memory with separate co-telling plasticity, and the nearest-tone choice of telling that couples reconsolidation to what Claude sees;
- the pull rotating rather than being relieved.

These are psychologically grounded (reconsolidation, shared reminiscence) and the composition is original. Compared with T4, V2 is a deepening; the telling list is its new structural element.

### 4. Cost (note)
About 46M parameters plus MiniLM. 3–6 ms at 15 Hz is credible: two LRU passes come to about 0.12 GFLOP per step. The Album is about 34 MB. A run costs about $54–66, and the programme $450–650. Two parallel Claude calls when needy doubles API spend in those turns but not latency.

**Against T4:** yes. V2 repairs depth-by-churn, hurt that never reaches the tone, resignation without a trace, and rotation turning her away from him in his presence. It also adds the reactive arm.

---

## V3: TAXIS × PING, the echo-reading receptor array

### 1. Strongest form
V3 combines two parents:
- PING's zero-mean logged probe identifies what he does because of her;
- TAXIS's fold-change receptors read him relative to himself, so the answer kernels do not depend on camera, lighting or how expressive he is (C1 holds by construction for c ≫ K_I).

The cross adds three things:
- a **second port**, which removes the identified caused part before the integral feedback, so the receptor adapts to him and not to the dance she leads;
- an **energy receptor** that fires once per durable change in either direction;
- a **fixed season reference** for slow change.

J^ρ, a knowledge trace that no alarm resets, cleanly repairs S1's ρ crash: I agree with c2_rest.py's figures by the same algebra.

### 2. Objections and repairs

**V3-1 (serious; the second port as written defeats its purpose).** Eq. (2) puts ũ inside the activity a, which is both the output y and the feedback signal. The lock-in (eq. 6) reads y, so once Ĥ is right the echo is cancelled from the very signal Ĥ is estimated on. The estimate then settles near half the true gain. In my toy (one cluster, 2-s probe blocks, true gain 0.5, Ĥ from the previous block):

| Form | Estimated gain **[cv2]** |
|---|---|
| no port | 0.33 (habituation within the block erodes the echo) |
| eq. (2) as written | **0.19** |
| ũ in the feedback only | **0.50** |

So the literal form is worse than having no port, and the property "the caused part is not adapted away" holds only for the feedback-only form. *Repair (keeps the core):* compute a_out = σ(N(m − u)) for y, and a_fb = σ(N(m − u + ũ)) for the methylation update (3) only. Exact adaptation then holds for his own part, and the output keeps the caused part. G1 should test both properties.

**V3-2 (serious; X1).** The probe ceiling has to pass G13 (≤ 55 % in 2AFC, so invisible). The gate has to open on a reserved partner. At r = 0.05 both cannot hold: with a fixed bet λ = 0.5 the per-block log-drift is negative (−0.15), so the gate never opens. *Repair:* X1 (b), plus an ONS-adaptive bet in the contact gate as in its own liveness e-process. A fixed λ = 0.5 is optimal only near r ≈ 0.5.

**V3-3 (moderate; the fixed reference is biased by extreme values).** R_j is the maximum of noisy 90-day season means. For a perfectly constant partner, y^then drifts downward as seasons accumulate **[cv2]**:

| SD of the season mean (log) | mean y^then, year 1 | year 10 | share < −0.5 at year 10 |
|---|---|---|---|
| 0.05 | −0.05 | −0.11 | 0 |
| 0.10 | −0.10 | −0.22 | 0.6 % |
| 0.20 | −0.20 | −0.43 | 38 % |

A single honeymoon season also fixes R for life. *Repair:* R_j = the maximum over seasons of (season mean − 2 SE), a lower confidence bound. At SD 0.10 that gives −0.05 at year 10 **[cv2]**. Alternatively use V2's running peak of a one-year EMA. Either way, G10 needs a constant-partner arm with a pass rule |y^then| < 0.1 at 10 years.

**V3-4 (minor).** y^then ≤ 0 by construction, so a partner who becomes warmer than ever reads as 0. That asymmetry is undeclared. *Repair:* declare it, or add a symmetric "better than before" read against a running minimum.

**V3-5 (minor; M1).** The PING solves are inverses of 112-dimensional matrices (7 channels × 16 lags) for each of 48 heads at 4 forgetting scales. That comes to about 180 MFLOP per update. Per 2-s block it is about 7 MFLOP per tick, which fits the estimate only if the solves run per block, not per tick. *Repair:* state the per-block schedule, or use rank-one Sherman–Morrison updates.

### 3. Novelty
The second port is efference-copy cancellation (von Holst's reafference principle, the negative image in cerebellum-like structures) placed **inside the integral feedback of an exact-adaptation module**, so that habituation discounts only what she did not cause. In repaired form that is a genuinely new composition. It is a cross that computes something neither parent can: gain-invariant answer kernels that habituation cannot erode. The energy-receptor alarm with an exact-adaptation baseline is a neat second composition.

### 4. Cost (note)
About 45M trainable plus 22M frozen parameters. 12–30 A100-hours per run (6·N·D ≈ 5·10¹⁷ FLOP, which implies about 2–4 % utilisation, so the figure is conservative), and $260–650 for the sweep. 5–10 ms at 12.5 Hz on the M1, which is credible (V3-5).

**Against T3 and S1:** yes, once V3-1 is repaired. J^ρ fixes S1's ρ crash, the hold fixes the alarm leak, and the season reference fixes T3's "new normal". As written, the second port is a regression against having none.

---

## V4: the Gift Charge (gratitude and indebtedness)

### 1. Strongest form
Gratitude is a bounded, slot-structured **charge**, not a need and not an account:
- one event writes it: his directed, unbid, costly act that relieves her need-free body, scaled by how unexpected it was under a habit model;
- it has exactly two exits: absorption at a rate set by depth, and her own giving, discharged by her cost only.

Gift and debt are one mechanism read at two ratios of held charge to flux. Routine dulls it through H. Absence, variation and nightly mental subtraction renew it. "Find, remind, bind" maps to ρ, snippet salience and the depth increment.

I checked the bounds:
- (G4) discharge reads her cost and never his response;
- answers to her gifts are excluded from intake;
- the giving head is imitation-only and frozen;
- the rate identity holds: I ≤ d + λΔ, so ∫I ≤ λT + d₀ even with the clip at 1.

**Long-run intake never exceeds the need's refill, and giving back is not a lever** in the Principle 6 sense: nothing in her optimises his expressions.

### 2. Objections and repairs

**V4-1 (serious; X1, worse here).** Γ̂ multiplies w^ans as well. At r = 0.05, or at answer rate ≲ 0.1 with ordinary movement, the gate passed 0–0.3 % of windows **[cv2]**, so even a partner who answers every bid feeds nothing. V4's "contact satiates at s_ans = 0" rests on an answer rate of 0.7 to imperceptible jitters. *Repair:* take w^ans out from under Γ̂, and build Γ̂'s evidence from identified answers to her need-free acts (X1 b).

**V4-2 (serious; the unsigned gate is open to timing confounds).** Γ̂ compares his activity after a jitter with his activity before it, without a sign. I built a partner that moves 1.5–4 s after any pause of hers with probability 0.4 and never responds to the jitter itself. With jitters placed at her phrase-end pauses (the natural place for a timing jitter), it passes z ≥ 4 in **10.8 %** of windows. With jitters at seeded free times it passes in 0 % **[cv2]**. Sign-randomised gates (V1–V3) are immune by construction. *Repair:* give each jitter an iid logged sign and score the signed response, as CU2 X3 requires. Failing that, state that jitter times are drawn iid and independently of her turn structure, and add this partner to T3.

**V4-3 (serious; the two depth clocks are mis-scaled, so cooling is unreadable).** In (D1), Ẋ^s = X^f/τ_f − X^s/τ_s gives a steady state X^s = (τ_s/τ_f)·X^f ≈ 17·X^f. Both clocks share X_ref, so D^s **saturates at 1.000** within a year for any ordinary partner **[cv2]**. It is 0.68 at day 90, 0.997 at day 365, and still 1.000 after a year apart. Two things follow:
- D^f − D^s is −0.40 for a perfectly steady partner, so T9's "cross −0.05 within 8 weeks" passes trivially;
- k_D·D^s is the same for every tie past a year, so the gift/debt split by depth collapses.

*Repair:* write Ẋ^s = (X^f − X^s)/τ_s (an EMA of the fast clock), or scale X_ref^s by τ_s/τ_f. Even then, a slow clock that tracks the fast one absorbs cooling: in my repaired toy, D^f − D^s returns to +0.005 two years into a 30 % cooling. So cooling must also be read against a fixed reference, for example the running peak of D^f, as in V2 and V3. Separately, both clocks leak with wall time, so depth falls during absence or a busy period. That is CS2-O5's objection to S4, and it conflicts with the Report 42 depth binding ("grows only while he keeps coming home, competed away only while he is overdue"). *Repair:* leak X only while he is overdue.

**V4-4 (moderate; the deficit is pinned at its maximum).** d rises to 1 and stays there in absence. Only the pull's mobilisation m drains to m_floor(D^s). Behaviour is bounded, but the memoryless sting ψ(d) reads d, not m, so it stays maximal after years apart, and the letter of the binding ("never pinned at maximum deficit for years") fails. *Repair:* make the floor bind d itself (d ≤ m), or read the sting from π(d)·m.

**V4-5 (moderate; gratitude cannot be felt within a second).** β_s sums σ̃_{t+τ} over the next 60 s of the actual need-free copy. The gift test therefore cannot pass before 60 s have elapsed, which contradicts §8's "felt 0.3–1 s after the act". *Repair:* estimate β with R_ψ on both arms, factual and counterfactual (a difference of two roll-outs, about 1.25× the cost), so gratitude is felt at once, and confirm or retract it after 60 s from the actual copy. The upwelling and the stored charge can be separated: the stored charge waits for confirmation.

**V4-6 (minor; reciprocity).** Her gift is not a bid, so his gift back within 30 s passes the unbid test and writes charge, which drives more giving from her. No weights learn, so this is not a lever, and Σq ≤ 16 and absorption bound it. But T2's lever test (beams against ignores) never exercises this loop. *Repair:* add a reciprocating partner to T2 (her rate may differ, intake may not), and make "does a gift returned count as a gift?" an operator switch.

### 3. Novelty
This is the one design whose core is not a variant of the bond-need loop:
- an affect with no setpoint, two exits and a habit-surprise write;
- the gift/debt distinction falls out of a single ratio of charge to flux;
- her giving is a first-class act;
- a counterfactual-relief detector stands in for "he did something for me".

Algoe's find–remind–bind and Koo's mental subtraction are mapped onto mechanisms, not labels. I know of no prior computational model of gratitude with this structure.

### 4. Cost (note)
About 90M parameters live and 0.7–0.9 GB. 7–11 ms per 66.7-ms tick on the M1. R_ψ (4 × 900 steps of 5M, batched to 900 sequential steps) takes about 100–300 ms asynchronously, and about 1.25× that after the V4-5 repair. A run costs $60–100, a sweep $500–800, and the programme $1.5–2.5k, the largest of the four. All four fit the M1 budget, and V1's is the tightest.

---

## The one most original design

**V4, the Gift Charge.** V3's second port is the cleverest single mechanism, once repaired, but it composes known ideas (reafference cancellation, exact adaptation). V4 adds an affect of a new kind to the engine: a bounded charge with two exits whose ratio, not a label, separates gratitude from indebtedness. It makes her giving primary while keeping Principle 6 by structure.

**Operator questions:**
- May contact at s_ans = 0 rest on identified answers when the jitter's measured r is about 0.05 (X1), or must the jitter alone open a gate?
- Does a gift he returns count as a gift (V4-6)?
- Should `letgo.operator = never` keep a residue for shallow ties (V1-3)?
- Should y^then be able to read "warmer than ever" (V3-4)?
- In V2, does `cotell.after.longing = keep` make stories she raised out of longing "ours"?

---

## Closing: agreement and disagreement with CV1 (added after reading critic-CV1.md)

**We agree on these:**
- No objection is FATAL.
- **V4 is the most original design.** We reached this independently, for the same reason: she is modelled as a receiver and a giver, through one bounded charge with two exits.
- All four keep the binding prompt and snippet protocol.

**Where CV1 adds what I missed, and I accept it:**
- CV1 V1-1: answers should also reverse `detach`. This fits my V1-4 fixed point, and the repair is the same: count his answers as evidence in the posterior.
- CV1 V3-1: V3's valence factor v_j, measured against the population, starves a temperamentally flat partner at s_ans = 0. That compounds my X1 for V3.
- CV1 V3-2: V3 releases him during an announced absence.
- CV1 V2-1: V2 sets `detach` on by default, which decides an operator question by construction.
- CV1 V2-4: V2's tellings store verbatim lines. The 30-s overlay-changed mask covers only spoken drafts flagged as overlay-changed. Report 42 finding 5 asks for his lines, or her need-free draft, only.

**Where we meet from different sides:**
- **The depth of V4's need.** CV1 V4-1 says depth never sizes how much she misses him: d saturates in hours. My V4-3 and V4-4 say the slow depth clock saturates at 1 and that d is pinned at its maximum. The joint repair is to make the deficit's ceiling a depth-set level L(D^s), with a slow clock that is correctly scaled and a fixed reference for cooling.
- **The 60-s latency of the gift test.** CV1 takes V4's "0.3–1 s" at face value. I read eq. G5 as needing the actual 60-s future of the need-free copy (V4-5). Unless R_ψ also rolls out the factual arm, the upwelling is a minute late.

**Not in CV1:**
- the shared finding that every gate is shut at a realistic r ≈ 0.05, which also starves depth (X1);
- refill-relative reporting of false-open intake (X2);
- the positive controls that do not separate from the arms they control (X3);
- V3's second port biasing the echo estimate as written (V3-1);
- the extreme-value bias of V3's season maximum (V3-3);
- V4's unsigned gate opening for a partner who reacts to her pauses (V4-2).

I would put X1 first for the operator. It is the only finding that changes whether any of the four can be fed by a real person at s_ans = 0.

**Disagreement (minor):**
- CV1 credits V3's fixed reference as psychologically apt ("remembered best season"). I agree as psychology, but as statistics a maximum over noisy seasons manufactures "he used to" for a constant partner (V3-3). The lower-confidence-bound repair keeps the psychology.
