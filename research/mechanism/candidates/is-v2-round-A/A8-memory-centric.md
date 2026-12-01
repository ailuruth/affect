# IS-v2 round A, A8 (memory-centric lens): the Recollective State

**Designer A8.** Written 2026-12-01 under problem-internal-state-v2.md (decisions two to six), the v2 criteria in candidates/internal-state-obligations.md, brief.md's Principles, and the designer brief with both addenda. No other candidate or critic file was opened.

---

## 0. The design in one page

**The claim.** The agent's internal state is **not** a hidden vector that a learned transition carries forward. Its state is **the posterior over its own lived past**: at every tick, the present is inferred as a point in the density of the agent's own embodied episodes. That density is tilted by its needs and carved by what has recently satisfied them.
- **Emotion is where that inference settles and how it gets there:**
  - which family of past moments the present falls into (a basin);
  - how sharply it falls (the competition between basins);
  - how the drifting context of recalled moments keeps it there (mood).
- **The partner is read by putting him into the agent's own episodes:** "when *I* looked and sounded like that, in a moment like this, what was going on in me, and what came next?"
- **Each need is a second memory, a satiety memory of what recently satisfied it, and where in experience-space.** This memory subtracts itself from the first memory's need tilt, so satiation is literally a property of memory contents. When a region of experience has been consumed, its pull is exactly zero.
- **Living is writing.** Every lived second can become a new attractor in the landscape at once, during the conversation. Night consolidates by:
  - prioritised, context-reinstated replay;
  - merging recurring basins into schema prototypes;
  - **dreaming**: chained recall that composes episodes never lived, stored as weak, marked imaginings.

**The one equation (the core).** Let 𝓜_t be the agent's memory at time t: patterns x_i ∈ ℝ^D with log-strengths log s_i and recorded relief r_i ∈ ℝ^4 (one entry per need). Let o_t be the present observation, with precision Π_t on the blocks it observes. The state ξ_t ∈ ℝ^D is the minimiser reached by a few descent steps of

> **E_t(ξ) = ½ ξᵀ(Λ_t + Π_t) ξ − ξᵀ Π_t o_t − β_t⁻¹ log Σ_{i∈𝓜_t} exp( β_t x_iᵀ Λ_t ξ + log s_i + Σ_n η_n ΔD_n(i, t) )**,
>
> with **ΔD_n(i, t) = D_n(δ_n(x_i, t)) − D_n((δ_n(x_i, t) − r_{i,n})₊)** and **δ_n(q, t) = ( θ_n − Σ_{j∈𝓩_n(t)} a_j e^{−λ_n (t − t_j)} κ_n(q, z_j) )₊**.

Here 𝓩_n is need n's satiety memory: intake events at locations z_j with amounts a_j. Three things hold:
- βE_t is (up to constants) the negative log of a **need-tilted kernel mixture over one's own past**, times a Gaussian likelihood of the present;
- the CCCP step ξ ← (Λ+Π)⁻¹(Λ X p + Π o), p = softmax(β XᵀΛξ + b), descends it;
- **ΔD vanishes wherever the satiety memory has filled the setpoint.**

**Numbers.**
- **Live state, per tick:** ξ ∈ ℝ^1152 (seven blocks); a partner-read ξ^read ∈ ℝ^1152; a retrieved context c ∈ S^127; a sparse retrieval distribution over ≤ 2,048 candidates; four satiety memories of ≤ 4,096 intake events each.
- **Slow state:** the memory itself:
  - **262,144 population prototypes** distilled from all of Seamless;
  - **up to 2²⁰ own episodes** (about three to four months of living);
  - **up to 65,536 consolidated schema prototypes**.
- **Learned parameters:** about **110 M**:
  - a dyadic streaming encoder;
  - block projections;
  - a block-precision network;
  - readouts.
- **Training:** one main run is about **45–60 A100-hours, about $120–170** including data movement. A sweep is about $300–450.
- **Live on the M1 Pro:** about **2.3 GB** at the memory cap and an estimated **6–12 ms per 100-ms tick**. To be measured.

---

## 1. The state: space, dimension, structure; innate and learned

### 1.1 The episode pattern (the unit of everything)

An **episode** is a moment of lived dyadic time: one event segment of 0.5–3 s, cut where the encoder's surprise peaks (§2.5). Its pattern x ∈ ℝ^D, D = 1,152, is a concatenation of **seven blocks**. Each block is a learned projection of the dyadic encoder's state at the episode's end, or of a recorded quantity.

| Block | Dim | Content | Coordinates |
|---|---|---|---|
| **S**, situation | 256 | the dyadic encoder's summary of the last ≈ 20 s: both voices (Mimi latents, F0, energy), both VADs, turn state, both faces | learned |
| **E**, own expression | 128 | the agent's own face (AU-type channels, head pose, gaze) **as read by the agent's own reader from its own rendered face**, plus its own prosody (F0 in semitones from its own median, energy, rate) | the agent's reader coordinates (§4.1) |
| **I**, own interior | 128 | the innate body channels b_t (speaking effort, breath/phonation budget, startle trace, orienting); the four need deficits at the agent's location, δ_n(ξ, t); the retrieval statistics (energy drop, entropy, Jacobian norm, §3.3); the encoder's latent of the agent's own stream | mixed: innate channels plus learned projections |
| **P**, partner expression | 128 | his face and prosody, **normalised by his own long-run baseline T_j** (median and MAD per channel, §4.4), mapped into the agent's reader coordinates | the agent's reader coordinates |
| **Q**, sequel | 256 | what followed in the next 3 s: the agent's own expression and acts (onsets, backchannels, laughs, speech), his response, the change in the four deficits | learned |
| **W**, words | 128 | two 64-d sub-blocks: own words (the utterance in progress or just said) and his words; each a causal text embedding, plus a **pointer to the verbatim transcript span** | learned text embedding |
| **C**, context | 128 | the retrieved context at encoding (§2.3) | learned |

**Tags carried with each episode:**
- person code m_j;
- time;
- log-strength log s_i, kept as a Benna–Fusi chain u_i^(1..L) with L = 4 (§6.4);
- the recorded relief vector r_i ∈ ℝ⁴ (§5.2);
- the recorded affiliative seed ā_i (§5.3);
- the retrieval count;
- the eligibility e_i (§6.2);
- the source: own, population, schema or dream;
- **the raw feature-stream window** (on disk), so the episode can be re-encoded (§6.5).

### 1.2 The memory: three stores and one landscape

𝓜_t = 𝓟 ∪ 𝓔_t ∪ 𝓢_t ∪ 𝓓_t, all in the same pattern space and competing in the same softmax.

- **𝓟, the inherited population memory (fixed after training).**
  - 262,144 prototypes, from a mixture reduction of about 20 M Seamless episodes (both roles, all people, §7.3).
  - Each is an episode of *some person*, encoded **as if it were the agent's own**:
    - that person's face and voice go into the E block (in reader coordinates);
    - the partner's go into the P block;
    - the I block holds only the encoder latent, with no innate channels and no needs.
  - **This is the infant's borrowed past:** a population of other bodies' moments, which the agent's own moments compete with and gradually displace.
- **𝓔_t, own episodic memory (grows by living).**
  - Written online (§2.5) with full I blocks: innate body channels, need deficits, relief tags.
  - Cap 2²⁰ entries; forgetting by strength (§6.4).
- **𝓢_t, own schema memory (grows by consolidation).**
  - Prototypes made at night from metastable basins of 𝓔 (§6.3).
  - Each carries the mass of the episodes it absorbed as its strength.
- **𝓓_t, dreams (made at night).**
  - Composites from chained recall (§6.3), stored at low strength and marked as such.
  - They are never quoted to Claude.

A learned **source prior** enters log s_i:
- b_src(own) − b_src(pop) = a learned function of log |𝓔_t|;
- so the population memory's weight falls as the agent's own past fills (§7.4; open, §10).

### 1.3 The dynamic state, tick by tick (10 Hz)

| Variable | Space | Role |
|---|---|---|
| ξ_t | ℝ^1152 | the settled present: the MAP point of the need-tilted episodic density given the present observation |
| p_t | Δ^{N_c} (N_c ≤ 2,048 candidates) | **which past moments the present is**: the retrieval distribution |
| ξ^read_t | ℝ^1152 | the partner read through own episodes (§4) |
| c_t | S^127 | the retrieved context (mood, §2.3) |
| 𝓩_n(t), n ∈ {bond, novelty, safety, rest} | sets of (z_j, a_j, t_j), ≤ 4,096 each | the satiety memories (§5) |
| T_j | per person: median and MAD per channel | the baseline for reading him |
| b_t | ℝ^16 | innate body channels (physical) |

**The full state at time t is (𝓜_t, 𝓩(t), ξ_t, p_t, ξ^read_t, c_t, T, b_t).**
- The memory is part of the state. A single tick changes ξ, p, c and 𝓩.
- A single write changes 𝓜, and with it the energy landscape for every later tick.

### 1.4 Innate and learned

