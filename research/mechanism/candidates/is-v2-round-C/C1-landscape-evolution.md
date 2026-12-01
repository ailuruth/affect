# IS-v2 round C, candidate C1: the Watershed (a state whose terrain is carved by the flows that cross it)

> **Edit 2026-12-01 (operator decision; round-E pre-§7 fix):** s_ans now means the fraction of his identified answers that count (as the switch table already said); the intake equation is converted to match, and echoes never count. Behaviour as the table describes is unchanged.

Designer: C1 (new primitive; field: geomorphology and hydrology). Written 2026-12-01.
Binding sources read: round-C/00-brief.md; problem-internal-state-v2.md; problem-internal-state.md; brief.md Principles; constraints.md; round-A/00-designer-brief.md (ten items, Addendum 2); round-A/00-primitive-addendum.md; round-B/00-brief.md §3 item 3; report.md Report 24 §7. Material: notes/sweep-2026-12/SYNTHESIS.md (ingredients 4, 13, 15, 19, 20, 21, 22 used); notes on Seamless, GPU cost, GEM, the stability gap, Full-Duplex-Bench, VAP, Benna–Fusi, Liu–Dulac, Kuppens, Fredrickson (each read before being relied on). Geomorphology facts are cited from memory and marked [mem].

---

## 0. The operation: Incise

### 0.1 What the field offers

A landscape is a memory written by what flows over it. Water falls as rain, runs downhill, gathers into streams, and carves the ground in proportion to **how much water has gathered upstream** and how steep the ground is (the stream-power law, E = K A^m S^n, Howard 1994; Whipple and Tucker 1999 [mem]). Three things make it useful as an operation, beyond poetry:

1. **Accumulation is non-local and is set by the terrain.** The discharge at a point is the sum of all rain that falls anywhere upstream of it. "Upstream" is defined by the current terrain, not by a fixed graph or by a similarity score.
2. **Carving feeds back on accumulation.** A route that gathers more water cuts deeper, so it gathers still more. From uniform rain on a nearly flat plane this produces a branching channel network and a partition of the surface into drainage basins: a tree, grown with no clustering objective (optimal channel networks, Rodríguez-Iturbe and Rinaldo [mem]).
3. **The terrain keeps a layered, size-gated record.** Erosion acts only above a threshold of shear (small flows change nothing). Where flow slows, sediment drops and is stored in layers; a later strong flow cuts down through the layers and puts the old material back into the water (stratigraphy and exhumation). A change of base level at an outlet travels upstream as a knickpoint at a speed set by the discharge (Whipple and Tucker 1999 [mem]). A growing channel can cut through a divide and steal another basin's whole upstream network (stream capture; Willett et al. 2014 [mem]).

The operation below keeps exactly these: terrain-defined accumulation, flux-weighted carving with a threshold, transport-limited deposition into layers, and re-entrainment.

### 0.2 Inputs and outputs (shapes)

A fixed sparse graph of N nodes ("cells"), each with a learned key k_i ∈ ℝ^{d_k}, and k nearest neighbours by key, edge lengths ℓ_ij = ‖k_i − k_j‖. |E| = N·k edges.

| Input | Shape | Meaning |
|---|---|---|
| h | N | bedrock elevation (state) |
| s | N | loose sediment thickness (state) |
| L_s strata | N × L × (1 + d_c + τ) | per-node layer stack: thickness, content vector, tags (state) |
| r | N, ≥ 0 | rain falling on each node this step |
| V | N × d_c | content mass carried by that rain |
| e | N, ∈ (0, 1) | loss at each node (evaporation or infiltration) |
| θ = (K, m, n, θ_b, θ_s, ξ, U, κ, β, ε, s*) | scalars or N-vectors | erodibility, exponents, thresholds, transport length, uplift, creep, routing sharpness |

| Output | Shape | Meaning |
|---|---|---|
| Q | N | discharge: all rain from upstream, net of losses |
| C | N × d_c | content flux: the content of everything upstream |
| S | N | slope in the direction water leaves |
| Δh, Δs, new strata, R_out | N; N; layer pushes; N × d_c | the carved terrain; content re-entrained from the layers |

### 0.3 The equations

Let η = h + s (the surface; in §1 it also gets water and need terms).

**(I1) Routing (soft multiple-flow-direction; Freeman 1991, Quinn 1991 [mem]).**
w_ij = σ((η_i − η_j)/ε) · exp(β (η_i − η_j)/ℓ_ij), for j ∈ Nb(i)
P_ij = w_ij / (w_0 + Σ_{j′} w_ij′); the remainder P_i0 = w_0/(w_0 + Σ w) stays at i (a pit holds its water).
S_i = Σ_j P_ij (η_i − η_j)₊ / ℓ_ij.

