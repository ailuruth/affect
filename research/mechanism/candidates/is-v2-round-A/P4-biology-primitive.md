# IS-v2 round A, P4 (biology outside the brain): Clonal Selection, an operation that consumes what it responds to, and an internal state built as an immune repertoire

Designer P4, new-primitive group. Field: biology outside the brain (immune memory, gene regulation, morphogenesis); the operation is taken from **adaptive immunity**. Written 2026-12-01 under 00-designer-brief.md, 00-primitive-addendum.md and both Addenda 2. Not read: any other candidate or critic file.

**Sources.** The immunology here is textbook material, not read in the original in this round: Burnet's clonal selection theory (1957); the two-signal model of lymphocyte activation (Bretscher and Cohn 1970; Lafferty and Cunningham 1975); MHC restriction (Zinkernagel and Doherty 1974); thymic positive and negative selection; affinity maturation in germinal centres; memory cells and the faster, larger secondary response; homeostatic competition for survival factors (IL-7, IL-15); antigen-driven expansion and contraction; antigen depletion by the response itself. Machine-learning and affect citations point to notes under research/mechanism/notes/, read by this project.

**Why immunity, of the three suggested areas.** Gene regulation offers the thermodynamic promoter model (a partition function over binding configurations), and morphogenesis offers reaction–diffusion patterning. Both are attractive, but neither does the three things this problem needs at once. Adaptive immunity is the one biological system that does all of them:
- it **learns by living for a lifetime** without forgetting what it needs (memory clones stay for decades while the repertoire keeps adapting);
- it tells **self from other** with the same receptors, and it reads the foreign only **as presented on the self** (MHC restriction);
- its responses **end themselves**, because the response removes the antigen that drives it.

The operation below is that mechanism written as a differentiable layer.

---

## §0 The operation: Clonal Selection (CS)

### 0.1 In one sentence

> **Score every clone against every antigen by affinity plus the clone's abundance. Share each antigen's finite amount among the clones and a free state (mass action). Secrete each clone's effector in proportion to what it caught. Grow each clone by what it caught, but only if it is co-stimulated. Remove what was caught.**

Attention is "score by a query, normalise over keys, mix values". CS is "score, **share a conserved amount** over clones, mix effectors, **grow the scorers** and **deplete the scored**". The weights of one step become persistent state (abundance), and the inputs are consumed by being read.

### 0.2 Objects and shapes

| Symbol | Shape | Meaning | Kind |
|---|---|---|---|
| R | M × d, unit rows r_i | clone receptors | parameter (learned; slow online drift, "maturation") |
| E | M × d_v | clone effectors (what a clone secretes when it captures) | parameter |
| Γ | M × K_kind | per-clone affinity offset for each antigen kind (other / self / need / danger) | parameter |
| ρ, μ | M each | per-clone growth and contraction rates (positive, via softplus) | parameter |
| a | M (×(1+K_need) components, §0.3 step 4) | log-abundance of each clone | **fast state** |
| m | same as a | memory baseline (where a contracts back to) | **slow state** |
| τ | M, in [0, 1] | anergy (tolerance) of each clone | state |
| pool 𝒫 = {(x_j, g_j, k_j)}, j = 1..L | L × d, L, L | antigen vectors, amounts g_j ≥ 0, kinds | **state** (a consumable buffer) |
| new antigens | n_new × d with amounts u ≥ 0 and kinds | this tick's input | input |
| need/danger antigens | part of the pool, kind need or danger | co-stimulation | input/state |
| output y, z, f | d_v, d_v, L | secretion, population code, free (unbound) fraction per antigen | output |

Typical sizes in this design: M = 4,096, d = d_v = 128, L = 256, n_new ≈ 8, tick Δ = 100 ms.

### 0.3 The equations (one tick)

Write n_i = e^{a_i} (abundance) and κ_k, ν_k, θ for innate per-kind clearance, decay and threshold.

**Step 1, affinity.** K_ij = exp(β⟨r_i, x_j⟩ + Γ_{i,k_j} − θ).

**Step 2, mass-action sharing (quasi-steady binding with antigen depletion).** For each antigen j:

  Z_j = 1 + (1/V) Σ_l n_l K_lj,  c_ij = g_j · (n_i K_ij / V) / Z_j,  f_j = 1/Z_j.

Equivalently, c_{·j} / g_j = softmax over {∅, 1, …, M} of logits {0, a_i + log K_ij − log V}. **The softmax runs over clones, per antigen, with a null "unbound" option, and log-abundance enters as an additive bias.** It follows that Σ_i c_ij + g_j f_j = g_j: **no antigen is ever bound twice** (conservation).

**Step 3, the two signals.** Per-cell capture of foreign antigen (signal 1) and co-stimulation (signal 2):

  s_i = Σ_{j: k_j = other} g_j K_ij / (V Z_j)   (= Σ_j c_ij / n_i),
  σ_i^D = Σ_{j: danger} g_j K_ij/(V Z_j),  σ_i^{(k)} = Σ_{j ∈ need k} g_j K_ij/(V Z_j),  s_i^{self} = Σ_{j: self} g_j K_ij/(V Z_j).

**Step 4, growth with need licensing.** The log-abundance has a base component and one component per need k = 1..K_need:

  a_i = a_i^0 + Σ_k ℓ(δ_k) a_i^k,  ℓ(δ) = δ/(δ + δ_½), so ℓ(0) = 0,

where δ_k ≥ 0 is the total amount in need k's pool (§4). The updates are:

  a_i^0 ← a_i^0 + Δ[ ρ_i (1 − τ_i) h(s_i) (c_0 + σ_i^D) − μ_i (a_i^0 − m_i^0) − γ_N log₊(N/N*) ],
  a_i^k ← a_i^k + Δ[ ρ_i (1 − τ_i) h(s_i) σ_i^{(k)} − μ_i^k (a_i^k − m_i^k) ],

with h(s) = s/(s + s_½), N = Σ_i n_i, a niche size N*, and each a clipped to [a_min, a_max].
- **The two-signal rule.** A clone expands only on the product of antigen capture (h(s_i)) and co-stimulation (tonic c_0, danger, or a need).
- **Niche competition.** The term γ_N log₊(N/N*) bounds the total population.
- **Need licensing.** The need-k component of every clone counts **only while need k is unmet** (factor ℓ(δ_k)).

**Step 5, consumption.** For every antigen j:

  g_j ← g_j − Δ κ_{k_j} Σ_i c_ij − Δ ν_{k_j} g_j,

with Δ(κ + ν) ≤ 1, so g_j ≥ 0. **Need and danger antigens have κ = 0**: clones read them but cannot consume them (§4.3 says why). New antigens enter the free slots with amounts u. When the pool is full, the slot with the **least remaining amount** is evicted. So the pool keeps what has not been dealt with and forgets what has.

**Step 6, output.**
- **Secretion:** y = Σ_i (1 − τ_i)(Σ_j c_ij) E_i / (ε + Σ_{i,j} c_ij).
- **Population code** (what the repertoire is primed for, even with no antigen present): z = Σ_i softmax(a)_i E_i.
- **Free fractions:** f.