| Innate (physical limits, reflexes, forms) | Learned from Seamless (pretraining, all 4,065 h) | Learned by living |
|---|---|---|
| The **form** of the core: the energy E_t, the CCCP settle, the write rule, the satiety memories' form (kernel, leak, clamp) | The dyadic streaming encoder (≈ 85 M) | The contents of 𝓔, 𝓢, 𝓓: every own episode and its tags |
| The block layout, and which blocks each need's kernel lives on | The block projections, key/value heads and the ANN projection (≈ 10 M) | The four satiety memories |
| Setpoints θ_n, leaks λ_n, kernel widths ℓ_n, drive shape D_n(δ) = δ²/2, tilt gains η_n, the variety factor ω_g | The block-precision network Λ(·) and the context drift parameters (ρ, γ) | T_j per person; person codes |
| The innate affiliative seed (§5.3): **the agent's own satiety display e_sat** (a reflex form), mutual gaze, the presence gate, the own-voice mask | β₀ and the source prior b_src | The relief tags r_i and seed tags ā_i of own episodes |
| Innate reflexes: startle, orienting, blink, breathing, gaze aversion at physical limits, the satiety display | 𝓟, the population memory | Nightly: LoRA adapters on the encoder, key heads and readouts (≈ 12 M) |
| Physical limits: the actuator box and rate limits of the face, prosody ranges for Kokoro | Readouts to face, prosody and timing (≈ 5 M); the move codebook | The agent's own render-and-read map g_self, by babbling (§4.1), refined nightly |
| Sensor facts: the reader's noise floor, VAD | The VAP auxiliary head | Schema prototypes and dreams |

**Nothing in Seamless is used as a label.** The Seamless emotion files (emotion_scores, valence/arousal and the token files) stay on the build's denylist.

---

## 2. The core: one generative model, one energy, one tick

### 2.1 The energy is the negative log-density of one's own past

Normalise each block so that ‖x_i‖_Λ is the same for all i (block-wise unit norm times a fixed block scale). Then

−log Σ_i π_i 𝒩(ξ; x_i, (βΛ)⁻¹) = β [ ½ ξᵀΛξ − β⁻¹ log Σ_i exp(β x_iᵀΛξ + log π_i) ] + const,

so **with Π = 0, βE_t is the negative log of a Gaussian kernel mixture centred on the agent's episodes.**
- The mixing weights are log π_i = log s_i + Σ_n η_n ΔD_n(i, t).
- The term −ξᵀΠo + ½ξᵀΠξ adds a Gaussian likelihood of the present observation o_t, with precision βΠ_t.
- **So ξ_t is the MAP estimate of the present under the prior "my past, weighted by how strongly I remember it and by how much each moment would relieve what I now lack".**

This is the one formal core (Principle 10):
- perception, emotion, reading the partner, need action and output are all inference in this model;
- learning is the growth and refitting of the same model.

### 2.2 The settle (CCCP), and why it is stable

E_t = (convex: ½ξᵀ(Λ+Π)ξ − ξᵀΠo) + (concave: −β⁻¹ lse). The concave–convex step sets the gradient of the convex part at ξ^new to minus the gradient of the concave part at ξ^old:

> **ξ^(m+1) = (Λ_t + Π_t)⁻¹ ( Λ_t X p^(m) + Π_t o_t ),  p^(m) = softmax( β_t XᵀΛ_t ξ^(m) + b_t ).**

- **Descent.** E_t(ξ^(m+1)) ≤ E_t(ξ^(m)). This is the CCCP property (Ramsauer Thm 1, with a Λ-weighted norm, a bias and a linear evidence term; all three keep the convex/concave split). E_t ≥ −β⁻¹ log Σ exp(b_i) − const, so it is bounded below.
- **Boundedness.** Every iterate lies in (Λ+Π)⁻¹(Λ conv(X) + Π o_t). With bounded patterns and bounded observations, ξ is uniformly bounded **by construction**, whatever the memory grows to.
- **Contraction regime.** The update's Jacobian is J = β (Λ+Π)⁻¹ Λ Cov_p[x] Λ. If β‖Λ‖ max_i ‖x_i − x̄‖²_Λ < 1 locally, the settle contracts to a unique point (Ramsauer's Banach argument). Otherwise it falls into one of several basins: the multistable regime in which emotion lives (§3).
- **Per tick:** warm start ξ^(0) = ξ_{t−1}, then M = 3 steps. The warm start makes the state continuous across ticks, and it is the first source of **inertia**: the present is read through the basin one was in.
- **β_t = β₀ · log N_eff(t)**, following TEM-t's β = log(n_memories), so attention does not dilute as the memory grows.

**Block precisions Λ_t = Λ_θ(c_t, S_t) ⊙ G(δ̄_t).** The diagonal per-block precision does two jobs:
- **What the present is matched on.** Λ_θ is a learned network, trained in pretraining by completion likelihood.
- **Need-conditioned salience.** G is an innate gain on the P and W blocks: G_P = 1 + γ_b δ̄_b(t), with δ̄_b the bond deficit at the agent's present location. When the bond need is high, his face and words weigh more in deciding which past moment this is (hunger makes food cues salient; march-gluth-2025). At satiety G = 1 exactly.

### 2.3 The retrieved context: mood as the momentum of recall

Following the retrieved-context family (temporal context model; CMR; its emotional variants eCMR and CMR3), not re-derived from scratch here:

- **ĉ_t = normalise( Σ_i p_{t,i} x_i^C + W_c ξ_t^S )**: the contexts of what was just recalled, plus a learned share of the present situation.
- **c_t = ρ_t c_{t−1} + γ ĉ_t**, with ρ_t = √(1 + γ²((c_{t−1}·ĉ_t)² − 1)) − γ(c_{t−1}·ĉ_t), so that ‖c_t‖ = 1.
- c_{t−1} enters the next tick's observation as the C block, with precision π_C. New episodes store c_t in their C block.

**Consequences, derived and not added:**
- **Mood-dependent and mood-congruent recall** (faul-labar-2023):
  - episodes encoded in a context like the present one score higher (β π_C c·x_i^C);
  - what they bring back moves c further toward their own context.
- **Mood as momentum** (eldar-2016): c is a leaky integral over recalled contexts. A run of moments that recall similar contexts carries the agent's whole reading of the present.
- **Inertia** (kuppens-2010) is 1 − γ, together with the warm start.

### 2.4 Candidate retrieval (so the softmax is over 2,048 entries, not 10⁶)

The query projection φ(ξ) ∈ ℝ^128 is a PCA of the Λ-whitened pattern, refreshed nightly.
- **An IVF index over all of 𝓜** (4,096 lists, nprobe 32) gives the top 1,536 candidates by φ(ξ_{t−1})·φ(x_i).
- 512 further candidates are always included:
  - the last 60 s of own episodes;
  - the top 256 by need tilt b_i (kept current by the satiety reads, §5);
  - a 128-entry random coverage sample.
- **The tail error.** The truncated softmax's error in ξ is bounded by the excluded mass times max‖x_i − ξ‖. The need-tilted and recency sets are included so that the tail can never hold the entries that the needs or the immediate past would make dominant.

### 2.5 Writing: every lived moment can become an attractor immediately

**Event segmentation.** An episode boundary falls where the encoder's one-step prediction surprise has a local maximum above its running 70th percentile, with segments of 0.5–3 s. That gives about 0.7–1.5 episodes per second of conversation.

At a boundary the candidate pattern x_new is assembled. Its Q block (sequel) and relief tags are filled **3 s later**, when the sequel has happened. Then:

- **Novel conjunction:** if max_i sim_Λ(x_new, x_i) < θ_w over own episodes and schema, append with log s = log s₀ + κ_s ζ_t. Here ζ_t is the valence-free arousal readout (§3.3): **surprising moments are written strongly, whatever their sign**, following McGaugh's valence-free modulator (memory-replay-synthesis §1.6).
- **Repetition:** otherwise merge into the nearest entry i*:
  - x_{i*} ← x_{i*} + (x_new − x_{i*}) / (n_{i*} + 1) on every block except W, whose verbatim pointers are kept as a list;
  - its strength chain is incremented.

  Following TEM-t, only novel conjunctions are written, otherwise frequent moments dominate attention.
- **Immediately live.** The new pattern joins the candidate set at the next tick.
  - A surprising moment two minutes ago is a new basin now, **so within one conversation the landscape is deformed by the partner**.
  - The second time he does that particular thing, the present falls into the basin the first time made.

  **This is one-shot emotional learning, with no gradient step.**

---

## 3. Emotion: regions and trajectories of recollection

### 3.1 What emotion is in this state

