# A7: The coupled-mode dyad. Two bodies as one selective dynamical system, read from the inside

Designer A7. Lens: a dyadic dynamical system. IS-v2 round A, 2026-12-01. Written independently: no other candidate or critic file in this folder was opened. Follows the designer brief with both addenda. Under Addendum 2, item 10 lists open parts and does not assess novelty.

Sources used, from the notes: Kelso 2009 (VPI, HKB coupling); coordination-synthesis.md; Hoehl 2021; Ravreby 2022; Galbusera 2019; Golland 2019; Brunton 2022 (Koopman); Lusch 2018; Bollt 2018 (EDMD-M); Godara 2026 (CSA); Ostrow 2023 (DSA); Lu and Bassett 2020; Pecora 2014; Yoshida and Man; Gated DeltaNet; LRU; LaCT; Benna and Fusi; Borkar; Keramati and Gutkin; Laurençon; Liu…Dulac 2025; Lee, Chen and Tye; Rychlowska 2014; Meta 2025 (Seamless) with the Seamless dataset notes; the GPU fact sheet; GEM; De Lange; Full-Duplex-Bench; VAP; Moulder 2018; Kauttonen 2023; IS-9, for its carried constraints only; and the repo's earlier coupled-dynamics sketch and its critique (slaving, one dial), used as failure cases to design against.

---

## 0. Summary

**The agent's internal state is not the agent's state. It is the state of the dyad as the agent's own body lives it.**

**Level 1: the mode field.** One learned body model is applied, with shared weights, to both people. In each of 8 layers there are N = 512 modes, and each mode is a pair of complex amplitudes (me_k, you_k) ∈ ℂ².

**Level 2: the coupling operator.** Each pair evolves under a 2×2 complex joint operator. That operator is itself a state variable with its own dynamics. Its coordinates are the vocabulary of interpersonal coordination:
- **the joint pattern**, a point on a Bloch sphere: who carries the shared motion, and at what relative phase (in-phase, anti-phase, lead, lag);
- **the persistence and rhythm** of that pattern;
- **the lock strength**: how fast deviations from the pattern die;
- **the detuning**: how fast the relative phase slips;
- **the transfer**: how strongly deviations are drawn into the pattern.

**How the operator moves.** It is driven by content (words, prosody, faces, needs, relationship) through an exchange-equivariant selection network. It is also entrained by the dyad's own realised co-motion, through a Hebbian (Oja) flow on the sphere: rapport forms inside the dynamics.

**Emotion.** Emotion is the trajectory of this coupled system, above all of its coupling operator. Nothing is named.

**Reading the partner.** The partner is read through the agent's own body in the most literal sense available. The mode recursion is linear in its inputs once the operator is given, so the agent's own mode field splits exactly into "what I put into me", "what you put into me", "what I put into you" and "what you put into you". **"What you put into me" is the reading.** Bond intake is that component projected onto the agent's own relief pattern. "What I put into you" is the model's own prediction of my echo in you, and it is subtracted before intake.

**Needs.** Needs are reserves fed by such fluxes, and fields over the dyad's regime space (boredom, unpredictability). They act on the coupling only through ∇D, which is zero at satiation.

**Learning by living** happens at four depths:
- the operator's own Hebbian flow (seconds to minutes);
- fast cross-mode coupling weights trained by a gated delta rule on the dyad's prediction errors (minutes to a session);
- a per-person remembered coupling operator, consolidated in a Benna–Fusi chain (days to months);
- nightly low-rank adapters (weeks).

**Training.** All 4,065 h of Seamless, both people, as one exchange-symmetric prediction problem.

| | |
|---|---|
| Fast state | 8 × 512 × ℂ² = **16,384 reals** of amplitudes, plus **40,960 reals** of operator state, plus **196,608 reals** of fast coupling weights |
| Per-person memory | ≈ 1.3 M reals |
| Parameters | ≈ **60 M** |
| Training | ≈ 35–55 A100-h for a full run, ≈ **$65–100**, plus one-time feature extraction from video of ≈ **$400–900**; sweep ≈ $500 |
| Inference (estimate) | ≈ 4–8 ms per tick at 15 Hz on the M1 Pro, < 1 GB |

**Main limits.** No beliefs or intentions of the partner. No emotions about absent things except through words. Escalation is bounded by construction. The needs and their forms are innate. "One body" is assumed for a human and an avatar.

---

## 1. The state

### 1.1 The core operation: the coupled-mode step

**Notation.**
- Tick Δ = 1/15 s.
- Two streams, p ∈ {a, b}: a is the agent ("me"), b is the partner ("you").
- In layer ℓ, mode k: amplitude h_{t,k} = (h^a, h^b) ∈ ℂ² and operator state Ξ_{t,k} = (q, ν_p, ν_q, η).
- Layer indices are dropped where clear.

**Level 1, amplitudes (linear in the inputs, given the operator):**

 h_{t,k} = A(Ξ_{t,k}) h_{t−1,k} + g_{t,k} · ( (B u^a_t)_k , (B u^b_t)_k ) (1)

 A(Ξ) = Q(q) E(ν_p, ν_q, η) Q(q)^H, Q(q) = [ q , q^⊥ ] = [[q₁, −q̄₂], [q₂, q̄₁]] ∈ SU(2)

 E = [[ e^{Δν_p}, c ], [ 0, e^{Δν_q} ]], c = η (e^{Δν_p} − e^{Δν_q}) / (ν_p − ν_q), then clipped (below).

- B ∈ ℂ^{N×d} and the readout C are shared by both streams.
- The output is y^p_t = Re(C h^p_t) + D ⊙ u^p_t.
- g is an input gate that carries the LRU normaliser √(1 − |e^{Δν}|²).

**Meaning of the operator coordinates:**