**Step 7, anergy (tolerance).** τ_i ← τ_i + Δ[ η_τ (1 − τ_i) h(s_i^{self}) (1 − h(σ_i^D)) − ε_τ τ_i ]. A clone that keeps binding **self** antigen without danger becomes unresponsive. This is Bretscher and Cohn's "signal 1 without signal 2", restricted to the self kind.

**Step 8, memory.** m_i^0 ← m_i^0 + Δ[ η_m (a_i^0 − m_i^0 − θ_m)₊ − ε_m (m_i^0 − m_base) ], and the same for each m^k. A strong expansion raises the baseline the clone contracts back to. In nightly consolidation, m becomes a Benna–Fusi chain (§5).

**Step 9, maturation** (adaptive layer only; online; top-k clones by capture). For the other kind:

  r_i ← normalise( r_i + η_r (1 − τ_i) Σ_{j: other} (c_ij / (n_i + n_0)) (x_j − ⟨r_i, x_j⟩ r_i) ).

This is somatic hypermutation with selection, written as a capture-weighted tangent step: a clone's receptor moves toward what it actually caught.

**The compact form**, for one antigen kind and ignoring licensing, anergy and memory:

  C = diag(g) · softmax_{clones∪∅}(a 1ᵀ + βRXᵀ − θ)ᵀ  (L × M),
  y = Eᵀ Cᵀ 1 / (ε + 1ᵀC1),
  a ← a + Δ[ρ ⊙ h(Cᵀ1 ⊘ e^a) ⊙ σ − μ ⊙ (a − m)],
  g ← g − Δκ C1.

### 0.4 Properties that follow from the equations

- **(P0.1) Conservation.** 0 ≤ Σ_i c_ij ≤ g_j. The total ever cleared from antigen j, Σ_t Δ κ Σ_i c_ij, is at most the amount that entered. **The response to an input is bounded by the input's amount, whatever the weights.**
- **(P0.2) Boundedness.**
  - g_j ≤ u_max/ν + g_max⁰.
  - The a's are clipped.
  - N ≤ N* · exp(ρ_max(c_0 + σ_max)/γ_N) once the niche term dominates. This bound needs a ≥ a_min for one step and is trivial with the clip.
  - y and z are convex combinations of effector rows, so ‖y‖, ‖z‖ ≤ max_i ‖E_i‖.
- **(P0.3) Locality of plasticity.** ∂(anything)/∂r_i and ∂/∂E_i pass only through c_{i·} and softmax(a)_i. A clone that caught nothing and is not abundant gets an exponentially small gradient. **Learning a day of new experience moves only the clones that responded to it** (§5.4).
- **(P0.4) Competitive exclusion.** Take two clones on one antigen with K_1 > K_2, equal rates, and no saturation. Then d(a_1 − a_2)/dt = ρσ(h(s_1) − h(s_2)) > 0, while both share 1/Z_j. **The better binder takes the antigen**, and the loser contracts to its memory baseline. This is explaining-away by a shared, finite resource rather than by a learned inhibition.
- **(P0.5) Secondary response.** Under constant capture, the time for clone i to reach a working abundance n* from its baseline is t* ≈ (log n* − m_i)/(ρ_i h(s_i)σ_i − μ_i). **Each unit of memory baseline shortens the response by 1/(ρhσ − μ)**, selectively for that clone's pattern.
- **(P0.6) Exact need gating.** If δ_k = 0, then ℓ(δ_k) = 0, σ^{(k)} = 0, and need k's components (a^k, m^k) enter nothing that is computed. This is the satiation property of §4.

### 0.5 Cost

- **Time per tick:**
  - affinities for new antigens only, O(M·d·n_new) (old affinities are cached until a receptor changes; maturation re-scores only the top-k clones, O(k·d·L));
  - sharing and consumption, O(M·L);
  - growth, anergy and memory, O(M·(1 + K_need));
  - outputs, O(M·d_v).
  - At M = 4,096, d = 128, L = 256, n_new = 8 this is about 4 M + 5 M + 1 M multiply-adds: **about 10 M MAC per tick**.
- **Memory:**
  - parameters O(M·(d + d_v + K_kind + 4));
  - state O(M·(1 + K_need)·2 + M + L·(d + 2)).
  - At these sizes: 1.1 M parameters and about 90 k state numbers per layer.
- **Training** is a non-linear recurrence, so there is no associative scan. It runs sequentially over ticks, parallel over the batch and over M·L (§0.7).

### 0.6 What it computes that attention or a recurrent update does not (concrete)

1. **"Respond to each thing once, in proportion to its size."**
   - The partner asks a question: an antigen x_Q with amount 1.
   - **Attention keyed on x_Q** returns the same response at every tick while x_Q is in the window. "Already answered" must be learned as a separate state.
   - **In CS**, once clones capture x_Q, the amount g_Q falls. The total response is ≤ 1 by P0.1, and the pull ends.
   - If **no** clone binds it (an unfamiliar thing), g_Q stays in the pool: it stays **pending**, and it feeds the free fraction f_Q, a novelty signal.
   - Unanswered things persist and answered things vanish, by a conservation law, not a learned gate.
   - The same holds for laughs: one joke gives one laugh-sized response, and a second joke gives another.
2. **"Recognise faster the second time, for this pattern only, days later."**
   - Attention's context is gone after the window.
   - A recurrent state can learn this only if training made it.
   - In CS it is structural (P0.5), per clone, and independent across M patterns: M separate baselines, each raised only by its own expansions.
3. **Selection by integration with hysteresis.**
   - Among M candidate readings of a slowly evolving situation, the one that **keeps** capturing wins exponentially (replicator dynamics on a), and it stays ahead after the evidence pauses, until contraction.
   - Attention re-decides from scratch each step.
   - A gated linear recurrence (SSM, DeltaNet) adds evidence linearly and cannot express exclusion over a shared, finite input.
4. **The two-signal AND with tolerance.**
   - A clone grows only on the coincidence of an exteroceptive pattern and an internal signal (a need or danger).
   - The same clone **becomes unresponsive** to patterns it sees only in self-generated input.
   - The result is a learned, per-pattern habituation to reafference, without a separate comparator.

### 0.7 How it is trained

