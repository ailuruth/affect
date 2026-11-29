# Sketch: modulator-space reading (the other person read as a setting of one's own chemistry)

Status: **sketch** (2026-11-29), neuromodulation lens. Not critiqued. Read for it, in the original: Costacurta, Bhandarkar, Zoltowski & Linderman 2024 (NM-RNN, NeurIPS; PMC11291173, §3, §3.1–3.2, App. A, §7); Ostrow et al. 2023 (DSA, arXiv 2306.10168v3, §2.2, §6, §8–10); Rabinowitz et al. 2018 (ToMnet, arXiv 1802.07740, §2.1–2.2). Inspiration only, read only as abstract and press text: Nair et al. 2023 and Mountoufaris et al. 2024 (Cell; a hypothalamic line attractor with a time constant above 50 s that needs oxytocin and vasopressin receptor signalling). Repository notes used: ostrow-2023, bollt-2018, kuppens-2010, will-2017, rutledge-2014, hendel-2023, sinha-2025.

---

## 1. Plain-language intuition

In a brain, a few chemicals released by small groups of neurons in the hypothalamus and brainstem, which watch the body, put the same wiring into different working modes. The circuit gets faster or slower, more or less reactive, more or less persistent. In this view a mood is a mode of the whole circuit, not a pattern of activity in it. The sketch makes that the agent's central state. A few broadcast **modulators** set only the *time constants, rhythms and response gains* of one fixed, learned circuit, and that circuit produces the agent's face, voice timing, laughs, turn-taking and the way Claude is consulted. Restricting the modulators to those quantities has a consequence that is the point of the sketch. Time constants, rhythms and response gains are exactly the properties of another person's behaviour that stay the same however his channels are coded. So the agent can ask of him: "what would *my* modulators have to be for *my* circuit to respond to this conversation the way he does?" It answers without ever lining up his smile with its own smile. It then feels him by running its own body model at that setting. Copying is not capped on this route; it cannot be expressed on it at all.

## 2. The exact object

### 2.1 Spaces and clocks
- Streams at 10 Hz, modulators at 2 Hz. Laugh channels are pooled to 10 Hz.
- **Events** e_t ∈ ℝ^{d_e}, d_e = 32. These are T-typed only (build core §2.2): his words and the agent's own words through the frozen population reader and Λ, turn events with time since, the agent's own act onsets, and the agent's own drive changes Δ𝒟.
- **His streams** Y_t ∈ ℝ^{d}, d ≈ 23 (17 AUs, head pose 3, gaze 2, laugh 1). Whitened by his own session covariance.
- **Modulators** m ∈ [−1, 1]^K, K = 6. These are the agent's state. No name or meaning is assigned; meaning is what each one does to the circuit.

### 2.2 The modulated circuit F_m (the agent's own body-in-action)
n = 48 modes in a fixed learned basis (24 complex pairs), z_t ∈ ℂ^{24}:

  z_{i,t+1} = λ_i(m_t) z_{i,t} + β_i(m_t) (B e_t)_i,  y^F_t = C Re(z_t), and the turn-readiness hazard h_t = σ(c_hᵀ Re z_t).

The modulators act only through **receptor profiles** (dose-response on magnitudes):

  λ_i(m) = exp(−Δt/τ_i(m) + iω_i(m)), τ_i(m) = τ_i⁰ e^{ρ_iᵀm}, ω_i(m) = ω_i⁰ e^{η_iᵀm}, β_i(m) = β_i⁰ e^{γ_iᵀm} > 0.

B, C, c_h and the signs inside them are fixed after the offline fit. **No modulator can rotate a direction or flip a sign** (type rule M). Sign flips per expression stay where the build core has them: in the T-driven appraisal and the learned sign prior. y^F enters the output assembly as one more own-display driver, inside every cap. It never touches the fast echo G_k, the gate g or g_o.

### 2.3 Release dynamics of the agent's own modulators (the "nuclei")

  τ_m ṁ = −Γ(b) ⊙ (m − m₀) + W_b u(b) + W_e ē_t + κ ⊙ (m̂_his,t − μ_his,t).

- Γ(b) ⪰ 0 is a leak set by the agent's own body. Where a Γ_k is small, m_k is an approximate line attractor that integrates and holds for minutes (the Mountoufaris picture: persistence from a slow chemical, not from fine-tuned synapses).
- u(b) holds the drive deficits and drive changes of the innate body (interoception).
- ē is a 20-s pooled event summary (T).
- The last term is **contagion of mode**, with innate κ_k ∈ [0, 0.5] (contraction). It is driven by his deviation from his own usual mode: μ_his is a running mean with forgetting at about 5 min (Will 2017; Rutledge 2014: prediction errors against a per-partner expectation).

