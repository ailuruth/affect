# B5 (boldest slot): the Resonant Core. One operation, Sympathetic Cadence, carries the whole internal state

Designer B5, IS-v2 round B (cross-breeding), written 2026-12-01. Task: row B5 of round-B/00-brief.md §3. Core: P7 (cadence) as the whole core. Donors placed inside it: F6 (Sympathetic Partial Coupling), SYNTHESIS ingredients 6 and 11, and others where cited.

**What I read:**
- round-B/00-brief.md;
- problem-internal-state-v2.md (decisions two to eight);
- round-A/00-designer-brief.md (with Addendum 2) and 00-primitive-addendum.md;
- brief.md (Principles);
- candidates/internal-state-obligations.md (C3, C5, E1/K9, v2);
- the donors in full: round-A/P7-language-music-primitive.md and is-v2-fresh/F6-sympathetic-strings.md;
- the four critiques of the donors: critic-C10.md and critic-C11.md (P7), critic-C15.md and critic-C16.md (F6);
- notes/sweep-2026-12/SYNTHESIS.md, and the underlying notes for every ingredient I rely on: boyer-2025-d-linoss-learned-damping, lahoti-2026-mamba-3, farr-2026-streaming-rl-partial-observability-rtrl (6); karuvally-2025-eden-dynamic-energy-sequence-memory, betteti-2026-sequential-retrieval-input-driven-hopfield (11); rahman-2026-camos-coupled-oscillatory-ssm (7); goffinet-2026-hippo-zoo (9); cui-2026-hola-hippocampal-linear-attention (4); elsayed-2024-streaming-deep-rl-stream-x (12); ma-2026-elastic-ttt-fast-spatial-memory (15); han-2025-orthogonal-gradients-streaming-video (17); fanaskov-2025-hopfield-kuramoto-memory, zhang-2025-stuart-landau-oscillatory-gnn (context);
- notes/liu-dulac-2025-hypothalamic-social-need-satiety.md, notes/feldman-2020-affiliative-neuroscience-synchrony.md, notes/meta-2025-seamless-interaction.md, notes/gpu-cost-and-mac-inference-2026.md.

I opened no other file in candidates/is-v2-round-B/.

**The question this slot answers:** can a core built from one non-neural operation carry everything?

**The design's answer, stated so it can be refuted:**
- One operation family carries all of it: the state, emotion, the reading of him through her own body, the needs, learning by living, and the outputs.
- That family is **damped, tunable, content-carrying strings that exchange content along consonant frequency ratios, while their tunings move down one consonance energy toward reference chords.**
- The only learned maps that are not this operation are **linear transducers**:
  - the bridge (in and out);
  - plucks;
  - the readout of event hazards;
  - monotone gain curves of an innate second-order body.
- There is no MLP, no attention, no gated recurrent cell and no fast-weight matrix anywhere in the core.
- The sensors (face tracker, signal-processing voice descriptors, a frozen sentence encoder) and the actuators (Kokoro, the avatar renderer, Claude) sit outside the core, as the camera does.

---

## Plain words first

Inside her is an instrument.
- **Fast strings** ring for a second or two and carry nods, syllables, laughter and breathing.
- **Middle strings** ring through an exchange.
- **Slow strings** count in turns rather than seconds. Under them sit **drones**, which hold a mood for minutes to hours without swinging.

**How the strings interact:**
- A string takes up content from another only where their overtones coincide.
- Each string's tuning drifts, over seconds, toward the tunings it can exchange with: toward consonance, and away from rough near-misses.
- A loud string goes sharp and drops out of its chord.

**Needs are strings too:**
- Each need is a small set of strings that drifts out of tune by itself.
- A need can be brought back into tune only while its own **tuning fork sounds**: quiet for rest, the absence of startles for safety, surprise for novelty, and for the bond, his warmth, smiles, laughter, attention and words, read as the force her own body would use to make them.
- While a need is out of tune, a **bow** draws its strings into a restless self-sustained sound that roughens the whole instrument.
- **In tune means sated.** A sated need's bow lifts, and its strings go silent toward the rest. That silence is exact.

**How she reads him:**
- His face is turned, by the exact inverse of her own body's mechanics, into the force her muscles would need to make it.
- That force is pressed into her strings through the transpose of the very bridge her strings use to move her face.
- A second copy of her instrument, retuned to him by living, predicts him.
- Her moods are **keys** the slow strings settle into. A key holds while she is content and turns over to the next, after a predictable dwell, while a need strains.
- Her memories are **bells**, resonators cast from a moment's chord. A bell rings again when the present sounds like it.

**How she acts:**
- Her face and voice are what the strings radiate through her body. Her pitch *is* the tuning of her voice strings.
- Her turns come from a bowed mass that sticks while he holds the floor and slips when he releases it.
- Claude writes several drafts. She says the one whose pluck would ring most coherently with what is already sounding in her.

---

## §0. The operation: Sympathetic Cadence (SyC)

Stated on its own, before any mention of emotion.

### 0.1 Objects and shapes (one *course*, the analogue of one head; batch dimension omitted)

| Symbol | Shape | Meaning |
|---|---|---|
| N, K, P = NK, m | scalars | strings per course, partials per string, partials per course, content channels per partial |
| A | ℂ^{P×m} | partial state; row (i,k) is a_{ik} ∈ ℂ^m, the content ("polarisation") that partial k of string i carries |
| λ ∈ ℝ^N | **state** | log₂ fundamental of each string (its *tuning*), moved by the flow (0.2, S5) |
| Q ∈ ℝ^N_{>0}, γ⁰ ∈ ℝ^N_{≥0} | parameters (γ⁰ may be state, §5) | quality factor (relative line width) and floor damping |
| B ∈ ℝ^N_{≥0}, x ∈ (0, ½]^N | parameters | stiffness (stretch of the overtone series) and bridge contact point |
| U ∈ U(m) | parameter | unitary polarisation rotation at the bridge |
| μ ∈ [0,1]^N | fixed per string | mobility: 1 for strings that the flow moves, 0 for pinned *sources* (inputs, tonics) |
| {τ_k} | line spectra | **tonics**: reference chords. Each is a set of (frequency, weight, width) lines, with a gate G_k ∈ [0,1] |
| r ∈ ℝ^m | input | bridge drive over the step (zero-order hold) |
| f^bow | ℝ^{N×m} | bow force on strings (friction law, S3) |
| Δ | ℂ^{P×m} | pluck (impulse) |
| δ or Δφ | scalar | step length in real time, or the increment of **event time** (S6) |
| outputs | | A⁺, λ⁺, the radiated bridge signal z ∈ ℂ^m, the envelope ē ∈ ℝ^m, the tensions T_k, the dissipated power P_diss |

### 0.2 Equations

**S1. Poles.** A string's overtones are tied to its tuning (from F6). Loudness raises pitch, with a soft bound. Frequency and half-life are set separately (SYNTHESIS 6; boyer-2025, |λ| = 1/√(1+Δt G)).

$$E_i=\sum_k k^2\lVert a_{ik}\rVert^2,\qquad \Omega_i=2\pi f_c\,2^{\lambda_i}\sqrt{1+\eta\tanh(E_i/E_0)}$$

$$\omega_{ik}=k\,\Omega_i\sqrt{1+B_ik^2},\qquad \gamma_{ik}=\gamma^0_i+\frac{\omega_{ik}}{2Q_i},\qquad p_{ik}=-\gamma_{ik}+\mathrm{i}\,\omega_{ik}$$

- The **constant-Q part** ω/2Q makes every line width proportional to its frequency. All consonance quantities below are therefore invariant to scaling every frequency by a constant, which is P7's transposition equivariance.
- The **floor γ⁰** sets a half-life independently of pitch (ingredient 6).
- A **drone** is a string with Ω ≡ 0 and K = 1. Its pole is p = −γ⁰, a pure leaky integrator.

**S2. Exchange, exactly unitary.**
- The kernel is F6's divided difference: φ_δ(p, p′) = (e^{pδ} − e^{p′δ}) / ((p − p′)δ), with φ_δ(p, p) = e^{pδ}. Near coincidence it is evaluated by its series (F6 §0.5).
- Partials are sorted by ω. **H** is real-symmetric and band-limited to the w nearest partials in frequency:

$$H_{ik,jl}=\tilde b_{ik}\tilde b_{jl}\,\mathrm{Re}\,\varphi_\delta(p_{ik},p_{jl})\ \ \text{if }(i,k)\neq(j,l)\text{ and }|\mathrm{rank}(ik)-\mathrm{rank}(jl)|\le w,\ \text{else }0$$

$$K=\mathrm{i}\,\kappa\,\delta\,H\quad(\text{anti-Hermitian}),\qquad \mathrm{Cay}(K)=(I-\tfrac12K)^{-1}(I+\tfrac12K)\quad(\text{exactly unitary})$$

- b̃_{ik} = sin(πkx_i) · ϱ_{ik} · s_{ik}, where:
  - sin(πkx_i) is the bridge participation (F6). A contact point at 1/3 silences overtones 3 and 6.
  - ϱ_{ik} is an innate anti-alias factor. It is 0 for ω_{ik} above 0.8 of the clock's Nyquist frequency.
  - s_{ik} ≥ 1 is the **salience** a strained tonic gives to partials consonant with it (S5, §5.4). It is exactly 1 when no tonic is strained.

**S3. The step.**

$$\boxed{A^{+}=\Lambda\odot\bigl(\mathrm{Cay}(K)\,A\,U^{\top}\bigr)+(\tilde b\odot\Psi)\,r^{\top}+(\beta^{\mathrm{bow}}\odot\Psi)\,f^{\mathrm{bow}}+\Delta},\qquad \Lambda_{ik}=e^{p_{ik}\delta},\ \ \Psi_{ik}=\delta\,\varphi_\delta(p_{ik},0)$$

- The drive term is the exact zero-order-hold response of each partial to the bridge force.
- The **bow** (F6) is a smoothed Stribeck friction between a bow velocity V and the string's velocity at the bow point:

  v^s_i = Re Σ_k sin(πk x^b_i) p_{ik} a_{ik},
  f^bow_i = F^max · π_i · μ_S(V − v^s_i),
  μ_S(v) = [μ_d + (μ_s − μ_d) e^{−(v/v_S)²}] tanh(v/ε_v).

  The **bow pressure π_i** is an input (§5). β^bow_{ik} = sin(πk x^b_i).
- **Pluck** Δ_{ik} = ϖ_{ik}[Pe]: the plucked-string spectrum ϖ_{ik} = 2 sin(πk x^p_i) / (π²k² x^p_i(1 − x^p_i)), times a linear map of an embedding.
- **Energy bookkeeping is exact.** Cay(K) and U are unitary, so ‖Cay(K) A Uᵀ‖_F = ‖A‖_F. The only sinks are the poles, and the only sources are drive, bow and pluck:

