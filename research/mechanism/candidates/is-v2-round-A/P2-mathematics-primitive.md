# P2 (pure mathematics): Ledgered Transport, a state made of measures that use each other up

Designer P2, IS-v2 round A, new-primitive group. Field: pure mathematics (transport, geometry of measures, polyhedral geometry). Written 2026-12-01 under problem-internal-state-v2.md (decisions two to six), the v2 criteria in candidates/internal-state-obligations.md, the designer brief, the primitive addendum, and Addendum 2 (boldest mechanism that can still be stated in equations; open parts marked, no self-judgement of novelty).

Open parts are marked **[OPEN]** where they occur and collected in §10.

---

## 0. The operation: Ledgered Transport (LT)

### 0.1 Where it comes from in the field

Kantorovich's relaxation of Monge's problem moves mass from one measure to another at least cost. Its plan π has two marginals: what each source gives and what each sink receives. The mathematical observation behind LT is this. **Softmax attention is a degenerate transport plan.** It keeps only one marginal: each query receives exactly mass 1. It drops the other: a key can give unboundedly. So nothing in attention is ever *used up*, and no query can *want nothing*.

Restore the second marginal, make both marginals inequalities (partial transport: Caffarelli–McCann, Figalli), and give transport a value threshold. The marginals then become **budgets**. Carry the budgets from one step to the next, and let the transport spend them while an external source refills them. The budgets then become **state**: two measures that the plan drains and that their sources refill. The continuous-time object is a pair of measure-valued ODEs coupled through an optimal plan. It is a transport cousin of the Hellinger–Kantorovich / Wasserstein–Fisher–Rao dynamics, in which mass is moved *and* created or destroyed. In LT, mass is destroyed only by being transported and created only by the sources. That one rule is the whole operation.

### 0.2 Inputs and outputs (one head; heads are independent "commodities")

At step t:

| Symbol | Shape | Meaning |
|---|---|---|
| Q | N × d_k | demand positions (queries) |
| a_t | N, in [0, A] | **demand ledger**, carried across steps; A ∈ ℝ^N_{≥0} capacities |
| K | M × d_k | supply positions (keys) |
| V | M × d_v | supply contents (values) |
| b_t | M, in [0, B] | **supply ledger**: carried for persistent items, fresh for new items |
| λ | scalar | value threshold: transporting a unit is worth λ minus its cost |
| ε | scalar > 0 | entropic temperature |
| ρ^a_t, ρ^b_t | N, M, ≥ 0 | refill rates (sources) |

Outputs:
- plan π_t (N × M);
- intake r_t = π_t 1 (N);
- uptake s_t = π_tᵀ 1 (M);
- transported content O_t = π_t V (N × d_v, **not normalised**);
- residual demand u_t = a_t − r_t;
- residual supply w_t = b_t − s_t;
- dual prices f_t (N), g_t (M);
- the updated ledgers a_{t+1}, b_{t+1}.

### 0.3 Equations

**Gain.** G_ij = λ − c(q_i, k_j), with c(q, k) = ½‖q − k‖²_{M_h} (a per-head metric; for some heads in §3 a pullback metric).

**Plan (entropic partial transport with a value threshold):**

  π_t = argmax_{π ≥ 0, π1 ≤ a_t, πᵀ1 ≤ b_t} ⟨G, π⟩ + ε H(π),  H(π) = −Σ_ij π_ij (log π_ij − 1).

**Dual form.** The Lagrangian with multipliers f, g ≥ 0 gives

  π_ij = exp((G_ij − f_i − g_j)/ε),

and the dual is D(f, g) = ⟨f, a⟩ + ⟨g, b⟩ + ε Σ_ij exp((G_ij − f_i − g_j)/ε), minimised over f, g ≥ 0. Complementary slackness: f_i > 0 only if row i is full (r_i = a_i), and g_j > 0 only if supply j is exhausted (s_j = b_j).

**Solver (exact block coordinate descent on the dual; L iterations).** With kernel 𝒦 = exp(G/ε), u = exp(−f/ε) and v = exp(−g/ε), repeat:

  u_i ← min(1, a_i / (𝒦 v)_i),  v_j ← min(1, b_j / (𝒦ᵀ u)_j).

Each block update is the exact 1-D minimiser projected onto f, g ≥ 0, so D decreases monotonically. Then a final **shrink pass**: π ← diag(min(1, a / π1)) π. Row shrinking can only lower column sums, so **both inequalities hold exactly after any number of iterations L ≥ 1.** Conservation does not depend on convergence.

**Ledger update (the recurrence):**

  a_{t+1} = min(A, a_t − r_t + ρ^a_t Δt),  b_{t+1} = min(B, b_t − s_t + ρ^b_t Δt).

**Continuous-time form (for analysis):** ȧ = ρ^a − r(a, b, C), ḃ = ρ^b − s(a, b, C), where r and s are the marginals of the optimal plan.

### 0.4 What it computes (properties that hold for every input)

1. **Conservation (P-cons).** For every row i and horizon T:
   Σ_{t<T} r_i(t) ≤ a_i(0) + Σ_{t<T} ρ^a_i(t) Δt.
   The same holds for every supply item j. Long-run mean intake ≤ mean refill, **whatever the supply**.
2. **Exact zero (P-zero).** If a_i = 0, then u_i = 0, so row i of π is exactly 0 and O_i = 0.
3. **Quality threshold (P-λ).** As ε → 0, π_ij > 0 only where c(q_i, k_j) < λ + f_i + g_j ≤ … (in the LP limit, only where c < λ). Supply that is not close enough to what is wanted is not taken at all.
4. **Exclusivity (P-excl).** Σ_i π_ij ≤ b_j: two rows that want the same item split it; they do not clone it.
5. **Bounded output (P-bd).** ‖O_i‖ ≤ a_i · max_j ‖v_j‖. The output scales to zero with demand.
6. **Prices.** f_i = ∂OT_ε/∂a_i and g_j = ∂OT_ε/∂b_j, by the envelope theorem. f_i is the value of one more unit of i's budget: zero when the row is not full. g_j is the scarcity of supply j: zero when j has leftover mass.
7. **Attention as a degenerate case.** Take row equalities π1 = 1 (a ≡ 1, as equality), b ≡ ∞, no ledgers, ε = √d_k and c = −⟨q, k⟩. Then π = row-softmax(QKᵀ/√d_k) and O is attention. LT keeps attention's score-then-mix, and adds four things: inequality rows (wanting less than 1, or nothing), capped columns (things run out), a value threshold (taking nothing rather than the least bad), and carried ledgers (what was used stays used, and wanting grows back).

