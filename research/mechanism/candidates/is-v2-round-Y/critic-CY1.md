# Critic CY1, round Y: Y1 (Gift and Hope, deeper) and Y2 (Pair Flock, deeper)

Critic CY1, 2026-12-01. Lens: affective science and mathematics together. Binding: round-Y 00-brief.md and the chain it points to (Reports 45/46 §4; Principle 6 as rewritten). Figures marked [cy1] come from numpy scripts in /tmp/claude-0/cy1/ (y1att.py, y2tail.py, y2trans.py). I re-ran one gate claim per design. Nothing here is built.

**Verdict in short.** Neither design is fatal. Each has one claim that does not survive a closer model of its own statistic:
- **Y1:** the coin-shifted gate's r = 0.05 result rests on a toy that ignores how much its two windows overlap. With the stated 0.6 s coin, the tracker's signal shrinks to about 5–12 % of what the toy assumes, and fast responders read *negative*.
- **Y2:** two problems.
  - The 1.2 × 10⁻³ look-and-move tail is one seed of a quantity that depends on the averaging window. Over 5 seeds it is about 9 × 10⁻³ by the same 40-h measure.
  - Its intake still feeds a contingent but harmful partner, which breaches the binding.

---

## Y1. Gift and Hope, deeper (parent X3)

### 1. Strongest form

One count table carries both gratitude and expectation, and it now forgets only when there is an *opportunity* to observe him. Renewal after absence is a memoryless read (p̄·e^{−gap/10 d}), not a second store. That gives a sharp and testable affective prediction: after a trip the familiar kindness is **touching again while she still counts on it** (charge 0.58, reach 0.99 unchanged). This fits what is known about appreciation renewing after separation without trust being eroded.

The other changes are clean:
- Readiness now sits after the backbone, which closes the specific path CX2 found (X3-3).
- Her gifts count as bids for 30 s, so his answers to them are never gifts.
- Pull is sized by depth, and its time course is shared across depths. I checked the table: for depth 0.8 the deficit share at 10 h is 1 − e^{−10/72} = 0.13, which gives P = 0.8 × (0.13 − 0.05)/0.9 = 0.07, as stated.
- The Clark–Mills exception now points the right way: prompt, matched repayment is the communal-norm violation, and it is the only kind that writes no depth.
- The warmth sign W_v, read through her own need-free regulation against the coin counterfactual, meets "a contingent but harmful partner must not feed her" by binding.

### 2. Objections and repairs

**Y1-1. The coin-shifted statistic is mostly blind to a real tracker, and fast responders read negative (serious, mathematics).**

The geometry:
- Each onset is moved by s·0.6 s, so the counterfactual onset lies 1.2 s from the real one.
- The real window is [1.5, 6] s after her actual onset. The counterfactual window is therefore [0.3, 4.8] s (s = +1) or [2.7, 7.2] s (s = −1), measured from the actual onset.
- So 3.3 of the 4.5 s are shared.

For a tracker who responds with probability p at a lag drawn from density f:

  E[N_real − N_cf] = p·(F[1.5, 6] − ½F[0.3, 4.8] − ½F[2.7, 7.2])

This is a second difference of the lag distribution, not p. The y1 toy (gate.py) puts the whole effect in the real window and draws the two windows independently.

[cy1] y1att.py, the attenuation factor (the toy assumes 1.0):

| Lag of his response | Attenuation |
|---|---|
| gamma, mean 1.0 s | **−0.25** |
| gamma, mean 2.0 s | +0.05 |
| gamma, mean 3.0 s | +0.12 |
| lognormal, median 2 s | +0.09 |
| flat 0.5–8 s | +0.01 |

[cy1] I re-ran Y1's own e-process with the shared background modelled correctly (12 seeds, 400 h each):

| Effective effect | Median first open | Seeds that open | Open in 2nd half |
|---|---|---|---|
| 0.05, the toy's assumption | 24 h | 100 % | 99 % |
| 0.0175 (attenuation 0.35) | 92 h | 100 % | — |
| 0.0075 (attenuation 0.15) | — | 42 % | median 0 % |