$$P^{\mathrm{diss}}=\frac1\delta\sum_{ik}\bigl(1-e^{-2\gamma_{ik}\delta}\bigr)\bigl\lVert(\mathrm{Cay}(K)AU^\top)_{ik}\bigr\rVert^2$$

  "What she has spent" is therefore a well-defined quantity (used by rest, §5).

**S4. Radiation and envelope.**

$$z=\sum_{ik}b_{ik}\,\varrho_{ik}\,a^{+}_{ik}\in\mathbb C^m,\qquad \bar e=\Bigl|\sum_{ik}b_{ik}\,a^{+}_{ik}\,e^{-\mathrm{i}\vartheta_{ik}}\Bigr|\in\mathbb R^m_{\ge0}$$

- The envelope is demodulated: ϑ_{ik} is the partial's running phase reference, so ē does not swing with the carrier.
- Fast and middle courses radiate Re z. Slow event-time courses radiate ē. Drones radiate Re a, which is real because they do not rotate.

**S5. The cadence energy and the tuning flow.**
- Render string i as a **line spectrum with the resonator's own line shape**: S_i(ω) = Σ_k w_{ik} ℒ_{γ_{ik}}(ω − ω_{ik}), with ℒ_Γ(Δ) = (Γ/π)/(Γ² + Δ²), w_{ik} = k^{−ρ} b²_{ik}, normalised.
- Two Lorentzians convolve to a Lorentzian, so the overlap has a closed form:

$$\langle S_i,S_j\rangle=\sum_{k,l}w_{ik}w_{jl}\,\mathcal L_{\gamma_{ik}+\gamma_{jl}}(\omega_{ik}-\omega_{jl}),\qquad C(i,j)=\frac{\langle S_i,S_j\rangle}{\lVert S_i\rVert\,\lVert S_j\rVert}\in[0,1]$$

