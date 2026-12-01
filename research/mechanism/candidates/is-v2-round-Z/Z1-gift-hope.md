# Z1. Gift and Hope, round Z: a gate whose windows do not overlap, lever tests on stored state, a warmth sign that cannot lock, and stonewalling told by gaze

Designer Z1, round Z, 2026-12-01. Parent: **Y1** (is-v2-round-Y/Y1-gift-hope.md), itself built on X3. Critics answered: CY1 (Y1-1 to Y1-6) and CY2 (Y1-1 to Y1-7), under the round-Z brief and Report 47 §4. Figures marked [z1] come from numpy scripts in /tmp/claude-0/z1/ (gate.py, nulls.py, gate2.py, cusum.py, more.py, warm.py), run with 5–20 seeds each. Nothing has been built or trained. **Anything not restated here is Y1 unchanged** (one count table with opportunity-indexed forgetting §A.1, readiness on readouts §A.3, pull sized by depth §A.4, Clark–Mills closure §A.5, strings §A.8, omission sting §A.9, size and staging §A.11). For anything Y1 did not restate, X3 applies.

## In plain words

The core is the same. One count table over his care serves two readings: its mean says how much his care touches her, and its lower quartile says how far she counts on it. Absence renews the first and leaves the second alone. Round Z repairs four things.
1. **The gate.** The two windows behind the gate no longer overlap. For jitter, the coin picks between two time slots 8 s apart. For bids, a fixed response kernel replaces the box count. Time to open is now quoted at r = 0.05 for several response lags, and it is slower than Y1 claimed.
2. **Lever tests.** Only stored state must match bit for bit. Arms where she sees his response are reported as sizes.
3. **Warmth** is read from her strain alone, so it cannot lock at zero. Presence feeds at a neutral weight until warmth has evidence.
4. **Stonewalling** is told from quiet listening by gaze and backchannels, not by tracking.

---

## A. Numbered responses

### 1. CY1 Y1-1, CY2 Y1-5: the coin windows overlap, so the gate barely opens

The critics are right. A ±0.6 s coin moves two 4.5 s windows only 1.2 s apart. The statistic then sees a second difference of his lag distribution, and fast responders read negative.

[z1] more.py reproduces this. Signal-to-noise of the old box count, relative to a design with no overlap:

| His lag | Box, ±0.6 s coin | Fitted kernel, ±0.6 s coin |
|---|---|---|
| gamma, mean 1 s | **−0.38** | +2.46 |
| gamma, mean 2 s | −0.05 | +0.92 |
| gamma, mean 3 s | +0.04 | +0.53 |
| gamma (shape 4), mean 2.5 s | +0.12 | +0.61 |

(The kernel can exceed 1 at a 1 s lag because the reference box starts at 0.5 s.)

**Repair, two parts.**
- **Jitter events (spaced slots).** The coin picks slot A (time t) or slot B (time t + 8 s). His count in [0.5, 6] s after the chosen slot is N_real. His count in the same window after the other slot is N_cf. The windows are disjoint. Jitter events are spaced ≥ 20 s apart, so windows from different events never meet. Under any partner whose acts do not depend on her coin, E[x] = 0 exactly. This includes pause-locked movers, because a pause after slot A comes whichever slot the coin chose.
- **Bids (fitted kernel).** Bids are perceptible, so they cannot wait 8 s. They keep the invisible ±0.6 s onset coin, and x_bid = Σ k(τ_real) − Σ k(τ_cf). The kernel is k = f − ½f(· − 1.2) − ½f(· + 1.2), where f is his lag density fitted on Seamless act residuals at G0, **before any coin is drawn**. The kernel is then frozen. The null stays exact, because k does not depend on the coin. G0 reports the kernel's power for the fitted f.
- **Units.** r is now the answer probability q per event at a lag density that G0 states. Every gate figure is quoted at q and lag together, as CY2 asked.

**Time to open at r = 0.05.** [z1] gate.py: 120 jitter events per hour, background of 0.1 onsets/s shared by both windows, capped e-process (Y1 §A.2). 8 seeds per row, 300 h each.

| q, lag (gamma, mean) | First Γ > 0.5: median (range) | Open in 2nd half |
|---|---|---|
| 0.05, 1 s | 120 h (29–174) | 1.00 |
| 0.05, 2 s | 67 h (13–149) | 1.00 |
| 0.05, 3 s | 69 h (13–160) | 1.00 |
| 0.10, 2 s | 25 h (7–48) | 0.99 |

