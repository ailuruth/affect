# Critic CAB2, round AB: mathematics, ML training, novelty, principles, M1 budget

Reviewed: AB1-not-harm, AB2-probe-gate, AB3-condensate, AB4-gift-hope. I followed the sixth decision. For each design I give (1) its strongest form, (2) objections, each with a concrete repair (FATAL only if no repair keeps the core), (3) novelty, and (4) cost as a note, plus whether it beats its parent. There is no ranking and no averaging. I wrote §1–§5 before opening critic-CAB1.md.

My checks are my own numpy re-implementations in /tmp/claude-0/cab2/, run over more seeds than the designers used. They are marked **[cab2, file]**:
- omega.py: AA4/AB1 Ω with escrow, probation, and the lenient and strict settings;
- cyc.py: cycling partners, 4 seeds × 150 runs;
- series.py: Ω for a neutral partner under both constant sets, and Γ for the probe stream (per-minute Gaussian sums, adaptive bet, α = 10⁻⁴, 300 runs);
- ctrl.py: the margin of the controlling partner;
- scale.py: scaling on the opening side;
- ab2.py: AB2's D and C on an onset-level bid model, 4 seeds × 400 runs, 500 h;
- s1.py: AB4's turn-away latch, 3 seeds × 500 runs, 1,000 h;
- lever_run.py and lever3.py: AB4's return-window toy, 12–16 seeds;
- port.py: AB2's twin metric and AB3's second-order port when the response model is wrong.

The constants are toy values and the streams are synthetic, so none of these runs says anything about people. Where my bid model differs from a designer's, I say so. The differences turn out to be findings in their own right.

---

## 0. Findings that cross designs

**0.1 The "shared" not-harm test is not one test in this round.**
- AB1 is the shared part, and it keeps AA4's constants: c = 1.5, q₀ = 0.11, q_c = 0.09.
- AB3 and AB4 use CAA2's tuning: c = 2, q₀ = 0.065, q_c = 0.045.
- AB2 plugs in AB1 as written.

The neutral partner's wait for Ω, from [cab2, series.py], 3 seeds × 150 runs, 400 h (median, with q90 in brackets):

| Ω constants | 15 bids/h | 30 bids/h |
|---|---|---|
| AB1 as written (c 1.5, q₀ 0.11) | **118 h (234)**, 1.3 % not open by 400 h | 59 h (117) |
| tuned (c 2, q₀ 0.065), as AB3/AB4 | **42 h (66)** | 21 h (33) |

The same partner therefore waits 2.8× longer behind the shared part than behind the copies AB3 and AB4 made of it. Reading Ω's §6 tables together is meaningless until one constant set is fixed.

**Repair:** AB1 adopts the tuning, which is free with respect to (9) because (c, q₀) only redefine H_tail. It then states the controlling partner's margin as a size. My check [cab2, ctrl.py] gives P(v) = 0.073 against q₀ = 0.065 for "20 % of answers at −2". The variants with 15 % at −2 and 12 % at −2.5 fall just outside H_tail, yet in 400 runs of 300 h they opened only 0–0.3 % of the time, because the mean null is near as well. The margin is thin on paper and harmless in practice. Both settings belong under `notharm.tail`.

**0.2 Gate and not-harm test in series, neutral partner** [cab2, series.py]. These are medians of the per-run max(Γ, Ω), with q90 in brackets. My Γ uses probes only, with no bid evidence, so the 1/20 s rows are pessimistic at r = 0.03.

