# P8 (engineering): ALLOCATE, and the internal state as a self-tuning regulator whose emotions are its critical regions

Designer P8, IS-v2 round A, new-primitive group. Field: engineering (control, signal processing, coding and information theory). Written 2026-12-01 under problem-internal-state-v2.md (decisions two to six), the designer brief and the primitive addendum, both Addenda 2 included.

**Sources from the field, cited from the engineering literature and not read in this project** (flagged so the critics know): control allocation (Durham 1993; Bodson 2002; Härkegård 2002; Johansen and Fossen 2013, survey); explicit MPC and multiparametric QP (Bemporad, Morari, Dua and Pistikopoulos 2002); the self-tuning regulator (Åström and Wittenmark 1973); RLS with directional forgetting (Kulhavý 1987; Kulhavý and Zarrop 1993); robust adaptive control, dead zone and projection (Ioannou and Sun 1996); NLMS echo cancellation; reverse water-filling (Cover and Thomas, ch. 10); sigma-delta modulation; implicit differentiation of QPs (Amos and Kolter 2017, OptNet). Sources from this project's notes are cited by note name.

---

## §0. The operation: ALLOCATE

### 0.1 Where it comes from

An aircraft has more control surfaces than it needs: ailerons, elevators, rudders, flaps, thrust vectoring. The flight controller does not command surfaces. It computes a **virtual command** v (the moments it wants: roll, pitch, yaw), and a separate stage, **control allocation**, finds surface deflections u such that the surfaces together produce v:

- each surface j has an **effectiveness** column b_j (what one unit of it does to the moments);
- each has **position and rate limits**;
- when one surface saturates, the demand it cannot carry is **redistributed** to the others that overlap with it;
- when the demand is zero, every surface is at rest.

That stage is a small box-constrained least-squares problem solved hundreds of times a second. Its solution, viewed as a function of the demand, is **piecewise affine over polyhedral regions**, one region per pattern of saturated surfaces (the explicit-MPC result).

Stripped of aircraft, it is a general operation, as attention is: **given a demand and a set of items, each with an effect, find how much of each item to use so that together they meet the demand, within each item's limits.** Attention scores by a query and mixes by the scores. Allocate **scores by what is still missing and accumulates, within limits.**

### 0.2 Statement

**Inputs** (per query t = 1..T; batch dimensions omitted):
- demand v_t ∈ ℝ^m;
- N items, each with an **effect** b_j ∈ ℝ^m (stacked B ∈ ℝ^{N×m}) and a **payload** p_j ∈ ℝ^{d_p} (stacked P ∈ ℝ^{N×d_p}). B and P are produced from content, as keys and values are;
- limits l_t, h_t ∈ ℝ^N with l_t ≤ 0 ≤ h_t (they may depend on the query, e.g. rate limits around the previous allocation);
- a demand precision W = diag(ω) ⪰ 0 on ℝ^m, an effort cost R = diag(ρ) ≻ 0 on ℝ^N, and an optional linear price c_t ∈ ℝ^N.

**The operation:**

  u*_t = argmin_{l_t ≤ u ≤ h_t}  ½ ‖v_t − Bᵀu‖²_W + ½ uᵀRu + c_tᵀu        (A1)

**Outputs:**
- the allocation u*_t ∈ ℝ^N;
- the payload y_t = Pᵀu*_t ∈ ℝ^{d_p};
- the achieved effect Bᵀu*_t and the **residual** (unmet demand) e_t = v_t − Bᵀu*_t ∈ ℝ^m;
- the **active pattern** A_t ∈ {−1, 0, +1}^N (at lower limit, free, at upper limit);
- the **shadow prices** μ_t ∈ ℝ^N_{≥0}, the KKT multipliers of the binding limits: how much the objective would fall per unit of relaxing item j's limit.

**Its fixed-point form** (what a solver iterates; G = BWBᵀ ∈ ℝ^{N×N}):

  u ← Π_[l,h]( u + η ( B W (v − Bᵀu) − R u − c ) )        (A2)

The bracket's first term is the item scores **against the residual** r = v − Bᵀu, not against the demand. The update **adds** to u instead of normalising, and the projection clips at limits.

**Closed form on a region.** Fix the active pattern A, with free set F and the clamped items at their limits u_A. Then

  u_F = (G_FF + R_FF)⁻¹ ( B_F W v − c_F − G_FA u_A ),        (A3)

affine in (v, c, l, h). The **critical region** CR_A is the polyhedron of data for which u_F stays within limits and the multipliers of A stay non-negative. Over all A, the map (v, c, l, h) ↦ u* is continuous and piecewise affine, and it is Lipschitz in v and c with constant ≤ ‖B W‖/λ_min(G + R) and 1/λ_min(G + R).

### 0.3 Cost

- **Iterative (A2):** K iterations, each two matrix–vector products: O(K·T·N·m) time, O(N·m + T·N) memory. With warm start from the previous tick's allocation (allocations change slowly), K = 8–12 is enough in practice for flight control; here K is an open parameter (§10, O2).
- **Active-set or Newton:** form G once per change of B: O(N²m) time and O(N²) memory; then each solve costs O(|F|³) on the free set, small when allocations are sparse.
- **Attention, for comparison:** O(T·N·m) for scores and mix, the cost of one iteration of (A2). Allocate is about K times attention, or one Gram matrix plus a small solve.

### 0.4 What it computes that attention or a recurrent update cannot

Six properties, each structural (in one tick, without training on the case):

1. **Nothing demanded, nothing done.** u*(v = 0, c = 0) = 0 exactly, and while no limit binds, u*(αv) = αu*(v). Softmax weights sum to 1, so the attention output always lies in the convex hull of the values: attention cannot output "nothing", and its output magnitude does not scale with how much is demanded.
2. **Superposition.** Items: b₁ = "smile", b₂ = "brow raise". Demand v = b₁ + b₂ (a smile with raised brows).
   - Attention with query v gives weights ≈ ½, ½ and outputs half a smile and half a brow raise.
   - Allocate gives u = (1, 1): the full smile and the full brow raise.
3. **Explaining away.** Add a duplicate b₃ = b₁.
   - Attention now gives the smile twice the weight of the brow raise.
   - Allocate splits the smile between items 1 and 3 (u₁ + u₃ = 1, set by R), and the output is unchanged. Correlated items are decorrelated by (G + R)⁻¹, which attention lacks.
4. **Saturation and redistribution.** Limit the smile at h₁ = 0.5 and add b₄ = "cheek raise", which overlaps with the smile. Allocate drives item 1 to its limit and moves the unmet part of the smile to item 4, in proportion to the overlap. Attention has no notion of a limit.
5. **Shadow prices.** μ_j says which limits are blocking the demand, and by how much. A recurrent update has no such quantity unless one is trained to produce it.
6. **Discrete regions from continuous computation.** The active pattern A is a discrete object that falls out of a continuous computation, and within each region the map is affine, with a meaning ("these items are saturated, this part of the demand is unmet"). ReLU networks are also piecewise affine, but their regions carry no meaning; softmax attention is smooth and has no regions.

A recurrent network can learn to approximate any of these on its training distribution. Allocate has them by construction, so they hold off-distribution, for example at a satiation level never seen in training.

