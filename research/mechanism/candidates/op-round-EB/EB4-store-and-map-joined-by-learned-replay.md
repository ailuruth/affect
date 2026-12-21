# EB4: a complementary pair, a store and a map joined by learned replay

Designer EB4, round EB, 2026-12-21. Slot: "a complementary pair": EA2's store (fast, episodic) and EA3's lasting map (slow, consolidated), with the transfer between them learned, in three equations. This is CCEA3's join J1, rebuilt under the EA critiques. No training, no data and no simulation were run. A private count of parameters and a two-line eigenvalue check are in /tmp/claude-0/EB4/. They are not evidence.

---

## The operation (three equations)

Seats: s ∈ {●, ○} are the read seats (● her own, ○ his seat run with her weights), and ρ is the replay seat. Frame t has elapsed time δt_t. 𝓜 is the set of her stored moments (episodes) and 𝒦 is the set of K map columns.

**(1) Read: episodes and columns compete in one softmax.**

  o^s_t = Σ_{i ∈ 𝓜_{t−1} ∪ 𝒦} softmax_i( s_q q̂^s_t · k̂_i + min(0, w_b · z_{i,t} − (t − τ_i) κ_i) ) V_{i,t}

**(2) Store: every moment is kept as a pointer; replay is counted; the weakest are dropped.**

  𝓜_t = top^{b}_{N_max}( { (τ_j, ε_j, R_j + δt_t ρ_{t,j}) }_{j ∈ 𝓜_{t−1}} ∪ { (t, ε_t, 0) } )

**(3) Map: what is replayed is written into the map by a delta rule.**

  W_t = γ_t ⊙ W_{t−1} + η_t ⊙ Σ_{j ∈ 𝓜_{t−1}} ρ_{t,j} [ m_{j,t} ⊙ ( Y_j − (W_0 + γ_t ⊙ W_{t−1}) a_j ) ] a_jᵀ

### Where (projections and data, none a further equation)

Every item below is a linear map followed by one named primitive, a stated MLP or convolution, or recorded data. This is the convention under which Q = XW_Q is not counted in attention.

**The two kinds of item in the read.**
- **An episode j ∈ 𝓜** is a pointer τ_j into her recorded feature stream, plus two stored numbers: ε_j (the surprise at its birth, 2F values) and R_j (how much it has been replayed, one scalar).
  - Its value is V_{j,t} = [m_{j,t} ⊙ Y_j ; m_{j,t}] ∈ ℝ^{2P}.
  - Y_j ∈ ℝ^P is what actually followed τ_j for both people, her first, as bin means over five horizon bins. This is recorded data, read from the stream.
  - m_{j,t} ∈ {0,1}^P is the presence of each coordinate times "this bin had ended by t". A moment's value fills in as its future passes.
- **A column k ∈ 𝒦** is one column of the map. Its value is V_{k,t} = [(W_0 + W_{t−1})_{:,k} ; 1]. Its key k_k ∈ ℝ^{d_k} is a learned parameter. Its standing is a learned constant: w_b · z_k := β_k and κ_k := 0.

**Keys, queries and standing.**
- Moment code: e^s_t = φ_θ(both people's last 2 s, in seat s's order). φ_θ is a stated causal depthwise-separable convolution (width 20 frames) followed by a 2-layer MLP. For an episode, e_j = φ_θ(the window ending at τ_j, her order). It is **recomputed from the stream** with the current θ, never cached across weight updates.
- Context: c^s_t = [e^s_t ; W_o o^s_{t−1} ; seat bit ; log δt_t ; ξ ; p_t]. Here ξ is the self-values flag (§10) and p_t the two presence shares. The previous read o^s_{t−1} is her fast present state.
- Queries: q^● = W_q c^●, q^○ = W_q c^○, and q^ρ = W_ρ c^●. The replay query is a third projection of her own context.
- Episode key: k_j = W_k e_j. The hat means unit norm, so logits are cosines scaled by the learned s_q (and s_a).
- Standing: z_j = [e_j ; ε_j ; log(1 + R_j)], and hazard κ_j = softplus(w_κ · e_j + b_κ). In eq. 2, top^{b} keeps the N_max slots with the largest standing b_{j,t} = min(0, w_b·z_j − (t−τ_j)κ_j). This is the bias term of eq. 1 (see §1 for why ranking by b is exact).
- Birth surprise: ε_t = m_t ⊙ (f_t − μ̂^●_{t−1,1}). This is the residual of her own one-frame forecast, which the forward pass has already computed. It is a projection input, not a density.

**Replay and transfer.**
- Replay weights: ρ_{t,j} = softmax over the top-R slots of ( s_q q̂^ρ_t · k̂_j + b_{j,t} ). These are eq. 1's logits for the replay query, restricted to episodes. ρ_{t,j} = 0 off the top R.
- Map address of an episode: a_j = softmax_k( s_a k̂_j · k̂_k ) ∈ Δ^K. This is where the moment sits among the columns, through its own key.
- Map forgetting: γ = exp(−δt · softplus(a_γ)) ∈ (0,1)^P, one rate per map row.
- Transfer gain: η_t = 1 − exp(−δt · softplus(W_η c^●_t + b_η)) ∈ (0,1)^P. It has 10 groups (person × bin), broadcast over channels. This is zero-order-hold (ZOH) form, so it is per second, not per frame.

**Output** (a stated MLP): (μ̂^s_t, log σ̂²^s_t) = MLP_dec([c^s_t ; W_v o^s_t]). This is both people's next 30 s in five bins, in seat order. Live, the self half of the first bin of μ̂^● drives her face and voice, within their innate limits.

### In words

She keeps two things.
- **The store: every moment she lived**, as a pointer into her recorded feature stream. Its value is what actually followed it for her and for him, filling in as time passes. Its standing in her recall falls with age at its own learned rate. Its standing is set at birth by a learned function of the moment and of how surprising it was, and it is raised or lowered (sign learned) by how often it has been replayed.
- **The map: a fixed-size matrix of K columns.** Each column is a consolidated expectation: what tends to follow moments that land on that column. It starts as the population's map W_0 and is changed only by replay.