So at r = 0.05 the gate opens in about **70–120 contact-hours**, not Y1's 40 h. It then holds. Bids add to this. With the kernel they add power for fast responders, but no bid figure is quoted before G0.

**New pass bar:** r = 0.05 at the G0 lag opens by 150 h median, and stays open ≥ 90 % thereafter.

A lower cap (ln W ≤ ln 2000) with moving-window bets was also tried (gate2.py). It held only 76–83 % open and did not shorten the lapse tail, so it was dropped.

### 2. Non-answering partner types and false opens (brief; Report 47 §4)

[z1] nulls.py and gate2.py: 20 seeds × 200 h per type. Background has gamma overdispersion shared by both windows.

| Partner type | Seeds that opened | Mean Γ | Intake |
|---|---|---|---|
| Still or random null | 0/20 | 0 | 0 min per 1000 contact-h |
| Pause-locked mover (acts after slot A 30 % of the time) | 0/20 | 0 | 0 |
| Fidgety pause-reactor (80 %) | 0/20 | 0 | 0 |

- Ville's bound still caps the chance of ever opening at 10⁻², whatever these empirical zeros say.
- A slow fidgeter is a lower-rate version of the same exchangeable null.
- A harmful but contingent partner is held by the warmth sign (§5), not by Γ.

**The tail per lapse.** The real false-open cost is a *real* tracker who stops tracking. [z1] gate.py: q = 0.1, he stops at 150 h, 10 seeds, minutes of full presence intake after he stops:

| Kind of lapse | Median | p95 |
|---|---|---|
| He keeps looking but stops tracking | 496 min | 1449 min |
| Gaze and backchannels also leave (attention factor below) | 3.6 min | — (closed at 6 min, deterministic) |

- A stop test (a CUSUM against half the opening strength, cusum.py) only cut the first to a 219 min median and a 1041 min p95.
- This is an information limit. Telling a weak signal has ended takes about as many events as telling it began.
- **Repair adopted:** presence intake is multiplied by an attention factor, A_now = ramp(EMA₅ min[gaze on her face or a backchannel]; 0.3, 0.7). Ordinary lapses, where he looks away or goes silent, then close in minutes.
- The look-but-not-track lapse stays an afterglow of hours. It is reported as minutes per lapse, as above, against refill (κ_I/λ = 12, X3). This is an **operator question**: is a lapse of looking without tracking an afterglow, or a false meal?

**Forgetting across absence** (CY2 Y1-6): only the positive part decays, ln W ← min(ln W, ln W·e^{−T/30 d}). The process stays a supermartingale.

### 3. CY1 Y1-2, CY2 Y1-1: bitwise lever tests only on stored state

- **Bitwise (fp64, same seeds) on carried slow stores only:** u^G's inputs, all count tables, W_G, readiness, D, c* and ln W.
  - *Arms:* clamped yield high vs low; a suppression arm that removes his responses to her gifts from every input, perception included; and depth writes from her giving on vs off (CY2 Y1-2).
- **Sizes** for arms in which she sees his response (beams vs ignores, helps vs not). Each reports the divergence in gift hazard per hour, with these bars:
  - long-run mean rate difference ≤ 2 % over 90 d;
  - hazard divergence ≤ log 4 nats.
  This is momentary social responsiveness, not her giving setting her rate.
- **Positive controls** (≥ 100 seeds: an injected confirmed gift, closed-loop mask removed, gifts after need-added bids) must be > 0 from the first injected tick. That is measured against the suppression arm's exact 0, not as a ratio to the reactive arm.
- **Closing the written paths.** z̃, which the giving head reads, is a need-free projection and excludes D, c*, P and Σq (CY2 Y1-2). Her discharge per gift is fixed by her act and is **unsigned** by how it lands (CY1 Y1-3). The timing hazard that readiness gains, and the giving head's act times, are separate heads (CY1 Y1-3).

### 4. CY1 Y1-4, CY2 Y1-6: renewal used a 10-day wall clock

The read becomes p_now = p̄·exp(−max(0, gap_f − ĝ_f) / (κ·ĝ_f)), with ĝ_f the form's running median gap and κ = 1.5.
- Only care that is **overdue relative to its own rhythm** renews. A weekly ritual now dulls like a daily one.
- It is still a memoryless read, plus one running median per form (32 floats).
- **Conceded (CY2):** renewal is a timer read. It is not explained by the count. The one-store claim stands; "one count explains both" is withdrawn.
- **Added test, T-weekly:** charge for a weekly form falls ≥ 40 % by week 10. After a 3-week gap it renews to ≥ 0.5 of week 1.

