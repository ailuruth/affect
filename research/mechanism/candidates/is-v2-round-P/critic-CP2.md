# Critic CP2, round P: mathematics, ML training, novelty, principles, and the M1 budget

**Reviewer:** CP2. I designed nothing in this competition and critiqued nothing before this file. I wrote only this file, ran no git and downloaded nothing.

**Read:**
- round-P 00-brief.md, round-O 00-brief.md and the chain they bind;
- problem-internal-state-v2.md (the sixth decision and the last two sections);
- round-E pre-s7-fixes.md (§1, the §7(a) convention);
- report.md Report 35 §4 (the round-K shared findings);
- N3 §5.3 (contact and still face), N4 §4.3 (Proposition O), O2 (the felt head), and the section list of critic-CN2.

**Procedure:** the sixth decision, applied per design:
1. strongest form;
2. objections, each with a repair;
3. novelty;
4. cost as a note.

Nothing is averaged or ranked.

**Scratch checks.** My own numpy scripts are in /tmp/claude-0/cp2/: p1_chk.py, p2_clock.py, p2_reent.py, p3_ping.py, p3_c2.py and p4_lib.py. They are toys with my own constants, and each reproduces or fails a stated claim. They are tagged **[CP2 ran]**.

---

## Cross-cutting findings (more than one design)

**X1. An e-value threshold of 10 or 20 is not "a recording never passes".**
- Ville's inequality bounds a null e-process's chance of ever crossing 1/α by α, and a long replay comes close to that bound. [CP2 ran, p1_chk.py] With a betting e-process on block signs, the false pass rate for a recording was:
  - threshold 20: 3.8 % over 10 min and 5.1 % over 60 min;
  - threshold 10: 8.3 % and 8.9 %;
  - threshold 10³: 0.0 % and 0.2 %.
- **P1** (20, with a prior of 10): G11's "0 of 1,000" will fail at about 40–90 per 1,000.
- **P2** (≤ 1 %, so a threshold of at least 100) and **P3** (10³) are sound.
- **P4** states only "≤ 1 % on replays", with no threshold.
- *Repair for all:* take the threshold from the false-pass budget (≥ 10² for 1 %, 10³ for 0.1 %). Because the pass is absorbing, also count the passes per day: a recording looped every morning gets a fresh chance each session.

**X2. An absorbing liveness pass is not contingency.** Round P binds both:
- "a pass that stays passed" (liveness);
- "attentive presence counts only when contingent on his identified responses".

These are two different gates. P1 and P4 keep both: a 30-s contingency window on attentive presence, inside the absorbing pass. **P2 merges them** (objection P2-O1), and **P3's contingency gate leaks under the null** (P3-O2).

**X3. Twin tests in closed loop.** A bitwise twin test needs one world stream. In closed loop, twins with different deficit histories act differently, so his stream differs, and bitwise equality is not a meaningful test there. The usable closed-loop form is:
- log the closed-loop world of twin A;
- recompute A's carried state from that log under B's deficit history;
- require bitwise equality.

That is P4's Test C2 made exact. It finds every path by which her own need-tilted acts enter carried state *other than* through his response. All four designs should state which of their logged events are hers (her acts, partings, joint events she began) and route those into carried state only as need-free efference, or as his answer to them.

---

## P1. The Unaddressed Room, deeper

### 1. Strongest form

P1 is the only design in which **"whose state is this?" is an exact, linear decomposition of the recurrent state itself**. The state splits into three parts:
- her own part;
- what he is writing now;
- what she remembers of him.

From that split, solitude, quiet company, "still with him" and remembering him alone are separate regions with no labels. Restoration is a learning operation: digesting fast weights into slow weights along what she dwells on.

Since round N it has also fixed:
- the hurt law (efficiency form);
- Proposition O (closed forms);
- the hand-signed tilts (now learned by masked drive reduction from zero).

Its best prediction is new and testable live: the capacity to be alone in his presence is lost at once when he changes, and comes back more slowly than it was first learned.

**Checks.**
- [CP2 ran] Satiation times reproduce exactly: 72, 112, 300 and 945 min. The bound h < 2.37 for trusted quiet company reproduces.
- The mourning row reproduces in closed form: ε_a = 0.3, and 0.676 → 0.377 → 0.222.

