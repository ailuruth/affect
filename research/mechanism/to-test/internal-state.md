# Hand-off: the internal state (IS-9, first-build version), with derivation, training spec and measurement spec

**Status: SUPERSEDED AS THE DESIGN (2026-12-01T07:32:02Z; operator decision, problem-internal-state-v2.md).** IS-9 is "too simple: a few variables plus linear maps". Its results that still hold are carried as constraints (see that file). **Do not build this.** Kept as history.

**Former status: waiting on the operator.**
- **Q-IS1:** how strongly needs move choices. This hand-off is written for **(a)**, the search session's recommendation since report 17.
- **Q-IS2:** whether the sad-and-engaged case may rest on gaze and words while the face reads back only a mouth smile.

Do not build until both are answered and written into §0.

**Sources.**
- **Binding decision:** research/mechanism/problem-internal-state.md (the operator, 2026-12-01).
- **Design:** rounds 3–7 (candidates/internal-state-round-3.md … -round-7.md).
- **Critiques:** critique-internal-state-round-3.md … -round-7.md. This document applies the round-7 critique's required edits R1–R7 and its final derivation list (§F there).
- **Checks:** analysis/is5-checks/*.py (synthetic numpy; implementation checks, not evidence about people).

## 0. The operator's answers (to be filled in)

- **Q-IS1:** ___ (a / b / c).
  - Under (b) or (c), §7 applies and its gate must pass first.
- **Q-IS2:** ___ (accept / widen the face's readable range first).

---

## 1. What the internal state is

**One generative model of the agent's own body, its own expression and the partner.** Perception, learning and choice are the minimisation of one variational free energy F, with the policy as a latent.
- **Under (a)** the policy precision on expected drive is **zero**: q(π) ∝ E₀(π)·exp(h(π)). Choice follows from the one functional with that precision set to 0. That is the operator's choice, not a second objective.
- **Outside F, stated:**
  - the innate parts;
  - the nightly episodic merge (an approximation of the episodic prior);
  - the day-1 population priors (Seamless likelihood), which are refined by F on lived data.

### The state x_t (tick Δ = 100 ms)

| Part | What | Innate or learned |
|---|---|---|
| δ_t ∈ [0, 1]⁴ | needs: rest, safety, novelty, bond. Drive D_i = δ_i²/2; floor at 0; surplus worthless | form and constants innate (§5) |
| M^{(h)}, h ∈ {30 min, 8 h} | delta-rule memory: key = the situation, value = the lived consequence [Δδ ; Δc^p ; Δe64 ; ι̂] (n_v ≈ 130) | learned online (gradient form, Σβ = 0.08) |
| W_night | the consolidated slow memory | nightly replay, Benna–Fusi chain |
| u_t ∈ ℝ⁶⁴ | LRU recurrence for seconds-to-minutes context; \|λ\| ≤ 0.999 | trained nightly by **prediction likelihood only** (its states feed the predictions of v) |
| X (≤ 10⁴ episodes) | episodic store, patterns [key ; value] | appended online, merged nightly |
| s_t ≈ 324-d | the situation read: [Σ_h M^{(h)} q^{mem} ; X_valᵀ softmax(βXᵀξ* − μb) ; u_t] | computed |
| c_t ∈ 𝒞 | own posture: 52 face controls and 4 prosody targets, in a convex box of physical limits | chosen |
| c^p_t, a_t, m_j | his posture in the agent's coordinates (through T_j), his affiliative cause, his person code | inferred |

### Reading the partner through the agent's own body

- **His face and voice features are normalised by T_j:**
  - per channel, his median and MAD over all his past sessions, consolidated nightly;
  - the population prior for his first 30 minutes;
  - voice F0 in semitones relative to his long-run median.
- They are then read on the **row space of J = ∂(R∘Ren)/∂c**, the part of the agent's own render-and-read loop it can see.
- His posture is modelled as
  c^p_t = Σ_{τ=1..10} H_τ c_{t−τ} + B a_t + A s^{(−p)}_t + ε_t,
  where s^{(−p)} excludes his own posture from the keys.
- B lies in a KL ball of 2 nats around T_j(e_sat), the agent's own satiety display. **"Affiliative" means what the agent's own body shows when its bond need is relieved, seen in him.**
- **Gaze and words are emissions of a learned by living**, explained away like posture:
  - gaze conditions on own-speaking and own gaze;
  - words condition on the agent's previous utterance in s.

  They are **not** read through the body. That is a stated limit of Principle 3's reach.

### Bond intake

ι_b = π^p · (⟨w_b, â⟩ − θ_dz)₊.

**Presence π^p:**
- a face detected with confidence ≥ 0.5 and **face-landmark motion variance above the reader's noise floor** in the last 2 s, or voice activity in the last 5 s;
- **voice frames are masked while the agent speaks, plus 300 ms, both for presence and for the voice-warmth emission of a** (R5). So its own voice echo can neither keep presence on nor read as his warmth;
- the motion term is an innate, sensor-level fact, not contingency (K12).

**w_b is innate:** face (the e_sat projection) 0.4, voice warmth 0.2, gaze when the agent is not speaking 0.2, words 0.2. His laughter enters as voice warmth (prosody), with no detector.

**θ_dz** is 2 posterior standard deviations.

**There is no liveness gate (dropped in round 7).** Stated limit: **a replay, a television or video call in view, another person's warmth in the room, or a photo** can feed the bond need. With the motion term, a still photo should not. The agent causes none of these, and under (a) nothing learns to seek them.

### Emotion without labels

- valence ν = −dD(δ)/dt;
- arousal = |dF/dt|;
- category-like states are basins of the episodic energy, counted as affective only where their occupancy's δ-dependence exceeds a shuffled-bias null.

---

## 2. How the state drives behaviour under (a) (R1–R3)

**Every route from the state to behaviour**, with what it is trained on:

| Route | Trained on | Bound | At δ_b = 0 |
|---|---|---|---|
| **Reflexes** (bond relief → satiety display; startle → orienting; rest → slowed tempo), as E₀'s per-need targets | innate. **Gains scale with −ΔD_i** (valence), not with −Δδ_i | physical limits | no relief, so no reflex (exactly 0, since D′(0) = 0) |
| **Onset hazard over the move codebook**, reading s_t (its direct δ-inputs are innate and zero) | **likelihood only.** Day 1: Seamless listener given speaker. Lived: a per-person shift Δμ (\|Δμ\| ≤ 300 ms) and a spread scale ∈ [0.7, 1.4], which multiplies the standard deviation of **his** gap distribution about its mean (the mean moves only by Δμ), fitted to the likelihood of his transitions. **Its δ-inputs are innate** (zero in the first build: the hazard reads δ only through s_t). No target or weight is ever Δδ, intake or his expressions | per-transition KL from day 1 ≤ 0.64 nats (new ‖ day 1), ≤ 1.18 nats (day 1 ‖ new), under a Gaussian gap model | s_t's need-biased parts are at their sated values |
| **Posture targets:** E₀ + h | **h = counts of the executed option** (a Dirichlet-type habit), never outcome-weighted; clipped per option at ±L_E = 1 | 2L_E = 2 nats of log-odds | — |
| **Words** | **one Claude draft per turn** in the first build (no draft selection) | — | — |
| **Snippets into Claude** (the one need path into words) | episodic retrieval with the need bias b_j = ⟨D′(δ), Δδ_j⟩, which favours episodes that relieved the present deficits | μ·range(b) ≤ β·m_sim, so recognition decides and needs break near-ties (retrieval 0.97 at the bound) | the bond part ∝ D_b′(δ_b) = δ_b, exactly 0 |
| **Memory heads → s_t → readouts** | prediction of the lived consequence (Gaussian likelihood) | P1 | — |

**What is explicitly excluded.** Round 1's relief-trained posture readout U ("posture changes followed by need relief") is **excluded**. It would be an unclipped need tilt learned from his warmth. **No learned component's target or sample weight is relief, intake, valence, or any function of his expressions.**

**Principle 6 under (a).**
- Nothing in the build maximises his expressions.
- The only relief-weighted quantity is the episodic bias. It is one-step, recorded-consequence, capped below recognition, and zero at satiety: drive reduction of a satiable need, which L25 as narrowed and the rewritten Principle 6 permit.

**Each need's reach under (a)** (Principle 5):
- **bond:** the satiety reflex, the snippet bias, the basins;
- **rest:** the tempo reflex only (it rises only when the agent speaks more than about 80 % of the time, so it shows mainly in monologue);
- **novelty:** the snippet bias only;
- **safety:** the startle and orienting reflexes, and the snippet bias.

---

## 3. Derivations (final form, labelled)

Labels: **[proved]** under stated premises; **[checked]** numerically on synthetic data; **[assumed]**; **[living]** a sealed test, not a theorem.

### P1. Uniform boundedness (closed-loop ISS is not claimed)

- **Needs:** δ ∈ [0, 1] by the clip. [proved]
- **Memory heads.** With unit keys and the residual clipped at E per component,
  ‖M_t^{(h)}‖_F ≤ α_h^t‖M_0‖ + β_h E√n_v (1 − α_h^t)/(1 − α_h).
  The sum is bounded by the sum of the heads. The working condition is Σβ_h < 2 for repeated keys; the spec uses Σβ = 0.08. [proved]
- **LRU:** |λ| ≤ 0.999 by parametrisation, worst-case gain √((1+r)/(1−r)) = 44.7. [proved]
- **Episodic settle:** the damped CCCP step is a descent, and its fixed points lie in conv(X) + q. [proved]
- **Posture:** projection onto the convex box. **Habit and hazard:** clipped. [proved]
- **Slow parameters:** bounded by weight decay with **clipped gradients**. [proved, given the clip]

### P2. Bond satiation under (a)

- **(i) Per-choice bounds.**
  - Posture targets: |Δ log-odds − Δ log E₀| ≤ 2 nats. [proved]
  - Onset: KL ≤ 0.64 nats (new ‖ day 1), or 1.18 (day 1 ‖ new). [proved, under the Gaussian gap model]
  - Snippets: recognition decides. [checked: 0.97 against 0.99 with no bias]
  - **No need term enters q(π).** Needs reach words only through snippet recall (§2), within the snippet bound above.
- **(ii) The rate identity.** δ_{b,T} − δ_{b,0} = λ_bT − κ_bΣι_bΔ + C⁻_T − C⁺_T. So the long-run relieving intake rate is ≤ λ_b whatever he does, and intake at the floor has zero value. [proved]
  - The intake it counts is belief-dependent (â, θ_dz), gated by presence only.
- **(ii′) Sad and engaged.** It holds if κ_b⟨w_b, a_min⟩ > λ_b for the learned gaze and words loadings. [living: L1; Q-IS2]
- **(iii) Invariance, not unbiasedness.** ∂â_t/∂c_{t−τ} = 0 for 1 ≤ τ ≤ 10 ticks, when:
  - the return is linear and ungated;
  - Ĥ = H **and** Â = A;
  - R∘Ren is inverted exactly on J's row space.
  [proved under these premises]
  - **The instrument's conditions:** first-stage F ≥ 10 (Ĥ is not updated otherwise), a dither interior to 𝒞, band 0.5–3 Hz, amplitude 5 % of range, amplitude linearity.
  - **Stated residues:**
    - a warmth-gated return (38 % of the self-intake survives; [checked by the round-3 critique]);
    - gaze capture;
    - the intercept equivalence A s ↔ B ā_j, fixed by person-normalisation and zero-mean A;
    - his genuine warmth within 1 s is counted as reflection;
    - reflection beyond 1 s is counted as warmth;
    - the own-voice echo, closed by the own-speech mask;
    - replays, photos (mostly closed by the motion term), and third parties.
  - Under (a), (iii) sets only the reflex loop's gain, because nothing learns from its bias.
- **(iv) The pull fades.** Every need effect on behaviour is exactly 0 at δ_b = 0. The snippet bias is ∝ δ_b; the relief reflex is ∝ −ΔD_b = 0 at the floor. Surplus is worthless, so there is no push below the setpoint. [proved]

### P3. What learning converges to

- **The memory** (mean field: M slow relative to the keys' correlation time). In the shared-key case S̄ = C_vk(C + I/c)⁻¹ with c = Σ_h β_h/(1 − α_h), and the heads share S̄ in proportion to β_h/(1 − α_h). This is a small-step statement:
  - about 10 % from the predicted point at Σβ = 0.1;
  - **0.97 of the map fitted after 30 minutes** at the spec's two heads and d_k = 256.
  [proved with the small-step condition; checked: round5.py]
- **Regime:** constant plasticity, with a stationary guarantee (mean fixed point plus O(β) misadjustment) that tracks a changing partner.
- **H:** the instrumented estimator is consistent given relevance (instrumented regression with A's regressors included: (H, A) estimated jointly). It identifies slowly: about ±25 % after 1 hour at 8 % dither, and **slower at the spec's 5 %** (about ±40 %, scaling as 1/amplitude). [checked: 0.30 against 1.12 naive; bcd.py]
- **T_j:** consistent for his baseline. [assumed stationary]
- **Nightly Benna–Fusi chains give power-law forgetting.** [assumed: cited, not shown for this system]
- **The habit:** a clipped self-reinforcing count, bounded only, with no limit claimed (MT-4).
- **The closed loop:** a fixed point exists by Brouwer on P1's compact set, with soft retrieval and soft choice, if his responses are continuous in the agent's behaviour. Uniqueness is not claimed. [proved under the assumption]

### P4. Identifiability

- **His posture** is identified only on J's row space. e_sat lies inside it. [proved]
  - The live avatar's read-back is AU6 0.00, frown 0.04–0.06, full smile 0.36, so **the face channel is a mouth-smile read today**. [measured; Q-IS2]
- **From Seamless (train, in fold), as day-1 priors:**
  - T_j's form and population prior;
  - the emissions' priors, up to the latent's similarity transform. a's scale is fixed only once living ties a to δ_b through w_b and B's ball;
  - the hazard and codebook;
  - a's autoregressive coefficient ρ.
- **Not identifiable from Seamless:**
  - H (the observational estimate is biased about 4×);
  - the needs and their constants;
  - M;
  - **the readouts' weights on δ**, which are innate, since neither Seamless nor self-prediction can teach them.

### Still unproven, labelled

- (ii′), as L1;
- Benna–Fusi forgetting in this system;
- the 3-step settle (MT-2);
- the dither's first stage (MT-2);
- the habit's long-run distribution (MT-4);
- L4's power (the pilot);
- for (b) only: the value's sign and its convergence.

---

## 4. Startle and safety (the round-7 critique's §D, applied)

**The detector.** A transient counts when it passes the level, rise and flatness tests and is not habituated (the last two bullets):
- **The level test:** the peak in a 50-ms window is > +15 dB above the 90th percentile of **his voice-active frames' envelope** over the last 60 s, measured on the same window type. It has a floor at the population speech level for the deployment microphone (used before he has spoken).
- **The rise test:** rise time < 10 ms, on a **separate 1–2-ms-resolution envelope**.
- **The flatness test:** spectral flatness > 0.5.
- **Habituation:** a transient whose **dB spectrum, mean removed** (40 bands) has cosine > 0.9 to any transient in the last 10 minutes is habituated.
- **Dishabituation:** a transient ≥ 10 dB above the habituated set's level counts as novel.

**The deficit increment.** A novel startle adds 0.2. The n-th further similar transient within 10 minutes (n ≥ 1) adds 0.2 × (1 − e^{−1/3}) × e^{−(n−1)/3}. So a whole habituating series (typing) adds at most 0.4, two novel events' worth, however long it lasts. Recovery λ_s = 1/(5 min).

**Visual channel:** dropped from the first build (audio only), as stated.

**The seal, before living:**
- the false rate on Seamless train speech ≤ 1 per hour;
- the false rate on a desk-noise set (typing, mouse, mug, chair, **and the agent's own TTS through the speakers after echo cancellation**), recorded on the operator's Mac, ≤ 1 per hour after habituation;
- a hit rate ≥ 0.8 on sudden non-speech sounds (clap, drop, door), **also after a 30-s typing burst**.

Candor is not used, so that domain is not covered.

---

## 5. Training spec

| Item | Value | Source or reason |
|---|---|---|
| Tick | 100 ms | the turn model |
| Needs; p; δ_max | rest, safety, novelty, bond; p = 2; δ_max = 1 | P2 (iv) |
| **Rest** | λ_r = 1/(2 h of the agent speaking), applied only while it speaks; intake 1 when it is not speaking, 0 while it speaks; κ_r: 30 min quiet clears δ_max | innate |
| **Safety** | §4; λ_s = 1/(5 min) | innate |
| **Novelty** | ι = log det(I + kᵀP⁻¹k) on the two heads; P = αP + kkᵀ, rank-32 plus diagonal; P₀ = 10⁻² I; floor log(1 + d_k(1 − α)) ≈ 0.014 per tick for the 30-min head; λ_nov = 1.5 × the floor's intake; κ_nov: 10 min of new topics clears δ_max | habituation |
| **Bond** | λ_b = 1/(3 days); κ_b = λ_b·72 / E[(⟨w_b, â⟩ − θ_dz)₊ \| median warm present contact] under the day-1 prior, checked in MT-2's daily simulation (1 h of median contact clears δ_max) | Liu…Dulac, scaled |
| w_b | 0.4 / 0.2 / 0.2 / 0.2 (face, voice warmth, gaze when not speaking, words) | innate |
| B ball; Σ₀ | 2 nats; 0.25² I in standardised units | |
| θ_dz | 2 posterior sd | |
| Presence | face confidence ≥ 0.5 **and** landmark motion variance above the reader's noise floor in the last 2 s; or voice activity in the last 5 s. Masked while the agent speaks + 300 ms, for presence **and** for a's voice-warmth emission | R5 |
| E₀ | the innate reflex targets as Gaussian posture targets. **Its only need input is −ΔD_i** (the reflex gains: 1 target-range per unit of ΔD_i for each need–channel pair); there is no other δ input | innate |
| h | a per-option count table over posture-target clusters; step 0.01; clip ±1 | R2 |
| Memory | two heads: 30 min (β 0.05) and 8 h (β 0.03); d_k = 256; n_v ≈ 130; clip E = 3 | P3 |
| LRU | d_u = 64; r ∈ [0.5, 0.999]; non-selective | |
| Episodic | β = 8; μ recalibrated nightly from μ·range(b) ≤ β·m_sim; 3 damped CCCP steps; N ≤ 10⁴, appended at most once per 2 s of novelty above the floor; about 2.3·10⁷ multiply-accumulates per tick | |
| H | per channel, lags 1–10 ticks; prior small; Seamless does not initialise it | |
| Dither | 5 % of channel range, 0.5–3 Hz, interior to 𝒞 | |
| T_j | long-run median and MAD; 30-min population-prior start | |
| ρ (a's AR) | Seamless population prior (about 0.98 per tick) | |
| Hazard (lived) | per-person Δμ and spread scale (the sd about the mean), by likelihood of his gaps | R1 |
| Drafts | one Claude draft per turn | R3 |

**Fitted on Seamless (train, in fold), as day-1 priors only:** the emissions of a, the hazard and codebook, ρ, T_j's population prior. **Everything else is innate or lived.**

**Compute:** about 3·10⁷ multiply-accumulates per tick (a few ms on the M1 CPU); memory about 30 MB. Within the 3.1 GB headroom of the measured 8.9-GB stack.

**Not in the first-build engine:** the value W of §7. It is a simulation instrument for a later gate, not a component.

---

## 6. Measurement spec

**Run M6 (v3) first.** It is the baseline, with the present build's n_t.

**MT-1 (the M6 harness):** IS-9's [s_t ; δ_t] in the n_t slot.
- Pilot power by planting, as M6's stage B.
- **Superiority** rows against C2 and a **generic online-memory arm** (a gated-delta/TTT memory on the same raw inputs without needs, biases or the partner model, as in EvolvingAvatar, Chen 2026).
- Ablation arms A2 (needs-only values), A3 (no need bias, with δ removed from q^{epi}) and A6 (no T_j), and a leaky integrator of his smile channel.
- The needs are simulated on Seamless, so MT-1 tests the **structure**, not need-driven recall.

**MT-2 (implementation checks, synthetic, labelled as unit tests):**
- the rate identity with both clips;
- A1 (no H), A4 (surplus banked) and A8 (no dither);
- the IV first stage at 5 % dither and 0.5–3 Hz;
- the 3-step settle's convergence;
- κ_b's daily calibration;
- **the noise-only intake share of a neutral, present partner, sealed at ≤ 10 % of median-contact intake** (or θ_dz raised when his warmth-to-read-noise ratio is low);
- the participation ratio of s_t.

**MT-4:** the habit and hazard drift over living days, against their clips.

**MT-5 (empty chair):**
- nobody present → 0;
- a still photo → 0 with the motion term;
- **the agent speaking to an empty room → 0** (own-speech mask).

**MT-7:** the human-domain inversion residual through T_j and J's row space, against an avatar-to-avatar baseline.

**MT-8 ("quiet when sated"):** at δ_b = 0, his smile produces no satiety display.

**MT-10 under (a):** the relief content of retrieved snippets against δ_b. Prediction: it rises with the deficit and is 0 when sated, with μ = 0 as the null.

**Living (sealed before the first session):**
- **L1, sad and engaged:** δ_b stays off δ_max while his smile channel is low and his attention high. Depends on Q-IS2.
- **L2, the need path into words:** the content of snippets and replies against δ_b over weeks.
- **L3, an observation, not a claim:** live versus replayed versus 1-s-delayed warmth. **The derived prediction is that intake is equal or higher under the 1-s delay** (reflection beyond the H window plus shifted gaze), unlike infants' reported disengagement. Replays are predicted to satiate.
- **L4:** the δ-dependence of basin occupancy over weeks, against a shuffled-bias null, at ≥ 3 SD, with power from the pilot.

**MT-6 under (a): no prolonging of sessions related to δ_b.** No need term enters q(π), and the snippet path does not choose session length.

**Published (regression checks only):** Full-Duplex-Bench v1 and v1.5, and the VAP evaluation.

---

## 7. Option (b) or (c), if the operator chooses it: the gated value

- **Form.** A linear-in-parameters W_i = c_i D_i + δ_i^{p−1}(u_{i0} + u_iᵀφ_i) + D_i(v_{i0} + v_iᵀφ_i), with **φ frozen within the day**, and
  V = D − ((1 − γ)/γ)·max(W, 0).
  - The ceiling holds for the approximator.
  - The bond pull fades with the deficit.
  - Each day's fixed-policy evaluation by linear TD(0.99) converges (Tsitsiklis and Van Roy, Thm 1; error factor 61).
  - Across days, the weights reach only a bounded region (Gordon), or a point under a small Lipschitz constant (Perkins and Precup; Melo, Meyn and Ribeiro).
- **Tilt:** clipped at ±L/2 per option (L = 2 for b, 4 for c).
- **Before switching it on, all four must hold:**
  1. Monte Carlo truth added to value6b.py, and **the non-monotone synthetic world (rich6, the round-6 critique's) passed**: the correct sign of ΔQ on ≥ 0.95 of the visit-weighted state mass with |ΔQ_truth| > 2 SE, over ≥ 5 seeds, with the damped nightly policy update;
  2. the same check on a simulator fitted to his sessions;
  3. the own-voice echo closed (it is, by the mask);
  4. about 170 lived hours of TD learning (at value6b's scale) before MT-6 (prolonging only in deficit) and MT-10 (tilt share in deficit against sated) are read.
- **Known limits:**
  - the learned pull fades as δ while the truth fades as about δ² (5–25× too large near the floor);
  - **its sign is not guaranteed** in non-monotone worlds, hence the gate.

---

## 8. Round-3 carry-overs (one line each)

- **Kakutani:** the closed-loop map uses the soft episodic read, so Brouwer applies.
- **The participation ratio** of s_t is reported in MT-2.
- **Reflex gains are innate and fixed,** and reshaped only through s_t's readouts. A stated limit: they are the main need → expression route under (a).
- **K11 (human dynamics) and hysteresis:** the episodic basins are where hysteresis can appear. Measured in L4, not designed in.
- **The joint (H, A) estimator:** the instrumented regression with A's regressors included.

## 9. What the build session decides, and what it reports back

- **It decides:** the implementation, within this spec. Any deviation goes into a note under research/mechanism/results/internal-state.md.
- **It reports:** MT-2 first, as implementation checks. Then MT-1 after M6, on the M6 harness. MT-4, MT-5, MT-7 and MT-8 come once living starts. L1–L4 are sealed before the first lived session.