**(I2) Accumulation (the non-local part).** With B = Pᵀ diag(1 − e),
Q = r + B Q  ⇒  Q = (I − B)⁻¹ r,  C = (I − B)⁻¹ V.
Because P is sub-stochastic by rows and e_i ≥ e_min > 0, ‖B‖₁ ≤ 1 − e_min, so the Neumann series converges geometrically: ‖Q − Q^{(l)}‖ ≤ (1 − e_min)^l ‖r‖ / e_min. When ε → 0 the routing graph is a DAG ordered by η and the solve is exact in one pass in topological order (Braun and Willett 2013's O(N) scheme [mem]).

**(I3) Stream power with threshold and cover (tools and cover, Sklar and Dietrich 2004 [mem]).**
Ω_i = K Q_i^m S_i^n
bedrock incision E_b,i = (Ω_i − θ_b)₊ · exp(−s_i / s*)
sediment entrainment E_s,i = min(s_i/Δτ, (Ω_i − θ_s)₊), with θ_s < θ_b.

**(I4) Transport-limited deposition (ξ–q model, Davy and Lague 2009 [mem]).** A fraction δ_i = 1 − exp(−ℓ̄ / (ξ Q_i)) of the sediment arriving at i drops there (slow water drops more). Sediment flux is a second accumulation on the same routing with an extra node loss:
Q_s = (I − Pᵀ diag((1 − e)(1 − δ)))⁻¹ (E_b + E_s),  deposition D_i = δ_i Q_s,i.
The deposited content is the local content concentration c_i = C_i / Q_i, tagged with time and source tracers (§1.2).

**(I5) Terrain update.**
h ← h + Δτ (U ⊙ (1 − h/h_cap) − E_b) − Δτ κ L_G h
s ← s + Δτ (D − E_s)
where L_G is the graph Laplacian (hillslope creep). Deposition pushes a layer onto node i's stack (or merges into the top layer if the contents agree, cos > 0.9, and the top layer is younger than T_merge). Entrainment removes thickness from the top down; the content of every removed layer is released into the flow:
R_out,i = Σ_{removed layers ℓ} (thickness removed)_ℓ · content_ℓ
and is added to V at the next step (exhumation: the flow carries the old material again).

**(I6) The transient form.** For the fast state, a linear-reservoir step uses the same routing:
W ← (1 − e) ⊙ [ (1 − α) ⊙ W + Pᵀ (α ⊙ W) ] + r,  α_i = 1 − exp(−Δt v₀ √S_i / ℓ̄)
(and the same for content mass M and tracers). Under constant rain its fixed point satisfies α ⊙ W* = Q: the transient converges to (I2). So Incise has a fast form (one sparse step per tick, with travel time) and a settled form (the solve), and the carving reads the settled form of the recent rain.

### 0.4 Cost

- Routing (I1): O(|E|) = O(Nk).
- Accumulation (I2): exact DAG pass O(N log N + Nk) on CPU (sort by η); on GPU a truncated Neumann series of L steps, O(L·Nk·(1 + d_c)). With e_min = 0.05, L = 64 gives a residual ≤ 4 % of ‖r‖/e_min.
- Carving (I3–I5): O(Nk) plus one more accumulation for Q_s; strata O(N L d_c).
- Memory: O(Nk) for the routing, O(N L d_c) for the strata.
- The transient step (I6): O(Nk(1 + d_c)) per tick, and only wet nodes matter, so in practice O(|wet|·k·d_c).

### 0.5 What it computes that attention or a recurrent update does not

1. **A terrain-defined transitive sum in one operation.** Rain falls at a, b and c, each upstream of the next, and all drain to o. Q_o = r_a + r_b + r_c (net of losses), and C_o is the mixture of their contents. Which points count as "upstream of o" is decided by the current state h, s, not by a query score or a fixed graph. One attention layer mixes what its query scores; reaching through a path of length L needs L layers or L recurrent steps. Here the path length can be hundreds of cells and the cost is one solve. The set of sources that reach o changes, discontinuously in the hard limit, when a divide moves.
2. **Self-organised hierarchical partition from a stream.** Carving at rate ∝ Q^m makes heavily used routes deeper, so they gather more: a positive feedback that, with uplift and creep as the counter-forces, grows a tree of channels and a nested partition into basins (Horton ordering [mem]). A linear-attention or delta-rule memory writes outer products, with no feedback through accumulated flux, so it does not channelise. A Hopfield memory writes basins *at* stored patterns; Incise writes **routes between** them, and the routes compete for the same rain.
3. **Memory by size, and by order.** Below θ_b nothing in the bedrock changes, however often it is repeated. Two histories with the same events in a different order give different terrains if a capture happened in between. Sediment stores the content of slow water in layers; recall is by **route and depth**: what the current flow is cutting into, newest layer first, and only a strong flow reaches old layers.
4. **Delayed propagation set by use.** Lower the base level at an outlet by Δb. The change climbs upstream as a knickpoint with celerity c(x) ≈ K A(x)^m (for n = 1) [mem], so it reaches a cell at distance x after t(x) = ∫ dx′ / (K A(x′)^m). Well-used regions feel the change in hours, rarely used ones in weeks. Every place has a memory length set by how much flows through it (compare SYNTHESIS 13's per-weight memory length, which here is a property of geometry, not a learned rate).
5. **Capture.** When a growing channel lowers a divide below the neighbouring basin's channel, a whole upstream network changes outlet at once: all the contents that used to arrive at outlet o₁ now arrive at o₂. In the soft form this is a fast, continuous reassignment; in the hard limit it is a discrete reorganisation.

### 0.6 How it trains

- **Fixed-terrain gradients.** Q and C are linear in r and V given P. Gradients by the adjoint: ḡ_r = (I − B)⁻ᵀ ḡ_Q, and ∂L/∂B_ji = (ḡ_r)_j Q_i on edges. That is one more accumulation, run uphill. Gradients reach η through P (I1) and S, and reach the keys through ℓ_ij and through rain placement.
- **Through carving.** Thresholds (·)₊ use softplus with sharpness annealed during training and the exact clip at inference (the exact clip matters only in §4, where it is used by construction). The carving parameters (K, m, n, θ, ξ, U, κ) are meta-learned by back-propagating through unrolled terrain evolution over whole sessions (truncated: gradients pass through the slow variables h, s and strata at each geomorphic step; the fast water is detached at chunk boundaries). Thresholds and the layer-merge rule are not smooth; for those two, evolution strategies (antithetic, 32 pairs) on the session loss are the estimator.
- **The terrain itself is not trained by gradient during living.** It is state, written by (I3–I5). Learning by living is the terrain's evolution.

### 0.7 Failure modes

- **One great river.** Positive feedback can capture everything into one channel (the state stops discriminating). Counter-forces: uplift U, creep κ, the threshold θ_b, the cover effect; a monitored drainage-density statistic; and nightly uplift tuned so that the number of active basins stays in a band.
- **Flat lands and pits.** With no slope, routing is undefined; with deep pits water never leaves. Pits are kept on purpose (they hold lakes, §4), and filled by the water itself (η includes W). Pure flats get an ε-tilt toward the nearest outlet (Planchon and Darboux 2002 [mem]).
- **Numerical.** A carving step larger than the Courant limit (Δτ K Q^m / ℓ < 1) oscillates; Δτ is set per step from max Q. Long paths make gradients vanish (losses e) or explode (no losses); e_min > 0 bounds both.
- **Non-differentiability at divides.** In the hard limit, basin membership jumps. ε > 0 in training keeps it soft; at inference ε is small but nonzero.
- **Out of distribution terrain.** Months of carving can produce relief the readouts never saw in training (§5.4, §10).

---

## 1. The state

### 1.1 Overview

The agent ("she") has **one landscape for her whole life**: N = 16,384 cells (bold setting N = 65,536), k = 12 neighbours, keys in ℝ^48, content vectors d_c = 32, strata L = 8 layers per cell. Everything she carries for longer than about half a second lives in this landscape. Encoders are frame-local (windows ≤ 0.5 s) and readouts are memoryless; **there is no recurrent hidden vector outside the terrain**. This is the single-memory rule: if the landscape does nothing, the design does nothing.

| Layer | Variables | Time scale | What it is |
|---|---|---|---|
| Rain | r_t, V_t, tracers | per tick (15 Hz) | what is arriving now: her body, his body read through hers, words, need inflows, re-entrained old content |
| Water | W (N), content mass M (N × 32), tracer mass T (N × 6) | seconds to minutes | the moment: where her state is wet, how fast it runs, what it carries |
| Lakes (needs) | need-water V_k per lake, spill levels, drowned valley networks R_k (sparse N) | minutes to days | needs as structure (§4) |
| Sediment | s (N), strata (N × 8 × 39) | minutes to weeks | episodes and moods: content dropped where flow slowed, layered by time |
| Bedrock | h (N) | days to months | temperament and relationships: the carved routes |
| Tectonics | h₀, U, K_i, θ_b,i (N each) | learned on Seamless; fixed while living (per-person plate as a switch, §7) | the innate-and-population relief and the forces that keep relief alive |

**Fast state:** W, M, T: 16,384 × 39 ≈ 0.64 M numbers. **Slow state:** h, s, strata (8 × (1 thickness + 32 content + 1 time + 4 tracer + 1 transcript-span pointer)), R_k, per-person layers: about 16,384 × 330 ≈ 5.4 M numbers. At the bold setting, × 4.

### 1.2 Rain: what falls where

Each tick has a few input tokens x_τ:
- her own body code z_self (her commanded face and voice, 64-d; §3.1);
- his body code read through her body, ẑ_his (§3);
- his voice prosody, also through her own voice model;
- an utterance embedding at each utterance end (his and hers; frozen 22M sentence encoder);
- the need inflow tokens (§4.5);
- re-entrained content R_out from the strata.

Each token places rain by a key-scored top-32 softmax (this placement is attention-like; the core is what happens after the rain lands):
r_i = Σ_τ a_τ · softmax_top32(⟨W_q x_τ, k_i⟩ / √48),  a_τ = softplus(w_a · x_τ),  V_i = Σ_τ (same weights) · W_v x_τ.
Each token also carries a one-hot **tracer** (hydrograph separation, end-member mixing [mem]): 1 her body, 2 his body, 3 his words, 4 her words, 5 recalled (from strata), 6 need inflow. Tracers are carried by (I6) exactly like content and never read by the routing. So at any cell the fraction of the water that is his, hers or recalled is exact bookkeeping, not an inference.

### 1.3 The surface and the per-tick dynamics

η_i = h_i + s_i + W_i − Σ_k min(R_{k,i}, c_k D_k)   (the last term is the need term of §4; zero when sated).

Per tick (Δt = 1/15 s):
1. Read sensors; encode tokens.
2. Compute his affiliative evidence and the need intake on the **dry structural surface h + s** (§4.4), before anything else moves.
3. Update need-water in each lake; compute deficits D_k.
4. Compute η; route (I1); one transient step (I6) for W, M, T with the new rain.
5. Evaporative concentration and precipitation (§2.3): where ‖M_i‖ > c_sat W_i, the excess precipitates into a stratum.
6. Every 1 s (a geomorphic step): settled discharge Q̄ of the last ~10 s of rain by (I2); sediment entrainment and deposition (I3–I5) with θ_s; bedrock incision only where Ω > θ_b (rare online).
7. Readouts (§6) from the wet set.

### 1.4 What is innate, what is learned, from which data

**Innate (forms and physical facts only):**
- the Incise law's form (I1–I6), tracer bookkeeping, the layer stack;
- the need lakes' form (§4): leak, spill, the exposure rule min(R, cD), the presence gate;
- her body's physical limits (actuator range and rate on the avatar; voice range in Kokoro's controls);
- reflexes: blink, startle to a loud onset, orienting to a face entering view, gaze aversion at prolonged mutual gaze beyond a physical comfort limit;
- the **innate affiliative motor patterns** of her own body (allowed as "newborn muscle patterns", K12): smile (AU12 with AU6), laugh (rhythmic voiced exhalation bursts with AU12/AU25), soft voice (low energy, lowered pitch slope), gaze to the face. They span a subspace A of her body space and are used only to measure affiliative intake (§4.4), never as output rules.

**Learned on Seamless (GPU, §7):** body generator G and its inverse E (her body); rain projector (W_q, W_v, w_a); keys k_i; the population relief h₀, uplift U, erodibility K_i and thresholds; the carving exponents and rates; reservoir speed v₀, losses e; readouts; event hazards; the draft-likelihood head; the initial drowned valley networks R_k⁰ (population).

**Learned by living (no gradient):** W, M, T (seconds); lakes (minutes–days); s and strata (minutes–weeks); h (days–months); per-person baselines (weeks); his echo kernel (weeks); optional elastic LoRA on readouts (nightly, §5.3).

---

## 2. Emotion as regions and trajectories of the landscape

No variable is named for an emotion. What the state has are hydrological facts.

### 2.1 Regions

- **Basins.** The hard-limit routing (ε → 0) on the dry surface h + s partitions the cells into drainage basins, nested by stream order (Horton [mem]): a tree. A moment is the vector of discharge over that tree. A region of affect is a basin (or a sub-basin): the set of states whose water ends in the same place.
- **Drainage density as granularity.** A relationship or a domain of life that has been lived a lot has more tributaries carved: finer sub-basins. The prediction: emotional granularity (how finely her states differ) grows with lived flow through a region. A new partner starts on population relief: coarse basins.
- **Lakes.** Needs (§4): standing water held in closed depressions.

### 2.2 Trajectories

- **Hydrographs.** A burst of rain (an event) produces a flood wave whose peak arrives downstream after a travel time and with attenuation, then recedes with a recession constant set by storage. The rise time, peak and recession are the time course of an episode. Emotional inertia (the lag-1 autoregression of momentary affect, Kuppens et al. 2010, notes/kuppens-2010-emotional-inertia.md) is, in this state, the recession constant of the basin the water is in: it differs by region and is changed by carving (deeper, smoother channels drain faster).
- **Baseflow.** Storage in sediment-filled flats and lakes keeps releasing water after the rain stops. That is mood: a state that persists without new input and is about the content stored where it flows.
- **Dilution (the undoing effect).** Fresh water from a different source entering a shared channel lowers the concentration of the content already there (c = M/W). Positive episodes after a negative one speed its recovery (Fredrickson et al. 2000, notes/fredrickson-2000-undoing-effect.md; K11: "positive input speeds the decay of negative states") because they dilute it downstream, not because a variable is reset.
- **Mixed states.** Two basins wet at once; their channels can join downstream, where their contents mix.
- **Being moved by him.** The tracer fraction T_his/W along the active channels.
- **Recollection.** A strong flow entrains old strata; tracer 5 rises; old content is in the water again (§5.1).

### 2.3 Brooding and its residues

A closed depression with no outlet holds water; water evaporates (loss e) but content does not. So in a closed basin the concentration c = M/W **rises** while it is not flushed: the same content becomes more intense as it stands. Past saturation (‖M_i‖ > c_sat W_i), the excess precipitates into a stratum (an evaporite layer): a lasting residue of what she kept turning over. A flood that overtops the spill point flushes it. Stated as equations:
M_i ← M_i − p_i, p_i = (1 − c_sat W_i / ‖M_i‖)₊ M_i, pushed as a layer with tracer and time.
The prediction: content that is neither expressed (no outflow through readout-rich channels) nor flushed (no new rain) intensifies, then leaves a lasting deposit that later strong flows can re-entrain.

### 2.4 How regions are found and shown to be affective (evaluation only; nothing here trains the model)

1. Compute the basin tree nightly; track each basin's identity across nights by overlap (Jaccard ≥ 0.5).
2. **Sufficiency.** Basin occupancy and hydrograph features predict her next 2–10 s of face, voice and turn behaviour, and his response, beyond the encoders' 0.5 s windows (SYNTHESIS 20's RHG probe: raw history should add nothing once the landscape is known).
3. **Body signature.** Each basin has a distinct average signature in her FAUs (24-d released per frame) and prosody, which an outside reader can name; we do not.
4. **Steering.** Inject rain at a basin's head on held-out Seamless sequences; her predicted face and voice move consistently in that basin's signature direction; inject at the divide and the effect splits.
5. **Outside probes, evaluation only.** Seamless's released per-frame arousal/valence (classifier-derived; never used in training) and human annotations as probes of basins and hydrograph features.
6. **Need dependence.** Lower a lake's level in simulation; occupancy shifts toward the exposed valleys (motivational salience as a change of routing).

