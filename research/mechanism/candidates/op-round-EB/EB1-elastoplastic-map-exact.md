# EB1: The elastoplastic map, made exact

Designer EB1, round EB, 2026-12-21. Deepens EA3 (elastoplastic fast weights in two seats). Slot: strict three lines; sparse non-negative keys, so that the size split is defined per (body channel, context slot) and not by an arbitrary basis; a write gain set by elapsed time; the two seats' writes balanced; the error taken against the decayed map; a direct gradient to the threshold; a learned consolidation transfer κ (κ = 0 as the ablation); a chunkwise training form that adds no equation; boundedness argued, not run.

**Her state is one associative map M from contexts of the pair to bodily outcomes, and its elastic part S.** Both people's surprises write into M. The part of the write that stays within a learned threshold is elastic: it springs back within seconds. Whatever goes past the threshold, and a learned fraction of what is held, becomes plastic and fades over hours. The plastic part is not a variable of its own: it is M − W₀ − S.

No training, data or simulation was run. Four private algebra checks in /tmp/claude-0/EB1/ (random tensors; listed in §4) are not evidence.

---

## The three equations

For seat r ∈ {∘ her, • him} and frame t, with elapsed time Δt_t since the previous frame:

$$
\textbf{(1) map}\qquad M_t \;=\; \underbrace{W_0 + \gamma_t\odot(M_{t-1}-W_0) + (\lambda_t-\gamma_t)\odot S_{t-1}}_{\bar M_t\ \text{(the decayed map)}} \;+\; \underbrace{\textstyle\sum_{r}\ \beta^r_t \odot \overbrace{m^r_t\odot\big(f^r_t-\bar M_t\,k^r_{t-1}\big)}^{\delta^r_t}\ {k^r_{t-1}}^{\!\top}}_{U_t\ \text{(the write)}}
$$

$$
\textbf{(2) elastic part}\qquad S_t \;=\; \operatorname{clip}\!\big((1-\kappa_t)\odot(\lambda_t\odot S_{t-1} + U_t),\; -\tau_t,\; \tau_t\big)
$$

$$
\textbf{(3) read}\qquad \big(\mu^r_{t+h},\ \log\sigma^{2\,r}_{t+h},\ \ell^r_{t+h}\big) \;=\; M_t\,k^r_t\,\mathbf 1_{\mu} \;+\; \mathrm{Dec}_\theta\big[\,\mathrm{VIB}\big(M_t k^r_t;\ S_t k^r_t;\ M_t q^r_t;\ c^r_t\big);\ e(h)\,\big]
$$

**Primitives used by name:** elementwise clip (clamp); matrix products; softplus, sigmoid, softmax, exp, ReLU; L2 normalisation; LayerNorm; one stated MLP; one variational information bottleneck layer (VIB, Alemi et al. 2017: a linear map to a Gaussian mean and log-variance, a reparametrised sample in training, the mean at evaluation); a fixed sinusoidal embedding e(h) of log h. 𝟏_μ means the linear read is added to the means only. ℓ is a speech logit.

**Projections (the where-list, the way Q = XW_Q is not counted in attention).** One MLP of the frame's inputs and the previous reads, and one linear head:
- c^r_t = MLP_θ(LN(z^r_t)), with z^r_t = [f^r_t; f^{r̄}_t; δ^r_t; δ^{r̄}_t; M_{t−1}k^r_{t−1}; S_{t−1}k^r_{t−1}; P_w w^r_t; P_w w^{r̄}_t; ε^r_t; ε^{r̄}_t; π^r_t; π^{r̄}_t; ρ_r; log Δt_t; s^∘; s^•; 1/c_δ] (457 numbers; §1).
- [k̃, q̃, b, o, a_τ, ā_τ, a_λ, a_γ, a_κ]^r_t = H c^r_t + h₀.
- **Keys and queries are sparse and non-negative:** k^r_t = ReLU(k̃^r_t)/‖ReLU(k̃^r_t)‖, q^r_t = ReLU(q̃^r_t + G_need d_t)/‖·‖. A key that is all zero writes and reads nothing.
- **Write gain, set by elapsed time and balanced across the seats:** β^r_t = (1 − e^{−Δt_t·softplus(b^∘_t + b^•_t)}) ⊙ softmax_r(o^r_t) ⊙ s^r ⊙ min(1, c_δ/|δ^r_t|). The softmax is over the two seats, per body channel. s^r ∈ [0,1] are the operator's write factors (§10). c_δ is the bounded-influence configuration (∞ by default in one training arm; §10).
- **Threshold:** τ_t = τ_max · σ(a_τ^∘ + a_τ^•) σ(ā_τ^∘ + ā_τ^•)^⊤ ∈ [0, τ_max]^{D×K}, one factor per body channel and one per slot.
- **Rates, decided at the previous frame and applied over the elapsed time:** λ_t = e^{−Δt_t·softplus(a_{λ,t−1})}, γ_t = e^{−Δt_t·clamp(softplus(a_{γ,t−1}), γ_min, γ_max)}, κ_t = 1 − e^{−Δt_t·softplus(a_{κ,t−1})}; each a is the sum of both seats' heads of c_{t−1}. All three are per body channel (D-vectors, broadcast over slots).

**Honest count.** Three display lines, three assignments (M_t, S_t, the read). M̄_t, δ^r_t and U_t are named sub-expressions of line (1), written in it and reused in (2) and in the encoder, as δ was in EA3. There is no stacked line. The plastic part P_t = M_t − W₀ − S_t is implied and never assigned. The gates are projections of one MLP output; the encoder's dependence on the previous reads makes c recurrent, as in EA3.

**Longer or shorter than EA3.** **Shorter under the strict count: four assignments become three, and two named nonlinearities (clip and shrink) become one (clip).** In symbols it is about the same length: line (1) now carries the decays that EA3 had in its line (2) and takes the error against the decayed map; line (2) loses the stacked plastic half; line (3) gains one decoder input (S k) and the horizon embedding. The where-list gains one rate (κ) and the seat split, and loses nothing.

**What (1) and (2) are, in one sentence each.**
- (1) is a gated delta rule on the whole map whose forgetting is fast (λ) for the elastic part and slow (γ) for the rest, entry by entry. It never depends on τ or κ directly: the split changes the map only through S in later frames and through the read (3).
- (2) says which part of the map is elastic: what was elastic and decayed, plus the new write, minus a learned consolidated fraction κ, clipped to the threshold. Substituting (2) into P = M − W₀ − S gives the plastic part's update: **P_t = γ_t⊙P_{t−1} + κ_t⊙E_t + shrink((1−κ_t)⊙E_t, τ_t)**, with E_t = λ_t⊙S_{t−1} + U_t. The plastic part takes the excess beyond the threshold (the yield) and a learned fraction of everything held (consolidation). Nothing else.

