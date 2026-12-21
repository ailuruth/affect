# EC5: two towers over a window of both streams, with a compressive memory beneath them

Designer EC5, round EC, 2026-12-21. Slot: **new field, spoken-dialogue modelling.** I start from two-stream, full-duplex dialogue models that model both people's channels jointly at each tick, with attention across the streams: dGSLM (Nguyen et al. 2023), Moshi (Défossez et al. 2024) and next-token-pair prediction (NTPP, Wang et al. 2025). The question in the slot is what the shortest *state* of such a model is when it must run for months. My answer: an exact attention window over both people's recent ticks, and below it a fixed-size compressive memory per stream that receives exactly what leaves the window. One forget clock per stream governs both parts. The two streams are the two seats.

No training, no data and no simulation were run. One private check in /tmp/claude-0/EC5/ is not evidence: on random tensors, the recurrent form (ring plus memory written at eviction) matches the parallel masked form to 3·10⁻¹⁶, and the parameter count is 0.994 M.

---

## The three equations

Two streams σ ∈ {∘ her, • him}. A reading seat s ∈ {∘, •} uses **the same weights** in both seats. Tick t (100 ms, or longer under dropout) has elapsed step δt_t and gap flag g_t. The equations hold per head and per layer; those indices are dropped.

$$
\textbf{(1) read}\qquad o^s_t=\frac{A^s_{t,\,1:d_v}}{A^s_{t,\,d_v+1}},\qquad A^s_t=\sum_{\sigma\in\{\circ,\bullet\}} e^{\,q^s_t\cdot e_{s\sigma}}\Big[\sum_{i\in(t-W,\,t]}\pi^\sigma_i\,e^{\,q^s_t\cdot k^\sigma_i/\sqrt{d_k}\;+\;F^\sigma_t-F^\sigma_i}\;\tilde v^\sigma_i\;+\;e^{\omega}\,M^\sigma_t\,\phi(q^s_t)\Big]
$$

$$
\textbf{(2) memory}\qquad M^\sigma_t=M^\sigma_0+e^{\,F^\sigma_t-F^\sigma_{t-1}}\big(M^\sigma_{t-1}-M^\sigma_0\big)+w^\sigma_{t-W}\,e^{\,F^\sigma_t-F^\sigma_{t-W}}\;\tilde v^\sigma_{t-W}\,\phi(k^\sigma_{t-W})^{\top}
$$

$$
\textbf{(3) clock}\qquad F^\sigma_t=F^\sigma_{t-1}-(1-g_t)\,\delta t_t\,\mathrm{softplus}\big(w^\sigma_f\cdot[h^\circ_t;h^\bullet_t;c_t]+b^\sigma_f\big)-g_t\big(\tilde{\delta t}_t\,\mathrm{softplus}(\rho^\sigma)+\delta t_t\,r^\sigma_{\rm drain}\big)
$$

The three lines are evaluated in the order (3), (2), (1) at each tick.

**The objects (projections and data; none is a further equation).**
- **Tokens.** h^σ_t ∈ ℝ^{128} is stream σ's token at the layer's input. At layer 0 it is EB6's shared encoder output E_in(x^σ_t) (face 52, presence, head 6, voice 9 including `vad_live`, the Mimi embedding of codebooks 0–7, live word emissions, live text), plus a linear projection of the configuration vector c_t. Between layers sits a standard pre-LN Transformer block: h ← h + W_o[o_heads], then h ← h + MLP(LN h), with widths 128 → 768 → 128 and GELU. The block is identical in both towers, as in dGSLM.
- **Queries.** q^s_t = W_q LN(h^s_t) + G_need d_t. G_need is the configuration `need_query`: zero and frozen on Seamless. A need enters only the query (X3 D6).
- **Keys with a per-head lag.** k^σ_i = W_k LN(h^σ_{i−d}). Head h uses its own lag d = d_h ∈ (0, 0.1, 0.5, 2, 10, 30) s, chosen by elapsed time when δt varies.
- **Values as what followed.** ṽ^σ_i = [W_v h̄^σ_i ; 1] ∈ ℝ^{d_v+1}. Here h̄^σ_i is the mean of stream σ's tokens over (i − d_h/2, i], a stated causal box filter. For d = 0 it is h^σ_i itself. A head with lag d therefore matches the moment d ago and returns what followed it over the last d/2. These are EB6's target bins, built from live tokens. The constant 1 makes the last coordinate of A the normaliser.
- **Seat relation.** e_{sσ} = e_same when σ = s, and e_other otherwise (two vectors per head). The factor e^{q·e_{sσ}} is a content-dependent preference of the reading seat for its own stream or the other. It is dGSLM's self-attention and cross-attention merged into one softmax, with no seat identity, so the two towers stay exchangeable.
- **Feature map.** φ(x) = [softmax(W_φ x) ; softmax(−W_φ x)] ∈ ℝ^{64}_{>0} is the Hedgehog map used by LoLCATs. ω is a learned log-scale per head.
- **Memory.** M^σ_t ∈ ℝ^{(d_v+1)×64} per stream, per head, per layer. M^σ_0 is a trained population prior. Its last row is passed through a softplus, so every normaliser is positive.
- **Read and write weights.**
  - π^σ_i ∈ [0, 1] is stream σ's live presence at tick i (face presence on face and head channels, audio present on voice). It is multiplied by 1[the key moment i − d_h, the box window and i all lie in one interaction]. A lagged future is therefore cut at an interaction's end (harness v2), and a gap tick has π = 0.
  - w^σ_i = π^σ_i · `self_write` for σ = ∘, and π^σ_i · `k4_write` for σ = •. These are the operator's factors on what lasts past the window (§6).