---

## 3. Reading him through her own body

### 3.1 Her body

A generator G: z ∈ ℝ^64 → (face 137-d Imitator code + 24-d FAU + prosody 8-d: F0, F0 slope, energy, rate, voicing, spectral tilt, laugh-burst envelope, breath) and an amortised inverse E. Trained on every Seamless person in **human reader space** (§7). Her body at runtime is the same generator; the avatar is driven from G's output through a retarget map and masked to its readable range (today a mouth smile). The mask never feeds back into training.

### 3.2 His signals enter as rain in her body's coordinates

ẑ_his = E(his face features, his prosody). Then ẑ_his falls on **her** landscape through **the same rain projector** her own z_self uses; only the tracer differs. His smile lands where her own smile lands and flows down her channels, carrying content into her basins: contagion and mirroring can emerge, and are not prevented (Principle 3, D171). Reading him is therefore not a label but three facts of her own landscape:
1. **Where his rain goes in her:** which of her basins his water reaches, how fast, with which content, and how it mixes with hers (tracer fractions along each channel).
2. **The flood he causes:** the hydrograph his input produces in her, compared with the one her own equivalent act produces (same projector, so the comparison is exact).
3. **Simulation at his slot (SYNTHESIS 21).** The same readouts applied to the his-tracer part of the water (W_his = T_his ⊙ W, with its content) give her body's reply to his water alone; G at his slot predicts his next 0.5–2 s. That is a **knowing** loss only (L25): it shapes reading; nothing she outputs is scored by it.