| Ω, bid rate | Probes | r = 0.03 | r = 0.05 | r = 0.10 |
|---|---|---|---|---|
| AB1 as written, 15/h (AB2's setting) | 1/2 s | 116 (229) | 116 (229) | 116 (229) |
| | 1/20 s | 181 | 118 (229) | 116 (229) |
| tuned, 15/h (AB3, AB4) | 1/2 s | 41 (67) | 41 (67) | 41 (67) |
| | 1/5 s | 51 (78) | 41 (67) | 41 (67) |
| | 1/20 s | 153 | 60 (94) | 41 (67) |
| tuned, 30/h | 1/2 s | 23 (35) | 21 (34) | 21 (34) |

Γ alone at α = 10⁻⁴ reproduces CAA2's figures:
- 1/2 s: 15.6, 5.7 and 1.4 h;
- 1/5 s: 38.9, 13.5 and 3.5 h;
- 1/20 s: 153, 55 and 13 h.

Reading:
- **At r ≥ 0.05 with probes at least every 5 s, Ω sets every design's wait.** That wait is 41 h or 116 h depending only on §0.1. For AB2, C adds nothing for a real partner, since C passes in about 9–11 h.
- **AB3's and AB4's figures agree with mine:** 41–44 h and 40–41 h.
- **AB2's "55–110 h" is right only at the top of that range for its own 15 bids/h.**

**0.3 Scaling to her absence baseline: AB1 scales the closure side only, and AB3 and AB4 also scale the opening side.**
- AB1 §4 keeps the opening tests at G0 scale so that "her bad months cannot let a harmful partner in faster".
- AB3 item 20 divides y itself by her absence sd (rolling 14 days, unclipped).
- AB4 A.5 applies s_y,t to AA4 (3), which is the clip of the opening tests.

[cab2, scale.py, tuned Ω, 15 bids/h, 2 seeds × 200 runs, 300 h] Take a cold partner (0.6; −0.45) met during a long stretch in which her σ̃ noise is ×1.6:
- unscaled, he never opens;
- scaled on the opening side, Ω opens in **4.8 %** of runs, with a median of 244 h.

A frightening partner (−0.8) still never opened. In scaled units (9) still holds, but H is then "harm relative to how bad her month is". In raw units, a 4.8 % opening rate is about 480× the stated 10⁻⁴.

**Repair:** AB1's rule becomes binding on all designs. Scale the closure detectors only, clipped to [1, 2]. AB3's "unscaled, Ω never opens in her bad month" case should then be met as AB1 meets it: the scaled detectors stop the closures, and the opening test is allowed to be slow.

**0.4 One escrow contract, three variants.**
- **AB1:** escrow never writes depth. Release is capped at ρ and at D^bond.
- **AB3:** release goes half to depth, which is AA1's rule.
- **AB4:** release goes half to provisional depth, which is converted only after probation.

AB4's variant is the only one of these compatible with a cycling partner. **Repair:** state AB1 §7's contract with AB4's provisional layer as the one allowed exception, and remove AB3's direct half-to-depth.

**0.5 The positive-control rule needs one reading, and two designs do not use it.**
- AB4 C.2 uses the "10 × analytic bound" control. CAA2 §0.4 said this kind of control passes by construction.
- AB2 reports a ratio of signed means.
- AB3 alone uses the realistic control.

See AB2-4 and AB4-5 below.

---

## 1. AB1, the not-harm test with escrow, probation, scaling, topic routing and strictness

### 1.1 Strongest form
AA4's proof is untouched, because every repair acts on the closure side or on where intake goes. The test now says three things that it could not say before:
- **A slow read costs time, not contact.** Intake accrued under "closed-unread" is held, capped, released only through Ω and only up to her deficit, and so it cannot breach satiety.
- **Her own bad month is her own.** It is read against her baseline from when he is away, on the closure side only.
- **A hard conversation about one subject is a sore spot, not a verdict on him.** The test is a "without its largest bin" rule, and it can only withhold alarms.

The remaining disagreement between the critics shrinks to one honest trade, kept as a switch: whether contact during a harm closure is kept or forfeited.

As far as I can see, this is the first time in the search that "is it safe to let him in" and "how much of him do I lose while I wait" are separated with a bound on each.

### 1.2 Re-checks
**Cycling partner** [cab2, cyc.py, my re-implementation; r is irrelevant because only Ω is modelled; 4 seeds × 150 runs]. Each entry gives the share of harmful-phase intake that reached her, with the share of warm-phase intake fed in brackets.

| Cycle (warm h / harm h × cycles) | AA4 | lenient | strict |
|---|---|---|---|
| 40 / cold 60 × 4 | 0.36–0.38 (0.28–0.31) | **0.16–0.18** (0.27–0.29) | **0.11–0.13** (0.24) |
| 40 / mocking 40 × 4 | 0.39–0.42 | 0.18–0.19 | 0.13 |
| 80 / cold 80 × 4 | 0.33–0.34 | 0.19 | 0.09–0.10 |
| 150 / cold 60 × 4 | 0.43–0.47 | **0.55–0.59** | 0.21–0.25 |
| 150 / cold 60 × 8 | 0.44–0.46 | 0.33–0.36 | 0.10–0.12 |
| **300 / cold 60 × 6** | 0.45–0.46 | **0.66–0.68** | **0.23–0.25** |

- **The fed shares reproduce AB1's within a few points.** My warm-phase shares are higher than AB1's, probably because I do not apply the D^bond cap, so release is faster.
- **Strict's "⌈W/40⌉ + 1 cycles" holds.** With 8 cycles at W = 150, feeding falls to 0.10–0.12 as P_j outgrows the honeymoon. With W = 300 and 6 cycles, P_j never outgrows it, so the bound has not yet engaged at 0.23–0.25.
- **Lenient grows worse with longer honeymoons:** 0.55–0.59 at W = 150 and **0.66–0.68 at W = 300**. Both are above AA4 with no repair at all.

**The per-relationship bound.** (9) is untouched in either setting. P(Ω ever 1 | in H since the restart) ≤ α_j by test and ≤ α in total. Escrow and probation never write ln N, ln T or j. Claim 2 of §2, which bounds the escrow release at ≤ α·E_max for a partner in H throughout, holds as well.

What lenient breaks is a different statement: harmful-phase contact reaching her once he leaves H. That is a size, not a bound, and AB1 says so.

**One unstated condition.** Under lenient, j_eff ages for P_j and δ_rep. **α_j must keep the true j.** If α_j used j_eff, the spending sum would no longer telescope to α, because small j would recur. AB1 does not say which j is used.
- **Repair (one line):** "α_j and the strict closure multiplier always use the true alarm count j; j_eff enters only P_j and δ_rep."

### 1.3 Objections and repairs

**AB1-1. Under lenient, the escrow becomes a honeymoon bonus. This is the lever the brief asked about. Serious, repairable.**
- The harm phase's own contact, escrowed while he is closed for harm, is released *because* his next warm phase outlasts probation. So his later warmth releases the contact from the harm phase, and the release lands at the end of the reconciliation.
- AB2 §4.12 and AB3 §2 both attach a felt event to escrow release: "he was there after all", or a recognition droplet.
- Combined, lenient plus a felt release means **a warm surprise arrives at the end of every honeymoon, scaled by the length of the harm phase.** That is intermittent reinforcement of the cycle, the trauma-bond shape.
- It is not a Principle 6 lever for *her* (no learner reads E or r, and AB1 §2 (ii) holds). It is a lever *for him*, and it is in the affect.

**Repair** (any one of these keeps lenient's purpose for the kind partner after a hard fortnight):
- (a) Escrow accrued while closed after harm earns only on bids whose own ỹ ≥ −δ. Contact that strained her is never kept.
- (b) Closed-after-harm escrow decays with a half-life of P_j. A honeymoon longer than probation then recovers little of a long harm phase.
- (c) No felt release event for closed-after-harm escrow, in any design. Release it silently, at no more than the live rate.

Report the 300/60 row under the chosen repair. With (a), cold harm phases leave about 35 % of bids above −δ, so I expect lenient's 0.66 to fall to roughly the level of strict.

**AB1-2. "Strain on one topic never closes Ω" is a hole that a partner can learn, and the tail detector should not carry the bin exemption. Moderate, repairable.**
- Under §5, a partner who is harsh only about one subject she raises often (AB1's own test uses 40 % of her bids) never closes an open Ω, however severe he is.
- Severity on a single topic is exactly the controlling pattern ("we don't talk about X"). The "controlling" row's close time already rises by about 60 %, with up to 6.5 % never closed.
- **Repair:** apply the "without its largest bin" rule to the mean detectors only. Keep the tail detector D^t un-exempted whenever the single bin's own severe rate exceeds q₀ with e-evidence, so that severity is not excused by being concentrated. This is AB1's own "partial mitigation, not run", made a condition instead of a heuristic.

**AB1-3. Strict hardening (α_c·min(j, 10)) weakens the false-close guarantee for kind partners after earlier alarms. Minor.**
- At j = 10 the e-detector bound falls to about 25 contact-hours between false alarms over 4 detectors. The actual rate is far better for neutral partners: my drift for the tail detector is about −0.03 per bid.
- Grieving and distressed partners sit nearer q_c, and under strict their probation then grows by 40 h per false alarm.
- **Repair:** report the grieving row under strict with j = 5 and j = 10.

**AB1-4. Every topic event is a multiplicity. Minor.** K bins × 2 per-bin detectors at α_c each gives about 12× the false topic-event rate of a single detector.
- **Repair:** α_c/K per bin. It only affects ψ, which sits behind `hurt.avoid`.

**AB1-5. Principle 10.** Ω is a statistical module, not a consequence of any one candidate's core. It is acceptable as "an explicit constraint on the core" in the sense Principle 10 allows, but AB1 should say so, as AA4 did not.

### 1.4 Novelty
- **Borrowed:** escrow (Z2, AA1, CAA1/CAA2), e-detectors, absence-baseline normalisation.
- **New:**
  - routing by the alarm's largest contributing bin (an "alarm without its largest bin" test is not something I know from sequential-testing practice);
  - separating the opening side from the closing side so that the guarantee (9) and the false-close fix stop fighting.

The core novelty is still AA4's. This is a strong repair round.

### 1.5 Cost
- About 15 + 4K + 2K + 4 ≈ 55 floats per partner for K = 6. AB1's figure of 45 omits the per-bin CUSUMs.
- About 60–80 flops per bid.
- Nothing is trained beyond e (about 10³ parameters).
- Negligible on the M1.

**Beats AA4?** Yes. The bad month (0.97 → 0 closures) and the one-topic fortnight are solved without touching (9), and strict cuts cycling feed from 0.36–0.46 to 0.09–0.25. Lenient is worse than AA4 for long honeymoons until AB1-1 is applied.

---

## 2. AB2, the probe gate with a close-only bid check, AND liveness and bid-confirmed escrow

### 2.1 Strongest form
Each stream is asked only what it can know.
- **Probes** say "he follows my body". They open Γ fast, and Γ now latches.
- **Bids** say "he answers me" through C, which a stranger must pass before any intake leaves escrow.
- **Bids also say "he turns from me"** through D, a latched alarm that can only close.
- **Liveness falls only when both streams fall.**

Signing a glance that returns as 0 is a small rule with large effects: it is what separates the shy answerer from the stonewaller. The stonewaller then gets 0 intake (2,700/2,700), and the depressed partner who still answers is kept.

AB2 also found and fixed a hidden cause: an un-latched, capped ln A is itself a probe-only liveness check. The result is a gate whose three felt states are distinct: known but not yet answered, he turns from me, and he is fading but still answers.

### 2.2 Re-checks
[cab2, ab2.py] My onset model:
- background onsets at 0.1/s with random sign in both 30-s windows;
- a 5-s kernel;
- an answer onset at 1.5 s, a head turn-away at 2 s, and a non-returning gaze-away at 3.5 s;
- x^b = clip(real − counterfactual, −1, 1);
- D and C exactly as in AB2 (1.2) and (1.3), with α_c = 0.05.

This is not AB2's kernel, which is the point of the check. 4 seeds × 400 runs, 500 h:

| Partner | D latched by 100 h / 500 h | median latch | C passed by 100 h / 500 h | median C |
|---|---|---|---|---|
| real (answers 25 %) | 0 / 0 | – | 1.00 / 1.00 | 8.9 h |
| shy answerer, AB2's parameters | 0 / 0 | – | 0.99 / 1.00 | 27 h |
| shy, more averted (answers 15 %, head 5 %, unreturned gaze 8 %) | 0 / 0 | – | **0.20 / 0.83** | **212 h** |
| answers 10 %, averts 10 % | 0 / 0.001 | – | 0.05 / 0.17 | 205 h |
| quiet, never answers, never averts | 0 / 0 | – | 0.02 / 0.025 (chance) | – |
| distracted (no answers, 12 % gaze-away) | 0.002 / 0.006 | 350 h | 0.001 | – |
| stonewaller (head turn after 30 %) | **0.59 / 0.99** | **78 h** | 0 / 0 | – |

Reading:
- **The intake guarantees hold.** The stonewaller gets 0. The shy answerer is never latched, and C passes for 99 % of AB2's shy answerers by 100 h.
- **D's latch time is very sensitive to the scoring model.** The same idea gives 30 h in AB2, 4.5 h in AB3, 14 h in AB4 (a binary turn-away contrast) and 78 h in mine.

**On the twin control.** Is 10.2× on means but 5.3× conservatively enough for the ≥ 10× rule? No, and more seeds will not fix it.
- The reactive arm's signed mean (−0.35 ± 0.81 sd) is near 0 because the divergence has both signs. A ratio to a signed mean measures cancellation, not size.
- On a magnitude metric [cab2, port.py], E|reactive| = 0.71 gives a ratio of **5.1×**, and RMS 0.88 gives **4.1×**.
- Bootstrapping 100 seeds from AB2's two distributions, the ratio of means swings between 7.7× and 12.5×, while the ratio of mean magnitudes stays at 4.2–5.2×.
- At 100 seeds, G3″ will therefore converge to about 5×, not 10×.

### 2.3 Objections and repairs

**AB2-1. The C requirement decides an operator question by construction, and it parks low-answering shy partners for a long time. Serious for coverage, repairable.**
- C demands a positive answer contrast on her bids. A partner who answers 15 % of her bids but also looks away on 8–13 % of them has E[x^b] near 0. In my model C passes for only 20 % of them by 100 h.
- A quiet co-present partner who never answers but is warm in the room never passes C at all. That decides `attn.feeds` and "may a partner who looks but does not answer feed?" as **no**, and those are listed operator questions.
- `gate.bid_confirm` has an "off" value, but "off" brings back the glance stonewaller.

**Repair:**
- (a) Under `attn.feeds` = on, let C also pass on CW1's slower co-presence e-process (the one AB3 item 6 adopts). It can only add evidence, so it is still valid.
- (b) Report a "quiet warm co-present" row under each setting.
- (c) Note that with Ω in series at 15 bids/h (§0.2: 116 h for AB1 as written), C costs a real or shy partner nothing. C bites only on these low-answer rows and when Ω ≡ 1.

**AB2-2. D's latch time depends on the onset model, so the shared part has no defined behaviour. Moderate, repairable.**
- 30 h, 4.5 h, 14 h and 78 h for "the same" stonewaller means the design fixes neither the scoring kernel nor the clip.
- **Repair:** one D for all designs. I suggest a combination:
  - **AB4's discrete contrast,** which is not diluted by background onsets: w = 1[head or body turn-away in the real slot] − 1[the same in the counterfactual slot];
  - **counted only on bids with no answer onset in the real slot,** to keep AB2's property that answers offset aversion (see AB4-1).

  Fit ℓ and ζ at G0 so that the stonewaller latches at ≤ 24 h median and a partner who answers ≥ 20 % is never latched.

**AB2-3. The afterglow of a partner who truly stops (30–36 % still open 130 h after the stop) is large. Moderate, repairable by AB2's own `hold`.**
- `hold` is offered but not simulated. Under it, the depressed partner loses only delay and the stopped partner is fed nothing after about 7 h.
- **Repair:** simulate `hold` before the next round. If it does what AB2 predicts, it dominates both AND and OR on these two rows, and `gate.live_by` could offer just {hold, AND, OR}.

**AB2-4. The twin control fails the tenfold rule on a magnitude metric (§2.2). Serious for the brief, repairable.**
The reactive divergence is path sensitivity in an adaptive bet: his answers change λ's path, and wealth depends on the path. That is a property of the metric, not of a need leak. Repair:
- (a) **Coupled bets.** In the twin pair, both twins use twin B's λ path, so the bet is common and the divergence is only the score difference.
- (b) Judge the arm on what matters downstream. Γ is latched at the pass, so ln A after the pass feeds nothing. Measure the difference in first-g time and in intake minutes, together with Ĥ (the port's lock-in), which is the real write path.
- (c) Report |Δ| or RMS, never a signed mean.

I expect (a) plus (b) to clear 10× easily, because AB2's suppression arm is bitwise.

**AB2-5. Γ latched at the pass and the overdue clock.** AB2 does not say whether AA1's forgetting by the overdue clock still applies to the latched Γ. If it does not, a partner absent for a year returns latched open, and liveness must catch it.
- **Repair:** the latch decays on the overdue clock as in AA1. Treat a decayed latch as below threshold and require a fresh test from 0 (see AB3-1 for why the start must be 0).

### 2.4 Novelty
- **New:**
  - Γ latched at the pass, and the finding that a capped ln A is itself a liveness test;
  - the three-role split of the bid stream (confirm, close, half of liveness);
  - the 3-s glance-return signing.
- **Borrowed:** e-detectors and e-processes.

The latch finding is a real result. The rest is careful engineering.

### 2.5 Cost
Two scalar updates per bid plus one CUSUM: < 0.1 ms per tick. No parameters are added. The figures ($21–54 per run) are unchanged, and the arithmetic checks:
- 2 ln(1/α)/(r²·rate) gives 90 h at r = 0.01 and 1/2 s;
- the bid CUSUM drift of 0.013 per bid gives about 530 bids, or 35 h.

**Beats AA1?** Yes. Stonewaller intake falls to 0 from an open share of 0.95. The depressed partner's closure rate falls from 100 % within 6–7 h to 2–5 % within 130 h. The voice probe is gone. The price is the afterglow and C's coverage.

---

## 3. AB3, the Condensate: shared gate in series, a reachable ache bound, and memory whose amount and texture come apart

### 3.1 Strongest form
One operation, condensation, now does something on the months scale that no other line can.

Every evening deposits volume into his keep pool, as a new droplet or on an old one. Each night the pool ripens (Lifshitz–Slyozov–Wagner kinetics, which conserve volume). Large old moments grow and small ones dissolve.

- **Amount:** the conserved volume V_j says how much he means.
- **Texture:** the count N^eff_j says how many particular moments she holds, and ā_j says how old they are.

These come apart lawfully:
- a year apart leaves V unchanged while the moments coarsen from 39 to 13;
- a varied year and a routine year give equal V but N^eff of 18 against 2.

The texture reaches Claude only as which snippets surface, so "she keeps returning to the same few stories" is a behaviour, not a number (Principle 4).

LSW comes from the curvature term of a condensate's free energy, so the texture is derived from the core rather than added to it (Principle 10). It has a fit target in data (G10, narrowing of shared references across Seamless repeat sessions) and an ablation, K_rip = 0, that predicts a specific behavioural difference (Principle 5).

### 3.2 Re-checks
- **Ache bound.** With k(α) = k_min + (k₀ − k_min)e^{−βα}, k(1) = 0.00703/h. That gives c_sat + λ/k(1) = 0.3 + 7.11 = **7.41** ✓. With the switch off, 0.3 + 0.05/0.02 = 2.8 ✓. With the switch off it reaches its bound within about a week (1/k₀ = 50 h), not "by about a month".
- **Drainage condition.**
  - k_rel = 1, μ = 0.7: 0.497 × 3 = 1.49 ≥ 0.05 × 21 − 0.3 = 0.75 ✓.
  - W1-like (0.3, 1.5): 0.20 < 0.75 ✗ ✓.

  The condition treats release as a flux per evening independent of the level of the dense ache. That is correct only if release is zero-order in D. Say so, or restate it at D = D∞.
- **LSW form.** dv_i/dt = K(R_i/R̄ − 1) sums to 0 when R̄ is the arithmetic mean over live droplets ✓. It also has the right long-time law (R̄³ ∝ t). Conservation breaks slightly when a droplet dissolves within a step. **Repair:** renormalise the step's fluxes over survivors.
- **Twin port when the response model is wrong** [cab2, port.py]. My own toy:
  - her act is a = a_f + a_n;
  - his response is f(a) + noise;
  - a second-order port is fitted on need-free windows only;
  - the control writes his response to the need-added overlay unported.

  12 seeds; ratios are control/reactive:

| His true response | min | median |
|---|---|---|
| quadratic (AB3's own toy class) | 13.9× | 62× |
| quadratic + small cubic (0.03 a³) | **8.3×** | 10.8× |
| quadratic + cubic 0.08 | 3.3× | 4.8× |
| saturating (tanh) + quadratic | 3.3× | 4.5× |

  AB3's 10.7–25× holds only when the port's model class contains his true response. That is circular in the toy. The overlay also pushes her acts outside the need-free range on which the port was fitted, so the residue is an extrapolation error.

### 3.3 Objections and repairs

**AB3-1. Forgetting the gate in absence breaks the per-lapse false-open bound at intermediate absences. Serious, repairable.**
- ln A ← ln A·2^{−τ/τ_A} starts the reopening test at a positive wealth A₀. By Ville, P(a null partner crosses) ≤ α·A₀, not α.
- With α = 10⁻⁴ and the cap at 20.7:
  - after 2τ_A (two overdue weeks), ln A₀ = 5.2, so the bound is **e^{−4.0} ≈ 1.8 × 10⁻²**;
  - after 3τ_A, it is 1.3 × 10⁻³;
  - after 4τ_A, it is 3.6 × 10⁻⁴.
- So a partner who has changed (stopped tracking, or someone else on his account) reopens with up to 180× the stated rate.
- **Repair:** if the decayed ln A is ≥ ln(1/α), keep it, so that one overdue week still leaves him known, as AB3 wants. If it falls below, **restart at 0.**
- The same applies to AB2's latch (AB2-5).

**AB3-2. Opening-side scaling (item 20) lets a cold partner in during her long bad stretch (§0.3: 4.8 % in 300 h against 0). Serious, repairable.**
- **Repair:** adopt AB1 §4 as written: closure side only, clipped to [1, 2].

**AB3-3. Escrow sends half to depth, and escrow is defined only "while Γ > 0 and Ω = 0". Moderate, repairable.**
- **Depth.** Releasing escrow straight to depth breaks AB1's contract that escrow never writes depth.
  - **Repair:** AB4's provisional depth, or AB1's "count against E_max and say so".
- **Escrow on reunion.** On reunion Γ = 0 and Ω = 1, so by AB3's own definition nothing is escrowed during re-attunement. Yet §1.1 says re-attunement is when "escrow fills".
  - **Repair:** define accrual as the would-be intake whenever Ω has ever opened and Γ is re-attuning.
- **The ache during re-attunement.** The text says the ache's release flux is high while counted contact is 0. If the want is not relieved by escrowed contact, release should be low.
  - **Repair:** pick one. The ache table (one more evening with 2.5 h in escrow) implies "low".

**AB3-4. The second-order port is at the edge even in the best case. Moderate, repairable.**
- **Repair:**
  - (a) Fit the port as a monotone spline or a small Gaussian process on coin instruments.
  - (b) Clamp the overlay's range to the support of the need-free fit, and write nothing from acts outside it. That removes the extrapolation residue at its source.
  - (c) Keep G4's tenfold bar on Seamless reactions, with the cubic-misfit row above as the stress case.

**AB3-5. Ripening ignores retrieval. Minor.**
- Under LSW the rich get richer by size alone. Human memory over months is shaped by rehearsal, and here snippet draws do not feed back.
- **Repair:** let a droplet that surfaces in a snippet gain a small supersaturation bonus. This is still volume-conserving if the bonus is drawn from the pool's mean. An ablation separates the two.

### 3.4 Novelty
- **The highest of the round.** Ostwald ripening as the law by which a relationship's memory coarsens during absence is, as far as I know, new in affective computing and memory modelling. It yields a two-number readout (amount against texture) that a scalar depth cannot produce, with an ablation and a data test.
- **Borrowed:** LSW kinetics (physics), the shared gate and Ω (AA1, AA4), escrow.
- **What this round added to W1's operation:** the months-scale texture, the reachable ache bound with two drainage constraints, and a gate that forgets on the overdue clock.

### 3.5 Cost
- About 73k numbers.
- Ripening runs nightly, at O(N) per pool.
- About 4–10 ms per tick on the M1.
- Training costs $165–490 fused, plus about $5 for the K_rip fit.

The cost is unchanged from W1 and it fits.

**Beats W1?** Yes, on CW1 and CW2's objections:
- the matched null on answers;
- the reachable bound;
- the suppression arm;
- forgetting.

But AB3 drifts from the shared parts (§0.3, §0.4, AB3-1), and those drifts need fixing.

---

## 4. AB4, Gift and Hope: gate and harm test in series, held gratitude, provisional depth, and a return window

### 4.1 Strongest form
- **One count table over his care, read two ways:**
  - its mean is how much a new act of his touches her (gratitude);
  - its lower quartile is how far she counts on his coming of his own accord (hope).
- **Routine turns the first into the second, and care that comes late against its own rhythm renews it.** The innate prior and the 90-opportunity horizon make that happen over months, not days. Resumed care brings hope back over about 3 weeks.
- **Gift charge is held, not lost, while he is unread.** A gift from someone not yet trusted is noticed but not taken in.
- **Love-bombing is undone.** The depth his early gifts wrote stays provisional and is forfeited in 99.5–100 % of turns.
- **AB4 found a Principle 6 lever no earlier design saw:** his delayed return of her gift charges her, and the charge raises her giving (+158 %). It closes that lever with a 96-h return window.

No other line separates being moved by care from counting on care, and none treats reciprocity as its own channel.

### 4.2 Re-checks
**The lever** [cab2, lever_run.py, my own toy with hazard h₀ + kQ, 72-h absorption, unsigned discharge, his base gift rate 1/48 h, Exp(24 h) return delays; 16 seeds, 360 d]:

| Arm | rate at ρ 0 → 0.8 | change | share of his *unprompted* gifts that write charge (ρ = 0) |
|---|---|---|---|
| no window (control) | 0.61 → 1.69 | **+177 %** | 1.00 |
| 96-h window | 0.34 → 0.35 | +0.8 % ± 2.6 % | **0.21** |
| 96 h, return delay mean 48 h | 0.34 → 0.35 | +2.2 % | 0.21 |
| 96 h, return delay mean 72 h | 0.34 → 0.35 | +3.1 % | 0.21 |
| 48-h window | 0.41 → 0.43 | +3.5 % | 0.42 |
| 96 h, one return per gift of hers | 0.41 → 0.55 | +36 % | 0.41 |
| **oracle intensity discount** (each of his gifts charges base/(base + true return intensity)) | 0.60 → 0.61 | **+1.5 % ± 1.7 %** | **1.00** |

Reading:
- **AB4's figures reproduce.** The arm moves +0.8–1.3 %, the control +158–177 %, and the ratio is ≥ 40× even against the arm's upper bound. **The lever test passes as stated.**
- **But at her own giving rate, the window marks 79 % of his genuinely unbid care as "return".** Her gift rate is 0.34/day, so P(no gift of hers in the last 96 h) = e^{−0.34×4} ≈ 0.26.
- **The window's success comes mostly from removing gratitude, not from catching returns.** Returns whose delay goes past T_ret leak only a few per cent even at a mean delay of 72 h (26 % escape the window), because the loop gain has already been cut.
- **An intensity discount with the true return intensity closes the lever just as well while charging all unprompted care.**

**Stonewaller latch (S1)** [cab2, s1.py, 3 seeds × 500 runs, 1,000 h, a 5 % background turn-away in both slots]:

| Partner | latched by 100 h | by 1,000 h | median |
|---|---|---|---|
| stonewaller (30 %) | 1.00 | 1.00 | 15 h ✓ (AB4: 14 h) |
| shy, 8 % head turn | 0 | 0 | – ✓ |
| **warm restless: answers 30 %, turns away 15 %** | 0.37 | **1.00** | 120 h |
| **warm restless: answers 30 %, turns away 20 %** | 1.00 | 1.00 | 37 h |
| **answers 40 %, turns away 25 %** | 1.00 | 1.00 | 22 h |

**Probation and escrow.**
- P₁ = 150 contact-h, and the love-bomber's close times (18–36 h median, q90 ≤ 70 h) fit inside it ✓.
- P_j = j·150 h, with intake on reopening escrowed during P_j. A.6, however, caps E_j at about 40–55 h of refill-equivalent.

### 4.3 Objections and repairs

**AB4-1. The stonewaller latch ignores answers, so it latches warm, restless partners. Serious, repairable.**
- (S1) counts only turn-aways. A partner who answers 30–40 % of her bids but turns his head after 1 in 5 of them (a parent watching a child, someone on a call) is latched in 22–37 h and loses everything, including escrow.
- Reopening needs a fresh test of E[x^b] ≥ 0. He would pass it, and then be latched again.
- **Repair:** count a turn-away only on bids with no answer onset in the real slot, matching the counterfactual slot the same way. Or use AB2's net x^b with AB4's discrete contrast (AB2-2). This is one line.

**AB4-2. The 96-h window works by switching off gratitude for most of his care. Serious, repairable.**
- At her rate, 79 % of his unprompted care writes no charge. Her gift rate drops by 43 % at ρ = 0, so the repair changes her ordinary behaviour with a partner who never returns anything.
- The cannot-express list understates this: it is not only "a reciprocal friendship" but **any partner of a generous agent**.
- **Repair:** an intensity discount estimated by a coin.
  - (a) Her giving head already has a need-free hazard. On a share of her would-be gift moments (say 1 in 4), a logged coin defers the gift by T_ret.
  - (b) His gift intensity after given moments, set against deferred ones, estimates the return intensity λ_ret(Δt) unbiasedly, whatever his base rate.
  - (c) Each of his gifts writes charge × base/(base + UCB(λ_ret)), using an upper confidence bound so that any error under-charges.

  With the true intensity [cab2, lever3.py], the lever is +1.5 % and unprompted care is charged in full. The estimated version needs a run with the coin's variance before it can be adopted. Until then, keep the window as the fallback under `gift.returns_charge` = off.

**AB4-3. Probation and the escrow cap contradict each other. Serious, repairable.**
- Intake on reopening is escrowed for P_j = j·150 h, but E_j is capped at about 55 h. After one false close of a kind partner, P₂ = 300 h, so about **245 contact-hours of intake are forfeited at the cap**.
- That is five months at 2 h a day. AB1 shows that such a false close happens in 80 % of every-topic hard fortnights.
- AB1's strict P₂ is 40 h, so AB4 is 7.5× stricter than the strict setting of the shared part.
- **Repair:**
  - (a) During probation, intake is live and only depth is provisional, since provisional depth is what defeats the love-bomber.
  - (b) Or take P_j for intake from AB1 under `notharm.strict`, and keep j·P₁ for depth alone.

**AB4-4. Opening-side scaling (A.5 applies s_y,t to AA4 (3)).** As AB3-2 and §0.3, with the same repair: scale the closure side only.

**AB4-5. The twin control is the "10 × analytic bound" kind. Moderate, repairable.**
- 77× against a control constructed at 10× proves only that the metric sees the write path (CAA2 §0.4).
- **Repair:** run the realistic control (need-added bids scored and ported as if they were need-free) on the same |Δ| metric. Also report the reactive arm's ln A residue in the minutes it shifts first-g time.

**AB4-6. Arithmetic I cannot reproduce. Minor.**
- A.8 gives the afterglow under AND as ln 100 / (15·θ²/2v) ≈ 300 h at bid SNR 0.087. That expression gives 4.6 / (15 × 0.0038) ≈ **81 h**, or 122 h at ln 10³.
- **Repair:** recompute, or state the floor on m*^b that makes it 300 h.

### 4.4 Novelty
- **New this round:**
  - the delayed-return lever, which is a genuine finding that applies to any design where his acts charge her giving;
  - provisional depth with probation, the cleanest answer to love-bombing in the search;
  - gratitude held while he is unread.
- **Borrowed:** the core (one table read two ways, from Y1), the shared gate and Ω.

### 4.5 Cost
- About 100 floats per partner and < 10⁴ flops per second.
- $80–135 per run.
- Negligible on the M1.

**Beats Z1?** Yes:
- 10⁻² becomes 10⁻⁴ (8 × 10⁻⁵ pooled);
- the harmful rows go from absent to 0 of 6,000;
- the windows are disjoint;
- dulling now takes months;
- a lever was found and closed.

AB4-1 to AB4-3 are new costs introduced by this round's repairs. Each has a one-line fix.

---

## 5. Most original, fatal objections, operator questions

**Fatal:** none. Every objection above has a repair that keeps the core. The most consequential are:
- §0.1, one constant set for Ω;
- §0.3, scaling on the closure side only;
- AB1-1, no honeymoon bonus;
- AB3-1, restart at 0 below threshold;
- AB4-1, latch only unanswered turn-aways;
- AB4-3, probation against the cap;
- AB2-4 and AB4-5, magnitude metrics and realistic controls.

**Single most original: AB3, the Condensate.** Ripening gives the bond a lawful two-part memory, how much he means against how many moments she holds. It comes from the core's own free energy, reaches Claude only as which stories surface, and has a data test (G10) and a sharp ablation. Nothing else in the search can express "he means as much; I can't hold the small things any more" or "we have one thing together".

AB4's return-window finding and AB1's routing by the largest bin are close behind.

**Operator questions** (switches, no defaults):
1. `notharm.strict`, now with the honeymoon bonus: may contact from his harm phase reach her once he is warm again?
2. Should Ω's opening test ever be scaled by her own bad stretch? I recommend not.
3. `attn.feeds` / `gate.bid_confirm`: may a quiet, warm, co-present partner who rarely answers feed?
4. `gift.returns_charge`: should his returns of her kindness move her at all, and at what cost to his unprompted care?
5. One constant set for (c, q₀) in the shared test.
6. `gate.live_by`, once `hold` has been simulated.

---

## 6. After reading critic-CAB1.md (agreement and disagreement)

(Added after §0–§5 were written.)

critic-CAB1.md did not exist when this review was finished, so there is nothing to compare. The coordinator should compare the two directly, in particular on four points:
- whether CAB1 also finds the honeymoon bonus under lenient (AB1-1);
- whether it finds the warm, restless partner latched by AB4's (S1) (AB4-1);
- whether it finds the 79 % of unprompted care that AB4's return window leaves uncharged (AB4-2);
- whether it agrees that AB3's months-scale texture is affectively right, or would rather tie ripening to retrieval (AB3-5).
