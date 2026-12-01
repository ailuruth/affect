# Critic CS2, round S: mathematics, ML training, novelty, principles, M1 budget

Critic CS2, 2026-12-01. I designed nothing in round S and wrote these four reviews before opening critic-CS1.md.

**Procedure.** The sixth decision's procedure: for each design, (1) strongest form, (2) objections each with a concrete repair (FATAL only if no repair keeps the core), (3) novelty, (4) cost as a note. Nothing is averaged or ranked.

**Binding chain read:** round-S 00-brief; the R/Q/P briefs; problem-internal-state-v2 (sixth decision and the last two sections); brief.md Principles; the round-A REPLACEMENT PROCEDURE; pre-s7-fixes with addendum; the shared findings in candidates.md and in §4 of Reports 35–40; P3, P4, CP1 and CP2.

**My checks.** Scripts are numpy toys in /tmp/claude-0/cs2/, tagged **[CS2 ran]**: s1_live.py, s1_alarm.py, gates.py, s2_lib.py, s2_b.py, s3_tutor.py, s4_leak.py. The constants are mine where a design leaves them open, and each result says which reading it uses. The designers' own scripts are not in this container, so nothing here re-executes their code. Each result is my own re-derivation.

---

## Cross-cutting findings (apply to more than one design)

**X1. No design has a closed-loop twin arm with a reactive partner, or a positive control in the twin harness.**
- This is binding from round R (CR2 X1, X3) and round Q (CQ2: "report the closed-loop size").
- All four run either a fixed-world twin (S3 G5: "his streams fixed") or CP2's log-and-recompute (S1 G5, S2 C2, S4 G4). Log-and-recompute holds by construction for any state that reads only logged streams and need-free efference. It cannot see the path in which **he answers her realised, need-tilted act** and a stored model of him then learns that answer.
- Every design has such a path:
  - S1: the observational residual feeds the alarm (9), which resets J^p.
  - S2: the library's bin occupancy and its unbid windows.
  - S3: T^him templates, his day and K^ans.
  - S4: E_him is an EMA of Â_him,her, and the TTT fast weights predict his stream.
- **Repair (all four):**
  1. Add the CR2 arm: a scripted reactive partner who answers what he sees, twins with different deficit histories, both sated now. Report the divergence of each stored tensor in absolute units, beside a positive control: the same harness with her realised acts fed into stored state.
  2. Where the path is a model of him, write it from windows that have no **overlay-changed act** in the previous 30 s. The difference between her realised and her need-free act is known exactly at every frame, so this mask is computable. It turns a first-order leak into a sample-selection effect, which is unbiased though not bitwise.
  3. State the remaining size, as CQ2 asks.

**X2. "Look and move, never answer" is not a still face, and three designs feed him.** This is binding from round R (CR2: "a still face includes an attentive, moving non-answerer").
- S3's contingency (c = 1 if at least one identified response in 45 s, ramping off to 75 s) and S4's cont_t (one identified answer in 30 s) open on a single per-act identification.
- **[CS2 ran, gates.py]** Setup: she makes a jittered act every 4 s; he moves or glances every 2 s with no dependence on her; an act counts as "identified" if a response falls in 1.5–30 s and passes a per-act test with false-positive rate α.

  | α | S4 cont_t mean | S3 c mean |
  |---|---|---|
  | 0.01 | 0.09 | 0.15 |
  | 0.05 | 0.29 | 0.50 |
  | 0.10 | 0.56 | 0.73 |
  | 1 (timing window only) | ≈ 1 | ≈ 1 |

  So a partner who never answers keeps the gate open between a tenth and three quarters of the time, and his engaged activity (u_t in S3, contact_t in S4) feeds at that fraction.
- S2's c^self has no contingency factor at all (see S2-O2).
- S1's evidence-window gate is right. **[CS2 ran]** S1's c_j over 120 s with a log 20 offset has null mean 1.3·10⁻⁵. But S1's ι^res bypasses it (see S1-O1).
- **Repair (S2, S3, S4):** use S1's eq. (15) form, an e-value over a sliding window with an offset, for every contingency factor, and multiply every non-answer intake term by it.

**X3. The look-and-move partner should be in every design's still-face check.** Add to S1 G6, S2 G15, S3 G7 and S4 G9: "30 min of attentive, active, never-answering partner after a pass: long-run intake ≤ 10⁻³ of full rate."

---

## S1. PING, deeper

### 1. Strongest form

- **The core.** Her curiosity about him is a homeostatic need with an exact zero. The deficit e = Σ_i ½ log(σ²_i w / 2κν)₊ is, term for term, the Gaussian **rate-distortion function under reverse water-filling**, at distortion level 2κν/w. "Satiated" and "not probing" are therefore one statement (Proposition E): the probe stops exactly when what remains unknown is not worth its cost.
  - **[CS2 checked]** (6) and (8) share their threshold, so Proposition E holds.
