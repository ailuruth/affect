# Critic CX2, round X: mathematics, ML, novelty, principles, M1 budget

Critic CX2, 2026-12-01. I designed nothing in this competition. Procedure: the sixth decision (round-A 00-critic-brief.md, REPLACEMENT PROCEDURE): strongest form, objections each with a repair, novelty, cost last. No scores are averaged and nothing is ranked. Bindings checked: Report 44 §4 (F1–F8), Report 45 §4 (F1 suppression arm bitwise and reactive arm as a size; F2 matched null for every answer channel; F5 gates forget with absence), and Principles 3, 6 and 10.

My own numpy checks are in /tmp/claude-0/cx2/ (x1gate.py, x2port.py, x2win.py, x3gate.py). They are toy streams with the designers' stated constants. They say nothing about people. Tag: **[CX2 ran]**.

---

## X1: the Gift Charge, deeper (parent V4)

### 1. Strongest form
A gratitude core that now lives over months. Each gift is felt at once (a two-arm roll-out) and stored only after a 60-s confirmation. Gifts with strings sit as slowly absorbed debt. Absorbed charge leaves a bounded trace G, "he is someone who gives", which keeps his kindnesses in memory after the charge has melted. The contact gate is a per-relationship e-process on his answers, and it opens for a real weak partner within hours. Depth runs on event clocks and does not saturate at 1. If it works, it is the only design here in which **gratitude toward a deep partner is high-flux and short in the body but lasting in memory**, and in which **debt and gratitude separate by his bodily waiting, not by a label**.

### 2. Objections and repairs

**X1-1. The answer bracket's null is not matched for turn-locked non-answerers (Report 45 F2).** The control c is drawn at a random time inside her *non-act* stretches. Her need-free acts (turn ends, questions) follow her pauses. A partner whose movement rises after her pauses, but does not answer her, therefore has a > c with no answering at all. The toy declares the pause-reactor's answer excess to be 0, so it never tests this case.
- [CX2 ran, x1gate.py] I reproduced the design's open times: 0.74 h (ordinary), 2.6 h (weak), 5.4 h (still-ish weak); jitter alone at r = 0.05 opened 20 % of 40-h runs (X1 says 17 %).
- With a pause-locked lift of 0.10 and no answering, the answer bracket **opens in a median 3.1 contact hours, 100 % of runs**. With a lift of 0.05 at 2 acts/min, it opens in 29 h, also in 100 % of runs. Signing the jitter does not protect this bracket.
- **Repair (graft from X2):** shift each need-free act's onset by a logged coin (±s) and score X = N(real window) − N(counterfactual window). Any partner whose acts do not depend on the coin then gives E[X] = 0 exactly. [CX2 ran, x2win.py] A pause-start reactor gives mean X = 0.0009 ± 0.0068. A cheaper fallback is a control window locked to her pauses that did *not* end in an act, matched on pause length.

**X1-2. The open times assume 4 answer-inviting need-free acts per minute.** X2 assumes 1 every 40 s. [CX2 ran] At 1 act/min the still-ish weak partner takes a median 14.3 contact hours (q90 26 h), not 5.6 h.
- **Repair:** G0 must measure her need-free act rate on Seamless together with Δ and p₀, and T3b must state its hours at that measured rate.

**X1-3. Multiplying the two brackets taxes a partner who answers but does not track the jitter.** For r = 0, the jitter mixture's log loses about μ_min²/2 per event, roughly 0.04 nats an hour at 3 jitters a minute. On top of that comes the fixed ln 3 of the mixture. After 100 h a pure answerer needs about 3.6 more nats.
- **Repair:** take A = ½(A_ans + A_jit). That is still an e-process, it costs only ln 2, and it is robust to either stream being null.
- **Also:** the factor (1 + μ s y) goes negative for |y| > 1/μ. Clip y to ±1/(2μ_max), or a fidgeter's heavy tails break the test martingale.

**X1-4. Depth measures exchange intensity, not tie length.** D^s → e/(e + X_h) on a 365-contact-day time constant, so it plateaus after about 3 years. A partner with 150 exchanges a day reaches D^s ≈ 0.73 in one year. That is above a 10-year partner at 50 a day (0.60). "Cannot saturate" holds only in the sense D < 1.
- **Repair:** make depth the product of an intensity factor (as written) and a cumulative factor in log contact days (for example 1 − e^{−N_days/N_h}, with N_h ≈ 3 years), each bounded. Alternatively, set X_h from her own median daily e across all partners. That is self-relative and not zero-sum.

**X1-5. Cooling's steady-partner q95 (0.10) sits exactly on the felt threshold.** Felt cooling is ρ(c; 0.10, 0.15). The reference R is a max over a growing history, so it creeps upward like σ√(2 ln n).
- **Repair:** use R = max_t(X^m − σ_m·√(2 ln n_t + 2)), a simultaneous bound, or 4σ. The 30 % decline is still caught (its c reaches 0.29).