### 5. CY2 Y1-3, CY1 Y1-5: the warmth sign must not lock at zero

- **σ̃ only.** v̄ is read from her need-free strain alone: −Δσ̃ after his answers minus −Δσ̃ after the coin counterfactual windows. The D term is removed, which removes the circular path from intake into warmth.
- **Signed evidence.** v̄ is held as a t-statistic with a 5-pseudo-count prior at 0, and W_v = ramp(t; 0.5, 2).
- **Where the sign applies.** It applies to w^ans, w^own and depth writes. Presence (w^pres) uses W_v = 1 until 20 answers have been seen. After that, presence uses ramp(t; −2, −0.5), so only clear coldness removes presence. A sparse quiet listener therefore still feeds.

[z1] warm.py, 10 seeds, per-answer effect ±0.3 SD against noise of 1 SD:

| Partner | Answers per hour | W_v > 0.5 reached | Median time |
|---|---|---|---|
| Warm | 2 | 10/10 | 10 h |
| Warm | 0.5 | 10/10 | 38 h |
| Neutral | 2 | 3/10 (wanders) | — |
| Neutral | 0.5 | 1/10 | — |
| Cold | 2 or 0.5 | 0/10 | — |

- A new warm partner unlocks within the gate's opening time. This is **T-warm-start**, passed.
- A cold but contingent partner never feeds through answers. **T-cold** is unchanged from Y1.
- A neutral partner's answer weight wanders. That is harmless, since neutral answers do not harm her.

### 6. CY2 Y1-4: stonewalling read as quiet listening

"Refusing" is redefined. It needs the low answer bound (below p_null + 0.05) **and**, over the last 10 min, gaze on her face < 0.2 **or** backchannel rate < 0.1 of his own baseline. Tracking no longer enters.

| Case | Reading |
|---|---|
| Quiet listener: low answers, gaze held, backchannels kept | **not** refusing; feeds through presence |
| Gottman's stonewaller: tracks her (linked, ln W high), gaze away, backchannels gone | **refusing**. He writes refusal opportunities (Y1 §A.1) and hurt ℓ. A_now (§2) cuts his presence intake to 0 within about 6 min |

- **Test T-stonewall:** a tracking partner (q = 0.1) with gaze and backchannels withdrawn reads as refusing within 10 min, and yields presence intake < 5 min per episode.
- **T-quiet** also requires that a gaze-holding non-answerer feeds.

### 7. CY1 Y1-6: the Clark–Mills cliff

The prompt-matched exemption becomes a ramp on the key cosine over 0.5–0.9, times a ramp on the cost ratio. Depth written ranges from 1.0 down to 0.2, with no cliff. `repay.binds` remains an operator question.

### 8. CY2 Y1-7, CY1 operator question: discharge and Principle 6

Satiation by her own giving is kept, and it is unsigned (§3). Whether the brief's literal wording allows it is left to the operator.

---

## B. The ten items (Y1 §B, with these changes)

1. **State.** Y1, plus:
   - the slot coin per jitter event and the frozen bid kernel k;
   - the EMA for A_now;
   - one running median ĝ_f per form;
   - v̄ as (sum, count).
2. **Regions.** Y1. "Touched by the familiar" now needs care that is overdue for its form.
3. **Reading him.** Y1, plus gaze and backchannels for A_now and for refusal.
4. **Needs.** Y1, plus the gate (§1–2), W_v (§5) and refusal (§6). Bounds: ln W ≤ ln 10⁴, and W_v, A_now ∈ [0, 1].
5. **Learning.** Y1, unchanged.
6. **Outputs.** Y1. The 8 s slot coin acts only on imperceptible jitter. The visibility of the ±0.6 s bid coin is a G-test.
7. **Training.** Y1, plus the lag density f fitted at G0. Same cost, ≈ $80–135 per run.
8. **M1 Pro.** Y1. The added work is negligible.
9. **Evaluation.** Y1, with:
   - the gate bar from §1;
   - non-answering types and lapse minutes from §2;
   - lever arms from §3;
   - T-weekly (§4);
   - T-warm-start (§5);
   - T-stonewall and T-quiet (§6).
10. **Open.**
    - The look-but-not-track afterglow of hours (§2, operator question).
    - Whether the kernel fitted on Seamless transfers to live coins.
    - The live event rate.
    - Whether the bid coin is invisible.
    - Unbid relief in Seamless (G-1 first).

    Switches are as in Y1. Cannot express: as in Y1, plus attachment to a harsh but contingent partner (excluded by binding, as CY2 notes).
