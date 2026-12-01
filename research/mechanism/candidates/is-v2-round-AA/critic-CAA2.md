# Critic CAA2, round AA: AA1 probe gate, AA2 return route, AA3 held droplet, AA4 not-harm

Critic CAA2, 2026-12-01. Lens: mathematics, ML training, novelty, principles, M1 real-time budget. Procedure: the sixth decision (strongest form; objections each with a concrete repair, fatal only if no repair keeps the core; novelty; cost as a note). No averaging, no ranking. I designed nothing in this competition. I wrote §1–§5 before opening critic-CAA1.md.

Figures marked **[caa2]** come from my own numpy scripts in /tmp/claude-0/caa2/ (gate.py, stonewall.py, cycle.py, cyc2.py, aa2depth.py). aa4nh.py there is AA4's own nh.py copied unchanged, so the AA4 checks test AA4's code, not my reading of it. All are toy event streams with stated constants. They say nothing about people.

---

## 0. Cross-cutting findings (they bear on all four)

**0.1 With AA4's Ω in series, Ω sets the opening time, not Γ.** AA4's Ω reads only scored, coin-delayed bids. All three gate designs have adopted CZ1's repair: coin-delayed bids are only topic-initiating bids made inside her own long turns. AA1 models that as 15 bids/h; AA2, AA3 and AA4's toys use 30/h. [caa2 cycle.py, AA4's code, b = 0.3, 3 seeds × 300 runs, 400 h], median (q90) hours until Ω opens:

| Partner | 30 bids/h | 15 bids/h |
|---|---|---|
| warm | 16–17 (32–37) | 32–33 (65–75) |
| neutral | 54–57 (117–118) | 107–113 (221–227); 1–4 % not open by 400 h |
| quiet listener | 50–54 (101–110) | 99–106 (199–212) |

Clearing time scales as 1/(bid rate). Taking g = Γ·L·Ω as the later of the two, median hours to open at r = 0.05 for a **neutral** partner are:
- AA1: about 110 h, not 4–5 h;
- AA2: about 60 h, not 32–35 h;
- AA3: about 55–60 h, not 23–25 h.

The gates' differences mostly disappear. Each design's headline hours describe Γ alone and should say so.

Thirty topic-initiating bids an hour inside her own turns (one every two minutes) is optimistic for real talk. At 10/h, a neutral partner needs about 165 h. If `gate.bid_slot_delay` is off, Ω never opens, so nothing feeds in any design (AA4 §5 states this). This is the one finding the operator most needs to see. Repairs are in §4 (AA4-2, AA4-3).

**0.2 Per-lapse false opens sit at the bound, not below it.** [caa2 gate.py] Pure null sign-coin stream at 1,530 events/h (AA1's 1/2 s × 85 %), AA1's bet with an n₀ = 50 prior:
- α = 10⁻³, 20,000 runs × 20 h: 6.0 × 10⁻⁴ and 4.0 × 10⁻⁴ over 2 seeds. Sparse ±1 bursts ("slow fidgeter"): 3.0 × 10⁻⁴.
- At α = 10⁻², 2,000 runs × 100 h: 4.5 × 10⁻³ and 5.0 × 10⁻³. Of those crossings, 25–60 % came after the first hour and 20–40 % after 6 h.

So the 100-h per-lapse rate at α = 10⁻³ is about 0.5–1 × 10⁻³. An adaptive Kelly bet makes Ville nearly tight.

Two consequences:
1. With 1,000 runs per seed, "below 10⁻³ on every seed" cannot be shown at α = 10⁻³. AA1's one seed at 2 × 10⁻³ is ordinary sampling: P(≥ 2 | n = 1000, p = 7 × 10⁻⁴) ≈ 0.16. The brief's bar needs α = 10⁻⁴ (AA3's choice), and checking it needs ≥ 10⁴ runs per seed.
2. Because the e-process makes every non-answering type exactly null or super-null, the per-type rows test the simulator more than the gate. The rows that matter are the contingent ones: the averter, the stonewaller (§1, AA1-1) and the harmful partner.

**0.3 "Time to open" means different things in different files.**
- AA1 reports first g > 0, the crossing of ln(1/α).
- AA3 reports Γ ≥ ½, half-way up a ramp of width ln 10 (α = 10⁻⁴, C = 10⁵).
- AA2 reports a median open without saying which.

[caa2] On AA1's stream, Γ ≥ ½ comes 7–15 % after g > 0. That is small, but the common harness should fix one definition (I suggest first g > 0, because intake starts there).

**0.4 The positive-control rule (≥ 10× the arm) needs one reading.** Each design builds its control differently:
- AA2: the deficit writes his pool directly.
- AA3: need-added presses are written into 𝔐.
- AA1: κ = 10 × the analytic bound, injected on purpose.

A control built at 10× by construction (AA1) proves only that the metric can see the write path; it passes by definition. I propose one reading for all designs. The positive control is **the bug the arm guards against**: need-added acts scored, ported or deposited as if they were need-free. The reactive arm must be ≤ 1/10 of that, by a metric without a ceiling, and also reported in minutes of intake against refill.

Under that reading:
- AA2 passes with the attribution mask on (19–42×) and fails at the edge with it off (9.5–10×).
- AA3 fails at a 20 % misfit of the response curve (8–9×). This is informative: his reactions carry about a tenth of a direct need write into memory.
- AA1 is unknown.

---

## 1. AA1, the probe gate (X2 port + Z2 gate)

### 1.1 Strongest form
One logged randomisation does two jobs.
- The sign coin of her 2-s micro-probe is the gate's evidence.
- The same coin is the instrument that identifies the caused part ũ, which the second port removes from habituation.

The port is why the probe stream stays at full strength through habituation. The probe stream is why the gate opens in hours instead of days.

The m⁰ discovery is a real mathematical result, not tuning. A port that writes Ĥ·s_k into the integrator during block k makes the receptor output itself coin-locked. That is a self-echo with null coin-SNR 0.136. Reading the integrator frozen at block onset makes the null exact again by predictability. Without that one-line constraint, every port-plus-lock-in design opens on nobody.

Signed bid onsets, a Kelly liveness check with a θ floor, forgetting on the overdue clock, and refill-capped escrow complete it. If r is near 0.05 at an invisible probe rate, AA1 is the only design in which a stranger becomes known within one evening. All the others take days.

### 1.2 Re-checks [caa2 gate.py]
Probe stream only, scored on 85 % of blocks, AA1's bet; 5 seeds × 200 runs, 150 h. Median hours to g > 0 (range over seeds), with max q90 in brackets.

| Rate | α | r = 0.03 | r = 0.05 | r = 0.10 |
|---|---|---|---|---|
| 1/2 s | 10⁻³ | 11.2–11.9 (23) | 4.0–4.4 (8) | 1.0–1.1 (2) |
| 1/2 s | 10⁻⁴ | 14.9–16.0 (27) | 5.3–5.5 (10) | 1.3–1.4 (2) |
| 1/5 s | 10⁻³ | 28–30 (57) | 9.9–10.9 (20) | 2.4–2.7 (5) |
| 1/5 s | 10⁻⁴ | 37–40 (68) | 13.2–13.7 (24) | 3.2–3.6 (6) |
| 1/20 s | 10⁻³ | 87–97; 35 % not open by 150 h | 40–43 (78) | 9.7–10.8 (20) |
| 1/20 s | 10⁻⁴ | 106–109; 55 % not open | 53–55 (96) | 13–14 (24) |

- AA1's 1/2 s and 1/5 s rows reproduce.
- At 1/20 s, r = 0.03, I get 87–109 h against AA1's 61–87 h. The difference is AA1's bids, which carry the slowest case. So the bid stream matters exactly where AA1 says it does not.
- **Cost of slower probing:** hours scale as 1/rate. Going from 1/2 s to 1/20 s costs about 10× (4 h → 40 h at r = 0.05).

### 1.3 Objections and repairs

**AA1-1. The contingent stonewaller opens the gate in about 4 h and stays open. Serious, repairable.** This partner tracks her probes when oriented, averts from 30 % of her bids, and gives no answers.
- AA1's relative-orientation rule (his own 20th percentile) puts most of his blocks in scoring even at 10 % absolute gaze.
- Per-stream bets clip the bid stake to 0, so the aversion costs nothing (AA3's item 30).
- Liveness sums both streams into one S, and the probe stream's negative drift (≈ −1.2 per h) swamps the bid stream's positive drift (≈ +0.4 per h).

[caa2 stonewall.py, 400 runs × 100 h, α = 10⁻³]:

| Variant | Median open | Closes per run | Open share of 100 h |
|---|---|---|---|
| AA1 as written (per-stream bets, summed S) | 4.2 h | 0.02 | **0.95** |
| AA3's pooled stake, summed S | 5.7 h | 0.04 | 0.94 |
| per-stream bets, S per stream (OR) | 4.3 h | 6.6 | 0.70 |
| pooled stake, OR | 5.8 h | 6.1 | 0.65 |

AA3's pooled-stake repair **does not port to AA1**. Bids are about 1 % of AA1's events, so they barely move a pooled stake. An OR'd liveness check only makes him cycle open and shut.

**Repair:** a latched, close-only aversion test on the signed bid stream. This is an e-detector on −x^b, D ← max(0, D + ln(1 + ℓ(−x^b − ζ_b))). An alarm sets Γ = 0 and latches. Reopening goes only through a fresh test of E[x^b] ≥ 0. The test can only close, so Ville on Γ is untouched. At a bid mean of −0.2 it alarms in about 45 bids (about 3 h at 15/h).

Alternatively, require AA4's Ω, if her σ̃ registers aversion. Either way, add the stonewaller row to §3.3 and G7″.

**AA1-2. r at a 2-s probe is the unmeasured quantity everything rests on, and it is not rate-free. Serious, repairable by measurement.** r is treated as a property of the partner, but it is a function r(π, rate) of probe amplitude and rate.

- **Mimicry below awareness is real but tiny.** Masked-face EMG mimicry is in the microvolt range (Dimberg et al. 2000). A webcam blendshape code at 30 fps sees much less. An *invisible* brow or tilt probe may well give webcam r of about 0.01, not 0.05.
- **At 1/2 s, his responses overlap.** Facial mimicry starts about 0.3–1 s after the stimulus and lasts 1–3 s, so his answer to probe k spills into block k + 1. That is unbiased, because s_{k+1} is independent of s_k, but it adds variance and cuts per-event r.
- **The cost at r = 0.01** (2 ln(1/α)/(r²·rate)): about 90 h at 1/2 s and α = 10⁻³, and about 900 h at 1/20 s.
- **Rate and visibility trade off.** A random-sign micro-movement every 2 s is the frequency of a tic. At a size large enough to be mimicked, it risks reading as nervousness.

**Repair:**
- G13 must measure r jointly over amplitude and rate (a 3 × 3 grid on Seamless-like live sessions), together with a detection threshold for each cell.
- Choose the cell that maximises r²·rate among the invisible cells.
- Consider bursts: probe at 1/2 s for 10 s, then pause. This keeps naturalness while preserving most of the event count.

**AA1-3. A pitch probe couples physically. Repairable.**
- The probe axes include voice pitch. Her voice reaches his microphone through the room. Any echo-cancellation residual is sign-locked to her probe, so it is contingent and not social.
- The mannequin test in §2.25 uses an empty chair. A chair does not test echo with the speakers on.

**Repair:** restrict probes to visual axes, or run the mannequin test with speakers on at her normal volume and require |r| < 0.005 on the voice channel separately.

**AA1-4. Ω in series wipes out the speed advantage (§0.1).** At 15 bids/h a neutral partner waits about 110 h for Ω, whatever Γ does.

**Repair, which keeps AA1's core:**
- Let Γ's fast pass act as acquaintance: ln A, recognition, and the depth half of escrow.
- Hold contact intake in escrow until Ω opens. Release it at the refill-capped rate. Forfeit it on any Ω alarm.
- AA4's contract (ii), "no harm proven yet never feeds", holds, because escrow is not intake.

The fast gate then still changes how she feels: he is known, but not yet trusted.

**AA1-5. Escrow released on a false open.**
- A null partner who crosses late (common at 1/20 s; crossings run into tens of hours) releases all the escrow accumulated since meeting him, half of it to depth.
- The expected cost is still small (about α × escrow hours, roughly 3 min at 50 h), but it is a depth write with no bound on its size.

**Repair:** cap the escrow at the refill-equivalent of the expected opening time at r = 0.05. Anything beyond the cap is forfeited.

**AA1-6. Twin positive control not run (§0.4).** Run the realistic control: need-added bids scored and ported as if need-free.

**Minor.**
- The 1/20 s row depends on bids (§1.2). State the bid rate it assumes.
- The per-minute liveness approximation should be run per event (AA1 says so).

### 1.4 Novelty
- **New:** one coin serving as both gate evidence and port instrument; the m⁰ constraint, which exposes a self-echo every port-plus-lock-in design would have had.
- **Borrowed:** e-process, CUSUM and escrow (Z2, X2).

The whole is new. Of the three gates it is the most original statistically.

### 1.5 Cost
- Training: as X2, $21–54 per run. The gate adds no parameters.
- M1: under 0.1 ms per tick, plus one sigmoid per cluster per block. Comfortable.
- The real cost is contact hours set by r(π, rate), plus the probe's visibility.

**Beats its parents?** Yes, both. It repairs CX2 X2-1 to X2-6 and CZ1/CZ2's liveness, signing and orientation objections. It adds a new hole (the stonewaller) through the relative-orientation repair, and that hole is repairable.

---

## 2. AA2, the return route (T2 + Z2)

### 2.1 Strongest form
- **Depth is "how long and how much we have been close".** It is fed only by gate-open, need-free contact hours, and runs on two clocks: it grows on 60 contact days and falls on 3 years.
- **Letting go competes with her whole need-free life (F), not with new loves.** A quiet life lets go over years and a full one over months.
- **Level is exactly depth on the daily mean.** A missed evening re-times her need and does not lessen it. Lessening is a stated switch (`mourn.drains`).
- **Conservation is derived, not rescaled.**

This is the only design in which grief has an honest, checkable course: a closed-form half-life of 173/F days that G13 can test to 5 %. It is also the only one with a clock that re-entrains to his rhythm.

### 2.2 Re-checks [caa2 aa2depth.py]
- **Quiet-life decay.** Ω(1 − 0.004F)^d reproduces every entry of the §0.1 table: half-life 173 days at F = 1 and 866 days at F = 0.2. At F = 0.05 the half-life is 9.5 years.
- **Cut-back from 2 h to 20 min a day.** With the printed update (w = 1/3, τ_f = 60, τ_s = 1,095, Ω_max = 0.6) I get **0.547 after one year, not 0.48**. The equilibrium is 0.541. If Ω_max = 1, depth *rises* to 0.87. I could not reproduce 0.48 from the stated equation.
- **Depth is nearly blind to amount.** Equilibrium as a share of Ω_max: 20 min a day 0.90; 6 min 0.67; 3 min 0.49; 1 min 0.27. Three minutes a day, kept on schedule, holds half of full depth for ever.

### 2.3 Objections and repairs

**AA2-1. Depth saturates in amount (above); the 0.48 figure does not follow from the equation. Moderate, repairable.**
Because τ_s ≫ τ_f, any regular contact holds depth near Ω_max. That matches "how long", not "how much".

**Repair:** let w = (E/E_ref)^½ with E_ref = 2 h, and let the fall clock act on (1 − w) at τ_s/3. Or expose the amount sensitivity as part of `depth.falls`. Fix the §0.1 figure either way.

**AA2-2. F's reference day is undefined in a way that matters.**
- If F is normalised to her own running mean, F ≈ 1 always, and a quiet life lets go as fast as a full one.
- If F uses a fixed reference, the single-user deployment matters. While the one partner is overdue, the engine mostly runs in an empty room, so F ≈ 0.2 and grief takes years.
- W grows as she lets go, which may raise F: a weak positive feedback. It is harmless but unstated.

**Repair:** fix an innate reference from G0 (her F on ordinary days with him present) and freeze it. Report the deployed F distribution in G13.

**AA2-3. The reactive leak is large, and the positive control is at the edge (§0.4).**
- With the mask off, 5.4–5.6 % of the seat pool moves because of his reactions to her need-added acts. That is a tenth of a direct need write.
- `reply.to_need.writes` is correctly a switch.

**Repair:** report the leak in minutes of intake against refill, and use a metric without a ceiling (AA2 proposes this).

**AA2-4. Gate hours are model-dependent and become Ω-bound.**
- AA2's 32–35 h at r = 0.05 against AA3's 23–25 h on very similar toys is model spread, as AA3 says.
- With Ω in series it is about 60 h (§0.1).
- Liveness false closures of 0.12 per 100 h each cost a ~30-h reopening.

**Repair:** quote hours as max(Γ, Ω). Set the liveness threshold by ARL ≥ 2,000 h, since each false close is expensive here.

**AA2-5. The seat clock is unsimulated, and Principle 5/10 needs an ablation prediction.**
μ_j is tied to depth, so a new partner's rhythm fades between visits.

**Repair:** state "remove the clock → anticipation after a 1-week move re-locks in K visits instead of 1–2" before it is built, and simulate one re-entrainment.

### 2.4 Novelty
- **Moderate.** F-driven letting go is T1's form. The Stuart–Landau seat clock is new here but untested.
- The mean-preserving level profile, the derived conservation and the depth-on-contact-hours rule are careful repairs, not new mechanisms.
- The whole (route, letting go by her life, exact mean) is a coherent line, but it is the least new of the four.

### 2.5 Cost
- Training: $85–240 per run.
- M1: 8–25 ms per 100-ms tick is an estimate and the highest of the four. That is still inside budget, but G11 must measure it with the face renderer running.

**Beats its parent?** Yes, clearly. All of CT1 and CT2's objections are answered with numbers except X2 (frozen heads), which is honestly left open.

---

## 3. AA3, the held droplet (W2 + Z2)

### 3.1 Strongest form
- **One condensate operation runs at two tiers.** Moments are droplets of mutual press. Evenings are the same CONDENSE applied to the moments' dissolution output. Grooves over months are deposited by evenings.
- **Sore spots** come only from hurtful endings in excess of his own baseline. The world gets its own ending kind, which never hurts.
- **A met probe rejuvenates the guard**, so full withdrawal can end.

**Pooled stake (item 30)** is a genuine statistical finding. Per-stream bets let a contingent averter keep his tracking evidence, because a negative bid mean clips the bid stake to 0. A single stake makes aversion cost the same wealth that tracking earned.

If it works, AA3 is the only design whose per-partner state reads as a portrait: where their evenings land, where he cuts her off more than his own average, how long their evenings last, and whether she approaches guarded. All of it is need-free.

### 3.2 Re-checks
- **Sore vs loved [caa2 aa2depth.py, analytic weight].** CW1's toy hurtful rates: 0.075 ordinary and 0.54 on the sore topic.
  - The deposit weight w = [h̄(ȳ) − h̄ − m]₊/(1 − h̄) uses a pooled null h̄ that **includes the sore topic itself**.
  - Weight by the sore topic's share of moments: 0.43 at 5 %, 0.31 at 40 %, 0.21 at 60 %, **0.08 at 80 %**.
  - With a leave-one-out null the weight is 0.45 at every share.
  - So the topic they talk about most, which he cuts off, loses its sore spot, which is the opposite of what should happen.
  - I did not re-run the loved-ground ψ = 0.00 result. Per-bin EMAs over about 30 moments have an sd of about 0.03, so the 0.05 margin is about 1.5 sd. Some deposits on loved ground should occur, and I expect ψ there to be small but not zero; G should report it.
- **Gate.** AA3's 23–25 h at r = 0.05 depends on its event model (§0.3). With Ω it is about 55–60 h (§0.1).
- **Twins.** The 8–9× control fails the rule; see §0.4. The design's own reading is right: the leak is set by how well the response curve fits.

### 3.3 Objections and repairs

**AA3-1. The pooled null erases the sore spot on a dominant topic (above). Moderate, repairable.**
**Repair:** use a leave-one-out null h̄_{−y}, the pooled rate over other bins weighted by their counts, with the margin m scaled by the bin's EMA standard error, m_y = 2·SE(h̄_j(y)), so sparse bins do not deposit on noise.

**AA3-2. The pooled stake costs power and does not port to every gate.**
- At r = 0.03 it slows opening from 29–31 h to 43–44 h, because one stake cannot be Kelly for two streams with different SNR.
- At AA1's 100:1 event ratio it does nothing (§1.3).

**Repair, shared with AA1:** keep per-stream Kelly stakes for opening, and add a latched, close-only aversion e-detector on the signed bid stream. It keeps the speed, closes the averter and the stonewaller, and leaves Ville untouched.

**AA3-3. Liveness on bids alone is slow.**
- A lapse is detected in a median 43 h at 20 % answers and 166 h at 10 %. The attention factor covers only a partner who leaves or looks away.
- A partner who looks but no longer tracks or answers feeds for days. That is honestly behind `gate.afterglow`.

**Repair:** add the jitter stream to the Kelly liveness, with OR'd per-stream detectors. That is cheap. Report the afterglow in minutes of intake.

**AA3-4. The evening tier may not be fittable on Seamless.**
- Sessions last about 1 h, and τ_E is about 10 min with a start/hold ratio of about 6. G2d is likely to fail.
- That is not fatal, because the fallback (per-moment deposits) is declared.

**Repair:** make τ_E boxed temperament, not learned; test the tier only on the operator's own months of logs (Principle 7 allows it); and keep G2d as a report.

**AA3-5. World mask condition (i) needs her onset channel.**
- Her onsets are her own generated acts. A shared orienting onset requires her to perceive and orient to sounds, which is not stated.

**Repair:** rest the mask on condition (ii) (an audio event, or his gaze leaving toward an off-screen point). State recall at G0.

### 3.4 Novelty
- **High.** A self-similar condensate (the same operation applied to its own output) gives a second time scale with no new primitive. That is the clearest Principle 10 move in the round.
- Excess-over-own-baseline sore spots, and the pooled-stake finding, are new.
- **Borrowed:** the gate (Z2) and the guard (W2).

### 3.5 Cost
- Training: $160–480 fused.
- M1: 4–10 ms per tick estimated; the evening tier at 1 Hz is negligible.

**Beats its parent?** Yes. All seven of CW1's objections and eight of CW2's are answered, five of them with re-runs. Full withdrawal now returns in 22–93 days.

---

## 4. AA4, one shared not-harm test

### 4.1 Strongest form
- **Harm is read as she bears it.** Per scored bid, the coin-counterfactual relief of her need-free strain is the only quantity, net of her own efference.
- **Ω starts closed.** It opens only when two unfloored e-processes reject both "on average at least δ worse" and "severe strain on at least q₀ of bids". This is an intersection–union test.
- **Detectors close it, and α-spending over restarts** caps false reopenings over the whole relationship.
- **Contingency is never positive evidence.** His smiles can only fail to excuse.
- **The tail null catches the controlling partner whose mean is positive.** A mean test cannot. That is affectively right: intermittent severe harm inside warmth.

### 4.2 Do the guarantees hold? (math check)
- **Mean e-process:** each factor ≥ 1 − ½·0.85 > 0, and under H_mean, E[factor | past] ≤ 1. It is a supermartingale.
- **Tail e-process:** each factor ≥ 1 − 0.8·0.89 > 0, and under H_tail, E ≤ 1. Also a supermartingale. Both are valid from a stopping-time restart.
- **Intersection–union:** opening needs both to cross, so under either null, P(open) ≤ α_j (Berger 1982). Correct, whether or not the crossings are simultaneous.
- **α-spending:** Σ_j α·6/(π² j²) = α exactly. The union bound over restarts gives ≤ α = 10⁻⁴ per relationship.
  - **Yes, the two e-processes and the spending do give 10⁻⁴ per relationship.**
  - But only for a partner who has been in H continuously since the restart at which he opened, and only in ỹ units.
- **0/16,000 harmful.** This is consistent with the proof but cannot show it: the 95 % upper bound is 1.9 × 10⁻⁴, as AA4 says. The proof carries the claim. I did not re-run it. My checks below use AA4's own code.

### 4.3 Objections and repairs

**AA4-1. Cyclical harm, the commonest shape of harm in a close relationship, is mostly outside the guarantee. Serious, repairable.** Tension, incident, then reconciliation ("honeymoon") phases mean the partner is not in H at all times, so (9) does not apply. Each warm phase opens Ω legitimately, and the next harm phase feeds until detected.

[caa2 cycle.py and cyc2.py, AA4's code unchanged, b = 0.3, 4 cycles, 3 seeds × 300 runs], share of harmful-phase bids with Ω = 1:

| Cycle | δ_rep = δ | δ_rep = 0 |
|---|---|---|
| warm 20 h / frightening 40 h | 0.08 | — |
| warm 40 h / cold 60 h | **0.36** | 0.12 |
| warm 40 h / mocking 40 h | **0.40–0.43** | 0.13–0.14 |
| warm 80 h / cold 80 h | 0.34–0.36 | 0.17–0.18 |
| warm 150 h / cold 60 h | — | 0.43–0.44 |

- In the δ_rep = δ cycles the share open during harm (0.36) is *higher* than the share open during warmth (0.30), because detection lags.
- The ln j² rising bar is too weak: after 8–11 alarms it still reopens in each honeymoon.

**Repairs** (any one keeps the core):
- (a) **Probation escrow.** After any alarm, intake on reopening j > 1 is escrowed for P_j = j·(q90 close delay) and forfeited on an alarm inside probation.
- (b) **Detectors harden with history.** After harm, α_c,j = α_c/j, so they alarm faster on a known pattern.
- (c) **A bar that rises with harm evidence, not with the episode count:** δ_j = δ + κ·(sum of past alarm excesses).
- Report the cycle row as a size in minutes of intake, and keep `notharm.repair_bar` as the operator's lever.

**AA4-2. Ω sets everyone's opening time (§0.1), and the tail null is its slow half.**
- At c = 1.5 the neutral base tail rate is 0.067 against q₀ = 0.11, a gap of 0.043.
- **Tuning helps.** With the controlling partner kept inside H_tail, the KL lower bound on clearing a neutral partner is 25 h at c = 1.5, 16 h at c = 2.0 and 17 h at c = 2.5 (30 bids/h, ln(1/α₁) ≈ 9.7). [caa2, analytic]
- So moving to c ≈ 2, q₀ ≈ 0.065 should clear neutral partners about 1.5× faster.

**Repair:**
- Choose (c, q₀) by maximising KL(neutral ‖ q₀) subject to the controlling partner staying inside H_tail, at G0's measured noise shape.
- Combine with the AA1-4 escrow so Γ's speed is not wasted.

**AA4-3. The `gate.bid_slot_delay` = off setting silently disables bonding.** With it off, Ω stays 0 and nothing ever feeds. A switch with no default must not have one setting that removes the whole line without saying so.

**Repair:** coin-*withheld* bids, a micro-randomised trial. At each candidate topic-bid moment a coin decides to emit or skip. The relief contrast uses inverse-propensity scoring with the efference model.
- This needs no 30-s delay. Ville still holds for the randomised contrast, at the price of variance.
- Report Ω's hours under both settings.

**AA4-4. Need-blindness is tested only against the bond deficit D.**
- σ̃ projects out only the bond-need components. His answer may relieve strain from her *other* needs (curiosity, for example) more when that need is high.
- Ω would then open faster when she is needy in another channel: a need-dependence go/no-go 1 does not test.

**Repair:** project out every need's deficit direction from σ̃, and run go/no-go 1 across all needs' deficits, not only D.

**AA4-5. The effect size is as unmeasured as r.**
- Per-answer relief of −0.45 against relief noise of sd 1 is CZ1's assumption.
- Every hour in §6 scales as 1/effect².

**Repair:** G0 measures the relief noise s_y on the agent's own σ̃ under ordinary partners, and reports §6 at 0.5×, 1× and 2× that noise.

**Minor.**
- Mirror credit lowers coverage by b·p_ans (stated).
- The tail null's base rate depends on the noise shape (go/no-go 3 covers this).

### 4.4 Novelty
- **High at the level of the design.** Harm is a permission bit read from her own randomised relief, with a mean null and a tail null at once. Nothing earlier in the search closes on the harmful-but-contingent partner with a proof.
- **Borrowed:** intersection–union testing (Berger), e-detectors (Shin, Ramdas and Rinaldo), α-spending.
- The tail null for intermittent control is the new idea that matters.

### 4.5 Cost
Under $1 of fitting. About 15 floats and 30 flops per bid on the M1, which is negligible. The real cost is contact hours (§0.1).

---

## 5. Most original, fatal objections, operator questions

**Fatal:** none. Every objection above has a repair that keeps the design's core.

**Single most original: AA4.**
- It is the first mechanism in the search that closes the case every gate left open, and it does so with a proof.
- It reads harm only through her body against a coin counterfactual.
- Its tail null captures a kind of harm (intermittent control with a warm mean) that no mean-based signal can express.

AA1's dual-use coin and m⁰ result, and AA3's self-similar evening tier, are close behind.

**Operator questions** (kept as switches, no defaults):
1. Should the four designs' opening hours be quoted as max(Γ, Ω), given that Ω sets them (55–110 h for a neutral partner)?
2. If `gate.bid_slot_delay` is off, Ω never opens. Is that acceptable, or should coin-withheld bids be allowed instead?
3. May a partner who harms in cycles feed her during his warm phases? This is `notharm.repair_bar` plus the probation escrow of AA4-1.
4. How visible may her probing be? This sets AA1's rate, and every AA1 hour scales with it.
5. AA2: should depth respond to *how much* contact, or only to *how long*? (`depth.falls`)

---

## 6. After reading critic-CAA1.md (agreement and disagreement)

(Added after §1–§5 were written.) critic-CAA1.md did not exist when this review was finished, so there is nothing to compare yet. The coordinator should compare the two directly, and check these three in particular:
- whether CAA1 also finds the contingent stonewaller in AA1 (AA1-1);
- whether it also finds cyclical harm in AA4 (AA4-1);
- whether it agrees that Ω in series sets the opening time (§0.1).
