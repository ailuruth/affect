# ED1: one map code base, implement-ready

Designer ED1, round ED, 2026-12-21. Slot: EC1 (size decides) and EC6 (certainty decides) as two settings of one code base at equal state, with EB1, Gated DeltaNet, two-rate and trace settings as flags; the shared layout (rows, bins, keys, ring) that ED2 and ED3 also use; every EC critic repair to EC1, and to EC6 where it concerns the shared code.

Nothing was trained, simulated or opened as data. Private checks in /tmp/claude-0/ED1/ are not evidence, and the text derives what each one confirms:
- chk.py: the exact two-rate step against a matrix exponential, with χ in the φ₁ form (1.2·10⁻¹⁴); the no-reflection bound with the gain divided by the key's largest entry over 20,000 random two-seat cases with pooled sparsemax keys (smallest eigenvalue 0.027); the closed-form 2 × 2 Kalman step against a brute-force posterior; the two Gated DeltaNet nestings (W ≡ 0 at τ = ∞, r_ζ = 0; S ≡ 0 at τ = 0).
- count.py: parameter counts and memory arithmetic.
- len.py: symbol counts of the lines against EC1 and EC6.

---

## The three equations

One code base, two settings. Each setting is exactly three display lines and three assignments. Line (3) is the same line in both. Seats r ∈ {∘ her, • him}; processed step t with elapsed time Δt_t.

### Setting S: size decides (EC1, repaired)

$$
\textbf{(1S) map}\qquad M_t \;=\; \underbrace{W_0+\gamma_t\odot(M_{t-1}-W_0-S_{t-1})+\alpha_t\odot S_{t-1}}_{\bar M_t}\;+\;\underbrace{\sum_{r}\operatorname{diag}\!\Big(\beta^r_t\odot m^r_t\odot\big[\,Y^r_t-(\bar M_t\odot K^r_t)\,\mathbf 1_K\big]\Big)\,\hat K^r_t}_{U_t}
$$

$$
\textbf{(2S) elastic part}\qquad S_t \;=\; \operatorname{clip}\!\big(\sigma_t\odot S_{t-1}+U_t,\;-\tau,\;\tau\big)
$$

### Setting C: certainty decides (EC6, repaired)

$$
\textbf{(1C) map}\qquad M_t \;=\; \underbrace{W_0+\frac{\rho_t\odot\Lambda_{t-1}}{\underbrace{\rho_t\odot\Lambda_{t-1}+(1-\rho_t)\odot\Lambda_0}_{\bar\Lambda_t}}\odot(M_{t-1}-W_0)}_{\bar M_t}\;+\;\bar\Lambda_t^{\odot-1}\odot\Big[\mathbf K_{t}^{\top}\Pi_{t}\big(I_2+\mathbf K_{t}\,\mathrm{diag}(\bar\Lambda_t^{\odot-1})\,\mathbf K_{t}^{\top}\Pi_{t}\big)^{-1}\big(\mathbf y_{t}-\mathbf K_{t}\bar M_t\big)\Big]_{\text{row by row}}
$$

$$
\textbf{(2C) certainty}\qquad \Lambda_t \;=\; \bar\Lambda_t\;+\;\textstyle\sum_{r}\operatorname{diag}(\pi^r_t)\,\big(K^r_t\odot K^r_t\big)
$$

### Line (3), the read, shared by both settings

$$
\textbf{(3) read}\qquad \big(\mu^r_t(\tau),\ \sigma^{2\,r}_t(\tau)\big) \;=\; \big(L\,G_\tau\,M_t k^r_t,\ (L\,G_\tau)^{\odot2}\,V_t\,(k^r_t\odot k^r_t)\big)\;\oplus\; D_\theta\Big(\mathrm{VIB}\big(\Pi[\,M_t k^r_t;\ R_t(k^r_t);\ M_t q^r_t;\ c^r_t\,]\big),\ \kappa_t,\ \varphi(\tau)\Big)
$$

- In setting S: V_t = 0 and R_t(k) = S_t k (EC1's read).
- In setting C: V_t = Λ_t^{⊙−1} and R_t(k) = V_t(k ⊙ k), the state's own variance at the key (EC6's read).
- ⊕ adds the means and adds the variances: the shared decoder D_θ gives a residual mean and a residual variance.

### The objects (the shared layout; §1 is its full specification)

- **M_t ∈ ℝ^{P×K}** is the map. Its second state Z_t ∈ ℝ^{P×K} is S_t (setting S, the elastic part; the lasting part W_t = M_t − W₀ − S_t is implied, never stored) or Λ_t (setting C, one precision per association). **Equal state:** both settings carry two P × K matrices. W₀ ∈ ℝ^{P×K} (the population map) is a trained parameter; so is Λ₀ in setting C.
- **Rows are futures.** P = 2 × 7 × 65 = **910**. Row p = (o, h, c): person o in seat order (self, then other), bin h, live channel c.
  - **Bins:** bin h is the window (e_h, e_{h+1}] after a moment, with edges e = (0, 0.1, 0.5, 1, 2, 5, 15, 60) s. Seven bins tile (0, 60 s].
  - **Channels (F = 65):** `face_bs` 52, `head_deg` 3, `voice` 9 (VOICE_COLS, including `vad_live`), and one live speech row log(1 + `stt_word_emits`), clipped at log 4.
- **Columns are K = 128 slots of lived context.** Keys and queries lie on the simplex with exact zeros: k^r_t = sparsemax(ℓ^r_t/T), q^r_t = sparsemax((q̃^r_t + G_need d_t)/T), where ℓ and q̃ are heads of the context c^r_t.
- **K^r_t ∈ Δ^{P×K} is the pooled delayed-key matrix.** Row p holds k̄^r_{h(p)}(t): the keys of the moments whose bin h(p) closed in (T_{t−1}, T_t], pooled with weights proportional to the lived time each stands for (§1.5). A row is zero when no moment closed its bin. K̂^r_t is K^r_t with each row divided by its own largest entry.
- **Y^r_t ∈ ℝ^P is what actually followed,** read from the harness's read-only `lived` handle: the presence-weighted mean of live channel c of person o (seat r's order) over each closing moment's bin window, pooled the same way. It is not a function of θ. **m^r_t ∈ [0, 1]^P** is the pooled presence share × the ring validity × the operator's write factors (`self_write` on rows holding her features, `k4_write` per group on rows holding his), 0 on a gap step.
- **Per row in setting C:** 𝐊_{t,p} = [K^∘_{t,p}; K^•_{t,p}] ∈ ℝ^{2×K}, 𝐲_{t,p} = (Y^∘_{t,p}, Y^•_{t,p}), Π_{t,p} = diag(π^∘_{t,p}, π^•_{t,p}).
- **Read (3).** G_τ ∈ ℝ^{1×7} is a fixed overlap map: g_h(τ) = |(τ/2, τ] ∩ (e_h, e_{h+1}]| / (τ/2), the share of the harness's target window at τ that bin h covers. L ∈ ℝ^{69×65} is the harness's shared linear (H1) path per person, initialised at the identity on matched channels. (L G_τ)^{⊙2} is its elementwise square, so a variance passes through it. Π applies one linear map per read (130 → 16, shared over bins). VIB and D_θ are the harness's 64-d code and decoder; κ_t its known inputs; φ(τ) its horizon embedding.

### Where-list

One linear head on c, then one named primitive each. Row-group heads have 14 outputs (person in seat order × bin) and are broadcast over the 65 channels, plus a static per-row bias.

**Shared by both settings**
- **Context:** c^r_t = MLP_θ(LN(x^r_t)), a stated MLP 479 → 576 → 512 (GELU), **deterministic** (x in §3).
- **Lived time behind a write:** ΔT_{h}(t) = Σ_{i closing bin h at t} Δt_i, with Δt_i the elapsed time moment i stood for (§1.5).
- **Singular-evening level ℓ** (the operator's `innovation_bound` row, sampled in training, §4): one number that sets the influence cap, the data clip and the evidence floor together.

**Setting S**
- **Rates, decided at t − 1 from both seats:** r_γ = softplus(a_γ^∘ + a_γ^• + b_γ) (plastic); r_λ = r_γ + softplus(a_λ^∘ + a_λ^• + b_λ) (elastic, never slower than plastic); r_ζ = softplus(a_ζ^∘ + a_ζ^• + b_ζ) (consolidation).
- **The exact two-rate step** (the closed-form exponential of the 2 × 2 block of (S, W)). With ρ = r_λ + r_ζ − r_γ ≥ r_ζ and φ₁(x) = −expm1(−x)/x:
  - γ_t = e^{−Δt r_γ}, σ_t = γ_t e^{−Δt ρ}, χ_t = γ_t · r_ζ Δt · φ₁(ρΔt), α_t = σ_t + χ_t.
  - φ₁ is evaluated by its series below x = 10⁻⁴, so ρ → 0 is safe (CCEC1 EC1-m2).
- **Write gain:** β^r_t = (1 − e^{−ΔT_h softplus(a_ρ^r)}) ⊙ softmax_r(a_π^∘, a_π^•) ⊙ min(1, ℓ/|δ^r_t|), with δ^r_t the bracket of (1S): **gain** over the lived time behind the write, **seat share** (Σ_r ≤ 1), **influence bound**. The write factors are in m. The division by the key's largest entry is K̂.
- **Threshold, static:** τ = τ_max · sig(b_τ) sig(b̄_τ)ᵀ ∈ [0, τ_max]^{P×K}.

**Setting C**
- **Forgetting toward the population, exact in Δt:** ρ_t = exp(−Δt [softplus(a^{row}_{t−1} ⊕ a^{slot}_{t−1} + b_ρ) + r_min]). a^{row} is a row-group head; a^{slot} is a slot head plus w_ε log(1 + ē_{t−1,j}), where ē_j is the key-weighted mean of the squared normalised innovation on slot j (CCEC3 EC6-m4); r_min is the sampled minimum forgetting rate (`certainty_bounds`, §8). Both seats' heads are summed.
- **Evidence per seat and row:** π^r_{t,p} = s^r_p · m^r_{t,p} · (ΔT_h/0.1 s) / ω^r_{t,p} · (ν_g + 1)/(ν_g + ε̃²) · min(1, ℓ/|ε̃|), where:
  - ω = max(ω_min(ℓ), softplus(a_ω + b_ω)) is the learned observation noise; its floor ω_min = ℓ⁻² sits on the `innovation_bound` row (CCEC3 EC6-m1);
  - ε̃^r_{t,p} = δ^r_{t,p}/√(k̄ᵀΣ̄_pk̄ + ω) is the normalised innovation of that seat alone;
  - (ν_g + 1)/(ν_g + ε̃²) is the Student-t evidence weight, ν_g = softplus(b_ν) learned per row group (CCEC1 EC6-S1). A moment that contradicts an association adds little certainty; one that confirms it adds full certainty.

**Standard primitives used by name:** matrix products; sparsemax (Martins and Astudillo 2016); softmax over the two seats; softplus; exp, expm1 and φ₁; elementwise clip, min and max; a closed-form 2 × 2 solve per row; LayerNorm; one stated MLP; the fixed overlap map G_τ; VIB (the harness's); a ring buffer, used as attention uses its KV cache. Nothing else.

### Honest count, and longer or shorter than EC1 (and EC6)

- **Three display lines, three assignments in each setting:** (M, S, read) and (M, Λ, read). M̄, U and Λ̄ are underbraced sub-expressions written in place; Λ̄ is reused in (2C) as U is in (2S). EC6's comma clauses are gone (CCEC2, CCEC3). γ, σ, χ, α and ρ are projections of rates, in Mamba's Ā place. The 2 × 2 solve is one Kalman step, not a second equation.
- **Setting S against EC1** (symbol counts of the plain forms, len.py):
  - (1S): **the same** (44 against 43): the outer key carries a hat.
  - (2S): **identical** (17).
  - (3): **longer** (61 against 51). The growth is the state-spread term (L G_τ)^{⊙2} V_t(k ⊙ k). It is zero in setting S, and it is what lets one read line serve both settings.
  - **State lines the same length; all three about 10 % longer.**
- **Setting C against EC6:**
  - (1C): **the same symbols** (72 against 72), with the comma clauses underbraced;
  - (2C): **identical**;
  - (3): **longer** (61 against 20), because the shared harness head (H1 path, VIB, decoder) is written out. EC6 wrote "+ v" for it. This is the same growth EC1 showed against EB3.
- **The where-list.** Setting S gains K̂ and ΔT; it loses nothing and adds no item. Setting C loses EC6's read-noise head v (the decoder's residual variance takes its place); it gains the Student-t weight, the Huber cap, ΔT, r_min and the per-slot surprise in the slot head.

### Identities behind the lines

- **Plastic part (S).** W_t = γ_t W_{t−1} + χ_t S_{t−1} + shrink(σ_t S_{t−1} + U_t, τ) (EC1's identity, unchanged).
- **The elastic part never outlasts the plastic part.** σ + χ − γ = −γ(1 − e^{−Δtρ}) softplus(·)/ρ ≤ 0 at every Δt.
- **No reflection (S).** Per row, the error path's Jacobian is I − Σ_r β^r k̂^r k^{r⊤}. On the simplex ‖k‖₂² ≤ ‖k‖∞‖k‖₁ = ‖k‖∞, so k̂kᵀ = kkᵀ/‖k‖∞ is symmetric with norm ≤ 1, and Σ_r β^r ≤ 1. Every eigenvalue is in [0, 1] (CCEC1's derivation; pooled keys are points of the simplex, so it holds for them).
- **The posterior (C).** (1C) is the exact posterior mean of both seats' pooled observations under a diagonal prior, and (2C) the diagonal of the exact posterior precision: assumed-density filtering with the mean-field projection (CCEC1). det(I + 𝐊Σ̄𝐊ᵀΠ) ≥ 1 for π ≥ 0, so π = 0 is safe. With π dependent on ε̃ the step along the key is still a contraction by a factor in [0, 1): a down-weighted moment moves less, never past its target.
- **A gap is one step, exactly, in both settings.** On a gap step m = 0, so U = 0 and π = 0. (S): clip(σS) = σS because S is already within the static τ and σ ≤ 1, and the 2 × 2 exponential composes, so any split of a gap into substeps at held rates gives the same state. (C): stabilised forgetting composes (ρ₁ρ₂). **Rates are held over a gap** (decided at the frame before it, or static in the arm `gap_rates = static`).
- **Nestings, exact by flags:**
  - GDN-λ: setting S with τ = ∞, r_ζ = 0 (W ≡ 0, decay σ);
  - GDN-γ: setting S with τ = 0 (S ≡ 0, decay γ);
  - GDN-κ: setting C with Λ ≡ Λ₀ (line (2C) off; M̄ = W₀ + ρ(M − W₀); the gain is the jointly solved two-seat normalised LMS);
  - the EB1 arm: either setting with one bin (bin 0) and the self rows only.
  - All three GDN arms are Gated DeltaNet **on targets Y − W₀k, with delayed per-row keys and feature values**, not EB6's general GDN baseline (CCEC1's precision).