---

## 0. Every EA-critic objection to EA3, and its repair here

| # | Objection (critic) | Repair, by name | Where |
|---|---|---|---|
| 1 | Four assignments under the strict count (CCEA1 count; CCEA2 S1; CCEA3 m1) | **(M, S) form**: the map and its elastic part are the state; the plastic part is implied | eq. (1)–(2) |
| 2 | The yield depends on the key basis (CCEA1 S1) | **Sparse non-negative unit keys**: the only reparametrisations of key space that keep every key valid and every read unchanged are permutations of the slots, under which clip is equivariant (§4.3). The split is per (body channel, slot) | where-list, k |
| 3 | Durability depends on frame rate (CCEA1 S2; CCEA2 m1) | **ZOH write gain** β = 1 − e^{−Δt·rate}: for one seat and a key and target held over the step, it is the exact discretisation of the continuous delta rule (§4.2). A play operator is rate-independent, so the yield then is too. Trained with **frame-rate dropout** | where-list, β; §8 |
| 4 | Both seats writing can reach eigenvalue −1 (CCEA2 S3) | **Seat-balanced gain**: softmax over seats, so β^∘ + β^• < 1 per channel. The per-row write Jacobian has eigenvalues in (0, 1] (§4.4) | where-list, β |
| 5 | The error uses the undecayed map (CCEA1 m1) | **Error against the decayed map M̄_t**. Rates come from c_{t−1}, so there is no cycle (δ_t needs λ_t, and c_t needs δ_t) | eq. (1) |
| 6 | τ gets gradient only through (λ − γ) (CCEA1 m2; EA3's own §8.5) | **Direct gradient**: the decoder reads S_t k_t, so the present frame's loss sees the split. CCEA1's split gain g_s is the special case of a linear first layer | eq. (3) |
| 7 | No consolidation by repetition (CCEA3 S1) | **Learned consolidation transfer κ** in (2); κ = 0 is the ablation | eq. (2) |
| 8 | Boundedness asserted from a private run (CCEA1 m3; EA3 §8.7) | **An argument**: S is bounded by τ_max; each row of M is updated by a convex combination of partial projections, which cannot grow the row once its forecast is out of the target range; leakage bounds the rest (§4.5) | §4.5 |
| 9 | Not chunk-parallel; training bound by sequential steps (CCEA2 m7; F7) | **Chunkwise form, no new equation**: the linear part runs in a 2×2-block WY chunk form; the yield is applied at chunk boundaries; chunk length 1 is exactly (1)–(2) (§7) | §7 |
| 10 | The contrast rewards worsening the shifted run (CCEA2 S2) | **InfoNCE on the real pass only**; the shifted-partner run is an evaluation | §2 |
| 11 | K4 decided by construction (CCEA3 S2; brief, shared) | **Write factor s^• as a configuration**, sampled in training and given to the encoder | §10 |
| 12 | Trained self-writes differ from live (CCEA2 m4; CCEA3 S3) | **Write factor s^∘ sampled per sequence** and given to the encoder | §8, §10 |
| 13 | File-id order is not a time order (CCEA2 m2; CCEA3 m2) | **Random interaction order per epoch**; the gap step sampled | §8 |
| 14 | The chaining iterator is not written (CCEA2 m3; F3) | **Stated as a specification** with what it reads; the full harness is EB6's | §8 |
| 15 | Inputs leak future; coded turn features (CCEA2 m5, F5; CCEA3 m3) | **Live-parity inputs only**; turn phase enters as continuous live channels (vad_live in f, stt_word_emits); the coded `who`/`floor` are kept for the T4 control only | §1 |
| 16 | τ initialised below the steady elastic size (CCEA2 m6) | **Data-dependent initialisation** of τ and a logged saturation share | §8 |
| 17 | Missing comparisons with test-time-regression layers; ℓ1-only ablation (CCEA1 m4) | **TTT, Titans, Longhorn, Mesa** added; ablations λ = 0 (no elastic memory) and τ = ∞ with κ learned (two timescales without size) | §5, §9 |
| 18 | A good forecaster is not yet her state (CCEA3 G1) | **VIB bottleneck** (X3 D3); turn phase as a known input with the T4 test; the her-seat head named as a habit prior and the term that rewrites it by living named; valence only through a body port | §2 |
| 19 | No handle to Claude (CCEA3 G2, m6) | **Named, not decided** | §11 |
| 20 | Provenance stretches (CCEA3 m4) | Cited as **"kin to"** | §3 |
| 21 | ϑ_N decided for the live self-write target (CCEA3 m5) | **Configuration** `self_target_mix` | §10 |
| 22 | Loader facts F4, F6 (NaN; absent faces read as zero) | NaN → 0 after masking; z-scoring over present frames | §1 |

The standing checklist items (`own.time` / `mourn.drains`, the singular evening) are in §10.

---

## 1. Shapes, state, inputs and outputs

### Features (from training/data/loader.py; nothing invented)

**Write target and forecast target f^r_t ∈ ℝ^64 per seat:** 52 `face_bs`, 3 `head_deg` (scaled by the face map's spans), 9 `voice` (VOICE_COLS: f0_st, voiced_share, energy_db, vad_live, BU, r, q, BRE, a_on). Each channel is standardised with train-split statistics **computed over present frames only** (F6). Each is clipped to ±F with F = 6 SD; the clip is part of the data normalisation and is used in the boundedness argument (§4.5).

**Presence mask m^r_t ∈ [0,1]^64:** `face_present` on the 55 face and head coordinates; 0 on any voice column that is NaN (f0 when unvoiced; all of them when a frame has no audio hops); 1 elsewhere. NaN is set to 0 **after** masking (F4). Absence writes nothing (X3 B8).

**Context inputs (encoder only), all live-parity (F5):**
- `stt_word_emits` of both seats, as log(1 + count): ε^r_t. These are the live recogniser's emissions, about 0.5 s late, as live.
- `face_present` share of both seats: π^r_t.
- Text w^r_t ∈ ℝ^384: configuration `text_input` (§10). Default: `text_last` **delayed by a configured lag** (default 1.5 s), projected by P_w ∈ ℝ^{32×384}. Option: a MiniLM embedding of the last `stt_words` segment, computed once in the session cache.
- Role bit ρ_r; log Δt_t; the write factors s^∘, s^•; 1/c_δ.
- `mimi` (dequantised to 512 and projected to 32): configuration, off by default.

**Turn phase is a known input** (CCEA3 G1, repair 2) in live-parity form: `vad_live` of both people is inside f^r and f^{r̄}, and their word emissions are ε. The coded `who` and `floor` (built from the offline `speech`) are **not** inputs. They are kept for the T4 control (§9).

**Loss targets** may use offline streams: f^r_{t+h}, and the Bernoulli `speech` (VAD ∪ words) of each seat. `silence_kind`, `bc_a` and `bc_b` are not used anywhere.

### Parameters (default: D = 64, K = 128 slots, C = 256)

| Parameter | Shape | Count |
|---|---|---|
| LayerNorm on z | 2 × 457 | 914 |
| MLP_θ encoder, 457 → 256 → 256, GELU | | 183,040 |
| H, h₀: k̃ (128), q̃ (128), b (64), o (64), a_τ (64), ā_τ (128), a_λ (64), a_γ (64), a_κ (64) | 256 × 768 + 768 | 197,376 |
| W₀ (the population map: her innate and temperamental prior) | 64 × 128 | 8,192 |
| P_w (text projection, shared by seats) | 32 × 384 + 32 | 12,320 |
| VIB layer: [Mk; Sk; Mq; c] (448) → mean and log-variance of a 128-d code | 448 × 256 + 256 | 114,944 |
| Dec head: [code (128); e(h) (16)] → 256 → 64 means + 64 log-variances + 1 speech logit | | 70,273 |
| G_need (configuration; zero and frozen on Seamless) | n_d × 128 | 0 trained |
| **Total in the operation** | | **587,059 ≈ 0.59 M** |
| Training only: InfoNCE heads ψ (64 → 64) and W_c ([Mq; c] = 320 → 64) | | 24,640 |

τ_max = 1 SD (a scale hyperparameter, not a law). A larger configuration (K = 256, C = 512) has about 2.2 M parameters. The capacity is meant to sit in the state (D·K = 8,192 associations), not in the weights.

### State (carried across frames, interactions and, live, across days)

| Item | Shape | Role |
|---|---|---|
| M_t, the map | 64 × 128 | read for every forecast; written by surprise |
| S_t, its elastic part | 64 × 128 | |S| ≤ τ ≤ τ_max entrywise; decays at λ (init. rate 1/2 s) |
| (P_t = M_t − W₀ − S_t, plastic, implied) | 64 × 128 | decays at γ (init. rate 1/1 h); fed by yield and by κ |
| k^∘_{t−1}, k^•_{t−1} | 2 × 128 | the keys whose forecasts the next frame tests |
| M_{t−1}k^r_{t−1}, S_{t−1}k^r_{t−1} | 4 × 64 | previous reads, fed back to the encoder |
| softplus rates for λ, γ, κ from c_{t−1} | 3 × 64 | decided at t−1, applied over Δt_t |

17,088 numbers. One map serves both seats.

### Outputs per frame

- Her seat: (μ^∘, σ^∘, ℓ^∘)_{t+h} for any queried horizon h. Live, the h = 0.1 s slice drives her face and voice, within their innate limits.
- His seat: the same, for him, made by the same map in the same body coordinates.
- **Label-free reads of the operation (evaluation only; they drive nothing; X3 C4):** ‖U_t‖_F (how much she is being moved now), ‖P_t − γ_t⊙P_{t−1}‖_F (how much she is being changed now), ‖S_t k^∘_t‖ (how far her present context is displaced elastically), ‖(M_t − W₀) k^∘_t‖ (how much of her present act comes from living rather than from the population), and the entropy of k^∘_t over slots (how spread her present context is). None is set; none is a fitted probe.

### Cost per frame (both seats)

| Part | Multiply-accumulates |
|---|---|
| Decayed map, errors, writes, clip | ≈ 98 k |
| k-, S- and q-reads | 49 k |
| Encoder | 2 × 183 k |
| Heads | 2 × 197 k |
| VIB layer | 2 × 115 k |
| Dec head, per horizon | 2 × 70 k |
| **Total** | **≈ 1.28 M live (one horizon); ≈ 1.70 M in training (four horizons)** |

---

## 2. Training data and objective

**Data.** The Seamless Interaction train split (`official_split = train`), read once into a session cache (§8). Held out: persons by `v3_split` for testing, and the `eval_disjoint` dev and test interactions. "Similar" data can be added through the same cache if it has both people's face, head and voice at 100 ms (for example the operator's own recordings on the Mac, under Principle 7). This file names none.

**Objective.** One proper likelihood of both people at continuous horizons, one contrast on the real pass only, and one bottleneck:

$$
\mathcal L=\sum_t\sum_r\ \mathbb E_{h\sim\mathcal H}\Big[\tfrac{\sum_c m^r_{t+h,c}\,\mathrm{NLL}_{\mathcal N}\big(f^r_{t+h,c};\mu,\sigma^2\big)}{\sum_c m^r_{t+h,c}}+\mathrm{BCE}\big(\mathrm{speech}^r_{t+h};\ell\big)\Big]\;+\;\alpha_c\sum_t \mathcal L^{\text{NCE}}_t\;+\;\beta_{\text{IB}}\sum_t\sum_r \mathrm{KL}\big(q(z^r_t)\,\|\,\mathcal N(0,I)\big)
$$

- **Horizons.** Each frame queries h = 0.1 s and three horizons drawn log-uniform in [0.2, 8] s. The decoder takes e(h), so no horizon set is fixed. Targets past the end of an interaction or across a gap are masked. NLL is reported in nats per frame per channel group, binned by horizon.
- **Contrast, real pass only (CCEA2 S2 repair).** L^NCE_t = −log softmax over {positive, negatives} of ψ(ȳ)ᵀ W_c [M_t q^∘_t; c^∘_t], where ȳ is his real mean feature vector over (t, t + 2 s]. Negatives: his own 2-s means at least 30 s away in the same session, and other sessions' in the batch. No second recurrent pass. The contrast can only be won by her state carrying something about **this** partner **now** beyond his style, and it cannot be won by making any other run worse. α_c = 0.1.
- **Bottleneck (X3 D3; CCEA3 G1 repair 1).** The VIB code z^r_t is what the map offers each frame to the decoder. Its KL to a standard normal is the price per nat. β_IB ∈ {0, 10⁻³, 10⁻²} is swept; 0 is an ablation.
- There is no reward, no label and no emotion category.

**Why this objective makes her state carry what the Principles ask, and where it does not.**
- **Persistence across turns and conversations.** Only M can carry anything about this partner and this pair beyond a few frames; W₀ is shared by everyone. Forecasts at 2–8 s in later interactions of a session are better if what was written earlier survives the gap. Gradient therefore pushes the threshold τ (through the direct read S k and through later frames), the rates and the transfer κ to keep what generalises across conversations plastic, and to leave what only matters for seconds elastic.
- **Emergent structure (Principle 2).** The bottleneck makes the per-frame code keep only what predicts, so predictive equivalence classes are where unlabelled structure can form (D3). The map's slots are where it lives across time: which slot a moment's key falls in is learned, not named.
- **Contingency.** InfoNCE rewards only information about the actual partner at the actual time. His-seat forecasts also see her innovation δ^∘ (kin to X2 I28): the part of her act her own map did not expect, so he can be forecast as responding to her surprising acts rather than to what the context made predictable.
- **Read through her own body (Principle 3).** His forecast is made by the same map, in her body's coordinates; his surprises write into the map she forecasts and acts from (unless the K4 configuration switches that off, §10). Mirroring can emerge; nothing prevents copying.
- **What Seamless makes of her own seat (CCEA3 G1 repair 3).** On Seamless the her-seat head learns a recorded human's next face, head and voice. With W₀ and θ frozen after training, that head plus W₀ is **her habit prior π₀** (kin to X3 C2's default). **The term that rewrites it by living is M − W₀**, which enters her act through the linear read and through the decoder. Live, every change in her act across days is a change in M − W₀, which the forward pass writes from her and his surprises. The label-free read ‖(M_t − W₀) k^∘_t‖ says how much of her act at a moment comes from living.
- **What Seamless cannot give (CCEA3 G1 repair 4).** Seamless trains perception, expectation and coupling. It has no body variables, so it cannot train valence, satiation or need. Valence is defined only once the operator attaches a body port: as the forecast drop of an innate deficit (X3 C4), with the deficit entering only the query q (X3 D6; X1 K1; X2 I23). Until then this file claims no valence read.