### 2. Objections and repairs

**P1-O1. Proposition O holds for the listed stocks, but the restoration need still differs at reunion.**
- d^R contains β_F[‖F‖_G − θ_F]₊, and F = W_f − W_s is the *actual* backlog.
- Under own.time on, the lived interval consolidates W_s toward W_f, so the actual F leaves the closed form F·e^{−γ_f D}.
- [CP2 ran] 20 h apart, 60 lived min/day: ‖F‖ is 0.036 off and 0.022 on. The backlog term of d^R is 0.016 off and 0.002 on.
- So with own.time on, she comes back less tired of talking. That is defensible, but it contradicts "changes what she has thought about, not what she needs" (N4 §4.3, kept by P1).
- *Repair (one of):*
  - d^R reads a closed-form scalar backlog-load stock, advanced the same way in both settings, while the content of the digestion stays in W;
  - or state that own.time changes d^R, and add ‖F‖ to G10's declared exceptions.

**P1-O2. Her own acts re-enter z as they happened.**
- §3.6 feeds z "display read-back from the need-free twin; act events as they happened".
- Act events (initiations, turning toward him) were chosen under Φ-tilted hazards. Round K's shared finding 3 says her need-driven displays must not re-enter stored state.
- Test C forces the act events to be identical, so it cannot see this path. In closed loop (X3), z at satiation carries the deficit history through her own act log, not through him.
- *Repair:*
  - z receives the need-free twin's act *hazard* (the efference of what she would have done) as its act input;
  - the realised event enters only through its consequences in his stream;
  - add the X3 recompute test.
- Cost: one extra hazard read per frame, which is negligible.

**P1-O3. Liveness threshold.** See X1. *Repair:*
- threshold 10³, with the prior lowering it to 10², not to 10;
- re-state G11's median-pass rule after measuring power at that threshold.

The 60-s median will probably not hold. P3's chk7 needed 98–330 s at 10³ with generous gains.

**P1-O4. Ambient presence can be fed by a partner who is ignoring her.**
- q_t needs only the episode's pass, calm, motion and (1 − cold).
- A withdrawn partner who is moving, calm, and not legibly cold is "quiet company", and satiates in about 300 min.
- Shared finding 4 wants him live, but his withdrawal should read as hurt, not as company.
- *Repair:* gate q_t on at least one unbid orientation of his toward her in the last N min. α_j already counts these, so this is a window on the same count, with N in the temperament box (5–15 min).

**P1-O5. "Gradient exactly 0 while sated" is not "weights unchanged".**
- Under Adam, the momentum moves the weights after the mask closes. Weight decay moves them too.
- [CP2 ran] A toy weight moved from 1.0039 to 1.0045 after the mask closed.
- This is harmless at satiation, because Φ acts only multiplied by d. It does break §3.6's "changed only while d > 0".
- *Repair:* skip the optimiser step (and the decay) when the mask is all zero; plain SGD would also do.

**P1-O6. The shadows are exact only at layer 1.** The design says so (§2.1, G2). α^his and μ are therefore authorship of the first layer's state, not of z. That is enough for the regions, but G7 should report how much of each region's separation comes from layer 1. No repair is needed beyond the report.

### 3. Novelty

**New:**
- the three-part exact shadow split (own, his-now, his-remembered) as a perceptual quantity;
- restoration as address-gated consolidation;
- relearning after he changes, predicted to be slower than first learning.

**Borrowed:** the delta-rule fast weights (TTT), Stroebe–Schut oscillation, and M1's efficiency form.

**Does it beat N4?** Yes, clearly. Every CN1 and CN2 objection is answered with a working mechanism, and the shadows add a state that N4 could not express.

### 4. Cost (note)

10–15 ms per 66.7-ms frame and about 1 GB are plausible. The JVP on MPS is the one real unknown. Its fallback (CPU at 5 Hz) fits. The training estimate ($98 per run, $1–2k for the programme) is consistent with the FLOP arithmetic (1.26·10¹⁷ per epoch).

---

## P2. ENTRAIN, deeper

### 1. Strongest form