**X1-6. Twin tests do not meet Report 45 F1.**
- The suppression rule is "residue falls to the masked size", not bitwise.
- The positive control T_pc is a dedicated store whose gain is set to ≥ 10× the bar *by construction*. That proves the harness compares tensors. It does not prove the real write paths (𝒢, A, X, G) are sensitive.
- **Repair:** in the suppression arm, drive the partner simulator from her *need-free* act stream only, so both twins see identical input and must match bitwise.
- **Repair:** report the reactive arm as a per-store size.
- **Repair:** add one positive control on a real path: remove the 30-s closed-loop mask on 𝒢 and A only, and require the divergence to be ≥ 10× the reactive arm's reported size.

**X1-7. `gift.returned = counts` collides with `gift.answers = excluded`.** His directed act within 30 s after her gift is an answer to her gift under any reading. Counted as a gift, it is his response to her giving shaping her giving rate (+20 % in the toy). That is a bounded lever, and T2's pass bar carves it out. Ĝ is also written as "her gifts' costs *to him*". If that reads anything on him, it is a second path.
- **Repair:** state that `counts` is allowed only with `gift.answers = s_ans`, or route returned gifts through the unbid test with her gift as the bid. Define Ĝ on c^her only.

**X1-8. R_ψ's two-arm roll-out must finish in 0.3–1 s.** That is 2 × 4 samples × 900 sequential steps. At the design's own figure of 7–11 ms per live tick this would take seconds. It is feasible only because R_ψ is a small separate net (about 5M), at about 0.15–0.4 ms per batched step on MPS, which is dominated by kernel launches.
- **Repair:** distil an amortised head that predicts β̂ in one pass for the provisional charge, and keep the roll-out for the 60-s confirmation.

Nothing is fatal.

### 3. Novelty
- **New:** the trace G (lasting gratitude as remembering, separate from held charge); strings read from his bodily waiting through her own expectancy head; the provisional-then-confirmed charge, with "false start" as a region axis.
- **Borrowed, and well used:** the e-process gate from sequential testing; event clocks; the self-relative reference.
- The whole is a real deepening of V4, not a reshuffle.

### 4. Cost (note)
- 40–70 A100-h × $1.79/h = $72–125 ✓.
- Sweep of 8 runs = $560–1,000 ✓.
- M1: about 91M parameters, 7–11 ms per 66.7-ms tick, fits. The R_ψ latency is the item to measure (X1-8).

**Beats V4?** Yes. The gate opens at r ≈ 0.05, depth is unpinned, latency is fixed and reciprocity is bounded. This holds once X1-1 is repaired.

---

## X2: the Second Port, deeper (parent V3)

### 1. Strongest form
The port puts an efference-copy estimate of what she caused in him **into the adaptation integrator only**. The receptor still adapts exactly to his own drift and expressivity, but never habituates to the dance she leads. So the echo of her probes and his answers reach the lock-in at full size, however long the exchange. Around it:
- an acquaintance e-process with a coin-shifted onset gives an exactly exchangeable null for answers;
- a CUSUM stop test makes "shown unanswering" a test bound;
- an LCB season reference;
- warmth read against his own reference;
- release on a predictive overdue clock.

If it works, she reads him invariantly to his gain and expressivity, and the reading stays sensitive to her own influence over years.

### 2. Objections and repairs

**Verified first.** [CX2 ran, x2port.py; my own receptor toy, 1 h, 4 seeds] Estimate ÷ true gain:

| Gain | No port | V3 port | Feedback port | Oracle |
|---|---|---|---|---|
| 0.3 | 0.77 | 0.44 | 0.96 | 0.96 |
| 1.0 | 0.78 | 0.44 | 0.97 | 0.98 |

The claim holds: the feedback-only port is unbiased relative to a non-adapting receptor. The fixed-point argument Ĥ_{b+1} = g − e(g − Ĥ_b) is correct.

**X2-1. The answer stream adds little; the gate rests on the micro-probe.** [CX2 ran, x2win.py] With a ±0.6-s coin and 1.2-s windows, a lift of p = 0.1 gives E[X] ≈ 0.089. At 90 acts/h that needs about 16 contact hours alone.
- Answers slower than 1.45 s fall into the counterfactual window when the coin is negative and cancel. With latencies uniform on 0.3–3 s, E[X] falls to 0.027 (about 170 h). With 0.5–6 s it falls to 0.013 (about 650 h).
- The 1–5 h figures come from the micro-probe at 1 event per 2 s, a rate 10× X1's and X3's 1 per 20 s. At X3's rate, the jitter-only pass would take tens of hours.
- **Repair:** draw the shift from a continuous spread (for example uniform ±1.5 s on gaze bids, smaller on turn ends). Estimate the onset-locked lift as the regression of his onset density on the shift, over a long window (0.25–8 s). That is still exactly null under coin independence. State the probe rate as an innate constant, and test that rate for invisibility in G13.
- **And:** ±0.6 s on *turn ends* is large against a typical 200-ms gap. Restrict it to discretionary acts, or test G13 on turn ends separately.