### 2.4 The reader: inverting one's own circuit through invariants
For a 60-s window, compute the statistic S(Y, E), **invariant under Y ↦ PY for every invertible P** (his channels recoded, mixed, permuted or sign-flipped):
1. **Poles:** the eigenvalues {μ_j} of a rank-8 DMD/HAVOK operator fitted to the delay-embedded Y (DSA §2.2). They are similarity-invariant, so GL-invariant.
2. **Event responses:** the canonical correlations ρ_j(L) between the event history E_{t−L} and Y_t at lags L = 0.2–6 s, and the lag at which each peaks (latency). Canonical correlations are invariant under invertible maps on either side.
3. **Variability:** log det Σ_innov,window − log det Σ_innov,session. Both factors transform by det P², so the difference is invariant.

The reading is the indirect-inference inverse of the agent's own circuit:

  m̂_his = argmin_m D( S(Y, E), S(F_m ⊳ E) ) + ε‖m − m₀‖²,

where F_m ⊳ E is the agent's own circuit run at m on *the same events*, and D is the 2-Wasserstein distance on poles (DSA Thm 2) plus squared distances on ρ(L), latencies and variability. Solved by 20 Gauss–Newton steps, warm-started.
- **No parameters are learned for reading.** The reader is the agent's own circuit.
- If his streams fall below a variability floor (a neutral face, or the shadow run), m̂ = μ_his and the contagion term is 0.

### 2.5 Felt state (the insular part)
φ(m) ∈ ℝ^{|b|} is the agent's own body model's prediction of its drive trajectory over the next 2 min if its circuit stays at m on the present events. It is learned by living, from the agent's own drive changes in each mode.
- **Feeling him** is φ(m̂_his): what the agent's body would go through in his mode.
- It enters only the agent's own care load (a body variable). It never enters draft scoring (L5), any gate or any gain.

### 2.6 Objective and learning
- **Offline, on Seamless (person-disjoint train split).** Each recorded person p in each 60-s window w gets a latent m_{p,w}. Fit {τ⁰, ω⁰, β⁰, ρ, η, γ, B, C, c_h} to predict that person's own streams and turn onsets from E. This is one fixed circuit for everyone, with modes varying per window. Add a rank penalty that keeps ∂S/∂m full rank, so that the inverse is locally identifiable. The same fit gives W_e and κ's within-bound value from the dyads: listener m_{w+1} regressed on listener m_w, the speaker's m̂_w − μ and ē. **No labels anywhere.**
- **Living.** W_b (which modes the body releases under which needs) is learned by J's own path-specific gradient: modes are chosen because they regulate the agent's own body (allostasis). φ is learned the same way. Nothing is fitted on his face. μ_his is a per-person calibration (rule 6, latched F statistic).
- **Objective:** the build core's J = E∫[𝒟(b) + 𝒟_p] dt, with the circuit fit as a self-prediction constraint, as the build core treats its readers.

## 3. The one capability, and why existing methods cannot have it

