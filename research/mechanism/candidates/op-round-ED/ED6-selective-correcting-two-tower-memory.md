# ED6: two towers with a selective, correcting memory

Designer ED6, round ED, 2026-12-21. Slot: **EC5 deepened.** The slot asks for five changes. (a) A learned write gate at eviction and the delta write by default, so the lasting memory selects and corrects. (b) A normaliser that stays bounded over months. (c) Corrected nesting claims: window 0 is scalar-decay linear attention, and the whole-session Transformer is nested only as a two-tower model. (d) The drain given as an input when it is sampled. (e) K4's word clause as a configuration. Every EC critic objection to EC5 is answered in §13.

No training, no data and no simulation were run. A private check in /tmp/claude-0/ED6/chk.py confirms algebra that the text derives, and is not evidence:
- the write of line (2) splits exactly into a gated-linear-attention part and a 64-vector prior scan (error 9·10⁻¹⁵);
- the normaliser row stays in [n₀, 1] over 5,000 random writes;
- the default write is the expected delta update under a one-hot address drawn from φ (error 10⁻¹⁷);
- the ω initialisation values;
- the parameter count, 1.005 M.

---

## The three equations

Two streams σ ∈ {∘ her, • him}. A reading seat s ∈ {∘, •} uses **the same weights** in both seats. A tick t (100 ms, or longer under dropout) has elapsed step δt_t and gap flag g_t. The equations hold per head and per layer; those indices are dropped.

$$
\textbf{(1) read}\qquad o^s_t=\frac{A^s_{t,\,1:d_v}}{A^s_{t,\,d_v+1}},\qquad A^s_t=\sum_{\sigma\in\{\circ,\bullet\}} e^{\,q^s_t\cdot e_{s\sigma}}\Big[\sum_{i\in(t-W,\,t]}\pi^\sigma_i\,e^{\,q^s_t\cdot k^\sigma_i/\sqrt{d_k}\;+\;F^\sigma_t-F^\sigma_i}\;\tilde v^\sigma_i\;+\;e^{\omega}\,M^\sigma_t\,\phi(q^s_t)\Big]
$$

$$
\textbf{(2) memory}\qquad M^\sigma_t=\underbrace{\Big[M^\sigma_0+e^{\,F^\sigma_t-F^\sigma_{t-1}}\big(M^\sigma_{t-1}-M^\sigma_0\big)\Big]}_{\bar M^\sigma_t}\Big(I-\beta^\sigma_t\,\mathrm{diag}\,a^\sigma_{t-W}\Big)+\beta^\sigma_t\,\tilde v^\sigma_{t-W}\,a^{\sigma\top}_{t-W}
$$

$$
\textbf{(3) clock}\qquad F^\sigma_t=F^\sigma_{t-1}-(1-g_t)\,\delta t_t\,\mathrm{softplus}\big(w^\sigma_f\cdot[x^\circ_t;x^\bullet_t;c_t]+b^\sigma_f\big)-g_t\big(\tilde{\delta t}_t\,\mathrm{softplus}(\rho^\sigma)+\delta t_t\,r^\sigma_{\rm drain}\big)
$$

At each tick the lines are evaluated in the order (3), (2), (1).

**What changed from EC5.**
- Line (1) and line (3) are EC5's lines. The memory's feature map φ now sums to 1, and r_drain is now also an input, through c_t.
- Line (2) is new. EC5's additive outer product becomes a correcting write. Each column of M moves toward the evicted value in proportion to that column's address weight, with a gain set by a learned gate at eviction.
- One write rule now covers the value rows and the normaliser row, which is what bounds the normaliser (§2).

**The objects (projections and data; none is a further equation).**
- **Two token streams.** The tokens are computed twice from the same weights, and the two computations coincide unless an operator factor filters something.
  - **Read stream.** h^σ_t ∈ ℝ^{128} is stream σ's token at the layer's input, as in EC5. At layer 0 it is EB6's shared encoder output E_in(x^σ_t) plus a linear projection of c_t. Between layers sits a standard pre-LN block: h ← h + W_o[o_heads], then h ← h + MLP(LN h), with widths 128 → 768 → 128 and GELU. The block is identical in both towers. Queries, and the keys and values in the **window** of line (1), come from this stream. x = LN(h).
  - **Write stream.** ĥ^σ_t is the same two-tower computation run on the inputs as the operator lets them **write**:
    - his channel groups scaled by `k4_write` (face, head, voice, words);
    - her own stream as set by `need_acts_stored` (ϑ_N).

    Everything that enters lines (2) and (3) comes from the write stream: the keys and values written at eviction, the addresses a, the gates in β, and the clock rates. The write stream's own reads use its own window and the same memories.
  - When every factor is 1 and her stream is unchanged, ĥ = h, and only one pass is run (§6, §8).
- **Queries.** q^s_t = W_q x^s_t + G_need d_t. G_need is the configuration `need_query`: zero and frozen on Seamless (X3 D6).
- **Keys with a per-head lag, resampled by time.** k^σ_i = W_k LN(h^σ(T_i − d_h)), where h^σ(T) is the **linear interpolation in time** between the two processed steps that bracket T (a stated primitive). The head lags are d_h ∈ (0, 0.1, 0.5, 2, 10, 30) s (configuration `reach`). Each processed step makes exactly one key per head at exactly lag d_h, whatever the frame jitter (§7).
- **Values as what followed.** ṽ^σ_i = [W_v h̄^σ_i ; 1] ∈ ℝ^{d_v+1}. h̄^σ_i is the time-weighted mean of stream σ's tokens over (T_i − d_h/2, T_i], from prefix sums of δt·h and δt. For d = 0 it is h^σ_i. The constant 1 makes the last row of A, and of M, a normaliser.
- **Seat relation.** e_{sσ} = e_same if σ = s, otherwise e_other (two vectors per head). This is dGSLM's self-attention and cross-attention merged into one softmax, with no seat identity.
- **Feature map on the simplex.** φ(x) = ½[softmax(W_φ x) ; softmax(−W_φ x)] ∈ Δ^{63}, LoLCATs' Hedgehog map halved so that it sums to 1. The scale of W_φ is learned, so φ can approach one-hot.
- **Address of a written entry.** a^σ_i = φ(k^σ_i) / ‖φ(k^σ_i)‖_∞ ∈ [0, 1]^{64}, with its largest entry equal to 1. This is the gain divided by the key's largest entry (CCEC1's repair to EC1), applied here.
- **Write gain at eviction.** β^σ_t = w^σ_{t−W} · e^{F^σ_t − F^σ_{t−W}} · sigmoid(u^σ_g · [x̂^σ_{key}; x̂^σ_{box}; c_t] + b^σ_g) ∈ [0, 1]. The sigmoid is the **eviction gate**, one projection per head and stream. It reads the write-stream tokens that formed the evicted entry: LN of the interpolated key moment, and LN of its box mean.
- **Read and write weights.**
  - π^σ_i ∈ [0, 1] is stream σ's live presence at tick i, times 1[the key moment, the box window and i lie in one interaction]. A gap tick has π = 0.
  - w^σ_i = π^σ_i · `self_write` for σ = ∘, and π^σ_i · max_g `k4_write`_g for σ = •. At the strictest K4 setting (all groups 0), his store is not written at all.
- **Memory.** M^σ_t ∈ ℝ^{(d_v+1)×64} per stream, head and layer. Its rows 1..d_v are values. Its last row n^σ_t ∈ ℝ^{64} is the **coverage**.
  - M^σ_0 is a trained population prior. Its value rows are free; its coverage row is n₀ = sigmoid(θ_n) ∈ (0, 1)^{64}.
  - ω is a learned log-scale per head and stream.
