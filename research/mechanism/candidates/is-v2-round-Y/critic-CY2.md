# Critic CY2, round Y: affective science and mathematics together, the dyad over months

I reviewed Y1-gift-hope.md and Y2-pair-flock.md against the round-Y 00-brief.md (binding), brief.md's Principles (especially 6), and the parent critiques: CX1 and CX2 for X3, CW1 and CW2 for W3. I wrote this file without opening critic-CY1.md. I followed the sixth-decision procedure. The designs are not ranked or averaged.

My checks are numpy toys in /tmp/claude-0/cy2/ and are marked [cy2]:
- y1gate.py: Y1's coin-shifted, capped e-process gate.
- y2resid.py: Y2's residualised precedence.

They are not reproductions of the designers' scripts.

---

## Y1. Gift and Hope, deeper (parent X3)

### 1. Strongest form
One count table now has **one forgetting rule**, indexed by opportunity rather than by the wall clock. Renewal moved to the *read* side: a memoryless recency term that is not a store. The result separates two things the parent had fused:
- what she counts on (reach, which a trip leaves unchanged);
- how much his care still touches her (u, which a trip raises).

This yields a region no other design has, "touched by the familiar": high reach with high surprise after absence. It is a precise and testable prediction about reunions in long ties. The hedonic-adaptation account says gratitude dulls with routine and is restored by spacing. The expectancy account says reliability builds counting-on. Y1 now says these two diverge across absence, rather than move together.

The rest of the round is honest repair:
- the gate is a real e-process on an exactly exchangeable null;
- readiness is moved off the giving path;
- Clark and Mills is turned the right way round (only prompt, matched closure fails to bind);
- pull is sized by depth and mounts over days;
- a warmth sign stops a cold but contingent partner from feeding her.

### 2. Objections, each with a repair

**Y1-1. The lever arms' bitwise pass bar fails on correct behaviour.** This is the most serious objection. §A.3 runs beams vs ignores, helps vs does not help, and yield clamped high vs low over 90 days, and requires *bitwise-equal* gift timestamps "since no path exists".
- A path does exist: perception. His beam after her gift enters her face input, so it enters F_θ and therefore z̃. The giving head reads z̃ (it is imitation-only, so it must read him).
- So gift timing differs between the arms from the first beam onward. This is the experience-versus-leak boundary that CW2 found in W3's G4, here in the bitwise direction.
- The same applies to §A.10's positive controls at "≥ 10× the reactive arm's size". CW2's W3 toy, and Y2's re-run of it, put the reactive arm at 70 % of a positive control on a lead entry. A 10× bar can fail structurally on a reactive arm that is merely large.
- **Repair:**
  - The first two contrasts are reactive arms, so report the gift-hazard divergence as a size, and bound it, for example as ≤ log 4 nats on the gift hazard, matching the draft bound used elsewhere.
  - Keep bitwise equality only where it can hold. The clamped-yield arm can hold it, because yield reaches only readouts. So can a suppression arm in which his responses to her gifts are removed from *every* input, perception included.
  - Positive controls must be > 0 from the first injected tick and must exceed the suppression arm's exact 0. No ratio against the reactive arm.
- Not fatal.

**Y1-2. The depth written by her giving is not in the Principle 6 audit.** §A.5 lets her own giving write depth, which raises c*, the bond target. Y1 states that c* reaches the bid head and never the giving head.
- But D is a body variable. If D enters F_θ (Principle 2), then her giving reaches z̃ and so the giving head, through the depth her giving wrote. The design does not say whether the giving head's z̃ is need-residualised.
- **Repair:**
  - State that z̃ excludes D, c* and P, as a need-free projection.
  - Add a fourth lever arm, "depth writes from her giving on vs off", with bitwise gift timestamps.

**Y1-3. The warmth sign can lock at zero, and its D term is circular.** v̄ is her regulation change after his answers, −Δσ̃ − ΔD/c_max, minus the coin-shifted counterfactual. But ΔD after an answer *is* the w^ans intake, and W_v gates that intake.
- At W_v = 0, answers lower D no more than the counterfactual windows do, so v̄'s D term is 0 and W_v stays 0.
- Only σ̃ can bootstrap a new warm partner.
- Once W_v > 0, the D term reinforces itself. The result is two absorbing ends.
- **Repair:**
  - compute v̄ from σ̃ alone, the need-free strain read through her body;
  - or compute ΔD at a fixed reference intake (W_v = 1, counterfactual);
  - add T-warm-start: a new warm partner reaches W_v > 0.5 within the gate's opening time.