| Coordinate | Meaning in the dyad | HKB / coordination term |
|---|---|---|
| q = (cos θ e^{−iφ/2}, sin θ e^{iφ/2}), a point on the Bloch sphere CP¹ | the **joint pattern** this mode is drawn to. **θ** = who carries it: θ < π/4 means I carry more, θ = π/4 equal. **φ** = relative phase of you against me in this mode: 0 in-phase (mirroring), π anti-phase (complementing, alternation), in between lead or lag | sign or mode of coupling (μ in Kelso's K = (A + B(x − μy)²)(ẋ − μẏ)); role asymmetry |
| ν_p = −α_p + iω_p | persistence and rhythm of the shared pattern ("us") | common frequency |
| ν_q = −α_q + iω_q | dynamics of the deviation from the pattern ("you versus me") | |
| **lock** λ = α_q − α_p | > 0: the dyad is drawn into the pattern. ≈ 0: free. < 0: the pattern dissolves faster than deviations (dispersal) | coupling strength a, b |
| **detuning** δ = ω_q − ω_p | relative-phase slip rate; with λ ≈ 0, dwell and escape (metastability) | δω |
| **transfer** η | non-normal capture of deviation energy into the pattern: being drawn in | (none in HKB) |

**Level 2, the operator's own dynamics.** A selection network Sel reads, at every tick:
- the exchange-symmetric part of the layer input, σ_t = u^a + u^b;
- the antisymmetric part, δu_t = u^a − u^b;
- the slow context c_t: the relationship code r_j, which is symmetric.

It emits, per mode:
- a generator Ω_t ∈ su(2);
- target rates ν*_p, ν*_q;
- relaxation gains κ_p, κ_q ∈ (0, 1];
- a target transfer η*;
- a Hebbian gain β_t ≥ 0;
- the input gate g_t.

The operator then moves:

 q_t = normalise( e^{ΔΩ_t} q_{t−1} + Δ β_t (I − q q^H) M_t q_{t−1} ), M_t = h̄ h̄^H / (‖h̄‖² + ε) (2)

 ν_{p,t} = ν_{p,t−1} + κ_p (ν*_p − ν_{p,t−1})
 ν_{q,t} = ν_{q,t−1} + κ_q (ν*_q − χ c̄_t − ν_{q,t−1}), c̄_t = |q^H h̄|² / (‖h̄‖² + ε) (3)

 η_t = η_{t−1} + κ_η (η* − η_{t−1})

h̄ is the mode amplitude at the start of the current chunk (§1.4: the feedback from amplitudes to operator acts once per chunk of 16 ticks, ≈ 1.07 s, in training and live alike).

What the second terms do:
- **The second term of (2)** is Oja's rule on the sphere. **The pattern turns toward the co-motion the two bodies have actually been making.**
- **The χ c̄ term of (3)** strengthens the lock in proportion to how much of the mode's energy really is in the pattern. **Rapport raises synchrony; synchrony raises rapport** (Hoehl 2021, bidirectional), bounded by (P1).
- **The novelty need** (§4) works against both (escape from lock: Dahan, via Hoehl; Ravreby).

**Properties:**
- **(P1) Stability for every switching sequence.**
  - Re ν is parametrised into [−1/τ_min,k, −1/τ_max,k]. Bands per mode: τ_min = 0.1 s, and τ_max log-uniform from 0.3 s to 2 h across modes.
  - c is rescaled so that σ_max(E) ≤ ρ_k := e^{−Δ/τ_max,k} < 1. The 2×2 singular value has a closed form, and the rescale is c ← c · min(1, (ρ_k − max|e_i|)₊ / |c|).
  - Q is unitary, so ‖A_t‖₂ ≤ ρ_k at every tick, whatever q, ν and η the operator takes.
  - Hence ‖h_t‖ ≤ ρ_k‖h_{t−1}‖ + g_max‖b_k‖‖u‖. With normalised inputs, this is input-to-state stability.
  - The operator state lives on CP¹ × (bounded half-planes) × (bounded disc), so it is bounded by construction.
  - **What stability does to energy.** Energy never grows from one step to the next. Transfer moves energy between the deviation and the pattern; it does not create energy.
- **(P2) Exact exchange equivariance.** Let S = [[0,1],[1,0]] swap the two people.
  - S Q(q) = Q(Sq) diag(1, −1). Hence S A(q, ν_p, ν_q, η) S = A(Sq, ν_p, ν_q, −η), and S M S is the co-motion of swapped amplitudes.
  - Sel is built so that the rates, κ, β, g and the even part of Ω are even functions of δu (functions of σ, δu ⊙ δu, |δu| and c), while η*, the odd part of Ω and the antisymmetric input terms are odd functions of δu (bias-free tanh networks of δu, multiplied by even networks).
  - Then swapping the two input streams swaps every amplitude, every operator and every output exactly, for all t.
  - **The same weights are "my body" and "your body". "You" is computed by the network that is "me", with the roles exchanged.**
- **(P3) Exact source superposition.** Given the realised operator path {Ξ_t}, (1) is linear in the inputs. If the inputs are split into sources, u = Σ_s u^{(s)}, the amplitudes split exactly: h = Σ_s h^{(s)}, each driven by its own source through the same A(Ξ_t). Each h^{(s)} has a me-component and a you-component. Layer 1 keeps four source tags (§1.2), which gives the agent, natively, the quantities:
  - me←you (what you put into my body);
  - me←me;
  - you←me (my predicted trace in you);
  - you←you.

  The attribution is conditional on the path, not counterfactual: it says what you contributed along the operator path that actually happened.
- **(P4) The coordinates are the regime vocabulary.** The trajectory of (θ, φ, λ, δ, η, ν_p) per mode, together with the amplitudes, is the object in which emotion is sought (§2). No post hoc fitting of coupled oscillators is needed: Butler's rties fits 8 parameters per dyad after the fact, whereas here 10 reals per mode per tick are a state of the system.

**Cost.**
- **Live, per tick and layer:** O(N) 2×2 complex mat-vecs, an SU(2) exponential per mode (closed form), the Oja step per chunk, and the selection network (O(d·r + r·13N)).
- **Training:** within a chunk, (1) and the input-driven parts of (2) and (3) are associative:
  - SU(2) products;
  - affine recurrences for ν and η;
  - (A, x) composition for h.

  So they run as a parallel scan. Only the per-chunk Hebbian and coherence feedback is sequential: 169 sequential steps for a 3-minute interaction.

### 1.2 The whole state X_t

| Block | Content | Size (reals) | Timescale | Learned from |
|---|---|---|---|---|
| Mode amplitudes H_t | 8 layers × 512 modes × ℂ² | 16,384 | 0.1 s – 2 h (per-mode bands) | the dynamics; Seamless shapes B, C, Sel |
| Coupling operators Ξ_t | 8 × 512 × (q ∈ ℂ², ν_p, ν_q, η ∈ ℂ) | 40,960 | 0.1 s – minutes (κ), plus Hebbian | content via Sel (Seamless); co-motion (live) |
| Source tags (layer 1) | h split by source: partner, own-expressive, own-words, interoceptive (and a reflection tag, §4.2) | 5 × 2,048 = 10,240 | as layer 1 | exact by (P3) |
| Fast coupling weights F^{ab}, F^{ba} (layers 3–8) | 2 × 6 × 128 × 128, cross-mode, cross-stream | 196,608 | ~1–20 min | gated delta rule on prediction errors (§5) |
| Need reserves δ | bond: general 8 plus per-person 8; novelty 4; predictability 4; rest 4 | 28 (+8 per person) | minutes – days | innate dynamics |
| Need fields | visitation density ρ_t(z) and surprise map s_t(z) over the regime embedding z ∈ ℝ³² (512 random Fourier features each) | 1,024 + 32 | minutes | the lived trajectory |
| Relationship store, per person j | r_j ∈ ℝ²⁵⁶; consolidated operator Ξ̄_j (40,960); fast-weight chain F̄_j^{(1..6)} (≈ 1.18 M); baseline T_j (median and MAD per input channel); reserve δ_{b,j} | ≈ 1.3 M | days – months | living (§5) |
| Episodic store | ≤ 20,000 moments: key = (slow-mode summary 256, z 32, person); value = transcript excerpt and pointer to the feature stream | ≤ 100 MB | months | living |

### 1.3 The stack

**The lift Λ (one body).** Per stream, at 15 Hz, after the per-person baseline T_j, the inputs are:
- **face:** 52 blendshape-like coefficients, 6 head pose, 4 gaze. This is the engine's own reader (MediaPipe-class), run on the Seamless video and live alike;
- **prosody:** 8 values. F0 in semitones relative to the person's median, F0 range, energy, spectral tilt, voicing, speech-rate proxy, time since last pause, HNR;
- **audio latent:** 64, the PCA of Mimi continuous latents;
- **words:** 128 at each word end. A projected embedding of the last ~8 words, plus a word-onset flag;
- **flags:** voice activity, presence, own-speaking mask;
- **upper body:** 54 (SMPL-H 6D for 9 joints; masked when absent);
- **interoception:** 24 (§4.4). Only the agent's stream carries it. It is zero for Seamless people and for the partner.

Modality MLPs are summed, then a causal depthwise convolution (kernel 4) and RMSNorm give d = 512. **Λ is shared by both streams.**

**Layer ℓ (× 8).** Two residual streams x^a, x^b with shared weights.
1. Cross-stream input: u^a = W_s x̂^a + W_o x̂^b and u^b = W_s x̂^b + W_o x̂^a, where x̂ = RMSNorm(x).
2. Sel, then (2)–(3), then (1).
3. Output y^p = Re(C h^p) + D ⊙ u^p.
4. **Fast coupling read, in layers 3–8:**
   - y^a += W_F F^{ab}_t k(x̂^b), "how you move me, learned with you";
   - y^b += W_F F^{ba}_t k(x̂^a), "how I move you";
   - keys k(·) = normalise(W_k ·) ∈ ℝ¹²⁸.
5. Residual, then a gated MLP 512 → 1536 → 512 per stream.

**Heads.** Shared weights, applied to both streams in training and to stream a live:
- predictive distributions of the stream's own features at horizons h ∈ {1, 3, 8, 15, 45} ticks (diagonal Gaussian mixtures, 4 components);
- a VAP head: a 256-class future voice-activity code over 2 s for both speakers, from (y^a, y^b) in both orders;
- discrete-time hazards: own speech onset, backchannel-word onset, non-lexical vocalisation onset, gaze shift;
- a contrastive embedding of the stream's next utterance;
- the log number of words in its next turn;
- auxiliary heads: the Seamless 137-d Imitator code (where released) and SMPL-H;
- the intake predictor f_ψ (§4.4).

**Sizes.** Per layer:
- W_s, W_o: 0.52 M;
- B, C: 1.05 M;
- Sel: low rank 1,536 → 256 → 13·512, 1.8 M;
- MLP: 2.36 M;
- fast-weight projections: 0.2 M.

That is ≈ 6 M per layer and ≈ 48 M for 8 layers. With the lift (≈ 4 M) and the heads (≈ 8 M), the total is **≈ 60 M parameters**.

### 1.4 What is innate and what is learned

| Innate (forms, body, reflexes) | Learned |
|---|---|
| The form of (1)–(3): two-stream shared body, SU(2) pattern, Schur rates, Oja feedback on the operator, chunk length 16 ticks, the stability clip, the parity constraints | Λ, B, C, D, W_s, W_o, Sel, MLPs, heads (Seamless, both people) |
| Mode time-constant bands; χ's bound | fast weights F (living); κ, β, α_F, β_F schedules (meta-learned on Seamless) |
| Need set, reserve dynamics, leak and intake constants, potentials D_i, dead zones, the forms of the need gates (§4.4) | the satisfier structure: which joint patterns predict intake (f_ψ, F^{ab}) |
| The satiety display variants (in the agent's own control space); the presence gate; the own-voice mask | the satiety signature, computed through learned Λ and layer 1 |
| Avatar physical limits (range, rate, acceleration, second-order actuator); Kokoro ranges | avatar and voice adapters (self-babbling) |
| Reflexes: blink, startle, orienting, satiety display, breath pauses | relationship codes, consolidated operators, adapters (living) |

---

## 2. Emotion as regimes and trajectories of the coupled system

### 2.1 What emotion is here

**An emotion is a trajectory of the coupled system:**
- above all of its coupling operator field Ξ (the 4,096 Bloch points and their rates, per layer and mode);
- with the amplitude field H;
- with the agent's need reserves.

It is a passage from one metastable region of this joint space to another, or a characteristic excursion out of one and back. Nothing is named inside the engine.

**Derived quantities, never set:**
- **Valence:** v_t = −dD_t/dt, with D = Σ_i D_i(δ_i) (Keramati; Tschantz). It is signed, graded and anchored only to innate needs.
- **Arousal:** a_t = Σ_k ‖h_{t,k} − h_{t−1,k}‖² / Δ, the power of the agent's mode field, person-normalised. It is not tied to instability: Zhang 2016 found human arousal higher in stable coordination, and here a strong, persistent lock with large amplitude is high-arousal.
- **Locus (self versus other):**
  - ω_t = E(me←you) / E(me), the share of the agent's own layer-1 energy that the partner put there;
  - ω ≈ 1: "being moved" (contagion);
  - ω ≈ 0: self-generated.

  This is the self–other distinction that Hoehl and Gallese require for concern rather than distress, and it is a native quantity, not an inference.
- **Relational stance:**
  - the field of patterns (θ, φ) and locks λ;
  - "with you" means in-phase lock on the expressive modes;
  - "complementing you" means anti-phase lock;
  - "leading" means θ < π/4 with phase lead;
  - "drifting apart" means λ < 0;
  - "unsettled" means λ ≈ 0 with δ ≠ 0 (phase slips).

  These are descriptions for analysis, not variables.
- **Mixed and conflicting states:** different modes are in different regimes at once. For example:
  - fast expressive modes locked in-phase (mirroring a smile);
  - turn and voice modes anti-phase (alternation);
  - a slow warmth mode with the partner leading;
  - a minutes-scale mode dispersing.

  The needs can also pull against each other (§4.3).
- **Mood** is the position of the slow modes and slow operators (τ > minutes). **Temperament** is the slow weights: adapters and the selection network. **A relationship** is the remembered operator Ξ̄_j.

### 2.2 How the regions are found (offline; the engine never sees the result)

1. **The coupling signature.** For each tick, take the energy-weighted histogram of (cos 2θ, sin φ, cos φ, λ, δ, |η|) per layer and per time-constant band (8 layers × 4 bands × 6 statistics × 8 bins). Project it to z ∈ ℝ³² by PCA, fitted on Seamless held-out joint states. Concatenate the slow-mode summary, ω and δ_needs.
2. **Transfer-operator metastability** (Brunton §4.3):
   - k-means microstates (k = 500);
   - transition matrices at lags of 1, 5 and 20 s;
   - implied timescales;
   - PCCA+ into metastable sets, with their number fixed by the spectral gap.
3. **Slow-point analysis** (Sussillo and Barak; Maheswaranathan; JSLDS):
   - freeze the inputs at empirical input clusters (partner speaking, mutual silence, own speaking, overlap, laughter-like vocalisation);
   - minimise ‖X_{t+1} − X_t‖² over the joint amplitude-and-operator state;
   - the linearisation at a slow point is read directly from the Schur blocks.
4. **Koopman coordinates.** Each mode is an approximate Koopman eigenpair of the dyad on the shared lift. |h| gives isostable coordinates ("how far from rest") and arg h isochrons ("where in the episode"; Brunton §2.2). VAMP on the slow state gives the leading slow eigenfunctions.

### 2.3 How they are shown to be affective (no labels anywhere)

| Test | Data | Pass |
|---|---|---|
| T1 need dependence | lived days and simulated lives (§9.3) | regime occupancy P(R ∣ δ) varies with the deficits beyond a block-shuffled-need null (person-cluster bootstrap) |
| T2 valence signature | the same | transitions R → R′ carry a consistent sign of ∫v dt across occurrences, against shuffled pairings |
| T3 dyadic consequence | Seamless held-out humans (no needs) | regimes found on human joint states predict the next 10–60 s of both people's low-level behaviour (non-lexical vocalisation onsets, smile intensity, gaze aversion, speech rate, and the bond-intake functional applied to humans) beyond partner-swapped and segment-shuffled surrogates (Moulder 2018), and beyond the regimes of a single-stream ablation |
| T4 relationship | Seamless V02 (205 people with both familiar and stranger sessions); V00 repeat pairs | occupancy differs familiar against stranger, within person, without the label ever entering training; it drifts across a repeat pair's sessions |
| T5 grounding (evaluation only) | replayed transcripts | Claude names regimes from transcript snippets drawn from each. Measured: name agreement across replays, and the adjusted Rand index of the name partition against the regime partition. The released 1P-IS and 3P-IS free texts are compared qualitatively. Never trained on; the classifier fields are never read |
| T6 steer and lesion | live and replay | moving the state to a regime's slow point changes face, voice and timing; the lesions are in §9.5 |

---

## 3. Reading the partner through the agent's own body

**3.1 One body.**
- The partner's features pass through the same lift Λ and the same layers as the agent's own. The b-stream is "you, as my body would be doing what you do".
- The heads predict a stream's own features from its state, so Λ and the heads together form the agent's production model and its amortised inverse. Training makes them mutually consistent on 4,284 people's bodies.
- The agent's own avatar and voice enter the same coordinates through self-babbling adapters:
  - avatar controls → render → the same face reader → features;
  - Kokoro parameters → the same audio features.
- Nightly, a self-consistency loss on the agent's own lived stream (§5.3) refines an input-domain adapter on its own stream only. The obligation B2 is met this way: the population body is the day-1 g_self, and self-observation refines it.
- The partner's features are always normalised by his own long-run median and MAD (T_j), with a population prior for his first 30 minutes.

**3.2 Two stages: tracking and being moved** (Hoehl 2021).
- **Tracking.** While he is present, his lifted features drive the you-component. The b-stream heads predict his next features. This is always on, and it is knowing.
- **Being moved.** Whether his activity enters the agent's own modes, in which pattern and how strongly, is the coupling operator Ξ. Ξ is selected by content and entrained by co-motion, mode by mode. So he can be fully modelled and not mirrored, mirrored on one mode and complemented on another, or followed at a lag.

**3.3 The coupling is the reading.** What the agent knows of him, as it bears on its own state, consists of three things, all made of its own body's response:
1. **me←you** (P3): the part of the agent's own mode activity that his input put there, along the realised coupling path. It feeds bond intake (§4.2), the locus ω (§2.1), and, through the higher layers, everything the agent does.
2. **The operator field Ξ:** how the two bodies are presently coupled, mode by mode. This is the relationship in the present tense: "I know you by how we move together".
3. **F^{ab}:** what this particular person has come to do to the agent's body, learned with him (§5.2).

There is no classifier and no estimated "his emotion" variable. The you-component is used for prediction (timing, contingency); its affective meaning for the agent exists only as what it does to the agent's own modes.

**3.4 The operator view.**
- On the shared lift, mode k of me and mode k of you are the same observable of two bodies: one dictionary for both, as in Bollt's EDMD-M. Each 2×2 block is the restriction of the dyad's Koopman generator to that pair.
- The correspondence between your modes and mine is the identity on the shared lift. That is a composition operator by construction, which is the requirement Godara's CSA states for an intertwiner.
- Sharing the lift is the "pin" that Bollt's Theorem 3 needs to fix per-mode scale and sign. So "your smile" cannot be read as "my anti-smile" at equal rates.
- Person-specific departures from "one body" are absorbed in two places:
  - T_j (scale and offset per channel);
  - F (a learned, low-rank cross-mode correction: "your brow-flash corresponds, for me, to my warmth mode"), which is not a composition operator.

**3.5 Mirroring may emerge.**
- **When.** With φ ≈ 0 and a strong lock on expressive modes, the agent's expressive modes follow his. Selection on Seamless teaches when people do that: mid-range, channel- and timescale-specific; D129 measured minute-scale face coupling to be weak and confined to smiles.
- **Several dials, not one.** No single quantity runs the face from flat to copy: θ, φ, λ and δ are selected per mode per tick, and φ flips the sign.
- **No slaving by default.** The failure of the earlier coupled-dynamics sketch was slaving, with the satiated agent sitting at maximal entrainment. Two things guard against it here:
  - the agent's stream is trained to predict what a real person A does, so its coupling is only as strong as human coupling;
  - needs act only as gates that vanish at satiation (§4.4), so a satiated agent sits exactly at the learned human coupling, not at an extreme.

---

## 4. Needs as structure, and satiation

### 4.1 The general form

Each need i has:
- a deficit vector δ_i ∈ [0, 1]^{n_i};
- an innate leak drive ℓ_i(t) ≥ 0 and leak rates λ_i;
- an innate intake port ι_i(t), a functional of the coupled system;
- an innate potential D_i(δ) = Σ_c ψ([δ_{i,c} − z_i]₊), with ψ(x) = x²/2. This is superlinear (Keramati's n > m) and has a flat basin below the dead zone z_i.

 δ_{i,t+1} = clip_{[0,1]}( δ_{i,t} + Δ ( λ_i ⊙ ℓ_i(t) − κ_i ⊙ ι_i(t) ) ) (4)

**The structural rule.** Need i affects the rest of the state only through ∇D_i(δ_i). It does so in three ways: the interoceptive input, the gates and the pull (§4.4). ∇D_i ≡ 0 in the flat basin. **Satiation is the state lying in the flat basin of the need's potential, where its vector field on the coupled system is identically zero.**

### 4.2 The bond need

**Satiety signature.**
- The agent has innate satiety displays in its own control space. Variants:
  - a soft smile with cheek raise and relaxed brow;
  - a laugh burst (face and voice);
  - warm prosody (lower F0 glide, slower, breathier);
  - a held mutual gaze;
  - a nod with a smile.
- Each is passed through its own adapters, the lift and layer 1 as an own-expressive input from rest. The peak me-component responses span the signature S_sat = span{s_1..s_8} ⊂ ℂ^N.
- It is recomputed nightly, so if the lift's own-stream adapter drifts, the signature moves with it.
- "Affiliative" therefore means: **what moves my body the way my own relief moves it.**

**Intake.** The intake per component c is:

 ι_{b,c}(t) = π_t · [ Re⟨s_c, h^{me←ỹ}_{t}⟩ − θ_c ]₊ (5)

- h^{me←ỹ} is the me-component of the layer-1 amplitude sourced by the partner's input net of reflection: ỹ_t = u^b_t − R̂_t. The remainder R̂_t enters a separate reflection tag, so superposition still sums exactly.
- **Reflection.** R̂_t = the you←me tag of layer 1, restricted to the fast modes (τ_max ≤ 1 s) and mapped to input space through Bᵀ, the pseudo-inverse of B. It is the model's own prediction of the echo of my last second of display in you.
- **π_t, the presence gate (IS-9 R5, kept).** A face with confidence ≥ 0.5 and landmark motion above the reader's noise floor in the last 2 s, or partner voice activity in the last 5 s.
- **The own-voice echo mask.** The partner's voice channels are masked in u^b while the agent speaks and for 300 ms after, for presence, for the partner tag and hence for intake.
- **The per-person baseline.** u^b is computed from T_j-normalised features.

**Reserves.**
- General: δ_b ∈ [0,1]^8.
- Per person, for known j: δ_{b,j}. Its leak runs only in j's absence, at a rate scaled by the consolidated strength ‖Ξ̄_j − Ξ̄_pop‖ (how established the relationship is). It is relieved only by j's intake.
- Constants: κ_b ≫ λ_b, so that about one hour of warm contact relieves days of deficit, and the clip at 1 is the plateau (Liu…Dulac 2025).

**Quality, not count.**
- A brief polite mouth smile moves the smile modes but not the cheek, prosody and gaze components of S_sat, so it gives a low projection.
- Locking the agent's expressive modes anti-phase to his on those modes gives a negative projection, so zero intake.
- **Lesion.** Remove the me←you coupling of layer 1 ("block own mimicry") and intake vanishes: the dynamical analogue of Rychlowska 2014.
- Warm words count only insofar as Seamless taught that such words move listeners' bodies along these modes (open, §10.2).

### 4.3 The other needs, as fields over the dyad

- **Novelty** (4 components, one per time-constant band).
  - The visitation density over regime space is ρ_t(z) = w_tᵀ φ_RFF(z), with w_t = γ w_{t−1} + (1 − γ) φ_RFF(z_t) and a memory of about 5 minutes.
  - Leak drive: ℓ_nov = ρ_t(z_t), so staying where the dyad has been depletes it.
  - Intake: ι_nov = [ρ̄ − ρ_t(z_t)]₊.
  - ρ is a smoothed recurrence rate of the joint trajectory (dyadic RQA). **The need lives on the dyad's history, not on either person's state** (Ravreby 2022: an anti-repetition pressure on the joint trajectory, rising over minutes).
- **Predictability** (4 components).
  - A surprise map s_t(z) over regime space (the same features).
  - Leak drive: the dyad model's surprise on his features above his baseline.
  - Intake: time spent at low surprise.
  - It pulls toward well-predicted regimes, against novelty: **an approach–avoid conflict built into the structure.**
- **Rest** (4 components: face, voice, talk, gaze).
  - Leak drive: the agent's own output power and talk time.
  - Intake: quiet listening.

### 4.4 How needs act: only through ∇D

1. **Interoceptive input.** g_i = ∇D_i(δ_i), 24 values, enters the agent's lift (§1.3). It is zero-initialised and learned by living, by the prediction loss on its own innovations (§5.2). At satiation g = 0, and the agent's stream equals the Seamless-trained prior.
2. **Gates (innate forms; every gain is multiplied by ‖∇D_i‖):**
   - **bond: alliesthesia.** a-modes with large overlap o_k = ‖P_{S_sat} b_k‖² decay more slowly: α ← max(α_min, α(1 − c_b o_k tanh‖∇D_b‖)). When deprived, warmth lingers in the body. This is need-conditioned salience in dynamical form: deprivation retunes the agent's own resonances;
   - **novelty: escape.** The lock is lowered (χ c̄ term scaled down) and the detuning raised in proportion to ‖∇D_nov‖, giving phase slips out of over-visited patterns;
   - **predictability: hold.** The lock on high-surprise modes is raised and the agent's expressive input gain lowered;
   - **rest:** the input gain on the agent's expressive and speech modes is lowered (slower tempo).
3. **Pull (goal-directed, model-based).** Every 8 ticks:

 u^{pull}_t = −ε · clip( Σ_i J_{ψ,i}ᵀ ∇D_i( δ̂_{i,t+H} ) ), J_ψ = ∂f_ψ / ∂(a-stream state) (6)

   - f_ψ predicts the reserves' change over H = 2 s (realised intake, net of reflection, and leak) from the joint state.
   - It is pretrained on Seamless, where the intake functional (5) can be computed for humans, and refined nightly.
   - The pull enters layer 1 as an own input under the interoceptive tag.
   - **This is the one place where acts are valued by consequences. They are valued by drive reduction only**, which L25 as narrowed permits.

### 4.5 Satiation and the carried constraints (derivations)

- **(i) Value ceiling.**
  - The only consequence-valued term is (6), a gradient of D at the predicted reserves.
  - Since D ≥ 0, no predicted course of action can reduce the drive by more than D(δ_t). For discounted sums, Laurençon's Lemma 1 gives value ≤ the current drive for every policy.
  - Nothing values his expressions beyond the deficit they relieve.
- **(ii) Rate identity.** Sum (4) for the bond over T ticks, with clip masses C⁻ (intake wasted at the floor) and C⁺:

  κ_b Σ_t ι_b(t) Δ − C⁻_T = λ_b T Δ + δ_0 − δ_T − C⁺_T ≤ λ_b T Δ + 1

  So the long-run **relieving** intake rate is ≤ λ_b, per component, whatever the partner does and however easily he smiles. Intake beyond the deficit is clipped and has zero value.
- **(iii) The estimator: what makes k̂ track affiliation and not elicited display.**
  - **Exact by construction:**
    - (a) the agent's own display can never enter the partner tag (P3);
    - (b) its own voice echo is masked;
    - (c) the echo of its display that its own model predicts within 1 s is moved to the reflection tag before projection.
  - **Approximate.** f_ψ is trained on the netted quantity, so the pull's gradient through the predicted-reflection route is zero to the extent that f_ψ learned the netting.
  - **Residues, stated:**
    - reflection slower than 1 s, and his genuine warmth within 1 s counted as reflection;
    - elicitation by content (jokes, flattery, tickling-like moves): this is the allowed bond-seeking under deficit, but it can over-read polite responses;
    - replays, a television, a video call in view and third parties feed the bond (presence only; no contingency test).
- **(iv) The pull fades.**
  - Every route of a need into the state carries ∇D, which is 0 for δ ≤ z.
  - Anticipation does not break this: choose the dead zone z_b ≥ λ_b H. Then an agent that is satiated now predicts a deficit within H that stays inside the dead zone, so its anticipatory pull is exactly zero.
  - The bond gate, the bond pull and the bond interoceptive input are all exactly zero at satiation.
- **Bond intake only while present:** π_t multiplies (5). Imagining him (the you-component running on prediction while he is absent) cannot feed the bond, because intake reads only the tag driven by his observed input.

| Carried constraint | Here |
|---|---|
| Pull fades to zero at satiation | (iv): ∇D-only routes, dead zone z_b ≥ λ_b H |
| Per-person baseline | T_j before the lift; population prior for the first 30 min |
| Bond intake only while present | π_t in (5); intake reads only observed-input tags |
| Nothing learned targets his expressions | all learning signals are likelihoods of both streams (knowing) and of the agent's own innovations; the only consequence term is (6), drive reduction of a satiable need |
| Own-voice echo masked | partner voice channels masked during own speech + 300 ms |
| Rate identity | (ii) |
| Replays and third parties can feed the bond | stated (iii) |
| The avatar's readable range | the agent's own expressive subspace is narrow (§10) |
| Live stack 8.9 GB | the state model < 1 GB (§8) |

---

## 5. Learning by living, built into the core

### 5.1 Where change happens

| Depth | What changes | Signal | Rule | Timescale |
|---|---|---|---|---|
| 0 | amplitudes H | all inputs | (1) | ticks – hours |
| 1 | **operator Ξ (rapport)** | realised co-motion; content | Oja on CP¹ and the lock feedback (2)–(3), inside the forward dynamics | seconds – minutes |
| 2 | **fast coupling weights F^{ab}, F^{ba}** | prediction errors of the dyad | gated delta rule | minutes – session |
| 2 | need fields ρ, s; T_j; r_j (amortised) | the lived trajectory | EMA | minutes – session |
| 3 | **remembered operator Ξ̄_j, F̄_j chain** | the day's operators and fast weights | Benna–Fusi chain | days – months |
| 4 | adapters (rank 8) on Sel, W_s, W_o, B, C in layers 2–8, heads, the own-stream input adapter, interoceptive weights, f_ψ | replay of the day's features plus a Seamless core | nightly gradient steps with anchor | weeks – months |

Frozen after Seamless: Λ's shared part and layer 1, so that the intake estimator and the satiety signature stay stable.

### 5.2 Online, in conversation

**Fast weights, layers 3–8:**

 F_t = α_t F_{t−1} (I − β_t k_t k_tᵀ) + β_t e_t k_tᵀ, ‖k_t‖ = 1, α_t ≤ α_max < 1, β_t ∈ (0, 1)

**F^{ba}, how you respond to me.**
- Key: k(x̂^a).
- Target e^b_t: the partner's lifted innovation, his observed lift minus the model's prediction, projected to 128 dimensions.
- This is a forward model of the agent's effect on him: knowing. It feeds the you←me tag and hence the reflection discount.

**F^{ab}, how you move me.**
- Key: k(x̂^b).
- Target e^a_t: the agent's own innovation, its realised own-stream input minus the model's prediction of it.
- Live, the agent's stream is generated by the model, so this innovation consists only of what its body did beyond the model:
  - innate reflexes (startle, orienting, satiety display);
  - need pulls and gates;
  - the effects of Claude's words and their timing;
  - physical-limit clipping;
  - sampling noise, which has zero mean.
- So **F^{ab} learns which of this person's patterns precede what the agent's own innate body and needs ended up doing.** This is conditioning: "you come to move me the way what follows you moves me". It cannot drift toward copying, because copying is not in its target, and its target is never his expressions.
- On Seamless, both targets are the observed innovation of each person.

**Bounds and schedule.**
- ‖F‖_F ≤ ‖e‖_max / (1 − α_max) (Gated DeltaNet note), and LMS is stable for 0 < β‖k‖² < 2 (test-time-regression note).
- α_t and β_t are selected and meta-learned on Seamless.

**The relationship code.** r_j = an EMA of an amortised encoder of the session's operator statistics (energy-weighted means of θ, φ, λ, δ per band). The encoder is trained on Seamless across sessions of the same person, so that r_j improves prediction of that person's later sessions.

**At a reunion,** the slow-band operators are initialised from Ξ̄_j and F from F̄_j^{(1)}.

### 5.3 Nightly, on the Mac, features only (Principle 7)

1. **Replay the day.** Re-run the stored feature streams of both people through the model with the day's fast weights, and record the operators and losses.
2. **Consolidate the relationship.**
   - Ξ̄_j (slow bands) and the six-level chain F̄_j^{(1..6)} receive the day's energy-weighted mean operator and mean fast weights at level 1.
   - The levels then exchange as Benna and Fusi prescribe: capacities growing ×2 per level, couplings shrinking ×2.
   - Retention decays ∝ t^{−1/2}, with no freezing and no catastrophic overwrite.
3. **Adapters.**
   - Rank-8 LoRA adapters, trained for 5 passes on the day's prediction losses (both people's streams).
   - Mixed with a stored Seamless core (50 h of features, ≈ 3 GB) at replay ratio r (set in stage 3), and with dyads generated by the frozen base model.
   - EWC anchor to the day-0 weights, with Fisher decaying (EWC note).
   - Adapter norm clip ‖ΔW‖ ≤ c_A.
   - Continual backprop: reinitialise the lowest-utility adapter rank components (Dohare).
4. **Own body.** A self-consistency loss on the agent's own stream: Λ_own-adapter ∘ (avatar adapter of the controls it produced) must reproduce the expressive part of its own stream state. Then recompute S_sat.
5. **f_ψ and the interoceptive weights**, on the day's realised intake, leak and innovations.
6. **Stores.** T_j, episodic store merge, need-field reset with decay.
7. **Continual evaluation** on held-out own days and the Seamless core (§9.2), with a stop if min-ACC drops beyond a set margin.

**Cost on the M1 Pro.** A 2–4 h day is 108–216 k ticks. One forward–backward of 60 M parameters at an estimated 1.5–3 k ticks/s (MLX) means minutes per pass, and ≈ 30–60 min in all. To be measured.

### 5.4 Stability over weeks to months, and what learning converges to

- **What cannot be forgotten.** The Seamless backbone, including Λ and layer 1, is frozen, so general dyadic dynamics cannot be lost.
- **What can change** is confined to four things, each bounded:
  - **adapters:** norm-clipped and anchored; Seamless competence is monitored as BWT on the core;
  - **the remembered operators:** Benna–Fusi, with power-law retention;
  - **fast weights:** contracting, with a horizon of minutes, and reloaded from the chain;
  - **the operator's Hebbian flow:** bounded on CP¹ and in the rate box.
- **Regime of convergence.** Constant plasticity with a stationary guarantee (Benna–Fusi; Kaplanis), not Robbins–Monro steps that would freeze and stop tracking a partner who changes.
- **What is claimed and what is not.**
  - The partner's responses depend on the agent's acts: state-dependent Markov noise. With that, two-timescale stochastic approximation guarantees only an internally chain-transitive limit set (Borkar). No point limit is claimed.
  - What is claimed is bounded drift: ‖W_night − W_0‖ ≤ c_A per adapted matrix, hence a Lipschitz bound on the change of every output.
  - The stability gap (De Lange) is checked nightly, not assumed away.

---

## 6. Outputs

**Face.**
1. The agent-stream face head gives the predicted features at h = 1, as a low-temperature sample.
2. The inverse avatar adapter maps them to 52 ARKit-like controls.
3. Innate physical limits are applied:
   - control ranges;
   - velocity and acceleration limits;
   - a second-order actuator (ζ ≈ 0.8, f_n ≈ 4 Hz);
   - jaw and lip co-activation constraints.
4. The result is interpolated to 30 fps.
5. Innate reflexes are added:
   - blink;
   - startle (brow, blink, head pull);
   - orienting (gaze to a new face or voice);
   - the satiety display, with gain ∝ −ΔD_b (zero when there is no relief).

The avatar's read-back currently shows only the mouth smile. That is a body limit, carried.

**Voice (prosody targets for Kokoro af_bella).** At each phrase start, the agent-stream prosody and audio-latent heads predict:
- rate;
- F0 level and range (semitones relative to its own baseline);
- energy;
- the pause before the phrase;
- a 64-d audio-latent target.

The voice adapter (self-babbling) maps them to:
- Kokoro speed ∈ [0.8, 1.25];
- a style-vector blend of af_bella with a few derived variants;
- a post-TTS DSP pitch shift (±2 st) and gain (±4 dB);
- inserted silence.

Innate ranges bound all of them. Non-lexical vocalisations (a breath, a short chuckle, "mm") come from an innate vocal bank, the item nearest the predicted audio latent.

**Timing.**
- Discrete-time hazards per tick: own speech onset, backchannel-word onset, non-lexical vocalisation onset, gaze shift.
- MaAI VAP's outputs are inputs to the agent's stream; the model's own VAP head is the replacement candidate.
- **The fast loop never waits for Claude.** If a turn onset fires before a draft is ready, the engine emits what its heads predict a person in its state does there (a backchannel, a filler, a non-lexical sound), from the bank and from Kokoro.

**Coupling to Claude (no numbers or words about the state in the prompt).**
1. **Drafts.** At a predicted turn end, K = 3 drafts are requested with an identical prompt (sampling diversity only). Each draft k is scored:
   - score_k = the contrastive words head, "is this what a person in my state says now", plus a term weighted by ‖∇D‖;
   - that term is the predicted drive reduction over a 2-s fork, in which the draft is spoken as own words, the dyad is rolled forward and f_ψ is read (reflection-netted);
   - selection is by softmax, so ≤ log 3 nats per choice.
2. **Snippets.** The episodic store, keyed by (slow modes, z, person), returns one or two verbatim earlier exchanges with this person from moments whose coupled state resembled now. They are inserted as earlier conversation.
3. **Settings.** The reply length comes from the turn-length head, and latency and thinking budget from the predicted own response latency.
4. **Return path.** Claude's words, as spoken, enter the agent's stream under the own-words tag. What Claude says re-couples the dyad, and that is how Claude regulates the engine.

---

## 7. Training specification

**Data.**
- All of Seamless Interaction: 4,065 h, 64,739 interactions, 4,284 people, **both people of every interaction**.
- Splits are person-disjoint, with people keyed as (vendor, participant).
- Never read: emotion_scores, valence, arousal.
- The relationship labels are used only in evaluation (T4).
- Imitator 137-d codes (V00, and V02 v4) are auxiliary targets only, because the encoder is not released, so they cannot be computed live.

**Stage 0: features (one time, on cloud machines near the data).**
- 27 TB is decoded at 15 Hz with NVDEC; the face and upper-body reader runs on ≈ 439 M person-frames (both people at 15 Hz).
- Audio: resample, the Mimi encoder's continuous latent, then PCA to 64; F0, energy and voicing.
- Transcripts: rolling word embeddings.
- Estimate: ≈ 250–400 GPU-h on L40S-class machines (decoding 4K dominates), plus transfer and storage. **≈ $400–900.** The feature store is ≈ 200 GB in fp16.

**Stage 1: the dyad model.** Sequences are whole interactions, concatenated per person (up to ~7.5 h), with F decayed between interactions by a learned "night" factor. Chunks of 2,048 ticks carry state across chunks. The loss:

 L = Σ_{p∈{a,b}} Σ_h w_h NLL(feat^p_{t+h} ∣ X_t)
 + λ_VAP CE_VAP + λ_haz Σ hazard NLL
 + λ_lat Σ_{h∈{3,15,45}} (1 − cos(P ẑ_{t+h}, sg EMA-target z_{t+h})) [SPR-style: cosine, stop-gradient EMA, multi-step]
 + λ_w InfoNCE(next utterance)
 + λ_aux (Imitator, SMPL-H)

- **Free-running segments:** 20 % of segments roll one stream on its own sampled outputs for 1–3 s (the agent generates itself live).
- **Absence:** 10 % mask one stream's observations for 2–20 s.
- Exchange symmetry is exact by architecture, so one pass trains both roles.
- Optimiser: AdamW, LR 6e-4 cosine, bf16, with the scan and the slow bands (τ_max > 10 s) in fp32. Six epochs.

**Stage 1b.** Compute the satiety signature through the trained layer 1. Compute the bond-intake functional (5) for humans. Pretrain f_ψ.

**Stage 2: self-body adapters.**
- Avatar: render structured random control trajectories with human-like spectra, then read them with the same reader (≈ 2–4 GPU-h).
- Kokoro: ≈ 20 k phrases over a parameter sweep (≈ 2 GPU-h).

**Stage 3: simulated lives.**
- Lives are built from V00 (1,316 people, 2,000 sessions, 195 repeat pairs) and V02 (205 people with both familiar and stranger sessions).
- The consolidation procedure of §5.3 runs between sessions as nights.
- This sets the chain depth, adapter rank and learning rate, the replay ratio r, the EWC decay and α_max, by the CL metrics of §9.2 on held-out people. No objective on expressions.

| Item | Estimate |
|---|---|
| Stage 1 compute | 219.5 M dyad-ticks per epoch at 15 Hz; ≈ 1 GFLOP per dyad-tick (two streams, forward and backward, rollouts, fast weights); ≈ 2.2e17 FLOP per epoch. At ≈ 90 TFLOP/s effective that is ≈ 0.7 h per epoch; chunk-sequential feedback and kernel inefficiency give ×2–3. **≈ 25–40 A100-h for 6 epochs** |
| Stages 1b + 2 + 3 | ≈ 10–15 A100/L40S-h |
| **One full run** | ≈ 35–55 A100-h ≈ **$65–100** (RunPod A100 at $1.79); H100 ≈ the same cost |
| Sweep | 24 configurations at ¼ data for 2 epochs (≈ 2 A100-h each, ≈ $90), plus 3 seeds × 2 finalists full (≈ $400–600). **≈ $500–700** |
| Stage 0 (once) | **$400–900** |
| First campaign | ≈ $1,100–1,700 |

Data loading: ≈ 600 B per dyad-tick, so ≈ 130 GB per epoch from NVMe. Not limiting.

---

## 8. Inference specification (M1 Pro, live)

| Item | Estimate |
|---|---|
| Parameters | ≈ 60 M; fp16 weights ≈ 120 MB (the scan and slow bands in fp32) |
| State | amplitudes, operators and tags ≈ 70 k reals; fast weights 197 k reals; ≈ 1.5 MB |
| Per-person store | ≈ 2.6 MB fp16 each; episodic store ≤ 100 MB |
| Runtime memory | **< 1 GB** with MLX buffers (budget ≈ 3 GB) |
| Per tick (15 Hz) | one batch-2 forward (both streams) ≈ 0.25 GFLOP; tagged layer-1 scans (5 × O(N)); fast-weight updates ≈ 0.4 MFLOP; pull (a backward through the small f_ψ) every 8 ticks; Oja feedback every 16 ticks |
| ms per tick | weight reads ≈ 0.8 ms at ≈ 160 GB/s; with dispatch overhead (8 layers × ~12 kernels) **≈ 4–8 ms, p95 ≤ 20 ms** against a budget of 66.7 ms |
| Draft forks | 3 drafts × 30 ticks, batch-3, ≈ 30 sequential steps ≈ 150–250 ms per turn end, overlapping Claude's latency |
| Mimi latents | from the encoder Kyutai STT already runs, if tappable; otherwise a separate Mimi encode (to measure) |

**What must be measured on the Mac:**
- p50, p95 and p99 ms per tick under the full stack (STT, Claude client, Kokoro, VAP, avatar);
- peak memory;
- numerical agreement between the parallel-scan (training) and step (live) forms, in fp32 and fp16 per band;
- SU(2) exponential accuracy;
- the jitter of operator feedback at chunk boundaries;
- the wall time of a nightly consolidation;
- the end-to-end latency added to the turn onset;
- the avatar's actual readable range of the controls the heads emit.

---

## 9. Evaluation

Kept as information for after the operator's choice; not for selection.

### 9.1 Floors: published protocols, used as published

- **Full-Duplex-Bench (v1/v1.5)** on the whole live cascade:
  - pause handling: TOR ↓;
  - backchannel: TOR ↓, frequency, JSD ↓;
  - smooth turn-taking: TOR ↑ and latency;
  - user interruption: TOR ↑, latency and the GPT-4o score.
- **VAP evaluation:** shift/hold balanced accuracy in mutual silence; shift prediction 500 ms ahead; backchannel prediction. From the model's own VAP head, on Seamless held-out people, and against MaAI VAP.
- **Listener response:** Learning to Listen / REACT as published, i.e. FD, variation, and PCC with the speaker, against the Mirror and Delayed Mirror baselines. Seamless's own FFD on V00, through the Imitator auxiliary head.

### 9.2 Continual learning (established protocols)

- **GEM:** ACC, BWT, FWT on the score matrix R_{i,j}.
  - Task i = session i of a life.
  - Score = held-out prediction NLL of both streams, plus VAP accuracy.
  - The frozen Seamless model is the FWT baseline.
- **De Lange continual evaluation:** min-ACC, WC-ACC, WF¹⁰/WF¹⁰⁰, WP¹⁰/WP¹⁰⁰, evaluated after every consolidation night and within sessions.
- **CLEAR:** the next-session score as the headline "lived" number.
- Several session orders. **Planted change probes:** for sessions 4–6 a partner's smile responses are delayed by 1 s, by resampling; measured are adaptation speed and the return after.

### 9.3 Long horizons from Seamless sessions in sequence

1. **Repeat pairs** (195 V00 pairs, up to 12 sessions): does the consolidated Ξ̄_j and F̄_j predict the pair's next session better than the population (FWT/CLEAR)?
2. **Multi-partner people** (up to 10 partners): retention of partner 1's operator after partners 2–9 (BWT).
3. **Familiar against stranger**, within person (V02).
4. **"Months"** in compressed time, with nightly consolidation between sessions. The reports say that the time is simulated (Seamless has no dates).

### 9.4 Inside the state

- Tests T1–T6 (§2.3).
- **Coupling beyond surrogates** (Moulder: segment shuffling and data sliding), checked to sit in the human mid-range, not at a maximum (Feldman's ≈ 30 % as a reference only).
- **CRQA profile** against human dyads (Fusaroli's ENTR).
- **Dynamical likeness** of the agent–operator coupling operators to Seamless human dyads (DSA, with CSA's correction).
- **VPI-style relative-phase dwell and escape statistics** on smile and nod modes (Kelso).
- **S5, the operator follows the agent:** lagged agent → operator facial coupling beyond surrogates. Replacing Ξ with the population-default operator should remove it.

### 9.5 Ablations (Principle 5), each with its predicted change

| Ablation | Predicted change |
|---|---|
| **One operator per layer**: tie all modes (low-dimensional control) | channel- and timescale-specific lag and phase structure lost: worse multi-horizon prediction of cross-person lagged features, a flatter CRQA profile, regimes collapse to a few |
| No Oja or lock feedback (Ξ from content only) | no within-session rise of lock on the patterns actually lived; no rapport trend across a repeat pair's sessions |
| Separate weights per role (no exchange equivariance) | the satiety signature no longer aligns with his modes, so intake of genuine warmth falls; worse transfer to new people |
| Intake from the you-component instead of me←you | the polite-versus-genuine difference shrinks; without the reflection tag, intake rises with the agent's own smiling (gameability) |
| No fast weights | within-session person adaptation and CLEAR fall |
| No consolidation | across-session FWT and BWT fall to the fast-weight level |
| No need gates and pull | T1 null. Sharp prediction: **a satiated agent is identical to the ablated one** |
| No novelty field | longer lock dwells and a higher joint recurrence rate than human dyads (Ravreby) |
| Layer-1 me←you coupling removed ("blocked mimicry") | bond intake ≈ 0 and its quality distinctions vanish |

### 9.6 M6

n_t = the agent-stream slow amplitudes (τ_max > 5 s) of layers 4–8, together with the slow operator coordinates, centred per person, run causally on recorded listener streams. Arms S1 and S2. Information only.

---

## 10. What it cannot express, and what is open

### 10.1 What it cannot express

1. **Beliefs and intentions of the partner** (theory of mind). The you-stream is a body, not a mind. Embarrassment, shame, being judged, and any emotion that needs "what he thinks of me" exist only through words and Claude.
2. **Emotions about absent things.** Third parties, the past, plans, goals and appraisals (anger at a blocked goal, pride, guilt, regret) exist only insofar as the word channel moves the dyad's modes. There is no goal or event structure below Claude.
3. **Empathic concern for his needs.** His needs are deliberately not in the agent's drive, because of the placation risk (the Yoshida–Man re-reading). The you←me tag projected on his side could be read, but nothing uses it.
4. **Runaway.** Escalation, panic and unbounded positive feedback are impossible. Energy never grows per step, so escalation appears only as slow-decaying patterns and as transfer.
5. **New needs.** The need set, its ports and gate forms are innate. Living learns satisfiers (f_ψ, F^{ab}, operators), not new needs.
6. **Senses and settings beyond face, voice and words**: touch, smell, physical co-presence. Groups of three or more are not implemented. The step generalises to U(P) patterns with upper-triangular P×P rates, but that is not specified here.
7. **Individual bodies unlike the population body.** These are read in population coordinates, corrected only by T_j and low-rank F.
8. **A rich own body.** The agent perceives through a human-trained body but can show only a mouth smile. Its satiety signature is defined by intended controls, not by what it can display.
9. **An infant start.** It begins as an adult dyad model (Seamless), not from infant reflexes and co-regulation.
10. **Counterfactual attribution.** "What you put into me" is path-conditional, and exact only in layer 1.

### 10.2 What is open

1. **Whether "one body" holds across a human and an avatar:** whether the self-babbling adapters put the avatar's displays into the same modes as human displays. On this rest the satiety signature, intake and the meaning of me←you.
2. **The parity construction near φ = π.** In particular, whether symmetric anti-phase locking is reached reliably through the even real part of e^{iφ}, and the numerics of the SU(2) and Oja steps in fp16.
3. **The balance of rapport and escape.** The rapport feedback (β, χ) against the novelty gate: whether the lived regime sits mid-range or saturates at lock. The constants are innate and not derived.
4. **The innate gate gains** (c_b, the novelty, predictability and rest gains), the dead zones, the intake thresholds θ_c, the number and form of the satiety display variants, and the per-person bond-leak scaling.
5. **f_ψ:** whether it is good enough for the pull to be useful, and how much it nets out reflection; the pull scale ε.
6. **Whether chunk-level operator feedback** (16 ticks) is fine enough for sub-second entrainment, or whether per-tick feedback (sequential, ≈ 10× training cost) is needed.
7. **Regime structure.** How many regimes appear, how crisp they are, and whether noisy facial dynamics leave mostly continuous spectrum, so that regimes would be graded rather than metastable.
8. **Words.** Whether a rolling 8-word embedding moves the modes enough. Whether warm words count as affiliation through the lift.
9. **The Kokoro control surface:** style-vector blending, DSP pitch range, naturalness at the limits. **Tapping Mimi latents in Kyutai STT.**
10. **Stage-0 throughput** on 4K video; the cost range is wide.
11. **Consolidation constants** (chain depth, rank, replay ratio, EWC decay) set on simulated lives. Whether real months behave like compressed Seamless lives.
12. **Exposure bias:** whether free-running training suffices for the agent's stream to generate its own behaviour stably for hours live.
13. **Interoceptive-channel learning.** It is zero-initialised and learned only from lived innovations: how many days before needs shape behaviour beyond the gates and the pull.