### 3.3 Optional: inverse hydrology

"Where would rain have to fall in my landscape for my outlets to do what his face is doing?" is a source-identification problem: r̂ = argmin_{r ≥ 0} ‖Readout(Q(r)) − ẑ_his‖² + λ‖r‖₁. It reads him as a pattern of her own inputs. It costs one adjoint solve per iteration; amortised by a small net. Marked optional (open 4).

### 3.4 Per-person baseline

For each partner j, a streaming median and MAD of each component of Π_A ẑ_his and of his voice features, with a time constant of three weeks (P² quantile estimator, two numbers per component). Everything in §4.4 is read relative to it.

---

## 4. Needs as structure: lakes, drowned valleys and spill

### 4.1 Form

There are five innate needs, as body variables to regulate (Principle 2 allows these): rest, stimulation, comfort, being heard, bond. Each need n owns a footprint on the landscape, and inside it a set of **closed depressions (lakes)** found on the dry surface h + s by priority-flood (Barnes et al. 2014 [mem]) nightly. So a need is not a scalar: it is a set of lakes with spill levels set by topography, each lake with its own catchment of inflow and its own **drowned valley network** R_k ∈ ℝ^N_{≥0} (sparse), and its estuarine sediment (what relieved it). The bond need, for example, may hold separate lakes fed by his laughter, by his gaze and by warm words, because those land in different places and drain into different depressions; "missing his laugh, not his gaze" is one lake low and the others full.

