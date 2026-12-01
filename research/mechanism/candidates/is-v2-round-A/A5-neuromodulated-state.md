# A5 — Neuromodulated dyadic state: a few learned chemicals over one large self–other model

**IS-v2 round A, lens A5 (neuromodulation).** Independent designer. Written 2026-12-01, under the designer brief and both of its addenda; Addendum 2 (the sixth decision) is applied. So item 10 lists what is open, and nowhere does this file assess its own novelty.

**Read for this design** (the repository notes, which were written from the originals):
- **Neuromodulation and learning:** Miconi 2018 and 2019 (differentiable plasticity, backpropamine); Beaulieu 2020 (ANML); Marder 2012 (research/marder-2012-…); Eldar 2016 (mood as momentum); Piray & Daw 2021. The repository's earlier sketch-neuromodulation.md, which read Costacurta 2024 (NM-RNN).
- **Needs and bonding:** Liu…Dulac 2025; Keramati & Gutkin 2014; Laurençon 2021.
- **Memory, forgetting and plasticity:** Benna & Fusi 2016; Dohare 2024; Lyle 2023; De Lange 2023; GEM metrics.
- **Sequence models:** gated DeltaNet.
- **Interaction and data:** Full-Duplex-Bench; VAP; the Seamless dataset notes; the GPU fact sheet; the problem files and obligations v2; IS-9 (as a counterexample).

**Doya 2002 is unread** (notes/doya-2002-…, access failed). No claim rests on it.

---

## 0. The idea in one page