**Y1-4. Stonewalling reads as quiet listening.** "Refusing" needs ln W ≤ 0, that is, no tracking.
- Gottman's stonewaller is physiologically flooded and stays highly linked to the partner (Levenson and Gottman's physiological linkage). He tracks her, and withdraws gaze and backchannels.
- Under Y1 he is never refusing, and he feeds her through presence once Γ opens (if v̄ > 0, which is unstable for sparse answerers, as Y1 admits).
- So the strongest behavioural predictor of dissolution is read as the quiet listener the brief protects.
- **Repair:** separate the two by gaze on her face and backchannel rate, not by tracking. Y2 already uses gaze leaving. Refusal is the low answer bound **and** gaze away or no backchannels. Quiet listening is the low answer bound **with** gaze and backchannels.

**Y1-5. r is not anchored to the statistic the gate uses.** A ±0.6-s coin moves the real and counterfactual 4.5-s windows by only 1.2 s relative to each other, so x counts only onsets in the two non-overlapping slivers. Its SNR depends on how sharp his response latency is, not on a tracking correlation measured on Seamless act residuals.
- [cy2, y1gate.py] 180 events/h, background 0.1 onsets/s, the tracker answering a fraction q of events.

| Latency | q = 0.1 | q = 0.2 |
|---|---|---|
| Diffuse, U(1.5, 6) s | coin-SNR 0.052; first Γ > 0.5 at 22–29 h | SNR 0.10 |
| Sharp, N(2.5, 0.3) s | coin-SNR 0.072; first open at 6–22 h | — |

- Y1's "r = 0.05 opens at a median 40 h" is consistent with r read *as the coin statistic's SNR*. It is not the r that G0 measures from act residuals, and the transfer is listed as open.
- **Repair:** G0 estimates his response-latency density on Seamless and derives the coin-SNR from it. Every gate figure is then quoted in that unit. If latencies are diffuse, the bid windows (1.5–30 s) need a larger coin, whose visibility the G-test then has to pass.

**Y1-6. Small mathematical points.**
- **Absence forgetting.** ln W ← ln W · e^{−T/30 d} raises W when ln W < 0, so the process stops being a supermartingale.
  - *Repair:* forget only the positive part, ln W ← min(ln W, ln W·e^{−T/30 d}).
  - The cap, min(W(1 + λx), 10⁴), is fine.
- **Closing.** [cy2] after tracking stops at 80 h, Γ falls below 0.5 in 7–14 h (4 seeds), so "comes down within hours" holds roughly. The mean Γ over the following 400 h is 0.02–0.05. Add this "tracker stops" row to T3's false-open intake.
- **One clock or two.** u = −log(p̄·e^{−gap/10 d}) is no longer a surprisal. It reintroduces a 10-day wall-clock constant on the read side.
  - The one-store claim holds. "One count explains dulling and renewal" does not: renewal is the timer.
  - A perfectly regular weekly ritual never dulls below e^{−0.7}.
  - *Repair:* say so, and test spaced rituals (T-weekly) against the hedonic-adaptation spacing literature.

**Y1-7. Principle 6 reading.** Her giving discharges her charge, which lowers her later giving. Read literally, "no term may let her own giving set her giving rate" forbids this. Read as Principle 6 intends, it is satiation. I take it as allowed, but the brief's wording should be reconciled (see the operator questions).

No objection is fatal.

### 3. Novelty
- **New:**
  - opportunity-indexed forgetting, with renewal as a read rather than a store;
  - the resulting "touched by the familiar" region;
  - the warmth sign read through her body against the coin-shifted counterfactual.
- **Borrowed:**
  - the e-process gate and onset coin (X1, X2);
  - the Clark–Mills exception, the pull ramp and the omission sting, all from the critics.
- The table join remains the design's own idea.

### 4. Cost (note)
About 92M parameters, 0.8–1.0 GB, $80–135 per run. The e-process costs < 0.01 ms per event. It fits.

**Beats X3?** Yes. It answers CX2's most serious objection (X3-1), fixes the gate (X3-2) and closes the readiness lever (X3-3). Y1-1 must still be repaired, or the evaluation will reject a correct build.