- **Gradients:** all steps are smooth, since affinity is exponential, sharing is a softmax with a null, growth is in the log domain, and the clips are straight-through or softplus-smoothed. Backpropagation through time runs in chunks of 64 s (640 ticks), carrying the state across chunks with a stop-gradient (truncated BPTT).
- **A fused kernel** (Triton on the GPU, Metal or MLX on the M1) does steps 2–8 per tick in one launch. The per-tick work is a batched (B × M × L) softmax plus elementwise updates.
- **Special estimator for slow rates.** The per-clone rates (μ_i, η_m, ε_m, ρ_i) shape minutes-to-days behaviour, which 64-s BPTT cannot see. Their gradients use **diagonal real-time recurrent learning** (each clone's sensitivity ∂a_i/∂θ_i carried forward as one extra number per clone per rate; the cross-clone terms through Z_j and N are dropped). This is cheap (O(M) per rate) and is applied on long sequences built from one person's Seamless sessions in a row (§7).
- **Discrete events** (clone birth and death, maturation of receptors outside the loss) are not differentiated. They are population moves done nightly (§5), as continual backprop reinitialises units ([Dohare 2024](../../notes/dohare-2024-loss-of-plasticity.md)).

### 0.8 Failure modes (of the operation as such)

| Failure | What happens | Built-in counter |
|---|---|---|
| Monoculture | one clone takes every antigen; the population code collapses | niche competition; a per-clone cap a_max; an entropy floor on softmax(a) in training |
| Dead clones | receptors that never bind anything | nightly bone-marrow replacement (§5.2) |
| Autoimmunity loop | the agent's own output is re-presented and expands the clones that made it (a self-exciting loop) | self kind → anergy (step 7); Γ_{i,self} learned; the reafference forward model (§3.3) |
| Chronic inflammation | an antigen nothing can clear keeps expansion high | decay ν; niche bound. For need antigens it is wanted: an unmet need **should** keep its licence (§4) |
| Antigen hoarding | slots never freed, pool saturated with junk | least-amount eviction; ν > 0 |
| Gradient blow-up through exp(a) | large abundances, steep softmax | log-domain updates, clipping, β learned with an upper bound |
| Granularity | M discrete clones; a pattern between clones is a mixture | the mixture is the representation (y, z are convex combinations); M large; stacking (§1.2) |

---

## §1 The state (item 1)

### 1.1 Overview

The internal state is **an immune system in the agent's own body coordinates**: two CS layers (innate and adaptive), a consumable antigen pool, need pools with shape, a simulated repertoire of the partner on the agent's own clones, per-person memory, and a presentation stage that turns everything perceived into "peptides on self".

```
  his face/voice/gaze --T_j--> presentation Π (own-body coords) --Enc_body--> antigens (other)
  my executed face/voice --------------------------------------Enc_body--> antigens (self)
  his words (STT) / my drafts --Enc_text--> antigens (other / self)
  innate danger detectors (loudness step, looming) -----------------------> antigens (danger)
  need pools (bond, rest, novelty, safety), each a set of shaped slots ----> antigens (need)
                                   |
                     CS-innate (M₁ = 1,024): fixed receptors, no memory
                                   |  secretion y₁ re-presented as antigens (kind: danger/other)
                     CS-adaptive (M₂ = 4,096): maturation, memory, anergy, need licensing
                       own repertoire a  and  simulated partner repertoire ã (same clones)
                                   |
              readouts: face (52), prosody (4), timing (VAP 256 + backchannel/laugh hazards)
              Claude coupling: draft recognition, snippet recall (no state in the prompt)
```

### 1.2 Components, sizes, innate or learned

| Part | Size | Innate | Learned (from what) |
|---|---|---|---|
| Presentation Π_j (his features → the agent's control space, restricted to the readable row space of the agent's own render-and-read loop) | 52 face + 4 prosody + 4 gaze/head → 60 | the restriction to what the agent's body can show (MHC restriction); T_j normalisation form | the amortised inverse G of Read∘Render (on renders); T_j per person (by living) |
| Enc_body (own and presented body states → antigen vectors) | ~2 M params; a 1-s causal conv-SSM over 60-d control trajectories → 128 | — | Seamless, end to end |
| Enc_audio (his voice, when not masked) | ~8 M; over Mimi or log-mel frames | own-speech mask | Seamless |
| Enc_text | frozen small sentence encoder → linear 128 | — | the linear map only |
| CS-innate | M₁ = 1,024 clones; receptors fixed after training | no maturation, no memory, no licensing (form) | Seamless pretraining |
| CS-adaptive | M₂ = 4,096 clones × (1 base + 4 needs) abundance components | the CS equations, the two-signal rule, the licence ℓ, niche, the clips | R, E, Γ, rates (Seamless); a, m, τ, R drift, births (living) |
| Simulated partner repertoire ã, m̃ | M₂ × (1 + 0) | same clones, same equations | state only |
| Antigen pool | L = 256 slots × 128 | kinds; eviction rule; κ, ν per kind | contents |
| Need pools | bond 16 slots, rest 4, novelty 4, safety 4 (each a form vector b_l and an amount δ_l ≥ 0) | leak rates λ, caps, satisfier **seed forms** (bond: own Duchenne-like smile, laugh prosody, mutual gaze, warm prosody, in own control coordinates) | the bond forms mature by living within a ball around the seeds (§4.4) |
| Per-person memory | M₂ × 5 per known partner | — | living |
| Readouts | ~6 M | physical limits (ranges, slew rates), reflexes (startle → blink/orient, viseme lip-sync) | Seamless behaviour of the person in the agent's role |
| Reafference forward model F | ~2 M | — | Seamless (§3.3) |

- **Parameters:** about 25 M in total (encoders 12 M, CS layers 2 M, readouts 6 M, F and G 4 M).
- **State:** about 120 k numbers per tick. The abundance and memory components alone are 4,096 × 5 × 2 = 41 k; the pool is 33 k; the simulated repertoire 8 k; plus encoders' states.
- **Effective dimensionality** is measured, not claimed (§9.5). The population code softmax(a) lives on a 4,095-simplex.

**Innate** (the forms of things, physical limits and reflexes only):
- mass-action sharing;
- the two signals;
- consumption by kind;
- need pools as leaking pools cleared by intake, with their seed forms;
- presentation through the agent's own body;
- the physical limits and reflexes.

No emotion variable, label or category is innate.

**Learned from Seamless:**
- what the clones recognise (R) and secrete (E);
- the clones' timescales;
- the encoders;
- the readouts;
- F and G.

**Learned by living:**
- which clones are expanded, primed (m), tolerised (τ), born or retired;
- receptor drift;
- per-person baselines and memories;
- the bond satisfier forms.

---

## §2 How emotion emerges (item 2)

No variable is called an emotion. What the CS dynamics produce, and what is proposed as the affective structure, are these:

1. **Episodes are clonal bursts.** A situation (his laugh after a pause; a sharp interruption) is captured by some clone family. The family expands, secretes (face, voice, timing through the readouts), clears the antigen, and contracts to its memory baseline. The time course is an immune response curve:
   - onset latency set by the memory baseline (P0.5);
   - peak set by antigen amount and co-stimulation;
   - decay set by μ;
   - a refractory period where anergy grew.
   
   **Feelings as episodes with onset, peak, linger and refractoriness come from the operation, not from a design choice.**
2. **Mood is the memory landscape m.** It changes the starting point of every burst: which families answer quickly, and which are slow. It moves over hours to days.
3. **Temperament is the repertoire itself:** which receptors exist, at what baselines, how tolerant.
4. **Need-coloured states.** When need k is unmet, its licensed components a^k add to every clone, so the same situation is answered by a different family mixture. "The same joke lands differently when lonely" is a change of the population code by the licence ℓ(δ_k).
5. **Valence and arousal are readouts, not variables.**
   - **Valence:** ν_t = −d/dt Σ_k D_k(δ_k) with D_k(δ) = δ²/2 summed over the need's slots. It is drive reduction (Keramati and Gutkin; Laurençon; Atzil and Gendron: valence as deviation from, or regaining of, allostasis).
   - **Arousal:** the clonal turnover rate α_t = Σ_i n_i |Δa_i| / N.
   - Both are measurements for analysis and for Claude-side naming. Nothing in the dynamics reads them.

**How the regions are found** (all label-free):
- **Population-code trajectories.** Run held-out Seamless and lived sessions, and record softmax(a_t) and (a^k_t)_k. Embed with the Hellinger (Fisher–Rao) distance on the simplex, and cluster *bursts*, not frames: segment at expansions above threshold and describe each burst by its family profile, peak, duration and licence mixture.
- **Slow points of the closed loop.** Clamp the antigen inflow to a stationary typical stream, or to zero, and find states where ‖CS(state) − state‖ is minimal: the "resting repertoires". Linearise around them and read the time constants ([Smith, Linderman and Sussillo, JSLDS](../../notes/smith-linderman-sussillo-2021-jslds.md); [Maheswaranathan 2019](../../notes/maheswaranathan-2019-line-attractor-sentiment.md)).
- **Information-bottleneck categories.** The softmax over clones is already a soft categorical code. Burst families can be compared with the [Pang and Wu](../../notes/pang-wu-2021-symbol-vector-coupling-ebm.md) style of label-free category discovery.

**How they are shown to be affective** (no classifier, and the Seamless emotion files are on the project's denylist and are never read):
- **(a) Need dependence.** A burst family counts as affective only if its occupancy depends on the need pools beyond a shuffled-need null, the IS-9 criterion carried over.
- **(b) Coupling to the partner's body beyond surrogates.** Bursts are time-locked to his presented AU events (FAUValue AU6 and AU12 onsets, laughs from prosody) above a phase-randomised surrogate.
- **(c) Valence-sign consistency.** Families whose occupancy predicts ν_t > 0 against ν_t < 0, across people.
- **(d) Lesions.** Removing a family (setting its a to a_min) changes face, voice and timing outputs in the direction the readouts predict.
- **(e) The operator's live judgement** of what appears, which the fourth decision makes first.

---

## §3 Reading the partner through the agent's own body (item 3)

### 3.1 Presentation: the other is seen only as a peptide on self

His raw features φ^p_t (52 ARKit-like blendshapes from the live face reader, prosody, gaze and head pose) are processed in three steps.

1. **Normalised by his own long-run baseline T_j:** per channel, (φ − median_j)/MAD_j over all his past sessions, consolidated nightly, with a population prior for the first 30 minutes; F0 in semitones relative to his long-run median. *(Carried constraint: per-person baseline.)*
2. **Mapped into the agent's own control space:** ĉ^p = G(φ̃^p). Here G is an amortised inverse of the agent's own render-and-read loop Read∘Render. It is trained on renders of the agent's own avatar, so ĉ^p is "the controls I would have to set to look like that".
3. **Restricted to the row space of J = ∂(Read∘Render)/∂c:** the part of his signal the agent's own body could reproduce and see. Today that is mostly the mouth smile; it widens with the face work (D173).

What remains is embedded by **the same encoder that embeds the agent's own executed body**: x^p = Enc_body(ĉ^p) with kind *other*, and x^s = Enc_body(c_t) with kind *self*. The two kinds differ in two places only:
- the per-clone kind offset Γ_{i,k}, the learned gain asymmetry that keeps self and other apart in a shared mechanism ([Gallese 2014](../../notes/gallese-2014-bodily-selves-embodied-simulation.md));
- the anergy rule, which only self can trigger.

**Consequences.**
- **A clone that answers the agent's own smile in a relief context answers his presented smile.** This is embodied simulation as shared receptors ([Kilner, Friston and Frith 2007](../../notes/kilner-friston-frith-2007-predictive-coding-mirror.md): one forward model, no separate inverse model).
- **What the agent's body cannot do, it cannot see** (MHC restriction as a blind spot; §10). This also reproduces [Rychlowska 2014](../../notes/rychlowska-2014-blocking-mimicry-smiles.md)'s finding in structural form: block the shared encoder's access (a lesion of Π), and distinctions that rest on it vanish.

### 3.2 Inverse reading: the partner's repertoire simulated on the agent's clones

The agent runs a second abundance vector ã on **its own clones** (the same R, E and rates), with the roles swapped:
- his presented body states enter as *self* antigens;
- the agent's own body states enter as *other* antigens.

ã is "the repertoire I would have if I were the one showing what he shows". It is the agent's own generative mapping inverted by running it from his side (the Yoshida and Man principle, realised by re-use rather than by a separate inference network).

- **Readouts are shared.** The prediction of his next presented state is the agent's **own** motor readout applied to ã, then presented. This is trained on Seamless (§7, L_partner). A model that predicts him well must therefore have clones whose secretions, from his side, make his body. Reading him is done with the agent's own expressive model.
- **Attunement** is a measurement, not a variable: the Hellinger overlap between softmax(a) and softmax(ã). Synchrony and mirroring are not prevented. They emerge where the shared clones are co-driven.
- ã has no need pools of its own. His needs are not modelled as quantities (§10).

### 3.3 Reafference: what of him is a reflection of me

A forward model F (trained on Seamless) predicts his presented state from **the agent's own recent output only** (the last 1 s of c and prosody):

  x̂^p_t = Enc_body(F(c_{t−10..t})).

x̂^p enters the pool as a **self** antigen with the amount of the predicted reflection. Clones that bind his reflection of the agent thus bind it as self and grow anergic to it (step 7). The bond intake (§4) also uses the reflection-residual of his signal (§4.2).
- **The own-voice echo:** while the agent speaks and for 300 ms after, his voice channel is **not presented at all**. Its amounts are u = 0, so it neither enters the pool nor counts as presence or intake. *(Carried constraint: the own-voice echo is masked.)*

---

## §4 Needs as structure, the satiable bond need, and the carried constraints (item 4)

### 4.1 A need is a leaking pool of shaped deficit antigens

Need k has slots l ∈ 𝓛_k, each with a form b_l ∈ ℝ^d (in antigen space) and an amount δ_l ∈ [0, δ_max]. Its dynamics per tick:

  δ_l ← min(δ_max, δ_l + Δλ_l − Δ ι_l),  ι_l = κ_I π_t δ_l Σ_j q_j K^I(b_l, x_j) / (1 + Σ_{l'∈𝓛_k} δ_{l'} K^I(b_{l'}, x_j)),

where:
- λ_l is an innate leak;
- K^I(b, x) = exp(β_I⟨b, x⟩ − θ_I) is the same mass-action kernel;
- q_j is the intake-eligible amount of the presented antigen j;
- π_t is a presence gate.

The intake is **mass action between the deficit and the satisfier**. Like CS step 2, it cannot clear more than is there: Δι_l ≤ δ_l when Δκ_I ≤ 1. Each slot is cleared by what matches its form.

**The four needs:**

| Need | Slots | Leak λ (innate) | Satisfier (what clears it) |
|---|---|---|---|
| **Bond** | 16. Forms: own Duchenne-like smile, own laugh prosody, mutual gaze, warm prosody (low F0 range, breathy), and variants; seeds in own control coordinates, matured by living (4.4) | sets a half-day to empty-to-full scale, with a plateau at δ_max ([Liu…Dulac 2025](../../notes/liu-dulac-2025-hypothalamic-social-need-satiety.md): the need plateaus; reunion satiates within an hour) | **his presented, reflection-residual signals** (other kind), gated by presence |
| Rest | 4 | ∝ the agent's own speaking effort (voice energy × time) | its own silence and listening time |
| Novelty | 4 | constant | the **free fraction** of other-kind antigen: Σ_j g_j f_j, what no clone could bind |
| Safety | 4 | the danger antigens' amounts (innate detectors: loudness steps, looming face scale) | elapsed calm (danger pool empty) |

**The deficit has a shape.** A partner who smiles but never warms his voice clears the smile slots and leaves the warm-voice slots. The need is a distribution over kinds of affiliation, not a scalar.

The pools are **presented to CS-adaptive as need-kind antigens** (vector b_l, amount δ_l). Clones that bind them get co-stimulation σ^{(k)} (step 3). So **an unmet need selects which clones expand when the situation is seen**: it biases perception, recall, expression and timing toward the families that bind the deficit's forms. That is how a need becomes structure in the whole state: a K_need × M field of co-stimulation, licensed components a^k, and need-tagged memories m^k, all running on the deficit's shape.

### 4.2 Bond intake, with the carried constraints

q_j = 1[k_j = other ∧ j from the face, voice or gaze channels] · max(0, g_j − ĝ_j^{refl}).

Here ĝ^{refl} is the amount of the self-kind reflection antigen x̂^p that matches x_j (§3.3). Gate and masks:
- **Presence gate π_t** *(carried: bond intake only while present)*: a face detected with confidence ≥ 0.5 and landmark-motion variance above the reader's noise floor in the last 2 s, or his voice activity in the last 5 s.
- **Own-voice mask** *(carried)*: his voice is masked while the agent speaks + 300 ms.
- **Per-person baseline** *(carried)*: everything is in T_j-normalised units (§3.1), so "warm" means warm for him.

### 4.3 Why clones may not consume need antigen

If clone capture cleared need pools (κ_need > 0), the agent's own internal response would satisfy its needs: a "self-soothing" loop, the saccharin failure ([Keramati and Gutkin 2014](../../notes/keramati-gutkin-2014-homeostatic-rl.md), Eq. 10). So κ_need = 0 is an innate form: **only the world, through presentation, clears a need.**

### 4.4 The satisfiers are learned from by living, inside a ball

The bond forms b_l start at the innate seeds and mature online, by the same capture-weighted tangent step as receptors (step 9), driven by **his** eligible antigens that cleared slot l:

  b_l ← normalise(b_l + η_b ι_l (x̄_l − ⟨b_l, x̄_l⟩ b_l)),  then project onto the cap ⟨b_l, b_l^{seed}⟩ ≥ cos ϑ_max.

Here x̄_l is the intake-weighted mean of what cleared slot l, and ϑ_max is innate (e.g. 35°). The agent learns **his** smile, **his** laugh and **his** warm voice. It cannot drift to "anything he does a lot", because the cap keeps each form near what its own body shows when relieved.

### 4.5 Satiation as a property of the structure (derivations)

- **(S1) The pull fades to exactly zero at satiation.** If the bond pool is empty (δ_l = 0 for every l ∈ 𝓛_bond), then:
  - ℓ(δ_bond) = 0, so every a^bond_i is multiplied by 0 in a_i;
  - σ^{(bond)}_i = 0, since its antigen amounts are 0;
  - need-tagged memory m^bond enters only through a^bond.
  
  So the outputs y, z, the readouts, draft recognition and snippet recall do not depend on the bond need's history at all. **Need k's effect on behaviour is exactly zero at satiation**, structurally, by the licence, and with no lag: the licensed component switches off with ℓ, not with μ. What is kept, a^bond and m^bond, is latent priming. It returns when the deficit returns and makes the next seeking response faster (P0.5). This is the hunger-primes-food-memory pattern, and the reason the bond need gets "learned from by living".
- **(S2) Surplus is worthless.** δ_l ≥ 0 is a floor, and intake at δ_l = 0 is 0 (the mass-action factor δ_l). No state or output rewards intake beyond the setpoint.
- **(S3) The rate identity** *(carried: relieving intake ≤ leak in the long run)*. Per slot, Σ_{t<T} Δ ι_l = δ_l(0) − δ_l(T) + λ_l T − C_l(T), where C_l ≥ 0 counts the mass lost at the cap. So the long-run intake rate is (1/T)Σ Δι_l ≤ λ_l + δ_max/T → **≤ λ_l, whatever he does and whatever the agent does.**
- **(S4) Nothing maximises his expressions.** No learned component has his expressions, intake, ν or any relief quantity as a target or sample weight:
  - the readouts are trained by the likelihood of the human's behaviour in the agent's role on Seamless (§7);
  - the partner model is trained by the prediction likelihood of his presented signal ("knowing", which L25 as narrowed permits);
  - there is no reinforcement learning, no planning on predicted affiliation, and no draft score from predicted expressions (§6.3).
  
  Even if the intake estimator were biased by his reflections (the residues in §10), **nothing optimises toward the bias**: a biased estimator changes how fast the pool empties, and by S1 an empty pool has no pull. Combined with S3, the bond need can at most drive behaviour while its pool is non-empty, and it can at most absorb λ_bond of affiliation per unit time.
- **(S5) What the bond need does to behaviour, and from where it learned it.**
  - In Seamless pretraining the bond pool runs on each participant from their partner's presented signal, with the same innate leak and intake. Its licensed components then help predict the human's behaviour in the agent's role.
  - So whatever people do differently after a stretch of partner coldness (lean in, ask, soften, or withdraw) is what the licensed components can learn to express.
  - This is cloned from humans, bounded by data, and zero at satiation (S1).
  - Stated weakness: Seamless sessions are 2–10 min with mostly strangers, so the deficit range seen in training is narrow (§10).

---

## §5 Learning by living, built into the core (item 5)

### 5.1 Online, during conversation (every tick; all inside the CS equations)

| What changes | Rule | Timescale |
|---|---|---|
| Abundances a, ã | step 4 | 0.3–30 s |
| Antigen pool | steps 5, eviction | 0.1–20 s |
| Anergy τ | step 7 | seconds to hours |
| Memory baselines m^0, m^k (fast stage) | step 8 | minutes to hours |
| Receptor maturation (top-16 clones per tick, CS-adaptive only) | step 9, with η_r scaled by plasticity p_i (5.4) | per encounter |
| Prediction effectors E^pred (the part of E used for predicting him, not the motor part) | local delta rule: E^pred_i += η_e (Σ_j c̃_ij / Σc̃) · err_t, where err_t is the presented prediction error of his next state | per tick, sparse |
| Bond satisfier forms b_l | §4.4 | per intake |
| Per-person baseline T_j | running median and MAD (P² estimator), consolidated nightly | session |

- **E is split** into E^mot (read by the motor readouts; changed only nightly, with Seamless replay) and E^pred (read only by the partner prediction).
- Behaviour changes by living because **which clones are expanded, primed, tolerised and how their receptors sit** changes. The motor map itself changes only slowly, under replay. This keeps online behavioural drift a matter of selection over learned options, not a rewrite of the motor map.

### 5.2 Nightly ("germinal centre and bone marrow")

From the day's stored **feature streams only** (Principle 7):
1. **Replay training.** Replay the day through the full model with the same losses as pretraining (§7): L_partner on his lived signals, L_reaff, and the population regularisers. Mix in Seamless at ratio r_n (generative-replay mixing: r_n = 1/n gives joint training over everything lived; [Shin 2017](../../notes/shin-2017-deep-generative-replay.md)). **L_self is trained on Seamless only**, never on the agent's own executed outputs: self-cloning its own behaviour would be a habit loop.
2. **Selection.** Clones that captured a lot of the day's antigen get full-rate gradient steps. Others are nearly frozen by locality (P0.3) and by p_i (5.4).
3. **Births.** Cluster the day's antigen that stayed **unbound** (high free fraction, the novelty the repertoire could not answer). Seed new clones at the cluster centroids. Each new clone **divides from its nearest parent**: it copies E, Γ and the rates, and gets a baseline a slightly above m_base.
4. **Deaths.** Retire clones with low use over 14 days **and** low memory (m^0 ≈ m_base, all m^k ≈ m_base). Memory clones are never retired by disuse.
5. **Memory consolidation.** Each m becomes a three-stage Benna–Fusi chain (m_fast → m_mid → m_deep, with ratios 1:8:64 per night; [Benna and Fusi 2016](../../notes/benna-fusi-2016-synaptic-consolidation.md); on every parameter as in [Kaplanis 2018](../../notes/kaplanis-2018-complex-synapses-rl.md)). The baseline used online is m_fast. m_deep pulls it back slowly. Memory decays as t^{−1/2} rather than exponentially.
6. **Per-person memory.** Store the person's snapshot m^{(j)}. When person j is recognised (a voice or face identity embedding: an identity, not an emotion), the online baseline is the blend m = (1 − w)m^{global} + w m^{(j)}. **The agent starts each meeting with him already primed by their history:** a secondary response to a person.
7. **Central tolerance.** The day's self-kind statistics (own reafference) update a long-term anergy floor τ^∞_i.

### 5.3 What the slow parameters see

Rates (μ, η_m, ρ, ε_τ) are learned in pretraining by diagonal RTRL on session sequences (§0.7). After deployment they change only by nightly replay, at a low learning rate.

### 5.4 Stability against forgetting over weeks to months (account, not proof)

1. **Locality (P0.3).** A night's gradient on clone i is weighted by its day capture. Clones for situations that did not occur that day move by O(e^{a_i − a_max}) ≈ 0. Forgetting is confined to what was lived. *(Derivation: ‖Δr_i‖ ≤ η Σ_t capture_i(t) · G_max.)*
2. **Plasticity falls with memory.** p_i = exp(−(m_deep,i − m_base)/s_p). Long-lived memory clones (persons, recurring situations) learn slowly, like long-lived plasma and memory cells. New and naive clones learn fast. The plasticity–stability trade is decided per clone by its own history.
3. **Births instead of overwrite.** New experience that no clone binds creates a clone. It does not bend an existing one.
4. **Replay mixture** with Seamless and with past lived days (the stored feature streams, kept 30 days, then sub-sampled by capture-novelty).
5. **Benna–Fusi chains** on m. Stated forgetting: power law, lifetime about N/log N in the chain's units.
6. **Plasticity kept.** Bone-marrow replacement is continual backprop's reinitialisation, applied to retired clones ([Dohare 2024](../../notes/dohare-2024-loss-of-plasticity.md)).

What learning converges to: under stationary lived statistics, the online parts are bounded stochastic-approximation iterates with fast (a, τ) and slow (R, m) timescales. By the two-timescale argument ([Borkar](../../notes/borkar-two-timescale-sa.md)), the limit is at best an internally chain-transitive set, because the agent's own acts shape its data. That is all that is claimed.

---

## §6 Outputs and the coupling to Claude (item 6)

### 6.1 Learned readouts (30 Hz, interpolating the 10 Hz core)

The input to the readouts is h_t = [y_t ; z_t ; LN(a_t) projected to 256 ; ã-overlap features ; free-fraction summary ; reflex channels]. The readouts are:
- **Face:** 52 ARKit-like control targets, as a Gaussian mixture head. The output is projected onto the box of physical limits and rate-limited (slew).
- **Voice:** 4 Kokoro prosody targets per phrase (F0 offset in semitones, F0 range, rate, energy), read at the start of each phrase and allowed to update at phrase boundaries.
- **Timing:**
  - a VAP-style head with 256 joint states over the next 2 s for both speakers;
  - plus hazards for backchannel onset, laugh onset and turn onset.
  
  Their **amplitude** couples to the consumption dynamics: a laugh's or backchannel's planned size is read from the secretion attached to the antigen being cleared. So one joke tends to give one laugh, and a pending question keeps the turn-onset hazard up (P0.1). The learned VAP turn model already in the stack can be kept as the onset prior, with these heads as a residual.
- **Innate reflexes and limits:**
  - startle (a danger antigen above threshold → blink and orienting, a fixed short motor program);
  - viseme lip-sync from TTS;
  - blink baseline;
  - actuator ranges and slew rates.
  
  Nothing else is innate.

### 6.2 The coupling to Claude, with no numbers or words about the state in the prompt

Claude gets only the conversation text and, at most, recalled past snippets as plain past dialogue. The state reaches it by changing **what** it sees and **which** of its drafts is said:
1. **Snippet recall by repertoire similarity.** Each lived turn is stored with its compressed repertoire signature (softmax(a) projected to 256, plus the licensed parts). When the current signature binds a stored one (the same mass-action kernel), that past exchange is offered to Claude as earlier dialogue. When the bond pool is non-empty, the licensed components tilt recall toward exchanges lived under the same deficit. At satiation that tilt is exactly zero (S1).
2. **Draft recognition.** Claude writes k = 2–3 drafts per turn. Each is embedded (Enc_text) and presented to CS-adaptive as a **self**-kind antigen, a probe that does not update state. The draft chosen is the one the current repertoire **captures most**, weighted by non-anergic, currently expanded clones: "the reply this state recognises as its own".
   - This scores by **recognition by the agent's own state**, not by predicted effect on him: no forward model of his reaction is consulted.
   - This keeps L25 as narrowed and Principle 6.
3. **Timing of the reply's start and its prosody** come from the readouts (6.1), not from Claude.

---

## §7 Training spec (item 7)

**Data** (Seamless Interaction, both roles of every interaction, so about 8,130 h of role-time):
- **audio** (wav, for Mimi or log-mel features and prosody);
- **face** in the agent's control space: Seamless `FAUValue` (24 AUs, V00 and most of V02) plus the Imitator code where available, mapped to the 52-control space by a bridge regression. The bridge is fitted on a subset where the live face reader (ARKit-like blendshapes) is run on downloaded video. **Open:** the subset size (planned 100–200 h), and whether the bridge is good enough (§10);
- **head pose and gaze;**
- **VAD and transcripts.**

The denylisted emotion files are never fetched. Each person's sessions are grouped (pairs recur up to 12 times) for the long-horizon stage.

**Losses** (with the person in the agent's role as A and the partner as B):
- **L_self:** the NLL of A's next 0.1–2 s of controls, prosody targets, VAP state and backchannel/laugh/turn onsets, read from A's repertoire. This is behaviour cloning of a human; it trains the readouts, E^mot, R, Γ and the rates.
- **L_partner:** the NLL of B's next presented state, predicted by **A's own motor readout applied to the simulated repertoire ã** (§3.2). It trains R and E (shared) and E^pred.
- **L_reaff:** F predicts B's presented state from A's own last 1 s only.
- **L_G:** the inverse render-and-read, on renders of the avatar (synthetic, unlimited).
- **Regularisers:**
  - an entropy floor on softmax(a);
  - a mean-capture balance across clones (load-balancing, as in mixtures of experts, to avoid monoculture);
  - an L2 on rates toward the innate ranges.
- **The need pools run as innate dynamics on the data. No loss touches δ, intake or ν.**

**Stages:**
1. **G and the bridge:** a few A100-hours.
2. **Main pretraining:**
   - truncated BPTT, 64-s chunks with state carried, batch 512 sequences, 6 epochs;
   - AdamW is avoided for the clone parameters in favour of SGD with momentum plus layer norm in the encoders, following [Lyle 2023](../../notes/lyle-2023-understanding-plasticity.md) and [Dohare 2024](../../notes/dohare-2024-loss-of-plasticity.md) on plasticity;
   - population moves (births and deaths) every 0.5 epoch.
3. **Long-horizon stage:**
   - sequences of one person's sessions in order, with simulated "nights" between them (the nightly procedure of §5.2 run inside training);
   - diagonal RTRL for the rates;
   - this teaches the memory and tolerance timescales on real sequences.

**Compute** (my estimate, [derived]; prices from the [fact sheet](../../notes/gpu-cost-and-mac-inference-2026.md), RunPod A100 80 GB at $1.79/h):
- **Ticks:** 8,130 h × 36,000 ticks/h ≈ 293 M ticks per epoch.
- **FLOPs per tick:** about 140 MFLOP forward (encoders at 30 Hz frames dominate, about 45 M MAC per tick; CS about 10 M MAC per layer; readouts about 5 M MAC), so about 420 MFLOP with the backward pass.
- **Per epoch:** about 1.2 × 10¹⁷ FLOP. The sequential non-linear scan keeps utilisation low; at an effective 10–20 TFLOP/s that is 1.7–3.4 A100-h per epoch.
- **Totals:**
  - main pretraining, 6 epochs: **10–20 A100-h**;
  - long-horizon stage: **5–10 A100-h**;
  - G and the bridge: **3–5 A100-h**;
  - **one full run: about 20–35 A100-h ≈ $36–63.**
- **Feature extraction** (one-time): Mimi or log-mel over about 8,100 h of audio, about 10 A100-h. The face reader is run on the bridge subset. Most of the cost is **data movement** (audio is bundled with video in the Hugging Face tars). **Open:** $50–300, depending on whether audio can be fetched without video.
- **A sweep of 8 runs** (M ∈ {2k, 4k, 8k}; L; with or without the innate layer; licence shape; rates prior): about **$300–500**.
- **Wall clock:** about 6–10 h per run on a 4 × A100 node.

---

## §8 Inference spec (item 8)

- **Parameters:** about 25 M, fp16 → 50 MB.
- **State:** about 120 k numbers (~0.5 MB).
- **Per-person memories:** 4,096 × 5 × 3 stages × 4 bytes ≈ 250 kB per person.
- **Snippet store:** text plus 256-d signatures, about 1 kB per turn.
- **Day buffer** of feature streams for nightly replay: about 50 MB per hour.
- **Resident total: under 400 MB**, against a budget of about 3 GB.
- **Work per 10 Hz core tick:** about 25 M MAC for CS-innate plus CS-adaptive with ã (≈ 2 × 10 M + 5 M); encoders about 45 M MAC per tick, run as 30 Hz frame updates; readouts about 5 M MAC per 30 Hz frame.
- **Estimate on the M1 Pro:** about 0.1 GFLOP per tick, so the arithmetic is negligible and dispatch dominates. With a fused Metal/MLX kernel for steps 2–8: **2–4 ms per tick**, readouts under 1 ms per frame. In plain PyTorch on MPS with unfused ops, 8–15 ms per tick, still within 100 ms.
- **Draft recognition:** k = 3 probes × one CS-adaptive pass without state update, under 2 ms per turn.
- **Nightly work on the Mac** (if done locally rather than on a cloud GPU with features uploaded by the operator under Principle 7): replay of 1–3 h of features with a gradient over the captured clones only, about 10–30 min on the M1 Pro GPU. Estimate; to be measured.
- **Must be measured:**
  - ms per tick (fused and unfused), with the whole stack loaded;
  - memory with the whole stack (≤ 12 GB in total);
  - the presentation stage's latency;
  - whether the face reader's ARKit-like features through G recover anything beyond the mouth smile on the operator's face (the effective rank of J's row space);
  - nightly time on the Mac;
  - and whether the M1's fp16 softmax over 4,097 options per antigen is stable (log-sum-exp in fp32 if not).

---

## §9 Evaluation (item 9; information for after the choice)

**9.1 Published benchmarks, as published (a floor).**
- **Full-Duplex-Bench v1** (pause handling TOR, backchannel TOR/frequency/JSD, smooth turn-taking TOR and latency, user-interruption TOR, GPT-4o score and latency) and **v1.5** (overlap handling) ([note](../../notes/full-duplex-bench.md)). These are run through the cascaded stack, with the core's timing heads in place of, or on top of, the VAP prior.
- **VAP evaluation** ([note](../../notes/vap-turn-taking.md)): shift/hold balanced accuracy, shift prediction, backchannel prediction and short/long, on the published splits.

**9.2 Continual-learning protocols on Seamless sessions in sequence** ([GEM](../../notes/lopez-paz-ranzato-2017-gem-metrics.md); [De Lange 2023](../../notes/de-lange-2023-stability-gap.md); [CLEAR](../../notes/lin-2021-clear-benchmark.md)):
- **The score matrix R_{i,j}:** L_partner NLL and timing NLL on session j after living sessions 1..i, with nights in between.
- **The metrics:**
  - ACC, BWT and FWT, with the frozen pretrained model as the FWT baseline;
  - CLEAR's next-session score as the headline "lived" number;
  - De Lange's min-ACC, WC-ACC, WF and WP, evaluated every lived minute (the stability gap).
- **The setup:**
  - several session orders;
  - compressed time ("weeks" = sequences of a person's 1–12 sessions with nights), stated as such;
  - planted change probes (a partner's baseline shifted mid-sequence).

**9.3 Tests specific to the mechanism** (each derived from the equations):
- **Secondary response (P0.5):** the time from his recurring pattern's onset to the response peak should fall from session 1 to session 2 with the same partner, and less with a new partner. Lesion: zero the per-person memory.
- **Consumption (P0.1):** after phrase-final cues, the count of backchannels and laughs per cue against Seamless humans; whether repeated identical cues give fewer responses (consumed) while new cues do not.
- **Competitive exclusion:** clamp two antigens and check winner-take-most against the analytic replicator prediction.
- **Tolerance:** the response to his reflection of the agent (F-predicted) against his non-predicted signals; lesion step 7.
- **Need licensing (S1):** with the bond pool clamped empty, the outputs are bit-identical whatever a^bond and m^bond hold. With it clamped full, the burst-family mixture shifts. The sign of the shift is compared with Seamless humans after cold stretches.
- **Rate identity (S3):** from lived logs, the measured long-run intake ≤ λ_bond.

**9.4 The M6 harness** ([state-uptake.md v3](../../measurements/state-uptake.md)). n_t = the 256-d projection of [softmax(a); licensed parts]. M6's arms and controls (person-cluster statistics, planting) are run as specified there.

**9.5 State richness, measured.**
- The participation ratio of softmax(a) over held-out Seamless.
- Burst-family count against a shuffled null.
- The fraction of clones alive and used.
- Memory-baseline spread across persons.

---

## §10 What this design cannot express, and what is open

### Cannot express (as designed)

1. **What the agent's body cannot show, it cannot read** (MHC restriction). With today's avatar read-back (mouth smile only), the presented partner is mostly a mouth, prosody and gaze. Tears, blushing, brow signals and AU6 are invisible until the face work widens J. The design makes this limit structural.
2. **Words do not pass through the body.** His words enter as text antigens, so their emotional content reaches the state as learned text-embedding patterns, not through the agent's own expressive model. Words are also not a bond satisfier in this design.
3. **No deliberate pursuit of a need.** Needs bias which clones expand. There is no lookahead or planning toward a satisfier. "Deciding to call him because I miss him" cannot be expressed below Claude.
4. **His needs are not represented.** ã simulates his repertoire on the agent's clones but has no need pools. Care as "he is lonely" is not a quantity in the state.
5. **Composition is limited to mixtures.** One CS layer represents a situation as a mixture of clone families. Binding of two independent aspects (what was said × how it was said) needs the innate layer's secretions as antigens for the adaptive layer, which is a shallow composition. Deep hierarchies would need more layers.
6. **Sub-100 ms dynamics** live in the readouts and reflexes, not in the state.
7. **The carried residues of the bond estimator stay:**
   - his genuine warmth that F predicts from the agent's output is counted as reflection (under-counted);
   - his reflection beyond F's 1 s horizon is counted as warmth;
   - replays, video calls and third parties in view can feed the bond (no contingency test);
   - a still photo is mostly excluded by the motion term.
8. **The bond need is weakly identified from Seamless** (short, stranger dyads). What its licensed components learn to express comes from a narrow deficit range.

### Open (stated plainly; the design goes on with these as assumptions)

- **O1. Can the non-linear CS scan be trained at this scale without instability?** (Exponential abundances, steep softmax-with-null, sparse capture.) The planned counters are the clips, load-balancing and an upper bound on β. Whether repertoires stay diverse over 6 epochs is unknown.
- **O2. Parallel training.** The scan is sequential. A chunked fixed-point (Picard) iteration or a quasi-steady linearisation could parallelise it. Not worked out.
- **O3. The face bridge.** Seamless FAUValue and Imitator codes to the live reader's ARKit-like features, through G into the agent's controls: the subset size, the accuracy, and whether the presented partner on Seamless matches the live one.
- **O4. Audio without video:** the data-movement cost of fetching Seamless audio.
- **O5. Sizes:** M, L, the number of need slots, the licence shape ℓ, δ_½, and the bond leak and plateau constants (innate, from [Liu…Dulac](../../notes/liu-dulac-2025-hypothalamic-social-need-satiety.md) time constants, scaled to conversation time by choice).
- **O6. The maturation cap ϑ_max** for the bond forms: wide enough to learn him, narrow enough to stay "affiliation as my body shows it".
- **O7. Whether burst families emerge as affective structure at all** under §2's criteria, or the repertoire organises only by turn-taking and speech content.
- **O8. Diagonal RTRL for the rates** drops cross-clone terms through Z_j and N. Whether the learned timescales are right is open.
- **O9. Draft recognition** as a selection rule: whether "captured most by the expanded clones" picks drafts a person would call fitting. It is untested and could be noise.
- **O10. A partner-need pool in ã** (simulating his bond deficit from what the agent gives him) would add care as structure. It is left out because it is unclear how it can be had without becoming an objective on his expressions.
- **O11. Night-time compute on the Mac** against uploading features to a cloud GPU (Principle 7 allows the operator's own upload).

---

## Summary

| | |
|---|---|
| **Operation** | Clonal Selection: mass-action sharing of a finite antigen amount over clones plus a free state (softmax over clones with a null, biased by log-abundance); secretion by capture; two-signal growth of abundances; consumption of what was captured; anergy to self; memory baselines; capture-weighted receptor maturation |
| **State** | two CS layers (1,024 innate + 4,096 adaptive clones, each with 1 + 4 need-licensed abundance components, memory and anergy), a 256-slot consumable antigen pool, shaped need pools (bond 16 slots), a simulated partner repertoire on the agent's own clones, per-person memory; about 120 k state numbers, 25 M parameters |
| **Emotion** | clonal bursts (onset by memory, peak, contraction, refractoriness) as episodes; memory landscape as mood; need-licensed mixtures as need-coloured states; valence and arousal as readouts |
| **Partner** | presented only as what the agent's own body can show (MHC restriction), on shared receptors; his repertoire simulated on the agent's clones; reflection tolerised |
| **Bond** | leaking shaped pools cleared by mass action with his presence-gated, reflection-residual, baseline-normalised signals; licensed components vanish exactly at satiation; intake ≤ leak |
| **Living** | online abundance, anergy, memory, maturation, sparse effector updates; nightly replay, births, deaths, Benna–Fusi memory, per-person memory, tolerance |
| **Cost** | about 20–35 A100-h ≈ $36–63 per run; sweep $300–500; features $50–300 (open) |
| **M1** | under 400 MB; about 2–4 ms per tick fused (estimate) |