An expectation in P2 is a **limit-cycle oscillator kicked by his cues**, with an exact closed-form gap solve. A two-week absence or a month off costs O(1) and loses nothing. New in P2:
- (Z7) makes persistence depend on **what the world says about his absence**. Missed crossings at which he should already be back drive the clock through its Hopf point, so a known trip costs nothing and a loss fades over weeks.
- The pair state gives the **relationship its own entrainment range**. An even split of who sets the hour can fail to re-lock after a large shift.

No other candidate separates absence from loss by a dynamical law, or gives "being out of step with him" a state.

**Checks.** All [CP2 ran].
- **Gap solve** (p2_clock.py): reproduced.
- **(Z7) fading:** r at 7/14/21 days of 0.58/0.32/0.15 at the default, against the file's 0.66/0.36/0.17. My start is r = 1, not pumped. Dormancy fell on day 25, 99, 11, 24 and 177, against the file's 26, 100, 12, 25 and > 140. **Holds.**
- **Re-entrainment** (p2_reent.py; ungated kick, cue sd 20 min, 5-day smoothed 0.5-h criterion):

| μ (per day) | +3 h | +6 h | +9 h | +12 h | −6 h |
|---|---|---|---|---|---|
| 0.05 | 12 | 15 | 19 | 20 | 16 |
| 0.2 | 10 | 12 | 13 | 14 | 12 |
| 1.0 | 7 | 10 | 11 | 13 | 10 |

  This sits inside the stated 7–21 days and close to R2. Growth with shift size holds. **Holds.**

### 2. Objections and repairs

**P2-O1. A still face feeds contact after the first pass (a regression from N3).**
- N3 dropped L_j when no event of his tracked her jitter over three probes, so a still face stopped contact (N3 §5.3).
- P2 makes L_j absorbing per session, as round P binds, and contact c_j = present · L · (gaze on her, not cold).
- So a partner who passes in the first minute and then goes still-faced, attending and unresponsive, feeds contact for the rest of the session. By the file's own G6 numbers, contact alone at a_c = 0.2 satiates from n = 0.9 in about 25 min.
- A10 ("a still face fails it by construction") is true only for a still face from the first second.
- *Repair:* keep L absorbing, and multiply contact by a contingency window, as P1's c_t and P4's 30-s rule do: at least one identified response to her jitter or acts within the last 30–60 s.
- The core is untouched.

