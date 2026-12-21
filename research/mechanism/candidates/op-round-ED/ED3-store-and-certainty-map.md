# ED3: store and map with certainty (J-C)

Designer ED3, round ED, 2026-12-21. Slot: "Store and map with certainty (J-C)". EC2's ring and learned replay over EC6's certainty map, in three lines (read, map, certainty), so that replay raises certainty after the fact, with a guard against repeated replay inflating it. **J-C holds at three lines**, so "EC2 repaired" is not the main line; it survives as one arm of the same code (A8, the yield in place of certainty). Nothing was trained, simulated or opened as data. Private checks in /tmp/claude-0/ED3/ (chk.py, chk2.py, len.py, params.py) are not evidence: the pooled update against a brute-force posterior, the eigenvalue range of the write, the composition of forgetting over substeps, repeated replay with and without the guard, the over-read of the information form under spread addresses, symbol counts and the parameter count.

---

## The operation (three equations)

Seats s ∈ {●, ○}: ● is hers, ○ is his, run with her weights. Frame t has elapsed step δt_t and clock T_t. 𝒦 is the set of K map columns. 𝓡_t is her ring of episodes (pointers into her recorded stream; a primitive under the KV-cache convention). b indexes value blocks (person × bin × channel group). 𝒲_t is the set of J_t writers at t: the moments whose bin closes now, and the R replayed episodes. Rows p of the map are futures, columns k are slots of lived context.

**(1) Read: lived episodes and the map's columns compete in one softmax per block; the read returns the first two moments.**

  (o, o₂)^s_{t,b} = Σ_{i ∈ 𝒦 ∪ 𝓡_{t,b}} softmax_i( −½ ‖q^s_t − k_i‖²_{γ^s_t ⊙ Γ_i} + b_{i,t,b} ) ( V_{i,b} , V_{i,b}^{⊙2} + Σ̂_{i,b} )

**(2) Map: every writer's lived future corrects the forgotten map, each association by its own uncertainty, in one pooled Kalman step.**

  M_t = M̄_t + Σ̄_t ⊙ [ (Π_t ⊙ (Y_t − M̄_t A_tᵀ)) A_t ] ⊘ [ 𝟏 + (Π_t ⊙ Σ̄_t (A_t ⊙ A_t)ᵀ) 𝟏_J ],  where  M̄_t = W₀ + (ρ_t ⊙ Λ_{t−1} ⊘ Λ̄_t) ⊙ (M_{t−1} − W₀)  and  Λ̄_t = ρ_t ⊙ Λ_{t−1} + (1 − ρ_t) ⊙ Λ₀  (underbraced, not stored)

**(3) Certainty: each association gains the evidence that touched it, live or replayed.**

  Λ_t = Λ̄_t + Π_t (A_t ⊙ A_t)

**The objects.**
- **M_t ∈ ℝ^{P×K}** is the map (mean of each association). **Λ_t ∈ ℝ^{P×K}_{>0}** is its certainty, one precision per association. Σ̄_t = Λ̄_t^{⊙−1}. W₀ ∈ ℝ^{P×K} (population map) and Λ₀ ∈ ℝ^{P×K}_{>0} (population certainty, factorised row ⊕ slot) are trained parameters.
- **A_t ∈ [0, 1]^{J×K}**: row j is writer j's address on the simplex, a sparsemax with exact zeros (§ where-list).
- **Y_t ∈ ℝ^{P×J}**: column j is what actually followed writer j, for both people, her first (the `lived` handle). Rows not lived, not present, outside j's interaction or (for a late writer) outside its closing bin carry evidence 0.
- **Π_t ∈ ℝ^{P×J}_{≥0}**: the evidence writer j carries for row p (where-list). Π = 0 removes a writer exactly.
- **ρ_t ∈ (0, 1)^{P×K}**: the forgetting factor, exact in elapsed time, decided at t − 1 and **held over a gap**.
- In (1), a column's value is V_{k,b} = (M̄_t)_{b,k} with state spread Σ̂_{k,b} = (Σ̄_t)_{b,k}; an episode's value is V_{j,b} = Y_{j,b} with Σ̂_{j,b} = 0. The read's spread is v^s_{t,b} = o₂ − o^{⊙2}, an elementwise primitive of the read.

**Honest count.**
- **Three display lines, three assignments:** the read (o, o₂: one read returning two moments, as EC6's line (3) returned μ and σ², and as attention's kernels return the normaliser), M_t, Λ_t.
- M̄_t and Λ̄_t are underbraced sub-expressions written in place (the CCEC2/CCEC3 presentation repair to EC2 and EC6). Neither is stored. Λ̄_t is reused in (3), as EC1 reuses U.
- The bracket in (2) is one Kalman step with all of the frame's writers pooled under one denominator. It is not a loop over writers and not a second equation.
- **Against EC2** (same count, 3 lines, 3 assignments): **about 20 % longer** by symbols (260 against 217 non-space symbols, /tmp/claude-0/ED3/len.py). All of the growth is in (1)'s second moment and (2)'s gain and forgetting; line (3) is a sixth of EC2's yield line.
- **Against EC6** (3 lines, 3 assignments): **about 5 % shorter** (260 against 274). Against the two parents written side by side (491), the join is about half.
- **The where-list** loses EC2's two-rate step (ζ̃), the threshold τ and the yield's rates; it gains Λ₀, the evidence (ς, ν, ν_d) and the certainty standing of columns. It has the same number of items as EC2's (context, queries and keys, standing, addresses, replay, write shares, forgetting) plus one (evidence).

### Where (projections, recorded data and primitives; none is a further equation)

Each item is one linear map followed by one named primitive, a stated MLP or convolution, or recorded data.

**Layout (shared with ED1; assumed, see §1.1).** Rows P = 2 people × 7 bins × 68 live channels = 952. Bins (0, 0.1], (0.1, 0.5], (0.5, 1], (1, 2], (2, 5], (5, 15], (15, 60] s. Blocks G = 2 × 7 × 3 = 42 (face and head 58, voice 9, word emissions 1). K = 128 columns.

**Episodes.** An episode j ∈ 𝓡_t holds a pointer τ_j into her recorded stream, its clock time T_j, the lived time it stands for w_j (δt at birth), its birth surprise ε_j ∈ ℝ^{136} (the normalised bin-0 innovation at its birth, a by-product of (2)), a partner tag and a kept bit (`keep_singular`). Keys and standing are recomputed from the stream with the current θ.