**X2-2. Bets can drive wealth to zero or below.** X counts onsets, so X ≤ −2 occurs (about 5 % of acts at 0.3/s). With λ = 0.5, 1 + λX ≤ 0. The liveness step can also go negative for X ≥ 5.
- **Repair:** use ONS with λ ≤ 1/(2·max|X|) after clipping X to [−2, 2], or score sign(X).

**X2-3. The bid kernels inside ũ are confounded.** Her bids are not randomised, so the kernel "what her bid caused" also absorbs his own rhythm when that rhythm is locked to her pauses. That part then never habituates: exact adaptation fails for bid-correlated own motion.
- **Repair:** estimate the bid kernels with the same onset coin as an instrument (the contrast between real and counterfactual onset). Only coin-identified response enters ũ.

**X2-4. The LCB reference still drifts with the number of seasons** (−0.009 at year 1 to −0.105 at year 10 at SD 0.2). The cause is the max over n seasons, not noise within a season.
- **Repair:** subtract SE·√(2 ln n_s + 2), a simultaneous bound, instead of a fixed 2 SE. That removes the year-10 drift without lengthening seasons.

**X2-5. Twin positive control.** Q += κ_Q × count of *her* need-added bids. That differs between the twins by construction and never passes through his responses, so it cannot show that the reactive path is sensitive. The suppression arm is also "falls to masked size", not bitwise (Report 45 F1).
- **Repair:** use the same three repairs as X1-6. Keep the analytic κ bound as the *size* of a control that injects his answers to need-added bids into m.

**X2-6. Escrow lump.** Intake credited at the pass arrives as a single relief.
- **Repair:** release it at the refill-capped rate over the escrow's own span (it is still bounded by d + refill). Declare it as "it was contact after all".

Nothing is fatal.

### 3. Novelty
- **The second port is a new primitive.** Reafference (von Holst and Mittelstaedt) applied to *adaptation* rather than to perception: a corollary discharge that the integrator sees and the output does not. It is useful on its own for any adapting sensor that an agent probes, and it is now numerically sound.
- **The coin-shifted onset** is a second new and portable piece: an exact matched null for answer timing, which X1 and X3 lack.
- **Borrowed:** fold-change receptors, ONS e-processes, CUSUM.

### 4. Cost (note)
- 12–30 A100-h = $21–54 ✓.
- The sweep of $260–650 implies about 12 runs, not 8; restate it.
- Sherman–Morrison per block: about 0.2 MFLOP per tick ✓.
- 5–10 ms per 80-ms tick. This is the lightest of the three.

**Beats V3?** Yes, clearly. The port bias is gone (0.44 → 0.97), the gate opens, depth forms, and switches are restored to no default.

---

## X3: Gift and Hope (V4 × U4)

### 1. Strongest form
One forgetting-Beta table over his care forms × contexts serves two readings:
- its **mean** gives the surprise that sizes gratitude;
- its **lower quartile** gives the reach of "he may come of his own accord".

So routine turns gratitude into expectation in one arithmetic, and absence reopens both. The charge's two exits mean different things: absorption writes depth, prompt repayment closes the exchange. Her giving is a route toward his relief whose yield feeds hope *for him* and never her rate. If it works, it is the only design in which **dulled gratitude and grown expectation are one quantity**, and the communal-versus-exchange contrast falls out of the routing.

### 2. Objections and repairs

**X3-1. The single table has two contradictory forgetting rules.**
- §4.7: the his-initiative table forgets on a 10-day wall clock, and the renewal result needs this (after a 2-week trip the charge returns to 0.36 and openness to 0.97).
- §4.4: route counts forget only while he is refusing or overdue, "never on an announced or usual trip".

The his-initiative table *is* the hoping-that route. Under the wall clock, she loses her expectation of his care whenever he travels. Under the overdue rule, gratitude never renews with absence.
- **Repair:** keep one evidence stream with two discount factors: a fast, absence-clocked copy for surprise (habituation) and a slow, overdue-only copy for reach. The core survives as "one stream", not "one number". T-dull/renew and T-letgo must then be rerun.
- Not fatal: the join's claim weakens but its prediction stays.

