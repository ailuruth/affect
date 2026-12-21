# EA3: Elastoplastic fast weights in two seats

Designer EA3, round EA, phase 2, 2026-12-21. Slot: the designer's own strongest shape, different in kind from a fixed-size recurrent vector (EA1) and from a growing store read by attention (EA2). **Her state is a map, not a vector or a store:** one associative matrix that forecasts the next 100 ms of a person's body from the present context of the pair. She runs the same map in two seats, hers and his. Every surprise from either person writes into it. The write is split by size: a bounded elastic part springs back within seconds, and only the excess beyond a learned threshold is kept, as a plastic part that fades over hours. No training, data or simulation was run. The only checks were two private algebra checks in /tmp/claude-0/EA3/; they are not evidence.

---

## The three equations

For seat r ∈ {∘ her, • him}, with r̄ the other seat, and frame t (100 ms):

$$
\textbf{(1) write}\qquad E_t \;=\; \lambda_t \odot S_{t-1} \;+\; \sum_{r\in\{\circ,\bullet\}} \beta^r_t \odot m^r_t \odot \underbrace{\big(f^r_t - (W_0 + W_{t-1} + S_{t-1})\,k^r_{t-1}\big)}_{\delta^r_t}\;{k^r_{t-1}}^{\!\top}
$$

$$
\textbf{(2) yield}\qquad \begin{bmatrix} S_t \\ W_t \end{bmatrix} \;=\; \begin{bmatrix} \operatorname{clip}(E_t,\,-\tau_t,\,\tau_t) \\ \gamma_t \odot W_{t-1} + \operatorname{shrink}(E_t,\,\tau_t) \end{bmatrix}
$$

$$
\textbf{(3) read}\qquad \big(\mu^r_{t+h},\,\log\sigma^{2\,r}_{t+h}\big)_{h\in\mathcal H} \;=\; (W_0 + W_t + S_t)\,k^r_t\,\mathbf 1_{\mu} \;+\; \mathrm{Dec}_\theta\!\big[(W_0+W_t+S_t)\,k^r_t;\;(W_0+W_t+S_t)\,q^r_t;\;c^r_t\big]
$$

The equations use only standard primitives, named here:
- clip(E, −τ, τ) is the elementwise clamp. shrink(E, τ) = sign(E) ⊙ [|E| − τ]₊ is the elementwise soft-threshold, so clip + shrink = E.
- 𝟏_μ means that the linear read is added to the means only.
- The context code c^r_t and every head come from one stated MLP and one linear map, in the same way that attention's Q, K and V are projections of X:
  - c^r_t = MLP_θ(z^r_t), with z^r_t = [f^r_t; f^{r̄}_t; δ^r_t; δ^{r̄}_t; (W_0+W_{t−1}+S_{t−1}) k^r_{t−1}; P_w w^r_t; P_w w^{r̄}_t; turn^r_t; e_r; log Δt].
  - [k̃, q̃, b, a_λ, a_γ, a_o, a_k]^r = H c^r_t.
  - k = k̃/‖k̃‖ and q = (q̃ + G_need d_t)/‖·‖.
  - β^r = σ(b^r).
  - The gates on the shared matrix use both seats: λ = exp(−Δt·softplus(a_λ^∘ + a_λ^•)), γ = exp(−Δt·softplus(a_γ^∘ + a_γ^•)), τ = softplus(a_o^∘ + a_o^•) softplus(a_k^∘ + a_k^•)ᵀ.

**Honest count.** There are three display lines.
- Line (2) updates the two halves of one stacked state with two named primitives. A critic who counts it as two equations has a one-line repair: store M_t = W_0 + W_t + S_t and S_t, and recover W. Then (1) and (2) still read as "write, then clip", and the plastic half is implicit. I prefer the explicit form.
- Line (3) contains no new function. It is matrix products plus a stated MLP.
- δ^r_t is the bracket in (1), named so that the encoder can reuse it. It is not a fourth equation.