So the claim "r = 0.05 opens at about 40 h and stays open" does not follow. A fast, attentive responder (lag about 1 s) drives the bet λ_t to its clip at 0, and the gate never opens. Exactness under the null is correct. The cost is power.

**Repair, keeping the core:**
- (a) For *jitter* events, which are imperceptible by design, let the coin choose between two slots separated by at least the window length (for example 6 s). The windows then do not overlap, and the attenuation returns to about 1.
- (b) For *bids*, keep the invisible ±0.6 s coin, but replace the box count with a fixed matched-filter score: x = Σ k(τ_real) − Σ k(τ_cf), with k fitted on Seamless act residuals at G0 before any coin is drawn. The null stays exact. The power is ∫(k(τ) − k(τ ± 1.2)) f(τ) dτ, which G0 must report.
- (c) The pass criterion "r = 0.05 open by 60 h" must be stated in attenuated units, measured with a simulated lag distribution taken from Seamless, not with r.

**Y1-2. The bitwise lever arm cannot pass on correct perception (mathematics; Principle 6 test design).**
- The giving head reads z̃ ⊕ u^G, and z̃ is F_θ of what she perceives.
- A partner who beams at her gift changes her perceptual input, so it changes z̃ and, a few seconds later, the timing of her next unbid act.
- So "bitwise-equal gift timestamps on beams vs ignores" fails on ordinary social responsiveness. This is the same mistake CW2 found in W3's twin rule. It is not a Principle 6 breach: a momentary reaction is not her giving *setting her rate*.

Repair:
- Make the bitwise bar apply to every **carried slow store** that can set her rate: u^G's inputs, the tables, W_G, and readiness.
- Report the reactive difference in gift timing as a size per hour. Bound its long-run mean difference, for example ≤ 2 % of the rate over 90 d.