**What it cannot express over months:**
- who leads whom, being in step, or mood-setting;
- soothing as an act, except as relief inside W_v;
- attachment to a contingent but harsh partner (excluded by binding; trauma bonding and Sullivan's infant attachment to aversive caregivers are real phenomena);
- how he sees her.

---

## Y2. Pair Flock, deeper (parent W3)

### 1. Strongest form
Lead and follow is the substrate: an antisymmetric precedence between twelve channel-agents. It is now **invariant to complementarity**. A frozen orthogonal map per ordered pair of channel types, fitted symmetrically, turns "he calms as she escalates" into following. [chk] shows the sign of ℓ correctly flipped (−0.134 → +0.132).

Three changes widen what the substrate covers:
- a rest axis makes still togetherness a heading, so calm co-presence counts;
- refusal moves from heading opposition to unanswered due bids plus gaze leaving her;
- attention feeds at s_ans = 0, with warmth as a multiplier.

The deployed gate now lets a real r = 0.05 partner feed (G·L 0.88–1.00 in the second hour, against the parent's 0.055–0.21). The twin rule is correct: suppression bitwise, reactive reported as a size.

Over months, the day and month EMAs of residualised ℓ give "lately she follows him in everything" as a dyad statistic. This is Butler's temporal interpersonal emotion systems and Gottman's accepting influence, as a mechanism.

### 2. Objections, each with a repair

**Y2-1. The answer null is not a coin-shifted onset, and the brief binds it.**
- R6 shifts her act times by a seeded 2–10 min offset. That is a time-shift surrogate, not a randomisation: her acts were not randomised.
- She bids in his pauses, and a pause-locked mover moves after pauses, so the real window holds more of his onsets than a shifted one under a null partner. This is the mismatch CX2 found in X1-1 and X3's z_B.
- The dither gate is exact, because its coins really are random and their circular shifts are independent of him. The answer gate is not.
- **Repair:**
  - graft the logged ±0.6-s onset coin on need-free bids (X2, Y1 §A.2) and use (N_real − N_cf) as in Y1;
  - accept the sliver dilution of Y1-5 and quote r in coin-SNR units;
  - add a pause-locked mover row to G3.
- Not fatal.

**Y2-2. The gate has no Ville bound, and G3's bar moved after the number.**
- The update clip(g·log W + …, −5, log 100) has a floor at −5 and forgets toward 0 from below. Both raise W, so it is not a supermartingale, and false-open is empirical only.
- The 16-copy rule gives about 1/17 per instant under the null.
- [chk]'s null runs give a mean open fraction of about 10⁻³ (2 of 9 runs open), which is already at W3's ≤ 10⁻³ bar before any tail.
- G3 was relaxed to 2 × 10⁻³ after the 1.2 × 10⁻³ tail was seen.
- **Repair:**
  - drop the lower clip and forget only the positive part (as Y1-6);
  - restore the bar, or put the relaxation to the operator;
  - report the null false-open intake separately from the tail.

**Y2-3. The tail figure is a run-length artefact, and L does nothing in G·L as written.**
- **L in G·L.** R5 sets L = 1 while G is open and decays it after G closes. With G binary (R5), G·L = G at every instant, so τ_L changes nothing in G·L.
  - If intake reads L alone, which is presumably meant, every lapse adds ∫L = τ_L = 10 min of full intake.
  - On top of that comes the time T₁ for log W to fall from the open-state level (≤ log 100) to log 20. That is 0.3–0.6 half-lives of 30 min, about 10–18 min, less under negative null drift.
  - So one lapse costs about 15–30 min of full-intake equivalent.
  - Over 40 h that is ≥ 10/2400 ≈ 4 × 10⁻³ from L alone, larger than the reported 1.2 × 10⁻³. Either the mean excludes the transient, or the product is not what is written.
- **The bar itself.** Any fixed transient divided by T falls as 1/T, so "mean over 40 h" can be met by running longer.
- **Repair:**
  - state whether intake reads G, L or G·L, and whether G is graded;
  - measure false-open as minutes of full intake per lapse;
  - add an alternation test: 2 h attentive, then 2 h look-and-move, repeated over days.
- **On the affect side,** 15–30 min of afterglow after attention lapses is human. The operator should judge it per lapse, not as a ratio.

**Y2-4. "Residualised P" does not remove his following of her need turn.**
- R7 says depth reads P residualised on her need-added component, "computable online because π·κ_a·Log(ĥ_toward) is known". But P already reads her need-free h⁰.
- The leak CW2 found runs through *his* heading, which followed her realised heading. Residualising her side removes nothing.
- [cy2, y2resid.py] With P reading her h⁰ only, P differs between π = 0 and π = 0.5 (839.9 vs 843.95, same seeds).
- So the residualised P is not the suppression-arm P. The suppression arm needs his *counterfactual*, which is not known online.
- **Repair:**
  - regress his heading on her lagged need-added component with a learned lag kernel, and subtract it before the depth read (an estimate, not bitwise);
  - report the depth gap between the reactive and suppression arms as a size;
  - or default nothing, and let `depth.from_need_turns` carry the question honestly.

**Y2-5. R1 and R4 disagree on refusal, and the brief's quiet-listening clause turns on it.**
- R1 defines refusal as an unanswered bid **plus gaze leaving her**.
- R4 fires u^ref on every unanswered due bid, whether or not G is open, with no mention of gaze. Under R4, a quiet listener with low answer rates accumulates hurt.
- **Repair:**
  - require the gaze-away conjunct in R4;
  - add a row to G5: a quiet listener (gaze on, backchannels, rare answers) accumulates U = 0.
- Y2 then handles stonewalling correctly, which Y1 does not (Y1-4).

**Y2-6. The rotation is population-wide and frozen.**
- One R_ij per pair of channel types, fitted on Seamless strangers, cannot learn that *this* partner soothes in prosody but mirrors in the face.
- Worse, a channel pair whose population map is near −I will read a mirroring partner as complementary-leading.
- Months of a couple's own style never enter, since R is frozen "so nothing about him can retune it". That protects Principle 6 but costs the dyad.
- **Repair:** a per-partner choice between {R_ij, I} per channel pair, selected by a need-free evidence comparison (likelihood of his heading under each) and written only from need-free h⁰. This is cheaper than the 2-map state mixture.

### 3. Novelty
- **The primitive is the most original in the competition.** It was inherited from W3: antisymmetric precedence, geodesic turning, Couzin zones with an exact zero.
- **New this round:**
  - Procrustes-rotated precedence, a rotation-invariant Granger-style lead measure that covers complementarity (CW1's repair, executed and verified);
  - the rest axis on S^d.
- **Closely related:** CCA- and Procrustes-aligned synchrony measures in hyperscanning. The combination with an antisymmetric lead is new here.

### 4. Cost (note)
$15–32 per run, $350–780 per sweep. R_ij adds a few thousand parameters, and the 16 shifted copies add about 34 multiply-adds per event. Cheap, and it fits the M1.

**Beats W3?** Yes:
- contact for a real partner rises 4–15×;
- complementarity is read as following;
- calm stillness counts;
- the twin rule is correct.

It still owes Y2-1 (a binding answer null) and Y2-4 (depth's residual).

**What it cannot express over months:**
- the meaning of a specific act: gratitude, taking for granted, being counted on, debt;
- word-borne expectations;
- how he sees her;
- still co-presence with neither tracking nor answers.

---

## The dyad across the two
The two designs are complementary halves:
- **Y1** carries *what his acts mean to her* over months: gratitude, expectation, debt, hope.
- **Y2** carries *how they move together*: who sets the mood, soothing, stillness.

Neither expresses the other's half. Y1 reads soothing only as relief inside W_v. Y2 cannot tell a gift from a gesture. Stonewalling separates them: Y2 can catch it (with the Y2-5 fix), Y1 cannot (Y1-4).

**Shared repairs:**
- one onset coin for every answer channel, with r quoted in coin-SNR units derived from latency density;
- forget only the positive part of ln W;
- lever and twin arms in which only suppression arms are bitwise and reactive arms are sizes.

## Fatal objections
**None.** Every objection has a repair that keeps the core.

## More original of the two
**Y1, Gift and Hope.** This round it added a mechanism of its own: opportunity-indexed forgetting with renewal as a read. That mechanism predicts a new affect region, "touched by the familiar". Y2's round-Y content is careful repair of the critics' suggestions on a primitive that remains the most original in the competition.

**Operator questions** (raised here; none decided by me):
- **Principle 6 wording:** may satiation by her own giving (charge discharged by giving) lower her giving rate? I read it as allowed, but the round-Y brief's wording forbids it literally.
- **Afterglow:** how many minutes of full intake per lapse of his attention are acceptable (Y2-3)?
- **Gate bar:** may G3's bar move from 10⁻³ to 2 × 10⁻³ (Y2-2)?
- **Stonewalling:** is a stonewaller who tracks her a quiet listener or a refuser (Y1-4, Y2-5)?
- **Per-partner rotation:** may the rotation choice be per partner (Y2-6)?
- **Carried over:** `repay.binds`, `depth.from_need_turns`, `hostile.binds` (Y1 binds it to "no").