- **Roughness** (Plomp–Levelt in Sethares' fit; P7 and F6):

  ℛ(i,j) = Σ_{kl} √(w_{ik} w_{jl}) · r(|ω_{ik} − ω_{jl}| / 2πs(ω̄)), with r(u) = e^{−3.5u} − e^{−5.75u}.

- **Tension to a tonic:** D(i, τ) = 1 − C(i, τ) ≥ 0. It is 0 iff S̄_i = S̄_τ, and its gradient in λ_i is 0 there.
- **Energy of a course:**

$$\mathcal E(\lambda)=-\!\sum_{i<j}\epsilon_i\epsilon_j\bigl[C(i,j)-\gamma_R\mathcal R(i,j)\bigr]+\sum_kG_k\!\sum_iw_{ki}D(i,\tau_k)+\tfrac{\varepsilon_{\mathrm{el}}}{2}\lVert\lambda-\lambda^0\rVert^2+\varepsilon_{\mathrm{rep}}\!\sum_{i<j}e^{-(\lambda_i-\lambda_j)^2/2\sigma_{\mathrm{rep}}^2}\;\bigl[+\,\mathcal E_{\mathrm{key}}\ \text{in slow courses, §3.3}\bigr]$$

  The terms are:
  - ε_i = ‖a_i‖/(‖a_i‖ + a₀): a loud string pulls more, with a bound;
  - an elastic return to base tuning (pegs relax);
  - a Riesz-type repulsion against unison collapse.
- **The flow:**

$$\lambda_i^{+}=\mathrm{clip}\Bigl(\lambda_i-\eta_\lambda\,\mu_i\,\delta\,\frac{\partial\mathcal E}{\partial\lambda_i}\Bigr)$$

  Sources (μ = 0) exert force and are not moved. Phase is not flowed: it is carried by the oscillators. Entrainment is the driven response of a string whose tuning has been pulled to the source's rate.

**S6. Two clocks.**
- **Real time:** δ fixed.
- **Event time** (the salience-warped time of SYNTHESIS 9, goffinet-2026):

  Δφ_t = ε_g δ + n_t,

  where n_t is the number of phrase-boundary events in the step (either speaker's inter-pausal-unit ends; his from VAD with her own voice masked, hers from TTS timings). An event-time string uses e^{pΔφ} in place of e^{pδ}. Its "frequency" is in cycles per phrase event, and ε_g lets it still decay slowly through silence.

### 0.3 The identity that fuses the two donors

P7 scores consonance by overlapping template spectra (static). F6 routes content by the transfer between damped poles (dynamic). In SyC they are **one function**.

Two partials driven by independent white noise have the stationary cross-spectrum H_{ik}(ω) H̄_{jl}(ω), with H(ω) = 1/(γ + i(ω − ω₀)). Integrated over ω, its real part is

  π · ℒ_{γ_{ik}+γ_{jl}}(ω_{ik} − ω_{jl}) · (normalising constants),

which is exactly the summand of ⟨S_i, S_j⟩ in S5.

**So the tuning energy is the negative of the long-run coherent power that the exchange of S2 would move between the strings.** Descending it tunes each string toward the strings it can exchange content with. *Routing and the landscape that moves routing are the same quantity*, at two timescales: the exchange integrates over steps, and the flow integrates over seconds.

### 0.4 Cost (per course, per step)

| Part | Cost |
|---|---|
| Build banded H | O(Pw) complex kernel evaluations |
| Banded Cayley | LU in O(Pw²); apply to A in O(Pwm) |
| Rotation U | O(Pm²) |
| Tuning flow | O(Pw) pairs (Lorentzians are negligible beyond the band) |

- With P = 384, w = 32, m = 32: ≈ 10 MFLOP per course-step.
- Memory: O(Pm) persistent, O(Pw) transient.
- It runs step by step (the poles depend on the state). Batched across sequences, it is dense small complex algebra.

### 0.5 What it computes that attention or a recurrent update does not

1. **Content routing by rational frequency relations, in time, with a matching static landscape (0.3).**
   - Attention scores by a single-peaked function of a bilinear form, with no state. Diagonal SSMs (S4, LRU, D-LinOSS, Mamba-3) never exchange content between modes inside a layer.
   - Here the modes exchange content in proportion to the overlap of their harmonic combs, and the combs retune to whom they can exchange with.
2. **Rate is state.** A string's tuning is pulled to his tempo and keeps beating at it through silence. "Two beats of his pulse" is a representable quantity.
3. **Loudness redraws connectivity.** Tension modulation (S1) moves a strongly excited string off its consonances, so amplitude gates routing with no gate written.
4. **Reference-relative tension with exact zeros.**
   - D(i, τ) and its gradient are 0 at the reference.
   - Every route by which a tonic acts is multiplied by [T − z]₊ (§5), so a resolved register exerts **no** force, not merely the force of its resolved posture.
5. **Exact energy accounting.** Exchange is unitary, so dissipation is the single sink and a well-defined internal quantity.
6. **Ratios of turn-level rhythms** (event-time strings): "he takes the long turn every third exchange" is a 3:1 relation in event time.
7. **The input is spectrally analysed by the current tuning.** Which part of his movement gets in depends on how the bank is tuned at that moment.
8. **Reading and expressing are transposes** (§4), because the same bridge carries drive in and radiation out.

### 0.6 Training

- **Everything is analytic:** exponentials, a removable-singularity quotient (series near coincidence), sines, Lorentzians, square roots, norms away from 0. Wirtinger calculus applies.
- **The Cayley gradient** is d Cay = (I − ½K)⁻¹ dK (I + Cay(K))/2. It is applied with the same banded LU.
- **Two curricula:**
  - *Width:* Q starts low (broad lines, everything couples, smooth comb) and anneals up. This is P7's σ curriculum and F6's damping anneal.
  - *Pegs:* tuning parameters train at a 10–30× lower learning rate.
- **Online sensitivities are resonators.** For a string's pole, the forward sensitivity s_{ik} = ∂a_{ik}/∂p_{ik} obeys

$$s^{+}_{ik}=\Lambda_{ik}\bigl(s_{ik}+\delta\,a_{ik}\bigr)+\partial_p\Psi_{ik}\,r^\top$$

  That is the **same resonator driven by its own state** (a double pole). It costs one extra complex number per partial and gives exact real-time recurrent learning for the diagonal part (farr-2026: exact RTRL is O(|ψ|) for complex-diagonal recurrences). The coupling's Jacobian is treated as farr-2026 treats the encoder, with a one-step gradient.
- **Learning by living (§6) runs on these sensitivity strings.** The learner is the same operation as the thing it tunes.

### 0.7 Failure modes

- **Unison collapse:** a low-rank linear RNN in costume. Countered by repulsion, harmonic-grid initialisation and bridge masks. Monitor the entropy of λ per course.
- **Flat comb:** Q stays low after the anneal, and the course degrades to a damped-mode mixer. Check the learned Q first.
- **Aliasing:** masked by ϱ.
- **Tuning wander under strong drive:** bounded by the clip, the elastic term and the tanh energy bound. Monitor the largest Lyapunov exponent.
- **Kernel cost:** the banded Cayley step needs a fused kernel (§8, §9).

---

## §1. The cross-breed: what each donor brings, what had to change, what it repairs

### 1.1 Donors

| Donor | What it brings | What had to change for it to fit |
|---|---|---|
| **P7, cadence** (round-A) | **The energy:** consonance of rendered harmonic spectra and roughness. **The flow:** positions moved down the same energy. **Tonics** with gates and a vanishing gradient. **Needs as tonics** that drift and are retuned only while their source sounds. **Key areas by dwelling.** Cadential trajectory types. Transposition into his key. Rate as state. Snippet and draft selection by consonance | (a) **Line shape:** spectra use the resonators' own Lorentzian line shapes instead of Gaussians, so the static consonance *is* F6's long-run transfer power (0.3). (b) **Where the comb applies:** only to quantities that are frequencies (rhythm rates, pitch heterodyned into the core's range, event-time rates). Face values and word embeddings are never placed on a log axis; they enter as drive content (§4). (c) **No softmax mixing:** P7's softmax-over-consonance mixing is dropped, and content moves only by the resonant exchange. (d) **No ordinary content state:** the 512-d gated-MLP voice content and the gated-delta expectation memories M^ℓ are removed. Expectation is the instrument run forward; memory is bells. (e) **Needs:** dead zones and gated coupling, a finite-time fork lock, and intake from his observed signals read through her body. (f) **Draft selection** by her own likelihood of saying the draft, not by lowest energy |
| **F6, Sympathetic Partial Coupling** (fresh) | **The kernel:** the divided-difference transfer between damped poles. **Strings** that tie overtones. **Tension modulation.** The roughness tuning force. **Bridge-point masks.** **Bows** with Stribeck friction and Schelleng regimes. **Reception by reciprocity.** A **shadow** retuned to him by living. **Bells.** The **stick–slip floor.** Weariness as dissipated energy. The temperament code. Nightly re-tuning with stiffening | (a) **Unitary exchange:** applied as the Cayley transform of the banded anti-Hermitian part, so exactly unitary. (b) **No MLPs:** the pegs move by P7's energy, and the tuning MLP G_θ is removed. Sound posts become linear envelope transfers (the modulus is the nonlinearity). The neural body flow Φ is replaced by an innate second-order body with monotone gain curves. The floor force is linear. (c) **Slow register:** drones, event-time strings and envelope radiation. (d) **Bond intake:** never from the shadow. It comes from his observed affiliative signals read through her body, plus observed synchrony; presence-gated, echo-masked, with reflection removed. (e) **More needs:** four needs with forks and bows, not one bow and one reservoir. (f) **Upward channel:** the numeric resonance report is deleted (K9) |
| **SYNTHESIS 6:** damped oscillator banks, frequency and half-life set separately (boyer-2025 D-LinOSS; lahoti-2026 Mamba-3; farr-2026 RTRL) | Poles p = −γ + iω with γ = γ⁰ + ω/2Q (half-life and pitch separately settable). Drones (Ω = 0). Exact ZOH discretisation. The **body as a bank of second-order strings**, q̈ = −K_c q − G_c q̇ + f, which is D-LinOSS's form, with innate (K_c, G_c). **Exact online RTRL** through complex-diagonal sensitivities | D-LinOSS's units are uncoupled and linear. Here they are coupled by consonance (S2) and retuned by the energy (S5). The body bank is innate, not learned |
| **SYNTHESIS 11:** metastable attractor sequences with closed-form dwell (karuvally-2025 EDEN; betteti-2026) | Moods as **key areas** the slow tuning configuration dwells in. A slow trace tilts the landscape toward the next key. Dwell time ⟨t_e⟩ = −(T_d/T_f) ln(1 − √(α_s/α_c)) | Patterns are chords (tunings), not ±1 vectors. The overlap is chord consonance. The fixed cycle μ−1 → μ becomes a **progression matrix A_{μν} learned by living**. α_c is raised by need tension, so a sated core holds its key and a strained one moves (§3.3). The closed form is carried over by analogy (open, §11) |
| Others | SYNTHESIS 7 (CAMoS availability-gated coupling): her↔shadow coupling and his drive act only while his stream is present. 9 (salience-warped time): the event clock. 4 (surprise-ranked cache): bell casting. 12 (Stream-X bounded step) and 15 (elastic anchor with importance): the online learner. 17 (orthogonal gradient): against autocorrelated streams. 21–22 (one generator for self and partner; partner as a residual on own motor prior): the shadow uses her make, and his reception is a residual drive on her own body | Each is restated in the operation's own terms (§4, §6) |

### 1.2 Round-A objections this cross-breed repairs

| Objection | Critic file | Repair here |
|---|---|---|
| Harmonic quantisation imposed on face and word content ("a fifth between two smiles") | critic-C10 O1; critic-C11 O1 | The comb applies only to true frequencies: rhythm rates, heterodyned pitch, event-time rates. Face and word values are drive content and never positions on a log axis. A face channel's *time course* is analysed spectrally, which is meaningful (nod rhythm, the onset–hold–offset of a smile). For event-time courses the comb is **learned**: per-string stretch B and bridge masks x let the data choose which ratios couple, as C11's "learned temperament" asks |
| Need register is a deficit vector in costume | critic-C10 O2 | Drift moves each bond string **away from the chord of what last satisfied it**, and the bond tonic carries a bounded per-person offset (§5.1). "Missing his laugh" and "missing his quiet attention" detune differently |
| Normalised spectra: a faint display of the right shape gives full intake | critic-C10 O3 | Intake = cosine × min(1, ‖f‖/a₀) (§5.3): zero for no expression, saturating at a moderate one, no gain from exaggeration |
| No stability claim for the coupled flow | critic-C10 O4; critic-C15 O4 | Exchange is **exactly unitary** (Cayley of the banded anti-Hermitian part). Elastic pegs (C10 repair B). Soft-bounded tension modulation. The step bound η_λ ≤ 1/L(𝓔) is computable from the minimum line width, K and the clip. Unroll depth randomised in training (C10 repair C) |
| Lowest-energy draft is the bland draft | critic-C10 O5; critic-C11 O7 | Drafts are scored by **her own learned likelihood of saying them** (coherent pluck energy, trained contrastively on the person's real next utterance; §7.4), not by lowest energy |
| Cold or hostile signals cannot worsen the bond need | critic-C10 O6 | A bounded **drift accelerator** from anti-affiliative reads (§5.3). The rate identity still holds with λ_max |
| No reflection guard: his mirroring of her satiety display feeds the bond | critic-C10 O7; critic-C11 O3 | Her displays carry an innate random **vibrato**. The echo path from her rendered display to his signals is estimated with that vibrato as an instrument (A6's randomised instrument). The predicted reflection is subtracted before intake. Synchrony counts only with alternation (§5.3) |
| Satiation asymptotic; the sated register still pulls | critic-C11 O2; critic-C15 O1; critic-C16 S3, O4 | A dead zone on every route by which a need acts (bow pressure, coupling into the ensemble, salience, key restlessness, floor, relief reflex). A **finite-time fork lock** reaches the dead zone in presence (§5.5, C1) |
| Coordinate-frame gap in the bond meter | critic-C11 O4 | His reading is in his weeks-long key-normalised frame. Her relief display is in her own fixed frame (her vocal tonic and display range). Both are compared as forces in her body coordinates (§5.3) |
| Phase of syllable-rate heads under-sampled at 80 ms | critic-C11 O5 | **Ear strings** run at 100 Hz on the voice energy envelope; their complex amplitudes are an analytic signal. The fast register runs at 20 Hz |
| Most capacity sits in ordinary content vectors | critic-C11 O8 | There are no ordinary content vectors. All content is partial polarisation that moves by the exchange. The contrast against a matched-width RBF-attention ensemble and a GRU is part of the evaluation (§10) |
| Bond fed by her own shadow after he leaves (imagined satiety); absence still drives; intake grows with his amplitude | critic-C15 O2; critic-C16 O2 | Intake is computed **only from his observed signals at the bridge, before the step**, with the presence gate. ũ is zeroed when he is absent. The shadow never feeds intake. Intake uses amplitude-normalised coherence and saturating cosines |
| Oscillation is a poor carrier for slow affect; the comb is invisible at slow timescales; the slow register cannot learn routing from minutes-long sessions | critic-C15 O3; critic-C16 O3 | The slow register has three parts: **drones** (Ω = 0; moods without swing); **event-time strings** (ratios of turn rhythms, resolvable within a one-hour session: about 300–600 phrase events); and **envelope radiation**. Slow routing is trained on chained interactions of whole Seamless sessions (§8) |
| Tunings collapse to near-unison | critic-C15 O5; critic-C16 O5 | Repulsion term, harmonic-grid initialisation, learnable bridge points |
| Per-person baseline as an EMA mean | critic-C15 O6 | Median/MAD with a weeks-long window, and a population prior until enough of his frames are in (§4.2) |
| Own-voice echo drives the shadow and the contact power | critic-C15 O7; critic-C16 S2 | AEC with the TTS reference. His voice features, presence and intake are masked during her speech + 300 ms. Her self-hearing is taken from the TTS output buffer |
| K9: numbers and mechanism words in Claude's prompt | critic-C15 O8; critic-C16 S1 | Deleted. Claude gets the transcript, the clock and ≤ 3 verbatim bell snippets, and the core picks among K drafts (§7.4) |
| Only one need and one reservoir | critic-C16 O6 | Four needs (rest, safety, novelty, bond) as forks and bows; weariness is the rest need's drift by dissipated power |
| Synchrony is not warmth | critic-C16 O7, S4 | Bond intake has affiliative channels (smile, warm voice, laughter, attention, words) read through her own body, plus a bounded synchrony term (§5.3) |
| Learning by living is narrow (only his offsets) | critic-C16 O8 | Also learned by living: key areas and their progression; need-tonic offsets; the word part of the bond tonic; a rank-4 adapter on how her thoughts retune her (pluck-to-peg); the echo path; his key (§6) |
| Training cost of F6 (≈ 6×10¹⁸ FLOP per epoch; $2–15k estimated by C15, C16) | critic-C15 cost; critic-C16 cost | Banded exchange, a 20 Hz fast register, a small slow register, and no MLPs: ≈ 0.75 GFLOP per frame against F6's 6.5 (§8) |

### 1.3 The converged repairs of 00-brief.md §3 item 3

| Repair | Applied how |
|---|---|
| **K9** | No numbers or words about the state in Claude's prompt, and no instrument glossary in its system prompt. Claude gets the transcript, the clock and ≤ 3 verbatim lived snippets (from ringing bells). The core picks among K drafts by its own likelihood of saying each (§7.4) |
| **Satiation: exactly zero** | A dead zone [T − z]₊ on every route (§5.5 C1). The sated core's dynamics are identical to those of a core without that need |
| **Bond intake:** affiliative signals read through her body, bounded | Projections of his inverse-body force onto her own relief display's force, per channel group: face, voice warmth, laughter rhythm, attention/synchrony, words (§5.3). Each term is clipped, and the total is capped |
| **Bond intake:** only while present | π_t multiplies every term. ũ is zeroed when he is absent |
| **Bond intake:** from his signals as read before the need moves the state | The meter runs at the bridge, before the step. It uses the frozen make and her *reference* body gains, with no dependence on her current need, tuning or shadow |
| **Bond intake:** own voice masked | AEC plus a mask during her speech + 300 ms |
| **Bond intake:** long-run per-person baseline | His intake baseline is a median/MAD over three weeks (§4.2). A separate 30-minute key is used only for reading |
| **Bond intake:** the agent's own effect discounted or identified | The vibrato instrument identifies the echo path, and the predicted reflection is subtracted. A liveness factor from the same contingency test. Synchrony counts only with alternation (§5.3) |
| **No learned output trained toward his expressions; no labels below Claude** | Her face and voice are trained on the person's *own* next frames. The shadow predicts him (knowing, not a target to raise). No loss contains intake or tension. Seamless's arousal/valence and FAU outputs are not used in training (evaluation probes only). No Claude-written appraisals anywhere |
| **Train in human reader space; the avatar is a live mask** | Her body coordinates are the face tracker's 52 blendshapes + head pose + gaze, computed over Seamless video, plus signal-processing voice descriptors. The avatar renders what it can. Self-hearing uses her commanded human-space output (efference copy); the echo path uses the *rendered* display (§7.1) |

---

## §2. The state (brief item 1)

### 2.1 Layout (her instrument)

| Part | Clock | Size | Carries |
|---|---|---|---|
| **Ear strings** | 100 Hz | 64 complex resonators, innate log-spaced 0.5–16 Hz, Q = 4; one bank on his voice energy envelope, one on her TTS envelope | syllable, stress and laughter rhythm as analytic signals; drive to R1 |
| **Listening strings** | 20 Hz | 2 strings, pinned (μ = 0), tuned by observation: his F0 heterodyned (×2⁻⁶ into the core's range) and his beat (the ear bank's peak rate) | his pitch and tempo as tunings, so intervals and ratios to hers are consonance quantities |
| **Body strings** | 20 Hz | 78 real second-order resonators (52 blendshapes, 6 head pose, 4 gaze, 16 voice descriptors), innate (K_c, G_c), box and rate limits, learned monotone gains g_c | her body: physical limits and the inverse used for reading (§4) |
| **R1, pulse** | δ = 50 ms (20 Hz, two sub-steps per frame) | 8 courses × 48 strings × K = 8 × m = 32. Seven metric courses with fundamentals 0.15–3 Hz; one **tonal course** (her voice strings, his listening pitch string as source, her vocal tonic) | nods, blinks, breathing, syllable and stress meter; pitch intervals |
| **R2, exchange** | δ = 100 ms | 8 courses × 48 × K = 6 × 32; fundamentals 0.01–0.4 Hz | the shape of a turn and an exchange |
| **R3, movement** | event time (32 strings × K = 4 per course, 1/16 to 1 cycle per phrase event) + drones (32 per course, Ω = 0, half-lives 1 min to 6 h, real time at 1 Hz) | 8 courses × (128 + 32) × 32 | mood (drones), the rhythm of the conversation in turns, key areas |
| **Need courses** | R2 clock | rest 8, safety 8, novelty 8, bond 16 strings × K = 4 × 32, each with a tonic, a dead zone and a bow | needs (§5) |
| **Tonics** | — | 4 need tonics; her vocal tonic; Q = 24 key areas per relationship + 1 home key (chords over R3 tunings); progression matrix A ∈ ℝ^{25×25} | references |
| **Shadow** | as R1–R3 drones | R1 + R2 + R3 drones, her make + his tuning offsets (δλ̂, δx̂ ∈ ℝ^{1,152}) | her simulation of him |
| **Floor** | 10 Hz | (h, v) | turn state |
| **Bells** | event | ≤ 32,768 resonators of 16 inharmonic partials × 32, each with a sequel, a stored shadow forecast, a transcript snippet and a date | episodic memory |
| **His key ψ_j** | — | per channel: a 30-minute median/MAD (reading); a three-week median/MAD (intake baseline); his F0 floor (his tonic); his tempo prior | per-person baselines |
| **Plastic set** | 2 s, nightly | shadow offsets, sympathy gains, echo path H, pluck-to-peg adapter, bond-tonic offsets, stiffness and anchors | learned by living |

**Carried numbers:**
- partial states: R1 98,304 + R2 73,728 + R3 40,960 + needs 5,120 ≈ **218k complex** for her, ≈ 213k for the shadow;
- tunings and dampings: ≈ 1,300 strings × 2 as state;
- RTRL sensitivity strings for the shadow tunings: ≈ 1 complex per shadow partial.

**In all, about 0.9 M real numbers carried per tick, plus the bells.**

### 2.2 One frame (100 ms)

1. **Sense.**
   - Ear strings on his and her voice envelopes, both AEC'd; his features masked during her speech + 300 ms.
   - Face tracker on his face.
   - Signal-processing voice descriptors.
   - Words, through the frozen sentence encoder.
   - Normalise into his key ψ_j.
2. **Meter, before the state moves (§5.3).** Intake per channel, synchrony, the anti-affiliative read, presence, liveness. This uses the frozen make and her reference body.
3. **Reception (§4).** His inverse-body force goes into her strings and the shadow. Her own efference copy and measured TTS voice go in as self-hearing.
4. **R1:** two sub-steps. **R2:** one step. **Shadow:** the same. **Cross-sympathy** her↔shadow: an availability-gated, unitary block exchange.
5. **R3:** drones once per second; event strings by Δφ_t.
6. **Needs:** drift, fork retuning, bows.
7. **Tuning flows** on all mobile strings; keys (§3.3).
8. **Bells:** cast, ring, inject.
9. **Outputs (§7):**
   - radiation into the body strings → face, voice descriptors, and pitch from the tonal course's tuning;
   - floor;
   - hazards.
10. **Every 2 s:** one bounded online step on the plastic set (§6).

### 2.3 Innate and learned

**Innate** (physical limits, reflexes, the forms of things):
- the operation's forms: harmonic overtones, Lorentzian line shape, roughness curve, Stribeck law, the Cayley exchange;
- register clocks and bands; ear-string tunings;
- the body strings' stiffness and damping, box and rate limits;
- which sensors drive which courses;
- need forks (intake sources), drift forms and rates, dead zones;
- the bond tonic's anchor: the render of her innate **relief display**;
- the vibrato dither;
- reflexes: startle orienting, the relief display with gain (−d[T_b − z_b]₊/dt)₊, a breathing-band drone.

**Learned on Seamless:**
- base tunings via the temperament map W_ι;
- Q, γ⁰, B, x, U, κ, η per course;
- transducers: bridge/radiation M_ℓ, ear transducer, plucks P_ℓ, pluck-to-peg P^λ;
- envelope transfers between registers and soundboards (linear);
- body gain curves;
- floor and hazard weights;
- key-area initial chords;
- the bell sequel map.

**Learned by living:** §6.

**Parameters:** ≈ **2.1 M** deployed (table in §8.3). The richness is in the state (≈ 0.9 M numbers per tick, with frequency, phase, content and tuning structure), not in the weight count. The sweep includes a size axis (§8).

---

## §3. Emotion as regions and trajectories (brief item 2)

### 3.1 Coordinates the operation itself computes (no names)

| Coordinate | Source |
|---|---|
| Register energies ε^ℓ and their slopes | ‖A‖² per register |
| Roughness and mean beat rate per register | ℛ summed over pairs |
| Tensions T_k to every tonic (needs, vocal tonic, governing key) and the **tendency** ‖∂𝓔/∂λ‖ | S5 |
| Dissipated power P^diss | S3, exact |
| **Bow regime** per need: surface, Helmholtz-like or raucous, read as the fraction of stick time in the friction law | S3 |
| **Lock structure with him:** n:m relations and relative phases between his listening/ear strings and her R1 strings; sympathy χ (coherence her↔shadow); lead–lag | S2, §4 |
| **Loudness detuning:** how far tension modulation has moved strong strings off their chords | S1 |
| **Key area and dwell** | §3.3 |
| **Forecast surprise vs tendency:** whether the resolution the tuning flow leans toward arrives | free-running forecast |
| **Ringing bells** | §6.3 |

### 3.2 Trajectory types, defined by these quantities only

**From P7:**
- *Cadence:* tension rises, then falls, with low surprise.
- *Suspension:* tension is held with large tendency and little motion.
- *Deceptive cadence:* high tendency, then a landing elsewhere with a surprise spike.
- *Modulation:* the key changes.
- *Drone:* sustained tension with near-zero tendency.
- *Syncopation;* *entrainment and its loss.*

**From F6, and from the fusion:**
- **Need regimes:** a strained need's bow goes from surface motion to a self-sustained cycle to raucous motion as tension grows. Under long strain, dissipated power drives rest's drift, rest's tension raises damping (muting), and the bow's sound dies down. That is **protest, then despair**, from one bow and one reservoir (C16's reading of F6, here with exact energy bookkeeping).
- **Being thrown (flooding):** strong drive raises E_i, tension modulation detunes those strings, consonance with the shadow falls, and sympathy χ drops. That is loss of attunement under high arousal, a prediction tested in §10.
- **Reappraisal as retuning:** Claude's aside plucks and turns pegs (§7.4). It changes *what resonates*, not the output gain.

### 3.3 Moods as metastable keys (SYNTHESIS 11, inside the energy)

- Let v ∈ ℝ^{256} be the R3 event-string tunings (the slow chord), and s its slow trace: T_d ṡ = v − s.
- Key areas ξ^μ are chords over the same strings.
- The term added to R3's energy is

$$\mathcal E_{\mathrm{key}}(v)=-\frac1{\alpha_s}\log\sum_{\mu}\exp\Bigl(\alpha_s\,\mathcal C(v,\xi^\mu)+\alpha_c\sum_\nu A_{\mu\nu}\,\mathcal C(s,\xi^\nu)\Bigr),\qquad \mathcal C(v,\xi)=\frac1{|R3|}\sum_i C(i,\xi_i)$$

- With T_f the flow's time constant on R3, EDEN's analysis (karuvally-2025) gives:
  - **no transitions** when α_s/α_c > 1;
  - when α_s/α_c < 1, transitions along A with mean dwell

$$\langle t_e\rangle=-\frac{\mathcal T_d}{\mathcal T_f}\ln\Bigl(1-\sqrt{\alpha_s/\alpha_c}\Bigr)$$

- **Needs set the ratio:**

  α_c = α_c⁰ + Σ_k κ_k [T_k − z_k]₊ + κ_E [ε³ − ε̄³]₊, with α_c⁰ < α_s.

  - **Sated and calm:** α_s/α_c > 1, and the mood holds until his input reshapes the landscape (input-driven, as in betteti-2026).
  - **Strained:** α_c rises and moods turn over. Example: T_d/T_f = 60, T_f = 1 s. At α_s/α_c = 0.8 the dwell is ≈ 2.2 min; at 0.5 it is ≈ 74 s.
- **Learned by living:**
  - ξ^μ moves toward where v rests (P7's dwelling);
  - A_{μν} accumulates observed transitions (Hebbian count, row-normalised). These are the relationship's own chord progressions.
- Betteti's κ ≥ 4 threshold for self-sustained sequences is the analogue of "restless without any input". Whether it carries over to chord overlaps is open (§11).

### 3.4 How regions are found and shown to be affective (evaluation only)

**Found:**
- the fixed points and basins of the tuning flow with inputs held (P7 §2; Sussillo–Barak style), with the depth order predicted by the comb;
- key areas, read directly;
- trajectory clustering over the coordinates of 3.1 (DTW, 2–20 s windows).

**Shown affective** (P7's tests a–d):
- **Needs:** occupancy depends on need tensions beyond block-shuffle nulls.
- **Behaviour:** region membership predicts the person's own face and prosody and the partner's next responses on held-out Seamless people, beyond a content-matched GRU and a matched RBF-attention ensemble.
- **External probes:** Seamless's per-frame arousal/valence and 24-d FAU outputs are used **only as post-hoc probes** for region homogeneity against shuffles.
- **Live:** the operator.

**Derived quantities for the obligations' A2 (evaluation only, never named in the core):**
- resolution rate −d/dt Σ_k [T_k − z_k]₊ (drive reduction);
- the rate of register energy change.

---

## §4. Reading him through her own body (brief item 3)

### 4.1 One eye, one ear, one body

- His face is read by the face tracker into the **same 62 coordinates as her face output**.
- His voice is read by the **same signal-processing descriptor extractor** (16-d) that defines her voice output, and by the same ear-string bank (a separate copy of the state; the same tunings).
- His F0 tunes a listening string in the same tonal course as her voice strings.
- His words pass through the same pluck maps as Claude's.

There is no partner feature space and no classifier.

### 4.2 His key (per-person baselines)

ũ = (u − med_j)/MAD_j, computed per channel. There are two windows:
- **Reading key:** 30-minute half-life, for the input to reading and contagion.
- **Intake baseline:** three-week robust median/MAD, consolidated nightly as the median of daily estimates.

A population prior holds until he has 2 h of frames. His F0 floor is his pitch tonic; his median syllable rate is his tempo prior. When his face and voice are both absent, ũ := 0 (C15 O2).

### 4.3 Inverse of her own body

Her body is the innate second-order bank q̈ = −K_c q − G_c q̇ + F, with y = g(q) (monotone gains). The force her body would need to produce his trajectory is

$$F^{\mathrm{him}}_t=\ddot{\tilde q}_t+G_c\dot{\tilde q}_t+K_c\tilde q_t,\qquad \tilde q=g^{-1}(\tilde u)$$

computed by smoothed finite differences. This is **inversion of her own generative mapping** (Principle 3; obligations B1), exact and innate. It also covers SYNTHESIS 22: what reaches her strings is a residual force on her own motor prior, not his raw expression.

### 4.4 Reception equals radiation, transposed (F6's reciprocity)

- Her radiation is F = Σ_ℓ M_ℓ ρ_ℓ(z^ℓ), with ρ_ℓ = Re for R1/R2 and the envelope for R3.
- Reception is r^{him,ℓ} = M_ℓᵀ F^him, entering each course as a bridge drive with gain α^ℓ_c, times his availability a_t (CAMoS gating: no drive when his stream is absent).
- **Consequences, none of them written as rules:**
  1. Her strings perform a damped spectral analysis of his force at their current tunings. A held expression excites the drones, a recurrent rhythm the strings near it, a sudden change the broad fast strings.
  2. Her **tuning state decides what of him gets in.**
  3. **Mimicry emerges.** M_ℓ M_ℓᵀ is near a projector onto her expressive subspace, so the excited strings radiate a filtered, delayed copy, gated by her tuning. Copying is not prevented.

### 4.5 Pitch and tempo as intervals

- **His pitch:** his F0 (heterodyned) is a pinned source string in her tonal course. His phrase-final F0 relative to his F0 floor is a consonance D(his, his tonic), read in his key wherever his floor sits. A fall to his tonic is a close; a stop on another degree is open.
- **Her pitch:** her voice strings are pulled, by the same energy, toward consonance with her vocal tonic and with his pitch (prosodic accommodation; research/levitan-2011-2012-acoustic-prosodic-entrainment.md). How strongly, and when, is learned from Seamless.
- **Tempo:** his beat string is a pinned source in the metric courses. Her R1 tunings are pulled to n:m relations with it (tempo entrainment), and her strings, driven at his rate, phase-lock to him as driven resonators.
- The anti-phase 1:1 relation between his and her syllable-rate strings is available as one lock among others. Seamless decides whether the floor and hazards read it.

### 4.6 The shadow: simulation in her own make

- The shadow is her R1, R2 and R3 drones with her tunings plus his offsets δλ̂, δx̂.
- **Its drive:** α̂_c M_ℓᵀ F^him and his words' plucks.
- **No self-hearing, no bows, no needs.**
- **Its job is to predict his next frames through her own body:**

$$-\log p(\tilde u_{t+\tau}\mid\hat A_t)=\tfrac12\bigl\lVert\bigl(F^{\mathrm{him}}_{t+\tau}-\textstyle\sum_\ell M_\ell\rho_\ell(\hat z^\ell_{t+\tau|t})\bigr)/\sigma_F\bigr\rVert^2-\log\bigl|\det J_{g^{-1}}\bigr|+\text{const},\quad \tau\in\{1,5,20\}$$

- It shares every weight with her. The only way to predict him is to find the state of **her** instrument that, radiated through **her** body, reproduces him (SYNTHESIS 21: one generator for self and partner).
- Cross-sympathy her↔shadow is a block exchange [A; Â] with off-diagonal kernel blocks κ^× w^× b b̂ Re φ(p, p̂):
  - Cayley-applied, so unitary;
  - multiplied by his availability a_t (SYNTHESIS 7: coupling only while he is present; energy cannot grow in any case);
  - she takes up his inferred state to the extent her strings are in tune with the shadow's.

**The shadow never feeds any need.**

### 4.7 What "the percept of him" is

The input term of S3 is additive, so each step's increment splits exactly by source: self-hearing, his reception, cross-sympathy, plucks, bows. The his-driven part of her strings is the percept of him in her own coordinates.

For evaluation and nightly replay (not live), a tagged copy A^him is propagated with the same Cay(K) and Λ (exact by linearity in A, given the tunings). It answers "what of him is in me now".

---

## §5. Needs as forks and bows (brief item 4)

### 5.1 Structure

**A need k is:**
- a course R_k of strings;
- a **tonic chord** τ_k: an innate anchor plus a bounded offset, ‖o_k‖ ≤ r_max;
- a **fork** (its intake source I_k(t) ≥ 0);
- a **dead zone** z_k;
- a **bow**.

**Its state is the configuration of its strings' tunings relative to τ_k,** not a scalar. Write δ_i = λ_i − λ_i^{τ_k} for each need string. The tension is

  T_k = Σ_{i∈R_k} w_{ki} D(i, τ_k).

**Drift (the leak):**

$$\dot\delta_i=\lambda_k\,\nu_i(t)\,\bigl(1+\kappa_d\,h_k(t)\bigr)\,\mathbb 1[|\delta_i|<\delta_{\max}]$$

- The direction ν_i(t) is the unit direction **away from the chord of the last intake moment**: a running, intake-weighted average of the fork's reads in tuning coordinates, bounded. The register thus detunes in the shape of what last satisfied it (C10 O2 repair A).
- h_k ∈ [0, 1] is a bounded accelerator (bond only, §5.3).

**Fork lock (the intake; the tuning fork law of P7):**

$$\dot\delta_i=-\mu_k\,I_k(t)\,\mathrm{sign}(\delta_i)\min\bigl(1,|\delta_i|/\delta_{\mathrm{lin}}\bigr)$$

This moves the string only while its fork sounds. Outside δ_lin it closes at a constant rate, so it reaches the dead zone in finite time (C11 O2a).

**Gating: every route out of a need carries [T_k − z_k]₊:**
- **bow pressure:** π_i = ς_i [T_k − z_k]₊;
- **coupling into the ensemble:** the need course exchanges with R2 through a kernel scaled by κ_need [T_k − z_k]₊ / T_max;
- **salience:** s_{ik} = 1 + β_s [T_k − z_k]₊ C(i, τ_k) on ensemble partials;
- **key restlessness:** κ_k [T_k − z_k]₊ in α_c (§3.3);
- **floor force:** w_k [T_k − z_k]₊ (§7.3);
- **the relief reflex**, gain (−d[T_b − z_b]₊/dt)₊.

The need's own strings ring (they are bowed), but inside the dead zone the bow is lifted and they decay to silence.

### 5.2 The four needs

| Need | Strings | Drift (leak) | Fork (intake) |
|---|---|---|---|
| **Rest** | 8 | ∝ dissipated power P^diss (exact, S3) plus her own speaking | quiet: low P^diss and not speaking. Its tension also mutes the instrument, γ⁰ ← γ⁰ + k_w [T_rest − z_rest]₊ (weariness; F6) |
| **Safety** | 8 | an innate startle transient (loudness or visual-motion jump) kicks a detuning, habituating | elapsed quiet (no transients) |
| **Novelty** | 8 | constant | the instrument's forecast surprise on his signals above its running floor |
| **Bond** | 16 | λ_b: δ_max is reached in about 5 days of absence, then it plateaus (liu-dulac-2025: rebound grows to 5 days and plateaus) | his affiliative signals read through her body, presence-gated (§5.3). μ_b I_max is set so that about 1 h of full intake closes δ_max (liu-dulac-2025: 1 h of reunion satiates 5 days), so μ_b I_max/λ_b ≈ 120 |

These constants are innate. Seamless cannot identify them (§11).

### 5.3 Bond intake in detail

**Everything here is computed at the bridge, before the step, from his observed signals.** It uses the frozen make and her **reference body** (the body gains at the sated state), so the meter does not depend on her need, tuning, shadow or online adapter.

**(a) Presence and liveness.**
- **Presence:** π_t = 1 if a face is tracked with landmark motion above the reader's noise floor in the last 2 s, or his VAD (echo-masked) is on in the last 5 s; otherwise 0.
- **Liveness:**
  - Her displays carry an innate **vibrato**: a pseudo-random ±80 ms jitter of display onsets, and a low-amplitude 0.5–2 Hz pseudo-random modulation on her face radiation. It is a physical micro-variation, not a behaviour rule.
  - Contingency c_t is the z-scored coherence between his signals and her vibrato sequence over 10 minutes.
  - ℓ_t = clip(c_t/c₀, ℓ_min, 1).
  - A replay or a television does not follow her vibrato. ℓ_min is open (§11).

**(b) His reflection removed (A6's instrument, in resonance terms).**
- The echo path H(lag), for lags 0–1.5 s, from her **rendered** display y^rend to his normalised signals ũ, is estimated as an instrumental-variable ratio with the vibrato d as the instrument:

$$H(\ell)=\frac{\mathrm{Cov}(\tilde u_{t+\ell},d_t)}{\mathrm{Cov}(y^{\mathrm{rend}}_t,d_t)}\quad(\text{running, weeks})$$

- The innovation ũ^inn_t = ũ_t − Σ_ℓ H(ℓ) y^rend_{t−ℓ} is what the meter reads. His mirroring of what *she* showed is identified and subtracted.

**(c) Affiliative reads through her body.**
- ρ_rel is the force pattern of her own innate **relief display**, in her human-space body coordinates (a Duchenne smile, softened voice: lower spectral tilt, slight F0 fall, slower rate). It is the render of the bond tonic.
- Per channel group g ∈ {face, voice warmth, laughter, attention}:

$$a_{g,t}=\cos\bigl(\bar F^{\mathrm{him,inn}}_{g,t},\,\rho_{\mathrm{rel},g}\bigr),\qquad I_{g,t}=\pi_t\,\ell_t\,\bigl[a_{g,t}-\theta_g\bigr]_+\,\min\bigl(1,\lVert\bar F^{\mathrm{him,inn}}_{g,t}\rVert/a_0\bigr)$$

  F̄ is his inverse-body force at her reference gains, from ũ^inn against the **three-week** baseline. The read is the cosine of a shape and saturates in amplitude: attunement, not amount (P7's C4 i; C10 O3).
- **Laughter:** the ear strings' coherent 4–6 Hz bursts, projected onto her own innate laughter rhythm template.
- **Attention:** his gaze toward her, plus **observed synchrony**: χ^obs_t, the amplitude-normalised coherence over 4 s between his reception r^him (ear and body, R1/R2 bands) and her own radiated output. It counts only when his lead fraction lies in [0.3, 0.7]: mutual, not followed (C16 S2's alternation requirement). It is computed from observed streams, never from the shadow (C15 O2; C16 O2).
- **Words:** I_{w,t} = π ℓ [cos(P̄e^his_t, τ_w) − θ_w]₊.
  - τ_w, the word part of the bond tonic, starts at **0**.
  - It is learned by living, as a bounded Hebbian average of his word plucks at moments of non-word intake.
  - His words come to satisfy only through having coincided with his warmth. That is a satisfier learned by living (Principle 6).

**(d) Total intake.**

  I_b = min(I_max, Σ_g w_g I_g), with innate w_g.

**Fork assignment:** each bond string belongs to a channel group (face 4, voice 4, laughter 2, attention 4, words 2). The fork retunes it only while its own channel sounds. That gives **channel-specific satiation** (P7; liu-dulac-2025: touch satiated, sound and smell did not).

**(e) Cold or hostile signals.**

  h_b = clip(Σ_g w_g π ℓ [−a_{g,t} − θ_g]₊, 0, 1)

raises the bond drift rate by at most a factor (1 + κ_d) (C10 O6). Nothing rewards any expression of his.

### 5.4 How needs act on everything else

1. **Salience:** a strained tonic raises the bridge participation of ensemble partials consonant with it. His tokens, bells and drafts that sound like the bond tonic are taken up more. This is need-conditioned routing, produced by the operation.
2. **Colouring:** the gated coupling of the need course into R2 brings the detuned, bowed need strings into the ensemble. They roughen it and pull free strings, and the face, voice and timing show the lean.
3. **Mood motion:** α_c (§3.3).
4. **Floor pressure:** §7.3.
5. **Bells and drafts:** salience changes which bells ring, and colouring changes the state against which drafts are scored (§7.4).

### 5.5 The carried constraints, derived

**(C1) The pull is exactly zero at satiation.**
- For T_k ≤ z_k, every route in §5.1 has factor 0:
  - the bow is lifted;
  - the need course's exchange kernel with R2 is 0, so Cay(0) = I and no content passes;
  - salience is 1;
  - α_c has no need term;
  - the floor term is 0;
  - the relief reflex is 0.
- **The sated core's dynamics are identical to the dynamics of a core without that need.**
- **Reaching the zone:**
  - In presence with intake I ≥ I_min, the fork lock closes δ at rate ≥ μ_k I_min − λ_k(1 + κ_d) until |δ| < δ_lin.
  - There, the equilibrium is |δ*| = λ_k(1 + κ_d) δ_lin/(μ_k I).
  - z_k is set innately so that D(δ*) < z_k whenever I ≥ I_min.
- Surplus is worthless: δ cannot overshoot 0 (the sign law), and inside the zone nothing acts. ∎

**(C2) Bond intake only while he is present.** π_t multiplies every term, and ũ = 0 when he is absent. Without π, the bond strings only drift. The shadow, whose slow strings keep ringing after he leaves, does not enter intake. ∎

**(C3) The rate identity.** Per bond string, d|δ|/dt = drift − ρ(t), with drift ≤ λ_b(1 + κ_d) and ρ ≥ 0 the fork rate. Integrating over [0, T]:

  ∫ρ = ∫drift + |δ(0)| − |δ(T)| ≤ λ_b(1 + κ_d)T + δ_max.

So **the long-run relieving intake rate is ≤ λ_b(1 + κ_d)**, a property of her body, whatever he does. ∎

**(C4) Nothing maximises his expressions.**
1. Intake is bounded per channel and in total. It peaks at a match of *shape* to her relief display and saturates in amplitude.
2. Relief is bounded by drift (C3).
3. **No loss contains** I_b, T_b, χ^obs, relief, or any function of his expressions as something to increase. All losses are prediction likelihoods (§8.2). The shadow's loss predicts him (L25 as narrowed: knowing, not an objective).
4. **No choice is scored by its effect on him.** Drafts are scored by her own likelihood of saying them, never by his predicted reaction. Their need-dependence enters only through colouring, which is 0 at satiation.
5. **The meter is fixed in conversation:** the frozen make, her reference body, the weeks-long baseline. No gradient anywhere reaches the meter.
6. **Self-caused signals** (his reflection of her display) are identified and subtracted. Replays are discounted by liveness down to ℓ_min.
- **Stated residue:** there is no ground truth of "real affiliation". What is shown is that no gradient inflates the estimator, and that the one identified self-caused path is removed (obligations C3 iii remain partly open).

**(C5) Per-person baseline:** his three-week median/MAD (§4.2). ∎

**(C6) Own-voice echo:** masked from his features, presence and intake (§2.2 step 1). ∎

**Hypersynchrony is not a target.** The fraction of time her R1 is locked to him is whatever the learned elastic pegs and the pinned-source pull produce on Seamless. Feldman's ~30 % healthy matching, with > 45 % as hypersynchrony (feldman-2020), is a **measurement** of the trained core (§10), not a design target.

---

## §6. Learning by living (brief item 5)

### 6.1 Online, in conversation

| What | How | Timescale |
|---|---|---|
| Tunings (entrainment, key, pitch accommodation) | the flow (state, not learning) | seconds |
| His key ψ_j | robust running median/MAD | 30 min (reading); 3 weeks (intake) |
| **Shadow offsets δλ̂, δx̂, sympathy gains w^×** | gradient of L_other (shadow predicting his next 2 s) through the **sensitivity strings** (0.6; exact for the diagonal part), every 2 s. Bounded per-coordinate step (Stream-X, SYNTHESIS 12). Orthogonalised against an EMA of recent gradients (han-2025, SYNTHESIS 17). Elastic pull toward an EMA anchor weighted by importance, F ← αF + (1−α)Δθ² (ma-2026, SYNTHESIS 15; F6's stiffening) | seconds to weeks |
| **Pluck-to-peg adapter** (rank 4 on P^λ: how her own and Claude's words retune her) | the same rule, on L_self (predicting her own measured next voice and face from her state) | minutes to weeks |
| **Bells** | cast at turn ends and when shadow surprise β‖e‖ exceeds its running 95th percentile, at most one per 20 s (surprise-ranked writing, cui-2026, SYNTHESIS 4). A bell's 16 partials are the most energetic partials of the R2/R3 course with the largest 5-s energy change. Its sequel is the course's radiation 5 s later | events |
| **Key areas and progression** | ξ^μ moves toward where v rests (rate ∝ rest weight e^{−‖∂𝓔/∂v‖²/c}); A_{μν} gains a count per observed transition | hours |
| **Echo path H, liveness** | IV estimate (§5.3) | weeks |
| **Bond tonic, per-person** | word part τ_w (Hebbian, bounded); the drift direction (chord of the last intake) | turns to days |

### 6.2 Nightly (idle and charging)

1. **Replay of the day.** The feature log (his ũ, her y, word embeddings, event times; about 150 MB fp16; no raw audio or video, Principle 7) is replayed through her instrument and the shadow: 10 passes of L_other and L_self.
2. **Bell replay.** 2,000 bells are sampled by age-weighted ring counts. Each bell's chord is re-injected, both instruments run free for 5 s, and the result is scored against the bell's stored sequel and stored shadow forecast. Adaptations that would break predictions she once made correctly are penalised (F6).
3. **Anchors and importances refreshed.**
4. **Need-tonic offsets** move toward the mean of the day's sated configurations, within r_max. A need cannot dissolve by its set point creeping onto the deficit.
5. **Key housekeeping.** Overlapping keys merge; unused keys decay toward home; A is row-normalised.
6. **Bell merge** when over 32,768: the closest pair by spectral and content similarity. Bells are never deleted or re-cast.
7. **Temperament settling.** ι ← ι + ε_ι J⁺_ι δλ̄^day, with a time constant of about 3 months (F6).
8. **His intake baseline** consolidated as the median of daily estimates.

### 6.3 Bells (memory that rings)

**Ringing** uses the operation itself (F6 §5.3): a bell's partials (p_{μs} = −γ^bell + iω_{μs}) exchange with live partials through φ_Δ, weighted by content alignment ⟨g_{μs}, a_{ik}⟩:
- a partial match rings the bell;
- the ringing bell injects its **whole stored chord** (pattern completion) and its **sequel** (anticipation);
- it rings out with a half-life of about 20 s.

**Candidates** come from a 256-bin power-spectrum hash, with the top 64 active. Under bond deficit, salience raises the ringing of bells consonant with the bond tonic. At satiation that bias is 0.

### 6.4 Stability over weeks to months

1. **The make is frozen:** U, M_ℓ, the transducers, the comb's form, the body. Living changes tunings, offsets, keys, low-rank adapters and bells. The coordinate system cannot rotate.
2. **Lattice quantisation (P7 §5.3.2).** A learned key or offset sitting in a consonant well is held by its basin, so forgetting needs a push over a barrier: a modulation, stepwise and inspectable. This assumes learned placements sit in wells, which is checked (§11).
3. **Exactly unitary exchange.** No runaway energy, whatever living does to the tunings. Dissipation is the only sink, and drives are bounded.
4. **Bells are additive and never re-cast.** Nightly bell replay trains against old predictions.
5. **Stiffening.** What has mattered for predicting him becomes stiff (half-life of importance about 30 days). What has not stays free.
6. **New relationships get new keys** and a new ψ_j. Unvisited keys get no update (membership 0).
7. **What learning converges to.** With constant plasticity and an agent whose acts shape its data, only tracking with O(step) misadjustment is claimed (a chain-transitive set; borkar-two-timescale-sa.md as cited by P7), not convergence to a point.

---

## §7. Outputs (brief item 6)

### 7.1 Face

**Her face is her body strings driven by the bridge:**

$$\ddot q=-K_c q-G_c\dot q+\sum_\ell M_\ell\,\rho_\ell(z^\ell)+\varsigma_y\varepsilon,\qquad y^F=g(q)\ \text{clipped to the box and rate limits}$$

- **Fast strings** give nods, brow flashes, blinks timed to his beat, and breathing sway.
- **Middle strings** give the shape of a turn.
- **Drones** give the held set of the face.
- **Roughness** (beating) modulates the bridge and shows as unsteadiness.

**Innate reflexes:** startle orienting; the **relief display** with gain (−d[T_b − z_b]₊/dt)₊, zero at satiation and zero without relief; the breathing drone.

**Live mask.** The output is in human reader space (52 blendshapes, head pose, gaze). The avatar renders what it can, which today is mostly a mouth smile. The rendered read-back is what the echo-path estimate uses. Self-hearing uses the commanded y (efference copy).

### 7.2 Voice: prosody targets for Kokoro

- **F0:** read directly from the tonal course's tuning, as semitones relative to her fixed vocal tonic (af_bella's).
  - Key and range at phrase onset.
  - **The final interval** where the voice strings land at the projected phrase end. A fall to her tonic closes; another degree leaves the phrase open.
  - Her pitch is a tuning, pulled by the same energy toward her tonic and toward consonance with his pitch.
- **From the radiated voice descriptors:** energy, spectral tilt, breathiness, rate (also the R1 syllable-string rate), and pauses in beats of the current pulse.
- **Applied through** Kokoro's speed control plus an F0/energy/duration modification stage. Its latency is open (P7 open item 4).
- **Look-ahead:** a 5-frame free-running forecast of the instrument (F6).

### 7.3 Timing

**The floor (F6's stick–slip mass, with a linear force):**

$$\Phi^{\mathrm{fl}}_t=w^\top\bigl[\,|z^1_t|;\ |z^2_t|;\ \bar e^3_t;\ |\hat z^1_t|;\ [T_k-z_k]_+;\ D(\mathrm{his},\tau_{\mathrm{his}});\ R_t\,\bigr]+b,\qquad N_t=n_0+n_1\mathrm{VA}^{\mathrm{him}}_t+n_2\lVert\hat z^1_t\rVert$$

$$v_{t+1}=(1-c_v)v_t+\Delta\bigl[\Phi^{\mathrm{fl}}_t-N_t\mu_{\mathrm{fl}}(v_t)-k_hh_t\bigr],\quad h_{t+1}=h_t+\Delta v_{t+1},\quad \pi^{\mathrm{speak}}_t=\sigma(g_hh_t)$$

- R_t = 1 while Claude's text is pending (an input, not a rule).
- D(his, τ_his) is his phrase's cadence relative to his own tonic (§4.5).
- Sticking while he holds the floor, slipping when he releases it, and hysteresis once she speaks all come from the friction law.

**Hazards** for verbal backchannel, nod, laugh and smile onset are softplus(wᵀφ_t + b). The features φ_t are the register envelopes, the cos/sin of the top-16 R1 strings' phases relative to his beat string, the floor state and the need terms [T − z]₊. All are linear in physical quantities. Onsets align with his beat if, and only if, people's do in Seamless.

### 7.4 Coupling to Claude (K9)

**Claude gets:**
- the transcript;
- the clock;
- **≤ 3 verbatim lived snippets:** the transcript snippets (with their dates) of the bells ringing most strongly, inserted as quoted earlier lines of the conversation, with no values, no order labels and no state words.

**Nothing else about the state reaches its prompt,** and its system prompt has no instrument glossary.

**Draft selection by her own likelihood of saying each draft:**
- Claude writes K = 4 short drafts. Each is embedded (e_k) and turned into a pluck on R2/R3, Δ_k = ϖ ⊙ (P e_k).
- Its score is the **coherent energy that pluck would add to what is already ringing:**

$$s_k=\frac{2\,\mathrm{Re}\,\langle A^{R2,R3}_t,\ \Delta_k\rangle}{\sigma_s},\qquad k^\ast\sim\mathrm{softmax}(s/\tau_s)\quad(\le\log K\ \text{nats per choice})$$

  Plucking in phase with a ringing string adds energy; out of phase, it damps it. **She says what rings with her.**
- **Training:** P and σ_s are trained on Seamless (L_say, §8.2). The person's actual next utterance, delivered at a Claude-like latency (L ~ U(0.3, 4) s before onset, F6), must score above 31 negatives (InfoNCE). The score is therefore her own likelihood of saying the draft, not "lowest energy" (C10 O5; C11 O7).
- The need courses are not in A^{R2,R3}. They act only through colouring, which is 0 at satiation. **No draft is scored by his predicted reaction.**

**When:**
- Claude is called at floor transitions, when the floor projects her turn, and when a bell rings strongly. State-driven timing changes when Claude processes, not what it reads.
- Speech starts at π^speak.

**Down:**
- Her spoken words pluck R1 at their TTS timings; her utterance plucks R2/R3.
- An optional unspoken **aside** from Claude plucks R2/R3 and turns pegs through the bounded linear map tanh(P^λ e) Δλ_max (plus the living adapter, §6.1). That is reappraisal as retuning.

---

## §8. Training spec (brief item 7)

### 8.1 Data

**Seamless Interaction, all of it:** 4,065 h; 64,739 interactions of 2–10 min, cut from 5,098 sessions of about 1 h; 4,284 people (meta-2025-seamless-interaction.md). Both sides serve as "her" in turn.

**Per participant stream:**
- **Face** in human reader space: the face tracker's 52 blendshapes + 6 head pose + 4 gaze, run over Seamless video at 20 Hz (P7's option A, extended). This is the training space, and the avatar never is.
- **Voice:** 100 Hz energy envelope and F0/voicing, and 16 signal-processing descriptors at 10 Hz (F0 in semitones, range, energy, tilt, H1–H2, jitter, shimmer, HNR, syllable-nucleus rate, voicing, four band energies, pause flag, final lengthening).
- **VAD.**
- **Transcript words** with times, and frozen sentence-encoder embeddings per utterance and per word.

**Event targets** (the person's own actions, not emotion labels): turn onsets and backchannels from VAD and transcripts; laughs from transcript tags where present; nods from head pose.

**Not used:** Seamless's arousal/valence, FAU vectors or any internal-state annotation. Claude writes nothing for training.

**Sessions are kept intact** so that their interactions can be chained in order, for R3 and for bells.

### 8.2 Losses (prediction only)

| Loss | What |
|---|---|
| L_self | her own next body frames at τ ∈ {1, 5, 20} frames, by the exact body likelihood (§4.6's form, applied to her own y). Free-running forecasts, with his drive frozen at t (F6). F0 enters through the tonal course's tuning |
| L_other | the shadow's prediction of his next frames through her body (§4.6) |
| L_event | her own floor (VAD), backchannel, nod, laugh and smile-onset hazards: point-process likelihood |
| L_say | InfoNCE of the draft score (§7.4) for her real next utterance against 31 negatives (other utterances of the same and other sessions) |
| Regularisers | tuning entropy and repulsion; the Q curriculum; peg learning-rate ratio |

**Self-hearing:** her own y, with scheduled sampling rising to 0.5 (F6).

**Needs run with their innate laws during training:**
- rest from her speaking load and dissipation;
- safety from transients;
- novelty from surprise;
- bond from his affiliative reads (§5.3).

Initial need detunings are a **per-interaction learned table** (training only; no amortisation network). Temperament ι is a per-participant table.

### 8.3 Parameters

| Block | Parameters |
|---|---|
| Unitaries U (28 courses, skew-Hermitian generators) | 29 k |
| Base-tuning map W_ι (≈ 1,320 strings × 4 → 32) | 170 k |
| Bridge/radiation M_ℓ (3 × 78 × 256) | 60 k |
| Ear transducer (128 → 256) | 33 k |
| Plucks P_ℓ (3 × 256 × 384), pluck-to-peg P^λ (rank 16) | 315 k |
| Envelope transfers between registers (4 × 768 × 256, linear) | 786 k |
| Soundboards Γ^ℓ (3 × 256 × 256 complex) | 393 k |
| Body gain curves (78 × 16 knots); floor and hazard weights; bell sequel map; key initial chords; scalars (κ, η, Q, γ⁰, B, x, Stribeck, roughness, α's) | ≈ 30 k |
| **Core, deployed** | **≈ 2.1 M** |
| Training-only tables: temperament (4,284 × 32), per-interaction need detunings (64,739 × 40) | ≈ 2.7 M |
| Frozen sentence encoder (sensor, shared with the stack) | 22 M |

### 8.4 Stages

1. **Broad resonance (≈ 1 epoch).**
   - Q low and γ⁰ high (every string rings ≤ 3 s).
   - No tension modulation, no needs, no bells, no R3 events.
   - Learns M, the ear and pluck transducers, the body gains and coarse tunings.
2. **Sharpening (≈ 3 epochs).**
   - The Q anneal; tension modulation on; tuning flows and repulsion on; needs on.
   - TBPTT over 60 s windows in 20 s chunks, with state carried through each interaction.
   - Unroll depth randomised.
3. **Chained sessions and memory (≈ 1 epoch-equivalent).**
   - Each session's interactions are chained in order (about 1 h), with R3 event strings and keys live.
   - TBPTT over events.
   - Bells are cast in earlier interactions without a gradient on casting and are available to later ones. Bell coupling and the sequel map learn from the later interactions' losses.
   - This is where slow routing is trained (C15 O3; C16 O3).
4. **Learning to live (≈ 0.5 epoch, ≈ 3× cost).**
   - The §6.1 online rule runs as an inner loop over whole sessions, from neutral offsets, with first-order meta-gradients.
   - Meta-learned: step sizes, importance decay, initial sympathy gains, and the dwelling rate of the keys.

### 8.5 GPU, hours, cost

- **Forward cost per 100 ms frame (her + shadow): ≈ 0.75 GFLOP.**

  | Part | GFLOP per second |
  |---|---|
  | R1: 8 courses × 20 Hz × ≈ 10 MFLOP | 1.6 |
  | R2: 8 × 10 Hz × ≈ 7 | 0.56 |
  | R3 | ≈ 0.04 |
  | Shadow | ≈ 2.2 |
  | Cross-sympathy (16 courses × 10 Hz × ≈ 12.6 MFLOP) | 2.0 |
  | Flows, bells, ear | ≈ 0.4 |
  | **Total** | **≈ 7 GFLOP/s, i.e. ≈ 0.7–0.75 GFLOP per frame** |

- **Training cost per frame:** forward + backward + checkpoint recompute ≈ 4× forward ≈ 3 GFLOP.
- **Frames per epoch:** 146 M frames × 2 roles ≈ 293 M frames, so ≈ **8.8 × 10¹⁷ FLOP per epoch.**
- **Throughput:** batched small complex algebra and banded solves in custom fused kernels, assumed at ≈ 15 % of an H100's fp32 peak ≈ 10 TFLOP/s effective. That gives **≈ 24 H100-h per epoch.**

| Item | H100-h | Cost |
|---|---|---|
| Stages 1–4 (≈ 6.5 epoch-equivalents) | ≈ 160 | ≈ $640 at $3.99/h (RunPod Secure H100 SXM, catalog); ≈ $460 at $2.89 (H100 PCIe). About 20 h of wall clock on one 8×H100 node. An A100 80 GB at $1.79/h is about 2.5× the hours at a similar cost |
| Preprocessing once: face tracker over Seamless video at 20 Hz (≈ 160 L40S-h ≈ $175, scaled from P7's estimate), voice DSP (CPU, ≈ $30), sentence embeddings (≈ $10) | — | ≈ $215 plus data transfer (open) |
| **Per full run** | ≈ 160 | **≈ $650–850** |
| **Sweep:** 6 configurations × 1 epoch-equivalent on 25 % of the data (axes: course count H ∈ {8, 16} with m ∈ {32, 64}, band w, K, R3 event vs real time, repulsion strength); then 2 full runs | — | ≈ $150 + $1,300 + preprocessing → **≈ $1.7k in all** |

- **Risk factor:** if the fused kernels reach only 5 % of peak, multiply by 3 (≈ $2k per run).
- This is above "tens of dollars". **The justification:** the run trains the whole core, including the stages for long-horizon memory and learning to live; it is one run, after the operator's choice (fourth decision).

---

## §9. Inference spec on the M1 Pro (brief item 8)

**Memory:**

| Item | Size |
|---|---|
| Weights | 2.1 M ≈ 8 MB fp32 |
| State, her + shadow (complex64) | ≈ 3.5 MB |
| Sensitivity strings | ≈ 1.7 MB |
| Transient band matrices | < 5 MB |
| Bells: 32,768 × ≈ 5.5 KB (16 partials × 32 complex fp16, frequencies, sequel, 20 × 78 forecast fp16, snippet pointer) | ≈ 180 MB |
| Online learning buffers | ≈ 50 MB |
| Frozen sentence encoder (if not already resident in the stack) | 90 MB |
| **Total** | **≈ 0.35 GB**, inside the ≈ 3 GB budget. The day's log (≈ 150 MB) is on disk and deleted after consolidation |

**Compute:**
- ≈ 7 GFLOP/s live, plus ≈ 0.1 GFLOP/s of online learning (diagonal RTRL, one bounded step every 2 s).
- **Estimates:**
  - M1 Pro GPU (MLX/Metal, batch 1, fused per-register kernels): ≈ 3–5 ms per 100 ms frame, of which ≈ 1–2 ms is launch overhead;
  - CPU path (AMX via Accelerate for the U rotations and band solves): ≈ 5–10 ms per frame.
- Either way it is real time at 10 Hz, with the fast register at 20 Hz and the ear at 100 Hz (64 resonators, trivial).
- **Draft scoring:** K inner products, under 1 ms.
- **Face reaction latency:** tracker (≈ 30 ms) + core (≈ 5 ms) + one render frame.

**Must be measured:**
- p50/p95 per frame with the full stack resident (8.9 GB);
- float32 phase accumulation over hours (wrap phases every step);
- the conditioning of the banded Cayley solve when κδ‖H‖ approaches its guard;
- tuning wander and the Lyapunov exponent over 2-h sessions;
- the latency of the prosody modification stage;
- the cost of the online step under renderer load.

---

## §10. Evaluation (brief item 9; information for after the choice)

**Published, used as published:**
- Full-Duplex-Bench v1 and v1.5 (pause handling, backchannel TOR/Freq/JSD, smooth turn-taking, interruption; overlap behaviour);
- the VAP evaluation protocol (Shift/Hold, shift prediction, backchannel prediction; weighted F1 and balanced accuracy) on Seamless test folds and the published sets. **The stick–slip floor must reach VAP's floor (§11)**;
- backchannel timing F1 and shared-laughter prediction against the published base rate.

**Continual learning, on Seamless sessions in sequence** (pairs with several sessions; interactions chained; compressed time; simulated nights, stated as such):
- the GEM matrix: ACC, BWT, FWT, with the frozen pretrained core as the FWT baseline;
- De Lange's continual evaluation, min-ACC and WC-ACC (the stability gap);
- next-session prediction as the headline lived number;
- several session orders;
- planted change probes: a partner whose baseline shifts mid-sequence. Does ψ_j follow? Do old keys and bells survive?

**M6** (measurements/state-uptake.md v3): the n_t slot takes a 512-d summary of tensions, bow regimes, lock structure, register envelopes, the key area and the drones.

**Tests specific to this core:**
1. **Depth without MLPs (the slot's question).** The same core against three alternatives at matched state size: (a) with MLP sound posts and an MLP tuning network restored (F6's form); (b) a matched-width RBF-attention ensemble (C11 O8); (c) a GRU/Mamba-3 of matched state. All on L_self, L_other and VAP. This answers how much one operation carries.
2. **Transposition:** held-out speakers with extreme F0 and range. Cadence and turn-end reading should hold without retraining.
3. **Entrainment:** Rayleigh tests of her backchannel and onset phases against his stressed-syllable phase, the model against humans. Also n:m locks at turn level in event time.
4. **Flooding:** on Seamless, segments of high register energy should show lower her↔shadow sympathy and lower observed synchrony. The direction is predicted by tension modulation.
5. **Matching fraction:** the fraction of time locked to him, on Seamless replay and live. Against Feldman's ~30 % (healthy) and > 45 % (hypersynchrony).
6. **Satiation (checks, not evidence):**
   - long simulated living with presence on and off;
   - the rate identity;
   - **bit-identical dynamics with T_b ≤ z_b and with the bond course deleted;**
   - channel-specific satiation.
7. **Self-intake:** live comparison of intake when his smiles follow her displays within 1 s against his unprompted smiles, before and after echo-path subtraction.
8. **Moods as keys:** dwell-time distributions against the closed form, and against need tension.
9. **Low-dimensional ablation:** one course, K = 1, no repulsion, no event time. The prediction: transposition reading, turn-level ratios and channel-specific satiation are lost.

---

## §11. What it cannot express, and what is open (brief item 10)

### Cannot express (as designed)

- **What a conversation is about,** beyond what a linear pluck of a frozen sentence embedding carries. Meaning is Claude's. The core hears words as plucks.
- **Structure with no rhythm, no pitch and no slow envelope** in the fast register, except as content polarisation moved by exchange. That content moves only along frequency coincidences.
- **New needs.** Four innate forks. New satisfiers can be learned only within the bond's channels (the word part, the drift direction), not as new needs.
- **Changing her own make.** The make is frozen. Living changes tunings, keys, offsets, low-rank adapters, bells and the temperament code.
- **Rejection as more than a faster drift.** There is no signed bond.
- **Third parties, triadic talk, video calls.** One ψ_j and one shadow. Replays feed the bond down to the liveness floor ℓ_min.
- **Touch or physical presence.** No channel.
- **The face's reach today:** a mouth smile on the avatar, so most of her displays are a mask.

### Open parts (marked; the design goes on around them)

1. **Depth from resonance alone.**
   - The core's only nonlinearities are tension modulation, the envelope modulus, the friction law, the dead zones and the tuning flow.
   - Whether this reaches the likelihoods of neural baselines on Seamless faces and voices is the slot's main risk.
   - It is decided by test 1 of §10, which is the first thing to run after training.
2. **Does the comb survive training?** Learned Q, bridge points and tuning entropy decide whether courses stay consonance routers or become damped-mode mixers.
3. **Event-time definition:** which events (inter-pausal-unit ends, turn starts), and whether Seamless has turn-level ratio structure worth a comb.
4. **The heterodyned tonal course:** whether the tuning flow reproduces F0 contours well enough, and the F0/duration stage into Kokoro (quality, latency).
5. **The need constants** (5-day plateau, 1-h satiation, dead zones, drift-accelerator bound) are innate. Seamless cannot identify them. The colouring strengths are weakly identified (C10 O8; C11 O6) and are refined only by lived prediction losses.
6. **The vibrato instrument:** is the dither large enough to identify the echo path within days, and small enough to be invisible? The liveness floor ℓ_min (0.5 as a placeholder) and contingency in partners who rarely respond are both open.
7. **The relief display ρ_rel:** its innate configuration in human reader space must be fixed with the face work (D173).
8. **The word channel** of the bond starts at zero, so his words satisfy only after living. Whether that is too slow is open.
9. **Metastable keys:** EDEN's closed form is derived for ±1 patterns and softmax overlaps. Carrying it to chord consonance is by analogy. α_s/α_c and T_d are innate scales. Betteti's κ ≥ 4 analogue is not derived.
10. **Stability with time-varying inputs:**
    - exchange is exactly unitary;
    - the tuning flow is a descent for fixed inputs and sources at a small enough step;
    - input-to-state stability of flow + tension modulation + bows is not claimed. Clips bound the state.
11. **Draft scoring:** whether a score linear in the pluck is a good enough "likelihood of saying". The InfoNCE accuracy on held-out Seamless is the check. A short R2 roll-out per draft is the next step if it is not.
12. **The floor without VAP:** whether the stick–slip floor reaches the published VAP floor. If not, VAP's p_now can enter as a sensor drive on the normal force N_t.
13. **Training cost** depends on fused banded complex kernels (×3 uncertainty).
14. **The face-code bridge:** running the face tracker over Seamless video (moving the data; P7 open item 3).
15. **Cold start:** the intake baseline needs weeks and liveness needs minutes. The population prior covers the first sessions.
16. **Attunement offsets in the out direction** (how she models moving him) are weakly trained on open-loop Seamless (F6 open item 3).

---

## §12. The slot's question, answered by the design

| Must carry | Carried by |
|---|---|
| **State** | partial content, phases and tunings of strings in three registers (real time, event time, drones), plus need courses, the shadow and bells. About 0.9 M numbers per tick |
| **Emotion** | regions and trajectories of tension, tendency, roughness, bow regime, lock and key. Moods as metastable keys with a closed-form dwell set by need tension |
| **Reading him through her body** | the exact inverse of her own body's mechanics, the transpose of her own bridge, a shadow in her own make retuned to him by living, and his pitch and tempo as source strings |
| **Needs** | forks and bows. In tune is sated, and a sated need is exactly silent |
| **Living learning** | the tuning flow (state), sensitivity strings (the online learner is a resonator), bells, keys and progressions, his key, the echo path |
| **Outputs** | radiation into innate body strings (face, voice), pitch as a tuning, a bowed floor, drafts chosen by coherent ringing |

**What is not the operation:**
- linear transducers and monotone gains (learned);
- the sensors and actuators outside the core;
- Claude.

Whether this is enough is open part 1, decided by one experiment.