Each lake k holds **need-water** V_k ∈ [0, V_spill,k] (distinct from the state water W; state water never feeds a need):
dV_k/dt = min(I_k, (V_spill,k − V_k)/Δt) − λ_k V_k − λ_k⁰
with the surplus I_k − (stored part) spilling: it continues downstream as ordinary state water (she still perceives the warmth; it is not relief).
Deficit with dead zone δ_k: D_k = (ℓ*_k − ℓ_k − δ_k)₊, where ℓ_k is the lake level (V_k over the depression's hypsometry).

### 4.2 Satiation as a property of the structure: the drowned valley

A drowned valley (a ria) is a valley cut when the sea was low and flooded when the sea rose: under high water, its relief is under a flat surface. Here:
- the need's routes are stored as valley depths R_k (carved by what preceded relief, §4.6);
- a deficit is a fall of the lake's water, which **exposes** the valley only down to the fall: the surface gets −min(R_{k,i}, c_k D_k) at every cell i.

**Proposition 1 (exact zero pull).** If D_k = 0, lake k contributes exactly 0 to η at every cell, so routing, flow, readouts and outputs are identical to the same landscape without that need.
*Proof.* min(R, 0) = 0 for R ≥ 0; η is the only route by which needs act on the state (the readouts read the flow, never V_k or D_k directly; the draft scorer reads the state). ∎

**Proposition 2 (bounded pull).** |∂η_i| ≤ min(R_max, c_k D_k,max): the pull is bounded by the deficit and by the carved depth.

**Proposition 3 (rate identity).** Over [0, T], ∫ stored intake = ∫ leak + V_k(T) − V_k(0) ≤ ∫ leak + V_spill. In the long run relieving intake equals the leak; anything beyond satiety spills and relieves nothing.

### 4.3 The other needs (innate intake forms, open in detail)

- rest: intake while total rain and discharge are low (quiet); leak ∝ total discharge (activity tires);
- stimulation: intake ∝ the landscape's own surprise (the self-prediction error of the readouts, §6), capped;
- comfort: intake while no startle reflex fires and his read signals stay inside his baseline band; leak by startle events;
- being heard: intake when her utterances are followed, at 0.3–3 s, by his backchannels or gaze to her face (from his read body), presence-gated, echo-excluded as in §4.4;
- bond: §4.4.

### 4.4 Bond intake (the converged repairs, applied one by one)

a_t = p_t · g_j · Σ_c w_c · tanh( (Π_{A,c} ẑ_his,t − med_{j,c}) / MAD_{j,c} )₊ − ê_t − (1 − s_ans) · â_t
I_k,t = κ · a_t routed: the affiliative rain (the same tokens, weighted by their positive projection on A) is routed on the **dry surface h + s** with no water and no need term, and I_k is the part that arrives in lake k's catchment.

| Repair (round-B/00-brief.md §3 item 3) | Where it is |
|---|---|
| his affiliative signals (warmth, smiles, laughter, attention, words) as read through her body | Π_A on ẑ_his: projection on her own innate affiliative acts; words enter as his utterance rain whose embedding projects on the same subspace through E's text-to-body head (trained to predict a speaker's co-occurring body code from words) |
| bounded | tanh per channel; κ; lake spill |
| only while he is present | p_t ∈ {0, 1}: his face tracked, or his voice active within 2 s and not her own voice |
| read before the need moves the state (no imagined satiety) | intake is computed on h + s only, before D_k enters η; the need term cannot steer his rain into its lake |
| own voice masked | the STT's own-voice mask; ẑ_his voice features are zeroed while she speaks plus 300 ms |
| against a weeks-long per-person baseline | med_j, MAD_j with a 3-week time constant (§3.4) |
| her own effect on him discounted or identified | ê_t = Σ_{lag ∈ [0, 1.5 s]} K_j(lag) · Π_A z_self,t−lag: his echo kernel, identified by regression on her own logged random micro-variation (every expression onset is jittered ±150 ms and its amplitude ±10 % from a logged seed; the jitter is the instrument, A6); s_echo = 1 always; â_t is the identified part at longer lags (answers), weight s_ans by switch §7(a) |
| no learned output trained toward his expressions | §6: every output loss is on her own behaviour; his future is predicted only for knowing |

### 4.5 Need inflow and need-driven behaviour

The need does two things, both through the surface only: the exposed valleys pull state water into the routes that preceded relief, and an inflow token (tracer 6) rains at the head of the exposed valley with amount ∝ D_k (bounded, zero when D_k = 0): the need wets its own routes. Behaviour follows from where the water then runs (§6). There is no separate policy.

### 4.6 Learning the drowned valleys (drive reduction carved into the terrain)

R_{k,i} ← min(R_max, R_{k,i} + η_R · ΔV_k,t⁺ · ē_i,t),  ē_i,t = Σ_{u ≤ t} e^{−(t−u)/τ_e} Q_i,u / Σ_j Q_j,u
- ΔV_k⁺ is the **stored** intake (spill excluded, echo excluded): once the lake is full, nothing more is carved (Proposition 3 makes the credit bounded).
- ē is the eligibility trace of where her state flowed in the last τ_e ≈ 20 s.
- R also erodes slowly back (λ_R, weeks).

So routes along which her state ran before she was relieved become the valleys a later deficit exposes. This is homeostatic drive reduction (Keramati and Gutkin 2014, notes/keramati-gutkin-2014-homeostatic-rl.md) written as terrain, allowed by L25 as narrowed: it acts only through the expected relief of a satiable need, is zero at satiation, and is capped by the leak. Initial R_k⁰ is learned on Seamless by running the innate need dynamics with each participant's partner signals as intake (so deficits exist in training).

---

## 5. Learning by living

### 5.1 Online (in conversation)

| What | Rule | Rate |
|---|---|---|
| water, content, tracers | (I6) | every tick |
| lakes | §4.1 | every tick |
| sediment, strata, recall | (I3–I5) with θ_s on Q̄ of the last 10 s | every 1 s |
| bedrock | (I3) with θ_b; online only for floods | rare |
| drowned valleys R_k | §4.6 | at stored intake |
| per-person baseline, echo kernel | streaming quantiles; recursive least squares on the jitter instrument | every tick |