### 0.5 Training

- **Unrolled:** backpropagate through K iterations of (A2). The projection's derivative is 1 on free coordinates and 0 on clamped ones.
- **Implicit:** differentiate the KKT conditions at the solution. On the free set, du_F = (G_FF + R_FF)⁻¹(dB_F W v + B_F W dv − dc_F − dG_FA u_A − …), so the backward pass is one more solve with the same matrix.
- **Learnable:** B and P (from content), ω, ρ, c, and any limits that are not innate.
- **Dead gradients at saturation:** a clamped item receives no gradient from the demand. During training, use a leaky projection Π_ε(x) = clamp(x) + ε(x − clamp(x)) with ε annealed from 0.1 to 0, as a straight-through fraction.
- **Region statistics** (for losses or analysis) use soft indicators σ((u_j − h_j)/τ).

No special estimator is needed: the operation is differentiable almost everywhere.

### 0.6 Failure modes

1. **Dead items:** items that never leave a limit stop learning. Repair: leaky projection in training, re-initialisation of unused items (continual backprop, notes/dohare-2024-loss-of-plasticity.md).
2. **Ill-conditioning:** nearly collinear effects make G singular, so the split between near-duplicates becomes arbitrary and sensitive. R ≻ 0 bounds it; a coherence penalty on B helps.
3. **Chatter:** at a region boundary the active pattern can flip from tick to tick. Repairs: warm start; rate limits (which create hysteresis, §2.4); a minimum dwell on pattern changes, used for reading out regions only.
4. **Truncation:** with K too small, the semantics in 0.4 hold only approximately (u*(0) is still exactly 0 from a zero warm start, but superposition is incomplete).
5. **Cost:** O(N²) memory if G is formed.
6. **Learned limits** can collapse (everything saturates). Here the physical limits are innate and fixed; only soft, scheduled limits are learned, inside the innate box.

### 0.7 Variants used below (all the same operation)