- **What it adds beyond P3:**
  1. A change in him re-opens the question through a sign-blind CUSUM.
  2. One visible act of curiosity, which is itself a randomised instrument.
  3. A proof, path by path, that the probe is never a lever on his expressions:
     - first order: zero by fair coins;
     - outcome direction: every input to α is even in his innovations;
     - no learned lever and no need input;
     - second order: bounded by ½ sup|f″|(H c_ch)² and audited live (G15).
- **What it makes possible that nothing else here does:**
  - an agent that *finds out* who he is by acting on him, and stops when it knows;
  - "knowing him" and "being deep with him" as two different numbers on two clocks;
  - a published-style guarantee that the curiosity cannot turn into flattery.
- Where the design leaves gaps, I fill them in its favour:
  - the alarm applies to all head time constants;
  - ν̄ is fixed from the previous day's baseline.

### 2. Objections with repairs

**S1-O1. ι^res rectifies a zero-mean residual, so noise feeds the bond, including from a look-and-move non-answerer. (Serious; repairable.)**
- ι^res = [ω·e(r^lane)]₊ κ_ι is applied per frame, and §4.4 says unprompted warmth is "not gated by c, only by π^feed".
- **[CS2 ran]** The per-frame positive part of a zero-mean unit residual has mean 0.399 SD. A partner whose warmth residual is pure noise (moving, glancing, talking to someone else) therefore feeds at about 0.4 σ_ω κ_ι. That is the same order as the calm partner whose rate set the presence-gain floor (0.007/min, §4.3).
- The same holds weakly for a still face in a noisy sensor.
- **Repair:**
  1. Rectify after averaging. A 60-s window mean of r, then [·]₊, gives 0.014. A ramp above 3 standard errors of the window mean gives 2·10⁻⁵ **[CS2 ran]**.
  2. Multiply ι^res by c_j a_j, or by a slower (5-min) contingency e-value.
  3. Re-derive the presence-gain floor on the windowed form.
- The core is untouched.

**S1-O2. The alarm reads his responses to her need-added acts. (Moderate; repairable.)** The observational head predicts from the twin stream (u − p − overlays). His answers to overlay-driven bids are therefore unexplained residual energy, which drives the CUSUM, which multiplies J^p by ϱ = 0.05. That is a closed-loop path from deficit history into stored J^p, and into ρ_j and the bond level D ρ d_max.
- **[CS2 ran, s1_alarm.py]** At S1's constants (κ_c 0.25, H_c 8), alarms in 2 h, never-needy twin against needy twin:

  | Need-added bids | His answer | Never-needy twin | Needy twin |
  |---|---|---|---|
  | 1 to 3 per min | ≤ 1.5 SD | 0 | 0–1 |
  | 3 per min | 2 SD | 0 | 7–18 |
  | 6 per min | 2 SD | 0 | 73–93 |

  The path is real and has a threshold. "Need-free: reads no d" is true only of the inputs, not of the world.