**Recall by route and depth.** When Q̄ through a cell exceeds θ_s, the top layers are entrained, newest first; their content and transcript-span pointers enter the water with tracer 5. A strong flow (a big event) reaches older layers. That is the memory mechanism: what she recalls is what lies along the route her present takes, in the order it was laid down, and only a big present reaches far back.

### 5.2 Nightly ("flood season")

1. **Replay as floods.** The day's input tokens (feature streams only, Principle 7) are replayed in compressed time with each moment's rain multiplied by a flood factor F_t = 1 + f · rank-surprise_t (SYNTHESIS 4: surprise-ranked moments). Floods above θ_b carve bedrock. Geomorphic work is done by big floods, not by daily trickles; so is hers.
2. **Lithification.** The bottom stratum of any stack that is full merges into a per-cell long-term rock content vector (thickness-weighted), keeping its span pointers in an index on disk.
3. **Uplift and creep.** One night's U and κ applied: unused relief is slowly renewed (U) and small irregularities smoothed (κ).
4. **Lakes recomputed** (priority-flood), lake identities tracked by overlap; V_k transferred by area.
5. **Capture audit.** Basins whose outlet changed are logged; a capture of a basin with sediment thickness above a threshold is allowed only if the flood that caused it exceeded θ_capture (switch, §7).
6. **Optional readout adaptation.** An elastic LoRA on the readouts toward an anchor (SYNTHESIS 15), trained on the day's own behaviour (her outputs that the operator did not interrupt are not used as targets; only self-prediction of her own next state, so this does not optimise anything about him). Off by default.

### 5.3 Stability over weeks to months: the argument

- **Bounded terrain.** Uplift is capped (U(1 − h/h_cap)), erosion cannot cut below the outlets' base levels (S → 0 there), sediment is bounded by its sources. So h ∈ [b_min, h_cap] for all time.
- **Steady state under a steady life.** If the long-run rain climate r̄ is stationary, the stream-power equilibrium at channel cells is S_i = ((U_i/K_i) Q̄_i^{−m})^{1/n} [mem]: the relief becomes a function of the climate of her life. Well-used routes become gentle trunk channels; rarely used regions stay steep and keep their old shape.
- **Per-place memory length.** The response time of a cell to a change in climate is the knickpoint travel time from its outlet, t(x) = ∫ dx′ / (K A^m S^{n−1}) [mem]. Main channels adapt in days, headwaters of rarely visited basins in months. A new relationship carves where it rains; it changes an old basin only by divide migration (slow, ∝ the difference in channel steepness across the divide; the χ-analysis of Willett et al. 2014 [mem]) or by capture (audited).
- **Sediment keeps content when relief changes.** Strata are lost only by erosion, which needs a flow above θ_s at that cell. Content reached by no strong flow is kept indefinitely.
- **No weight drift.** All network weights trained on Seamless are frozen while living (except the optional elastic LoRA). Catastrophic forgetting in weights does not arise; the risk moves to (i) terrain carved beyond the training distribution of the readouts and (ii) captures. Both are measured (§9).
- Compare Benna and Fusi 2016 (notes/benna-fusi-2016-synaptic-consolidation.md): their chain of coupled variables gives power-law forgetting; here the chain is water → sediment → bedrock → rock, coupled by thresholds and by which flows reach where, and the "capacity" is how many distinct routes the terrain can hold (drainage density), bounded by N.

### 5.4 Keeping readouts in distribution

Training unrolls carving over whole sessions and over the repeated improvised pairs (median 27 interactions per pair; research/seamless-interaction.md), plus **time-lapse augmentation**: sessions replayed with K × 10–100 so the readouts see mature, heavily carved terrains. Whether months of real carving stay within that envelope is open (open 2).

---

## 6. Outputs

### 6.1 The readout

Wet set A_t = the top 512 cells by Q_t ∪ cells of lakes with D_k > 0 ∪ cells with recall this second. Per cell features f_i = [log Q_i, log W_i, c_i (32), tracer fractions (6), S_i, η_i − η̄, entrainment_i, k_i (48)]. Eight learned queries attend over A_t (a pooling, 128-d per head) → summary u_t ∈ ℝ^1024. Readout heads are memoryless MLPs on u_t:
- **face:** z_out ∈ ℝ^64 → G → face code and FAU → retarget to the avatar's ARKit-like controls → innate physical limits (range, rate) → the live mask of the avatar's readable range;
- **voice:** Kokoro style-vector interpolation weights and prosody targets (F0 level and slope, rate, energy) per utterance and per phrase;
- **timing:** a competing-risk hazard over {start speaking, backchannel, laugh, nod, gaze shift, hold} at 15 Hz, added to the VAP turn model's (MaAI) log-hazard as a learned residual;
- **self-prediction:** her next 0.5–2 s body code (the "surprise" for the stimulation need and for nightly flood ranking).

Innate reflexes act after the readouts, within physical limits. No output loss reads his future (Principle 6; §7.2).

### 6.2 Claude (K9)

- **Claude's prompt:** the transcript, the clock, and at most 3 verbatim lived snippets. No numbers or words about the state.
- **Snippets by exhumation.** The three transcript spans whose strata are being entrained now with the largest re-entrained mass (tracer 5 discharge at the wet set), verbatim, with their dates as clock text. What the present flood is cutting into is what Claude gets to see.
- **Draft selection.** Claude writes K = 4 drafts. Each is scored by the core's own likelihood of saying it: score(d) = ⟨g(u_t), e(d)⟩ / τ, an InfoNCE head trained on Seamless to pick the utterance this person actually said next among in-batch alternatives (her own next words given her own state). The highest-scoring draft is spoken. Influence on Claude is selection (≤ log K nats per block) plus the snippet composition (K9).
- **No labels below Claude.** Claude's text never becomes a training target for the core.

---

## 7. Training spec (GPU)

### 7.1 Data

Seamless Interaction: 4,065 h, 64,739 interactions, 5,098 sessions, 4,284 people (notes/meta-2025-seamless-interaction.md). Imitator face codes exist for vendor V00 files (42,932 of 129,370 participant files) and FAUs for V00 and most of V02 (research/seamless-interaction.md); audio and transcripts for all. So face-bearing training covers roughly a third of the hours; audio-only interactions train with the face loss masked.