- **Configuration vector.** c_t = (`self_write`, `k4_write`, log δt_t, g_t). The same c_t is fed to the clock's gate.
- **Gaps.**
  - δt_t on a gap tick is the sampled true gap (EB6: log-uniform; the v2 range).
  - δt̃_t is the configured absence clock (`absence_clock`: raw = δt, warped, or stopped = 0).
  - r^σ_drain is the configured `partner_drain` rate (default 0; §6).
  - ρ^σ is the learned rate of fading over a gap, per stream and per head.
- **Read vector to the harness.** r_t = LN(h^{∘, L}_t): her tower's top token (d_r = 128). His tower's top token is computed in the same pass.

**Standard primitives used.** Matrix products, exp, softmax, softplus, LayerNorm, a stated MLP, a stated causal box filter, a ring buffer of the last W ticks (the KV cache, under the convention by which attention's cache is not an equation), and a cumulative sum.

**Honest count.**
- Three display lines, each assigning one quantity: o (with A as a named sub-expression, as QKᵀ is inside attention), M and F.
- Line (3) is a linear recurrence on one scalar per stream and head. It could be hidden as a primitive. I give it a line because how held content fades over a gap is where the operator's `absence_clock` and `partner_drain` act, and the harness v2 amendments ask that this be visible as a learned rate or a configuration.
- **Against the shortest EB design covering the same ground.**
  - EB2's read is masked softmax attention (CCEB1), so EB2 is the nearest EB design to line (1).
  - Line (1) is about as long as EB2's line (1) in its attention form.
  - Line (2) is shorter than EB3's write: no per-row delayed-key matrix, no error term. The delay is moved into the keys (per-head lags).
  - EC5 has no yield line, which EB1 and EB3 have. Its third line is a scalar clock.
  - Counting the where-list, EC5 is shorter than EB3 and EB4 and about as long as EB2.

---

## In words

- **Two towers, one weight set.** Each tick, both people's live features become one token each. Two towers with shared weights process them, as dGSLM processes two speakers' unit streams. Every layer lets each tower read both streams.
- **Exact recent past.** Over the last W ticks (default 300, i.e. 30 s, of each stream), the read is softmax attention.
  - Each head matches the present against moments a fixed lag ago and returns what followed them. With lag 0 it is ordinary attention.
  - Selection is by content and can single out one moment of either person among 600.
  - A learned forget clock per stream down-weights older entries, as the Forgetting Transformer does.
- **Compressed older past.** When a tick leaves the window, its key and value are not dropped. They are added, under the same clock, to that stream's fixed-size matrix M (a fast weight, as in Infini-attention and gated linear attention).
  - The read sums the exact window terms and the compressed terms under **one shared normaliser**. That is LoLCATs' hybrid of sliding-window and linear attention, here with a forget gate and two streams.
  - So the operation is whole-session softmax attention over both people's lives: exact within 30 s, and a learned low-rank kernel approximation beyond.
- **Who wrote it, and how fast it fades.**
  - Each stream has its own clock and its own memory. What she lived and what he did can fade at different, learned, content-dependent rates. Both rates are gated by both people's present tokens.
  - Over an absence, the fade is a learned rate times the configured clock. Content from his stream can be drained further by an operator configuration.
- **What is learned and what is named.** Nothing names what a head attends to, which lags matter, which person's past is read, or how long anything lasts. The lags are a fixed grid of reach, like EB3's bins, and their use is learned.

---

## 1. What the source field gives, and what it lacks for months

Read in the original:
- **dGSLM** (Nguyen et al., TACL 2023; arXiv 2203.16502).
  - A *Dialogue Transformer Language Model*: one Transformer cloned into two towers with **shared weights**, one per speaker channel. This makes it speaker-independent without permutation-invariant training.
  - 6 layers, 8 heads, width 512. A cross-attention block follows self-attention in the top 4 layers; 4 of 6 nearly matches 6.
  - HuBERT units at 50 Hz, 500 clusters, trained on about 2,000 h of two-channel Fisher audio.
  - Losses: edge-unit cross-entropy (at unit changes only) plus a delayed duration L1. Context up to 6,144 unit pairs, about 123 s.
- **Moshi** (Défossez et al. 2024; arXiv 2410.00037).
  - The Mimi codec runs at 12.5 Hz with 8 codebooks of 2048; codebook 0 is distilled from WavLM; it is causal.
  - An RQ-Transformer: a 7B Temporal Transformer over 17 parallel sub-sequences per step (text, its own 8 codes, the user's 8 codes), plus a small Depth Transformer across codebooks. Acoustic delay is 1–2 steps.
  - It models both sides of the conversation; Fisher is used in fine-tuning for full-duplex behaviour.
  - Context is 4,096 tokens. The paper claims conversations of about 5 minutes. It does not say what happens beyond.
- **NTPP** (Wang et al., ICML 2025; arXiv 2506.00975, abstract read). A decoder-only model that predicts the *pair* of next tokens of both channels at each step, conditioned on earlier pairs, learning the joint distribution and staying independent of speaker order.

**What these models share.**
- Both people at every tick.
- Attention across the streams.
- Exchangeable seats (dGSLM's shared towers, NTPP's order independence).
- A training signal that is a likelihood of both channels' next units.

These are exactly X2 I2 / X3 A8 (one generator in two seats) and X3 D1 (both people's futures), arrived at from speech engineering.

**What they lack.** Their state is a KV cache that grows by 2 tokens per tick (dGSLM) or 17 sub-tokens per step (Moshi). It is bounded only by truncation at about 2–5 minutes. For months, the state must stop growing. The question is what to keep.

**The shortest change that keeps their read.**
- Keep the KV cache only for a window W.
- Fold what leaves it into a fixed matrix, so the read stays one normalised attention.
- Infini-attention (Munkhdalai et al. 2024, read in the original) does the folding per segment, with a separate normaliser z and a learned scalar gate β between the two reads.
- LoLCATs (Zhang et al., ICLR 2025, eq. 6, read) does it per token with a sliding window and one shared normaliser.
- The Forgetting Transformer (Lin et al., ICLR 2025, read) shows that softmax attention with a scalar forget gate f_t is exactly gated linear attention S_t = f_t S_{t−1} + v_t φ(k_t)ᵀ with the exponential kernel in place of φ. Its logits are q·k + Σ log f.
- Putting these three together gives lines (1)–(3): one forget clock, the exact kernel in the window, the learned kernel beyond it. The exact identity of the two forms is checked privately (not evidence).

**What I add to the field for this problem.**
- Two streams with per-stream memories and clocks (the seats).
- Per-head lagged keys with future-valued box means (EB3's delayed writes, as heads).
- A trained population prior M₀.
- Presence, interaction-end cuts and gap terms (harness v2).

---

## 2. Shapes, parameters, state, cost

### Defaults
L = 3 layers, d = 128, H = 6 heads, d_k = d_v = 32, d_φ = 64, W = 300 ticks, lags (0, 0.1, 0.5, 2, 10, 30) s.

### Parameters (core, between E_in and W_z)

| Parameter, per layer | Shape | Count |
|---|---|---|
| W_q, W_k, W_v | 3 × 128 × (6 · 32) | 73,728 |
| W_o (+ bias) | 192 × 128 + 128 | 24,704 |
| W_φ, per head | 6 × 32 × 32 | 6,144 |
| e_same, e_other | 2 × 6 × 32 | 384 |
| ω | 6 | 6 |
| forget gate w_f, b_f (per stream, per head) | (2·128 + 4) → 12 | ≈ 3,100 |
| ρ (gap rate per stream, per head) | 12 | 12 |
| M₀ (population memory, per stream, per head) | 2 × 6 × 33 × 64 | 25,344 |
| two LayerNorms | 4 × 128 | 512 |
| MLP 128 → 768 → 128 | | 197,504 |
| **Per layer** | | **≈ 331 k** |
| **Core, 3 layers** (+ c projection 4 × 128) | | **≈ 0.995 M** (inside EB6's 1.0 M ± 10 %) |

Outside the core, as EB6 counts heads:
- the shared E_in, W_z and decoder D;
- the optional Mimi-code head (§3): 128 → 2 × 2048 for codebook 0, 0.53 M.

### State per stream (one pair, live)

| Item | Shape | Numbers |
|---|---|---|
| window keys and values, both streams | 3 layers × 2 × 6 × 300 × (32 + 33) | 702,000 |
| clock values F_i and weights π_i, w_i of window entries | 3 × 2 × 300 × (6 + 2) | 14,400 |
| token ring for lagged keys and box means (prefix sums) | 3 × 2 × 300 × 2 × 128 | 460,800 |
| **memories M** (what persists beyond 30 s) | 3 × 2 × 6 × 33 × 64 | **76,032** |
| clocks F_t | 3 × 2 × 6 | 36 |

- **Total ≈ 1.25 M numbers, about 2.6 MB** (ring in fp16, M in fp32).
- **What runs for months is the 76 k-number memory.** The rest is a fixed 30-s present.
- The ring can be shrunk to the token ring alone (0.46 M) by recomputing keys and values; that is configuration `ring_form`.
- F grows without bound in magnitude over months. Only differences are used, so the ring stores F_i − F_t, re-based at each tick (exact).
- The whole-session Transformer of EB6 (3 layers, width 160) adds about 960 numbers per tick, about 35 M per hour of living. It has no fixed size.

### Cost per tick (both towers, all layers)
- Window read: 2 seats × 2 streams × 6 heads × 300 × 65 ≈ 0.47 M multiply-adds per layer.
- Memory read and write: ≈ 0.08 M per layer.
- Projections, MLP and gates for two towers: ≈ 0.60 M per layer.
- **Total ≈ 3.5 M multiply-adds per tick**, about 35 M/s at 10 Hz. That is below EB3's 5.3 M and negligible on the Mac.
- The read is O(W) per tick and the memory O(1). Nothing grows.

---

## 3. Training data and objective (under the harness v2 amendments)

**Data.**
- Seamless Interaction, `official_split = train`, both people, 100-ms frames, read through EB6's session cache and stream iterator. Sessions are chained in a fresh random order each epoch, with sampled gap steps.
- Evaluation uses `eval_disjoint` dev and test, and the `v3_split` test.
- Similar corpora count only if extracted with the same pipeline (training/data/), so the features and the live Mimi codes are identical.
- Two-channel telephone corpora such as Fisher (dGSLM's and Moshi's data) have no face and are not used by default. As a voice-only pretraining arm, they would need the same extraction (`pretrain_voice_only`, an operator choice about data, off).

**Inputs (live parity only).**
- E_in reads only live streams: face_bs, presence, head, the voice columns including `vad_live`, Mimi codes from the live recogniser's pass (causal: the last complete 80-ms code frame), `stt_word_emits`, and live-rebuilt text.
- No offline stream enters a token, a key, a value or the memory. Offline `speech`, word onsets and released segments are loss targets only.
- No coded turn one-hots enter the core (CCEB3 G4). Turn timing is available to the core through `vad_live` of both people in the tokens.

**Objective.** EB6's formula 2, unchanged, computed from r_t (her tower's top token), with the v2 amendments: H1's shared linear path, a 60-s lookahead and τ_max to 60 s. Two candidate-specific terms are added, logged separately and excluded from the comparison:

  L = L_pred + β·KL_fb + α·L_NCE + α_code · L_code + α_ker · L_ker

- **L_code (the source field's own signal; configuration `code_target`, default on, α_code = 0.1).**
  - Cross-entropy of the next complete Mimi codebook-0 frame of **both** streams, read from each seat's top token in seat order. Both seats are used, so the term is seat-symmetric.
  - This is dGSLM's and NTPP's next-unit pair prediction, restricted to the semantic codebook at 12.5 Hz.
  - Masked by audio presence and cut at the interaction end. Codes are live, so this is a target with live parity.
  - Arm: off, to check that the comparison with baselines is not carried by extra supervision.
- **L_ker (attention transfer; configuration `kernel_match`, default on, α_ker = 0.1).**
  - On window pairs, the cross-entropy between the exact weights softmax_i(q·k_i/√d + F_t − F_i), with stop-gradient, and the kernel weights of the same entries ∝ e^{ω} φ(q)ᵀφ(k_i) e^{F_t−F_i}.
  - This is the LoLCATs/Hedgehog transfer loss. It trains φ to continue the window's attention past the eviction boundary, from every window pair in every chunk.
  - Without it, φ learns only from evictions inside a chunk.
- **The write is not a loss.** Memories are built inside the forward pass by line (2), and the loss trains everything that shapes them: keys, values, φ, ω, the clocks, M₀ and the relation vectors.

**Why this objective makes her state carry what the Principles ask.**
- **Expectation from lived content (Goal; X3 D1, X1 S8).**
  - Her tower's read at lag d returns what followed moments like the present, in both streams.
  - Up to 30 s back these are exact moments. Further back they are the memory's kernel average of what followed, weighted by the clock.
  - L_pred at 2–60 s is lowest when those returns agree with what is about to happen, so the heads are trained to be expectation from her life with him.
- **Persistence across turns and conversations.**
  - M₀ and all weights are shared by the population. The only place where anything specific to this pair outlives 30 s is M − M₀.
  - L_pred on later interactions of a chained session is lower if what was written survives the gap. That signal trains ρ, the forget gates, φ and ω.
  - Chunks straddle gaps (§7), and because training is chunk-parallel, whole sessions can be one chunk.
- **Others through her own body (Principle 3; X2 I2, X3 A8).**
  - His tower is her tower with the same weights, run on his stream, as in dGSLM.
  - His tokens are her model's encoding of him in her coordinates. Her reads of his stream use the keys her own tower makes from him.
  - Mirroring can emerge (the other-stream heads can return his futures into her forecast), and nothing prevents it (D171).
- **Contingency (X2 I31; X3 D2).**
  - The other-stream heads at lags 0.1–2 s can learn what he does after what she did, and the reverse, by content.
  - InfoNCE on the real pass pays for the part of her code that depends on his actual timing. The shifted-partner run stays an evaluation.
- **Emergent structure, nothing named (Principle 2; X3 D3).** EB6's VIB on her code. Unlabelled structure forms in the code, in head selection, and in the memory columns' kernel geometry.
- **Her head is a habit prior, named as such (X3 C2).**
  - After Seamless training, D(z, κ, φ(0.1 s)) for her is the population's next act given her state.
  - What living rewrites live is M − M₀ (and the 30-s window). Her own stream enters as observed input (efference, X3 B3). Whether it lasts is `self_write`.
- **Where it stops.** Seamless has no body variables, so valence and satiation are not trained (X3 C4). Days to months cannot be identified, because there are about 1.2 sessions per person and gaps are sampled. The month-scale rates extrapolate through `absence_clock` and the gap range, both configurations.

---

## 4. Comparison with the whole-session Transformer and with the map family

**Whole-session Transformer (EB6 baseline).**
- With W ≥ the session length, the memory is never written. Line (1) is then exactly two-tower Forgetting-Transformer attention over the whole session.
- Without the clock, it is the whole-session Transformer itself, in two towers rather than one token per tick.
- So the whole-session Transformer is an **exact nesting** of EC5 at W = ∞. EC5 is the only EB/EC operation in which that baseline is the same code with one setting changed.
- The measured gap between W = 300 and W = ∞ is the cost of the bounded state, on the same weights' form.
- Live, the baseline grows by about 35 M numbers per hour. EC5 stays at 1.25 M.

**The map family (EB1, EB3; EC1).**
- With W = 0, line (1) is a normalised gated linear attention with a learned positive feature map, over keys that carry per-head lags and values that are box-mean futures.
- EB3's read M k (simplex keys) is the same kind of object: linear attention over past writes with a learned positive kernel (EB3 §5).
- So **EB3 with the yield removed (τ → ∞, ζ = 0) and a delta write sits next to EC5 at W = 0 with `memory_write = delta`, one layer, and heads whose lags equal EB3's bins**. It is not an exact nesting:
  - EB3 writes each row block of a P-row map with its own delayed key and recorded features. EC5 writes learned value projections per head.
  - EB3 has a population map W₀ that its decays pull toward. EC5's M₀ is the same idea.
- **What EB3 has that EC5 lacks:** the yield. In EB3 a correction's size decides whether it lasts. In EC5 what lasts is decided by time and by the present content (the clock gate), not by the stored association. A join that adds the yield to line (2) needs a clip on M and its elastic part, which is a fourth line. I leave that to the critics.
- **What EC5 has that the map lacks:**
  - exact softmax recall of single moments of either person within W;
  - composition across layers;
  - per-stream memories and clocks;
  - training that is parallel over time.

**EB2 and EB4.** EB2's read is a one-layer masked softmax over stored moments with future values (CCEB1). EC5's window with W = N_max, one layer and lagged heads covers the same ground over a fixed FIFO rather than a learned eviction. EB4's store and map in one softmax is close in spirit to line (1). EB4, however, moves moments into the map by learned, content-addressed replay. EC5 moves them by age alone (FIFO eviction), with weight unchanged.

---

## 5. Comparison with existing operations (Rule 5)

| Operation | What it shares | What EC5 adds or does differently |
|---|---|---|
| **Softmax attention / Transformer** (Vaswani et al. 2017) | line (1) inside the window | A fixed state. Beyond W, a compressed kernel term under the same normaliser. Two exchangeable towers with a seat-relation factor. Exact nesting at W = ∞ |
| **Forgetting Transformer** (Lin et al. 2025) | the clock F in the logits | Per-stream clocks, a gap term with a configured clock, and continuation of the same decay into a fixed memory |
| **Infini-attention** (Munkhdalai et al. 2024); **Compressive Transformer** (Rae et al. 2020); Block-Recurrent and Recurrent Memory Transformers | a compressive memory below local attention | Infini blends two separately normalised reads with a scalar gate per head, per segment, and has no decay. The Compressive Transformer keeps a FIFO of compressed memories that is still discarded in the end. EC5 writes per token at eviction, with the same decay as the window and one shared normaliser. It has no second gate and no discard |
| **LoLCATs, Based** (Zhang et al. 2025; Arora et al. 2024) | sliding-window softmax plus linear attention (LoLCATs eq. 6, shared normaliser) | A forget clock on both parts, two streams and seats, lagged keys with future values, a population prior M₀, presence and gaps. LoLCATs linearises a trained LLM. EC5 is trained from scratch, end to end |
| **Linear attention, gated linear attention, DeltaNet, Gated DeltaNet** (Katharopoulos et al. 2020; Yang et al. 2024, 2025; Schlag et al. 2021) | line (2) is normalised gated linear attention on the W-delayed stream | The exact window. W = 0 gives normalised GLA. `memory_write = delta` gives a DeltaNet-type write (Infini's "linear + delta") |
| **Fast weights** (Ba et al. 2016) | M is a fast weight written by outer products and decayed | Written only with what leaves an exact window, and read jointly with it |
| **S4, Mamba, Mamba-2** (Gu et al. 2022; Gu and Dao 2023; Dao and Gu 2024) | ZOH elapsed-time decay; scalar data-dependent decay (Mamba-2 SSD is GLA without a normaliser) | A normaliser, a softmax window, two streams. A state-space model compresses everything at once; EC5 compresses only what is older than W |
| **LSTM, GRU** (Hochreiter and Schmidhuber 1997; Cho et al. 2014) | gated recurrence | No vector bottleneck of O(d). It binds keys to future values (d_φ × d_v per head) and retrieves exactly within W |
| **NTM, DNC, memory networks** (Graves et al. 2014, 2016; Sukhbaatar et al. 2015) | content-addressed read | No write heads, usage vectors or link matrix. Allocation is by age (FIFO into M). What came after a moment is read through lagged keys, not through DNC's temporal links |
| **dGSLM, Moshi, NTPP** | both streams per tick, attention across streams, exchangeable seats, next-unit likelihood of both | A bounded state for months. Face and voice features beside the Mimi codes. Future-valued lagged heads. A loss on both people's features at horizons to 60 s, not only on next units |

**Expressivity, stated plainly.**
- Within W, EC5 has the associative-recall capacity of attention over 2W entries per head.
- Beyond W, it has that of a d_φ-dimensional fixed state, so it is bounded as Zoology (Arora et al. 2023) shows for every fixed-state model.
- Across layers it composes reads: layer 2 attends over layer-1 outputs that already carry what followed. This is two-hop retrieval, which the induction-head analysis (Olsson et al. 2022) shows needs two layers without lags. The lags let one layer do the one-hop "what followed".
- Cost: O(W) per tick, O(1) state growth.

---

## 6. Switches as configurations (nothing decided here)

| Configuration | What it sets | Training default |
|---|---|---|
| `absence_clock` (`own.time`) | δt̃ on gap ticks: raw, warped (X3 B7), or stopped. It sets how all held content (window entries and both memories) ages while no interaction runs | raw; gaps sampled per EB6 v2 |
| `partner_drain` (`mourn.drains`) | r^•_drain: an extra fade on gap ticks of content from his stream (`partner_drain_scope`: his stream's window entries and M^•; or also the pair-specific part M^∘ − M^∘_0). It is a separate row from `absence_clock` and acts on raw elapsed time, so stopping the absence clock does not stop it, and the reverse (CCEB3 G1) | 0 (none); sampled from {0, a small rate} on 25 % of gaps so the operation has seen it |
| `self_write` | factor on what of her own stream lasts past the window (w^∘) | sampled {0, ½, 1} per stream; given in c_t |
| `k4_write` (K4) | factor on what of his stream lasts past the window (w^•). Under K4's strictest reading it is 0: his stream is read within 30 s and leaves no lasting trace | sampled {0, ½, 1} per stream; given in c_t |
| `need_acts_stored` (ϑ_N) | live: whether her stream's tokens are written from need-free or realised acts | n/a on Seamless |
| `need_query` | G_need: a deficit enters the query only | zero, frozen |
| `innovation_bound` (and the harness clip level) | EB6's ±8 SD clip of standardised inputs, as one row with any influence cap. ∞ is allowed. EC5 has no other clip on the state path. The share of clipped entries is logged (CCEB3 G3) | ±8 SD (data hygiene); ∞ as an evaluation arm |
| `window` W | how much of the recent past is exact | 300; arms 0, 100, ∞ |
| `reach` | the lag grid | (0, 0.1, 0.5, 2, 10, 30) s |
| `memory_write` | additive (eq. 2) or delta | additive |
| `partner_memories` | one M^• for every partner, or one per partner with a shared M₀ | one |
| `memory_rebuild` | rebuild M under new weights by replaying the stored feature stream (Principle 7 allows feature streams; X3 A7) | n/a |
| `code_target`, `kernel_match` | the two extra loss terms | on, 0.1 each |
| `pretrain_voice_only` | a Fisher-type voice-only stage | off |

**On the singular evening.**
- Nothing caps one moment's influence in the operation.
- Within 30 s, the softmax can put all of a head's weight on one moment.
- Beyond 30 s, one moment is one rank-1 term in M. It is never overwritten by the additive write, and fades only with its stream's clock.
- The only bound in force is the data clip, placed in the `innovation_bound` row.

**Nothing else.** `seek.forecast` is not proposed in any handle. There is no new fixed text for Claude. `send_snippets`, K9, Q36 and K4's decision are untouched.

---

## 7. Forward pass (≤ 30 lines) and training recipe

Training form (chunk-parallel; the live step form is the same equations at L = 1, and the private check shows the two forms agree):

```python
# u:[B,T,2,128] E_in tokens of both streams (0 her, 1 him); cfg:[B,T,4]=(self_write,k4_write,log dt,gap)
# pi_r, pi_w:[B,T,2,H] read/write weights (presence x same-interaction cut x self_write/k4_write); dt,dtc,gap:[B,T]
def ec5_chunk(u, cfg, pi_r, pi_w, dt, dtc, gap, st, P):
    h = u + P.c_proj(cfg)[:, :, None]                                  # [B,T,2,128]
    for l, Lp in enumerate(P.layers):                                  # 3 layers, shared by both towers
        ring, M, Fp = st[l]                                            # carried: last W ticks, M:[B,2,H,33,64], Fp:[B,2,H]
        x  = LN(h)
        rate = softplus(Lp.wf(cat(x[:,:,0], x[:,:,1], cfg)) + Lp.bf).view(B,T,2,H)
        lf = -(1-gap)[...,None,None]*dt[...,None,None]*rate \
             - gap[...,None,None]*(dtc[...,None,None]*softplus(Lp.rho) + dt[...,None,None]*Lp.drain)
        F  = Fp[:, None] + cumsum(lf, 1)                               # eq (3)  [B,T,2,H]
        X  = cat(ring.x, x, 1)                                         # [B,W+T,2,128] lag and box source
        k  = Lp.Wk(lag(X, Lp.lags))[:, W:]                             # [B,T,2,H,32]  key of moment t-d_h
        v  = cat(Lp.Wv(boxmean(X, Lp.lags))[:, W:], ones(B,T,2,H,1), -1)   # [B,T,2,H,33] what followed
        q  = Lp.Wq(x)                                                  # [B,T,2(seat),H,32]
        Kc, Vc, Fc, Pr, Pw = cat_ring(ring, k, v, F, pi_r, pi_w)       # [B,W+T,2(stream),H,...]
        rel = einsum('btshd,srhd->btshr', q, Lp.E_rel)                 # seat-relation logits q.e_{s,sigma}
        Aw = window_attn(q, Kc, Vc, Fc, F, Pr, rel, W)                 # unnormalised sum over (t-W,t]; flex/flash kernel
        Am = gla_shifted(phi(q, Lp), phi(Kc, Lp), Vc*Pw[...,None], Fc, F, W, M, Lp.M0, rel)  # M phi(q): entries <= t-W
        A  = Aw + exp(Lp.omega) * Am                                   # eq (1) numerator and normaliser, [B,T,2,H,33]
        o  = A[..., :32] / A[..., 32:]
        h  = h + Lp.Wo(o.flatten(-2)); h = h + Lp.mlp(LN(h))           # standard block, both towers
        M  = carry_memory(M, Lp.M0, Kc, Vc, Pw, Fc, F, W)              # eq (2) at the chunk end
        st[l] = (keep_last(W, X, Kc, Vc, Fc, Pr, Pw), M, F[:, -1])
        if P.kernel_match: P.aux += ker_xent(q, Kc, Fc, F, Pr, Lp)     # LoLCATs transfer on window pairs
    return LN(h[:, :, 0]), LN(h[:, :, 1]), st                          # her read r_t; his top token
```

- `gla_shifted` is gated linear attention on the stream of keys and values delayed by W: position t receives entry t − W, scaled by e^{F_t−F_{t−W}}, and decays by the clock. That is line (2) in chunk form. Because the 1 is a value column, the normaliser comes free from any linear-attention kernel (flash-linear-attention's GLA chunk kernel).
- `window_attn` is sliding-window attention with an additive score bias F_t − F_i + log π_i + rel. It is expressible as a FlexAttention score modification, or as the Forgetting Transformer's Triton kernel with a window.
- Both are causal, so the leak test applies unchanged.

**Batching and truncation.**
- B = 128 chained session streams from EB6's iterator, roles drawn per stream. Both towers run in one pass.
- Chunks of 600 processed steps, with state (ring, M, F) carried and detached, to match the recurrent baselines (H5).
- **Arm `whole_session`:** one chunk per stream, no truncation. This is affordable because the cost is O(T·W) and linear in T. It pairs EC5 with the whole-session Transformer under equal truncation (none), which H5 asks for.
- Half of the 600-step chunks are placed to straddle a gap, so ρ, the gates and φ get gradient across conversations.
- Activation checkpointing per layer per chunk. Memory is about 1.5 GB at B = 128, T = 600 in bf16. M and F are kept in fp32.

**Frame-rate dropout and gaps (EB6 §4, v2).**
- Lags, box widths and clocks are in seconds. W counts processed steps, so it spans 30–90 s under dropout. That is accepted and reported.
- Gap ticks have π = w = 0. Their elapsed time is sampled over EB6 v2's range.

**Optimiser.**
- AdamW, learning rate from the gate ∈ {10⁻³, 3·10⁻⁴}, cosine decay, 1,000 warm-up steps.
- Weight decay 0.01, not on M₀, ω or ρ.
- Gradient clip 1.0.

**Initialisation.**
- Forget-gate biases set so the six heads' ordinary-tick rates are log-spaced from 1/(1 s) to 1/(10 h) (multi-timescale heads, X2 I4, X1 S5).
- ρ at 1/(1 h).
- ω = 0.
- M₀: value rows 0, normaliser row softplus⁻¹(0.01).
- e_same = e_other = 0, so the seats start indifferent to stream.

**Throughput (estimate, not measured).**
- About 1.0·10⁸ processed steps per epoch, with two towers.
- Window attention: 2 seats × 2 streams × 6 heads × 3 layers × W × 64 × 2 × 3 (forward and backward) ≈ 3·10⁷ FLOP per step.
- Projections and MLP ≈ 6 × 1 M × 2 ≈ 1.2·10⁷.
- Total ≈ 4·10¹⁵ FLOP per epoch. At realistic 20–40 TFLOP/s on a consumer GPU (the kernels are memory-bound at this width), that is **about 0.5–1 h per epoch**, comparable to EB6's chunk-parallel entrants. The sequential EB1/EB3/EB5 take 0.4 h to a day.
- The `whole_session` arm costs about the same FLOPs with more activation memory.

**Learnability gate (EB6 §6.4).** On 2 % of sessions, 2 GPU-hours, against the GRU (2 seeds). Alive statistics:
- the share of read mass on the memory term (neither 0 nor 1);
- the share on the other stream;
- the per-head effective rates;
- the kernel-match loss.

---

## 8. Baselines and ablation predictions (Principle 5; written before training)

**Nesting baselines (the same code with one setting changed; equal parameters ± the removed ones):**
1. **N-window:** memory off (M ≡ M₀, no writes). Sliding-window two-tower attention. *Decisive for the memory.*
2. **N-GLA:** W = 0. Normalised gated linear attention in two towers, the fixed-state envelope. *Decisive for the exact window.*
3. **N-full:** W = ∞. Two-tower whole-session Forgetting-Transformer attention, the upper envelope, under `whole_session` truncation with EC5 in the same arm.
4. **N-one-tower:** one token per tick (both people's features concatenated, as in Moshi's or NTPP's stacking), one memory, one clock. *Decisive for the seats.*
5. **N-no-lag:** every d_h = 0, values h_i. *Decisive for future-valued heads.*

**General baselines (EB6 §5.3):** GRU, Mamba-2, Gated DeltaNet, the whole-session Transformer and the Transformer-XL control, plus EC1's map arm at equal core budget.

**Decision rule.**
- EC5 counts only if it beats both N-window and N-GLA on L_pred at 2–30 s on interactions k ≥ 2. The margin must exceed twice the across-seed SD and the bootstrap 95 % half-width.
- Its distance to N-full is reported as the price of a bounded state.
- If it does not beat N-window, the memory is not earning its place, and EC5 is scored as N-window. If it does not beat N-GLA, it is scored as GLA.

| Removed or changed | Predicted change |
|---|---|
| memory (N-window) | 2–30-s L_pred rises on k ≥ 2 interactions, most at the start of each later interaction; unchanged within the first 30 s of a stream |
| exact window (N-GLA) | 0.1–3-s L_pred rises, most at frames where the full model's window read has low entropy (a few moments carry most of the weight); the carry gain at k ≥ 2 changes little |
| lags (N-no-lag) | 2–30-s L_pred rises; 0.1-s unchanged; the share of read mass on the memory falls |
| one tower (N-one-tower) | the contingency gap (shifted-partner minus real) shrinks; L_pred of him from her seat rises more than of her; seat-swap evaluation (her and him exchanged) is no longer symmetric |
| per-stream clocks tied | carry gain at k ≥ 2 worsens on the person whose learned rate differed most from the other's; with `partner_drain` > 0 at evaluation, the tied model loses her-stream carry as well |
| `kernel_match` off | the gap to N-full at 2–30 s on k ≥ 2 grows; the memory read share falls |
| `code_target` off | 0.1–1-s voice and timing L_pred rises slightly; the 2–30-s comparison with baselines is unchanged (the comparison is valid) |
| `k4_write` = 0 forced at test, after training with κ given | his-person rows at k ≥ 2 lose their carry gain; her-person rows keep most of theirs |
| d_φ = 8 (the low-dimensional version) | the persistence gain is lost on sessions whose window read spreads over many distinct moments (high entropy); low-entropy sessions are unaffected |

---

## 9. What EC5 can learn that EB1–EB5 cannot

1. **Exact, content-selected recall of single moments of either person, at any lag within the window, in both seats.**
   - EB1, EB3 and EB5 hold fixed-size maps or vectors that blend moments within a slot.
   - EB2 and EB4 recall exact moments, but each is a joint record of the dyad keyed from her side. Neither attends to his stream and hers as separate token sequences, with a learned seat relation.
   - EC5 can return "his token 1.3 s after hers" for whichever of her moments matches now. The lead and the latency are read by content, not fixed by a bin.
2. **Composition of reads across layers.**
   - Every EB operation is one read of one state.
   - EC5 stacks three. A later layer reads earlier layers' outputs of both towers, so it can retrieve what followed what followed. Without lags that two-hop retrieval needs two layers.
3. **A measured price for bounding the state.**
   - The whole-session Transformer is EC5 at W = ∞ and GLA is EC5 at W = 0.
   - One trained family therefore shows how much of the whole-session advantage a 76 k-number memory keeps. No EB design nests the upper envelope exactly.
4. **Whole-session credit assignment at linear cost.**
   - EB1 and EB3 (clip) and EB5 (state-dependent gates) are sequential and train with 600–1,200-step truncation.
   - EC5's gates read only tokens, never the state, so it is parallel over time. It can be trained on whole chained sessions, so gradient from a later interaction reaches the writes of an earlier one.
5. **Who wrote it decides how it fades.**
   - Per-stream clocks with content-dependent rates, and a configurable drain for his stream alone.
   - EB3's per-row rates are by person in seat order, which is close. But EB3 has no separate store of his content that `partner_drain` can act on without touching hers.

**What EC5 cannot do, said plainly:**
- **Size-dependent retention (the yield of EB1 and EB3).** What lasts is decided by age and by present content, not by how large a correction was.
- **Content-selected consolidation (EB4's replay).** Eviction is FIFO.
- **Per-association certainty (EC6's question).**
- **Beat the fixed-state recall bound beyond 30 s.**
- **Give its forecast without a decoder.** Values are learned projections, not features, so the read is not itself a forecast as EB3's M k is. H1's linear path covers that in the comparison.

---

## 10. Ingredients (cited to the X-files) and what was left out

| Ingredient | X-file (reports) | Where |
|---|---|---|
| One generator in two seats; reading him through her own model | X2 I2 (R35/36 Kx2, L6; R39 Q4; R41 S4; R44 V1); X3 A8 (R92 CP5, R94 CR1); X1 S2 | shared tower weights; his tower = her tower on his stream |
| Origin-split state (who wrote it) | X2 I1 (R34 N4; R38 P1) | one memory and one clock per stream; exact additive split of the read by origin |
| Episodic values filled in by what followed | X1 S8 (R22 A8, R25 C10, R27 Fx2, R31 J4) | lagged keys with box-mean values, exact in the window |
| Matrix fast-weight state | X3 A3 (R79 CC5, R80 CD4, R95 CS5); X1 U1 | M, line (2) |
| Spectrum of timescales | X2 I4 (R36 L5, R41 S1, R42 T, R46 X3); X1 S5 (R22–R26) | per-head, per-stream clocks, initialised log-spaced |
| Elapsed-time step; a gap is one step | X3 B7 (R79, R80 CD4, R122–R124) | δt in line (3); gap term |
| Presence as missing data | X3 B8 (R77 CA1, R120 DR1, R121 DS2) | π, w |
| Forgetting gated by learned time since last seen | X2 I20 (R36 L6, R37 O3, R52 AD2, R53 AE3), kin only | ρ and the gap clock; the rhythm-relative form is left out (below) |
| Population prior plus per-pair part | X2 I5 (R53 AE1, R54 AF1); X3 D4 (R57 AI6) | M₀ against M − M₀ |
| Stored records re-encoded under current weights | X3 A7 (R111 DI3, R112 DJ1) | ring of tokens; `memory_rebuild` |
| Own acts as known inputs | X3 B3 (R81 CE6, R124, R125 DW1); X2 I24; X1 K1 | her stream is input; `self_write` |
| Need keys a read, never shifts a mean | X3 D6 (R89, R101 CY2, R102 CZ2); X2 I23 | G_need in q only |
| Evidential read; attention as its key-only case | X3 C1 (R77 CA1, R103 DA4), kin | line (1) is the key-only, precision-free case |
| Multi-horizon likelihood of both people | X3 D1 (R57 AI6, R61 AM2); X1 T1 (R24); X2 I32 | EB6 L_pred; L_code is its next-unit form |
| Contrastive matched null | X2 I31 (R46 X2); X3 D2 (R59 AK2) | EB6 InfoNCE |
| Predictive-sufficiency bottleneck | X3 D3 (R109 DG2, R82 CF1, R88 CL2) | EB6 VIB on r |
| Controls in training | X1 T4 (R25, R26, R30) | T4 probes; the gate |
| Affect as reads of the operation | X3 C4 (R89 CM6, R112 DJ1) | §11 reads, evaluation only |

New, from the source field (not in the X-files): dGSLM's two shared-weight towers with attention across streams; the next-unit pair objective (dGSLM, NTPP, Moshi) as L_code over live Mimi codes; the windowed exact kernel continued into a compressive memory under one normaliser (LoLCATs, Infini-attention); the forget clock (Forgetting Transformer).

**Deliberately left out.**
- **Moshi's Depth Transformer and inner-monologue text stream.** She does not generate audio here, and her words come from Claude (Principle 4).
- **Acoustic delays.** No codes are generated.
- **dGSLM's duration loss.** EB6's timing targets cover it.
- **Antisymmetric lead score** (X2 I18). X2 notes that attention over lagged keys does not produce it. Here it is only a label-free evaluation read: her-on-his minus his-on-hers head mass at each lag. It is not built in.
- **Rhythm-relative forgetting** (X2 I20's ρ̂). It would need a second state per stream. The gap rate is learned without it.
- **Yield, replay, per-entry certainty.** Each costs a line. They are EB3's, EB4's and EC6's.
- **Learned eviction.** FIFO keeps the window an ordinary KV cache.
- **Coded turn phase as input.** It is an evaluation only.

---

## 11. What of its state could reach Claude (nothing decided)

These are label-free reads of the operation, for evaluation (X3 C4). Whether any is offered to the coupling, and how, is the operator's (`send_snippets`, K9, Q36, K4 untouched). No numbers or words are proposed for Claude's prompt, and none is a forecast-of-him score.
- **Read mass by source:** her tower's share on his stream vs hers, and on window vs memory.
- **Read entropy over the window:** how many moments explain the present.
- **The memory's own read M^σ φ(q^∘_t):** her compressed expectation from each person's past, in her coordinates.
- **Per-stream effective rates:** −dF/dt.

---

## 12. Risks I can see now, each with a repair

1. **The memory is unused** (the read leans on the window).
   - Repair: `kernel_match` trains φ from every window pair.
   - The gate's alive statistic (memory read share) and the N-window baseline decide.
2. **Kernel mismatch at the eviction boundary.** A moment's weight jumps when it moves from e^{q·k} to e^{ω}φφ.
   - Repair: `kernel_match`.
   - Report the read change at eviction on held-out streams.
3. **Normaliser domination over months.**
   - Additive writes accumulate mass in M's last row. Old mass can swamp the window if the clocks are slow.
   - The clock bounds it: with rate r ≥ r_min, the mass is ≤ max φ-sum / (1 − e^{−r_min δt}). A slow head therefore carries a large but bounded normaliser.
   - Repair: `memory_write = delta` (Infini's form) as an arm, and a floor on the slowest rate as an operator configuration (`rate_bounds`; default none).
4. **W spans more time under dropout.** Accepted. Report the per-δt L_pred (EB6 §6.1).
5. **Gap rates fit sampled gaps only** (CCEB3 G2).
   - Gaps are sampled, not learned.
   - Report the carry gain against the sampled range. Months extrapolate through `absence_clock`.
