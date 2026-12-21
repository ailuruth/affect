# EC2: store and map, joined in three lines

Designer EC2, round EC, 2026-12-21. Slot: "Store and map, joined". This deepens EB4 toward CCEB1's three-line join of EB3 and EB4 (CCEB1 §7.2). The join holds at three lines, so EB4's own form is not kept as the main line. §0.3 says what the join costs against EB4. The store-only arm is written as EB2's masked-attention form, so that it tests EB2's central claim. Nothing was trained, simulated or opened as data. Private checks in /tmp/claude-0/EC2/ (a parameter count, the bound λ + ζ̃ ≤ γ, the eigenvalue bound of the write, the identity between masked softmax and coverage normalisation, and symbol counts) are not evidence.

---

## The operation (three equations)

Seats s ∈ {●, ○} are the read seats: ● is hers, and ○ is his, run with her weights. ρ is the replay query. Frame t has elapsed step δt_t and clock T_t. 𝒦 is the set of K map columns. 𝓡_t is her ring of episodes: a FIFO buffer of pointers into her recorded stream, which is a primitive under the KV-cache convention. b indexes value blocks (person × horizon bin × channel group).

**(1) Read: episodes whose block b is already lived, and the map's columns, compete in one softmax per block.**

  o^s_{t,b} = Σ_{i ∈ 𝒦 ∪ 𝓡_{t,b}} softmax_i( −½ ‖q^s_t − k_i‖²_{π^s_t ⊙ Λ_i} + b_{i,t} ) V_{i,b}

**(2) Map: late writes and replayed writes, both against the decayed map.**

  M_t = M̄_t + Σ_{j ∈ 𝓡_t} ( ω_{t,j} ⊙ m_{j,t} ⊙ [ Y_j − M̄_t a_j ] ) a_jᵀ,   M̄_t = W₀ + γ_t ⊙ (M_{t−1} − W₀ − S_{t−1}) + (λ_t + ζ̃_t) ⊙ S_{t−1}

**(3) Yield: the elastic part of the map.**

  S_t = clip( λ_t ⊙ S_{t−1} + M_t − M̄_t , −τ, τ )

M_t ∈ ℝ^{P×K} is the whole map. S_t ∈ ℝ^{P×K} is its elastic part. The lasting (plastic) part is W_t = M_t − W₀ − S_t, which is never stored separately. W₀ is the population map, a trained parameter.

### Where (projections, recorded data and primitives; none is a further equation)

Each item below is either one linear map followed by one named primitive, or a stated MLP or convolution, or recorded data. This is the convention under which Q = XW_Q is not counted in attention.

**Episodes, values and blocks**
- **An episode j ∈ 𝓡_t** holds five things:
  - a pointer τ_j into her recorded stream;
  - its clock time T_j;
  - the lived time it stands for, w_j = δt at birth;
  - its birth surprise ε_j ∈ ℝ^{130};
  - a partner tag.

  Nothing else is stored. Keys and standing are recomputed from the stream with the current θ.
- **Values.** Y_j ∈ ℝ^P is what actually followed τ_j for both people, her first. It is read from the harness's `lived` handle (live channels only, cut at the end of j's interaction) as presence-weighted bin means. A column's value in block b is the block-b rows of column k of the previous map: V_{k,b} = (M_{t−1})_{b,k}. An episode's value is V_{j,b} = Y_{j,b}.
- **Per-bin offsets and coverage.** 𝓡_{t,b} = { j ∈ 𝓡_t : m_{j,t,b} = 1 }. The block mask m_{j,t,b} is the product of three conditions:
  - block b's channel group was present on at least half of bin h(b) of j;
  - T_j + e_{h(b)} ≤ T_t, where e_h is the end of bin h (the bin has been lived);
  - the bin lies inside j's interaction.

  So bin h of episode j enters the read e_h seconds after j. A block that is not yet lived drops out of that block's softmax. Nothing in the read is zero-filled.
  - The **coverage** κ^s_{t,b} = exp(LSE_{j∈𝓡_{t,b}} ℓ − LSE_{i∈𝒦∪𝓡_{t,b}} ℓ) ∈ [0, 1] is the episode share of block b's read. FlashAttention-type kernels return it.
  - The read vector is o^s_t = [o^s_{t,b}]_b ∈ ℝ^P together with κ^s_t ∈ [0, 1]^G.

**Codes, queries and keys**
- **Moment code.** e^s_t = φ_θ(both people's harness codes over the last 2 s, in seat s's order). φ_θ is a stated causal depthwise convolution (width 20 frames), then an MLP 256 → 512 → 256, then LayerNorm. For an episode, e_j = φ_θ(the window ending at τ_j, her order). It is recomputed from the `history` handle.
- **Context.** c^s_t = MLP_c([e^s_t; W_o[o^s_{t−1}; κ^s_{t−1}]; u_t]), a stated MLP 396 → 512 → 256. The previous read is her fast present.
  - u_t holds 12 controls: the seat bit, log δt, the gap flag, log(1 + n_gap), the store-loss probability ψ, the capacity code ν = 600/N_ring, `self_write`, the `k4_reading` code (2), the `need_query` port (0 on Seamless), and the presence of both people.
- **Queries.** q^s = W_q c^s. The query precision is π^s = π_min + (π̄ − π_min) σ(W_π c^s). The replay query is q^ρ = W_r c^●.
- **Keys.** An episode's key is k_j = W_k e_j, with precision Λ_j = λ_min + (λ̄ − λ_min) σ(W_Λ e_j). The floors λ_min, π_min > 0 are the CCEB1 EB2-S2 repair. Columns have learned keys k_k and floored learned precisions Λ_k.

**Standing**
- **An episode's standing** is b_{j,t} = ½ 𝟏ᵀ log Λ_j + log(w_j / 0.1 s) + w_b · z_j − (T_t − T_j) κ_j.
  - z_j = LN([e_j; ε_j]);
  - the hazard is κ_j = softplus(w_κ · z_j + b_κ);
  - under `partner_drain` (§10), κ_j gains a configured rate on gap time for episodes tagged with the absent partner.
- **A column's standing** is b_k = ½ 𝟏ᵀ log Λ_k + β_k, a learned constant.
- **The birth surprise** ε_t = m_t ⊙ (f_t − o^●_{t−1}|_{bin 1}) ∈ ℝ^{130} is the read's own next-frame error for both people, with presence masked. The read is already a forecast, so no separate in-loop head is needed (CCEB2 G8).

**Map writes**
- **Address.** a_j = softmax_k(−½ ‖k_j − k_k‖²_{Λ_k} + ½ 𝟏ᵀ log Λ_k) ∈ Δ^K. This is where the episode would read the columns if its own key were the query.
- **Replay.** ρ_{t,j} = softmax over the top R of (−½ ‖q^ρ_t − k_j‖²_{Λ_j} + b_{j,t}), over episodes only. ρ_{t,j} = 0 off the top R.
- **Write weights.** ω_{t,j} ∈ [0, 1]^P. For row p (person, bin h, channel):

  ω_{t,j,p} = g_{t,p} [ π^L_{t,p} 𝟙[T_{t−1} < T_j + e_h ≤ T_t] + π^R_{t,p} ρ_{t,j} ] · s_p

  - The first term is EB3's **late write**: the moment whose bin h closes in this step, written once, at weight 1 within the late share.
  - The second is EB4's **replay**.
  - g = 1 − exp(−δt · softplus(h_g)) is the total gain, in zero-order-hold (ZOH) form.
  - (π^L, π^R) = softmax(h_π) is the split between late writes and replay. Both are heads of c^●_t per row group (person × bin, 14 groups), broadcast over channels.
  - s_p is the operator factor: `self_write` on her rows and `k4_reading` on his rows (§10). It is 1 on Seamless unless sampled.
  - Because one moment closes bin h per step and ρ sums to 1, Σ_j ω_{t,j,p} ≤ g_{t,p} ≤ 1.