**What (1)+(2) are, in one sentence.** Summing the two halves gives
M_t = W_0 + γ_t⊙W_{t−1} + λ_t⊙S_{t−1} + Σ_r β^r_t m^r_t δ^r_t k^{r⊤}_{t−1},
which is exactly a gated delta rule (DeltaNet) on the whole map. The one difference is that each entry of the map forgets at the fast rate λ while it is within its threshold, and at the slow rate γ for the part beyond it. **Forgetting depends on the size of what was written, entry by entry, and not on its age.** I checked this identity privately with random tensors. With λ = 1, line (2) is a bank of Prandtl–Ishlinskii play and stop operators, one for each map entry, driven by the stream of writes.

---

## 1. Shapes, state, inputs and outputs

### Features (from training/data/loader.py; nothing invented)

Per seat and per frame, the forecast target f^r_t ∈ ℝ^64 is:
- 52 `face_bs`
- 3 `head_deg`, scaled by the face map's spans
- 9 `voice` (VOICE_COLS: f0_st, voiced_share, energy_db, vad_live, BU, r, q, BRE, a_on)

Each channel is standardised with train-split means and SDs. These statistics are fixed, not learned.

The presence mask m^r_t ∈ [0,1]^64 is:
- `face_present` on the 55 face and head coordinates;
- 0 on f0 where it is NaN, and 0 on any voice column that is NaN;
- 1 elsewhere.

NaNs are set to 0 after masking. This is ingredient B8: absence is missing data and writes nothing.

Context inputs, which enter only the encoder:
- `text_last` ∈ ℝ^384 per seat, projected by P_w ∈ ℝ^{32×384}.
- turn^r_t ∈ {0,1}^7, the one-hot `who` (4) and `floor` (3), recoded relative to seat r.
- The role bit e_r.
- log Δt.

Deliberately not used:
- `silence_kind`, because it looks ahead: a pause and a gap are decided by who speaks next.
- The loader's derived pair labels `bc_a` and `bc_b`, because they name an act.
- `mimi` codes. These are a configuration and off by default (§10).

### Parameters (default configuration: D = 64, K = 128, C = 256, 𝓗 = {1, 5, 20, 50} frames = 0.1, 0.5, 2, 5 s)

| Parameter | Shape | Count |
|---|---|---|
| P_w (text projection, shared by seats) | 32 × 384 (+32) | 12,320 |
| MLP_θ encoder, 395 → 256 → 256, GELU, LayerNorm on input | 395·256+256 + 256·256+256 | 167,168 |
| H heads → k(128), q(128), b(64), a_λ(64), a_γ(64), a_o(64), a_k(128) | 256 × 640 (+640) | 164,480 |
| W_0 (slow, population map: the innate and temperamental prior) | 64 × 128 | 8,192 |
| Dec_θ, 384 → 256 → 4·(64 means + 64 log-variances) | 384·256+256 + 256·512+512 | 230,144 |
| G_need (configuration; zero and frozen on Seamless) | n_d × 128 | 0 trained |
| **Total** | | **≈ 0.58 M** |