---

## In words

- She keeps one map from "the lived context now" to "what each of us does in each of seven windows of the next minute". It is written late: each window, once it has been lived, corrects the map along the key of the moment whose future it was.
- Read with the present key, the map is already a forecast of both people. In the certainty setting it also gives the spread of that forecast.
- Two answers to what lasts, in the same memory:
  - **size:** each correction is split entry by entry; what stays within a learned threshold fades in seconds, the excess lasts hours, and an exact two-rate step moves a learned share between them over any elapsed time;
  - **certainty:** every association carries its precision; a confirmed association takes little from one surprise and keeps its content longer, while an uncertain one takes most of it; contradicting moments add little certainty.
- The time answer (Gated DeltaNet) is where both settings meet.
- Both seats write the one map and read it in their own seat order, so what she learns about him enters the map she acts from. Nothing names a slot, a future that matters or a lifetime.

---

## 1. The shared layout (rows, bins, keys, ring), for ED1–ED3

This section is the specification that ED2 (certainty) and ED3 (store and map) use unchanged. A design may add to it (§1.8); it may not change the names, shapes or rules below without saying so.

### 1.1 Rows

- **P = 910 rows,** index order **[o, h, c]**: o ∈ {self, other} in the reading seat's order (2), h bin (7), c channel (65). Tensors are stored as [..., 2, 7, 65, K].
- **Channels, in order:** `face_bs` 0–51; `head_deg` 52–54; `voice` 55–63 in VOICE_COLS order (f0_st, voiced_share, energy_db, vad_live, BU, r, q, BRE, a_on); the live speech row 64, log(1 + min(`stt_word_emits`, 3)).
- **Channel groups** (for `k4_write` and the reports): face (52), head (3), voice (9), words (1).
- **Row groups:** (o, h), 14 in all. Rate and noise heads have 14 outputs.
- **Out of the rows, kept elsewhere:** `head_xyz` depends on the camera rig (per-vendor normalisation, seamless-spec M1). It stays in E_in and in the loss. The arm `row_channels = 68` puts it back (EC1's rows).
- **Standardisation:** train-split statistics over present frames only; NaN set to 0 after the presence bits are taken (loader facts F4, F6). The cache stores values **unclipped**. The clip is applied at load, per stream, at the sampled level (§4.3).

### 1.2 Bins

- **Edges e = (0, 0.1, 0.5, 1, 2, 5, 15, 60) s**, bins (e_h, e_{h+1}], h = 0…6. They are EB3's bins and EC2's and EC6's (CCEC2 F8). They reach the harness's 60-s lookahead (H4).
- **Bin 0 is exactly the next 100-ms frame**, at every decimation. A moment's bin 0 is the frame after it, not the whole next step.
- **Against the loss's targets.** The harness scores the late-half window (τ/2, τ]. G_τ maps bins onto it by overlap. It is exact at τ ∈ {0.1, 1, 2} s, where the window is one bin, and otherwise assumes a flat mean within a bin. The decoder absorbs the rest. L_pred is also reported at the seven bin windows exactly, where the H1 path is exact (CCEC1 EC1-m4).

### 1.3 Slots and keys

- **K = 128 slots.** Keys and queries: sparsemax(logits/T), T one learned scalar, initialised so that about 8 slots are in a key's support.
- **What is stored is the key logit** ℓ ∈ ℝ^{128} per seat, never the key. Delayed keys are re-normalised at the current T when they are used. That makes them consistent under a weight change (X3 A7) and keeps the stored logits attached to the encoder within a chunk.
- **Arms of the key map** (`key_map`): sparsemax (default) | top-k (K = 1,024, k_a = 8; this changes the state size, so gate scale only) | softmax | ReLU-L2.

### 1.4 The ring (sized in seconds)

- **One record per processed step and stream.** Fields:

  | Field | Shape, type | Content |
  |---|---|---|
  | `logit` | [2, 128] fp16 | both seats' key logits ℓ^∘, ℓ^• |
  | `T` | float64 | stream clock in seconds at the moment (float64 keeps 0.1-s resolution over years of live time) |
  | `dt` | fp16 | Δt_i, the elapsed time the moment stands for (its own step) |
  | `fidx` | int64 | the moment's frame index for the `lived` handle (training: global frame index; live: index into the live feature ring) |
  | `iid` | int32 | interaction index within the stream |
  | `valid` | bool | 0 after a gap or a reset |

- **Per-bin write pointers** `ptr` [7] int16 (the oldest valid record whose bin h is not yet written) and a head `head` int16.
- **Capacity in seconds:** N_ring = ⌈(e_7 + Δt_max + backlog margin)/Δt_min⌉. At the default live tick of 100 ms this is 640 records (64 s). If the engine ever steps at 33 ms it is 1,920. The ring is sized from `ring_seconds = 64` and the tick (CCEC2 EC1-S2), and a record is never overwritten while any of its pointers still points at it (asserted).
- **At a gap step and at a reset:** every record is marked invalid and every pointer jumps to the head. No moment of one interaction writes a bin with frames of another.
- **Gradient:** the logits are pushed attached and stay attached within a training chunk. They are detached at chunk ends (CCEB1 EB3-S2).

### 1.5 The closing rule (zero, one, two or more moments in one step)

- **Which moments close bin h at step t:** the valid records i with T_i + e_{h+1} ∈ (T_{t−1}, T_t], taken in time order from `ptr[h]`, at most C_max = 4 per step and bin. Under regular decimation exactly one closes. After a jitter drop two can close; at a decimation change from 1 to 3 three close per step for the next minute; after a run of short steps none closes on some steps.
- **Zero:** no write to that bin's rows at this step (m = 0 there).
- **One or more: they are pooled** into one write per seat and bin, weighted by the lived time each stands for, w_i = Δt_i / Σ_{i′} Δt_{i′}:
  - key k̄^r_h = Σ_i w_i sparsemax(ℓ^r_i/T), still a point of the simplex, so both no-reflection bounds hold;
  - per row, target Ȳ_p = Σ_i w_i m_{i,p} Y_{i,p} / Σ_i w_i m_{i,p}, presence m̄_p = Σ_i w_i m_{i,p};
  - lived time ΔT_h = Σ_i Δt_i. The gain (S) and the evidence (C) scale with it, so the write stands for the time it covers.
- **Why pooling.** It is what a slower tick would have written (the harness's `drop_mode = aggregate` logic), it is exact for one closing moment, and the innovation is exactly the weighted mean of the individual innovations, because Ȳ − M̄k̄ = Σ w_i(Y_i − M̄k_i) when presence is equal. Only the outer key of the write is pooled. It costs no extra contraction, whatever the number of closing moments. It needs no seat-share or late-share split, because one write per seat and bin is all there is.
- **More than C_max** (only after a decimation change combined with a jitter drop): the remaining records stay behind `ptr[h]` and are written at the next steps against their exact windows. The backlog is bounded (at most 2 records at the shapes above), and the capacity margin covers it.
- **Arm `closing = split`:** each closing moment writes with its own key and the share w_i of the gain (setting S only, because in setting C separate observations need a joint solve of up to 8 × 8). It measures what pooling costs.
- **EB1 arm:** bin 0 of the moment one step back always closes alone, so pooling never acts there.

### 1.6 The `lived` handle

- **Signature:** `lived(fidx[..., n], w[..., n], clip) → (Y [.., 2(seat), 2(o), 7, 65], m [same])`. These are seat-ordered, pooled bin means and presence shares, read only.
- **Training:** prefix sums over `tgt_buf` (EB6 §3.4), with the window (f + e_h/0.1, f + e_{h+1}/0.1] in frames, cut at the moment's interaction end (presence 0 beyond it), and clipped at the stream's sampled clip level (§4.3).
- **Live:** trailing sums over a 64-s ring of both people's live channel frames (640 × 2 × 65 fp16).
- **Her rows' live target is the `need_acts_stored` (ϑ_N) row:** her need-free act, her realised act, or a mix. On Seamless both people are observed humans, so this is the observed stream. The handle takes the source as an argument; nothing is chosen.
- It is covered by the harness's leak test (H3): permuting frames after T_t changes no Y used at t.

### 1.7 The H1 path

`mu_lin[τ] = L (Σ_h g_h(τ) (M k)_{o,h,:})` per person o, and `var_lin[τ] = (L⊙L)(Σ_h g_h(τ)² (V(k⊙k))_{o,h,:})` (setting C only). The harness adds the decoder's residual mean and variance. It is reported with and without the path (H1).

### 1.8 What ED2 and ED3 may add, and what they must keep

- **Keep:** P, the row order, the bins, F and its order, K, sparsemax keys from stored logits, the ring record, its sizing in seconds, gap invalidation, the closing rule (or its `split` arm), the `lived` signature, G_τ and the H1 path.
- **May add:** ring fields (ED3: a pointer into the recorded stream, birth surprise, a partner tag, standing inputs) and a longer ring (N_ring up to the whole stream); the closing pointers keep running over its last 64 s. ED3's late writes are the pooled closing writes of §1.5; replayed writes are extra observations of its own.

---

## 2. Code-base structure (modules, flags, tensors)

### 2.1 Modules

```
mapfamily/
  layout.py        Layout: edges, channels and groups, P, row groups, rowexp (14 -> rows), G_tau, seat order
  ring.py          KeyRing: push, invalidate, closing(T_now, c_max) -> (idx [B,7,4], w [B,7,4], dT [B,7]); pointers; capacity assert
  lived.py         Lived: training (prefix sums on tgt_buf) and live (trailing sums) back ends; pooled (Y, m); clip
  keys.py          sparsemax, top-k, softmax, relu_l2; temperature
  context.py       build_x, LN + MLP (479 -> 576 -> 512), heads per setting, summaries for x
  second/size.py   YieldState: exact 2x2 step (phi1), write with K_hat, clip; rates from heads
  second/cert.py   CertaintyState: stabilised forgetting, evidence (Student-t, Huber, floor), closed-form 2x2 Kalman step
  second/none.py   the GDN arms (no second state), for both gain forms
  core.py          MapCore(Entrant): step(); chunk forward with checkpointing every 25 steps; reads; H1 outputs; logs()
  config.py        Flags (arms; fixed per run) and OperatorRows (configurations; sampled per stream in training, input to c)
  recipe.py        sampling of rows and gaps, curriculum, optimiser, gate checks, run plan
  tests/           unit tests (code tests, not experiments): exact nestings; eigenvalue bound; 2x2 step against a solve;
                   gap = substeps; closing rule under jitter and decimation changes; ring capacity; lived leak test
```

`MapCore` implements EB6 §5.5's interface: `init_state(B)`, `forward(e, x, mbits, kappa, dt, reset, S) → (r, S)`, `extra_loss()`, `logs()`. It also returns `(mu_lin, var_lin)` to the harness's H1 hook.

### 2.2 Flags (arms; one value per run, chosen by the comparison, never by the operator)

| Flag | Values (default first) | What it selects |
|---|---|---|
| `second` | `size` \| `cert` \| `none` | the second state: S, Λ, or none (GDN arms) |
| `gain` (with `none`) | `zoh_khat` \| `kalman` | GDN-λ/γ (size's gain) or GDN-κ (certainty's gain, Λ ≡ Λ₀) |
| `reach` | 7 \| 1 | bins; 1 with `rows = self` is the EB1 arm |
| `rows` | `both` \| `self` | person rows read and written |
| `row_channels` | 65 \| 68 | 68 adds `head_xyz` (EC1's rows) |
| `tau` | static \| `inf` \| `zero` \| `context` | static τ; τ = ∞ (two-rate when r_ζ is learned, GDN-λ when r_ζ = 0); τ = 0 (GDN-γ); EB3's context τ |
| `r_zeta` | learned \| 0 | consolidation |
| `beta_norm` | `khat` \| `plain` | the gain divided by the key's largest entry, or EC1's plain β (CCEC1 EC1-S1 arm) |
| `key_map` | sparsemax \| topk \| softmax \| relu_l2 | §1.3 |
| `delay_source` | ring \| trace | the trace arm: ē^h_t = e^{−Δt/e_{h+1}} ē^h_{t−1} + (1 − e^{−Δt/e_{h+1}}) k_t, target the present frame; no ring |
| `closing` | pool \| split | §1.5 |
| `gap_rates` | last \| static | rates over a gap from the last frame's heads, or from the static biases alone (CCEC3 EC1-m2) |
| `student_t` | learned ν \| ∞ | setting C; ∞ is EC6's form |
| `cov_form` | meanfield \| moment | setting C; moment-matching projection (CCEC1 EC6-m1; ED2's) |
| `forget_form` | stabilised \| kdn_drift | setting C; KDN-type process noise (CCEC1 EC6-m3) |
| `cert_scope` | per association \| per slot | setting C; one precision per slot (KDN-diagonal) |
| `maps` | one \| two | one map for both seats, or one per seat (CCEC1 EC1-m3; run in the main comparison under its trigger, §5) |
| `context_clock` | off \| on | a stated diagonal linear recurrence inside c (EB3 m3) |
| `alpha_s` | 0 \| 1 | setting C: the state read's own likelihood as an extra term (EC6's); 0 by default, because the state spread already enters L_pred through H1 |
| `his_seat_loss` | on \| off | his seat's L_pred as a logged extra term (EC1's); off in the harness v3 report |

### 2.3 Operator rows (configurations; trained across their range where possible, given to c)

These are listed in §8 with their training ranges. In code they are one `OperatorRows` object per stream, `u ∈ ℝ^8` as an input: s^∘, s^• for four groups, the `k4_words_input` bit, 1/ℓ, and the r_min code. None has a value chosen here.

### 2.4 Tensors

**State per stream (carried across steps, chunks, interactions and, live, days)**

| Tensor | Shape | Type | Numbers |
|---|---|---|---|
| M | [2, 7, 65, 128] | fp32 | 116,480 |
| Z (S or Λ) | [2, 7, 65, 128] | fp32 | 116,480 |
| ring logits | [640, 2, 128] | fp16 | 163,840 |
| ring T, dt, fidx, iid, valid | [640] each | f64, f16, i64, i32, bool | 640 × 5 |
| ptr, head | [7], [] | int16 | 8 |
| k_{t−1}, q_{t−1} | [2, 128] each | fp32 | 512 |
| rates for the next step | S: [3, 2, 7, 65]; C: [2, 7, 65] + [128] | fp32 | 2,730 or 1,038 |
| live only: feature ring for `lived` | [640, 2, 65] | fp16 | 83,200 |

About 0.48 M numbers, **≈ 1.4 MB per stream** live, including the feature ring. That is the same whatever the length of the life lived.

**Per step (B streams; both seats in one pass)**

| Tensor | Shape |
|---|---|
| e (harness E_in) | [B, 2, 128] |
| κ continuous part | [B, 6] |
| u (operator rows) | [B, 8] |
| dt, gap, reset | [B] |
| closing idx, w, ΔT | [B, 7, 4], [B, 7, 4], [B, 7] |
| pooled delayed keys K | [B, 7, 2, 128] (seat-major per bin; the per-row key matrix is never formed) |
| Y, m | [B, 2, 2, 7, 65] (seat, person in that seat's order, bin, channel) |
| innovation δ | [B, 2, 2, 7, 65] |
| x, c | [B, 2, 479], [B, 2, 512] |
| read vector r | [B, 2, 848] (3 × 7 × 16 + 512) → harness W_z |
| mu_lin, var_lin | [B, 2, 2, 7, 69] before G_τ (the harness applies G_τ per horizon) |

### 2.5 Forward pass (30 lines, both settings)

```python
# B streams; seats s=0 her, 1 him; rows (o,h,c): o person in seat order 2, bin h 7, channel c 65; K=128 slots
def map_step(e, kap, u, dt, gap, st, W, cfg):     # e:[B,2,128] E_in; kap:[B,6]; u:[B,8] operator rows; dt,gap:[B]
    M, Z, R, kp, rt = st                                                # M,Z:[B,2,7,65,K]; R ring; kp:[B,2,K]; rt rates
    Tg = cfg.absence_clock(dt, gap, u)[:, None, None, None]             # Δt the decays see (own.time on gap steps)
    if W.second == 'size':                                              # exact 2x2 step of (S, W), χ in φ1 form
        g = exp(-Tg*rt.g); sg = g*exp(-Tg*rt.rho); chi = g*rt.z*Tg*phi1(Tg*rt.rho)
        Mb = W.W0 + g[..., None]*(M - W.W0 - Z) + (sg + chi)[..., None]*Z; Zb = sg[..., None]*Z
    else:                                                               # stabilised forgetting toward (W0, Λ0)
        rho = exp(-Tg[..., None]*(rt.row[..., None] + rt.slot[:, None, None, None] + cfg.r_min(u)))
        Zb = rho*Z + (1 - rho)*W.L0; Mb = W.W0 + rho*Z/Zb*(M - W.W0)
    idx, w, dT = R.closing(R.now + dt, cfg.c_max)                       # [B,7,4] records, Δt-shares, [B,7] lived time
    Kd = einsum('bhi,bhisj->bhsj', w, sparsemax(R.logit[idx] / W.T))    # pooled delayed keys [B,7,2,K]
    Y, m = lived(R.fidx[idx], w, cfg.clip(u))                           # [B,2,2,7,65] pooled futures and presence
    inn = Y - einsum('bohcj,bhsj->bsohc', Mb, Kd)                       # lived-future innovation, per seat
    pr = W.Pm(LN(einsum('bohcj,bsj->bsohc', Mb, kp).flatten(2)))        # [B,2,64] prior read at the last key
    x = cat(e, e.flip(1), W.inn0(inn, Zb, Kd), pr, W.summ(Zb, kp), bc(kap, u, W.role), -1)   # [B,2,479]
    hd = W.H(W.mlp(LN(x)))                                              # deterministic c and its heads
    m = m * cfg.write_factors(u) * R.valid_any(idx) * (1 - gap)[:, None, None, None, None]
    if W.second == 'size':                                              # gain x seat share x influence bound; K_hat
        beta = (1 - exp(-dT[:, None, None, :, None]*softplus(W.rowexp(hd.rho)))) * softmax(W.rowexp(hd.pi), 1) * clamp(cfg.ell(u)/inn.abs().clamp_min(1e-6), max=1.0)
        U = einsum('bsohc,bhsj->bohcj', beta*m*inn, Kd / Kd.amax(-1, keepdim=True))
        M_new = Mb + U; Z_new = clamp(Zb + U, -W.tau, W.tau)                              # eq (1S), (2S)
    else:
        pi = evidence(m, dT, hd, inn, Zb, Kd, cfg, u, W)                # s·m·(ΔT/0.1)/ω · Student-t · Huber
        M_new, Z_new = kalman2(Mb, Zb, Kd, inn, pi)                     # eq (1C), (2C), closed form per row
    k, q = sparsemax(hd.l/W.T), sparsemax((hd.q + cfg.need(u) @ W.Gn.T)/W.T)               # [B,2,K]
    rk, rq = (einsum('bohcj,bsj->bsohc', M_new, v) for v in (k, q))
    rz = einsum('bohcj,bsj->bsohc', Z_new, k) if W.second == 'size' else einsum('bohcj,bsj->bsohc', 1/Z_new, k*k)
    r = cat(W.Pi[0](rk), W.Pi[1](rz), W.Pi[2](rq), hd.c, -1)            # [B,2,848] -> harness W_z, VIB, D
    R.push(hd.l, dt, gap)                                               # attached in the chunk; invalidates on gap
    return (r, W.L(rk), 0 if W.second == 'size' else W.L2(rz)), (M_new, Z_new, R, k, W.rates(hd, gap))
```

**The two helpers** (each one item of the where-list, written out so the code is complete):

```python
def evidence(m, dT, hd, inn, Lb, Kd, cfg, u, W):                        # π per seat and row, setting C
    om = (softplus(W.rowexp(hd.om) + W.b_om)).clamp_min(cfg.om_min(u))   # ω_min on the innovation_bound row
    v = einsum('bohcj,bhsj->bsohc', 1/Lb, Kd*Kd) + om                   # this seat's prior innovation variance
    e2 = inn**2 / v; nu = W.rowexp(softplus(W.b_nu))                    # ε̃², ν per row group
    return cfg.s(u) * m * (dT/0.1)[:, None, None, :, None] / om * (nu + 1)/(nu + e2) * clamp(cfg.ell(u)/e2.sqrt(), max=1)

def kalman2(Mb, Lb, Kd, inn, pi):                                       # exact 2x2 step per row (EC6), det >= 1
    Sb = 1/Lb; a = einsum('bohcj,bhsj,bhtj->bstohc', Sb, Kd, Kd)        # K diag(Σ̄) K^T, [B,2,2,2,7,65]
    A00, A01, A10, A11 = 1 + a[:,0,0]*pi[:,0], a[:,0,1]*pi[:,1], a[:,1,0]*pi[:,0], 1 + a[:,1,1]*pi[:,1]
    det = A00*A11 - A01*A10; z0 = (A11*inn[:,0] - A01*inn[:,1])/det; z1 = (A00*inn[:,1] - A10*inn[:,0])/det
    M = Mb + Sb*(einsum('bohc,bhj->bohcj', pi[:,0]*z0, Kd[:,:,0]) + einsum('bohc,bhj->bohcj', pi[:,1]*z1, Kd[:,:,1]))
    L = Lb + einsum('bohc,bhj->bohcj', pi[:,0], Kd[:,:,0]**2) + einsum('bohc,bhj->bohcj', pi[:,1], Kd[:,:,1]**2)
    return M, L
```

Notes on the pass:
- `W.inn0` gives the bin-0 innovation of both people (2 × 65): raw in setting S, normalised (ε̃) in setting C.
- `W.summ` gives 14 row-group summaries at the last key: log mean |S k| (S) or log mean state variance (C).
- `bc` broadcasts κ, u and the role bit to both seats.
- `W.rates(hd, gap)` returns the next step's rates from both seats' heads, summed. Under `gap_rates = static` the rates applied on a gap step come from the biases alone.
- In setting C, `W.rates` also adds w_ε log(1 + ē) to the slot head, with ē computed from `inn`, `Kd` and the variances already formed.
- The GDN arms run the same pass with Z unused (`second = none`): `size` gain with decay σ or γ, or `kalman2` with Lb ≡ Λ₀ and no line (2C).

### 2.6 Initial state and initialisation

- **Initial state** (and at a reset): M = W₀; S = 0 or Λ = Λ₀; an empty ring; k_{t−1} = 0; rates from the biases. A new partner starts at the population's map and certainty, so there is no jump at birth (X3 B13 kin).
- **Setting S** (EC1's): r_γ ≈ 1/1 h; r_λ − r_γ ≈ 1/max(2 s, e_{h+1}) per bin; r_ζ ≈ 1/10 min; gain rate ≈ 1/max(1 s, e_{h+1}) per row group. τ is set by a pre-run of 1,000 steps on 64 sessions with τ = ∞ (about a GPU-minute), at the 70th percentile of |σS + U| per row and slot, with τ_max = 1 SD.
- **Setting C** (CCEC2 EC6-S1's repair):
  - slot forgetting rates log-spaced over [1/60 s, 1/1 s], so lifetimes start short and training lengthens them;
  - Λ₀ = 1 in standardised units; ω ≈ 1; ν_g = 5; w_ε = 0.
- **Shared:** T so that about 8 of 128 slots are in a key's support; W₀ at the population's mean future per bin (≈ 0 after standardisation) plus small noise per column; L at the identity on matched channels, 0 elsewhere.

---

## 3. Shapes, parameters, state, cost

### Context input x^r_t (479, in seat order)

- e^r_t, e^{r̄}_t: the harness's shared per-person embeddings (2 × 128; they already carry the face, voice, Mimi codes, live word emissions and live text);
- the bin-0 innovation of both people (2 × 65): raw (S) or normalised (C). It is the next-frame surprise the pass already has (X2 I28's act residual);
- the prior read P_m(LN(M̄_t k^r_{t−1})) (910 → 64);
- 14 row-group summaries of the second state at the last key;
- the continuous κ (6): `vad_live` of both, face presence of both, the gap flag, log Δt. The coded live one-hots are **not** read by the core (CCEB3 G4);
- the operator rows u (8) and the role bit (1).

**Never input:** offline `speech`, `word_onsets`, released VAD, `who`, `floor`, `silence_kind`, `bc_a`, `bc_b`. They are loss targets or evaluation covariates only.

### Parameters (P = 910, K = 128, C = 512; count.py)

| Parameter | Shape | S | C |
|---|---|---|---|
| W₀, the population map | 910 × 128 | 116,480 | 116,480 |
| S: rate biases b_γ, b_λ, b_ζ; threshold factors b_τ, b̄_τ | 3 × 910; 910 + 128 | 3,768 | — |
| C: log Λ₀ (row ⊕ slot); b_ρ, b_ω per row; ν per row group | 910 + 128; 2 × 910; 14 | — | 2,872 |
| LN on x, MLP_θ 479 → 576 → 512 | | 572,862 | 572,862 |
| heads H: ℓ 128, q̃ 128; S: a_ρ, a_π, a_γ, a_λ, a_ζ (5 × 14); C: a^{slot} 128, a^{row} 14, a_ω 14 | | 167,238 | 211,356 |
| P_m with its LayerNorm (910 → 64) | | 60,124 | 60,124 |
| Π (three reads, 130 → 16 each, shared over bins) | | 6,288 | 6,288 |
| L (H1 path, 65 → 69, shared over persons, bins and seats) | | 4,554 | 4,554 |
| T, w_ε | | 1 | 2 |
| G_need (configuration; zero and frozen on Seamless) | n_d × 128 | 0 | 0 |
| **Core total** | | **≈ 0.93 M** | **≈ 0.97 M** |

Both are within EB6's 1.0 M ± 10 % core budget. Shared and not counted (harness): E_in, Mimi and text tables, W_z (848 → 128), D_θ, the contrast.

### Cost per step (both seats), PK = 116,480

- **Setting S:**
  - exact step and M̄: 4 PK;
  - pooled delayed forecasts: 2 PK, contracted per bin block ([B, 2, 7, 65, K] against [B, 7, 2, K]);
  - write: 2 PK; clip: 2 PK;
  - reads M k, S k, M q: 6 PK; prior read: 2 PK.
  - Map **≈ 18 PK ≈ 2.1 M** multiply-adds.
- **Setting C:**
  - forgetting: 4 PK; delayed forecasts and the 2 × 2 terms (three weighted dot products per row): 8 PK;
  - write and certainty: 6 PK; evidence variances: 2 PK;
  - reads: 6 PK (the variance read uses k ⊙ k); prior read: 2 PK.
  - Map **≈ 28 PK ≈ 3.3 M** multiply-adds.
- **Shared:** encoder 2 × 0.57 M; heads 2 × 0.17–0.21 M; P_m 2 × 0.06 M; sparsemax over 128 for 2 seats × (7 bins × up to 4 records + key + query), about 60 sorts of 128, negligible.
- **Total ≈ 3.6 M (S) and 4.8 M (C) multiply-adds per step.** At 10 Hz on the Mac that is under 0.1 GFLOP/s.

---

## 4. Training data and objective (harness v2 and v3)

### 4.1 Data

- Seamless Interaction, `official_split = train`, both people of every interaction, at 100 ms, through EB6's session cache and stream iterator. Selection on `eval_disjoint` dev; test on `eval_disjoint` test and the person-disjoint `v3_split` test.
- "Similar" corpora count only if extracted by the same pipeline (training/data/), so that every live channel is identical. This file names none.

### 4.2 Streams (identical for every arm and every baseline it is paired with, H5)

- A stream is one session, its interactions in a fresh random order each epoch. One person is drawn as "her" per stream per epoch, and both seats run in one pass.
- **Gap step between interactions (harness v3, one law for every entrant):** presence 0, inputs 0, m = 0 on every row, the gap flag 1. δt_gap = 0 with probability 0.1, otherwise log-uniform on [10 s, 1 day]. Carry gain is reported per gap decade.
- **Ring and lived futures at a gap:** every ring record is invalidated, and Y is cut at interaction ends by `lived`.
- **Frame-rate dropout (EB6 §4):** decimation k ∈ {1, 2, 3} per chunk, a 2 % jitter drop, `drop_mode = aggregate`. **The closing rule of §1.5 defines what happens when zero, one, two or more moments close a bin in one step.** Bins are in seconds, and targets do not change with the rate.
- Each stream's first chunk starts at a random offset, so gaps fall at random positions within chunks.

### 4.3 Operator rows sampled per stream and given to c (§8)

- **`innovation_bound` (the singular evening), one level ℓ ∈ {∞, 8, 4, 2}** with probabilities (0.4, 0.2, 0.2, 0.2). Every cap, clip and floor on one moment's evidence sits on this row and is drawn together:
  - the influence cap: c_δ = ℓ SD (S: on the raw standardised innovation; C: on the normalised innovation ε̃);
  - **the data clip** on standardised inputs (before E_in), on write targets Y and on the loss targets: ±2ℓ SD, so it is ∞ at ℓ = ∞;
  - ω_min = ℓ⁻² (setting C; 10⁻⁶ at ℓ = ∞, a numerical floor only).
  - At every level, frames flagged by the data QC enter as presence 0. The clipped share per channel is logged. 1/ℓ is an input to c. Every entrant in the harness gets the same draw and the same 1/ℓ in κ (harness v3: the cache stores unclipped values; CCEC3 G1).
  - There is **no other fixed cap** on one moment's evidence: the gain is ≤ 1 by construction, τ is a width on the elastic content (not on evidence), and `gamma_rate_bounds` acts live only.
- `self_write` s^∘ ∈ {0, ½, 1}; `k4_write` s^• ∈ {0, ½, 1} per group (face, head, voice, words); all ones with p = 0.5.
- `k4_words_input` ∈ {on, off}, off with p = 0.25: his live words (emissions and live text) are masked from his E_in, so that K4's word clause can be read either way (§8).
- Setting C: r_min ∈ {0, 1/1 h, 1/10 min} (`certainty_bounds`; CCEC2 EC6-S1).

### 4.4 Objective

$$
\mathcal L=\mathcal L_{\rm pred}(\circ)\;+\;\lambda_\bullet\,\mathcal L_{\rm pred}(\bullet)\;+\;\beta\sum_{t}\sum_{d=1}^{64}\max\!\big(\lambda_{\rm fb},\mathrm{KL}_d\big)\;-\;\alpha\sum_t\log\frac{e^{s(\mu_t,\psi^+_t)}}{\sum_{\psi\in\{\psi^+_t\}\cup\mathcal N_t}e^{s(\mu_t,\psi)}}
$$

- **L_pred(r)** is EB6's formula 1: the masked likelihood of both people's 69 channels (Gaussian on face, head and voice; Bernoulli on offline speech and onsets) and the words group, at horizons τ log-uniform on [0.1, 30] s, late-half targets from prefix sums, masked at interaction ends and gaps. The Gaussian mean is μ_lin + μ_D, and the variance is σ²_lin + σ²_D, from line (3). **In setting C the state's own spread is therefore scored by the common likelihood itself:** calibrating the forecast calibrates the write gain, with no extra term.
- **λ_• = 1** (his seat's read, κ seat-swapped; EC1's extra term, logged). **α_s = 0** by default (EC6's state-read likelihood is an arm).
- **Harness v3 (F2):** each setting is also run once with every extra term off (λ_• = 0, α_s = 0) and reported against the GRU.
- β is chosen on the GRU only (EB6 §6.4). There is no own KL, and the VIB sample sits on the read path only. c, the keys, the gates and the ring are deterministic. The contrast is EB6's, on the real run only.
- **The write is not a loss.** The map is regressed online by line (1). The loss trains everything that shapes that regression (W₀, Λ₀, the encoder, keys and temperature, rates, gain, τ, ω, ν, L, Π) by backpropagation through time.

### 4.5 Why this objective makes her state carry what brief.md's Principles ask

- **Expectation as the state.** Through the H1 path the forecast at a bin window is exactly L(M_t k)_h. The loss is lowest when slots group moments whose futures agree for both people up to a minute.
- **Persistence across turns and conversations (Goal).** W₀ and Λ₀ are shared by everyone. Only M − W₀ and S, or Λ − Λ₀, can carry this pair. Bins at 2–60 s on later interactions are lower if what was written earlier survives the gap. That is the gradient that trains the rates, τ, ω and ν.
- **Others through her own body (Principle 3).** His seat reads the same map in the same body coordinates, and his lived futures write rows she forecasts and acts from. Mirroring can emerge and is not prevented (D171). How much the seats share slots is learned (the role bit lets keys separate) and measured (the seat-overlap read, §11).
- **Contingency.** The bin-0 innovation of both people enters c, so a forecast can depend on what she did that the map did not expect. The contrast pays only for the part of the read that depends on his real future.
- **What living rewrites is named.** Her seat's forecast decomposes exactly into population, lived and momentary parts: (W₀ + W + S)k in setting S, and in setting C a population mean and certainty against lived mean and certainty.
- **Homeostasis (Principle 6).** Every term is a proper score of a forecast or a discrimination of his real future. Nothing about him is maximised.
- **One objective (Principle 10).** One likelihood of both people's futures, one bottleneck, one contrast on the real run. No term is about a named situation; there is no label and no reward.

### 4.6 How slow rates get gradient under 60-s truncation (harness v3)

- **Within a chunk without a gap,** an hour-scale rate r enters every step through e^{−Δt r}. Its gradient is ∂L/∂r = −Σ_t Δt (∂L/∂state_t) · (content carried in). This is the first-order answer to "would a little less decay over this minute have helped?", applied to content carried in from earlier chunks (detached, but present). It is non-zero and small: at r = 1/h, a 60-s chunk decays content by about 1.7 %.
- **Across a gap inside a chunk,** the same derivative carries the factor Δt_gap (10 s to a day). The loss in the rest of the chunk measures what survived, so **slow rates are trained mainly by the sampled gaps that fall inside chunks.** With random chunk offsets and interactions of a few minutes, about one chunk in three to six contains a gap (an estimate from the cache's shapes, not a count).
  - At long gaps e^{−Δt r} → 0 and the derivative vanishes. A rate that should keep content for a day gets its signal from the shorter sampled gaps, and its extrapolation is the operator's `absence_clock` and `gamma_rate_bounds` (or `certainty_bounds`).
- **What gets no gradient:** how long content should last within one uninterrupted interaction beyond about 60 s after it was written. That is fitted only through the carried (detached) state. The paired L = 1,200 run doubles that window, and the learned rates are reported against their initialisation (CCEC2 F5).

### 4.7 Her own side live (harness v3: one named live source per channel)

| Her channel | Live source (named; no alternative chosen beyond this) |
|---|---|
| `face_bs` (52), face presence | the renderer's ARKit blendshape weights, resampled by timestamp to the 100-ms grid as frame means; presence 1 while rendered |
| `head_deg` (3), and `head_xyz` in E_in | the renderer's head pose, resampled the same way |
| `voice` (9, including `vad_live`) | engine/boundary/voice.frames run on her Kokoro TTS audio at the output buffer |
| Mimi codes (E_in) | rustymimi run on her TTS audio |
| live speech row (`stt_word_emits`) and live text (E_in) | the live recogniser and segmenter run on her TTS audio, the same path as his, so that the emission delay matches training (`own_privileged` stays off) |

**The parity check** (the operator's, data-prep open question 3) runs on both people's streams before any live claim. It includes **her synthesized voice leaking into his microphone**: measure his `vad_live`, voice columns and Mimi codes while only she speaks. A leak would write her voice into his rows. No design change is made for it here, and no fix is chosen.

### 4.8 What it cannot give, said plainly

- Her her-seat head on Seamless is a habit prior π₀ (X3 C2). What living rewrites is M − W₀ and the second state.
- Seamless has no body variables, so valence, satiation and need are not trained. Need enters only q (X3 D6), and valence is defined only once a body port exists (X3 C4).
- Days and weeks are not in the data. Rates are identified only up to session length plus sampled gaps.

---

## 5. Training recipe, memory, time and the budget for the family

### 5.1 Recipe

- **Batch:** B = 64 session streams, both seats in one pass. B = 128 only if the measured peak at B = 64 is under 12 GB.
- **Truncation (H5):** L = 600 processed steps, the state carried and detached across chunks. A paired L = 1,200 run of setting S with its EB1 arm and the GRU.
- **Checkpointing** every 25 steps.
- **Precision:** bf16 matrix products; M, Z, the rates, the 2 × 2 solve, reciprocals and sparsemax logits in fp32; ring logits fp16, T float64.
- **Kernels (CCEC2 F6):** `torch.compile` of `map_step` with CUDA graphs per chunk. A fused Triton kernel for the [B, 2, 7, 65, K] update is an optional speed step, not needed for the first comparison. Every arm runs the exact sequential step; no chunk-parallel form is used in the comparison (EC6's information-form phase is not used; `mean_form = info` stays a later speed option, CCEC2 EC6-m1).
- **Optimiser:** AdamW, lr from the gate ({10⁻³, 3·10⁻⁴}, swept for the two settings only and reused for their nesting arms, which share the code and parameters), cosine decay with 1,000 warm-up steps, weight decay 0.01 on MLP, H, P_m, Π, L (not on W₀, Λ₀ or static biases), gradient clipping at 1.0.
- **Curriculum:** single interactions for the first 15 % of steps, then chained sessions with sampled gaps. τ is static and learned from the start.

### 5.2 Memory (estimates from shapes, not measured)

- **Per stream-step inside a recomputed segment (CCEC2's correction):**
  - setting S saves M̄, U, pre-clip S, the clip mask, M and S: 6 × 116,480 × 4 B ≈ 2.8 MB, plus δ, β, m and the pooled keys ≈ 0.1 MB → **≈ 2.9 MB**. (At EC1's 10-bin layout the same count is ≈ 4.3 MB.)
  - setting C saves M̄, Λ̄, Σ̄, the two write terms, M, Λ and the variance read: about 8 PK → **≈ 3.8 MB**.
- **Per chunk boundary:** M, Z (0.93 MB) and the ring (0.33 MB) ≈ 1.27 MB.
- **Peaks:**

  | | B = 64, L = 600 | B = 64, L = 1,200 | B = 128, L = 600 |
  |---|---|---|---|
  | S | 4.6 GB segment + 2.0 GB boundaries + ≈ 2 GB (encoder, harness head with 4 horizons, transients) ≈ **9 GB** | ≈ 11 GB | ≈ 15 GB |
  | C | 6.1 + 2.0 + 2 ≈ **10 GB** | ≈ 12 GB | ≈ 18 GB |

  All fit one 24-GB GPU. B = 64 is the default (CCEC2 EC1-S1).

### 5.3 Time per epoch (estimates)

- About 1.0·10⁸ processed steps per epoch after dropout, so 1.56·10⁶ sequential steps at B = 64. Launch-bound at 4–5 ms per fused forward and backward step with recomputation:
  - setting S **≈ 1.7–2.2 h**;
  - setting C ≈ 1.2× S, **≈ 2.1–2.6 h**;
  - GDN arms ≈ 0.8× S (1.4–1.7 h);
  - EB1 arm (P = 65, B = 256) ≈ 0.4–0.6 h.
- **A gate run** (2 % of sessions, 3 passes) is about 6 % of an epoch, ≈ 0.1–0.15 h. EB6's 2-h cap is a ceiling, not the expected cost.

### 5.4 The learnability gate (EB6 §6.4, with each setting's "alive")

- **Stable and competitive,** as EB6.
- **Alive, setting S:** saturated share of S strictly between 0 and 1; more than 8 slots in use; non-zero far-bin gradient to the encoder; key support size not correlated with the saturated share above |r| = 0.5 (the K̂ repair at work).
- **Alive, setting C:**
  - the **median gain on touched entries** stays above 1/100 over the longest chained stream (no wind-down; CCEC2 EC6-S1);
  - the state read's 68 % interval covers 55–80 %;
  - fewer than 10 % of entries have Λ > 100 Λ₀;
  - more than 8 slots in use.
- **Closing rule:** the backlog never exceeds 2 records and the capacity assert never fires.
- An arm that fails stops there, and the report says which condition failed.

### 5.5 Run plan and GPU-hour budget for the family (one 24-GB GPU; central at 4–5 ms per step)

| Phase | What | GPU-hours |
|---|---|---|
| 0 | τ pre-run; unit tests of §2.1 (code, not experiments) | 0.1 |
| 1 Gate | 22 runs at ≈ 0.13 h: S and C at 2 lrs each; GDN-λ, GDN-γ, GDN-κ; EB1 arm (S); two-rate; trace; λ = 0 limit; `beta_norm = plain`; softmax keys; context τ; top-k; `gap_rates = static`; `closing = split`; `forget_form = kdn_drift`; `cert_scope = per slot`; `cov_form = moment`; ν = ∞; α_s = 1; two maps; `row_channels = 68` | 2.6–3.1 |
| 2 Full, 1 seed, 1 epoch | S 1.7–2.2; C 2.1–2.6; the better of GDN-λ/γ 1.4–1.7; GDN-κ 1.4–1.7; EB1 arm 0.4–0.6 | 7.0–8.8 |
| 3 Seeds (2 more) | S, C and the better of GDN-λ/γ | 10.4–13.0 |
| 4 Harness v3 | S and C with every extra term off, reported against the GRU | 3.8–4.8 |
| 5 Paired long run (H5) | S and its EB1 arm at L = 1,200 (the GRU's paired run is the harness's) | 2.1–2.8 |
| 6 Evaluation (the family's share) | bin-window L_pred, carry gain per gap decade, calibration, seat overlap, lesions | ≈ 1 |
| **Total** | | **≈ 27–34, central ≈ 30** |

- **Pre-registered triggers, drawn from the shared plan's reserve, not counted above:**
  - 2 more seeds of GDN-κ (+3.4 h), only if C's one-seed margin over GDN-κ lies within three times C's own seed SD;
  - a full run of two maps (+2 h), only if the gate's seat overlap of setting S exceeds 0.2 (if slots are not shared, the tie does nothing);
  - full runs of the two-rate and trace arms (+4 h), only if setting S's saturated share is alive at the gate.
- **Against EC1's 40–45 GPU-hours:** about a third less, from the 7-bin layout, smaller gate runs, and full runs only for the decisive arms (CCEC2 EC1-S1). It covers both settings and both nesting baselines; EC1's figure covered setting S alone.
- **Not in the budget:** a model trained with his words removed from the loss (`w_other_words = 0`, K4's stricter reading), about 2 h per setting if the operator wants it (§8).

### 5.6 Baselines and decision rule (pre-registered)

1. **Nesting arms, decisive:** setting S against the better of GDN-λ/γ (*the yield*); setting C against GDN-κ (*certainty*); setting S against the EB1 arm (*the delayed multi-bin write*); the two-rate arm (*size against timescale*).
2. **Design arms:** §2.2's flags at gate scale.
3. **EB6's general baselines:** GRU, Mamba-2, standard Gated DeltaNet, Transformer-XL control, whole-session Transformer (or EC5's N-full where the plan replaces it); floors (partner removed, shifted, interactions reset).
4. **Across families:** ED2 (its certainty form, inside this layout), ED3 (store and map) and the vector-state entrant, under the same harness.

**The rules:**
- Each setting counts only if it beats its own nesting arm on L_pred at 2–30 s on interactions k ≥ 2, by more than both twice the seed SD and the bootstrap half-width. Otherwise it is scored as that arm.
- Setting C may also count by better calibration of the state read at equal L_pred (EC6's rule).
- **Size against certainty, at equal state:** the difference is reported with its interval. A winner is named only under the same margin. Nothing is averaged.
- Results are reported with and without the H1 path, and at the seven bin windows.

### 5.7 Mechanism-alive logs (every 1,000 steps)

- **Setting S:** saturated share of S per bin; plastic write ‖shrink(σS + U, τ)‖ and consolidation ‖χS‖ separately; key support size against the saturated share; r_λ − r_γ per bin.
- **Setting C:** median gain on touched entries; distribution of log(Λ/Λ₀); coverage and PIT of the state read per bin; ρ against ε̃ per slot (CCEC1 EC6-m2); information gain per frame ½ Σ log(Λ_t/Λ̄_t); the share of evidence down-weighted by the Student-t weight.
- **Both:** slot-usage entropy and dead slots; the encoder's gradient norm from far-bin writes; ‖M − W₀‖ against stream length; the histogram of closing counts per step and the backlog; the clipped share per channel at each ℓ.

---

## 6. Comparison with existing operations

| Operation | What it shares | What this code base adds or does differently |
|---|---|---|
| **Softmax attention** | a content-selected read; values can be futures | A fixed-size state. M k is linear attention over all past delayed writes with the kernel ⟨k_s, k_t⟩ of sparse simplex keys, each entry surviving by its size (S) or its certainty (C). Attention keeps every item and decides nothing about what lasts. This map cannot recall one moment exactly (Zoology bound, Arora et al. 2023) |
| **Linear attention, DeltaNet, Gated DeltaNet** (Schlag et al. 2021; Yang et al. 2024, 2025) | delta-rule write against the decayed state | (a) delayed per-row keys: each row block is written against the moment whose future it records; (b) the transition depends on the state entry by entry (S: a play operator per entry; C: a gain and lifetime set by the entry's precision); no input-gated linear recurrence reproduces either; (c) Gated DeltaNet is inside both settings (GDN-λ, GDN-γ, GDN-κ) |
| **Fast weights** (Ba, Hinton, Mnih, Leibo and Ionescu 2016) | a decaying associative matrix | hetero-associative (context → lived future), error-correcting, written late, split by size or weighted by certainty |
| **TTT, Titans, Longhorn, Mesa / MesaNet** (von Oswald et al. 2023, 2025) | a fast map as online regression inside the forward pass | S: a Moreau split of the regression step (box projection elastic, ℓ1-prox remainder plastic) with exact two-rate consolidation. C: a second-order step whose diagonal curvature is state; the information-form arm is a diagonal Mesa layer per association, stable because Λ ≥ min Λ₀. Their targets are same-time values |
| **Kalman Delta Networks** (Bui, Huang and Ying 2026) and **Kalman Linear Attention** (Shaj et al. 2026), as CCEC1 read them | delta memory as a linear-Gaussian model; precision-dependent gain and forgetting | C differs: precision per association (KDN's is a key-space covariance shared over value dimensions); forgetting toward a population prior, so a deviation's lifetime grows with log certainty (KDN uses generic process drift Ω_t, here the arm `forget_form = kdn_drift`); the state spread scored inside the common likelihood (KLA trains variances by NLL and decodes by marginalising in KLA+, but over a token-state filter, not a map of lived futures); two seats solved jointly; delayed lived-future rows; Student-t evidence |
| **EWC, online EWC, SI** (Kirkpatrick et al. 2017; Schwarz et al. 2018; Zenke et al. 2017) | per-parameter importance anchoring | (2C) with Λ₀ = 0 is online EWC's running Fisher per association, with the decay learned; importance is state and is applied in the forward pass |
| **Successor representations and features** (Dayan 1993; Barreto et al. 2017; Momennejad and Howard 2018) | the present → expected future features at several horizons | a fast weight written by Monte-Carlo targets in the forward pass, of two people, read in two seats. The trace arm is the multi-scale SR form |
| **Two-rate models** (Smith, Ghazizadeh and Shadmehr 2006; Benna and Fusi 2016) | fast and slow processes with transfer | S's τ = ∞ arm is exactly a two-rate model per association, solved exactly over Δt; S adds the size gate between the levels |
| **S4, S4D, Mamba, Mamba-2** | ZOH elapsed-time steps; selective gates | their state is a vector (or an additively written matrix) with linear decay; here contexts bind to futures, writes correct errors, and decay is chosen per entry by that entry's history |
| **LSTM, GRU, sLSTM** | gates that read the state | O(C) numbers and no binding; here P × K bindings, each written in one shot |
| **NTM, DNC, memory networks, product-key memory** | content addressing over slots | no heads, usage vectors or links; a column's value *is* what came after, to a minute. DNC's usage is per slot and decides allocation; Λ is per association and decides gain, lifetime and spread |

**Three answers to "what decides what lasts", on one code:**

| | How much a surprise writes | How long it lasts |
|---|---|---|
| Time (GDN arms) | a gain from the present context, the same for every entry the key touches | a decay from the present context |
| Size (S) | the gain from the present context, normalised by the key's largest entry | the elastic part fades; the excess of **accumulated elastic content** over τ within about 1/(r_λ + r_ζ) is plastic (CCEC1 EC1-m1's wording); a learned share consolidates over any Δt |
| Certainty (C) | the Kalman gain per association: its own uncertainty against the moment's learned, Student-t-weighted evidence | the deviation from W₀ holds for about (1/a) ln(Λ/Λ₀) and then decays at rate a; confirmations lengthen it, contradictions do not |

**What neither setting can do:** recall one moment exactly; keep two branches apart within a slot. **Setting S alone** gives no spread from the state. **Setting C alone** cannot represent the size split (ω can learn a size-dependent evidence weight, not a clip) and cannot lower certainty by contradiction directly (a learned ρ that reads ε̃ is the route). **Joining both** (M, S, Λ, read) is four assignments, so it is not proposed: they are two settings of one code.

**New against known.** New: one code base in which size and certainty are two settings at equal state, over delayed per-row keys of lived two-person futures; the pooled closing rule that makes the late write exact in elapsed time under any tick; the Student-t evidence weight inside a per-association Kalman map read by a shared likelihood. Known: the delta rule, sparsemax, Kalman filtering, stabilised forgetting, the harness.

---

## 7. Properties

### 7.1 Boundedness

- **S:** |S| ≤ τ ≤ τ_max entrywise. M̄ − W₀ = γ(M − W₀) + (α − γ)S with |α − γ| ≤ γ, and each row of M moves by a partial projection with step ≤ 1. M stays within a finite ball set by the largest target, τ_max and the slowest r_γ. The bound uses no data clip; at ℓ = ∞ the targets are finite on finite data.
- **C:** Λ ≥ min(Λ₀, Λ_init) > 0, so every reciprocal is safe and the state spread is at most the population's. Λ ≤ Λ₀ + 2π_max/(1 − ρ_max), with π_max = ℓ²·(ΔT/0.1) bounded at finite ℓ. At ℓ = ∞ and r_min = 0 certainty can grow without bound over months, which would freeze the map. Whether to allow that is the operator's (`certainty_bounds`), not decided here. For one-hot keys M_{pj} is a convex combination of W₀_{pj} and past targets.

### 7.2 Over an absence (`own.time`)

- **S:** nothing crosses the threshold (static τ; σ ≤ 1). W ← γW + χS. The shares consolidated (χ), kept elastic (σ) and lost (1 − σ − χ) are set by the learned rates and the Δt that `absence_clock` passes.
- **C:** certainty relaxes toward Λ₀, and each mean holds in proportion to its certainty. After a gap the same association is still predicted and quickly rewritable.
- The rates over the gap are held, decided at the last frame (default) or static (arm). A gap is one step, and substeps change nothing (§ Identities).

### 7.3 Room for a single singular moment, without an equation

- The gain (S) and the evidence (C) read the bin-0 innovation, so a moment the map did not expect can write strongly. In S, K̂ makes that write reach the top slot whole, however the key is spread.
- Sparsemax can give a moment one slot, and every bin of its minute is written against that key as the bins close.
- In C a single large surprise in a well-confirmed association is down-weighted by the Student-t weight unless the learned ν says otherwise; in an unconfirmed slot it writes almost fully.
- So a moment can stand apart **if the encoder gives it a slot**. That is measured by two label-free reads per slot: the write count and the write mass (and in C the certainty gained). How much one moment may write is the operator's `innovation_bound`, with the clip on the same draw. EC2/ED3's store is where single moments are kept exactly, and the comparison decides.

---

## 8. Configurations the operator chooses, and arms the comparison chooses

**Operator rows** (nothing decided; "trained" means sampled in training and given to c, so one set of weights serves every value):

| Configuration | What it sets | Training |
|---|---|---|
| `self_write` s^∘ ∈ [0, 1] | the write factor on rows holding her features, in both seats | trained {0, ½, 1} |
| `k4_write` s^• ∈ [0, 1]⁴ (K4) | per group **face, head, voice, words**: whether his features write the map (S) or add evidence and content (C). At 0 they still condition c | trained {0, ½, 1} per group |
| `k4_words_input` (K4's word clause, conditioning reading) | whether his live words (emissions and live text) enter his E_in at all | trained {on, off} |
| `w_other_words` (K4's word clause, learning reading; a harness loss row) | whether his words are a loss target | 1 in the budgeted runs; L_pred reported with and without his words group; a run at 0 is the operator's to request (§5.5) |
| `need_acts_stored` (ϑ_N) | the live write target of her rows: need-free act, realised act, or a mix (`lived`'s source argument) | n/a on Seamless (no body) |
| `need_query` (G_need) | need enters q only, never k, a write or evidence | zero, frozen |
| `innovation_bound` (the singular evening) | **one row:** the influence cap c_δ = ℓ (both settings); the data clip ±2ℓ on inputs, write targets and loss targets; ω_min = ℓ⁻² (C). Default ∞ in every entry, QC-flagged frames as presence 0 | trained ℓ ∈ {∞, 8, 4, 2}, all entries on one draw |
| `certainty_bounds` (C) | the minimum forgetting rate r_min (how permanent anything can become) | trained {0, 1/h, 1/10 min} |
| `absence_clock` (`own.time`) | which Δt the decays see on gap steps: raw, warped, or stopped (0) | trained: gaps of 0 and log-uniform [10 s, 1 day], raw |
| `partner_drain` (`mourn.drains`) | an extra decay e^{−d Δt_gap}, on gap steps only, of the object named by `partner_maps` | not trained; default none |
| `partner_maps` | **one map:** the drain's object is the lived part of the **other-person rows**: M − W₀ and S there (S), or M − W₀ and Λ − Λ₀ there (C). **Per partner:** one (M, Z) per partner over a shared (W₀, Λ₀); the object is his whole lived part | both are trained exactly (below) |
| `gamma_rate_bounds` (S) | floor and ceiling of r_γ, **live only** | none in training |
| `map_rebuild` | whether (M, Z) is rewritten under new weights by replaying the stored live feature stream (Principle 7 allows feature streams; X3 A7) | n/a |
| `text_input`, `norm_scope` | as in EB6 | the harness's |

**What `partner_drain` acts on, and why under one map nothing is his alone (the brief's question).**
- Under one map every entry is written by both seats, **by design:** his lived futures enter her self rows through his seat (Principle 3; X3 A8), and the other-person rows mix her seat's writes of his futures with his seat's writes of hers. No part of one shared map is his alone without a second map or provenance state, and either would break the equal-state comparison.
- So the one-map object is the lived part of the other-person rows (CCEC3 G3's repair). This drains what she learned about him from her seat, **and** what his seat wrote there about her. That is stated, not hidden.
- **His alone exists under `partner_maps = per partner`:** the whole lived part with him, which nothing else shares. This is not untrained. Every Seamless stream has exactly one partner, so the per-partner operation is identical to the trained one-map operation; what is new live is only a second partner's birth at (W₀, Λ₀). The operator chooses between the two objects. `own.time` (`absence_clock`) and `mourn.drains` (`partner_drain`) stay two rows, never merged.

**Arms the comparison chooses (not operator switches):** §2.2's flags.

There is no new fixed text for Claude.

---

## 9. Ablation predictions (Principle 5, written before training)

| Removed or changed | Predicted change |
|---|---|
| delayed multi-bin write (EB1 arm) | L_pred at 2–30 s rises, more on later interactions than on the first; 0.1-s L_pred unchanged |
| yield (S → GDN-λ) | the later-interaction advantage at 2–30 s shrinks toward GDN-λ's |
| τ = 0 (GDN-γ) | 0.1–1-s L_pred worsens in fast exchanges, because transients persist |
| two-rate arm (size gate off) | accumulated surprise within one elastic lifetime no longer improves the next interaction's forecasts in the same context more than the same amount spread over the interaction |
| `beta_norm = plain` | the saturated share correlates with key support size; contexts whose keys are spread carry less across interactions |
| certainty frozen (C → GDN-κ) | NLL at 5–60 s on later interactions rises; the state read's calibration worsens most on rows whose evidence varies most (face rows across occlusion) |
| ν = ∞ (no Student-t evidence) | in contexts whose futures recur inconsistently, the state spread falls below the real error (coverage below nominal), and the decoder's residual variance takes over there; consistent contexts unaffected |
| r_min = 0 forced at test after training with it sampled | on the longest chained streams the median gain on touched entries falls and later-interaction NLL rises |
| `forget_form = kdn_drift` | the persistence gain across gaps falls in slots that held the most certainty before the gap; slots near Λ₀ unaffected |
| `cert_scope = per slot` | face-row NLL right after stretches without a face worsens; voice rows unchanged |
| slot head without ē (w_ε = 0) | after a sustained change in one person's channels, the forecast returns to the new level more slowly than with ē |
| `closing = split` | differences only in the minute after a decimation change, on far bins, and small |
| `gap_rates = static` | carry gain changes with how the last frame before a gap looked; the comparison keeps the default only if it wins (CCEC3 EC1-m2) |
| sparsemax → softmax keys | S: the yield's gain over GDN-λ shrinks; C: coverage falls below nominal (mean-field overconfidence) |
| trace arm (no ring) | 0.5–5-s bins worse; 15–60-s bins about equal |
| ring detached | far-bin gradient to the encoder ≈ 0; 15–60-s bins worse |
| two maps (one per seat) | his-seat L_pred in a session's first minutes worsens; her forecasts no longer change after his large errors; the seat-overlap read is 0 by construction |
| K = 8 (both settings) | the carry gain is lost on sessions whose contexts are diverse (high slot entropy); low-entropy sessions unaffected. The brief's "low-dimensional version cannot produce" test |
| operator rows not given to c | with s^• = 0 or ℓ = 2 forced at test, L_pred rises more than when they were inputs in training |
| H1 path removed | the settings' advantage over the GRU shrinks more than the EB1 arm's does; in C, calibration of the state read drifts |
| `row_channels = 68` | no change at ≤ 15 s; head_xyz rows only help within a vendor |

---

## 10. Ingredients (cited to the X-files) and what was left out

| Ingredient | X-file (reports) | Where |
|---|---|---|
| Values filled in by what followed, as each horizon passes | X1 S8 (R22, R25, R27, R31) | Y and the delayed keys |
| Event-gated retroactive write | X2 I9 (R35, R39) | the gain or evidence reads the innovation; the write lands on the moment a bin earlier |
| Matrix fast-weight state, delta-rule write | X3 A3 (R79, R80, R95); X1 U1 | line (1) |
| Write by innovation | X3 B1 (R123–R125) | the brackets in (1S), (1C) |
| Yield: elastic springs back, the excess is kept | X1 U2 (R23, R24, R26, R27); kin to X3 A4 (R114, R115) | (2S) |
| Slow fed by the overflow of fast | X1 S5 (R22–R26) | χ in the exact step |
| Memory that carries its own uncertainty, with a floor on certainty | X1 U10 (R23, R24, R27, R30; repair CF4) | Λ, Λ₀ |
| Evidence-counted gain | X3 B2 (R77, R78, R85) | the Kalman gain per association |
| Bounded-influence weight on the innovation | X3 B11 (R88, R89) | C: B11's own Student-t weight on ε̃; both: the operator's Huber cap c_δ (kin to B11, with its caveat that censoring, not clipping, keeps a step Bayes) |
| Learned forgetting hazards per slot, log-spaced | X3 B5 (R77, R78, R81) | ρ per row group and slot, log-spaced initial rates |
| Forgetting in the variance | kin to X3 B6 (R86, R87) | Λ relaxes to Λ₀; means move in proportion to lost certainty |
| Elapsed-time step; a gap is one step | X3 B7 (R79, R80, R122–R124) | the exact step (S), stabilised forgetting (C), ΔT in the gain and evidence |
| Presence as missing data | X3 B8 (R77, R120, R121) | m, π = 0 at absence and gaps |
| Births at zero weight | kin to X3 B13 (R119) | M = W₀, S = 0 or Λ = Λ₀ at birth |
| Consolidation gated by change | kin to X2 I19 (R46, R52–R54) | r_ζ reads δ through c; in C the information gain |
| Learned shrinkage as a width | kin to X3 B9 (R117, R119) | static τ |
| Sparse read with exact zeros | kin to X1 R3 (R29–R33) | sparsemax keys and queries |
| One law for both people; her generator read in his seat | X3 A8 (R92, R94); kin to X3 A9; X2 I2; X1 S2 | one map, seat-ordered rows, tied weights |
| Population prior plus per-pair fast part; per-partner seat | X2 I5 (R53, R54); X3 D4 (R57); X1 S7 | W₀, Λ₀ against the lived part; `partner_maps` |
| Stored records re-encoded under current weights | X3 A7 (R111, R112) | ring of key logits; `map_rebuild` |
| Act residual | X2 I28 (R35, R36) | the bin-0 innovation in x |
| Own acts as known inputs; need-free writes | X3 B3 (R81, R124, R125); X2 I24; X1 K1 | `self_write`; `need_acts_stored` |
| Need keys a read, never shifts a mean | X3 D6 (R89, R101, R102); X2 I23 | G_need in q only |
| Multi-horizon likelihood; matched contrast; bottleneck | X3 D1, D2, D3; X1 T1; X2 I31, I32 | the harness loss |
| Affect as reads of the operation | X3 C4 (R89, R112) | §11 reads, evaluation only |

**From the EC critics, not the X-files:** the gain divided by the key's largest entry, φ₁, the bin-window report (CCEC1); the 7-bin shared layout, the ring in seconds, two or more closings per step, the budget repairs, gap law, extras-off runs (CCEC2); the clip sampled, the drain's object, the words group, ω_min on the singular-evening row, the per-slot surprise in the slot head (CCEC3); the Student-t evidence weight and the moment-matching arm (CCEC1). **New here:** the pooled closing rule with lived-time shares; the state spread carried through the H1 path so that the common likelihood calibrates it.

**Left out, deliberately:**
- an exact episodic store and recalled branches (ED3's);
- yield and certainty together (a fourth assignment);
- a full or low-rank covariance per row (cost);
- a separate volatility state (an HGF level; a fourth line; the learned ρ with ē takes its role);
- momentum (Titans; X1 U1's momentum);
- consumable key mass (X1 U5): the delta rule's vanishing error does the habituation;
- a recurrent present state inside c (the arm `context_clock`);
- the point-process head (EC4/ED5's), the play-operator bank on a vector (EA1), oscillators, regime posteriors.

---

## 11. What of the state could reach Claude (named, nothing decided)

- **M_t q^∘_t:** her expected minute for both people, in her body's coordinates, at seven windows;
- **k^∘_t:** which slots of lived context are active (a sparse index), and its entropy;
- **write sizes** (S): ‖U_t‖ (being moved now), ‖shrink(σS + U, τ)‖ and ‖χS‖ (being changed lastingly);
- **the spread of her present forecast** (C): V_t(k^∘ ⊙ k^∘), how sure the lived map is here;
- **information gained per frame** (C): ½ Σ log(Λ_t/Λ̄_t), the Bayesian surprise of the map; and the information lost to forgetting over an absence;
- **the living share:** ‖(M_t − W₀)k^∘_t‖, how much of her present forecast comes from living rather than the population;
- **evaluation-only reads:** the seat overlap Σ_j min(k̄^∘_j, k̄^•_j) of session-mean keys; per-slot write count and write mass.

They drive nothing inside the operation. Whether any is offered to the coupling, and how, is the operator's (`send_snippets`, K9, Q36; K4 untouched). A draft score by her forecast of his response to a draft ("R1-effect") sits at **`seek.forecast` / L27, the operator's switch: listed, not proposed, not wired.** No numbers or words are proposed for Claude's prompt.

---

## 12. Every EC critic objection to EC1 (and to EC6 where it concerns the shared code base), with its repair

| # | Objection (critic, item) | Repair here | Where |
|---|---|---|---|
| 1 | Sparsemax keys still spread a write, so whether a moment lasts depends on how concentrated the encoder made its key (CCEC1 EC1-S1) | Write gain divided by the key's largest entry (K̂). The no-reflection bound holds (‖k‖₂² ≤ ‖k‖∞ on the simplex); `beta_norm = plain` kept as an arm; support size against saturated share in the gate | (1S); Identities; §5.4 |
| 2 | "Size decides" is really "accumulated elastic content decides" (CCEC1 EC1-m1) | Said so in the comparison and the two-rate ablation: accumulated within about 1/(r_λ + r_ζ) | §6; §9 |
| 3 | ρ can underflow; r_ζ/ρ is 0/0 (CCEC1 EC1-m2) | χ = γ r_ζ Δt φ₁(ρΔt), with φ₁ by series near 0 | where-list |
| 4 | The two-maps ablation should be run, not only predicted (CCEC1 EC1-m3) | `maps = two` at gate scale; a full run under a pre-registered trigger (gate seat overlap > 0.2) | §2.2; §5.5 |
| 5 | G_h interpolates in log₂ h, which is not the late-half window mean (CCEC1 EC1-m4) | G_τ is the exact overlap of bins with the target window (exact at τ ∈ {0.1, 1, 2}); L_pred also reported at the seven bin windows exactly | §1.2; §1.7 |
| 6 | Memory per stream-step is ~4.3 MB, not 3.7; B = 128 at the edge (CCEC2 EC1-S1) | 4.3 MB accepted for the 10-bin layout; the 7-bin layout gives 2.9 MB (S) and 3.8 MB (C); peaks 9–10 GB at B = 64; B = 64 default | §5.2 |
| 7 | The family costs 40–45 GPU-hours (CCEC2 EC1-S1) | 7-bin layout; gate every arm (≈ 0.13 h each); full runs only for the decisive arms; ≈ 27–34 h (central ≈ 30) for both settings and both nestings; triggers pre-registered | §5.5 |
| 8 | One moment per bin per step builds a silent backlog under jitter, and the ring is sized in steps (CCEC2 EC1-S2; F7) | The closing rule: zero → no write; one or more → pooled by lived time (or `split`); ≤ 4 per step with a bounded, logged backlog; ring sized in seconds (64 s); no record overwritten while pointed at (asserted) | §1.4; §1.5 |
| 9 | EC1's gap law should be the harness's for everyone (CCEC2 EC1-m1; F1) | One law: 0 with p = 0.1, else log-uniform [10 s, 1 day], for every entrant; carry gain per gap decade | §4.2 |
| 10 | His seat's L_pred is extra supervision (CCEC2 EC1-m2; F2) | Each setting also run with every extra term off, against the GRU; α_s off by default | §4.4; §5.5 |
| 11 | Far-bin gradient at L = 600 (CCEC2 EC1-m3) | Far-bin encoder gradient in the gate and the logs; the paired L = 1,200 run | §5.4; §5.5 |
| 12 | Her own side's live sources (CCEC2 F3) | One named source per channel of her stream | §4.7 |
| 13 | Her voice leaking into his microphone (CCEC2 F4) | In the parity check: his `vad_live`, voice and Mimi while only she speaks; no fix chosen | §4.7 |
| 14 | Slow rates get little gradient under 60-s truncation (CCEC2 F5) | Stated: mainly through sampled gaps inside chunks, scaled by Δt_gap; not beyond ~60 s within an interaction; L = 1,200 paired run; rates reported against initialisation | §4.6 |
| 15 | Launch-bound sequential steps (CCEC2 F6) | `torch.compile` with CUDA graphs per chunk; a fused kernel optional; step-time assumption stated | §5.1; §5.3 |
| 16 | One code base and one layout for the map designs (CCEC2 F8; all three critics) | §1 is the shared layout; S, Λ or none is one flag; EB1, GDN, two-rate and trace are flags | §1; §2.2 |
| 17 | `partner_drain` has no object under one map (CCEC3 EC1-m1, G3; the ED brief's "something of his alone") | One map: the lived part of the other-person rows, with what that also drains stated. His alone exists under `partner_maps = per partner`, which is exactly the trained operation on Seamless (one partner per stream). Said why one map has nothing of his alone | §8 |
| 18 | The whole absence decays at rates chosen by the last frame (CCEC3 EC1-m2; EC1 §11.1) | `gap_rates = static` arm; the default kept only if it wins; rates held over a gap, so substeps change nothing | §2.2; Identities |
| 19 | The clip at the singular evening trained at one level (CCEC3 G1) | One level ℓ ∈ {∞, 8, 4, 2} sets the cap, the data clip (inputs, write targets, loss targets) and ω_min together; ∞ in distribution; the cache stores unclipped values | §4.3; §8 |
| 20 | K4's word clause (CCEC3 G5) | `k4_write` has a words group; `k4_words_input` (conditioning reading) trained; `w_other_words` (learning reading) as a loss row, reported both ways | §8 |
| 21 | Certainty counts visits, not confirmations (CCEC1 EC6-S1) | Student-t evidence weight on the seat's normalised innovation inside π, ν learned per row group; ν = ∞ arm. ED2 deepens it | where-list C; §2.2 |
| 22 | Gain winds down within a session; the gate cannot see it (CCEC2 EC6-S1) | Slot lifetimes initialised at 1–60 s; r_min sampled {0, 1/h, 1/10 min} and given to c; the gate's alive condition includes the median gain on touched entries > 1/100 over the longest chained stream | §2.6; §4.3; §5.4 |
| 23 | Mean-field overconfidence under spread keys (CCEC1 EC6-m1; EC6 §3) | `cov_form = moment` arm; key entropy and coverage logged; the softmax-key ablation predicts coverage below nominal | §2.2; §5.7; §9 |
| 24 | ρ should read ε̃ explicitly; certainty falls only by forgetting (CCEC1 EC6-m2; CCEC3 EC6-m4) | The per-slot surprise ē enters the slot forgetting head; ρ against ε̃ logged; "slot head without ē" ablation; a sustained-shift response reported against GDN-κ | where-list C; §5.7; §9 |
| 25 | KLA and KDN mis-described (CCEC1 EC6-m3) | Corrected in §6; the arm is named `kdn_drift` (KDN-type process noise), not OU | §6; §2.2 |
| 26 | Comma clauses in EC6's line (1) (CCEC2, CCEC3 counts) | Underbraced in place | (1C) |
| 27 | EC6's information-form phase trains a different operation (CCEC2 EC6-m1) | Not used in the comparison; the exact sequential step for every arm; `mean_form = info` a later speed option (ED2's) | §5.1 |
| 28 | α_s must be carried by the frozen-certainty baseline (CCEC2 EC6-m2) | α_s = 0 by default (the H1 path scores the state spread inside L_pred); in the α_s = 1 arm GDN-κ carries it too, with σ² = Λ₀^{⊙−1}(k ⊙ k) | §4.4; §2.2 |
| 29 | ω_min is a second fixed cap on one moment's evidence in another row (CCEC3 EC6-m1) | ω_min = ℓ⁻² on the `innovation_bound` row, sampled with it, numerical at ∞; the share at the floor logged | where-list C; §8 |
| 30 | The data clip at default in EC6 (CCEC3 EC6-m3) | As #19, for both settings | §4.3 |
| 31 | `partner_drain` only under `partner_maps` in EC6 (CCEC3 EC6-m2) | As #17, with Λ − Λ₀ in the object | §8 |
| 32 | `k4_write` in EC6 covers face and voice only (CCEC3 EC6-m5) | Four groups including words, shared by both settings | §1.1; §8 |
| 33 | EC1 and EC6 cannot be joined; train them as settings of one code at equal state (all three critics; Report 128 §3) | Two settings of one code, S and Λ of identical shape, decided by the pre-registered rules | §2; §5.6 |
| 34 | Harness v3 and the checklist (ED brief): one gap law; extras off; her live sources; the leak; slow-rate gradient; jitter; shared layout; K4's word clause; ϑ_N; the clip sampled; no second cap; `partner_drain`'s object | #9, #10, #12, #13, #14, #8, #16, #20, `need_acts_stored` (§1.6, §8), #19, §4.3 ("no other fixed cap"), #17 | as listed |

EC1's own 38-row table of EB repairs stands; every row still holds in setting S (the static threshold, the live speech row, the deterministic state path, gap presence 0, the attached ring, the exact step, and the rest).

---

## 13. Objections I can see now, each with a repair

1. **Pooling at a decimation change gives far bins a smoothed key for a minute.** Repair: the `split` arm measures it. If it matters, make decimation constant per session in the harness, which removes multiple closings except after jitter.
2. **The state spread enters L_pred only through the 65 → 69 path, and the decoder's residual variance can take everything.** Repair: the lesion "Λ → Λ₀ at test" reports the NLL and calibration lost; the α_s = 1 arm ties the spread directly if the lesion shows it unused.
3. **The two settings have different gains, so their GDN nestings differ (zoh-K̂ against normalised LMS).** Repair: both GDN arms are run (GDN-κ's extra seeds by trigger). The head-to-head of S and C is read against both, and the report says which part of any difference is the gain form rather than size or certainty.
4. **Ring records carry float64 times,** a dtype the compiled step must handle. Repair: keep T relative to the chunk start in fp32 inside the step, and float64 only in the stored record.
5. **The words group of `k4_write` covers only the speech row; his live text still conditions c unless `k4_words_input` is off.** That is the two readings kept apart on purpose; neither is chosen.
6. **The decoder could carry everything in setting S.** Repair: the H1 path puts M k on the path of least resistance; the lesion "zero M k at test" reports the share of the 2–30-s gain the map carries.

---

## 14. Joins and special cases

- **EB1 ⊂ both settings** (one bin, self rows). **Gated DeltaNet ⊂ both** (GDN-λ, GDN-γ in S; GDN-κ in C). **A two-rate model ⊂ S** (τ = ∞). **Online EWC's running Fisher ⊂ (2C)** (Λ₀ = 0, one-hot keys); **a diagonal Mesa layer** is C's information-form arm.
- **S and C cannot be joined in three lines** (M, S, Λ, read are four assignments). They are two settings of one code at equal state.
- **ED3 (J-C, EC2 ⊕ EC6) is C's map and certainty lines with replayed writes as further observations,** over this layout and this ring extended with its fields (§1.8). Its late writes are §1.5's pooled closings.
- **J-B (ED4's slot)** takes (1S) without the yield (GDN-λ) as an SSM's silent part, over this layout's rows.
- **J-E (EC4's events):** `m = 0` on steps without a unit event, in this code; the exact steps already cross the stillness. It is an arm, not a design.

Nothing was trained or run on data, no switch is decided, and no fixed text for Claude is proposed.