### 0.5 Cost

Per head and step:
- cost matrix: O(N M d_k);
- solver: O(L N M) exponentials and log-sum-exps;
- mixing: O(N M d_v).

Memory is O(N M) per head. This is attention's cost times about (1 + 2L/d_k). Across time, the ledgers' min/clip makes the recurrence **non-associative**. There is no parallel scan over time: steps run sequentially, and all work inside a step is parallel. Training therefore parallelises over batch, not over time (§7).

### 0.6 What attention or a recurrent update cannot compute, with examples

- **E1. Not counting twice.** A 3-second laugh stays in a context window of 15 s at 12.5 Hz: 37 ticks of re-reading.
  - Attention (or a summing recurrence) integrates its content 37 times; a learned gate can learn not to, but nothing guarantees it, and it fails out of distribution (a 10-minute laugh track).
  - LT's supply ledger for that item is spent once: Σ_t s_j(t) ≤ b_j(0) + its refill, for **any** input sequence.
- **E2. Wanting nothing.** A softmax always outputs a convex combination of mass 1; transformers grow "attention sinks" to fake attending to nothing. An LT row with a_i = 0 receives exactly 0.
- **E3. Nothing here is what I need.** If every supply item is costlier than λ, attention still mixes the least bad. LT transports nothing (as ε → 0) and reports it: u_i stays large while supply w is left over. That is a distinct, readable condition: supply present, but none fits.
- **E4. Competition with memory.** Two rows wanting one scarce item split it, and its price g_j rises. A recurrent update has no notion of a shared, depletable resource.
- **E5. A rate law for free.** The mean intake of a row cannot exceed its refill rate, a property of the row's own source, not of how much is on offer. No gated recurrence states such a bound by construction.

### 0.7 How it trains

- **Gradients:** autodiff through the L unrolled solver iterations, with the min(1, ·) caps as subgradients. Alternatively, implicit differentiation at the dual optimum: ∂value/∂G = π, ∂/∂a = f, ∂/∂b = g. A smooth-min (softmin with temperature τ_cap) replaces min in training only, if piecewise gradients prove noisy.
- **Through time:** truncated BPTT through the ledgers, which are piecewise-linear maps. When a ledger sits at its cap (a = A) or at 0, its gradient is 0. That is correct, but it can starve rows (failure F2 below).
- **No special estimator** is needed. ε and λ are learned per head through bounded parametrisations: ε = ε_min + softplus(·), λ = λ_max·tanh(·). For heads whose constants are innate (§4), they are fixed.

### 0.8 Failure modes

- **F1. ε too small:** near-hard plans and vanishing gradients. **ε too large:** mass leaks across the λ threshold, and P-λ holds only softly.
- **F2. Dead rows:** a row whose ledger stays at 0 gets no gradient to its query. Remedy: a training-only demand floor a_min for learned (non-innate) heads, and continual-backprop re-initialisation of rows with zero lifetime flux (Dohare 2024).
- **F3. Supply starvation:** if every supply ledger is exhausted, nothing flows and nothing learns.
- **F4. Mass carries content:** a network may smuggle content through learned masses on free heads. Innate heads (§4) fix their masses' form to prevent this where it matters.
- **F5. Too few iterations:** feasibility is exact by the shrink pass, but the plan is sub-optimal (it under-transports). L is a measured hyperparameter.
- **F6. Wrong refill constants:** a persistent but important item (a persistent threat, a stable fact) is used up and then ignored. Habituation is built in and can be wrong.

### 0.9 Two derived operations from the same field, used by the core

**(a) Transport type (a stratification).** In the LP limit ε → 0 with G fixed, the optimal plan is piecewise linear in (a, b). The pieces are the polyhedral chambers of a parametric LP: the regions of (a, b)-space where the same constraints bind. For ε > 0 the chambers are smoothed, and a soft type vector is read per row and per supply:

  τ_i = softmax over { full: r_i ≈ a_i > 0 ; misfit: u_i > 0 and supply left over but G < 0 ; absent: u_i > 0 and no supply ; sated: a_i ≈ 0 }.

These are computed from u, w, f, g and the signs of G. **The type is a combinatorial object that the operation produces by itself**, with no labels. §2 builds emotion on it.

**(b) Displacement readout (McCann interpolation).** Given a plan π from a self-measure σ = Σ_i a_i δ_{x_i} to target supply positions, the displacement interpolation at fraction θ ∈ [0, 1] moves each atom along the plan:

  x_i(θ) = x_i + θ (T̄(x_i) − x_i),  with T̄(x_i) = Σ_j π_ij y_j / r_i (the barycentric projection).

§6 uses this to move the agent's own body toward what its state transports, at innately rate-limited speed.

---

## 1. The state

**The internal state is a family of finite measures on one learned space, plus the positions of their atoms.** Every part is one or more LT ledgers. The core is a recurrent stack of LT blocks over these measures. Tick Δt = 80 ms (12.5 Hz, the frame rate of the Mimi codec that Kyutai STT already runs live).

### 1.1 The ground space

𝒵 = 𝒵_body ⊕ 𝒵_ctx:
- **𝒵_body ⊂ ℝ^64** is the agent's own body latent. It is the code of the agent's own forward model g_self: 𝒵_body → (face-reader features, voice-prosody features). Its metric is the pullback **M_body(z) = J_g(z)ᵀ J_g(z) + η I**: two body states are far apart when they would *look and sound* different on the agent's own body.
- **𝒵_ctx ⊂ ℝ^320** is learned context: words, timing, situation.

Slot contents live in ℝ^384 and are projected per head to keys and queries in 𝒵 (d_k = 48 per head after projection).