- **Configuration vector.** c_t = (`self_write`, `k4_write` ×4, log δt_t, g_t, r_drain, 1/c_δ) ∈ ℝ⁹, fed to E_in's projection, the clock gate and the eviction gate. The last two entries are the sampled drain (repair of CCEC3 m1) and the sampled clip level (G1).
- **Gaps.** On a gap tick, δt_t is the sampled true gap (harness v3: 0 with probability 0.1, otherwise log-uniform on [10 s, 1 day]). δt̃_t is the configured `absence_clock` (raw, warped or stopped). r^•_drain is the configured `partner_drain` and r^∘_drain = 0 (with `partner_drain_scope` = pair, r^∘_drain = r^•_drain; §6). ρ^σ is the learned gap rate.
- **Read vector to the harness.** r_t = LN(h^{∘,L}_t), her tower's top read-stream token (d_r = 128).

**Standard primitives used.** Matrix products, exp, softmax, sigmoid, softplus, LayerNorm, a stated MLP, linear interpolation in time, a causal time-weighted box mean, a ring buffer of the last W ticks (the KV cache), and a cumulative sum.

**Honest count.**
- **Three display lines per layer, each assigning one quantity:** o (with A a named sub-expression), M (with M̄ underbraced, as EC1 does) and F.
- The layers are stacked with the standard residual block between them, as attention is stacked. CCEC1 accepted this count for EC5. Per CCEC3 m5, I state what is applied per tick: **three lines per layer, plus the standard block, in three layers**.
- The write stream is not a fourth line. It is the same three lines and block applied to filtered inputs, the way two towers are the same tower applied to two streams.
- **Against EC5:**
  - Lines (1) and (3) are unchanged.
  - Line (2) is about the same length: EC5's w·e^{ΔF} factor moves into β, and the factor (I − β diag a) is added.
  - The where-list has three more items: the eviction gate, the address a, and the write stream.
  - **Overall slightly longer than EC5, about 5 %, all of it in the where-list.** Equal by equation count.

---

## In words

- **Two towers, one weight set, as in dGSLM.** Each tick, both people's live features become one token each. Every layer lets each tower read both streams.
- **Exact recent past.** Over the last W ticks (default 300), the read is softmax attention with a per-stream forget clock (the Forgetting Transformer). Each head matches the present against moments a fixed time ago and returns what followed them.
- **A lasting memory that selects and corrects.**
  - When an entry leaves the window, a learned gate decides how strongly it is written. The gate looks at the moment and at what followed it.
  - The entry is written to the columns its key addresses, and each column moves **toward** the entry's value. It is not added on top.
  - An association that later turns out wrong is therefore overwritten by what actually followed when its context recurs. Columns its context never touches keep what they hold.
  - What lasts is decided by:
    - the gate (content);
    - by later writes to the same columns (correction);
    - by the clock (time and absence).
- **Bounded by construction.** Every column of M is a convex combination of the prior's column and the values written into it. The normaliser row is therefore in [n₀, 1] after any amount of living. The memory counts as at most e^ω pseudo-moments in the read, and as fewer where the present is unfamiliar.
- **Who wrote it, and how fast it fades.** Each stream has its own memory and its own clock. Over an absence, the fade is a learned rate times the configured clock. His stream can additionally be drained by an operator configuration, which the operation is told about.
- **What the operator may keep from lasting.** His face, head, voice or words, and her need-laden acts, can be kept out of everything that lasts. They still condition the 30-s window (K4b).

---

## 1. Primary sources and what each gives

Read in the original this round:
- **Infini-attention** (Munkhdalai et al. 2024, arXiv 2404.07143, eqs. 7–10).
  - The memory read is σ(Q)M/(σ(Q)z).
  - The "linear + delta" write is M ← M + σ(K)ᵀ(V − σ(K)M/(σ(K)z)).
  - **The normaliser z stays additive in both variants**: z ← z + Σ σ(K_t). The two reads are mixed by a scalar gate.
  - So the repair EC5's critics named, "Infini's delta form", corrects the values but **does not by itself bound the normaliser**: z still grows linearly in lived time. ED6 writes the normaliser row with the same rule as the values. That is what bounds it.
- **Gated DeltaNet** (Yang, Kautz and Hatamizadeh, ICLR 2025, arXiv 2412.06464, eq. 10). The recurrence is S_t = S_{t−1}(α_t(I − β_t k_t k_tᵀ)) + β_t v_t k_tᵀ, with L2-normalised keys and β_t ∈ (0, 1). It is the online-gradient reading: one step on ½‖S k − v‖².

Used from EC5's reading (dGSLM, Moshi, NTPP, LoLCATs, the Forgetting Transformer), checked again where cited:
- **LoLCATs** (Zhang et al., ICLR 2025): sliding-window softmax plus linear attention under one normaliser; the Hedgehog feature map; the attention-transfer loss.
- **Forgetting Transformer** (Lin et al., ICLR 2025): logits q·k + Σ log f; softmax with a scalar forget gate is gated linear attention with the exponential kernel.
- **dGSLM** (Nguyen et al., TACL 2023): two weight-tied towers with cross-attention.

Cited by name and form, not reread this round:
- **Titans** (Behrouz, Zhong and Mirrokni 2024): a neural memory written by a surprise-driven gradient step with momentum and a forget gate.
- **DeltaNet** (Schlag et al. 2021; Yang et al. 2024).
- **Gated Slot Attention** (Zhang, Yang et al. 2024) and ABC (Peng et al. 2022): bounded slot memories with coupled gates.
- **CIFG LSTM** (Greff et al. 2017): coupled input and forget gates.

**What line (2) is, in their terms.**
- It is **one online gradient step** on L_w(M) = ½ Σ_j a_j ‖m_j − ṽ‖² ("each addressed column should equal what followed"), with step β, taken after the clock's relaxation toward the prior. Each column moves by β a_j (ṽ − m̄_j).
- **With a one-hot address it is exactly the delta rule** (DeltaNet; Gated DeltaNet with the scalar clock as α and relaxation toward M₀). With a spread address, it is the **expected delta update when the address is drawn as one column from φ** (checked privately), with the gain divided by the largest entry.
- **Per column, it is a slot with coupled input and forget gates**, as in CIFG and Gated Slot Attention: m_j ← (1 − i_j) m_j + i_j ṽ with i_j = β a_j. Here the slots' input gates are the key's own feature map, so the address and the gate are one object.
- **The full DeltaNet write** (M̄ + β(ṽ − M̄ â)âᵀ, with â = φ/‖φ‖₂) corrects across columns as well. It cannot keep the normaliser positive without a clip: a cross-column correction can drive an entry of n below 0. It is therefore an arm (§6), with its own read.

---

## 2. Why the normaliser is bounded over months