**Codes, queries, keys.**
- Moment code e^s_t = φ_θ(both people's harness codes over the last 2 s, seat order): a stated causal depthwise convolution (width 20), an MLP 256 → 512 → 256, LayerNorm. For an episode, e_j = φ_θ(the window ending at τ_j, her order), from the `history` handle.
- Context c^s_t = MLP_c([e^s_t; W_o[o^s_{t−1}; log v̄^s_{t−1}; κ^s_{t−1}]; ε_t; u_t]), a stated MLP 542 → 512 → 256 with LayerNorm. v̄ is the read's spread averaged per block; κ the episode share per block (below); ε_t the newest normalised bin-0 innovation (both people, 136).
- u_t (22 controls): seat bit, log δt, gap flag, log(1 + n_gap), ψ (store loss), ν_cap code (ring capacity), `keep_singular` code, the `innovation_bound` draw (3), r_min (`certainty_bounds`), `self_write`, `k4_write` (4 groups: face, head, voice, words), `k4_reading` (2), `need_query` port (0 on Seamless), both people's presence (2).
- Queries q^s = W_q c^s; query precision γ^s = γ_min + (γ̄ − γ_min) σ(W_γ c^s); replay query q^ρ = W_r c^●.
- Episode key k_j = W_k e_j, key precision Γ_j = Γ_min + (Γ̄ − Γ_min) σ(W_Γ e_j). Columns have learned keys k_k and floored learned precisions Γ_k.

**Standing (learned logits).**
- Episode: b_{j,t,b} = c_Γ · ½𝟏ᵀ log Γ_j + c_w · log(w_j / 0.1 s) + w_b · z_j − (T_t − T_j) κ_j, with z_j = LN([e_j; ε_j]), hazard κ_j = softplus(w_κ · z_j + b_κ) (plus the `partner_drain` rate on gap time for episodes tagged with an absent partner). c_Γ, c_w are learned scalars initialised at 1 (CCEC3 EC2-m3). Same for every block.
- Column: b_{k,t,b} = c_Γ · ½𝟏ᵀ log Γ_k + b_k + ζ_b · ⟨log(Λ̄_t ⊘ Λ₀)⟩_{b,k}, the last term the mean over block b's rows of column k's log certainty gain; ζ_b ≥ 0 learned per block, initialised at ½. **A column competes with episodes by how much lived evidence it holds for that block.**
- 𝓡_{t,b} = {j : block b of j is lived (T_j + e_{h(b)} ≤ T_t), present on at least half of its bin, inside j's interaction}. A not-yet-lived block drops out of that block's softmax. Coverage κ^s_{t,b} ∈ [0, 1] is the episode share of block b's softmax mass (returned by the kernel).

**Writers.**
- **Late writers.** Every ring moment j with T_{t−1} < T_j + e_h ≤ T_t closes bin h at t. **Zero, one, two (or three after two consecutive jitter drops) moments may close one bin in one step; all of them write, none is deferred** (§2.4). Padded to 3 per bin: at most 21 late writers.
- **Replay.** χ_{t,j} = softmax over the top R of (−½‖q^ρ_t − k_j‖²_{Γ_j} + b_{j,t}) over episodes, excluding this step's late writers (CCEC1 EC2-m2). χ = 0 off the top R. R = 8.
- **Address (sparsemax by default).** a_j = sparsemax( (−½‖k_j − k_k‖²_{Γ_k} + ½𝟏ᵀ log Γ_k)_k / T ), the columns the writer's own key would select if it were a query, with exact zeros. T is a learned temperature initialised so that about 4 columns are active. Softmax is an arm.
- **Write shares** ω_{t,j,p} = g_{t,p} [ β^L_{t,p} · (w_j / W^{close}_{t,h(p)}) · 𝟙[j closes bin h(p) at t] + β^R_{t,p} · χ_{t,j} ], with W^{close}_{t,h} = Σ of w over the moments closing bin h at t. g = 1 − exp(−δt · softplus(h_g)) is the total gain (ZOH); (β^L, β^R) = softmax(h_β) is the late/replay split. Heads of c^●_t per row group (person × bin, 14), broadcast over channels. So **Σ_j ω_{t,j,p} ≤ g ≤ 1: one lived step carries at most one step's share of evidence, however many writers there are** (the F7 split, by lived time).
- **Evidence** π_{t,p,j} = s_p · m_{t,p,j} · ω_{t,j,p} · w^{conf}_{t,p,j} · w^{drift}_{t,p,j} / ς_{t,p}, where:
  - s_p: the operator's write factors (`self_write` on her rows; `k4_write` per group on his rows, words included);
  - m: the lived / present / same-interaction mask and ring validity;
  - ς_{t,p} = softplus(h_ς + b_ς) + ς_min: the learned observation noise; ς_min sits on the `innovation_bound` row (§10);
  - **ε̃²_{t,p,j} = (Y_{p,j} − M̄_{t,p} a_j)² / (a_jᵀ(Σ̄_{t,p} ⊙ a_j) + ς_{t,p})**, the writer's normalised innovation;
  - **confirmation weight** w^{conf} = (ν_p + 1)/(ν_p + ε̃²): the Student-t evidence weight (CCEC1 EC6-S1; ED2's slot repair) with ν learned per row group, times the operator's cap ν_cap on the same form;
  - **drift weight, replayed writers only** (the guard, §3.3): w^{drift} = ε̃² / (ν_d + ε̃²), ν_d ≥ 0 learned per row group; 1 for late writers.
- **Forgetting (EC6's stabilised forgetting).** ρ_t = exp(−δt_t · max(r_min, softplus(a^{row}_{t−1} ⊕ a^{slot}_{t−1} + b_ρ))). a^{row} is a head of c per row group (14), plus a static per-row bias; a^{slot} = W_s[c_{t−1}; ϵ̄^{slot}_{t−1}], where ϵ̄^{slot}_k = Σ_j A_{jk} · mean_p ε̃²_{p,j} is the per-slot normalised innovation (CCEC3 EC6-m4; CCEC1 EC6-m2). r_min is `certainty_bounds`' minimum rate. **On gap substeps the rates are held at their last pre-gap values** (CCEC1 EC2-S2).

**Output.** r_t = [o^●_t; log v̄^●_t; κ^●_t; o^○_t; κ^○_t; c^●_t] ∈ ℝ^{2,286} goes to the harness head W_z and decoder D. o^● is in target coordinates, so it is also the harness's H1 skip, through a learned horizon gate (238 parameters, initialised at 0).

### In words

She keeps two things.
- **A ring of the moments she lived recently, kept exactly:** pointers into her recorded stream, each valued by what then happened to both people, filling in bin by bin. Each one's standing in her recall falls with age at its own learned rate.
- **A map of K columns with a certainty on every entry.** The map is her consolidated expectation of what follows; the certainty is how much lived evidence each association holds. It starts at the population's (W₀, Λ₀).

Every frame:
- **She forgets a little.** Certainty relaxes toward the population's; each mean relaxes toward the population's in proportion to how much certainty it lost. A well-confirmed association holds; a barely-touched one fades.
- **She reads** the ring and the map in one softmax per block, from her seat and from his. A recent moment that has lived block b competes with the columns; a column competes harder where it holds more evidence. The read returns a forecast and its spread.
- **She writes.** The moment whose bin has just closed corrects the columns it addresses, each by its own uncertainty (late write, EB3's). A learned query also picks R moments from the ring and writes their known futures again (replay, EB4's). Every writer adds certainty, weighted by how well it confirms what the map says.
- **Replay raises certainty after the fact,** but only for what the map has lost: a moment the map already holds adds almost nothing when replayed again; a moment whose trace has drifted back toward the population is restored, mean and certainty.

What lasts is decided in two places, both trained:
- **which moments are written again** (replay: content and standing);
- **how much each write holds and how long it lasts** (certainty: gain by uncertainty, lifetime ≈ (1/a) ln(Λ/Λ₀), with Λ counting confirmations).

None of it is a rule. Which moments, how often, how much, how firmly and how long are learned.

---

## 0. Why J-C holds at three lines, and what it costs

### 0.1 The join, line by line

- **Line (1) is EC2's line (1)** with two changes CCEC3's J-C sketch asked for: the column standing carries certainty (ζ_b · log(Λ̄/Λ₀)), and the read returns a second moment so that a column's state spread Σ̄ reaches the forecast (CCEC1 §7.2: "the read's state spread becomes a projection of Λ inside the read"). With 𝓡 = ∅ and one block it is a softmax-weighted read of the map with a mixture spread, the analogue of EC6's line (3).
- **Line (2) is EC6's line (1)** with EC2's writers as further observations (CCEC1 §7.2, CCEC3 §7). EC6 had two writers (both seats, one moment) solved jointly by a 2 × 2 inverse. Here J_t ≤ 29 writers with different addresses enter one step.
- **Line (3) is EC6's line (2)** with J writers.
- EC2's line (3), the yield, is dropped. Certainty takes its place in the same memory: S and Λ have the same shape.

### 0.2 Why the pooled Kalman form, and not the information form or a loop

CCEC3 proposed J-C in information form (η = Λ ⊙ M, EC6's `mean_form = info`); CCEC1 proposed processing the writers one at a time with a mean-field projection between them. I take neither as default, for two reasons that follow from the algebra.

- **The diagonal information form over-reads spread addresses by the support size.** With a = (1/s)·𝟏_s, η = π Y a and Λ = π a², so M = η ⊘ Λ = s Y on the support and the read M a = s Y. With sparsemax at s ≈ 4–8, a forecast of 1 is read as 4–8 (private check: 8.0 at s = 8). It is exact only for one-hot addresses (CCEC3 says so). Sparsemax addresses are not one-hot, so the information form stays an arm with top-1 addresses (`mean_form = info`).
- **A loop of J sequential updates per frame** is exact up to the mean-field projection, but it is a recurrence of depth up to 29 inside one step: a hidden sub-recurrence under CCEC1's counting convention and 29 serial map passes per frame. It stays an arm (`pool = sequential`).
- **The pooled step** (one denominator 1 + Σ_j π_j a_jᵀ Σ̄ a_j per row) is:
  - **exact** for one writer (it is EC6's single-observation Kalman step; private check 4·10⁻¹⁵ against a brute-force posterior), and for any number of writers that share one address (2·10⁻¹⁵);
  - **conservative** for writers on disjoint addresses (each step is smaller than its separate update);
  - **never reflecting**, for any writers and any evidence: in the Σ̄-metric the error map is I − G Σ_j π_j u_j u_jᵀ with u_j = Σ̄^{1/2} a_j and G = 1/(1 + Σ_j π_j ‖u_j‖²), whose eigenvalues lie in [1/(1 + Σ_j π_j ‖u_j‖²), 1] ⊂ (0, 1] (private check on 5,000 random sets of 1–15 sparsemax writers: 3.7·10⁻⁶ to 1.0).

  So the share split ω is not needed for stability (it is in EC2); it is kept for **evidence conservation**: one lived step adds at most one step's evidence.
- **Line (3) is the exact diagonal of the posterior precision** for any set of writers: diag(Λ̄ + AᵀΠA) = Λ̄ + Π(A ⊙ A). It is the reverse-KL (mean-field) projection CCEC1 identified for EC6. The mean is the pooled approximation; the certainty is exact up to the projection.

### 0.3 What the join gives up

**Against EC2:**
- **The yield.** "Size decides" is gone from the main line. A single large surprise moves an association by the Kalman fraction of its size, and its lifetime is set by certainty, not by a threshold. The arm A8 (second state = S, ED1's yield setting, store and replay on) is EC2 repaired, at equal state, in the same code.
- **The exact two-rate step.** Forgetting is one rate per association (stabilised), with the mean's lifetime stretched by certainty. Nothing else carries a second clock.

**Against EC6:**
- **The joint 2 × 2 two-seat solve.** Her moments are the writers (EC2). His-order births (`his_order_births`, EB3's two-seat write) are an arm; then both seats' moments enter as writers in the pooled step, which equals EC6's joint solve when they share an address and under-steps otherwise.
- **Keys from the recurrent context.** Addresses come from the moment code φ(stream), so they can be recomputed for any episode at any age. EC6 and ED1 take keys from the context c, which holds the fed-back read; those cannot be recomputed. `key_source = context` is the arm (stored logits, attached within the chunk, detached beyond it, as in ED1).
- **The spread Λ^{⊙−1}(k ⊙ k)** of a linear read becomes the mixture spread of a softmax read.

**What it gains** (neither parent has it):
- **Replay raises certainty after the fact.** An association re-written during an absence is held longer (its mean relaxes in proportion to lost certainty, and replay restores certainty) and read more narrowly. EC6 could weight a moment only when its future closed; EC2's replay moved only means.
- **Calibrated competition between an exact moment and a consolidated column.** In EC2 a column's standing was a constant β_k; here it grows with the evidence the column holds for that block.
- **A spread from the state for the whole read,** including how much of it is one remembered moment (κ) against consolidated life.

---

## 1. Shapes, parameters, state, cost

### 1.1 The shared layout, and where I assume it

ED1 is written in parallel and fixes the shared layout of ED1–ED3. I use **EC1's layout** (rows = person × bin × live channel in seat order; live channels F = 68; sparsemax keys on the simplex over K = 128 slots; a ring attached within a chunk and invalidated at a gap; the `lived` handle) **with the 7-bin set to 60 s that CCEC2 F8 and the ED1 slot name**, because EC1's own 10 doubling bins (P = 1,360) are what CCEC2 asked ED1 to cut. Where ED1 fixes something else, the following change and nothing else:
- **P and G.** At F = 65 (EC2's and EC6's channel set, without `head_xyz`), P = 910 and every map figure below scales by 0.956. At EC1's 10 bins, P = 1,360 and they scale by 1.43.
- **Bins.** If ED1 adopts EC1's doubling bins (which coincide with the harness's late-half target windows), the block mask and the closing rule are unchanged in form; only e_h changes.
- **The ring.** ED1's ring holds key logits for `reach` seconds. Here the episode ring is the ring. Its first `reach` seconds are ED1's key ring; the address of any episode is recomputed from its pointer. Under `key_source = context` the ring additionally stores 128 fp16 logits per entry, exactly ED1's ring.
- **Ring size is in seconds of lived time, not in steps** (CCEC2 F7): `ring_seconds`, floored at `reach` = 60 s.

### 1.2 Inputs and outputs (harness v2 and v3; live-parity only)

- **The core reads the harness per-person code** E_in ∈ ℝ^{128} for both people (face 52, face presence, head 6, voice 9 including `vad_live`, Mimi codes, `stt_word_emits`, live text), through φ_θ. It does not read the coded one-hots (`who_live`, `floor_live`; CCEB3 G4).
- **Values, write targets and ε** (F = 68 live channels per person): `face_bs` 52, `head_deg` 3, `head_xyz` 3, `voice` 9, log(1 + `stt_word_emits`) 1, z-scored over present frames, at the `innovation_bound` row's clip level. Offline `speech`, `word_onsets` and released text are loss targets only.
- **Output:** r_t ∈ ℝ^{2,286} (above), and the state read (o^●, v^●) per row for the state-read likelihood (§2.3).

### 1.3 State per stream

| Part | Shape | Notes |
|---|---|---|
| map M | 952 × 128 | 121,856 fp32 |
| certainty Λ | 952 × 128 | 121,856 fp32 (takes the place of EC2's S, same shape) |
| rates for the next step | 952 (row) + 128 (slot) | held over gaps |
| ring 𝓡 | N entries × (τ int32, T fp32, w fp16, ε 136 fp16, tag, kept bit) ≈ 284 B | N = `ring_seconds` / δt, plus ≤ N_keep kept entries |
| recorded stream | both people's harness inputs and the live-channel table for the ring's span + 60 s | `prune_stream` drops frames no live entry points into |
| fast present | (o, log v̄, κ) per seat | 2 × (952 + 42 + 42) |

### 1.4 Parameters (K = 128, d_k = 32, d_e = 256; counted privately, /tmp/claude-0/ED3/params.py)

| Parameter | Shape | Count |
|---|---|---|
| φ_θ: depthwise conv (256, width 20), MLP 256 → 512 → 256, LayerNorm | | 268,800 |
| W_o (previous read: o, per-block log spread, coverage) | 128 × (952 + 84) + 128 | 132,736 |
| MLP_c: 542 → 512 → 256 with LayerNorm | | 409,856 |
| W_q, W_γ, W_r | 3 × (32 × 256 + 32) | 24,672 |
| W_k, W_Γ (episode key and precision from e_j) | 2 × (32 × 256 + 32) | 16,448 |
| standing: w_b, w_κ, LayerNorm on z_j, c_Γ, c_w | | 1,572 |
| column keys k_k, precisions Γ_k, standings b_k | 128 × 32 × 2 + 128 | 8,320 |
| address temperature T; certainty-standing ζ_b per block | 1 + 42 | 43 |
| **W₀** (population map) | 952 × 128 | 121,856 |
| **log Λ₀** (population certainty), factorised row ⊕ slot | 952 + 128 | 1,080 |
| row-group heads on c: a^{row}, h_g, h_β, h_ς, ν, ν_d, irreducible spread | 7 × 14 outputs | 25,186 |
| slot-rate head a^{slot} on [c; ϵ̄^{slot}] | (256 + 128) × 128 + 128 | 49,280 |
| static per-row biases b_ρ, b_ς, b_v | 3 × 952 | 2,856 |
| H1 horizon gate | 16 × 14 + 14 | 238 |
| G_need (configuration; zero and frozen on Seamless) | n_d × 32 | 0 trained |
| **Core total** | | **≈ 1.06 M**, inside EB6's 1.0 M ± 10 % |

The harness's E_in, W_z, decoder and contrast are shared and not counted (EB6 §5.1).

### 1.5 Cost per frame, live (ring of one hour = 36,000 entries; both read seats; R = 8; J ≈ 15 writers in a regular step)

| Part | Multiply-adds |
|---|---|
| Mahalanobis logits as one product of quadratic features (width 3d_k + 2 = 98), 3 queries × N | ≈ 10.6 M |
| values and second moments for the top 64 settled + top 64 filling episodes per seat | ≈ 0.5 M |
| column read and its spread, both seats (2 × 2PK) | ≈ 0.5 M |
| forgetting (Λ̄, M̄, Σ̄): ≈ 6PK | ≈ 0.7 M |
| writers, dense addresses: innovations, a_jᵀΣ̄a_j, numerator, certainty: 4 J PK | ≈ 7.3 M (≈ 0.25 M with sparsemax support ≈ 4, contracted on the support only) |
| φ_θ for the new frame, MLP_c, keys, heads, J addresses | ≈ 1.5 M |
| **total** | **≈ 14 M with sparse contraction, ≈ 21 M dense, per 100-ms frame (≈ 0.15–0.2 GFLOP/s)** |

Live memory: 36,000 × 284 B ≈ 10 MB of ring, about 1 MB of map and certainty, plus the pruned stream.

**The read truncation is an approximation** (EC2's settled/filling split: top 64 episodes older than 60 s with all bins lived, top 64 of the last 60 s). It is exact as 64 → N and is measured on dev.

---

## 2. Training data and objective

### 2.1 Data

- Seamless Interaction, `official_split = train`, through EB6's session cache and stream iterator. One stream is one session, its interactions chained in a fresh random order each epoch, with one random "her" per stream per epoch.
- Selection on `eval_disjoint` dev; test on `eval_disjoint` test and `v3_split`.
- Other dyadic face-and-voice corpora count only if the operator extracts them with the same pipeline (training/data/). No data was opened for this design.

### 2.2 The harness v2 and v3 amendments, as this design meets them

| Amendment | Here |
|---|---|
| v2: only live streams in the state | Y, write targets, ε and values use the 68 live channels. Offline speech, onsets and words only in the loss |
| v2: gap step has presence 0; held content over a gap moves by a learned rate or a configuration, never by operation order | Gap (sub)steps: presence 0, no births, no late writes. **Rates held at their pre-gap values** across all substeps, so with replay writing nothing, n substeps compose exactly into one step (stabilised forgetting composes in δt; private check: 7·10⁻¹⁶). What substeps add is only replay and its consequences |
| v2: delayed or stored futures cut at interaction end | `lived` masks every bin beyond j's interaction, for read values, late writes and replay targets alike |
| v2: no sampled noise on the state path | Keys, addresses, evidence, writes and the ring are deterministic. The only sample is the harness's code z |
| v2: checkpointing where state is a matrix | Every 25 steps; inside `regrad` every 10 (§2.6) |
| v2: H1, H3, H4, H5 | H1: o^● through a horizon gate, reported with and without it. H3: `history` and `lived`, both in the leak test. H4: bins to 60 s. H5: L = 600 for the candidate, every arm and the GRU; the 1,208-step two-boundary run paired |
| **v3: one absence distribution** | δt_gap = 0 with probability 0.1, otherwise log-uniform on [10 s, 1 day], for this design, every arm and every baseline; gap flag and log δt given; carry gain reported per gap decade |
| **v3: each candidate reported with its extra term off, against the GRU** | Two extras here: his seat's L_○ and the state-read likelihood α_s. One run with both off (α_s = 0, L_○ off) against the GRU; nesting arms carry the same extras as the main line (A6's frozen certainty gives σ² = Σ p_k λ_c⁻¹ + mixture term, so it can) |
| **v3: one named live source per channel of her stream** | §2.7 |
| **v3: her synthesized voice leaking into his microphone** | §2.7, in the Mac parity check |
| **v3: how slow rates get gradient under 60-s truncation** | §2.5 |
| **v3: jitter closes zero, one or two bins in a step** | §2.4 |
| **v3: one map layout for ED1–ED3** | §1.1 |

### 2.3 Objective: EB6's formula 2, plus two logged extras

  L = L_pred + β Σ_d max(λ_fb, KL_d) − α · InfoNCE(real run only) + L_○ + α_s · L_state

- **L_pred**: the masked likelihood of both people at continuous horizons to 30 s from her seat's code, with the H1 skip. The comparison uses L_pred only.
- **L_○** (EC2's): the same head on his seat's read [o^○; κ^○; c^○], scored on [his; her]. Logged separately.
- **L_state** (EC6's): the Gaussian likelihood of the state read itself, per row and bin, against what followed: Σ_{t,b} masked [½ log 2π(v^●_{t,b} + v_irr) + (Y_{t+e_h} − o^●_{t,b})² / 2(v^●_{t,b} + v_irr)], normalised per bin, α_s = 1. Its target is exactly what line (2) will later write against the present moment.
- **There is no term for the map, the ring, replay or certainty.** They are trained only by how they change later forecasts and the calibration of the state read.

**Why L_state matters to the join, and why it is the guard's teacher.** The read's spread comes from Σ̄ (columns) and from the disagreement between episodes and columns (the mixture term). L_state is lowest when that spread matches the read's actual squared error. If replay inflates certainty, Σ̄ shrinks below the error and L_state rises. So the loss itself pays for every confident association that is wrong, and the gradient reaches ν_d, β^R, ς and the replay query. In EC2 nothing tied the map's write gain to the read's calibration; in EC6 nothing could re-certify. Here one number, Λ, sets the gain, the lifetime, the column's standing in the read and the read's spread.

### 2.4 Jitter: the closing rule (CCEC2 F7; harness v3)

- **Rule.** At step t, every ring moment j with T_{t−1} < T_j + e_h ≤ T_t closes bin h. All of them write at t, each with its own address. None is deferred, so no backlog forms and no ring index can be overwritten while waiting (CCEC2 EC1-S2's silent misalignment cannot occur).
- **Zero closings** (the step after a closing that came early): no late writer for that bin; nothing doubles in the next step.
- **Two or three closings** (after one or two consecutive jitter drops; decimation switches only at chunk starts, and a chunk's first moments close only inside it): the late share of the bin is split by lived time, ω = g · β^L · w_j / W^{close}, so the step's evidence is what a regular step of the same δt carries (g is ZOH in δt). The bound Σ_j ω ≤ g holds exactly.
- **Stability does not depend on the split.** The pooled denominator keeps the write non-reflecting for any number of writers (§0.2). The split is for evidence conservation.
- Padding: 3 per bin, so the late-writer tensor is [B, 7, 3]. A fourth closing is impossible inside one interaction at the sampled rates (δt ≤ 0.3 s with at most two consecutive 2 % drops is ≤ 0.9 s, against births every ≥ 0.1·k s); the iterator asserts it.

### 2.5 How slow rates get gradient under 60-s truncation (harness v3)

- **Inside a chunk,** a rate r enters ρ = e^{−r δt} at every step; its gradient is −δt ρ times the sensitivity of later reads within the chunk. For an hour-scale rate that is small and nearly linear: within 60 s, slow rates are almost unidentified (CCEC2 F5).
- **Across a gap inside a chunk,** ρ_gap = e^{−r δt_gap} with δt_gap up to a day. The reads after the gap depend on it strongly, so **gap steps are the main lever on slow rates.** Each stream's first chunk starts at a random offset, so gaps fall inside chunks at random positions (EC2's recipe kept), and about a fifth of the main runs' gaps sit at least 30 s from a chunk boundary on both sides.
- **Certainty is a second route.** A slow slot's certainty Λ, carried in the (detached) state, sets the gain and the mean's relaxation of every later step. So what a slow rate did before the chunk is visible in the chunk's state, though its gradient is not.
- **What the data cannot fix.** The gap is sampled, not measured (the real interval between Seamless interactions is not released). The rates learn how much of earlier interactions with this partner helps under a sampled clock, not how fast real absence erodes it. Beyond about a session the rates are extrapolation, which is why `absence_clock`, `certainty_bounds` and `partner_drain` are configurations.
- **Reported:** learned rates against their initialisation, per row group and slot, and the paired 1,208-step run (two boundaries on a quarter of batches).

### 2.6 Recipe and memory budget

**Gradient budget (CCEC2 EC2-S1).**
- `regrad` re-encodes with gradient only (a) the top 16 read entries per seat (of the 128 in the read set), (b) every writer (late, ≤ 21; replayed, R = 8), and (c) the replay candidates' keys inside the top-R softmax. The rest of the read set enters with values (data, no gradient needed) and logits computed without gradient, the same straight-through that top-k selection already uses.
- φ's activations in bf16; checkpoint every 10 steps inside `regrad`.
- Episodes born before the current chunk are re-encoded from `history` codes that are **detached from E_in** (CCEC2 EC2-m1): φ gets gradient from old episodes, E_in only from episodes born inside the chunk. Arm `regrad_ein`: re-run E_in on the raw history frames (≈ 1.3 × φ's cost).
- At each chunk start, all live ring entries are re-encoded without gradient (≤ 25 k windows × 0.3 M MACs per stream).

**Memory at B = 64, L = 600, checkpoint every 25 steps (arithmetic from the shapes; not measured):**

| Item | Per stream-step | Total |
|---|---|---|
| map step saved for backward: M̄, Λ̄, the numerator, M, Λ and the gain operands (≈ 6PK fp32) | ≈ 2.9 MB | |
| read: gathered values of 2 × 128 episodes × 952 rows (bf16) and softmax weights | ≈ 0.5 MB | |
| `regrad` activations: 32 read + ≈ 15 writer windows × ≈ 12 KB (bf16) (≤ 61 windows worst case: 0.7 MB) | ≈ 0.6 MB | |
| **per stream-step** | **≈ 4.0 MB** (4.2 worst) | |
| one recomputed segment: 64 × 25 × 4.0 MB | | ≈ 6.4 GB |
| segment-boundary states (M, Λ, rates, fast present ≈ 1 MB) × 24 × 64 | | ≈ 1.5 GB |
| ring metadata, key cache and history codes resident for re-encoding (whole-session ring, ≈ 25 MB per stream) | | ≈ 1.5 GB |
| harness head and decoder activations (4 horizons), backward transients, workspace | | ≈ 2.5 GB |
| **peak, L = 600** | | **≈ 12 GB** |
| **peak, paired L = 1,208** (49 boundaries) | | **≈ 13.5 GB** |

This fits one 24-GB card at B = 64. B = 128 would be ≈ 22 GB and is not advised. The figure is in CCEC2's post-repair range for EC2 (8–10 GB) plus EC6's map state (≈ 7.5 GB at P = 910 there, of which most is shared with what EC2 already counted).

**Throughput (estimate).** EB6's ≈ 1.0·10⁸ processed steps per epoch at B = 64 is ≈ 1.6·10⁶ sequential steps. At 5–11 ms per fused step (`torch.compile` and CUDA graphs per chunk, CCEC2 F6; the clip of EC2 is gone, so no WY form is lost that was not already lost; the pooled step is elementwise plus four contractions) that is **≈ 2.5–5 h per epoch.** Arm A1′ trains as one masked-attention layer per session at ≈ 0.3–0.7 h per epoch.

**Other recipe items.**
- **Batch:** B = 64 streams, one "her" each.
- **Truncation:** L = 600 for J-C, every arm and the GRU (H5); state (ring, M, Λ, rates, fast present) carried detached across chunks; random first-chunk offsets.
- **Gap substeps:** n_gap sampled {0, 1, 8, 32} per gap, log(1 + n_gap) in u. n_gap = 0 is one forgetting step with no replay.
- **Store loss:** ψ ∈ {0, 0.1, 0.25, 0.5, 1} per stream; at each interaction start after the first, the ring is cleared with probability ψ after the gap's replay substeps; ψ in u. **Arm `psi_decoupled`** (CCEC3 EC2-m2): the ψ given to the context is drawn independently of the clearing applied, so persistence and consolidation pressure can be set apart.
- **Capacity:** `ring_seconds` ∈ {∞, 409.6 s, 60 s} per stream, code in u.
- **`keep_singular`:** per stream, unset (p = 0.5) or on (level at the stream's running 99.9th percentile of age-free standing, N_keep = 64), code in u. Under the 60-s ring, kept entries are the only exact moments older than a minute, so the trained weights have seen them.
- **`innovation_bound` draw** (one per stream, the cap and the clip together, CCEC3 G1): off (ν_cap = ∞, data clip ∞ with QC-flagged frames as presence 0, ς_min numerical 10⁻⁴) | loose (8, 8 SD, 0.01) | mid (3, 4 SD, 0.05) | tight (1, 2 SD, 0.25), with probabilities (0.25 each); code in u; clipped share logged per channel.
- **`certainty_bounds`:** r_min ∈ {0, 1/h, 1/10 min} per stream (CCEC2 EC6-S1), in u.
- **Write factors:** `self_write` ∈ [0, 1] uniform; `k4_write` per group (face, head, voice, words) ∈ {0, ½, 1}; `k4_reading` as EB6 (as trained 0.5, condition-only 0.25, shadow 0.25). All in u.
- **Frame-rate dropout and jitter:** EB6 §4, the same seed for every entrant.
- **Optimiser:** AdamW, lr from the gate ({10⁻³, 3·10⁻⁴}), cosine decay, 1,000 warm-up steps, weight decay 0.01 (not on W₀, Λ₀, b_k, column keys), clip 1.0. bf16 matrix products; fp32 M, Λ, reciprocals, the denominator and logits.
- **Initialisation (initialisations, not laws):** W₀ columns from k-means of train-split lived futures (operator's phase 0), column keys random on a sphere of radius 2; Λ₀ = 1 (prior SD of one feature SD); ς ≈ 1; **slot forgetting lifetimes log-spaced over 1–60 s** (CCEC2 EC6-S1: short, and training lengthens them), row biases over 1 min–1 h; ν = 4, ν_d = 1; ζ_b = ½; g per row group ≈ 1/(bin width in frames); β^R = 0.5; κ_j so episode lifetimes span 10 s–10 h; born standing −3 relative to a matching column; Γ, γ floors 0.1, ceilings 10.
- **Curriculum:** (1) single interactions; (2) chained streams with store loss, capacity, `keep_singular`, n_gap and the gap law on from the first chained step.

**Learnability gate** (EB6 §6.4: 2 % of sessions, 2 GPU-hours, beside the GRU and arms A1, A2, A6). "Alive" requires all of:
- κ per block stuck at neither 0 nor 1;
- **median gain on touched entries ≥ 1/100 over the longest chained stream** (no wind-down; CCEC2 EC6-S1);
- coverage of the state read's 68 % interval within 55–80 %;
- **replay's share of (Λ − Λ₀)** strictly between 0 and 0.9 (neither unused nor dominant);
- a gain after store loss.

Logged every 1,000 steps: κ per block; entropies of χ and of addresses; column usage; support size of addresses; the distribution of log(Λ/Λ₀); the share of Λ − Λ₀ from replay; the share of writers at ς_min; ν, ν_d per row group; ρ against ϵ̄^{slot}; gradient norms on W_r, h_g, h_β, a^{slot}; wall time.

### 2.7 Her side live, and the bleed check (harness v3; CCEC2 F3, F4)

One named live source for each channel of her stream:

| Her channel | Live source |
|---|---|
| `face_bs` (52), face presence | the renderer's ARKit weights as sent to her face, aggregated to 100 ms by EB6's `aggregate` drop mode; presence 1 while rendered |
| `head_deg`, `head_xyz` | the renderer's head pose, same aggregation |
| `voice` (9, including `vad_live`) | engine/boundary/voice.frames run on her Kokoro TTS output |
| Mimi codes | rustymimi run on her Kokoro TTS output (PyTorch/rustymimi parity to be measured, spec M7) |
| `stt_word_emits` | the live recogniser run on her Kokoro TTS output, the same code path as his |
| live text | her released text, embedded at its word-emission times |

**Bleed check** added to the Mac parity check: with only her voice playing through the speakers and him silent, measure his `vad_live`, voice columns and Mimi codes. Seamless audio is bleed-denoised, so any leak is a live-only input the operation never saw. No design change; the result decides whether echo cancellation is required before any live claim.

---

## 3. What the map converges to, what replay does to it, and the guard

### 3.1 The map

Take one row p, with slowly varying gates and stationary data, and **one-hot addresses** (where the pooled step and the mean-field certainty are exact). Then lines (2)–(3) are exactly the information form, η = Λ ⊙ M:
- η_t = ρ η_{t−1} + (1 − ρ) Λ₀ W₀ + Σ_j π_j Y_j a_j, Λ_t = ρ Λ_{t−1} + (1 − ρ) Λ₀ + Σ_j π_j a_j².
- With a forgetting rate a and an evidence rate ε_k (expected Σ_j π_j a_{jk}² per second) per slot, the stationary point is

  **M*_{pk} = (a Λ₀ W₀ + ε_k Ȳ_{pk}) / (a Λ₀ + ε_k),  Λ*_{pk} = Λ₀ + ε_k / a,**

  where Ȳ_{pk} is the evidence-weighted mean of the lived futures written into slot k. **The map is a precision-weighted average of the population and her lived futures; the ridge penalty is Λ₀ times forgetting over evidence; certainty counts the evidence held per unit forgetting.**
- **The write measure** is ν_p(j) ∝ g_p [β^L_p · (lived time of j) + β^R_p · χ̄_j] · w̄^{conf}_j · w̄^{drift}_j / ς_p. Living writes uniformly over lived time; replay over-weights the slice the replay query learns; the confirmation weight down-weights moments that contradict the map; the drift weight down-weights replays the map already holds. With β^R = 0 this is ED1's certainty setting (EC6) on her writes; with β^L = 0 it is CCEB1's "ρ̄-weighted regression of lived futures" for EB4, now with certainty.
- For spread addresses the mean is the pooled approximation and the certainty the mean-field diagonal; the statement above is the one-hot limit, and the intermediate case is described, not derived (CCEC1 EC2-m3).

### 3.2 What replay does that a late write cannot

- **A late write** is evidence about a moment at the time its future closes. Its certainty then decays at the association's rate, and the mean relaxes toward W₀ in proportion to the certainty lost: with Λ(0) = c Λ₀ and no further evidence, the deviation decays as c e^{−at}/(1 + (c − 1)e^{−at}) (EC6's curve).
- **A replay** of the same moment later, chosen by the replay query, re-adds evidence. Its mean correction is toward the moment's lived future, and its certainty raises the association again, which restarts the plateau of that curve. **Replay during an absence (gap substeps) is therefore consolidation in the precise sense: what is re-written is both restored and held longer.**
- **What replay cannot do:** re-certify a moment whose future equals the population's (its drift ε̃ stays near 0 because M̄ relaxes toward W₀ = what it showed). Living (late writes, with the confirmation weight) can. This is the cost of the guard, and `replay_evidence = full` is the arm that removes it.

### 3.3 The guard against repeated replay inflating certainty

Replaying a moment is pseudo-evidence: its evidence was counted when its bins closed. Five things, each learned or structural, none a fixed cap on a moment:

1. **Evidence conservation per step** (structural). Σ_j ω_{t,j,p} ≤ g ≤ 1: however many replays, a row gains at most one step's share of evidence per step. Replay cannot certify faster than living would.
2. **The drift weight** (learned form; ν_d per row group). w^{drift} = ε̃²/(ν_d + ε̃²): a replay adds evidence in proportion to how far the map has drifted from what the moment showed, measured in units of the map's own predictive spread. Repeated replay of a moment the map already holds adds almost nothing; a moment whose trace has relaxed toward the population is restored. ν_d → 0 recovers the naive join (every replay full evidence); ν_d → ∞ gives replay that moves means but adds no certainty.
   - Private check (not evidence; one slot, one moment replayed every step, no data): with forgetting 0.999 per step, naive replay drives the slot's certainty to ≈ 490 Λ₀, above what fresh, noisy confirmations every step give (≈ 420 Λ₀); with the drift weight (ν_d = 1) it settles at ≈ 10 Λ₀. Without forgetting, naive replay grows linearly in the number of replays and the drift-weighted form sublinearly (≈ 4, 24, 114 Λ₀ after 10, 10³, 10⁵ replays).
3. **The confirmation weight** applies to replays too, so a replayed moment that contradicts a confident association adds little.
4. **Forgetting** bounds everything: Λ ≤ Λ₀ + 1/(ς_min (1 − ρ_max)), with ρ_max from r_min.
5. **The state-read likelihood** (§2.3) penalises overconfidence directly, so ν_d, β^R and the replay query are trained against inflation, not only by the forecast.

**Logged:** the share of (Λ − Λ₀) contributed by replay, per row group; the entropy of χ; the number of distinct episodes replayed per 1,000 steps. **Arms:** `replay_evidence ∈ {drift (default), full, mean_only}`.

### 3.4 The read

Per block, o is a convex combination of a Nadaraya–Watson estimate over the ring and the map's columns, in proportions κ and 1 − κ. Its spread v = Σ_i p_i (V_i − o)² + Σ_k p_k Σ̄_{k} is the mixture variance: disagreement between remembered moments and consolidated columns, plus the columns' own uncertainty. A familiar context with confident columns is read narrowly; a new one, or one where a recent moment contradicts the map, is read widely.

---

## 4. Why this objective makes her state carry what the Principles ask

- **A state that persists and is learned by living (Goal; Long-term goal).** With θ frozen live, the ring, the map and its certainty keep changing her. The loss lowers NLL on later interactions under store loss or a short ring only if late writes and replay moved what mattered into the map, with enough certainty to survive the gap.
- **Two learned answers to "what lasts", in one operation and separable by arms:** which moments are re-written (replay; A5, A3) and how firmly each association is held (certainty; A6, A8). The size answer (yield) is the A8 arm at equal state.
- **Recall at the richness of attention, with calibrated competition.** The present selects exact lived futures and consolidated ones per horizon; a column's weight in that competition grows with the evidence it holds.
- **Him through her own life (Principle 3).** His seat reads her ring and map with her weights; values are what followed her moments, her first. Mirroring may be learned or not (D171).
- **Her output head is a habit prior (EB6 §1.2).** W₀, Λ₀ and the decoder hold the population's π₀. What living rewrites is named: the ring, M − W₀, and Λ − Λ₀.
- **"Never written" against "written and confirmed equal to the population"** (Λ − Λ₀ against M − W₀), EC6's distinction, is kept: the map can know that this partner is like the population, and the read shows it as a narrow spread.
- **Nothing is named (2026-12-13 rule; Principle 2).** No term names a situation, an act or an emotion. Bins, blocks and channel groups are horizons and sensor groups.
- **Affect reads are reads of the operation (X3 C4), driving nothing:** κ per block; the read's spread v; the information gained per frame ½ Σ log(Λ_t ⊘ Λ̄_t) (the map's Bayesian surprise); the information lost to forgetting over an absence; the share of certainty restored by replay; ‖ε_t‖.
- **Homeostasis (Principle 6).** Nothing about him is maximised; every term is a proper score or a discrimination of his real future.
- **What the objective cannot give.** Rates beyond about a session (§2.5). Satiation and need: Seamless has no body block.

---

## 5. Comparison with existing operations

| Operation | Shared | What ED3 does that it does not |
|---|---|---|
| **Softmax attention** | (1) is masked softmax attention with a quadratic feature map, per-key time slope (Forgetting-Transformer-like), per-bin causal offsets. With 𝒦 = ∅ it is one layer of EB6's whole-session Transformer with future values | Values are futures that fill in, so one hop does what an induction circuit does in two layers. K items in the same softmax are written state whose standing and spread come from their certainty. Live cost is bounded by the ring and K |
| **SSMs (S4, Mamba), LRU** | Per-entry ZOH decay exact in δt | A fixed state cannot recall arbitrary past items (Zoology); the ring can. The decay here depends on the entry's own certainty (the mean relaxes by lost certainty), so the transition is nonlinear in the state |
| **Linear attention, DeltaNet, Gated DeltaNet** | (2) is a delta rule on a matrix memory, error against the decayed map | Gain per association from its own evidence history, not one β per key; forgetting toward a prior with certainty-stretched lifetimes; writes late (per horizon, when the future is known) and again by content-chosen replay. Gated DeltaNet is the arm A6 (certainty frozen) without store and replay |
| **Test-time regression (TTT, Titans, Longhorn, Mesa / MesaNet)** | An online regression inside the forward pass | Second-order step with a per-association curvature that is state; reads a spread. Titans' memory-as-context also attends over a window and a memory, but writes in stream order by a surprise gradient; here the memory is written late and by replay, and competes column by column. The `mean_form = info` arm is a diagonal Mesa layer with replayed observations |
| **Kalman Delta Networks (Bui, Huang and Ying 2026)**; **Kalman Linear Attention (Shaj et al. 2026)** | A Kalman gain on a delta-rule memory (KDN); a diagonal precision recursion with a precision-dependent forget gate (KLA) | Per-association certainty (KDN's covariance is per key channel, shared across values); forgetting toward a population prior (KDN-type process noise is the arm `forget_form = drift`); writers that are lived futures, late and replayed; replay that re-adds evidence under a drift weight. KLA binds keys to values in its state-expanded form and trains variances by an NLL (CCEC1 EC6-m3, corrected here); it has no store and no replay |
| **GRU, LSTM, sLSTM** | The present context depends on the previous read | No exact episodes; no per-binding confidence |
| **NTM, DNC** | Content addressing | Episodes are never edited (values are recorded); only the map is written. DNC's usage is a per-slot scalar deciding allocation; Λ is per association and decides gain, lifetime, standing and spread |
| **Memorizing Transformers, kNN-LM, NEC** | An external store read by top-k; NEC's values are outcomes | Their retention is FIFO or LRU and nothing consolidates; here standing is learned and a certainty-bearing map learns from the store |
| **Compressive Transformer, Infini-attention** | Exact local memory plus a compressed one | Transfer there is at eviction, in order (arm A5′); here by late writes and learned replay at any time, including input-free gap steps |
| **Complementary learning systems, MbPA, MERLIN, prioritised replay; EWC, online EWC, SI** | Fast store and slow learner with replay; importance-weighted consolidation | The slow learner is a state, so consolidation runs live with θ frozen. Line (3) with Λ₀ = 0 is online EWC's running Fisher per association, and replay adds Fisher for re-presented data (which EWC forbids as double counting; the drift weight is the learned answer). Mattar and Daw's gain × need is expressible by the replay logit, not set |

**What ED3 can represent or learn that none of these does alone, and that neither EC2 nor EC6 does alone:**
- an exact lived moment and a certainty-weighted consolidated expectation competing per horizon, with the column's weight set by its evidence;
- replay that raises an association's certainty after the fact, so that what is re-written during an absence is held longer, without certifying what the map already holds;
- a read spread that separates "a remembered moment disagrees with my consolidated expectation" from "my consolidated expectation is itself uncertain".

**What it is not.** It is not more expressive than a whole-session Transformer with future-valued attention (the upper bound). Its claim is an inductive bias: bounded live cost, learned consolidation, calibrated persistence, trainable on scarce two-person data.

---

## 6. Ingredients (cited to the X-files) and what was left out

| Ingredient | X-file (reports) | Where |
|---|---|---|
| Episodic store whose values are what followed, filled per bin | X1 S8 (R22 A8, R25 C10, R27 Fx2, R31 J4) | V_j, per-bin offsets in (1) |
| Records with keys recomputed under the current encoder; pointers into the stream | X3 A7 (R111 DI3, R112 DJ1) | ring entries, e_j |
| Evidential records with per-coordinate precision | X3 A1 (R77 CA1, R78, R80) | Γ_j (key precision), kin |
| Memory carrying its own uncertainty; diagonal Kalman step with a certainty floor | X1 U10 (R27 Fn5, R30 H6, R23 F7, R24 B3; CF4) | Λ, lines (2)–(3); the floor is Λ₀ |
| Evidence-counted gain: fast into uncertain slots, slow into well-evidenced ones | X3 B2 (R77 CA1, R78 CB1, R85 CI1) | the Kalman gain, per association |
| Matrix fast-weight state written by a delta rule | X3 A3 (R79 CC5, R80 CD4) | (2) |
| Consolidation, fast to slow transfer | X2 I19 (R52 AD3, R53 AE2, R46 X1) | replay re-adding evidence; kin (the gate is learned replay and certainty, not ‖ΔW_fast‖) |
| Forgetting in the variance | kin to X3 B6 (R86 CJ6, R87 CK6) | Λ relaxes to Λ₀; means move in proportion to lost certainty |
| Learned forgetting hazards, log-spaced | X3 B5 (R77 CA1, R78 CB2, R81 CE2) | κ_j; ρ per row group and slot |
| Bounded influence (Student-t) | X3 B11 (R88, R89) | confirmation weight; `innovation_bound` |
| Event-gated write by innovation | X3 B1 (R123–R125); X2 I9 (R35, R39) | normalised innovation in evidence, standing and ρ |
| Conserved competition for capacity | X2 I12 (R39 Q3, R43 U3) | one softmax per block; Σω ≤ g |
| Elapsed-time step; a gap is one or more steps | X3 B7 (R79, R80 CD4, R122–R124) | ZOH gains, stabilised forgetting, held rates |
| Presence as missing data | X3 B8 (R77 CA1, R120 DR1) | block masks; evidence 0 |
| Births at zero weight | kin to X3 B13 (R119 DQ1, R123 DU2) | each bin of a new episode absent from that bin's read until lived; a new partner at (W₀, Λ₀) |
| One law in two seats | X2 I2; X1 S2; X3 A8 | seats ●, ○ with tied weights |
| Population slow weights plus per-person fast state | X2 I5 (R53 AE1, R54 AF1); X3 D4 | (W₀, Λ₀) against ring, M − W₀, Λ − Λ₀ |
| Own acts as known inputs | X3 B3 (R81, R124, R125) | `self_write` |
| Act residual | X2 I28 (R35, R36) | ε_t in the context |
| Predict what comes next for both; bottleneck; contrast on the real run | X2 I32, I31; X3 D1, D2, D3; X1 T1 | EB6's loss |
| Affect as reads of the operation | X3 C4 (R89 CM6, R112 DJ1) | §4 reads |
| Need keys a read, never shifts a mean | X3 D6; X2 I23 | `need_query` on q^● and q^ρ (off) |

**From outside the X-files:** stabilised forgetting (Kulhavý 1987; Kulhavý and Zarrop 1993); the Student-t measurement model (Agamennoni, Nieto and Nebot 2012; Roth et al. 2013); Kalman Delta Networks; Kalman Linear Attention; Mesa and MesaNet; EWC, online EWC, SI. All as cited and checked by CCEC1 for EC6; none re-read for this file.

**Left out, and why:**
- **The yield** (EC2's line 3): a fourth assignment beside certainty. It is the A8 arm at equal state.
- **EB4's learned eviction and replay count:** the ring is FIFO with `keep_singular`; R_j's collapse loop stays gone. A7 restores them.
- **A full or low-rank covariance per row:** 952 × 128² numbers per stream.
- **A volatility level** (an HGF tier): a fourth line; the slot-rate head reading ϵ̄^{slot} takes its role as a learnable function.
- **Per-episode bookkeeping of evidence already granted** (exact non-double-counting): it would change a ring entry at every replay, a further state assignment. The drift weight reads the same information from the map.
- **Reconsolidation of episodes, mixtures per association, momentum, a present-state SSM:** as in EC2 and EC6.
- **Hand laws, named situations, certificates.**

---

## 7. Forward pass (pseudo-code, 30 lines)

```python
# B streams; seats ●,○ + replay; ring N (lived seconds, FIFO + keep_singular); K=128; P=952=[2,7,68]; G=42; d=32; R=8; J<=21+R
def step(e_in, dt, u, gap, st, hist, lived):                        # e_in [B,2,128]; u [B,22]; st.rate [B,P]+[B,K] from t-1
    rho = exp(-dt[:, None, None] * st.rate)                          # [B,P,K]; rates held over gap substeps
    Lb = rho*st.L + (1-rho)*L0; Mb = W0 + rho*st.L/Lb*(st.M - W0); Sb = 1/Lb          # forgetting (underbraced in (2))
    e = phi(hist.window(st.t, e_in)); c = mlp_c(cat(e, Wo(st.read), st.eps, u, -1))  # [B,2,256]
    q, gq, qr = c @ Wq.T, floor_sig(c @ Wg.T), c[:, 0] @ Wr.T       # [B,2,32] x2, [B,32]
    kE, GE, bE = st.ring.codes(hist, phi, Wk, WG, stand, st.T)      # [B,N,32] x2, [B,N]; current θ, no grad
    lE = -.5*maha(q, gq, kE, GE) + bE[:, None]                      # [B,2,N] one matmul of quadratic features
    bK = cG*.5*log(GK).sum(-1) + bK0 + zeta[:, None]*blockmean(log(Lb/L0))           # [B,G,K] certainty standing
    lK = -.5*maha(q, gq, Kc, GK)[:, :, None] + bK[:, None]          # [B,2,G,K]
    Jr = cat(topk_in(lE, st.ring.settled, 64), topk_in(lE, st.ring.filling, 64), -1)  # [B,2,128] read set
    Yr, mr = lived(st.ring.tau.gather(Jr), st.T, k4=u.k4_read)      # [B,2,128,P], block masks [B,2,128,G]
    o, o2, kap = block_softmax(regrad(lE, Jr, top=16), Yr, mr, lK, Mb, Sb)           # eq (1): [B,2,P] x2, [B,2,G]
    jl, wl = st.ring.closing(st.T, dt, bin_end)                     # [B,7,3] closing moments (-1 pad), lived-time shares
    lr = -.5*maha(qr, 1, kE, GE) + bE; lr = lr.masked_fill(isin(jl), -inf)           # closers excluded from replay
    jr = lr.topk(R).indices; chi = softmax(regrad(lr, jr), -1)      # [B,R] replay weights
    Jw = cat(jl.flatten(1), jr, -1)                                 # [B,J] writers
    A = sparsemax(addr_logits(regrad(kE, Jw), Kc, GK) / T)          # [B,J,K] addresses, exact zeros
    Y, m = lived(st.ring.tau.gather(Jw), st.T, rows=True, late=jl)  # [B,P,J] targets; m: lived, present, own bin for late
    g, bL, bR, vs, nu, nud = heads(c[:, 0], dt, u)                   # [B,P] each (row groups broadcast); vs >= ς_min
    E = Y - einsum('bpk,bjk->bpj', Mb, A); s = einsum('bpk,bjk->bpj', Sb, A*A)        # innovations, prior var along a_j
    et2 = E**2 / (s + vs[..., None])                                # normalised innovation²
    om = g[..., None] * cat(bL[..., None]*binrows(wl), bR[..., None]*chi[:, None], -1)  # shares, Σ_j ≤ g
    w = (nu+1)[..., None]/(nu[..., None]+et2) * cat(ones(late), et2[..., -R:]/(nud[..., None]+et2[..., -R:]), -1)
    Pi = row_factors(u)[..., None] * m * om * w * bound(u, et2) / vs[..., None]       # [B,P,J] evidence
    M = Mb + Sb * einsum('bpj,bjk->bpk', Pi*E, A) / (1 + (Pi*s).sum(-1, keepdim=True))  # eq (2)
    L = Lb + einsum('bpj,bjk->bpk', Pi, A*A)                        # eq (3)
    rate = st.rate if gap else rates(c, slot_innov(et2, A), u.r_min)                  # for t+1
    ring = st.ring if gap else st.ring.push(st.t, st.T, dt, bin0_innov(E, s, vs)).evict(u.keep_singular)
    return readout(o, o2, kap, c), st.replace(M=M, L=L, rate=rate, ring=ring, read=(o, o2, kap), t=st.t+1, T=st.T+dt)
```

Notes.
- `regrad(x, idx)` recomputes the selected episodes' codes with gradient (φ on their windows); for the read only the top 16 per seat, for writers all. Forward values are unchanged.
- At a gap, the step is called n_gap times with δt/n_gap and `gap = 1`: no birth, no late writers (`closing` returns −1, since interaction-end masks cover every unclosed bin), rates held, reads and replay run. With n_gap = 0, only the forgetting step is applied.
- `bound(u, et2)` is the operator's `innovation_bound` (ν_cap on the Student-t form); the data clip is applied by `lived` at the same draw.
- At `reset`: ring emptied, M = W₀, Λ = Λ₀, rates at their biases, read = 0. Store loss (ψ) empties the ring only (kept entries too, since a restart without a persisted store loses them).

---

## 8. Baselines, arms, decision rule, predictions

**Arms (each a configuration of the same code; parameters ± the removed ones):**

| Arm | Setting | What it is |
|---|---|---|
| **A0 J-C** | default | this file |
| **A1 store-only** | g ≡ 0, so M ≡ W₀, Λ ≡ Λ₀ | **EB2's central claim in EB2's masked-attention form:** per-bin offsets, Mahalanobis logits with floored precisions, per-key hazard on clock time, coverage, values = lived futures; columns are learned constant items (their certainty standing constant) |
| **A1′ store-only, attention form** | A1 with the read feedback off (c without the previous read) | one masked-attention layer trained over each whole session with a FlashAttention-type kernel; exactly one layer of EB6's whole-session Transformer with future values. **A1′ against the whole-session Transformer decides EB2's claim on its own** (values are futures) |
| **A2 map-only** | episodes out of the read; ring = `reach`; β^R ≡ 0 | **ED1's certainty setting** (EC6 in the shared layout) with her-order writes and stream keys; with `key_source = context` and `his_order_births` it is that setting exactly up to pooling against EC6's 2 × 2 solve |
| **A3 map + replay, no episodic read** | episodes out of the read; ring sampled as main | does replay help the map when episodes are never read? |
| **A4 replay without certainty** | `replay_evidence = mean_only` | replay moves means but adds no certainty: "replay raises certainty after the fact" removed |
| **A4′ naive J-C** | `replay_evidence = full` (ν_d ≡ 0) | the join without the guard |
| **A5 content-free replay** | χ uniform over the ring | does *which* moment is replayed matter? |
| **A5′ transfer at eviction** | replay = the entry leaving the ring | Compressive Transformer / Infini-attention style |
| **A6 certainty frozen** | Λ ≡ λ_c (line 3 off) | the store-and-map with a normalised-LMS map: Gated-DeltaNet-like with lived-future rows, store and replay. **The nesting baseline for "certainty decides"** |
| **A7 EB4 original** | learned eviction, R_j in standing, no certainty, no yield | what the FIFO ring costs |
| **A8 EC2 repaired** | second state = S (ED1's yield flag) in place of Λ, with sparsemax addresses, held gap rates, the F7 split and the `regrad` budget | **size against certainty, with the store and replay on, at equal state** |
| **A9 low-dimensional** (CCEC3 G4) | K = 8, `ring_seconds` = 60 | brief.md's low-dimensional version |

Further arms (not decisive): `cov_form = moment` (forward-KL projection: Λ_new,k = 1/(Σ̄_k − G Σ̄_k² Σ_j π_j a_{jk}²), calibrated rather than overconfident under spread addresses; CCEC1 EC6-m1); `pool = sequential`; `mean_form = info` with top-1 addresses; `address_map = softmax`; `gain_norm = linf` (evidence divided by ‖a_j‖∞, ED1's setting; off by default here because the mean-field diagonal already accounts a spread write as less evidence per slot, which is the posterior's own accounting); `forget_form = drift` (KDN-type process noise: mean decays at ρ regardless of certainty); `key_source = context`; `his_order_births`; `clock` (EC2's input-set scan inside φ); `psi_decoupled`; `regrad_ein`.

**External baselines (EB6 §5.3, under harness v3):** GRU, Mamba-2, Gated DeltaNet (general), the whole-session Transformer (or EC5's N-full, if the harness adopts it), the Transformer-XL control, and the floors (his stream removed, shifted by 30 s, interactions reset).

**Metrics (EB6 §6.1, plus):** L_pred by group, person and horizon bin; by interaction index k; carry gain per gap decade; under store loss (ψ = 1 at evaluation) and `ring_seconds` = 60; the contingency gap; the top-64 truncation error of (1); **calibration of the state read** (coverage and PIT per bin); κ per bin against k; the share of certainty from replay; the distribution of log(Λ/Λ₀).

**Decision rule (pre-registered).**
- J-C counts only if it beats **both A1 and A2** on L_pred at 2–30 s, k ≥ 2, under store loss or the 60-s ring, by more than twice the seed SD and the bootstrap half-width. Otherwise it is scored as whichever arm wins.
- **Certainty claims** need a win over A6 (frozen) on the same slice or on state-read calibration at equal NLL; **"certainty rather than size"** needs a win over A8 at equal state; if A8 wins, the join's certainty half is dropped and the record carries EC2 repaired.
- **"Replay raises certainty after the fact"** needs a win over A4 on NLL or calibration in the first minutes after a gap with n_gap ≥ 8; **the guard** needs a win over A4′ on calibration.
- **Content replay** needs a win over A5 and A3.
- **EB2's claim** is decided by A1′ against the whole-session Transformer.
- Each claim is also reported with L_○ and L_state off, against the GRU (harness v3).

**Ablation predictions (Principle 5), written before any training:**

| Removed or changed | Predicted change |
|---|---|
| A1 (no map writes) | Little change within a session with ψ = 0 and an infinite ring. Under store loss or the 60-s ring, NLL at 2–60 s rises on k ≥ 2, more at larger k |
| A2 (no episodic read) | Worse at 0.5–5 s in the minutes after a recurring moment; little change at 15–60 s |
| A4 (replay adds no certainty) | After gaps with n_gap ≥ 8, the carry gain falls most in slots whose certainty decayed during the gap; the read's spread right after the gap is wider and better calibrated than A4′'s but worse in NLL than A0 |
| A4′ (no guard) | State-read coverage of the 68 % interval falls below nominal on rows written mostly by replay; the replay share of Λ − Λ₀ is larger; NLL equal or worse at 15–60 s |
| A5 (uniform replay) | Under store loss, NLL rises more on moments similar to the early parts of earlier interactions than on their ends |
| A6 (certainty frozen) | NLL at 5–60 s on later interactions rises; calibration worsens most on rows whose presence varies (face across occlusion) |
| A8 (yield in place of certainty) | Better than A0 only on rows where single large surprises recur rarely and must last; worse on calibration everywhere |
| A9 (K = 8, 60-s ring) | The carry gain at k ≥ 2 under store loss vanishes on sessions whose contexts are diverse; κ rises within interactions |
| confirmation weight off (ν = ∞) | Certainty grows on contexts that recur with inconsistent futures; their state spread falls below the realised error |
| ϵ̄^{slot} removed from the slot-rate head | After a sustained shift in one person's channels, the forecast stays with the old association longer than in A0 (CCEC3 EC6-m4's test) |
| n_gap = 0 at evaluation | The first minute after store loss is worse than with n_gap = 8; later minutes recover |
| ψ ≡ 0 in training | β^R and g fall; κ rises; ‖M − W₀‖ and Λ − Λ₀ are smaller |
| standing without the lived-time term | Frame-rate dropout at δt = 0.3 s shifts κ toward columns |

**Budget for this design's runs (estimate; one 24-GB GPU):** gate for A0, A1, A1′, A4, A6, A8 at two learning rates, capped at 1.5 h each (A2 is ED1's certainty setting and shared) ≈ 12–15 h; full runs, one seed, one epoch: A0 2.5–5, A1 2–4, A1′ 0.5, and the better of A6 / A8 2.5–5 ≈ 8–15 h; the paired 1,208-step run for A0 and A1 (the GRU shared) ≈ 4–6 h. **≈ 25–35 GPU-hours**, of which ≈ 10 overlap with ED1's family through A2 and A8.

---

## 9. Configurations the operator chooses (none decided here)

| Configuration | What it sets | Training (Seamless) | Live |
|---|---|---|---|
| `ring_seconds` | ring capacity in lived seconds (≥ `reach`) | sampled {∞, 409.6 s, 60 s}, in u | the operator's |
| `keep_singular` | ring eviction skips an entry whose learned age-free standing exceeds a level, at most N_keep such entries (the lowest-standing kept entry goes first when full). Kept entries still age by their learned hazard. **The singular-evening row for exact memory** | sampled unset / on (99.9th percentile, N_keep = 64), in u | the operator's (level and N_keep) |
| `store_persistence` | whether the ring and stream survive restarts and upgrades; sets ψ in u. **It also sets how much she consolidates lived moments into lasting expectation, so it sits beside `own.time`** (CCEC3 EC2-m2). M and Λ survive either way unless reset | ψ sampled {0, 0.1, 0.25, 0.5, 1}; `psi_decoupled` arm | the operator's |
| `absence_clock` (**own.time**) | which δt the forgetting, standing ages and hazards see on gap steps: raw, warped, stopped | sampled gap (harness v3 law) | the operator's |
| `partner_drain` (**mourn.drains**, a separate row) | an extra forgetting on gap steps only, applied to content of the absent partner alone: **episodes tagged with him** (their hazard on gap time), and under one map the lived part of the other-person rows ((M − W₀) and (Λ − Λ₀) there), which with one map also drains what his seat wrote into them (CCEC3 G3) | none | the operator's |
| `partner_maps` | one (M, Λ) per partner over shared (W₀, Λ₀) | one | the operator's |
| `gap_steps` | n_gap replay substeps per absence | sampled {0, 1, 8, 32}, in u | the operator's |
| `certainty_bounds` | r_min, the minimum forgetting rate (how permanent anything can become) | sampled {0, 1/h, 1/10 min}, in u | the operator's |
| `innovation_bound` (with `data_clip`; the **singular-evening** row for evidence) | ν_cap (operator's Student-t cap on top of the learned ν), the data clip on z-scored values and targets, and **ς_min, the floor on observation noise = the most evidence one moment can carry** (moved here from `certainty_bounds`, CCEC3 EC6-m1). This is the only fixed bound on one moment's evidence; the share Σω ≤ g bounds one *step*, not one moment's size | drawn together per stream: off / loose / mid / tight, in u | the operator's |
| `k4_write` (**K4**) | his rows' evidence factor, per group: face, head, voice, **words** (his live word-emission row). At 0 his channels condition the context but add neither content nor certainty | sampled {0, ½, 1} per group, in u | the operator's |
| `k4_reading` (**K4**) | masks his rows of stored episode values in the read, per group including words; his features stay in φ as conditioning | sampled as EB6, in u | the operator's |
| `self_write` | her rows' evidence factor | sampled uniform, in u | the operator's |
| `need_acts_stored` (**ϑ_N**) | what her recorded stream holds as her act (need-free or realised mix); it feeds her rows of Y for late writes, replays and episode values | n/a on Seamless | the operator's |
| `need_query` | a deficit enters only q^● and q^ρ as + G_need d, G_need ≥ 0, zero at d = 0 | off | the operator's |
| `map_decay_floor` | not separate: r_min above | | |
| `birth_ticks`, `prune_stream` | births only on 100-ms ticks; drop unreferenced stream frames | on | on |
| arms (not operator switches) | §8 | | |

- `own.time`, `mourn.drains` and `partner_drain` are separate rows and never merged.
- **No new fixed text for Claude. No switch is decided.**

---

## 10. What of the state could reach Claude (Principle 4; nothing decided)

Handles only, each a quantity the operation already computes, none shown to Claude as numbers or words:
- **R2-store:** the pointers τ_j of the episodes most read from her seat select verbatim lines near those moments (EB6 §7.3, selection only).
- **R1-habit and R3-hazard:** through the harness head (EB6 §7.2).
- **The read's spread v^●** (how sure the lived map is about the present context), **the information gained per frame** ½ Σ log(Λ_t ⊘ Λ̄_t), **κ** (one remembered moment against consolidated life), and **the certainty restored by replay over an absence**, as optional weights on R2 relevance.

`seek.forecast` (L27) is not used and not proposed. Whether any handle is wired, and with which quantity, falls under `send_snippets`, K9, Q36 and K4, all undecided.

---

## 11. Every EC critic objection to EC2, and to EC6 where J-C takes it over, with its repair

**EC2**

| Objection (source) | Repair in ED3 |
|---|---|
| Dense softmax addresses; the yield reads address spread (CCEC1 EC2-S1) | Sparsemax addresses by default (`address_map = softmax` is the arm). The yield is gone; under certainty a spread write adds less evidence per slot, which is the posterior's own diagonal; `gain_norm = linf` (ED1's ‖a‖∞ setting) is an arm, and the no-reflection bound holds for any evidence (§0.2) |
| Gap substeps change the decay through recomputed gates (CCEC1 EC2-S2) | Rates held at their pre-gap values on every gap substep; with π = 0 the substeps compose exactly into one step (private check 7·10⁻¹⁶). Only replay and its consequences vary with n_gap |
| Column values read M_{t−1}, one step behind the write (CCEC1 EC2-m1) | Columns are read at M̄_t, with spread Σ̄_t: the forgotten map at t, the same one the writes correct (rates decided at t − 1) |
| The same moment written twice in a step (CCEC1 EC2-m2) | This step's late writers are masked out of the replay candidates |
| The convergence statement needs slowly varying gates; the yield makes it qualitative (CCEC1 EC2-m3) | Stated exactly for one-hot addresses and stationary gates (§3.1: M* = (aΛ₀W₀ + εȲ)/(aΛ₀ + ε), Λ* = Λ₀ + ε/a); the spread-address case described as approximation |
| "Size decides" is "accumulated elastic content decides" (CCEC1 EC1-m1, applies to EC2) | No yield in the main line. A8 (EC2 repaired) carries the corrected wording in its comparison row |
| `regrad` memory 15–18 GB and 3.5–7 h per epoch (CCEC2 EC2-S1) | Gradient only for the top 16 read entries per seat and the writers; φ activations bf16; checkpoint every 10 inside `regrad`. Budget ≈ 12 GB (L = 600), ≈ 13.5 GB (L = 1,208); ≈ 2.5–5 h per epoch (§2.6) |
| Two late writers per bin break Σω ≤ g (CCEC2 EC2-S2; F7) | Every closing moment writes; the late share is split by lived time, so Σω ≤ g exactly; the pooled denominator keeps the write non-reflecting regardless (§2.4) |
| History codes detached from E_in (CCEC2 EC2-m1) | Stated (§2.6); arm `regrad_ein` re-runs E_in on raw history frames |
| Gap law unstated (CCEC2 EC2-m2; F1; CCEC3 G2) | Harness v3 law: 0 with p = 0.1, else log-uniform [10 s, 1 day], for every entrant; carry gain per gap decade |
| M̄ after a comma (CCEC2 EC2-m3) | M̄ and Λ̄ underbraced in place |
| FIFO ring keeps a singular moment only by keeping everything (CCEC3 EC2-S1) | `keep_singular`: eviction skips entries whose learned age-free standing exceeds the operator's level, at most N_keep; sampled in training; A7 measures what FIFO costs |
| `data_clip` fixed in training (CCEC3 EC2-m1; G1) | Clip, ν_cap and ς_min drawn together per stream from {off, loose, mid, tight}, including ∞, given in u; clipped share logged |
| `store_persistence` sets consolidation pressure (CCEC3 EC2-m2) | Said in the configuration table beside `own.time`; arm `psi_decoupled` |
| Hand coefficients in standing (CCEC3 EC2-m3) | c_Γ, c_w learned, initialised at 1, logged |
| No low-dimensional ablation (CCEC3 EC2-m4; G4) | A9: K = 8, 60-s ring, with a prediction |
| Shared facts F2 (extra terms), F3/F4 (her live sources, bleed), F5 (slow rates), F6 (launch-bound), F8 (layout) (CCEC2) | Each candidate run once with L_○ and L_state off against the GRU; §2.7's table and bleed check; §2.5; `torch.compile` and CUDA graphs per chunk; §1.1 |

**EC6, where J-C takes it over**

| Objection (source) | Repair in ED3 |
|---|---|
| Certainty counts visits, not confirmations (CCEC1 EC6-S1) | Student-t confirmation weight (ν + 1)/(ν + ε̃²) on every writer's evidence, ν learned per row group; the operator's ν_cap on top; ν = ∞ is the ablation |
| Gain winds down within a session; the gate cannot see it (CCEC2 EC6-S1) | Slot lifetimes initialised at 1–60 s; r_min sampled {0, 1/h, 1/10 min} and given as input; the gate's "alive" requires median gain on touched entries ≥ 1/100 over the longest chained stream |
| Mean-field overconfidence under spread keys (CCEC1 EC6-m1; EC6's own §3) | Sparsemax addresses; `cov_form = moment` arm (forward-KL projection from the same pooled quantities); support size and coverage logged; the state-read likelihood pays for overconfidence |
| Certainty falls only by forgetting (CCEC1 EC6-m2; CCEC3 EC6-m4) | The slot-rate head reads the per-slot normalised innovation ϵ̄^{slot} explicitly; ρ logged against it; the sustained-shift test against A6 pre-registered (§8) |
| KLA and KDN mis-described (CCEC1 EC6-m3) | KLA binds keys to values in its state-expanded form and trains variances by an NLL; KDN's process noise is generic drift: the arm is `forget_form = drift` ("KDN-type process noise") |
| ω_min is a second fixed cap on one moment's evidence (CCEC3 EC6-m1) | ς_min moved onto the `innovation_bound` row, sampled with ν_cap and the clip; share of writers at the floor logged |
| `partner_drain` has no object under one map (CCEC3 EC6-m2; G3) | Tagged episodes (his alone), and under one map the lived part of the other-person rows, with the shared-map caveat stated |
| Clip at default (CCEC3 EC6-m3; G1) | Drawn with the cap, as above |
| K4's word clause (CCEC3 EC6-m5; G5) | `k4_write` and `k4_reading` per group, with a words group (his live word-emission row) |
| Phase 1 in information form trains a different operation (CCEC2 EC6-m1) | No information-form phase. The pooled Kalman step is trained from the start; `mean_form = info` is only an arm |
| The nesting baseline must carry the extra term (CCEC2 EC6-m2; F2) | A6 carries L_state (σ² from λ_c and the mixture term); the main line also runs with it off |
| Comma sub-expressions (CCEC3 EC6 count) | Underbraced |
| J-C's own risk: repeated replay inflates certainty (CCEC1 §7.2; CCEC3 §7) | §3.3: evidence conservation per step, the learned drift weight, the confirmation weight, forgetting, and the state-read likelihood; replay's share logged; A4 and A4′ |

---

## 12. Objections I can see now, each with a repair

1. **The drift weight has a fixed form.** It is a functional form, like the Student-t weight, with learned ν_d; its two limits are the two naive joins (full evidence; no certainty from replay). *Repair:* A4 and A4′ bracket it; if both beat it, the form goes.
2. **Replay cannot re-certify a moment that matches the population** (§3.2). *Repair:* living does it (late writes); `replay_evidence = full` measures what is lost.
3. **The pooled step under-steps writers on disjoint addresses.** The denominator is per row, and a late writer carries evidence only on its own bin's rows, so a row pools at most 3 late writers and the R replays, not all J. Still, replays on disjoint addresses each move less than alone. *Repair:* `pool = sequential` measures the loss; if it matters, the denominator can be taken per column support (1 + Σ_j π_j a_jᵀΣ̄a_j · 𝟙[a_j overlaps the column]), which keeps one step; its eigenvalue bound is not checked here and must be before it is used.
4. **His seat reads a map written only by her moments** (her order). *Repair:* `his_order_births`; the seat-overlap of columns is logged.
5. **The read's second moment doubles the value gather.** Second moments of episodes are squares of values already gathered; columns' are Σ̄, already computed. The cost is in §1.5.
6. **Rates beyond a session are not identified** (§2.5). *Repair:* `absence_clock`, `certainty_bounds`, `partner_drain` are configurations; persistence beyond a session is stated as untested.
7. **Sequential training.** Nothing here admits a chunkwise WY form (the pooled denominator and the certainty-dependent decay are nonlinear in the state). *Repair:* none inside the operation; A1′ is parallel and cheap.

---

## Summary

- **Three equations, J-C held:** (1) one masked softmax per block over lived episodes and certainty-standing map columns, returning forecast and spread; (2) one pooled Kalman step of every writer (late and replayed) against the stabilised-forgotten map; (3) certainty as the exact diagonal of the posterior precision.
- **Length:** same count as EC2 and EC6; about 20 % longer than EC2 by symbols (260 against 217), about 5 % shorter than EC6 (274), half of the two side by side.
- **Size and cost:** ≈ 1.06 M core parameters; a map and certainty of 2 × 122 k numbers; ≈ 14–21 M multiply-adds per frame live at a one-hour ring; ≈ 12 GB at B = 64, L = 600 (13.5 GB at L = 1,208); ≈ 2.5–5 h per epoch; ≈ 25–35 GPU-hours for the design and its decisive arms.
- **Main choices:** the pooled Kalman form (exact for one writer, never reflecting) rather than the information form (which over-reads sparsemax addresses) or a per-writer loop; replay raises certainty under a learned drift weight with per-step evidence conservation; Student-t confirmation; rates held over gaps; every closing moment writes with a lived-time share; `keep_singular`; EB2's claim kept as A1/A1′; EC2 repaired kept as A8, so size against certainty is decided with the store on, at equal state.
