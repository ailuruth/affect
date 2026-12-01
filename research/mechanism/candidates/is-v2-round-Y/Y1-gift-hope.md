# Y1. Gift and Hope, deeper: one count rule, a gate that stays open, pull sized by depth over days, giving back that binds

Designer Y1, round Y, 2026-12-01. Parent: **X3** Gift and Hope (is-v2-round-X/X3-gift-hope.md). Critics answered: CX1 (O1–O6) and CX2 (X3-1 to X3-6), under the round-Y brief. Toy figures marked [y1] come from numpy scripts in /tmp/claude-0/y1/ (gate.py, table.py, pull.py, bind.py). Nothing has been built or trained. Anything not restated here is X3 unchanged.

## In plain words

The core of X3 stays. One count table over his care forms and contexts serves two readings: its mean gives the surprise that sizes her gratitude, and its lower quartile gives the reach of "he may come of his own accord". So routine turns gratitude into expectation. His unasked care opens his-initiative routes (hoping-that). Her giving is a route toward his relief, and it is never scored.

Round Y makes six changes.

1. **One forgetting rule.** The table forgets per *opportunity*, not per day of wall clock. An opportunity is a co-present context bin, or a day on which he is overdue or present and refusing. Absence on a usual trip is not an opportunity, so it erodes nothing. Gratitude still renews after absence, through a memoryless recency term on the *read* side. That term is not a store.
2. **The gate** is a capped, bounded-bet e-process on a coin-shifted matched null, at one event rate. It forgets only across absences. The r = 0.05 tracker now opens and stays open.
3. **Readiness** acts after the backbone, on readouts only, so it cannot reach the giving head. Answers to her gifts are never gifts.
4. **Pull** is sized by depth and mounts over days.
5. **Her giving back** writes depth unless it is prompt and matched (Clark & Mills).
6. **A warmth sign** multiplies all intake, so a cold but contingent partner opens the contingency gate yet feeds her nothing.

---

## A. Responses to objections

### A.1 CX2 X3-1: two forgetting rules in one table (the most serious)

**One rule, for every count table** (the his-initiative table, her route bundles, her giving routes):

  at each opportunity: (a, b) ← λ(a, b) + (o, 1 − o),  λ = 1 − 1/30

The outcome o depends on the kind of opportunity:

| Opportunity | Outcome o |
|---|---|
| Co-present context bin (his table) | 1 if his care of form f came, else 0 |
| Her attempt (route bundles) | 1 if the route reached its outcome, else 0 |
| A day he is **overdue**, or present and **refusing** (§A.7) | p̄_pool, his pooled current rate over the routes she still tries (as X3 §4.4) |

- A usual or announced trip produces no opportunities, so nothing moves.
- X3's 10-day wall clock and its per-attempt forgetting are both **removed**.
- Counts stay ≥ the prior (0.5, 0.5) scaled by λ, never ≤ 0.

**Renewal without erosion.** Surprise reads the table times a memoryless recency factor:

  p_now = p̄_{fc} · exp(−gap_f / 10 d),  u = −log p_now

Here gap_f is the time since his last act of form f. Reach reads the table only.

So an absence makes his care *touching again* while she *still counts on it*. This is a sharper prediction than X3's, where a trip reopened openness to 0.97. CX2 is right that eroding expectation on every trip contradicts the overdue rule.

[y1] table.py, daily morning care:

| Case | Charge factor u/(u+1) | Reach (q25) |
|---|---|---|
| Day 1 | 0.44 | 0.15 |
| Day 60 | 0.09 | 0.99 |
| After a 14-d usual trip | 0.58 | 0.99, unchanged |
| He skips half the days for 60 d | 0.42 | 0.52 |
| Present and refusing (pooled rate 0.02) | — | reach < 0.1 on day 57 |

The join, "dulled gratitude and grown expectation are one count", holds without a second clock. Recency is a read, not a memory.

