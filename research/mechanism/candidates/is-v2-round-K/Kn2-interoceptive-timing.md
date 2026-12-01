# Kn2. The Clocked Body: interoception in time

IS-v2 round K, new lens. Written 2026-12-01 under round-K/00-brief.md. That brief binds: round I's and round H's "Binding"; round E's items 1–4; pre-s7-fixes.md with its addendum (the shared answer set); the shared findings of rounds C–G in candidates.md; the round-H findings listed in round-K/00-brief.md. It also binds problem-internal-state-v2.md (all decisions), problem-internal-state.md, brief.md Principles, constraints.md (as annotated), round-A/00-designer-brief.md (ten items, Addendum 2) and round-B/00-brief.md §3 item 3.

**Lens.** Her body has two innate rhythms: a simulated heart and a simulated breath. They are physical forms, not labels.
- **They are the clock of her inner state.** Part of the latent runs in heartbeats, part in breaths, and the rest in seconds.
- **They gate perception.** Each heartbeat closes a window of discrimination, and the breath tilts what is taken in.
- **They gate expression.** She speaks only on the out-breath, inhales before she talks, laughs with her lungs, and sighs by reflex.
- **She reads him the same way.** She tracks his visible rhythms (breathing, speech rhythm, head motion, optionally his pulse) with copies of her own rhythm generators. How his rhythm meets hers is a channel of its own.

**Repository notes this file cites (opened):**
- research/al-2020-heart-brain-somatosensory.md: cardiac phase changes d′, not criterion. Detection is lowest 200–400 ms after the R-peak. The effect is larger when one's own heart is more regular. Heartbeat-evoked amplitude moves the criterion.
- research/allen-2022-cardiac-active-inference.md: visual likelihood precision is set by inferred cardiac phase, and arousal adds systole. Threat expectation rises about 5 % on each systole. Simulations only; hand-named states.
- research/new-core-search-4-synthesis.md, Direction 3, closed there: "body-clocked sampling of the partner". It was closed as a known pattern (state-dependent observation noise), and because precision-seeking would entrain her rhythm to his, which at the time was a copy attractor. It also kept two rules: every precision route must say whether it moves sensitivity or criterion, and zero-lag synchrony may not credit a design with coupling.
- research/golland-2019-zygomatic-synchrony.md: the real-minus-random-dyad excess is about 0.14. There is no coupling without a shared driver, and the lag is 0.48 s or 1.75 s by context. Heart-rate synchrony is 0.17 against 0.12. Use the random-dyad control.
- research/levinson-torreira-2015-turn-taking-timing.md: the inhale is planned for long responses and starts at the other's turn end. Gaps run 0–300 ms. Coupling is complementary, not imitative, in turn-taking.
- research/gothard-2014-amygdalo-motor-facial.md: amygdala and midcingulate neurons fire in phase with the cardiac and respiratory cycles. Perception of emotional faces depends on cardiac phase (Gray et al., as cited there).
- research/seth-2013-interoceptive-inference.md: false cardiac feedback raises salience. A virtual hand pulsing with one's own heartbeat raises ownership.
- research/mechanism/notes/petzschner-2021-computational-models-interoception.md: estimator, regulator and forecaster are separable, and drive equals surprise. It has no social case.
- research/mechanism/notes/tschantz-2022-interoceptive-control-active-inference.md: valence = −dF/dt.
- research/mechanism/notes/sweep-2026-12/SYNTHESIS.md item 6: damped oscillator banks and complex-diagonal SSMs carry phase.
- research/mechanism/notes/coan-sbarra-2015-social-baseline-theory.md: load sharing is proportional to the partner's resources, with self–other overlap for familiar others only.
- research/mechanism/notes/liu-dulac-2025-hypothalamic-social-need-satiety.md: the deprivation plateau is about 5 days, and touch satiates. These are mouse values; the timescales here are temperament (switch h).
- research/mechanism/notes/round-B-mem-citations-check.md: rejection-sensitive people "anxiously expect, readily perceive, and overreact".
- engine/boundary/breath.py and tools/week0/breath.py; research/build/spec.md, M1 check 6. The engine already measures **his** breathing from the microphone at 10 Hz: rate from breath-band envelope autocorrelation, a hold detector, and depth relative to his own trailing 10 minutes. It is used on, in mutual silence only, or off, by a measured branch.

**[mem], not checked here:**
- Garfinkel et al. 2014: fearful faces are judged more intense and detected better at systole. The sign is opposite to Al et al.'s somatosensory d′, so the effect is channel-specific.
- Zelano et al. 2016: nasal inspiration aids fear recognition and memory.
- Grund et al. 2022: people align inspiration to expected stimulus onsets.
- Bazett's QT ≈ 0.4·√RR s.
- Respiratory sinus arrhythmia (RSA) as vagal coupling.
- Vlemincx et al.: sighs reset respiratory variability and accompany relief.
- McFarland 2001 and Rochet-Capellan & Fuchs 2014: breathing in dialogue, with partners' inhales aligned to turn exchanges.
- Stankovski et al. 2017: coupling functions.
- Feldman: bio-behavioural synchrony in parent–infant dyads.
- Wilson & Wilson 2005: turn-taking as coupled oscillators. Levinson and Torreira argue against it; that is in the note above.
- Remote photoplethysmography (rPPG) from face video: feasible at a few bpm on still, uncompressed faces, and degraded by compression and motion.

**Scratch checks** (numpy, outside the repository, in /tmp/claude-0/…/scratchpad/kn2/chk.py; not evidence about people):
- the duty-cycle law;
- clocked-mode turnover;
- the liveness test's power under a stated assumption.

Values marked [scratch] come from them.

---

## 0. The core in one page

**The operation: a clocked, phase-gated write (CPW).** The latent is a stack of complex-diagonal recurrent modes. Each mode m belongs to one clock r(m) ∈ {c (heart), b (breath), w (wall)}:

  h_{m,t} = exp(Δs_{r(m),t} · λ_m) · h_{m,t−1} + Δt · κ_m(ψ_t) · B_m ε_t  + Δt · β_m(ψ_t) · 1_m,   λ_m = −α_m + iω_m  (1)

- **Δs_r** is the step in **body time**: Δs_c = f_c(t)Δt / f_c⁰ (beats at rest-normalised rate) and Δs_b = |ψ̇_b(t)|Δt / (2π f_b⁰) (breaths). Δs_w = Δt.
  - Decay and rotation run in body time.
  - Writing runs in wall time.
- **ε_t = u_t − û_{t|t−1}** is the innovation of everything she takes in, predicted from her own state. That includes her own voice and face, so her own echo is predicted and cancelled from the first day by an innate path (§3.4).
- **κ_m(ψ)** is a per-mode **precision gain** set by the phases of her own heart and breath, ψ = (ψ_c, ψ_b). It moves **sensitivity** only.
- **β_m(ψ)** is a separate, signed, per-channel **criterion offset** on event detectors. It moves **bias** only. This is Al et al.'s dissociation, as required by new-core-search-4.
- **Arousal is not a variable.** It is f_c and ψ̇_b: how fast her two body clocks run. They are set by learned autonomic readouts of her own state, inside innate physiological bounds.

**What follows from (1), by derivation (§2.2):**

1. **Arousal shortens memory without changing transient gain.** A mode's wall-clock half-life is ln2 / (α_m ν_r), where ν_r is the clock's speed relative to rest. Its sustained gain to a held input is 1 / (α_m ν_r). Its initial slope to a new input is unchanged. A fast body clock reacts to change and lets nothing build. A slow one accumulates.
   - [scratch] For a breath mode with α = 0.2 per breath: at 12 breaths/min the half-life is 17 s and the gain 25; at 30/min it is 7 s and 10.