Each frame:
- She reads both systems **in one softmax**, from her seat and from his. A specific remembered moment and a consolidated expectation compete for the same read by how well they match the present.
- A third query, the replay seat, picks R stored moments by content and standing. Their recorded futures are written into the map by a delta rule, so a column moves only by what it did not yet predict.

Which moments are kept, how long, which are replayed, how much each replay changes the map, and how long the map holds: all of these are trained heads. None of them is a rule.

**The complementarity is structural, not named.**

| | Value | Standing | Address |
|---|---|---|---|
| Episode | fixed (recorded) | transient (learned hazard) | exact (its own key) |
| Column | rewritable (delta rule) | permanent (learned constant) | shared (soft address over K) |

### Equation count against the parents

| | Lines | Assignments |
|---|---|---|
| EA2 | 3 | read, present state h, store (set map) |
| EA3 | 3 displayed | 4 strict (E, S, W, read) |
| **EB4** | **3** | **3: o, 𝓜, W** |

EB4 joins both parents and is not longer than either.
- EA2's present-state recurrence (its eq. 2) is gone. The fast present is the previous read fed back through c.
- EA2's bias recurrence is gone. Standing is a closed form of stored scalars, inline in eq. 1.
- EA3's elastic half and its yield are gone. The store does the fast job.
- Eq. 2 is shorter than EA2's eq. 3: a slot is (τ, ε, R), with no key, precision, hazard or value fields.
- Eq. 1 carries the standing inline. It is not a recurrence: it is one clipped projection of stored quantities. A critic who counts it separately should note that EA2's eq. 1 carried the same kind of term (½ log λ).

---

## 1. Shapes, parameters, cost

### Features (from training/data/loader.py; nothing invented)

**Targets f ∈ ℝ^F per person, F = 64:**
- face_bs [52];
- head_deg [3];
- voice [9] (VOICE_COLS).

Each is z-scored with train-split statistics computed over present frames only (CCEA2 F6), and clipped at ±5 SD in preprocessing. The clip is data cleaning: it makes the targets bounded, which the boundedness argument below uses.

**Y_j ∈ ℝ^P, P = 2 people × 5 bins × 64 = 640.** Presence-weighted bin means of f over frames (τ, τ+1], (τ+1, τ+5], (τ+5, τ+20], (τ+20, τ+80], (τ+80, τ+300]. That is 0.1, 0.5, 2, 8 and 30 s. The horizon set is a configuration (§10), not a claim about what matters (CCEA3 EA2-S2). A bin's mask is 0 if:
- the person's face_present averaged under 0.5 over the bin (face and head coordinates);
- f0 or the voice columns were NaN throughout (voice coordinates);
- the bin has not ended by the read time t.

**Inputs per person per frame (live-parity only; CCEA2 F5): 70 continuous values.**
- face_bs [52], head_deg [3], head_xyz [3];
- voice [9] with NaN → 0, plus an f0-present flag [1];
- stt_word_emits [1];
- face_present [1].

The offline `speech`, `vad` and `word_onsets` are not inputs. They and the coded `who` / `floor` may be targets or controls (EB6).

**Words:** a text embedding [384], either MiniLM over the live recogniser's words or `text_last` delayed by a configured lag of at least 1 s. It is projected by P_w to 32 dimensions.

**Mimi codes:** off by default (a configuration).

So the per-frame input of both people is 2 × (70 + 32) = 204 values.

### State

| Part | Shape | Notes |
|---|---|---|
| episodes 𝓜 | N ≤ N_max slots × (τ: int32, ε: 128 fp16, R: fp32), about 264 bytes each | pointers into the stream; e_j and keys are cached only while θ is fixed |
| the recorded stream | both people's 204 inputs plus the 640-d future table per frame, fp16 | the store's content. Only frames within [τ_j − 2 s, τ_j + 30 s] of a live slot need to be kept |
| map W | P × K = 640 × 256 = 163,840 | the consolidated part, written only by replay |
| fast present | o^●, o^○ ∈ ℝ^{2P} = 1,280 each; the last first-bin forecast μ̂^●_{t−1,1} ∈ ℝ^{128} | |

### Parameters (d_e = 128, d_k = 32, K = 256, P = 640, decoder width 256)

