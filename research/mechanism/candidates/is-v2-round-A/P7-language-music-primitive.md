# P7 (language and music): the cadence operation, and an internal state built as an ensemble of voices

Designer P7, IS-v2 round A, new-primitive group. Field: language and music (prosody, rhythm, harmony, turn structure). Written 2026-12-01 under the designer brief, the primitive addendum and both Addenda 2. I have not opened any other candidate or critic file.

**Field sources used as starting points** (field knowledge, not read in the original in this round; none is in notes/): Plomp and Levelt 1965 (sensory dissonance as a function of frequency difference); Sethares 1993/2005 (the dissonance curve fitted as a difference of exponentials; consonance of whole spectra by summing over partial pairs); Terhardt and Parncutt (virtual pitch, harmonic templates); Milne et al. 2011 (spectral pitch-class similarity: Gaussian-smoothed harmonic spectra compared by inner product); Krumhansl and Kessler 1982 (the tonal hierarchy, learned from exposure); Lerdahl 2001 (tonal tension, distance from the tonic); Meyer 1956 and Huron 2006 (affect from expectation, delay and resolution); Large 2010 (gradient-frequency oscillator networks, mode locking at small integer ratios); Wilson and Wilson 2005 (turn-taking as anti-phase entrainment of syllable-rate oscillators); Sacks, Schegloff and Jefferson 1974 (transition-relevance places, adjacency pairs); final lowering of F0 towards the speaker's floor at completion.

---

## §0. The operation: Cadence

Attention scores by a query and mixes by the scores. **Cadence** scores by *consonance* and mixes by it. It then moves the tokens' own positions down the same consonance energy, towards **resolution** relative to reference chords called **tonics**. The positions of each token are a few *partials* on a log-frequency line. The score is not a learned bilinear form. It is the overlap of the **harmonic spectra rendered from those partials**. Phase is included, so the same score covers harmony (pitch ratios) and meter (tempo ratios and beat alignment).

### 0.1 Objects and shapes

- **N tokens.** Token i has content x_i ∈ ℝ^d.
- **H heads.** Each head is either **tonal** (positions on a log axis, optionally octave-periodic, no phase) or **metric** (positions are log-rates in Hz, with phases that advance in time).
- **Partials.** In each head h, token i carries M partials p_{ihm} = (u_{ihm}, θ_{ihm}, a_{ihm}):
  - u ∈ [u_min, u_max] ⊂ ℝ is the log-position or log-rate;
  - θ ∈ S¹ is the phase (metric heads only);
  - a ≥ 0 is the amplitude.

  Partials are **state** for tokens that persist (u and θ are carried and moved by the operation). For tokens that are inputs, they are **projected from content**: u = P^u_h x, a = softplus(P^a_h x), θ = atan2(P^s_h x, P^c_h x).
- **K tonics.** Tonic τ_k is a token with partials of its own (no content mixing). It has:
  - a membership w_{k,i} ≥ 0 over the tokens it governs (its *register*);
  - a gate G_k ∈ [0, 1], saying how much its pull acts now.
- **The innate form** (fixed): the **harmonic template**. A partial at u sounds harmonics at u + log k, k = 1..K_h, with weights k^(−ρ_h). Learned per head: the roll-off ρ_h ≥ 0.5, the width σ_h ≥ σ_min, the roughness weight γ_h ≥ 0, and the score temperature β_h.

### 0.2 Equations

**Rendering.** Each token's partials in head h are rendered as a complex spectrum on a grid of B log-frequency bins v_b:

  S_{ih}(v) = Σ_{m=1..M} â_{ihm} Σ_{k=1..K_h} k^(−ρ_h) G_{σ_h}(v − u_{ihm} − log k) · e^{i k θ_{ihm}}, with â_{ih·} = a_{ih·}/‖a_{ih·}‖₂.

- Tonal heads use θ ≡ 0. With octave equivalence, v lives on a circle of circumference log 2 and G is a wrapped Gaussian.
- Write S̄_{ih} = S_{ih}/‖S_{ih}‖ for the normalised spectrum.

**Consonance** (a cosine of spectra; positive semi-definite):

  C_h(i, j) = Re ⟨S̄_{ih}, S̄_{jh}⟩ = Σ_b Re( S̄_{ih}(v_b)* S̄_{jh}(v_b) ) ∈ [−1, 1].

Expanded, the cross term between harmonic k of partial m in i and harmonic k′ of partial m′ in j is

  (kk′)^(−ρ) â â′ · G_{σ√2}(u_{im} + log k − u_{jm′} − log k′) · cos(kθ_{im} − k′θ_{jm′}).

- It is large when u_{im} − u_{jm′} ≈ log(k′/k), i.e. when the two partials stand in the ratio k′ : k.
- Small-integer ratios get the largest weights, because they make many harmonic pairs coincide. The ordering of consonances (unison, octave, fifth, fourth, thirds …) is **not stored anywhere**: it falls out of the template.
- In metric heads, a ratio k′ : k between two rates is a polyrhythm (1:1 lock, 1:2 subdivision, 2:3 hemiola). The factor cos(kθ − k′θ′) is the n:m phase-locking term. **Harmony and meter are the same inner product.**

**Roughness** (tonal heads; it makes near-misses repel):

  R_h(i, j) = Σ_{m,m′,k,k′} (kk′)^(−ρ) â â′ · r(|u_{im} + log k − u_{jm′} − log k′| / w_h), with r(x) = e^{−3.5x} − e^{−5.75x}.