### 1.2 The measures

| Measure | Atoms | Per-atom state | Ledgers | What it is |
|---|---|---|---|---|
| **Slots** 𝒮 | N = 96 | content h_i ∈ ℝ^384 (the atom's position), demand ledgers a_i^{ℓ,h} for 6 blocks × 8 heads | 96 × 48 | the working state: 64 general slots, plus 32 need slots (4 needs × 8 atoms) |
| **Need measures** ν_c, c ∈ {bond, rest, safety, novelty} | the 8 need slots of c | anchor z̄_i ∈ 𝒵_body; demand a_i^c in head c of block 1 | 32 | **each need is a measure**: where its demand lies and how much is unmet (§4) |
| **Partner measure** μ_t | ~4 fresh tokens per tick (face, voice, words, gaze/head) | position in 𝒵 via the agent's own body model (§3); supply ledger | per token | the partner read through the agent's body |
| **Self measure** σ_t | ~4 fresh tokens per tick | own efference copy, own rendered face read back, own voice heard (echo-subtracted) | per token | the agent's own body as it feels and sees itself |
| **Working memory** 𝒲 | W = 192 items (one pooled item per tick, 15.4 s) plus the salient fresh tokens of the last 2 s | key, value, supply ledgers b_j^{ℓ,h} | 192 × 48 | recent supply, partly spent |
| **Episodic store** ℰ | up to 50,000 items per person (budgeted mass) | key (64-d prefilter + block keys), value, snippet pointer, person code, recorded uptake vector per need | per item: recall ledger | lived episodes, retrieved 64 per tick |

**Size.**
- content: 96 × 384 = **36,864** continuous dimensions;
- ledgers: 96 × 48 = **4,608** slot ledgers, plus 192 × 48 = 9,216 working-memory ledgers;
- plus the episodic store and per-person fast weights (§5).

### 1.3 One tick

1. **Encode fresh supply.** Partner tokens and self tokens through the shared body encoder E_self (§3); words through a frozen text encoder (MiniLM-class, about 22 M, or the stack's existing e64), projected into 𝒵_ctx; VAP's frame outputs as one timing token.
2. **Gather supply** S_t = fresh tokens ∪ 𝒲 ∪ (64 episodic items prefiltered by a 64-d dot product). That is M ≈ 270.
3. **Six LT blocks.** Each block ℓ has three parts:
   - **intake LT:** slots ← S_t, 8 heads, carried ledgers on both sides;
   - **slot LT:** slots ← slots, no carry. Each slot's supply mass is m_j = φ(u_j) for need slots and softplus(w·h_j) for general slots, so **a need slot's influence on the rest of the state is its unmet demand**;
   - **update:** a gated MLP (384 → 1536 → 384):
     h_i ← LN(h_i + z_i ⊙ MLP([h_i ; O_i ; Ô_i ; e(τ_i) ; log(1 + a_i)])),
     with Ô_i = O_i / (r_i + η) and z_i ∈ (0, 1).
4. **Pool the tick** into one working-memory item. Items leaving the 15-s window go to the episodic store only if their **cumulative uptake** exceeds a threshold: what was used is what is remembered (§5).
5. **Readouts** (§6).

### 1.4 What is innate and what is learned

| Innate (form or constant) | Learned (from which data) |
|---|---|
| The LT operation; the tick; the block layout | Every projection, MLP, gate, encoder and readout: Seamless (population), then living |
| **The four need commodities:** capacities A_c, refill functions ρ_c(·), thresholds λ_c, which sources may supply which need (§4) | Need-atom anchors z̄_i: an innate seed, then a tethered drift learned by self-observation (§4.3) |
| The presence gate, the own-voice echo mask, the self/other gain κ_other = 1/3 (Kuehn 2018: seen touch draws on the observer's own map at about a third of the gain) | Context-dependent shift of need queries, ‖P h_i‖ ≤ r_max (Seamless, living) |
| Reflexes: startle/orient, the satiety display, blinks, breathing (§6.4) | General heads' ε, λ, refill rates within innate bounds |
| Physical limits: the ARKit control box, rate limits, Kokoro's prosody ranges | g_self and E_self: Seamless (people's own streams), then the agent's own rendered face and voice |
| The episodic mass budget per person; the salience threshold's form | The per-person baseline maps; the per-person fast adapters; the episodic contents |

---

## 2. Emotion as strata and trajectories of the transport

Nothing in the state is named. **Two structures come out of the operation itself, and emotion is defined on them.**

### 2.1 Strata: the combinatorial type of the transport

Each need commodity c contributes a soft type τ^c ∈ Δ⁴ (§0.9a): **full**, **misfit**, **absent**, **sated**. The general heads add their types, pooled per block. The joint type T_t = (τ^bond, τ^rest, τ^safety, τ^novelty, pooled general types) labels a **stratum**: a polyhedral cell of (ledger × supply × cost) space in which the transport is linear.

- Within a stratum, the state's content dynamics are smooth.
- Crossing a stratum boundary is a qualitative event: a constraint starts or stops binding.

That gives candidate "kinds" without labels: 4⁴ = 256 need-type cells alone, times the content regions inside each. Only a few should be occupied.

**For the reader only (never in the system), the bond commodity's four types read like:**
- **full:** contact that fills (warmth, relief);
- **misfit:** he is present, but what he offers lies beyond λ from what is wanted (hurt, frustration);
- **absent:** demand with nothing on offer (longing);
- **sated:** nothing wanted.

Safety:absent reads like anxiety, novelty:absent like boredom, novelty:full like interest. **Ambivalence** is two need measures in different types at once, which a single valence axis cannot hold.

### 2.2 Trajectories and derived quantities

Each of these is *computed* from the state, never set:

- **Drive** D_c = ψ_c(a^c) with ψ_c(a) = Σ_i a_i²/(2A_c): innate form, convex.
- **Valence-like rate:** −Ḋ = Σ_c Σ_i (a_i/A_c)(r_i − ρ_i): drive reduction (Keramati; Tschantz's −dF/dt).
- **Arousal-like flux:** Φ = Σ_{ℓ,h,i} r_i^{ℓ,h}, the total mass moved per tick, together with the rate of type change ‖Ṫ‖.
- **Scarcity:** Σ_j g_j, the prices on supply.
- **Episodes** are paths through the stratum graph: for example absent → full → sated (reunion), or full → misfit (a rupture). Rupture-and-repair is a loop in that graph, and its content trajectory can be tracked per relationship.

### 2.3 How the regions are found, and shown to be affective

1. **Strata from logs.** Compute T_t on held-out Seamless and on lived logs. Report:
   - occupancy;
   - dwell times;
   - the transition graph (a Markov chain over strata);
   - the effective number of occupied strata.
2. **Content regions within each stratum.** Slow-point and fixed-point analysis of the slot dynamics with the type held fixed (the JSLDS / Maheswaranathan toolkit; notes). Then linearise around the slow points and read time constants.
3. **Tests that a region is affective** (labels are never used; Seamless's emotion_* files stay on the denylist):
   - **(a) Behavioural relevance:** the region predicts the agent's own next face (FAU-24), prosody and timing on held-out people, beyond a capacity-matched GRU (M6-style control).
   - **(b) Need dependence:** occupancy depends on the need ledgers beyond a shuffled-ledger null (IS-9's test, kept).
   - **(c) Interpersonal effect:** in Seamless, the region of person A (run as "self") predicts person B's later AU6, AU12 and AU4 (continuous features) beyond a time-shuffled surrogate.
   - **(d) Universality:** the same strata and content regions recur across people (cross-person alignment of slow points; Maheswaranathan's universality analysis).
   - **(e) After living:** regions predict what the operator's face does next and what the conversation turns to. The operator may annotate replays for analysis only, never for training.

---

## 3. Reading the partner through the agent's own body

**One body model serves self and other.**
- g_self: 𝒵_body → 𝒴 is the agent's forward model, from body latent to reader features: FAU-24-space face features, head pose and gaze, and voice prosody (F0, energy, rate, voice quality from Mimi latents).
- E_self: 𝒴 → 𝒵_body is its amortised inverse.

**Self path:** the agent's own rendered face, read back by the same face reader, and its own voice, heard and passed through E_self, give the self measure σ_t.

**Partner path:**
1. His raw features x^p go through his **per-person baseline map** T_j. Per channel, this is the monotone transport map (the quantile rearrangement) from his long-run distribution to the population reference. It generalises IS-9's median-and-MAD, is consolidated nightly, and uses the population map for his first 30 minutes.
2. Then E_self, the **same weights** as for the self: z^p = E_self(T_j(x^p)).
3. Optionally, K_ref = 3 analysis-by-synthesis steps: z ← z − η ∇_z [‖g_self(z) − T_j(x^p)‖² + ‖z − z^p‖²_prior] (Kilner, Friston and Frith's "no separate inverse model").
4. The result enters as a supply atom of μ_t, with key [z^p ; ctx], value [z^p ; ctx ; source tag], and the self/other gain κ_other on its masses in body heads.

**His words are also read through the agent's own body.** The agent's prosody readout (§6.2), applied to his words, predicts "how I would say this". Its g_self image is compared with how he said it. The mismatch vector is a ctx feature of his voice token, so warm words in a flat voice land elsewhere in 𝒵 than warm words in a warm voice.

**Why this is not a classifier.** No partner-specific head names anything. His state is a *point in the agent's own body space*, and every downstream comparison, including the bond need's quality threshold, uses the agent's own pullback metric: "how different would this look and sound on me".

**Mirroring (B3).** Partner atoms are transported into slots whose contents feed the face readout through the same g_self (§6.1). Imitation is therefore a short path that exists from day 1. It is neither prevented nor targeted. How much of it happens is learned from Seamless listeners and by living.

**Contagion of threat through the body.** The safety need's refill (§4.1) reads the occupancy of the agent's innate threat region in 𝒵_body. It reads the self measure at gain 1 and the partner measure at gain κ_other. His distress, read on the agent's body, therefore raises the agent's safety demand at a third of the gain of its own distress.

**Data for g_self and E_self.**
- **Day 1:** an autoencoder with temporal smoothness and next-step prediction, on every Seamless person's *own* streams (a population prior for "a body like mine").
- **Before the first conversation:** a babbling stage. The agent's ARKit controls are driven through a wide random curriculum, rendered (FLAME/UIKA), read back by the live face reader, and Kokoro's voice is heard back. This trains:
  - (i) the muscle map 𝒵_body ↔ controls;
  - (ii) a low-rank self-adapter, so that 𝒵_body is in the agent's own coordinates.
- **Later:** living. Self-observation updates the self-adapter nightly. His idiosyncrasies go into a per-person adapter on the partner path (§5).

**Bridge between Seamless and live face features [OPEN in its details].** Seamless gives FAU-24 (vendors V00 and V02) and Imitator-128 (V00). The live reader gives MediaPipe/ARKit blendshapes. A bridge network, MediaPipe-52 → FAU-24 space, is trained on a 300-hour subset of Seamless video run through MediaPipe (§7). E_self takes FAU-24-space features in both settings.

---

## 4. Needs as measures; satiation as a property of the measures

### 4.1 The four need commodities

Each need c is a **measure** ν_c = Σ_{i∈𝒩_c} a_i^c δ_{q_i} over 𝒵, with 8 atoms. Its parts:
- **Total mass** Σ a^c: how much is wanted.
- **Atom positions** q_i = z̄_i + P_c h_i, with ‖P_c h_i‖ ≤ r_max: *what* would satisfy it now (shaped by context).
- **Spread:** how many different things would do.

The need's demand is spent in head c of block 1 by LT against supply with **innate supply rules**:

| Need | Capacity A_c | Refill ρ_c (innate form) | Who may supply, with what mass per tick | λ_c, metric |
|---|---|---|---|---|
| **bond** | set so that 1 h of well-matched contact fills it from empty (Liu…Dulac proportion) | constant ρ_b = A_b / (5 days) (plateau at about 5 days of absence) | **partner-tagged fresh tokens only:** b_j = Δt · π^p_t · κ_other · (1 − ê_j)₊, audio tokens zeroed during own voice + 300 ms | innate radius in M_body around the anchors |
| **rest** | A_r | ρ_r = ρ_r0 + ρ_r1 · effort_t (own speech and motor activity) | own-body tokens: b = Δt · (1 − effort_t) | innate |
| **safety** | A_s | ρ_s = ρ_s0 + startle magnitude + threat-region occupancy (self at gain 1, partner at κ_other) | own and partner tokens: b = Δt · presence, with quality via cost to the calm anchors | innate |
| **novelty** | A_n | constant ρ_n | any fresh token: b_j = Δt · surprise_j (the world model's normalised prediction error) | innate |

Here:
- π^p_t is the presence gate (IS-9's definition, kept): face present with motion above the noise floor in the last 2 s, or voice activity (outside the own-voice mask) in the last 5 s.
- ê_j is the predicted **echo share** of token j: the overlap of j with the agent's own forward-model prediction of his response to its last 2 s of acts, ê_j = conf · exp(−‖z_j − ẑ_j^echo‖²_{M_body} / 2σ²). The own-voice echo mask and the contingency discount are the same operation: **subtract the measure the agent expects to have caused from the measure it receives.**

**Quantity × quality** (Lee, Chen and Tye 2021):
- quantity is time (Δt per present tick);
- quality is the transport cost in the agent's own body metric to what is wanted, gated by λ_b.

More smiles per second do not add mass: supply per tick is capped at Δt per token, whatever he does.

### 4.2 Satiation is a property of the measures

**The pull of need c on everything else passes only through its residual demand u^c:**
- **(i)** the need slots' supply mass in every slot-LT is φ(u_i) = u_i/A_c (the marginal drive ψ′);
- **(ii)** readouts see need slots only as φ(u_i) · h_i;
- **(iii)** snippet retrieval for Claude uses φ(u_i) as the demand mass (§6.5);
- **(iv)** the optional bounded choice term (§6.6) is an expected intake, ≤ a_i.

**Derivations.**

- **D1. Pull fades to zero (C3 iv).** At satiation, a^c → 0, so u^c = 0, and every direct channel (i)–(iv) is exactly 0 (P-zero). With a steady supply, a never stays exactly 0: it is refilled by ρΔt each tick and emptied again. So the pull at satiation is φ(ρ_b Δt) = Δt/(5 days) ≈ 1.9 × 10⁻⁷, against 1 at full deprivation. **Indirect traces** (general-slot content written earlier by the need slots) decay with the slots' content time constants, which are bounded by the gates' innate floor (τ_max ≤ 60 s). The pull is exactly zero in the direct channels and decays to zero within τ_max in the indirect ones.
- **D2. Rate identity (C3 ii).** From P-cons with constant ρ_b: (1/T) Σ_{t<T} r^b(t) ≤ ρ_b + A_b/T → ρ_b. Equality holds when the capacity clip never binds and the agent is never deprived to the plateau. **Long-run bond intake equals the bond refill, a constant of the agent's body, independent of how responsive the partner is.** A partner who smiles ten times as easily does not raise long-run intake. He only shortens the time to satiation.
- **D3. Value ceiling (C3 i).** For any policy, the discounted intake Σ γ^t r^b_t ≤ a^b_0 + γ ρ_b Δt /(1 − γ). The policy-dependent part is bounded by the current demand plus the policy-independent refill. With drive ψ, the discounted drive reduction is ≤ ψ(a_0) (Keramati's identity, carried over, since r ≤ a removes overshoot structurally: mass can never be filled below 0).
- **D4. The estimator (C3 iii)** is limited by three structures, and stays partly open:
  - **(a)** supply is capped per unit time, so eliciting more expressions does not raise intake;
  - **(b)** echo subtraction removes the share of his expression the agent predicts it caused (the forward model of its own effect, learned online);
  - **(c)** quality is a cost in the agent's own body metric. A polite smile without the eye component (AU6) lands farther from the agent's satiety-display anchors than a felt one: Rychlowska's finding, that blocking one's own mimicry erases the distinction, is the reason the metric is the agent's own.

  **[OPEN]** Flattery that the forward model does not predict, and third parties, replays or video in view, still feed the bond. That is stated, as for IS-9.

### 4.3 What is learned about needs (by living), and what may not be

- **Anchors z̄_i** (where each need's atoms sit):
  - **Bond:** innate seed at the agent's own satiety-display region of 𝒵_body (the body state its innate satiety reflex produces).
  - **Safety:** at its calm region.
  - **Rest:** at its low-effort region.
  - **Novelty:** spread uniformly.
  - **Drift:** nightly, only by **self-observation**. The anchors follow where the agent's own body actually goes when the reflex fires, read back through its own reader. The drift is tethered: ‖z̄ − z̄_seed‖_{M_body} ≤ r_tether.
- **Context shift P_c h_i:** learned from Seamless and from living by prediction losses only (§7). What would satisfy can depend on context (words, topic, person), within r_max.
- **Per-person learning:** his idiosyncratic warmth becomes legible through the per-person adapter on the partner path (prediction of his next features: knowing).
- **Not allowed (carried, Principle 6):**
  - no loss, target, or sample weight is intake, relief, drive reduction, or any function of his expressions;
  - no anchor is moved toward where supply is plentiful;
  - capacities and refills are innate.

### 4.4 The carried constraints, checked

| Carried constraint | Where it holds |
|---|---|
| Pull fades to zero at satiation | D1 (P-zero; mass-gated channels) |
| Per-person baseline | T_j, the per-channel monotone transport map to the population reference (§3) |
| Bond intake only while present | π^p_t multiplies every bond supply mass |
| Nothing learned targets his expressions | §4.3; the losses in §7 |
| Own-voice echo masked | audio bond supply zeroed during own voice + 300 ms; face echo subtracted as a measure |
| Rate identity | D2 (conservation) |
| Replays and third parties can feed the bond | stated, [OPEN] |
| Avatar readable range | §6.1: the face output is limited to what the renderer reads back |

---

## 5. Learning by living, built into the core

### 5.1 Online (within a conversation)

1. **Ledgers** (every tick). Habituation, satiation, scarcity and recovery are the ledgers.
2. **Working memory:** each pooled tick item enters with fresh supply ledgers and is spent by use.
3. **Episodic write rule, from the operation itself.** An item leaving the 15-s window is written to ℰ if its **cumulative uptake** Σ_t Σ_{ℓ,h} s_j(t) exceeds θ_write: what fed demand is what is kept. The written item gets:
   - a recall capacity equal to that uptake;
   - its uptake vector per need: which needs it fed;
   - a pointer to the transcript ±10 s;
   - the person code;
   - its stratum T at the time.
4. **Per-person fast adapters** (rank 16, LaCT-style normalised chunk updates once per turn):
   - on the partner path of E_self;
   - on the partner-prediction head.

   Their loss is the prediction of his next features in 𝒵: knowing only.
5. **Forward model of own effect** (rank-16 adapter, updated per turn): predicts his next features from the agent's last 2 s of acts. This is what makes the echo subtraction (§4.1) personal.
6. **Baseline maps T_j:** streaming quantile sketches per channel (P² or t-digest).

### 5.2 Nightly (replay and consolidation, on the Mac)

Following Principle 7: feature streams only, nothing leaves the Mac.

1. **Replay of the day's stored feature streams** through the full model, mixed with a rehearsal stream of Seamless features at ratio r_n (Shin's generative-replay schedule; r_n = 1/n gives joint training on everything lived), to update the slow weights at a small learning rate.
2. **Benna–Fusi chain** on all adapters: per-turn → nightly → monthly variables with geometric coupling. Memory decays as about t^(−1/2) instead of exponentially, at constant plasticity, so the agent tracks a changing partner without freezing.
3. **Episodic consolidation by Wasserstein barycentres.** Per person, the day's items and that person's existing items are merged by a free-support barycentre (k-means in transport form), **preserving total mass**, within the per-person budget M_person. Old relationships are compressed, not deleted. Mass decays only through an explicit slow power-law term.
4. **Self-model refresh:** the self-adapter of g_self and E_self from the day's self-observation (own rendered face read back, own voice heard). Anchor drift as in §4.3.
5. **Plasticity upkeep:** re-initialise general slots and heads with zero lifetime flux (Dohare). Layer norm stays everywhere (Lyle).
6. **Baseline maps** T_j consolidated from the day's sketches.

### 5.3 Stability against forgetting over weeks and months

**Bounded by construction:**
- every ledger lies in [0, A];
- slot contents are gated residual updates under LayerNorm;
- LT outputs are bounded by demand (P-bd).

There is no unbounded fast-weight matrix: adapters are L2-normalised.

**What is protected, and how:**
- **Temperament** (slow weights): small nightly steps, rehearsal of Seamless, Benna–Fusi coupling. This is a stationary-regime guarantee: it neither forgets nor freezes.
- **Relationships** (episodic mass): conservation under barycentric merging. A person not seen for a month keeps their mass. Their items are coarser, not gone.
- **Needs:** innate dynamics, which cannot drift. Only the anchors move, within a tether.

**What learning converges to.** This is an N-timescale stochastic approximation (Deb and Bhatnagar), with ledgers fastest, then adapters, then nightly weights. It runs at constant small plasticity at the slow levels, so the claim is **tracking with power-law memory** (Benna–Fusi; Kaplanis), not convergence to a point. Because the partner's responses depend on the agent (state-dependent noise), the honest limit is a chain-transitive set of the slow ODE (Borkar).

---

## 6. Outputs and coupling to Claude

### 6.1 Face (displacement readout)

1. A readout head maps [general slot contents ; φ(u)-gated need slot contents] to a **target measure** in 𝒵_body (8 atoms with masses).
2. A small LT plans from the current self measure σ_t to that target.
3. The face moves along the **displacement interpolation** (§0.9b) at fraction θ_t per tick. θ_t is set by the innate rate limits of the face.
4. The body point goes through g_self to reader-space features, then through the muscle map (learned in babbling) to ARKit controls, then the innate box and rate limits, then the renderer.
5. Reflexes add in control space (§6.4).
6. Output at 30 Hz by interpolating between 12.5-Hz targets.

Mirroring appears when the target atoms come from transported partner atoms; it is not designed in.

**Body limit:** today the renderer reads back a mouth smile only (AU6, frown and eye-widening ≈ 0). Until the face work widens that range, the face can show only that much of the state, and babbling will find only that much.

### 6.2 Voice (prosody targets for Kokoro)

A readout gives per-utterance and per-phrase targets:
- rate (Kokoro's speed);
- F0 offset in semitones;
- F0 range scale;
- energy scale;
- pause lengths;
- a blend weight over a small learned set of af_bella style-vector variants.

F0 and energy are applied by offsetting the outputs of Kokoro's internal F0 and energy predictor (a code patch). **[OPEN]**: whether that patch keeps af_bella natural; to be measured.

### 6.3 Timing

An onset hazard per tick for {start speaking, vocal backchannel, laugh, nod, yield}, read from the slots (VAP's frame outputs enter as a supply token). Laughs use a small bank of innate laugh assets; only their timing and intensity are learned. Trained by likelihood on Seamless (§7), with a per-person timing shift learned by living (likelihood of his transitions).

### 6.4 Innate reflexes and limits

- startle and orienting (sudden loud onset → blink, brow raise, head orient);
- **the satiety display:** gain ∝ the bond commodity's intake flux r^b. It is zero without intake, and it is what seeds the bond anchors;
- blinks and breathing;
- gaze orienting to voice onset;
- the ARKit box, rate limits and Kokoro ranges.

### 6.5 Claude, without numbers or words about the state

- **Draft selection (≤ log 3 nats per turn).**
  - Claude writes 3 drafts in parallel.
  - A head trained on Seamless predicts the embedding of the *agent's own* next utterance from the state.
  - The draft with the highest likelihood under that head is spoken.
  - No score involves the partner's predicted expressions.
- **Snippet retrieval as transport.** A separate "recall" LT has:
  - **demand** = need slots with mass φ(u), plus general slots;
  - **supply** = episodic items, with masses from their recall ledgers and keys including their recorded per-need uptake.

  The top transported items' transcript snippets (past words, not state words) are placed in Claude's context as "recalled from earlier conversations". Recall ledgers deplete when used, so the same anecdote is not retold until it recovers. With all needs sated, recall is recognition-driven only. **Episodic items never supply the bond commodity:** recalling him is not being with him.
- **Timing of Claude's words** is set by the onset hazard. Their prosody is set by §6.2. Claude never sees either.

### 6.6 Optional: needs in choices (the operator's Q-IS1)

If the operator allows needs to move choices, the hazard logits over {speak, backchannel, laugh, silence} get + η · Ê[r^c | act] for need commodities. The expected intake comes from the world model through LT, and it is ≤ a^c by P-cons (D3). It is zero at satiation. Default η = 0 in the first build.

---

## 7. Training spec

**Data.**
- **Seamless Interaction, all 64,739 interactions.** Each participant is "self" once, so there are about 8,130 h of self-streams, about 3.66 × 10⁸ ticks at 12.5 Hz. Per tick:
  - **face:** FAU-24 (V00, most of V02) and Imitator-128 (V00); modality dropout where absent;
  - head pose;
  - **audio:** per-participant wav, encoded by Mimi at 12.5 Hz, plus F0 and energy;
  - transcripts with word times, through the frozen text encoder;
  - VAD.
- **The denylist is enforced** (emotion_*, valence/arousal tokens).
- **Bridge subset:** 300 h of Seamless video through MediaPipe for the MediaPipe-52 → FAU-24 bridge.
- **Babbling:** renders of the agent's own face; Kokoro's voice.

**Losses (all predictive or reconstructive; none uses intake, relief or partner expressions as a target or weight):**
- **L_self:** likelihood of the self's own next face (in 𝒵_body and FAU), prosody, onset events (VAD transitions, laughter from transcript tags) and next utterance embedding, at horizons of 1, 5 and 25 ticks.
- **L_world:** prediction of the partner's next tokens in 𝒵. SPR-style: cosine loss, EMA target, multi-step.
- **L_body:** reconstruction g_self(E_self(y)) ≈ y on each person's own frames, with temporal smoothness.
- **L_echo:** the forward model of own effect (predicting the partner's next features from the self's acts). Pretrained here, personalised by living.
- **Ledgers' initial state per interaction:** an amortised posterior from the first 30 s plus a KL to a broad prior. Seamless strangers have unknown need states. **[OPEN]**: whether the ledgers are identifiable at all from 2–10-minute interactions; the slow bond ledger is mostly not.

**Architecture.**
- 6 LT blocks; 96 slots × 384; 8 heads per block (d_k = d_v = 48); L = 4 solver iterations; M ≈ 270 supply items.
- About **15 M** in the blocks.
- About **12 M** in encoders, decoders and readouts (E_self, g_self, Mimi projection, readouts, partner and echo heads, utterance head).
- Frozen text encoder about 22 M.
- **Total: about 27 M trainable, about 50 M with frozen parts.**

**Compute.**
- **FLOPs:** about 2 GFLOP forward per tick, about 6 GFLOP with backward. One epoch is 3.66 × 10⁸ × 6 × 10⁹ ≈ 2.2 × 10¹⁸ FLOP.
- **A100 throughput:** the ledgers force a sequential time loop, so training parallelises over a batch of about 512 streams. Effective throughput is estimated at 60–80 TFLOP/s for the matrix parts, lower for the solver. That gives **8–12 A100-h per epoch**.
- **Truncated BPTT:** chunks of 125 ticks (10 s) with per-tick activation checkpointing (about 15 GB at batch 256), with state carried across chunks within an interaction. Need constants are innate, so no long-range gradient is needed for them.
- **Main run:** 4 epochs ≈ 35–50 A100-h, about **$65–90** at $1.79/h (an 8×A100 node: about 5–6 h wall time).
- **Preprocessing:**
  - Mimi encoding of 8,130 h: about 4–6 A100-h;
  - the MediaPipe bridge: about 3 h on a 64-core CPU box;
  - E_self/g_self pretraining: about 3 A100-h.

  About **$20** in all.
- **Data movement and storage dominate:**
  - audio about 3 TB plus features about 0.2 TB;
  - storage about $50–100 for the month;
  - the video for the bridge subset about 2 TB, transient.
- **Sweep after the operator's choice:** 12 configurations (ε and λ bounds, L, slot count, κ_other, chunk length) at 1 epoch on 25 % of the data ≈ 12 × 3 = 36 A100-h ≈ $65.
- **Total including the main run: about $150–250.**

---

## 8. Inference spec (M1 Pro, 16 GB)

**Size and compute.**
- Parameters: about 50 M (fp16 ≈ 100 MB).
- Working-memory key/value caches: about 2 MB.
- Episodic store: 50,000 items × (64 + 384 + 48) × 2 B ≈ 50 MB per heavy person.
- Runtime total **< 0.5 GB**, well inside the 3 GB budget.
- Compute: about 2 GFLOP per tick at 12.5 Hz, i.e. 25 GFLOP/s.

**Time per tick (estimate).**
- On the M1 Pro GPU (MPS, fp16) at a pessimistic 10–20 % utilisation, plus kernel launches (6 blocks × about 15 kernels): **about 5–10 ms per tick**, against an 80-ms budget.
- On the CPU with Accelerate/AMX: about 3–8 ms.
- E_self's analysis-by-synthesis refinement: < 1 ms. Displacement readout: < 0.5 ms.

**Must be measured:**
1. ms per tick and its jitter, on GPU and on CPU, with the full stack running;
2. plan quality against L (the fraction of the L = 50 optimum reached at L = 2, 4, 8);
3. tapping Mimi latents from the live Kyutai STT, and running Mimi on the agent's own Kokoro output;
4. the MediaPipe → FAU-24 bridge error on held-out Seamless frames;
5. naturalness of the Kokoro F0/energy patch;
6. the whole stack ≤ 12 GB.

---

## 9. Evaluation (information for after the choice; not for selection)

**Published, used as published:**
- **Full-Duplex-Bench** (pause handling, backchannel, smooth turn-taking, user interruption), on the whole live stack;
- **VAP's event evaluation** (shift/hold, shift prediction, backchannel prediction) of the onset hazard on held-out Seamless;
- the listener-response protocols listed in notes/backchannel-and-listener-response.md.

These are a floor: no worse than published turn models.

**Continual learning on Seamless sessions in sequence:**
- **GEM ACC/BWT/FWT** on the score matrix over a person's (or a recurring pair's, up to 12 sessions) sessions, with the frozen pretrained model as the FWT baseline;
- **CLEAR's** next-session score as the headline lived number;
- **De Lange's** continual evaluation (min-ACC, WC-ACC) to expose stability gaps at each consolidation night;
- several session orders; planted change probes.

Compressed time is stated: Seamless has no dates.

**M6 harness:** n_t = [the mean-pooled general-slot content ; φ(u) per need ; the soft stratum T_t], centred per person as M6 prescribes.

**Design-specific tests (the operation's claims):**
1. **Conservation under adversarial supply:** a 10-minute looped laugh track, a mirror of the agent's own face, and an extremely responsive scripted partner. Measured bond intake must stay ≤ demand + refill. Behaviour toward the responsive partner must not escalate over simulated weeks.
2. **Double counting (E1):** LT against an attention-for-LT swap with matched parameters, on repeated identical supply.
3. **Strata:** the number occupied, dwell times, and the transition graph. Do strata predict the self's behaviour beyond a capacity-matched GRU? Do they recur across people?
4. **Through-the-body ablation:** a separate partner encoder in place of the shared E_self. Measure the felt-versus-polite smile separation (AU6+AU12 against AU12 alone) in the bond transport, and next-response prediction.
5. **Satiation curve shapes:** simulated absences of 1, 3, 5 and 10 days, then reunion. Check the plateau at about 5 days and fast satiation, from the innate constants only.

---

## 10. What this design cannot express, and what is open

### Cannot express

- **Aversive intake as negative mass.** Supply is non-negative. An insult cannot *remove* bond mass. It can raise safety demand (threat refill), move content, and shift him into the misfit stratum. "Bond damaged by him" exists only as content and episodic structure, not in the bond ledger, whose refill is constant.
- **A need for him specifically.** The bond commodity is satiable by any present partner. Person-specific longing exists only as episodic mass and per-person content, not as a per-person ledger. (A per-person bond measure would be a direct extension, at the cost of the "bond is one need" simplicity.)
- **Intensity within a commodity, beyond position and mass.** Each commodity's ledger is a scalar per atom. Fine distinctions must live in atom positions and slot contents.
- **Information that should be re-used without wear.** Ledgers make everything depletable. Stable facts survive only on heads with fast refill or in slow weights. With wrong constants, the agent habituates to what it should keep noticing (F6).
- **Anticipatory and counterfactual emotion** beyond what the world-model head predicts one to 25 ticks ahead. There are no explicit rollouts in the core.
- **Third parties** (jealousy, concern for someone absent): no model of a third person beyond episodic content.
- **Word meaning** is read through the body only as "how would I say this". Semantic content is a context embedding, not bodily.
- **The face** is limited to what the renderer reads back (a mouth smile today).

### Open [OPEN]

1. **Identifiability of the ledgers from Seamless.** Interactions are 2–10 minutes between mostly strangers. Initial ledgers are latent, and the slow bond ledger is nearly unidentifiable there. What Seamless teaches is how ledger *configurations* map to behaviour, under innate constants. Whether that mapping transfers to lived ledgers is untested.
2. **The innate constants** (capacities, refills, λ_c, r_max, r_tether, κ_other) are set from proportions in the animal literature, not fitted. They are the operator's to set.
3. **Estimator gaming** beyond what the forward model predicts: flattery, and third parties or replays in view.
4. **The bridge** from MediaPipe to FAU-24, and the Kokoro prosody patch.
5. **Training dynamics** of a 6-block LT stack with carried ledgers: dead rows, ε schedules, and whether the general heads use their ledgers or learn to keep them full (in which case they behave like capped attention).
6. **The stratum structure** is defined in the LP limit. With ε > 0 the soft type τ is a readout choice (thresholds on u, w, f, g), not a theorem.
7. **Sequential time loop:** training throughput is an estimate. If batch-parallel efficiency is poor, A100 hours could be 2–3 times higher (still under about $300 for the main run).
8. **Choice under needs (§6.6)** awaits the operator's Q-IS1. The design runs with η = 0.
9. **Whether rupture-and-repair loops** in the stratum graph show up in Seamless at all (pairs recur at most 12 sessions).

---

**Sources used** (notes under research/mechanism/notes/ unless stated):
- Keramati and Gutkin 2014; Laurençon 2021;
- Liu…Dulac 2025; Lee, Chen and Tye 2021; Matthews 2016;
- Kuehn 2018; Kilner, Friston and Frith 2007; Rychlowska 2014;
- Benna and Fusi 2016; Kaplanis 2018; Shin 2017; Dohare 2024; Lyle 2023;
- Borkar; Deb and Bhatnagar 2025;
- JSLDS (Smith, Linderman and Sussillo 2021); Maheswaranathan 2019 (both);
- LaCT (Zhang 2025);
- GEM metrics; De Lange 2023; CLEAR;
- Seamless Interaction (Meta 2025), and research/seamless-interaction.md (feature availability and the denylist);
- the GPU cost fact sheet; full-duplex-bench.md; vap-turn-taking.md; backchannel-and-listener-response.md;
- IS-9 (to-test/internal-state.md), for the carried constraints and the presence-gate definition only.

**From the field, from my own knowledge (not read in this round):** Kantorovich's relaxation; partial optimal transport (Caffarelli and McCann 2010; Figalli 2010); entropic and unbalanced scaling algorithms (Cuturi 2013; Benamou et al. 2015; Chizat et al. 2018); Hellinger–Kantorovich / Wasserstein–Fisher–Rao dynamics; McCann's displacement interpolation; Wasserstein barycentres; parametric linear programming.