- Take a column j of M. The clock step gives m̄_j = e^{ΔF} m_j + (1 − e^{ΔF}) M_{0,j}, a convex combination.
- The write gives (1 − β a_j) m̄_j + β a_j ṽ, also convex, because β ∈ [0, 1] and a_j ∈ [0, 1].
- **So every column stays in the convex hull of {M_{0,j}} ∪ {every ṽ written into it}.** This holds for every clock rate, every gap and every number of writes, with no floor and no clip.
- The last coordinate of every ṽ is 1. So the coverage obeys **n_j ∈ [min(n_{0,j}, 1), max(n_{0,j}, 1)] = [n_{0,j}, 1]**. The check: 5,000 random writes keep n in [0.0400, 1.0000] for n₀ ≥ 0.03999.
- The read therefore holds the memory to a mass of **e^ω nᵀφ(q) ∈ [e^ω min n₀, e^ω]** for every query, at any age. Value rows are bounded by the largest value ever written.
- **What this changes against EC5** (CCEC2 S1):
  - EC5's mass grew toward 1/(1 − e^{−rδt}) entries: about 3.6·10⁵ for a 10-h head, against at most 1.8·10⁴ in a 30-min training stream.
  - Here the mass saturates per column, within the number of writes needed to fill the columns a stream uses. That is minutes of living (§7), so a training stream reaches the same range the months will.
  - The window/memory balance live is inside what training saw. Logged against stream length anyway (§8).
- **What it costs.** The memory no longer counts how much was lived. A column written once at β = 1 and a column written ten thousand times have the same mass.
  - "How often" survives only as how fully n_j has risen from n₀ when β is small.
  - This is the price of a bounded normaliser without a clip. EC6's certainty, or EC1's yield, is what would add evidence counting (a further line, §10).

---

## 3. Corrected nesting claims

