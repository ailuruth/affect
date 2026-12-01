# Internal-state candidates, round 2: IS-4, one generative core (2026-12-01)

**Answers:**
- the two critiques of round 1 (critique-internal-state-round-1-rules.md, -math.md);
- the operator's decision (problem-internal-state.md);
- the obligations (internal-state-obligations.md).

**Round 1's fate:**
- **IS-1** is not kept as a separate candidate. Its memory becomes IS-4's transition model.
- **IS-2** becomes IS-4's episodic store, with its tilt sign corrected and the present situation added to its energy.
- **IS-3** becomes IS-4's frame.

**What round 1 claimed that is withdrawn:**
- "mirroring is not a gain": the shared satiety display wired a smile reflex;
- "the delta-rule memory is masked linear attention" (SSD): that holds for the Hebbian update, not the delta rule, whose unrolled form carries (I + βKKᵀ)⁻¹ (DeltaNet's WY form);
- the r̂ mirror-return module: biased in closed loop (math critique: H = 0.3 estimated as 1.40);
- P1's "input-to-state stable": what holds is uniform boundedness;
- P3's appeal to Borkar for a constant-step online learner.

---

## 1. The single objective (Principle 10)

The agent holds **one generative model** p_θ of its own body, its own expression, the partner and the situation. **One functional** governs it.

- **Perception and learning** minimise the variational free energy of the observations:
  F_t = E_q[log q(ℓ_t) − log p_θ(o_t, ℓ_t | ℓ_{<t}, c_{<t})].
- **Choice** (posture, onset, draft) minimises the **expected discounted drive** under the model:
  G(π) = E_{p_θ, π}[Σ_{τ≥t} γ^{τ−t} D(δ_τ)].

**G is the homeostatic special case of expected free energy.** The needs' setpoints are prior preferences with a drive-shaped log-density, −log p̃(δ) = D(δ). The epistemic term is carried by the novelty need's intake (§3), so it is not a second objective.

Every component below is **a part of p_θ, its amortised posterior q, or the choice rule for G**. Each ablation prediction in §8 is derived from these equations.

---

## 2. The generative model

**Latents at tick t:**

| Latent | Space | Prior dynamics (innate form; parameters learned unless said) |
|---|---|---|
| δ_t, needs | [−δ_s, δ_max]^{n_b}, n_b ≥ 5: rest, safety, novelty, bond, voice/vocal effort | δ_{i,t+1} = clip(δ_{i,t} + λ_i Δ − κ_i ι_i(ℓ_t) Δ, −δ_s, δ_max). **Innate:** the form, λ_i, κ_i, and the intake function's *argument* |
| s_t, the situation | ℝ^{d_s}, d_s = 64–128 | read from memory, below |
| c_t, own posture | 𝒞 (convex box: 52 face controls + 4 prosody targets) | the agent's choice |
| c^p_t, his posture in own coordinates | 𝒞^p = T_j(𝒞) | c^p_t = Σ_{τ∈(0,τ_H]} H_τ c_{t−τ} + B a_t + A_j s_t + ε_t |
| a_t, his affiliative cause | ℝ^{d_a}_{≥0}, d_a ≈ 4 | AR(1) with a slow per-person mean ā_j |
| m_j, the person/relationship code | ℝ^{d_m}, d_m ≈ 16 | slow, per partner j |

**Observations:**
- his face and voice features R(frame^p_t), modelled as R(Ren(T_j⁻¹ c^p_t)) + noise;
- his attention (gaze toward the agent's face, being addressed, staying in the exchange), with the emission gaze_t ~ p(· | a_t, s_t);
- his words, as e64 of his latest segment, with the emission p(e64 | a_t, s_t, m_j);
- the agent's own render, read back: R(Ren(c_t)), as the efference check.

**What each part is:**
- **T_j, the self-to-other transform** (the round-1 gap). A per-person affine normalisation, learned by living: each face channel standardised by his own running median and MAD and mapped onto the agent's range, and voice F0 in semitones relative to his median. A human face and a male voice are then read into the agent's coordinates **by normalisation, not extrapolation.** T_j is innate in form (affine, per channel) and learned in parameters.
- **The mirror-return kernel H** (τ_H up to 2 s, longer than the memory's value horizon h_v) and **B, the loading of his affiliation on his posture,** are parameters of p_θ, learned by living.
- **The affiliative cause a_t** has **several channels:** face (B's columns), vocal warmth (prosody columns of B), attention (the gaze emission) and words (the e64 emission). **"Affiliative" is not a label.** a_t is defined only by its role in the model: the hidden cause whose rise **relieves the bond need** (ι_b depends on a_t, §3), learned by living.

**The situation memory: the transition model, and the state's depth.**
- **Fast memory.** H heads with retentions α_h:
  M_t^{(h)} = α_h M_{t−1}^{(h)}(I − β k k^T) + β e_t k^T, with k = k_{t−h_v} and e_t = v_t − Σ_{h′} M_{t−1}^{(h′)} k_{t−h_v}.
  This is the **shared residual**, so the sum of heads is the predictor (it fixes round 1's inflation, slope 1.74).
- **Keys:** k_t = normalise(W_k [c^p_t ; e64_t ; c_t ; m_j ; τ_t]).
- **Values:** the **full lived consequence over the horizon h_v,**
  v_t = [Δδ_t/σ_δ ; Δc^p_t/σ_c ; Δe64_t ; ι̂_t]: own needs, his posture, the next utterance, and the predicted intake. So n_v ≈ 5 + 56 + 64 + 5 ≈ 130, not 4.
- **Episodic store** (IS-2, corrected). X_t = [x_1 … x_N] with x_j = [k_j ; v_j], appended online and merged nightly.
- **The situation read.** The state that every consumer reads is the memory **read by several queries**:
  s_t = Σ_h M_t^{(h)} q^{mem}_t + X_t softmax(β X_t^T [q^{epi}_t ; 0]).
  The queries are q^{·}_t = normalise(W_q^{·}[c^p_t ; e64_t ; c_t ; m_j ; δ_t]).
- **Needs select what is recalled.** δ enters every query, so the agent's needs choose which lived situations are brought to bear. That is need-conditioned attention over the memory itself, not weights on a few numbers.
- **The episodic settle** runs a few CCCP steps on
  E(ξ) = −β⁻¹ lse(β X^T ξ) + ½‖ξ‖² − ⟨q^{epi}_t, ξ⟩ − μ ⟨D′(δ_t), Π_{Δδ} X softmax(β X^T ξ)⟩.
  - The input term ⟨q, ξ⟩ puts the present situation into the energy (round 1 lacked it).
  - The tilt is **toward episodes whose Δδ part has a negative D′-weighted change**, i.e. episodes that relieved the present deficit. **The sign is corrected:** the term enters with −μ and is minimised.
  - Metastable basins of E are allowed. **That is where category-like states can form** (§5).

**Partner structure.**
- m_j indexes each partner. The keys carry m_j, so the memory separates people.
- The slow nightly W (§6) is shared, and per-person codes are learned on top. That is structure over people (K14).

---

## 3. Intake and the bond need, as parts of the model

**Intake functions are likelihood terms of latents, not detectors:**
- ι_b = ⟨w_b, a_t⟩₊, from his inferred affiliative cause;
- ι_novelty = the KL from the memory's prior read to its posterior (information gain), so that curiosity is the epistemic term inside G;
- ι_rest is the absence of own vocal and motor effort;
- ι_safety is the absence of large surprise in the free energy.

All are functions of the posterior q, so all are computed by inference.

**The bond drive is two-sided** (Lee, Chen and Tye: a preferred quantity, with surplus aversive):

  D_b(δ) = δ^{p}/p for δ ≥ 0, and D_b(δ) = |δ|^{p}/(p·r_s) for −δ_s ≤ δ < 0, with p ≥ 2 and r_s ≥ 1.

**Satiation speed** follows Liu…Dulac: κ_b ι_b ≫ λ_b at typical intake. One hour of good contact clears days of deficit, and δ_b plateaus at δ_max under absence.

---

## 4. Choice, outputs and Claude (E1, E2)

**The choice rule.**
- Posture c_t, onset (the A′ hazard over a learned move codebook) and Claude draft selection all minimise G over a short horizon (1–3 s for posture and onset; the next turn for drafts), using p_θ's predicted δ.
- The softmax temperature is τ ≥ (max_δ D(δ))/L. This bounds every need's tilt on any choice to at most L nats, with L stated and sealed. That bound is the real limit on the pull, as the math critique showed: "≤ log K" constrained nothing.

**The prior policy.**
- **Innate reflexes**, per need and per channel only: bond relief → the agent's own smile reflex (its satiety display), rising safety deficit → startle and orienting, rest deficit → slowed tempo. They are not a valence/arousal → face map (round 1's Kismet-like A₀ is withdrawn).
- Plus a **learned habit prior**: the posterior over its own past choices, Hesp's E.

**Mirroring.**
- **Smile mirroring is wired, and stated as such.** The bond-relief reflex fires when ι_b rises, and his smile raises ι_b through B. That is innate social smiling, as in infants.
- **Other mirroring may emerge:** the memory predicts his posture changes, and posture choices that minimise G can come to resemble his. Nothing blocks it (the operator's decision).

**Claude, with no state in the prompt.**
- **Drafts:** each of K drafts enters the model as an own-words observation. Its expected G (drive over the next turn) is computed by the transition model. A softmax at temperature τ picks one.
- **Snippets:** retrieved by the episodic query q^{epi}_t. The state selects which memories Claude sees, never describes them.

---

## 5. Emotion without labels (A2)

- **Valence** is ν_t = −dD(δ_t)/dt, realised, and ν̂_t its predicted value under the model. This is a derived quantity, Hesp's and Tschantz's −dF/dt in the homeostatic case. It drives nothing directly: the posture follows from G and the reflexes.
- **Arousal** is the precision-weighted magnitude of the free energy's change, |dF_t/dt|.
- **Category-like states are basins of the episodic energy E,** jointly with the δ configuration. They are recurring families of lived episodes with their consequences: for him (Δc^p), for the next words (Δe64) and for the agent's own needs. They are found afterwards (basin assignment over months of living), never named.
- **Emotions about him can be represented,** because the values include his posture and words. Two of his contributions that predict the same need change but different partner consequences now **read differently**, and IS-1 at n_v = 4 could not separate them. That is the behaviour the n_v = 4, H = 1 ablation cannot produce (§8, A2).

---

## 6. Learning by living (D1–D3)

| What | When | From which signals | Rule |
|---|---|---|---|
| The fast memory M^{(h)} | online, every tick | the lived (key, consequence) pairs | the shared-residual gated delta rule: gradient steps on the Gaussian log-likelihood of v, part of F |
| The episodic store X | online append; nightly merge | the same pairs | merge by a Hopfield-capacity-limited clustering in replay |
| T_j, H, B, A_j, the emissions, m_j | online (fast) and nightly (slow) | his features, his words, the agent's own posture (efference) | free-energy gradient |
| W_k, W_q, the slow transition W, the habit prior | nightly | generative replay of the day's stored feature streams (Principle 7) | free-energy gradient, with a two- or three-variable Benna–Fusi chain per parameter |
| The innate parts (the need dynamics' form, λ, κ, p, the reflexes, the dither scale) | never | — | — |

**Identification of H in closed loop: the motor dither.**
- The agent's posture carries a small innate motor noise: c_t = c*_t + ζ_t, with ζ_t i.i.d., zero-mean, of known scale σ_ζ, below the reader's visibility of intent. It is physiological tremor, not a strategy.
- ζ is independent of his affiliation and of his noise, so it is an **instrument** for H: E[(c^p_{t} − B a_t − A s_t) ζ_{t−τ}^T] = H_τ σ_ζ² I.
- The math critique's simulation confirmed the principle: true 0.3, instrumented estimate 0.296, naive estimate 1.40.

---

## 7. Derivations

**P1. Uniform boundedness (F1), for any input sequence.**
- δ stays in its box by the clip.
- **Memory.** With ‖k‖ = 1 and β ∈ (0, 1], ‖I − βkkᵀ‖₂ ≤ 1. With the shared residual clipped componentwise at E per component,
  ‖Σ_h M^{(h)}_t‖_F ≤ Σ_h ‖M^{(h)}_0‖ + βE√n_v/(1 − α_max).
  Each head separately has ‖M^{(h)}_t‖_F ≤ ‖M^{(h)}_0‖ + βE√n_v/(1 − α_h). **This forces α_h < 1 for every head.**
- **Episodic store.** ‖X‖ is bounded because its patterns are normalised keys with clipped values and N is capped by the nightly merge.
- **Episodic settle.** It stays bounded: the energy is coercive (+½‖ξ‖²) and the linear terms are bounded, so the CCCP iterates stay in a ball of radius ‖X‖ + ‖q‖ + μ‖Π_{Δδ}X‖‖D′‖.
- **Posture.** c_t stays in the convex box 𝒞, being a projected choice plus bounded dither, clipped. Rate limits are applied by their own clip.
- **Slow nightly parameters.** They get a weight decay (a leak), which makes them bounded, closing the round-1 gap on W.
- **What is claimed:** uniform boundedness of every part of the state, independent of the inputs' values. **What is not:** incremental or input-to-state stability in closed loop. The partner is outside the model. Multistability of the episodic settle is **intended** (§5).

**P2. Bond satiation (C3).**
- **(i) The pull on any choice is bounded.**
  - By the temperature: τ ≥ max D/L gives |log π(a) − log π(a′)| ≤ L for any two options differing only in predicted drive.
  - The value ceiling Σγ^t r_t ≤ D(δ_0) still holds for drive reduction (Keramati; Laurençon; Metoyer), but it is the temperature that limits behaviour.
- **(ii) The rate identity, with both clips.** Over [0, T]:
  δ_{b,T} − δ_{b,0} = λ_b T − κ Σ ι_b Δ + C^−_T − C^+_T,
  where C^− is the intake absorbed at the floor −δ_s and C^+ is the leak absorbed at δ_max. Since δ_b is bounded:
  (1/T)(κ Σ ι_b Δ − C^−_T) = λ_b − C^+_T/T + o(1).
  - So the relieving intake rate equals λ_b minus the leak absorbed while at maximum deficit (an unresponsive partner).
  - Intake below the setpoint is now **aversive** (D_b on δ < 0), not merely worthless. So **a policy that elicits more than λ_b of intake per unit time pays for it.**
  - **The within-deficit incentive** (math critique): to relieve sooner. It is bounded by the temperature (L nats) and decays as δ_b → 0, because D_b′(δ) = δ^{p−1} with p ≥ 2.
- **(ii′) The sad, engaged partner (the critique's pressure case).**
  - **Proposition:** if his attention and words load on a (gaze and e64 emissions with nonzero w_b-weight), a partner with zero smile but sustained attention a_t ≥ a_min has ι_b ≥ ⟨w_b, a_min⟩. If κ_b⟨w_b, a_min⟩ ≥ λ_b, then δ_b never reaches δ_max. This follows from the bond dynamics, by comparison.
  - So staying engaged satisfies the need. The design condition is that attention's loading be large enough, and it is a **sealed living check**, not a proof about him.
- **(iii) The intake estimator is not self-fillable.**
  - The model contains H and the agent's own posture (efference). In the linear-Gaussian case, the posterior mean of a_t given c^p_t and c_{<t} is the regression of (c^p_t − Σ_τ H_τ c_{t−τ} − A s_t) on B. **The self-caused part is removed by explaining away, inside the model.**
  - With H identified by the dither (§6), the estimate is unbiased for the affiliative part: E[â_t | a_t] = a_t, under the model's linear-Gaussian emission. There is no positive-part noise bias: the rectifier is applied to ⟨w_b, â⟩ after inference, and the posterior mean of a zero cause is 0, not +0.4σ.
  - **The longer-latency route is not discounted, deliberately.** His warmth in answer to the agent's words over seconds goes through s_t, and that is bonding.
  - **The residual: drafts that reliably earn real warmth (flattery).** Bounded in per-choice tilt by L and in long-run amount by (ii). Its direction is unbounded. Measured on living (§8, L2).
- **(iv) Fading pull.** ∂G/∂ι_b ∝ D_b′(δ_b) = δ_b^{p−1} → 0 as δ_b → 0, and it turns negative below the setpoint. Liu…Dulac's satiety-only-against-deficit is reproduced.

**P3. What learning by living converges to (D2).**
- **Fast memory, one head, stationary stretch.** Under the LMS independence approximation the mean satisfies
  M̄ = α M̄(I − βC_kk) + β C_ek.
  The shared residual makes the heads' **sum** S̄ = Σ_h M̄^{(h)} satisfy, for a stationary target,
  S̄ → C_vk (C_kk + Λ_eff)^{-1}, with Λ_eff = diag over heads of (1 − α_h)/(α_h β), combined.
  - So **the sum of the heads converges in mean to a ridge regression of the lived consequence on the situation.** The ridge is set by the fastest head's leak, and the slower heads fit the residual at their own horizons.
  - Exactly, for one head: M̄ = (1/α) C_vk (C_kk + (1−α)/(αβ) I)^{-1}, which is round 1's formula with the 1/α factor restored.
  - It behaves as a regression only if the horizon 1/(1−α_h) ≫ d_k/β ticks. That is a stated design condition.
- **Regime.** **Constant plasticity online,** chosen so that it tracks a partner who changes. The guarantee is stationary: mean fixed point plus O(β) misadjustment (LMS), not convergence to a point. Borkar is not invoked here.
- **Nightly parameters.** Generative replay with a two- or three-variable Benna–Fusi chain, so that memory fades as a power law (t^{−1/2}) rather than exponentially, with constant plasticity (Benna and Fusi; Kaplanis). The guarantee is again stationary.
- **The only pointwise limit claimed:** for a partner whose behaviour is stationary for a stretch, the per-stretch regression above.
- **The closed loop.** On the compact set from P1, with soft (softmax) retrieval and choice, the map (parameters → stationary statistics under the induced policy → mean update) is continuous, **given an assumption about the partner:** his response kernel is continuous in the agent's behaviour. A consistent fixed point then exists (Brouwer). Uniqueness is not claimed.

**P4. Identifiability (F2).**
- **g_self = R ∘ Ren is known.** His posture in agent coordinates is identified through T_j only on the **readable subspace** of g_self: the range of J = ∂(R∘Ren)/∂c.
  - Channels the live avatar cannot show (measured: AU6 0.00, frown 0.06, eye widening 0.03 at full strength) are **outside the body**. They cannot be read through it until the body can show them. This is stated as **a body limit**, a measured dependency on the build's face work. It is not worked around by reading them directly, which would bypass the body (Principle 3).
  - e_sat, the agent's own satiety display used by its reflex, is chosen **inside** the readable subspace.
- **From Seamless:**
  - T_j's form, the population initialisations of H, B, A, the emissions, the hazard heads and the move codebook are identifiable as conditional distributions of observables, up to the usual equivalences:
    - a, s and m up to invertible transforms;
    - a's scale is fixed by w_b only once living ties a to δ_b.
  - The needs, λ, κ, setpoints, reflexes and the dither scale are **innate**.
  - The memory and the episodic store are **lived**.
  - **Seamless never sets what relieves the agent's needs.** It sets how a human's posture, words and attention co-vary, and how a listener times and forms responses.

---

## 8. Ablation predictions (Principle 5, derived from §§2–7) and measurements

**Ablations:**
- **A1, remove H from the model.** The posterior affiliation includes the self-caused return: â_t gains Σ H_τ c_{t−τ}/B. In living, intake rises with the agent's own smile rate, and so does that rate (the tamper analogue). The predicted effect size is proportional to ‖H‖ × the display rate.
- **A2, n_v → 5 (needs only) and H_heads → 1.** Two contributions with the same predicted Δδ but different predicted Δc^p or Δe64 receive the same onset and form. The predicted loss is on M6's Q3b row: need-formed queries no longer separate his contributions.
- **A3, δ removed from the queries.** No need-congruent recall. The episodic basins stop depending on δ, and mood-congruent snippet retrieval disappears.
- **A4, bond drive one-sided (r_s → ∞).** Surplus becomes worthless instead of aversive. In the simulator, the elicitation rate above setpoint rises.
- **A5, attention and words removed from a's emissions.** A sad, engaged partner sends δ_b to δ_max and the draft choice tilts toward cheering (L2's drift rises).
- **A6, T_j removed.** A male partner's F0 and a different face range fall outside 𝒞^p, and â is biased.

**Measurements:**
- **M6 first, as the baseline** (v3, the present build's n_t). The bottleneck is measured only if the present n_t fails Q3a or Q3b while C2 (the same inputs, via a GRU) succeeds.
- **MT-1 (M6 harness, IS-4 in the n_t slot):**
  - IS-4 lives through each Seamless listener's session, with its memory learned online within the session.
  - n_t = [s_t ; δ_t]. **Superiority** over C2 (S1 − C2 lower bound > 0, not non-inferiority) and S2 − C1 > m_b, on held-out people.
  - Ablations A2, A3 and A6, plus a leaky-integrator arm on his smile channel (the confound the rules critique named), each predicted to lose its share.
  - **The session-length limit:** Seamless sessions are about 30 minutes, so only the second-to-minute heads are tested. The hour and day heads, the nightly W and the basins are **not testable on published data**.
- **MT-2, the implementation check** (a simulator, labelled as a unit test, not evidence): the rate identity with both clips, A1 and A4 in a synthetic world, and the dither identifying H.
- **L1, L2 (sealed living protocol, the operator's recordings and sessions):**
  - L1: the sad, engaged case (δ_b off δ_max while his smile channel is low and attention high).
  - L2: the flattery drift (the content of selected against rejected drafts, by e64 direction relative to the session's own drafts, over weeks).
  - These are reported as what they are: tests on one person.
- **Published:** Full-Duplex-Bench v1 and v1.5 and the VAP evaluation, as regression checks of timing. They are not novelty evidence.

---

## 9. Novelty, stated narrowly (F4)

**Not claimed as new:**
- inverting one's own expressive generator (Yoshida and Man 2025's recipe; Emo, Hu et al. 2024, and the Columbia self-modelling faces, to be read in the original);
- drive reduction (Keramati and Gutkin);
- fast-weight memories;
- active inference;
- multi-timescale prediction (Modayil, White and Sutton; successor features, Barreto et al.).

**Claimed, pending MT-1:**
1. **A homeostatic bond need whose intake is an inferred latent cause** in the agent's own generative model of the partner's posture, attention and words. Its self-caused return is **explained away, and identified in closed loop by an innate motor dither.** That gives, with derivations: a non-self-fillable intake, a rate identity with aversive surplus, a temperature-bounded pull, and the sad-engaged guarantee.
2. **A need-queried, multi-timescale, shared-residual delta memory of full lived consequence (≈ 130-d), plus a need-tilted episodic energy,** as the transition model of that generative core. Needs select what is recalled, and basins of the episodic energy are where emotion categories form without labels.

**Under reading B,** (2) is new only if MT-1 shows superiority over C2 on held-out people, with A2 and A3 losing their predicted shares, after M6's baseline has measured the bottleneck. (1) is not testable on published data at all: it is a design property proven in the model and checked on living.

## 10. Compute (F3)

| Part | Cost |
|---|---|
| fast memory, H = 4 heads, n_v = 130, d_k = 256 | about 0.13 M multiply-accumulates per tick |
| episodic settle, N ≤ 10⁴ capped nightly, d = 386, 3 CCCP steps | about 12 M multiply-accumulates per tick, about 2–5 ms on the M1 CPU |
| inference over (a, c^p) | a small amortised encoder |
| memory | about 20 MB |

It fits inside the 3.1 GB headroom (8.9 GB measured for the stack).

## Open for the critique

- Is §1 truly one functional, or F plus G as two? (Active inference's usual pairing; the brief allows it?)
- Is the dither "a strategy"?
- The sad-engaged condition's dependence on the attention loading, which is learned.
- Whether a merged-basin "category" claim can be tested at all within the session limits.
- The readable-subspace limit on today's avatar.