2. **Arousal costs precision.** Systole lasts about 0.4·√RR s (Bazett [mem]), so the fraction of wall time in systole is D(f_c) = 0.4·√f_c. Precise time per beat falls faster than beats rise.
   - [scratch] The precise fraction is 0.60 at 60 bpm, 0.51 at 90 bpm, 0.43 at 120 bpm and 0.37 at 150 bpm. Precise time per beat is 0.60, 0.34, 0.22 and 0.15 s.
   - So an aroused agent integrates less evidence about him per unit of her own body time, and her prior carries more weight. Allen et al.'s "threat expectation rises in systole" appears here without a threat variable.
3. **A held breath stops breath time.** During a hold, ψ̇_b = 0, so the breath-clocked modes neither decay nor rotate. They integrate exactly. The moment is literally held until she breathes again, and physics bounds it: a hold cannot outlast the innate pressure limit (§1.1).
4. **Her inner tempo is her body's tempo.** The rotation frequencies ω_m of breath- and heart-clocked modes are per body unit. Every expected rhythm in her (turn beat, nod beat, phrase beat) speeds up and slows down with her body clocks.

**Reading him.** She runs her own rhythm generators (shared weights) as trackers of his breath, speech syllable and phrase rhythm, head motion and, if it passes its check, his pulse. She also runs a **second copy of the clocked latent, z^h**, on his inferred clocks and fed his signals, through her own body's decoders. Two things come out of this:
- **The meeting:** a complex coherence tensor between each of her rhythms and each of his, at three time scales. Its magnitude is locking; its angle is who leads.
- **Contagion** from z^h into her z, gated by that coherence.

**Needs.** Bond (per person j, plus company), rest and load are innate integrators with dead zones. They act only through a **memoryless phase-response overlay**: a learned field over (z, ψ) that tilts her **displayed** rhythms, her precision windows for the **overlay read** of him, her action hazards, her memory query and her draft choice, each multiplied by the deficit. No carried quantity ever sees a need. Exact zero is therefore literal (§4.6).

**Bond intake** is his affiliative signals read through her body. Under switch (g), calm attentive presence counts without a smile. Intake is taken only while he is present and live. **Liveness** is tested by whether his turn starts and backchannels track the ends of her breath groups, which her logged breath jitter randomises (§3.5).

---

## 1. The state (item 1)

### 1.1 Her body rhythms: innate forms

All constants below are innate physical limits or forms. Values inside the boxes are temperament (switch h), fitted per Seamless participant and chosen for deployment by the operator.