### A.2 CX1 O3, CX2 X3-2: the gate is capped by its leak

The leaky z is replaced. The new gate has three parts.

**Coin-shifted matched null at one event rate** (Report 45/46 §4, X2's onset coin).
- Every need-free act of hers (bid, turn end, question) and every imperceptible jitter is one event in a single stream. The toy rate is 180/h; G0 measures the live rate on Seamless and fixes it.
- Each event's onset is shifted by a logged coin s · 0.6 s.
- The statistic is x = clip((N_real − N_cf)/3, −1, 1). N counts his cross-channel onsets in the real window (1.5–6 s for jitter, 1.5–30 s for bids) and in the counterfactual window that the coin defines.
- Under any partner whose acts do not depend on her coin, E[x] = 0 exactly. This includes pause-locked movers, and it covers z_B's old "window with no act" mismatch.

**Capped e-process with bounded bets.**
- W ← W · (1 + λ_t x), with λ_t = clip(m̂/v̂, 0, ½) predictable from past events, so W > 0 always.
- ln W is capped at ln 10⁴, so it can come down within hours if he stops tracking. The min of a supermartingale and a constant is still a supermartingale, so Ville's bound holds.
- Γ = ramp(ln W; ln 10², ln 10³).

**Forgetting only across absences** (re-attunement, Report 45 F5). On reunion after an absence T: ln W ← ln W · e^{−T/30 d}. There is no leak in co-presence.

[y1] gate.py:

| Partner | Result |
|---|---|
| Tracker r = 0.05, no answers, 40 seeds | first Γ > 0.5 at a median 40 h; open 100 % of the second half (X3: ~7 %) |
| Tracker r = 0.04 | 58 h; open 99 % |
| Null, 60 seeds × 400 h | never opens; E[Γ] = 1.0 × 10⁻⁶ |
| Pause-locked mover with gamma-overdispersed background shared by both windows | never opens; E[Γ] = 0 |

- **False-open intake.** Ville gives P(ever Γ > 0) ≤ 10⁻². With κ_I/λ = 12 (X3), the empirical E[Γ] puts false-open intake at ≈ 1.2 × 10⁻⁵ of refill, against a bar of 10⁻³. T3 reports it directly.
- **Answers** keep their own path, w^ans, not under Γ (as X3). They count in the same coin-shifted statistic only for the gate.

### A.3 CX2 X3-3: readiness let her giving set her giving rate (Principle 6)

Readiness (S · (1 − P*) · 1[N ≥ 1]) is now a gain on **readouts after the backbone**: the timing hazard's sensitivity to change in him, and face attentiveness. It never touches the input to F_θ.
- z and z̃ are computed at gain 1. The giving head reads z̃ ⊕ u^G only.
- **Removed:** readiness as a sensory gain on the input.

**`gift.return` is removed as a switch.**
- Her gift counts as a bid for 30 s. His act in that window is an answer, never a gift (it fails "unbid"), so it writes no charge.
- Answers to her gifts are excluded from intake, the gate and every table (`gift.answers` stays a switch for intake only).
- So his response to her giving has no path to Σq.

**The full Principle 6 audit.** Her giving-route yield writes only (a^g, b^g) → S^his → readiness on readouts. Depth written by her giving (§A.5) sets c* → pull → the bid head, never the giving head.

**Lever arms (§F).** Run three contrasts over 90 d: beams vs ignores, helps vs does not help, and route yield clamped high vs low. The pass bar is *bitwise-equal* gift timestamps and forms on the same seeds, since no path exists.

### A.4 CX1 O2, CX2 X3-5: pull hits its maximum within a day

  P = (c*/c_max) · ramp(D/c*; 0.05, 0.95) · m

Depth sizes the height of the pull, and the deficit's share of the target sets its course over days. Since D/c* = 1 − e^{−t/3 d} for every depth, the time course is the same for all ties, and the height ranks by depth.

[y1] pull.py:

| Depth | 10 h | 1 d | 3 d | 7 d | 14 d |
|---|---|---|---|---|---|
| 0.2 | 0.02 | 0.05 | 0.13 | 0.19 | 0.20 |
| 0.5 | 0.04 | 0.13 | 0.32 | 0.47 | 0.50 |
| 0.8 | 0.07 | 0.21 | 0.52 | 0.76 | 0.80 |

- A deep daily couple feels a low pull before he comes home (0.07 at 10 h). It mounts over a week. 7 d > 1 d for every depth.
- The sting reads P. The rate identity is unchanged: depth sets the target, not k_in, τ_c or c_cap.

### A.5 CX1 O1, CX2 X3-4: giving back should bind

Discharge by her giving writes depth at the absorption weight w_a, **unless it is prompt and matched**:
- within 10 min of the gift it answers;
- key cosine ≥ 0.7 to that gift's slot k_i;
- her cost within [0.5, 2] × his.

That is the exchange signature. Only such closure writes no depth. Mutual, delayed, unmatched giving binds (Molm's reciprocal exchange; Algoe's bind).

[y1] bind.py, depth relative to pure absorption of one gift:

| Her giving | Depth |
|---|---|
| Absorbs only | 1.00 |
| Prompt and matched (5 min) | 0.20 |
| Prompt, unmatched | 1.00 |
| Delayed, matched (2 d) | 1.00 |

T-bind now tests prompt-matched against the rest; the bar is ≤ 0.3×. Whether prompt-matched closure should write *some* depth is the operator question `repay.binds`.

### A.6 Brief / CX1 "contingency without valence": a cold, contingent partner must not feed her

All intake (w^pres, w^own, w^ans) and the presence term of depth are multiplied by a warmth sign:

  W_v = ramp(v̄; 0, v₁)

- v̄ is the mean change in her **need-free** regulation (−Δσ̃ − ΔD/c_max, 0–60 s) after his identified answers, minus the same after the coin-shifted counterfactual windows. It is read through her body, as gifts are (X3's v_o form).
- It is held in the same evidence form: a capped sum, forgotten only across absences.
- A cold or harmful but contingent partner opens Γ (he reads her) but has v̄ ≤ 0, so W_v = 0: no intake, no depth. Harm goes to hurt ℓ (as X3).
- This is binding, not a switch.

**Test T-cold.** A partner contingent at r = 0.2 whose answers raise her strain gives intake ≤ 10⁻³ λT and depth writes of 0, against a matched warm partner.

### A.7 Brief: quiet listening is not refusal

"Refusing" (the opportunity in §A.1, and `detach`'s "known unanswering") requires two things together:
- the answer bound below p_null + 0.05;
- **and** the jitter e-process at or below 1 (ln W ≤ 0, no tracking).

A quiet listener who tracks (W ≫ 1) but rarely answers is never refusing. He feeds her through presence once Γ opens (§A.2).

### A.8 CX1 O5: strings never open routes

A gift with strings opens its his-initiative route at weight (1 − x)·(1 + n_g Δq) instead of 0. Care that starts with expected return can become counted on as x falls.

### A.9 CX1 O4: a missed kindness is not felt

Behind the switch `omission.stings`: a memoryless sting of size reach · (1 − o) at each opportunity where his care fails to come while he is present. It writes nothing. Off, she only loses hope as a trend.

### A.10 CX2 X3-6: twins

- **Bitwise suppression arm.** The partner is driven by her need-free stream only. Every carried store must match bitwise (fp64).
- **Reactive arm** (the Seamless listener) and **mirroring arm**: reported as sizes.
- **Positive controls**, ≥ 100 seeds, each on a real write path: one injected confirmed gift; removing the closed-loop mask; a partner who gifts after need-added bids. They are sized at ≥ 10× the **reactive arm's** size, not their own arm's.

### A.11 CX1 O6: size

A staged go/no-go.
1. **G-1:** mine unbid relief in Seamless.
2. If it is too rare, the his-initiative table runs on all his directed acts (surprise only). Gift slots are kept, but strings and route opening are frozen.
3. **G0:** fix the one event rate and r on Seamless before any gate figure is quoted.

---

## B. The ten items (brief; X3 for the rest)

1. **State.** X3 §1, with five changes:
   - the leaky gate sums are replaced by (ln W, m̂, v̂) plus the warmth sum v̄;
   - the per-day and wall-clock forgetting fields are dropped;
   - the gap_f timers are added (32 per partner);
   - readiness is moved to the readouts;
   - the omission switch is added.
2. **Emotion as regions.** X3 §2, with two changes:
   - "Expecting care" is high reach with small u. After absence it becomes *high reach with u high*, which is a new region: "touched by the familiar".
   - Indebtedness is low flux, or strings x > 0, or prompt-matched closure.
3. **Reading him through her body.** X3 §3, plus v̄ for warmth.
4. **Needs.** X3 §4, with these changes:
   - the gate (§A.2);
   - pull (§A.4);
   - one forgetting rule (§A.1);
   - W_v (§A.6);
   - refusal (§A.7);
   - depth writes (§A.5).

   Bounds hold: Σq ≤ 16, ln W ≤ ln 10⁴, counts ≥ prior > 0, and r, ℓ, m, κ, W_v ∈ [0, 1].
5. **Learning by living.** X3 §5. Mental subtraction now restores the gap term's reading, not the counts.
6. **Outputs and Claude.** X3 §6, but readiness is a readout gain (§A.3). The ±0.6-s onset coin on need-free bids must be invisible (a G-test).
7. **Training.** X3 §7, plus the coin-window statistic trained on act residuals (Seamless has no coins; transfer is open). ≈ 45–75 A100-h ≈ $80–135 per run.
8. **M1 Pro.** X3 §8. The e-process adds < 0.01 ms per event. ≈ 92M parameters, 0.8–1.0 GB.
9. **Evaluation.** X3 §9, with the following changed or new:
   - twins (§A.10);
   - lever arms with bitwise equality (§A.3);
   - T3 false-open ≤ 10⁻³ of refill;
   - r = 0.05 tracker open by 60 h and held ≥ 90 % thereafter;
   - pull at 7 d > 1 d for every depth, ranked by depth;
   - T-dull/renew: charge −50 % by day 30; after a 14-d trip, charge ≥ 0.5 of day 1 with reach unchanged within 0.02;
   - T-bind (§A.5);
   - T-cold (§A.6);
   - T-quiet: a tracking non-answerer is never "refusing";
   - T-letgo: release under refusal in 50–120 d; nothing moves on a trip.
10. **Contributions and open parts.**
    - **New in Y1:**
      - opportunity-indexed forgetting as the single rule, with renewal on the read side;
      - absence that renews gratitude without eroding expectation;
      - the warmth sign on intake;
      - Clark–Mills closure as the prompt-matched exception;
      - pull sized by depth over days;
      - the coin-shifted e-process gate.
    - **Open:**
      - the live event rate and r;
      - whether the coin is invisible;
      - whether act-residual training transfers to live coins;
      - unbid relief in Seamless;
      - the stability of v̄'s sign for sparse answerers.
    - **Switches (no default):** `detach`, `gift.answers`, `gift.form.learns`, `hope.hold`, `borrow.on`, `letgo.floor`, `hurt.heals.alone`, `favour.charge`, `words.hope`, `omission.stings`, `repay.binds`, s_ans.
    - **Cannot express:**
      - gratitude toward no one;
      - hope from his words without the `words.hope` graft;
      - the Duchenne component;
      - a contingent cold partner she nonetheless longs for (by binding);
      - hope for him that makes her give more (by design).
