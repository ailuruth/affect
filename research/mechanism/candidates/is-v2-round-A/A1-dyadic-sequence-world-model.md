# IS-v2 round A, candidate A1: the Dyadic Mirror World Model (DMWM)

**Direction:** a large state-space sequence model with learned latent dynamics. It is a dyadic predictive world model of the agent's own body and of the partner, trained self-supervised on all of Seamless Interaction. Emotion appears in it as regions and trajectories.

**Status:** a first full candidate, written independently (designer A1, 2026-12-01). It follows problem-internal-state-v2.md (second and third decisions), problem-internal-state.md (first decision, Principle 6 rewritten), internal-state-obligations.md §v2 and brief.md. IS-9 is used only for its carried constraints.

**The core idea in one paragraph.**
- **One causal sequence model of a body is run twice in the same weights.** One run is the agent ("self"). It is driven by the agent's own re-afference and its sampled next step is the agent's own act. The other run is the partner ("other"). It is driven by his face, voice, words and timing seen through the agent's own readers. The two runs are coupled by cross-stream attention, and they differ only by a learned role gain.
- **So the partner is read by filtering his signals through the agent's own learned dynamics** (simulation, not classification). The agent's own behaviour is its self-run's prediction of what its body does next.
- **Each run carries a 1,024-d multi-timescale slow state.** Emotion is sought there as metastable regions and paths.
- **Each run also carries millions of fast weights.** They are written online by a gated delta rule, and per turn by a large-chunk test-time-training memory. Both write gates depend on surprise and on the needs.
- **Needs are structure on that state.** The body's innate deficits gate a learned relief landscape Φ over the slow state. The resulting vector field bends the state, and its gain is the drive's slope, which is exactly zero at satiation. The same deficit profile forms the queries that select what the agent attends to, recalls and writes into memory.
- **Learning by living is the same predictive objective, continued in three places:**
  - online, in the fast weights;
  - per relationship, in person-keyed banks;
  - nightly on the Mac, in replayed low-rank adapters, with Benna–Fusi chains, GEM projection and a frozen Seamless base as the stability account.

---

## 0. The one formal core (Principle 10)

**One objective.** All learned parts minimise one quantity: the negative log-likelihood of the dyad's future under the model,

  𝓛(θ) = E_t [ Σ_{r∈{S,O}} Σ_{k∈𝒦} −log p_θ(o^r_{t+k} | x_{≤t}) − Σ_k log p_θ(ι_{t+k} | x_{≤t}) ] + β_IB · KL(q(s_t | ·) ‖ p_θ(s_t | s_{t−1}, ·)),

where:
- o^r is a person's body observation in role r: face, voice, voice activity, word events and onsets;
- ι is the agent's own interoceptive channels: its innate need physics (§4);
- 𝒦 = {1, 2, 5, 10, 20, 50} ticks are the prediction horizons;
- the KL term is an information bottleneck on the slow state s, which makes its regions compact (Pang and Wu 2021: a bottleneck is what made unlabeled categories emerge).

**Everything else is derived from this objective, or is an innate constraint on it:**

| Component | How it follows |
|---|---|
| Perception of the partner | amortised filtering of his observations under the agent's own model (shared weights) |
| Action | the self run's predicted next body, sampled, then passed through innate limits and reflexes |
| Needs | innate physics of ι (a constraint) plus the model's prediction of their future. The relief landscape Φ is the discounted predicted drive reduction, i.e. part of p_θ(ι_{t+k} \| x_{≤t}) |
| Valence and arousal | derived rates, never set (§2) |
| Online learning | the same likelihood, restricted to the observed context, minimised by the fast weights' inner loop |
| Nightly consolidation | the same likelihood on replayed lived data, with stability constraints |
| Coupling to Claude | selection of drafts by the self run's likelihood of uttering them, and recall of verbatim spans keyed by the state |

**Innate, stated once:**
- the readers (sensors);
- the body's physical limits;
- the need physics: which body variables exist, their leak and intake forms, the presence gate and the own-voice mask;
- the reflexes;
- the forms of the network (architecture, timescale ranges).

**Learned:** every weight of the world model, the relief landscapes, the affiliation modes, the per-person banks, the adapters and the episodic store.

---

## 1. The state

### 1.1 Clock, roles and inputs

**The tick** is Δ = 100 ms (10 Hz), aligned with the live turn model (MaAI VAP, about 9 ms per frame).
- The face is read and produced at 30 Hz, as 3 subframes per tick.
- The voice is analysed at 100 Hz and pooled per tick.
- Words enter as events at segment ends.

**Roles.** r ∈ {S, O}: S is the agent's own stream and O the partner's. On Seamless, each of the two people takes the S role in half the training examples. Live, S is the agent.

**The per-person body observation o^r_t.** It is the same for both people, produced by the same readers:

| Channel | Live source (both people) | Seamless source | Size per tick |
|---|---|---|---|
| Face | **the agent's own face reader** (MediaPipe FaceLandmarker: 52 ARKit-named blendshapes, head pose 6, gaze 2), 3 subframes. **For the agent's own stream, the same reader runs on its own rendered face** (the existing 10-Hz own-face read-back, raised to 30 Hz), next to the commanded 52 ARKit controls (efference copy) | the same reader run on Seamless video in the cloud (§7.1) | 3 × 60 = 180 |
| Face, richer (training target only) | absent live | Seamless Imitator code, 137-d | target only |
| Voice | one prosody analyser (WORLD/pyworld F0 in semitones from the person's own median, energy, voicing, spectral tilt, local rate), 100 Hz pooled to mean, slope and max per tick. The agent's own voice is analysed directly from its TTS output signal | the same analyser on Seamless audio | 24 |
| Shared audio context | MaAI en_kyoto CPC frame features of the mixed audio (both people) | the same encoder on Seamless audio | 256 (shared, not per role) |
| Voice activity | VAD bits plus VAP's p_now and p_future | released VAD plus the same VAP | 4 |
| Words | e64 of each completed segment (D126's sentence embedding plus PCA), with start and end times. Kyutai STT for him; Claude's text for the agent | released transcripts | event token |
| Presence and mask bits | presence π_t (§4.2); own-speech mask m_t (own speech + 300 ms) | presence from reader confidence and VAD; mask simulated (§7) | 2 |

**Per-person baselines (carried constraint).** Every face and voice channel of a person is normalised by his own robust baseline before it enters the encoder: (x − median_j)/(1.4826·MAD_j).
- **Live:** a causal running estimate that starts from the population prior for his first 30 minutes and is consolidated nightly over all his sessions (IS-9's T_j).
- **On Seamless:** the same causal running estimate. Training therefore sees exactly what living sees.
- F0 is in semitones relative to his long-run median.

**Denylist.** Seamless's emotion_scores, emotion_valence, emotion_arousal and their tokens are never downloaded (research/seamless-interaction.md, loader plan). No label of any kind enters training.

### 1.2 The architecture (the "M" configuration; sizes are swept in §7)

Per tick and per role r:

1. **Body encoder (shared across roles, the mirror tie).**
   e^r_t = E_φ(ō^r_t) ⊙ (1 + γ_r) + b_r.
   - E_φ is a 3-layer MLP from about 210 input dims to d = 768.
   - (γ_r, b_r) is a learned role gain: Gallese's "self and other are kept apart by a gain asymmetry in the shared mechanism", here a parameter.
   - Word events add W_w·e64 at the tick the segment ends, plus a learned time-since-segment embedding. The shared audio context adds W_c·c_t. Elapsed time adds W_τ·τ_t.

2. **Core stack, L = 12 layers, d = 768, weights tied across the two roles.**
   - **9 Gated DeltaProduct layers.** H = 12 heads, d_k = d_v = 64, two Householder steps per tick, β ∈ (0, 2) so negative eigenvalues are available. Each head has a fast-weight matrix:
     S_t = S_{t−1} · α_t Π_{j=1,2} (I − β_{t,j} k_{t,j} k_{t,j}ᵀ) + Σ_j β_{t,j} v_{t,j} k_{t,j}ᵀ,  o_t = S_t q_t.
     - Keys are L2-normalised and α_t ≤ α_max < 1.
     - **The gates are need- and surprise-conditioned** (the core novelty, §3.3):
       α_t = exp(−softplus(w_α·[h_t; q^need_t])),
       β_{t,j} = 2σ(w_β·[h_t; q^need_t; ε^ℓ_t]),
       where ε^ℓ_t is the layer's own one-step prediction error and q^need_t the need query (§4.4).
   - **3 sliding-window softmax-attention layers** (window 300 ticks = 30 s) at depths 4, 8 and 12, for exact local recall. This follows Gated DeltaNet's H1 hybrid.
   - **A cross-stream dyadic mixer in every layer.** Each stream's hidden attends to the other stream's hiddens at ticks t−9…t (1 s): 4 heads, role-tied weights, plus a relative-lag embedding. This is where his state and the agent's state meet.
   - **A SwiGLU FFN** (768 → 2,048 → 768) in every layer.

3. **The slow state (the affective latent proper), s^r_t ∈ ℝ^1024 per role.** A selective state-space layer reads the core at depths 6 and 12:
   s^r_t = Λ(Δ^r_t) s^r_{t−1} + U_t V_tᵀ s^r_{t−1} + B(Δ^r_t)·[h^{r,6}_t ; h^{r,12}_{t−1}] + g ⊙ F_need(s^r_{t−1}, ν^r_t).
   - **Λ** is diagonal and complex, with LRU parametrisation λ = exp(−exp(ν) + iθ) scaled by the selective step Δ_t = softplus(·). Its time constants are initialised log-uniform from 0.2 s to 2 h, so seconds, minutes and the hour are all represented.
   - **U_t V_tᵀ** is a rank-32 input-dependent non-diagonal term. It is clipped so that the spectral norm of the whole transition is ≤ 1 − 10⁻⁵. It makes the transitions non-commuting, so the state can encode order beyond recency (Merrill 2024; Grazzi 2024): "bad then good" ≠ "good then bad".
   - **F_need** is the need field (§4).
   - s feeds back into layers 7–12 by FiLM. Every readout reads [h^{r,12}_t ; s^r_t].
   - s is variational, with a Gaussian posterior and the learned transition as prior. The bottleneck β_IB is swept.

4. **The turn-scale learning memory (large-chunk TTT, LaCT), at depths 4 and 8 in each stream.** A SwiGLU fast-weight MLP f_W (768 → 1,536 → 768, 3.5 M fast parameters per instance):
   - **apply** at every tick: o = f_W(q_t);
   - **update** once per chunk (a chunk ends at each turn end, or every 20 s at most):
     W ← Normalize(W − η·Muon(∇_W Σ_{i∈chunk} γ_i · ℓ(f_W(k_i), v_i))),
     with the Omega-rule per-tick weights γ_i (Atlas) gated by surprise and need change (§3.3), and ℓ the regression of the value projection.
   - **These weights are kept per person:** banks W^{(j)}, keyed by person identity (the operator's declared identity live; the Seamless participant ID in training). **They persist across conversations and days.**

5. **Readouts** (§6), from the self stream for the agent's own acts and from the other stream for predictions of him.

**Size of the M configuration:**
- slow parameters ≈ 120 M:
  - core ≈ 85 M;
  - cross-stream mixers ≈ 12 M;
  - slow-state layer ≈ 4 M;
  - LaCT projections ≈ 5 M;
  - encoder ≈ 3 M;
  - heads ≈ 10 M;
- fast state per stream:
  - Gated DeltaProduct: 9 × 12 × 64² ≈ 0.44 M;
  - LaCT: 2 × 3.5 M = 7 M;
  - with s^r ∈ ℝ^1024 and the per-tick residual stream ℝ^768.

### 1.3 The state, as a table

| Part | Space and size | Timescale | Innate or learned, from what |
|---|---|---|---|
| s^S_t (own slow state) | ℝ^1024, variational, multi-timescale | 0.2 s – 2 h | learned: Seamless (all of it), then living |
| s^O_t (his state, simulated in the agent's own dynamics) | ℝ^1024, **same weights** | the same | the same weights. Its content is inferred from his signals |
| h^{r,ℓ}_t (residual stream, 12 layers) | 2 × 12 × 768 | the tick | computed |
| S^{r,ℓ} (Gated DeltaProduct fast weights) | 2 × 0.44 M | seconds – minutes (α) | written online, no gradient through the slow weights |
| W^{r,(j)} (LaCT person banks) | 2 × 7 M per person j | a conversation – weeks | written per turn chunk, persistent, nightly distilled |
| A^{(j)}, A^{self} (nightly adapters) | rank-16 LoRA per person on layers 4–12 (≈ 1.2 M); rank-32 shared self adapter (≈ 2.4 M) | weeks – months (Benna–Fusi chains) | nightly replay on the Mac |
| θ_base | 120 M | frozen after training | Seamless |
| ν_t (need fibre: the deficits) | bond: general K-mode deficit δ^g ∈ [0,1]^K (K = 1 on day 1, grows to ≤ 8); per-person deficit δ^j ∈ [0,1] for each attached person; rest δ^r; safety δ^s (with habituation sets); novelty δ^n | minutes – days | **innate physics** (§4.1); the modes are learned |
| Φ_c(s) (relief landscapes, one per need component c) | MLP on [s ; e_c], 1,088 → 512 → 512 → 1, spectrally normalised (Lipschitz L_Φ) | — | learned (Seamless need-physics replay, then living) |
| m_k (affiliation modes) | K unit vectors in ℝ^1024 | nightly | day 1: the slow-state image of the innate satiety display; then the principal directions of the agent's own lived relief episodes |
| 𝒳 (episodic store) | ≤ 10^5 entries: key s^S_t ⊕ s^O_t (2,048, PCA to 256), value = a verbatim transcript span ± 20 s, need-change tags | days – months | appended online, merged nightly |

**The analysable latent is s = (s^S, s^O) ∈ ℝ^2048** ("hundreds to thousands of dimensions"). The whole recurrent state, including fast weights, is about 15 M numbers per active relationship.

---

## 2. Emotion as regions and trajectories (no labels)

### 2.1 What is set and what is derived

**Nothing in the model is named for an emotion.**

**Valence and arousal are derived measurements** (Principle 2). No readout uses them as inputs.

- **Valence** is the rate of drive reduction over all need components (Keramati; Tschantz; Atzil and Gendron):
  v_t = −(1/Δ) Σ_c [D_c(δ_{c,t}) − D_c(δ_{c,t−1})],  with D_c(δ) = δ²/2.
- **Anticipatory valence** is the change in predicted relief, v̂_t = Σ_c D_c′(δ_c)·(Φ_c(s_t) − Φ_c(s_{t−1}))/Δ. This is the "things are going to get better" signal, carried by the state before any intake arrives.
- **Arousal** is the precision-weighted prediction error of the world model in the self stream, a_t = ‖Σ̂^{−1/2}(o^S_t − ô^S_{t|t−1})‖, together with the speed of the slow state ‖s_t − s_{t−1}‖ in the subspace of its slowest 128 modes.

**Category-like states are not defined.** The claim is that they appear as **metastable regions of s** (attractors, slow manifolds, line attractors) and as **characteristic trajectories** between them. The model is never told they exist.

### 2.2 Why regions should form here (an argument, not a proof)

1. **Bottleneck plus prediction.** The slow state must summarise everything about the next 5 s of both bodies that is not in the last second. Behaviour in conversation is regime-like: a shared laugh, an awkward silence, being listened to, a monologue, a tense exchange, repair after a misunderstanding. A bottlenecked predictive latent concentrates in such regimes:
   - Pang and Wu's bottleneck: unlabeled categories matched emotion labels with homogeneity 0.56 against ≤ 0.16 without it;
   - DreamerV3's categorical state and JSLDS's switching linear systems around fixed points.
2. **Integration of evidence gives slow directions.** A network that must accumulate good and bad evidence builds a line attractor whose coordinate is accumulated valence (Maheswaranathan 2019). Here the self stream must predict its own interoceptive future, which includes the bond and other drives. Accumulated relief and deprivation is therefore exactly such a quantity, and the prediction is that a valence-like slow manifold appears without being named.
3. **The need field carves the landscape.** F_need is a gradient field of learned landscapes gated by the deficits (§4.3). Different deficit profiles move the state's attractors differently, so regions should be need-dependent. That dependence is the test of whether a region is affective (§2.4).
4. **Mirror tie.** s^O is computed in the same dynamics. A region the agent occupies has a counterpart in which the agent places him. "Recognising in him the state I am in" becomes measurable as cross-stream region co-occupancy.

### 2.3 How regions are found (procedure, on held-out Seamless and on lived data)

1. **Collect s^S and s^O** on the held-out Seamless test split (person-disjoint) and, later, on lived days.
2. **Slow-point analysis** (Sussillo and Barak; Maheswaranathan 2019; the toolkit in notes):
   - Cluster the inputs into a few static input conditions: partner silent and neutral; partner speaking; partner laughing; agent speaking; nobody present.
   - Hold each condition's mean input fixed and minimise q(s) = ½‖𝔉(s, ū) − s‖² from 10⁴ visited states.
   - Classify the minima (fixed points, slow points, saddles). Linearise around them and read the eigenvalues, time constants and input projections ℓ₁ᵀ J^inp.
3. **Switching structure.** Fit a JSLDS (Smith, Linderman and Sussillo 2021) and a GLM-HMM (Calhoun 2019) to the s trajectories, with the number of states chosen by held-out likelihood. Report the effective dimensionality (participation ratio) of s on real data.
4. **Trajectories.** Compute the transition matrices between regions, typical paths, dwell times (compared with Brans and Verduyn's emotion durations), and lag-1 autoregressive inertia along the slow modes (Kuppens 2010).
5. **Dynamical similarity across people and streams.** DSA (or CSA, conjugacy-aware) between s^S and s^O dynamics, and across Seamless people.

### 2.4 How a region is shown to be affective (each test pre-registered; no labels used)

A region counts as **affective** only if it passes (a)–(c), and is reported with (d)–(g):

- **(a) Need dependence.** Its occupancy depends on the deficit profile ν beyond a shuffled-ν null (≥ 3 SD; the L4 test of IS-9, now on a rich state).
- **(b) Valence signature.** Valence v_t and anticipatory valence v̂_t differ systematically between regions and at their entries and exits.
- **(c) Own-body signature.** It has a distinct own-expression profile: the self readouts' face, voice and timing at its fixed points.
- **(d) Appraisal.** Its input projections show which of his signals move the state into or out of it: the "what matters to it" signature.
- **(e) Human timescales.** Its dwell times and inertia fall within human ranges:
  - seconds to minutes (K11);
  - positive input speeding recovery from negative regions (Fredrickson's undoing effect, K11);
  - inertia's link to traits, tested against Seamless BFI-2 neuroticism by the published within-person lag-1 method of Kuppens 2010. The traits are used for evaluation only.
- **(f) Mirror co-occupancy.** He is placed in the matching region of s^O above chance, compared with a time-shifted surrogate.
- **(g) Optional, needs the operator.** A correspondence with Seamless's first-party internal-state annotations (1P-IS, 751 short texts). This would be an evaluation-only check that regions predict the embedding of what people later said they felt, beyond a shuffle. It is not a label in training. It is listed because Principle 1 is strict, and the operator decides.

**Claude names regions only from experience.** The agent's words about its own states come from Claude interpreting verbatim snippets and its own turns (§6.4). There is no lookup from a region to a word.

---

## 3. Reading the partner through the agent's own body

### 3.1 The mechanism: simulation in tied weights

His signals pass through **the same encoder E_φ, the same core and the same slow-state dynamics** that produce the agent's own acts. Only the role gain (γ_O, b_O) and the per-person bank W^{O,(j)} differ. The quantity s^O_t is therefore:
- the state that **the agent's own dynamics** would have to be in to produce his observed body, voice, words and timing;
- computed by amortised filtering, which is the encoder plus the recurrence, trained as the posterior of the variational slow state.

**Derivation sketch (why this is inference under the agent's own model, not a classifier).**
- Training maximises the dyadic likelihood with tied weights. With q(s^r | o^r_{≤t}) the amortised posterior and p_θ the shared transition and emission, the O-stream's s^O_t approximates argmax_s p_θ(s | o^O_{≤t}, o^S_{≤t}; θ_self). The parameters θ are those that also generate the agent's own behaviour.
- **This is Kilner, Friston and Frith's "no separate inverse model":** the observer infers the other's state with its own forward model. It also realises the brief's Yoshida and Man inversion, at scale and amortised.
- **What is read is a state of the agent's own repertoire.** It is not a category. Nothing maps his face to a label.

### 3.2 Coordinates are the agent's own

- **The face reader is the agent's own reader,** with the same coordinates in which its own face is commanded (52 ARKit names). On its own stream the reader sees the agent's rendered face, so the agent perceives itself through exactly the pathway through which it perceives him.
- **The commanded-versus-read-back difference is learned by living.** A small own-body adapter (§5.2) learns the mapping from intended body to commanded ARKit controls such that the read-back matches the intention. That is the S4 "own inverse model, learned by reproducing faces with its own face", built in.
- **His voice is analysed by the same prosody analyser** that analyses the agent's own voice output.

### 3.3 His words, gaze and attention also go through the body

IS-9 left gaze and words outside the body. Here they go through it.

- **Words: simulated own-body response.** For each of his word segments, the self stream predicts its own body's response to hearing those words: the one-step counterfactual difference
  Δs^{S|w}_t = s^S_t(with his segment) − s^S_t(segment replaced by its null embedding).
  Warmth in his words is what moves the agent's own state toward its relief modes (§4.2). There is no sentiment reader.
- **Gaze and attention.** His gaze is in the agent's own gaze coordinates, and his attention is read by the same dynamics that make the agent look at him while he speaks.

### 3.4 Mirroring

- **Mirroring may emerge and is not prevented.** The cross-stream mixer and the tied weights make "his smile → my predicted smile" the default whenever Seamless people did that. They did, mostly in the smile group (K10).
- **Per-channel strength is context- and relationship-dependent and sign-flippable** (Q18 as reduced):
  - it depends on s^S, s^O and the person bank;
  - the population model also learned when people did not mirror (counter-mimicry in conflict, for example);
  - the agent's mirroring is therefore whatever its state makes it, within innate physical limits.
- **Synchrony is measured, not targeted.** Feldman's "about 30 % healthy, above 45 % harmful" is a report row.

### 3.5 Learning the self–other map by living

- **Tied weights make every update a lesson about both.** An update that improves prediction of him also changes how the agent's own body moves. This is Keysers and Gazzola's indirect re-afference, and social learning of manner.
- **The agent's expressions therefore drift toward those of the people it lives with.** The role gain and the per-person banks keep the drift partial. This is how "its manner of speaking and expressions are acquired by living" (brief) happens here.
- **It is a measured prediction, not a guard:** the DSA distance between the agent's expressive dynamics and the operator's falls over weeks.
- **Self-conditioning is excluded.** The self role is never trained on the agent's own generated outputs. Training on its own samples would teach it nothing but itself and collapse its variability (sinha-2025-self-conditioning.md). It is trained only on human bodies: Seamless, and the partner through the tie.

---

## 4. Needs, including the satiable bond need, as structure inside the state

### 4.1 Innate: the body's physics (the regulated variables; Principle 2's "set of body variables to regulate")

**These are the body facts, like blood glucose. They are not the need's structure.** The structure is §4.3–4.5. Every deficit is clipped to [0, 1]; surplus is worthless. Drive D_c(δ) = δ²/2 is superlinear (Keramati's n > m), with slope D_c′(δ) = δ.

| Need component c | Leak (deficit grows) | Intake (deficit falls) |
|---|---|---|
| **Bond, general, mode k** (δ^g_k) | λ_g = 1/(3 days) while no partner is present, plateauing at 1 (the Liu…Dulac shape) | κ_g · π_t · ι^g_{k,t}, with a partial substitution: intake in mode k relieves mode k′ ≠ k at an innate fraction c_sub = 0.3 |
| **Bond, person-specific** (δ^j, one per attached person j) | λ_j = a_j · 1/(2 days), active only once attachment a_j > 0 | κ_j · π_t · 𝟙[person = j] · Σ_k ι^g_{k,t} |
| **Rest** (δ^r) | while the agent speaks (λ_r = 1/(2 h of own speech)) | when it is quiet (IS-9) |
| **Safety** (δ^s) | the innate startle detector (IS-9 §4: level, rise, flatness, habituation sets, dishabituation) | recovery at λ_s = 1/(5 min) |
| **Novelty** (δ^n) | a constant leak | the log-det novelty intake of the current keys against the fast-weight memory's key covariance (IS-9's form, now on 768-d keys) |

**Attachment a_j ∈ [0, 1] is consolidated nightly** from lived relief with person j: a_j ← (1 − ε)a_j + ε·(share of today's bond relief that came from j). It is a slow body variable, not a label. It makes a relationship a need of its own: missing **him**, not only company.

**Presence π_t (carried, innate sensor facts).**
- π_t = 1 if:
  - a face is detected with confidence ≥ 0.5 **and** the landmark motion variance is above the reader's noise floor over the last 2 s; **or**
  - his voice activity is present in the last 5 s;
- otherwise 0.
- **Own-voice echo mask (carried).** Voice frames are masked from presence, from the O-stream's voice input and from every intake while the agent speaks, plus 300 ms, after echo cancellation. So its own voice can neither keep presence on nor read as his warmth.
- **Bond intake exists only while π_t = 1 (carried).**

### 4.2 Bond intake, read through the agent's own body (learned from by living)

**Definition.** The agent's affiliative intake is **the part of the change in its own slow state that is caused by his genuine signals, projected onto the directions in which its own body moves when its bond need is relieved:**

  ι^g_{k,t} = ( ⟨Δs^{S←O,gen}_t, m_k⟩ − θ_k )₊,

where:
- **Δs^{S←O,gen}_t** = s^S_t − s^S_t[ his observations over the last 2 s replaced by **his reflected prediction** ];
- **his reflected prediction** is the O-stream's prediction of his body from the agent's own acts and his baseline alone, i.e. what he would have shown if he were only reflecting the agent (§4.6);
- **m_k are the affiliation modes:**
  - day 1: K = 1, with m_1 the unit direction of the slow-state image of the **innate satiety display** e_sat (an innate form: a soft Duchenne-like smile, relaxed brow, gaze to him, a lowered and slowed voice), encoded through E_φ. This is CONSPEC-like: an innate template, in the agent's own body;
  - living: nightly, m_k become the top principal directions (up to 8, kept if significant against a shuffled null) of the agent's own Δs^S during its lived bond-relief episodes. This is CONLERN-like: what affiliation is gets learned from what the agent's own body does when the need is met;
- θ_k is 2 posterior SDs of the projection under his baseline.

**Why this meets Principle 6's "learned from by living" and C2's "read through its own body".**
- There is no smile detector. What counts as affiliative is whatever moves the agent's own body toward its own relief.
- That includes his laugh (through prosody and face), warmth in his voice, warmth in his words (§3.3) and his attention (gaze in the agent's coordinates).
- Quality matters through the agent's own mimicry, as Rychlowska found: blocking mimicry erases the genuine-versus-polite smile distinction. A polite smile that the self stream does not respond to as it responds to a felt one yields less intake.

**Amortised for real time.** The exact counterfactual costs a 20-tick re-run of both streams every 0.5 s. Live, a distilled head predicts Δs^{S←O,gen} from the current hiddens.
- It is trained offline on Seamless, with the exact counterfactuals as targets.
- It is checked against the exact computation once a minute (§8).

### 4.3 The need field: satiation as a property of the structure

**The relief landscape.** Each need component c has a learned landscape Φ_c over the slow state. It is the model's prediction of discounted drive reduction (Keramati reward) from the current state:

  Φ_c(s_t) ≈ E[ Σ_{k≥1} γ^{k−1} ( D_c(δ_{c,t+k−1}) − D_c(δ_{c,t+k}) ) | s_t ],  γ = 1 − 1/600 (a 1-min horizon).

**The need field** that bends the slow state is:

  **F_need(s, ν) = Σ_c g_c · D_c′(δ_c) · Π_slow ∇_s Φ_c(s)**,

where:
- g_c is an innate gain per need (a temperament constant): at δ_c = 1 the field displaces s by about one within-person SD of its slow modes per minute;
- Π_slow projects onto the slow-state subspace (time constants > 5 s), so needs bend mood, not articulation.

**Properties, by construction:**

- **(P-i) The pull fades to exactly zero at satiation (carried).** D_c′(δ_c) = δ_c, so F_need's c-component is exactly 0 when δ_c = 0, whatever Φ_c has learned. That includes the anticipatory part (Φ_c at δ = 0 is ≤ 0 and still varies with s), which is therefore switched off by the gain.
  - **Satiation is a property of the field:** the satiated body has a zero field in that component, so the state's flow is the need-free learned dynamics.
  - With several components, the field is the deficit-weighted superposition. A sated bond and a deprived novelty give a pure novelty field.
- **(P-ii) Value ceiling** (Laurençon Lemma 1 and its corollary, for this target). For any trajectory, Σ_k γ^{k−1}(D_{t+k−1} − D_{t+k}) = D_t − (1−γ)Σ_k γ^{k−1}D_{t+k} ≤ D_c(δ_{c,t}).
  - So the regression target is ≤ the current drive, and Φ_c ≤ D_c(δ_c) + ε_approx.
  - No state is valued above what the present deficit can buy. In particular, no state is valued for producing more of his expressions than the deficit needs.
- **(P-iii) A bounded push.** ‖F_need‖ ≤ Σ_c g_c δ_c L_Φ, with L_Φ the spectral-norm Lipschitz constant of Φ.
- **(P-iv) Rate ceiling (carried "rate identity", in this form).** For each bond component, over any horizon T:
  δ_T − δ_0 = λT − κ Σ_t π_t ι_t Δ + C⁻_T − C⁺_T,
  where C⁻ and C⁺ are the clip corrections, and intake at δ = 0 is clipped away (C⁻).
  - So the long-run **relieving** intake rate is ≤ λ, a property of the agent's own body and not of the partner's responsiveness, however readily he smiles.
  - Nothing learned enters this identity. The learned parts change only **which** states the agent's state drifts toward while a deficit lasts.
- **(P-v) Why this is not a smile maximiser.**
  - No component's objective is a function of his expressions that grows without bound.
  - Φ is a prediction of bounded relief (P-ii).
  - The field acts only while a deficit exists (P-i), and it acts on the agent's **state**. Behaviour is then read out by heads trained only by likelihood of human behaviour (§6). No head and no selection is trained or scored by his predicted reaction.
  - The only route from "his affiliation" to the agent's behaviour is: deficit × the gradient of a bounded relief prediction → the state → likelihood-trained readouts. This is the narrowed L25 form, "expected drive reduction of a satiable need", and it is bounded and zero at satiety.

**What the field does in behaviour (not hand-coded).**
- While deprived of bond, the state drifts toward the states from which relief has followed in this relationship. Those are whatever they were: perhaps being attentive and open, perhaps playful.
- Through the likelihood-trained readouts, this shows as whatever a human body does in such states.
- While sated, the drift is absent. MT-8's "quiet when sated" is satisfied structurally.

### 4.4 Needs select what is perceived, remembered and written (need-conditioned attention)

The deficit profile forms a **need query**:

  q^need_t = W_q [ s^S_t ; Σ_c D_c′(δ_c)·e_c ; Σ_c D_c′(δ_c)·Π_slow∇_sΦ_c(s^S_t) ],

with e_c a learned embedding of need component c. That includes **which person** for the per-person bond components. It is used in four places:

1. **Fast-weight gates** (§1.2): α_t and β_t of every Gated DeltaProduct layer, and the Omega weights γ_i of the LaCT chunk updates. **What is learned online depends on what the agent needs:** a deprived agent writes moments relevant to its deficit more strongly. These are motivationally salient moments, as hunger makes food cues salient.
2. **The cross-stream mixer's query** over his last second: which of his signals the agent's state attends to.
3. **Episodic retrieval** (§6.4): which past spans come back.
4. **The query of M6's S2 arm** (§9.5).

**At satiation the need part of q^need is exactly 0**, by D′(0) = 0. Selection then falls back to the state-only query.

### 4.5 His needs, in the agent's own need structure

- The O stream carries a simulated need fibre ν^O: the same innate physics run on his signals, with his intake read from the agent's own stream's effect on him.
- Its landscapes are the same Φ (tied).
- **So the agent can be in a state where he is deprived:** Coan and Sbarra's "threat to a familiar other is encoded like threat to the self", made structural.
- **ν^O never enters the agent's own drive or intake.** It enters only s^O, which the cross-stream mixer reads. Whether his deprivation moves the agent is therefore learned, and relationship-specific.

### 4.6 The estimator is not gameable by the agent's own acts (C3 iii)

**The danger** (Keramati Eq. 10): the agent's own smile elicits his smile, and that would feed the bond need.

**The design's answer is the reflected-prediction counterfactual of §4.2.** Intake counts only the part of his signal **not** predicted from the agent's own last 2 s of acts and his baseline. The world model has learned, from 8,000 Seamless person-streams, how much of a person's face and voice answers the partner's preceding acts.

**Stated residues:**
- **The world model's "reflection" is learned observationally.** Seamless shows correlation, and the reflected part is biased where his and the agent's acts share causes (topic, laughter at a third thing). The same instrument problem as IS-9's H estimator (biased about 4× observationally) applies.
  - Live, an innate dither (5 % of channel range, 0.5–3 Hz, interior to the physical limits; IS-9's spec) gives an instrument.
  - The O stream's per-person bank is refitted nightly on dither-instrumented segments.
- **Reflection beyond the 2-s window counts as warmth.** His genuine warmth within 2 s of the agent's act is partly discounted.
- **Replays, television, a video call in view and third parties can feed the bond need** (stated limit, carried). The motion term excludes still photos.

### 4.7 Other needs as structure

- **Safety.** Φ_s becomes a **threat landscape** over s: states that preceded startles predict drive reduction only after recovery, so Φ_s is low there. Fear conditioning appears as the state being pushed away from previously startling contexts while δ^s > 0.
- **Novelty.** Novelty intake is a field over the key space of the fast memory, as habituation density. Φ_n marks states from which new material tends to come.
- **Rest.** Φ_r marks states with low own-speech load.
- **Interactions between needs** (Liu…Dulac: social need suppresses feeding) are not hand-wired. They arise because all Φ_c live on one shared s, and their fields superpose and compete there.

### 4.8 What Seamless can and cannot teach the needs

**On Seamless, the innate need physics is run for every person,** from the data:
- bond intake from the partner's effect on that person's stream, presence and masks;
- rest from their speaking load;
- safety from transients;
- novelty from the model's own memory.

The model therefore learns Φ_c, and the field enters training with the innate gains. **Initial bond deficits are unknown.** Each session's starting δ^g is a latent with a Beta(2, 5) prior, inferred jointly.

| Identifiable from Seamless | Not identifiable from Seamless (innate, or learned only by living) |
|---|---|
| intake-side dynamics within an hour; Φ's shape over s; the reflected-prediction model | leaks over days; the gains g_c; per-person attachment; the agent's own affiliation modes beyond the innate template |

**A test, reported.** A variant with learnable g_c is trained. If the gains go to 0, Seamless behaviour is not explained by a need that bends the state, at this grain. The agent keeps the innate g_c either way (a body fact), and the result is reported as a limit on how human-like its need behaviour is.

---

## 5. Learning by living, built into the core

### 5.1 What changes, where, from which signals

| Level | What changes | When | Signal (all self-supervised) | Timescale of retention |
|---|---|---|---|---|
| L0 | s^r (the slow state) | every tick | filtering | 0.2 s – 2 h |
| L1 | S^{r,ℓ} (Gated DeltaProduct fast weights) | every tick, inside the forward pass | one gated delta step on ½‖S k − v‖², gates from surprise and need | seconds – minutes |
| L2 | W^{r,(j)} (LaCT person banks) | at each turn end (≤ 20 s chunks) | the dyadic context-prediction loss on the chunk (predict values from keys within the observed context), Omega-weighted by surprise and need change, with a Muon step and weight normalisation | a conversation – weeks; persistent, per person |
| L2′ | per-person baselines T_j; presence noise floors | running, nightly | robust statistics | weeks |
| L2″ | the own-body adapter (intended body → ARKit command such that the read-back matches) | online, small steps | the own read-back error | weeks |
| L3 | A^{(j)}, A^{self} (adapters); Φ_c fine-tuning; affiliation modes m_k; attachment a_j; episodic merge | **nightly, on the Mac** | replay of lived feature streams plus a Seamless cache, under the full objective 𝓛 | weeks – months (Benna–Fusi) |
| L4 | θ_base | never, after training | — | permanent |

**Learning signals.** Prediction of both bodies, his words' embeddings, timing and the agent's own interoceptive future (need physics). Never his expressions as a quantity to increase.

**L1 and L2 are not attached; they are the core's own layers.** The core cannot run without updating them, as in TTT layers and Titans. Meta-training (§7.3) teaches the slow weights how to use them, with fast weights carried across the interactions of a session and across sessions of repeat pairs.

**What the self role learns by living.**
- Through L1–L2 its state comes to contain this relationship's history.
- Through L3 its dynamics drift toward the people it lives with, by the tie.
- Its readouts are not trained on its own outputs (§3.5).

### 5.2 The nightly consolidation (on the Mac; Principle 7: lived features never leave it)

**Inputs:**
- today's lived feature streams: both bodies, e64, timings, the need trajectories, verbatim spans;
- a replay reservoir over all lived days, stratified per week, with importance ∝ |Δ D_tot| + surprise and a recency floor;
- a cached 50-h Seamless feature subset (about 2 GB).

**Steps:**
1. **Fast → slow transfer per person** (the transfer between levels that Nested Learning names as missing, here done offline).
   - Distil the person bank W^{(j)}'s effect into the person adapter A^{(j)}: train A^{(j)} so that the base + A^{(j)} model, with a reset fast bank, matches the predictions of the base + W^{(j)} model on today's data and the person's replay.
   - Then shrink W^{(j)} ← 0.5·W^{(j)} (renormalised), so tomorrow starts with residual fast memory and an updated adapter.
2. **The shared self adapter** A^{self} is trained on all lived data and replay (human bodies only in the self role), plus the Seamless cache at a mixing ratio r = 0.3 (deep generative replay's recency-weighted mixture, Shin 2017).
3. **GEM projection** (Lopez-Paz and Ranzato).
   - One anchor set per past week: 5 min of that week's held-out ticks, up to 52 anchors, then one per month.
   - Every adapter gradient step is projected so that ⟨g̃, g_week⟩ ≥ 0 for every anchor. To first order, no past week's loss increases.
4. **Benna–Fusi chains** on adapter parameters: m = 24 hidden variables per parameter, with u_1 the adapter weight and the deep variables advanced by one large Euler step per night (Kaplanis 2018's template).
   - Re-centring keeps updates zero-mean (the theory's balance condition).
5. **Retention to the base** (Miras-style L2 toward θ_base for the self adapter's effect on Seamless-cache predictions), plus **continual backprop** (Dohare 2024): reinitialise the lowest-utility 0.1 % of adapter units nightly. Lyle's plasticity measure is logged.
6. **Housekeeping:**
   - Φ_c fine-tuning on lived need trajectories;
   - affiliation modes m_k updated (§4.2);
   - attachment a_j updated;
   - per-person baselines consolidated;
   - the episodic store merged (Hopfield-style: near-duplicate keys merged; spans kept verbatim) and pruned by importance.

### 5.3 Stability against forgetting over weeks to months (the account)

**Levels with separated timescales and separated parameters.** Each has its own retention argument.

1. **L4 (base) cannot forget the population human body.** It is frozen. Every lived model is base + adapters, and the adapters are low-rank and retained toward the base.
2. **L3 (adapters).**
   - Forgetting per memory is a power law, t^{−1/2}, under Benna–Fusi's balanced-update assumption, with a horizon of about N/log N = months at m = 24.
   - GEM gives a first-order non-increase of every past week's anchor loss per step.
   - Replay gives relearning, which De Lange shows is how stability is in practice preserved.
   - **Correlated, signed updates break Benna–Fusi's assumption** (an always-kind partner); re-centring is the stated remedy.
3. **L2 (person banks).**
   - Separate per person, so living with person A does not overwrite person B (parameter isolation).
   - Weight normalisation bounds magnitude: content is rotated, not decayed, and the cosine between a bank and its earlier self is the retention metric.
   - Nightly transfer moves what a bank learned into the adapter before it is halved.
   - **Capacity is the binding limit** (Atlas Prop. 1 and Thm. 1). An MLP memory of 3.5 M parameters holds O(d_k d_v) associations, and months of one person cannot sit there as episodes. Only regularities survive there, which is why L3 exists.
4. **L1 (Gated DeltaProduct fast weights)** is working memory by design.
   - With unit keys and α ≤ α_max: ‖S_t‖_F ≤ V/(1 − α_max). This is a Frobenius contraction, and two runs driven by the same input forget their difference at rate Π α_t.
   - So it is bounded and fading, not a forgetting problem.
5. **The slow state s** is bounded by its parametrisation.
   - The transition has spectral norm ≤ 1 − 10⁻⁵, and the inputs are layer-normalised (≤ B_in). By P-iii, ‖F_need‖ ≤ Σ g_c L_Φ.
   - So ‖s_t‖ ≤ ‖s_0‖ + (‖B‖ B_in + Σ_c g_c L_Φ)/10⁻⁵. This is loose but uniform. The practical bound is the learned contraction, and it is monitored.

**A prediction from the design (De Lange).** Slow parameters never change during the day, so **slow-level probes show no daytime stability gap, by construction.** A transient gap is expected at the fast levels at the start of a session with a long-absent person. It is measured (§9.3).

**What learning converges to.**
- L1–L3 run at constant plasticity, so no point limit is claimed (Robbins–Monro limits end plasticity and do not track a changing person).
- The claim is stationary: under bounded, re-centred updates, each level's parameters form a stable filter of the lived stream, with the forgetting kernel of its level (exponential at L1; rotation at L2; power law at L3).
- The closed loop with a person who responds to the agent is state-dependent Markov noise. By Borkar's result, at most an internally chain-transitive set is guaranteed, not a unique equilibrium. Stated.

---

## 6. Outputs

### 6.1 Face (learned readout plus innate reflexes, articulation and limits)

1. **The learned expression layer.** A causal mixture-density head on [h^{S,12}_t ; s^S_t] predicts the agent's own next 3 face subframes (60-d each, in reader coordinates), trained on Seamless self-stream likelihood.
   - Live, it is **sampled** (temperature swept), which keeps human micro-variability.
   - The sample is mapped by the own-body adapter (§5.1 L2″) to the 52 ARKit controls plus head and gaze.
2. **Articulation.** While the agent speaks, an innate viseme layer from Kokoro's phoneme timings drives jaw and lips. The learned layer's mouth channels are attenuated by the articulation mask. The speaking face is mostly articulation (K10), so this layer is not learned.
3. **Innate reflexes:**
   - **startle:** blink, brief freeze, orienting head turn toward a novel transient;
   - **the satiety display e_sat,** with gain ∝ −ΔD_bond (exactly 0 at δ = 0, carried MT-8);
   - **rest:** slowed tempo;
   - blink and saccade physics; breathing micro-motion.
4. **Innate physical limits:** range [0, 1] per ARKit control; per-channel rate limits (muscle speed); head joint limits.
5. **A body limit, stated.** Today's read-back is mostly a mouth smile (AU6, frown and eye-widening ≈ 0). The agent can intend more than its face can show. Its own read-back teaches the own-body adapter what the face can actually do, until the face work (D173) widens it.

### 6.2 Voice (prosody targets for Kokoro and WORLD)

- **The head.** When a Claude draft is about to be voiced, a per-utterance prosody head reads [h^S_t ; s^S_t] and cross-attends to the draft's e64 and phrase lengths. It outputs, per phrase:
  - F0 level and F0 range (semitones relative to af_bella's median);
  - loudness;
  - speech rate;
  - the pause before the phrase and the final pause.
- **Training:** Seamless speakers' per-utterance prosody, given the state and the utterance.
- **Limits and reflexes:** innate pitch, loudness and rate limits; the rest reflex slows tempo.
- **Laughter in the voice** is a timing event (§6.3) rendered from an innate laugh-sound set, gated by the hazard. It is not a detector.

### 6.3 Timing (onsets, backchannels, laughs, face moves)

- **Competing-risk hazards** in discrete time per tick, for:
  - turn take;
  - vocal backchannel;
  - laugh onset;
  - nod;
  - smile onset;
  - gaze shift.
- **The heads.** Each is the population VAP log-hazard plus a learned residual on [h^S_t ; s^S_t]. They are trained on Seamless event likelihood: voice onsets by VAD ∪ words, face onsets by M6's changepoint definition.
- **Live,** the turn-take hazard gates when the chosen Claude draft starts. The others trigger the face and voice events.
- **Innate:** a refractory period per event type (a physical limit: a body cannot start two laughs within 300 ms).

### 6.4 The coupling to Claude (K9; no numbers or words about the state)

- **Draft selection by embodied fit.**
  - Per turn Claude writes K = 4 drafts.
  - The self stream scores each by its likelihood of being uttered by this body now: log p_θ(e64(draft), its phrase plan | x_{≤t}). The head is trained on Seamless "what did this person say next, given their state" (contrastive).
  - The best draft is voiced. Influence is ≤ log 4 nats per turn.
  - **There is no term for his predicted reaction.** The need reaches the choice only through the state (§4.3).
- **State-keyed recall of verbatim spans.**
  - The episodic store is queried with q^need_t (§4.4) against keys s^S ⊕ s^O.
  - The top 1–3 spans (his and the agent's own words from past conversations, verbatim, with day stamps) are placed in Claude's context under the approved constant framing text. Any new framing text needs the operator (Q36).
  - The need part of the query is 0 when sated.
- **When and how.** The hazard decides when Claude's words start; the prosody head decides how they sound.
- **Never in the prompt:** no number, name or description of s, ν, Φ or regions.
- **The grounding path.** Claude meets the agent's states only through which drafts win, which past moments come back, and how its words come out. It can name them in its own words, the conceptual layer's job, from that evidence.

---

## 7. Training spec (rented GPUs)

### 7.1 Data and feature extraction (one-time)

| Feature | How | Compute (estimate) | Cost (estimate) |
|---|---|---|---|
| Face, the agent's reader on Seamless video | FaceLandmarker (blendshapes, pose, gaze) at 30 Hz on 4K portrait video, downscaled at decode. About 8,130 person-hours ≈ 878 M frames. Run on a cloud machine near the Hugging Face host; never on the Mac's disk | about 3,700 CPU-core-hours plus decode | **$300–800**, about 2–4 days wall-clock. **The dominant cost is moving about 27 TB**, not compute (fact sheet) |
| Fallback | 10 Hz face only (÷3); or a V00/V02 subset of 1,000 h; or the Imitator code as input with a learned reader-bridge trained on a 300-h subset | — | $80–200 |
| Imitator 137-d (target only) | released per frame (V00, v4 V02) | download only | — |
| Prosody | pyworld F0/energy on audio (16 kHz) | about 400 CPU-h | ≈ $20 |
| CPC context | MaAI en_kyoto encoder on mixed audio | about 10 GPU-h | ≈ $10 |
| e64 of transcripts | sentence embedder plus PCA (fitted in fold) | <5 GPU-h | ≈ $5 |
| VAD, transcripts | released | — | — |

**Splits:** splits_v3, person-disjoint (D154), with test people excluded in both roles from every training stage.

**Data size at 10 Hz:**
- 146 M dyad-ticks per epoch;
- 293 M stream-ticks (both roles, tied weights);
- 4,284 people, 64,739 interactions, 5,098 sessions.

### 7.2 Losses (all are terms of 𝓛)

- **Body prediction,** each role, at horizons 𝒦:
  - face: a mixture density over the 60-d reader frame, plus the Imitator code as an auxiliary target;
  - prosody: Gaussian;
  - VAD: Bernoulli;
  - the 2-s VAP-style future voice activity: 256-way.
- **Word events:** contrastive (InfoNCE) prediction of each person's next segment e64, plus its start time.
- **Event hazards** (§6.3).
- **Latent self-prediction of s at k = 5, 20, 50.** Cosine loss with a stop-gradient EMA target. This is SPR's recipe, needed against collapse.
- **The information-bottleneck KL on s** (β_IB swept).
- **Interoceptive prediction:** need-physics trajectories and the Φ_c regression to the discounted drive-reduction target.
- **The distillation target** for the amortised intake head (§4.2).
- **Inner loop (TTT, L2):** the chunk's dyadic context-prediction loss. Meta-trained through the inner updates, as in EvolvingAvatar and LaCT.

**Masks.** The own-speech mask is applied to the O-stream's voice in a random 50 % of training sequences, so the model handles it. **Live it is always on.**

### 7.3 Stages, hardware, hours, cost (M configuration, 120 M slow parameters)

Throughput is taken from the fact sheet's planning rule: about 100–300 k frames/s on one A100 for a 20–200 M model with fused kernels (flash-linear-attention's chunkwise Gated DeltaNet/DeltaProduct). One stream-tick of the M model costs about 0.7 GFLOP for the forward and backward passes.

| Stage | What | Data | A100-80GB hours | Cost at $1.79/h |
|---|---|---|---|---|
| S1 pretrain | world model, all losses except inner-loop meta-learning; 30-s windows, then 5-min windows | 10 epochs × 293 M stream-ticks ≈ 2.9 B | 10–20 | $18–36 |
| S2 living meta-train | whole-session unrolls (about 30 min = 18 k ticks, chunkwise scan) with L1 and L2 carried across a session's interactions; the 195 V00 actor repeat pairs (median 27 interactions, up to 12 sessions) carried across sessions; LaCT chunk updates differentiated through | 3 epochs over sessions, ≈ 1.5× per-tick cost | 8–15 | $14–27 |
| S3 needs | need physics on all people; Φ heads; reflected-prediction counterfactual targets; distilled intake head; the g-learnable variant | 2 epochs | 4–8 | $7–14 |
| S4 readouts | 30-Hz face decoder, prosody head, hazard residuals, draft-scoring head; brief joint fine-tune | 2 epochs | 2–4 | $4–7 |
| **Per full run** | | | **24–47** | **≈ $45–85** (≤ $170 with 2× headroom) |

**GPU choice.** One A100 80GB (or H100, about 2× faster at about 2.2× the price), or an RTX 4090 at $0.89/h at about 1.5× the hours. The model and a batch of 64 × 3,000-tick windows fit in 24 GB with activation checkpointing.

**The sweep** (24 configurations at 20 % of the data, 3 epochs, S1 + S3 only, about 1.5 A100-h each ≈ 36 A100-h ≈ **$65**), then 3 finalists at full scale (≈ **$250**). It varies:
- d ∈ {512, 768, 1024} and L ∈ {8, 12, 16}. The "L" configuration (d = 1024, L = 16) has ≈ 280 M parameters and risks overfitting the 2.9 B ticks;
- **dim(s) ∈ {16, 128, 1024, 2048}** (the low-dimensional ablation the brief requires; §9.6);
- β_IB, the tie (tied against untied), the DeltaProduct steps n_h ∈ {1, 2}, and β's range (0, 1) against (0, 2).

**Programme total:** ≈ $0.8–1.3 k including the one-time extraction. The training itself is tens of dollars per run.

### 7.4 What is not trained on GPUs

Nightly consolidation runs on the Mac (§5.2, §8). Lived data never leaves the Mac (Principle 7).

---

## 8. Inference spec (M1 Pro 16 GB; budget about 3 GB, real time)

| Item | Estimate | Basis |
|---|---|---|
| Slow parameters | 120 M, fp16 weights = 0.24 GB (fp32 masters for nightly training on disk) | §1.2 |
| Per-tick compute | both streams batched (batch 2): ≈ 0.25 GMAC; weights read once per tick ≈ 0.24 GB → about **1.5 ms** at about 160 GB/s effective | fact sheet §4 (bandwidth rule; Mamba-790M at about 33 ms/step on an M2 Pro scales to about 5 ms for 120 M) |
| Overheads | dispatch, the 30-Hz face decoder (≈ 0.5 ms), ∇_sΦ (a backward through a 1-M-parameter MLP, ≈ 0.3 ms), the amortised intake head (≈ 0.2 ms), episodic query (10⁵ × 256, ≈ 1 ms, only on Claude turns) | — |
| **Estimated ms per tick** | **5–15 ms p50 per 100-ms tick** (RTF 0.05–0.15), in MLX with the recurrent step form, fp32 states | to be measured |
| LaCT chunk update | at turn end: forward and backward of 2 × 3.5 M fast parameters over ≤ 200 ticks plus a Muon step ≈ 10–40 ms, asynchronous between ticks | to be measured |
| Exact counterfactual check | once a minute: a 20-tick re-run of both streams ≈ 40 tick-steps ≈ 0.2–0.6 s of background compute | — |
| Memory, day | weights 0.24 GB; fast state per active person (fp32) 2 × 7.4 M × 4 B ≈ 60 MB; inactive banks on disk; episodic store ≤ 0.2 GB; activations and caches < 0.1 GB; sliding-window KV (3 layers × 300 ticks × 2 streams) < 10 MB. **Total ≈ 0.6–0.8 GB** | within the 3-GB headroom of the measured 8.9-GB stack |
| Memory, night | adapter training with Adam over the full forward and backward (activation checkpointing): ≈ 2–2.5 GB while the rest of the stack is idle | — |
| Nightly wall-clock | about 3 lived hours ≈ 108 k ticks × 2 streams, plus 3× replay ≈ 650 k stream-ticks × 0.7 GFLOP ≈ 4.6 × 10^14 FLOP. At 1–3 TFLOP/s effective that is **≈ 3–8 minutes per epoch**; 3 epochs plus GEM projections ≈ 0.5 h | to be measured |

**Must be measured on the Mac before anything is claimed:**
1. ms per tick, p50 and p95, MLX against PyTorch MPS, with the whole stack running: STT, Claude pool, Kokoro, VAP, the face page and the 30-Hz own-face reader;
2. peak memory, day and night;
3. fp16 against fp32 state drift over 3-h runs (the slow state's near-unit eigenvalues accumulate error);
4. the LaCT turn-end update latency, and that it never delays a tick;
5. the amortised intake head against the exact counterfactual (error budget: ≤ 10 % of median-contact intake);
6. the nightly consolidation's wall-clock and its effect on next-morning startup;
7. that raising the own-face read-back from 10 to 30 Hz fits the face page's budget. If not, the self stream's face re-afference runs at 10 Hz, with the efference copy filling the subframes.

---

## 9. Evaluation

### 9.1 The world model itself (held-out Seamless test, person-disjoint)

- **Held-out NLL** per role, channel and horizon. Baselines:
  - a VAP-only timing model;
  - a per-person-intercept population model;
  - a same-size untied model;
  - a same-size model without the slow state (s = 0);
  - without fast weights (frozen α = 0 writes);
  - a generic TTT model without needs, gates or tie (EvolvingAvatar's mechanism on the same inputs).
- **Face generation metrics as published:**
  - the Seamless paper's FFD and FID protocol, on Imitator codes predicted by an auxiliary head;
  - EvolvingAvatar's P-FD (InterHead-Bench), if released as published.
  - These are surface-statistics references, not claims about state.

### 9.2 Published timing protocols, as published

- **VAP evaluation** (Ekstedt and Skantze 2022):
  - SHIFT/HOLD balanced accuracy, SHIFT prediction, backchannel prediction, SHORT/LONG;
  - for the hazard residuals on top of the frozen VAP, on the published evaluation data, and the same protocol on the Seamless test split;
  - **the state ablation** (residual on against off) is the reading.
- **Full-Duplex-Bench v1 and v1.5** on the whole live cascade, run on the Mac:
  - v1 pause handling (TOR), backchannel (TOR, frequency, JSD), smooth turn-taking (TOR, latency), user interruption (TOR, GPT-4o score, latency);
  - v1.5 overlap scenarios (behaviour class, stop latency, response latency);
  - with and without the state's hazards and prosody.
  - **Reference anchors:** 0.40 s (TML), 0.57 s (Gemini-minimal) and 1.18 s (GPT-realtime) latency.

### 9.3 Continual-learning protocols, as published

**The stream is "Seamless lives"** (§9.4). The performance measure is the held-out per-tick log-likelihood of the partner's next body, timing and words. It is higher-is-better and on a fixed scale.

- **GEM (Lopez-Paz and Ranzato 2017).**
  - The R matrix: R_{i,j} = performance on session j's held-out 30 % after living sessions 1…i.
  - **ACC, BWT and FWT**, with b̄ = the frozen Seamless base (a stated deviation from GEM's random-init b̄, so FWT is the personalisation gain).
- **Continual evaluation (De Lange 2023).**
  - ρ_eval every 30 s of lived time;
  - **min-ACC, WC-ACC, WF¹⁰, WF¹⁰⁰, WP¹⁰, WP¹⁰⁰**, per level (probes that read only L3+L4, and full-model probes).
  - **Prediction:** no daytime stability gap at the slow level; a gap at session starts at the fast level, largest for the least similar consecutive sessions (their Table 2).
- **CLEAR (Lin 2021):** streaming next-domain performance R_{i,i+1} ("predict, then live it"), and iid in-domain against next-domain.
- **Controls, mirroring GEM's:**
  - "single": naive online fine-tuning of the slow weights;
  - "independent": per-interaction fast weights reset, which is EvolvingAvatar's regime;
  - "frozen";
  - "iid oracle": offline joint training on the person's sessions;
  - "no needs" (g = 0, no need gates).

### 9.4 Long-horizon tests built from Seamless sessions in sequence

1. **Repeat pairs:**
   - V00 improvised actor pairs: 195 pairs, median 27 interactions, up to 12 sessions;
   - the improvised graph's 96 repeat pairs.
   - **A sequence = all of a pair's interactions,** with a simulated night (§5.2 run on the cloud copy) between sessions.
   - **Order:** session order and within-session order are not released (seamless-interaction.md), so each sequence is run in 5 random orders and order sensitivity is reported. Numeric session_id order is one of the orders, labelled unverified.
2. **Person lives.**
   - A naturalistic participant who met up to 10 partners gives a multi-partner life.
   - **The test of person banks:** the gain on partner j's later interactions should come from j's bank, not the shared adapter. Swapping banks between partners should remove it.
3. **Familiar against stranger, within person (V02).** 205 participants have both.
   - Prediction: familiar sessions occupy different regions of s^S and s^O at matched time-in-session, and the per-person bond component carries more relief.
   - This is an analysis of people, not a living test.
4. **Stitched "months".**
   - A 60-"day" stream of 2–4 sessions per day, drawn from repeat-pair material, with partners recurring every few days.
   - **It tests forgetting and plasticity at week-to-month horizons:** the GEM and De Lange metrics, the bank-cosine retention curves, Lyle's plasticity measure, and adapter BWT across weeks.
   - **Stated limit:** human month-scale dynamics are not in Seamless. This tests the machinery's retention, not human-like monthly change.

### 9.5 M6 (measurements/state-uptake.md v3), with the DMWM state in the n_t slot

- **n_t = s^S_t** (or its top 64 PCs, fitted in fold), run causally on each recorded listener's factual inputs, with his face and voice entering as live. It is centred per person on her other blocks.
- **Arms:**
  - S1 (scalar uptake from s);
  - S2 (attention over his segments with the query q^need_t);
  - C1 (constant query);
  - C2 (a GRU of matching width trained end to end on the same inputs, including his face and voice);
  - C3 (block-permuted s);
  - **added:** a generic online-memory arm (gated-delta/TTT on raw inputs without needs or tie) and an untied-DMWM arm.
- **Rows Q3a, Q3b and R1,** with ℓ, the margins m and m_b, G1 planting into the real s trajectories, the pilot power and Holm, all as sealed.
- **The designer's prediction:**
  - Q3a passes (the state carries within-person variation that the population plus own history do not);
  - Q3b real-but-small;
  - R1 non-inferior to C2. C2 sees the same inputs but has no Seamless-scale pretraining or tie.
  - This is a prediction, not a claim.

### 9.6 Affect-structure tests, and the low-dimensional ablation

- **§2.3–2.4 run on Seamless test and lived data,** with the pre-registered criteria (a)–(f).
- **The behaviours that dim(s) = 16 should not produce, and dim(s) = 1,024 should** (the brief's requirement):
  1. **Mixed states** (amused and deprived at once): co-occupancy of a high-valence region with a nonzero bond-field component, against the 16-d model's collapse to a single valence-arousal plane.
  2. **Relationship-specific trajectories:** the same input sequence leads to different paths for different person banks (the swap test of §9.4).
  3. **Order effects beyond recency** ("bad then good" ≠ "good then bad"), through the non-commuting transitions.
  4. **M6 Q3b** (content selection by the need query).
- **Each is tested at matched parameters** (the core keeps its size; only dim(s) changes).

### 9.7 Living tests (sealed before the first session; carried and new)

- **MT-5, the empty chair:** nobody present → 0 intake; a still photo → 0; the agent speaking to an empty room → 0.
- **MT-8, quiet when sated:** at δ_bond = 0, his smile produces no satiety display and the need field and need query are exactly 0.
- **L1, sad and engaged:** the bond is relieved through voice warmth, words and attention while his smile channel is low. Expected to be easier than in IS-9, since words and gaze go through the body.
- **The rate identity,** checked on lived logs.
- **The echo test:** the agent smiles while he is neutral. Intake should be ≤ 10 % of median-contact intake (the reflected-prediction discount).
- **S5 and S6 (brief):**
  - the operator's face following the agent's, and the loss of that following when the self stream's need field and cross-stream mixer are ablated;
  - relationship specificity surviving a Claude upgrade, and its loss when need tags are removed from replay importance.

### 9.8 Ablation predictions (Principle 5; each derived from the structure)

| Remove | Predicted change |
|---|---|
| The tie (separate O weights) | worse cold-start reading of new people (higher NLL in his first 10 min); no emergent mirroring; no drift of manner toward the partner; s^O regions no longer align with s^S |
| The need field (g = 0) | region occupancy loses its need dependence; no drift toward relief states while deprived; anticipatory valence becomes flat |
| The need gates on fast weights and LaCT | relief-related moments are not remembered preferentially; weaker relationship-specific relief landscapes after living |
| Person banks | the partner-specific gain in §9.4 goes; the relationship-specific trajectories (§9.6 2) go |
| The slow state (s = 0 or dim 16) | the §9.6 behaviours go; M6 S1 falls to C2 or below |
| Nightly consolidation | BWT becomes negative across weeks; banks saturate (falling plasticity) |
| Reflected-prediction discount | the echo test fails: the agent's own smiles feed its bond need |

---

## 10. What this design cannot express, and what is new

### 10.1 What it cannot express (self-assessment)

1. **The affect range of lab conversation.**
   - Seamless is 2–10-min prompted conversations, mostly between strangers, in one room.
   - Grief, anger, intimacy, boredom over days and physical discomfort are rare or absent. So the population regions are those of polite and playful conversation.
   - New regions can form only from lived data, which is a few hours a day (K10), so they form slowly.
2. **No interoception beyond innate physics.** There is no heart, breath or hormone signal; Seamless has none, and the Mac has none. "Felt body" here means the need physics and the slow state. Body-budget dynamics, in Barrett's sense, are represented only as these five kinds of deficit and their landscapes.
3. **Days-to-weeks need dynamics are innate, not learned.** Leaks, gains and the substitution fraction are not identifiable from Seamless. Whether a need bends human behaviour at all is only tested (the learnable-g variant).
4. **Simulation theory's limit.** The agent can attribute to him only states its own dynamics can be in. A state it has never been in has no place in s^O except as the nearest one it has: his pain, a parent's worry, expertise it lacks.
   - The tie also biases reading toward the agent's own temperament (projection). The role gain and person banks limit this but cannot remove it.
5. **Words are coarse in the state.** A sentence embedding (e64) and its simulated effect on the body. Irony, promises and narrative belong to Claude. The state cannot represent "what he meant" beyond what moves a body.
6. **The face's readable range.**
   - Reading uses the agent's model body, which is human-trained, so reading is not limited by the avatar.
   - Expression and own re-afference are limited by the avatar: today a mouth smile (Q-IS2 / D173).
   - The own-body adapter learns the limits; it cannot remove them.
7. **Gaming residues** (stated): observational bias in the reflection model; replays, television and third parties feeding the bond; genuine warmth within 2 s partly discounted; reflection beyond 2 s counted as warmth.
8. **Regions may be conversational regimes rather than emotions.** Turn-taking, articulation and topic dominate dyadic prediction.
   - Mitigations: VAP and visemes are given as inputs; Π_slow; the need-dependence criterion (a).
   - If (a) fails, the regions are regimes, and the design says so.
9. **Months are argued, not shown.**
   - Benna–Fusi assumes balanced, uncorrelated updates, which real life violates. GEM is first-order and holds only on the stored anchors. Bank capacity is finite.
   - The stitched-months test checks the machinery, not human monthly change.
10. **Claude's coupling is narrow by rule.** Selection among K drafts (≤ log K nats per turn) and verbatim recall. The state cannot make Claude say what no draft contains.
11. **Two people only.** No multi-party scene: a third person in the room is a confound for presence and intake.
12. **Order of Seamless sessions is unknown.** The long-horizon sequences are constructed, and order effects across sessions in them are partly artificial.
13. **The "self" of training (humans) is not the "self" live (an avatar).** The agent starts as a human-shaped body model and becomes its own only through the own-body adapter and living. Day-1 behaviour is a population human's.

### 10.2 What is new about the core mechanism (against the notes)

**Prior work, and what each lacks:**

| Prior work | Where it stops |
|---|---|
| Seamless Dyadic Motion Models (meta-2025-seamless-interaction.md) | no persistent state; emotion an external classifier knob; non-causal 100-step diffusion |
| EvolvingAvatar (chen-2026-evolvingavatar-ttt-dyadic-head.md) | TTT within one conversation, reset between conversations; no needs; 10⁶ fast scalars with no analysis; no tie |
| DIM (tran-2024-dim-joint-latent.md) | a symmetric joint latent owned by no one, without persistence |
| DreamerV3, TD-MPC2, SPR | latent world models with task reward and no partner |
| Titans, Atlas, Nested Learning/Hope, LaCT, Gated DeltaNet | test-time memories with no affect, no person banks, and (Hope) offline consolidation explicitly out of scope |
| Manek and Kolter | a Lyapunov field with one equilibrium and no inputs |
| Pang and Wu; Maheswaranathan | unlabeled regions, and their analysis, in non-dyadic, need-free models |
| Kilner, Friston and Frith; Yoshida and Man | the principle of reading with one's own forward model, at toy scale |

**The index records that no paper shows affect as trajectories in a dyadic predictive latent.**

**New here, at the level of mechanism:**

1. **The mirror tie in a large causal SSM:**
   - one set of body dynamics run as self (generating the agent's acts) and as other (filtering his signals), coupled by cross-stream attention, distinguished by a learned role gain;
   - trained on 8,000 person-streams;
   - so reading him **is** inference under the agent's own model, and learning about him by living changes its own body. This makes "acquired by living, through others" a mechanism.
2. **Need-gated fields on a learned latent with exact satiation.** F_need = Σ_c g_c D_c′(δ_c) ∇Φ_c, with Φ_c a learned, Laurençon-bounded relief prediction.
   - Unlike Manek and Kolter, it is added to a multi-attractor learned flow rather than replacing it.
   - It is zero at satiation by the drive's slope, not by a clip.
   - It is relationship-specific through person-indexed components and attachment.
3. **Needs as the query of attention and plasticity.**
   - The deficit profile forms the query over his last second, over episodic recall, **and the write gates of the fast-weight and TTT layers**: what is learned online is selected by what the agent needs.
   - That is the brief's need-conditioned attention extended into the learning rule itself. Atlas's γ gates and backpropamine's neuromodulation are the nearest, and are need-free.
4. **Affiliation defined through the agent's own body and its own relief.**
   - Intake is the counterfactual part of his effect on the agent's own state that his reflection does not explain, projected onto modes learned from the agent's own lived relief.
   - It starts from an innate template (CONSPEC → CONLERN). No smile detector, and no copy-guard.
5. **A four-level living memory with a stated retention account per level:**
   - tick fast weights (contraction);
   - per-person turn-chunk TTT banks (normalised rotation, isolation);
   - nightly adapters (Benna–Fusi plus GEM plus base retention, with a fast-to-slow distillation step that Nested Learning names as missing);
   - a frozen base.
   - It comes with a falsifiable De Lange prediction: no daytime slow-level stability gap.

**Reading B, how this design would meet it:**
- **The measured bottleneck:** M6 shows the population model plus per-person intercepts leaves within-person variation unexplained, and EvolvingAvatar shows that per-conversation adaptation helps but is lost at reset.
- **The mechanism aimed at it:** persistent person banks and nightly transfer.
- **The held-out gain:** CLEAR next-domain and GEM FWT/BWT on repeat-pair sequences, against "independent" (reset) and "single" (naive fine-tune) controls (§9.3–9.4).