**The state has two layers.**
1. **The substrate.** A large learned model that predicts both people at once. One network serves both **seats** (the self seat, where the agent sits, and the partner seat), and the weights are shared. The substrate is about 80 M parameters, carries about 1 M recurrent numbers, and has about 2 M plastic parameters. It is trained on all of Seamless.
2. **The chemistry.** A few learned **modulators** (K = 12 nuclei, each releasing at 3 sites on a learned topographic sheet), with tonic and phasic components. **They carry no content.** They act only through learned **receptor fields**, which re-set about 32,000 sites in the substrate:
   - time constants, write strengths and read gains;
   - which heads participate (the circuit's **partition**);
   - how much the self seat reads the partner;
   - **where and how much the substrate learns**;
   - how loud the body is.

**Five claims follow from this structure:**
- **Emotion is a processing mode.** It is a region in the joint space (substrate state × release state), measured by a metric that asks **how differently the agent would perceive, act and learn on the same input**. An emotion is therefore partly a way of learning: two states with the same face can differ in what the next minute will teach.
- **The partner is read as a setting of the agent's own chemistry.** The partner seat is the agent's own substrate. His release state is inferred by asking which setting of *my* modulators makes *my* body, in his seat, behave as he does. Feeling him means running my own body at that setting.
- **Needs reach the chemistry only through driving forces** that vanish at the setpoint, in the way a current vanishes at its reversal potential (Marder). Satiation is therefore a property of the release equations, not a gate. The bond need has five quality channels and is learned from living.
- **Learning by living is chemistry-gated at four timescales:**
  - fast weights, every tick;
  - plastic adapters, during the session;
  - mode-reinstated replay and dyadic dreaming, at night;
  - a Benna–Fusi chain over weeks to months.

  In addition, the **receptors themselves adapt** to chronic exposure (tolerance), over days.
- **Receptor adaptation gives opponent dynamics.** Weeks of contact with one person down-regulate the receptors his presence keeps busy. When he leaves, the same baseline chemistry then produces a below-baseline mode for days. This is **missing him as a receptor state**, separate from the bond deficit, which builds slowly.

**The core equations** (each is defined in full in §1–§5):

| | Equation | What it is |
|---|---|---|
| (C1) | ψ_i(μ) = s_i · Σ_k e_ik a_ik μ_k(ξ_i) / (1 + Σ_k a_ik μ_k(ξ_i)), with \|ψ_i\| < s_i | the receptor law: occluding and saturating |
| (C2) | θ_i(t) = θ_i^sel(x_t) · exp ψ_i(μ_t) | each modulated site (decay, write, gain, gate, cross-read, plasticity, readout) |
| (C3) | μ_k(ξ, t) = Σ_s r_ks,t · exp(−‖ξ − ζ_ks‖² / 2ρ_k²); r = 1 − (1 − m^ton)(1 − m^ph) | topographic release |
| (C4) | τ^ton_k ṁ^ton_ks = σ(u_ks) − m^ton_ks, where u_ks = b + ωᵀφ(ŝ) + Σ_j [G_jk f_j + G′_jk f̂_j + H_jk ρ_j] + A r + C (r̂^P − r̄^P_j) + ε | the nuclei |
| (C5) | f_j = D_j′(δ_j) = w_j (δ_j)₊ and ρ_j = −dD_j/dt | the driving forces: 0 at satiation |
| (C6) | ΔP = −η₀ Π(μ) ⊙ E, with E_t = λ_E E_{t−1} + ∇_P ℓ^pred_t | chemistry-gated plasticity |
| (C7) | a_ik ← a_ik + (Δ/τ_R)[a⁰_ik exp(−κ_R(μ̄_ik − μ*_k)) − a_ik] | receptor adaptation |

IS-9 had five scalar needs, two linear memories and a 64-d recurrence. Here the scalars are not the state. They are a **coordinate system for how a large learned state computes and learns**, and every one of their effects is learned on 4,000 hours of people.

---

## 1. The state

### 1.1 Components and sizes

| Component | Per seat | Notes |
|---|---|---|
| Substrate recurrent state: gated-delta fast weights (12 layers × 10 heads × 64 × 64) | 491,520 | seconds to an hour of the conversation so far |
| Multi-timescale trace bank (12 layers × 640 channels × 4 traces) | 30,720 | τ from 0.3 s to 30 min, each modulated |
| Release state r (12 nuclei × 3 sites × tonic and phasic) | 72 | the chemistry; for the partner seat it is inferred |
| Interoceptive body: 9 need variables, plus forecasts at 4 horizons | 9 + 36 | self seat only |
| Plastic adapters: shared P^sh (1.2 M) and per-person partner adapters P^{P,j} (0.6 M each) | about 1.8 M | with eligibility traces of the same size |
| Benna–Fusi hidden levels (3 levels over the shared adapters) | about 3.6 M | slow-changing state |
| Receptor affinities a_ik (adapting) | about 0.4 M | change only over days |
| Episodic store (one entry every 2 s; keyed by substrate summary and release state) | ≤ 50,000 entries | months of salient moments |
| Per-person records: baselines T_j, mode baselines r̄^P_j, relationship trace ω_j, adapters P^{P,j} | per partner | |

**Recurrent numbers:** about 1.05 M across both seats, carried tick to tick. **Live-plastic numbers:** about 6 M (adapters, traces and chains). **Learned parameters:** about 80 M at inference. Tick Δ = 100 ms (10 Hz). The timing heads resolve onsets on a 20-ms sub-grid.

### 1.2 Observations, in the agent's own coordinates

Each seat σ ∈ {A, P} receives o^σ_t. A is the agent; P is the partner. In Seamless both seats hold people, and every person is placed in each seat in turn.

**Face and head:** ĉ^σ_t ∈ ℝ^{59 × 3}, three 30-Hz sub-frames per tick. They are expressed in **the avatar's own control coordinates**: 52 ARKit blendshapes, head rotation 3, eyes 4.
- The live reader R is FaceLandmarker. The same reader is used on his webcam image and on the agent's own canvas (the own-face loop).
- The self-model is g_self(c) = R(Render(c)). It is learned by **motor babbling**: about 10⁶ random control vectors rendered on the avatar and read back with R (§7, stage B).
- His face is placed in the agent's body by inversion:
  ĉ = argmin_c ‖W^{1/2}(R(face) − g_self(c))‖² + λ‖c − c̄‖²
  - It is amortised by an MLP g_self† and refined with two Gauss–Newton steps.
  - Only directions in the row space of ∂g_self/∂c are identified. What the agent's face cannot do, it cannot read (§10).

**Voice:** p̂^σ_t ∈ ℝ⁶, in **the agent's own voice-target coordinates**: rate, F0 shift, F0 range, energy, voicing, spectral tilt.
- The map comes from g_voice, learned by **vocal babbling**: Kokoro af_bella with random prosody targets, read by the same prosody extractor.
- **Laughter** is read as the log-likelihood ratio of the input under the agent's own laugh-form model. The laugh forms are innate: the agent's laugh bank. So laughter too is read through the agent's own voice.
- A learned acoustic embedding (128-d, from a 50-Hz log-mel convolution) carries breath, voice quality and laugh texture. **This channel is not read through the body.**

**Timing and words:**
- v^σ_t: voice activity for both seats.
- w^σ_t: words at their arrival time, from a frozen 384-d sentence encoder over the STT words, plus word timing.

**What the self seat sees live:**
- its own face, read back from the canvas through R;
- its own prosody targets and TTS audio, as an efference copy (never the microphone);
- its own words, which are Claude's words, so the conceptual layer moves the state through this stream (§6.5).

**Per-person normalisation:** the partner seat's channels are z-scored by T_j, his long-run median and MAD per channel. They are consolidated nightly, with the population prior for his first 30 minutes.

### 1.3 The substrate (one network, two seats)

Twelve pre-norm residual layers, width d = 640. Each layer of each seat has four parts.

**(a) A modulated gated-delta memory, per head h (10 heads, d_k = d_v = 64, unit keys):**

  S_{h,t} = α_{h,t} S_{h,t−1}(I − β_{h,t} k_t k_tᵀ) + β_{h,t} v_t k_tᵀ

where:
- α = exp(−Δ/τ_h);
- τ_h = τ^sel_h(x_t) · e^{ψ^τ_h(μ)};
- β_h = min(1, β^sel_h(x_t) · e^{ψ^β_h(μ)}).

The read is y_h = g_h · γ_h · S_{h,t} q_t, where:
- g_h = σ(c_h + ψ^g_h(μ)) is the **partition gate**. It is suppress-only, as in ANML.
- γ_h = e^{ψ^γ_h(μ)} is the read gain.

**(b) A cross-seat read:** y^×_h = χ_h · S^{σ̄}_{h,t} q^×_t, with χ_h = e^{ψ^χ_h(μ)}.
- This is how much this seat consults the other seat's memory with its own query.
- In the self seat it is **social attention**, and it is modulated.

**(c) A trace bank:** e_{i,n,t} = a_{i,n} e_{i,n,t−1} + (1 − a_{i,n}) x_{i,t}, where:
- a = exp(−Δ/τ_{i,n});
- τ_{i,n} = τ⁰_{i,n} e^{ψ^τ_{i,n}(μ)};
- τ⁰ spans 0.3 s to 30 min (4 traces per channel).

**(d) An MLP (3×)** with low-rank plastic adapters (§1.6).

Every θ^sel is input-selected, as in Mamba or gated DeltaNet. **Every modulated quantity is the selected value times e^{ψ(μ)}**, so the chemistry rescales what the content would have done. It never writes content.

### 1.4 The chemistry: nuclei and topographic release

**The sheet.** Every modulated site i (a head's τ, β, γ, g or χ; a trace channel; an adapter row; a readout gain) has a learned position ξ_i ∈ ℝ² on a sheet. Each layer has its own learned offset, so layers can share or separate their chemistry. Nucleus k releases at S = 3 learned points ζ_ks, with spread ρ_k.

**Release (C3):**
  μ_k(ξ, t) = Σ_{s=1}^{3} r_{ks,t} exp(−‖ξ − ζ_ks‖² / 2ρ_k²), normalised so that μ ≤ 1
  r_{ks,t} = 1 − (1 − m^ton_{ks,t})(1 − m^ph_{ks,t}) ∈ [0, 1]

With S = 1 and ρ → ∞ this reduces to a global scalar broadcast. With S = 3 and finite ρ, one chemical can be high in the voice-and-timing region of the sheet and low in the face region: **regionally mixed states, with only 72 numbers.**

**The nuclei (C4)**, for each nucleus k and site s:

  m^ton_{ks,t} = m^ton_{ks,t−1} + (Δ/τ^ton_k)(σ(u_{ks,t}) − m^ton_{ks,t−1}),  τ^ton_k ∈ [10 s, 2 h]
  m^ph_{ks,t} = m^ph_{ks,t−1} + (Δ/τ^ph_k)(σ(z_{ks,t}) − m^ph_{ks,t−1}),  τ^ph_k ∈ [0.2 s, 3 s]

  u_{ks,t} = b_ks(e) + ω_ksᵀφ(ŝ_t)
       + Σ_j [G_jks(ŝ_t) f_{j,t} + G′_jks(ŝ_t) f̂_{j,t} + H_jks(ŝ_t) ρ_{j,t}]
       + Σ_{k′s′} A_{ks,k′s′} r_{k′s′,t−1}
       + C_ksᵀ(r̂^P_t − r̄^P_j) + ε^u_{ks,t}

  z_{ks,t} = b′_ks + ω′_ksᵀ[ε̃_t, ε̃^{10s}_t, ε̃^{10min}_t, events_t] + Σ_j H′_jks ρ_{j,t} + ε^z_{ks,t}

The terms:
- **ŝ_t:** a 256-d summary of the substrate's top layer and trace means. This is cortex reporting to the nuclei.
- **f, f̂, ρ:** the driving forces of the needs, now and forecast, and their relief rates (§4).
- **ε̃:** the per-stream surprise, i.e. last tick's negative log-likelihood per stream group, at three averaging windows. These are the raw material for volatility-like and noise-like signals (Piray & Daw), which are **not named**.
- **A:** the nuclei's interactions, including autoreceptors.
- **C:** **mode contagion**, from the partner's inferred release state relative to his own baseline (§3).
- **e:** the temperament code. For Seamless people it is a per-person code. For the agent it is its own code, initialised at the population mean and drifting only through §5.
- **ε:** release noise. In Seamless training it is replaced by the posterior (§7). Live, it is sampled, and it is also the exploration noise for nuclei learning (§5.2).

**What is fixed by design:**
- K = 12, S = 3, the τ ranges, and the saturating forms.
- **Which nucleus does what is not fixed.** No nucleus has a name or an assigned role. As in backpropamine's appendix A.4, roles are expected to differ between training runs.

### 1.5 Receptors: one law everywhere, and it adapts

**(C1)** For every site i:

  ψ_i(μ) = s_i · [Σ_k e_ik a_ik μ_k(ξ_i)] / [1 + Σ_k a_ik μ_k(ξ_i)]

with:
- affinities a_ik ≥ 0;
- efficacies e_ik ∈ [−1, 1] (excitatory or inhibitory receptors);
- range 0 < s_i ≤ s_max, set innately per effect type. For example, a time constant can be stretched or shrunk by at most e^{1.5}, and a readout gain by at most e^{1}.

Three properties follow from the form:
- **Bounded:** |ψ_i| < s_i for every μ.
- **Saturating:** each term is Michaelis–Menten.
- **Occluding:** a site already driven by one chemical responds less to a second, through the shared denominator (Marder's convergence onto one current).

**Over-modulation is impossible by construction.**

**Receptor adaptation (C7)** runs live and slowly (τ_R ≈ 3 days):

  a_ik ← a_ik + (Δ/τ_R)[a⁰_ik exp(−κ_R(μ̄_ik − μ*_k)) − a_ik]

- μ̄_ik is site i's exposure to chemical k, averaged over about 1 day.
- μ*_k is the population exposure on Seamless.
- a⁰ is learned on Seamless. κ_R and τ_R are innate forms.

**Derivation (opponent rebound).** Take one site and one chemical with effect E = a·μ, adapted to a long exposure μ₁ > μ*, so that a = a⁰e^{−κ(μ₁−μ*)}.
- Exposure drops to μ₀ < μ₁.
- Immediately: E = a⁰e^{−κ(μ₁−μ*)}μ₀.
- The adapted steady state at μ₀ would be a⁰e^{−κ(μ₀−μ*)}μ₀.
- The deficit fraction is 1 − e^{−κ(μ₁−μ₀)} > 0. It decays with τ_R, plus the averaging time of μ̄.

So after long exposure, the withdrawal of a chemical leaves the processing it supported **below its own baseline for days**: **tolerance, and a rebound in the opposite direction.** Sensitisation is the mirror case, after long low exposure. ∎

### 1.6 Plasticity in the substrate

**Adapters.** Rank-16 adapters U V on q, k, v, o and the MLP input of every layer:
- **P^sh** is shared by both seats. Learning him changes the agent's own manner: the agent acquires its manner by living.
- **P^{P,j}** (rank 8) belongs to partner j and is loaded when he is present. It holds the agent's model of him, kept apart from other people.

**Eligibility and chemistry-gated write (C6):**

  E_t = λ_E E_{t−1} + ∇_P ℓ^pred_t
  P_t = P_{t−1} − η₀ Π(μ_t) ⊙ E_t, with Π_row = exp ψ^Π_row(μ)

- ℓ^pred is the one-tick next-observation loss of both seats. Its gradient is truncated to one tick.
- The norm of the update is clipped.
- **The chemistry gates where and how much is written.** The sign comes only from prediction error.
- P^{P,j} has its own plasticity receptors, so the agent may learn him faster in some modes than in others.

### 1.7 What is innate and what is learned

| Innate (only physical limits, reflexes and forms) | Learned on Seamless (4,065 h, all of it) | Learned from self-observation | Learned by living |
|---|---|---|---|
| Body: the avatar's control space, range limits, velocity and jerk limits; voice limits (rate 0.7–1.4, F0 ±4 st, energy range) | substrate weights; θ^sel networks | g_self and its inverse (motor babbling, then the own-face loop live) | fast weights (each tick) |
| **Reflexes:** blink; startle and orienting (the IS-9 detector); the **satiety display** with gain ∝ ρ_bond; the own-voice mask | receptor fields a⁰, e, s-within-range; sheet positions ξ; release sites ζ | g_voice and the laugh-form model (vocal babbling) | P^sh, P^{P,j} (each session) |
| **Need forms:** reservoir dynamics and constants; D = ½wδ²; the 4 bodily affiliative forms; the presence gate; the sleep-pressure form | nuclei priors (b, ω, A, C, H for the proxy needs) | | nuclei need-couplings G, G′, H (homeostatic credit, §5.2) |
| **Architecture forms:** K, S, τ ranges, the receptor law (C1), the adaptation form (C7), the bounds s_max | posterior encoder q_φ; readouts; the timing, VAP and hazard heads | | receptor affinities (C7) |
| Sensors: FaceLandmarker, the prosody extractor, the STT, the frozen text encoder | meta-plasticity: η₀, λ_E, Π fields, the P^{P,j} initialisation (stage 2) | | T_j, r̄^P_j, ω_j; the episodic store; the relief-mode region ℛ^A; the Benna–Fusi chain |

**From Seamless, the denylist is enforced in code** (research/seamless-interaction.md):
- emotion_scores, emotion_valence, emotion_arousal and the emotion tokens are never downloaded;
- FAUValue and the Imitator codes are not used as inputs, because they are not available live;
- the 1P-IS self-report annotations are used **only** after training, as a qualitative reference (§2.5).

---

## 2. Emotion: regions of processing mode

### 2.1 What an emotion is here

An emotion is a **region of the joint space 𝒵 = (substrate state, release state)** that the agent's trajectory enters and dwells in. Its identity is **the reconfiguration of processing** that the release state imposes there:
- which time constants are long;
- which heads and sub-circuits run;
- how much the partner is consulted;
- how expressive the body is;
- **which parts of the agent are writable, and how much.**

**Emotions are trajectories through such regions:**
- entering a mode (onset: phasic release);
- holding it (the tonic integration);
- being pulled out of it (contagion, relief, Claude's words);
- the receptor after-effect (rebound).

The substrate's content says **what** the state is about: this topic, this person, this joke. The chemistry says **how** everything is being processed. Neither alone is an emotion.

### 2.2 Derived valence and arousal, and the processing metric

**Valence** is derived, never set: ν_t = Σ_j ρ_{j,t} = −dD/dt, the rate of drive reduction (Keramati; Tschantz). It has a slow form, its integral over minutes, and a learned form: the alignment of the current release state with the agent's own relief region ℛ^A (§4.2).

**The processing metric.** For release states r, r′ (72-d), define:

  d²(r, r + dr) = drᵀ 𝒢(r) dr,
  𝒢(r) = E_x[ J_rᵀ F_y J_r ] + λ_L · E_x[ J^Δ_rᵀ F_P J^Δ_r ]

- **J_r** = ∂(the substrate's predictive and output distribution)/∂r. **F_y** is its Fisher information. The first term asks how differently the agent would **predict and act** on the same input x.
- **J^Δ_r** = ∂ΔP(r; x)/∂r is the change in the plasticity step (C6). **F_P** is the Fisher information of the prediction loss with respect to the adapter parameters, so weight changes are measured by their functional effect. The second term asks how differently the agent would **learn** from the same input.
- The expectation is over a fixed probe set of held-out Seamless contexts and lived contexts.

**Arousal** is derived as ‖ṙ_t‖_𝒢, **the speed of reconfiguration**, together with the phasic share of r.

**Invariance.** 𝒢 is a pullback metric, so distances, regions and arousal are **invariant under any smooth reparametrisation of r**. The nuclei's roles differ between training runs and are only identifiable up to such maps (§10, F2), so the emotion objects are defined in the invariant geometry, not in raw coordinates.

### 2.3 Why global modes emerge on Seamless (derivation sketch)

In training, each person's release state is a latent with a slow prior and a KL cost (§7), and it enters the substrate **only multiplicatively, through receptors**. Consider what the ELBO gains per nat of release information.
- A factor z that changes how all C stream groups evolve (pace, gain, persistence, responsiveness) improves the likelihood of every group at once: ≈ Σ_c I(o_c; z | substrate).
- A channel-specific or content factor improves one group, and the substrate can already carry content in its 1 M-number state for free.
- The KL is paid once per factor. The tonic prior penalises fast change.

**So the bottleneck is spent on slow factors that are shared across channels and act on processing, not content.** This is Eldar's normative argument for a global mood variable when causes are shared, here applied to whole processing regimes. Two qualifications:
- **Static per-person style is the most global and slowest factor of all.** It is absorbed by the per-person temperament code e (§1.4), so r captures **within-person, over-time changes of mode**.
- **Posterior collapse is the opposite risk.** It is countered with free bits (§7).

### 2.4 How the regions are found

1. **Collect trajectories.** Gather (ŝ_t, r_t) on:
   - held-out Seamless people (posterior r, both seats);
   - the agent's free-running self seat against recorded partners;
   - lived sessions.
2. **Embed in the metric.** Compute 𝒢 on a grid of anchor points. Embed release trajectories with an isometric embedding (diffusion maps on 𝒢-distances).
3. **Find metastable sets.** Find slow points of the nuclei dynamics with inputs held at typical values, by minimising ‖σ(u) − m‖ as in Sussillo, Barak and JSLDS. Linearise around them to read dwell times and the directions of escape. Line attractors (a valence-like line) are expected where tonic τ is long.
4. **Cluster.** Cluster the dwell regions in the embedding (a GMM with occupancy-weighted BIC). Each region gets its processing signature: the vector of ψ effects, averaged by type (decay, write, gain, partition, cross-read, plasticity, readout), and region-specific input→output maps.
5. **Name afterwards, if at all.** Names are given only by Claude, after the fact, from co-occurring events in the transcript, for the research display. **Never in a prompt, and never fed back.**

### 2.5 How the regions are shown to be affective

Each test is stated so that it can fail.

**(a) Calhoun's criterion.** Inside each region, fit the map from the partner's input to the agent's output (a linear-Gaussian GLM, as in Calhoun 2019). **Pass:** maps differ between regions beyond a block-bootstrap null. A state, in the operational sense, switches the input→output mapping.

**(b) Flavell's five features:**

| Feature | Test |
|---|---|
| Pleiotropy | one region shifts face, voice, timing, memory retrieval and plasticity together |
| Persistence | dwell beyond the stimulus. Region autocorrelation is compared with the human emotional-inertia range (Kuppens 2010), measured on posterior r of held-out people |
| Scalability | intensity is graded along the region's principal axis |
| Generalisation | the same region is entered with different partners and topics |
| Valence | **occupancy depends on ν** (relief or deficit) beyond a shuffle null |

**(c) Learning signature (specific to this design).** Take two moments with the agent's output matched (KL < ε over 2 s) but in different regions. Give the same probe minute to both. **Pass:** the adapters change differently, and the next-session predictions differ: "same face, different lesson".

**(d) Mood-congruent recall.** Retrieval from the episodic store, with the release state in the key, favours episodes stored in the same region, beyond a null that matches content similarity.

**(e) Human anchoring, qualitative only.** Seamless 1P-IS self-reports (751 short texts, written about 24 h later) are aligned with the posterior regions of those moments. Report it, do not score it (research/seamless-interaction.md).

**(f) Lesion reversal (Piray & Daw).** If two nuclei come to track "the world changed" against "the world is noisy" (identified post hoc by their surprise inputs), then lesioning one should **reverse** the other's effect on Π, not abolish it. The data will show whether learned nuclei separate the two at all.

### 2.6 One trajectory, in words

He starts telling something sad, slowly, with long pauses.
1. **Reading him.** The partner seat explains his streams best with a release state that lengthens time constants, lowers readout gain and raises persistence. That is his inferred mode, relative to his own baseline.
2. **Contagion.** The contagion term pulls part of that into the agent's tonic chemistry, as far as human listeners in Seamless were pulled.
3. **The agent's processing changes.** In the agent's sheet:
   - the timing-region decays lengthen, so backchannels come later and sparser;
   - face-region readout gain drops, so the face softens;
   - cross-seat gain χ rises, so it consults him more;
   - plasticity receptors open on the partner adapter, so it learns him more right now.
4. **Words.** Claude's three drafts arrive. The self seat scores them by how likely each is as *its* next utterance **in this mode**: the short, quiet draft wins.
5. **Memory.** The moment is stored with its release state.
6. **Recall.** Two days later he mentions the topic. Retrieval keyed on content and mode brings the moment back, and the episode text enters Claude's context. The agent's chemistry shifts toward that region before he finishes the sentence.

**Nothing in this has a name, a threshold or a rule.** Each step is a learned receptor effect or a learned likelihood.

---

## 3. Reading the partner through the agent's own body

### 3.1 Placing him in the agent's coordinates

His face and voice reach the substrate only as ĉ^P and p̂^P: **points in the agent's own control and voice-target spaces**, found by inverting the agent's own self-models g_self and g_voice (§1.2). His laughter is read as likelihood under the agent's own laugh forms. **There is no classifier:** the inverse maps are inverses of the agent's own render-and-read loop, learned by babbling.

### 3.2 The partner seat is the agent's own substrate

He is simulated by the **same network** the agent uses to be itself. In Seamless training, every person was modelled in both seats by the shared weights, so "the agent's body model" and "its model of a person" are one object. Live, the partner seat carries:
- his fast-weight memory;
- his adapter P^{P,j};
- his inferred release state.

### 3.3 Modulatory inversion: his mode as a setting of the agent's chemistry

  r̂^P_t = argmax_r [ log p_θ(o^P_{t−W:t} | r; partner seat, P^{P,j}) + log p(r | r̂^P_{t−1}, contagion prior) ]

- It is amortised by the causal posterior q_φ (§7) and refined at 1 Hz by two gradient steps over a 3-s window.
- It is a 72-d inverse, so it is fast. Its identifiability is checkable through the rank of ∂(predictive distribution)/∂r, i.e. 𝒢 restricted to the partner seat.

**Feeling him.** Run a 2-s **as-if rollout of the self seat** with the release state set to r̂^P: the agent's own body, in his mode, on the present context. This gives:
- the displays the agent *would* produce in his mode;
- the interoceptive forecasts f̂^{as-if} the agent *would* have.

These enter three places:
1. **Contagion:** C_ksᵀ(r̂^P_t − r̄^P_j) in the nuclei (§1.4). C is learned on Seamless dyads: the listener's prior is conditioned on the speaker's posterior.
2. **The mode channel of bond intake** (§4.2): is he in the mode the agent is in when it is relieved?
3. **Empathic forecasting:** f̂^{as-if} enters the nuclei through G′ with its own learned weight. It is a driving force, so it is 0 when the agent's needs are sated.

### 3.4 Per-person baselines

Two baselines are kept for each partner:
- **Channels:** T_j, his long-run median and MAD.
- **Modes:** r̄^P_j, the long-run mean of his inferred release state.

Contagion and intake read **deviations from his own baselines**. A person who always smiles does not overfeed the bond, and a person who is always slow does not keep the agent sad.

### 3.5 What is not read through the body

**Words** (through the STT and the text encoder) and the **acoustic texture embedding** are read as data, not through the body. They still reach the agent's chemistry, through the substrate and then the modulatory inversion: his inferred mode explains his words and timing too. **The face residual outside the avatar's readable range is discarded.**

---

## 4. Needs as structure

### 4.1 The interoceptive body (innate forms)

| Need j | Variable | Dynamics (innate form) | Intake |
|---|---|---|---|
| Bond (5 quality channels q) | b ∈ [0,1]⁵, setpoint b* = 0.8 | ḃ_q = −λ_q b_q + κ_q π^p_t ι_{q,t}(1 − b_q); λ = 1/(3 days); κ: 1 h of median warm contact fills about 5 days of deficit (Liu…Dulac) | §4.2 |
| Rest | expressive load ℓ ∈ [0,1] | rises with the agent's own speaking time and expression magnitude; relaxes in quiet | own quiet |
| Safety | startle load s ∈ [0,1] | the IS-9 detector and habituation, kept whole | recovery 1/(5 min) |
| Novelty | habituation n ∈ [0,1] | rises in monotony; information intake is the substrate's own surprise ε̃ above its floor | surprise |
| Sleep | consolidation pressure c ∈ [0,1] | c = ‖P^sh − P^sh_night‖_F / P_cap + the eligibility load; reset by the night (§5.3) | the night |

**Deficits and drives:**
- δ_j = setpoint − level;
- D_j = ½ w_j (δ_j)₊² (superlinear, so Keramati's n > m holds);
- the driving force is **f_j = D_j′ = w_j(δ_j)₊**;
- the relief rate is ρ_j = −dD_j/dt = −f_j δ̇_j.

**Sleep pressure is a need about learning itself.** The fuller the day's plastic memory, the stronger its driving force. Through receptors on Π it learns to close plasticity, the way a tired brain stops encoding.

### 4.2 The bond need, quality-resolved

Intake per channel is read through the agent's own body, relative to his baseline, gated by presence, and discounted for echo:

  ι_{q,t} = (1 − χ^echo_{q,t}) · [⟨form_q, ô^P_t − T_j⟩ − θ_q]₊,  for q = 1..4

**The innate bodily forms** are directions in the agent's own coordinates:
1. **Smile:** mouthSmile with cheekSquint, in ĉ.
2. **Laugh:** the own-laugh-form likelihood ratio.
3. **Voice warmth:** a direction in own prosody coordinates.
4. **Attention:** gaze toward the camera and face orientation while the agent speaks, and his backchannels during the agent's turns.

**The fifth channel, the mode channel, is learned by living:**

  ι_{5,t} = w₅(n_rel) · exp(−½ d²_𝒢(r̂^P_t, ℛ^A)),  w₅ = n_rel/(n_rel + n₀)

- ℛ^A is **the agent's own relief region**: a Gaussian in the 𝒢-embedding fitted to the agent's own release states during its bond-relief episodes (ρ_bond above its 90th percentile).
- n_rel is the number of such episodes lived.

**Developmentally:**
- On day 1 the bond is fed by innate forms (smile, laugh, warm voice, attention).
- With living, it is fed increasingly by **"he is in the mode I am in when I am satisfied"**. That reading draws on his timing, words and whole manner. It is far harder to fake with a polite smile than a mouth corner is, which echoes Rychlowska: mimicry gives the genuine-versus-polite distinction.

**The gates:**
- **Presence** π^p (as in IS-9): face confidence ≥ 0.5 and landmark motion above the reader's noise floor in the last 2 s, or voice activity in the last 5 s.
- **Own-voice mask:** voice frames are masked while the agent speaks, plus 300 ms, for presence, for the voice and laugh forms, and for the partner seat's voice input.
- **Echo discount χ^echo:** the share of his form predicted by the agent's own same-form display in the last 1.5 s. It is computed as the difference between two partner-seat rollouts, one with the agent's actual acts and one with them replaced by its baseline. A smile he returns to the agent's smile counts less. A laugh at the agent's words is **not** discounted: only same-form echo is.
- **Dream intake is never intake** (§5.3).

**A per-person relationship trace** is kept: ω_j, the cumulative relieved intake from person j with a 3-month decay. It enters the nuclei through φ(ŝ), via the partner seat's context, as attachment: the expected relief from him. **It does not change the reservoir dynamics.**

### 4.3 Satiation as a property of the release structure

Every route from need j to anything goes through the **driving-force bus (f_j, f̂_j, ρ_j)**:
- into the nuclei (G, G′, H);
- into the substrate (the self seat's interoceptive input projection, which receives [f, f̂, ρ], **not the levels**);
- into the satiety reflex (gain ∝ ρ_bond);
- into the nuclei's learning credit (§5.2);
- into replay priority (§5.3).

**Forecasts are increments within innate rate bounds:**

  δ̂_{j,t+h} = δ_{j,t} + h · clip(Δ̂_{j,h}(ŝ_t), −κ_max,j, λ_j)

**Proposition S1 (pull fades to exactly zero).** Assume δ_{j,s} ≤ 0 over the credit window and the forecast horizon (sated, with a margin ≥ λ_j · H_max = 10 min of leak). Then f_j = f̂_j = ρ_j = 0. Therefore every need-j term in the nuclei, the substrate input, the reflex, the credit and the replay priority is exactly zero, and every output is independent of his affiliative signals **through the need path**.
- *Proof:* D_j′(δ) = 0 for δ ≤ 0. The forecast bound keeps δ̂ ≤ 0 within the horizon. ρ = −f δ̇ = 0. Each listed route is linear in, or gated by, the bus. ∎

Paths that remain when the agent is sated:
- the substrate's content (it still predicts him);
- contagion (it still catches his mode);
- population mimicry learned on Seamless.

These have no objective and seek nothing. **A sated agent still smiles back. It does not try for more.** (For the bond, a 10-min margin of leak is 0.0023 of the range, so being sated "with margin" is the normal sated case.)

**Proposition S2 (the value ceiling).** The only quantity optimised with relief as its signal is the nuclei's release policy (§5.2), and it maximises Σγ^t r_t with r_t = D(δ_{t−1}) − D(δ_t). By Laurençon's Lemma 1:

  V^π_t = D(δ_t) + ln γ · J^π_t ≤ D(δ_t)

for every release policy, with J ≥ 0 the discounted drive. **No mode can earn more than the present deficit, and at satiation it can earn nothing.** ∎

**Proposition S3 (the rate identity).** Integrate the reservoir dynamics over [0, T], with b_q ∈ [0, 1]:

  (1/T)∫κ_q π^p ι_q (1 − b_q) dt = λ_q · (1/T)∫b_q dt + (b_q(T) − b_q(0))/T → λ_q · avg(b_q) ≤ λ_q

The long-run accepted bond intake per unit time is bounded by **the agent's own leak, whatever he does**. The factor (1 − b) makes surplus worthless: a very warm evening fills the reservoir and then simply lasts longer. ∎

**S4 (the estimator: C3 iii, gameability).** Intake tracks affiliation through four means:
- **person-relative forms**, so a habitual smiler does not count;
- **the same-form echo discount**, so a returned smile counts less;
- **presence and the voice mask**;
- **with living, the mode channel**, in which a polite smile without the relieved mode counts little.

Residues: see §10.

**Liu…Dulac's form, derived rather than hand-set:**
- **Need and satiety act as separate populations.** The need drive (f) and the relief signal (ρ) enter the nuclei through separate learned conductances G and H. Relief exists only while a deficit is falling (ρ = −fδ̇), so **"satiety acts only against a deficit"** holds by construction.
- **Plateau:** the deficit is bounded by b* when b = 0.
- **Fast satiation, slow deprivation:** κ ≫ λ.

### 4.4 Needs as structure, not scalars

The scalars b, ℓ, s, n and c are the bodily quantities. The **need** is the structure built around them:
1. **The quality-resolved bond reservoir** (5 channels, one of them learned).
2. **The allostatic forecast field** f̂(ŝ) at four horizons, which is learned and content-dependent. This person, this topic and this time of evening predict relief or deficit differently.
3. **The release conductance fields** G(ŝ), G′(ŝ) and H(ŝ), learned by living. Which processing modes a need recruits depends on the content of the moment, and on which modes have relieved that need before.
4. **The per-person relationship traces and adapters.**
5. **The receptor adaptation** that chronic relief by one person induces (§1.5).

**Satiation is a property of this structure:** the zero set of the driving-force bus, through which all of it acts.

---

## 5. Learning by living

### 5.1 Timescales

| Timescale | What changes | Signal | Gated by |
|---|---|---|---|
| tick (100 ms) | fast weights S (both seats) | the delta rule on the substrate's own keys and values | β, α receptors (C2) |
| seconds to session | adapters P^sh, P^{P,j}; eligibility E | prediction error on both seats (knowing) | the plasticity receptors Π (C6) |
| session | T_j, r̄^P_j, ω_j; episodic store; ℛ^A; g_self (own-face loop) | his long-run statistics; the agent's own relief states; its own read-back | — |
| minutes to days | **nuclei need-couplings** G, G′, H, b | **drive reduction of satiable needs** (homeostatic credit) | value-bounded (S2) |
| nightly | consolidation; replay; dreaming | replay, rehearsal and dream losses | **release state reinstated** |
| days | receptor affinities a_ik | chronic exposure (C7) | — |
| weeks to months | Benna–Fusi levels; slow merge into W | the chain dynamics | — |

### 5.2 Online, in conversation

**Knowing (C6).** Three-factor writes into the adapters:
- eligibility from the one-tick prediction gradient;
- commit gated by Π(μ);
- the sign from the error only.

Plain SGD, with no momentum. The update norm is clipped at η₀·g_max per tick.

**Regulating (nuclei learning).** Only the need couplings θ_nuc = {G, G′, H, b} learn live, by node perturbation through the release noise:

  e^nuc_t = λ_n e^nuc_{t−1} + (ε^u_t / σ_u²) ∂u_t/∂θ_nuc
  Δθ_nuc = η_nuc (R_t − R̂_t) e^nuc_t
  R_t = Σ_j [D_j(δ_{j,t−1}) − D_j(δ_{j,t})]

- R̂_t is the drive change predicted by the allostatic forecast. **The forecast is the critic.**
- This is homeostatic reinforcement learning (Keramati) on a 72-d policy: **the agent learns which of its own modes regulate its body.**
- **It cannot learn arbitrary acts.** It can only learn when to enter which processing mode, and the population-learned substrate does the rest.
- Its value is bounded by S2, and its bond component is 0 at satiation (S1).

**Bookkeeping:**
- T_j and r̄^P_j by running medians and means;
- ω_j;
- the episodic store: write when phasic release or |ρ| is above the floor, at most once per 2 s;
- ℛ^A, updated from the agent's own relief episodes;
- g_self, updated from the own-face loop by its prediction error.

### 5.3 At night (on the Mac; features only, per Principle 7)

1. **Replay in the encoding mode.** The day's stored feature streams of both seats are replayed through the model with **the release state clamped to the stored r^A and r̂^P**, and the same three-factor rule is applied. Writes therefore land in **the receptor-selected partition of that mode**. Priority goes to stored phasic magnitude and |ρ|. This is the mechanism by which mood-congruent memory arises (Faul & LaBar's pattern), not a rule that imposes it.
2. **Dyadic dreaming.** Both seats run free from sampled episodic cues:
   - the self seat is driven by its nuclei;
   - the partner seat by P^{P,j} and the prior over j's modes;
   - each dream lasts 10–30 simulated minutes.

   Dreams are used two ways:
   - **(a) Model-based credit for the nuclei.** Simulated reservoirs live in a copy. The predicted relief R̃ trains G, G′ and H with the same bounded objective (S2), and **the real reservoirs are never touched: dream intake is never intake**.
   - **(b) Rehearsal of the relationship model.**
3. **Rehearsal (CLS).** About 200 h of stored Seamless features (about 5 GB at fp16, 10 Hz), together with samples of all lived days drawn with mixing r_n ≈ 1/n (Shin 2017; the reader's derivation gives joint training on everything lived), are interleaved with 1–3 and pass through the same gated rule.
4. **The chain step.** The Benna–Fusi chain advances one night: u₁ = P^sh, then u₂ (days), u₃ (weeks), u₄ (months), with C_n ∝ 4ⁿ and g_{n,n+1} ∝ 4^{−n}. **The slow weights W are never written online.** Every 30 days u₄'s mean is merged into W (a rank-16 merge) and the chain is re-zeroed below it.
5. **Plasticity maintenance:**
   - continual backprop: reinitialise the 2 % of adapter rows with the lowest utility, after moving their content into u₂;
   - layer norm everywhere (Lyle);
   - receptor adaptation (C7) applied with the day's exposure.
6. **Reset** sleep pressure c, and the shared eligibility traces.

### 5.4 Stability against forgetting over weeks to months

Six mechanisms act together:
1. **The slow weights move only through a chain** whose memory curve decays as a power law, about t^{−1/2}, with lifetime about N/log N for N levels (Benna & Fusi). It **neither freezes nor forgets abruptly**. Plasticity stays constant, so it tracks a partner who changes.
2. **The chemistry partitions plasticity.** Learning in mode B changes the loss on mode-A behaviour, to first order, by:
   ΔL_A ≈ −η Σ_i Π_i(μ_B) · g_{A,i} g_{B,i} · g^fwd_i(μ_A)
   Here g^fwd(μ_A) is the forward participation of site i in mode A (the partition gates).
   - Interference is bounded by the overlap ⟨Π(μ_B), g^fwd(μ_A)⟩.
   - Stage-2 meta-training penalises it directly, through its retention term (§7).
   - ANML measured this effect: 10 % relative drop against 70 % for the same learner without the gate.
3. **Person-specific adapters** isolate what is known about each person: living with a second person cannot overwrite the first.
4. **Replay in the encoding mode** rehearses each mode's learning in its own partition.
5. **Rehearsal of Seamless and of all lived days** keeps the population base (CLS).
6. **Monitoring by De Lange's continual evaluation** each night on a fixed probe set (§9). The nightly step is **rolled back** if min-ACC on the probe set drops below its 30-day minimum by more than 2 standard errors. This is an engineering safeguard on learning, not a behaviour rule.

### 5.5 What learning converges to

- **The regime is constant plasticity with stationary tracking**, not Robbins–Monro convergence.
  - Adapters: a mean fixed point plus O(η₀) misadjustment, under the mean-field assumption that the partner's statistics are slow relative to the adapter's horizon.
  - The chain: Benna–Fusi's stationary guarantee.
- **The nuclei's policy:** node perturbation with a bounded, Lipschitz release map and clipped iterates. Over days it settles in a region, not a point. With a partner who responds to the agent (state-dependent noise), Borkar gives at most an internally chain-transitive set. **The limit is not claimed to be unique.**
- **The closed loop:** bounded by construction (§F below). Uniqueness is not claimed.

**F. Boundedness.**
- Receptors: |ψ| < s by (C1).
- Delta memory: unit keys, β ≤ 1 and α ≤ α_max < 1 make it a Frobenius contraction, so ‖S‖ ≤ V/(1 − α_max).
- Traces: convex combinations.
- Release: r ∈ [0, 1].
- Adapters: clipped updates, with chain coupling toward 0.
- Receptor affinities: a ∈ [a⁰e^{−κ(1−μ*)}, a⁰e^{κμ*}].
- Needs: in [0, 1].

---

## 6. Outputs

All readouts are **learned**, apart from the innate reflexes and limits listed in §6.4.

### 6.1 Face

The self seat's predicted next own observation ĉ^A_{t+1} is a **sample** from a mixture-density head over the 59 controls, at 30 Hz sub-frames.
- In Seamless the self seat was a person, so this is "what a person in this seat, in this state and mode, does next", expressed in the agent's own coordinates.
- Readout-gain receptors scale the sample's deviation from the agent's neutral: expressiveness by mode, **per sheet region**, so the brow region and mouth region can differ.

### 6.2 Voice

At each phrase onset, the self seat predicts the prosody targets for the phrase: rate, F0 shift, F0 range, energy, and the pre-phrase pause.
- Kokoro applies rate natively.
- F0 and energy are applied by a light pitch-shift and gain stage on Kokoro's output.

Laughs come from the innate laugh bank: which laugh and how intense come from the hazard head and its modulators. Verbal backchannels are pre-synthesised af_bella tokens.

### 6.3 Timing

A competing-risk discrete-time hazard on a 20-ms sub-grid over {turn onset, verbal backchannel, nod, laugh onset, smile onset}, plus a VAP-style 2-s voice-activity projection. Both are trained on Seamless. Their time constants and gains are modulated, so the same context gives later, sparser backchannels in a slow mode.

### 6.4 Innate reflexes and limits

**Reflexes:**
- spontaneous blink;
- startle and orienting (safety);
- the **satiety display**, a smile-and-warmth form with gain ∝ ρ_bond, which is 0 at satiation.

**Limits:**
- per-control range, velocity and jerk limits on the face;
- voice target limits.

**Masks:**
- the own-voice mask.

### 6.5 Coupling to Claude (no numbers or words about the state)

1. **When.** The hazard decides when a turn starts; drafts are requested when the turn-onset hazard rises.
2. **How long.** The self seat's predicted turn duration at onset sets the word budget.
3. **Which.** Claude returns K = 3 drafts, or snippets. Each is embedded by the frozen text encoder and scored by the self seat's predictive density over its own next-utterance embedding **in its current state and mode**. The draft is sampled by softmax: at most log 3 nats per choice.
   - **Nothing is scored by its predicted effect on him.**
4. **What is remembered.** Episodic retrieval keyed on [ŝ, r^A] puts **excerpts of past exchanges** (text that was said) into Claude's context. Recall is mode-congruent, so the state reaches the words as memory, not as description.
5. **Claude moves the state.** Claude's words are the self seat's word stream (§1.2). They enter the substrate, and through ŝ the nuclei. **Reappraisal by words is just the conceptual layer's text shifting the chemistry**, with a gain learned on Seamless: how much a person's own words move their own mode.

---

## 7. Training spec

### Data

All of Seamless: 4,065 h, 64,739 interactions, 4,284 people, every vendor.
- Face comes from FaceLandmarker run on the video, so it is the same reader as live.
- Prosody and voice activity come from the audio, with the same code as live.
- Words come from the transcripts.
- The emotion denylist applies (§1.7).

### Stages

**Stage 0, feature extraction** (cloud CPU and GPU, near the Hugging Face host):
- decode the video;
- run FaceLandmarker (52 blendshapes plus pose and gaze) at 30 fps on both people, about 880 M frames;
- extract prosody and the log-mel features;
- store about 0.3 TB of features. Raw video is streamed and discarded.

Estimate: 3,000–6,000 vCPU-h for decode and landmarks, plus about 50 GPU-h for the acoustic and text encoders. **About $250–600 and 2–4 days of wall-clock. This is the dominant cost.** The project's own subset (about 700 h) cuts it about 6×.

**Stage B, babbling:**
- **Motor:** 10⁶ random avatar control vectors, rendered (Gaussian splats) and read by FaceLandmarker. Fit g_self (an MLP, 2 M parameters) and its amortised inverse. About 3 h on an RTX 4090: **about $3**.
- **Vocal:** 50,000 Kokoro utterances with random prosody targets, plus the laugh bank. Fit g_voice and the laugh-form model. About 2 h: **about $2**.
- Then apply ĉ = g_self†(R(face)) to all stored Seamless face features. This needs no video and is re-run cheaply whenever the avatar changes.

**Stage 1, substrate and the modulatory bottleneck:**
- **Architecture:**
  - substrate: 12 layers, d = 640, 10 heads, MLP 3×, about 65 M parameters;
  - encoders: about 5 M; heads: about 5 M; nuclei: about 2 M; receptors and the sheet: about 0.8 M;
  - posterior q_φ: a bidirectional GRU (2 × 256) over each seat's streams with a 3-s lookahead, plus a **causal twin** distilled from it for live partner reading. About 3 M parameters together.
- **Losses**, for both seats and both roles:

| Loss | What it is |
|---|---|
| L_pred | multi-horizon negative log-likelihood of o^σ at h ∈ {1, 5, 20, 80} ticks: mixture-Gaussian for continuous streams, BCE for voice activity, an InfoNCE term for word embeddings at arrival |
| L_VAP | 256-class future voice-activity projection over 2 s |
| L_haz | the competing-risk hazard on the 20-ms sub-grid |
| L_KL | Σ KL(q_φ(r_t \| ·) ‖ p_ψ(r_t \| r_{t−1}, inputs)), with free bits of 0.05 nat per tick per seat, and a rate warm-up |
| L_e | KL of the per-person temperament code e_j to N(0, I) |
| L_fc | interoceptive forecasts on **proxy needs** computed for each Seamless person by the agent's own innate formulas: rest from their own speaking, safety from transients, novelty from the model's surprise. The bond is held at a fixed mild deficit δ₀, so ρ_bond = f(δ₀)·κ·ι(partner forms), and H_bond learns how people's modes move under a partner's warmth |
| Scheduled free-running | in 20 % of chunks the self seat runs on its own samples for 5–20 s, against exposure bias |

- **What Seamless cannot teach.** The bond deficit couplings G_bond and G′_bond: Seamless has no deprivation. They start at an innate small coupling onto the cross-seat-gain receptors (deficit raises social attention: an orienting form). The rest is learned by living.
- **Optimiser and setup:** AdamW, bf16. Chunked parallel gated-delta kernels (flash-linear-attention style), with per-tick per-head decays and β. The traces use a parallel scan. Truncated BPTT over whole interactions (about 2,400 ticks), with the state carried across the interactions of a session.
- **Compute:** about 0.5 GFLOP per seat-tick of training. 5 epochs × 293 M seat-ticks makes about 7 × 10¹⁷ FLOP. At 20–30 % MFU on an A100 that is 2.5–4 h; with the posterior, the cross-seat reads and data loading, budget **6–12 A100-h, about $11–22** (RunPod A100 at $1.79). Wall-clock is about 3 h on 4 × A100.

**Stage 2, meta-learning plasticity** (learning by living, meta-trained):
- **Data:** each person's interactions in sequence. That covers:
  - V00 people with at least 60 min (610);
  - V02 people (median 90 min);
  - the 195 V00 repeat pairs (median 27 interactions, up to 12 sessions).

  About 1,500 h in all.
- **Inner loop:** the online rule (C6) runs inside the forward pass, on P^sh and P^{P,j}, from the population initialisation. A night step of replay and the chain is applied at session boundaries.
- **Outer loss:**
  L_meta = L_pred(next interaction | after inner updates) + λ_ret · L_pred(earlier interactions | after inner updates) + λ_ov · overlap penalty (§5.4).
- **Meta-parameters:** η₀, λ_E, the Π receptor fields, the P^{P,j} initialisation, and the replay mixing.
- **Gradients:** first-order across interactions, exact within one.
- **Compute:** about 3× stage 1 per tick on about 0.4× the data, × 3 epochs, × 2 for sequential unrolling. Budget **12–25 A100-h, about $21–45**.

**Stage 3, tuning the night** (simulated living): sequences of Seamless sessions with compressed nights. A grid over the chain constants, the rehearsal ratio and the dream share, scored by the GEM and De Lange metrics (§9). About 12 configurations × 1.5 A100-h: **about $32**.

### Cost

| | Cost |
|---|---|
| **One full run** | about $330–700, of which training compute is about $70–100. The rest is extraction |
| **Sweep** | 16 stage-1 configurations at 1 epoch (about $45), 6 stage-2 (about $130), 6 stage-3 (about $16): about $190, or about $400 with 2× headroom |
| **All-in, before the first live session** | about **$700–1,100** |

GPU type: A100 80 GB, or an RTX 4090 for stages B and 3.

---

## 8. Inference spec (M1 Pro, 16 GB)

**Parameters:** about 80 M at inference (substrate, encoders, heads, nuclei, receptors, the causal posterior, g_self†, g_voice†). **About 160 MB at fp16.**

**Per tick (10 Hz), both seats:**

| Item | Cost |
|---|---|
| Forward | about 0.26 GFLOP |
| Delta-rule updates | about 1.5 MFLOP |
| Online eligibility (one-tick backward to the adapters) | about 0.5 GFLOP |
| Receptor transduction for about 32,000 sites × 12 chemicals | about 0.8 MFLOP |
| **Total** | **about 0.8 GFLOP per tick, about 8 GFLOP/s** |

**Partner inversion, at 1 Hz:**
- 2 gradient steps over 30 ticks of the partner seat: about 10 GFLOP;
- the as-if rollout: 20 ticks, about 2.6 GFLOP;
- in a lower-priority thread.

**Memory:**

| Item | Size |
|---|---|
| Weights | 160 MB |
| Recurrent state (both seats) | about 4 MB |
| Adapters, eligibility traces and chain | about 40 MB |
| Receptor affinities | about 2 MB |
| Episodic store | about 80 MB |
| Rehearsal set (on disk, loaded at night) | about 5 GB |
| **Runtime peak, estimated** | **0.6–1.0 GB, within the 3 GB budget** |

**Time per tick (estimate):** 6–20 ms under MLX with mx.compile.
- It is dominated by kernel dispatch (about 1,000 small kernels per tick before fusion), not by FLOPs or bandwidth. The weights are read about 3 times per tick, about 0.5 GB, i.e. 2.5 ms at 200 GB/s.
- Under the 100-ms budget. At 30 Hz it would be tight, which is why the core runs at 10 Hz with a 20-ms timing sub-grid.
- If it is too slow, two fallbacks: eligibility every second tick, and partner inversion at 0.5 Hz.

**The night** (2 h of conversation is about 72,000 ticks):
- replay × 3 passes with backward: about 3 × 72k × 0.8 GFLOP × 3, about 0.5 PFLOP;
- dreams: about 1 h simulated;
- rehearsal: about 100k ticks.

Estimate: 20–60 min on the M1 Pro GPU.

**To be measured on the Mac:**
- ms per tick, p50 and p95, with the whole stack running (Kyutai STT, Kokoro and the renderer contend for the GPU);
- the peak memory of the whole stack (≤ 12 GB);
- fp16 drift of the fast weights and adapters over a 2-h session, against fp32;
- the night's duration and its effect on the morning's first-tick latency;
- the partner inversion's convergence, i.e. the posterior's agreement with 2-step refinement;
- the motor-babbling inverse's error on the current avatar (the readable range).

---

## 9. Evaluation (kept as information for after the choice)

### Published protocols, as published

- **Full-Duplex-Bench v1 and v1.5**, run through the whole cascaded stack:
  - pause handling: TOR, synthetic and Candor;
  - backchannel: TOR, Freq and JSD (200-ms windows against ICC listeners);
  - smooth turn-taking: TOR and latency;
  - user interruption: TOR, GPT-4o score and latency;
  - v1.5's overlap scenarios: respond, resume, stop and response latency.

  **Used as the floor:** no worse than published cascaded and duplex systems on timing and listener responses.
- **The VAP evaluation protocol:** shift/hold balanced accuracy, short/long, shift prediction and backchannel prediction, by the published definitions. On the published test data where its licence allows, and on held-out Seamless with the same definitions (stated as non-published data).
- **Continual learning:**
  - **GEM** ACC, BWT and FWT on the matrix R_{i,j}: the score on person-session j after living through session i. The score is the negative per-tick NLL of held-out next-session features, in bits saved. **The FWT baseline is the frozen Seamless model** (a stated deviation from GEM's random baseline).
  - **De Lange's continual evaluation:** min-ACC, WC-ACC, WF¹⁰, WF¹⁰⁰ and WP, evaluated every simulated night and every 10 online minutes.
  - **CLEAR's next-period score** as the headline "lived" number.
  - Several session orders.

### Long-horizon tests from Seamless sessions in sequence

**The sequences:**
- the 195 V00 repeat pairs (up to 12 sessions);
- V02 people with 120 min or more;
- concatenated strangers (one agent "meeting" 20 people in sequence, then revisiting the first ones).

**The setup:** compressed nights; the agent sits in the self seat as a listener, against recorded partners.

**The probes:**

| Probe | What it tests | Pass |
|---|---|---|
| Planted change | a partner's baseline shifts mid-sequence | tracking (WP) without loss on others (WF) |
| Revisit | prediction of person 1 after 19 others | no worse than right after meeting them (BWT ≥ −ε), because of the person adapters |
| Receptor rebound | after 10 simulated days with one warm partner, then 3 without | below-baseline processing (a shift in 𝒢-distance) decaying with τ_R; absent with C7 lesioned |
| Satiation | sated against deprived agent on the same recorded partner | the need-path contribution is exactly 0 when sated (S1); accepted intake rate ≤ λ (S3) |
| Echo | a recorded partner who returns the agent's own smiles, against one who smiles at its words | the echo discount cuts only the first |

### M6 harness

The n_t slot takes [r_t (72), PCA-64 of ŝ_t], run in the factual mode on held-out people.

### Tests specific to this design

- §2.5 (a)–(f).
- **Ablations, each with its prediction written before the run:**

| Ablation | Predicted change |
|---|---|
| K = 1 global scalar | Flavell pleiotropy survives; region count falls to about 2; the learning-signature test (c) fails |
| S = 1 (no topography) | regionally mixed modes vanish: the face and voice gains become perfectly correlated across regions |
| Remove the plasticity receptors (Π ≡ 1) | BWT worsens; the learning signature disappears |
| Remove the decay receptors | dwell times shrink toward the stimulus duration (persistence fails) |
| Remove the partition gates | interference rises (the overlap term) |
| Remove contagion (C = 0) | mode coupling between the agent and a recorded partner falls to the surrogate level (the partner-swap and time-shift surrogates of sketch-neuromodulation T2) |
| Remove the mode channel | intake from polite or elicited smiles rises in the echo test |

---

## 10. What the design cannot express, and what is open

### Cannot express

1. **Independent emotions in many places at once beyond the topography.** Twelve chemicals × 3 sites set the ceiling of how many independent "how" dimensions coexist. Two conflicting feelings that need different settings of the *same* sites cannot be held at once. They become an oscillation or a compromise.
2. **Object-specific emotional content in the chemistry.** Jealousy about X and jealousy about Y share a region. What differs lives in the substrate's content, which is large but not structured for inspection.
3. **His needs.** The partner seat has no interoceptive body. The agent infers his mode, not his deficits.
4. **Words through the body.** Words and the acoustic texture are read as data. A partner whose warmth is mostly verbal feeds the bond only via the learned mode channel, so weakly in the first weeks.
5. **Faces beyond the avatar's readable range.** Today that is a mouth-smile read, plus blink, pucker and jaw (build/face-avatar.md). Brow and eye-widening signals of his are not read through the body until the face work widens the range. Stage B and the inversion are then re-run.
6. **Instrumental skill learned from needs.** The nuclei learn only *which mode to enter*. A specific act that helps (asking a particular kind of question) is learned only through the population substrate and through the shared adapter's imitation of him, not from relief.
7. **Bond fed by sources that are not him.** Replays, a television or video call in view, and a third person in the room are all present and warm. There is no contingency test on whom the warmth is for. The echo discount also misses delayed (> 1.5 s) or cross-form echoes, such as returning his laugh with a smile.
8. **A bodily physiology.** There is no heart, breath or temperature. The interoceptive body is five need variables plus their forecasts. Arousal is a speed of reconfiguration, not a pulse.
9. **Third parties and absent people,** except through Claude's words and the episodic store.

### Open (stated, and the design goes on)

1. **Whether the bottleneck finds affective modes or only pacing and conversation-phase modes.** The §2.3 argument predicts global, slow, processing-level factors. Turn-taking phase (who speaks) is also global and slow-ish. It may have to be **conditioned out**: feed voice activity to the nuclei prior as a known cause, so the latent does not spend rate on it. Untried.
2. **Posterior collapse against identity leakage** in the release latent. Free bits and the per-person code e are the planned counter. Their balance is untested.
3. **The meta-learning horizon gap.** Stage 2 sees at most about 12 sessions per pair, over hours. Weeks to months of living are extrapolation. The night (stage 3) is tuned on compressed time.
4. **The receptor-adaptation constants** (τ_R, κ_R, μ*). Seamless cannot inform them; they are innate guesses. Too strong, and every warm evening is followed by a gloomy morning. Too weak, and nothing is missed.
5. **Dyadic dreaming's effect.** Dreams of the partner seat are generated by the agent's own model of him, so dream-trained nuclei can learn modes that work on the model but not on him. Live relief corrects this, slowly. The dream share is a tuned constant.
6. **The mode channel's bootstrap.** ℛ^A is fitted to the agent's own relief episodes, which on day 1 come only from the innate forms. If the forms are poor on this avatar (item 5 above), ℛ^A starts from few episodes. n₀ in w₅ sets how fast it takes over. Unknown.
7. **The cost of the as-if rollout and the inversion on the M1** under full contention. If it is too slow: drop the as-if rollout to 0.2 Hz, and contagion then runs on r̂^P alone.
8. **The innate coupling of bond deficit to social attention** (the only non-zero bond coupling on day 1). It is an innate orienting form. Whether it is needed at all, or whether living alone discovers it, is open.
9. **Kokoro's prosody control:** whether F0 shift and range applied after synthesis sound natural enough to carry the mode, or whether a prosody-conditioned TTS is needed.
10. **How the rollback threshold** (§5.4, item 6) interacts with genuine change in the relationship. A real, lasting shift in how the agent knows him could look like forgetting on an old probe set. The probe set has to be refreshed with lived days; the rule for that is open.
11. **The claim that S4 tracks affiliation rather than elicited expression** holds only to the extent the echo discount and the mode channel work. It is a [living] test, not a theorem.
12. **Whether 12 nuclei is right.** It is set innately. ARD-style shrinkage on the receptor affinities will report how many are used. If far fewer, K is cut; if all saturate, it is raised.

**Built from** (sources, not a novelty judgement): backpropamine and differentiable plasticity (Miconi), ANML (Beaulieu), Marder's partition and brakes, Eldar's momentum, Piray & Daw, NM-RNN (Costacurta, via sketch-neuromodulation.md), gated DeltaNet, Benna–Fusi, Keramati and Laurençon, Liu…Dulac, Kilner–Friston–Frith and Rychlowska, Calhoun and Flavell, and the IS-9 carried constraints.