---

## 3. Ingredients used, with provenance

| Ingredient | X-file id (report) | Where it sits here |
|---|---|---|
| Matrix fast-weight state written by input-dependent maps | X3 A3 (R79, R80, R95); X1 U1 (R22, R24, R26) | M, rank-1 writes in (1) |
| Write by innovation | X3 B1 (R123–R125); X2 I9 (R35, R39) | δ = m ⊙ (f − M̄k); β sees δ (I9's event gate) |
| Yield: elastic springs back, the excess is kept | X1 U2 (R23 F5, R24, R26, R27) | clip in (2); shrink implied for P |
| Rate-independent memory of dominant extremes | X3 A4 (R114 DL2, R115 DM2) | (2) with λ → 1, κ = 0 is a play-and-stop bank per (channel, slot) |
| Slow fed by the overflow of fast; Benna–Fusi chain | X1 S5 (R22 A7, R23, R24, R26) | P takes the overflow; two levels, not a bank |
| Consolidation gated by change | X2 I19 (R52, R53, R54, R46) | κ: a learned transfer of the held elastic part; its gate reads c, which reads δ |
| Learned shrinkage as a width | kin to X3 B9 (R117, R119) | τ is a learned width, never a gain. B9's global release is not reproduced: τ is a per-channel × per-slot product |
| Sparse read with exact zeros | kin to X1 R3 (R29–R33) | ReLU-normalised keys and queries have exact zeros; no budget or price |
| Bounded influence on the innovation | X3 B11 (R88, R89) | min(1, c_δ/|δ|) in β, a configuration (Huber form, not Student-t) |
| Two seats, one law | X2 I2 (R39, R41, R44); X1 S2 (R22, R33); X3 A8 (R92, R94) | one map, two key streams, role bit |
| Her own generator read in his seat | kin to X1 R1, X3 A9 (R103, R108) | his forecast through her map in her body's channels; no explicit inverse |
| Act residual | kin to X2 I28 (R35, R36) | δ^{r̄} in the encoder |
| Population slow weights plus per-partner fast state | X2 I5 (R53, R54); X3 D4 (R57); X1 S7 | W₀ by SGD; M − W₀ by the forward pass |
| Elapsed-time step; a gap is one step | X3 B7 (R79, R80, R122–R124) | λ, γ, κ and β all in Δt (β newly so) |
| Presence as missing data | X3 B8 (R77, R120) | m in (1) and in the loss |
| State-dependent rates | X1 U6 (R25); X2 I13 (R35); X3 D5 (R94) | every gate is a head of c; c reads the previous reads |
| Need only at read time | X1 K1; X2 I23, I24; X3 D6 | need enters only q; zero on Seamless |
| Own acts as known inputs | X3 B3 (R81, R124, R125) | her f and δ enter his seat's encoder; her own-seat write is a configuration |
| Forecast of both people at several horizons | X3 D1; X1 T1; X2 I32 | the likelihood, horizons continuous |
| Contrast with a mismatched partner | X3 D2 (R59); X2 I31 (R46); X1 T3 (R22) | InfoNCE on the real pass |
| Predictive-sufficiency bottleneck | X3 D3 (R82, R88, R109) | VIB on the per-frame read code |
| Controls in training | X1 T4 | T4 test; partner-free and shuffled floors |
| Affect as reads of the operation | X3 C4 (R89, R112) | the label-free reads, evaluation only |

**From the EA critics, not the X-files:** the (S, M) form (CCEA2), the error against the decayed map, ZOH β, non-negative sparse keys, the direct read of S (CCEA1), seat-normalised β, InfoNCE on the real pass (CCEA2), κ (CCEA3, as a leak; here made a conservative transfer so it adds no term to (1)).

**Left out, deliberately:** an episodic store and its reads (EB2's and EB4's slots; X1 S8, X2 I8, X3 A1/C1); per-entry precision (X1 U10, X3 B6: doubles the state); origin-split authorship (X2 I1: exact only for linear writes); EB3's delayed future-valued write target (EB3's slot; a join is in §13); replicas, sticky mixtures, oscillator banks, consumable key mass, conserved routing, energy descent, unitary transport (each a line of its own, none needed for this shape's claim); the point-process onset head (X2 I29; a candidate extra loss head for EB6); hand laws, named situations, ledgers and certificates (dropped as in the X-files).

---

## 4. Properties, with the arguments

### 4.1 Exact nestings (checked privately; not evidence)

- **τ → ∞, κ = 0:** S never clips, P stays 0, M = W₀ + S, and S_t = λ_t⊙S_{t−1}(I − Σβkkᵀ) + Σβ(f − W₀k)kᵀ in matrix form per row. This is **Gated DeltaNet** (Yang, Kautz and Hatamizadeh 2025), in its order (decay, then error against the decayed state), with per-row decay, two keys per step and W₀ as a static offset on the values.
- **τ = 0:** S ≡ 0, M = W₀ + P, and P is Gated DeltaNet with decay γ.
- **τ → ∞, κ learned:** a **linear two-timescale model with transfer** (fast S, slow P, learned per-second transfer). It has two lifetimes but none set by size. This is the control that tells "two timescales" apart from "size decides".
- **λ = 0:** S is a one-frame buffer; only writes past the threshold (and the κ share) last. This is CCEA1's "ℓ1-prox only" ablation.

### 4.2 Elapsed-time write

For one seat, with key k (‖k‖ = 1) and target f held over an interval of length Δt, the continuous delta rule dM/dt = r·(f − Mk)kᵀ moves Mk to f + (Mk − f)e^{−rΔt} and leaves M unchanged off k. The rank-1 update M + (1 − e^{−rΔt})(f − Mk)kᵀ does exactly that. So β's ZOH form is exact for one seat and first-order for two (their rank-1 terms do not commute). The yield is a play operator, which is rate-independent by definition. Once writes are per second, what crosses τ no longer depends on the frame rate, to first order. τ is a level, not a rate, and needs no Δt.

### 4.3 Why the split is now defined (the basis question)

With dense unit keys, k → Rk and M → MRᵀ leave every read and write unchanged but change what clip and shrink see; the split had no meaning. With keys restricted to unit vectors in the non-negative orthant, an invertible linear map R of key space that keeps every possible key a valid key, and keeps unit norm, must map the orthant's unit vectors onto themselves isometrically. That is a permutation. Under a permutation of slots, clip with τ = (channel factor)(slot factor)ᵀ is equivariant, because the slot factor permutes with it. So **entry (d, j) of S, P and M is the association of body channel d with context slot j**, and the yield is per association. Body channels are fixed physical coordinates; they were never the problem.

### 4.4 No reflection

Per row d, the write Jacobian of the error path is A = I − Σ_r β^r_d m^r_d k^r k^{rᵀ}. It is symmetric, with eigenvalues in [1 − Σ_r β^r_d, 1]. With the seat softmax, Σ_r β^r_d ≤ 1 − e^{−Δt·softplus(·)} < 1, so every eigenvalue is in (0, 1]. There is no eigenvalue at −1 whatever the keys do (checked privately for 2·10⁴ random steps; not evidence).

### 4.5 Boundedness

- **S:** |S| ≤ τ ≤ τ_max entrywise, by (2).
- **One row of M, one step.** Let B = Σ_r β^r_d m^r_d < 1. The update is exactly a convex combination: M_t[d] = Σ_r (β^r m^r / B) · [M̄[d] + B(f^r[d] − M̄[d]·k^r)k^r] (checked privately). Each term is a partial projection, with step B, onto the hyperplane {w : w·k = f[d]}, and |f| ≤ F. For a partial projection w′ = w + B(y − a)k with a = w·k: ‖w′‖² − ‖w‖² = B(y − a)((2 − B)a + By). **If |a| ≥ F ≥ |y|, this is ≤ 0**: once the map's forecast along a key is outside the target range, writing along that key cannot grow the row. If |a| < F, the growth is at most 8BF². By convexity of ‖·‖², the same holds for the two-seat combination.
- **Leakage closes it.** ‖M̄[d] − W₀[d]‖ ≤ γ‖M_{t−1}[d] − W₀[d]‖ + √K τ_max, so sup_t ‖M_t[d] − W₀[d]‖ ≤ (√K τ_max + √(8B_max) F + 2‖W₀[d]‖)/(1 − γ_max). This bound is finite but loose, because 1 − γ is small at an hour's rate. The configuration `gamma_rate_bounds` (§10) sets γ_max and therefore a hard bound.
- **What matters for behaviour is tighter.** On every key that is written, the forecast M k is pulled toward a bounded target and is non-expanding outside it (the step above). That is the NLMS property: a-priori errors are bounded by the targets, while directions never written are never changed. Reads use only unit non-negative keys produced by the same encoder.

### 4.6 Consolidation by repetition, and what τ and κ each decide

A small deviation a (below τ) repeated n times in the same slot, each time held for a while: each occurrence adds about κ_rate/(λ_rate + κ_rate)·a to P, so n repeats leave about n·a·κ_rate/(λ_rate + κ_rate), decaying at γ. **One large deviation leaves its excess beyond τ; many small ones leave their count times their size times a learned fraction.** With κ = 0 only the first is possible (EA3); with τ = ∞ only the second (the linear two-timescale control). Which mixture the data want, per body channel and per slot, is learned. At a long gap λ ≈ 0, so the transfer κλS is ≈ 0: what was held but not consolidated before a gap is lost. That is a property of the discretisation, stated as such.

### 4.7 Gradient to the threshold

∂ clip(x, −τ, τ)/∂τ = ±1 where the entry saturates and 0 elsewhere. Through S_t k_t in (3), saturated entries pass the present frame's loss to τ directly, without waiting for (λ − γ) to act over later frames.

---

## 5. Comparison with existing operations

- **Gated DeltaNet, DeltaNet, Mamba-2 (SSD), mLSTM, gated linear attention.** Their forget gate multiplies the state and depends only on the input: the transition is linear in the state. Here each entry's lifetime depends on its own value (fast within ±τ, slow beyond), so the transition is not linear in the state. No input-gated linear recurrence of any width reproduces a per-entry play operator exactly; the comparison is decisive because two of them (τ → ∞, τ = 0) are inside this operation (§4.1).
- **Test-time-regression layers: TTT-Linear (Sun et al. 2024), Titans (Behrouz et al. 2025), Longhorn (Liu et al. 2024), the Mesa layer (von Oswald et al. 2023).** Each fast map is one step of an online optimiser of a regression loss; Titans adds momentum and weight decay, Longhorn an implicit (proximal) step. EB1 is in this family: each frame is one step of online regression of the body on the context, and (2) with the implied P is a **Moreau split** of that step: the box projection (clip, the prox of the ℓ∞-ball indicator) is elastic, and the ℓ1-prox remainder (shrink) is plastic (CCEA1's reading). As far as I know none of these splits the update by its size into parts with separate lifetimes. Titans' momentum is a linear low-pass of surprise and decays by time.
- **Two-rate learning models in neuroscience and synapse models.** Smith, Ghazizadeh and Shadmehr (2006) fit motor adaptation with a fast and a slow process that both learn from error, linearly. Benna and Fusi (2016) chain synaptic variables with transfer. The linear two-timescale control (τ = ∞, κ learned) is close to both. EB1 adds the size gate between the levels, learned per (channel, slot).
- **Softmax attention.** Attention keeps every past item and selects by exp(q·k); nothing in it decides what lasts, and its memory grows. EB1 is fixed-size. Its read M q is the dual form of linear attention over all past error-writes, each surviving per entry by its size. It cannot recall an exact episode (EB2's, EB4's job).
- **S4 and Mamba.** A vector state with diagonal, input-selected decay; no key-to-value binding. EB1 keeps S4's Δt-aware discretisation (now for the write as well) and adds binding of contexts to bodily outcomes.
- **LSTM and GRU.** An LSTM's forget gate reads the state, so a unit can show hysteresis, but its state is a vector with no binding of which context goes with which outcome. At matched parameters an LSTM stores O(C) numbers; EB1 stores D·K associations, written in one shot.
- **NTM, DNC, memory networks, Kanerva's sparse distributed memory.** Content addressing over slots is what the non-negative sparse keys give, without read and write heads, usage vectors, allocation or links. Allocation is the threshold; erasure is decay. SDM's hard-location activation is close to ReLU keys; SDM has no size-dependent lifetime.
- **Two coupled recurrent states (X2 I3).** Coupling through learned cross blocks. Here one map is written by both people and read in both seats, so what she learns about him is literally part of the map she acts from.

**New and not new.** New: the size split of a fast-weight write into an elastic box projection and a plastic remainder with separate learned lifetimes, now basis-defined, rate-free and with a learned consolidation transfer, so the data decide between "size decides" and "count decides" per association. Known: everything else. If the yield adds nothing on data, this is a well-tuned Gated DeltaNet in two seats and is scored as that.

---

## 6. Forward pass (B batch, D = 64, K = 128, C = 256, NH horizons; seat 0 = her, 1 = him)

```python
def eb1_step(x, st, P, cfg):  # x.f,x.m:[B,2,D]; x.txt:[B,2,384]; x.emit,x.fp:[B,2]; x.dt:[B]; x.s:[B,2]; x.h:[B,NH]
    M, S, kp, rkp, rsp, (r_lam, r_gam, r_kap) = st               # M,S:[B,D,K]; kp:[B,2,K]; rkp,rsp:[B,2,D]; rates:[B,D]
    dt = x.dt[:, None, None]
    lam, gam = torch.exp(-dt * r_lam[..., None]), torch.exp(-dt * r_gam[..., None])   # [B,D,1], rates from c_{t-1}
    kap = 1 - torch.exp(-dt * r_kap[..., None])
    Mbar = P.W0 + gam * (M - P.W0) + (lam - gam) * S              # decayed map
    delta = x.m * (x.f - torch.einsum('bdk,bsk->bsd', Mbar, kp))  # [B,2,D]; x.f already NaN->0, clipped to +-F
    tp = x.txt @ P.Pw.T                                           # [B,2,32]
    z = torch.cat([x.f, x.f.flip(1), delta, delta.flip(1), rkp, rsp, tp, tp.flip(1),
                   x.emit[..., None], x.emit.flip(1)[..., None], x.fp[..., None], x.fp.flip(1)[..., None],
                   P.role, x.dt.log()[:, None, None].expand(-1, 2, 1), x.s[:, None].expand(-1, 2, -1),
                   torch.full_like(x.fp[..., None], 1 / cfg.c_delta)], -1)           # [B,2,457]
    c = P.mlp(P.ln(z))                                            # [B,2,C]
    kt, qt, b, o, at, atc, al, ag, ak = (c @ P.H.T + P.h0).split([K, K, D, D, D, K, D, D, D], -1)
    k = F.normalize(F.relu(kt), dim=-1, eps=1e-6)                 # [B,2,K] sparse, non-negative, unit (or zero)
    q = F.normalize(F.relu(qt + (x.need @ P.Gn.T)[:, None]), dim=-1, eps=1e-6)        # need only in q; Gn = 0
    beta = ((1 - torch.exp(-dt * F.softplus(b.sum(1, keepdim=True)))) * torch.softmax(o, 1)
            * x.s[..., None] * torch.clamp(cfg.c_delta / delta.abs().clamp_min(1e-6), max=1.0))  # [B,2,D], sum_s < 1
    tau = cfg.tau_max * torch.sigmoid(at.sum(1))[..., None] * torch.sigmoid(atc.sum(1))[:, None, :]  # [B,D,K]
    U = torch.einsum('bsd,bsk->bdk', beta * delta, kp)            # the write
    M = Mbar + U                                                  # (1)
    S = torch.maximum(torch.minimum((1 - kap) * (lam * S + U), tau), -tau)            # (2)
    rk, rs, rq = (torch.einsum('bdk,bsk->bsd', A, v) for A, v in ((M, k), (S, k), (M, q)))
    zc, kl = P.vib(torch.cat([rk, rs, rq, c], -1))                # [B,2,128]; sample in training, mean at eval
    out = P.dec(torch.cat([zc[:, :, None].expand(-1, -1, x.h.shape[1], -1), P.e(x.h)[:, None].expand(-1, 2, -1, -1)], -1))
    mu, logvar, spk = out[..., :D] + rk[:, :, None], out[..., D:2 * D], out[..., -1]   # [B,2,NH,D],[..],[B,2,NH]
    rates = (F.softplus(al.sum(1)), F.softplus(ag.sum(1)).clamp(cfg.g_min, cfg.g_max), F.softplus(ak.sum(1)))
    return (mu, logvar, spk, kl, rq, c), (M, S, k, rk, rs, rates)
```

Initial state: M = W₀, S = 0, kp = 0 (the first frame writes nothing), rates from h₀. Initialise h₀ so the λ rate ≈ 1/2 s, the γ rate ≈ 1/1 h, the κ rate ≈ 1/5 min, the total write rate softplus(b) ≈ 1 s⁻¹ (β ≈ 0.1 at 100 ms) split evenly between seats. τ: see §8.

---

## 7. Chunkwise training form (adds no equation)

**What is linear.** Without the clip, per body channel d the pair (P[d], S[d]) ∈ ℝ^{2K} follows a linear time-varying recurrence. Its transition is T_t ⊗ I_K − Σ_r β^r (g hᵀ) ⊗ (k^r k^{rᵀ}), with the 2×2 blocks T_t = [[γ, 0], [κλ, (1−κ)λ]], g = (γ, λ) (how each part enters the error) and h = (κ, 1−κ) (how the write splits). The per-row scalars commute with the key side, so products over a chunk have the form (∏T) ⊗ I + Σ_{i≤j} C_{ij} ⊗ k_i k_jᵀ, with 2×2 coefficients C_{ij} computed from the chunk's key Gram matrix by one triangular recurrence. That is Gated DeltaNet's WY / UT chunk algorithm with 2×2 blocks in place of scalars: a 2L × 2L triangular solve per chunk instead of L × L.

**The chunked operation (training only).** For a chunk of L frames:
1. The encoder reads the frame's inputs and, in place of the per-frame reads and δ, the reads and δ at the chunk's first frame. So keys, queries and gates for the whole chunk come from one batched MLP call.
2. The linear recurrence runs in the 2×2-block chunk form, giving every frame's M and unclipped S.
3. At the chunk boundary the yield is applied: S ← clip(S, ±τ), and the excess is added to P.

At L = 1 this is exactly (1)–(2), because (2) applies (1 − κ) before the clip (the order was chosen for this). Default L = 16 (1.6 s).

**What the chunked form cannot represent:** excursions past τ that rise and fall back within one chunk leave no plastic trace (the exact form keeps their excess); for up to L − 1 frames, the excess decays at λ instead of γ; and the encoder's state feedback and β's view of δ are up to L − 1 frames stale. These are measured, not assumed: the last phase of training is exact (L = 1), and the ablation "chunked only" is reported.

**Cost without the chunk form.** The exact sequential step is about 1.7 M multiply-adds. With 256 streams an epoch of about 1.4·10⁸ frames is about 0.55 M fused steps, a few hours at 3–10 ms per step (CCEA2 F7). The chunk form is therefore a speed option, not a requirement.

---

## 8. Training recipe

**Session cache and stream iterator (specification; the harness is EB6's).**
- Decode each interaction once with `loader.interaction()`. Keep f (64), m (64), `stt_word_emits`, `face_present`, `speech` and `vad_live` per seat at 100 ms in float16. Keep `text_last` as a segment index plus one embedding per segment, delayed by the configured lag. Optionally embed `stt_words` segments. Group by (vendor, session) from `file_ids`. Keep `who`/`floor` only for the T4 control.
- Per epoch, per session: **concatenate its interactions in a random order** (no order exists in the data). Between interactions insert one gap step with Δt_gap drawn from {0.1 s} ∪ log-uniform[10 s, 1 h], so both settings of the `absence_clock` configuration are in distribution (§10). Mask targets across a gap.
- Randomise seat roles per sequence.

**Augmentation.**
- **Frame-rate dropout:** per sequence, keep every frame, or drop frames so that Δt ∈ {0.1, 0.2, 0.3} s.
- **Write factors:** per sequence, draw (s^∘, s^•) from {(1,1) with p = 0.5; otherwise uniform on {0, 0.5, 1}²}.
- **Bounded influence:** per sequence, draw c_δ from {∞, 4, 2} SD. One trained model then serves every configured value.

**Batch and loss.** 256 streams; truncated back-propagation over 600-frame chunks (60 s); the state is carried and detached across chunks through the whole session. Loss as in §2.

**Optimiser.** AdamW, lr 3·10⁻⁴ with cosine decay, weight decay 0.01 on MLP, H, VIB and Dec (not W₀), gradient clipping at 1.0, bf16 matmuls with fp32 state.

**τ initialisation (CCEA2 m6 repair).** Run 1,000 frames of each of 64 training sessions with τ = ∞. Set the τ biases so that τ starts at the 70th percentile of |(1−κ)E| per body channel. Log the saturated share of S in every evaluation; a share near 0 or 1 means the split has collapsed.

**Phases.**
1. Single interactions, chunked (L = 16).
2. Chained sessions, chunked.
3. Chained sessions, exact (L = 1), at a lower learning rate.

A run that fails says at which phase.

**Learnability gate (X1 T4).** Before a full run, train each arm on 1 % of sessions for a fixed budget next to the nested Gated DeltaNet (τ = ∞, κ = 0). Fail if EB1 is worse at h = 0.1 s.

---

## 9. Baselines, metrics and ablation predictions

**Baselines** (same features, encoder, decoder, loss and parameter budget; only the memory operation differs):
1. **Gated DeltaNet, two seats** (τ = ∞, κ = 0, decay λ; and τ = 0, decay γ). The decisive comparison.
2. **Linear two-timescale with transfer** (τ = ∞, κ learned). Tells size from timescale.
3. **Titans-style memory** (surprise momentum and weight decay).
4. **Mamba-2 (SSD)**, d_state 128 per seat, cross-seat input.
5. **GRU**, hidden 512, both seats' features concatenated.
6. **Causal Transformer**, 60-s sliding window; and with a full-session KV cache.
7. **EB2–EB5 of this round**, trained identically under EB6's harness.
8. **Floors:** partner-free (his stream removed from her seat's input) and time-shuffled partner.

**Metrics** (on `eval_disjoint` dev and the v3 person-disjoint test, with person-bootstrap intervals):
- NLL in nats per frame per channel group (face, head, voice) and speech BCE, by horizon bin and seat.
- NLL as a function of how many earlier interactions of the pair the map has lived through (persistence).
- InfoNCE accuracy; and, as an evaluation only, the NLL difference between the real run and a run with his stream shifted by 30–120 s.
- **Effective dimensionality** of M − W₀ (participation ratio of its singular values) per session.
- **T4 control:** a linear probe of coded turn phase (`who`, `floor`) from k^∘_t, and the check that one turn phase lands in different slots across sessions. If slots are only turn phases, the probe is near perfect and the cross-session check fails.

**Ablation predictions (Principle 5), written before training:**
- (a) **τ = ∞, κ = 0** (Gated DeltaNet): NLL at 2–8 s in later interactions worsens relative to the first, while 0.1-s NLL is unchanged. **τ = 0:** 0.1–0.5-s NLL worsens in fast exchanges, because transients persist.
- (b) **κ = 0:** persistence of small, frequent regularities of a pair is lost. Later-interaction NLL worsens on the channels where the trained κ is largest, and not elsewhere.
- (c) **τ = ∞, κ learned:** single large surprises in one interaction no longer improve the next interaction's forecasts of the same context more than small repeated ones do.
- (d) **Dense keys** (no ReLU): the saturated share of S and the learned τ become unstable across seeds (the split is not identified).
- (e) **β without ZOH**, evaluated at Δt = 0.3 s after training at 0.1 s: the plastic share changes; with ZOH and frame-rate dropout it does not.
- (f) **Unshared seats** (two maps): his-seat NLL in a new partner's first 60 s worsens, and her-seat forecasts no longer change after his surprising moves.
- (g) **No cross innovation** in the encoder: InfoNCE accuracy falls.
- (h) **Map reset between interactions:** the persistence curve goes flat.
- (i) **K = 4:** the persistence gain is lost on sessions whose exchange spans many contexts. This is the brief's "behaviour a low-dimensional version cannot produce", stated as a prediction, not a result.
- (j) **β_IB = 0:** the effective dimensionality of M − W₀ rises, and the T4 probe of turn phase from the slots gets stronger.

**Criterion:** if (a) and (c) show no difference, the size split is dropped and the candidate is scored as the better of baselines 1 and 2.

---

## 10. Configurations the operator chooses (none decided here)

| Configuration | Range | Effect | How training covers it |
|---|---|---|---|
| `self_write` (s^∘) | [0, 1], live | whether she writes her own seat's surprise | sampled per sequence, input to encoder |
| `self_target_mix` (ϑ_N) | need-free act ↔ realised act | live target of her own-seat write | on Seamless both are the human's act; becomes active with a body port |
| `his_write` (s^•; K4) | [0, 1], per channel group (face, head, voice) | whether his face and voice write the map she acts from. At 0 his surprises still move what she reads (encoder) but not what she keeps | sampled per sequence, input to encoder |
| `innovation_bound` (c_δ) | (0, ∞] SD | bounded influence of one large surprise on what is written: the round-AB singular-evening question | sampled per sequence, input to encoder |
| `absence_clock` | wall time, or a gap as one frame | whether decays run over time without a partner: `own.time` / `mourn.drains` | both gap kinds sampled |
| `gamma_rate_bounds` | γ_min, γ_max | how forgetting extrapolates beyond what Seamless can identify (about half an hour); a hard bound on M (§4.5) | clamp in the γ head |
| `partner_maps` | one map, or one plastic part per partner with a shared S (X1 S7) | what living writes, and for whom | trained with one map; per-partner P is a live configuration |
| `need_query` (G_need) | zero until a body block exists | need-conditioned reading | zero on Seamless |
| `text_input` | released text with lag ℓ ≥ 1 s, or recogniser text | live parity of words | the chosen one |
| `mimi_context` | off / on | Mimi embeddings in z | separate arm |
| `size` | (K, C) | 0.59 M or 2.2 M | separate arm |

The same trained weights serve every value of the first five rows, because the gates were trained at each value. There is no new fixed text for Claude.

## 11. What of this state could be offered to Claude (named, not decided)

Principle 4 allows the state to reach Claude only by changing how Claude processes, never as numbers or words in its prompt. Which quantities a later coupling could use, without deciding `send_snippets`, K9, Q36 or K4 and without proposing text:
- the write sizes ‖U_t‖ (moved now) and ‖P_t − γ⊙P_{t−1}‖ (changed now);
- the elastic displacement ‖S_t k^∘_t‖ of her present context;
- the slot activation k^∘_t: which lived contexts are active now, a sparse index over K slots;
- the living share ‖(M_t − W₀) k^∘_t‖.

How any of these would change Claude's processing is the operator's coupling decision and is outside this operation.

## 12. Objections I can see now, each with a repair

1. **ReLU keys can die** (all-zero keys for every frame, so the map is never written). Repair: initialise the key bias so that about half of the slots are active; log the share of frames with a zero key; a leaky ReLU in the key projection is a configuration if the share exceeds 5 %.
2. **The slot basis may still collapse onto a few slots** (every key in the same two slots). Repair: log the slot-usage entropy over a session; if needed, add a small load-balancing loss on mean slot usage (a training term, not a forward-pass line).
3. **κ makes the play operator rate-dependent again** (held deviations consolidate by duration). That is intended: κ = 0 is the rate-free play operator, and ablation (b) tests whether the data want κ.
4. **The bound in §4.5 is loose.** Repair: it is a guarantee, not an estimate. Monitor ‖M − W₀‖ per session in training; `gamma_rate_bounds` gives a hard cap.
5. **The VIB code bottlenecks the read, not the map.** A KL on a matrix state has no natural prior. Repair: the read code is what the map offers each frame, so the bottleneck's gradient reaches keys, gates and τ. A stronger variant puts the noise on M k itself (the same layer moved one step earlier), as an arm.
6. **"Her own body" is still MediaPipe's coordinates for both people.** Repair: when S4's own inverse model exists, f is replaced by her motor coordinates and his features enter through that inverse. The three equations are unchanged; only f's definition changes.
7. **Live, both seats' write factors at 1 make her own sampling noise a write** (X3 B3). Repair: `self_write` < 1 is a trained configuration; the realised-act target is `self_target_mix`.

## 13. Joins and special cases

- **EB3 (the map of lived futures)** is this operation with the write target f^r_t replaced by the realised multi-horizon future and the key k^r_{t−H}. Its three lines are these three with that substitution and a ring buffer of keys. If both are trained, the comparison is the same operation with two targets.
- **EB4 (complementary pair)** can take this map as its slow part with S dropped (λ = 0), as CCEA3's J1 proposed: a store would then hold what the elastic part holds here.
- **EB5 (EA1 rebuilt)**: EA1's play bank is the vector case of (2) with one constant key and κ = 0 (CCEA1's "same hysteron").
- **Attention:** the q-read M q is linear attention over past error-writes with per-entry, size-dependent survival.