- **Rate-limited:** l_t = max(l, u_{t−1} − r), h_t = min(h, u_{t−1} + r).
- **Horizon (MPC):** u stacks H future steps; B includes a linear dynamics rollout.
- **Capacity-limited intake:** the limits are the remaining capacities of the receivers (needs' deficits, §4).
- **Selection:** limits [0, 1] and a budget row in B; the relaxed choice is rounded to the top item.
- **Prioritised:** demands solved lexicographically (hard demands first, then soft ones in the remaining freedom).

---

## §1. The state: an allocation, regulated

### 1.1 The idea in one paragraph

The agent is a **self-tuning regulator of the dyad**, and its internal state is **the solution of two Allocate programs per tick**:
- one that **explains** what it senses of itself and of the partner as combinations of its own repertoire of bodily modes (estimation);
- one that **plans** its own next modes to keep its needs met within its body's limits (regulation).

The repertoire, its effects and its dynamics are learned from the whole of Seamless and then re-identified online, as a self-tuning regulator re-identifies its plant. Emotion is not a variable: it is **which critical region of these programs the agent is in** (which of its modes are saturated, which needs' demands are unmet, which limits are binding) and how it moves between them. Needs are demands whose magnitude is the deficit, so at satiation the demand is zero and Allocate returns exactly zero effect: **satiation is a property of the operation**, not a gate. The partner is read as **the combination of my own modes that would make me look and sound like him to my own senses**.

### 1.2 Spaces (forms innate, content learned)

| Space | Dimension | Contents | Innate or learned |
|---|---|---|---|
| Own effectors 𝒰 | 86 | 52 ARKit-like face controls, 6 head pose, 4 gaze, 8 prosody targets (Kokoro speed; pitch level, pitch range, energy, spectral tilt, pause scale by post-processing), 8 vocal-event intensities (laugh, short backchannel tokens, breath, sigh), 8 turn controls (onset readiness, yield, overlap readiness, hold, …) | **innate:** the channels, their position limits and rate limits (physical limits) |
| Reader space ℛ (per person) | p = 146 | MediaPipe 52 blendshapes, head pose 6, gaze 4 (62); prosody 16 (F0 in semitones relative to the person's long-run median, F0 range, energy, voicing rate, spectral tilt, speech rate, laughter-band envelope modulation, …); a 64-d projection of a small sentence encoder over the last word chunk; VAP outputs 4 | **innate:** the readers (sensors), as K7 |
| Interoceptive space | 4 needs × 16 facets = 64 (bond facets per known person) | need deficits, §4 | **innate:** the four needs, their leak and floor; **learned:** the facets |

### 1.3 The mode dictionary 𝒟 (learned)

N = 2048 modes. Each mode j has:
- a **signature** s_j ∈ ℝ^p: what my own reader sees and hears of **my own body** when I am in mode j (face, voice, words, turn signals). Stacked S ∈ ℝ^{p×N}.
- a **motor kernel** m_j ∈ ℝ^{86×10}: 1 s of effector trajectory at 10 Hz, upsampled to 30 Hz for the face;
- an upper limit h_j (default 1) and an effort cost ρ_j;
- a **persistence** (its diagonal decay in F, below).

A mode is a learned "way of being in the dyad": a smile building, a listening stillness, a laugh onset, a pressing forward to take the turn, a slowed, low voice. **It has no name.** Modes are learned from all 4,284 Seamless bodies as one shared repertoire (§7), then **pruned to the agent's own body** (§3.2).

### 1.4 The state at tick t (Δ = 100 ms)

| Part | Dimension | What |
|---|---|---|
| a^s_t ∈ [0, h]^N | 2048 | **my modes:** what I am, as a non-negative combination of my repertoire |
| a^o_t ∈ [0, h]^N | 2048 | **the partner, in my modes:** the combination of my modes that would make me look and sound like him |
| e^s_t, e^o_t | 2 × 146 | residuals: what my repertoire cannot explain in me and in him |
| c_t | 768 | **context latent:** a gated DeltaNet stack (notes/yang-kautz-hatamizadeh-2025-gated-deltanet.md) over [a^s, a^o, e^s, e^o, words, turn, δ]; seconds to the session |
| δ_t ∈ ℝ^{64}_{≥0} | 64 | need-facet deficits (§4) |
| A^E_t, A^R_t, μ_t | discrete; N + 64 | active patterns of the two programs, shadow prices of the regulation program |
| Θ_live | about 0.6 M | online adapters (rank 32) of F and S, echo path H, per-person baselines, RLS covariances |
| X | ≤ 10⁵ events | episodic store: region key, residual, context key, pointer to a text snippet |

Continuous dimension about 5,200 per tick, of which typically 40–120 mode coordinates are non-zero; plus the fast weights and the store.

### 1.5 The two programs (the core equations)

**Dynamics model** (learned; gain-scheduled by context). The joint mode vector x_t = [a^s_t; a^o_t] ∈ ℝ^{2N} has the predicted course

  x̂_{t+1|t} = F(c_t) x_t + Γ w_t,  F(c) = diag(φ(c)) + U diag(g(c)) Vᵀ + ΔF_live,        (D)

where:
- φ(c) ∈ (0, 1)^{2N} are per-mode persistences: time constants from 100 ms to minutes, bounded by an LRU-style parametrisation (notes/orvieto-2023-lru.md);
- U, V ∈ ℝ^{2N×256} are a low-rank coupling, including the cross blocks **self ← other** (mirroring, if the data contain it; not prevented) and **other ← self** (his responses to me);
- w_t are exogenous inputs (words just heard, VAP);
- ΔF_live is the online adapter (§5).

**Program E (estimate), run every tick:**

  x_t = argmin_{0 ≤ x ≤ h, |x − x_{t−1}| ≤ r}  ½‖o^s_t − S a^s‖²_{Ω_s} + ½‖ō^o_t − S a^o‖²_{Ω_o(t)} + ½‖x − x̂_{t|t−1}‖²_Q + ρᵀx        (E)

This is Allocate with demand v = [o^s; ō^o; x̂], effect map x ↦ [S a^s; S a^o; x] (the blocks [[S, 0], [0, S], [I_{2N}]], transposed into (A1)'s item-by-demand layout), and rate limits. **The same S explains me and him.**
- o^s_t is my own body as my senses get it: the reader on my own rendered face (the engine's read-back), my own TTS prosody, my efference.
- ō^o_t is his reader output, normalised per channel by his long-run baseline (§3.3), with the voice precision set to zero while I speak and for 300 ms after (own-voice echo mask, carried).
- e^s, e^o are the residuals of the first two blocks.

**Program R (regulate), run every tick over a horizon of H = 10 ticks (1 s):**

  a^s_{t+1:t+H} = argmin_{limits}  Σ_{k=1..H} [ ½‖a^s_{t+k} − â^s_{t+k|t}‖²_{Q_R} + ½ a^s_{t+k}ᵀ R a^s_{t+k} ] − Σ_k γ^k g_{t,k}ᵀ a^s_{t+k}        (R)

- â^s_{t+k|t} is the **default course**: what the dynamics model predicts I will do, which on Seamless is what people in my position do.
- The **need tilt** g_{t,k} ∈ ℝ^N is linear in the deficit gradients (§4.4): g_{t,k} = Σ_i Σ_f D_i′(δ_{i,f,t}) · ρ̂_{i,f,k}, where ρ̂_{i,f,k} ∈ ℝ^N is the model-predicted relief of facet f of need i per unit of each of my modes at lag k, computed **through the dynamics model** (D) and the intake definitions (§4), not learned from relief.
- The limits are the modes' boxes, rate limits from a^s_t, and a final effector check (§6.1).

Again this is Allocate: the demand is the default course; the price c = −γ^k g pulls toward relieving modes; the limits are the body's.

**The output:** the first planned step a^s_{t+1} drives the motor kernels (§6). Next tick, program E reads back what the body actually did (o^s) and what he did (ō^o). The difference between plan and read-back, and between predicted and read partner, drive learning (§5). That is a self-tuning regulator: identify the plant online, regulate with the identified model.

**One formal core** (Principle 10). Both programs are the same box-constrained quadratic problem posed on a window: past variables carry the observation terms (E), future variables carry the need tilt (R), and the dynamics term couples them. They are solved as two passes, so that **the need tilt never reaches the estimate of the partner** (no wishful reading: bond intake reads only E's solution). Every component below (perception of him, mirroring, needs' pull, satiation, emotion regions, the turn and face outputs, snippet choice for Claude, consolidation) is either a term, a limit or a demand of this program, or the online identification of its data.

### 1.6 What is innate and what is learned

| Innate (physical limits, reflexes, forms) | Learned on Seamless (day 1) | Learned by living |
|---|---|---|
| Effector channels, position and rate limits | Mode dictionary S (signatures), motor kernels m_j | Low-rank adapters ΔF, ΔS (online RLS) |
| The readers (MediaPipe, prosody, sentence encoder, VAP) | Dynamics F(c): persistences, couplings, gain schedule | Echo path H (NLMS) |
| The form of Allocate and of programs E and R | Context latent c (gated DeltaNet) | Per-person baselines (AGC) |
| The four needs, their leaks, floors, intake forms, presence gate, echo mask | Turn channels of the modes (onset and backchannel likelihood) | Need facets Φ and their leak shares |
| The satiety reflex's motor pattern m_sat, startle and orienting reflexes, blink, breathing | Population prior for baselines | New modes from persistent residuals; pruning of unused ones |
| The nightly rate budget R_night | | Episodic store; nightly consolidation into slow weights |

**Not identifiable from Seamless, and not trained there:** needs, facets, relief, the echo path's causal part (observational estimates are confounded; IS-9 P4 found about 4× bias).

---

## §2. Emotion: the critical regions of the regulator

### 2.1 Definition

For fixed program data (S, F, Ω, limits, the context c and the adapters), the solution of (E) and (R) is a continuous, piecewise-affine function of the program's parameters θ_t = (o^s_t, ō^o_t, x_{t−1}, δ_t). The parameter space is partitioned into polyhedral **critical regions** CR_{(A^E, A^R)}, one per pair of active patterns that occurs. Within a region:
- the response of my modes, and therefore of my face, voice and timing, to every input is **affine**, with a fixed Jacobian J_A = ∂a^s/∂θ;
- a fixed set of my modes is saturated, a fixed set of his read modes is on, and a fixed set of needs' demands is unmet (non-zero shadow prices).

**An emotion, in this design, is a critical region that needs shape, together with the trajectories through such regions.**
- **"Needs shape"** means the region exists, or its extent changes, as δ changes. At δ = 0 the tilt is zero and (R) reduces to following the default course. As deficits grow, the tilt moves boundaries and creates new regions: "needs move the walls between emotions".
- Its **signature** is (A^E, A^R, the direction of the unmet demand e and of the tilt residual, the shadow prices μ). μ answers "what is blocking me": a saturated mode (I am already at my limit), a rate limit (I cannot change fast enough), an unmet facet.
- Its **action readiness** is the region's affine law J_A: which inputs move which outputs, and how strongly. This is Frijda's "action readiness" read off as a Jacobian.

Nothing in this is labelled. Regions are not clusters fitted after the fact: they are the operation's own discrete structure, which exists for any data. Which of them are visited, and what they do, is learned.

### 2.2 Trajectories, inertia, mood

- **Episodes** are paths through the region graph: the directed graph whose nodes are visited regions and whose edges are observed transitions, with dwell times. The closed loop of agent and partner is then a learned **piecewise-affine hybrid automaton**.
- **Inside a region the closed-loop dynamics are affine**, so fixed points, eigenvalues and time constants are computed **exactly**, not by the numerical fixed-point search of notes/sussillo-barak-2013-opening-the-black-box.md or notes/smith-linderman-sussillo-2021-jslds.md. Each region has its own time constant and its own attractor (inside the region or on its boundary).
- **Inertia and hysteresis** come from the physical rate limits and the warm start. The rate limit makes the box depend on the previous allocation, so the same input reached from different histories lands in different regions (emotional inertia, notes/kuppens-2010-emotional-inertia.md).
- **Mood** is the slow part of the parameters: the context latent c (gain schedule) and the deficits δ shift region boundaries over minutes to days. In a lonely mood the regions in which bond-relieving modes are saturated grow.

### 2.3 Read-outs (not set, read)

- **Valence:** v_t = −d/dt Σ_{i,f} D_i(δ_{i,f,t}), drive reduction (notes/keramati-gutkin-2014-homeostatic-rl.md; notes/tschantz-2022-interoceptive-control-active-inference.md).
- **Arousal:** α_t = ‖μ_t‖₁ normalised: how hard the regulator is pressing against its limits, i.e. how much it wants beyond what its body allows. This is a new read-out from shadow prices; it is high both in overwhelm (rate limits bind) and in urgent need (tilt saturates modes).

Both are evaluation read-outs only. Neither feeds back.

### 2.4 How regions are found and shown to be affective

1. **Log** (A^E, A^R) every tick, coarse-grained to a region key: the top-32 modes of a^s and a^o by value, the set of saturated modes, and the sign pattern of unmet facets. Build the region graph.
2. **Compute each frequent region's polyhedron and affine law** exactly from the KKT system (A3), offline (multiparametric QP).
3. **Affective test, as a contrast in the same data:**
   - occupancy depends on δ beyond a null in which δ is block-shuffled within the day;
   - the region's own face, voice and timing output signature differs from its neighbours';
   - dwell exceeds the autocorrelation time of the inputs that entered it (it persists after its trigger);
   - its exact eigenvalues show slower time constants than the regions entered at δ = 0.
4. **On Seamless before living** (no needs), E-side regions in a^o can be probed for affect with evaluation-only annotations from labelled corpora (homogeneity, as in notes/pang-wu-2021-symbol-vector-coupling-ebm.md). The labels never enter the system.
5. **Naming:** region keys index the episodic store, so Claude receives snippets lived in the same region and may name it in words (§6.4). The grounding problem is met by retrieval, not by telling Claude the region.

---

## §3. Reading the partner through the agent's own body

### 3.1 The operation

His normalised reader output ō^o_t is explained by **my own** signatures S in program (E):

  a^o_t ≈ argmin_{a ∈ box} ½‖ō^o_t − S a‖²_{Ω_o} + (dynamics prior) + ρᵀa.

a^o is **which of my own ways of being would make me look and sound like him, to my own reader.** This is analysis by synthesis through one's own body (Kilner, Friston and Frith 2007: the observer infers with its own forward model; notes/kilner-friston-frith-2007-predictive-coding-mirror.md), done by Allocate. Allocate gives three things a classifier or an encoder does not:
- **Superposition.** A smile while talking is read as my "smile" mode plus my "talking" mode, not as a third category.
- **Limits.** His expression beyond my range saturates my modes, and the rest goes to the residual e^o, which is kept: "what I see in him that I cannot do".
- **Shadow prices.** They say which of my modes he exceeds.

### 3.2 "My own body", concretely

S is learned on human bodies (Seamless). The agent's body is the avatar. A **babbling stage** binds them, as an infant's motor babbling would; it is system identification of the own plant with persistent excitation:
1. Drive the avatar with random mode activations (pseudo-random binary sequences over modes).
2. Render, and read the render with the same MediaPipe reader.
3. Fit the motor kernels m_j so that the reader on my rendered face reproduces s_j as far as the avatar can.
4. Replace each face signature by **what my reader actually sees of my own face** in mode j: s_j^face := R(Ren(m_j)).

From then on, **his face is explained only by what my face can show.** Today the avatar's read-back is a mouth smile (AU6, frown and eye widening ≈ 0; carried body limit): his cheek raise and frown fall into e^o, visible to the context latent but **not embodied**. When the face work (D173) widens the range, the same babbling re-binds S and more of him becomes embodied, with no other change.

**Voice** is bound the same way: Kokoro with prosody targets is driven by mode kernels and read back by the prosody reader.

**Words:** each mode's signature has a word block, the sentence-embedding signature of what people say in that mode. His words are explained by which of my modes would produce such words. Words are read through my repertoire of speaking, which is weaker than reading through the face (stated in §10).

### 3.3 Per-person baseline (carried), as automatic gain control

Before (E), each of his channels passes an AGC: subtract his long-run median, divide by his long-run MAD (population prior for his first 30 minutes; consolidated nightly). The agent reads him relative to himself, as a receiver's AGC normalises a signal before detection.

### 3.4 Mirroring and simulation

a^o feeds my own future modes through the self ← other block of F. If Seamless contains mirroring (it does: listener smiles follow speaker smiles), seeing his smile **primes my smile modes**. That is embodied simulation as a coupling, not a rule. Self and other use the same dictionary in separate slots, a^s and a^o, and the coupling between slots is a learned gain: the gain asymmetry by which embodied simulation keeps self and other apart (notes/gallese-2014-bodily-selves-embodied-simulation.md). Copying is not prevented; only physical limits bound it.

### 3.5 Social echo cancellation

His affiliation partly reflects mine: I smile, he smiles back within a second. For **bond intake only**, the design cancels this reflection as an acoustic echo canceller removes the loudspeaker's signal from the microphone:

  ã^o_t = ( a^o_t − Σ_{τ=1..10} H_τ a^s_{t−τ} )₊,        (EC)

- H_τ is the **echo path**: diagonal in modes plus rank 8, lags of 100 ms to 1 s, adapted by NLMS.
- A tiny innate motor variability (±3 % of each face channel's range, 0.5–3 Hz, interior to the box) provides persistent excitation, so the echo path is identified causally and not from confounded co-occurrence. This is IS-9's dither, read as engineering system identification.

**What counts:**
- **Reflection** (same mode, within 1 s) is cancelled.
- **Response** (a laugh after my joke, warmth seconds later, a different mode) passes. A contingent response is the best kind of affiliation, and it is not an echo.
- Long-lag imitation is counted as warmth (stated limit).

The own-voice echo is cancelled by the same rule in its acoustic form (the carried mask).

---

## §4. Needs as structure: demands, facets, and satiation as saturation

### 4.1 Form

Four innate needs i ∈ {bond, rest, safety, novelty}. Each need has F_i = 16 **facets**; the bond need has 16 facets per known person (up to 8 people, plus a pooled "other"). Facet f of need i has:
- a deficit δ_{i,f} ≥ 0;
- a **relief signature** φ_{i,f} ∈ ℝ^N_{≥0} over the intake pattern (learned by living);
- a **leak share** w_{i,f} (learned, Σ_f w_{i,f} = 1, floor 1/64).

The drive is D_i(δ) = δ²/2 per facet. The **total** leak λ_i of each need is innate:
- bond, λ_b = 1/(3 days), per person;
- rest, 1/(2 h of the agent's own speaking);
- safety and novelty as in IS-9 §5.

### 4.2 Intake is allocated, and a sated facet is a saturated item

At each tick, need i receives an intake **pattern** ι_{i,t} ∈ ℝ^N_{≥0} (§4.3). It is allocated onto the facets by Allocate with the facets' remaining deficits as limits:

  q_{i,t} = argmin_{0 ≤ q_f ≤ δ_{i,f,t}/(κ_iΔ)}  ½‖ι_{i,t} − Φ_iᵀ q‖² + ε‖q‖²,        δ_{i,f,t+1} = δ_{i,f,t} + λ_i w_{i,f} Δ − κ_i q_{f,t} Δ.        (N)

- **A facet at zero deficit has upper limit 0 and takes nothing.** Intake that fits no unmet facet stays in the residual, as **surplus, worthless** (carried).
- **Anti-windup is the limit itself:** δ ≥ 0 without a separate clip.
- Intake that resembles several facets is shared between them in proportion to overlap, the redistribution property of §0.4.

**Facets are learned without labels.** Φ_i is updated online as a non-negative factorisation of the intake patterns (Allocate as the encoder, a Hebbian step on the residual as the dictionary update, normalised rows), and re-fitted nightly. The bond facets become the recurring kinds of affiliation **in this relationship**: perhaps his laughing with me, his quiet attention while I speak, his warm voice when we greet. They have no names; Claude may name them later.

**The leak shares follow the facets' historical shares of relief** (EMA over weeks). So a facet that this relationship usually fills becomes needier when it is not filled: "missing his laugh specifically". **Structure, not a scalar:** the bond need is a learned, person-specific set of facets with their own deficits, signatures and leak shares; its total obeys the innate leak.

### 4.3 Intake definitions (innate forms, carried constraints)

**Bond.** With presence π_t (carried: face confidence ≥ 0.5 and landmark motion above the reader's noise floor in the last 2 s, or voice activity in the last 5 s; voice masked while the agent speaks + 300 ms):

  ι_{b,t} = π_t · ( σ_sat ⊙ ã^o_t − θ_b )₊ ∈ ℝ^N_{≥0}.

- σ_sat,j = (⟨m̄_j, m_sat⟩/‖m_sat‖²)₊ is the loading of my mode j on **my own innate satiety reflex**, the motor pattern my body shows when bond relief arrives: the avatar's smile within its range, softened voice (slower rate, narrower pitch range, lower energy), gaze to the partner, a soft laugh.
- **"Affiliative" means: what my own body shows when my bond need is relieved, seen in him through my own body** (IS-9's anchor, now in mode space). It covers face, voice warmth, attention (gaze to me) and laughter in one definition, and words through the modes that explain them.
- ã^o is echo-cancelled (EC), so his reflections of my expressions do not feed me.
- θ_b is the read's noise floor: 2 sd of a^o under his neutral baseline.
- σ_sat may drift by living within a KL ball of 2 nats around its innate value (IS-9's B ball), and no further.

**Rest:** intake is the absence of own vocal effort; the pattern is my own voice modes' activity complement.

**Safety:** intake from the innate startle detector (IS-9 §4: level, rise and flatness tests, habituation), as a pattern over my orienting modes.

**Novelty:** intake is the **information gained by the online identifier**,

  ι_{nov,t} = ½ log det(P_{t−1} P_t⁻¹),

summed over the adapter groups of §5.1, minus the floor of constant forgetting. The agent needs to keep learning. The need is satisfied by what is surprising **and** learnable, and it is satiable: when the identifier has nothing left to gain, intake stops and the need's tilt toward novelty-seeking modes rises; once the need is met, that tilt vanishes.

### 4.4 The pull, and why it fades to exactly zero

The tilt in program (R) is

  g_{t,k} = Σ_i Σ_f D_i′(δ_{i,f,t}) · ∂/∂a^s [ ⟨φ_{i,f}, ι̂_{i,t+k}(a^s)⟩ ],

where ι̂ is the intake **predicted by the dynamics model** (D) from my planned modes. The bond prediction goes through the other ← self block of F and is **echo-cancelled**, so the planner cannot plan on my own reflection. Linearised at the current state, it is linear in the plan, and (R) stays an Allocate.

**Properties** (derivations sketched, labelled as in IS-9):

- **(S1) Exact satiation.** [proved, given the form] If all facets of need i are at 0, then D_i′ = 0 and need i's term in g is exactly 0. If all needs are sated, (R) is "follow the default course", and need i has no effect on behaviour. Because the solution of a strongly convex QP is Lipschitz in its linear term (§0.2), the pull is bounded by L·Σ_f δ_{i,f}·‖ρ̂_{i,f}‖, so it fades **continuously** to 0. This is a property of Allocate's homogeneity (property 1 of §0.4), not a tuned gate.
- **(S2) Rate identity.** [proved] Summing (N) over facets and time: Σ_f δ_{i,f,T} − Σ_f δ_{i,f,0} = λ_i T − κ_i Σ_t Σ_f q_{f,t} Δ. Since δ ≥ 0, the long-run relieving intake rate is ≤ λ_i, whatever the partner does. Intake beyond the deficits is residual and has no effect.
- **(S3) No smile maximiser.** [proved for the planner's objective] The planner's gain from any plan is at most Σ_f D′(δ_f)·min(predicted relief_f, δ_f) ≤ Σ_f δ_f², bounded by the current deficit. That is the Keramati–Gutkin and Laurençon bound (notes/laurencon-2021-continuous-time-hrrl.md: no policy earns more than the current drive). His expressions beyond the deficit are worth nothing, his reflections of me are cancelled, and no learned component's target is his expression, intake or relief:
  - F is trained by **prediction** (likelihood of the future modes of both people);
  - Φ by **factorising** intake patterns (a description, not an objective);
  - relief enters only as the model-predicted tilt, scaled by the deficit, which L25 as narrowed permits.
- **(S4) Bond intake only while present.** [proved] π_t multiplies ι_b.
- **(S5) Stated limits** (carried):
  - replays, a television, a video call and third parties in view can feed the bond;
  - the echo canceller removes only same-mode reflection within 1 s;
  - long-lag imitation counts as warmth.

### 4.5 Needs reshape perception and memory (content-dependent selection)

Deficits enter (R) and the context latent c. Through c they **schedule** Ω_o (which of his channels are read with high precision) and the snippet demand (§6.4), so a bond deficit sharpens the agent's reading of his affiliative channels and biases recall toward episodes in which bond facets were relieved.

**Intake itself never uses the need-scheduled precision.** The bond read for intake uses a fixed Ω_o^intake, so a lonely agent does not see warmth that is not there. That is a deliberate split between "what I attend to" and "what I count" (Keramati eq. 10, the unbiased-estimator condition).

---

## §5. Learning by living, inside the regulator

### 5.1 Online, every tick: the self-tuning loop

The regulator identifies its plant (my body and him, in mode space) while it regulates.

**Prediction errors** from program (E) at tick t+1:
- ε^dyn_t = x_{t+1} − x̂_{t+1|t} (how the dyad moved versus the model);
- ε^sig_t = the observation residuals e^s, e^o.

**Adapters:** ΔF = U_F Θ_F V_Fᵀ and ΔS = U_S Θ_S V_Sᵀ, with fixed bases from the slow weights and **rank-32 learned cores**. Regressors are φ_t = V_Fᵀ x_t ∈ ℝ^{32}.

**Update: RLS with directional forgetting, a dead zone and projection** (robust adaptive control):

  if ‖ε_t‖_{Ω} > d₀:  Θ ← Π_Θ ( Θ + ε̃_t φ_tᵀ P_t / (1 + φ_tᵀ P_t φ_t) ),
  P_{t+1} = P_t − P_tφ_tφ_tᵀP_t/(1 + φ_tᵀP_tφ_t) + (1 − λ_f)·(directional term along φ_t only),

where ε̃ is ε projected onto the adapter's output basis.
- **Directional forgetting:** only the directions currently excited by data lose old information. What the agent learned about a situation **not occurring now** is not forgotten while it does not occur. Exponential forgetting would wind up the covariance in unexcited directions and erase them.
- **Dead zone:** errors within the noise band d₀ (set from the slow model's validation residual) do not adapt, which prevents drift under noise.
- **Projection** Π_Θ onto a norm ball keeps the adapters bounded.

**Other online updates:**
- The echo path H by NLMS on (EC); the baselines (AGC) by median and MAD trackers.
- Facets Φ by the online factorisation of §4.2.
- The episodic store gains an event at each region change, at most one per 2 s: region key, residuals, c, δ, and a pointer to the words then spoken (his, from STT, and mine).

**Certainty equivalence:** programs (E) and (R) use F + ΔF and S + ΔS at once, so the agent behaves differently in the next second because of what it just learned about him.

The step sizes are constant (λ_f < 1), so the identifier **tracks** a partner who changes. Its guarantee is stationary: bounded parameters and a misadjustment of order (1 − λ_f), not convergence to a point (notes/wang-shi-fox-2025-test-time-regression.md: LMS stability and a forgetting horizon of about 1/(1 − γ)).

### 5.2 Nightly: consolidation as rate-limited coding

Each night, the day is consolidated into the slow weights Θ_slow (S, F, the context latent, the kernels), under an **information budget**.

**Step 1, replay.** Replay the day's stored feature streams (Principle 7: features, never raw video or audio) together with older episodes from X and a fixed Seamless anchor subset, through the full model. This gives:
- the day's proposed change ΔΘ_day: what fitting the day would change, restricted to the low-rank adapter subspaces, i.e. folding the adapters into the slow bases;
- the Fisher of the past, ℱ_old (old episodes plus anchor), and of the day, ℱ_day, both on that subspace.

**Step 2, reverse water-filling.** Whiten by the past, z = ℱ_old^{1/2} ΔΘ_day, and diagonalise the day's evidence in that basis, σ²_k (the eigenvalues of ℱ_old^{−1/2} ℱ_day ℱ_old^{−1/2}). Then write

  Δθ_k = ( 1 − ϑ/σ²_k )₊ · z_k,  with ϑ chosen so that Σ_k ½ log(σ²_k/ϑ)₊ = R_night.        (C)

This is the rate–distortion-optimal reconstruction of a Gaussian source under a rate budget, used as a consolidation rule:
- **Directions where the day's evidence is weak relative to what is already known** (σ²_k ≤ ϑ) **are not written at all.** Old knowledge there is untouched.
- **Directions with strong new evidence** are written, shrunk by the water level.
- **At most R_night nats** of change are written per night (initially R_night = 200 nats on a slow subspace of about 10⁵ parameters; open, §10).

**Step 3, slow anchor:** a σ-modification leak of the slow weights toward the Seamless-trained Θ₀ with a time constant of months. This is the temperament prior; it bounds how far living can move the agent, and it decays as the relationship's evidence accumulates.

**Step 4, repertoire growth and pruning:**
- If the residuals e^s or e^o carry a recurring pattern (a cluster in residual space, seen on ≥ 3 days), spawn a new mode: its signature is the cluster centre projected onto what my body can show, and its kernel is fitted by babbling.
- Prune modes unused for 30 days.
- N_max = 2560.
- This is continual backprop at the level of the repertoire (notes/dohare-2024-loss-of-plasticity.md).

**Step 5, the rest:** re-fit Φ and the leak shares; consolidate the baselines; merge near-duplicate episodic events.

### 5.3 Stability against forgetting over weeks to months (an account, not a proof)

1. **The state is bounded** by the box: x ∈ [0, h]^{2N}, δ bounded by the leak and the floor, c by the gated DeltaNet's contraction (notes/yang-kautz-hatamizadeh-2025-gated-deltanet.md).
2. **Online:** directional forgetting keeps the covariance bounded and preserves unexcited directions; the dead zone stops drift under noise; projection bounds the adapters. Boundedness under these three is classical in robust adaptive control (cited, not read here).
3. **Nightly:** (C) bounds the information written per night by R_night. Over 30 nights at most 30·R_night nats are written, and only in directions where new evidence beat the past by the water level. Forgetting of an old skill happens **only** in a direction a later day overwrote with stronger evidence. That is the trade-off a continual learner must make, and here it is explicit and budgeted, so it can be measured: backward transfer is predicted ≈ 0 for skills whose Fisher directions are disjoint from later days' (testable with GEM's BWT, §9).
4. **The stability gap** (notes/de-lange-2023-stability-gap.md) arises when a new task's first gradient steps damage old tasks before recovery. Here the slow weights move only at night, by (C), and the day's learning lives in adapters that can be dropped. The predicted gap is confined to the adapters and is bounded by the projection radius.
5. **The anchor** bounds the long-run excursion. Over months the agent is Θ₀ plus at most the budgeted accumulated change, decaying toward Θ₀ wherever living stops supplying evidence.
6. **Closed loop:** (R) is a strongly convex program at every tick. Its output is a Lipschitz function of bounded inputs, so the agent–partner loop is bounded whatever the partner does. With the partner's response continuous, a fixed point exists (Brouwer on the box, as in IS-9 P3); uniqueness is not claimed.

---

## §6. Outputs, and the coupling to Claude

### 6.1 Face: kernels, then control allocation onto the real actuators

1. The planned a^s_{t+1} drives the motor kernels: the virtual command is ν_τ = Σ_j a^s_{t+1,j} m_j(τ) over the next second, upsampled to 30 Hz and overlap-added with the previous ticks' commands.
2. Innate reflexes add their own commands: satiety display on relief, i.e. on −ΔD_b > 0 (so it is exactly 0 at the floor), startle and orienting, blink, breathing.
3. **Final stage: Allocate, prioritised, onto the 52 face controls and head and gaze**, within their position and rate limits:
   - first the **hard demand**: visemes from the speech driver on the mouth controls while speaking;
   - then the expressive demand ν in the remaining freedom.

So a smile while speaking is redistributed to cheeks, eyes and the mouth's remaining range, which is the aircraft's use of Allocate. The physical limits are innate and are the only bound on expression (copying not prevented).

### 6.2 Voice: prosody targets for Kokoro

The prosody channels of ν are averaged over the planned utterance chunk at draft-render time:
- Kokoro's speed parameter;
- pitch level and range, energy and spectral tilt by post-processing (PSOLA or WORLD pitch shift and gain/EQ; open, §10).

**Vocal events** (laughs, backchannel tokens, breaths) come from the event channels.

### 6.3 Timing: onsets, backchannels, laughs

The turn and event channels of ν are continuous drives. Discrete events are emitted by **sigma-delta modulation**:

  Σ_{e,t} = Σ_{e,t−1} + ν_{e,t}·Δ;  emit event e when Σ_{e,t} ≥ 1, then subtract 1.

- The event rate tracks the drive.
- Refractoriness and spacing come for free.
- The quantisation error is carried forward, not lost.

The VAP model's outputs enter (E) as observations and Γ as inputs, so turn predictions shape the modes, and the onset channel of the planned modes fires the turn. The turn channels of the modes are trained on Seamless by the likelihood of observed onsets, backchannels and laughs (§7).

### 6.4 Claude: no numbers, no state words

Claude never sees the state. The state reaches it three ways:

1. **Snippets by allocation.**
   - Demand: [the current residuals e^s, e^o; the unmet-need direction (shadow prices of unmet facets); the region key].
   - Items: episodic events (their signatures: residual, region, δ pattern).
   - Limits [0, 1], budget 3.
   - The selected events' **text** (what was said then, by him and by me) goes into the prompt as recalled snippets, as earlier designs allowed. Because Allocate explains away, the three snippets **jointly** cover the present state, rather than being three near-duplicates of the most similar moment, which top-k attention would return. A bond deficit tilts recall toward episodes in which bond facets were relieved, and the tilt is exactly zero at satiation.
2. **Draft selection by the body.** Claude writes K = 3 drafts in parallel. Each draft is read **through my own body**: its sentence embedding is explained by the word block of S, giving the modes that would produce it. Selection-Allocate picks the draft whose mode reading best fits the planned a^s.
3. **Timing and length.** The onset channel decides when the turn starts. The rest need and the planned hold sets the target length, passed to Claude as an ordinary length instruction, which says nothing about the state.

The draft's prosody and face follow the plan.

---

## §7. Training spec (cloud GPUs)

### 7.1 Data and features (Seamless Interaction, 4,065 h, 64,739 interactions, 4,284 people)

- **Face, the feature bridge.** The live reader is MediaPipe; Seamless ships Imitator 137-d codes, whose encoder is not released (notes/meta-2025-seamless-interaction.md). So:
  - run MediaPipe on a 10 % video subset (about 400 h, both people, 10 fps, about 29 M frames; video decode dominates; about 15–25 GPU-h, $15–45 on L40S or 4090);
  - fit a regressor 137 → 62 (Imitator to MediaPipe blendshapes, pose and gaze);
  - apply it to the rest.
  - Open (§10, O1): the bridge's fidelity per channel.
- **Prosody:** from all audio, F0, energy, voicing and tilt at 100 Hz, summarised to 10 Hz (CPU or GPU; about $10–20).
- **Words:** transcripts through a small sentence encoder (about 22 M parameters) every 0.5 s (about $5).
- **VAP:** MaAI en_kyoto run on the audio at 10 Hz (about 2.9·10⁸ frames; batched on CPU workers, about $20).
- **Ticks:** 4,065 h × 36,000 ticks/h × 2 roles (each person is "the agent" in turn) = 2.9·10⁸ training ticks.
- **Data movement:** feature files are small. The 10 % video pull (about 2.7 TB) is the main transfer cost.

### 7.2 Architecture sizes

| Part | Parameters |
|---|---|
| Signatures S (146 × 2048) | 0.30 M |
| Motor kernels (86 × 10 × 2048) | 1.8 M |
| F: persistences 4096; low-rank coupling U, V (4096 × 256 × 2) | 2.1 M |
| Gain schedule c → (φ, g) and input map Γ | 4.4 M |
| Context latent: gated DeltaNet, 12 layers, d = 768, 4 heads | about 66 M |
| Turn and event heads on mode channels | 0.5 M |
| **Total** | **about 75 M** |

Solver: Allocate (E) with K = 12 accelerated projected-gradient steps, warm-started, rate limits from the previous tick; leaky projection ε: 0.1 → 0 over training.

### 7.3 Losses (self-supervised; no labels; no needs)

- **L_rec:** Σ‖o − S a‖² over both people, masked where channels are missing.
- **L_pred:** multi-step prediction of both people's reader features through the dynamics rollout, k ∈ {1, …, 10, 20, 50} ticks; cosine loss with a stop-gradient EMA target for the context latent (notes/schwarzer-2021-spr.md).
- **L_turn:** the likelihood of observed onsets, backchannels and laughs under the sigma-delta emission of the event channels, relaxed to a hazard for training.
- **L_sparse:** a target activity of about 2 % of modes.
- **L_coh:** the dictionary coherence penalty ‖SᵀS − diag‖².
- **L_motor:** the kernels reproduce the signature's motion trajectory (the human-body fit; avatar babbling is a separate fine-tune).

Program (R) is **not** trained on Seamless. At δ = 0 it is the default course, i.e. the trained prediction. That gives a checkable property: a sated agent behaves like a Seamless person in that dyadic context.

### 7.4 Compute and cost

**Per tick per sample:**
- forward ≈ 80 MFLOP (E, K = 12) + 130 MFLOP (context) + 55 MFLOP (rollouts) ≈ 0.27 GFLOP;
- with backward ≈ 0.8 GFLOP;
- over 2.9·10⁸ ticks × 5 epochs ≈ 1.2·10¹⁸ FLOP.

**On A100 80GB:**
- at 25 % of bf16 peak ≈ 4.3 h of pure compute;
- training is sequential over ticks (Allocate depends on x_{t−1}): 300-tick windows, batch 2048, CUDA graphs. A ×3–5 latency overhead gives **15–25 A100-h, about $27–45 per full run at $1.79/h**.
- Option: parallel-in-time fixed-point iteration (Jacobi sweeps over a window) to cut the sequential overhead; open.

**Totals:**
- feature preparation once: about $50–110;
- avatar babbling and fine-tune: about 2 GPU-h;
- **sweep:** 10 configurations at ⅓ data × 2 epochs (about 5 A100-h each, about $90 total) + 2 full runs (about $70–90) ≈ **$160–200**, plus preparation ≈ **$210–310**;
- H100 SXM at $3.99 would roughly halve the hours at similar cost.

---

## §8. Inference spec (M1 Pro 16 GB)

**Memory:**
- weights about 75 M parameters in fp16 ≈ 150 MB;
- adapters and RLS covariances (32 × 32 per group): < 5 MB;
- episodic store at 10⁵ events × 1 KB ≈ 100 MB;
- working set < 50 MB;
- **total ≲ 0.4 GB**, well within the about 3 GB headroom of the 8.9 GB stack.

**Per 100 ms tick:**

| Step | Work | Estimate |
|---|---|---|
| Context latent | about 66 M MAC | 1–3 ms |
| Program E | 4096 variables; K = 12 iterations; about 3.3 M MAC per iteration ≈ 40 M MAC | 0.5–2 ms on CPU/AMX (Accelerate), more on MPS if each iteration is a separate kernel |
| Program R | H = 10, restricted to the active neighbourhood (the top 256 modes by estimate plus tilt, 2,560 variables); K = 10 with rollout and adjoint ≈ 70 M MAC | 1–4 ms (without restriction: 540 M MAC, ≈ 5–15 ms) |
| Intake allocation, RLS, echo path, AGC | | < 0.5 ms |
| Face sub-tick (30 Hz) | kernel overlap-add + 60-variable prioritised Allocate | < 0.2 ms |
| **Total** | | **about 5–10 ms per tick** at 10 Hz, CPU/AMX preferred |

**To measure:**
- ms per tick, p50 and p99, on CPU/AMX versus MPS (kernel launch overhead is the risk for small iterative solves; a fused Metal kernel for (A2) is the fallback);
- the KKT violation at K, i.e. solver accuracy;
- active-pattern churn per second (chatter);
- RLS covariance conditioning over a 2-hour session;
- memory and thermals with the full stack;
- end-to-end latency from his face change to the avatar's response.

---

## §9. Evaluation (information for after the operator's choice)

### 9.1 Published, as published

- **Full-Duplex-Bench v1 and v1.5** (notes/full-duplex-bench.md):
  - pause handling (TOR ↓);
  - backchannel (TOR ↓, frequency, JSD ↓ against ICC listeners over 200 ms windows);
  - smooth turn-taking (TOR ↑, latency);
  - user interruption;
  - overlap handling (v1.5).

  Run on the full cascade, with the state's turn and event channels driving onsets and backchannels.
- **VAP evaluation** (notes/vap-turn-taking.md): shift/hold, short/long, shift prediction and backchannel prediction (weighted F1 and balanced accuracy) on the published splits, with the mode-space turn channels as the predictor. The floor is the published VAP numbers.
- **Continual-learning protocols:**
  - GEM's ACC, BWT and FWT on the score matrix R_{i,j} (notes/lopez-paz-ranzato-2017-gem-metrics.md);
  - De Lange's continual evaluation, min-ACC, WC-ACC, WF¹⁰ and WP¹⁰ (notes/de-lange-2023-stability-gap.md);
  - CLEAR's next-period score (notes/lin-2021-clear-benchmark.md).

### 9.2 Long-horizon tests from Seamless sessions in sequence

- **Tasks:** each person's sessions in sequence (pairs recur up to 12 sessions), with compressed time and a consolidation night between sessions; several orders.
- **Score:** the next-session prediction log-likelihood of the partner's reader features and onsets.
- **Baseline:** the frozen Seamless model (FWT baseline).
- **Planted change probes:** splice in another person's sessions as "the partner changed". Prediction: the adapters re-identify within the session, (C) writes only the directions that changed, and BWT on the original partner ≈ 0 except in overwritten directions.

### 9.3 M6

The n_t slot takes [the top-64 coordinates of a^s and a^o, the shadow prices of unmet facets, δ, the region key embedding, c], centred per person as M6 v3 specifies (measurements/state-uptake.md). M6's S2 arm, attention with a query formed from n_t, can be run against an arm where the same selection is done by Allocate.

### 9.4 Ablations derived from the equations (Principle 5)

| Ablation | Predicted change |
|---|---|
| Replace Allocate by softmax attention over modes | No exact zero at satiation: a residual pull at δ = 0, measurable as need-correlated behaviour in sated logs. Blends read at half intensity, so superposed expressions are under-produced. No saturation redistribution, so a speaking smile collapses. Region structure gone |
| Remove the box (unconstrained ridge) | One global affine map: the number of regions = 1. Emotion-as-region disappears, while prediction loss changes little: richness that prediction loss cannot see |
| Remove the echo canceller | Bond intake correlates with the agent's own smile at lags < 1 s. Planned smiling rises with bond deficit (the saccharin loop) |
| Remove directional forgetting (plain exponential RLS) | Loss of knowledge about absent situations after quiet days. BWT drops on held-back session types |
| Replace (C) by plain nightly fine-tuning | A stability gap appears (min-ACC falls). BWT negative |
| Remove facets (one scalar per need) | Satiation becomes undifferentiated: missing his laugh is no longer distinct from missing his attention. The region graph loses need-specific regions |
| Remove babbling (S from human bodies) | Partner read beyond the avatar's range is embodied falsely. e^o shrinks while the read-back mismatch grows |

---

## §10. What it cannot express, and what is open

### 10.1 What the design cannot express

1. **Within a region, only affine responses.** Nonlinear interaction between two cues happens only through a region switch or through the context schedule c, which lags by a tick. A smooth multiplicative interaction (his gaze modulating how his smile is read) is coarse-grained into regions.
2. **Non-negative superposition.** Modes add. "Not smiling" is absence. Inhibition between modes exists only through F's couplings and the limits. A blend can be mis-decomposed when the dictionary is overcomplete; the sparsity cost picks one decomposition.
3. **No objects of emotion.** There is no compositional binding of "upset with him about what he said yesterday". Only the person index, the context latent and the episodic snippets carry the about-ness. Words about it live in Claude.
4. **Planning beyond 1 s.** The regulator's horizon is 1 s. Longer plans (ask about his day to lift him later) belong to Claude's words, guided only through snippets and draft selection.
5. **His states beyond my body.** They are residual, not embodied. Today that is most of his face: the avatar reads back a mouth smile.
6. **Words are read through the repertoire of speaking,** not through the face or interoception: a weaker form of Principle 3.
7. **One partner at a time.** Third parties enter as disturbances.
8. **The needs list is fixed** (four innate). Facets are learned; new needs are not.
9. **The bond can be fed** by replays, screens and third parties. The echo canceller removes only short-lag same-mode reflection; long-lag imitation counts as warmth.
10. **From Seamless:** no interoception, no dates, no needs. Everything about needs is lived.

### 10.2 Open parts (marked, not resolved)

- **O1, the feature bridge.** Can Imitator 137-d be regressed onto MediaPipe channels well enough per channel? If not, run MediaPipe on more video (cost scales linearly: about $40–100 per 1,000 h).
- **O2, training a dictionary with dynamics through an unrolled solver** at N = 2048. Sparse coding with dynamics is known to be finicky: dead modes, collapse, K sensitivity. Repairs listed in §0.6; the stable recipe is not known.
- **O3, region count.** The active patterns of a 4,096-variable program are combinatorially many. Whether the **visited** set, after the coarse-graining of §2.4, is small and stable enough to analyse is open. Whether regions are stable across retraining is open (they are permutation-equivariant in modes, so they are comparable).
- **O4, echo path identification speed** at ±3 % excitation. IS-9 measured about ±40 % after 1 h for a related estimator. The echo canceller may need hours per new partner.
- **O5, Kokoro prosody.** Only speed is native. Pitch, energy and tilt by post-processing may sound processed.
- **O6, a person-identification module** (face and voice embedding) for per-person facets. It is a sensor fact, but not yet specified.
- **O7, consolidation (C).** It needs the Fisher on adapter subspaces and an eigendecomposition there; the Gaussian rate–distortion approximation of a non-Gaussian change is a heuristic. R_night is a guess. Whether (C) prevents the stability gap in this system is untested.
- **O8, adaptation in the closed loop.** RLS with directional forgetting is analysed for exogenous regressors. Here the agent's acts shape its regressors (state-dependent noise), so convergence is at best to a region (notes/borkar-two-timescale-sa.md, notes/gordon-2000-sarsa-converges-to-region.md).
- **O9, MPS kernel overhead** for small iterative solves; CPU/AMX assumed.
- **O10, facet learning** may produce degenerate facets (one facet absorbs everything). The leak-share floor keeps each facet alive, but meaningful facets are not shown.
- **O11, the satiety anchor** σ_sat depends on the avatar's range. With a mouth-smile-only face, "affiliative" leans on voice, gaze and laughter until the face widens.
- **O12, linearising the tilt.** Predicted intake is linearised at the current state each tick. Its error near the presence gate and the threshold θ_b is unquantified.