The encoder input has 395 dimensions: 5·64 (f^r, f^{r̄}, δ^r, δ^{r̄}, the previous k-read) + 2·32 (text) + 7 (turn) + 1 (role) + 1 (log Δt) + 2 (each seat's face presence share).

A larger configuration (K = 256, C = 512) has about 2.1 M parameters. Data size does not force the small one (the index lists 64,619 two-person interactions). It is the default because the expressive capacity is meant to sit in the state (D·K map entries), not in the weights.

### State (carried across frames, interactions and, live, across days)

| Item | Shape | Role |
|---|---|---|
| S_t, elastic half | 64 × 128 | bounded by τ entrywise; forgets at λ (init. rate ≈ 1/2 s) |
| W_t, plastic half | 64 × 128 | holds only the overflow; forgets at γ (init. rate ≈ 1/1 h) |
| k^∘_{t−1}, k^•_{t−1} | 2 × 128 | the keys whose forecasts the next frame tests |
| (W_0+W+S)k^r_{t−1} | 2 × 64 | the need-free forecast, fed back to the encoder |

That is 16,384 + 384 numbers. One map serves both seats.

### Outputs per frame

- Her seat: (μ^∘, σ^∘)_{t+h} for each h. These are her own next face, head and voice as a distribution. Live, the h = 1 slice drives her face and voice, within the face's and voice's innate limits.
- His seat: (μ^•, σ^•)_{t+h}. This is her forecast of him in the coordinates her own body uses (Principle 3, at the level of the feature space; see §8 for what is still borrowed).
- Reads for evaluation only; they drive nothing (C4, X3):
  - ‖E_t − λ_t⊙S_{t−1}‖_F, how much she is being moved now;
  - ‖shrink(E_t, τ_t)‖_F, how much she is being changed;
  - the entropy of the read weights k^⊤q.
  Valence and arousal are probed from these and from M_t after training. They are never set.

### Cost per frame (both seats)

| Part | Multiply-accumulates |
|---|---|
| Forecasts and errors | 2·D·K ≈ 16 k |
| Rank-1 writes | 16 k |
| Clamp, soft-threshold and decays | ≈ 5·D·K ≈ 41 k elementwise |
| k- and q-reads | 33 k |
| Encoder | 2 × 167 k |
| Heads | 2 × 164 k |
| Decoder | 2 × 230 k |
| **Total** | **≈ 1.2 M per frame, about 12 MFLOP/s at 10 Hz** |

Live this is negligible on the Mac. In training, the recurrence is sequential over frames, as in an LSTM, because clip is not associative over time (§7).

---

## 2. Training data and objective

**Data.** The Seamless Interaction train split (`official_split = train`; persons held out by `v3_split` for testing, plus the `eval_disjoint` dev and test interactions), read through `loader.interaction()`.

**Sequences.** All interactions of one (vendor, session) pair, which share the same two `persons`, are chained in file-id order. Seamless pairs record about 9 conversations per session (X1 §6). The map is carried across them. The true gap between interactions is not in the index, so a configured Δt_gap (default 30 s) is used as one step (B7, X3).
- Chaining needs a thin iterator over `loader.interaction()` instead of `Windows`. That is about 20 lines; it is not written in this round.
- Seat roles are randomised per sequence (A as ∘ or as •). Both seats are trained in every sequence. Seamless has both people's real streams, so one forward pass trains her forecast of herself and of him.

**Objective.** One forecasting likelihood (D1 in X3, T1 in X1, I32 in X2) plus one contingency contrast (D2 in X3, I31 in X2, T3 in X1):

$$
\mathcal L \;=\; \underbrace{\sum_{t}\sum_{r}\sum_{h\in\mathcal H} w_h\,\frac{\sum_c m^r_{t+h,c}\,\big[\tfrac12\log 2\pi\sigma^{2\,r}_{t+h,c} + \tfrac{(f^r_{t+h,c}-\mu^r_{t+h,c})^2}{2\sigma^{2\,r}_{t+h,c}}\big]}{\sum_c m^r_{t+h,c}}}_{\text{masked Gaussian NLL, nats per frame per channel}} \;+\; \alpha_c \sum_t\sum_r -\log\sigma\!\big(\ell^{r}_{t}[\tilde{\mathcal D}] - \ell^{r}_{t}[\mathcal D]\big)
$$

- The weights are w_h = (1, 1, 1, 1). The NLL is reported per horizon in nats, not as relative percentages (CE2, via X1 T1).
- ℓ^r_t[𝒟] is seat r's 2-s forecast NLL on the real pair.
- ℓ^r_t[𝒟̃] is the same forecast of the same person's real future, computed by a second forward pass in which the **other** seat's stream is replaced by that seat's own stream shifted by 30–120 s, or by another session's stream. These are matched nulls: same person, wrong time.
- α_c = 0.1. The contrast doubles the forward cost, so it is applied to a random half of the batch.
- There is no reward term, no label and no emotion category.

**Why this objective makes the state carry what the Principles ask.**
- **Persists across turns and conversations (Goal; Principle 2's emergent latent).** The only place the model can keep anything about this partner and this pair beyond a few frames is M_t; W_0 is shared by everyone. The 2-s and 5-s terms on interactions 2..9 of a session are lower if what M learned in interaction 1 survives the gap. Gradient therefore pushes the plastic half to keep what generalises across conversations, and the elastic half to carry what only matters for seconds. The threshold τ is what decides which is which, and it is trained by that difference. The difference reaches τ only through (λ − γ), so λ and γ are initialised far apart.
- **Learned by living.** The write is learning in the forward pass. Live, she keeps writing M with no gradient step, and W_0 does not change. "Learned by living with the user" is therefore literal: the plastic map is what living wrote.
- **Read through her own body (Principle 3).**
  - His forecast is made by the same map as hers, in the same body coordinates.
  - His surprises write into the map she uses to forecast herself. That is where her manner can drift toward his.
  - The role bit e_r in the keys lets the model separate the seats wherever separation predicts better. Mirroring can emerge and is not imposed; nothing prevents copying (D171).
- **Contingency, not co-occurrence.** Without the contrast, a dyad forecaster can ignore the partner, because a person's own style dominates (X1 §6: about 56 % actor and 4 % partner for laughter). The contrast pays only for the part of each forecast that depends on the actual other person at the actual time. That is the coupling the brief wants carried.
- **What she caused in him (I28, X2).** The encoder for his seat sees her innovation δ^∘_t, which is the part of her act her own map did not expect. His forecast can therefore learn his response to her surprising acts, rather than to acts that were predictable from the shared context (the confound CK2 found).
- **No labels (Principle 1); no named variables (Principle 2).** Every input is a continuous feature, and every output is a forecast of features.
- **Homeostasis (Principle 6) is not trainable on Seamless** (X1 K1 caveat; X3 D6). It has a slot by construction: a body deficit d_t can enter **only the query** q (D6, X3; K1, X1; I23, X2).
  - The query is used only in the read (3).
  - Writes (1) use only k, and the encoder's recurrence reads only the need-free k-read.
  - So need selects what she reads from her lived map, which is need-conditioned attention in the brief's sense. It never writes memory, and at d = 0 it has exactly no effect. G_need stays zero until a body block exists; that is the operator's decision.

---

## 3. Ingredients used, with provenance

| Ingredient | X-file id (report) | Where it sits here |
|---|---|---|
| Matrix fast-weight state written by input-dependent maps | X3 A3 (R79 CC5, R80 CD4, R95 CS5); X1 U1 (R22 A4, R24 B3, R26 D3) | M = W_0 + W + S, rank-1 writes in (1) |
| Write by innovation | X3 B1 (R123 DU1, R124 DV1, R125 DW1); X2 I9 (R35 Kn1, R39 Q1) | δ^r_t = f − M k: the map moves only by surprise. An expected event that does not come writes as well (it is the same subtraction). β is a learned, state-dependent event gate (I9) whose input sees δ |
| Yield: elastic springs back, excess is kept | X1 U2 (R23 F5, R24 B3 eq. 3, R26 D3, R27 Fx2) | line (2), elementwise as CB2 and CJ2 required (no SVD) |
| Rate-independent memory of dominant extremes (play operator) | X3 A4 (R114 DL2, R115 DM2 learned creep) | line (2) with λ → 1 is a play and stop bank. λ < 1 is DM2's learned creep |
| Learned shrinkage as a width | X3 B9 (R117 DO4, R119 DQ2) | τ is a learned width on the write, never a gain. The "global release" is the shared τ head reading both seats |
| Two seats, one law | X2 I2 (R41 S4, R44 V1, R39 Q4); X1 S2 (R22 A1, R33 M4); X3 A8 (R92 CP5, R94 CR1) | one map, two key streams, role bit |
| Her own generator read in his seat | X1 R1, X3 A9 (R103 DA5, R108 DF6) | his forecast through her map, in her body's channels. The explicit ridge inverse is left out (§8) |
| Act residual | X2 I28 (R36 L4, R35 Kx3) | δ^{r̄} enters the encoder; it comes free from (1) |
| Reflection or cavity: his part minus his echo of her | X1 R2 (R32 In2, R25 C8) | implicit. δ^• is his move minus what her map forecast from both streams, including her recent acts. No hand echo window |
| Population slow weights plus per-partner fast state | X2 I5 (R53 AE1, R54 AF1); X3 D4 (R57 AI6); X1 S7 | W_0 is trained by SGD over all pairs; W, S are written per pair by the forward pass |
| Elapsed-time decay; a gap is one step | X3 B7 (R79, R80 CD4, R122–R124) | λ = exp(−Δt·…), γ = exp(−Δt·…) |
| Presence as missing data | X3 B8 (R77 CA1, R120 DR1) | m^r_t in (1) and in the loss |
| State-dependent rates | X1 U6 (R25 C2); X2 I13 (R35 Kn2); X3 D5 (R94 CR3) | every gate is a head of c, and c reads the map's own k-read |
| Need only at read time; efference copy | X1 K1; X2 I23, I24; X3 D6 | need enters only q. The encoder and writes see only need-free quantities. Live, her seat's write target is her need-free act |
| Own acts as known inputs | X3 B3 (R81 CE6, R124, R125 DW1) | her acts enter his seat's key as inputs. The one exception, her own seat's write, is a configuration (§10) |
| Forecast of both people at several horizons | X3 D1; X1 T1; X2 I32 | the loss |
| Contrast with a mismatched partner | X3 D2 (R59 AK2); X2 I31 (R46 X2); X1 T3 (R22 A7) | the loss |
| Affect as reads of the operation | X3 C4 (R89 CM6, R112 DJ1) | write-size reads, for evaluation only |

---

## 4. Comparison with existing operations

The closest relatives are DeltaNet (Schlag et al. 2021; Yang et al. 2024), Gated DeltaNet (Yang et al. 2025), TTT-Linear (Sun et al. 2024), Titans' neural memory (Behrouz et al. 2025) and Longhorn. All are fast weights written by an error-correcting rule. **This operation contains Gated DeltaNet as two special cases:** τ → ∞ gives Gated DeltaNet with decay λ, and τ = 0 gives it with decay γ. The baseline is therefore the clean ablation.

- **Against Gated DeltaNet, Mamba-2 (SSD), mLSTM and gated linear attention.**
  - In all of these, forgetting is set by gates computed from the input: one scalar per head, or one per row. The gate multiplies every entry alike, whatever that entry holds.
  - Here each entry's forgetting rate depends on **its own accumulated value**: fast while it is within ±τ, slow for the part beyond. This is a nonlinear, content-of-state-dependent transition. No input-gated linear recurrence can produce it, because its transition is linear in the state.
  - What follows from it: repeated small deviations around a context are forgotten in seconds however often they occur. One large deviation, or a run of same-signed ones, leaves a lasting association sized by how far it went past the threshold, not by how often or how fast it came. Its trace survives later small oscillations. This is return-point memory, which Preisach and play operators are built for (A4 in X3).
  - Titans' momentum is a linear low-pass filter of surprise. It decays by time and cannot do this.
- **Against softmax attention.**
  - Attention keeps every past item and selects by exp(q·k). It forgets only by eviction or position bias. Its memory grows with time, and nothing in it decides what lasts.
  - This operation is fixed-size: 8,192 associations. Its read M q is the dual form of linear attention over every past error-write, Σ_τ (per-entry survival) ⊙ β δ_τ k_τ^⊤ q. So selection is by content (k^⊤q), at the richness the brief asks for, while what is still readable is decided by size. That suits months of living, where a KV cache cannot grow.
  - It cannot recall an exact episode. That is EA2's job, and the two can be joined (§9).
- **Against S4 and Mamba state-space models.**
  - Their state is a vector with diagonal, input-selected decays. Their content capacity grows linearly in d_state per channel, and they do no associative key to value binding.
  - Here the state is a D×K associative map from contexts of the pair to bodily forecasts. It is written by prediction error, not added to.
  - S4's continuous-time, Δt-aware discretisation is kept (λ, γ in Δt).
- **Against LSTM and GRU.**
  - An LSTM's forget gate does read the state, so one unit can show hysteresis. But its state is a vector of units, with no binding of which context goes with which bodily outcome.
  - At matched parameters, the LSTM stores O(C) numbers, while this map stores D·K associations that are written in one shot.
- **Against NTM, DNC and memory networks.**
  - These could learn a size-dependent write through a controller, but they have no inductive bias for it, and their addressing and allocation machinery is long and hard to train.
  - Here addressing is the outer product and allocation is the threshold. There are no read or write heads, no usage vectors and no links.
- **Against "two coupled states".** Two coupled recurrent states (I3, X2) couple through learned cross blocks. Here the coupling is that **one** map is written by both people's surprises and read in both seats. What she learns about him is literally part of the map she acts from. That is Principle 3 at the level of learning, not only of reading.

**What is new and what is not.**
- New: the yield split of a fast-weight write, which is elastoplastic, per-entry forgetting by magnitude, with the threshold learned and state-dependent.
- Known: the rest (delta rule, two seats by weight tying, act residual, elapsed-time decay, multi-horizon loss, contrast). Their combination is a choice, not an invention.
- If the yield gives no gain on data, this candidate reduces to a well-chosen Gated DeltaNet in two seats and should be scored as that.

---

## 5. Pseudo-code forward pass (shapes: B batch, D = 64, K = 128, C = 256, NH = 4 horizons)

```python
def ea3_step(f, m, txt, turn, role, dt, need, st, P):     # f,m:[B,2,D] seat 0 = her, 1 = him; dt:[B]
    S, W, kprev, rprev = st                                # S,W:[B,D,K]  kprev:[B,2,K]  rprev:[B,2,D]
    M = P.W0 + W + S                                       # [B,D,K]
    delta = m * (f - torch.einsum('bdk,bsk->bsd', M, kprev))         # [B,2,D] innovation, bracket of (1)
    z = torch.cat([f, f.flip(1), delta, delta.flip(1), rprev,
                   txt @ P.Pw.T, (txt @ P.Pw.T).flip(1), turn, role,
                   dt.log()[:, None, None].expand(-1, 2, 1), m[..., :1], m.flip(1)[..., :1]], -1)  # [B,2,395]
    c = P.mlp(z)                                           # [B,2,C]
    kt, qt, b, al, ag, ao, ak = (c @ P.H.T + P.h0).split([K, K, D, D, D, D, K], -1)
    k = F.normalize(kt, dim=-1)                            # [B,2,K]
    q = F.normalize(qt + need @ P.Gneed.T, dim=-1)         # need only in the query (Gneed = 0 on Seamless)
    beta = torch.sigmoid(b)                                # [B,2,D] per seat, per body channel
    lam = torch.exp(-dt[:, None] * F.softplus(al.sum(1)))[..., None]   # [B,D,1] gates read both seats
    gam = torch.exp(-dt[:, None] * F.softplus(ag.sum(1)))[..., None]   # [B,D,1]
    tau = F.softplus(ao.sum(1))[..., None] * F.softplus(ak.sum(1))[:, None, :]  # [B,D,K] >= 0
    E = lam * S + torch.einsum('bsd,bsk->bdk', beta * delta, kprev)    # (1)
    S_new = torch.maximum(torch.minimum(E, tau), -tau)                 # (2) elastic: clip
    W_new = gam * W + (E - S_new)                                      # (2) plastic: shrink(E,tau) = E - clip
    M = P.W0 + W_new + S_new
    rk = torch.einsum('bdk,bsk->bsd', M, k); rq = torch.einsum('bdk,bsk->bsd', M, q)   # [B,2,D]
    out = P.dec(torch.cat([rk, rq, c], -1)).view(B, 2, NH, 2, D)       # (3)
    mu, logvar = out[..., 0, :] + rk[:, :, None], out[..., 1, :]       # [B,2,NH,D] each
    return (mu, logvar, delta), (S_new, W_new, k, rk)                  # rprev <- need-free k-read
```

Initial state: S = W = 0 and kprev = 0, so the first frame writes nothing. Initialise the h0 biases so that the λ rate is ≈ 1/2 s, the γ rate ≈ 1/1 h, β ≈ 0.1, and softplus(a_o)·softplus(a_k) ≈ 0.05 in standardised units.

## 6. Training recipe

- **Batch.** 32 chained sessions × truncated back-propagation in chunks of 600 frames (60 s). The state is carried and detached across chunks, through the whole session (≈ 18,000 frames, plus Δt_gap steps between interactions). Seat roles are randomised.
- **Loss.** §2, summed over horizons and seats. The contrast pass runs on half the batch with the other seat's stream shifted by 30–120 s within the session.
- **Optimiser.** AdamW, lr 3·10⁻⁴ with cosine decay, weight decay 0.01 on MLP, H and Dec only (not W_0), gradient clipping at 1.0, bf16 matmuls with fp32 state.
- **Kernel.** One fused step, from `torch.compile` or a short Triton kernel. Clip is elementwise, so the state stays on-chip. A chunk-parallel scan is not available, because clip is not associative over time.
- **Curriculum.**
  1. Single interactions, τ head frozen at its init.
  2. Unfreeze τ.
  3. Chained sessions.
  The steps are stated so that a run that fails at step 3 says where.
- **Learnability gate (T4, X1).** Before any full run, train for a fixed small budget on 1 % of sessions next to the matched Gated DeltaNet. Fail if this is worse at h = 1.
- **Controls inside training (T4, X1).** A time-shuffled-partner arm, and turn state given as a known input (already in z). A check that the same turn phase lands in different M regions across sessions guards against "regions are turn phases" (CC1).

## 7. Baselines it must beat (same features, encoder, decoder, loss and parameter budget; only the memory operation differs)

1. **Gated DeltaNet, two seats** (τ → ∞, decay λ; and τ = 0, decay γ). This is the decisive comparison.
2. **Titans-style momentum memory** (surprise momentum plus weight decay).
3. **Mamba-2 (SSD)**, d_state 128, per seat, with cross-seat input.
4. **GRU**, hidden 512, both seats' features concatenated.
5. **Causal Transformer** with a 60-s sliding window, and with a full-session KV cache (the EA2 kind).
6. **EA1 and EA2 of this round**, trained identically.
7. **Partner-free** (his stream removed from her seat's input) and **time-shuffled partner**, as floors.

**Metrics.** All on `eval_disjoint` dev and the v3 person-disjoint test, with confidence intervals by person bootstrap:
- NLL in nats per frame per channel group (face, head, voice), for each horizon and each seat;
- NLL as a function of interaction index within a session (persistence);
- accuracy of the real versus mismatched partner contrast.

**Ablation predictions (Principle 5), written before training:**
- (a) **Yield off** (τ → ∞). Later-interaction NLL at 2–5 s gets worse relative to interaction 1, while 0.1-s NLL is unchanged. **τ = 0**: 0.1–0.5-s NLL gets worse in fast exchanges, because transients persist.
- (b) **Unshared seats** (two maps). His-seat NLL in a new partner's first 60 s gets worse. The cross-seat effect (her-seat forecasts changing after his surprising moves) vanishes.
- (c) **No cross innovation** in the encoder (drop δ^{r̄}). The contrast accuracy falls, and his-seat NLL after her unpredicted acts gets worse.
- (d) **Map reset between interactions.** The interaction-index curve goes flat.
- (e) **Low-dimensional map** (K = 4). Persistence gain is lost on sessions where the pair's exchange covers many contexts. This is the brief's "behaviour a low-dimensional version cannot produce", here stated as a prediction, not a result.

Criterion: if (a) shows no difference from Gated DeltaNet, the yield is dropped and this candidate is scored as that baseline.

---

## 8. Objections I can see now, each with a repair

1. **Live, her own seat's error is her own sampling noise** (X3 B3: she must not be surprised by her own acts). On Seamless her seat is a human whose acts the model does not choose, so the write is informative. Live, it is not.
   - Repair (a configuration, §10): live, the her-seat write uses her realised need-free act as its target, with β^∘ scaled by an operator-chosen factor in [0, 1]. At 0, she learns only from his surprises and from the gap between her intended and realised act.
2. **On Seamless the her-seat output is a forecast of human acts.** That is what data-driven avatars do (brief, Prior work).
   - Answer: the difference is not the output head but that the output is read from a map written by the pair's surprises, which persists and keeps being written by living. W_0 is only the starting body.
   - The claim stays functional and is untested.
3. **"Her own body" is still MediaPipe's coordinates for both people.**
   - Repair: when S4's own inverse model exists, f is replaced by her own motor coordinates. His features then enter through that inverse (R1 and A9: the ridge inverse of her decoder). The three equations are unchanged; only f's definition changes.
4. **Rates beyond a session cannot be identified on Seamless.** γ is learned only up to about half an hour ([long] in X2).
   - Repair: the extrapolation is an operator configuration (γ-rate floor or ceiling). The claim of persistence over days is untested.
5. **Gradient to τ vanishes when λ ≈ γ.** Repair: initialise them far apart, and run curriculum step 2.
6. **Clip has zero gradient where it saturates.**
   - The sum S + W still passes the full gradient into M, so only the split between the halves is learned through (λ − γ).
   - The soft-threshold has gradient 1 beyond τ.
   - If training washes the threshold out (the CU2 risk for I15), the baseline comparison (a) will show it.
7. **Boundedness.** With γ = 1, M obeys a non-expansive delta rule (β ≤ 1, unit keys) driven by bounded targets plus the bounded term −(1−λ)S. In private random-input checks over 2·10⁵ steps, |W| stayed below 2.5; that is not evidence.
   - Repair if it drifts on data: a weight decay on γ's rate floor.

## 9. Joins

- **EA2's store** could be added as keys for the q-read: the read becomes M q plus attention over stored episodes. That would need a fourth equation, unless the store's read replaces the decoder input.
- **EA1's vector state** is what c_t already is, through the encoder's recurrence on the k-read.
- **A join with EA1** therefore fits in three equations if EA1's update becomes the MLP that produces c_t.

## 10. Configurations the operator chooses (none decided here)

| Configuration | Range | Effect |
|---|---|---|
| `self_write` | β^∘ factor in [0, 1], live only | whether she writes her own seat's error |
| `gap_dt` | default 30 s | the step between chained Seamless interactions |
| `gamma_rate_bounds` | floor and ceiling | how forgetting extrapolates beyond what Seamless can teach |
| `partner_maps` | one map for everyone, or one plastic W per partner with a shared S (S7, X1) | what living writes |
| `need_query` | G_need | stays zero until a body block exists |
| `mimi_context` | off or on | Mimi code embeddings in z (+16 k parameters) |
| `size` | (K, C) | small (0.58 M) or larger (2.1 M) |

There is no new fixed text for Claude. Coupling to Claude is outside this operation.

## 11. Left out, and why

- **Episodic store and its reads:** S8 (X1), I8 (X2), A1/C1 (X3). These are EA2's slot. Adding them costs an equation.
- **Per-entry uncertainty:** the Kalman write, U10 (X1) and B6 (X3). A precision matrix would double the state and add a line. β does take δ as input, so robust weighting (B11) can be learned.
- **Origin-split authorship:** I1 (X2). It is exact only for linear writes, and the yield is nonlinear. Authorship can be estimated by running the map with his writes masked, as an evaluation, not inside the operation.
- **Other forms:** replicas (S6), the sticky mixture over versions of him (I6, A6), oscillator banks (I7, S4), consumable key mass (U5), conserved routing (U8), asymmetric neutralisation (U9), energy descent (K2, I15), unitary transport (K3, I16), the antisymmetric lead score (I18) and sparsemax reads (R3). Each needs its own line, and none is needed for this shape's claim.
- **Learning-progress signal:** I30 (X2). It can be read from δ statistics later as an evaluation read.
- **Point-process onset head:** I29 (X2). It is a good extra loss head for timing. It is listed for round EB, kept out to keep the objective one likelihood plus one contrast.
- **Distillation of her read of him toward his own run:** T2 (X1). On Seamless both runs see the same streams, so the teacher teaches little (X1's own caveat).
- **Hand laws, named situations, ledgers and certificates:** dropped as in all three X-files.