**Breath plant B = (ψ_b, V, mode, S, P_hold).**
- ψ_b ∈ S¹ is breath phase: inhale on [0, π_in), exhale on [π_in, 2π). V is lung volume above residual, in litres-equivalent, normalised to vital capacity [0, 1].
- **Modes.** These are innate motor programs. The latent selects among them through hazards (acts), never through rules.
  - **quiet:** ψ̇_b = 2π f_b(t), with f_b = f_b⁰ · exp(clip(u_b(z) + ξ_t, ±ln 2.5)), so 5–40/min. The inhale fraction is about 0.4. V(ψ) follows a smooth innate volume curve with depth A_b = A_b⁰ · exp(clip(a_b(z), ±ln 3)).
  - **speech:** the inhale is fast (0.25–0.6 s, depth set by the planned breath group: Levinson–Torreira's longer-answer inhale). The exhale is slow. Then dV/dt = −q(loudness, rate) while voicing. **Voicing is physically possible only while ψ_b is in exhale and V > V_min.** When V reaches V_min the breath group must end: an innate limit, not a behaviour rule.
  - **hold:** ψ̇_b = 0. An innate pressure P_hold accumulates, dP/dt = 1/τ_P, and the hold-release hazard is λ_rel = λ₀ exp(P/P₀). A hold cannot outlast about 30 s.
  - **laugh:** an innate respiratory pattern generator emits exhalation pulses at 4–6 Hz with voicing, consuming V. It cannot start below V_laugh.
  - **sigh:** an augmented breath (about 2× depth) by reflex. Sigh debt S integrates shallow breathing, dS/dt = (A_ref − A_b)₊/τ_S − (sigh resets S to 0), with hazard λ_sigh = λ_s exp(S/S₀). Sighs cannot fire while voicing. This is a reflex of the lung plant (Vlemincx [mem]: sighs reset variability). It acts on the body, not on choices.
- **ξ_t is her innate breath jitter:** an AR(1) process, coefficient of variation about 15 % breath to breath. It is **seeded, logged and independent of every need**, and it is the instrument of §3.5.

**Heart plant H = (ψ_c, f_c).**
- ψ̇_c = 2π f_c(t), with f_c = f_c⁰ · exp(clip(u_c(z), [−ln 1.3, ln 2.2])) · (1 + ε_RSA(z) sin ψ_b), so about 45–150 bpm.
- RSA amplitude: ε_RSA ∈ [0, 0.12], an innate box, learned position.
- **Systole window:** s(ψ_c) = 1 on the phase arc from the R-peak to 0.4·√(1/f_c) s later, smoothed by a von Mises edge. The pulse-arrival bump (200–400 ms after R, Al et al.) is the peak of the noise term below.

**What the body shows.** The heart is invisible to him. The breath is visible and audible:
- head pitch and neck move by k_V·V̇ (innate small coupling);
- nostrils and lips part at a fast inhale;
- an inhale sound is inserted in voice gaps from an innate breath-noise source, about 30 dB below speech (research/pipelines/checks.md measured Ming's breath events at that level);
- sigh and laugh have their own audible forms.

### 1.2 Body time and the clocked latent

- **Backbone.** L = 6 CPW layers with d_model = 640. Each layer has 256 complex modes: 64 heart-clocked, 96 breath-clocked and 96 wall-clocked.
  - The modes are split by clock, not by function. Training decides what each holds.
  - Each layer is: gated input projection → CPW (eq. 1) → output projection → SwiGLU MLP, as in Mamba-3/LinOSS-style blocks with a data-dependent rotation (SYNTHESIS 6).
- **Wall-clocked mode half-lives** are initialised log-uniform from 0.3 s to 20 min. Breath modes cover 1–60 breaths, and heart modes 1–200 beats.
- **Precision gain:**

  κ_m(ψ) = 1 / (1 + ρ_m · π(ψ_c; f_c) + Σ_{k=1,2} (a_{mk} cos kψ_b + b_{mk} sin kψ_b)₊-bounded)  (2)

  - π(ψ_c; f_c) is the innate pulse-noise profile: a von Mises bump at 0.3 s after R, width 0.1 s, inside the systole window.
  - ρ_m ≥ 0 is learned per mode, so some modes are immune.
  - The breath terms are learned with a weak innate prior: inhalation more sensitive (Zelano [mem]).
  - κ ≤ 1 always. Equation (2) is an observation-noise ratio, R(ψ)/R₀, so it lowers d′ and leaves bias alone.
- **Criterion offset:** β(ψ) = Σ_k (c_k cos kψ_c + d_k sin kψ_c + e_k cos kψ_b + g_k sin kψ_b), per event channel (onset, nod, laugh, turn end, his smile onset). It is signed, so Garfinkel's systole enhancement for threat-like face change [mem] and Al's systole loss for faint touch can both be learned.
- **One more slow, signed criterion variable**, the **allocation** χ ∈ [−1, 1] (inner versus outer). It is a learned readout of slow wall modes and acts additively on all event criteria, after Al's heartbeat-evoked-potential effect. It is a body readout, not a named state; it is bounded and ablatable.

**Self-clocking loop.** z sets u_c and u_b, which set the body clocks, which set how fast z runs. Bounded clips keep ν_r ∈ [0.4, 2.5], so (1) stays a contraction for every α_m > 0 except during a hold. During a hold the breath modes have modulus 1 for at most about 30 s, and their growth is bounded by 30 s × ‖B ε‖_max. This is the only "arousal spiral" in the design. It is bounded by physics and visible as trajectories (§2).

### 1.3 Him, read with her own generators (§3 in detail)

- **Rhythm trackers.** One per rhythm of his:
  - breath, from the existing 10-Hz microphone estimator, plus upper-body motion when the page sends it;
  - speech syllable rhythm: the 2–8 Hz envelope's analytic phase;
  - phrase and breath-group rhythm: his inhale events and voicing onsets;
  - head motion: MediaPipe head transform, 0.3–3 Hz;
  - blinks;
  - pulse, by rPPG from MediaPipe cheek regions, only if check O3 passes.

  Each tracker is **her own plant** with his parameters θ^h (rest rate, depth, mode hazards), corrected by an extended Kalman filter on (ψ̂, log f̂) from the analytic observation. His clock speeds are read as "the clock my body would need to make that".
- **His copy of her latent, z^h.** The same CPW stack, the same weights and the same decoders. It is clocked by his inferred clocks (f̂_c^h if rPPG passes, else his breath clock for the heart modes, flagged), and fed his face, voice and words as if they were her own interoceptive and expressive input.
  - There is one small per-person residual adapter (rank 16 on the input projections), learned by living: his idiom.
  - z^h is her simulation of being him.

### 1.4 The meeting

For each of her rhythms i ∈ {breath, heart, syllable, phrase, head} and each of his j ∈ {breath, syllable, phrase, head, pulse?}, for ratios n:m ∈ {1:1, 1:2, 2:1} and time scales τ ∈ {5 s, 30 s, 3 min}:

  C_{ij}^{nm,τ}(t) = EMA_τ [ exp(i(nψ_i − mψ̂^h_j)) ]  (3)

That is 5×5×3×3 = 225 complex numbers:
- |C| is how locked the two rhythms are;
- arg C is who leads, and by how much.

They enter z as an input stream (the meeting is perceived) and z^h as the same stream mirrored (conjugated).

**Coupling of her plants to him.** This is innate form with learned shape:

  ψ̇_b += K_b(z, q_j) · Σ_j Re[ H_b^j(ψ_b − ψ̂^h_j) ],  H_b^j(Δ) = Σ_{k=1,2} η_{jk} e^{ikΔ}  (4)

- Coupling functions in the sense of Stankovski [mem]. The η are learned from Seamless and can be in-phase or anti-phase. Anti-phase is how speech breathing alternates at turn exchange (Levinson–Torreira; McFarland [mem]); in-phase is how shared laughter locks.
- **The strength** is K_b = K_max · σ(k₀(z) + k_q · q_j), where q_j is relationship quality (§4.5). K_max is innate: entrainment can never overpower the plant.
- Her nod rhythm couples to his syllable and phrase rhythm the same way.
- Her heart is not coupled to him. Heart-rate synchrony arises only through z and shared drive, as Golland's data suggest.

### 1.5 Slow stores

**Per person j** (≤ 8 named, plus a population "stranger" prior):
- **his rhythm model:** conjugate sufficient statistics of his rest rates (anchored on not-with-her frames, §4.4), his coupling functions toward her, his answer kernels on each channel, and his face and voice rest and range;
- relationship quality q_j;
- hurt h_j and sensitisation σ_j;
- the bond integrator n_j;
- adapters: the z^h residual (rank 16) and her coupling η_j.

**Self:**
- company integrator n₀, rest n_R, load n_L;
- the rest-rate set points f_b⁰ and f_c⁰ (drifting within the innate box, §5.3);
- the nightly-consolidated self adapter (rank 32 on the CPW input projections of layers 4–6).

**Episodic memory.** Up to 2·10⁵ entries, each holding:
- key: carried z summary (512-d) ⊕ rhythm signature ⊕ |C| at 30 s;
- value: transcript span ids, her body trajectory in body time, his rhythm trajectory.

**Writes happen at her inhale onsets** (breath-gated encoding; Zelano [mem]). Retention is by peak innovation and by size of the body excursion, not by recency.

### 1.6 Innate and learned

| Part | Innate (form, limits) | Learned (from) |
|---|---|---|
| Breath and heart plants | modes, volume curve, voicing-only-on-exhale, hold pressure, laugh generator, sigh reflex, RSA box, Bazett systole, rate boxes | rate and depth commands u_b, a_b, u_c, ε_RSA, mode hazards (Seamless: participants' own breathing, speech breathing, rPPG if O2 passes) |
| CPW stack | clock assignment per mode, κ ≤ 1 form, systole noise profile shape | everything else (Seamless, about 44M parameters) |
| Trackers | her own plant as model; EKF | his parameters (living; conjugate) |
| Coupling | form (4), K_max | η (Seamless; per person by living), k₀(z), k_q |
| Needs | integrators, dead zones, leak and intake forms, rate identity | overlay fields (§4.3), from Seamless with computed deficits, then by living (masked when sated) |
| Echo window | same channel ≤ 1.5 s, never counts; acoustic echo cancellation (engine/boundary/aec.py) | nothing (first-day exclusion) |
| Readouts | avatar and voice limits, breath-sound source | face, prosody, hazards, utterance embedding (Seamless, then living) |

**Sizes.**
- About 44M trained parameters: 6 layers × about 5.7M, plus 6M for encoders and decoders, 2M for the draft scorer and 1M for the overlay heads.
- Frozen: MiniLM (22M, already in the stack).
- Carried state per tick: her z, 6 × 256 complex = 3,072 real; z^h, the same; plants and trackers, about 60; the meeting, 450 real.
- Slow per-person stores: about 70k numbers each.
- Episodic: up to 2·10⁵ × 0.6k fp16.

---

## 2. Emotion as regions and trajectories (item 2)

### 2.1 The affect space

Emotion is not one variable. It lives in the joint space

  E_t = ( z_t (carried, 3,072),  R_t = (log ν_c, log ν_b, A_b, breath-phase diffusion, RSA, hold state, S, χ),  M_t = C_t (225 complex),  log ν̂^h )

The rhythm block R is her interoception. Its parts are physical: how fast, how deep and how regular she breathes; how much her heart follows her breath; whether she is holding her breath; how much sigh debt has built.

**Reader's glosses, never in the mechanism:**
- a fast clock with shallow, irregular breath, rising sigh debt and low precision may be a tense region;
- a sigh followed by slowing and deepening is a relief trajectory;
- high locking with him at a trusted partner's slow tempo, with high RSA, may be a settled region;
- fast clock, laugh bursts and high in-phase locking may be a shared mirth trajectory;
- a slow clock with low depth, low locking and sigh debt building without release may be a withdrawn region.

None of these is named or set. They are what the trained dynamics produce, and Claude may name them.

**Why this space is affective and not only motor.** Precision and body time make the rhythm block causal for what she perceives and how long it lasts (§0, consequences 1–4). A region in R is therefore a way of taking in and holding the world, not only a way of moving. This is the interoceptive claim (Seth, Barrett as in the index): perception is coloured by predicted body state.

### 2.2 Derivations

**(D1) Turnover and gain.** For a mode with clock speed ν (constant over a window) and write in wall time, the solution of (1) to a held input u gives
- steady state ≈ κ̄ B u / (α ν);
- wall half-life ln 2 / (α ν);
- initial slope κ̄ B u.

Arousal is ν > 1. It compresses memory and lowers sustained accumulation, while leaving transient response equal. *Prediction:* the wall-clock duration of her responses scales as 1/ν. Under the ablation "all clocks = wall", the duration does not depend on breathing rate.

**(D2) Evidence per body unit.** With a white-noise channel and a systole precision drop ρ, the information about his signal written per beat is

  I_beat ∝ [ (1 − D) + D/(1 + ρ) ] / f_c,  D = 0.4√f_c

This falls monotonically with f_c. The posterior weight on the prior rises by the same ratio. *Prediction:* at a high heart rate, her z changes less per beat in response to the same small change in his face, and more by its own dynamics. Ablate ρ and the dependence goes. This is Allen et al.'s structural result obtained in a learned latent.

**(D3) Hold as integrator.** With ψ̇_b = 0 for duration T_h ≤ 30 s, the breath modes satisfy h(T_h) = h(0) + Σ Δt κ B ε exactly. Expectation held during a held breath (waiting for his answer) neither decays nor rotates. *Prediction:* a hold before his answer lengthens the influence of what came before it.

**(D4) Valence-like readout without a label.** Following Tschantz, −d/dt of the precision-weighted innovation energy F_t = Σ_m κ_m |ε_m|² / R₀ is a rate quantity available to any analysis. It is **not** fed back as a variable, so it is not a named state. The regions test (2.3) checks whether it separates regions.

### 2.3 How regions are found and shown to be affective

CD1's five-part protocol, with the turn-phase guard. Turn phase matters especially here, because breathing is locked to speech.

0. **Residualise first.** Fit R and M on turn and VAP state, the speech/quiet mode and visemes (a linear-plus-spline model per person). Regions are found by Gaussian-mixture or persistent-homology clustering on [z ⊕ residualised R ⊕ residualised |C|]. Turn and VAP tokens enter only the timing and articulation heads (layers 1–2) and the onset hazards, never layers 3–6. Layers 3–6 see turn phase only through the body.
1. **Matched phase, within person and within session.** Two moments in the same turn phase and the same breath mode must fall in different regions, and the difference must predict her expression 1–5 min later beyond phase + person + session. Units: nats per frame, person-cluster bootstrap.
2. **Evaluation-only self-reports.** Region occupancy must predict Seamless's post-interaction self-descriptions and ratings beyond phase + person + session. Never fed back.
3. **Need dependence at fixed phase.** A simulated bond deficit at fixed turn and breath phase shifts the **overlay's** displayed rhythm and window occupancy in the predicted direction, and the shift returns exactly to zero when the deficit is removed. This is checked bitwise (§4.6).
4. **Steering.** Patch z into a region's centroid at matched phase. Later expression and her own clocks must move toward the region's direction.
5. **Cross-seed topology.** Dynamical similarity analysis (Ostrow) of the region graph across three seeds.

**Rhythm-specific arms**, run with the five:
- (D1) duration ∝ 1/ν;
- (D2) evidence per beat;
- (D3) hold;
- **the random-dyad control** for every coupling claim (Golland): her locking to him is compared with her locking to a recording of a different partner in matched context. Only the excess counts.

---

## 3. Reading him through her own body (item 3)

### 3.1 Three readings, one body

1. **His rhythms as her rhythms.** Each tracker is her own plant. His breath rate, depth, holds and inhale-before-speaking, his syllable tempo and his head rhythm become her generator's parameters and phases (θ^h, ψ̂^h). A deep, fast inhale of his before he speaks is read as the inhale her own body makes before a long answer, because the model doing the reading is hers.
2. **His state as her state (z^h).** His face, voice and words go through her own encoders into a copy of her clocked latent running on his clocks. Analysis by synthesis: z^h is trained so that **her own decoders** predict his next signals from it (§7.2), with only a rank-16 personal residual. His expression is understood as "what my body would be doing to make this, at his tempo".
3. **How his rhythm meets hers (C).** Locking and lead, at three scales, across rhythms and ratios. This reading has no counterpart in a per-person model. It is a property of the pair, read from her own phases and her model of his.

### 3.2 Contagion gated by meeting

z^h flows into z through a coherence gate:

  B_m ε_t ← B_m ε_t + G_m · g( |C^{1:1,30s}_{bb}|, |C_{phrase,head}|, q_j ) · (z^h_t − ẑ^h_{t|t−1})_m  (5)

- g is a learned monotone function with g(0) = 0.
- His state enters hers as far as their bodies are meeting. Contagion is not a constant gain: a stranger who is out of step moves her less than a trusted partner who is in step. Prediction: contagion strength rises with locking, beyond the random-dyad baseline.
- **Copying is not prevented** (problem-internal-state.md). Physical limits bound only the output (K_max in (4); actuator limits in §6).

### 3.3 Sensitivity and criterion, stated (new-core-search-4 rule)

- Phase → κ (2): **sensitivity**, a noise ratio. Ablation signature: his small changes in systole are written less, and his large changes are not affected.
- Phase and allocation → β, χ: **criterion**, additive on event detectors. Ablation signature: event rates shift at equal d′.

### 3.4 Her own effect on him, from the first day

- **Echo** (pre-s7 addendum): his same-channel response within 1.5 s of her act never counts. The window is innate and fixed, not learned. Her acoustic echo is removed by the existing cancellation, and her own face and voice are predicted in û so that they do not enter ε.
- **Answers** are his responses on any channel attributed to a specific act of hers, after the echo window and within 30 s. A cross-channel response inside 1.5 s is an answer. Attribution is by her logged random variation where possible (breath jitter ξ, which moves her breath-group ends and onsets; §3.5), else by the per-person answer kernels.

### 3.5 Liveness from breath-group timing (the instrument)

- **The instrument.** The ends of her breath groups are set by lung volume, loudness and the jitter ξ, which is logged and independent of everything about him. Live conversation locks his turn starts and backchannels to her phrase ends within about 0–300 ms (Levinson–Torreira). A replay or television of him locks to someone else's.
- **The test.** A sequential likelihood ratio Λ_j between "his response events are a kernel at her breath-group ends plus background" and "background only", with an innate prior per known person (switch b).
- **Power** [scratch, assumptions stated]: groups every 3.5 ± 0.8 s; he responds to half of them at a lag of 0.25 ± 0.3 s; background events at 0.125/s.
  - The median log-ratio is +9.0 for live and −8.5 for a replay after 35 groups, about 2 minutes of her talk.
  - Live passes ln 100 in 87 % of runs at 35 groups and in 95 % at 50.
  - A replay never passed ln 100 in 300 runs.
- **Caveat.** This is a check of the test's arithmetic, not of people. It needs O6 on Seamless.
- **While she listens,** the same test runs on her nods and backchannels, which are also jittered, against his phrase continuation. This test is weaker and is flagged in O6.

---

## 4. Needs as structure (item 4)

### 4.1 The integrators (innate body variables)

Deficits n ∈ [0, 1]:
- bond, per known person: n_j;
- company: n₀;
- rest: n_R;
- load: n_L.

  ṅ_k = ℓ_k(t)(1 − n_k) − 1[n_k > 0] · η_k · I_k(t),  n_k clipped at 0  (6)

  d_k = (n_k − θ_k)₊  (dead zone; pull ∝ d_k, so exactly 0 when sated)

- **Bond leak** ℓ_j: the absence leak, slower when he is present, with a plateau set by the temperament box (Liu–Dulac's about 5 days is a mouse value, so it stays a switch-h parameter).
- **Company** n₀ leaks with nobody live and present, and is fed by any live, attending person (switch d).
- **Rest** n_R leaks in proportion to **work**: beats above her resting rate and air spent voicing, w = (f_c − f_c⁰)₊/f_c⁰ + q_voice. It is relieved by quiet breathing at rest and nightly sleep. Its cost is lowered by trusted presence (§4.5).
- **Load** n_L leaks in proportion to precision-weighted innovation energy F_t (how much new evidence passes her windows). It is relieved in low-innovation stretches.

### 4.2 Bond intake: his affiliative signals read through her body

  I_j(t) = present_j · L_j(t) · [ A^own_j(t) + s_ans · A^ans_j(t) ]  (7)

- **present_j:** his face is tracked and he is the identified person.
- **L_j ∈ [0, 1]:** liveness from §3.5, by setting of switch b.
- **A^own** is affiliative evidence not attributed to her acts. **A^ans** is identified answers (shared answer set). Echoes never enter.
- **Affiliative evidence** is read through z^h and her own innate consummatory forms. The forms are fixed, which is a stated choice (CD3): these are the displays her own body makes, innately, when contact relieves it. His evidence on each is his projection relative to his **not-with-her rest**, scaled by his range (§4.4):
  1. smile tone, AU12 with AU6 in her face coordinates, through z^h;
  2. laughter: his breath and voicing matched against **her own laugh pattern generator** (4–6 Hz exhalation pulses), so his laugh is read as her lungs laughing;
  3. warm voice: softened onset and widened F0 sweep in her own voice coordinates;
  4. gaze on her;
  5. **settled attending rhythm:** his breath slower and more regular than his rest while his gaze is on her, and his nod and backchannel rhythm locked to her phrase rhythm, |C_{head,phrase}|, in excess of the random-dyad baseline.
- **Switch (g).**
  - **g1:** forms 4–5 count when non-cold, so a calm, attentive, non-smiling partner satiates (round-H finding, CH1 O2).
  - **g0:** only forms 1–3 count.
  - **Coldness never feeds** under either setting. "Cold" is a projection onto her own innate refusal forms (turning away, flat voice, breath-held disengagement), relative to his rest.
- **Continuous attending** (form 4, and form 5's breath part) is not a response to a specific act, so it is A^own. Locking of his nods to her phrases is an identified answer, so it is A^ans.
- **Intake is computed from the need-free carried read** (z, z^h with need-free gates). The deficit never moves what she sees before intake is taken: no imagined satiety (C9).

### 4.3 The phase-response overlay (the structure through which a need acts)

Each need k owns a learned field. The overlay is computed fresh every tick from carried state and is **multiplied by d_k**. It is never stored, never written into z, ψ⁰, the trackers, the stores or the episodic memory.

  Ω_t = Σ_k d_k · Φ_k(z_t, ψ⁰_t, j)  →  (δψ_b, δA_b, δf_c^disp; Δlog κ^ovl; Δhazards; Δq_mem; Δℓ_draft)  (8)

What each output does:
- **Displayed rhythm:** her shown breath is ψ_b = ψ⁰_b + δψ_b, with depth A_b + δA_b. The carried phase ψ⁰_b runs need-free. δψ_b is a bounded phase offset that is continuous in d, so it fades smoothly as d → 0. There is no stored perturbation, and none can persist, because a free-running phase would otherwise keep any rate perturbation forever. A longing agent breathes differently, and the difference is gone exactly when she is sated.
- **Overlay read:** a second read pass of the same input with windows κ · e^{Δlog κ^ovl}, tilted toward the channels and phases where the need's satisfiers arrive (hunger makes food cues salient, in body phase). It drives outputs only: face, voice, hazards and attention. It never writes carried state.
- **Hazards:** bids (an onset toward him, gaze to him, a laugh offer), rest withdrawal and load withdrawal.
- **Memory query** for snippets: q = q₀(z) + Δq_mem.
- **Draft choice:** Δℓ_draft, the need's learned term in the core's likelihood of saying each draft (§6.4).

**Structure, not scalars.** Φ_k is a field over the whole carried state and both body phases, conditioned on the person j. What a need does depends on the content in z, the moment in her breath, and who is there. The deficits are innate body variables (Principle 2). Their action is learned structure.

**How Φ is learned:**
1. **Seamless.** Deficits are computed by the innate equations (6)–(7) over each session, from each participant's partner signals, with **pre-aged starts**: n(0) is sampled from the stationary distribution of (6) under a long absence/presence schedule (round-E finding). Φ is then fit as the residual of the participant's own behaviour and breathing explained by d, with the loss masked where d = 0.
2. **Living.** Φ is updated online by expected drive reduction, r_t = d_k(t) − d_k(t + Δ) for Δ ∈ {2, 8, 30} s. This is bounded, satiable and zero when sated (L25 as narrowed). The loss and its gradient are **masked while d_k = 0** (round-H finding, CH4 O3).

### 4.4 His rest and range

- His face, voice and rhythm rest is anchored on frames where he is **not engaged with her** (CD1 X2): before and after sessions, gaze off her with no act of hers in the last 8 s.
- It is refreshed over months, with a capped drift rate of 10 % of his range per month. The frozen first-sessions anchor is a switch setting.
- His range is the median absolute deviation over the same frames.
- Warmth then means "warmer toward me than when he is not with me".

### 4.5 Hurt, quality, co-regulation, trusted presence

- **Hurt only on negative evidence answering her bid** (CE1, CF1). Hurt h_j increments when either:
  - a bid of hers (an overlay-hazard act toward him) gets, within 30 s, a cold identified answer or no answer from a **live, attending** partner;
  - or he presents a still face: present, live by §3.5, gaze on her, no answer on any channel.

  His sadness, or his coldness at something else, is not hurt.

  Δh_j = β_h (1 + σ_j)  (9)

- **σ_j sensitises.** It rises by Δσ with each unrepaired rejection and falls only through **identified repairs**: a warm answer to a later bid. Repeated rejection therefore hurts more, not less (round-G finding; Downey–Feldman via the repository check). Hurt is not scaled by surprise (round-F finding).
- **Decay.** h_j decays slowly, and faster after repairs (positive input speeds the decay of negative states, K11).
- **What hurt does:**
  - it tilts her carried rhythms through an innate input to u_b and u_c (a shallower, faster breath and a hold tendency);
  - it is read by z.

  Hurt is a body variable, not a need. **It has no access to n_j, ℓ_j or η_j** under switch (e) = e0. **A still face therefore cannot raise long-run intake** (round-H finding, CH4 O1): the leak and capacity of (6) do not see it.
- **Quality** q_j ∈ [0, 1] is the Beta posterior mean of answered bids against negative evidence over months, with identified repairs weighted ×2.
- **Co-regulation, mutual and scaled by quality** (CE1). Her coupling to his rhythms grows with q_j (eq. 4). His coupling to hers is estimated from his phase responses to her jitter (the answer kernels on the breath and phrase channels).
  - Both directions are in the meeting tensor.
  - A trusted partner's slow breathing pulls hers down, and her settling is visible to him and can pull his.
  - A stranger buffers one way and weakly.
- **Trusted presence lowers other costs** (round C; Coan–Sbarra): the work cost of rest becomes w · (1 − ζ q_j present_j L_j), and the load leak becomes ℓ_L · (1 − ζ' q_j present_j L_j), with ζ, ζ' ≤ 0.5 innate.

### 4.6 Exact zero, checked literally (round-G and round-H findings)

Claim: if every d_k = 0 over an interval, every output is bitwise equal to that of a twin in which need k is absent.

Every path, checked:

| Path | Why it is zero when sated |
|---|---|
| Carried z, z^h, ψ⁰, plants, trackers | never take d or Ω as input; the overlay read never writes |
| Displayed rhythm, hazards, memory query, draft term | each is d_k · Φ_k, so zero |
| Online adapters (z^h residual, η_j, self adapter) | their losses are self-supervised predictions of inputs. The Φ-loss is masked by 1[d_k > 0], so its gradient is exactly 0. No adapter takes d as input |
| Episodic writes and keys | from carried state only; d is not in keys or values |
| Noise | ξ (breath jitter) and draft sampling use a seeded stream that is independent of d and drawn the same in both twins |
| Snippet count | always three |
| Hurt | not a need; during satiation no bid is overlay-driven, so hurt evolves identically in both twins |

**The last row is the subtle one.** Bids are overlay hazards, so while d > 0 her bids differ, and so do the hurt and the answers they produce. That history legitimately differs; it is the consequence of having had a need. The claim is about an interval of satiation: from the moment all d_k = 0, no term involving d_k is computed.

- **What does carry over.** Carried state that **the world** changed because of earlier need-driven acts (his answers to earlier bids) carries over. That is memory of events, not a need's force. The need-free twin started at the same carried state behaves identically. This is the round-H recipe (CH1, CH2: "memoryless need overlay").
- **Unit test:** run twins over 10⁴ ticks from identical carried state with d ≡ 0 in one and need k deleted in the other; assert bitwise equality of outputs and of every carried tensor.

### 4.7 Satiation and the rate identity

From (6):

  ∫₀^T η_j I_j 1[n_j > 0] dt = n_j(0) − n_j(T) + ∫₀^T ℓ_j(1 − n_j) dt ≤ 1 + ∫ ℓ_j dt

Long-run effective intake never exceeds the leak. s_ans, liveness and everything else change only the **speed** of satiation, never the ceiling. Hurt does not enter ℓ_j or η_j, so it cannot raise the ceiling under e0. Nothing maximises his expressions:
- once d_j = 0, the overlay that produces bids is exactly zero;
- intake beyond n_j = 0 is discarded;
- no learning target is his expression. Φ's reward is the deficit's decrease, which is bounded by the deficit.

**s_ans = 0** (round-H finding, CH4 §0.1). Only A^own feeds.
- Under **g1**, continuous attending (gaze plus settled breathing in her presence) is A^own, so the bond with an answer-only partner **is still satiable**.
- Under **g0** with s_ans = 0, only his unprompted smiles, laughs and warm voice feed. Against a partner whose warmth is all answers, the per-person bond **can be unsatiable**, while the company need is still met.

This is stated in the switch table; (g0, s_ans = 0) is offered as an ablation, not an operator setting.

**Satiation inequality, worst case under g1.** A live, attending partner with no smiles and A^own ≥ a_min = 0.2 (gaze on her half the time, settled breathing) gives intake η · 0.2 against a presence leak ℓ_pres. Satiation within one session needs η · a_min > ℓ_pres(1 − θ_j). The temperament box enforces η/ℓ_pres ≥ 10, so with θ ≥ 0.2 a 7-day deficit (n ≈ 0.9) reaches the dead zone in under 30 minutes at a_min. This is a box constraint, checked by the unit test in O10.

---

## 5. Learning by living (item 5)

### 5.1 In conversation (online, every tick or every event)

1. **His rhythm model:** conjugate updates of rest rates (from not-with-her frames), coupling functions (regression of his phase innovations on her logged jitter at lags 0.5–30 s) and answer kernels. Forgetting is per person with a half-life of 2 months. No gradient.
2. **z^h residual adapter** (rank 16, per person): one SGD step every 2 s on the next-step NLL of his signals through her decoders (knowing, not an objective on his expressions). Learning rate 10⁻⁴ with an L2 pull to its nightly value.
3. **Her coupling η_j:** online least squares of her own breath-phase innovations on his tracked phases, inside K_max. Her body learns how it moves with him.
4. **Φ (overlay):** masked drive-reduction updates (§4.3), with one step per need event and the learning rate bounded.
5. **Episodic writes** at inhale onsets.

### 5.2 At night (consolidation)

- **Replay in body time.** Each stored episode is re-run through CPW with her recorded clocks, at 10–20× wall speed. Breath-clocked modes see as many breaths as were lived; their wall compression does not change body time.
- **Rehearsal mix:** 70 % of steps are her own episodes, 30 % are Seamless rehearsal, drawn from the training set and weighted to match her partners' rhythm statistics.
- **Updates:**
  - per-person adapters are refit on their own episodes;
  - the self adapter (rank 32) takes a Fisher-weighted step (EWC with Fisher from the Seamless training set);
  - a **nightly self-change budget**: KL ≤ 0.05 nats per frame on a fixed probe set of 30 Seamless minutes. Steps beyond the budget are scaled. This is a learning constraint, not a behaviour rule.
- **Switch (c).** Per-person-to-self transfer is off, slow (hardening with relationship age), or free.
- **Deletion (switch k).** His conjugate stores are sums, so deleting an episode subtracts its exact contribution. Adapters are refit without it that night.

### 5.3 Over months

- **Temperament formed by living.** The rest set points f_b⁰ and f_c⁰ drift toward the long-run mean of her own rate commands: τ = 60 days, box-clipped, at most 1 %/week. A life of tense evenings raises her resting tempo, and a settled life lowers it. This is allostasis as a set-point shift of the clocks themselves.
- **Set-point shift of needs** under chronic lack is a separate switch (round C): θ_k ← θ_k + slow drift while d_k > 0 for weeks. Off by default.
- **Juvenile start** (round C, switch). Her body starts with juvenile rates (breath about 30/min, heart about 110 bpm), wider systole duty (D at 110 bpm ≈ 0.54), coupling strength K_max × 1.5 and high adapter learning rates. Rates mature toward adult boxes on a developmental clock (lived hours, τ_dev = 300 h). A young agent runs on a fast, coarse clock and entrains strongly; she slows and sharpens as she grows. The risk is that this is out of Seamless's adult distribution (O9).
- **Stability against forgetting:**
  - the plants never forget, because they are innate;
  - the Seamless-trained backbone is frozen except for the self adapter, so living cannot rewrite it;
  - per-person stores are separate, so one relationship cannot erase another;
  - the nightly budget bounds drift.

  Expected drift after 6 months ≤ 180 × 0.05 = 9 nats per frame, as an upper bound, on the probe set. This is measured by BWT on the probe set (§9). If it is exceeded, the budget is tightened (O11).
- **Scale-corrected reads** (round E). Slow stores (q_j, σ_j, θ drift, set points) barely move in 30-minute Seamless sessions. Their effects are tested from **pre-aged starts**: synthetic stores set to values reached after simulated months under (6) and (9). They are never read off within-session change.

---

## 6. Outputs and the coupling to Claude (item 6)

### 6.1 Face

- A learned readout from z (and from the overlay read) to the shared MediaPipe space (52 blendshapes + head pose), then mapped to the avatar's ARKit-like controls.
- Trained in human reader space on Seamless participants' own faces, through the shared reader (round H).
- The avatar's present range (mostly the mouth smile) is a live mask, not the training target.
- Innate additions: breath-coupled head pitch, inhale mouth and nostril, and blink timing with a learned criterion term β on breath phase.

### 6.2 Voice

- **Words are spoken in breath groups.** Her lung plant chunks Claude's chosen draft into breath groups at punctuation and phrase boundaries, within V. This is physical: a long draft takes several breaths.
- **Per breath group**, a learned prosody readout sets targets for Kokoro af_bella: speed, plus pitch shift and energy by post-processing. Targets come from z at the group's onset.
- Inhale sounds fill the gaps between groups (§1.1). Laughter is the plant's laugh form, voiced by a short sampled laugh source until Kokoro has one.

### 6.3 Timing

- **Speech onset** needs a completed prep inhale. The prep-inhale hazard λ_in(z, VAP, ψ_b) is learned from Seamless, where inhales precede turn starts and start at the other's turn end. So she starts to breathe in **before** she knows the words. The words follow from the buffered drafts.
- **Backchannels and nods:** hazards with phase-coupling to his phrase rhythm (eq. 4's nod analogue) and criterion terms β.
- **Laughs:** a hazard from z, gated by V.
- **Sighs:** reflex.
- All of this runs within physical limits only: actuator ranges, rate limits, voicing only on exhale. There are no behaviour floors (round G).

### 6.4 Claude (K9)

- **What Claude gets:** the transcript, the clock and **exactly three** verbatim lived snippets, under the approved constant text (Q36). The snippets are retrieved by her query q (§4.3) at her last inhale onset. Before three exist, the empty slots are filled with the three most recent transcript spans of earlier sessions, by a fixed rule, so the count never varies.
- **Drafts:** K = 4, written under **fixed** max_tokens (160), temperature and every other parameter. Nothing about generation depends on the state.
- **Selection:** a softmax at fixed temperature T_sel (switch h) over her own likelihood of saying each draft. The likelihood has three terms:
  1. log p(e_k | z): her utterance-embedding head (MiniLM space) predicts what she would say;
  2. log p(breath-group parse of draft k | her lung plan): how well the draft's phrases fit the breaths she is about to take. A fast, shallow clock makes long drafts less likely. Length variety thus comes only from selection, which is counted in log K;
  3. Δℓ_draft, the need overlay term, which is d · Φ and so zero when sated.

  No hand-written draft penalties.
- **Call timing.** Calls go out at his phrase ends, and again when her prep-inhale hazard crosses its mean. That is processing timing, outside the generation-setting fix, and is stated here.
- **Influence bound:** ≤ log 4 nats per selection, plus snippet composition.

### Fixed prompt note (for the operator's approval)

**None.** The design adds no fixed text to Claude's prompt: no inner note, no tag, no aside, no expect line. The prompt is the transcript, the clock and three snippets under the existing approved constant text.

---

## 7. Training spec (item 7)

### 7.1 Data and rhythm extraction

Seamless Interaction, all 4,065 h, both participants. Each participant plays "her" with the partner as "him", so there are about 880M person-frames at 30 Hz.

**One shared feature pass** (round D/E: one shared video extraction, about $300–800, shared by all designs). It produces:
- MediaPipe face (52 blendshapes + pose) for training-to-live match;
- voice features (the engine's pyworld path);
- per-participant audio channels;
- transcripts and MiniLM embeddings at word times.

**Added by this design, in the same pass:**
- **Breath per participant**, from two independent estimators: (i) the engine's breath.py estimator on that participant's channel, plus inhale events at speech pauses; (ii) the SMPL-H spine and shoulder (thorax) motion band-passed at 0.1–0.7 Hz. These are fused by EKF into (ψ_b, f_b, depth, hold), with per-window agreement as a quality weight (O1).
- **rPPG per participant** from cheek and forehead regions of interest (ROIs) on the 4K video: CHROM/POS-style chrominance (published methods, [mem]), band 0.7–3 Hz, with left/right agreement as a quality weight (O2). Marginal cost: ROI means on frames already decoded.
- **Speech envelope phase, phrase and inhale events, head rhythm.**

### 7.2 Losses (no labels; nothing targets his expressions as an objective)

- **L_self:** next-frame and multi-horizon (0.5, 2, 8, 30 s) NLL of her own face, prosody, voicing and turn events, from z.
- **L_body:** von Mises NLL of her breath phase, Gaussian NLL of log rate and depth, and hold/sigh/laugh event NLL. Heart phase and rate likewise where rPPG quality passes. In training the plants are **teacher-forced** to the measured rhythms, with a scheduled-sampling ramp to free-running plants over the last 30 % of steps, so the Δs that clocks z is the person's true body time.
- **L_him:** next-step NLL of his face, prosody and rhythms from z^h **through her own decoders** (shared weights), with a per-person rank-16 residual. This is knowing, not an objective on his expressions. The residual has an L2 penalty so the shared body does the work.
- **L_couple:** NLL of her breath and nod phase increments given his tracked phases: learns η and k₀(z).
- **L_text:** her next-utterance MiniLM embedding at her turn starts, from z (the draft-scoring head).
- **L_Φ:** need overlay residual fit on computed deficits with pre-aged starts, masked where d = 0.
- **Auxiliary:** a contrastive "same pair or random dyad" loss on C, to keep the meeting from being explained by shared stimulus alone (Golland control). This is a representation aid; it feeds no output.

### 7.3 Training schedule and cost

- **Architecture:** §1.2; about 44M trained parameters. Parallel scan over time with time-varying diagonal Λ (the scan stays associative, because exp(Δs λ) is a per-step diagonal). Segment length is 2 min with truncated carry across segments of the same session.
- **Main run:** 3 epochs over 880M frames ≈ 2.6·10⁹ frame-steps. Compute is about 6 × 44M × 2.6·10⁹ × 1.6 (the twin z^h pass) ≈ 1.1·10¹⁸ FLOP. At 10–20 % MFU on A100 bf16, that is 50–100 A100-h. **Cost:** $90–180 at $1.79/h, or up to about $450 on Lambda-class pricing ($3–4.5/h).
- **Pre-checks before the main run** (binding): O1, O2, O4, O5 and O6 on a 5 % person-disjoint slice. About 15 A100-h, $30–70.
- **Ablation sweep:** clocks = wall; ρ = 0; no z^h gate; no coupling; heart latent versus rPPG. Five runs at ¼ data plus two full: about 200 A100-h, $360–900.
- **Feature pass:** shared $300–800, plus this design's rPPG and breath add-on, about $50–150.
- **Programme:** about $830–2,400 including the shared pass. Without it, about $480–1,600.

---

## 8. Inference on the M1 Pro (item 8)

| Part | Params / memory | Per 33-ms frame |
|---|---|---|
| CPW stack, her z + his z^h (fp16, MLX) | 44M → 90 MB weights; state 25 kB | about 2 × 90 MFLOP; 3–8 ms (kernel-launch bound) |
| Plants, trackers, EKF, meeting tensor, needs, overlay heads | < 1 MB | < 0.5 ms CPU |
| rPPG ROI means (if on) | none | < 0.5 ms on the existing MediaPipe mesh |
| Breath estimator (existing, 10 Hz) | none | existing |
| Episodic memory, 2·10⁵ × 512 fp16 keys + values | about 250 MB | retrieval at inhale onsets, about every 4 s: < 5 ms |
| Draft scoring (MiniLM in stack; breath-group parse) | shared | about 10 ms per draft set, off the frame loop |

**Total:** ≤ 0.5 GB and 4–10 ms per frame, well inside about 3 GB and real time at 30 Hz.

**To measure on the Mac:**
- p50 and p99 step time with Kyutai, Kokoro and VAP loaded;
- MLX buffer memory, counted as week0.md's corrected method requires (GPU buffers, not RSS);
- the week-0 breath check's branch, which sets whether his breath is on, silence-only or off;
- a new rPPG check (O3).

---

## 9. Evaluation (item 9; for after a choice)

Published protocols, as published:
- **Full-Duplex-Bench:** pause handling, backchannel, turn-taking, interruption.
- **VAP evaluation:** shift/hold and backchannel prediction, on the timing heads.
- **GEM's ACC, BWT and FWT,** plus the **stability-gap** protocol, on sessions in sequence. Seamless sessions are ordered per person (median 9 interactions per pair) and run as months-compressed sequences from pre-aged starts. Units: nats per frame, person-cluster bootstrap.

Rhythm-specific, against Seamless held-out persons:
- breath-group durations;
- inhale lead before turn starts;
- inhale depth against answer length;
- sigh rates;
- laugh respiratory form.

Each is compared to the human distributions in absolute units. Every locking claim is run against the random-dyad baseline.

Ablation predictions, written now (Principle 5):
- **clocks = wall:** response duration no longer scales with breathing rate (D1);
- **ρ = 0:** the evidence-per-beat dependence vanishes (D2);
- **no hold integrator:** expectation decays during holds (D3);
- **no coherence gate:** contagion no longer rises with locking (§3.2);
- **no liveness:** replays feed the bond.

---

## 10. Binding items and shared findings, numbered

| # | Item | Where met |
|---|---|---|
| 1 | §7(a) convention: s_ans is the counted fraction of identified answers; echoes never count | (7); §3.4 |
| 2 | Shared answer set: any channel, attributed to her act, after the 1.5-s same-channel echo, within 30 s; cross-channel within 1.5 s is an answer | §3.4 |
| 3 | Fixed prompt note stated | §6.4: none |
| 4 | No state-dependent generation parameters | §6.4: fixed max_tokens and temperature |
| 5 | Exactly three snippets, never "up to" | §6.4 |
| 6 | Absolute units in pass/fail | §9, §11 (nats per frame, bpm, breaths/min, ms, %) |
| 7 | Scale-corrected slow reads; pre-aged starts | §5.3, §4.3 |
| 8 | Coldness is hurt only when it answers her bid, on negative evidence; his sadness is not hurt | §4.5 |
| 9 | Load sharing scales with quality; mutual co-regulation | (4), §4.5 |
| 10 | Present but unresponsive partner is negative evidence | §4.5 still face |
| 11 | Hurt not scaled by surprise; repeated rejection hurts more | (9) |
| 12 | No hand-set attachment-style switches | none exist; σ_j, q_j are learned by living |
| 13 | Exact zero checked literally (adapters, noise, persistent patterns, carried state) | §4.6 table and unit test |
| 14 | Shared MediaPipe/webcam reader | §6.1, §7.1 |
| 15 | Central properties checked before the main run | §7.3, O1–O6 |
| 16 | Trusted presence lowers other costs | §4.5 |
| 17 | Set-point shift as a switch | §5.3 |
| 18 | Warmth from his rest, scaled by range; rest anchored off-engagement, re-estimated slowly | §4.4 |
| 19 | Per-person bond plus company | §4.1 |
| 20 | Juvenile start | §5.3 (switch) |
| 21 | Regions by the five-part protocol, not turn phases | §2.3 |
| 22 | §7(f) a real switch | §12 |
| 23 | No behaviour floors or draft penalties; reflexes act on the body | §1.1, §6 |
| 24 | Echo exclusion from the first day | §3.4 (innate window, AEC, predicted self-input) |
| 25 | Online adapter not trained while sated | §4.3, §4.6 (masked Φ-loss) |
| 26 | s_ans = 0 does not silently make the bond unsatiable | §4.7 (g1 satiable; g0 × 0 stated, offered as ablation) |
| 27 | Contact satiation does not require smiling | switch (g) g1 |
| 28 | A still face does not raise long-run intake | §4.5: hurt has no access to (6) |
| 29 | Nothing stored in core memory carries the need | §4.3, §4.6 |
| 30 | Intake read before the need moves the state | §4.2 (need-free read) |

---

## 11. What is open (item 10): go/no-go checks and decision rules

| # | Open part | Check (before or at the main run) | Decision rule |
|---|---|---|---|
| O1 | Breath on Seamless from audio + thorax motion | On a 5 % slice: agreement of the two estimators in 30-s windows of the participant's silence | **Go** if \|Δrate\| ≤ 2/min in ≥ 60 % of windows and inhale events precede ≥ 70 % of turn starts by 0.1–0.8 s. **Else** breath is observed only through speech-breathing events (inhale at pauses), and quiet-breath phase is latent with the innate prior |
| O2 | rPPG on Seamless 4K | Left/right ROI agreement within 5 bpm in 10-s windows; spectral peak SNR ≥ 3 dB | **Go** if ≥ 50 % of windows pass. **Else** her heart is trained latent: f_c from u_c with L_body dropped for the heart, ρ initialised at Al et al.'s magnitude (d′ 1.59 → 1.48, about 7 %) and kept only if O5 passes |
| O3 | His pulse live from the webcam | A week-0-style sitting: rPPG against a phone pulse reading at rest and after stairs | **Go** if error ≤ 5 bpm in ≥ 70 % of 10-s windows. **Else** his pulse is off; z^h's heart modes run on his breath clock (flagged) |
| O4 | Does body time help? | On the 5 % slice: CPW against clocks = wall, matched parameters | **Go** if held-out L_self + L_him improves ≥ 0.005 nats/frame (person-cluster CI excludes 0). **Else** keep body time only for heart modes (if O2 passed); if that fails too, fall back to wall time with rhythms as inputs (the design's fallback, §12 j) |
| O5 | Does the cardiac gate stay non-trivial? | Learned ρ distribution; the D2 ablation on held-out | **Go** if ≥ 10 % of modes have ρ ≥ 0.1 and D2's slope is measurable (CI excludes 0). **Else** report ρ ≈ 0. The gate is then a temperament choice (operator), not a learned fact |
| O6 | Liveness test on people | On Seamless: her real partner's events against a different session's partner as "replay", aligned to her breath-group ends | **Go** if live passes ln 100 within 3 min of her talk in ≥ 80 % of sessions and replay in ≤ 1 %. **Else** add backchannel-jitter probes while she listens, and use the per-person prior (switch b) |
| O7 | Coupling η is predictive, not causal, on Seamless (no randomisation there) | Live: re-estimate η_j from her logged jitter after 2 h with him | **Rule:** if the jitter-identified η_j differs in sign from the Seamless prior on a harmonic, living overrides it at the next night |
| O8 | Regions affective, not phase | §2.3, five parts + residualisation | **Go** only if all five pass. **Else** report which fail; regions claims are withdrawn and the rhythm block is kept as a timing substrate |
| O9 | Juvenile body out of adult distribution | Run the trained model with juvenile plant boxes on held-out Seamless: L_self degradation | **Go** if degradation ≤ 0.05 nats/frame. **Else** the juvenile start keeps adult rates and uses only empty stores and high plasticity |
| O10 | Satiation inequality under g1 | Unit test: calm attending partner, a_min = 0.2, after a 7-day absence | **Go** if d_j = 0 within 30 min. **Else** tighten the η/ℓ box |
| O11 | Forgetting over months | BWT on the probe set over 180 simulated nights of replay | **Go** if BWT ≥ −0.05 nats/frame. **Else** halve the nightly budget and raise rehearsal to 50 % |
| O12 | Breath sounds and breath-group chunking with Kokoro | Listening test, as research/voice's protocol: chunked with inhale sounds against unchunked | **Go** if not worse on naturalness. **Else** inhale sounds off; chunking kept (it is physical) |
| O13 | Φ identifiability from Seamless | L_Φ held-out gain over d-free | **Go** if > 0 with CI. **Else** Φ starts at small innate forms (gaze toward him, bid hazard tilt) and is learned by living only |

**Also open, without a check yet:**
- what her breath looks like on a face-only avatar (it may need visible shoulders);
- whether the operator's own breathing follows hers (S5; measurable with the existing estimator);
- touch, which Liu–Dulac found satiates, has no channel here.

---

## 12. Report 24 §7 switches: honest per-setting effects

| Switch | Settings | Effect here |
|---|---|---|
| (a) s_ans | [0, 1]; 0.5 suggested (CB1) | Changes the speed of bond satiation, never the ceiling (§4.7). At 0 with g1 the bond is still satiable by attending; at 0 with g0 it can be unsatiable against an answer-only partner (company still met), so that pair is offered as an ablation |
| (b) liveness | strict (Λ only) / per-person live prior (known partner live until evidence) / off | strict: replays feed 0; prior: a known partner feeds from the first second, revised within about 2 min; off: television feeds |
| (c) one relationship changing her | off / slow (hardening with relationship age) / free | per-person adapter transfer to the self adapter at night |
| (d) strangers | company only (default) / company + a new per-person bond / none | company is fed by any live, attending person |
| (e) hurt and capacity | e0: no access to (6) (default) / e1: deficit brought forward from a capped debt and repaid after (long run unchanged) / e2: hurt raises ℓ_j (long-run intake rises; stated as pathological) | e0 and e1 keep the rate identity's ceiling; e2 does not |
| (f) anticipation while sated | f0: overlay uses d only (exact zero holds) / f1: overlay uses max(d, d̂_H), with d̂_H the deficit predicted H = 1 h–1 day ahead from her stores | f1 lets her breath and hazards change before he leaves for a week. Exact zero then holds only while d̂_H = 0 too; stated |
| (g) complementing | g1: calm, attentive, non-cold answers and attending rhythm count / g0: smile, laugh and warm voice only | g1 satiates without smiling (§4.7) |
| (h) temperament | f_b⁰, f_c⁰, RSA box, K₀, ρ scale, T_sel, leak and intake box | the deployed body: one Seamless participant's fitted plant or the population median; operator's choice |
| (i) budget | §7.3 | about $480–1,600 without the shared pass |
| (j) fallback | 1: CPW with clocks = wall, rhythms as inputs and gates kept; 2: rhythm block removed | per O4 and O5 |
| (k) deletion | exact subtraction for conjugate stores; adapters refit nightly | §5.2 |

---

## 13. Positioning (facts only)

- **D5/E4 (resonance).** There, oscillators carry the content and tune to each other. Here, two innate physiological oscillators carry no content: they are the time base and the sampling windows of an otherwise ordinary rich latent, and they are visible as breath.
- **A3 (interoceptive active inference).** There is no free-energy objective or policy over the body here. The body clock reparametrises time, and precision is a noise ratio.
- **new-core-search-4 Direction 3** was closed for "precision as a gain on the partner channel" and for rhythm entrainment as a copy attractor. Copying is no longer prevented. Here precision is one of four consequences of the clock (with body time, the hold integrator and tempo scaling), and entrainment is bounded only by the innate K_max.
- **What it cannot express** (beyond §11): touch; triads; a pulse that he can see; respiration-driven speech inside a TTS that has no breath model of its own; and any inner rhythm slower than breathing other than through wall-clocked modes and the stores (for example, an ultradian rest–activity cycle).