**Capability C.** From 60 s of a held-out person's face, head, gaze and laugh streams plus the shared transcript events, the engine places him at a point of *its own* state space, in the coordinates in which that state drives its own body. It does so with no paired self–other data and no reading parameters. The placement has three properties:
- **(a)** It is exactly invariant under every invertible linear recoding of his channels. So for every parameter value, nothing on the route his face → state → agent's output can track any of his channel levels or deviations (same-channel copying is not in the function class).
- **(b)** It is locally identifiable (unique up to the circuit's own degenerate directions, which are known from ∂S/∂m).
- **(c)** It is self-consistent: reading the agent's own output at modulator m returns m.

**Argument for (a).** S(PY, E) = S(Y, E) term by term (§2.4), so m̂, the contagion term and everything downstream are functions of S only. Take P that swaps his channels j and k. Then the route's contribution to the agent's channel j is the same for Y and PY, while his channel-j deviation is not. Hence no function of the class equals his channel j's deviation on both, for any parameters. ∎ The fast echo stays the only same-channel route. It is given and capped.

**Why the closest methods structurally cannot:**
- **Correspondence readers.** These are Koopman intertwiners (Bollt 2018), dynamics cycle-consistency (Zhang 2021), Hebbian or ASL mirrors, the reverse-appraisal design, TCN and XIRL. They build a map h from his coordinates to the agent's. The identity is in the class and is the learned solution wherever the data contain mimicry. Without pins, the per-mode gain and sign are not identified (repository correspondence synthesis). A map that distinguishes his channels violates (a) by definition.
- **Learned other-embeddings.** ToMnet (§2.2: e_char = Σ_j f_θ(τ_j), a learned latent trained end-to-end on population prediction), DialogueRNN's listener state, and the build core's Π̃ + H_id. Their latent is not in the agent's own body coordinates, so feeling it needs a further learned decoder. That decoder has no training signal without paired data, and their function class includes copy features. Restricting their inputs to S would give (a) but not (b)–(c): their latent has no relation to the agent's own circuit.
- **DSA** (Ostrow §2.2, eq. 5: min over C ∈ O(n) of ‖A_x − C A_y C⁻¹‖) returns a scalar dissimilarity, not a location in a parameter space or an inverse.
- **NM-RNN** (Costacurta §3, eq. 4: W_x(z) = Σ_k s_k(z) ℓ_k r_kᵀ; §3.1, eq. 5: in the symmetric orthonormal case, s_k sets mode decay rates) modulates its *own* dynamics exactly as §2.2 does. It has no reading of another agent (their §7 lists neither).

Structurally: (a) forces a reader to discard channel identity, so it returns dynamic invariants. Those can be *felt* only if the agent's own state is parametrised by the same invariants (type rule M). A generic latent-state engine has no coordinates in which its state *is* a set of invariants.

## 4. Closest prior work and the honest reduction

- **Own circuit = NM-RNN in its linearised modal case** (Costacurta §3.1–3.2), with complex modes, input-gain modulation and an exogenous modulator drive. App. A shows that this case reduces to a semilinear LSTM whose forget gate is the modulator. Not new.
- **Reader = indirect inference (simulated method of moments, or ABC with summary statistics) on one's own simulator.** This is the simulation-theory form of Bayesian theory of mind (Baker et al., cited in ToMnet §2.1 as the costly alternative). The summary statistics are Koopman-spectral invariants (DSA §8–10: conjugate systems share eigenspectra) plus canonical correlations. Not new.
- **Release dynamics** are a leaky integrator with a body-set leak, Doya-style metaparameter control, and a prediction-error input against a per-partner mean (Rutledge, Will). Not new.

**What survives, as I judge it.** No new computation. What remains is a design theorem joining three existing parts:
- restrict the modulators to conjugacy invariants;
- read the other by indirect inference through those same invariants;
- obtain, together, a correspondence-free reading in the agent's own body coordinates, with no learned reading parameters, self-consistency, and copy excluded from the route's function class for every parameter value.

I did not find (a)–(c) combined in any source read, but every ingredient is standard. A critic could fairly call (a) a feature restriction, which is Q9's "new key space". **Verdict: recombination, with one checkable structural property (C) that may be worth keeping as a component.**

## 5. Face, voice, Claude, reading him, little data

- **Face and voice.** y^F (the agent's own T-driven displays, at its current time constants and gains) joins the own-display drivers under every cap. Voice timing (reply latency, speaking rate, pause lengths) comes from h and the slow modes. At a low-gain, long-τ mode the agent replies later, slower and with smaller displays; at a reactive mode the reverse. Face, voice and words change together because they share m (known failure 7).
- **Claude** (never sees m). Modulators set only *process* parameters of the existing coupling:
  - the number of drafts and the selection temperature;
  - the retention horizon H(m), meaning how many of the agent's own past replies stay in the rebuilt transcript (a self-conditioning integrator; Sinha 2025);
  - the number and length of retrieved snippets;
  - when the reply is sent.

  Each profile is fitted offline so that selected replies' length and latency statistics match recorded people in mode m. Drafts are scored only by the agent's own predicted body change (L5).
- **Reading him.** Through m̂_his (mode) and φ(m̂_his) (felt load), plus the build core's Π̃ for the knowing side. Valence from his face stays on the knowing side; the mode route is valence-blind by construction.
- **Little data.** Structure is fitted once on about 20,000 strangers. Per person: his S baseline and μ_his (minutes). By living: W_b and φ, from the agent's own body. Emotion as structure: the region of M visited, each point with its circuit configuration and felt consequence φ(m); categories are clusters in (m, φ(m)), named only through P_name.

## 6. Test on held-out Seamless (person-disjoint; predictions sealed before running)

- **T0, sanity (by construction, not evidence).** Recode a held-out speaker's channels with random invertible P (including a smile↔brow-lowerer swap and a sign flip). m̂ must not change beyond tolerance 1e−6. A channel-level reader of equal size (a GRU trained to predict listener mode from speaker channels) must change.
- **T1, self-consistency and dimensionality (internal state).** Steer the engine's own m along each m_k from −1 to 1 in the listener seat, on held-out speakers' events.
  - Predictions:
    - (i) AUs, laughs, head, turn latency and the hazard move together and monotonically along each receptor profile;
    - (ii) the reader applied to the engine's own output recovers m (median error < 0.1 per axis);
    - (iii) the participation ratio of m̂ across held-out human windows is ≥ 2.
  - Fail if (ii) is not met, or if a K = 1 model loses < 5 % of the K = 6 model's held-out likelihood. The latter would make the state a single dial.
- **T2, the gate G0: does mode couple between people?** On held-out dyads, read m̂ for both people every 60 s.
  - Prediction: the listener's m̂_{w+1} − μ is predicted by the speaker's m̂_w − μ beyond the listener's own m̂_w and ē, with partial r ≥ 0.10 and above the 95th percentile of partner-swap surrogates (speakers from other dyads at the same session minute) and time-shift surrogates (±3 windows).
  - Fail: at or below the surrogates. Contagion of mode then has no human basis and κ is set to 0; the reading remains only for the felt state.
- **T3, lesion and copy audit with the engine in the listener seat.** Coupling of the engine's m to the real listener's m̂, beyond the same surrogates.
  - Predictions:
    - κ = 0 reduces it to the T-only level;
    - permuting the speaker's channels leaves it exactly unchanged, while the GRU baseline's coupling drops (copy-based coupling exposed);
    - the same-channel specificity of the mode route's partner-caused output (slope on his counterpart minus slope on a permuted channel with the same time course) is 0 within the error;
    - holding his face neutral removes the mode route entirely and leaves the T route.
  - Fail: the engine's coupling is not above the surrogates with κ > 0.

## 7. Weak points, copy routes and rule checks

1. **The route is valence-blind.** By (a) it cannot tell his smile from his frown with the same dynamics. A silent sad face reaches m only as slowness, low reactivity and inertia (Kuppens 2010: inertia tracks low mood). That may be too little. G0 decides.
2. **Tempo convergence is a real route.** His latencies and response speed → m̂ → the agent's reply latency and speaking rate (RT is a counterpart channel). This breaks the spirit of build-core claim T1 ("tempo does not reach the face"): tempo reaches *timing* through m. It is F-derived, and m̂ = μ in the shadow, so the ledger sees it and the per-channel bound applies. It must be counted as a route, not assumed away.
3. **Common-cause copies.** m sets the gains of T-driven displays. He smiles at a joke, and the agent's mode-scaled own smile at the same joke correlates with his. The invariance rules out *tracking his channel*, not correlation through shared events. The ledger is still required.
4. **Mode copying as an attractor.** If he also converges on the agent's mode, the joint mode converges, with loop gain κ_agent κ_his. κ_k ≤ 0.5 is innate, so this is contracting on the agent's side, but κ is one quantity per modulator. Each modulator, for example a reactivity gain, scales all of the agent's own displays together: a whole-face *expressiveness* dial, not a flat-to-copy dial. D78 critics should check this.
5. **Degeneracy.** Marder's lesson: many m give the same spectrum. If ∂S/∂m is rank-deficient on real data, m̂ is a set, and (b) holds only on the identified sub-space.
6. **Noise.** About 600 samples and 10 turn events per 60-s window give noisy poles and canonical correlations.
7. **Pass 14 and L3.** m sets gains (on y^F, not on the echo or the gates) and integrates a reading of him within a session. That is a within-session record setting gains. The defence is that by (a) it cannot hold any of his channel levels, so it is not a held copy. Still, pass 14's wording is broken unless the ledger counts the route.
8. **L4.** μ_his is written from his streams (a fixed rate, not a face-read weight). The mode-coupling fit uses speakers' faces offline (frozen, population). Both need a ruling.
9. **D70/Q30.** Head pose and gaze are in the sketch brief's data list but excluded by D70 in the build core. Without them, S uses 17 AUs and laughs only.
10. **No hand rules.** The receptor *form* (magnitudes only, saturating) and the bound κ ≤ 0.5 are innate body physiology and ceilings. The profiles, release map and Claude process mapping are fitted. The Claude mapping is a calibration that could drift into a behaviour rule if any setting were chosen by hand; it must be fitted or removed.
11. **Claude influence is still selection and composition** (Hendel 2023).