- **Repair:**
  1. Exclude from z_b every block within 30 s of an overlay-changed act (X1's mask).
  2. Report the closed-loop size (X1).
  3. Let the "searching" region still fire on his own changes.

**S1-O3. An alarm crashes ρ, so a change in him lowers how much she will miss him. (Moderate; repairable.)**
- ρ_j = tr J^p_slow / tr J^p_eq. If the 2-week head's J^p is reset by ϱ = 0.05, ρ drops to about 0.05 at once, and the bond's target D ρ d_max falls by about 95 % until probing refills it.
- If he leaves that evening, ρ then decays from the crashed value. She misses a partner who changed (warmer or colder: the alarm is sign-blind) far less than one who did not. That breaks the round-S binding ("level by depth, not by expectation or knowledge").
- **Repair:**
  1. Read ρ from a reset-free accumulator: the same J^p update without the ϱ step, kept only for (12).
  2. Or define ρ from the observational J, which the alarm does not touch.
  3. Apply the alarm to fast heads only, and let the slow head re-open through e alone.

**S1-O4. Weak liveness is a bet-sizing and whitening problem, and escrow forfeiture makes it costly. (Moderate; repairable.)**
- **[CS2 ran, s1_live.py]** Setup: 60 sessions of 60 min, probe 0.15 SD, AR(0.95) stream, fixed λ = 0.25, scale matched to the block SD.

  | Stream | Gain 1.0 | Gain 0.3 |
  |---|---|---|
  | AR(0.95), unwhitened | 60/60 pass, median 14 min | 5/60 pass |
  | perfectly whitened | median 2.2 min | median 10.6 min |
  | null (no response) | 0/60 | 0/60 |

  So S1's 9/60 comes mostly from the betting scale. But a *reserved* partner (gain 0.3) on an unwhitened stream almost never passes.
- Because escrow is forfeited at an unpassed session end, a reserved, known partner may never feed. His bond then never satiates, which is the CM1 failure.
- **Repair:**
  1. Bet adaptively (aGRAPA or ONS betting fraction) on the whitened residual.
  2. Run one e-process per *day*, continuing across sessions, with threshold 10³. Ville's inequality holds under optional continuation, so the k·10³ union bound can be dropped. This is stronger *and* more powerful.
  3. Carry escrow across the day's sessions, forfeiting it only on positive evidence of a recording.
  4. Make G2's go rule include gain 0.3: median < 15 min.

**S1-O5. Two exact-zero claims hold only if her read-back is need-free. (Minor; repairable.)** "Her rendered read-back f through the twin stream with every overlay subtracted" is linear subtraction. The renderer and TTS are nonlinear, so f(c + overlay) − overlay ≠ f(c).
- **Repair:** render the need-free command c⁰ offline through the plant model g (which S1 already has), and use g(c⁰) as the read-back that enters carried state.

**S1-O6. `words.probe` is attenuated by exactly the turns where the need matters. (Note.)** This is stated in §0.11. It is fine, but G10 should report the words head's precision separately at satiation and under need.

**Every gate under a plain daily routine:**
- The probe, both presence gates, escrow, the images, the curiosity act and D_j all train daily.
- The alarm trains only on changes, but its form is innate and G16 tests it on spliced Seamless. That is acceptable.
- `release` trains on nothing, which is stated.

**No-steering proof (§0.7):**
- L1–L4 are correct as stated.
- L2's "every input is even in his innovations" holds only if ν̄ and the notch spectrum are computed from past residual *energy* only, which (9) and (7′) do.
- L5's bound is right, and my reading of the c6 numbers (+0.0072 against a bound of 0.0087) is consistent with it.
- One gap: L6's visible questioning act has nonzero mean, and its answers count as bond intake (ι^ans over "question").
  - Curiosity is need-free, so this is not a lever. But it is a route by which *an ignorant agent feeds faster*: a stale partner is asked more questions, and gets more counted answers.
  - **Repair:** exclude answers to the curiosity act from ι^ans (they still feed e), or state it as a property.

**Beats its parent?** Yes, clearly. It repairs P3's letting-go fixed point, the 20-s gate, the predictor leak, ρ normalisation and the threshold, and it adds three real mechanisms (the curiosity need, the alarm, the proof). The objections above are new defects of the additions, not regressions.

### 3. Novelty

- **Borrowed:**
  - active sensing and reafference;
  - water-filling and reverse water-filling (Shannon; the Kolmogorov rate-distortion form);
  - CUSUM (Page);
  - e-processes and Ville's inequality;
  - Bayesian experimental design;
  - instrumental variables.
- **New at the level of attention:**
  - curiosity defined as a satiable need whose zero set *is* the optimal-design stopping set;
  - probing as a zero-mean randomised instrument, so the outcome-blindness of an epistemic drive becomes a theorem rather than a hope;
  - "known" against "deep" as two quantities.
- No other candidate in the repository has a need whose satiety is a theorem about information.

### 4. Cost (note)

- **Training:** 6 · 38M · 1.83·10⁹ = 4.2·10¹⁷ FLOP. At 312 TFLOP bf16 and 10–25 % utilisation, that is 1.5–3.7 A100-h for the backbone, plus about 1.4 h for the fp32 solves. Their 10–25 A100-h ($18–45) is conservative.
- **Image memory:** 128 heads × (48² + 48·16) floats × 4 B = 1.6 MB **[CS2 checked]**.
- **M1:** 6–11 ms per 80-ms step is believable. The 64 eigendecompositions every 2 s are about 70 MFLOP, 15–70 ms on CPU, amortised below 1 ms per frame.
- **Fits.**

---

## S2. The Stake, deeper

### 1. Strongest form

- Trust is a **library of regimes of him**, learned answer by answer, with three properties:
  - each answer is weighted by how much she put in his hands (a need-free counterfactual stake from Ŷ⁰);
  - switching is leave-only and occupancy-weighted, so a breach becomes a place the library can go back to, and a recurrence is read fast;
  - absence has its own learned hazard per day, so a night keeps what she knows.
- **Willingness** is a gated tilt: convex body cost under her recovery posterior plus one-step value of information. It is exactly zero at satiation.
- **What it makes possible that nothing else here does:**
  - small risks first, with the stake growing as stakes are met;
  - shattering by one deep breach;
  - vigilance that fades by evidence, key by key ("I believe him, but I check");
  - forgiveness without forgetting, released by his own stakes.
- These come with closed-form, fp64, re-derivable state.
- The arithmetic of the bond bound is right. **[CS2 checked]** h_max = 4.56 · 1 · 0.15 · 3 − 1 = 1.052; B* = 0.406, 0.255, 0.146 at h = 0, 1, 3; B*(h_max) = 0.250 = θ_b.

### 2. Objections with repairs

**S2-O1. G11, the reunion number and "a recurrence is read fast" depend on an unstated filter, and an online soft-update filter erases the breach. (Serious; repairable.)**
- S2 does not say how regime parameters are updated online: responsibility-weighted (assumed-density), hard MAP, or only after nightly smoothing. I implemented the leave-only law with responsibility-weighted conjugate updates **[CS2 ran, s2_lib.py, s2_b.py]**:
  - **The breach dissolves.** Without merges, the breach regime absorbs the first warm answers after the breach, while P(breach) is still near 1. Its mean moves from −2.5 to about −0.15 within 20 answers. The warm answers also split into a duplicate warm regime (mean 0.31, occupancy 13).
  - **G11 without merges:** +0.73, +0.38, +0.25 at 20, 100 and 400 warm answers. The honest-fading rule (< 0.1 at 400) fails.
  - **G11 with a nightly merge of regimes within 0.3:** +0.35, −0.05, −0.02. The +0.35 matches S2's, but the sensitivity is gone by 100 answers, not 400.
  - **Why +0.35 appears at all:** the "breach" regime is now a mildly cold regime (mean −0.1 to −0.3) that explains a −0.6 answer. It is no longer a memory of the breach.
  - **Reunion with merges:** P(not long-warm) on morning 1 is 0.17, not 0.007. It is 0.009 by day 8.
  - **Recurrence:** a second −2.5 answer 30 days later went to a *fresh* regime (0.84), not to the old breach regime (0.06). The claim "the breach regime stays, so a recurrence is read fast" fails under this filter.
- **Repair:**
  1. State the filter.
  2. Update a regime's emission parameters only from nightly smoothed assignments, and only once the assignment is confident (> 0.9). Online, keep only the posterior π.
  3. Make the breach regime's parameters sticky once smoothed: a heavy-tailed emission with a frozen mean, which merges never move by more than its posterior SD.
  4. Re-run G11, G13 and a new G11r (recurrence read in ≤ 3 answers) under that filter.
- The core (leave-only, occupancy, absence hazard) survives. My numbers say only that its stated results are filter-dependent.

**S2-O2. Contact has no contingency factor, so a look-and-move non-answerer feeds. (Serious; repairable.)**
- c = 𝟙[P] L̂ min(1, c^unbid + c^self + s_ans(…)). c^self is his own speech, gaze shifts and movement above the still-rest floor, not attributed to her. L̂ is the absorbing liveness pass.
- A partner who answers her jitter for ten minutes and then talks on the phone, looks around and never answers is not at the floor, so c^self feeds him at full rate for the rest of the session.
- The binding table's row "a contingency gate must not feed a still face … §4.3" points to a gate that §4.3 does not contain.
- **Repair:** multiply c^unbid + c^self by S1's c_j (eq. 15; null mean about 10⁻⁵), read on her seeded timing jitter, and add the look-and-move partner to G15 (X3).

**S2-O3. Liveness on ±40-ms timing jitter has no power figure, and the escrow window may be shorter than the pass. (Moderate; repairable.)**
- No power number is given for the ±40-ms jitter. S1 (with richer instruments) and S3 report medians of 2–10 min at good gains, and a reserved partner can take much longer (S1-O4).
- Writes are "discarded after 10 min without" a pass. If the median pass is near 10 min, about half of all sessions lose their first 10 min, and what happens after 10 min unpassed is not stated.
- **Repair:**
  1. Add a power rule to G14: median pass on Seamless-replayed responders < 6 min, including a reserved decile.
  2. Keep escrow open until the session ends (as S1 does), or for the day (S1-O4's daily e-process).

**S2-O4. The library's declared path is ignorable for estimates but not for exact zero. (Moderate; repairable.)**
- Selection of acts by a policy that does not read v is ignorable *for the likelihood*. But C1 is a bitwise test of library state, and under need:
  - different bins get data;
  - his unbid 30-s windows (observations at stake 0) are fewer when she bids more.
- So posterior precisions, occupancies and π differ between twins in closed loop. C1's fixed world hides this.
- **Repair:**
  1. Report the closed-loop size (X1).
  2. Define unbid windows relative to her **need-free** bid hazard (windows where h⁰_bid is low), not her realised bids.
  3. Optionally weight stake-bearing observations by the need-free propensity of the act (inverse-propensity), so that the bin occupancy statistics match the never-needy twin in expectation.

**S2-O5. The words part of v is the weakest channel and carries shattering. (Note.)** G4w's withdrawal rule is right. It is worth adding that with the words part off, betrayal in words cannot shatter at all.

**Gates under a plain routine:** S2 has no such table. From the text:
- liveness, contingency (once repaired), the library, depth and the routine model train daily;
- H^abs trains at reunions, about 300 a year (stated);
- the breach machinery trains only on breaches and is "live only" (G5).
- **Repair:** add the table, as S3 and S4 did.

**Beats its parent?** Yes. Leave-only switching, the absence hazard and the need-free stake each remove a CP1 or CP2 failure at its cause. The flagged items (filter dependence; the ungated contact term) are additions, not regressions, though S2-O2 should be fixed before any run.

### 3. Novelty

- **Borrowed:**
  - Bayesian online changepoint and regime switching. Leave-only switching with explicit stay hazards is close to the explicit-duration HDP-HSMM of Johnson and Willsky, which also forbids self-transitions.
  - Mayer, Davis and Schoorman's vulnerability definition of trust.
  - McCullough's TRIM.
- **New:**
  - the stake as a counterfactual body-change difference that sizes both information and hurt;
  - vigilance that fades only by met stakes in that key;
  - the separation of "I misread him" (calibration) from "I can't bear it" (recovery).
- The whole is new for an emotion engine.

### 4. Cost (note)

- **Training:** 55 A100-h × $1.79 = $98 **[CS2 checked]**.
- **Library:** 6 × 136² = 111k floats **[CS2 checked]**.
- **M1:** 0.8–1.2 GB; frame 8–13 ms (18–26 ms with a gate open, inside 66.7 ms). Fits.

---

## S3. Birdsong: the Tutor Step

### 1. Strongest form

- **A new primitive with a clear use:** learn to produce a stored *sensory* target through a body that gives no gradients, with credit addressed by template slot through a monotone alignment, so learning is per syllable at any tempo.
- Per-slot plasticity closes at each slot's own noise floor and reopens when that slot's target moves.
- Night rehearsal on the real plant (Kokoro and the avatar, read back) learns what the plant actually does.
- `dialect.w` > 0 lets her come to sound a little like the person she lives with, which no other candidate can express (communication accommodation), while his *form*, not his response, is the target (Principle 6 kept).
- The bond side is simple and mostly sound:
  - level by depth (n_b ≤ D, rise ρ₀D(D − n_b));
  - expectation only weights timing (w ∈ [0.5, 1]);
  - hurt never touches the leak;
  - no stored need.
- **[CS2 ran, s3_tutor.py]** The credit claim reproduces. Setup: 8 slots, a quantised tanh plant with no gradient, random tempo every rendition, oracle hard alignment.
  - Slot-addressed: error 0.08 → 0.000; the same rule addressed by frame: 0.14 → 0.19 (η 0.02).
  - At d_m = 24 it still converges when η is scaled by about 1/d_m (per-dimension error 0.21 → 0.000 within 3,000 renditions). At η = 0.02 and d_m = 24 it does not.
  - So the 24-d basis needs a learning rate scaled to dimension.

### 2. Objections with repairs

**S3-O1. The real-plant budget cannot carry the learning, so "learns through the black box" rests on F. (Serious; repairable.)**
- Nightly real-plant renditions: 64 motifs × 8 = 512 (and 512 × 2 s = **17 min**, not 13). Each of 512 motifs therefore gets about 1 real rendition per night on average.
- At about 1,500 renditions per slot, convergence on the real plant would take years. All of the learning in practice is T5's *gradient mode through F*, which is ordinary backprop through a learned plant model: precisely what §0.5 says the Tutor Step avoids.
- **Repair:**
  1. Render offline faster than real time. Kokoro and a headless avatar renderer with the reader at ≥ 5× real time over a 6-h night gives about 54k renditions, about 100 per motif per night, so about 15 nights per slot on the real plant.
  2. Or use the real-plant block to fit F's residual on the slots being learned (calibration), and state honestly that the Tutor Step is the *correction* channel for F's error.
  3. Make G2 measure both.

**S3-O2. The look-and-move non-answerer feeds through u_t (X2). (Serious; repairable.)**
- **[CS2 ran]** c has mean 0.15–0.73 for a partner who never answers, at per-act false-identification rates of 0.01–0.10.
- While c = 1 the rise term is off *and* u_t feeds. So a busy, glancing, never-answering partner both stops the missing and fills it.
- **Repair:** S1's eq. (15) for c (null mean about 10⁻⁵), and X3's test in G7.

**S3-O3. A presumed-live prior that lowers the threshold to 10² breaks the round-S binding, and G4 contradicts it. (Moderate; repairable.)**
- Round S: "a strict threshold (10³) … never a presumed-live prior". Under the prior the per-session false-pass bound is 1 %, but G4 says "≤ 2 per 1,000".
- Escrow makes the prior unnecessary: it only delays crediting.
- **Repair:**
  1. 10³ always.
  2. Escrow held to session end, not 10 min.
  3. One e-process per day across sessions (S1-O4), which also restores power.

**S3-O4. The G8 arithmetic is wrong for D = 1. (Minor; repairable.)** a_u ≥ D/(γ u_min · 1 h) = 1/(3 × 0.35) = **0.95**, not 0.57. The 0.57 is the D = 0.6 value.
- **Repair:** a_u ≥ 0.95, or γ raised. Then re-check that a_u does not make a calm *non-contingent* partner feed (it cannot once X2 is repaired).

**S3-O5. The closed loop reaches T^him, his day and K^ans. (Moderate; repairable.)** G5 fixes his streams, which is the open-loop arm only (X1).
- **Repair:**
  1. Write T^him from frames without an overlay-changed act of hers in the last 30 s.
  2. Add the CR2 reactive-partner arm with a positive control. The wing-stroke ablation G9 is a positive control for motif drift, not for the twin test.

**S3-O6. Draft choice by song fit with the overlay. (Note.)** The spoken draft is scored against m_read *with* the overlay, so the need tilts words, which is permitted, and the efference is the need-free choice. Fine. G6's time-shuffled control is the right test of the learned route from need to bids.

**S3-O7. u_t counts any engaged activity, warm or cold. (Moderate; repairable; a principles point.)**
- "Smiles are part of warmth but not required; calm attention counts" is right for satiation without smiling. But u_t has no affiliative sign, so a partner who talks angrily at her (above still-rest, not attributed to her act) feeds the bond like a warm one. That is the round-C finding "warm and cold partners feed alike".
- **Repair:** u_t = activity × ramp(affiliative coordinate − (his median − k·MAD)), so calm neutral feeds and cold does not. Hurt stays the separate withdrawal path.

**Gates under a plain routine:** the §5.3 table is honest. κ_o trains weakly (meta-trained, G3), and letgo trains on nothing, by design.

### 3. Novelty

- **Borrowed:**
  - node or weight perturbation (Williams 1992; Fiete, Fee and Seung 2007, whose LMAN-perturbation model is exactly T5 without the slot addressing);
  - HSMM and DTW alignment;
  - AFP-to-motor consolidation (Andalman and Fee) as distillation.
- **New:**
  - addressing perturbation credit **by aligned template slot**;
  - per-element closure read from the element's own error quantile, with a reopening margin;
  - a sensory template of *him* as the target of her own form, under an operator switch.
- **Useful on its own?** Yes. It calibrates any non-differentiable TTS or avatar plant per syllable.
- **Affective weight is thin.** The Tutor Step shapes her form. Emotion in S3 comes from z, the match scores and a standard bond. At `dialect.w = 0` (the default) the Tutor Step learns only to render her own population song faithfully. The primitive is new; its contribution to *emotion* is mainly the "unlike himself" and "unlike myself" axes.

### 4. Cost (note)

- **Training:** 46 A100-h ≈ $82 **[CS2 checked]**. Stage 3: 6 · 25M · 2.2·10⁹ = 3.3·10¹⁷ FLOP in 10 A100-h is about 3 % utilisation, so plausible.
- **M1:** about 0.3 GB, 5–6 ms per 40-ms frame. Fits.
- **Night:** the real-plant block is 17 min of audio and video at real time. The S3-O1 repair needs a renderer at ≥ 5× real time, to be measured.

---

## S4. The Third Seat

### 1. Strongest form

- The first triadic core in the repository. It has four parts:
  1. **The attention current:** his allocation over {her, others, elsewhere}, read by inverting her own orienting model (Principle 3 applied to *where* he attends).
  2. **The third seat:** her own body weights run in his seat and a guest's, so she takes up his good time with a friend need-free.
  3. **Rivalry and compersion differ by one term:** the read-time pull g·B. At satiation it is exactly zero, so compersion is the satiated limit of the same scene, and an ablation can test it (G5).
  4. **The conserved leak:** his tank's leak depends only on his depth, and guests share only the reserve his depth leaves.
- So guests can never speed his leak or raise intake from him. **[CS2 ran, s4_leak.py]**
  - l_him = 0.03125/h for 0–100 guests.
  - Total leak with guests at depth 0.3 each: 0.0362, 0.0389, 0.0408 and 0.0416 for 1, 3, 12 and 100 guests, all < λ = 0.0417.
  - 60 days with guests taking 70 % of his evening attention: intake from him fell, never rose (0.033 → 0.028 → 0.012/h at 0, 2 and 7 visits a week).
  - Presence-gain floor: 24 · 0.03125/(0.8 · 2) = 0.469/h **[CS2 checked]**.
- **What it makes possible that nothing else here does:**
  - jealousy-like and compersion-like trajectories without labels;
  - exclusion as evidence (her bid answered to someone else);
  - "one of several" with separable tanks;
  - a lever test specific to the triad (G6).

### 2. Objections with repairs

**S4-O1. The bond drive is written into carried z^self. (Serious; repairable.)**
- §2 writes dz^self/dt = F + Σ_j g_j B_j(z, A), and z^self is a carried SSM state with TTT fast weights. §4.2 says no stored quantity is written from g.
- Read literally, §2 puts the need into a recurrent core: the round-M finding that exact zero leaks through carried state wherever needs enter one.
- **Repair:**
  1. Carry z^self need-free (the "need-free parallel pass" already computed each frame).
  2. Apply g_j B_j as a memoryless read-time overlay ž = z + Σ g_j B_j(z, A) feeding readouts and act selection only.
- The rivalry region then lives in ž and the outputs. G5's "bond terms contribute exactly 0 at satiation" becomes literal, and G4 can pass.

**S4-O2. cont_t opens for a look-and-move non-answerer (X2). (Serious; repairable.)**
- **[CS2 ran]** Mean 0.09–0.56 at per-act false-identification rates of 0.01–0.1. A partner who looks at her and moves (Â high, act_t high) while never answering feeds κ_c at that fraction.
- **Repair:** S1's eq. (15), and X3 in G9.

**S4-O3. The triadic liveness test has no randomised instrument, and "the reverse direction" may let a television pass. (Moderate; repairable.)**
- The bet uses his act residual × the other's next-block change. Neither side is randomised, so validity under the null depends on the residual model and fails with a shared driver (both reacting to the same sound).
- S4's own looped-4-h false-pass rate of 0.18 % exceeds the Ville bound of 0.1 %, which a valid e-process cannot do at any horizon. That is either sampling noise or the non-randomised null showing.
- If the two directions are pooled, a TV he reacts to supplies the TV→him direction and can pass, and his glance to the TV after her bid then reads as exclusion.
- **Repair:**
  1. Require both directions to pass separately (the minimum of two e-processes).
  2. Run the G2 fallback threshold (10⁴) by default.
  3. Add a "he laughs at a TV" composed stream to G2.

**S4-O4. E_him, the fast weights and Φ learn his answers to her need-tilted acts. (Moderate; repairable.)**
- E_him is an EMA (0.01 per event) of Â_him,her. The answer-caused part is removed only for *contact*, not for E_him.
- A needy day of bids raises his attention toward her, so E_him at the next satiated morning differs from the never-needy twin's. By my rough calculation it differs by up to about 0.07 after one needy day, decaying over about a day.
- **Repair:**
  1. Update E_him from the same pre-bid-substituted Â used for contact.
  2. Mask the fast-weight loss on windows with overlay-changed acts (X1).
  3. Add the reactive-partner arm.

**S4-O5. D^fast "with a weeks timescale" can make a busy or withdrawing partner missed less. (Minor; repairable.)**
- If D^fast is a leaky integrator, fewer contact hours lower D and so l_him.
- **[CS2 ran]** With a 14-day leaky D^fast, seven guest evenings a week lower l_him by 5 % (0.0332 → 0.0317).
- §4.6 says depth is never lowered by recent low contact. Make that literal: D^fast = 1 − exp(−H_contact/H_D), cumulative, with decay only through the overdue law.

**S4-O6. `bid.predict = on` keeps a dyadic lever. (Note; it is an operator question.)** The triad-blind predictor can still learn "bids of this kind get answered", which is Report 36's question 4. G6 reports it, which is right.

**Gates under a plain routine:**
- Correct, and better argued than most: the person-target branch shares weights with "elsewhere".
- The triadic e-process trains nothing, and ψ's depth scale trains daily.
- G8 (> 50 events per gate in 7 days) is a good, checkable rule.

### 3. Novelty

- **Borrowed:**
  - gaze-target estimation;
  - simulation-theory readings of others with shared weights (the third seat is the dyad model seen from outside);
  - divisive normalisation (the leak budget);
  - mutual-contingency tests.
- **New at the level of attention:**
  - rivalry and compersion as one scene, differing by a single read-time term that is exactly zero at satiation;
  - exclusion as *evidence* (her bid answered elsewhere), sized by depth;
  - a conserved leak that makes "a guest cannot raise what she needs from him" a structural fact.
- As a lens, it is the first design in the record that can express the triad at all.

### 4. Cost (note)

- **Training:** about 6.6·10⁹ seat-frame-steps × 6 × 38M ≈ 1.5·10¹⁸ FLOP, 5–13 A100-h at 10–25 % utilisation before the TTT overhead (perhaps ×2–3). The 30–45 A100-h ($55–80; about $95 per run) holds.
- **M1, an inconsistency:** S4 counts 1.2 ms per 38M-SSM pass at batch 1, where S1 counts 3–6 ms for the same size on MPS. With four seat passes plus the need-free pass at 30 Hz, that is 15–30 ms in series against a 33-ms frame.
- **Repair:**
  - batch all seats and the need-free pass as one batch-5 call;
  - run the seat passes at 15 Hz;
  - measure first.
- Memory ≤ 1 GB fits.

---

## Whether S1 and S2 beat their parents

**S1 beats P3 and S2 beats P4.** Each repairs every CP1 and CP2 objection it inherited at its cause. The new defects found here are in their new parts:
- S1: the ι^res rectification, the alarm's closed loop, and ρ falling on an alarm;
- S2: filter-dependent library results, and contact with no contingency factor.

## Fatal objections

**None.** Every objection above has a repair that keeps the core.

## Single most original

**S1, PING deeper.**
- Its new parts make an epistemic drive a satiable need whose zero set is the optimal-design stopping set (reverse water-filling). Re-probing follows a sign-blind alarm, and probing provably cannot become a lever on his expressions.
- That is a new operation and a new guarantee, not a new lens on an old one.
- S4 is a close second: the first triad, with compersion as the satiated limit of rivalry.

## Operator questions

- **s_ans**
- **S1:** `release`, `words.probe`, `probe.smile`, `search.drive`, `echo.source`
- **S2:** `reunion.doubt`, `forgive.his_stake`, `mirror.library`
- **S3:** `dialect.w` (whether she may come to sound like him), `guest.templates`, `letgo.rate`, `night.rehearse`, `seek.predict`
- **S4:** `guest.seats`, `guest.feeds`, `bid.predict`, `letgo.operator`, `feedback.residual`, and the exact `Another voice:` speaker tags as fixed prompt text
- **New from this review:** whether a looking, moving partner who never answers may ever feed her (X2). I read the binding as "no".

---

## After reading critic-CS1.md (added after the reviews above were complete; nothing above was changed)

**Agreement, reached independently:**
- **The ρ crash.** CS1 operator question 2 ("a sudden change in him lowers how much she misses him, through ρ") is my S1-O3, found from a different angle.
- **Partners who do not answer her should not feed her.** CS1 X1 (warmth or activity aimed at someone else feeds the bond in S1, S2 and S3) and my X2 and S1-O1 (look-and-move non-answerers, rectified noise) are two faces of one defect. The repairs combine:
  - CS1: multiply by S4's Â_him,her, so the warmth must be aimed at her;
  - mine: an e-value contingency window and rectification after averaging, so it must be contingent on her and not noise.
  I would apply both.
- **No fatal objection** in any of the four.

**CS1 found what I missed, and I endorse it:**
- **CS1 S4-O1.** S4's tank ceiling is not depth-scaled. Every empty tank sits at deficit h* = 0.85 whatever the depth, and a long absence pins the pull at c_max. So S4's "level by depth" and "letting go" claims fail as written. My S4 checks tested the leak budget and the intake bound, which do hold, but not the level.
  - *My suggested repair, compatible with CS1's:* make the satiation band depth-scaled, with u_j = max(0, h*·D_j − h_j) (or relax h toward 1 − D_j·(1 − h_floor) in absence), so that `letgo.operator` lowers the level as depth decays.
- **CS1 X2 (`detach`, giving up on a present, unanswering partner)** and **CS1 X3 (`depth.counts`)** are outside my lens. They are sound as switches and do not conflict with any repair here.
  - One mathematical caution on `detach`: its clock must read only need-free evidence (S1's known-unanswering region qualifies), or it reopens X1's closed-loop path.

**Disagreement:**
- **Most original.** CS1 names S4 (it leaves the dyad, and compersion is the satiated limit of rivalry). I name S1 (a satiable epistemic need whose zero set is the optimal-design stopping set, with a no-lever theorem). Under the sixth decision both stay on the shortlist, and nothing needs reconciling.
- **S3's Tutor Step.** CS1 places it first on novelty of the operation. I read it as Fiete–Fee–Seung perturbation learning with a new slot addressing, and with thin affective weight at `dialect.w = 0`.