Extracted features (15 Hz): face 137 + FAU 24 (where present), prosody 8-d (own extraction from audio), voice activity, word timings and utterance embeddings (frozen 22M sentence encoder), the partner's same features.

### 7.2 Losses (on her own behaviour, in human reader space)

Each participant takes the "her" role in turn; her own past is teacher-forced with scheduled sampling of her own readout.
1. **L_self:** her next 0.5 s and 2 s of face code, FAU and prosody (Gaussian NLL); event hazards (start, backchannel, laugh, nod) by survival likelihood; next-utterance InfoNCE.
2. **L_his (knowing only):** his next 0.5–2 s at his slot through G, from the his-tracer water. Its gradient reaches E and the projector (reading), not her output heads.
3. **L_long:** L_self evaluated on later interactions of the same session or repeated pair, with the landscape carried from earlier interactions, against the same model with a fresh landscape (the difference is logged; the loss is L_self on the carried run).
4. **SIGReg** on u_t, temporally centred (SYNTHESIS 19).
5. Regularisers: rain sparsity; a drainage-density band; carving budget.
No loss targets his expressions, smile count or engagement; no emotion labels; Seamless's arousal/valence are never read.

### 7.3 Stages and sizes

| Stage | What | Params | A100-80GB hours (est., [derived]) |
|---|---|---|---|
| 0 | feature extraction (prosody, VAD, embeddings) | — | 30–60 (+ CPU) |
| 1 | body generator G and inverse E (+ text-to-body head), SIGReg | 10M | 10–20 |
| 2 | landscape with fixed carving law, truncated BPTT over 20 s windows, sediment steps active | +25M (projector 3M, keys/terrain fields 1M, readouts 12M, hazards 3M, draft head 5M, misc.) | 80–200 |
| 3 | meta-learning the carving law over whole sessions (gradients through h, s, strata per geomorphic step; ES for thresholds) + time-lapse augmentation | same | 60–150 |
| 4 | needs: innate need dynamics on Seamless, R_k⁰ and footprints | small | 20–40 |

Total ≈ 35M trainable + 22M frozen. **Per full run ≈ 200–470 A100-h ≈ $360–840** at $1.79/h (RunPod Secure A100 80GB, SkyPilot catalog refreshed 2026-11-10; notes/gpu-cost-and-mac-inference-2026.md). A sweep of 4–6 stage-2/3 variants at one-third of the data adds ≈ $600–1,200; **programme ≈ $1.0–2.1 k**.