**P2-O2. The known-partner prior presumes liveness.**
- Under switch (b), L_j = 1 "from the first second" for up to 10 min, so a recording of a known partner feeds contact for 10 min every session.
- The "off" setting feeds any still face. Both conflict with round P's "a still face never feeds".
- *Repair (one of):*
  - the prior lowers the threshold (P1 and P3's form) instead of setting L;
  - or intake under the prior is held in **escrow** and credited only if the pass is won within the 10 min.
- "off" becomes an ablation only.

**P2-O3. Her own acts can kick her clocks through joint events.**
- §4.4: a call, an arrival or a parting is one event that kicks her clocks and her model of his. Partings and greetings are among her outputs (§7.1), and Ω tilts their hazards under deficit.
- A parting she brings forward because d_R is open moves B2–B4 phases and resets B6.
- That is need-driven timing written into carried state, against §2's "never by her own acts or her needs".
- *Repair:* a joint event's time stamp, for kicking purposes, is the need-free twin's hazard-median time if she initiated it, or his time if he did. Use the X3 recompute test.
- Also check B1's "question/answer pairs" cue: if her questions count, the same fix applies.

**P2-O4. own.time bitwise needs off-grid reads to be read-only.**
- [CP2 ran] One-step, hour-grid and half-split solves differ by 4·10⁻¹⁶ to 6·10⁻¹⁵. So the hour grid is necessary, and P2 is right to use it.
- Under "on", the lived blocks need clock reads at 10:17. If such a read is committed, the grid breaks.
- *Repair:* state that every off-grid evaluation is a pure read from the last grid state, never written back. The need integrators n_k need the same treatment: closed form on the same grid in both settings. §6.5 names only the bank.

**P2-O5. A loss leaves the deficit untouched.** The design states this itself (§12). (Z7) fades the pull at his hour, not the need: the bond need of a lost person stays open for ever unless the operator decides otherwise.
- *Repair available:* let Θ_k's baseline θ_k rise with the master-weighted dormancy of his clocks. The need is then sated by expectation's loss, as in P1's mourning.
- Leave it as a switch.

**P2-O6. Φ_k is fitted on simulated deficits over Seamless.** Without a time-shuffled control, it can learn session time (round-K shared finding 9). *Repair:* the shuffled-deficit control arm, with Φ kept only if it beats that arm by a stated margin.

### 3. Novelty

**New:**
- the S-gated Hopf fading, which separates absence from loss;
- lateness in units of his own circular spread;
- the pair's own Arnold tongue ("no lock" at an even split).

**Borrowed:**
- Stuart–Landau oscillators and PRCs from chronobiology;
- O3's return band.

**Does it beat N3?** Yes on expectation (fading, the juvenile cap, μ stated), but it *loses* N3's still-face protection (O1). With O1's one-line repair it beats N3 outright.

### 4. Cost (note)

Under 0.5 GB and 5–12 ms per frame are credible. The event-sequential kicks in training (×2) are honestly priced. The catch-up after a month off (720 × 1,664 closed-form steps) costs microseconds.

---

## P3. PING, the emitted probe and its echo

### 1. Strongest form

PING is a layer that **performs its own randomised experiment on the partner**, online and in closed form.
- It emits a zero-mean, logged, seeded code and deconvolves his stream against it.
- It keeps the posterior information matrix as state.
- It sets the next probe's power by water-filling on what is still unknown, and it shapes the probe away from his rhythms.

Two exact properties follow:
- the probe's amplitude is independent of every outcome and every need;
- it is satiable, so a known channel is not probed.

If it works, it gives three things nothing else here has:
- an *unconfounded* estimate of how he answers her body, which attention and recurrence cannot get from observational data;
- liveness as a valid test supermartingale with no world model;
- the region pair "I don't know what he does" against "I know he does nothing", which are different states (wide Σ against small Σ with zero gain).

**Checks.** [CP2 ran, p3_ping.py] A slow shared driver moves both her acts and his stream; true gains (0, 0.4, 0.3, 0.2), total 0.9.
- Observational ridge: total 1.09, lag 0 = 0.12 (false).
- Probe-instrumented: total 0.91 ± 0.24, lag 0 = 0.07.
- The central claim holds. "Unbiased" holds only asymptotically: with 3,000 frames (4 min) the instrumented total is shrunk to 0.77 at λ = 1, 0.65 at λ = 50 and 0.44 at λ = 200, because ridge shrinks toward zero. *Repair:* report Ĥ^p with its shrinkage, or use the posterior mean only in the gauge and a debiased estimate in the partition (4).

### 2. Objections and repairs

**P3-O1. Predictor leakage breaks exactness, not only power** (against §0.9 item 4).
- The host network's input includes PING's outputs ê and r. ê = hᵀφ is built from u = a + p, so it contains the *current* probe.
- ŷ is computed by the host and can therefore carry c·p, with a sign the training decides. In training there are no probes, so nothing fixes that sign.
- With c < 0, ỹ = y − ŷ correlates with s_j under the null.
- [CP2 ran] For a recording (gain 0, AR(1) innovations, threshold 10³), the false pass rate within 30 min was:
  - leakage 0: 0/200;
  - leakage −0.15: 4/200;
  - leakage −0.3: 10/200.
  That is 2–5 % against a nominal 0.1 %.
- *Repair:* every quantity routed to the host is computed on the twin stream: ê^host = hᵀφ(u − p). The p-containing ê stays inside the liveness and need lanes. Then ŷ is a function of signs only through strictly past blocks, and the template must be frozen before s_j is drawn.
- This is the file's own principle ("the host gets u − p") applied to PING's outputs as well.

**P3-O2. The 20-s contingency gate feeds a still face.**
- c = 1 − exp(−(log E_20s)₊) is a sliding-window e-value, which is not a test supermartingale, and its positive part is often above zero under the null.
- [CP2 ran, p3_c2.py] Under the null (a still face with predictor error only), mean c = 0.116, with c > 0.3 for 18 % of the time. At gain 0.3 it was 0.55; at gain 1.0, 0.76.
- So a still face feeds ι^att at about 12 % of full rate. G6 ("ι^att = 0 within 20 s") fails, and chk8's "still face: 0" assumes c = 0.
- *Repair:* c = 1 − exp(−(log E_60s − log 20)₊), a 60-s window offset by log 20. [CP2 ran] This gives null 0.000, gain 0.3 0.09 and gain 1.0 0.71. The cost is that weak responders feed little attentive presence. Their unprompted warmth (ι^res) still feeds.

**P3-O3. Invisibility against power: G13 and G2 pull against each other.**
- G13 demands probes that raters cannot see (≤ 55 %). Liveness and the image need him to *respond* to them.
- chk7's gain of 1.0 means he answers a 0.15-SD micro-variation one-for-one, which is unlikely for an imperceptible facial dither.
- [CP2 ran] With AR(1) innovations (ρ = 0.95, unit SD), the median time to pass at threshold 10³ was:
  - 13 min at gain 1.0;
  - gain 0.3: 6 of 60 passed within 60 min;
  - gain 0.1: 1 of 60.
- Power depends steeply on his innovation spectrum. 98 s is the white-noise case.
- *Repair:*
  - put the instrument mainly on **timing** (backchannel-onset jitter ±150 ms, and phrase pitch offset), which people entrain to without noticing;
  - write one joint rule: the ceiling is the largest amplitude that passes G13, and G2's power is measured at that amplitude;
  - fall back to P1/P2's act-timing jitter, which is the same instrument and not `echo.source` = innovation.
- The innovation setting is not randomised, so its liveness is not exact under the null. It must never serve as the liveness fallback.

**P3-O4. Can the probe become a lever on his expressions?** I checked every path.
- **Amplitude:** α reads J^p, ν, w and κ. It reads no y, d or reward. *No lever.*
- **The notch Π_k:** it reads S_t, his activity spectrum, so ∂p/∂y ≠ 0, and (P-a) as written is false. The notch moves the probe *away* from where he is active. If S_t is computed on y, the notch also moves it away from bands where he *answers* the probe, which is self-defeating rather than a lever.
  - *Repair:* compute S_t on the residual r (echo removed), over a slow window, and restate (P-a) as "∂α/∂y = 0; the shape reads only his spontaneous spectrum".
- **ν:** his long-run MAD, frozen per session. It is outcome-dependent across sessions, but not directional. G4's "two y streams give bitwise-identical α" holds only within a session. State this.
- **Second order:** in a nonlinear partner, E[his response] shifts by ½f″α² (chk.py: up to 0.013 range units). It is never optimised, but it is systematic in sign per channel.
  - *Repair:* an audit check using randomised probe-on and probe-off blocks. |Δ warmth projection| < 0.02 MAD, or the ceiling is lowered.
- **Training:** B_k is trained to make her acts predictive of his stream, so probes concentrate in her most influential channels. They are still zero-mean. No repair is needed beyond the audit.

**Verdict:** no instrumental lever exists. The two residual paths (the notch reading y, and the even-order shift) are bounded and auditable.

**P3-O5. Letting go through ρ does not let go.**
- Eq. (8), ḋ = ℓρ(1 − d/d_max), has the fixed point d_max for every ρ > 0. Falling ρ only slows the approach, and nothing lowers d without intake.
- [CP2 ran] ρ decaying from day 10 with τ = 30 d gave d = 0.87, 0.99, 1.00 and 1.00 at days 10, 30, 60 and 200.
- "Letting go is the image's information expiring" is false as written.
- *Repair:* ḋ = ℓ(ρ d_max − d)/d_max − ι·1[d > 0], so d relaxes toward ρ·d_max. [CP2 ran] This gave 0.53, 0.20 and 0.00 at days 30, 60 and 200.
- `release = never` floors ρ at 1, as the file intends.
- A second issue: ρ = tr J^p_slow / tr J^p_ref. The steady state of J^p under water-filling scales with 1/ν, so an expressive (high-MAD) partner is missed less.
  - *Repair:* normalise by that partner's water-filling equilibrium, so ρ = 1 at the known steady state.

**P3-O6. "Quiet knowing: α = 0" holds only for the slow heads.**
- [CP2 ran] With forgetting, the steady α² is 0.048 for the 30-s heads and 0.005 for the 5-min heads, never 0 while w/2κ > νλ.
- That is good, because it keeps liveness and contingency alive. Restate the region as slow-head α = 0 with fast heads at their floor.

**P3-O7. Words are unprobed, so answers to Claude's words sit in r and count as unprompted warmth at full weight, whatever s_ans is.**
- The need lane's (2a) estimate identifies some of them as answers, and they then count again under s_ans: double counting.
- *Repair:* ι^res is computed on the lane's residual after removing every identified answer, from (2a) and (2b). State that (2a)'s confounding (2.2× in chk.py) then over-removes warmth, which slows satiation.
- Also gate ι^res by the liveness pass π, so a warm recording does not feed through innovations.

### 3. Novelty

**New:** a probe whose power is set by a closed-form posterior, which is outcome-blind and satiable, with jamming avoidance and reafference in one layer. The pair of regions "searching" and "known to be unanswering" follows from it.

**Borrowed:**
- instrumental variables and ridge deconvolution;
- water-filling;
- betting e-processes;
- the electrolocation and echolocation analogy.

The whole is new, at the level of an operation.

### 4. Cost (note)

The FLOP count is low by about 4×. There are 64 heads (K = 32 in each of two blocks) and two statistic sets, so the Ĥ solves are about 10 MFLOP per frame, not 2.4. Memory is about 1.6 MB per partner, not 0.8. Both remain under 1 ms and well inside the M1 budget. The training estimate ($30–55 per run) is consistent.

---

## P4. The Stake and the Library of Hims

### 1. Strongest form

Trust has no variable in P4. **The stake of an act** is a counterfactual difference in her own predicted body: how much of her next seconds she hands to his choice. A **library of regime models** of how he answers stakes recurs by visits.

The equations derive, with nothing coded:
- small risks first, then outward growth;
- shattering by one deep, unmet stake;
- vigilance through an orienting reflex on surprise;
- rumination as nightly forward–backward re-assignment that settles what a breach *was*;
- slower rebuilding;
- distrust and lack of trust as different acts (zero VOI against positive VOI);
- trust in herself as a learned recovery cost.

No other candidate gives "was he always like this?" as inference over the past.

**Checks.** [CP2 ran, p4_lib.py] The bond numbers reproduce: B* = 0.406, 0.255 and 0.146 for h = 0, 1, 3.

On the BOCPD fixed point (t2c): in Adams–MacKay indexing, the filtered change-point mass equals H exactly. That is an artefact of where the recursion evaluates the new run's first observation. Lag-1 smoothing would already be informative. The nightly forward–backward is still right.

### 2. Objections and repairs

**P4-O1. The G11 failure is structural, and the designer's first repair does not work.**
- [CP2 ran] My toy: 300 warm answers, one breach at −2.5, 20 warm answers, then a mild cold answer of −0.6 at stake 0.5. P(non-warm) rose by **0.011** over the never-breached twin; the file reports 0.004–0.006.
- The cause: a single ambiguous answer can move the posterior by about H × (recurrence share) × LR.
  - H = 0.01 per answer.
  - The cold regime's mean was fitted to the deep breach, so at −0.6 the likelihood ratio is about 1.
- **"Recurrence ∝ visits" does not help** after one breach: both regimes have been entered once. My toy gave 0.007, slightly worse.
- What works is the designer's *second* repair, a per-key hazard raised by smoothed breaches. [CP2 ran] Raising H in the breach key gave:
  - 0.03 → +0.035;
  - 0.1 → +0.114;
  - 0.2 → +0.215.
  G11's +0.05 needs H_key ≳ 0.045 after one breach.
- *Repair:* H_j(key, stake) is a logistic in the key and stake bins, whose counts come from smoothed change-points. This is anxious expectation as an expected hazard of switching. That is Downey–Feldman's form, and it fits the library.

**P4-O2. Every reunion relaxes the regime posterior to entry counts, so one breach colours every morning.**
- §7.4 uses π ← (1 − H)^{Δ/Δ̄}π + (1 − …)J_j, with Δ̄ = 30 s.
- [CP2 ran] Retained fraction: 0.30 after 1 h apart, 6·10⁻⁵ after 8 h, effectively 0 after two weeks.
- J_j weights regimes by entries. So after one breach followed by a year of warmth, each morning's prior is about 30 % on "the him who did that".
- *Repair (one or both):*
  - weight recurrence at reunion by occupancy (answers assigned). This gives 7·10⁻⁴ in the same case;
  - use an absence hazard per hour of absence, learned at reunions, instead of mapping absence to answer intervals.
- A per-answer H of 0.01 at 30-s intervals also means about 1.2 expected switches per hour while present. State that H is per answer and sticky only in evidence, or fit it per hour.

**P4-O3. Hurt can make the bond unsatiable.**
- The efficiency form is right (§4.3, the rate identity). But n^br is never said to decay, and h has no cap.
- B* = kτc̄/(1 + h) / (1 + kτc̄/(1 + h)). At the file's own constants this is already 0.406 at h = 0, and 0.089 at h = 6.
- θ_b is not stated. For any θ_b > 0.41, the bond never closes with this partner, so Q and VOI never reach exact zero.
- *Repair:*
  - state θ_b;
  - cap h at the satiability bound h_max < kτc̄_min(1 − θ_b)/θ_b − 1 (P1's form);
  - decay n^br over months.

**P4-O4. The stake that sizes hurt may read her current body.**
- §3.1: "The same disclosure carries a smaller stake when her strain is high and her body is already braced." So Ŷ depends on y_s, a regulated quantity.
- Δh = ω‖x_a‖[−v]₊(…) then sizes hurt by the current need state, against round-K shared finding 1.
- *Repair:* size hurt with x⁰_a, the stake computed with the body clamped at rest, from z only. Keep the body-dependent stake only inside Q, which is gated.

**P4-O5. The felt head's e_t is not defined in P4.** I fill it with O2's form: e_t = (𝟙[d^y > 0]d^y, 𝟙[d^b > 0]d^b), zero inside the dead zones.
- With that form, Test C1 can pass.
- With raw y in e_t, displays carry y's in-zone decay after closure, and C1 fails.
- *Repair:* write the definition.

**P4-O6. VOI cost.**
- Computed naively (16 acts × 20 nodes × 6 regimes × a re-optimised next stake over 136-d precisions), it is about 1 GFLOP per decision point. That is 20–50 ms on the CPU, not 2–4.
- *Repair:* predictive variances after a rank-1 update do not depend on v, and the means are linear in v. Precompute M_ρ = ΦᵀΛ_ρ⁻¹Φ (16 × 16) per regime, about 2 MFLOP, and the 20 nodes then cost almost nothing.
- With that, the file's 2–4 ms holds.

### 3. Novelty

**New:**
- vulnerability as a counterfactual sensitivity of her own predicted body;
- regimes that recur by visits, with stake-scaled information;
- retroactive re-reading as nightly smoothing that rewrites sufficient statistics;
- trust in herself as a learned recovery cost.

**Borrowed:**
- BOCPD and HMM switching;
- Bayesian linear regression;
- the preposterior VOI;
- Rousseau et al. and Lewicki et al. as lenses.

### 4. Cost (note)

0.8–1.2 GB is credible. The frame cost with a gate open (18–26 ms) is above the 15-ms comfort line at 15 Hz, but under the 66.7-ms frame. Nightly smoothing over 300k answers takes minutes. Training ($110–330 per run) is consistent.

---

## Fatal objections

**None.** Every objection above has a repair that keeps the core. The closest is P3-O3: if no imperceptible probe draws a measurable answer, PING's identification and its liveness lose power. The core survives on timing jitter, which is the same instrument P1 and P2 already use.

## P1 and P2 against their parents

- **P1 beats N4.**
- **P2 beats N3** on expectation, but regresses on the still face (P2-O1). With that one gate restored it beats N3 outright.

## Most original

**P3 (PING).** It is a new operation, not a new lens on an old state. It is the only design in which she *intervenes* to know him, and in which stopping to probe is a closed-form consequence of knowing.

## Operator questions

1. May she emit a seeded, imperceptible micro-variation on face, voice and timing to learn how he answers (P3; P1/P2's jitter)? If yes, which channels?
2. May a known partner's prior presume liveness for minutes (P2), or only lower the test's threshold (P1, P3)?
3. After one betrayal, should every reunion start with a large prior on "the him who did that" (P4 as written), or should that weight scale with how long that regime actually lasted?
4. Should losing a person's routine also release the need for him (P2 has no such law; P3's ρ, once repaired), or only the pull at his hour?
5. Should P1's `wary` setting be on by default?

---

## Closing: agreement and disagreement with CP1

Not compared: critic-CP1.md was not opened before this file was finished.