- **Row mask.** m_{j,t} ∈ {0, 1}^P is the block mask broadcast to rows. A replayed episode therefore writes only its bins that are already lived.

**Decay and yield**
- **Decay: the exact two-rate step over δt** (X3 B7; the CCEB3 EB3-S1 repair). Per row:
  - r_γ = softplus(h_γ + b_γ);
  - r_λ = r_γ + softplus(h_λ + b_λ), so the elastic part forgets at least as fast as the lasting part;
  - r_ζ = softplus(h_ζ + b_ζ).

  Then γ = e^{−r_γ δt}, λ = e^{−(r_λ + r_ζ) δt} and ζ̃ = r_ζ δt γ φ₁((r_λ + r_ζ − r_γ) δt), with φ₁(x) = (1 − e^{−x})/x.
  - This is the exact solution over δt of Ṡ = −(r_λ + r_ζ) S, Ẇ = −r_γ W + r_ζ S. The leak ζ is a transfer from S into W, which is why it shows in M̄ and not as a factor in (3).
  - λ + ζ̃ ≤ γ ≤ 1 always (since r_ζ ≤ r_λ + r_ζ − r_γ; checked privately on 10⁵ random draws).
- **Threshold.** τ_{pk} = softplus(b_{τ,p}) softplus(c_{τ,k}) is static by default (the EB1-S2 repair). A context-dependent τ is an arm.

**Output.** r_t = [o^●_t; κ^●_t; o^○_t; κ^○_t; c^●_t] goes to the harness head W_z and decoder D. o^● is already in target coordinates, so it is also the harness's H1 skip (§2).

### In words

She keeps two things, and a third that belongs to the second.
- **A ring of the moments she lived recently, kept exactly.** Each is a pointer into her recorded stream. Its value is what then happened to both people, and it fills in bin by bin as the seconds pass. Its standing in her recall falls with age at its own learned rate.
- **A map of K columns: consolidated expectations of what follows.** It starts as the population's map W₀. Two kinds of write change it:
  - **late writes** (EB3): each lived moment, once its future in bin h is known, corrects bin h of the columns it addresses;
  - **replay** (EB4): a learned query picks R moments from the ring by content and standing, and their known futures are written again.
- **The yield.** Of what the map has taken up, the part within a learned threshold is elastic and springs back on a fast clock. The excess beyond it lasts on a slow clock, and a learned leak moves part of the elastic part into the lasting part.

Each frame she reads the ring and the map in one softmax per block, from her seat and from his. For a horizon that a recent moment has not lived yet, that moment is simply absent from the read, and the columns and older moments answer. "The map fills what the episodes do not yet know" is therefore what eq. (1) computes, not a hope about the decoder.

What lasts is decided in two places, both trained:
- **which moments are written again** (replay: content and standing);
- **how big a write is** (the yield: size against τ).

Which moments, how often, how much, how big and how long are all learned. None of them is a rule.

### 0.1 Count and length against the parents