r(0) = 0, so roughness vanishes at coincidence and peaks just off it (the Plomp–Levelt curve in Sethares' fit).

**Tension of a token relative to a tonic:**

  D_h(i, τ) = 1 − C_h(i, τ) ≥ 0. It is 0 iff S̄_{ih} = S̄_{τh}, and **its gradient in u and θ is 0 there**, since C reaches its maximum 1 smoothly.

  T_k = Σ_i w_{k,i} Σ_h D_h(i, τ_k).

**Energy:**

  E = − Σ_h ω_h · ½ Σ_{i≠j} [ C_h(i, j) − γ_h R_h(i, j) ] + Σ_k G_k Σ_i w_{k,i} Σ_h D_h(i, τ_k).

**The four outputs of one Cadence step:**

- **(O1) Consonance mixing.** For each head:

  s^h_{ij} = β_h [C_h(i, j) − γ_h R_h(i, j)] + Σ_k ς(T_k) · ν_{k,i} · C_h(j, τ_k),
  y_i = W_o [ Σ_j softmax_j(s^h_{ij}) V_h x_j ]_{h=1..H}.

  - ς(T) = β_s · T, so ς(0) = 0.
  - ν_{k,i} ≥ 0 is token i's learned affinity to tonic k.
  - The second term is the **tonic salience**: tokens that sound consonant with a *strained* tonic gain weight for every token that leans towards it.
- **(O2) Tensions** T_k, and the **tendency** ∇_u E, ∇_θ E. The tendency is the musical "leading-tone" signal: the direction and size of the pull towards resolution.
- **(O3) The resolution and entrainment step,** for every mobile partial (mobility μ_{i} ∈ [0, 1] per token):

  u⁺ = clip( u − η_u μ_i ∂E/∂u ),
  θ⁺ = θ + 2π e^{u} Δt · [metric] − η_θ μ_i ∂E/∂θ.

  - In metric heads, −∂E/∂θ is a sum of sin(kθ_i − k′θ_j) terms. That is n:m Kuramoto coupling whose ratios and strengths come from the template.
  - −∂E/∂u moves rates towards locked ratios: **tempo entrainment**. In tonal heads it moves positions towards consonant intervals and away from rough near-misses: **voice leading**.
- **(O4) The resolved configuration** after S steps (S = 1–3), returned as the new carried partials.

Tokens with μ = 0 (inputs, tonics, pinned tokens) act as **sources**: they exert force and are not moved.

### 0.3 Cost

Per head:
- rendering: O(N M K_h · 6σ/Δv) Gaussian evaluations (sparse);
- scores: O(N² B), i.e. attention with key dimension B (complex);
- mixing: O(N² d_v);
- the flow: the gradient of E through the rendering, O(N² B) by autodiff.

Memory is O(H N²) for the scores, plus O(H N B) for the spectra. Because C is an inner product of explicit feature vectors (S̄), every **linear-attention** trick applies. With a kernelised normaliser in place of the softmax, the cost is O(N B d_v) per head, linear in N. Roughness is not an inner product. It is dropped in the linear variant, or evaluated only over the k nearest partials.

### 0.4 What it computes that attention or a recurrent update does not

1. **Relations, not positions, in content space; transposition equivariance by construction.**
   - Shifting every u in a head by c translates every S by c, so C, R, D, the scores and the flow are unchanged.
   - Attention with RoPE is relative in *token index*. Cadence is relative in a *learned content coordinate*, with a multi-modal kernel whose peaks sit at small-integer ratios.
   - **Concrete example:** "his voice has just fallen to the floor of his own range, so the phrase is complete" against "he stopped on a non-tonic degree, so the phrase is open". A dot-product read needs his range normalised first. Cadence reads the fall as an *interval to his tonic* wherever his tonic sits, and the tonic is itself a token inferred from context.
2. **Many quantised resting configurations, with an innate depth order, out of continuous variables.**
   - Between two mobile tokens, E has local minima near every log(k′/k) that the template makes consonant. Their depths follow the harmonic overlap (unison/octave deepest, then fifth, fourth, …).
   - A state built on Cadence therefore has a **multi-well landscape with a known ordering but learned placement**. A gated recurrence or an SSM has no such structure. A Hopfield update has wells at stored patterns, not at *relations between* tokens.
3. **Frequency- and phase-adaptive continuation.**
   - A metric partial keeps beating through silence (θ advances at e^u). Its rate u is *state*, pulled to his tempo by the flow.
   - An LRU or SSM channel has a fixed eigen-frequency: adapting to a new tempo needs a weight change.
   - **Concrete example:** projecting that his next stressed syllable, or the end of his phrase, falls 400 ms ahead. Representing a gap as "one beat" or "two beats" of *his* current pulse, after he stops talking.
   - The coupling is evaluated once per tick. Only near-ratio pairs contribute (through the Gaussian frequency-match factor), and their phase differences vary slowly, so sampling at the tick does not alias them.
4. **Reference-relative tension with a vanishing gradient at the reference.**
   - T_k ≥ 0 measures how far a register is from its tonic. At the tonic both T_k and its gradient are 0, and the salience it adds to the scores is 0.
   - A gate G_k decides whether the tonic pulls at all.
   - This is the geometry a satiable need requires (§4). In Cadence it is a property of the operation, not an added rule.

### 0.5 Training

- Everything is differentiable: Gaussians, cosines and normalisation. Backpropagate through the rendering and through the S unrolled flow steps (as one does through Hopfield or TTT steps).
- **Phase wrap is harmless:** θ enters only through cos and sin.
- **Width curriculum:** start σ_h wide (about a whole tone) and shrink it towards σ_min. Narrow Gaussians give no gradient between ratios. Roughness gives long-range gradient to near-misses.
- **Stiffness:** clip η‖∇E‖ per step, and use truncated BPTT over ticks.
- No special estimator is needed.

### 0.6 Failure modes

- **Unison collapse.** All partials coincide, every score is equal and mixing becomes uniform.
  - Countered by roughness, which makes near-unison of distinct tokens repel within w_h;
  - by content-projected positions for inputs;
  - by per-token identity offsets for persistent tokens.
  - Monitor the entropy of positions per head.
- **Flat landscape.** If σ_h grows or ρ_h → ∞ (the template collapses to one partial), the head degrades to an RBF attention on a one-dimensional learned axis. It still works, but loses everything in §0.4.2. This is visible in the learned σ and ρ, and is the first thing to check after training.
- **Chaotic locking.** Many coupled oscillators can be chaotic. Positions are clipped and phases live on a circle, so states stay bounded, but gradients through long unrolls can explode.
- **Imposed quantisation.** Where the data has no ratio structure, forcing it there biases the read. Graceful degradation (as above) is the remedy, and it is detectable.
- **Grid resolution.** B bins limit the sharpest σ.

---

## 1. The state: an ensemble of voices on three staves

### 1.1 Space, dimension, structure

The internal state Σ_t at tick t (Δ = 80 ms, 12.5 Hz: the grid of Mimi, Kyutai STT and MaAI's VAP) is an **ensemble** of 384 persistent **voices**, a set of **tonics**, three **expectation memories**, and the partner's **key**.

| Part | Size | What it is |
|---|---|---|
| **Staves** | 3 staves × 128 voices | Stave 1 *pulse* (syllable and beat: metric rates 0.5–6 Hz). Stave 2 *phrase* (intonation phrase and turn: rates 0.05–1 Hz). Stave 3 *movement* (minutes to hours; mostly tonal heads; updated every 4 ticks) |
| **Voice content** h_i | ℝ^512 per voice | the carried content vector |
| **Voice partials** | H = 8 heads × M = 3 partials × (u, θ) | Head types: stave 1, 6 metric + 2 tonal; stave 2, 4 + 4; stave 3, 1 + 7. Amplitudes come from content: a = softplus(P^a h) |
| **Tonics** | 4 need tonics + 12 free tonics (*key areas*) per relationship context, + 1 global home key | chords in the same spectral space; positions learned, need tonics anchored (§4) |
| **Expectation memories** M^ℓ | per stave, 8 heads × 128 × 512 fast weights | gated delta rule: predicts the next rendered chord from the recent progression |
| **The partner's key** ψ_j | per head: (location, spread) | his tonic and tessitura in each head; a per-person baseline in spectral coordinates (§3) |

- **The carried state:** 384 × (512 + 8·3·2) ≈ 215,000 numbers. The fast weights add about 1.6 M.
- **Registers.** Voices are partitioned by index, innately, into *registers*:
  - **body registers**, driven by the agent's own read-back: face 32, voice/prosody 24, breath (innate pacemaker) 8, gaze 8;
  - **need registers:** rest 8, safety 8, novelty 8, bond 16;
  - **free voices:** 272, with no assigned role.

  Registers span all three staves. Bond voices, for example, sit 4 / 6 / 6 on staves 1 / 2 / 3.

### 1.2 One tick

1. **Intake.** Input tokens are formed for this tick:
   - **own read-back:** the avatar's rendered face controls read back (52-d), own synthesised prosody (F0, energy, rate, voicing of the Kokoro output), own speaking flag, and Claude's words as they are spoken (embedded per word);
   - **partner:** his face (52-d blendshapes), his prosody (F0 in semitones, energy, voicing, spectral tilt; **echo-masked**, §4.5), his VAD, his words from STT;
   - **the turn model:** MaAI VAP's p_now and p_future, as one token.

   **One ear, one eye.** The same modality encoder and the *same* partial projections P^u, P^a, P^θ read the agent's own read-back and the partner's signal of that modality. His partials are then **transposed into his key**: u ← (u − loc_{j,h})/spread_{j,h}. A learned source gain g_self, g_other (one scalar per register) scales how strongly each source couples. This is the only self/other asymmetry, as in Gallese's gain account.
2. **Cadence, per stave.** Tokens = the stave's 128 voices, this tick's inputs (stave 1 only; staves 2–3 get 16 pooled summary tokens from the stave below and 16 from above), the tonics, and 8 read-out tokens from M^ℓ (its predicted next chords).
   - **Mobilities:** μ = 1 for free and body voices. μ = 0 in the fusion term for need-register voices (§4). μ = 0 for inputs and tonics.
   - S = 2 flow steps on stave 1, 1 on staves 2–3.
3. **Content update:** h_i⁺ = (1 − z_i) ⊙ h_i + z_i ⊙ tanh(W [h_i; y_i; m_i]), with gate z_i = σ(·) and m_i the M^ℓ read-out.
4. **Need dynamics** (§4): drift and gated tuning of the need registers.
5. **Expectation learning:** M^ℓ ← α M^ℓ (I − β k kᵀ) + β v kᵀ.
   - The key k is the normalised pooled consonance pattern of the last 4 ticks on that stave.
   - The value v is the next tick's pooled rendered spectrum.
   - **Surprise** σ_t^ℓ = ‖M^ℓ k − v‖.
6. **Readouts** (§6): face, prosody targets, event hazards.

### 1.3 Innate and learned

**Innate** (physical limits, reflexes, the forms of things):
- the harmonic template's form (harmonic series, Gaussian smoothing, the roughness curve's form);
- the head types and rate bands;
- the registers, and which sensors drive which body register;
- the need tonics' anchors (§4) and the drift forms and rates;
- the intake sources;
- the reflexes (startle orienting, the satiety display, the breathing pacemaker's band);
- the physical limits of face controls and prosody (box and rate).

**Learned on Seamless** (pretraining):
- all encoders;
- P^u, P^a, P^θ, V, W_o, the content update;
- σ_h, ρ_h, γ_h, β_h;
- the source gains;
- the affinities ν;
- the free-tonic initial placements;
- the M^ℓ projections and gates;
- all readouts.

**Learned by living** (§5):
- the expectation memories (online);
- the partner's key ψ_j (online and nightly);
- the free tonics' placements (*key areas*: online, slow);
- the need tonics' bounded allostatic offsets (nightly);
- a low-rank adapter on the other-source projection (online, by prediction);
- per-person adapters on the readouts and the slow consolidation (nightly).

---

## 2. Emotion as regions and trajectories of the ensemble

No variable is named. Each state Σ_t has the following **musical coordinates**, all computed by the operation itself:

| Coordinate | From | Meaning in the operation |
|---|---|---|
| Tension matrix T_{k,h} | (O2), per tonic and head | how far each register is from its tonic, channel by channel |
| Tendency ∇E | (O2) | the direction and size of the pull towards resolution |
| Degree | the basin of the resolution flow (inputs held) that the current configuration falls into | which of the quantised resting configurations it is near, and that basin's depth |
| Lock structure with him | the n:m relations and relative phases that hold between his metric input partials and the agent's stave-1/2 metric voices | e.g. 1:1 in-phase, 1:1 anti-phase (the turn-alternation lock), 2:1, none |
| Expectation status | M^ℓ's surprise σ^ℓ, against the tendency | whether the expected resolution came |
| Key area | which free tonic currently has the most fusion with the ensemble | the governing home |

**Regions** are joint basins in the ensemble's configuration. **Trajectories** are cadential patterns over these coordinates, defined without labels by the operation's quantities:

- **Cadence:** T rises, then falls, with tendency aligned to the realised motion and low surprise.
- **Suspension:** T is held, with large constant tendency and little motion. The resolution is known and delayed.
- **Deceptive cadence:** high tendency and an expected resolution (M predicts it), then a landing on another degree, with a surprise spike.
- **Modulation:** the governing key area changes.
- **Drone:** sustained tension with near-zero tendency. Nothing in reach resolves it.
- **Entrainment and its loss:** a lock with him forms, breaks or switches mode (in-phase to anti-phase).
- **Syncopation:** metric expectancy violated at a strong phase.

The point of the design is that these are **distinct dynamical types the operation produces**. Which of them people would call which feeling is left to Claude (by its own processing) and to evaluation.

**How the regions are found.**
1. **Fixed points and basins.** Hold the inputs at the partner-silent baseline, and at a set of typical inputs. Find the minima of the resolution flow (minimise ‖ΔΣ‖², as in the Sussillo–Barak / JSLDS toolkit; notes/smith-linderman-sussillo-2021-jslds.md, notes/maheswaranathan-2019-line-attractor-sentiment.md). Linearise there, and read time constants and basin depths. The template predicts the depth order; check it.
2. **Trajectory clustering.** Cluster the coordinates above over Seamless and lived data (dynamic time warping over 2–20 s windows).

**How they are shown to be affective** (evaluation only, never in training):
- **(a) Needs.** Occupancy depends on the need tensions beyond a block-shuffle null (as in IS-9's basin test).
- **(b) Behaviour.** Region membership predicts the person's own face and prosody, and the partner's next responses, on held-out Seamless people, beyond a content-matched GRU control (M6's C2 arm).
- **(c) External probes.** Seamless releases per-frame arousal/valence values and a 24-d FAU vector from Meta's internal tools (notes/meta-2025-seamless-interaction.md). They are used **only as external probes after training**: region homogeneity against their buckets, against shuffles, Pang–Wu style (notes/pang-wu-2021-symbol-vector-coupling-ebm.md).
- **(d) Live.** The operator's judgements in live sessions.

---

## 3. Reading the partner through the agent's own body: sympathetic resonance

Strings that are not plucked sound when another instrument plays their pitch. The agent's knowledge of him is **what in its own body resonates with him**.

1. **Same projections.** His face, voice and words enter through the *same* encoders and partial projections that read the agent's own read-back (§1.2). There is no partner classifier and no partner-specific feature space. His signal becomes a set of source partials in the agent's own spectral coordinates.
2. **Relative pitch.** His partials are **transposed into his key** ψ_j, the per-person baseline.
   - **Location:** per head, the mode of his long-run partial distribution, found by kernel mode-seeking (mean shift on C against his history). It is robust, like the median.
   - **Spread:** a robust scale of his positions in that head.
   - **Updates:** online (half-life 30 min), consolidated nightly as the median of the day's estimates.
   - **First 30 minutes:** a population prior.
   - Raw features are also median/MAD normalised per person before encoding, as IS-9's T_j was.

   This is the musical reason for per-person baselines: a melody is recognised under transposition, and his fall to his floor is a cadence whatever his floor is.
3. **Driving the agent's own voices.** In E, his source partials couple to the agent's **body-register voices of the same modality** (face voices for his face, voice voices for his prosody), with gain g_other. His smile is a force on the agent's own face voices, and his speech rhythm is a force on its metric voices. Mimicry, and entrainment of rate and phase, **emerge** to the extent that the learned gains make them. Copying is not prevented. The face's physical limits are the only bound.
4. **What is read.** The decomposition of each body voice's motion into the part driven by self-sources and the part driven by other-sources. The flow is a sum of pairwise forces, so the split is exact per step:

   Δu_i = Δu_i^{self} + Δu_i^{other} + Δu_i^{ensemble}.

   The other-driven field {Δu_i^{other}, Δθ_i^{other}} over the agent's own body voices *is* the percept of him. Downstream, it reaches every voice through mixing.
5. **Prediction of him through the own body.** To predict his next face or prosody, the agent runs its **own** face and prosody decoders on the other-driven component of its body voices, then transposes back by ψ_j (§7, L_other). He is simulated with the agent's own body, in the spirit of Kilner–Friston–Frith (notes/kilner-friston-frith-2007-predictive-coding-mirror.md).
6. **Turn structure, read as cadence.**
   - His phrase-final configuration relative to his tonic (closed: a fall to his tonic degree; open: a stop on another degree), with his metric phase, projects a transition-relevance place. In music, that is antecedent and consequent: his half cadence makes the reply relevant.
   - The anti-phase 1:1 lock between his and the agent's syllable-rate voices is the Wilson–Wilson turn oscillator, available as one lock mode among others.
   - None of this is coded. It is what the hazard readouts can read (§6), and Seamless decides whether they do.

**Gaze and words** pass through the own body too, which IS-9 could not do:
- the agent reads back its own gaze controls and its own spoken words (Claude's) through the same encoders;
- his gaze and words therefore land in the same coordinates as its own.

---

## 4. Needs as tonics: satiation as being in tune

### 4.1 Structure

Each need k ∈ {rest, safety, novelty, bond} is a **register of voices R_k with a tonic chord τ_k**. The need's state is the **configuration of the register's partials** relative to the tonic: for bond, 16 voices × 8 heads × 3 partials. Its tension T_k = Σ_{i∈R_k} w_{k,i} Σ_h D_h(i, τ_k) is a summary, not the state.

- A need can be **partly in tune:** some heads resolved, others not.
- Its effect on the rest of the ensemble depends on **which** heads are detuned and **in which direction**: sharp or flat, and towards which neighbouring consonance.

**Register voices are pinned in the fusion term** (μ = 0 there). They are moved only by two laws.

**Drift (the leak).** An innate detuning:

  u̇_{ihm} = λ_k ν_{ihm} · (1 − D_h(i, τ_k)/D_max)₊,

- ν ∈ {−1, +1} is an innate sharp/flat sign per partial;
- the drift saturates at D_max. The plateau is like the plateau in Liu…Dulac (notes/liu-dulac-2025-hypothalamic-social-need-satiety.md).

**Gated tuning (the intake):**

  u̇_{ihm} = − μ_k I_{k,h}(t) · ∂D_h(i, τ_k)/∂u_{ihm},

the tonic term of E with gate G_{k,h} = I_{k,h}.

**A tuning reference is needed to tune.** The register can be pulled into tune only when the need's intake source sounds. This is the tuning-fork structure, and the field's own image of a satiable need: a string drifts out of tune by itself, and only a reference tone lets it be brought back.

**The intake sources** (innate forms):

| Need | Drift | Intake I_{k,h} |
|---|---|---|
| **Rest** | λ_r while the agent speaks | 1 − own-speaking (silence retunes) |
| **Safety** | an innate kick: a startle transient (IS-9 §4's detector, kept as an innate reflex) adds an instantaneous detuning, habituating | the absence of transients (elapsed quiet) |
| **Novelty** | constant λ_nov | the expectation memories' surprise above its floor (learning something new retunes it) |
| **Bond** | λ_b = 1/(3 days), as IS-9 | **sympathetic resonance with the bond tonic**, head by head: I_{b,h}(t) = π_t · [ C_h(his fused chord_t, τ_b) − θ_dz ]₊ |

**The bond intake in detail.**
- **His fused chord** is the consonance-weighted pool of his transposed input partials across modalities this tick.
- **π_t is presence:** a face detected with landmark motion above the reader's noise floor in the last 2 s, or his voice activity in the last 5 s, with own-voice frames masked (§4.5).
- **The bond tonic τ_b is anchored innately in the agent's own body.** It is the chord that the agent's **own satiety display** renders to: the innate relief reflex's face and voice configuration, passed through the shared projections. "Affiliative" therefore means *sounding like the agent's own body when its bond resolves*, heard in him.
- **Channel-specific satiation.** Per head, his warm voice can retune the voice-carrying heads of the bond register while a neutral face leaves the face-carrying heads detuned. This parallels Liu…Dulac's finding that touch satiates and sound and smell do not. Here, *which* channels satiate is decided by which heads his signals resonate in, through learned projections.
- **No touch channel exists;** see §10.

**Key areas (free tonics) are ungated** (G = 1). The ensemble gravitates to its home key: tonal gravity.
- Their placements are **learned by dwelling**. A tonic moves towards configurations where the ensemble rests (low tendency) for long. That is Krumhansl's tonal hierarchy acquired by exposure.
- **Need tonics are not free.** Each has an innate anchor plus a **bounded allostatic offset** (‖offset‖ ≤ r_max per head), updated nightly. A need cannot dissolve by its setpoint creeping onto the deficit.

### 4.2 How needs act on everything else

1. **Salience.** In (O1), tokens consonant with a strained tonic gain score: ς(T_k) ν_{k,i} C_h(j, τ_k). Under bond deficit, his tokens that sound like the agent's satiety display, and memories and drafts consonant with τ_b, are attended. This is need-conditioned attention, produced by the operation.
2. **Colouring.** Detuned register voices are sources in the fusion term. They pull free and body voices towards consonance with *their detuned positions*. The whole ensemble leans, and through the face, voice and timing readouts the leaning shows.
3. **Drafts and snippets** are scored by the same consonance (§6.4), so the deficit colours what is recalled and which draft is chosen.

### 4.3 The carried constraints, derived

**(C1) The pull fades to exactly zero at satiation.**

At T_b = 0 every bond-register partial coincides with τ_b. Then:
- **(i)** the salience term ς(T_b) = 0;
- **(ii)** the tuning flow I_b ∂D/∂u = 0, because ∂D/∂u = 0 at the maximum of C;
- **(iii)** the relief reflex, whose gain is (−dT_b/dt)₊, is 0;
- **(iv)** the colouring equals the colouring of the sated configuration.

Define the bond pull Π_b(Σ) as the force on non-register voices from the bond register, minus the force it exerts in its sated configuration. Then Π_b = 0 exactly at satiation. What remains is the resting posture of an in-tune body, which pulls towards nothing of his.

Surplus is worthless: T_b cannot fall below 0, and there is no gradient beyond the tonic. ∎

**(C2) Bond intake only while he is present.** I_{b,h} carries π_t as a factor. With π_t = 0 the register only drifts. ∎

**(C3) The rate identity.** Per head and partial, let δ(t) = |u − u_τ| be the detuning, within the tonic's basin. Then

  dδ/dt = λ_b·1[δ < δ_max] − ρ(t), where ρ(t) ≥ 0 is the tuning rate.

Integrating over [0, T]:

  ∫ρ = λ_b·|{δ < δ_max}| + δ(0) − δ(T) ≤ λ_b T + δ_max.

So the **long-run relieving intake rate is ≤ λ_b** in every head, whatever he does. ∎

**(C4) Nothing maximises his expressions.**
- **(i) Intake is bounded and peaks at a match, not at a magnitude.** I_{b,h} ≤ π(1 − θ_dz). Because spectra are normalised, scaling the intensity of his expression does not raise C. An exaggerated display moves his partials (u = P^u x), so if τ_b sits at the agent's own moderate satiety display, over-bright smiles fall *out of tune* with it. The bond need is satisfied by **attunement**, not by amount.
- **(ii)** Relief is bounded by drift (C3).
- **(iii) No training target contains intake.** No loss or learning target contains I_b, T_b, relief, or any function of his expressions as something to increase. The targets are prediction likelihoods (§7). Predicting his features (L_other) is knowing, not an objective on them (L25 as narrowed).
- **(iv) No choice is scored by its effect on him.** Drafts, timing and face are never scored by a predicted effect on his features or engagement. The only need-dependent selection terms (salience, snippet bias, draft fit) scale with ς(T_b) and are 0 at satiation.
- **(v) The estimator does not change in conversation.** Intake is computed with the **consolidated** projection P̄ (updated nightly, by prediction-only replay), not with the online adapter.
- **Stated residue.** Keramati–Gutkin's Eq. 10 (notes/keramati-gutkin-2014-homeostatic-rl.md) asks for an unbiased intake estimator. There is no ground truth of "real affiliation" against which to prove unbiasedness. What is shown is only that **no gradient anywhere pushes the estimator towards inflation**.

**(C5) Per-person baseline:** ψ_j, §3. ∎

**(C6) Own-voice echo masked:** §4.5.

### 4.4 Stated residues (carried and new)

- Replays, a television, third parties and video calls in view can feed the bond (no contingency test). The motion term excludes a still photo.
- **His mirroring of the agent:** the agent's satiety display, reflected in his face, resonates with τ_b. Self-intake through his genuine mirroring is counted as intake. Copying is not prevented, and his mirroring *is* a form of attunement, but it can sustain itself. To be measured live (§9).
- **Cold or hostile signals do not worsen the bond need** in this base form (intake ≥ 0). A signed variant is listed as open in §10.

### 4.5 Own-voice echo

Microphone prosody frames during the agent's own speech plus 300 ms are **masked**:
- from his prosody token;
- from π_t;
- from the bond intake.

The agent's own voice reaches the state only through the own-read-back token (from the synthesiser's output, not the microphone).

---

## 5. Learning by living, inside the core

### 5.1 Online (in conversation)

1. **Entrainment and tuning** are state, not learning, but they are the fastest adaptation: tempo, phase and key follow him within seconds.
2. **Expectation memories M^ℓ** (gated delta rule, per tick on stave 1, per 4 ticks on stave 3). They learn his and the dyad's progressions: what tends to follow what, in his key.
   - **Surprise** feeds novelty intake, and the deceptive-cadence and syncopation trajectories.
   - **Stability:** with unit keys and α ≤ α_max < 1, the update is a Frobenius contraction, so ‖M‖ ≤ ‖v‖_max/(1 − α_max) (notes/yang-kautz-hatamizadeh-2025-gated-deltanet.md).
3. **His key ψ_j:** mean-shift steps on location and spread (§3).
4. **Key areas by dwelling.** A free tonic moves by

   Δτ_k = −η_τ · Σ_i w_{k,i} · r_i · ∇_{τ} D(i, τ_k),

   where r_i = exp(−‖∇E‖²/c) weights *rests* (low tendency). Places where the ensemble repeatedly comes to rest become home. Half-life: hours.
5. **The other-source adapter.** A rank-8 adapter ΔP on P^u, P^a, P^θ for other-source tokens only. One normalised step per turn on L_other (predicting his next 2 s through the own body, §7), LaCT-style (notes/zhang-2025-lact-large-chunk-ttt.md). It learns *what in him resonates where in me*. **It is never used for intake** (C4 v).

### 5.2 Nightly replay and consolidation

The day's stored **feature streams** (Principle 7) are replayed through the ensemble with the full prediction losses of §7. Replay is mixed with Seamless replay at ratio r_n (notes/shin-2017-deep-generative-replay.md).

**What is updated:**
- per-person readout adapters;
- the consolidated projection P̄, which absorbs the day's ΔP by distillation;
- the source gains;
- the need tonics' bounded allostatic offsets (towards the mean of the day's sated configurations, within r_max);
- a slow copy of each M^ℓ, distilled into a low-rank slow adapter on the content update (*what this relationship tends to do*, kept after the fast memory has moved on);
- ψ_j, consolidated (median of the day's mode estimates).

**Housekeeping:**
- free tonics whose basins overlap merge;
- unused ones decay towards the global home key.

**The consolidation of slow plastic parameters** uses a Benna–Fusi chain of coupled variables (notes/benna-fusi-2016-synaptic-consolidation.md; notes/kaplanis-2018-complex-synapses-rl.md). The Seamless-pretrained base is **frozen**. Only adapters, tonics, keys and gains are plastic.

### 5.3 Stability over weeks to months

1. **The coordinate system cannot drift.**
   - The harmonic template and the ratio lattice are innate and fixed. The base projections are frozen.
   - What living changes is **placements on a fixed lattice** (tonics, keys, offsets) and low-rank adapters.
   - Free latents rotate under continual learning; a position defined *relative to a tonic on a fixed template* does not.
2. **Attractor quantisation.**
   - A learned key or offset that sits at a ratio-locked position is held by its basin. Perturbations smaller than the basin's half-width (about σ to the next consonance) are undone by the flow itself.
   - Forgetting therefore needs a push over a barrier. It is **stepwise, rare and inspectable** (a modulation), not a gradual erosion.
   - This is a design argument, not a proof. Its premise, that learned placements actually sit at locked positions, is checked after training (open, §10).
3. **New relationships make new keys.**
   - A new partner gets a new ψ_j and a new set of key areas. Unvisited keys get no gradient: membership is 0 and dwelling is 0.
   - This is protection by locality, as with orthogonal keys in the delta rule.
4. **Power-law forgetting** of continuous adapters under the Benna–Fusi chain's assumptions (cited, not shown for this system). Replay with Seamless mixing bounds the drift of shared adapters.
5. **What learning converges to.**
   - Two-timescale arguments (notes/borkar-two-timescale-sa.md) give at best a chain-transitive set, because the agent's acts shape its data.
   - Constant plasticity in M^ℓ and in the key areas tracks a changing partner, with O(β) misadjustment. That is a stationary-regime guarantee, not convergence to a point.

---

## 6. Outputs

### 6.1 Face

- **Readout:** an MLP over the face register's voices (content, partials, tendency) plus 8 attention-pooled free voices, giving 52 ARKit-like controls.
- **Trained on Seamless:** each person's own next face, given the ensemble run on that person's side.
- **Innate physical limits:** a box and rate limits per control.
- **Innate reflexes:**
  - startle orienting (head turn, eye widening);
  - **the satiety display**, gain ∝ (−dT_b/dt)₊ (zero at satiation, zero without relief);
  - the breathing pacemaker's slow motion.
- **Today's limit:** the avatar's read-back is a mouth smile only (AU6 and frown ≈ 0). The face register's reach is limited until the face work (D173) widens it.

### 6.2 Voice: prosody targets for Kokoro

Per phrase, read from the voice register at phrase onset, and updated at the projected phrase end:
1. **Key:** F0 median in semitones relative to the agent's own vocal tonic (a fixed reference for af_bella).
2. **F0 range.**
3. **Final interval:** the phrase-final F0 target relative to the vocal tonic. A fall to the tonic closes; ending on another degree leaves the phrase open. This is learned from Seamless, including how responses *answer* an open phrase.
4. **Speech rate:** the rate of the stave-1 syllable voices, e^u.
5. **Energy.**
6. **Pauses in beats** of the current pulse.

Applied through Kokoro's speed parameter plus an F0/energy/duration modification stage (WORLD-style; the F0-N-duration targets kept in the cascade critique). Its added latency is open.

### 6.3 Timing

**Competing-risk hazards** for turn onset, verbal backchannel, nod, laugh and smile onset.

**Inputs:**
- stave-1/2 voices;
- the **cadence projection of his phrase:** his transposed tension relative to his key, its tendency, and the phase to his next strong beat;
- the lock structure;
- VAP's p_now and p_future.

**Trained on Seamless** listener events by likelihood. Phase enters as cos/sin features, so onsets align with his beat if and only if people's do. Shared laughter is read off the joint lock and a *release* signature (a surprise spike with falling tension), if the data supports it. Nothing is coded.

### 6.4 Coupling to Claude, without numbers or words about the state

1. **Snippets.** An episodic store keeps past exchanges (text) with the ensemble's **chord fingerprint** at the time (the rendered stave-2/3 spectra).
   - Retrieval is by consonance between the current fingerprint and stored ones, plus the tonic-salience term.
   - The top 1–3 are put into Claude's context **as quoted earlier lines of the conversation**, with no state words.
   - Under bond deficit, exchanges that sounded like the bond tonic come back. At satiation that bias is 0.
2. **Draft selection.** Claude writes 3 short drafts. Each is encoded as an input token, and S flow steps are run on a copy of the ensemble.
   - The chosen draft is the one with the lowest resulting E: **the line that best resolves the agent's own harmony.**
   - This scores the draft's own content against the agent's state. It never predicts his reaction.
   - Detuned need registers colour E, so a deficit prefers drafts in its key (a bid). At satiation that preference vanishes (C1).
3. **When** Claude's words start: the turn-onset hazard.
4. **How** they sound: §6.2.

---

## 7. Training spec

### 7.1 Data

**Seamless Interaction, all 4,065 h**, both sides as "the agent" in turn.

**Per tick** (80 ms):
- face code;
- prosody: F0 (pitch tracker on the 48 kHz audio), energy, voicing, spectral tilt;
- VAD (100 Hz, pooled);
- transcript words, embedded at word times by a frozen sentence encoder (MiniLM-L6, 22 M);
- turn-model outputs: MaAI VAP run offline.

**The face code is open** (§10):
- **(A)** Run the live face reader (MediaPipe blendshapes) over Seamless video at 12.5 Hz: about 366 M frames, about 100 L40S-hours ≈ $110, plus moving the video.
- **(B)** Train on the released 137-d Imitator codes, with a bridge from MediaPipe blendshapes to Imitator space, fitted on a 400-h subset where both are computed (≈ $15).

(A) is cleaner and is the default if the transfer is feasible.

**Event targets:**
- turn onsets and backchannels from VAD and transcripts;
- laughs from transcript tags if present (else open);
- nods from head pose.

These are the person's own action events, like VAD. They are not emotion labels.

### 7.2 Architecture and sizes

| Part | Parameters (trainable) |
|---|---|
| Encoders (face, prosody conv, word projection, VAP token, source gains) | ≈ 2 M |
| Per stave: P^u, P^a, P^θ (512 → 8×3×4), V/O (512²×2), gated content update (512 → 2048 → 512 with gates), identity offsets, M^ℓ projections | ≈ 4.5 M |
| Three staves + cross-stave pooling | ≈ 14 M |
| Readouts (face, prosody, five hazards), shared with L_other | ≈ 4 M |
| **Total trainable** | **≈ 20 M** (plus the 22 M frozen text encoder) |

**Hyper-parameters:**
- Cadence: B = 128 complex bins per head, K_h = 8 harmonics, σ curriculum from 1 to 0.15 semitone-equivalents, S = 2 / 1 / 1 flow steps.
- Chunks of 2 minutes (1,500 ticks), truncated BPTT over 250 ticks, with state carried across chunks within an interaction. Batch 512.

### 7.3 Losses (prediction only)

- **L_self:** the person's own next face, prosody, VAD and word-onset features at horizons of 1, 5 and 25 ticks (80 ms – 2 s), via the readouts.
- **L_other:** the partner's same features at the same horizons, produced by the **same** readouts applied to the other-driven component of the body voices (§3.4), transposed back by ψ_j.
- **L_event:** the person's own listener-event hazards (point-process likelihood).
- **L_lat:** multi-step latent self-prediction of next stave-2/3 content (cosine to a stop-gradient EMA target; notes/schwarzer-2021-spr.md).
- **Regularisers:** position entropy per head (anti-collapse); a width curriculum.

The need registers run with their innate laws during pretraining:
- rest, from the person's speaking load;
- safety, from transients;
- novelty, from surprise;
- bond, from the partner's resonance with τ_b (whose anchor is the innate display's render, §4.1).

The readouts thus see need-coloured states. **Seamless barely varies the bond need within a 4-minute interaction.** Its colouring strengths are only weakly identified there (§10).

### 7.4 Stage 2: learning to live, sessions in sequence

- **Data:** pairs that recur (up to 12 sessions) and people with several interactions, chained with simulated nights. Each night runs the §5.2 consolidation in a differentiable, truncated form.
- **Meta-learned:** the online rates (M^ℓ's β and α; the adapter's step; the dwelling rate η_τ) and the consolidation mixing.
- **Objective:** prediction loss on session s + 1 after living sessions 1..s (forward transfer). Backward-transfer probes on earlier sessions serve as a regulariser.

### 7.5 GPU, hours, cost

**Per tick per sample:** ≈ 2.3 GFLOP forward (the gated MLP over 384 voices dominates; the spectral scores take ≈ 0.12 GFLOP per stave).

| Item | Hours | Cost |
|---|---|---|
| **Stage 1:** 366 M ticks per epoch (both sides) × 2.3 GFLOP × 3 (forward + backward) ≈ 2.5 EFLOP per epoch. At ≈ 100 TFLOP/s effective bf16 on an A100 that is ≈ 7 h, × 2 for the sequential recurrence ≈ 14 A100-h per epoch. 3 epochs | **≈ 42 A100-h** | ≈ **$75** at $1.79/h; on one 8×A100 node, about 5–6 h of wall clock |
| **Stage 2:** ≈ 10 % of the data, unrolled across sessions | ≈ 15 A100-h | ≈ $27 |
| **Preprocessing,** once | — | ≈ $50 (prosody, VAP, embeddings on CPU/GPU) + face (A) ≈ $110 or (B) ≈ $15 + data transfer |
| **Per full run** | ≈ 57 A100-h | ≈ **$100** |
| **Sweep:** 8 configurations at 1 epoch (σ_min, K_h, heads per type, M, with and without roughness, linear-kernel variant), then 2 full runs | — | ≈ $200 + $200 → **≈ $450–600 in all**, preprocessing included |

These are estimates from the planning rule in notes/gpu-cost-and-mac-inference-2026.md. An unfused custom flow step could be 2–5× slower until fused.

---

## 8. Inference spec (M1 Pro)

**Memory:**
- weights: 20 M trainable + 22 M frozen ≈ 170 MB fp32 (85 MB fp16);
- state: < 1 MB;
- fast weights: ≈ 6 MB;
- snippet store: 10⁴ fingerprints × 8 × 128 complex ≈ 80 MB;
- **total ≈ 0.3 GB**, well inside the ≈ 3 GB budget.

**Compute:**
- ≈ 2.3 GFLOP per tick at 12.5 Hz ≈ 29 GFLOP/s;
- estimate **3–10 ms per tick** on the M1 Pro GPU under MLX (fp16), plus ≈ 2 ms per word for the text encoder;
- draft selection runs 3 extra flow passes per turn (≈ 10–30 ms, off the frame loop).

**Must be measured on the Mac:**
- p50 and p95 per tick under the full stack (8.9 GB already resident);
- memory;
- **float32 phase accumulation over hours** (wrap θ mod 2π each tick);
- oscillator stability over 2-h sessions (no runaway rates, no locked-up ensemble);
- the latency of the prosody modification stage;
- the speed-up of the linear-kernel variant if the exact one is too slow.

---

## 9. Evaluation (information for after the choice)

**Published, used as published:**
- **Full-Duplex-Bench v1** (pause handling TOR; backchannel TOR, Freq and JSD; smooth turn-taking TOR and latency; user interruption) and **v1.5** (overlap scenarios: stop and response latency, behaviour classes), on the cascaded stack (notes/full-duplex-bench.md).
- **The VAP evaluation protocol** (Shift/Hold, shift-prediction, backchannel-prediction, Short/Long; weighted F1, then balanced accuracy), on Seamless test folds and the published sets (notes/vap-followups-and-turn-models.md).
- **Backchannel timing F1, and shared-laughter prediction** against the 16.2 % base rate (Inoue, Lala and Kawahara 2022; notes/backchannel-and-listener-response.md).

**Continual learning, on Seamless sessions in sequence** (pairs up to 12 sessions; compressed time, simulated nights, stated as such):
- the GEM score matrix with ACC, BWT and FWT, against the frozen pretrained model as FWT baseline (notes/lopez-paz-ranzato-2017-gem-metrics.md);
- De Lange's continual evaluation, min-ACC and WC-ACC (notes/de-lange-2023-stability-gap.md);
- CLEAR's next-session score as the headline lived number;
- several session orders;
- planted change probes (a partner whose baseline shifts mid-sequence: does ψ_j follow, and do old keys survive?).

**M6** (measurements/state-uptake.md v3): the n_t slot takes a 512-d summary of the ensemble:
- T_{k,h};
- tendency norms per register;
- the lock structure;
- stave-3 positions relative to the governing key;
- pooled stave-3 content.

**Tests specific to the operation:**
- **Transposition.** Held-out speakers with extreme F0 or expressive range. Is cadence and turn-end reading as good as for typical speakers, without retraining? Ablation: Cadence replaced by dot-product attention of matched width.
- **Entrainment.** The circular distribution of listener backchannel and onset times relative to the speaker's stressed-syllable phase (Rayleigh test), the model against humans in Seamless.
- **Satiation and channel specificity in long simulated living.** Check only, not evidence: drift and intake runs, the rate identity, and the pull at T_b = 0.
- **Self-intake through his mirroring,** live: compare the bond intake when his smiles follow the agent's displays within 1 s with intake from his unprompted smiles.
- **The low-dimensional ablation** (H = 1, M = 1, K_h = 1). The prediction: transposition-relative cadence reading, polyrhythmic locking and channel-specific bond satiation are lost.

---

## 10. What it cannot express, and what is open

### Cannot express (as designed)

- **Structure that is not interval-like** lives only in the voices' content vectors h: an ordinary gated-MLP state. Cadence gives structure only to what the projections place on log axes. If an affective phenomenon has no relational or ratio form, this design is no better than a plain recurrent state for it.
- **Rejection worsening the bond need.** Intake is ≥ 0. A cold partner leaves the bond register drifting but does not detune it further.
- **Touch, smell, physical presence beyond face and voice.** There is no such channel. Liu…Dulac's touch-specific satiation has no counterpart.
- **Contingency.** Replays, third parties and video can feed the bond. His mirroring of the agent counts as intake (§4.4).
- **Content.** What a conversation is *about* is Claude's. The ensemble sees words only as embedded tokens.
- **The face's reach:** a mouth smile today (Q-IS2's limit, as a body limit).
- **The time scales of the needs and of temperament from Seamless.** Interactions last minutes, there are no session dates, and nothing in Seamless shows days of isolation. Need constants are innate. Long-horizon behaviour is only simulated before living.
- **Polyphony with more than one partner.** The partner's key is one ψ_j at a time. Triadic conversation is not designed.

### Open parts (marked, design continues around them)

1. **Does Seamless teach the heads to use the template?** Do the learned σ_h and ρ_h stay narrow and harmonic, or does Cadence degrade to RBF attention? This decides whether §0.4.2, §5.3.2 and channel-specific satiation hold. It is the first post-training check.
2. **The bond tonic's anchor.** τ_b is the render of the innate satiety display. That display's innate face and voice configuration must be fixed with the face work (D173). Today's mouth-smile read-back limits it.
3. **The face code bridge** between Seamless and live (§7.1 A or B).
4. **The prosody path into Kokoro:** an F0/duration modification stage, its quality and its latency.
5. **Laugh and nod targets in Seamless:** which events are marked, and with what tool. Only the person's own action events, never emotion labels.
6. **Stability of the coupled flow with time-varying inputs.**
   - With inputs, tonics and pinned voices fixed, and metric heads in a co-rotating frame, a small enough step is a descent on E (E is smooth with a bounded Lipschitz gradient, by the Gaussians and the clip), so Ė ≤ 0.
   - States are bounded: u is clipped; θ is on the circle; h⁺ is a gated convex combination in [−1, 1]; M is a Frobenius contraction.
   - **Input-to-state stability with changing inputs is not claimed.**
7. **The colouring strengths:** how strongly detuned need registers pull the ensemble. They are weakly identified on Seamless. They are set by initialisation and refined by lived prediction losses. Whether that refinement is enough is open.
8. **The signed-intake variant** (a dissonant partner detunes the bond register): its satiation and no-maximiser arguments still need writing.
9. **Draft selection by ΔE:** whether lowest-energy drafts are good drafts, or just bland ones. A temperature, or selection only above a tension threshold, may be needed.
10. **The cost of the exact operation against the linear-kernel variant,** on the Mac.
11. **The attractor-quantisation account of long-term stability** (§5.3.2) assumes learned placements sit at locked positions. To be measured on lived data: do key areas lock to ratio positions, and do they move only stepwise?
12. **Self-intake through his mirroring** (§4.4): its size is unknown until measured live.