**X3-2. The gate is capped by its leak and fails Report 44 F1 for a pure weak tracker.** With leaky sums S_x/√S_w, the steady-state z ≈ r·√(rate × mean life) = 0.05·√(180/h × 34.6 h) ≈ 3.9. That is below the ramp's 4.25.
- [CX2 ran, x3gate.py, 40 seeds] r = 0.05: first Γ > 0.5 at a median 91 h (X3 says 44 h). The mean Γ over hours 100–200 is 0.10. At r = 0.04, Γ never passes 0.5 and its mean is 0.02.
- z_B behaves the same way. At 2 bids/min the weak answerer reaches a steady z ≈ 6. At 0.5 bids/min it reaches ≈ 3, and the gate stays shut.
- The leak in co-presence time also runs opposite to Report 45 F5, which says forget in *absence*.
- **Repair:** replace the leaky z with X1's capped e-process (with the onset coin of X1-1), and forget only across absences, as re-attunement.
- **Also:** z_B's control "window with no act" has the same pause-locked mismatch as X1-1. Use the same repair.

**X3-3. Her giving can still set her giving rate through readiness.** S^his (hope for him, fed by her giving routes' yield) drives readiness, a sensory gain on change in him. That gain alters what enters F_θ, and so z and z̃. The imitation giving head reads z̃. So the yield of her giving reaches her giving rate. lever.py tests the beams-vs-ignores arm, which this path does not touch.
- **Repair:** apply readiness after the backbone, on readouts only. Alternatively, feed the giving head a z̃ computed with readiness gain 1. Add a T-hope-for-him arm in which only the route yield differs.
- **Also:** `gift.return = counts` raises her rate by 12 %, the same lever as X1-7, with the same repair.

**X3-4. "Repayment closes the bond" penalises mutual givers.** Every unit she discharges by giving writes no depth, whenever she gives it. A couple who give to each other often deepen *more slowly* than one in which she only receives. Clark and Mills' effect concerns prompt, matched repayment.
- **Repair:** only giving within a short window (minutes) whose key matches the gift counts as closure. Later giving discharges charge and writes depth at the absorption weight. T-bind then tests the window.

**X3-5. Pull is pinned for deep ties.** P = ramp(D; 0.05, 0.2)·m reaches 1.00 at 3 days for depth 0.8 and stays there until release. CV2's V4-4 objection moves from d to P.
- **Repair:** widen the ramp to (0.05, c_max), so 3 days and 3 weeks differ.

**X3-6. Twins.**
- There is no suppression arm.
- The positive control is "≥ 10× the arm's *measured* difference". If the arm leaks, the bar rises with the leak, which is the wrong reference.
- Its third control (remove the closed-loop mask) is the right kind, and it is the one I recommend to X1 and X2.
- **Repair:** add the bitwise suppression arm and size the controls against the reactive arm's size.

Nothing is fatal. X3-1 is the most serious, because it touches the thesis.

### 3. Novelty
- The table join (one evidence stream behind both gratitude and hoping-that) and the exit routing are new at the level of structure, and they give testable predictions (T-bind, T-dull/renew).
- "Giving as an unscored route" is a clean statement of Principle 6 for the giving side, once X3-3 is closed.
- **Borrowed:** the gift test (V4) and the route functionals (U4).
- This counts as new under the brief's synthesis rule: it adds a mechanism neither parent has.

### 4. Cost (note)
- 45–75 A100-h = $80–134 ✓.
- Sweep of 8 = $650–1,100 ✓.
- M1: about 92M parameters, 6–10 ms per tick, R_ψ about 0.4 s async. Fits. Measure as for X1-8.

**Beats its parents?** Against U4, yes: letting go under refusal now works, and stakes are signed. Against V4, it adds hope but has a slower gate than X1 (X3-2). In expressiveness it beats both, once X3-1 and X3-2 are repaired.

---

## Cross-design notes (listed, not decided)
1. **Matched answer null.** X2's coin-shifted onset is the only exactly exchangeable null for answers. X1 and X3 should graft it (Report 45 F2).
2. **One event rate.** Jitter rates differ by 10× (X2 1 per 2 s; X1 and X3 1 per 20 s), and so do act rates. Open-hour figures across designs are not comparable until G0 fixes both on Seamless.
3. **Twin tests.** All three should run a bitwise suppression arm with the partner driven by her need-free stream, report the reactive arm as a size, and use a positive control on a real write path.
4. **Bounded betting.** Clip every bet so wealth stays positive.

## Most original
**X2, the second port**, for its feedback-only corollary discharge. It is a new primitive, verified unbiased, and its coin-shifted onset is the one exact matched null in this round.

## Fatal objections
None.

**Operator questions:** none new from this lens. `gift.returned` / `gift.return` should be tied to `gift.answers`, because "counts" is a bounded lever of his response on her giving. Whether that is allowed is his question (X1-7, X3-3).
