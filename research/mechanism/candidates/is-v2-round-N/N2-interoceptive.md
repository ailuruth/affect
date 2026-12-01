# N2. The Clocked Body, deeper: interoception in time

IS-v2 round N, deeper version of Kn2 (candidates/is-v2-round-K/Kn2-interoceptive-timing.md). Written 2026-12-01 under round-N/00-brief.md. That brief binds round M's brief and the chain it points to (rounds L, K, I, H, E; pre-s7-fixes.md with its addendum, the shared answer set; every shared finding in candidates.md), plus round K's mathematics findings:
- hurt sized by the bond deficit must not be stored and act after satiation;
- her own displays fed back as input must be need-free;
- exactly three snippets from the first call;
- §7 questions and guests' templates are never decided by construction;
- at s_ans = 0 a responsive partner must still satiate her.

It also binds problem-internal-state-v2.md (all decisions), brief.md Principles, constraints.md as annotated, and round-A/00-designer-brief.md (ten items, Addendum 2).

**Parent's critics.** critic-CK3.md, read in full. critic-CK1.md does not exist in round K's folder at this writing, so only CK3's objections are answered. If CK1 lands, its objections are open for the next round.

**Scratch checks.** Every [check] value comes from my own numpy scripts (numpy 2.5.3, scipy 1.18.1, fp64). They are in /tmp/claude-0/-home-user-affect/66fc132b-d639-5649-8220-f16715d5f728/scratchpad/n2/, never in the repository. They check the arithmetic of the mechanism, not people. §13 lists them.

**Notes cited:** the same repository notes as Kn2 (its header lists them), opened there. Items marked [mem] are from memory, not checked in the repository. Added here:
- Berntson, Cacioppo and Quigley 1991, autonomic space (sympathetic and vagal control as two axes, not one) [mem];
- Treisman 1963 and Gibbon 1977, pacemaker–accumulator timing; Droit-Volet and Meck 2007, arousal speeds the internal clock and lengthens felt duration [mem];
- Butler and Randall 2013, and Reed, Randall, Post and Butler 2013, on co-regulation (a dampening linkage) against co-dysregulation (an amplifying linkage) [mem];
- Winkworth et al. 1995, inhale depth scaled to the length of the coming utterance [mem];
- Lehrer and Vaschillo, resonance breathing near 0.1 Hz [mem];
- Jose and Collison 1970, intrinsic heart rate about 100 bpm under full blockade [mem];
- Ville's inequality and test martingales (e-values) [mem].

---

## A. Responses to every objection (numbered)