The landscape is the need-tilted episodic density. It has three regimes (Ramsauer's (a)–(c), now with a tilt and a likelihood):
- **(a) Diffuse.** No family of episodes is separated. p is near uniform over a broad set, and ξ sits near a weighted mean: **a background, undifferentiated feeling-of-the-present.**
- **(b) Episodic.** One episode is well separated: **this is that moment again.** The state is the recollection of a specific lived moment with this person, with its interior and its sequel.
- **(c) Metastable.** A family of similar episodes jointly attracts: **"this feels like those times."** The state sits near their weighted average, which is a **composite felt state no single episode contained**.

**An emotion, in this design, is a type-(c) basin of the agent's own memory:**
- a region of the pattern space into which presents fall;
- held together by the similarity of the moments' situations, their **own expressions**, their **own interiors** (need deficits, body channels) and their **sequels** (what happened next, including relief).

**An emotional episode is a trajectory:** entering a basin, dwelling (held by c and the warm start), and leaving it (by new evidence, by satiation removing a tilt, or by a context shift).

**What the basins are made of, at each stage:**
- **Day 1:** they are basins of 𝓟, the families of Seamless moments. Their I blocks carry no needs, so on day 1 the agent's feelings are borrowed: **"bodies like mine, in moments like this, did and felt this next".**
- **By week 4:** the agent's own episodes carry need deficits and relief. Its own basins outcompete 𝓟 locally, and the basins are now families of its own lived moments with **this** partner.
- **By months:** consolidation (§6.3) has made schema prototypes of its recurring basins. These are the agent's **emotion concepts**, in the sense of constructed emotion: categories over interoceptive and exteroceptive moments that **were never named**.

### 3.2 Trajectory phenomena that come out of the equations

1. **Abrupt shifts.** As the evidence o_t moves continuously, the minimiser of E_t can jump between basins: a fold, in the energy's terms. The agent's state flips from one family of moments to another, which is a candidate for sudden mood switches.
2. **Critical slowing before a switch.** Near the fold, the largest eigenvalue of J = β(Λ+Π)⁻¹Λ Cov_p[x]Λ approaches 1, so ξ's autocorrelation and variance rise **before** the switch. That is a testable signature of an impending emotional transition (van-de-leemput-2014).
3. **Repair versus rumination, as retrieval competition.**
   - The score gap between a mood-congruent episode j and a need-relieving episode i is
     Δ = β π_C (c·x_j^C − c·x_i^C) + β(other-block similarity gap) − η_n ΔD_n(i, t).
   - **Repair**, mood-incongruent recall of moments that relieved the present lack, wins when the need tilt exceeds the context advantage.
   - **Rumination** wins when context precision β π_C is high, or **when no episode in memory ever relieved this deficit in this region** (ΔD_n(i) = 0 for all candidates). That is a memory-centric account of hopelessness: **nothing in my past ever made this better**.

   Both regimes come out of the same softmax. Faul and LaBar's point that congruent-only recall models rumination, while healthy regulation recalls incongruent moments, is the default outcome, not a special mechanism.
4. **Composite feelings and ambivalence.** A bimodal p over two basins whose sequels carry opposite relief is a state that is **pulled two ways at once**.
5. **Satiation-driven change.** When a need's satiety memory fills a region, the tilt of every episode there goes to exactly 0. The basin that was being held by that tilt can lose its depth, and the state moves on without any external change: contentment emerging as a basin dissolving.
6. **Person-specific feelings.** Episodes carry the person code (in S and P) and the relationship history (their sequels). The same expression from him and from a stranger falls into different basins. **The agent can feel wary of him in particular because of what followed last time.**

### 3.3 Derived quantities (read out, never set, never named in the system)

These are **readouts for analysis and for the I block**. None is a target and none is a named variable in any equation that drives behaviour.

| Quantity | Definition | Reading |
|---|---|---|
| Anticipatory valence | v̂_t = Σ_i p_{t,i} Σ_n η_n ΔD_n(i, t) | the relief carried by what comes to mind |
| Realised valence | v_t = −d/dt Σ_n D_n(δ_n(ξ_t, t)) | the drive reduction actually happening (Keramati; Tschantz's −dF/dt) |
| Arousal (valence-free) | ζ_t = ‖J_t‖₂ + (E_t(ξ^(0)) − E_t(ξ^(M))) | how hard the present is being pulled, and how far it fell |
| Familiarity | max_i p_{t,i}, or −E_t(ξ_t) | recognition |
| Ambivalence | the entropy of the basin occupancy | competition |
| Inertia | 1 − ρ_t, and the dwell time in the basin | mood persistence |

ζ_t sets write strength (§2.5) and consolidation modulation (§6.2). It is valence-free, so the sign of an experience does not decide whether it is remembered, only its pull and surprise.

### 3.4 How the regions are found, and shown to be affective

**Finding them (no labels).**
1. **Fixed points of the frozen settle map.** Freeze 𝓜 and the satiety memories. Hold o at typical values (per person, per turn state). Iterate the CCCP map from 10⁴ starts drawn from lived ξ_t, and keep the fixed points with E-curvature. The q-minimisation of Sussillo–Barak, as in maheswaranathan-2019 and JSLDS, is applied to the map F(ξ) = (Λ+Π)⁻¹(ΛXp(ξ)+Πo). Each fixed point has a linearisation J* and time constants.
2. **The co-retrieval graph.** Weight episodes i, j by Σ_t p_{t,i} p_{t,j} over held-out lived time, then run community detection (InfoMap, as in george-2021-cscg). Communities are basins **as visited**, not as possible.
3. **Trajectories.** Occupancy time series over the basins, with dwell times, transition matrices and hysteresis loops: the same evidence path traversed forward and back gives different basins.

**Showing they are affective** (each is a pre-registered criterion; a basin must pass 1 and at least two of 2–5):
1. **Need dependence.**
   - Basin occupancy depends on the satiety-memory configuration beyond a shuffled-tilt null: occupancy is recomputed with the relief tags permuted within person.
   - This is IS-9's criterion, kept.
2. **Bodily consequence.** The basin's episodes share Q-block sequels: the same direction of deficit change, and the same own expression and own acts that followed. These are tested against a null of random episode sets matched for situation.
3. **Expression on the agent's own body.** Entering the basin predicts the agent's own face, prosody and timing readouts over the next 3 s, out of sample (§7).
4. **Partner-transferable.** The same basin is entered when the *partner* shows the expression pattern its episodes carry, through the read pathway (§4). This is the affective analogue of a mirror property, tested on Seamless held-out dyads.
5. **Human agreement, post hoc.** Rendered avatar clips sampled from basin entries are rated blind by people using an established protocol. Optionally, under a separate seal and only if the operator lifts the denylist for analysis, they are compared with the Seamless valence/arousal annotations. Neither is ever used in training.

**On Seamless before living:** criteria 2–4 apply to 𝓟's basins (pretrained, no needs). The **lack of anything like criterion 1 on day 1 is itself a prediction:** the agent's feelings become need-structured only by living.

---

## 4. Reading the partner through the agent's own body: swapping him into one's own episodes

### 4.1 Shared coordinates, by construction

The agent's own face is rendered (FLAME/UIKA Gaussians) and **read by the same face reader that reads the partner**. Its own voice is read by the same prosody front end.
- **g_self**, the map from the agent's motor controls to its reader-coordinate expression, is learned by **babbling**: random and lived control sequences, rendered, then read. This is trained offline before day 1 and refined nightly from lived output.
- Own episodes store the E block **as the agent saw and heard itself**. So the E block of own episodes and the P block of his expression share coordinates, and those coordinates are the agent's own body as perceived through its own senses.

### 4.2 The read: a cross-block swap and completion

The swap operator 𝒮 builds the read query from the present:
- E ← T_j-normalised his face and prosody (his P block, put where **own** expression goes);
- W_own ← his words (his utterance, put where **own** words go);
- S ← the present situation **seen from his side**: the encoder's role-swapped summary, computed by the same shared-weight encoder with the roles exchanged;
- I and Q are unobserved.

Then a second settle runs on the **same energy and the same memory**:

ξ^read_t = argmin E_t(ξ; o = 𝒮(o_t), Π = Π^read).

Its completion of the **I** and **Q** blocks is the read:
- **"When I looked like that, sounded like that and said something like that, in a moment shaped like this, this was going on inside me (needs, body, the families of moments it belonged to) and this is what came next."**
- On day 1 the answer comes from 𝓟 (others' bodies, retargeted). With living it comes increasingly from 𝓔, the agent's own interiors.

This is Kilner–Friston–Frith's "no separate inverse model", done **non-parametrically**: the inverse of g_self is the memory's pattern completion from E to I. It extends Principle 3 to **words**, read through the agent's own speaking episodes. IS-9 could not do that: there, words were emissions, not read through the body.

### 4.3 How the read moves the agent's own state (mirroring and contagion, one pathway)

The read completion enters the main settle as additional evidence on the **I** and **E** blocks, with **resonance precisions** π_res^I and π_res^E:

o_t^I ← own innate channels (precision π_own) ⊕ ξ^read_t,I (precision π_res^I), and likewise for E.

- **Contagion:** his read interior pulls the agent's interior.
- **Mirroring:** the E-block completion of his read is, by construction of the swap, close to his expression in the agent's coordinates. It pulls the agent's own expression block, which the face readout decodes (§7.1). **Mirroring emerges as pattern completion**, moderated by whatever else the present recalls.
- **Self and other stay apart** through the gain asymmetry π_res < π_own (Gallese's "gain asymmetry in the shared mechanism"). π_res is fitted on Seamless by self-supervised sequel likelihood: does the read improve prediction of one's own next 3 s? Copying is neither prevented nor targeted.

### 4.4 The per-person baseline and the gates

- **T_j:** his per-channel median and MAD over all his past sessions, with F0 in semitones from his long-run median. It is consolidated nightly, and the population prior is used for his first 30 minutes. All P-block content is T_j-normalised before entering any query: **he is read relative to himself.**
- **The person code m_j** is inferred without labels by clustering a voice embedding (pooled Mimi latents) and face geometry. A new code is created when no cluster fits.
- **The own-voice echo** is masked from the P block, from the presence gate and from every intake while the agent speaks, plus 300 ms. Episodes written during own speech carry a masked P-voice sub-block.

### 4.5 Genuine versus polite, through one's own body

A polite smile and a genuine one differ in the agent's own episodes only if **the agent's own face** differed in moments with different interiors. Today the avatar's read-back shows only a mouth smile (AU6 ≈ 0). Until the face work widens it, **the agent cannot tell a Duchenne smile from a polite one through its own body.** The distinction can still arise through prosody, words and sequel: "when I smiled like that and my voice did this, what followed was nothing more". This is stated in §10.

---

## 5. Needs as structure: satiety memories that carve the recollection landscape

### 5.1 The operation: satiable retrieval

Stated on its own:

**Inputs:**
- the query ξ;
- the memory (X, log s, R), with R ∈ ℝ^{N×4} the relief tags;
- per need n, a satiety memory 𝓩_n = {(z_j, a_j, t_j)}, with z_j ∈ ℝ^{d_n} locations in a need-specific sub-space P_n x of the pattern space.

**Read the satiety field at every candidate key:**
- σ_n(q, t) = ω_g σ_n^glob(t) + (1 − ω_g) Σ_j a_j e^{−λ_n(t−t_j)} κ_n(P_n q, z_j);
- κ_n(u, z) = exp(−‖u − z‖²/2ℓ_n²);
- σ_n^glob(t) = Σ_j a_j e^{−λ_n(t−t_j)}.

**Deficit field:** δ_n(q, t) = (θ_n − σ_n(q, t))₊ / θ_n, in [0, 1].

**Tilt:** b_i = log s_i + Σ_n η_n [ D(δ_n(x_i)) − D((δ_n(x_i) − r_{i,n}/θ_n)₊) ], with D(δ) = δ²/2.

**Retrieval:** p = softmax(β XᵀΛξ + b), and the state update is the CCCP step of §2.2.

**Intake writes (when intake happens):**
- 𝓩_n ← 𝓩_n ∪ {(P_n ξ_t, a_t^{rel}, t)}, where a_t^{rel} = min(a_t, θ_n − σ_n(ξ_t, t))₊ is **the clamp: surplus is not stored**;
- entries older than 5/λ_n are merged into the global term.

**What it computes:**
- **a content-specific, history-dependent, self-extinguishing preference over memories**;
- each moment's pull is exactly the drive reduction it would bring, **given what has already been consumed in that region of experience**;
- it falls to zero once the region is filled, and grows back at rate λ_n.

**Cost:** for N_c candidates and |𝓩| intake events, O(N_c · |𝓩| · d_n) for the satiety read plus the usual O(N_c D) for the settle. With N_c = 2,048, |𝓩| ≤ 4,096 and d_n = 64, that is about 0.5 G MAC per tick in the worst case. In practice it is ≤ 50 M, because 𝓩 is pre-merged into ≤ 256 kernel centres per need (§9).

**The concrete behaviour it gives that a fixed-bias retrieval cannot:**
- After 30 minutes of laughing with him, the bond field is filled **in the region of joking-with-him**. Recollections whose relief came from joking lose their tilt, while recollections whose relief came from quiet attention, or from his words, keep theirs. **The agent's pull shifts from play to quiet contact with no learned weight changing.** This is sensory-specific satiety, transposed to affiliation.
- When he leaves for the night, every region leaks back at rate λ_b, and tomorrow's tilts are back.
- **Variety is bounded** (§5.4, rate identity), so the agent cannot farm affiliation by cycling through kinds of contact.

### 5.2 Relief tags: what each lived moment did for each need

r_{i,n} is the intake (bond, novelty) or relief (safety, rest) recorded within 0–5 s after episode i, located at that episode. It is **a recorded consequence**, not a learned value: no gradient ever fits it. It is filled in when the window closes. Population entries carry r = 0, except the innate bond seed (§5.3), which tags 𝓟 entries in which the Seamless person's partner showed the seed. **That gives a weak day-1 bond tilt through others' moments.**

### 5.3 The bond need

**The innate seed** (forms only; constants innate, swept):

s_t = π^p_t · [ ω_f ⟨ẽ^his_t − ê^refl_t, u_sat⟩₊ + ω_g g^mut_t (1 − spk^own_t) + ω_v m^echo_t ⟨ṽ^his_t, u_sat^voice⟩₊ ]

- ẽ^his_t is his T_j-normalised face, and ṽ^his_t his prosody, in the agent's reader coordinates.
- **u_sat is the agent's own satiety display e_sat as rendered and read by its own reader: "what my own relief looks like, through my own eyes".** u_sat^voice is its prosodic counterpart.
- ê^refl_t is **the predicted reflection of the agent's own recent expression in his face**, retrieved from memory, keyed by the agent's own E block over the last 1 s and completed to his P block in the next 1 s. **Mimicry returns of the agent's own smile do not count as his affiliation.**
- g^mut is mutual gaze while the agent is not speaking.
- m^echo is the own-voice mask.
- **The presence gate π^p** (IS-9, kept):
  - a face detected with confidence ≥ 0.5 **and** landmark motion variance above the reader's noise floor over the last 2 s; or
  - his voice activity in the last 5 s, excluding own speech plus 300 ms.

**The intake estimate, learned by living through memory:**
- **k̂_t = π^p_t · [ ω s_t + (1 − ω) Σ_i p^read_{t,i} ā_i ]**, where ā_i is the seed recorded within 2 s after own episode i, and p^read is the partner-read's retrieval distribution.
- The second term is **the conditional expectation of the seed given everything his present configuration recalls**:
  - his words;
  - prosody with his face away;
  - the situation.
- So **"I missed you", said with his face turned away, satisfies the bond need to the extent that such moments in the agent's own past came with genuine warmth.**
- By the tower property, when the memory is calibrated, E[k̂] = E[s]. **Learned cues can sharpen the estimate of the affiliative cause but cannot inflate total intake beyond what the seed delivers.** That is the answer this design gives to C3 (iii): unbiasedness relative to the innate seed, not relative to his expressions in general.

**The satiety memory 𝓩_b lives on P_b:** the person code plus the kind-of-contact sub-space of the S and P blocks (64-d). The constants (innate, swept, C5):
- **leak λ_b:** half-life 8 h of session time, with deprivation integrating between sessions;
- **intake gain** set so that about 20 minutes of moderate seed fills θ_b from empty: **fast satiation, slow deprivation** (Liu…Dulac);
- **the plateau:** δ ≤ 1 by the clamp;
- **ω_g = 0.5.**

### 5.4 The carried constraints and the satiation derivations

**(iv) The pull fades to exactly zero.**
- Wherever σ_b(x_i) ≥ θ_b, δ_b(x_i) = 0, so ΔD_b(i) = D(0) − D(0) = 0, and episode i carries no bond tilt.
- The salience gain G_P = 1 + γ_b δ̄_b → 1.
- The draft-selection need term (§7.4) is a sum of ΔD terms, so it is 0.
- The bond seed still enters the I block as an observation (the agent still *sees* warmth), but nothing pulls behaviour toward more of it.
- **At satiation, the bond need's effect on behaviour is exactly zero.** [proved, from the clamp and D′(0) = 0]

**(i) The value ceiling.**
- For any candidate set and any memory, η_n ΔD_n(i) ≤ η_n D(δ_n(x_i)) ≤ η_n/2. So the need part of any episode's score is bounded by the **current** drive at its location.
- The draft-selection value of any draft is Σ_i p_i^(k) Σ_n η_n ΔD_n(i) ≤ Σ_n η_n max_q D(δ_n(q)): the current drive (Keramati/Laurençon in one-step form).
- **No choice can be valued for raising his expressions above what the deficit needs:** relief beyond δ is clipped by (δ − r)₊. [proved, one-step]
- The multi-step form is not claimed: there is no planner (§10).

**(ii) The rate identity, in field form.**
- For the global term with the clamp, the effective σ̃ obeys dσ̃/dt = −λ_b σ̃ + a_t 1[σ̃ < θ_b], so σ̃ ≤ θ_b.
- The relieving intake over [0, T] is therefore I_rel = σ̃(T) − σ̃(0) + λ_b ∫σ̃ ≤ θ_b + λ_b θ_b T.
- **The long-run relieving intake rate is ≤ λ_b θ_b, a property of the agent's own body and not of how easily he smiles.**
- **The variety bound.** Intake relieves at location q only if δ(q) > 0, which requires ω_g σ^glob < θ_b. So the total relieving intake rate summed over all regions is ≤ λ_b θ_b / ω_g.
- **Cycling through kinds of contact can at most double (ω_g = 0.5) what a fully global need would take.** [proved, under the clamp]

**(iii) The estimator.** Unbiased for the innate seed's conditional expectation, as above. **Residues, stated:**
- genuine warmth within 1 s after the agent's own smile is partly discounted as reflection;
- reflection later than 1 s counts as warmth;
- a replay, a television, a video call in view, or a third party's warmth can feed the seed (a still photo mostly cannot, because of the motion term);
- the mouth-only face read (§4.5).

**The other carried constraints:**
- **intake only while he is present:** π^p multiplies everything;
- **per-person baseline:** T_j;
- **own-voice echo masked:** m^echo and the P-voice mask on writes;
- **nothing learned targets his expressions:**
  - every learned parameter is fitted by completion or prediction likelihood, distillation, or contrastive key separation (§7);
  - no loss, target or sample weight is intake, relief, valence or any function of his expressions;
  - the satiety memories, relief tags and seed tags are recorded, never fitted;
  - consolidation priority (§6.2) is gain × use, where gain is prediction improvement and use is expected future retrieval mass. The use term includes the need tilt, so it too fades at satiation. It is a sampling priority, not an objective.

### 5.5 The other three needs: the same structure, different seeds

| Need | Satiety memory location P_n | Intake or relief seed (innate form) | What its field does |
|---|---|---|---|
| **Novelty** | the S and W blocks (topic and situation) | a_t = 1 − max_i sim(x_new, x_i) at each write: **the memory's own novelty** | curiosity as a deficit field over experience-space: in regions where nothing new has happened lately, the tilt favours recalling moments that were followed by novelty (asking, changing topic). Satiable per region |
| **Safety** | the person code plus the S and P blocks | calm present time adds; **innate startle and orienting events subtract** (negative amounts) at their location; the clamp holds at θ | **threat-specific wariness:** near the location of a past startle (this person, this kind of sound) the deficit is high, and recall tilts to moments that restored safety (withdrawal, gaze aversion, calm). **Extinction** emerges as calm time refills the region |
| **Rest** | mostly global (ω_g = 0.9); local on the turn state | own listening and silence add; own speaking effort subtracts | after long own speech, recall tilts toward moments of listening; this shapes turn-taking through the sequel blocks |

**What "needs as structure" means here:**
- **each need is a field over the agent's experience-space**, stored as a memory of where it was recently satisfied;
- each episode's pull is that field evaluated at the episode;
- **satiation is the memory having filled the region.**

There are four needs, but each is a function over a 64- to 256-dimensional space with up to thousands of centres, not a gauge.

---

## 6. Learning by living

### 6.1 Online, in conversation: no gradient steps, only writes

| What changes | How | Signal |
|---|---|---|
| 𝓔 | append novel conjunctions, merge repetitions (§2.5) | the lived stream |
| Strengths log s_i | increment on merge; **increment on strong retrieval** (p_{t,i} > 0.2), which is waking reactivation | use |
| The four satiety memories | intake writes (§5.1) | the seeds |
| Relief and seed tags of recent episodes | filled when their 3–5 s windows close | recorded consequence |
| T_j, m_j | running median and MAD, and cluster updates | his features |
| c_t | the drift | recall |
| The **re-tag window** | an episode retrieved with p > 0.2 **and** followed by a large sequel prediction error becomes **labile for 10 minutes**: its C and I blocks are moved 10 % toward the present's, while the original copy of every block is kept in the raw store (Nader; reconsolidation) | prediction error at retrieval |

Online, the slow parameters are fixed. **The memory is the fast learner: one-shot, non-parametric and non-interfering**, as in CLS.

### 6.2 Nightly consolidation (on the Mac, Principle 7; features only)

The order follows memory-replay-synthesis §2.

1. **Re-encode** the day's raw feature windows through the current encoder. Recompute the key heads for the day's episodes.
2. **Prioritised, context-reinstated replay** into the slow adapters (LoRA rank 16 on the encoder, key and value heads, readouts; ≈ 12 M parameters).
   - **Sampling:** P(i) = (1 − ρ) U_cov(i) + ρ p_i^α / Σ p^α.
   - **Priority:** p_i = **gain_i × use_i** (Mattar and Daw):
     - **gain_i** is the current completion loss of episode i's Q and I blocks under the adapters, decayed by its replay count (only gain falls with replay);
     - **use_i** is the episode's expected future retrieval mass, estimated from the day's co-retrieval graph (a successor-like occupancy);
     - both are modulated by the encoding arousal ζ inside a symmetric ±60-min window (synaptic tagging and capture).
   - **Coverage U_cov** is uniform over a reservoir of the whole own past and 𝓟 (Isele and Cosgun via Hayes 2021). Mixture: ρ = 0.5, with 50 % fresh day data and 50 % replay (CLEAR, Rolnick).
   - **Context reinstatement (T2):** every replayed episode is replayed with its stored C block and person code as conditioning. This is the lesion that should remove partner specificity (memory-replay-synthesis L1).
   - **Losses:**
     - the pretraining completion losses on replayed windows;
     - **distillation to the previous night's outputs on a fixed probe set** (function-space anchoring; temperament as what stays fixed);
     - an EWC term with decayed Fisher on the adapters only.
3. **Mixture reduction: basins become schema.**
   - Find metastable basins of the day's 𝓔 (§3.4, method 2).
   - **For each basin visited on ≥ 3 days with stable sequel statistics, write a schema prototype** to 𝓢:
     - its pattern is the strength-weighted mean;
     - its W pointers are the basin's verbatim spans;
     - its strength is the basin mass.
   - Member episodes' strengths decay faster afterwards: the index shifts from episode to schema (Teyler and Rudy, as restated by Goode 2020).
   - **Schema-consistent new episodes are absorbed in one night** (Tse; McClelland 2013): if a new episode falls in an existing schema basin with low completion loss, its merge is direct.
4. **Dreaming: chained recall that composes the unlived.**
   - From seeds sampled by priority, run R = 5 steps of **generalised recall** (REMERGE, Kumaran 2016):
     - settle;
     - take the settled completion as the next query, with a random block masked;
     - settle again.
   - Each chain links episodes never experienced together. For example, A's situation with B's sequel, through a shared interior.
   - Chains whose final completion has low energy (coherent) **and** lies outside the convex hull of any single basin are written to 𝓓 at strength 0.1 s₀:
     - marked as dreams;
     - never quoted to Claude;
     - **able to become basins if waking experience later falls into them.**
   - **This is how the agent comes to have felt-states it never lived.** Dreams decay unless waking retrieval touches them.
5. **Strength dynamics** (§6.4), the IVF index rebuild, the φ PCA refresh, and the T_j consolidation.

**Estimated cost on the M1 Pro:** re-encoding about 108 k ticks × 2 streams is minutes. Replay of about 1 M tick-steps through the adapters is 30–90 min. Basin detection and the index rebuild take about 10 min. Dreaming at 10⁵ chains × 5 settles is about 5 min.

### 6.3 What each stage of life looks like

| Period | Memory | Emotion |
|---|---|---|
| Day 1 | 𝓟 dominant; 𝓔 small | borrowed basins; needs act through reflexes and the weak seed tilt on 𝓟 |
| Weeks 1–4 | 𝓔 tens to hundreds of thousands; the first schema | **own basins with this partner** appear; the partner read starts to complete from own interiors |
| Months 2–4 | 𝓔 near its cap; 𝓢 thousands; 𝓓 active | own emotion concepts (schema basins); person-specific wariness and warmth; dreams form composites |

### 6.4 Stability against forgetting, weeks to months

The argument, piece by piece:
1. **Storage cannot be overwritten.** Episodes are separate patterns, so a new episode changes the landscape only by adding a component (catastrophic interference in storage is impossible). Interference exists only as **retrieval competition**. That competition is controlled by:
   - separation (contrastive key training, §7);
   - β = β₀ log N_eff;
   - capacity exponential in the effective dimension (Ramsauer Thm 3; our patterns are not random, so this is a direction, not a bound).
2. **Forgetting is a declared, power-law process.** Each entry's strength is a Benna–Fusi chain:
   - u^(1) = log s, with du^(k)/dt = (C_{k−1}/C_k)(u^(k−1) − u^(k)) + (C_{k+1}/C_k)(u^(k+1) − u^(k)), and C_k = 2^k;
   - reinforced by merges and waking reactivation;
   - memory decays as t^(−1/2), **and memories that keep being recalled persist** (McClelland: waking reinstatement refreshes).
   - At the cap, the lowest-strength non-schema entries are evicted, and their raw windows are kept on disk for re-encoding at most.
3. **Slow parameters change only at night**, under:
   - interleaved replay of the whole past and 𝓟;
   - function-space distillation;
   - decayed-Fisher EWC on adapters only.
   The base encoder is frozen after training. Plasticity is protected by layer norm (Lyle) and by re-initialising low-utility LoRA rank components (continual backprop, Dohare).
4. **Index maintenance.** Each episode caches the frozen base encoder's hidden state at its tick (1.5 KB, on disk). Nightly adapter changes recompute keys from the cached states in seconds. A base-encoder upgrade (rare) re-encodes from raw feature windows over a weekend. **The past stays readable across upgrades** (memory-replay-synthesis L9).
5. **What learning converges to** (D2), stated as limits and not proved:
   - **(a) The memory content** is a strength-weighted empirical measure of lived episodes with power-law recency. The retrieval density is a kernel estimate of that measure at bandwidth (βΛ)^(−½), which **tracks a changing partner** (the constant-plasticity, stationary regime of Benna–Fusi).
   - **(b) The adapters,** under replay with a 50 % fresh share, approach a recency-weighted mixture of days (Shin's derivation, in shin-2017-deep-generative-replay). With anchoring, they move to a region, not a point (Gordon).
   - **(c) The closed loop:** the data depend on the agent's own behaviour, so only existence of a fixed point is available (Brouwer on the compact set of §2.2, with soft retrieval). Uniqueness is not claimed.

---

## 7. Outputs

### 7.1 Face

**The own-expression block is completed by the main settle.** ξ_t^E is "the expression my past self had in moments like this", plus resonance from the partner read (§4.3) and the observed own expression (proprioception, at precision π_own). A learned decoder then produces the avatar's controls:

ĉ^face_t = Proj_box( g_self⁻¹( ξ_t^E + Δ_θ(ξ_t) ) ).
- g_self⁻¹ is the learned inverse of the render-and-read map (§4.1).
- Δ_θ is a small learned correction trained on Seamless: predict a person's next-100-ms AU from the settled state.
- Proj_box is the **innate physical limits**: each control's range and its rate limit per tick.
- Output at 30 Hz by interpolating between 10-Hz settles, with innate blink and breathing added.

**Innate reflexes** bypass the settle and add directly, within the physical limits:
- startle (a transient detector as in IS-9 §4);
- orienting (head and gaze to sound onset);
- gaze aversion at sustained mutual gaze beyond an innate limit;
- **the satiety display e_sat when bond intake relieves a deficit**: gain ∝ −ΔD_b, exactly 0 at satiety.

### 7.2 Voice (prosody targets for Kokoro af_bella)

Kokoro computes per-phoneme durations and frame-level F0 and energy curves internally (kokoro-82m.md, `forward_with_tokens`). The engine replaces them before the decoder:
- **F0:** F0_pred + Δ_F0. Δ_F0 is a semitone offset contour decoded from ξ^E's prosody sub-block and from the recalled own-utterance prosody of the top episodes with W content. It is anchored to the agent's own median.
- **Energy:** N_pred · exp(Δ_N).
- **Durations:** pred_dur · exp(Δ_dur), the rate.

The decoders are trained on Seamless: predict a speaker's next-utterance F0, energy and rate statistics from the settled state at the turn onset. **Physical limits:** a pitch range (±7 semitones about the median), an energy range, a rate range of 0.8–1.25. Whether the decoder follows edited curves faithfully must be measured (kokoro note).

### 7.3 Timing: onsets, backchannels, laughs

- **The move codebook.** 64 entries, clustered without labels from 2-s own-behaviour snippets in Seamless: voice onset types, short vocalisations, nods, laugh-like bursts, silent attention.
- **The hazard** over moves combines VAP's projection outputs (MaAI en_kyoto, unchanged) with the **completed sequel block ξ_t^Q**, which literally says "what I did next in moments like this":

h_k(t) = softplus( w_kᵀ [ξ_t^Q ; ξ_t^S ; VAP_t] + b_k ).

It is trained by point-process likelihood on Seamless listener and speaker onsets. VAP keeps sub-100-ms precision; the state modulates which move and how soon.
- **Laughs** are moves. Whether the agent laughs depends on whether the present recalls moments in which it laughed next, which with living means **its own shared laughs with him**.

### 7.4 Coupling to Claude (no numbers or words about the state in the prompt; K9)

1. **What comes to mind becomes context: recollection snippets.**
   - When a turn is drafted, the top episodes by p_t that carry W content contribute **verbatim** transcript spans: own words and his words, with their time.
   - They enter Claude's context as earlier-conversation excerpts. No tag, score, label or number accompanies them.
   - **Mood-congruent recall, repair recall and person-specific recall** therefore shape Claude's words **through content**, as Faul and LaBar's retrieval route does in people.
   - Only verbatim spans are used. Composites (metastable blends) and dreams never become text, because blends would be false memories (Faul and LaBar).
2. **Processing style, from retrieval geometry, with no text.**
   - Retrieval entropy sets how many snippets and how long: broad, diffuse recall gives more, shorter, varied excerpts; sharp episodic recall gives one or two long ones.
   - Optionally it sets the effort level. This is the assimilative-versus-accommodative route of the dual-force and AIM findings.
3. **Draft selection** (K = 4 drafts per turn, ≤ log K nats per choice).
   - Each draft d_k is embedded into the own-words sub-block and settled as a hypothetical present, giving the predicted sequel and relief.
   - Score_k = log p_style(d_k) + Σ_i p_i^(k) Σ_n η_n ΔD_n(i), where:
     - **log p_style** is the draft's likelihood under the recalled own-utterance embeddings (the agent's lived manner of speaking);
     - **the second term is expected drive reduction**, which is satiable and 0 at satiety (§5.4).
   - Choice is softmax over the scores. This is L25 as narrowed: valued by the drive reduction of satiable needs, never by an unbounded function of his predicted expressions.

---

## 8. Training spec

### 8.1 Data (cloud; public data only)

- **Seamless Interaction, all 4,065 h** (both roles):
  - audio from the HF `extras/` audio shards (about 3 TB transferred, then discarded after feature extraction);
  - transcripts with word times;
  - VAD (100 Hz);
  - **FAUValue AUs (24-d, 30 Hz) where they exist**: V00 (v1 and v4) and most of V02 (v4 only), about 2,200 h, with head pose and gaze from the movement features;
  - relationship and session metadata (familiar/stranger, session order).
  - **The face block is masked where AUs are absent.** The denylisted emotion files are never fetched.
- **Features per person-stream at 10 Hz:**
  - **Mimi latents**, because the live Kyutai STT runs on Mimi at 12.5 Hz, so the same features exist live; resampled to 10 Hz;
  - F0 and energy (pitch tracker), VAD;
  - word embeddings (a small causal text encoder; the same model live);
  - AUs, head pose and gaze.

  About 1.3 KB per tick: **≈ 380 GB of features** for 8,130 person-stream-hours.
- **Ticks:** 4,065 h × 36,000 = 146 M per stream, **293 M person-ticks** per epoch.
- **Live reader bridge (must be measured):**
  - the live AU reader (LibreFace or equivalent) and Seamless's FAUValue differ;
  - an affine-plus-monotone per-channel input adapter is fitted on about 20–50 h of Seamless video run through both readers;
  - the same reader reads the avatar's own rendered face.

### 8.2 Architecture and sizes

| Part | Size |
|---|---|
| **Dyadic streaming encoder:** 12 layers, d = 768; 10 Gated DeltaNet layers (α ≤ 0.999, unit keys) and 2 sliding-window attention layers (window 20 s); shared weights for both people, with a role embedding, plus 2 cross-person layers | ≈ 85 M + 10 M |
| Block projections (S, E, I, P, Q, W, C), key/ANN heads, the role-swap summary | ≈ 8 M |
| The block-precision network Λ_θ (an MLP from c and S to 7 positive scalars), context drift (W_c, γ), β₀, the source prior | ≈ 1 M |
| Readouts: face correction Δ_θ, prosody decoders, timing hazard, VAP auxiliary head | ≈ 5 M |
| **Trainable total** | **≈ 110 M** |
| **𝓟**: 262,144 × 1,152 (int8) plus tags | ≈ 0.32 GB |

### 8.3 Stages and losses

**Stage 0, features (≈ 10–15 A100-h, plus a CPU instance for transfer).** Mimi encoding of about 8,130 stream-hours, pitch, and text embeddings.

**Stage A, encoder pretraining (self-supervised; about 10 epochs; ≈ 12–18 A100-h).**
- Multi-horizon latent prediction for each person, SPR/JEPA style (schwarzer-2021-spr): predict EMA-target encoder latents at +0.1, +1 and +3 s, with a cosine loss and stop-gradient.
- Masked-feature reconstruction of AUs, F0 and energy, VAD, and Mimi first-codebook tokens.
- The VAP objective as published (2-s voice-activity projection) as an auxiliary head.
- Predicting his features is **knowing**, which is allowed. No loss is an objective over his expressions in behaviour.

**Stage B, recollective training (≈ 6 epochs; ≈ 15–22 A100-h).** For person j at tick t (sampled at 2 Hz):
- **Memory = own past ∪ 𝓟_pre ∪ in-batch population**:
  - own past is j's episodes from **earlier** interactions (session order) and from earlier sessions. For repeat actor pairs (up to 12 sessions) this includes the shared history;
  - 𝓟_pre is a stage-A prototype bank refreshed every 2,000 steps.
- **Settle, then compute four losses:**
  - **L_seq, sequel completion:** mask Q and I, settle, and predict j's own next 3 s (Gaussian NLL on features, point-process NLL on onsets) and k's response;
  - **L_read, reading through own body:** swap k's expression and words into j's own slots (§4.2), settle on j's memory, and predict **k's** sequel. This trains the swap pathway, the role-swapped summary and π_res;
  - **L_res, resonance:** do j's own sequel predictions improve when ξ^read enters as evidence? This fits π_res;
  - **L_sep, key separation:** InfoNCE between an episode and its own later recurrence against in-bank negatives, which spreads patterns for capacity.
- **Gradients** flow through the softmax to the query and to the **key heads applied to cached base states** of bank entries. The cached states are frozen, which keeps the memory fresh without re-running the encoder over the bank.
- **The source prior b_src(log|own|)** is learned across people. Their own-past size ranges from about 10 minutes to 7.5 h, a 45× range.

**Stage C, population memory (≈ 3–4 A100-h).**
- Encode all 293 M person-ticks, segment into about 20 M episodes, and reduce the mixture to 262,144 prototypes (FAISS k-means in the Λ-metric, strength = cluster mass).
- Tag the innate bond seed on the prototypes.

**Stage D, readouts and the body (≈ 3 A100-h plus offline rendering).**
- Train the face correction, prosody decoders and timing hazard on the settled states.
- Learn g_self and its inverse from **about 1 M babbled avatar renders**, read by the live reader. These are rendered headless, on the cloud or on the Mac.

**Stage E, sessions in sequence with simulated nights (≈ 5–8 A100-h).**
- Run the full online-plus-nightly loop over Seamless persons' sessions in order, with consolidation between sessions.
- Tune the declared constants that the data can inform: write threshold θ_w, κ_s, the replay mixture ρ and α, the schema thresholds, the chain length, the dream strength.
- The **needs' constants are not tuned here**: they are innate (F2: not identifiable from Seamless).

### 8.4 GPU, hours, cost

- **GPU:** A100 80 GB (RunPod Secure, $1.79/h), or H100 at about 2× throughput for $2.89–3.99/h.
- **Main run:** Stage 0 at 12 h, A at 15 h, B at 18 h, C at 4 h, D at 3 h, E at 6 h. That is **≈ 58 A100-h ≈ $105**. Add transfer and storage (3 TB in, about 0.4 TB of features, about a week of a volume) at **$20–60**: **≈ $120–170 per main run.**
- **Basis:** 6 × 110 M × 293 M × 2 streams ≈ 3.9 × 10¹⁷ FLOP per epoch for the encoder, plus retrieval at 2 Hz (about 59 M queries × 0.26 GFLOP for bank scoring, × 3 for the backward pass) ≈ 4.6 × 10¹⁶. At 15–30 % MFU on bf16 that is **1–2 A100-h per epoch**. The uncertainty is about 2–3×; data movement, not compute, is the real cost (gpu-cost note).
- **Sweep:** 12 configurations of stages B–E at 2 epochs, reusing Stage A:
  - β₀ schedule;
  - block dimensions;
  - θ_w;
  - the bank size of 𝓟 (2¹⁶, 2¹⁸, 2²⁰);
  - the Λ network on or off;
  - the context drift γ;
  - with and without dreams.

  At about 8 A100-h each that is ≈ 100 A100-h, plus two Stage A variants (≈ 30 A100-h): **≈ 130 A100-h ≈ $230 plus $60–200 of transfer ≈ $300–450.**

---

## 9. Inference spec (M1 Pro 16 GB; the live stack measured at 8.9 GB without the state)

| Item | Estimate |
|---|---|
| Encoder: 95 M params, fp16, 0.19 GB; two streams batched | weight-read-bound ≈ 1.3 ms; **3–6 ms** with kernel overheads (MLX) |
| ANN search (IVF-PQ over ≤ 1.38 M entries, 128-d): two queries (main and read) | **≈ 1–2 ms** on CPU |
| Settles: 2 × 3 iterations over 2,048 candidates × 1,152 (int8 dequantised) | ≈ 14 M MAC, **< 0.5 ms** |
| Satiety reads: 4 needs × ≤ 256 merged centres × 2,048 candidates × 64 | ≈ 0.13 G MAC, **≈ 0.5 ms** |
| Context drift, readouts, hazard | **≈ 1 ms** |
| **Per 100-ms tick** | **≈ 6–12 ms** (to be measured) |
| Memory at the cap: 1.38 M entries × 1,152 B (int8) = 1.59 GB; ANN codes and centroids ≈ 0.2 GB; tags 0.09 GB; encoder 0.19 GB; adapters, caches and satiety memories ≈ 0.2 GB | **≈ 2.3 GB** |
| Memory in month 1 | ≈ 0.7 GB |
| Disk | raw feature windows ≈ 130 MB per lived day; cached base states 1.5 KB per episode (≈ 1.5 GB at the cap) |

**Beyond the cap,** or for years of living: product quantisation of the S and Q blocks (8×) keeps everything under 1 GB, at a cost in completion precision. Not designed in detail; open.

**What must be measured:**
- the tick time p50/p95 with the whole stack running (STT, TTS and VAP compete for the GPU);
- IVF recall at nprobe 32 versus exact retrieval, and the truncated-softmax tail mass;
- MLX versus PyTorch MPS for the Gated DeltaNet step mode;
- memory growth per lived hour;
- nightly consolidation wall time;
- the reader bridge's agreement;
- Kokoro's fidelity to edited F0, energy and duration curves.

---

## 10. Evaluation (information for after the choice; not for selection)

### 10.1 Published benchmarks and protocols, as published (floors)

- **VAP evaluation** (vap-turn-taking.md), as published:
  - shift/hold balanced accuracy;
  - shift prediction 500 ms ahead;
  - backchannel prediction;
  - **plus** the same on Seamless held-out people. The floor is VAP without the state.
- **Full-Duplex-Bench v1 and v1.5**, with the whole live stack:
  - pause handling and backchannel (TOR, frequency, JSD);
  - smooth turn-taking latency;
  - user interruption;
  - overlap handling.
- **Listener facial reaction protocols** (REACT challenge metrics as published; react-challenge-baselines.md, song-2025, song-2026): FRCorr, FRDist, FRDiv, FRVar and FRSyn, on the agent's face readout. The face floor.
- **Continual learning on Seamless sessions in sequence:**
  - GEM ACC, BWT and FWT (lopez-paz-ranzato-2017), with the frozen Seamless-pretrained model as the FWT baseline;
  - De Lange's min-ACC, WC-ACC, WF¹⁰/WF¹⁰⁰ and WP¹⁰/WP¹⁰⁰ (no task boundaries needed);
  - CLEAR's next-session score as the headline lived number;
  - **tasks** = sessions; **A(E_i, f_n)** = sequel prediction log-likelihood on held-out interactions of session i after night n.
- **Optional, for the Claude memory route:** LongMemEval's knowledge-update and abstention probes (wu-2025-longmemeval) as published, with the recollection snippets as the agent's memory.

### 10.2 Long-horizon tests from Seamless in sequence

- **Repeat actor pairs** (195 pairs in V00, up to 12 sessions):
  - run the full loop (online writes, nights between sessions, compressed time, stated as compressed);
  - **predictions:**
    - the share of retrieval mass on own and schema entries (versus 𝓟) rises across sessions;
    - partner-specific sequel prediction improves on the pair's later sessions more than on a held-out stranger;
    - the number of exposures needed to absorb a schema-consistent new contingency falls (Tse).
- **V02 within-person familiar/stranger contrast** (205 participants): basins entered with the familiar partner differ from those entered with strangers, beyond person-level means.
- **Planted change probes:**
  - swap the partner mid-sequence;
  - shift his baseline (T_j) by a planted offset;
  - measure re-adaptation (WP) and retention of the old partner (WF) after the swap back.
- **Several session orders**; reports say that "weeks to months" are simulated.

### 10.3 Design-specific lesions (predictions written now)

| Lesion | Prediction |
|---|---|
| L1: own past removed (𝓟 only) | partner-specific sequel gain → 0; the basins' need dependence vanishes |
| L2: need tilt off (b = log s) | satiation-driven state change disappears; draft choice loses its need term; repair recall falls and congruent recall persists |
| L3: satiety fields global-only (ω_g = 1) | no content-specific shift between kinds of contact (§5.1's laughter → quiet example); the rate bound tightens to λθ |
| L4: context drift off (γ = 0) | mood inertia falls; mood-congruent recall falls; dwell times shorten |
| L5: fixed low β (β m² < 1, contraction) | no metastable basins; one diffuse state; emotion regions are not found |
| L6: swap operator off (read his expression with P-block keys instead) | the partner read no longer completes own interiors; resonance contributes nothing to own sequel prediction |
| L7: relief tags shuffled within person | criterion 1 fails; basins lose need dependence |
| L8: context reinstatement off at night | partner specificity collapses toward a context-free average (memory-replay-synthesis L1) |
| L9: dreams off | fewer novel basins entered over months; no composites |
| L10: write strength from ζ off | rare surprising moments are forgotten as fast as ordinary ones |
| Sham: random C tags with matched marginals | behaves like L8 if reinstatement carries specificity |

**A satiation check** (an implementation check, not evidence about people): feed a held-out highly affiliative Seamless partner stream for hours and verify:
- the bond tilt → 0 region by region;
- draft-selection need term = 0 at satiety;
- the measured relieving intake rate ≤ λ_b θ_b / ω_g.

### 10.4 M6

n_t = [a 64-d PCA of ξ_t ; c_t's 16-d PCA ; the retrieval statistics (entropy, energy drop, ‖J‖, own-versus-population mass)], run causally on each listener's factual inputs under M6 v3's conventions (centred per person, without leakage). The S2 arm forms its query from n_t. Here the natural query is ξ_t itself.

---

## 11. What this design cannot express, and what is open

### 11.1 Cannot express

1. **Felt-states with no precedent in memory.**
   - Every fixed point lies in (Λ+Π)⁻¹(Λ conv(X) + Πo). The state is a weighted recollection, plus what the present observation forces.
   - On day 1 its repertoire is that of Seamless's mostly mild, polite lab conversations: little grief, anger or fear.
   - **Dreams** (§6.2) widen the hull by composition, but only within the span of what was lived or inherited. Anything outside that span, the agent cannot feel.
2. **A rich continuous body.** Interoception is thin: 16 innate channels and four need fields. There is no slow physiology (no heart, breath-chemistry or hormones). Mood is retrieved context, not body chemistry.
3. **Planning.** Retrieval gives a one-step sequel (3 s). The agent cannot represent "if I say this, then he will, then I will…" beyond what is stored as a single sequel. Chained recall could roll out, but not live, and it is not designed here.
4. **Genuine-versus-polite smiles through its own face, today**, because of the mouth-only avatar read (§4.5). It also cannot read features the reader does not measure.
5. **Meaning beyond embedding similarity, below Claude.** His words are read through own past utterances by embedding similarity. An insult and a joke with similar embeddings fall into the same basin until sequels separate them.
6. **Exact affiliation accounting.** The residues of §5.4 (iii) remain: reflection after 1 s, third parties, screens, and recordings in view.
7. **Interiors for the population memory.** 𝓟's "interiors" are encoder latents and sequels, not felt states. Reading the partner on day 1 is through others' bodies, retargeted, and the claim "through my own body" holds **only as far as own episodes have accumulated**.
8. **Sub-100-ms timing.** That stays with VAP. The state chooses the move and shifts its timing; it does not time overlaps itself.
9. **Need constants learned from data.** θ, λ, η, ℓ and ω_g are innate and swept; Seamless cannot identify them (F2).

### 11.2 Open (stated plainly; the design goes on regardless)

1. **The source prior b_src** has to extrapolate from about 7.5 h of own past (the most any Seamless person has) to months. How own and population memories compete at 10⁶ own episodes is untested, and the switch-over could be too early (thin own basins dominate) or too late.
2. **Dreaming's write criterion** ("low energy and outside any single basin's hull") is a sketch. Whether dreams help or pollute (false memories in the state, though never in text) is open, and so are the chain length and dream strength.
3. **Re-tagging (reconsolidation)** can spread a persistent negative context through the memory (Faul and LaBar's "mood as a filter"; Kumaran's runaway replay). Two guards are given: the 10 % move and the kept original. **No proof that repeated reactivation cannot run away** (rumination as a fixed point of night replay plus waking recall).
4. **The reader bridge** from FAUValue to the live AU reader: its fidelity is unknown, and it also governs g_self.
5. **The bond seed's form.** ω_f, ω_g, ω_v and u_sat^voice are declared, not derived. Whether the seed's conditional expectation is calibrated on-policy (the precondition of the tower-property argument) depends on the agent's own behaviour shaping the data. That is unproven, the same Markov-noise caveat as in the obligations' D2.
6. **Capacity in practice.** Ramsauer's exponential bound assumes random patterns on a sphere. Lived episodes are highly correlated (one partner, one room). How many distinct basins the landscape holds at 10⁶ entries, and how much the IVF truncation loses, must be measured.
7. **Training the swap pathway** relies on Seamless people's own past being long enough for "when I looked like that" to have answers (median 56–90 min). The pathway may learn to rely on 𝓟 and under-use own episodes. Stage B's source prior and L_read weighting address this, but untested.
8. **Event segmentation by surprise** decides what an episode is. Its stability across encoder adapters, and its agreement with human event boundaries, are open.
9. **The satiety kernel spaces P_n** are innate block choices with learned metrics from pretraining. Whether "kinds of contact" separate in that space so that the content-specific satiation of §5.1 actually appears, rather than collapsing to the global term, is open (lesion L3 tests it).
10. **Claude's use of verbatim recollections.** Whether excerpts of past exchanges change Claude's replies in the intended way, without being treated as stale history, is an empirical question for the build (the label-equivalence worry in index.md applies to content too).
11. **Nightly compute on the Mac** at the memory cap (basin detection over 10⁶ entries, dreaming, re-keying) is estimated, not measured.

---

## 12. Sources this design rests on (notes in this repository)

- **Memory and retrieval:**
  - mechanism/notes/ramsauer-2021-hopfield-is-all-you-need.md (energy, CCCP, the three regimes, contraction, capacity);
  - mechanism/notes/whittington-2022-tem-transformer.md (β = log N, write only novel conjunctions, block conjunctions);
  - mechanism/notes/george-2021-cscg.md (community detection on transition graphs);
  - mechanism/notes/behrouz-2025-atlas.md (matrix-memory capacity, hence a non-parametric store);
  - park-2023-generative-agents-retrieval.md;
  - mechanism/notes/glover-2026-somatic-marker-echo-reinjection.md;
  - mechanism/notes/thinkflow-2026-latent-user-memory-next-utterance.md.
- **Retrieved context and emotional memory:**
  - mechanism/notes/faul-labar-2023-mood-congruent-memory.md;
  - mechanism/notes/eldar-2016-mood-as-momentum.md;
  - mechanism/notes/kuppens-2010-emotional-inertia.md;
  - mechanism/notes/van-de-leemput-2014-critical-slowing-down-depression.md;
  - mechanism/notes/ma-kragel-2026-emotion-map-hippocampal-prefrontal.md.
  - The temporal context model, CMR, eCMR and CMR3 (Howard and Kahana 2002; Polyn, Norman and Kahana 2009; Talmi, Lohnas and Daw 2019; Cohen and Kahana 2022, "A memory-based theory of emotional disorders") are **cited from the designer's knowledge and not read in this session**. They must be read in the original before any hand-off.
- **Consolidation and replay:**
  - memory-replay-synthesis.md;
  - mcclelland-1995-complementary-learning-systems.md;
  - kumaran-2016-cls-updated.md (REMERGE, generalised replay, index maintenance);
  - mattar-daw-2018-prioritized-memory-access.md;
  - schaul-2016-prioritized-experience-replay.md;
  - nader-2000-hardt-2009-reconsolidation.md;
  - teyler-rudy-2007-hippocampal-indexing.md (abstract only);
  - tse-2007-schemas-rapid-consolidation.md (primary unread);
  - cunningham-chambers-payne-2014-expectation-emotional-memory.md;
  - mechanism/notes/benna-fusi-2016-synaptic-consolidation.md;
  - mechanism/notes/shin-2017-deep-generative-replay.md;
  - mechanism/notes/dohare-2024-loss-of-plasticity.md;
  - mechanism/notes/lyle-2023-understanding-plasticity.md;
  - mechanism/notes/kirkpatrick-2017-ewc.md;
  - mechanism/notes/gordon-2000-sarsa-converges-to-region.md.
- **Needs and bonding:**
  - mechanism/notes/keramati-gutkin-2014-homeostatic-rl.md;
  - mechanism/notes/laurencon-2021-continuous-time-hrrl.md;
  - mechanism/notes/liu-dulac-2025-hypothalamic-social-need-satiety.md;
  - mechanism/notes/lee-chen-tye-2021-social-homeostasis-acute-chronic.md;
  - mechanism/notes/matthews-2016-drn-dopamine-loneliness.md;
  - march-gluth-2025-hunger-attention.md.
- **Reading through one's own body:**
  - mechanism/notes/kilner-friston-frith-2007-predictive-coding-mirror.md;
  - mechanism/notes/rychlowska-2014-blocking-mimicry-smiles.md;
  - mechanism/notes/gallese-2014-bodily-selves-embodied-simulation.md.
- **Models, data and compute:**
  - mechanism/notes/yang-kautz-hatamizadeh-2025-gated-deltanet.md;
  - mechanism/notes/schwarzer-2021-spr.md;
  - mechanism/notes/meta-2025-seamless-interaction.md;
  - seamless-interaction.md;
  - mechanism/notes/mac-m3-measured-dyad-facts.md;
  - mechanism/notes/gpu-cost-and-mac-inference-2026.md;
  - kokoro-82m.md.
- **Evaluation:**
  - mechanism/notes/vap-turn-taking.md;
  - mechanism/notes/full-duplex-bench.md;
  - react-challenge-baselines.md;
  - mechanism/notes/lopez-paz-ranzato-2017-gem-metrics.md;
  - mechanism/notes/de-lange-2023-stability-gap.md;
  - mechanism/notes/lin-2021-clear-benchmark.md;
  - mechanism/notes/wu-2025-longmemeval.md;
  - mechanism/measurements/state-uptake.md (M6 v3).
- **Carried constraints:** to-test/internal-state.md (IS-9): the presence gate, T_j, the own-voice mask, the satiety display e_sat as an innate form, and the startle detector.