| Parameter | Shape | Count |
|---|---|---|
| P_w (text) | 32 × 384 + 32 | 12,320 |
| φ_θ: pointwise in, depthwise conv width 20, MLP 128→128→128, LayerNorm | 204·128+128; 128·20+128; 2·(128²+128)+256 | 62,208 |
| W_o (previous read into context) | 64 × 1280 + 64 | 81,984 |
| W_q, W_ρ (queries) | 2 × (32 × 197 + 32) | 12,672 |
| W_k (episode keys) | 32 × 128 + 32 | 4,128 |
| column keys k_k, column standings β | 256 × 32; 256 | 8,448 |
| w_b (standing), w_κ (hazard) | 257 + 1; 128 + 1 | 387 |
| s_q, s_a | scalars | 2 |
| a_γ (map forgetting rates per row) | 640 | 640 |
| W_η, b_η (transfer gain, 10 groups) | 10 × 197 + 10 | 1,980 |
| W_0 (the population's map: the starting body of expectation) | 640 × 256 | 163,840 |
| W_v (read into decoder) | 128 × 1280 + 128 | 163,968 |
| MLP_dec: 325 → 256 → 1280 (mean and log-variance of 640) | | 412,416 |
| **Total** | | **≈ 0.925 M** (counted privately) |

### Two properties of the parametrisation, argued (not simulated)

**(i) Ranking by b is the exact maximal logit.**
- Logits are s_q·cos + b, with |cos| ≤ 1.
- So the largest read weight episode j can ever take is bounded by e^{s_q + b_j}/Z.
- top^{b} therefore drops exactly the slots that no query can lift above the kept ones. This closes CCEA1 EA2-S3: there are no per-slot precisions to break the order.

**(ii) The map is non-expansive and bounded.** Take one row p of W (a vector w ∈ ℝ^K). Eq. 3 reads:

  w ← γ_p (I − η_p S) w + η_p Σ_j ρ_j m_{jp} (Y_{jp} − w_{0p}·a_j) a_j,  with S = Σ_j ρ_j m_{jp} a_j a_jᵀ.

- S is positive semidefinite, and λ_max(S) ≤ Σ_j ρ_j ‖a_j‖² ≤ 1, because each a_j lies on the simplex (‖a_j‖₂ ≤ 1) and the ρ_j sum to 1.
- With η_p ≤ 1, the eigenvalues of I − η_p S lie in [0, 1]. There is no reflection, which closes the EA3 two-seat eigenvalue of −1: there is one replay stream, not two simultaneous writes.
- So ‖w_t‖₂ ≤ γ_p ‖w_{t−1}‖₂ + η_p (B + ‖w_{0p}‖₂), with B = 5 the target clip. Hence ‖w‖₂ ≤ η̄ (B + ‖w_{0p}‖₂)/(1 − γ_p) whenever γ_p < 1.
- If the operator configures a zero forgetting floor (γ = 1), the argument holds only on the span of the written addresses (the LMS argument). Directions never addressed are never written.

### Cost per frame, live (N_max = 4096, R = 8, both read seats)

| Part | Multiply-adds |
|---|---|
| logits for 3 queries over N slots and K columns | 3 · 32 · (4096 + 256) ≈ 0.42 M |
| episode values (top-64 per read seat) | 2 · 64 · 1280 ≈ 0.16 M |
| column read: (W_0 + W) times the column weights, both seats | 2 · 640 · 256 ≈ 0.33 M |
| replay: R residuals and R outer products | 2 · 8 · 640 · 256 ≈ 2.6 M |
| φ_θ for the new frame, both seats; the new slot's key | ≈ 0.12 M |
| decoder, both seats | ≈ 0.83 M |
| **total** | **≈ 4.5 M per 100-ms frame (≈ 45 MFLOP/s)**; negligible on the Mac |

Live memory: 4096 slots × 264 B ≈ 1 MB, plus the retained stream. That is about 16 MB per hour lived if nothing is pruned, and far less after pruning to live slots.

The read over episodes is truncated to the top 64 by logit, as in Memorizing Transformers. That is an approximation of eq. 1's softmax, exact in the limit of 64 → N. It is stated as such and measured on dev (§9).

---

## 2. Training data and objective

**Data.**
- Seamless Interaction, `official_split = train`.
- Evaluation on the `eval_disjoint` dev and test sets and on the `v3_split` person-disjoint test set.
- Other dyadic face-and-voice corpora count only if the operator extracts them with the same pipeline (training/data/).

**Streams.**
- One stream is one (vendor, session) pair, with one of the two people as "her". Every session gives two streams.
- The stream is built from the session cache and iterator (CCEA2 F3; EB6's harness). Interactions are concatenated in a random order each epoch, because Seamless records no order within a session.
- Between interactions sits a **gap**: n_gap = 8 input-free steps whose δt adds up to a learned δt_gap. In these steps:
  - there is no birth, and presence is 0;
  - eq. 1 still reads, eq. 2 still ages the store, and eq. 3 still replays.
- The future table (Y for every frame) is precomputed once per session in the cache. It is both the store's values and the loss targets.

**Objective.**

  L = Σ_t Σ_{s∈{●,○}} Σ_{c} m^s_{t,c} [ ½ log 2π σ̂²^s_{t,c} + (Y^s_{t,c} − μ̂^s_{t,c})² / (2 σ̂²^s_{t,c}) ] / Σ_c m^s_{t,c}  + λ_B KL( 𝒩(W_v o^●_t, σ_B² I) ‖ 𝒩(0, I) ) + λ_c L_NCE

- **The first term** is the masked Gaussian NLL of both people's next 30 s in five bins, in seat order:
  - from seat ●: her future, then his;
  - from seat ○: his, then hers.
  - It is reported in nats per frame per bin. Where EB6's common loss differs (for example continuous horizons or a Bernoulli speech row), EB6's loss replaces this term without changing the operation.
- **The second term is X3 D3, the predictive-sufficiency bottleneck**, on what her read passes to her decoder.
  - During training, W_v o is sampled with reparametrisation. Live, the mean is used.
  - λ_B = 10⁻³ by default. λ_B = 0 is an ablation.
  - It is where unlabelled structure can form (CCEA3 G1, repair 1).
- **The third term is InfoNCE on the real pass only** (CCEA2 EA3-S2 repair; X2 I31). It scores his real next 2 s against the same features shifted by 5–30 s within the stream, by a bilinear read of c^●. The default λ_c = 0.1 is a training hyperparameter.

**Two training devices that make the transfer learnable.** Neither is an equation, and neither is a law about what to transfer.

1. **Store dropout.** On a random 25 % of interactions after the first in a stream, eq. 1's episode terms are masked out of the read. Only the columns are read. Births and replay continue. On those interactions, whatever the previous interactions left only in the store is lost to the read. The loss is lower only if replay had moved it into the map. This is the trained analogue of the complementary-learning-systems lesion argument, used as a training signal: it is the only way the loss can see what the map holds that the store also holds.
2. **Capacity sampling.** N_max is drawn per stream from {∞, 4096, 512}. Under small capacity, the map must hold what eviction drops. The gates are therefore trained in the regime live capacity will impose (CCEA2 EA2-S1(b) objected to eviction in training; here it is sampled rather than always on, so both regimes are seen).

**What the gates learn from.**
- Standing (w_b, w_κ): from every later read of each episode. Their gradient reaches episodes of any age, because b is a closed form of stored scalars and recomputed keys.
- Replay (W_ρ) and transfer (η, γ): from later reads of the columns.
- The gradient path through the map is kept across an interaction boundary (§8). The gap's replay steps, and the last minute before them, are therefore trained by the loss of the next interaction's first minute.

---

## 3. Why this objective makes her state carry what the Principles ask

- **Two timescales of lived structure, with the split learned (Goal: a state that persists across turns and days and is learned by living).**
  - The store keeps any one moment exactly, at once ("the second time"). The map keeps what many moments share.
  - Which moments pass from one to the other is set by:
    - a content-addressed replay query;
    - a transfer gain;
    - a map lifetime.
  - All three are trained by the loss on later conversations of the same pair, with the store partly removed. Nothing presumes that size (EA3), age or use decides what lasts.
- **Consolidation by repetition is reachable, not imposed (closes CCEA3 EA3-S1).**
  - A moment that recurs leaves many slots with nearby keys. Replay over them writes their shared future into the same columns many times.
  - A moment that happens once stays an episode, unless the replay query learns to prefer such moments (it can: ε_j and the key enter its logits).
  - Replay count enters standing with a learned sign. Replayed episodes may last longer, or may fade once the map has taken them up. Data decides.
- **Expectation is recalled, at the richness of attention (brief.md, "Expressive structure").**
  - What she perceives selects, by content, which lived futures and which consolidated expectations she reads.
  - The structure is over episodes (slots), over learned contexts (columns), over people (seats, and his half of every value) and over time (each slot's own clock, the map's per-row rate, the bins).
- **Him through her own life (Principle 3).**
  - His seat reads *her* store and *her* map, with her weights. The values are what followed her own moments, her first.
  - Nothing scores his future directly against her recorded outcomes (closes CCEA3 EA2-S1). The decoder maps the read to his future, with a seat bit, so mirroring can be learned or not. Weight tying is an inductive bias at initialisation, and I say so.
- **Her output head is a habit prior, and living rewrites it (CCEA3 G1, repair 3).**
  - What Seamless trains into MLP_dec and W_0 is the population's habit prior π₀: "people's next faces".
  - Two terms are what living rewrites:
    - the store's values, which are her own lived futures;
    - W, which is what replay consolidated from them.
  - Live, with θ frozen, both keep changing. W_0 does not.
- **Valence is not claimed (CCEA3 G1, repair 4).** Seamless has no body variables, so what is trained is perception, expectation and coupling.
- **Affect reads are label-free reads of the operation (X3 C4).** They drive nothing:
  - the read's mass on episodes versus columns;
  - the entropy of ρ;
  - ‖W_t − γW_{t−1}‖ (how much she is being changed);
  - ‖ε_t‖ (how much she is being surprised).
- **One objective (Principle 10).** One likelihood, one bottleneck term and one contrast. No term names a situation.

What the objective cannot give, said plainly:
- **Rates beyond a session.** γ and κ are identifiable only up to Seamless session length (about 30 min of chained interactions; X1 §6). Their extrapolation is a configuration (§10).
- **Satiation (Principle 6).** It needs a body block.

---

## 4. EA objections: inherited or closed

| Objection (source) | Status in EB4 |
|---|---|
| EA2: use lets one slot take every read (CCEA1 S1, CCEA2 S2) | **Closed.** There is no use term on standing. Standing b ≤ 0 always. Replay count enters through log(1+R) under the cap, so no slot outgrows the cosine term by more than s_q. |
| EA2: older keys learn only within 60 s (CCEA1 S2, CCEA2 S1) | **Closed.** Slots are pointers, and keys are recomputed from the stream each chunk. Standing is a closed form, min(0, w_b·z_j − age·κ_j), with only R_j and ε_j stored detached. So every read at any age sends gradient to W_k, w_b, w_κ and φ_θ. |
| EA2: eviction ignores precision (CCEA1 S3) | **Closed** by §1(i). |
| EA2: mixtures will not train in 730 dimensions (CCEA2 S3) | **Not inherited.** EB4 has no recall mixture. Branches kept apart are EB2's slot. |
| EA2: the ~26 GB read tensor (CCEA2 S4) | **Closed.** Logits are a 32-d cosine matrix product. Values are gathered for the top 64 only. |
| EA2: fixed 4-s horizon (CCEA3 S2) | **Closed.** Values fill in progressively to 30 s, with masks. The bins are a configuration. |
| EA2: sign error in the reduction to attention (CCEA1 m1, CCEA3 m1) | **Not applicable.** The reduction is now stated for cosine logits (§5). |
| EA2: hidden birth-gate term (CCEA2, CCEA3 m3) | **Closed.** ε_t is a residual vector the forward pass already has, entering a projection. |
| EA2: key and value off by one (CCEA1 m2) | **Closed.** The key window ends at τ_j, and the values start at τ_j + 1. |
| EA2: frame-rate dependence of births and use (CCEA1 m3) | **Partly closed.** R grows by δt·ρ, and η and γ are in ZOH form. Births per frame remain. Repair, as a configuration: births only on 100-ms ticks. |
| EA2: recall branch builds self-projection in (CCEA3 S1) | **Closed** (§3). |
| EA2 / EA3: K4 and ϑ_N decided by construction (CCEA3) | **Made configurations** (§10). Not set. |
| EA3: the split depends on the key basis (CCEA1 S1) | **Closed.** The map has no entrywise nonlinearity. Addresses are on the simplex over learned column keys. |
| EA3: durability depends on frame rate (CCEA1 S2, CCEA2 m1) | **Closed.** η and γ are in ZOH form, and the write is a ρ-weighted average (ρ sums to 1), not a per-frame sum. |
| EA3: both seats writing can reach eigenvalue −1 (CCEA2 S3) | **Closed** by §1(ii). |
| EA3: the contrast rewards worsening the shifted run (CCEA2 S2) | **Closed.** InfoNCE on the real pass only. |
| EA3: no consolidation by repetition (CCEA3 S1) | **Closed** (§3). |
| EA3: the stacked line is four assignments (CCEA1, CCEA2, CCEA3) | **Closed.** Three single assignments. |
| EA3: error against the undecayed map (CCEA1 m1) | **Closed.** The error is taken against W_0 + γ⊙W_{t−1}. |
| EA3: her-seat write differs between training and live (CCEA2 m4, CCEA3 S3) | **Closed** by training-time sampling of ξ (§10). |
| Shared: a forecaster is not yet her state (CCEA3 G1) | **Partly closed.** Bottleneck term; habit prior named; continuous turn inputs (vad_live, stt_word_emits), with coded turn kept as the T4 control in EB6. The T4 test ("same turn phase, different state regions") applies to o and to the column weights. |
| Shared: the loader cannot chain sessions (CCEA2 F3) | **Inherited.** Needs EB6's session cache and iterator, which also holds the future table. |
| Shared: offline streams leak future (CCEA2 F5) | **Closed** for inputs (§1). |
| Shared: what reaches Claude (CCEA3 G2) | **Named** in §11. Nothing decided. |

**Inherited, and new to this join:**
- EA2's sequential training: the replay query depends on o_{t−1}.
- A new risk, the joint softmax's split between episodes and columns (objection 2 in §12).

---

## 5. Comparison with existing operations

| Operation | Shared | What EB4 adds or does differently |
|---|---|---|
| **Softmax attention** | Eq. 1 is attention. With b ≡ 0, s_q = √d_k‖q‖‖k‖ (dot-product logits), 𝒦 = ∅, no eviction, and values equal to same-time features, it is softmax(qKᵀ/√d)V over the past. | (a) Values are futures that fill in (one hop does what an induction circuit does in two layers). (b) Learned standing per item replaces a context window. (c) K permanent items whose values are *written* compete in the same softmax. Attention's values never change once written. |
| **SSMs (S4, Mamba), LRU** | Per-row ZOH decay γ = exp(−δt·softplus(a)) of the map. | A fixed-size SSM cannot recall arbitrary past items beyond its state size (Arora et al. 2023, Zoology; Jelassi et al. 2024). The store can. Unlike an SSM, what enters the slow state is not the present input but a content-selected *past* moment. |
| **Linear attention, DeltaNet, Gated DeltaNet, TTT, Titans** | Eq. 3 is a gated delta rule on a matrix memory, error against the decayed map. | These write each item **once, at its time, in stream order**. EB4 writes items **any number of times, at any later time, chosen by content** from an exact store. That is interleaved learning, which is the point of complementary learning systems: a slow learner trained on a re-sampled past suffers less interference than one trained on the stream (McClelland, McNaughton and O'Reilly 1995). No fixed-size recurrence of the stream can re-present an item its state has already lost. Re-writing needs the item, and only the store holds it. Titans' persistent memory is a learned constant set. Here the columns are learned *and* written. |
| **GRU, LSTM, sLSTM** | The present c depends on the previous read. | Gated cells overwrite one vector. They have no exact episodes and no slow map written from a re-sampled past. |
| **NTM, DNC** | Content addressing; usage-like standing. | No allocation, erase or link machinery. A DNC writes the present into memory. EB4 never edits an episode (its value is recorded) and edits only the map, from replayed episodes. Two memories with opposite plasticity replace one memory with heads. |
| **Memorizing Transformers, kNN-LM, NEC** | An external store read by top-k; NEC's values are outcomes. | FIFO or LRU, non-differentiable retention, no consolidation. Here retention is a learned standing, and a slow map learns from the store. |
| **Compressive Transformer** (Rae et al. 2020), **Infini-attention** (Munkhdalai et al. 2024) | A local exact memory plus a compressed memory that receives what leaves it. | There, transfer happens **at eviction, in eviction order**, by a fixed compression (Compressive) or a delta-rule write of the evicted KV (Infini). Here transfer is **by learned content-addressed replay, at any time, including input-free steps**. Eviction is separate and ranked by learned standing. Both reads compete in **one** softmax. Infini-attention mixes the two reads by a learned scalar gate instead. A FIFO-transfer variant of EB4 is a baseline (§9). |
| **Sparse caching for linear attention** (LoLA, McDermott et al. 2025; cited from prior knowledge, not re-read) | Items the linear memory fits poorly stay exact in a cache. | There, the rule for what stays exact is fixed (the self-recall error). Here, both what stays (standing) and what moves (replay) are trained, and the store is never emptied into the map. |
| **Complementary learning systems** (McClelland et al. 1995; Kumaran, Hassabis and McClelland 2016), **prioritised replay** (Mattar and Daw 2018), **fast and slow weights** (Hinton and Plaut 1987; Ba et al. 2016), **memory-based parameter adaptation** (Sprechmann et al. 2018), **generative replay** (Shin et al. 2017), **MERLIN** (Wayne et al. 2018), **Kanerva Machine** (Wu et al. 2018) | A fast episodic store and a slow parametric learner, with replay. | (a) In the CLS models and in MbPA, the slow learner is θ, trained by an optimiser outside the operation. Here the slow learner is a **state** (W), written by the forward pass. Live, with θ frozen, consolidation still happens, so learning by living stays inside the three lines. (b) Mattar and Daw derive replay priority as gain × need. Here priority is a trained logit that *can* express need (the cosine to the replay query) and a gain-like term (ε_j and standing), but is not set to their product. (c) Values are futures of two people, read from two seats. (d) Kumaran et al. stress that the hippocampus is read directly for one-shot use. Here that is the episode half of the same softmax. |

**What EB4 can represent or learn that none of these does alone:**
- an exact lived moment and a consolidated expectation competing in one read, by content;
- a slow matrix state written from a content-selected past, so that what is consolidated, when, and how much are trained by later prediction;
- a recalled future that fills in as it passes.

**What it is not:**
- It is not more expressive than a full-session Transformer with future-valued attention, which is its upper-bound baseline.
- The map alone is no more expressive than Gated DeltaNet.
- The claim is the inductive bias: consolidation from replay at bounded live cost, with learned retention, trainable on scarce two-person data.

---

## 6. Ingredients (cited to the X-files) and what was left out

| Ingredient | X-file (reports) | Where |
|---|---|---|
| Episodic store whose values are what followed | X1 S8 (R22 A8, R25 C10, R27 Fx2, R31 J4) | V_j, eq. 1; values fill in as in S8's original form |
| Stored records with keys recomputed under the current encoder; pointers into the stored stream | X3 A7 (R111 DI3, R112 DJ1) | slots are (τ, ε, R); e_j recomputed |
| Matrix fast-weight state written by a delta rule | X3 A3 (R79 CC5, R80 CD4); X1 U1 | eq. 3 |
| Consolidation, fast to slow transfer | X2 I19 (R52 AD3, R53 AE2, R46 X1) | eq. 3. I19's gate on ‖ΔW_fast‖ is replaced by a learned replay softmax and gain. Kin to I19, not I19 |
| Learned forgetting hazard per slot | X3 B5 (R77 CA1, R78 CB2, R81 CE2) | κ_j |
| Births at low weight; sparsity set by data | X3 B13 (R119 DQ1, R123 DU2) | born standing min(0, w_b·z) ≤ 0, no jump in the read |
| Event-gated write by innovation | X3 B1 (R123–R125); X2 I9 (R35 Kn1, R39 Q1) | ε_j enters standing and replay logits; eq. 3's write is by residual |
| Conserved competition for capacity | X2 I12 (R39 Q3, R43 U3) | the joint softmax and top^{b} |
| Elapsed-time step; a gap is one or more steps | X3 B7 (R79, R80 CD4, R122–R124) | γ, η and age in δt; gap steps |
| Presence as missing data | X3 B8 (R77 CA1, R120 DR1) | masks m in values, writes and loss |
| One law in two seats; his seat reads her generator | X2 I2; X1 S2; X3 A8, A9 (kin) | tied weights, seat bit, his seat reads her store and map |
| Population slow weights plus per-person fast state | X2 I5 (R53 AE1, R54 AF1); X3 D4 | W_0 and θ over all pairs; 𝓜 and W per person |
| Multi-horizon likelihood of both people | X3 D1; X1 T1; X2 I32 | objective |
| Predictive-sufficiency bottleneck | X3 D3 (R109 DG2, R82 CF1) | λ_B term |
| Contrast with shifted partner, real pass only | X2 I31 (R46 X2); X3 D2 (R59 AK2) | L_NCE |
| Affect as reads of the operation | X3 C4 (R89 CM6, R112 DJ1) | §3 reads; drive nothing |
| Need may key a read, never shift a mean | X3 D6; X2 I23 | `need_query` port on q (§10), off |

**Left out, and why:**
- **EA3's elastoplastic yield** (X1 U2, X3 A4). It is EB1's slot. Here the store takes the fast role, and what lasts is chosen by replay rather than by size. A shrink on eq. 3's increment would test the size prior inside EB4, but it would reintroduce CCEA3's objection that sub-threshold writes never consolidate.
- **EA2's present-state SSM and state-set clock Δ** (X2 I13). The state-set internal time is lost; this is the main omission. Repair without a new line: make φ_θ's convolution a stated diagonal linear recurrence (a primitive) whose step is a projection of c_{t−1}. That would put the clock back in the moment code at the cost of a sequential φ.
- **Per-slot precisions** (X3 A1). Cosine logits make eviction exact. Precisions can come back as a diagonal metric in W_k without a line.
- **The recall mixture and branch sampling** (X3 A9's branches). EB2's slot.
- **Reconsolidation of values** (X2 I8). Episodes are recorded data. Only the map is rewritten.
- **Act residual as the key** (X2 I28). ε_j carries her surprise into standing and replay, but the key is the raw moment. Repair: add ε to φ's input.
- **Hand laws, named situations, ledgers and certificates.** Dropped as in the X-files.

---

## 7. Forward pass (pseudo-code, 30 lines)

```python
# B streams; 2 read seats + 1 replay; N slots, K=256 columns, P=640, d=32, top-64 read, R=8 replay
def step(win, f_now, m_now, dt, xi, st):        # win: [B,2,20,204] last 2 s, seat-ordered; dt: [B]
    e = phi(win)                                           # [B,2,128] moment codes (●, ○)
    c = cat(e, st.o @ Wo.T, seat_bits, log(dt), xi, pres(win), -1)                 # [B,2,197]
    q = norm(cat(c @ Wq.T, c[:, :1] @ Wr.T, 1))                                    # [B,3,32] ●, ○, ρ
    kS = norm(st.e @ Wk.T)                                 # [B,N,32]; st.e recomputed from stream per chunk
    zS = cat(st.e, st.eps, log1p(st.R), -1)                # [B,N,257]
    bS = clamp(zS @ wb - (st.t - st.tau) * softplus(st.e @ wk + bk), max=0)        # [B,N] standing
    lS = sq * q @ kS.transpose(1, 2) + bS[:, None]         # [B,3,N]
    lK = sq * q @ norm(Kc).T + clamp(beta, max=0)          # [B,3,K]
    top = lS[:, :2].topk(64, -1)                           # episodes for ● and ○
    VS = values(st.table, st.tau, top.indices, st.t)       # [B,2,64,2P]  [m*Y ; m] of ended bins
    M = W0 + st.W                                          # [B,P,K]
    w = softmax(cat(top.values, lK[:, :2], -1), -1)        # eq (1)
    o = einsum('bsn,bsnv->bsv', w[..., :64], VS) + cat(w[..., 64:] @ M.transpose(1, 2), w[..., 64:].sum(-1, keepdim=True).expand(-1, -1, P), -1)
    rt = lS[:, 2].topk(R, -1); rho = softmax(rt.values, -1)                        # [B,R] replay
    a = softmax(sa * kS.gather(1, rt.indices) @ norm(Kc).T, -1)                    # [B,R,K]
    Y, mY = values_full(st.table, st.tau, rt.indices, st.t)                        # [B,R,P] each
    gam = exp(-dt[:, None] * softplus(a_gam))                                      # [B,P]
    eta = 1 - exp(-dt[:, None] * softplus(expand10(c[:, 0] @ Weta.T + b_eta)))     # [B,P]
    Wd = gam[..., None] * st.W
    err = mY * (Y - einsum('bpk,brk->brp', W0 + Wd, a))                            # [B,R,P]
    W = Wd + eta[..., None] * einsum('br,brp,brk->bpk', rho, err, a)               # eq (3)
    R = st.R.scatter_add(1, rt.indices, dt[:, None] * rho)                         # eq (2), replay count
    eps = m_now * (f_now - st.mu1)                                                 # [B,128]
    st = append(st, tau=st.t, e=e[:, 0], eps=eps, R=0) if not st.gap else st       # eq (2), birth
    st = keep_top(st, st.N_max, by=bS)                                             # eq (2), eviction
    mu, logvar = Dec(cat(c[:, :2], o @ Wv.T, -1)).chunk(2, -1)                     # [B,2,P] each
    return mu, logvar, st.update(W=W, R=R, o=o, mu1=mu[:, 0, BIN1], t=st.t + dt)
```

Notes:
- `values` gathers rows of the session's precomputed future table at τ_j and masks the bins that had not ended by t.
- Store dropout masks `top.values` to −∞ for the whole interaction.
- At a gap step, `win` is zeros, presence is 0 and there is no birth.
- The initial state is W = 0, an empty store, o = 0, and μ̂ = the decoder's output on zeros.

## 8. Training recipe

- **Batch:** 64 streams (32 sessions × each person as "her").
- **Chunks:** truncated back-propagation over 600-frame chunks (60 s).
  - Within a stream, the state (𝓜 as pointers with ε and R; W; o) carries across chunks.
  - At the start of each chunk, e_j for all live slots is recomputed from the stream with the current θ. That is N ≤ 18,000 windows through φ, about 2 GMAC per stream, once per chunk.
- **Across interactions:** the chunk that ends an interaction, the gap steps and the next interaction's first chunk are back-propagated **jointly** (1,208 steps). The gradient through W and the gap replay therefore reaches the transfer gates from the next interaction's loss. Activation checkpointing every 50 frames keeps memory near that of a single chunk.
- **Detached:** gradient does not pass through R_j and ε_j across chunks (they are stored scalars). Standing still gets gradient at every age through w_b, w_κ and the recomputed e_j.
- **Optimiser:** AdamW, lr 3·10⁻⁴ with cosine decay, weight decay 0.01 (not on W_0), gradient clip 1.0. bf16 matmuls; fp32 logits, standing and W.
- **Initialisation:**
  - a_γ log-spaced so that the map's row lifetimes span 1 min to 10 h;
  - b_η such that η ≈ 0.05 per 100 ms;
  - b_κ such that slot lifetimes span 10 s to 10 h;
  - s_q = s_a = 10;
  - column keys random on the sphere;
  - W_0 initialised from the train-set mean future (each column equal), so that columns start as the population expectation;
  - w_b's bias so that a born slot sits at −3 (read, but below a matching column).
- **Curriculum (each step stated so that a failure says where):**
  1. single interactions, no store dropout;
  2. chained streams;
  3. store dropout and capacity sampling on.
- **Learnability gate (X1 T4)** before any full run: about 2 GPU-hours on 2 % of streams, next to the matched GRU and the store-only nesting (η ≡ 0). Log:
  - the read's mass on episodes versus columns;
  - the entropy of ρ;
  - ‖W‖;
  - the NLL on store-dropout interactions.
  Stop and report if the columns carry nothing (‖W‖ ≈ 0 and no gain on store-dropout interactions).
- **Throughput:** sequential, as EA2. Per step, the logits over N ≤ 18,000 slots dominate (3 · 32 · N ≈ 1.7 M multiply-adds), and the replay write adds 2.6 M. Budget for EA2-class wall time (CCEA2 F7: about 2.2 M sequential steps per epoch at 64 streams), not EA3-class.

## 9. Baselines and nestings it must beat

All entrants use the same φ_θ, decoder, inputs, loss, carried session context and parameter budget (±10 %, not counting the shared head).

**Nestings of EB4 (each a configuration, not a new model):**
1. **Store only:** η ≡ 0. The columns read only W_0. This is EA2-like with learned standing.
2. **Map only:** N_max = 300 as a FIFO ring, with replay fixed to the slot whose last bin has just ended (ρ_{t,j} = 1[t − τ_j = 300]). This is EB3's / CCEA1's J1 "map of lived futures", without the yield.
3. **Transfer at eviction:** replay fixed to the slots being evicted, as in Infini-attention and the Compressive Transformer.
4. **Fixed replay:** replay at random (uniform ρ over the store), with η learned. This tests whether *which* moments are replayed matters.

**External baselines:**
- GRU and sLSTM;
- Mamba-2;
- Gated DeltaNet;
- a causal Transformer with a full-session KV cache and future-valued attention (CCEA1 J2; the upper bound for recall);
- partner-free and time-shuffled-partner floors.

**Metrics** (EB6's set):
- masked NLL by bin, seat and interaction index within a stream;
- NLL on interactions after store dropout and under N_max = 512 at evaluation (persistence under limited store);
- the contingency gap (real minus partner shifted by 30 s), as evaluation only;
- the top-64 truncation error of eq. 1 on dev (full softmax on a subsample).

**Ablation predictions, written before any training (Principle 5):**

| Removed or changed | Predicted change |
|---|---|
| η ≡ 0 (no transfer) | With the full store, little change within a stream. Under store dropout or N_max = 512, NLL at 2–30 s rises on later interactions, and the rise grows with interaction index. |
| replay query content-free (fixed replay, nesting 4) | Under store dropout, NLL on moments similar to *early* parts of earlier interactions rises more than on moments similar to their ends. |
| n_gap = 0 (no input-free replay) | The first minute of an interaction after store dropout gets worse. Later minutes recover as in-conversation replay catches up. |
| store dropout off in training | The learned η falls toward its floor. After training, the read's mass on columns is lower, and ‖W‖ is smaller. |
| log(1+R) and ε removed from standing and replay | The entropy of ρ changes. No sign is predicted. The learned weights on R and ε are reported as a finding. |
| K = 4 columns | Pair-specific consolidated expectation is lost: NLL under store dropout rises to the population level. This is the brief's low-dimensional contrast, stated as a prediction. |
| one softmax → two reads mixed by a learned gate (Infini-style) | No sign is predicted. This tests whether competition by content between an episode and a column matters. |

**Decision rule.** EB4 counts only if it beats nestings 1 and 2 by more than the seed spread, on the 2–30-s bins of later interactions, under store dropout or limited N_max. Otherwise it is scored as whichever nesting wins.

## 10. Configurations the operator chooses (none decided here)

| Configuration | What it sets | Default for Seamless training |
|---|---|---|
| `N_max` | store capacity | sampled {∞, 4096, 512}; 4096 live |
| `bins` | horizons a moment's value holds | 0.1, 0.5, 2, 8, 30 s |
| `R`, `top_read` | replay and read breadth | 8, 64 |
| `absence_clock` (`own.time`, `mourn.drains`) | whether age in standing and γ, η run on raw wall time across absence, on a warped c(δt), or stop | learned δt_gap between interactions |
| `gap_steps` | input-free steps across a gap (replay without input) | 8 |
| `map_decay_floor` | floor on γ's rate, possibly 0 | none (learned) |
| `K4_reading` | masks his half of stored values and of the map's write rows for live writes (his features stay in φ as conditioning) | off (Seamless trains both) |
| `self_values` (ξ) | whether her own half of stored values is kept live (her generated acts as her lived future) | ξ sampled per stream in training, given as input |
| `need_acts_stored` (ϑ_N) | mix between need-free and realised act in what the stream records as hers | n/a on Seamless |
| `need_query` | a deficit d enters only q^● and q^ρ, as + G_need d with G_need ≥ 0, and is zero at d = 0 | off |
| `store_persistence` | whether 𝓜 and the stream survive restarts and model upgrades. W survives either way, unless the operator resets it | n/a |
| `birth_ticks` | births only on 100-ms ticks at higher live frame rates | on |
| `prune_stream` | discard stream frames not within any live slot's window | on |

There is no new fixed text for Claude.

## 11. What of the state could reach Claude (Principle 4; nothing decided)

Handles only, each a quantity the operation already computes:
- **The read's split:** the mass on episodes versus columns, from her seat and from his.
- **The identity of the episodes most recalled.** These are pointers τ_j into recorded time. A later coupling could use them to select what Claude is given to process (for example the recorded words near τ_j), as round A's A1 proposed.
- **The size of consolidation:** ‖W_t − γW_{t−1}‖.

Whether any of these is used, and how, belongs to the operator's existing decisions (`send_snippets`, K9, Q36, K4). None is shown to Claude as numbers or words.

## 12. Objections I can see now, each with a repair

1. **The column read and the episode read may not be on the same scale.** Columns carry a full mask (1s); young episodes carry partial masks. The decoder sees [Σw m⊙Y ; Σw m], so it can learn to divide. If it does not, the early bins dominate. *Repair:* none needed in the equations. Log the read's mask mass per bin during the learnability gate, and if needed feed W_v a per-bin normalised copy (a fixed elementwise division inside the stated decoder).
2. **The joint softmax may settle on one system.** It may always pick columns (the store is unused) or always episodes (the map is unused, and η gets no gradient). *Repair:* store dropout trains the second case away. For the first, standing is born at −3, below a matching column, by initialisation only. A separate learned scale s_K for column logits (one scalar, no line) gives the split its own temperature.
3. **Replay can collapse onto a few slots.** Replay raises their R, R raises their standing, and standing raises their replay logit. *Repair:* log(1+R) enters through w_b with a learned sign, so inhibition of return is reachable. The cap b ≤ 0 bounds the loop, and the top-R softmax always writes R distinct slots. If ρ's entropy collapses in the gate run, initialise w_b's R weight at a small negative value (an initialisation, not a law).
4. **Gradient to transfer reaches only one interaction ahead.** The joint back-propagation spans one boundary, so consolidation useful only two or more interactions later is trained indirectly. *Repair:* lengthen the joint window to two boundaries on a fraction of batches (memory ×2 with checkpointing). Report persistence by interaction index, so the reach is measured rather than assumed.
5. **Seamless sessions are short relative to the claim.** About 30 minutes per pair, and about 1.2 sessions per person. W's long lifetimes cannot be identified. *Repair:* `map_decay_floor` and `absence_clock` are configurations. The persistence claim beyond a session is stated as untested.
6. **The stream is retained live.** These are feature streams, allowed by Principle 7, but they grow. *Repair:* `prune_stream`. The cost of pruning is that the windows of evicted slots are lost, which is the intended consequence of eviction.
7. **Sequential training is slow** (EA2-class). *Repair:* the replay write is linear in W given ρ and a, so within a chunk, eq. 3 alone is a gated delta rule, which is chunk-parallel (WY form) once ρ and a are known. The read depends on o_{t−1}, though, so the forward pass stays sequential. EB5's chunked training form could apply to eq. 3 with ρ frozen per 16-frame block, stated as an approximation and ablated.
8. **The internal clock of EA2 is lost** (§6). *Repair* as stated there: a stated linear recurrence in φ, as a configuration.