How the hours are derived: 4,065 h × 3,600 × 15 Hz × 2 roles ≈ 4.4 × 10⁸ her-ticks per epoch; dense work ≈ 0.1 GFLOP per tick forward, ×3 with backward ≈ 1.3 × 10¹⁷ FLOP per epoch; the sparse routing is memory-bound and sequential across ticks (η depends on W), so the binding constraint is step latency: batches of 64–256 sequences, 300-step windows, CUDA graphs. Assumes a fused sparse routing kernel (Triton). **Without it, multiply by 3–5** (the note's planning rule: unfused sequential loops are 10× or more slower).

Memory: fast state 2.4 MB per sequence per step; 300-step windows with checkpointing every 10 steps ≈ 72 MB per sequence; batch 64 ≈ 4.6 GB plus slow state 21 MB per sequence. Fits one 80 GB card.

---

## 8. Inference on the M1 Pro

| Part | Memory | Time per tick (15 Hz), estimate |
|---|---|---|
| encoders (E, projector, text-to-body) 13M, fp16 | 26 MB | 1–2 ms (MPS) |
| sentence encoder 22M (per utterance only) | 44 MB | 5 ms per utterance |
| landscape slow state (N = 16,384) | 22 MB (bold N = 65,536: 88 MB) | — |
| fast step (I6) on the wet set | < 3 MB | 0.3–1 ms (CPU C/Metal kernel) |
| geomorphic step (exact DAG solve, I2–I5) every 1 s | < 10 MB | 2–5 ms on CPU, once per second |
| readouts + hazards 15M | 30 MB | 2–3 ms |
| draft scoring (K = 4) | — | < 2 ms per draft set |
| nightly: flood replay, priority-flood, lithification | disk | minutes, offline |

**Total ≈ 0.2 GB resident (bold setting 0.35 GB), 5–10 ms per tick.** Well inside ~3 GB and real time. Must be measured: the per-tick latency of the fast step on Metal (launch overhead dominates at this size; a CPU kernel may win), the exact-solve latency at N = 65,536, and whether nightly replay finishes in an hour for an 8-hour day.

---

## 9. Evaluation (information for after a choice; not selection)

**Published, used as published:**
- Full-Duplex-Bench v1 and v1.5 (TOR on pause handling, backchannel frequency and JSD, smooth-turn latency, interruption; overlap handling), notes/full-duplex-bench.md;
- the VAP evaluation protocol (shift/hold balanced accuracy, shift prediction, backchannel prediction, short/long), notes/vap-followups-and-turn-models.md, as a floor against MaAI alone;
- GEM's ACC, BWT, FWT on a score matrix whose "tasks" are successive Seamless sessions of the same person or repeated pair (FWT baseline: the frozen Seamless-trained model with a fresh landscape), notes/lopez-paz-ranzato-2017-gem-metrics.md;
- continual evaluation with min-ACC, WC-ACC, WF¹⁰ at ρ_eval = every interaction (the stability gap), notes/de-lange-2023-stability-gap.md.

**Long-horizon, built from Seamless sessions in sequence:**
- carried landscape vs reset vs a landscape carved by a different person (person-shuffle) vs one carved by the same person with sessions in shuffled order (order sensitivity, §0.5 item 3);
- on the improvised graph (the only part that separates actor, partner and relationship, K10): a landscape carved with partner A, tested with A and with B;
- the partner-use test Δ_User (SYNTHESIS 21) on her predicted behaviour.

**Ablations, each with its prediction written now:**
| Ablation | Predicted change |
|---|---|
| replace (I2) by one-hop routing | loss of long-range content in the readout; L_long gain shrinks; hydrograph lags vanish |
| no carving (frozen h, s) | L_long gain → 0; no session-specific granularity |
| no strata recall | later-interaction re-entry of topics (same words, same face) no longer predicted |
| no threshold (θ = 0) | terrain drifts with trivia; WF¹⁰ worsens; BWT more negative |
| no need term | deprived and sated runs identical (by construction); her bids for contact after silence vanish |
| shuffled tracers | his-slot prediction falls; intake unchanged (it is computed from ẑ_his directly) |
| no evaporative concentration | no intensifying-then-depositing episodes in closed basins |

**Landscape-specific measurements:** basin count and drainage density by relationship age; recession constant per basin against lag-1 autocorrelation of her FAU/prosody (Kuppens's inertia as measured on her body); capture events per month; time-lapse envelope coverage of the live terrain (open 2).

M6's harness (measurements/state-uptake.md v3) can host u_t in its n_t slot if the build session wants it.

---

## 10. What is open, what it cannot express, and the switches

### 10.1 Switches for Report 24 §7 (not decided here)

| §7 | Switch | Settings |
|---|---|---|
| (a) laughed with at her own joke | s_ans ∈ [0, 1] (echo at lags ≤ 1.5 s is always excluded) | 0: only unprompted warmth feeds; 0.5: CB1's start; 1: identified answers count fully. In every setting the lake's spill caps intake, so s_ans changes the rate of filling, not the ceiling |
| (b) liveness | live ∈ {off, floor, strict} | off: presence only (a TV of him feeds); floor: intake × 0.3 unless the jitter instrument shows his contingent response within the last 10 min; strict: zero intake without it |
| (c) one relationship changing her with everyone | ω ∈ [0, 1], per-person plate | carving caused by water with tracer his_j is split: ω into shared bedrock h, (1 − ω) into a per-person relief layer h^{(j)} expressed only while j is present (sparse, ≈ 1–2 MB per person); optional hardening: ω falls with relationship age; an "undo last night" control restores h, s, strata from the previous night's snapshot |
| (d) a stranger's warmth | g_j for unfamiliar j ∈ [0, 1] | 0: strangers feed nothing; small floor; 1: same as a known partner |
| (e) hurt | cold ∈ {none, leak} | none: cold signals (negative projection on A beyond his baseline band) only flow as state water; leak: they raise λ_k by at most Δλ_max for minutes. In neither setting can rejection raise V_spill (the ceiling is topography, and topography changes only by carving, which stored intake drives) |
| (f) anticipating lack while sated | antic ∈ {off, bounded} | off: exposure uses current D_k only (exact zero holds); bounded: exposure uses max(D_k, ρ·D̂_k,+24h) with ρ ≤ 0.2 and D̂ forecast from lake level and leak; then the exact-zero property holds only when the forecast deficit is also zero |
| (g) complementing relationships | not applicable as posed (intake requires positive projection on A); recorded |
| (h) deployed temperament | plate ∈ {population, participant p} | h₀, U, K from the population, or from one Seamless participant's per-person tectonic adapter (trained in stage 3 as a 4k-parameter low-rank field per participant) |
| (i) budget | — | §7: ≈ $360–840 per run, programme ≈ $1.0–2.1 k (3–5× without a fused kernel) |
| (j) fallback | — | own fallback: the same landscape with carving frozen after Seamless training (a pure routing state); then any design whose state can host Incise as a memory layer |
| (k) deletion | del ∈ {strata-only, rederive} | strata-only: remove every stratum and rock-index entry whose span pointer or tracer is from the deleted material; rederive: also restore h from the last weekly snapshot before the material and replay the remaining days' floods |

### 10.2 What it cannot express (as designed)

- **Internally generated rhythm.** Water only runs downhill; there are no cycles inside a routing DAG. Oscillation (turn alternation, rhythmic laughter, entrainment) comes only from the rain (inputs) and the turn model. A water cycle (evaporated water re-raining through a learned low-rank "atmosphere" kernel, giving activity in silence) is sketched but not specified (open 5).
- **Anticipation.** The landscape stores the past; the future appears only through the his-slot prediction, the bounded forecast switch (f) and knickpoints already in transit. "He is late" over hours is weak. Graft candidate: F3's two-sided log-time axis as rain of expected events.
- **Holding back.** Nothing brakes an outflow; restraint, composure, leakage after holding are not represented (graft: F4/B4 held acts as readout).
- **Abrupt reversal.** A flood cannot be called back; it recedes at its recession constant. Consistent with K11 (no abrupt resets), but a sudden "I misread you" relief is only fast if the new rain lands in a steep, fast basin.
- **Explicit pair state.** The pair is represented only as his water in her landscape; there is no joint object (B2's strength).

### 10.3 Open parts

1. **Whether carving helps prediction at Seamless scale.** Sessions are 30 min per pair (median); only improvised repeat pairs reach hours. The bedrock layer may be learned from little; the sediment layer carries most of the session-scale load. The meta-learned K may go to zero (the landscape then degrades to a routing memory); a floor on K would hide that, so it is logged, not forced.
2. **Terrain beyond the training envelope.** Time-lapse augmentation is a guess at what months of carving look like.
3. **The innate intake forms of rest, stimulation, comfort and being heard** (§4.3) are sketched, not derived.
4. **Inverse hydrology** (§3.3) is optional and untested.
5. **The atmosphere** (water cycle) and **evaporite** parameters (c_sat) are unspecified beyond their form.
6. **Keys and the graph.** Keys are learned in stage 2 and then frozen; re-keying after months would move every route. Whether one fixed graph of 16k cells is enough room for a life is open (the bold setting is 65k).
7. **Capture policy.** Whether captures of heavily sedimented basins should be allowed freely, audited (default) or forbidden.
8. **The text-to-body head** for words as affiliative evidence: how much of "warm words" survives projection onto a body subspace is unmeasured.
9. **The training cost** depends on a fused sparse routing kernel that does not yet exist.
10. **The surface uses W** (water raises the surface, so lakes fill and spill and routing changes as they fill). This makes the fast step nonlinear and sequential in training; a variant that routes on h + s only (linear in time, parallel scan over ticks) is cheaper but loses lake filling of the state water. Which one to train is open.