| | Lines | Assignments | Symbols (non-space, from the private count) |
|---|---|---|---|
| EB4 | 3 | 3: o, 𝓜, W | 235 |
| EB3 | 3 | 3: M, S, read | 219 |
| **EC2** | **3** | **3: o, M, S** | **219** with b_{i,t} named in the where-list (CCEB3's convention for EB2); **249** with standing written inline, as EB4 wrote it |

- **Against EB4.** The count is the same. By symbols it is about 7 % shorter, or about 6 % longer if standing is inlined. EB4's store line (a set update with top-b eviction and a replay count) is gone, because the ring is a primitive. Its place is taken by the yield.
- **Against EB3.** The count and the length are the same. EB3's read line becomes the joint read, and EB3's delayed-key matrix becomes the 𝟙-term of ω.
- **The where-list is longer than EB4's** by two items: the late/replay split in ω, and the exact decay (ζ̃). That is where the join pays. CCEB1 asked critics to watch EB4's where-list; this one is longer still, and I say so.
- **Named sub-expressions:** M̄_t in (2), used in (2) and (3). It assigns no state; it is substituted in place, as QKᵀ is inside attention. U_t = M_t − M̄_t appears in (3) as a difference, not as a new symbol.

### 0.2 Why this is CCEB1's join, exactly

- **Line (1)** is CCEB1 §7.2's first line, "masked softmax over the ring's episodes ∪ the map's columns", in the EB4-S1 coverage form. I write it per block, which is the same thing by the identity under CCEB1 EB2-S1 (checked privately): Σ_i r_i V^Y_i ⊘ Σ_i r_i V^m_i equals the softmax restricted to the items whose coordinate is known.
- **Line (2)** is its second line. The 𝟙-term is "replay the moment whose bin h has just closed, at weight 1, at its own key" (CCEB1's identity between EB3's delayed write and EB4's replay). The ρ-term is EB4's replay. Both are taken against M̄.
- **Line (3)** is its third line, with the exact two-rate step in place of EB3's (1 − ζ) factor. The two agree to first order in δt. The exact form makes what happens to held content over a gap a learned rate, never an artefact of operation order (harness v2 amendment; §2).

### 0.3 What the join gives up against EB4, and why I take it

**Lost:**
- **EB4's learned eviction.** The ring is FIFO. What survives beyond the ring's length is only what is in the map.
- **EB4's replay count R_j in standing.** This also removes EB4's replay-collapse loop (objection 3 in EB4 §12) and CCEB1 EB4-S2.

**Why I accept this rather than keep EB4:**
- **It is the only way to three lines.** EB4's store with learned eviction plus EB3's yield is four assignments (CCEB2, CCEB3). EB4's own answer was that the store does the elastic part's job.
- **The join makes the division of labour sharp.** The ring is exact and recent. The map is the only lasting part. Two learned answers to "what lasts" (size, through the yield; content, through replay) now sit in one operation, and the arms (§9) separate them.
- **Learned forgetting inside the ring is kept.** Hazard, birth surprise and lived time set standing. Only survival beyond capacity is lost.
- **The ring's length is a configuration** (`N_ring`; 36,000 by default live, which is one hour lived). It is sampled in training (§2), so capacity pressure is still trained.

**What a reviewer should check:** a single moment kept *exactly* for weeks is no longer reachable. It can last only as a column entry: through the yield (one large write), or through replay while it is still in the ring. The arm against EB4's original form (A7, §9) measures what that costs.

---

## 1. Shapes, parameters, state, cost

### Inputs (harness v2; live-parity only)

- **The core reads the harness's per-person code** E_in(x) ∈ ℝ^{128} for both people. This covers:
  - face_bs [52], face_present, head_deg and head_xyz [6];
  - voice [9] (VOICE_COLS, including `vad_live`) and its mask bits;
  - Mimi codes (8 codebooks, embedded);
  - `stt_word_emits`;
  - the live text embedding.

  It enters through φ_θ's convolution, so turn timing comes from the continuous `vad_live` of both people under a learned causal filter. The core does not read κ_t's coded one-hots (`who_live`, `floor_live`), which is CCEB3's G4 repair. They stay available to the harness's decoder, as EB6 specifies.
- **Values and write targets** (F = 65 live channels per person): face_bs [52], head_deg [3], voice [9] and the `stt_word_emits` rate [1]. They are z-scored over present frames. The clip level is the `data_clip` configuration (§10). Offline `speech`, `word_onsets` and released text are loss targets only (G1, G5).
- **Bins** (configuration `bins`; default EB3's set, to 60 s, which the H4 lookahead covers): 0–0.1, 0.1–0.5, 0.5–1, 1–2, 2–5, 5–15 and 15–60 s. Bin membership is defined in seconds, so frame-rate dropout is native. A bin with no processed step has presence 0.
- **Sizes.** P = 2 people × 7 bins × 65 = 910 rows. There are G = 2 × 7 × 3 groups = 42 blocks: face and head [55], voice [9], word emissions [1].

### State per stream

| Part | Shape | Notes |
|---|---|---|
| map M | 910 × 128 | 116,480 fp32 |
| elastic part S | 910 × 128 | 116,480 fp32 |
| ring 𝓡 | N ≤ N_ring entries × (τ int32, T fp32, w fp16, ε 130 fp16, tag) ≈ 272 B | pointers. Codes and keys are cached only while θ is fixed |
| recorded stream | both people's harness inputs, plus the live-channel table for the ring's span + 60 s | the store's content. `prune_stream` drops frames no live entry points into |
| fast present | o, κ per seat: 2 × 952 | |

### Parameters (K = 128, d_k = 32, d_e = 256; counted privately)

| Parameter | Shape | Count |
|---|---|---|
| φ_θ: depthwise conv (256 channels, width 20), MLP 256 → 512 → 256, LayerNorm | | 268,800 |
| W_o (previous read and coverage into the context) | 128 × 952 + 128 | 121,984 |
| MLP_c: 396 → 512 → 256 with LayerNorm | | 335,104 |
| W_q, W_π, W_r (and the bias of π) | 32 × 256 (+32) each | 32,896 |
| W_k, W_Λ (episode key and precision from e_j) | 2 × (32 × 256 + 32) | 16,448 |
| w_b, w_κ, the LayerNorm on z_j | | 1,546 |
| column keys k_k, precisions Λ_k, standings β_k | 128 × 32 × 2 + 128 | 8,320 |
| W₀ (the population map) | 910 × 128 | 116,480 |
| gate head H (h_γ, h_λ, h_ζ, h_g, h_π on 14 row groups) | 70 × 256 + 70 | 17,990 |
| static per-row rates and threshold b_γ, b_λ, b_ζ, b_τ; column threshold c_τ | 4 × 910 + 128 | 3,768 |
| H1 horizon gate on the identity skip | 16 × 14 + 14 | 238 |
| **Core total** | | **≈ 0.92 M**, inside EB6's 1.0 M ± 10 % |

The harness's W_z, decoder, contrast and E_in are shared and not counted (EB6 §5.1).

### Cost per frame, live (N_ring = 36,000; both read seats; R = 8)

| Part | Multiply-adds |
|---|---|
| Mahalanobis logits as one matrix product of quadratic features (width 3d_k + 2 = 98), 3 queries × N | ≈ 10.6 M |
| values for top 64 settled + top 64 filling episodes, per seat (per-block masks, gather) | ≈ 0.23 M |
| column read M_{t−1} times the column weights, both seats | ≈ 0.23 M |
| decay, yield and the decayed forecasts M̄ a_j | ≈ 1.0 M |
| writes: 7 late writes (each on one bin's 130 rows) + R = 8 replays (all rows), outer products | ≈ 2.1 M |
| φ_θ for the new frame, both seats; MLP_c; keys | ≈ 1.3 M |
| **total** | **≈ 15.5 M per 100-ms frame (≈ 0.16 GFLOP/s)**; small on the Mac |

Live memory is 36,000 × 272 B ≈ 10 MB of ring, plus the map (0.9 MB), plus the pruned stream.

**The read truncation is an approximation.** The top 64 settled episodes (older than 60 s, all bins lived, static masks) and the top 64 filling episodes (the last 600 frames, masks changing per step) are gathered. This is CCEB2's settled/filling split for EB2, and it means far bins are never starved by recent episodes that have not lived them yet. The approximation is exact as 64 → N and is measured on dev (§9).

---

## 2. Training data and objective (harness v2)

**Data.**
- Seamless Interaction, `official_split = train`, through EB6's session cache and stream iterator. Each stream is one session, chained in a random order of its interactions each epoch, with one random "her" per stream per epoch (CCEB2 EB2-S3).
- Selection on `eval_disjoint` dev; test on `eval_disjoint` test and `v3_split`.
- Other dyadic face-and-voice corpora count only if the operator extracts them with the same pipeline. No data was opened for this design.

**The harness v2 amendments, as this design meets them.**

| Amendment | Here |
|---|---|
| Only live streams written into or read from the state | Values Y, write targets and ε use the 65 live channels. Offline speech, onsets and words only in the loss |
| Gap step carries presence 0; what happens to held content over a gap is a learned rate or a configuration, never an artefact of operation order | Gap (sub)steps have presence 0, no births and no late writes. With static τ and no write, \|λS\| ≤ τ, so the clip is inactive and held content moves only by the exact ZOH rates (λ, ζ̃, γ) over the configured clock. Splitting a gap into n substeps gives the same result as one step when no replay writes (the ZOH composes). With replay on, what moves is learned replay, under the `gap_steps` configuration |
| Delayed or stored futures cut at the end of an interaction | The `lived` handle masks every bin beyond j's interaction. Late writes of moments whose bins straddle the end never fire |
| No sampled noise on the state path | Keys, gates, writes and the ring use deterministic quantities. The only sample is the harness's code z at the head |
| Activation checkpointing where the state is a matrix | Every 25 steps (§8) |
| H1 shared linear path outside the 64-d bottleneck | The skip is o^● itself at the horizon's bin, through a learned horizon gate (238 parameters, initialised at 0). Results are reported with and without it |
| H3 read-only history handles, leak-tested | `history(slot, t)` for re-encoding episode windows. `lived(slot, t)` for values, returned only for bins closed by t. Both go into the leak test |
| H4 a 60-s lookahead | The bins reach 60 s |
| H5 equal truncation and gap handling within each pair | §8: main runs at L = 600 for the candidate, its arms and the GRU. The long-window run is paired |

**Gaps (CCEB3 EB4-S1, G2; CCEB2 m1; EB6 H6).**
- The gap's δt is EB6's sampled range, not a learned scalar.
- The gap is run as n_gap input-free substeps of δt/n_gap, with n_gap sampled per gap from {0, 1, 8, 32}. n_gap = 0 means a single decay step with no replay write.
- log(1 + n_gap) is in u_t, so every setting of `gap_steps` is trained and conditioned on.

**Store loss tied to `store_persistence` (CCEB3 EB4-S2).**
- Per stream, a store-loss probability ψ is drawn from {0, 0.1, 0.25, 0.5, 1}.
- At the start of each interaction after the first, the ring is cleared with probability ψ, after the gap's replay substeps. Clearing removes the episodes from both read and replay, which is what a restart without a persisted store does live.
- ψ is in u_t. Live, the operator's `store_persistence` sets ψ (0 when the ring survives an absence, 1 when it does not).
- How much she consolidates is therefore conditioned on a stated configuration, not fitted to one lesion rate.

**Capacity sampling.** N_ring is drawn per stream from {∞ (the whole session), 4096, 600}. 600 is the floor: the late writes need 60 s of ring. ν = 600/N_ring is in u_t.

**Objective: EB6's formula 2, unchanged.**

  L = L_pred + β Σ_d max(λ_fb, KL_d) − α · InfoNCE(real run only) + L_○

- **L_pred** is the masked likelihood of both people at continuous horizons to 30 s (the common comparison) from her seat's code, with the H1 skip.
- **L_○ is the only candidate extra.** It is the same head applied to his seat's read vector [o^○; κ^○; c^○], scored on [his; her]. It is logged separately and is not part of the comparison.
- **There is no term for the map, the ring, replay or the yield.** They are trained only by how they change later forecasts.

**What the gates learn from.**
- **Standing** (W_k, W_Λ, w_b, w_κ, φ_θ): from every read of every episode at any age, because keys and standing are recomputed from the stream with the current θ. The episodes selected for the read, the replay and the late writes are re-encoded with gradient. The selection itself uses keys computed without gradient. The forward values are identical, and the gradient is the one that top-k passes anyway.
- **Replay and transfer** (W_r, h_g, h_π): from later reads of the columns. Store loss (ψ > 0) and capacity (finite N_ring) are what make column reads matter beyond the ring.
- **Rates and threshold** (h_γ, h_λ, h_ζ, b, τ): from later column reads at the corresponding lags.
- **Addresses** (k_j through W_k, φ_θ; column keys and precisions): from the writes, because the late writes' and replays' errors are taken against M̄ a_j inside the chunk's graph (the CCEB2 EB3-S3 repair holds by construction: nothing is detached within a chunk).

---

## 3. What the map converges to, and what the read is

**The map.** Take one row p, written as a vector w ∈ ℝ^K, with slowly varying gates, stationary data and small gains.
- **(a) The write measure.** Over a long window, row p is written by the measure

  ν_p(j) ∝ ḡ_p [ π̄^L_p · (lived time of j) + π̄^R_p · ρ̄_j ]

  - the first term is uniform over lived time, and comes from the late writes;
  - the second is the long-run replay distribution ρ̄, which the replay query learns.
- **(b) With no yield** (τ → ∞ or τ = 0, one decay rate r), eq. (2) per row is LMS with forgetting against the decayed map. Its mean fixed point is a ridge regression of lived futures on addresses, shrunk toward W₀:

  w*_p − w₀p = ( C_p + (r / ĝ_p) I )⁻¹ b_p,  C_p = E_ν[m_{jp} a_j a_jᵀ],  b_p = E_ν[m_{jp} (Y_{jp} − w₀p · a_j) a_j]

  where ĝ_p is the write rate per second. The ridge penalty is forgetting rate over write rate.
  - With replay off (π^R = 0), ν is lived time, and M is EB3's Monte-Carlo successor-feature regression of both people's futures.
  - With late writes off (π^L = 0), ν = ρ̄, and M is CCEB1's "ρ̄-weighted regression of lived futures" for EB4.
  - In general **the replay query decides which slice of her life the map over-weights, beyond the uniform weight that living gives.**
- **(c) With the yield**, the penalty becomes entrywise and depends on size.
  - An entry whose stationary deviation from W₀ stays within τ_{pk} is held in S. It is discounted at the fast total rate r_λ + r_ζ, of which the share r_ζ/(r_λ + r_ζ − r_γ) passes into W.
  - An entry driven beyond τ keeps the excess in W, discounted at the slow rate r_γ.
  - So M converges to the same ν-weighted regression, but small associations are kept on the fast clock and large ones on the slow clock. Between the two limits (τ → ∞: everything at rate r_λ + r_ζ with the leak; τ = 0: everything at r_γ), the yield picks the clock entry by entry.
- **Bounds** (not simulated). Per row the write operator is I − Σ_j ω_{jp} m_{jp} a_j a_jᵀ. Since Σ_j ω_{jp} ≤ g ≤ 1 and ‖a_j‖₂ ≤ 1 on the simplex, its eigenvalues lie in [1 − g, 1] ⊂ [0, 1] (checked privately on random cases). The decay matrix [[λ, 0], [ζ̃, γ]] on (S, W) has column sums λ + ζ̃ ≤ γ and γ. With |S| ≤ τ, |W| ≤ (ζ̃ τ + sup|shrink(λS + U)|)/(1 − γ) whenever γ < 1. With `map_decay_floor` = 0 (γ = 1), the LMS argument holds on the span of the addressed columns.

**The read.**
- Per block, o is a convex combination of a **Nadaraya–Watson estimate over the ring** (kernel = the Mahalanobis logit plus standing) and the **regression above**, in proportions κ^s_{t,b} and 1 − κ^s_{t,b}.
- Recent, well-matched episodes win where they know the block. The map answers where they do not.
- κ is therefore the cleanest read of the operation: how much of her expectation, at each horizon, is one remembered moment against her consolidated life.

---

## 4. Why this objective makes her state carry what the Principles ask

- **A state that persists and is learned by living (Goal; Long-term goal).**
  - With θ frozen live, three things keep changing her: the ring (what she has lived exactly), the map (late writes and replay), and the yield (what of it lasts).
  - The loss can lower NLL on later interactions under store loss or limited capacity only if late writes and replay have moved what mattered into the map, and only if the yield kept it at the right clock.
- **Two answers to "what lasts", both learned and both testable.** Size (EB1/EB3's yield) and content-selected re-writing (EB4's replay) sit in one operation. The data decide their shares through π^L/π^R, τ and the rates, and the arms in §9 measure each.
- **Expectation is recalled at the richness of attention.** The present selects, by content, exact lived futures and consolidated ones, per horizon, from her seat and from his.
- **Him through her own life (Principle 3).** His seat reads her ring and her map with her weights, so values are what followed her moments, her first. The harness decoder (an MLP over all blocks) maps that to his future with no per-channel restriction, which answers CCEB3 EB2-m2 as well. Mirroring may be learned or not.
- **Her output head is a habit prior (EB6 §1.2).** MLP_dec and W₀ hold the population's π₀. What living rewrites is named: the ring and M − W₀ (S and W).
- **Nothing is named (2026-12-13 rule; Principle 2).** No term names a situation, an act or an emotion. Bins, blocks and channel groups are horizons and sensor groups.
- **Affect reads are reads of the operation (X3 C4).** They drive nothing:
  - κ per block (exact against consolidated);
  - the entropy of ρ and of the addresses;
  - ‖U_t‖ (how much she is being changed);
  - ‖shrink(λS + U)‖ (how much is changing her lastingly);
  - the share of saturated S;
  - ‖ε_t‖ (how surprised she is).
- **What the objective cannot give.** Rates beyond a session cannot be identified: about 30 minutes chained, about 1.2 sessions per person. Satiation (Principle 6) needs a body block that Seamless lacks.

---

## 5. Comparison with existing operations

| Operation | Shared | What EC2 does that it does not |
|---|---|---|
| **Softmax attention** | Eq. (1) is masked softmax attention: quadratic feature map, per-key time slope (ALiBi-like on the key side, as in the Forgetting Transformer), per-bin causal offsets. With 𝒦 = ∅ it is a one-layer instance of EB6's whole-session Transformer with future values | (a) Values are futures that fill in, so one hop does what an induction circuit does in two layers. (b) K items in the same softmax have values that are **written** state (eq. 2), not constants. (c) A slow state written from a content-selected past sits beside the KV cache, so the live cost is bounded by N_ring + K |
| **SSMs (S4, Mamba), LRU** | Per-row ZOH decays of the map | A fixed state cannot recall arbitrary past items (Arora et al. 2023, "Zoology"). The ring can. What enters the slow state is not the present input but late and replayed past moments with their known futures. The two-rate step with a transfer is a 2 × 2 block SSM per entry; with the clip in between it is not a linear SSM |
| **Linear attention, DeltaNet, Gated DeltaNet, TTT, Titans** | Eq. (2) is a gated delta rule on a matrix memory, error against the decayed map. Gated DeltaNet is arm A6 | Those write each item once, at its time, in stream order. Here an item is written (i) late, once per horizon, when its future is known, and (ii) again at any later time, chosen by content, from the exact ring (interleaved learning: McClelland, McNaughton and O'Reilly 1995). The yield splits each written association by size. **Titans' "memory as context"** (Behrouz et al. 2025; cited from prior knowledge, not re-read) also attends jointly over a window and what a neural memory returns. There the memory is written by the stream's surprise gradient, in order, and is read as retrieved tokens. Here K written columns compete one by one with episodes, and the memory is written by late and replayed futures |
| **GRU, LSTM, sLSTM** | The present c depends on the previous read | They overwrite one vector: no exact episodes, no slow map written from a re-sampled past |
| **NTM, DNC** | Content addressing; a temporal order | A DNC writes the present into memory and links it with an N × N matrix. Here episodes are never edited (their values are recorded), only the map is written, and "what followed" needs no link matrix because values are futures |
| **Memorizing Transformers, kNN-LM, NEC** | An external store read by top-k; NEC's values are outcomes | Their retention is FIFO or LRU and nothing consolidates. Here retention inside the ring is learned standing, and a slow written state learns from the ring |
| **Compressive Transformer, Infini-attention** | A local exact memory plus a compressed one | There, transfer happens at eviction, in eviction order, by a fixed compression or a delta write, and the two reads are mixed by a scalar gate (Infini). Here transfer is by late writes and learned replay at any time, including input-free gap steps, and both share one softmax per block. "Transfer at eviction" is arm A5′ |
| **LoLA** (sparse caching for linear attention; cited from prior knowledge) | Items the linear memory fits poorly stay exact | Its rule for what stays exact is fixed. Here what is re-written is learned, and the ring is never emptied into the map |
| **Successor representations and features** (Dayan 1993; Barreto et al. 2017) | M is a successor-feature map of both people's futures | There, a slow parametric map is learned by TD. Here it is a state written by Monte-Carlo targets inside the forward pass, re-weighted by replay |
| **Complementary learning systems, MbPA, MERLIN, prioritised replay** | A fast episodic store and a slow learner, with replay | The slow learner there is θ under an outer optimiser. Here it is a state, so consolidation runs live with θ frozen. Mattar and Daw (2018) derive replay priority as gain × need. Here priority is a trained logit that can express both but is not set to their product |

**What EC2 can represent or learn that none of these does alone, and that neither EB3 nor EB4 does alone:**
- an exact lived moment and a consolidated expectation competing per horizon, with the not-yet-lived horizons of a moment left to the map exactly;
- a slow matrix state written both by every moment late (uniform over lived time) and by content-chosen moments again (learned), with the split learned per horizon;
- lifetimes set both by size (the yield) and by re-writing (replay), so the data can say which of the two answers holds, or that both do.

**What it is not.** It is not more expressive than a full-session Transformer with future-valued attention; that is the upper-bound baseline. The map alone is no more expressive than Gated DeltaNet with the yield. The claim is an inductive bias: bounded live cost, learned consolidation, trainable on scarce two-person data.

---

## 6. Ingredients (cited to the X-files) and what was left out

| Ingredient | X-file (reports) | Where |
|---|---|---|
| Episodic store whose values are filled in by what followed | X1 S8 (R22 A8, R25 C10, R27 Fx2, R31 J4) | V_j, per-bin offsets in eq. 1 |
| Stored records with keys recomputed under the current encoder; pointers into the stored stream | X3 A7 (R111 DI3, R112 DJ1) | ring entries are pointers; e_j recomputed |
| Evidential slot memory, per-coordinate precision | X3 A1 (R77 CA1, R78, R80) | Λ_j, π (kin: precision on the key, no mass recurrence) |
| Matrix fast-weight state written by a delta rule | X3 A3 (R79 CC5, R80 CD4) | eq. 2 |
| Yield: elastic springs back, the excess is kept | X1 U2 (R23 F5, R24, R26, R27) | eq. 3 (elementwise, a block form not used) |
| Consolidation, fast to slow transfer | X2 I19 (R52 AD3, R53 AE2, R46 X1) | ζ̃ (the leak) and replay. Kin to I19: the gate is a learned rate and a learned replay, not ‖ΔW_fast‖ |
| Learned forgetting hazard per slot | X3 B5 (R77 CA1, R78 CB2, R81 CE2) | κ_j |
| Births at zero weight | X3 B13 (R119 DQ1, R123 DU2) | **kin to**: each bin of a new episode is absent from that bin's read until lived. Born standing itself is learned |
| Event-gated write by innovation | X3 B1 (R123–R125); X2 I9 (R35, R39) | ε_j enters standing and replay logits |
| Conserved competition for capacity | X2 I12 (R39 Q3, R43 U3) | one softmax per block over episodes and columns |
| Elapsed-time step; a gap is one or more steps | X3 B7 (R79, R80 CD4, R122–R124) | ZOH gains and the exact two-rate decay; gap substeps |
| Presence as missing data | X3 B8 (R77 CA1, R120 DR1) | block masks in read and write, loss masks |
| One law in two seats; his seat reads her generator | X2 I2; X1 S2; X3 A8 | seats ●, ○ with tied weights |
| Population slow weights plus per-person fast state | X2 I5 (R53 AE1, R54 AF1); X3 D4 | W₀ and θ shared; ring, M and S per person |
| Predict what comes next for both people | X2 I32; X3 D1; X1 T1 | EB6's L_pred |
| Predictive-sufficiency bottleneck | X3 D3 (R109 DG2, R82 CF1) | EB6's code z |
| Contrast with shifted partner, real pass only | X2 I31 (R46 X2); X3 D2 | EB6's InfoNCE |
| Affect as reads of the operation | X3 C4 (R89 CM6, R112 DJ1) | §4 reads |
| Need may key a read, never shift a mean | X3 D6; X2 I23 | `need_query` port on q^● and q^ρ (off) |

**Left out, and why:**
- **EB4's learned eviction and replay count** (§0.3). A7 is the arm that restores them.
- **EB2's use trace, present-state SSM and block mixture.** The masked-attention form drops the use trace (CCEB1 EB2-S1). The present state is the fed-back read, as in EB4. Branches are kept apart in the ring but read as a mean; a mixture read is EB2's.
- **State-set internal time** (X2 I13; CCEB3 EB4-m1). Putting Δ from the state into φ would make episode keys depend on the whole forward pass, so they could no longer be recomputed from the stream. The arm `clock` puts an input-set selective scan (Mamba-style, Δ from the codes) into φ. That is recomputable but not state-set, and I say so.
- **Act residual as key** (X2 I28). ε enters standing and replay, not the key.
- **Reconsolidation of episodes** (X2 I8). Episodes are recorded data; only the map is rewritten.
- **Hand laws, named situations and certificates.** Dropped, as in the X-files.

---

## 7. Forward pass (pseudo-code, 30 lines)

```python
# B streams; seats ●,○ + replay; ring N <= N_ring (FIFO); K=128 cols; P=910 rows; G=42 blocks; d=32; R=8; 7 bins
def step(e_in, f_now, m_now, dt, u, gap, st, hist, lived):  # e_in [B,2,128] harness codes; u [B,12] controls
    e = phi(hist.window(st.t, e_in))                         # [B,2,256] moment code, seat order (●,○), causal 2 s
    c = mlp_c(cat(e, st.o @ Wo.T, u[:, None].expand(-1, 2, -1), -1))        # [B,2,256]; st.o = [o; κ] at t-1
    q, pi = c @ Wq.T, floor_sig(c @ Wpi.T, pi_lo, pi_hi)     # [B,2,32] each
    qr = c[:, 0] @ Wr.T                                      # [B,32] replay query from her context
    kE, LE, zE = st.ring.codes(hist, phi, Wk, WL)            # [B,N,32] x2, [B,N,386]; current θ, no grad (selection)
    bE = .5*log(LE).sum(-1) + log(st.ring.w/.1) + LN(zE)@wb - (st.T - st.ring.T)*softplus(LN(zE)@wk + bk)  # [B,N]
    lE = -.5*maha(q, pi, kE, LE) + bE[:, None]               # [B,2,N] quadratic features: one matmul
    lK = -.5*maha(q, pi, Kc, LK) + .5*log(LK).sum(-1) + betaK                # [B,2,K]
    J = cat(topk_in(lE, st.ring.settled, 64), topk_in(lE, st.ring.filling, 64), -1)   # [B,2,128] read set
    Yr, mr = lived(st.ring.tau.gather(J), st.T)              # [B,2,128,P] values, [B,2,128,G] block masks
    o, cov = block_masked_softmax(regrad(lE, J), Yr, mr, lK, st.M)          # eq (1): [B,2,P], [B,2,G]
    gam, lam, zt, g, pL, pR = gates(c[:, 0] @ Hw.T + Hb, b_rows, dt)        # [B,P] each; exact ZOH, λ+ζ̃ ≤ γ
    Mb = W0 + gam[..., None]*(st.M - W0 - st.S) + (lam + zt)[..., None]*st.S   # [B,P,K] decayed map
    jl = st.ring.closing(st.T, dt, bin_end)                  # [B,7] moment whose bin h closes now (-1: none)
    lr = -.5*maha(qr, 1, kE, LE) + bE; jr = lr.topk(R).indices               # replay candidates
    rho = softmax(regrad(lr, jr), -1)                        # [B,R]
    Jw = cat(jl, jr, -1)                                     # [B,7+R] writers: late, then replayed
    a = softmax(-.5*maha(regrad(kE, Jw), 1, Kc, LK) + .5*log(LK).sum(-1), -1)  # [B,7+R,K] addresses
    Y, m = lived(st.ring.tau.gather(Jw), st.T, rows=True)    # [B,7+R,P] targets; lived, present, same interaction
    om = cat(g*pL*binrows(7), (g*pR)[:, None]*rho[..., None], 1) * row_factors(u)  # [B,7+R,P] ω
    U = einsum('bjp,bjk->bpk', om*m*(Y - einsum('bpk,bjk->bjp', Mb, a)), a)   # [B,P,K]
    M = Mb + U                                               # eq (2)
    S = clamp(lam[..., None]*st.S + U, -tau, tau)            # eq (3); tau static [P,K]
    eps = m_now * (f_now - st.o[:, 0, ROWS_BIN1])            # [B,130] the read's own next-frame error
    ring = st.ring if gap else st.ring.push(tau=st.t, T=st.T, w=dt, eps=eps.detach())   # FIFO birth
    r = cat(o[:, 0], cov[:, 0], o[:, 1], cov[:, 1], c[:, 0], -1)            # [B,2*952+256] to W_z and the skip
    return r, st.replace(M=M, S=S, o=cat(o, cov, -1), ring=ring, t=st.t + 1, T=st.T + dt)
```

Notes.
- `regrad(x, idx)` recomputes the selected episodes' codes with gradient (φ on their windows). The forward values are unchanged.
- At a gap, the step is called n_gap times with δt/n_gap and `gap = 1`: no birth; `closing` returns −1, since the interaction-end mask covers every unclosed bin; reads and replay run. With n_gap = 0, only the decay of M̄ and S is applied.
- At `reset`, the ring is emptied and M = W₀, S = 0, o = 0. Store loss (ψ) empties the ring only.

---

## 8. Training recipe

- **Batch:** B = 64 streams, one "her" each (EB6).
- **Truncation:**
  - main runs at L = 600, the same as the GRU and every arm (H5);
  - the state (ring pointers and ε, M, S, o) carries across chunks;
  - each stream's first chunk starts at a random offset, so gaps fall at random places inside chunks and a share of chunks carry transfer gradient across a boundary (CCEB2 EB3-m4).
- **Paired long window (H5):** the join, A1, A2 and the GRU at L = 1,208 across one boundary, with two boundaries on a quarter of batches (EB4 objection 4), on the same data seeds.
- **Re-encoding:** at each chunk start, the codes of all live ring entries are recomputed under the current θ without gradient (≤ 25 k windows × ≈ 0.3 M multiply-adds ≈ 7.5 G per stream per chunk, cheap). Entries born within the chunk are encoded at birth.
- **Checkpointing:** every 25 steps. Estimate at B = 64 and L = 1,208 (arithmetic, not measured):
  - segment-boundary states ≈ 0.93 MB × 49 × 64 ≈ 2.9 GB;
  - one recomputed segment ≈ 25 × 64 × 2 MB ≈ 3.2 GB;
  - ring codes ≈ 1 GB.

  About 7–8 GB, inside EB6's 24 GB.
- **Optimiser:** AdamW, lr from the gate ({10⁻³, 3·10⁻⁴}), cosine decay with 1,000 warm-up steps, weight decay 0.01 (not on W₀, β_k or column keys), clip 1.0. bf16 matrix products; fp32 logits, M, S and gates.
- **Initialisation** (initialisations, not laws):
  - W₀'s columns from k-means of train-split lived-future vectors, computed by the operator in EB6's phase 0. Column keys are random on a sphere of radius 2 (CCEB2 EB4-m3: columns not identical at start);
  - r_γ log-spaced so row lifetimes span 1 min to 10 h; r_λ − r_γ so the elastic lifetime is ≈ 10 s; r_ζ small (lifetime ≈ 10 min);
  - the late-write gain per row group at ≈ 1/(bin width in frames) (CCEB1 EB3-m1), the replay share π^R at 0.5;
  - τ at 1 SD of the z-scored targets; κ_j so episode lifetimes span 10 s to 10 h;
  - born standing at −3 relative to a matching column;
  - λ_min = π_min = 0.1 and λ̄ = π̄ = 10.
- **Curriculum:**
  1. single interactions (no chaining; ψ, N_ring and n_gap fixed);
  2. chained streams with **store loss, capacity sampling and n_gap sampling on from the first chained step** (CCEB2 EB4-S1(a)).

  Each stage is stated so that a failure says where it happened.
- **Learnability gate** (EB6 §6.4: 2 % of train sessions, 2 GPU-hours), next to the GRU and arms A1 and A2. Logs every 1,000 steps:
  - κ per block (and its mean over bins);
  - the entropy of ρ and of the addresses; column-usage entropy;
  - ‖W‖ and the saturated share of S; π^L against π^R per row group;
  - NLL on interactions after store loss;
  - gradient norms on W_r, h_g, h_π, h_ζ (CCEB2 EB4-S1(c)).

  The design is "alive" if κ is stuck at neither 0 nor 1 and ‖W‖ > 0 with a gain after store loss. It stops and reports otherwise.
- **Throughput (estimates, not measurements):**
  - about 1.6·10⁶ sequential steps per epoch at B = 64 and 5–10 ms per fused step (torch.compile and CUDA graphs per chunk, CCEB2 G6), so **2.2–4.5 h per epoch**, the EB3/EB4 class;
  - arm A1′ (§9) trains as one masked-attention layer over each session with a FlashAttention-type kernel, about 0.3–0.7 h per epoch.

---

## 9. Baselines, arms, decision rule, predictions

**Arms of EC2 (each one is a configuration of the same code; parameters ± the removed ones):**

| Arm | Setting | What it is |
|---|---|---|
| **A1 store-only** | g ≡ 0, so M ≡ W₀ and S ≡ 0 | **EB2's central claim in EB2's masked-attention form:** per-bin offsets, Mahalanobis logits with floored precisions, per-key hazard on clock time, LSE coverage, values = lived futures. The columns are learned constant items (EB2's prior records) |
| **A1′ store-only, attention form** | A1 with the read feedback off (c without o_{t−1}) | One masked-attention layer, trained over each whole session with a FlashAttention-type kernel. It is exactly a one-layer instance of EB6's whole-session Transformer with future values, so the comparison with that baseline isolates "values are futures" (CCEB1 EB2-S1) |
| **A2 map-only** | episodes out of the read; ring = 600 (write buffer only); π^R ≡ 0 | EB3 after its EB repairs (exact two-rate step, λ ≤ γ, static τ), with her-seat writes. With `his_order_births` on it is EB3's two-seat write (the late share split by a learned seat softmax, so Σ ≤ g still holds) |
| **A3 map + replay, no episodic read** | episodes out of the read; ring sampled as main | Does replay help the map even when episodes are never read? |
| **A4 no yield** | τ → ∞, r_ζ = 0 | EB4's map with a FIFO store: replay and late writes without a size split |
| **A5 content-free replay** | ρ uniform over the ring | Does *which* moment is replayed matter? |
| **A5′ transfer at eviction** | replay = the entry leaving the ring | Compressive Transformer / Infini-attention style |
| **A6 Gated DeltaNet** | map-only, one bin (0–0.1 s), late write only; τ → ∞ with r_ζ = 0 (decay λ) or τ = 0 (decay γ) | the exact nesting |
| **A7 EB4 original** | EB4 as written (learned eviction, R_j in standing, no yield), with this file's coverage and harness repairs | what the FIFO ring costs (§0.3) |

**External baselines (EB6 §5.3):** GRU, Mamba-2, Gated DeltaNet (general), the whole-session Transformer, the Transformer-XL control, and the floors (his stream removed, shifted by 30 s, interactions reset).

**Metrics (EB6 §6.1):**
- L_pred by group, person and horizon bin;
- by interaction index k;
- the carry gain;
- under store loss (ψ = 1 at evaluation) and N_ring = 600 at evaluation;
- the contingency gap;
- the top-64 truncation error of eq. 1 against the full softmax on a dev subsample;
- κ per bin as a function of k.

**Decision rule (pre-registered).** EC2 counts only if it beats **both A1 and A2** on L_pred at 2–30 s, k ≥ 2, under store loss or N_ring = 600, by more than twice the seed SD and the bootstrap half-width. A1 and A2 are the store-only and map-only arms CCEB2 asked for. Otherwise it is scored as whichever arm wins.
- Claims about the yield need a win over A4.
- Claims about content replay need a win over A5 and A3.
- A1′ against the whole-session Transformer decides EB2's claim on its own.

**Ablation predictions (Principle 5), written before any training:**

| Removed or changed | Predicted change |
|---|---|
| A1 (no map writes) | With ψ = 0 and N_ring = ∞, little change within a session. Under store loss or N_ring = 600, NLL at 2–60 s rises on k ≥ 2, more at larger k |
| A2 (no episodic read) | Worse at 0.5–5 s in the minutes after a recurring moment ("the second time"); little change at 15–60 s |
| A4 (no yield) | Under store loss, the carry gain falls at the longest lags within a chain. The learned rates of A4 settle between the join's fast and slow rates |
| A5 (uniform replay) | Under store loss, NLL rises more on moments similar to the early parts of earlier interactions than on their ends |
| n_gap = 0 at evaluation | The first minute after store loss is worse than with n_gap = 8; later minutes recover |
| ψ ≡ 0 in training | The learned π^R and g fall; κ rises; ‖W‖ is smaller |
| standing without log w_j | Frame-rate dropout at δt = 0.3 s shifts κ toward columns |
| π^L ≡ 0 (replay only) | Worse at k = 1 (no per-moment writes before replay picks them). No sign predicted at k ≥ 2 |
| A7 (EB4 original) | Better than EC2 only for moments older than N_ring under N_ring = 600. No sign predicted elsewhere |

---

## 10. Configurations the operator chooses (none decided here)

| Configuration | What it sets | Training (Seamless) | Live default |
|---|---|---|---|
| `N_ring` | ring length (capacity), via ν in u | sampled {∞, 4096, 600} | the operator's (36,000 suggested only for the cost figure) |
| `bins` | horizons of a value | 7 bins to 60 s | same |
| `R`, `top_read` | replay and read breadth | 8; 64 + 64 | same |
| `absence_clock` (**own.time**) | which Δt the decays, standing ages and hazards see on gap steps: raw, warped, or stopped | EB6's sampled gap | the operator's |
| `partner_drain` (**mourn.drains**, a separate row) | an extra decay on gap steps applied only to content specific to the absent partner: episodes with his tag (in κ_j), and his plastic map if `partner_maps` is on | none (one partner per stream) | the operator's |
| `partner_maps` | one W per partner beyond W₀ | off | the operator's |
| `gap_steps` | n_gap replay substeps per absence | sampled {0, 1, 8, 32}, given in u | the operator's |
| `store_persistence` | whether the ring and stream survive restarts and upgrades; sets ψ in u. M and S survive either way unless reset | ψ sampled {0, 0.1, 0.25, 0.5, 1} | the operator's |
| `map_decay_floor` | floor on r_γ, possibly 0 | none (learned) | the operator's |
| `k4_reading` | masks his rows of stored values and his rows' write factor s_p for live writes; his features stay in φ as conditioning | sampled per stream as EB6 (as trained 0.5, condition-only 0.25, shadow 0.25), code in u | the operator's |
| `self_write` | her rows' write factor s_p ∈ [0, 1] (whether her own acts are written as her lived future) | sampled uniform, in u | the operator's |
| `need_acts_stored` (**ϑ_N**) | mix between need-free and realised act in what the stream records as hers | n/a on Seamless | the operator's |
| `need_query` | a deficit enters only q^● and q^ρ as + G_need d, G_need ≥ 0, zero at d = 0 | off | the operator's |
| `data_clip` (with `innovation_bound`, the **singular evening** row) | the clip level on z-scored values and targets; ∞ allowed. Boundedness (§3) is argued from the decay, not from the clip | a tracking-glitch level, logged share clipped | the operator's |
| `birth_ticks` | births only on 100-ms ticks at higher live frame rates | on | on |
| `prune_stream` | drop stream frames no live entry points into | on | on |
| `his_order_births` | his-order moments also born into the ring (EB3's two-seat write) | arm | off |
| `clock` | an input-set selective scan inside φ (§6) | arm | off |
| `address_map` | softmax or sparsemax addresses (both on the simplex; eigenvalue bound kept) | softmax | softmax |

- `own.time`, `mourn.drains` and `partner_drain` are separate rows. The first two are never merged.
- The data clip follows the same row as the influence caps. The yield's τ is learned and is not a cap: an excess beyond τ lasts rather than being cut.
- There is no new fixed text for Claude.

---

## 11. What of the state could reach Claude (Principle 4; nothing decided)

These are handles only, each a quantity the operation already computes, and none shown to Claude as numbers or words:
- **R2-store:** the pointers τ_j of the episodes most read from her seat select verbatim lines near those moments (the words that followed lived moments like this one). This is EB6 §7.3's EA2 row, selection only.
- **R1-habit and R3-hazard:** through the harness head, as EB6 §7.2.
- **The read's split κ** and the **lasting write size** ‖shrink(λS + U)‖ as optional weights on R2 relevance (which moments changed her lastingly).

A draft score built from the forecast of his response is `seek.forecast` (L27) and is the operator's. It is not proposed. Whether any handle is wired, and with which quantity, falls under `send_snippets`, K9, Q36 and K4, all undecided.

---

## 12. Every EB critic objection to EB4 (and to EB2, where the store-only arm takes it over), with its repair

**EB4**

| Objection (source) | Repair in EC2 |
|---|---|
| Episode and column values not commensurate (CCEB1 EB4-S1) | Eq. (1) is a softmax per block over the columns and the episodes whose block is lived. That is the coverage-normalised read, exactly (identity checked privately). κ is an output |
| Standing can rise after eviction (CCEB1 EB4-S2) | **Gone.** The ring is FIFO and there is no R_j. Standing falls monotonically with age (κ ≥ 0) and is otherwise fixed at birth |
| Column share depends on how many episodes match (CCEB1 m1) | κ per block is in the read vector and logged. Columns have their own precisions and standings, which act as their own temperature and level |
| Top-R replay is a straight selection (CCEB1 m2) | Stated. A Gumbel top-k in training is an arm if W_r gets no gradient in the gate |
| No yield (CCEB1 m3) | Restored as eq. (3), with the exact two-rate step and λ ≤ γ |
| Training devices should sit in the harness (CCEB1 m4) | Store loss, capacity and n_gap sampling are harness-side stream options, logged separately; the candidate only reads u |
| Transfer gets gradient from one boundary ahead, only when columns are read (CCEB2 EB4-S1) | (a) store loss and capacity sampling from the first chained step; (b) columns' own precision and standing by default (the s_K role); (c) gradient-norm logs on W_r, h_g, h_π, h_ζ; plus random chunk offsets and the paired 1,208-step / two-boundary run |
| Interface too narrow (CCEB2 EB4-S2; EB6 H3) | `history` and `lived` handles, both in the leak test |
| Births per frame; no lived-time weight (CCEB2 EB4-S3) | log(w_j / 0.1 s) in standing; `birth_ticks` as a configuration |
| Gap substeps; learned gap (CCEB2 m1; G7) | Substeps with the same total δt and presence 0 (H6); EB6's sampled gap |
| Interaction-end masks of values (CCEB2 m2; G3) | Through `lived`, for read values and replay targets alike |
| W₀ columns identical at start (CCEB2 m3) | k-means initialisation from train lived futures (operator's phase 0); column-usage entropy logged |
| Cost (CCEB2 m4) | 2.2–4.5 h per epoch (§8); A1′ at 0.3–0.7 h |
| Shared facts G1 (parity), G2 (gap presence 0), G3 (cut futures), G4 (no noise), G5 (checkpointing), G6 (launch-bound), G7 (equal gap, truncation, lookahead), G8 (in-loop head) (CCEB2) | All met (§2, §8). The in-loop forecast is the read's own first bin, so no extra head |
| Replay during absence trained only at 8 steps (CCEB3 EB4-S1) | n_gap sampled {0, 1, 8, 32} and given in u; EB6's sampled gap |
| Store dropout at a hand-chosen rate (CCEB3 EB4-S2) | ψ sampled per stream and given in u; live, `store_persistence` sets ψ |
| State-set clock lost (CCEB3 m1) | Arm `clock`, input-set; why not state-set is stated (§6) |
| B13 cited for −3 births (CCEB3 m2) | Cited as "kin to". Per-bin offsets make each bin of a new episode absent from that bin's read until lived |
| Births per frame (CCEB3 m3) | Lived-time weight; `birth_ticks` |
| One clock for `own.time` and `mourn.drains` (CCEB3 m4, G1) | Two rows plus `partner_drain`, with a partner tag on episodes and `partner_maps` |
| The 5-SD clip at the singular evening (CCEB3 m5, G3) | `data_clip` in the `innovation_bound` row; bounds argued from decay |
| Learned gap fits a fiction (CCEB3 G2) | Sampled gap |
| EB4's own: joint softmax may settle on one system; replay collapse; one-boundary reach; short sessions; stream retention; sequential training; clock (EB4 §12) | Store loss and κ logs; no R, so no collapse loop; paired two-boundary run; long rates stated as untested; `prune_stream`; EC2 stays sequential (the clip prevents a WY form); `clock` arm |

**EB2, where arm A1 takes it over**

| Objection (source) | Repair in EC2 / A1 |
|---|---|
| The read is exactly masked softmax attention; use it (CCEB1 EB2-S1) | Eq. (1) is that form (per-bin offsets, quadratic features, per-key slope, LSE coverage). There is no use trace. A1′ trains with a FlashAttention-type kernel |
| Precision normaliser without a floor (CCEB1 EB2-S2) | Λ, π ∈ [0.1, 10]; read entropy and never-read share logged (EB6 collapse detector) |
| Prior records with T = −∞ give ∞·0 (CCEB1 m1; CCEB2 m1) | No prior records; columns have no age term |
| Use-trace bound (CCEB1 m2) | No use trace |
| Stored h_j stale under θ (CCEB1 m3) | No stored state. Codes are recomputed from pointers. ε_j is stored data (detached), stated |
| 1e-6 coverage clamp (CCEB1 m4) | Removed: unlived blocks are not in their softmax |
| Masked value tensor materialised each step (CCEB2 EB2-S1) | Settled/filling split: top 64 of each, per-block masks only on gathered episodes |
| Offline speech in values and residual (CCEB2 EB2-S2; CCEB3 m5, G5) | Values and ε use live channels only |
| Each person as "her" in every pass (CCEB2 EB2-S3) | One "her" per stream (EB6) |
| Births inside a chunk; interface; in-loop head (CCEB2 m2, m3) | Encoded at birth; `history`/`lived` handles; the read's first bin is the in-loop forecast |
| Throughput (CCEB2 m4) | A1′ at 0.3–0.7 h per epoch |
| Learned gap (CCEB2 m5; CCEB3 m6, G2) | Sampled gap |
| Line (1) got longer (CCEB3 EB2-S1) | Line (1) is 77 symbols against EB2's 164 |
| Nothing consolidates (CCEB3 EB2-S2) | The join's map. A1 is only an arm, and capacity is sampled |
| Hand bounds c̄, caps (CCEB3 m1) | No use term. Precision bounds are stability devices; the share at the bounds is logged |
| Per-channel 2 × 2 seat map (CCEB3 m2) | The seat read goes to an MLP over all blocks, so cross-channel mapping is unrestricted |
| B13 (CCEB3 m3) | "Kin to", as above |
| Coded turn one-hots (CCEB3 m4, G4) | The core reads only continuous live streams |
| One clock row (CCEB3 m6, G1) | Two rows plus `partner_drain` |

---

## 13. Objections I can see now, each with a repair

1. **The far bins of the map are written about 450 times per neighbourhood** (overlapping 15–60-s means). *Repair:* the late gain is initialised per bin by 1/bin width, and the yield's τ is per row, so far rows can hold a smaller elastic band. Log saturation per bin.
2. **Late writes and replay may write the same moment twice in one step** (a moment whose bin closes and is also replayed). Σω ≤ g still holds, so the bound is kept. This is double weighting, not instability, and π learns around it.
3. **One soft address per moment spreads a write over columns**, so whether it exceeds τ depends on address sharpness. Sharpness is learned (Λ_k). *Repair:* the `address_map` arm (sparsemax). Log address entropy.
4. **The FIFO ring at 10 Hz covers one hour at N_ring = 36,000.** Beyond that, exact recall is gone. *Repair:* a strided ring (births every k frames, with w_j carrying the stride) as a configuration. It costs late writes at exact delays for skipped frames, so `birth_ticks` and the stride are kept apart.
5. **Sequential training.** The clip in (3) prevents the chunkwise WY form. *Repair:* none inside the operation. A1′ and A6 are chunk-parallel, so most arms are cheap.
6. **Rates beyond a session cannot be identified** (EB6 §1.2). *Repair:* `map_decay_floor`, `absence_clock` and `partner_drain` are configurations, and persistence beyond a session is stated as untested.

---

## Summary

- **Three equations, CCEB1's join, kept at three lines:** a per-block masked read over the ring's lived episodes and the map's columns; the map written by late writes (EB3) and learned replay (EB4), both against the decayed map; and the yield with an exact two-rate step.
- **Length:** the same count as EB4 and EB3. By symbols it is 219 against EB4's 235 (or 249 with standing inlined) and EB3's 219. The where-list is longer than EB4's.
- **Size:** ≈ 0.92 M core parameters; a map of 2 × 116 k numbers; about 15 M multiply-adds per frame live at a one-hour ring; 2.2–4.5 h per epoch.
- **Given up against EB4:** learned eviction and replay count (A7 measures the cost).
- **Gained:** the yield, late writes, exact coverage, and EB2's attention form as its store-only arm.
- **The map converges** to a replay-weighted ridge regression of lived futures on addresses, with size choosing the clock entry by entry.