- **W = 0 (`N-lin`).** The window is empty, and the evicted entry is the present one.
  - Under `memory_write = additive` (EC5's line (2)), line (1) is **normalised linear attention with a scalar, data-dependent decay** (RetNet or Mamba-2-SSD type, with a positive Hedgehog map and a normaliser). **It is not GLA**: GLA's decay is per key dimension and free (CCEC1 m2).
  - Under the default write, it is normalised linear attention with the scalar clock **and** a per-feature retention 1 − β a_j **tied to the write**. That is a coupled-gate slot memory, not GLA: GLA's per-feature decay is independent of its write.
  - The arm `memory_decay = per_feature` (§6) adds a free per-feature decay, and with it W = 0 contains a normalised GLA.
  - In both, ω no longer weighs window against memory at W = 0; it only weighs the two streams' memories against each other.
- **W = ∞ (`N-full`).** The memory is never written. Line (1) is **two-tower Forgetting-Transformer attention over the whole session**, with lagged, future-valued heads. With every lag 0 it is two-tower FoX.
  - **EB6's whole-session Transformer is not nested.** It is one tower, one token per tick holding both people, with rotary positions on elapsed seconds and no forget gate.
  - The nearest configuration is {W = ∞, lags 0, towers merged into one token (N-one-tower), clock on}. That is a one-tower FoX, and it differs from EB6's model in using a forget clock instead of rotary positions. It is reported under that name, not as EB6's baseline.
  - So N-full is the upper envelope **of this family only**. EB6's one-tower model stays a separate general baseline, and whether the harness keeps both is the harness's choice (CCED2).
- **The additive arm is EC5** exactly (line (2) replaced by EC5's).
- **EC2.** CCEC3 states that EC5's line (2) with a delta write is EC2's arm A5′ (transfer at eviction, no yield), in two towers and three layers. I take that from CCEC3 and EC2's table, not from a re-derivation. The difference: EC2's map rows are features and its reads per block; ED6 writes learned value projections per head.
- **EC1's GDN arms.** ED6 at W = 0, one layer, one-hot φ, lags equal to EC1's bins, and the per-feature arm sits beside them. It is not equal, for the reason CCEC1 gives: values are learned projections, not features.

---

## 4. Shapes, parameters, state, cost

**Defaults.** L = 3 layers, d = 128, H = 6 heads, d_k = d_v = 32, d_φ = 64, W = 300 ticks, lags (0, 0.1, 0.5, 2, 10, 30) s, c_t ∈ ℝ⁹.

| Parameter, per layer | Shape | Count |
|---|---|---|
| W_q, W_k, W_v | 3 × 128 × 192 | 73,728 |
| W_o (+ bias) | 192 × 128 + 128 | 24,704 |
| W_φ, per head | 6 × 32 × 32 | 6,144 |
| e_same, e_other | 2 × 6 × 32 | 384 |
| ω (per stream, head) | 12 | 12 |
| forget gate w_f, b_f | 2 streams × 6 heads × (256 + 9) + 12 | 3,192 |
| **eviction gate u_g, b_g** (per stream, head; head-specific inputs) | 2 × 6 × (256 + 9) + 12 | 3,192 |
| ρ (gap rate) | 12 | 12 |
| M₀ (values and θ_n, per stream, head) | 2 × 6 × 33 × 64 | 25,344 |
| two LayerNorms | 4 × 128 | 512 |
| MLP 128 → 768 → 128 | | 197,504 |
| **Per layer** | | **334,728** |
| **Core, 3 layers + c projection (9 × 128)** | | **≈ 1.005 M** (inside EB6's 1.0 M ± 10 %) |

- Arm `memory_decay = per_feature` adds W_α: 2 × 6 × 265 × 64 ≈ 0.2 M per layer. The MLP narrows to 640 to stay in budget.
- Arm L = 1 (CCEC1 m4): MLP 128 → 3,328 → 128 gives ≈ 0.994 M.
- Outside the core: E_in, W_z, the decoder D, and the codebook-0 head for L_code (128 → 2,048, 0.26 M, both seats share it).
- **G_need** is a 6 × 32 × d_need map, zero and frozen on Seamless; not counted.

**Inputs.** For each stream: the E_in token (128), the presence π (1), the write weight w (1) and the clock sources. Shared: c_t (9), δt, δt̃, g_t, T_t. Live, these arrive per tick at the 100-ms `live_tick`. **Output:** r_t ∈ ℝ^{128}; his top token as well.

**State per stream pair, live.**

| Item | Shape | Numbers |
|---|---|---|
| window keys and values, both streams | 3 × 2 × 6 × 300 × (32 + 33) | 702,000 |
| clock offsets F_i − F_t, π_i, w_i | 3 × 2 × 300 × (6 + 2) | 14,400 |
| token ring for interpolated keys and box means | 3 × 2 × 300 × 2 × 128 | 460,800 |
| **memories M (all that runs for months)** | 3 × 2 × 6 × 33 × 64 | **76,032** |
| clocks F_t | 3 × 2 × 6 | 36 |

- **About 1.25 M numbers, 2.6 MB** (ring in fp16, M in fp32), as in EC5.
- **With a filtered write stream active** (any K4 group < 1, or ϑ_N set to need-free), the window and the ring exist twice: about **2.4 M numbers, 4.9 MB**. M is still 76 k numbers, because only the write stream writes it.
- F is re-based each tick (only differences are used).
- Training holds M as P + M₀ diag(s) (§7). Live, M itself is held.

**Cost per tick (both towers, all layers).**
- Window read: ≈ 0.47 M multiply-adds per layer.
- Memory read and write: ≈ 0.09 M per layer (the write is a 33 × 64 rank-one update plus a column scaling).
- Gates: ≈ 0.01 M per layer.
- Projections and MLP: ≈ 0.60 M per layer.
- **Total ≈ 3.5 M multiply-adds per tick** (35 M/s at 10 Hz). **≈ 7 M with the write stream active.** Negligible on the Mac.
- O(W) per tick; O(1) state growth.

---

## 5. Training data and objective

**Data.**
- Seamless Interaction, `official_split = train`, both people, 100-ms frames, through EB6's session cache and stream iterator. Sessions are chained in a fresh random order each epoch.
- Evaluation on `eval_disjoint` dev and test, and on the `v3_split` test.
- Similar corpora only if extracted with training/data/'s pipeline.
- Voice-only corpora (Fisher) only as the `pretrain_voice_only` arm, off.

**Inputs, live parity only.**
- face_bs, presence, head, the voice columns with `vad_live`, Mimi codes (the last complete 80-ms code frame), `stt_word_emits`, and live-rebuilt text.
- Offline `speech`, word onsets and released segments are loss targets only.
- No coded turn one-hots enter the core.

**Her live sources (harness v3, F3).** Each channel of her stream has one named live source:

| Her channel | Live source |
|---|---|
| face_bs, presence, head | the rendered ARKit weights and head pose of her avatar, resampled by timestamp to the 100-ms frame (presence 1 while rendered) |
| voice columns, `vad_live` | engine/boundary/voice.frames run on her Kokoro TTS audio |
| Mimi codes | rustymimi on her Kokoro TTS audio (M7 parity to be measured) |
| `stt_word_emits` | her TTS word timings, emitted at the observed-form delay |
| live text | her sent utterance, embedded by engine/boundary/embed.py when its audio ends, under `text_lag_s` |

- `own_privileged` (her intended act instead of the observed one) stays EB6's open configuration, off.
- **Bleed (F4).** The Mac parity check measures his `vad_live`, voice and Mimi codes while only she speaks. ED6 adds one read: **his store's write share during her-only speech.** If her voice leaks into his microphone, it is written into M^• as his.

**Objective.** EB6's formula 2 from r_t, with the v2 and v3 amendments: H1's shared linear path, a 60-s lookahead, τ_max = 60 s, and the one gap law. Two candidate-specific terms are added and logged separately:

  L = L_pred + β·KL_fb + α·L_NCE + α_code·L_code + α_ker·L_ker

- **L_code** (configuration `code_target`, default on, α_code = 0.1).
  - Cross-entropy of **the next native codebook-0 frame** of both streams, read from each seat's top token.
  - Precisely: with j(t) = ⌊1.25(t+1)⌋ − 1, the index of the last complete code frame (loader.py), the target is c₀[j(t) + 1]. That frame completes within 80 ms.
  - The session cache stores the native 12.5-Hz codebook-0 sequence beside the per-frame codes (25 bytes/s). This answers CCEC2's question of which frame the target is.
  - Masked by audio presence and cut at the interaction end.
  - **His half is weighted by the K4 row's weight for the group the codes belong to** (`w_other_voice`, or `w_other_words` if the operator counts codebook 0 as words). Reported both with his half on and with it off (CCEC3 m2 / G5).
- **L_ker** (configuration `kernel_match`, default on, α_ker = 0.1).
  - The LoLCATs transfer loss on window pairs: the cross-entropy between the exact window weights (stop-gradient) and the kernel weights e^ω φ(q)ᵀφ(k_i) e^{F_t−F_i}.
  - **Its role changes from EC5.** It no longer continues a sum exactly, because M is no longer a sum of entries. It aligns φ's addresses with the window's own similarity, so that what a query reads from M was written by keys the window would have called similar. That alignment is what makes a later write to the same columns a correction of the same association.
- **Extra-term fairness (v3).** The headline table reports ED6 also with L_code and L_ker both off, against the GRU, beside the default. The nesting baselines carry both terms.
- **The write is not a loss.** M is built in the forward pass. L_pred trains the gate, φ, the values, ω, the clocks, ρ and M₀ through it.

**Why this objective makes her state carry what the Principles ask.**
- **Expectation from lived content.** Each head returns what followed moments like the present, in both streams.
  - Within 30 s these are exact moments.
  - Beyond, the memory returns **the latest corrected value of what followed in contexts addressed alike**, not EC5's clock-weighted average of everything evicted.
  - L_pred at 2–60 s is lowest when those returns match what follows. That trains the gate to write what will be read and φ to address it.
- **Learned by living, and corrected by living.**
  - M − M₀ is what this pair's life wrote. n − n₀ is where it wrote: familiarity per address.
  - When a context recurs and something else follows, the columns move. Extinction by omission (X2 I9) is reachable, because "nothing followed" is itself a value that overwrites.
- **Persistence across turns and conversations.** L_pred on later interactions of a chained session pays for what survives a gap. That trains ρ, the gates and φ. The `whole_session` arm gives full credit across interactions (§7).
- **Others through her own body (P3).**
  - His tower is her tower with the same weights.
  - His store holds her model's encoding of him.
  - Mirroring can emerge through the other-stream heads.
- **Contingency.** The other-stream heads at 0.1–2 s can learn what each does after the other. InfoNCE on the real run pays for the part that depends on his actual timing.
- **Emergent, unnamed structure.** EB6's VIB on her code; head selection; the addresses of M and the gate's choices. Nothing names what is written or why.
- **Habit prior, named as such.** After Seamless training, the decoder at 0.1 s is the population's next act given her state. What living rewrites live is M − M₀ and the window.
- **Where it stops.** Seamless has no body variables, so valence and satiation are not trained. Day-to-month persistence is not identifiable (about 1.2 sessions per person; gaps are sampled). The month scale extrapolates through `absence_clock`, which is the operator's.

---

## 6. Configurations (nothing decided here)

| Configuration | What it sets | Training default |
|---|---|---|
| `absence_clock` (`own.time`) | δt̃ on gap ticks: raw, warped or stopped. How all held content (both windows and memories) ages while no interaction runs | raw; gaps 0 (p = 0.1) or log-uniform [10 s, 1 day] |
| `partner_drain` (`mourn.drains`) | r^•_drain: an extra fade, on raw elapsed time, of his stream's window entries and M^• on gap ticks. A separate row from `absence_clock`: stopping one does not stop the other. **Given to the operation in c_t** | sampled {0 (p = 0.75), log-uniform [1/(30 d), 1/(1 h)]} per gap; **in c_t** (CCEC3 m1) |
| `partner_drain_scope` | his store at every layer (default); layer 0 only, where M^• is **his alone** (his tower's layer-0 tokens hold only his features; at higher layers his tower has also read her); or also the pair-specific part of hers (M^∘ − M^∘₀) | his store |
| `self_write` | factor on what of her stream lasts past the window (w^∘) | sampled {0, ½, 1}; in c_t |
| `k4_write` (K4, **with its word clause**) | a factor per group of his channels in the **write stream**: face (face_bs, presence), head, voice (9 columns, Mimi codes), **words** (live text, new-text bit, `stt_word_emits`). A group at 0 still conditions the 30-s window (K4b) but enters nothing that lasts: no M, no gate, no clock rate, at any layer and in either stream's memory. The row also sets which group codebook 0 counts in (voice or words; the two readings of the word clause on record) and the matching weight on his half of L_code | per stream: all 1 with p = 0.5; otherwise each group sampled {0, ½, 1}; in c_t |
| `need_acts_stored` (ϑ_N) | her stream in the write stream: her need-free act, her realised act, or a mix (K6's shadow content). This is where a need can enter what lasts | n/a on Seamless (the two coincide); write stream = read stream |
| `need_query` | G_need: a deficit enters the query only | zero, frozen |
| `innovation_bound` (the singular evening; one row) | the clip of standardised inputs, c_δ ∈ {∞, 8, 4, 2} SD, applied to both streams. Frames flagged by the data QC enter as presence 0. **This is the only bound on one moment's influence in ED6**; see the note below | **sampled per stream** with the level in c_t (CCEC3 G1); clipped share logged per channel |
| `window` W | how much of the recent past is exact | 300; arms 0, 100, ∞ |
| `reach` | the lag grid | (0, 0.1, 0.5, 2, 10, 30) s |
| `lag_lookup` | interpolate (default), or the latest step at or before T − d | interpolate |
| `memory_write` | `correcting` (line (2)); `additive` (EC5); `delta_full` (the full DeltaNet write on the value rows, with â = φ/‖φ‖₂ and gain β ≤ 1; the coverage row by line (2); line (1)'s memory term becomes e^ω (nᵀφ(q)) [M_v â(q); 1]) | correcting; the other two as arms |
| `eviction_gate` | learned (default) or fixed at 1 | learned; fixed as an arm |
| `memory_decay` | scalar clock only, or per feature (an extra factor diag e^{−δt softplus(W_α[x̂; c])} in M̄, GLA's decay) | scalar; per feature as an arm |
| `partner_memories` | one M^• for every partner, or one per partner with a shared M₀ | one |
| `memory_rebuild` | rebuild M under new weights by replaying the stored feature streams through line (2) | n/a |
| `code_target`, `kernel_match` | the two extra terms | on, 0.1 each; both off as the v3 arm |
| `pretrain_voice_only` | a Fisher-type voice-only stage | off |

**The singular evening.**
- Within 30 s, the softmax can put all of a head's weight on one moment.
- Beyond 30 s, one moment with gate near 1 and a sharp address **replaces** its columns completely (β a_j = 1 sets m_j = ṽ). So β ≤ 1 is not a cap on evidence: one moment can own a column. A later moment that writes those columns can displace it, which is the correction the slot asks for.
- The memory's total read mass is at most e^ω. That bounds the memory against the window, not one moment against the others, and ω is learned per head and stream. It is cross-referenced on this row rather than treated as a second cap.
- No other cap and no fixed floor exist.

**Nothing else is decided.** `seek.forecast` is not proposed in any handle. There is no new fixed text for Claude. `send_snippets`, K9, Q36 and K4's decision are untouched.

---

## 7. Forward pass (≤ 30 lines) and training recipe

```python
# u, uw: [B,T,2,128] E_in tokens of the read and write streams (uw is u unless K4 groups or need_acts_stored filter)
# cfg [B,T,9]; pi, w: [B,T,2]; dt, dtc, gap, tm: [B,T] (step, absence clock, gap flag, elapsed s)
def ed6_chunk(u, uw, cfg, pi, w, dt, dtc, gap, tm, st, P):
    h, hw = u + P.c(cfg)[:, :, None], uw + P.c(cfg)[:, :, None]
    for l, Lp in enumerate(P.layers):                                    # 3 layers, both towers, shared weights
        ring, Pm, s, Fp = st[l]                                          # Pm:[B,2,H,33,64] P-part, s:[B,2,H,64], Fp:[B,2,H]
        x, xw = LN(h), LN(hw)
        rate = softplus(Lp.wf(cat(xw[:,:,0], xw[:,:,1], cfg)) + Lp.bf)  # [B,T,2,H] from the write stream (K4)
        lf = -(1-gap)*dt*rate - gap*(dtc*softplus(Lp.rho) + dt*cfg.drain*Lp.drain_mask)
        F = Fp[:, None] + cumsum(lf, 1)                                  # eq (3)
        Xw, X, TT = cat(ring.xw, xw, 1), cat(ring.x, x, 1), cat(ring.tm, tm, 1)   # [B,W+T,...]
        kw, vw = Lp.Wk(interp(Xw, TT, Lp.lags)), one_col(Lp.Wv(box(Xw, TT, Lp.lags)))  # write-stream entries [B,W+T,2,H,32|33]
        k,  v  = Lp.Wk(interp(X,  TT, Lp.lags)), one_col(Lp.Wv(box(X,  TT, Lp.lags)))  # read-stream entries (window only)
        g  = sigmoid(Lp.ug(head_inputs(Xw, TT, Lp.lags, cfg)) + Lp.bg)   # eviction gate per entry [B,W+T,2,H]
        ev = slice(0, T)                                                 # entries t-W leaving at steps t of this chunk
        beta = (w_ring(ring, w) * g)[:, ev] * exp(F - F_at(ring, F, W))  # [B,T,2,H] in [0,1]
        a = phi(kw[:, ev], Lp); a = a / a.amax(-1, keepdim=True)         # address, max entry 1
        dF = exp(F - shift1(Fp, F))                                      # per-step clock factor
        lam, cpr = dF[..., None]*(1 - beta[..., None]*a), (1 - dF[..., None])*(1 - beta[..., None]*a)
        Pt = gla_scan(Pm, lam, vw[:, ev], beta[..., None]*a)            # eq (2): P_t = P_{t-1} diag(lam) + v (beta a)^T
        sv = lin_scan(s, lam, cpr)                                       # eq (2): s_t = lam*s + cpr;  M_t = P_t + M0 diag(s_t)
        def read(xq, K, V):                                              # eq (1) for one stream of tokens
            q = Lp.Wq(xq) + Lp.Gneed(cfg)                                # [B,T,2 seat,H,32]
            ow, lse = window_attn(q, K, V, F, pi, Lp.E_rel, W)           # per (seat, stream): normalised output, log-mass
            fq = phi(q, Lp)
            mem = mm(Pt, fq) + mm(Lp.M0, sv * fq)                        # [B,T,seat,stream,H,33]
            return combine_lse(ow, lse, Lp.omega + rel_logit(q, Lp), mem)  # fp32: sum over streams of mass x mean
        h  = h  + Lp.Wo(read(x,  k,  v));  h  = h  + Lp.mlp(LN(h))
        hw = hw + Lp.Wo(read(xw, kw, vw)); hw = hw + Lp.mlp(LN(hw))      # skipped when uw is u (then hw = h)
        st[l] = (keep_last(W, X, Xw, TT, k, v, kw, vw, F, pi, w, g), Pt[:, -1], sv[:, -1], F[:, -1])
        if P.kernel_match: P.aux += ker_xent(x, k, F, pi, Lp)
    return LN(h[:, :, 0]), LN(h[:, :, 1]), st                            # her read r_t; his top token
```

**Kernels.**
- `gla_scan` is flash-linear-attention's GLA chunk kernel with log-decay gk = log λ ∈ ℝ^{64} per step and per head (its native form), run on the stream of evicted entries.
- `lin_scan` is a 64-wide linear recurrence (a cumulative product and sum).
- The split M = P + M₀ diag(s), with P₀ = M_carry − M₀ diag(s₀) and s₀ = 1 at the start, is exact (checked privately). It keeps the prior out of the GLA kernel, whose write must be rank one.
- `window_attn` is sliding-window attention with an additive score bias F_t − F_i + log π_i (FlexAttention, or the Forgetting Transformer's Triton kernel with a window). It returns the normalised output and the log-sum-exp.
- `combine_lse` adds the memory under one normaliser (CCEC2 minor 1):

  o = Σ_σ [e^{ℓ_σ} o_{w,σ} + e^{ω+rel_σ} M_{1:d_v}φ] / Σ_σ [e^{ℓ_σ} + e^{ω+rel_σ} nᵀφ],

  with ℓ_σ = rel_σ + LSE_σ, in fp32 after subtracting the maximum.
- All are causal, so EB6's leak test applies unchanged.

**Jitter, decimation and lags (harness v3, F7).**
- Each processed step makes exactly one ring entry and evicts exactly one, so **nothing "closes" zero or two times in a step**. That is the design's rule.
- The one place jitter could matter is which past moment a lag picks. **Interpolation in time** (`lag_lookup = interpolate`) makes every key exactly d_h old, so no moment is keyed twice or skipped.
  - Under `nearest`, a moment may be keyed twice (the two entries carry different box means, both valid) or skipped (never keyed). That is accepted and logged.
- Box means are time-weighted, so a dropped frame changes the weights, not the window.
- W counts steps, so it spans 30–90 s under decimation (stated, reported per δt).

**Batching and truncation.**
- B = 128 chained session streams from EB6's iterator, roles drawn per stream. Both towers run in one pass.
- The write stream runs as a second pass only for streams whose sampled K4 groups filter (about half): the batch rows are duplicated for those streams.
- **Default: chunks of 600 processed steps**, with state carried and detached, paired with the recurrent baselines under equal truncation (H5).
  - **Random first-chunk offsets**, so chunks fall across gaps in their natural proportion. EC5's "half straddle a gap" is dropped as impossible with carried state (CCEC2 minor 2).
- **Arm `whole_session`:** one chunk per stream, no truncation, paired with N-full. Its cost is O(T·W), linear in T.

**How slow rates get gradient under 60-s truncation (harness v3).**
1. **Detaching the carried state does not detach its decay.** The factor e^{ΔF} that multiplies the carried M inside a chunk is computed in the chunk. So every clock rate, and ρ on every gap tick inside a chunk, gets first-order gradient through the read of the carried memory: ∂/∂r of e^{−r·t} M_carry is −t·e^{−rt}·M_carry. For a 10-h rate over 60 s this is small but correctly signed. ρ's gradient is large on gap ticks, because one gap step can be a day.
   - What truncation removes is credit to the **writes** made in earlier chunks: the gates, values and φ of entries evicted before the chunk.
2. **In the default write, within-session lifetime is set mostly by overwriting, not by the clock.** A column lasts until its address is written again. The gain β a is trained densely: entries evicted in the first half of a 600-step chunk are read in its second half.
   - So the ordinary-tick slow rates carry less of the burden than in EC5, and the clock matters mainly across absences, where ρ is trained.
3. **The `whole_session` arm** gives full credit to every write over a whole chained session. It is the one place the slow ordinary-tick rates are trained with full credit (CCEC2 F5).
   - Learned rates are reported against their initialisation, in both arms.

**Memory and time (estimates, not measured).**
- Activations at B = 128, T = 600, bf16, checkpointing per layer per chunk: about 2 GB with the single pass, about 3 GB with the write pass on half the streams. P, s and F are in fp32.
- `whole_session` at B = 32: about 6–9 GB.
- Throughput: EC5's ≈ 4·10¹⁵ FLOP per epoch, times about 1.5 for the write pass on half the streams. That is **about 0.75–1.5 h per epoch** on one 24-GB GPU, using existing kernels only.

**Optimiser.**
- AdamW; learning rate from the gate ∈ {10⁻³, 3·10⁻⁴}; cosine decay; 1,000 warm-up steps; gradient clip 1.0.
- Weight decay 0.01, not on M₀, ω, ρ or the gate biases.

**Initialisation.**
- Forget-gate biases: the six heads' ordinary-tick rates log-spaced from 1/(1 s) to 1/(10 h). ρ at 1/(1 h).
- **ω per head (CCEC1 m1, recomputed for the bounded memory):** ω_h = log[(1 − e^{−r_h W δt})/(1 − e^{−r_h δt})]. That is the log of the window's clock-weighted entry count: 2.35 for the 1-s head, 4.56 at 10 s, about 5.70 at 1 h or more. Each head therefore starts with the window and a fully covered memory at equal mass. With n₀ small, the memory starts below that and earns its share as n rises.
- M₀: value rows 0; θ_n = logit(0.05).
- Eviction-gate bias +2 (sigmoid ≈ 0.88), so the gate starts open and learns to select.
- e_same = e_other = 0. W_φ at a scale that gives φ an entropy of about half its maximum.

**Learnability gate (EB6 §6.4).** On 2 % of sessions, about 2 GPU-hours per entrant, against the GRU with 2 seeds. Alive statistics:
- memory read share per head (neither 0 nor 1), and **against stream length**;
- the other-stream share;
- per-head effective rates;
- **the gate's mean and entropy** (not all-open, not all-shut);
- **mean coverage n per head** (not stuck at n₀ or at 1 everywhere);
- **the overwrite size**: the mean over columns of β a_j ‖ṽ_{1:d_v} − m̄_{j,1:d_v}‖ weighted by m̄'s coverage n̄_j, i.e. how much writes correct written content rather than fill empty columns;
- L_ker.

---

## 8. Baselines, arms and predictions (Principle 5; written before training)

**Nesting baselines (the same code with one setting changed):**
1. **N-window:** memory off (M ≡ M₀). *Decisive for the memory.*
2. **N-lin:** W = 0 (normalised linear attention, scalar clock, write-coupled per-feature retention). *Decisive for the exact window.*
3. **N-full:** W = ∞, two towers, under `whole_session` with ED6 in the same arm. The family's upper envelope.
4. **N-additive:** EC5 (`memory_write = additive`). *Decisive for correction and boundedness.*
5. **N-gate1:** eviction gate fixed at 1. *Decisive for selection.*
6. **N-one-tower; N-no-lag:** as in EC5.

**Arms:** `delta_full`; `memory_decay = per_feature`; L = 1 at matched parameters; d_φ = 8.

**General baselines (EB6 §5.3):** GRU, Mamba-2, Gated DeltaNet, EB6's one-tower whole-session Transformer and the Transformer-XL control. Plus ED1's map arm at equal core budget, when ED1's code base exists.

**Decision rule.**
- ED6 counts only if it beats N-window and N-lin on L_pred at 2–30 s on interactions k ≥ 2.
- The margin must exceed twice the across-seed SD and the bootstrap 95 % half-width.
- Its claim to have repaired EC5 needs a win over **N-additive** on the same split.
- Its distance to N-full is reported as the price of a bounded state.

| Removed or changed | Predicted change |
|---|---|
| memory (N-window) | 2–30-s L_pred rises on k ≥ 2, most at the start of later interactions; unchanged within a stream's first 30 s |
| window (N-lin) | 0.1–3-s L_pred rises, most where the full model's window read has low entropy |
| additive write (N-additive) | on the **longest** evaluation chains, the memory read share drifts with stream length, and 2–30-s L_pred on late interactions worsens relative to ED6. On short chains the difference is small. Where a partner's pattern changes between interactions, N-additive is slower to follow |
| gate fixed at 1 (N-gate1) | coverage saturates sooner and overwrites rise; the carry gain falls most on sessions with long stretches of little change (filler overwrites what mattered) |
| `delta_full` | close to the default when φ is sharp; better carry where keys of different contexts overlap (cross-column correction); a share of steps where its coverage term reaches 0 |
| per-feature decay | small gain at W = 0; little change at W = 300 |
| L = 1 at matched parameters | 2–30-s L_pred rises slightly (no two-hop composition); comparisons with one-layer entrants become direct |
| `partner_drain` > 0 at test, after training with it in c_t | his-stream carry falls with the drain; her-stream carry unchanged under `partner_drain_scope` = his store |
| `k4_write` words = 0 at test | the carry gain on his words group falls; face, head and voice carry stay; window-range (≤ 30 s) L_pred of his words is unchanged |
| d_φ = 8 | the carry gain vanishes on sessions with diverse contexts (8 columns are overwritten by unrelated contexts); unaffected on repetitive sessions |
| `code_target` and `kernel_match` off | the 2–30-s comparison with the GRU holds (the v3 fairness check) |

---

## 9. Comparison with existing operations (Rule 5)

| Operation | What it shares | What ED6 adds or does differently |
|---|---|---|
| **Softmax attention / Transformer** | line (1) within W | A fixed state; a correcting memory under one normaliser; two exchangeable towers; nested at W = ∞ **only as a two-tower model** |
| **Forgetting Transformer** | the clock in the logits | per-stream clocks, a gap term, a drain, and the same clock relaxing M toward a prior |
| **Infini-attention** | local attention over a compressive memory; a delta write | Infini keeps z additive (unbounded) and mixes two reads with a scalar gate. ED6 writes the normaliser by the same convex rule (bounded in [n₀, 1]), uses one normaliser, a learned gate per evicted moment, and a decay |
| **LoLCATs, Based** | sliding window plus linear attention under one normaliser; Hedgehog; attention transfer | a correcting, bounded memory instead of an additive one; a clock; two streams; trained from scratch |
| **Linear attention, GLA, RetNet, Mamba-2 SSD** | line (2) at W = 0 is a linear recurrence on a matrix state | at W = 0 it is normalised linear attention with a scalar clock and a write-coupled per-feature retention (not GLA; GLA via the per-feature arm). The exact window above it |
| **DeltaNet, Gated DeltaNet, Titans** | write by an online gradient step on a recall loss; gated decay | ED6's step is on the per-column loss ½Σ a_j‖m_j − ṽ‖²: exactly the delta rule for one-hot addresses, its expectation otherwise, and convex so the normaliser stays bounded with no clip. The full delta rule is an arm. Titans' momentum and deep memory are left out |
| **Gated Slot Attention, ABC; CIFG LSTM** | slots with coupled input and forget gates | the slots' input gates are the evicted key's own feature map times a learned gate; a normaliser row; values are what followed |
| **Fast weights** | M written by outer products | written only at eviction, and corrected, not accumulated |
| **S4, Mamba** | elapsed-time decay | an exact window; a normalised, bounded associative memory |
| **LSTM, GRU** | gated recurrence | a d_φ × d_v binding per head instead of an O(d) vector; exact recall within W |
| **NTM, DNC, memory networks** | content-addressed write that replaces (NTM's erase and add) | NTM's erase-and-add with erase = add weight = β a and erase vector 1 is line (2)'s write. ED6 has no usage vectors, no link matrix and no separate write head: the address is the evicted key |
| **dGSLM, Moshi, NTPP** | both streams per tick, cross-stream attention, exchangeable seats, next-unit likelihood | a bounded state for months; face and voice features; future-valued lagged heads; multi-horizon loss |

**Expressivity.**
- Within W: the recall of attention over 2W entries per head.
- Beyond W: a d_φ-slot memory per head and stream, under the fixed-state bound (Zoology).
- What the default write adds over EC5 is **what** that fixed state holds: the latest corrected value per address, selected at write, rather than a time-weighted sum. Interference between contexts that share columns is resolved by replacement within a column, not across columns (`delta_full` does that).
- Composition across three layers gives two-hop retrieval.

---

## 10. What ED6 can learn that EC5 and the EB designs cannot, and what it still cannot

**Can learn.**
1. **Select what lasts by content.** The gate sees each moment and what followed it, and writes, weakly or not at all, what will not be read. EC5 wrote every evicted tick at its presence.
2. **Correct what lasts.** A context that recurs with a different outcome rewrites its columns. EC5 could only dilute it with time.
3. **A stable lasting memory for months.** The memory's mass and value range stay inside what training saw at any lived age, with no floor on the clocks.
4. **Familiarity as a native quantity.** nᵀφ(q) says how much of the present's address has been written by this life, per stream. It is a read, not a decision.
5. Everything EC5 had: exact recall within 30 s in both seats, composition, per-stream clocks and drain, and parallel training over whole sessions.

**Cannot, said plainly.**
- **Count confirmations.** A column written once and one written a thousand times are alike once n_j ≈ 1. EC6's certainty does this.
- **Retain by size.** EC1's yield does this.
- **Consolidate by content-chosen replay.** EC2 does this. Eviction is still in age order; the gate chooses how much, not which or when.
- **Exceed the fixed-state recall bound beyond 30 s.**
- **Give its forecast without a decoder.** H1's linear path covers that.

---

## 11. Ingredients (cited to the X-files) and what was left out

| Ingredient | X-file (reports) | Where |
|---|---|---|
| One generator in two seats | X2 I2 (R35/36 Kx2, L6; R39 Q4; R41 S4; R44 V1); X3 A8 (R92 CP5, R94 CR1); X1 S2 | shared tower weights |
| Origin-split state, **as kin** (CCEC3 m4) | X2 I1 (R34 N4; R38 P1) | one memory and one clock per stream. The unnormalised read A splits exactly by origin; the read o = A/A_norm does not |
| Episodic values filled in by what followed | X1 S8 (R22 A8, R25 C10, R27 Fx2, R31 J4) | lagged keys, box-mean values |
| Matrix fast-weight state | X3 A3 (R79 CC5, R80 CD4, R95 CS5); X1 U1 | M |
| Error-driven (delta) writing; unwriting | X2 I9 (as cited by CCEC3); X3 A3 | line (2)'s correcting write |
| Spectrum of timescales | X2 I4 (R36 L5, R41 S1, R42 T, R46 X3); X1 S5 | per-head clocks, log-spaced |
| Elapsed-time step; a gap is one step | X3 B7 (R79, R80 CD4, R122–R124) | line (3) |
| Presence as missing data | X3 B8 (R77 CA1, R120 DR1, R121 DS2) | π, w |
| Forgetting over absence, kin only | X2 I20 (R36 L6, R37 O3, R52 AD2, R53 AE3) | ρ; the rhythm-relative form is left out |
| Population prior plus per-pair part | X2 I5 (R53 AE1, R54 AF1); X3 D4 (R57 AI6) | M₀ (values and coverage) |
| Stored records re-encoded under current weights | X3 A7 (R111 DI3, R112 DJ1) | `memory_rebuild` |
| Own acts as known inputs; need-free writes | X3 B3 (R81 CE6, R124, R125 DW1); X2 I24; X1 K1 | her stream; `self_write`; `need_acts_stored` in the write stream |
| Need keys a read, never shifts a mean | X3 D6 (R89, R101 CY2, R102 CZ2); X2 I23 | G_need in q only |
| Multi-horizon likelihood of both people | X3 D1 (R57 AI6, R61 AM2); X1 T1; X2 I32 | EB6 L_pred; L_code |
| Contrastive matched null | X2 I31 (R46 X2); X3 D2 (R59 AK2) | InfoNCE |
| Predictive-sufficiency bottleneck | X3 D3 (R109 DG2, R82 CF1, R88 CL2) | VIB |
| Affect as reads of the operation | X3 C4 (R89 CM6, R112 DJ1) | §12, evaluation only |

New, from outside the X-files:
- dGSLM's towers;
- LoLCATs' one-normaliser hybrid and transfer loss;
- the Forgetting Transformer's clock;
- the convex coupled-gate write (Gated Slot Attention, CIFG, NTM's erase-and-add) with the address as gate;
- Infini-attention's delta write, read in the original to see that its normaliser is unbounded.

**Deliberately left out.**
- **Titans' momentum and deep (MLP) memory.** A momentum state is a fourth line. A deep memory breaks the chunk-parallel linear form.
- **A surprise-gated write that reads the memory's own error in the gate.** The gate would then read the state, which makes training sequential. The correcting write already uses the error (ṽ − m̄_j) in its update.
- **Learned eviction order** (EC2's replay): a line.
- **Evidence counting** (EC6) and **the yield** (EC1): a line each.
- **Moshi's Depth Transformer and acoustic delays**: she generates no audio here.
- **Rhythm-relative forgetting**: a second state per stream.
- **Coded turn phase as input**: evaluation only.

---

## 12. What of its state could reach Claude (nothing decided)

These are label-free reads, for evaluation (X3 C4). Whether any is offered, and how, is the operator's (`send_snippets`, K9, Q36, K4 untouched). No numbers or words are proposed for Claude's prompt, and none is a forecast-of-him score.
- **Read mass by source:** his stream against hers; window against memory.
- **Familiarity:** n^σᵀφ(q^∘_t), per stream.
- **Correction:** the overwrite size of the latest writes.
- **The memory's own read M^σφ(q):** her expectation from each person's lasting past.
- **Per-stream effective rates:** −dF/dt.

---

## 13. Every EC critic objection to EC5, with its repair

| # | Critic | Objection to EC5 | Repair in ED6 | Where |
|---|---|---|---|---|
| 1 | CCEC1 S1 | Nothing decides what lasts, per association or by content; a month-scale head becomes a volume-weighted average | A learned eviction gate on each moment and its future; a correcting write in which later writes replace per address; a per-feature decay arm; the gate-fixed and additive arms separate "selected", "corrected" and "decayed per feature" | lines (2); §6; §8 |
| 2 | CCEC1 m1 | Slow heads lose their exact window unless ω compensates | ω initialised per head at the log of the window's clock-weighted count (2.35–5.70), so window and full memory start at equal mass; share logged per head | §7 |
| 3 | CCEC1 m2 | "W = 0 is GLA" is wrong: it is scalar-decay linear attention | Corrected: additive is normalised scalar-decay linear attention; the default adds a write-coupled per-feature retention; GLA only with the per-feature arm | §3 |
| 4 | CCEC1 m3 | The whole-session Transformer is nested only as a two-tower FoX | Corrected: N-full is a two-tower FoX, the family's envelope only; EB6's one-tower rotary model is not nested and stays a general baseline; the nearest one-tower configuration is named as such | §3, §8 |
| 5 | CCEC1 m4 | Three layers confound the comparison with one-layer entrants | L = 1 arm at matched parameters (MLP 3,328, 0.994 M) | §4, §8 |
| 6 | CCEC1 join 6 | ED6 at W = 0 is near, not equal to, EC1's GDN arms | Stated so, with the reason (learned values, not features) | §3 |
| 7 | CCEC2 S1 | The memory's mass leaves the training range over months | One convex rule for values and normaliser: n ∈ [n₀, 1] and mass ≤ e^ω at any age, with no floor or clip; memory share logged against stream length; N-additive tests it | §2, §7, §8 |
| 8 | CCEC2 m1 | Numerics of the joint normaliser with flash kernels | `combine_lse` in fp32 from the window's normalised output and log-sum-exp | §7 |
| 9 | CCEC2 m2 | "Half the chunks straddle a gap" is impossible with carried state | Random first-chunk offsets; `whole_session` straddles every gap | §7 |
| 10 | CCEC2 m3 / F2 | L_code and L_ker are extra supervision | Both-off arm against the GRU in the headline table | §5, §8 |
| 11 | CCEC2 m4 | The code target is undefined in the cache (one code frame in five never appears) | Target c₀[j(t)+1] from the native 12.5-Hz codebook-0 sequence stored in the cache | §5 |
| 12 | CCEC2 F1 / CCEC3 G2 | Gap range unstated | 0 with p = 0.1, otherwise log-uniform [10 s, 1 day]; carry gain per gap decade | the objects, §6 |
| 13 | CCEC2 F3 | Her live sources unnamed; L_code targets her codes too | One named live source per channel of hers | §5 |
| 14 | CCEC2 F4 | Speaker bleed | In the parity check, plus his store's write share during her-only speech | §5 |
| 15 | CCEC2 F5 | Slow rates under 60-s truncation | Three answers: the decay of detached state still gives rate gradient; lifetime within living is set mainly by overwriting, trained densely; `whole_session` gives full credit | §7 |
| 16 | CCEC2 F7 | Jitter can close zero, one or two bins in a step | One entry and one eviction per step; lags interpolated in time, so no moment is keyed twice or skipped | §7 |
| 17 | CCEC3 S1 | The lasting memory is never corrected, only diluted; extinction by omission impossible; the normaliser accumulates | The correcting write by default (additive as the arm), with both trained | line (2); §6 |
| 18 | CCEC3 m1 | `partner_drain` sampled without being an input | r_drain in c_t | the objects, §6 |
| 19 | CCEC3 m2 / G5 | L_code (his next semantic unit) outside every K4 weight; word clause | `k4_write` with a words group acting on the write stream, so an excluded group enters nothing that lasts at any layer; the row says where codebook 0 counts; his half of L_code weighted by that group's factor, reported both ways | §6, §5 |
| 20 | CCEC3 m3 / G1 | The clip is trained only at ±8 SD | c_δ ∈ {∞, 8, 4, 2} sampled per stream, in c_t; QC frames enter as presence 0; clipped share logged | §6 |
| 21 | CCEC3 m4 | X2 I1 provenance overstated | "The unnormalised read splits exactly by origin; the read does not"; I1 cited as kin | §11 |
| 22 | CCEC3 m5 | The residual block in the count | Stated: three lines per layer plus the standard block, three layers | the count |
| 23 | CCEC3 G4 | Low-dimensional ablation | d_φ = 8, with a prediction under the correcting write | §8 |
| 24 | CCEC3 breadth | Correction of lasting content structurally impossible | Now reachable; what remains impossible is listed (counting, size, replay) | §10 |
| 25 | EC5's own risk 2 | Kernel mismatch at eviction | L_ker kept, with its role restated as address alignment; the read change at eviction reported | §5 |
| 26 | ED brief | `partner_drain` must have something of his alone | M^• and his window entries; at layer 0 strictly his alone (`partner_drain_scope`); at higher layers his tower has also read her, stated | §6 |
| 27 | ED brief / CCEC3 | ϑ_N must have a way in | `need_acts_stored` sets her write stream (need-free or realised); `need_query` in q | §6 |
| 28 | ED brief | No second fixed cap outside `innovation_bound` | None. β ≤ 1 permits full replacement; the memory mass e^ω is learned and cross-referenced on the row | §6 |

---

## 14. Risks I can see now, each with a repair

1. **The gate shuts** (writes nothing, falling back to N-window).
   - Repair: bias +2 at initialisation. The gate's mean and entropy are an alive statistic. N-gate1 shows whether selection pays.
2. **Coverage saturates everywhere**, so the memory stops telling familiar from new.
   - Repair: the per-feature decay arm lets n relax. d_φ and φ's learned sharpness set how many contexts are kept apart. Coverage per head is logged.
3. **Thrashing.** Many contexts share columns and overwrite each other.
   - This is the fixed-state bound, made visible as overwrite size. Repair: `delta_full` (cross-column correction), or a larger d_φ at equal parameters (fewer heads).
4. **The write stream doubles cost when K4 filters.** Accepted live (7 M multiply-adds per tick).
   - In training it runs only on filtered streams (about half), so +50 % on average. If that is too much, sample filtering on 25 % of streams.
5. **Months extrapolate.** Gaps are sampled to one day. Beyond that, `absence_clock` and the learned ρ carry it, which is the operator's to set.