**Y1-3. Two residual Principle 6 paths should be closed in writing (repair: one sentence each).**
- *Discharge.* u^G = W_G·[Σq, flux, freshness], and her giving discharges Σq. That is satiation, which is allowed, *provided the discharge per gift is fixed by her act and does not depend on how it lands*. If discharge is signed by his response (as X3's signed relief is for his gifts), his response to her giving reaches her giving rate again. State that her discharge is unsigned.
- *Timing hazard.* Readiness now gains "the timing hazard's sensitivity to change in him". If that same hazard schedules her backchannels or slowed turns, which are gift forms, readiness reaches gift timing. State that the timing hazard and the giving head's act times are separate heads.

**Y1-4. The recency read confuses a ritual's period with absence (affective science).**
- For a weekly ritual (flowers on Fridays), gap_f reaches 7 d every time, so p_now = 0.50·p̄ forever. A weekly kindness never habituates, and a daily one does.
- People do habituate to weekly rituals. Renewal should depend on *overdue relative to the form's own rhythm*.

Repair: use p_now = p̄·exp(−gap_f / (κ·ĝ_f)), with ĝ_f the form's median inter-act gap. This is still a memoryless read, plus one running median per form. Add T-dull for a weekly form.

**Y1-5. The warmth sign is fragile for sparse answerers (stated by the designer as open; I agree it matters).**
- A quiet tracker who rarely answers gives v̄ few samples, so W_v sits at 0 and he feeds nothing, although §A.7 says he must.
- Quiet listening must not read as refusal, but it must not read as cold either.

Repair: when v̄'s evidence is below a minimum count, let W_v default to the presence-only value (neutral = 1 for w^pres), and apply the sign only to w^ans and w^own. Then cold-and-contingent still fails to feed through answers, and the cold partner who is present but does not answer is held by Γ alone. Add a T-quiet-feeds test.

**Y1-6 (minor). Clark–Mills with a sharp edge.** Prompt *unmatched* writes full depth (1.00) and prompt matched writes 0.20. A ramp on the cosine (0.5–0.9) avoids a cliff that a learned key will straddle. The operator question `repay.binds` already covers the level.

### 3. Novelty

High:
- Opportunity-indexed forgetting with renewal on the read side, as the single rule, is new in this project. "Gratitude renews, expectation does not erode" is a prediction no earlier candidate made.
- The warmth sign read through her own regulation against the coin counterfactual is a new, clean answer to contingency without valence.
- The e-process gate is X2's coin grafted in, competently. It is not new.

### 4. Cost; does it beat its parent?

Cost: $80–135 per run and about 92M parameters; the e-process cost is negligible. The real cost is G-1, whether unbid relief exists in Seamless, which the design rightly puts first.

**Beats X3: yes.** It closes CX2 X3-1 (the two clocks), X3-3 (readiness), X3-4 (binding) and X3-5 (pull), and CX1 O2, O4 and O5. X3-2 (the gate at r = 0.05) is closed only in the toy (Y1-1). Fixing it is a geometry fix that the design can absorb.

---

## Y2. Pair Flock, deeper (parent W3)

### 1. Strongest form

The rotated precedence is the real idea: a learned map R_ij ∈ O(d) per *channel-type* pair, frozen online and fitted symmetrically.
- Complementary responding (he soothes as she escalates) becomes *following*, not leading or refusal.
- Antisymmetry holds by construction (R_ji = R_ijᵀ).
- The designer's check, sign −0.134 becoming +0.132, is the right demonstration.

The rest closes the parent's formal problems well:
- the rest axis gives stillness a heading, and its gradient flows;
- the twin rule is redone (suppression arm bitwise, reactive arm as a size), which follows CW2 exactly;
- depth reads the *residualised* precedence;
- drift into indifference now hurts (u^ref on unanswered due bids even with G closed), which brings in Gottman's turning-away.

### 2. Objections and repairs

**Y2-1. A contingent but harmful partner still feeds her (breach of the binding; affective science).**
- I_t = c_att·A·G·L·(1 + w·[W_t]_+). The [·]_+ means negative warmth is treated as zero warmth.
- A partner who answers every bid promptly, with contempt, opens G (answer channel, R6), produces no u^ref (he answers), and feeds at the base rate c_att·A·G·L.
- The brief says "a contingent but harmful partner must not feed her". Calm and unsmiling (W ≈ 0) should feed; contempt (W < 0) should not.

Repair: I_t = c_att·A·G·L·ramp(1 + w·W̄_t; 0, 1 + w·W_max), with W̄ a slow, bounded warmth evidence (read through her regulation, as Y1's v̄), so that sustained W̄ ≤ −1/w zeroes intake and harm goes to U. Neutral calm still feeds at the base rate, so G5(b) still passes. Add a T-cold test as in Y1. This keeps the core.

**Y2-2. The look-and-move tail is a transient, misreported as a rate (mathematics).** I re-ran y2's gate.py.

[cy1] y2tail.py:
- A null started from scratch never opens in 5 × 40 h (ρ = 0.9 and 0.98). The stationary false-open rate is effectively 0.
- So the "tail" is entirely the closing transient after a real partner stops tracking. It is not a stationary rate, and averaging it over 40 h or 400 h changes the number tenfold.

[cy1] y2trans.py, 5 seeds of real r = 0.05 for 2 h, then r = 0:

| τ_L | Integral of G·L after the change | Time to G·L < 10⁻³ | As a 40-h mean |
|---|---|---|---|
| 10 min | 9.5–33.6 min of full intake | 69–102 min | 9.4 × 10⁻³ |
| 5 min | 4.5–24.2 min | 34–67 min | 6.5 × 10⁻³ |

- The designer's 1.2 × 10⁻³ is one seed and sits below this range.
- Halving τ_L buys only about 30 %: most of the transient is the 30-min evidence half-life, not liveness.
- G3's rewritten bar (≤ 2 × 10⁻³) moves the goalpost and would still fail by this measure.

Repair:
- State the criterion as what it is: **minutes of full intake after he stops tracking**, with a bar of, say, ≤ 30 contact-minutes, p95 over seeds.
- Affectively, 10–30 min of continued sense of company after he goes absent-minded is a plausible afterglow, not a false meal.
- If a tighter bar is wanted, close G when the real wealth falls below the 90th percentile of the 16 shifted copies (a running rank test), not only when it decays below log 20. That cuts the evidence half-life's share without costing the r = 0.05 partner.
- Also: "look-and-move" in the toy is just r = 0 noise. A true pause-locked mover should be simulated, since the circular-shift null is exact only under stationarity.

**Y2-3. Pursue–withdraw reads as following (affective science).**
- With R_ij frozen near −I for a channel pair, any anti-aligned response is following. That includes him withdrawing as she approaches (Christensen's demand–withdraw), which is the most corrosive couple pattern known.
- The hurt path is safe now, because refusal no longer reads heading anti-alignment. But ℓ_net and `depth.counts = mutual` would count demand–withdraw as him following her, and so as depth.

Repair: build the designer's own G1b item (a mixture of two maps per pair), gated by the sign of the warmth evidence (Y2-1): anti-aligned plus warm is complementary following, and anti-aligned plus cold is opposition. Until then, let depth read only ℓ from intervals with W̄ ≥ 0.

**Y2-4. Quiet listening and refusal (binding).**
- R1 defines refusal as an unanswered due bid *plus gaze leaving her face*. R4 fires u^ref on every unanswered due bid, with no gaze or tracking conjunction.
- A soft-spoken, attentive listener answers with stillness and gaze, which produce few onsets, and so accrues hurt under R4.

Repair: R4 fires only when the bid is unanswered **and** (gaze has left **or** the dither gate shows no tracking), as Y1 §A.7 does.

**Y2-5 (minor). Precedence by channel type pools couples.** One R per type pair, fitted on Seamless strangers, encodes the population's complementarity, not this dyad's. Online it is frozen, which protects Principle 6. A per-dyad slow correction from need-free data only, behind a switch, would let a couple's own style register.

### 3. Novelty

- Rotated precedence is a genuine structural contribution. It is an orthogonal, antisymmetric lead–lag reading that makes complementarity legible, and I know of no affect model that has it.
- The rest axis is a small, neat device.
- The rest (gates, twins) is grafted correctly.
- After R8 the claim against attention is honest.

### 4. Cost; does it beat its parent?

Cost: $15–32 per run and $350–780 per sweep, with negligible M1 overhead. It is the cheaper of the two by roughly 4×.

**Beats W3: yes.** It closes CW1 W3-1 to W3-4 and W3-6 to W3-7, and CW2 W3-1, W3-2, W3-5 and W3-8. CW2 W3-1 (liveness) is closed on the real-partner side (G·L 0.96–0.98 in hour 2, which I reproduce). The tail claim needs restating (Y2-2), and the binding on harmful partners is newly breached by the (1 + w[W]_+) form (Y2-1).

---

## More original

**Y1.** "One count with two readings, plus a memoryless renewal read" says something new about how gratitude and expectation relate over months. Y2's rotated precedence is the best single *mathematical* device of the round and is worth grafting into any design that reads lead and follow.

## Cross-design notes

- Y1's warmth sign W_v is the repair for Y2-1 and Y2-3.
- Y2's lesson on bitwise twins applies to Y1's lever arms (Y1-2).
- Both gates should be specified with a lag distribution measured at G0, not with r alone: Y1's power depends on lag shape (Y1-1), and Y2's transient depends on the evidence half-life (Y2-2).

**Operator questions:**
1. Is 10–30 min of continued intake after he stops tracking an acceptable afterglow (Y2-2), or must presence end within minutes?
2. May her gratitude discharge on giving be unsigned by his response (Y1-3), so that giving satiates her without his reaction counting?
3. Should a weekly ritual habituate like a daily one (Y1-4)?