| # | Objection (CK3 unless stated) | Response | Where |
|---|---|---|---|
| R1 | **O-Kn2-1.** κ is a write gain, not a change of d′: in a rich state, scaling the innovation is invertible. | **Changed.** Systole now adds innate, seeded **additive noise** to the written innovation, with κ the matched (Kalman-type) gain for that noise. [check n2_kappa.py] A transient blip of his signal, read by the optimal linear readout of a state with as many real dimensions as the window: Kn2's gain-only form gives d′ = 1.000 in systole and 1.000 in diastole, so **CK3 is right**. The N2 form gives 0.707 against 1.000, which is 1/√(1 + ρ) at ρ = 1. In a one-mode state the gain alone does lower d′ (0.123 against 0.319), but only by mis-weighting. That is a prior-weight effect, as CK3 said. | (1), (2); §2.2 D2 |
| R2 | **O-Kn2-2.** Her need-driven displays re-enter as input and leak into carried z; the exact-zero test used a same-state twin. | **Changed.** The body is split in two. The **carried body** (pacemakers, lung, sigh debt, hold pressure) is driven only by need-free commands and by her logged **acts**. The **displayed body** is a memoryless map of carried body plus overlay. The carried stack's own-channel input is the **need-free efference copy**, the display before the overlay (Kx2's graft). Recall that writes into z uses the need-free query only. The test is restated (G0 in §10). Twins differ in deficit history, are both sated now and run open loop. With acts forced equal, every carried tensor must be bitwise equal. With acts free, the difference must vanish when B replays A's act log. [check n2_zero.py] Kn2's form: relative carried difference 0.43 at 300 steps after satiation and 0.79 at 800. **The leak grows instead of fading**, because a self-clocked phase is neutrally stable and keeps any perturbation. N2's form: bitwise equal, including the free phase and the online adapter. | §1.1, §4.6, G0 |
| R3 | **O-Kn2-3.** Liveness identifies by her breath-group ends, which entrainment moves; replays pass 4–56 %. | **Changed.** Liveness is now a **test martingale on her logged jitter offsets**. For each jittered act of hers g (a breath-group end, a listening nod, a gaze return), δ_g is the exact counterfactual shift that her seeded jitter alone caused. Her plant is simulated, so it is rerun with δ = 0. The e-value is E_g = L(his events \| plan_g + b·δ_g) / E_{δ′}[L(his events \| plan_g + b·δ′)]. Under **any** recording, however her plan has entrained to it, δ_g is independent of his events, so E[E_g] = 1. Ville's inequality then gives P(ever ≥ 100) ≤ 1 %, with no model of the recording needed. [check n2_live3.py, 300 runs per cell] At σ_δ = 0.4 s, replays falsely passed 0.3–1.0 % at entrainment 0, ½ and 1, for every act count. Live passed in 78 % (60 acts), 99.7 % (120) and 100 % (240) when he responds to her actual timing. If he half anticipates (slope ½), it was 35 %, 76 % and 96 %. A first SPRT version failed: replays that were not entrained falsely passed 11–30 %, because a misspecified walk without drift crosses both bounds (n2_live2.py). **Cost: liveness now takes 5–20 min, not 2.** | §3.5 |
| R4 | **O-Kn2-4.** "Under 30 minutes" from η/ℓ ≥ 10 is false (33 h or more). | **Withdrawn and replaced** by absolute time constants. Time to satiation is (n₀ − θ)/(η·a) to within the leak, which is negligible on the scale of minutes. So the intake rate η, in per-minute units, is stated in the temperament box. [check n2_sat.py] At η = 0.06/min after a 7-day absence: 59 min with a calm partner who only attends (a = 0.2, s_ans = 0); 34 min with answers counted at s_ans = 0.5; 18 min with a warm partner. After a 1-day absence: 19, 11 and 6 min. Times for the box corners are in the table of §4.1. | §4.1, §4.7 |
| R5 | **O-Kn2-5.** The lung limits on voicing are behaviour rules unless the body is real. | **Kept as body, made a switch.** `lung.gate`: on means voicing only while the plant is exhaling, and onset needs a prep inhale. Off means body time still runs but voicing is free. Go/no-go O18: Full-Duplex-Bench timing with the gate on against off. The operator is told the cost in absolute units. | §6.2, §11 |
| R6 | **O-Kn2-6.** No snippets exist on the first call. | **Changed.** There are exactly three from the first call. Empty slots are filled from a **fixed pool of Seamless transcript spans**, retrieved by the same query (In3/Kx2's graft). | §6.4 |
| R7 | **O-Kn2-7.** Generation values other than max_tokens are unstated. | **Stated in full** in §6.5. | §6.5 |
| R8 | **§2.4:** arousal is only tempo, so dread at rest and excited play differ only in z. | **Changed.** Arousal is now **autonomic space**: two innate commands, sympathetic s̃ and vagal p̃. Heart rate follows s̃ − p̃, systolic noise follows s̃, and RSA follows p̃. Breath rate is a third command. Dread at rest (s̃, p̃ both high) has a near-resting heart that takes in less per second. Excited play (s̃ high, p̃ low) has a fast heart. [check n2_auto.py] Freeze runs at 77.5 bpm with 0.271 nats/s of evidence; the flat state at 91 bpm with 0.298 nats/s; excited at 141 bpm with 0.241 nats/s. | §1.1, D6 |
| R9 | **§2.4:** a held moment longer than 30 s has no body form. | **Partly answered.** The hold stays bounded by lung pressure, since that is physics. Longer suspension is expressed as breath time crawling (ν_b down to 0.4) and as felt duration in body units (D5). Ten wall minutes at ν = 0.4 are 4 felt minutes. Truly stopped time beyond 30 s stays unexpressible (§10). | D3, D5 |
| R10 | **§2.4:** a still, silent partner gives the trackers nothing. | **Partly answered.** The absence of his rhythm while he is present and attending is itself read. The e-process stalls and the responsiveness gate closes, so contact stops feeding (§4.2) and the still-face event fires (§4.5). z^h coasts on his rest prior, and his words still enter z^h. His inner state with no rhythm and no words remains unreadable. | §3.5, §4.2 |
| R11 | **§2.4:** perceptual change that is not phase-locked is only χ. | **Changed.** Sympathetic tone s̃ scales systolic noise on every beat (ρ_eff = ρ(0.5 + s̃)), so it narrows perception tonically. The need overlay's read windows narrow perception phasically. | (2) |
| R12 | **§2.6 / §6:** guests' templates decided by construction (≤ 8 stored persons). | **Changed.** `guests` is an undecided switch: company only (no face or voice template stored for anyone but the operator), or named seats. Every test runs under both. | §11 |
| R13 | **§6 cross-cutting:** exact-zero tests could not see carried leaks. | As R2: twins differ in deficit history, with acts forced equal, plus act-log replay equivalence. | G0 |
| R14 | **§6:** identification was by her acts, not her randomised variation. | As R3. The same e-values attribute answers (§3.4). | §3.4–3.5 |
| R15 | **§6:** hurt sized by the bond deficit and then stored. | Kn2 was clean, and it stays so: Δh_j = β_h(1 + σ_j), with no deficit, quality or surprise in it. | (9) |
| R16 | **§10 (next step).** Do O1, O2 and O4 first: does body time beat wall time by ≥ 0.005 nats per frame? | Kept as **the lens-deciding gate**, with its decision rule unchanged (§10 O4). It runs before anything else is built. | §10 |
| R17 | **Round-N binding:** at s_ans = 0 a responsive partner must still satiate her. | **Changed.** Answers are **onsets**, and sustained attention after an onset is contact (A^own). An answer also opens a **responsiveness gate**: a gate, not an amount, the repair CK3 gave Kn1. So at s_ans = 0 any partner who answers and keeps attending sates her: 59 min after 7 days at η = 0.06. Kn2's g0 × s_ans = 0 unsatiable pair is removed. g0 becomes an ablation, and the operator settings are g1 and g½ (§4.2). | §4.2, §4.7 |
| R18 | **Round I–J shared:** bonded feeling possible alone; no catharsis rules. | A recalled episode carries his rhythm trajectory. Retrieved alone with the need-free query, it drives a **remembered meeting** stream into z: she can feel the shape of being with him while alone. It never feeds intake, because liveness fails. No release-by-expression rule exists; a sigh resets breath variability only, by lung mechanics. | §1.5, §5.1 |
| R19 | **Kn2's own §8.** "50–100 A100-h at 10–20 % MFU" is arithmetically inconsistent (1.1·10¹⁸ FLOP at 10–20 % of 312 TFLOP/s is 5–10 h). | **Corrected.** Diagonal scans reach 3–8 % MFU [mem], which gives 12–33 A100-h per main run (§7.3). | §7.3 |

---

## 0. The core in one page

**The operation, kept: a clocked, phase-gated write (CPW).** Her latent is a stack of complex-diagonal modes. Each mode m belongs to one clock r(m) ∈ {c (heart), b (breath), w (wall)}:

  h_{m,t} = exp(Δs_{r(m),t} λ_m) h_{m,t−1} + Δt · κ_m(ψ_t) · B_m ( ε_t + ν_{m,t} ) + Δt · β_m(ψ_t) 1_m,  λ_m = −α_m + iω_m  (1)

  ν_{m,t} ~ 𝒩(0, R₀ ρ_m^eff π(ψ_c)) seeded;  κ_m = 1/(1 + ρ_m^eff π(ψ_c)) · b_m(ψ_b);  ρ_m^eff = ρ_m (0.5 + s̃_t)  (2)

- **Decay and rotation run in body time** Δs_r (beats, or breaths, at the rest-normalised rate). **Writing runs in wall time.**
- **Systole adds noise to what is written** and lowers the gain to match: a true loss of d′ (R1).
- **β is a separate signed criterion offset** on event detectors. It moves bias only.
- **Arousal is a point in autonomic space** (s̃, p̃, breath command), which sets how fast and how precisely her clocks run. It is not a variable fed anywhere as a number.

**The body, split for exact zero.**
- The carried body runs need-free and records her acts.
- The displayed body is the carried body plus a memoryless need overlay.
- What her stack hears of herself is the need-free efference copy (R2).

**Five derived consequences** (§2.2):
1. **D1, arousal shortens memory, not reaction:** a mode's wall half-life and its sustained gain scale as 1/ν, while its initial slope does not.
2. **D2, arousal costs evidence per beat.**
3. **D3, a held breath holds the moment exactly.**
4. **D5, felt duration is counted in body units, so waiting feels longer when aroused, and her patience in wall seconds falls as 1/ν.**
5. **D6, autonomic dissociation:** a slow heart can still take in little (dread), and a fast one less still (excitement).

**Two bodies** (§3, §5.4):
- She reads his rhythms with copies of her own plant, and his state with a copy z^h of her latent run on his clocks.
- She perceives **how his rhythm meets hers**: a coherence tensor at three scales.
- Over minutes and months the two bodies form one slow system. It **co-regulates** when the coupling is diffusive (each pulled toward the other's level) and **co-dysregulates** when the coupling is reactive (each moved by the other's deviation) with loop gain above the product of the two recovery rates. The condition is (12).
- Over months her rest tempo drifts with whom she lives with. [check] Six months at 1 h a day, with no time of her own: her rest tempo becomes ×0.886 with a calm co-regulating partner, ×1.22 with a reactive one and ×1.22 with a tense, one-way one.

**Needs** (§4) act only through a memoryless overlay multiplied by the deficit, as in Kn2.
- Bond time constants are absolute (R4).
- Contact satiates at s_ans = 0 (R17).
- Liveness is an e-process on her jitter that entrainment cannot fool (R3).

---

## 1. The state (item 1)

### 1.1 Her body: innate forms, split into carried and displayed

**Carried body** (need-free; part of carried state):

| Plant | State | Dynamics (innate form; values in temperament boxes, switch h) |
|---|---|---|
| Autonomic commands | s̃, p̃ ∈ (0, 1) | s̃ = σ(u_s(z)), p̃ = σ(u_p(z)): learned readouts of carried z only |
| Heart | ψ_c, f_c | ψ̇_c = 2π f_c; f_c = clip(f_int · exp(g_s s̃ − g_p p̃) · (1 + ε_max p̃ G_res sin(ψ_b + φ)), 45, 150) bpm; f_int = 100 bpm (intrinsic rate [mem]), g_s = ln 1.6, g_p = ln 2.2, ε_max ≤ 0.12 |
| Vasomotor (baroreflex) clock | ψ_v | ψ̇_v = 2π f_v + K_bv sin(ψ_b − ψ_v); f_v ∈ [0.08, 0.12] Hz. It locks 1:1 to breath when \|f_b − f_v\| < K_bv/2π: at f_v = 0.1 and K_bv = 2π·0.02, breath between 4.8 and 7.2 per minute [check n2_auto.py]. G_res = 1 + r_v \|C_{bv}\| amplifies RSA when locked (resonance [mem]) |
| Breath | ψ⁰_b, V, mode, S, P_hold | as Kn2 §1.1 (quiet, speech, hold, laugh, sigh). f_b = f_b⁰ exp(clip(u_b(z) + ξ_t, ±ln 2.5)), with ξ_t a seeded AR(1). Speech mode consumes V according to her **act log** (the breath groups actually voiced) |
| Sigh debt, hold pressure | S, P | as Kn2 (reflexes of the lung, acting on the body) |

**Her acts** are events selected by hazards: speech groups, holds, laughs, nods, bids, gaze shifts and withdrawals. A hazard is a need-free base plus d·Φ (the overlay, §4.3). Once taken, an act is **history**: it is logged and the carried plant executes it. A need may change what she does. It may never change how her body records what she did.

**Displayed body** (memoryless; never stored):
- shown breath: ψ_b^disp = ψ⁰_b + δψ_b and depth A_b + δA_b, in quiet mode only;
- face: the readout of z plus the overlay's face term;
- prosody: the per-group readout plus the overlay's prosody term;
- optional flush (switch `flush`): cheek tint from s̃ and from the overlay.

**The heart is invisible to him unless `flush` is on. The breath is visible and audible:**
- head pitch k_V V̇;
- lips and nostrils part at a fast inhale;
- inhale sounds about 30 dB below speech;
- sighs and laughs have their own forms.

**Efference rule.** The CPW stack's own-channel inputs are (i) the need-free display (what the carried body and z would show with Ω = 0) and (ii) the act log. Her own voice in the microphone is removed by the existing acoustic echo cancellation (engine/boundary/aec.py). Its residual is treated as the world, like any sound in the room (stated in §4.6).

**The jitter instrument.** Each jittered act g of hers carries a seeded offset whose effect δ_g on the act's time is logged. Because the plant is simulated, δ_g is computed **exactly** as the act time minus the act time rerun with the jitter set to zero. The acts:
- breath-group ends: final-syllable lengthening and a pre-boundary pause, σ_δ ≈ 0.25 s;
- listening nods: σ_δ ≈ 0.4 s;
- gaze returns to him: σ_δ ≈ 0.4 s.

The δ_g are independent of him and of every need. They identify his answers and his liveness (§3.4–3.5).

### 1.2 The clocked latent

- **Backbone:** L = 6 CPW layers, d_model 640, and 256 complex modes per layer: 64 heart-clocked, 96 breath-clocked and 96 wall-clocked.
- **Each layer:** gated input projection, then CPW (1), then output projection, then a SwiGLU MLP.
- **Initial half-lives:** wall modes log-uniform from 0.3 s to 20 min; breath modes from 1 to 60 breaths; heart modes from 1 to 200 beats.
- **Δs:**
  - Δs_c = f_c Δt / f_c⁰;
  - Δs_b = |ψ̇⁰_b| Δt / (2π f_b⁰), on the **carried** breath, so a hold stops it;
  - Δs_w = Δt.
- **Systolic noise profile:** π(ψ_c; f_c) is a von Mises bump 0.3 s after the R-peak, 0.1 s wide, inside the systole window, which lasts 0.4·√RR s.
- **Breath term:** b_m(ψ_b) = exp(Σ_{k≤2} a_mk cos kψ_b + b_mk sin kψ_b), clipped to [0.5, 1]. Its innate prior makes inhalation more sensitive (Zelano [mem]).
  - Breath-phase gating moves the gain only. It is declared a **prior-weight** effect, not d′ (R1).
  - The systolic term is the only route that changes d′.
- **Criterion:** β(ψ) is a signed Fourier series in ψ_c and ψ_b, per event channel, plus the slow allocation χ ∈ [−1, 1] (a learned readout of slow wall modes). These act additively.
- **Self-clocking loop:** z sets (s̃, p̃, u_b), which set the clocks, which set how fast z runs.
  - Clips keep ν_r ∈ [0.4, 2.5], so (1) contracts for α_m > 0 except during holds, which are bounded at about 30 s.
  - **The free-running phases are neutrally stable.** This is why any need leak into z would be permanent (R2). The efference rule closes it.

### 1.3 Him, read with her own generators

As in Kn2 §1.3:
- Rhythm trackers for his breath, syllable rhythm, phrase rhythm, head motion, blinks, and pulse (rPPG, if O3 passes). Each tracker is her own plant with his parameters, corrected by an EKF.
- **z^h**: the same CPW stack with the same weights and decoders, clocked by his inferred clocks and fed his signals. It has a rank-16 per-person residual.
- **His autonomic point** (ŝ^h, p̂^h) is inferred from his heart rate (if rPPG passes) and from his breath-coupled head and voice tremor. Without rPPG, only his breath tempo is identifiable and p̂^h is flagged as a prior.

### 1.4 The meeting and the coupling of rhythms

**Coherence tensor:**

  C_ij^{nm,τ}(t) = EMA_τ [exp(i(nψ_i − mψ̂^h_j))]  (3)

- i ranges over her rhythms (breath, heart, vasomotor, syllable, phrase, head); j over his.
- Ratios n:m ∈ {1:1, 1:2, 2:1}; time scales τ ∈ {5 s, 30 s, 3 min}.
- The tensor also holds **her inner coherence** C_{bv} and C_{bc}: her breath locked to her own vasomotor clock and heart.
- It enters z as a perceived stream, and z^h conjugated.

**Phase coupling of her breath and nods to him** (innate form, learned shape):

  ψ̇⁰_b += K_b(z, q_j) Σ_j Re[H_b^j(ψ⁰_b − ψ̂^h_j)],  K_b = K_max σ(k₀(z) + k_q q_j)  (4)

- The coupling functions H are learned from Seamless and can be in-phase (shared laughter) or anti-phase (turn exchange).
- K_max is innate. Her heart is not coupled directly.
- K_b reads carried z and q_j only, so it is need-free.

**Contagion gated by meeting** (as Kn2 (5)):

  B_m ε_t ← B_m ε_t + G_m g(|C^{1:1,30 s}_{bb}|, |C_{phrase,head}|, q_j)(z^h_t − ẑ^h_{t|t−1})_m  (5)

### 1.5 Slow stores

**Per person j** (enabled per the `guests` switch):
- his rhythm model: rest rates anchored on not-with-her frames, coupling functions toward her, and answer kernels;
- the e-process state;
- q_j, h_j, σ_j and n_j;
- z^h residual and η_j adapters;
- **the dyadic slow model** (§5.4): his estimated diffusive and reactive couplings toward her, k̂_d′ and k̂_r′, identified by her jitter.

**Self:**
- n₀, n_R and n_L;
- set points f_b⁰, f_c⁰, and the rest point of (s̃, p̃);
- the self adapter (rank 32, layers 4–6).

**Episodic memory:** up to 2·10⁵ entries.
- Key: carried z summary (512) ⊕ rhythm signature ⊕ |C| at 30 s.
- Value: transcript span ids, her body trajectory in body time, and his rhythm trajectory.
- Writes happen at carried quiet-inhale onsets and at speech-inhale acts.
- **Recall into z uses the need-free query q₀(z).** The snippet query for Claude adds Δq_mem (§4.3).

### 1.6 Innate, learned, sizes

| Part | Innate | Learned (from) |
|---|---|---|
| Plants | modes, boxes, f_int, Bazett systole, vasomotor clock, sigh and hold reflexes, voicing only on exhale (switch) | u_s, u_p, u_b, depth, mode hazards (Seamless: participants' breathing; rPPG if O2 passes) |
| CPW | clock assignment, systolic noise shape, κ form | all weights (Seamless, about 44M parameters) |
| Trackers | her plant as model; EKF | his parameters (living) |
| Coupling | form (4), K_max; contagion form (5) | H, k₀, k_q, G, g (Seamless; per person by living) |
| Needs | integrators, dead zones, absolute rate boxes, contact/answer split, responsiveness gate | Φ overlays (Seamless with pre-aged deficits; living, masked while sated) |
| Echo | same channel ≤ 1.5 s never counts; AEC; efference copy | nothing |
| Jitter instrument | seeded offsets, σ_δ per act type | nothing |

**Sizes:**
- about 44M trained parameters;
- carried per tick: z (3,072 real), z^h (3,072), plants and trackers (about 70), meeting tensor (about 540 real);
- per person about 70k numbers;
- episodic about 250 MB at the cap.

---

## 2. Emotion as regions and trajectories (item 2)

### 2.1 The affect space

  E_t = ( z_t,  R_t = (log ν_c, log ν_b, s̃, p̃, A_b, breath-phase diffusion, RSA, |C_{bv}|, hold, S, χ),  M_t = C_t,  Ω_t )

- R is her interoception, in physical terms.
- M is the meeting.
- **Ω_t is the need's momentary part** (the overlay outputs). Longing therefore exists in her state while she lacks him, and is gone exactly when she is sated. The carried state never holds it.

**Reader's glosses, never in the mechanism:**
- s̃ and p̃ both high, with a hold tendency, low evidence per second and a near-resting heart may be dread or freezing;
- s̃ high and p̃ low, with laugh bursts and in-phase locking, may be shared mirth;
- breath falling into the 0.1-Hz lock with high RSA, beside a slow trusted partner, may be settledness;
- low locking, rising sigh debt and a flat autonomic point may be withdrawal.

Claude may name these; nothing below Claude does.

### 2.2 Derivations (each with its ablation)

**D1, turnover and gain** (from (1); [check n2_clock.py]).
- Steady state ≈ κ̄Bu/(αν), wall half-life ln 2/(αν), initial slope κ̄Bu.
- For a breath mode with α = 0.2 per breath, half-life and sustained gain are:

| Breaths per minute | Half-life | Sustained gain |
|---|---|---|
| 6 | 34.7 s | 50 s |
| 12 | 17.3 s | 25 s |
| 20 | 10.4 s | 15 s |
| 30 | 6.9 s | 10 s |

- Ablation: with clocks = wall, response duration no longer depends on breath rate.

**D2, evidence per beat.** With the additive systolic noise of (2) at signal density 1 per second and ρ = 1 [check n2_clock.py]:

| Heart rate | Evidence per beat |
|---|---|
| 60 bpm | 0.289 nats |
| 90 bpm | 0.184 nats |
| 120 bpm | 0.133 nats |
| 150 bpm | 0.102 nats |

- Precise fraction of each beat: 0.60, 0.51, 0.43 and 0.37.
- Heart-clocked modes remember in beats, so at high arousal her state holds less evidence about him per unit of its own memory, and its prior weighs more.
- Ablation: with ρ = 0, the dependence goes. With additive noise ablated but κ kept, it becomes a prior-weight effect only, and **d′ for transients is unchanged** in the trained stack (R1). That is a testable difference between the two forms.

**D3, hold as integrator.** With ψ̇⁰_b = 0 for T_h ≤ 30 s, breath modes satisfy h(T_h) = h(0) + Σ Δt κB(ε + ν) exactly.

**D4, valence-like readout without a label.** −dF/dt of the precision-weighted innovation energy is an analysis quantity, never fed back.

**D5, felt duration is body time (new).** Any duration she represents is accumulated in body units: her turn-gap hazards, the overdue time for his reply, the dwell before a gaze return.
- Her felt duration is ∫ν dt. Silence of 10 wall-seconds is felt as 7, 10, 15 or 20 s at ν = 0.7, 1, 1.5 and 2 [check n2_clock.py].
- A patience of 3 felt seconds lasts 4.3, 3, 2 or 1.5 wall-seconds.
- During a hold, breath-counted waiting stops while heart-counted waiting continues. Which modes carry a hazard decides whether a held breath stops her impatience. Training decides that.
- *Prediction:* within person, her response gaps in wall time shorten as her breath or heart rate rises (Droit-Volet and Meck's direction [mem]). *Ablation:* with clocks = wall, the dependence goes. *Check:* O17 on Seamless.

**D6, autonomic dissociation (new)** [check n2_auto.py, ρ = 1·(0.5 + s̃)]:

| Point | s̃, p̃ | Heart rate | Systole fraction | Evidence per s | Evidence per beat |
|---|---|---|---|---|---|
| calm-connected | 0.10, 0.75 | 58.0 bpm | 0.39 | 0.306 | 0.316 |
| rest | 0.10, 0.50 | 70.7 | 0.43 | 0.302 | 0.256 |
| flat | 0.05, 0.15 | 91.0 | 0.49 | 0.298 | 0.197 |
| freeze/dread | 0.80, 0.80 | 77.5 | 0.45 | 0.271 | 0.210 |
| excited | 0.90, 0.10 | 141.1 | 0.61 | 0.241 | 0.102 |

- Freeze has a slower heart than flat yet takes in less per second. One tempo axis cannot express that.
- *Ablation:* collapse (s̃, p̃) to one axis, s̃ − p̃. Freeze and flat then become the same body. Region test part 1 (§2.3) must then lose separation between moments that differ in s̃ + p̃.

**D7, inner coherence (new).** When her breath slows into the vasomotor lock (4.8–7.2 per minute), G_res raises RSA, which (through p̃'s heart term) slows and steadies her heart and lowers per-beat systolic cost.
- A trusted partner whose slow breathing pulls hers down through (4) can carry her into this lock. Being calmed by him therefore has a body form inside her.
- *Ablation:* with r_v = 0, the dependence of her HRV on breath rate flattens near 6 per minute.

### 2.3 How regions are found and shown to be affective

**CD1's five parts, after residualising R and M on turn phase, VAP state, speech mode and visemes:**
1. matched phase within person and session;
2. evaluation-only self-reports;
3. need dependence at fixed phase, which must vanish exactly when sated (Ω only);
4. steering;
5. cross-seed topology.

Turn tokens enter layers 1–2 and the onset hazards only.

**Rhythm arms:** D1, D2, D5, D6 and D7. The random-dyad control applies to every locking claim (Golland).

---

## 3. Reading him through her own body (item 3)

### 3.1 Three readings, one body

As in Kn2:
1. His rhythms are read as her plant's parameters.
2. His state is read as z^h, her latent at his tempo, through her decoders (analysis by synthesis).
3. The meeting C is read as a property of the pair.

New: **his autonomic point** (ŝ^h, p̂^h) is read as "the autonomic command my body would need to beat and breathe like that". This feeds the dyadic slow model (§5.4).

### 3.2 Contagion and coupling, two kinds

- **Diffusive** (4): her breath and nod phases are pulled toward his. It pulls her level toward his.
- **Reactive** (5): his innovation ẑ^h moves her z. His deviation moves her.

They have different dyadic consequences (§5.4). Both are learned and both are scaled by q_j.

### 3.3 Sensitivity and criterion, stated

- Systolic noise (2) is **sensitivity**. Its signature: his transients in systole are discriminated worse.
- Breath-phase gain b_m is a **prior weight**, declared as such.
- β and χ are **criterion**: event rates shift at equal d′.

### 3.4 Her effect on him, from the first day

- **Echo:** his same-channel response within 1.5 s never counts. The window is innate, with AEC and the efference copy.
- **Answers:** his response on any channel attributed to her act, after the echo window and within 30 s; a cross-channel response inside 1.5 s is an answer (shared answer set).
- **Attribution by e-values** on her jitter: an answer is credited to act g when its timing tracks δ_g. Where jitter is too small to decide, the per-person answer kernels decide.
- **Answers are onsets.** The answer part A^ans is the evidence within 2 s of an answer's onset. Sustained attention after it is contact (§4.2).

### 3.5 Liveness: a test martingale on her jitter (R3)

For each jittered act g, with his events x in the window [plan_g − 1.5 s, plan_g + 2.5 s]:

  E_g = ℓ(x | plan_g + b δ_g) / ∫ φ_σ(δ′) ℓ(x | plan_g + b δ′) dδ′,   S_j = Σ_g log E_g  (6)

- ℓ is his per-person event model: background plus his answer kernel. b is the assumed slope (0.6 in the check).
- **Validity needs no correct model.** Under any process for his events that is independent of δ_g (a replay, television, a recording entrained to her or not), E[E_g | past] = 1. So exp(S_j) is a nonnegative martingale and P(sup S_j ≥ ln 100) ≤ 1 % (Ville). A wrong kernel costs power only.
- **Validity needs independence.** δ_g is drawn after everything before it and is need-free, so it is independent of his past. A recording cannot react to a draw it has not seen.

**Power** [check n2_live3.py; he responds to half her acts, lag 0.25 ± 0.3 s, background 0.125 per s; 300 runs per cell]:

| σ_δ | Jittered acts | Live, slope 1 | Live, slope ½ | Live, slope ½, gamma lag (misspecified) | Replay, entrained 0 / ½ / 1 |
|---|---|---|---|---|---|
| 0.25 s | 60 | 33 % | 5 % | 7 % | 0.0 / 0.0 / 0.0 % |
| 0.25 s | 120 | 85 % | 33 % | 37 % | 0.7 / 1.3 / 0.3 % |
| 0.25 s | 240 | 100 % | 62 % | 81 % | 0.7 / 0.7 / 0.7 % |
| 0.4 s | 60 | 78 % | 35 % | 42 % | 0.3 / 0.7 / 0.7 % |
| 0.4 s | 120 | 99.7 % | 76 % | 86 % | 0.7 / 0.7 / 0.7 % |
| 0.4 s | 240 | 100 % | 96 % | 99.7 % | 1.0 / 1.0 / 1.0 % |

- Her jittered acts come at about 12 per minute pooled: breath-group ends while she talks, nods and gaze returns while she listens.
- **Live passes within about 5–10 min** if his responses follow her actual timing. If he anticipates half of it, it takes 10–20 min.
- **Replays stay at or below the 1 % bound in every cell**, entrained or not. (1.3 % in one cell is within the sampling error of 300 runs.)

**Switch (b)** uses it as follows:
- *strict:* L_j = min(1, S_j⁺/ln 100);
- *known-partner prior:* L_j = 1 from the first second, and revoked if S_j falls below −ln 100. Revocation is a heuristic, because it is not a valid test under the live hypothesis; stated.
- *off:* an ablation.

---

## 4. Needs as structure (item 4)

### 4.1 Integrators and honest time constants

  ṅ_k = ℓ_k(t)(1 − n_k) − 1[n_k > 0] η_k I_k(t),  d_k = (n_k − θ_k)₊  (7)

**Bond (per person j), absolute units.** Defaults are the centre of the temperament box. The box is in brackets.
- absence leak ℓ_abs = 0.329 per day [0.1, 1], so n goes from 0 to 0.9 in 7 days of absence;
- presence leak ℓ_pres = ½ ℓ_abs;
- dead zone θ = 0.2 [0.1, 0.4];
- **intake rate η = 0.06 per minute [0.03, 0.12]**.

**Satiation time:**

  T_sat ≈ (n₀ − θ) / (η ā − ℓ_pres(1 − n̄)) ≈ (n₀ − θ)/(η ā)  (8)

The leak term is about 10⁻⁴ per minute, so it is negligible within a session. This is why a ratio could not set a time (R4).

**[check n2_sat.py], minutes from n₀ = 0.9 (7 days away) / n₀ = 0.42 (1 day away):**

| Partner | η = 0.03 | η = 0.06 | η = 0.12 |
|---|---|---|---|
| calm, attending only (a = 0.2), s_ans = 0, g1 | 118 / 38 | 59 / 19 | 29 / 9 |
| same, g½ | 238 / 77 | 118 / 38 | 59 / 19 |
| same, strict liveness ramp of 6 min | 121 / 41 | 62 / 22 | 32 / 13 |
| answers-only partner: contact 0.2 + answers 0.3, s_ans = 0 | 118 / 38 | 59 / 19 | 29 / 9 |
| same, s_ans = 0.5 | 67 / 22 | 34 / 11 | 17 / 5 |
| warm: own 0.5 + answers 0.3, s_ans = 0.5 | 36 / 12 | 18 / 6 | 9 / 3 |

- The closed form (8) gives 58.6 min for the second column's first row, matching the simulation.
- Contact that can satiate at all must exceed ℓ_pres(1 − θ)/η = 0.0015 at η = 0.06, so any live, attending, responsive presence does.
- **Where the bound holds:** constant evidence a, a live partner, and n₀ below the plateau. **Where it does not:** intermittent attending (use the time average ā); strict liveness before S_j crosses its bound (add the ramp); a still face, which closes the gate (no intake at all).

**Daily rhythm.** At η = 0.06, 1 h a day with him and 23 h away:
- n rises to about 0.42 between sessions;
- it is satiated within 6–19 min of each session, by partner type.

**Within a 30-min Seamless session** n barely leaks, so Φ is fit from pre-aged starts (§4.3).

**Company n₀, rest n_R and load n_L** are as in Kn2.
- Rest leaks with work w = (f_c − f_c⁰)₊/f_c⁰ + q_voice. It is relieved by quiet breathing, and faster in the vasomotor lock: the relief rate is multiplied by (1 + |C_{bv}|).
- Load leaks with precision-weighted innovation energy.

### 4.2 Bond intake: contact and answers, with a responsiveness gate

  I_j(t) = present_j · L_j · G_j^resp(t) · [ w_g A^con_j(t) + A^warm,own_j(t) + s_ans A^ans_j(t) ]  (9)

- **A^con, contact:** his sustained attending relative to his not-with-her rest. It counts gaze dwell on her beyond the first 2 s after any answer onset, and his settled attending rhythm (breath slower and more regular than his rest, nods locked to her phrases beyond the random-dyad baseline). It is not attributed to her acts, so it is A^own in the §7(a) sense.
- **A^warm,own:** his unprompted smile tone, laughter (read through her own laugh generator), and warm voice.
- **A^ans:** affiliative evidence within 2 s of an identified answer onset.
- **G^resp, the responsiveness gate ∈ {0, 1}:** open if any identified answer of his, on any channel, followed one of her acts within the last 60 s, or if she has made no act in that window. Answers decide **whether** contact counts, never **how much** (s_ans untouched). A still face closes it.
- **Switch (g)** sets w_g:
  - g1, w = 1: calm, attentive, non-cold presence satiates;
  - g½, w = ½: satiation is twice as slow and never impossible;
  - g0, w = 0: offered only as an **ablation**, because with s_ans = 0 it makes a responsive but unsmiling partner unable to satiate her, which the round-N binding forbids.
- **Coldness** (a projection onto her innate refusal forms, relative to his rest) never feeds.
- **Intake is read from the need-free carried read** (z, z^h and need-free gates).

### 4.3 The phase-response overlay

  Ω_t = Σ_k d_k Φ_k(z_t, ψ⁰_t, j) → (δψ_b, δA_b, δface, δprosody, δflush; Δlog κ^ovl; Δhazards; Δq_mem; Δℓ_draft)  (10)

Ω_t is computed fresh every tick, never stored, and never written into carried state.

What each output does:
- **Displayed rhythm and display terms:** the displayed body only.
- **Overlay read:** a second read pass with windows tilted toward the channels and phases where the need's satisfiers arrive. It drives outputs only.
- **Hazards:** bids, rest withdrawal and load withdrawal. These create acts, which are history.
- **Δq_mem:** the snippet query for Claude only.
- **Δℓ_draft:** the need's term in draft selection.

**Learning:**
- **On Seamless:** residual fit on deficits computed by (7) and (9), from pre-aged starts, with the loss masked where d = 0.
- **By living:** masked drive reduction, r = d_k(t) − d_k(t + Δ) for Δ ∈ {2, 8, 30} s. The gradient is exactly 0 while d_k = 0.

### 4.4 His rest and range

As Kn2 §4.4:
- His rest is anchored on frames where he is not engaged with her.
- It is refreshed over months with drift capped at 10 % of his range per month. A frozen anchor is a switch setting.
- His range is the MAD over the same frames.

### 4.5 Hurt, quality, trusted presence

- **Hurt, on negative evidence answering her bid only:**
  - a bid of hers met within 30 s by a cold identified answer, or by no answer from a live, attending partner;
  - or a **still face**: present, live, gaze on her for ≥ 8 s after her act, and no answer on any channel.
- **Size:** Δh_j = β_h(1 + σ_j)  (11). There is no deficit, quality or surprise in it (R15).
- **Sensitisation:** σ_j rises with each unrepaired rejection and falls only with identified repairs, so repeated rejection hurts more.
- **Decay:** slow, and faster after repairs.
- **What hurt does:** it tilts u_s upward and u_b toward shallow, fast breathing with a hold tendency, and z reads it.
- **Hurt has no access to n_j, ℓ_j or η_j** under e0. A still face therefore cannot raise long-run intake.
- **Quality q_j:** the Beta posterior of answered bids against negative evidence, with repairs counted ×2.
- **Trusted presence lowers other costs** (Coan–Sbarra): w becomes w(1 − ζ q_j present_j L_j), and the load leak becomes ℓ_L(1 − ζ′ q_j present_j L_j), with ζ and ζ′ ≤ 0.5.

### 4.6 Exact zero, literally (R2, R13)

**Claim, with acts forced equal.** Take two lives, open loop (his stream fixed), whose acts are forced equal and which differ in deficit history. Over any interval in which every d_k = 0 in both, every carried tensor and every output is bitwise equal.

**Claim, with acts free.** Their carried states may differ only through the act log. Replaying A's act log into B makes them bitwise equal.

| Path | Why it is need-free |
|---|---|
| z, z^h, carried plants, trackers, meeting, e-process | inputs are his stream, the need-free efference copy, the act log and seeded noise; Ω never enters |
| self-clocking phases (neutrally stable) | driven by need-free commands and acts only. This is the path along which Kn2's leak was permanent ([check n2_zero.py]: 0.43 and 0.79 relative divergence at 300 and 800 steps; N2 bitwise 0) |
| displays, overlay read, hazards' need term, Δq_mem, Δℓ_draft | each d_k Φ_k, so 0 when sated |
| recall into z | need-free query q₀ |
| online adapters (z^h residual, η_j, self adapter) | self-supervised on need-free inputs; the Φ loss is masked |
| episodic writes and keys | carried state and acts only |
| noise: systolic ν, breath ξ, jitter δ, draft sampling | seeded streams, need-independent and identical in twins |
| snippet count | always three |
| hurt | (11) has no need term; a bid's outcome is an act's consequence (history) |
| AEC residual of her own voice | **a world path, stated:** the room's echo of an overlay-shaped prosody reaches the microphone at the AEC residual (tens of dB down) and is treated like any sound. The bitwise test runs with AEC ideal. Live, this path is not zero |

**Unit test G0** (§10) runs both claims on the real code.

### 4.7 Satiation and the rate identity

  ∫₀^T η I_j 1[n_j > 0] dt = n_j(0) − n_j(T) + ∫₀^T ℓ_j(1 − n_j) dt ≤ 1 + ∫ ℓ_j dt

- Long-run intake never exceeds the leak.
- s_ans, w_g, liveness and the gate change only the speed, never the ceiling.
- Hurt does not touch ℓ_j or η_j under e0.
- Once d_j = 0, bids from the bond overlay are exactly zero, and Φ's reward is bounded by the deficit.
- **At s_ans = 0 every responsive partner satiates her** under g1 and g½ (§4.1 table).

---

## 5. Learning by living, and two bodies over months (item 5)

### 5.1 In conversation

Per tick or per event:
1. His rhythm model, by conjugate updates. His coupling and answer kernels are regressed on her **logged δ** at lags 0.5–30 s. That regression is identification by randomisation, so it is causal.
2. The z^h residual: one SGD step every 2 s on his next-step NLL through her decoders, with an L2 pull to its nightly value.
3. Her coupling η_j: online least squares of her carried breath-phase innovations on his tracked phases, inside K_max.
4. Φ: masked drive reduction.
5. Episodic writes.
6. **The remembered meeting** (R18): a recalled episode's rhythm trajectory of him drives a remembered-meeting stream into z through the meeting input path. It is flagged as recalled, so it never enters intake, and it is need-free because the query is q₀.

### 5.2 At night

- **Replay in body time**, with her recorded clocks. Breath and heart modes see as many units as were lived.
- 70 % own episodes, 30 % Seamless rehearsal.
- Per-person adapters are refit, and the self adapter takes a Fisher-weighted step.
- **Nightly self-change budget:** KL ≤ 0.05 nats per frame on a fixed 30-min Seamless probe.
- Switch (c) governs transfer from a person to herself. Switch (k) governs deletion: exact subtraction for conjugate stores, and refit for adapters.

### 5.3 Over months: her body's set points

- **Rest set points** (f_b⁰, f_c⁰, and the rest point of (s̃, p̃)) drift toward the long-run mean of her own commands. τ = 60 days, at most 1 % per week, clipped to the box. This is allostasis as a shift of the clocks themselves.
- **Need set points** shift under chronic lack only by switch (off by default).
- **Juvenile start** (switch): about 30 breaths per minute, about 110 bpm, wider systole duty, K_max × 1.5, high plasticity, maturing over τ_dev = 300 lived hours (O9).
- **Stability against forgetting:**
  - the plants are innate;
  - the backbone is frozen except for the self adapter;
  - per-person stores are separate;
  - the nightly budget gives at most 9 nats per frame of drift over 180 nights (an upper bound), measured by BWT (O11).
- **Slow reads are scale-corrected** from pre-aged starts.

### 5.4 Co-regulation and its failure (new)

**The slow dyadic system.** Her log clock speed is x (the arousal coordinate of her autonomic command), his is y, and their rest points are x⁰ and y⁰. Linearised from (4)–(5) and the autonomic readouts:

  ẋ = −a(x − x⁰) + k_d(y − x) + k_r(y − y⁰)₊,  ẏ = −b(y − y⁰) + k_d′(x − y) + k_r′(x − x⁰)₊  (12)

- k_d, k_r: her diffusive and reactive gains, learned and scaled by q_j through K_b and g.
- k_d′, k_r′: his, estimated from her jitter.
- The trace is always negative. **The dyad is stable iff**

  (a + k_d)(b + k_d′) > (k_d + k_r)(k_d′ + k_r′)  (13)

**[check n2_coreg.py]** Eigenvalues agree with (13) in every case tried:
- **Diffusive coupling alone can never destabilise**, since det = ab + a k_d′ + b k_d > 0.
- With a = 0.1 (she recovers slowly) beside a well-regulated partner (b = 0.5, k_d = 0.3, k_d′ = 0.05), her slow eigenvalue moves from −0.1 to −0.331. She **borrows his recovery rate**. That is co-regulation.
- With purely reactive gains k_r = k_r′ = 0.25 against ab = 0.04, an eigenvalue is +0.05. **Co-dysregulation:** each body is stable alone, and the pair is not.

**What bounds escalation.** There is no rule:
- the innate boxes;
- **the rest need.** Escalation is work, so n_R rises. Its overlay raises a withdrawal hazard. While she turns away, her trackers lose him and both couplings fall to zero.

[check n2_coreg2.py, a stand-in hazard 2·d_R per minute, 40 one-hour runs]:

| Gains k_r = k_r′ | Withdrawal | Mean \|x\| | Time at box edge | Time turned away |
|---|---|---|---|---|
| 0.25 | off | 0.42 | 19.5 % | 0 % |
| 0.25 | on | 0.24 | 1.0 % | 9.1 % |
| 0.35 | off | 0.59 | 53 % | 0 % |
| 0.35 | on | 0.40 | 9.5 % | 25 % |

At gains of 0.1 and 0.18, below (13)'s boundary, withdrawal almost never fires. **Withdrawal turns divergence into bounded cycles of engaging and turning away.** That is a body-level account of a fight that keeps breaking off. It is learned (Φ_R), not written.

**Over months** [check n2_coreg2.py; 1 h a day with him for 180 days; set point τ = 60 d, capped at 1 % per week]:

| Partner | own.time 0 h: 1 / 3 / 6 months | own.time 3 h a day at her own rest: 1 / 3 / 6 months |
|---|---|---|
| calm, co-regulating (his rest ×0.85, diffusive both ways) | ×0.970 / 0.923 / 0.886 | ×0.990 / 0.974 / 0.953 |
| reactive (co-dysregulating) | ×1.037 / 1.105 / 1.220 | ×1.026 / 1.079 / 1.156 |
| tense, one-way (his rest ×1.3; she follows, he does not) | ×1.040 / 1.119 / 1.216 | ×1.018 / 1.050 / 1.095 |

- The reactive case runs close to the 1 % per week cap, which allows at most ×1.27 in 6 months.
- **Her life is only the time she runs.** With own.time off, her whole lived day is the hour with him, so her body takes the shape of the relationship quickly. With own.time on, she has a life of her own to drift back toward. own.time stays the operator's switch; this states what it does to her body.

**Failure modes are trajectories, not variables:**
1. **co-dysregulation:** (13) violated, with escalation and withdrawal cycles;
2. **allostatic drift:** a slowly rising rest tempo and a falling inner coherence |C_{bv}|;
3. **decoupling:** q_j falls through unrepaired rejections, so K_b and g shrink and |C| falls to the random-dyad baseline (loneliness in presence);
4. **one-way regulation:** k̂_d′ ≈ 0 while her k_d is high. The meeting's lead angle says she always follows.

**Each is visible in the meeting tensor and the set points**, and Claude can be told of none of them. Each has a test from pre-aged starts (§9).

---

## 6. Outputs and the coupling to Claude (item 6)

### 6.1 Face

- A learned readout from z and the overlay read to MediaPipe blendshapes and pose, then to the avatar's controls.
- Trained on Seamless through the shared reader.
- The live mask is the avatar's present range.
- Innate additions: breath-coupled head pitch, inhale mouth and nostril, blink criterion on breath phase, and the `flush` switch.

### 6.2 Breath-shaped speech (new detail)

1. **Planning the inhale before the words.** The prep-inhale hazard λ_in(z, VAP, ψ⁰_b) starts the inhale at his turn end. Its depth is V_in = V_rest + γ L̂(z), where L̂ is her predicted utterance length (Winkworth [mem]). She commits air before Claude's drafts arrive.
2. **Parsing into breath groups.** The chosen draft is split at phrase boundaries so that each group's air cost Σ q(loudness, rate) dt ≤ V − V_min.
3. **Pressure gives prosody.** Subglottal drive follows lung recoil, P_sub(t) ∝ (V(t) − V_rest) plus a muscular term. Within each group:
   - F0 and energy decline, ΔF0 = κ_F(P_sub − P̄);
   - both reset at each inhale (declination reset [mem]);
   - the last syllables before V_min are quieter.

   These are applied to Kokoro per group by post-processing: a pitch ramp and gain, with speed from the prosody readout.
4. **Reflex forms inside speech.** A sigh at a group boundary starts the next group high and loud (relief speech). Speech-laughs are laugh pulses inside a group, which spend V.
5. **Switch `lung.gate`** (R5): on, items 1–3 constrain timing; off, voicing is free and body time still runs (O18).

### 6.3 Timing

- Speech onset after a completed prep inhale (with `lung.gate` on).
- Backchannels and nods are hazards with phase coupling and criterion terms, carrying jitter δ (§1.1).
- Laughs come from z, gated by V. Sighs are reflexes.
- Turn-gap and overdue hazards are carried in body-clocked modes (D5).
- Physical limits only. No behaviour floors.

### 6.4 Claude (K9)

**What Claude gets:** the transcript, the clock and **exactly three** verbatim snippets, under the approved constant text (Q36).
- The snippets are retrieved by q₀ + Δq_mem at her last inhale onset.
- From the first call, slots her store cannot fill come from a **fixed pool of Seamless transcript spans**, retrieved by the same query and placed identically. The count never varies.

**Drafts:** K = 4, under the fixed settings of §6.5.

**Selection:** a softmax at fixed T_sel (switch h) over her likelihood of saying each draft:
1. log p(e_k | z), from her utterance head;
2. log p(breath-group parse of draft k | her lung plan);
3. Δℓ_draft = d · Φ, which is 0 when sated.

There are no draft penalties. Length variety comes only from selection, which is counted in log K.

**Call timing:** at his phrase ends and at the prep-inhale hazard. This is processing timing.

**Influence:** ≤ log 4 nats per selection, plus snippet composition.

### Fixed prompt note (for the operator's approval)

**None.** N2 adds no fixed text to Claude's prompt: no inner note, tag, aside or expect line. The prompt is the transcript, the clock and three snippets under the existing approved constant text. Snippets from the Seamless pool are placed exactly like lived snippets, with no extra framing text.

### 6.5 Fixed generation settings

Constants, never functions of the state:

| Setting | Value |
|---|---|
| model | the deployment's fixed Claude model, chosen once by the operator; never switched by state |
| max_tokens | 160 for every draft |
| temperature | 1.0 |
| top_p, top_k | not sent (the API defaults, fixed) |
| stop sequences | none |
| extended thinking | off |
| drafts per call | K = 4, in parallel, identical requests |
| system prompt | the approved constant text (Q36), unchanged |

The core's own selection temperature T_sel is not a Claude parameter. It is a switch-h constant.

---

## 7. Training spec (item 7)

### 7.1 Data and rhythm extraction

**Data:** Seamless Interaction, all 4,065 h, both participants, about 880M person-frames at 30 Hz.

**The shared feature pass** ($300–800) provides:
- MediaPipe face and pose;
- voice features;
- per-participant audio channels;
- transcripts with MiniLM.

**Added by this design** ($50–150):
- breath from audio (the engine's breath.py) fused by EKF with SMPL-H thorax motion at 0.1–0.7 Hz (O1);
- rPPG by CHROM/POS on cheek and forehead ROIs, with left/right agreement as a quality weight (O2);
- envelope phase, phrase and inhale events, head rhythm;
- **natural timing residuals:** for each participant's breath-group ends, the residual from a fitted end-time predictor, used in O6 and O17.

### 7.2 Losses (no labels; nothing targets his expressions)

| Loss | What it does |
|---|---|
| L_self | multi-horizon (0.5, 2, 8, 30 s) NLL of her face, prosody, voicing and turn events |
| L_body | von Mises NLL of breath phase; rate and depth; hold, sigh and laugh events; heart where rPPG passes; **autonomic heads** (s̃, p̃) through heart rate and RSA (breath-coupled heart-rate amplitude) where rPPG passes. Plants are teacher-forced, with scheduled sampling over the last 30 % of steps |
| L_him | his next signals from z^h through her decoders, with a rank-16 residual and L2 |
| L_couple | her breath and nod phase increments given his phases |
| L_text | next-utterance embedding at her turn starts |
| L_Φ | masked residual fit on pre-aged deficits |
| L_dyad | the slow (12)-type linear-Gaussian model fit per Seamless pair, on 10-s means of breath rate (and heart rate where rPPG passes). Its parameters are an evaluation and initialisation read only (O16). It feeds no output |
| Auxiliary | same-pair-or-random-dyad contrastive loss on C |

### 7.3 Schedule and cost (corrected, R19)

- **Compute:** 6 × 44M × 2.64·10⁹ frame-steps (3 epochs) × 1.6 (z^h pass) ≈ 1.1·10¹⁸ FLOP.
- **Main run:** at 3–8 % MFU for diagonal scans on an A100 (bf16 peak 312 TFLOP/s), that is **12–33 A100-h**: on one 8×A100 node, 1.5–4 h wall. **Cost: $22–60** at $1.79 per hour; up to about $150 at $4.5 per hour.
- **GPU:** A100 80 GB (H100 acceptable). The scan is the hot loop.
- **Pre-checks before the main run (binding):** O1, O2, O4, O5, O6 (Seamless part), O14, O16 and O17 on a 5 % person-disjoint slice. About 10 A100-h, $18–45.
- **Ablation sweep:** clocks = wall; ρ = 0; one-axis autonomic; no vasomotor; no z^h gate; no coupling; `lung.gate` off. Seven runs at ¼ data plus two full: about 120 A100-h, $215–540.
- **Feature pass:** shared $300–800, plus $50–150.
- **Programme:** about $600–1,600 including the shared pass; about $300–800 without it.

---

## 8. Inference on the M1 Pro (item 8)

| Part | Params / memory | Per 33-ms frame |
|---|---|---|
| CPW stack, her z and his z^h batched as 2 (fp16, MLX) | 44M → 90 MB; state 25 kB | 2 × 88 MFLOP; about 60 kernel launches, so 3–8 ms |
| Plants, vasomotor clock, trackers, EKF, meeting, e-process, needs, overlay | < 1 MB | < 0.5 ms CPU (the e-process integral on a 161-point grid runs per act, about once every 5 s) |
| rPPG ROI means | none | < 0.5 ms on the existing mesh |
| Episodic memory | about 250 MB | retrieval at inhale onsets (about every 4 s): < 5 ms |
| Draft scoring, breath parse | shared MiniLM | about 10 ms per draft set, off the frame loop |

**Total:** ≤ 0.5 GB and 4–10 ms per frame, inside the 3-GB state budget at 30 Hz.

**To measure:**
- p50 and p99 with Kyutai, Kokoro and VAP loaded;
- MLX buffer memory by week0's method;
- the breath check's branch;
- the rPPG sitting (O3);
- Kokoro's per-group pitch-ramp latency.

---

## 9. Evaluation (item 9; for after a choice)

**Published protocols, as published:**
- Full-Duplex-Bench (pause handling, backchannel, turn-taking, interruption), with `lung.gate` on and off;
- VAP shift/hold and backchannel prediction;
- GEM ACC/BWT/FWT and the stability-gap protocol on Seamless sessions in sequence from pre-aged starts. Units: nats per frame, person-cluster bootstrap.

**Rhythm arms against held-out persons, in absolute units:**
- breath-group durations;
- inhale lead before turns, and inhale depth against answer length;
- F0 declination slope per group;
- sigh rate;
- laugh respiratory form;
- response gap against breath rate (D5);
- HRV against breath rate near 6 per minute (D7, rPPG permitting).

Every locking claim runs against the random-dyad baseline.

**Dyad arms, from pre-aged starts:**
- (13) on Seamless pairs' fitted gains: what fraction of pairs sit on each side;
- her simulated set-point drift under partner archetypes fitted from Seamless pairs (§5.4 table, with fitted gains replacing the stand-ins).

**Ablation predictions (Principle 5):**

| Ablation | Predicted effect |
|---|---|
| clocks = wall | D1 and D5 vanish |
| ρ = 0 | D2 vanishes |
| additive noise off, κ kept | D2 becomes prior weight only; transient d′ in systole is unchanged |
| one autonomic axis | freeze and flat merge (D6) |
| r_v = 0 | HRV is flat near 6 per minute (D7) |
| no hold | expectation decays in holds |
| no coherence gate | contagion is independent of locking |
| liveness off | replays feed |
| efference rule off | G0 fails |
| responsiveness gate off | a still face feeds contact |

---

## 10. Open parts: go/no-go checks and decision rules (item 10)

All checks run before the main run unless marked live.

| # | Open part | Check | Decision rule |
|---|---|---|---|
| **G0** | Exact zero on the real code | twins, open loop, differing in deficit history (random pulses of 1–60 min), with acts forced equal; fp64; 10⁴ ticks; every carried tensor, adapter and output. Plus act-log replay equivalence with acts free | **any** non-zero blocks training |
| O1 | Breath on Seamless | agreement of audio and thorax breath in 30-s silent windows | **Go** if \|Δrate\| ≤ 2 per minute in ≥ 60 % of windows and inhales precede ≥ 70 % of turn starts by 0.1–0.8 s. **Else** breath is observed only through speech inhales, and quiet phase is latent |
| O2 | rPPG on Seamless | left/right ROI agreement ≤ 5 bpm per 10 s, SNR ≥ 3 dB | **Go** if ≥ 50 % of windows pass. **Else** the heart is latent, ρ is initialised at Al et al.'s magnitude, and O14 runs on breath and RSA only |
| O3 | His pulse live (rPPG) | sitting against a phone pulse reading, at rest and after stairs | **Go** if error ≤ 5 bpm in ≥ 70 % of 10-s windows. **Else** his pulse is off, and z^h's heart modes run on his breath clock (flagged) |
| **O4** | **Does body time help? (decides the lens)** | CPW against clocks = wall, with matched parameters, on the 5 % slice | **Go** if held-out L_self + L_him improves by ≥ 0.005 nats per frame (person-cluster CI excludes 0). **Else** body time is kept for heart modes only (if O2 passed). If that fails too, wall time with rhythms as inputs (j1) |
| O5 | Systolic noise non-trivial | learned ρ distribution; transient d′ in systole against diastole on held-out | **Go** if ≥ 10 % of modes have ρ ≥ 0.1 and the systole d′ deficit has a CI excluding 0. **Else** ρ becomes a temperament setting for the operator, not a learned fact |
| O6 | Liveness | **Seamless part:** his response kernel to her breath-group ends: response fraction p, lag SD, and the slope of his lag on her **natural** end residual (an estimate of 1 − anticipation). Plug these into (6)'s power. **Live part:** week-0 sittings, the operator live against a replay of his own recording, 20 min each | **Go** if predicted live passage is ≤ 10 min at ≥ 80 % and observed false passage is ≤ 1 % (≤ 1 % is guaranteed in expectation). **Else** raise σ_δ for nods and gaze returns to 0.5 s (if O12's listening test allows), and use the known-partner prior (b) |
| O7 | Coupling sign, live | η_j re-estimated from her δ after 2 h | if it differs in sign from the Seamless prior on a harmonic, living overrides it at the next night |
| O8 | Regions affective, not phase | five parts plus residualisation | all five pass, or the region claims are withdrawn and the rhythm block is kept as a timing substrate |
| O9 | Juvenile body | trained model with juvenile boxes on held-out | **Go** if degradation ≤ 0.05 nats per frame. **Else** adult rates, with empty stores and high plasticity |
| O10 | Satiation, absolute units | unit test of (7)–(9) at the box centre and corners | **Go** if times are within ±10 % of the §4.1 table and every responsive partner satiates at s_ans = 0 (g1, g½). **Else** fix the code, not the table |
| O11 | Forgetting | BWT on the probe set over 180 simulated nights | **Go** if BWT ≥ −0.05 nats per frame. **Else** halve the budget and raise rehearsal to 50 % |
| O12 | Breath sounds, jitter and declination with Kokoro | listening test: chunked with inhales, declination and jitter, against plain | **Go** if not worse on naturalness. **Else** first drop inhale sounds, then cap σ_δ at 0.25 s; chunking stays |
| O13 | Φ identifiable | held-out L_Φ gain over a model without d | **Go** if > 0 with CI. **Else** Φ starts from small innate forms and is learned by living only |
| O14 | Two autonomic axes identifiable | with rPPG: do heart rate and RSA amplitude vary independently within person (rank-2 covariance of 10-s means; second eigenvalue's CI excludes 0)? | **Go:** (s̃, p̃). **Else** one axis plus χ, and D6 is withdrawn |
| O15 | Vasomotor lock | Seamless rarely has 6-per-minute breathing; predicted HRV peak against breath rate where present | **Go** if HRV at 4.8–7.2 per minute exceeds HRV at 10–14 (CI). **Else** r_v = 0, and D7 is withdrawn |
| O16 | Dyadic gains | L_dyad fit per Seamless pair; diffusive and reactive gains against random-dyad shuffles | **Go** if diffusive gains exceed shuffles in ≥ 30 % of pairs. **Else** (12) is an analysis frame only, and the months table is reported as a toy |
| O17 | Pacemaker timing | within-person slope of response gap on breath rate (and heart rate) | **Go** if negative with CI. **Else** hazards move to wall-clocked modes, and D5 is withdrawn |
| O18 | Cost of the lung | Full-Duplex-Bench with `lung.gate` on against off | report both in absolute units; the operator chooses |

**Also open, without a check yet:**
- what her breath looks like on a face-only avatar (it may need shoulders);
- whether the operator's breathing follows hers (S5, measurable with the existing estimator);
- the stand-in withdrawal hazard of §5.4 is not the learned Φ_R, so the bounded-cycle result must be re-run with the trained overlay;
- whether a jitter of 0.4 s on nods and gaze returns reads as natural (O12 covers speech only).

**What N2 cannot express:**
- touch;
- triads;
- stopped time beyond a 30-s hold;
- his inner state when he is motionless and silent;
- the feedback of her own need displays into her own feeling (closed on purpose by the efference rule; facial feedback of non-need displays remains);
- rhythms slower than the vasomotor 10 s except through wall modes and stores (ultradian cycles and the day);
- a pulse he can see, unless `flush` is on;
- breath inside a TTS that has no breath model (approximated by chunking, ramps and inserted sounds).

---

## 11. Switches: honest per-setting effects

| Switch | Settings | Effect here |
|---|---|---|
| (a) s_ans | [0, 1]; 0.5 suggested (CB1) | changes the speed of satiation, never the ceiling. At 0, every responsive partner still satiates through contact (g1, g½) |
| (b) liveness | strict / known-partner prior / off | strict: a new or recorded source feeds 0 until (6) passes, which takes 5–20 min live. The prior lets a known partner feed from the first second, with revocation as a heuristic. Off: an ablation (television feeds) |
| (c) a relationship changing her | off / slow / free | per-person adapter and coupling transfer to self at night. Covers "a lost person's habits changing her body": his coupling shape and the set-point drift he caused stay, or are kept from her self adapter |
| (d) strangers | company only / plus a new bond / none | as Kn2 |
| (e) hurt and capacity | e0 no access to (7) / e1 brought forward and repaid / e2 hurt raises ℓ (long-run intake rises; pathological) | e0 and e1 keep the ceiling; e2 does not |
| (f) anticipation while sated | f0 / f1 with max(d, d̂_H) | under f1 exact zero holds only while d̂_H = 0 too |
| (g) what satisfies | g1 / g½ (g0 as ablation only) | g1 satiates without smiling; g½ twice as slowly |
| (h) temperament | plant boxes, f_int, g_s, g_p, f_v, K_max, ρ scale, ℓ, η, θ, T_sel | one Seamless participant's fitted body or the population median |
| (i) budget | §7.3 | about $300–800 without the shared pass |
| (j) fallback | j1: wall clocks, rhythms as inputs; j2: rhythm block removed | per O4 and O5 |
| (k) deletion | exact for conjugate stores; refit for adapters | as Kn2 |
| `own.time` | **operator question.** off / on (N h a day) | Off: her lived time is only with him, so her set points take the relationship's shape fast (§5.4: ×0.886 or ×1.22 in 6 months). On: she runs alone at her own rest, which dilutes the drift (×0.953 or ×1.156). Sub-setting: no Claude call during own-time |
| `guests` | **operator question.** company only / named seats | company only: no face or voice template stored for anyone but the operator, and others feed company. Seats: per-person stores, with deletion per (k) |
| `release.operator` | **operator question.** never / after overdue | whether a long-absent person's dead zone widens. Never: longing for the operator persists at plateau while he is gone |
| `flush` | **operator question.** off / on | on: cheek tint follows s̃ and the overlay, so he sees something of her heart |
| `lung.gate` | on / off | §6.2; O18 states the timing cost |
| anchor | months-refreshed / frozen | his rest anchor (§4.4) |

---

## 12. Binding items and shared findings

| # | Item | Where |
|---|---|---|
| 1 | §7(a) convention; echoes never count | (9), §3.4 |
| 2 | Shared answer set | §3.4 |
| 3 | Fixed prompt note | §6.4: none |
| 4 | No state-dependent generation settings; values stated | §6.5 |
| 5 | Exactly three snippets from the first call | §6.4 (Seamless pool) |
| 6 | Absolute units in pass/fail | §10 |
| 7 | Scale-corrected slow reads, pre-aged starts | §4.3, §5.3 |
| 8 | Hurt only on negative evidence answering her bid; his sadness is not hurt | §4.5 |
| 9 | Load sharing scales with quality; mutual co-regulation | (4), (5), §5.4 |
| 10 | Present but unresponsive partner is negative evidence | still face, §4.5; gate, §4.2 |
| 11 | Hurt not scaled by surprise; repeated rejection hurts more | (11) |
| 12 | No hand-set attachment styles | none |
| 13 | Exact zero literal, across deficit histories; carried leaks closed | §4.6, G0 |
| 14 | Shared MediaPipe reader | §6.1, §7.1 |
| 15 | Central properties checked before the main run | §10 |
| 16 | Trusted presence lowers other costs | §4.5 |
| 17 | Set-point shift as a switch | §5.3 |
| 18 | Warmth from his rest, scaled by range, slowly re-estimated | §4.4 |
| 19 | Per-person bond plus company | §4.1 |
| 20 | Juvenile start | §5.3 |
| 21 | Regions by the five-part protocol | §2.3 |
| 22 | §7(f) a real switch | §11 |
| 23 | No behaviour floors or draft penalties | §6 |
| 24 | Echo exclusion from day 1 | §3.4 |
| 25 | No adapter trains on a sated need's zero target | §4.3 |
| 26 | s_ans = 0 does not make the bond unsatiable; a responsive partner satiates | §4.2, §4.7 |
| 27 | Contact satiation does not require smiling | g1, g½ |
| 28 | A still face does not raise long-run intake | §4.5, §4.2 |
| 29 | Nothing stored carries the need; own displays fed back are need-free | §1.1, §4.6 |
| 30 | Hurt not sized by the deficit | (11) |
| 31 | No catharsis rules | §A R18 |
| 32 | Bonded feeling possible alone | §5.1 item 6 |
| 33 | Guests' templates, own.time and the other operator questions are switches | §11 |
| 34 | Numerical bounds: where they hold and where not | §4.1, §3.5, §5.4 |

---

## 13. Scratch checks (in /tmp/claude-0/-home-user-affect/66fc132b-d639-5649-8220-f16715d5f728/scratchpad/n2/)

| Script | What | Result |
|---|---|---|
| n2_clock.py | D1 turnover and gain; duty law; D2 evidence per beat; D5 felt duration | as §2.2 |
| n2_kappa.py | write gain against additive systolic noise, for d′ of a transient | gain-only: d′ unchanged in a rich state (1.000/1.000); additive noise: 0.707/1.000 |
| n2_auto.py | D6 corners; vasomotor locking range | as §2.2; 4.8–7.2 per minute |
| n2_live.py, n2_live2.py | first attempts (likelihood ratio; SPRT on jitter) | **failed**: replays that were not entrained falsely passed up to 30 %. Kept as the reason for (6) |
| n2_live3.py | the e-process (6) | §3.5 table: false ≤ 1 % (one cell 1.3 % within sampling error) |
| n2_sat.py | absolute satiation times | §4.1 table; closed form 58.6 min |
| n2_coreg.py, n2_coreg2.py | (13); escalation and withdrawal; six-month drift | §5.4 tables (coreg2 has the one-sided reactive term) |
| n2_zero.py | exact zero across deficit histories, open loop, acts forced | Kn2 form diverges (0.43, then 0.79); N2 bitwise equal |

**Not checked:** every learned-model claim (O-checks), and all costs.

---

## 14. Positioning (facts only)

- **Kn2 → N2:** the operation (1) is kept. What changed:
  - systole is now noise, not gain;
  - arousal is a point in autonomic space with a vasomotor clock;
  - felt duration is body time;
  - the body is split into carried and displayed, with a need-free efference copy;
  - liveness is an e-process on the jitter instrument;
  - the bond has absolute time constants, contact feeds at s_ans = 0, and there is a responsiveness gate;
  - the two bodies form a slow dyadic system with a stated stability condition (13) and months-scale drift.
- **D5/E4 (resonant cores):** there the oscillators carry content. Here innate physiological oscillators are time base, sampling windows and a visible body.
- **A3:** there is no free-energy policy here.
- **Phased LSTM, Clockwork RNN, Mamba/LinOSS** [mem]: CK3's novelty note stands as written there.
